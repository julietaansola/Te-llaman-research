"""Rehearse the proposed rules using only fixed fictional examples."""
import csv
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]


def paired(pairs):
    valid = [(a, b) for a, b in pairs if a is not None and b is not None]
    if not valid:
        return None
    if any(type(x) is not int or not 0 <= x <= 10 for pair in valid for x in pair):
        raise ValueError("Expected an integer from 0 to 10")
    delta = [b - a for a, b in valid]
    return (len(delta), median(delta), min(delta), max(delta),
            sum(x < 0 for x in delta), delta.count(0), sum(x > 0 for x in delta))


def classify(delay, remaining, observed=True):
    if remaining < 30:
        return "truncated"
    if not observed:
        return "unknown"
    if delay is None:
        return "absent"
    if not 0 <= delay <= remaining:
        raise ValueError("Time outside observation")
    return "on_time" if delay <= 30 else "late"


def omissions(outcomes):
    valid = [x for x in outcomes if x in ("on_time", "late", "absent")]
    return (len(valid) - valid.count("on_time"), len(valid)) if valid else None


def rate(count, seconds, applicable=True):
    return count * 600 / seconds if applicable and seconds > 0 else None


def verify():
    with (ROOT / "docs/gate-schedule.csv").open(encoding="utf-8") as f:
        events = list(csv.DictReader(f))
    assert len(events) == 18
    for series in "XYZ":
        rows = [r for r in events if r["series"] == series]
        assert len(rows) == 6
        times = [int(r["second"]) for r in rows]
        assert 0 < times[0] and times[-1] + 30 <= 600
        assert min(b - a for a, b in zip(times, times[1:])) > 30
        for flight, kind in (("NUBE-24", "target"), ("NUBE-42", "distractor")):
            gates = [r["new_gate"] for r in rows if r["flight"] == flight and r["kind"] == kind]
            assert len(gates) == len(set(gates)) == 3
    with (ROOT / "research/pilot/measures.csv").open(encoding="utf-8") as f:
        rows = list(csv.reader(f))
        assert len(rows) == 19 and all(len(r) == 6 and all(r) for r in rows)
    assert paired([(7, 4), (2, 2), (3, 5), (None, 4)]) == (3, 0, -3, 2, 1, 1, 1)
    assert paired([(0, 0), (8, 5)])[1] == -1.5
    assert paired([(None, 0)]) is None
    assert classify(30, 30) == "on_time"
    assert classify(31, 60) == "late"
    assert classify(None, 60) == "absent"
    assert classify(None, 60, False) == "unknown"
    assert classify(5, 29) == "truncated"
    assert omissions(["unknown", "truncated"]) is None
    assert omissions(["late", "unknown", "on_time", "truncated"]) == (1, 2)
    assert rate(0, 600, False) is None and rate(0, 600) == 0
    assert rate(2, 300) == 4 and rate(1, 0) is None
    # Example in protocols/metricas.md. All scheduled notices appeared.
    assert paired([(7, 4)])[1] == -3
    assert omissions([classify(t, 50) for t in (1, 2, 3)]) == (0, 3)
    assert omissions([classify(t, 50) for t in (8, 30, None)]) == (1, 3)


if __name__ == "__main__":
    verify()
    print("Synthetic pilot checks passed")
