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
    Animation,
    Audio,
    Document,
    InputMediaAnimation,
    InputMediaAudio,
    InputMediaDocument,
    InputMediaPhoto,
    InputMediaVideo,
    InputMediaVoiceNote,
    InputRichBlock,
    InputRichBlockAnchor,
    InputRichBlockAnimation,
    InputRichBlockAudio,
    InputRichBlockBlockQuotation,
    InputRichBlockButtons,
    InputRichBlockCollage,
    InputRichBlockDetails,
    InputRichBlockDivider,
    InputRichBlockDocument,
    InputRichBlockExpandableBlockQuotation,
    InputRichBlockFooter,
    InputRichBlockList,
    InputRichBlockListItem,
    InputRichBlockMap,
    InputRichBlockMathematicalExpression,
    InputRichBlockParagraph,
    InputRichBlockPhoto,
    InputRichBlockPreformatted,
    InputRichBlockPullQuotation,
    InputRichBlockSectionHeading,
    InputRichBlockSlideshow,
    InputRichBlockTable,
    InputRichBlockThinking,
    InputRichBlockVideo,
    InputRichBlockVoiceNote,
    InputRichMessage,
    InputRichMessageMedia,
    Location,
    PhotoSize,
    RichBlock,
    RichBlockAnchor,
    RichBlockAnimation,
    RichBlockAudio,
    RichBlockBlockQuotation,
    RichBlockButtons,
    RichBlockCaption,
    RichBlockCollage,
    RichBlockDetails,
    RichBlockDivider,
    RichBlockDocument,
    RichBlockExpandableBlockQuotation,
    RichBlockFooter,
    RichBlockList,
    RichBlockListItem,
    RichBlockMap,
    RichBlockMathematicalExpression,
    RichBlockParagraph,
    RichBlockPhoto,
    RichBlockPreformatted,
    RichBlockPullQuotation,
    RichBlockSectionHeading,
    RichBlockSlideshow,
    RichBlockTable,
    RichBlockTableCell,
    RichBlockThinking,
    RichBlockVideo,
    RichBlockVoiceNote,
    RichMessage,
    RichMessageButton,
    RichTextBold,
    RichTextDateTime,
    RichTextItalic,
    Video,
    Voice,
)
from telegram.constants import (
    RichBlockHorizontalAlignment,
    RichBlockListItemType,
    RichBlockType,
    RichBlockVerticalAlignment,
)


