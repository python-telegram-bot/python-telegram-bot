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
"""This module contains objects related to HTML widgets."""

from typing import ClassVar

from telegram import constants
from telegram._chat import Chat
from telegram._telegramobject import TelegramObject
from telegram._tonwallet import TonWalletCard
from telegram._user import User
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._utils.defaultvalue import DEFAULT_NONE
from telegram._utils.types import JSONDict, ODVInput, TimePeriod


@tg_dataclass()
class Widget(TelegramObject):
    """This object describes an HTML widget.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`html`, :attr:`id`, :attr:`width`, :attr:`height`,
    :attr:`public_data` and :attr:`chat_data` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        html (:obj:`str`): HTML code of the widget.
        id (:obj:`str`, optional): Unique identifier of the shared widget, which can be used to
            send the widget again using the method :meth:`telegram.Bot.send_shared_widget`;
            omitted if the widget isn't shared.
        width (:obj:`int`, optional): Width of the widget in logical pixels; omitted if the widget
            must occupy the whole width of the message bubble.
        height (:obj:`int`, optional): Height of the widget in logical pixels; omitted if the
            height of the widget isn't fixed.
        public_data (:obj:`str`, optional): Public data of the widget, which is available
            wherever the widget is shown. All messages with a shared widget have the same public
            data.
        chat_data (:obj:`str`, optional): Data of the widget, which is specific to the message.
    """

    # Required
    html: str = tg_field(compare=True)
    # Optional
    id: str | None = tg_field(compare=True, default=None)
    width: int | None = tg_field(compare=True, default=None)
    height: int | None = tg_field(compare=True, default=None)
    public_data: str | None = tg_field(compare=True, default=None)
    chat_data: str | None = tg_field(compare=True, default=None)


@tg_dataclass()
class WidgetQueryWallet(TelegramObject):
    """This object describes a TON wallet of the user, which is used in a query from a widget.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`address` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        address (:obj:`str`): Address of the wallet.
        amount (:obj:`str`): Balance of the wallet, in the smallest units of the cryptocurrency, as
            a decimal number.
        public_key (:obj:`str`, optional): Hex-encoded public key of the wallet; omitted if
            unknown.
        state_init (:obj:`str`, optional): Base64-encoded serialized ``StateInit`` of the wallet
            contract; omitted if and only if :attr:`public_key` is omitted.
    """

    # Required
    address: str = tg_field(compare=True)
    amount: str = tg_field()
    # Optional
    public_key: str | None = tg_field(default=None)
    state_init: str | None = tg_field(default=None)


@tg_dataclass()
class WidgetQueryType(TelegramObject):
    """This object describes the type of a query from a widget. Currently, it can be one of:

    * :class:`telegram.WidgetQueryTypeData`
    * :class:`telegram.WidgetQueryTypeSignData`
    * :class:`telegram.WidgetQueryTypeSentTransaction`

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        type (:obj:`str`): Type of the query.
    """

    DATA: ClassVar[str] = constants.WidgetQueryTypeType.DATA
    """:const:`telegram.constants.WidgetQueryTypeType.DATA`"""
    SIGN_DATA: ClassVar[str] = constants.WidgetQueryTypeType.SIGN_DATA
    """:const:`telegram.constants.WidgetQueryTypeType.SIGN_DATA`"""
    SENT_TRANSACTION: ClassVar[str] = constants.WidgetQueryTypeType.SENT_TRANSACTION
    """:const:`telegram.constants.WidgetQueryTypeType.SENT_TRANSACTION`"""

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "data": "WidgetQueryTypeData",
            "sign_data": "WidgetQueryTypeSignData",
            "sent_transaction": "WidgetQueryTypeSentTransaction",
        },
    )

    type: str = tg_field(compare=True, enum=constants.WidgetQueryTypeType)


@tg_dataclass()
class WidgetQueryTypeData(WidgetQueryType):
    """The query contains data for the bot.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        wallet_card (:class:`telegram.TonWalletCard`, optional): TON wallet card of the user who
            sent the query, if it was sent to the bot along with the query.

    Attributes:
        type (:obj:`str`): Type of the query, always :attr:`~telegram.WidgetQueryType.DATA`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=WidgetQueryType.DATA)
    # Optional
    wallet_card: TonWalletCard | None = tg_field(default=None)


@tg_dataclass()
class WidgetQueryTypeSignData(WidgetQueryType):
    """The query contains data signed by a TON wallet of the user who sent the query. The data is
    signed for the domain ``bot<bot_id>``, where ``<bot_id>`` is the identifier of the bot.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`sign_data` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        wallet (:class:`telegram.WidgetQueryWallet`): The wallet that signed the data.
        sign_data (:obj:`str`): JSON-serialized signed data.

    Attributes:
        type (:obj:`str`): Type of the query, always
            :attr:`~telegram.WidgetQueryType.SIGN_DATA`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=WidgetQueryType.SIGN_DATA)
    # Required
    wallet: WidgetQueryWallet = tg_field()
    sign_data: str = tg_field(compare=True)


