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
# along with this program. If not, see [http://www.gnu.org/licenses/].
import pytest

from telegram import (
    Bot,
    Chat,
    Dice,
    SharedWidgetQuery,
    TonWalletCard,
    User,
    Widget,
    WidgetQuery,
    WidgetQueryType,
    WidgetQueryTypeData,
    WidgetQueryTypeSentTransaction,
    WidgetQueryTypeSignData,
    WidgetQueryWallet,
)
from telegram.constants import WidgetQueryTypeType
from tests.auxil.bot_method_checks import (
    check_defaults_handling,
    check_shortcut_call,
    check_shortcut_signature,
)


@pytest.fixture(scope="module")
def widget():
    return Widget(
        html=WidgetTestBase.html,
        id=WidgetTestBase.id,
        width=WidgetTestBase.width,
        height=WidgetTestBase.height,
        public_data=WidgetTestBase.public_data,
        chat_data=WidgetTestBase.chat_data,
    )


class WidgetTestBase:
    html = "<b>widget</b>"
    id = "widget_id"
    width = 300
    height = 200
    public_data = "public"
    chat_data = "chat"


class TestWidgetWithoutRequest(WidgetTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "html": self.html,
            "id": self.id,
            "width": self.width,
            "height": self.height,
            "public_data": self.public_data,
            "chat_data": self.chat_data,
        }
        widget = Widget.de_json(json_dict, offline_bot)
        assert widget.api_kwargs == {}
        assert widget.html == self.html
        assert widget.id == self.id
        assert widget.width == self.width
        assert widget.height == self.height
        assert widget.public_data == self.public_data
        assert widget.chat_data == self.chat_data

    def test_to_dict(self, widget):
        assert widget.to_dict() == {
            "html": self.html,
            "id": self.id,
            "width": self.width,
            "height": self.height,
            "public_data": self.public_data,
            "chat_data": self.chat_data,
        }

    def test_equality(self, widget):
        a = widget
        b = Widget(self.html, self.id, self.width, self.height, self.public_data, self.chat_data)
        c = Widget(self.html, self.id, self.width, self.height, self.public_data, "other")
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)


@pytest.fixture(scope="module")
def widget_query_wallet():
    return WidgetQueryWallet(
        address=WidgetQueryWalletTestBase.address,
        amount=WidgetQueryWalletTestBase.amount,
        public_key=WidgetQueryWalletTestBase.public_key,
        state_init=WidgetQueryWalletTestBase.state_init,
    )


class WidgetQueryWalletTestBase:
    address = "wallet_address"
    amount = "18446744073709551616"
    public_key = "deadbeef"
    state_init = "c3RhdGVfaW5pdA=="


class TestWidgetQueryWalletWithoutRequest(WidgetQueryWalletTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "address": self.address,
            "amount": self.amount,
            "public_key": self.public_key,
            "state_init": self.state_init,
        }
        wallet = WidgetQueryWallet.de_json(json_dict, offline_bot)
        assert wallet.api_kwargs == {}
        assert wallet.address == self.address
        assert wallet.amount == self.amount
        assert wallet.public_key == self.public_key
        assert wallet.state_init == self.state_init

    def test_to_dict(self, widget_query_wallet):
        assert widget_query_wallet.to_dict() == {
            "address": self.address,
            "amount": self.amount,
            "public_key": self.public_key,
            "state_init": self.state_init,
        }

    def test_equality(self, widget_query_wallet):
        a = widget_query_wallet
        b = WidgetQueryWallet(self.address, "0")
        c = WidgetQueryWallet("other_address", self.amount, self.public_key, self.state_init)
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)


class WidgetQueryTypeTestBase:
    wallet = WidgetQueryWallet("wallet_address", "100")
    wallet_card = TonWalletCard("wallet_address", "100", [])
    sign_data = '{"type": "text", "text": "hello"}'
    msg_hash = "msg_hash"


