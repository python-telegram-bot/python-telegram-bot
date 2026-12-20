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

from dataclasses import replace

import pytest

from telegram import (
    ChatShareTheme,
    ChatShareThemeBackdrop,
    ChatShareThemeBackdrops,
    ChatShareThemeEmoji,
    ChatShareThemeUniqueGift,
    EmojiTypeCustomEmoji,
    EmojiTypeEmoji,
    Sticker,
    UniqueGift,
    UniqueGiftBackdrop,
    UniqueGiftBackdropColors,
    UniqueGiftModel,
    UniqueGiftSymbol,
    constants,
)


@pytest.fixture(scope="module")
def chat_share_theme():
    return ChatShareTheme("emoji")


class TestChatShareThemeWithoutRequest:
    def test_type_enum_conversion(self):
        assert type(ChatShareTheme("emoji").type) is constants.ChatShareThemeType
        assert ChatShareTheme("unknown").type == "unknown"

    def test_de_json(self, offline_bot):
        obj = ChatShareTheme.de_json({"type": "unknown", "extra": 1}, offline_bot)
        assert type(obj) is ChatShareTheme
        assert obj.type == "unknown"
        assert obj.api_kwargs == {"extra": 1}

    def test_to_dict(self, chat_share_theme):
        assert chat_share_theme.to_dict() == {"type": "emoji"}

    def test_equality(self, chat_share_theme, chat_share_theme_emoji):
        same = ChatShareTheme("emoji")
        different = ChatShareTheme("unique_gift")

        assert chat_share_theme == same
        assert hash(chat_share_theme) == hash(same)
        assert chat_share_theme != different
        assert hash(chat_share_theme) != hash(different)
        assert chat_share_theme != chat_share_theme_emoji
        assert hash(chat_share_theme) != hash(chat_share_theme_emoji)


@pytest.fixture(scope="module")
def chat_share_theme_emoji():
    return ChatShareThemeEmoji([EmojiTypeEmoji("🎉"), EmojiTypeCustomEmoji("123")], 42)


class TestChatShareThemeEmojiWithoutRequest:
    def test_de_json(self, offline_bot):
        data = {
            "type": "emoji",
            "emojis": [
                {"type": "emoji", "emoji": "🎉"},
                {"type": "custom_emoji", "custom_emoji_id": "123"},
            ],
            "background_backdrop_id": 42,
        }
        theme = ChatShareTheme.de_json(data, offline_bot)
        assert isinstance(theme, ChatShareThemeEmoji)
        assert theme.type is ChatShareTheme.EMOJI
        assert theme.emojis == (EmojiTypeEmoji("🎉"), EmojiTypeCustomEmoji("123"))
        assert theme.background_backdrop_id == 42

        theme = ChatShareTheme.de_json({"type": "emoji", "emojis": []}, offline_bot)
        assert theme.emojis == ()
        assert theme.background_backdrop_id is None

    def test_to_dict(self, chat_share_theme_emoji):
        assert chat_share_theme_emoji.to_dict() == {
            "type": "emoji",
            "emojis": [
                {"type": "emoji", "emoji": "🎉"},
                {"type": "custom_emoji", "custom_emoji_id": "123"},
            ],
            "background_backdrop_id": 42,
        }

    def test_equality(self, chat_share_theme_emoji, chat_share_theme_unique_gift):
        a = chat_share_theme_emoji
        b = ChatShareThemeEmoji(a.emojis, 42)
        c = ChatShareThemeEmoji([], 42)
        d = ChatShareThemeEmoji(a.emojis)

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
        assert a != d
        assert hash(a) != hash(d)
        assert a != chat_share_theme_unique_gift
        assert hash(a) != hash(chat_share_theme_unique_gift)


@pytest.fixture(scope="module")
def chat_share_theme_unique_gift():
    sticker = Sticker("file", "unique", 512, 512, False, False, "regular")
    gift = UniqueGift(
        gift_id="123",
        base_name="Rose",
        name="Rose-1",
        number=1,
        model=UniqueGiftModel("Red", sticker, 10),
        symbol=UniqueGiftSymbol("Star", sticker, 20),
        backdrop=UniqueGiftBackdrop("Blue", UniqueGiftBackdropColors(1, 2, 3, 4), 30),
    )
    return ChatShareThemeUniqueGift(gift)


