#!/usr/bin/env python
#
#  A library that provides a Python interface to the Telegram Bot API
#  Copyright (C) 2015-2026
#  Leandro Toledo de Souza <devs@python-telegram-bot.org>
#
#  This program is free software: you can redistribute it and/or modify
#  it under the terms of the GNU Lesser Public License as published by
#  the Free Software Foundation, either version 3 of the License, or
#  (at your option) any later version.
#
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU Lesser Public License for more details.
#
#  You should have received a copy of the GNU Lesser Public License
#  along with this program.  If not, see [http://www.gnu.org/licenses/].

import asyncio

import pytest

from telegram.error import RetryAfter
from telegram.ext import AIORateLimiter, ExtBot


def test_merge_api_rl_kwargs_preserves_zero():
    assert ExtBot._extract_rl_kwargs(ExtBot._merge_api_rl_kwargs(None, 0)) == 0


async def test_zero_rate_limit_args_disables_retries(monkeypatch):
    limiter = AIORateLimiter(max_retries=2, overall_max_rate=0, group_max_rate=0)
    calls = 0

    async def callback():
        nonlocal calls
        calls += 1
        raise RetryAfter(retry_after=1)

    async def no_sleep(_):
        pass

    monkeypatch.setattr(asyncio, "sleep", no_sleep)

    with pytest.raises(RetryAfter):
        await limiter.process_request(
            callback=callback,
            args=(),
            kwargs={},
            endpoint="",
            data={},
            rate_limit_args=0,
        )

    assert calls == 1
