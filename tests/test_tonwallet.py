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
    AreaPosition,
    Sticker,
    TonNft,
    TonNftAttribute,
    TonWalletCard,
    TonWalletCardSticker,
    TonWalletTransfer,
    UniqueGift,
    UniqueGiftBackdrop,
    UniqueGiftBackdropColors,
    UniqueGiftModel,
    UniqueGiftSymbol,
    User,
)


@pytest.fixture(scope="module")
def ton_nft_attribute():
    return TonNftAttribute(
        trait_type=TonNftAttributeTestBase.trait_type, value=TonNftAttributeTestBase.value
    )


class TonNftAttributeTestBase:
    trait_type = "color"
    value = "blue"


class TestTonNftAttributeWithoutRequest(TonNftAttributeTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {"trait_type": self.trait_type, "value": self.value}
        attribute = TonNftAttribute.de_json(json_dict, offline_bot)
        assert attribute.api_kwargs == {}
        assert attribute.trait_type == self.trait_type
        assert attribute.value == self.value

    def test_to_dict(self, ton_nft_attribute):
        assert ton_nft_attribute.to_dict() == {"trait_type": self.trait_type, "value": self.value}

    def test_equality(self, ton_nft_attribute):
        same = TonNftAttribute(self.trait_type, self.value)
        other_trait = TonNftAttribute("size", self.value)
        other_value = TonNftAttribute(self.trait_type, "green")
        user = User(1, "name", False)

        assert ton_nft_attribute == same
        assert hash(ton_nft_attribute) == hash(same)

        assert ton_nft_attribute != other_trait
        assert hash(ton_nft_attribute) != hash(other_trait)

        assert ton_nft_attribute != other_value
        assert hash(ton_nft_attribute) != hash(other_value)

        assert ton_nft_attribute != user
        assert hash(ton_nft_attribute) != hash(user)


@pytest.fixture(scope="module")
def ton_nft():
    return TonNft(
        address=TonNftTestBase.address,
        index=TonNftTestBase.index,
        name=TonNftTestBase.name,
        description=TonNftTestBase.description,
        collection_address=TonNftTestBase.collection_address,
        attributes=TonNftTestBase.attributes,
        gift=TonNftTestBase.gift,
    )


class TonNftTestBase:
    address = "nft"
    index = "18446744073709551616"
    name = "Cat"
    description = "A blue cat"
    collection_address = "cats"
    attributes = [TonNftAttribute("color", "blue")]
    sticker = Sticker("file", "unique", 10, 10, False, False, "regular")
    gift = UniqueGift(
        gift_id="gift",
        base_name="Cat",
        name="Cat-1",
        number=1,
        model=UniqueGiftModel("Model", sticker, 10),
        symbol=UniqueGiftSymbol("Symbol", sticker, 20),
        backdrop=UniqueGiftBackdrop("Backdrop", UniqueGiftBackdropColors(1, 2, 3, 4), 30),
    )


class TestTonNftWithoutRequest(TonNftTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "address": self.address,
            "index": self.index,
            "name": self.name,
            "description": self.description,
            "collection_address": self.collection_address,
            "attributes": [attribute.to_dict() for attribute in self.attributes],
            "gift": self.gift.to_dict(),
        }
        nft = TonNft.de_json(json_dict, offline_bot)
        assert nft.api_kwargs == {}
        assert nft.address == self.address
        assert nft.index == self.index
        assert nft.name == self.name
        assert nft.description == self.description
        assert nft.collection_address == self.collection_address
        assert nft.attributes == tuple(self.attributes)
        assert nft.attributes[0].get_bot() is offline_bot
        assert nft.gift == self.gift
        assert nft.gift.get_bot() is offline_bot

    def test_to_dict(self, ton_nft):
        assert ton_nft.to_dict() == {
            "address": self.address,
            "index": self.index,
            "name": self.name,
            "description": self.description,
            "collection_address": self.collection_address,
            "attributes": [attribute.to_dict() for attribute in self.attributes],
            "gift": self.gift.to_dict(),
        }

    def test_equality(self, ton_nft):
        same = TonNft(self.address, self.index, "New name", "New description")
        other = TonNft("other", self.index, self.name, self.description)
        gift = self.gift

        assert ton_nft == same
        assert hash(ton_nft) == hash(same)

        assert ton_nft != other
        assert hash(ton_nft) != hash(other)

        assert ton_nft != gift
        assert hash(ton_nft) != hash(gift)


@pytest.fixture(scope="module")
def ton_wallet_card_sticker():
    return TonWalletCardSticker(
        position=TonWalletCardStickerTestBase.position, nft=TonWalletCardStickerTestBase.nft
    )


class TonWalletCardStickerTestBase:
    position = AreaPosition(15.0, 25.0, 30.0, 40.0, 90.0, 2.5)
    nft = TonNft("nft", "1", "Cat", "A blue cat")


class TestTonWalletCardStickerWithoutRequest(TonWalletCardStickerTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "position": self.position.to_dict(),
            "nft": self.nft.to_dict(),
        }
        sticker = TonWalletCardSticker.de_json(json_dict, offline_bot)
        assert sticker.api_kwargs == {}
        assert sticker.position == self.position
        assert sticker.position.get_bot() is offline_bot
        assert sticker.nft == self.nft
        assert sticker.nft.get_bot() is offline_bot

    def test_to_dict(self, ton_wallet_card_sticker):
        assert ton_wallet_card_sticker.to_dict() == {
            "position": self.position.to_dict(),
            "nft": self.nft.to_dict(),
        }

    def test_equality(self, ton_wallet_card_sticker):
        same = TonWalletCardSticker(self.position, self.nft)
        moved = TonWalletCardSticker(AreaPosition(15, 25, 30, 40, 0, 2.5), self.nft)
        other = TonWalletCardSticker(self.position, TonNft("other", "2", "Dog", "A dog"))
        nft = self.nft

        assert ton_wallet_card_sticker == same
        assert hash(ton_wallet_card_sticker) == hash(same)

        assert ton_wallet_card_sticker != moved
        assert hash(ton_wallet_card_sticker) != hash(moved)

        assert ton_wallet_card_sticker != other
        assert hash(ton_wallet_card_sticker) != hash(other)

        assert ton_wallet_card_sticker != nft
        assert hash(ton_wallet_card_sticker) != hash(nft)


@pytest.fixture(scope="module")
def ton_wallet_card():
    return TonWalletCard(
        address=TonWalletCardTestBase.address,
        amount=TonWalletCardTestBase.amount,
        stickers=TonWalletCardTestBase.stickers,
        background_nft_address=TonWalletCardTestBase.background_nft_address,
    )


class TonWalletCardTestBase:
    address = "wallet"
    amount = "123456789012345678901"
    stickers = [
        TonWalletCardSticker(
            position=AreaPosition(15, 25, 30, 40, 90, 2.5),
            nft=TonNft("nft", "1", "Cat", "A blue cat"),
        )
    ]
    background_nft_address = stickers[0].nft.address


class TestTonWalletCardWithoutRequest(TonWalletCardTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "address": self.address,
            "amount": self.amount,
            "stickers": [sticker.to_dict() for sticker in self.stickers],
            "background_nft_address": self.background_nft_address,
        }
        card = TonWalletCard.de_json(json_dict, offline_bot)
        assert card.api_kwargs == {}
        assert card.address == self.address
        assert card.amount == self.amount
        assert card.stickers == tuple(self.stickers)
        assert card.stickers[0].get_bot() is offline_bot
        assert card.background_nft_address == self.background_nft_address

    def test_to_dict(self, ton_wallet_card):
        assert ton_wallet_card.to_dict() == {
            "address": self.address,
            "amount": self.amount,
            "stickers": [sticker.to_dict() for sticker in self.stickers],
            "background_nft_address": self.background_nft_address,
        }

    def test_equality(self, ton_wallet_card):
        same = TonWalletCard(self.address, "0", [])
        other = TonWalletCard("other", self.amount, self.stickers)
        sticker = self.stickers[0]

        assert ton_wallet_card == same
        assert hash(ton_wallet_card) == hash(same)

        assert ton_wallet_card != other
        assert hash(ton_wallet_card) != hash(other)

        assert ton_wallet_card != sticker
        assert hash(ton_wallet_card) != hash(sticker)


@pytest.fixture(scope="module")
def ton_wallet_transfer():
    return TonWalletTransfer(
        transaction_id=TonWalletTransferTestBase.transaction_id,
        peer_address=TonWalletTransferTestBase.peer_address,
        amount=TonWalletTransferTestBase.amount,
        comment=TonWalletTransferTestBase.comment,
    )


class TonWalletTransferTestBase:
    transaction_id = ""
    peer_address = "peer"
    amount = "-18446744073709551616"
    comment = "hi"


class TestTonWalletTransferWithoutRequest(TonWalletTransferTestBase):
    def test_de_json(self, offline_bot):
        json_dict = {
            "transaction_id": self.transaction_id,
            "peer_address": self.peer_address,
            "amount": self.amount,
            "comment": self.comment,
        }
        transfer = TonWalletTransfer.de_json(json_dict, offline_bot)
        assert transfer.api_kwargs == {}
        assert transfer.transaction_id == self.transaction_id
        assert transfer.peer_address == self.peer_address
        assert transfer.amount == self.amount
        assert transfer.comment == self.comment

    def test_to_dict(self, ton_wallet_transfer):
        assert ton_wallet_transfer.to_dict() == {
            "transaction_id": self.transaction_id,
            "peer_address": self.peer_address,
            "amount": self.amount,
            "comment": self.comment,
        }

    def test_equality(self, ton_wallet_transfer):
        same = TonWalletTransfer(self.transaction_id, self.peer_address, self.amount, self.comment)
        sent = TonWalletTransfer("tx", self.peer_address, self.amount, self.comment)
        user = User(1, "name", False)

        assert ton_wallet_transfer == same
        assert hash(ton_wallet_transfer) == hash(same)

        assert ton_wallet_transfer != sent
        assert hash(ton_wallet_transfer) != hash(sent)

        assert ton_wallet_transfer != user
        assert hash(ton_wallet_transfer) != hash(user)
