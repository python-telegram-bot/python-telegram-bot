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
    EmojiType,
    EmojiTypeCustomEmoji,
    EmojiTypeEmoji,
    ReactionTypeCustomEmoji,
    ReactionTypeEmoji,
    constants,
)


@pytest.fixture(scope="module")
def emoji_type():
    return EmojiType("emoji")


class TestEmojiTypeWithoutRequest:
    def test_type_enum_conversion(self):
        assert type(EmojiType("emoji").type) is constants.EmojiType
        assert EmojiType("unknown").type == "unknown"

    def test_de_json(self, offline_bot):
        obj = EmojiType.de_json({"type": "unknown", "extra": 1}, offline_bot)
        assert type(obj) is EmojiType
        assert obj.type == "unknown"
        assert obj.api_kwargs == {"extra": 1}

    def test_to_dict(self, emoji_type):
        assert emoji_type.to_dict() == {"type": "emoji"}

    def test_equality(self, emoji_type, emoji_type_emoji):
        same = EmojiType("emoji")
        different = EmojiType("custom_emoji")

        assert emoji_type == same
        assert hash(emoji_type) == hash(same)
        assert emoji_type != different
        assert hash(emoji_type) != hash(different)
        assert emoji_type != emoji_type_emoji
        assert hash(emoji_type) != hash(emoji_type_emoji)


@pytest.fixture(scope="module")
def emoji_type_emoji():
    return EmojiTypeEmoji("🎉")


class TestEmojiTypeEmojiWithoutRequest:
    def test_de_json(self, offline_bot):
        data = {"type": "emoji", "emoji": "🎉"}
        emoji = EmojiType.de_json(data, offline_bot)
        assert isinstance(emoji, EmojiTypeEmoji)
        assert emoji.type is EmojiType.EMOJI
        assert emoji.emoji == "🎉"

    def test_to_dict(self, emoji_type_emoji):
        assert emoji_type_emoji.to_dict() == {"type": "emoji", "emoji": "🎉"}

    def test_equality(self, emoji_type_emoji):
        a = emoji_type_emoji
        b = EmojiTypeEmoji("🎉")
        c = EmojiTypeEmoji("👍")
        other = ReactionTypeEmoji(a.emoji)

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
        assert a != other
        assert hash(a) != hash(other)


@pytest.fixture(scope="module")
def emoji_type_custom_emoji():
    return EmojiTypeCustomEmoji("123")


class TestEmojiTypeCustomEmojiWithoutRequest:
    def test_de_json(self, offline_bot):
        data = {"type": "custom_emoji", "custom_emoji_id": "123"}
        emoji = EmojiType.de_json(data, offline_bot)
        assert isinstance(emoji, EmojiTypeCustomEmoji)
        assert emoji.type is EmojiType.CUSTOM_EMOJI
        assert emoji.custom_emoji_id == "123"

    def test_to_dict(self, emoji_type_custom_emoji):
        assert emoji_type_custom_emoji.to_dict() == {
            "type": "custom_emoji",
            "custom_emoji_id": "123",
        }

    def test_equality(self, emoji_type_custom_emoji):
        a = emoji_type_custom_emoji
        b = EmojiTypeCustomEmoji("123")
        c = EmojiTypeCustomEmoji("456")
        other = ReactionTypeCustomEmoji(a.custom_emoji_id)

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
        assert a != other
        assert hash(a) != hash(other)
