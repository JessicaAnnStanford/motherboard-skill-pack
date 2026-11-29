#!/usr/bin/env python3
"""
teacher_check.py - the Motherboard post checker for teacher sellers.

Made by Jessica Ann Stanford (Teachers Follow Teachers) for the Motherboard
skill pack. Checks one caption, story, carousel, email, reel script or comment
reply against your own rules before it goes out. No installs, no internet,
nothing posted. It reads text and prints what to fix.

Your rules live in a settings file (see settings.example.json):
  ~/.claude/motherboard/check.json   (or pass --settings path)

Usage
  python3 teacher_check.py draft.txt --kind caption --acct SHOP
  python3 teacher_check.py draft.txt --kind story --acct SHOP --has-link
  python3 teacher_check.py script.txt --kind reel --acct SHOP --target 30
  python3 teacher_check.py draft.txt --kind email --fix clean.txt
  cat draft.txt | python3 teacher_check.py - --kind caption --acct FUN

Kinds: caption, story, carousel, email, reel, reply, meme
Exit code 0 = PASS (no FIX items), 1 = something to fix.
"""
import argparse, json, os, re, sys, unicodedata

DEFAULTS = {"accounts": {"SHOP": {"sells": True, "words": []}}, "old_brand": [],
            "no_emoji": True, "no_long_dashes": True, "numerals": True,
            "max_hashtags": 5, "meme_hashtags": 5, "shop_name": "my shop"}
CFG = dict(DEFAULTS)

WPM = 165  # speaking speed for timing reels

AI_WORDS = [
    "delve", "leverage", "utilize", "harness", "embark", "foster", "facilitate",
    "showcase", "unlock", "elevate", "streamline", "spearhead", "underscore",
    "cultivate", "amplify", "curated", "empower", "revolutionize", "seamless",
    "seamlessly", "robust", "game-changer", "game changer", "tapestry",
    "testament", "realm", "landscape", "navigate the", "journey", "holistic",
    "synergy", "transformative", "unparalleled", "meticulous", "meticulously",
    "vibrant", "bustling", "nestled", "boasts", "crucial", "pivotal", "myriad",
    "plethora", "in conclusion", "in summary", "to summarize", "furthermore",
    "moreover", "additionally", "dive in", "deep dive", "dive deep",
]
AI_PHRASES = [
    "in today's fast-paced world", "in today's digital age", "let's face it",
    "here's the thing", "picture this", "it's no secret that", "we've all been there",
    "let that sink in", "food for thought", "at the end of the day",
    "without further ado", "i'm thrilled to share", "i am excited to announce",
    "look no further", "whether you're a", "take it to the next level",
    "in this video", "in this post", "in today's video", "stop scrolling",
    "don't scroll", "follow for more", "double tap if", "tag someone who",
]
STRUCTURES = [
    (r"\bit'?s not (?:just|only) [^.!?\n]{2,60}[,.] it'?s\b", '"It\'s not just X, it\'s Y": say the one thing you mean.'),
    (r"\bnot only\b[^.!?\n]{2,80}\bbut also\b", '"Not only X but also Y": split it or drop the weaker half.'),
    (r"\b(?:this|it) (?:is(?:n'?t| not)) about [^.!?\n]{2,60}[.!] it'?s about\b", '"It isn\'t about X. It\'s about Y": lead with Y.'),
    (r"(?:^|\n)\s*(?:thoughts|agree|am i wrong)\?\s*$", 'Reflex question at the end: ask about this exact thing, in a way teachers answer in a few words.'),
]
FALSE_LINK = ["tap the link", "click the link", "swipe up", "link below", "link in caption",
              "tap here", "click here", "tap below"]
SELL_WORDS = ["shop", "buy", "sale", "% off", "price", "my store", "discount", "checkout", "purchase", "$"]
SPELLED = ["two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
           "eleven", "twelve", "fifteen", "twenty", "thirty", "forty", "fifty", "hundred"]
GREETING = re.compile(r"^\s*(hi|hey|hello|good morning|happy \w+day)\b", re.I)
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️]")
ASK = re.compile(r"\b((?i:comment|reply|dm me|type|send me))\s+[\"']?([A-Z]{2,12})\b")


