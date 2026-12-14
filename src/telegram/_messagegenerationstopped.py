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
"""This module contains an object that represents a Telegram MessageGenerationStopped."""

from telegram._chat import Chat
from telegram._telegramobject import TelegramObject
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class MessageGenerationStopped(TelegramObject):
    """This object describes an update about a user stopping message generation.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`chat`, :attr:`draft_id` and :attr:`message_thread_id` are
    equal.

    .. versionadded:: NEXT.VERSION

    Args:
        chat (:class:`telegram.Chat`): Chat in which the message is generated.
        draft_id (:obj:`int`): Unique identifier of the message draft which was stopped.
        message_thread_id (:obj:`int`, optional): Unique identifier of the message thread in
            which the message is generated.
    """

    # Required
    chat: Chat = tg_field(compare=True)
    draft_id: int = tg_field(compare=True)
    # Optional
    message_thread_id: int | None = tg_field(compare=True, default=None)
