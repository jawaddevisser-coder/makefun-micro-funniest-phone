# Strategy — The Funniest Thing Your Phone Would Say

## The entry

> I have 4,000 photos of your dog and not one of me. I am the camera, not the family.

76 characters, one line, in the phone's own voice.

## Why this line

The judge weighs, in order: laugh-out-loud funniness, one clear idea,
a voice that belongs to a phone, an earned surprise, and repeatability.
This line is built to hit all five:

1. **One clear idea.** The phone is the family's unpaid photographer:
   it holds thousands of photos of the dog and none of itself. The whole
   joke can be summarised in one sentence, which is exactly what the
   judge's second criterion asks for.
2. **Phone voice.** It notices what a phone actually notices — its
   camera roll, its storage, its owner's habits — and it has feelings
   about them. No generic "I am a robot" voice; it is a device that
   watches its owner live a life it is never part of.
3. **Earned surprise.** The first sentence sets up a counting complaint
   (4,000 photos, zero of me). The second sentence breaks it with a
   status reversal: "I am the camera, not the family." The punchline
   reframes the phone from tool to neglected family member in six words.
4. **Repeatable.** Short enough to remember after one read, sharp enough
   to repeat to a friend the same day. The "camera, not the family"
   contrast is the part people quote.
5. **Not a cliché.** It avoids the tired phone jokes — 1% battery,
   cracked screens, "have you tried turning it off and on again" —
   which every other entry in the field is likely to reach for. A judge
   comparing two battery jokes picks the fresher one; a dog-photo joke
   stands apart from the whole battery pile.

## What was rejected

- Battery jokes ("I'm at 1% and you're still scrolling") — the most
  obvious idea in the field, so the least surprising.
- "You dropped me and apologised to the floor" — funny, but the turn
  is a single sight gag with no second beat.
- "I've seen you type 'I love you' to three people this week" — strong
  jealousy angle, but longer, and the punchline needs the whole setup
  to land; the dog line lands its punch in the last six words.

## Program

`main.py` (stdlib only) writes the line, byte for byte, to
`/output/entry.txt` — trying `$MAKEFUN_OUTPUT_DIR` first, then
`/output/entry.txt`, then the script's own folder. It checks the line
is 1–200 non-blank characters before writing, writes with explicit
UTF-8 and no newline translation, and never touches `/output` itself
(no delete, rename, or chmod). Deterministic: the same bytes every run.
