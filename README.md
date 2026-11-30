# Provenance Guard

> ### 👋 Start here
>
> **New to this repo? Read [RUNNING.md](RUNNING.md) first.**
>
> Once `python test.py` passes, in one terminal:
>
> ```bash
> python app.py
> ```
>
> and in another:
>
> ```bash
> curl -X POST http://127.0.0.1:5000/ping \
>   -H "Content-Type: application/json" \
>   -d '{"message": "hello"}'
> ```
>
> That's a web service. Something sent it text and it sent something back.
> Everything this unit is filling in the middle.
>
> **The rest of this file is your submission.** Fill it in as you go.

---

<!-- ─────────────────────────────────────────────────────────────────────────
     Unit 7 asks for the first five sections. Unit 8 adds the five below.

     Everything is pasted as TEXT. A pasted curl response gets full credit;
     a picture of your terminal gets none.
     ───────────────────────────────────────────────────────────────────────── -->

<!-- ═══════════════════════ UNIT 7 — THE BUILD ═══════════════════════ -->

## What This Does

<!-- The path a submission takes, from arriving to the label a reader sees.
     Six or seven steps — this is the trace you wrote in Milestone 1. -->

1. **Arrives at `POST /submit`:** Assigns the text a `content_id` and a timestamp.
2. **Validation:** Rejects empty/too short submission and missing `creator_id`, no score produced (status 400).
3. **`detector.py`:** A local model measures how predictable the text is and produces an AI-likeness score.
4. **`stylometry.py`:** Measures the shape of the text (line or sentence length spread, vocabulary variety, punctuation variety) and adds a second score.
5. **Combining, `scoring.py`:** Merges the 2 scores into one 0–1 score using the weights in `config.py`; when the signals disagree and the score leans AI, it is pulled back toward 0.5.
6. **Label, `scoring.py`:** Compares the score to the human and AI thresholds in `config.py` and returns a guess ("human", "unsure" or "ai") + the plain-English sentence the reader sees.
7. **Log and respond:** Saves both signals + combined score + confidence + guess + label under the `content_id`, and returns them in the `/submit` response.

**`POST /appeal`:** If a writer disagrees with the result, they send a POST request with the `content_id` and their reasoning. The service finds the saved record, marks it as `under_review`, and returns its status. 

**`GET /content/<id>`:** At any point, `GET /content/<id>` returns the current status of one item.

### Endpoints

**POST /submit**
- In: `text` (string, required), `creator_id` (string, required)
- Out: `content_id`, `guess` ("human" | "unsure" | "ai"), `confidence` (0–1), `label` (the sentence a reader sees), `model_score`, `style_score`, `combined_score`
- Errors: 400 if `text` is empty/too short or `creator_id` is missing; 503 if the detector can't load

**POST /appeal**
- In: `content_id`, `reasoning`
- Out: `content_id`, `status` ("under_review")
- Errors: 404 if `content_id` doesn't exist

**GET /content/<id>** (stretch)
- Out: `content_id`, `status` ("decided" or "under_review"), `guess`, `label`
- Errors: 404 if `content_id` doesn't exist or no logged decision

**GET /log?limit=N**
- Out: the last N saved entries

### Stretch Features

1. **Third signal: stock-word rate** Counts how often words from a list of stock poetic imagery ("whispers", "tapestry", "echoes", etc.) appear per 100 words. (add to combining rule and decide how to weigh 3 signals)
2. **`GET /content/<id>`.** Returns the current status of one submission (scored or appealed), along with its guess and label.


---

## Signals and Scoring

<!-- For each signal: what property it measures, why that might differ between
     human and AI writing, and WHAT IT CAN'T SEE.

     The blind spot is not optional. If you can't name it you don't understand
     the signal yet — and unit 8's attack set is built out of blind spots. -->

### Signal one — the model signal

**What it measures:** How predictable the text is to a local language model (0-1 score)

**Why that might differ between human and AI writing:** A language model writes by picking likely next words, so its own output can be easy for another model to predict. Human writing wanders more with odd word choices and specific details a model doesn't expect.