class TestChatShareThemeUniqueGiftWithoutRequest:
    def test_de_json(self, offline_bot, chat_share_theme_unique_gift):
        data = {"type": "unique_gift", "gift": chat_share_theme_unique_gift.gift.to_dict()}
        theme = ChatShareTheme.de_json(data, offline_bot)
        assert isinstance(theme, ChatShareThemeUniqueGift)
        assert theme.type is ChatShareTheme.UNIQUE_GIFT
        assert theme.gift == chat_share_theme_unique_gift.gift

    def test_to_dict(self, chat_share_theme_unique_gift):
        data = chat_share_theme_unique_gift.to_dict()
        assert data["type"] == "unique_gift"
        assert data["gift"] == chat_share_theme_unique_gift.gift.to_dict()

    def test_equality(self, chat_share_theme_unique_gift):
        a = chat_share_theme_unique_gift
        b = ChatShareThemeUniqueGift(a.gift)
        c = ChatShareThemeUniqueGift(replace(a.gift, number=2))
        other = a.gift

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
        assert a != other
        assert hash(a) != hash(other)


@pytest.fixture(scope="module")
def chat_share_theme_backdrop():
    return ChatShareThemeBackdrop(42, "Blue", UniqueGiftBackdropColors(1, 2, 3, 4))


class TestChatShareThemeBackdropWithoutRequest:
    def test_de_json(self, offline_bot):
        data = {
            "id": 42,
            "name": "Blue",
            "colors": {"center_color": 1, "edge_color": 2, "symbol_color": 3, "text_color": 4},
        }
        backdrop = ChatShareThemeBackdrop.de_json(data, offline_bot)
        assert backdrop.id == 42
        assert backdrop.name == "Blue"
        assert backdrop.colors == UniqueGiftBackdropColors(1, 2, 3, 4)

    def test_to_dict(self, chat_share_theme_backdrop):
        data = chat_share_theme_backdrop.to_dict()
        assert data["id"] == 42
        assert data["name"] == "Blue"
        assert data["colors"] == chat_share_theme_backdrop.colors.to_dict()

    def test_equality(self, chat_share_theme_backdrop):
        a = chat_share_theme_backdrop
        b = ChatShareThemeBackdrop(42, "Green", a.colors)
        c = ChatShareThemeBackdrop(43, "Blue", a.colors)
        other = UniqueGiftBackdrop(a.name, a.colors, 30)

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
        assert a != other
        assert hash(a) != hash(other)


@pytest.fixture(scope="module")
def chat_share_theme_backdrops(chat_share_theme_backdrop):
    return ChatShareThemeBackdrops([chat_share_theme_backdrop])


class TestChatShareThemeBackdropsWithoutRequest:
    def test_de_json(self, offline_bot, chat_share_theme_backdrop):
        data = {
            "backdrops": [
                {
                    "id": 42,
                    "name": "Blue",
                    "colors": {
                        "center_color": 1,
                        "edge_color": 2,
                        "symbol_color": 3,
                        "text_color": 4,
                    },
                }
            ]
        }
        result = ChatShareThemeBackdrops.de_json(data, offline_bot)
        assert result.backdrops == (chat_share_theme_backdrop,)
        assert result.backdrops[0].colors == chat_share_theme_backdrop.colors

    def test_to_dict(self, chat_share_theme_backdrops, chat_share_theme_backdrop):
        assert chat_share_theme_backdrops.to_dict() == {
            "backdrops": [chat_share_theme_backdrop.to_dict()]
        }

    def test_equality(self, chat_share_theme_backdrops, chat_share_theme_backdrop):
        a = chat_share_theme_backdrops
        b = ChatShareThemeBackdrops(a.backdrops)
        c = ChatShareThemeBackdrops([])

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
        assert a != chat_share_theme_backdrop
        assert hash(a) != hash(chat_share_theme_backdrop)
