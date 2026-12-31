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
import inspect
from collections.abc import Sequence

import pytest

from telegram import (
    BotCommand,
    Chat,
    Checklist,
    ChecklistTask,
    ExternalReplyInfo,
    Giveaway,
    LinkPreviewOptions,
    LivePhoto,
    MessageEntity,
    MessageOriginUser,
    PaidMediaInfo,
    PaidMediaPreview,
    ReplyParameters,
    RichTextBold,
    RichTextItalic,
    TextQuote,
    User,
    Widget,
)
from telegram._richtext import RichTextInput


@pytest.fixture(scope="module")
def external_reply_info():
    return ExternalReplyInfo(
        origin=ExternalReplyInfoTestBase.origin,
        chat=ExternalReplyInfoTestBase.chat,
        message_id=ExternalReplyInfoTestBase.message_id,
        link_preview_options=ExternalReplyInfoTestBase.link_preview_options,
        giveaway=ExternalReplyInfoTestBase.giveaway,
        paid_media=ExternalReplyInfoTestBase.paid_media,
        checklist=ExternalReplyInfoTestBase.checklist,
        live_photo=ExternalReplyInfoTestBase.live_photo,
        widget=ExternalReplyInfoTestBase.widget,
    )


class ExternalReplyInfoTestBase:
    origin = MessageOriginUser(
        dtm.datetime.now(dtm.UTC).replace(microsecond=0), User(1, "user", False)
    )
    chat = Chat(1, Chat.SUPERGROUP)
    message_id = 123
    link_preview_options = LinkPreviewOptions(True)
    giveaway = Giveaway(
        (Chat(1, Chat.CHANNEL), Chat(2, Chat.SUPERGROUP)),
        dtm.datetime.now(dtm.UTC).replace(microsecond=0),
        1,
    )
    paid_media = PaidMediaInfo(5, [PaidMediaPreview(10, 10, 10)])
    checklist = Checklist(
        title="Checklist Title",
        tasks=[
            ChecklistTask(text="Item 1", id=1),
            ChecklistTask(text="Item 2", id=2),
        ],
    )
    live_photo = LivePhoto(
        file_id="file_id",
        file_unique_id="file_unique_id",
        width=100,
        height=100,
        duration=dtm.timedelta(seconds=10),
        photo=[],
        mime_type="image/jpeg",
        file_size=1024,
    )
    widget = Widget(html="<b>widget</b>", id="widget_id", public_data="public")


class TestExternalReplyInfoWithoutRequest(ExternalReplyInfoTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "origin": self.origin.to_dict(),
            "chat": self.chat.to_dict(),
            "message_id": self.message_id,
            "link_preview_options": self.link_preview_options.to_dict(),
            "giveaway": self.giveaway.to_dict(),
            "paid_media": self.paid_media.to_dict(),
            "checklist": self.checklist.to_dict(),
            "live_photo": self.live_photo.to_dict(),
            "widget": self.widget.to_dict(),
        }

        external_reply_info = ExternalReplyInfo.de_json(json_dict, offline_bot)
        assert external_reply_info.api_kwargs == {}

        assert external_reply_info.origin == self.origin
        assert external_reply_info.chat == self.chat
        assert external_reply_info.message_id == self.message_id
        assert external_reply_info.link_preview_options == self.link_preview_options
        assert external_reply_info.giveaway == self.giveaway
        assert external_reply_info.paid_media == self.paid_media
        assert external_reply_info.checklist == self.checklist
        assert external_reply_info.live_photo == self.live_photo
        assert external_reply_info.widget == self.widget

    def test_to_dict(self, external_reply_info):
        ext_reply_info_dict = external_reply_info.to_dict()

        assert isinstance(ext_reply_info_dict, dict)
        assert ext_reply_info_dict["origin"] == self.origin.to_dict()
        assert ext_reply_info_dict["chat"] == self.chat.to_dict()
        assert ext_reply_info_dict["message_id"] == self.message_id
        assert ext_reply_info_dict["link_preview_options"] == self.link_preview_options.to_dict()
        assert ext_reply_info_dict["giveaway"] == self.giveaway.to_dict()
        assert ext_reply_info_dict["paid_media"] == self.paid_media.to_dict()
        assert ext_reply_info_dict["checklist"] == self.checklist.to_dict()
        assert ext_reply_info_dict["live_photo"] == self.live_photo.to_dict()
        assert ext_reply_info_dict["widget"] == self.widget.to_dict()

    def test_equality(self, external_reply_info):
        a = external_reply_info
        b = ExternalReplyInfo(origin=self.origin)
        c = ExternalReplyInfo(
            origin=MessageOriginUser(
                dtm.datetime.now(dtm.UTC).replace(tzinfo=None), User(2, "user", False)
            )
        )

        d = BotCommand("start", "description")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)


