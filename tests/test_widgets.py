from telegram import (
    InputSharedWidgetMessageContent,
    InputWidgetMessageContent,
    SharedWidgetQuery,
    Widget,
    WidgetQuery,
    WidgetQueryTypeData,
    WidgetQueryTypeSentTransaction,
    WidgetQueryTypeSignData,
    WidgetQueryWallet,
)


def test_widgets():
    widget = Widget(html="<b>Hi</b>", id="w1", width=300, height=200, public_data="p", chat_data="c")
    assert Widget.de_json(widget.to_dict(), None) == widget

    user_dict = {"id": 1, "is_bot": False, "first_name": "Alice"}
    wq_data = {
        "id": "q1",
        "from": user_dict,
        "chat_instance": "ci_1",
        "type": {"type": "data"},
        "data": "payload",
        "widget_id": "w1",
    }
    wq = WidgetQuery.de_json(wq_data, None)
    assert isinstance(wq.type, WidgetQueryTypeData)
    assert wq.from_user.id == 1

    wq_sign = WidgetQueryTypeSignData.de_json(
        {
            "wallet": {"address": "EQ...", "amount": "1000"},
            "sign_data": "{}",
        },
        None,
    )
    assert isinstance(wq_sign.wallet, WidgetQueryWallet)

    wq_tx = WidgetQueryTypeSentTransaction.de_json(
        {
            "wallet": {"address": "EQ...", "amount": "1000"},
            "msg_hash": "abc",
        },
        None,
    )
    assert wq_tx.msg_hash == "abc"

    swq = SharedWidgetQuery.de_json(
        {
            "id": "sq1",
            "from": user_dict,
            "type": {"type": "data"},
            "data": "d",
            "widget_id": "w1",
        },
        None,
    )
    assert swq.widget_id == "w1"

    iwmc = InputWidgetMessageContent(html="<p>test</p>", allow_queries=True)
    iswmc = InputSharedWidgetMessageContent(widget_id="w1", chat_data="cd")
    assert iwmc.html == "<p>test</p>"
    assert iswmc.widget_id == "w1"
