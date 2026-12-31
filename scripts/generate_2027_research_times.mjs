#!/usr/bin/env node
// Reconstruct the 2027 daily blocks for the three documented source anomalies.
// This mirrors the canonical v2.1 fitted tier in scripts/eras_v2.mjs; it does
// not refit any parameter and never writes to the observations archive.
import { DatabaseSync } from 'node:sqlite';
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { solar, solarNoonMin, parseHM } from './lib/sun.mjs';

const ROOT = dirname(dirname(fileURLToPath(import.meta.url)));
const DB = new DatabaseSync(join(ROOT, 'data', 'esa.sqlite'), { readOnly: true });
const OUTPUT = resolve(process.argv[2] || join(ROOT, 'data', '2027-research-corrections.json'));
const HORIZON = -0.845;
const LAT_BIAS = 0.020;
const DEG = Math.PI / 180;
const PRAYERS = ['fajr', 'sunrise', 'dhuhr', 'asr', 'maghrib', 'isha'];
const TARGETS = ['طابا', 'الحمام', 'بلطيم'];
const ymd = (s) => s.split('-').map(Number);
const minuteOfDay = (t) => {
  const m = Math.round(t);
  return ((m % 1440) + 1440) % 1440;
};
const hhmm = (t) => {
  const m = minuteOfDay(t);
  return String(Math.floor(m / 60)).padStart(2, '0') + ':' +
         String(m % 60).padStart(2, '0');
};
const Hfun = (deg, lat, decl) => {
  const c = (Math.sin(deg * DEG) - Math.sin(lat * DEG) * Math.sin(decl * DEG)) /
            (Math.cos(lat * DEG) * Math.cos(decl * DEG));
  if (!Number.isFinite(c) || Math.abs(c) > 1) return NaN;
  return Math.acos(c) / DEG / 15 * 60;
};
const declAt = (y, m, d, tmin, tz) =>
  solar(y, m, d, (((tmin / 60) % 24) + 24) % 24, tz).decl;
const sunAt = (y, m, d, tmin, tz) =>
  solar(y, m, d, (((tmin / 60) % 24) + 24) % 24, tz);
const asrAltitude = (lat, decl) =>
  Math.atan(1 / (1 + Math.tan(Math.abs(lat - decl) * DEG))) / DEG;

const sourceRows = DB.prepare(
  'SELECT date, city_key, dhuhr FROM observations ' +
  "WHERE provider='esa_daily' AND substr(date,1,4)='2027' ORDER BY date, city_key"
).all();

const tzByDate = new Map();
for (const r of sourceRows) {
  if (r.city_key !== 'القاهرة') continue;
  const [y, m, d] = ymd(r.date);
  // Same noon-derived clock-offset inference used by eras_v2.mjs.
  const tz = Math.round((parseHM(r.dhuhr) -
    solarNoonMin(y, m, d, 31.2357, 0)) / 60);
  if (tz !== 2 && tz !== 3) {
    throw new Error('Unexpected Cairo clock offset on ' + r.date + ': ' + tz);
  }
  tzByDate.set(r.date, tz);
}
if (tzByDate.size !== 365) {
  throw new Error('Expected 365 Cairo clock offsets, found ' + tzByDate.size);
}

const fit = JSON.parse(readFileSync(join(ROOT, 'data', 'city_fit.json'), 'utf8'));
const cities = {};
for (const city of TARGETS) {
  const ref = fit.cities.find((c) => c.city === city);
  if (!ref || !Number.isFinite(ref.lon) || !Number.isFinite(ref.lat)) {
    throw new Error('Missing historical inferred reference position for ' + city);
  }
  const lat = ref.lat + LAT_BIAS;
  const lon = ref.lon;
  const rows = [];

  for (const date of [...tzByDate.keys()].sort()) {
    const [y, m, d] = ymd(date);
    const tz = tzByDate.get(date);
    const noon = solarNoonMin(y, m, d, lon, tz);
    const dNoon = declAt(y, m, d, 720, tz);
    const T = (t) => 720 + 60 * tz - 4 * lon - sunAt(y, m, d, t, tz).eqtime;

    const solve = (altitude, after) => {
      let t = after ? noon + Hfun(altitude, lat, dNoon) :
                      noon - Hfun(altitude, lat, dNoon);
      if (!Number.isFinite(t)) return NaN;
      for (let k = 0; k < 7; k++) {
        const s = sunAt(y, m, d, t, tz);
        const next = after ? T(t) + Hfun(altitude, lat, s.decl) :
                             T(t) - Hfun(altitude, lat, s.decl);
        if (!Number.isFinite(next)) return NaN;
        if (Math.abs(next - t) < 1e-8) { t = next; break; }
        t = next;
      }
      return t;
    };

    // D-030: noon declination sets the Shafi'i shadow target;
    // the Asr event hour angle uses the declination at the event instant.
    const asrAlt = asrAltitude(lat, dNoon);
    let asr = noon + Hfun(asrAlt, lat, dNoon);
    for (let k = 0; k < 7 && Number.isFinite(asr); k++) {
      const s = sunAt(y, m, d, asr, tz);
      const next = T(asr) + Hfun(asrAlt, lat, s.decl);
      if (!Number.isFinite(next)) { asr = NaN; break; }
      if (Math.abs(next - asr) < 1e-8) { asr = next; break; }
      asr = next;
    }

    const values = {
      fajr: solve(-19.5, false),
      sunrise: solve(HORIZON, false),
      dhuhr: noon,
      asr,
      maghrib: solve(HORIZON, true),
      isha: solve(-17.5, true),
    };
    const times = {};
    for (const prayer of PRAYERS) {
      if (!Number.isFinite(values[prayer])) {
        throw new Error('Non-finite ' + prayer + ' for ' + city + ' on ' + date);
      }
      times[prayer] = hhmm(values[prayer]);
    }
    rows.push({ date, times });
  }

  if (rows.length !== 365) {
    throw new Error('Expected 365 rows for ' + city + ', found ' + rows.length);
  }
  cities[city] = {
    reference_position: { longitude_east: lon, latitude_north: ref.lat },
    fitted_tier_latitude_used: lat,
    reference_days: ref.days,
    days: rows,
  };
}

const result = {
  schema: 1,
  model: {
    name: 'ESA reconstruction v2.1 — fitted tier',
    horizon_degrees: HORIZON,
    global_latitude_bias_degrees: LAT_BIAS,
    fajr_degrees: -19.5,
    isha_degrees: -17.5,
    asr: 'Shafi; noon-declination shadow target; event-instant hour angle',
    declination: 'refreshed at each event instant',
    rounding: 'nearest minute',
    clock_offset: 'inferred for each date from Cairo Dhuhr, as in eras_v2.mjs',
  },
  source: {
    archive: 'data/esa.sqlite, provider=esa_daily, year=2027',
    coordinate_reference: 'data/city_fit.json (historically inferred effective positions)',
    canonical_implementation: 'scripts/eras_v2.mjs and scripts/lib/sun.mjs',
    note: 'No parameter fitting is performed by this generator.',
  },
  cities,
};

writeFileSync(OUTPUT, JSON.stringify(result, null, 2) + '\n', 'utf8');
console.log('Research correction data written to ' + OUTPUT);
for (const city of TARGETS) {
  console.log(city + ': ' + cities[city].days.length + ' dates; ' +
              cities[city].reference_position.longitude_east.toFixed(3) + 'E, ' +
              cities[city].reference_position.latitude_north.toFixed(3) + 'N');
}
DB.close();