@pytest.fixture(scope="module")
def text_quote():
    return TextQuote(
        text=TextQuoteTestBase.text,
        position=TextQuoteTestBase.position,
        entities=TextQuoteTestBase.entities,
        is_manual=TextQuoteTestBase.is_manual,
    )


class TextQuoteTestBase:
    text = "text"
    position = 1
    entities = [
        MessageEntity(MessageEntity.MENTION, 1, 2),
        MessageEntity(MessageEntity.EMAIL, 3, 4),
    ]
    is_manual = True


class TestTextQuoteWithoutRequest(TextQuoteTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "text": self.text,
            "position": self.position,
            "entities": [entity.to_dict() for entity in self.entities],
            "is_manual": self.is_manual,
        }

        text_quote = TextQuote.de_json(json_dict, offline_bot)
        assert text_quote.api_kwargs == {}

        assert text_quote.text == self.text
        assert text_quote.position == self.position
        assert text_quote.entities == tuple(self.entities)
        assert text_quote.is_manual == self.is_manual

    def test_to_dict(self, text_quote):
        text_quote_dict = text_quote.to_dict()

        assert isinstance(text_quote_dict, dict)
        assert text_quote_dict["text"] == self.text
        assert text_quote_dict["position"] == self.position
        assert text_quote_dict["entities"] == [entity.to_dict() for entity in self.entities]
        assert text_quote_dict["is_manual"] == self.is_manual

    def test_equality(self, text_quote):
        a = text_quote
        b = TextQuote(text=self.text, position=self.position)
        c = TextQuote(text="foo", position=self.position)
        d = TextQuote(text=self.text, position=7)

        e = BotCommand("start", "description")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)

        assert a != e
        assert hash(a) != hash(e)


@pytest.fixture(scope="module")
def reply_parameters():
    return ReplyParameters(
        message_id=ReplyParametersTestBase.message_id,
        chat_id=ReplyParametersTestBase.chat_id,
        allow_sending_without_reply=ReplyParametersTestBase.allow_sending_without_reply,
        quote=ReplyParametersTestBase.quote,
        quote_parse_mode=ReplyParametersTestBase.quote_parse_mode,
        quote_entities=ReplyParametersTestBase.quote_entities,
        quote_position=ReplyParametersTestBase.quote_position,
        checklist_task_id=ReplyParametersTestBase.checklist_task_id,
        poll_option_id=ReplyParametersTestBase.poll_option_id,
        ephemeral_message_id=ReplyParametersTestBase.message_id,
    )


class ReplyParametersTestBase:
    message_id = 123
    chat_id = 456
    allow_sending_without_reply = True
    quote = "foo"
    quote_parse_mode = "html"
    quote_entities = [
        MessageEntity(MessageEntity.MENTION, 1, 2),
        MessageEntity(MessageEntity.EMAIL, 3, 4),
    ]
    quote_position = 5
    checklist_task_id = 9
    poll_option_id = "213"


