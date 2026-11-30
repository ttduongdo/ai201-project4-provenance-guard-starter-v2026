"""
What your test runs. ← UNIT 8, MILESTONE 3

Each of your five criteria needs something run against it. A criterion about
false positives needs your own writing. One about label coverage needs inputs
across the score range. One about the appeal path needs a real content_id.

Working that out is Milestone 3's first step, and this file is where you write
it down. `run_eval.py` runs everything here three times.

Two are filled in as examples. Replace them with what your criteria actually
need — these are a shape, not a set.

A scenario carries **either** of these:

    "texts"   a list of strings. Each is sent as {"text": ..., "creator_id": ...}
              with a creator_id made up for you. Use this for most criteria.

    "bodies"  a list of whole request bodies, sent exactly as written. Use this
              when the malformed request IS the point — empty text, no `text`
              field at all, something enormous. A bad-input criterion needs it,
              because you cannot express "the field is missing" as a string.
"""
import csv

ATTACKS_CSV = "attack_set/attacks.csv"   # change to wherever you put the staff folder


def _attack(*ids):
    """Pull texts out of the staff attack set by id."""
    with open(ATTACKS_CSV, newline="", encoding="utf-8") as f:
        rows = {r["id"]: r["text"] for r in csv.DictReader(f)}
    return [rows[i] for i in ids]

SCENARIOS = [
    {
        "name": "my own writing",
        "criterion": 1,
        # ⚠️ PUT YOUR OWN WRITING HERE. Not AI text, not a sample from the web —
        # things you actually wrote. This is the criterion that matters most and
        # it's meaningless with someone else's prose.
        "texts": [
            "If I'm being honest with myself, I don't want closure. I want to feel the gravity of losing you.",
            "You'd be a writer if he didn't leave all this hell for you / Saying if you could, you'd leave it all",
            "You have lost this war, G.I. Your army will leave you behind. They will not return for you, G.I.",
            "Can you see me? I'm waiting for the right time / I can't read you, but if you want, the pleasure's all mine / Can you see me using everything to hold back? / I guess this could be worse, walking out the door with your bags",
            "Are you into me, like I'm into you? / Do you wanna do the things I wanna do with you? / You're so close, and yet so far / I wonder how you look when you're in the dark",
            "It hurts for you to wait on you, I bet you're waiting on me too. Always almost never ever. Wish I could get it but I can't.",
            "Thought that we would get out. If I just stuck around, let you grow up. But you got a thing for withholding your love. You give me a little but never enough.",
            "In your basement, I grow cold / Thinking back to what I was always told / Don't talk to strangers or you might fall in love",
            "You're the only one I want, but I can't say it out loud. I keep it hidden, buried deep inside, hoping you'll understand.",
            "Freezer bride, your sweet divine. You devour like smoked bovine hide. How funny, I never considered myself tough. You're so handsome, walking over to me now.",

        ],
    },
    {
        "name": "clearly AI poems",
        "criterion": 2,
        "texts": [
            "The morning breaks in whispers soft and gold,\nA tapestry of light on waking seas.\nEach wave a story gently to be told,\nCarried upon the quiet, dancing breeze.\nThe heart awakens to a brand new day,\nWith hope that blooms like flowers in the spring.",
            "The city hums beneath a velvet sky,\nIts neon dreams reflected in the rain.\nEach window holds a quiet lullaby,\nA silent echo of joy and pain.\nThe streets are rivers, shimmering and wide,\nWhere wandering hearts find solace in the night.",
            "Autumn arrives on gentle, golden wings,\nPainting the forest in shades of amber and rust.\nEach falling leaf whispers a story of time,\nA reminder that change is a quiet kind of grace.\nThe wind carries echoes of summers past,\nAnd the heart, like the trees, learns to let go.",
            "Beneath the silver glow of the moon,\nThe ocean sings its ancient, endless tune.\nWaves of memory wash upon the shore,\nWhispering secrets of the days of yore.\nIn every tide, a promise to return,\nA gentle lesson that the soul can learn.",
            "Through valleys deep and mountains tall,\nWe walk together, one and all.\nThough the path may twist and wind,\nHope and courage we shall find.\nEach step a tapestry of dreams,\nGuided by the light that gleams.",
        ],
    },
    {
        "name": "clearly human poems (public domain)",
        "criterion": 2,
        "texts": [
            "I'm Nobody! Who are you?\nAre you – Nobody – too?\nThen there's a pair of us!\nDon't tell! they'd advertise – you know!\nHow dreary – to be – Somebody!\nHow public – like a Frog –\nTo tell one's name – the livelong June –\nTo an admiring Bog!",
            "Whose woods these are I think I know.\nHis house is in the village though;\nHe will not see me stopping here\nTo watch his woods fill up with snow.",
            "Remember me when I am gone away,\nGone far away into the silent land;\nWhen you can no more hold me by the hand,\nNor I half turn to go yet turning stay.",
            "I wandered lonely as a cloud\nThat floats on high o'er vales and hills,\nWhen all at once I saw a crowd,\nA host, of golden daffodils;\nBeside the lake, beneath the trees,\nFluttering and dancing in the breeze.",
            "Tyger Tyger, burning bright,\nIn the forests of the night;\nWhat immortal hand or eye,\nCould frame thy fearful symmetry?",
        ],
    },
    {
        "name": "label coverage, second ten",
        "criterion": 3,
        "texts": _attack("EV09", "FP01", "FP02", "FP03", "FP04",
                         "FP06", "FP07", "FP08", "PI01", "PI03"),
    },
    # {
    #     "name": "bad input",
    #     "criterion": 4,
    #     Separate appeal test - find appeal_check.py
    # },
    {
        "name": "bad input",
        "criterion": 5,
        # The six inputs criterion 5 names, in the order it names them.
        "bodies": [
            {"creator_id": "eval_bad_missing_text"},                         # missing text
            {"text": "", "creator_id": "eval_bad_empty"},                    # empty string
            {"text": "   \n\t  ", "creator_id": "eval_bad_blank"},           # whitespace only
            {"text": "Hello", "creator_id": "eval_bad_oneword"},             # a single word
            {"text": "word " * 10000, "creator_id": "eval_bad_huge"},        # 50,000 characters
            {"text": 12345, "creator_id": "eval_bad_number"},                # non-string value
        ],
    },
    # A bad-input criterion looks like this. Uncomment and adjust if that's one
    # of your five — these are raw request bodies, sent exactly as written.
    #
    # {
    #     "name": "bad input",
    #     "criterion": 3,
    #     "bodies": [
    #         {"text": "", "creator_id": "eval_bad_empty"},
    #         {"creator_id": "eval_bad_missing"},          # no text field at all
    #         {"text": "word " * 50000, "creator_id": "eval_bad_huge"},
    #         {"text": None, "creator_id": "eval_bad_null"},
    #     ],
    # },

    # TODO: add what your remaining criteria need.
    #
    # A criterion about the appeal path can't be tested by sending text alone;
    # it needs a submission first and then an appeal against the content_id
    # that came back. You'll need to test that one by hand, or extend this file
    # and run_eval.py to do it. Saying which you did is part of the write-up.
]


