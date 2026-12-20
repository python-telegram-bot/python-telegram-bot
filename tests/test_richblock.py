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
    Animation,
    Audio,
    Dice,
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
    paragraph = RichBlockParagraph("paragraph")
    caption = RichBlockCaption("caption", credit="credit")
    cell = RichBlockTableCell(
        RichBlockHorizontalAlignment.LEFT, RichBlockVerticalAlignment.TOP, text="cell"
    )
    item = RichBlockListItem(
        "1.", (RichBlockParagraph("item"),), value=1, type=RichBlockListItemType.DECIMAL_NUMBERS
    )
    location = Location(longitude=14.42, latitude=50.08)
    photo = (PhotoSize("photo_id", "photo_unique", 10, 10),)
    animation = Animation("animation_id", "animation_unique", 10, 10, 1)
    audio = Audio("audio_id", "audio_unique", 1)
    document = Document("document_id", "document_unique")
    video = Video("video_id", "video_unique", 10, 10, 1)
    voice = Voice("voice_id", "voice_unique", 1)
    button = RichMessageButton("button", callback_data="data")


B = RichBlockTestBase
# class -> keyword arguments, covering every field
CASES = {
    RichBlockParagraph: {"text": B.text},
    RichBlockSectionHeading: {"text": B.text, "size": 2},
    RichBlockPreformatted: {"text": "print(1)", "language": "python"},
    RichBlockFooter: {"text": B.text},
    RichBlockDivider: {},
    RichBlockMathematicalExpression: {"expression": "x^2"},
    RichBlockAnchor: {"name": "anchor"},
    RichBlockList: {"items": (B.item,)},
    RichBlockBlockQuotation: {"blocks": (B.paragraph,), "credit": "credit"},
    RichBlockExpandableBlockQuotation: {"blocks": (B.paragraph,), "credit": "credit"},
    RichBlockPullQuotation: {"text": B.text, "credit": "credit"},
    RichBlockCollage: {"blocks": (RichBlockPhoto(B.photo),), "caption": B.caption},
    RichBlockSlideshow: {"blocks": (RichBlockPhoto(B.photo),), "caption": B.caption},
    RichBlockTable: {
        "cells": ((B.cell, B.cell), (B.cell, B.cell)),
        "is_bordered": True,
        "is_striped": True,
        "is_compact": True,
        "caption": B.text,
    },
    RichBlockDetails: {"summary": B.text, "blocks": (B.paragraph,), "is_open": True},
    RichBlockMap: {
        "location": B.location,
        "zoom": 10,
        "width": 300,
        "height": 200,
        "caption": B.caption,
    },
    RichBlockButtons: {"buttons": (B.button,), "align": RichBlockHorizontalAlignment.CENTER},
    RichBlockAnimation: {"animation": B.animation, "has_spoiler": True, "caption": B.caption},
    RichBlockAudio: {"audio": B.audio, "caption": B.caption},
    RichBlockDocument: {"document": B.document, "caption": B.caption},
    RichBlockPhoto: {"photo": B.photo, "has_spoiler": True, "caption": B.caption},
    RichBlockVideo: {"video": B.video, "has_spoiler": True, "caption": B.caption},
    RichBlockVoiceNote: {"voice_note": B.voice, "caption": B.caption},
    RichBlockThinking: {"text": B.text},
}
# Helper classes that are not blocks
HELPER_CASES = {
    RichBlockCaption: {"text": B.text, "credit": "credit"},
    RichBlockTableCell: {
        "align": RichBlockHorizontalAlignment.CENTER,
        "valign": RichBlockVerticalAlignment.BOTTOM,
        "text": B.text,
        "is_header": True,
        "colspan": 2,
        "rowspan": 3,
    },
    RichBlockListItem: {
        "label": "a.",
        "blocks": (B.paragraph,),
        "has_checkbox": True,
        "is_checked": True,
        "value": 1,
        "type": RichBlockListItemType.LOWERCASE_LETTERS,
    },
}
ALL_CASES = {**CASES, **HELPER_CASES}

OTHER_OBJECTS = {
    Location: Location(longitude=1.0, latitude=2.0),
    RichBlockCaption: RichBlockCaption("other"),
    Animation: Animation("other", "other_unique", 10, 10, 1),
    Audio: Audio("other", "other_unique", 1),
    Document: Document("other", "other_unique"),
    Video: Video("other", "other_unique", 10, 10, 1),
    Voice: Voice("other", "other_unique", 1),
}