class TestReplyParametersWithoutRequest(ReplyParametersTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "message_id": self.message_id,
            "chat_id": self.chat_id,
            "allow_sending_without_reply": self.allow_sending_without_reply,
            "quote": self.quote,
            "quote_parse_mode": self.quote_parse_mode,
            "quote_entities": [entity.to_dict() for entity in self.quote_entities],
            "quote_position": self.quote_position,
            "checklist_task_id": self.checklist_task_id,
            "poll_option_id": self.poll_option_id,
            "ephemeral_message_id": self.message_id,
        }

        reply_parameters = ReplyParameters.de_json(json_dict, offline_bot)
        assert reply_parameters.api_kwargs == {}

        assert reply_parameters.message_id == self.message_id
        assert reply_parameters.chat_id == self.chat_id
        assert reply_parameters.allow_sending_without_reply == self.allow_sending_without_reply
        assert reply_parameters.quote == self.quote
        assert reply_parameters.quote_parse_mode == self.quote_parse_mode
        assert reply_parameters.quote_entities == tuple(self.quote_entities)
        assert reply_parameters.quote_position == self.quote_position
        assert reply_parameters.checklist_task_id == self.checklist_task_id
        assert reply_parameters.poll_option_id == self.poll_option_id
        assert reply_parameters.ephemeral_message_id == self.message_id

    def test_to_dict(self, reply_parameters):
        reply_parameters_dict = reply_parameters.to_dict()

        assert isinstance(reply_parameters_dict, dict)
        assert reply_parameters_dict["message_id"] == self.message_id
        assert reply_parameters_dict["chat_id"] == self.chat_id
        assert (
            reply_parameters_dict["allow_sending_without_reply"]
            == self.allow_sending_without_reply
        )
        assert reply_parameters_dict["quote"] == self.quote
        assert reply_parameters_dict["quote_parse_mode"] == self.quote_parse_mode
        assert reply_parameters_dict["quote_entities"] == [
            entity.to_dict() for entity in self.quote_entities
        ]
        assert reply_parameters_dict["quote_position"] == self.quote_position
        assert reply_parameters_dict["checklist_task_id"] == self.checklist_task_id
        assert reply_parameters_dict["poll_option_id"] == self.poll_option_id
        assert reply_parameters_dict["ephemeral_message_id"] == self.message_id

    def test_equality(self, reply_parameters):
        both = ReplyParameters(message_id=self.message_id, ephemeral_message_id=self.message_id)
        regular = ReplyParameters(message_id=self.message_id)
        ephemeral = ReplyParameters(ephemeral_message_id=self.message_id)
        quoted = ReplyParameters(ephemeral_message_id=self.message_id, quote=self.quote)

        for first, second in ((reply_parameters, both), (ephemeral, quoted)):
            assert first == second
            assert hash(first) == hash(second)

        for first, second in (
            (reply_parameters, regular),
            (reply_parameters, ephemeral),
            (regular, ReplyParameters(message_id=7)),
            (regular, BotCommand("start", "description")),
            (ephemeral, ReplyParameters(ephemeral_message_id=7)),
            (ephemeral, regular),
        ):
            assert first != second
            assert hash(first) != hash(second)


class TestRichTextQuotesWithoutRequest:
    """``TextQuote.rich_texts`` and ``ReplyParameters.quote_rich_texts`` hold RichText values,
    which arrive as a string, an object or a list."""

    rich_texts = ["a", {"type": "bold", "text": "b"}, ["c", {"type": "italic", "text": "d"}]]
    expected = ("a", RichTextBold("b"), ("c", RichTextItalic("d")))

    def test_text_quote(self, offline_bot):
        json_dict = {"text": "abcd", "position": 0, "rich_texts": self.rich_texts}
        text_quote = TextQuote.de_json(json_dict, offline_bot)
        assert text_quote.api_kwargs == {}
        assert text_quote.rich_texts == self.expected
        nested = text_quote.rich_texts[2]
        assert isinstance(nested, tuple)
        assert isinstance(nested[1], RichTextItalic)
        assert nested[1].get_bot() is offline_bot
        assert text_quote.to_dict()["rich_texts"] == self.rich_texts

    def test_reply_parameters(self, offline_bot):
        json_dict = {"message_id": 1, "quote_rich_texts": self.rich_texts}
        reply_parameters = ReplyParameters.de_json(json_dict, offline_bot)
        assert reply_parameters.api_kwargs == {}
        assert reply_parameters.quote_rich_texts == self.expected
        assert reply_parameters.to_dict()["quote_rich_texts"] == self.rich_texts

    def test_defaults(self):
        assert TextQuote("t", 0).rich_texts == ()
        assert ReplyParameters(1).quote_rich_texts == ()
        assert "quote_rich_texts" not in ReplyParameters(1).to_dict()

    def test_init_annotation(self):
        # The nested tuples of the attributes are accepted as sequences
        expected = Sequence[RichTextInput] | None
        for cls, name in ((TextQuote, "rich_texts"), (ReplyParameters, "quote_rich_texts")):
            assert inspect.signature(cls).parameters[name].annotation == expected

    def test_init_converts(self):
        reply_parameters = ReplyParameters(1, quote_rich_texts=["a", ["b", RichTextBold("c")]])
        assert reply_parameters.quote_rich_texts == ("a", ("b", RichTextBold("c")))
