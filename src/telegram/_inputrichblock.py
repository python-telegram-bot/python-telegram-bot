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
"""This module contains the classes that represent Telegram rich formatted message blocks to be
sent."""

from typing import ClassVar

from telegram import constants
from telegram._files.inputmedia import (
    InputMediaAnimation,
    InputMediaAudio,
    InputMediaDocument,
    InputMediaPhoto,
    InputMediaVideo,
    InputMediaVoiceNote,
)
from telegram._files.location import Location
from telegram._richblock import RichBlockCaption, RichBlockTableCell, _parse_sequence_of_sequences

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


@tg_dataclass()
class InputRichBlock(TelegramObject):
    """
    This object represents a block in a rich formatted message to be sent. Currently, it can be any
    of the following types:

    * :class:`telegram.InputRichBlockParagraph`
    * :class:`telegram.InputRichBlockSectionHeading`
    * :class:`telegram.InputRichBlockPreformatted`
    * :class:`telegram.InputRichBlockFooter`
    * :class:`telegram.InputRichBlockDivider`
    * :class:`telegram.InputRichBlockMathematicalExpression`
    * :class:`telegram.InputRichBlockAnchor`
    * :class:`telegram.InputRichBlockList`
    * :class:`telegram.InputRichBlockBlockQuotation`
    * :class:`telegram.InputRichBlockExpandableBlockQuotation`
    * :class:`telegram.InputRichBlockPullQuotation`
    * :class:`telegram.InputRichBlockCollage`
    * :class:`telegram.InputRichBlockSlideshow`
    * :class:`telegram.InputRichBlockTable`
    * :class:`telegram.InputRichBlockDetails`
    * :class:`telegram.InputRichBlockMap`
    * :class:`telegram.InputRichBlockButtons`
    * :class:`telegram.InputRichBlockAnimation`
    * :class:`telegram.InputRichBlockAudio`
    * :class:`telegram.InputRichBlockDocument`
    * :class:`telegram.InputRichBlockPhoto`
    * :class:`telegram.InputRichBlockVideo`
    * :class:`telegram.InputRichBlockVoiceNote`
    * :class:`telegram.InputRichBlockThinking`

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        type (:obj:`str`): Type of the block, can be one of
            :class:`telegram.constants.RichBlockType`.
    """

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
class InputRichBlockListItem(TelegramObject):
    """An item of a list to be sent.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`blocks`, :attr:`has_checkbox`, :attr:`is_checked`,
    :attr:`value` and :attr:`type` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.InputRichBlock`]): The content of the item.
            |sequenceclassargs|
        has_checkbox (:obj:`bool`, optional): Pass :obj:`True` if the item has a checkbox.
        is_checked (:obj:`bool`, optional): Pass :obj:`True` if the item has a checked checkbox.
        value (:obj:`int`, optional): For ordered lists, the numeric value of the item label.
        type (:obj:`str`, optional): For ordered lists, the type of the item label. Currently, must
            be one of :class:`telegram.constants.RichBlockListItemType`.
    """

    # Required
    blocks: tuple[InputRichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    has_checkbox: bool | None = tg_field(compare=True, default=None)
    is_checked: bool | None = tg_field(compare=True, default=None)
    value: int | None = tg_field(compare=True, default=None)
    type: str | None = tg_field(compare=True, default=None, enum=constants.RichBlockListItemType)


@tg_dataclass()
class InputRichBlockParagraph(InputRichBlock):
    """A text paragraph, corresponding to the HTML tag ``<p>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.PARAGRAPH`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.PARAGRAPH)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class InputRichBlockSectionHeading(InputRichBlock):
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
            :tg-const:`~telegram.InputRichBlock.HEADING`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.HEADING)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    size: int = tg_field(compare=True)


@tg_dataclass()
class InputRichBlockPreformatted(InputRichBlock):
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
            :tg-const:`~telegram.InputRichBlock.PRE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.PRE)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    # Optional
    language: str | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockFooter(InputRichBlock):
    """A footer, corresponding to the HTML tag ``<footer>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.FOOTER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.FOOTER)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class InputRichBlockDivider(InputRichBlock):
    """A divider, corresponding to the HTML tag ``<hr/>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.DIVIDER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.DIVIDER)


@tg_dataclass()
class InputRichBlockMathematicalExpression(InputRichBlock):
    """A block with a mathematical expression in LaTeX format, corresponding to the custom HTML tag
    ``<tg-math-block>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`expression` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        expression (:obj:`str`): The mathematical expression in LaTeX format.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.MATHEMATICAL_EXPRESSION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.MATHEMATICAL_EXPRESSION)
    # Required
    expression: str = tg_field(compare=True)


