"""Compare the historical FIX02 aggregate dataset (Python 3, standard library only).
This script reads data and prints calculations; it does not measure or modify Windows.
"""
from csv import DictReader
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "benchmarks" / "fix02-aggregate.csv"


def main():
    with DATA.open(encoding="utf-8", newline="") as source:
        rows = list(DictReader(source))

    expected = {"Windows original", "NDS FIX02"}
    assert len(rows) == 2 and {row["system"] for row in rows} == expected, "Unexpected systems"
    by_system = {row["system"]: row for row in rows}
    original = by_system["Windows original"]
    nds = by_system["NDS FIX02"]
    for field in ("scenario", "runs", "seconds_per_run", "network"):
        assert original[field] == nds[field], f"Mismatched {field}"
    assert (original["scenario"], original["runs"], original["seconds_per_run"], original["network"]) == (
        "FIX02 historical VM", "3", "120", "offline"
    ), "Unexpected historical protocol"

    original_ram = Decimal(original["ram_mib_median"])
    nds_ram = Decimal(nds["ram_mib_median"])
    assert original_ram > 0 and nds_ram >= 0, "Invalid RAM values"
    ram_difference = nds_ram - original_ram
    ram_relative = ram_difference / original_ram * Decimal(100)
    cpu_difference = Decimal(nds["cpu_pct_mean"]) - Decimal(original["cpu_pct_mean"])
    print(f"Median idle RAM difference (NDS - original): {ram_difference:+.3f} MiB ({ram_relative:+.2f}%)")
    print(f"Mean idle CPU difference (NDS - original): {cpu_difference:+.5f} percentage points")
    print("Historical VM aggregates only; no statistical-significance or physical FPS claim.")


if __name__ == "__main__":
    main()
