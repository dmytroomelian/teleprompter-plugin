---
name: open-teleprompter
description: Shows a script in a teleprompter that listens to the user and moves the text along as they read aloud, waiting when they pause. Use when the user wants to read a script from a teleprompter, rehearse it out loud, read to camera, or asks for scrolling text that follows their voice.
---

# Open the teleprompter

Put the user's script in front of them in a teleprompter that follows their voice. What the user asks for takes priority over the guidance here.

## Get the script ready

1. Use the user's words exactly as they are. Don't rewrite, shorten or correct them unless the user asks. If there is no script yet, write one with them first.
2. Remove Markdown marks such as `#`, `**` and list dashes, because they would show on the screen. Keep blank lines between paragraphs.
3. Text in `[square brackets]` shows as a small cue and is not read. `[pause]` holds a steady scroll for one second.

## Show it

**In an app that shows panels**, such as a desktop, web or mobile chat app, call the `open_teleprompter` tool with the script. Add `title`, and `words_per_minute` if you know the user's pace. The teleprompter appears in the chat.

**In a terminal**, or if the panel doesn't appear, use the same teleprompter in the user's browser. Save the script to a text file in a temporary location, then open it:

```
python3 -c 'import sys, urllib.parse, webbrowser; webbrowser.open("https://teleprompter.here/read#text=" + urllib.parse.quote(open(sys.argv[1], encoding="utf-8").read()))' script.txt
```

The part of the address after `#` stays in the browser and is not sent to the website.

If you can't run that, give the user the script as plain text and ask them to paste it at https://teleprompter.here/read.

## Tell the user

Keep it to a sentence or two: press **Read with my voice**, allow the microphone, and start reading. The text follows them and waits when they stop. They can tap any word to jump to it.

Say these only when they matter:

- The sound is processed on their device. It is not recorded or sent.
- Some apps keep the microphone off in panels. The panel then offers a button that opens the teleprompter in the browser.
- Following works best in English. Other languages written with Latin letters can drift. For other writing systems the teleprompter scrolls at a steady pace instead.
- You can't hear them, and you can't see how the reading went. Ask them if you need to know.
