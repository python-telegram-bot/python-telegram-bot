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
"""This module contains helper functions related to parsing arguments for classes and methods.

Warning:
    Contents of this module are intended to be used internally by the library and *not* by the
    user. Changes to this module are not considered breaking changes and may not be documented in
    the changelog.
"""

import datetime as dtm
from collections.abc import Sequence
from typing import TYPE_CHECKING, TypeVar, overload

from telegram._linkpreviewoptions import LinkPreviewOptions
from telegram._utils.files import parse_file_input
from telegram._utils.types import FileInput, ODVInput, TimePeriod

if TYPE_CHECKING:
    from telegram._files.inputfile import InputFile

T = TypeVar("T")


def parse_sequence_arg(arg: Sequence[T] | None) -> tuple[T, ...]:
    """Parses an optional sequence into a tuple

    Args:
        arg (:obj:`Sequence`): The sequence to parse.

    Returns:
        :obj:`Tuple`: The sequence converted to a tuple or an empty tuple.
    """
    return tuple(arg) if arg else ()


@overload
def int_to_timedelta(arg: None) -> None: ...
@overload
def int_to_timedelta(arg: TimePeriod) -> dtm.timedelta: ...


def int_to_timedelta(arg: TimePeriod | None) -> dtm.timedelta | None:
    """Parses an optional time period in seconds into a timedelta

    Args:
        arg (:obj:`int` | :class:`datetime.timedelta`, optional): The time period to parse.

    Returns:
        :obj:`timedelta`: The time period converted to a timedelta object or :obj:`None`.
    """
    return float_to_timedelta(arg)


def float_to_timedelta(arg: float | dtm.timedelta | None) -> dtm.timedelta | None:
    """See :func:`int_to_timedelta`."""
    if arg is None or isinstance(arg, dtm.timedelta):
        return arg
    return dtm.timedelta(seconds=arg)


def parse_lpo_and_dwpp(
    disable_web_page_preview: bool | None, link_preview_options: ODVInput[LinkPreviewOptions]
) -> ODVInput[LinkPreviewOptions]:
    """Wrapper around warn_about_deprecated_arg_return_new_arg. Takes care of converting
    disable_web_page_preview to LinkPreviewOptions.
    """
    if disable_web_page_preview is not None and link_preview_options:
        raise ValueError(
            "Parameters `disable_web_page_preview` and `link_preview_options` are mutually "
            "exclusive."
        )

    if disable_web_page_preview is not None:
        link_preview_options = LinkPreviewOptions(is_disabled=disable_web_page_preview)

    return link_preview_options


def parse_file_arg(arg: FileInput) -> "str | InputFile":
    """Parses input for sending files. See :func:`~telegram._utils.files.parse_file_input`.

    Args:
        arg (:obj:`str` | :obj:`bytes` | :term:`file object` | :class:`~telegram.InputFile`): The
            file input to parse.

    Returns:
        :obj:`str` | :class:`telegram.InputFile`
    """
    # local_mode=True: these objects are built without a bot, so the setting is unknown and we
    # want things to work in local mode.
    return parse_file_input(arg, attach=True, local_mode=True)