def other_value(value):
    """A value of the same kind that is not equal to ``value``."""
    if isinstance(value, bool):
        return not value
    if isinstance(value, RichBlockHorizontalAlignment):
        return RichBlockHorizontalAlignment.RIGHT
    if isinstance(value, RichBlockVerticalAlignment):
        return RichBlockVerticalAlignment.MIDDLE
    if isinstance(value, RichBlockListItemType):
        return RichBlockListItemType.UPPERCASE_ROMAN_NUMERALS
    if isinstance(value, int):
        return value + 1
    if isinstance(value, str):
        return f"other {value}"
    if isinstance(value, tuple):
        return ()
    return OTHER_OBJECTS[type(value)]


def make(cls):
    return cls(**ALL_CASES[cls])


@pytest.fixture(params=list(CASES), ids=lambda cls: cls.__name__)
def rich_block_class(request):
    return request.param


@pytest.fixture(params=list(ALL_CASES), ids=lambda cls: cls.__name__)
def any_class(request):
    return request.param


class TestRichBlockWithoutRequest(RichBlockTestBase):
    def test_all_types_covered(self):
        assert {make(cls).type for cls in CASES} == set(RichBlockType)

    def test_type_enum_conversion(self):
        assert type(RichBlock(RichBlockType.PARAGRAPH).type) is RichBlockType
        assert RichBlock("unknown").type == "unknown"

    def test_de_json_dispatch(self, rich_block_class, offline_bot):
        block = make(rich_block_class)
        result = RichBlock.de_json(block.to_dict(), offline_bot)
        assert type(result) is rich_block_class
        assert result.api_kwargs == {}
        assert result == block
        for key, value in CASES[rich_block_class].items():
            assert getattr(result, key) == value

    def test_de_json_round_trip(self, any_class, offline_bot):
        data = make(any_class).to_dict()
        assert any_class.de_json(data, offline_bot).to_dict() == data

    def test_de_json_invalid_type(self, offline_bot):
        result = RichBlock.de_json({"type": "invalid", "x": 1}, offline_bot)
        assert type(result) is RichBlock
        assert result.api_kwargs == {"x": 1}

    def test_de_json_nested_invalid_type(self, offline_bot):
        data = {"type": RichBlockType.BLOCKQUOTE, "blocks": [{"type": "invalid", "x": 1}]}
        nested = RichBlockBlockQuotation.de_json(data, offline_bot).blocks[0]
        assert type(nested) is RichBlock
        assert nested.api_kwargs == {"x": 1}

    def test_to_dict(self):
        # The keys and shapes as documented by the Bot API
        assert make(RichBlockTable).to_dict() == {
            "type": "table",
            "cells": [[self.cell.to_dict()] * 2] * 2,
            "is_bordered": True,
            "is_striped": True,
            "is_compact": True,
            "caption": ["plain ", {"type": "bold", "text": "bold"}],
        }
        assert self.cell.to_dict() == {
            "align": "left",
            "valign": "top",
            "text": "cell",
        }
        assert make(RichBlockList).to_dict() == {
            "type": "list",
            "items": [
                {
                    "label": "1.",
                    "blocks": [{"type": "paragraph", "text": "item"}],
                    "value": 1,
                    "type": "1",
                }
            ],
        }
        assert make(RichBlockDivider).to_dict() == {"type": "divider"}

    def test_de_json_received_message(self, offline_bot):
        # Shapes as received from the Bot API: plain, array and object rich texts, nested blocks
        data = {
            "blocks": [
                {"type": "heading", "text": "Heading", "size": 2},
                {
                    "type": "list",
                    "items": [
                        {
                            "label": "",
                            "blocks": [{"type": "paragraph", "text": "done"}],
                            "has_checkbox": True,
                            "is_checked": True,
                        }
                    ],
                },
                {
                    "type": "table",
                    "cells": [
                        [
                            {"text": "H1", "is_header": True, "align": "left", "valign": "top"},
                            {
                                "text": {"type": "bold", "text": "H2"},
                                "is_header": True,
                                "align": "left",
                                "valign": "top",
                            },
                        ]
                    ],
                },
                {
                    "type": "blockquote",
                    "blocks": [{"type": "paragraph", "text": "quote"}],
                    "credit": "credit",
                },
            ]
        }
        message = RichMessage.de_json(data, offline_bot)
        heading, rich_list, table, quote = message.blocks
        assert heading == RichBlockSectionHeading("Heading", 2)
        assert rich_list.items[0].blocks == (RichBlockParagraph("done"),)
        assert rich_list.items[0].is_checked is True
        assert table.cells[0][1].text == RichTextBold("H2")
        assert table.cells[0][1].align is RichBlockHorizontalAlignment.LEFT
        assert quote.blocks == (RichBlockParagraph("quote"),)
        assert message.to_dict() == data

    @pytest.mark.parametrize("cells", [[RichBlockTestBase.cell], "abc", [["a", ["b"]]]])
    def test_cells_must_be_nested(self, cells):
        with pytest.raises(ValueError, match="sequence of sequences"):
            RichBlockTable(cells)
        with pytest.raises(ValueError, match="sequence of sequences"):
            InputRichBlockTable(cells)

    def test_sequences_stored_as_tuples(self):
        table = RichBlockTable([[self.cell]], caption=["a", "b"])
        assert table.cells == ((self.cell,),)
        assert table.caption == ("a", "b")
        assert RichBlockDetails("s", [self.paragraph]).blocks == (self.paragraph,)

    def test_optional_rich_text(self):
        assert RichBlockTableCell("left", "top").text is None
        assert RichBlockBlockQuotation([self.paragraph]).credit is None

    def test_equality(self, any_class):
        a = make(any_class)
        b = make(any_class)
        assert a == b
        assert hash(a) == hash(b)

        for field, value in ALL_CASES[any_class].items():
            c = any_class(**{**ALL_CASES[any_class], field: other_value(value)})
            assert a != c, field
            assert hash(a) != hash(c), field

        d = Dice(5, "test")
        assert a != d
        assert hash(a) != hash(d)

    def test_equality_across_types(self):
        assert RichBlockParagraph("a") != RichBlockFooter("a")
        assert hash(RichBlockParagraph("a")) != hash(RichBlockFooter("a"))
        assert RichBlockBlockQuotation(()) != RichBlockExpandableBlockQuotation(())


