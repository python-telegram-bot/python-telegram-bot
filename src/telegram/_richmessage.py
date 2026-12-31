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
"""This module contains the classes that represent Telegram rich messages."""

from telegram._files.inputmedia import (
    InputMediaAnimation,
    InputMediaAudio,
    InputMediaDocument,
    InputMediaPhoto,
    InputMediaVideo,
    InputMediaVoiceNote,
)
from telegram._inputrichblock import InputRichBlock
from telegram._richblock import RichBlock
from telegram._telegramobject import TelegramObject
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class RichMessage(TelegramObject):
    """Rich formatted message.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`blocks` and :attr:`is_rtl` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.RichBlock`]): Content of the message.
            |sequenceclassargs|
        is_rtl (:obj:`bool`, optional): :obj:`True`, if the rich message must be shown
            right-to-left.
    """

    # Required
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    is_rtl: bool | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichMessageMedia(TelegramObject):
    """Describes a media element embedded in an outgoing rich message.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`id` and :attr:`media` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`str`): Unique identifier of the media used in a ``tg://photo?id=``,
            ``tg://video?id=``, ``tg://document?id=``, or ``tg://audio?id=`` link.
            :tg-const:`telegram.constants.InputRichMessageMediaLimit.MIN_ID_LENGTH`-
            :tg-const:`telegram.constants.InputRichMessageMediaLimit.MAX_ID_LENGTH` characters,
            only ``A-Z``, ``a-z``, ``0-9``, ``_`` and ``-`` are allowed.
        media (:class:`telegram.InputMediaAnimation` | :class:`telegram.InputMediaAudio` | \
            :class:`telegram.InputMediaDocument` | :class:`telegram.InputMediaPhoto` | \
            :class:`telegram.InputMediaVideo` | :class:`telegram.InputMediaVoiceNote`): The media
            to be sent. Everything except the media itself and its properties is ignored.
    """

    # Required
    id: str = tg_field(compare=True)
    media: (
        InputMediaAnimation
        | InputMediaAudio
        | InputMediaDocument
        | InputMediaPhoto
        | InputMediaVideo
        | InputMediaVoiceNote
    ) = tg_field(compare=True)


@tg_dataclass()
class InputRichMessage(TelegramObject):
    """Describes a rich message to be sent. Exactly one of the fields :paramref:`html`,
    :paramref:`markdown`, or :paramref:`blocks` must be used.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`blocks`, :attr:`html`, :attr:`markdown`, :attr:`media`,
    :attr:`is_rtl` and :attr:`skip_entity_detection` are equal.

    Note:
        If your bot allows for arbitrary callback data, only the
        :attr:`~telegram.RichMessageButton.callback_data` of buttons in :paramref:`blocks` is
        stored. The data of callback buttons declared in :paramref:`html` or :paramref:`markdown`
        is sent as is, and a press on such a button will have a
        :class:`telegram.ext.InvalidCallbackData` as :attr:`telegram.CallbackQuery.data`.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.InputRichBlock`], optional): Content of the rich message
            to send described as a list of blocks. |sequenceclassargs|
        html (:obj:`str`, optional): Content of the rich message to send described using HTML
            formatting. See `rich message formatting options
            <https://core.telegram.org/bots/api#rich-message-formatting-options>`_ for more
            details. Use the :paramref:`media` field to specify the media used in the message.
        markdown (:obj:`str`, optional): Content of the rich message to send described using
            Markdown formatting. See `rich message formatting options
            <https://core.telegram.org/bots/api#rich-message-formatting-options>`_ for more
            details. Use the :paramref:`media` field to specify the media used in the message.
        media (Sequence[:class:`telegram.InputRichMessageMedia`], optional): List of media that
            are specified in the :paramref:`markdown` or :paramref:`html` fields using
            ``tg://photo?id=``, ``tg://video?id=``, ``tg://document?id=``, and
            ``tg://audio?id=`` links. |sequenceclassargs|
        is_rtl (:obj:`bool`, optional): Pass :obj:`True` if the rich message must be shown
            right-to-left.
        skip_entity_detection (:obj:`bool`, optional): Pass :obj:`True` to skip automatic
            detection of entities (e.g., URLs, email addresses, username mentions, hashtags,
            cashtags, bot commands, or phone numbers) in the text.
    """

    # Optional
    blocks: tuple[InputRichBlock, ...] = tg_field(
        compare=True, default=None, converter=parse_sequence_arg
    )
    html: str | None = tg_field(compare=True, default=None)
    markdown: str | None = tg_field(compare=True, default=None)
    media: tuple[InputRichMessageMedia, ...] = tg_field(
        compare=True, default=None, converter=parse_sequence_arg
    )
    is_rtl: bool | None = tg_field(compare=True, default=None)
    skip_entity_detection: bool | None = tg_field(compare=True, default=None)
