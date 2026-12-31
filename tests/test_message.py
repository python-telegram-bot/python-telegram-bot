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

import datetime as dtm
from copy import copy
from zoneinfo import ZoneInfo

import pytest

from telegram import (
    Animation,
    Audio,
    BackgroundTypeChatTheme,
    Bot,
    Chat,
    ChatBackground,
    ChatBoostAdded,
    ChatOwnerChanged,
    ChatOwnerLeft,
    ChatShared,
    Checklist,
    ChecklistTask,
    ChecklistTasksAdded,
    ChecklistTasksDone,
    Community,
    CommunityChatAdded,
    CommunityChatJoined,
    CommunityChatRemoved,
    Contact,
    Dice,
    DirectMessagePriceChanged,
    Document,
    EphemeralMessageParameters,
    ExternalReplyInfo,
    Game,
    Gift,
    GiftInfo,
    Giveaway,
    GiveawayCompleted,
    GiveawayCreated,
    GiveawayWinners,
    InlineQueryResultArticle,
    InputChecklist,
    InputChecklistTask,
    InputPaidMediaPhoto,
    InputTextMessageContent,
    Invoice,
    LinkPreviewOptions,
    LivePhoto,
    Location,
    ManagedBotCreated,
    Message,
    MessageAutoDeleteTimerChanged,
    MessageEntity,
    MessageOriginChat,
    PaidMediaInfo,
    PaidMediaPreview,
    PaidMessagePriceChanged,
    PaidMessagesWaived,
    PassportData,
    PhotoSize,
    Poll,
    PollOption,
    PollOptionAdded,
    ProximityAlertTriggered,
    RefundedPayment,
    ReplyParameters,
    RichBlockParagraph,
    RichMessage,
    SharedUser,
    Sticker,
    Story,
    SuccessfulPayment,
    SuggestedPostApprovalFailed,
    SuggestedPostApproved,
    SuggestedPostDeclined,
    SuggestedPostInfo,
    SuggestedPostPaid,
    SuggestedPostPrice,
    SuggestedPostRefunded,
    TextQuote,
    TonWalletTransfer,
    UniqueGift,
    UniqueGiftBackdrop,
    UniqueGiftBackdropColors,
    UniqueGiftInfo,
    UniqueGiftModel,
    UniqueGiftSymbol,
    Update,
    User,
    UsersShared,
    Venue,
    Video,
    VideoChatEnded,
    VideoChatParticipantsInvited,
    VideoChatScheduled,
    VideoChatStarted,
    VideoNote,
    Voice,
    WebAppData,
    Widget,
)
from telegram._directmessagestopic import DirectMessagesTopic
from telegram._poll import PollOptionDeleted
from telegram._utils.defaultvalue import DEFAULT_NONE
from telegram._utils.strings import to_camel_case
from telegram._utils.types import ODVInput
from telegram.constants import ChatAction, ParseMode
from telegram.ext import Defaults
from telegram.warnings import PTBDeprecationWarning
from tests._passport.test_passport import RAW_PASSPORT_DATA
from tests.auxil.bot_method_checks import (
    check_defaults_handling,
    check_shortcut_call,
    check_shortcut_signature,
)
from tests.auxil.build_messages import make_message
from tests.auxil.dummy_objects import get_dummy_object_json_dict
from tests.auxil.pytest_classes import PytestExtBot, PytestMessage
from tests.conftest import unfrozen


@pytest.fixture
def message(bot):
    message = PytestMessage(
        message_id=MessageTestBase.id_,
        date=MessageTestBase.date,
        chat=copy(MessageTestBase.chat),
        from_user=copy(MessageTestBase.from_user),
        business_connection_id="123456789",
        guest_query_id="706654132",
    )
    message.set_bot(bot)
    with unfrozen(message), unfrozen(message.chat), unfrozen(message.from_user):
        yield message


@pytest.fixture(
    params=[
        {
            "reply_to_message": Message(
                50,
                dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                Chat(13, "channel"),
                User(9, "i", False),
            )
        },
        {"edit_date": dtm.datetime.now(dtm.UTC).replace(tzinfo=None)},
        {
            "text": "a text message",
            "entities": [MessageEntity("bold", 10, 4), MessageEntity("italic", 16, 7)],
        },
        {
            "caption": "A message caption",
            "caption_entities": [MessageEntity("bold", 1, 1), MessageEntity("text_link", 4, 3)],
        },
        {"audio": Audio("audio_id", "unique_id", 12), "caption": "audio_file"},
        {"document": Document("document_id", "unique_id"), "caption": "document_file"},
        {
            "animation": Animation("animation_id", "unique_id", 30, 30, 1),
            "caption": "animation_file",
        },
        {
            "game": Game(
                "my_game",
                "just my game",
                [
                    PhotoSize("game_photo_id", "unique_id", 30, 30),
                ],
            )
        },
        {"photo": [PhotoSize("photo_id", "unique_id", 50, 50)], "caption": "photo_file"},
        {"sticker": Sticker("sticker_id", "unique_id", 50, 50, True, False, Sticker.REGULAR)},
        {"story": Story(Chat(1, Chat.PRIVATE), 0)},
        {"video": Video("video_id", "unique_id", 12, 12, 12), "caption": "video_file"},
        {"voice": Voice("voice_id", "unique_id", 5)},
        {"video_note": VideoNote("video_note_id", "unique_id", 20, 12)},
        {"new_chat_members": [User(55, "new_user", False)]},
        {"contact": Contact("phone_numner", "contact_name")},
        {"location": Location(-23.691288, 46.788279)},
        {"venue": Venue(Location(-23.691288, 46.788279), "some place", "right here")},
        {"left_chat_member": User(33, "kicked", False)},
        {"new_chat_title": "new title"},
        {"new_chat_photo": [PhotoSize("photo_id", "unique_id", 50, 50)]},
        {"delete_chat_photo": True},
        {"group_chat_created": True},
        {"supergroup_chat_created": True},
        {"channel_chat_created": True},
        {"message_auto_delete_timer_changed": MessageAutoDeleteTimerChanged(42)},
        {"migrate_to_chat_id": -12345},
        {"migrate_from_chat_id": -54321},
        {
            "pinned_message": Message(
                7,
                dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                Chat(13, "channel"),
                User(9, "i", False),
            )
        },
        {"invoice": Invoice("my invoice", "invoice", "start", "EUR", 243)},
        {
            "successful_payment": SuccessfulPayment(
                "EUR", 243, "payload", "charge_id", "provider_id", order_info={}
            )
        },
        {"connected_website": "http://example.com/"},
        {"author_signature": "some_author_sign"},
        {
            "photo": [PhotoSize("photo_id", "unique_id", 50, 50)],
            "caption": "photo_file",
            "media_group_id": 1234443322222,
        },
        {"passport_data": PassportData.de_json(RAW_PASSPORT_DATA, None)},
        {
            "poll": Poll(
                id="abc",
                question="What is this?",
                options=[
                    PollOption(text="a", voter_count=1, persistent_id="persistent_id_a"),
                    PollOption(text="b", voter_count=2, persistent_id="persistent_id_b"),
                ],
                is_closed=False,
                total_voter_count=0,
                is_anonymous=False,
                type=Poll.REGULAR,
                allows_multiple_answers=True,
                explanation_entities=[],
                allows_revoting=True,
                members_only=True,
            )
        },
        {
            "text": "a text message",
            "reply_markup": {
                "inline_keyboard": [
                    [
                        {"text": "start", "url": "http://google.com"},
                        {"text": "next", "callback_data": "abcd"},
                    ],
                    [{"text": "Cancel", "callback_data": "Cancel"}],
                ]
            },
        },
        {"dice": Dice(4, "🎲")},
        {"via_bot": User(9, "A_Bot", True)},
        {
            "proximity_alert_triggered": ProximityAlertTriggered(
                User(1, "John", False), User(2, "Doe", False), 42
            )
        },
        {
            "video_chat_scheduled": VideoChatScheduled(
                dtm.datetime.now(dtm.UTC).replace(tzinfo=None)
            )
        },
        {"video_chat_started": VideoChatStarted()},
        {"video_chat_ended": VideoChatEnded(100)},
        {
            "video_chat_participants_invited": VideoChatParticipantsInvited(
                [User(1, "Rem", False), User(2, "Emilia", False)]
            )
        },
        {"sender_chat": Chat(-123, "discussion_channel")},
        {"is_automatic_forward": True},
        {"has_protected_content": True},
        {
            "entities": [
                MessageEntity(MessageEntity.BOLD, 0, 1),
                MessageEntity(MessageEntity.TEXT_LINK, 2, 3, url="https://ptb.org"),
            ]
        },
        {"web_app_data": WebAppData("some_data", "some_button_text")},
        {"message_thread_id": 123},
        {"users_shared": UsersShared(1, users=[SharedUser(2, "user2"), SharedUser(3, "user3")])},
        {"chat_shared": ChatShared(3, 4)},
        {
            "gift": GiftInfo(
                gift=Gift(
                    "gift_id",
                    Sticker("file_id", "file_unique_id", 512, 512, False, False, "regular"),
                    5,
                )
            )
        },
        {
            "unique_gift": UniqueGiftInfo(
                gift=UniqueGift(
                    gift_id="gift_id",
                    base_name="human_readable_name",
                    name="unique_name",
                    number=2,
                    model=UniqueGiftModel(
                        "model_name",
                        Sticker("file_id1", "file_unique_id1", 512, 512, False, False, "regular"),
                        10,
                    ),
                    symbol=UniqueGiftSymbol(
                        "symbol_name",
                        Sticker("file_id2", "file_unique_id2", 512, 512, True, True, "mask"),
                        20,
                    ),
                    backdrop=UniqueGiftBackdrop(
                        "backdrop_name",
                        UniqueGiftBackdropColors(0x00FF00, 0xEE00FF, 0xAA22BB, 0x20FE8F),
                        30,
                    ),
                ),
                origin=UniqueGiftInfo.UPGRADE,
                owned_gift_id="id",
                transfer_star_count=10,
            )
        },
        {
            "giveaway": Giveaway(
                chats=[Chat(1, Chat.SUPERGROUP)],
                winners_selection_date=dtm.datetime.now(dtm.UTC)
                .replace(tzinfo=None)
                .replace(microsecond=0),
                winner_count=5,
            )
        },
        {"giveaway_created": GiveawayCreated(prize_star_count=99)},
        {
            "giveaway_winners": GiveawayWinners(
                chat=Chat(1, Chat.CHANNEL),
                giveaway_message_id=123456789,
                winners_selection_date=dtm.datetime.now(dtm.UTC)
                .replace(tzinfo=None)
                .replace(microsecond=0),
                winner_count=42,
                winners=[User(1, "user1", False), User(2, "user2", False)],
            )
        },
        {
            "giveaway_completed": GiveawayCompleted(
                winner_count=42,
                unclaimed_prize_count=4,
                giveaway_message=make_message(text="giveaway_message"),
            )
        },
        {
            "link_preview_options": LinkPreviewOptions(
                is_disabled=True,
                url="https://python-telegram-bot.org",
                prefer_small_media=True,
                prefer_large_media=True,
                show_above_text=True,
            )
        },
        {
            "external_reply": ExternalReplyInfo(
                MessageOriginChat(
                    dtm.datetime.now(dtm.UTC).replace(tzinfo=None), Chat(1, Chat.PRIVATE)
                )
            )
        },
        {"quote": TextQuote("a text quote", 1)},
        {
            "forward_origin": MessageOriginChat(
                dtm.datetime.now(dtm.UTC).replace(tzinfo=None), Chat(1, Chat.PRIVATE)
            )
        },
        {"reply_to_story": Story(Chat(1, Chat.PRIVATE), 0)},
        {"boost_added": ChatBoostAdded(100)},
        {"sender_boost_count": 1},
        {"is_from_offline": True},
        {"sender_business_bot": User(1, "BusinessBot", True)},
        {"business_connection_id": "123456789"},
        {"chat_background_set": ChatBackground(type=BackgroundTypeChatTheme("ice"))},
        {"effect_id": "123456789"},
        {"show_caption_above_media": True},
        {"paid_media": PaidMediaInfo(5, [PaidMediaPreview(10, 10, 10)])},
        {"refunded_payment": RefundedPayment("EUR", 243, "payload", "charge_id", "provider_id")},
        {"paid_star_count": 291},
        {"paid_message_price_changed": PaidMessagePriceChanged(291)},
        {"paid_messages_waived": PaidMessagesWaived()},
        {"direct_message_price_changed": DirectMessagePriceChanged(True, 100)},
        {
            "checklist": Checklist(
                "checklist_id",
                tasks=[ChecklistTask(id=42, text="task 1"), ChecklistTask(id=43, text="task 2")],
            )
        },
        {
            "checklist_tasks_done": ChecklistTasksDone(
                marked_as_done_task_ids=[1, 2, 3],
                marked_as_not_done_task_ids=[4, 5],
            )
        },
        {
            "checklist_tasks_added": ChecklistTasksAdded(
                tasks=[ChecklistTask(id=42, text="task 1"), ChecklistTask(id=43, text="task 2")],
            )
        },
        {"is_paid_post": True},
        {
            "direct_messages_topic": DirectMessagesTopic(
                topic_id=1234,
                user=User(id=5678, first_name="TestUser", is_bot=False),
            )
        },
        {"reply_to_checklist_task_id": 11},
        {
            "suggested_post_declined": SuggestedPostDeclined(
                suggested_post_message=Message(
                    7,
                    dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                    Chat(13, "channel"),
                    User(9, "i", False),
                ),
                comment="comment",
            )
        },
        {
            "suggested_post_paid": SuggestedPostPaid(
                currency="XTR",
                suggested_post_message=Message(
                    7,
                    dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                    Chat(13, "channel"),
                    User(9, "i", False),
                ),
                amount=100,
            )
        },
        {
            "suggested_post_refunded": SuggestedPostRefunded(
                reason="post_deleted",
                suggested_post_message=Message(
                    7,
                    dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                    Chat(13, "channel"),
                    User(9, "i", False),
                ),
            )
        },
        {
            "suggested_post_approved": SuggestedPostApproved(
                send_date=dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                price=SuggestedPostPrice(currency="XTR", amount=100),
                suggested_post_message=Message(
                    7,
                    dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                    Chat(13, "channel"),
                    User(9, "i", False),
                ),
            )
        },
        {
            "suggested_post_approval_failed": SuggestedPostApprovalFailed(
                price=SuggestedPostPrice(currency="XTR", amount=100),
                suggested_post_message=Message(
                    7,
                    dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
                    Chat(13, "channel"),
                    User(9, "i", False),
                ),
            )
        },
        {
            "suggested_post_info": SuggestedPostInfo(
                state="pending",
                price=SuggestedPostPrice(currency="XTR", amount=100),
                send_date=dtm.datetime.now(dtm.UTC).replace(tzinfo=None),
            )
        },
        {
            "gift_upgrade_sent": GiftInfo(
                gift=Gift(
                    "gift_id",
                    Sticker("file_id", "file_unique_id", 512, 512, False, False, "regular"),
                    5,
                )
            )
        },
        {"community_chat_added": CommunityChatAdded(Community(1, "Group"))},
        {"community_chat_joined": CommunityChatJoined(Community(2, "Group"))},
        {"community_chat_removed": CommunityChatRemoved()},
        {"chat_owner_changed": ChatOwnerChanged(new_owner=User(4, "Snow", False))},
        {"chat_owner_left": ChatOwnerLeft(new_owner=User(5, "Crash", False))},
        {"sender_tag": "This is a tag"},
        {"poll_option_added": PollOptionAdded(option_persistent_id="abc", option_text="this")},
        {"poll_option_deleted": PollOptionDeleted(option_persistent_id="abc", option_text="this")},
        {"reply_to_poll_option_id": "3123"},
        {"managed_bot_created": ManagedBotCreated(bot=User(6, "ManagedBot", True))},
        {"guest_bot_caller_user": User(10, "hm", False)},
        {"guest_bot_caller_chat": Chat(14, "om")},
        {"guest_query_id": "This is a guest_query_id"},
        {"ton_wallet_transfer": TonWalletTransfer("tx", "peer", "-10")},
        {"live_photo": LivePhoto("file_id", "file_unique_id", 12, 12, 5)},
        {"widget": Widget("<b>widget</b>", "widget_id", 300, 200, "public", "chat")},
        {"receiver_user": User(11, "Receiver", False)},
        {"ephemeral_message_id": 42},
        {"rich_message": RichMessage(blocks=[RichBlockParagraph("text")])},
    ],
    ids=[
        "reply",
        "edited",
        "text",
        "caption_entities",
        "audio",
        "document",
        "animation",
        "game",
        "photo",
        "sticker",
        "story",
        "video",
        "voice",
        "video_note",
        "new_members",
        "contact",
        "location",
        "venue",
        "left_member",
        "new_title",
        "new_photo",
        "delete_photo",
        "group_created",
        "supergroup_created",
        "channel_created",
        "message_auto_delete_timer_changed",
        "migrated_to",
        "migrated_from",
        "pinned",
        "invoice",
        "successful_payment",
        "connected_website",
        "author_signature",
        "photo_from_media_group",
        "passport_data",
        "poll",
        "reply_markup",
        "dice",
        "via_bot",
        "proximity_alert_triggered",
        "video_chat_scheduled",
        "video_chat_started",
        "video_chat_ended",
        "video_chat_participants_invited",
        "sender_chat",
        "is_automatic_forward",
        "has_protected_content",
        "entities",
        "web_app_data",
        "message_thread_id",
        "users_shared",
        "chat_shared",
        "gift",
        "unique_gift",
        "giveaway",
        "giveaway_created",
        "giveaway_winners",
        "giveaway_completed",
        "link_preview_options",
        "external_reply",
        "quote",
        "forward_origin",
        "reply_to_story",
        "boost_added",
        "sender_boost_count",
        "sender_business_bot",
        "business_connection_id",
        "is_from_offline",
        "chat_background_set",
        "effect_id",
        "show_caption_above_media",
        "paid_media",
        "refunded_payment",
        "paid_star_count",
        "paid_message_price_changed",
        "paid_messages_waived",
        "direct_message_price_changed",
        "checklist",
        "checklist_tasks_done",
        "checklist_tasks_added",
        "is_paid_post",
        "direct_messages_topic",
        "reply_to_checklist_task_id",
        "suggested_post_declined",
        "suggested_post_paid",
        "suggested_post_refunded",
        "suggested_post_approved",
        "suggested_post_approval_failed",
        "suggested_post_info",
        "gift_upgrade_sent",
        "community_chat_added",
        "community_chat_joined",
        "community_chat_removed",
        "chat_owner_changed",
        "chat_owner_left",
        "sender_tag",
        "poll_option_added",
        "poll_option_deleted",
        "reply_to_poll_option_id",
        "managed_bot_created",
        "guest_bot_caller_user",
        "guest_bot_caller_chat",
        "guest_query_id",
        "ton_wallet_transfer",
        "live_photo",
        "widget",
        "receiver_user",
        "ephemeral_message_id",
        "rich_message",
    ],
)
def message_params(bot, request):
    message = Message(
        message_id=MessageTestBase.id_,
        from_user=MessageTestBase.from_user,
        date=MessageTestBase.date,
        chat=MessageTestBase.chat,
        **request.param,
    )
    message.set_bot(bot)
    return message


