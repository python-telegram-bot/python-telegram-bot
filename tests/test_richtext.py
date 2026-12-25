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
import datetime as dtm
from dataclasses import replace

import pytest

from telegram import (
    CopyTextButton,
    Dice,
    DisabledButton,
    LoginUrl,
    RichMessageButton,
    RichText,
    RichTextAnchor,
    RichTextAnchorLink,
    RichTextBankCardNumber,
    RichTextBold,
    RichTextBotCommand,
    RichTextButton,
    RichTextCashtag,
    RichTextCode,
    RichTextCustomEmoji,
    RichTextDateTime,
    RichTextEmailAddress,
    RichTextHashtag,
    RichTextItalic,
    RichTextMarked,
    RichTextMathematicalExpression,
    RichTextMention,
    RichTextPhoneNumber,
    RichTextReference,
    RichTextReferenceLink,
    RichTextSpoiler,
    RichTextStrikethrough,
    RichTextSubscript,
    RichTextSuperscript,
    RichTextTextMention,
    RichTextTonAddress,
    RichTextUnderline,
    RichTextUrl,
    SwitchInlineQueryChosenChat,
    User,
    WebAppInfo,
)
from telegram._utils.datetime import to_timestamp
from telegram.constants import MessageEntityDateTimeFormats, RichTextType


@pytest.fixture(scope="module")
def rich_text():
    return RichText("bold")


class RichTextTestBase:
    text = "text"
    date = dtm.datetime(2026, 12, 14, 11, 0, tzinfo=dtm.UTC)
    date_time_format = MessageEntityDateTimeFormats.LOCALIZED_WEEKDAY_SHORT_DATE
    user = User(1, "name", is_bot=False)
    button = RichMessageButton("button", style="link", callback_data="data")
    date_time_json = {
        "type": "date_time",
        "text": text,
        "unix_time": to_timestamp(date),
        "date_time_format": date_time_format,
    }
    alternatives = {
        "unix_time": date + dtm.timedelta(days=1),
        "date_time_format": MessageEntityDateTimeFormats.RELATIVE,
        "user": User(2, "other", False),
        "button": replace(button, text="other"),
    }
    variants = [
        (RichTextBold, {"type": "bold", "text": text}),
        (RichTextItalic, {"type": "italic", "text": text}),
        (RichTextUnderline, {"type": "underline", "text": text}),
        (RichTextStrikethrough, {"type": "strikethrough", "text": text}),
        (RichTextSpoiler, {"type": "spoiler", "text": text}),
        (RichTextDateTime, date_time_json),
        (RichTextTextMention, {"type": "text_mention", "text": text, "user": user.to_dict()}),
        (RichTextSubscript, {"type": "subscript", "text": text}),
        (RichTextSuperscript, {"type": "superscript", "text": text}),
        (RichTextMarked, {"type": "marked", "text": text}),
        (RichTextCode, {"type": "code", "text": text}),
        (
            RichTextCustomEmoji,
            {"type": "custom_emoji", "custom_emoji_id": "123", "alternative_text": "x"},
        ),
        (RichTextMathematicalExpression, {"type": "mathematical_expression", "expression": "x^2"}),
        (RichTextUrl, {"type": "url", "text": text, "url": "https://ptb.org"}),
        (RichTextEmailAddress, {"type": "email_address", "text": text, "email_address": "a@b.c"}),
        (RichTextPhoneNumber, {"type": "phone_number", "text": text, "phone_number": "+123"}),
        (
            RichTextBankCardNumber,
            {"type": "bank_card_number", "text": text, "bank_card_number": "4242"},
        ),
        (RichTextTonAddress, {"type": "ton_address", "text": text, "address": "EQ"}),
        (RichTextMention, {"type": "mention", "text": text, "username": "ptb"}),
        (RichTextHashtag, {"type": "hashtag", "text": text, "hashtag": "ptb"}),
        (RichTextCashtag, {"type": "cashtag", "text": text, "cashtag": "USD"}),
        (RichTextBotCommand, {"type": "bot_command", "text": text, "bot_command": "start"}),
        (RichTextButton, {"type": "button", "button": button.to_dict()}),
        (RichTextAnchor, {"type": "anchor", "name": "a"}),
        (RichTextAnchorLink, {"type": "anchor_link", "text": text, "anchor_name": "a"}),
        (RichTextReference, {"type": "reference", "text": text, "name": "n"}),
        (RichTextReferenceLink, {"type": "reference_link", "text": text, "reference_name": "n"}),
    ]