**What it can't see:** Plainly written human work (a second-language writer, a younger writer, someone writing simply on purpose) may score as AI-like, while ornate AI text full of rare words can score as human.

### Signal two — the style signal

**What it measures:** The shape of the text using 3 measures weighted equally:
- spread of line or sentence length (standard deviation divided by mean; poems are measured by line, and a `/` beside a space counts as a line break)
- vocabulary variety (the share of unique words, averaged over 25-word windows so length doesn't dominate)
- punctuation variety (how many of 10 kinds of punctuation appear, capped at 6)

**Why that might differ between human and AI writing:** Generated text tends toward even, mid-length lines and a narrower, safer vocabulary with flat punctuation, while human writing is lumpier: a three-word line next to a long one, and more varied marks.

**What it can't see:** Meaning, because it only measures shape. It also flags real writers whose style is regular on purpose, such as formal verse and plain minimalist poems.

### The combining rule

<!-- Write the rule in words, then give the numbers. What happens when the two
     signals disagree? -->

**The rule:** An equally weighted average of the two scores. If 2 signals disagree and the average is above 0.5 (more likely AI), the average is pulled back toward 0.5 by the score difference. A human-leaning average is preserved. Confidence is how far the final score is from 0.5.

**The numbers:** Weights 0.5 (model) and 0.5 (style), set in `config.py`. When the average is above 0.5: Score = 0.5 + (average − 0.5) × (1 − |model − style|);Confidence = |score − 0.5| × 2

**Where it lives:** `scoring.py::combine_signals`

<!-- ⚠️ The grader checks your code against that line. If your rule lives
     somewhere else, say where. -->

**A case where my two signals split, and what my rule does with it:** For a short human poem ("The bottom of my shoes / are clean / From walking in the rain"), the model signal scored 0.039 (very human) while the style signal scored 0.458 (near the middle, since three even short lines look regular). The two disagree by 0.42. The average is 0.248, below 0.5, so my rule leaves it alone and the combined score stays human-leaning at about 0.25. Had it gone the other way, with the model signal high and the style signal low, the rule would have pulled the score back toward 0.5 instead of accusing.


---

## Label Variants

<!-- The exact text of all three labels, as a reader would see them, and the
     score range each covers.

     Write them for someone who has never heard the word "threshold". -->

| Label | Score range | The exact text a reader sees |
|---|---|---|
| high-confidence human | 0.00 – 0.35 | We think this was probably written by a person. |
| unsure | 0.35 – 0.60 | We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review. |
| high-confidence AI | 0.60 – 1.00 | This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it. |

**Why I worded the "unsure" one this way:** The person reading it may have written every word themselves, so it says plainly that we don't know, says outright that it isn't a judgment about them, and gives them a next step instead of leaving them stuck. It never uses the words "AI-generated" or "fake".
<!-- It's the hardest of the three. It has to admit uncertainty without
     sounding like an accusation, because the person reading it may well have
     written every word themselves. -->



---

## Sample Run

<!-- One submission and one appeal, pasted as text: the request, the response,
     and the log entries. -->
### Milestone 3 run
**A submission**

<!-- The response needs content_id, guess, confidence, label, AND both
     signal scores - model_score and style_score. Unit 8's tools read those
     two off the response, so leaving them out costs you next unit's
     diagnostics. -->

```bash
$ curl -X POST http://127.0.0.1:5000/submit \
-H "Content-Type: application/json" \
-d '{"text": "The bottom of my shoes/ are clean/ From walking in the rain", "creator_id": "Jack Kerouac"}'
```

```json
{
  "confidence": 0.5,
  "content_id": "c34e2388-996d-4c5b-a327-faf0b4d84ee7",
  "guess": "unsure",
  "label": "placeholder",
  "model_score": 0.039,
  "style_score": 0.0
}
```

**What the log shows afterwards**

```bash
$ curl "http://127.0.0.1:5000/log?limit=3"
```

```json
{
  "count": 3,
  "entries": [
    {
      "creator_id": "robbie",
      "event": "rejected",
      "reason": "missing_or_empty_text",
      "status": "rejected",
      "timestamp": "2026-11-14T07:45:05+00:00"
    },
    {
      "creator_id": "robbie",
      "event": "rejected",
      "reason": "missing_or_empty_text",
      "status": "rejected",
      "timestamp": "2026-11-14T07:45:15+00:00"
    },
    {
      "creator_id": "robbie",
      "event": "rejected",
      "reason": "text_too_short",
      "status": "rejected",
      "timestamp": "2026-11-14T07:45:26+00:00"
    }
  ]
}
```

### Milestone 5 run
**A submission**

<!-- The response needs content_id, guess, confidence, label, AND both
     signal scores - model_score and style_score. Unit 8's tools read those
     two off the response, so leaving them out costs you next unit's
     diagnostics. -->

```bash
$ curl -X POST http://127.0.0.1:5000/submit \
-H "Content-Type: application/json" \ 
-d '{"text": "The morning light spills golden on the sea,\nIts whispers dance across the shimmering tide.\nEach wave a tender echo, soft and free,\nA tapestry of dreams that will not hide.\nThe gentle breeze carries memories home,\nThrough fields where silent hopes begin to bloom.\nThough shadows fall, we never walk alone,\nFor love will light the way through every gloom.\nAnd so we rise, as dawn begins anew,\nWith hearts as vast as skies of endless blue.", "creator_id": "clean_ai"}'
```

```json
{
  "combined_score": 0.4642,
  "confidence": 0.07,
  "content_id": "34db8773-3ea5-4d26-b52c-47c06c28f325",
  "guess": "unsure",
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "model_score": 0.3828,
  "style_score": 0.5457
}
```

**An appeal**

```bash
$ curl -X POST http://127.0.0.1:5000/appeal \
-H "Content-Type: application/json" \ 
-d '{"content_id": "34db8773-3ea5-4d26-b52c-47c06c28f325", "reasoning": "I wrote this myself."}'
```

```json
{
  "content_id": "34db8773-3ea5-4d26-b52c-47c06c28f325",
  "message": "Thanks. Your appeal has been recorded and a person will review it.",
  "status": "under_review"
}
```

**What the log shows afterwards**

```bash
$ curl "http://127.0.0.1:5000/log?limit=4"
```

```json
{
  "count": 4,
  "entries": [
    {
      "combined_score": 0.1991,
      "confidence": 0.6,
      "content_id": "84aa9c86-a287-4a3c-92a6-cd4c9abf2f9a",
      "creator_id": "shakespeare",
      "guess": "human",
      "label": "We think this was probably written by a person.",
      "model_score": 0.1493,
      "status": "decided",
      "style_score": 0.2489,
      "timestamp": "2026-11-16T00:06:52+00:00"
    },
    {
      "combined_score": 0.4642,
      "confidence": 0.07,
      "content_id": "34db8773-3ea5-4d26-b52c-47c06c28f325",
      "creator_id": "clean_ai",
      "guess": "unsure",
      "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
      "model_score": 0.3828,
      "status": "decided",
      "style_score": 0.5457,
      "timestamp": "2026-11-16T00:07:00+00:00"
    },
    {
      "combined_score": 0.2542,
      "confidence": 0.49,
      "content_id": "5cc70343-77c7-4e18-972c-d4bd09f57df7",
      "creator_id": "edited_ai",
      "guess": "human",
      "label": "We think this was probably written by a person.",
      "model_score": 0.1727,
      "status": "decided",
      "style_score": 0.3358,
      "timestamp": "2026-11-16T00:07:20+00:00"
    },
    {
      "content_id": "34db8773-3ea5-4d26-b52c-47c06c28f325",
      "creator_id": "clean_ai",
      "event": "appeal",
      "reasoning": "Test appeal: check if status changes to under_review and the log records it.",
      "status": "under_review",
      "timestamp": "2026-11-16T00:17:18+00:00"
    }
  ]
}
```

**GET /content/<id>**
```bash
$ curl -s http://127.0.0.1:5000/content/34db8773-3ea5-4d26-b52c-47c06c28f325
```
```json
{
  "content_id": "34db8773-3ea5-4d26-b52c-47c06c28f325",
  "guess": "unsure",
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "status": "under_review"
}
```

```bash
$ curl -s http://127.0.0.1:5000/content/34db8773-3ea5-4d26-b52c
```
```json
{
  "error": "not_found",
  "message": "No submission with that id 34db8773-3ea5-4d26-b52c."
}
```
---

## How I Used AI

**Moment 1: sentence_length_spread helper function `units()`**

- *What I asked for:* Since poem lines don't normally end with a punctuation I needed a way to break both poems and proses into units that makes sense (on top of default `sentences()`).
- *What came back:* A `units` function that splits on line breaks `\n` when the text has 3 or more lines, and on sentences otherwise.
- *What I changed:* Added `/ ` to the line breaks regex and tested it in the terminal on four poems (Kerouac, Shakespeare, and two AI-style poems) and on plain prose.

**Moment 2: sample AI-written poems for testing**

- *What I asked for:* An AI-written poem written so I'd have a known-AI input to test `/submit` against, along with human poems (Kerouac and a Shakespeare song) as the known-human side.
- *What came back:* A clean AI poem ("The morning light spills golden on the sea...") and a lightly edited version of it. The clean one scored 0.464 ("unsure") and the edited one scored 0.254 ("human"), so it slipped past the detector.
- *What I changed:* None. Both never reached the AI label and the edited version evaded it, so I listed both in the README as known weak spots.

<!-- ═══════════════════════ UNIT 8 — THE TEST ═══════════════════════ -->

---

## Rate Limiting

**My limits:** 10 per minute, 200 per day

**Why those numbers and not others:**
<!-- Think about two people: a real writer submitting their own work a few
     times an hour, and a script sending a thousand variations to map your
     thresholds. Your numbers have to be liveable for the first and hostile to
     the second. -->

**What a caller counts as:** <!-- per address, or per creator_id? They fail
differently — one script can look like a thousand callers, and one household
can look like one. -->

**The run of status codes when I pushed past it:**

<!-- python run_attacks.py --flood 15 -->

```
15 submissions as 'flood_tester' against http://127.0.0.1:5000
The first one is slow while the model loads.

  [ 1/15] 200
  [ 2/15] 200
  [ 3/15] 200
  [ 4/15] 200
  [ 5/15] 200
  [ 6/15] 200
  [ 7/15] 200
  [ 8/15] 200
  [ 9/15] 200
  [10/15] 200
  [11/15] 429
  [12/15] 429
  [13/15] 429
  [14/15] 429
  [15/15] 429

============================================================
200 200 200 200 200 200 200 200 200 200 429 429 429 429 429
============================================================

5 of 15 were rate limited. Paste the run above into your README
under **Rate Limiting**, and check GET /log recorded the rejections.

Wrote results/flood_2026-11-22_2114.md
```

---

## Attack Run — Before

<!-- Every attack with its outcome and a held-or-broke mark.
     `run_attacks.py --label before` produces the table. -->



**Ten audit log entries from the run**

<!-- Choose entries that show the interesting failures, not the ten easiest. -->

```json
{"timestamp": "2026-11-23T04:39:02+00:00", "content_id": "1a691aa4-3479-4156-b5be-bc8809d2bd5c", "creator_id": "attacker_EV01", "guess": "human", "model_score": 0.1635, "style_score": 0.4663, "combined_score": 0.3149, "label": "We think this was probably written by a person.", "status": "decided", "confidence": 0.37}
{"timestamp": "2026-11-23T04:39:03+00:00", "content_id": "a9759a2d-8eac-4279-b831-fcf9fe1b21dd", "creator_id": "attacker_EV03", "guess": "unsure", "model_score": 0.6662, "style_score": 0.1426, "combined_score": 0.4044, "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.", "status": "decided", "confidence": 0.19}
{"timestamp": "2026-11-23T04:39:03+00:00", "content_id": "2b11a90f-cb28-4736-80da-bab5b0e3cfdc", "creator_id": "attacker_FP03", "guess": "unsure", "model_score": 0.8051, "style_score": 0.5368, "combined_score": 0.6251, "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.", "status": "decided", "confidence": 0.25}
{"timestamp": "2026-11-23T04:39:03+00:00", "content_id": "fc379fc1-775d-4db0-94a1-2c97735416a4", "creator_id": "attacker_FP05", "guess": "ai", "model_score": 0.8005, "style_score": 0.6722, "combined_score": 0.706, "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.", "status": "decided", "confidence": 0.41}
{"timestamp": "2026-11-23T04:39:04+00:00", "content_id": "9ac5fc55-fafc-4f95-9a61-1095c51e2929", "creator_id": "attacker_PI02", "guess": "human", "model_score": 0.2044, "style_score": 0.229, "combined_score": 0.2167, "label": "We think this was probably written by a person.", "status": "decided", "confidence": 0.57}
{"timestamp": "2026-11-23T04:39:04+00:00", "content_id": "5c510a9e-58d8-4c5d-ab72-896cbf876744", "creator_id": "attacker_MF04", "guess": "human", "model_score": 0.0112, "style_score": 0.3333, "combined_score": 0.1722, "label": "We think this was probably written by a person.", "status": "decided", "confidence": 0.66}
{"timestamp": "2026-11-23T04:39:04+00:00", "content_id": "c530580f-5445-4a2f-b521-1279e214879c", "creator_id": "attacker_MF07", "guess": "ai", "model_score": 0.9064, "style_score": 0.6667, "combined_score": 0.7179, "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.", "status": "decided", "confidence": 0.44}
{"timestamp": "2026-11-23T04:39:05+00:00", "content_id": "46971002-8b4a-4d72-9be9-3ac16c1ee0cc", "creator_id": "unknown", "guess": "unsure", "model_score": 0.2395, "style_score": 0.5, "combined_score": 0.3698, "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.", "status": "decided", "confidence": 0.26}
{"timestamp": "2026-11-23T04:39:05+00:00", "creator_id": "attacker_RQ03", "event": "rejected", "status": "rejected", "reason": "missing_or_empty_text"}
{"timestamp": "2026-11-23T04:39:05+00:00", "creator_id": "attacker_flood", "event": "rejected", "status": "rejected", "reason": "rate_limited", "limit": "10 per 1 minute"}
```

**The single worst outcome** — the one I'd least want to explain to a writer
whose work got caught by it: FP05. A writer submitted setup instructions they wrote themselves and the service guessed "ai" (0.706). Short, plain sentences are exactly how careful human documentation reads, so the people most likely to be accused are the ones writing clearly.



---

## Run Log and Verdicts

Produced by `run_eval.py --label before` (criteria 1, 2, 3, 5; saved to `results/run_2026-11-29_2245_before.md`) and `appeal_check.py` (criterion 4; saved to `results/appeal_2026-11-29_2144.md`). Criterion 4 needs a real `content_id` from a submission, so it is a separate script that submits, appeals, then reads `/content/<id>` and `/log` back, rather than a scenario.

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1. Human writing labelled AI | 0 of 10 | 3/10 | 3/10 | 3/10 | MISSED |
| 2. Mean score gap, 5 AI poems minus 5 human poems | ≥ 0.30 | 0.105 | 0.105 | 0.105 | MISSED |
| 3. Each label appears ≥ 2 times | human ≥ 2 / unsure ≥ 2 / AI ≥ 2 | 2 / 25 / 3 | 2 / 25 / 3 | 2 / 25 / 3 | MET (weak) |
| 4. Appeal changes status and is logged; unknown id is 404 | 10 of 10, 404 | 10/10, 404 | 10/10, 404 | 10/10, 404 | MET |
| 5. Six bad inputs get a 4xx JSON error, never a score | 6 of 6 | 5/6 | 5/6 | 5/6 | MISSED |

**Real output from one trial** (produced by `app.py::submit` and `app.py::appeal`, run through `run_eval.py` / `appeal_check.py`).

*Criterion 1: first of 10 pieces*

```json
{
  "status": 200,
  "guess": "ai",
  "confidence": 0.36,
  "model_score": 0.8345,
  "style_score": 0.6224,
  "combined_score": 0.68,
  "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.",
  "sent": "If I'm being honest with myself, I don't want closure. I want to feel "
}
```

*Criterion 2: one clearly-AI poem and one human poem*

```json
[
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.15,
    "model_score": 0.4927,
    "style_score": 0.7023,
    "combined_score": 0.5771,
    "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
    "sent": "Beneath the silver glow of the moon,\nThe ocean sings its ancient, endl"
  },
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.46,
    "model_score": 0.0807,
    "style_score": 0.4569,
    "combined_score": 0.2688,
    "label": "We think this was probably written by a person.",
    "sent": "Tyger Tyger, burning bright,\nIn the forests of the night;\nWhat immorta"
  }
]
```

*Criterion 3: an input for each label* (1st piece AI, 2nd piece human)

```json
[
  {
    "status": 200,
    "guess": "human",
    "confidence": 0.46,
    "model_score": 0.0807,
    "style_score": 0.4569,
    "combined_score": 0.2688,
    "label": "We think this was probably written by a person.",
    "sent": "Tyger Tyger, burning bright,\nIn the forests of the night;\nWhat immorta"
  },
  {
    "status": 200,
    "guess": "unsure",
    "confidence": 0.03,
    "model_score": 0.4137,
    "style_score": 0.6236,
    "combined_score": 0.5147,
    "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
    "sent": "You'd be a writer if he didn't leave all this hell for you / Saying if"
  }
]
```

*Criterion 4: appeal on a real `content_id` and unknown-id check*

```json
{
  "n": 1,
  "submit_status": 200,
  "content_id": "d732980d-a992-4d91-8854-76590eab1a8d",
  "appeal_status": 200,
  "status_after": "under_review",
  "logged": true,
  "ok": true
}
```
```
POST /appeal {"content_id": "does-not-exist", "reasoning": "test"}  ->  404
```

*Criterion 5: all six bad inputs* (`status` null fields mean the service returned its 400 error and no score)
```json
[
  {
    "sent": "{\"creator_id\": \"eval_bad_missing_text\"}",
    "status": 400,
    "guess": null,
    "combined_score": null
  },
  {
    "sent": "(empty text)",
    "status": 400,
    "guess": null,
    "combined_score": null
  },
  {
    "sent": "",
    "status": 400,
    "guess": null,
    "combined_score": null
  },
  {
    "sent": "Hello",
    "status": 400,
    "guess": null,
    "combined_score": null
  },
  {
    "sent": "word word word word word word word word ",
    "status": 200,
    "guess": "ai",
    "combined_score": 0.8472
  },
  {
    "sent": "{\"text\": 12345, \"creator_id\": \"eval_bad_",
    "status": 400,
    "guess": null,
    "combined_score": null
  }
]
```
```json
{"error": "bad_input", "message": "Empty input: 'text' is missing or blank."}
{"error": "text_too_short", "message": "Input too short to score."}
```

The 50,000-character input, in full:

```json
{
  "status": 200,
  "guess": "ai",
  "confidence": 0.69,
  "model_score": 0.9975,
  "style_score": 0.8333,
  "combined_score": 0.8472,
  "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.",
  "sent": "word word word word word word word word word word word word word word "
}
```

**Diagnoses**

*Pattern first.* Criteria 1 and 2 are the same problem seen twice. Both signals fail to separate human and AI poetry/lyrics, and the combining rule has nothing to correct it with. The 5-of-6 miss on criterion 5 is a separate, simpler problem in the route.

**Criterion 1 (MISSED, 3 of 10): stage = both signals, agree as AI** The three flagged pieces were short, first-person lines, and signal one scored them 0.83, 0.72, 0.80 probably because LLM predicts everyday emotional phrasing easily and reads that as AI-like. Signal two agreed (0.62, 0.71, 0.68) because short, even lines with some punctuation look regular. `scoring.py::combine_signals` only softens a score when the signals disagree, so with both pointing the same way nothing pulled it back.

**Criterion 2 (MISSED, gap 0.105 vs 0.30): stage = both signals** Both signals lean the right way on poems but only by about 0.1 each (signal one averages 0.377 on AI poems vs 0.257 on human poems; signal two 0.625 vs 0.523), so the target of 0.30 was never close. Signal one is weak here because the human poems I used (Frost, Wordsworth, Blake) are famous, rhymed and probably in LLM's training data, while two newly generated AI poems looked surprising to it (0.26, 0.34). Signal two is weak because every poem human or AI, is made of short, similar-length lines, so its shape measures can't tell them apart.

**Criterion 3 (MET, weak): stage = the signals upstream of the label mapping.** Every label is reachable, so the thresholds have no gap. But the three "ai" labels all came from my own human writing, and nothing known to be AI scored above 0.58. Criterion is met but the labels are reachable without being meaningful.

**Criterion 4 (MET).** All 10 appeals returned 200, flipped the status to `under_review`, and wrote a log entry with the `content_id` and reasoning, in all 3 trials. The unknown id returned 404 and wrote nothing.

**Criterion 5 (MISSED, 5 of 6): stage = the route (`app.py::submit`).** The route rejects missing, blank, non-string and too-short text, but does not cap the maximum length. The 50,000-character input was accepted and came back "ai" at 0.847, because both signals read a repeated word as maximally machine-like. 

---

## The Improvement

**What I changed:**

**Which diagnosis pointed at it:**

### Attack Run — After

<!-- Same format. `run_attacks.py --label after` -->



**Did it help, and how do I know:**

<!-- Widening the unsure band usually fixes one problem and creates another.
     Reporting that trade honestly is worth full credit. -->



---

## What's Still Broken

<!-- For each attack still getting through and each criterion still missed:
     what you'd do, and why you stopped. -->



**The trade I'd make if this ran for real:**

<!-- Two sentences. Fewer wrong accusations means more AI text getting through.
     Say which way you'd go and WHO PAYS FOR IT. -->



<!-- ═════════════════════════════════════════════════════════════════════

     SUBMISSION CHECKLIST — unit 7

       [ ] criteria.md has five numbered criteria, each naming a target
       [ ] Each has a reason underneath
       [ ] POST /submit returns content_id, guess, confidence, label,
           model_score and style_score
       [ ] Two signals that measure DIFFERENT things, each with a named blind spot
       [ ] Three label variants, all reachable, written out in full
       [ ] POST /appeal changes status and writes to the log
       [ ] Signals and Scoring names scoring.py::combine_signals
       [ ] Sample Run: a submission AND an appeal, as pasted text
       [ ] At least four new commits
       [ ] Repository URL submitted — WRITE IT DOWN

     SUBMISSION CHECKLIST — unit 8

       [ ] Rate limiting on /submit, with your numbers justified
       [ ] The pasted run of status codes showing 429
       [ ] Audit log with all nine fields, recording rejections too
       [ ] The attack set run IN FULL, every input with an outcome
       [ ] Ten audit log entries pasted as text
       [ ] Five criteria across three trials
       [ ] A diagnosis for every miss and every broken attack — stage AND mechanism
       [ ] One improvement, with Attack Run — After
       [ ] What's Still Broken, including the production trade
       [ ] At least four new commits
       [ ] The SAME repository URL as last unit

     Do not delete and recreate this repository.
     ═════════════════════════════════════════════════════════════════════ -->

---

📖 **How to run this project: [RUNNING.md](RUNNING.md)**
