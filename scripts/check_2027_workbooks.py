#!/usr/bin/env python3
"""Rebuild and verify only the two 2027 workbook editions.

The main repository guard still checks all six annual workbooks and the
research companion on every PR. This focused script lets the artifact builder
avoid regenerating all six annual editions twice before it commits the 2027 pair.
"""
import hashlib
import os
import shutil
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, HERE)

import make_workbooks as mw
from make_research_adjusted_2027 import build_research_adjusted_2027

WORKBOOKS = os.path.join(ROOT, "data", "workbooks")


def parts(path):
    out = {}
    with zipfile.ZipFile(path) as archive:
        for item in archive.infolist():
            data = archive.read(item.filename)
            out[item.filename] = hashlib.sha256(data).hexdigest()
    return out


def verify_pair(expected_source, expected_adjusted, rebuilt_source, rebuilt_adjusted):
    failures = []
    for label, expected, rebuilt in [
        ("2027.xlsx", expected_source, rebuilt_source),
        ("2027-research-adjusted.xlsx", expected_adjusted, rebuilt_adjusted),
    ]:
        if not os.path.isfile(expected):
            print(label + ": missing committed workbook")
            failures.append(label)
            continue
        wanted = parts(expected)
        got = parts(rebuilt)
        differences = sorted(
            name for name in set(wanted) | set(got)
            if wanted.get(name) != got.get(name)
        )
        if not differences:
            print(label + ": MATCH — all workbook parts identical")
        else:
            print(label + ": DRIFT — " + ", ".join(differences[:20]))
            failures.append(label)
    if failures:
        print("2027 workbook pair FAILED: " + ", ".join(failures))
        return 1
    print("2027 workbook pair OK")
    return 0


def main():
    expected_source = os.path.join(WORKBOOKS, "2027.xlsx")
    expected_adjusted = os.path.join(WORKBOOKS, "2027-research-adjusted.xlsx")
    temp = tempfile.mkdtemp(prefix="esa-2027-pair-")
    original_outdir = mw.OUTDIR
    try:
        mw.OUTDIR = temp
        mw.write_year(2027)
        rebuilt_source = os.path.join(temp, "2027.xlsx")
        rebuilt_adjusted = os.path.join(temp, "2027-research-adjusted.xlsx")
        build_research_adjusted_2027(rebuilt_source, rebuilt_adjusted)
        return verify_pair(
            expected_source, expected_adjusted, rebuilt_source, rebuilt_adjusted
        )
    finally:
        mw.OUTDIR = original_outdir
        shutil.rmtree(temp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
