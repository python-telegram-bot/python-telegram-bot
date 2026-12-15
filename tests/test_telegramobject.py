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
import dataclasses
import datetime as dtm
import inspect
import pickle
import sys
from collections.abc import Sequence
from copy import deepcopy
from pathlib import Path
from types import MappingProxyType
from typing import Any

import pytest

from telegram import (
    Bot,
    BotCommand,
    Chat,
    Message,
    MessageOrigin,
    MessageOriginUser,
    PhotoSize,
    TelegramObject,
    User,
)
from telegram._files.inputmedia import InputMedia
from telegram._passport.passportelementerrors import PassportElementError
from telegram._utils.dataclass import tg_dataclass, tg_field
from telegram._utils.defaultvalue import DEFAULT_FALSE, DEFAULT_NONE, DefaultValue
from telegram._utils.types import ODVInput
from telegram.ext import PicklePersistence
from tests.auxil.files import data_file
from tests.conftest import unfrozen


def all_subclasses(cls):
    # Gets all subclasses of the specified object, recursively. from
    # https://stackoverflow.com/a/3862957/9706202
    # also includes the class itself
    classes = (
        set(cls.__subclasses__())
        .union([s for c in cls.__subclasses__() for s in all_subclasses(c)])
        .union({cls})
    )

    # dataclass(slots=True) creates a replacemnt class, both are present in __subclasses__()
    # We keep the replacement, i.e. the one its module exposes
    return [c for c in classes if getattr(sys.modules[c.__module__], c.__name__, None) is c]


TO_SUBCLASSES = sorted(all_subclasses(TelegramObject), key=lambda cls: cls.__name__)


@tg_dataclass()
class _DeJsonTestObject(TelegramObject):
    """Small subclass."""

    value: int = tg_field()