class TestWidgetQueryTypeWithoutRequest(WidgetQueryTypeTestBase):
    def test_type_enum_conversion(self):
        assert type(WidgetQueryType("data").type) is WidgetQueryTypeType
        assert WidgetQueryType("unknown").type == "unknown"

    @pytest.mark.parametrize(
        ("json_dict", "expected_class"),
        [
            ({"type": "data"}, WidgetQueryTypeData),
            (
                {
                    "type": "sign_data",
                    "wallet": WidgetQueryTypeTestBase.wallet.to_dict(),
                    "sign_data": WidgetQueryTypeTestBase.sign_data,
                },
                WidgetQueryTypeSignData,
            ),
            (
                {
                    "type": "sent_transaction",
                    "wallet": WidgetQueryTypeTestBase.wallet.to_dict(),
                    "msg_hash": WidgetQueryTypeTestBase.msg_hash,
                },
                WidgetQueryTypeSentTransaction,
            ),
        ],
    )
    def test_de_json_subclass(self, offline_bot, json_dict, expected_class):
        query_type = WidgetQueryType.de_json(json_dict, offline_bot)
        assert type(query_type) is expected_class
        assert query_type.api_kwargs == {}
        assert query_type.type == json_dict["type"]

    def test_de_json_unknown_type(self, offline_bot):
        query_type = WidgetQueryType.de_json({"type": "unknown"}, offline_bot)
        assert type(query_type) is WidgetQueryType
        assert query_type.type == "unknown"

    def test_equality(self):
        a = WidgetQueryType(WidgetQueryType.DATA)
        b = WidgetQueryType(WidgetQueryType.DATA)
        c = WidgetQueryType(WidgetQueryType.SIGN_DATA)
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)


class TestWidgetQueryTypeDataWithoutRequest(WidgetQueryTypeTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {"type": "data", "wallet_card": self.wallet_card.to_dict()}
        query_type = WidgetQueryTypeData.de_json(json_dict, offline_bot)
        assert query_type.api_kwargs == {}
        assert query_type.type == WidgetQueryType.DATA
        assert query_type.wallet_card == self.wallet_card
        assert query_type.wallet_card.get_bot() is offline_bot

    def test_to_dict(self):
        query_type = WidgetQueryTypeData(wallet_card=self.wallet_card)
        assert query_type.to_dict() == {
            "type": WidgetQueryType.DATA,
            "wallet_card": self.wallet_card.to_dict(),
        }
        assert WidgetQueryTypeData().to_dict() == {"type": WidgetQueryType.DATA}

    def test_equality(self):
        a = WidgetQueryTypeData(wallet_card=self.wallet_card)
        b = WidgetQueryTypeData()
        c = WidgetQueryTypeSignData(self.wallet, self.sign_data)

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)


class TestWidgetQueryTypeSignDataWithoutRequest(WidgetQueryTypeTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "type": "sign_data",
            "wallet": self.wallet.to_dict(),
            "sign_data": self.sign_data,
        }
        query_type = WidgetQueryTypeSignData.de_json(json_dict, offline_bot)
        assert query_type.api_kwargs == {}
        assert query_type.type == WidgetQueryType.SIGN_DATA
        assert query_type.wallet == self.wallet
        assert query_type.wallet.get_bot() is offline_bot
        assert query_type.sign_data == self.sign_data

    def test_to_dict(self):
        assert WidgetQueryTypeSignData(self.wallet, self.sign_data).to_dict() == {
            "type": WidgetQueryType.SIGN_DATA,
            "wallet": self.wallet.to_dict(),
            "sign_data": self.sign_data,
        }

    def test_equality(self):
        a = WidgetQueryTypeSignData(self.wallet, self.sign_data)
        b = WidgetQueryTypeSignData(WidgetQueryWallet("other", "1"), self.sign_data)
        c = WidgetQueryTypeSignData(self.wallet, "other")
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)


class TestWidgetQueryTypeSentTransactionWithoutRequest(WidgetQueryTypeTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "type": "sent_transaction",
            "wallet": self.wallet.to_dict(),
            "msg_hash": self.msg_hash,
        }
        query_type = WidgetQueryTypeSentTransaction.de_json(json_dict, offline_bot)
        assert query_type.api_kwargs == {}
        assert query_type.type == WidgetQueryType.SENT_TRANSACTION
        assert query_type.wallet == self.wallet
        assert query_type.wallet.get_bot() is offline_bot
        assert query_type.msg_hash == self.msg_hash

    def test_to_dict(self):
        assert WidgetQueryTypeSentTransaction(self.wallet, self.msg_hash).to_dict() == {
            "type": WidgetQueryType.SENT_TRANSACTION,
            "wallet": self.wallet.to_dict(),
            "msg_hash": self.msg_hash,
        }

    def test_equality(self):
        a = WidgetQueryTypeSentTransaction(self.wallet, self.msg_hash)
        b = WidgetQueryTypeSentTransaction(WidgetQueryWallet("other", "1"), self.msg_hash)
        c = WidgetQueryTypeSentTransaction(self.wallet, "other_hash")
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)


