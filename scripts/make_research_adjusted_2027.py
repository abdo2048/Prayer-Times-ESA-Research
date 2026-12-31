#!/usr/bin/env python3
"""Build a transparent 2027 research-adjusted companion workbook.

The ESA source workbook is preserved as a separate sheet. Only the daily blocks
for Taba, El-Hammam and Baltim are recalculated; every other city remains as
published. Replacement times come from generate_2027_research_times.mjs, which
mirrors the repository's canonical v2.1 fitted tier without refitting.
"""
import argparse
import copy
import json
import os
import subprocess
import sys
import tempfile
from datetime import time

from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
from make_workbooks import archive_stamp, pin_modified

PRAYERS = ("fajr", "sunrise", "dhuhr", "asr", "maghrib", "isha")
ISSUES = {
    "طابا": (
        "Wrong longitude in the 2027 daily block",
        "The published times imply approximately 29.464° N, 30.944° E; the historical "
        "inferred reference is 29.466° N, 34.393° E (about 334 km apart). The latitude "
        "matches; the longitude does not.",
        "FINDINGS.md §19.8 and §19.11; ARENA-006",
    ),
    "الحمام": (
        "Copied daily timetable",
        "All 365 daily rows and all six prayer columns are digit-identical to الفيوم. "
        "The daily values therefore do not represent El-Hammam's own position.",
        "FINDINGS.md §19.8 and §19.11; ARENA-006",
    ),
    "بلطيم": (
        "Displaced / partly swapped coordinate pair",
        "The daily block is displaced by about 52 km and implies approximately "
        "31.54° E, 31.10° N rather than the historical inferred reference at "
        "31.095° E, 31.351° N.",
        "FINDINGS.md §19.8 and §19.11; ARENA-006",
    ),
}

NAVY = "1F3864"
PALE_GREEN = "E2F0D9"
WHITE = "FFFFFF"


def _time_value(hhmm):
    h, m = [int(x) for x in hhmm.split(":")]
    return time(hour=h, minute=m)


def _date_key(value):
    if hasattr(value, "strftime"):
        return value.strftime("%Y-%m-%d")
    return str(value)[:10]


def _header(ws, row=1, max_col=None):
    max_col = max_col or ws.max_column
    for col in range(1, max_col + 1):
        c = ws.cell(row, col)
        c.fill = PatternFill("solid", fgColor=NAVY)
        c.font = Font(bold=True, color=WHITE)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[row].height = 32


def _key_value_sheet(ws, title, pairs):
    ws.sheet_view.showGridLines = False
    ws.merge_cells("A1:D1")
    ws["A1"] = title
    ws["A1"].font = Font(size=16, bold=True, color=NAVY)
    ws["A1"].alignment = Alignment(vertical="center")
    ws.row_dimensions[1].height = 28
    ws.append(["Topic", "Explanation"])
    _header(ws, 2, 2)
    for key, value in pairs:
        ws.append([key, value])
        row = ws.max_row
        ws.cell(row, 1).font = Font(bold=True)
        ws.cell(row, 1).alignment = Alignment(vertical="top", wrap_text=True)
        ws.cell(row, 2).alignment = Alignment(vertical="top", wrap_text=True)
        ws.row_dimensions[row].height = 42
    ws.column_dimensions["A"].width = 30
    ws.column_dimensions["B"].width = 112
    ws.freeze_panes = "A3"