class TestDeJsonWithoutRequest:
    def test_timestamp_is_converted_to_datetime(self):

        @tg_dataclass()
        class TimestampedObject(TelegramObject):
            created_at: dtm.datetime = tg_field()

        telegram_object = TimestampedObject.de_json({"created_at": 1_700_000_000})

        assert telegram_object.created_at == dtm.datetime(2023, 11, 14, 22, 13, 20, tzinfo=dtm.UTC)

    def test_nested_object_is_deserialized_and_receives_bot(self, offline_bot):

        @tg_dataclass()
        class Container(TelegramObject):
            child: _DeJsonTestObject = tg_field()

        container = Container.de_json({"child": {"value": 1}}, bot=offline_bot)

        assert isinstance(container.child, _DeJsonTestObject)
        assert container.child.value == 1
        assert container.child.get_bot() is offline_bot

    def test_sequence_of_objects_is_deserialized(self):

        @tg_dataclass()
        class Container(TelegramObject):
            def to_tuple(v: Sequence[_DeJsonTestObject]):
                return tuple(v)

            children: tuple[_DeJsonTestObject, ...] = tg_field(converter=to_tuple)

        container = Container.de_json({"children": [{"value": 1}, {"value": 2}]})

        assert [child.value for child in container.children] == [1, 2]
        assert all(isinstance(child, _DeJsonTestObject) for child in container.children)

    def test_nested_sequences_of_objects_are_deserialized(self):

        @tg_dataclass()
        class Container(TelegramObject):
            def to_tuple(v: Sequence[Sequence[_DeJsonTestObject]]):
                return tuple(tuple(v_i) for v_i in v)

            rows: tuple[tuple[_DeJsonTestObject, ...], ...] = tg_field(converter=to_tuple)

        container = Container.de_json({"rows": [[{"value": 1}], [{"value": 2}, {"value": 3}]]})

        assert [[item.value for item in row] for row in container.rows] == [[1], [2, 3]]

    def test_unparameterized_sequence_is_left_unchanged(self):

        @tg_dataclass()
        class Container(TelegramObject):
            values: Sequence = tg_field()

        values = [1, 2]

        assert Container.de_json({"values": values}).values is values

    def test_none_is_not_deserialized_as_nested_object(self):

        @tg_dataclass()
        class Container(TelegramObject):
            child: _DeJsonTestObject | None = tg_field()

        assert Container.de_json({"child": None}).child is None

    def test_non_list_sequence_is_not_retransformed(self):

        @tg_dataclass()
        class Container(TelegramObject):
            def to_tuple(v: Sequence[_DeJsonTestObject]):
                return tuple(v)

            children: tuple[_DeJsonTestObject, ...] = tg_field(converter=to_tuple)

        prepared_child = _DeJsonTestObject(value=1)
        container = Container.de_json({"children": (prepared_child,)})

        assert container.children[0] is prepared_child

    def test_from_is_renamed_without_mutating_input(self):

        @tg_dataclass()
        class Container(TelegramObject):
            from_user: _DeJsonTestObject = tg_field()

        api_response = {"from": {"value": 1}}

        container = Container.de_json(api_response)

        assert container.from_user.value == 1
        assert api_response == {"from": {"value": 1}}

    def test_subclass_without_constructor_inherits_parent_plan(self):

        @tg_dataclass()
        class Parent(TelegramObject):
            child: _DeJsonTestObject = tg_field()

        @tg_dataclass()
        class FirstChild(Parent):
            pass

        @tg_dataclass()
        class SecondChild(Parent):
            pass

        first_child = FirstChild.de_json({"child": {"value": 1}})
        second_child = SecondChild.de_json({"child": {"value": 2}})

        assert isinstance(first_child.child, _DeJsonTestObject)
        assert first_child.child.value == 1
        assert isinstance(second_child.child, _DeJsonTestObject)
        assert second_child.child.value == 2

    def test_removed_field_is_preserved_in_api_kwargs(self):

        @tg_dataclass()
        class ObjectWithRemovedField(TelegramObject):
            __REMOVED_API_FIELDS__ = frozenset({"removed_field"})
            current_field: int = tg_field()

        telegram_object = ObjectWithRemovedField.de_json({"current_field": 1, "removed_field": 2})

        assert telegram_object.current_field == 1
        assert telegram_object.api_kwargs == {"removed_field": 2}

    def test_unknown_field_is_preserved_in_api_kwargs(self):
        user = User.de_json(
            {
                "id": 1,
                "is_bot": False,
                "first_name": "Ada",
                "future_field": "future value",
            }
        )

        assert user.api_kwargs == {"future_field": "future value"}

    def test_unknown_field_does_not_replace_constructor_default(self):

        @tg_dataclass()
        class ObjectWithDefault(TelegramObject):
            required_field: int = tg_field()
            defaulted_field: str = tg_field(default="constructor default")

        telegram_object = ObjectWithDefault.de_json({"required_field": 1, "future_field": 2})

        assert telegram_object.defaulted_field == "constructor default"
        assert telegram_object.api_kwargs == {"future_field": 2}

    def test_missing_required_scalar_defaults_to_none(self):

        @tg_dataclass()
        class ObjectWithRequiredField(TelegramObject):
            required_field: int = tg_field()

        telegram_object = ObjectWithRequiredField.de_json({})

        assert telegram_object.required_field is None

    def test_missing_required_sequence_defaults_to_empty_tuple(self):

        @tg_dataclass()
        class ObjectWithRequiredSequence(TelegramObject):
            def to_tuple(v: Sequence[int]):
                return tuple(v)

            required_values: tuple[int, ...] = tg_field(converter=to_tuple)

        telegram_object = ObjectWithRequiredSequence.de_json({})

        assert telegram_object.required_values == ()

    def test_known_type_dispatches_to_subclass(self):
        origin = MessageOrigin.de_json(
            {
                "type": "user",
                "date": 1_700_000_000,
                "sender_user": {"id": 1, "is_bot": False, "first_name": "Ada"},
            }
        )

        assert isinstance(origin, MessageOriginUser)
        assert origin.sender_user.id == 1

    def test_unknown_type_stays_on_base_class(self):
        origin = MessageOrigin.de_json(
            {"type": "future_origin", "date": 1_700_000_000, "future_field": 1}
        )

        assert type(origin) is MessageOrigin
        assert origin.type == "future_origin"
        assert origin.api_kwargs == {"future_field": 1}

    def test_de_list_returns_deserialized_tuple(self):
        telegram_objects = _DeJsonTestObject.de_list([{"value": 1}, {"value": 2}])

        assert isinstance(telegram_objects, tuple)
        assert [telegram_object.value for telegram_object in telegram_objects] == [1, 2]