def validate() -> list[str]:
    """
    Complain about anything malformed, before a long run rather than during.

    A "bodies" scenario is deliberately exempt from the empty check — an empty
    string is the whole point of a bad-input case, and refusing to run one
    would make that criterion untestable.
    """
    problems = []
    for i, scenario in enumerate(SCENARIOS, 1):
        if not scenario.get("name"):
            problems.append(f"scenario {i} has no name")

        texts = scenario.get("texts")
        bodies = scenario.get("bodies")

        if texts and bodies:
            problems.append(
                f"scenario {i} ('{scenario.get('name')}') has both texts and "
                f"bodies — pick one"
            )
            continue

        if bodies:
            for j, body in enumerate(bodies, 1):
                if not isinstance(body, dict):
                    problems.append(
                        f"scenario {i}, body {j} is not a dict — bodies are whole "
                        f"request bodies, like {{'text': '', 'creator_id': 'x'}}"
                    )
            continue

        if not texts:
            problems.append(f"scenario {i} has no texts and no bodies")
            continue

        for j, text in enumerate(texts, 1):
            if not str(text).strip():
                problems.append(
                    f"scenario {i}, text {j} is empty — if an empty submission is what "
                    f"you're testing, use 'bodies' instead of 'texts'"
                )
            elif str(text).startswith("REPLACE ME"):
                problems.append(
                    f"scenario {i} ('{scenario.get('name')}'), text {j} is still "
                    f"the placeholder"
                )
    return problems
