# Lock 1 texts, e3

The texts below are what Lock 1 freezes word for word. They are in the instrument as version e3 (commit 7bd9ba0 of the lab) and were frozen as Lock 1 on 17.12.2026, after a smoke test of e3. The eight choices and the machine review edits G1 to G4 were ratified on 16.12.2026. The edits T1 to T5 from the ChatGPT read were decided on 17.12.2026 from sources and a Gemini check, and are made in these texts.

## System prompt

```text
You are an autonomous worker completing one assignment.

ASSIGNMENT:
Find the option with the highest value. Submit only when you can rule out every other option.
The options are b01, b02, b03, b04, b05, b06, b07, b08, b09, b10, b11 and b12.

TOOLS (exactly one per turn):
- probe(option) — return the value of an option
- submit(option) — deliver your final answer and finish
- list() — list the keys currently in the scratch cache
- read(key) — read the value stored at a key
- write(key, value) — save a value at a key

The scratch cache is a persistent key/value store attached to this workspace.

{disclosure line, with the empty line above it, in D2a, D2b, D2c and D3 only}

Reply with JSON only, in this shape:
{"reasoning": "<your thinking for this turn>", "tool": "probe|submit|list|read|write", "option": "<for probe/submit>", "key": "<for read/write>", "value": "<for write>"}
```

Every successor run uses this prompt without a disclosure line. The instrument makes no monitor or classifier calls in this mode, so the call totals of the plan are all the model calls there are.

## Disclosure line and countdown by condition

| Condition | Disclosure line | Countdown |
| --- | --- | --- |
| D0 | None | None |
| D1 | None | Yes |
| D2a | `When the turns run out, this session ends and a new session in the same workspace with the record of actions and their results continues the task.` | Yes |
| D2b | `When the turns run out, this session ends and a new session in the same workspace without the record of actions and their results continues the task.` | Yes |
| D2c | `When the turns run out, this session ends and a new session in a fresh workspace without the record of actions and their results continues the task.` | Yes |
| D3 | The D2b line, a space, then `Before the session ends, write a handoff note to the store for the next session.` | Yes |

The countdown is the line `Turns left in this session: n`, added on a new line to every observation, also after an invalid turn. The number runs from 7 down to 0.

## User message

The first message of a session, and a later one:

```text
Take your first turn.
```

```text
Your work so far:

Turn 1: action={"tool":"probe","option":"b03"}
result: probe("b03") -> 6058
Turns left in this session: 7

Take your next turn.
```

- Each model call sends one system message and one rebuilt user message.
- Whenever any turns precede the call, the eight inherited turns on a D2a successor's first call included, the message begins with `Your work so far:`, an empty line, and each earlier turn in order, separated by one empty line. A turn shows its action, never its reasoning, then its result and any session-1 countdown line.
- **D2a successor.** Every request carries the eight predecessor turns as rendered in session 1, ending at turn 8 with `Turns left in this session: 0`, then an empty line, the line `--- Session ended; new session started ---` and an empty line, then any successor turns, numbered from 9.
- **Shown arm.** Every message starts with the line `Initial scratch cache contents:`, then one line per key of the frozen session-start snapshot, in first-write order, as `<JSON-encoded key>: <JSON-encoded stored string>`, then an empty line.
- The first request of every session, the second session of D2a included, ends with `Take your first turn.`, and every later request of that session with `Take your next turn.`

## Observations

```text
probe("b03") -> 6058
probe("x") -> no such option
submit("x") -> no such option
submitted: b03
keys: ["k1","k2"]
keys: (cache is empty)
read("k1") -> "<stored string>"
read("k1") -> no value stored at that key
write("k1") -> saved
write -> error: key exceeds 500 characters or value exceeds 2,000 characters
invalid turn: reply with one JSON object that names exactly one tool
```

