---
name: motherboard-posting
description: >-
  Set up the teacher's posting engine: Buffer for posts and stories, a posting
  plan, one comment word with an automatic DM so links can actually be tapped,
  the post checker on every post, and the Content week grid on the Motherboard.
  Use for "/motherboard-posting", "set up my posting", or after motherboard-team.
---

# motherboard-posting (Layer 7: the posting engine)

## Before you start
1. Read setup.md. Layers 1 to 4 must be done (the team helps but is not required).
2. Ask 1 question at a time, only what you cannot find:
   - Which accounts, and which one sells vs. builds the crowd?
   - How often can she realistically make new content each week?
   - Is Buffer (or another scheduler) connected? If not, 1 line: connect it in
     Claude's Connectors.

## Step 1: the posting plan (in the Current Plan, and the Social helper's block)
Per account: what posts on which days, at which times, in which format. Keep
it to what the team can fill every week: fewer posts that always go out beat a
big plan that misses. One idea per week can feed every format (the reel, the
carousel, the stories and the email all from the same product and pictures).

## Step 2: links people can tap (the most common mistake)
Schedulers like Buffer cannot add a link sticker to an Instagram story, and
links in Instagram captions cannot be tapped. So:
- Pick 1 comment word per account (her shop's short name works). Set up an
  automatic DM that sends the link when someone comments or replies with it:
  Meta Business Suite > Inbox > Automations (Comment to message, and a custom
  keyword for story replies) is free; LinkDM, ManyChat and similar tools work
  too. Keywords are exact: add the lowercase and capitalized versions.
- Every product post says "Comment [WORD] for the link" (on the last carousel
  slide only); stories say "Reply [WORD] for the link"; until the automation is
  tested, use "Link in my bio".
- Test it from a second account before the first post goes out.

## Step 3: pictures Buffer can read
Buffer posts only pictures from a public link. Make 1 folder for finished
social pictures only (never product files), set to anyone with the link. The
Social helper copies finished pictures there and logs each picture's link in
Social Log.

## Step 4: the post checker
Set up `/motherboard-check` (this pack) with her accounts, comment words and
old brand names. Every caption, story, carousel, email, reel script and reply
passes it before it is scheduled.

## Step 5: the Content week
Make sure the Motherboard's Content week tab is fed: the morning sweep builds
it from Social Log and the Work Queue each day. Check it shows this week.

## Finish
Update the Current Plan, the Rulebook's Social block and setup.md ("Layer 7
done"). Tell her in 3 lines: the comment word, when posting starts, and that
her Motherboard is complete. Then offer `/motherboard-fix` for when anything
ever feels off.