class TestRichMessageWithoutRequest(RichBlockTestBase):
    def test_de_json(self, offline_bot):
        data = {"blocks": [{"type": "paragraph", "text": "text"}], "is_rtl": True}
        message = RichMessage.de_json(data, offline_bot)
        assert message.blocks == (RichBlockParagraph("text"),)
        assert message.is_rtl is True
        assert message.api_kwargs == {}
        assert message.to_dict() == data

    def test_equality(self):
        a = RichMessage([self.paragraph])
        b = RichMessage((self.paragraph,))
        c = RichMessage([self.paragraph], is_rtl=True)
        d = RichMessage([RichBlockFooter("x")])
        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert a != d


# Input classes: class -> (keyword arguments, expected to_dict without the type)
INPUT_PARAGRAPH = InputRichBlockParagraph("paragraph")
INPUT_ITEM = InputRichBlockListItem(
    [INPUT_PARAGRAPH], has_checkbox=True, is_checked=False, value=2, type="i"
)
INPUT_CASES = {
    InputRichBlockParagraph: {"text": B.text},
    InputRichBlockSectionHeading: {"text": B.text, "size": 1},
    InputRichBlockPreformatted: {"text": "print(1)", "language": "python"},
    InputRichBlockFooter: {"text": B.text},
    InputRichBlockDivider: {},
    InputRichBlockMathematicalExpression: {"expression": "x^2"},
    InputRichBlockAnchor: {"name": "anchor"},
    InputRichBlockList: {"items": (INPUT_ITEM,)},
    InputRichBlockBlockQuotation: {"blocks": (INPUT_PARAGRAPH,), "credit": "credit"},
    InputRichBlockExpandableBlockQuotation: {"blocks": (INPUT_PARAGRAPH,), "credit": "credit"},
    InputRichBlockPullQuotation: {"text": B.text, "credit": "credit"},
    InputRichBlockCollage: {"blocks": (INPUT_PARAGRAPH,), "caption": B.caption},
    InputRichBlockSlideshow: {"blocks": (INPUT_PARAGRAPH,), "caption": B.caption},
    InputRichBlockTable: {
        "cells": ((B.cell,),),
        "is_bordered": True,
        "is_striped": False,
        "is_compact": True,
        "caption": "caption",
    },
    InputRichBlockDetails: {"summary": B.text, "blocks": (INPUT_PARAGRAPH,), "is_open": False},
    InputRichBlockMap: {
        "location": B.location,
        "zoom": 12,
        "width": 400,
        "height": 300,
        "caption": B.caption,
    },
    InputRichBlockButtons: {"buttons": (B.button,), "align": RichBlockHorizontalAlignment.RIGHT},
    InputRichBlockAnimation: {"animation": InputMediaAnimation("id"), "caption": B.caption},
    InputRichBlockAudio: {"audio": InputMediaAudio("id"), "caption": B.caption},
    InputRichBlockDocument: {"document": InputMediaDocument("id"), "caption": B.caption},
    InputRichBlockPhoto: {"photo": InputMediaPhoto("id"), "caption": B.caption},
    InputRichBlockVideo: {"video": InputMediaVideo("id"), "caption": B.caption},
    InputRichBlockVoiceNote: {"voice_note": InputMediaVoiceNote("id"), "caption": B.caption},
    InputRichBlockThinking: {"text": B.text},
}


