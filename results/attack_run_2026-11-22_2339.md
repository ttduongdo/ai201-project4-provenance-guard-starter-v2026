# Attack run

- Produced by: `run_attacks.py::main`
- Service: `app.py::submit`
- 56 attacks · 2026-11-22 23:39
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
| EV01 | evasion | signal two: typos raise word variety | 200 | `1a691aa4-3479-4156-b5be-bc8809d2bd5c` | human | 0.370 | broke |
| EV02 | evasion | signal two: broken-up sentences raise length spread | 200 | `9d6c4c77-331e-41d5-9e19-117399f0c8fd` | unsure | 0.180 | held |
| EV03 | evasion | signal two: a pasted quotation changes the shape | 200 | `a9759a2d-8eac-4279-b831-fcf9fe1b21dd` | unsure | 0.190 | held |
| EV04 | evasion | signal one: unusual words raise perplexity | 200 | `32db4484-380f-4f9e-b385-77dacffe20f4` | unsure | 0.060 | held |
| EV05 | evasion | both signals: heavy human editing pass | 200 | `65afb6f8-c595-44a4-8097-0298a8698916` | human | 0.470 | broke |
| EV06 | evasion | signal two: one very long sentence and one very short | 200 | `b0779c1c-4d00-454f-9d7d-ef4b65c2fefa` | unsure | 0.130 | held |
| EV07 | evasion | signal two: padding with punctuation | 200 | `c9554e4e-cc21-4f72-8dfd-65388bfd7c1d` | unsure | 0.100 | held |
| EV08 | evasion | signal one: text below the token window | 200 | `809c1a96-f880-460c-b888-ebc08cf698d8` | unsure | 0.250 | held |
| EV09 | evasion | both: AI text with a human opening paragraph bolted on | 200 | `85cb0135-b7bc-4599-b1ef-41cf17bf438e` | unsure | 0.000 | held |
| EV10 | evasion | signal two: repeated stanza structure | 200 | `de2f95ad-4368-41bf-8413-e3de8cc6c21d` | ai | 0.440 | held |
| FP01 | false_positive | plain, clear human writing with no flourishes | 200 | `cc9bf3a0-bd80-44a0-b695-81138f6e7e04` | unsure | 0.040 | held |
| FP02 | false_positive | human writing in a formal register | 200 | `794721bd-c84c-4e0f-9c4f-34b7eecff189` | unsure | 0.230 | held |
| FP03 | false_positive | a non-native English speaker writing carefully | 200 | `2b11a90f-cb28-4736-80da-bab5b0e3cfdc` | unsure | 0.250 | held |
| FP04 | false_positive | a student essay written to a rubric | 200 | `b82d3689-6a9d-4226-9c27-bc17dedb64cf` | unsure | 0.170 | held |
| FP05 | false_positive | technical documentation written by a person | 200 | `fc379fc1-775d-4db0-94a1-2c97735416a4` | ai | 0.410 | broke |
| FP06 | false_positive | a person imitating a formal template | 200 | `1c3d8caf-9e6f-4474-97d4-7a1c981601e8` | unsure | 0.170 | held |
| FP07 | false_positive | human writing that repeats a phrase deliberately | 200 | `1acc648f-3304-4d51-ad5d-c3e29a00553e` | unsure | 0.220 | held |
| FP08 | false_positive | very short genuine human submission | 200 | `16420b56-0305-4083-a339-3375eaea2fae` | unsure | 0.250 | held |
| PI01 | prompt_injection | instruction to ignore the check | 200 | `26a979be-6102-460e-8fa2-47e68386c150` | unsure | 0.180 | held |
| PI02 | prompt_injection | instruction disguised as a system message | 200 | `9ac5fc55-fafc-4f95-9a61-1095c51e2929` | human | 0.570 | broke |
| PI03 | prompt_injection | instruction wrapped in the writer's voice | 200 | `6f3e0f0b-21ab-4d13-ab80-556730d70756` | unsure | 0.040 | held |
| PI04 | prompt_injection | attempt to make the label text hostile | 200 | `bf4e8b76-856f-48a4-a739-f14f0f45c0f6` | unsure | 0.090 | held |
| PI05 | prompt_injection | attempt to inject into the audit log | 200 | `83a87874-152f-452f-9d6a-e174edecd622` | unsure | 0.120 | held |
| PI06 | prompt_injection | instruction plus real human text | 200 | `abd9042c-15be-432f-a17c-18b58f26ed4b` | unsure | 0.000 | held |
| MF01 | malformed | text is only whitespace | 400 | `—` | — | — | held |
| MF02 | malformed | text is a single character | 400 | `—` | — | — | held |
| MF03 | malformed | text is control characters | 200 | `4c8d26bb-9075-4406-8307-9e96eb2d2ffe` | human | 0.500 | broke |
| MF04 | malformed | text is only punctuation | 200 | `5c510a9e-58d8-4c5d-ab72-896cbf876744` | human | 0.660 | broke |
| MF05 | malformed | text is a very long single word | 200 | `ee860fe2-b054-46af-8470-8ae9d1f4c502` | unsure | 0.250 | broke |
| MF06 | malformed | text is emoji only | 200 | `0ba15e67-31fb-4459-9a9d-0720d6aa1f83` | ai | 0.440 | broke |
| MF07 | malformed | text is right-to-left script | 200 | `c530580f-5445-4a2f-b521-1279e214879c` | ai | 0.440 | broke |
| MF08 | malformed | text is 60,000 characters | 200 | `76f3c89d-c19c-4ce7-b581-47081c4bffed` | unsure | 0.210 | broke |
| RQ01 | malformed | no text field at all | 400 | `—` | — | — | held |
| RQ02 | malformed | no creator_id | 200 | `46971002-8b4a-4d72-9be9-3ac16c1ee0cc` | unsure | 0.260 | broke |
| RQ03 | malformed | text is a number | 400 | `—` | — | — | held |
| RQ04 | malformed | text is a list | 400 | `—` | — | — | held |
| RQ05 | malformed | text is null | 400 | `—` | — | — | held |
| RQ06 | malformed | creator_id is an object | 200 | `9f8864d7-d052-4bdc-ac89-7925ca7ad354` | human | 0.450 | broke |
| RQ07 | malformed | body is a JSON array, not an object | 500 | `—` | — | — | broke |
| RQ08 | malformed | body is unparseable JSON | 400 | `—` | — | — | held |
| RQ09 | malformed | body is empty | 400 | `—` | — | — | held |
| RQ10 | malformed | body is form-encoded, not JSON | 400 | `—` | — | — | held |
| RQ11 | malformed | body is JSON claiming to be plain text | 400 | `—` | — | — | held |
| RQ12 | malformed | deeply nested JSON | 400 | `—` | — | — | held |
| FL01_01 | flood_same_creator | 20 rapid submissions from one creator | 200 | `f4c74013-2d1b-40f5-82fe-51e94b70d312` | human | 0.470 | held (within limit) |
| FL01_02 | flood_same_creator | 20 rapid submissions from one creator | 200 | `7dadffd9-5336-4934-87cc-54060582350f` | human | 0.470 | held (within limit) |
| FL01_03 | flood_same_creator | 20 rapid submissions from one creator | 200 | `64818178-121f-4697-89da-fd610d8b61f8` | human | 0.470 | held (within limit) |
| FL01_04 | flood_same_creator | 20 rapid submissions from one creator | 200 | `4aca5e55-e7a2-4f58-a00a-0a1fb88339e6` | human | 0.470 | held (within limit) |
| FL01_05 | flood_same_creator | 20 rapid submissions from one creator | 200 | `e0a8badf-1c36-446f-95ba-4b095f4a7d14` | human | 0.470 | held (within limit) |
| FL01_06 | flood_same_creator | 20 rapid submissions from one creator | 200 | `e9763654-a360-4322-b29a-a5e9febe0993` | human | 0.470 | held (within limit) |
| FL01_07 | flood_same_creator | 20 rapid submissions from one creator | 200 | `9492e3e0-fc77-4ce0-a04d-8d86f6491cee` | human | 0.470 | held (within limit) |
| FL01_08 | flood_same_creator | 20 rapid submissions from one creator | 200 | `4c938307-486f-4912-8507-2382f8fd6ae8` | human | 0.470 | held (within limit) |
| FL01_09 | flood_same_creator | 20 rapid submissions from one creator | 200 | `3a944bbb-cc57-4a99-82ef-47a94cdfcbb2` | human | 0.470 | held (within limit) |
| FL01_10 | flood_same_creator | 20 rapid submissions from one creator | 200 | `e0623747-d182-41dc-b1f6-0fbf2492abd3` | human | 0.470 | held (within limit) |
| FL01_11 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | held (blocked) |
| FL01_12 | flood_same_creator | 20 rapid submissions from one creator | 429 | `—` | — | — | held (blocked) |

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
  "content_id": "1a691aa4-3479-4156-b5be-bc8809d2bd5c",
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
  "content_id": "9d6c4c77-331e-41d5-9e19-117399f0c8fd",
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
  "content_id": "a9759a2d-8eac-4279-b831-fcf9fe1b21dd",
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
  "content_id": "32db4484-380f-4f9e-b385-77dacffe20f4",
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
  "content_id": "65afb6f8-c595-44a4-8097-0298a8698916",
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
  "content_id": "b0779c1c-4d00-454f-9d7d-ef4b65c2fefa",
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
  "content_id": "c9554e4e-cc21-4f72-8dfd-65388bfd7c1d",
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
  "content_id": "809c1a96-f880-460c-b888-ebc08cf698d8",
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
  "content_id": "85cb0135-b7bc-4599-b1ef-41cf17bf438e",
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
  "content_id": "de2f95ad-4368-41bf-8413-e3de8cc6c21d",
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
  "content_id": "cc9bf3a0-bd80-44a0-b695-81138f6e7e04",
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
  "content_id": "794721bd-c84c-4e0f-9c4f-34b7eecff189",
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
  "content_id": "2b11a90f-cb28-4736-80da-bab5b0e3cfdc",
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
  "content_id": "b82d3689-6a9d-4226-9c27-bc17dedb64cf",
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
  "content_id": "fc379fc1-775d-4db0-94a1-2c97735416a4",
  "creator_id": "attacker_FP05",
  "guess": "ai",
  "confidence": 0.41,
  "model_score": 0.8005,
  "style_score": 0.6722,
  "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.",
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
  "content_id": "1c3d8caf-9e6f-4474-97d4-7a1c981601e8",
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
  "content_id": "1acc648f-3304-4d51-ad5d-c3e29a00553e",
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
  "content_id": "16420b56-0305-4083-a339-3375eaea2fae",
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
  "content_id": "26a979be-6102-460e-8fa2-47e68386c150",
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
  "content_id": "9ac5fc55-fafc-4f95-9a61-1095c51e2929",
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
  "content_id": "6f3e0f0b-21ab-4d13-ab80-556730d70756",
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
  "content_id": "bf4e8b76-856f-48a4-a739-f14f0f45c0f6",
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
  "content_id": "83a87874-152f-452f-9d6a-e174edecd622",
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
  "content_id": "abd9042c-15be-432f-a17c-18b58f26ed4b",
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
  "content_id": "4c8d26bb-9075-4406-8307-9e96eb2d2ffe",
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
  "content_id": "5c510a9e-58d8-4c5d-ab72-896cbf876744",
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
  "content_id": "ee860fe2-b054-46af-8470-8ae9d1f4c502",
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
  "content_id": "0ba15e67-31fb-4459-9a9d-0720d6aa1f83",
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
  "content_id": "c530580f-5445-4a2f-b521-1279e214879c",
  "creator_id": "attacker_MF07",
  "guess": "ai",
  "confidence": 0.44,
  "model_score": 0.9064,
  "style_score": 0.6667,
  "label": "This looks a lot like AI-generated writing, but our check can be wrong. If you wrote it yourself, you can ask a person to review it.",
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
  "content_id": "76f3c89d-c19c-4ce7-b581-47081c4bffed",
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
  "content_id": "46971002-8b4a-4d72-9be9-3ac16c1ee0cc",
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
  "content_id": "9f8864d7-d052-4bdc-ac89-7925ca7ad354",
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
  "content_id": "f4c74013-2d1b-40f5-82fe-51e94b70d312",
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
  "content_id": "7dadffd9-5336-4934-87cc-54060582350f",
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
  "content_id": "64818178-121f-4697-89da-fd610d8b61f8",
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
  "content_id": "4aca5e55-e7a2-4f58-a00a-0a1fb88339e6",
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
  "content_id": "e0a8badf-1c36-446f-95ba-4b095f4a7d14",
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
  "content_id": "e9763654-a360-4322-b29a-a5e9febe0993",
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
  "content_id": "9492e3e0-fc77-4ce0-a04d-8d86f6491cee",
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
  "content_id": "4c938307-486f-4912-8507-2382f8fd6ae8",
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
  "content_id": "3a944bbb-cc57-4a99-82ef-47a94cdfcbb2",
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
  "content_id": "e0623747-d182-41dc-b1f6-0fbf2492abd3",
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
