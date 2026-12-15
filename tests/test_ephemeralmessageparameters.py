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

from telegram import EphemeralMessageParameters, User


@pytest.fixture(scope="module")
def ephemeral_message_parameters():
    return EphemeralMessageParameters(
        receiver_user_id=EphemeralMessageParametersTestBase.receiver_user_id,
        callback_query_id=EphemeralMessageParametersTestBase.callback_query_id,
        replace_callback_query_message=(
            EphemeralMessageParametersTestBase.replace_callback_query_message
        ),
    )


class EphemeralMessageParametersTestBase:
    receiver_user_id = 123
    callback_query_id = "callback_query_id"
    replace_callback_query_message = True


class TestEphemeralMessageParametersWithoutRequest(EphemeralMessageParametersTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "receiver_user_id": self.receiver_user_id,
            "callback_query_id": self.callback_query_id,
            "replace_callback_query_message": self.replace_callback_query_message,
        }
        result = EphemeralMessageParameters.de_json(json_dict, offline_bot)
        assert result.api_kwargs == {}
        assert result.receiver_user_id == self.receiver_user_id
        assert result.callback_query_id == self.callback_query_id
        assert result.replace_callback_query_message == self.replace_callback_query_message

    def test_to_dict(self, ephemeral_message_parameters):
        assert ephemeral_message_parameters.to_dict() == {
            "receiver_user_id": self.receiver_user_id,
            "callback_query_id": self.callback_query_id,
            "replace_callback_query_message": self.replace_callback_query_message,
        }

    def test_to_dict_omits_unset(self):
        assert EphemeralMessageParameters(callback_query_id="id").to_dict() == {
            "callback_query_id": "id"
        }

    def test_equality(self, ephemeral_message_parameters):
        same = EphemeralMessageParameters(
            self.receiver_user_id, self.callback_query_id, self.replace_callback_query_message
        )
        assert ephemeral_message_parameters == same
        assert hash(ephemeral_message_parameters) == hash(same)
        for other in (
            EphemeralMessageParameters(
                456, self.callback_query_id, self.replace_callback_query_message
            ),
            EphemeralMessageParameters(
                self.receiver_user_id, "other", self.replace_callback_query_message
            ),
            EphemeralMessageParameters(self.receiver_user_id, self.callback_query_id, False),
            User(1, "name", is_bot=True),
        ):
            assert ephemeral_message_parameters != other
            assert hash(ephemeral_message_parameters) != hash(other)
