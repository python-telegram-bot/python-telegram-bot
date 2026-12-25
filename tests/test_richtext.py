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
from collections.abc import Sequence

import pytest

from telegram import (
    CopyTextButton,
    Dice,
    DisabledButton,
    LoginUrl,
    PhotoSize,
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
    TelegramObject,
    User,
    WebAppInfo,
)
from telegram._utils.datetime import to_timestamp
from telegram._utils.de_json import build_union_transformer, unwrap_optional
from telegram.constants import MessageEntityDateTimeFormats, RichTextType
from tests.auxil.slots import mro_slots


class RichTextTestBase:
    text = "text"
    date = dtm.datetime(2026, 12, 14, 11, 0, tzinfo=dtm.UTC)
    user = User(1, "name", is_bot=False)
    button = RichMessageButton("button", callback_data="data")


# class -> value of each field after de_json; the wire JSON is built from it by json_dict
CASES = {
    RichTextBold: {"text": RichTextTestBase.text},
    RichTextItalic: {"text": RichTextTestBase.text},
    RichTextUnderline: {"text": RichTextTestBase.text},
    RichTextStrikethrough: {"text": RichTextTestBase.text},
    RichTextSpoiler: {"text": RichTextTestBase.text},
    RichTextDateTime: {
        "text": RichTextTestBase.text,
        "unix_time": RichTextTestBase.date,
        "date_time_format": MessageEntityDateTimeFormats.LOCALIZED_WEEKDAY_SHORT_DATE,
    },
    RichTextTextMention: {"text": RichTextTestBase.text, "user": RichTextTestBase.user},
    RichTextSubscript: {"text": RichTextTestBase.text},
    RichTextSuperscript: {"text": RichTextTestBase.text},
    RichTextMarked: {"text": RichTextTestBase.text},
    RichTextCode: {"text": RichTextTestBase.text},
    RichTextCustomEmoji: {"custom_emoji_id": "123", "alternative_text": "x"},
    RichTextMathematicalExpression: {"expression": "x^2"},
    RichTextUrl: {"text": RichTextTestBase.text, "url": "https://python-telegram-bot.org"},
    RichTextEmailAddress: {"text": RichTextTestBase.text, "email_address": "a@b.c"},
    RichTextPhoneNumber: {"text": RichTextTestBase.text, "phone_number": "+123"},
    RichTextBankCardNumber: {"text": RichTextTestBase.text, "bank_card_number": "4242"},
    RichTextTonAddress: {"text": RichTextTestBase.text, "address": "EQ"},
    RichTextMention: {"text": RichTextTestBase.text, "username": "ptb"},
    RichTextHashtag: {"text": RichTextTestBase.text, "hashtag": "ptb"},
    RichTextCashtag: {"text": RichTextTestBase.text, "cashtag": "USD"},
    RichTextBotCommand: {"text": RichTextTestBase.text, "bot_command": "start"},
    RichTextAnchor: {"name": "a"},
    RichTextAnchorLink: {"text": RichTextTestBase.text, "anchor_name": "a"},
    RichTextReference: {"text": RichTextTestBase.text, "name": "n"},
    RichTextReferenceLink: {"text": RichTextTestBase.text, "reference_name": "n"},
    RichTextButton: {"button": RichTextTestBase.button},
}


def to_wire(value):
    if isinstance(value, dtm.datetime):
        return to_timestamp(value)
    if hasattr(value, "to_dict"):
        return value.to_dict()
    return value


def other_value(value):
    if isinstance(value, dtm.datetime):
        return value + dtm.timedelta(days=1)
    if isinstance(value, User):
        return User(2, "other", is_bot=False)
    if isinstance(value, RichMessageButton):
        return RichMessageButton("other", callback_data="other")
    return f"other {value}"


def type_of(cls):
    return cls(**CASES[cls]).type


def json_dict(cls):
    return {"type": type_of(cls), **{key: to_wire(value) for key, value in CASES[cls].items()}}


