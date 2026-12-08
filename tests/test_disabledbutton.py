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
from telegram import DisabledButton, User


class TestDisabledButtonWithoutRequest:
    def test_de_json(self, offline_bot):
        disabled_button = DisabledButton.de_json({}, offline_bot)
        assert disabled_button.api_kwargs == {}
        assert isinstance(disabled_button, DisabledButton)

    def test_to_dict(self):
        assert DisabledButton().to_dict() == {}

    def test_equality(self):
        a = DisabledButton()
        b = DisabledButton()
        c = User(1, "name", is_bot=False)

        assert a == b
        assert hash(a) == hash(b)
        assert a != c
        assert hash(a) != hash(c)
