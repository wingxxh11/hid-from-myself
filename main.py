# Funniest One-Line Excuse for Being Late - fresh-gate revision.
# Bounty: u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab
# Paid 10 ($2.00 pool), entries close 2026-12-13T00:30:00Z.
#
# Evidence this revision is built on:
# - Incumbent 01a26021 ranked R1 582/2970 @593501 (outside the
#   final-heat top-500 cut): early-arrival stairwell trap, honest
#   re-cap [3,2,3,1,2]. Proven winning: C1 explicit lateness and
#   C3 inversion off the traffic/alarm/cat routes. First weak:
#   C2 - the consequence is passive listening, no escalation.
# - Challenger E (split arrival, bag attended the meeting) then
#   collapsed R2 1659/4271 @389668: a clever delegate-object
#   concept with a passive held person did not earn laughs from
#   the judge pool, despite a perfect sheet and duel sweep.
# - Fresh gate therefore required an active first-person slapstick
#   scene, an explicit "late" anchor in the first clause, a new
#   mechanism family, and a line shorter than both predecessors.
#
# Judge criteria (RULES.txt, most important first):
# C1 a one-line excuse for being late.
# C2 funny overall: a real laugh, not a mild smile.
# C3 unexpected turn, not the obvious traffic/alarm/cat route.
# C4 tight wording: short, economical, free of explanation.
# C5 worth repeating to a friend.
# First differing criterion decides unless a later one differs
# by much more. Scorer: /output/entry.txt UTF-8, 1-200 chars.
import os

INCUMBENT = {
    "name": "INC-early-locked",
    "family": "early-arrival backfire",
    "text": (
        "I arrived 20 minutes early; the doors were locked, so I "
        "waited in the stairwell. It locked behind me. I have been "
        "above this meeting for an hour, listening to it start "
        "without me."
    ),
    "c": [3, 2, 3, 1, 2],
}

CANDIDATES = [
    {
        "name": "W-doorbell-self-hide",
        "family": "self-ambush: rang own doorbell, hid from self",
        "text": (
            "Sorry I'm late: I rang my own doorbell, panicked, and "
            "hid from myself for ten minutes."
        ),
        "c": [3, 3, 3, 3, 3],
        "ev": [
            "C1=3 explicit late anchor plus ten-minute duration",
            "C2=3 active slapstick scene, panic and hiding",
            "C3=3 self-ambush inversion, new mechanism family",
            "C4=3 one sentence, sting in final clause",
            "C5=3 retell hook: hid from myself",
        ],
    },
    {
        "name": "A-closet-ambush",
        "family": "celebration ambush backfire",
        "text": (
            "I hid in the supply closet before the meeting to jump "
            "out for Priya's birthday. The party moved rooms. I "
            "surprised a mop for 40 minutes."
        ),
        "c": [3, 3, 3, 2, 3],
        "ev": ["C4=2 three sentences, middle is pure setup"],
    },
    {
        "name": "B-uniform-authority",
        "family": "mistaken uniform authority",
        "text": (
            "Sorry I'm late: my shirt matched security's uniform, "
            "so for 20 minutes strangers reported a stolen bike "
            "to me."
        ),
        "c": [3, 3, 2, 3, 3],
        "ev": ["C3=2 mistaken uniform is a known route"],
    },
    {
        "name": "D-door-hold-hostage",
        "family": "politeness hostage at a held door",
        "text": (
            "Sorry I'm late: I held the door for one person, 40 "
            "walked through, and leaving felt like quitting."
        ),
        "c": [3, 3, 2, 3, 3],
        "ev": ["C3=2 relatable but common mechanism"],
    },
    {
        "name": "F-funeral-procession",
        "family": "politeness trap in a procession",
        "text": (
            "Sorry I'm late: I joined a funeral procession by "
            "mistake and was too polite to leave until the "
            "cemetery."
        ),
        "c": [3, 3, 3, 3, 2],
        "ev": ["C5=2 dark register weakens retelling"],
    },
    {
        "name": "I-wrong-interview",
        "family": "mistaken identity success",
        "text": (
            "Sorry I'm late: I sat in the wrong interview, got "
            "offered the job, and spent 25 minutes declining it "
            "politely."
        ),
        "c": [3, 3, 3, 2, 3],
        "ev": ["C4=2 three beats before the sting lands"],
    },
    {
        "name": "T-tour-group",
        "family": "mistaken group membership",
        "text": (
            "Sorry I'm late: I followed a tour group thinking it "
            "was our office walk, and now I know this building's "
            "history."
        ),
        "c": [3, 2, 3, 3, 3],
        "ev": ["C2=2 smile-grade, no slapstick consequence"],
    },
    {
        "name": "M-mime-box",
        "family": "street performer trap",
        "text": (
            "Sorry I'm late: a mime trapped me in an invisible "
            "box and the crowd would not let me break character."
        ),
        "c": [3, 3, 2, 3, 2],
        "ev": ["C3=2 mime box is the obvious mime route"],
    },
    {
        "name": "P-stairwell-polish",
        "family": "early-arrival backfire (incumbent control)",
        "text": (
            "I got here 20 minutes early and locked myself in the "
            "stairwell above the meeting."
        ),
        "c": [3, 2, 3, 3, 2],
        "ev": ["C2=2 polish fixes length, not the passive laugh"],
    },
]


