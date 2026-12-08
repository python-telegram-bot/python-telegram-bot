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

from telegram._user import User
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass(eq=False)
class BotFullInfo(User):
    """This object contains full information about the bot itself. Returned by
    :meth:`telegram.Bot.get_me`.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`~telegram.User.id` is equal. For backwards compatibility,
    an object of this class is also considered equal to a :class:`telegram.User` with the same
    :attr:`~telegram.User.id`.

    Note:
        For backwards compatibility, this class inherits from :class:`telegram.User`. The
        attributes :attr:`~telegram.User.last_name`, :attr:`~telegram.User.language_code`,
        :attr:`~telegram.User.is_premium` and :attr:`~telegram.User.added_to_attachment_menu`
        are never set by Telegram for this class.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`int`): Unique identifier for this bot.
        is_bot (:obj:`bool`): Always :obj:`True`.
        first_name (:obj:`str`): Bot's first name.
        username (:obj:`str`, optional): Bot's username.
        can_join_groups (:obj:`bool`, optional): :obj:`True`, if the bot can be added to groups.
        can_read_all_group_messages (:obj:`bool`, optional): :obj:`True`, if privacy mode is
            disabled for the bot.
        supports_guest_queries (:obj:`bool`, optional): :obj:`True`, if the bot supports guest
            queries from chats it is not a member of.
        supports_inline_queries (:obj:`bool`, optional): :obj:`True`, if the bot supports inline
            queries.
        can_connect_to_business (:obj:`bool`, optional): :obj:`True`, if the bot can be connected
            to a user account to manage it.
        has_main_web_app (:obj:`bool`, optional): :obj:`True`, if the bot has a main Web App.
        has_topics_enabled (:obj:`bool`, optional): :obj:`True`, if the bot has forum topic mode
            enabled in private chats.
        allows_users_to_create_topics (:obj:`bool`, optional): :obj:`True`, if the bot allows
            users to create and delete topics in private chats.
        can_manage_bots (:obj:`bool`, optional): :obj:`True`, if other bots can be created to be
            controlled by the bot.
        last_name (:obj:`str`, optional): Inherited from :class:`telegram.User`. Never set by
            Telegram for this class.
        language_code (:obj:`str`, optional): Inherited from :class:`telegram.User`. Never set by
            Telegram for this class.
        is_premium (:obj:`bool`, optional): Inherited from :class:`telegram.User`. Never set by
            Telegram for this class.
        added_to_attachment_menu (:obj:`bool`, optional): Inherited from :class:`telegram.User`.
            Never set by Telegram for this class.
        active_usernames (Sequence[:obj:`str`], optional): If non-empty, the list of all active
            usernames of the bot.
        inline_query_placeholder (:obj:`str`, optional): Placeholder for inline queries. Omitted
            if the default placeholder is used.
        needs_inline_query_location (:obj:`bool`, optional): :obj:`True`, if the bot requests
            the location of the user with every inline query.
        has_topic_sidebar (:obj:`bool`, optional): :obj:`True`, if topics in private chats with
            the bot are shown in a sidebar.
        supports_join_request_queries (:obj:`bool`, optional): :obj:`True`, if the bot supports
            join request queries.

    Attributes:
        active_usernames (tuple[:obj:`str`]): Optional. If non-empty, the list of all active
            usernames of the bot.
        inline_query_placeholder (:obj:`str`): Optional. Placeholder for inline queries. Omitted
            if the default placeholder is used.
        needs_inline_query_location (:obj:`bool`): Optional. :obj:`True`, if the bot requests
            the location of the user with every inline query.
        has_topic_sidebar (:obj:`bool`): Optional. :obj:`True`, if topics in private chats with
            the bot are shown in a sidebar.
        supports_join_request_queries (:obj:`bool`): Optional. :obj:`True`, if the bot supports
            join request queries.
    """

    active_usernames: tuple[str, ...] = tg_field(default=None, converter=parse_sequence_arg)
    inline_query_placeholder: str | None = tg_field(default=None)
    needs_inline_query_location: bool | None = tg_field(default=None)
    has_topic_sidebar: bool | None = tg_field(default=None)
    supports_join_request_queries: bool | None = tg_field(default=None)

    # Equal to a `User` with the same id, so that e.g. `message.from_user == bot.bot` keeps working
    def __eq__(self, other: object) -> bool:
        if isinstance(other, User):
            return self.id == other.id
        return NotImplemented

    def __hash__(self) -> int:
        # Matches the hash generated for `User`
        return hash((User, (self.id,)))
