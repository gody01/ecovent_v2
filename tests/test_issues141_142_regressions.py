"""Regression tests for BGCP 0x0070 rtc_date weekday handling (#141, #142)."""

from __future__ import annotations

import importlib
import importlib.machinery
import sys
import types
import unittest
from contextlib import contextmanager
from datetime import datetime
from unittest.mock import MagicMock

from ecovent_test_helpers import COMPONENT_PATH, Fan, packet_with_payload
from protocol_diagnostics import rejected_device_value_details

ROOT = str(COMPONENT_PATH.parents[1])


class _BaseCoordinator:
    def __init__(self, *args, **kwargs):
        pass


class _UpdateFailed(Exception):
    pass


@contextmanager
def _coordinator_module():
    """Import coordinator with Home Assistant modules stubbed out."""
    saved = {
        name: mod
        for name, mod in sys.modules.items()
        if name.startswith(("custom_components", "homeassistant", "voluptuous"))
    }
    for name in saved:
        del sys.modules[name]

    class _Finder:
        def find_spec(self, name, path, target=None):
            if name.split(".")[0] in ("homeassistant", "voluptuous"):
                return importlib.machinery.ModuleSpec(name, self, is_package=True)
            return None

        def create_module(self, spec):
            mod = MagicMock()
            mod.__path__ = []
            mod.__name__ = spec.name
            mod.__spec__ = spec
            if spec.name == "homeassistant.helpers.update_coordinator":
                mod.DataUpdateCoordinator = _BaseCoordinator
                mod.UpdateFailed = _UpdateFailed
            return mod

        def exec_module(self, module):
            pass

    finder = _Finder()
    sys.meta_path.insert(0, finder)
    inserted_root = ROOT not in sys.path
    if inserted_root:
        sys.path.insert(0, ROOT)
    try:
        yield importlib.import_module("custom_components.ecovent_v2.coordinator")
    finally:
        if finder in sys.meta_path:
            sys.meta_path.remove(finder)
        if inserted_root and ROOT in sys.path:
            sys.path.remove(ROOT)
        for name in list(sys.modules):
            if name.startswith(("custom_components", "homeassistant", "voluptuous")):
                del sys.modules[name]
        sys.modules.update(saved)


def _configured_fan(unit_type: str, firmware: str, *, profile: str | None = None) -> Fan:
    fan = Fan("192.0.2.1")
    fan.unit_type = unit_type
    fan._firmware = firmware
    if profile is not None:
        fan._set_device_profile(profile)
    fan.send = lambda _data: True
    return fan


