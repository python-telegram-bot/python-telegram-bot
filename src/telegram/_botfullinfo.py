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
"""This module contains an object that represents the full information about the bot itself."""

from telegram._telegramobject import TelegramObject
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class BotFullInfo(TelegramObject):
    """This object contains full information about the bot itself.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`id` is equal.

    Note:
        This class is not a subclass of :class:`telegram.User`. In particular, an object of this
        class is not considered equal to a :class:`telegram.User` with the same :attr:`id`. To
        check whether a user, e.g. :attr:`telegram.Message.from_user`, is the bot itself,
        compare the :attr:`id` attributes instead.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`int`): Unique identifier for this bot.
        is_bot (:obj:`bool`): Always :obj:`True`.
        first_name (:obj:`str`): Bot's first name.
        can_join_groups (:obj:`bool`): :obj:`True`, if the bot can be added to groups.
        can_read_all_group_messages (:obj:`bool`): :obj:`True`, if
            `privacy mode <https://core.telegram.org/bots/features#privacy-mode>`_ is disabled for
            the bot.
        supports_guest_queries (:obj:`bool`): :obj:`True`, if the bot supports guest queries from
            chats it is not a member of.
        supports_inline_queries (:obj:`bool`): :obj:`True`, if the bot supports inline queries.
        needs_inline_query_location (:obj:`bool`): :obj:`True`, if the bot requests the location
            of the user with every inline query.
        can_connect_to_business (:obj:`bool`): :obj:`True`, if the bot can be connected to a user
            account to manage it.
        has_main_web_app (:obj:`bool`): :obj:`True`, if the bot has a main Web App.
        has_topics_enabled (:obj:`bool`): :obj:`True`, if the bot has forum topic mode enabled in
            private chats.
        allows_users_to_create_topics (:obj:`bool`): :obj:`True`, if the bot allows users to
            create and delete topics in private chats.
        has_topic_sidebar (:obj:`bool`): :obj:`True`, if topics in private chats with the bot are
            shown in a sidebar.
        can_manage_bots (:obj:`bool`): :obj:`True`, if other bots can be created to be controlled
            by the bot.
        supports_join_request_queries (:obj:`bool`): :obj:`True`, if the bot supports join request
            queries and can be assigned to process them.
        username (:obj:`str`, optional): Bot's username.
        active_usernames (Sequence[:obj:`str`], optional): If non-empty, the list of all active
            usernames of the bot.
        inline_query_placeholder (:obj:`str`, optional): Placeholder for inline queries, which is
            shown in the input field after the bot's username. Omitted if the default placeholder
            is used.
    """

    # Required
    id: int = tg_field(compare=True)
    is_bot: bool = tg_field()
    first_name: str = tg_field()
    can_join_groups: bool = tg_field()
    can_read_all_group_messages: bool = tg_field()
    supports_guest_queries: bool = tg_field()
    supports_inline_queries: bool = tg_field()
    needs_inline_query_location: bool = tg_field()
    can_connect_to_business: bool = tg_field()
    has_main_web_app: bool = tg_field()
    has_topics_enabled: bool = tg_field()
    allows_users_to_create_topics: bool = tg_field()
    has_topic_sidebar: bool = tg_field()
    can_manage_bots: bool = tg_field()
    supports_join_request_queries: bool = tg_field()
    # Optional
    username: str | None = tg_field(default=None)
    active_usernames: tuple[str, ...] = tg_field(default=None, converter=parse_sequence_arg)
    inline_query_placeholder: str | None = tg_field(default=None)
