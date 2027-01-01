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
"""This module contains the classes that represent Telegram InputWidgetMessageContent."""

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

    Note:
        Currently, widgets can't be sent in response to inline queries in the production
        environment.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`html` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        html (:obj:`str`): HTML code of the widget,
            :tg-const:`telegram.constants.WidgetLimit.MIN_HTML_LENGTH`-
            :tg-const:`telegram.constants.WidgetLimit.MAX_HTML_LENGTH` bytes. The code must not
            exceed :tg-const:`telegram.constants.WidgetLimit.MAX_COMPRESSED_HTML_LENGTH` bytes
            when compressed by ``zlib`` with the maximum compression level.
        width (:obj:`int`, optional): Width of the widget in logical pixels; omit if the widget
            must occupy the whole width of the message bubble. The width is clamped by the app to
            the range from :tg-const:`telegram.constants.WidgetLimit.MIN_WIDTH` to the maximum
            width of the message bubble.
        height (:obj:`int`, optional): Height of the widget in logical pixels; omit if the height
            of the widget isn't fixed. The height is clamped by the app to the range
            :tg-const:`telegram.constants.WidgetLimit.MIN_HEIGHT`-
            :tg-const:`telegram.constants.WidgetLimit.MAX_HEIGHT`.
        public_data (:obj:`str`, optional): Public data of the widget,
            0-:tg-const:`telegram.constants.WidgetLimit.MAX_DATA_LENGTH` bytes, which will be
            available wherever the widget is shown. If the widget is shared, then all messages
            with it will have the same public data.
        chat_data (:obj:`str`, optional): Data of the widget, which is specific to the message,
            0-:tg-const:`telegram.constants.WidgetLimit.MAX_DATA_LENGTH` bytes.
        caption (:obj:`str`, optional): Widget caption,
            0-:tg-const:`telegram.constants.MessageLimit.CAPTION_LENGTH` characters after
            entities parsing.
        parse_mode (:obj:`str`, optional): |parse_mode|
        caption_entities (Sequence[:class:`telegram.MessageEntity`], optional):
            |caption_entities|
        show_caption_above_media (:obj:`bool`, optional): Pass :obj:`True`, if the caption must
            be shown above the widget.
        allow_queries (:obj:`bool`, optional): Pass :obj:`True` to allow the widget to send
            queries to the bot.
        is_shared (:obj:`bool`, optional): Pass :obj:`True` to create a shared widget. Each
            message sent from the result creates a separate shared widget, whose identifier is
            received by the bot only in the field :attr:`telegram.WidgetQuery.widget_id` of
            queries from the widget. To send an existing shared widget in response to an inline
            query, use :class:`telegram.InputSharedWidgetMessageContent` instead.
    """

    # Required
    html: str = tg_field(compare=True)
    # Optional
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
