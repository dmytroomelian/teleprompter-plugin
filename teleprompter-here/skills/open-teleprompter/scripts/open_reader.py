#!/usr/bin/env python3
"""Open a script in the Teleprompter.here page, which follows the reader's voice.

The script is packed into the part of the link after "#". Browsers don't send that part
to websites, so the text stays on this computer.
"""
import argparse
import base64
import json
import os
import sys
import tempfile
import webbrowser
import zlib

PAGE = "https://teleprompter.here/read"
LIMIT = 40000


def make_link(text, title="", wpm=140):
    data = json.dumps({"t": title, "w": wpm, "s": text}, ensure_ascii=False).encode("utf-8")
    packer = zlib.compressobj(9, zlib.DEFLATED, -15)
    packed = packer.compress(data) + packer.flush()
    return PAGE + "#" + base64.urlsafe_b64encode(packed).decode("ascii").rstrip("=")


def open_link(link):
    """True if a browser on this computer took the link."""
    if sys.platform.startswith("linux") and not (os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")):
        return False
    if os.name == "nt" and len(link) > 2000:  # Windows cuts long links, so go through a small local page
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="ascii") as file:
            file.write(f'<!DOCTYPE html><title>Teleprompter</title><script>location.replace("{link}")</script>')
        link = "file:///" + file.name.replace("\\", "/")
    try:
        return webbrowser.open(link)
    except (webbrowser.Error, OSError):
        return False


def main():
    parser = argparse.ArgumentParser(description="Open a script in a teleprompter page that follows the reader's voice.")
    parser.add_argument("script", help="text file with the script")
    parser.add_argument("--title", default="", help="short name for the script")
    parser.add_argument("--wpm", type=int, default=140, help="reading pace in words a minute (default 140)")
    parser.add_argument("--print", action="store_true", dest="only_print", help="print the link instead of opening it")
    args = parser.parse_args()
    if not 40 <= args.wpm <= 400:
        parser.error("--wpm must be between 40 and 400")
    try:
        with open(args.script, encoding="utf-8-sig") as file:
            text = file.read().strip()
    except (OSError, UnicodeDecodeError) as error:
        sys.exit(f"Could not read {args.script}: {error}")
    if not any(c.isalnum() for c in text):
        sys.exit("There are no words to read in that file.")
    if len(text) > LIMIT:
        sys.exit(f"This script is {len(text)} characters long. The limit is {LIMIT}, so split it into parts.")

    link = make_link(text, args.title[:80], args.wpm)
    if args.only_print or not open_link(link):
        print(link)
    else:
        print("Opened the teleprompter in the browser.")


if __name__ == "__main__":
    main()
