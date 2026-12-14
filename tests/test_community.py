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

from telegram import Community, CommunityChatAdded, CommunityChatJoined, CommunityChatRemoved, User


@pytest.fixture(scope="module")
def community():
    return Community(id=CommunityTestBase.id_, name=CommunityTestBase.name)


class CommunityTestBase:
    id_ = 2**48
    name = "PTB"


class TestCommunityWithoutRequest(CommunityTestBase):
    def test_de_json(self, offline_bot):
        result = Community.de_json({"id": self.id_, "name": self.name}, offline_bot)
        assert result.api_kwargs == {}
        assert result.id == self.id_
        assert result.name == self.name

    def test_to_dict(self, community):
        assert community.to_dict() == {"id": self.id_, "name": self.name}

    def test_equality(self, community):
        renamed = Community(self.id_, "New name")
        assert community == renamed
        assert hash(community) == hash(renamed)
        new = Community(self.id_ + 1, self.name)
        assert community != new
        assert hash(community) != hash(new)
        other = User(1, "name", is_bot=True)
        assert community != other
        assert hash(community) != hash(other)


@pytest.mark.parametrize("event_type", [CommunityChatAdded, CommunityChatJoined])
class TestCommunityChatEventWithoutRequest(CommunityTestBase):
    def test_de_json(self, event_type, community, offline_bot):
        event = event_type.de_json({"community": {"id": self.id_, "name": self.name}}, offline_bot)
        assert event.api_kwargs == {}
        assert event.community == community
        assert event.community.name == self.name
        assert event.community.get_bot() is offline_bot

    def test_to_dict(self, event_type, community):
        assert event_type(community).to_dict() == {
            "community": {"id": self.id_, "name": self.name}
        }

    def test_equality(self, event_type, community):
        event = event_type(community)
        same = event_type(Community(self.id_, "New name"))
        assert event == same
        assert hash(event) == hash(same)
        assert event != event_type(Community(self.id_ + 1, self.name))
        cca = CommunityChatAdded(community)
        ccj = CommunityChatJoined(community)
        assert cca != ccj
        assert hash(cca) != hash(ccj)


class TestCommunityChatRemovedWithoutRequest:
    def test_de_json(self, offline_bot):
        event = CommunityChatRemoved.de_json({}, offline_bot)
        assert isinstance(event, CommunityChatRemoved)
        assert event.api_kwargs == {}

    def test_to_dict(self):
        assert CommunityChatRemoved().to_dict() == {}

    def test_equality(self, community):
        removed = CommunityChatRemoved()
        assert removed == CommunityChatRemoved()
        assert hash(removed) == hash(CommunityChatRemoved())

        assert removed != CommunityChatAdded(community)
        assert hash(removed) != hash(CommunityChatAdded(community))

        assert removed != CommunityChatJoined(community)
        assert hash(removed) != hash(CommunityChatJoined(community))
