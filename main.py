#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

The tip:

    Tip: If the smoke alarm chirps at 3 a.m., it's never the one
    you can reach without a chair.

Craft notes, beat by beat:

- "Tip:" opens in pure loading-screen voice. Games prefix their
  between-level advice exactly like this, so the reader instantly
  hears the cheerful, slightly patronising tutorial narrator —
  the joke is framed before it even starts, and the fake
  helpfulness is the whole point: this "advice" helps no one.
- "If the smoke alarm chirps at 3 a.m." is a specific, lived
  scene rather than a generic complaint about adulting. Almost
  everyone has been woken by that single, spaced-out *chirp*,
  lain in the dark counting the silence until the next one, and
  started the miserable process of elimination. The conditional
  "If" mimics real loading tips ("If you fall, press jump to
  recover"), and "3 a.m." does heavy lifting in two characters:
  it is always 3 a.m., never a convenient Saturday afternoon.
- "it's never the one you can reach" is the turn. The tip
  promises a strategy and instead delivers a law of the
  universe, stated with tutorial confidence. The dying alarm is
  always the hallway one, the ceiling one, the one above the
  stairs — never the one at arm's height. "Never" is the funny
  word: one bad night, promoted to physics.
- "without a chair" closes on a small physical image: you, half
  asleep in your underwear, dragging a dining chair down the
  hall and climbing onto it while it wobbles. It is the
  fake-helpful punchline — the practical takeaway is really
  just a warning that furniture will be involved.

Alternatives considered and cut: laundry that never ends and an
inbox that refills overnight (too close to the examples, and
complaints rather than scenes), rent day arriving early (true
but not visual), and a back that sends patch notes every
morning (good game voice, but the smoke alarm is the more
universal 3 a.m. memory and the cleaner single turn).

The whole thing is one sentence, second person, 19 words —
well under the 25-word limit — so it reads at loading-screen
speed: setup, law of the universe, chair.
"""

import os

LINE = (
    "Tip: If the smoke alarm chirps at 3 a.m., "
    "it's never the one you can reach without a chair."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
