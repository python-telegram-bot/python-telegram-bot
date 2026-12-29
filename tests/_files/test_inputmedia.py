#!/usr/bin/env python
#
# A library that provides a Python interface to the Telegram Bot API
# Copyright (C) 2015-2026
# Leandro Toledo de Souza <devs@python-telegram-bot.org>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see [http://www.gnu.org/licenses/].
import asyncio
import copy
import datetime as dtm
from collections.abc import Sequence
from dataclasses import replace

import pytest

from telegram import (
    InputFile,
    InputMedia,
    InputMediaAnimation,
    InputMediaAudio,
    InputMediaDocument,
    InputMediaLink,
    InputMediaLivePhoto,
    InputMediaLocation,
    InputMediaPhoto,
    InputMediaSticker,
    InputMediaVenue,
    InputMediaVideo,
    InputMediaVoiceNote,
    InputPaidMediaLivePhoto,
    InputPaidMediaPhoto,
    InputPaidMediaVideo,
    InputPollMedia,
    InputPollOptionMedia,
    Message,
    MessageEntity,
    ReplyParameters,
    Voice,
)
from telegram.constants import BaseInputMediaType, ParseMode
from telegram.error import BadRequest
from telegram.request import RequestData
from telegram.warnings import PTBDeprecationWarning
from tests.auxil.files import data_file
from tests.auxil.networking import expect_bad_request
from tests.auxil.slots import mro_slots

from ..auxil.build_messages import make_message


@pytest.fixture(scope="module")
def input_media_video(class_thumb_file):
    return InputMediaVideo(
        media=InputMediaVideoTestBase.media,
        caption=InputMediaVideoTestBase.caption,
        width=InputMediaVideoTestBase.width,
        height=InputMediaVideoTestBase.height,
        duration=InputMediaVideoTestBase.duration,
        parse_mode=InputMediaVideoTestBase.parse_mode,
        caption_entities=InputMediaVideoTestBase.caption_entities,
        thumbnail=class_thumb_file,
        cover=class_thumb_file,
        start_timestamp=InputMediaVideoTestBase.start_timestamp,
        supports_streaming=InputMediaVideoTestBase.supports_streaming,
        has_spoiler=InputMediaVideoTestBase.has_spoiler,
        show_caption_above_media=InputMediaVideoTestBase.show_caption_above_media,
    )


@pytest.fixture(scope="module")
def input_media_photo():
    return InputMediaPhoto(
        media=InputMediaPhotoTestBase.media,
        caption=InputMediaPhotoTestBase.caption,
        parse_mode=InputMediaPhotoTestBase.parse_mode,
        caption_entities=InputMediaPhotoTestBase.caption_entities,
        has_spoiler=InputMediaPhotoTestBase.has_spoiler,
        show_caption_above_media=InputMediaPhotoTestBase.show_caption_above_media,
    )


@pytest.fixture(scope="module")
def input_media_animation(class_thumb_file):
    return InputMediaAnimation(
        media=InputMediaAnimationTestBase.media,
        caption=InputMediaAnimationTestBase.caption,
        parse_mode=InputMediaAnimationTestBase.parse_mode,
        caption_entities=InputMediaAnimationTestBase.caption_entities,
        width=InputMediaAnimationTestBase.width,
        height=InputMediaAnimationTestBase.height,
        thumbnail=class_thumb_file,
        duration=InputMediaAnimationTestBase.duration,
        has_spoiler=InputMediaAnimationTestBase.has_spoiler,
        show_caption_above_media=InputMediaAnimationTestBase.show_caption_above_media,
    )


@pytest.fixture(scope="module")
def input_media_audio(class_thumb_file):
    return InputMediaAudio(
        media=InputMediaAudioTestBase.media,
        caption=InputMediaAudioTestBase.caption,
        duration=InputMediaAudioTestBase.duration,
        performer=InputMediaAudioTestBase.performer,
        title=InputMediaAudioTestBase.title,
        thumbnail=class_thumb_file,
        parse_mode=InputMediaAudioTestBase.parse_mode,
        caption_entities=InputMediaAudioTestBase.caption_entities,
    )


@pytest.fixture(scope="module")
def input_media_document(class_thumb_file):
    return InputMediaDocument(
        media=InputMediaDocumentTestBase.media,
        caption=InputMediaDocumentTestBase.caption,
        thumbnail=class_thumb_file,
        parse_mode=InputMediaDocumentTestBase.parse_mode,
        caption_entities=InputMediaDocumentTestBase.caption_entities,
        disable_content_type_detection=InputMediaDocumentTestBase.disable_content_type_detection,
    )


@pytest.fixture(scope="module")
def input_media_link():
    return InputMediaLink(url=InputMediaLinkTestBase.url)


@pytest.fixture(scope="module")
def input_media_location():
    return InputMediaLocation(
        latitude=InputMediaLocationTestBase.latitude,
        longitude=InputMediaLocationTestBase.longitude,
        horizontal_accuracy=InputMediaLocationTestBase.horizontal_accuracy,
    )


@pytest.fixture(scope="module")
def input_media_venue():
    return InputMediaVenue(
        latitude=InputMediaVenueTestBase.latitude,
        longitude=InputMediaVenueTestBase.longitude,
        title=InputMediaVenueTestBase.title,
        address=InputMediaVenueTestBase.address,
        foursquare_id=InputMediaVenueTestBase.foursquare_id,
        foursquare_type=InputMediaVenueTestBase.foursquare_type,
        google_place_id=InputMediaVenueTestBase.google_place_id,
        google_place_type=InputMediaVenueTestBase.google_place_type,
    )


@pytest.fixture(scope="module")
def input_media_sticker():
    return InputMediaSticker(
        media=InputMediaStickerTestBase.media,
        emoji=InputMediaStickerTestBase.emoji,
    )


@pytest.fixture(scope="module")
def input_media_voice_note():
    return InputMediaVoiceNote(
        media=InputMediaVoiceNoteTestBase.media,
        caption=InputMediaVoiceNoteTestBase.caption,
        parse_mode=InputMediaVoiceNoteTestBase.parse_mode,
        caption_entities=InputMediaVoiceNoteTestBase.caption_entities,
        duration=InputMediaVoiceNoteTestBase.duration,
    )


@pytest.fixture(scope="module")
def input_paid_media_photo():
    return InputPaidMediaPhoto(
        media=InputMediaPhotoTestBase.media,
    )


@pytest.fixture(scope="module")
def input_paid_media_video(class_thumb_file):
    return InputPaidMediaVideo(
        media=InputMediaVideoTestBase.media,
        thumbnail=class_thumb_file,
        cover=class_thumb_file,
        start_timestamp=InputMediaVideoTestBase.start_timestamp,
        width=InputMediaVideoTestBase.width,
        height=InputMediaVideoTestBase.height,
        duration=InputMediaVideoTestBase.duration,
        supports_streaming=InputMediaVideoTestBase.supports_streaming,
    )


@pytest.fixture(scope="module")
def input_media_live_photo():
    return InputMediaLivePhoto(
        media=InputMediaLivePhotoTestBase.media,
        photo=InputMediaLivePhotoTestBase.photo,
        caption=InputMediaLivePhotoTestBase.caption,
        parse_mode=InputMediaLivePhotoTestBase.parse_mode,
        caption_entities=InputMediaLivePhotoTestBase.caption_entities,
        show_caption_above_media=InputMediaLivePhotoTestBase.show_caption_above_media,
        has_spoiler=InputMediaLivePhotoTestBase.has_spoiler,
    )


@pytest.fixture(scope="module")
def input_paid_media_live_photo():
    return InputPaidMediaLivePhoto(
        media=InputMediaLivePhotoTestBase.media,
        photo=InputMediaLivePhotoTestBase.photo,
    )


class InputMediaVideoTestBase:
    type_ = "video"
    media = "NOTAREALFILEID"
    caption = "My Caption"
    width = 3
    height = 4
    duration = dtm.timedelta(seconds=5)
    start_timestamp = 3
    parse_mode = "HTML"
    supports_streaming = True
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]
    has_spoiler = True
    show_caption_above_media = True


class TestInputMediaWithoutRequest:
    def test_type_enum_conversion(self):
        assert type(InputMedia(media_type="video", media="media").type) is BaseInputMediaType
        assert InputMedia(media_type="unknown", media="media").type == "unknown"

    def test_to_dict(self):
        assert InputMedia(
            media_type="video",
            media="media",
        ).to_dict() == {
            "type": BaseInputMediaType.VIDEO,
            "media": "media",
        }


