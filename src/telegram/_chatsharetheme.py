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
"""This module contains objects describing Telegram chat share themes."""

from typing import ClassVar

from telegram import constants
from telegram._emojitype import EmojiType
from telegram._telegramobject import TelegramObject
from telegram._uniquegift import UniqueGift, UniqueGiftBackdropColors
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class ChatShareTheme(TelegramObject):
    """This object describes the theme of the screen for sharing a link to a user or a chat.
    Currently, it can be one of :class:`telegram.ChatShareThemeEmoji` or
    :class:`telegram.ChatShareThemeUniqueGift`.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        type (:obj:`str`): Type of the theme. Can be :attr:`~telegram.ChatShareTheme.EMOJI` or
            :attr:`~telegram.ChatShareTheme.UNIQUE_GIFT`.
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "emoji": "ChatShareThemeEmoji",
            "unique_gift": "ChatShareThemeUniqueGift",
        },
    )

    EMOJI: ClassVar[constants.ChatShareThemeType] = constants.ChatShareThemeType.EMOJI
    """:const:`telegram.constants.ChatShareThemeType.EMOJI`"""
    UNIQUE_GIFT: ClassVar[constants.ChatShareThemeType] = constants.ChatShareThemeType.UNIQUE_GIFT
    """:const:`telegram.constants.ChatShareThemeType.UNIQUE_GIFT`"""

    type: str = tg_field(compare=True, enum=constants.ChatShareThemeType)


@tg_dataclass()
class ChatShareThemeUniqueGift(ChatShareTheme):
    """The theme based on a unique gift owned by the user or the chat.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`gift` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        gift (:class:`telegram.UniqueGift`): The gift.

    Attributes:
        type (:obj:`str`): Type of the theme,
            always :tg-const:`telegram.ChatShareTheme.UNIQUE_GIFT`.
    """

    type: str = tg_field(init=False, default=ChatShareTheme.UNIQUE_GIFT)
    gift: UniqueGift = tg_field(compare=True)


@tg_dataclass()
class ChatShareThemeEmoji(ChatShareTheme):
    """The theme with emoji placed on a background.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`emojis` and :attr:`background_backdrop_id` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        emojis (Sequence[:class:`telegram.EmojiType`]): The emoji;
            0-:tg-const:`telegram.ChatShareThemeEmoji.MAX_EMOJIS` regular or custom emoji.
        background_backdrop_id (:obj:`int`, optional): Identifier of the backdrop used as the
            background; omitted if the default background is used. Use
            :meth:`telegram.Bot.get_chat_share_theme_backdrops` to get details about the backdrop.

    Attributes:
        type (:obj:`str`): Type of the theme,
            always :tg-const:`telegram.ChatShareTheme.EMOJI`.
    """

    MAX_EMOJIS: ClassVar[constants.ChatShareThemeLimit] = constants.ChatShareThemeLimit.MAX_EMOJIS
    """:const:`telegram.constants.ChatShareThemeLimit.MAX_EMOJIS`"""

    type: str = tg_field(init=False, default=ChatShareTheme.EMOJI)
    emojis: tuple[EmojiType, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    background_backdrop_id: int | None = tg_field(default=None, compare=True)


@tg_dataclass()
class ChatShareThemeBackdrop(TelegramObject):
    """This object describes a backdrop, which can be used as the background of a theme of
    the screen for sharing a link to a user or a chat.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`id` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`int`): Unique identifier of the backdrop.
        name (:obj:`str`): Name of the backdrop.
        colors (:class:`telegram.UniqueGiftBackdropColors`): Colors of the backdrop.
    """

    id: int = tg_field(compare=True)
    name: str = tg_field()
    colors: UniqueGiftBackdropColors = tg_field()


@tg_dataclass()
class ChatShareThemeBackdrops(TelegramObject):
    """This object contains a list of backdrops, which can be used as the background of a
    theme of the screen for sharing a link to a user or a chat.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`backdrops` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        backdrops (Sequence[:class:`telegram.ChatShareThemeBackdrop`]): The list of backdrops.
    """

    backdrops: tuple[ChatShareThemeBackdrop, ...] = tg_field(
        compare=True, converter=parse_sequence_arg
    )
