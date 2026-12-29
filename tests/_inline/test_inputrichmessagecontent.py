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

from telegram import (
    InputMessageContent,
    InputRichMessage,
    InputRichMessageContent,
    InputTextMessageContent,
)


@pytest.fixture(scope="module")
def input_rich_message_content():
    return InputRichMessageContent(InputRichMessageContentTestBase.rich_message)


class InputRichMessageContentTestBase:
    rich_message = InputRichMessage(html="<b>bold</b>")


class TestInputRichMessageContentWithoutRequest(InputRichMessageContentTestBase):
    def test_expected_values(self, input_rich_message_content):
        assert input_rich_message_content.rich_message == self.rich_message
        assert isinstance(input_rich_message_content, InputMessageContent)

    def test_to_dict(self, input_rich_message_content):
        assert input_rich_message_content.to_dict() == {"rich_message": {"html": "<b>bold</b>"}}

    def test_equality(self, input_rich_message_content):
        same = InputRichMessageContent(InputRichMessage(html="<b>bold</b>"))
        different = InputRichMessageContent(InputRichMessage(html="<b>other</b>"))
        plain = InputTextMessageContent("<b>bold</b>")

        assert input_rich_message_content == same
        assert hash(input_rich_message_content) == hash(same)
        for other in (different, plain):
            assert input_rich_message_content != other
            assert hash(input_rich_message_content) != hash(other)