class RichBlockTestBase:
    text = ("plain ", RichTextBold("bold"))
    text_json = ["plain ", {"type": "bold", "text": "bold"}]
    paragraph = RichBlockParagraph("paragraph")
    input_paragraph = InputRichBlockParagraph("paragraph")
    blocks_json = [{"type": "paragraph", "text": "paragraph"}]
    caption = RichBlockCaption(text, credit=RichTextItalic("credit"))
    caption_json = {"text": text_json, "credit": {"type": "italic", "text": "credit"}}
    cell = RichBlockTableCell("left", "top", text=text, is_header=True, colspan=2, rowspan=3)
    cell_json = {
        "align": "left",
        "valign": "top",
        "text": text_json,
        "is_header": True,
        "colspan": 2,
        "rowspan": 3,
    }
    item = RichBlockListItem(
        "1.", [paragraph], has_checkbox=True, is_checked=False, value=1, type="1"
    )
    input_item = InputRichBlockListItem(
        [input_paragraph], has_checkbox=True, is_checked=False, value=1, type="1"
    )
    input_item_json = {
        "blocks": blocks_json,
        "has_checkbox": True,
        "is_checked": False,
        "value": 1,
        "type": "1",
    }
    item_json = {"label": "1.", **input_item_json}
    button = RichMessageButton("button", callback_data="data")
    location = Location(longitude=14.42, latitude=50.08)
    duration = dtm.timedelta(seconds=1)
    animation = Animation("animation_id", "animation_unique", 10, 10, duration)
    audio = Audio("audio_id", "audio_unique", duration)
    document = Document("document_id", "document_unique")
    photo = PhotoSize("photo_id", "photo_unique", 10, 10)
    video = Video("video_id", "video_unique", 10, 10, duration)
    voice = Voice("voice_id", "voice_unique", duration)
    photo_block = RichBlockPhoto([photo], has_spoiler=True, caption=caption)
    input_photo = InputRichBlockPhoto(InputMediaPhoto("photo_id"), caption)
    photo_json = {
        "type": "photo",
        "photo": [photo.to_dict()],
        "has_spoiler": True,
        "caption": caption_json,
    }
    input_photo_json = {
        "type": "photo",
        "photo": {"type": "photo", "media": "photo_id"},
        "caption": caption_json,
    }
    table_json = {
        "type": "table",
        "cells": [[cell_json]],
        "is_bordered": True,
        "is_striped": False,
        "is_compact": True,
        "caption": text_json,
    }
    map_json = {
        "type": "map",
        "location": location.to_dict(),
        "zoom": 10,
        "width": 300,
        "height": 200,
        "caption": caption_json,
    }

    pre_json = {"type": "pre", "text": "print(1)", "language": "python"}
    mathematical_expression_json = {"type": "mathematical_expression", "expression": "x^2"}
    blockquote_json = {"type": "blockquote", "blocks": blocks_json, "credit": text_json}
    expandable_blockquote_json = {
        "type": "expandable_blockquote",
        "blocks": blocks_json,
        "credit": text_json,
    }
    pullquote_json = {"type": "pullquote", "text": text_json, "credit": text_json}
    details_json = {
        "type": "details",
        "summary": text_json,
        "blocks": blocks_json,
        "is_open": True,
    }
    buttons_json = {"type": "buttons", "buttons": [button.to_dict()], "align": "center"}

    # (RichBlock, expected Bot API response data)
    rich_block_variants = [
        (RichBlockParagraph(text), {"type": "paragraph", "text": text_json}),
        (RichBlockSectionHeading(text, 2), {"type": "heading", "text": text_json, "size": 2}),
        (RichBlockPreformatted("print(1)", "python"), pre_json),
        (RichBlockFooter(text), {"type": "footer", "text": text_json}),
        (RichBlockDivider(), {"type": "divider"}),
        (RichBlockMathematicalExpression("x^2"), mathematical_expression_json),
        (RichBlockAnchor("anchor"), {"type": "anchor", "name": "anchor"}),
        (RichBlockList([item]), {"type": "list", "items": [item_json]}),
        (RichBlockBlockQuotation([paragraph], text), blockquote_json),
        (RichBlockExpandableBlockQuotation([paragraph], text), expandable_blockquote_json),
        (RichBlockPullQuotation(text, text), pullquote_json),
        (
            RichBlockCollage([photo_block], caption),
            {"type": "collage", "blocks": [photo_json], "caption": caption_json},
        ),
        (
            RichBlockSlideshow([photo_block], caption),
            {"type": "slideshow", "blocks": [photo_json], "caption": caption_json},
        ),
        (
            RichBlockTable(
                [[cell]], is_bordered=True, is_striped=False, is_compact=True, caption=text
            ),
            table_json,
        ),
        (RichBlockDetails(text, [paragraph], is_open=True), details_json),
        (RichBlockMap(location, 10, 300, 200, caption), map_json),
        (RichBlockButtons([button], "center"), buttons_json),
        (
            RichBlockAnimation(animation, has_spoiler=True, caption=caption),
            {
                "type": "animation",
                "animation": animation.to_dict(),
                "has_spoiler": True,
                "caption": caption_json,
            },
        ),
        (
            RichBlockAudio(audio, caption),
            {"type": "audio", "audio": audio.to_dict(), "caption": caption_json},
        ),
        (
            RichBlockDocument(document, caption),
            {"type": "document", "document": document.to_dict(), "caption": caption_json},
        ),
        (photo_block, photo_json),
        (
            RichBlockVideo(video, has_spoiler=True, caption=caption),
            {
                "type": "video",
                "video": video.to_dict(),
                "has_spoiler": True,
                "caption": caption_json,
            },
        ),
        (
            RichBlockVoiceNote(voice, caption),
            {"type": "voice_note", "voice_note": voice.to_dict(), "caption": caption_json},
        ),
        (RichBlockThinking(text), {"type": "thinking", "text": text_json}),
    ]

    # (InputRichBlock, expected Bot API request data)
    input_rich_block_variants = [
        (InputRichBlockParagraph(text), {"type": "paragraph", "text": text_json}),
        (InputRichBlockSectionHeading(text, 2), {"type": "heading", "text": text_json, "size": 2}),
        (InputRichBlockPreformatted("print(1)", "python"), pre_json),
        (InputRichBlockFooter(text), {"type": "footer", "text": text_json}),
        (InputRichBlockDivider(), {"type": "divider"}),
        (InputRichBlockMathematicalExpression("x^2"), mathematical_expression_json),
        (InputRichBlockAnchor("anchor"), {"type": "anchor", "name": "anchor"}),
        (InputRichBlockList([input_item]), {"type": "list", "items": [input_item_json]}),
        (InputRichBlockBlockQuotation([input_paragraph], text), blockquote_json),
        (
            InputRichBlockExpandableBlockQuotation([input_paragraph], text),
            expandable_blockquote_json,
        ),
        (InputRichBlockPullQuotation(text, text), pullquote_json),
        (
            InputRichBlockCollage([input_photo], caption),
            {"type": "collage", "blocks": [input_photo_json], "caption": caption_json},
        ),
        (
            InputRichBlockSlideshow([input_photo], caption),
            {"type": "slideshow", "blocks": [input_photo_json], "caption": caption_json},
        ),
        (
            InputRichBlockTable(
                [[cell]], is_bordered=True, is_striped=False, is_compact=True, caption=text
            ),
            table_json,
        ),
        (InputRichBlockDetails(text, [input_paragraph], is_open=True), details_json),
        (InputRichBlockMap(location, 10, 300, 200, caption), map_json),
        (InputRichBlockButtons([button], "center"), buttons_json),
        (
            InputRichBlockAnimation(InputMediaAnimation("id"), caption),
            {
                "type": "animation",
                "animation": {"type": "animation", "media": "id"},
                "caption": caption_json,
            },
        ),
        (
            InputRichBlockAudio(InputMediaAudio("id"), caption),
            {"type": "audio", "audio": {"type": "audio", "media": "id"}, "caption": caption_json},
        ),
        (
            InputRichBlockDocument(InputMediaDocument("id"), caption),
            {
                "type": "document",
                "document": {"type": "document", "media": "id"},
                "caption": caption_json,
            },
        ),
        (input_photo, input_photo_json),
        (
            InputRichBlockVideo(InputMediaVideo("id"), caption),
            {"type": "video", "video": {"type": "video", "media": "id"}, "caption": caption_json},
        ),
        (
            InputRichBlockVoiceNote(InputMediaVoiceNote("id"), caption),
            {
                "type": "voice_note",
                "voice_note": {"type": "voice_note", "media": "id"},
                "caption": caption_json,
            },
        ),
        (InputRichBlockThinking(text), {"type": "thinking", "text": text_json}),
    ]

    alternatives = {
        "size": 3,
        "zoom": 11,
        "width": 400,
        "height": 300,
        "location": Location(1.0, 2.0),
        "caption": None,
        "align": "right",
        "valign": "middle",
        "has_checkbox": False,
        "is_checked": True,
        "value": 2,
        "type": "i",
        "colspan": 1,
        "rowspan": 1,
        "is_header": False,
        "cells": (),
        "is_bordered": False,
        "is_striped": True,
        "is_compact": False,
        "is_open": False,
        "items": (),
        "blocks": (),
        "buttons": (),
        "has_spoiler": False,
        "animation": Animation("other", "other_unique", 10, 10, duration),
        "audio": Audio("other", "other_unique", duration),
        "document": Document("other", "other_unique"),
        "photo": (),
        "video": Video("other", "other_unique", 10, 10, duration),
        "voice_note": Voice("other", "other_unique", duration),
    }
    input_media = {
        "animation": InputMediaAnimation("other"),
        "audio": InputMediaAudio("other"),
        "document": InputMediaDocument("other"),
        "photo": InputMediaPhoto("other"),
        "video": InputMediaVideo("other"),
        "voice_note": InputMediaVoiceNote("other"),
    }


