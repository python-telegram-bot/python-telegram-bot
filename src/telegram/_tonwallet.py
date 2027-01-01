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
"""This module contains objects related to TON wallets."""

from telegram._areaposition import AreaPosition
from telegram._telegramobject import TelegramObject
from telegram._uniquegift import UniqueGift
from telegram._utils.argumentparsing import parse_sequence_arg
from telegram._utils.dataclass import tg_dataclass, tg_field


@tg_dataclass()
class TonNftAttribute(TelegramObject):
    """This object represents an attribute of an NFT in the TON blockchain.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`trait_type` and :attr:`value` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        trait_type (:obj:`str`): Trait type of the attribute.
        value (:obj:`str`): Value of the attribute.
    """

    trait_type: str = tg_field(compare=True)
    value: str = tg_field(compare=True)


@tg_dataclass()
class TonNft(TelegramObject):
    """This object represents an NFT in the TON blockchain.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`address` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        address (:obj:`str`): Address of the NFT.
        index (:obj:`str`): Index of the NFT among all NFTs from the collection as a decimal
            number.
        name (:obj:`str`): Name of the NFT.
        description (:obj:`str`): Description of the NFT.
        collection_address (:obj:`str`, optional): Address of the collection to which the NFT
            belongs; omitted if unknown.
        attributes (Sequence[:class:`telegram.TonNftAttribute`], optional): Attributes of the NFT.
        gift (:class:`telegram.UniqueGift`, optional): The unique gift corresponding to the NFT.
    """

    address: str = tg_field(compare=True)
    index: str = tg_field()
    name: str = tg_field()
    description: str = tg_field()
    collection_address: str | None = tg_field(default=None)
    attributes: tuple[TonNftAttribute, ...] = tg_field(default=None, converter=parse_sequence_arg)
    gift: UniqueGift | None = tg_field(default=None)


@tg_dataclass()
class TonWalletCardSticker(TelegramObject):
    """This object describes a sticker on a TON wallet card.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`position` and :attr:`nft` are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        position (:class:`telegram.AreaPosition`): Position of the sticker on the card.
        nft (:class:`telegram.TonNft`): The NFT shown as the sticker.
    """

    position: AreaPosition = tg_field(compare=True)
    nft: TonNft = tg_field(compare=True)


@tg_dataclass()
class TonWalletCard(TelegramObject):
    """This object describes a TON wallet card, which is shown on the profile page of a user to
    everyone.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if their :attr:`address` is equal.

    .. versionadded:: NEXT.VERSION

    Args:
        address (:obj:`str`): Address of the wallet.
        amount (:obj:`str`): Balance of the wallet, in the smallest units of the cryptocurrency, as
            a decimal number.
        stickers (Sequence[:class:`telegram.TonWalletCardSticker`]): Stickers placed on the card.
        background_nft_address (:obj:`str`, optional): Address of the NFT of one of the stickers,
            whose colors must be used for the card background; omitted if the default background
            must be used.
    """

    address: str = tg_field(compare=True)
    amount: str = tg_field()
    stickers: tuple[TonWalletCardSticker, ...] = tg_field(converter=parse_sequence_arg)
    background_nft_address: str | None = tg_field(default=None)


@tg_dataclass()
class TonWalletTransfer(TelegramObject):
    """Describes a service message about a transfer with a TON wallet.

    Objects of this class are comparable in terms of equality. Two objects of this class are
    considered equal if all their attributes are equal.

    .. versionadded:: NEXT.VERSION

    Args:
        transaction_id (:obj:`str`): Unique identifier of the transaction; may be empty if the
            transfer hasn't been sent yet.
        peer_address (:obj:`str`): Address of the transfer peer in the TON blockchain.
        amount (:obj:`str`): The amount of transferred cryptocurrency, in the smallest units of the
            cryptocurrency, as a decimal number; negative for outgoing transfers.
        comment (:obj:`str`, optional): Comment added to the transfer; omitted if the comment is
            encrypted.
    """

    transaction_id: str = tg_field(compare=True)
    peer_address: str = tg_field(compare=True)
    amount: str = tg_field(compare=True)
    comment: str | None = tg_field(compare=True, default=None)
