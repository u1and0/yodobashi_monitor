#!/usr/bin/env python3
import sys
import os
from line import broadcast_message
from monitor import loop

VERSION = "v0.1.0"
CHECK_INTERVAL_SEC = 10
# 実行パスではなく、このファイルがあるディレクトリと同ディレクトリのREADMEを指定したい
current_file_path = os.path.abspath(__file__)
current_dir = os.path.dirname(current_file_path)
README = os.path.join(current_dir, "README.md")


def argparse():
    if "-v" in sys.argv or "--version" in sys.argv:
        print("yodobashi_monitor", VERSION)
        exit(0)
    if "-h" in sys.argv or "--help" in sys.argv and os.path.exists(README):
        with open(README, "r", encoding="utf-8") as f:
            print(f.read())
            exit(0)


if __name__ == "__main__":
    argparse()
    url = sys.argv[-1]
    msg = f"""
監視開始: {url}
チェック間隔: {CHECK_INTERVAL_SEC}秒
"""
    broadcast_message(msg)
    print(msg)
    loop(url, CHECK_INTERVAL_SEC)
