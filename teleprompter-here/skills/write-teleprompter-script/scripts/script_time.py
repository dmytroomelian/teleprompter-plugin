#!/usr/bin/env python3
"""Tell how long a script takes to read aloud. Reads one text file, prints a few lines."""
import argparse
import re
import sys

CUE = re.compile(r"\[[^\[\]]*\]")
NO_SPACES = re.compile(r"[\u0e00-\u0eff\u1000-\u109f\u1780-\u17ff\u3040-\u30ff\u3400-\u9fff]")


def spoken_words(text):
    """Words that are said out loud. Text in [square brackets] is a cue, not speech."""
    return [w for w in CUE.sub(" ", text).split() if any(c.isalnum() for c in w)]


def pauses(text):
    """Each [pause] is held for one second."""
    return sum(1 for cue in CUE.findall(text) if cue[1:-1].strip().lower() == "pause")


def clock(seconds):
    seconds = round(seconds)
    return f"{seconds // 60}:{seconds % 60:02d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", help="text file with the script")
    parser.add_argument("--wpm", type=float, default=140, help="reading pace in words a minute (default 140)")
    parser.add_argument("--target", type=float, help="wanted length in seconds")
    args = parser.parse_args()
    if not 40 <= args.wpm <= 400:
        parser.error("--wpm must be between 40 and 400")
    if args.target is not None and args.target <= 0:
        parser.error("--target must be more than 0 seconds")

    try:
        with open(args.script, encoding="utf-8-sig") as file:
            text = file.read()
    except (OSError, UnicodeDecodeError) as error:
        sys.exit(f"Could not read {args.script}: {error}")

    words = spoken_words(text)
    if not words:
        sys.exit("There are no words to read in that file.")
    if len(NO_SPACES.findall(text)) > len(words):
        sys.exit("This language is written without spaces between words, so the timer can't count its words.")

    seconds = len(words) * 60 / args.wpm + pauses(text)
    print(f"Words: {len(words)}")
    print(f"Time: {clock(seconds)} at {args.wpm:g} words a minute")
    if args.target is not None:
        change = round((args.target - seconds) * args.wpm / 60)
        print(f"Target: {clock(args.target)}")
        if abs(seconds - args.target) <= args.target * 0.05:
            print("Fits: yes")
        else:
            print(f"Fits: no, {'add' if change > 0 else 'cut'} about {abs(change)} words")


if __name__ == "__main__":
    main()
