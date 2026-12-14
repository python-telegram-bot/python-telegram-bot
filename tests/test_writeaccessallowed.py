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
from telegram import User, WriteAccessAllowed
from tests.auxil.slots import mro_slots


class TestWriteAccessAllowed:
    def test_slot_behaviour(self):
        action = WriteAccessAllowed()
        for attr in action.__slots__:
            assert getattr(action, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(action)) == len(set(mro_slots(action))), "duplicate slot"

    def test_de_json(self, offline_bot):
        action = WriteAccessAllowed.de_json({}, None)
        assert action.api_kwargs == {}
        assert isinstance(action, WriteAccessAllowed)

        inviter = User(1, "owner", is_bot=False)
        json_dict = {
            "web_app_name": "web_app",
            "from_request": True,
            "from_attachment_menu": True,
            "inviter": inviter.to_dict(),
        }
        action = WriteAccessAllowed.de_json(json_dict, offline_bot)
        assert action.api_kwargs == {}
        assert action.web_app_name == "web_app"
        assert action.from_request is True
        assert action.from_attachment_menu is True
        assert action.inviter == inviter

    def test_to_dict(self):
        action = WriteAccessAllowed()
        action_dict = action.to_dict()
        assert action_dict == {}

        inviter = User(1, "owner", is_bot=False)
        action = WriteAccessAllowed(
            web_app_name="web_app",
            from_request=True,
            from_attachment_menu=True,
            inviter=inviter,
        )
        assert action.to_dict() == {
            "web_app_name": "web_app",
            "from_request": True,
            "from_attachment_menu": True,
            "inviter": inviter.to_dict(),
        }

    def test_equality(self):
        a = WriteAccessAllowed()
        b = WriteAccessAllowed()
        c = WriteAccessAllowed(web_app_name="foo")
        d = WriteAccessAllowed(web_app_name="foo")
        e = WriteAccessAllowed(web_app_name="bar")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert c == d
        assert hash(c) == hash(d)

        assert c != e
        assert hash(c) != hash(e)
