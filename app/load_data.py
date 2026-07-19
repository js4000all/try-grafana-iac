from __future__ import annotations

import csv
from collections import defaultdict
from dataclasses import dataclass, replace
from datetime import datetime, timedelta
from pathlib import Path
from typing import Iterator


@dataclass(frozen=True)
class PowerConsumptionRecord:
    date: datetime
    power_consumption: float
    outdoor_temperature: float
    occupancy: int


def load_raw_data(path: str | Path) -> Iterator[PowerConsumptionRecord]:
    """CSVを元の日時のまま読み込む。"""
    with Path(path).open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for line_number, row in enumerate(reader, start=2):
            try:
                yield PowerConsumptionRecord(
                    date=datetime.fromisoformat(row["date"]),
                    power_consumption=float(row["power_consumption"]),
                    outdoor_temperature=float(row["outdoor_temperature"]),
                    occupancy=int(row["occupancy"]),
                )
            except (KeyError, TypeError, ValueError) as exc:
                raise ValueError(
                    f"CSVの{line_number}行目を読み込めませんでした: {row}"
                ) from exc


def group_by_month(
    records: Iterator[PowerConsumptionRecord],
) -> dict[tuple[int, int], list[PowerConsumptionRecord]]:
    """レコードを年月単位でグループ化する。"""
    groups: dict[
        tuple[int, int],
        list[PowerConsumptionRecord],
    ] = defaultdict(list)

    for record in records:
        month_key = (record.date.year, record.date.month)
        groups[month_key].append(record)

    # CSV内の並び順に依存せず、各グループを日時順にする
    for group in groups.values():
        group.sort(key=lambda record: record.date)

    return dict(groups)


def shift_group_dates(
    records: list[PowerConsumptionRecord],
    *,
    base_date: datetime,
) -> list[PowerConsumptionRecord]:
    """
    グループ先頭をbase_dateに合わせ、
    グループ内の相対的な時間差を維持する。
    """
    if not records:
        return []

    first_original_date = records[0].date

    return [
        replace(
            record,
            date=base_date + (record.date - first_original_date),
        )
        for record in records
    ]


def load_data(
    path: str | Path,
    *,
    now: datetime | None = None,
) -> Iterator[list[PowerConsumptionRecord]]:
    """
    CSVを年月単位でまとめ、各グループの日付を昨日の00:00からに変更する。

    1回のyieldにつき、1か月分のレコードを返す。
    """
    current = now or datetime.now()

    yesterday_midnight = (
        current.replace(hour=0, minute=0, second=0, microsecond=0)
        - timedelta(days=1)
    )

    groups = group_by_month(load_raw_data(path))

    for month_key in sorted(groups):
        yield shift_group_dates(
            groups[month_key],
            base_date=yesterday_midnight,
        )


def main():
    infile = "raw.csv"
    data = list(load_data(infile))
    print(len(data))

if __name__ == "__main__":
    main()