@pytest.fixture(params=list(CASES), ids=lambda cls: cls.__name__)
def rich_text_class(request):
    return request.param


class TestRichTextWithoutRequest(RichTextTestBase):
    def test_all_types_covered(self):
        assert {type_of(cls) for cls in CASES} == set(RichTextType)

    def test_type_enum_conversion(self):
        assert type(RichText(RichTextType.BOLD).type) is RichTextType
        assert RichText("unknown").type == "unknown"

    def test_de_json_dispatch(self, rich_text_class, offline_bot):
        result = RichText.de_json(json_dict(rich_text_class), offline_bot)
        assert type(result) is rich_text_class
        assert result.api_kwargs == {}
        for key, value in CASES[rich_text_class].items():
            assert getattr(result, key) == value

    def test_de_json_subclass(self, rich_text_class, offline_bot):
        assert type(rich_text_class.de_json(json_dict(rich_text_class), offline_bot)) is (
            rich_text_class
        )

    def test_de_json_invalid_type(self, offline_bot):
        result = RichText.de_json({"type": "invalid"}, offline_bot)
        assert type(result) is RichText
        assert result.type == "invalid"

    def test_de_json_nested_invalid_type(self, offline_bot):
        data = {"type": RichTextType.BOLD, "text": [{"type": "invalid", "x": 1}]}
        nested = RichTextBold.de_json(data, offline_bot).text[0]
        assert type(nested) is RichText
        assert nested.api_kwargs == {"x": 1}

    def test_to_dict(self, rich_text_class):
        assert rich_text_class(**CASES[rich_text_class]).to_dict() == json_dict(rich_text_class)

    def test_equality(self, rich_text_class):
        a = rich_text_class(**CASES[rich_text_class])
        b = rich_text_class(**CASES[rich_text_class])
        assert a == b
        assert hash(a) == hash(b)

        for field, value in CASES[rich_text_class].items():
            c = rich_text_class(**{**CASES[rich_text_class], field: other_value(value)})
            assert a != c, field
            assert hash(a) != hash(c), field

        d = Dice(5, "test")
        assert a != d
        assert hash(a) != hash(d)

    def test_equality_across_types(self):
        assert RichTextBold(self.text) != RichTextItalic(self.text)
        assert hash(RichTextBold(self.text)) != hash(RichTextItalic(self.text))

    @pytest.mark.parametrize(
        ("wire", "expected"),
        [
            ("plain", "plain"),
            ({"type": RichTextType.ITALIC, "text": "it"}, RichTextItalic("it")),
            (
                [
                    "a ",
                    {
                        "type": RichTextType.ITALIC,
                        "text": ["b ", {"type": RichTextType.CODE, "text": "c"}],
                    },
                ],
                ("a ", RichTextItalic(("b ", RichTextCode("c")))),
            ),
        ],
        ids=["str", "object", "nested array"],
    )
    def test_de_json_rich_text_forms(self, wire, expected, offline_bot):
        data = {"type": RichTextType.BOLD, "text": wire}
        result = RichTextBold.de_json(data, offline_bot)
        assert result.text == expected
        assert result.to_dict() == data

    def test_sequence_stored_as_tuple(self):
        assert RichTextBold(["a", ["b", RichTextCode("c")]]).text == (
            "a",
            ("b", RichTextCode("c")),
        )

    def test_de_json_localization(self, offline_bot, raw_bot, tz_bot):
        data = json_dict(RichTextDateTime)
        assert RichTextDateTime.de_json(data, raw_bot).unix_time.tzinfo == dtm.UTC
        assert RichTextDateTime.de_json(data, offline_bot).unix_time.tzinfo == dtm.UTC
        tz_result = RichTextDateTime.de_json(data, tz_bot).unix_time
        assert tz_result.utcoffset() == tz_bot.defaults.tzinfo.utcoffset(
            tz_result.replace(tzinfo=None)
        )

    @pytest.mark.parametrize(
        ("annotation", "converted"),
        [
            (str | RichText | Sequence[str | RichText], True),
            (unwrap_optional(str | RichText | Sequence[str | RichText] | None), True),
            (str | PhotoSize, False),  # no array member, e.g. InputMedia.media
            (str | Sequence[str], False),  # no TelegramObject member
        ],
    )
    def test_union_transformer_scope(self, annotation, converted):
        assert (build_union_transformer(annotation, TelegramObject) is not None) is converted