class TestTelegramObject:
    @tg_dataclass()
    class Sub(TelegramObject):
        _private: Any = tg_field(alias="private")
        normal: Any = tg_field()
        _bot: Any = tg_field(alias="b")

    @dataclasses.dataclass(frozen=True, repr=False, eq=False)
    class ChangingTO(TelegramObject):
        # Don't use in any tests, this is just for testing the pickle behaviour and
        # uses standard unsloted `@dataclass` so that its __dict__ can be altered during the
        # test procedure
        pass

    def test_to_json(self, monkeypatch):

        @tg_dataclass()
        class Subclass(TelegramObject):
            arg: str = tg_field(default="arg", init=False)
            arg2: list[str] = tg_field(default_factory=lambda: ["arg2", "arg2"], init=False)
            arg3: dict[str, str] = tg_field(default_factory=lambda: {"arg3": "arg3"}, init=False)
            empty_tuple: tuple[Any, ...] = tg_field(default_factory=tuple, init=False)

        json = Subclass().to_json()
        # Order isn't guarantied
        assert '"arg": "arg"' in json
        assert '"arg2": ["arg2", "arg2"]' in json
        assert '"arg3": {"arg3": "arg3"}' in json
        assert "empty_tuple" not in json

        # Now make sure that it doesn't work with not json stuff and that it fails loudly
        # Tuples aren't allowed as keys in json
        d = {("str", "str"): "str"}

        monkeypatch.setattr("telegram.TelegramObject.to_dict", lambda _: d)
        with pytest.raises(TypeError):
            TelegramObject().to_json()

    def test_de_json_api_kwargs(self, bot):
        to = TelegramObject.de_json(data={"foo": "bar"}, bot=bot)
        assert to.api_kwargs == {"foo": "bar"}
        assert to.get_bot() is bot

    def test_de_json_optional_bot(self):
        to = TelegramObject.de_json(data={})
        with pytest.raises(RuntimeError, match="no bot associated with it"):
            to.get_bot()

    def test_de_list(self, bot):

        @tg_dataclass()
        class SubClass(TelegramObject):
            arg: int = tg_field(compare=True)

        assert SubClass.de_list([{"arg": 1}, {"arg": 2}], bot) == (
            SubClass(1),
            SubClass(2),
        )

    def test_api_kwargs_read_only(self):
        tg_object = TelegramObject(api_kwargs={"foo": "bar"})
        assert isinstance(tg_object.api_kwargs, MappingProxyType)
        with pytest.raises(TypeError):
            tg_object.api_kwargs["foo"] = "baz"
        with pytest.raises(dataclasses.FrozenInstanceError):
            tg_object.api_kwargs = {"foo": "baz"}

    # tags: deprecated next.version
    # no subclasses other that bot will have their own init
    @pytest.mark.parametrize("cls", TO_SUBCLASSES, ids=[cls.__name__ for cls in TO_SUBCLASSES])
    def test_subclasses_have_api_kwargs(self, cls):
        """Checks that all subclasses of TelegramObject have an api_kwargs argument that is
        kw-only. Also, tries to check that this argument is passed to super - by checking that
        the `__init__` contains `api_kwargs=api_kwargs`
        """
        if issubclass(cls, Bot):
            # Bot doesn't have api_kwargs, because it's not defined by TG
            return

        # only relevant for subclasses that have their own init
        if inspect.getsourcefile(cls.__init__) != inspect.getsourcefile(cls):
            return

        # Ignore classes in the test directory
        source_file = Path(inspect.getsourcefile(cls))
        parents = source_file.parents
        is_test_file = Path(__file__).parent.resolve() in parents
        if is_test_file:
            return

        # check the signature first
        signature = inspect.signature(cls)
        assert signature.parameters.get("api_kwargs").kind == inspect.Parameter.KEYWORD_ONLY

        # Now check for `api_kwargs=api_kwargs` in the source code of `__init__`
        if cls is TelegramObject:
            # TelegramObject doesn't have a super class
            return
        assert "api_kwargs=api_kwargs" in inspect.getsource(cls.__init__), (
            f"{cls.__name__} doesn't seem to pass `api_kwargs` to `super().__init__`"
        )

    @pytest.mark.parametrize("cls", TO_SUBCLASSES, ids=[cls.__name__ for cls in TO_SUBCLASSES])
    def test_subclasses_call_super_post_init(self, cls):
        """Checks that subclasses with their own `__post_init__` call
        `super(<cls>, self).__post_init__()`
        """
        if cls is TelegramObject:
            return

        # only relevant for subclasses that have their own __post_init__
        if inspect.getsourcefile(cls.__post_init__) != inspect.getsourcefile(
            cls
        ) or "__post_init__" not in vars(cls):
            return

        # Ignore classes in the test directory
        source_file = Path(inspect.getsourcefile(cls))
        parents = source_file.parents
        is_test_file = Path(__file__).parent.resolve() in parents
        if is_test_file:
            return

        # Now check for the super call in the source code of `__post_init__`
        assert f"super({cls.__name__}, self).__post_init__(" in inspect.getsource(
            cls.__post_init__
        ), f"{cls.__name__} doesn't call `super.({cls.__name__}, self)__post_init__`"

    def test_de_json_arbitrary_exceptions(self, bot):

        @tg_dataclass()
        class SubClass(TelegramObject):
            def __init__(self, **kwargs):
                super(SubClass, self).__init__(**kwargs)
                raise TypeError("This is a test")

        with pytest.raises(TypeError, match="This is a test"):
            SubClass.de_json({}, bot)

    def test_to_dict_private_attribute(self):
        @tg_dataclass()
        class TelegramObjectSubclass(TelegramObject):
            a: int = tg_field(default=1, init=False)
            _b: int = tg_field(default=2, init=False)

        subclass_instance = TelegramObjectSubclass()
        assert subclass_instance.to_dict() == {"a": 1}

    def test_to_dict_api_kwargs(self):
        to = TelegramObject(api_kwargs={"foo": "bar"})
        assert to.to_dict() == {"foo": "bar"}

    def test_to_dict_missing_attribute(self):
        message = Message(1, dtm.datetime.now(), Chat(1, "private"), from_user=User(1, "", False))
        with unfrozen(message):
            del message.chat

        message_dict = message.to_dict()
        assert "chat" not in message_dict

        message_dict = message.to_dict(recursive=False)
        assert message_dict["chat"] is None

    def test_to_dict_recursion(self):
        @tg_dataclass()
        class Recursive(TelegramObject):
            recursive: str = tg_field(default="recursive", init=False)

        @dataclasses.dataclass(frozen=True, slots=False, repr=False, eq=False)
        class SubClass(TelegramObject):
            """This class doesn't have `__slots__`, so has `__dict__` instead."""

            # default_factory to store the attribute in inst.__dict__, not on the class
            subclass: Recursive = dataclasses.field(default_factory=Recursive, init=False)

        to = SubClass()
        to_dict_no_recurse = to.to_dict(recursive=False)
        assert to_dict_no_recurse
        assert isinstance(to_dict_no_recurse["subclass"], Recursive)
        to_dict_recurse = to.to_dict(recursive=True)
        assert to_dict_recurse
        assert isinstance(to_dict_recurse["subclass"], dict)
        assert to_dict_recurse["subclass"]["recursive"] == "recursive"

    def test_to_dict_default_value(self):

        @tg_dataclass()
        class SubClass(TelegramObject):
            default_none: ODVInput[Any] = tg_field(default=DEFAULT_NONE, init=False)
            default_false: ODVInput[bool] = tg_field(default=DEFAULT_FALSE, init=False)

        to = SubClass()
        to_dict = to.to_dict()
        assert "default_none" not in to_dict
        assert to_dict["default_false"] is False

    def test_comparison(self):
        @tg_dataclass()
        class EmptyTGO(TelegramObject):
            pass

        assert EmptyTGO() == EmptyTGO()

        @tg_dataclass()
        class ExcludedFieldTGO(TelegramObject):
            attribute: str = tg_field(compare=False)

        assert ExcludedFieldTGO("attr") == ExcludedFieldTGO("not attr")

        @tg_dataclass()
        class ComparedFieldTGO(TelegramObject):
            attribute: str = tg_field(compare=True)

        assert ComparedFieldTGO("foo") == ComparedFieldTGO("foo")
        assert ComparedFieldTGO("foo") != ComparedFieldTGO("not foo")

    def test_hash_without_comparison_fields(self):
        @tg_dataclass()
        class TGO(TelegramObject):
            arg: str = tg_field(compare=False)

        a = TGO("first")
        b = TGO("second")
        assert a == b
        assert hash(a) == hash(b)
        assert len({a, b}) == 1
        assert {a: "value"}[b] == "value"

    def test_hash_with_comparison_fields_uses_field_values(self, recwarn):
        @tg_dataclass()
        class TGO(TelegramObject):
            arg: str = tg_field(compare=True)

        a = TGO("test")
        b = TGO("test")
        assert a == b

        ab_set = {a, b}
        assert len(ab_set) == 1

        ab_dict = {
            a: 1,
            b: 2,
        }
        assert ab_dict[a] == 2
        assert ab_dict[b] == 2
        assert len(ab_dict) == 1

        c = TGO("not test")

        ac_set = {a, c}
        assert len(ac_set) == 2

        ac_dict = {
            a: 1,
            c: 3,
        }
        assert ac_dict[a] == 1
        assert ac_dict[c] == 3
        assert len(ac_dict) == 2

    def test_bot_instance_none(self):
        tg_object = TelegramObject()
        with pytest.raises(RuntimeError):
            tg_object.get_bot()

    @pytest.mark.parametrize("bot_inst", ["bot", None])
    def test_bot_instance_states(self, bot_inst):
        tg_object = TelegramObject()
        tg_object.set_bot("bot" if bot_inst == "bot" else bot_inst)
        if bot_inst == "bot":
            assert tg_object.get_bot() == "bot"
        elif bot_inst is None:
            with pytest.raises(RuntimeError):
                tg_object.get_bot()

    def test_subscription(self):
        # We test with Message because that gives us everything we want to test - easier than
        # implementing a custom subclass just for this test
        chat = Chat(2, Chat.PRIVATE)
        user = User(3, "first_name", False)
        message = Message(1, None, chat=chat, from_user=user, text="foobar")
        assert message["text"] == "foobar"
        assert message["chat"] is chat
        assert message["chat_id"] == 2
        assert message["from"] is user
        assert message["from_user"] is user
        with pytest.raises(KeyError, match="Message don't have an attribute called `no_key`"):
            message["no_key"]

    def test_pickle(self, bot):
        chat = Chat(2, Chat.PRIVATE)
        user = User(3, "first_name", False)
        date = dtm.datetime.now()
        photo = PhotoSize("file_id", "unique", 21, 21)
        photo.set_bot(bot)
        msg = Message(
            1,
            date,
            chat,
            from_user=user,
            text="foobar",
            photo=[photo],
            animation=DEFAULT_NONE,
            api_kwargs={"api": "kwargs"},
        )
        msg.set_bot(bot)

        # Test pickling of TGObjects, we choose Message since it's contains the most subclasses.
        assert msg.get_bot()
        unpickled = pickle.loads(pickle.dumps(msg))

        with pytest.raises(RuntimeError):
            unpickled.get_bot()  # There should be no bot when we pickle TGObjects

        assert unpickled.chat == chat, f"{unpickled.chat._id_attrs} != {chat._id_attrs}"
        assert unpickled.from_user == user
        assert unpickled.date == date, f"{unpickled.date} != {date}"
        assert unpickled.photo[0] == photo
        assert isinstance(unpickled.animation, DefaultValue)
        assert unpickled.animation.value is None
        assert isinstance(unpickled.api_kwargs, MappingProxyType)
        assert unpickled.api_kwargs == {"api": "kwargs"}

    def test_pickle_apply_api_kwargs(self):
        """Makes sure that when a class gets new attributes, the api_kwargs are moved to the
        new attributes on unpickling."""
        obj = self.ChangingTO(api_kwargs={"foo": "bar"})
        pickled = pickle.dumps(obj)

        self.ChangingTO.foo = None
        obj = pickle.loads(pickled)

        assert obj.foo == "bar"
        assert obj.api_kwargs == {}

    def test_pickle_apply_api_kwargs_new_slotted_attribute(self):
        """Same as above, but for a real (slotted) Telegram type that gains a new attribute.
        The attribute is not part of the pickled state, so the unpickled object doesn't have it
        set at all. The value from api_kwargs should still be moved to it."""
        # The code below uses exec statements to simulate library changes, see
        # test_pickle_handle_properties
        v1 = """
@tg_dataclass()
class PickleNewAttributeTest(TelegramObject):
    old_attr: Any = tg_field(default=None)
"""
        exec(v1, globals(), None)
        old = PickleNewAttributeTest("old", api_kwargs={"new_attr": 1})  # noqa: F821
        pickled = pickle.dumps(old)

        # After PTB adds `new_attr` for a new Bot API version:
        v2 = """
@tg_dataclass()
class PickleNewAttributeTest(TelegramObject):
    old_attr: Any = tg_field(default=None)
    new_attr: Any = tg_field(default=None)
"""
        exec(v2, globals(), None)
        new = pickle.loads(pickled)

        assert new.old_attr == "old"
        assert new.new_attr == 1
        assert new.api_kwargs == {}
        assert new.to_dict() == {"old_attr": "old", "new_attr": 1}

    async def test_pickle_backwards_compatibility(self):
        """Test when newer versions of the library remove or add attributes from classes (which
        the old pickled versions still/don't have).
        """
        # We use a modified version of the 20.0a5 Chat class, which
        # * has an `all_members_are_admins` attribute,
        # * a non-empty `api_kwargs` dict
        # * does not have the `is_forum` attribute
        # This specific version was pickled
        # using PicklePersistence.update_chat_data and that's what we use here to test if
        # * the (now) removed attribute `all_members_are_admins` was added to api_kwargs
        # * the (now) added attribute `is_forum` does not affect the unpickling
        pp = PicklePersistence(data_file("20a5_modified_chat.pickle"))
        chat = (await pp.get_chat_data())[1]
        assert chat.id == 1
        assert chat.type == Chat.PRIVATE
        api_kwargs_expected = {
            "all_members_are_administrators": True,
            "something": "Manually inserted",
        }
        # There are older attrs in Chat's api_kwargs which are present but we don't care about them
        for k, v in api_kwargs_expected.items():
            assert chat.api_kwargs[k] == v

        with pytest.raises(AttributeError):
            # removed attribute should not be available as attribute, only though api_kwargs
            chat.all_members_are_administrators
        with pytest.raises(AttributeError):
            # New attribute should not be available either as is always the case for pickle
            chat.is_forum

        # Ensure that loading objects that were pickled before attributes were made immutable
        # are still mutable
        chat._set("id", 7)
        assert chat.id == 7

    def test_pickle_handle_properties(self):
        # Very hard to properly test, can't use a pickle file since newer versions of the library
        # will stop having the property.
        # The code below uses exec statements to simulate library changes. There is no other way
        # to test this.
        # Original class:
        v1 = """
@tg_dataclass()
class PicklePropertyTest(TelegramObject):
    forward_from: Any = tg_field(default=None)
    forward_date: Any = tg_field(default=None)
    to_be_removed: Any = tg_field(init=False, default="to_be_removed")
"""
        exec(v1, globals(), None)
        old = PicklePropertyTest("old_val", "date", api_kwargs={"new_attr": 1})  # noqa: F821
        pickled_v1 = pickle.dumps(old)

        # After some API changes:
        v2 = """
@tg_dataclass()
class PicklePropertyTest(TelegramObject):
    _forward_from: Any = tg_field(default=None, alias="forward_from")
    _date: Any = tg_field(default=None, alias="f_date")
    _new_attr: Any = tg_field(default=None, alias="new_attr")
    @property
    def forward_from(self):
        return self._forward_from
    @property
    def forward_date(self):
        return self.f_date
    @property
    def new_attr(self):
        return self._new_attr
        """
        exec(v2, globals(), None)
        v2_unpickle = pickle.loads(pickled_v1)
        assert v2_unpickle.forward_from == "old_val" == v2_unpickle._forward_from
        with pytest.raises(AttributeError):
            # New attribute should not be available either as is always the case for pickle
            v2_unpickle.forward_date
        assert v2_unpickle.new_attr == 1 == v2_unpickle._new_attr
        assert not hasattr(v2_unpickle, "to_be_removed")
        assert v2_unpickle.api_kwargs == {"to_be_removed": "to_be_removed"}
        pickled_v2 = pickle.dumps(v2_unpickle)

        # After PTB removes the property and the attribute:
        v3 = """
@tg_dataclass()
class PicklePropertyTest(TelegramObject):
    pass
"""
        exec(v3, globals(), None)
        v3_unpickle = pickle.loads(pickled_v2)
        assert v3_unpickle.api_kwargs == {"to_be_removed": "to_be_removed"}
        assert not hasattr(v3_unpickle, "_forward_from")
        assert not hasattr(v3_unpickle, "_new_attr")

    def test_deepcopy_telegram_obj(self, bot):
        chat = Chat(2, Chat.PRIVATE)
        user = User(3, "first_name", False)
        date = dtm.datetime.now()
        photo = PhotoSize("file_id", "unique", 21, 21)
        photo.set_bot(bot)
        msg = Message(
            1, date, chat, from_user=user, text="foobar", photo=[photo], api_kwargs={"foo": "bar"}
        )
        msg.set_bot(bot)

        new_msg = deepcopy(msg)

        assert new_msg == msg
        assert new_msg is not msg

        # The same bot should be present when deepcopying.
        assert new_msg.get_bot() == bot
        assert new_msg.get_bot() is bot

        assert new_msg.date == date
        assert new_msg.date is not date
        assert new_msg.chat == chat
        assert new_msg.chat is not chat
        assert new_msg.from_user == user
        assert new_msg.from_user is not user
        assert new_msg.photo[0] == photo
        assert new_msg.photo[0] is not photo
        assert new_msg.api_kwargs == {"foo": "bar"}
        assert new_msg.api_kwargs is not msg.api_kwargs

    def test_deepcopy_subclass_telegram_obj(self, bot):
        s = self.Sub(private="private", normal="normal", b=bot)
        d = deepcopy(s)
        assert d is not s
        assert d._private == s._private  # Can't test for identity since two equal strings is True
        assert d._bot == s._bot
        assert d._bot is s._bot
        assert d.normal == s.normal

    def test_string_representation(self):

        @tg_dataclass()
        class TGO(TelegramObject):
            string_attr: str = tg_field(default="string")
            int_attr: int = tg_field(default=42)
            to_attr: BotCommand = tg_field(default=BotCommand("command", "description"))
            list_attr: list[BotCommand] = tg_field(
                default_factory=lambda: [
                    BotCommand("command_1", "description_1"),
                    BotCommand("command_2", "description_2"),
                ]
            )
            dict_attr: dict[BotCommand, BotCommand] = tg_field(
                default_factory=lambda: {
                    BotCommand("command_1", "description_1"): BotCommand(
                        "command_2", "description_2"
                    )
                }
            )
            empty_tuple_attrs: tuple[Any, ...] = tg_field(default_factory=tuple)
            empty_str_attribute: str = tg_field(default="")
            # Should not be included in string representation
            none_attr: Any = tg_field(default=None)

        expected_without_api_kwargs = (
            "TGO(dict_attr={BotCommand(command='command_1', description='description_1'): "
            "BotCommand(command='command_2', description='description_2')}, int_attr=42, "
            "list_attr=[BotCommand(command='command_1', description='description_1'), "
            "BotCommand(command='command_2', description='description_2')], "
            "string_attr='string', to_attr=BotCommand(command='command', "
            "description='description'))"
        )
        assert str(TGO()) == expected_without_api_kwargs
        assert repr(TGO()) == expected_without_api_kwargs

        expected_with_api_kwargs = (
            "TGO(api_kwargs={'foo': 'bar'}, dict_attr={BotCommand(command='command_1', "
            "description='description_1'): BotCommand(command='command_2', "
            "description='description_2')}, int_attr=42, "
            "list_attr=[BotCommand(command='command_1', description='description_1'), "
            "BotCommand(command='command_2', description='description_2')], "
            "string_attr='string', to_attr=BotCommand(command='command', "
            "description='description'))"
        )
        assert str(TGO(api_kwargs={"foo": "bar"})) == expected_with_api_kwargs
        assert repr(TGO(api_kwargs={"foo": "bar"})) == expected_with_api_kwargs

    @pytest.mark.parametrize("cls", TO_SUBCLASSES, ids=[cls.__name__ for cls in TO_SUBCLASSES])
    def test_subclasses_are_frozen(self, cls):
        # instantiating each subclass would be tedious as some attributes require special init
        # args. So we check the dataclass type `cls` instead.

        source_file = inspect.getsourcefile(cls)
        parents = Path(source_file).parents
        is_test_file = Path(__file__).parent.resolve() in parents

        if is_test_file:
            # If the class is defined in a test file, we don't want to test it.
            return

        # We get param with `vars()` so that no parent lookup is performed
        params = vars(cls).get("__dataclass_params__")

        assert params is not None
        assert params.frozen, f"{cls.__name__} is not frozen"

    @pytest.mark.parametrize("cls", TO_SUBCLASSES, ids=[cls.__name__ for cls in TO_SUBCLASSES])
    def test_subclasses_are_dataclass(self, cls):
        source_file = inspect.getsourcefile(cls)
        parents = Path(source_file).parents
        is_test_file = Path(__file__).parent.resolve() in parents

        if is_test_file:
            # If the class is defined in a test file, we don't want to test it.
            return

        # tags: deprecated next.version
        # These two classes use explicit slots to preserve positional argument order.
        if cls in (InputMedia, PassportElementError):
            return

        assert "__FIELD_CONVERTERS__" in vars(cls), f"{cls.__name__} must use @tg_dataclass"
