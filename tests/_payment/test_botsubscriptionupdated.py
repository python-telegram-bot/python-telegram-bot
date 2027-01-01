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

import pytest

from telegram import BotSubscriptionUpdated, PaidMediaPurchased, User, constants


@pytest.fixture(scope="module")
def subscription():
    return BotSubscriptionUpdated(User(1, "Alice", False), "monthly", "active")


class TestBotSubscriptionUpdatedWithoutRequest:
    def test_de_json(self, offline_bot):
        data = {
            "user": {"id": 1, "first_name": "Alice", "is_bot": False},
            "invoice_payload": "monthly",
            "state": "canceled",
        }
        subscription = BotSubscriptionUpdated.de_json(data, offline_bot)
        assert subscription.api_kwargs == {}
        assert subscription.user == User(1, "Alice", False)
        assert subscription.user.get_bot() is offline_bot
        assert subscription.invoice_payload == "monthly"
        assert subscription.state is BotSubscriptionUpdated.CANCELED

    def test_to_dict(self, subscription):
        assert subscription.to_dict() == {
            "user": {"id": 1, "first_name": "Alice", "is_bot": False},
            "invoice_payload": "monthly",
            "state": "active",
        }

    @pytest.mark.parametrize(
        ("state", "expected"),
        [
            ("active", BotSubscriptionUpdated.ACTIVE),
            ("canceled", BotSubscriptionUpdated.CANCELED),
            ("failed", BotSubscriptionUpdated.FAILED),
        ],
    )
    def test_enum_type_conversion(self, state, expected):
        subscription = BotSubscriptionUpdated(User(1, "Alice", False), "monthly", state)
        assert isinstance(subscription.state, constants.BotSubscriptionState)
        assert subscription.state is expected

    def test_unknown_state(self):
        subscription = BotSubscriptionUpdated(User(1, "Alice", False), "monthly", "unknown")
        assert subscription.state == "unknown"

    def test_equality(self, subscription):
        user = User(1, "Alice", False)
        same = BotSubscriptionUpdated(user, "monthly", BotSubscriptionUpdated.ACTIVE)
        different_user = BotSubscriptionUpdated(User(2, "Bob", False), "monthly", "active")
        different_payload = BotSubscriptionUpdated(user, "annual", "active")
        different_state = BotSubscriptionUpdated(user, "monthly", "failed")
        other = PaidMediaPurchased(user, "monthly")

        assert subscription == same
        assert hash(subscription) == hash(same)
        assert subscription != different_user
        assert hash(subscription) != hash(different_user)
        assert subscription != different_payload
        assert hash(subscription) != hash(different_payload)
        assert subscription != different_state
        assert hash(subscription) != hash(different_state)
        assert subscription != other
        assert hash(subscription) != hash(other)
