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
import asyncio

import pytest

from telegram import (
    Bot,
    CallbackQuery,
    Chat,
    ChosenInlineResult,
    InlineQuery,
    Message,
    PreCheckoutQuery,
    SharedWidgetQuery,
    ShippingQuery,
    Update,
    User,
    WidgetQuery,
    WidgetQueryTypeData,
)
from telegram.ext import CallbackContext, JobQueue, WidgetQueryHandler
from tests.auxil.slots import mro_slots

message = Message(1, None, Chat(1, ""), from_user=User(1, "", False), text="Text")

params = [
    {"message": message},
    {"edited_message": message},
    {"callback_query": CallbackQuery(1, User(1, "", False), "chat", message=message)},
    {"channel_post": message},
    {"edited_channel_post": message},
    {"inline_query": InlineQuery(1, User(1, "", False), "", "")},
    {"chosen_inline_result": ChosenInlineResult("id", User(1, "", False), "")},
    {"shipping_query": ShippingQuery("id", User(1, "", False), "", None)},
    {"pre_checkout_query": PreCheckoutQuery("id", User(1, "", False), "", 0, "")},
    {
        "shared_widget_query": SharedWidgetQuery(
            "id", User(1, "", False), WidgetQueryTypeData(), "data", "widget_id"
        )
    },
]

ids = (
    "message",
    "edited_message",
    "callback_query",
    "channel_post",
    "edited_channel_post",
    "inline_query",
    "chosen_inline_result",
    "shipping_query",
    "pre_checkout_query",
    "shared_widget_query",
)


@pytest.fixture(scope="class", params=params, ids=ids)
def false_update(request):
    return Update(update_id=2, **request.param)


def make_update(data):
    return Update(
        0,
        widget_query=WidgetQuery(
            id="id",
            from_user=User(1, "test user", False),
            chat_instance="chat_instance",
            type=WidgetQueryTypeData(),
            data=data,
            chat=Chat(1, Chat.PRIVATE),
            message_id=1,
        ),
    )


@pytest.fixture(scope="class")
def widget_query():
    return make_update("test data")


class TestWidgetQueryHandler:
    test_flag = False

    def test_slot_behaviour(self):
        handler = WidgetQueryHandler(self.callback)
        for attr in handler.__slots__:
            assert getattr(handler, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(handler)) == len(set(mro_slots(handler))), "duplicate slot"

    @pytest.fixture(autouse=True)
    def _reset(self):
        self.test_flag = False

    async def callback(self, update, context):
        self.test_flag = (
            isinstance(context, CallbackContext)
            and isinstance(context.bot, Bot)
            and isinstance(update, Update)
            and isinstance(context.update_queue, asyncio.Queue)
            and isinstance(context.job_queue, JobQueue)
            and isinstance(context.user_data, dict)
            and isinstance(context.chat_data, dict)
            and isinstance(context.bot_data, dict)
            and isinstance(update.widget_query, WidgetQuery)
        )

    def callback_pattern(self, update, context):
        if context.matches[0].groups():
            self.test_flag = context.matches[0].groups() == ("t", " data")
        if context.matches[0].groupdict():
            self.test_flag = context.matches[0].groupdict() == {"begin": "t", "end": " data"}

    def test_other_update_types(self, false_update):
        handler = WidgetQueryHandler(self.callback)
        assert not handler.check_update(false_update)

    def test_pattern_is_compiled(self):
        handler = WidgetQueryHandler(self.callback, pattern="test")
        assert handler.pattern.pattern == "test"
        assert WidgetQueryHandler(self.callback).pattern is None

    async def test_context(self, app, widget_query):
        handler = WidgetQueryHandler(self.callback)
        app.add_handler(handler)

        async with app:
            await app.process_update(widget_query)
        assert self.test_flag

    async def test_context_pattern(self, app, widget_query):
        handler = WidgetQueryHandler(self.callback_pattern, pattern=r"(?P<begin>.*)est(?P<end>.*)")
        app.add_handler(handler)

        async with app:
            await app.process_update(widget_query)
            assert self.test_flag

            app.remove_handler(handler)
            handler = WidgetQueryHandler(self.callback_pattern, pattern=r"(t)est(.*)")
            app.add_handler(handler)

            self.test_flag = False
            await app.process_update(widget_query)
            assert self.test_flag

    def test_inline_widget(self):
        # Widgets in inline messages have no chat and no message_id, only inline_message_id
        update = Update(
            0,
            widget_query=WidgetQuery(
                id="id",
                from_user=User(1, "test user", False),
                chat_instance="chat_instance",
                type=WidgetQueryTypeData(),
                data="test data",
                inline_message_id="inline_message_id",
                chat_type=Chat.SENDER,
            ),
        )
        assert WidgetQueryHandler(self.callback).check_update(update)
        assert WidgetQueryHandler(self.callback, pattern="test").check_update(update)

    def test_pattern(self):
        handler = WidgetQueryHandler(self.callback, pattern="buy_.*")
        assert handler.check_update(make_update("buy_42"))
        assert not handler.check_update(make_update("sell_42"))
        assert not handler.check_update(make_update("not buy_42"))
