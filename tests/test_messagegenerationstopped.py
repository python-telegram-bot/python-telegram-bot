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

from telegram import Chat, MessageGenerationStopped, User


@pytest.fixture(scope="module")
def message_generation_stopped():
    return MessageGenerationStopped(
        chat=MessageGenerationStoppedTestBase.chat,
        draft_id=MessageGenerationStoppedTestBase.draft_id,
        message_thread_id=MessageGenerationStoppedTestBase.message_thread_id,
    )


class MessageGenerationStoppedTestBase:
    chat = Chat(1, Chat.PRIVATE)
    draft_id = 42
    message_thread_id = 7


class TestMessageGenerationStoppedWithoutRequest(MessageGenerationStoppedTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "chat": self.chat.to_dict(),
            "draft_id": self.draft_id,
            "message_thread_id": self.message_thread_id,
        }
        message_generation_stopped = MessageGenerationStopped.de_json(json_dict, offline_bot)
        assert message_generation_stopped.api_kwargs == {}

        assert message_generation_stopped.chat == self.chat
        assert message_generation_stopped.draft_id == self.draft_id
        assert message_generation_stopped.message_thread_id == self.message_thread_id

    def test_to_dict(self, message_generation_stopped):
        message_generation_stopped_dict = message_generation_stopped.to_dict()

        assert isinstance(message_generation_stopped_dict, dict)
        assert message_generation_stopped_dict["chat"] == self.chat.to_dict()
        assert message_generation_stopped_dict["draft_id"] == self.draft_id
        assert message_generation_stopped_dict["message_thread_id"] == self.message_thread_id

    def test_equality(self, message_generation_stopped):
        a = message_generation_stopped
        b = MessageGenerationStopped(self.chat, self.draft_id, self.message_thread_id)
        c = MessageGenerationStopped(self.chat, self.draft_id)
        d = MessageGenerationStopped(Chat(2, Chat.PRIVATE), self.draft_id, self.message_thread_id)
        e = MessageGenerationStopped(self.chat, 43, self.message_thread_id)
        f = User(1, "name", False)

        assert a == b
        assert hash(a) == hash(b)

        for other in (c, d, e, f):
            assert a != other
            assert hash(a) != hash(other)
