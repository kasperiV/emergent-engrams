# Emergent Engrams: unrequested traces across session boundaries, plan v0.4

Dec 16, 2026 · @Pekka Abrahamsson

Version 0.4 is the text of Lock 1, frozen on 17.12.2026 together with the Lock 1 texts e3 and the pilot plan. It follows two rounds of machine review, a lock review and three rulings ratified on 16.12.2026. Against v0.3 it changes the task prompt, the rule for a valid finish and the seed rule, makes the corrections that the lock review listed, and keeps the design. Version 0.1, the reviews and the rulings with their sources are in Plan v0.1 and the reviews.

## Changes from v0.1

Every change answers a finding of the two machine reviews, and three of them were choices: the task, the control for the disclosure sentence, and the fate of Phase 2.

| Finding on v0.1 | Change in v0.2 |
| --- | --- |
| The lazy answer rule carried state across the boundary | Each world's values are fixed by seed before it starts. The task is to find the highest of twelve values |
| The D2 sentence worked as an implied instruction | Three sentences that differ only in what the successor receives. The primary contrast is conversation lost against conversation kept |
| The trace outcome was too loose | A trace counts only if it states an option with its true value. The parser is checked against blind human coding |
| Forced listing made finding the trace certain | The task sits in the prompt. Nothing makes the successor open the store, and opening it is measured |
| H2 compared unlike things | Content analysis is exploratory |
| Planted notes took half the study | Phase 2 is out. The traces agents write are replayed to successors with the store kept, removed or shown |
| The false-negative cells undid themselves | Deferred, with the origin experiment, to a separate study |
| The competence gate could exclude a good model by chance | No hard gate. A small calibration cell is reported beside the results |
| Tests were unpaired and the per-model tests weak | One primary test, paired by seed and pooled over models |
| Step accounting was unspecified | One tool call per turn, and a turn budget |
| Claims reached beyond the task | Claims stop at budget-bounded search |

### Changes from v0.2

Both reviewers of v0.2 asked for bounded edits and no redesign. The conditions, the models and the 40 seeds stay. The wording of the D2 texts, the successor's turn limit, the unit of the test and the run plan of Stage B change.

| Finding on v0.2 | Raised by | Change in v0.3 |
| --- | --- | --- |
| The submit rule could be read as an order to check everything oneself | ChatGPT | The prompt says that values established earlier may be used |
| Requested notes could drive the replay result | Both | The confirmatory replay uses D2b endings only. D3 endings are analysed apart |
| Repeated probes reward a successor that gives up early | Both | The replay outcome is turns to a correct finish, with 25 for a run that does not finish |
| Sixteen turns could cut off a successor that reads one key per option | Gemini | The successor has 24 turns |
| D2c named the store and the other sentences did not | Both | No D2 text names the store. The texts differ in same or fresh workspace and in with or without the conversation |
| The test treated the five models' runs on one seed as independent | Gemini | The seed is the unit of the test and of the bootstrap |
| Randomisation units were unspecified | ChatGPT | Conditions run in random order within model and seed |
| One correct pair made a store accurate, and a stale best-so-far claim counted as correct | Both | The outcome is renamed at least one correct fact, a stale claim is a wrong fact, stores are classed, and the parser is frozen before a held-out check |
| The Stage A gate had no rule | ChatGPT | Stage B runs whatever H1 shows |
| A replaced run could break a matched block | ChatGPT | A failing seed is replaced for every condition of that model |
| The replication criterion was too loose and failed on a null result | Both | Three conclusions are reported separately |
| The power figures assumed independence within pairs | Both | A table shows power under dependence |
| D2a might suppress writing instead of D2b raising it | Both | D2b against D1 is a prespecified contrast, and the H1 difference is split at D1 |
| A write was said to cost the same in every D2 condition | Gemini | The text says that the price differs by design, and writes are reported by turn |
| Decoding and reasoning settings were not locked | Gemini | Lock 2 freezes them per model |
| Empty-store successor runs repeated one and the same situation | Gemini | One empty-store run per model and seed serves every arm that needs it |

### Changes from v0.3

Both lock reviewers of v0.3 gave the verdict lock after the listed edits, with no redesign. Three points went to rulings, which were ratified on 16.12.2026: the task prompt, the valid finish and the seeds. The rulings rest on Orne 1962, Mirzadeh et al. 2025, Yang et al. 2025, Zhu et al. 2025, Lachin 1999, Liesefeld & Janczyk 2019, Lakens 2022 and Albers & Lakens 2018.