class MessageTestBase:
    id_ = 1
    from_user = User(2, "testuser", False)
    date = dtm.datetime.now(dtm.UTC).replace(tzinfo=None)
    chat = Chat(3, "private")
    test_entities = [
        {"length": 4, "offset": 10, "type": "bold"},
        {"length": 3, "offset": 16, "type": "italic"},
        {"length": 3, "offset": 20, "type": "italic"},
        {"length": 4, "offset": 25, "type": "code"},
        {"length": 5, "offset": 31, "type": "text_link", "url": "http://github.com/ab_"},
        {
            "length": 12,
            "offset": 38,
            "type": "text_mention",
            "user": User(123456789, "mentioned user", False),
        },
        {"length": 3, "offset": 55, "type": "pre", "language": "python"},
        {"length": 21, "offset": 60, "type": "url"},
    ]
    test_text = "Test for <bold, ita_lic, code, links, text-mention and pre. http://google.com/ab_"
    test_entities_v2 = [
        {"length": 4, "offset": 0, "type": "underline"},
        {"length": 4, "offset": 10, "type": "bold"},
        {"length": 7, "offset": 16, "type": "italic"},
        {"length": 6, "offset": 25, "type": "code"},
        {"length": 5, "offset": 33, "type": "text_link", "url": r"http://github.com/abc\)def"},
        {
            "length": 12,
            "offset": 40,
            "type": "text_mention",
            "user": User(123456789, "mentioned user", False),
        },
        {"length": 5, "offset": 57, "type": "pre"},
        {"length": 17, "offset": 64, "type": "url"},
        {"length": 41, "offset": 86, "type": "italic"},
        {"length": 29, "offset": 91, "type": "bold"},
        {"length": 9, "offset": 101, "type": "strikethrough"},
        {"length": 10, "offset": 129, "type": "pre", "language": "python"},
        {"length": 7, "offset": 141, "type": "spoiler"},
        {"length": 2, "offset": 150, "type": "custom_emoji", "custom_emoji_id": "1"},
        {"length": 34, "offset": 154, "type": "blockquote"},
        {"length": 6, "offset": 181, "type": "bold"},
        {"length": 33, "offset": 190, "type": "expandable_blockquote"},
        {"length": 4, "offset": 224, "type": "date_time", "unix_time": dtm.datetime(2000, 7, 28)},
        {
            "length": 14,
            "offset": 229,
            "type": "date_time",
            "unix_time": dtm.datetime(2000, 7, 28, tzinfo=ZoneInfo("Europe/Berlin")),
            "date_time_format": "r",
        },
    ]
    test_text_v2 = (
        r"Test for <bold, ita_lic, \`code, links, text-mention and `\pre. "
        "http://google.com and bold nested in strk>trgh nested in italic. Python pre. Spoiled. "
        "👍.\nMultiline\nblock quote\nwith nested.\n\nMultiline\nexpandable\nblock quote.\ntime"
        "\ntime_formatted\n"
    )
    test_message = Message(
        message_id=1,
        from_user=None,
        date=None,
        chat=None,
        text=test_text,
        entities=[MessageEntity(**e) for e in test_entities],
        caption=test_text,
        caption_entities=[MessageEntity(**e) for e in test_entities],
    )
    test_message_v2 = Message(
        message_id=1,
        from_user=None,
        date=None,
        chat=None,
        text=test_text_v2,
        entities=[MessageEntity(**e) for e in test_entities_v2],
        caption=test_text_v2,
        caption_entities=[MessageEntity(**e) for e in test_entities_v2],
    )


