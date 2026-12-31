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
"""This module contains the classes that represent Telegram rich texts."""

import datetime as dtm
from collections.abc import Sequence
from typing import TYPE_CHECKING, ClassVar, TypeAlias

from telegram import constants
from telegram._copytextbutton import CopyTextButton
from telegram._disabledbutton import DisabledButton
from telegram._loginurl import LoginUrl
from telegram._switchinlinequerychosenchat import SwitchInlineQueryChosenChat
from telegram._telegramobject import TelegramObject
from telegram._user import User
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._webappinfo import WebAppInfo

if TYPE_CHECKING:
    from telegram import Bot


@tg_dataclass()
class RichText(TelegramObject):
    """
    This object represents a rich formatted text. Currently, it can be either a :obj:`str` for
    plain text, a sequence of rich texts, or any of the following types:

    * :class:`telegram.RichTextBold`
    * :class:`telegram.RichTextItalic`
    * :class:`telegram.RichTextUnderline`
    * :class:`telegram.RichTextStrikethrough`
    * :class:`telegram.RichTextSpoiler`
    * :class:`telegram.RichTextDateTime`
    * :class:`telegram.RichTextTextMention`
    * :class:`telegram.RichTextSubscript`
    * :class:`telegram.RichTextSuperscript`
    * :class:`telegram.RichTextMarked`
    * :class:`telegram.RichTextCode`
    * :class:`telegram.RichTextCustomEmoji`
    * :class:`telegram.RichTextMathematicalExpression`
    * :class:`telegram.RichTextUrl`
    * :class:`telegram.RichTextEmailAddress`
    * :class:`telegram.RichTextPhoneNumber`
    * :class:`telegram.RichTextBankCardNumber`
    * :class:`telegram.RichTextTonAddress`
    * :class:`telegram.RichTextMention`
    * :class:`telegram.RichTextHashtag`
    * :class:`telegram.RichTextCashtag`
    * :class:`telegram.RichTextBotCommand`
    * :class:`telegram.RichTextAnchor`
    * :class:`telegram.RichTextAnchorLink`
    * :class:`telegram.RichTextReference`
    * :class:`telegram.RichTextReferenceLink`
    * :class:`telegram.RichTextButton`

    In attributes of type rich text, PTB stores plain text as :obj:`str`, a sequence as
    :obj:`tuple` and all other rich texts as instances of the subclasses of this class.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        type (:obj:`str`): Type of the rich text, can be one of
            :class:`telegram.constants.RichTextType`.
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            constants.RichTextType.BOLD: "RichTextBold",
            constants.RichTextType.ITALIC: "RichTextItalic",
            constants.RichTextType.UNDERLINE: "RichTextUnderline",
            constants.RichTextType.STRIKETHROUGH: "RichTextStrikethrough",
            constants.RichTextType.SPOILER: "RichTextSpoiler",
            constants.RichTextType.DATE_TIME: "RichTextDateTime",
            constants.RichTextType.TEXT_MENTION: "RichTextTextMention",
            constants.RichTextType.SUBSCRIPT: "RichTextSubscript",
            constants.RichTextType.SUPERSCRIPT: "RichTextSuperscript",
            constants.RichTextType.MARKED: "RichTextMarked",
            constants.RichTextType.CODE: "RichTextCode",
            constants.RichTextType.CUSTOM_EMOJI: "RichTextCustomEmoji",
            constants.RichTextType.MATHEMATICAL_EXPRESSION: "RichTextMathematicalExpression",
            constants.RichTextType.URL: "RichTextUrl",
            constants.RichTextType.EMAIL_ADDRESS: "RichTextEmailAddress",
            constants.RichTextType.PHONE_NUMBER: "RichTextPhoneNumber",
            constants.RichTextType.BANK_CARD_NUMBER: "RichTextBankCardNumber",
            constants.RichTextType.TON_ADDRESS: "RichTextTonAddress",
            constants.RichTextType.MENTION: "RichTextMention",
            constants.RichTextType.HASHTAG: "RichTextHashtag",
            constants.RichTextType.CASHTAG: "RichTextCashtag",
            constants.RichTextType.BOT_COMMAND: "RichTextBotCommand",
            constants.RichTextType.ANCHOR: "RichTextAnchor",
            constants.RichTextType.ANCHOR_LINK: "RichTextAnchorLink",
            constants.RichTextType.REFERENCE: "RichTextReference",
            constants.RichTextType.REFERENCE_LINK: "RichTextReferenceLink",
            constants.RichTextType.BUTTON: "RichTextButton",
        },
    )

    BOLD: ClassVar[str] = constants.RichTextType.BOLD
    """:const:`telegram.constants.RichTextType.BOLD`"""
    ITALIC: ClassVar[str] = constants.RichTextType.ITALIC
    """:const:`telegram.constants.RichTextType.ITALIC`"""
    UNDERLINE: ClassVar[str] = constants.RichTextType.UNDERLINE
    """:const:`telegram.constants.RichTextType.UNDERLINE`"""
    STRIKETHROUGH: ClassVar[str] = constants.RichTextType.STRIKETHROUGH
    """:const:`telegram.constants.RichTextType.STRIKETHROUGH`"""
    SPOILER: ClassVar[str] = constants.RichTextType.SPOILER
    """:const:`telegram.constants.RichTextType.SPOILER`"""
    DATE_TIME: ClassVar[str] = constants.RichTextType.DATE_TIME
    """:const:`telegram.constants.RichTextType.DATE_TIME`"""
    TEXT_MENTION: ClassVar[str] = constants.RichTextType.TEXT_MENTION
    """:const:`telegram.constants.RichTextType.TEXT_MENTION`"""
    SUBSCRIPT: ClassVar[str] = constants.RichTextType.SUBSCRIPT
    """:const:`telegram.constants.RichTextType.SUBSCRIPT`"""
    SUPERSCRIPT: ClassVar[str] = constants.RichTextType.SUPERSCRIPT
    """:const:`telegram.constants.RichTextType.SUPERSCRIPT`"""
    MARKED: ClassVar[str] = constants.RichTextType.MARKED
    """:const:`telegram.constants.RichTextType.MARKED`"""
    CODE: ClassVar[str] = constants.RichTextType.CODE
    """:const:`telegram.constants.RichTextType.CODE`"""
    CUSTOM_EMOJI: ClassVar[str] = constants.RichTextType.CUSTOM_EMOJI
    """:const:`telegram.constants.RichTextType.CUSTOM_EMOJI`"""
    MATHEMATICAL_EXPRESSION: ClassVar[str] = constants.RichTextType.MATHEMATICAL_EXPRESSION
    """:const:`telegram.constants.RichTextType.MATHEMATICAL_EXPRESSION`"""
    URL: ClassVar[str] = constants.RichTextType.URL
    """:const:`telegram.constants.RichTextType.URL`"""
    EMAIL_ADDRESS: ClassVar[str] = constants.RichTextType.EMAIL_ADDRESS
    """:const:`telegram.constants.RichTextType.EMAIL_ADDRESS`"""
    PHONE_NUMBER: ClassVar[str] = constants.RichTextType.PHONE_NUMBER
    """:const:`telegram.constants.RichTextType.PHONE_NUMBER`"""
    BANK_CARD_NUMBER: ClassVar[str] = constants.RichTextType.BANK_CARD_NUMBER
    """:const:`telegram.constants.RichTextType.BANK_CARD_NUMBER`"""
    TON_ADDRESS: ClassVar[str] = constants.RichTextType.TON_ADDRESS
    """:const:`telegram.constants.RichTextType.TON_ADDRESS`"""
    MENTION: ClassVar[str] = constants.RichTextType.MENTION
    """:const:`telegram.constants.RichTextType.MENTION`"""
    HASHTAG: ClassVar[str] = constants.RichTextType.HASHTAG
    """:const:`telegram.constants.RichTextType.HASHTAG`"""
    CASHTAG: ClassVar[str] = constants.RichTextType.CASHTAG
    """:const:`telegram.constants.RichTextType.CASHTAG`"""
    BOT_COMMAND: ClassVar[str] = constants.RichTextType.BOT_COMMAND
    """:const:`telegram.constants.RichTextType.BOT_COMMAND`"""
    ANCHOR: ClassVar[str] = constants.RichTextType.ANCHOR
    """:const:`telegram.constants.RichTextType.ANCHOR`"""
    ANCHOR_LINK: ClassVar[str] = constants.RichTextType.ANCHOR_LINK
    """:const:`telegram.constants.RichTextType.ANCHOR_LINK`"""
    REFERENCE: ClassVar[str] = constants.RichTextType.REFERENCE
    """:const:`telegram.constants.RichTextType.REFERENCE`"""
    REFERENCE_LINK: ClassVar[str] = constants.RichTextType.REFERENCE_LINK
    """:const:`telegram.constants.RichTextType.REFERENCE_LINK`"""
    BUTTON: ClassVar[str] = constants.RichTextType.BUTTON
    """:const:`telegram.constants.RichTextType.BUTTON`"""

    type: str = tg_field(compare=True, enum=constants.RichTextType)


RichTextInput: TypeAlias = str | RichText | Sequence["RichTextInput"]
"""Type of a rich text value accepted by PTB constructors."""

RichTextValue: TypeAlias = str | RichText | tuple["RichTextValue", ...]
"""Type of a rich text value as stored by PTB."""


def _decode_text(value: object, bot: "Bot | None") -> object:
    """Decode rich text objects at any depth while the bot is available for localization."""
    if isinstance(value, dict):
        return RichText.de_json(value, bot)
    if isinstance(value, list):
        return tuple(_decode_text(item, bot) for item in value)
    return value


def _parse_rich_text(value: RichTextInput) -> RichTextValue:
    """Converts a rich text value to the form that PTB stores: sequences become tuples."""
    if isinstance(value, str | RichText):
        return value
    return tuple(_parse_rich_text(item) for item in value)


def _parse_rich_texts(
    value: Sequence[RichTextInput] | None,
) -> tuple[RichTextValue, ...]:
    """Converts an optional array of rich texts to a tuple of rich text values."""
    return tuple(_parse_rich_text(item) for item in value) if value else ()


def _parse_optional_rich_text(
    value: RichTextInput | None,
) -> RichTextValue | None:
    """Same as :func:`_parse_rich_text`, but passes :obj:`None` through for optional fields."""
    return None if value is None else _parse_rich_text(value)


@tg_dataclass()
class RichTextBold(RichText):
    """A bold text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.BOLD`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.BOLD)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextItalic(RichText):
    """An italicized text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.ITALIC`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.ITALIC)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextUnderline(RichText):
    """An underlined text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.UNDERLINE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.UNDERLINE)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextStrikethrough(RichText):
    """A strikethrough text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.STRIKETHROUGH`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.STRIKETHROUGH)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextSpoiler(RichText):
    """A text covered by a spoiler.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.SPOILER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.SPOILER)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextDateTime(RichText):
    """Formatted date and time.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text`, :attr:`unix_time` and
    :attr:`date_time_format` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        unix_time (:obj:`datetime.datetime`): The time associated with the entity.
            |datetime_localization|
        date_time_format (:obj:`str`): The string that defines the formatting of the date and time.
            See `date-time entity formatting
            <https://core.telegram.org/bots/api#date-time-entity-formatting>`_ for more details and
            :class:`telegram.constants.MessageEntityDateTimeFormats` for all non-empty formats.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.DATE_TIME`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.DATE_TIME)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    unix_time: dtm.datetime = tg_field(compare=True)
    date_time_format: str = tg_field(compare=True)


@tg_dataclass()
class RichTextTextMention(RichText):
    """A mention of a Telegram user by their identifier.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`user` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        user (:class:`telegram.User`): The mentioned user.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.TEXT_MENTION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.TEXT_MENTION)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    user: User = tg_field(compare=True)


@tg_dataclass()
class RichTextSubscript(RichText):
    """A subscript text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.SUBSCRIPT`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.SUBSCRIPT)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextSuperscript(RichText):
    """A superscript text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.SUPERSCRIPT`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.SUPERSCRIPT)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextMarked(RichText):
    """A marked text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.MARKED`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.MARKED)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextCode(RichText):
    """A monowidth text.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`text` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.CODE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.CODE)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)


@tg_dataclass()
class RichTextCustomEmoji(RichText):
    """A custom emoji.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`custom_emoji_id` and :attr:`alternative_text`
    are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        custom_emoji_id (:obj:`str`): Unique identifier of the custom emoji. Use
            :meth:`telegram.Bot.get_custom_emoji_stickers` to get full information about the
            sticker.
        alternative_text (:obj:`str`): Alternative emoji for the custom emoji.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.CUSTOM_EMOJI`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.CUSTOM_EMOJI)
    custom_emoji_id: str = tg_field(compare=True)
    alternative_text: str = tg_field(compare=True)


