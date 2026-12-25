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

from unittest.mock import AsyncMock

import pytest

from telegram import BotSubscriptionUpdated, PaidMediaPurchased, Update, User
from telegram.ext import BotSubscriptionUpdatedHandler, ConversationHandler
from telegram.warnings import PTBUserWarning


@pytest.fixture(scope="module")
def subscription_update():
    user = User(1, "Alice", False, username="alice")
    return Update(1, subscription=BotSubscriptionUpdated(user, "monthly", "active"))


class TestBotSubscriptionUpdatedHandlerWithoutRequest:
    @pytest.mark.parametrize(
        ("user_id", "username", "expected"),
        [
            (None, None, True),
            (1, None, True),
            ([2, 1], None, True),
            (2, None, False),
            (None, "alice", True),
            (None, ["@alice", "bob"], True),
            (None, "@bob", False),
            (2, "@alice", True),
            (1, "bob", True),
            ([2], ["bob"], False),
        ],
    )
    def test_check_update(self, subscription_update, user_id, username, expected):
        handler = BotSubscriptionUpdatedHandler(AsyncMock(), user_id=user_id, username=username)
        assert handler.check_update(subscription_update) is expected

    def test_other_updates(self):
        handler = BotSubscriptionUpdatedHandler(AsyncMock())
        purchase = PaidMediaPurchased(User(1, "Alice", False), "monthly")
        assert not handler.check_update(Update(1, purchased_paid_media=purchase))
        assert not handler.check_update(None)

    async def test_callback(self, app, subscription_update):
        callback = AsyncMock()
        app.add_handler(BotSubscriptionUpdatedHandler(callback))

        async with app:
            await app.process_update(subscription_update)

        callback.assert_awaited_once()
        update, context = callback.await_args.args
        assert update is subscription_update
        assert context.user_data is app.user_data[subscription_update.subscription.user.id]
        assert context.chat_data is None

    def test_per_chat_warning(self):
        handler = BotSubscriptionUpdatedHandler(AsyncMock())
        with pytest.warns(PTBUserWarning, match="BotSubscriptionUpdatedHandler.*per_chat=True"):
            ConversationHandler(entry_points=[handler], states={}, fallbacks=[], per_chat=True)
