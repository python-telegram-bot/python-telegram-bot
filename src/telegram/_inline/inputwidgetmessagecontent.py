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
"""This module contains the classes that represent Telegram Input(Shared)WidgetMessageContent."""

from collections.abc import Sequence

from telegram._inline.inputmessagecontent import InputMessageContent
from telegram._messageentity import MessageEntity
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._utils.defaultvalue import DEFAULT_NONE
from telegram._utils.types import ODVInput


@tg_dataclass()
class InputWidgetMessageContent(InputMessageContent):
    """Represents the content of a message with an HTML widget to be sent as the result of an
    inline query.

    .. versionadded:: NEXT.VERSION

    Args:
        html (:obj:`str`): HTML code of the widget, 1-32768 bytes.
        width (:obj:`int`, optional): Width of the widget in logical pixels.
        height (:obj:`int`, optional): Height of the widget in logical pixels.
        public_data (:obj:`str`, optional): Public data of the widget, 0-1024 bytes.
        chat_data (:obj:`str`, optional): Data of the widget, specific to the message, 0-1024 bytes.
        caption (:obj:`str`, optional): Widget caption, 0-1024 characters after entities parsing.
        parse_mode (:obj:`str`, optional): |parse_mode|
        caption_entities (Sequence[:class:`telegram.MessageEntity`], optional): List of special
            entities that appear in the caption.
        show_caption_above_media (:obj:`bool`, optional): Pass :obj:`True` if the caption must be
            shown above the widget.
        allow_queries (:obj:`bool`, optional): Pass :obj:`True` to allow the widget to send queries
            to the bot.
        is_shared (:obj:`bool`, optional): Pass :obj:`True` to create a shared widget.
    """

    html: str = tg_field(compare=True)
    width: int | None = tg_field(default=None)
    height: int | None = tg_field(default=None)
    public_data: str | None = tg_field(default=None)
    chat_data: str | None = tg_field(default=None)
    caption: str | None = tg_field(default=None)
    parse_mode: ODVInput[str] = tg_field(default=DEFAULT_NONE)
    caption_entities: tuple[MessageEntity, ...] = tg_field(
        default=None, converter=parse_sequence_arg
    )
    show_caption_above_media: bool | None = tg_field(default=None)
    allow_queries: bool | None = tg_field(default=None)
    is_shared: bool | None = tg_field(default=None)


@tg_dataclass()
class InputSharedWidgetMessageContent(InputMessageContent):
    """Represents the content of a message with a shared widget to be sent as the result of an
    inline query.

    .. versionadded:: NEXT.VERSION

    Args:
        widget_id (:obj:`str`): Unique identifier of the shared widget created by the bot.
        chat_data (:obj:`str`, optional): Data of the widget, specific to the message, 0-1024 bytes.
        caption (:obj:`str`, optional): Widget caption, 0-1024 characters after entities parsing.
        parse_mode (:obj:`str`, optional): |parse_mode|
        caption_entities (Sequence[:class:`telegram.MessageEntity`], optional): List of special
            entities that appear in the caption.
        show_caption_above_media (:obj:`bool`, optional): Pass :obj:`True` if the caption must be
            shown above the widget.
    """

    widget_id: str = tg_field(compare=True)
    chat_data: str | None = tg_field(default=None)
    caption: str | None = tg_field(default=None)
    parse_mode: ODVInput[str] = tg_field(default=DEFAULT_NONE)
    caption_entities: tuple[MessageEntity, ...] = tg_field(
        default=None, converter=parse_sequence_arg
    )
    show_caption_above_media: bool | None = tg_field(default=None)