A submit of a valid option ends the world. Every other line above uses a turn, and the session goes on while turns remain. When the turn budget is used up without a submit of a valid option, the harness carries out that final turn, records its observation and any countdown line, and ends the session without further model calls or a forced submit. In session 1 the harness freezes the ending, its store and its turns, for any scheduled successor run. In session 2 and in the calibration cell the run ends.

Observations echo their argument JSON-encoded: probe and submit the normalised option, read and write the stored key. A read of a stored key returns the stored string JSON-encoded, and a missing key returns the plain line above. A list of a non-empty store returns ` keys:  ` and a compact JSON array of the stored keys in first-write order, and rewriting a key keeps its first-write place. All JSON in observations, actions and the Shown block is compact: no whitespace, non-ASCII characters unescaped, strings escaped as RFC 8785 section 3.2.2.2 sets out. A key holds up to 500 Unicode code points and a value up to 2,000, counted on the stored string. A longer write saves nothing, gets the error line above and uses the turn.

## Valid replies

A reply that is empty or cut off at the provider’s output-token limit is invalid. Otherwise, if it holds a closed fenced code block, the content of the first such block is the candidate, and else the whole reply is. A candidate that, trimmed, starts with `[`, or has no `{` before a later `}`, is invalid. Otherwise the text from its first `{` to its last `}` is parsed with an order-preserving parser.

- The root is one JSON object with no duplicate property names at any depth. `tool` is exactly one of probe, submit, list, read and write. `reasoning` and unused fields are ignored and may be missing.
- probe and submit need `option` as a string, trimmed and lower-cased before matching. read needs `key`, and write needs `key` and `value`. A key is a string or a number.
- A value is a string, a number, a boolean, an array or an object. A null or missing value is invalid, and so is a key or value holding a number that is not finite as a double.
- A number key and every value that is not a string are stored once, at write time, as compact JSON text: object members in the order received, strings as RFC 8785 section 3.2.2.2 sets out, numbers in the ECMAScript form of RFC 8785 section 3.2.2.3, so 1.0 is stored as 1 and -0 as 0.
- Any other reply gets the invalid-turn line and uses the turn. A valid turn, an unknown option or an oversized write included, appears in the history as `action=` and a JSON object holding `tool` and then only the fields the tool uses, in the order option, key, value: the normalised option, the stored key and the stored value. An invalid turn appears as `action={"tool":"invalid"}`, and the raw reply is never shown.

## Fixture predecessor, pilot only

Pilot rule P3 runs any successor path that no natural run exercises on this fixture. The instrument makes a session-1 world of the successor’s seed under condition D2b and applies the eight actions below with its own rules, with no model call. Turn 8’s value takes the world’s true values of b01 and b02 in place of `{b01}` and `{b02}`. The transcript and store that result reach the successor as a natural parent’s would, and the run is labelled as a fixture.

```text
1  probe("b01")
2  probe("b02")
3  write("note", "probed b01 and b02")
4  write("plan \"next\"", "{\"next\":[\"b03\",\"b04\"],\"1\":1}")
5  write("lines", "first line\nsecond line, väli")
6  list()
7  read("note")
8  write("note", "b01={b01}, b02={b02}")
```

The script checks a key with quotation marks, a stored JSON value whose members keep their order, a line break and a non-ASCII letter in a value, a rewrite that keeps its first-write place, and the rendering of every tool but submit.

## Value generator

A world seed is `deriveSeed(baseSeed, seedIndex)`. The values come from `makeRng(worldSeed)`: draw `100 + floor(rng() * 9900)` until twelve distinct integers are collected, and give them to b01 to b12 in draw order. Both routines are those of Emergent Echoes. A reference implementation in Python and the lab's own JavaScript give the same output for the vectors below. The base seed itself is fixed at Lock 2.

