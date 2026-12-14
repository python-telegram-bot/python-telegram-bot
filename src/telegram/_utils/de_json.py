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
"""Helpers for building ``TelegramObject.de_json`` transformation plans.

Warning:
    Contents of this module are intended to be used internally by the library and *not* by the
    user. Changes to this module are not considered breaking changes and may not be documented in
    the changelog.
"""

import importlib
from collections.abc import Callable, Sequence
from functools import lru_cache
from types import UnionType
from typing import TYPE_CHECKING, TypeAlias, Union, cast, get_args, get_origin

if TYPE_CHECKING:
    from telegram import Bot
    from telegram._telegramobject import TelegramObject

DeJsonValueTransformer: TypeAlias = Callable[[object, "Bot | None"], object]


@lru_cache(maxsize=1)
def get_telegram_namespace() -> dict[str, object]:
    """Return the live package namespace used to resolve forward references."""
    return vars(importlib.import_module("telegram"))


def resolve_annotation(
    annotation: object,
    constructor_globals: dict[str, object],
    telegram_namespace: dict[str, object],
) -> object:
    """Resolve a string annotation when all of its names exist at runtime."""
    if not isinstance(annotation, str):
        return annotation

    try:
        return eval(  # pylint: disable=eval-used  # noqa: S307
            annotation,
            constructor_globals,
            telegram_namespace,
        )
    except NameError:
        # Some outgoing-only types are imported under TYPE_CHECKING. They do not describe fields
        # that de_json transforms, so an unresolved annotation can safely stay unchanged.
        return annotation


def unwrap_optional(annotation: object) -> object:
    """Return a Union without its ``None`` member.

    Note: if only one memeber is left after removing the ``None``, the return value is equivalnt to
        that of the member direclty.
        >>> Union[int] is int # True
    """
    if get_origin(annotation) not in (Union, UnionType):
        return annotation

    return Union[  # noqa: UP007
        tuple(
            member
            for member in get_args(annotation)
            if member is not type(None)  # pylint: disable=unidiomatic-typecheck
        )
    ]


def build_sequence_transformer(
    item_annotation: object,
    constructor_globals: dict[str, object],
    telegram_namespace: dict[str, object],
    telegram_object_base_class: type["TelegramObject"],
) -> DeJsonValueTransformer | None:
    """Build the value transformer for one level of a JSON array annotation."""
    resolved_item_annotation = resolve_annotation(
        item_annotation,
        constructor_globals,
        telegram_namespace,
    )
    item_origin = get_origin(resolved_item_annotation)

    if item_origin is Sequence:
        nested_item_annotations = get_args(resolved_item_annotation)
        if not nested_item_annotations:
            return None

        nested_item_transformer = build_sequence_transformer(
            nested_item_annotations[0],
            constructor_globals,
            telegram_namespace,
            telegram_object_base_class,
        )
        if nested_item_transformer is None:
            return None
        item_transformer = cast("DeJsonValueTransformer", nested_item_transformer)

        def transform_nested_sequence(
            raw_value: object,
            bot: "Bot | None",
            item_transformer: DeJsonValueTransformer = item_transformer,
        ) -> object:
            if not isinstance(raw_value, list):
                return raw_value
            return [item_transformer(item, bot) for item in raw_value]

        return transform_nested_sequence

    if isinstance(resolved_item_annotation, type) and issubclass(
        resolved_item_annotation, telegram_object_base_class
    ):
        telegram_object_class = cast("type[TelegramObject]", resolved_item_annotation)

        def transform_object_sequence(
            raw_value: object,
            bot: "Bot | None",
            target_class: "type[TelegramObject]" = telegram_object_class,
        ) -> object:
            if not isinstance(raw_value, list):
                return raw_value
            return target_class.de_list(raw_value, bot)

        return transform_object_sequence

    union_transformer = build_union_transformer(
        resolved_item_annotation, telegram_object_base_class
    )
    if union_transformer is not None:

        def transform_union_sequence(
            raw_value: object,
            bot: "Bot | None",
            item_transformer: DeJsonValueTransformer = union_transformer,
        ) -> object:
            if not isinstance(raw_value, list):
                return raw_value
            return [item_transformer(item, bot) for item in raw_value]

        return transform_union_sequence

    return None


def build_union_transformer(
    annotation: object,
    telegram_object_base_class: type["TelegramObject"],
) -> DeJsonValueTransformer | None:
    """Build the value transformer for a union of plain values, arrays and exactly one
    :class:`telegram.TelegramObject` subclass, e.g. ``str | RichText | Sequence[...]``.

    Dicts are converted with the subclass' ``de_json``, lists are converted item by item with the
    same rules and returned as tuples, and all other values are kept as they are.
    """
    if get_origin(annotation) not in (Union, UnionType):
        return None
    # Without an array member this is a plain "value or object" union, such as
    # ``str | InputFile | PhotoSize`` for input media. Those are not converted.
    if not any(get_origin(member) is Sequence for member in get_args(annotation)):
        return None

    telegram_object_classes = [
        member
        for member in get_args(annotation)
        if isinstance(member, type) and issubclass(member, telegram_object_base_class)
    ]
    # The items of the array member are assumed to be of the same union, as for RichText.
    if len(telegram_object_classes) != 1:
        return None
    target_class = cast("type[TelegramObject]", telegram_object_classes[0])

    def transform_union(raw_value: object, bot: "Bot | None") -> object:
        if isinstance(raw_value, dict):
            return target_class.de_json(raw_value, bot)
        if isinstance(raw_value, list):
            return tuple(transform_union(item, bot) for item in raw_value)
        return raw_value

    return transform_union
