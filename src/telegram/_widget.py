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
"""This module contains objects that represent Telegram Widgets and Widget Queries."""

from typing import ClassVar

from telegram._chat import Chat
from telegram._telegramobject import TelegramObject
from telegram._tonwallet import TonWalletCard
from telegram._user import User
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class Widget(TelegramObject):
    """This object describes an HTML widget.

    .. versionadded:: NEXT.VERSION

    Args:
        html (:obj:`str`): HTML code of the widget.
        id (:obj:`str`, optional): Unique identifier of the shared widget, which can be used to
            send the widget again using :meth:`telegram.Bot.send_shared_widget`; omitted if the
            widget isn't shared.
        width (:obj:`int`, optional): Width of the widget in logical pixels; omitted if the widget
            must occupy the whole width of the message bubble.
        height (:obj:`int`, optional): Height of the widget in logical pixels; omitted if the
            height of the widget isn't fixed.
        public_data (:obj:`str`, optional): Public data of the widget, which is available wherever
            the widget is shown. All messages with a shared widget have the same public data.
        chat_data (:obj:`str`, optional): Data of the widget, which is specific to the message.
    """

    html: str = tg_field()
    id: str | None = tg_field(compare=True, default=None)
    width: int | None = tg_field(default=None)
    height: int | None = tg_field(default=None)
    public_data: str | None = tg_field(default=None)
    chat_data: str | None = tg_field(default=None)


@tg_dataclass()
class WidgetQueryWallet(TelegramObject):
    """This object describes a TON wallet of the user, which is used in a query from a widget.

    .. versionadded:: NEXT.VERSION

    Args:
        address (:obj:`str`): Address of the wallet.
        amount (:obj:`str`): Balance of the wallet, in the smallest units of the cryptocurrency,
            as a decimal number.
        public_key (:obj:`str`, optional): Hex-encoded public key of the wallet; omitted if
            unknown.
        state_init (:obj:`str`, optional): Base64-encoded serialized ``StateInit`` of the wallet
            contract; omitted if and only if :attr:`public_key` is omitted.
    """

    address: str = tg_field(compare=True)
    amount: str = tg_field()
    public_key: str | None = tg_field(default=None)
    state_init: str | None = tg_field(default=None)


@tg_dataclass()
class WidgetQueryType(TelegramObject):
    """This object describes the type of a query from a widget. Currently, it can be one of:

    * :class:`telegram.WidgetQueryTypeData`
    * :class:`telegram.WidgetQueryTypeSignData`
    * :class:`telegram.WidgetQueryTypeSentTransaction`

    .. versionadded:: NEXT.VERSION
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "data": "WidgetQueryTypeData",
            "sign_data": "WidgetQueryTypeSignData",
            "sent_transaction": "WidgetQueryTypeSentTransaction",
        },
    )

    DATA: ClassVar[str] = "data"
    SIGN_DATA: ClassVar[str] = "sign_data"
    SENT_TRANSACTION: ClassVar[str] = "sent_transaction"

    type: str = tg_field(compare=True)


@tg_dataclass()
class WidgetQueryTypeData(WidgetQueryType):
    """The query contains data for the bot.

    .. versionadded:: NEXT.VERSION

    Args:
        wallet_card (:class:`telegram.TonWalletCard`, optional): TON wallet card of the user who
            sent the query, if it was sent to the bot along with the query.
    """

    type: str = tg_field(init=False, default=WidgetQueryType.DATA)
    wallet_card: TonWalletCard | None = tg_field(default=None)


@tg_dataclass()
class WidgetQueryTypeSignData(WidgetQueryType):
    """The query contains data signed by a TON wallet of the user who sent the query. The data is
    signed for the domain ``bot<bot_id>``, where ``<bot_id>`` is the identifier of the bot.

    .. versionadded:: NEXT.VERSION

    Args:
        wallet (:class:`telegram.WidgetQueryWallet`): The wallet that signed the data.
        sign_data (:obj:`str`): JSON-serialized signed data.
    """

    type: str = tg_field(init=False, default=WidgetQueryType.SIGN_DATA)
    wallet: WidgetQueryWallet = tg_field()
    sign_data: str = tg_field()


@tg_dataclass()
class WidgetQueryTypeSentTransaction(WidgetQueryType):
    """The query notifies the bot about a transaction sent from a TON wallet of the user who sent
    the query.

    .. versionadded:: NEXT.VERSION

    Args:
        wallet (:class:`telegram.WidgetQueryWallet`): The wallet from which the transaction was
            sent.
        msg_hash (:obj:`str`): Value of ``msg_hash`` of the transaction.
    """

    type: str = tg_field(init=False, default=WidgetQueryType.SENT_TRANSACTION)
    wallet: WidgetQueryWallet = tg_field()
    msg_hash: str = tg_field()


@tg_dataclass()
class WidgetQuery(TelegramObject):
    """This object represents an incoming query from a widget in a message sent by the bot or via
    the bot. Use :meth:`telegram.Bot.answer_widget_query` to answer the query.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`str`): Unique identifier for this query.
        from_user (:class:`telegram.User`): Sender.
        chat_instance (:obj:`str`): Global identifier, uniquely corresponding to the chat to which
            the message with the widget was sent.
        type (:class:`telegram.WidgetQueryType`): Type of the query.
        data (:obj:`str`): Data of the query, 1-64 bytes.
        chat (:class:`telegram.Chat`, optional): Chat with the message containing the widget;
            omitted if the widget is in an inline message.
        message_id (:obj:`int`, optional): Identifier of the message containing the widget; omitted
            if the widget is in an inline message.
        inline_message_id (:obj:`str`, optional): Identifier of the inline message containing the
            widget.
        chat_type (:obj:`str`, optional): For widgets in inline messages, type of the chat to which
            the message was sent.
        widget_id (:obj:`str`, optional): Unique identifier of the shared widget, which sent the
            query; omitted if the widget isn't shared.
    """

    id: str = tg_field(compare=True)
    from_user: User = tg_field()
    chat_instance: str = tg_field()
    type: WidgetQueryType = tg_field()
    data: str = tg_field()
    chat: Chat | None = tg_field(default=None)
    message_id: int | None = tg_field(default=None)
    inline_message_id: str | None = tg_field(default=None)
    chat_type: str | None = tg_field(default=None)
    widget_id: str | None = tg_field(default=None)


@tg_dataclass()
class SharedWidgetQuery(TelegramObject):
    """This object represents an incoming query from a forwarded message with a shared widget
    created by the bot. Use :meth:`telegram.Bot.answer_widget_query` to answer the query.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`str`): Unique identifier for this query.
        from_user (:class:`telegram.User`): Sender.
        type (:class:`telegram.WidgetQueryType`): Type of the query.
        data (:obj:`str`): Data of the query, 1-64 bytes.
        widget_id (:obj:`str`): Unique identifier of the shared widget, which sent the query.
    """

    id: str = tg_field(compare=True)
    from_user: User = tg_field()
    type: WidgetQueryType = tg_field()
    data: str = tg_field()
    widget_id: str = tg_field()
