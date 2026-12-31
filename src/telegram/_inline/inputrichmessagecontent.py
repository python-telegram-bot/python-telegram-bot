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
"""This module contains the classes that represent Telegram InputRichMessageContent."""

from telegram._inline.inputmessagecontent import InputMessageContent
from telegram._richmessage import InputRichMessage
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class InputRichMessageContent(InputMessageContent):
    """Represents the content of a rich message to be sent as the result of an inline query.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`rich_message` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        rich_message (:class:`telegram.InputRichMessage`): The message to be sent. Only
            previously uploaded files may be used in the message.
    """

    # Required
    rich_message: InputRichMessage = tg_field(compare=True)
