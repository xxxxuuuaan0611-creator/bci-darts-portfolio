#!/usr/bin/env python3
"""Run the original non-socket tests without hardware or network access."""
from pathlib import Path
import os
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

# The tests themselves remain unchanged.
SOCKET_TESTS = {
    "test_bridge.BridgeTests.test_udp_serialization_actual_loopback",
    "test_integration.GameControlTests.test_quit_from_the_game_stops_cleanly",
    "test_integration.GameControlTests.test_stops_when_the_parent_process_exits",
    "test_integration.IntegrationTests.test_realtime_cli_emits_beats_and_stops_cleanly",
    "test_viewer.BridgeWithoutDisplayTests.test_bridge_keeps_running",
}


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


if __name__ == "__main__":
    os.chdir(ROOT)
    discovered = list(flatten(unittest.defaultTestLoader.discover(str(ROOT / "tests"))))
    skipped = [test.id() for test in discovered if test.id() in SOCKET_TESTS]
    tests = unittest.TestSuite(test for test in discovered if test.id() not in SOCKET_TESTS)
    print(f"Offline tests: {tests.countTestCases()}; excluded socket-dependent tests: {len(skipped)}")
    sys.exit(0 if unittest.TextTestRunner(verbosity=2).run(tests).wasSuccessful() else 1)
