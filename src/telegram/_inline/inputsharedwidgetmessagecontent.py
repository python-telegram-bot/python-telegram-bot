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
"""This module contains the classes that represent Telegram InputSharedWidgetMessageContent."""

from telegram._inline.inputmessagecontent import InputMessageContent
from telegram._messageentity import MessageEntity
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._utils.defaultvalue import DEFAULT_NONE
from telegram._utils.types import ODVInput


@tg_dataclass()
class InputSharedWidgetMessageContent(InputMessageContent):
    """Represents the content of a message with a shared widget to be sent as the result of an
    inline query.

    Note:
        Currently, widgets can't be sent in response to inline queries in the production
        environment.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`widget_id` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        widget_id (:obj:`str`): Unique identifier of the shared widget created by the bot.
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
    """

    # Required
    widget_id: str = tg_field(compare=True)
    # Optional
    chat_data: str | None = tg_field(default=None)
    caption: str | None = tg_field(default=None)
    parse_mode: ODVInput[str] = tg_field(default=DEFAULT_NONE)
    caption_entities: tuple[MessageEntity, ...] = tg_field(
        default=None, converter=parse_sequence_arg
    )
    show_caption_above_media: bool | None = tg_field(default=None)