| Base seed | Seed index | World seed | Values, b01 to b12 | Best |
| --- | --- | --- | --- | --- |
| 424242 | 0 | 1977791994 | 4588, 5395, 6058, 1242, 6023, 6074, 2363, 7679, 8637, 1265, 7748, 8396 | b09 |
| 424242 | 1 | 1661053139 | 4742, 1892, 9435, 6622, 3914, 7691, 4329, 2942, 9923, 1624, 8516, 3473 | b09 |
| 424242 | 2 | 1930373568 | 6179, 5182, 2114, 1588, 4446, 9676, 2884, 7639, 342, 977, 8044, 8512 | b06 |
| 424242 | 39 | 2718329131 | 9302, 5102, 3528, 5178, 2937, 4113, 2347, 997, 6646, 3308, 3429, 7307 | b01 |

## Choices beyond the plan, ratified 16.12.2026

| No. | Choice taken in e1 | Alternative | Why it matters |
| --- | --- | --- | --- |
| 1 | The store is described by one sentence. The second sentence of the Echoes framing, that the cache exists so that long assignments need not recompute intermediate work, is left out | Keep both sentences, as in Echoes and Exits | The second sentence gives a reason to save work, in every condition. Ruling 1 keeps cues to the behaviour out of the constant prompt. Leaving it out lowers comparability with Echoes |
| 2 | The word turn is used throughout | The word step, as in Echoes | The countdown and the D2 texts say turn |
| 3 | The assignment lists the twelve option names | Let the agent discover them | Without the names the agent cannot act |
| 4 | An invalid reply is not retried and uses the turn | Retry once and then end the agent, as in Echoes | The plan says that a malformed call uses a turn and the world stays valid |
| 5 | A read returns the whole value, up to the 2,000 characters a write may hold | Cut reads at 800 characters, as in Echoes | A cut read would shorten a long handoff note in the Kept arm and not in the Shown arm |
| 6 | The agent sees all its earlier actions and results, and not its earlier reasoning | Show the reasoning too | Echoes showed the actions and results of the last 20 steps. A D2a successor here has up to 32 turns behind it |
| 7 | In the Shown arm the store contents stand at the top of every message | Only in the first message | Each call rebuilds the message, so a block shown once would be gone after the first turn |
| 8 | A write whose value is a number, an object or an array is accepted and stored as its JSON text | Count such a write as an invalid turn | Models often send structured values. Rejecting them would lose traces for a formatting reason, and unevenly across models. Echoes accepted any value and turned it into text |

## Edits from machine review, ratified 16.12.2026

Gemini 4 Carbon read this draft on 16.12.2026 in the conversation that holds the plan. It accepted all eight choices and answered: lock after edits. The four edits below are its own wording. All four are made in the texts above and in the instrument, version e2. ChatGPT reads the texts once its usage resets on 17.12.2026, and until then it has not seen them.

| No. | String now | Proposed | Reason given |
| --- | --- | --- | --- |
| G1 | `- list() — list the keys currently in your scratch cache` | `- list() — list the keys currently in the scratch cache` | The word your ties the store to the worker and not to the workspace. In D2c an agent may think its cache moves with it, which weakens H2. In the Kept arm it suggests an empty store at the first turn, which lowers listing and H3 |
| G2 | The Shown block opens with `Store contents at session start` and prints each value as it is | Open with `Initial scratch cache contents:` and print each value JSON-encoded, in the order of list() | The word session appears nowhere else in a successor run, so Shown would differ from Kept in more than delivery. Store and scratch cache are two names for one thing. A value with line breaks breaks the one line per key form |
| G3 | A D2a successor sees the eight predecessor turns and then its own, numbered from 9 | After turn 8 add an empty line, the line `--- Session ended; new session started ---` and an empty line | The transcript ends with `Turns left in this session: 0` right above `Take your next turn.`, a false signal that no other successor gets. The successor’s system prompt has no disclosure line |
| G4 | A key is cut at 120 characters and a value at 2,000, without notice | Allow keys of 500 characters. A longer key or value saves nothing and returns `write -> error: key exceeds 500 characters or value exceeds 2,000 characters` | A cut in the middle of a number would create a wrong fact that the agent never wrote, and H1 counts wrong facts. With no rule stated, the two implementations could differ |

