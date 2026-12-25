#!/usr/bin/env python
#
# A library that provides a Python interface to the Telegram Bot API
# Copyright (C) 2015-2026
# Leandro Toledo de Souza <devs@python-telegram-bot.org>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Lesser Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Lesser Public License for more details.
#
# You should have received a copy of the GNU Lesser Public License
# along with this program.  If not, see [http://www.gnu.org/licenses/].
import datetime as dtm
import time
import zoneinfo

import pytest

from telegram._utils import datetime as tg_dtm
from telegram._utils.datetime import get_zone_info
from telegram.ext import Defaults

# We do not parametrize tests with these variables, since there's a tiny chance that there is an
# error while collecting the tests (happens when time goes from HH:59:00 -> HH+1:00:00) when we
# run the test suite with multiple workers
DELTA_TIME_SPECS = [dtm.timedelta(hours=3, seconds=42, milliseconds=2), 30, 7.5]
TIME_OF_DAY_TIME_SPECS = [
    dtm.time(12, 42, tzinfo=dtm.timezone(dtm.timedelta(hours=-7))),
    dtm.time(12, 42),
]
RELATIVE_TIME_SPECS = DELTA_TIME_SPECS + TIME_OF_DAY_TIME_SPECS

ABSOLUTE_TIME_SPECS = [
    dtm.datetime.now(tz=dtm.timezone(dtm.timedelta(hours=-7))),
    dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
]
TIME_SPECS = ABSOLUTE_TIME_SPECS + RELATIVE_TIME_SPECS