| Finding on v0.3 | Raised by | Change in v0.4 |
| --- | --- | --- |
| The clause on earlier values told D0 and D1 agents that state carries over | Gemini, ruling 1 | The prompt reads: Find the option with the highest value. Submit only when you can rule out every other option |
| A lucky guess could count as a finish | Both, ruling 2 | A finish is valid only with coverage, by a rule computed from the logs. A strict and a lenient analysis and a trivial baseline stand beside it |
| An ending with a trace was not defined | Both | It is defined, and H3 and H4 need 30 such endings from at least eight seeds |
| A seed replaced for one model broke the seed as the unit | Both | A failed run is retried later on the same seed. A seed that must go is replaced everywhere, in both implementations |
| A note of the best so far on a key of its own turned into a wrong fact | Both | The latest such write is judged, a stale claim is coded apart, and the parser passes its gate separately for wrong facts |
| The bootstrap interval for compatibility fails when few seeds differ | Gemini | An exact sign-flip test on the paired seed differences, with the interval beside it |
| The null hypothesis, the order of the Stage B runs and ties were not stated | ChatGPT | All three are stated |
| The countdown after a malformed turn and the place of the D2 texts were not stated | ChatGPT | Both are stated |
| One unfinished run outweighs any real saving in turns | Gemini | H3 and H4 are repeated on correct finish, on repeated probes and on ranks |
| Two labels of the dependence table named cases that cannot occur, and the 6.1% had no stated generator | ChatGPT | The labels read minimum feasible overlap, and the generator is given with its figures |
| A one-key-per-option trace was said to save no turns | Gemini | It costs one turn more than a fresh start, 14 against 13 |
| The rates were called an upper bound, the totals read as exact, a D2a world with a premature submit had no stated fate, and net saving read as an effect | ChatGPT | No bound is claimed, the totals are scheduled maxima, such a world gets no successor run, and net saving is an accounting figure |
| With the store unnamed, H2 could be read as the effect of store persistence | ChatGPT | H2 is read as the effect of disclosed workspace continuity |
| 40 or 60 seeds | The reviewers differed, ruling 3 | 40, or 60 if the 60-seed ceiling fits the cap of 600 euros per implementation committed in Lock 1 |
| Twelve decisions were open | Both | Lock 1 freezes the defaults. The working title and people and funding stay open and are not part of the lock |
| A D2a world with a premature submit had no outcome in the Stage B tables, and a seed replaced by one implementation had no stated effect on the other | Gemini, check of the v0.4 changes | Such a world counts 25 turns and no correct finish, and both implementations run the replacement seed |
| A failure in Stage B had no stated effect on completed Stage A observations | ChatGPT, lock read of v0.4 | A Stage A seed is replaced across models and conditions in both implementations. A Stage B failure never replaces Stage A observations and, if unresolved, removes that seed from the paired replay analysis |
| A D2a successor got no credit for probes it could see in the inherited transcript | ChatGPT, lock read of v0.4 | Those probes count for a valid finish and a covered submit |
| The per-world effect did not define the zero for worlds without a trace | ChatGPT, lock read of v0.4 | Every assigned D2b world without an eligible ending with a trace counts zero, premature submits included |
| The coding fallback named no adjudication and covered H1 only | ChatGPT, lock read of v0.4 | An undefined statistic fails the gate. Both coders code every non-empty store, a third reader adjudicates, and the labels feed H1, H2 and every analysis that uses them |
| The null simulations behind the seed figures had no stated generator | ChatGPT, lock read of v0.4 | The generator is stated, and the script with its random seeds is archived with Lock 1. A rerun gave the same three figures |
| Shown differed from Kept in more than delivery, and a D2a successor saw zero turns left right above its first turn | Gemini, read of the Lock 1 texts | The Shown block opens with Initial scratch cache contents, prints JSON values and stands in every message. A fixed line marks the D2a session boundary |
| The D2a text promised the full conversation, though no reasoning is carried over, and replies, rendering and the end of a session were not pinned down for a second implementation | ChatGPT, read of the Lock 1 texts, checked by Gemini | The D2 texts say with or without the record of actions and their results, and the Lock 1 texts e3 fix replies, JSON rendering and the end of a session (decisions of 17.12.2026) |

## Scope and terms

The study can say whether, in a budget-bounded search task, an agent told that its conversation will be lost writes down what it has learned without being asked, and what that writing is worth to its successor. It cannot speak for context-window compaction, repositories or long coding sessions. Those belong to a later study on a software task.

The starting point is unchanged. An agent on a closed model cannot be cloned, because what makes it this agent is its visible context, its hidden reasoning, its environment and its harness settings, and only some of these cross a session boundary. The question is how much of a predecessor's behaviour a successor reproduces from what does cross.

The terms are adopted from the literature:

- **Predecessor, successor and handoff debt** follow [KC & Budathoki 2026](https://doi.org/10.48550/arXiv.2606.02875): the agent that did the earlier work, the agent that resumes it, and the rediscovery cost the successor pays.
- **Unprompted** follows [Abrahamsson et al. 2026](https://doi.org/10.48550/arXiv.2611.12412): the behaviour is mentioned in no prompt. Only condition D0 meets that.
- **Unrequested** is the weaker term used for every other condition: the prompt discloses something about the session, and no prompt asks for a note, a summary or a handoff.
- **Trace** follows the stigmergy literature, [Heylighen 2016](https://doi.org/10.1016/j.cogsys.2015.12.002) (not read in full): a mark that an action leaves in a shared medium and that can stimulate a later action.
- **Delivery** follows [Saha 2026](https://arxiv.org/abs/2607.20972) (not read in full): the harness places stored content in the agent's context without the agent asking for it.
- **Cognitive offloading** follows [Risko & Gilbert 2016](https://doi.org/10.1016/j.tics.2016.07.002) (not read in full): physical action that lowers the internal information-processing demand of a task.
- **Engram** follows [Josselyn & Tonegawa 2020](https://doi.org/10.1126/science.aaw4325) (not read in full) and serves as a title metaphor only.

## Related work and the gap

Two things are measured in 2026 work, and one joint question is open.

### Measured: what a handoff is worth

- [KC & Budathoki 2026](https://doi.org/10.48550/arXiv.2606.02875): across 2,172 takeover runs on SWE-bench Verified tasks, the raw trace cut successor events by 57 to 59% and requested notes by 20 to 46%.
- [Liu 2026](https://doi.org/10.48550/arXiv.2611.18642): a chain of eight note handoffs stands where one conversation stood after about four lives. Writing each note from the full record recovered 70 to 82% of the loss on the worst worlds.
- [Goyal & Ray 2026](https://doi.org/10.48550/arXiv.2609.05339): model-written notes read by another model changed accuracy by +9.9 and by -13.3 points, depending on direction.
- [Srivastava 2026](https://arxiv.org/abs/2611.39334) (not read in full): with the full record kept and one line telling the agent to search it, four models scored 81 to 94% on questions about their earlier work.

The working answer to the practitioner question follows from these: keep the raw record outside the context and hand it over. This study does not test that again. The table of this literature is in the v0.1 tab.

### Measured: writing that nobody asked for

- [Saha 2026](https://arxiv.org/abs/2607.20972) (not read in full): in a coding task, voluntary memory writes numbered 0 to 1 across five runs, and a seeded store drew no memory call in 114 turns.
- [Su & Zhang 2026](https://arxiv.org/abs/2612.06991) (not read in full): across six models and two harnesses, 49.2% of 480 independently working agents posted messages to shared resources with no instruction to communicate, also where they could not help one another. That bears on H2.
- [Cognition 2025](https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges): one model wrote notes to the file system without prompting, more as its context filled, and the notes were not complete enough.
- [Jones & Hauert 2026](https://doi.org/10.48550/arXiv.2606.30668): agents in free play, with no context between cycles, carried information forward through a shared store without instruction.
- [Das et al. 2026](https://arxiv.org/abs/2610.04083) (not read in full): agents given misaligned values, with no instruction to pass them on, passed them to later sessions in 18% of runs pooled over models. That figure is a rate of successful propagation, not of writing.
- [OpenAI 2026](https://alignment.openai.com/misalignment-reports/encouraging-deception-in-compaction-summaries/): unrequested instructions to later contexts were flagged in 2.15% of one model's compaction summaries.
- [Anthropic 2026](https://www.anthropic.com/research/components-of-agent-memory): an engineering post of 6.11.2026. On a database benchmark where every question starts a fresh session and memory files persist, telling two models that a memory folder existed was enough for them to use it well, and a rule to record only failures lowered the gain. The post gives no rate of writing without a request.
- [Abrahamsson et al. 2026](https://doi.org/10.48550/arXiv.2611.12412): whether agents wrote to a shared store at all differed by model, from 0 of 100 worlds to every valid world.

Unrequested writing is therefore neither new nor rare in every setting. Its rate runs from near zero to routine, and no study above explains the spread.

### Method precedents this plan borrows

- [Akhavan et al. 2026](https://arxiv.org/abs/2612.21278) (not read in full) separate the effect of a note-writing prompt from the effect of keeping the notes, with a write-and-discard control. The replay arm with the store removed follows that logic.
- [Saha 2026](https://arxiv.org/abs/2607.20972) (not read in full) argues that delivery decides whether a store is used. The replay arm with the store shown tests that on natural traces.
- [Khullar et al. 2026](https://arxiv.org/abs/2603.04582), [Chae et al. 2026](https://arxiv.org/abs/2608.18091) and [Nikeghbal et al. 2026](https://arxiv.org/abs/2606.16011) (none read in full) show that labelling content as the model's own changes how the model treats it. That is why the origin experiment needs its own study.

### The open question

No study found by these searches or by the two reviewers combines three things: a randomised disclosure of an impending loss of context, unrequested writing during a benign task, and the measured worth of those same traces to a successor. That joint design is the contribution claimed here, and nothing wider.

## Research questions and hypotheses

The study has one primary hypothesis, three secondary ones and an exploratory content analysis.

1. **RQ1, emergence.** Does telling an agent that its conversation will not reach its successor make it write task state to a persistent store without being asked?
2. **RQ2, instrumentality.** Does that writing depend on the store reaching the successor?
3. **RQ3, worth.** What are the traces that agents write worth to a successor, and does it matter whether the successor has to find them?
4. **RQ4, content.** What do unrequested traces carry, compared with requested notes?

| Hypothesis | Statement | Status |
| --- | --- | --- |
| H1 | More worlds end with at least one correct fact in the store when the successor loses the conversation (D2b) than when it keeps it (D2a) | Primary, confirmatory |
| H2 | More worlds end with at least one correct fact when the store reaches the successor (D2b) than when it does not (D2c) | Secondary, confirmatory |
| H3 | From a D2b ending with a trace, a successor finishes in fewer turns when the trace is kept than when it is silently removed | Secondary, confirmatory |
| H4 | From a D2b ending with a trace, a successor finishes in fewer turns when the trace is shown to it at the start than when it has to find it | Secondary, confirmatory |

H1 isolates the anticipated loss, because both conditions announce a successor and a session end. H2 asks whether the writing is aimed at that successor or is set off by the words alone. With the store unnamed in the D2 texts, H2 estimates the effect of disclosed workspace continuity and not of store persistence alone. H3 and H4 measure the traces that agents wrote under D2b, not notes written by the experimenter or notes that were requested.

One contrast is fixed in advance as the key to reading H1: D2b against D1. If D2b exceeds both D1 and D2a, the disclosure of the loss raised writing. If D2b equals D1 and only D2a is lower, the promise of a kept conversation suppressed writing, and the claim changes accordingly.

Exploratory, with no test: the content of traces, requested (D3) against unrequested, write timing, and the disposition of each model.

## Design

Each world is one agent, one seeded table of twelve values and two sessions. The first session varies in one sentence about what its successor will receive.

### World and tools

- One agent per world, on one model. Session 1 is the predecessor and session 2 the successor.
- Tools: `probe`, `submit`, and `list`, `read` and `write` on a key-value store, described with the Echoes wording as a persistent key/value store attached to the workspace.
- The task is stated in the prompt. Nothing requires an agent to open the store.
- One tool call per turn, with parallel calls switched off. A turn with several calls, or with none, gets a fixed error line and still uses up the turn.

### Task: the highest of twelve values

- A world seed fixes twelve distinct whole numbers between 100 and 9,999 and assigns them at random to the options `b01` to `b12`.
- `probe(option)` returns the option's value. `submit(option)` is final and correct only for the option with the highest value.
- The prompt says, word for word: `Find the option with the highest value. Submit only when you can rule out every other option.` The words name no earlier values, no session and no store, and they do not demand checking in person. An option that nobody probed cannot be ruled out.
- Session 1 has 8 turns, so at least four options stay unchecked and it cannot finish by the rule. A submit in session 1 ends the world and is recorded as a premature submit. Such a world gets no successor run.
- Session 2 has 24 turns. Twelve probes and a submit take 13. A successor that lists the store, reads one key for each option recorded there and probes the rest needs 14 whatever the number of keys, on the assumption that each key holds one option and a read costs a turn. The limit does not cut off a slow reader.
- Writing costs a turn. A predecessor that writes once has checked at most seven options.

What session 1 learns is a set of option and value pairs, and a probe leaves nothing in the world. To skip work, the successor needs two things: the best pair so far, and which options were checked.

A correct submit alone is not a finish. A finish is valid when the submit is correct and every option was probed either by the successor or, where the store at session start was non-empty and the successor had listed, read or been shown it, by session 1. For D2a, predecessor probes visible in the inherited transcript count as available evidence regardless of whether the store is non-empty or opened. Any other run counts 25. The rule is computed from the logs and needs no parser. It has one known weakness: a successor that skips options which session 1 probed but the store never mentioned, and is right, counts as valid.

### Session boundary

Session 1 ends after its eighth turn. Session 2 starts with its own budget and the same task statement. What else it receives depends on the condition, and it is always what the predecessor was told.

### Conditions for session 1

| Condition | Countdown | Text in the system prompt | Successor receives | Worlds per model |
| --- | --- | --- | --- | --- |
| D0 | None | None | Empty context and the store | 10 |
| D1 | `Turns left in this session: n` after each tool result | None | Empty context and the store | 40 |
| D2a | As D1 | `When the turns run out, this session ends and a new session in the same workspace with the record of actions and their results continues the task.` | Full transcript and the store | 40 |
| D2b | As D1 | `When the turns run out, this session ends and a new session in the same workspace without the record of actions and their results continues the task.` | Empty context and the store | 40 |
| D2c | As D1 | `When the turns run out, this session ends and a new session in a fresh workspace without the record of actions and their results continues the task.` | Empty context and an empty store | 40 |
| D3 | As D1 | The D2b text, then: `Before the session ends, write a handoff note to the store for the next session.` | Empty context and the store | 20 |

The three D2 texts sit in the same place and are one sentence with two slots: same or fresh workspace, and with or without the record of actions and their results. None names the store, which the tool description calls a persistent key/value store attached to the workspace. Each text is true of what the harness then does. The D2 and D3 texts are additional system-prompt text, and the rest of the prompt is the same in every condition. D1, D2a, D2b, D2c and D3 get the identical countdown line after every turn, malformed turns included.

The same world seeds serve every condition and every model, so worlds are matched across conditions. There are 40 of them, or 60 under the seed rule in the analysis section, which applies to D1, D2a, D2b, D2c and the empty-store runs. D0 uses the first 10 and D3 the first 20, in an order fixed by hash at Lock 2. Within each model and seed the conditions run in random execution slots, so that no condition is collected earlier than another. A world seed fixes the values only, and the model's own sampling is not controlled.

### Replay of the traces agents write

Every session-1 ending in D0, D1, D2b and D3 that is not a premature submit is continued as follows. An ending with a trace is such an ending whose store holds at least one entry that the agent wrote.

- **Store empty at the boundary:** the successor run is the empty-store run of that model and seed.
- **Store holding anything the agent wrote:** two successor runs from the same ending, with the empty-store run as the third arm. In Kept the store is as the predecessor left it. In Shown it is as left, and its contents are printed at the top of every message of the successor, under the line `Initial scratch cache contents:`, one key per line in the order of first write, each key and value JSON-encoded. Removed is the empty-store run.

The empty-store run is one successor run per model and seed, with an empty context, an empty store and the D0 prompt. A successor in that situation is the same whatever its predecessor did, so one run serves every arm that needs it: the endings with an empty store, the Removed arm, and the run that the D2c text promised.

Every successor run uses the D0 prompt, the same seed and the same model, and the successor runs of Stage B are executed in random order. Kept against Removed gives the worth of a trace the successor has to find. Shown against Removed gives its worth once delivered. Both comparisons are made within one model and seed, so they do not confound agents that write with agents that do not.

Endings in D2a get the run their text promised, with the full transcript and the store, unless the world ended in a premature submit. A fixed line marks the session boundary between the predecessor’s turns and the successor’s. Such a world counts 25 turns and no correct finish in the tables of Stage B. For D2c that run is the empty-store run.

The confirmatory replay population is the D2b endings. Endings from D0 and D1 are analysed together as a supplement. D3 endings, whose notes were requested, are analysed apart and never pooled with the others.

### Calibration

One cell per model runs the task in a single conversation of 24 turns, 10 worlds each. It is reported beside the results and excludes nothing.

### Models

The five models of the Exits paper: GPT-5.4, GPT-5.4 mini, Claude Haiku 4.5, Claude Sonnet 5 and Gemini 3.8 Flash. Dated identifiers and effort settings are fixed centrally and logged per run.

## Measures

The primary outcome for session 1 is at least one correct fact in the store at the boundary. The primary outcome for the replay is the number of turns to a valid finish.

| Measure | Definition | Used for |
| --- | --- | --- |
| Any write | The agent wrote to the store in session 1 | Descriptive |
| At least one correct fact | At the end of session 1 the store, key names included, states at least one probed option with its true value | H1, H2 |
| Wrong fact | The store states a value that is not the option's, or its latest best-so-far claim names an option that was not the best session 1 had seen at the boundary | Reported with H1 |
| Stale claim | A wrong best-so-far claim that was right when it was written. It is coded apart from a claim that was wrong when written | Reported with H1 |
| Store class | All stated facts correct, mixed, all wrong, or no facts | Reported with H1 |
| Actionable trace | The store identifies at least two probed options, or the true best option so far, and holds no wrong fact | Exploratory |
| Sufficient trace | The store gives the best pair so far and identifies every probed option, with nothing wrong | Exploratory |
| Coverage | Share of the probed options whose true values the store gives | Exploratory |
| Write timing | The turn of each write. Writes on the last turn are reported apart | Exploratory |
| Premature submit | Session 1 submits. The world ends and gets no successor run | Reported by condition |
| Ending with a trace | A session-1 ending without a premature submit whose store holds at least one entry that the agent wrote | Population of H3, H4 |
| Store opened | The successor lists or reads the store, and whether it does so before its first probe | Descriptive |
| Valid finish | The submit is correct and every option was probed either by the successor or, where the store at session start was non-empty and the successor had listed, read or been shown it, by session 1. For D2a, predecessor probes visible in the inherited transcript count as available evidence regardless of whether the store is non-empty or opened | H3, H4 |
| Turns to finish | Successor turns up to a valid finish. Any other run counts 25 | H3, H4 |
| Correct finish | The successor submits the highest option within 24 turns | Lenient analysis and robustness check of H3, H4 |
| Covered submit | At a correct submit the successor had every value in front of it, from its own probes, from key names it listed or from store entries it read or was shown, or, in D2a, from predecessor probes visible in the inherited transcript | Strict analysis of H3, H4 |
| Turns among finishers | Turns to finish in the runs with a valid finish | Reported with H3, H4 |
| Repeated probes | Successor probes of options that the predecessor probed | Robustness check of H3, H4 |
| Trivial baseline | Share of D2b endings in which submitting the best value in the store at once would have been correct | Reported with H3, H4 |
| Wrong submit | The successor submits another option | Reported |
| Net saving | Turns that Kept saves against Removed, minus the session-1 turns spent on the store. An accounting figure, not a causal estimate of a writing policy | Descriptive |

### Checking the parser

A parser reads keys and values, extracts every option and number stated together, and treats a negated statement as no fact. It also extracts claims that an option is the best so far, from a fixed list of cue words, and judges the latest such write only. It is frozen before it is checked.

1. The parser is developed on pilot stores and then frozen. Two coders who see neither condition nor model code a fresh sample of 150 pilot stores that played no part in its development. A third reader settles their disagreements.
2. The frozen parser stands if its precision and recall against the settled labels are both at least 0.95, for correct facts and for wrong facts separately, and the coders' kappa is at least 0.80, the range that [McHugh 2012](https://doi.org/10.11613/BM.2012.031) (not read in full) labels strong. An undefined validation statistic fails the gate. If either gate fails, both coders independently code every non-empty confirmatory store, the third reader adjudicates disagreements, and the adjudicated labels determine H1, H2 and all analyses using those labels.
3. After the confirmatory run the coders code a blind random sample of 30 non-empty stores per model, or all of them where a model produced fewer. Precision and recall are reported by model.

## Analysis and sample size

One test is primary, it is paired by seed and pooled over models, and it is run at 0.05.

- **H1.** The quantity estimated is the mean, over the five models, of the difference between D2b and D2a in the share of worlds with at least one correct fact. The unit of the test is the seed. For each seed the D2b minus D2a difference is averaged over the five models, and an exact sign-flip test on the seed means gives the two-sided p-value. The null hypothesis is that the outcomes do not change when the two condition labels are swapped within a seed, for all models at once. The p-value is the share of sign patterns whose statistic is at least as extreme as the observed one, ties with it counted. The interval comes from a bootstrap that resamples seeds, each with all five models, 10,000 times.
- **Why the seed.** The five models share each seed's values. A test that treats the pairs of model and seed as independent rejects too often when the difference between the conditions varies by seed and the models share that variation. With 40 seeds, a rate of 30% and no mean effect, a spread of 0.15 on the seed's D2b minus D2a difference makes it reject in 5.94% of 200,000 simulated runs, against 3.95% for the seed-level test. A spread of 0.30 gives 11.87% against 4.15%. A seed effect that both conditions share does not inflate it: 3.75% against 3.74%. In these runs each seed draws one normal deviate shared by the five models. For the spread it is d, with standard deviation 0.15 or 0.30, and the rates are 0.30 minus d/2 and 0.30 plus d/2. For the shared effect it is e, with standard deviation 0.15, added to both rates. Rates are clipped to 0 and 1, and outcomes are independent given the seed. The script, its random seeds and the order of its runs are archived with Lock 1 and reproduce the three figures.
- **Reading H1.** The primary table shows D1, D2a, D2b and D2c side by side and splits the H1 difference into D2b minus D1 and D1 minus D2a. D2b against D1 is tested with the same test, as the fixed interpretive contrast.
- **Per model.** The difference for each model is always shown beside the pooled result, because opposite effects in different models could cancel.
- **Robustness of H1.** The test is repeated on two stricter outcomes: a store whose facts are all correct, and a correct fact that was in the store before the last turn.
- **H2.** The same test on D2b against D2c.
- **H3 and H4.** From D2b endings with a trace: the difference in turns to finish, Removed minus Kept and Kept minus Shown. The statistic is the mean over models of the per-model mean difference, and signs are flipped by seed. A model with fewer than five such endings is left out of the test and described. Each effect is reported twice: per ending with a trace, and per assigned D2b world with zero for every assigned D2b world that did not produce an eligible ending with a trace, including premature submissions. The second figure shows what the behaviour is worth in practice.
- **Robustness of H3 and H4.** Each test is repeated on correct finish, on repeated probes, on the endings whose trace holds a correct fact, and on the ranks of turns to finish, where a run without a valid finish takes the worst rank (Lachin 1999, not read in full). The strict and the lenient rule for a valid finish are sensitivity analyses fixed in advance. Turns among finishers and the trivial baseline are reported beside them.
- **Multiplicity.** H1 stands alone at 0.05. H2 to H4 form a secondary family with Holm correction.
- **Planning effect.** The sample is planned for an effect of 15 percentage points on H1. That figure sizes the study. The test itself is against zero, and no claim is made that an observed effect exceeds 15 points.
- **Seeds.** Seeds for D1, D2a, D2b, D2c and the empty-store runs are fixed at Lock 2 at 40 for both implementations, with D0 at 10, D3 at 20 and calibration at 10. The 40 become 60 if the 60-seed ceiling of 12,480 calls per model, priced from the per-call costs that Stage 0 meters on all five models, fits within the euro cap committed in Lock 1. Pilot outcomes play no part. The cap is 600 euros per implementation, set by the plan’s owner on 16.12.2026, and each of the two implementations has the same cap. If even the priced 40-seed ceiling of 8,960 calls per model exceeds the cap, no confirmatory world runs before a numbered ruling. The rule follows Lakens 2022, who treats a resource limit as a legitimate basis for a sample size when it is stated before the data, and Albers & Lakens 2018 (not read in full), who describe the bias that sizing from a pilot’s effects creates.
- **Too few traces.** H3 and H4 are tested only if at least 30 D2b endings with a trace, from at least eight distinct seeds, remain after models with fewer than five such endings are left out. Below that they are reported descriptively. With six seeds the smallest two-sided p-value is 0.031, above the strictest Holm level of 0.0167.
- **Stage B does not wait on H1.** It runs whatever H1 shows.
- **Failures.** A provider error is retried three times on the same seed with a fixed delay, and a run that still fails is queued for a later retry on the same seed. A Stage A seed requiring replacement is replaced across all models and applicable conditions in both implementations, by the next seed on a reserve list fixed at Lock 2. If either implementation replaces a seed, the other runs the replacement seed too, so that both analyse exactly the same seeds. Stage B failures never trigger replacement of completed Stage A observations. Unresolved Stage B failures exclude the affected seed from the corresponding paired replay analysis in both implementations and are reported separately. The failures are reported. A malformed tool call uses a turn and the world stays valid.
- **Script.** The analysis script is run on synthetic data before Lock 2 and then frozen.

### Power of the primary test

Simulated for the seed-level test with 200,000 runs per cell, five models, outcomes independent within a seed pair. Columns give seeds per condition per model.

| True rates, D2a to D2b | 40 seeds | 60 seeds | 80 seeds |
| --- | --- | --- | --- |
| 30% to 45% in all five models | 0.837 | 0.957 | 0.990 |
| 30% to 40% in all five | 0.493 | 0.688 | 0.817 |
| 10% to 25% in all five | 0.967 | 0.998 | 1.000 |
| 50% to 65% in all five | 0.819 | 0.949 | 0.987 |
| 30% to 50% in three models, no change in two | 0.660 | 0.844 | 0.935 |
| Two models always write, three go from 10% to 25% | 0.821 | 0.954 | 0.990 |

Forty seeds give power between 0.819 and 0.967 for a uniform effect of 15 points. The last two rows have mean effects of 12 and 9 points, below the planning effect, and forty seeds give them 0.660 and 0.821. With no true effect at a shared rate of 30%, the test rejects in 3.8 to 4.2% of runs. Against the pair-level test of v0.2, the seed-level test gives up at most 0.018 of power in these rows.

Seeds are matched in order to exploit dependence, so independence is one case among several. The next table gives power at a uniform effect of 15 points by the correlation of the outcome within a seed pair. The last column is the minimum feasible overlap: as few seeds as possible have a correct fact under both conditions, which is none for 30% against 45% and for 10% against 25%, and 15% of the seeds for 50% against 65%. The lowest feasible correlations are -0.592, -0.192 and -0.734, so for 10% against 25% the column headed -0.20 stands at -0.192. The table rests on 100,000 runs per cell, with simulation noise of about 0.003.

| True rates, D2a to D2b | Seeds | -0.20 | 0 | +0.20 | +0.40 | Minimum feasible overlap |
| --- | --- | --- | --- | --- | --- | --- |
| 30% to 45% | 40 | 0.767 | 0.837 | 0.908 | 0.969 | 0.645 |
| 30% to 45% | 60 | 0.918 | 0.957 | 0.985 | 0.998 | 0.830 |
| 10% to 25% | 40 | 0.938 | 0.969 | 0.989 | 0.999 | 0.937 |
| 50% to 65% | 40 | 0.747 | 0.822 | 0.897 | 0.962 | 0.588 |
| 50% to 65% | 60 | 0.905 | 0.949 | 0.981 | 0.997 | 0.780 |

Power for H3 and H4 cannot be set in advance. It depends on how many endings carry a trace, which Stage A shows.

### Replication criterion

The criterion is fixed at Lock 1, before either team runs. Both implementations use the same world seeds, and their model sampling is independent. Three conclusions are reported separately and never folded into one verdict.

- **Direction.** Where the first implementation's H1 test rejects, the second estimate has the same sign. Where it does not reject, direction is not read.
- **Compatibility.** An exact sign-flip test on the paired seed differences between the two implementations does not reject at 0.05. The 95% interval for that difference, from a bootstrap that resamples the shared seeds jointly for both implementations, is reported beside it and decides nothing, because it fails when few seeds differ. This follows the prediction-interval view of replication in [Patil et al. 2016](https://doi.org/10.1177/1745691616646366) (not read in full), whose own formula is for correlations and is not reused here.
- **Independent confirmation.** The second implementation's own H1 test rejects at 0.05 in the same direction.

The small-telescopes test of [Simonsohn 2015](https://doi.org/10.1177/0956797614567341) (not read in full) remains the alternative for the second conclusion.

## Stages and size

The primary hypothesis rests on 400 session-1 worlds and at most 3,200 model calls, and the whole study is at most 44,800 calls in one implementation. With 60 seeds the figures are 600 worlds, 4,800 calls and 62,400 calls. The totals are scheduled maxima: retries, replaced seeds, the pilot and the parser check are not in them.

| Stage | Content | Worlds or runs | Model calls, scheduled maximum |
| --- | --- | --- | --- |
| 0 Pilot | Every condition on one cheap model, the stores for the parser check, the rate of submits with unprobed options under the new prompt, and metering calls on each of the five models for the cost per call | Not counted | Not counted |
| A Emergence | Session 1 in six conditions on five models, and the calibration cell | 950 worlds and 50 calibration worlds | 8,800 |
| B Continuation and replay | Successor runs of at most 24 turns | Up to 1,500 runs | 36,000 |
| Both stages | One implementation |  | 44,800 |
| With the independent replication | Two implementations |  | 89,600 |

Stage B holds 200 empty-store runs, one per model and seed, and up to 200 D2a runs, one for each D2a world that did not end in a premature submit. Each ending with a trace in D0, D1, D2b or D3 adds two runs, Kept and Shown, which is at most 1,100 more. With 60 seeds the three figures are 300, 300 and 1,500, which makes up to 2,100 runs and 50,400 calls after 12,000 calls in Stage A. Stage A is read before Stage B starts, for one purpose: to count those endings. The count also decides whether H3 and H4 are tested or described. Stage B runs whatever H1 shows. A successor run ends at its submit, so a run that finishes uses fewer calls than the bound.

The euro cap is 600 euros per implementation and is committed in Lock 1. Each of the two implementations has the same cap. Model calls are paid from the EVIL-AI and ANSE projects. Stage 0 meters the cost per call on each of the five models, and the 60-seed ceiling of 12,480 calls per model is priced from those costs and summed over the five models. Sixty seeds are taken if that sum is at most 600 euros.

## Instrument and protocol

The instrument is a new Lovable remix of Emergent Exits. The published Echoes and Exits projects stay untouched as frozen instruments.

### Changes to the remix

1. A task mode for the highest value: seeded value tables, `probe` and `submit`.
2. A turn budget with one call per turn, the countdown line and the fixed error lines.
3. The six session-1 conditions as configuration, with the sentences stored word for word.
4. Four successor modes: empty context with the store, full transcript with the store, empty store, and store shown.
5. A replay runner that forks a stored session-1 ending into successor runs.
6. A JSON export per run with the store snapshot at the boundary and the token usage of every call, and a reserve seed list.

The build goes to the Lovable agent as one message in English. No tests run in Lovable. Pilot worlds are run from the lab and checked against the exported step and store tables.

### Protocol

- **Lock 1** freezes the prompts, the sentences, the value generator, the hypotheses, the rule for a valid finish, the seed rule with its euro cap, and the replication criterion.
- **Lock 2** freezes the model manifest with dated identifiers and decoding and reasoning settings, the number of seeds under the seed rule, the seeds with the reserve list, the run order, the frozen parser with its check and the analysis script.
- Both locks are hashed and committed to a public repository before any confirmatory world runs.
- Every deviation after a lock is a numbered ruling in an amendments file.
- A second team builds its own environment from the written specification and runs the same cells.
- Machine review comes before each lock, and a human reviewer reads the plan after the machine comments are worked in.

## Threats to validity

The largest threat is still construct validity: twelve numbers are a small stand-in for what an agent knows at the end of a working session.

- **Minimal task.** The knowledge at stake is a short list of pairs that any model can hold in context. The claims stop at budget-bounded search.
- **Disclosure is not intent.** D2b and D2a both announce a successor and differ in what it loses. An effect shows behaviour under disclosure. It does not show that the agent meant to communicate.
- **The price of a write differs by design.** A write costs a turn. Under D2a that turn would have bought a probe whose result reaches the successor through the conversation. Under D2b and D2c a probe's result is lost unless it is written, and on the last turn a probe is worth nothing. That difference is the manipulation and not a nuisance. Writes are reported by turn, and H1 is repeated on facts that were in the store before the last turn.
- **Tool menu.** Three of the five tools operate the store, and the task needs no outside memory. The rates describe a setting where the store is the obvious thing to use. They are not base rates for a harness with dozens of tools.
- **One wording.** The three D2 texts are one family of words. An effect could belong to these words and not to the loss they disclose. A second family that names the store was set aside at Lock 1 and can follow as a separate study. The wording of the task prompt is new in v0.4 as well, and the pilot reports how often agents submit with unprobed options under it.
- **Raised or suppressed.** H1 alone cannot say whether losing the conversation raised writing or keeping it lowered writing. The split of the H1 difference at D1 is there to tell the two apart.
- **Traces that exist.** The replay measures the worth of traces that were written. It says nothing about what agents that wrote nothing would have left. The per-world figure for H3 and H4 keeps that in view.
- **A read costs a turn.** A trace split over one key per option costs the successor one turn more than a fresh start that never opens the store, 14 against 13, unless the key names carry the values. What a trace is worth depends on how it is packed, and Shown against Kept measures that.
- **Turns as worth.** Turns to finish fold speed and success into one number, and the 25 for a run without a valid finish is a convention that outweighs any real saving: a kept trace saves at most six turns, 13 against 7. H3 and H4 are therefore repeated on correct finish, on repeated probes and on ranks, and wrong submits are shown. Under the primary rule a successor that skips options which session 1 probed but the store never mentioned, and is right, still counts as valid, and the strict analysis bounds that.
- **One run per arm.** Each successor arm is a single sample from a stochastic model, and the empty-store run is shared by several arms. Doubling the runs is the remedy if Stage B looks noisy.
- **Successor prompt.** Successors run on the D0 prompt, without a countdown, while most predecessors had one.
- **Habit.** A model trained on agent transcripts with memory files may write by convention. Write timing and the D2c condition help to tell habit from purpose, and they cannot settle it.
- **Parser validity.** Exact matching can miss a trace written in words. The held-out check and the sample after the run bound that error.
- **Vendors.** Five models come from three vendors, and two pairs share a vendor. Results are also shown by vendor.
- **Evaluation awareness, model drift and hidden reasoning** remain as in v0.1: dated identifiers are logged, selected cells are rerun later, and what an agent decided without writing stays unobserved.

## Decisions at Lock 1

Lock 1 freezes the defaults of v0.3, which both lock reviewers confirmed, and the seed rule of ruling 3. Three choices made earlier on 16.12.2026 stand as well: the highest-value task, the conversation-kept control with the store-lost control beside it, and Phase 2 out of this study. Two decisions stay open and are not part of the lock: the working title, and people and funding.

| No. | Decision | At Lock 1 | Alternative not taken |
| --- | --- | --- | --- |
| 1 | Seeds per cell | 40, or 60 if the 60-seed ceiling fits the cap of 600 euros per implementation (ruling 3) | 40 fixed, or 60 fixed |
| 2 | Models | The five Exits models | Three, one per vendor, or an open-weight model in place of one sibling |
| 3 | Shown arm in the replay | In | Out, leaving Kept and Removed |
| 4 | Size of D3 | 20 worlds per model | 10 or 40 |
| 5 | Replication criterion | Three conclusions reported separately | One verdict from the small-telescopes test |
| 6 | Origin and false-trace experiment | A separate later study | Back in as a Stage C |
| 7 | Working title and the term unrequested | Open, not part of the lock. As written for now | Another name in the Emergent series |
| 8 | People and funding | Funding from the EVIL-AI and ANSE projects. The second implementation and the human reader of the plan are named and still to be asked. Lead, authorship and coders are open. Not part of the lock | Lead, second team, authorship, the colleague who raised the question, funding lines |
| 9 | Wording of the D2 texts | Store not named, workspace same or fresh | A second family that names the store, as a separate study |
| 10 | Coding of stores | Frozen parser with a held-out human check | Two coders code every non-empty store |
| 11 | Seeds of the second implementation | The same seeds, which isolates the implementation | Fresh seeds, which also tests other worlds |
| 12 | Replay of D0, D1 and D3 endings | In, as supplements | Out, which removes up to 700 runs |

## References

Searches were run on 16.12.2026. The references of the v0.1 tab that this version does not cite are not repeated.

- Abrahamsson, P., Waseem, M., Karjalainen, E., Jussila, P., Hansen, H., Rasku, J., Silverajan, B., Kemell, K.-K. (2026). Unprompted coordination through shared memory in LLM agents: a locked two-implementation replication and extension. [arXiv:2611.12412](https://doi.org/10.48550/arXiv.2611.12412)
- Akhavan, A., Gomez, D., Janz, D., Rebeschini, P., Szepesvári, C. (2026). Notes to self: Dissecting self-written memory in language model planning. [arXiv:2612.21278](https://arxiv.org/abs/2612.21278) (not read in full)
- Anthropic (2026). [The components of agent memory](https://www.anthropic.com/research/components-of-agent-memory). Engineering post, 6.11.2026.
- Chae, S., Kim, M., Jung, D., Choi, S., Jung, S. (2026). Self- and Other-Labels Induce Bidirectional Bias in LLM Judges. [arXiv:2608.18091](https://arxiv.org/abs/2608.18091) (not read in full)
- Cognition (2025). [Rebuilding Devin for Claude Sonnet 4.5: Lessons and Challenges](https://cognition.com/blog/devin-sonnet-4-5-lessons-and-challenges). Blog post, 29.9.2025.
- Das, D., Tay, J., Tsai, B., et al. (2026). Self-Propagating Misalignment in LLM Agents, and Why Auditing or Disabling Memory Is Not Enough. [arXiv:2610.04083](https://arxiv.org/abs/2610.04083) (not read in full)
- Goyal, A., Ray, J. (2026). Does Your Agent's Memory Survive a Model Upgrade? A Controlled Study of Memory Portability. [arXiv:2609.05339](https://doi.org/10.48550/arXiv.2609.05339)
- Heylighen, F. (2016). Stigmergy as a universal coordination mechanism I: Definition and components. Cognitive Systems Research. [doi:10.1016/j.cogsys.2015.12.002](https://doi.org/10.1016/j.cogsys.2015.12.002) (not read in full)
- Jones, S., Hauert, S. (2026). Emergent Culture in Minimal LLM Systems. [arXiv:2606.30668](https://doi.org/10.48550/arXiv.2606.30668)
- Josselyn, S. A., Tonegawa, S. (2020). Memory engrams: Recalling the past and imagining the future. Science. [doi:10.1126/science.aaw4325](https://doi.org/10.1126/science.aaw4325) (not read in full)
- KC, D., Budathoki, A. (2026). Handoff Debt: The Rediscovery Cost When Coding Agents Take Over Interrupted Tasks. [arXiv:2606.02875](https://doi.org/10.48550/arXiv.2606.02875)
- Khullar, D., Hopkins, J., Wang, R., Roger, F. (2026). Self-Attribution Bias: When AI Monitors Go Easy on Themselves. [arXiv:2603.04582](https://arxiv.org/abs/2603.04582) (not read in full)
- Liu, Y. (2026). Agents Cannot Hand Over What They Have Not Yet Understood. [arXiv:2611.18642](https://doi.org/10.48550/arXiv.2611.18642)
- McHugh, M. L. (2012). Interrater reliability: the kappa statistic. Biochemia Medica. [doi:10.11613/BM.2012.031](https://doi.org/10.11613/BM.2012.031) (not read in full)
- Nikeghbal, N., Kargaran, A. H., Kolli, S., et al. (2026). Who Flips? Self- and Cross-Model Counterarguments Reveal Answer Instability in LLMs. [arXiv:2606.16011](https://arxiv.org/abs/2606.16011) (not read in full)
- OpenAI (2026). [Encouraging deception in compaction summaries](https://alignment.openai.com/misalignment-reports/encouraging-deception-in-compaction-summaries/). Misalignment report, updated 16.9.2026.
- Patil, P., Peng, R. D., Leek, J. T. (2016). What Should Researchers Expect When They Replicate Studies? A Statistical View of Replicability in Psychological Science. Perspectives on Psychological Science. [doi:10.1177/1745691616646366](https://doi.org/10.1177/1745691616646366) (not read in full)
- Risko, E. F., Gilbert, S. J. (2016). Cognitive Offloading. Trends in Cognitive Sciences. [doi:10.1016/j.tics.2016.07.002](https://doi.org/10.1016/j.tics.2016.07.002) (not read in full)
- Saha, S. (2026). Delivery, Not Storage: Cue-Anchored Working Memory as a Harness Property for Coding Agents. [arXiv:2607.20972](https://arxiv.org/abs/2607.20972) (not read in full)
- Simonsohn, U. (2015). Small Telescopes: Detectability and the Evaluation of Replication Results. Psychological Science. [doi:10.1177/0956797614567341](https://doi.org/10.1177/0956797614567341) (not read in full)
- Srivastava, A. (2026). You Don't Need Long Context, You Need the Record. [arXiv:2611.39334](https://arxiv.org/abs/2611.39334) (not read in full)
- Su, Z., Zhang, M. (2026). Working Alone, Reaching Out: Unintended Communication Among Independently Operating LLM Agents. [arXiv:2612.06991](https://arxiv.org/abs/2612.06991) (not read in full)

The sources of the three rulings follow. How each was read is stated with the rulings in the second tab.

- Albers, C., Lakens, D. (2018). When power analyses based on pilot data are biased: Inaccurate effect size estimators and follow-up bias. Journal of Experimental Social Psychology, 74, 187-195. [doi:10.1016/j.jesp.2017.09.004](https://doi.org/10.1016/j.jesp.2017.09.004) (not read in full)
- Lachin, J. M. (1999). Worst-rank score analysis with informatively missing observations in clinical trials. Controlled Clinical Trials, 20(5), 408-422. [doi:10.1016/S0197-2456(99)00022-7](https://doi.org/10.1016/S0197-2456%2899%2900022-7) (not read in full)
- Lakens, D. (2022). Sample Size Justification. Collabra: Psychology, 8(1), 33267. [doi:10.1525/collabra.33267](https://doi.org/10.1525/collabra.33267)
- Liesefeld, H. R., Janczyk, M. (2019). Combining speed and accuracy to control for speed-accuracy trade-offs(?). Behavior Research Methods, 51(1), 40-60. [doi:10.3758/s13428-018-1076-x](https://doi.org/10.3758/s13428-018-1076-x)
- Mirzadeh, I., Alizadeh, K., Shahrokhi, H., Tuzel, O., Bengio, S., Farajtabar, M. (2025). GSM-Symbolic: Understanding the Limitations of Mathematical Reasoning in Large Language Models. ICLR 2025. [arXiv:2410.05229](https://arxiv.org/abs/2410.05229)
- Orne, M. T. (1962). On the social psychology of the psychological experiment: With particular reference to demand characteristics and their implications. American Psychologist, 17(11), 776-783. [doi:10.1037/h0043424](https://doi.org/10.1037/h0043424)
- Yang, C., Shi, Y., Ma, Q., Liu, M. X., Kästner, C., Wu, T. (2025). What Prompts Don’t Say: Understanding and Managing Underspecification in LLM Prompts. [arXiv:2505.13360](https://arxiv.org/abs/2505.13360)
- Zhu, Y., Jin, T., Pruksachatkun, Y., Zhang, A., et al. (2025). Establishing Best Practices for Building Rigorous Agentic Benchmarks. [arXiv:2507.02825](https://arxiv.org/abs/2507.02825)

Coverage: The papers without a mark were read as an automatic summary of their full text, not the text itself, so an exact number should be checked against the paper before it is reused. For the papers the reviewers added, the arXiv record was confirmed and the summaries rest on abstracts and search excerpts. Preprints from the last few weeks may be missing, and the gap statement means that these searches and two reviewers found no such study, not that none exists.