@tg_dataclass()
class InputRichBlockAnchor(InputRichBlock):
    """A block with an anchor, corresponding to the HTML tag ``<a>`` with the attribute ``name``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`name` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        name (:obj:`str`): The name of the anchor.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.ANCHOR`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.ANCHOR)
    # Required
    name: str = tg_field(compare=True)


@tg_dataclass()
class InputRichBlockList(InputRichBlock):
    """A list of blocks, corresponding to the HTML tag ``<ul>`` or ``<ol>`` with multiple nested
    tags ``<li>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`items` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        items (Sequence[:class:`telegram.InputRichBlockListItem`]): Items of the list.
            |sequenceclassargs|

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.LIST`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.LIST)
    # Required
    items: tuple[InputRichBlockListItem, ...] = tg_field(
        compare=True, converter=parse_sequence_arg
    )


@tg_dataclass()
class InputRichBlockBlockQuotation(InputRichBlock):
    """A block quotation, corresponding to the HTML tag ``<blockquote>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`credit` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.InputRichBlock`]): Content of the block.
            |sequenceclassargs|
        credit (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Credit of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.BLOCKQUOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.BLOCKQUOTE)
    # Required
    blocks: tuple[InputRichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class InputRichBlockExpandableBlockQuotation(InputRichBlock):
    """A block quotation, corresponding to the HTML tag ``<blockquote>`` with the custom attribute
    ``"expandable"``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`credit` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.InputRichBlock`]): Content of the block.
            |sequenceclassargs|
        credit (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Credit of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.EXPANDABLE_BLOCKQUOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.EXPANDABLE_BLOCKQUOTE)
    # Required
    blocks: tuple[InputRichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class InputRichBlockPullQuotation(InputRichBlock):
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
            :tg-const:`~telegram.InputRichBlock.PULLQUOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.PULLQUOTE)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    # Optional
    credit: RichTextValue | None = tg_field(
        compare=True, default=None, converter=_parse_optional_rich_text, decoder=_decode_text
    )


@tg_dataclass()
class InputRichBlockCollage(InputRichBlock):
    """A collage, corresponding to the custom HTML tag ``<tg-collage>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.InputRichBlock`]): Elements of the collage.
            |sequenceclassargs|
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.COLLAGE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.COLLAGE)
    # Required
    blocks: tuple[InputRichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockSlideshow(InputRichBlock):
    """A slideshow, corresponding to the custom HTML tag ``<tg-slideshow>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`blocks` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        blocks (Sequence[:class:`telegram.InputRichBlock`]): Elements of the slideshow.
            |sequenceclassargs|
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.SLIDESHOW`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.SLIDESHOW)
    # Required
    blocks: tuple[InputRichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockTable(InputRichBlock):
    """A table, corresponding to the HTML tag ``<table>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`cells`, :attr:`is_bordered`,
    :attr:`is_striped`, :attr:`is_compact` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        cells (Sequence[Sequence[:class:`telegram.RichBlockTableCell`]]): Cells of the table.
            |sequenceargs| The input is converted to a tuple of tuples.
        is_bordered (:obj:`bool`, optional): Pass :obj:`True` if the table has borders.
        is_striped (:obj:`bool`, optional): Pass :obj:`True` if the table is striped.
        is_compact (:obj:`bool`, optional): Pass :obj:`True` if table cells must have smaller
            indents.
        caption (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`], optional): Caption of the table.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.TABLE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.TABLE)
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
class InputRichBlockDetails(InputRichBlock):
    """An expandable block for details disclosure, corresponding to the HTML tag ``<details>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`summary`, :attr:`blocks` and :attr:`is_open`
    are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        summary (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Always shown summary of the block.
        blocks (Sequence[:class:`telegram.InputRichBlock`]): Content of the block.
            |sequenceclassargs|
        is_open (:obj:`bool`, optional): Pass :obj:`True` if the content of the block is visible by
            default.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.DETAILS`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.DETAILS)
    # Required
    summary: RichTextValue = tg_field(
        compare=True, converter=_parse_rich_text, decoder=_decode_text
    )
    blocks: tuple[InputRichBlock, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    is_open: bool | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockMap(InputRichBlock):
    """A block with a map, corresponding to the custom HTML tag ``<tg-map>``. The map's width and
    height must not exceed :tg-const:`telegram.constants.RichBlockLimit.MAX_MAP_SIZE` in total.
    The width and height ratio must be at most
    :tg-const:`telegram.constants.RichBlockLimit.MAX_MAP_ASPECT_RATIO`.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`location`, :attr:`zoom`, :attr:`width`,
    :attr:`height` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        location (:class:`telegram.Location`): Location of the center of the map.
        zoom (:obj:`int`, optional): Map zoom level;
            :tg-const:`telegram.constants.RichBlockLimit.MIN_MAP_ZOOM`-
            :tg-const:`telegram.constants.RichBlockLimit.MAX_MAP_ZOOM`.
        width (:obj:`int`, optional): Map width;
            0-:tg-const:`telegram.constants.RichBlockLimit.MAX_MAP_SIZE`.
        height (:obj:`int`, optional): Map height;
            0-:tg-const:`telegram.constants.RichBlockLimit.MAX_MAP_SIZE`.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.MAP`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.MAP)
    # Required
    location: Location = tg_field(compare=True)
    # Optional
    zoom: int | None = tg_field(compare=True, default=None)
    width: int | None = tg_field(compare=True, default=None)
    height: int | None = tg_field(compare=True, default=None)
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockButtons(InputRichBlock):
    """A block containing a list of buttons that are shown in one row, corresponding to the
    custom HTML tag ``<tg-button-row>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`buttons` and :attr:`align` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        buttons (Sequence[:class:`telegram.RichMessageButton`]): List of
            :tg-const:`telegram.constants.RichBlockLimit.MIN_BUTTONS`-
            :tg-const:`telegram.constants.RichBlockLimit.MAX_BUTTONS` buttons to send.
            |sequenceclassargs|
        align (:obj:`str`, optional): Horizontal alignment of the buttons. Currently, must be one
            of :class:`telegram.constants.RichBlockHorizontalAlignment`.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.BUTTONS`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.BUTTONS)
    # Required
    buttons: tuple[RichMessageButton, ...] = tg_field(compare=True, converter=parse_sequence_arg)
    # Optional
    align: str | None = tg_field(
        compare=True, default=None, enum=constants.RichBlockHorizontalAlignment
    )


@tg_dataclass()
class InputRichBlockAnimation(InputRichBlock):
    """A block with an animation, corresponding to the HTML tag ``<video>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`animation` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        animation (:class:`telegram.InputMediaAnimation`): The animation. Caption is ignored.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.ANIMATION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.ANIMATION)
    # Required
    animation: InputMediaAnimation = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockAudio(InputRichBlock):
    """A block with a music file, corresponding to the HTML tag ``<audio>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`audio` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        audio (:class:`telegram.InputMediaAudio`): The audio. Caption is ignored.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.AUDIO`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.AUDIO)
    # Required
    audio: InputMediaAudio = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockDocument(InputRichBlock):
    """A block with a general file, corresponding to the custom HTML tag ``<tg-document>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`document` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        document (:class:`telegram.InputMediaDocument`): The document. Caption is ignored.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.DOCUMENT`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.DOCUMENT)
    # Required
    document: InputMediaDocument = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockPhoto(InputRichBlock):
    """A block with a photo, corresponding to the HTML tag ``<img>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`photo` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        photo (:class:`telegram.InputMediaPhoto`): The photo. Caption is ignored.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.PHOTO`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.PHOTO)
    # Required
    photo: InputMediaPhoto = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockVideo(InputRichBlock):
    """A block with a video, corresponding to the HTML tag ``<video>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`video` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        video (:class:`telegram.InputMediaVideo`): The video. Caption is ignored.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.VIDEO`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.VIDEO)
    # Required
    video: InputMediaVideo = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockVoiceNote(InputRichBlock):
    """A block with a voice note, corresponding to the HTML tag ``<audio>``.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`voice_note` and :attr:`caption` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        voice_note (:class:`telegram.InputMediaVoiceNote`): The voice note. Caption is ignored.
        caption (:class:`telegram.RichBlockCaption`, optional): Caption of the block.

    Attributes:
        type (:obj:`str`): Type of the block. Always
            :tg-const:`~telegram.InputRichBlock.VOICE_NOTE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.VOICE_NOTE)
    # Required
    voice_note: InputMediaVoiceNote = tg_field(compare=True)
    # Optional
    caption: RichBlockCaption | None = tg_field(compare=True, default=None)


@tg_dataclass()
class InputRichBlockThinking(InputRichBlock):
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
            :tg-const:`~telegram.InputRichBlock.THINKING`.
    """

    # Attribute only (init=False)
    type: str = tg_field(compare=True, init=False, default=InputRichBlock.THINKING)
    # Required
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
