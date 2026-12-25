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
import pytest

from telegram import InputWidgetMessageContent, MessageEntity
from telegram.constants import ParseMode


@pytest.fixture(scope="module")
def input_widget_message_content():
    return InputWidgetMessageContent(
        html=InputWidgetMessageContentTestBase.html,
        width=InputWidgetMessageContentTestBase.width,
        height=InputWidgetMessageContentTestBase.height,
        public_data=InputWidgetMessageContentTestBase.public_data,
        chat_data=InputWidgetMessageContentTestBase.chat_data,
        caption=InputWidgetMessageContentTestBase.caption,
        parse_mode=InputWidgetMessageContentTestBase.parse_mode,
        caption_entities=InputWidgetMessageContentTestBase.caption_entities,
        show_caption_above_media=InputWidgetMessageContentTestBase.show_caption_above_media,
        allow_queries=InputWidgetMessageContentTestBase.allow_queries,
        is_shared=InputWidgetMessageContentTestBase.is_shared,
    )


class InputWidgetMessageContentTestBase:
    html = "<b>widget</b>"
    width = 300
    height = 200
    public_data = "public"
    chat_data = "chat"
    caption = "*caption*"
    parse_mode = ParseMode.MARKDOWN
    caption_entities = [MessageEntity(MessageEntity.ITALIC, 0, 7)]
    show_caption_above_media = True
    allow_queries = True
    is_shared = False


class TestInputWidgetMessageContentWithoutRequest(InputWidgetMessageContentTestBase):
    def test_expected_values(self, input_widget_message_content):
        content = input_widget_message_content
        assert content.html == self.html
        assert content.width == self.width
        assert content.height == self.height
        assert content.public_data == self.public_data
        assert content.chat_data == self.chat_data
        assert content.caption == self.caption
        assert content.parse_mode == self.parse_mode
        assert content.caption_entities == tuple(self.caption_entities)
        assert content.show_caption_above_media == self.show_caption_above_media
        assert content.allow_queries == self.allow_queries
        assert content.is_shared == self.is_shared

    def test_caption_entities_always_tuple(self):
        assert InputWidgetMessageContent("html").caption_entities == ()

    def test_to_dict(self, input_widget_message_content):
        assert input_widget_message_content.to_dict() == {
            "html": self.html,
            "width": self.width,
            "height": self.height,
            "public_data": self.public_data,
            "chat_data": self.chat_data,
            "caption": self.caption,
            "parse_mode": self.parse_mode,
            "caption_entities": [ce.to_dict() for ce in self.caption_entities],
            "show_caption_above_media": self.show_caption_above_media,
            "allow_queries": self.allow_queries,
            "is_shared": self.is_shared,
        }

    def test_equality(self):
        a = InputWidgetMessageContent("html")
        b = InputWidgetMessageContent("html", caption="caption", parse_mode=ParseMode.HTML)
        c = InputWidgetMessageContent("other")
        d = ParseMode.HTML

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)