@tg_dataclass()
class WidgetQueryTypeSentTransaction(WidgetQueryType):
    """The query notifies the bot about a transaction sent from a TON wallet of the user who sent
    the query.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`msg_hash` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        wallet (:class:`telegram.WidgetQueryWallet`): The wallet from which the transaction was
            sent.
        msg_hash (:obj:`str`): Value of ``msg_hash`` of the transaction.

    Attributes:
        type (:obj:`str`): Type of the query, always
            :attr:`~telegram.WidgetQueryType.SENT_TRANSACTION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=WidgetQueryType.SENT_TRANSACTION)
    # Required
    wallet: WidgetQueryWallet = tg_field()
    msg_hash: str = tg_field(compare=True)


@tg_dataclass()
class WidgetQuery(TelegramObject):
    """This object represents an incoming query from a widget in a message sent by the bot or
    via the bot. Use :meth:`telegram.Bot.answer_widget_query` to answer the query. Each user can
    send at most :tg-const:`telegram.constants.WidgetLimit.MAX_QUERIES_PER_PERIOD` queries per
    :tg-const:`telegram.constants.WidgetLimit.QUERIES_PERIOD` seconds to the bot from all its
    widgets.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`id` is equal.

    Note:
        In Python :keyword:`from` is a reserved word. Use :paramref:`from_user` instead.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`str`): Unique identifier for this query.
        from_user (:class:`telegram.User`): Sender.
        chat_instance (:obj:`str`): Global identifier, uniquely corresponding to the chat to which
            the message with the widget was sent.
        type (:class:`telegram.WidgetQueryType`): Type of the query.
        data (:obj:`str`): Data of the query,
            :tg-const:`telegram.constants.WidgetLimit.MIN_QUERY_DATA_LENGTH`-
            :tg-const:`telegram.constants.WidgetLimit.MAX_QUERY_DATA_LENGTH` bytes.
        chat (:class:`telegram.Chat`, optional): Chat with the message containing the widget;
            omitted if the widget is in an inline message.
        message_id (:obj:`int`, optional): Identifier of the message containing the widget;
            omitted if the widget is in an inline message.
        inline_message_id (:obj:`str`, optional): Identifier of the inline message containing the
            widget.
        chat_type (:obj:`str`, optional): For widgets in inline messages, type of the chat to which
            the message was sent. Can be either :tg-const:`telegram.Chat.SENDER` for a
            private chat with the inline query sender,
            :tg-const:`telegram.Chat.PRIVATE`, :tg-const:`telegram.Chat.GROUP`,
            :tg-const:`telegram.Chat.SUPERGROUP` or :tg-const:`telegram.Chat.CHANNEL`.
        widget_id (:obj:`str`, optional): Unique identifier of the shared widget, which sent the
            query; omitted if the widget isn't shared.
    """

    # Required
    id: str = tg_field(compare=True)
    from_user: User = tg_field()
    chat_instance: str = tg_field()
    type: WidgetQueryType = tg_field()
    data: str = tg_field()
    # Optional
    chat: Chat | None = tg_field(default=None)
    message_id: int | None = tg_field(default=None)
    inline_message_id: str | None = tg_field(default=None)
    chat_type: str | None = tg_field(default=None)
    widget_id: str | None = tg_field(default=None)

    async def answer(
        self,
        data: str | None = None,
        *,
        read_timeout: ODVInput[float] = DEFAULT_NONE,
        write_timeout: ODVInput[float] = DEFAULT_NONE,
        connect_timeout: ODVInput[float] = DEFAULT_NONE,
        pool_timeout: ODVInput[float] = DEFAULT_NONE,
        api_kwargs: JSONDict | None = None,
    ) -> bool:
        """Shortcut for::

             await bot.answer_widget_query(
                 widget_query_id=update.widget_query.id, *args, **kwargs
             )

        For the documentation of the arguments, please see
        :meth:`telegram.Bot.answer_widget_query`.

        Returns:
            :obj:`bool`: On success, :obj:`True` is returned.
        """
        return await self.get_bot().answer_widget_query(
            widget_query_id=self.id,
            data=data,
            read_timeout=read_timeout,
            write_timeout=write_timeout,
            connect_timeout=connect_timeout,
            pool_timeout=pool_timeout,
            api_kwargs=api_kwargs,
        )

    async def edit_message_widget_data(
        self,
        public_data: str | None = None,
        chat_data: str | None = None,
        *,
        read_timeout: ODVInput[float] = DEFAULT_NONE,
        write_timeout: ODVInput[float] = DEFAULT_NONE,
        connect_timeout: ODVInput[float] = DEFAULT_NONE,
        pool_timeout: ODVInput[float] = DEFAULT_NONE,
        api_kwargs: JSONDict | None = None,
    ) -> bool:
        """Shortcut for::

            await bot.edit_message_widget_data(
                chat_id=update.widget_query.chat.id,
                message_id=update.widget_query.message_id,
                *args, **kwargs
            )

        or, for inline messages::

            await bot.edit_message_widget_data(
                inline_message_id=update.widget_query.inline_message_id, *args, **kwargs
            )

        For the documentation of the arguments, please see
        :meth:`telegram.Bot.edit_message_widget_data`.

        Returns:
            :obj:`bool`: On success, :obj:`True` is returned.
        """
        return await self.get_bot().edit_message_widget_data(
            chat_id=self.chat.id if self.chat else None,
            message_id=self.message_id,
            inline_message_id=self.inline_message_id,
            public_data=public_data,
            chat_data=chat_data,
            read_timeout=read_timeout,
            write_timeout=write_timeout,
            connect_timeout=connect_timeout,
            pool_timeout=pool_timeout,
            api_kwargs=api_kwargs,
        )


@tg_dataclass()
class SharedWidgetQuery(TelegramObject):
    """This object represents an incoming query from a forwarded message with a shared widget
    created by the bot. Use :meth:`telegram.Bot.answer_widget_query` to answer the query. Each
    user can send at most :tg-const:`telegram.constants.WidgetLimit.MAX_QUERIES_PER_PERIOD`
    queries per :tg-const:`telegram.constants.WidgetLimit.QUERIES_PERIOD` seconds to the bot from
    all its widgets.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`id` is equal.

    Note:
        In Python :keyword:`from` is a reserved word. Use :paramref:`from_user` instead.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`str`): Unique identifier for this query.
        from_user (:class:`telegram.User`): Sender.
        type (:class:`telegram.WidgetQueryType`): Type of the query.
        data (:obj:`str`): Data of the query,
            :tg-const:`telegram.constants.WidgetLimit.MIN_QUERY_DATA_LENGTH`-
            :tg-const:`telegram.constants.WidgetLimit.MAX_QUERY_DATA_LENGTH` bytes.
        widget_id (:obj:`str`): Unique identifier of the shared widget, which sent the query.
    """

    # Required
    id: str = tg_field(compare=True)
    from_user: User = tg_field()
    type: WidgetQueryType = tg_field()
    data: str = tg_field()
    widget_id: str = tg_field()

    async def answer(
        self,
        data: str | None = None,
        *,
        read_timeout: ODVInput[float] = DEFAULT_NONE,
        write_timeout: ODVInput[float] = DEFAULT_NONE,
        connect_timeout: ODVInput[float] = DEFAULT_NONE,
        pool_timeout: ODVInput[float] = DEFAULT_NONE,
        api_kwargs: JSONDict | None = None,
    ) -> bool:
        """Shortcut for::

             await bot.answer_widget_query(
                 widget_query_id=update.shared_widget_query.id, *args, **kwargs
             )

        For the documentation of the arguments, please see
        :meth:`telegram.Bot.answer_widget_query`.

        Returns:
            :obj:`bool`: On success, :obj:`True` is returned.
        """
        return await self.get_bot().answer_widget_query(
            widget_query_id=self.id,
            data=data,
            read_timeout=read_timeout,
            write_timeout=write_timeout,
            connect_timeout=connect_timeout,
            pool_timeout=pool_timeout,
            api_kwargs=api_kwargs,
        )

    async def edit_shared_widget_data(
        self,
        public_data: str,
        cache_time: TimePeriod | None = None,
        *,
        read_timeout: ODVInput[float] = DEFAULT_NONE,
        write_timeout: ODVInput[float] = DEFAULT_NONE,
        connect_timeout: ODVInput[float] = DEFAULT_NONE,
        pool_timeout: ODVInput[float] = DEFAULT_NONE,
        api_kwargs: JSONDict | None = None,
    ) -> bool:
        """Shortcut for::

            await bot.edit_shared_widget_data(
                widget_id=update.shared_widget_query.widget_id, *args, **kwargs
            )

        For the documentation of the arguments, please see
        :meth:`telegram.Bot.edit_shared_widget_data`.

        Returns:
            :obj:`bool`: On success, :obj:`True` is returned.
        """
        return await self.get_bot().edit_shared_widget_data(
            widget_id=self.widget_id,
            public_data=public_data,
            cache_time=cache_time,
            read_timeout=read_timeout,
            write_timeout=write_timeout,
            connect_timeout=connect_timeout,
            pool_timeout=pool_timeout,
            api_kwargs=api_kwargs,
        )
