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

from telegram import CommunityChatRemoved, PaidMessagePriceChanged, PaidMessagesWaived


@pytest.fixture(scope="module")
def paid_messages_waived():
    return PaidMessagesWaived()


class TestPaidMessagesWaivedWithoutRequest:
    def test_de_json(self, offline_bot):
        waived = PaidMessagesWaived.de_json({}, offline_bot)
        assert isinstance(waived, PaidMessagesWaived)
        assert waived.api_kwargs == {}

    def test_to_dict(self, paid_messages_waived):
        assert paid_messages_waived.to_dict() == {}

    def test_equality(self, paid_messages_waived):
        same = PaidMessagesWaived()
        price_changed = PaidMessagePriceChanged(1)
        removed = CommunityChatRemoved()

        assert paid_messages_waived == same
        assert hash(paid_messages_waived) == hash(same)
        assert paid_messages_waived != price_changed
        assert hash(paid_messages_waived) != hash(price_changed)
        assert paid_messages_waived != removed
        assert hash(paid_messages_waived) != hash(removed)
