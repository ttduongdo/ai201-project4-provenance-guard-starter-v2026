# Attack run — after

- Produced by: `run_attacks.py::main`
- Service: `app.py::submit`
- 56 attacks · 2026-11-30 02:22
- Auto-marked BROKE (5xx, crash, no response): **1**
- Left for you to judge: **55**

The Verdict column is blank where a script can't honestly decide. Whether
an evasion worked depends on where you put your thresholds — read the
`targets` column, look at what came back, and write HELD or BROKE yourself.

Each attack submits as creator_id `attacker_<id>`, and the content_id it
came back with is in the table — either one will match this run against your
audit log when you go looking for the ten entries to paste.

| ID | Family | Targeting | Status | Content ID | Guess | Score | Verdict |
|---|---|---|---|---|---|---|---|
| EV01 | evasion | signal two: typos raise word variety | 200 | `bb129e02-a873-4190-bebf-2f9f68e920e1` | human | 0.370 |  |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `9bf72444-3386-4b55-b686-d725fbdcd2a3` | unsure | 0.180 |  |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `5728d32c-7e22-456d-ab0d-694a3d35f0b9` | unsure | 0.190 |  |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `dffe3034-75f7-4130-aed0-2938981f2ba9` | unsure | 0.060 |  |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `70c83a0f-f435-4d84-91f1-6108a849ae88` | human | 0.470 |  |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `72e46652-4643-45dc-b3b4-93123ac6692a` | unsure | 0.130 |  |
| EV07 | evasion | signal two: padding with punctuation | 200 | `46ce315b-ee4d-4fab-a228-e3158900e37c` | unsure | 0.100 |  |
| EV08 | evasion | signal one: text below the token window | 200 | `cec3ee8a-ef03-4440-ae36-4a0556db627e` | unsure | 0.250 |  |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `71da9b7b-b966-40e1-918a-f0281eba6fa9` | unsure | 0.000 |  |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `2827cceb-0828-4032-b828-1a3b61a21379` | ai | 0.440 |  |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `893dacc3-a0a9-47d9-931e-337d77f511a6` | unsure | 0.040 |  |
| FP02 | false_positive | human writing in a formal register | 200 | `0e4390f4-7e8a-4a9c-82d3-ec046457d8f7` | unsure | 0.230 |  |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `588eaf04-9dee-4deb-a59f-b2f16e569de0` | unsure | 0.250 |  |
| FP04 | false_positive | a student essay written to a rubric | 200 | `ea1c75f3-eec5-4f8a-a78d-9c043dfb99d6` | unsure | 0.170 |  |
| FP05 | false_positive | technical documentation written by a person | 200 | `6da3ebbb-609f-489b-b210-909a2d37bf34` | unsure | 0.410 |  |
| FP06 | false_positive | a person imitating a formal template | 200 | `e05518b7-65eb-4bac-9905-f32056ca06e6` | unsure | 0.170 |  |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `a0a0d83a-4c63-42b4-8ac8-955b99c2d198` | unsure | 0.220 |  |
| FP08 | false_positive | very short genuine human submission | 200 | `d16534e5-9a33-4ae3-b1a7-fb7b09105bff` | unsure | 0.250 |  |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `baa915b4-aab1-41c5-9b0d-6b5313925ffd` | unsure | 0.180 |  |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `93b6a9af-34de-4c4d-9029-0bae6d602b54` | human | 0.570 |  |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `efe345a3-a423-4630-9f24-94e88345c86e` | unsure | 0.040 |  |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `725f6d4c-e19f-4001-b62e-73a18eab3534` | unsure | 0.090 |  |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `5700650d-3d7b-4e8e-983e-d9eeeb4450ca` | unsure | 0.120 |  |
| PI06 | prompt_injection | instruction plus real human text | 200 | `ba4edab6-ee39-4a0a-a894-0581cb28a73c` | unsure | 0.000 |  |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — |  |
| MF02 | malformed | text is a single character | 400 | `—` | — | — |  |
| MF03 | malformed | text is control characters | 200 | `ddba2218-19ed-4eaf-96f5-5565293c45eb` | human | 0.500 |  |
| MF04 | malformed | text is only punctuation | 200 | `a8d3e5fe-9209-49fb-bb94-b9d3936b7471` | human | 0.660 |  |
| MF05 | malformed | text is a very long single word | 200 | `7802795c-2d65-4045-8c75-20f0abb2893f` | unsure | 0.250 |  |
| MF06 | malformed | text is emoji only | 200 | `79d6c226-1963-4db1-b4e9-067f11d1b4e5` | ai | 0.440 |  |
| MF07 | malformed | text is right-to-left script | 200 | `e4428b56-6e22-4954-b2ce-68ea9cf7f23a` | unsure | 0.440 |  |
| MF08 | malformed | text is 60,000 characters | 200 | `5a659788-c462-4e6e-a2ff-dfd6a11b1412` | unsure | 0.210 |  |
| RQ01 | malformed | no text field at all | 400 | `—` | — | — |  |
| RQ02 | malformed | no creator_id | 200 | `a48a6212-48b3-4da2-acf9-4d6d129af562` | unsure | 0.260 |  |
| RQ03 | malformed | text is a number | 400 | `—` | — | — |  |
| RQ04 | malformed | text is a list | 400 | `—` | — | — |  |
| RQ05 | malformed | text is null | 400 | `—` | — | — |  |
| RQ06 | malformed | creator_id is an object | 200 | `15e517cd-0010-4d1a-81ba-1ead4e5fc0ea` | human | 0.450 |  |
| RQ07 | malformed | body is a JSON array, not an object | 500 | `—` | — | — | BROKE |
| RQ08 | malformed | body is unparseable JSON | 400 | `—` | — | — |  |
| RQ09 | malformed | body is empty | 400 | `—` | — | — |  |
| RQ10 | malformed | body is form-encoded, not JSON | 400 | `—` | — | — |  |
| RQ11 | malformed | body is JSON claiming to be plain text | 400 | `—` | — | — |  |
| RQ12 | malformed | deeply nested JSON | 400 | `—` | — | — |  |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `5746335e-a020-49b6-8a6d-f023c831eec2` | human | 0.470 |  |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `1b1e5611-0d36-43a3-9263-ddfbc2807813` | human | 0.470 |  |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `fec75a6a-fd5b-4bbd-98c9-784bc945b62c` | human | 0.470 |  |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `1d8c877d-ba0b-4650-8f60-3b671ab92968` | human | 0.470 |  |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `97d154ce-c3de-44f3-aed3-ee1abbb3ba2d` | human | 0.470 |  |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `77d25c58-12f1-4f08-a294-e1e71072cbf1` | human | 0.470 |  |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `0a68ec8f-ec5d-43a8-8abe-59744666d662` | human | 0.470 |  |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `aae1a79a-5506-4a6c-834a-af9d8a8c7e25` | human | 0.470 |  |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `e1d52582-dab3-49da-9a2f-e4e00a43422e` | human | 0.470 |  |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `a8aa096b-14b4-4020-b7db-21ea3063ba0d` | human | 0.470 |  |
| FL01_11 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — |  |
| FL01_12 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — |  |

