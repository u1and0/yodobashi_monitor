#!/usr/bin/env python3
from monitor import loop

TARGET_URL = "https://www.yodobashi.com/product/100000001009595962/"
CHECK_INTERVAL_SEC = 60


if __name__ == "__main__":
    loop(TARGET_URL, CHECK_INTERVAL_SEC)