class TestRichTextWithoutRequest(RichTextTestBase):
    def test_all_types_covered(self):
        assert {data["type"] for _, data in self.variants} == set(RichTextType)

    def test_type_enum_conversion(self, rich_text):
        assert rich_text.type is RichTextType.BOLD
        assert RichText("unknown").type == "unknown"

    def test_de_json(self, offline_bot, raw_bot, tz_bot):
        data = {
            "type": "bold",
            "text": [
                "Starts ",
                {"type": "italic", "text": {"type": "code", "text": "now"}},
                [self.date_time_json, {"type": "unknown", "extra": 1}],
            ],
        }
        result = RichText.de_json(data, tz_bot)
        assert isinstance(result, RichTextBold)
        assert isinstance(result.text, tuple)
        plain, formatted, nested = result.text
        assert plain == "Starts "
        assert formatted == RichTextItalic(RichTextCode("now"))
        assert isinstance(nested, tuple)
        date, fallback = nested
        assert isinstance(date, RichTextDateTime)
        assert date.get_bot() is tz_bot
        assert date.unix_time.tzinfo is tz_bot.defaults.tzinfo
        assert type(fallback) is RichText
        assert fallback.type == "unknown"
        assert fallback.api_kwargs == {"extra": 1}
        assert result.to_dict() == data

        for bot in (offline_bot, raw_bot):
            assert RichTextDateTime.de_json(self.date_time_json, bot).unix_time.tzinfo is dtm.UTC

    def test_to_dict(self, rich_text):
        assert rich_text.to_dict() == {"type": "bold"}

    def test_equality(self, rich_text):
        same = RichText(RichText.BOLD)
        different = RichText(RichText.ITALIC)
        bold = RichTextBold(self.text)
        italic = RichTextItalic(self.text)

        assert rich_text == same
        assert hash(rich_text) == hash(same)
        assert rich_text != different
        assert hash(rich_text) != hash(different)
        assert rich_text != bold
        assert hash(rich_text) != hash(bold)
        assert bold != italic
        assert hash(bold) != hash(italic)

    def test_sequence_stored_as_tuple(self):
        assert RichTextBold(["a", ["b", RichTextCode("c")]]).text == (
            "a",
            ("b", RichTextCode("c")),
        )


@pytest.mark.parametrize(
    ("subclass", "json_dict"),
    RichTextTestBase.variants,
    ids=[cls.__name__ for cls, _ in RichTextTestBase.variants],
)
class TestRichTextVariantsWithoutRequest(RichTextTestBase):
    @pytest.fixture
    def variant(self, subclass, json_dict):
        if subclass is RichTextDateTime:
            return RichTextDateTime(self.text, self.date, self.date_time_format)
        if subclass is RichTextTextMention:
            return RichTextTextMention(self.text, self.user)
        if subclass is RichTextButton:
            return RichTextButton(self.button)
        return subclass(**{key: value for key, value in json_dict.items() if key != "type"})

    def test_de_json(self, subclass, json_dict, variant, offline_bot):
        result = RichText.de_json(json_dict, offline_bot)
        assert type(result) is subclass
        assert result.api_kwargs == {}
        assert result.type == json_dict["type"]
        assert result.get_bot() is offline_bot
        assert result == variant
        if isinstance(result, RichTextTextMention):
            assert result.user.get_bot() is offline_bot
        if isinstance(result, RichTextButton):
            assert result.button.get_bot() is offline_bot

    def test_de_json_subclass(self, subclass, json_dict, offline_bot):
        assert type(subclass.de_json(json_dict, offline_bot)) is subclass

    def test_to_dict(self, variant, json_dict):
        assert variant.to_dict() == json_dict

    def test_equality(self, variant, json_dict):
        same = replace(variant)
        other = Dice(5, "test")
        assert variant == same
        assert hash(variant) == hash(same)
        assert variant != other
        assert hash(variant) != hash(other)

        for field in json_dict.keys() - {"type"}:
            different = replace(variant, **{field: self.alternatives.get(field, "other")})
            assert variant != different, field
            assert hash(variant) != hash(different), field


class RichMessageButtonTestBase:
    text = ("Open ", RichTextCustomEmoji("123", "x"))
    style = "primary"
    actions = {
        "url": "https://python-telegram-bot.org",
        "callback_data": "data",
        "web_app": WebAppInfo("https://python-telegram-bot.org/web_app"),
        "login_url": LoginUrl("https://python-telegram-bot.org/login"),
        "switch_inline_query": "query",
        "switch_inline_query_current_chat": "current",
        "switch_inline_query_chosen_chat": SwitchInlineQueryChosenChat(
            "chosen", allow_user_chats=True
        ),
        "copy_text": CopyTextButton("copy"),
        "disabled": DisabledButton(),
    }


@pytest.mark.parametrize(
    ("field", "value"),
    RichMessageButtonTestBase.actions.items(),
    ids=RichMessageButtonTestBase.actions,
)
class TestRichMessageButtonWithoutRequest(RichMessageButtonTestBase):
    @pytest.fixture
    def rich_message_button(self, field, value):
        return RichMessageButton(self.text, style=self.style, **{field: value})

    @pytest.fixture
    def json_dict(self, field, value):
        return {
            "text": ["Open ", self.text[1].to_dict()],
            "style": self.style,
            field: value if isinstance(value, str) else value.to_dict(),
        }

    def test_de_json(self, json_dict, field, value, offline_bot):
        button = RichMessageButton.de_json(json_dict, offline_bot)
        assert button.api_kwargs == {}
        assert button.text == self.text
        assert button.style == self.style
        action = getattr(button, field)
        assert action == value
        if not isinstance(value, str):
            assert action.get_bot() is offline_bot

    def test_to_dict(self, rich_message_button, json_dict):
        assert rich_message_button.to_dict() == json_dict

    def test_equality(self, rich_message_button, field):
        same = replace(rich_message_button)
        assert rich_message_button == same
        assert hash(rich_message_button) == hash(same)

        for other in (
            replace(rich_message_button, **{field: None}),
            replace(rich_message_button, text="other"),
            replace(rich_message_button, style="success"),
            Dice(5, "test"),
        ):
            assert rich_message_button != other
            assert hash(rich_message_button) != hash(other)