@pytest.mark.no_req
class TestDatetime:
    def test_to_float_timestamp_absolute_naive(self):
        """Conversion from timezone-naive datetime to timestamp.
        Naive datetimes should be assumed to be in UTC.
        """
        datetime = dtm.datetime(2019, 11, 11, 0, 26, 16, 10**5)
        assert tg_dtm.to_float_timestamp(datetime) == 1573431976.1

    def test_to_float_timestamp_absolute_aware(self, timezone):
        """Conversion from timezone-aware datetime to timestamp"""
        naive = dtm.datetime(2019, 11, 11, 0, 26, 16, 10**5)
        aware = naive.replace(tzinfo=timezone)
        assert tg_dtm.to_float_timestamp(naive, tzinfo=timezone) == aware.timestamp()
        assert tg_dtm.to_float_timestamp(aware, tzinfo=dtm.UTC) == aware.timestamp()

    def test_to_float_timestamp_absolute_no_reference(self):
        """A reference timestamp is only relevant for relative time specifications"""
        with pytest.raises(ValueError, match="while reference_timestamp is not None"):
            tg_dtm.to_float_timestamp(dtm.datetime(2019, 11, 11), reference_timestamp=123)

    # see note on parametrization at the top of this file
    def test_to_float_timestamp_delta(self):
        """Conversion from a 'delta' time specification to timestamp"""
        reference_t = 0
        for i in DELTA_TIME_SPECS:
            delta = i.total_seconds() if hasattr(i, "total_seconds") else i
            assert tg_dtm.to_float_timestamp(i, reference_t) == reference_t + delta, (
                f"failed for {i}"
            )

    def test_to_float_timestamp_time_of_day(self):
        """Conversion from time-of-day specification to timestamp"""
        hour, hour_delta = 12, 1
        ref_t = dtm.datetime(1970, 1, 1, hour=hour, tzinfo=dtm.UTC).timestamp()

        # test for a time of day that is still to come, and one in the past
        time_future, time_past = dtm.time(hour + hour_delta), dtm.time(hour - hour_delta)
        assert tg_dtm.to_float_timestamp(time_future, ref_t) == ref_t + 60 * 60 * hour_delta
        assert tg_dtm.to_float_timestamp(time_past, ref_t) == ref_t + 60 * 60 * (24 - hour_delta)

    def test_to_float_timestamp_time_of_day_timezone(self, timezone):
        """Conversion from timezone-aware time-of-day specification to timestamp"""
        reference = dtm.datetime(2024, 1, 1, 23, tzinfo=timezone).timestamp()
        expected = dtm.datetime(2024, 1, 2, 1, tzinfo=timezone).timestamp()
        assert tg_dtm.to_float_timestamp(dtm.time(1), reference, timezone) == expected
        aware = dtm.time(1, tzinfo=timezone)
        assert tg_dtm.to_float_timestamp(aware, reference, dtm.UTC) == expected
        assert tg_dtm.to_float_timestamp(aware, expected) == expected

    def test_to_float_timestamp_falsy_timezone(self):
        class FalsyZoneInfo(zoneinfo.ZoneInfo):
            def __bool__(self):
                return False

        timezone = FalsyZoneInfo("Asia/Singapore")
        noon = dtm.datetime(2024, 1, 1, 12)
        expected = dtm.datetime(2024, 1, 1, 4, tzinfo=dtm.UTC).timestamp()
        assert tg_dtm.to_float_timestamp(noon, tzinfo=timezone) == expected
        assert tg_dtm.to_float_timestamp(noon.time(), expected, timezone) == expected
        assert tg_dtm.to_float_timestamp(dtm.time(12, tzinfo=timezone), expected) == expected

    def test_to_float_timestamp_missing_hour(self):
        berlin = zoneinfo.ZoneInfo("Europe/Berlin")
        # At 03:10 CEST, the missing 02:30 resolves to 03:30 CEST using the pre-gap offset.
        reference = dtm.datetime(2024, 3, 31, 1, 10, tzinfo=dtm.UTC).timestamp()
        expected = dtm.datetime(2024, 3, 31, 1, 30, tzinfo=dtm.UTC).timestamp()
        assert tg_dtm.to_float_timestamp(dtm.time(2, 30), reference, berlin) == expected

    @pytest.mark.parametrize("day", [26, 27])
    def test_to_float_timestamp_repeated_hour(self, day):
        berlin = zoneinfo.ZoneInfo("Europe/Berlin")
        # The second 02:30 on the 27th is still ahead at 02:45 CEST on either day.
        reference = dtm.datetime(2024, 10, day, 0, 45, tzinfo=dtm.UTC).timestamp()
        expected = dtm.datetime(2024, 10, 27, 1, 30, tzinfo=dtm.UTC).timestamp()
        assert tg_dtm.to_float_timestamp(dtm.time(2, 30, fold=1), reference, berlin) == expected

    # see note on parametrization at the top of this file
    def test_to_float_timestamp_default_reference(self):
        """The reference timestamp for relative time specifications should default to now"""
        for i in RELATIVE_TIME_SPECS:
            now = time.time()
            assert tg_dtm.to_float_timestamp(i) == pytest.approx(
                tg_dtm.to_float_timestamp(i, reference_timestamp=now)
            ), f"Failed for {i}"

    def test_to_float_timestamp_error(self):
        with pytest.raises(TypeError, match="Defaults"):
            tg_dtm.to_float_timestamp(Defaults())

    # see note on parametrization at the top of this file
    def test_to_timestamp(self):
        # delegate tests to `to_float_timestamp`
        for i in TIME_SPECS:
            assert tg_dtm.to_timestamp(i) == int(tg_dtm.to_float_timestamp(i)), f"Failed for {i}"

    def test_to_timestamp_none(self):
        # this 'convenience' behaviour has been left for backwards compatibility
        assert tg_dtm.to_timestamp(None) is None

    def test_from_timestamp_none(self):
        assert tg_dtm.from_timestamp(None) is None

    def test_from_timestamp_naive(self):
        datetime = dtm.datetime(2019, 11, 11, 0, 26, 16, tzinfo=dtm.UTC)
        assert tg_dtm.from_timestamp(1573431976, tzinfo=None) == datetime

    def test_from_timestamp_aware(self, timezone):
        result = tg_dtm.from_timestamp(1573431976, tzinfo=timezone)
        assert result.tzinfo is timezone
        assert result == dtm.datetime(2019, 11, 11, 0, 26, 16, tzinfo=dtm.UTC)

    def test_extract_tzinfo_from_defaults(self, tz_bot, bot, raw_bot):
        assert tg_dtm.extract_tzinfo_from_defaults(tz_bot) is tz_bot.defaults.tzinfo
        assert tg_dtm.extract_tzinfo_from_defaults(None) is None
        assert tg_dtm.extract_tzinfo_from_defaults(bot) is None
        assert tg_dtm.extract_tzinfo_from_defaults(raw_bot) is None

    def test_get_zone_info_with_valid_timezone_string(self):
        """Test with a valid timezone string."""
        tz = "Asia/Tokyo"
        result = get_zone_info(tz)
        assert isinstance(result, zoneinfo.ZoneInfo)
        assert str(result) == "Asia/Tokyo"

    def test_get_zone_info_with_invalid_timezone_string(self):
        """Test with an invalid timezone string."""
        with pytest.raises(
            zoneinfo.ZoneInfoNotFoundError,
            match=r"No time zone found.*Invalid/Timezone.*install the tzdata",
        ):
            get_zone_info("Invalid/Timezone")

    @pytest.mark.parametrize(
        ("arg", "timedelta_result", "number_result"),
        [
            (None, None, None),
            (dtm.timedelta(seconds=10), dtm.timedelta(seconds=10), 10),
            (dtm.timedelta(seconds=10.5), dtm.timedelta(seconds=10.5), 10.5),
        ],
    )
    def test_get_timedelta_value(self, PTB_TIMEDELTA, arg, timedelta_result, number_result):
        result = tg_dtm.get_timedelta_value(arg, attribute="")

        if PTB_TIMEDELTA:
            assert result == timedelta_result
        else:
            assert result == number_result
            assert type(result) is type(number_result)
