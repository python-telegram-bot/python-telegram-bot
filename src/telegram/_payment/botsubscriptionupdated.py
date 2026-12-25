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
"""This module contains the BotSubscriptionUpdated class."""

from typing import ClassVar

from telegram import constants
from telegram._telegramobject import TelegramObject
from telegram._user import User
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class BotSubscriptionUpdated(TelegramObject):
    """This object contains information about changes to a user payment subscription toward
    the current bot.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`user`, :attr:`invoice_payload` and :attr:`state` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        user (:class:`telegram.User`): User who subscribed for payments toward the bot.
        invoice_payload (:obj:`str`): Bot-specified invoice payload.
        state (:obj:`str`): The new state of the subscription. Currently, it can be one of
            :attr:`CANCELED` if the user canceled the subscription, :attr:`ACTIVE` if the user
            re-enabled a previously canceled subscription, or :attr:`FAILED` if payment for
            the subscription failed.
    """

    ACTIVE: ClassVar[str] = constants.BotSubscriptionState.ACTIVE
    """:const:`telegram.constants.BotSubscriptionState.ACTIVE`"""
    CANCELED: ClassVar[str] = constants.BotSubscriptionState.CANCELED
    """:const:`telegram.constants.BotSubscriptionState.CANCELED`"""
    FAILED: ClassVar[str] = constants.BotSubscriptionState.FAILED
    """:const:`telegram.constants.BotSubscriptionState.FAILED`"""

    user: User = tg_field(compare=True)
    invoice_payload: str = tg_field(compare=True)
    state: str = tg_field(compare=True, enum=constants.BotSubscriptionState)