@pytest.fixture
def widget_query(bot):
    wq = WidgetQuery(
        id=WidgetQueryTestBase.id_,
        from_user=WidgetQueryTestBase.from_user,
        chat_instance=WidgetQueryTestBase.chat_instance,
        type=WidgetQueryTestBase.type,
        data=WidgetQueryTestBase.data,
        chat=WidgetQueryTestBase.chat,
        message_id=WidgetQueryTestBase.message_id,
        inline_message_id=WidgetQueryTestBase.inline_message_id,
        chat_type=WidgetQueryTestBase.chat_type,
        widget_id=WidgetQueryTestBase.widget_id,
    )
    wq.set_bot(bot)
    return wq


class WidgetQueryTestBase:
    id_ = "query_id"
    from_user = User(1, "user", False)
    chat_instance = "chat_instance"
    type = WidgetQueryTypeData()
    data = "query_data"
    chat = Chat(2, Chat.PRIVATE)
    message_id = 3
    inline_message_id = "inline_message_id"
    chat_type = Chat.PRIVATE
    widget_id = "widget_id"


class TestWidgetQueryWithoutRequest(WidgetQueryTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "id": self.id_,
            "from": self.from_user.to_dict(),
            "chat_instance": self.chat_instance,
            "type": self.type.to_dict(),
            "data": self.data,
            "chat": self.chat.to_dict(),
            "message_id": self.message_id,
            "inline_message_id": self.inline_message_id,
            "chat_type": self.chat_type,
            "widget_id": self.widget_id,
        }
        query = WidgetQuery.de_json(json_dict, offline_bot)
        assert query.api_kwargs == {}
        assert query.id == self.id_
        assert query.from_user == self.from_user
        assert query.chat_instance == self.chat_instance
        assert type(query.type) is WidgetQueryTypeData
        assert query.type == self.type
        assert query.data == self.data
        assert query.chat == self.chat
        assert query.message_id == self.message_id
        assert query.inline_message_id == self.inline_message_id
        assert query.chat_type == self.chat_type
        assert query.widget_id == self.widget_id
        assert query.get_bot() is offline_bot
        assert query.from_user.get_bot() is offline_bot

    def test_to_dict(self, widget_query):
        assert widget_query.to_dict() == {
            "id": self.id_,
            "from": self.from_user.to_dict(),
            "chat_instance": self.chat_instance,
            "type": self.type.to_dict(),
            "data": self.data,
            "chat": self.chat.to_dict(),
            "message_id": self.message_id,
            "inline_message_id": self.inline_message_id,
            "chat_type": self.chat_type,
            "widget_id": self.widget_id,
        }

    def test_equality(self, widget_query):
        a = widget_query
        b = WidgetQuery(self.id_, User(5, "other", False), "other", self.type, "other")
        c = WidgetQuery("other_id", self.from_user, self.chat_instance, self.type, self.data)
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)

    async def test_answer(self, monkeypatch, widget_query):
        async def make_assertion(*_, **kwargs):
            return kwargs["widget_query_id"] == widget_query.id and kwargs["data"] == "answer"

        assert check_shortcut_signature(
            WidgetQuery.answer, Bot.answer_widget_query, ["widget_query_id"], []
        )
        assert await check_shortcut_call(
            widget_query.answer, widget_query.get_bot(), "answer_widget_query"
        )
        assert await check_defaults_handling(widget_query.answer, widget_query.get_bot())

        monkeypatch.setattr(widget_query.get_bot(), "answer_widget_query", make_assertion)
        assert await widget_query.answer(data="answer")

    @pytest.mark.parametrize("inline", [False, True])
    async def test_edit_message_widget_data(self, widget_query, monkeypatch, inline):
        bot = widget_query.get_bot()
        data = widget_query.to_dict()
        if inline:
            del data["chat"], data["message_id"]
        else:
            del data["inline_message_id"], data["chat_type"]
        query = WidgetQuery.de_json(data, bot)

        async def make_assertion(url, request_data, **kwargs):
            expected = (
                {"inline_message_id": self.inline_message_id}
                if inline
                else {"chat_id": self.chat.id, "message_id": self.message_id}
            )
            assert url.endswith("/editMessageWidgetData")
            assert request_data.parameters == {**expected, "public_data": "", "chat_data": "chat"}
            return True

        ids = ["chat_id", "message_id", "inline_message_id"]
        assert check_shortcut_signature(
            WidgetQuery.edit_message_widget_data, Bot.edit_message_widget_data, ids, []
        )
        assert await check_shortcut_call(
            query.edit_message_widget_data,
            bot,
            "edit_message_widget_data",
            shortcut_kwargs=ids,
        )
        assert await check_defaults_handling(query.edit_message_widget_data, bot)
        monkeypatch.setattr(bot.request, "post", make_assertion)
        assert await query.edit_message_widget_data(public_data="", chat_data="chat")


