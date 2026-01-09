#!/usr/bin/env python3
import os
from linebot.v3.messaging import (
    Configuration,
    BroadcastRequest,
    ApiClient,
    MessagingApi,
    PushMessageRequest,
    TextMessage,
)

access_token = os.environ["LINE_CHANNEL_ACCESS_TOKEN"]
if not access_token:
    print("[Warning] LINEアクセストークンが見つかりません。標準出力のみで動作します。")
USER_ID = os.getenv("LINE_USER_ID")  # BOT自身のID

configuration = Configuration(access_token=access_token)


def push_message(message: str):
    """特定の友達に送る"""
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)

        line_bot_api.push_message(
            PushMessageRequest(to=USER_ID, messages=[TextMessage(text=message)])
        )


def broadcast_message(message: str):
    """友達全員に送る"""
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        line_bot_api.broadcast(BroadcastRequest(messages=[TextMessage(text=message)]))


if __name__ == "__main__":
    # push_message("hello world")
    broadcast_message("hello world")
    print("Done")
