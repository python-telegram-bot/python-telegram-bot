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
"""This module contains the PaidMessagesWaived class."""

from telegram._telegramobject import TelegramObject
from telegram._utils.dataclass import tg_dataclass


@tg_dataclass()
class PaidMessagesWaived(TelegramObject):
    """Describes a service message about the sender of the message using a link of the other
    user, which allows sending messages to the user without paying Telegram Stars. Currently
    holds no information.

    .. versionadded:: NEXT.VERSION
    """