@pytest.fixture
def shared_widget_query(bot):
    swq = SharedWidgetQuery(
        id=SharedWidgetQueryTestBase.id_,
        from_user=SharedWidgetQueryTestBase.from_user,
        type=SharedWidgetQueryTestBase.type,
        data=SharedWidgetQueryTestBase.data,
        widget_id=SharedWidgetQueryTestBase.widget_id,
    )
    swq.set_bot(bot)
    return swq


class SharedWidgetQueryTestBase:
    id_ = "shared_query_id"
    from_user = User(1, "user", False)
    type = WidgetQueryTypeSentTransaction(WidgetQueryWallet("wallet_address", "100"), "hash")
    data = "query_data"
    widget_id = "widget_id"


class TestSharedWidgetQueryWithoutRequest(SharedWidgetQueryTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "id": self.id_,
            "from": self.from_user.to_dict(),
            "type": self.type.to_dict(),
            "data": self.data,
            "widget_id": self.widget_id,
        }
        query = SharedWidgetQuery.de_json(json_dict, offline_bot)
        assert query.api_kwargs == {}
        assert query.id == self.id_
        assert query.from_user == self.from_user
        assert type(query.type) is WidgetQueryTypeSentTransaction
        assert query.type == self.type
        assert query.data == self.data
        assert query.widget_id == self.widget_id
        assert query.get_bot() is offline_bot

    def test_to_dict(self, shared_widget_query):
        assert shared_widget_query.to_dict() == {
            "id": self.id_,
            "from": self.from_user.to_dict(),
            "type": self.type.to_dict(),
            "data": self.data,
            "widget_id": self.widget_id,
        }

    def test_equality(self, shared_widget_query):
        a = shared_widget_query
        b = SharedWidgetQuery(self.id_, User(5, "other", False), self.type, "other", "other")
        c = SharedWidgetQuery("other_id", self.from_user, self.type, self.data, self.widget_id)
        d = Dice(5, "test")

        assert a == b
        assert hash(a) == hash(b)

        assert a != c
        assert hash(a) != hash(c)

        assert a != d
        assert hash(a) != hash(d)

    async def test_answer(self, monkeypatch, shared_widget_query):
        async def make_assertion(*_, **kwargs):
            return kwargs["widget_query_id"] == shared_widget_query.id

        assert check_shortcut_signature(
            SharedWidgetQuery.answer, Bot.answer_widget_query, ["widget_query_id"], []
        )
        assert await check_shortcut_call(
            shared_widget_query.answer, shared_widget_query.get_bot(), "answer_widget_query"
        )
        assert await check_defaults_handling(
            shared_widget_query.answer, shared_widget_query.get_bot()
        )

        monkeypatch.setattr(shared_widget_query.get_bot(), "answer_widget_query", make_assertion)
        assert await shared_widget_query.answer()

    async def test_edit_shared_widget_data(self, monkeypatch, shared_widget_query):
        async def make_assertion(url, request_data, **kwargs):
            assert url.endswith("/editSharedWidgetData")
            assert request_data.parameters == {
                "widget_id": self.widget_id,
                "public_data": "public",
                "cache_time": 60,
            }
            return True

        bot = shared_widget_query.get_bot()
        assert check_shortcut_signature(
            SharedWidgetQuery.edit_shared_widget_data,
            Bot.edit_shared_widget_data,
            ["widget_id"],
            [],
        )
        assert await check_shortcut_call(
            shared_widget_query.edit_shared_widget_data, bot, "edit_shared_widget_data"
        )
        assert await check_defaults_handling(shared_widget_query.edit_shared_widget_data, bot)
        monkeypatch.setattr(bot.request, "post", make_assertion)
        assert await shared_widget_query.edit_shared_widget_data("public", cache_time=60)
