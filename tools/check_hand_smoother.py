#!/usr/bin/env python3
"""Offline checks for the original hand-coordinate transformation."""
from pathlib import Path
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hand_unity_bridge"))
from hand_bridge import HandAimSmoother


def same(actual, expected):
    assert all(math.isclose(a, b, abs_tol=1e-9) for a, b in zip(actual, expected)), (actual, expected)


if __name__ == "__main__":
    s = HandAimSmoother(alpha=0.35)
    same(s.update(0.0, 0.0), (0.0, 0.0))
    same(s.update(1.0, 1.0), (0.35, 0.35))
    s.reset()
    same(s.update(-0.2, 1.2), (0.0, 1.0))
    m = HandAimSmoother(margin=0.12, enabled=False)
    same(m.update(0.12, 0.88), (0.0, 1.0))
    same(m.update(0.50, 0.50), (0.50, 0.50))
    print("PASS: initialization, EMA, reset/clipping, margin endpoints, center mapping (5 checks).")