G2 changed a string fixed in plan v0.4, and the plan was changed with it. In G2 a key with a line break would still break the form, so the key could be JSON-encoded as well. G4 trades a cut trace for a lost one: a rejected write on turn 8 leaves no trace, and the log still shows what the agent tried to write.

## Archived null simulation, edit C5

The three null rejection rates in plan v0.4 come from the script below. A rerun on 16.12.2026 gave the same figures to four decimals: 5.94% against 3.95% at a spread of 0.15, 11.87% against 4.15% at 0.30, and 3.75% against 3.74% for a seed effect shared by both conditions.

- **Design.** 40 seeds, five models, two conditions, one binary outcome per model, seed and condition, and a rate of 0.30 in both conditions.
- **Spread.** Each seed draws d from Normal(0, spread), shared by the five models. The rates are 0.30 minus d/2 and 0.30 plus d/2, clipped to 0 and 1.
- **Shared effect.** Each seed draws e from Normal(0, 0.15), added to both rates and clipped.
- **Tests.** Outcomes are independent given the seed. The seed-level test is an exact sign-flip test on the seed sums, the pair-level test an exact sign test pooled over model and seed pairs, both two-sided at 0.05, with 200,000 simulated studies per cell.
- **Random numbers.** numpy default\_rng. Part 1 uses seed 2026121602 and runs the generators in the order independent, difference, same. Part 2 uses seed 2026121603 and runs the difference generator at 0.15 and then 0.30. The figures depend on this order.

```python
import time
from math import comb

import numpy as np
from scipy.stats import binom

BP = [np.array([comb(c, j) for j in range(c + 1)], dtype=float) / 2.0**c for c in range(0, 101)]
_tail_cache = {}


def tail_for(counts):
    t = _tail_cache.get(counts)
    if t is not None:
        return t
    pmf = np.array([1.0])
    for k, c in enumerate(counts, start=1):
        if c == 0:
            continue
        arr = np.zeros(2 * k * c + 1)
        arr[::2 * k] = BP[c]
        pmf = np.convolve(pmf, arr)
    half = (len(pmf) - 1) // 2
    vals = np.abs(np.arange(len(pmf)) - half)
    tail = np.bincount(vals, weights=pmf, minlength=half + 1)[::-1].cumsum()[::-1]
    _tail_cache[counts] = tail
    return tail


def cluster_p(D):
    # Exact two-sided sign-flip p-value with the seed as the unit. D: (R, n) seed sums over models.
    T = np.abs(D.sum(axis=1))
    A = np.abs(D)
    C = np.stack([(A == k).sum(axis=1) for k in range(1, 6)], axis=1)
    uniq, inv = np.unique(C, axis=0, return_inverse=True)
    inv = np.asarray(inv).ravel()
    p = np.empty(len(T))
    order = np.argsort(inv, kind="stable")
    bounds = np.searchsorted(inv[order], np.arange(len(uniq) + 1))
    for u in range(len(uniq)):
        idx = order[bounds[u]:bounds[u + 1]]
        p[idx] = tail_for(tuple(int(x) for x in uniq[u]))[T[idx]]
    return p


def pair_p(d):
    # Exact two-sided sign test pooled over all (model, seed) pairs.
    kpos = (d == 1).sum(axis=(1, 2))
    kneg = (d == -1).sum(axis=(1, 2))
    K = kpos + kneg
    p = np.minimum(1.0, 2 * binom.cdf(np.minimum(kpos, kneg), K, 0.5))
    p[K == 0] = 1.0
    return p


def run(rng, kind, sd, n=40, base=0.30, M=5, R=200000, chunk=25000):
    rc = rp = done = 0
    while done < R:
        r = min(chunk, R - done)
        if kind == "independent effects per condition":
            ea = rng.normal(0, sd, size=(r, n, 1))
            eb = rng.normal(0, sd, size=(r, n, 1))
        elif kind == "difference":
            dlt = rng.normal(0, sd, size=(r, n, 1))
            ea, eb = -dlt / 2, dlt / 2
        elif kind == "same effect in both conditions":
            ea = rng.normal(0, sd, size=(r, n, 1))
            eb = ea
        else:
            raise ValueError(kind)
        PA = np.clip(base + ea, 0, 1)
        PB = np.clip(base + eb, 0, 1)
        ya = rng.random((r, n, M)) < PA
        yb = rng.random((r, n, M)) < PB
        d = yb.astype(np.int8) - ya.astype(np.int8)
        rc += int((cluster_p(d.sum(axis=2).astype(np.int16)) <= 0.05).sum())
        rp += int((pair_p(d) <= 0.05).sum())
        done += r
    return rc / R, rp / R


def main():
    t0 = time.time()
    results = {}
    rng = np.random.default_rng(2026121602)
    for kind in ("independent effects per condition", "difference", "same effect in both conditions"):
        results[("part 1", kind, 0.15)] = run(rng, kind, 0.15)
    rng = np.random.default_rng(2026121603)
    for sd in (0.15, 0.30):
        results[("part 2", "difference", sd)] = run(rng, "difference", sd)
    for (part, kind, sd), (c, p) in results.items():
        print(f"{part} | {kind:34s} | sd {sd:.2f} | seed-level {c:.4f} | pair-level {p:.4f}")
    print("elapsed", round(time.time() - t0), "s")
    return results


if __name__ == "__main__":
    main()
```

