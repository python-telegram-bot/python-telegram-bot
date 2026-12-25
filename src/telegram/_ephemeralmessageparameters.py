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
"""This module contains an object that represents the parameters of an ephemeral message."""

from telegram._telegramobject import TelegramObject
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class EphemeralMessageParameters(TelegramObject):
    """Describes the parameters of an ephemeral message to be sent.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`receiver_user_id`, :attr:`callback_query_id` and
    :attr:`replace_callback_query_message` are equal.

    .. versionadded:: NEXT.VERSION

    Note:
        Any bot can send an ephemeral reply within 15 seconds of receiving a callback query
        or an ephemeral message. Pass :paramref:`callback_query_id` for a callback query or
        :attr:`telegram.ReplyParameters.ephemeral_message_id` for an incoming ephemeral message.
        Telegram sends the reply to the client that triggered the action.

        A bot that is a chat administrator can also send an ephemeral message to any non-bot
        member of the chat at any time without either identifier. In this case, the message
        may reach several of the user's active clients.

    .. seealso:: `Ephemeral Messages and Commands
        <https://core.telegram.org/bots/api#ephemeral-messages-and-commands>`__

    Args:
        receiver_user_id (:obj:`int`, optional): Identifier of the user who will receive the
            message; required unless the message is sent as an ephemeral reply to a callback
            query. If omitted, then the parameter ``chat_id`` of the method is ignored. If
            specified together with :paramref:`callback_query_id`, then it must be the identifier
            of the user who pressed the button. Must be omitted for messages sent in chats where
            the bot isn't a member, unless the message is a reply to an ephemeral message. It is
            not guaranteed that the user will receive the message, especially if they are offline.
        callback_query_id (:obj:`str`, optional): Identifier of the callback query which
            triggered the message, if any. If specified and :paramref:`receiver_user_id` is
            omitted, then the message is sent as an ephemeral reply to the callback query and will
            be shown only to the user who pressed the button. Ephemeral replies can't be sent to
            callback queries from messages in channel direct messages chats. The bot must still
            answer the callback query using :meth:`telegram.Bot.answer_callback_query`.
        replace_callback_query_message (:obj:`bool`, optional): Pass :obj:`True` if the ephemeral
            message must be shown in place of the original message. Must be :obj:`False` for
            callback queries from ephemeral messages, which must be edited using the regular
            ``edit_ephemeral_message_*`` methods.
    """

    receiver_user_id: int | None = tg_field(compare=True, default=None)
    callback_query_id: str | None = tg_field(compare=True, default=None)
    replace_callback_query_message: bool | None = tg_field(compare=True, default=None)