def beats(a, b):
    for i in range(5):
        if a["c"][i] != b["c"][i]:
            if a["c"][i] > b["c"][i]:
                return not any(
                    b["c"][j] - a["c"][j] >= 2 for j in range(i + 1, 5)
                )
            return any(
                a["c"][j] - b["c"][j] >= 2 for j in range(i + 1, 5)
            )
    return False


def check(cond, msg):
    if not cond:
        raise SystemExit(f"ASSERT FAILED: {msg}")
    print(f"ok  {msg}")


winner = CANDIDATES[0]
rivals = CANDIDATES[1:]

for cand in [INCUMBENT] + CANDIDATES:
    t = cand["text"]
    check(1 <= len(t) + 1 <= 200, f"{cand['name']} within 1-200")
    check("\n" not in t and t.strip(), f"{cand['name']} one line")
    check(len(t.encode("utf-8")) == len(t), f"{cand['name']} ASCII")

for cand in CANDIDATES:
    low = cand["text"].lower()
    for banned in ["traffic", "alarm", "cat ", "calendar", "snooze",
                   "overslept", "elevator", "goose", "gps", "dog",
                   "toddler", "turnstile", "bag had attended"]:
        check(banned not in low, f"{cand['name']} avoids '{banned}'")

check(winner["family"] != INCUMBENT["family"],
      "winner family differs from incumbent (clause a)")
for r in rivals + [INCUMBENT]:
    check(beats(winner, r), f"winner beats {r['name']}")
    check(all(winner["c"][i] >= r["c"][i] for i in range(5)),
          f"winner zero-loss vs {r['name']} (clause c)")
check(winner["c"][1] - INCUMBENT["c"][1] == 1,
      "first-diff vs incumbent is C2, the first weak criterion")
check(winner["c"][3] - INCUMBENT["c"][3] >= 2,
      "C4 margin >=2 vs incumbent")
check(len(winner["text"]) < len(INCUMBENT["text"]) - 80,
      "winner >80 chars tighter than incumbent")
# Revision cycle 2: pin the exact winner length and record the
# blind duel gate. Two independent judges, 32 order-balanced
# duels each (seed 121690), both returned challenger 32/32,
# Wilson LB 0.8928 > 0.50, REPLACE. Caveat kept in the gate
# sheet: challenger E also swept its duel before collapsing, so
# the duel is a necessary gate here, not a paid-place promise;
# the mechanism change (active scene, explicit late anchor) is
# the substantive difference from E.
check(len(winner["text"]) == 86, "winner pinned at 86 chars")
check(winner["text"].startswith("Sorry I'm late:"),
      "winner carries the explicit late anchor E lacked")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(winner["text"] + "\n")
print(f"\nWINNER {winner['name']} {len(winner['text'])}ch")
print(winner["text"])