def build_research_adjusted_2027(input_path, output_path, corrections_json_path=None):
    input_path = os.path.abspath(input_path)
    output_path = os.path.abspath(output_path)
    if not os.path.isfile(input_path):
        raise FileNotFoundError(input_path)

    if corrections_json_path:
        correction_path = os.path.abspath(corrections_json_path)
        subprocess.run(
            ["node", os.path.join(HERE, "generate_2027_research_times.mjs"), correction_path],
            cwd=ROOT, check=True
        )
        with open(correction_path, encoding="utf-8") as fh:
            correction_data = json.load(fh)
    else:
        with tempfile.TemporaryDirectory(prefix="esa-2027-corrections-") as temp:
            correction_path = os.path.join(temp, "corrections.json")
            subprocess.run(
                ["node", os.path.join(HERE, "generate_2027_research_times.mjs"), correction_path],
                cwd=ROOT, check=True
            )
            with open(correction_path, encoding="utf-8") as fh:
                correction_data = json.load(fh)

    corrections = {}
    for city, meta in correction_data["cities"].items():
        corrections[city] = {d["date"]: d["times"] for d in meta["days"]}
        if len(corrections[city]) != 365:
            raise ValueError(city + ": expected 365 distinct corrections")

    wb = load_workbook(input_path)
    if "Prayer Times" not in wb.sheetnames:
        raise ValueError("Input workbook has no Prayer Times sheet")
    source = wb["Prayer Times"]
    source.title = "ESA Published Times"
    adjusted = wb.copy_worksheet(source)
    adjusted.title = "Research-Adjusted Times"
    adjusted.sheet_properties.tabColor = "70AD47"

    header = adjusted.cell(1, 11)
    header.value = "Research status"
    header._style = copy.copy(adjusted.cell(1, 10)._style)
    header.alignment = copy.copy(adjusted.cell(1, 10).alignment)
    adjusted.column_dimensions["K"].width = 34

    changed_city_days = {city: 0 for city in corrections}
    changed_values = 0
    matched_dates = {city: set() for city in corrections}
    audit_rows = []
    for row_num in range(2, adjusted.max_row + 1):
        city = adjusted.cell(row_num, 2).value
        date_key = _date_key(adjusted.cell(row_num, 1).value)
        target = corrections.get(city)
        if target is None or date_key not in target:
            adjusted.cell(row_num, 11).value = "Unchanged — ESA published value"
            continue

        times = target[date_key]
        if set(times) != set(PRAYERS):
            raise ValueError(city + " " + date_key + ": missing or extra prayer columns")
        for col in range(1, 11):
            adjusted.cell(row_num, col).fill = PatternFill(fill_type=None)
        for col, prayer in enumerate(PRAYERS, start=4):
            source_time = source.cell(row_num, col).value
            if not isinstance(source_time, time):
                raise ValueError(city + " " + date_key + ": source " + prayer + " is not an Excel time")
            replacement_time = _time_value(times[prayer])
            source_minutes = source_time.hour * 60 + source_time.minute
            replacement_minutes = replacement_time.hour * 60 + replacement_time.minute
            audit_rows.append([
                date_key, city, prayer, source_time, replacement_time,
                replacement_minutes - source_minutes,
            ])
            cell = adjusted.cell(row_num, col)
            cell.value = replacement_time
            cell.number_format = "h:mm AM/PM"
            cell.fill = PatternFill("solid", fgColor=PALE_GREEN)
            cell.alignment = Alignment(horizontal="center", vertical="center")
            changed_values += 1
        adjusted.cell(row_num, 10).value = "Research-calculated replacement — see Correction Log"
        adjusted.cell(row_num, 10).alignment = Alignment(wrap_text=True, vertical="center")
        adjusted.cell(row_num, 11).value = "Research-calculated replacement"
        adjusted.cell(row_num, 11).fill = PatternFill("solid", fgColor=PALE_GREEN)
        adjusted.cell(row_num, 11).alignment = Alignment(wrap_text=True, vertical="center")
        changed_city_days[city] += 1
        matched_dates[city].add(date_key)

    for city in corrections:
        if changed_city_days[city] != 365 or len(matched_dates[city]) != 365:
            raise ValueError(
                city + ": expected 365 adjusted rows/dates, found " +
                str(changed_city_days[city]) + " rows and " + str(len(matched_dates[city])) + " dates"
            )
    if changed_values != 365 * 3 * 6:
        raise ValueError("Expected 6,570 recalculated prayer cells, found " + str(changed_values))
    if len(audit_rows) != 365 * 3 * 6:
        raise ValueError("Expected 6,570 value-by-value audit records, found " + str(len(audit_rows)))

    adjusted.auto_filter.ref = "A1:K" + str(adjusted.max_row)
    adjusted.freeze_panes = "D2"
    adjusted.sheet_view.showGridLines = False

    cover = wb.create_sheet("Research Read Me", 0)
    _key_value_sheet(cover, "2027 — Research-adjusted edition", [
        ("Purpose", "A research companion to ESA's published 2027 daily calendar. It preserves the source values and displays a separate, reproducible alternative for three documented city-block defects."),
        ("Important status", "This is NOT an official ESA correction or an official prayer-time publication. The replacement values are calculated by this research project from its reconstructed v2.1 model."),
        ("What changed", "Only طابا, الحمام and بلطيم have replacement times in Research-Adjusted Times: 365 dates × six prayer columns per city = 6,570 recalculated time cells. The other 75 city blocks are copied unchanged from ESA."),
        ("What did not change", "The original ESA times remain intact in ESA Published Times. The archive database, tracked CSV export and source PDF are not changed by this generator."),
        ("Matrouh", "مرسى مطروح's annual daily block is retained unchanged. The documented duplicate is in the separate Ramadan 1448 imsakiyya, where its row matches Alexandria; see the Ramadan 1448 Comparison sheet."),
        ("Halayeb", "حلايب is not adjusted. Its 2027 fit is flagged as unresolved/poorly conditioned in the research record, so this companion does not guess a replacement."),
        ("How to audit", "Compare ESA Published Times with Research-Adjusted Times, then inspect all 6,570 original/replacement prayer-cell pairs in Value-by-Value Audit. Read the per-city reasoning in Correction Log and Method & Sources."),
        ("2027 status", "The 2027 calendar is forward validation, not a fully blind test: D-030 consulted it once to select the Asr convention. 2028 is the next untouched annual calendar."),
    ])

    log = wb.create_sheet("Correction Log")
    log.append([
        "City", "Documented source-table issue", "What the 2027 daily block shows",
        "Reference longitude E", "Reference latitude N", "Latitude used by fitted tier",
        "Dates recalculated", "City-day rows", "Prayer-time values recalculated", "Evidence",
    ])
    _header(log, 1, 10)
    for city in ("طابا", "الحمام", "بلطيم"):
        meta = correction_data["cities"][city]
        issue, evidence, citation = ISSUES[city]
        reference = meta["reference_position"]
        lon = reference["longitude_east"]
        lat = reference["latitude_north"]
        log.append([
            city, issue, evidence, lon, lat, meta["fitted_tier_latitude_used"],
            "2027-01-01 through 2027-12-31", 365, 365 * 6,
            citation + "; https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/FINDINGS.md",
        ])
        for cell in log[log.max_row]:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        log.row_dimensions[log.max_row].height = 76
    for col, width in {
        "A": 16, "B": 32, "C": 74, "D": 18, "E": 18,
        "F": 22, "G": 28, "H": 14, "I": 22, "J": 70,
    }.items():
        log.column_dimensions[col].width = width
    log.freeze_panes = "A2"
    log.auto_filter.ref = "A1:J" + str(log.max_row)

    audit = wb.create_sheet("Value-by-Value Audit")
    audit.append([
        "Date", "City", "Prayer", "ESA published time",
        "Research-calculated time", "Difference (minutes; research minus ESA)",
    ])
    _header(audit, 1, 6)
    for row in audit_rows:
        audit.append(row)
        row_num = audit.max_row
        audit.cell(row_num, 1).number_format = "yyyy-mm-dd"
        audit.cell(row_num, 4).number_format = "h:mm AM/PM"
        audit.cell(row_num, 5).number_format = "h:mm AM/PM"
        audit.cell(row_num, 6).number_format = '+0;-0;0'
    for col, width in {"A": 13, "B": 18, "C": 16, "D": 22, "E": 25, "F": 38}.items():
        audit.column_dimensions[col].width = width
    audit.freeze_panes = "A2"
    audit.auto_filter.ref = "A1:F" + str(audit.max_row)

    method = wb.create_sheet("Method & Sources")
    _key_value_sheet(method, "Method, reference positions and sources", [
        ("Calculation", "Canonical ESA reconstruction v2.1, fitted tier. The code mirrors scripts/eras_v2.mjs and imports the same Meeus solar routines from scripts/lib/sun.mjs."),
        ("Horizon", "−0.845° (the empirical fitted tier; the separate physical tier uses −0.833°)."),
        ("Latitude bias", "+0.020° global fitted latitude bias. It is applied to the historical inferred latitude; the unshifted reference latitude is shown in Correction Log."),
        ("Fajr / Isha", "Fajr −19.5°; Isha −17.5°."),
        ("Asr", "Shafi'i (shadow factor 1). The noon declination sets the shadow target; the event-instant declination is used for the Asr hour-angle solve (D-030)."),
        ("Solar evaluation", "Declination and equation of time are refreshed at each prayer's own event instant. Dhuhr is solar noon. Final values are rounded to the nearest minute."),
        ("Clock offset", "The UTC+2 / UTC+3 offset is inferred for each date from Cairo's published Dhuhr in the 2027 archive, using the same procedure as eras_v2.mjs; it is not hard-coded from a calendar rule."),
        ("Coordinate basis", "The reference longitudes and latitudes come from data/city_fit.json, historically inferred from the Authority's multi-year published times. These are effective reference positions, not surveyed GPS coordinates."),
        ("Parameter fitting", "This generator performs no parameter fitting and no parameter sweep. It applies the already selected canonical fitted tier."),
        ("ESA daily source", "https://www.esa.gov.eg/praytimes.aspx — the annual 2027 values were harvested on 2026-12-16 and preserved in ESA Published Times."),
        ("Historical coordinate file", "https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/data/city_fit.json"),
        ("Model implementation", "https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/scripts/eras_v2.mjs"),
        ("Full evidence", "https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/FINDINGS.md (especially sections 19.8 and 19.11)."),
        ("Independent city-table review", "https://github.com/abdo2048/Prayer-Times-ESA-Research/blob/main/collab/arena/findings/ARENA-006-city-tables.md"),
    ])

    ramadan = wb.create_sheet("Ramadan 1448 Comparison")
    ramadan.append([
        "City", "2027 daily table", "Ramadan 1448 imsakiyya", "Treatment in this companion",
        "Evidence / caveat",
    ])
    _header(ramadan, 1, 5)
    ramadan_rows = [
        ["طابا", "Wrong longitude; implied position about 334 km from its historical reference.",
         "The imsakiyya-side position is closer (about 87 km away).",
         "Recalculate the daily block from the historical reference position.",
         "A closer Ramadan fit is supporting evidence, not the source of the replacement times."],
        ["الحمام", "Daily block is الفيوم's row, 365/365 dates × six prayers.",
         "The imsakiyya-side fit is closer (about 72 km vs about 220 km for the daily block).",
         "Recalculate the daily block from El-Hammam's historical reference position.",
         "The imsakiyya is a separate table; this companion does not paste its values into the daily grid."],
        ["مرسى مطروح (key: مطروح)", "Daily block agrees with its historical reference position (about 0.9 km).",
         "The 29-day row is digit-identical to الإسكندرية (Alexandria).",
         "Keep the annual daily rows unchanged.",
         "The Ramadan duplicate does not justify changing the daily calendar."],
    ]
    for row in ramadan_rows:
        ramadan.append(row)
        for cell in ramadan[ramadan.max_row]:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        ramadan.row_dimensions[ramadan.max_row].height = 76
    for col, width in {"A": 24, "B": 55, "C": 55, "D": 56, "E": 66}.items():
        ramadan.column_dimensions[col].width = width
    ramadan.freeze_panes = "A2"
    ramadan.auto_filter.ref = "A1:E" + str(ramadan.max_row)

    desired = [
        "Research Read Me", "Research-Adjusted Times", "ESA Published Times",
        "Correction Log", "Value-by-Value Audit", "Method & Sources", "Ramadan 1448 Comparison",
    ]
    desired.extend(name for name in wb.sheetnames if name not in desired)
    wb._sheets = [wb[name] for name in desired]

    stamp = archive_stamp()
    wb.properties.created = stamp.replace(tzinfo=None)
    wb.properties.creator = "ESA prayer-time archive — research companion"
    wb.properties.lastModifiedBy = "ESA prayer-time archive"
    wb.properties.title = "Egyptian General Authority of Survey — 2027 research-adjusted companion"

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    wb.save(output_path)
    pin_modified(output_path, stamp)

    print(
        "2027 research-adjusted companion: %d source rows; %d rows recalculated; "
        "%d time cells recalculated; %s"
        % (max(0, adjusted.max_row - 1), sum(changed_city_days.values()),
           changed_values, output_path)
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="2027 ESA-as-published workbook")
    parser.add_argument("--output", required=True, help="Output companion .xlsx path")
    parser.add_argument("--corrections-json", help="Optional path for generated correction data")
    args = parser.parse_args()
    build_research_adjusted_2027(args.input, args.output, args.corrections_json)


if __name__ == "__main__":
    main()
