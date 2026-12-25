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

from telegram import InputSharedWidgetMessageContent, MessageEntity
from telegram.constants import ParseMode


@pytest.fixture(scope="module")
def input_shared_widget_message_content():
    return InputSharedWidgetMessageContent(
        widget_id=InputSharedWidgetMessageContentTestBase.widget_id,
        chat_data=InputSharedWidgetMessageContentTestBase.chat_data,
        caption=InputSharedWidgetMessageContentTestBase.caption,
        parse_mode=InputSharedWidgetMessageContentTestBase.parse_mode,
        caption_entities=InputSharedWidgetMessageContentTestBase.caption_entities,
        show_caption_above_media=InputSharedWidgetMessageContentTestBase.show_caption_above_media,
    )


class InputSharedWidgetMessageContentTestBase:
    widget_id = "widget_id"
    chat_data = "chat"
    caption = "<i>caption</i>"
    parse_mode = ParseMode.HTML
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 7)]
    show_caption_above_media = False


class TestInputSharedWidgetMessageContentWithoutRequest(InputSharedWidgetMessageContentTestBase):
    def test_expected_values(self, input_shared_widget_message_content):
        content = input_shared_widget_message_content
        assert content.widget_id == self.widget_id
        assert content.chat_data == self.chat_data
        assert content.caption == self.caption
        assert content.parse_mode == self.parse_mode
        assert content.caption_entities == tuple(self.caption_entities)
        assert content.show_caption_above_media == self.show_caption_above_media

    def test_caption_entities_always_tuple(self):
        assert InputSharedWidgetMessageContent("widget_id").caption_entities == ()

    def test_to_dict(self, input_shared_widget_message_content):
        assert input_shared_widget_message_content.to_dict() == {
            "widget_id": self.widget_id,
            "chat_data": self.chat_data,
            "caption": self.caption,
            "parse_mode": self.parse_mode,
            "caption_entities": [ce.to_dict() for ce in self.caption_entities],
            "show_caption_above_media": self.show_caption_above_media,
        }

    def test_equality(self):
        a = InputSharedWidgetMessageContent("widget_id")
        b = InputSharedWidgetMessageContent("widget_id", chat_data="chat")
        c = InputSharedWidgetMessageContent("other_id")
        d = ParseMode.HTML

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)
