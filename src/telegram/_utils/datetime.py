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
"""This module contains helper functions related to datetime and timestamp conversions.

.. versionchanged:: 20.0
   Previously, the contents of this module were available through the (no longer existing)
   module ``telegram._utils.helpers``.

Warning:
    Contents of this module are intended to be used internally by the library and *not* by the
    user. Changes to this module are not considered breaking changes and may not be documented in
    the changelog.
"""

import datetime as dtm
import os
import time
import zoneinfo
from typing import TYPE_CHECKING

from telegram._utils.warnings import warn
from telegram.warnings import PTBDeprecationWarning

if TYPE_CHECKING:
    from telegram import Bot


def to_float_timestamp(
    time_object: float | dtm.timedelta | dtm.datetime | dtm.time,
    reference_timestamp: float | None = None,
    tzinfo: dtm.tzinfo | None = None,
) -> float:
    """
    Converts a given time object to a float POSIX timestamp.
    Used to convert different time specifications to a common format. The time object
    can be relative (i.e. indicate a time increment, or a time of day) or absolute.
    Objects from the :class:`datetime` module that are timezone-naive will be assumed
    to be in UTC.

    Args:
        time_object (:obj:`float` | :obj:`datetime.timedelta` | \
            :obj:`datetime.datetime` | :obj:`datetime.time`):
            The value to convert. Its type determines how it is interpreted.

            * A :class:`datetime.datetime` specifies the exact date and time.
            * A number of seconds or a :class:`datetime.timedelta` is a delay from
              :paramref:`reference_timestamp`.
            * A :class:`datetime.time` uses the reference date in the time's timezone.
              If the resulting instant has already passed, the next day is used.
              :attr:`datetime.time.fold` selects which occurrence of a repeated hour to use.
        reference_timestamp (:obj:`float`, optional): POSIX timestamp used as the starting
            point for a delay or time of day. Defaults to the current time.
        tzinfo (:class:`datetime.tzinfo`, optional): Timezone for naive datetime and time
            objects. Defaults to :data:`datetime.UTC`.

    Returns:
        :obj:`float`: POSIX timestamp of the resolved instant in seconds since
        January 1, 1970 at 00:00 UTC, including fractional seconds.

    Raises:
        TypeError: If :paramref:`time_object` has an unsupported type.
        ValueError: If a reference timestamp is supplied with an absolute datetime.
    """
    # Callers can pass None explicitly when the bot has no defaults. Keep the UTC fallback
    # here so callers only need to supply the configured timezone, if any.
    if tzinfo is None:
        tzinfo = dtm.UTC

    if isinstance(time_object, dtm.datetime):
        if reference_timestamp is not None:
            raise ValueError("t is an (absolute) datetime while reference_timestamp is not None")
        if time_object.tzinfo is None:
            time_object = time_object.replace(tzinfo=tzinfo)
        return time_object.timestamp()

    if reference_timestamp is None:
        reference_timestamp = time.time()

    if isinstance(time_object, dtm.timedelta):
        return reference_timestamp + time_object.total_seconds()
    if isinstance(time_object, int | float):
        return reference_timestamp + time_object
    if isinstance(time_object, dtm.time):
        timezone = time_object.tzinfo if time_object.tzinfo is not None else tzinfo
        reference_dt = dtm.datetime.fromtimestamp(reference_timestamp, tz=timezone)
        occurrence = dtm.datetime.combine(reference_dt, time_object, tzinfo=timezone)
        # Compare instants, since wall times can repeat when daylight saving time ends.
        timestamp = occurrence.timestamp()
        if timestamp < reference_timestamp:
            # Adding a timedelta directly to the occurrence would reset its fold.
            tomorrow = reference_dt.date() + dtm.timedelta(days=1)
            return dtm.datetime.combine(tomorrow, time_object, tzinfo=timezone).timestamp()
        return timestamp

    raise TypeError(f"Unable to convert {type(time_object).__name__} object to timestamp")


