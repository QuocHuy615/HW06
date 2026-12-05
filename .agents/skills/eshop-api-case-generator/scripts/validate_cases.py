"""Check the structure and declared coverage of an EShop draft test-case TSV."""

import argparse
from collections import Counter
import csv
from pathlib import Path
import re
import sys

COLUMNS = (
    "ID ca",
    "FR",
    "Nguồn",
    "Tham chiếu / kỹ thuật",
    "Tên ca",
    "Điều kiện trước",
    "Dữ liệu / bước thực hiện",
    "Kết quả mong đợi",
)
TECHNIQUES = ("partition", "boundary", "state", "auth", "schema", "postcondition")
CASE_ID = re.compile(r"[A-Z][A-Z0-9-]*-\d{3,}")
EXPECTATION = re.compile(r"(READY|OPEN\[GAP-\d{2,}\]):\s+\S.*")


def read_cases(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t", strict=True)
        if tuple(next(reader, [])) != COLUMNS:
            raise ValueError("Tiêu đề hoặc thứ tự cột TSV không đúng.")
        return [(reader.line_num, row) for row in reader]


def normalize(value):
    return " ".join(value.casefold().split())


def validate(rows, feature, minimum, required):
    errors = []
    ids = set()
    signatures = set()
    techniques = Counter()
    open_cases = 0

    for number, raw in rows:
        row = [value.strip() for value in raw]
        if len(row) != len(COLUMNS) or any(not value or "\n" in value or "\r" in value or "\t" in value for value in row):
            errors.append(f"Dòng {number}: cần đủ tám cột có nội dung trên một dòng.")
            continue
        case_id, fr, source, trace, _, fixture, steps, expected = row
        if not CASE_ID.fullmatch(case_id) or case_id in ids:
            errors.append(f"Dòng {number}: ID sai định dạng hoặc bị trùng.")
        ids.add(case_id)

        if fr != feature or source != "AI":
            errors.append(f"Dòng {number}: FR hoặc nguồn không khớp (cần {feature} và AI).")
        reference, separator, technique = trace.rpartition(" · ")
        if not reference.strip() or not separator or technique not in TECHNIQUES:
            errors.append(f"Dòng {number}: thiếu tham chiếu hoặc kỹ thuật ngoài danh sách.")
        else:
            techniques[technique] += 1

        match = EXPECTATION.fullmatch(expected)
        if not match:
            errors.append(f"Dòng {number}: kết quả cần bắt đầu bằng READY: hoặc OPEN[GAP-xx]:.")
        elif match[1] != "READY":
            open_cases += 1

        signature = tuple(map(normalize, (fixture, steps, expected)))
        if signature in signatures:
            errors.append(f"Dòng {number}: trùng điều kiện, bước thực hiện và kỳ vọng.")
        signatures.add(signature)

    if len(rows) < minimum:
        errors.append(f"Có {len(rows)} ca, mục tiêu tối thiểu là {minimum}.")
    missing = [name for name in required if not techniques[name]]
    if missing:
        errors.append("Kỹ thuật chưa có ca: " + ", ".join(missing))

    return errors, techniques, open_cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tsv", type=Path)
    parser.add_argument("--feature", required=True, help="Mã FR, ví dụ FR-08.")
    parser.add_argument("--min-cases", type=int, default=35)
    parser.add_argument("--require", choices=TECHNIQUES, action="append", default=[])
    args = parser.parse_args()
    if not re.fullmatch(r"FR-\d{2}", args.feature) or args.min_cases < 1:
        parser.error("Cần mã FR hợp lệ và số ca tối thiểu dương.")

    try:
        rows = read_cases(args.tsv)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"TSV không hợp lệ: {error}", file=sys.stderr)
        return 1

    errors, techniques, open_cases = validate(rows, args.feature, args.min_cases, args.require)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    coverage = ", ".join(f"{name}={techniques[name]}" for name in TECHNIQUES)
    print(f"{args.feature} · {len(rows)} ca nháp · {open_cases} ca OPEN")
    print(coverage)
    print("Đạt kiểm tra cấu trúc TSV. Rà soát kỳ vọng nghiệp vụ theo đặc tả.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