@tg_dataclass()
class RichTextMathematicalExpression(RichText):
    """A mathematical expression.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`expression` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        expression (:obj:`str`): The expression in LaTeX format.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.MATHEMATICAL_EXPRESSION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.MATHEMATICAL_EXPRESSION)
    expression: str = tg_field(compare=True)


@tg_dataclass()
class RichTextUrl(RichText):
    """A text with a link.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`url` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        url (:obj:`str`): URL of the link.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.URL`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.URL)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    url: str = tg_field(compare=True)


@tg_dataclass()
class RichTextEmailAddress(RichText):
    """A text with an email address.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`email_address` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        email_address (:obj:`str`): The email address.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.EMAIL_ADDRESS`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.EMAIL_ADDRESS)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    email_address: str = tg_field(compare=True)


@tg_dataclass()
class RichTextPhoneNumber(RichText):
    """A text with a phone number.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`phone_number` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        phone_number (:obj:`str`): The phone number.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.PHONE_NUMBER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.PHONE_NUMBER)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    phone_number: str = tg_field(compare=True)


@tg_dataclass()
class RichTextBankCardNumber(RichText):
    """A text with a bank card number.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`bank_card_number` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        bank_card_number (:obj:`str`): The bank card number.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.BANK_CARD_NUMBER`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.BANK_CARD_NUMBER)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    bank_card_number: str = tg_field(compare=True)


@tg_dataclass()
class RichTextTonAddress(RichText):
    """An address in the TON blockchain.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`address` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the address.
        address (:obj:`str`): The address.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.TON_ADDRESS`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.TON_ADDRESS)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    address: str = tg_field(compare=True)