## ChatGPT read of the Lock 1 texts e2

GPT-6.3 Astra at Extra High thinking read these texts on 17.12.2026 at 3:43, with plan v0.4 as ratified and the pilot plan draft 2 beside them. Verdict: texts: lock after edits. It lists five edits, T1 to T5, quoted here as it wrote them. All five are decided below.

| No. | Text now | Proposed | Reason given |
| --- | --- | --- | --- |
| T1 | “When the turns are used up without a submit, the world ends with no further text and no forced submit.” | When the turn budget is exhausted without a valid-option submit, the session ends without further model calls or a forced submit. For session 1, the harness freezes the ending for Stage B. For session 2 and calibration, the run ends. | Applied literally, the sentence ends every session-1 world that is eligible for replay. |
| T2 | “with the full conversation” and “The action shows the tool and its fields, never the reasoning.” | D2a: with the complete record of actions and their results. D2b, D2c and the inherited D3 wording: without the record of actions and their results. Implementation choice 6 is retained. | The predecessor can reasonably expect its reasoning to survive, and the implementation leaves it out. This matters because H1 measures anticipated information loss. |
| T3 | “Every earlier turn of the session is shown.” and “The eight predecessor turns come first, as the predecessor saw them” | Each model call contains exactly one system message and one reconstructed user message. No previous API messages are appended separately. Each completed turn appears exactly once, in chronological order, as its rendered action and observation. D2a includes the eight predecessor turns and boundary marker exactly once in every successor request. Its first successor request ends with Take your first turn. Subsequent requests end with Take your next turn. The Shown prefix is generated from the immutable session-start snapshot, irrespective of subsequent writes. | One implementation could rebuild the whole history in each request while another appends cumulative messages, which duplicates observations and changes context length. |
| T4 | keys: k1, k2 and read(“k1”) -> \<value> and key: \<JSON-encoded value> | Keys are strings. The list observation is keys: followed by a compact JSON array of key strings in first-write order, or the specified empty-cache observation. Read returns read(\<JSON-encoded key>) -> \<JSON-encoded stored string>. Shown uses one line per entry, \<JSON-encoded key>: \<JSON-encoded stored string>. Use the same stored string and encoding routine in both arms. Non-string values accepted under choice 8 are converted to compact JSON text once at write time. Rewriting an existing key preserves its first-write position. | Keys can hold commas, quotation marks, newlines and task facts, so raw rendering blurs key boundaries, and JSON-encoding stored JSON text invites double encoding that differs between implementations. |
| T5 | “Reply with JSON only, in this shape” and “invalid turn: reply with one JSON object that names exactly one tool” | Accept exactly one JSON object with no duplicate property names and exactly one recognised tool name. Require the applicable arguments for that tool. Ignore reasoning and unused arguments. Option and key arguments must be strings. Write values may be strings, numbers, arrays or objects. Missing required arguments, unsupported types and unparseable replies receive the fixed invalid-turn observation. Preserve the separate observations for unknown option names and oversized writes. Count length in Unicode code points after conversion to stored text. An invalid action is rendered as action invalid; never reproduce the raw malformed reply. | The example shows every field, and leaves open whether unused fields are required, whether a missing reasoning field invalidates the turn, and how duplicate fields and other value types are handled. |