class TestRichBlockWithoutRequest(RichBlockTestBase):
    def test_all_types_covered(self):
        for variants in (self.rich_block_variants, self.input_rich_block_variants):
            assert len(variants) == len(RichBlockType)
            assert {data["type"] for _, data in variants} == set(RichBlockType)

    @pytest.mark.parametrize("cls", [RichBlock, InputRichBlock])
    def test_type_enum_conversion(self, cls):
        assert cls("paragraph").type is RichBlockType.PARAGRAPH
        assert cls("unknown").type == "unknown"

    def test_de_json(self, offline_bot):
        data = {"type": "unknown", "extra": 1}
        block = RichBlock.de_json(data, offline_bot)
        assert type(block) is RichBlock
        assert block.type == "unknown"
        assert block.api_kwargs == {"extra": 1}
        quote = RichBlockBlockQuotation.de_json({"blocks": [data]}, offline_bot)
        assert quote.blocks == (block,)
        assert quote.blocks[0].api_kwargs == {"extra": 1}

        pull_quote = InputRichBlockPullQuotation.de_json(self.pullquote_json, offline_bot)
        assert pull_quote.text == pull_quote.credit == self.text
        assert pull_quote.to_dict() == self.pullquote_json

    @pytest.mark.parametrize("cls", [RichBlock, InputRichBlock])
    def test_to_dict(self, cls):
        assert cls("paragraph").to_dict() == {"type": "paragraph"}

    @pytest.mark.parametrize("cls", [RichBlock, InputRichBlock])
    def test_equality(self, cls):
        block = cls("paragraph")
        same = cls(RichBlockType.PARAGRAPH)
        assert block == same
        assert hash(block) == hash(same)
        for other in (cls("heading"), RichBlockParagraph("text"), InputRichBlockParagraph("text")):
            assert block != other
            assert hash(block) != hash(other)

    @pytest.mark.parametrize("cells", [[RichBlockTestBase.cell], "abc", [["a", ["b"]]]])
    def test_cells_must_be_nested(self, cells):
        for cls in (RichBlockTable, InputRichBlockTable):
            with pytest.raises(ValueError, match="sequence of sequences"):
                cls(cells)

    def test_sequences_stored_as_tuples(self):
        assert RichBlockTable([[self.cell]], caption=["a", "b"]).caption == ("a", "b")
        assert InputRichBlockTable([[self.cell]]).cells == ((self.cell,),)
        assert RichBlockDetails("s", [self.paragraph]).blocks == (self.paragraph,)
        assert InputRichBlockParagraph(["a", RichTextItalic("b")]).text == (
            "a",
            RichTextItalic("b"),
        )

    def test_optional_rich_text(self):
        assert RichBlockBlockQuotation([self.paragraph]).credit is None
        assert InputRichBlockTable([[self.cell]]).caption is None