class TestInputMediaVideoWithoutRequest(InputMediaVideoTestBase):
    def test_slot_behaviour(self, input_media_video):
        inst = input_media_video
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_video):
        assert input_media_video.type == self.type_
        assert input_media_video.media == self.media
        assert input_media_video.caption == self.caption
        assert input_media_video.width == self.width
        assert input_media_video.height == self.height
        assert input_media_video._duration == self.duration
        assert input_media_video.parse_mode == self.parse_mode
        assert input_media_video.caption_entities == tuple(self.caption_entities)
        assert input_media_video.supports_streaming == self.supports_streaming
        assert isinstance(input_media_video.thumbnail, InputFile)
        assert isinstance(input_media_video.cover, InputFile)
        assert input_media_video.start_timestamp == self.start_timestamp
        assert input_media_video.has_spoiler == self.has_spoiler
        assert input_media_video.show_caption_above_media == self.show_caption_above_media

        assert isinstance(input_media_video, InputMedia)
        assert isinstance(input_media_video, InputPollMedia)
        assert isinstance(input_media_video, InputPollOptionMedia)

    def test_caption_entities_always_tuple(self):
        input_media_video = InputMediaVideo(self.media)
        assert input_media_video.caption_entities == ()

    def test_to_dict(self, input_media_video):
        input_media_video_dict = input_media_video.to_dict()
        assert input_media_video_dict["type"] == input_media_video.type
        assert input_media_video_dict["media"] == input_media_video.media
        assert input_media_video_dict["caption"] == input_media_video.caption
        assert input_media_video_dict["width"] == input_media_video.width
        assert input_media_video_dict["height"] == input_media_video.height
        assert input_media_video_dict["duration"] == int(self.duration.total_seconds())
        assert isinstance(input_media_video_dict["duration"], int)
        assert input_media_video_dict["parse_mode"] == input_media_video.parse_mode
        assert input_media_video_dict["caption_entities"] == [
            ce.to_dict() for ce in input_media_video.caption_entities
        ]
        assert input_media_video_dict["supports_streaming"] == input_media_video.supports_streaming
        assert input_media_video_dict["has_spoiler"] == input_media_video.has_spoiler
        assert (
            input_media_video_dict["show_caption_above_media"]
            == input_media_video.show_caption_above_media
        )
        assert input_media_video_dict["cover"] == input_media_video.cover
        assert input_media_video_dict["start_timestamp"] == input_media_video.start_timestamp

    def test_time_period_properties(self, PTB_TIMEDELTA, input_media_video):
        duration = input_media_video.duration

        if PTB_TIMEDELTA:
            assert duration == self.duration
            assert isinstance(duration, dtm.timedelta)
        else:
            assert duration == int(self.duration.total_seconds())
            assert isinstance(duration, int)

    def test_time_period_int_deprecated(self, recwarn, PTB_TIMEDELTA, input_media_video):
        input_media_video.duration

        if PTB_TIMEDELTA:
            assert len(recwarn) == 0
        else:
            assert len(recwarn) == 1
            assert "`duration` will be of type `datetime.timedelta`" in str(recwarn[0].message)
            assert recwarn[0].category is PTBDeprecationWarning

    def test_with_video(self, offline_video):
        # fixture found in test_video
        input_media_video = InputMediaVideo(offline_video, caption="test 3")
        assert input_media_video.type == self.type_
        assert input_media_video.media == offline_video.file_id
        assert input_media_video.width == offline_video.width
        assert input_media_video.height == offline_video.height
        assert input_media_video.duration == offline_video.duration
        assert input_media_video.caption == "test 3"

    def test_with_video_file(self, video_file):
        # fixture found in test_video
        input_media_video = InputMediaVideo(video_file, caption="test 3")
        assert input_media_video.type == self.type_
        assert isinstance(input_media_video.media, InputFile)
        assert input_media_video.caption == "test 3"

    def test_with_local_files(self):
        input_media_video = InputMediaVideo(
            data_file("telegram.mp4"),
            thumbnail=data_file("telegram.jpg"),
            cover=data_file("telegram.jpg"),
        )
        assert input_media_video.media == data_file("telegram.mp4").as_uri()
        assert input_media_video.thumbnail == data_file("telegram.jpg").as_uri()
        assert input_media_video.cover == data_file("telegram.jpg").as_uri()

    def test_effective_filename(self, video_file):
        inst = InputMediaVideo(
            video_file,
            "caption",
            24,
            24,
            10,
            True,
            "parse_mode",
            [],
            "pos_filename_depr",
        )
        assert inst.media.filename == "pos_filename_depr"

        inst = InputMediaVideo(
            video_file,
            filename="kw_only_filename",
        )
        assert inst.media.filename == "kw_only_filename"

        # Deprecated, but for completeness
        inst = InputMediaVideo(
            video_file,
            filename_depr="kw_filename_depr",
        )
        assert inst.media.filename == "kw_filename_depr"

    def test_filename_depr_mutually_exclusive_filename(self, video_file):
        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaVideo(
                video_file,
                "caption",
                24,
                24,
                10,
                True,
                "parse_mode",
                [],
                "pos_filename_depr",
                filename="kw_filename",
            )

        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaVideo(
                video_file,
                filename_depr="filename_depr",
                filename="kw_filename",
            )

    def test_positional_filename_deprecated(self, video_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaVideo(
                video_file,
                "caption",
                24,
                24,
                10,
                True,
                "parse_mode",
                [],
                "pos_filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"

    def test_keyword_filename_depr_deprecated(self, video_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaVideo(
                video_file,
                filename_depr="filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"


class InputMediaPhotoTestBase:
    type_ = "photo"
    media = "NOTAREALFILEID"
    caption = "My Caption"
    parse_mode = "Markdown"
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]
    has_spoiler = True
    show_caption_above_media = True


class TestInputMediaPhotoWithoutRequest(InputMediaPhotoTestBase):
    def test_slot_behaviour(self, input_media_photo):
        inst = input_media_photo
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_photo):
        assert input_media_photo.type == self.type_
        assert input_media_photo.media == self.media
        assert input_media_photo.caption == self.caption
        assert input_media_photo.parse_mode == self.parse_mode
        assert input_media_photo.caption_entities == tuple(self.caption_entities)
        assert input_media_photo.has_spoiler == self.has_spoiler
        assert input_media_photo.show_caption_above_media == self.show_caption_above_media

        assert isinstance(input_media_photo, InputMedia)
        assert isinstance(input_media_photo, InputPollMedia)
        assert isinstance(input_media_photo, InputPollOptionMedia)

    def test_caption_entities_always_tuple(self):
        input_media_photo = InputMediaPhoto(self.media)
        assert input_media_photo.caption_entities == ()

    def test_to_dict(self, input_media_photo):
        input_media_photo_dict = input_media_photo.to_dict()
        assert input_media_photo_dict["type"] == input_media_photo.type
        assert input_media_photo_dict["media"] == input_media_photo.media
        assert input_media_photo_dict["caption"] == input_media_photo.caption
        assert input_media_photo_dict["parse_mode"] == input_media_photo.parse_mode
        assert input_media_photo_dict["caption_entities"] == [
            ce.to_dict() for ce in input_media_photo.caption_entities
        ]
        assert input_media_photo_dict["has_spoiler"] == input_media_photo.has_spoiler
        assert (
            input_media_photo_dict["show_caption_above_media"]
            == input_media_photo.show_caption_above_media
        )

    def test_with_photo(self, offline_photo):
        # fixture found in test_photo
        input_media_photo = InputMediaPhoto(offline_photo, caption="test 2")
        assert input_media_photo.type == self.type_
        assert input_media_photo.media == offline_photo.file_id
        assert input_media_photo.caption == "test 2"

    def test_with_photo_file(self, photo_file):
        # fixture found in test_photo
        input_media_photo = InputMediaPhoto(photo_file, caption="test 2")
        assert input_media_photo.type == self.type_
        assert isinstance(input_media_photo.media, InputFile)
        assert input_media_photo.caption == "test 2"

    def test_with_local_files(self):
        input_media_photo = InputMediaPhoto(data_file("telegram.mp4"))
        assert input_media_photo.media == data_file("telegram.mp4").as_uri()

    def test_effective_filename(self, photo_file):
        inst = InputMediaPhoto(
            photo_file,
            "caption",
            "parse_mode",
            [],
            "pos_filename_depr",
        )
        assert inst.media.filename == "pos_filename_depr"

        inst = InputMediaPhoto(
            photo_file,
            filename="kw_only_filename",
        )
        assert inst.media.filename == "kw_only_filename"

        # Deprecated, but for completeness
        inst = InputMediaPhoto(
            photo_file,
            filename_depr="kw_filename_depr",
        )
        assert inst.media.filename == "kw_filename_depr"

    def test_filename_depr_mutually_exclusive_filename(self, photo_file):
        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaPhoto(
                photo_file,
                "caption",
                "parse_mode",
                [],
                "filename_depr",
                filename="kw_filename",
            )

        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaPhoto(
                photo_file,
                filename_depr="filename_depr",
                filename="kw_filename",
            )

    def test_positional_filename_deprecated(self, photo_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaPhoto(
                photo_file,
                "caption",
                "parse_mode",
                [],
                "filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"

    def test_keyword_filename_depr_deprecated(self, photo_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaPhoto(
                photo_file,
                filename_depr="filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"


class InputMediaAnimationTestBase:
    type_ = "animation"
    media = "NOTAREALFILEID"
    caption = "My Caption"
    parse_mode = "Markdown"
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]
    width = 30
    height = 30
    duration = dtm.timedelta(seconds=1)
    has_spoiler = True
    show_caption_above_media = True


class TestInputMediaAnimationWithoutRequest(InputMediaAnimationTestBase):
    def test_slot_behaviour(self, input_media_animation):
        inst = input_media_animation
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_animation):
        assert input_media_animation.type == self.type_
        assert input_media_animation.media == self.media
        assert input_media_animation.caption == self.caption
        assert input_media_animation.parse_mode == self.parse_mode
        assert input_media_animation.caption_entities == tuple(self.caption_entities)
        assert isinstance(input_media_animation.thumbnail, InputFile)
        assert input_media_animation.has_spoiler == self.has_spoiler
        assert input_media_animation.show_caption_above_media == self.show_caption_above_media
        assert input_media_animation._duration == self.duration

        assert isinstance(input_media_animation, InputMedia)
        assert isinstance(input_media_animation, InputPollMedia)
        assert isinstance(input_media_animation, InputPollOptionMedia)

    def test_caption_entities_always_tuple(self):
        input_media_animation = InputMediaAnimation(self.media)
        assert input_media_animation.caption_entities == ()

    def test_to_dict(self, input_media_animation):
        input_media_animation_dict = input_media_animation.to_dict()
        assert input_media_animation_dict["type"] == input_media_animation.type
        assert input_media_animation_dict["media"] == input_media_animation.media
        assert input_media_animation_dict["caption"] == input_media_animation.caption
        assert input_media_animation_dict["parse_mode"] == input_media_animation.parse_mode
        assert input_media_animation_dict["caption_entities"] == [
            ce.to_dict() for ce in input_media_animation.caption_entities
        ]
        assert input_media_animation_dict["width"] == input_media_animation.width
        assert input_media_animation_dict["height"] == input_media_animation.height
        assert input_media_animation_dict["duration"] == int(self.duration.total_seconds())
        assert isinstance(input_media_animation_dict["duration"], int)
        assert input_media_animation_dict["has_spoiler"] == input_media_animation.has_spoiler
        assert (
            input_media_animation_dict["show_caption_above_media"]
            == input_media_animation.show_caption_above_media
        )

    def test_time_period_properties(self, PTB_TIMEDELTA, input_media_animation):
        duration = input_media_animation.duration

        if PTB_TIMEDELTA:
            assert duration == self.duration
            assert isinstance(duration, dtm.timedelta)
        else:
            assert duration == int(self.duration.total_seconds())
            assert isinstance(duration, int)

    def test_time_period_int_deprecated(self, recwarn, PTB_TIMEDELTA, input_media_animation):
        input_media_animation.duration

        if PTB_TIMEDELTA:
            assert len(recwarn) == 0
        else:
            assert len(recwarn) == 1
            assert "`duration` will be of type `datetime.timedelta`" in str(recwarn[0].message)
            assert recwarn[0].category is PTBDeprecationWarning

    def test_with_animation(self, offline_animation):
        # fixture found in test_animation
        input_media_animation = InputMediaAnimation(offline_animation, caption="test 2")
        assert input_media_animation.type == self.type_
        assert input_media_animation.media == offline_animation.file_id
        assert input_media_animation.caption == "test 2"

    def test_with_animation_file(self, animation_file):
        # fixture found in test_animation
        input_media_animation = InputMediaAnimation(animation_file, caption="test 2")
        assert input_media_animation.type == self.type_
        assert isinstance(input_media_animation.media, InputFile)
        assert input_media_animation.caption == "test 2"

    def test_with_local_files(self):
        input_media_animation = InputMediaAnimation(
            data_file("telegram.mp4"), thumbnail=data_file("telegram.jpg")
        )
        assert input_media_animation.media == data_file("telegram.mp4").as_uri()
        assert input_media_animation.thumbnail == data_file("telegram.jpg").as_uri()

    def test_effective_filename(self, animation_file):
        inst = InputMediaAnimation(
            animation_file,
            "caption",
            "parse_mode",
            24,
            24,
            10,
            [],
            "pos_filename_depr",
        )
        assert inst.media.filename == "pos_filename_depr"

        inst = InputMediaAnimation(
            animation_file,
            filename="kw_only_filename",
        )
        assert inst.media.filename == "kw_only_filename"

        # Deprecated, but for completeness
        inst = InputMediaAnimation(
            animation_file,
            filename_depr="kw_filename_depr",
        )
        assert inst.media.filename == "kw_filename_depr"

    def test_filename_depr_mutually_exclusive_filename(self, animation_file):
        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaAnimation(
                animation_file,
                "caption",
                "parse_mode",
                24,
                24,
                10,
                [],
                "pos_filename_depr",
                filename="kw_filename",
            )

        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaAnimation(
                animation_file,
                filename_depr="filename_depr",
                filename="kw_filename",
            )

    def test_positional_filename_deprecated(self, animation_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaAnimation(
                animation_file,
                "caption",
                "parse_mode",
                24,
                24,
                10,
                [],
                "pos_filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"

    def test_keyword_filename_depr_deprecated(self, animation_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaAnimation(
                animation_file,
                filename_depr="filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"


class InputMediaAudioTestBase:
    type_ = "audio"
    media = "NOTAREALFILEID"
    caption = "My Caption"
    duration = dtm.timedelta(seconds=3)
    performer = "performer"
    title = "title"
    parse_mode = "HTML"
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]


class TestInputMediaAudioWithoutRequest(InputMediaAudioTestBase):
    def test_slot_behaviour(self, input_media_audio):
        inst = input_media_audio
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_audio):
        assert input_media_audio.type == self.type_
        assert input_media_audio.media == self.media
        assert input_media_audio.caption == self.caption
        assert input_media_audio._duration == self.duration
        assert input_media_audio.performer == self.performer
        assert input_media_audio.title == self.title
        assert input_media_audio.parse_mode == self.parse_mode
        assert input_media_audio.caption_entities == tuple(self.caption_entities)
        assert isinstance(input_media_audio.thumbnail, InputFile)

        assert isinstance(input_media_audio, InputMedia)
        assert isinstance(input_media_audio, InputPollMedia)
        assert not isinstance(input_media_audio, InputPollOptionMedia)

    def test_caption_entities_always_tuple(self):
        input_media_audio = InputMediaAudio(self.media)
        assert input_media_audio.caption_entities == ()

    def test_to_dict(self, input_media_audio):
        input_media_audio_dict = input_media_audio.to_dict()
        assert input_media_audio_dict["type"] == input_media_audio.type
        assert input_media_audio_dict["media"] == input_media_audio.media
        assert input_media_audio_dict["caption"] == input_media_audio.caption
        assert isinstance(input_media_audio_dict["duration"], int)
        assert input_media_audio_dict["duration"] == int(self.duration.total_seconds())
        assert isinstance(input_media_audio_dict["duration"], int)
        assert input_media_audio_dict["performer"] == input_media_audio.performer
        assert input_media_audio_dict["title"] == input_media_audio.title
        assert input_media_audio_dict["parse_mode"] == input_media_audio.parse_mode
        assert input_media_audio_dict["caption_entities"] == [
            ce.to_dict() for ce in input_media_audio.caption_entities
        ]

    def test_time_period_properties(self, PTB_TIMEDELTA, input_media_audio):
        duration = input_media_audio.duration

        if PTB_TIMEDELTA:
            assert duration == self.duration
            assert isinstance(duration, dtm.timedelta)
        else:
            assert duration == int(self.duration.total_seconds())
            assert isinstance(duration, int)

    def test_time_period_int_deprecated(self, recwarn, PTB_TIMEDELTA, input_media_audio):
        input_media_audio.duration

        if PTB_TIMEDELTA:
            assert len(recwarn) == 0
        else:
            assert len(recwarn) == 1
            assert "`duration` will be of type `datetime.timedelta`" in str(recwarn[0].message)
            assert recwarn[0].category is PTBDeprecationWarning

    def test_with_audio(self, offline_audio):
        # fixture found in test_audio
        input_media_audio = InputMediaAudio(offline_audio, caption="test 3")
        assert input_media_audio.type == self.type_
        assert input_media_audio.media == offline_audio.file_id
        assert input_media_audio.duration == offline_audio.duration
        assert input_media_audio.performer == offline_audio.performer
        assert input_media_audio.title == offline_audio.title
        assert input_media_audio.caption == "test 3"

    def test_with_audio_file(self, audio_file):
        # fixture found in test_audio
        input_media_audio = InputMediaAudio(audio_file, caption="test 3")
        assert input_media_audio.type == self.type_
        assert isinstance(input_media_audio.media, InputFile)
        assert input_media_audio.caption == "test 3"

    def test_with_local_files(self):
        input_media_audio = InputMediaAudio(
            data_file("telegram.mp4"), thumbnail=data_file("telegram.jpg")
        )
        assert input_media_audio.media == data_file("telegram.mp4").as_uri()
        assert input_media_audio.thumbnail == data_file("telegram.jpg").as_uri()

    def test_effective_filename(self, audio_file):
        inst = InputMediaAudio(
            audio_file,
            "caption",
            "parse_mode",
            10,
            "performer",
            "title",
            [],
            "pos_filename_depr",
        )
        assert inst.media.filename == "pos_filename_depr"

        inst = InputMediaAudio(
            audio_file,
            filename="kw_only_filename",
        )
        assert inst.media.filename == "kw_only_filename"

        # Deprecated, but for completeness
        inst = InputMediaAudio(
            audio_file,
            filename_depr="kw_filename_depr",
        )
        assert inst.media.filename == "kw_filename_depr"

    def test_filename_depr_mutually_exclusive_filename(self, audio_file):
        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaAudio(
                audio_file,
                "caption",
                "parse_mode",
                10,
                "performer",
                "title",
                [],
                "pos_filename_depr",
                filename="kw_filename",
            )

        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaAudio(
                audio_file,
                filename_depr="filename_depr",
                filename="kw_filename",
            )

    def test_positional_filename_deprecated(self, audio_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaAudio(
                audio_file,
                "caption",
                "parse_mode",
                10,
                "performer",
                "title",
                [],
                "pos_filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"

    def test_keyword_filename_depr_deprecated(self, audio_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaAudio(
                audio_file,
                filename_depr="filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"


class InputMediaDocumentTestBase:
    type_ = "document"
    media = "NOTAREALFILEID"
    caption = "My Caption"
    parse_mode = "HTML"
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]
    disable_content_type_detection = True


class InputMediaLocationTestBase:
    type_ = "location"
    latitude = 1.0
    longitude = 2.0
    horizontal_accuracy = 10.0


class TestInputMediaLocationWithoutRequest(InputMediaLocationTestBase):
    def test_slot_behaviour(self, input_media_location):
        inst = input_media_location
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_location):
        assert input_media_location.type == self.type_
        assert input_media_location.latitude == self.latitude
        assert input_media_location.longitude == self.longitude
        assert input_media_location.horizontal_accuracy == self.horizontal_accuracy

        assert isinstance(input_media_location, InputPollMedia)
        assert isinstance(input_media_location, InputPollOptionMedia)
        assert not isinstance(input_media_location, InputMedia)

    def test_to_dict(self, input_media_location):
        input_media_location_dict = input_media_location.to_dict()
        assert input_media_location_dict["type"] == input_media_location.type
        assert input_media_location_dict["latitude"] == input_media_location.latitude
        assert input_media_location_dict["longitude"] == input_media_location.longitude
        assert (
            input_media_location_dict["horizontal_accuracy"]
            == input_media_location.horizontal_accuracy
        )


class InputMediaLinkTestBase:
    type_ = "link"
    url = "https://python-telegram-bot.org"


class TestInputMediaLinkWithoutRequest(InputMediaLinkTestBase):
    def test_expected_values(self, input_media_link):
        assert input_media_link.type == self.type_
        assert input_media_link.url == self.url

        assert isinstance(input_media_link, InputPollOptionMedia)
        assert not isinstance(input_media_link, InputPollMedia)
        assert not isinstance(input_media_link, InputMedia)

    def test_to_dict(self, input_media_link):
        assert input_media_link.to_dict() == {"type": self.type_, "url": self.url}


class InputMediaVenueTestBase:
    type_ = "venue"
    latitude = 1.0
    longitude = 2.0
    title = "title"
    address = "address"
    foursquare_id = "foursquare_id"
    foursquare_type = "food/icecream"
    google_place_id = "google_place_id"
    google_place_type = "restaurant"


class TestInputMediaVenueWithoutRequest(InputMediaVenueTestBase):
    def test_slot_behaviour(self, input_media_venue):
        inst = input_media_venue
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_venue):
        assert input_media_venue.type == self.type_
        assert input_media_venue.latitude == self.latitude
        assert input_media_venue.longitude == self.longitude
        assert input_media_venue.title == self.title
        assert input_media_venue.address == self.address
        assert input_media_venue.foursquare_id == self.foursquare_id
        assert input_media_venue.foursquare_type == self.foursquare_type
        assert input_media_venue.google_place_id == self.google_place_id
        assert input_media_venue.google_place_type == self.google_place_type

        assert isinstance(input_media_venue, InputPollMedia)
        assert isinstance(input_media_venue, InputPollOptionMedia)
        assert not isinstance(input_media_venue, InputMedia)

    def test_to_dict(self, input_media_venue):
        input_media_venue_dict = input_media_venue.to_dict()
        assert input_media_venue_dict["type"] == input_media_venue.type
        assert input_media_venue_dict["latitude"] == input_media_venue.latitude
        assert input_media_venue_dict["longitude"] == input_media_venue.longitude
        assert input_media_venue_dict["title"] == input_media_venue.title
        assert input_media_venue_dict["address"] == input_media_venue.address
        assert input_media_venue_dict["foursquare_id"] == input_media_venue.foursquare_id
        assert input_media_venue_dict["foursquare_type"] == input_media_venue.foursquare_type
        assert input_media_venue_dict["google_place_id"] == input_media_venue.google_place_id
        assert input_media_venue_dict["google_place_type"] == input_media_venue.google_place_type


class InputMediaStickerTestBase:
    type_ = "sticker"
    media = "NOTAREALFILEID"
    emoji = "💪"


class TestInputMediaStickerWithoutRequest(InputMediaStickerTestBase):
    def test_slot_behaviour(self, input_media_sticker):
        inst = input_media_sticker
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_sticker):
        assert input_media_sticker.type == self.type_
        assert input_media_sticker.media == self.media
        assert input_media_sticker.emoji == self.emoji

        assert isinstance(input_media_sticker, InputPollOptionMedia)
        assert not isinstance(input_media_sticker, InputPollMedia)
        assert not isinstance(input_media_sticker, InputMedia)

    def test_to_dict(self, input_media_sticker):
        input_media_sticker_dict = input_media_sticker.to_dict()
        assert input_media_sticker_dict["type"] == input_media_sticker.type
        assert input_media_sticker_dict["media"] == input_media_sticker.media
        assert input_media_sticker_dict["emoji"] == input_media_sticker.emoji

    def test_with_sticker(self, offline_sticker):
        input_media_sticker = InputMediaSticker(offline_sticker, emoji=self.emoji)
        assert input_media_sticker.type == self.type_
        assert input_media_sticker.media == offline_sticker.file_id
        assert input_media_sticker.emoji == self.emoji

    def test_with_sticker_file(self, sticker_file):
        input_media_sticker = InputMediaSticker(sticker_file, emoji=self.emoji)
        assert input_media_sticker.type == self.type_
        assert isinstance(input_media_sticker.media, InputFile)
        assert input_media_sticker.emoji == self.emoji

    def test_with_local_files(self):
        input_media_sticker = InputMediaSticker(
            data_file("telegram_sticker.png"), emoji=self.emoji
        )
        assert input_media_sticker.media == data_file("telegram_sticker.png").as_uri()
        assert input_media_sticker.emoji == self.emoji


class InputMediaVoiceNoteTestBase:
    type_ = "voice_note"
    media = "NOTAREALFILEID"
    caption = "My Caption"
    parse_mode = "Markdown"
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]
    duration = dtm.timedelta(seconds=4)


class TestInputMediaVoiceNoteWithoutRequest(InputMediaVoiceNoteTestBase):
    def test_expected_values(self, input_media_voice_note):
        assert input_media_voice_note.type == self.type_
        assert input_media_voice_note.media == self.media
        assert input_media_voice_note.caption == self.caption
        assert input_media_voice_note.parse_mode == self.parse_mode
        assert input_media_voice_note.caption_entities == tuple(self.caption_entities)
        assert input_media_voice_note.duration == self.duration

        # Not in the list of InputMedia types of the Bot API
        assert not isinstance(input_media_voice_note, InputMedia)

    def test_to_dict(self, input_media_voice_note):
        assert input_media_voice_note.to_dict() == {
            "type": self.type_,
            "media": self.media,
            "caption": self.caption,
            "parse_mode": self.parse_mode,
            "caption_entities": [ce.to_dict() for ce in self.caption_entities],
            "duration": 4,
        }

    def test_equality(self, input_media_voice_note):
        same = replace(input_media_voice_note, duration=4)
        assert input_media_voice_note == same
        assert hash(input_media_voice_note) == hash(same)

        for other in (
            replace(input_media_voice_note, media="other"),
            replace(input_media_voice_note, caption="other"),
            replace(input_media_voice_note, parse_mode="HTML"),
            replace(input_media_voice_note, caption_entities=()),
            replace(input_media_voice_note, duration=5),
            InputMediaAudio(self.media),
        ):
            assert input_media_voice_note != other
            assert hash(input_media_voice_note) != hash(other)

    def test_with_voice(self):
        voice = Voice("file_id", "unique_id", dtm.timedelta(seconds=7))
        input_media_voice_note = InputMediaVoiceNote(voice)
        assert input_media_voice_note.media == voice.file_id
        assert input_media_voice_note.duration == dtm.timedelta(seconds=7)
        assert InputMediaVoiceNote(voice, duration=1).duration == dtm.timedelta(seconds=1)

    def test_with_voice_file(self):
        input_media_voice_note = InputMediaVoiceNote(
            data_file("telegram.ogg").read_bytes(), filename="voice.ogg"
        )
        assert isinstance(input_media_voice_note.media, InputFile)
        assert input_media_voice_note.media.filename == "voice.ogg"

    def test_with_local_files(self):
        input_media_voice_note = InputMediaVoiceNote(data_file("telegram.ogg"))
        assert input_media_voice_note.media == data_file("telegram.ogg").as_uri()


class TestInputMediaDocumentWithoutRequest(InputMediaDocumentTestBase):
    def test_slot_behaviour(self, input_media_document):
        inst = input_media_document
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_document):
        assert input_media_document.type == self.type_
        assert input_media_document.media == self.media
        assert input_media_document.caption == self.caption
        assert input_media_document.parse_mode == self.parse_mode
        assert input_media_document.caption_entities == tuple(self.caption_entities)
        assert (
            input_media_document.disable_content_type_detection
            == self.disable_content_type_detection
        )
        assert isinstance(input_media_document.thumbnail, InputFile)

        assert isinstance(input_media_document, InputMedia)
        assert isinstance(input_media_document, InputPollMedia)
        assert not isinstance(input_media_document, InputPollOptionMedia)

    def test_caption_entities_always_tuple(self):
        input_media_document = InputMediaDocument(self.media)
        assert input_media_document.caption_entities == ()

    def test_to_dict(self, input_media_document):
        input_media_document_dict = input_media_document.to_dict()
        assert input_media_document_dict["type"] == input_media_document.type
        assert input_media_document_dict["media"] == input_media_document.media
        assert input_media_document_dict["caption"] == input_media_document.caption
        assert input_media_document_dict["parse_mode"] == input_media_document.parse_mode
        assert input_media_document_dict["caption_entities"] == [
            ce.to_dict() for ce in input_media_document.caption_entities
        ]
        assert (
            input_media_document["disable_content_type_detection"]
            == input_media_document.disable_content_type_detection
        )

    def test_with_document(self, offline_document):
        # fixture found in test_document
        input_media_document = InputMediaDocument(offline_document, caption="test 3")
        assert input_media_document.type == self.type_
        assert input_media_document.media == offline_document.file_id
        assert input_media_document.caption == "test 3"

    def test_with_document_file(self, document_file):
        # fixture found in test_document
        input_media_document = InputMediaDocument(document_file, caption="test 3")
        assert input_media_document.type == self.type_
        assert isinstance(input_media_document.media, InputFile)
        assert input_media_document.caption == "test 3"

    def test_with_local_files(self):
        input_media_document = InputMediaDocument(
            data_file("telegram.mp4"), thumbnail=data_file("telegram.jpg")
        )
        assert input_media_document.media == data_file("telegram.mp4").as_uri()
        assert input_media_document.thumbnail == data_file("telegram.jpg").as_uri()

    def test_effective_filename(self, document_file):
        inst = InputMediaDocument(
            document_file,
            "caption",
            "parse_mode",
            True,
            [],
            "pos_filename_depr",
        )
        assert inst.media.filename == "pos_filename_depr"

        inst = InputMediaDocument(
            document_file,
            filename="kw_only_filename",
        )
        assert inst.media.filename == "kw_only_filename"

        # Deprecated, but for completeness
        inst = InputMediaDocument(
            document_file,
            filename_depr="kw_filename_depr",
        )
        assert inst.media.filename == "kw_filename_depr"

    def test_filename_depr_mutually_exclusive_filename(self, document_file):
        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaDocument(
                document_file,
                "caption",
                "parse_mode",
                True,
                [],
                "pos_filename_depr",
                filename="kw_filename",
            )

        with pytest.raises(
            ValueError, match="`filename_depr` and `filename` are mutually exclusive"
        ):
            InputMediaDocument(
                document_file,
                filename_depr="filename_depr",
                filename="kw_filename",
            )

    def test_positional_filename_deprecated(self, document_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaDocument(
                document_file,
                "caption",
                "parse_mode",
                True,
                [],
                "pos_filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"

    def test_keyword_filename_depr_deprecated(self, document_file):
        with pytest.warns(
            PTBDeprecationWarning,
            match="Positional.*`filename`.*keyword.*`filename_depr`.*deprecated",
        ) as record:
            InputMediaDocument(
                document_file,
                filename_depr="filename_depr",
            )

        assert record[0].category == PTBDeprecationWarning
        assert record[0].filename == __file__, "wrong stacklevel!"


class TestInputPaidMediaPhotoWithoutRequest(InputMediaPhotoTestBase):
    def test_slot_behaviour(self, input_paid_media_photo):
        inst = input_paid_media_photo
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_paid_media_photo):
        assert input_paid_media_photo.type == self.type_
        assert input_paid_media_photo.media == self.media

    def test_to_dict(self, input_paid_media_photo):
        input_paid_media_photo_dict = input_paid_media_photo.to_dict()
        assert input_paid_media_photo_dict["type"] == input_paid_media_photo.type
        assert input_paid_media_photo_dict["media"] == input_paid_media_photo.media

    def test_with_photo(self, offline_photo):
        # fixture found in conftest.py
        input_paid_media_photo = InputPaidMediaPhoto(offline_photo)
        assert input_paid_media_photo.type == self.type_
        assert input_paid_media_photo.media == offline_photo.file_id

    def test_with_photo_file(self, photo_file):
        # fixture found in conftest.py
        input_paid_media_photo = InputPaidMediaPhoto(photo_file)
        assert input_paid_media_photo.type == self.type_
        assert isinstance(input_paid_media_photo.media, InputFile)

    def test_with_local_files(self):
        input_paid_media_photo = InputPaidMediaPhoto(data_file("telegram.jpg"))
        assert input_paid_media_photo.media == data_file("telegram.jpg").as_uri()


class InputMediaLivePhotoTestBase:
    type_ = "live_photo"
    media = "NOTAREALFILEID"
    photo = "NOTAREALFILEID"
    caption = "My Caption"
    parse_mode = "Markdown"
    caption_entities = [MessageEntity(MessageEntity.BOLD, 0, 2)]
    show_caption_above_media = True
    has_spoiler = True


class TestInputMediaLivePhotoWithoutRequest(InputMediaLivePhotoTestBase):
    def test_slot_behaviour(self, input_media_live_photo):
        inst = input_media_live_photo
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_media_live_photo):
        assert input_media_live_photo.type == self.type_
        assert input_media_live_photo.media == self.media
        assert input_media_live_photo.photo == self.photo
        assert input_media_live_photo.caption == self.caption
        assert input_media_live_photo.parse_mode == self.parse_mode
        assert input_media_live_photo.caption_entities == tuple(self.caption_entities)
        assert input_media_live_photo.show_caption_above_media == self.show_caption_above_media
        assert input_media_live_photo.has_spoiler == self.has_spoiler

    def test_caption_entities_always_tuple(self):
        input_media_live_photo = InputMediaLivePhoto(self.media, self.photo)
        assert input_media_live_photo.caption_entities == ()

    def test_to_dict(self, input_media_live_photo):
        input_media_live_photo_dict = input_media_live_photo.to_dict()
        assert input_media_live_photo_dict["type"] == input_media_live_photo.type
        assert input_media_live_photo_dict["media"] == input_media_live_photo.media
        assert input_media_live_photo_dict["photo"] == input_media_live_photo.photo
        assert input_media_live_photo_dict["caption"] == input_media_live_photo.caption
        assert input_media_live_photo_dict["parse_mode"] == input_media_live_photo.parse_mode
        assert input_media_live_photo_dict["caption_entities"] == [
            ce.to_dict() for ce in input_media_live_photo.caption_entities
        ]
        assert (
            input_media_live_photo_dict["show_caption_above_media"]
            == input_media_live_photo.show_caption_above_media
        )
        assert input_media_live_photo_dict["has_spoiler"] == input_media_live_photo.has_spoiler

    def test_with_photo_and_video(self, offline_video, offline_photo):
        # fixtures found in conftest.py
        input_media_live_photo = InputMediaLivePhoto(offline_video, offline_photo)
        assert input_media_live_photo.type == self.type_
        assert input_media_live_photo.media == offline_video.file_id
        assert input_media_live_photo.photo == offline_photo.file_id

    def test_with_photo_and_video_files(self, video_file, photo_file):
        # fixture found in conftest.py
        input_media_live_photo = InputMediaLivePhoto(video_file, photo_file)
        assert input_media_live_photo.type == self.type_
        assert isinstance(input_media_live_photo.media, InputFile)
        assert isinstance(input_media_live_photo.photo, InputFile)

    def test_with_local_files(self):
        input_media_live_photo = InputMediaLivePhoto(
            media=data_file("telegram.mp4"), photo=data_file("telegram.jpg")
        )
        assert input_media_live_photo.media == data_file("telegram.mp4").as_uri()
        assert input_media_live_photo.photo == data_file("telegram.jpg").as_uri()


class TestInputPaidMediaVideoWithoutRequest(InputMediaVideoTestBase):
    def test_slot_behaviour(self, input_paid_media_video):
        inst = input_paid_media_video
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_paid_media_video):
        assert input_paid_media_video.type == self.type_
        assert input_paid_media_video.media == self.media
        assert input_paid_media_video.width == self.width
        assert input_paid_media_video.height == self.height
        assert input_paid_media_video._duration == self.duration
        assert input_paid_media_video.supports_streaming == self.supports_streaming
        assert isinstance(input_paid_media_video.thumbnail, InputFile)
        assert isinstance(input_paid_media_video.cover, InputFile)
        assert input_paid_media_video.start_timestamp == self.start_timestamp

    def test_to_dict(self, input_paid_media_video):
        input_paid_media_video_dict = input_paid_media_video.to_dict()
        assert input_paid_media_video_dict["type"] == input_paid_media_video.type
        assert input_paid_media_video_dict["media"] == input_paid_media_video.media
        assert input_paid_media_video_dict["width"] == input_paid_media_video.width
        assert input_paid_media_video_dict["height"] == input_paid_media_video.height
        assert input_paid_media_video_dict["duration"] == int(self.duration.total_seconds())
        assert isinstance(input_paid_media_video_dict["duration"], int)
        assert (
            input_paid_media_video_dict["supports_streaming"]
            == input_paid_media_video.supports_streaming
        )
        assert input_paid_media_video_dict["thumbnail"] == input_paid_media_video.thumbnail
        assert input_paid_media_video_dict["cover"] == input_paid_media_video.cover
        assert (
            input_paid_media_video_dict["start_timestamp"]
            == input_paid_media_video.start_timestamp
        )

    def test_time_period_properties(self, PTB_TIMEDELTA, input_paid_media_video):
        duration = input_paid_media_video.duration

        if PTB_TIMEDELTA:
            assert duration == self.duration
            assert isinstance(duration, dtm.timedelta)
        else:
            assert duration == int(self.duration.total_seconds())
            assert isinstance(duration, int)

    def test_time_period_int_deprecated(self, recwarn, PTB_TIMEDELTA, input_paid_media_video):
        input_paid_media_video.duration

        if PTB_TIMEDELTA:
            assert len(recwarn) == 0
        else:
            assert len(recwarn) == 1
            assert "`duration` will be of type `datetime.timedelta`" in str(recwarn[0].message)
            assert recwarn[0].category is PTBDeprecationWarning

    def test_with_video(self, offline_video):
        # fixture found in test_video
        input_paid_media_video = InputPaidMediaVideo(offline_video)
        assert input_paid_media_video.type == self.type_
        assert input_paid_media_video.media == offline_video.file_id
        assert input_paid_media_video.width == offline_video.width
        assert input_paid_media_video.height == offline_video.height
        assert input_paid_media_video.duration == offline_video.duration

    def test_with_video_file(self, video_file):
        # fixture found in test_video
        input_paid_media_video = InputPaidMediaVideo(video_file)
        assert input_paid_media_video.type == self.type_
        assert isinstance(input_paid_media_video.media, InputFile)

    def test_with_local_files(self):
        input_paid_media_video = InputPaidMediaVideo(
            data_file("telegram.mp4"),
            thumbnail=data_file("telegram.jpg"),
            cover=data_file("telegram.jpg"),
        )
        assert input_paid_media_video.media == data_file("telegram.mp4").as_uri()
        assert input_paid_media_video.thumbnail == data_file("telegram.jpg").as_uri()
        assert input_paid_media_video.cover == data_file("telegram.jpg").as_uri()


class TestInputPaidMediaLivePhotoWithoutRequest(InputMediaLivePhotoTestBase):
    def test_slot_behaviour(self, input_paid_media_live_photo):
        inst = input_paid_media_live_photo
        for attr in inst.__slots__:
            assert getattr(inst, attr, "err") != "err", f"got extra slot '{attr}'"
        assert len(mro_slots(inst)) == len(set(mro_slots(inst))), "duplicate slot"

    def test_expected_values(self, input_paid_media_live_photo):
        assert input_paid_media_live_photo.type == self.type_
        assert input_paid_media_live_photo.media == self.media
        assert input_paid_media_live_photo.photo == self.photo

    def test_to_dict(self, input_paid_media_live_photo):
        input_paid_media_live_photo_dict = input_paid_media_live_photo.to_dict()
        assert input_paid_media_live_photo_dict["type"] == input_paid_media_live_photo.type
        assert input_paid_media_live_photo_dict["media"] == input_paid_media_live_photo.media
        assert input_paid_media_live_photo_dict["photo"] == input_paid_media_live_photo.photo

    def test_with_photo(self, offline_video, offline_photo):
        # fixtures found in conftest.py
        input_paid_media_live_photo = InputPaidMediaLivePhoto(offline_video, offline_photo)
        assert input_paid_media_live_photo.type == self.type_
        assert input_paid_media_live_photo.media == offline_video.file_id
        assert input_paid_media_live_photo.photo == offline_photo.file_id

    def test_with_photo_file(self, photo_file):
        # fixture found in conftest.py
        input_paid_media_live_photo = InputPaidMediaLivePhoto(photo_file, photo_file)
        assert input_paid_media_live_photo.type == self.type_
        assert isinstance(input_paid_media_live_photo.media, InputFile)
        assert isinstance(input_paid_media_live_photo.photo, InputFile)

    def test_with_local_files(self):
        input_paid_media_live_photo = InputPaidMediaLivePhoto(
            media=data_file("telegram.mp4"), photo=data_file("telegram.jpg")
        )
        assert input_paid_media_live_photo.media == data_file("telegram.mp4").as_uri()
        assert input_paid_media_live_photo.photo == data_file("telegram.jpg").as_uri()


@pytest.fixture(scope="module")
def offline_media_group(offline_photo, offline_thumb):
    return [
        InputMediaPhoto(offline_photo, caption="*photo* 1", parse_mode="Markdown"),
        InputMediaPhoto(offline_thumb, caption="<b>photo</b> 2", parse_mode="HTML"),
        InputMediaPhoto(
            offline_photo,
            caption="photo 3",
            caption_entities=[MessageEntity(MessageEntity.BOLD, 0, 5)],
        ),
    ]


@pytest.fixture(scope="module")
def offline_media_group_no_caption_args(offline_photo, offline_thumb):
    return [
        InputMediaPhoto(offline_photo),
        InputMediaPhoto(offline_thumb),
        InputMediaPhoto(offline_photo),
    ]


@pytest.fixture(scope="module")
def offline_media_group_no_caption_only_caption_entities(offline_photo):
    return [
        InputMediaPhoto(offline_photo, caption_entities=[MessageEntity(MessageEntity.BOLD, 0, 5)]),
        InputMediaPhoto(offline_photo, caption_entities=[MessageEntity(MessageEntity.BOLD, 0, 5)]),
    ]


@pytest.fixture(scope="module")
def offline_media_group_no_caption_only_parse_mode(offline_photo, offline_thumb):
    return [
        InputMediaPhoto(offline_photo, parse_mode="Markdown"),
        InputMediaPhoto(offline_thumb, parse_mode="HTML"),
    ]


@pytest.fixture(scope="module")
def media_group(photo, thumb):
    return [
        InputMediaPhoto(photo, caption="*photo* 1", parse_mode="Markdown"),
        InputMediaPhoto(thumb, caption="<b>photo</b> 2", parse_mode="HTML"),
        InputMediaPhoto(
            photo,
            caption="photo 3",
            caption_entities=[MessageEntity(MessageEntity.BOLD, 0, 5)],
        ),
    ]


@pytest.fixture(scope="module")
def media_group_no_caption_args(photo, thumb):
    return [
        InputMediaPhoto(photo),
        InputMediaPhoto(thumb),
        InputMediaPhoto(photo),
    ]


@pytest.fixture(scope="module")
def media_group_no_caption_only_caption_entities(photo, thumb):
    return [
        InputMediaPhoto(photo, caption_entities=[MessageEntity(MessageEntity.BOLD, 0, 5)]),
        InputMediaPhoto(photo, caption_entities=[MessageEntity(MessageEntity.BOLD, 0, 5)]),
    ]


@pytest.fixture(scope="module")
def media_group_no_caption_only_parse_mode(photo, thumb):
    return [
        InputMediaPhoto(photo, parse_mode="Markdown"),
        InputMediaPhoto(thumb, parse_mode="HTML"),
    ]


class TestSendMediaGroupWithoutRequest:
    async def test_send_media_group_throws_error_with_group_caption_and_individual_captions(
        self,
        offline_bot,
        chat_id,
        offline_media_group,
        offline_media_group_no_caption_only_caption_entities,
        offline_media_group_no_caption_only_parse_mode,
    ):
        for group in (
            offline_media_group,
            offline_media_group_no_caption_only_caption_entities,
            offline_media_group_no_caption_only_parse_mode,
        ):
            with pytest.raises(
                ValueError,
                match="You can only supply either group caption or media with captions\\.",
            ):
                await offline_bot.send_media_group(chat_id, group, caption="foo")

    async def test_send_media_group_custom_filename(
        self,
        offline_bot,
        chat_id,
        photo_file,
        animation_file,
        audio_file,
        video_file,
        monkeypatch,
    ):
        async def make_assertion(url, request_data: RequestData, *args, **kwargs):
            result = all(
                field_tuple[0] == "custom_filename"
                for field_tuple in request_data.multipart_data.values()
            )
            if result is True:
                raise Exception("Test was successful")

        monkeypatch.setattr(offline_bot.request, "post", make_assertion)

        media = [
            InputMediaAnimation(animation_file, filename="custom_filename"),
            InputMediaAudio(audio_file, filename="custom_filename"),
            InputMediaPhoto(photo_file, filename="custom_filename"),
            InputMediaVideo(video_file, filename="custom_filename"),
        ]

        with pytest.raises(Exception, match="Test was successful"):
            await offline_bot.send_media_group(chat_id, media)

    async def test_send_media_group_with_thumbs(
        self, offline_bot, chat_id, video_file, photo_file, monkeypatch
    ):
        async def make_assertion(method, url, request_data: RequestData, *args, **kwargs):
            files = request_data.multipart_data
            video_check = files[input_video.media.attach_name] == input_video.media.field_tuple
            thumb_check = (
                files[input_video.thumbnail.attach_name] == input_video.thumbnail.field_tuple
            )
            result = video_check and thumb_check
            raise Exception(f"Test was {'successful' if result else 'failing'}")

        monkeypatch.setattr(offline_bot.request, "_request_wrapper", make_assertion)
        input_video = InputMediaVideo(video_file, thumbnail=photo_file)
        with pytest.raises(Exception, match="Test was successful"):
            await offline_bot.send_media_group(chat_id, [input_video, input_video])

    async def test_edit_message_media_with_thumb(
        self, offline_bot, chat_id, video_file, photo_file, monkeypatch
    ):
        async def make_assertion(
            method: str, url: str, request_data: RequestData | None = None, *args, **kwargs
        ):
            files = request_data.multipart_data
            video_check = files[input_video.media.attach_name] == input_video.media.field_tuple
            thumb_check = (
                files[input_video.thumbnail.attach_name] == input_video.thumbnail.field_tuple
            )
            result = video_check and thumb_check
            raise Exception(f"Test was {'successful' if result else 'failing'}")

        monkeypatch.setattr(offline_bot.request, "_request_wrapper", make_assertion)
        input_video = InputMediaVideo(video_file, thumbnail=photo_file)
        with pytest.raises(Exception, match="Test was successful"):
            await offline_bot.edit_message_media(
                chat_id=chat_id, message_id=123, media=input_video
            )

    @pytest.mark.parametrize(
        ("default_bot", "custom"),
        [
            ({"parse_mode": ParseMode.HTML}, None),
            ({"parse_mode": ParseMode.HTML}, ParseMode.MARKDOWN_V2),
            ({"parse_mode": None}, ParseMode.MARKDOWN_V2),
        ],
        indirect=["default_bot"],
    )
    async def test_send_media_group_default_quote_parse_mode(
        self, default_bot, chat_id, offline_media_group, custom, monkeypatch
    ):
        async def make_assertion(url, request_data: RequestData, *args, **kwargs):
            assert request_data.parameters["reply_parameters"].get("quote_parse_mode") == (
                custom or default_bot.defaults.quote_parse_mode
            )
            return [make_message("dummy reply").to_dict()]

        kwargs = {"message_id": 1}
        if custom is not None:
            kwargs["quote_parse_mode"] = custom

        monkeypatch.setattr(default_bot.request, "post", make_assertion)
        await default_bot.send_media_group(
            chat_id, offline_media_group, reply_parameters=ReplyParameters(**kwargs)
        )


class CustomSequence(Sequence):
    def __init__(self, items):
        self.items = items

    def __getitem__(self, index):
        return self.items[index]

    def __len__(self):
        return len(self.items)


class TestSendMediaGroupWithRequest:
    async def test_send_media_group_photo(self, bot, chat_id, media_group):
        messages = await bot.send_media_group(chat_id, media_group)
        assert isinstance(messages, tuple)
        assert len(messages) == 3
        assert all(isinstance(mes, Message) for mes in messages)
        assert all(mes.media_group_id == messages[0].media_group_id for mes in messages)
        assert all(mes.caption == f"photo {idx + 1}" for idx, mes in enumerate(messages))
        assert all(
            mes.caption_entities == (MessageEntity(MessageEntity.BOLD, 0, 5),) for mes in messages
        )

    async def test_send_media_group_new_files(self, bot, chat_id, video_file, photo_file):
        async def func():
            return await bot.send_media_group(
                chat_id,
                [
                    InputMediaVideo(video_file),
                    InputMediaPhoto(photo_file),
                    InputMediaPhoto(data_file("telegram.jpg").read_bytes()),
                ],
            )

        messages = await expect_bad_request(
            func, "Type of file mismatch", "Telegram did not accept the file."
        )

        assert isinstance(messages, tuple)
        assert len(messages) == 3
        assert all(isinstance(mes, Message) for mes in messages)
        assert all(mes.media_group_id == messages[0].media_group_id for mes in messages)

    @pytest.mark.parametrize("sequence_type", [list, tuple, CustomSequence])
    @pytest.mark.parametrize("bot_class", ["raw_bot", "ext_bot"])
    async def test_send_media_group_different_sequences(
        self, bot, chat_id, media_group, sequence_type, bot_class, raw_bot
    ):
        """Test that send_media_group accepts different sequence types. This test ensures that
        Bot._insert_defaults works for arbitrary sequence types."""
        bot = bot if bot_class == "ext_bot" else raw_bot

        messages = await bot.send_media_group(chat_id, sequence_type(media_group))
        assert isinstance(messages, tuple)
        assert len(messages) == 3
        assert all(isinstance(mes, Message) for mes in messages)
        assert all(mes.media_group_id == messages[0].media_group_id for mes in messages)

    async def test_send_media_group_with_message_thread_id(
        self, bot, real_topic, forum_group_id, media_group
    ):
        messages = await bot.send_media_group(
            forum_group_id,
            media_group,
            message_thread_id=real_topic.message_thread_id,
        )
        assert isinstance(messages, tuple)
        assert len(messages) == 3
        assert all(isinstance(mes, Message) for mes in messages)
        assert all(i.message_thread_id == real_topic.message_thread_id for i in messages)

    @pytest.mark.parametrize(
        ("caption", "parse_mode", "caption_entities"),
        [
            # same combinations of caption options as in media_group fixture
            ("*photo* 1", "Markdown", None),
            ("<b>photo</b> 1", "HTML", None),
            ("photo 1", None, [MessageEntity(MessageEntity.BOLD, 0, 5)]),
        ],
    )
    async def test_send_media_group_with_group_caption(
        self,
        bot,
        chat_id,
        media_group_no_caption_args,
        caption,
        parse_mode,
        caption_entities,
    ):
        # prepare a copy to check later on if calling the method has caused side effects
        copied_media_group = media_group_no_caption_args.copy()

        messages = await bot.send_media_group(
            chat_id,
            media_group_no_caption_args,
            caption=caption,
            parse_mode=parse_mode,
            caption_entities=caption_entities,
        )

        # Check that the method had no side effects:
        # original group was not changed and 1st item still points to the same object
        # (1st item must be copied within the method before adding the caption)
        assert media_group_no_caption_args == copied_media_group
        assert media_group_no_caption_args[0] is copied_media_group[0]

        assert not any(item.parse_mode for item in media_group_no_caption_args)

        assert isinstance(messages, tuple)
        assert len(messages) == 3
        assert all(isinstance(mes, Message) for mes in messages)

        first_message, other_messages = messages[0], messages[1:]
        assert all(mes.media_group_id == first_message.media_group_id for mes in messages)

        # Make sure first message got the caption, which will lead
        # to Telegram displaying its caption as group caption
        assert first_message.caption
        assert first_message.caption_entities == (MessageEntity(MessageEntity.BOLD, 0, 5),)

        # Check that other messages have no captions
        assert all(mes.caption is None for mes in other_messages)
        assert not any(mes.caption_entities for mes in other_messages)

    async def test_send_media_group_all_args(self, bot, raw_bot, chat_id, media_group):
        ext_bot = bot
        # We need to test 1) below both the bot and raw_bot and setting this up with
        # pytest.parametrize appears to be difficult ...
        aws = {b.send_message(chat_id=chat_id, text="test") for b in (ext_bot, raw_bot)}
        for msg_task in asyncio.as_completed(aws):
            m1 = await msg_task
            copied_media_group = copy.copy(media_group)
            messages = await m1.get_bot().send_media_group(
                chat_id,
                media_group,
                disable_notification=True,
                reply_to_message_id=m1.message_id,
                protect_content=True,
            )

            # 1)
            # make sure that the media_group was not modified
            assert media_group == copied_media_group
            assert all(
                a.parse_mode == b.parse_mode
                for a, b in zip(media_group, copied_media_group, strict=False)
            )

            assert isinstance(messages, tuple)
            assert len(messages) == 3
            assert all(isinstance(mes, Message) for mes in messages)
            assert all(mes.media_group_id == messages[0].media_group_id for mes in messages)
            assert all(mes.caption == f"photo {idx + 1}" for idx, mes in enumerate(messages))
            assert all(
                mes.caption_entities == (MessageEntity(MessageEntity.BOLD, 0, 5),)
                for mes in messages
            )
            assert all(mes.has_protected_content for mes in messages)

    async def test_send_media_group_with_spoiler(self, bot, chat_id, photo_file, video_file):
        # Media groups can't contain Animations, so that is tested in test_animation.py
        media = [
            InputMediaPhoto(photo_file, has_spoiler=True),
            InputMediaVideo(video_file, has_spoiler=True),
        ]
        messages = await bot.send_media_group(chat_id, media)
        assert isinstance(messages, tuple)
        assert len(messages) == 2
        assert all(isinstance(mes, Message) for mes in messages)
        assert all(mes.media_group_id == messages[0].media_group_id for mes in messages)
        assert all(mes.has_media_spoiler for mes in messages)

    async def test_edit_message_media(self, bot, raw_bot, chat_id, media_group):
        ext_bot = bot
        # We need to test 1) below both the bot and raw_bot and setting this up with
        # pytest.parametrize appears to be difficult ...
        aws = {b.send_media_group(chat_id, media_group) for b in (ext_bot, raw_bot)}
        for msg_task in asyncio.as_completed(aws):
            messages = await msg_task
            cid = messages[-1].chat.id
            mid = messages[-1].message_id
            copied_media = copy.copy(media_group[0])
            new_message = (
                await messages[-1]
                .get_bot()
                .edit_message_media(chat_id=cid, message_id=mid, media=media_group[0])
            )
            assert isinstance(new_message, Message)

            # 1)
            # make sure that the media was not modified
            assert media_group[0].parse_mode == copied_media.parse_mode

    async def test_edit_message_media_new_file(self, bot, chat_id, media_group, thumb_file):
        messages = await bot.send_media_group(chat_id, media_group)
        cid = messages[-1].chat.id
        mid = messages[-1].message_id
        new_message = await bot.edit_message_media(
            chat_id=cid, message_id=mid, media=InputMediaPhoto(thumb_file)
        )
        assert isinstance(new_message, Message)

    @pytest.mark.parametrize(
        ("default_bot", "custom"),
        [
            ({"allow_sending_without_reply": True}, None),
            ({"allow_sending_without_reply": False}, None),
            ({"allow_sending_without_reply": False}, True),
        ],
        indirect=["default_bot"],
    )
    async def test_send_media_group_default_allow_sending_without_reply(
        self, default_bot, chat_id, media_group, custom
    ):
        reply_to_message = await default_bot.send_message(chat_id=chat_id, text="test")
        await reply_to_message.delete()
        if custom is not None:
            messages = await default_bot.send_media_group(
                chat_id,
                media_group,
                allow_sending_without_reply=custom,
                reply_to_message_id=reply_to_message.message_id,
            )
            assert [m.reply_to_message is None for m in messages]
        elif default_bot.defaults.allow_sending_without_reply:
            messages = await default_bot.send_media_group(
                chat_id, media_group, reply_to_message_id=reply_to_message.message_id
            )
            assert [m.reply_to_message is None for m in messages]
        else:
            with pytest.raises(BadRequest, match="Message to be replied not found"):
                await default_bot.send_media_group(
                    chat_id, media_group, reply_to_message_id=reply_to_message.message_id
                )

    @pytest.mark.parametrize("default_bot", [{"protect_content": True}], indirect=True)
    async def test_send_media_group_default_protect_content(
        self, chat_id, media_group, default_bot
    ):
        tasks = asyncio.gather(
            default_bot.send_media_group(chat_id, media_group),
            default_bot.send_media_group(chat_id, media_group, protect_content=False),
        )
        protected, unprotected = await tasks
        assert all(msg.has_protected_content for msg in protected)
        assert not all(msg.has_protected_content for msg in unprotected)

    @pytest.mark.parametrize("default_bot", [{"parse_mode": ParseMode.HTML}], indirect=True)
    async def test_send_media_group_default_parse_mode(
        self, chat_id, media_group_no_caption_args, default_bot
    ):
        default = await default_bot.send_media_group(
            chat_id, media_group_no_caption_args, caption="<b>photo</b> 1"
        )

        # make sure no parse_mode was set as a side effect
        assert not any(item.parse_mode for item in media_group_no_caption_args)

        tasks = asyncio.gather(
            default_bot.send_media_group(
                chat_id,
                media_group_no_caption_args.copy(),
                caption="*photo* 1",
                parse_mode=ParseMode.MARKDOWN_V2,
            ),
            default_bot.send_media_group(
                chat_id,
                media_group_no_caption_args.copy(),
                caption="<b>photo</b> 1",
                parse_mode=None,
            ),
        )
        overridden_markdown_v2, overridden_none = await tasks

        # Make sure first message got the caption, which will lead to Telegram
        # displaying its caption as group caption
        assert overridden_none[0].caption == "<b>photo</b> 1"
        assert not overridden_none[0].caption_entities
        # First messages in these two groups have to have caption "photo 1"
        # because of parse mode (default or explicit)
        for mes_group in (default, overridden_markdown_v2):
            first_message = mes_group[0]
            assert first_message.caption == "photo 1"
            assert first_message.caption_entities == (MessageEntity(MessageEntity.BOLD, 0, 5),)

        # This check is valid for all 3 groups of messages
        for mes_group in (default, overridden_markdown_v2, overridden_none):
            first_message, other_messages = mes_group[0], mes_group[1:]
            assert all(mes.media_group_id == first_message.media_group_id for mes in mes_group)
            # Check that messages from 2nd message onwards have no captions
            assert all(mes.caption is None for mes in other_messages)
            assert not any(mes.caption_entities for mes in other_messages)

    @pytest.mark.parametrize(
        "default_bot", [{"parse_mode": ParseMode.HTML}], indirect=True, ids=["HTML-Bot"]
    )
    @pytest.mark.parametrize(
        "media_type", ["animation", "document", "audio", "live_photo", "photo", "video"]
    )
    async def test_edit_message_media_default_parse_mode(
        self,
        chat_id,
        default_bot,
        media_type,
        animation,
        document,
        audio,
        photo,
        video,
    ):
        html_caption = "<b>bold</b> <i>italic</i> <code>code</code>"
        markdown_caption = "*bold* _italic_ `code`"
        test_caption = "bold italic code"
        test_entities = [
            MessageEntity(MessageEntity.BOLD, 0, 4),
            MessageEntity(MessageEntity.ITALIC, 5, 6),
            MessageEntity(MessageEntity.CODE, 12, 4),
        ]

        def build_media(parse_mode, med_type):
            kwargs = {}
            if parse_mode != ParseMode.HTML:
                kwargs["parse_mode"] = parse_mode
                kwargs["caption"] = markdown_caption
            else:
                kwargs["caption"] = html_caption

            if med_type == "animation":
                return InputMediaAnimation(animation, **kwargs)
            if med_type == "document":
                return InputMediaDocument(document, **kwargs)
            if med_type == "audio":
                return InputMediaAudio(audio, **kwargs)
            if med_type == "photo":
                return InputMediaPhoto(photo, **kwargs)
            if med_type == "video":
                return InputMediaVideo(video, **kwargs)
            if med_type == "live_photo":
                return InputMediaLivePhoto(video, photo, **kwargs)
            return None

        message = await default_bot.send_photo(chat_id=chat_id, photo=photo)

        media = build_media(parse_mode=ParseMode.HTML, med_type=media_type)
        copied_media = copy.copy(media)
        message = await default_bot.edit_message_media(
            media,
            message.chat_id,
            message.message_id,
        )
        assert message.caption == test_caption
        assert message.caption_entities == tuple(test_entities)
        # make sure that the media was not modified
        assert media.parse_mode == copied_media.parse_mode

        # Remove caption to avoid "Message not changed"
        await message.edit_caption()

        media = build_media(parse_mode=ParseMode.MARKDOWN_V2, med_type=media_type)
        copied_media = copy.copy(media)
        message = await default_bot.edit_message_media(
            media,
            message.chat_id,
            message.message_id,
        )
        assert message.caption == test_caption
        assert message.caption_entities == tuple(test_entities)
        # make sure that the media was not modified
        assert media.parse_mode == copied_media.parse_mode

        # Remove caption to avoid "Message not changed"
        await message.edit_caption()

        media = build_media(parse_mode=None, med_type=media_type)
        copied_media = copy.copy(media)
        message = await default_bot.edit_message_media(
            media,
            message.chat_id,
            message.message_id,
        )
        assert message.caption == markdown_caption
        assert message.caption_entities == ()
        # make sure that the media was not modified
        assert media.parse_mode == copied_media.parse_mode

    async def test_send_paid_media(self, bot, chat_id, photo_file, video_file):
        msg = await bot.send_paid_media(
            chat_id=chat_id,
            star_count=20,
            media=[
                InputPaidMediaPhoto(media=photo_file),
                InputPaidMediaVideo(media=video_file),
            ],
            caption="bye onlyfans",
            show_caption_above_media=True,
        )

        assert isinstance(msg, Message)
        assert msg.caption == "bye onlyfans"
        assert msg.show_caption_above_media
        assert msg.paid_media.star_count == 20
