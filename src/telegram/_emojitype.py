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
"""This module contains objects describing an emoji."""

from typing import ClassVar

from telegram import constants
from telegram._telegramobject import TelegramObject
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class EmojiType(TelegramObject):
    """This object describes an emoji.
    Currently, it can be one of :class:`telegram.EmojiTypeEmoji` or
    :class:`telegram.EmojiTypeCustomEmoji`.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        type (:obj:`str`): Type of the emoji. Can be :attr:`~telegram.EmojiType.EMOJI` or
            :attr:`~telegram.EmojiType.CUSTOM_EMOJI`.
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "emoji": "EmojiTypeEmoji",
            "custom_emoji": "EmojiTypeCustomEmoji",
        },
    )

    EMOJI: ClassVar[constants.EmojiType] = constants.EmojiType.EMOJI
    """:const:`telegram.constants.EmojiType.EMOJI`"""
    CUSTOM_EMOJI: ClassVar[constants.EmojiType] = constants.EmojiType.CUSTOM_EMOJI
    """:const:`telegram.constants.EmojiType.CUSTOM_EMOJI`"""

    type: str = tg_field(compare=True, enum=constants.EmojiType)


@tg_dataclass()
class EmojiTypeEmoji(EmojiType):
    """A regular emoji.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`emoji` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        emoji (:obj:`str`): The emoji.

    Attributes:
        type (:obj:`str`): Type of the emoji, always :tg-const:`telegram.EmojiType.EMOJI`.
    """

    type: str = tg_field(init=False, default=EmojiType.EMOJI)
    emoji: str = tg_field(compare=True)


@tg_dataclass()
class EmojiTypeCustomEmoji(EmojiType):
    """A custom emoji.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`custom_emoji_id` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        custom_emoji_id (:obj:`str`): Identifier of the custom emoji. Use
            :meth:`telegram.Bot.get_custom_emoji_stickers` to get full information about the
            sticker.

    Attributes:
        type (:obj:`str`): Type of the emoji, always :tg-const:`telegram.EmojiType.CUSTOM_EMOJI`.
    """

    type: str = tg_field(init=False, default=EmojiType.CUSTOM_EMOJI)
    custom_emoji_id: str = tg_field(compare=True)