@pytest.mark.parametrize(
    ("block", "json_dict"),
    RichBlockTestBase.rich_block_variants,
    ids=[type(block).__name__ for block, _ in RichBlockTestBase.rich_block_variants],
)
class TestRichBlockVariantsWithoutRequest(RichBlockTestBase):
    def test_de_json(self, block, json_dict, offline_bot):
        result = RichBlock.de_json(json_dict, offline_bot)
        assert type(result) is type(block)
        assert result.api_kwargs == {}
        assert result.get_bot() is offline_bot
        assert result == block
        assert type(block).de_json(json_dict, offline_bot) == block

        if isinstance(result, RichBlockPhoto):
            assert isinstance(result.caption, RichBlockCaption)
            assert result.caption.api_kwargs == {}
            assert result.caption.get_bot() is offline_bot
            assert isinstance(result.caption.credit, RichTextItalic)
            assert result.caption.credit.get_bot() is offline_bot

    def test_to_dict(self, block, json_dict):
        assert block.to_dict() == json_dict

    def test_equality(self, block, json_dict):
        same = replace(block)
        assert block == same
        assert hash(block) == hash(same)
        assert block != self.button
        assert hash(block) != hash(self.button)

        for field in json_dict.keys() - {"type"}:
            other = replace(block, **{field: self.alternatives.get(field, "other")})
            assert block != other, field
            assert hash(block) != hash(other), field