def clean(text):
    """Fixes that are always safe: invisible characters, dashes, curly quotes."""
    out = []
    for ch in text:
        if ch in "      ":
            out.append(" ")
        elif unicodedata.category(ch) == "Cf" or 0xE0000 <= ord(ch) <= 0xE007F or ch == "­":
            continue
        else:
            out.append(ch)
    t = "".join(out)
    t = re.sub(r"\s*[—]\s*", ", ", t)       # em dash -> comma
    t = re.sub(r"\s*–\s*", " to ", t)        # en dash -> "to" (1-3 -> 1 to 3)
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("…", "...")):
        t = t.replace(a, b)
    return t


def secs(line):
    return len(re.findall(r"[A-Za-z0-9$%'-]+", line)) / WPM * 60


def check(text, kind, acct, has_link, target):
    fix, warn, info = [], [], []
    low = text.lower()

    inv = sum(1 for ch in text if unicodedata.category(ch) == "Cf" or ch in "  ­")
    if inv:
        fix.append(f"{inv} hidden character(s) (AI watermark or odd spaces). Run with --fix.")
    if CFG["no_long_dashes"] and ("\u2014" in text or "\u2013" in text or re.search(r"\s--\s", text)):
        fix.append("Long dash found (a common AI tell). Use a comma or a period (--fix does it).")
    if EMOJI.search(text):
        (fix if CFG["no_emoji"] else warn).append("Emoji found." + (" Your rule: no emoji." if CFG["no_emoji"] else ""))
    for b in CFG["old_brand"]:
        if b.lower() in low:
            fix.append("Old brand name '" + b + "'. Use your current brand name.")
    hits = sorted({w for w in AI_WORDS if re.search(r"\b" + re.escape(w) + r"\b", low)})
    if hits:
        fix.append("AI-sounding words: " + ", ".join(hits) + ". Say it the way you talk.")
    ph = [p for p in AI_PHRASES if p in low]
    if ph:
        fix.append("AI-sounding phrases: " + "; ".join(ph) + ". Cut them.")
    for rx, why in STRUCTURES:
        if re.search(rx, text, re.I | re.M):
            fix.append(why)
    sp = sorted({w for w in SPELLED if re.search(r"\b" + w + r"\b", low)})
    if sp and CFG["numerals"] and kind not in ("reel",):
        warn.append("Numbers written as words (" + ", ".join(sp) + "). Your rule: numerals (3, not three).")

    # Links and asks
    low_nobio = re.sub(r"(tap|click) the link in (my )?bio", "link in bio", low)
    fl = [p for p in FALSE_LINK if p in low_nobio]
    if fl and not has_link:
        fix.append("Promises a link nobody can tap (" + ", ".join(fl) + "). Schedulers cannot add story links. "
                   "Use 'Link in my bio', or your comment/reply word, or pass --has-link if this post really gets a link.")
    if kind in ("caption", "carousel", "meme") and re.search(r"https?://|www\.|\.com/", low):
        warn.append("A web address in an Instagram caption cannot be tapped. Use the comment word or 'link in my bio'.")
    words = {m.group(2) for m in ASK.finditer(text)}
    if len(words) > 1:
        fix.append("More than 1 comment/reply word (" + ", ".join(sorted(words)) + "). One ask per post.")
    acfg = CFG["accounts"].get(acct, {"sells": True, "words": []})
    known = {w.upper() for w in acfg.get("words", [])}
    if known and words - known:
        warn.append("Automatic DMs on " + acct + " are set up for " + ", ".join(sorted(known)) + ". Other words get no automatic link.")
    if kind == "carousel" and words:
        first_slide = text.split("\n---\n")[0] if "\n---\n" in text else ""
        if first_slide and ASK.search(first_slide):
            warn.append("Comment word on an early slide. Put it on the last slide only.")

    # Account rules
    if not acfg.get("sells", True):
        sw = [w for w in dict.fromkeys(SELL_WORDS + [x.lower() for x in CFG.get("shop_words", [])]) if (w in low if not w.isalpha() else re.search(r"\b" + re.escape(w) + r"\b", low))]
        if sw:
            fix.append("Selling on " + acct + " (" + ", ".join(sw) + "), an account set to never sell. Free sign-ups are fine.")
    for w in CFG.get("avoid_words", []):
        if w.lower() in low:
            warn.append("Mentions '" + w + "', which your settings say to avoid.")

    # Hashtags
    tags = re.findall(r"(?:^|\s)#\w+", text)
    if kind in ("caption", "carousel", "meme"):
        if len(tags) > CFG["max_hashtags"]:
            fix.append(f"{len(tags)} hashtags. Use {CFG['max_hashtags']} at most.")
        if kind == "meme" and CFG.get("meme_hashtags") and len(tags) != CFG["meme_hashtags"]:
            warn.append(f"Meme captions use exactly {CFG['meme_hashtags']} hashtags; this has {len(tags)}.")
    elif tags and kind in ("story", "email", "reply"):
        warn.append("Hashtags in a story, email or reply do nothing. Remove them.")

    # The first line people see
    first = next((l.strip() for l in text.splitlines() if l.strip()), "")
    if kind in ("caption", "carousel", "meme"):
        prev = re.sub(r"\s+", " ", text.strip())[:125]
        info.append('Feed shows before "more": "' + prev + ('..."' if len(text.strip()) > 125 else '"'))
        if len(first) > 125:
            warn.append("First line runs past the 125 characters the feed shows. Put the point first.")
    if GREETING.search(first) and kind in ("caption", "carousel", "reel", "story"):
        warn.append("Opens with a greeting. Start with the point; the first 2 seconds decide.")
    if kind in ("reel", "story") and first:
        s = secs(first)
        if s > 3:
            fix.append(f"Hook takes {s:.1f}s to say (over 3s). Cut it to about 8 words.")

    # Reel timing
    if kind == "reel":
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        total = sum(secs(l) for l in lines)
        info.append(f"Reel length: {total:.1f}s across {len(lines)} beats at {WPM} wpm.")
        long_ = [i + 1 for i, l in enumerate(lines) if secs(l) > 4]
        if long_:
            warn.append("Beat(s) " + ", ".join(map(str, long_)) + " run past 4s. Split them or change the picture inside.")
        if target and total > target + 3:
            warn.append(f"{total - target:.0f}s over the {target}s target. Cut about {int((total - target) * WPM / 60)} words.")
        if len(lines) > 2:
            hw = set(re.findall(r"[a-z]{4,}", lines[0].lower()))
            if not hw & set(re.findall(r"[a-z]{4,}", lines[-1].lower())):
                warn.append("Last line does not echo a word from the hook. An echo makes the replay loop.")
    if kind == "reply":
        if len(text) > 300:
            warn.append("Reply is long. Comment replies read best under 2 sentences.")
    return fix, warn, info