def to_timestamp(
    dt_obj: float | dtm.timedelta | dtm.datetime | dtm.time | None,
    reference_timestamp: float | None = None,
    tzinfo: dtm.tzinfo | None = None,
) -> int | None:
    """
    Wrapper over :func:`to_float_timestamp` which returns an integer (the float value truncated
    down to the nearest integer).

    See the documentation for :func:`to_float_timestamp` for more details.
    """
    return (
        int(to_float_timestamp(dt_obj, reference_timestamp, tzinfo))
        if dt_obj is not None
        else None
    )


def from_timestamp(
    unixtime: int | None,
    tzinfo: dtm.tzinfo | None = None,
) -> dtm.datetime | None:
    """
    Converts an (integer) unix timestamp to a timezone aware datetime object.
    :obj:`None` s are left alone (i.e. ``from_timestamp(None)`` is :obj:`None`).

    Args:
        unixtime (:obj:`int`): Integer POSIX timestamp.
        tzinfo (:obj:`datetime.tzinfo`, optional): The timezone to which the timestamp is to be
            converted to. Defaults to :obj:`None`, in which case the returned datetime object will
            be timezone aware and in UTC.

    Returns:
        Timezone aware equivalent :obj:`datetime.datetime` value if :paramref:`unixtime` is not
        :obj:`None`; else :obj:`None`.
    """
    if unixtime is None:
        return None

    return dtm.datetime.fromtimestamp(unixtime, tz=dtm.UTC if tzinfo is None else tzinfo)


def extract_tzinfo_from_defaults(bot: "Bot | None") -> dtm.tzinfo | None:
    """
    Extracts the timezone info from the default values of the bot.
    If the bot has no default values, :obj:`None` is returned.
    """
    # Avoid importing ExtBot into the core library.
    defaults = getattr(bot, "defaults", None)
    return defaults.tzinfo if defaults else None


def get_zone_info(tz: str) -> zoneinfo.ZoneInfo:
    """Wrapper around the `ZoneInfo` constructor with slightly more helpful error message
    in case tzdata is not installed.
    """
    try:
        return zoneinfo.ZoneInfo(tz)
    except zoneinfo.ZoneInfoNotFoundError as err:
        raise zoneinfo.ZoneInfoNotFoundError(
            f"No time zone found with key {tz}. "
            "Make sure to use a valid time zone name and "
            f"correctly install the tzdata (https://pypi.org/project/tzdata/) package if "
            "your system does not provide the time zone data."
        ) from err


def get_timedelta_value(value: dtm.timedelta | None, attribute: str) -> int | dtm.timedelta | None:
    """
    Convert a `datetime.timedelta` to seconds or return it as-is, based on environment config.

    This utility is part of the migration process from integer-based time representations
    to using `datetime.timedelta`. The behavior is controlled by the `PTB_TIMEDELTA`
    environment variable.

    Note:
        When `PTB_TIMEDELTA` is not enabled, the function will issue a deprecation warning.

    Args:
        value (:obj:`datetime.timedelta`): The timedelta value to process.
        attribute (:obj:`str`): The name of the attribute at the caller scope, used for
            warning messages.

    Returns:
        - :obj:`None` if :paramref:`value` is None.
        - :obj:`datetime.timedelta` if `PTB_TIMEDELTA=true` or ``PTB_TIMEDELTA=1``.
        - :obj:`int` if the total seconds is a whole number.
        - float: otherwise.
    """
    if value is None:
        return None
    if os.getenv("PTB_TIMEDELTA", "false").lower().strip() in ["true", "1"]:
        return value
    warn(
        PTBDeprecationWarning(
            "v22.2",
            f"In a future major version attribute `{attribute}` will be of type"
            " `datetime.timedelta`. You can opt-in early by setting `PTB_TIMEDELTA=true`"
            " or ``PTB_TIMEDELTA=1`` as an environment variable.",
        ),
        stacklevel=2,
    )
    return (
        int(seconds)  # type: ignore[return-value]
        if (seconds := value.total_seconds()).is_integer()
        else seconds
    )
