# Teleprompter.here

A teleprompter that follows your voice, inside your AI assistant. Read your script aloud and the text keeps pace with you. Stop, and it waits.

## What it does

**Follows you as you read.** The teleprompter opens in the conversation. Press **Read with my voice**, allow the microphone and start. It highlights the word you are on and moves the text along. If you skip a line or repeat one, it finds you again. Tap any word to jump to it.

**Writes scripts that fit.** Give your assistant notes, an outline or a draft. It writes the way people talk, measures the script at your reading pace and adjusts it to the length you asked for. It uses only the facts you give it and marks any gaps.

## Try it

- "Open this script in the teleprompter so I can read it aloud."
- "Turn these notes into a 60-second script, then open it in the teleprompter."
- "Cut this talk to three minutes. I speak at about 150 words a minute."

## Install

In Claude Code:

```
/plugin install teleprompter-here --marketplace dmytroomelian/teleprompter-plugin
```

In Codex:

```
codex plugin marketplace add dmytroomelian/teleprompter-plugin
codex plugin add teleprompter-here@teleprompter-here
```

## Where it works

| Where you are | What you get |
| --- | --- |
| Apps that show panels and allow the microphone | The teleprompter in the conversation, following your voice |
| Apps that keep the microphone off in panels | The teleprompter in the conversation, with a button that opens it in your browser to listen |
| Terminals, such as Claude Code or the Codex CLI | The teleprompter in your browser |

Voice following works best in English. Other languages written with Latin letters can drift. Scripts in other alphabets scroll at a steady pace, and so can any script if you prefer that.

## Controls

| Control | Key |
| --- | --- |
| Start or pause | Space |
| Next or previous line | Right, Left |
| Larger or smaller text | +, − |
| Mirror, for teleprompter glass | M |
| Full screen | F |
| Start over | Home |
| Faster or slower steady scroll | Up, Down |

Text in `[square brackets]` is a cue: it is shown but not read or counted. `[pause]` holds a steady scroll for one second.

## What it runs and what it sends

- **Your voice stays on your device.** The page compares the sound with your script as you read. It does not record, keep or send the sound.
- **Your script goes to teleprompter.here when the panel opens.** The plugin's server, `https://teleprompter.here/mcp`, counts the words and returns the script to the panel. It does not store or log the text. It needs no account.
- **In a browser, your script stays in the browser.** It travels in the part of the link after the `#`, which browsers don't send to websites. The link holds the whole script, so share it only with people who may read it.
- **Two small Python scripts** run on your computer when your assistant has a terminal. `script_time.py` counts words and time. `open_reader.py` opens the teleprompter in your browser. They need Python 3.9 or newer and install nothing.

The plugin collects nothing else. Your assistant handles your conversation under its own terms.

## If something doesn't work

- **"This app keeps the microphone off in panels."** Press **Open in my browser**.
- **"The microphone is blocked for this page."** Allow the microphone in your browser's address bar, then try again.
- **"I can't hear you yet."** Check that the right microphone is selected and not muted.
- **It lost your place.** Tap the word you are on.
- **"python3: command not found."** Install Python from python.org and try again.

## Help

Email [support@teleprompter.here](mailto:support@teleprompter.here), or see the [privacy policy](https://teleprompter.here/privacy) and [terms](https://teleprompter.here/terms).
