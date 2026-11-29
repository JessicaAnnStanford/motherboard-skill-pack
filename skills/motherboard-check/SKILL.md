---
name: motherboard-check
description: >-
  Check a caption, story, carousel, email, reel script or comment reply against
  the teacher's own rules before it goes out: AI-sounding words, hidden
  characters, long dashes, a "tap the link" with no link, more than one
  comment word, selling on an account that never sells, too many hashtags,
  a hook over 3 seconds. Use for "/motherboard-check", "check this post",
  "does this sound like AI", or before anything is scheduled or sent.
---

# motherboard-check (the post checker)

A small program in this folder, `teacher_check.py`, does the checking. It
needs nothing installed and never uses the internet. Use it on every post.

## First time: make her settings file
Ask (1 question at a time, skip what you know from her Rules doc):
1. Her accounts, a short key for each (like SHOP and FUN), and whether each
   one sells.
2. The comment word each account's automatic DM answers.
3. Old brand names to catch.
4. Her style rules: emoji yes or no, numerals, long dashes (default: none).
Write `~/.claude/motherboard/check.json` shaped like `settings.example.json`.
In the Claude app with no home folder, keep the settings in her Rules doc and
write the file into your working folder at the start of each run.

## Every time
1. Save the draft to a text file.
2. Run:
   ```
   python3 teacher_check.py draft.txt --kind caption --acct SHOP
   ```
   Kinds: caption, story, carousel, email, reel, reply, meme. Add `--has-link`
   only when the post really gets a tappable link. Add `--fix clean.txt` to
   write a copy with hidden characters, long dashes and curly quotes fixed.
   For reels add `--target 30` (seconds).
3. Fix every FIX line, then run it again until RESULT says PASS. "look" lines
   are judgment calls: fix them when they make the post better.
4. Note "checked: PASS" in the Social Log row (Team Log for emails).

## What it is and is not
It catches the mechanical problems that make a post look rushed or robotic,
and the costly mistake of promising a link nobody can tap. It cannot tell
which of 2 good posts will do better: her own numbers decide that.