class TestMessageWithoutRequest(MessageTestBase):
    async def check_quote_parsing(
        self, message: Message, method, bot_method_name: str, args, monkeypatch
    ):
        """Used in testing reply_* below. Makes sure that do_quote is handled correctly"""
        with pytest.raises(
            ValueError,
            match="`reply_to_message_id` and `reply_parameters` are mutually exclusive\\.",
        ):
            await method(*args, reply_to_message_id=42, reply_parameters=42)

        with pytest.raises(
            ValueError,
            match="`allow_sending_without_reply` and `reply_parameters` are mutually exclusive\\.",
        ):
            await method(*args, allow_sending_without_reply=True, reply_parameters=42)

        async def make_assertion(*args, **kwargs):
            assert kwargs.get("reply_to_message_id") is None
            assert kwargs.get("allow_sending_without_reply", DEFAULT_NONE) is DEFAULT_NONE
            return kwargs.get("chat_id"), kwargs.get("reply_parameters")

        monkeypatch.setattr(message.get_bot(), bot_method_name, make_assertion)

        for aswr in (DEFAULT_NONE, True):
            await self._check_quote_parsing(
                message=message,
                method=method,
                bot_method_name=bot_method_name,
                args=args,
                monkeypatch=monkeypatch,
                aswr=aswr,
            )

    @staticmethod
    async def _check_quote_parsing(
        message: Message, method, bot_method_name: str, args, monkeypatch, aswr
    ):
        # test that boolean input for do_quote is parse correctly
        for value in (True, False):
            chat_id, reply_parameters = await method(
                *args, do_quote=value, allow_sending_without_reply=aswr
            )
            if chat_id != message.chat.id:
                pytest.fail(f"chat_id is {chat_id} but should be {message.chat.id}")
            expected = (
                ReplyParameters(message.message_id, allow_sending_without_reply=aswr)
                if value
                else None
            )
            if reply_parameters != expected:
                pytest.fail(f"reply_parameters is {reply_parameters} but should be {expected}")

        # test that dict input for do_quote is parsed correctly
        input_chat_id = object()
        input_reply_parameters = ReplyParameters(message_id=1, chat_id=42)
        coro = method(
            *args,
            do_quote={"chat_id": input_chat_id, "reply_parameters": input_reply_parameters},
            allow_sending_without_reply=aswr,
        )
        if aswr is True:
            with pytest.raises(
                ValueError,
                match="`allow_sending_without_reply` and `dict`-value input",
            ):
                await coro
        else:
            chat_id, reply_parameters = await coro
            if chat_id is not input_chat_id:
                pytest.fail(f"chat_id is {chat_id} but should be {input_chat_id}")
            if reply_parameters is not input_reply_parameters:
                pytest.fail(
                    f"reply_parameters is {reply_parameters} "
                    f"but should be {input_reply_parameters}"
                )

        # test that do_quote input is overridden by reply_parameters
        input_parameters_2 = ReplyParameters(
            message_id=message.message_id + 1, chat_id=message.chat_id + 1
        )
        chat_id, reply_parameters = await method(
            *args,
            reply_parameters=input_parameters_2,
            # passing these here to make sure that `reply_parameters` has higher priority
            do_quote={"chat_id": input_chat_id, "reply_parameters": input_reply_parameters},
        )
        if chat_id is not message.chat.id:
            pytest.fail(f"chat_id is {chat_id} but should be {message.chat.id}")
        if reply_parameters is not input_parameters_2:
            pytest.fail(
                f"reply_parameters is {reply_parameters} but should be {input_parameters_2}"
            )

        # test that do_quote input is overridden by reply_to_message_id
        chat_id, reply_parameters = await method(
            *args,
            reply_to_message_id=42,
            # passing these here to make sure that `reply_to_message_id` has higher priority
            do_quote={"chat_id": input_chat_id, "reply_parameters": input_reply_parameters},
            allow_sending_without_reply=aswr,
        )
        if chat_id != message.chat.id:
            pytest.fail(f"chat_id is {chat_id} but should be {message.chat.id}")
        if reply_parameters is None or reply_parameters.message_id != 42:
            pytest.fail(f"reply_parameters is {reply_parameters} but should be 42")
        if reply_parameters is None or reply_parameters.allow_sending_without_reply != aswr:
            pytest.fail(
                f"reply_parameters.allow_sending_without_reply is "
                f"{reply_parameters.allow_sending_without_reply} it should be {aswr}"
            )

    @staticmethod
    async def check_thread_id_parsing(
        message: Message, method, bot_method_name: str, args, monkeypatch
    ):
        """Used in testing reply_* below. Makes sure that meassage_thread_id is parsed
        correctly."""

        async def extract_message_thread_id(*args, **kwargs):
            return kwargs.get("message_thread_id")

        monkeypatch.setattr(message.get_bot(), bot_method_name, extract_message_thread_id)

        for is_topic_message in (True, False):
            message.is_topic_message = is_topic_message

            message.message_thread_id = None
            message_thread_id = await method(*args)
            assert message_thread_id is None

            message.message_thread_id = 99
            message_thread_id = await method(*args)
            assert message_thread_id == (99 if is_topic_message else None)

            message_thread_id = await method(*args, message_thread_id=50)
            assert message_thread_id == 50

            message_thread_id = await method(*args, message_thread_id=None)
            assert message_thread_id is None

            # These methods do not accept `do_quote` as passed below
            if bot_method_name in [
                "send_chat_action",
                "send_message_draft",
                "send_rich_message_draft",
            ]:
                return

            message_thread_id = await method(
                *args,
                do_quote=message.build_reply_arguments(
                    target_chat_id=123,
                ),
            )
            assert message_thread_id is None

            for target_chat_id in (message.chat_id, message.chat.username):
                message_thread_id = await method(
                    *args,
                    do_quote=message.build_reply_arguments(
                        target_chat_id=target_chat_id,
                    ),
                )
            assert message_thread_id == (message.message_thread_id if is_topic_message else None)

    def test_all_possibilities_de_json_and_to_dict(self, offline_bot, message_params):
        new = Message.de_json(message_params.to_dict(), offline_bot)
        assert new.api_kwargs == {}
        assert new.to_dict() == message_params.to_dict()

        # Checking that none of the attributes are dicts is a best effort approach to ensure that
        # de_json converts everything to proper classes without having to write special tests for
        # every single case
        for slot in new.__slots__:
            assert not isinstance(new[slot], dict)

    def test_de_json_localization(self, offline_bot, raw_bot, tz_bot):
        json_dict = {
            "message_id": 12,
            "from_user": get_dummy_object_json_dict("User"),
            "date": int(dtm.datetime.now().timestamp()),
            "chat": get_dummy_object_json_dict("Chat"),
            "edit_date": int(dtm.datetime.now().timestamp()),
        }

        message_raw = Message.de_json(json_dict, raw_bot)
        message_bot = Message.de_json(json_dict, offline_bot)
        message_tz = Message.de_json(json_dict, tz_bot)

        assert message_raw.date.tzinfo is dtm.UTC
        assert message_bot.date.tzinfo is dtm.UTC
        assert message_tz.date.tzinfo is tz_bot.defaults.tzinfo

        assert message_raw.edit_date.tzinfo is dtm.UTC
        assert message_bot.edit_date.tzinfo is dtm.UTC
        assert message_tz.edit_date.tzinfo is tz_bot.defaults.tzinfo

    def test_de_json_api_kwargs_backward_compatibility(self, offline_bot, message_params):
        message_dict = message_params.to_dict()
        keys = (
            "user_shared",
            "forward_from",
            "forward_from_chat",
            "forward_from_message_id",
            "forward_signature",
            "forward_sender_name",
            "forward_date",
        )
        for key in keys:
            message_dict[key] = key
        message = Message.de_json(message_dict, offline_bot)
        assert message.api_kwargs == {key: key for key in keys}

    def test_equality(self):
        id_ = 1
        a = Message(id_, self.date, self.chat, from_user=self.from_user)
        b = Message(id_, self.date, self.chat, from_user=self.from_user)
        c = Message(id_, self.date, Chat(123, Chat.GROUP), from_user=User(0, "", False))
        scheduled = Message(0, self.date, self.chat, from_user=self.from_user)
        ephemeral = Message(0, self.date, self.chat, ephemeral_message_id=31)
        edited = Message(0, self.date, self.chat, ephemeral_message_id=31, text="edited")
        other_ephemeral = Message(0, self.date, self.chat, ephemeral_message_id=32)

        assert a is not b
        for first, second in ((a, b), (ephemeral, edited)):
            assert first == second
            assert hash(first) == hash(second)

        for other in (c, scheduled, Update(id_)):
            assert a != other
            assert hash(a) != hash(other)

        for other in (other_ephemeral, scheduled):
            assert ephemeral != other
            assert hash(ephemeral) != hash(other)

    def test_bool(self, message, recwarn):
        # Relevant as long as we override MaybeInaccessibleMessage.__bool__
        # Can be removed once that's removed
        assert bool(message) is True
        assert len(recwarn) == 0

    async def test_parse_entity(self):
        text = (
            b"\\U0001f469\\u200d\\U0001f469\\u200d\\U0001f467"
            b"\\u200d\\U0001f467\\U0001f431http://google.com"
        ).decode("unicode-escape")
        entity = MessageEntity(type=MessageEntity.URL, offset=13, length=17)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=[entity],
        )
        assert message.parse_entity(entity) == "http://google.com"

        with pytest.raises(RuntimeError, match="Message has no"):
            Message(message_id=1, date=self.date, chat=self.chat).parse_entity(entity)

    async def test_parse_caption_entity(self):
        caption = (
            b"\\U0001f469\\u200d\\U0001f469\\u200d\\U0001f467"
            b"\\u200d\\U0001f467\\U0001f431http://google.com"
        ).decode("unicode-escape")
        entity = MessageEntity(type=MessageEntity.URL, offset=13, length=17)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=caption,
            caption_entities=[entity],
        )
        assert message.parse_caption_entity(entity) == "http://google.com"

        with pytest.raises(RuntimeError, match="Message has no"):
            Message(message_id=1, date=self.date, chat=self.chat).parse_entity(entity)

    async def test_parse_entities(self):
        text = (
            b"\\U0001f469\\u200d\\U0001f469\\u200d\\U0001f467"
            b"\\u200d\\U0001f467\\U0001f431http://google.com"
        ).decode("unicode-escape")
        entity = MessageEntity(type=MessageEntity.URL, offset=13, length=17)
        entity_2 = MessageEntity(type=MessageEntity.BOLD, offset=13, length=1)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=[entity_2, entity],
        )
        assert message.parse_entities(MessageEntity.URL) == {entity: "http://google.com"}
        assert message.parse_entities() == {entity: "http://google.com", entity_2: "h"}

    async def test_parse_caption_entities(self):
        text = (
            b"\\U0001f469\\u200d\\U0001f469\\u200d\\U0001f467"
            b"\\u200d\\U0001f467\\U0001f431http://google.com"
        ).decode("unicode-escape")
        entity = MessageEntity(type=MessageEntity.URL, offset=13, length=17)
        entity_2 = MessageEntity(type=MessageEntity.BOLD, offset=13, length=1)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=text,
            caption_entities=[entity_2, entity],
        )
        assert message.parse_caption_entities(MessageEntity.URL) == {entity: "http://google.com"}
        assert message.parse_caption_entities() == {
            entity: "http://google.com",
            entity_2: "h",
        }

    def test_text_html_simple(self):
        test_html_string = (
            "<u>Test</u> for &lt;<b>bold</b>, <i>ita_lic</i>, "
            r"<code>\`code</code>, "
            r'<a href="http://github.com/abc\)def">links</a>, '
            '<a href="tg://user?id=123456789">text-mention</a> and '
            r"<pre>`\pre</pre>. http://google.com "
            "and <i>bold <b>nested in <s>strk&gt;trgh</s> nested in</b> italic</i>. "
            '<pre><code class="python">Python pre</code></pre>. '
            '<span class="tg-spoiler">Spoiled</span>. '
            '<tg-emoji emoji-id="1">👍</tg-emoji>.\n'
            "<blockquote>Multiline\nblock quote\nwith <b>nested</b>.</blockquote>\n\n"
            "<blockquote expandable>Multiline\nexpandable\nblock quote.</blockquote>\n"
            '<tg-time unix="964742400">time</tg-time>\n'
            '<tg-time unix="964735200" format="r">time_formatted</tg-time>\n'
        )
        text_html = self.test_message_v2.text_html
        assert text_html == test_html_string

    def test_text_html_escapes_entity_attributes(self):
        text = "link code time emoji"
        entities = [
            MessageEntity(
                MessageEntity.TEXT_LINK,
                0,
                4,
                url='https://example.com/?a=1&b="&lt=10><b',
            ),
            MessageEntity(MessageEntity.PRE, 5, 4, language='py"><b'),
            MessageEntity(
                MessageEntity.DATE_TIME,
                10,
                4,
                unix_time=dtm.datetime(2000, 7, 28, tzinfo=dtm.UTC),
                date_time_format='wDT"><b',
            ),
            MessageEntity(
                MessageEntity.CUSTOM_EMOJI,
                15,
                5,
                custom_emoji_id='1"><b',
            ),
        ]
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=entities,
        )
        assert message.text_html == (
            '<a href="https://example.com/?a=1&amp;b=&quot;&amp;lt=10&gt;&lt;b">link</a> '
            '<pre><code class="py&quot;&gt;&lt;b">code</code></pre> '
            '<tg-time unix="964742400" format="wDT&quot;&gt;&lt;b">time</tg-time> '
            '<tg-emoji emoji-id="1&quot;&gt;&lt;b">emoji</tg-emoji>'
        )

    def test_text_html_empty(self, message):
        message.text = None
        message.caption = "test"
        assert message.text_html is None

    def test_text_html_urled(self):
        test_html_string = (
            "<u>Test</u> for &lt;<b>bold</b>, <i>ita_lic</i>, "
            r"<code>\`code</code>, "
            r'<a href="http://github.com/abc\)def">links</a>, '
            '<a href="tg://user?id=123456789">text-mention</a> and '
            r'<pre>`\pre</pre>. <a href="http://google.com">http://google.com</a> '
            "and <i>bold <b>nested in <s>strk&gt;trgh</s> nested in</b> italic</i>. "
            '<pre><code class="python">Python pre</code></pre>. '
            '<span class="tg-spoiler">Spoiled</span>. '
            '<tg-emoji emoji-id="1">👍</tg-emoji>.\n'
            "<blockquote>Multiline\nblock quote\nwith <b>nested</b>.</blockquote>\n\n"
            "<blockquote expandable>Multiline\nexpandable\nblock quote.</blockquote>\n"
            '<tg-time unix="964742400">time</tg-time>\n'
            '<tg-time unix="964735200" format="r">time_formatted</tg-time>\n'
        )
        text_html = self.test_message_v2.text_html_urled
        assert text_html == test_html_string

    def test_text_markdown_simple(self):
        test_md_string = (
            r"Test for <*bold*, _ita_\__lic_, `code`, "
            "[links](http://github.com/ab_), "
            "[text-mention](tg://user?id=123456789) and ```python\npre```. "
            r"http://google.com/ab\_"
        )
        text_markdown = self.test_message.text_markdown
        assert text_markdown == test_md_string

    def test_text_markdown_v2_simple(self):
        test_md_string = (
            r"__Test__ for <*bold*, _ita\_lic_, `\\\`code`, "
            "[links](http://github.com/abc\\\\\\)def), "
            "[text\\-mention](tg://user?id=123456789) and ```\\`\\\\pre```\\. "
            r"http://google\.com and _bold *nested in ~strk\>trgh~ nested in* italic_\. "
            "```python\nPython pre```\\. ||Spoiled||\\. ![👍](tg://emoji?id=1)\\.\n"
            ">Multiline\n"
            ">block quote\n"
            r">with *nested*\."
            "\n\n>Multiline\n"
            ">expandable\n"
            r">block quote\.||"
            "\n![time](tg://time?unix=964742400)\n"
            "![time\\_formatted](tg://time?unix=964735200&format=r)\n"
        )
        text_markdown = self.test_message_v2.text_markdown_v2
        assert text_markdown == test_md_string

    @pytest.mark.parametrize(
        "entity_type",
        [
            MessageEntity.UNDERLINE,
            MessageEntity.STRIKETHROUGH,
            MessageEntity.SPOILER,
            MessageEntity.BLOCKQUOTE,
            MessageEntity.CUSTOM_EMOJI,
        ],
    )
    def test_text_markdown_new_in_v2(self, message, entity_type):
        message.text = "test"
        message.entities = [
            MessageEntity(MessageEntity.BOLD, offset=0, length=4),
            MessageEntity(MessageEntity.ITALIC, offset=0, length=4),
        ]
        with pytest.raises(ValueError, match="Nested entities are not supported for"):
            assert message.text_markdown

        message.entities = [MessageEntity(entity_type, offset=0, length=4)]
        with pytest.raises(ValueError, match="entities are not supported for"):
            message.text_markdown

        message.entities = []

    def test_text_markdown_empty(self, message):
        message.text = None
        message.caption = "test"
        assert message.text_markdown is None
        assert message.text_markdown_v2 is None

    def test_text_markdown_urled(self):
        test_md_string = (
            r"Test for <*bold*, _ita_\__lic_, `code`, "
            "[links](http://github.com/ab_), "
            "[text-mention](tg://user?id=123456789) and ```python\npre```. "
            "[http://google.com/ab_](http://google.com/ab_)"
        )
        text_markdown = self.test_message.text_markdown_urled
        assert text_markdown == test_md_string

    def test_text_markdown_v2_urled(self):
        test_md_string = (
            r"__Test__ for <*bold*, _ita\_lic_, `\\\`code`, "
            "[links](http://github.com/abc\\\\\\)def), "
            "[text\\-mention](tg://user?id=123456789) and ```\\`\\\\pre```\\. "
            r"[http://google\.com](http://google.com) and _bold *nested in ~strk\>trgh~ "
            "nested in* italic_\\. ```python\nPython pre```\\. ||Spoiled||\\. "
            "![👍](tg://emoji?id=1)\\.\n"
            ">Multiline\n"
            ">block quote\n"
            r">with *nested*\."
            "\n\n>Multiline\n"
            ">expandable\n"
            r">block quote\.||"
            "\n![time](tg://time?unix=964742400)\n"
            "![time\\_formatted](tg://time?unix=964735200&format=r)\n"
        )
        text_markdown = self.test_message_v2.text_markdown_v2_urled
        assert text_markdown == test_md_string

    @pytest.mark.parametrize(
        ("url", "expected_target"),
        [
            (
                "https://en.wikipedia.org/wiki/Python_(programming_language)",
                r"https://en.wikipedia.org/wiki/Python_(programming_language\)",
            ),
            ("https://example.com/a\\b", r"https://example.com/a\\b"),
        ],
    )
    @pytest.mark.parametrize("attribute", ["text", "caption"])
    def test_markdown_v2_urled_escapes_url_target(self, url, expected_target, attribute):
        entities_key = "caption_entities" if attribute == "caption" else "entities"
        message = Message(
            1,
            self.date,
            self.chat,
            self.from_user,
            **{
                attribute: f"See {url}",
                entities_key: [MessageEntity(type=MessageEntity.URL, offset=4, length=len(url))],
            },
        )
        markdown = getattr(message, f"{attribute}_markdown_v2_urled")
        assert markdown.endswith(f"]({expected_target})")

    def test_text_html_emoji(self):
        text = b"\\U0001f469\\u200d\\U0001f469\\u200d ABC".decode("unicode-escape")
        expected = b"\\U0001f469\\u200d\\U0001f469\\u200d <b>ABC</b>".decode("unicode-escape")
        bold_entity = MessageEntity(type=MessageEntity.BOLD, offset=7, length=3)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=[bold_entity],
        )
        assert expected == message.text_html

    def test_text_markdown_emoji(self):
        text = b"\\U0001f469\\u200d\\U0001f469\\u200d ABC".decode("unicode-escape")
        expected = b"\\U0001f469\\u200d\\U0001f469\\u200d *ABC*".decode("unicode-escape")
        bold_entity = MessageEntity(type=MessageEntity.BOLD, offset=7, length=3)
        message = Message(
            1, self.date, self.chat, self.from_user, text=text, entities=[bold_entity]
        )
        assert expected == message.text_markdown

    @pytest.mark.parametrize(
        "type_",
        argvalues=[
            "text_markdown",
            "text_markdown_urled",
        ],
    )
    def test_text_custom_emoji_md_v1(self, type_, recwarn):
        text = "Look a custom emoji: 😎"
        emoji_entity = MessageEntity(
            type=MessageEntity.CUSTOM_EMOJI,
            offset=21,
            length=2,
            custom_emoji_id="5472409228461217725",
        )
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=[emoji_entity],
        )
        with pytest.raises(ValueError, match="Custom Emoji entities are not supported for"):
            getattr(message, type_)

    @pytest.mark.parametrize(
        "type_",
        argvalues=[
            "text_markdown_v2",
            "text_markdown_v2_urled",
        ],
    )
    def test_text_custom_emoji_md_v2(self, type_):
        text = "Look a custom emoji: 😎"
        expected = "Look a custom emoji: ![😎](tg://emoji?id=5472409228461217725)"
        emoji_entity = MessageEntity(
            type=MessageEntity.CUSTOM_EMOJI,
            offset=21,
            length=2,
            custom_emoji_id="5472409228461217725",
        )
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=[emoji_entity],
        )
        assert expected == message[type_]

    @pytest.mark.parametrize(
        "type_",
        argvalues=[
            "text_html",
            "text_html_urled",
        ],
    )
    def test_text_custom_emoji_html(self, type_):
        text = "Look a custom emoji: 😎"
        expected = 'Look a custom emoji: <tg-emoji emoji-id="5472409228461217725">😎</tg-emoji>'
        emoji_entity = MessageEntity(
            type=MessageEntity.CUSTOM_EMOJI,
            offset=21,
            length=2,
            custom_emoji_id="5472409228461217725",
        )
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            text=text,
            entities=[emoji_entity],
        )
        assert expected == message[type_]

    def test_caption_html_simple(self):
        test_html_string = (
            "<u>Test</u> for &lt;<b>bold</b>, <i>ita_lic</i>, "
            r"<code>\`code</code>, "
            r'<a href="http://github.com/abc\)def">links</a>, '
            '<a href="tg://user?id=123456789">text-mention</a> and '
            r"<pre>`\pre</pre>. http://google.com "
            "and <i>bold <b>nested in <s>strk&gt;trgh</s> nested in</b> italic</i>. "
            '<pre><code class="python">Python pre</code></pre>. '
            '<span class="tg-spoiler">Spoiled</span>. '
            '<tg-emoji emoji-id="1">👍</tg-emoji>.\n'
            "<blockquote>Multiline\nblock quote\nwith <b>nested</b>.</blockquote>\n\n"
            "<blockquote expandable>Multiline\nexpandable\nblock quote.</blockquote>\n"
            '<tg-time unix="964742400">time</tg-time>\n'
            '<tg-time unix="964735200" format="r">time_formatted</tg-time>\n'
        )
        caption_html = self.test_message_v2.caption_html
        assert caption_html == test_html_string

    def test_caption_html_empty(self, message):
        message.text = "test"
        message.caption = None
        assert message.caption_html is None

    def test_caption_html_urled(self):
        test_html_string = (
            "<u>Test</u> for &lt;<b>bold</b>, <i>ita_lic</i>, "
            r"<code>\`code</code>, "
            r'<a href="http://github.com/abc\)def">links</a>, '
            '<a href="tg://user?id=123456789">text-mention</a> and '
            r'<pre>`\pre</pre>. <a href="http://google.com">http://google.com</a> '
            "and <i>bold <b>nested in <s>strk&gt;trgh</s> nested in</b> italic</i>. "
            '<pre><code class="python">Python pre</code></pre>. '
            '<span class="tg-spoiler">Spoiled</span>. '
            '<tg-emoji emoji-id="1">👍</tg-emoji>.\n'
            "<blockquote>Multiline\nblock quote\nwith <b>nested</b>.</blockquote>\n\n"
            "<blockquote expandable>Multiline\nexpandable\nblock quote.</blockquote>\n"
            '<tg-time unix="964742400">time</tg-time>\n'
            '<tg-time unix="964735200" format="r">time_formatted</tg-time>\n'
        )
        caption_html = self.test_message_v2.caption_html_urled
        assert caption_html == test_html_string

    def test_caption_markdown_simple(self):
        test_md_string = (
            r"Test for <*bold*, _ita_\__lic_, `code`, "
            "[links](http://github.com/ab_), "
            "[text-mention](tg://user?id=123456789) and ```python\npre```. "
            r"http://google.com/ab\_"
        )
        caption_markdown = self.test_message.caption_markdown
        assert caption_markdown == test_md_string

    def test_caption_markdown_v2_simple(self):
        test_md_string = (
            r"__Test__ for <*bold*, _ita\_lic_, `\\\`code`, "
            "[links](http://github.com/abc\\\\\\)def), "
            "[text\\-mention](tg://user?id=123456789) and ```\\`\\\\pre```\\. "
            r"http://google\.com and _bold *nested in ~strk\>trgh~ nested in* italic_\. "
            "```python\nPython pre```\\. ||Spoiled||\\. ![👍](tg://emoji?id=1)\\.\n"
            ">Multiline\n"
            ">block quote\n"
            r">with *nested*\."
            "\n\n>Multiline\n"
            ">expandable\n"
            r">block quote\.||"
            "\n![time](tg://time?unix=964742400)\n"
            "![time\\_formatted](tg://time?unix=964735200&format=r)\n"
        )
        caption_markdown = self.test_message_v2.caption_markdown_v2
        assert caption_markdown == test_md_string

    def test_caption_markdown_empty(self, message):
        message.text = "test"
        message.caption = None
        assert message.caption_markdown is None
        assert message.caption_markdown_v2 is None

    def test_caption_markdown_urled(self):
        test_md_string = (
            r"Test for <*bold*, _ita_\__lic_, `code`, "
            "[links](http://github.com/ab_), "
            "[text-mention](tg://user?id=123456789) and ```python\npre```. "
            "[http://google.com/ab_](http://google.com/ab_)"
        )
        caption_markdown = self.test_message.caption_markdown_urled
        assert caption_markdown == test_md_string

    def test_caption_markdown_v2_urled(self):
        test_md_string = (
            r"__Test__ for <*bold*, _ita\_lic_, `\\\`code`, "
            "[links](http://github.com/abc\\\\\\)def), "
            "[text\\-mention](tg://user?id=123456789) and ```\\`\\\\pre```\\. "
            r"[http://google\.com](http://google.com) and _bold *nested in ~strk\>trgh~ "
            "nested in* italic_\\. ```python\nPython pre```\\. ||Spoiled||\\. "
            "![👍](tg://emoji?id=1)\\.\n"
            ">Multiline\n"
            ">block quote\n"
            r">with *nested*\."
            "\n\n>Multiline\n"
            ">expandable\n"
            r">block quote\.||"
            "\n![time](tg://time?unix=964742400)\n"
            "![time\\_formatted](tg://time?unix=964735200&format=r)\n"
        )
        caption_markdown = self.test_message_v2.caption_markdown_v2_urled
        assert caption_markdown == test_md_string

    def test_caption_html_emoji(self):
        caption = b"\\U0001f469\\u200d\\U0001f469\\u200d ABC".decode("unicode-escape")
        expected = b"\\U0001f469\\u200d\\U0001f469\\u200d <b>ABC</b>".decode("unicode-escape")
        bold_entity = MessageEntity(type=MessageEntity.BOLD, offset=7, length=3)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=caption,
            caption_entities=[bold_entity],
        )
        assert expected == message.caption_html

    def test_caption_markdown_emoji(self):
        caption = b"\\U0001f469\\u200d\\U0001f469\\u200d ABC".decode("unicode-escape")
        expected = b"\\U0001f469\\u200d\\U0001f469\\u200d *ABC*".decode("unicode-escape")
        bold_entity = MessageEntity(type=MessageEntity.BOLD, offset=7, length=3)
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=caption,
            caption_entities=[bold_entity],
        )
        assert expected == message.caption_markdown

    @pytest.mark.parametrize(
        "type_",
        argvalues=[
            "caption_markdown",
            "caption_markdown_urled",
        ],
    )
    def test_caption_custom_emoji_md_v1(self, type_, recwarn):
        caption = "Look a custom emoji: 😎"
        emoji_entity = MessageEntity(
            type=MessageEntity.CUSTOM_EMOJI,
            offset=21,
            length=2,
            custom_emoji_id="5472409228461217725",
        )
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=caption,
            caption_entities=[emoji_entity],
        )
        with pytest.raises(ValueError, match="Custom Emoji entities are not supported for"):
            getattr(message, type_)

    @pytest.mark.parametrize(
        "type_",
        argvalues=[
            "caption_markdown_v2",
            "caption_markdown_v2_urled",
        ],
    )
    def test_caption_custom_emoji_md_v2(self, type_):
        caption = "Look a custom emoji: 😎"
        expected = "Look a custom emoji: ![😎](tg://emoji?id=5472409228461217725)"
        emoji_entity = MessageEntity(
            type=MessageEntity.CUSTOM_EMOJI,
            offset=21,
            length=2,
            custom_emoji_id="5472409228461217725",
        )
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=caption,
            caption_entities=[emoji_entity],
        )
        assert expected == message[type_]

    @pytest.mark.parametrize(
        "type_",
        argvalues=[
            "caption_html",
            "caption_html_urled",
        ],
    )
    def test_caption_custom_emoji_html(self, type_):
        caption = "Look a custom emoji: 😎"
        expected = 'Look a custom emoji: <tg-emoji emoji-id="5472409228461217725">😎</tg-emoji>'
        emoji_entity = MessageEntity(
            type=MessageEntity.CUSTOM_EMOJI,
            offset=21,
            length=2,
            custom_emoji_id="5472409228461217725",
        )
        message = Message(
            1,
            from_user=self.from_user,
            date=self.date,
            chat=self.chat,
            caption=caption,
            caption_entities=[emoji_entity],
        )
        assert expected == message[type_]

    async def test_parse_entities_url_emoji(self):
        url = b"http://github.com/?unicode=\\u2713\\U0001f469".decode("unicode-escape")
        text = "some url"
        link_entity = MessageEntity(type=MessageEntity.URL, offset=0, length=8, url=url)
        message = Message(
            1, self.from_user, self.date, self.chat, text=text, entities=[link_entity]
        )
        assert message.parse_entities() == {link_entity: text}
        assert next(iter(message.parse_entities())).url == url

    def test_chat_id(self, message):
        assert message.chat_id == message.chat.id

    def test_id(self, message):
        assert message.message_id == message.id

    @pytest.mark.parametrize("type_", argvalues=[Chat.SUPERGROUP, Chat.CHANNEL])
    def test_link_with_username(self, message, type_):
        message.chat.username = "username"
        message.chat.type = type_
        assert message.link == f"https://t.me/{message.chat.username}/{message.message_id}"

    @pytest.mark.parametrize(
        ("type_", "id_"), argvalues=[(Chat.CHANNEL, -1003), (Chat.SUPERGROUP, -1003)]
    )
    def test_link_with_id(self, message, type_, id_):
        message.chat.username = None
        message.chat.id = id_
        message.chat.type = type_
        # The leading - for group ids/ -100 for supergroup ids isn't supposed to be in the link
        assert message.link == f"https://t.me/c/{3}/{message.message_id}"

    @pytest.mark.parametrize("type_", argvalues=[Chat.SUPERGROUP, Chat.CHANNEL])
    def test_link_with_topics(self, message, type_):
        message.chat.username = None
        message.chat.id = -1003
        message.chat.type = type_
        message.is_topic_message = True
        message.message_thread_id = 123
        assert message.link == f"https://t.me/c/3/{message.message_id}?thread=123"

    @pytest.mark.parametrize("type_", argvalues=[Chat.SUPERGROUP, Chat.CHANNEL])
    def test_link_with_reply(self, message, type_):
        message.chat.username = None
        message.chat.id = -1003
        message.chat.type = type_
        message.reply_to_message = Message(7, self.from_user, self.date, self.chat, text="Reply")
        message.message_thread_id = 123
        assert message.link == f"https://t.me/c/3/{message.message_id}?thread=123"

    @pytest.mark.parametrize(("id_", "username"), argvalues=[(None, "username"), (-3, None)])
    def test_link_private_chats(self, message, id_, username):
        message.chat.type = Chat.PRIVATE
        message.chat.id = id_
        message.chat.username = username
        assert message.link is None
        message.chat.type = Chat.GROUP
        assert message.link is None

    def test_effective_attachment(self, message_params):
        # This list is hard coded on purpose because just using constants.MessageAttachmentType
        # (which is used in Message.effective_message) wouldn't find any mistakes
        expected_attachment_types = [
            "animation",
            "audio",
            "contact",
            "dice",
            "document",
            "game",
            "invoice",
            "live_photo",
            "location",
            "paid_media",
            "passport_data",
            "photo",
            "poll",
            "sticker",
            "story",
            "successful_payment",
            "video",
            "video_note",
            "voice",
            "venue",
            "widget",
        ]

        for _ in range(3):
            # We run the same test multiple times to make sure that the caching is tested

            attachment = message_params.effective_attachment
            if attachment:
                condition = any(
                    message_params[message_type] is attachment
                    for message_type in expected_attachment_types
                )
                assert condition, "Got effective_attachment for unexpected type"
            else:
                condition = any(
                    message_params[message_type] for message_type in expected_attachment_types
                )
                assert not condition, "effective_attachment was None even though it should not be"

    def test_compute_quote_position_and_entities_false_index(self, message):
        message.text = "AA"
        with pytest.raises(
            ValueError,
            match="You requested the 5-th occurrence of 'A', but this text appears only 2 times",
        ):
            message.compute_quote_position_and_entities("A", 5)

    def test_compute_quote_position_and_entities_no_text_or_caption(self, message):
        message.text = None
        message.caption = None
        with pytest.raises(
            RuntimeError,
            match="This message has neither text nor caption\\.",
        ):
            message.compute_quote_position_and_entities("A", 5)

    @pytest.mark.parametrize(
        ("text", "quote", "index", "expected"),
        argvalues=[
            ("AA", "A", None, 0),
            ("AA", "A", 0, 0),
            ("AA", "A", 1, 1),
            ("ABC ABC ABC ABC", "ABC", None, 0),
            ("ABC ABC ABC ABC", "ABC", 0, 0),
            ("ABC ABC ABC ABC", "ABC", 3, 12),
            ("👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧", "👨‍👨‍👧", 0, 0),
            ("👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧", "👨‍👨‍👧", 3, 24),
            ("👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧", "👨", 1, 3),
            ("👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧👨‍👨‍👧", "👧", 2, 22),
        ],
    )
    @pytest.mark.parametrize("caption", [True, False])
    def test_compute_quote_position_and_entities_position(
        self, message, text, quote, index, expected, caption
    ):
        if caption:
            message.caption = text
            message.text = None
        else:
            message.text = text
            message.caption = None

        assert message.compute_quote_position_and_entities(quote, index)[0] == expected

    def test_compute_quote_position_and_entities_entities(self, message):
        message.text = "A A A"
        message.entities = ()
        assert message.compute_quote_position_and_entities("A", 0)[1] is None

        message.entities = (
            # covers complete string
            MessageEntity(type=MessageEntity.BOLD, offset=0, length=6),
            # covers first 2 As only
            MessageEntity(type=MessageEntity.ITALIC, offset=0, length=3),
            # covers second 2 As only
            MessageEntity(type=MessageEntity.UNDERLINE, offset=2, length=3),
            # covers middle A only
            MessageEntity(type=MessageEntity.STRIKETHROUGH, offset=2, length=1),
            # covers only whitespace, should be ignored
            MessageEntity(type=MessageEntity.CODE, offset=1, length=1),
        )

        assert message.compute_quote_position_and_entities("A", 0)[1] == (
            MessageEntity(type=MessageEntity.BOLD, offset=0, length=1),
            MessageEntity(type=MessageEntity.ITALIC, offset=0, length=1),
        )

        assert message.compute_quote_position_and_entities("A", 1)[1] == (
            MessageEntity(type=MessageEntity.BOLD, offset=0, length=1),
            MessageEntity(type=MessageEntity.ITALIC, offset=0, length=1),
            MessageEntity(type=MessageEntity.UNDERLINE, offset=0, length=1),
            MessageEntity(type=MessageEntity.STRIKETHROUGH, offset=0, length=1),
        )

        assert message.compute_quote_position_and_entities("A", 2)[1] == (
            MessageEntity(type=MessageEntity.BOLD, offset=0, length=1),
            MessageEntity(type=MessageEntity.UNDERLINE, offset=0, length=1),
        )

    @pytest.mark.parametrize(
        ("target_chat_id", "expected", "ephemeral_message_id"),
        [
            (None, 3, None),
            (3, 3, None),
            (-1003, -1003, None),
            ("@username", "@username", None),
            (None, 3, 31),
        ],
    )
    def test_build_reply_arguments_chat_id_and_message_id(
        self, message, target_chat_id, expected, ephemeral_message_id
    ):
        message.chat.id = 3
        message.text = "Hello!"
        message.ephemeral_message_id = ephemeral_message_id
        if ephemeral_message_id is not None:
            message.message_id = 0

        args = message.build_reply_arguments(quote="Hello", target_chat_id=target_chat_id)
        assert args["chat_id"] == expected
        params = args["reply_parameters"]
        assert params.chat_id == (None if expected == 3 else 3)
        assert params.message_id == (message.message_id if ephemeral_message_id is None else None)
        assert params.ephemeral_message_id == ephemeral_message_id
        assert params.quote == "Hello"
        assert params.quote_position == 0

    @pytest.mark.parametrize(
        ("target_chat_id", "message_thread_id", "expected"),
        argvalues=[
            (None, None, True),
            (None, 123, True),
            (None, 0, False),
            (None, -1, False),
            (3, None, True),
            (3, 123, True),
            (3, 0, False),
            (3, -1, False),
            (-1003, None, False),
            (-1003, 123, False),
            (-1003, 0, False),
            (-1003, -1, False),
            ("@username", None, True),
            ("@username", 123, True),
            ("@username", 0, False),
            ("@username", -1, False),
            ("@other_username", None, False),
            ("@other_username", 123, False),
            ("@other_username", 0, False),
            ("@other_username", -1, False),
        ],
    )
    def test_build_reply_arguments_aswr(
        self, message, target_chat_id, message_thread_id, expected
    ):
        message.chat.id = 3
        message.chat.username = "username"
        message.message_thread_id = 123
        assert (
            message.build_reply_arguments(
                target_chat_id=target_chat_id, message_thread_id=message_thread_id
            )["reply_parameters"].allow_sending_without_reply
            is not None
        ) == expected

        assert (
            message.build_reply_arguments(
                target_chat_id=target_chat_id,
                message_thread_id=message_thread_id,
                allow_sending_without_reply="custom",
            )["reply_parameters"].allow_sending_without_reply
        ) == ("custom" if expected else None)

    def test_build_reply_arguments_quote(self, message, monkeypatch):
        reply_parameters = message.build_reply_arguments()["reply_parameters"]
        assert reply_parameters.quote is None
        assert reply_parameters.quote_entities == ()
        assert reply_parameters.quote_position is None
        assert not reply_parameters.quote_parse_mode

        quote_obj = object()
        quote_index = object()
        quote_entities = (object(), object())
        quote_position = object()

        def mock_compute(quote, index):
            if quote is quote_obj and index is quote_index:
                return quote_position, quote_entities
            return False, False

        monkeypatch.setattr(message, "compute_quote_position_and_entities", mock_compute)
        reply_parameters = message.build_reply_arguments(quote=quote_obj, quote_index=quote_index)[
            "reply_parameters"
        ]

        assert reply_parameters.quote is quote_obj
        assert reply_parameters.quote_entities is quote_entities
        assert reply_parameters.quote_position is quote_position
        assert not reply_parameters.quote_parse_mode

    @pytest.mark.parametrize("do_quote", [None, True, False])
    async def test_reply_to_ephemeral_message(self, message, monkeypatch, do_quote):
        message.chat.type = Chat.SUPERGROUP
        message.business_connection_id = None
        message.message_id = 0
        message.ephemeral_message_id = 31
        ephemeral = EphemeralMessageParameters(receiver_user_id=message.from_user.id)

        async def make_assertion(url, request_data, **kwargs):
            params = request_data.parameters
            assert params["ephemeral_message_parameters"] == ephemeral.to_dict()
            if do_quote is False:
                assert "reply_parameters" not in params
            else:
                assert params["reply_parameters"] == {"ephemeral_message_id": 31}
            return message.to_dict()

        monkeypatch.setattr(message.get_bot().request, "post", make_assertion)
        assert await message.reply_text(
            "reply", do_quote=do_quote, ephemeral_message_parameters=ephemeral
        )

    async def test_reply_text(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            text = kwargs["text"] == "test"
            return id_ and text

        assert check_shortcut_signature(
            Message.reply_text,
            Bot.send_message,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_text,
            message.get_bot(),
            "send_message",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_text, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_message", make_assertion)
        assert await message.reply_text("test")
        await self.check_quote_parsing(
            message, message.reply_text, "send_message", ["test"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_text, "send_message", ["test"], monkeypatch
        )

    async def test_reply_markdown(self, monkeypatch, message):
        test_md_string = (
            r"Test for <*bold*, _ita_\__lic_, `code`, "
            "[links](http://github.com/ab_), "
            "[text-mention](tg://user?id=123456789) and ```python\npre```. "
            r"http://google.com/ab\_"
        )

        async def make_assertion(*_, **kwargs):
            cid = kwargs["chat_id"] == message.chat_id
            markdown_text = kwargs["text"] == test_md_string
            markdown_enabled = kwargs["parse_mode"] == ParseMode.MARKDOWN
            return all([cid, markdown_text, markdown_enabled])

        assert check_shortcut_signature(
            Message.reply_markdown,
            Bot.send_message,
            [
                "chat_id",
                "parse_mode",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_text,
            message.get_bot(),
            "send_message",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_text, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        text_markdown = self.test_message.text_markdown
        assert text_markdown == test_md_string

        monkeypatch.setattr(message.get_bot(), "send_message", make_assertion)
        assert await message.reply_markdown(self.test_message.text_markdown)

        await self.check_thread_id_parsing(
            message, message.reply_markdown, "send_message", ["test"], monkeypatch
        )

    async def test_reply_markdown_v2(self, monkeypatch, message):
        test_md_string = (
            r"__Test__ for <*bold*, _ita\_lic_, `\\\`code`, "
            "[links](http://github.com/abc\\\\\\)def), "
            "[text\\-mention](tg://user?id=123456789) and ```\\`\\\\pre```\\. "
            r"http://google\.com and _bold *nested in ~strk\>trgh~ nested in* italic_\. "
            "```python\nPython pre```\\. ||Spoiled||\\. ![👍](tg://emoji?id=1)\\.\n"
            ">Multiline\n"
            ">block quote\n"
            r">with *nested*\."
            "\n\n>Multiline\n"
            ">expandable\n"
            r">block quote\.||"
            "\n![time](tg://time?unix=964742400)\n"
            "![time\\_formatted](tg://time?unix=964735200&format=r)\n"
        )

        async def make_assertion(*_, **kwargs):
            cid = kwargs["chat_id"] == message.chat_id
            markdown_text = kwargs["text"] == test_md_string
            markdown_enabled = kwargs["parse_mode"] == ParseMode.MARKDOWN_V2
            return all([cid, markdown_text, markdown_enabled])

        assert check_shortcut_signature(
            Message.reply_markdown_v2,
            Bot.send_message,
            [
                "chat_id",
                "parse_mode",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_text,
            message.get_bot(),
            "send_message",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_text, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        text_markdown = self.test_message_v2.text_markdown_v2
        assert text_markdown == test_md_string

        monkeypatch.setattr(message.get_bot(), "send_message", make_assertion)
        assert await message.reply_markdown_v2(self.test_message_v2.text_markdown_v2)
        await self.check_quote_parsing(
            message, message.reply_markdown_v2, "send_message", [test_md_string], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_markdown_v2, "send_message", ["test"], monkeypatch
        )

    async def test_reply_html(self, monkeypatch, message):
        test_html_string = (
            "<u>Test</u> for &lt;<b>bold</b>, <i>ita_lic</i>, "
            r"<code>\`code</code>, "
            r'<a href="http://github.com/abc\)def">links</a>, '
            '<a href="tg://user?id=123456789">text-mention</a> and '
            r"<pre>`\pre</pre>. http://google.com "
            "and <i>bold <b>nested in <s>strk&gt;trgh</s> nested in</b> italic</i>. "
            '<pre><code class="python">Python pre</code></pre>. '
            '<span class="tg-spoiler">Spoiled</span>. '
            '<tg-emoji emoji-id="1">👍</tg-emoji>.\n'
            "<blockquote>Multiline\nblock quote\nwith <b>nested</b>.</blockquote>\n\n"
            "<blockquote expandable>Multiline\nexpandable\nblock quote.</blockquote>\n"
            '<tg-time unix="964742400">time</tg-time>\n'
            '<tg-time unix="964735200" format="r">time_formatted</tg-time>\n'
        )

        async def make_assertion(*_, **kwargs):
            cid = kwargs["chat_id"] == message.chat_id
            html_text = kwargs["text"] == test_html_string
            html_enabled = kwargs["parse_mode"] == ParseMode.HTML
            return all([cid, html_text, html_enabled])

        assert check_shortcut_signature(
            Message.reply_html,
            Bot.send_message,
            [
                "chat_id",
                "parse_mode",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_text,
            message.get_bot(),
            "send_message",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_text, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        text_html = self.test_message_v2.text_html
        assert text_html == test_html_string

        monkeypatch.setattr(message.get_bot(), "send_message", make_assertion)
        assert await message.reply_html(self.test_message_v2.text_html)
        await self.check_quote_parsing(
            message, message.reply_html, "send_message", [test_html_string], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_html, "send_message", ["test"], monkeypatch
        )

    async def test_reply_text_draft(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            text = kwargs["text"] == "test"
            return id_ and text

        assert check_shortcut_signature(
            Message.reply_text_draft,
            Bot.send_message_draft,
            ["chat_id"],
            [],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_text_draft,
            message.get_bot(),
            "send_message_draft",
            skip_params=[""],
            shortcut_kwargs=["chat_id"],
        )
        assert await check_defaults_handling(
            message.reply_text_draft, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_message_draft", make_assertion)
        assert await message.reply_text_draft(draft_id=1, text="test")

        await self.check_thread_id_parsing(
            message, message.reply_text_draft, "send_message_draft", [1, "test"], monkeypatch
        )

    async def test_reply_rich_message(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            rich_message = kwargs["rich_message"] == "rich"
            return id_ and rich_message

        assert check_shortcut_signature(
            Message.reply_rich_message,
            Bot.send_rich_message,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_rich_message,
            message.get_bot(),
            "send_rich_message",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_rich_message, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_rich_message", make_assertion)
        assert await message.reply_rich_message(rich_message="rich")
        await self.check_quote_parsing(
            message, message.reply_rich_message, "send_rich_message", ["rich"], monkeypatch
        )
        await self.check_thread_id_parsing(
            message, message.reply_rich_message, "send_rich_message", ["rich"], monkeypatch
        )

    async def test_reply_rich_message_draft(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            rich_message = kwargs["rich_message"] == "rich"
            return id_ and rich_message

        assert check_shortcut_signature(
            Message.reply_rich_message_draft,
            Bot.send_rich_message_draft,
            ["chat_id"],
            [],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_rich_message_draft,
            message.get_bot(),
            "send_rich_message_draft",
            skip_params=[""],
            shortcut_kwargs=["chat_id"],
        )
        assert await check_defaults_handling(
            message.reply_rich_message_draft,
            message.get_bot(),
            no_default_kwargs={"message_thread_id"},
        )

        monkeypatch.setattr(message.get_bot(), "send_rich_message_draft", make_assertion)
        assert await message.reply_rich_message_draft(draft_id=1, rich_message="rich")
        await self.check_thread_id_parsing(
            message,
            message.reply_rich_message_draft,
            "send_rich_message_draft",
            [1, "rich"],
            monkeypatch,
        )

    async def test_reply_media_group(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            media = kwargs["media"] == "reply_media_group"
            return id_ and media

        assert check_shortcut_signature(
            Message.reply_media_group,
            Bot.send_media_group,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_media_group,
            message.get_bot(),
            "send_media_group",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_media_group, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_media_group", make_assertion)
        assert await message.reply_media_group(media="reply_media_group")
        await self.check_quote_parsing(
            message,
            message.reply_media_group,
            "send_media_group",
            ["reply_media_group"],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message,
            message.reply_media_group,
            "send_media_group",
            ["reply_media_group"],
            monkeypatch,
        )

    async def test_reply_photo(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            photo = kwargs["photo"] == "test_photo"
            return id_ and photo

        assert check_shortcut_signature(
            Message.reply_photo,
            Bot.send_photo,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_photo,
            message.get_bot(),
            "send_photo",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_photo, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_photo", make_assertion)
        assert await message.reply_photo(photo="test_photo")
        await self.check_quote_parsing(
            message, message.reply_photo, "send_photo", ["test_photo"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_photo, "send_photo", ["test_photo"], monkeypatch
        )

    async def test_reply_live_photo(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            live_photo = kwargs["live_photo"] == "test_live_photo"
            photo = kwargs["photo"] == "test_photo"
            return id_ and live_photo and photo

        assert check_shortcut_signature(
            Message.reply_live_photo,
            Bot.send_live_photo,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_live_photo,
            message.get_bot(),
            "send_live_photo",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_live_photo, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_live_photo", make_assertion)
        assert await message.reply_live_photo(live_photo="test_live_photo", photo="test_photo")
        await self.check_quote_parsing(
            message,
            message.reply_live_photo,
            "send_live_photo",
            ["test_live_photo", "test_photo"],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message,
            message.reply_live_photo,
            "send_live_photo",
            ["test_live_photo", "test_photo"],
            monkeypatch,
        )

    async def test_reply_audio(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            audio = kwargs["audio"] == "test_audio"
            return id_ and audio

        assert check_shortcut_signature(
            Message.reply_audio,
            Bot.send_audio,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_audio,
            message.get_bot(),
            "send_audio",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_audio, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_audio", make_assertion)
        assert await message.reply_audio(audio="test_audio")
        await self.check_quote_parsing(
            message, message.reply_audio, "send_audio", ["test_audio"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_audio, "send_audio", ["test_audio"], monkeypatch
        )

    async def test_reply_document(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            document = kwargs["document"] == "test_document"
            return id_ and document

        assert check_shortcut_signature(
            Message.reply_document,
            Bot.send_document,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_document,
            message.get_bot(),
            "send_document",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_document, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_document", make_assertion)
        assert await message.reply_document(document="test_document")
        await self.check_quote_parsing(
            message, message.reply_document, "send_document", ["test_document"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_document, "send_document", ["test_document"], monkeypatch
        )

    async def test_reply_animation(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            animation = kwargs["animation"] == "test_animation"
            return id_ and animation

        assert check_shortcut_signature(
            Message.reply_animation,
            Bot.send_animation,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_animation,
            message.get_bot(),
            "send_animation",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_animation, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_animation", make_assertion)
        assert await message.reply_animation(animation="test_animation")
        await self.check_quote_parsing(
            message, message.reply_animation, "send_animation", ["test_animation"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_animation, "send_animation", ["test_animation"], monkeypatch
        )

    async def test_reply_sticker(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            sticker = kwargs["sticker"] == "test_sticker"
            return id_ and sticker

        assert check_shortcut_signature(
            Message.reply_sticker,
            Bot.send_sticker,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_sticker,
            message.get_bot(),
            "send_sticker",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_sticker, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_sticker", make_assertion)
        assert await message.reply_sticker(sticker="test_sticker")
        await self.check_quote_parsing(
            message, message.reply_sticker, "send_sticker", ["test_sticker"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_sticker, "send_sticker", ["test_sticker"], monkeypatch
        )

    async def test_reply_video(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            video = kwargs["video"] == "test_video"
            return id_ and video

        assert check_shortcut_signature(
            Message.reply_video,
            Bot.send_video,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_video,
            message.get_bot(),
            "send_video",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_video, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_video", make_assertion)
        assert await message.reply_video(video="test_video")
        await self.check_quote_parsing(
            message, message.reply_video, "send_video", ["test_video"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_video, "send_video", ["test_video"], monkeypatch
        )

    async def test_reply_video_note(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            video_note = kwargs["video_note"] == "test_video_note"
            return id_ and video_note

        assert check_shortcut_signature(
            Message.reply_video_note,
            Bot.send_video_note,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_video_note,
            message.get_bot(),
            "send_video_note",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_video_note, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_video_note", make_assertion)
        assert await message.reply_video_note(video_note="test_video_note")
        await self.check_quote_parsing(
            message, message.reply_video_note, "send_video_note", ["test_video_note"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_video_note, "send_video_note", ["test_video_note"], monkeypatch
        )

    async def test_reply_voice(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            voice = kwargs["voice"] == "test_voice"
            return id_ and voice

        assert check_shortcut_signature(
            Message.reply_voice,
            Bot.send_voice,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_voice,
            message.get_bot(),
            "send_voice",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_voice, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_voice", make_assertion)
        assert await message.reply_voice(voice="test_voice")
        await self.check_quote_parsing(
            message, message.reply_voice, "send_voice", ["test_voice"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_voice, "send_voice", ["test_voice"], monkeypatch
        )

    async def test_reply_location(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            location = kwargs["location"] == "test_location"
            return id_ and location

        assert check_shortcut_signature(
            Message.reply_location,
            Bot.send_location,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_location,
            message.get_bot(),
            "send_location",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_location, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_location", make_assertion)
        assert await message.reply_location(location="test_location")
        await self.check_quote_parsing(
            message, message.reply_location, "send_location", ["test_location"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_location, "send_location", ["test_location"], monkeypatch
        )

    async def test_reply_venue(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            venue = kwargs["venue"] == "test_venue"
            return id_ and venue

        assert check_shortcut_signature(
            Message.reply_venue,
            Bot.send_venue,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_venue,
            message.get_bot(),
            "send_venue",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_venue, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_venue", make_assertion)
        assert await message.reply_venue(venue="test_venue")
        await self.check_quote_parsing(
            message, message.reply_venue, "send_venue", ["test_venue"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_venue, "send_venue", ["test_venue"], monkeypatch
        )

    async def test_reply_contact(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            contact = kwargs["contact"] == "test_contact"
            return id_ and contact

        assert check_shortcut_signature(
            Message.reply_contact,
            Bot.send_contact,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_contact,
            message.get_bot(),
            "send_contact",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_contact, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_contact", make_assertion)
        assert await message.reply_contact(contact="test_contact")
        await self.check_quote_parsing(
            message, message.reply_contact, "send_contact", ["test_contact"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_contact, "send_contact", ["test_contact"], monkeypatch
        )

    async def test_reply_poll(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            question = kwargs["question"] == "test_poll"
            options = kwargs["options"] == ["1", "2", "3"]
            return id_ and question and options

        assert check_shortcut_signature(
            Message.reply_poll,
            Bot.send_poll,
            ["chat_id", "reply_to_message_id", "business_connection_id"],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_poll,
            message.get_bot(),
            "send_poll",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_poll, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_poll", make_assertion)
        assert await message.reply_poll(question="test_poll", options=["1", "2", "3"])
        await self.check_quote_parsing(
            message, message.reply_poll, "send_poll", ["test_poll", ["1", "2", "3"]], monkeypatch
        )

        await self.check_thread_id_parsing(
            message, message.reply_poll, "send_poll", ["test_poll", ["1", "2", "3"]], monkeypatch
        )

    async def test_reply_widget(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            html = kwargs["html"] == "<b>widget</b>"
            return id_ and html

        assert check_shortcut_signature(
            Message.reply_widget,
            Bot.send_widget,
            ["chat_id", "reply_to_message_id"],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_widget,
            message.get_bot(),
            "send_widget",
            skip_params=["reply_to_message_id"],
        )
        assert await check_defaults_handling(
            message.reply_widget, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_widget", make_assertion)
        assert await message.reply_widget(html="<b>widget</b>")
        await self.check_quote_parsing(
            message,
            message.reply_widget,
            "send_widget",
            ["<b>widget</b>"],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message, message.reply_widget, "send_widget", ["<b>widget</b>"], monkeypatch
        )

    async def test_reply_shared_widget(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            widget_id = kwargs["widget_id"] == "widget_id"
            return id_ and widget_id

        assert check_shortcut_signature(
            Message.reply_shared_widget,
            Bot.send_shared_widget,
            ["chat_id", "reply_to_message_id"],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_shared_widget,
            message.get_bot(),
            "send_shared_widget",
            skip_params=["reply_to_message_id"],
        )
        assert await check_defaults_handling(
            message.reply_shared_widget, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_shared_widget", make_assertion)
        assert await message.reply_shared_widget(widget_id="widget_id")
        await self.check_quote_parsing(
            message,
            message.reply_shared_widget,
            "send_shared_widget",
            ["widget_id"],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message, message.reply_shared_widget, "send_shared_widget", ["widget_id"], monkeypatch
        )

    async def test_reply_dice(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            contact = kwargs["disable_notification"] is True
            return id_ and contact

        assert check_shortcut_signature(
            Message.reply_dice,
            Bot.send_dice,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_dice,
            message.get_bot(),
            "send_dice",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_dice, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_dice", make_assertion)
        assert await message.reply_dice(disable_notification=True)
        await self.check_quote_parsing(
            message,
            message.reply_dice,
            "send_dice",
            [],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message, message.reply_dice, "send_dice", [], monkeypatch
        )

    async def test_reply_checklist(self, monkeypatch, message):
        checklist = InputChecklist(title="My Checklist", tasks=[InputChecklistTask(1, "Task 1")])

        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["business_connection_id"] == message.business_connection_id
                and kwargs["checklist"] == checklist
                and kwargs["disable_notification"] is True
            )

        assert check_shortcut_signature(
            Message.reply_checklist,
            Bot.send_checklist,
            ["chat_id", "business_connection_id", "reply_to_message_id"],
            ["do_quote", "reply_to_message_id"],
        )
        assert await check_shortcut_call(
            message.reply_checklist,
            message.get_bot(),
            "send_checklist",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.reply_checklist, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "send_checklist", make_assertion)
        assert await message.reply_checklist(checklist, disable_notification=True)
        await self.check_quote_parsing(
            message,
            message.reply_checklist,
            "send_checklist",
            [checklist, True],
            monkeypatch,
        )

    async def test_reply_action(self, monkeypatch, message: Message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            action = kwargs["action"] == ChatAction.TYPING
            return id_ and action

        assert check_shortcut_signature(
            Message.reply_chat_action,
            Bot.send_chat_action,
            ["chat_id", "reply_to_message_id", "business_connection_id"],
            [],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_chat_action,
            message.get_bot(),
            "send_chat_action",
            shortcut_kwargs=["business_connection_id"],
        )
        assert await check_defaults_handling(
            message.reply_chat_action, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_chat_action", make_assertion)
        assert await message.reply_chat_action(action=ChatAction.TYPING)

        await self.check_thread_id_parsing(
            message,
            message.reply_chat_action,
            "send_chat_action",
            [ChatAction.TYPING],
            monkeypatch,
        )

    async def test_reply_game(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id and kwargs["game_short_name"] == "test_game"
            )

        assert check_shortcut_signature(
            Message.reply_game,
            Bot.send_game,
            ["chat_id", "reply_to_message_id", "business_connection_id"],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_game,
            message.get_bot(),
            "send_game",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["business_connection_id"],
        )
        assert await check_defaults_handling(
            message.reply_game, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_game", make_assertion)
        assert await message.reply_game(game_short_name="test_game")
        await self.check_quote_parsing(
            message, message.reply_game, "send_game", ["test_game"], monkeypatch
        )

        await self.check_thread_id_parsing(
            message,
            message.reply_game,
            "send_game",
            ["test_game"],
            monkeypatch,
        )

    async def test_reply_invoice(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            title = kwargs["title"] == "title"
            description = kwargs["description"] == "description"
            payload = kwargs["payload"] == "payload"
            provider_token = kwargs["provider_token"] == "provider_token"
            currency = kwargs["currency"] == "currency"
            prices = kwargs["prices"] == "prices"
            args = title and description and payload and provider_token and currency and prices
            return kwargs["chat_id"] == message.chat_id and args

        assert check_shortcut_signature(
            Message.reply_invoice,
            Bot.send_invoice,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_invoice,
            message.get_bot(),
            "send_invoice",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_invoice, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_invoice", make_assertion)
        assert await message.reply_invoice(
            "title",
            "description",
            "payload",
            "currency",
            "prices",
            "provider_token",
        )
        await self.check_quote_parsing(
            message,
            message.reply_invoice,
            "send_invoice",
            ["title", "description", "payload", "provider_token", "currency", "prices"],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message,
            message.reply_invoice,
            "send_invoice",
            ["title", "description", "payload", "provider_token", "currency", "prices"],
            monkeypatch,
        )

    @pytest.mark.parametrize(("disable_notification", "protected"), [(False, True), (True, False)])
    async def test_forward(self, monkeypatch, message, disable_notification, protected):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == 123456
            from_chat = kwargs["from_chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            notification = kwargs["disable_notification"] == disable_notification
            protected_cont = kwargs["protect_content"] == protected
            return chat_id and from_chat and message_id and notification and protected_cont

        assert check_shortcut_signature(
            Message.forward,
            Bot.forward_message,
            ["from_chat_id", "message_id", "direct_messages_topic_id"],
            [],
        )
        assert await check_shortcut_call(
            message.forward,
            message.get_bot(),
            "forward_message",
            shortcut_kwargs=["direct_messages_topic_id"],
        )
        assert await check_defaults_handling(message.forward, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "forward_message", make_assertion)
        assert await message.forward(
            123456, disable_notification=disable_notification, protect_content=protected
        )
        assert not await message.forward(635241)

    @pytest.mark.parametrize(("disable_notification", "protected"), [(True, False), (False, True)])
    async def test_copy(self, monkeypatch, message, disable_notification, protected):
        keyboard = [[1, 2]]

        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == 123456
            from_chat = kwargs["from_chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            notification = kwargs["disable_notification"] == disable_notification
            protected_cont = kwargs["protect_content"] == protected
            if kwargs.get("reply_markup") is not None:
                reply_markup = kwargs["reply_markup"] is keyboard
            else:
                reply_markup = True
            return (
                chat_id
                and from_chat
                and message_id
                and notification
                and reply_markup
                and protected_cont
            )

        assert check_shortcut_signature(
            Message.copy,
            Bot.copy_message,
            ["from_chat_id", "message_id", "direct_messages_topic_id"],
            [],
        )
        assert await check_shortcut_call(
            message.copy,
            message.get_bot(),
            "copy_message",
            shortcut_kwargs=["direct_messages_topic_id"],
        )
        assert await check_defaults_handling(message.copy, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "copy_message", make_assertion)
        assert await message.copy(
            123456, disable_notification=disable_notification, protect_content=protected
        )
        assert await message.copy(
            123456,
            reply_markup=keyboard,
            disable_notification=disable_notification,
            protect_content=protected,
        )
        assert not await message.copy(635241)

    @pytest.mark.parametrize(("disable_notification", "protected"), [(True, False), (False, True)])
    async def test_reply_copy(self, monkeypatch, message, disable_notification, protected):
        keyboard = [[1, 2]]

        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["from_chat_id"] == 123456
            from_chat = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == 456789
            notification = kwargs["disable_notification"] == disable_notification
            is_protected = kwargs["protect_content"] == protected
            if kwargs.get("reply_markup") is not None:
                reply_markup = kwargs["reply_markup"] is keyboard
            else:
                reply_markup = True
            return (
                chat_id
                and from_chat
                and message_id
                and notification
                and reply_markup
                and is_protected
            )

        assert check_shortcut_signature(
            Message.reply_copy,
            Bot.copy_message,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.copy,
            message.get_bot(),
            "copy_message",
            shortcut_kwargs=["direct_messages_topic_id"],
        )
        assert await check_defaults_handling(message.copy, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "copy_message", make_assertion)
        assert await message.reply_copy(
            123456, 456789, disable_notification=disable_notification, protect_content=protected
        )
        assert await message.reply_copy(
            123456,
            456789,
            reply_markup=keyboard,
            disable_notification=disable_notification,
            protect_content=protected,
        )
        await self.check_quote_parsing(
            message,
            message.reply_copy,
            "copy_message",
            [123456, 456789],
            monkeypatch,
        )

        await self.check_thread_id_parsing(
            message,
            message.reply_copy,
            "copy_message",
            [123456, 456789],
            monkeypatch,
        )

    async def test_reply_paid_media(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            id_ = kwargs["chat_id"] == message.chat_id
            media = kwargs["media"][0].media == "media"
            star_count = kwargs["star_count"] == 5
            return id_ and media and star_count

        assert check_shortcut_signature(
            Message.reply_paid_media,
            Bot.send_paid_media,
            [
                "chat_id",
                "reply_to_message_id",
                "business_connection_id",
                "direct_messages_topic_id",
            ],
            ["do_quote", "reply_to_message_id"],
            annotation_overrides={"message_thread_id": (ODVInput[int], DEFAULT_NONE)},
        )
        assert await check_shortcut_call(
            message.reply_paid_media,
            message.get_bot(),
            "send_paid_media",
            skip_params=["reply_to_message_id"],
            shortcut_kwargs=["business_connection_id", "direct_messages_topic_id"],
        )
        assert await check_defaults_handling(
            message.reply_paid_media, message.get_bot(), no_default_kwargs={"message_thread_id"}
        )

        monkeypatch.setattr(message.get_bot(), "send_paid_media", make_assertion)
        assert await message.reply_paid_media(
            star_count=5, media=[InputPaidMediaPhoto(media="media")]
        )
        await self.check_quote_parsing(
            message,
            message.reply_paid_media,
            "send_paid_media",
            ["test", [InputPaidMediaPhoto(media="media")]],
            monkeypatch,
        )

    @pytest.mark.parametrize("field", ["text", "caption", "media", "reply_markup"])
    async def test_edit_ephemeral(self, offline_ephemeral_message, monkeypatch, field):
        message = offline_ephemeral_message
        shortcut_name = f"edit_ephemeral_{field}"
        shortcut = getattr(message, shortcut_name)
        bot_method = f"edit_ephemeral_message_{field}"
        bot = message.get_bot()

        assert check_shortcut_signature(
            getattr(Message, shortcut_name),
            getattr(Bot, bot_method),
            ["chat_id", "receiver_user_id", "ephemeral_message_id"],
            [],
        )
        assert await check_shortcut_call(shortcut, bot, bot_method)
        assert await check_defaults_handling(shortcut, bot)

        async def make_assertion(**kwargs):
            assert kwargs["chat_id"] == message.chat_id
            assert kwargs["receiver_user_id"] == message.receiver_user.id
            assert kwargs["ephemeral_message_id"] == message.ephemeral_message_id
            assert kwargs[field] == "new"
            return True

        monkeypatch.setattr(bot, bot_method, make_assertion)
        assert await shortcut("new") is True

    async def test_ephemeral_shortcut_missing_ids(self, message):
        with pytest.raises(RuntimeError, match="ephemeral_message_id"):
            await message.edit_ephemeral_text("edited")

        message.message_id = 0
        message.ephemeral_message_id = 31
        with pytest.raises(RuntimeError, match="receiver_user"):
            await message.delete()

    async def test_edit_text(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            text = kwargs["text"] == "test"
            return chat_id and message_id and text

        assert check_shortcut_signature(
            Message.edit_text,
            Bot.edit_message_text,
            ["chat_id", "message_id", "inline_message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_text,
            message.get_bot(),
            "edit_message_text",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.edit_text, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_text", make_assertion)
        assert await message.edit_text(text="test")

    async def test_edit_caption(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            caption = kwargs["caption"] == "new caption"
            return chat_id and message_id and caption

        assert check_shortcut_signature(
            Message.edit_caption,
            Bot.edit_message_caption,
            ["chat_id", "message_id", "inline_message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_caption,
            message.get_bot(),
            "edit_message_caption",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.edit_caption, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_caption", make_assertion)
        assert await message.edit_caption(caption="new caption")

    async def test_edit_widget_data(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_id"] == message.message_id
                and kwargs["public_data"] == "public"
                and kwargs["chat_data"] == "chat"
            )

        assert check_shortcut_signature(
            Message.edit_widget_data,
            Bot.edit_message_widget_data,
            ["chat_id", "message_id", "inline_message_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_widget_data,
            message.get_bot(),
            "edit_message_widget_data",
            shortcut_kwargs=["chat_id", "message_id"],
            skip_params=["inline_message_id"],
        )
        assert await check_defaults_handling(message.edit_widget_data, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_widget_data", make_assertion)
        assert await message.edit_widget_data(public_data="public", chat_data="chat")

    async def test_edit_checklist(self, monkeypatch, message):
        checklist = InputChecklist(title="My Checklist", tasks=[InputChecklistTask(1, "Task 1")])

        async def make_assertion(*_, **kwargs):
            return (
                kwargs["business_connection_id"] == message.business_connection_id
                and kwargs["chat_id"] == message.chat_id
                and kwargs["message_id"] == message.message_id
                and kwargs["checklist"] == checklist
            )

        assert check_shortcut_signature(
            Message.edit_checklist,
            Bot.edit_message_checklist,
            ["chat_id", "message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_checklist,
            message.get_bot(),
            "edit_message_checklist",
            shortcut_kwargs=["chat_id", "message_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.edit_checklist, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_checklist", make_assertion)
        assert await message.edit_checklist(checklist=checklist)

    async def test_edit_media(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            media = kwargs["media"] == "my_media"
            return chat_id and message_id and media

        assert check_shortcut_signature(
            Message.edit_media,
            Bot.edit_message_media,
            ["chat_id", "message_id", "inline_message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_media,
            message.get_bot(),
            "edit_message_media",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.edit_media, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_media", make_assertion)
        assert await message.edit_media("my_media")

    async def test_edit_reply_markup(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            reply_markup = kwargs["reply_markup"] == [["1", "2"]]
            return chat_id and message_id and reply_markup

        assert check_shortcut_signature(
            Message.edit_reply_markup,
            Bot.edit_message_reply_markup,
            ["chat_id", "message_id", "inline_message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_reply_markup,
            message.get_bot(),
            "edit_message_reply_markup",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.edit_reply_markup, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_reply_markup", make_assertion)
        assert await message.edit_reply_markup(reply_markup=[["1", "2"]])

    async def test_edit_live_location(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            latitude = kwargs["latitude"] == 1
            longitude = kwargs["longitude"] == 2
            live = kwargs["live_period"] == 900
            return chat_id and message_id and longitude and latitude and live

        assert check_shortcut_signature(
            Message.edit_live_location,
            Bot.edit_message_live_location,
            ["chat_id", "message_id", "inline_message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.edit_live_location,
            message.get_bot(),
            "edit_message_live_location",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.edit_live_location, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_message_live_location", make_assertion)
        assert await message.edit_live_location(latitude=1, longitude=2, live_period=900)

    async def test_stop_live_location(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            return chat_id and message_id

        assert check_shortcut_signature(
            Message.stop_live_location,
            Bot.stop_message_live_location,
            ["chat_id", "message_id", "inline_message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.stop_live_location,
            message.get_bot(),
            "stop_message_live_location",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.stop_live_location, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "stop_message_live_location", make_assertion)
        assert await message.stop_live_location()

    async def test_set_game_score(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            user_id = kwargs["user_id"] == 1
            score = kwargs["score"] == 2
            return chat_id and message_id and user_id and score

        assert check_shortcut_signature(
            Message.set_game_score,
            Bot.set_game_score,
            ["chat_id", "message_id", "inline_message_id"],
            [],
        )
        assert await check_shortcut_call(
            message.set_game_score,
            message.get_bot(),
            "set_game_score",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id"],
        )
        assert await check_defaults_handling(message.set_game_score, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "set_game_score", make_assertion)
        assert await message.set_game_score(user_id=1, score=2)

    async def test_get_game_high_scores(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            user_id = kwargs["user_id"] == 1
            return chat_id and message_id and user_id

        assert check_shortcut_signature(
            Message.get_game_high_scores,
            Bot.get_game_high_scores,
            ["chat_id", "message_id", "inline_message_id"],
            [],
        )
        assert await check_shortcut_call(
            message.get_game_high_scores,
            message.get_bot(),
            "get_game_high_scores",
            skip_params=["inline_message_id"],
            shortcut_kwargs=["message_id", "chat_id"],
        )
        assert await check_defaults_handling(message.get_game_high_scores, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "get_game_high_scores", make_assertion)
        assert await message.get_game_high_scores(user_id=1)

    @pytest.mark.parametrize(
        "bot_method",
        [Bot.delete_message, Bot.delete_business_messages, Bot.delete_ephemeral_message],
    )
    async def test_delete(self, monkeypatch, message, offline_ephemeral_message, bot_method):
        if bot_method is Bot.delete_business_messages:
            expected = {
                "business_connection_id": message.business_connection_id,
                "message_ids": [message.message_id],
            }
        elif bot_method is Bot.delete_ephemeral_message:
            message = offline_ephemeral_message
            expected = {
                "chat_id": message.chat_id,
                "receiver_user_id": message.receiver_user.id,
                "ephemeral_message_id": message.ephemeral_message_id,
            }
        else:
            message.business_connection_id = None
            expected = {"chat_id": message.chat_id, "message_id": message.message_id}

        bot = message.get_bot()
        assert check_shortcut_signature(Message.delete, bot_method, list(expected), [])
        assert await check_shortcut_call(message.delete, bot, bot_method.__name__)
        assert await check_defaults_handling(message.delete, bot)

        async def make_assertion(url, request_data, **kwargs):
            assert url.endswith(f"/{to_camel_case(bot_method.__name__)}")
            assert request_data.parameters == expected
            return True

        monkeypatch.setattr(bot.request, "post", make_assertion)
        assert await message.delete() is True

    async def test_stop_poll(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            return chat_id and message_id

        assert check_shortcut_signature(
            Message.stop_poll,
            Bot.stop_poll,
            ["chat_id", "message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.stop_poll,
            message.get_bot(),
            "stop_poll",
            shortcut_kwargs=["business_connection_id"],
        )
        assert await check_defaults_handling(message.stop_poll, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "stop_poll", make_assertion)
        assert await message.stop_poll()

    async def test_pin(self, monkeypatch, message):
        async def make_assertion(*args, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            return chat_id and message_id

        assert check_shortcut_signature(
            Message.pin,
            Bot.pin_chat_message,
            ["chat_id", "message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.pin,
            message.get_bot(),
            "pin_chat_message",
            shortcut_kwargs=["chat_id", "message_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.pin, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "pin_chat_message", make_assertion)
        assert await message.pin()

    async def test_unpin(self, monkeypatch, message):
        async def make_assertion(*args, **kwargs):
            chat_id = kwargs["chat_id"] == message.chat_id
            message_id = kwargs["message_id"] == message.message_id
            return chat_id and message_id

        assert check_shortcut_signature(
            Message.unpin,
            Bot.unpin_chat_message,
            ["chat_id", "message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.unpin,
            message.get_bot(),
            "unpin_chat_message",
            shortcut_kwargs=["chat_id", "message_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.unpin, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "unpin_chat_message", make_assertion)
        assert await message.unpin()

    @pytest.mark.parametrize(
        ("default_quote", "chat_type", "expected"),
        [
            (False, Chat.PRIVATE, False),
            (None, Chat.PRIVATE, False),
            (True, Chat.PRIVATE, True),
            (False, Chat.GROUP, False),
            (None, Chat.GROUP, True),
            (True, Chat.GROUP, True),
            (False, Chat.SUPERGROUP, False),
            (None, Chat.SUPERGROUP, True),
            (True, Chat.SUPERGROUP, True),
            (False, Chat.CHANNEL, False),
            (None, Chat.CHANNEL, True),
            (True, Chat.CHANNEL, True),
        ],
    )
    async def test_default_do_quote(
        self, offline_bot, message, default_quote, chat_type, expected, monkeypatch
    ):
        original_bot = message.get_bot()
        temp_bot = PytestExtBot(token=offline_bot.token, defaults=Defaults(do_quote=default_quote))
        message.set_bot(temp_bot)

        async def make_assertion(*_, **kwargs):
            reply_parameters = kwargs.get("reply_parameters") or ReplyParameters(message_id=False)
            condition = reply_parameters.message_id == message.message_id
            return condition == expected

        monkeypatch.setattr(message.get_bot(), "send_message", make_assertion)

        try:
            message.chat.type = chat_type
            assert await message.reply_text("test")
        finally:
            message.set_bot(original_bot)

    async def test_edit_forum_topic(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_thread_id"] == message.message_thread_id
                and kwargs["name"] == "New Name"
                and kwargs["icon_custom_emoji_id"] == "12345"
            )

        assert check_shortcut_signature(
            Message.edit_forum_topic, Bot.edit_forum_topic, ["chat_id", "message_thread_id"], []
        )
        assert await check_shortcut_call(
            message.edit_forum_topic,
            message.get_bot(),
            "edit_forum_topic",
            shortcut_kwargs=["chat_id", "message_thread_id"],
        )
        assert await check_defaults_handling(message.edit_forum_topic, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "edit_forum_topic", make_assertion)
        assert await message.edit_forum_topic(name="New Name", icon_custom_emoji_id="12345")

    async def test_close_forum_topic(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_thread_id"] == message.message_thread_id
            )

        assert check_shortcut_signature(
            Message.close_forum_topic, Bot.close_forum_topic, ["chat_id", "message_thread_id"], []
        )
        assert await check_shortcut_call(
            message.close_forum_topic,
            message.get_bot(),
            "close_forum_topic",
            shortcut_kwargs=["chat_id", "message_thread_id"],
        )
        assert await check_defaults_handling(message.close_forum_topic, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "close_forum_topic", make_assertion)
        assert await message.close_forum_topic()

    async def test_reopen_forum_topic(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_thread_id"] == message.message_thread_id
            )

        assert check_shortcut_signature(
            Message.reopen_forum_topic,
            Bot.reopen_forum_topic,
            ["chat_id", "message_thread_id"],
            [],
        )
        assert await check_shortcut_call(
            message.reopen_forum_topic,
            message.get_bot(),
            "reopen_forum_topic",
            shortcut_kwargs=["chat_id", "message_thread_id"],
        )
        assert await check_defaults_handling(message.reopen_forum_topic, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "reopen_forum_topic", make_assertion)
        assert await message.reopen_forum_topic()

    async def test_delete_forum_topic(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_thread_id"] == message.message_thread_id
            )

        assert check_shortcut_signature(
            Message.delete_forum_topic,
            Bot.delete_forum_topic,
            ["chat_id", "message_thread_id"],
            [],
        )
        assert await check_shortcut_call(
            message.delete_forum_topic,
            message.get_bot(),
            "delete_forum_topic",
            shortcut_kwargs=["chat_id", "message_thread_id"],
        )
        assert await check_defaults_handling(message.delete_forum_topic, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "delete_forum_topic", make_assertion)
        assert await message.delete_forum_topic()

    async def test_unpin_all_forum_topic_messages(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_thread_id"] == message.message_thread_id
            )

        assert check_shortcut_signature(
            Message.unpin_all_forum_topic_messages,
            Bot.unpin_all_forum_topic_messages,
            ["chat_id", "message_thread_id"],
            [],
        )
        assert await check_shortcut_call(
            message.unpin_all_forum_topic_messages,
            message.get_bot(),
            "unpin_all_forum_topic_messages",
            shortcut_kwargs=["chat_id", "message_thread_id"],
        )
        assert await check_defaults_handling(
            message.unpin_all_forum_topic_messages, message.get_bot()
        )

        monkeypatch.setattr(message.get_bot(), "unpin_all_forum_topic_messages", make_assertion)
        assert await message.unpin_all_forum_topic_messages()

    async def test_read_business_message(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["business_connection_id"] == message.business_connection_id
                and kwargs["message_id"] == message.message_id,
            )

        assert check_shortcut_signature(
            Message.read_business_message,
            Bot.read_business_message,
            ["chat_id", "message_id", "business_connection_id"],
            [],
        )
        assert await check_shortcut_call(
            message.read_business_message,
            message.get_bot(),
            "read_business_message",
            shortcut_kwargs=["chat_id", "message_id", "business_connection_id"],
        )
        assert await check_defaults_handling(message.read_business_message, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "read_business_message", make_assertion)
        assert await message.read_business_message()

    def test_attachement_successful_payment_deprecated(self, message, recwarn):
        message.successful_payment = "something"
        # kinda unnecessary to assert but one needs to call the function ofc so. Here we are.
        assert message.effective_attachment == "something"
        assert len(recwarn) == 1
        assert (
            "successful_payment will no longer be considered an attachment in future major "
            "versions" in str(recwarn[0].message)
        )
        assert recwarn[0].category is PTBDeprecationWarning
        assert recwarn[0].filename == __file__

    async def test_approve_suggested_post(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_id"] == message.message_id
                and kwargs["send_date"] == 1234567890
            )

        assert check_shortcut_signature(
            Message.approve_suggested_post,
            Bot.approve_suggested_post,
            ["chat_id", "message_id"],
            [],
        )
        assert await check_shortcut_call(
            message.approve_suggested_post,
            message.get_bot(),
            "approve_suggested_post",
            shortcut_kwargs=["chat_id", "message_id"],
        )
        assert await check_defaults_handling(message.approve_suggested_post, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "approve_suggested_post", make_assertion)
        assert await message.approve_suggested_post(send_date=1234567890)

    async def test_decline_suggested_post(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_id"] == message.message_id
                and kwargs["comment"] == "some comment"
            )

        assert check_shortcut_signature(
            Message.decline_suggested_post,
            Bot.decline_suggested_post,
            ["chat_id", "message_id"],
            [],
        )
        assert await check_shortcut_call(
            message.decline_suggested_post,
            message.get_bot(),
            "decline_suggested_post",
            shortcut_kwargs=["chat_id", "message_id"],
        )
        assert await check_defaults_handling(message.decline_suggested_post, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "decline_suggested_post", make_assertion)
        assert await message.decline_suggested_post(comment="some comment")

    async def test_delete_reaction(self, monkeypatch, message):
        async def make_assertion(*_, **kwargs):
            return (
                kwargs["chat_id"] == message.chat_id
                and kwargs["message_id"] == message.message_id
                and kwargs["user_id"] == 23
                and kwargs["actor_chat_id"] == 12
            )

        assert check_shortcut_signature(
            Message.delete_reaction,
            Bot.delete_message_reaction,
            ["chat_id", "message_id"],
            [],
        )
        assert await check_shortcut_call(
            message.delete_reaction,
            message.get_bot(),
            "delete_message_reaction",
            shortcut_kwargs=["chat_id", "message_id"],
        )
        assert await check_defaults_handling(message.delete_reaction, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "delete_message_reaction", make_assertion)
        assert await message.delete_reaction(user_id=23, actor_chat_id=12)

    async def test_answer_guest_query(self, monkeypatch, message):
        iqra = InlineQueryResultArticle(
            id="iqra_id", title="title", input_message_content=InputTextMessageContent("content")
        )

        async def make_assertion(*_, **kwargs):
            return kwargs["guest_query_id"] == message.guest_query_id and kwargs["result"] == iqra

        assert check_shortcut_signature(
            Message.answer_guest_query,
            Bot.answer_guest_query,
            ["guest_query_id"],
            [],
        )
        assert await check_shortcut_call(
            message.answer_guest_query,
            message.get_bot(),
            "answer_guest_query",
            shortcut_kwargs=["guest_query_id"],
        )
        assert await check_defaults_handling(message.answer_guest_query, message.get_bot())

        monkeypatch.setattr(message.get_bot(), "answer_guest_query", make_assertion)
        assert await message.answer_guest_query(result=iqra)