@tg_dataclass()
class RichTextMention(RichText):
    """A mention by a username.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`username` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        username (:obj:`str`): The username.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.MENTION`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.MENTION)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    username: str = tg_field(compare=True)


@tg_dataclass()
class RichTextHashtag(RichText):
    """A hashtag.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`hashtag` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        hashtag (:obj:`str`): The hashtag.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.HASHTAG`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.HASHTAG)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    hashtag: str = tg_field(compare=True)


@tg_dataclass()
class RichTextCashtag(RichText):
    """A cashtag.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`cashtag` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        cashtag (:obj:`str`): The cashtag.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.CASHTAG`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.CASHTAG)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    cashtag: str = tg_field(compare=True)


@tg_dataclass()
class RichTextBotCommand(RichText):
    """A bot command.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`bot_command` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The text.
        bot_command (:obj:`str`): The bot command.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.BOT_COMMAND`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.BOT_COMMAND)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    bot_command: str = tg_field(compare=True)


@tg_dataclass()
class RichTextAnchor(RichText):
    """An anchor.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`name` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        name (:obj:`str`): The name of the anchor.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.ANCHOR`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.ANCHOR)
    name: str = tg_field(compare=True)


@tg_dataclass()
class RichTextAnchorLink(RichText):
    """A link to an anchor.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`anchor_name` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The link text.
        anchor_name (:obj:`str`): The name of the anchor. If the name is empty, then the link
            brings the user back to the top of the message.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.ANCHOR_LINK`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.ANCHOR_LINK)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    anchor_name: str = tg_field(compare=True)