class RichMessageButtonTestBase:
    text = ("Open ", RichTextCustomEmoji("123", "x"))
    style = "link"
    url = "https://python-telegram-bot.org"
    callback_data = "data"
    web_app = WebAppInfo("https://python-telegram-bot.org/web_app")
    login_url = LoginUrl("https://python-telegram-bot.org/login")
    switch_inline_query = "query"
    switch_inline_query_current_chat = "current"
    switch_inline_query_chosen_chat = SwitchInlineQueryChosenChat("chosen", allow_user_chats=True)
    copy_text = CopyTextButton("copy")
    disabled = DisabledButton()


@pytest.fixture(scope="module")
def rich_message_button():
    return RichMessageButton(
        text=RichMessageButtonTestBase.text,
        style=RichMessageButtonTestBase.style,
        url=RichMessageButtonTestBase.url,
        callback_data=RichMessageButtonTestBase.callback_data,
        web_app=RichMessageButtonTestBase.web_app,
        login_url=RichMessageButtonTestBase.login_url,
        switch_inline_query=RichMessageButtonTestBase.switch_inline_query,
        switch_inline_query_current_chat=RichMessageButtonTestBase.switch_inline_query_current_chat,
        switch_inline_query_chosen_chat=RichMessageButtonTestBase.switch_inline_query_chosen_chat,
        copy_text=RichMessageButtonTestBase.copy_text,
        disabled=RichMessageButtonTestBase.disabled,
    )


class TestRichMessageButtonWithoutRequest(RichMessageButtonTestBase):
    def test_slot_behaviour(self, rich_message_button):
        for attr in rich_message_button.__slots__:
            assert getattr(rich_message_button, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(rich_message_button)) == len(set(mro_slots(rich_message_button)))

    def test_de_json(self, rich_message_button, offline_bot):
        json_dict = rich_message_button.to_dict()
        button = RichMessageButton.de_json(json_dict, offline_bot)
        assert button.api_kwargs == {}
        assert button.text == self.text
        assert button.style == self.style
        assert button.url == self.url
        assert button.callback_data == self.callback_data
        assert button.web_app == self.web_app
        assert button.login_url == self.login_url
        assert button.switch_inline_query == self.switch_inline_query
        assert button.switch_inline_query_current_chat == self.switch_inline_query_current_chat
        assert button.switch_inline_query_chosen_chat == self.switch_inline_query_chosen_chat
        assert button.copy_text == self.copy_text
        assert button.disabled == self.disabled

    def test_to_dict(self, rich_message_button):
        assert rich_message_button.to_dict() == {
            "text": ["Open ", self.text[1].to_dict()],
            "style": self.style,
            "url": self.url,
            "callback_data": self.callback_data,
            "web_app": self.web_app.to_dict(),
            "login_url": self.login_url.to_dict(),
            "switch_inline_query": self.switch_inline_query,
            "switch_inline_query_current_chat": self.switch_inline_query_current_chat,
            "switch_inline_query_chosen_chat": self.switch_inline_query_chosen_chat.to_dict(),
            "copy_text": self.copy_text.to_dict(),
            "disabled": {},
        }

    def test_equality(self):
        a = RichMessageButton("text", callback_data="data")
        b = RichMessageButton("text", callback_data="data")
        c = RichMessageButton("text", callback_data="other")
        d = RichMessageButton("other", callback_data="data")
        e = RichMessageButton("text", callback_data="data", disabled=DisabledButton())
        f = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)
        for other in (c, d, e, f):
            assert a != other
            assert hash(a) != hash(other)