@pytest.mark.parametrize(
    ("block", "json_dict"),
    RichBlockTestBase.input_rich_block_variants,
    ids=[type(block).__name__ for block, _ in RichBlockTestBase.input_rich_block_variants],
)
class TestInputRichBlockVariantsWithoutRequest(RichBlockTestBase):
    def test_to_dict(self, block, json_dict):
        if isinstance(block, InputRichBlockList):
            assert block.items[0].type is RichBlockListItemType.DECIMAL_NUMBERS
        assert block.to_dict() == json_dict

    def test_equality(self, block, json_dict):
        same = replace(block)
        assert block == same
        assert hash(block) == hash(same)
        assert block != self.input_item
        assert hash(block) != hash(self.input_item)

        for field in json_dict.keys() - {"type"}:
            value = self.input_media.get(field, self.alternatives.get(field, "other"))
            other = replace(block, **{field: value})
            # Input media can compare equal even when their file IDs differ.
            if field in self.input_media and getattr(block, field) == value:
                assert block == other
                assert hash(block) == hash(other)
            else:
                assert block != other, field
                assert hash(block) != hash(other), field


@pytest.mark.parametrize(
    ("component", "json_dict"),
    [
        (RichBlockTestBase.caption, RichBlockTestBase.caption_json),
        (RichBlockTestBase.cell, RichBlockTestBase.cell_json),
        (RichBlockTestBase.item, RichBlockTestBase.item_json),
        (RichBlockTestBase.input_item, RichBlockTestBase.input_item_json),
    ],
    ids=["caption", "table-cell", "list-item", "input-list-item"],
)
class TestRichBlockComponentsWithoutRequest(RichBlockTestBase):
    def test_equality(self, component, json_dict):
        same = replace(component)
        assert component == same
        assert hash(component) == hash(same)
        assert component != self.button
        assert hash(component) != hash(self.button)

        for field in json_dict:
            other = replace(component, **{field: self.alternatives.get(field, "other")})
            assert component != other, field
            assert hash(component) != hash(other), field


