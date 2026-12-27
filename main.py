"""Entry for the make.fun Mini "My Houseplant Died, One Sentence: Its
Funniest Excuse".

Gate (from the kit's competition.yaml): main.py writes one UTF-8 text
of 1 to 200 characters to /output/entry.txt. Judge brief, in order:
(1) it must be the excuse a houseplant gives its owner for dying while
the owner was on holiday; (2) it should make a reader laugh out loud
via a sharp surprise or perfect turn of phrase; (3) it speaks in the
plant's own wry, petty or wounded voice about water, sunlight, root
rot or neglect while the owner was away; (4) one clean sentence that
lands fast; (5) fresh, specific wording, no stock plant puns.

Candidates considered:

1. "You left me with a neighbour who waters like she's apologising,
   so I died politely, the way I was raised."
   Warm and visual, but the sitter is a stock setup and the plant's
   grievance is with the neighbour, not the holidaying owner.

2. "I didn't die of thirst; I died of being called low-maintenance
   one too many times by someone holding a plane ticket."
   Good petty voice, but "low-maintenance" is the most recycled
   houseplant joke in the field and will read as a stock excuse.

3. "I died on day three but stayed upright in the window so the
   first photo you took back home would have me in it, judging."
   Strong guilt-trip image, slightly slower to land and the holiday
   itself is only implied.

4. "You came back tanned, relaxed and engaged; I came back as
   compost, so forgive me for not clapping with my remaining leaf."
   The remaining leaf is a nice picture, but it stacks two jokes
   (engagement, clapping) and the brief warns extra jokes after the
   laugh gain little.

5. "You went to find yourself on that beach; I stayed home and
   found the exact day the soil gave up."
   Clean parallel structure, but it is a polite smile, not a laugh,
   and the plant sounds like a greeting card.

6. "You left a sticky note saying 'water me' on my pot, and being
   managed by stationery was the last straw."
   Specific and petty, yet the owner being on holiday never quite
   appears, which risks criterion 1 against any on-subject rival.

Chosen line:

"You refreshed your beach photos every hour for nine days and me
not once, so I wilted in protest and called it a boundary."

Why it wins under the brief: the holiday is unmistakable (beach
photos, nine days) and so is the neglect (never watered), satisfying
criterion 1 in the first clause. The laugh is one turn, not a pile:
"refreshed" does double duty for a feed and for a thirsty plant, and
the final word reframes dying as a petty act of self-care, which is
exactly the wounded, dignified plant voice criterion 3 asks for. It
is a single sentence that lands fast (criterion 4), and the wording
is specific to this owner and this holiday rather than a stock pun
on roots, leaves or dying (criterion 5). Length: 122 characters,
inside the 1-200 gate, with no links, names or personal details.

Pre-submit recheck: read aloud once more, the line still lands in
one breath and the last word carries the turn, so the sentence
stays exactly as chosen; only this note is new.
"""

import os

ENTRY = (
    "You refreshed your beach photos every hour for nine days and me "
    "not once, so I wilted in protest and called it a boundary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
