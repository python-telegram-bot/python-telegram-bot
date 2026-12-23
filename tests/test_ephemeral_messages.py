from telegram import BotCommand, EphemeralMessageParameters, ReplyParameters


def test_ephemeral_messages():
    params = EphemeralMessageParameters(
        receiver_user_id=123,
        callback_query_id="cq_1",
        replace_callback_query_message=False,
    )
    assert params.to_dict() == {
        "receiver_user_id": 123,
        "callback_query_id": "cq_1",
        "replace_callback_query_message": False,
    }
    assert EphemeralMessageParameters.de_json(params.to_dict(), None) == params

    rp = ReplyParameters(ephemeral_message_id=42)
    assert rp.message_id is None
    assert rp.ephemeral_message_id == 42

    cmd = BotCommand("help", "Show help", is_ephemeral=True)
    assert cmd.is_ephemeral is True
