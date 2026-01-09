#!/usr/bin/env python3
import sys
import os
from monitor import loop

VERSION = "v0.1.0"
CHECK_INTERVAL_SEC = 60
README = "README.md"

if __name__ == "__main__":
    if "-v" in sys.argv or "--version" in sys.argv:
        print("yodobashi_monitor", VERSION)
        exit(0)
    if "-h" in sys.argv or "--help" in sys.argv and os.path.exists(README):
        with open(README, "r", encoding="utf-8") as f:
            print(f.read())
            exit(0)

    loop(sys.argv[-1], CHECK_INTERVAL_SEC)
