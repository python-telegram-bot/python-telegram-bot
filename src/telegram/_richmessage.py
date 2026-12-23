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
"""This module contains objects that represent Telegram RichMessage and RichBlock classes."""

from collections.abc import Sequence
from typing import ClassVar

from telegram._chat import Chat
from telegram._files.animation import Animation
from telegram._files.audio import Audio
from telegram._files.document import Document
from telegram._files.inputmedia import (
    InputMediaAnimation,
    InputMediaAudio,
    InputMediaDocument,
    InputMediaPhoto,
    InputMediaVideo,
    InputMediaVoiceNote,
)
from telegram._files.location import Location
from telegram._files.photosize import PhotoSize
from telegram._files.video import Video
from telegram._files.voice import Voice
from telegram._inline.inlinekeyboardbutton import InlineKeyboardButton
from telegram._keyboardbutton import KeyboardButton
from telegram._richtext import RichText
from telegram._telegramobject import TelegramObject
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._copytextbutton import CopyTextButton
from telegram._disabledbutton import DisabledButton
from telegram._loginurl import LoginUrl
from telegram._switchinlinequerychosenchat import SwitchInlineQueryChosenChat
from telegram._webappinfo import WebAppInfo


@tg_dataclass()
class RichMessageButton(TelegramObject):
    """This object represents a button in a RichMessage . Exactly one of the fields other than text and style must be used to specify the type of the button.

    .. versionadded:: NEXT.VERSION
    """

    text: RichText = tg_field()
    style: str | None = tg_field(default=None)
    url: str | None = tg_field(default=None)
    callback_data: str | None = tg_field(default=None)
    web_app: WebAppInfo | None = tg_field(default=None)
    login_url: LoginUrl | None = tg_field(default=None)
    switch_inline_query: str | None = tg_field(default=None)
    switch_inline_query_current_chat: str | None = tg_field(default=None)
    switch_inline_query_chosen_chat: SwitchInlineQueryChosenChat | None = tg_field(default=None)
    copy_text: CopyTextButton | None = tg_field(default=None)
    disabled: DisabledButton | None = tg_field(default=None)


@tg_dataclass()
class RichBlockCaption(TelegramObject):
    """Caption of a rich formatted block.

    .. versionadded:: NEXT.VERSION
    """

    text: RichText = tg_field()
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class RichBlockTableCell(TelegramObject):
    """Cell in a table.

    .. versionadded:: NEXT.VERSION
    """

    align: str = tg_field()
    valign: str = tg_field()
    text: RichText | None = tg_field(default=None)
    is_header: bool | None = tg_field(default=None)
    colspan: int | None = tg_field(default=None)
    rowspan: int | None = tg_field(default=None)


@tg_dataclass()
class RichBlockListItem(TelegramObject):
    """An item of a list.

    .. versionadded:: NEXT.VERSION
    """

    label: str = tg_field()
    blocks: tuple["RichBlock", ...] = tg_field(converter=parse_sequence_arg)
    has_checkbox: bool | None = tg_field(default=None)
    is_checked: bool | None = tg_field(default=None)
    value: int | None = tg_field(default=None)
    type: str | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockListItem(TelegramObject):
    """An item of a list to be sent.

    .. versionadded:: NEXT.VERSION
    """

    blocks: tuple["InputRichBlock", ...] = tg_field(converter=parse_sequence_arg)
    has_checkbox: bool | None = tg_field(default=None)
    is_checked: bool | None = tg_field(default=None)
    value: int | None = tg_field(default=None)
    type: str | None = tg_field(default=None)


@tg_dataclass()
class RichBlock(TelegramObject):
    """Base class for Telegram RichBlock objects.

    .. versionadded:: NEXT.VERSION
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "paragraph": "RichBlockParagraph",
            "heading": "RichBlockSectionHeading",
            "pre": "RichBlockPreformatted",
            "footer": "RichBlockFooter",
            "divider": "RichBlockDivider",
            "mathematical_expression": "RichBlockMathematicalExpression",
            "anchor": "RichBlockAnchor",
            "list": "RichBlockList",
            "blockquote": "RichBlockBlockQuotation",
            "expandable_blockquote": "RichBlockExpandableBlockQuotation",
            "pullquote": "RichBlockPullQuotation",
            "collage": "RichBlockCollage",
            "slideshow": "RichBlockSlideshow",
            "table": "RichBlockTable",
            "details": "RichBlockDetails",
            "map": "RichBlockMap",
            "buttons": "RichBlockButtons",
            "animation": "RichBlockAnimation",
            "audio": "RichBlockAudio",
            "document": "RichBlockDocument",
            "photo": "RichBlockPhoto",
            "video": "RichBlockVideo",
            "voice_note": "RichBlockVoiceNote",
            "thinking": "RichBlockThinking",
        },
    )

    type: str = tg_field(compare=True)


@tg_dataclass()
class RichBlockParagraph(RichBlock):
    """A text paragraph, corresponding to the HTML tag <p> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="paragraph")
    text: RichText = tg_field()


