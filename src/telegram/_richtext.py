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
"""This module contains objects that represent Telegram RichText."""

from typing import TYPE_CHECKING, Any, ClassVar

import datetime as dtm

from telegram._telegramobject import TelegramObject
from telegram._user import User
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._copytextbutton import CopyTextButton
from telegram._disabledbutton import DisabledButton
from telegram._loginurl import LoginUrl
from telegram._switchinlinequerychosenchat import SwitchInlineQueryChosenChat
from telegram._webappinfo import WebAppInfo
from telegram._utils.types import JSONDict

if TYPE_CHECKING:
    from telegram._bot import Bot
    from telegram._richmessage import RichMessageButton


@tg_dataclass()
class RichText(TelegramObject):
    """Base class for Telegram RichText objects.

    .. versionadded:: NEXT.VERSION
    """

    __DE_JSON_DISPATCH__: ClassVar[tuple[str, dict[str, str]] | None] = (
        "type",
        {
            "bold": "RichTextBold",
            "italic": "RichTextItalic",
            "underline": "RichTextUnderline",
            "strikethrough": "RichTextStrikethrough",
            "spoiler": "RichTextSpoiler",
            "date_time": "RichTextDateTime",
            "text_mention": "RichTextTextMention",
            "subscript": "RichTextSubscript",
            "superscript": "RichTextSuperscript",
            "marked": "RichTextMarked",
            "code": "RichTextCode",
            "custom_emoji": "RichTextCustomEmoji",
            "mathematical_expression": "RichTextMathematicalExpression",
            "url": "RichTextUrl",
            "email_address": "RichTextEmailAddress",
            "phone_number": "RichTextPhoneNumber",
            "bank_card_number": "RichTextBankCardNumber",
            "ton_address": "RichTextTonAddress",
            "mention": "RichTextMention",
            "hashtag": "RichTextHashtag",
            "cashtag": "RichTextCashtag",
            "bot_command": "RichTextBotCommand",
            "button": "RichTextButton",
            "anchor": "RichTextAnchor",
            "anchor_link": "RichTextAnchorLink",
            "reference": "RichTextReference",
            "reference_link": "RichTextReferenceLink",
        },
    )

    type: str = tg_field(compare=True)

    @classmethod
    def de_json(cls, data: JSONDict | str | list[Any] | None, bot: "Bot | None" = None) -> Any:
        """See :meth:`telegram.TelegramObject.de_json`."""
        if data is None:
            return None
        if isinstance(data, str):
            return data
        if isinstance(data, list):
            return tuple(cls.de_json(item, bot) for item in data)
        return super().de_json(data, bot)


@tg_dataclass()
class RichTextBold(RichText):
    """A bold text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="bold")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextItalic(RichText):
    """An italicized text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="italic")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextUnderline(RichText):
    """An underlined text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="underline")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextStrikethrough(RichText):
    """A strikethrough text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="strikethrough")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextSpoiler(RichText):
    """A text covered by a spoiler.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="spoiler")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextDateTime(RichText):
    """Formatted date and time.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="date_time")
    text: RichText = tg_field()
    unix_time: dtm.datetime = tg_field()
    date_time_format: str = tg_field()


@tg_dataclass()
class RichTextTextMention(RichText):
    """A mention of a Telegram user by their identifier.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="text_mention")
    text: RichText = tg_field()
    user: User = tg_field()


@tg_dataclass()
class RichTextSubscript(RichText):
    """A subscript text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="subscript")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextSuperscript(RichText):
    """A superscript text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="superscript")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextMarked(RichText):
    """A marked text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="marked")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextCode(RichText):
    """A monowidth text.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="code")
    text: RichText = tg_field()


@tg_dataclass()
class RichTextCustomEmoji(RichText):
    """A custom emoji.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="custom_emoji")
    custom_emoji_id: str = tg_field()
    alternative_text: str = tg_field()


@tg_dataclass()
class RichTextMathematicalExpression(RichText):
    """A mathematical expression.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="mathematical_expression")
    expression: str = tg_field()


@tg_dataclass()
class RichTextUrl(RichText):
    """A text with a link.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="url")
    text: RichText = tg_field()
    url: str = tg_field()


@tg_dataclass()
class RichTextEmailAddress(RichText):
    """A text with an email address.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="email_address")
    text: RichText = tg_field()
    email_address: str = tg_field()


@tg_dataclass()
class RichTextPhoneNumber(RichText):
    """A text with a phone number.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="phone_number")
    text: RichText = tg_field()
    phone_number: str = tg_field()


@tg_dataclass()
class RichTextBankCardNumber(RichText):
    """A text with a bank card number.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="bank_card_number")
    text: RichText = tg_field()
    bank_card_number: str = tg_field()


@tg_dataclass()
class RichTextTonAddress(RichText):
    """An address in the TON blockchain.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="ton_address")
    text: RichText = tg_field()
    address: str = tg_field()


@tg_dataclass()
class RichTextMention(RichText):
    """A mention by a username.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="mention")
    text: RichText = tg_field()
    username: str = tg_field()


@tg_dataclass()
class RichTextHashtag(RichText):
    """A hashtag.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="hashtag")
    text: RichText = tg_field()
    hashtag: str = tg_field()


@tg_dataclass()
class RichTextCashtag(RichText):
    """A cashtag.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="cashtag")
    text: RichText = tg_field()
    cashtag: str = tg_field()


@tg_dataclass()
class RichTextBotCommand(RichText):
    """A bot command.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="bot_command")
    text: RichText = tg_field()
    bot_command: str = tg_field()


@tg_dataclass()
class RichTextButton(RichText):
    """A button.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="button")
    button: "RichMessageButton" = tg_field()


@tg_dataclass()
class RichTextAnchor(RichText):
    """An anchor.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="anchor")
    name: str = tg_field()


@tg_dataclass()
class RichTextAnchorLink(RichText):
    """A link to an anchor.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="anchor_link")
    text: RichText = tg_field()
    anchor_name: str = tg_field()


@tg_dataclass()
class RichTextReference(RichText):
    """A reference.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="reference")
    text: RichText = tg_field()
    name: str = tg_field()


@tg_dataclass()
class RichTextReferenceLink(RichText):
    """A link to a reference.

    .. versionadded:: NEXT.VERSION
    """

    type: str = tg_field(init=False, default="reference_link")
    text: RichText = tg_field()
    reference_name: str = tg_field()
