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
"""This module contains the classes that represent Telegram rich formatted message blocks."""

from collections.abc import Sequence
from typing import ClassVar, TypeVar

from telegram import constants
from telegram._files.animation import Animation
from telegram._files.audio import Audio
from telegram._files.document import Document
from telegram._files.location import Location
from telegram._files.photosize import PhotoSize
from telegram._files.video import Video
from telegram._files.voice import Voice

# get_type_hints resolves RichTextInput in the generated constructor's module.
from telegram._richtext import (  # pylint: disable=unused-import
    RichMessageButton,
    RichTextInput,  # noqa: F401
    RichTextValue,
    _decode_text,
    _parse_optional_rich_text,
    _parse_rich_text,
)
from telegram._telegramobject import TelegramObject
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._utils.markup import check_keyboard_type

T = TypeVar("T")


def _parse_sequence_of_sequences(value: Sequence[Sequence[T]]) -> tuple[tuple[T, ...], ...]:
    """Converts a sequence of sequences, such as the rows of a table, to a tuple of tuples."""
    if not check_keyboard_type(value):
        raise ValueError("The parameter `cells` should be a sequence of sequences of table cells")
    return tuple(tuple(row) for row in value)


@tg_dataclass()
class RichBlock(TelegramObject):
    """
    This object represents a block in a rich formatted message. Currently, it can be any of the
    following types:

    * :class:`telegram.RichBlockParagraph`
    * :class:`telegram.RichBlockSectionHeading`
    * :class:`telegram.RichBlockPreformatted`
    * :class:`telegram.RichBlockFooter`
    * :class:`telegram.RichBlockDivider`
    * :class:`telegram.RichBlockMathematicalExpression`
    * :class:`telegram.RichBlockAnchor`
    * :class:`telegram.RichBlockList`
    * :class:`telegram.RichBlockBlockQuotation`
    * :class:`telegram.RichBlockExpandableBlockQuotation`
    * :class:`telegram.RichBlockPullQuotation`
    * :class:`telegram.RichBlockCollage`
    * :class:`telegram.RichBlockSlideshow`
    * :class:`telegram.RichBlockTable`
    * :class:`telegram.RichBlockDetails`
    * :class:`telegram.RichBlockMap`
    * :class:`telegram.RichBlockButtons`
    * :class:`telegram.RichBlockAnimation`
    * :class:`telegram.RichBlockAudio`
    * :class:`telegram.RichBlockDocument`
    * :class:`telegram.RichBlockPhoto`
    * :class:`telegram.RichBlockVideo`
    * :class:`telegram.RichBlockVoiceNote`
    * :class:`telegram.RichBlockThinking`

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        type (:obj:`str`): Type of the block, can be one of
            :class:`telegram.constants.RichBlockType`.
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            constants.RichBlockType.PARAGRAPH: "RichBlockParagraph",
            constants.RichBlockType.HEADING: "RichBlockSectionHeading",
            constants.RichBlockType.PRE: "RichBlockPreformatted",
            constants.RichBlockType.FOOTER: "RichBlockFooter",
            constants.RichBlockType.DIVIDER: "RichBlockDivider",
            constants.RichBlockType.MATHEMATICAL_EXPRESSION: "RichBlockMathematicalExpression",
            constants.RichBlockType.ANCHOR: "RichBlockAnchor",
            constants.RichBlockType.LIST: "RichBlockList",
            constants.RichBlockType.BLOCKQUOTE: "RichBlockBlockQuotation",
            constants.RichBlockType.EXPANDABLE_BLOCKQUOTE: "RichBlockExpandableBlockQuotation",
            constants.RichBlockType.PULLQUOTE: "RichBlockPullQuotation",
            constants.RichBlockType.COLLAGE: "RichBlockCollage",
            constants.RichBlockType.SLIDESHOW: "RichBlockSlideshow",
            constants.RichBlockType.TABLE: "RichBlockTable",
            constants.RichBlockType.DETAILS: "RichBlockDetails",
            constants.RichBlockType.MAP: "RichBlockMap",
            constants.RichBlockType.BUTTONS: "RichBlockButtons",
            constants.RichBlockType.ANIMATION: "RichBlockAnimation",
            constants.RichBlockType.AUDIO: "RichBlockAudio",
            constants.RichBlockType.DOCUMENT: "RichBlockDocument",
            constants.RichBlockType.PHOTO: "RichBlockPhoto",
            constants.RichBlockType.VIDEO: "RichBlockVideo",
            constants.RichBlockType.VOICE_NOTE: "RichBlockVoiceNote",
            constants.RichBlockType.THINKING: "RichBlockThinking",
        },
    )

    PARAGRAPH: ClassVar[str] = constants.RichBlockType.PARAGRAPH
    """:const:`telegram.constants.RichBlockType.PARAGRAPH`"""
    HEADING: ClassVar[str] = constants.RichBlockType.HEADING
    """:const:`telegram.constants.RichBlockType.HEADING`"""
    PRE: ClassVar[str] = constants.RichBlockType.PRE
    """:const:`telegram.constants.RichBlockType.PRE`"""
    FOOTER: ClassVar[str] = constants.RichBlockType.FOOTER
    """:const:`telegram.constants.RichBlockType.FOOTER`"""
    DIVIDER: ClassVar[str] = constants.RichBlockType.DIVIDER
    """:const:`telegram.constants.RichBlockType.DIVIDER`"""
    MATHEMATICAL_EXPRESSION: ClassVar[str] = constants.RichBlockType.MATHEMATICAL_EXPRESSION
    """:const:`telegram.constants.RichBlockType.MATHEMATICAL_EXPRESSION`"""
    ANCHOR: ClassVar[str] = constants.RichBlockType.ANCHOR
    """:const:`telegram.constants.RichBlockType.ANCHOR`"""
    LIST: ClassVar[str] = constants.RichBlockType.LIST
    """:const:`telegram.constants.RichBlockType.LIST`"""
    BLOCKQUOTE: ClassVar[str] = constants.RichBlockType.BLOCKQUOTE
    """:const:`telegram.constants.RichBlockType.BLOCKQUOTE`"""
    EXPANDABLE_BLOCKQUOTE: ClassVar[str] = constants.RichBlockType.EXPANDABLE_BLOCKQUOTE
    """:const:`telegram.constants.RichBlockType.EXPANDABLE_BLOCKQUOTE`"""
    PULLQUOTE: ClassVar[str] = constants.RichBlockType.PULLQUOTE
    """:const:`telegram.constants.RichBlockType.PULLQUOTE`"""
    COLLAGE: ClassVar[str] = constants.RichBlockType.COLLAGE
    """:const:`telegram.constants.RichBlockType.COLLAGE`"""
    SLIDESHOW: ClassVar[str] = constants.RichBlockType.SLIDESHOW
    """:const:`telegram.constants.RichBlockType.SLIDESHOW`"""
    TABLE: ClassVar[str] = constants.RichBlockType.TABLE
    """:const:`telegram.constants.RichBlockType.TABLE`"""
    DETAILS: ClassVar[str] = constants.RichBlockType.DETAILS
    """:const:`telegram.constants.RichBlockType.DETAILS`"""
    MAP: ClassVar[str] = constants.RichBlockType.MAP
    """:const:`telegram.constants.RichBlockType.MAP`"""
    BUTTONS: ClassVar[str] = constants.RichBlockType.BUTTONS
    """:const:`telegram.constants.RichBlockType.BUTTONS`"""
    ANIMATION: ClassVar[str] = constants.RichBlockType.ANIMATION
    """:const:`telegram.constants.RichBlockType.ANIMATION`"""
    AUDIO: ClassVar[str] = constants.RichBlockType.AUDIO
    """:const:`telegram.constants.RichBlockType.AUDIO`"""
    DOCUMENT: ClassVar[str] = constants.RichBlockType.DOCUMENT
    """:const:`telegram.constants.RichBlockType.DOCUMENT`"""
    PHOTO: ClassVar[str] = constants.RichBlockType.PHOTO
    """:const:`telegram.constants.RichBlockType.PHOTO`"""
    VIDEO: ClassVar[str] = constants.RichBlockType.VIDEO
    """:const:`telegram.constants.RichBlockType.VIDEO`"""
    VOICE_NOTE: ClassVar[str] = constants.RichBlockType.VOICE_NOTE
    """:const:`telegram.constants.RichBlockType.VOICE_NOTE`"""
    THINKING: ClassVar[str] = constants.RichBlockType.THINKING
    """:const:`telegram.constants.RichBlockType.THINKING`"""

    type: str = tg_field(compare=True, enum=constants.RichBlockType)


@tg_dataclass()
class RichBlockCaption(TelegramObject):
    """Caption of a rich formatted block.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`text` and :attr:`credit` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Block caption.
        credit (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Block credit which
            corresponds to the HTML tag <cite>.
    """

    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class RichBlockTableCell(TelegramObject):
    """Cell in a table.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`align`, :attr:`valign`, :attr:`text`, :attr:`is_header`,
    :attr:`colspan` and :attr:`rowspan` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        align (:obj:`str`): Horizontal cell content alignment. Currently, must be one of
            :class:`telegram.constants.RichBlockHorizontalAlignment`.
        valign (:obj:`str`): Vertical cell content alignment. Currently, must be one of
            :class:`telegram.constants.RichBlockVerticalAlignment`.
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Text in the cell. If
            omitted, then the cell is invisible.
        is_header (:obj:`bool`, optional): :obj:`True`, if the cell is a header cell.
        colspan (:obj:`int`, optional): The number of columns the cell spans if it is bigger than
            1.
        rowspan (:obj:`int`, optional): The number of rows the cell spans if it is bigger than 1.
    """

    # Required
    align: str = tg_field(compare=True, enum=constants.RichBlockHorizontalAlignment)
    valign: str = tg_field(compare=True, enum=constants.RichBlockVerticalAlignment)
    # Optional
    text: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )
    is_header: bool | None = tg_field(compare=True, default=None)
    colspan: int | None = tg_field(compare=True, default=None)
    rowspan: int | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockListItem(TelegramObject):
    """An item of a list.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`label`, :attr:`blocks`, :attr:`has_checkbox`,
    :attr:`is_checked`, :attr:`value` and :attr:`type` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        label (:obj:`str`): Label of the item.
        blocks (Sequence[:class:`telegram.RichBlock`]): The content of the item.
            |sequenceclassargs|
        has_checkbox (:obj:`bool`, optional): :obj:`True`, if the item has a checkbox.
        is_checked (:obj:`bool`, optional): :obj:`True`, if the item has a checked checkbox.
        value (:obj:`int`, optional): For ordered lists, the numeric value of the item label.
        type (:obj:`str`, optional): For ordered lists, the type of the item label. Currently, must
            be one of :class:`telegram.constants.RichBlockListItemType`.
    """

    # Required
    label: str = tg_field(compare=True)
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    has_checkbox: bool | None = tg_field(compare=True, default=None)
    is_checked: bool | None = tg_field(compare=True, default=None)
    value: int | None = tg_field(compare=True, default=None)
    type: str | None = tg_field(compare=True, default=None, enum=constants.RichBlockListItemType)


@tg_dataclass()
class RichBlockParagraph(RichBlock):
    """A text paragraph, corresponding to the HTML tag ``<p>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.PARAGRAPH`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.PARAGRAPH)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichBlockSectionHeading(RichBlock):
    """A section heading, corresponding to the HTML tags ``<h1>``, ``<h2>``, ``<h3>``, ``<h4>``,
    ``<h5>``, or ``<h6>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`size` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.
        size (:obj:`int`): Relative size of the text font;
            :tg-const:`telegram.constants.RichBlockLimit.MIN_HEADING_SIZE`-
            :tg-const:`telegram.constants.RichBlockLimit.MAX_HEADING_SIZE`,
            :tg-const:`telegram.constants.RichBlockLimit.MIN_HEADING_SIZE` is the largest,
            :tg-const:`telegram.constants.RichBlockLimit.MAX_HEADING_SIZE` is the smallest.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.HEADING`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.HEADING)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    size: int = tg_field(compare=True)