@tg_dataclass()
class RichBlockSectionHeading(RichBlock):
    """A section heading, corresponding to the HTML tags <h1> , <h2> , <h3> , <h4> , <h5> , or <h6> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="heading")
    text: RichText = tg_field()
    size: int = tg_field()


@tg_dataclass()
class RichBlockPreformatted(RichBlock):
    """A preformatted text block, corresponding to the nested HTML tags <pre> and <code> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="pre")
    text: RichText = tg_field()
    language: str | None = tg_field(default=None)


@tg_dataclass()
class RichBlockFooter(RichBlock):
    """A footer, corresponding to the HTML tag <footer> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="footer")
    text: RichText = tg_field()


@tg_dataclass()
class RichBlockDivider(RichBlock):
    """A divider, corresponding to the HTML tag <hr/> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="divider")


@tg_dataclass()
class RichBlockMathematicalExpression(RichBlock):
    """A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag <tg-math-block> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="mathematical_expression")
    expression: str = tg_field()


@tg_dataclass()
class RichBlockAnchor(RichBlock):
    """A block with an anchor, corresponding to the HTML tag <a> with the attribute name .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="anchor")
    name: str = tg_field()


@tg_dataclass()
class RichBlockList(RichBlock):
    """A list of blocks, corresponding to the HTML tag <ul> or <ol> with multiple nested tags <li> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="list")
    items: tuple[RichBlockListItem, ...] = tg_field(converter=parse_sequence_arg)


@tg_dataclass()
class RichBlockBlockQuotation(RichBlock):
    """A block quotation, corresponding to the HTML tag <blockquote> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="blockquote")
    blocks: tuple[RichBlock, ...] = tg_field(converter=parse_sequence_arg)
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class RichBlockExpandableBlockQuotation(RichBlock):
    """A block quotation, corresponding to the HTML tag <blockquote> with the custom attribute \"expandable\" .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="expandable_blockquote")
    blocks: tuple[RichBlock, ...] = tg_field(converter=parse_sequence_arg)
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class RichBlockPullQuotation(RichBlock):
    """A quotation with centered text, loosely corresponding to the HTML tag <aside> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="pullquote")
    text: RichText = tg_field()
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class RichBlockCollage(RichBlock):
    """A collage, corresponding to the custom HTML tag <tg-collage> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="collage")
    blocks: tuple[RichBlock, ...] = tg_field(converter=parse_sequence_arg)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockSlideshow(RichBlock):
    """A slideshow, corresponding to the custom HTML tag <tg-slideshow> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="slideshow")
    blocks: tuple[RichBlock, ...] = tg_field(converter=parse_sequence_arg)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockTable(RichBlock):
    """A table, corresponding to the HTML tag <table> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="table")
    cells: tuple[tuple[RichBlockTableCell, ...], ...] = tg_field(converter=parse_sequence_arg)
    is_bordered: bool | None = tg_field(default=None)
    is_striped: bool | None = tg_field(default=None)
    is_compact: bool | None = tg_field(default=None)
    caption: RichText | None = tg_field(default=None)


@tg_dataclass()
class RichBlockDetails(RichBlock):
    """An expandable block for details disclosure, corresponding to the HTML tag <details> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="details")
    summary: RichText = tg_field()
    blocks: tuple[RichBlock, ...] = tg_field(converter=parse_sequence_arg)
    is_open: bool | None = tg_field(default=None)


@tg_dataclass()
class RichBlockMap(RichBlock):
    """A block with a map, corresponding to the custom HTML tag <tg-map> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="map")
    location: Location = tg_field()
    zoom: int = tg_field()
    width: int = tg_field()
    height: int = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockButtons(RichBlock):
    """A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag <tg-button-row> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="buttons")
    buttons: tuple[RichMessageButton, ...] = tg_field(converter=parse_sequence_arg)
    align: str | None = tg_field(default=None)