@tg_dataclass()
class RichTextReference(RichText):
    """A reference.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`name` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the reference.
        name (:obj:`str`): The name of the reference.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.REFERENCE`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.REFERENCE)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    name: str = tg_field(compare=True)


@tg_dataclass()
class RichTextReferenceLink(RichText):
    """A link to a reference.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type`, :attr:`text` and :attr:`reference_name` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): The link text.
        reference_name (:obj:`str`): The name of the reference.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.REFERENCE_LINK`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.REFERENCE_LINK)
    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    reference_name: str = tg_field(compare=True)


@tg_dataclass()
class RichMessageButton(TelegramObject):
    """This object represents a button in a :class:`telegram.RichMessage`.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if all their attributes are equal.

    Note:
        * Exactly one of the fields other than :attr:`text` and :attr:`style` must be used to
          specify the type of the button.
        * If your bot allows for arbitrary callback data, in rich messages returned in a response
          from telegram, :attr:`callback_data` may be an instance of
          :class:`telegram.ext.InvalidCallbackData`. This will be the case, if the data
          associated with the button was already deleted.
        * If your bot allows for arbitrary callback data, the :attr:`callback_data` of buttons in
          a draft sent with :meth:`telegram.Bot.send_rich_message_draft` is replaced with a random
          placeholder and is not stored, because buttons in a draft can't be pressed.

    .. versionadded:: NEXT.VERSION

    Args:
        text (:obj:`str` | :class:`telegram.RichText` | \
            Sequence[:obj:`str` | :class:`telegram.RichText`]): Text of the button. May contain
            only plain text, :class:`telegram.RichTextCustomEmoji` and
            :class:`telegram.RichTextDateTime` entities.
        style (:obj:`str`, optional): Style of the button. Must be one of
            :tg-const:`telegram.constants.KeyboardButtonStyle.DANGER`,
            :tg-const:`telegram.constants.KeyboardButtonStyle.SUCCESS`,
            :tg-const:`telegram.constants.KeyboardButtonStyle.PRIMARY` or ``"link"`` (the button
            is shown as a regular link without borders). Apps may use theme-specific colors for
            the button background and text based on the style. The style ``"link"`` is allowed
            only for callback buttons.
        url (:obj:`str`, optional): HTTP or ``tg://`` URL to be opened when the button is
            pressed. Links ``tg://user?id=<user_id>`` can be used to mention a user by their
            identifier without using a username, if this is allowed by their privacy settings.
        callback_data (:obj:`str` | :obj:`object`, optional): Data to be sent in a callback query
            to the bot when the button is pressed, UTF-8
            :tg-const:`telegram.constants.InlineKeyboardButtonLimit.MIN_CALLBACK_DATA`-
            :tg-const:`telegram.constants.InlineKeyboardButtonLimit.MAX_CALLBACK_DATA` bytes.
            If the bot instance allows arbitrary callback data, anything can be passed.

            .. seealso:: :wiki:`Arbitrary callback_data <Arbitrary-callback_data>`
        web_app (:class:`telegram.WebAppInfo`, optional): Description of the `Web App
            <https://core.telegram.org/bots/webapps>`_ that will be launched when the user presses
            the button. The Web App will be able to send an arbitrary message on behalf of the
            user using the method :meth:`~telegram.Bot.answer_web_app_query`. Available only in
            private chats between a user and the bot. Not supported for messages sent on behalf
            of a business account.
        login_url (:class:`telegram.LoginUrl`, optional): An ``HTTPS`` URL used to automatically
            authorize the user. Can be used as a replacement for the `Telegram Login Widget
            <https://core.telegram.org/widgets/login>`_. Not supported for ephemeral messages.
        switch_inline_query (:obj:`str`, optional): If set, pressing the button will prompt the
            user to select one of their chats, open that chat and insert the bot's username and
            the specified inline query in the input field. May be empty, in which case just the
            bot's username will be inserted. Not supported for messages sent in channel direct
            messages chats and on behalf of a business account.
        switch_inline_query_current_chat (:obj:`str`, optional): If set, pressing the button will
            insert the bot's username and the specified inline query in the current chat's input
            field. May be empty, in which case only the bot's username will be inserted. Not
            supported in channels and for messages sent in channel direct messages chats and on
            behalf of a business account.
        switch_inline_query_chosen_chat (:class:`telegram.SwitchInlineQueryChosenChat`, \
            optional): If set, pressing the button will prompt the user to select one of their
            chats of the specified type, open that chat and insert the bot's username and the
            specified inline query in the input field. Not supported for messages sent in channel
            direct messages chats and on behalf of a business account.
        copy_text (:class:`telegram.CopyTextButton`, optional): A button that copies the
            specified text to the clipboard.
        disabled (:class:`telegram.DisabledButton`, optional): If set, then the button is
            disabled and does nothing.
    """

    text: RichTextValue = tg_field(compare=True, converter=_parse_rich_text, decoder=_decode_text)
    style: str | None = tg_field(compare=True, default=None)
    url: str | None = tg_field(compare=True, default=None)
    callback_data: str | object | None = tg_field(compare=True, default=None)
    web_app: WebAppInfo | None = tg_field(compare=True, default=None)
    login_url: LoginUrl | None = tg_field(compare=True, default=None)
    switch_inline_query: str | None = tg_field(compare=True, default=None)
    switch_inline_query_current_chat: str | None = tg_field(compare=True, default=None)
    switch_inline_query_chosen_chat: SwitchInlineQueryChosenChat | None = tg_field(
        compare=True, default=None
    )
    copy_text: CopyTextButton | None = tg_field(compare=True, default=None)
    disabled: DisabledButton | None = tg_field(compare=True, default=None)


@tg_dataclass()
class RichTextButton(RichText):
    """A button.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal, if their :attr:`type` and :attr:`button` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        button (:class:`telegram.RichMessageButton`): The button.

    Attributes:
        type (:obj:`str`): Type of the rich text. Always
            :tg-const:`~telegram.RichText.BUTTON`.
    """

    # Attribute only (init=False)
    type: str = tg_field(init=False, default=RichText.BUTTON)
    button: RichMessageButton = tg_field(compare=True)
