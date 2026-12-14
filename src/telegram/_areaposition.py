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
# along with this program. If not, see [http://www.gnu.org/licenses/].
"""This module contains the AreaPosition class."""

from telegram._telegramobject import TelegramObject
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class AreaPosition(TelegramObject):
    """Describes the position of a rectangle area on a story media or a TON wallet card.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if all of their attributes are equal.

    .. versionadded:: 22.1

    .. deprecated:: NEXT.VERSION
        The old name :class:`telegram.StoryAreaPosition` is deprecated. Use
        :class:`telegram.AreaPosition` instead.

    Args:
        x_percentage (:obj:`float`): The abscissa of the area's center, as a percentage of the
            media or the card width.
        y_percentage (:obj:`float`): The ordinate of the area's center, as a percentage of the
            media or the card height.
        width_percentage (:obj:`float`): The width of the area's rectangle, as a percentage of the
            media or the card width.
        height_percentage (:obj:`float`): The height of the area's rectangle, as a percentage of
            the media or the card height.
        rotation_angle (:obj:`float`): The clockwise rotation angle of the rectangle, in degrees;
            0-:tg-const:`~telegram.constants.StoryAreaPositionLimit.MAX_ROTATION_ANGLE`.
        corner_radius_percentage (:obj:`float`): The radius of the rectangle corner rounding, as a
            percentage of the media or the card width.
    """

    x_percentage: float = tg_field(compare=True)
    y_percentage: float = tg_field(compare=True)
    width_percentage: float = tg_field(compare=True)
    height_percentage: float = tg_field(compare=True)
    rotation_angle: float = tg_field(compare=True)
    corner_radius_percentage: float = tg_field(compare=True)