@tg_dataclass()
class RichBlockAnimation(RichBlock):
    """A block with an animation, corresponding to the HTML tag <video> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="animation")
    animation: Animation = tg_field()
    has_spoiler: bool | None = tg_field(default=None)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockAudio(RichBlock):
    """A block with a music file, corresponding to the HTML tag <audio> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="audio")
    audio: Audio = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockDocument(RichBlock):
    """A block with a general file, corresponding to the custom HTML tag <tg-document> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="document")
    document: Document = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockPhoto(RichBlock):
    """A block with a photo, corresponding to the HTML tag <img> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="photo")
    photo: tuple[PhotoSize, ...] = tg_field(converter=parse_sequence_arg)
    has_spoiler: bool | None = tg_field(default=None)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockVideo(RichBlock):
    """A block with a video, corresponding to the HTML tag <video> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="video")
    video: Video = tg_field()
    has_spoiler: bool | None = tg_field(default=None)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockVoiceNote(RichBlock):
    """A block with a voice note, corresponding to the HTML tag <audio> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="voice_note")
    voice_note: Voice = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class RichBlockThinking(RichBlock):
    """A block with a “Thinking…” placeholder, corresponding to the custom HTML tag <tg-thinking> . The block may be used only in sendRichMessageDraft ; therefore, it can't be received in messages. See https://t.me/addemoji/AIActions for examples of custom emoji that are recommended for usage in the block.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="thinking")
    text: RichText = tg_field()


@tg_dataclass()
class InputRichBlock(TelegramObject):
    """Base class for Telegram InputRichBlock objects.

    .. versionadded:: NEXT.VERSION
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "paragraph": "InputRichBlockParagraph",
            "heading": "InputRichBlockSectionHeading",
            "pre": "InputRichBlockPreformatted",
            "footer": "InputRichBlockFooter",
            "divider": "InputRichBlockDivider",
            "mathematical_expression": "InputRichBlockMathematicalExpression",
            "anchor": "InputRichBlockAnchor",
            "list": "InputRichBlockList",
            "blockquote": "InputRichBlockBlockQuotation",
            "expandable_blockquote": "InputRichBlockExpandableBlockQuotation",
            "pullquote": "InputRichBlockPullQuotation",
            "collage": "InputRichBlockCollage",
            "slideshow": "InputRichBlockSlideshow",
            "table": "InputRichBlockTable",
            "details": "InputRichBlockDetails",
            "map": "InputRichBlockMap",
            "buttons": "InputRichBlockButtons",
            "animation": "InputRichBlockAnimation",
            "audio": "InputRichBlockAudio",
            "document": "InputRichBlockDocument",
            "photo": "InputRichBlockPhoto",
            "video": "InputRichBlockVideo",
            "voice_note": "InputRichBlockVoiceNote",
            "thinking": "InputRichBlockThinking",
        },
    )

    type: str = tg_field(compare=True)


@tg_dataclass()
class InputRichBlockParagraph(InputRichBlock):
    """A text paragraph, corresponding to the HTML tag <p> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="paragraph")
    text: RichText = tg_field()


@tg_dataclass()
class InputRichBlockSectionHeading(InputRichBlock):
    """A section heading, corresponding to the HTML tags <h1> , <h2> , <h3> , <h4> , <h5> , or <h6> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="heading")
    text: RichText = tg_field()
    size: int = tg_field()


@tg_dataclass()
class InputRichBlockPreformatted(InputRichBlock):
    """A preformatted text block, corresponding to the nested HTML tags <pre> and <code> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="pre")
    text: RichText = tg_field()
    language: str | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockFooter(InputRichBlock):
    """A footer, corresponding to the HTML tag <footer> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="footer")
    text: RichText = tg_field()


@tg_dataclass()
class InputRichBlockDivider(InputRichBlock):
    """A divider, corresponding to the HTML tag <hr/> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="divider")


@tg_dataclass()
class InputRichBlockMathematicalExpression(InputRichBlock):
    """A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag <tg-math-block> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="mathematical_expression")
    expression: str = tg_field()


@tg_dataclass()
class InputRichBlockAnchor(InputRichBlock):
    """A block with an anchor, corresponding to the HTML tag <a> with the attribute name .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="anchor")
    name: str = tg_field()


@tg_dataclass()
class InputRichBlockList(InputRichBlock):
    """A list of blocks, corresponding to the HTML tag <ul> or <ol> with multiple nested tags <li> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="list")
    items: tuple[InputRichBlockListItem, ...] = tg_field(converter=parse_sequence_arg)