@tg_dataclass()
class RichBlockPreformatted(RichBlock):
    """A preformatted text block, corresponding to the nested HTML tags ``<pre>`` and ``<code>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`language` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.
        language (:obj:`str`, optional): The programming language of the text.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.PRE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.PRE)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    # Optional
    language: str | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockFooter(RichBlock):
    """A footer, corresponding to the HTML tag ``<footer>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.FOOTER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.FOOTER)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichBlockDivider(RichBlock):
    """A divider, corresponding to the HTML tag ``<hr/>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.DIVIDER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.DIVIDER)


@tg_dataclass()
class RichBlockMathematicalExpression(RichBlock):
    """A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag
    ``<tg-math-block>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`expression` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        expression (:obj:`str`): The mathematical expression in LaTeX format.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.MATHEMATICAL_EXPRESSION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.MATHEMATICAL_EXPRESSION)
    # Required
    expression: str = tg_field(compare=True)


@tg_dataclass()
class RichBlockAnchor(RichBlock):
    """A block with an anchor, corresponding to the HTML tag ``<a>`` with the attribute ``name``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`name` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        name (:obj:`str`): The name of the anchor.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.ANCHOR`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.ANCHOR)
    # Required
    name: str = tg_field(compare=True)


@tg_dataclass()
class RichBlockList(RichBlock):
    """A list of blocks, corresponding to the HTML tag ``<ul>`` or ``<ol>`` with multiple nested
    tags ``<li>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`items` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        items (Sequence[:class:`telegram.RichBlockListItem`]): Items of the list.
            |sequenceclassargs|

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.LIST`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.LIST)
    # Required
    items: tuple[RichBlockListItem, ...] = tg_field(compare=True, converter=parse_sequence_arg)


@tg_dataclass()
class RichBlockBlockQuotation(RichBlock):
    """A block quotation, corresponding to the HTML tag ``<blockquote>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`credit` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.RichBlock`]): Content of the block. |sequenceclassargs|
        credit (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Credit of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.BLOCKQUOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.BLOCKQUOTE)
    # Required
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class RichBlockExpandableBlockQuotation(RichBlock):
    """A block quotation, corresponding to the HTML tag ``<blockquote>`` with the custom attribute
    ``"expandable"``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`credit` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.RichBlock`]): Content of the block. |sequenceclassargs|
        credit (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Credit of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.EXPANDABLE_BLOCKQUOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.EXPANDABLE_BLOCKQUOTE)
    # Required
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class RichBlockPullQuotation(RichBlock):
    """A quotation with centered text, loosely corresponding to the HTML tag ``<aside>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`credit` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.
        credit (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Credit of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.PULLQUOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.PULLQUOTE)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class RichBlockCollage(RichBlock):
    """A collage, corresponding to the custom HTML tag ``<tg-collage>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.RichBlock`]): Elements of the collage.
            |sequenceclassargs|
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.COLLAGE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.COLLAGE)
    # Required
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockSlideshow(RichBlock):
    """A slideshow, corresponding to the custom HTML tag ``<tg-slideshow>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.RichBlock`]): Elements of the slideshow.
            |sequenceclassargs|
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.SLIDESHOW`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.SLIDESHOW)
    # Required
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockTable(RichBlock):
    """A table, corresponding to the HTML tag ``<table>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`cells`, :attr:`is_bordered`,
    :attr:`is_striped`, :attr:`is_compact` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        cells (Sequence[Sequence[:class:`telegram.RichBlockTableCell`]]): Cells of the table.
            |sequenceargs| The input is converted to a tuple of tuples.
        is_bordered (:obj:`bool`, optional): :obj:`True`, if the table has borders.
        is_striped (:obj:`bool`, optional): :obj:`True`, if the table is striped.
        is_compact (:obj:`bool`, optional): :obj:`True`, if table cells have smaller indents.
        caption (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Caption of the table.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.TABLE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.TABLE)
    # Required
    cells: tuple[tuple[RichBlockTableCell, ...], ...] = tg_field(
        compare=True, converter=_parse_sequence_of_sequences
    )
    # Optional
    is_bordered: bool | None = tg_field(compare=True, default=None)
    is_striped: bool | None = tg_field(compare=True, default=None)
    is_compact: bool | None = tg_field(compare=True, default=None)
    caption: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class RichBlockDetails(RichBlock):
    """An expandable block for details disclosure, corresponding to the HTML tag ``<details>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`summary`, :attr:`blocks` and :attr:`is_open`
    are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        summary (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Always shown summary of the block.
        blocks (Sequence[:class:`telegram.RichBlock`]): Content of the block. |sequenceclassargs|
        is_open (:obj:`bool`, optional): :obj:`True`, if the content of the block is visible by
            default.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.DETAILS`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.DETAILS)
    # Required
    summary: RichTextValue = tg_field(
        compare=True, converter=_parse_rich_text, decoder=_decode_text
    )
    blocks: tuple[RichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    is_open: bool | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockMap(RichBlock):
    """A block with a map, corresponding to the custom HTML tag ``<tg-map>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`location`, :attr:`zoom`, :attr:`width`,
    :attr:`height` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        location (:class:`telegram.Location`): Location of the center of the map.
        zoom (:obj:`int`): Map zoom level.
        width (:obj:`int`): Expected width of the map.
        height (:obj:`int`): Expected height of the map.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.MAP`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.MAP)
    # Required
    location: Location = tg_field(compare=True)
    zoom: int = tg_field(compare=True)
    width: int = tg_field(compare=True)
    height: int = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockButtons(RichBlock):
    """A block containing a list of buttons that are shown in one row, corresponding to the
    custom HTML tag ``<tg-button-row>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`buttons` and :attr:`align` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        buttons (Sequence[:class:`telegram.RichMessageButton`]): The buttons.
            |sequenceclassargs|
        align (:obj:`str`, optional): Horizontal alignment of the buttons. Currently, must be one
            of :class:`telegram.constants.RichBlockHorizontalAlignment`.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.BUTTONS`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.BUTTONS)
    # Required
    buttons: tuple[RichMessageButton, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    align: str | None = tg_field(
        compare=True, default=None, enum=constants.RichBlockHorizontalAlignment
    )


@tg_dataclass()
class RichBlockAnimation(RichBlock):
    """A block with an animation, corresponding to the HTML tag ``<video>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`animation`, :attr:`has_spoiler` and
    :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        animation (:class:`telegram.Animation`): The animation.
        has_spoiler (:obj:`bool`, optional): :obj:`True`, if the media preview is covered by a
            spoiler animation.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.ANIMATION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.ANIMATION)
    # Required
    animation: Animation = tg_field(compare=True)
    # Optional
    has_spoiler: bool | None = tg_field(compare=True, default=None)
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockAudio(RichBlock):
    """A block with a music file, corresponding to the HTML tag ``<audio>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`audio` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        audio (:class:`telegram.Audio`): The audio.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.AUDIO`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.AUDIO)
    # Required
    audio: Audio = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockDocument(RichBlock):
    """A block with a general file, corresponding to the custom HTML tag ``<tg-document>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`document` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        document (:class:`telegram.Document`): The document.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.DOCUMENT`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.DOCUMENT)
    # Required
    document: Document = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockPhoto(RichBlock):
    """A block with a photo, corresponding to the HTML tag ``<img>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`photo`, :attr:`has_spoiler` and :attr:`caption`
    are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        photo (Sequence[:class:`telegram.PhotoSize`]): Available sizes of the photo.
            |sequenceclassargs|
        has_spoiler (:obj:`bool`, optional): :obj:`True`, if the media preview is covered by a
            spoiler animation.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.PHOTO`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.PHOTO)
    # Required
    photo: tuple[PhotoSize, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    has_spoiler: bool | None = tg_field(compare=True, default=None)
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockVideo(RichBlock):
    """A block with a video, corresponding to the HTML tag ``<video>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`video`, :attr:`has_spoiler` and :attr:`caption`
    are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        video (:class:`telegram.Video`): The video.
        has_spoiler (:obj:`bool`, optional): :obj:`True`, if the media preview is covered by a
            spoiler animation.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.VIDEO`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.VIDEO)
    # Required
    video: Video = tg_field(compare=True)
    # Optional
    has_spoiler: bool | None = tg_field(compare=True, default=None)
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockVoiceNote(RichBlock):
    """A block with a voice note, corresponding to the HTML tag ``<audio>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`voice_note` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        voice_note (:class:`telegram.Voice`): The voice note.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.VOICE_NOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.VOICE_NOTE)
    # Required
    voice_note: Voice = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichBlockThinking(RichBlock):
    """A block with a "Thinking..." placeholder, corresponding to the custom HTML tag
    ``<tg-thinking>``. The block may be used only in
    :meth:`~telegram.Bot.send_rich_message_draft`; therefore, it can't be received in messages.
    See https://t.me/addemoji/AIActions for examples of custom emoji that are recommended for
    usage in the block.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block. See
            https://t.me/addemoji/AIActions for examples of custom emoji that are recommended for
            usage in the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.RichBlock.THINKING`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichBlock.THINKING)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
