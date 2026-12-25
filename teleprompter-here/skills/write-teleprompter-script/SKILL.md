---
name: write-teleprompter-script
description: Writes or rewrites text as a script to read aloud, and measures how long it takes to say. Use when the user asks for a teleprompter script or a video, talk or speech script they will read out, asks how long a script takes to read aloud, or wants a script cut or extended to a number of seconds or minutes.
---

# Write a script to read aloud

Produce words the user can say naturally on the first read, at the length they need. What the user asks for takes priority over the guidance here.

## What you need

- The source: notes, an outline, a draft or a topic.
- The length, if they have one in mind. If they don't, write what the material needs and tell them how long it runs.
- Their reading pace. Use 140 words a minute unless they give one. If they tell you how long a passage took them, pace = words ÷ seconds × 60.

Ask a question only when you can't write anything useful without the answer. Otherwise make a sensible choice and say what you chose.

## Write it

- Write the way the user talks. Keep phrases from their notes that already sound like speech. Use contractions unless the occasion is formal.
- Put one idea in each sentence. If you would need a breath in the middle, split it.
- Open with the point. Skip greetings and "in this video" unless the user wants them.
- Write numbers, dates and symbols the way they are said: "about forty percent", "March third", "five dollars".
- Keep paragraphs to one to three sentences, with a blank line between them, so the reader can find their place.
- Use plain text only: no headings, bullets, bold, emoji or links. Everything on the page gets read out.
- Leave out stage directions unless the user asks for them. If they do, put them in square brackets on their own line, such as `[pause]` or `[show the chart]`. Bracketed text is not read aloud and is not counted.

Use only facts from the user or from sources they asked you to use. Never invent a statistic, a quote, a name, a customer or a personal story. If the script needs a fact you don't have, leave a clear gap such as `[your launch date]` and list the gaps after the script.

## Measure it

Don't estimate the length by eye. Save the script to a text file in a temporary location and run the timer in this skill's folder:

```
python3 scripts/script_time.py script.txt --wpm 140 --target 60
```

`--target` is in seconds. Leave it out when there is no target. The timer prints the word count, the time, and how many words to cut or add.

If the script is more than 5 percent away from the target, revise it and measure again. To shorten, cut whole ideas before you trim words. To lengthen, add detail from the source and never pad. Stop after three rounds and say how close it is.

If you can't run Python, count the words yourself, divide by the pace, and say the time is an estimate.

When the user only wants to know how long their script takes, measure it and answer. Don't rewrite it.

## Reply

Give the script first, ready to copy, then one line with the word count, the time and the pace, such as "139 words, about 1:00 at 140 words a minute." Add the list of gaps if there are any. Save it to a file only if the user asks for one.

If the user asked to read it from the teleprompter, open it there. Otherwise offer that in one short sentence.
