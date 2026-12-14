#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — make.fun bounty entry.

Candidates considered (avoiding stock alarm/traffic/dog/GPS/elevator/
cat/snooze/time-zone angles; judged on freshness, tightness, a visual
image, and sounding like something a person would actually say):

 1. Sorry I'm late, my grandma video-called just to show me her ceiling
    and I couldn't find a polite way to hang up on a ceiling.
 2. I held the door for one person and an entire wedding party filed
    through, including a man who was carrying a harp.
 3. Sorry, I waved back at a stranger who wasn't waving at me, so I had
    to wait in my car until he'd left the entire street.
 4. I left early, then spent twenty minutes in my driveway waiting for
    a song to finish because stopping it mid-chorus felt illegal.
 5. Sorry I'm late, I tried to leave quietly and every floorboard in my
    house reported me to the baby.
 6. My toddler hid my keys in her toy oven and charged me three
    imaginary cookies for their release.
 7. I followed a shortcut my dad has sworn by since 1987, and it now
    ends at a lake.
 8. Sorry, I got stuck behind a man parallel parking like he was
    defusing a bomb in front of witnesses.
 9. I turned back for my keys, then my phone, then stood in my kitchen
    holding both and wondering why I was there.
10. A family of geese held a full crossing ceremony in front of my car
    and I wasn't about to be the villain in their story.
11. I got ready so fast I assumed I'd forgotten my pants and had to
    check eleven times.
12. Sorry I'm late, I helped one neighbour carry a sofa upstairs and
    somehow became part of the moving crew.

Winner: #2. It is the most instantly visual — one polite gesture
escalates into a whole procession — and the joke lands on the very
last word, "harp": specific, unexpected, good-natured, and exactly
the kind of thing someone would say walking in the door.
"""

import os

LINE = (
    "Sorry I'm late — I held the door for one person and a whole "
    "wedding party filed through, including a man carrying a harp."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