class TestRichMessageWithoutRequest(RichBlockTestBase):
    def test_de_json(self, tz_bot):
        date = {
            "type": "date_time",
            "text": "now",
            "unix_time": 1700000000,
            "date_time_format": "t",
        }
        data = {
            "blocks": [
                {"type": "heading", "text": "Heading", "size": 2},
                {"type": "list", "items": [self.item_json]},
                {"type": "table", "cells": [[self.cell_json, {"align": "left", "valign": "top"}]]},
                {"type": "blockquote", "blocks": self.blocks_json, "credit": ["Starts ", date]},
            ],
            "is_rtl": True,
        }
        message = RichMessage.de_json(data, tz_bot)
        assert message.api_kwargs == {}
        assert message.is_rtl is True
        heading, rich_list, table, quote = message.blocks
        assert heading == RichBlockSectionHeading("Heading", 2)
        assert isinstance(rich_list, RichBlockList)
        assert rich_list.items == (self.item,)
        item = rich_list.items[0]
        assert item.api_kwargs == {}
        assert item.type is RichBlockListItemType.DECIMAL_NUMBERS
        assert item.has_checkbox is True
        assert item.is_checked is False
        assert item.get_bot() is tz_bot
        assert item.blocks[0].get_bot() is tz_bot
        assert isinstance(table, RichBlockTable)
        assert table.cells == ((self.cell, RichBlockTableCell("left", "top")),)
        cell = table.cells[0][0]
        assert cell.api_kwargs == {}
        assert cell.get_bot() is tz_bot
        assert cell.is_header is True
        assert cell.align is RichBlockHorizontalAlignment.LEFT
        assert cell.valign is RichBlockVerticalAlignment.TOP
        assert isinstance(quote, RichBlockBlockQuotation)
        assert quote.blocks == (self.paragraph,)
        assert isinstance(quote.credit, tuple)
        nested = quote.credit[1]
        assert isinstance(nested, RichTextDateTime)
        assert nested.get_bot() is tz_bot
        assert nested.unix_time.tzinfo is tz_bot.defaults.tzinfo
        assert message.to_dict() == data

    def test_to_dict(self):
        assert RichMessage([self.paragraph]).to_dict() == {"blocks": self.blocks_json}

    def test_equality(self):
        message = RichMessage([self.paragraph])
        same = RichMessage((self.paragraph,))
        assert message == same
        assert hash(message) == hash(same)
        for other in (
            RichMessage([self.paragraph], is_rtl=True),
            RichMessage([RichBlockFooter("x")]),
            self.paragraph,
        ):
            assert message != other
            assert hash(message) != hash(other)


class TestInputRichMessageMediaWithoutRequest:
    def test_de_json(self, offline_bot):
        data = {"id": "photo-1", "media": {"type": "photo", "media": "file_id"}}
        media = InputRichMessageMedia.de_json(data, offline_bot)
        assert media.api_kwargs == {}
        assert media.id == "photo-1"
        assert media.to_dict() == data

        missing = InputRichMessageMedia.de_json({"id": "photo-1"}, offline_bot)
        assert missing.to_dict() == {"id": "photo-1"}
        assert missing != media

    def test_to_dict(self):
        media = InputRichMessageMedia("photo-1", InputMediaPhoto("file_id"))
        assert media.to_dict() == {"id": "photo-1", "media": {"type": "photo", "media": "file_id"}}

    def test_equality(self):
        media = InputRichMessageMedia("photo-1", InputMediaPhoto("id"))
        same = InputRichMessageMedia("photo-1", InputMediaPhoto("id"))
        assert media == same
        assert hash(media) == hash(same)
        for other in (
            InputRichMessageMedia("photo-2", InputMediaPhoto("id")),
            InputRichMessageMedia("photo-1", InputMediaVideo("id")),
            media.media,
        ):
            assert media != other
            assert hash(media) != hash(other)


class TestInputRichMessageWithoutRequest(RichBlockTestBase):
    def test_to_dict(self):
        media = InputRichMessageMedia("photo-1", InputMediaPhoto("file_id"))
        html = '<img src="tg://photo?id=photo-1"/>'
        message = InputRichMessage(
            html=html, media=[media], is_rtl=True, skip_entity_detection=True
        )
        assert message.media == (media,)
        assert message.blocks == ()
        assert message.to_dict() == {
            "html": html,
            "media": [media.to_dict()],
            "is_rtl": True,
            "skip_entity_detection": True,
        }
        assert InputRichMessage([self.input_paragraph]).to_dict() == {"blocks": self.blocks_json}
        assert InputRichMessage(markdown="**bold**").to_dict() == {"markdown": "**bold**"}

    def test_equality(self):
        media = InputRichMessageMedia("photo", InputMediaPhoto("a"))
        message = InputRichMessage(html="a", media=[media])
        same = InputRichMessage(html="a", media=(media,))
        assert message == same
        assert hash(message) == hash(same)
        for different in (
            replace(message, html="b"),
            replace(message, media=[]),
            replace(message, is_rtl=True),
            replace(message, skip_entity_detection=True),
            self.input_paragraph,
        ):
            assert message != different
            assert hash(message) != hash(different)

        assert len({InputRichMessage(markdown="a"), InputRichMessage(markdown="b")}) == 2