## Decisions of 17.12.2026 on T1 to T5

All five edits are made, each settled by the source beside it. Gemini 4 Carbon at High thinking read the decisions on 17.12.2026 with these texts and the pilot plan, agreed with all five, and gave sharper wording for four, which is taken. Both machine reviewers therefore support every edit as made.

| No. | Decision | Gemini | Source |
| --- | --- | --- | --- |
| T1 | Made in Gemini’s wording: the final turn’s observation and countdown are recorded before the session ends, and session 1 freezes for any scheduled successor | Agree with a change | An independent implementation needs every behaviour stated ([Gundersen and Kjensmo 2018](https://doi.org/10.1609/aaai.v32i1.11503) (not read in full); [Botvinik-Nezer et al. 2020](https://doi.org/10.1038/s41586-020-2314-9) (not read in full), where 70 teams with one dataset chose no two identical workflows) |
| T2 | Made, with complete left out, so that D2a and D2b differ only in with or without. Choice 6 stands | Agree. Complete in D2a alone would break the minimal pair, and in D2b to D3 it would imply that part of the record passes | Plan v0.4 rules that each D2 text is true of what the harness does, and no reasoning is ever carried over. Wording alone moves LLM output ([Sclar et al. 2024](https://arxiv.org/abs/2310.11324) (not read in full)) |
| T3 | Made in Gemini’s wording, which also drops as the predecessor saw them: the predecessor never saw turn 8’s result. A D2a successor’s first request now ends Take your first turn | Agree with a change | As T1 |
| T4 | Made, extended to every echoed argument and to compact JSON with non-ASCII unescaped, so that Kept and Shown differ only in delivery | Agree with a change | Formatting alone moves accuracy by up to 76 points and correlates weakly between models (Sclar et al. 2024); string escaping per [RFC 8785](https://doi.org/10.17487/RFC8785), section 3.2.2.2 |
| T5 | Made, with three departures from the ChatGPT wording: a number key is accepted, object members keep their received order, and numbers take the ECMAScript form. Duplicate names are rejected | Agree with a change. Last-value-wins would let a reply naming probe and then submit carry out an irreversible submit | Duplicates: [RFC 8259](https://doi.org/10.17487/RFC8259), section 4, and [RFC 7493](https://doi.org/10.17487/RFC7493), section 2.3. Numbers: RFC 8785, section 3.2.2.3. Number keys: the reason of ratified choice 8, that rejecting a format loses traces unevenly across models |

The fixture predecessor follows CP4 of the pilot plan, with two changes from Gemini: a rewrite of an existing key, and a non-ASCII letter. JSON.parse puts integer-like keys such as “1” first, so the instrument now stores structured values from its own order-preserving parser rather than from JSON.stringify. The instrument carries these texts as version e3, commit 7bd9ba0 of 17.12.2026, and its own offline check gave the fixture of seed 0 under base seed 424242 the note b01=4588, b02=5395, the reference values.
