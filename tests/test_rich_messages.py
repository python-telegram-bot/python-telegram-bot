import datetime as dtm

from telegram import (
    Chat,
    InputMediaVoiceNote,
    InputRichBlockParagraph,
    InputRichMessage,
    InputRichMessageContent,
    InputRichMessageMedia,
    MessageGenerationStopped,
    RichBlockParagraph,
    RichMessage,
    RichMessageButton,
    RichText,
    RichTextBold,
    RichTextButton,
    RichTextDateTime,
    Update,
)


def test_rich_messages():
    assert RichText.de_json("plain", None) == "plain"
    rt_list = RichText.de_json(
        [
            "hello ",
            {"type": "bold", "text": "world"},
            {"type": "button", "button": {"text": "Click", "callback_data": "cb"}},
        ],
        None,
    )
    assert rt_list[0] == "hello "
    assert isinstance(rt_list[1], RichTextBold)
    assert rt_list[1].text == "world"
    assert isinstance(rt_list[2], RichTextButton)
    assert isinstance(rt_list[2].button, RichMessageButton)

    rt_dt = RichText.de_json(
        {"type": "date_time", "text": "now", "unix_time": 1700000000},
        None,
    )
    assert isinstance(rt_dt, RichTextDateTime)
    assert isinstance(rt_dt.unix_time, dtm.datetime)

    rm = RichMessage.de_json(
        {"blocks": [{"type": "paragraph", "text": "Hi"}], "is_rtl": False},
        None,
    )
    assert isinstance(rm.blocks[0], RichBlockParagraph)
    assert rm.blocks[0].text == "Hi"

    irm = InputRichMessage(
        blocks=[InputRichBlockParagraph(text="Hello")],
        media=[
            InputRichMessageMedia(
                id="m1",
                media=InputMediaVoiceNote(media="file_id_1", duration=5),
            )
        ],
    )
    irmc = InputRichMessageContent(rich_message=irm)
    assert irmc.rich_message.blocks[0].text == "Hello"

    upd = Update.de_json(
        {
            "update_id": 99,
            "stopped_message_generation": {
                "chat": {"id": 1, "type": "private"},
                "draft_id": 7,
            },
        },
        None,
    )
    assert isinstance(upd.stopped_message_generation, MessageGenerationStopped)
    assert isinstance(upd.stopped_message_generation.chat, Chat)
    assert upd.stopped_message_generation.draft_id == 7