@tg_dataclass()
class InputRichBlockBlockQuotation(InputRichBlock):
    """A block quotation, corresponding to the HTML tag <blockquote> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="blockquote")
    blocks: tuple[InputRichBlock, ...] = tg_field(converter=parse_sequence_arg)
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockExpandableBlockQuotation(InputRichBlock):
    """A block quotation, corresponding to the HTML tag <blockquote> with the custom attribute \"expandable\" .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="expandable_blockquote")
    blocks: tuple[InputRichBlock, ...] = tg_field(converter=parse_sequence_arg)
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockPullQuotation(InputRichBlock):
    """A quotation with centered text, loosely corresponding to the HTML tag <aside> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="pullquote")
    text: RichText = tg_field()
    credit: RichText | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockCollage(InputRichBlock):
    """A collage, corresponding to the custom HTML tag <tg-collage> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="collage")
    blocks: tuple[InputRichBlock, ...] = tg_field(converter=parse_sequence_arg)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockSlideshow(InputRichBlock):
    """A slideshow, corresponding to the custom HTML tag <tg-slideshow> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="slideshow")
    blocks: tuple[InputRichBlock, ...] = tg_field(converter=parse_sequence_arg)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockTable(InputRichBlock):
    """A table, corresponding to the HTML tag <table> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="table")
    cells: tuple[tuple[RichBlockTableCell, ...], ...] = tg_field(converter=parse_sequence_arg)
    is_bordered: bool | None = tg_field(default=None)
    is_striped: bool | None = tg_field(default=None)
    is_compact: bool | None = tg_field(default=None)
    caption: RichText | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockDetails(InputRichBlock):
    """An expandable block for details disclosure, corresponding to the HTML tag <details> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="details")
    summary: RichText = tg_field()
    blocks: tuple[InputRichBlock, ...] = tg_field(converter=parse_sequence_arg)
    is_open: bool | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockMap(InputRichBlock):
    """A block with a map, corresponding to the custom HTML tag <tg-map> . The map's width and height must not exceed 10000 in total. The width and height ratio must be at most 20.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="map")
    location: Location = tg_field()
    zoom: int | None = tg_field(default=None)
    width: int | None = tg_field(default=None)
    height: int | None = tg_field(default=None)
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockButtons(InputRichBlock):
    """A block containing a list of buttons that are shown in one row, corresponding to the custom HTML tag <tg-button-row> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="buttons")
    buttons: tuple[RichMessageButton, ...] = tg_field(converter=parse_sequence_arg)
    align: str | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockAnimation(InputRichBlock):
    """A block with an animation, corresponding to the HTML tag <video> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="animation")
    animation: InputMediaAnimation = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockAudio(InputRichBlock):
    """A block with a music file, corresponding to the HTML tag <audio> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="audio")
    audio: InputMediaAudio = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockDocument(InputRichBlock):
    """A block with a general file, corresponding to the custom HTML tag <tg-document> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="document")
    document: InputMediaDocument = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockPhoto(InputRichBlock):
    """A block with a photo, corresponding to the HTML tag <img> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="photo")
    photo: InputMediaPhoto = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockVideo(InputRichBlock):
    """A block with a video, corresponding to the HTML tag <video> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="video")
    video: InputMediaVideo = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockVoiceNote(InputRichBlock):
    """A block with a voice note, corresponding to the HTML tag <audio> .

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="voice_note")
    voice_note: InputMediaVoiceNote = tg_field()
    caption: RichBlockCaption | None = tg_field(default=None)


@tg_dataclass()
class InputRichBlockThinking(InputRichBlock):
    """A block with a “Thinking…” placeholder, corresponding to the custom HTML tag <tg-thinking> . The block may be used only in sendRichMessageDraft ; therefore, it can't be received in messages. See https://t.me/addemoji/AIActions for examples of custom emoji that are recommended for usage in the block.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="thinking")
    text: RichText = tg_field()


@tg_dataclass()
class RichMessage(TelegramObject):
    """Rich formatted message.

    .. versionadded:: NEXT.VERSION
    """

    blocks: tuple[RichBlock, ...] = tg_field(converter=parse_sequence_arg)
    is_rtl: bool | None = tg_field(default=None)


@tg_dataclass()
class InputRichMessageMedia(TelegramObject):
    """Describes a media element embedded in an outgoing rich message.

    .. versionadded:: NEXT.VERSION
    """

    id: str = tg_field()
    media: InputMediaAnimation | InputMediaAudio | InputMediaDocument | InputMediaPhoto | InputMediaVideo | InputMediaVoiceNote = tg_field()


@tg_dataclass()
class InputRichMessage(TelegramObject):
    """Describes a rich message to be sent. Exactly one of the fields html , markdown , or blocks must be used.

    .. versionadded:: NEXT.VERSION
    """

    blocks: tuple[InputRichBlock, ...] = tg_field(default=None, converter=parse_sequence_arg)
    html: str | None = tg_field(default=None)
    markdown: str | None = tg_field(default=None)
    media: tuple[InputRichMessageMedia, ...] = tg_field(default=None, converter=parse_sequence_arg)
    is_rtl: bool | None = tg_field(default=None)
    skip_entity_detection: bool | None = tg_field(default=None)


@tg_dataclass()
class MessageGenerationStopped(TelegramObject):
    """This object describes an update about a user stopping message generation.

    .. versionadded:: NEXT.VERSION
    """

    chat: Chat = tg_field()
    draft_id: int = tg_field()
    message_thread_id: int | None = tg_field(default=None)
