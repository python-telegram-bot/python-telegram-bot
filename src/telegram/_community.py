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
"""This module contains objects related to Telegram communities."""

from telegram._telegramobject import TelegramObject
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class Community(TelegramObject):
    """Represents a community (a group of chats).

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`id` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        id (:obj:`int`): Unique identifier for this community.
        name (:obj:`str`): Name of the community.
    """

    id: int = tg_field(compare=True)
    name: str = tg_field()


@tg_dataclass()
class CommunityChatAdded(TelegramObject):
    """Describes a service message about a chat or a bot being added to a community.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`community` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        community (:class:`telegram.Community`): The new community to which the chat or the bot
            belongs.
    """

    community: Community = tg_field(compare=True)


@tg_dataclass()
class CommunityChatJoined(TelegramObject):
    """Describes a service message about a chat being joined by a user from a community.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`community` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        community (:class:`telegram.Community`): The community from which the chat was joined.
    """

    community: Community = tg_field(compare=True)


@tg_dataclass()
class CommunityChatRemoved(TelegramObject):
    """Describes a service message about a chat or a bot being removed from a community.
    Currently holds no information.

    .. versionadded:: NEXT.VERSION
    """