def main():
    ap = argparse.ArgumentParser(description="Check a post against your own rules before it goes out.")
    ap.add_argument("input", help="text file, or - for stdin")
    ap.add_argument("--kind", default="caption", choices=["caption", "story", "carousel", "email", "reel", "reply", "meme"])
    ap.add_argument("--acct", default=None, help="account key from your settings file")
    ap.add_argument("--settings", default=os.path.expanduser("~/.claude/motherboard/check.json"))
    ap.add_argument("--has-link", action="store_true", help="this post really gets a tappable link")
    ap.add_argument("--target", type=float, default=30, help="reel target length in seconds")
    ap.add_argument("--fix", metavar="OUT", help="write a cleaned copy (hidden characters, dashes, quotes)")
    a = ap.parse_args()
    if os.path.exists(a.settings):
        CFG.update(json.load(open(a.settings, encoding="utf-8")))
    if not a.acct:
        a.acct = next(iter(CFG["accounts"]))
    raw = sys.stdin.read() if a.input == "-" else open(a.input, encoding="utf-8").read()
    fix, warn, info = check(raw, a.kind, a.acct, a.has_link, a.target)
    if a.fix:
        open(a.fix, "w", encoding="utf-8").write(clean(raw))
        info.append("Cleaned copy written to " + a.fix + " (re-check it).")
    print(f"POST CHECK  {a.acct} {a.kind}")
    print("=" * 60)
    for x in info:
        print("  i  " + x)
    for x in fix:
        print("  FIX  " + x)
    for x in warn:
        print("  look " + x)
    print("-" * 60)
    print("  RESULT: " + ("PASS" if not fix else f"FIX {len(fix)} thing(s) before it goes out"))
    sys.exit(0 if not fix else 1)


if __name__ == "__main__":
    main()
