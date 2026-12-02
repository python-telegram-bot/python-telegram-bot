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

from telegram import Link, User
from tests.auxil.slots import mro_slots


@pytest.fixture(scope="module")
def link():
    return Link(url=LinkTestBase.url)


class LinkTestBase:
    url = "https://python-telegram-bot.org"


class TestLinkWithoutRequest(LinkTestBase):
    def test_slot_behaviour(self, link):
        for attr in link.__slots__:
            assert getattr(link, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(link)) == len(set(mro_slots(link))), "duplicate slot"

    def test_de_json(self, offline_bot):
        result = Link.de_json({"url": self.url}, offline_bot)
        assert result.api_kwargs == {}
        assert result.url == self.url

    def test_to_dict(self, link):
        assert link.to_dict() == {"url": self.url}

    def test_equality(self, link):
        same = Link(self.url)
        assert link == same
        assert hash(link) == hash(same)
        other_url = Link("https://core.telegram.org")
        assert link != other_url
        assert hash(link) != hash(other_url)
        other = User(1, "name", is_bot=True)
        assert link != other
        assert hash(link) != hash(other)