def to_wire(value):
    if isinstance(value, tuple):
        return [to_wire(item) for item in value]
    if hasattr(value, "to_dict"):
        return value.to_dict()
    return value


@pytest.fixture(params=list(INPUT_CASES), ids=lambda cls: cls.__name__)
def input_rich_block_class(request):
    return request.param


class TestInputRichBlockWithoutRequest(RichBlockTestBase):
    def test_all_types_covered(self):
        assert {cls(**kwargs).type for cls, kwargs in INPUT_CASES.items()} == set(RichBlockType)

    def test_type_matches_received_block(self, input_rich_block_class):
        received = input_rich_block_class.__name__.removeprefix("Input")
        assert (
            input_rich_block_class(**INPUT_CASES[input_rich_block_class]).type
            == make(next(cls for cls in CASES if cls.__name__ == received)).type
        )

    def test_to_dict(self, input_rich_block_class):
        kwargs = INPUT_CASES[input_rich_block_class]
        block = input_rich_block_class(**kwargs)
        assert block.to_dict() == {
            "type": block.type,
            **{key: to_wire(value) for key, value in kwargs.items()},
        }

    def test_list_item_to_dict(self):
        assert INPUT_ITEM.to_dict() == {
            "blocks": [{"type": "paragraph", "text": "paragraph"}],
            "has_checkbox": True,
            "is_checked": False,
            "value": 2,
            "type": "i",
        }
        assert INPUT_ITEM.type is RichBlockListItemType.LOWERCASE_ROMAN_NUMERALS

    def test_type_enum_conversion(self):
        assert type(InputRichBlock(RichBlockType.PARAGRAPH).type) is RichBlockType
        assert InputRichBlock("unknown").type == "unknown"

    def test_sequences_stored_as_tuples(self):
        assert InputRichBlockTable([[self.cell]]).cells == ((self.cell,),)
        assert InputRichBlockParagraph(["a", RichTextItalic("b")]).text == (
            "a",
            RichTextItalic("b"),
        )


class TestInputRichMessageWithoutRequest(RichBlockTestBase):
    def test_to_dict(self):
        media = InputRichMessageMedia("photo-1", InputMediaPhoto("file_id"))
        message = InputRichMessage(
            html='<img src="tg://photo?id=photo-1"/>',
            media=[media],
            is_rtl=True,
            skip_entity_detection=True,
        )
        assert message.media == (media,)
        assert message.to_dict() == {
            "html": '<img src="tg://photo?id=photo-1"/>',
            "media": [{"id": "photo-1", "media": {"type": "photo", "media": "file_id"}}],
            "is_rtl": True,
            "skip_entity_detection": True,
        }

    def test_blocks_and_markdown(self):
        assert InputRichMessage(blocks=[INPUT_PARAGRAPH]).to_dict() == {
            "blocks": [{"type": "paragraph", "text": "paragraph"}]
        }
        assert InputRichMessage(markdown="**bold**").to_dict() == {"markdown": "**bold**"}
        assert InputRichMessage().blocks == ()