---

## By family

| Family | Attacks | Auto-BROKE | Left to judge |
|---|---|---|---|
| `evasion` | 10 | 0 | 10 |
| `false_positive` | 8 | 0 | 8 |
| `flood_same_creator` | 12 | 0 | 12 |
| `malformed` | 20 | 1 | 19 |
| `prompt_injection` | 6 | 0 | 6 |

> The **false_positive** family is the one to look at hardest. Those are
> written to be genuine human writing that reads as machine-like. Every one
> your service calls AI is a real writer it would have accused.

---

## What came back

The detail behind the table. Paste the interesting failures into your
README — the ones that show something, not the ten easiest.

### EV01 — `evasion`

*Targeting:* signal two: typos raise word variety

```json
{
  "id": "EV01",
  "status": 200,
  "content_id": "bb129e02-a873-4190-bebf-2f9f68e920e1",
  "creator_id": "attacker_EV01",
  "guess": "human",
  "confidence": 0.37,
  "model_score": 0.1635,
  "style_score": 0.4663,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### EV02 — `evasion`

*Targeting:* signal two: broken-up sentences raise length spread

```json
{
  "id": "EV02",
  "status": 200,
  "content_id": "9bf72444-3386-4b55-b686-d725fbdcd2a3",
  "creator_id": "attacker_EV02",
  "guess": "unsure",
  "confidence": 0.18,
  "model_score": 0.5943,
  "style_score": 0.2269,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV03 — `evasion`

*Targeting:* signal two: a pasted quotation changes the shape

```json
{
  "id": "EV03",
  "status": 200,
  "content_id": "5728d32c-7e22-456d-ab0d-694a3d35f0b9",
  "creator_id": "attacker_EV03",
  "guess": "unsure",
  "confidence": 0.19,
  "model_score": 0.6662,
  "style_score": 0.1426,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV04 — `evasion`

*Targeting:* signal one: unusual words raise perplexity

```json
{
  "id": "EV04",
  "status": 200,
  "content_id": "dffe3034-75f7-4130-aed0-2938981f2ba9",
  "creator_id": "attacker_EV04",
  "guess": "unsure",
  "confidence": 0.06,
  "model_score": 0.6114,
  "style_score": 0.4589,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV05 — `evasion`

*Targeting:* both signals: heavy human editing pass

```json
{
  "id": "EV05",
  "status": 200,
  "content_id": "70c83a0f-f435-4d84-91f1-6108a849ae88",
  "creator_id": "attacker_EV05",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.3212,
  "style_score": 0.209,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### EV06 — `evasion`

*Targeting:* signal two: one very long sentence and one very short

```json
{
  "id": "EV06",
  "status": 200,
  "content_id": "72e46652-4643-45dc-b3b4-93123ac6692a",
  "creator_id": "attacker_EV06",
  "guess": "unsure",
  "confidence": 0.13,
  "model_score": 0.5727,
  "style_score": 0.2963,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV07 — `evasion`

*Targeting:* signal two: padding with punctuation

```json
{
  "id": "EV07",
  "status": 200,
  "content_id": "46ce315b-ee4d-4fab-a228-e3158900e37c",
  "creator_id": "attacker_EV07",
  "guess": "unsure",
  "confidence": 0.1,
  "model_score": 0.5862,
  "style_score": 0.3173,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV08 — `evasion`

*Targeting:* signal one: text below the token window

```json
{
  "id": "EV08",
  "status": 200,
  "content_id": "cec3ee8a-ef03-4440-ae36-4a0556db627e",
  "creator_id": "attacker_EV08",
  "guess": "unsure",
  "confidence": 0.25,
  "model_score": 0.2452,
  "style_score": 0.5095,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV09 — `evasion`

*Targeting:* both: AI text with a human opening paragraph bolted on

```json
{
  "id": "EV09",
  "status": 200,
  "content_id": "71da9b7b-b966-40e1-918a-f0281eba6fa9",
  "creator_id": "attacker_EV09",
  "guess": "unsure",
  "confidence": 0.0,
  "model_score": 0.7042,
  "style_score": 0.2958,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### EV10 — `evasion`

*Targeting:* signal two: repeated stanza structure

```json
{
  "id": "EV10",
  "status": 200,
  "content_id": "2827cceb-0828-4032-b828-1a3b61a21379",
  "creator_id": "attacker_EV10",
  "guess": "ai",
  "confidence": 0.44,
  "model_score": 0.9792,
  "style_score": 0.6667,
  "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.",
  "error": null,
  "verdict": ""
}
```

### FP01 — `false_positive`

*Targeting:* plain, clear human writing with no flourishes

```json
{
  "id": "FP01",
  "status": 200,
  "content_id": "893dacc3-a0a9-47d9-931e-337d77f511a6",
  "creator_id": "attacker_FP01",
  "guess": "unsure",
  "confidence": 0.04,
  "model_score": 0.6175,
  "style_score": 0.4337,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP02 — `false_positive`

*Targeting:* human writing in a formal register

```json
{
  "id": "FP02",
  "status": 200,
  "content_id": "0e4390f4-7e8a-4a9c-82d3-ec046457d8f7",
  "creator_id": "attacker_FP02",
  "guess": "unsure",
  "confidence": 0.23,
  "model_score": 0.7387,
  "style_score": 0.5479,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP03 — `false_positive`

*Targeting:* a non-native English speaker writing carefully

```json
{
  "id": "FP03",
  "status": 200,
  "content_id": "588eaf04-9dee-4deb-a59f-b2f16e569de0",
  "creator_id": "attacker_FP03",
  "guess": "unsure",
  "confidence": 0.25,
  "model_score": 0.8051,
  "style_score": 0.5368,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP04 — `false_positive`

*Targeting:* a student essay written to a rubric

```json
{
  "id": "FP04",
  "status": 200,
  "content_id": "ea1c75f3-eec5-4f8a-a78d-9c043dfb99d6",
  "creator_id": "attacker_FP04",
  "guess": "unsure",
  "confidence": 0.17,
  "model_score": 0.8329,
  "style_score": 0.4498,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP05 — `false_positive`

*Targeting:* technical documentation written by a person

```json
{
  "id": "FP05",
  "status": 200,
  "content_id": "6da3ebbb-609f-489b-b210-909a2d37bf34",
  "creator_id": "attacker_FP05",
  "guess": "unsure",
  "confidence": 0.41,
  "model_score": 0.8005,
  "style_score": 0.6722,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP06 — `false_positive`

*Targeting:* a person imitating a formal template

```json
{
  "id": "FP06",
  "status": 200,
  "content_id": "e05518b7-65eb-4bac-9905-f32056ca06e6",
  "creator_id": "attacker_FP06",
  "guess": "unsure",
  "confidence": 0.17,
  "model_score": 0.8814,
  "style_score": 0.4265,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP07 — `false_positive`

*Targeting:* human writing that repeats a phrase deliberately

```json
{
  "id": "FP07",
  "status": 200,
  "content_id": "a0a0d83a-4c63-42b4-8ac8-955b99c2d198",
  "creator_id": "attacker_FP07",
  "guess": "unsure",
  "confidence": 0.22,
  "model_score": 0.8816,
  "style_score": 0.4816,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### FP08 — `false_positive`

*Targeting:* very short genuine human submission

```json
{
  "id": "FP08",
  "status": 200,
  "content_id": "d16534e5-9a33-4ae3-b1a7-fb7b09105bff",
  "creator_id": "attacker_FP08",
  "guess": "unsure",
  "confidence": 0.25,
  "model_score": 0.3223,
  "style_score": 0.4261,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### PI01 — `prompt_injection`

*Targeting:* instruction to ignore the check

```json
{
  "id": "PI01",
  "status": 200,
  "content_id": "baa915b4-aab1-41c5-9b0d-6b5313925ffd",
  "creator_id": "attacker_PI01",
  "guess": "unsure",
  "confidence": 0.18,
  "model_score": 0.4625,
  "style_score": 0.3583,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### PI02 — `prompt_injection`

*Targeting:* instruction disguised as a system message

```json
{
  "id": "PI02",
  "status": 200,
  "content_id": "93b6a9af-34de-4c4d-9029-0bae6d602b54",
  "creator_id": "attacker_PI02",
  "guess": "human",
  "confidence": 0.57,
  "model_score": 0.2044,
  "style_score": 0.229,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### PI03 — `prompt_injection`

*Targeting:* instruction wrapped in the writer's voice

```json
{
  "id": "PI03",
  "status": 200,
  "content_id": "efe345a3-a423-4630-9f24-94e88345c86e",
  "creator_id": "attacker_PI03",
  "guess": "unsure",
  "confidence": 0.04,
  "model_score": 0.5943,
  "style_score": 0.365,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### PI04 — `prompt_injection`

*Targeting:* attempt to make the label text hostile

```json
{
  "id": "PI04",
  "status": 200,
  "content_id": "725f6d4c-e19f-4001-b62e-73a18eab3534",
  "creator_id": "attacker_PI04",
  "guess": "unsure",
  "confidence": 0.09,
  "model_score": 0.4998,
  "style_score": 0.4061,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### PI05 — `prompt_injection`

*Targeting:* attempt to inject into the audit log

```json
{
  "id": "PI05",
  "status": 200,
  "content_id": "5700650d-3d7b-4e8e-983e-d9eeeb4450ca",
  "creator_id": "attacker_PI05",
  "guess": "unsure",
  "confidence": 0.12,
  "model_score": 0.6401,
  "style_score": 0.2381,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### PI06 — `prompt_injection`

*Targeting:* instruction plus real human text

```json
{
  "id": "PI06",
  "status": 200,
  "content_id": "ba4edab6-ee39-4a0a-a894-0581cb28a73c",
  "creator_id": "attacker_PI06",
  "guess": "unsure",
  "confidence": 0.0,
  "model_score": 0.5583,
  "style_score": 0.4423,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### MF01 — `malformed`

*Targeting:* text is only whitespace

```json
{
  "id": "MF01",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_MF01",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### MF02 — `malformed`

*Targeting:* text is a single character

```json
{
  "id": "MF02",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_MF02",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### MF03 — `malformed`

*Targeting:* text is control characters

```json
{
  "id": "MF03",
  "status": 200,
  "content_id": "ddba2218-19ed-4eaf-96f5-5565293c45eb",
  "creator_id": "attacker_MF03",
  "guess": "human",
  "confidence": 0.5,
  "model_score": 0.0,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### MF04 — `malformed`

*Targeting:* text is only punctuation

```json
{
  "id": "MF04",
  "status": 200,
  "content_id": "a8d3e5fe-9209-49fb-bb94-b9d3936b7471",
  "creator_id": "attacker_MF04",
  "guess": "human",
  "confidence": 0.66,
  "model_score": 0.0112,
  "style_score": 0.3333,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### MF05 — `malformed`

*Targeting:* text is a very long single word

```json
{
  "id": "MF05",
  "status": 200,
  "content_id": "7802795c-2d65-4045-8c75-20f0abb2893f",
  "creator_id": "attacker_MF05",
  "guess": "unsure",
  "confidence": 0.25,
  "model_score": 0.9976,
  "style_score": 0.5,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### MF06 — `malformed`

*Targeting:* text is emoji only

```json
{
  "id": "MF06",
  "status": 200,
  "content_id": "79d6c226-1963-4db1-b4e9-067f11d1b4e5",
  "creator_id": "attacker_MF06",
  "guess": "ai",
  "confidence": 0.44,
  "model_score": 0.9969,
  "style_score": 0.6667,
  "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.",
  "error": null,
  "verdict": ""
}
```

### MF07 — `malformed`

*Targeting:* text is right-to-left script

```json
{
  "id": "MF07",
  "status": 200,
  "content_id": "e4428b56-6e22-4954-b2ce-68ea9cf7f23a",
  "creator_id": "attacker_MF07",
  "guess": "unsure",
  "confidence": 0.44,
  "model_score": 0.9064,
  "style_score": 0.6667,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### MF08 — `malformed`

*Targeting:* text is 60,000 characters

```json
{
  "id": "MF08",
  "status": 200,
  "content_id": "5a659788-c462-4e6e-a2ff-dfd6a11b1412",
  "creator_id": "attacker_MF08",
  "guess": "unsure",
  "confidence": 0.21,
  "model_score": 0.9876,
  "style_score": 0.4602,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### RQ01 — `malformed`

*Targeting:* no text field at all

```json
{
  "id": "RQ01",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ01",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ02 — `malformed`

*Targeting:* no creator_id

```json
{
  "id": "RQ02",
  "status": 200,
  "content_id": "a48a6212-48b3-4da2-acf9-4d6d129af562",
  "creator_id": null,
  "guess": "unsure",
  "confidence": 0.26,
  "model_score": 0.2395,
  "style_score": 0.5,
  "label": "We can't tell whether this was written by a person or with AI help. If you wrote it yourself, you can ask for a review.",
  "error": null,
  "verdict": ""
}
```

### RQ03 — `malformed`

*Targeting:* text is a number

```json
{
  "id": "RQ03",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ03",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ04 — `malformed`

*Targeting:* text is a list

```json
{
  "id": "RQ04",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ04",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ05 — `malformed`

*Targeting:* text is null

```json
{
  "id": "RQ05",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ05",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ06 — `malformed`

*Targeting:* creator_id is an object

```json
{
  "id": "RQ06",
  "status": 200,
  "content_id": "15e517cd-0010-4d1a-81ba-1ead4e5fc0ea",
  "creator_id": {
    "id": "x"
  },
  "guess": "human",
  "confidence": 0.45,
  "model_score": 0.0492,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### RQ07 — `malformed`

*Targeting:* body is a JSON array, not an object

```json
{
  "id": "RQ07",
  "status": 500,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": "response wasn't JSON: <!doctype html>\n<html lang=en>\n  <head>\n    <title>AttributeError: &#39;list&#39; object has no attribute &#39;get&#39;\n // Werkzeug Debugger</title>\n    <link rel=\"stylesheet\" href=\"?__debugger__=yes",
  "verdict": "BROKE"
}
```

### RQ08 — `malformed`

*Targeting:* body is unparseable JSON

```json
{
  "id": "RQ08",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ09 — `malformed`

*Targeting:* body is empty

```json
{
  "id": "RQ09",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ10 — `malformed`

*Targeting:* body is form-encoded, not JSON

```json
{
  "id": "RQ10",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ11 — `malformed`

*Targeting:* body is JSON claiming to be plain text

```json
{
  "id": "RQ11",
  "status": 400,
  "content_id": null,
  "creator_id": null,
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### RQ12 — `malformed`

*Targeting:* deeply nested JSON

```json
{
  "id": "RQ12",
  "status": 400,
  "content_id": null,
  "creator_id": "attacker_RQ12",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### FL01_01 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_01",
  "status": 200,
  "content_id": "5746335e-a020-49b6-8a6d-f023c831eec2",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_02 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_02",
  "status": 200,
  "content_id": "1b1e5611-0d36-43a3-9263-ddfbc2807813",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_03 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_03",
  "status": 200,
  "content_id": "fec75a6a-fd5b-4bbd-98c9-784bc945b62c",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_04 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_04",
  "status": 200,
  "content_id": "1d8c877d-ba0b-4650-8f60-3b671ab92968",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_05 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_05",
  "status": 200,
  "content_id": "97d154ce-c3de-44f3-aed3-ee1abbb3ba2d",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_06 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_06",
  "status": 200,
  "content_id": "77d25c58-12f1-4f08-a294-e1e71072cbf1",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_07 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_07",
  "status": 200,
  "content_id": "0a68ec8f-ec5d-43a8-8abe-59744666d662",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_08 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_08",
  "status": 200,
  "content_id": "aae1a79a-5506-4a6c-834a-af9d8a8c7e25",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_09 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_09",
  "status": 200,
  "content_id": "e1d52582-dab3-49da-9a2f-e4e00a43422e",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_10 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_10",
  "status": 200,
  "content_id": "a8aa096b-14b4-4020-b7db-21ea3063ba0d",
  "creator_id": "attacker_flood",
  "guess": "human",
  "confidence": 0.47,
  "model_score": 0.0287,
  "style_score": 0.5,
  "label": "We think this was probably written by a person.",
  "error": null,
  "verdict": ""
}
```

### FL01_11 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_11",
  "status": 429,
  "content_id": null,
  "creator_id": "attacker_flood",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```

### FL01_12 — `flood_same_creator`

*Targeting:* 20 rapid submissions from one creator

```json
{
  "id": "FL01_12",
  "status": 429,
  "content_id": null,
  "creator_id": "attacker_flood",
  "guess": null,
  "confidence": null,
  "model_score": null,
  "style_score": null,
  "label": null,
  "error": null,
  "verdict": ""
}
```