class Issues141And142RtcWeekdayTest(unittest.TestCase):
    def test_issue141_econoprime_df270_accepts_non_iso_weekday(self):
        fan = _configured_fan("0100", "0.42 2023-11-08")
        # Issue #141: 2026-11-22 (Sunday, ISO 7) reported as weekday 1 (raw 16010b1a).
        raw = [0x16, 0x01, 0x0B, 0x1A]
        fan.receive = lambda: packet_with_payload([0xFE, 0x04, 0x70, *raw])

        self.assertEqual(fan.profile_key, "vento")
        self.assertTrue(fan.get_param("rtc_date"))
        self.assertEqual(fan.rtc_date, "2026-11-22")
        self.assertEqual(fan._rtc_weekday, 1)
        self.assertEqual(fan.unknown_params, {})
        self.assertEqual(rejected_device_value_details(fan), ())

    def test_issue142_vento_expert_accepts_uninitialized_rtc_date(self):
        fan = _configured_fan("0300", "0.9 2024-07-08")
        # Issue #142: 2000-01-01 (Saturday, ISO 6) reported with weekday 1 (raw 01010100).
        raw = [0x01, 0x01, 0x01, 0x00]
        fan.receive = lambda: packet_with_payload([0xFE, 0x04, 0x70, *raw])

        self.assertEqual(fan.profile_key, "vento")
        self.assertTrue(fan.get_param("rtc_date"))
        self.assertEqual(fan.rtc_date, "2000-01-01")
        self.assertEqual(fan._rtc_weekday, 1)
        self.assertEqual(fan.unknown_params, {})
        self.assertEqual(rejected_device_value_details(fan), ())

    def test_breezy_profile_accepts_non_iso_rtc_weekday(self):
        cases = (
            ([0x16, 0x01, 0x0B, 0x1A], "2026-11-22"),
            ([0x01, 0x01, 0x01, 0x00], "2000-01-01"),
        )
        for raw, expected_date in cases:
            with self.subTest(raw=bytes(raw).hex()):
                fan = _configured_fan("1100", "0.12 2025-09-01", profile="breezy")
                self.assertTrue(
                    fan.parse_response(packet_with_payload([0xFE, 0x04, 0x70, *raw]))
                )
                self.assertEqual(fan.rtc_date, expected_date)
                self.assertEqual(fan._rtc_weekday, 1)
                self.assertEqual(fan.unknown_params, {})
                self.assertEqual(rejected_device_value_details(fan), ())

    def test_coordinator_clock_sync_ignores_weekday_and_detects_reset_rtc(self):
        with _coordinator_module() as coordinator_module:
            def make_coordinator(rtc_date: str, rtc_time: str):
                coord = object.__new__(coordinator_module.EcoVentCoordinator)
                coord._fan = types.SimpleNamespace(rtc_date=rtc_date, rtc_time=rtc_time)
                return coord

            # Issue #141: matching wall clock must not trigger a write despite weekday 1.
            coord_141 = make_coordinator("2026-11-22", "16:15:30")
            self.assertFalse(
                coord_141._clock_sync_needed(datetime(2026, 11, 22, 16, 15, 30))
            )

            # Issue #142: reset 2000-01-01 RTC must be treated as drifted and synced.
            coord_142 = make_coordinator("2000-01-01", "00:00:10")
            self.assertTrue(
                coord_142._clock_sync_needed(datetime(2026, 12, 9, 15, 25, 1))
            )

    def test_outbound_rtc_datetime_params_keeps_iso_weekday(self):
        fan = _configured_fan("0100", "0.42 2023-11-08")
        params = fan.rtc_datetime_params(datetime(2026, 11, 22, 16, 15, 30))
        self.assertEqual(params["rtc_date"], "16070b1a")
        self.assertEqual(params["rtc_time"], "1e0f10")

    def test_invalid_rtc_date_fields_and_widths_remain_rejected(self):
        invalid_cases = (
            ("weekday_zero", [0x01, 0x00, 0x01, 0x1A]),
            ("weekday_eight", [0x01, 0x08, 0x01, 0x1A]),
            ("year_100", [0x01, 0x01, 0x01, 0x64]),
            ("day_zero", [0x00, 0x01, 0x01, 0x1A]),
            ("april_31", [0x1F, 0x01, 0x04, 0x1A]),
            ("non_leap_feb_29", [0x1D, 0x07, 0x02, 0x1A]),
            ("short_width", [0x16, 0x01, 0x0B]),
            ("long_width", [0x16, 0x01, 0x0B, 0x1A, 0x00]),
        )
        for label, raw in invalid_cases:
            with self.subTest(label=label, raw=bytes(raw).hex()):
                fan = _configured_fan("0100", "0.42 2023-11-08")
                fan.receive = lambda raw=raw: packet_with_payload(
                    [0xFE, len(raw), 0x70, *raw]
                )
                self.assertFalse(fan.get_param("rtc_date"))
                self.assertIsNone(fan.rtc_date)
                details = rejected_device_value_details(fan)
                self.assertEqual(len(details), 1)
                self.assertEqual(details[0]["id"], "0x0070")
                self.assertEqual(details[0]["min_raw_hex"], bytes(raw).hex())


if __name__ == "__main__":
    unittest.main()
