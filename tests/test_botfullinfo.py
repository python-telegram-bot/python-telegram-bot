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
import warnings

import pytest

from telegram import BotFullInfo, User


@pytest.fixture(scope="module")
def json_dict():
    return {
        "id": BotFullInfoTestBase.id_,
        "is_bot": BotFullInfoTestBase.is_bot,
        "first_name": BotFullInfoTestBase.first_name,
        "username": BotFullInfoTestBase.username,
        "active_usernames": BotFullInfoTestBase.active_usernames,
        "can_join_groups": BotFullInfoTestBase.can_join_groups,
        "can_read_all_group_messages": BotFullInfoTestBase.can_read_all_group_messages,
        "supports_guest_queries": BotFullInfoTestBase.supports_guest_queries,
        "supports_inline_queries": BotFullInfoTestBase.supports_inline_queries,
        "inline_query_placeholder": BotFullInfoTestBase.inline_query_placeholder,
        "needs_inline_query_location": BotFullInfoTestBase.needs_inline_query_location,
        "can_connect_to_business": BotFullInfoTestBase.can_connect_to_business,
        "has_main_web_app": BotFullInfoTestBase.has_main_web_app,
        "has_topics_enabled": BotFullInfoTestBase.has_topics_enabled,
        "allows_users_to_create_topics": BotFullInfoTestBase.allows_users_to_create_topics,
        "has_topic_sidebar": BotFullInfoTestBase.has_topic_sidebar,
        "can_manage_bots": BotFullInfoTestBase.can_manage_bots,
        "supports_join_request_queries": BotFullInfoTestBase.supports_join_request_queries,
    }


@pytest.fixture(scope="module")
def bot_full_info(json_dict):
    return BotFullInfo(**json_dict)


class BotFullInfoTestBase:
    id_ = 1
    is_bot = True
    first_name = "first_name"
    username = "username"
    active_usernames = ["username", "other_username"]
    can_join_groups = True
    can_read_all_group_messages = False
    supports_guest_queries = True
    supports_inline_queries = True
    inline_query_placeholder = "Search..."
    needs_inline_query_location = False
    can_connect_to_business = True
    has_main_web_app = False
    has_topics_enabled = True
    allows_users_to_create_topics = False
    has_topic_sidebar = True
    can_manage_bots = False
    supports_join_request_queries = True


class TestBotFullInfoWithoutRequest(BotFullInfoTestBase):
    def test_de_json(self, json_dict, offline_bot):
        bot_full_info = BotFullInfo.de_json(json_dict, offline_bot)
        assert bot_full_info.api_kwargs == {}

        assert bot_full_info.id == self.id_
        assert bot_full_info.is_bot == self.is_bot
        assert bot_full_info.first_name == self.first_name
        assert bot_full_info.username == self.username
        assert bot_full_info.active_usernames == tuple(self.active_usernames)
        assert bot_full_info.can_join_groups == self.can_join_groups
        assert bot_full_info.can_read_all_group_messages == self.can_read_all_group_messages
        assert bot_full_info.supports_guest_queries == self.supports_guest_queries
        assert bot_full_info.supports_inline_queries == self.supports_inline_queries
        assert bot_full_info.inline_query_placeholder == self.inline_query_placeholder
        assert bot_full_info.needs_inline_query_location == self.needs_inline_query_location
        assert bot_full_info.can_connect_to_business == self.can_connect_to_business
        assert bot_full_info.has_main_web_app == self.has_main_web_app
        assert bot_full_info.has_topics_enabled == self.has_topics_enabled
        assert bot_full_info.allows_users_to_create_topics == self.allows_users_to_create_topics
        assert bot_full_info.has_topic_sidebar == self.has_topic_sidebar
        assert bot_full_info.can_manage_bots == self.can_manage_bots
        assert bot_full_info.supports_join_request_queries == self.supports_join_request_queries

    def test_to_dict(self, bot_full_info, json_dict):
        assert bot_full_info.to_dict() == json_dict

    def test_is_user(self, bot_full_info):
        assert isinstance(bot_full_info, User)
        assert bot_full_info.name == f"@{self.username}"
        assert bot_full_info.link == f"https://t.me/{self.username}"

    def test_no_deprecation_warning(self, json_dict, offline_bot):
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            BotFullInfo(**json_dict)
            BotFullInfo.de_json(json_dict, offline_bot)

    def test_equality(self):
        a = BotFullInfo(self.id_, self.first_name, self.is_bot)
        b = BotFullInfo(self.id_, "other_name", self.is_bot, has_topic_sidebar=True)
        c = BotFullInfo(2, self.first_name, self.is_bot)

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)

    def test_equality_with_user(self):
        bot_full_info = BotFullInfo(self.id_, self.first_name, self.is_bot)
        same_user = User(self.id_, "other_name", self.is_bot)
        other_user = User(2, self.first_name, self.is_bot)

        assert bot_full_info == same_user
        assert same_user == bot_full_info
        assert hash(bot_full_info) == hash(same_user)
        assert bot_full_info != other_user
        assert other_user != bot_full_info
        assert bot_full_info != object()
