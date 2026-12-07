# Changelog

All notable changes to TradingAgents are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).
Breaking changes within the 0.x line are called out explicitly.

## [Unreleased]

### Added

- **Discovery Lab: how the multi-model comparison of the blind arm is read,
  written before it runs** (`contrib/discovery/README.md`, the section
  「判讀規則（多模型對照，盲猜版）」). A second batch, after the December
  development batch: the blind arm only, on the same 30 worlds, with Claude
  Opus 5.5, Gemini 4 Argon and Qwen4 Max beside the December batch's own
  Sonnet 5.5 column. Each model runs at its provider's defaults, and the
  section says what those were found to be on 2026-11-26, each with one
  short message: the two Claude endpoints on OpenRouter did not take `temperature`
  and returned no reasoning tokens; Qwen4 Max took it and returned
  reasoning tokens; Gemini 4 Argon itself was not called — its model
  listing names both parameters, and a sibling, `gemini-4-neon`, took
  `temperature` and returned reasoning tokens. So the batch is described
  and not judged — no test, no winner, no ranking, at no time; one sentence
  it may be reported in, which carries each model's false calls on the
  noise worlds beside its recoveries; and a table of what each outcome must
  not be read as. Which models run is decided by cost against a cap and an
  order fixed before the first pilot; a model that does not fit is passed
  over, and a batch that reaches its cap ends there. Only a world's first
  finished search counts. The batch does not
  start until the December batch's first run is written up. Documentation
  only.
- **Discovery Lab: a dated correction to the December batch's judging
  rules — `temperature` has no effect on `anthropic/claude-sonnet-5.5`
  through OpenRouter.** Measured on 2026-11-26, before any model arm ran on
  the batch's worlds: a request carrying `temperature: 0` is refused when
  the endpoint is required to support every parameter sent, and answered
  when it is not, so the parameter is dropped without a word. The check
  `search` makes before a model arm runs sees only a temperature the local
  client dropped. The manifests keep `temperature: 0`, which now describes
  the request and not the sampling; each world's single replicate is one
  draw. No rule changes: the three arms share the model, and the sign test
  already treats a world as one random outcome. One reading is tightened —
  an interrupted search is always run again, not at the operator's choice —
  and the measurement is repeated before the batch starts and after its
  last world, without deciding anything. The blind arm's batch of
  2026-11-10 named the same model and the same temperature; whether the
  parameter was dropped then was not recorded.
- **Discovery Lab: the judging rules of the December development batch,
  written before it runs** (`contrib/discovery/README.md`, the section
  「判定規則（2026-12 開發批次）」). Fixed on 2026-11-26, when neither the
  tool arm nor the summary arm had been run with a real model on any world.
  What is run: dev seeds 0 to 9, each as a `null-v1` world and as a tight
  and an easy `conditional-v2` world; the three model arms on one model and
  one `world_subset`; Random and the model-free control on five seeds each,
  with Grid, from manifests that name no model arm. The `beta` and
  `price.drift` of the `conditional-v2` worlds, calibrated on 40 dev seeds
  on 2026-11-12, are recorded there. Before the first of those worlds is
  searched by a model arm, the tool arm may be piloted on one world outside
  the batch, repeatedly, and anything about it changed; the result is
  frozen as one commit. One primary comparison — tool arm against blind
  arm, paired by world over the planted worlds the oracle has room on, an
  exact one-sided sign test at 0.05 — and one secondary, the summary arm
  against the blind arm by the same test, both reported uncorrected. Tool
  arm against summary arm, and against the control, are described and not
  judged. On the ten noise worlds there is no verdict, only a line at three
  worlds with a false positive. A world a model-side failure ended is rerun
  once; if the rerun ends the same way, the world is left out of every
  paired comparison that arm is in, and each verdict is worked out a second
  time with those worlds counted against the arm that failed. For this
  batch that replaces rerunning until it succeeds. A key, quota or account
  error pauses the batch and is not such a failure. The summary arm runs
  only if the three arms' projected cost, measured on the pilot world after
  the freeze, fits the month's cap. What a change after the start costs is
  written down too: one that touches what a model reads, how it is scored
  or any manifest key reruns every model arm and the manifests that name
  none, and only the first run counts as the result these rules were
  written for. Analyses the section does not list may be reported, marked
  as after the fact, and not in a conclusion.
  Documentation only: no code, test or manifest changes.
- **Discovery Lab: a model arm handed a fixed summary of the training
  window and no tools** (tools plan T6). The tool-using model arm differs
  from the blind one in, above all, two things at once — its model can see
  figures of the training window, and it chooses which to look at. This arm has the
  first and not the second: named by a manifest's new `arms.llm_summary`
  (the model arm's five fields and `summary_version`), it is searched last,
  as a model arm is, and asks its model once a round with a block of
  figures appended to the research package's system prompt
  (`contrib/discovery/summaryarm.py`; neither prompt function of the
  research package is changed). The block was fixed before any tool-arm
  result was read (2026-11-24): one line for every feature of the
  vocabulary, in its order, each the `feature_stats` look-up's answer in
  the text the look-ups' server sends it as, and nothing of the other two
  look-ups — no feature is picked or dropped, and no return or backtest is
  computed for the model. The paragraph that opens it states facts and
  gives no advice, and describes every field but `feature` in the server's
  own sentence. The figures are read from the arm's own copy of the
  artifact, no further than the last training bar, by the function the
  tool arm's server and the pick by training score read it with; a feature
  the store cannot answer is a named refusal before the model is asked
  anything, not a line left out. `SUMMARY_VERSION` versions what the arm's
  own module decides of what its model reads beyond the two prompts — the
  paragraph, the features listed, how a line is written, what stands
  before the block — with a digest of that pinned in the suite; how the
  look-up makes a figure is not under it. A manifest naming another
  summary version is refused by `generate` and by `search`. Unlike the tool arm's pack, that
  digest is written to no record — the arm keeps no trace, and a block is
  recomputed from the arm's store. The field sentences are the look-ups'
  server's, which are frozen only after the tool arm's first trial: if
  that freeze edits one, this arm's version is raised with it, and that is
  the only edit of its wording allowed once a tool-arm result has been
  seen. What the arm spent is counted and recorded as the blind arm's is
  (`model_use.json`), and it has a row of its own in `calibrate` and
  `report`, after the rows of its manifest's pool arms (the three model
  arms are never in one manifest, so their rows have no fixed order among
  themselves). **Nothing has been run with a real model:** whether this
  arm is run at all is decided after the tool arm's first trial. Against
  the blind arm it would read as what the sight of the figures is worth —
  understated, if a block that makes the system prompt about three times
  as long costs a model anything. The tool arm against it differs in
  several things that cannot be told apart, four above all: it chooses
  what to look up, it has the two look-ups the block leaves out, it may
  write a line before each call, and its tool is described with a sentence
  on what the figures are for, which this arm's paragraph leaves out. At
  any per-round limit short of the vocabulary's size (the plan starts from
  five look-ups) it also sees fewer of the marginal figures than this arm,
  which has every line every round — so the tool arm coming out below it
  is a possible outcome, and the two coming out level may be gains and
  losses cancelling.
  **Manifest version 6.** `arms` gains the `llm_summary` key, so the
  version is raised; versions 3, 4 and 5 are still read, each by its own
  key set and written back as it was read (tests pin the digests of all
  three). A manifest names at most one of `llm`, `llm_tools` and
  `llm_summary`, and the refusal now says which it named.

- **Discovery Lab: an arm that picks by training score with no model, the
  tool arm's control** (tools plan T5). If the tool-using model arm beats
  the blind one, that could be the model reasoning or merely the sight of
  training-window figures; this arm has the sight and none of the
  reasoning. Named by a manifest's new `arms.train_pick`
  (`{"search_seeds", "backtests"}`), it is searched after Grid and before
  any model arm: each round it draws `backtests` rules from the candidate
  pool without replacement (a permutation from the world's id and the
  search seed, on a stream of its own), scores each on the training window
  with the tool arm's own `backtest_train` called as a function — no MCP
  server, no provider — and proposes the best. Every rule drawn leaves the
  pool, proposed or not. The ranking was fixed before any tool-arm result
  was read (2026-11-24): rules that traded and were not ruined first, by
  training net Sharpe; then rules that made no trade in training (which
  says nothing of them — they may trade in validation, the window the
  promote gate reads); ruined rules last, with no ratio of theirs read;
  the first drawn among equals. Scoring a
  rule files nothing and is not counted against the budget, as the tool
  arm's backtests are not. Its results are in `verdicts.json` with the
  other arms' and it gets a row of its own in `calibrate` and `report`,
  which says after the answers and rules it counts how many rules each
  answer was picked among (the rules a row counts are the ones proposed);
  it writes no record of its own. Beside `arms.llm_tools` its `backtests`
  must equal that arm's. What the arm is matched to the tool arm on is that
  number alone: it chooses from the pool, which in the worlds run so far
  holds the planted rule itself, where the model writes any rule of the
  language — so the tool arm beating it is strong evidence, and the tool
  arm not beating it is not evidence against the model.
  **Manifest version 5.** `arms` gains the `train_pick` key, so the
  version is raised; versions 3 and 4 are still read, each by its own key
  set and written back as it was read, so every run directory landed
  before keeps its name (tests pin the digests of both). As between 3 and
  4, worlds of different manifest versions are separate rows of a table.
  The records' own check that a pool arm runs out after exactly
  `pool_size` answers does not hold for this arm, which may draw several
  rules an answer: its pool is out after `ceil(pool_size / backtests)`
  answers, checked where the manifest is read beside the record.

- **Discovery Lab: the blind model arm's token use is recorded, so `report`
  can print its cost** (#433). The tool arm's row said what its searches
  spent; the blind model arm (`arms.llm`) had no figure, because it is
  asked through the research package's `ChatHypothesist`, which hands back
  text only. `search` now puts a counter around that arm's client for each
  replicate (`contrib/discovery/modeluse.py`; `ChatHypothesist` is not
  changed) and writes `model_use.json` beside `verdicts.json`: per
  replicate the model calls that came back and the input and output tokens
  the provider reported. It is counted by the tool arm's rule — a reply
  that came back and was text, a retried call once, a reply that was not
  text not at all, a call short of a count set apart — so the two rows are
  floors of the same kind, and `report` prints the tool arm's own tokens
  sentence on the blind arm's row, with an estimated cost under
  `--price-in`/`--price-out`. `verdicts.json` is unchanged, a world with
  no blind model arm writes no such file, and the manifest's version is
  not raised: a directory searched before this record existed is read as
  it was, and its row says how many searches have no record (`tokens not
  recorded for N search(es) of this row: no model_use.json beside their
  verdicts`) instead of printing nothing. A
  record that is not the verdicts' — another world, manifest or model, a
  replicate missing, a count of calls that is not the search's answers, a
  failed seam on one side only — is refused by name, and so is one found
  where the manifest names no blind model arm. `search` prints the
  record's path with the others, and searching such a world again needs
  `model_use.json` removed with them. If the counts of a search do not
  make a record — a defect on this side — the run is not stopped and no
  paid search is thrown away: the record is left unwritten, `search` prints
  `model use: not recorded` with the reason after the arms' and the
  oracle's lines (just before the records' paths, where no `model use:`
  path then appears), and the world then reads as one with no record. A token count above 10^12 is
  read as no count, for both model arms: one large enough stopped `report`
  on the cost. One pair of prices is still one model's and is put to
  every row that has counts; each row names its model. The note printed
  when prices priced nothing now reads "no row … holds a model arm's
  token counts".
- **Discovery Lab: the tool-using model arm runs in the benchmark (tools
  plan T4).** A manifest may now name `arms.llm_tools` — the model arm's
  five fields plus `lookups`, `backtests` (the two per-round limits) and
  `pack_version` — and `search` runs it after Random and Grid, each
  replicate in its own store with a look-ups server started as a child on
  the experiment that store holds. A manifest names one model arm at most
  (`llm` or `llm_tools`): the two are compared across two landings of one
  seed. **`manifest_version` is 4; version 3 is still read**, and is
  written back key for key as version 3, so the run directories landed
  before this change keep their names and their records still match (two
  digests the previous build gave are pinned by the suite). What a tool
  arm found is in `verdicts.json`, whose format is unchanged; what it
  spent is a new record beside it, `tool_use.json`
  (`contrib/discovery/tooluse.py`), built from each search's trace: per
  round the calls made, the backtests that returned a score, the model's
  mistakes and whether the round was answered without tools; per search
  the model calls and the tokens the provider reported. `report` prints
  two more lines under the tool arm's row from it, and an estimated cost
  when given `--price-in` and `--price-out` (US dollars a million tokens;
  prices are the operator's and are not in a manifest; no cache discount
  is assumed). The token counts are a floor and say so: a retried call is
  in them once and a reply that could not be read not at all. A round
  answered without tools stays in the row's rates and its share is
  printed beside them. **The two sides of the arm's seam end
  differently**: the model not answering is a failed seam as for any arm
  (recorded, counted apart, the run goes on); the look-ups' server not
  answering — it did not start, it died, a look-up timed out or the store
  could not answer it — stops `search` with **exit 3**, a code of its own
  so that a batch can stop on it and skip a world that is merely searched
  already (exit 1), records nothing, and keeps the staging directory —
  renamed `.search.kept-…`, the name being the mark that it was kept on
  purpose, since a rename succeeds on a disk too full for a note — with
  what the arm's search got to write in it (its server's stderr log, its
  trace once the arm was open) and a note, `kept-for-inquiry.txt`, saying
  why (with the traceback where the failure was an exception this process
  caught), and the `arms/` claim.
  `search`, `calibrate`, `score` and `report` then refuse that directory,
  pointing at the note, until the staging and the claim are both removed
  by hand — the staging alone, by its name, is enough to refuse it (the
  oracle's preview and `tools` read the landing only and do not ask). A
  finished search
  whose trace cannot be read back, or is not the search its ledger and
  manifest describe, stops the run the same way, the trace kept; so does
  an arm that cannot be opened once its server is up, and a trace that
  cannot be written mid-search. What a round is recorded as having spent
  is re-derived from that round's own trace lines and refused if the two
  disagree, and a table row holds its worlds to one pack digest. A
  `pack_version` that is not this build's, a missing `discovery-tools`
  install, a model that cannot be built and a client that will not be
  bound with this build's tools (it is bound once to find out) are
  refused by `generate` and by `search` before anything is landed or
  run. A version-3 world and a version-4 world are two rows of a table
  even under otherwise equal conditions: the version is part of a
  manifest's identity. No real model has used the tools yet; the first is
  the December trial.

- **Discovery Lab: a hypothesist that may look things up before it answers
  (tools plan T3).** `contrib/discovery/toolarm.py` is `ToolHypothesist`:
  inside one `propose()` the model is bound with the three training-window
  look-ups, calls them through the look-ups' server (T2, a process of its
  own, over MCP stdio), and the text of its last message is the round's
  answer — so `search()` is unchanged and files the answer as it files any
  other. Not yet wired into `bench.py` (T4): no command runs it, and it has
  only ever been driven by a scripted model. The model is the research
  package's own `ChatHypothesist`, bound through its client's `bind_tools`;
  the module imports no model library — a reply is read by attribute and a
  tool's result goes back as a plain role-keyed `dict` — and
  `contrib/tests/test_toolarm_wire.py` holds those shapes against
  langchain itself. What a model reads beyond the two prompts is one
  versioned pack (`Pack`, `PACK_VERSION`, a digest pinned by the suite):
  the tools as the server lists them, a paragraph appended to the system
  prompt, and the few sentences the arm can say. The paragraph states
  facts and gives no advice: the tools read the training bars, the
  validation bars stay hidden from the model and from every tool, the
  limits, that a line is to be written before each call. Before a model
  is asked anything, the server is checked to be the one this build's
  wording is pinned against and to list exactly this build's tools, so
  the pack a model reads is this build's, which the suite pins. Limits are counted by the arm
  (`Limits`, five calls a round of which two backtests that return a
  score, the plan's starting point): every call counts until none is
  left, a refused one included; a backtest the parser refuses counts as a call and not as a
  backtest; the result of each call that counts ends with a line saying
  what is left; a call
  past the limit, and a backtest past its own, are not run and say so; a
  model that calls again after being told is asked once more with no
  tools, in a fresh conversation that lists what the server answered this
  round as text, and a reply to THAT which still asks for a tool is no
  answer. A mistake of the model's comes back marked as an error: the
  parser's own sentence when the server refused it, a fixed sentence when
  the call could not be sent at all (arguments the client could not
  parse, that are no JSON object or do not survive a round trip through
  JSON, nested past 32 levels or longer than 8,000 characters as written
  — the loop's own bound on an answer — or a tool name past 64
  characters);
  those bounds are in the pack. A message with calls in it that cannot be
  sent BACK — half a surrogate pair anywhere in it, or a `NaN` or an
  infinity in a call — ends the
  round's tool use at once and the rule is asked for without tools: put
  back into the conversation, the provider's client cannot encode the
  next request (measured with the repo's client), and a slip of the
  model's would end the search as a model that did not answer. The server not starting, dying,
  timing out, answering with a protocol error or in a shape the arm does
  not read is a `ToolServerError` — a `HypothesistError`, so the search
  stops and no round is spent — and the arm asks nothing more of that
  server. The model not answering is a `HypothesistError` too. Each
  search writes a `trace.jsonl` (`TRACE_VERSION`, `TRACE_KEYS`, checked a
  line at a time): the pack once, then every model call (its text between
  calls, its token counts), every tool call (arguments, result, whether
  it was refused, whether it met a limit; the call a search ended on
  included) and each answer. Neither prompt is written to it, nor any
  instant, nor the sentence of a failure; a model's own words are kept as
  written, up to 2,000 characters a line, and may repeat a figure its
  prompt showed it. A refusal to start is a `ToolArmError`, before any
  server is started where it can be: limits that are not limits, a client
  that takes no tools, a trace or a log file that exists (neither is
  written over) or whose directory does not, a child given no file for
  its stderr. Timeouts: 180 s to connect (the SDK adds a fixed 10 s probe
  of its own before the handshake the arm's timeout bounds), 60 s a
  look-up.
- **Discovery Lab: the training-window look-ups served over MCP (tools
  plan T2).** `contrib/discovery/tools_server.py` is a stdio MCP server
  around the three look-ups of T1, so that a tool-using arm (T3, the
  entry above) asks a process of its own instead of calling functions in the
  one that runs the search. The server is started with five things and no
  sixth — a store's path, a coin, the experiment's whole split, its costs
  and its indicator window (`ServerParams`, which writes and reads its own
  command line) — reads the store no further than the last training bar,
  and is handed no manifest and imports no module that reads one. It
  computes every feature of the vocabulary before it answers its first
  request (passing over only a feature whose whole series the store
  lacks), so the first look-up costs what the hundredth does (measured on
  a 5,000-bar development world: 23 s from start to connected through the
  `tools` command, then 17–140 ms a call). What it advertises
  (`tool_specs()`) is generated from the research package's tables: the
  feature names, operators, sides, regime labels and bounds of the schemas
  are the vocabulary's and the parser's own; a rule is advertised as an
  object and no more. Each description shows one call and says what every
  field of the answer means, and stops there — it says what a figure is
  and which tool to reach for, not what to conclude; the examples read
  the RSI alone, away from what a world plants. No schema uses `$ref`.
  The descriptions and schemas carry a version
  (`TOOLS_VERSION`, reported as the server's), and the suite pins a digest
  of them beside it. The SDK's low-level `Server` is used because it
  advertises a schema and applies none: arguments reach the look-ups as
  sent, so a mistake is refused in the parser's own sentence and an
  unknown key is refused, not dropped. A call ends one of four ways: an
  answer (the look-up's `dict`, as text and as structured content); a
  refusal, as a tool result marked as an error; or, when the stored
  history cannot answer, a protocol error with a fixed sentence — the
  research package's own names calendar instants and goes to the server's
  stderr only; or, on any other exception, a protocol error with a second
  fixed sentence, raised by the server itself because the SDK hands a
  client that opened with the older handshake the exception's text. An
  interrupt stops a serving server at once (exit 130): the SDK reads
  stdin on a thread a `KeyboardInterrupt` cannot reach.
  `python -m contrib.discovery tools --run DIR` serves a
  landed world by hand: it reads the manifest for those five things,
  copies the artifact to a temp directory and runs the server as a child
  on the copy; development seeds only. The MCP SDK is a new optional
  install, `pip install -e ".[discovery-tools]"` (`mcp>=2.3,<3`, with
  `anyio` and `jsonschema` named beside it), imported
  only where a server is built. CI runs the discovery suite in a job of
  its own (`discovery tests (py3.12)`): the SDK's requirements do not
  resolve beside the dashboard's starlette pin, and the suite, which
  starts the server as a real stdio child, imports the SDK without a skip.
- **Discovery Lab: three look-ups over the training window, as pure
  functions (tools plan T1).** The model arm of 2026-11-10 climbed the
  validation score, in pure-noise worlds too; the next experiment asks
  whether a model that can look at the TRAINING window before it proposes
  does better. This is the looking, and nothing else at this step: the MCP
  server and the tool-using hypothesist are the two entries above (T2,
  T3), and nothing is wired into the benchmark's commands yet (T4).
  `contrib/discovery/research_tools.py` holds a `TrainView` — a frame read
  no further than the last training bar (`until_ms` = the window's end
  minus one), built from the experiment's whole split so that the
  training window is read off it rather than named by the caller; at
  construction the view refuses a frame holding any later bar or daily
  bar, or a funding settlement past the one due at the last close, and
  holds the history to the grid a measurement requires — and three
  functions over it: `feature_stats` (how many training bars a feature
  has a value at, its minimum, maximum and five quantiles, or the bars
  per regime label, every label listed), `conditional_returns` (what the
  close did over the N bars after a list of conditions held, beside what
  it did over every N bars whatever the conditions said) and
  `backtest_train` (a whole rule's training figures: the research
  package's own `evaluate_segment`, filed nowhere and counted against no
  budget). `call(view, tool, arguments)` is the JSON layer: every argument
  required, no other accepted, figures rounded to six significant digits;
  the records `feature_stats` and `conditional_returns` return are exact
  and check their own figures at construction. A rule is read by
  `parse_spec`, a list of conditions
  and a feature name by the parser's own readers, and a refusal carries
  the parser's sentence unchanged, so a look-up accepts nothing a
  proposal could not say (it is narrower in one place: a bare list has no
  `params` block, so a `{"param": ...}` threshold is refused). A feature
  with no value at the first training bar is refused by all three with
  the evaluator's error — the evaluator does not measure a rule reading
  it there — rather than answered from whatever stretch of the window
  the feature happens to cover.
  `conditional_returns` computes its mean, deviation and t-statistic on
  NON-OVERLAPPING samples only — the bars the conditions hold at, taken
  in order, each at least N bars after the one before and with its whole
  horizon inside the training window — because forward returns of
  neighbouring bars share all but one bar, and a t-statistic over them is
  the inflated number a model would climb. Samples that differ by float
  rounding alone are given no t-statistic.
  The module imports nothing of the manifest, so the world's kind and what is
  planted have no path into an answer. Two public readers were added to
  `contrib/autoresearch` for this, each a wrapper over code that was
  already there and neither changing what any existing caller gets:
  `dsl.parse_conditions` (a bare list of conditions, read by the reader
  `parse_spec` uses for its own lists) and `evaluator.condition_bars`
  (whether a list holds at each bar of a frame, through the scored loop's
  own reader — the private `_Reader` is now a spec-reading subclass of the
  condition-reading half it shares with this).
- **Discovery Lab: a planted world whose price as a whole does not drift
  (`conditional-v2`).** A conditional-v1 world whose rule enters one side
  adds its effect on that side only, so the whole price drifts by `beta`
  times the share of bars the planted rule holds, and a position held on
  every bar earns that without reading the rule. Measured on the ten
  `easy` development worlds
  of the model arm's dev batch on 2026-11-11: always-long scored a mean
  validation net Sharpe of 3.58 and cleared the 3.70 promote threshold on
  seven of them. The new kind declares `world.price.drift` against the
  planted side, sized to `beta` times the held share, so the held bars
  carry `beta + drift` and every other bar `drift`. The generator refuses
  a v2 world whose rule enters both sides, or whose drift is zero, on the
  plant's own side, or not smaller than `beta`, or which — once the seed's
  own held share is known — leaves the price drifting no less than the
  plant alone gave it; a drift on either v1 kind is refused as before, and
  now by the history type as well as by `generate`. For every planted
  world, v1 included, `generate` prints an `unconditional drift:` line
  (`WorldHistory.unconditional_drift`, signed towards long): the mean
  per-bar drift a long position held throughout earns, which on a v2
  world is what the declared offset leaves for that seed's own share.
  What the offset does not remove is the plant's mirror — a position
  against the plant on exactly the bars it does not hold earns the same
  total — which takes reading the rule to hold; the README records it and
  the probes tried against it.
  The offset is a declared constant rather than the path's own share so
  that a shorter world stays a prefix of a longer one. `generator_version`
  stays `"1"`: no manifest an earlier build accepted makes a different
  world. Existing worlds, records and reports are untouched; v2 worlds
  sit on their own `calibrate`/`report` rows (the kind is a row key).
  Sizing `beta` and the drift for v2 on development seeds is a separate
  step and is not part of this change. Known limits, recorded rather
  than fixed here: the residual drift is printed by `generate` and not
  recorded in any landed file; it is one mean over all decision bars, not
  per window; the history type holds the manifest's declared drift but
  does not lay the bars again to show they carry it; and no test in the
  suite takes a v2 world past `generate` (the full CLI path was run by
  hand in review).
- **Discovery Lab PR 6 (experiment B): whether the research section reaches
  the decision, as a replay.** Four variants under
  `contrib/replay/variants/` that differ only in `extra_context`
  (`research-none`, `research-neutral`, `research-long`, `research-short`:
  nothing, a neutral text of the section's shape and length, and the
  section as paper-BTC-7 rendered it saying long or short), to be put to
  the runs whose prompts never carried the section (paper-BTC-3, -4, -5).
  `python -m contrib.replay effect --replay-db PATH --run-id ... --variant NAME [--variant
  NAME ...] --against NAME` then compares stored answers question by
  question: how many answers mention the section, which way the model's
  reading and the executed one moved (as signed exposure, with an exact
  sign test), the mean shift per question with a 90% circular
  block-bootstrap interval, and the same yardstick between two repeats of
  one variant as the noise the shift is read against. It names anything
  else the two variants differ in (and then gives no verdict). Reads only, scores no later price (no
  `model_cutoff` needed), never reads the holdout, refuses graph variants.
  Its last line is a verdict against a bar fixed before any answer was
  bought: the extra context "moves the decision" only when the interval of
  the per-question shift does not hold 0 and the shift is larger than the
  spread between two repeats of either variant; it is withheld when under
  80% of the question-repeats asked carry a readable claim from both, so a
  section that breaks the answer does not read as one that changed nothing.
  The experiment's conclusion
  is read off one comparison, long against short, and the neutral arm is
  asked first, against no extra context, before the other two are bought.
  Nothing is asked by this change; the experiment is a separate, paid run.
- **Discovery Lab PR 5: the model arm.** A manifest that names `arms.llm`
  now runs it: `search` runs the Random and Grid arms and then each model
  replicate in its own store (`arms/llm/replicate-<k>.sqlite`), through
  autoresearch's own `ChatHypothesist` and `search()`, under the same
  split, costs, penalty and budget. It runs last, since it is the one arm
  that costs money. The model may answer outside the candidate pool, so the
  pool's bounds hold only for the Random and Grid arms; a failed seam is
  counted apart, as the calibration counts it. Three-arm comparisons use
  one world in two directories: the Random and Grid arms run on every
  world from a manifest with `arms.llm` null, and the model's subset is
  landed again from a manifest that names it, which is a separate set of
  conditions and so its own row in `calibrate` and `report`. A manifest
  naming a subset that does not include its own world is refused.
- **Discovery Lab PR 4: the scorer, and whether the rule an arm chose is
  the rule that was planted.** `python -m contrib.discovery score --run
  DIR` reads a searched world's records and writes `scores.json`: on the
  holdout, each selected rule's direction agreement with the planted
  rule, bar by bar over the bars at least one of the two holds a position
  (the main reading; undefined when neither held anything), its
  structural distance from the planted rule (reported, never judged on),
  and its holdout net Sharpe beside the planted rule's. A rule is
  recovered at agreement of at least `scoring.recovery.theta_behavior`
  with a positive holdout Sharpe on an unruined run when the manifest
  requires one; an arm
  that selected nothing and an undefined agreement stay in the
  denominator, and on a null world a selection is a false call. Positions
  are expanded from the holdout's trades, an ordinary exit's bar not held
  and a window-end flatten's or a ruin's bar held. The holdout is re-read
  only to get the trades, and has to reproduce the figures already on
  record or the score is refused; re-scoring writes the same bytes.
  `report --root DIR` puts every scored world in one table per arm and
  set of conditions (recovery, false calls, the oracle's pass rate and
  the recovery where it had room, with the failures in the denominator),
  and on development seeds the recoveries at a range of thresholds, to
  choose `theta_behavior` from. It opens no store, and on a test seed
  keeps everything read from the holdout sealed unless given `--unseal`.
  The manifest is
  version 3: `generate` writes the landed `world.sqlite`'s SHA-256 into
  it, and every verb that copies the artifact checks it first, since a
  null twin's artifact copied into the conditional world's directory
  passes every check of its shape. `oracle.json` is version 2: the gate's
  blockers are named predicates derived from the validation figures
  rather than sentences. A hand-built `Candidate` is held to the rule the
  grids are read under: a label only on a categorical feature.
- **Discovery Lab PR 3: the Random and Grid arms, the final verdicts on
  disk, the oracle's room over the gate, and three commands.** A landed
  world (PR 2) can now be searched: `python -m contrib.discovery search
  --run DIR` takes the manifest's candidate pool (written where the
  manifest is read, `SearchSpace.candidates`: templates crossed with their
  threshold grids, each candidate parsed by the research package's own
  parser, repeats dropped by `spec_hash`, the gate under `filters`, one
  fixed sizing — a manifest whose pool the language refuses lands
  nothing), copies the artifact into one store per arm
  (`arms/random/replicate-<seed>.sqlite`,
  `arms/grid/replicate-0.sqlite`), runs each through autoresearch's own
  `search()` with the manifest's budget — Random proposes a permutation
  drawn from the world's id and the search seed, Grid the pool in its
  numbered order, both without replacement and both raising a
  `HypothesistError` with their own `exhausted` flag when the pool runs
  out — snapshots and judges each arm before any promotion, promotes the
  selected trial through autoresearch's own `promote` for its holdout
  figure, and only then reads the oracle: the planted rule's holdout and
  the whole pool's validation figures, on the grid arm's store, filed
  nowhere (`bench.py`; `verdicts.json` and `oracle.json`, staged and
  moved into place at the end; an interrupt before the records are in
  discards the run, one after keeps the stores not yet moved; a world is
  searched once; a manifest that is not the one its directory was landed
  for is refused; test-seed worlds keep
  their holdout figures off the console). `generate` fills
  `search_space.pool_size` into the landed manifest, which is not written
  again. `oracle --run DIR` previews the planted rule's train and
  validation figures against `threshold(max_trials)` on a throw-away copy
  — development seeds only, as the protocol says — and `calibrate --root
  DIR` tallies every searched world by kind, null definition, seed set,
  set of conditions (a digest of the manifest with `world_seed` set aside,
  printed on each row, so two calibrations under one root are two rows)
  and arm (the null false-call
  rate under the null definition named, the non-empty-verdict rate on
  conditional worlds; an arm whose seam failed is counted beside the rate,
  not in it). `manifest_version` is 2: `search_space.candidate_order` is
  now the enum `templates_then_grid`, the one order the runner walks.
  Both records carry the digest of the manifest they were written under
  (the run directory's own name) and `calibrate` holds them to it, so the
  null twin of a seed — same id, same pool — cannot be filed under the
  other kind. The hand-over to PR 4 is in the local plan.

### Changed

- **The December 2026 Discovery Lab batch and the multi-model comparison
  were not run.** The project was wrapped up in December 2026, and the
  documents now say so. `README.md` carries a status line, puts the
  Hyperliquid service in the past tense, drops "So far" from its
  opening, and says the run that would have tested MCP queries was not
  carried out. `contrib/README.md` opens with a status line, and its
  discovery row says neither batch was run and notes the one unscored
  pilot. In `contrib/discovery/README.md` the status section (「現況」)
  says neither batch was run and records the one pilot of the tool arm
  (2026-12-03, a separate pilot world, usage and cost only, not scored);
  the tool-arm (T3) and summary-arm (T6) sections record the pilot and
  what was left unsettled. The two rule sections, written in November
  2026 ahead of those batches, are unchanged. Earlier entries under this
  heading that speak of the December batch, its pilot, or the multi-model
  comparison as still ahead were written before the wrap-up and are left
  as written.

- **The front page is this repository's own.** `README.md` used to be the
  upstream engine's README with sections added to it, so a visitor read
  about Tauric Research's framework and nothing of what was built on it.
  It now says what the repository is: an LLM trader run on paper and the
  tools that check it, with the four results that came out of that, each
  with its number and its source — the promotion threshold's false calls
  on pure noise (60–78%, then 0 of 40), the benchmark's always-long
  shortcut (7 of 10, then 0 of 40), the scorecard's first acceptance run
  that a fixed answer outscored (+0.076 against +0.065), and the blind
  model arm's 0 of 14. The README gives each result a short paragraph
  naming its package, maps the architecture diagram to package docs, and
  summarizes how the project uses AI, including MCP tools for the
  rule-search benchmark. It also credits the upstream engine, summarizes
  the Claude Code workflow, and gives four commands that run without a
  key. Two figures, one for the noise calibration and one for the
  scorecard, are drawn by
  `docs/figures/make_figures.py` (standard library only) from numbers the
  package documents state; a number changes there first. The
  banner under the title, `docs/figures/banner.jpg`, is a static image the
  script does not draw. The engine's
  README moved to `docs/UPSTREAM_README.md` with its asset and changelog
  links repointed, and the two tests that pin a default and a threshold in
  its prose (`test_cli_config_precedence`, `test_deribit`) read it there.

- **CI's required jobs install under committed constraints files** (#442).
  Each job used to install whatever its index offered that day inside
  `pyproject.toml`'s ranges, so a release upstream could turn every open pull
  request red at once, on a commit that had changed nothing (2026-11-20:
  `langchain-openai` 1.8.3 to 1.8.5 on Python 3.11 to 3.13, while 3.10
  resolved 1.7.4 and stayed green). `.github/constraints/` now holds one list
  of pinned versions per Python of the test matrix, resolved for Linux by
  `uv pip compile` from everything a job installs under them, and every
  `pip install` line of a required job but two (below) takes its Python's
  list with `-c`. `ruff` in the lint job is installed at the pinned version
  too; it was `>=0.15`. So is the type-check job's mypy, with the five
  packages it requires, which that job used to take at the newest: its
  exact version moved from the workflow line to `.github/constraints/ci.in`.
  The lists are regenerated on demand, by running
  `python .github/constraints/compile.py`; nothing is scheduled. With no
  option a version a list already holds is kept wherever it still fits, so a run after a dependency was added writes
  that and nothing else; `--upgrade-package NAME` moves one package and
  `--upgrade` all of them. A new job, `tests, latest deps` on Python 3.10
  and 3.13, installs without a list as before, runs the root suite, and
  then prints which packages it got at another version
  (`.github/constraints/drift.py`): it is not a required check, so red
  there says upstream moved and blocks no merge.
  `tests/test_ci_constraints.py` reads the workflow and the lists and fails
  on an install line added without `-c`, a source or an extra the lists
  were not resolved from, a declared dependency no list pins or pins
  outside its range, a job renamed or added, and the known edits that let a
  required check pass without running or stop reporting (`if:`,
  `continue-on-error`, `needs:`, a trigger filter, another runner, another
  action, among others; the README lists them). One list serves every job
  of its Python, so a package one job needs can hold back another job's:
  `websockets` is
  at 15.0.1 everywhere because uniswap_v3's `web3<8` requires it, where the
  root install alone resolves 17.4 (16.1.1 on Python 3.10), and the
  clean-install job gets
  `python-dateutil` 2.9 where a bare install resolves 4.0 — that job now
  tests the bare install at the pinned versions, and nothing tests it at
  today's. Not constrained: `pip` itself (its own upgrade line) and the
  dashboard's hash-checked pins, which are the two lines without `-c`, and
  the runner image and the build's setuptools. Versions only, no hashes.
  Used by CI alone: no
  local or server install reads these files, and no dependency range in
  `pyproject.toml` changed. `.github/constraints/README.md` has the table of
  which job uses which list and what to do when the new job is red.
- **Breaking: autoresearch's default promote threshold is now
  `2.0 + 0.5·ln(n)`, up from `1.0 + 0.25·ln(n)`.** On Discovery Lab's
  synthetic noise worlds, the old default promoted a rule in 60% of
  30-trial random searches with a 1000-bar validation window and 78% with
  a 400-bar one, so a promotion under it said little; the new values are
  the ones that benchmark calibrated (1000-bar validation). The threshold
  is pinned per coin by the first experiment, so a store whose coins were
  pinned under the old values keeps them, and a new experiment on such a
  coin is refused, naming the pinned values, unless it passes
  `--sharpe-base 1.0 --penalty-k 0.25` (the CLI prints these flags), or
  uses a new store. At a 400-bar validation window the new default still
  promoted on noise in 20% of searches. The research signal's confidence
  edges stay `(1.5, 2.5)`, so a signal from a store pinned under the old
  values reads as it did; a rule promoted under the new default clears 2.0
  and so reads "medium" or "strong". The replay gate's §5 bar used the
  same default and now pins `1.0 + 0.25·ln(n)` instead, so it does not
  move: the calibration measured 30-trial rule searches, not a variant
  compared over about a hundred questions.

### Fixed

- **A failed FRED or Alpha Vantage request no longer writes the API key to
  the log** (#449). Both vendors take the key as a query parameter, and
  `requests` quotes the whole URL in the message of a transport failure and
  of the `HTTPError` that `raise_for_status()` builds. The router logs an
  untyped vendor failure with its message and traceback, so the key went
  into the log whenever FRED could not be reached or answered a 4xx other
  than 400 — a 429 throttle included. Measured with a placeholder key
  against an address nothing listens on, and against faked 403, 429 and 404
  answers: the key was in the WARNING line each time, and not in the
  sentinel the model reads, which #171 had already limited to a class name
  or a status. Alpha Vantage's request is written the same way; and its
  quota notice names the key it was sent ("We have detected your API key as
  …"), which the typed error quoted in full — text the sentinel does show
  the model. The request, the status check and the vendor's own reason now
  leave each boundary with the key replaced by `[redacted]`
  (`keeping_secret_out`, a `with` block, and `without_secret`, in
  `tradingagents/dataflows/failures.py`): the error is the one that was
  raised, with its class, its status and its traceback, so the router's
  verdict and the sentinel's words are unchanged, and the rest of the URL —
  path, series, dates — is still in the log. Its request and all of its
  response but the status are dropped, since both hold the URL. The errors
  chained beneath it are kept, each with the key taken out of what it says:
  a traceback prints them, and `contrib/uniswap_v3`'s judge tells a failure
  that may pass from a permanent one by the urllib3 error under a
  `requests` one. Alpha Vantage's data is served as it
  came: only a notice quoted in an error loses the key, because a short key
  (the public `demo`) is a word a headline can contain. A test declares
  every `dataflows` module that reads a credential from the environment and
  whether it sends it in the query or a header, and fails when one is added
  undeclared or a query-credential module sends a request or checks a
  status outside the block. A log written
  before this change may still hold a key:
  `journalctl | grep -E "api_?key=" | grep -vc "\[redacted\]"` counts the
  lines that hold one in a URL, and `journalctl | grep -c "your API key as"`
  those that quote Alpha Vantage's notice — in the journal as it stands;
  neither can see a copy of the log taken earlier. If the count is not zero, or simply to be sure, issue
  a new key: both vendors' are free. Not covered: with the root logger at
  DEBUG, urllib3 logs
  the request line of every request, query included, whether or not it
  fails. No entry point here sets DEBUG (each sets INFO or WARNING), so
  this needs someone to turn it on by hand; do not, on a machine whose log
  is read elsewhere.

- **A lone surrogate in text a graph passes on no longer stops the next
  model call** (#441). A model's reply can hold half of a UTF-16 pair (its
  provider's JSON carried half an escaped pair and the client decoded it),
  and so can a tool's result or text fetched from a vendor. A later node
  puts that text into its prompt, and the request for it could not be
  built: the OpenAI SDK raised `UnicodeEncodeError` before anything was
  sent. Measured with the repository's own client over a fake transport:
  `backtest --ask` tried the question three times, asking and paying for
  the earlier node each time, and stopped with exit 1, again on every
  resume; a `uniswap_v3` `verdict` visit failed "for good" with no verdict
  for that token and bar, and the next visit paid for the same analysts
  again; a perp paper cycle ran its three tries to `api_failed` and
  registered no plan. A retry could succeed when the model, asked again,
  wrote clean text; not when the character came from a tool or a vendor,
  whose text is the same on every try. Every client's `invoke` now passes
  what it is about to send through `sendable`
  (`tradingagents/llm_clients/base_client.py`): each such character becomes
  U+FFFD, one for one, in the request only — in a message's text, a tool
  call's arguments, a tool's result, a prompt value — and one WARNING says
  how many. The count is of the input a request is built from, the fields
  of a message a client does not send included, and each request that
  quotes a text the graph keeps counts it again; the line names no node,
  and of the three callers only the perp daemon configures logging, so the
  other two print it bare (both RUNBOOKs' tables of log lines have it). A
  request holding none is passed on as the same object, so no clean prompt
  changes by a byte: this is no prompt segmentation point, and
  `PROMPT_VERSION` and the schema are unchanged. The graph's state is not
  touched, so what is stored still goes through the write-time replacement
  of #427 to #429, and their counts still count; upstream's own state log
  (`full_states_log_<date>.json`) is written with escapes and so keeps the
  character, the one stored copy that does. One writer those did not cover:
  the perp sidecars. The reports sidecar (`<payload>.reports.json`) was
  already left unwritten when a final decision held the character (logged,
  the decision unaffected), and any report can bring one now that such a
  cycle completes; `write_sidecar` replaces at the write, as the store
  does, and warns, naming the file (`contrib/core/digest.py` gained
  `json_text`, the text `json_bytes` encodes, for it to read first). Only
  the OpenAI-compatible client was driven end to end, which is the
  one the three callers above use; for the Anthropic, Google, Azure and
  Bedrock clients what is pinned is that their input goes through
  `sendable`, not that their SDKs raised before. Not covered, and left as
  they were: `stream`, `ainvoke` and `astream` on these chat classes, which
  no caller here uses; a tool run with an argument a model wrote such a
  character into, which is handed the argument as written (not shown to
  happen, nor what the tool then does); the perp payload file, which is
  written before any model is asked, so context text holding such a
  character still fails that cycle with no request made (not shown that a
  vendor's text can bring one there); and two writers of upstream's that
  none of this fork's three callers reaches, which still raise on such
  text — the interactive CLI's message log and report files (`cli/main.py`)
  and the engine memory log (`TradingMemoryLog.store_decision`: off in the
  perp bridge and in the uniswap judge, not used by replay). The files under
  `tradingagents/llm_clients/` are upstream's: the next upstream sync has
  six more to merge. Not deployed.
- **A judge's words that cannot be written as UTF-8 no longer end a
  `uniswap_v3` verdict visit** (#429). A lone surrogate (half of a UTF-16
  pair; a provider's JSON carrying half an escaped pair is enough) in the
  decision, in any report or in the line that says why news was missing
  raised `UnicodeEncodeError` at the digest or at the sidecar's dump: a
  traceback, exit 1, that token not recorded, and the next visit asking
  (and paying) again; in the schedule the AI run's chain stopped there.
  The answer is now made storable once, before anything is digested or
  written (`agent/record.storable_answer`): each such character becomes
  U+FFFD, the sidecar's `decision`, its `decision_digest` and the row's
  digest are of the same words, and `verdict` logs a WARNING saying how
  many. The reason kept when a judge declines (`judge_declines.reason`)
  is replaced where the store binds it; that write had turned "try again
  later" (exit 3) into a traceback. The helper is the package's own
  (`domain/text.py`): it imports no other contrib package. A sidecar that
  could be written before is byte for byte what it was — which is why the
  text is replaced rather than dumped with `ensure_ascii=True`, which
  would also not have got past the digest. With the real graph this
  reached the final decision only when it was written: every other report
  is read by a later node first, and a lone surrogate there stopped that
  node's request from being built, which failed the visit (#441, the entry
  above: every report can get this far now). The decline and the
  news line were reproduced with a scripted judge; whether a real
  provider's or vendor's words can carry one that far was not shown. Not
  deployed.
- **Text SQLite cannot take no longer ends a replay** (#428). The same
  character in a direction probe's reply, in the sentence that says why a
  reply was not read (which can hold it even when the reply is ASCII: it
  is built from JSON keys after they are decoded), in a provider's refusal
  or in the model name it reported raised from inside the store's write:
  the row was not stored (for an answer, one that had been paid for),
  and a resume asked the question again, stopping at the same place
  whenever what came back held one again. `replay.sqlite` now
  stores each as U+FFFD at its writes (`replay_store._storable`; the
  helper is borrowed from `contrib/core`). A decision's reply (`replay`,
  `backtest --ask`) was already replaced by the borrowed parse seam since
  #427, so those two no longer failed; they are now pinned by this
  package's own tests. The refusals were reproduced with a faked
  provider error: the OpenAI SDK escapes such a character in its own
  messages, so whether a real provider can produce one there was not
  shown. How many characters were replaced is not recorded. The progress
  and error lines `replay`, `replay --probe` and `backtest --ask` print to
  stderr now escape such a character themselves rather than rely on the
  stream to.
- **A character the output encoding cannot carry no longer ends a research
  run** (#430). `print` raises when the stream's encoding has no bytes for
  a character and its error handler is one that raises, as `sys.stdout`'s
  is. On Windows an emoji does not do that on a console, where Python
  writes UTF-8 through the console API; it does with output redirected — a
  pipe, `> run.log`, a tool that captures the command — where `sys.stdout`
  is the ANSI code page (cp950 on the Windows machine this project is
  developed on) and a character outside it raises. The research
  loop prints each round as it lands, and a refusal quotes what the model
  wrote: with a scripted model answering a rule whose `family` was an
  emoji, the round was filed, the line reporting it raised, `main`
  answered that as an operator's mistake (exit 1), and the two rounds left
  were never asked; `research --dry-run` then failed the same way, because
  the refusal is in the next prompt. The `autoresearch` and `discovery`
  command lines now make their two standard streams able to print any
  text, first thing (`contrib/core/console.py`). A redirected stream is
  written as UTF-8, so a log holds the text itself — the prompt a
  `--dry-run` prints is the one the model receives — in the encoding
  Python writes already under a UTF-8 locale; and an error handler that can
  raise becomes `backslashreplace`, so what is still outside the encoding
  (under UTF-8, a lone surrogate) is written as its escape. A terminal
  keeps its own encoding, and so does a run with `PYTHONIOENCODING` set.
  Two costs. A reader that decodes a pipe as a legacy code page no longer
  reads non-ASCII from these two commands, where a reader expecting UTF-8
  used not to. Two were met on that Windows machine.
  `subprocess.run(..., text=True)`: a test of this repository that runs
  `report` in a child had to say `encoding="utf-8"`. And **Windows
  PowerShell 5.1**, which decodes what a command pipes or redirects (`|`,
  `>`, `$x = ...`) with `[Console]::OutputEncoding` (the OEM code page
  unless changed): a dash came out as `??` and a Chinese character as
  another one, where both read correctly before. Either of two lines puts
  that right — `[Console]::OutputEncoding = [Text.Encoding]::UTF8` in the
  session, or `$env:PYTHONIOENCODING = 'cp950'` (your code page) to have
  the old bytes back, with what they cannot carry escaped. Output shown on
  the console itself, not piped, is unaffected. And
  where the handler was `surrogateescape` — `sys.stdout` on Windows,
  console or redirected, and POSIX under the C locale — a byte that could
  not be decoded (on POSIX, in a file name say) used to be written back as
  that byte and is now written as an escape. The other command lines
  (replay, uniswap_v3, carry, hyperliquid_perp, dashboard, and discovery's
  own `tools_server` entry point) are not changed; whether they print text
  that can do this was not looked into, except for `tools_server`: it
  prints to `sys.stderr` only, whose handler escapes, and on Windows it
  goes on writing the ANSI code page there — into the `server.log` a search
  keeps of it too.
- **A rule that stakes next to nothing is refused by the parser instead of
  ending the search** (#432). `sizing.fraction` (and a vol target's
  `max_fraction`) had to be "above 0 and at most 1", so `1e-320` parsed.
  Measuring it, the notional survived the multiplications and the size —
  notional over a price of about four thousand or more — came out as 0.0;
  `Trade` refuses a size of
  zero with a `ValueError`, which is neither a parser refusal nor an
  `EvaluationError`, so nothing caught it. Handed to `search()` as a
  model's answer it ended the run with every later round unspent
  (reproduced: two rounds scripted, the second never asked); tried through
  discovery's `backtest_train` it was answered `the look-up failed`, which
  the benchmark counts as a tool-side failure and stops a paid world for
  (that half is the finding review's run, #431; it was not re-run here).
  Both shares now have a floor of 0.001, the same figure as the volatility
  target's, and the refusal is one sentence the model reads: `spec.sizing:
  fraction is a fraction of the account, at least 0.001 and at most 1, got
  1e-320`. In `search()` that costs a round; in `backtest_train` it is a
  `ToolRefusal`; one judgement, the parser's, serves both. Nothing changes
  for a share from 0.001 up. The floor is not a proof that a size cannot
  come out as 0.0: review built two frames above it that still do (a close
  jumping by 170 orders of magnitude under a vol target; about a hundred
  bars each losing 99.9%), and the evaluator is unchanged for them. **A
  trial already on a ledger with a smaller share is unreadable on this
  build**: the ledger re-parses what it stored and raises a `LedgerError`
  naming the row. Whatever reads all of that experiment's trials stops
  there — `research` (the prompt lists them) and the experiment's `report`
  — as does anything that reads that one row: its own `promote` or
  `report --trial`, and `signal` when it is the coin's latest promotion.
  A command that reads only another trial, and `evaluate`, still work
  (kept strict, as every other change to the rule language has been). 78
  research stores on this
  machine were read for such a row and the smallest share in any of them
  was 0.5; the server's live store was not read and is to be checked before
  the next deploy.
- **A decision whose prose holds half of an emoji no longer stops the paper
  trader** (#427). A model that writes half of an emoji's escaped pair in
  `rationale` or `key_risks` sends a reply that is plain ASCII and parses to
  a valid decision — and `json.loads` turns the escape into a character
  UTF-8 cannot write. The `ai_outputs` insert then raised
  `UnicodeEncodeError` after the plan was registered: the paper scheduler
  retried the write for ten polls and exited, and since the stored reply
  re-parses to the same decision, every restart cancelled the last plan,
  registered a new one and failed the same way (reproduced on a temporary
  store, across two restarts). A reply that held the character itself
  failed one step earlier, at the write that stores it for resume, with no
  plan registered. `parse_target_decision` now replaces each lone surrogate
  with U+FFFD — in the reply before anything reads it, and in `rationale`
  and `key_risks` after the parse — and otherwise takes the decision as it
  stands: its mode, side, margin and confidence were whole. The result
  carries how many were replaced (`ParsedDecision.replaced_surrogates`,
  counting only what the result holds), and a WARNING names the number where
  the answer is collected (`EngineRun.drive`) and where a restart resumes
  from its stored text, with the attempt (a resume counts only what the
  stored text still spells as an escape, so it can say fewer than the
  collection did, or nothing); the parser itself logs nothing,
  since the replay parses recorded answers through it. The store's schema
  and `PROMPT_VERSION` are unchanged, and text that can be written is
  untouched. Because the fix is in the parse, a run already stuck on such a
  row finishes that cycle on its next restart. The live driver resumes
  through the same parser and has a test of its own; its failure before the
  fix was read from the code, not run. Reviewing the fix turned up the same
  character reaching the store by another road: a provider's error message
  holding one raised out of the paper scheduler's first poll, with no
  ten-poll containment on that write. So the repository's encode seam
  (`_encode`: the inserts and the patch-style updates of the perp store, and
  now the two hand-written updates that bind free text — the funding
  backfill breadcrumb and a reconciliation case's stamp) stores a lone
  surrogate
  in any text as U+FFFD — silently, as that seam knows no attempt to name;
  the decision parser stays the one place the replacement is counted. An
  operator's own words are the exception, because the operator is there to
  retype them and an audit note that is partly U+FFFD attests to nothing:
  `safe-mode --stamp-case --action` and `safe-mode --release` (`--reason`,
  `--released-by`) refuse text holding one, by name and with nothing
  written, where the seam alone would have stamped the case or released
  the run and recorded U+FFFD. Two
  corners are left as they were, on purpose, because nothing reaches them
  today and both fail loudly rather than wrongly: a key or id holding the
  character is stored replaced while a lookup binds it as given, so the
  lookup raises (keys are built from run ids, coin symbols, instants and
  venue integers, and none is known to arrive holding one);
  and the live lane's recorder of a malformed fill would let that error out
  of the drain if a venue's trade id were a string holding one
  (Hyperliquid's are integers). The replacement itself lives in
  `contrib/core/surrogates.py`, for the packages that still have the same
  write to guard (#428, #429); `contrib/autoresearch` keeps the copy #425
  gave it. Not covered here: the reports sidecar is written from the
  engine's raw final state, so a reply that holds the character itself may
  still cost that cycle its `.reports.json` (the write is contained and
  logged; the decision is unaffected). That one is read from the code, not
  run, and is taken up with the sidecars of #428 and #429.
- **An answer holding a surrogate character costs the hypothesis loop one
  round instead of ending the run** (#425). A model that writes half of an
  emoji's escaped pair hands the loop a character UTF-8 cannot write, and
  sqlite cannot bind: the insert that records the answer raised
  `UnicodeEncodeError`, which `search()` does not catch, so the run stopped
  there with every later round unspent and no report. The blind-guess arm
  and the tool-using one (PR #424) both end in that write. The loop now
  files such an answer as the refusal the parser gives it (no rule has a
  place for a surrogate, so the parser refuses every one), stores each
  surrogate as U+FFFD (one for one, so the 8,000-character cap still bounds
  the row) and adds to the parser's reason how many there were; the next
  prompt carries both halves of that sentence like any other refusal. An
  over-long answer whose kept part holds one is still refused for its
  length, with the count added the same way. Text
  that can be written is untouched: the six characters of a spelled-out
  escape, a whole emoji, a U+FFFD the model wrote itself. Reviewing the fix
  turned up a second answer that ended a run the same way: a whole number
  of more than 4,300 digits, for which `json` raises the interpreter's
  plain `ValueError` rather than a decode error. `load_spec` now refuses it
  as a spec failure (`spec holds a whole number with too many digits to
  read`), for a hand-written spec as well.
- **The replay retries an OpenRouter routing error instead of recording the
  question as refused** (#415). When none of a model's upstream providers
  serves a call, OpenRouter answers with the last provider's status (a 400
  "Provider returned error") and lists the others under
  `metadata.previous_errors`; the replay read only the 400 and recorded the
  question as refused for its own sake. In the plan PR 3c walk that was one
  question of 552, whose three upstreams had all answered 429. `attempt` now
  treats a 4xx whose listed upstream errors are all a 408, 409, 429 or 5xx
  as worth another try, so `replay`, the direction probe and `backtest --ask`
  retry it after the usual pauses and stop by name (resumable, the message
  naming the upstream codes) if it still fails; a 4xx with no upstream
  errors listed, or with one upstream that refused the request itself, is
  still refused. On a graph walk this
  matters more than a later `--retry-failed` could fix: the refused
  question's held book is already carried into every later question's book.
- **A dotenv test no longer leaves its key in the process, and the uniswap
  judge's smoke test is opt-in** (#411). `load_dotenv_files` writes straight
  into `os.environ`, and `monkeypatch.delenv` of a name that was absent
  records nothing to undo, so among the tests under
  `contrib/hyperliquid_perp/tests/` that run the real loader (eight in
  `test_config.py`, two re-binding it in `cli/`) five left
  `OPENROUTER_API_KEY` (a made-up value) or `HL_ENTERPRISE_MARKER` set for
  the rest of the session; in a combined run the uniswap judge's
  smoke test, which skipped only without a key, then made a real request
  (401, no cost — but a real key in `.env` would have paid). The perp
  tests' conftest now restores the environment whole after every test
  (`mock.patch.dict(os.environ)`, autouse), and the smoke test also
  requires `UNISWAP_JUDGE_SMOKE=1`.
- **A Responses completion cut at its cap is read as truncated again on a
  newer langchain-openai** (#435). Somewhere after 1.8.3 — it is there in
  1.8.5 — the Responses API converter began filing a `finish_reason` that
  repeats the response's `status` (`completed`, `incomplete`, whatever word
  the API reports), with a `normalized_finish_reason` beside it. The reader in
  `tradingagents/llm_clients/completion_metadata.py` takes a filed
  `finish_reason` before the Responses pair (`status` +
  `incomplete_details.reason`), so on the native `openai` provider a capped
  completion read `incomplete` — not one of the truncated spellings, so the
  perp trader would have recorded the cycle as `invalid_output` rather than
  `truncated_output` — and a completed one read `completed` where it used
  to report no reason. It showed as one root test failing on Python 3.11 to
  3.13 the day 1.8.5 reached CI (3.10 still resolves 1.7.4), which blocked
  every pull request into `develop`. A `finish_reason` that only repeats
  the result's own `status` is now passed over, in whichever slot it sits,
  so the same build reads `max_output_tokens` / no reason on either side of
  that change; nothing is pinned. The Chat Completions, Anthropic, Gemini
  and Bedrock rows carry no `status` and are read as before. The cause was
  read from the 1.8.3 and 1.8.5 sources and from the CI failure; it was not
  reproduced on a local install of 1.8.5, so the new shape is pinned by a
  hand-built result and the installed converter's test covers whichever
  version CI resolves.

### Added

- **The uniswap_v3 judge probes the news input before asking, keeps a
  news-less answer once its patience is over, and records every "later"**
  (#408). Three days of the judge paying for a graph run and dropping
  the answer at every visit (#405) came from a policy that had only
  "later": an answer given without news was never recorded, and a bar
  whose news never came back was never rated. Now `verdict` builds the
  judge with `probe_news=True`: one `get_news` and one `get_global_news`
  through the engine's router — the two tools the graph's news analyst
  has — under the same watch `ask` keeps on the router's logger, say
  whether the news input answers, and inside
  `agent.news_patience_seconds` (two hours, or an hour less than a
  shorter `ask_within_seconds`; the last hourly visit inside the window,
  02:10 UTC under the defaults, is the last chance) a down vendor is
  "later" before any model call, with the router's line in the reason.
  The probe classes a failure as the graph's watch does: one that will
  not pass (a key not set, a vendor not configured) is "for good" from
  the first visit. Past the
  patience `ask_verdicts` asks with `accept_news_less=True` and a
  news-less answer is kept with `news_missing` set — on the `Answer`
  (with the router's line as `news_missing_reason`), in the sidecar
  (schema 2), in `verdicts.news_missing` (store schema +1) and on the
  `verdict` line (`without news`); a strategy reads the rating as any
  other. Every "later" is a row of the new `judge_declines` table — a
  row the store refuses is logged and the visit's outcome unchanged — and
  the status document (schema 2) carries `run.judge` for a paper run that
  reads verdicts, before its first decision too: the latest boundary's
  `expected` (traded tokens), `verdicts`, `news_missing`, `declined` and
  `last_decline`. The dashboard reads it as two conditions,
  `<uni line>:judge_declined` (`uniswap_judge_declines`, default 3, visits
  declined while a traded token is still unrated) and
  `<uni line>:news_missing`; both are states of the latest boundary, so
  they clear when the day rolls over, not on a recovery. Not changed: a
  judge built by hand or in tests does not probe; `coverage` counts a
  news-less verdict as seen (a split by `news_missing` in `report` is a
  follow-up, not an issue).

- **The research-loop benchmark's world generator and `generate` command**
  (discovery plan 2026-10-21, PR 2). `contrib/discovery/worlds.py` turns a
  manifest's seed into the three series a research store holds — 4h bars
  on a midnight-anchored grid closing a millisecond before the next open,
  the daily backdrop aggregated from the same path, hourly funding posted
  50 ms past the hour — as generator version `1`: Null-v1 is the stated
  martingale (`log P[t] = log P[t-1] + vol·Z − vol²/2`, the bar's high and
  low drawn exactly from the Brownian bridge between its ends, i.i.d.
  zero-mean funding from its own stream; a non-zero `price.drift` is refused
  as another kind of world, and so is a world whose last settlement, plus
  the funding walk's page, would pass the venue's time form), Conditional-v1 the same draws
  plus `beta` on every bar the planted rule holds a position on, which bars
  being the research package's own `replay_sides` over the pre-effect path
  (decide at close, fill next open, `max_bars`, reversal) — never the
  decision bar itself. The three streams are seeded from the opaque id, so
  the null and conditional worlds of one seed share every draw, and a
  shorter world is a prefix of a longer one (the generator's no-look-ahead,
  held as a prefix). `SyntheticHistory` serves a world through the
  `HistoryMarketData` port; `landing.py` lands it through the research
  package's own `backfill_candles`/`backfill_funding` and `verify` measures
  plan PR 2's acceptance list with that package's instruments (clean grid,
  `first_measurable_index` at or before the warm-up's end, the tail, the
  manifest's shares tiling exactly the decision bars via `Split.by_shares`
  — cut from the manifest, not `plan_experiment`, so every arm measures the
  same `count` bars); `experiment_for` binds a manifest into the experiment
  an arm's ledger creates. `python -m contrib.discovery generate --manifest
  <path> [--root <dir>]` writes `<root>/<world id>-<manifest digest>/`
  (`world.sqlite` and the canonical `manifest.json`): the directory is
  keyed by the manifest, since the id is a function of the seed alone and
  the null twin or the β bands of one seed share it; the landing is staged
  in a sibling directory and renamed into place only once verified, so
  nothing half-made is ever at the final path, and a manifest already
  landed is refused (the digest leaves `search_space.pool_size` out, so
  PR 3's backfill keeps the directory's name). A landed store must hold
  exactly the world's rows, with no funding hole; a conditional world whose
  rule holds nothing on the decision bars is refused as a null world filed
  under the wrong kind, and `generate` prints the plant's exposure. The
  example rule's thresholds were chosen so its gate binds (78 of 400
  decision bars). The example manifest's warm-up
  is 200 days (1,200 bars; the measured first measurable bar is about
  1,100, from `sma_1d_200`'s coverage). Known trade-offs: the planted
  rule's price-derived gate can sit a few bars differently on the final
  path than on the pre-effect path it was keyed to (a single pass, by
  definition; the oracle measures the final path); the ledger-level test
  suites keep their hand-written 400-bar history because the frame's
  indicator walk (≈1.3 ms a bar) is rebuilt every search round. `data/discovery/`
  is ignored.
- **An optional data input that stays down is counted, not just degraded**
  (#399). The router's sentinel is the right ending for one cycle — the
  analyst writes the section as absent and the cycle decides — and the
  wrong silence for forty of them: StockTwits answered the paper host a 403
  on 227 cycles in a row before anyone looked (#395). Now the router's
  `Optional <category> unavailable` WARNING (the `could not be retrieved`
  lane only — a category switched off by configuration is a choice, and
  the `NO_DATA_AVAILABLE` verdict is the vendor answering) carries the
  category as a record attribute (`interface.UNAVAILABLE_CATEGORY_ATTR`),
  the perp engine run collects those attributes for exactly its own
  duration (`integration/unavailable_inputs`, a handler on the router's
  logger, the logger's level held at WARNING meanwhile as the uniswap
  judge's news watch does — which now keys on the same attribute instead
  of the line's words), the parsed decision carries the sorted set
  (`ParsedDecision.unavailable_inputs`; `None` where no run recorded one: a
  cycle resumed from its stored text after a restart, the guardrail's own
  no-decision), the `ai_outputs` row keeps it (**schema v15**,
  `unavailable_inputs`: comma-joined names, the empty string when the run
  recorded none, NULL where none was recorded and on every row before v15;
  exported with the row), `status --json` carries it per recent cycle
  (**status document v2**, `cycles.recent[].verdict.unavailable_inputs`: a
  list, `[]`, or `null`), and the dashboard's new
  `input_unavailable:<category>` rule (threshold `input_unavailable_cycles`,
  default 6 decided cycles, the same `recent` window and load-time refusal
  as `guardrail_unknown`) raises one condition per category down on every
  one of the newest decided cycles, with its streak — `N+` when the streak
  fills every recorded cycle in the window, since the true length may be
  longer. `api_failed` cycles and unrecorded (`null`) verdicts neither count
  nor break a streak, so a restart cannot clear a feed that never came
  back; and a collector the router's logger would not feed at all
  (`logging.disable`, a disabled logger, a filter) records `null` and says
  so at ERROR, once per run while it lasts and where ERROR is still
  audible, rather than a quiet "none unavailable" every cycle. The deploy carrying this build upgrades the store to v15 on the
  daemon's first restart (RUNBOOK §4: back up, and ship it with the segment
  switch) and the dashboard exporter must move in the same batch, since it
  pins the status document version it reads. `validate` and the
  `/paper-review` weekly table do not print the per-category rate yet.
- **Global news comes from Google News search: a `google_news` vendor for
  `get_global_news`, every configured query represented, and the three
  global-news knobs settable from the perp `local.yaml`** (#394). The
  yfinance path behind the tool was a symbol finder, not a keyword search:
  `yf.Search` answers the stories of the tickers it fuzzy-matched, so
  `trade war` returned The Trade Desk, `exchange hack` the ICE exchange and
  `Federal Reserve rate decision` a rare-earth miner's earnings preview, and
  its loop broke as soon as the first query filled the limit, so the later
  queries — the geopolitical one among them — never ran at all; the
  2026-10-29 Binance theft (the largest in history) reached the news report
  through one Reddit post. `tradingagents/dataflows/google_news.py` GETs the
  public RSS search feed (`news.google.com/rss/search?q=<query>
  after:<start> before:<end>`, keyless; the date operators bound the search
  to the window itself, so a backtest's past as-of date is served from the
  archive rather than from "the last N days" — Google reads them as Pacific
  calendar days, so the request is padded a day each side and the client
  filter is the as-of bound) once per query, parses
  `<title>`/`<source>`/`<pubDate>` reading the body in chunks under a 5 MB
  cap, holds every item to the look-ahead-safe window
  (`date_window.in_window`, as the yfinance path does), interleaves the
  queries round-robin in feed order
  (Google's relevance ranking) up to `global_news_article_limit`, and
  renders one heading and one `Published:` line per headline (the feed's
  link is a ~250-character Google redirect the citation rule would drop, and
  its description is the title again). Failures take the router's taxonomy:
  an unreached vendor, a 5xx, a 401/403 refusing this client (the realistic
  failure from a datacenter address, #395) and a non-feed body are the
  outage type (the optional `news_data` category then ends in its sentinel),
  a 429 the latched rate-limit type; an outage on any one query is the
  verdict on the whole call. One empty feed is not a failure (Google serves
  an empty channel for no matches), so the quiet outcomes are logged: one
  INFO line per call with each query's fetched, undated and in-window
  counts, and a WARNING when a feed carried items without a title or a
  readable date, when some queries answered nothing while others did, when
  items were fetched and none fell inside the window, or when the limit is
  below the number of queries (round-robin can then represent only the
  first queries). Every query answering an empty feed is the one quiet
  outcome treated as a failure — broad searches over a week do not all
  come back empty when Google serves this client — so it ends as the
  outage type and the sentinel, not as a "quiet week" the analyst would
  read as fact. The tool is switched by `tool_vendors.get_global_news:
  "google_news"` in `DEFAULT_CONFIG` — the other two news tools stay on the
  category's yfinance — and per the `data_vendors` convention that default
  IS the Hyperliquid perp deployment's live value, so the first deploy
  carrying this commit is a dated input-surface segmentation point (a new
  run-id; `PROMPT_VERSION` is not bumped — the prompt's text and shape are
  unchanged, only the content of one tool answer). The uniswap_v3 judge
  builds its engine config from the same defaults, so it too moves to
  Google News on that deploy — with the engine's macro query list, not the
  perp's — and the deploy is its input-surface segmentation point as well.
  With `tool_vendors` no longer empty, `get_vendor` now lets a category's
  `"none"` outrank a tool-level entry, so `data_vendors.news_data: "none"`
  still switches all three news tools off as the #393 entry promised (through
  the Python config; the perp bridge pipes neither table, as before). The perp's own searches
  are five groups with a transmission path to a BTC perp — crypto-market
  shocks, US crypto regulation, tariffs and trade, US rates and inflation,
  geopolitical war and sanctions (Google News search syntax: `OR`, quoted
  phrases, parentheses) — held in `engine_bridge.PERP_GLOBAL_NEWS_QUERIES`
  and used when the YAML sets none, while the engine's shared default
  (`global_news_queries` in `default_config.py`) stays upstream's macro
  list, which keyword search now actually serves. The three keys
  `global_news_queries`, `global_news_article_limit`,
  `global_news_lookback_days` join the perp `engine:` block
  (`ENGINE_KEYS`): the loader holds the queries to a non-empty list of
  non-blank strings and the two counts to positive integers (written back
  normalised), the bridge overlays whichever are set, so a query or cap
  change is a `local.yaml` edit, not a redeploy.
  Also moved: the routed-refusal test helper removes the tool-level
  override for the tool under test, since `tool_vendors` no longer ships
  empty.
- **`backtest --ask`: the lower half of the paper trader's graph re-run from
  each cycle's recorded reports, question by question from the simulated
  account's own book** (replay plan PR 3b). A graph variant (`mode: graph`,
  with an optional `quick_model` for the trader and the three risk debators
  and a `guardrail` setting: `recorded`, `off` or `rule`) is walked over a
  run's train and validation questions: the `.reports.json` sidecar supplies
  the analysts' reports and the research debate, the perp package's own
  renderer (`render_position_section`, made public) puts the account's
  position section where the recorded one stood (a payload without one is
  refused), the engine's node factories run `Trader -> risk debate ->
  Portfolio Manager` on a graph assembled in `contrib/replay/lower_graph.py`
  (upstream `setup.py` untouched, structured output off as the daemon has
  it), and the decision is parsed and gated from the account's book. Answers
  are ordinary `answers` rows, so `score`, `compare` and `backtest --variant`
  read them unchanged; `replay.sqlite` v5 adds `graph_variants` and
  `graph_books` (the book each answer was asked from), which is what lets a
  walk stopped by `--limit` resume where it left off and refuse a store whose
  books no longer rebuild. `--dry-run` prints the plan without a client,
  `--rule` names the rule spec for the `rule` guardrail (4h runs only), and the
  shipped `variants/graph-current.yaml` is paper-BTC-7's models. `--ask` needs
  `--replay-db` and refuses a variant without `model_cutoff` before anything
  is paid for unless `--include-pre-cutoff` is given; `replay` refuses a graph
  variant by name. The account module
  gained an incremental `Walker` for this; `simulate` is the same walk over
  asks known in advance.
- **A `backtest` command for the replay package: one simulated account
  walked through a paper run's recorded decisions, four controls, and the
  mother plan's section 5 bar as a program** (replay plan PR 3a,
  `.claude/replay-pr3-backtest-plan-2026-11-02.md`). `contrib/replay/account.py`
  carries a position from one decision to the next with the paper lane's own
  arithmetic, borrowed through `upstream.py`: the gate's sizing (equity ×
  approved margin × leverage, the order the difference from the book), the
  taker fill at mark ± slippage, the maker post at the mark less or plus the
  assumed half spread, rounded to the tick on the passive side, judged
  against the bar the decision falls in (its low for a buy, its high for a
  sell, through `maker_would_fill`; an unfilled
  post rests and is re-priced at the next question until it fills, a new
  target replaces it, or it is no longer needed), `compute_fill_effect`, and hourly funding from the research
  store valued at the last close, with settlements the store lacks counted
  rather than zeroed. No stop-loss or take-profit (decided 2026-11-02), the
  last position marked rather than closed, ruin stops the path. A decision's
  return is the equity move to the next question, read before its own order.
  `gate.py` walks `buy_hold`, `flat`, `research_bias` and `paper` (the paper
  trader's own answers, the "current variant": every target the gate
  approved, compared with the account's own position under the run's own
  deadband) through the same account and
  writes the four checks of plan §5 on the validation segment pooled across
  runs: Sharpe above every control, above `Penalty.threshold(n)` for the
  `(variant, repeat)` pairs the store has tried, paired 4h hits ahead of
  paper over at least 100 pooled questions at McNemar p < 0.05, and a
  fail-closed rate not above paper's over the same questions; each check
  prints its inputs. Without `--variant` the paper trader is judged against
  itself as the program's smoke test; with one, `--holdout` is refused
  unless every repeat passes the bar on the validation segment, so the
  holdout look is spent only on an eligible candidate; the verdict printed
  is always the one read with the holdout unread. `replay.sqlite` goes to schema v4 (`backtests`,
  `backtest_steps`), gained by a v2 or v3 store when a command that may
  create a store opens it, as the v3 tables were; `--tick` names the venue's
  price tick the paper store does not record (default 1); `--out` writes
  one CSV row per walked question per path. `score.sharpe` is now public,
  `RunFacts` carries the run's opening balance and assumed half spread, and
  the package-graph ratchet lets `replay` reach the perp package's
  `runtime` area for the fill effect. Nothing here asks a model; the lower
  half of the graph re-run from the recorded reports is plan PR 3b.

- **A `contrib/discovery` skeleton: the research-loop benchmark's package,
  manifest, final verdict and isolation ratchets** (discovery plan
  2026-10-21, PR 1). The package borrows `contrib.autoresearch` and
  `contrib.core` only, through its own `upstream.py`, and its
  `tests/test_upstream.py` holds its sources AND its tests off every other
  contrib package, `tradingagents` and the venue SDK (the package graph
  gains the row). `manifest.py` is the versioned record of one world and
  one run (plan §5), strict at every level, with the opaque world id — a
  digest of the seed set and the seed that the world's kind cannot reach.
  `verdict.py` takes a per-arm snapshot before any promotion and re-applies
  the research package's own promote gate at the final rule count, so a
  verdict rebuilt from the persisted snapshot after the promotion is the
  verdict that chose. `oracle.py` holds the unfiled read path. Five
  acceptance facts are pinned: the oracle path leaves an arm's store
  byte-identical, two arms over one coin share no ledger state, the
  prompts carry the opaque id and none of the words that name a world's
  kind, the final verdict equals the ledger's before promotion, and it is
  unchanged when rebuilt after it. No command yet; nothing here touches a
  store another package owns. The `contrib/README.md` overview now lists
  the package (the "planned, not implemented" note from the entry below is
  superseded). The four packages' `tests/test_upstream.py` scanners now
  also read `from contrib import <package>` as a reach into that package.

- **A `contrib/README.md` overview of the fork's packages.** One page answering
  what each of the seven packages does, how they hand data to each other (JSON
  handoff documents, `--json` command output, or a SQLite store that others
  only read, with the single writer of each trading ledger named), which
  Python imports the package-graph test permits (every `ALLOWED` edge, as a Mermaid graph), the four
  loops (trading, research, post-hoc evaluation, carry) plus the dashboard tick,
  six cross-package rules, and a reading-entry table by task. Details stay in
  each package's own README; the planned `discovery` package is listed as not
  yet implemented.

- **Shape ratchets and a mypy floor for the fork's data-source modules**
  (dataflows refactor plan 2026-10-16, D0). `tests/test_dataflows_shape.py`
  freezes what was measured on 2026-10-19 over `tradingagents/dataflows/`
  so it can only shrink (the function lengths as upper bounds, the other two
  tables by equality): the 14 functions over 150 lines in the fork's modules
  and `interface.py`
  (`sosovalue_macro.get_economic_calendar_data` 1,053,
  `deribit.get_options_market_data` 674, `sosovalue.get_etf_flow_data` and
  `sosovalue_treasuries.get_btc_treasury_data` 582 each, `route_to_vendor`
  486, down to `farside._parse_flow_table` 153); the 58 reaches (19 distinct
  underscore names) those modules make into another dataflows module, by
  import or through a module bound as a name (all of them from
  `sosovalue_common`: the vendor-neutral cache, clock, validator and format
  helpers the six vendors share, which D1 moves out and makes public, plus
  `_request` and `_sanitize`, which it leaves; the upstream families' own
  private imports are not measured); and the six modules whose module-level
  `_utc_now` the tests freeze (`cftc_cot`, `cme_basis`, `deribit`, `farside`,
  `hyperliquid_whales`, `sosovalue_common`; `cftc_cot`'s delegates to the
  family's). Every module on disk must sit in the scope list or the
  upstream list, and the scope list must equal the mypy file list, so a new
  module is placed before the suite passes. The `typecheck` CI job now also
  runs mypy over the twelve modules in scope (the nine vendors, `fear_greed`,
  `throttle` and `interface.py`); their 50 errors on 45 lines are pinned
  where they sit with `# type: ignore[code]` under `warn_unused_ignores` (one
  line in `cftc_cot.py` already carried a pin), so a fixed one fails the job
  until its pin is removed. The two in
  `interface.py` the plan lists as behaviour candidates (§5:
  `_library_failure_prose` handed an `Exception`, `unconfirmed.vendor` read
  on an optional) are pinned, not fixed. `requests`, parsel and yfinance are
  read as `Any` under the check (`follow_imports = "skip"`), so the job,
  which installs mypy alone, and a dev venv agree. No behaviour changes: the
  sources gain comments only.
- **Before the trend guardrail is switched on (issue #372).** The paper
  engine escalates to an ERROR per round (a text-searchable journal line;
  the daemon's stderr carries no journald priority) once the guardrail has
  read `unknown` on 6 decided rounds in a row
  (`runtime.no_decision.note_guardrail_reading`, the shape of the no-decision
  escalation; `GUARDRAIL_UNKNOWN_STREAK_THRESHOLD` now lives there); the
  dashboard raises `<hl line>:guardrail_unknown` from the same count over the
  status document's recent cycles (threshold `guardrail_unknown_cycles`, 6; a
  hyperliquid line whose `recent` is below it is refused at load);
  `contrib.replay replay` re-gates every question under the trend guardrail
  reading its row recorded (`ai_outputs.guardrail_side`), so a segment with
  the guardrail on replays under the daemon's own gate; `GuardrailSignal`
  accepts only the rule's `4h` interval (`GUARDRAIL_INTERVAL`, which the
  producer's `RULE_INTERVAL` borrows); a `decision_source.provider:
  file_target` run that names `risk.trend_guardrail` is refused at config
  load.
- **`contrib/hyperliquid_perp`: the trend guardrail gate, off by default
  (`risk.trend_guardrail`).** The design of 2026-10-02 (shadow mode shipped
  as PR #321's offline report) now sits in the trading path: the research
  package's new `guardrail-signal` command writes the fixed rule's side at
  its newest 4h bar as a small JSON document (`GuardrailSignal`,
  `long`/`short`/`flat`/`unknown`), and the risk gate reads it with the
  standard library before every verdict. The guardrail judges the book as
  well as the answer: a held position against the rule, or any position
  while the rule is flat, is closed (`risk_action = blocked_to_flat`, the
  model's own side and margin kept on the row); an order against the rule
  becomes flat instead of "maintain"; a model asking for flat passes; and
  with the rule unknown (document missing, unreadable, stale past 2 of its
  bars, wrong coin, from the future, or `side: unknown`) nothing new opens
  — no other side, no larger margin on the held side — and what is held is
  kept (`rejected` / `guardrail_rule_unknown`; the reader's WARNING, plus the
  engine's own `trend guardrail: the rule (...)` WARNING whenever the gate
  closes, blocks or refuses, and one startup INFO line saying whether the
  guardrail is on). A cycle that ended `api_failed` gets the same book check through
  `PaperExecutionEngine.guardrail_sweep` (its close is a plan with no
  `ai_outputs` row; the plan itself can still be rejected, e.g. a position
  under the minimum order size). Schema v14 adds `ai_outputs.guardrail_side`,
  what the gate read each round, so `validate` can count
  `guardrail_unknown_streak` (>= 6 decided cycles in a row is a `shortfall:`,
  exit 4; decided 2026-10-16: visible, not acted on) beside
  `guardrail_blocked` and `guardrail_sweep_plans`; `status --json` carries
  the side on each verdict. Position sizing is untouched; the drawdown
  stop-line of the design is a later change.
  Turning the switch on is an execution-side segment point (new run-id).
  A config staged for live that names the key is refused by name (the live
  engine does not read it); the one-shot `decide` path takes the same
  reading the paper engine does. `guardrail-signal` refuses to write when
  the store's newest bar is already past the gate's bound (fetch first).
  The replay scorecard reads the new action (`guardrail blocked: N`); the
  `replay` command's re-gate under the recorded reading is in the entry above.
- **`contrib/replay score`: did the trader follow the research bias.** One
  summary line counts the answered questions that carried a bias (telling
  pre-v13 rows, which had the section but no recorded bias, from cycles
  without it), then two lines per rule, `research bias` and `research
  effect`: the table of the rule's side against the model's over the
  readable claims, Cohen's kappa over it, and a verdict against
  `RESEARCH_MIN_QUESTIONS` (30), `RESEARCH_MIN_SIDE` (10 on each of two of
  the rule's sides) and `RESEARCH_MIN_KAPPA` (0.20 either way). A model that sits
  on one side through every bias scores 0; a rule that never changed side
  prints no kappa and no verdict about the model; a model that trades
  against the rule is named as such. The verdicts are module constants
  (`RESEARCH_*`). Answers the two questions autoresearch plan section 7.3
  left open (where the measure lives, and what counts as "an effect").

### Changed

- **The vendor-neutral kernel moves out of `sosovalue_common` into
  `tradingagents/dataflows/vendor_common.py`** (dataflows refactor plan
  2026-10-16, D1-a). The value/date/ticker predicates, the clock and
  cache-age helpers, the cache-file read preamble and rejecter, the US$m
  formatters and the cache/TTL/stale-fallback skeleton
  (`load_rolling_snapshot`) that the six vendors took from `sosovalue_common`
  now live in a module under no vendor's name, and the ones another module
  reads are public (`cache_dir`, `stale_caveat`, `is_finite_real`, ...; the
  clock helpers no other module reads keep their underscore, and so does
  `_utc_now`, which `cftc_cot` reads through the module because it is the
  seam the tests patch); each vendor
  imports them from there aliased back to its old local names, so no
  rendered string changes and the only call site that does is
  `cftc_cot._utc_now`, which now delegates to `vendor_common._utc_now()`. `sosovalue_common` keeps what is
  SoSoValue's: the errors, the key, the request helper (public as `request`;
  the vendors alias it to `_request`, their tests' patch target) and the
  per-item sweep (`fetch_each`/`raise_all_failed`), which catches and raises
  SoSoValue's types and so is not neutral. The kernel's clock seam `_utc_now`
  moves with it, so the tests freeze time on `vendor_common`
  (`cftc_cot._utc_now` delegates there), and `load_rolling_snapshot`
  re-raises `VendorNotConfiguredError`, the base of the
  `SoSoValueNotConfiguredError` it used to name, so the kernel names no
  vendor's type (no caller raises another subclass through it). No
  behaviour change and no re-exports left behind: nothing outside the
  package's vendors and the tests read the old paths, and both moved. The shape ratchets' private-import
  table shrinks from 58 edges to 4 and the clock-seam table swaps
  `sosovalue_common` for `vendor_common`, and a new one holds the kernel to
  importing nothing from the package but `config`, `errors` and `utils`, so
  no vendor's types can creep back into it.

- **Each duplicated vendor helper keeps one home** (dataflows refactor plan
  2026-10-16, D1-b). Farside's own copies of the date, sign and finite-number
  predicates now come from `vendor_common`, as Deribit's finite-number one
  does; `is_finite_real` is typed `TypeGuard[float]` and every vendor aliases
  it `_is_finite_real`. The three `plural_days` copies are `utils.plural_days`
  (public now; the kernel imports it rather than the other way round). The
  two `_sanitize` wrappers were a bare call to `utils.sanitize_untrusted` and
  are now that function, imported under the old name; the ticker predicate
  goes back to `sosovalue_common`, the one family that uses it, typed
  `TypeGuard[str]`. The two type guards retire nine mypy pins between them.
  `load_rolling_snapshot` loses its `"SoSoValue"` default for `vendor` (the three SoSoValue callers pass the new
  `sosovalue_common.VENDOR`), so a new caller cannot file its failures under
  another vendor's name, and its unused `_days_stale` and stale docstring go.
  Helpers that only share a name (`_pct`, `_withheld`, `_rate_limited`,
  `cftc_cot._humanize_age`, Farside's clock helpers, which still read
  date-only legacy stamps) are left as they are. No behaviour change and no
  rendered string changes; the private-import ratchet shrinks from 4 edges to
  the one clock seam.

- **The economic-calendar renderer is split into its sections** (dataflows
  refactor plan 2026-10-16, D2-a). `sosovalue_macro.get_economic_calendar_data`
  drops from 1,053 lines to 121: it checks its arguments, loads the snapshot,
  prints the stale caveat and assembles the rest of the report from nineteen
  module-level helpers, each taking only what it reads — the snapshot, the
  normalised dates (`_Window`), the measured calendar, the rows — and
  returning its lines: the scheduled and released rows, the per-event
  coverage, the calendar's measured extent (`_CalendarFacts`, built once for
  every note that reads the span, its client-side losses or the fetch-date
  skew), the header notes family by family in the order the header prints
  them, the source line, and the two tables with their empty-window
  narrations. A header-note helper that can stay silent checks its own
  condition and returns no lines when it fails (the old `if`/`elif` between
  the two window notes became their two guards), the table-or-narration
  choice is a conditional expression in the entry point, and the rows are
  typed (`_ScheduledRow`, `_ReleasedRow`). The `_is_priority` closure is
  module-level and takes `curr_date`. The moved bodies keep every rendered
  string and every comment; besides that glue, they differ only in
  indentation, `header_lines.append` becoming each helper's `notes.append`,
  two statements the formatter now fits on one line, the dropped `# ----`
  section banners, and a few comments that pointed at code positions inside
  the old function or named their readers (they now name the helpers). The old function and the new
  one, run over 40,000 generated snapshots, rendered byte-identical reports.
  Splitting the body leaves the three mypy pins on its reused `shown`
  variable unused, so they go, and the length ratchet loses its largest row.
  Five tests pin what a mutation probe found unguarded: the served-depth
  note stays silent for a capped history that reaches past the window or
  starts exactly on its first day; a name-only calendar entry dated today
  keeps its row when figure rows already fill the scheduled table's cap; a
  calendar ending on `curr_date` is read as ending on or before it; and a
  released window of exactly `MAX_ROWS` rows carries no cap note. No
  behaviour change.

- **The two spot-ETF flow renderers are split into their sections** (dataflows
  refactor plan 2026-10-16, D2-b). `sosovalue.get_etf_flow_data` drops from
  582 lines to 113 and `farside.get_etf_flow_data` from 301 to 115; each
  checks its arguments, loads its snapshot, prints the stale caveat and
  assembles the rest of its report from module-level helpers of its own
  (nineteen for SoSoValue, ten for Farside), each taking only what it reads
  and returning its lines. The two vendors stay apart, as the plan's §6
  says: the same-named helpers (`_title_lines`, `_data_lag_notes`,
  `_latest_line`, `_cumulative_line`, `_streak_line`, `_net_cell`,
  `_flow_table`) render each vendor's own wording and are not shared (all
  but `_data_lag_notes`, which both vendors render word for word; a dedupe
  candidate for a later round, not this one). The
  symbol handling that both entry points began with (the truthy-non-string
  guard, the echo and quoting, the classification) is `_resolve_asset`,
  answering `(asset_key, market_proxy, quoted)`; the no-signal sentence stays
  in the entry point. The normalised dates travel as `_Window` (SoSoValue's
  carries the window start in both forms because the clamp note measures the
  API's reach in days from the one and prints the other), bound to `bounds` because the entry points already call the
  window's rows `window`. SoSoValue's reconciliation check is
  `_reconciliation`, returning `_Reconciliation(all_filed, gap_disclosed,
  notes)`: the breadth line reads both flags, so they travel with the note
  rather than being measured twice. The `_is_retraction` and `_net_cell`
  closures are module-level and take what they closed over (`rows_by_date`
  and the funds; Farside's `_net_cell` closed over nothing). The moved
  bodies keep every rendered string and, but for one Farside comment
  repointed at the entry point's stale caveat, every comment; besides that
  glue, they differ only in indentation, `header_lines.append` becoming
  each helper's `notes.append`, Farside's leaders line moving from the
  summary expression into `_leaders_line`, one statement the formatter now
  fits on one line and one (`retracted`) it now splits over five because
  `_is_retraction` takes `rows_by_date` and `funds` by keyword. The helpers
  whose adjacent parameters share a type (`_flow_table`'s two row lists,
  the second of `_title_lines`' two strings, `_is_retraction`'s two maps)
  take them as keywords, so a positional mix-up raises `TypeError` at the
  call instead of rendering the wrong table. The old functions and the new
  ones, run over 63,000
  generated snapshots each, rendered byte-identical reports. The length
  ratchet loses both rows. Three tests pin what a mutation probe found
  unguarded in both vendors: a truthy non-string `asset` raises the
  vendor's error (the guard every other vendor already pins) and Farside's
  leaders line stops at `TOP_ISSUERS`. No behaviour change.

- **The corporate-treasury renderer is split into its sections** (dataflows
  refactor plan 2026-10-16, D2-c). `sosovalue_treasuries.get_btc_treasury_data`
  drops from 582 lines to 141 (45 of them its docstring); it checks its
  arguments, loads its snapshot, measures what the window can see
  (`_visible_by_company`, and `_company_coverage` answering the
  no-disclosure and capped-history lists together, as the macro split's
  `_event_coverage` does), prints the stale caveat and assembles the rest of
  the report from twenty-three module-level helpers, each taking only what
  it reads and returning its lines: the header caveats one each
  (`_blind_tail_notes`, `_failed_history_notes`, `_empty_history_notes`,
  `_unusable_listing_notes`, `_no_disclosure_notes`, `_standing_caveats`),
  the Source line with its ordering clause (`_source_line`,
  `_ordering_clause`), the holdings section as a measurement and two
  renderings (`_holdings_facts` answering `_HoldingsFacts`, which the
  combined-holdings lines and the concentration line both read, so the
  single-as-of-date test cannot be made twice), and the activity section as
  the event scan (`_activity_events`, answering the events and the
  underivable count together), the headline line, the table, the empty-window
  line and the three trailing notes (the gap line takes the three
  contributed-nothing lists by keyword). The symbol handling at the top is
  `_resolve_asset`, as in the ETF twins; the normalised dates travel as
  `_Window`, bound to `window` because nothing else here is called that. The
  `_label` closure is module-level and takes the companies map it closed
  over, by keyword. The moved bodies keep every rendered string and every
  comment but five repointed at the helpers that now hold the code they
  describe and the two section banners dropped; besides that glue, they
  differ only in indentation, `header_lines.append` becoming each helper's
  `notes.append`, the snapshot field a helper is handed standing in for
  `snapshot.<field>`, the assembled block's `=`/`+=` becoming the helper's
  `return`, the activity headline losing the table expression that is now
  `_activity_table`'s own return, the `by_as_of` list annotated with the
  `_AsOfRow` alias, and pure statements regrouped where their readers are
  (`window_start` into the `_Window` construction, the ordering clause into
  `_source_line`, the capped-history list measured beside the no-disclosure
  list before the header rather than after the event scan, `n_tracked` ahead
  of the top-holders string). One of those moves reaches a path it did not
  run on before: `window_start` is now computed before the no-disclosures
  early return, so a `look_back_days` that takes the subtraction past what
  `datetime` can represent (above roughly 739,000 for a 2026 `curr_date`)
  raises `OverflowError` on that path as it already did on every path with a
  visible disclosure; the escape of that error past the vendor's own error
  family is a pre-existing defect shared by the sibling vendors, tracked as
  #380. The old function and the new
  one, run over 93,000 generated snapshots, rendered byte-identical reports
  and raised identical errors. The length ratchet loses the row. Five
  tests pin what a thirty-mutation probe found unguarded: the three standing
  caveats' wording, the top-holders cut at `TOP_HOLDERS`, a company whose
  window nets to exactly zero counting on neither side, the table carrying
  every row up to `MAX_ROWS` and dropping the oldest past it, and a capped
  history that starts on or before the window start staying silent. No
  behaviour change beyond that overflow edge.

- **The options-volatility entry point is split into its sections** (dataflows
  refactor plan 2026-10-16, D2-d, the first of its two halves).
  `deribit.get_options_market_data` drops from 674 lines to 128 (54 of them
  its docstring); it refuses an unusable date, resolves the symbol
  (`_resolve_asset`, as in the ETF and treasury splits), reads the clock once,
  fetches the DVOL half and then the chain half (`_fetch_chain_half`, which
  classifies why that half is withheld by policy through
  `_withholding_decision`, owns the pre-fetch clock re-take and answers
  `_ChainHalf` with the settled `_Withholding` inside it, so the entry point
  never holds a pre-re-test verdict), and assembles the report
  from module-level helpers that each take only what they read: the
  both-halves-failed error (`_both_halves_failure`, answering the exception
  for the entry point to raise), the heading (`_title_lines`), the
  analysis-date note (`_analysis_date_notes`, handing the ahead-of-clock case
  to `_ahead_of_clock_notes`), the two outage notes (`_chain_outage_notes`,
  `_dvol_outage_notes`), the source bullet (`_source_line`), the body line for
  each absent half (`_dvol_unavailable_line`, `_chain_absent_line`) and the
  two Reading-line clauses (`_chain_absence`, `_dvol_absence`). What several
  helpers read travels as three NamedTuples the module defines for itself:
  `_Dates` (the canonical `curr_date`, the clock taken before the DVOL fetch
  and `days_ahead`), `_Asset` (the quoted symbol, the currency served and the
  proxy flag) and `_Withholding` (the chain's withholding reason after the
  fetch's midnight re-test, and whether that re-test is what withheld it);
  the withholding vocabulary is the `_WithheldReason` `Literal`, closed for
  the reason `_MissReason` already is. The
  moved bodies keep every rendered string and every comment but eleven
  repointed at the helpers that now hold the code they describe, and the
  derive-it-once remark on `withheld_mid_run`, reworded into `_Withholding`'s
  docstring; besides that glue they differ only in indentation,
  `header_lines.append` becoming each helper's `notes.append`,
  `sections.append` and `raise` becoming a helper's `return`, the `elif` chain
  of body lines becoming early returns, `chain_withheld` annotated
  `_WithheldReason | None`, and the one `# type: ignore[arg-type]` the
  both-halves-failed block carried retired by widening
  `_aggregate_failure_cls`'s parameter to `Sequence[BaseException]` (it only
  reads the list, so the covariant type is the honest one). The old function
  and the new one, run over 100,000 generated reports (seeds 7, 11, 21, 31
  and 22; both fetches stubbed with random series, snapshots and failures,
  the clock a two-reading sequence), rendered byte-identical reports and
  raised identical errors. The length ratchet loses the row; `_fetch_dvol`
  and `_dvol_section` keep theirs for the second half, and `_reading_line`,
  which no plan item splits, keeps its own. Two tests pin what a
  thirty-two-mutation probe found held only by a prefix: the whole
  DVOL-unavailable body line and the whole proxied-chain body line. No
  behaviour change.

- **mypy's `strict_equality` is on for the checked files.** A comparison
  between non-overlapping types — a `Literal` verdict tested against a
  misspelled constant, the case `_WithheldReason`'s comment names — is now a
  type error at the comparison site rather than a silent fall-through; that
  comment is reworded to say both ends are checked. The 148 files already
  under `[tool.mypy]` carried no such comparison, so the floor rises with zero
  new errors.

- **The DVOL fetch and the DVOL renderer are split into their sections**
  (dataflows refactor plan 2026-10-16, D2-d, the second of its two halves).
  `deribit._fetch_dvol` drops from 354 lines to 36: it requests the history
  (`_fetch_dvol_candles`, answering the rows and whether Deribit paged them),
  parses it (`_parse_dvol_candles`, answering `_DvolTally` — the usable close
  per day, the two rejection tallies with their newest dates, and the newer of
  those dates derived once; the candle's arithmetic check is
  `_candle_is_consistent`), and raises the error a helper answers
  (`_empty_history_error` for a history with nothing usable,
  `_stale_history_error` for one whose newest usable reading — read off the
  tally, so the counts and the date cannot describe two histories — is past
  the staleness ceiling, `None` otherwise). `deribit._dvol_section` drops
  from 332 lines to 42: the `_window` closure is module-level as
  `_dvol_window`, the
  headline line and its open-candle flag come from `_latest_line`, the range
  line from `_range_line` (the computed line or why it was not computed), the
  percentile and its line together from `_percentile_line`, so the sentence
  explaining an absent percentile cannot disagree with the computation, the
  data-lag note and the as-of phrase together from `_data_lag`, since one
  threshold decides both, and the three quality notes one each
  (`_rejected_notes`, `_inconsistent_notes`, `_truncated_notes`); a helper that
  reads one field of the series is handed that value. The moved bodies keep
  every rendered string, every log message and every comment but eleven
  repointed at the helpers that now hold the code they describe (fourteen
  lines), with two lines added where `_stale_history_error` reads the newest
  day off the tally; besides that glue they differ only in indentation,
  `lines.append` becoming each helper's `notes.append`, `return` or `line =`,
  `raise` becoming `return` where a helper answers the error, the `elif`
  chain of the range line becoming early returns, the consistency condition
  returned by `_candle_is_consistent` rather than tested inline,
  `result["data"]` read once as `rows`, the handed-in value standing in for
  `series.<field>` and `tally.<field>` for the parse loop's locals (re-bound
  under their old names at the top of the two error helpers), the newest
  usable day read as `max` of the tally rather than as the last of the
  sorted dates, and that sort moved below the staleness refusal it no longer
  feeds. `_fetch_dvol`'s docstring points its first paragraph at the two
  helpers, its last at `_data_lag`, and drops the paragraph on the request
  span, which the `max()` comment inside `_fetch_dvol_candles` already
  carries; `_dvol_section`'s docstring names `_dvol_window` for the closure.
  The old functions and the new ones, run over 60,000 generated cases (seeds
  7, 11 and 22; the request stubbed with synthetic payloads — shape faults,
  continuation cursors, malformed, out-of-range, non-positive,
  self-contradicting, duplicated and out-of-window candles, whole-feed fault
  modes — and the renderer handed synthetic series), rendered byte-identical
  reports and raised identical errors. The length ratchet loses both rows;
  `_reading_line` keeps its own.
  One test pins what a thirty-seven-mutation probe found held by nothing: the
  whole out-of-range-timestamp body line. No behaviour change.

- **The vendor router's loop body and verdict are split out of
  `route_to_vendor`** (dataflows refactor plan 2026-10-16, D3; the one PR of
  the plan that rebuilds an upstream function). `interface.route_to_vendor` drops
  from 486 lines to 60: it resolves the chain as before, then hands a
  `_ChainState` — the six slots the loop used to accumulate as locals
  (`last_no_data`, `first_error`, `first_caller_error`, `unconfirmed`,
  `first_library`, `first_wiring`), each with the comment it had — to
  `_attempt_vendor` for each vendor in turn, which answers `_Served(result)`
  when the vendor returned or the state with the failure kept in its slot,
  and ends in `_resolve_outcome`, the verdict tree. The lanes stay one
  `except` clause each inside `_attempt_vendor`, each typed lane now ending
  in a `return state._replace(...)` of the slot it fills where it used to
  assign and `continue`; the latch skip's log line and its `_Unconfirmed` come from
  `_skipped_on_latch`, and the untyped `except Exception` lane — the
  outage / library / wiring classification — is `_met_untyped_failure`,
  which takes and returns the state as the lane read and wrote the locals.
  Under the verdict, `_no_data_sentinel` builds the `NO_DATA_AVAILABLE`
  sentinel and `_surfacing_failure` decides, with its two log lines, which
  failure surfaces; the comment that opened the verdict is cut into its
  three paragraphs, each above the check it explains. `_met_outage`,
  `_met_library_failure` and `_note_unconfirmed` keep their slot-wise
  signatures and their call sites (the routing tests call two of them
  directly), so the four new helpers that keep or rank several slots take
  the whole state where those take the slots. The moved bodies keep every rendered string, every log message and
  every comment but eight spans repointed at the function or local that
  now holds the code they describe (twenty-five lines becoming twenty-six;
  one of them also drops a stale "RuntimeError" for the raise that ends the
  verdict);
  besides that glue they differ only in indentation, `if x is None: x = …`
  becoming `state.x or …` wherever a lane fills a first-met slot
  (`_met_outage`'s own idiom), the untyped lane's `if`/`else` pairs
  becoming early returns and fall-through, the failure a lane keeps bound as `failed` rather than
  `first_error` (so the library lane's optional binding of that name
  type-checks beside it), and the locals re-bound from the state at
  the top of the two verdict helpers that take the state. Of the
  three pins behind the two type holes the plan's §5 lists as behaviour
  candidates, the two on `first_library.error` move with their lines,
  unfixed, and the one on `unconfirmed.vendor` goes: its guard, read
  through the `was_down` local, is inlined into the `if` so mypy narrows
  the slot — same truth table, and both tests are side-effect-free reads,
  so the short-circuit changes nothing observable — which also answers the
  §5 question (no path reads the slot outside the guard). No pin is
  added. The old function and the new
  ones, run over 80,000 generated chains (seeds 7, 11, 22 and 31:
  configured strings including `default`, `none`, unknown names, duplicates
  and blanks; vendors returning values, falsy ones included, or raising
  each type of the taxonomy, HTTP statuses, transport failures and untyped
  bugs; latches pre-armed live or lapsed and armed from inside a call, on a
  stepped monotonic clock), produced identical results, identical
  `interface` log records (level, message, traceback or not) and identical
  latch state. One test pins what a thirty-three-mutation probe, one per
  helper and lane, run against nine of the test modules that drive the
  router, found held by nothing: among two wiring gaps met in one core chain the
  first is the one raised. The length ratchet loses the `route_to_vendor`
  row. **Upstream sync conflict point: the whole of
  `route_to_vendor` and the six functions and two tuples above it**, from
  `_ChainState` down — and since upstream `c42a2f2c` (2026-09-23) the file
  itself: upstream renamed `interface.py` to `dataflows/router.py` (its
  `route_to_vendor` is about 98 lines there) and, one commit later
  (`6097b582`), moved the vendors under `dataflows/vendors/`. Git follows
  the rename (72% similar), so the next sync lands the fork's `interface.py`
  edits on `router.py` as a content conflict and drops `interface.py` from
  the tree; the resolution is to restore the fork's `interface.py` (or port
  it into `router.py`) and re-apply upstream's `router.route_to_vendor`
  changes since that commit by hand. No behaviour change.

- **The fork's half of `dataflows/utils.py` moves to four modules of its
  own** (dataflows refactor plan 2026-10-16, D4, the plan's optional PR;
  `utils.py` is upstream's file). Upstream's `utils` is some forty lines — the
  ticker path guard and `get_current_date` — and the fork had grown it to 1,215
  by adding four unrelated concepts beside them. Each now has a module:
  `dates` (the refused date argument: `normalize_iso_date`,
  `DATE_ARGUMENT_TAGS`, `DateKind`, `invalid_date_sentinel`, `date_refusal`,
  `refuse_date`, `date_range_refusal`, `date_sentinel_note` and the
  `_OMIT_CLAUSE` two of them share), `untrusted` (the prompt-injection
  flattening: `sanitize_untrusted`, `echo_argument`, `quote_argument` and the
  three constants they read), `lag_notes` (the freshness disclosures:
  `data_lag_note`, `live_snapshot_note`, `parse_day`, `plural_days`,
  `statement_lag_bound` and the four `MAX_*` bounds) and `failures` (what a
  failed vendor call was and the words it gets: `http_status`, `is_unreached`,
  `is_vendor_outage`, `generic_failure_words`, `failure_account`, `wiring_gap`,
  `raise_for_http_status`, `json_body_or_outage`, `json_bytes_or_outage`; the
  plan's table called this one `http_errors`, and it is named for what it
  holds, since `wiring_gap` and `failure_account` are not HTTP). `utils` keeps
  what fits none of the four — the ticker guard, `INDICATOR_DESCRIPTIONS`,
  `finite_float`, `is_finite_number`, the four sentences the vendors of one
  routed tool share, `save_output`, `get_current_date` — and re-exports every
  moved name, the same object, under an `__all__`. The two names read from
  outside the file go public in their new homes (`DATE_ARGUMENT_TAGS`, read
  by three tests; `parse_day`, read by upstream's `alpha_vantage_common`; as
  D1-a's moved names did), and `utils` keeps `_parse_day` as an alias for
  that one reader, which the plan does not edit. The upstream modules (the
  Alpha Vantage family, `fred`, `polymarket`, `reddit`, `stocktwits`, the
  yfinance modules, `date_window`, `market_data_validator`), the router, the
  graph and the agents layer import from `utils` and are not edited; nor is
  any of the fork's vendor modules, which read the same path. The 47
  definitions besides the module logger (35 moved, 12 kept) are copied line
  for line (an `ast`
  comparison of each against the old file finds no difference once
  docstrings are set aside and the two renames are mapped), with two
  cross-references repointed in prose (`normalize_iso_date`'s "`_parse_day`
  below", the shared sentences' "`_OMIT_CLAUSE` above"). What changes
  observably is the logger two functions log under — `refuse_date`'s refusal
  line is `tradingagents.dataflows.dates` now and `parse_day`'s (formerly
  `_parse_day`) unparseable-date warning `tradingagents.dataflows.lag_notes`
  (each module creates its own logger), where both were
  `tradingagents.dataflows.utils` — and eight tests follow: three
  repoint a `caplog` logger name, three read `DATE_ARGUMENT_TAGS` from
  `dates`, one patches `quote_argument` on `dates` rather than `utils` (the
  module `refuse_date` reads it from now), and the one that pins where the
  two outage sentences are authored names `failures.py`. The four
  modules join the shape ratchets' scope and the mypy file list (152 files,
  no pins); the length table gains no row, the kernel's import floor stays
  `config`/`errors`/`utils` until the kernel reads a home, and one test pins
  the facade: every name `utils` imports from a home is the same object
  there and, unless it is an underscore alias, listed in `__all__`; every
  entry of `__all__` is bound; an underscore alias is its public name's own
  spelling; and `utils` defines no underscore twin of a public name a home
  defines. **Upstream sync conflict point:
  the whole of `utils.py`, as a modify/delete** — upstream `c42a2f2c`
  (2026-09-23) deleted the file, moving `safe_ticker_component` to
  `dataflows/symbols.py` and `get_current_date` to `date_window.py`, so the
  next sync meets the fork's edited `utils.py` against upstream's deletion,
  and nothing upstream imports `utils` any more; how to resolve it is the
  sync PR's call. No behaviour change.

### Fixed

- **A Yahoo news answer without the list is an outage, not "No news
  found", and the outage sentence names the yfinance version** (#407).
  Since 1.8.0 the ticker news is a GraphQL POST whose answer the library
  reads for `data.lightyearList.main.edges` and nothing else, so the body
  Yahoo sends for a refused query or a moved schema — HTTP 200, `errors`,
  no `data` — came back as an empty list, the same answer as a quiet
  week, and the renderer claimed it as coverage (the #136 shape: a future
  endpoint change would read as weeks without news, and the
  `input_unavailable:news_data` rule would never fire). `get_news_yfinance`
  now reads the last wire answer back (the singleton `YfData.post` is
  shadowed for the one call) and believes an empty list only when the
  answer carried the list's container (`data.lightyearList.main`) and no
  `errors`; otherwise — an error body, a nulled list, a body of another
  shape that fails inside the library — it is a `YFDataException`, the
  library's own class, raised from the wire read and mapped as before to
  the optional sentinel; the error
  detail is flattened and capped like every other vendor fragment the
  module quotes. That sentence — for every yfinance answer that is not
  data, the history, info and statements lanes included — now reads
  `Yahoo Finance answered without data (yfinance x.y.z): …`, the version
  ahead of the vendor's words because the router caps the sentinel's
  clause from the end: "CURRENTLY DOWN" is yfinance's wording for any
  unreadable answer, and a library too old for an endpoint Yahoo retired
  reads exactly like an outage — #405 cost three days on that — so the
  version is the first thing to check and RUNBOOK §7's news-vendor row
  says so (and no longer calls cross-cycle counting a gap: #402 closed it).
  The shadow is to be deleted once the yfinance floor includes a
  `get_news` that raises on an `errors` body.

- **`get_news` answers again: yfinance's floor is 1.8.0** (#405). Yahoo
  retired the `/xhr/ncp` news endpoint around 2026-11-02 18:50Z, and every
  yfinance below 1.8.0 reads the page it now gets as `YFDataException`
  (`*** YAHOO! FINANCE IS CURRENTLY DOWN! ***`) — from a residential
  address as much as from the paper host, so this was not a block on the
  host's IP. The ticker-news input was gone for every caller: `paper-BTC-9`'s
  last five cycles were `api_failed` (the shape #393 removed), every
  `paper-BTC-10` cycle carried `unavailable_inputs = news_data` and the
  uniswap_v3 judge, which does not record an answer given on a news-less
  input, said "later" at every visit from 2026-11-03 and left `paper-ai-2`
  three boundaries behind. yfinance 1.8.0 makes the GraphQL request the
  quote page makes instead; the renderer reads its answer unchanged
  (titles, source, link), so the fix is the pin alone: `yfinance>=1.8.0`
  in `pyproject.toml`, which `requirements.txt`'s `.` carries to the host's
  and the uniswap checkout's venvs on their next install — a floor of
  1.4.1 would have left an installed 1.7.0 in place. A source coming back
  after being absent for every cycle of a run changes that run's whole
  input regime at once, which RUNBOOK §4 gives to the run-id, not to
  `PROMPT_VERSION`: the deploy opens `paper-BTC-11` (no migration), and
  `ai_outputs.unavailable_inputs` turning from `news_data` to empty is the
  split key for anyone reading across it. Follow-ups: #407 (a GraphQL
  error body renders as "no news", and the outage text hides the library
  version).

- **A crypto asset's sentiment report no longer asks StockTwits, and Reddit
  searches the crypto rooms for it** (#395). StockTwits' public API answers
  the paper host's datacenter address with a Cloudflare 403 — 227 of 227
  cycles from 2026-09-23 to 2026-11-02 read `<stocktwits unavailable:
  HTTPError>`, while
  the same request from a residential address returned thirty messages —
  and the sentiment analyst's prompt called that section the leading
  retail signal, so for six weeks the report leaned on a placeholder and
  the one source left, three stock subreddits, carried a coin a few times a
  week at most. For a crypto asset the sentiment analyst now does not fetch
  StockTwits at all (no request to be refused), its prompt has two sources
  rather than three — the StockTwits section and every instruction that
  reads it are left out, the retail read is the subreddits' — and Reddit's
  default rooms become the generic crypto rooms `r/CryptoCurrency` and
  `r/CryptoMarkets` (`reddit.CRYPTO_SUBREDDITS`), with the coin's own room
  ahead of them when it has one (`r/Bitcoin` for BTC, `r/ethtrader` for
  ETH; `reddit.COIN_SUBREDDITS`) — three requests per cycle for BTC or
  ETH, two for any other coin, none spent on another coin's room.
  `reddit.subreddits_for` is the one chooser: the analyst hands it the
  asset type the graph was told, so a coin outside the symbol rules' base
  list gets the generic crypto rooms rather than the stock ones, while a
  direct caller of `fetch_reddit_posts` gets the symbol-based default or
  the rooms it names; such a coin is also searched by its base
  (`reddit.search_term`: `HYPE-USD` → `HYPE`), not the literal pair nobody
  writes. The crypto prompt's
  retail and weighting rules read post titles and bodies, not engagement —
  the RSS path carries no scores, and the heading's engagement sentence is
  left out of that prompt too — and its catalyst vocabulary is the coin's
  (ETF flows, exchange and regulatory headlines, protocol upgrades,
  liquidations). The uniswap_v3 judge (ETH-USD and BTC-USD, the same
  analyst) moves
  with it on the same deploy, an input-surface segment for paper-ai-1 as
  well as for the perp run. A stock keeps all three sources byte-for-byte
  as they were (a test pins the heading, the engagement rule and the
  catalyst list), which leaves one known gap: a
  stock analysed from a datacenter address still fetches StockTwits and
  still reads its placeholder under a prompt that calls it the leading
  signal — the two-source prompt is keyed on the asset type, not on the
  placeholder. Not taken: changing the User-Agent to get past the block —
  spoofing is not a vendor relationship. An
  input-surface content change for the paper trader (an analyst's prompt
  and sources, not the perp's own context or format block, so no
  `PROMPT_VERSION` bump — the same reading as #394), shipped in the
  paper-BTC-10 deploy with #394, #396, #397, #398 and #399.
- **The perp daemon switches the engine's memory log off** (#397). Upstream's
  `TradingMemoryLog` is on by default (`memory_log_path` under the home
  directory) and the perp bridge never set it, so every paper cycle since
  2026-07-11 ran a pass before the graph — a yfinance return fetch and a
  reflector LLM call per pending entry, recorded by `completion_usage` with
  no node — and injected "Lessons from prior decisions" into the Portfolio
  Manager's prompt, while `integration/decision_reports.py` said the
  contrib does not enable the log and the replay lane re-runs the lower
  graph with no `past_context`. The server's log (1.2 MB, 175 entries,
  checked 2026-11-04) graded each lesson on the ticker's own return over
  the holding days: the Grayscale ETF's until #392. `_build_engine_config`
  now sets `memory_log_path` to `None`, as the uniswap judge does: nothing
  is read or written, the pre-graph pass makes no call, and the replay's
  empty `past_context` is what the daemon had. A behaviour change on the
  deployed box, so it ships with a new run-id (RUNBOOK §4) — the same
  paper-BTC-10 deploy as #394, #396 and #398 — and, because the Portfolio
  Manager's prompt loses a section the model read, `PROMPT_VERSION` is
  bumped to `phase2-target-v8` (the format digest is still v5's), the v7
  precedent for a change outside the perp-rendered text; the bridge says
  `engine memory log: off` at startup beside the cap line, so an operator
  who set `TRADINGAGENTS_MEMORY_LOG_PATH` sees why no file appears. The
  file on the server is left where it is (a read-only copy was taken off
  the box on 2026-11-04, since it is the only record of what the PM read as
  `past_context` before v8); its pending `BTC` entries will never resolve,
  which is harmless. The option the issue listed instead — keep the log and record
  `past_context` in the reports sidecar — was not taken: the lesson text
  is graded on an instrument the account never held.
- **A news vendor's outage no longer aborts the decision cycle: `news_data`
  is an optional category** (#393). On 2026-11-02 Yahoo's ticker-news
  endpoint went down (`*** YAHOO! FINANCE IS CURRENTLY DOWN! ***`, while
  prices and search still answered) and, with news a core category, the
  router's raise ended the news analyst's tool call, the graph and the
  cycle: three consecutive `api_failed` cycles on paper-BTC-9 — twelve hours
  without a decision, an open position would have ridden its stops alone —
  and the uniswap judge went unanswered the same way. News was core by
  inheritance from the upstream stock pipeline, where a headline feed is a
  primary input; for this fork's perp trader it is one input to weigh, on a
  vendor that fails on its own schedule. `OPTIONAL_CATEGORIES` now holds
  `news_data`, so `get_news`, `get_global_news` and `get_insider_transactions`
  end a failed chain in the router's `DATA_UNAVAILABLE: optional news_data
  could not be retrieved (<vendor>: <words>). Proceed without it; do not
  fabricate values.` sentinel and the analyst writes the section as absent.
  What else moves with the category: a library failure below a news vendor
  ends in that sentinel rather than the `Error retrieving ...` report line
  (the optional lane's ranking); a wiring gap met beside it — a news config
  key a deployment did not set — is named by the sentinel and a WARNING
  instead of raised, as for every optional category, so a misconfigured
  news feed now runs on without news rather than failing the cycle (watch
  the `Optional news_data unavailable` WARNING); and the router accepts
  `data_vendors.news_data: "none"`, though the news analyst still advertises
  and calls its two news tools, which then answer the disabled sentinel —
  gating them is a prompt change left out of this fix. The library-failure
  policy suite, which used news as its core-category example, now drives
  `technical_indicators` (core, not loud) so what it pins is unchanged.
  The uniswap judge keeps its old semantics on purpose: a verdict is asked
  once per bar and never rewritten, so `TradingAgentsJudge.ask` watches the
  router's `Optional news_data unavailable` line while the graph runs and,
  if it fired, classes the failure behind it as the router's raise was
  classed before: one that may pass (an outage, a throttle, the network)
  raises `JudgeUnavailable` — the bar is not recorded and a later visit asks
  again — and one that will not (a vendor's library bug, a key a deployment
  did not set) raises `AgentError`, the CLI's `failed:` and exit 1. (Watched
  by log line because the sentinel reaches the model inside tool messages
  the graph clears between analysts, and the sentiment analyst reads the
  same getter outside any tool node; the record's last argument is the
  vendor's exception.) Two costs of that shape: a down feed now costs a
  full graph run per retry, up to three a day, where the raise used to stop
  at the first analyst; and a feed switched off on purpose
  (`news_data: "none"`) logs a different, INFO line, so the judge answers on
  a news-less graph then — waiting would wait forever.
  Considered and declined: a third router tier that degrades only outages
  and keeps a news wiring gap loud (a gap no deployed config can reach,
  pinned at the leaves already, in the file that is a whole-file conflict
  at the next upstream sync); a tool-node catch-all (contradicts the loud
  OHLCV category, is per-analyst not per-category, and misses the sentiment
  analyst's direct `get_news.func` call, which this change does cover); and
  relabelling the daemon's `api_failed` (no decision exists to degrade to).
  Known gap, not closed here: nothing counts the news sentinel across
  cycles, so a feed that stays down now looks like the StockTwits feed did
  (#395) — quiet for weeks — until someone reads the reports or the
  `Optional news_data unavailable` WARNINGs.

- **The perp engine hands the graph Yahoo's spelling of the coin
  (`BTC-USD`), not the bare `BTC`** (#392). The analysts carry the word
  they are given to the yfinance-backed tools unchanged, and on Yahoo
  Finance a bare `BTC` is the NYSE-listed Grayscale Bitcoin Mini Trust:
  `normalize_symbol` leaves a plain upper-case word alone because it is a
  legal equity ticker. Across paper runs 7–9 the instrument identity came
  back as the ETF's name on every cycle, the market analyst's verified
  snapshot as the ETF's ~US$37 daily closes on a third of the recorded
  cycles (the reports then argue about the "discrepancy" with the perp
  context's five-figure mark), and the ticker news as the ETF's near-empty
  feed. `EngineRun.drive` now spells the coin through
  `common/graph_ticker.py` (`<COIN>-USD`; a bare coin only — a blank, a
  dash, a slash or a space is refused rather than suffixed) before
  `propagate`, and the daemon records the same word in the payload JSON
  beside `coin` as `graph_ticker` (payload-only metadata, not a
  segmentation key: the fact follows `prompt_version`, so no `ai_inputs`
  column carries it). The
  replay's lower graph (`backtest --ask`) reads that key back and puts the
  recorded word in the trader's prompt and the identity line; a payload
  from before the key existed was handed the bare coin, and the replay
  hands the same, so a recorded question replays with the word its cycle
  saw rather than today's. Every routed crypto tool already accepts the
  pair form (`classify_crypto_asset` reads the base off it). Everything
  perp-side — the store's `symbol`, the payload's `coin`, the context
  text's `Coin:` line, the exchange calls — keeps the bare coin.
  `PROMPT_VERSION` is bumped to `phase2-target-v7` (the format block is
  unchanged, so v7's digest is v5's): the analysts' whole input changes
  with the word, and the bump is what puts ETF-fed and bitcoin-fed cycles
  in different regime buckets for `validate` and the scorecard — the first
  bump for a change outside the perp-rendered text. Considered and
  declined: spelling the pair upstream. `normalize_symbol` has no asset
  type and serves equities where `BTC`, `SOL` and `LINK` are real tickers;
  the one upstream seam holding both the word and `asset_type`
  (`TradingAgentsGraph.propagate` / `resolve_instrument_context`) is the
  hottest file in every upstream sync, and the fix would not reach the
  uniswap package's wrapped-token table anyway. The pin in
  `tests/test_upstream_names.py` goes red if upstream ever spells a bare
  crypto word itself, which is when the helper can be retired. Two side
  effects to know at the cutover: the engine's memory log (upstream
  `TradingMemoryLog`, on by its default path unless the environment
  blanks it) keys reflections by the ticker, so the portfolio manager's
  same-ticker "past analyses" block for `BTC-USD` starts empty while the
  three most recent resolved `BTC` reflections — computed against the
  ETF's returns — keep arriving as "cross-ticker lessons" until newer
  entries push them out, and the pending `BTC` entries are never resolved
  again; the engine's own per-cycle state logs, keyed by the same word,
  move from `<results_dir>/BTC/` to `<results_dir>/BTC-USD/`; and a
  file-target (carry) cycle's payload records the key too, although no
  graph runs there.

- **`fred.get_macro_data` checks the caller's `look_back_days` the way the
  fork's vendors do** (#382, the upstream sibling of #380). The entry point
  defaulted only `None` and then subtracted the count from `curr_date`
  unguarded: a string escaped from `timedelta` as `TypeError`, `NaN` as
  `ValueError`, a count past the calendar as `OverflowError` (each wrapped by
  the router as a library failure at ERROR), a fraction opened a window at a
  time of day, zero made a one-day window and a negative count put the
  start after the end. It now calls the kernel's `look_back_window` and
  `window_start_dt` (#381) with `VendorError`, the class its own identity
  check already raises: a non-integer or an unholdable window is refused
  before any request, and `None`, zero and a negative count fall back to
  `DEFAULT_LOOKBACK_DAYS`. Every window inside the floor requests the same
  `observation_start` as before. This is an upstream file; the upstream-sync
  conflict points are the `datetime` import (`timedelta` dropped), the new
  `vendor_common` import, the `look_back_days` Args and Raises docstring
  lines, and the argument-check block at the top of `get_macro_data`.
  Upstream has since moved the file to `dataflows/vendors/fred.py` and
  renamed `curr_date` to `as_of_date` there, with the unguarded lines still
  in place, so the next sync hand-merges this region whatever happens. Four
  tests, nine cases: the non-integer and the unholdable-window refusals (the
  year floor, the subtraction overflow and `timedelta`'s own) with the
  request stubbed to fail, the zero and negative defaults by the
  `observation_start` they request, and one refusal driven through the
  router to pin the WARNING vendor lane.

- **A `look_back_days` the report cannot hold is refused as the vendor's own
  error, in every vendor the same way** (#380). The four fork data-source
  entry points that open a trailing window from the caller's `look_back_days`
  (`sosovalue.get_etf_flow_data`, `farside.get_etf_flow_data`,
  `sosovalue_macro.get_economic_calendar_data`,
  `sosovalue_treasuries.get_btc_treasury_data`) each checked it in their own
  way, and none of them to the end. Two of the four (the macro calendar and
  the treasuries) refused a non-integer as `SoSoValueError`; Farside and the
  ETF flows did not, so a string reached `<=` and escaped as `TypeError`,
  `NaN` reached `timedelta` and escaped as `ValueError`, and a fraction
  opened a window at a time of day. All four then subtracted the count from
  `curr_date` unguarded, so a value past what the calendar holds (roughly
  739,000 days from a present-day `curr_date`, where the result falls before
  year 1, or from a billion up, where `timedelta` refuses the count) escaped as
  `OverflowError`, and a count between about 375,000 and that opened the
  window in years 1–999, whose ISO string `strftime` writes without
  zero-padding on glibc, the deploy and CI platform, so the lexical row
  filters silently emptied the report instead of refusing. Every one of
  the escapes reached the router as a bare built-in, which its catch-all
  lane wraps as a library failure and logs at ERROR, only `timedelta`'s own
  messages (the NaN and the billion-plus refusals) carrying the argument
  into the sentinel and the other two naming nothing the caller could act
  on, where the caller's argument was what was wrong. The checks now
  live in two kernel helpers every entry point calls among its argument
  checks, before any snapshot is loaded: `vendor_common.look_back_window`
  refuses a non-integer (`bool` included) and defaults `None`, zero and a
  negative count, with the same "is not an integer" sentence the two guarded
  vendors already used; `vendor_common.window_start_dt` does the subtraction
  and refuses, with one sentence and the `OverflowError` chained where there
  was one, a window that overflows or opens before `MIN_WINDOW_YEAR` (1000),
  the earliest year the report's dates write as four digits everywhere (a
  rule of the window's own: `curr_date` is only normalised on the way in, so
  a `curr_date` that itself sits before the floor is refused the same way,
  and the sentence names both arguments). Both echo the count through
  `quote_argument` like every other caller argument, which already answers
  a placeholder for an int past the interpreter's digit limit, and both
  raise the vendor's class (`SoSoValueError`, `FarsideError`), which the
  router takes as a vendor verdict at WARNING: the level, the class the
  operator reads, the chained cause and the family's quoted, capped echo of
  the count in place of whatever the built-in's message happened to say are
  the change. For the ETF flows, Farside and the treasuries the
  subtraction thereby moves ahead of the snapshot load and of the
  no-signal return for an unsupported asset, and for Farside ahead of its
  empty-page early return, so the refusal is the same on every path.
  `fear_greed.get_fear_greed_data`, whose window sizes an outbound request
  and is therefore clamped to `MAX_LOOKBACK_DAYS` rather than refused, runs
  the same type check first and keeps its clamp, still silently. The macro
  calendar's look-ahead, the one date sum in the family, stops at the
  calendar's last day instead of overflowing for a `curr_date` within
  `AHEAD_DAYS` (14) of it. Every window inside the floor renders unchanged (the
  one opening on 1000-01-01 still renders with its rows; one more day
  refuses); the inputs whose outcome changes are the ones that used to
  crash, empty the window or, for Farside, the ETF flows and Fear & Greed,
  accept a fractional count, plus an unsupported asset asked with an
  unholdable window, which is now refused for the window before the
  no-signal sentence is reached (a call wrong in both arguments is likewise
  refused for the window first). Fifteen tests pin it: through each public
  entry point with the fetch stubbed to fail (so the refusal is proven to
  precede it), the treasuries empty-snapshot path, the year floor from both
  sides with the rows asserted, the calendar's last day, and the two kernel
  helpers directly, including the chained cause, the echoed count, the
  digit-limit placeholder and the pre-floor `curr_date`.

- **`contrib/dashboard`: the `history/` directory keeps its setgid bit.** The
  exporter made it `2750` by name, and a chmod that names the bit has the
  kernel drop it for a user outside the directory's group (trader is not in
  `dashboard`), so the files written there took the trader group and the
  page's account could not read them (`not readable (PermissionError)` on
  every history row). The directory is now made `750` and not chmod'ed
  when its bits are right (the kernel clears the bit on any chmod by a user
  outside the group, whatever mode it names), so the setgid it inherited
  from the status directory stays; the test models that kernel rule and
  holds the bit across two ticks. RUNBOOK section 1.1 has root make
  `history/` 2750 too. A host that already has the
  directory: `chmod g+s /home/trader/status/history` and `chgrp dashboard`
  its files once (RUNBOOK section 7.6).

### Added

- **`contrib/dashboard`: history curves (dashboard plan PR 5).** Each tick the
  exporter now harvests the numbers a line's document carries in its tail
  (`history.py`: the perp run's account equity and position notional by
  snapshot; a Uniswap run's value by bar; the carry sleeve's net,
  its running total, perp and spot equity by day; the host's disk, memory and
  load, one sample per tick) and carries one history per line and one for the
  host on under `history/` (`history/<line>.json`, `history/host.json`;
  directory 2750, files 0640, compact JSON): a point is appended when its
  instant is later than the series' last (a tail seen twice adds nothing, an
  overlapping one fills the gap), the oldest fall off past
  `history.max_points` (4000), the host is thinned to one sample per
  `history.host_sample_minutes` (30; about 83 days), the carry series are replaced by the
  report's whole span each tick (a day is revised after the fact), and a
  tick that adds no point rewrites nothing. A history belongs to a run and
  starts afresh on a segment switch. A history file this build cannot read
  is left untouched and named in `exporter.json` (`lines[].history_error`,
  `host_history_error`; the page reddens the exporter's card; `export` prints
  `history not kept:` to stderr), and so is one that cannot be written or a
  directory that cannot be made — the tick's ping and `exporter.json` still
  follow. A history's points are instants and plain decimal digits and
  nothing else, and the `Series` type refuses anything not spelled so, not a
  calendar instant, past float's range or out of order, so what the exporter
  builds is what the reader accepts and the page parses
  (`tests/test_history.py`). The page's `/line/<name>` now ends in one inline
  SVG chart per series (`app/charts.py`: time on the x axis, the series'
  extremes to two decimals and the first and last instants labelled, a long
  series thinned to a point per pixel), with a `history` row naming the run, the depth and when
  a series last changed, appended after the card is built so it shows even
  when the line's document could not be read; a new `/host` page does the
  same for the host (the overview's host card links to it). A missing or
  unreadable history is a warning row, never a red card. `history` joins the
  reserved line names; `files.read_json_object` and `times.span_text` are
  the one JSON-object reader and the one span text the exporter and the page
  now share.
- **`contrib/dashboard/app`: the read-only status page (dashboard plan PR 4).**
  `python -m contrib.dashboard.app --status-dir <dir>` serves the exporter's
  documents as one web page — FastAPI and Jinja, no script anywhere, the one
  stylesheet from the repo — on a loopback port for `tailscale serve` to front
  (plan D1; any other `--host` is refused). The overview is one card per line
  of `exporter.json`'s index (never a glob of the directory), the alerts
  holding, the host and the exporter's own tick; every card shows its document's
  `generated_at`, is marked stale past `--stale-minutes` (6, three ticks) with
  a banner when the exporter itself is, and is bad when a condition holds about
  it, its line was not read, or its document is not shaped as this build reads
  it (the card names the exception's class; the page stays up). `/line/<name>`
  adds the tables: cycles, fills, snapshots and events for a perp run;
  decisions, reason codes and the store for a Uniswap run; days, weeks and
  sidecar problems for the carry sleeve. Every text shown is masked again for a
  `0x` hex and cut at 300 characters, and a model's text is escaped. A red row
  without a rule behind it (a failed last cycle, a carry light the exporter has
  no rule for) reddens its card too. `GET` and `HEAD` only, anything else `405`
  before routing; CSP `default-src 'none'; style-src 'self'; base-uri 'none';
  form-action 'none'; frame-ancestors 'none'`, `nosniff`, no referrer,
  `no-store` (the stylesheet `no-cache`); FastAPI's interactive docs are off. On the host it runs as the `dashboard` account from its own
  archive copy and venv (`schedule/install-web.sh`; `schedule/dashboard-web.service`
  hardened: `ProtectHome=tmpfs` with only the status directory, its code and
  its venv bound read-only, no capabilities, loopback only). The installer
  keeps the tree and the unit file root-owned (the account reads them, pip
  writes only its venv), verifies the unit where it is staged, probes the page
  with curl, and restores the previous tree and unit file if any step after
  the stop fails; `deploy.yml` re-runs it when the unit is enabled (after
  starting the exporter's timer again). Dependencies are pinned in
  `contrib/dashboard/requirements.txt`, every wheel of each release by sha256
  (`schedule/pin-hashes.py` writes them from PyPI), and the installer and the
  CI job install with `--require-hashes`, so a wheel the index replaced under
  a pinned version is refused and the installer restores the previous page
  (#366). pip hashes only what it downloads, so the installer remakes the
  venv whenever `requirements.txt` differs from root's record of the last
  install that went live (the venv in use is set aside and restored by the
  rollback; the record is written only after the probe, so a run that rolled
  back is followed by a rebuild), and CI passes `--force-reinstall`;
  `deploy.yml` turns a hash refusal into an `::error` on the run (every
  other installer failure stays a warning). The installer now refuses a
  `python3` older than 3.11 (`PYTHON=` to point at another): the pinned set
  was resolved on 3.12 and holds no `exceptiongroup`. `tests/test_web.py`
  skips without them
  and is required in CI (`DASHBOARD_WEB_TESTS=required`). The hex mask the
  exporter's readers used is now `contrib/dashboard/text.py`, shared with the
  page; the test fixtures carry the packages' nested shapes (Uniswap metrics,
  decisions and valuations; carry span and weeks) and the schema pin holds them.
- **`contrib/dashboard`: the status exporter and e-mail alerting (dashboard plan PR 3).**
  A new package, `python -m contrib.dashboard export`, run by a systemd timer every
  two minutes on the trader account (`contrib/dashboard/schedule/`). One tick reads
  each configured line's document by running that line's own command from the
  line's checkout with the line's python (`contrib.hyperliquid_perp status --json`
  for a perp run, `contrib.uniswap_v3 status --json` for a Uniswap run,
  `contrib.carry report --json --handoff` for the carry sleeve) — the package
  imports none of the three, so the Uniswap checkout stays its own at its own
  commit, the packages' no-neighbour-imports-me tests stand, and the package
  graph gets a `dashboard: {core}` row — adds the host's facts (`systemctl show`
  per unit, each checkout's commit, disk, memory, load, the journal's error count
  per unit when readable), writes it all under one status directory (atomic,
  mode 0640, for the `dashboard` group: `<line>.json` verbatim, `host.json`,
  `alerts.json`, `exporter.json`, its own `alerts-state.json`) and mails the
  operator on a change of state only: a condition raised or cleared (unit down
  or failed, decision overdue, lease or export stale, safe mode, Uniswap clock
  behind past the visit window or ahead or never decided, carry handoff stale or
  unreadable, the report's `held by D5` light on its newest day, disk or memory,
  a line that could not be read — `store_damaged` when the perp `status` exited
  5), a kill-switch or safe-mode row first seen (the refresh rows never), and
  one digest a day at 03:30 UTC. Thresholds (decided 2026-10-14) are the YAML's;
  the Hyperliquid progress rules are judged only while the daemon's unit is
  known to be active and never while the segment-switch marker is present,
  and what a tick cannot judge — a line whose document could not be read or
  whose rules failed, a unit `systemctl` could not show — keeps the
  conditions it held, so a failed look never mails a false all-clear. A letter
  names only which line, what state and when (`tests/test_mail.py` holds that no
  decimal text or hex of any document reaches one); the account is SMTP 587
  STARTTLS from the repo-root `.env`'s `DASHBOARD_*` names (nothing else in the
  file is read; a refusal names the name, never a value); an optional
  healthchecks.io URL is pinged each tick, `/fail` when a letter could not be
  sent, and an unsent letter stays pending for the next tick. `check` reads and
  judges without writing or mailing, `test-mail` proves the account.
  `tests/test_schema_pin.py` reads the three packages' `status.py` as text and
  holds the exporter's known schema versions and its test documents' field
  names to them. README, a RUNBOOK (install, the alert table, segment switches),
  the example config; CI's autoresearch job and `deploy.yml` run the suite.
  A tick that could not send a letter (or whose server refused a recipient)
  exits 3, so the unit shows as failed, and `exporter.json` carries the tick's
  `duration_ms`; `deploy.yml` holds the exporter's timer across the daemon
  restart.
  Known trade-offs: a Uniswap read that fails is `exit 1` whether the run is
  missing or the store is damaged (the stderr line tells, in `exporter.json`);
  a condition that flaps across a threshold mails each flip (no hysteresis);
  a digest hour the host sleeps through is skipped for that day; the event
  tails are the `--recent` rows, so more than ten new rows between two ticks
  lose the oldest; a daemon crash-looping under `Restart=on-failure` may mail
  each flip until systemd gives up.
- **`status --json` for `contrib/uniswap_v3` and `report --json` for `contrib/carry`
  (dashboard plan PR 2b).** Each package now has a `status.py` reading model as
  the Hyperliquid package has. Uniswap: `status` reads the store, and the run
  when `--run-id` names one, into a frozen `Status` (the pools' extent, the
  latest bars with their flags, the verdict and target coverage; the run's
  header, decided bars by outcome, the paper clock state, holdings and value,
  the return, drawdown, turnover and costs as `report` measures them, the
  verdicts seen, and the latest decisions with what each saw and what the
  store now holds, plus what only `report` said: the reason codes behind
  the skipped, rejected and partial decisions, the bars decided on readings
  not final yet, and a tail of the run's valuations); the lines `status` has
  always printed are now rendered from that model (unchanged, the existing
  tests pin them, except that a decision reason and a metrics error are now
  masked and cut in the lines as well), and `--json` prints the same model
  as one ASCII document with `schema_version` (1) and `source: uniswap_v3`
  first, `Decimal` as exact text, instants as `2024-01-01T00:00:00Z`. A
  decision reason and a metrics error are masked for a `0x`-prefixed 20- or
  32-byte hex and cut at 1000 characters; from the run config snapshot only
  the strategy name, the quote, the verdict source and the traded symbols
  are copied out. The model classes with a pairing to guard refuse it in
  `__post_init__`, as the Hyperliquid model does. The shared
  helpers `report` also uses (`measured`, `run_header`, `decided_span`,
  `outcome_counts`, `verdicts_seen`, `reason_code_counts`,
  `unsettled_count`) live in `status.py`; the line helpers
  `one_ascii_line` and `counts` live in `domain/text.py` and `after` beside
  `utc_text` in `domain/times.py`. Carry: `report --json` prints the report as one document
  (`source: carry`) whose envelope names the two runs and the span: each UTC
  day with both legs, the delta and basis, the cycle kinds, the stance, D5,
  and its lights; the unreadable sidecars; the ISO weeks; the span; and,
  with `--handoff <file>`, the coordinator's latest handoff (what the legs
  act on and the reading it was decided from, not its `params` or `equity`)
  or why it could not be read. The span totals are one value
  (`report.span_totals`) that both the last line and the document read; a
  light's sentence, an unreadable sidecar's reason and a handoff error are
  masked and cut as the other documents are, and a problem names the
  sidecar's file, not where the host keeps it. Each package's document
  keeps its own ISO-8601 UTC instant spelling (Hyperliquid the store's
  `+00:00` text, with the clock's microseconds when it has them; carry
  `+00:00` to the second; Uniswap `Z`); a reader parses all three with
  `datetime.fromisoformat` (the `Z` form on Python 3.11+, or after replacing
  the `Z` with `+00:00`). Every tail in the three documents is in the order
  its lines print it (Uniswap's and carry's oldest first, Hyperliquid's
  newest first; Uniswap's document-only `recent_valuations` oldest first
  too). The `/paper-status` skill reads the three
  documents instead of ad hoc SQL.

- **`contrib/hyperliquid_perp status` (dashboard plan PR 2a).** A report-only
  subcommand, `python -m contrib.hyperliquid_perp status [--run-id <id>]
  [--db <store>] [--json] [--recent N]`, that reads one run's store in a single
  read transaction (no lease, no migration; the daemon need not stop) into a
  frozen model, `status.RunStatus`: the scheduler row (last and next decision,
  the in-progress attempt, the lease heartbeat, the export / replay /
  config-drift breadcrumbs, the safe mode the run is in), the decision attempts
  by status (the four statuses always present, zero-filled) with the latest N
  and their `ai_outputs` verdicts, the `(model, prompt_version)` buckets of
  the prompts built, the ledger with the latest account snapshot and the
  latest N snapshots, the current positions with their SL/TP and mirrored
  liquidation price, the latest N fills, and the tails of the kill-switch and
  safe-mode event logs. `--run-id` left out reads the run whose
  `scheduler_state.updated_at` is newest (the one running, or the last that
  ran). By default it prints one `key: value` line per fact plus one line per
  recent cycle, fill and event, with model-written text folded to one line and
  cut short; `--json` prints the same model field by field (`dataclasses.asdict`
  is the whitelist), `Decimal` as exact text, instants as the store's ISO-8601
  UTC text, `schema_version` (1, scoped to `source: hyperliquid_perp`) first.
  Nothing from the run's config is copied out, and tests pin that the document
  names no field like a key, secret, password, mnemonic or address, carries no
  32-byte hex value and no float. The free-text columns (an attempt's error
  message, the breadcrumbs' errors, the safe-mode reason and the events'
  reason / detail / error, a verdict's reasons, a fill's reason) have any
  `0x`-prefixed 20-byte or 32-byte hex folded to its first six and last four
  characters, since an exchange refusal names the wallet it refused, and are
  cut at 1000 characters (the store keeps them whole). Impossible states are
  refused rather than defaulted — a run without its ledger row, a half-written
  safe-mode trio or breadcrumb, a position whose size and entry price
  disagree, a decided cycle without its verdict, an amount that is not a
  finite number — while vocabulary words the build does not know pass
  through. The default run is meant for a store one daemon writes; a store
  holding two runs needs `--run-id`. The SQL is nine new readers (eight run-scoped, one store-wide
  for the default run) in their tables' `persistence/repository` modules, so
  the layering ratchet on SQL sites outside `persistence/` is unchanged. Exit
  codes as `validate`: 0 printed; 1 a store or run that does not exist, a
  schema this build must not open, or no `--run-id` in a store no daemon has
  scheduled in; 5 a store that cannot be read as a database or holds a state
  the model refuses; 2 unexpected.
  Known trade-offs, left as they are: the one-line text fold duplicates the
  Uniswap CLI's (the Uniswap package may not import `contrib/core`); the
  mask matches exactly 20 or 32 bytes of `0x` hex, so a longer run shows its
  tail; `safe_mode_events[].released_by` is an operator-typed name and is
  read unmasked; a live run's kill-switch tail is mostly refresh rows, which
  a poller filters by `event_type`.

- **Secret scanning.** A new workflow, `secrets.yml`, runs gitleaks 8.30.1
  (the release binary, checksum-verified) over every commit of the history
  with `--redact`, on a push to any branch and on every PR. It does not gate
  `deploy.yml`. Its job, `gitleaks (every commit)`, is a required status check
  on `develop` and `main`. `.gitleaks.toml` keeps gitleaks' default rules and
  adds the three credential shapes this repo holds that they miss: a 32-byte
  hex key assigned to a private/secret field or an agent/wallet/signer key
  field (the Hyperliquid agent key), an OpenRouter key, and an Alchemy or
  Infura RPC or websocket URL with its key in the path. Before the scan, the
  job runs `.github/gitleaks_selftest.py`, which checks by rule id that each
  custom rule flags a freshly generated fake credential of its shape, that
  two canaries only the default rules know (a GitHub token, an AWS key id)
  are still flagged, and that block and transaction hashes are not. The four
  findings the default rules raise on the history, two of them in upstream
  commits this fork's CI never fetches, are reviewed false positives (test
  placeholders and a variable name), pinned one by one by fingerprint in
  `.gitleaksignore`, whose header also says what to do about a real leak
  (rotate first, then pin) and about squash merges. The repo installs no
  local hook; to scan before each commit, add a `.git/hooks/pre-commit` that
  runs `gitleaks git --pre-commit --staged --redact` (gitleaks on PATH, the
  version `secrets.yml` pins). `payloads/` is now gitignored.

- **`contrib/carry report`, the sleeve's schedule, and the deployment (carry
  plan PR 4).** The last of the four. `python -m contrib.carry report --coin
  ETH --perp-db … --perp-run-id … --spot-db … --spot-run-id …` reads the two
  legs' stores (read-only, through `sqlite3` alone as before) and the perp
  run's `<payload>.handoff.json` sidecars, and prints each UTC day of the
  span: the perp leg's posted funding, fees and last cycle-end position; the
  spot bar's decision, holding, swap cost (what went in less what came out
  at the bar's prices) and gas; the hedge's net exposure in the coin and the
  spot-close-to-mark basis; how the perp cycles ended (`applied`, `pending`,
  `unusable`, `no_decision`, `engine`, with the gate's refusals counted);
  then each ISO week and the span. The plan's lights print under the day:
  `delta` when the legs differ by more than 10% of the larger (D7, read in
  quantity so the two instants' price gap cannot light it), `held by D5`
  when a leg maintained for want of a usable document three days running
  (a `pending` cycle is the schedule, not a fault), `one-legged`,
  `different documents` (the spot target's digest is not among the day's
  sidecar digests), `no sidecar`, `silent day` (neither leg acted on a document)
  and `sidecar not read`. A file-target cycle the decision contract refused
  (an off-grid margin, stored as `invalid_output`) counts as applied and
  refused by the gate, and the gate's word is read through the perp
  package's `RiskAction`, so an unknown word refuses the report rather than
  passing as approved. The report changes nothing and exits 0 with lights
  (`grep ALERT`). `contrib/carry/schedule/` ships the
  coordinator's `carry-signal.sh` (settings in a gitignored
  `carry-signal.local.sh`, one retry five minutes after a failure through
  `Restart=on-failure` rather than a second timer time, so a successful
  run is never rerun and the two legs never read two versions of one
  day's file), its 23:50 UTC timer, and `hl-paper-carry-eth.service`, a
  second perp paper daemon with its own config, store and run id; the
  deploy workflow runs the package's tests and restarts that daemon while
  its unit is enabled (one the operator disabled stays down). The uniswap visit script now runs two chains
  that do not stop each other — a carry chain first (`target` then the
  carry run's `paper`, opted into with `RUN_CARRY`; two quick commands the
  perp leg's timing depends on), then the judge chain as before — so a
  judge outage cannot take the carry leg down nor a missing handoff the AI
  run; the visit's exit code is the first that was not 0, in run order. `contrib/carry/RUNBOOK.md` carries the host layout, the three
  settings files, the units' install, the first day's order of operations
  (coordinator, perp daemon, spot run, timer), the daily checks, what each
  light means and how to stop. The stale-document policy, the handoff
  schema and the venue packages' decision paths are unchanged.

### Fixed

- **`paper`, `live` and a `live-smoke` run (real or `--dry-run`) now exit 5
  with `store integrity failure` on a `--db` that is not a SQLite database,
  as every other subcommand does** (`contrib/hyperliquid_perp/cli/_common.py`,
  `cli/__init__.py`, issue #362). The owning commands opened the store
  through `_open_run_or_exit` / `_open_existing_db` with no handler for the
  plain `sqlite3.DatabaseError` a file that is not a database (or a corrupt
  one) raises — the path guards narrow themselves to `OperationalError` —
  so it reached `main`'s last resort: a traceback, `fatal: unexpected
  error`, exit 2, which a supervisor restarts on forever. The two shared
  opens now turn a broken store (`is_store_integrity_error`: not a
  database, corrupt, or a disk that fails under the open's schema read)
  into `StoreIntegrityFailure`, which `main` catches once as the exit-5
  verdict; every other `sqlite3.Error` propagates as before (a command's
  own rule, or the exit-2 traceback). The report-only and deferred opens
  write nothing and no lease is taken; `safe-mode`, which migrates on open,
  reports a corruption its migration meets the same way (a corruption first
  met by the lease-held migration of `paper` / `live` / a real `live-smoke`
  run is still the exit-2 traceback — a known gap). The verdict helper is
  now public (`cli/_common.store_integrity_failure`) so `main` can print the
  one wording. The CLI docstring, RUNBOOK §3, RUNBOOK-live §3.4 and §4 name
  the code.

- **`live-smoke --gate-status` and `safe-mode` now exit 5 with
  `store integrity failure` on a `--db` that is not a SQLite database, as
  `export`, `validate` and `status` do** (`contrib/hyperliquid_perp/cli/smoke.py`,
  `cli/safe_mode.py`, `cli/_common.py`, issue #359). Both opened the store
  outside any handler, so a file that passes the path guards but is not
  SQLite (or is corrupt) raised `sqlite3.DatabaseError` up to `main`'s last
  resort — a traceback, `fatal: unexpected error`, exit 2, the "tool bug"
  code. The three-way rule `export` settled on in #357 now lives in
  `cli/_common._sqlite_error_exit` and all three commands route through it:
  a store that is itself broken (`is_store_integrity_error`) is the exit-5
  verdict; what SQLite refuses for a reason outside the store — the new
  `persistence.db_types.is_store_refusal_error`: BUSY, LOCKED, PROTOCOL,
  READONLY, PERM, FULL, CANTOPEN by result code (before Python 3.11 an
  error carries no code, and any `OperationalError` that is not the
  integrity verdict counts — so on 3.10 a tool bug such as `no such
  table` reads as this exit 1, not as exit 2), for `safe-mode`
  also under a `--release` /
  `--stamp-case` write, where a hint says nothing is recorded unless
  `--status` shows it — is the named exit 1 (`live-smoke --gate-status
  failed — …` / `safe-mode failed — …`); anything else, `no such table`
  included (`OperationalError` is also SQLite's generic error class), is a
  tool bug and keeps the exit-2 traceback — in `export`'s
  `--backfill-format-fingerprint` pass and under its CSV read-out too,
  which named every non-broken `sqlite3.Error` as their exit 1 until now
  (the read-out through `ExportError`'s cause; the wrapper is re-raised
  with the cause chained). `_store_integrity_failure`
  moved from `cli/offline.py` to `cli/_common.py` with it. `safe-mode` is not
  report-only (it migrates on open and writes), so its exit 5 says the
  diagnostic could not read the store, not that a ledger it checked failed.
  The CLI docstring and RUNBOOK-live (§3.4 table, §6) name the code.

- **`export` now exits 5 with `store integrity failure` on a `--db` that is
  not a SQLite database, as `validate` and `status` do**
  (`contrib/hyperliquid_perp/cli/offline.py`, issue #357). The store open in
  `_cmd_export` sat outside any handler, so a file that exists and passes the
  path guards but is not SQLite (truncated, corrupt, another format) raised
  `sqlite3.DatabaseError` up to `main`'s last resort: a traceback,
  `fatal: unexpected error` and exit 2, the "tool bug" code, while the two
  other report-only commands give the same file the exit-5 "investigate the
  store" verdict. The open now sits in the `sqlite3.Error` handler those
  commands use, and an `ExportError` whose cause is a `sqlite3.Error` (the
  store failing while the CSVs are read out — `export_run` wraps every
  failure for the daemon's `export_failed` log) takes the same verdict;
  an `ExportError` over an unknown run is still exit 1, and so is a lock
  held past `busy_timeout` wherever in the command it hits (the open, the
  backfill pass, the read-out). The verdict is positive and told by
  SQLite's result code, not by exception class —
  `persistence.db_types.is_store_integrity_error`: IOERR (the whole
  family, shm/lock sub-codes included), CORRUPT, NOTADB; before Python
  3.11 the bare `DatabaseError` class or the words `I/O error` — because a
  failing disk is an `OperationalError` like a lock, a read-only file or a
  full disk, and an `OperationalError` the classifier does not know was a
  named exit 1, never the verdict (a `sqlite3` error that is neither — a
  tool bug — kept the exit-2 traceback at the open) — #359 then narrowed
  the exit-1 arm to the refusal codes in every lane, see its entry. So under
  `--backfill-format-fingerprint` a corrupt store or a failing disk now
  reaches the exit-5 verdict, while a lock, a file that denies the write
  and a full disk keep the pass's named exit 1 (issues #210 / #235: a
  permission never reads as a broken ledger). The verdict's wording and
  code live in one helper (`_store_integrity_failure`) that `validate` and
  `status` route through as well, and the backfill branch is its own
  function (`_backfill_fingerprints`). The CLI docstring, RUNBOOK §6 and
  SETUP name the code. `live-smoke --gate-status` and `safe-mode` opened
  the store outside any such handler and kept the exit-2 lane for a
  non-SQLite `--db`: fixed in #359, the entry above.

- **A crypto cross such as `ETH-BTC` or `BTC-EUR` now gets a no-signal answer
  instead of its base's USD report** (`tradingagents/dataflows/symbol_utils.py`,
  issue #351). `classify_crypto_asset` took the base before the dash and
  ignored the quote, so `get_futures_basis("ETH-BTC", …)` served CME Ether's
  basis against `ETH-USD`, and the ETF-flow, treasury, Deribit, whale and
  CFTC vendors did the same through the shared classifier (PR #350 widened
  this to ETH crosses). A quote that is another crypto base (or a wrapped,
  staked or exchange-alias name for one: `WBTC`, `WETH`, `CBBTC`, `STETH`,
  `XBT`), a non-USD fiat currency or a euro stablecoin (`EURC`, `EURT`) now
  makes the pair a cross, answered `(None, False)` and never proxied. Only
  the quote's first alphanumeric run is read, so a settle or venue tail
  (`ETH/BTC:BTC`, `BTC-EUR=X`) or stray whitespace does not hide it. The
  rule is a deny-list, so venue suffixes and stablecoin quotes
  (`BTC-PERP`, `ETH-USD-SWAP`, `ETH-DAI`) still resolve to their base, and
  undashed crosses (`ETHBTC`) stay no-signal as before. The no-signal text of
  the deribit, farside, sosovalue, treasury and whale vendors now lists a
  cross among its reasons next to a stablecoin and an unrecognized symbol.
  The live runs pass `BTC`, `BTC-USD` and `ETH-USD` and see no change.

- **The env-overlay tests no longer leave their last `TRADINGAGENTS_*`
  overlay in the process-wide `DEFAULT_CONFIG`** (`tests/conftest.py`,
  `tests/test_env_overrides.py`, `tests/test_llm_max_tokens.py`,
  `tests/test_llm_max_retries.py`, issue #346). The `_reload_with_env`
  helper in each of the three files reloaded `tradingagents.default_config`
  under a patched env and never reloaded it back, so whichever test ran
  last won: after `tests/` the module carried `max_tokens="8192"`, and a
  perp CLI test that expects the 16384 default
  (`test_build_engine_config_completion_cap_never_uncapped`) failed whenever
  the two suites shared one pytest process, as the local pre-commit run
  does when a contrib change makes it run both (CI collects only `tests/`,
  so it stayed green). The three helpers are replaced by one
  `reload_default_config` fixture that snapshots the env at setup and, on
  teardown, restores it and reloads the module once more. Two
  self-contained tests pin the teardown: one drives `restore()` after an
  overlay, one with a sibling `monkeypatch` that outlives the fixture (one
  var set before the reload call, one after). Test-only change.

- **The Bedrock client no longer lets langchain-aws force a `tool_choice` the
  Claude 5.5 generation rejects** (`tradingagents/llm_clients/bedrock_client.py`,
  `capabilities.py`, issue #344). The #338 fix covered OpenRouter and the
  native Anthropic client; on Bedrock, langchain-aws infers forced tool use
  for every Claude but a thinking-enabled 3.7 or 4.x, so structured output on
  `us.anthropic.claude-sonnet-5-5-*` and the like would
  still be forced; Anthropic's API answers that with a 400, and the agent
  would run on the free-text fallback. The capability table now reads
  Bedrock's spelling of these models (a model ID with or without a
  cross-region inference profile prefix, or an inference-profile or
  foundation-model ARN; an application inference profile names no model and
  keeps the default), and for a model it marks as not taking `tool_choice`
  the client constructs langchain-aws with
  `supports_tool_choice_values=("auto",)`, whose structured-output path then
  binds the schema as a tool without forcing it. Other Bedrock models are
  constructed as before. Not tried against Bedrock itself.

- **Structured output no longer forces a `tool_choice` the Claude 5.5
  generation rejects** (`tradingagents/llm_clients/capabilities.py`,
  `anthropic_client.py`, issue #338). Sonnet 5.5, Opus 5.5 and Fable 5.1
  answer a `tool_choice` of type `tool` or `any` with a 400, so every
  structured call of the Research Manager, Portfolio Manager, Trader and
  Sentiment Analyst on those models failed first and ran on the free-text
  fallback, with two warnings per call. Through OpenRouter
  (`anthropic/claude-sonnet-5.5` and the like) the capability table now
  marks these models as not taking `tool_choice`, so the schema binds as a
  tool with the choice left to the model, as DeepSeek's thinking models
  already do. On the native Anthropic client, whose function-calling mode
  forces the tool, these models take Claude's structured outputs
  (`method="json_schema"`, the `output_config.format` request field) instead;
  `langchain-anthropic` sends that shape from 1.3.2, now the floor. Later
  versions of each family inherit; Haiku and other publishers' namespaces
  keep the default.

- **`contrib/uniswap_v3`: `lightsail-install.sh` clones with the Hyperliquid
  checkout's deploy key** (`schedule/lightsail-install.sh`, issue #340). The
  first install on the Lightsail host failed at the clone with `Permission
  denied (publickey)`: the script took the Hyperliquid checkout's origin URL
  but not the `core.sshCommand` that checkout reaches it with, and the trader
  has no `~/.ssh/config` to fall back on. A clone of that origin now passes
  the setting with `git clone --config`, so it is in the new checkout before
  its first fetch and stays for every fetch after; a checkout from before
  this gets it at its next upgrade when it has none, and one set by hand is
  left alone. It is copied once, not kept in step. A `REPO_URL` other than
  that origin carries no key. RUNBOOK §0.1 says so.

- **`live --run-id` no longer exits 2 when the safe-mode read after the
  shutdown sweep fails** (`contrib/hyperliquid_perp/cli/live.py`, issue #308).
  The read behind the `safe_mode:` summary line had no guard, so a raise
  there reached the last-resort handler: exit 2, `fatal: unexpected error`,
  no `safe_mode:` line and no exit line. The read is now guarded. When it
  fails the line reads `safe_mode: unknown`, stderr gets a WARNING that
  carries the exception, and the exit is classified as usual. `--loop`
  exits 4 with a new reason, `ExitReason.LOOP_SAFE_MODE_UNREADABLE`, unless
  an earlier reason in `classify_exit` already applies. The one-shot does
  not read the latch, so its exit code is what it would have been with the
  read answered. phase3-spec §18.2 rule 8 and RUNBOOK-live §2 and §4 say so.

- **`live --run-id` without `--loop` no longer exits 0 after keeping SL/TP
  behind a failed exit-time safe-mode read** (`contrib/hyperliquid_perp/live/shutdown.py`,
  issue #303). When the startup verdict passed, the exit-time safe-mode read
  failed and the account held a position (or the position could not be read
  either), the §18.2 sweep kept the resting SL/TP and the command still
  exited 0 with "startup recovery passed — a live loop can start from this
  state". `--loop` has its own reason for this,
  `LOOP_KEPT_ON_UNKNOWN_SAFE_MODE`, a 4. The one-shot now has one too,
  `ExitReason.ONE_SHOT_KEPT_ON_UNKNOWN_SAFE_MODE`, also a 4, and its last
  stderr line names the failed read. A failed read over a book read flat
  keeps nothing and adds no 4 of its own. phase3-spec §18.2 rule 8 and
  RUNBOOK-live §2 say so; RUNBOOK-live §2 also says what a re-run does to
  the kept SL/TP.

- **The prompt's last-fill age no longer prints `0.0 hours` for a fill under
  three minutes old** (`contrib/hyperliquid_perp/domains/perp/prompt_context.py`,
  issue #288). The Position section's `Last fill: ... (N before the as-of time
  above)` clause rendered the gap between the fill and the context's as-of at
  a fixed `%.1f` hours, so a fill inside the last three minutes before a 4h
  close — an SL/TP, or a resting maker order filling just before the bar —
  read as "0.0 hours before" in the next cycle's prompt: no gap, in a clause
  whose job is to size one, read by the model, which has nowhere else to
  recover the number from. It now renders through `common.instants.gap_label`,
  the unit-picking rule `macro_trend` and `research_signal` already use, so
  the same fills read "2.0 min before", "59.0 s before", "1 ms before", and a
  twelve-hour-old fill reads "12.0h before" rather than "12.0 hours before".
  The "after the as-of time above" side is unchanged, and so is every other
  line of the section. Because the context's wording moves, `PROMPT_VERSION`
  moves with it, to `phase2-target-v6`, as RUNBOOK §4 asks for a context or
  format change of shape OR wording; the format block itself is unchanged,
  so v6 carries v5's digest, as v4 carried v3's. `ai_inputs.prompt_version`
  therefore marks the boundary in the data. Whether the deploy that carries
  it crosses the running paper segment on that key or opens a new run-id is
  RUNBOOK §4's call at deploy time.

### Changed

- **`contrib/core`, a floor every contrib package shares** (dashboard plan
  PR 1). Five strategy-free modules moved out of
  `contrib.hyperliquid_perp.common`: `atomic_io`, `decimal_context`,
  `digest`, `enum_guard` and `instants`. No re-export is left behind; every
  importer, in every package and its tests, now imports `contrib.core.<module>`.
  `sidecar` stays in the perp package, because its contract is the perp
  input payload's. The decodable epoch-ms range (`MIN_EPOCH_MS` /
  `MAX_EPOCH_MS`) moved from `common.constants` into `contrib.core.instants`,
  derived beside the decoder it describes: the second spelling of the epoch
  existed only because the config loader's import closure could not reach
  `instants`, and core sits outside that closure. The values are unchanged,
  and so is the moved code, so this is not a segment point for any paper
  run. A new test, `contrib/tests/test_package_graph.py`, holds the graph
  between the packages: each package may import only the
  packages its row in `ALLOWED` names (a package without a row, or a
  directory of sources without an `__init__.py`, fails), `contrib.core`
  imports the standard
  library only, and which perp subpackages each other package reaches into
  is frozen as of 2026-10-12 and can only shrink. CI's autoresearch job and
  `deploy.yml` now also run `contrib/core/tests` and `contrib/tests`, and
  mypy checks `contrib/core`. The perp RUNBOOK, RUNBOOK-live and SETUP test
  gates also run those two directories. Left as they are, by decision:
  autoresearch, replay and carry still reach `contrib.core` through their
  `upstream.py` funnel (to be revisited when the exporter package arrives),
  `paper.scheduler` still re-exports `parse_instant` for its two test
  callers, and the graph test is not a required check.

- **The CME futures-basis and CFTC positioning tools serve Ether beside
  Bitcoin** (`tradingagents/dataflows/cme_basis.py`,
  `tradingagents/dataflows/cftc_cot.py`, the two `crypto_data_tools`
  wrappers, both analysts' hints, `interface.py`, `default_config.py`,
  README). Each module now carries a `CONTRACTS` table with one contract per
  asset — Yahoo `ETH=F`/`ETH-USD` beside `BTC=F`/`BTC-USD`, and the CFTC's
  50-ETH standard Ether future (code 146021) beside the 5-BTC one — and
  `SUPPORTED_ASSETS` is that table's keys, so `ETH` and its pair forms get
  their own report (`## CME Ether Futures Basis — ETH`, `CME Ether futures
  (ETH)`), any other symbol still gets the no-signal sentence, now naming
  both, and neither asset is ever a proxy for the other. The method, the
  bounds and the scale are shared on measurement rather than assumed: over
  the same 729 days of hourly history (2026-10-12) Ether's basis rounds to
  the same scale as Bitcoin's (a 7-day change under about 3 annualized
  points on three days in four, a reading within about 1.5 points of its own
  7-day median, the same pre-expiry drift), and in the CFTC series leveraged
  funds were net short and dealers net long in 52 of the last 52 Ether
  reports too, so `CARRY_NOTE` holds for both. The Ether COT series is
  cached in its own `cftc_cot_eth.json`; a fixture of eight real Ether rows
  pins the parse and the report; the cache payload now carries its contract
  code (`CACHE_SCHEMA` 2), so a file holding the other series' rows is
  rejected, a Socrata answer carrying another contract's rows is refused
  before it is parsed, and the loader's logs and its `DATA_UNAVAILABLE`
  sentinel name the coin (`CFTC COT BTC`, was `CFTC COT`). **Input-surface
  change for the `uniswap_v3` AI judge**, which rates `ETH-USD` beside
  `BTC-USD`: for ETH both analysts gain a report they used to be told was
  BTC-only, so a paper run that reads this build starts a new input
  segment. The hyperliquid paper-BTC run's reports are byte-identical, as
  are the judge's BTC-USD ones; what their analysts do see change is
  wording — the two tools' descriptions and argument texts (`'BTC' or
  'ETH'`, `(5 BTC, 50 ETH)`), the two analyst hint sentences (`Bitcoin or
  Ether`, `BTC and ETH only`) and the sentinel's coin — all outside
  `PROMPT_VERSION`'s scope: a dated note for a later paper review, not a new
  prompt version. Deploy note: the first positioning call after an upgrade
  rejects the schema-1 `cftc_cot_btc.json` and refetches it (one Socrata
  GET), with no stale fallback for that one call; and any old-build process
  that reads BTC positioning through the same cache directory keeps
  rejecting and rewriting the new build's file until it is upgraded too, so
  upgrade such checkouts in the same window (the two paper services do not
  share one: the uniswap judge keeps its cache beside its db, the
  hyperliquid run uses the default `~/.tradingagents/cache`).

- **The default deep-think model of both paper traders is Claude Sonnet 5.5,
  and the default completion cap is 16384** (`contrib/hyperliquid_perp`,
  `contrib/uniswap_v3`, `contrib/replay`, the CLI). `hyperliquid.example.yaml`
  and `AgentSettings.deep_think_llm` name `anthropic/claude-sonnet-5.5` in
  place of `anthropic/claude-sonnet-4-6`; the quick model stays
  `deepseek/deepseek-chat`. The cap pinned equal in three places
  (`engine_bridge._DEFAULT_MAX_COMPLETION_TOKENS`,
  `default_config.DEFAULT_MAX_TOKENS`, `replay.variant.DEFAULT_MAX_TOKENS`)
  and, separately, `AgentSettings.max_tokens` rise from 8192 to 16384 (the
  CLI's default rises for every provider, not only the Anthropic ones): the cap counts
  the thinking tokens of a model that thinks, and Sonnet 5.5 cannot switch
  thinking off, so at 8192 the perp's target JSON is what gets truncated
  (`truncated_output`) and the Uniswap judge's answer loses its rating
  (`REVIEW`). The shipped replay variant `current-sonnet.yaml` now names
  `max_tokens: 8192` itself, the cap paper-BTC-6 and -7 were asked under.
  The Uniswap judge's engine config sets `structured_output: False`, as the
  perp's does: the rating is read from the decision's text, which the
  free-text path gives as well; at the time the structured binding also forced a `tool_choice`
  the Claude 5.5 models refused with a 400 from each manager before the same free-text fallback
  (#338, fixed under Fixed above).
  With the free-text path the only one, the rating is no longer taken
  from the engine's signal, whose reader falls back to the first rating
  word anywhere in the text (a decision cut short by the cap, or written
  in another shape, read as a direction): the spot context now asks the
  decision to end with a `Rating: <rating>` line (`PROMPT_VERSION`
  `spot-context-v3`), and `agent/graph.py` reads the last such line,
  recording `REVIEW` with a warning that names the cause when there is
  none, its word is not a rating, or more than the word follows it; the
  engine's signal, which `_answer` used to refuse when it was not a rating,
  is no longer read at all. The closing sentence sits in the instrument
  context every agent reads, so the analysts' reports may end with such a
  line too; only the decision's is read.
  SETUP.md, RUNBOOK.md (perp §5), INTEGRATION.md, README.md, `.env.example`,
  the replay README and the Uniswap RUNBOOK (§1.2, §2.5, appendix A, with
  the switch dated) quote the new number and model. Checked before the
  switch with one real question on each side (a perp one-shot and a Uniswap
  `verdict` on a scratch store): both parsed, neither truncated; asked
  again under `spot-context-v3`, the decision ended with `Rating: Hold`.
  The paper hosts' own `local.yaml` files are not in the repo: the perp
  host's cap follows its `local.yaml` (set there, or this default on its
  next restart), and the model switch is made there with run paper-BTC-8.
  A replay variant file of your own that names no `max_tokens` now hashes
  with 16384, a new `sha`: register it under a new name, or pin the old cap
  in the file.

- **The autoresearch CLI builds its parser one command at a time, and the
  store's timestamp helper has a public name** (refactor plan v2, T7 — PR 18
  of the plan; no behaviour change). `contrib/autoresearch/cli.py`'s
  `_build_parser` registers the commands, and eight of the eleven get their
  flags from an `_add_<command>_args` function: `gaps` takes only the common
  ones, `vocab` takes none, and `validate-spec`'s one flag stays inline. The
  two closures it held are the module-level `_add_db` and `_add_common`, and
  `--coin` is spelled once, in `_add_coin`. Every flag, default, choice and
  help line is unchanged, and so is the order `--help` lists them in.
  `store._utcnow_iso` is now `store.utcnow_iso`, in `__all__`, so `ledger.py`
  no longer imports an underscore name from another module; `cli._parse_since`
  is `cli.parse_since` for the same reason, its reader being the tests.
  `store.py`'s docstring says its SQLite plumbing is a deliberate second
  implementation of the perp package's (`tests/test_upstream.py` forbids
  borrowing that layer), names where the perp one is the stricter, and points
  at `_is_foreign` for why this one differs. Tests: a non-numeric `--trial`
  is now pinned as a usage error for `promote` and `report`; nothing held
  that before.

- **Eight import-time vocabulary guards are gone, because what they kept in
  step is now one definition** (refactor plan v2, T4-a — PR 17 of the plan;
  no behaviour change). Five storage vocabularies are `VocabEnum` classes
  whose members module-level tables name instead of retyping the strings:
  `OrderRole` in `persistence/cloid.py`, and `AttemptStatus`,
  `ExecutionPlanStatus`, `SafeModeType`, `ProvisionalDisposition` and
  `FinalDisposition` (the two halves of the machine dispositions) in
  `persistence/repository/_vocab.py`; `repository` re-exports the four that
  other modules read. The sets and splits the repository reads are derived
  from them: `LIVE_ORDER_ROLES`, `TERMINAL_ATTEMPT_STATUSES`,
  `LIVE_PLAN_STATUSES`, `SAFE_MODE_TYPES`, `PROVISIONAL_DISPOSITIONS`,
  `MACHINE_DISPOSITIONS` and the private attempt-status and plan-status
  sets. They still hold plain `str`, every stored word is unchanged, every
  write-boundary `check_enum` call is as it was, and `settled_{status}` is still
  derived from the terminal order statuses. Module-level restatements of
  those words now read them off the members: `SAFE_MODE_MANUAL` and
  `SAFE_MODE_RECOVERABLE` (`live/safe_mode.py`), the four `*_DISPOSITION`
  constants (`live/reconcile_types.py`), `PROTECTIVE_ORDER_ROLES`
  (`live/order_gate.py`), the SL/TP role sets of `live/kill_switch.py` and
  `live/protection.py`, the §19.3 role buckets (`live/startup.py`), the
  keys of `ROLE_TO_ORDER_TYPE`, and both validators'
  `_COMPLETED_CYCLE_STATUSES`. `live/protection.py` keeps one table of its
  own, role → `tpsl` word: its role tuple is that table's keys, and its
  role → order-type table is read off `repository.ROLE_TO_ORDER_TYPE`
  instead of being a second copy. The two comparisons that decide whether
  a latch is manual (`SafeModeManager.enter`'s gate line and
  `LiveDecisionDriver._manual_latched`) use the member's value instead of
  the literal `"manual"`. The import-time guards that only kept those
  restatements in step are removed with them: the `AssertionError`s
  "safe_mode.SAFE_MODE_MANUAL drifted from repository.SAFE_MODE_TYPES",
  "PROTECTIVE_ORDER_ROLES drifted from LIVE_ORDER_ROLES",
  "_KEEP_PROTECTIVE_ROLES drifted from LIVE_ORDER_ROLES", "_SLTP_ROLES
  drifted from LIVE_ORDER_ROLES", "protection role tables must cover
  exactly _SLTP_ROLES" and "_ROLE_ORDER_TYPE drifted from
  repository.ROLE_TO_ORDER_TYPE"; the loop in `reconcile_types` over its
  four constants, with `IMPORT_CHECKED_DISPOSITIONS`; and `_vocab`'s subset
  check on the two splits. Guards that check completeness stay, with their
  messages unchanged, since an enum does not classify a member someone
  adds: the partition checks in `_vocab`, the partition and mapping-keys
  checks in `live/startup.py`, the cycle-count guards in
  `paper/validation.py` and `live/validation_metrics.py`, and the safe-mode
  severity equality in `live/safe_mode.py` (its comment says why an
  equality, not a subset). `_vocab` gains one check in place of the
  copy `protection.py` held: `ROLE_TO_ORDER_TYPE` may only name words in
  `ORDER_TYPES`. `SmokeStepResult.status` keeps its `Literal` and its guard; a
  type-level copy is not one an enum can absorb while the field holds a
  plain string. Tests: each derived set is pinned by spelling and as plain
  `str` in `tests/persistence/`, which takes over the classification table
  `tests/live/test_reconcile.py` held; the two tests of the removed import
  loop (its membership, and a module reload proving it refused) are gone
  with it; a protection test now asserts the `type` of the SL and TP rows.

- **`ai_outputs` rows are vocabulary-checked at the write** (refactor plan
  v2, T4-b — the same PR). `repository.insert_ai_output` refuses a
  `decision_mode`, `target_side` or `risk_action` outside the
  `DecisionMode`, `TargetSide` and `RiskAction` the gate result carries,
  with `ValueError` "`<column>` must be one of [...]", as it already refused
  an unknown `mode`. Its one production caller,
  `persistence/audit_rows.write_ai_output`, passes those enums' values, so
  no row either lane writes is affected. A missing or `None` value is not
  checked (the function's docstring says what happens to it).

- **The smoke registry and the store-identity refusal each have a module of
  their own** (refactor plan v2, T3-e and the `db.py` move — PR 16 of the
  plan; no behaviour change). `live/smoke.py` held the §20.2 registry, the
  cycle-entry gate and the `--only` selection rules beside the 1,900-line
  `SmokeTestRunner`. Those now live in `live/smoke_catalog.py`: `SmokeTest`,
  `SMOKE_TESTS`, `SMOKE_TEST_KEYS`, `SmokeGateReport`, `smoke_gate_report`,
  `validate_only_keys` and `rerun_keys_for`, which leave `smoke.__all__`.
  `live/validation.py`, `live/validation_metrics.py`, `cli/live.py` and
  `cli/smoke.py` import them from there, as does `smoke.py` itself for the
  two the runner reads (`SMOKE_TESTS`, `SmokeTest`). The runner's policy sets
  (`_KILL_SWITCH_TESTS`, `_ORDER_PLACING_TESTS`, `_TRIGGER_PROBE_TESTS`), its
  probe constants, `REFRESHES_PER_FULL_SUITE` and
  `SMOKE_MIN_KILL_SWITCH_DEADLINE` stay in `smoke.py`: they describe the
  runner, not the registry. More than half of `persistence/db.py` was the
  refusal of a `--db` that is not one of this project's stores. It now lives
  in `persistence/store_identity.py`: `refuse_a_foreign_store` and
  `unopenable_error` (called by `Database.__init__`), `sqlite_file_uri`,
  `is_our_unused_bookkeeping` and `STORE_TABLES` (read by the tests) — the
  five drop their underscore — and the private helpers and constants behind
  them. `db.py` keeps `connect`, the migration runner and `Database`. What
  the two modules share lives in a third, `persistence/db_types.py`, so
  that `store_identity` does not import `db`: `SchemaVersionError`, and
  three constants that drop their underscore too, `BUSY_TIMEOUT_MS`,
  `IN_MEMORY` and `BOOKKEEPING_TABLE`. `cli/_common.py`, the replay
  package's `upstream.py` and the tests import `SchemaVersionError` from
  `db_types`, and `db.__all__` no longer lists it. Every refusal message,
  exit code and the order of the checks are unchanged. Only the logger name
  of the two WARNINGs that moved changes: "could not resolve %s to look for
  a log beside its target" and "could not read %s in %s" now come from
  `contrib.hyperliquid_perp.persistence.store_identity` instead of
  `...persistence.db`, which the CLI log format prints as `%(name)s`. The
  tests read each name from the module that now defines it; the test count
  is unchanged.

- **The dead man's switch is three modules, and its shutdown sweep is
  phased** (refactor plan v2, T3-d — PR 15 of the plan; no behaviour
  change). `live/kill_switch.py` held the timing invariant, the two
  advisories, the blocking-work refresh helper, the §18.5 row vocabulary
  and writer, and the 1,000-line `KillSwitchManager`. It now holds the
  manager alone, and `kill_switch.__all__` names only `KillSwitchManager`.
  The timing budget lives in `live/kill_switch_timing.py`:
  `kill_switch_timing_violation`, `network_timeout_warning`,
  `sl_repair_delay_warning`, `refresh_across_blocking_work` (typed against a
  local `tick()` Protocol, so the module does not know the manager) and the
  two budget constants they share with the manager and the tests, which
  drop their underscore as package-internal vocabulary:
  `FAILURE_BACKOFF_FRACTION` and `MAX_UNREFRESHED_REST_CALLS`. The §18.5
  row contract lives in `live/kill_switch_events.py`: `deadline_detail`,
  `SUITE_AUTHORED_TOKEN`, `stamp_suite_authored` (both also de-underscored,
  being read by `validation_metrics`'s tests), `is_suite_authored` and
  `record_kill_switch_event`. `cli/live_shared.py`, `cli/live_loop.py`,
  `live/engine.py`, `live/protection.py` and `live/wiring.py` import the
  timing names from `kill_switch_timing`; `live/smoke.py` and
  `live/validation_metrics.py` import the row names from
  `kill_switch_events`; the recording seam in `tests/conftest.py` and
  `tests/live/test_wiring.py` patches `refresh_across_blocking_work` on
  `kill_switch_timing`, which is where `wiring.py` now reads it. The
  260-line `KillSwitchManager.shutdown` is a short caller over named
  steps: `_enumerate_open_orders` (the `open_orders()` read and its
  `sweep_error`), `_sweep_order` (one entry's §19.3 ownership verdict,
  keep, skip, cancel or failure, writing into a `_SweepLedger` — the four
  detail lists, the enumeration's `sweep_error` and `handled_cloids` — that
  `_cross_check_local_orders` now takes whole instead of three of its parts (`handled_cloids`,
  `kept_protective` and `enumeration_failed`),
  and whose `clean` is the rule-6 verdict) and `_settle_scheduled_cancel` (the
  disarm, its wire latch, the recorded failure, or the "left ARMED"
  warning). Every log line, event row, detail field order, latch order and
  the completed-last mark are unchanged; `is_suite_authored` returns early on an
  empty `detail` instead of and-ing on it (same answers, one fewer mypy
  error). Only the moved helper's logger name changes:
  `refresh_across_blocking_work`'s "kill-switch refresh during %s failed"
  WARNING now comes from `contrib.hyperliquid_perp.live.kill_switch_timing`
  instead of `...live.kill_switch`, which the CLI log format prints as
  `%(name)s`. The tests import each name from the module that now defines
  it. Mutation probes against the phased sweep (eighteen, sixteen killed)
  found one guard nothing pinned — the sweep registering a bot cloid as
  handled BEFORE its cancel attempt, so a raised cancel is not counted a
  second time by the cross-check; `tests/live/test_kill_switch.py` now
  pins it, one test.

- **The protection manager's `sync` and `_establish` are phased** (refactor
  plan v2, T3-c — PR 14 of the plan; no behaviour change).
  `live/protection.py` keeps its one file and its two public names; the
  252-line `sync` and the 228-line `_establish` are each now a short
  orchestrator over named phases. `sync` dispatches to `_sync_flat` (the
  §17.1 rule 4 clear and the residual check), `_sync_stop_loss` (the band
  decision, the SL ladder and its three failure dispositions, with the
  held-off ladder's coverage stamp in `_hold_blocked_stop_loss`),
  `_suspend_take_profit` (rule 5) and `_sync_take_profit` (rule 6); five of
  the six sites that raise the gate's `unresolved_protection_failure` line
  and record why go through `_raise_failure_line` (the sixth,
  `_hold_blocked_stop_loss`, raises the line before the row read and the
  orderStatus probe its event depends on, so a read that raises cannot leave
  it down), and the three that lower it, recording the recovery when the sync
  began failed, through `_lower_failure_line`. `_establish` takes the floored
  size and closing side from `_closing_leg` (one derivation, shared with the
  blocked-SL coverage test, which used to repeat it under a comment asking
  the two to agree), keeps the price rounding and the
  `active_protection_order` read, asks `_resting_order_covers` (the no-op
  guard), builds one frozen `_Placement` for the ladder (its ids are minted
  once rather than once per rung: the same ids each time, since they are a
  function of role and sequence alone) and runs the ladder one
  `_attempt_placement` per rung, each returning a `_RungResult`;
  `_ladder_verdict` turns the rungs into the `_EstablishResult` three
  booleans used to carry. `_send` holds the modify-or-place dispatch;
  `_log_attempt_failed`, `_recover_placed_order` and `_persist_placed` take
  the `_Placement` in place of their repeated keyword arguments. No event
  type, detail string, log line, write, write order, refresh site or sleep
  changes. Mutation probes against the split found three guards nothing
  pinned, all older than this change: the retirement of the replaced row on a
  modify, the linear backoff of a throttled rung, and the no-op guard's
  exchange-id term; in `tests/live/test_protection.py` two existing tests
  gain the assertions and one new test pins the third; two more new tests pin
  the guard's trigger-price term and the ladder's throttle-over-gate-refusal
  precedence, both unpinned before. The two tests that drive
  `_recover_placed_order` directly build a `_Placement`.

- **The live reconciliation sweep is four modules** (refactor plan v2,
  T3-b — PR 13 of the plan; no behaviour change). `live/reconcile.py` held
  the case/report types, the fact-key functions and one 1,900-line class:
  the seams, `run()`, the five guarded legs with the orders leg's
  orderStatus sub-steps, and the recording. It now holds `LiveReconciler`
  with the seams, `run()`'s guarded lanes, the safe-mode application, the
  position and account legs and the recording. The fill legs
  (`run_fill_backfill`, `reconcile_fills`) and the cross-check's page ladder
  (`fetch_window_fill_keys`) live in `live/reconcile_fills.py`, and the
  orders leg (`reconcile_orders` with its five private sub-steps and the
  three fact-key functions) in `live/reconcile_orders.py`; both are
  functions over a `SweepContext` that `run()` builds once per pass, after
  the account reads — the store, the run id, the identity monitor, the fill
  seams as bound for that pass, the clock and the kill-switch refresh — so
  a leg reaches the reconciler only through what the context names. The
  cross-check window rule, `crosscheck_window` (which returns a `(span, owner)`
  `CrosscheckWindow` named tuple), lives beside its readers in
  `reconcile_fills.py` with its KNOWN EXEMPTION docstring; the reconciler's
  backfiller binding refuses a fractional-hour window through the same
  `lookback_label` the genesis warning renders. `ReconciliationCase`,
  `ReconciliationReport`, `SweepContext`, the machine-disposition constants
  and their import-time vocabulary check live in `live/reconcile_types.py`;
  the constants and `MANUAL_CASE_REASONS` drop their underscore, being the
  sweep's package-internal vocabulary shared by the four modules, and
  `startup.py` imports `ReconciliationReport` from there. `reconcile.__all__`
  drops `ReconciliationCase` and `ReconciliationReport`: those spellings still
  resolve but are no longer advertised, and `LiveReconciler.run` returns a
  type its own module does not export. Two long methods are split in
  place: `_reconcile_positions` into the off-coin holdings, the
  liquidation-price mirror, the size compare and the SL coverage, and
  `_record` into `_diff_json`, `_record_cases` and `_record_backfill_event`
  (each write keeps its own transaction). No case or error message, case
  type, fact key, disposition, write order or log text changes; only the
  moved legs' logger names do —
  `contrib.hyperliquid_perp.live.reconcile_fills` (the fill backfill
  failed/incomplete lines, the genesis-timestamp degradation warning, the
  unmapped-sightings warning, the fill cross-check fetch failure and the
  window debug line) and `contrib.hyperliquid_perp.live.reconcile_orders`
  (the two tiebreaker read-failure warnings, the unusable-limitPx warning,
  "could not back-fill orphan order" and "could not stamp the resolved
  orderStatus read failure") — instead of `...live.reconcile`, which the
  CLI log format prints as `%(name)s`. Every moved function's body is
  unchanged apart from the mechanical renames (`self.` to `ctx.`, sibling
  calls becoming module-function calls, the backfiller and refresh callable
  arriving as arguments, the window's tuple becoming the named tuple, and
  comment pointers re-aimed at the new names). The tests import each name
  from the module that now defines it, patch the fill and orders legs on
  their modules, and drive the fill cross-check's page ladder as a
  function. Mutation probes against the split found two
  effects nothing pinned (the off-coin phase's leg flag, and the
  `exchange_fill_missing_local` event a booking backfill records); in
  `tests/live/test_reconcile.py` the existing off-coin test now asserts the
  flag and one new test pins the event.

- **The live acceptance validator is three modules** (refactor plan v2,
  T3-a — PR 12 of the plan; no behaviour change). `live/validation.py` held
  the thresholds, the 320-line report dataclass with its renderer, every
  store read and a 470-line `validate_live_run`. It now holds the
  thresholds, `execution_mode`, `validate_live_run` and the gates. The
  report and its `summary_lines` live in `live/validation_report.py`, and
  `LiveValidationReport` is imported from there. The store reads live in
  `live/validation_metrics.py`, whose `read_live_run_facts` makes them in
  one pass over the read transaction and returns a `LiveRunFacts`, which
  refuses a replay exception whose count is not 1 (the one pair the
  report cannot re-check, since it carries the count alone).
  `validate_live_run` draws the verdict from those facts through named
  helpers, `_apply_integrity_gate`, `_apply_cycle_gate`, the two profile
  gates and `_note_warnings`, which append the same lines in the same
  order; the smoke-key closure `_passed` is `_smoke_test_passed`. The nine
  SQL sites the module wrote go through five new `repository` readers:
  `count_decision_attempts` (which checks its statuses against the
  vocabulary through the same `_status_in_clause` as
  `prompt_regime_counts`), `iter_in_progress_attempts`
  (the non-raising sibling of `find_in_progress_attempt`), `count_fills`,
  `count_duplicate_exchange_fill_keys` and
  `count_exchange_known_place_cloids`. The SQL ratchet in
  `tests/common/test_layering.py` drops `live/validation.py` (nine sites to
  none). No message, threshold, exit code or summary line changes; the
  moved code is unchanged apart from import lines and comments, and the
  tests import each name from the module that now defines it
  (`DEFAULT_SCHEDULE_CANCEL_SECONDS`, `_StrandedAttempts`,
  `_kill_switch_tally`, `_schedule_cancel_seconds`,
  `_stated_deadline_seconds` and `_unresolved_reconciliation_mismatches`
  from `validation_metrics`; `LiveValidationReport` and
  `_NO_DAEMON_ROWS_RENDER` from `validation_report`). Mutation probes
  against the validator suite found four reader predicates nothing
  pinned (the oldest-first order of the stranded attempts, the run
  scope of the fill count, and the DISTINCT and `action = 'place'` of
  the order count); `tests/persistence/test_acceptance_readers.py` now
  pins them, four tests.

- **`cli/__init__.py` imports no private name but its six dispatch targets**
  (refactor plan v2, T2-f — PR 11 of the plan; no behaviour change). The
  package re-exported thirty-eight underscore names — thirty-five from its
  submodules, three from `integration/` and `exchanges/` — plus
  `PROMPT_VERSION` and `paper_export`, none of which production code read
  through the package; the tests that imported one of them from
  `contrib.hyperliquid_perp.cli` now read the defining `cli.*` submodule
  (or `integration.decision_provider`). What `__init__` keeps is `_cmd_*`
  — the targets `main()` dispatches to — and the layering ratchet that froze the
  re-export list on 2026-09-22 (PR #293) is now a pin on those six
  (`test_the_cli_package_imports_no_private_name_but_its_dispatch_targets`).
  `_run_live_loop` takes the daemon's `LiveSession` as one `session=`
  argument in place of the eleven components it took one by one: five that
  `_live_startup_recovery` read off that session, six it had built the
  session from and the session stores verbatim. The pin on `PROMPT_VERSION`
  no longer asserts a `cli` spelling of it; RUNBOOK §4 and the docs README
  no longer name one.

- **`tests/cli/test_cli.py` is split into thirteen files** (refactor plan
  v2, T5-b and the `getsource` item of T5-c — PR 10 of the plan; tests
  only, plus one comment in `common/prompt_regime.py`). Its 263 test
  functions now live in `tests/cli/test_paper.py`, `test_paper_loop.py`,
  `test_paper_export.py`, `test_live.py`, `test_live_loop.py`,
  `test_smoke_command.py`, `test_export.py`, `test_validate.py`,
  `test_config_drift.py`, `test_dispatch.py` and `test_common.py`; the
  decision provider's tests
  in `tests/integration/test_decision_provider.py`; the funding source's
  in `tests/exchanges/test_funding_source.py`. The fixtures and builders
  more than one of them uses are in `tests/cli/conftest.py`, under names
  without the leading underscore (`seed_db`, `live_yaml`, `make_live_run`,
  …). The provider and funding-source tests import
  `EngineDecisionProvider` and `HistoryFundingSource` from the modules
  that define them, not from the `cli` re-export. In `test_paper_loop.py`
  the nested `_Engine` and `_Scheduler` stubs with the same body are four
  module-level classes (13 of the 19 copies); the six with a body of their
  own stay in their tests. Five inline copies of `tests/fakes/` builders
  (three margin schedules, one gate, one clearinghouse payload) use the
  builders. `live/test_kill_switch.py` no longer parses the source
  of `_run_live_loop` to find the refresh between `engine.tick()` and
  `driver.pump()`:
  `test_the_live_loop_refreshes_the_switch_between_the_tick_and_the_pump`
  drives the loop and counts it. Three tests are new beside it: `live-smoke`
  over a config without `risk:`, and one per command that every
  `LiveGateStage` the command can hit has its wording.

- **The perp tests share their doubles through `tests/fakes/`** (refactor
  plan v2, T5-a — PR 9 of the plan; tests only, no production code). The
  doubles live in `contrib/hyperliquid_perp/tests/fakes/`: `gates.py` builds
  one §4.1 gate per check `RealOrderGate` offers (`exchange_action_gate`,
  `protective_order_gate`, `order_gate`, `new_target_gate`), `exchange.py`
  holds `FakeSignedClient`, `payloads.py` the clearinghouse payloads,
  `market.py` the mark, margin schedule and snapshot, `decisions.py` the
  market context and set-target decision, `seeds.py` the accounting seeds.
  The test modules that defined these locally import them instead.
  `cli/test_cli.py` and `cli/test_smoke.py` no longer import from
  `live/test_startup.py`; `cli/test_smoke.py` still imports one helper
  each from `live/test_validation.py` and `cli/test_cli.py`.
  `tests/live/conftest.py` gains the in-memory `db` fixture, and
  `cli/test_main.py` folds its ten identical nested client classes into
  one. A double is shared only where every consumer scripts it the same
  way; doubles that only share a name stay where they are.
  `FakeSignedClient` is the one exception: its `cancel_removes_order` flag
  is set by the startup tests and not by the kill-switch tests. What the
  tests now do differently: the four CLI wiring pins that recorded
  constructor kwargs record them after the real constructor accepts them
  (`record_constructor_kwargs`) rather than before; the decisions built in
  `paper/test_validation.py` and `paper/test_reconcile.py` carry the
  rationale `"test rationale"` and the risk `"a risk"` where they carried
  `"r"` and `"k"`; the startup tests' signed client also records
  `open_orders_calls`, `order_status_calls` and `schedule_attempts`; and
  one test each in `live/test_safe_mode.py` and `live/test_loss_guards.py`
  asserts `state_reconciled` is true before the call that has to drop it.
  The tests that ran before still run and pass; `tests/fakes/test_gates.py`
  adds four.

- **The live shutdown's decisions are functions you can call** (refactor
  plan v2, T2-e — PR 8 of the plan). The `finally` of `live --run-id` made
  four decisions inline: whether the exit is unclean and why, whether the
  §18.2 sweep keeps the resting SL/TP, what the sweep left behind, and the
  exit code. Only a full CLI drive could reach them. They now live in
  `live/shutdown.py`. `classify_shutdown(ShutdownFlags)` and
  `classify_exit(...)` are pure. `read_exit_state` does the fresh position
  and safe-mode reads, and `sweep_on_exit` runs the sweep and the
  venue-identity escalation. `cli/live.py` keeps every stderr line and
  prints them in the same order. No message, exit code or store write
  changes. On the paper side, a restart that finds no OPENROUTER_API_KEY or
  cannot build the engine now decides protection-only or exit through
  `gate_restart` in `cli/paper.py`, with the same messages. It takes the
  live-work read as a callable, so the book is read only when there is a
  fault to decide, as before. Six log
  lines now come from the `contrib.hyperliquid_perp.live.shutdown` logger
  instead of `contrib.hyperliquid_perp.cli.live`: the pre-shutdown
  reconciliation failure, the two failed shutdown reads (position, safe
  mode), the sweep that raised, the sweep that left the switch armed, and
  the failed venue-identity escalation write. Tests:
  `tests/live/test_shutdown.py` and `tests/cli/test_paper_restart_gate.py`
  test the decisions directly. Mutation probes found four ways the CLI
  hands its facts to them that no test covered, so four `live --loop`
  tests in `tests/cli/test_cli.py` now pin them: the pre-shutdown
  reconciliation, the keep decision reaching the kill switch's `shutdown`,
  exit 4 for a loop that latched safe mode, and exit 4 for SL/TP kept
  behind a failed exit-time safe-mode read. A fifth test pins that every
  `ExitReason` has an entry in the CLI's last-line table.

- **One engine run for both entry points** (refactor plan v2, T2-d — PR 7 of
  the plan). `main.run_engine` (the one-shot) and
  `EngineDecisionProvider.request_decision` (the paper and live daemons)
  each carried a copy of the same engine run: collector, graph, `propagate`
  with the usage report, the return-shape checks and the parse, plus the
  reports sidecar on the daemon side. It now lives once, in
  `integration/engine_drive.py` (`build_engine_run(...)` then
  `EngineRun.drive(...)`). The one-shot now reaches `write_decision_reports`
  too and writes nothing, as it has no input payload. When nothing can be
  parsed, `drive` raises `EngineRunFailed`, `NonDictFinalState` or
  `EngineOutputError`, and each caller words it as before: the daemon's
  `RetryableDecisionError` and the one-shot's `error:` lines and exit 1 are
  unchanged. No logger changes name.
  One difference, on the one-shot only and only when `propagate` raises: the
  order of its stderr lines. The cap ERROR (when the cap bound) and the
  usage report now come before main's traceback and `error:` line, because
  they run inside `drive` before the failure reaches `run_engine`. Their
  words are unchanged. The traceback is still the engine's own exception on
  main's logger, and its frames now start in `engine_drive`. Build and drive
  stay two calls so the one-shot's `Running TradingAgents engine ...` line
  still prints after the graph is built, and not when building it fails.
  Tests: `tests/cli/test_main.py` now patches `build_graph` on
  `integration.trading_graph`. Two paths no test covered, found by mutation
  probes, are now pinned: the daemon filing a non-dict final state as
  `server_error`, and the one-shot logging the engine's own traceback.
- **The decision provider and the funding-rate source move out of `cli/`**
  (refactor plan v2, T2-c — PR 6 of the plan). `cli/_provider.py` is gone.
  `_EngineDecisionProvider` is now
  `integration.decision_provider.EngineDecisionProvider`, with
  `_classify_engine_error` beside it, and `_HistoryFundingSource` is now
  `exchanges.hyperliquid.funding_source.HistoryFundingSource`. Apart from
  the two class names, import lines and comments, the code moves
  unchanged. The two daemons
  built the provider in near-identical blocks, and both now call
  `integration.decision_provider.build_decision_provider(...)`, which binds
  the run's books as the position source. The live lane also passes its
  kill-switch refresh. `cli/__init__.py` still re-exports the three names
  for the tests that import them, and takes `PROMPT_VERSION` straight from
  `common.prompt_regime`. It no longer binds `_provider`, so the layering
  ratchet's re-export list shrinks by that one name. The plan kept a
  `cli/_provider.py` re-export for tests to patch. A patch on a re-export
  cannot reach the factory's lookup, so the nine places in
  `tests/cli/test_cli.py` that stubbed the constructor now patch
  `integration.decision_provider.EngineDecisionProvider`, and nothing reads
  the old path. Three log lines change logger name, a
  deliberate exception to the no-changed-strings rule. The `prompt_regime:`
  INFO line and the `position section omitted (reason=no_books)` WARNING
  now log as `contrib.hyperliquid_perp.integration.decision_provider`. The
  `funding history fetch failed` WARNING and ERROR now log as
  `contrib.hyperliquid_perp.exchanges.hyperliquid.funding_source`. Their
  message text is unchanged, and journald shows the new name before each
  message. Nothing else a command prints changes. The same PR makes
  `runtime/__init__`'s docstring the one list of the kernel's modules.
  phase3-spec §2.1 and the README directory tree now point to it instead of
  naming the modules, and `tests/common/test_layering.py` pins that list to
  the modules on disk. A second new test there freezes what `integration/`
  imports from `paper/` and `live/`: one name, `paper.config.PaperTradingConfig`,
  which the provider reads for the position section's cost assumptions.

- **The run-identity gate, the genesis write and the asset-spec read move
  out of `cli/` into `runtime/`** (refactor plan v2, T2-b — PR 5 of the
  plan). `paper` and `live --run-id` opened the store, read the run row and
  refused the two `--create` mismatches in near-verbatim copies; both wrote
  the run genesis through the same `initialize_run` call with the same seed
  and JSON shaping; and `paper`, `live --loop` and `live-smoke` each read
  the asset meta and built the `AssetSpec` by hand. Three seams replace the
  copies. `runtime.run_identity.open_run` does the first and replaces
  `cli._common._open_owned_store`, which is gone; a refusal is a
  `RunIdentityRefusal` carrying a `RunIdentityStage`.
  `cli._common._open_run_or_exit` prints that refusal, or the text of the
  `SchemaVersionError` `Database` raises at open, and returns `None`, so
  each lane makes one call and one `if`. `runtime.genesis.write_genesis`
  does the second and `runtime.asset_spec.build_asset_spec(market, coin)`
  the third. Two placements differ from the plan's table. The run-mode
  check is `OpenedRun.foreign_mode(lane)`, called by each lane where its
  check stood, rather than a rung inside `open_run`: in `live` the
  wallet-sibling lease check sits between the `--create` checks and the
  mode check. And `build_asset_spec` sits beside `AssetSpec` and takes the
  market reader rather than the config, because the two live callers hold
  a client pinned to `live.network` and every caller keeps the reader for
  its own reads. That is the spec half of the plan's D2 chain; the
  client-and-reader lines stay at each site. The lease, its SIGTERM handler
  and the deferred migration stay in the lanes, whose order differs.
  `write_genesis` reads `accounting.initialize_run` at call time, so the one
  CLI test that patches it still reaches the patch, and the existing CLI
  tests pass unchanged but for one comment. No behaviour changes: every
  line a command can print is the same bytes, in the same order.
  `cli/__init__.py` no longer re-exports `_open_owned_store`, and the
  layering ratchet's re-export list shrinks by that one name. Tests:
  `tests/runtime/test_run_identity.py` and `tests/runtime/test_genesis.py`
  are new, `tests/runtime/test_asset_spec.py` covers `build_asset_spec`,
  and `tests/cli/test_cli.py` gains the test the live lane's run-mode
  refusal never had (a mutation that disabled it passed every existing
  test).

- **The live lane's composition root moves out of `cli/`: `live/wiring.py`
  builds the signed client and the recovery session, `live/config.py`
  climbs the config ladder** (refactor plan v2, T2-a — PR 4 of the plan).
  `live` and `live-smoke` used to construct the same objects by hand, in
  near-verbatim copies — two of the `live:`/`risk:` config gates, three of
  the `RealOrderGate` plus `HyperliquidSignedClient` pair (the config-only
  `live` gate check has one too, when a key is present), two of the recovery
  components
  (`VenueIdentityMonitor`, `KillSwitchManager`, `SafeModeManager`,
  `LiveFillProcessor`, the `build_reconciliation` pair,
  `run_startup_recovery`). Three factories replace the copies:
  `live.config.load_live_gates(config, *, modes=None)` climbs the gates in
  their existing order and raises `LiveGateRefusal` with a `LiveGateStage`
  (`no_live_block`, `paper_mode`, `mode_not_accepted`) — it prints nothing,
  because each command words the same refusal differently and each keeps
  its own wording table;
  `live.wiring.build_signed_client(live_cfg, *, agent_key, wallet_address,
  timeout, agent_authorized)` returns the gate and the client bound to it;
  `live.wiring.build_live_session(...)` returns a frozen `LiveSession`
  carrying every component, whose `run_startup_recovery()` drives §19.1
  steps 5–16 over exactly those. The smoke suite's testnet-only rung is the
  `modes=(ExecutionMode.TESTNET_LIVE,)` argument, checked where it was
  checked before (after the paper refusal). The old copies' parse rung and
  three `risk:` rungs — `live:` parses; `risk:` present, parses, passes the
  §24 cross-check — are not on the ladder: `config.load_config` runs
  exactly those on every load that carries a `live:` block, and both
  commands load through it, so those rungs and their six CLI refusal lines
  (three per command) were unreachable before this change and are dropped
  with it; the ladder takes `load_config`'s output and says so. `cli/live.py`
  and `cli/smoke.py` call the
  factories; `_RECOVERY_MAX_TICK_GAP_SECONDS` stays in `cli/live_shared.py`
  beside the timing preflight and is passed in. The factories resolve the
  classes on their modules at call time, so the existing CLI tests are
  unchanged. No behaviour changes; every refusal line a command can print
  is the same bytes. Tests: `tests/live/test_wiring.py` gains five cases
  (the gate's flags per `agent_authorized`, parametrized both ways; one
  monitor shared by switch and reconciler; `suite_authored` reaching only
  the switch; the recovery call's kwargs) and `tests/live/test_config.py`
  five (each rung's stage, a block that does not parse being
  `load_config`'s error rather than a refusal, refusal order, the `modes`
  rung, the `risk:` block not being a rung); `tests/conftest.py`'s
  constructor recorder becomes the importable `record_constructor_kwargs`.

- **`paper/accounting.py` splits: the account math, the two fill effects, the
  run genesis and the accounting replay move to `runtime/accounting.py`**
  (refactor plan v2, T1-d — PR 3 of the plan). `paper/accounting.py` keeps
  the paper lane's transactional posting only: `post_fill`, `apply_fill`,
  `record_funding` and `FundingResult`. The §6 formulas,
  `FillEffect`/`compute_fill_effect`, `LiveFillEffect`/`compute_live_fill_effect`,
  `PositionValuation`/`AccountMetrics`/`summarize_account`, `initialize_run`,
  `LedgerDeltas`/`adjustment_ledger_delta` and
  `ReplayResult`/`replay`/`replay_within` now live in
  `contrib/hyperliquid_perp/runtime/accounting.py`. Two placements differ from
  the plan's table: the live fill effect sits in `runtime/` rather than a new
  `live/fill_effect.py`, because the shared replay folds live fills with it
  and `runtime` may not import `live`; and `initialize_run` moves too, because
  both CLI lanes call it and it takes the run's `mode`. Every importer reads
  the new path. The four `paper/` compatibility modules PR 2 left (`clock`,
  `market_feed`, `run_lock`, `position_facts`) and
  `tests/runtime/test_compat_paths.py` are deleted; `paper.twap` and
  `paper.liquidation` drop their re-export imports of the two `szDecimals`
  helpers; `paper.engine` drops `AssetSpec` and `FundingSource` from its
  `__all__`, and `paper.scheduler` drops `DecisionInput`, `DecisionProvider`
  and `RetryableDecisionError` from its own (each module still imports its
  own names for its own use, so those spellings resolve but are no longer
  advertised; the live→paper ratchet, which counts import statements, is
  what keeps the live lane off them). No behaviour changes
  and no message or error string changes; one logger name moves with the
  code (plan §2 rule 2 exception): `initialize_run`'s non-positive-balance
  warning now logs under `contrib.hyperliquid_perp.runtime.accounting`.
  `docs/phase3-spec.md` §2.1 now names `runtime/` and `ports.py` as what the
  lanes share; the layering ratchet's live→paper allowlist shrinks from 23
  symbols to 13 (`paper/twap`, `paper/stops`, `prompt_regime_lines`), and
  the persistence upward edge names `runtime.accounting.AccountMetrics` in
  place of the `paper` one. `runtime/accounting.py` enters mypy's checked set
  with no pin added: the one `# type: ignore[arg-type]` it carries (on
  `_dec_or_none`) moved with the code and is still needed, and the one mypy
  error the old module reported (the `unrealized_pnl` call in `apply_fill`)
  stays in `paper/`, outside the checked set. Tests:
  `tests/paper/test_accounting.py` splits along the module split, 25 tests to
  `tests/runtime/test_accounting.py` and 28 staying; the total falls by the
  two compat-path pins.

- **A `runtime/` package for the execution kernel the paper and live lanes
  share** (refactor plan v2, T1 — PR 2 of the plan). `paper/clock.py`,
  `paper/market_feed.py`, `paper/run_lock.py`, `paper/position_facts.py`
  and `common/no_decision.py` move to `contrib/hyperliquid_perp/runtime/`;
  `AssetSpec` leaves `paper/engine.py` for `runtime/asset_spec.py`, taking
  the two `szDecimals` precision helpers with it (`paper/twap.py` and
  `paper/liquidation.py` re-export them); `DecisionInput` and
  `RetryableDecisionError` leave `paper/scheduler.py` for
  `runtime/decision.py`; and the four protocols the engines are driven
  through — `Clock`, `FundingSource`, `SnapshotProvider`, `DecisionProvider`
  — join `ExchangeMarketData` and `OrderGate` in `ports.py`. Every importer
  inside the package uses the new paths; the four vacated `paper/` modules
  and the moved engine / scheduler / twap / liquidation names re-export
  until the plan's PR 3 deletes them (`tests/runtime/test_compat_paths.py`
  pins each re-export by identity). `common/no_decision.py` gets no shim:
  a re-export there would import upward, which `common/` may not do. The
  `live→paper` ratchet drops from 32 symbols to 23; the store's ratchet is
  keyed by direction now (`paper` and `runtime`) and stays at 2, since
  `audit_rows`' `DecisionInput` edge moved rather than went; the SQL-site
  ratchet re-keys the two moved modules at the same counts; two new checks
  pin `runtime/` where the plan puts it (load-time closure on the store,
  the ports and the floor; no `paper` or `live` symbol at any depth) and
  `ports.py`'s two annotation-only `runtime` names are frozen; the mypy
  job covers `runtime/` too. No
  behaviour changes: no message, schema or config key moves. The one
  visible difference is in the journal, where two loggers follow their
  modules: the no-decision escalation lines carry
  `contrib.hyperliquid_perp.runtime.no_decision` instead of
  `...common.no_decision`, and the snapshot provider's DEFECT tracebacks
  carry `...runtime.market_feed` instead of `...paper.market_feed`.
- **Layering ratchets, a mypy job, and no import-time registry checks in
  `live/smoke.py`** (refactor plan v2, T0).
  `contrib/hyperliquid_perp/tests/common/test_layering.py` freezes the
  layering debt measured on 2026-09-22 by equality, so it can only shrink:
  the 32 `paper` symbols `live/` reaches (a module imported as a name counts
  by the attributes read off it) and the 2 `persistence/` reaches; the SQL
  sites per module outside `persistence/` and `tests/` (`common/no_decision.py` 2,
  `live/validation.py` 9, `paper/run_lock.py` 2, `paper/validation.py` 21);
  and the 46 private names `cli/__init__.py` re-exports for its tests. CI
  gains a `typecheck` job running mypy over the perp module's lower layers
  (`common/`, `domains/`, `persistence/`, `ports.py`; config in
  `pyproject.toml` `[tool.mypy]`). The 15 errors those layers had are pinned
  on their lines with `# type: ignore[code]` under `warn_unused_ignores`, so
  a fixed one fails the job until its pin is removed. The three registry
  checks `live/smoke.py` ran at import (unique keys, policy sets drawn from
  the keys, a `SmokeTestRunner._test_<key>` method per key) are tests in
  `tests/live/test_smoke.py` now, so a drifted registry fails the suite
  rather than the module import; the vocabulary pin against `repository`
  stays where it is. No behaviour changes for a consistent registry.
- **Four more operator-facing spans stop printing as zero** (issue #290 §1).
  The same fixed-unit collapse `gap_label` was introduced for (#284) sat in
  four other messages, and each now renders through it or is pinned so it
  cannot truncate:
  - The two run-lease refusals — `paper/run_lock.py`'s `RunLockError` and
    `cli/_common.py`'s "this build needs to migrate the store" — printed the
    holder's heartbeat age as `%.0fs`; the holder heartbeats once per loop
    iteration, so a lease read just after a write is a fraction of a second
    old: "heartbeat 0s ago". Both now share `run_lock.lease_age_label`
    ("heartbeat 400 ms ago", "2.5 min ago"), one helper so the two messages of
    one family cannot drift, and the lock's own refusal states its bound in
    the same ladder ("retry after 15.0 min", not "900s") so the two figures in
    one sentence can be subtracted. A stamp ahead of the reader's clock is
    rendered as "0 ms ago" — chosen over naming the skew, since the lease is
    fresh either way and the remedy is the same.
  - `live/validation.py`'s refresh-rate failure sentence rendered the outage
    and covered spans as `%.0fs`; both go through `gap_label` now ("5.5 min
    unrefreshed across 11 outage(s)"). The summary's
    `kill_switch_outage_seconds:` line keeps whole seconds on purpose: that
    key names its unit.
  - `common/no_decision.py` multiplied a cycle count into "~Nh" with
    `total_seconds() // 3600`, which truncated any cadence that is not whole
    hours — down to "~0h with no decision" for three cycles at anything under
    20 minutes. The module now refuses such a `CYCLE_INTERVAL` at import with a
    `ValueError`, through a new `common.instants.whole_hours` that
    `whole_hours_label` (the guard `domains/perp/freshness.py` already puts on
    the same constant) is now built on, and the product is exact. At today's
    4h cadence nothing renders differently; the constant is source, not
    config, so the raise is a developer's tripwire at import, not an
    operator's start-up failure.
  - `live/validation.py`'s stranded-cycle shortfall truncated the measured
    wedge ("unchanged for ~23h" at 23h59m) and the bound; it now prints the
    span through `gap_label` and the bound through `whole_hours_label`
    ("unchanged for 13.0h, past the 12h this gate allows").

  Not converged, as the issue asked: `domains/perp/freshness.py`'s compound
  `14h 12m 30s` renderer. Known trade-off, recorded rather than filed: the
  always-printed `kill_switch_outage_seconds:` summary line still rounds a
  sub-second total to `0` beside a non-zero episode count; the key names its
  unit and the RUNBOOK's threshold list reads it as seconds, so the figure is
  left whole and the episode count beside it is what says a lapse happened.

  Test-side, from the same issue: the 52 digit-first substring assertion lines
  across eleven test modules are anchored on the text the renderer prints
  before the figure (§2 — "1 consecutive" was a substring of "11 consecutive", "2.5" of
  "-2.5"; six mutation classes now fail that passed before), and the two
  macro `Basis:` sentences the #284 entry below records as unpinned have a
  test (§3).

- **A shared rendering for a measured gap**
  (`contrib/hyperliquid_perp/common/instants.py`, issue #284 item 1).
  `_gap` — the rule that renders a duration in the LARGEST unit whose figure
  reaches 1.0, so a real gap never prints as `0.0h` and a figure is never
  promoted into a unit it has not reached — moves out of
  `domains/perp/macro_trend.py` to the bottom layer as `gap_label`, beside
  `whole_hours_label`, and `domains/perp/research_signal.py` now renders its
  two age refusals through it instead of a fixed `%.1fh`. Two different faults
  sat behind that `%.1fh`, and only the second is reachable at the cadences
  this project runs: the vanishing `0.0h` needs a 1m research document (or a
  1m run, on the future side), since at 5m the first refusable age already
  prints `0.2h` — but an age landing just past its bound rounds to the bound
  at EVERY cadence, so "decided 8.0h before this context's own bar, past the
  2 x 4h bound" contradicted itself on the 4h documents the radar actually
  writes. Hence the stale refusal also gains the second figure the sibling
  module already printed, the EXCESS past the bound ("8.0h ... 1 ms past the
  2 x 4h bound"); the future-side refusal keeps one figure, because its
  sentence names no bound to be contradicted. What does NOT change: every
  refusal CONDITION on both sides, and `macro_trend`'s messages, which are
  byte-identical — `research_signal`'s two WARNING texts do change, so a log
  filter keyed on the old wording needs updating. The boundary table that pins
  the unit rule moves with the helper to `tests/common/test_instants.py`.

  Two other renderings are named in `instants.py`'s MODULE docstring because
  they were weighed against it and left alone — not as a survey of what the
  package prints.
  `domains/perp/freshness.py` keeps its own compound `14h 12m 30s` renderer on
  purpose — it prints an age and the limit it is read against in one shape,
  which answers a related question rather than restating this one.
  `domains/perp/prompt_context.py`'s last-fill line has the identical fixed
  `%.1f` hours and does print `0.0 hours` for a fill under three minutes old;
  that is a defect, opened as #288 rather than fixed here, because the line is
  PROMPT text and moving a prompt byte is a paper-run segmentation point.

  Issue #284's item 2 — the macro `Basis:` line being long — is deliberately
  NOT acted on, and the umbrella issue is closed with this entry as its
  record. Re-measured while closing it, because the issue's own figures were
  not: the line is 948 characters of literal source (927 once its three
  placeholders render at this run's `4h`/`200`), against 292 for the volume
  profile's and 586 for the research signal's, measured the same way, so it
  is about 3.2 times the first — not the "1,050 characters, four times" the
  issue states, on either reading. It is still longer than the four rows it
  qualifies, and each of its seven sentences has a reason (six disclosures
  plus one on weighting), so this is a question of whether the caveats earn
  their length and not a defect —
  which is a question for after run 6 has shown how the model actually uses
  the section, not one to answer by feel now. (Not every sentence is pinned
  by a test, which is what one would want before shortening any of them:
  deleting either of two — the "lagging measure by construction" disclosure
  and the one dating the figures to the newest closed daily bar — leaves the
  whole suite green. That was recorded as test debt in #290 §3 and is closed
  by the #290 entry above.)

- **`futures_basis` and `futures_positioning` cut over on 2026-09-22**
  (`tradingagents/default_config.py`): the CME futures basis (#285) flips
  from `"none"` to `"yfinance"` and the CFTC positioning report (#286) from
  `"none"` to `"cftc"`, in one dated commit, as `options_data` (2026-08-12),
  the two SoSoValue categories (2026-09-02) and their own ship-off notes
  asked for. One flip rather than two because the two tools describe one
  market — the price side and the holder side of the CME Bitcoin future —
  and each analyst's instructions refer to the other's report, so they enter
  the analyst input surface together. The perp engine's config overlay
  carries a fixed key list and does not pipe `data_vendors` through, so this
  default IS the paper deployment's live value: the first deploy carrying
  this commit is the dated input-surface segmentation point for that run,
  and switching either category back off is a code change. Nothing else
  changes: the getters, the analyst wiring and the report text are as #285
  and #286 merged them, and the ship-off pins in their tests now point the
  other way (`SHIPPED_OFF_CATEGORIES` shrinks to `whale_positioning`, which
  still awaits its own flip).

- **The direction probe's pooled bar now holds the model against its own
  prior, not the train base rate** (`contrib/replay/pool.py`,
  `probe_score.own_prior`; replay plan section 5, revised 2026-09-29). The
  first acceptance run (runs 3, 4 and 6, 27 validation questions) met the
  2026-09-24 bar, 4h headline skill +0.065 with a 90% interval of [+0.042,
  +0.088], with no direction in it: the mean of the model's own train
  forecasts, given as one fixed answer to every question, scored +0.076
  against the same base rate, and the model's up-against-down skill was -0.076
  with its whole interval below 0. A skill against the base rate credits a
  better fixed forecast as much as a better forecast per question. The bar now
  reads two skills, each against the model's own prior (the class-by-class
  mean of its headline forecasts over the run's eligible train questions,
  formed only from at least `PRIOR_MIN_FORECASTS` = 6 of them): the 4h
  headline and the 4h up against down given a move, and is met only when the
  lower end of each 90% block-bootstrap interval is above 0, on at least five
  blocks of six. The model giving its usual answer to every question scores
  exactly 0 against that prior, so a better fixed answer can no longer meet
  the bar. Every line of a horizon is now read off the same bootstrap draws:
  up against down takes the questions in each drawn sample that moved, so its
  blocks are the headline's blocks of six consecutive questions rather than
  six moved ones, and it is judged only when its moved questions sit in at
  least five of those blocks (each run cut from its first question): a handful
  of moves in one or two blocks would be drawn over and over, collapsing the
  interval as one block does; a line printed with fewer says how many blocks
  hold its questions. Both skills against the base rate are still printed, as
  reported-only lines; a base-rate stand-in (an `invalid_probe` question) is
  scored as the prior on the own-prior lines, so it adds no skill there
  either. A run with fewer than six valid 4h train forecasts is refused by
  name, as a run with no base rate is, and the refusal says how many more the
  model cutoff left out, if any. That makes the per-run "N left out at the
  model cutoff" note unreachable (a validation question on or before the
  cutoff leaves every train question out with it), so it is gone. The verdict
  says "not met" when one skill that can be read has its lower end at or below
  0, naming the other if it cannot be read, and "cannot be judged" when the
  runs make fewer than five blocks or, with none failing, a skill cannot be
  read. The single-run probe report (`score --replay-db`) prints the prior per
  horizon and, on the validation and holdout segments, both skills against it.
  On the acceptance data: headline -0.012 [-0.025, +0.002] on six blocks, up
  against down +0.001 [-0.061, +0.060] with its moves in five of them; not
  met.

### Added

- **uniswap_v3: carry targets and the `external_weights` strategy (carry
  plan PR 3).** The spot leg of the carry sleeve. A `targets` table (schema
  v7) holds what an outside coordinator said to hold of a token at a bar,
  keyed and governed like `verdicts` (belongs to no run, written once, never
  rewritten) with the weight as decimal text, when it was written and the
  SHA-256 of the handoff file it came from; a `0` weight is a target (an
  exit or a stay-out day), and the handoff's `action` is deliberately not
  stored. A `targets: {source}` config section, part of the snapshot, has
  the strategy's view carry that source's targets (`MarketView.targets`,
  `target_source`, `latest_targets`; one shared checker with the verdicts,
  typed through a Protocol) and binds the run to daily bars, since a
  target lands on one bar. The `target` command reads the coordinator's
  handoff (`contrib/carry`'s JSON: version 1, unknown keys ignored, the
  weight checked to lie in 0–1 and not sized again, the boundary a UTC
  day's) and writes the spot weight at the boundary it is for, only while
  `as_of <= now < as_of + 1 day`: no file yet, a boundary not reached, or
  one a day or more old exit 3 so the visit tries again later and does not
  run `paper` on a day the coordinator missed; an unreadable document, or a
  config that trades any token but the handoff's (the row could never be
  taken back and the strategy would refuse the bar for good), exits 1
  before anything is written. The insert is the check: a row already there
  is reported as such, a differing weight warned of and left standing, and
  a run reading the same source that had already decided the bar is named
  on stderr. The `external_weights` strategy holds the coordinator's
  weights at a bar that has them (an entry from nothing and an exit to
  nothing are traded whatever the band, so a weight at or below the band
  is not swallowed), holds still at a bar without any (the plan's D5: a
  missing or stale handoff leaves both legs where they are, and the paper
  visit warns of each such bar), and refuses a bar with targets on some
  traded tokens and not others. `status` prints the targets' coverage
  beside the verdicts' and, per decision, the targets the store holds now.
  (#349)

- **hyperliquid_perp: the file-target decision provider (carry plan PR 2).**
  A new top-level `decision_source:` config block picks the provider a run
  asks each 4h cycle: `engine` (the TradingAgents engine behind an LLM; the
  default, and byte-for-byte what every run before the block existed was)
  or `file_target` with a `target_path`, which reads the carry coordinator's
  handoff document and never calls a model — so the run needs no
  `OPENROUTER_API_KEY` on either lane, and `ai_inputs.model` records
  `file-target`. The engine provider's market-context half (fetch, guards,
  payload, `ai_inputs` facts) became a shared abstract base that also
  stashes the cycle's own clock; the file provider renders the document's
  perp leg (`short` at its margin, or `flat`) as the decision contract
  and puts it through the same `parse_target_decision`, so an off-grid
  margin fails closed exactly as a model's would. The targets apply while
  `as_of_ms <= cycle clock < as_of_ms + 1 day` (not the market context's
  `as_of`, which is the last closed candle and trails the cycle by up to
  four hours); every cycle in the window re-asserts them. Outside it — no
  file, another coin or version, a document that contradicts itself — the
  cycle is a VALID `maintain_current` whose rationale starts with
  `carry handoff unusable: ` plus a WARNING, both legs holding (plan D5);
  a document for the next boundary, already written at 23:50, is
  `carry handoff pending: ` at INFO, and more than a day ahead is a fault
  again. The document a decision was built from is kept beside its payload
  as `<payload>.handoff.json` with the digest of the bytes read. A
  `target_path` whose directory is missing, that is itself a directory, or
  whose filesystem errors at startup is refused as an `EngineConfigError`
  (exit 1 fresh, protection-only over a live position). `decision_source`
  joins the resume drift comparison (parsed, so an absent block equals an
  explicit `engine`, and an old genesis switched to `file_target` warns),
  and `contrib.replay` refuses a run with any `file-target` row by name:
  no model was asked, so there is no question to score or replay.
  (#347)

- **`contrib/carry`: the carry coordinator (carry plan PR 1).** A new
  package for one hedged book — short the Hyperliquid perp, hold the
  Uniswap spot — that places no orders and writes into neither venue's
  store. `python -m contrib.carry signal --coin ETH --out <handoff.json>
  --research-db <autoresearch.sqlite>` fetches the funding window into the
  research store (the research package's own forward walk, so the venue's
  500-record cap loses nothing), reads one rule at the next UTC day
  boundary — the latest settlement's z-score against the trailing 30 days
  (the perp package's own `funding_zscore`), enter at z ≥ 1.5 while the
  rate is positive, exit at z ≤ 0.5 or a non-positive last-day mean once
  held 3 days — and writes ONE handoff document naming the perp target
  (short at 30% margin, or flat) and the spot weight (the perp notional
  over the spot run's equity, both read with read-only `sqlite3` and
  stamped with the instant their store wrote them; a known dead leg sizes
  to 0 with a warning). The document also records the rule's parameters.
  A reader ages the document by `as_of_ms` (act only while
  `as_of_ms <= now < as_of_ms + 1 day`), fields may be added under the
  same version, and the coordinator refuses to decide on a settlement
  older than `--max-reading-age-hours` (3) or a funding walk that did not
  reach its end. A run within 6 hours after a midnight decides that
  midnight, not the next. The handoff is also the coordinator's memory:
  the next run reads it for its position, and refuses another coin's
  file, a later boundary, or a file it cannot parse rather than entering
  twice; a rerun of a decided boundary keeps the decision and only
  refreshes the sizing. `history` replays the same
  three calls over the stored funding and prints days in, entries and
  exits, and what the short leg collected. The borrow is funnelled through
  `upstream.py` as replay's is; no package under `contrib/` may import
  this one, and it never imports `contrib.uniswap_v3` or `contrib.replay`.
  The perp-side reader
  (PR 2), the spot-side `targets` table (PR 3) and the report with the
  deployment (PR 4) follow.

- **`contrib/uniswap_v3`: the Linux schedule and the Lightsail deployment
  (`schedule/`).** The paper runs move to the Lightsail host the Hyperliquid
  paper run is on, beside it and apart from it: their own checkout
  (`/home/trader/uniswap-paper`, detached at one commit), venv, `.env`,
  store (`/home/trader/data/uniswap/paper.db`) and systemd units
  (`uniswap-v3-paper.service`, a oneshot as `trader`, and
  `uniswap-v3-paper.timer`, three visits a day at 00:10, 01:10 and 02:10
  UTC, persistent; a visit has 55 minutes, and short of memory it is the
  one the kernel takes, `OOMScoreAdjust=500`), so that neither deployment
  restarts the other.
  `schedule/paper-visit.sh` is one visit, the Windows script's Linux twin
  with its settings in `paper-visit.local.sh` beside it: the control run's
  `paper`, then today's `backfill`, the `verdict` and the AI-gated run's
  `paper`, each only when the one before exited 0, and the visit exits with
  the first code that was not 0 (so the judge failing never holds the
  control run, and the AI run never decides a bar before its verdicts are
  there); an empty run id leaves its steps out, said in the log, and both
  empty is exit 1. `schedule/lightsail-install.sh`
  installs or upgrades it all in one `sudo sh lightsail-install.sh
  <commit>` (clone or fetch, detach, venv, templates of `.env` and the
  settings when they are not there, the package's tests, the units, the
  timer put back the way it was found; safe to run from the checkout it
  rewrites, being parsed whole first). The judge gains
  `agent.ask_within_seconds` (default four hours, at least one, which the
  first visit always clears): asked later than that after a bar's
  boundary, `verdict` leaves the tokens not yet judged unrated instead,
  verdicts already stored standing, since the judge reads through the
  moment it is asked and would see hours past the fill the run trades at;
  the rule "no verdict, or a REVIEW, is no rating" now lives once, in
  `domain.verdicts.usable_rating`, for the strategy and the replay alike.
  The Windows visit script checks the log is still writable right before
  its one step, exit 4 otherwise, as the Linux one does before each. The
  replay summary gains `unrated`,
  the bars a call decided, for a run that reads verdicts, on which some
  traded token had no rating (no verdict, or a `REVIEW`; a bar skipped as
  suspect is not one); `paper` warns of
  them on stderr, and `report` prints,
  for such a run, how many decided bars saw a verdict on every traded
  token, on some and on none. The RUNBOOK is rewritten around the host:
  the install, the two configs and the two runs (`trend_vol_weights` as the
  control, `ai_gated_weights` beside it, on one store), the daily checks
  over `journalctl` and the log, and what to do before the judge's model
  is changed; the Windows Task Scheduler is its appendix. The judge's
  model stays the Hyperliquid paper run's. `schedule/.gitattributes`
  keeps the scripts and the units LF on a Windows checkout.

- **`contrib/uniswap_v3`: the agent layer and `verdict` (`agent/`).** The
  package now asks the TradingAgents graph for its verdicts. `python -m
  contrib.uniswap_v3 verdict --config C --db D [--at BOUNDARY]
  [--fake-rating RATING]` asks the judge about every traded token at the
  latest bar whose boundary has passed (`--at` names an older one only
  with `--fake-rating`, since the judge reads data through the day it is
  asked on; a suspect bar, which no run decides, is not judged) and
  writes each verdict into the store's `verdicts` table (schema v6, #333)
  under the config's `verdicts.source`, with the judge's words, the
  reports its agents wrote on the way, the spot context it was handed and
  the time it took in a sidecar at `verdicts/<source>/<token>-<bar>.json`
  beside the store, named by the row with its digest. A verdict the store
  holds is not asked for again, and each is written as it is given, so a
  judge that fails on the second token keeps the first and the next visit
  asks about the rest; a failure the provider, the network or a data
  vendor says may pass (a rate limit, a timeout, a server error, an empty
  balance, a connection error, a vendor throttled or down) exits 3, as
  `paper` says "try again later", and so does a bar not yet in the store;
  any other failure, from a model the provider does not serve to any other
  error inside the engine, exits 1; a `REVIEW` is recorded as a verdict
  and warned of. The judge is the
  engine's graph over the config's new `agent` section (provider, the two
  models, analysts among market, social and news, since the engine's
  fundamentals analyst reads a company's statements, completion cap; the
  defaults are the Hyperliquid paper run's judge, so the two scorecards
  compare; the sidecar keeps them), with the spot context from the store's
  closes appended to the instrument context every agent reads: the close,
  its change over 1, 7 and 30 bars, the realised volatility over 20 (a
  missing or suspect bar is told as a gap), and what a rating does,
  nothing about any run's holdings, the rule's state or the multipliers.
  The engine's logs and cache go under `<store dir>/tradingagents/` and
  its memory log is left off. The volatility estimator, the UTC text and
  the price and percentage formats are now shared by the rule strategy,
  the CLI and the agent layer (`domain/decimal_context.py`,
  `domain/times.py`). `--fake-rating` records a rating without a model
  for a rehearsal, and is refused by a store that holds real verdicts of
  the source, since a verdict is never rewritten. The engine is imported
  from `agent/` only (the tests aside), lazily; the isolation guard pins
  that, and
  `tests/test_upstream_names.py` pins the rating strings, the report keys
  and the config keys to the engine's own. `agent` is not part of the
  config snapshot. The smoke test `tests/test_agent_smoke.py` asks the
  real judge once.

- **`contrib/uniswap_v3`: an AI-gated strategy, `ai_gated_weights`
  (`strategies/ai_gated_weights.py`).** A third strategy through the same
  `Strategy` port and the registry, and the first to read the verdicts the
  view carries (schema v6, #333). The rule strategy `trend_vol_weights` is
  its `rule` and its guardrail: each token's weight in the rule's target is
  multiplied by the multiplier of the rating the verdict on that token gave
  at the bar (`multipliers`, one per rating, each in [0, 1] and not rising
  from Buy to Sell; the example's are 1, 0.75, 0.5, 0.25 and 0). A token
  with no verdict at the bar, or a `REVIEW` one, takes on no new risk: its
  target is its present share (cut to the weights' four places) capped at
  the rule's weight, so it is neither bought nor added to, and is still
  sold down when the rule says so; a token the rule has out of trend is at
  zero whatever was said. So every token's target is at most the rule's.
  The band and the rebalance trigger are the rule's. A view without a
  verdict source (the strategy in a config with no `verdicts` section) is
  refused on the first bar, so the strategy cannot run on as the rule with
  a judge that is never heard; the engine now reports a strategy's
  `ValueError` as `failed: the strategy refused the bar at ...` and stops,
  as it does its other failures, instead of letting a traceback out. The
  path a decision took is read back from the store, not from a new column:
  `decisions.verdict_digests` is `{}` for a bar with no verdict and holds a
  `REVIEW`'s digest for one with that, and `status --run-id` now prints
  what each decision saw of every traded token as `<token>=<rating>`,
  `none` for a token without a verdict, or `changed` when the store now
  holds something else at that bar than the decision saw, the difference a
  replay warns of. What the two weight strategies share now lives in
  `strategies/rebalance.py`: the bounded-decimal check (`require_decimal`),
  the cut to a weight's four places (`floor_weight`) and the exact
  remainder to the quote token (`weights_with_quote`). A backtest replays
  the verdicts the store holds and asks no judge; the `verdict` command
  (the entry above) writes them.

- **`contrib/uniswap_v3`: a rule strategy, `trend_vol_weights`
  (`strategies/trend_vol_weights.py`).** A second strategy next to the
  `fixed_weights` placeholder, through the same `Strategy` port and the
  registry: a token is held while its close is above the simple moving
  average of its last `trend_window` closes, at a weight of `target_vol`
  over its realised volatility (the sample standard deviation of its last
  `vol_window` log returns, annualised by `bars_per_year`), capped at
  `max_weight`; weights that add up to more than 1 are scaled down to 1,
  the rest stays in the quote token, and the portfolio is rebalanced when
  a share drifts more than `band` from its target. Suspect bars are left
  out of the series, and with too few bars for the windows the target is
  all quote. `target_vol` is a budget per token, and the windows count bars
  and go with the bar length. The band check and the exact-params check
  both strategies share now live in `strategies/rebalance.py`, and
  `domain/decimal_context.py` gains `decimal_sum`. On the backfilled daily
  bars from 2022-04-01 to 2026-10-04 with modelled fills, the example's
  50/20/0.40/0.5/0.05 returns +197.61% against the placeholder's +28.67%,
  at the same drawdown (about 43%) and five times the rebalances; one
  cycle, untuned, so only "not plainly bad".

- **`contrib/uniswap_v3`: an executor that signs, on a local anvil fork
  only (`chain/swaps.py`).** `ChainExecutor` quotes a swap at the latest
  block and refuses it, sending nothing, when the quote is below the swap's
  `min_amount_out` or the pools give none (as it does when the approval's
  or the swap's gas estimate says it would revert); it then sets the
  router's allowance to exactly the amount sold (down as well as up),
  sends the swap to SwapRouter02 inside
  `multicall(deadline, ...)` with that same minimum as `amountOutMinimum`
  and a deadline from the pending block's time (an idle anvil's latest
  block does not move), and fills it with what the receipt's `Transfer`
  events paid the wallet, its gas the approval's and the swap's at the price
  each paid. A `Rejection` means the wallet did not change. Once a
  transaction was mined, a swap that only spent gas raises `SwapNotFilled`,
  one that was mined and whose receipt cannot be read as a fill raises
  `SwapOutcomeUnknown`, and a receipt that never comes raises
  `TransactionUnconfirmed`, each naming every transaction sent. These are
  `SendError`s, which are not `ChainError`s: no handler of reads catches
  one. The guard is `chain/fork.py`: `open_fork` takes only a URL whose
  host is a literal loopback address (`localhost` is refused, since a hosts
  file can point it elsewhere), and the node there must name in
  `anvil_nodeInfo` the URL it was forked from (a fork answers to mainnet's
  chain ID, which cannot tell it from mainnet), which `Rpc.node_info` then
  scrubs from every error and log line as it does the node's own URL; the
  executor asks again when it is built. The scrubbing now also covers a
  URL's pieces percent-decoded. It signs only as one of anvil's ten dev accounts,
  derived from the public test mnemonic, and `TransactionSender` refuses
  any other account. `chain/transactions.py` signs an EIP-1559 transaction
  with the chain ID named, sends it once (never retried: a send that fails
  looks for the receipt instead), and waits for the receipt. `Rpc` gains the reads
  a sender needs (`transaction_count`, `estimate_gas`,
  `max_priority_fee_wei`, `receipt`, `pending_header`, `node_info`) and
  `send_raw_transaction`; a fork is reached directly, on a session that
  reads no proxy (`HTTP(S)_PROXY`, `ALL_PROXY`) or other setting from the
  environment (`rpc.http_provider_at(..., direct=True)`);
  `constants.SWAP_ROUTER_02` is checked on chain as QuoterV2 was. A run's
  source of fills gains `chain`, which a fork or a live run must use and no
  other run may; `open_engine` refuses an executor that signs until the
  step can record a rebalance a signed swap left half done, so `start_run`
  refuses a fork or a live run for now rather than store one that could
  never be opened. A fork or a live run stored earlier with model or quoted
  fills (only tests ever started one) is no longer read. The executor is
  not wired to the engine yet. `tests/test_chain_fork_smoke.py` (smoke: needs `anvil` and an
  archive `ETH_RPC_URL`) starts its own fork and runs the round trip USDC ->
  WETH + WBTC -> USDC, checking each balance against the fills; RUNBOOK §10
  says how.

- **`contrib/uniswap_v3`: a schedule for the paper run, `status --run-id`,
  when each bar was decided, and the package's README and RUNBOOK.**
  `schedule/paper-visit.xml` is a Windows Task Scheduler task that runs
  `schedule/paper-visit.cmd` at 00:10, 00:40 and 01:10 UTC every day: the
  first visit decides the bar that closed at 00:00, and the other two find
  it decided (exit 0) or retry one that exited 3. The task never starts a
  visit beside a running one, stops one after 25 minutes, and runs a visit
  missed while the machine was off once it is back. The script appends each
  visit's output, unbuffered, to `data/paper-visits.log` (the new, gitignored
  `data/` of the package) between a header line and an `exit <code>` line,
  and exits with the visit's code; it exits 4 without running the visit when
  it cannot get to the repository or write the log, or when `PYTHON` names a
  path that is not there. Its settings are
  defaults, overridden by a gitignored `schedule/paper-visit.local.cmd`. It
  passes no opening balances, so a mistyped `--db` or `--run-id` exits 1
  instead of starting a run. The RUNBOOK runs the schedule from a worktree of
  its own, upgraded on purpose, so that pulling the main checkout does not
  change the code under a running paper run. A decision now
  keeps `decided_at`, the time of the call that decided it: a paper
  visit's, or a backtest's (`decisions.decided_at`, schema version 4; a
  decision stored earlier has none). `status --run-id <id>` prints, after
  the store's bars, the run's holdings, its value, its return as `report`
  measures it, and its latest `--bars` decisions with when each was made; for
  a paper run, how long after its boundary, and whether the run is up to date
  with the clock or how many passed boundaries it has left undecided. It
  still prints when the run has decided nothing or cannot be measured, and
  says why.

  **A store another program holds now exits 3, not 1.** When SQLite reports
  the store locked for longer than a command waits (another command writing
  it, a database browser, a visit the schedule stopped), the command says
  `try again later` and exits 3: the lock is let go of, and a later run may
  get through. `StoreBusy`, a `StoreError`, says so. A store at schema
  version 3 that cannot be written is no longer read: version 4 has to be
  written to it first. `README.md` describes the package's
  modes, architecture, commands, exit codes, config and how to add a
  strategy; `RUNBOOK.md` covers starting a paper run, registering the task,
  the daily check, what each log line means, starting over, data gaps,
  changing the node, checking a paper run against a quoted backtest, and a
  systemd timer for Linux. `engine.backtest.replay` and `run_backtest` take
  `now` in place of `created_at`, and `open_engine` takes `now`.

- **`contrib/uniswap_v3`: `paper`, and fills quoted by the pools.** The
  package can now run a paper sandbox. `python -m contrib.uniswap_v3 paper
  --run-id <id>` is one visit of a `mode=paper` run (`paper.py`): it reads
  the bars the chain has closed since the run's latest decided one into the
  store, creating the store when there is none, and decides them, oldest
  first, through the same step a backtest uses. A new run starts at the
  latest boundary, with `--balance` and `--gas-eth` as its opening balances.
  Run again before the next boundary, it reports that the bar was already
  decided and writes no decision. Fills come from the new `QuoteExecutor`
  (`engine/executors.py`): each swap is quoted on QuoterV2 at the bar's fill
  block, `execution.delay_blocks` after the first block of its boundary, the
  block a modelled fill is dated. The block is fixed by the bar and not by
  when the visit runs, so a late visit, or one that catches up on several
  bars, fills each as an earlier visit would have. A quote below the swap's
  `min_amount_out`, a quote of nothing, a quote that reverts with a reason
  of a pool's and a pool out of liquidity reject the rebalance; any other
  failed read leaves the bar undecided, and so does a revert QuoterV2 has
  no reason for (a swap that ran out of gas under the node's cap for a call
  reverts so), which exits 3. Gas is the quoter's estimate plus the new
  `execution.quote.gas_overhead_units` (default 50000, once per swap: the
  estimate covers the pools' swaps alone), at the fill block's base fee.
  `backtest --fills quoter` fills a backtest the same way from an archive
  node, so it repeats a paper run over the same bars, and beside a
  `--fills model` run of the same range it shows what the model leaves out.
  A run keeps where its fills come from (`runs.fills`, schema version 3;
  runs stored earlier read as `model`), is not carried on from another
  source, and `report` prints it. A paper visit exits 3, having decided
  nothing, while the node's chain has not reached the latest boundary or
  its bar's fill block; it exits 0 once the bar is decided, whatever the
  decision, and also, with a warning, when the chain had no answer at the
  boundary. It warns on stderr as well of a rejected rebalance, of a bar
  skipped as suspect and of stored readings found to be off the final
  chain, and exits 1 when its clock is behind the run. A store written
  before this is brought to schema version 3 the first time any command
  opens it; a file at an older version that cannot be written is refused.

  **Two defaults moved, so a run stored before this is not carried on.**
  `bars.max_twap_deviation` is now `"0.02"` (was `"0.05"`, which no bar
  of the mainnet history since 2022 reached), and the config snapshot gained
  `execution.quote`. A run is continued only under the snapshot it was
  started with: use a new run id.

- **`contrib/uniswap_v3`: `backtest` and `report`.** The package can now run
  a backtest: `python -m contrib.uniswap_v3 backtest --run-id <id> --from
  <date>` replays the stored bars of a range through the engine's step, one
  decision per bar, with fills from the offline model, and writes them as a
  `mode=backtest` run (`engine/backtest.py`). It reads no chain and needs no
  web3. A new run takes its opening balances from `--balance TOKEN=AMOUNT`
  (repeated) and `--gas-eth`; the range ends at `--to`, or at the store's
  latest bar. The bars a strategy sees when a bar is decided are every
  stored bar up to that one, those before `--from` included, and none after
  it. A boundary of the range without a bar is not decided: the first line
  counts them, a warning on stderr names the first and last, and the exit
  code stays 0; a range without a single bar exits 1. The same command run
  again decides nothing twice, and a stored run is carried on without its
  opening balances. A run only goes forward: carrying one on from a `--from`
  that would leave stored bars undecided behind it exits 1, and so does a
  range that holds a bar backfilled after the run had passed its boundary. `backtest`
  also warns on stderr, still exiting 0, when bars were decided on readings
  that were not final yet, when a bar decided earlier now reads differently
  in the store, and when rebalances were rejected because the gas balance
  ran out. A config whose strategy cannot be built starts no run, so its
  run id stays free. `report --db <file> --run-id <id>` prints a run of any
  mode: its decisions by outcome, and its start, end, return and maximum
  drawdown beside two comparisons (the opening balances left untouched, and
  the opening value held in the quote token), then rebalances, swaps, the
  value sold, turnover and the costs split into pool fees, slippage and gas
  (`domain/metrics.py`). Equity is the value of the traded balances less the
  gas paid so far, each fill's gas valued at its bar's WETH price; the gas
  balance itself is not counted. Suspect bars are left out of the curves,
  and the two comparisons pay no cost. `report` reads its rows in one
  transaction, so what it prints is one view of the store even while a
  backtest is writing, and it says how many bars were decided on readings
  that were not final yet.
  `report` takes the run's config from the run, not from a file. A skipped
  decision now says why its bar was suspect: `reason` names every cause and
  `reason_code` (`SkipCode`) is the gravest of them, in the order
  `reorged`, `close_block_mismatch`, `twap_deviation`; a bar handed to the
  step with no reason gets `unspecified`. A
  skipped decision stored without one no longer reads; no command wrote a
  run before this one. The store is now kept in SQLite's write-ahead log
  mode, so an open store has a `-wal` and a `-shm` file beside it; every
  command still syncs each commit to disk except `backtest`, whose rows can
  be made again. A store file that cannot be written is left in the mode
  it has, so `status` and `report` still read a read-only copy whose
  schema is up to date.

- **`contrib/uniswap_v3`: the engine's step, offline (`engine/`).** The
  package can now decide a bar: `Engine.step` takes the bars up to the one
  being decided and writes one decision for it, in any run mode. There is no
  command for it yet (the backtest command is the next change), and still no
  key and no signing. A bar the run has already decided is reported and left
  alone, so a rerun does nothing twice. A suspect bar is recorded as skipped
  without the strategy being asked. `Hold` records only a valuation. Target
  weights are turned into swaps (`domain/routing.py`): each sells a token
  the portfolio holds too much of straight into one it holds too little of,
  along the configured pools, and a transfer worth less than
  `execution.min_trade_value`, or too small to buy one unit of its token, is
  left out. The swaps are applied together or not at all: when the executor
  refuses one, or the gas balance does not cover their gas, the decision is
  recorded as rejected with the reason in words and a reason code
  (`executor` or `gas`), the balances stay as they were, and the next bar is
  decided afresh. A strategy that raises, or answers with anything but
  `Hold` or weights over exactly the configured tokens, stops the run and
  leaves the bar undecided; so do swaps that cannot be planned or that sell
  more than the ledger holds.
  **`SwapIntent` changed shape**: it now carries the `Token` sold, the route
  (the pools in the order crossed, so USDC to WBTC through WETH is one
  swap), `amount_in` and `min_amount_out`; neither amount may have more
  decimal places than its token, and a `Fill` below the minimum cannot be
  built. **`Executor.execute` now takes the bar** in place of a block
  number: the executor chooses the block and the fill says which it was.
  `ModelExecutor` (`engine/executors.py`) fills from the bar alone: the
  close price after the pools' fees, less `execution.model.slippage`, with
  gas at `execution.model.gas_units_per_hop` per pool at the bar's base fee,
  dated `execution.delay_blocks` after the boundary's first block. The
  ledger (`domain/ledger.py`) keeps the traded balances and a separate ETH
  balance that gas, and nothing else, is paid from; it is exact beyond the
  28 digits prices are worked at. The store gains `runs`, `decisions`,
  `fills` and `valuations` (schema version 2; an existing store is migrated
  when it is opened, by any command, `status` included). A decision is keyed
  by run and bar, and keeps the bar's close block and that block's hash and
  finality as the store said when it was decided; its outcome says whether
  the bar was suspect. The store refuses a step that does not follow on from
  what it holds: one on a bar no later than the run's latest, or one whose
  ledger is not the run's current ledger with the step's fills applied, so
  two writers on one run cannot both pass. A run is not started with
  balances that are all zero or that have more decimal places than their
  token. Applying fills together or
  not at all is sound only for fills that change nothing outside the ledger;
  a signing executor is not to be wired to this step as it stands. A run keeps a snapshot of
  the config it was started under, in the config file's own shape, and is
  not continued under a changed one: the comparison is of the whole text, so
  a config key a later version adds means a new run.
  The config's new optional `execution` section holds those four numbers
  and `max_slippage`; a `model.slippage` above `max_slippage` is refused, since the model
  would then refuse every swap. **A config's pools must now form a tree that reaches every
  token from the quote token**: one path of pools then joins any two tokens.
  The shipped example already does.

- **`contrib/uniswap_v3`: the bar store and `backfill`.** The package has its
  own SQLite store (`store/`), shared with no other package, and a command
  line: `python -m contrib.uniswap_v3 backfill` fills the store from an
  archive node and `status` prints what it holds. There is still no engine,
  no key and no signing. A row of `bars` is one pool's reading at one bar
  boundary (`domain/bars.py`, `PoolBar`): the pool's `slot0` and its TWAP at
  the end of the last block before the boundary, with that block's number,
  hash, time and base fee. It belongs to no run. A bar is one day unless the
  config's new optional `bars` section says otherwise, and a boundary is a
  multiple of the bar length since the epoch, so a one-day bar closes at
  00:00 UTC. The engine's `Bar` is built on the way out
  (`store/bar_source.py`): each token priced in the quote token through the
  configured pools, and suspect when a pool's close is further from its TWAP
  than `bars.max_twap_deviation` (5%), its block turned out not to be on
  the final chain, or the pools' readings disagree on the close block. A gap
  in the series and a move beyond `bars.max_move`
  (50%) are flagged and do not make a bar suspect. The flags are worked out
  when a bar is read, from the readings and the config's limits; they are
  not stored, and nothing is deleted. `backfill` can be repeated: a boundary
  already stored is not read again, a boundary's readings are written in one
  transaction, and a duplicate row is impossible by the table's key. A
  reading taken from a block that could still be replaced is stored as
  `pending`, and the next run checks it against the final chain and marks it
  `final` or `reorged`. A reverted TWAP read (an oracle that does not reach
  back the window) leaves its boundary unwritten and the run goes on, with a
  warning on stderr; any other chain error ends the run, exit 3 when a later
  run may succeed (the node could not be reached, is behind, or answered a
  read with an error) and 1 otherwise. `backfill` refuses a range that
  starts before
  `constants.EARLIEST_BAR_TIME`. `BlockHeader` now carries the block's hash.
  The config's new optional `rpc.url_env` names the environment variable the
  node's URL is read from; a value that is not a variable's name is refused
  without being echoed. A bar length must divide a day. A series holds
  one TWAP window: `backfill` refuses to add to a store whose readings were
  taken over another window than the config's, and so does building a bar
  from one, so a changed `bars.twap_window_seconds` needs a new store. A
  `backfill` whose node has not reached a boundary that passed
  five minutes or more ago exits 3, since the node's head is behind. The store's schema
  is versioned
  (`schema_migrations`), and a database some other program created is
  refused before anything is written to it.

- **`contrib/uniswap_v3`: the chain reader (`chain/`).** The package can now
  read an Ethereum node; it still has no engine, holds no key and signs
  nothing. `chain/rpc.py` opens the endpoint named by an environment variable
  (`ETH_RPC_URL` by default), refuses a node on another chain before its
  first read, and offers the latest block's header, the header of a named
  block and a contract call at a named block. A connection error, a
  timeout, a response cut short, a body that is not JSON, an HTTP 408, 425,
  429 or 5xx and a JSON-RPC rate-limit error (code -32005 or 429) are
  retried with a doubling wait;
  every other failure raises at once. The `ChainError` classes in
  `chain/errors.py` are grouped by what a caller can do: under
  `TransientChainError` (try again later), `RpcUnavailable` and
  `BlockNotFound`; under `UnansweredRead` (this read has no answer),
  `CallReverted`, `InsufficientLiquidity`, `MalformedResponse` and
  `RpcRejected`; and `RpcConfigError` (nothing will work until the setup is
  fixed: no URL or one that cannot be requested, the wrong chain, an HTTP
  401 or 403, or a node that does not keep the history asked for). A call
  that does not fit its ABI raises web3's own exception and asks the node
  nothing. No read answers with a guess. The URL ends in the API key, so it
  is kept out of every exception,
  which does not carry the original as its cause or context either, and out
  of the log: once an endpoint is opened, the message and traceback of every
  log record of `web3`, `urllib3` and `requests` are scrubbed as the record
  is created, through a process-wide log record factory. On top of that:
  `chain/blocks.py` finds the first block at or after a time by bisection
  from the latest block, raises if the node reported block times out of
  order, and keeps the timestamps of final blocks from a search that passed
  that check to narrow later ones; `chain/pool_price.py` reads
  a pool's `slot0` and its time-weighted mean tick from `observe`;
  `chain/quoter.py` quotes an exact-input swap through QuoterV2 with
  `eth_call`, over one pool or a packed path of several, and refuses a quote
  in which a pool ran out of liquidity; `chain/gas.py` reads
  a block's base fee; `chain/units.py` converts whole-token `Decimal` amounts
  to raw integers and back exactly, refusing an amount with more decimal
  places than its token has. `constants.py` gains the QuoterV2 address,
  checked against Uniswap's deployments page and on chain. The suite replays
  JSON-RPC responses recorded from an archive node
  (`tests/fixtures/mainnet.json`, re-recorded by `tests/fixtures/record.py`)
  and never reaches a node (two tests connect to a closed loopback port);
  two `smoke` tests read a real node, are skipped without `ETH_RPC_URL`, and
  are left out of CI. The package's extra dependencies are in its own
  `contrib/uniswap_v3/requirements.txt` (`PyYAML`, and `web3>=7.16,<8`: web3
  8 needs an `eth-account` the Hyperliquid SDK does not allow), not in the
  repo-root `requirements.txt`, which the paper deployment installs on its
  server.

- **`contrib/uniswap_v3`: the skeleton of a Uniswap v3 spot execution
  package.** A strategy answers "what should the portfolio's weights be" and
  an engine, still to be built, turns the answer into swaps; the same engine
  step is meant to run as a backtest, a paper run, a mainnet-fork run and a
  live run. This first piece has no engine, reads no chain, holds no key and
  signs nothing. It adds the value types (`domain/types.py`: `Token`, `Pool`,
  `TargetWeights`, `Hold`, `Bar`, `MarketView`, `Portfolio`, `SwapIntent`,
  `Fill`, `Rejection`, `RunMode`), each frozen and checked on construction;
  the pool price conversion (`domain/prices.py`), which turns a
  `sqrtPriceX96` or a tick into a whole-token `Decimal` price under one fixed
  decimal context, in the direction the caller names; the ports
  (`ports.py`: `Strategy`, `BarSource`, `Executor`, `BlockLocator`,
  `GasOracle`, `Clock`); the Ethereum mainnet address tables for USDC, WETH
  and WBTC and the two 0.05% pools between them (`constants.py`); a YAML
  config loader (`config.py`) that names tokens and pools by their keys in
  those tables, so a config cannot supply an address, and refuses unknown
  keys; and a strategy registry with one placeholder, `fixed_weights`, which
  asks for its fixed weights again whenever a token's share of portfolio
  value is more than a band away from its target. The package imports no
  other package under `contrib/` and none imports it; `domain/` and
  `ports.py` import the standard library and each other only, and are
  type-checked by the CI mypy job. `tests/test_isolation.py` reads the sources to hold both
  rules. CI runs the package's suite in a new job, `uniswap_v3 tests
  (py3.12)`.

- **The trend guardrail's shadow report: `python -m contrib.replay guardrail
  --run-id A [--run-id B ...] --research-db PATH`.** The trend guardrail
  (decided 2026-10-02, not built into the trader) lets the book hold only the
  side one fixed rule holds: no position against the rule, and none while the
  rule is flat. This command reads that policy against decisions a paper run
  already took. For every finished question it reads the rule's side at the
  decision instant and the side the paper book held once the decision was
  applied (the approved target when an order was created, otherwise the
  position it already had), and gives a verdict: `pass`, `block_to_flat` (an
  order's target the guardrail refuses), `close_position` (a held position it
  refuses) or `rule_unknown` (a position held where the research store does
  not reach the question, or where the rule could not be evaluated at that
  bar; a flat book passes there). The summary prints the counts and lists the
  refused questions, the first twenty of them. Three readings
  were decided with the report and bind the guardrail when it is built: a
  blocked order sends the book flat, also when it reverses a position the
  guardrail allowed; the guardrail reads the book, so a cycle where the model
  gave no decision is judged on the position held; and each question is read
  against the book the run actually had, so the verdict counts are questions
  on which the book was outside the guardrail. Beside them the summary prints
  how often the guardrail would have acted (`interventions`: each blocked
  order, and each refused position once however long it stayed held) and how
  many of the closes rest on a cycle with no decision. When some questions
  have no rule side it says how many before concluding anything (and how many
  orders it could not judge for that reason), and it says "would have changed
  nothing" only when
  every question was read and none refused; a run with no rule side for any
  question is refused, exit 1. The replay starts flat at the store's first
  bar, so the report names the bar the rule first takes a side at and how many
  questions were read before it. The cycles that are not questions (failed
  before an input row, still in progress) are printed too. Nothing is scored
  and no later price is read; `--out DIR` writes one CSV row per question
  beside the summary. The trading daemon, its store and its schema are
  untouched. The rule is a spec file committed in the research package,
  `contrib/autoresearch/guardrails/btc-20d-breakout.json` (on 4h bars: enter
  on a close beyond the 120-bar channel, leave on a close beyond the 55-bar
  one), named in reports as `<file stem>@<spec hash prefix>`. It is not a
  promoted trial and is not in the ledger: it was admitted on other terms
  (written down before any result, measured on long history, never tuned),
  and a test pins its hash. `contrib/autoresearch/guardrail.py` replays it
  over a store's whole history through the new
  `evaluator.replay_sides`, which keeps the side after every bar;
  `replay_position` is now that record read at its last bar, unchanged in
  what it returns. A rule is always replayed on 4h bars (`RULE_INTERVAL`,
  kept beside the rule: a spec counts its windows in bars and carries no
  cadence of its own), so only 4h runs are read. `Decisions.describe_left_out`
  is the first two lines of `Decisions.describe`, split out so both reports
  print them; `describe` prints what it did.

- **The direction probe pooled over several runs, with a block-bootstrap
  interval: `python -m contrib.replay pool --run-id A --run-id B ...
  --replay-db PATH --variant NAME --probe NAME`** (replay plan PR 2.2). One
  run's validation segment holds a dozen questions or so, too few to say
  whether a Brier skill score is clearly above 0, so plan section 5 (written
  before any run) sets the bar on the pooled figure: the 4h headline skill
  over the validation questions of every run, each cut by the split pinned for
  it in the replay store, with the lower end of a 90% block-bootstrap interval
  above 0, read only with blocks of six and when the runs make at least five
  blocks between them (with one block every draw is the same sample). Each run
  is scored on its own terms (its own flat band and train base rate, through
  the headline of `score --replay-db`, now also available one question at a
  time as `probe_score.headline_scores`), the pooled skill weighs every
  question alike, and the interval is a circular block bootstrap within each
  run: a run of n questions is redrawn as ceil(n/6) blocks of six consecutive
  questions from random starts, wrapping from its last question to its first,
  cut back to n (neighbouring 4h questions share a regime; resampling them one
  by one would draw too narrow an interval, and the circle leaves no short
  leftover block), seeded, so the same inputs print the same interval; the
  seed is printed on the verdict line. A run with no 4h train base rate is
  refused rather than left out. 24h and up-vs-down-given-a-move are reported,
  not judged. (The bar was revised on 2026-09-29, after the first acceptance
  run: see the entry under Changed.) The command reads only: a run without a
  pinned split, or not asked the named probe, is refused by name, the
  holdout is never read, and nothing is written. `score`'s research-store
  lookup moved into a helper the two commands share (unchanged, but its
  warning now names the run). The
  example variant `current-sonnet` now carries its `model_cutoff`: 2026-01-31,
  the last day of the training data cutoff Anthropic publishes for Claude
  Sonnet 4.6 (January 2026).

- **A direction probe for the past papers: `python -m contrib.replay replay
  ... --probe <file>`** (replay plan PR 2.1). The scorecard could see the
  model's sense of direction only through `confidence`, a number the gate
  compares with `min_confidence` / `resize_min_confidence` rather than a
  probability of being right, and only on the questions where the model asked
  for a target (19 of run 3-6's 127, measured 2026-09-24). With `--probe`, the
  replay puts the same questions to a *probe* instead of asking for a
  decision: one more completion per question and repeat, from the variant's
  model, temperature and cap, asking for up / down / flat probabilities 4h and
  24h ahead. It is a separate call and never part of the decision prompt
  (decided 2026-09-24): folded in, it would change the trader being measured.
  The system message is the probe's own text; the human message is the
  payload's `context_text` (and the variant's `extra_context`) under the
  engine's heading with the probe's instructions last, and no format block. A
  probe is a YAML file (`name`, `system`, `instructions`;
  `contrib/replay/probes/direction-v1.yaml` ships), keyed by a digest of its
  two texts, one name per digest, as variants are. An answer is taken when
  both horizons hold exactly `up` / `down` / `flat`, each a JSON number in [0,
  1], summing to within 0.02 of 1 (then normalised); anything else is stored
  as `invalid_probe`, counted and never asked again, so the scored sample does
  not lean towards the questions that are easy to answer. The split pin, the
  holdout's two flags and ledger row, the payload checks, resumption,
  `--limit`, `--dry-run` and the failure classes are the decision replay's;
  the probe runs on 4h runs only, where its two horizons are the scorecard's.
  `score --replay-db --variant` prints one more section per probe, marked
  against the scorecard's own later marks and flat band. Its headline scores
  one forecast per question, the mean of that question's valid repeats (a
  question with no valid forecast but an `invalid_probe` among its repeats
  stands in as the base rate, and the skill without those stand-ins is printed
  beside it): the multi-class Brier score and log loss against the base rate
  (the train segment's up / down / flat shares, the same answer to every
  question), the Brier skill score (0 or below: no direction beyond the base
  rate), the binary Brier score of up against down on the questions that moved
  (which does not depend on where the flat band sits), a temperature fitted on
  the train headline and scored on validation (and the holdout when it is
  read), and a reliability table of the most likely class with its expected
  calibration error; then each repeat on its own and the skill's median and
  range across repeats, as a stability check. A variant asked only the probe
  gets that section alone. The acceptance bar ("clearly above 0 on
  validation") is written into the plan before any run; pooling runs and a
  bootstrap interval come next. `replay.sqlite` moves to schema v3 (`probes`,
  `probe_answers`): a v2 store gains the two tables when a command that may
  create a store opens it, and any other command reads it as written. Two
  ideas from the same comparison (buberlo/jev-trader) are not taken, and the
  plan says why: labelling each decision's outcome while the run trades (the
  scorecard already labels them offline, and live labels would write the paper
  store), and a rule that decides in the model's place when the call fails (a
  4h cycle that fails only skips one decision, while an untested rule on a
  real position would change how the trader trades; revisit if the scorecard's
  unanswered count shows `api_failed` rounds clustering in large moves).

- **Past papers: put the paper trader's recorded questions to another model,
  `python -m contrib.replay replay --db paper_trading.db --run-id <run>
  --variant <file>`** (replay plan PR 2). Every paper cycle already kept the
  perp context and format block its prompt was built from (the payload's
  `context_text` and `format_instructions`, a digest on the input row where
  one was recorded), and the scorecard already graded a recorded answer
  against the price that followed; nothing could ask the same question
  twice. The new command asks each question of one segment
  of the run's split (train by default) to a *variant* — a YAML file naming a
  provider and model, a system prompt file, an optional temperature, cap,
  extra context and training cutoff — as ONE completion (no analysts, no
  debate), through the engine's own `create_llm_client`. The answer goes
  through the same `parse_target_decision` (with the completion's own
  truncation verdict) and the same `risk_gate.evaluate`, under the run's
  genesis `risk:` / `decision:` blocks and the account state its input row
  recorded; a run whose genesis lacks those blocks is refused rather than
  gated at the defaults. Answers go to the package's own `replay.sqlite`
  (`variants`, `answers`, `failures`, `splits`, `ledger`), never to the
  paper store, one row per question, variant and repeat (`--repeats`,
  default 3), written as each is judged, so an interrupted replay resumes
  without re-asking; a call that fails with no status, 408/409/429 or a
  5xx is tried three times, 5 s and 20 s apart, then stops by name. Before the
  first call every payload is read and checked against its row's digest (a
  row that recorded none is read unchecked), and `--dry-run` stops there.
  Questions outside the chosen segment are never opened; the holdout needs
  `--segment holdout --holdout`, and the ledger row saying who asked it is
  written before its first payload is read. A
  variant's identity is a digest of what reaches the model (the prompt TEXT,
  not its path), and a name stands for one variant for the life of the
  store. `score` gains `--replay-db PATH --variant NAME`: one card per
  repeat through the same `score_run` (only the questions that repeat
  answered or had refused; `score_run(only=...)`), the median and range
  across repeats
  (the P&L as a mean per decision, since repeats can answer different
  numbers of questions), and a question-by-question McNemar comparison with
  the paper trader's own answers (or `--against` another variant);
  questions decided on or before the variant's `model_cutoff` day (the
  later of the two with `--against`) are left out unless
  `--include-pre-cutoff` (plan section 6), and `--holdout` records its look
  first. A dry run does not run on the holdout: it reads payloads and
  records nothing. Four rules decided on 2026-09-24: a run's split is
  pinned in the replay store the first time the run is replayed (once the
  replay's checks pass) or its holdout looked at, and every later command
  through that store uses it, so a run still trading does not walk questions out of
  its holdout, and the questions it gains afterwards are left out of that
  exam, counted; `score --replay-db` refuses a variant with no
  `model_cutoff` unless `--include-pre-cutoff` (a new `register` command
  records a corrected cutoff without asking anything); a failed call that
  says the key or model is wrong (401/403/404) stops the replay at once,
  any other 4xx but 408/409/429 is the question's own, recorded as
  unanswered and not asked again unless `--retry-failed`, and everything
  else is retried; plain `score --holdout` needs `--replay-db`, whose
  ledger records the look at the paper trader's own answers too. The
  simple version's scores compare variants with each other, not with the
  paper trader's record: one completion is not the graph it replaces. `score` itself now finds a payload's `.reports.json`
  by the file name of a path recorded with either host's separators
  (`PureWindowsPath`), so a store recorded on one platform and read on the
  other counts its sidecars. Two known differences from the daemon: the
  gate runs at the input row's mark, where the daemon re-read the mark
  moments later, so a
  target on the deadband's edge can land either side; and the position is
  rebuilt from the row's size, margin and leverage, not the books. An example
  variant ships as `contrib/replay/variants/current-sonnet.yaml` (paper-BTC-6's
  model, its training cutoff left for the operator to fill in). The engine
  half of the borrow is imported lazily (`upstream.load_engine`), so `score`
  still never loads `langchain_core`; a test holds that. `pyproject.toml`
  lets mypy read PyYAML and `langchain_core` untyped, as it reads pandas
  (CI's mypy job installs mypy alone).

- **A scorecard for the paper trader's recorded decisions: `python -m
  contrib.replay score --db paper_trading.db --run-id <run>`** (new package
  `contrib/replay/`, replay plan PR 1). The store already held every decision
  (a `decision_attempts` row per cycle, its final `ai_inputs` row and its
  `ai_outputs` row) and the price that followed it (the next cycles'
  `mark_price`), and nothing read the two together. The command marks each
  decision one bar and six bars on — paired by the DECISION instant (the
  nearest later decision within half a bar of `timestamp + k × 4h`), never by
  row order, because cycles go missing, and not by the closed bar's
  `candle_end`, because the scheduler rolls while the mark is the price at the
  decision (a cycle that drifted across a boundary read as a missing cycle,
  with a close minutes away as its "4h" mark); an instant no cycle sits near is
  read from the research store's candle closes with `--research-db`, and the
  CSV says which marks came from it. A question is the attempt's final input,
  not every input row: a retried cycle leaves its earlier tries in `ai_inputs`
  unanswered (22 of run 3's 94 rows), and read row by row they would sit within
  minutes of the answer and get the run refused. Every decision is read twice,
  as the MODEL asked (requested margin, the model's side — read off the side
  the gate preserved, because a rejection is stored as `maintain_current` with
  the refused target kept beside it) and as the RULE executed (approved margin
  when an order was created, the unchanged position otherwise), so the summary
  answers "the model called it / the rule let it through" as a 2×2 rather than
  as one blended hit rate. Net P&L is `exposure × return − cost` under the
  run's own fill model (`runs.config_json`'s `paper_trading.execution`, so a
  maker run and a taker run are costed as they were traded), with no position
  carried between decisions — a re-grading of judgement, not a backtest. Beside
  the hit rates: fail-closed (`invalid_output` / `truncated_output`), clamp,
  rejection and flip rates, how many cycles were retried and how many were
  still in progress or never built a prompt, a `regimes` line counting the
  `prompt_version/model/context_shape` triples pooled (one run-id can span two
  prompt segments), a first line naming any genesis block the costs or interval
  had to be defaulted for, a ten-bucket confidence calibration over the rows on
  which the model asked a target (a `set_target`, or a rejected one — the
  bucket the clamp and rejection rates are over), and three baselines over the
  same answered rows (always long at the margin cap, always flat, the radar's
  `autoresearch_bias` at the cap), each carrying its position and paying its
  own turnover; the 24h Sharpe is printed with an "overlapping, ranking only"
  caveat because consecutive 24h windows share bars. The run's span is cut with
  the research package's own 60/20/20 split; holdout rows are neither scored
  nor read as later marks unless `--holdout` is passed, and the summary then
  says `HOLDOUT READ`. `--out DIR` writes one CSV row per decision and the
  summary; `--payload-root` (or the daemon's `payloads/<run-id>/` beside the
  store) counts the questions that already carry a `.reports.json`. It is the
  one package under `contrib/` that imports both neighbours — the decision
  vocabulary, the store and the paper config from `hyperliquid_perp`, the
  split, the cost model and the research store from `autoresearch` — through a
  single `upstream.py` whose borrow list the tests pin, and
  `tests/test_upstream.py` reads both neighbours' sources to hold the edge
  one-way. The paired comparison (`score.paired_hits`, McNemar's exact
  form) ships here; `--replay-db`, which uses it, arrives with the past
  papers' store (the entry above). Offline only: nothing deploys, no run
  segment moves. The CI job that runs the research radar's suite now runs this
  package's beside it, and mypy checks the package.

- **Each decision cycle now keeps the agents' reports beside the input
  payload** (`contrib/hyperliquid_perp/integration/decision_reports.py`,
  called from `cli/_provider.py::request_decision`). The engine's
  `final_state` was read for one key, `final_trade_decision`, and the rest —
  the market, sentiment, news and fundamentals reports, the researcher debate
  and its verdict, the trader's plan, the risk debate — was dropped, so a
  past decision could not be replayed: the input payload holds the perp
  snapshot and the format text, not what the analysts saw that cycle. The
  provider now writes `<payload>.reports.json` (`schema`, `selected_analysts`,
  then nine fixed keys, `null` for one the state lacks) next to the payload
  and its `.usage.json` sidecar, before the parse, so a fail-closed cycle
  keeps the reports that led there. It is written only for a cycle that got
  a `final_state` back: the two `api_failed` exits of `request_decision`
  leave a `.usage.json` (written in the `finally`) with no `.reports.json`
  beside it, and that pairing means "engine failed", not "write lost" —
  unless the cycle's log carries the `decision reports sidecar could not be
  written` ERROR, the other way to it short of a kill landing between the
  two writes. Same rules as the usage sidecar:
  no row points at it, it is outside the `input_payload_hash` contract,
  `validate`/`export`/the fingerprint backfill never read it, a write
  failure is logged and the decision is unaffected. The model is shown no
  different text, so `PROMPT_VERSION` and the prompt regime's three keys are
  unchanged and a deploy carrying this alone is not a segment point.

  The record also carries `selected_analysts` — which analysts the engine was
  configured with that cycle — because under the default `[market, social,
  news]` the fundamentals report is `null` on every cycle and nothing in the
  store says so per cycle; without it a reader cannot tell "not selected"
  from "selected and empty". The nine key names mirror upstream `AgentState`
  and `tests/test_upstream_names.py` pins them to it, so an upstream rename
  fails CI instead of recording `null` quietly from then on; the same file
  pins the parse seam's key (now the one constant
  `target_decision.FINAL_TRADE_DECISION_KEY`, used by `main.py`,
  `cli/_provider.py` and the sidecar), the `DEFAULT_CONFIG` keys
  `engine_bridge` writes onto its copy (a write on a renamed key would leave
  the engine on its own default, `structured_output` back on), and the
  `asset_type == "crypto"` comparison the upstream crypto branches make — the
  three other places where an upstream rename would fail silently rather
  than loudly.

  The second sidecar is where the shared writer appeared: those rules now
  live once, in `common/sidecar.py` (`sidecar_path`, `write_sidecar`), and
  both sidecars go through it. Every sidecar record is stamped
  `"schema": 1` (`SIDECAR_SCHEMA`) so a later reader tells the format from a
  successor's instead of guessing from which keys are present. `write_sidecar`
  takes the record as a builder callable and calls it inside its own
  never-raise, so a builder tripping over its input is a logged failure, not
  a lost decision. Two consequences for the existing `.usage.json`: it is now
  written atomically (`common/atomic_io.py` gained `atomic_write_bytes`; a
  restart mid-write can no longer leave a truncated file at the final path),
  and its write-failure log line reads `completion usage sidecar could not
  be written; the decision is unaffected` (was `… could not be reported …`;
  the wrapper's own line keeps that wording for a failure in the truncation
  scan or the logging itself, and a test now pins that line; the sidecar
  write sits in that wrapper's `finally`, so a logging failure cannot cost
  the measurement). `digest.json_bytes` gained a pass-through `default=`,
  digest-neutral since it is never consulted for input that already
  serialises; `write_sidecar` uses it to store a value JSON cannot carry as
  its `str` at that leaf and logs one WARNING per type per write naming it,
  so the degradation is not silent. A builder that returns its own `schema`
  key is refused (logged, nothing written): the stamp is the contract's, not
  the writer's. A `.usage.json` with no `schema` key is one written before
  the stamp shipped (every paper-BTC run up to and including 6, the run live
  when this landed), same shape minus the stamp.

- **CFTC Commitments of Traders positioning as a crypto news-analyst tool, off
  by default** (`tradingagents/dataflows/cftc_cot.py`, routed tool
  `get_futures_positioning`, optional category `futures_positioning`, vendor
  `cftc`, BTC only). The Traders in Financial Futures report for the CME
  Bitcoin future from the CFTC's public Socrata API: open interest and each
  trader category's long, short, spreading and net positions with the net's
  share of open interest and its change against the previous published report
  and the one four reports back — each column labelled with the date of the
  report it compares against, because "1-week" over a gap in the series would
  be a lie the label told on its own (the CFTC has not skipped a week in 441
  rows, only moved the report day to Monday around a holiday, which is not a
  gap and gets no note; a row this module could not read would leave one, and
  the report then names it). A row in the news analyst's `OPTIONAL_NEWS_TOOLS`
  table, so the ToolNode registers it from the same row; nothing under
  `contrib/` is touched.

  **The publication date is the as-of.** A report is as of Tuesday's close
  and published on Friday; the one served is the newest whose derived
  publication date — the first Saturday after its report date — is on or
  before `curr_date`. A mid-week date therefore sees the previous week's
  report, as a reader on that day did; filtering on the report date would
  leak the future into every Wednesday-to-Friday backtest. Saturday, not
  Friday, because the release is Friday evening in UTC and `curr_date` has no
  hour: Friday's cycles are withheld the report rather than five of six being
  served it early. Anchored to the weekday rather than to "report date + 4":
  in a holiday week the report is as of Monday, and +4 from a Monday is the
  Friday the fourth day exists to avoid. A release delayed past Saturday (a
  holiday Friday; the weeks-late batch releases after the late-2025 US
  shutdown) is still served early in a backtest of that window — the dataset
  carries no release-date column to do better with — and the report's
  "derived" label is the disclosure. The report prints both dates and the
  report date's actual weekday.

  **A scale, from the series it holds.** Over the 52 changes between the 53
  reports before the one served (its own change is the thing being judged),
  the median and
  upper-quartile absolute weekly
  change in each headline category's net, and the range of its net as a share
  of open interest — measured on 2026-09-21, the leveraged-fund median was
  about 660 contracts, so the fixture's "+1,538" is large, and its −30.6% of
  OI was the least short of the year, which a model reading the raw figure
  could not know. Withheld with fewer than 14 reports before the one served.

  One contract (the 5-BTC standard, code 133741; the Micro is a separate
  series), five categories, and one interpretive sentence, `CARRY_NOTE`, read
  by the Method line and the news analyst's hint alike: a large leveraged-fund
  short is usually the futures leg of a cash-and-carry trade — the carry the
  futures basis pays — not a view. Supported by the series (net short in 52 of
  the last 52 reports). The first draft also called dealers "usually the sell
  side"; they were net LONG in all 52, so that sentence is gone. Both
  analysts' instructions cross-reference the other's report as the other side
  of this one market. Cached through the family's rolling snapshot
  (`sosovalue_common.load_rolling_snapshot`) on the family's clock — the
  module's own `_utc_now` delegates to it, so the cache's age and the decision
  to serve it are one clock (#279's farside split, avoided). A fetch that
  fails serves the cache for up to 21 days with the STALE caveat and never
  writes; no report published by `curr_date`, or a newest one more than 21
  days old, is withheld with no figures. A row missing any position column,
  spreading included, is dropped — never zeroed — and its report date is
  logged; when a dropped row is newer than the report served, the report says
  a newer report exists that could not be read, since nothing else would (the
  lag line needs two missed weeks). A 404 on the dataset says the
  Socrata id has probably moved; a 429 is the rate-limit type; a 5xx, an
  unreachable host and a non-JSON body are the outage type; everything else
  the vendor answers is the module type.

  **Ships disabled** (`data_vendors["futures_positioning"] = "none"`), as
  `futures_basis` and `whale_positioning` did.

- **CME Bitcoin futures basis as a crypto market-analyst tool, off by default**
  (`tradingagents/dataflows/cme_basis.py`, routed tool `get_futures_basis`,
  optional category `futures_basis`, vendor `yfinance`, BTC only). What the
  regulated front-month future (Yahoo `BTC=F`) trades at over spot
  (`BTC-USD`): a nominal percentage, the same annualized by the contract's days
  to expiry, a 7-day annualized median, and the change against the reading 7
  days earlier. Bound crypto-only beside `get_options_market`, each gated on
  its own category; the stock path's tools and prompt are unchanged, and
  nothing under `contrib/` is touched.

  **Hourly bars matched on their stamp, not the two daily closes.** The plan
  was to subtract the daily closes the OHLCV cache already holds. Measured
  first (2026-09-21, one year): that same-date difference averaged +0.22% with
  a standard deviation of 0.78%, was negative on 37.5% of days and ranged from
  −3.9% to +3.3% — `BTC-USD` closes its day at 00:00 UTC and `BTC=F` at the end
  of the CME session, so the figure is clock mismatch several times the size of
  the carry it was meant to show. Hourly closes matched on the same UTC hour
  were negative on 2.4% of days over 730 days, moved 0.07% within a typical
  day, and traced the sawtooth a front-month basis must. A regression of that
  series on days to expiry gives a carry of about 5.9% a year.

  **Session hours that traded, and a median.** While CME is closed Yahoo still
  emits hourly `BTC=F` bars whose close is pinned to the previous settlement;
  against a spot price that kept moving they read as a basis of −1% to −2%.
  Only hours inside the CME week are used — closed from Friday 21:00 to Sunday
  23:00 UTC, the intersection of the daylight- and standard-time sessions, so
  the rule needs no timezone database — and only bars with volume. A few pinned
  closes survive into the hours after a reopen (0.4% of what the filters keep),
  so a reading is the median of its 24 hours, never a mean or a single print.

  **Annualized by real days to expiry, withheld near it.** The nominal level
  is set mostly by how far away expiry is, so a fixed multiple would leave
  every month-end convergence looking like weakening demand. The expiry is the
  last Friday of the month (it can be a day late around an exchange holiday;
  the report calls the figure approximate). The annualized figure is withheld
  within 5 days of expiry — the quotient blows up, Yahoo rolls the continuous
  symbol on an unannounced day of that week, and the small level offset
  between Yahoo's aggregate spot and the contract's reference rate is
  magnified there (measured by bucket, the annualized median is flat from 8 to
  28 days out, about a point high at 5 to 7 days and three points high at 3
  to 4) — and for the first hours after a roll,
  while the window still holds the old contract's hours. The withholding is
  said in the figure's own line, in the change line, and in the closing
  `_Reading:_` sentence a downstream summary keeps.

  **All or nothing.** The vendors that fetch two halves independently each
  have a figure that needs only one; this tool has none, and a lone futures
  price would invite exactly the asynchronous subtraction it exists to
  replace. The first failure leaves with its own type, so a throttle stays in
  the rate-limit lane and the client-wide latch spares the second request.

  Hours after `curr_date` are never read (the bound is the midnight ending it,
  or the clock); the whole report is withheld with no figures for a date more
  than a day ahead of the UTC clock or more than 709 days behind it — a
  reading asks for 21 days of the 729 days of hourly history Yahoo serves: the
  7-day lookback, the 5 days a window may span and the 7 days the newest hour
  may itself trail by make 19, and two more cover the closed days a holiday
  weekend puts between the earlier anchor and its newest traded hour.

  **Too little data is a notice, not the no-data sentinel.** Fewer than 12
  synchronous hours, or a newest one more than 7 days old, returns the same
  withheld notice, saying how many usable hours each series had and its
  newest, and logs a WARNING with the same. The router's no-data sentence
  names one symbol and says it "may be invalid, delisted": it could only ever
  blame one of the two series, and it would say that about BTC to the analyst
  that also reads BTC's prices.

  **Not a live reading, and how big is big.** CME closes for the weekend and a
  paper loop does not, so a reading whose newest hour ended more than 3 hours
  before the instant it is read at says so, in its own line and in the closing
  sentence. The Method line carries a scale, measured over 492 days: on three
  days in four the 7-day change was under about 3 annualized points and a
  reading sat within about 1.5 points of its own 7-day median — adjacent
  4-hour cycles share 20 of a window's 24 hours, and without a scale a model
  narrates the same point of noise six times a day — and says that the figure
  runs about a point high in the last days before it is withheld.

  The cost of the hourly method is that it cannot use
  `load_ohlcv`'s disk cache: two Yahoo requests per call, through
  `yf_fetch_unhidden` like every other yfinance leaf.

  **Ships disabled** (`data_vendors["futures_basis"] = "none"`), as
  `whale_positioning` did: keyless, so merging it on would change a running
  deployment's analyst input surface with no server-side action to date the
  change from. The flip to `"yfinance"` is a separate, dated commit.

  It is the first yfinance leaf in an OPTIONAL category, so the leaf table in
  `tests/test_yfinance_rate_limit.py` is now partitioned three ways — loud,
  report-line, and optional-sentinel — each set read off the router's own
  declarations.

- **A daily macro-trend backdrop for the perp prompt, off by default**
  (`contrib/hyperliquid_perp/domains/perp/macro_trend.py`). The context's only
  trend reading was `classify_regime`, built from EMA(20)/EMA(50) over the
  `4h` series — the slower of those two averages spans about eight days, so
  the widest thing it could see was a swing. The new section reports the daily SMA(50)/SMA(200)
  pair: which way round they sit, how far apart as a percentage of the slow
  one, how many daily bars have carried that alignment (with the date that run
  began, when the window reaches back far enough to see it), and where the latest daily close sits
  against SMA(200).

  **A state, never an event.** No "a crossing happened" flag and none of the
  vocabulary that usually travels with one — the enum's two values are
  `fast_above_slow` / `fast_below_slow`, and a test renders the block and
  fails on `golden`, `death`, `bull`, `bear` or `cross`. The dated line says
  the run "began" on a bar rather than that the alignment "changed" there:
  the bar before a run carries the opposite alignment or, rarely, an exact
  tie, and only the first of those is a turn. A crossing is one
  bar's worth of change and happens once or twice a year on BTC, so a `4h`
  cycle asking about it would read false essentially forever; a run length of
  one says the same thing and says it every cycle.

  **Its own daily candle series**, fetched as a sixth market read (last in the
  chain, with a kill-switch refresh either side, so the longest UNREFRESHED
  run is unchanged) and only while the switch is on. Widening the existing
  `4h` window to reach 200 days instead would have moved RSI, both EMAs and
  the regime label — turning the feature on would then have silently changed
  every other line of the prompt.

  Switched on with `market_data.macro_trend_daily_lookback` (`0` = off, else
  `200`–`2000`; 400 suggested — below that the block usually cannot date when
  the current alignment began, because BTC's daily 50/200 alignment typically
  holds for months). Both ends are refused at config load, since both failure
  modes past them are silent. With it off, not one byte of an existing prompt
  moves and `context_shape` is unchanged; turning it on adds a `macro_trend`
  token after `indicators(...)`, which is what segments a paper run at the
  flip. Analyst input only — it feeds no gate and no sizing, and its value to
  decision quality is unverified and meant to be measured.

  Fail-closed as a whole, like the volume profile: fewer than 200 daily bars
  (every cycle, for a coin younger than that), a daily feed more than a day
  behind the context's as-of or ahead of it, or two exactly equal averages
  each drop the WHOLE section with a named WARNING rather than render a
  half-filled one. What is deliberately NOT checked is bar continuity — a
  daily series with a hole still averages the 200 most recent bars it has and
  still calls that SMA(200) — and the prompt's own Basis line says so rather
  than leaving it to be discovered.

  The fail-closed contract covers the TRANSPORT too, which is the part that is
  easy to miss: a 429 or a malformed `1d` response drops the section for that
  cycle with a WARNING naming the read, rather than propagating out and ending
  a 4h decision cycle as `api_failed` — an analyst input must not be able to
  stop the account from reassessing an open position. And the section is not
  computed at all on a cycle with no `4h` candles, where the context's as-of
  falls back to the wall clock and a stale daily series would measure as
  current.

### Changed

- **The rolling-snapshot cache skeleton is the family's, not SoSoValue's**
  (issue #279, last item). `load_rolling_snapshot` was unusable by any vendor
  whose honest staleness cap is SHORTER than a day, by units alone: its bound
  was `max_stale_days: int`. It also called `get_api_key` directly and spelled
  "SoSoValue" into every message, so a keyless vendor could not borrow it
  without being told it needed an API key. Now `max_stale_hours`, plus a
  `precheck` hook and a `vendor` name; the three SoSoValue feeds pass
  `MAX_STALE_DAYS * 24` and keep identical behaviour.

  One more thing was SoSoValue-specific and is now not: the skeleton decided a
  failure was "structural" (ERROR with a traceback) by `isinstance(e,
  SoSoValueError)`. That is exactly right for that family - its outage and
  rate-limit types deliberately sit outside that base - but it reads as a rule
  about one vendor, and a second vendor adopting the skeleton would have gone
  silently down the warning lane with a broken parser. It is now judged by
  exclusion: neither the vendor being down nor the vendor throttling us.

  **Neither hand-rolled copy adopts it, and the reasons are recorded in the
  docstring rather than left to be rediscovered.** Farside was attempted and
  reverted: the skeleton's freshness decisions would read THIS module's clock
  while Farside's rendered age keeps reading its own `_utc_now` - identical in
  production, but two seams where the vendor had one, which is the split its
  own STALE caveat takes a `humanize` hook to avoid. Closing it means
  threading a clock hook through three shared time helpers, and so through the
  three feeds already using them. The whale vendor keeps `fetched_at` inside
  its `current` block while the skeleton stamps and reads it at the top level,
  so adopting means either a cache-schema change for a vendor that ships
  disabled, or a second pair of hooks on a function that already takes eight
  arguments. The generalisation stands on its own: it is what a future vendor
  with a sub-day cap needs, and it removed a rule that only looked general.

- **`raise_for_http_status` now owns the ORDER of the 429 check, and declining
  to give it one is declared rather than implicit** (issue #279). The helper
  types only a 5xx and `is_unreached` excludes `requests.HTTPError`, so a 429
  left to the library raise reaches a boundary's generic lane and is filed as
  that module's own breakage - an ERROR with a traceback blaming the parser,
  and a router verdict of "the client needs a fix" for a routine throttle no
  code change heals. PR #278 shipped exactly that bug, and the helper's
  docstring already claimed its value was that "a boundary has nothing of its
  own to sequence" - a promise only half kept, since any boundary that cared
  about 429 still had to sequence a check above the call.

  It now takes `rate_limit=`, the boundary's own policy, consulted first. Alpha
  Vantage and the two Hyperliquid boundaries hand theirs over; a policy that
  RETURNS instead of raising is a `WiringGapError` rather than a silent
  fall-through to the misclassification the parameter exists to prevent.

  A boundary passing nothing keeps today's behaviour exactly, and that is the
  correction to the issue's own premise. The issue said five boundaries
  re-derive one rule; measured, only three do. SoSoValue reads the whole 4xx
  range before the helper is reached (there, a 4xx is the vendor answering
  whatever the body carries) and Deribit orders its 429 ahead of its body read
  (a throttle's body is not JSON, so the body read would return an outage
  verdict). More importantly, typing 429 by DEFAULT would have been a new bug
  of the same shape in the other direction: farside absorbs a throttle in its
  stale-cache lane and fear_greed in its retry lane, and a typed raise from the
  helper would walk straight past both. Which boundaries decline, and why, is
  now a declared table with a lock - "whatever does not pass one is exempt"
  would be vacuous for the next boundary that simply forgot.

- **One bool-rejecting numeric rule (`utils.finite_float`) for the four vendor
  modules that each kept a copy** (issue #279). Not the same question as
  `is_finite_number`, which asks whether a raw report CELL is a number before
  it is rendered and lets `True` through as 1.0; these values are about to be
  summed, compared or weighted, so a JSON `true` passing as 1 would be a figure
  nobody sent. It returns the value rather than a verdict because half the
  callers need it, and a second conversion is a second place for the rule to
  differ.

  Sharing closed a divergence that was already there: deribit and
  sosovalue_common both guard the `OverflowError` `math.isfinite` raises on an
  int too large to convert to a float (a JSON integer literal has no bound),
  and TWO copies did not - farside's, and the whale vendor's, where the
  exception would have escaped a per-address loop that is supposed to cost one
  account at most. Both now answer None and skip the value. Neither was
  reachable in practice, which is why neither was noticed. `allow_str` stays opt-in because it is a property
  of the vendor, not the question - Hyperliquid sends every number as a string,
  while a string reaching the others means the payload is not the shape they
  parsed.

- **Live-only data is WITHHELD on a past analysis date, by one shared rule
  (`date_window.is_past_analysis_date`)** - previously the codebase gave two
  answers to one question. The Deribit chain withheld its figures for any
  `curr_date` before today, arguing in its docstring that "a prose warning is
  not an auditable guard"; the whale-positioning vendor rendered its figures
  with a warning beside them. Both serve pure present state (an options chain,
  open positions), so there was no principled difference - only two authors.

  The withholding rule now has one home, which also documents WHY the test is
  "earlier than the clock" rather than "different from it" (callers deriving
  `curr_date` from a local clock sit a few hours ahead of UTC east of Greenwich;
  a live figure is then no later than the analysis date, which is not lookahead,
  and refusing it would withhold these vendors' main signal for the first hours
  of every local day). The clock stays the CALLER's - passed in rather than read
  inside - so a vendor that took `now` once for its own windowing cannot
  straddle midnight and disagree with itself. `withhold_live_profile` (the
  fundamentals lane) and Deribit both now read the shared rule; each keeps its
  own notice, since what is missing and what the reader can do about it differ.

  Behaviour change: `get_whale_positions` for a date before today returns a
  withheld notice with no figures, where it previously returned the full report
  plus a disclosure line. The paper deployment always runs with today's date, so
  this changes nothing there; it bites backtests, which is the point. The sweep
  is skipped entirely on that path rather than spent to produce a notice.

- **The shipped-off declaration moved to the suite that owns shipped defaults**
  and now sweeps EVERY registered category rather than only the ones taking a
  date, and reads the config through `is_category_disabled` so a tool-level
  `tool_vendors` entry of "none" is visible too (the previous reading saw only
  the category level; `tool_vendors` ships empty, which is exactly when a
  narrower reading goes unnoticed). Measured, both sweeps cover the same twelve
  categories today, so this is future-proofing plus the tool-level axis rather
  than a gap being closed.

  It keeps its two-way self-expiry (an undeclared category switched off fails;
  a declared one whose cutover flipped it on fails until the name is removed)
  and gains two locks: no category may ship half-disabled, and every declared
  category must never reach its vendor. That last one had to be written twice:
  the first version asserted only that the router answered `DATA_UNAVAILABLE`,
  which these categories being OPTIONAL means is also what a vendor that ran
  and raised produces - it passed with the vendor flipped on and the raiser
  demonstrably running. Asserting the impl was never called is what
  discriminates.

- **Synced upstream TauricResearch/TradingAgents v0.3.0 -> v0.4.2** (47 commits,
  `85946c2`..`be952b8`; the first sync since the fork). `main` was
  fast-forwarded to upstream; this merge carries upstream's `tradingagents/`
  and `tests/` changes into the adapter branch. `contrib/` is untouched.

  TAKEN AS UPSTREAM SHIPPED IT (auto-merged, no fork counterpart): the Trader,
  Research Manager, Portfolio Manager and debate-opener prompt changes
  (absolute price levels, no forced direction under ambiguity, no rebuttal of
  an argument nobody made, the Trader grounded in the technical report) - a
  prompt-fingerprint change for the paper run, so deploying this is a segment
  point; memory gated to point-in-time, and no settlement before the holding
  window trades; `REVIEW` for an unparseable rating (no effect here: contrib
  never reads a rating); checkpoints keyed on graph shape and `--checkpoint`
  resuming on the CLI; `llm_max_retries` (`TRADINGAGENTS_LLM_MAX_RETRIES`);
  Bedrock bearer-token auth; the Kimi, GPT-5.6, GLM-5.3 and Claude 5 catalog
  entries, with effort support reaching single-number Claude versions; the FRED
  vintage pinned to the as-of date (ALFRED); Reddit honouring `Retry-After: 0`,
  a 60s jittered fallback, a 5 MB feed cap, and a failed fetch reported as
  unavailable instead of as silence; StockTwits and Reddit trimmed to the
  analysis window, with crypto pairs mapped to StockTwits' `BTC.X`; version
  0.4.0.

  PORTED BY HAND onto the fork's shape: the same-day OHLCV cache TTL
  (`OHLCV_CACHE_TTL_SECONDS`, upstream #1150) and per-bar tz-safe date
  normalization (#1201) into `yfinance_common` - upstream still edits
  `stockstats_utils`, renamed here in #227, and its two new test files are
  ported with it; the output-token cap now forwards as `max_output_tokens` for
  Google and validates in `_coerce_max_tokens` (the fork's bool, Decimal and
  range guards kept, upstream's wording honoured); the shared risk-router path
  map (#1088) naming the node by `PORTFOLIO_MANAGER_NODE`; the news prompt's
  `get_news(ticker, ...)` hint (#1116 - the fork advertised `query` too);
  `date_window.in_window` in place of the fork's `_in_news_window`, which was
  end-INCLUSIVE and host-local where the shared one is UTC and end-exclusive.

  BEHAVIOUR CHANGE ADOPTED: a live-only company profile (yfinance `info`,
  Alpha Vantage OVERVIEW) is WITHHELD on a past `curr_date` (#1300), before
  the request is made, superseding the fork's live-snapshot disclosure on
  those two getters. A live run is unchanged; the tests that exercised the
  disclosure now ask for today or assert the withhold. The StockTwits getter
  keeps its `curr_date` freshness disclosure beside the new window.

  NOT TAKEN: upstream's forward/back-fill of price gaps (`_fill_price_gaps` -
  the fork drops an incomplete bar and never fabricates one, #38); the raw
  `ValueError` on an unparseable Alpha Vantage date trim (the fork already
  refuses with `NoMarketDataError`); the old `cli/main.py` risk-status block
  (upstream re-indented it into a try/finally; the fork's node constant is
  restored inside it); upstream's module-level `_PASSTHROUGH_KWARGS` copies
  (the fork's per-client allowlists stay, and upstream's test reads them);
  `test_temperature_config.py`, deleted here in #211.

  FOUND BY THE MERGE REVIEW AND FIXED HERE. Three of upstream's new point-in-time
  guards compared dates as STRINGS, and the pipeline accepts a non-zero-padded
  "2026-6-5" as a usable date: it sorts after "2026-09-15", so
  `withhold_live_profile` served a June backtest today's profile, FRED's
  `min(curr_date, today)` pinned the vintage to today, and `_memory_as_of`
  switched the #1251 lesson filter off. All three now judge the normalized
  date (`normalize_iso_date`), and the withheld heading takes `echo_argument`
  like every other rendered argument. Two interactions the merge itself
  created: the StockTwits identity echo compared the caller's `BTC-USD` with
  the venue's `BTC.X` echo and discarded every successful crypto answer as a
  mismatch (judged against the requested symbol now), and the Alpha Vantage
  live-snapshot note became unreachable behind the withhold (removed, with its
  docstring promise). Also: a negative `Retry-After` no longer reaches
  `time.sleep` (which raises), a Reddit search that finds nothing inside an
  analysis window names the window instead of claiming "no posts in the past 7
  days", and the CLI's `begin_checkpoint` moved inside the try/finally that
  closes the store it opens. The tests that assume a served profile freeze the
  withhold clock instead of reading it at import.

  Upstream's own release notes since the fork base are appended verbatim at
  the bottom of this file under "Upstream releases".

### Added

- **Hyperliquid whale positioning as a crypto-only news-analyst tool
  (`whale_positioning`, vendor `hyperliquid_stats`, keyless)** - the third and
  last of the new data-source PRs. It reads the venue's public stats
  leaderboard for the largest accounts by that leaderboard's own account
  value, then `clearinghouseState` once per sampled address, and reports one
  coin's long/short split by account count and by notional, the long/short
  ratio, the notional-weighted leverage, the three largest positions, and the
  24-hour change. Analyst-side only: nothing enters `PerpMarketContext` and no
  file under `contrib/hyperliquid_perp/` is touched.

  **Ships disabled**, like `options_data` (cut over 2026-08-12) and the
  SoSoValue pair (2026-09-02). A keyless vendor merged ON changes a running
  deployment's analyst input surface - a new tool, a new prompt clause, a new
  report section - the moment the code lands, with no server-side action to
  attribute a behaviour change to. The dated flip to `"hyperliquid_stats"` is
  that action, and the date-refusal coverage lock now names the shipped-off
  categories so the exemption is auditable and expires with the cutover.

  What the report refuses to imply is most of the work. The leaderboard's
  account value is not perp equity: of the top 20 addresses measured on
  2026-09-21, ELEVEN held no perp position at all, and the holders were
  dominated by large systematically short books - market makers and vaults
  hedging exposure held elsewhere. So the report frames the split as
  venue-level positioning of large accounts rather than crowd sentiment or a
  directional signal, prints how many sampled accounts actually held the coin,
  and answers a coin none of them hold with an explicit "no position in this
  sample" statement instead of figures - absence in a sample is not absence of
  open interest. Both endpoints are live-only, so the report is labelled with
  the UTC instant it was fetched and a past `curr_date` carries the shared
  live-snapshot disclosure (decision 6 of the data-source plan: label
  live-only data, never dress it as history).

  The 24-hour change needs MORE than the two snapshots the plan sketched, and
  that is arithmetic rather than preference: with a one-hour snapshot TTL the
  second-newest snapshot is an hour old, never a day, so a two-slot cache can
  never hold a comparison point in the 20-30 hour band the change is measured
  over. One rolling file therefore holds the newest snapshot, the trimmed
  cohort (its own 12-hour TTL - the undocumented leaderboard body measured
  38 MB, so re-downloading it hourly buys nothing) and a bounded history of
  per-coin aggregates, pruned to 32 hours. The comparison is measured BETWEEN
  the two snapshots rather than against the wall clock, so it does not drift
  while the cache sits, and a cohort change between them is disclosed - a
  turnover at the leaderboard TTL must not read as a position change nobody
  made.

  Failure behaviour follows the family. The undocumented leaderboard is read
  in chunks under a hard byte cap, because an endpoint whose size is not a
  contract must degrade rather than OOM; an unreachable host, a 5xx and an
  undecodable body are the outage type, a decoded body of the wrong shape
  stays structural, and an HTTP 429 is a rate limit - a type of its own,
  because the shared status helper types only a 5xx and `is_unreached`
  excludes `requests.HTTPError`, so without it a routine throttle was filed as
  this module's STRUCTURAL error and got the ending meant for a broken parser
  (an ERROR with a traceback saying the endpoint likely changed, and a router
  verdict of "the client needs a fix"). It now drains the sweep instead - the
  info endpoint's budget is per-IP, so one refusal answers for every remaining
  address - and arms the router's per-vendor throttle latch. A sweep of the
  whole package's vendor boundaries for the same mis-filing found no other
  instance: Farside's and Fear & Greed's 4xx handling is a documented decision
  (#170) and every other boundary types its 429 explicitly.

  The per-address sweep is throttled to 5 req/s and bounded by a 30s
  wall-clock budget: one account that cannot be read costs that account, and
  what stopped the sweep early is RECORDED rather than assumed, because a
  spent budget and a throttle leave an identical count of unvisited accounts
  behind while the coverage sentence names a cause. A refresh failure serves
  the newest snapshot for at most 6 hours marked STALE - far shorter than the
  ETF vendors' day-scale caps, since positioning presented as live must not be
  half a day old - and degrades to the router sentinel beyond that. A failed
  fetch is never written to cache.

  Four things the report refuses to leave implied, all found in review. A
  position held a day ago and gone now reads as an exit ("the sampled accounts
  now hold no BTC position at all, down from US$40.0m") rather than borrowing
  the ratio's "n/a (no short notional)", which describes an all-long book - the
  opposite of what happened - beside two figures that are the old position with
  a minus sign. The newly-opened sentence ends "opened since THEN": its trailing
  caveat is empty in the ordinary case, so a sentence ending on the
  interpolation dangled. The
  24-hour change discloses when the BASELINE's own sweep was short of its
  cohort: the current snapshot's coverage is always printed, so dropping the
  older one's would make the subtraction look better-founded than it is, and
  coverage missing a day ago would read as a position change today. And a coin
  absent from BOTH snapshots answers "no change to report" rather than the
  "the whole of the current $0.0m long / $0.0m short was opened since"
  sentence, which asserted an event over two zeroes directly under the
  report's own "No position" line.

  On the test side, the same review found a caveat with no negative pin: a
  mutation that appended the cohort-changed warning UNCONDITIONALLY passed all
  146 tests, so every report would have carried a sample-changed warning that
  was not true. Its sibling caveat had that pin; this one did not. Added, along
  with coverage for the unparsed-entry disclosure (dark at every layer), the
  case-insensitive coin match, and a cohort shorter than `TOP_N`.

  The live-snapshot disclosure is passed `max_behind_days=0` rather than the
  shared default of 2. This vendor serves present state, so a report for any
  past date shows something that date could not have seen; at the default, a
  `curr_date` one or two days back carried the fetch-instant header and no
  sentence at all, which is the band a backtest most often sits in. (The
  sibling `deribit` vendor withholds its live chain entirely for a past date -
  a stricter answer to the same question, left as it is here per decision 6 of
  the data-source plan, and worth reconciling across both vendors one day.)

  Also: `utils.json_bytes_or_outage`, the streamed twin of
  `json_body_or_outage`, so the "answered HTTP N with a body that is not JSON"
  sentence stays authored in `utils` alone (#217-4) now that a boundary
  decodes a body it read by hand. Writing that boundary first revealed that
  the shared `raise_for_http_status` raises the BARE `VendorUnavailableError`:
  a vendor module that catches only `requests.RequestException` lets a 5xx walk
  past its own cache lane's `except <Module>Error` and reach the router with
  the stale-snapshot fallback never tried. Caught here before it shipped; the
  sibling boundaries already catch both.

- **Which rule and which side the research block carried, as two queryable
  columns (schema v13, #276)** - the follow-up PR #275 left for the run-6
  segment decision. Before this the store remembered only THAT the section was
  in a cycle's prompt: the `autoresearch` token in `ai_inputs.context_shape`.
  The question run 6 exists to answer is the other one - given the cycles whose
  section said `long`, did the decisions lean long - and answering it meant
  opening one payload JSON per cycle, which is not a measurement anyone runs.

  `ai_inputs.autoresearch_bias` is the side the rule held (`long` / `short` /
  `flat`), the same word the prompt's own line printed.
  `ai_inputs.autoresearch_strategy_id` is which rule that was
  (`<experiment_id>#<trial_id>`): not redundant with the bias, because the
  radar can promote a new rule mid-run and without it two rules' cycles add up
  into one indistinguishable number. Both are exported, after the documented
  `ai_inputs.csv` prefix. RUNBOOK §4 carries the query they exist for.

  Both are read off the SAME `PerpMarketContext` the prompt was rendered from,
  never a second read of the handoff document - by the time the row is written
  the radar may have rewritten it, and a column that disagrees with the words
  the model saw is worse than no column.

  NULLABLE, and the NULL is genuinely two-valued: "this cycle's prompt had no
  such section" (the common case - the switch is off by default) and "written
  before v13" read the same in the cell. `context_shape` is what tells them
  apart, and every row this build writes carries both halves. That rule has an
  ordering precondition, now written into RUNBOOK §4: v13 must be deployed
  BEFORE the switch is ever turned on, or the rows in between carry an
  `autoresearch` shape with empty columns and are permanently
  indistinguishable from pre-v13 history.

  Deploying this runs a migration, so back the DB up first - and do it AT the
  run-5-to-run-6 segment boundary (stop, back up, deploy, open), not during
  run 5. Once a store has been upgraded, a v12 build refuses it outright,
  read-only commands included, so an early deploy spends the running
  segment's roll-back option on a column only the next one needs. Note that
  `safe-mode --status` opens with `migrate=True` by deliberate exception, so
  pointing a v13 checkout at the store upgrades it before the command even
  decides whether it can answer - against a paper run it migrates, then
  refuses with "is a paper run" and exit 1.

- **`--context-only` says which research bucket THIS host landed in (#276)** -
  that command exists to show which segmentation bucket a YAML edit lands in
  BEFORE deploying it, and on one key it could answer differently from the
  daemon without saying so: the `autoresearch` token appears only if the
  handoff document is present and fresh on the host running the command. An
  operator knows to add `|position` back; there was nothing telling them about
  this one.

  Whenever the switch names a document, a `warning:` line on stderr now names
  which way this host answered. BOTH directions, because the divergence runs
  both ways: a laptop that ran the radar by hand prints the `autoresearch`
  bucket while a server whose producer cron is broken writes the other one, so
  the token's presence is exactly as host-local as its absence. Speaking up
  only when the section was missing would leave a preview trusted precisely
  when it is wrong.

  On stderr, not stdout, and with the prefix this lane already uses: the
  command's answer goes to stdout and that line exists to be grepped, so a
  caveat on stdout is what a `| grep prompt_regime` silently filters away -
  the failure it exists to prevent. Its own line, never
  spliced into `prompt_regime:` - the daemon log, `validate` and this command
  share one renderer precisely so the same string greps across all three
  (RUNBOOK §4). It does not promise a companion `research signal ...` warning:
  the bridge skips the document read entirely when the candle window is empty,
  so that same "no section" arrives with nothing logged, and the sentence is a
  conditional naming that case rather than a promise.

- **autoresearch -> perp: one qualitative research block in the prompt, off by
  default (plan C1)** - the research radar's only output into the live path.
  `python -m contrib.autoresearch signal --coin BTC --out <path>` takes the
  coin's most recently promoted rule, replays its DECISIONS to the newest bar
  the research store holds, cuts its selection-window figures into ordinal
  bands, and writes one small JSON document; the trading daemon reads that
  document with the standard library alone behind
  `market_data.autoresearch_signal` (`""` = off, the default) and renders it as
  a `Research signal (...)` section between the volume profile and the position.
  The two packages do not import each other and the daemon knows nothing of the
  research SQLite schema: the contract is `domains/perp/schema.ResearchSignal`,
  which owns the vocabulary AND the encoding, and which `autoresearch/upstream`
  borrows so neither side can pin its own copy and stay green while they drift.

  NOTHING NUMERIC CROSSES. No Sharpe, drawdown, return or equity is in the
  document; the bands are cut at `signal.CONFIDENCE_EDGES` / `DRAWDOWN_EDGES`
  and the figures stay in the ledger. The rendered block states what each rule
  MEASURED and nothing more (the `_REGIME_NOTE` / `_SHAPE_NOTE` / PR #95
  discipline): the side is named as the rule's own state and nothing else - not
  as a fill, because most cycles fill nothing (the rule is continuing a side it
  already held) and a flat rule has nothing to fill at all. The Basis line
  carries what the side line therefore must not assert: that the rule decides
  at a bar's close and is priced as filling at the next open, that it was
  fitted elsewhere, that the bands are ordinal labels, and that the section
  feeds no gate, no sizing and no order.

  FAIL-CLOSED BY SECTION, never by row. A path that cannot be resolved, a
  missing file, an unreadable one, a non-UTF-8 one, JSON that will not decode, a
  version this build does not read, an unknown or missing key, another coin's
  document, a bar older than 2 of the document's own bars, or a bar at or past
  one of THIS run's intervals ahead of its own - each answers `None` with one
  named WARNING and the prompt has no such section, so `context_shape` loses its
  `autoresearch` token and the paper review counts those cycles as their own
  bucket. There is no "n/a" form. Freshness is judged against this cycle's own
  newest candle, not the host clock, so a producer host whose clock drifts
  cannot make a stale document look current; the future bound is THIS run's
  candle interval, because "now" is less than one of those past the newest close.

  The refusal lanes are wider than the obvious ones, because anything that
  escapes this reader fails the CYCLE rather than the section - pre-LLM, every
  cycle, with an open position left to its stops. `json.loads` raises a bare
  `ValueError` for an integer literal past the interpreter's 4300-digit limit
  and `RecursionError` for deep nesting, neither of which is a
  `JSONDecodeError`; `Path.expanduser` raises `RuntimeError` with no home to
  expand against; `read_text` raises `UnicodeDecodeError`, which is not an
  `OSError`; both `Path.resolve` and `open` raise `ValueError` for a path
  holding an embedded NUL, which a double-quoted YAML string can carry; and a
  file far larger than memory raises `MemoryError` from either the read or the
  decode. A document holding the JSON literal `null` gets its own named refusal
  rather than vanishing silently - `None` was both "already warned" and a legal
  decode, and the collision suppressed the message. Paths are resolved before
  they are printed, so a relative path started from two different working
  directories can be seen to be two different files.

  The producer names its own write failure (`--out` under a directory the cron
  user cannot create is its likeliest operator error) rather than putting
  `OSError` in the CLI's refusal family, whose rule is that every member
  already carries a sentence written for an operator: `requests`' exceptions
  are `OSError`s, so admitting the family would print a transport defect under
  `fetch` or `research` as though it were a mistake.

  The producer refuses rather than softening: no promoted rule, a store whose
  bars or daily backdrop have holes, a newest bar that left the rule unasked,
  and - plan §7's standing precondition, now a guard rather than three
  paragraphs of prose - an experiment scored under TAKER fills, which
  `--allow-taker` overrides explicitly. A rule the replay could not ask on
  EARLIER bars is REPORTED, not refused: it freezes on the side it held and can
  neither exit nor reverse, so a long run of missing settlements can publish a
  side it left weeks ago - but `require_clean_history` tolerates funding holes
  by name and the promote gate does not blame a trial for unevaluable bars, so
  refusing on one of them would be stricter than the promotion that produced
  the trial, and would name a remedy (fetch the missing settlement) that cannot
  be performed.

  New pieces: `evaluator.replay_position` (the scored loop flattens at its
  window's last bar and never decides there - a signal wants exactly that
  decision, and it models no equity, so a rule that would have been ruined still
  reports a side, pinned as a test; it refuses a history that does not reach its
  own start, where `bisect_left` would otherwise report a truncated prefix as
  index 0 and begin the replay late); `Ledger.latest_promotion`, whose
  "most recent" rule is stated rather than implied because a coin can carry
  several promotions and no column marks one current; `build_market_context`
  gains a REQUIRED `research_signal` kwarg, for the third time and the same
  reason as `exchange_time` and `position`; `context_as_of` is now one function
  the builder and `_build_context` share, because the freshness check needs the
  very instant the context will be dated to. The YAML switch has its own
  converter: a bare `off` is a YAML 1.1 BOOLEAN, and it is exactly what an
  operator reaches for, so it is refused by name with both legal spellings in
  the sentence. `PerpMarketContext` refuses a signal whose coin is not its own -
  the one relational fact that needs no clock, and the same contradiction
  `day_change_pct` already spends twenty-five lines preventing. The bias
  vocabulary reads `flat`, not "neutral": the section's whole discipline is
  naming what a rule measured, "neutral" names a view of the market, and it is
  not a side, which is what the line calls it. Turning the switch on CHANGES THE PROMPT and is a segment
  point; plan §7's standing precondition (promoted rules re-run under maker
  costs after run 5) is unchanged, and `signal` prints the cost model it was
  scored under on every run so it can be checked.

- **perp: live smoke tests 19 / 20 for the post-only slice (maker path, PR B2)** -
  test 19 places an Alo buy far below the touch, requires the venue to REST it,
  reads `frontendOpenOrders` and refuses any `tif` that would make reconcile's
  orphan backfill type the slice as anything but `alo_limit` (a listing with no
  `tif` at all is the documented `orderStatus` fallback and passes), then
  cancels it by cloid; test 20 places an Alo buy 50% above the mark and requires
  the venue to REFUSE it with a message `is_post_only_cross_error` recognizes --
  the string PR B pinned from the API docs, now checked against the real
  exchange, because the engine reads that refusal as "re-post" rather than
  rule 2's "move on". Both are order-placing tests, so the pre-flight recovery
  applies. RUNBOOK-live gains the three wallet-level prerequisites measured on
  testnet: the account must be in Standard mode (the adapter reads the perp
  clearinghouse, which reports zero under a Unified Account), `scheduleCancel`
  is refused until the account has traded US$1M cumulatively (so a run cannot
  even be created), and a run must not be created within 6h of manual trading on
  the wallet (the fill backfill's trailing floor books those fills as unmapped
  and leaves startup recovery unclean). Both probes carry the marketable-order
  lanes the rest of the suite has: a lost ack asks `orderStatus` once and books
  what it says (typed `alo_limit`), and a post-only order the venue FILLS is
  booked before it is flattened -- an unbooked fill would pin the run-id's
  `validate` at exit 5. A listing whose `tif` is present but empty is refused
  rather than treated as the absent-key fallback.
  The `live-smoke` subcommand's own copies of the suite size are derived from
  the registry rather than hand-copied: its `--only` help and the two "re-run
  under a NEW run-id" residual warnings each said 18 while the suite grew to
  20, under-quoting the work a fresh run-id starts out owing. The RUNBOOK's
  copy of that same sentence was already pinned against the registry; the
  code's copies were not, and now are.
  Probe orders are now sized against the price they will actually carry
  rather than against the mark. The exchange's minimum order value reads the
  order's own price, so the probes that deliberately rest FAR from the touch
  were sized at roughly half what they needed: testnet refused smoke 19 with
  `Order must have minimum value of $10. asset=3`, and smoke 3 carries the
  same half-the-mark shape and would have answered the same way. `_probe_size`
  now takes that price as a REQUIRED argument so a probe added later cannot
  inherit the bug by omission.

- **perp: the paper mirror of the maker slice (maker path, PR C)** -
  `paper_trading.execution.fill_model.style: maker` posts each simulated
  slice at a modelled touch (mid -/+ `assumed_half_spread_bps`, rounded
  to the passive tick) and fills it at that price with `maker_fee_rate`
  only when the mid trades THROUGH the post by a full tick; after
  `maker_rest_seconds` it re-posts at the new touch up to
  `maker_max_requotes` times, then crosses at the existing taker model.
  One slice rests at a time; a leg that ends drops its post as residual; a
  no-data tick leaves the post in place (the slices behind it queue, they
  are not missed); the deadline tick neither tends nor posts. Config
  refuses a rest budget (first post + requotes) longer than the 1h plan
  lifetime — a sanity bound, not a completion promise.
  SL / TP / gap-stop / liquidation fills and the prompt's marginal-cost
  figures stay on the taker model. Default `style: taker` is unchanged;
  switching a paper run to `maker` is an EXECUTION segment point (deploy on
  a segment boundary). Execution spec §5.2.1 / §5.4.

- **perp: the maker-slice execution style (maker path, PR B)** -
  `live.execution.default_style: sliced_maker` posts each TWAP slice at the
  touch with `tif: Alo` (join best bid / ask off the public `l2Book`), polls
  it through the shared identity monitor, pulls it after `maker_rest_seconds`
  and requotes the venue-stated remainder under a fresh cloid up to
  `maker_max_requotes` times, then crosses what is left with the existing
  bounded IOC - so a plan still completes inside its deadline. One slice
  is worked at a time (index, attempt, remainder and resting order bound
  together, so a held requote can never fall through to the next slice);
  a leg that ends (expired, flat, emergency close, superseded) pulls its
  resting slice first and retries a failed pull (once per tick, then every
  ~5 minutes at ERROR, never dropped). The venue's documented
  post-only refusal ("Post only order would have immediately matched") is
  a stale quote, not a rule-2 rejection. `orderStatus` readings now carry
  the venue's `tif` and `sz`; the reconciler's orphan back-fill
  derives a slice's `orders.type` from that `tif` instead of defaulting to
  `ioc_limit` (an unknown word leaves the orphan an open mismatch). The
  default style is unchanged (`sliced_twap`): nothing moves until the YAML
  says so. Spec §9.2.1 / §10.5 rule 3. Smoke tests for the Alo wire shape
  follow in a separate PR.

- **perp: the maker-slice transport and persistence seams (maker path, PR A)** -
  `HyperliquidSignedClient.place_limit` / `modify_limit` take an explicit
  time-in-force (`LIMIT_TIFS`: `Alo` / `Ioc` / `Gtc`), with `place_ioc_limit`
  kept as the taker spelling; `LiveOrderSubmitter.submit_limit` records the
  order under `ioc_limit` or the new `alo_limit` type (`Gtc` is refused
  pre-wire: nothing in v1 rests without a deadline of its own; an order_id
  keeps one type for life, like its cloid pair; both vocabularies are pinned
  at import against the transport's and the repository's);
  `HyperliquidMarketData.get_top_of_book` maps the `l2Book` touch to a new
  `TopOfBook` DTO (an empty or zero-size side, a crossed or locked book, or
  a missing clock is refused). Additive only: no live or paper behaviour
  changes -
  every slice is still an IOC until the engine PR lands.

- **autoresearch: the store follow-ups from PR #255 (#256)** - the scan holds
  every bar to the venue's shape, `fetch --resume`, the daily backdrop beside
  every scan, and the research suite in CI. `contrib/hyperliquid_perp` is
  untouched but for its docs' project tree.

  A FOURTH FINDING, BARS ONLY. `close_time` was stored as the venue's own
  statement of where a bar ends and never compared with anything: a daily bar
  written into the 4h series sits exactly on a 4h slot, and was kept
  faithfully and never mentioned. `scan_bars` now names a bar whose close is
  not `open + interval - 1` (the millisecond measured on 2026-09-12) as
  MISSHAPEN; `gaps` and `fetch` list them beside the other three findings, and
  the experiment's history check and the evaluator's window check refuse on
  them as on any other bar finding - both share the scan, so the series they
  refuse and the series `gaps` reports are one. `GapReport.misshapen` is a
  required field, so a hand-built bar report has to say it checked. The test
  fixtures close the venue's way too now. They were
  `open + step`, every test that touched the boundary rebuilt the venue's
  shape by hand, and a fixture closing AT the next open would be a misshapen
  bar in every test that expects a clean series.

  `fetch --resume` starts the funding walk just past the newest stored
  settlement instead of at `--since`. Not the default: the full re-walk is
  the one that fills holes, but at twenty days a page it is forty-odd
  requests for the 4h span - past where the venue starts throttling - and a
  resume is a request or two. Candles are always re-walked (five pages to the
  depth wall). Beside `--skip-funding` the flag is a usage error, not a no-op.

  THE DAILY BACKDROP IS SCANNED BESIDE WHATEVER WAS ASKED FOR. Every
  experiment reads `close_1d` / `sma_1d_*`, so a store holding a clean 4h
  series and no daily one scanned as fit to measure on. `gaps` and `fetch`
  print the 1d series' report and reach under the requested interval's, and
  say what lands it when it is absent.

  `StopReason`'s values are tokens; the sentences an operator reads come from
  `describe_stop`, a table beside `render_fetch`, printed verbatim as before, so a
  rewording is no longer a change of vocabulary and a substring pin no
  longer reads a behaviour change and a wording touch-up the same way. `Gap`
  and `SeriesFetch` refuse a value no scan or walk could produce (a hole
  running backwards, a store that shrank across a walk that only upserts) -
  and not "more rows new than written", which a second fetch in another
  terminal makes true of a successful walk. The wording table's completeness
  and `DAILY_INTERVAL` being a studied interval are checked at import.
  CI runs `contrib/autoresearch/tests` in its own job, installing
  `requirements.txt` for the venue SDK the pin tests import. The perp docs'
  project tree lists both `contrib/` packages. The multi-version migration
  loop (#256's seventh item) was already covered by PR #259's v1-to-v2 test.

  Known trade-offs: `fetch-candles` / `fetch-funding` were not split out
  (`--skip-funding` stays, and `--resume` is funding-only). A settlement
  stamped exactly on a venue bar's open falls in the millisecond between
  `_Settlements.due`'s `(open, close]` and the features' `(previous close,
  close]`; the venue has never stamped one (531 of 531 measured were 2-99 ms
  late), the evaluator's docstring records the difference, and the evaluator
  fixtures stamp none (`funding_points` still stamps on the hour; the feature
  tests pin the window edge with it).
- **autoresearch: a loop that lets a model propose the hypotheses, and a record of
  everything it answered** (plan PR B1, the end of Phase B). One new command,
  `research`, over one new table in the research store (schema v3, `proposals`).
  `contrib/hyperliquid_perp` is untouched.

  THE BUDGET COUNTS ANSWERS, NOT TRIALS. `--max-trials` (default 10) is spent by
  every answer the model gives: one the parser refuses costs a round, and so does
  one proposing a rule the experiment already holds. A budget counting only
  accepted rules would not terminate - a model repeating one malformed answer
  would loop forever - and it is the LOOKING that the multiple-comparison penalty
  exists to charge for. A seam failure is the exception, because it is not an
  answer at all: a timeout, a 401 or a reply that is not text spends nothing and
  stops the run, so a bad key cannot quietly burn a run's trials and then report a
  search that never happened.

  THE PROMPT CARRIES NO CALENDAR DATE. The windows are given in BARS. This is the
  leak the holdout lock cannot close by itself: a model has its own memory of what
  BTC did, so naming the validation window's dates invites a rule fitted from
  outside knowledge rather than from the search, and a penalty that charges for
  rules tried cannot price that at all. The three windows are contiguous, so
  naming validation's end would name the holdout's start. Every figure shown comes
  from `SearchTrial`, which has no holdout field; promotion STATUS is withheld
  too, decided here, since "this one was promoted" is not a fact needed to propose
  the next rule. The loop reaches the ledger through `research.measure` alone and
  never `research.promote`, asserted off the parsed import graph rather than by
  searching the source for a word this module's own docstring discusses at length.

  AN ANSWER IS TEXT UNTIL THE PARSER SAYS OTHERWISE. What comes back goes through
  the same `load_spec` an operator's hand-written spec goes through, so a model
  cannot widen the language by writing confidently. One markdown fence WRAPPING
  the whole answer is stripped, because that is a wrapper the chat format adds
  around an answer that is otherwise exactly right; prose around JSON, two fenced
  blocks and an unclosed fence are passed through and refused, because past that
  shape there is a choice of text and an extractor would be guessing which.

  WHAT WAS TRIED IS WRITTEN DOWN. Every answer becomes a `proposals` row -
  measured, duplicate, or refused with the sentence that refused it and the text
  as the evidence - so the next run is shown what already failed instead of paying
  to rediscover it, and `report` can say that forty malformed answers and two
  rules is not the same search as two rules. Refusals are never trials and never
  raise the promote threshold. `research --dry-run` prints the exact prompt and
  asks no model; `research` has no default provider or model, because which model
  proposed a rule is part of what the trial means.

  EVERY ANSWER NAMES ITS AUTHOR, AND IS WRITTEN BESIDE ITS TRIAL. `proposals`
  carries a `model` column, because the reason `research` refuses to guess a
  provider and a model is exactly the reason the store has to remember which one
  answered: an append-only ledger searched by two models has no later chance to
  say which rule came from which. A new rule's trial and the row recording the
  answer it came from are written in ONE transaction - they were two, and a
  failure between them left a trial that counts toward the coin's rule count
  with nothing explaining it, so `report` would undercount answers against
  trials. A duplicate or a refusal writes no trial, so its row is filed alone.
  A seam failure now returns the report instead of throwing it away: a run that
  dies at round seven still prints what the first six bought, and still exits 1.
  An interrupt keeps its partial report too and still exits 130, the code the
  command gives a Ctrl-C landing anywhere else in it: catching the interrupt to
  save the report must not also reclassify a cancellation as a failure.
  The prompt lists every rule already tried, with figures for the best twelve
  only - the budget charges a round for a duplicate, and showing a truncated
  list would charge the model for the prompt's omission rather than its own
  mistake.

  SCHEMA v3 IS A ONE-WAY DOOR. A v2 store upgrades with every row intact
  (verified on a real one: candles, funding, experiments and trials preserved,
  `integrity_check` ok, migration 3 is a `CREATE TABLE` and rewrites no data).
  But once a v3 build has opened a store, a checkout that knows only v2 refuses
  it outright - including read-only `report`. Unlike the migration in #239 the
  backup protects the option of rolling back, not the data; copy the store
  before moving between builds.

  Known trade-offs, recorded rather than filed: the no-dates rule also denies the
  model any sense of which market era it is in; `--max-trials` is one invocation's
  own count and does not accumulate across runs; the chat adapter catches the
  whole `Exception` family, there being no common base class across half a dozen
  provider SDKs over httpx, and not `BaseException`, so an interrupt still stops
  the run.

- **autoresearch: a ledger that scores many hypotheses without letting the search
  cheat, and the baselines that show the scorer is not fooled** (plan PR A4, the
  end of Phase A). Five commands - `experiment`, `evaluate`, `promote`, `report`,
  `calibrate` - over two new tables in the research store (schema v2,
  `experiments` and `trials`). `contrib/hyperliquid_perp` is untouched.

  AN EXPERIMENT IS WRITTEN ONCE: its cost model, its split, the indicator
  window and the promote penalty are one row, and every trial inside it is
  measured under them. Its train window starts where it is MEASURED to start -
  the first bar at which every column of the vocabulary has a value, plus the
  deepest offset a reference may carry - so no legal spec is refused for
  warm-up and a warm-up refusal is never filed as a result.

  THE HOLDOUT IS ONE WINDOW PER COIN. The first experiment cuts it by share
  and snaps it to a UTC midnight; every later experiment must start its
  holdout at exactly that instant, and may only extend it. The plan first
  wrote "no earlier"; exactly is what it needs - a later start would put the
  old holdout inside the new validation, an earlier one would put bars trials
  were chosen on inside the new holdout. `evaluate` reads a bundle bounded at
  the validation's last bar; the holdout bound is written in one place, after
  the promote gate; a trial is promoted once, and the table itself refuses
  holdout figures on a row that is not promoted.

  THE PENALTY COUNTS LOOKS, NOT LABELS. The promote threshold is
  `1.0 + 0.25 ln(n)`, with `n` the distinct rules tried on the COIN, across
  every experiment on it, at promote time - not per family (relabelling is
  free, plan §10.6), not per experiment (a new name over the same pinned
  windows would start the count again), and not the trial's own ordinal (a
  rule promoted after five hundred others were measured was chosen from five
  hundred and one). The same rule re-measured under other costs in another
  experiment is a trial there and still one rule. The penalty's base and `k`
  are pinned per coin like the holdout, so a later experiment cannot lower
  the bar with a flag either. A rule already measured is not another trial:
  the hash is of the rule, blind to clause order, parameter names, the family
  label, the side a feature comparison was written from and the spelling of a
  number, and a duplicate is answered with the earlier trial without being
  measured again. The gate lists every blocker - already promoted, ruined, no
  trades, a return that is not positive, a Sharpe under the threshold.

  PROMOTE RE-MEASURES WHAT IT WAS GATED ON. Train and validation are measured
  again on the holdout-bound bundle and must equal the filed figures before
  the holdout is scored; the only way they differ is a store revised since,
  which is refused by name. Before any measurement the warm-up bars and the
  daily bars a feature can reach are scanned for holes (plan §11) - the
  evaluator's own window check cannot see behind the window. Funding holes are
  counted, within the features' coverage policy; a duplicate or off-grid
  settlement is refused.

  CALIBRATION (plan §6.6). Buy-and-hold, always-flat and a high-turnover noise
  rule are documents in the language, which `calibrate` scores on an
  experiment's windows without filing a trial. The tests score them on
  synthetic driftless markets, where the answers are known in advance: seeded
  random rules have a median gross Sharpe within three standard errors of
  zero and keep less net than gross; the noise rule pays for every round trip;
  buy-and-hold earns the window's price move (exactly, on a costless run);
  always-flat is zeros, never NaN.

  WHAT A SEARCH MAY SEE, AND WHAT AN OPERATOR IS TOLD. A trial read for a
  search (`Ledger.search_trials`, and the trial `evaluate` answers a duplicate
  with) is a `SearchTrial`, which has no holdout field: resubmitting a promoted
  rule does not print its holdout. `promote` and `report` say how many times
  the coin's holdout has been measured, across experiments - a count, not a
  limit. `experiment --dry-run` prints the split, its actual shares and
  whether it would pin the holdout, and writes no experiment; it refuses what
  the write would refuse (a name already used, a penalty other than the coin's
  pinned one), so a clean dry run is not a false all-clear. A pinned coin's
  share flags only divide train from validation, and the actual shares say so.
  An experiment whose LAST bars lack a value of the vocabulary - a daily or
  funding series fetched short of the decision bars - is refused at creation
  and again at promote: past a series' end the features read "no value", which
  would sit a rule that reads it flat through its holdout. The refusal groups
  the missing features by the series each reads, because a bar feature missing
  at the end is an indicator that stopped answering, not a fetch to go and run.

  The store now turns SQLite's foreign keys on, so a trial filed under an
  experiment the store does not hold is refused by name instead of written
  and listed by nothing; a `Trial` value refuses holdout figures or a
  promotion time without `promoted`, and a family column its spec disagrees
  with.

  A FUNDING SETTLEMENT MAY POST UP TO TWENTY MINUTES LATE and still be its
  hour's (was five seconds). Found by running the ledger against the real
  store: of 22,254 mainnet BTC settlements from 2024-03-01, two posted late -
  2025-07-19 10:14:47 and 2025-07-27 12:01:50 - each alone in an hour whose
  on-time slot is empty. At five seconds both were off-grid, and since a
  window holding an off-grid settlement is refused, no experiment could be
  opened on the real store at all; a re-fetch cannot repair it. `gaps` now
  reports that history as one hole and nothing off-grid. A stamp in the
  middle of an hour is still off-grid and a late post into an hour that has
  its settlement is still a duplicate; the funding read bound and the stale-
  rate bound, both derived from the tolerance, move with it.

  `report` reads the ledger alone and loads no part of the feature stack, and
  the measurement text it prints comes from the renderer `evaluate` uses, so
  the two cannot drift apart. `EvaluationError` and `FeatureError` now exit 1
  by name; any other `RuntimeError` still propagates.

  Known trade-offs, recorded rather than filed: `spec_hash` knows the grammar
  and not the evaluator's semantics, so a long-only clause moved from `entry`
  to `filters` is a second trial; one holdout per coin, growing only at its
  far end, means validation never gains new bars; `experiment` reads the
  holdout rows once, to measure the span, and scores nothing on them.

- **autoresearch: an evaluator that decides at a close, fills at the next open,
  and withholds the holdout** (plan PR A3). The bar-level simulation, the cost
  model it charges, the fixed split it measures on, and the metrics it hands
  back - everything the ledger and the calibration baselines in PR A4 will
  score with. Still a library: no command runs it yet, and
  `contrib/hyperliquid_perp` is untouched.

  THE FILL RULE IS THE SHAPE OF THE LOOP, not a check on it. A decision at bar
  `t` reads features through `value_at`, which cannot be handed a future
  offset, and becomes a pending order the loop fills when it reaches `t + 1`
  - there is no code path that prices a decision at the close it was taken
  on. The tests measure it anyway: one long trade is computed by hand, every
  cost term of it, on a series whose opens differ from its closes; and the
  same window is evaluated on the whole history and on the history cut off
  at `t`, demanding identical decisions (plan §3.6b). The rule a cheat would
  need cannot be built at all, which is the narrower half of the same test.

  FOUR SEMANTIC GAPS the parser left open are decided in one place. An empty
  `exit` HOLDS - until an opposite entry reverses the position or the window
  ends - because "exit when the entry stops holding" would make every
  breakout spec without an exit leave a bar after it entered. An opposite
  entry REVERSES at one fill; it is the reading that makes an always-in rule
  writable. Filters gate ENTRIES only, reversals included, and the read-back
  now says `enter only while:` so that is visible — the entries are still
  read on a bar the filter blocked, so the conflict and no-value counts are
  properties of the signal, not of the gate. And a feature that is
  `None` at a bar does not fire, for exits exactly as for entries - one value,
  one reading - with the bars where a consulted rule had no value COUNTED, so
  a rule that went silent for a month is a number rather than a hold. An
  exit that fires while the same-side entry still holds wins: the position
  is flat for a bar before that entry can reopen it.

  THE WINDOW IS THE MEASURED SPAN for every spec (plan §10.2), so exposure and
  hit rate share a denominator whichever hypothesis is scored. Warm-up is not
  derived from the spec (that would mix bar periods, day periods, the offset
  bound and the engine's own minimums) - it is measured: a feature with no
  value at the window's first bar refuses the window by name, saying which
  bar it first has one at. A position still open at the last bar is flattened
  at that close, so a window never reads a bar of the next one; that is what
  the holdout lock rests on. `evaluate_split` measures train and validation
  and returns no holdout figure unless told `holdout=True` at the call site,
  and `Split.loadable_until` hands the store a bound so an unpromoted trial's
  bundle does not hold the holdout ROWS either. Which rows that is was wrong
  once: bounding by "the bound plus one interval" read a bar past the last
  one admitted, and the fix reads the close off the last bar loaded.

  COSTS ARE THE PAPER RUN'S (plan §3.7). Fee 0.045%, five basis points of
  slippage, leverage 1 - written as numbers and pinned against the paper
  config defaults, the way the margin cap already was. Gross is the price
  move mid to mid; net subtracts fee and slippage on every fill and the
  funding of every HOURLY settlement while held, signed the way the paper
  ledger signs it. Both are reported. A maker lane exists for the run-5
  switch and changes the fee alone: zeroing slippage would price in the fill
  and ignore the miss. The indicator window is now a frame parameter with
  the live 200 as its default and the engine's warm-up as its floor, and the
  report prints which was used (plan §10.3). No indicator, and no regime, is
  read before the engine is shown that full window: a shorter one is a
  different number from the live one, and backfilling older history would
  change it, so it warms up like any other feature.

  Refused by name (`EvaluationError`): a window with a hole in its bars (plan
  §3.4), one the store only partly covers, one shorter than two bars, one
  whose funding series covers under ninety percent of it or holds a
  settlement off the hourly grid or two in one hour (counted alone, such a
  stamp stood in for a missing hour and was charged as its carry), one a spec's
  feature has not warmed up for, and one whose edge is off the store's bar
  grid (a hand-built or ledger-read segment; `by_shares` snaps its cuts). A
  bundle holding a funding rate, or a bar or daily-bar price, that is not a
  finite number is refused when it is built (`FeatureError`). A window over `1h` bars is refused at the
  split, since the venue's interval enum is wider than the two this package
  studies and the CLI's `choices` was the only thing saying so; so are span
  edges that are not whole epoch ms, and shares that round a segment down to
  no bars on a short span.

  Every window is an island: its first bar is always flat (the decision that
  would fill there belongs to the bar before the window) and its last bar
  flattens, so an always-in rule pays a round trip at each window edge and
  its exposure reads `(bars − 1) / bars` — the same for every window and
  spec, kept on purpose so train, validation and holdout are independent
  measurements. Ruin is read off the equity, not off whether a position is
  still open: the loss that empties the account can be realised by the fill
  at a bar's open, or on the window's last bar, and a first cut only looked
  while a position was held — the run then went on sizing entries off
  negative equity.

  Known trade-offs, recorded rather than filed: the indicator pass still
  computes all four names whatever a spec asks for (plan §10.5); regime
  buckets on a bundle shorter than the indicator window are all
  `unlabelled`, and a bar's return is filed under the regime known at the
  close before it; on a `1d` experiment the backdrop is the decision series
  itself (read once), so `close_1d` degenerates to `close`; `vol_target`
  sizes at entry and does not re-size a held position; a Sharpe of 0 means
  a series with no deviation, which a run that lost the same amount at every
  bar also is, so it is read beside the total return and the trade count.

- **autoresearch: the language a hypothesis is written in, and a guarantee that
  it saw no future** (plan PR A2). A closed feature vocabulary, a declarative
  spec parser, and per-bar feature values - the three pieces the evaluator in
  PR A3 will need, and nothing that measures anything yet. `contrib/
  hyperliquid_perp` is untouched.

  THE VOCABULARY IS FINITE, and finite on purpose. Each of the sixteen feature
  kinds declares the periods it accepts, so `python -m contrib.autoresearch
  vocab` can list the whole language - and the listing is generated from the
  same table the parser resolves against, because a hand-kept copy drifts in
  the direction that costs most: a model asked for names the parser then
  refuses. The periods for `ema`, `rsi` and `atr` are the ones the perp
  package's indicator engine actually supports, checked against
  `supported_indicators()` by a test, since a name the engine answers `None`
  for at every bar is not a stricter vocabulary - it is a strategy that never
  fires, scored as one that was tried and found wanting. The momentum and
  channel ladders reach thirty days and twenty days respectively, because
  crypto time-series momentum is a weeks-to-months effect and a ladder
  stopping at four days could not express it at all.

  A SPEC IS DATA, never code: no `eval`, no `exec`, no expression to compile.
  `validate-spec --spec rule.json` parses one and reads it back in words, or
  refuses it naming the path inside the document (`spec.entry.long[0].right`)
  and the edit that would fix it - the sentence is what PR B1's loop will show
  the model next round, so a refusal that did not say which edit to make would
  spend the trial and teach nothing. The refusals are about shapes that PARSE
  and mean nothing: an offset reaching into the future (the lag syntax exists,
  so what is refused is the direction, not the concept), a comparison across
  units, an equality on a computed float (a rule that never fires), a
  threshold the feature could never cross (`rsi_14 > 150`), and a declaration
  nothing reads. That last one takes the plan's own `features` list with it:
  the feature set IS the set the conditions name, so a second copy can only
  ever be a copy that disagrees, and it disagrees silently in both directions.

  The unit table needed two more entries than it first had, and the reason is
  worth recording: its first cut gave `atr_14` the same unit as a close, which
  re-admitted `close > atr_14` - true at essentially every bar, the same
  defect as the `close > rsi_14` the units exist to refuse, one unit later.
  `funding_cum_24` against `funding_rate` was the same shape and fired at 276
  bars out of 276 when measured. A level is not a distance, and a sum is not
  one of its terms. The numeric half of the rule is narrower than it looks and
  says so: it refuses the impossible threshold, not every threshold on the
  wrong scale, because a plausibility range that refuses an unusual-but-real
  hypothesis costs more than the trial it saves.

  INVARIANTS LIVE ON THE TYPES, not in the parser that happens to build one.
  A feature compared with itself is refused (`close > close` never fires,
  `close >= close` always does, and both satisfy every other guard - worse,
  `funding_rate >= funding_rate` would certify a `funding_filter` whose rule
  does not depend on funding). A declared parameter and the condition using it
  must agree in both directions, because the two are printed together in every
  report and a later phase perturbing a threshold by rewriting `params` would
  otherwise score the unchanged rule under the new value. The three
  import-time totality checks raise rather than assert, since `python -O`
  strips an assert and each of them guards a silent exemption.
  `Condition`, `Sizing` and `StrategySpec` each check themselves, so the
  evaluator mutating a spec and the ledger reloading one meet the same rules a
  parsed document does - `FeatureRef` already worked that way for periods and
  offsets, and a rule that holds only for the documents the parser sees is not
  a rule about conditions. `params` became an ordered tuple rather than a
  dict, so a "frozen" spec is frozen and `hash(spec)` works: deduplicating
  identical hypotheses is the first thing a trials ledger will reach for.

  NO LOOK-AHEAD IS A CONSTRUCTION, not a hope. Every feature is a function of
  the bars up to `t` plus the daily bars and settlements that had closed by
  `bars[t].close_time`. The test recomputes every feature in the vocabulary on
  a bundle truncated at `t` - once dropping the later bars, once dropping the
  later daily and funding rows as well, since only the second catches an
  alignment reaching for a close the bar could not have seen - and a companion
  test asserts every feature HAS a value at the bar being checked, because a
  sweep over columns of `None` would agree with itself perfectly.

  Where the window BEGINS is a separate decision, and it is the live path's:
  the indicator engine is shown the last 200 closed bars, the count that
  config's own default asks for each cycle, so the same bar gets the same
  indicator here and there. It is also the difference between a linear cost
  and a quadratic one - the engine rebuilds its frame per call, so the
  expanding prefix this started as reaches 12 ms a bar by bar 5000 against
  about 2.5 ms flat.

  A WINDOW CARRIES THE NAME IT IS FILED UNDER, or it is not reported. How
  much of each window is actually there is counted — settlements against the
  hours the window spans, daily closes against the days — rather than inferred
  from where the series happens to begin, which is what the first version did
  and which could see only a series starting inside the window. It was blind
  to every hole that did not touch the edge, so a `funding_zscore_30` could be
  standardised against a single day (the borrowed function's own floor is 24
  samples) and a `sma_1d_20` could be twenty closes drawn from twenty-five
  calendar days. Both are now `None`. And a feature unavailable at EVERY bar
  is refused by name rather than reported as a column of `None`, because
  `None` everywhere is indistinguishable from a rule that never fired — which
  is a strategy scored as tried when this history could never have answered
  it. That is the package's whole premise, and the narrow version of the check
  (is the source series present at all) turned out to be the rare case.

  A daily series is also checked for being daily: `SeriesBundle(bars,
  daily=bars)` is one positional slip in the bundle builder PR A3 will write,
  and it made `sma_1d_200` a 200-BAR mean of 4h candles - 33 days under a
  200-day name - while the staleness rule that exists to catch a stalled daily
  series measured against a cadence nothing had verified.

  Five places where mirroring the live path means NOT passing a value through,
  and each is a number that would otherwise be quietly wrong rather than
  absent. `classify_regime` answers `RANGING` when its indicators are missing,
  and the live path never shows that answer to anyone - its pre-engine guard
  refuses the whole cycle - so the feature is `None` during warm-up rather
  than `ranging`. The rate being z-scored is kept out of the window it is
  scored against, because the live caller passes a rate that is not in its
  history and folding a value into its own mean makes a genuine outlier read
  as less extreme. A funding settlement older than one interval plus its
  posting jitter is not this bar's rate, and neither is a daily close more
  than a day old - `fetch` walks 4h and 1d separately, so "4h current, 1d
  months behind" is the default consequence of running one and not the other,
  and a carried-forward daily close freezes a trend filter permanently on or
  permanently off. A z-score window the settlement series does not reach back
  across is `None`, because the borrowed function's own floor is 24 samples -
  one day - so on a young store it answers a number and the 7-, 14- and
  30-day features are silently one column. And an indicator column empty at
  every bar past its own warm-up is refused by name: upstream catches a
  stockstats failure per indicator and returns `None`, which on the live path
  is one warning a cycle and here is five thousand `None`s that read exactly
  like warm-up.

  Plan §3.2's pins arrive with the code that depends on them:
  `compute_indicators`, `classify_regime` and `funding_zscore` are each held
  to their signature (this package passes positionally, so a reordering
  upstream would keep every call valid and change what was measured) and to
  fixed outputs at fixed inputs, including the regime thresholds at the
  boundary in both directions. Two live NUMBERS are pinned beside them - the
  200-bar fetch window and RiskGate's 60% margin clamp, which is the default
  cap on vol-targeted sizing so nothing is promoted at a size the live path
  would cut. Red there is not automatically a bug upstream: it is a statement
  that research numbers either side of the change are not the same
  measurement, and the response is to re-run the experiments rather than to
  edit the expected value until it passes.

  The three analytics are imported inside a call, like the exchange reader
  before them, because `domains/perp/indicators` pulls in pandas and
  stockstats: 511 ms against 57 ms for the whole store layer. `gaps`, `vocab`
  and `validate-spec` therefore pay no import cost at all and `fetch` pays
  only the reader's, and a subprocess test now holds that arrangement in place
  - it was published as a measured fact and enforced by nothing, and one
  import line in `cli.py` made `gaps` pay the pandas cost with every test
  still green.

  Deliberately absent, and recorded rather than left to be noticed: there is
  no stop-loss and no take-profit. An exit is a feature comparison or
  `max_bars`, because a protective exit under a next-bar-open fill model could
  only ever trigger at a close, and an intrabar stop is the single place a
  backtest most easily cheats. The consequence is not neutral - the live paper
  run does place stop and take-profit orders, so a research drawdown is a
  floor on what the live one would have been rather than an estimate of it.
  Two of the five families (`breakout`, `mean_reversion`) are honest metadata
  rather than checked claims, for a related reason: the same conditions can be
  either idea and nothing here measures intent - which means the plan's
  per-family trial penalty cannot key on that field alone, since relabelling a
  spec is free.

- **autoresearch: a research store of its own, and two scans that between them
  say whether it is fit to measure on** (plan PR A1). A new
  `contrib/autoresearch/` package, parallel to `hyperliquid_perp` and touching
  none of it: the research radar is not a second trading system, so it places
  no orders, owns no positions, and writes to nothing but its own
  `data/autoresearch.sqlite` (schema v1 - `candles`, `funding`,
  `series_state`). What it borrows from the perp package is read-only and
  listed once, in `upstream.BORROWED`; every other module goes through that
  module, which a test enforces by parsing the import graph - statements and
  `importlib.import_module` alike - rather than by searching for a string,
  since these files discuss the perp package at length in their prose. The
  `experiments` / `trials` tables the plan describes are deliberately absent
  until PR A4 brings the code that writes and reads them.

  `python -m contrib.autoresearch fetch --coin BTC --interval 4h --since
  2023-01-01` walks history in and then scans what landed; `gaps` re-runs that
  scan with no network at all. The two walks run in OPPOSITE directions
  because the two endpoints truncate at opposite ends: candles are anchored on
  their window END, so paging backwards from the oldest bar received is exact,
  while funding is anchored on its START and caps its response, so a short
  page is missing its NEWEST records - walked backwards that tail would be
  stepped over and lost, and walked forwards from the newest record actually
  received the walk picks it up at the cost of one extra request. Every
  window is cut at the VENUE's clock, read before the first request (issue
  #124's discipline), and the walks are built out of upserts throughout, so a
  backfill cut short by anything is resumed by re-running it.

  TWO SCANS, because one of them structurally cannot answer the question. The
  gap scan assigns every stored stamp to the slot nearest it and reports gaps,
  duplicate slots and off-grid stamps separately - three findings with three
  different remedies. But it anchors its grid on the first stamp it finds, so
  a series whose FRONT was cut off by an interrupted backfill is internally
  consistent and scans as having no holes, exactly like one the venue
  genuinely serves no more of. `series_state` records what each walk actually
  reached and why it stopped there, which is the one fact the rows can never
  carry, and both commands print it beside the scan.

  That row is written from a `finally`, not on the way out of a successful
  return, because the ending it exists to record is the one that does not
  return: a venue failure propagates by design and a Ctrl-C arrives anywhere.
  Written on the return path only, it kept the PREVIOUS run's answer while the
  store grew underneath it, so a store half-filled by an interrupted deep
  backfill still read "reached the requested start" - the one claim the table
  was added to be able to contradict. Both walks therefore start at an
  `INTERRUPTED` reason that nothing inside them ever sets, so an ending that
  was never reached cannot name itself, and the write is contained: a store
  that is failing too may not replace the venue error the operator actually
  needs to see, because being sent to the wrong system is worse than losing a
  breadcrumb.

  Things the live venue taught that a scripted fake could not, each now a
  constant or a rule with its reading beside it. A funding settlement is
  stamped when it POSTS, tens of milliseconds past the hour, so an exact grid
  called 524 of 531 real settlements misaligned; the slot tolerance is
  per-series and measured. The 5000-bar figure is a HISTORY DEPTH bound, not
  only a per-response one: `4h` reaches back about 833 days and then the venue
  serves nothing older, while `1d` pulled BTC's whole history (2214 bars from
  2020-08-19) - so the plan's "start at listing" is reachable on the daily
  series only, `--interval` is restricted to the two the plan names (at `1h`
  the depth limit leaves about 208 days, which scans clean and is far too
  short for a train/validation/holdout split to mean anything), and the fetch
  says which ending it met rather than implying it finished. Around 44 rapid
  reads earn a 429, well inside one multi-year backfill, so a throttle - and
  only a throttle - is waited out on a bounded rising schedule.

  Guards on what the store will accept. A `--db` that is a populated SQLite
  file without our bookkeeping table - the operator slip of aiming it at
  `paper_trading.db` - is refused by name, and the check runs on the
  connection about to be written through rather than on a read-only probe
  opened beside it: that probe built its URI by interpolating the path, so a
  `--db` containing `#` opened the URI's fragment, read a different file,
  found no tables and reported "not foreign" about a store it had never looked
  at. A path that cannot be opened at all is refused by name too, carrying
  sqlite's own diagnosis, rather than arriving as a traceback. `--since`
  accepts a bare date as midnight UTC and demands an offset from anything
  else, matched on the bare-date shape rather than by excluding separators -
  `fromisoformat` also takes a lowercase `t`, which a blacklist let through
  and stamped midnight, silently dropping the hours the operator wrote. A coin
  is canonicalised at the CLI and again in every store verb, so one market
  cannot be filed as two series and `--coin btc` cannot reach the venue as a
  `KeyError` wearing an exchange-failure message. There is no `--network`: a
  row is keyed by `(coin, interval, open_time)` and names no venue, so testnet
  and mainnet bars for one instant are one row, and a switch whose only
  reachable effect is to blend two venues is worse than no switch.

  `.gitignore` gains `*.sqlite` and its three sidecar patterns. Unlike the
  `*.db` rules above them the hazard here is bulk rather than disclosure - the
  store holds public market data, but years of 4h bars is a large binary
  nobody wants in a diff, and one `fetch` rebuilds it from the venue.

- **hyperliquid_perp: the acceptance report can now see a funding event stuck
  by a defect, not only one stuck by a bad timestamp** (issue #208, schema
  v12). ``backfill_pending_funding`` contains six per-event failures so a pass
  can never abort, and names the lane that claimed each one — in the daemon's
  journal. ``validate`` is a separate, read-only process, and from a pending
  row it could re-derive exactly one of those six (a ``funding_timestamp`` it
  cannot parse). An event stuck by a funding-reader defect, a store error or
  the outer catch-all was therefore indistinguishable in the store from one
  whose rate is merely unpublished: the report stayed clean for six hours, and
  then said only that the event was stale — whose usual cause is the opposite
  verdict, a settled hour whose rate will never resolve. Each lane now records
  its verdict on the event itself (``funding_events.last_backfill_status`` /
  ``last_backfill_error`` / ``last_backfill_at``, one of ``corrupt_row``,
  ``reader_failed``, ``store_error``, ``unclaimed``, ``no_result``,
  ``unknown_status``). A breadcrumb is erased only by an outcome that got
  strictly PAST the point where the recorded lane failed, so it always
  describes the last attempt that reached that far rather than an old one — a
  rate-less pass therefore disproves ``reader_failed`` and leaves every other
  verdict standing, because ``rate_at`` answers a venue outage with ``None``
  too and clearing more would erase a live corrupt-row verdict for the length
  of the outage. Posting clears everything, so a settled row never keeps the
  failure marker of the pass before it.
  ``validate`` prints a further non-gating warning naming the count and the
  lanes, worded at the remedy — a defect, a store failure or a corrupt row,
  never an unpublished rate. Each pending row still gets exactly ONE verdict:
  an unparseable timestamp outranks a recorded failure, which outranks age, so
  the warning counts stay disjoint. Recording the verdict can never become the
  failure it reports — a write that fails is contained to a WARNING and leaves
  the pass's own counts and per-event lines untouched. Migration is one
  ``ALTER TABLE ... ADD COLUMN`` per column; pre-v12 rows read as "no failed
  attempt on record", which is what they are.

  Known trade-offs, so the warning is not read for more than it says. A failing
  lane now takes a brief write lock where the pass used to be read-only apart
  from the posting itself, including on the restart path. ``store_error: 0`` is
  not evidence that no store error happened: the breadcrumb is written to the
  same database that just refused a write, so that lane usually cannot record
  itself and degrades to a contained WARNING. And a flapping failure is
  under-reported, because the backfill runs every cycle boundary while
  ``validate`` reads one instant — the count says what was true at the last
  attempt, and the journal remains the only place to see a rate.

- **hyperliquid_perp: `export --backfill-format-fingerprint` can read a
  copied store's payloads from elsewhere** (issue #197, item 3).
  ``ai_inputs.input_payload_path`` is the absolute path the daemon recorded,
  so on a store backed up to another host the pass could only count every
  row as ``missing_payload``. ``--payload-root DIR`` replaces the directory
  part of each recorded path with ``DIR`` and keeps only the file name
  (``<coin>-<stamp>.json``; both path separators are understood, so a
  Linux-written store reads on Windows and vice versa). The trust rules are
  unchanged under a root — a copied file still has to hash to the row's
  ``input_payload_hash`` — and the row's recorded path is never rewritten.
  Without the option the pass reads the recorded paths exactly as before.
  The option without ``--backfill-format-fingerprint``, or with an empty
  value, is a usage error (exit 2); a root that is not a directory is a
  named ``error:`` (exit 1) rather than N × ``missing_payload``; and when
  every payload the pass looked for is missing (no ``unreadable`` /
  ``unverified`` at all) the count line is followed by a ``hint:`` — without
  a root, naming the option; under a root, naming the wrong level — both
  carrying the concrete ``<db dir>/payloads/<run_id>`` candidate beside the
  store, since a store away from its host or a root one level too high is
  far likelier than a tree that lost its files. The pass's own WARNING lines
  name the path actually read: the row's recorded text as it stands, or the
  remapped one under a root. RUNBOOK §6 carries the invocation.
- **hyperliquid_perp: a bound completion cap now has a name and a
  measurement** (issue #182). Every provider answers HTTP 200 when
  ``max_tokens`` binds, and nothing in the repo read the stop reason, so a
  truncated decision was filed as a plain ``invalid_output`` (the operator
  audited the prompt contract, not the config number) and a truncated
  analyst report degraded the cycle silently. The perp provider now attaches
  a ``CompletionUsageCollector`` (``integration/completion_usage.py``) to
  both LLM clients through ``build_graph(callbacks=…)`` — the base graph's
  existing ``callbacks`` constructor argument, the one seam through which
  per-call response metadata leaves an engine whose ``propagate()`` returns
  only text — and attributes each completion to its graph node via langgraph's
  ``langgraph_node`` run metadata. The decision node
  (``tradingagents.node_names.PORTFOLIO_MANAGER_NODE``, a new leaf constant the
  graph itself registers under, so the consumer cannot drift from it) stopping
  at its cap with no usable JSON is recorded as ``risk_reason =
  truncated_output`` instead of ``invalid_output`` (``parse_target_decision(…,
  truncated=True)`` relabels exactly that one class; ``decision_attempts.status``
  stays ``invalid_output``, fail-closed, no re-ask, per phase2-spec §3.1) with an
  ERROR naming the cap and the actual output tokens; a JSON block that survived
  the cut is accepted with a WARNING; any other node stopping at the cap logs a
  WARNING naming the node and the cycle continues. Every engine run logs one
  INFO ``completion usage: N call(s), T output tokens total, cap C; truncated:
  …`` line and writes ``<payload>.usage.json`` beside the input payload (per-call
  node / model / output_tokens / reasoning_tokens / stop_reason / truncated) —
  the payload itself is hash-locked by ``ai_inputs.input_payload_hash`` and
  cannot be appended to. When the decision completion bound the cap and the
  run then failed before parsing (a trailing engine call raising, an
  unusable return shape), the resulting ``api_failed`` row's
  ``error_message`` ends with ``(decision completion truncated: N output
  tokens against cap C)`` beside an ERROR line, and live ``validate``'s
  non-gating ``invalid_output`` warning now points at
  ``ai_outputs.risk_reason`` (``truncated_output`` = raise the cap, anything
  else = the prompt contract). The one-shot ``main.py`` lane records the same
  tag and line. Provider stop-reason spellings are read by the new
  ``tradingagents.llm_clients.completion_metadata`` (table in its docstring;
  each row pinned through the installed langchain converter), which the CLI's
  ``StatsCallbackHandler`` now also reads token counts through. Measurement
  never costs a decision: the collector and the reporter catch their own
  failures and log them.

- **hyperliquid_perp: the running daemons say which prompt regime they are
  in, and the rows a run wrote before schema v11 can be told** (issue
  #163). The paper and live lanes log one INFO line ``prompt_regime:
  prompt_version=… context_shape=… format_fingerprint=…`` the first time a
  cycle's prompt is built through (after its payload is written), and again
  only when that triple flips mid-run (a section appearing or disappearing)
  — so a YAML edit + restart shows its bucket in journald without a
  ``validate`` run. ``export --backfill-format-fingerprint`` fills, in a
  store already at v11, the ``NULL`` ``ai_inputs.format_fingerprint`` cells
  written before the column existed, by re-digesting the
  ``format_instructions`` text each row's payload JSON recorded; only
  ``NULL`` cells on rows that carry the other two keys are written, only
  from a payload whose bytes still hash to the row's ``input_payload_hash``,
  and rows that are pre-v10 (no shape either), missing their file, unreadable
  or altered stay ``NULL`` and are counted on stderr. Deliberately not a
  migration (file I/O, tolerated absence). ``common/prompt_regime.py`` is
  the one renderer all three surfaces (``validate``, the daemon log,
  ``--context-only``) print the line through, and ``common/digest.py`` the
  one spelling of the payload digest the daemon records and the backfill
  verifies — the daemon now writes the payload as the bytes it hashed
  (``write_bytes``), where a text-mode write let Windows rewrite the
  newlines between the two.

### Changed

- **dataflows: whether a vendor library's failure aborts the run is a
  category's decision, not each getter's** (issue #219, items 1, 2, 5, 6 and
  7; follow-ups from PR #218). PR #218 gave nine getters one handler for what
  they meet outside the vendor-error taxonomy and outside transport — a
  stockstats or pandas bug on a frame the vendor did serve — which leaves as
  ``VendorLibraryError`` for the router to route past and, when no vendor
  serves, render as one line of report text. The nine were the ones that had
  carried a broad handler to replace, so the same routed tool ended
  differently depending on the vendor ``data_vendors`` selected: the identical
  bug came back as ``Error retrieving fundamentals for AAPL: ...`` through
  yfinance and aborted the run through Alpha Vantage, whose getters had never
  carried one. ``get_YFin_data_online``'s own absence from the list read as a
  decision and was an inheritance.

  The conversion is the router's now. Its untyped lane asks the outage
  question first, lets an ``OSError`` through (a transport failure is not a
  report, #116) and reads everything else as the vendor's library, naming it
  from a per-tool subject table keyed on the routed method and read off the
  call's own arguments — so both vendors of a tool name a failure alike by
  construction rather than by two getters agreeing on a string. Every
  registered method has a row, checked against ``VENDOR_METHODS``, so a new
  tool cannot ship without one. The report line, its flatten and its 200-char
  cap are unchanged. Which categories never get that report line is one
  declaration, ``LOUD_LIBRARY_CATEGORIES``: OHLCV, and only OHLCV — the
  analyst's primary input and the frame every other price claim is checked
  against, where a report line would leave the run reasoning from nothing
  while looking answered. The other three core categories keep the line, and
  that is now a choice rather than an inheritance: fundamentals and news
  reach the analyst as prose either way, so a line saying the vendor's parser
  broke reads as the absence it is, and making them loud would let one
  vendor's parser bug abort a cycle the sibling vendor could have served. The
  declaration says "never rendered as text" rather than "always raises",
  because a chain where another vendor reported clean no-data still ends in
  that sentinel, which outranks the raise and did so before the declaration
  existed; a two-vendor test pins that ending rather than leaving the
  stronger reading to be assumed. The suite that holds each yfinance leaf to
  its ending now mirrors the declaration instead of a hand-written exclusion
  with no stated reason.

  A converted library failure is logged at ERROR, naming the subject, where
  every other ending in that lane keeps the WARNING it always had. #187 added
  the leaf logs because seven getters logged nothing and an operator never
  saw a degrade happen; moving the conversion to the router had quietly filed
  those degrades among the routine vendor fallbacks, one level down and named
  by method rather than by subject.

  Two consequences worth stating. An optional category's
  ``DATA_UNAVAILABLE`` parenthesis now quotes an untyped failure as
  ``subject: message`` (flattened, capped) rather than a bare class name; the
  ``requests`` messages that quote a URL with the API key in it (#171) stay
  out, being ``OSError``s. And among the vendors' own failures an optional
  chain now names the FIRST met, a library failure included — a missing key
  ahead of a scraper's bug is the standing misconfiguration the operator has
  to fix, and it used to be hidden behind the bug.

  What a getter runs BEFORE it asks the vendor anything — the config reads,
  the ``cache_get.cache_clear`` that stops global news freezing behind a
  report (#111, #200) — used to say "this is not the vendor's library" by
  sitting above the ``with`` block. The router cannot see where in a getter a
  failure came from, so those guards now say it by type: ``wiring_gap`` raises
  ``WiringGapError``, which the untyped lane never converts, so a key a
  deployment did not set still fails the call instead of coming back as a
  vendor's bad day.

  The type covers every guard of that kind a routed getter can reach, not the
  config reads alone — the distinction the router can act on is "ours or the
  vendor's", and a guard that kept its bare ``ValueError`` was one the router
  read as the vendor's library. Alpha Vantage's three "registered as
  supported but has no request / CSV column / description" checks are the
  clearest case: ``technical_indicators`` is not loud, so a drifted registry
  came back as ``Error retrieving rsi values for AAPL: ...`` for the analyst
  to read as its indicator report (#106's shape, and the getter-level test
  could not see it because it never went through the router — a router-level
  one now does). With them: the Alpha Vantage fundamentals and yfinance
  statements look-ahead guards, whose docstrings already said they must fail
  loud; the positional-mask check in the statement filter; the date-refusal
  argument-tag and ``DateKind`` tables; ``classify_crypto_asset``'s and
  ``fetch_each``'s bare-string guards; the Deribit empty-failure-list
  contract and its DVOL series correspondence; and the Farside and SoSoValue
  cache-directory config reads, which had been left unguarded where their
  yfinance counterpart was not — Farside's copy of that reader is gone with
  the guard, importing SoSoValue's rather than keeping the key, the guard's
  wording and which half sits inside it in step by hand. The two global-news
  clamps moved out of the configuration guard into guards named for the
  value they coerce, so an unusable one no longer points an operator at a
  config key the call never read, and yfinance's window is coerced there
  rather than at the arithmetic two hundred lines down, where it was outside
  every guard and came back as the news report while its Alpha Vantage
  sibling raised. ``wiring_gap`` itself now passes through untouched
  everything the router tells apart from an untyped failure — a taxonomy
  verdict, the caller's own indicator mistake, a transport failure, a gap an
  inner block already named — as the lane it replaced did, so a statement
  added to one of those blocks cannot relabel a rate limit as our wiring.

  A core category's chain that met both a wiring gap and some vendor's
  library failing now ends on ours. Before the conversion moved to the
  router only the nine getters carrying a handler could fill the
  library slot, so which chains buried a wiring gap behind a report line
  depended on which vendor happened to be one of the nine; with every vendor
  able to fill it, a missing key met at the first vendor would have come back
  as the second vendor's parser bug for the analyst to read as an answer.
  Ours is the half somebody can fix, so it is raised ahead of the report
  line, whichever was met first. An optional category is unchanged: both
  reach its sentinel, named by whichever was met first.

  Two second copies are gone with it. ``market_data_validator``'s snapshot
  indicator set — the values the analyst is told to treat as the source of
  truth — is now held to the menu it is checked against by a partition test
  and a declared omission (``vwma``), so an indicator added to the menu cannot
  quietly go unverified; the tuple stays hand-ordered, because its order is
  the order the snapshot's table renders in. And ``INDICATOR_MENU`` /
  ``INDICATOR_MENU_OMITS`` / ``indicator_menu()`` moved from
  ``dataflows/utils`` to ``agents/utils/indicator_menu``: the grouping is a
  fact about one prompt, not about the data. The menu text is byte-identical
  and the golden test moved with it; ``INDICATOR_DESCRIPTIONS``, which both
  report lanes share, stays in ``dataflows``.

  Known trade-offs. Items 3 and 4 of the issue — a per-process memory of
  "this vendor already failed in its library for this method", and printing
  one traceback per process rather than per cycle — are not done: both only
  bite a deployment that configures two vendors for one tool AND meets a
  deterministic local bug, which the shipped single-vendor defaults cannot
  produce. They are worth doing when a journal shows the repeat. Three more,
  each a depth this change stopped short of. ``wiring_gap`` and
  ``WiringGapError`` are still hand-placed, so the guarantee holds where
  someone remembered them: a ``get_config()`` that raised ``WiringGapError``
  on a missing key would give every reader in the repo the same ending with
  no block at all — it would reproduce the key half of today's message
  exactly, a ``KeyError``'s own string being already the quoted key, and
  lose only the prologue naming which read it was — and a repo-wide
  rule, rather than a swept list, is what would keep the next guard from
  shipping bare. Inverting the router's default instead — read only known
  library exception types as the library, raise everything else — was
  weighed and declined rather than deferred: the failures the policy exists
  for are builtin types raised from third-party frames (a ``KeyError`` from
  a missing column, a ``ValueError`` from a date parse), so the allowlist
  and the denylist would hold the same types. The only discriminator with
  real information is the frame the exception came from, which re-raises,
  library wrappers and packaging all move. Two guards stay bare
  deliberately: the ``zip(strict=True)`` in the Farside issuer parse and the
  one after the statement filter's length check are each established a few
  lines above their use, so no edit reaches them without touching what
  proves them. ``vwma`` stays offered by the menu and unverified by the
  snapshot — the partition test declares the omission rather than closing it,
  because adding it to the snapshot changes every cycle's input and dropping
  it from the menu changes the prompt; worth doing the day a journal shows
  an analyst citing a vwma value. Loudness is applied when the failure is
  classified rather than when the ending is chosen, so the declaration is
  read at two sites and the tests have to prove they agree. And the subject
  table is a third registry over the same method keys as ``TOOLS_CATEGORIES``
  and ``VENDOR_METHODS``: putting the subject on the tool's existing row
  would make "a new tool has a subject" true by construction rather than by
  a key-set test, and would retire the fallback that exists because a
  positional template can mismatch a call.

- **dataflows: the optional sentinel names the vendor that failed, a missing
  key reads as one fixed phrase, and the remedy leads the vendor's text at
  two boundaries** (issue #203, items 2, 3, 4 and 6; issue #217, items 7
  and 9; follow-ups from PRs #202 and #216). ``DATA_UNAVAILABLE: optional
  <category> could not be retrieved (...)`` now opens its parenthesis with
  the vendor that failed — ``(sosovalue: could not be reached:
  ConnectionError)`` — whichever lane the failure surfaced from, so a
  multi-vendor category's report artifacts say which source failed without
  the journal. A ``VendorNotConfiguredError`` contributes the fixed phrase
  ``vendor not configured`` to that slot instead of its message: the
  message is the operator's remedy — the variable to set, a URL to get a
  key at — which a deployment without the key wrote into every cycle's
  report, and the router's not-configured lane now logs it whole (it named
  the vendor only). At the SoSoValue 401 the ``verify SOSOVALUE_API_KEY``
  remedy now leads the vendor's capped body text, and at the three Deribit
  withheld-chain raises the chain clause leads the DVOL cause, so a reader
  capping the message keeps the fact that is not temporary (the DVOL cause
  is what a cap drops now, by choice). Internally, ``route_to_vendor``'s
  three first-seen slots (``first_outage`` / ``first_rate_limit`` /
  ``first_skip``) are one ranked ``_Unconfirmed`` slot — outage over
  throttle met over latch skip, whatever the chain order, with the order
  pinned — and the four first-seen failure slots keep the vendor that met
  them (the no-data verdict still names only the unconfirmed vendor); a
  structural test pins that no optional category registers a getter from a
  module raising ``UnsupportedIndicatorError``, the fact that makes the
  lane's optional branch a defence. The SoSoValue sweep's two all-failed
  messages now lead with the transport failures counted by flavour —
  ``every request this sweep made (3 of 9) failed (3 unreached, 0 answered
  without data; last: ...)`` — where they quoted only the last one, at a
  tail the router's cap dropped; the unreached flavour is
  ``SoSoValueUnreachedError``, a subclass every handler still catches as
  the parent. Wording changes on the failure path only: no prompt-regime
  key moves. Closed without a change: item 5 of
  #203 (the two leaf tests it named were removed with their handler in
  PR #218), and item 2 of #217 — in the 18 cycles after PR #216's deploy,
  12 waited on the SoSoValue request budget (at most two waits of about a
  minute each per cycle), every cycle completed, and no tool-call time
  limit exists in the code to be stepped on.

- **dataflows: the SoSoValue family's transport lane is one type, the Deribit
  boundary renders through the shared helpers, and an outage stale-served
  past half its cap says so at ERROR** (issue #217, items 1, 3, 4, 5, 6 and
  8; follow-ups from PR #216). ``sosovalue_common._request`` now types its
  own transport failures: a vendor it could not reach — a timeout, a reset,
  an exhausted redirect or retry — leaves as ``SoSoValueUnavailableError``,
  worded by the exception's class and the path, never by a ``requests``
  message (which quotes the request URL); a ``requests`` failure raised
  before any network (a malformed URL or header) leaves as the structural
  ``SoSoValueError``, the verdict the cache lane used to reach on its own.
  The six handlers that caught ``(requests.RequestException,
  VendorUnavailableError)`` — ``fetch_each``, the ETF fund loop, the three
  per-item fetches and the ETF listing handler — catch the one type, and
  the cache lane catches ``VendorError`` alone. The two outage verdicts on
  an answered request (a 2xx/5xx body that is not JSON, a 5xx the envelope
  does not explain) are the shared ``json_body_or_outage`` /
  ``raise_for_http_status`` verdicts re-raised as the family's type with
  the path appended — judged only outside the 4xx range, where every
  verdict is the family's own — and a test pins that their two sentences
  are authored only in ``utils``. ``utils.is_unreached`` now names
  ``requests.TooManyRedirects`` explicitly: the library raises it with the
  last 3xx attached (measured, 2.34), so read off its status a redirect
  loop was "answered HTTP 302" — an answer — for every boundary and the
  router, where the docstring had always said unreached. That verdict now
  holds everywhere: the router counts a redirect loop at FRED or Alpha
  Vantage as the vendor down, and Farside's and Fear & Greed's boundaries
  wrap it as their outage subclass (a WARNING stale serve) rather than the
  structural module type;
  ``generic_failure_words`` asks that predicate before it reads a status,
  the order ``is_vendor_outage`` already had. Deribit's ``_request``
  decodes and judges a 5xx
  through the same helpers — its private transient-fault class is gone,
  and the retry handler catches ``VendorUnavailableError`` beside the
  library's exception — and ``get_options_market_data`` judges the
  both-halves-failed verdict through one ``_aggregate_failure_cls``
  predicate instead of two hand-written ``all(...)`` checks (an empty list
  is refused: ``all`` over nothing would fabricate the throttle verdict).
  The family's
  four "the client likely needs a fix" ERROR lines now end ", or the
  vendor is refusing it", since a WAF's 403 page lands on that structural
  lane by design. ``load_rolling_snapshot`` escalates an outage stale serve
  to one ERROR line (no traceback) once the snapshot's whole-day age (the
  cap's own measure) exceeds half ``max_stale_days`` — the 8th day of the
  14-day cap; judged on age, so a daemon restart resets nothing —
  where an endpoint that had moved behind a gateway page used to stay a
  WARNING for the whole 14 days. Tests: one ``tests/conftest.fake_response``
  replaces the three hand-rolled ``requests.Response`` fakes.

  Known trade-offs, accepted deliberately: the Deribit retry log line and
  the spent-retry message now quote the helper's sentence, so the vendor's
  name appears twice ("Deribit … request failed (Deribit answered HTTP 503
  without data)"), as does SoSoValue's no-cache raise ("SoSoValue BTC
  unavailable and no usable cache exists: SoSoValue could not be reached:
  ConnectionError on /etfs/summary-history"); a throttle that persists past half the cap is not
  escalated, since a 429 is the vendor answering; and the per-item
  handlers' verdict on a pre-network ``requests`` failure moves from the
  transport lane (a warning, counted by the breaker) to the structural one
  (ERROR with a traceback) — the cache lane's existing verdict, on a path
  no validated key or code-built path reaches. Deribit keeps its
  pre-existing order for a 4xx whose body is not JSON (a WAF's 403 page):
  the decode helper judges it first, so it is retried once and leaves as
  the outage type, where SoSoValue's rule reads such a page as an answer;
  the two rules differ on purpose and a test now pins Deribit's. The
  Alpha Vantage suite's own ``_FakeResponse`` (shared by the FRED,
  Polymarket, Farside and routing tests, with a stricter non-``Mock``
  shape) stays a separate double for now.

- **LLM clients: one passthrough loop, and the ``openai`` provider behind a
  custom ``backend_url`` warns about an uncapped run the way a gateway does**
  (issue #212, follow-ups from PR #211; #214 items 5 and 6).
  ``BaseLLMClient`` declares ``_passthrough_kwargs`` and applies it in one
  ``forwarded_kwargs(skip=...)`` helper; the five clients declare their
  allowlist on the class and call it (Anthropic's ``effort`` and OpenAI's
  ``reasoning_effort`` model gates become ``skip``), so a change to forwarding
  semantics is one edit — behaviour unchanged, the forwarding suite is the
  pin. ``is_gateway_provider(provider, base_url=None)`` (registry and lazy
  re-export) answers True for ``openai`` pointed away from api.openai.com by
  the same host test that turns the Responses API off there, and
  ``_get_provider_kwargs`` hands it ``backend_url``: a proxy or router in
  front of OpenAI with no ``max_tokens`` now gets the #177 warning, and the
  default host stays quiet. That host test now also honours the transport's
  own fallback when ``backend_url`` is unset — ``OPENAI_API_BASE``
  (langchain-openai) then ``OPENAI_BASE_URL`` (the openai SDK) — so a proxy
  configured the way most routers document themselves is seen by the
  Responses-API switch and the warning alike, where before both read it as
  native. That flips one observable: with only the env var set, the
  ``openai`` provider now speaks Chat Completions to the proxy instead of
  sending a Responses call the proxy cannot serve — the rule #1024 already
  applies to an explicit ``backend_url``. A base URL ``urlparse`` cannot
  read is refused naming its source (``backend_url`` or the env var) and
  the value. The perp bridge projects the ``engine:`` block onto the
  loader's ``ENGINE_KEYS`` (public now; two modules depend on it) as an
  ``_EngineBlock`` that refuses ``.get`` and reads it by subscript, so a key
  read there that the set lacks is a KeyError in every bridge test rather
  than a silent None; the source-walking AST pin is replaced by a table
  test that feeds every key a distinctive value and asserts each lands.
  The knobs test
  module runs with ``RuntimeWarning`` as an error on catalog model IDs; root
  ``tests/`` reads README and CHANGELOG through one ``repo_text``; the CLI
  spells the Portfolio Manager node from ``tradingagents.node_names``.
  Found while moving that table to catalog IDs: every curated ``openai``
  model is a gpt-5 reasoning model, and langchain-openai nulls
  ``temperature`` on those unless ``reasoning_effort`` is ``none``, so an
  operator's ``TRADINGAGENTS_TEMPERATURE`` vanished with no signal. The
  OpenAI and Azure clients now emit one ``RuntimeWarning`` when a forwarded
  temperature did not survive construction, naming the model and the
  ``openai_reasoning_effort='none'`` remedy — judged on the outcome, not by
  re-deriving the library's rule. ``_get_provider_kwargs`` now forwards
  ``openai_reasoning_effort`` for ``azure`` as well (its client allowlist
  always carried ``reasoning_effort``; the graph never sent it), and the
  interactive CLI's Step 8 asks Azure the same reasoning-effort question
  (its env var honoured), so that remedy is reachable on both providers
  from every entry point. ``BaseLLMClient.forwarded_kwargs`` also
  refuses a string-typed allowlist, which would iterate characters and
  forward nothing.

- **hyperliquid_perp: the live seam guards cover the reconciler's object
  seams, the two remaining injected callables and the three ``*_seconds``
  constructor arguments that become a positive span, and both recovery sites
  build their reconciliation sweep from one factory**
  (issue #224, follow-ups from PR #223). ``common/seam_guard`` gains
  ``require_object_seam``, the object form of the callable guard: the
  reconciler's ``backfiller`` binding (``.backfill()``, ``.lookback``), its
  ``stream`` (the three fill-leg methods) and its ``identity`` monitor
  (``.probe()``, called inside guarded lanes at two sites, plus the
  ``latched`` / ``latched_site`` the post-pass escalation reads) are refused
  through it, with the same template as the callable refusal and a tail
  naming what the stand-in lacks — ``backfiller must be the FillBackfiller
  seam (.backfill(), .lookback), got SimpleNamespace without .backfill()`` —
  instead of the hand-written ``must be a FillBackfiller`` sentence and the
  ``got NoneType`` a missing stream method produced when ``getattr``'s
  default was fed to the callable guard. The object form also refuses the
  CLASS passed where an instance was meant (``got the class LiveWsStream,
  not an instance``): a class answers every member and would fail on the
  first call inside the lane instead; and a call that names no member at
  all is refused as a caller bug rather than honoured as a guard that
  accepts everything. ``common/instants.Seconds`` (``float | Decimal``) is
  the declared shape of every such argument, stated once beside the guard.
  ``refresh_kill_switch`` (both ``FillBackfiller`` and
  ``LiveReconciler``) and ``WsConnectionSupervisor``'s ``connect`` are now
  refused at construction when not callable, like the exchange seams: each
  is called inside a guarded lane, so a mis-wiring surfaced as a failed sweep
  or a "websocket connect failed: ... not callable" warning every tick, never
  as a crash. ``common/instants.seconds_span`` is the one convergence of a
  seconds argument onto a span — the check ``FillBackfiller`` grew for
  ``lookback_seconds`` under issue #169, shared — and ``LiveWsStream``'s
  ``stale_after_seconds`` / ``silent_after_seconds`` and
  ``KillSwitchManager``'s ``max_tick_gap_seconds`` go through it: the
  stream's bare ``<= 0`` accepted ``True`` as one second, NaN as a threshold
  nothing ever exceeds (a run that could never go stale) and an infinity
  outright; the kill switch's accepted ``True`` and NaN (a NaN worst-case
  sum compares under any deadline, so the manager built) and refused an
  infinity with a message about the deadline rather than the number. For the
  kill switch the convergence lives INSIDE ``kill_switch_timing_violation``,
  which returns the refusal as its violation text: the CLI preflight and the
  constructor keep reading one definition, and a ``Decimal`` gap (the shape
  a config number arrives in) reaches the invariant's float arithmetic
  converged rather than dying in it. The refusal
  wording the existing tests pinned (``lookback_seconds must be a number of
  seconds`` / ``must be > 0 and finite``) is unchanged, now under every
  argument's own name. ``live/wiring.build_reconciliation`` builds the
  ``FillBackfiller`` + ``LiveReconciler`` pair both ``live --run-id`` and
  the ``live-smoke`` restart recovery used to assemble by hand: the signed
  client's ``user_fills_by_time`` is read once and handed to both (a bound
  method is a new object per access, which is how issue #169's "guarded on
  one side only" copy came about), and the §18.2 refresh closure exists once.
  The two CLI wiring pins now also assert that identity. Known trade-offs,
  accepted deliberately: ``processor`` stays unguarded (PR #223's decision;
  the test wirings pass ``None``), and so do the ``identity`` monitors the
  kill switch and the protection manager take (outside this change's files);
  ``WsConnectionSupervisor``'s ``reconnect_min_interval_seconds`` (zero is a
  legal value, and no production wiring builds a supervisor yet) and the
  live engine's ``timeout_seconds`` keep their bare comparisons, as does
  ``paper/market_feed``'s own ``_timeout_timedelta`` — none of the three is
  a positive-span argument on a live constructor; ``FillBackfiller`` keeps taking seconds
  rather than a ``timedelta`` until ``lookback_seconds:`` actually reaches
  the YAML (issue #224 item 4, closed with that trigger); and
  ``tests/live/conftest.py`` still imports ``live.fill_backfill`` at
  collection, costing a single-file run of an unrelated live test some tens
  of milliseconds and a full run nothing (issue #224 item 6, not taken).
- **hyperliquid_perp: the payload directory beside a store is derived in one
  place, and ``export --backfill-format-fingerprint`` reads a copy that kept
  that layout without a flag** (issue #221). The three daemons (``paper``,
  ``live``, ``live-smoke``) and the backfill's hint each spelled
  ``<db dir>/payloads/<run_id>`` by hand — four writer sites, one reader
  hint and a test pin — so a rename at one writer would have left the reader
  looking in the old place with nothing red. ``common.store_layout.payload_dir``
  is now the one definition, pinned by a grep over the package's production
  sources. Building on it, the backfill pass no longer stops at the hint when
  a store was copied together with its payload directory: when every recorded
  path is missing (no ``unreadable`` / ``unverified`` — the files are not
  where it looked, rather than wrong) and that directory exists beside the
  store, the pass runs again under it and says so on stderr (a ``note:`` line
  between the two count lines). ``--payload-root`` keeps its meaning and its
  refusals (usage error without the pass, empty string, not a directory) for
  a copy that did not keep the layout; the no-flag hint now names which of
  the two cases it is in. Also: ``python -m contrib.hyperliquid_perp
  --context-only`` no longer imports the ``cli`` package on its way to the
  legacy entry — ``__main__`` makes the legacy-vs-subcommand split itself
  (through ``common.entry_argv.is_legacy_argv``, the one predicate both it
  and ``cli.main`` call) and imports only the side it needs, so both spellings
  of the keyless preview are the lighter lane PR #220 made of ``.main``; and
  the ``cli`` exit-code contract now says that ``2`` also covers argparse's
  own usage errors.

  Known trade-offs, accepted deliberately: the ``position_section_omitted``
  WARNING is a pre-formatted string, so ``LogRecord.args`` no longer carries
  the equity / mark / wallet figures — no handler in the repo reads ``args``
  and the line fires at most once a cycle; a JSON log handler that wanted
  those as fields would need the helper to return ``(fmt, args)`` instead.
  The beside-the-store fallback is a second full backfill pass rather than a
  per-row "try both roots" inside ``persistence/backfill.py``: the layout is
  a ``cli``-level fact and the trust rules per row stay where they are, and
  the double pass only runs on a manual recovery command whose first pass
  found nothing. For the same reason, a store on its own host whose payload
  tree is really gone gets the retry too (the directory beside it IS the
  recorded one), so it sees two identical count lines and the "copy did not
  keep the layout" hint — telling that case apart needs the rows' recorded
  parents, which the report does not carry. And ``cli/__init__`` still
  imports every subcommand module
  at load — the entry-point split works around that cost rather than making
  those imports lazy, because two dozen tests reach the subcommand internals
  through the package.

- **hyperliquid_perp: the post-answer restart window is documented as an
  accepted statistical split, and its paper-lane re-ask is pinned to the
  3-try budget** (issue #206, items 2–4; follow-ups from PR #204). Since PR
  #204 an answer that did not parse to a decision is never stored as
  resumable, so a cycle that hits "invalid answer, then a blocked gate or a
  failed persist, then a restart" ends ``api_failed`` rather than
  ``invalid_output``: live adoption finds no response to resume and fails the
  cycle closed (``error_type`` empty, ``error_message`` saying ``no resumable
  response`` with no ``non-retryable:`` prefix, because the row cannot tell an
  unanswered cycle from an unparseable one), and the paper scheduler
  re-enters the §3.1 ladder — the one place "never re-ask" is relaxed: one
  re-ask per restart, the ladder continuing in-process after a retryable
  failure, never past the three tries — while a restart that finds the third
  try already spent records ``api_failed`` with ``error_type=interrupted`` and
  asks nothing. The split is now written where each side counts: spec §3.1's
  revision box (c), phase2-data §6.2 (both the ``status`` and the
  ``error_type`` row), both validators' cycle-status comments and
  RUNBOOK-live's adoption branch. A new paper test drives three invalid
  answers through three blocked gates with a restart after each, and asserts
  that the first two restarts add exactly one call apiece, that the third try
  is the last, and that the third restart, finding the budget spent, records
  ``interrupted`` without a build or a call.
  ``repository.update_decision_attempt``'s ``pending_raw_response`` keyword
  now says in its docstring that no production caller passes it — it exists
  to refuse a second writer (#181), not to be called. No behaviour, schema or
  agent-visible text changes.
  Known trade-offs, accepted deliberately: in that window the same
  "answered, unparseably" cycle lands in ``api_failed_count`` and extends the
  no-decision streak instead of resetting it (three such windows in a row
  read as a no-decision shortfall, exit 4), and the paper acceptance count
  loses a cycle it would otherwise have admitted. The route that would close
  the split without a new status — stamp an ``error_type`` marker and the
  ``invalid_reason`` on the in-progress row where the store is skipped, and
  have both restart paths rebuild the fail-closed verdict and gate it, so the
  cycle ends ``invalid_output`` with no second call — is production code in
  both lanes' post-answer persist lanes (``decision_attempts`` carries no
  CHECK on ``status`` or ``error_type``, so neither a marker nor a status is
  a migration); it is left unbuilt under the decision to close the refactor
  ledger with this round, and recorded here rather than tracked as an issue.
  Whoever builds it moves spec §3.1 box (c) and the new test together, since
  both pin the one-re-ask-per-restart shape rather than only the cap.
- **hyperliquid_perp: the last three hand-built "must be one of" refusals
  speak the shared vocabulary sentences** (issue #226; follow-ups from PR
  #225). PR #225 gave the four ``schema`` enums a refusal that names the
  vocabulary and the fix; three sites of the same defect class were outside
  its scope. ``persistence.models.Side`` translated the ``ValueError`` at
  its own ``parse`` lookup ("fill side must be 'buy' or 'sell'") while a
  direct ``Side(...)`` fell through to ``Enum``'s "'bid' is not a valid
  Side"; ``live.orders.SubmitOutcomeKind`` never translated at all, so a
  typo'd verdict read "'acknowleged' is not a valid SubmitOutcomeKind". Both
  are now ``VocabEnum`` subclasses (nouns ``fill side`` / ``submit
  outcome``): ``Side("bid")`` and ``Side.parse("bid")`` both say
  ``unsupported fill side 'bid'; choose from ['buy', 'sell']``, and ``parse``
  stays as a pass-through for its twelve callers. Five sites spelled
  ``network must be one of …`` by hand over THREE different tables
  (``LEGAL_NETWORKS``, the SDK client's URL table, the agent-key env-var
  table); all five now refuse through ``check_enum`` over ``LEGAL_NETWORKS``
  — ``common.constants`` is the one owner of the spelling set, the two
  tables keyed by network are pinned equal to it by their own tests, and
  the two YAML loaders keep naming their key (``'network'``,
  ``live.network``) as the ``name``, the way their other refusals do; the
  ``live.network is required`` sentence lists the same sorted set.
  ``check_enum`` accepts a tuple as well as a ``frozenset``, and refuses a
  non-string value without looking it up, so an unhashable YAML value can no
  longer turn a frozenset membership test into a ``TypeError`` outside the
  caller's ``ValueError`` lane. No agent-visible text, schema or config
  semantics change.
  Known trade-offs, accepted deliberately: the four sites that normalise
  case and whitespace before the check now report the normalised spelling
  (``got 'prod'`` for ``"Prod "``, ``got ''`` for a blank) rather than the
  raw one, since the guard takes one value, and that normalisation stays
  written at each site (plus the CLI's two drift comparisons) rather than in
  a shared helper; on Python 3.10 ``Enum.__new__`` attaches its own "'bid' is
  not a valid Side" to the refusal as ``__context__`` (3.11+ does not), so a
  3.10 traceback for ``Side.parse`` shows the old sentence as context where
  the removed ``from None`` used to hide it — the same shape the ``schema``
  enums have had since PR #225, cosmetic only; and ``live/fills.py``'s ``fill
  side must be one of ['A', 'B'] (bid/ask)`` stays hand-built — it is the
  VENUE's side vocabulary on a wire payload, raised as
  ``MalformedResponseError``, not a ``ValueError`` over a local table.
- **dataflows: ``stockstats_utils`` is now ``yfinance_common``** (issue
  #187, item 4; follow-ups from PR #185). Once ``StockstatsUtils`` left
  (Removed below, issue #137), the module computed no indicator at all — that happens in
  ``y_finance._get_stock_stats_bulk`` — and held only yfinance's transport and
  hardening layer: the retry ladder and throttle latch (``yf_retry``,
  ``reset_yf_throttle_latch``, ``YFinanceRateLimitError``), the unhide seam
  (``yf_fetch_unhidden``, ``yf_fetch_statement``), the OHLCV loader with its
  integrity and staleness guards (``load_ohlcv``), and the statement-period
  helpers (``coerce_period_labels``, ``filter_financials_by_date``). Someone
  chasing an indicator bug opened the wrong file. The module is renamed
  after the vendor it serves, at the altitude of ``alpha_vantage_common`` and
  ``sosovalue_common`` (wider than either: Alpha Vantage keeps its OHLCV and
  statement helpers in per-lane modules, while yfinance's getters for those
  lanes share ``y_finance``, so the helpers live here); every symbol keeps
  its name and behaviour. Its log
  records now carry the new module name
  (``tradingagents.dataflows.yfinance_common``). There is no import shim:
  ``tradingagents.dataflows.stockstats_utils`` no longer exists.
- **hyperliquid_perp: every vocabulary enum in ``domains/perp/schema``
  refuses an unknown value by naming the vocabulary** (issue #166,
  follow-ups from PR #165). ``CandleInterval("4H")`` has said
  ``unsupported candle interval '4H'; choose from ['1m', …]`` since PR #165,
  but the three enums beside it — ``MarketRegime``, ``ProfileShape``,
  ``PositionSide`` — still fell through to ``Enum``'s own ``'x' is not a
  valid MarketRegime``, which names neither the vocabulary nor the fix: a
  context built from a recorded row or a hand-written fixture with a
  mis-spelt regime, shape or side was refused without being told what
  would have been accepted, and a reader seeing one enum self-describe and
  three not had to guess whether that was deliberate. All four now inherit
  one base, ``common/enum_guard.VocabEnum`` — a ``str`` enum whose noun is
  a class keyword, ``class ProfileShape(VocabEnum, noun="volume profile
  shape")`` — and the sentence has one owner: ``unsupported <noun> 'X';
  choose from [<members in declaration order>]``. ``CandleInterval``'s
  wording and the tests that pin it are unchanged. Two neighbouring sites
  keep their own sentences: ``check_enum`` (persistence columns and
  accounting fields, ``<name> must be one of [...]``) guards values the
  program itself supplied and is worded as the assertion it is, and the
  config loaders' key-named refusals (``live.mode must be …``,
  ``risk.margin_mode must be …``) carry the YAML key and policy notes the
  enum cannot know. The layering guard's load-time import walk
  (``tests/common/test_layering.py``) now descends into every module-level
  suite the interpreter runs on import — ``try`` handlers, ``if``/``else``,
  ``match`` cases, ``with``, loops and class bodies, all of which cost
  exactly what a bare top-level import costs and were invisible to every
  closure check — deferring only function bodies and skipping only ``if
  TYPE_CHECKING:`` bodies; the real closures do not move (the only such
  blocks in the package are ``TYPE_CHECKING`` guards) and the shapes are
  pinned on a synthetic tree.
- **hyperliquid_perp: the exchange-read seams of the reconciler, the
  venue-identity monitor and the fill backfiller are refused the same way at
  construction** (issue #169, follow-ups from PR #168). The reconciler and
  the venue-identity monitor each carried their
  own copy of the "must be the … seam" refusal, and ``FillBackfiller`` had
  none — yet the live loop hands the SAME ``user_fills_by_time`` object to
  both the reconciler's ``fetch_fills`` and the backfiller's ``fetch``: the
  reconciler's copy refused a payload at boot, while the backfiller's would
  have read the same payload as a failed backfill every sweep. One guard now
  (``common/seam_guard.require_seam``; still ``callable()`` only, no
  signature check), used by all three constructors, so the message has one
  owner: ``<name> must be the <kind> seam (<shape>), got <type>``. The
  reconciler's ``stream`` goes through the same guard method by method
  (``None`` allowed — and it is ``None`` on every production wiring today;
  anything else must answer ``backfill_epoch`` / ``backfill_since`` /
  ``mark_backfill_done``, and the refusal names the missing one).
  ``FillBackfiller`` also converges ``lookback_seconds`` to ``float`` at
  construction, refusing by name what the bare ``> 0`` check could not see:
  a ``Decimal`` or a float NaN / infinity died inside ``timedelta`` with a
  message naming nothing, a ``Decimal`` NaN and a ``str`` died at the
  comparison itself, a ``bool`` was silently accepted as a one-second
  window, and a finite value beyond ``timedelta``'s range still overflowed
  there (a positive one under its microsecond quietly became a zero-width
  window). Two other injected callables
  (``refresh_kill_switch`` on both constructors, ``WsConnectionSupervisor``'s
  ``connect``) were left without a construction-time refusal by this change;
  the "seam guards" entry under Changed (issue #224) closes that.
  ``fill_backfill`` exports
  ``DEFAULT_LOOKBACK: timedelta`` beside ``DEFAULT_LOOKBACK_SECONDS`` (an
  addition; the constructor's signature is unchanged), and the reconciler's
  fallback cross-check window names it as its owner
  (``fill_backfill.DEFAULT_LOOKBACK`` in the whole-hours refusal).
- **hyperliquid_perp: the paper lane's terminal `api_failed` record rides the
  same retry lane as its other post-answer persists, and the two decision
  lanes drive one in-flight state machine** (issue #181, items 1, 2 and 5;
  with the resume seam PR #204 left to it and the ``non-retryable:`` prefix
  from issue #206). Issue #163 gave the §3.1 response store and the audit
  commit an in-process retry, but the ``api_failed`` record itself — the
  write every failed cycle ends on — still propagated when the store was
  locked, so an operator's ``export``/``validate`` landing on it exited the
  paper daemon over the very transient that lane was built for. The verdict
  is now ARMED on the in-flight before the write (the live driver's
  ``pending_fail`` lane): a miss returns ``None`` from ``poll()``, the daemon
  stays up, and the next poll retries only that write — never the §3.1
  ladder, never the AI — under the same ten-poll bound the other two persists
  share (any persist that lands clears the streak). The restart-time
  ``interrupted`` verdict (a spent try counter found on the row) rides the
  same lane, so a store locked at daemon start no longer restarts the daemon
  either. An armed verdict does not
  survive a restart: the row is still ``in_progress`` and the restart
  re-judges it from the row as before (a spent try counter → ``interrupted``,
  a spare one → back onto the ladder). The RUNBOOK's list of what still
  exits the daemon loses that entry; "the one post-answer step given no
  containment at all is ``start_plan``" is now true as written.
  The state both lanes advance a cycle through — the collected answer, the
  settled §3.1 store, the cached ``start_plan`` registration, the armed
  failure, the persist-failure streak — and the ordering rules between them
  (no gate before the store settles, one registration ever, one verdict
  ever) were two hand-copied dataclasses kept in step by comments pointing
  at each other. They are one object now, ``common.inflight.InFlightDecision``,
  generic over each lane's decision and registration types (``common``
  imports nothing above it), with the rules as methods both lanes call at
  the gate; each lane subclasses it for what only it tracks — the paper
  scheduler its persist-failure streak, the live driver its stall-visibility
  stamps. The per-try id scheme (``#in<n>``/``#out<n>``), the resume step
  (re-parse the stored text; on a raise, log it in full first — the row was
  its only durable copy) and the next-cycle anchor after a failed cycle
  moved beside it as ``inflight_ids``, ``parse_stored_response`` and
  ``failed_cycle_next_at``; the terminal ``api_failed`` record itself is one
  repository writer, ``record_api_failed`` (beside ``store_pending_response``),
  so the two lanes' adoption paths and terminal writes run the same code,
  and the ``non-retryable:`` prefix the RUNBOOKs read as a contract is
  spelled once (``non_retryable_message``). The lanes differ only in
  escalation policy, which stays where it was.
  ``PaperScheduler.next_due_at`` no longer reads the store: every ``poll``
  records the answer on its way out (the retry it scheduled, the boundary it
  found still ahead, the next cycle a terminal result anchored, or "poll
  now"), so the loop's sleep sizing costs nothing beyond the poll's own
  reads — two per idle tick instead of four, and in WAL-fallback mode two
  fewer reads serialised against the writer.

- **hyperliquid_perp: `PROMPT_VERSION` lives beside the `prompt_regime:`
  renderer, and the two `position section omitted` WARNINGs share one
  template** (issue #197, items 1–2). The version stamp moves from
  ``cli/_provider.py`` to ``common/prompt_regime.py`` — the module that
  already renders the three segmentation keys and, like the stamp, is
  owned by none of its consumers; ``run_context_only`` (the
  ``python -m contrib.hyperliquid_perp.main --context-only`` entry) no longer
  imports the whole ``cli`` package for one string. ``cli._provider.PROMPT_VERSION`` and
  ``cli.PROMPT_VERSION`` remain as re-exports of the same object (pinned by
  identity), the value ``phase2-target-v5`` and the format digest are
  unchanged, and the bump-discipline test now points at the new home. The
  two causes of a prompt without its ``Position:`` section (issue #161: same
  prompt, same ``context_shape``, no store column) are now logged through
  ``common.prompt_regime.position_section_omitted(reason, detail)`` as
  ``position section omitted (reason=no_books): …`` /
  ``(reason=non_positive_equity): …`` — the ``reason=`` member is the grep
  handle (RUNBOOK §7) instead of two hand-worded English lines; the
  vocabulary is a closed ``Literal`` the way ``backfill.Reason`` is, and no
  shape token or column is added. Not a prompt change: nothing the model sees
  moves, so no ``PROMPT_VERSION`` bump and no segmentation point.
- **dataflows: a vendor library's failure inside a getter no longer ends
  the vendor chain as a report** (issue #187, items 1–3; the #86 decorator).
  The nine yfinance and Alpha Vantage getters that carried a broad ``except``
  rendering ``Error retrieving ...`` prose — a string ``route_to_vendor``
  reads as a successful answer, so the chain stopped at the vendor that had
  just failed and a sibling with its own endpoint (Alpha Vantage's RSI, for
  a local stockstats bug) was never asked; seven of them logged nothing — now
  run their fetch under one handler, ``with utils.library_failure_lane(subject,
  log=logger)``, from where each getter's ``try`` used to start (the handler
  moved to the router in #219, above: which categories end that way is a
  declaration now, not the nine getters that happened to carry one): typed vendor
  failures, the caller's indicator mistake and transport failures pass
  through to their router lanes, and anything else is logged with its
  traceback under the getter's own module and raised as the new
  ``VendorLibraryError`` (``errors.py``). The router routes past it and, only
  when no vendor serves a core category, renders ONE line of report text
  (``Error retrieving {subject}: {message}``, each part flattened and capped
  here — superseding the per-leaf cap the #171 entry below describes)
  — never a raise, and never a sibling's no-data sentinel, whatever the chain
  order, so a missing key, an outage or a "no data" met before or after the
  failing vendor no longer changes the ending; optional categories keep
  their no-data and ``DATA_UNAVAILABLE`` sentinels. The sentence is the
  router's now, so the two vendors serving ``get_indicators`` name the same
  subject (``rsi values for AAPL``; Alpha Vantage's said ``rsi data``), and
  the yfinance news getters' ``Error fetching …`` became ``Error retrieving
  …``. Everything the getters kept outside their ``try`` — the date
  refusals, the config reads, Alpha Vantage's wiring-gap checks, the
  ``cache_clear`` guard of #200 — stays outside the lane and as loud as
  before. On a two-vendor chain a deterministic local bug now costs the
  sibling one request per call — the fallback the chain was configured for.
- **market analyst: the indicator menu in the system prompt is rendered
  from ``utils.INDICATOR_DESCRIPTIONS``** (issue #187, item 6) instead of
  carried as a third verbatim copy of the sentences both report lanes end
  their reports with. ``utils.INDICATOR_MENU`` holds the prompt's grouping
  and ``INDICATOR_MENU_OMITS`` its one declared omission (``mfi``);
  ``indicator_menu()`` renders byte-identically to the literal it replaced,
  pinned by a golden test, so nothing the analyst reads changed. (All three
  moved to ``agents/utils/indicator_menu`` in #219, above; the text and the
  golden test moved with them unchanged.)
- **The interactive CLI never sends an uncapped completion request, and a
  library caller on a gateway provider is warned once** (issue #183; the
  #177 tail). ``cli/main.py`` fills ``DEFAULT_MAX_TOKENS`` (8192 — the perp
  bridge's number; a contrib test pins the two equal) into ``max_tokens``
  when neither the config nor ``TRADINGAGENTS_MAX_TOKENS`` set one, and
  prints the cap and its source before the run (a cap that binds is
  otherwise invisible — the answer just comes back truncated). The
  library default ``DEFAULT_CONFIG["max_tokens"]`` stays ``None`` so
  importing the package changes nobody's requests; instead
  ``TradingAgentsGraph`` emits a ``RuntimeWarning`` (attributed to the
  caller's construction line) when a gateway provider
  (``ProviderSpec.gateway``) is about to run uncapped — some upstreams read a
  missing cap as the model's full context and 400 every call. A programmatic
  non-integral float cap is now rejected by name instead of int()-truncated.
  The five LLM clients now build their passthrough allowlists from one
  ``_COMMON_PASSTHROUGH_KWARGS`` in ``base_client.py`` (``temperature``,
  ``max_tokens``, ``max_retries``, ``callbacks``) plus their own extras, a
  drift-lock test checks ``_ENGINE_KEYS`` against the keys
  ``_build_engine_config`` actually reads, and the ``max_tokens`` /
  ``temperature`` knob tests merge into one parametrized module (issue
  #184).
- **dataflows: a throttle met while a sibling tool call was in flight is no
  longer forgotten, and a spent Alpha Vantage daily quota is remembered for
  an hour** (issue #153; the #137 tail). ``ThrottleLatch`` now records when
  each key was armed, and a call that returns drops only a deadline older
  than the request it sent (a lapsed one), keeping the one a sibling thread
  armed while the request was in flight: the vendor decided the request no
  later than it was sent, so the refusal issued after that is the later
  verdict. Before, the served result cleared it and the next tool call
  re-discovered the same throttle (on yfinance, at the price of a full
  backoff ladder). At the yfinance boundary this is per attempt and dated
  once the un-hide lock is held (``yf_retry`` now holds it around each
  attempt), and the latch is consulted again once the lock is held and
  before each retry — a call that queued behind a sibling's refused attempt,
  or slept through its backoff while a sibling exhausted its ladder, is now
  refused without a request instead of paying the ladder again; the
  exhausted attempt arms before it releases the lock so the queued call
  sees it. A retry that goes out once such a stand-off has lapsed and is
  served drops that lapsed deadline rather than keeping it as in-flight.
  A re-arm never cuts a recorded stand-off short (a burst 429 met while a
  daily quota is spent keeps the quota's deadline). ``VendorRateLimitError``
  gains ``latch_ttl_s`` (default ``None`` = the shared 300s window) so a
  raise can carry its own window: Alpha Vantage's "requests per day"
  notice now raises ``AlphaVantageDailyQuotaError`` with
  ``AV_DAILY_QUOTA_LATCH_TTL_S`` (3600s), where the shared window had the
  router re-probing the spent quota — one refused request and one WARNING
  — every five minutes. The shared window itself is unchanged, and the
  router's WARNING names the window actually applied.
  ``stockstats_utils._UNHIDE_LOCK`` (module now ``yfinance_common``) stays
  a whole-fetch lock; the
  measurement that decided it (about a second per decision cycle, #137) is
  in its comment.

- **sosovalue_common: a process-wide per-minute request budget on the
  shared key** (issue #189). The three SoSoValue modules refresh 10
  (macro), ~15 (ETF) and 16 (treasuries) requests at a time against one
  20 req/min key, and only their cache TTLs kept them apart; under the paper
  daemon's 4h cycle the 5h and 6h TTLs expire on the same cycle, and since
  the 2026-09-02 cutover every cycle ended with treasuries never building a
  cache and ETF flows stale-served behind a 429. ``_request`` now records
  every send in a sliding 60s window and, when the next send would be the
  twenty-first inside it, sleeps until the oldest ages out (inside the tool
  call, at most one window plus 2s of slack, logged at INFO); a 429 parks
  the budget for a full window so the next module's sweep in the same
  analyst turn waits instead of burning its own quota. The key check still
  runs first, so the unset-key emergency switch is never delayed. The ETF
  fund loop now drains on a 429 like the family's ``fetch_each`` (the rest
  of the listing goes to ``funds_failed``, retried on the short TTL): its
  PR #19 per-fund retry predates both the drain and the budget, and with a
  park in place it would have cost a full window per remaining fund on a
  persistently throttled key — minutes inside one analyst tool call. The
  budget is per process and spends the whole plan limit, so a second
  process on the same key (a CLI run on the box while the daemon is up)
  will 429 and park both. Tests get a fresh budget per test and a sleep
  that fails loudly.

- **hyperliquid_perp: ``--context-only`` prints its segmentation bucket as
  one ``prompt_regime:`` line** (issue #163) — ``prompt_version``,
  ``context_shape`` and ``format_fingerprint`` together, in the grammar the
  daemon logs and ``validate`` prints — instead of the separate
  ``context_shape: …`` / ``format_fingerprint: …`` lines. Same values, one
  grep handle; the lane still carries no ``|position`` token (RUNBOOK §4).
  The two causes of a missing ``Position:`` section (no books yet vs
  non-positive equity) remain distinguishable only by their WARNING wording,
  now pinned by test and documented as the accepted state (issue #161).

- **data_vendors: the SoSoValue economic-calendar and BTC-treasuries
  categories are cut over to enabled** — ``economic_calendar`` and
  ``btc_treasuries`` default to ``"sosovalue"`` instead of ``"none"``
  (cutover dated 2026-09-02; both shipped OFF pending exactly this deliberate
  flip, mirroring ``options_data``'s 2026-08-12 cutover). A default-config
  run now binds ``get_economic_calendar`` on both asset paths and
  ``get_btc_treasuries`` behind the crypto gate; with ``SOSOVALUE_API_KEY``
  unset both degrade to the ``DATA_UNAVAILABLE`` sentinel. The perp engine's
  config overlay does not pipe ``data_vendors`` through, so the first
  deployment carrying this commit changes the analyst input surface and is
  the dated segmentation point; switching either category back off is a code
  change (``"none"``), not a YAML edit.

- **hyperliquid_perp: one implementation of the venue's epoch-millisecond
  time form** (issue #157). ``common.instants`` gains ``epoch_ms`` /
  ``from_epoch_ms`` / ``delta_ms`` — integer arithmetic on ``timedelta``,
  exact by construction, round-trip pinned across every magnitude
  ``datetime`` holds — and the eleven call sites that each converted on their
  own (the market-data window ends, the l2Book and ``clearinghouseState``
  clocks, the kill switch's ``scheduleCancel`` deadline, the fill parser,
  the fill backfiller's and the reconciler's ``userFillsByTime`` windows, the
  agent-authorization expiry, the audit record's ``timestamp_ms``, the
  context's ``as_of``, the funding-history hour bucket) now call them; most
  had gone through a float (``int(dt.timestamp() * 1000)`` /
  ``fromtimestamp(ms / 1000)``), whose exactness at 2026 magnitudes was an
  accident of float formatting, not a property of the code. Values are
  byte-identical on every path a test pins. ``epoch_ms`` refuses a naive
  instant by a REQUIRED caller name (``what=``); at the two sites that had
  no guard of their own (the reconciler's cross-check window, the context's
  no-candle ``as_of``) a naive clock now raises where the float route read
  it as host-local time — unreachable in production, where every clock is
  aware UTC, but a refusal rather than a wrong window if that ever changes.
  Also recorded, not changed: the ``ExchangeMarketData`` port documents the
  whole read surface rather than one consumer's needs, and the live lane's
  ``Position:`` costs reuse the paper fill model's assumptions by the
  2026-08-31 decision (issue #161; ``PositionPricing`` is the seam a future
  ``live.assumed_costs`` goes through).

### Removed

- **dataflows: ``y_finance.get_stockstats_indicator`` and
  ``stockstats_utils.StockstatsUtils``** (issue #137). The per-date getter
  existed only to serve the windowed getter's per-day fallback loop (removed
  under Fixed below), and the class existed only to serve that getter; no
  other caller remained in the repo. ``get_stock_stats_indicators_window``
  is unchanged as the one yfinance indicator entry point.

### Fixed

- **The "no home to expand against" refusal is now tested on POSIX too (#275)**.
  `test_a_home_that_cannot_be_resolved_costs_the_section_not_the_cycle` emptied
  `HOME`/`USERPROFILE` and expected `Path.expanduser` to raise `RuntimeError`.
  That is the Windows story: POSIX `expanduser` falls back to the passwd
  database, so on Linux `~/signal.json` expanded to a real path and the test
  passed through the *file-not-found* arm instead — green against a mutant that
  drops `RuntimeError` from the reader's `except`, i.e. no discrimination at all
  on the host the daemon actually runs on. The test now also makes the passwd
  lookup fail (`~someuser` for a user not in passwd, which is what the comment
  always claimed to cover) on platforms that have one. Found by the paper
  deploy's own test gate, which is where these tests first meet Linux —
  `contrib/` tests do not run in PR CI.

- **`live --loop` no longer cancels its own SL/TP when the engine cannot be
  built over a live position (#268)**. `_run_live_loop` constructs the
  decision provider after the §19.1 verdict passes, and that construction
  runs the bridge's startup gates — so a bad env knob (`TRADINGAGENTS_MAX_TOKENS`
  since PR #179, `TRADINGAGENTS_LLM_MAX_RETRIES` since #267, now
  `TRADINGAGENTS_TEMPERATURE`) or a failed engine import raised an
  `EngineConfigError` there with nothing to catch it. The refusal crossed the
  loop into `_cmd_live`'s generic handler with a PASSING verdict already
  recorded, so the §18.2 shutdown sweep ran with `keep_protective=False` and
  cancelled every bot-owned order, the resting SL/TP included; under
  `Restart=` the next start met the same refusal — a crash-loop with the
  position naked throughout. Before the gates existed the same bad value
  failed each decision inside `build_graph`, contained by the driver, with
  SL/TP standing: on the live lane the startup gates had made things worse.
  Now the loop follows the `paper` command's rule at the same site. Over live
  work (the engine's own `has_active_work`: a position, an active leg or a
  pending flip) it does NOT exit: it logs and prints the cause, and runs in
  protection-only mode — tick-only (the kill-switch refresh, reconciliation
  and SL/TP repair all live in the tick), no decision pump, no decision
  stack built, no safe mode entered by the refusal itself (nothing failed;
  the environment is wrong — a settle-check read that keeps failing on a
  locked store still latches recoverable safe mode like any tick fault, so
  the condition stays visible to `safe-mode --status` and `validate`), the
  startup line saying `in protection-only mode`, and a stranded
  in-progress attempt left for the next healthy restart to adopt. Once the
  position closes the loop ends itself (`nothing left to protect`) and the
  command exits 1, the paper loop's settle-exit code, so a supervisor's
  restart meets the flat-book refusal rather than a zombie holding the lease;
  a Ctrl-C / SIGTERM stop in protection-only exits 4 (executed, not clean —
  the same code as a stop in safe mode; never 0 for a run whose cycles
  never ran), the cause in the exit line, and the §18.2 sweep treats the
  run as unclean: the resting SL/TP are left standing (reduce-only) for the
  fixed restart to adopt, since stripping them on the operator's way to
  fixing `.env` would be the very hole the mode closes. Either ending
  prints its cause before the exit-code dispatch, so an unclean sweep can
  outrank the code (4) but not hide the cause. Over a FLAT book the refusal
  propagates out and `_cmd_live` names it (`error: config key ...`), exit 1,
  instead of `startup recovery failed`. SETUP and RUNBOOK-live §4 describe
  the lane; the `paper`-only wording in the #266 entry below is thereby
  lifted. The two lanes share one policy and one wording, hoisted from
  `cli/paper.py` into `cli/_common.py` and parameterised by the lane's
  phrases: the "anything to guard?" decision (`holds_live_work`, which
  treats an unreadable book — a locked store — as live work, unknown ≠ flat;
  paper's keyless restart now makes the same call), the protection-only
  banner, the settle-exit line (paper's now names the cause too), and the
  stranded-attempt note, whose lookup is best-effort (a store holding two
  in-progress rows makes it raise by design; over a live position that
  raise must not end the start). A raise from the live loop's settle check
  is contained under its own phase marker, not filed against the tick
  (#238). The protection-only cause line is printed at the top of the
  shutdown `finally`, ahead of the sweep's WARNINGs and any unclean-sweep
  line.

  Two wider closures from the same review. First, the §18.2 sweep keyed
  "clean" off the BOOT verdict alone, so ANY raise out of the loop after a
  pass — a REST read in loop construction, a store read, an import — took
  the same route: generic exit 1, SL/TP cancelled. The sweep now also asks
  whether the loop RETURNED; a raise keeps the resting SL/TP standing (the
  existing unclean-exit rule) and the warning names the cause (`the live
  loop raised instead of returning`; the flat-book refusal, already printed
  by name, is noted as `the engine could not be built (see the error
  above)` instead). Second, `default_config` applies the
  whole TRADINGAGENTS_* env overlay at import and refuses an uncoercible
  value (`TRADINGAGENTS_MAX_DEBATE_ROUNDS=abc`, `..._CHECKPOINT_ENABLED=treu`)
  with a bare `ValueError`, which the bridge's import guard let through
  untyped — past both lanes' `except EngineConfigError`. The guard now wraps
  every import-time `ValueError` as an `EngineConfigError` (over a live
  position the alternative is the crash-loop the lane prevents), calling
  it an environment override only when it carries the overlay's own
  `Invalid value for TRADINGAGENTS_` prefix and reporting any other as what
  it is — so every row of the overlay table gets the protection-only /
  named-exit treatment, not just the three knobs gated by value below.

  Not taken: refusing the bad knob at `_cmd_live`'s front gate (before the
  lease, arming and recovery), which is how a missing `OPENROUTER_API_KEY`
  is handled on this lane. A front-gate refusal never re-covers the
  position: a deliberate stop's sweep has already cancelled the SL/TP, and
  the refusal would leave them off until the environment is fixed —
  protection-only runs the §19.1 recovery and the tick's SL/TP repair
  first. The missing-key front gate keeps its (older) policy; it is the
  remaining case on the live lane where an operator-fixable startup fault
  is refused without re-covering the position.

- **`TRADINGAGENTS_TEMPERATURE` is gated at perp-bridge startup, and the
  three cross-provider LLM knobs are validated by one call (#269)**. The
  sampling temperature was the last env knob on the unchecked path the cap
  (#177) and the retry budget (#266) had been taken off: `default_config`
  overlays the env string onto a `None` default untouched, and the first
  thing to look at it was `float()` inside `_get_provider_kwargs`, in
  `build_graph`, once per cycle — so `TRADINGAGENTS_TEMPERATURE=abc` on the
  host started the daemon and then failed every decision cycle as an
  unclassified `api_failed`, the position on SL/TP alone, until someone read
  the log. `default_config` now carries `_coerce_temperature` (a finite,
  non-negative number, returned as `float`: `0`, `"0.0"`, `"0.2"` and a
  `Decimal` are accepted; `abc`, blank-but-set, `nan`, `±inf`, a negative
  and a bool are refused by name — there is no upper bound, since the
  ceiling is per provider and a value above it is that provider's own named
  400 — a CLASSIFIED `api_failed`, not the shape this gate exists for) and
  `validate_llm_knobs(config)`, the family's one entry point: it
  applies each knob's validator to whatever is set and returns the coerced
  values under their config keys. The graph's `_get_provider_kwargs` forwards
  what it returns (renaming for the wire — `max_retries`, Gemini's
  `max_output_tokens` — stays the graph's job), and `_build_engine_config`
  gates the whole family through the same call at daemon startup — after
  the cap is resolved, so the resolver's precedence still holds (a YAML cap
  shadows the env one, junk included; the env cap is refused under its own
  name only when it would apply) and the resolved int passes the family
  validator unchanged; `int_from_yaml` gained the platform-range bound the
  graph's integer validator applies, for every YAML integer key (a YAML cap
  past `sys.maxsize` used to load fine and fail per cycle) — writing
  the coerced values back so the graph forwards a number, not the env
  string, with an `engine sampling temperature:` log line beside the cap and
  retry-budget lines. A junk temperature is now an `EngineConfigError` at
  startup — protection-only over a live position, a named exit 1 flat, on
  both the `paper` and (with the entry above) the `live` lane — and a
  fourth cross-provider knob is one row in `_LLM_KNOB_VALIDATORS`, not a new
  bridge gate and a new graph branch. The bridge's import now names
  `validate_llm_knobs`, so a stale `tradingagents` predating this change is
  refused at import by that name.

- **The perp bridge gates `TRADINGAGENTS_LLM_MAX_RETRIES` at startup, as it
  already gated `TRADINGAGENTS_MAX_TOKENS` (#266)**. The retry budget rides
  `DEFAULT_CONFIG` the same unchecked way as the cap (coerced against a
  `None` default, so any string rides through), and a junk value (`abc`,
  `2.7`, a YAML-style typo) had the cap's pre-#177 failure shape: the daemon
  started, and every decision cycle then raised inside `build_graph` outside
  the retry classification — an unclassified `api_failed`, the position held
  on SL/TP alone, until someone read the log. `_build_engine_config` now
  validates the value with the engine's own `_coerce_max_retries` (one policy
  for the family, #264 — not a fourth copy), refuses with an
  `EngineConfigError` naming the config key and the env var, and writes the
  int it yields into `engine_config` so the graph forwards a number, not the
  env string; `"0"` (retries off, #1091) is accepted and reaches the graph as
  `0`, and unset stays unset (each provider's own SDK default — there is no
  perp default for the budget).
  Same lane as the cap in the `paper` command: a refusal over a live position
  degrades to protection-only, an empty book or a fresh `--create` is a named
  exit 1, and the startup log has one `engine LLM retry budget:` line beside
  the completion-cap line. (The live lane's missing `EngineConfigError`
  handler and the unguarded `TRADINGAGENTS_TEMPERATURE` — both noted at the
  time — are the two entries above this one.)

  To keep that a one-line import for the bridge, the three integer-knob
  validators (`_coerce_config_int`, `_coerce_max_retries`,
  `_coerce_max_tokens`) moved verbatim from `tradingagents/graph/trading_graph.py`
  to `tradingagents/default_config.py`, beside the `_ENV_OVERRIDES` rows they
  validate: they depend on nothing but `sys.maxsize`, and importing them
  through the graph module would have pulled the whole engine tree
  (langgraph, every agent and LLM client; 2.3 s cold against 0.15 s) into
  provider construction. `trading_graph` imports them from there, so the
  names upstream's tests import from it still resolve; a test pins that
  `default_config` loads them without any `tradingagents.graph` module.

- **One validation policy for the integer LLM knobs; `max_retries` verified to
  reach Bedrock (#263, #264)**. `_coerce_max_retries` `int()`-truncated a
  programmatic `llm_max_retries=2.7` to 2 while `_coerce_max_tokens`, twenty
  lines away, refused `4096.7`; the retry validator also lacked the cap's
  `sys.maxsize` range check, so `Decimal("1E999999999")` hung it. Both now
  call one `_coerce_config_int(value, key=, env=, minimum=, bound=)`
  (`max_tokens` minimum 1, `llm_max_retries` minimum 0), keeping the bool /
  fractional / range guards; the upstream-facing names stay as one-line
  wrappers so upstream's tests keep importing them. The refusal message names
  the config key and the env var for both knobs now. Two holes the shared
  validator also closes: `Decimal("NaN")` leaked a raw
  `decimal.InvalidOperation` from the range comparison (the except now
  covers `ArithmeticError`), and an env STRING beyond `sys.maxsize` skipped
  the range check a programmatic numeric got (strings are bounded after
  parsing). Either sign and either type now gets the same refusal, "within
  the platform integer range", and that bound is NEW for the retry knob:
  `llm_max_retries=2**70` used to be forwarded as-is.

  The cap's "absurd Decimal exponent" test ran the probe in a thread with a
  join deadline and claimed a regression would fail rather than hang; it
  hangs, because `int()` on that Decimal never releases the GIL (measured
  with the range check removed). The retry knob had no such test at all. One
  child interpreter now covers both knobs, both exponent signs, under a
  process deadline (`tests/conftest.run_child_under_deadline`).

  #263 suspected langchain-aws's `ChatBedrockConverse` silently dropped the
  forwarded `max_retries` (no field, `extra="ignore"`). Checked by hand at
  the pin floor (1.5.0 wheel) and at 1.7.6: the field exists, folds into the
  botocore `Config` both boto clients are built with, and the model config is
  `extra="forbid"`, so an unknown kwarg would raise rather than vanish. Not
  reproduced, no code change; the issue closes on that finding. A test now
  pins the knob through the real class and the real boto client
  (`total_max_attempts` 9 for `max_retries=8`) at whatever langchain-aws
  the dev extra resolves to (skipped where the extra is absent), and
  `bedrock` joins the forwarding parametrization. The `BedrockClient` comment claiming
  the class takes no `timeout` was false and is corrected.

- **The instrument identity reached every analyst's SYSTEM prompt unflattened**
  (issue #233, closing it). The three batches before this one closed what
  GETTERS return. This is the same payload one level up: the identity resolver
  reads ``longName`` (or ``shortName``), ``sector``, ``industry`` and
  ``exchange`` from yfinance's free-text ``info``, and
  ``build_instrument_context`` interpolates them into the string every analyst
  and both managers receive as their system message — the part of the prompt
  the model is told to treat as its instructions rather than as data a tool
  returned. A company name carrying a line break and "## " opened a heading
  there, with no length bound, and the only guard was a ``.strip()``.

  The guard is ``sanitize_untrusted`` inside ``_clean_identity_value``, and it
  runs BEFORE the placeholder check — which closes a smaller hole on the way:
  a name spelled "_none_" used to survive as a company, because the strip left
  the underscores on and the check only knew the bare spellings.

  The RENDER reads through that guard rather than around it. Putting it only
  where the resolver fills the dict would have made "every identity value is
  flattened" a fact about today's single caller: ``build_instrument_context``
  is exported and takes any ``Mapping``, and it carried a ``name`` fallback key
  nothing in the repo produced and nothing cleaned. That key is gone, and each
  field is now flattened as it is rendered, so the property holds for any
  caller and any key. A clean value comes through unchanged apart from
  whitespace runs and markdown markers — "Grupo #1 S.A." renders as "Grupo 1
  S.A.".

- **The two sources anyone can post to reached the prompt unflattened, and the
  Alpha Vantage indicator values reached it unchecked** (issue #233, third and
  last batch). The first two batches closed the routed getters. These sources
  are not routed: the sentiment analyst fetches StockTwits and Reddit itself
  and pastes both blocks into its OWN system message, beside the "## Data
  sources" headings that message writes for itself. So the payload lands in
  the highest-privilege text of the run — and unlike a vendor's error string,
  it is authored by whoever chose to post about the ticker, which is anyone.

  What was renderable there. A Reddit post title had no length bound AT ALL
  and only had its line breaks replaced, so one post could open a heading or
  bury the block under its own bulk. The selftext excerpt below it was capped
  at 240 characters, so it could do the first of those but not the second. A
  StockTwits body had its line breaks replaced and nothing else, while the
  posting time and the handle beside it were interpolated raw. All five now
  take ``sanitize_untrusted``, and a handle or title with nothing left after
  flattening is NAMED — "[unknown user]", "[title unavailable]" — rather than
  rendered as a bare "@" or a blank the reader would take for a real post.
  The sentences that quote the requested ticker back take ``echo_argument`` —
  three on each source, bar the one below. Both spellings in StockTwits'
  MISMATCH answer take ``quote_argument`` instead, the vendor's echo included,
  and the vendor's takes that argument guard for the guard's own reason: the whole content of that sentence is that the two
  spellings differ, and flattening with the default edges renders "AAPL#" as
  "AAPL" and "##" as nothing at all — turning the sentence into a
  self-contradiction the model reads as our bug, while the vendor is in fact
  serving another instrument. Both spellings are named inside repr's quotes.

  The posting time is read TWICE — once to render it, once to decide whether
  the stream has stalled — and those had to become one value. Flattening alone
  would have printed "2026-09-1 0T.." where the freshness check had already
  skipped the message, so a stamp whose first ten characters are not a date
  now renders the existing "[time unknown]" marker and is excluded from the
  freshness decision, and the day that decision names is a prefix of a stamp
  some message actually shows. The slot is capped at a timestamp's own size
  rather than the shared 200: the check reads ten characters, so the rest of a
  shared-cap slot would be an author's to write in the one field every reader
  takes for machine-generated. A stamp that was present and could not be read
  is logged — that line used to come from the freshness helper, which no
  longer sees these values, and without it a vendor-side format change would
  turn every future disclosure off invisibly.

  The Alpha Vantage indicator values take the rule the previous batch arrived
  at for the same kind of cell: a value the report presents as a NUMBER is
  judged on its raw spelling AND its rendered one, because flattening "4.1|"
  into "4.1" turns a reading the analyst would have questioned into one the
  vendor never sent. Rows that fail are dropped and DISCLOSED — where before a
  row with an unreadable date vanished with no trace — under two counts rather
  than one, because this request sends no ``outputsize`` and the CSV is the
  vendor's whole history: a row whose VALUE cannot be read is one the window
  lost, while a row nothing can DATE cannot be placed in the window at all, and
  counting the two together would let one corrupt row from years back claim a
  window that lost nothing. So only the count of rows THIS WINDOW lost reaches
  the report; the history-scoped one is logged for the operator, and is named
  to the agent only where there is no answer at all — there it is the
  explanation — worded so it cannot be read as a claim about the window.
  ``is_finite_number`` now has one definition in
  ``dataflows.utils`` because ``fred`` and this getter ask the same question of
  the same kind of value; the ``_is_finite_number`` helpers in ``deribit`` /
  ``farside`` / ``sosovalue_common`` ask a different one (they also reject
  ``bool``, for values about to be arithmetic) and stay where they are.

  The indicator heading takes ``echo_argument`` on BOTH vendors of that one
  routed tool. Each is bounded today by its own menu check, so neither is a
  live break; guarding one alone is what would have been wrong, since two
  vendors of one tool must not end alike on a clean spelling and differently
  on a hostile one (#219).

  Known trade-offs. The truncation marker on the excerpt fields changed from
  "…" to the shared helper's "...", and a body or excerpt made only of markup
  now renders empty where it used to render the markup. A posting time
  this module cannot read as a date is no longer shown at all, so a vendor
  that switched to another timestamp format would read as missing rather than
  as odd. And the opt-in Reddit JSON path — WAF-blocked, unreachable by
  default since #862 — still formats its score and comment counts without a
  type guard; the RSS path this ships against sets both to ``None``.

- **The macro and ETF vendors' fields reached the prompt able to forge a table
  ROW** (issue #233, second batch). The first batch closed the router's
  sentinel and the yfinance family; these six modules render into a shape the
  first batch did not have to reason about. ``fred`` and ``fear_greed`` print
  their series as "|"-separated rows, so an unflattened cell is not merely a
  line that reads oddly: one "|" forges a COLUMN, one line break forges a whole
  ROW — an observation the model cannot tell from a real one, in a report whose
  whole purpose is to be read as data. Same two subjects and two helpers as the
  first batch, and the same rule about which value gets asked about.

  ``fred`` is the file worth quoting. It already imported both helpers and
  already echoed the series id it REJECTED — and interpolated the accepted one
  raw into a ``##`` heading two screens further down, along with FRED's own
  title, units and frequency, and into a series-not-found sentence it RETURNS
  (so ``failure_account`` never sees it) inside quotes of its own writing.

  Its observation cells are the sharper half, and flattening alone was the
  wrong answer for them. ``date`` and ``value`` are RAW vendor strings that
  nothing coerces on the way in, and they render three times over — the table,
  the Latest/Change summary (which uses "|" as its own separator), and the
  arithmetic that reads them. Flatten and ``"4.1|"`` becomes ``"4.1"``: a value
  that used to fail ``float()`` and degrade the summary VISIBLY would instead
  parse and drive a computed macro delta, with nothing in the report to say it
  had been altered; ``"nan|"`` and ``"inf#"`` are worse, being floats that
  poison the delta and its percentage. ``"2026-06-0#1"`` becomes
  ``"2026-06-0 1"``, which ``data_lag_note`` cannot read — so the freshness
  disclosure silently disappears and the report reads as MORE trustworthy for
  being corrupt. Sanitising had turned a loud failure into a quiet wrong
  answer. So a row is now ADMITTED on the shape of its raw value — a finite
  number, and a date the shared ISO normaliser recognises — and a row that is
  neither is dropped and DISCLOSED, with the no-rows sentence naming that case
  rather than blaming the series' cadence. The flattening that remains is a
  second line of defence. BOTH spellings are asked — the raw one so flattening
  cannot repair a value into a number, the RENDERED one so a value only the raw
  form parses (a JSON ``true``, or a number the cap cut) cannot reach the table
  and then fail the summary's ``float()`` in silence — which is what makes
  "the value judged and the value shown are one value" true here rather than
  nearly true. It is the answer ``fear_greed`` already gave its own rows, which
  coerce and raise rather than print whatever arrived. Only ``"."`` counts as
  FRED's own missing-observation encoding: an absent key or an empty string was
  being waved through beside it, so a response whose every row was malformed
  still advised the reader to widen ``look_back_days``.

  A field with nothing left to show is NAMED where it is a subject and OMITTED
  where it is a label, the rule the first batch arrived at. An unrenderable
  ``title`` takes a marker rather than borrowing the series id, which would
  read as a series FRED titled after itself; a ``- Units: `` with nothing after
  it is not a fact and simply does not appear; and ``fear_greed``'s
  classification is named rather than leaving the Latest line on a bare
  em-dash and the table row with an empty cell.

  ``fear_greed``'s table looks identical and is not. Only
  ``value_classification`` is guarded there, because ``date`` and ``value``
  stopped being vendor text before they reached the row: one was derived from
  an int timestamp through ``strftime`` and the other went through ``int()``.
  Guarding them would have cost nothing and taught the next reader the wrong
  rule — that a table cell is dangerous by virtue of being a cell rather than
  by virtue of what reaches it.

  The four crypto vendors echo one caller ARGUMENT, ``asset``, into a ``##``
  heading, an emphasis caveat and a no-signal sentence. ``deribit`` and
  ``sosovalue_treasuries`` already flattened it — with the VENDOR default,
  which strips an edge marker off a value that is the caller's own, so ``_SOL``
  came back as ``SOL`` inside a sentence saying we serve no signal for it;
  ``farside`` and ``sosovalue`` did not flatten it at all. All four now take
  ``echo_argument``, and all four flatten BEFORE classification so the spelling
  decided on and the spelling printed cannot disagree — the failure deribit's
  own comment already recorded. Every site that names the asset inside quotes
  now takes ``quote_argument`` and drops the literal quotes it used to write:
  a value carrying the quote character closed that span early, and the prose
  after it read to the model as the tool's own words rather than as the
  caller's argument. A clean symbol renders byte for byte as before, ``'SOL'``.

  Flattening before classification widens what ``farside`` and ``sosovalue``
  will answer, the two that used to classify the raw string: ``BTC|`` reached
  the no-signal sentence and now serves a real BTC report. That is the intended
  consequence of one string being both decided on and rendered — but it also
  means a non-string argument would have been ``str``'d into a symbol and
  answered about, so ``b"BTC"`` came back as a confident "there is no ETF flow
  signal for ``b'BTC'``" to a model that had asked about BTC. Both modules now
  carry the guard ``deribit`` and the treasuries module already placed ahead of
  their own echo — including its scope, which is TRUTHY non-strings only. A
  falsy argument keeps the no-signal sentence rather than being swallowed into
  an error, which is deribit's standing decision and pinned by a test there;
  the exemption is not that a falsy value cannot be mistaken for a symbol
  (``b""`` renders as ``b''``) but that widening it would change behaviour
  three modules already shipped, which is not this batch's call to make.

  ``farside`` was guarding the caller's argument while rendering the vendor's
  own field raw, in the same report — the shape ``fred``'s comment complains
  about, one file over. Its issuer labels come from Farside's HTML header
  through a bare ``.strip()``, land in ``**Latest-day leaders:**``, and are
  written to the rolling cache, so a bad one replays on every refresh. A label
  is now judged by its SHAPE rather than flattened: a cell carrying
  ``IBIT ## Foo`` is not an issuer name that happens to need cleaning, it is a
  column the parser could not read, and the ``unnamed col N`` placeholder plus
  ``issuers_named=False`` — both already built, both already disclosed — say
  exactly that.

- **Symbols, tickers and yfinance's own text reached the prompt able to forge
  report structure** (issue #233, first batch). PR #202 bounded the vendor's
  share of the router's two sentinel slots, and PR #232 closed the sites it
  touched; the getters that assemble their own report text were left for this
  issue, and this is the first of three passes through it. Two subjects, two
  helpers, and the difference is the point: an ARGUMENT a getter quotes back is
  the model's own text re-entering text it reads, so it takes
  ``utils.echo_argument`` — or ``utils.quote_argument`` where the sentence puts
  it inside quotes of its own; a VENDOR FIELD is somebody else's prose about to
  be rendered into a report the analyst is told to trust, and takes
  ``sanitize_untrusted`` with its default edges. A clean value still reads byte
  for byte at every site, whitespace runs excepted.

  What was open. The router's ``NO_DATA_AVAILABLE`` sentinel — the answer
  EVERY core tool can end at — named the caller's symbol raw twenty lines below
  the ``detail`` slot it had been flattening since #202. yfinance's news report
  rendered the article title as ``### {title}`` at the START of its line, with
  no bound and no flattening, from a field whoever filed the story wrote: the
  most exploitable position in the repo, and one every cycle exposes. The
  summary, the publisher and the link sat in the same block, and the whole set
  again in the global-news loop. The four ``# `` headings of the OHLCV,
  statement, fundamentals and insider reports named the symbol; the statement
  heading also named ``freq``, which is read for one spelling and otherwise
  echoed as given. ``get_fundamentals`` rendered ``info``'s ``longName``,
  ``sector`` and ``industry`` — free-form vendor JSON — one per line.

  Where the guard went. The four news fields are flattened in
  ``_extract_article_data``, the one place both article shapes are read, so the
  two rendering loops cannot drift apart and the window filter and title
  de-duplication agree with what is actually rendered. ``info``'s values are
  flattened as a whole list rather than the three prose ones: a number goes
  through ``str`` byte for byte, so covering all 28 costs nothing and leaves no
  field whose safety rests on the vendor sending the type we expected.
  ``symbol_utils.normalize_symbol`` was NOT the place, though the issue
  proposed it: its return value also reaches ``yf.Ticker``, the OHLCV cache
  filename through ``safe_ticker_component``, ``classify_crypto_asset``'s
  membership test and the CLI's stored ticker, and it would make
  ``safe_ticker_component``'s refusal quote a mangled spelling back at the
  operator — the very thing ``keep_edges`` exists to prevent. It would also
  have closed only five of the twelve symbol slots, since the raw argument in
  the same sentence is not something that boundary can reach.

  Two sentences are guarded on BOTH vendors here rather than one now and one in
  the next pass: ``No news found for ...`` and ``No insider transactions
  reported for symbol ...`` exist verbatim in yfinance and in Alpha Vantage,
  and guarding one side would have left the two vendors of one routed tool
  ending alike on a clean spelling and differently on a hostile one (#219).
  Each is now ONE definition in ``utils`` (``no_news_in_window``,
  ``no_insider_transactions``) rather than two literals under two comments
  promising the other copy matched — the ``_OMIT_CLAUSE`` idiom, applied to the
  two sentences that needed it most. The echo happens inside those definitions,
  which is the half that matters: the vendors have to agree on WHICH guard the
  value takes, not merely on the words around it, and the cross-vendor equality
  test spelled one canonical symbol, so a mismatched guard would have stayed
  green. There is now a test that pins the pairs equal on a HOSTILE spelling.
  For the same reason the two news reports share one ``_render_article``: the
  six lines turning an article into prompt text were a verbatim copy in each
  getter, so "both reports show an article the same way" was a fact about two
  literals, and a fifth rendered field added to one would have escaped both the
  flattening and a reviewer reading the promise on the flattening helper.

  A field can be non-empty and still have nothing to SHOW, and the marker this
  module already had for that was being chosen from the raw value. A title of
  pure markdown (``"###"``) was never false-y, so it never got
  ``(title unavailable)`` — it flattened to nothing and rendered a heading with
  no text in it, and in the global report, whose de-duplication skips a
  false-y title, it made a served article vanish with no count and no
  disclosure: one such article answered ``No global news found for ...`` for a
  day the vendor had covered. The substitution now runs on the RENDERED
  spelling, in one helper both shapes reach, which is the rule the Polymarket
  half of this entry states: the value asked about and the value shown are one
  value — including its scalar boundary, so a title arriving as a list cannot
  render ``### []`` any more than an outcome can render ``**[]**``. All four
  article fields answer "did the vendor send text at all" in ONE place
  (``_vendor_text``), because answering it per field is how they drifted: the
  null case was handled everywhere, the list-or-object case only where someone
  had seen it fail, which would have left ``Link: {'url': ...}`` rendering as
  a citation — the whole of what the link treatment exists to prevent. ``get_fundamentals`` had the same mismatch one report along — its
  ``is not None`` test let a field of pure markdown print a bare ``Sector:``
  — and now tests what the line will show. Two consequences worth stating,
  because this is a prompt segment point: an untitled article is now KEPT and
  marked in both reports rather than kept in one and dropped by the other. Such
  an article takes its LINK into the de-duplication key, since the marker is
  this module's own text rather than the vendor's — two unrelated stories that
  both arrived untitled are not one story, and collapsing them would drop the
  second for a resemblance we invented. With no citable link either, such an
  article is not de-duplicated at all, for the same reason.

  The link is the one article field the flattening must NOT touch, and this
  shipped guarding it like the others. It is not prose the model reads past but
  an address it can cite, and ``sanitize_untrusted`` handed back a different,
  still-plausible URL: ``#`` became a space, a word-boundary ``_`` was deleted,
  and the cap returned a prefix wearing an ellipsis — with nothing in the line
  to say so. A citation that points somewhere else is worse than no citation.
  Links now take whitespace collapsing only (the line break is the whole of
  what this slot could forge — the line starts with our own ``Link: `` label,
  and ``|`` or ``*`` inside a URL cannot open a block), and a URL too long to
  render on one line is DROPPED rather than cut.

  A third twin sentence, found the same way as the first two and for the same
  reason it matters: this change guarded the unsupported-indicator refusal on
  the yfinance side and left Alpha Vantage's interpolating the name raw. That
  is precisely the divergence the shared definitions exist to prevent — two
  vendors of one routed tool ending alike on a clean spelling and differently
  on a hostile one, decided by a config key the agent cannot see. It is now
  ``utils.unsupported_indicator``, with each vendor still naming its own menu.
  ``no_news_in_window`` also stopped taking a pre-built resolution clause: it
  takes the canonical spelling RAW and builds the aside itself
  (``utils.resolved_clause``), so a second news vendor cannot hand it a clause
  guarded the other way — a helper that guards one argument while trusting
  another states its contract only in a docstring. The one twin deliberately
  NOT collapsed is ``No global news found between ...``: every value in it is
  a date the caller's refusal already vetted, so there is no guard for two
  vendors to disagree about.

  Two things the flattening had to be taught, both found reviewing this change
  before it shipped. ``sanitize_untrusted`` goes through ``str``, so a summary
  or link the vendor sends as a null would have come back as the truthy string
  ``"None"`` and defeated the render guards that exist to omit those lines —
  a body line reading ``None`` and a ``Link: None`` that looks like a citation;
  both are coerced to ``""`` first. And the global-news de-duplication keyed on
  the RAW title for flat articles while keying on the flattened one for nested
  articles, so one story arriving in both shapes with a marker in its title
  survived twice and rendered two identical headings; both shapes now go
  through the one extraction, which is also what lets the report's dedup agree
  with what the report shows.

  Known trade-offs. One article field keeps its own bound: the summary is the
  news report's PAYLOAD rather than a label, and the 200-character label cap
  would cut most real articles mid-sentence, degrading what the news analyst
  reads to buy nothing — the structural forgery is closed by the flattening,
  not by the cap. It is capped at ``MAX_NEWS_SUMMARY_CHARS`` (2000) instead,
  because a vendor field with no ceiling can still bury the report's own
  sentences and the article count alone does not bound the bytes. That is a
  per-FIELD ceiling, not a report-level one: a full ticker report is still
  bounded only by the article limit times these caps, and shrinking that is a
  question about prompt cost rather than about forgery. The global report's
  de-duplication keys on the rendered heading, cap included, so two titles the
  cap makes indistinguishable render once — they would have rendered the same
  headline twice, though their bodies may differ. And
  ``get_stock_stats_indicators_window``'s ``## {indicator}`` heading is
  deliberately NOT guarded: the membership check above it accepts only keys of
  this project's own ``INDICATOR_DESCRIPTIONS``, so the value there can never
  be the caller's — the same reasoning the issue itself gives for
  ``market_data_validator``'s table cells.

- **A Polymarket market with no question rendered as a bolded ``None`` and was
  not disclosed** (issue #233, incidental). The guard's own comment has claimed
  since before #232 that a malformed market is dropped and counted, never
  rendered with a fabricated label, while the guard checked only the outcome
  list, the price list and the probability. ``sanitize_untrusted`` goes through
  ``str``, so a market missing ``question`` passed and rendered as a bolded
  ``None`` no reader could tell from a real market whose question text happens
  to be the string ``"None"`` — and it did not reach the ``omitted`` counter,
  so the "N market(s) omitted" line said nothing about it. A null first outcome
  did the same one field along (``— None 76%``). Both are now part of the
  malformed verdict and both are counted, and the disclosure sentence names the
  two new reasons beside the ones it already gave. Fixing the guard rather than
  weakening the comment: a disclosure that omits what it omitted is worse than
  no disclosure.

  The guard judges the RENDERED spelling, not the raw one, which is a second
  way through that a check on the raw value would have left open: a question
  of pure markdown (``"###"``) is a non-empty string that flattens to nothing,
  rendering an empty bolded label and going uncounted just the same. Both
  fields go through one ``_rendered_text`` helper that answers ``""`` for
  anything with nothing to show, and its result is what the line renders — so
  the value judged and the value shown are the same value, by construction
  rather than by inspection. It admits SCALARS, and that boundary is
  load-bearing in both directions: Gamma sends these fields as strings, but a
  JSON number arriving in one has something to show and used to render, so
  dropping it would disclose a real market as a MISSING question — a different
  claim from the one the data supports — while a list or object has nothing to
  show, and admitting it would put a Python repr in the report as a label, an
  outcome rendered ``**[]**`` beside a real probability. The
  disclosure says "no renderable question or outcome label" for the same
  reason: a question that flattened away was not missing.

  The same line's other two vendor fields were fabricating figures rather than
  labels, which is worse here than anywhere else in the report: the header
  above them tells the model that higher traded volume means a deeper, more
  reliable market. A missing ``volumeNum`` went through ``or 0`` and rendered
  ``$0 volume`` — an assertion that this was the least trustworthy market on
  the page, about a market whose volume the vendor simply did not send — and a
  missing ``endDate`` rendered ``resolves `` with nothing after it. Both are
  now NAMED rather than defaulted, and the market keeps its probability signal:
  neither absence makes the line unreadable, so dropping it would trade a real
  signal for a tidier guard. The volume test is also now a type and finiteness
  test, which the ``or 0`` was not: a non-numeric volume reached a ``,.0f``
  format and raised out of a report path, and a JSON NaN or Infinity — both
  floats — would have printed ``$nan volume``, the same invented depth reading
  in a stranger spelling. The RANKING reads volume through the same helper for
  the same reason it must: its own ``or 0`` handed whatever the vendor sent to
  ``sort``, so a string volume beside any second market raised ``TypeError``
  before a line was rendered — a failure a one-market test cannot see, because
  a single element is never compared. The helper refuses a negative (nothing
  traded a negative amount) and an integer too large to be a double:
  ``json.loads`` keeps arbitrary precision, and ``float`` on a 400-digit
  integer raises ``OverflowError``, which the ranking would now hit for EVERY
  candidate rather than only for one a line was about to show. The resolution date is now checked
  against the shared ISO normaliser rather than merely for emptiness: the
  ten-character slice is not a parse, and ``"2030-12-3*1"`` flattened and cut
  to ``2030-12-3`` — a plausible date 28 days early, with nothing in the line
  to say it had been cut.

  A report of nothing but malformed markets rendered as a header promising
  probabilities with no lines under it — the bare-header failure
  ``get_fundamentals`` already refuses. A single market whose first outcome
  price did not parse reached it before this change too; making the question
  guard strict added more ways in, which is what made it worth closing. That
  case now says what happened, and says it
  ONCE: the reason belongs to the omitted clause, which names which
  malformations were actually seen. Reaching that branch honestly also needed
  ``limit`` coerced the way farside and fear_greed coerce their windows: a
  ``limit`` of zero broke the walk before it judged anything, so the new
  sentence would have reported on markets it never looked at.

- **A database whose content was in its log was read as an empty store, and
  the log destroyed on the way in** (issue #236). The foreign-store refusal
  asks the MAIN file what it holds, so a main file of zero bytes was "empty,
  ours, build it in full" — including one whose every byte was sitting in a
  ``-wal`` or ``-journal`` beside it, the shape a truncated main file, a
  half-restored backup, or a writer that died before its first commit all
  leave behind. SQLite reads a log beside an empty main file as stale and
  deletes it, ``PRAGMA journal_mode = WAL`` included, so opening the pair took
  20KB of somebody's data with it and left this project's whole schema in what
  remained (measured) — the issue-#174 harm reached through the one door that
  guard cannot see. Such a pair is now refused by name, and so is a log whose
  main file is not there at all, since ``connect`` creates the second as the
  first. Asked of the filesystem and never of SQLite: a read-only probe
  deletes that log for the same reason, which is why an empty file is not
  probed. The verdict is keyed on the COMBINATION — a ``-wal`` alone says
  nothing about whose file it is, every store here has one — and a zero-length
  sidecar does not count, since SQLite creates one before it has a frame to
  put in it and a ``touch``-ed store beside an empty log still builds in full.
  Every hot sidecar found is named, by PATH rather than by bare name, since a
  symlinked ``--db`` can leave the log in a directory the operator never typed;
  the two lookups are deduplicated by canonical path so one file cannot be
  listed twice under two spellings. A sidecar that cannot be stat-ed counts as
  hot but is described as unmeasured, so the message never asserts data it did
  not see — per sidecar, so that one unmeasurable log cannot downgrade the
  claim about a 20KB one beside it that stat-ed perfectly well. The one recovery step it does name is the one that destroys nothing
  — MOVING the log aside — because staying silent about that too would leave an
  operator who deleted their own main file with a refusal, a correct ``--db``
  and nowhere to go; opening the pair with a SQLite tool remains unsaid, being
  the thing that deletes it. Our own stores never present this shape: ``PRAGMA
  journal_mode = WAL`` writes a 4096-byte header on the first connection
  (measured), so a SIGKILLed daemon leaves a non-empty main file beside its hot
  log and opens exactly as it always did.
- **A `--db` that could be read but not opened borrowed the ledger-integrity
  verdict** (issue #235, the mirror of #210). Opening a store is itself a
  write — that same ``PRAGMA journal_mode = WAL`` records the mode in the
  database header — so a zero-length store whose file denies writes got past
  every guard, since nothing is wrong with the PATH, and died inside
  ``connect`` as a bare ``OperationalError``. ``validate`` catches
  ``sqlite3.Error`` around the open and printed that as ``store integrity
  failure`` at exit 5, the code whose meaning is "the ledger does not add up,
  investigate the accounting", sending an operator after accounting that was
  fine; an owning command reached main()'s exit-2 last resort, whose ``fatal:
  unexpected error:`` line names the exception and nothing about the ``--db``.
  Both are the named exit 1 now. Only the OPEN is wrapped and only
  ``OperationalError`` caught, so a write that fails while the daemon really
  is writing stays what it is, and "file is not a database" keeps its own
  ``DatabaseError`` verdict at exit 5. A populated store of ours never arrives
  there: it is already in WAL, so that PRAGMA is a read for it and ``connect``
  succeeds even against a file that denies writes (measured).
  The catch is deliberately WIDER than the write denial that motivated it: a
  writer holding the store past the bounded wait (``database is locked``) and a
  failing disk (``disk I/O error``) reach the same open and are named the same
  way, because each of them is a store this build could not open. Both are
  pinned. Known trade-offs, accepted deliberately: a hardware fault now reads
  as exit 1 rather than exit 5, so RUNBOOK-live §4's transient-exit-1 list says
  in as many words that ``disk I/O error`` on this lane is to be investigated
  as hardware and not restarted through. And a report-only command
  (``validate`` / ``export``) against an archived store on a read-only mount is
  named rather than served: opening those ``mode=ro`` would let them read it,
  but that is a change to the migrate/lease contract of every reporting
  command, not to this refusal, and such a store was already dead at exit 5
  before this — so nothing is newly blocked and the wider change is not made
  here.
- **A live tick's activity summary vanished whenever a later step raised**
  (issue #238). The ``live tick …`` line is the loop's only per-tick trading
  visibility, and it was logged AFTER ``driver.pump()`` — so any raise from the
  pump skipped it: the two persist errors that deliberately reach the tick
  guard, and a locked store. The ticks that lost their record were exactly the
  ones worth keeping, the ones that had just submitted a slice or ingested a
  fill. The line now comes from ``LiveExecutionEngine.tick()``'s own
  ``finally``, which also closes the wider window a loop-level fix could not:
  a raise from INSIDE the tick (a reconcile, the market read, the leg
  termination write) is logged too, with the status reported as ``raised``
  rather than ``ok`` because the counts say how far the tick got, not that it
  finished. Those counts live in a mutable ``_TickProgress`` for the same
  reason a return value cannot be trusted here — it is precisely what a raise
  destroys: ``_drain_ws`` records each message's fills as they are booked, so
  an infra failure on the third of five no longer reports zero, and
  ``_submit_due_slices`` records a sent slice BEFORE the leg-termination write
  that can fail with the order already at the venue.
  The loop's shared containment now names the failing half. A ``phase`` marker
  makes both the journal line and the DURABLE safe-mode ``detail`` read ``live
  tick raised`` or ``live decision pump raised`` instead of always blaming the
  tick — that string is what ``safe-mode --status`` and ``validate`` read back
  hours later with no traceback beside it, and adoption and decision-cycle
  writes all happen inside the pump. ``REASON_LIVE_TICK_ERROR`` is unchanged:
  the lane and its recovery are the same, only the record was wrong.
  RUNBOOK-live.md's journald evidence quotes the new wording.
  Known trade-offs: the summary's gate is still ``events or slices or fills``,
  so a future ``TickStatus`` member that appends no event would log nothing.
  ``TickStatus`` has two members today and the no-market-data branch appends
  its own event (the engine comment says so), so a ``status is not OK`` clause
  was left out rather than adding one no test can exercise.

- **A Bedrock completion that hit its cap was read as a natural stop**
  (#214 item 6). ``completion_metadata`` transcribed the Converse row from
  the docs as ``stop_reason``; run through the real langchain-aws 1.7.5
  converter, the key it files is camelCase ``stopReason`` in
  ``response_metadata`` — the raw Converse dict (its streaming
  ``messageStop`` event is filed the same way, by inspection of the
  converter; the test covers the non-streaming call). The reader now reads
  that key, so a capped Bedrock decision is labelled ``truncated_output``
  like every other provider's instead of a plain ``invalid_output``, and
  the usage sidecar counts it. The defect lived because nothing ran the
  real converter: ``langchain-aws`` now rides the ``dev`` extra so CI and a
  dev install run the new real-converter test instead of skipping it.

- **hyperliquid_perp: a bare ``engine:`` line no longer crashes the bridge**.
  ``load_config`` accepts ``engine:`` with nothing under it (the block
  commented out) as None, but ``_build_engine_config`` called ``.get`` on
  that None and died as an exit-2 "unexpected error" traceback on a config
  the loader had just passed. It now reads the bare line as the all-defaults
  block, as the loader does. Found while re-reading the block through
  ``ENGINE_KEYS`` (issue #212).

- **hyperliquid_perp: a live run wedged at startup adoption is no longer a
  zombie that ``validate`` reads as healthy** (issue #205). Containing a
  raising ``resume_startup`` and retrying it on every pump (issue #180) is
  right for a locked store, but the lane had no escalation and left no durable
  trace. ``repo.find_in_progress_attempt`` raises ``ValueError`` when one run
  has two ``in_progress`` attempts — the repository's deliberate fail-loud,
  meaning the decision state machine broke — and ``_adopt`` re-reads that same
  pair every tick, so the raise repeated identically forever: no terminal row
  was ever written, ``no_decision_streak`` (whose query skips ``in_progress``
  rows) stayed frozen at whatever it was before the wedge, and a run stuck for
  days reported exactly what a run that had just started reports, while the
  real position rode its resting SL/TP alone.

  Adoption failures are now classified. ``sqlite3.OperationalError`` is the
  store saying "busy" — the motivating #180 failure, which clears when the
  other reader lets go — and is retried exactly as before. Anything else is a
  fact about the ROW, not the lock — with one exception: a raise from the write
  of a fail record ``_adopt`` had already ARMED is left alone, because pump's
  in-flight branch retries exactly that write and a landed one terminalizes the
  stranded attempt. Otherwise it is re-raised as
  ``AdoptionWedgedError``, the retry is latched off (pump idles instead of
  falling through to ``_start``, whose deterministic id would collide with the
  stranded attempt every tick), and the loop's containment latches MANUAL safe
  mode under the new reason ``decision_adoption_wedged`` rather than the
  recoverable one — a recoverable latch auto-releases on the next clean
  reconciliation pass, straight back into a wedge that has not changed. The
  process that hits the wedge deliberately does NOT exit: the raise is
  deterministic, so every supervised restart would meet it until
  ``StartLimitBurst`` gives up, leaving the position with its SL/TP and no
  process reconciling, repairing protection or refreshing the kill switch at
  all. A standing manual latch does fail the §19.1 verdict, so a LATER
  ``live --loop`` exits 4 without entering the loop — hence the runbook's order
  is fix the rows, release, then restart. A running daemon needs no restart:
  ``pump`` re-attempts adoption as soon as the latch stops standing, the same
  release-resumes-decisions contract every other manual reason already has.
  The wedge is re-announced at ``CYCLE_INTERVAL`` rather than once per process,
  matching how the sibling no-decision escalation keeps a log scraper informed
  without a store query.

  ``validate`` gained the two readings that make the state visible without a
  daemon running. One attempt ``in_progress`` and unchanged for longer than
  ``NO_DECISION_STREAK_THRESHOLD × CYCLE_INTERVAL`` (12h — derived from the
  no-decision escalation, not chosen beside it) or exactly that long is a
  **shortfall** naming the
  attempt id (exit 4): the commonest cause clears by itself, so it must not
  become a permanent verdict, and it goes away as soon as the cycle reaches a
  terminal status. The comparison is inclusive, so exactly that long already
  counts. More than one ``in_progress`` attempt is a **failure**
  (exit 5): no later state makes that store consistent. So is a stranded row
  whose ``timestamp`` will not parse — its age is the only thing separating a
  cycle in flight from a wedged run, and nothing else in the report reads that
  column, so withholding both verdicts there would have let a strictly more
  broken store pass the gate a merely stale one fails. Both read the rows
  with a plain query rather than through ``find_in_progress_attempt``,
  precisely because that helper raises on the two-row shape and a read-only
  acceptance validator must report a broken store instead of crashing on it.
  The shortfall carries no recency window (the no-decision streak beside it
  does), so a run stopped mid-cycle reports it until a daemon adopts the row —
  the honest reading, since a window keyed on age would suppress exactly the
  wedge the line exists to catch. No schema change. RUNBOOK-live documents the wedge's log line, its
  ``safe-mode --status`` / ``validate`` signatures, and the terminalize →
  restart → release procedure, and corrects the "``validate`` cannot see a
  lock that never clears" note it carried.

  Known trade-offs, all accepted deliberately. The wedge verdict is DECLARED
  from the exception type rather than earned from repetition, so a one-off
  store error on the no-resumable-response branch (which arms nothing, and so
  cannot use the armed-record exemption) latches on its first occurrence; a
  counter was rejected because it would have to answer "when does it reset" on
  a lane whose whole point is that the process never restarts. ``pump`` now
  reads ``scheduler_state`` once per tick while wedged, where it previously
  returned immediately — a rare state, and the read is what lets a release
  resume the run. And ``_adopted`` / ``_adoption_wedged`` remain two booleans
  rather than one enum: the fourth combination is unreachable through call-site
  ordering rather than through the type, but collapsing them would touch every
  test that pins ``_adopted`` for no behaviour change.

  The structural pin behind the #180 containment was replaced by a behavioural
  one (issue #206, item 1). It asserted that the call sat in a broad ``try``
  reaching the containment idiom, which a ``return`` placed after that call
  passes while reinstating the exact #180 failure; the new tests drive the real
  function into the loop body and assert both halves — safe mode entered AND
  the engine's first tick reached — for the recoverable and the manual lane
  alike.
- **hyperliquid_perp: a ``--db`` that exists but cannot be READ is refused by
  name instead of borrowing the ledger-integrity verdict** (issue #210). The
  branches that name a path-shaped mistyped ``--db`` decide on ``stat``, and
  ``stat`` answers perfectly well for a file whose permissions forbid opening
  it — so the one failure it cannot see fell through to the read-only probe as
  a bare ``sqlite3.OperationalError: unable to open database file``.
  ``validate`` catches ``sqlite3.Error`` around the open and printed that as
  ``store integrity failure`` at exit 5, the code whose documented meaning is
  "the ledger does not add up — investigate the accounting", sending an
  operator after books that are fine; an owning command (``paper`` / ``live``)
  was worse still, reaching ``main()``'s exit-2 last resort, whose ``fatal:
  unexpected error:`` line names the exception and nothing about the ``--db``.
  The probe's own ``OperationalError`` is now caught and named — ``<path> could
  not be opened for reading: <the underlying error>``, exit 1, the file
  unmodified. The sentence lists what to check instead of naming a cause: that
  one exception type covers a permission, a lock outliving the 5s wait, a
  ``-shm`` SQLite may not create beside a WAL store, and a failing disk — and
  the first and third of those render as the very same ``unable to open database
  file`` (measured; a lock says so, and an I/O fault has its own ``disk I/O
  error``, which was not staged), so the quoted error only sometimes tells them
  apart.

  Only the open and the first read are inside the lane — everything after runs
  against a connection that demonstrably opened, so a failure there is not a
  "could not open it". The one such failure this branch found is handled where
  it happens: a foreign database whose ``schema_migrations`` is a VIRTUAL table
  over a module this build does not have raises ``no such module`` from the
  ``PRAGMA table_info`` that inspects it, and a bookkeeping table that cannot be
  read is not provably ours, so it counts as not-ours and the file gets the
  foreign-store refusal by name rather than escaping the refusal altogether for
  ``validate``'s exit 5 and an owning command's exit 2. That catch is narrowed
  to ``OperationalError`` for the same reason as the open: a CORRUPT store
  raises plain ``DatabaseError: database disk image is malformed`` from the last
  statement of that same check, and it must keep reaching the exit 5 that means
  "investigate the store".

  ``sqlite3.DatabaseError`` is deliberately NOT caught around the open either,
  so "file is not a database" keeps its own wording and its own exit 5;
  ``OperationalError`` is a subclass of it, and only the narrow one is taken.

  A zero-length file is still accepted as "ours to build in full" without being
  probed, and the readability question is asked there in the one way that opens
  nothing of SQLite's — a plain read, reaching the same verdict under the same
  wording. Its checklist is its own, though: that lane waits on nothing SQLite
  would wait on and needs no sidecar, so it is told nothing about a
  ``busy_timeout`` or a ``-shm``, and it names instead the thing it CAN meet
  that the probe folds into a permission — another process holding the file
  open, which under Windows' mandatory sharing fails the read as ``[Errno 13]
  Permission denied``, identical in every attribute to a denied ACL (measured).
  It is also the lane with a readable errno, and the one whose exception renders
  its own filename into its text, so the errno and its text are quoted in place
  of that and both lanes print the path once. Not
  probing it is what keeps the refusal's own central claim literally true:
  SQLite reads an empty main file as an empty database and treats a ``-wal``
  beside it as stale, so a single read-only probe of that pair deletes the log
  (measured, 20KB of it). That is an invariant of the refusal and not a promise
  to the operator — the caller reaches ``connect`` immediately afterwards, whose
  ``PRAGMA journal_mode = WAL`` destroys the same log, because an empty file is
  ours to build in full and building is a write. A neighbouring hole is closed
  beside it: a ``--db`` naming a FIFO or a device node stats fine, reports zero
  bytes and is not a directory, so it was taken for an empty store and then read
  — and on POSIX, opening a FIFO for reading blocks until a writer appears
  (``open(2)``; not staged, the tests run on Windows) with nothing here to bound
  it, so a daemon would hang where it should refuse. The same guard catches
  ``--db NUL`` and ``--db CON`` on Windows, which stat as character devices. A
  path that is not a regular file is now its own named exit 1.

- **dataflows / agents: the two getters that reach the model without
  passing through the router flatten and cap their failure text too, and a model
  argument quoted back is echoed with the same flattening as a refused
  date** (issues #201 and #231; #230 item 3). PR #202 capped the vendor's
  share of the router's two sentinel slots at ``MAX_UNTRUSTED_CHARS`` (200), but
  ``get_verified_market_snapshot`` calls the builder directly and
  ``get_prediction_markets`` handles its own transport failures, so a Yahoo
  Finance outage reason (the library's own exception text, quoted whole with
  no cap — the down-page message carries markdown asterisks, and nothing
  bounds the length of whatever else the library raises into it) and a Gamma
  4xx (whose URL carries the model's own
  ``topic``) still entered the prompt verbatim and unbounded — the former on
  a tool the market analyst calls every cycle. All three slots now get the
  same flatten-and-cap; the whole reason goes to the log (the snapshot tool
  gained a logger for it). The snapshot tool's date refusal now also logs
  the routed tools' ``Refusing unusable ...`` line, through the new
  ``utils.refuse_date`` that ``date_refusal`` delegates to — the tool keeps
  its deliberately looser pandas parse. FRED's alias rejection and
  Polymarket's report quote the model's ``indicator`` / ``topic`` flattened,
  capped and edge-kept through a shared ``utils.echo_argument``, with the
  same flattening a refused date gets. So do the verification snapshot's
  heading and the two slots its own failure prose quotes ``symbol`` into —
  a symbol carrying its own ``## `` line can no longer forge a second
  heading in the report the analyst is told to treat as the source of
  truth. **A string echo served in quotes takes those quotes from the value
  itself**, through ``utils.quote_argument`` (the promoted
  ``_echo_untrusted``, which the date sentinel already used): flattening
  stops a value forging a block, but it does nothing about the delimiters,
  and six of these seven sites wrapped the echo in literal quotes of their
  own. A ``symbol`` or ``topic`` carrying that quote character closed the
  span early, and the clause after it read to the model as the tool's own
  sentence — a crafted one contradicting the sentinel it sat inside. ``repr``
  escapes the quote or switches to the other style, so the value stays
  contained; a non-string is delimited only where its own ``repr`` is, so a
  number or ``None`` comes back bare. Only the snapshot heading, which names
  the symbol bare in its heading line, still uses ``echo_argument``. An
  ordinary value renders identically, quotes included, and is otherwise
  unchanged apart from whitespace: the echo
  touches markdown markers, whitespace (every run, a lone tab or line break
  included, becomes one space) and length, so a topic written with a double
  space renders with one. The one visible change for an ordinary value is
  Polymarket's report heading, which previously used double quotes and now
  carries the echo's own single quotes. Polymarket's report body flattens
  the vendor's own
  question text, outcome labels and resolution date for the same reason —
  those are written by whoever created the market, and a successful report
  is served through the router verbatim; the date is flattened BEFORE it is
  sliced to ten characters, or a junk prefix would spend the budget on
  itself and render a plausible date 28 days early. This covers the sites
  those two issues name plus the sibling echoes reviewing them turned up,
  NOT every getter: the roughly thirty remaining sites that quote an
  argument or a vendor field back are inventoried in issue #233 and are
  unchanged here. Known trade-offs, both accepted deliberately: a symbol
  can now read two ways inside one sentence — ``_ES`` renders as ``' ES'``
  in the echo slot, which keeps edges, and as ``ES`` in the vendor reason
  beside it, which gets the default vendor edges — and non-whitespace
  control characters still reach the prompt as themselves from
  ``echo_argument``, which does no escaping (the whitespace ones collapse to
  a space); only the quoted sites, on ``quote_argument``, escape them.

- **dataflows: the vendors that own their transport handling now raise the
  outage type when they are down, and a throttled or skipped vendor makes
  a fallback's "no data" unconfirmed too** (issue #172; the #195 and #203
  tails). PR #170 typed a 5xx as ``VendorUnavailableError`` only at the four
  boundaries that are a bare ``requests.get``; SoSoValue, Deribit and Fear
  & Greed classify their statuses themselves and Farside wraps its transport
  failure in ``FarsideError``, so a gateway error page or an unreachable
  vendor at those four still reached the router's generic lane — logged as
  a bug with a traceback, absent from the no-data verdict, and for SoSoValue
  read by every per-item handler as structural breakage ("the client likely
  needs a fix", ERROR, traceback). Each boundary now raises the outage type
  itself: ``SoSoValueUnavailableError`` for a 5xx the envelope does not
  explain, a body that is not JSON at a 2xx or 5xx, and — from the cache
  lane — an unreached vendor (deliberately not a ``SoSoValueError``, which
  the family reads as structural; a 4xx page such as a renamed endpoint's
  404 stays that structural type, since it is the vendor answering about
  the request). The per-item sweeps, the ETF fund loop and the cache lane
  take the outage type through their transport branch, and a sweep that
  died purely of transport or outage answers raises it from
  ``raise_all_failed`` — one type for both flavours, so the verdict cannot
  depend on which failure came last. ``DeribitUnavailableError`` and
  ``FearGreedUnavailableError`` once their retry is spent on a transport
  failure, a 5xx or an undecodable body (both subclasses of the module
  error too, so every partial-report ``except`` and caller keeps working;
  Fear & Greed now reads its status and body through the shared
  ``raise_for_http_status`` / ``json_body_or_outage``, and a 4xx it leaves
  alone stays the module error, as at Farside); and
  ``FarsideUnavailableError`` when the fetch never reached the vendor and no
  cache could stand in (a Cloudflare 403 stays the module error, as pinned
  by #170). Deribit's both-halves-failed raise keeps the outage type when
  every request made ended down or throttled, and its per-half warning no
  longer carries a traceback for a throttle or an outage (a structural
  ``DeribitError`` keeps it). The router's outage predicate and both
  vocabularies moved to ``utils`` (``is_unreached``, ``is_vendor_outage``,
  ``generic_failure_words``, ``failure_account``) so the boundaries and the
  router judge and word the same event the same way — and the boundaries'
  wrapped messages, the SoSoValue sweep verdicts included, now quote a
  lower failure through ``failure_account`` (its status or class, never a
  ``requests`` message with the request URL in it; #203). ``route_to_vendor``'s no-data verdict,
  which only an outage used to soften to "unconfirmed rather than invalid",
  now does the same for a 429 actually met (``vendor 'X' was rate limited
  (...) ... a source that would normally serve it was rate limited before it
  could answer``) and for a latch skip (``was skipped after a recent rate
  limit ... was not asked``) — an outage outranks a throttle, a throttle a
  skip, whatever the chain order; a missing key keeps the symbol wording.
  ``_RequestBudget`` names the bound that set a wait where both are
  computed (#195), and the drain's "one park per sweep" promise is now
  proved through the real ``_request`` with ``requests.get`` as the mock
  boundary.

- **sosovalue_common: the request budget assumed the plan page's 20 req/min;
  the key allows 10** (issue #215). Measured on 2026-09-05 from the paper
  box in an idle gap: ten back-to-back GETs answered 200, the eleventh 429
  (body code 402901), refused requests did not extend the window, which
  cleared about 60s after the first request, and no answer carried a
  rate-limit or ``Retry-After`` header. With 20 in the budget every ETF and
  treasuries sweep in production ended in a 429 at its 11th-12th request
  from the 2026-09-03 deploy on, so no cache ever completed, the incomplete
  caches sat on their short TTLs and re-swept every two cycles, and each
  429 parked the next module for a window. ``RATE_LIMIT_REQUESTS`` is now
  10: macro's ten requests fit one window, ETF's ~15 and treasuries' 16 wait
  the window out once mid-sweep inside the tool call, which is what #189
  designed the budget to do.

- **hyperliquid_perp: a ``--db`` pointed at somebody else's SQLite database is
  refused without being written into** (issue #174; the #175 tail). "An EMPTY
  store" was decided by ``MAX(schema_migrations.version) == 0``, which is a
  fact about this project's bookkeeping rather than about the file — and
  another application's database has no such rows either. A mistyped ``--db``
  therefore read as a fresh store: the reporting commands (``validate``,
  ``export``, ``--gate-status``) wrote a ``schema_migrations`` table into that
  file on the way to refusing it, and the owning commands (``paper``,
  ``live``) skipped the refusal altogether and built all of this project's
  tables into it, after which a daemon opened its books inside someone else's
  database and the file looked like a store to whoever opened it next. EMPTY
  now means empty: a SQLite file holding no objects of its own is built in
  full, one holding this project's tables goes on to the version policies
  unchanged, and one holding anything else is refused by name, listing what it
  found. Ownership is recognised by those tables and NOT by the presence of a
  ``schema_migrations`` table, which is the same name Rails/ActiveRecord and
  golang-migrate use — a database carrying one is evidence that somebody
  migrates it, not that we do. golang-migrate in particular often leaves that
  table and nothing else, and both halves of it used to end badly from one
  typo: populated, its ``version`` was read as a schema number and the
  operator was told the store "was migrated by a NEWER build … restore a
  backup"; empty, it passed every guard and died inside the first migration on
  ``no column named applied_at``. A lone ``schema_migrations`` is now accepted
  only when it is empty AND in this project's own shape, which is the one
  state an older build of this project could have left. Two neighbouring
  mistypes are named rather than left to ``main()``'s exit-2 last resort as
  ``unable to open database file``: a ``--db`` that is a directory, and one
  whose directory does not exist or is not a directory (the latter is
  ``cannot open …`` on Windows and ``cannot read … to tell whether it is one
  of this project's stores`` on POSIX, which raises ENOTDIR for it). Either
  parent mistype reached that exit 2 only through ``--create``; every other
  command already refused it by name. A file that exists but cannot be READ was
  not in this set — ``stat`` succeeds on one, so the guard had nothing to refuse
  on and it failed in the probe as before; that one is named too now, in its own
  entry above (issue #210). The
  read-only probe builds its URI itself rather than through
  ``Path.as_uri``, which rejects a relative ``--db`` outright and renders a
  Windows UNC path with an authority SQLite refuses — a store on a share
  would have stopped opening. The verdict is read from ``sqlite_master``
  before the connection is even tuned, because tuning is itself a write
  (``PRAGMA journal_mode = WAL`` rewrites the header of a database not already
  in WAL), and over a read-only connection, because opening a database
  read-write is one too: SQLite checkpoints an uncheckpointed ``-wal`` into
  the main file at last close, so a plain probe would silently perform a
  crashed foreign application's recovery for it. The refused file is therefore
  left byte-for-byte as it was in every journal and crash state; the only mark
  left anywhere is SQLite's own empty ``-shm`` / ``-wal`` pair beside a WAL
  database that had none, which its owner reclaims on its next open.
  ``stored_schema_version`` is read-only accordingly (it used to ``CREATE
  TABLE IF NOT EXISTS`` the very table it reads); ``apply_migrations``, the
  only writer, creates it. Objects SQLite makes for itself
  (``sqlite_sequence``, ``sqlite_stat*``, implicit indexes) are not evidence of
  ownership and do not make a file foreign. Also from the same review: a
  failed open no longer leaks its connection handle, which on Windows locked a
  non-database file against the ``unlink`` an operator reaches for next.

- **hyperliquid_perp: one out-of-range venue timestamp costs its own bar or
  hour, not the run** (issue #191; the #193 tail). ``Candle`` and
  ``FundingPoint`` carry the venue's stamps as bare epoch-millisecond ints,
  and nothing bounded them. A ``fundingHistory`` point stamped in nanoseconds
  — venue drift, or any integer past ``datetime``'s range — therefore reached
  ``from_epoch_ms`` in the funding-rate lookup, which decodes every point of
  a fetched window outside its own ``except ExchangeError``. The
  ``OverflowError`` that came back is neither an ``ExchangeError`` nor a
  ``ValueError``, so it slipped every handler between the wire and that
  decode: the paper engine's funding loop is ``@_fail_stop``, so the engine
  halted and the daemon exited with no shutdown export, while the
  pending-funding backfill pass — which is contractually never allowed to
  abort — aborted, and a supervised restart re-fetched the same response and
  crash-looped on it. The decodable range is now published as
  ``common.constants.MIN_EPOCH_MS`` / ``MAX_EPOCH_MS``, derived from
  ``datetime``'s own limits and held equal to what the decoder accepts by a
  drift pin, and it is enforced twice on purpose: at the wire, where the
  mapper refuses the stamp on the ``Decimal`` BEFORE ``int()`` (an
  ``"1E+999999999"`` is finite, so converting first would wedge the fetch
  materializing a billion digits) as the ``MalformedResponseError`` its
  per-element handler already drops and counts; and at the two DTOs, whose
  ``__post_init__`` now also names a non-``int`` stamp, covering the
  scripted and backtest feeds ``ports`` exists for. The poisoned hour reads
  as pending and retries; the good points in the same response still resolve.
- **hyperliquid_perp: a failing funding reader no longer reads as a corrupt
  stored row, and the market-data port's exception contract is written down**
  (issue #193). Three fixes to one confusion — which failures are the
  venue's. The funding backfill wrapped the rate lookup in the same handler
  as the stored fields, so a defect of ours (a drifted call signature, a
  naive clock) was logged as "corrupt stored row; fix it in the store" and
  sent an operator to SQLite to hunt a fault in the code; the reader now has
  its own contained lane, logged apart with its traceback and counted into
  the still-pending total, and the runbook names the line.
  ``PortSnapshotProvider.fetch`` caught every exception and collapsed it to
  an ERROR outcome, so that same drifted signature read as an exchange outage
  and left market data paused forever, one WARNING per tick, about an
  exchange that was answering; it now catches only the venue-failure family,
  which ``ports.ExchangeMarketData`` now states as the contract that reader's
  consumers share. That failure now sorts into two outcomes instead
  of one: the venue's stays ``ERROR``, while ours becomes a new ``DEFECT``
  carrying an ERROR-level traceback. Sorted rather than raised, deliberately —
  ``fetch`` returning for every failure is a property all five of its call
  sites rely on, and one of them (``engine.try_write_cycle_snapshot``, reached from the
  scheduler's terminal lane) is not fail-stop and sits in no broad handler, so
  a raise there would end the daemon after the terminal row committed, with no
  halt breadcrumb; the paper loop does not wrap its tick the way the live loop
  does, so a raise would also have traded a silent stall for a crash-loop.
  The containment covers the whole answer, not just the reader call: the
  ``PriceSnapshot`` built on the way out enforces ``received_at >=
  requested_at``, so a host clock stepped backwards mid-request (an NTP
  correction, a resumed VM) used to refuse instants nobody passed in and
  escape as a bare ``ValueError`` through that same unwrapped call site.
  Making the narrowing safe required ``mapper.map_market_snapshot`` — which
  returned its DTO's construction untranslated — to raise its
  ``MarketSnapshot`` refusals (a ``"markPx": "0"``) as
  ``MalformedResponseError`` too; a side effect is that such a response is now
  classified as a retryable malformed response and recorded with an honest
  ``error_type`` rather than escaping to the last-resort handler. A null coin
  name in the universe no longer raises a bare ``TypeError`` from inside the
  unknown-coin message itself. (``map_account_snapshot`` and the position
  mapper still return theirs untranslated; their consumers compensate by
  widening, and that is tracked separately.) The backfill pass's "never
  abort" also stopped depending on its handlers' exception lists — those lists
  are what issue #191 got through — and is now held by an outer per-event
  lane that gives every event a verdict; a stored timestamp or size of the
  wrong type reads as the corrupt row it is rather than falling through to it.
  Finally the two windowed reads no longer share one refusal wording, so a
  naive ``end`` says which read was handed it.
- **hyperliquid_perp: the live daemon no longer crash-loops on a stored
  decision response that fails to re-parse** (issue #180; the #181 tail).
  ``LiveDecisionDriver.resume_startup`` rebuilds a stranded cycle from its
  ``pending_raw_response`` before the loop's tick guard exists, and the
  re-parse ran unguarded: a poisoned row (a corrupted store, or a parser
  change that turned a check into a raise) exited the daemon at startup,
  systemd restarted it into the same deterministic parse, and the real
  position with its resting SL/TP sat unwatched between restarts. The parse
  now fails the cycle closed the way the paper lane already did (PR #178):
  the row goes ``api_failed`` with no ``error_type`` and a
  ``non-retryable:`` message, the response is cleared, and its full text is
  logged at ERROR first (the row was its only durable copy). Startup adoption
  is now contained the way an in-loop tick is: should its own ``api_failed``
  record meet a locked store (an operator's export/validate), the loop enters
  recoverable safe mode and starts anyway — exiting would hand the supervisor
  a restart that can meet the same lock, with the position and its resting
  SL/TP unwatched in between. Both branches then heal inside the loop: a
  poisoned re-parse has already armed the driver's retry lane, which retries
  just that write on each pump, and an unanswered attempt — which arms
  nothing — is re-adopted by ``pump``, which starts no new cycle until
  adoption completes (the stranded attempt still owns ``next_decision_at``,
  so starting one would re-derive its deterministic id and collide on the
  primary key every tick: the wedge adoption exists to prevent, reached
  through the containment). A store that never unlocks is not visible to
  ``validate`` — neither branch writes a terminal row while it retries — so
  the runbook names the journald lines to watch instead.
  Relatedly, a response that did not parse to a decision is no longer stored
  as resumable at all, in either lane: it is nothing to resume, and its
  preserved text is not guaranteed to re-parse to the same verdict — a
  non-str engine answer is kept as its ``repr``, which IS a str on resume and
  re-parsed into the very target the first pass refused. Two invariants that
  guard moves through now live in the repository instead of each writer:
  ``store_pending_response`` is the one writer of the resumable row (the
  paper store, the live store and the live shutdown salvage all land the
  same shape through it; ``update_decision_attempt`` refuses a string for
  that column and ``insert_decision_attempt`` refuses it outright), and a
  terminal write lands ``pending_raw_response`` as ``NULL`` whatever the
  row held — silently, so a writer that forgets the clear cannot kill a
  daemon holding a position. ``ParsedDecision`` now refuses a non-``str``
  ``raw_response`` at construction, so the store's own refusal can never be
  what a retry lane spins on.
- **dataflows: an optional category's failure no longer writes the raw
  transport message — request URL and API key included — into the prompt**
  (issue #171; the #172 and #187 tails). ``route_to_vendor``'s
  ``DATA_UNAVAILABLE: optional <category> could not be retrieved (...)``
  sentinel held ``str(first_error)`` whatever the error was, and a
  ``requests`` message quotes the request URL — FRED's ``api_key`` is a
  query parameter on it — so one connection failure wrote the key into the
  LLM context and the persisted report artifacts. The parenthesis now holds,
  for the generic lane, the vocabulary the no-data outage clause already
  used — ``could not be reached: ConnectionError``, ``answered HTTP 503``,
  and by the same rule ``answered HTTP 400`` for an answer that clause never
  quotes — read off the status and the class, never the text; and for a
  typed vendor error its message flattened and capped at
  ``MAX_UNTRUSTED_CHARS``; the full message stays in the warning log. FRED's
  400 is now a typed ``FredRequestError`` so its reason ("Bad value for
  variable series_id") keeps riding the sentinel. The no-data sentinel's
  outage clause and its detail clause are capped the same way (yfinance
  quotes the library's exception, decoded error body included, with no
  bound of its own), and the no-data lane — the one vendor-failure lane
  that logged nothing — now logs the raise at INFO so the detail's only
  other copy exists. And the nine leaf getters that
  degrade an untyped failure to one line of prose (the yfinance windowed
  indicator getter, fundamentals, the three statements, insider
  transactions, both news getters, and Alpha Vantage's indicator getter) now
  flatten and cap the message on its way in, so "one line" holds for a
  pandas message that quotes a frame — newlines and pipes included — and
  not only for ``KeyError('volume')``. The prefix and the do-not-fabricate
  tail every reader keys on are byte-identical.

- **dataflows: a daemon's global news no longer freezes after its first
  cycle** (issue #198). ``get_global_news_yfinance`` builds each
  ``yf.Search`` from the configured queries alone — no date in the request —
  and yfinance serves ``Search`` through ``YfData.cache_get``, a
  process-wide ``lru_cache`` on its singleton with no TTL and no
  invalidation. A long-lived paper or live daemon therefore contacted Yahoo
  for global news exactly once per process, and every later cycle re-read
  its first cycle's headlines until a restart (paper-BTC-3 on every boot
  segment since 2026-08-28). The getter now forgets that memo before each
  call, so every call is a fresh set of requests. The forget is
  process-wide: it also drops the day's memoized fundamentals-timeseries
  pages behind ``info`` and the statements (their keys carry today's date,
  so those were held a day at most, never for the process) and the timezone
  entries, which yfinance's persistent tz cache serves first. ``get_news``
  (``Ticker.get_news``, an uncached POST) was never affected.

- **hyperliquid_perp: the CLI's funding-rate lookup no longer reads a
  programmer error as a venue outage** (issue #157). ``rate_at`` recorded
  every exception from the funding-history read as a fetch failure — three
  WARNINGs, then an ERROR that read as an endpoint outage while every
  settlement stayed pending forever. It now records only the
  ``ExchangeError`` family as "pending"; a ``TypeError`` from a drifted call
  signature or a ``ValueError`` from a naive clock propagates out of the
  lookup with the failure counter untouched (the engine tick lets it end the
  run; the cycle-boundary backfill's corrupt-row lane still catches a
  ``ValueError`` — a follow-up). Alongside: the agent-authorization check
  refuses a ``NaN`` / ``Infinity`` / out-of-range ``validUntil`` by the same
  named ``AgentAuthorizationError`` as any other unreadable value, where
  those shapes previously escaped as a bare ``ValueError`` / ``OverflowError``
  at live start-up.

- **sosovalue_macro: the oldest print of a series no longer drops the whole
  event history** (issue #188). The live GDP (QoQ) history opens on
  2008-03-27 with ``actual`` and ``forecast`` and no ``previous`` key at all
  — the first print of a series has no prior print to carry — and the
  history parser treated that as a malformed row, failing the entire event
  on every refresh since the 2026-09-02 cutover: GDP (QoQ) vanished from
  the economic-calendar report, and the failure routed the event into
  ``events_failed``, whose 1h retry TTL re-ran the module's full 10-request
  sweep on every call against the shared 20 req/min key (the direct trigger
  for the 429s in #189). A missing or null ``previous`` on the series'
  first print now parses as the empty string, the "no figure" meaning a
  pending ``actual`` already holds. The tolerance is scoped to exactly that
  row — one row by identity, and only when the served history is complete
  (a page at ``HISTORY_LIMIT`` dropped the oldest prints, so its first row
  is mid-series): ``actual`` and ``forecast`` are still required
  everywhere, and any other row without ``previous`` still fails the event
  — a provider that renames or drops the field mid-series must surface as
  a disclosed gap, not as an empty Previous column served for a full TTL.

- **dataflows: one indicator description table, and the windowed indicator
  getter's per-day fallback loop is gone** (issue #137). The sentence each
  indicator report ends with — agent-facing prompt text — lived in two
  verbatim copies in the vendor report lanes, a function-local dict in the
  yfinance getter and a module-level one in the Alpha Vantage vendor,
  editable apart with nothing comparing them. Both vendors now read
  ``utils.INDICATOR_DESCRIPTIONS`` (byte-identical to the old copies, so
  the agent's input is unchanged), the Alpha Vantage registry is a derived
  slice that fails at import on a gap, and identity/marker tests catch a
  re-forked copy in either lane the day it appears. A third verbatim copy —
  the market analyst prompt's indicator menu — is out of these lanes and
  deliberately untouched (prompt text is deployment-segmented); it is
  tracked in issue #187. The
  windowed getter's broad handler used to fall back to a per-day loop that
  re-ran the identical fetch and calculation once per day of the window:
  after the taxonomy (#67) and transport (#116) re-raises, nothing that
  reaches it is transient, so a stockstats/pandas failure rendered a 30-row
  column of blanks under a successful-looking header. The loop — and the
  per-date getter that existed only to serve it — is deleted; an untyped
  failure now renders the same one-line prose every sibling leaf answers
  with. The un-hidden window's handling of yfinance's partial-service
  ``history`` failure (the auto/back-adjust step — the only flag-gated
  ``history`` swallow reachable at this codebase's ``repair=False`` that
  serves the data frame rather than the empty one) is pinned as deliberate:
  rows the library would have served on the wrong price basis become this
  vendor's no-data verdict instead (#38).

- **llm_clients: every LLM call can carry a completion-token cap, and perp
  runs always send one** (issue #177). The OpenAI-compatible family (including
  OpenRouter) never forwarded ``max_tokens``, and no config key could express
  it — the completion budget was left to each upstream provider's discretion.
  One OpenRouter upstream (GMICloud) substitutes the model's full context
  length for a missing cap and then rejects every request as
  input + completion > context: a deterministic HTTP 400 that stalled
  paper-BTC-3 for six consecutive cycles (~24h) with the open position riding
  SL/TP alone. ``max_tokens`` now rides the ``temperature`` pattern:
  ``DEFAULT_CONFIG["max_tokens"]`` (default ``None`` = provider default),
  ``TRADINGAGENTS_MAX_TOKENS`` env override (documented in ``.env.example``
  and the README), validated forwarding in ``_get_provider_kwargs`` (positive
  int only — forwarding 0/negative is the same deterministic-400 stall shape,
  and a typo fails naming the key instead of as a bare ``int()`` error), and
  passthrough in the OpenAI-compatible, Azure, and Google clients (Google's
  field aliases it to ``max_output_tokens``; Anthropic and Bedrock already
  forwarded it). Langchain renames the kwarg on the way out — twice — so the
  tests pin the outgoing payload, not just the constructor field:
  ``max_completion_tokens`` on Chat Completions (OpenRouter honoring it was
  verified live: ``finish_reason: length`` at exactly the cap) and
  ``max_output_tokens`` on native OpenAI's Responses branch. The perp bridge
  adds ``engine.max_completion_tokens`` (validated through the shared YAML
  coercion seam and normalised to int at load, so the value's type does not
  follow its quoting: bools, non-integral floats, junk and non-positive
  values fail closed) — and resolves the cap at daemon startup, not per
  cycle: an env value reaches the bridge unchecked, and left to
  ``build_graph`` a junk one raises outside the retry classification, so the
  scheduler would log an unclassified ``api_failed`` every cycle and hold the
  position on SL/TP alone — #177's own stall shape, reached from a typo. The
  effective cap and its source are logged once at startup (YAML can shadow an
  env var set on the host, and a cap that binds is invisible downstream). An
  unknown ``engine:`` key now warns rather than being silently ignored: for
  most keys a typo lands on a working default, for this one it reverts a
  deliberate raise. The startup refusal is an ``EngineConfigError`` (the new
  base of ``EngineImportError``), so a rejected cap takes the lane a failed
  import already had: over a live position the run degrades to
  protection-only rather than exiting — killing the process would leave the
  position with nobody watching SL/TP, worse than the stall being fixed —
  and flat it is the named exit 1. An engine whose config has no
  ``max_tokens`` key at all (a stale ``tradingagents`` shadowing the
  checkout) is refused by name rather than quietly running uncapped behind a
  log line claiming a cap. Precedence is
  YAML > ``TRADINGAGENTS_MAX_TOKENS`` > perp default 8192 — absent and null
  both fall through to a cap, so the uncapped path is unreachable from a
  perp config. The cap includes reasoning/thinking tokens; switching
  deep-think to a thinking model needs an explicit raise.

- **hyperliquid_perp: the paper lane's post-answer failures follow what is
  already durable, instead of always exiting the daemon** (issue #163).
  Issue #134 gave the stretch BEFORE the AI answers a fail-closed guard; past
  the answer everything still propagated, so a transient SQLite miss — an
  operator's ``export``/``validate`` holding the write lock — discarded a
  paid-for decision or exited over an audit commit whose plan the engine had
  already committed and armed. The two scheduler-owned persists (the §3.1
  ``pending_raw_response`` store and ``_finalize``'s audit commit) now retry
  in-process, keeping the decision and, past the gate, its cached
  ``start_plan`` registration — never re-asking the AI, never re-gating — the
  live driver's ``_PendingResponsePersistError`` /
  ``_PlanRegisteredPersistError`` split, expressed as return values because
  paper's synchronous poll loop has no safe mode. Bounded at ten failed polls
  in a row (any persist that lands clears the streak), after which the
  exception propagates after all: a fault that outlives the bound is not the
  transient lock the lane exists for, and containing it forever would wedge
  the run invisibly (the attempt row stays ``in_progress``, so the issue #50
  streak and ``validate``'s exit 4 never fire while the lease heartbeat keeps
  reporting a healthy daemon). Escalating restores the pre-#163 exit as a
  deliberate signal, and the RUNBOOK now says what a restart does with each
  lane (the store lane re-asks within its §3.1 budget; the audit lane cancels
  the committed plan and re-gates), since neither guarantee outlives the
  in-process retry.
  Re-parsing a stored response on resume now fails that cycle closed like any
  other non-retryable error — a raise there is deterministic, so propagating
  it crash-looped every supervised restart — and the response text is logged
  in full before the terminal row clears it, because ``ai_outputs`` never
  stores raw text and that row was its only durable copy. Terminal rows on
  both lanes now clear ``pending_raw_response``, so no ``api_failed`` row
  presents a consumed response as resumable state. The one post-answer step
  given no containment at all is an exception escaping the engine's
  ``start_plan``: the engine fail-stops (a partially committed plan may
  exist) and refuses every later call, so the position would sit unwatched
  inside a live-looking process — the supervisor's restart rebuilds it from
  the store. Other exits remain and are now named in the RUNBOOK rather than
  implied away: the escalation above, a failure of the terminal ``api_failed``
  write itself (no retry lane — live's ``pending_fail`` has no paper
  counterpart yet), and the cycle-boundary scheduling writes outside every
  guard.

- **dataflows: the date sentinel and the tool descriptions tell the model
  the truth about disclosure-only dates, legal omission, and refusals**
  (issues #144, #140). The shared refusal sentence told the three
  disclosure-only getters' callers their data "cannot be bounded to a point
  in time" — but Polymarket odds and the live fundamentals are never bounded
  by ``curr_date``; it only gates the as-of disclosure, and the wording
  invited retrying historical dates against a live snapshot. ``DateKind``
  gains ``"disclosure"`` ("the report cannot say whether the live {what} are
  as of that date") and that kind's retry sentence offers omission ("or omit
  it") — the model failing right now reads the sentinel, not the description.
  Derived from the kind, never a free flag: the statement lanes' date
  genuinely bounds (look-ahead filtering), so they keep the bounding sentence
  and never advertise the omission that would switch that filter off, even
  though their date-less #73 lane stays legal.
  ``get_fundamentals``'s wrapper makes ``curr_date`` optional like its three
  statement siblings — a tool-schema change the model sees (required →
  nullable-with-default), not just wording — so the omission lane it
  advertises is one its schema accepts, via explicit JSON ``null`` too
  (all four are ``str | None`` now). The fundamentals analyst's prompt
  scopes that exit: fix the format first, omission is the last resort and
  comes back live and undated. Every date-taking tool description now names
  the sentinel it can return, as its own paragraph, attached structurally
  (``tool_notes.notes_date_sentinel`` appends
  ``utils.date_sentinel_note``) instead of hand-written per wrapper — eleven
  wrappers said only "a formatted report" — and a test iterates the runtime
  tools so a dropped note turns red. The echoed value is re-capped AFTER
  ``repr`` (escape expansion grew a "capped" hostile value 4-10x, control
  characters to ~800 chars), by whole characters with balanced quotes; a
  truncated non-string echo re-closes its outermost delimiter; the refusal
  computes its echo once for the log line and the sentinel.
  ``sanitize_untrusted`` / ``MARKDOWN_CONTROL`` / ``EMPHASIS_UNDERSCORE`` /
  ``MAX_UNTRUSTED_CHARS`` are declared supported API for vendor modules, and
  deribit's private ``_MAX_UNTRUSTED_CHARS`` alias is gone.

- **hyperliquid_perp: the window an owning command opens a store in before
  it may upgrade it is declared, floored and race-safe** (issue #147).
  `paper`, `live` and a real `live-smoke` run open a populated store as-is
  and consult the run lease before migrating (issue #129); what they may
  touch in that window lived in three docstrings. `schema.LEASE_READABLE_SINCE`
  now names the floor (v3, where the lease columns arrived), a test runs the
  actual pre-lease readers and the lease write against a store built at
  every version from that floor up, and `Database` refuses an older populated
  store by name under both non-migrating policies — the owning commands and
  the reporting ones (`validate` / `export` / `--gate-status` /
  `live-smoke --dry-run`) print the same sentence and the same remedy —
  instead of letting an owning command's first lease read exit 2 as an
  `OperationalError`. `apply_migrations` re-checks
  each version inside its own `BEGIN IMMEDIATE`: two owning commands started
  against the same behind store in the same moment both saw "not applied"
  outside the lock, and the loser re-ran the winner's `ADD COLUMN` and died
  on `duplicate column name` — it now skips the version, and refuses by name
  if the winner was a newer build. RUNBOOK-live gains the pid-recycling row:
  `live`'s pre-migration lease peek holds no lease and so exempts no pid, not
  even its own, so a hard-killed `live` restarted under a recycled pid is
  refused until the lease goes stale; that refusal's message now ends with
  `(this process is pid N)` so the row can be matched after the process is
  gone (the `already being driven` prefix a supervisor may grep is unchanged).
- **dataflows: a vendor being down is one router reaction whichever vendor
  it was, and a fallback's "no data" after it is not a verdict on the
  symbol** (issues #142, #137). `route_to_vendor` let a no-data verdict
  outrank every recorded failure, so a chain whose primary answered a 5xx
  (or could not be reached) and whose fallback had no rows told the agent
  `NO_DATA_AVAILABLE ... The symbol may be invalid, delisted, not covered` —
  a false statement the agent reasons from — with the outage reduced to one
  log line. The router now remembers the first vendor that was down — the
  `VendorUnavailableError` lane, or in the generic lane an `OSError` that
  either carries no HTTP status (unreachable) or carries a 5xx or a 401/403
  (down, or refusing this client; judged by the status the exception
  carries, since yfinance's `HTTPError` is curl_cffi's, not `requests`') —
  and the sentinel, under the same prefix and whichever position the down
  vendor held in the chain, names that vendor and says to treat the symbol
  as unconfirmed rather than invalid; a no-data verdict beside a plain error,
  or beside a vendor that answered any other status, keeps the old wording.
  What the sentinel quotes of the outage is flattened (`sanitize_untrusted`)
  for the typed lane and the status or exception class alone for the generic
  lane — a requests message carries the request URL, API key included. The
  outage type was yfinance's alone: FRED, Polymarket, Farside and Alpha
  Vantage all left a 5xx to `raise_for_status()` as a `requests.HTTPError` —
  the generic lane, logged as a bug with a traceback; Polymarket's transport
  handler caught it (and a non-JSON body, which `requests` raises as a
  `RequestException` too) and returned a "network error" paragraph the
  router read as an answer. Each now maps a 5xx — and, for the JSON vendors
  FRED and Polymarket, a 2xx body that is not JSON — to
  `VendorUnavailableError` at its request boundary through the
  shared `utils.raise_for_http_status` / `utils.json_body_or_outage`; every
  4xx keeps its vendor's handling, and Farside still serves its stale cache
  from a 5xx exactly as from a network error. Separately, an
  `UnsupportedIndicatorError` — the caller's indicator name, which the tool
  wrapper renders as one line of report text — now outranks a vendor's
  failure at the verdict unless a vendor was down: on the chain
  `alpha_vantage,yfinance` with no Alpha Vantage key, a typo used to abort
  the run on the missing key.

- **hyperliquid_perp: the reconciler's fill cross-check window follows the
  backfiller it holds** (issues #149, #159, #151). The invalid-local-fill
  cross-check window was a module constant derived from
  `fill_backfill.DEFAULT_LOOKBACK_SECONDS`, equal to every `FillBackfiller`'s
  own `lookback_seconds` only by coincidence — the first wiring to pass a
  narrower lookback through would have had the cross-check call every local
  fill between the two windows "a fill the exchange denies". The window (and
  the operator warning that renders it) is now read off the bound
  backfiller's new `lookback` property at each sweep; the whole-hours refusal
  moves from import to the binding. `LiveReconciler` refuses a non-callable
  `fetch_open_orders` / `fetch_clearinghouse` / `fetch_fills` at construction
  instead of reading it as a failed exchange read every sweep, and
  `set_reconciliation_action` — the daemon's overwriting `action_taken`
  writer — accepts machine vocabulary (`MACHINE_DISPOSITIONS`) only; a
  human's disposition goes through `stamp_reconciliation_action_if_unset`.

- **hyperliquid_perp: a YAML `.nan` / `.inf` in a Decimal config field is a
  named config error, not a traceback** (issue #128). `decimal_from_yaml`
  accepted the non-finite float PyYAML produces, and the config dataclasses'
  own range checks (`risk.leverage <= 0` and the like) then raised
  `decimal.InvalidOperation` — an `ArithmeticError` the config-error lane does
  not catch, so the operator got exit 2 and a decimal traceback instead of the
  key name. The converter now refuses non-finite values as a `ValueError`
  (`config key 'leverage': expected a finite number, got nan`), so every
  downstream comparison is finite; the drift comparator's `ArithmeticError`
  clause stays as defence in depth with its test re-pointed at a parser that
  actually raises one.
- **hyperliquid_perp `paper` / `live`: the store is migrated only once no
  other process owns it** (issue #129). Both opened the store with migrate-on-open and
  reached the lease check afterwards, so a new build started by hand while the
  old daemon still ran upgraded the schema underneath it on the way to being
  refused — the ordering `live-smoke` already corrected. An existing store is
  now opened as-is; `paper` migrates inside the lease-holding block, and
  `live` — whose identity/off-coin reads and `--create` write sit between the
  open and its lock — first asks two read-only ownership questions (a fresh
  sibling lease on the wallet; a fresh lease on the run itself, via the new
  `run_lock.peek_run_lock`) and migrates once both say nobody owns the store,
  still taking the real lease later — so a held lease now refuses `live`
  before the §20.2 smoke-gate check rather than after it (a run that is both
  gate-closed and lease-held exits 1 with the lease message, not 4). The three
  commands share `cli._common._migrate_owned_store`, which also closes the
  store-wide half of the hazard: the lease is per-run but a migration rewrites
  the whole file, so when an upgrade is actually owed, a fresh lease on ANY
  other run in the store — the other network's run RUNBOOK-live §7.3 keeps in
  the same `live_trading.db`, or a paper sibling — refuses it by name (a store
  that is already current never refuses). `Database`'s deferred open now
  settles the two edge cases itself: a store migrated by a NEWER build is
  refused at open, before `paper` or `live-smoke` stamps a lease into columns
  it does not know, and an empty store (no file, or a file with no schema yet)
  has no owner, so it is built in full on the way in.
- **hyperliquid_perp: one agent-key refusal for both signing entry points**
  (issue #126). `live` and `live-smoke` each carried their own copy of the
  "agent key is not set" check — which is how #82 fixed one and missed the
  other. `cli._common._require_agent_key` now owns it, alongside
  `_require_api_key`; the two commands' messages are unchanged, and the
  `dotenv_diagnosis` suffix is appended by the helper for the network's actual
  variable so no caller can drop or misdirect it. The `MIN_VOLUME_PROFILE_WINDOW`
  comment also records why that floor stays in `common.constants` rather than
  on a `MarketDataConfig` field.
- **dataflows: `get_prediction_markets` refuses an unusable `curr_date`
  instead of dropping it** (issue #139). Its `curr_date` does not bound the
  data — Polymarket serves live odds only — and was read solely by
  `live_snapshot_note`, which degrades to `""` on a date it cannot parse, so
  `"2026/08/18"` drew a full report with no disclosure: today's odds, served
  as that date's, in the same turn every sibling tool answered
  `INVALID_CURR_DATE` (#119). The getter now refuses a supplied-but-unusable
  date with the shared sentinel before any request, as the two fundamentals
  getters — whose `curr_date` is the same kind of disclosure-only input —
  have since #89; `None` remains the no-disclosure lane, and the empty
  string, being supplied, is refused rather than treated as omitted. The
  judge is the strict one those getters use, so a datetime object or an ISO
  timestamp — which the disclosure helper's lenient reader used to accept —
  is refused too; the tool schema has always declared `yyyy-mm-dd`, and its
  description and the news analyst's hint now say the format is enforced
  and that the argument should be omitted rather than guessed. The
  StockTwits block, the helper's other unguarded caller, is deliberately
  unchanged: its `curr_date` is the graph's own `end_date`, not a model
  argument, so an unparseable one is a programming error: the helper logs
  it, the block renders without a note, and the `get_news` call beside it
  in the sentiment analyst already surfaces the same bad date as
  `INVALID_END_DATE`.
- **dataflows: a Yahoo outage page is no longer read as "no data" on the
  yfinance paths that parse the body before the status** (issue #136).
  `Ticker.history`, `get_news`, `Search` and the second
  (fundamentals-timeseries) fetch behind `info` call `.json()` on the body
  without checking the status, so a 5xx HTML page reached them as a
  `JSONDecodeError` — not the `OSError` #116 let out — and the un-hidden
  window restored it to the library's empty answer: `get_news` reported
  "No news found", `get_global_news` "No global news found", `get_stock_data`
  and `get_fundamentals` the `NO_DATA_AVAILABLE` sentinel, which outranks the
  recorded failure in `route_to_vendor`, so the fallback vendor was never
  tried. Yahoo's "Will be right back" page (yfinance's `YFDataException`)
  left the window raw and the getters' broad handler rendered it as "Error
  fetching ..." prose. Both now leave `yf_fetch_unhidden` as the new
  `VendorUnavailableError` — the vendor answered, but not with data — which
  the getters' existing `except VendorError: raise` lets out and
  `route_to_vendor` handles in a lane of its own: the chain goes on, and the
  warning carries no traceback (the generic lane reserves that for a bug).
  Yahoo answers JSON for every genuine "no data" case, so an unparsable body
  never was one; the 404 verdict (an unknown or delisted symbol) is unchanged.
  `get_global_news`'s `yf.Search` now runs inside the same window as every
  other yfinance leaf rather than plain `yf_retry` — it was the one call that
  could observe a sibling tool's un-hidden window through the process-global
  flag. The quoteSummary payload `info` had already fetched when its second
  fetch fails is still discarded by yfinance; the getter reports the outage
  rather than reaching into the library for it.
- **dataflows: an optional-category getter refuses an unusable `curr_date`
  instead of reporting the vendor down** (issue #119). The seven
  date-bounded getters behind `OPTIONAL_CATEGORIES` — Fear & Greed, both
  ETF-flow vendors, FRED macro, Deribit options, the SoSoValue economic
  calendar and BTC treasuries — now answer the shared `INVALID_CURR_DATE`
  sentinel before any request for a `curr_date` that does not parse (`""`,
  `"abc"`, `"2026/08/18"`, `None`), the verdict the core-category tools have
  given since #109/#111 (Polymarket's `curr_date`, a disclosure input rather
  than a bound, was left unchanged here — see #139 above). They used
  to raise — a bare `strptime` ValueError from four of them, a vendor-typed
  error from the other three — which `route_to_vendor`'s optional lane
  rendered as `DATA_UNAVAILABLE: optional <category> could not be
  retrieved`, so one bad argument drew "fix the date and retry" from
  `get_stock_data` and "this source is down, proceed without it" from every
  positioning and sentiment tool in the same turn. The shared sentinel now
  flattens markdown control characters in the echoed value and caps it, the
  guard Deribit and SoSoValue carried in their own messages (now the one
  definition, `utils.sanitize_untrusted`) — with one difference, since the
  echo goes back to its author: a marker at the value's edge becomes a space
  rather than vanishing, so a date refused only for a stray `_` does not
  come back looking valid; a clean value is echoed unchanged. Each refusal
  leaves one `INFO` log line naming the argument and the data it would have
  bounded — returned rather than raised, it never reaches the router's
  warning lane, so this is an operator's only trace of a model resending an
  unusable date. Two loose ends from #118 close with it (issue #120):
  `alpha_vantage_common.format_datetime_for_api` accepts only `yyyy-mm-dd`
  (its passthrough-stamp, `"%Y-%m-%d %H:%M"` and `datetime` branches were
  unreachable once both news getters refused anything else up front), and
  the verified-snapshot header and its no-rows detail print the requested
  date in ISO, so an accepted `2026/08/18` no longer sits beside a sibling
  tool's `INVALID_END_DATE` for the same string. The four fundamentals tool
  descriptions now say the sentinel is a possible answer (issue #112); the
  optional tools' descriptions are a follow-up.

- **dataflows: a yfinance transport failure is no longer read as a successful
  report** (issue #116). Every yfinance leaf — fundamentals, the three
  statements, insider transactions, both news getters and both stockstats
  indicator paths — re-raises `OSError` ahead of its broad handler, which used
  to turn a reset or a timeout into `"Error retrieving ..."` prose
  `route_to_vendor` records as an answer: the chain stopped at the vendor that
  had just failed and the agent analysed the error sentence (on the indicator
  window, after re-running the failed fetch once per day and rendering a column
  of blanks). Measured on yfinance 1.4.1: it fetches through `curl_cffi`, whose
  request exceptions escape `info`/`insider_transactions`/news unwrapped and,
  like `requests.RequestException`, subclass `OSError`, while nothing in
  yfinance's own `YFException` family does — so one clause covers both
  transport libraries and leaves the taxonomy lane and the library-bug
  degradation unchanged. The clause alone could not reach the failures
  yfinance's own scrapers swallow under `hide_exceptions` — a statement, a
  price history, an insider-filing frame or a news list answered empty,
  `info` a `None` — so `yf_fetch_statement` is now the general `yf_fetch_unhidden`
  and every one of those calls goes through it: a throttle, a reset, a
  timeout, an HTTP 5xx or a 401/403 (Yahoo refusing the client) comes out;
  an HTTP 404 (Yahoo's verdict on an unknown or delisted symbol) and
  anything else is restored to the empty answer the library would have
  given, so those still reach the no-data lane. Operator-visible
  consequence: the shipped single-vendor `yfinance` defaults now fail the
  tool call on a network failure instead of serving error prose; a fallback
  chain (`yfinance,alpha_vantage`) gets its turn. Still outside this fix,
  because yfinance parses the body before it looks at the status: a 5xx HTML
  page on the price history or on `info`'s second (fundamentals-timeseries)
  fetch reads as no data, and on both news getters as "No news found". The
  `get_indicators` tool wrapper now renders only
  the new `UnsupportedIndicatorError` as report text; `VendorNotConfiguredError`
  (a `ValueError`) and the router's own configuration errors reach the ToolNode
  as failures instead of being pasted into the market report (#117). Alpha
  Vantage's indicator descriptions are a module-level registry checked before
  any request, the shared statement filter refuses an unusable `curr_date` on an
  empty frame too, and a served statement coerces its fiscal-period labels once
  (#112, #117).

- **hyperliquid_perp live: the venue-identity fault is bounded at every
  orderStatus consumer, not only in protection** (issue #80). The consecutive
  "answer is not about our cloid" counter that PR #79 kept inside
  `ProtectionManager` now lives in a `VenueIdentityMonitor` shared by
  protection's two probe sites, the reconciler's per-order tiebreaker/settle
  reads and the kill switch's shutdown disarm cross-check, so a persistent
  misroute latches the manual `venue_identity_fault` safe mode wherever it is
  observed — the reconciler escalates after each pass, and the CLI persists the
  escalation after the §18.2 shutdown sweep so the next boot refuses to start
  instead of every shutdown blocking its disarm with only a log line. Transport
  failures stay neutral; every consumer's fail-closed verdict is unchanged, and
  its audit text now names the family (`answered unusably (venue identity
  fault)` vs `failed`). Forensics: an unreadable orderStatus answer carries its
  whole payload on the error and is written to
  `payloads/<run_id>/orderStatus-<cloid>-*.json`, matching what the order-ack
  and fill paths already keep.

### Added

- **hyperliquid_perp: the decision context carries the account's own
  position and the marginal cost of every legal move (prompt
  `phase2-target-v4`).** The 2026-08-27 `/paper-review` of paper-BTC-2 found
  the model resizing in >= 10-point jumps at the deadband's edge and
  re-adding exposure it had just cut — churn the gate's advertised thresholds
  shaped rather than stopped, from a context that never told the model where
  it stood. The daemon provider (paper and live) now reads the run's books
  (`paper/position_facts.py`) and the new pure pricer
  (`domains/perp/marginal_cost.py`) attaches a `Position:` section:
  side/size/entry/unrealized PnL, committed margin % of equity, last fill,
  holding cost per 8h at the current funding rate, and — per displayed legal
  target — the notional traded, the ROUND-TRIP cost (fee and slippage on
  both legs, from `paper_trading.execution`, 19 bps under the defaults) and
  the same restated as breakeven bps. Facts and prices only: no gate rule,
  no accumulated (sunk) cost. Flat renders one line; unusable books (no
  ledger, equity <= 0) omit the section with a WARNING. The one-shot CLI
  stays position-blind. `context_shape` gains `position` (open vs flat is
  the account's state, already on `ai_inputs.current_position_side`, not a
  shape); the format block is unchanged (same digest). Not cherry-picked to `deploy/paper` until the
  current A/B segment has its >= 8-episode review.

- **US economic calendar + corporate BTC treasuries (SoSoValue).** Two new
  news-analyst categories for crypto assets, served by the SoSoValue key
  already used for ETF flows (shared plumbing — auth, request envelope, error
  taxonomy, clock/cache-age helpers — extracted from `sosovalue.py` into
  `sosovalue_common.py`; four deltas for the ETF path: an out-of-range int now
  fails the finite-number check instead of raising, vendor text reaching a
  raised message is flattened through the shared markdown sanitizer rather than
  raw-sliced, the unset-key message names the SoSoValue-backed category
  generically instead of the ETF chain, and a cached fund carrying two rows for
  one date is now rejected at read time — previously whichever copy the file
  listed first was served as that day's flow). `economic_calendar`
  reports the scheduled US releases from `curr_date` through the next two
  weeks (today included) with consensus forecasts
  and the trailing window's releases with actual-vs-forecast surprises, for a
  live-verified whitelist of high-signal events (the API has no importance
  field, so the whitelist is the importance filter; calendar names outside it
  appear name-only). Scheduled rows never render an actual and released
  figures appear only on or before `curr_date` (lookahead-safe); surprises
  are computed only when actual and forecast share a unit; the report flags
  that the feed carries no Fed rate-decision events at all, and frames event
  risk as a regime/risk modifier rather than a directional signal.
  `btc_treasuries` reports combined and top-5 holdings across the 15 largest
  tracked corporate holders plus the window's disclosed changes — buys and
  disposals (numeric strings normalized at the parse boundary; the API's
  `avg_btc_cost` field is live-verified unusable and never rendered), with
  holdings-only disclosures rendered as the implied change from the prior
  filing (carrying no cost or implied price, since that change spans
  everything since that filing); ETH and other recognized risk assets get the
  BTC data as a labelled
  market-wide demand proxy. Both categories are optional (sentinel
  degradation), cache on rolling snapshots with stale fallback, and **ship
  disabled** (`"none"`): the key already sits on deployed boxes, so landing
  them enabled would change a running paper deployment's analyst input
  surface with no server-side action to date the change from — flip them
  together as one deliberate, separately dated cutover, clear of the
  `options_data` one (already dated 2026-08-12), so the two input-surface
  changes stay attributable apart.
  Both reports state the semantics of what they render rather than leaving
  them to be inferred: the unit each figure carries (a payrolls actual of
  `-23` is thousands of jobs), that a surprise is actual minus forecast and
  its sign is not a directional verdict, when the snapshot was fetched even
  when it is fresh, which aggregate figures mix filed with derived values,
  and — when a section is empty — whether that is a quiet window or this
  snapshot's own coverage gap. A provider that merely reshapes its output
  (a longer calendar, a repeated calendar date, an unreadable calendar day-row,
  comma-grouped numbers, a listed company with no filings yet) degrades to a
  disclosed, counted partial rather than failing the category into a stale
  serve that expires — the calendar is parsed before any history request, so
  failing it over one bad row would discard every tracked event's figures too.
  An unreadable day-row is disclosed by the dates it cost (a row whose only
  fault was its event list still carries a usable one) and shortens the cache
  TTL, so the hole is retried in hours rather than re-served for the full
  period — to a dedicated middle value, not the shortest one, which stays
  reserved for failures that are transient by construction; a permanently
  malformed provider row on the shortest TTL would be a standing fivefold
  request amplification with no path back. The count stays the authority on how
  much was dropped: a row that lost its date too is counted but cannot be
  named, a date still rendered anywhere in the report — from the calendar or
  from a tracked event's history, which the tables draw on equally — is
  withheld rather than listed as lost, and a long list is capped so a wholesale
  contract break cannot push kilobytes of dates into the prompt.
  Coverage claims are worded so that content **this client** dropped is never
  read back as the provider's own silence: the snapshot's calendar span is
  labelled as the snapshot's rather than the provider's, and where a caveat in
  the same header already names the cause of a short calendar — a dropped row,
  or a snapshot fetched before the report's date — the report names it too
  alongside it — but only where that cause could actually account for the gap.
  A dropped row the report can place before the calendar's last dated entry, or
  a dropped event *name* that left every day-row past that entry standing,
  explains nothing about a short forward tail and is not offered as if it did;
  and the caveat naming the drop now claims each end of the rendered span
  separately, so it cannot re-raise a possibility the sentence above just
  declined. Reading an empty window as genuinely quiet
  additionally requires that the scheduled table really is empty (it is fed by
  forward-dated event histories as well as by the calendar) and that the
  snapshot is current, and it no longer extends to events this feed does not
  carry at all, which would have contradicted the standing Fed-decision caveat.
  A non-integer `look_back_days` is reported as this vendor's error class
  rather than escaping as a raw `TypeError` (an unparseable `curr_date` is
  answered by the shared refusal described above rather than raised, since
  #119), and the treasuries coverage denominator no longer
  presents a client-shrunk listing count as the provider's own.
- **Crypto options-implied volatility (Deribit).** A new keyless `options_data`
  category, bound to the **market** analyst for crypto assets only (vol regime
  is a technical read, so it sits alongside the indicators rather than with the
  flows/sentiment tools on the news analyst). The report carries Deribit's DVOL
  index — latest reading (always with an as-of date), 30-day min/max and a
  365-day percentile — plus ATM (50-delta) implied vol, the 25-delta
  call and put vols, and the 25-delta risk reversal (RR25 = call IV − put IV),
  read for one expiry inside a **bounded band** around 30 days: within
  `MAX_TENOR_DISTANCE_DAYS` (±15) of the target and never inside the 7-day
  pin-noise floor. Wing vols come from an undiscounted Black-76 forward delta (Deribit
  quotes `interest_rate: 0.0` on every listed option), interpolated between two
  **strike-adjacent** listed contracts, and each wing is rendered with the two
  strikes behind it. Two guards protect that number, because one collapsed or
  stale `mark_iv` corrupts both a contract's IV and its delta. Ordering by strike
  rather than by delta stops a bad quote pairing with a non-neighbour; and the
  bracket must additionally sit in a stretch where delta falls with strike, as it
  does on any well-formed smile. The second guard is not redundant: strike
  adjacency alone leaves the wing at the mercy of a bad quote sitting *inside* the
  bracket it legitimately borders, which printed exactly the strikes a reader
  would expect and so had no visible symptom at all — a 61000 put collapsing to
  0.5% IV moved RR25 from −4.74 to **+2.33**, reporting the opposite volatility
  regime. A point the chain cannot bracket, or whose local smile is not monotone,
  is reported `n/a` rather than extrapolated or guessed.
  It shipped **disabled** and was **cut over to `"deribit"` on 2026-08-12**, so
  the category is on by default. Being keyless, shipping it on at merge time
  would have changed a running deployment's analyst input surface the moment the
  code landed, with no server-side action to date the change from; the dated
  cutover is that action. The perp engine's config overlay carries a fixed key
  list and does not pipe `data_vendors` through, so for that deployment this
  default is the live value and switching the category back off is a code change.
  The DVOL history is date-filtered to `curr_date` (bounded server-side and again
  on the parsed rows) and lookahead-safe to the day; the candle dated today (or
  later, when the fetch crossed UTC midnight) is
  still open, so the report calls the series "readings" throughout and labels that
  one rather than passing an intraday level off as a settled close. The chain
  endpoint takes no date, so it is **withheld for a `curr_date` earlier than
  today** and said to be withheld — quoting the current chain on a past date is
  future information, and a prose warning is not an auditable guard. A `curr_date`
  up to `MAX_FUTURE_DAYS` (1) *later* than the UTC clock is served (callers derive
  it from a local clock, so east of UTC it routinely runs hours ahead; the live
  chain is then never later than the analysis date — predating it outright, or
  falling inside it when the clock reaches that date mid-run) with a note saying
  which of the two holds, and
  the feed is never called late against a date that has not arrived. Further ahead
  than that is a mistyped argument rather than a timezone — `curr_date` arrives
  from an LLM tool call — so the chain is withheld again, with its own note. The
  chain also re-reads the clock immediately before fetching rather than reusing the
  one taken before the DVOL half, so the printed snapshot instant is when the chain
  fetch begins, and a run whose DVOL half timed out across UTC midnight cannot
  serve day D+1's chain for `curr_date` = D.
  The min/max range and the percentile are computed over **different windows** —
  30 days and 365 — and printed as separate lines, each naming its own span and
  its own sample count. A percentile is a claim about the volatility *regime*, and
  a month cannot support one: through a sustained high-vol stretch every reading in
  the window is high, so a 30-day percentile sits mid-range even at a multi-year
  extreme, muting the signal exactly when volatility is what matters. The count
  travels into the closing sentence too, because "the 365-day window" on its own
  reads as one observation per day and that clause is what gets quoted alone.
  A percentile is stated only when its window holds at least 10 daily readings:
  the latest reading is itself in the sample, so a percentile over n of them
  cannot read below 100/n, and a stalled feed would otherwise always report its
  one surviving observation as the top of its own range. The min/max range needs
  two readings for the same reason: at one, the min and the max are both the level
  already printed above, and "min 62.30 / max 62.30" is the strongest possible
  claim about the regime — a month of pinned volatility — manufactured from a
  single observation, with no lag note beside it because a feed that stopped for
  four weeks and resumed today is not late. A window with no readings at all
  reports no range either. The closing sentence restates the
  figures and defines them — it deliberately does not characterise them, since it
  is re-read verbatim by the research and risk agents downstream and a negative
  RR25 is the resting state of crypto options rather than news.
  Only contracts carrying open interest enter the smile: the two guards above
  defend the wing against a bad quote that *inverts* the smile, and nothing else
  defended it against one that merely sits there being wrong. An unheld strike is
  where a stale or purely modelled mark lives, and such a quote can be perfectly
  monotone with its neighbours — passing both guards and printing the very strikes
  a reader expects. If the eligible expiry nearest 30 days cannot be used — it
  fails to bracket both wings, or it carries no usable forward — the
  next eligible one is used and the report says so rather than repeating that this
  is "the expiry closest to 30 days"; a labelled neighbouring skew is a better
  input to a risk debate than an all-`n/a` section, and the tenor is printed both
  in the section and in the closing sentence. Both branches of that sentence name
  the same exclusions, so stepping to the second candidate no longer drops the only
  line that states them. The fallback is **one step only**, and it can only land on
  another expiry inside the band. Nothing outside the band is read at all: a risk
  reversal is not tenor-invariant — the 25-delta strikes on a 300-day expiry sit
  nowhere near the 30-day ones, and every downstream agent reads this number as a
  ~30-day figure — so a thinned book whose only qualifying expiry is 96 days out
  now yields **no skew** instead of a 96-day RR25 rendered under a 30-day heading
  with `is_fallback` false, corrected only by a number a downstream summary drops.
  That sentence also states when a risk reversal is **not** in the report and
  why — withheld by policy, a chain that yielded no usable surface, or wings the
  chain does not supply — instead of simply omitting the clause. That sentence is
  the one line a downstream summary keeps, so an absence marked only by a missing clause
  was precisely the signal that did not survive the hop: a backtest, a proxied
  asset and a chain outage each produced a closing sentence differing from a
  healthy report's only by something that was not there. A chain that was
  attempted and failed now also carries its own italic header caveat, which the
  three withheld-by-policy states already had and an outage did not.
  **The same treatment now covers the DVOL half and the chain degradations that
  change what the printed figures mean.** The closing sentence states the DVOL
  **level** unconditionally rather than only as the base of a percentile — gating
  the whole clause on the percentile made an outage, a window too thin to rank,
  and a feed stalled past a year all fall silent identically, while the body
  above carried a usable level throughout — and names the half's absence with its
  cause when it failed, alongside a matching italic header caveat whose only
  previous trace was *subtractive* (a dropped clause on the source bullet). The
  closing sentence also now carries a fallback expiry and a missing ATM point, and — where a risk
  reversal is printed, that being the case where the line states a wing vol to
  qualify — each 25Δ wing interpolated across a bracket wider than
  10% of the forward, both of them when both are that wide: each changes which
  quantity the figures describe, and each was disclosed only in the body a
  summary drops. Sentences that named a cause the code does not support were
  corrected — "the options chain could not be read" for the several causes that
  are a successful 200; "the newest reading Deribit has published at all" and "the
  index has not printed since" on a historical date, asserted about a live feed
  from a series this module deliberately truncated at `curr_date`. Counts are
  labelled **usable** and readings rejected as non-positive are disclosed by
  count, so a window this module partially emptied is no longer described as a
  sparse calendar window; the too-few-to-rank floor is floored rather than
  rounded, which at six readings had claimed a bound the figure could breach.
  A DVOL candle is now also rejected when its **low is not positive, or its open
  or close falls outside its own high/low range**, disclosed as its own count
  with the newest date it reached. The positivity term is keyed off the low, which
  the ordering terms beside it extend to all four prices: previously only the
  close was sign-checked, so a candle carrying an open of `-5` and a low of `-10`
  beside a plausible close published untouched.
  The row had been guarded on one side only: a close of `0.0` was refused as
  broken while a close of `3000.0` inside a 39/41 candle became the headline
  level, the 30-day maximum and the percentile basis with no caveat anywhere.
  This is also the only check that sees a **reordered candle** — a permuted row
  passes the length-and-finiteness shape guard, and the day's low is then read as
  its close on every row indefinitely. The **latest reading is labelled usable**
  in the headline and in the `_Reading:_` line for the reason the counts already
  were: a rejected candle can be dated later, and the rejection notes print that
  date.
  A DVOL reading older than **`MAX_DVOL_STALENESS_DAYS` (14)** is now withheld
  rather than served with a caveat, measured from the earlier of the analysis date
  and the clock — the same reference the rendered lag note uses, so the refusal and
  the report can never disagree at the boundary. The previous ceiling was
  whatever the fetch happened to span (375 days, a figure that moved as a side
  effect of widening the percentile window), so a feed stalled for weeks headlined
  a weeks-old print and ranked it against a window that still held enough readings.
  A **continuation cursor** in the DVOL response is now disclosed in the report
  instead of only logged, so a sample shortened by a truncated fetch is not read as
  the index publishing sparsely.
  Chain rows are now matched against the **requested currency**. The book-summary
  payload identifies its underlying only inside the instrument names, and the
  parser discarded that segment — so a misrouted or mis-served response rendered
  one currency's forward and smile under another's heading with no log line, no
  caveat and nothing downstream to catch it (the analyst prompt forbids
  reconciling the forward against spot). The check also turns away the linear
  `BTC_USDC-…` names, which otherwise parse and interleave a second,
  differently-margined book into one smile. The **Expiry used** line now states
  how many contracts Deribit lists for the selected expiry, so a thin smile can be
  distinguished from a chain this module's own open-interest policy thinned.
  `MAX_DATA_LAG_DAYS` drops from 2 to **1**, so a lag of two days — a whole
  missing day on a 24/7 daily index — now raises the italic stall note and carries
  its age into the summarisable line instead of passing as ordinary. A missing 25Δ
  wing now states WHICH guard refused it: a thin book, or a bracket rejected
  because delta rises with strike across it, which is a suspect quote rather than
  a market fact. When neither candidate expiry brackets both wings the one
  carrying more of the three smile points is used, ties going to the nearer
  expiry. `_is_finite_number` answers `False` for an out-of-range JSON integer
  instead of raising `OverflowError`, which had cost all six chain figures to a
  single row in defiance of `parse_chain`'s skip-don't-fail contract. The
  both-halves-failed raises now read the same `withheld_mid_run` classification
  the rendered sites do, and carry the caller's own symbol plus the fact that a
  proxied asset has no chain on ANY date — a SOL backtest had read as withheld
  for the date, implying a live date would serve it.
  Vendor error text and the caller-supplied `asset` are flattened before they
  are interpolated — whitespace collapsed and mid-line markdown markers
  removed; an unusable `curr_date` is refused with the shared
  `INVALID_CURR_DATE` sentinel before any of this runs (#119) —
  because the report is assembled into an LLM prompt and a fragment carrying line
  breaks could otherwise open a forged heading or a second `_Reading:_` line
  above the real one. The flattening is applied where the fragment enters the
  message rather than only where it renders, since the router hands an optional
  category's failure to the model as `DATA_UNAVAILABLE: ... ({error})`.
  Either half can fail without costing the other (any exception, not a fixed
  allowlist); losing both degrades the optional category to the no-data sentinel —
  as does losing DVOL alone on a date, or for a proxied asset, where the chain is
  withheld by design — and
  a throttle on every request actually made re-raises as `VendorRateLimitError` so
  the router keeps its rate-limit lane — including a lone DVOL 429 on a call where
  the chain was never attempted. This vendor reads chains for BTC and ETH, so
  another recognized crypto risk asset (SOL, XRP, ...) is served BTC's **DVOL
  level** as a market-wide crypto-vol proxy — labelled in the heading and named
  again in the closing sentence, so the framing survives whichever line a
  downstream summary keeps.
  The 25Δ skew is **withheld** for such an asset: a market-wide vol *level* is a
  defensible stand-in, but a risk reversal measures demand for downside in one
  specific underlying and does not transfer, and a caveat that has to survive every
  summarisation hop is not a substitute for not printing the number. A
  stablecoin or unrecognized symbol gets a no-signal note, the same classification
  farside applies to ETF flows. No rendered line claims Deribit itself lists
  nothing for those symbols — nothing at runtime checks that. Uncached by design
  (two GETs per call, one where the chain is withheld, and both halves
  freshness-sensitive), with one retry on transient faults only; a JSON-RPC error
  or any other 4xx is deterministic and raises immediately rather than being slept
  on and reported as unreachable, and an HTTP 429 raises the shared
  `VendorRateLimitError`. The crypto prompt paragraph carries three read-guards
  for comparisons the report cannot support on its own: the forward is Deribit's
  forward for the selected expiry and is expected to differ from spot, so it is
  not reconciled against the verified snapshot; DVOL and ATM IV share a unit but
  not a construction (a model-free 30-day index across the whole strike range
  versus one 50Δ point on one expiry), so the gap between them is neither a term
  structure nor a volatility risk premium; and RR25 has nothing to be ranked
  against at all — and neither has ATM IV nor the wing vols, since Deribit
  publishes no chain history, so each may be reported by level (RR25 by sign,
  magnitude and tenor) but never called elevated or extreme. Each exists
  because an agent asked for actionable insight will otherwise fill the vacuum
  with a regime claim the tool output does not support.
  The stock path's tools and prompt are unchanged.

- **SoSoValue is now the primary crypto spot-ETF flow vendor.** farside.co.uk
  has served a Cloudflare JS challenge to non-browser clients since 2026-07-27
  (zero successful fetches since), so `crypto_etf_flows` now routes
  `"sosovalue,farside"`: BTC/ETH US spot-ETF daily net flows come from the
  SoSoValue OpenAPI (free Demo key, `SOSOVALUE_API_KEY`), with Farside kept as
  a keyless fallback in case it ever unblocks. The report mirrors the Farside
  shape (US$m units, latest day / window cumulative / streak / leaders /
  recent-days table) and adds a since-launch cumulative, a fund breadth line
  (how many of the funds that filed moved together, how concentrated the
  flow was), revision caveats whenever any still-visible day's figure
  changed since the previous snapshot (issuers file over the US evening, so
  fresh days firm up in place), a restatement caveat when the since-launch
  cumulative shifted because a day *older* than the API's servable window was
  restated (invisible to the daily revision diff, which only covers visible
  days), and a reconciliation caveat when a fully-filed
  latest day's fund filings fail to sum to the aggregate — the sign that the
  fund listing itself is missing a fund (e.g. a newly launched ETF).
  Classification and rendering share one granularity: a flow below the
  report's 0.1 US$m render tick (which would display as `+0.0`) is not
  counted as a flow session, streak member, or leader, so the report never
  calls a figure it displays as zero a flow event. The
  aggregate endpoint alone decides vendor
  success — per-fund history failures (including a 200-with-empty-history
  response, which would otherwise silently wipe the fund's cached rows) and
  an empty fund listing degrade to a disclosed incomplete/absent
  breakdown, retried on a shorter 1-hour TTL; three consecutive
  transport-level history failures trip a circuit breaker that skips the
  remaining funds into the same disclosed path, so a hanging network costs
  a bounded number of timeouts instead of one per listed fund (API-level
  failures such as 429s still give every fund its own try) — and the cache discipline
  otherwise matches Farside (rolling per-asset file, 6h TTL, stale fallback
  capped at 14 days, failures never cached). Unsetting
  `SOSOVALUE_API_KEY` is the emergency-disable switch: the next call falls
  through the chain with no code change; the key itself is stripped of
  surrounding whitespace (Windows env-file CRLF), rejected without being
  echoed when it cannot travel in an HTTP header, and redacted from
  server-echoed error bodies — which are themselves length-bounded before
  they reach a raised message — so it can never leak into logs or report
  text.
- A vendor chain exhausted by nothing but rate limits (e.g. a single-vendor
  `crypto_etf_flows` override hitting an uncached 429) now degrades to the
  same no-data sentinel as any other optional-category failure instead of
  aborting the call with a bare `RuntimeError`; a real error elsewhere in
  the chain still takes precedence in the surfaced message.
- A mis-typed vendor name in an explicit comma chain is no longer dropped
  silently when a sibling name is valid: the router logs a warning naming
  the dropped vendor(s) while the survivors serve the call (an all-unknown
  chain still raises).

- **Crypto spot-ETF flows and Fear & Greed vendors.** Two keyless news-analyst
  data sources, bound only for crypto assets: BTC/ETH US spot-ETF daily net
  flows scraped from Farside (`crypto_etf_flows` / `get_etf_flows`, one rolling
  cache file per asset refreshed at most once every 6 hours, with a stale-snapshot
  fallback capped at 14 days) and the alternative.me Crypto Fear & Greed Index
  (`crypto_sentiment` / `get_fear_greed`, uncached, one retry on a transient
  failure). Both are lookahead-safe, honour a trailing `look_back_days` window,
  and degrade to a no-data sentinel when unreachable. A recognized crypto risk
  asset without its own spot ETF (SOL, XRP, ...) gets BTC flows as a market-wide
  proxy, marked as such in the report heading; a stablecoin or unrecognized symbol
  gets a no-signal note; the stock path is unchanged.
- Both reports disclose data staleness separately from fetch failure: a vendor
  that is reachable but has stopped publishing gets a data-lag caveat instead of
  being presented as current.
- **`"none"` disables a data category.** Setting a `data_vendors` (or
  `tool_vendors`) entry to `"none"` switches that category off: an optional
  category returns the no-data sentinel without opening a connection, and the
  analyst stops binding the tool entirely. Core categories reject it loudly.
  Previously a keyless vendor could only be stopped by editing code, having no
  API key to unset.

### Changed

- **hyperliquid_perp: the output-format block no longer tells the model the
  gate's threshold numbers (prompt `phase2-target-v5`).** The second half of
  the marginal-cost plan (PR-B; PR-A was `phase2-target-v4`). The 2026-08-27
  `/paper-review` of paper-BTC-2 put 27 of 48 confidences at exactly 0.72 —
  `resize_min_confidence` plus 0.02 — and every approved rebalance exactly
  one `rebalance_deadband_pct` from the last: rendered as numbers, the three
  thresholds (`min_confidence` included) were anchors the model steered to,
  and the gate rejected 1 of 48 while the churn it exists to stop went on.
  `decision_format_instructions` now states the three rules qualitatively
  ("too low is rejected", "only marginally away creates no order", "a resize
  that would actually trade is held to a higher confidence bar") and renders
  no threshold value; the legal grid and the effective ceiling still render,
  and the RiskGate enforces the numbers unchanged. Consequences for the
  segmentation keys: `format_fingerprint` follows what the model reads, so a
  `decision:` threshold edit no longer moves it (the run-id rule for strategy
  parameters still applies); `PROMPT_VERSION` moves to `phase2-target-v5`,
  so the next `deploy/paper` push starts a new `prompt_version` segment —
  time it after the v4 segment has its >= 8-episode review (phase2-spec §2.4
  records why v5-segment confidences cannot be pooled with v2–v4).

- **hyperliquid_perp: the context guards and the no-decision policy now live
  below the engines** (issue #122; pure relocation, no behaviour change). The
  decision cadence `CYCLE_INTERVAL` and the store's timestamp decoder
  `parse_instant` moved from `paper/scheduler.py` to `common/constants.py`
  and the new `common/instants.py` (the scheduler still re-exports both), so
  the freshness guard derives its "3 x the 4h decision cycle" ceiling from
  the shared constant instead of drift-locking a hand-written copy, and
  `paper/no_decision.py` — the issue-#50 escalation policy both engines and
  both validators consume — moved to `common/no_decision.py`, where importing
  it no longer loads the paper engine (its logger is now
  `contrib.hyperliquid_perp.common.no_decision`). The four pre-LLM context
  guards moved from `engine_bridge.py` to `domains/perp/context_guards.py`
  as public names (`context_refusal`, `context_refusal_message`,
  `warmup_threshold`, `UNUSABLE_CONTEXT_ERROR`), with `indicator_names` /
  `DEFAULT_INDICATORS` beside the vocabulary they resolve in
  `indicator_vocab.py`; `engine_bridge` keeps no re-exports, so tests patch
  `context_guards.warmup_threshold` directly. A shared `whole_hours_label`
  replaces the two hand-rolled whole-hours label guards, `schema.parse_interval`
  resolves a candle interval once for both `interval_to_ms` and the context's
  constructor, and `tests/common/test_layering.py` pins the guard family's and
  the policy's load-time import closures to `domains.perp` + `common`. The
  freshness tests' exchange-clock branch now also runs with the host two
  hours behind the exchange, pinning that skew changes the refusal's wording
  and never its verdict.
- **A vendor's rate limit is now discovered once per cycle by the router, for
  every vendor** (issue #114). `route_to_vendor`'s rate-limit lane is the one
  point every vendor's throttle passes through, so it now remembers a vendor
  that has just raised `VendorRateLimitError` for a short window and skips it
  in its turn without contacting it — the chain goes on in its configured
  order, and a chain with nothing else to say degrades exactly as it would
  have after being refused again (the throttle for a core category, the
  `DATA_UNAVAILABLE` sentinel for an optional one). Alpha Vantage's per-key
  daily quota, Deribit, and any vendor registered later are covered without a
  per-family copy. The latch mechanism and its window move to the new
  `dataflows.throttle` module; the router holds one latch keyed by vendor
  name, and **the yfinance latch PR #113 put in `yf_retry` stays its own**,
  for two reasons: the indicator path reaches that boundary only after the
  OHLCV cache `load_ohlcv` reads first, so a symbol whose bars are on disk is
  still served while Yahoo is being stood off from (a router-level skip would
  refuse it in front of the cache), and the verification snapshot builder
  calls into it without routing. Only a raised throttle arms the router's latch — a vendor that
  renders a partial throttle into its report (Deribit, when not every request
  was refused) is still contacted next time — and a `VendorRateLimitError`
  subclass can say its raise is not about the client's standing
  (`latches_vendor = False`): `YFinanceRateLimitError` does, because the
  standing-off is done behind its cache, and `SoSoValueRateLimitError` does,
  because it reaches the router only when the throttled call also had no
  usable cache, while its sibling tools answer the same throttle with a
  stale-cache report that a latch would have turned into `DATA_UNAVAILABLE`.
  When a chain ends on throttles alone, one actually met outranks a latch
  skip whatever the chain order, since it carries the vendor's own detail.
  Alpha Vantage's "premium endpoint" notice is no longer classified as a rate
  limit: it says the key lacks an entitlement it will not gain by waiting, so
  it now raises `AlphaVantageNotConfiguredError` like an invalid key (the
  router still moves to the next vendor; the notice stops being described as
  transient, and stops keeping every free endpoint unasked for the window).
  The daily-quota notice, which also mentions the premium plans, stays a rate
  limit, and any other premium-flavoured refusal still raises the entitlement
  verdict rather than returning to the caller as data. Separately, a failure
  `yf_fetch_unhidden` restores to the library's empty answer (a 404, an
  expected library condition, a scraper bug) no longer reaches `yf_retry`
  looking like data: it travels as an internal signal, so it neither clears
  a throttle latch a sibling thread had just armed nor makes `yf_retry`
  inspect return values. Cost only — what any caller gets is unchanged.
- **hyperliquid_perp: the remaining duplicated live constants are derived or
  drift-locked** (issues #102, #122). No behaviour changes. The exchange
  minimum order value moves to `common.constants.EXCHANGE_MIN_ORDER_NOTIONAL_USDC`
  (`live.config` re-exports it) and is now the paper `min_notional_usdc`
  default rather than a second `10`; `live.config.DEFAULT_SCHEDULE_CANCEL_SECONDS`
  names the kill-switch default and validation's fallback derives from it; the
  smoke suite's per-test floor is one `live.smoke.SMOKE_MIN_KILL_SWITCH_DEADLINE`
  shared by the dataclass default and the CLI (pinned `>=` the daemon default,
  not equal to it by rule); the reconciler's fill cross-check window and its
  operator warning derive from the backfiller's lookback; the equity-tolerance
  tests derive their fixtures from the constants and pin the bound on both
  legs; `LEGAL_NETWORKS` is locked to the SDK client's URL table; and
  `configs/hyperliquid.example.yaml` plus the RUNBOOK's threshold sentences
  are pinned to the constants they restate. `RetryableDecisionError` now
  checks `error_type` against `ERROR_TYPES` at construction, so a producer's
  typo fails on the raise instead of at the repository write boundary.
- **hyperliquid_perp: the reconcile vocabulary guard's two tails** (issue
  #104). No behaviour changes on the happy path. The orphan back-fill's
  `local_row_backfilled` stamp — the one case the sweep builds after its write
  — is now checked at import with the three case-less stamps, so an
  unclassified rename refuses to start the daemon instead of leaving an orders
  row with no case row explaining it. The disposition AST scan now covers
  every module under `live/` and resolves positional `ReconciliationCase` and
  stamp-writer arguments against the real signatures, not only the
  `action_taken=` keyword in `reconcile.py`.

- **Breaking for direct callers of `alpha_vantage_common.format_datetime_for_api`**
  (issue #120): it accepts only a `yyyy-mm-dd` string and raises `ValueError`
  for the `"YYYYMMDDTHHMM"` passthrough, the `"%Y-%m-%d %H:%M"` string and
  the `datetime` object it used to read. The routed news tools never sent
  those (both refuse anything else first), so only a direct caller notices.

- **Hyperliquid: the freshness guard's two bounds now describe a healthy
  feed.** Stale side (issue #92): the three-decision-cycle ceiling (12h) no
  longer clamps the candle-age limit below one bar. With
  `candle_interval: 1d` the newest CLOSED bar ages from zero to 24h across
  every day, so the 12h cap refused every cycle from 12:00 UTC on with the
  exchange healthy and the clocks agreeing — and since PR #91 counted them
  as a stalled feed toward `validate`'s exit 4. The limit is now never
  below one bar: where the clamp would put it there it becomes one bar plus
  one decision cycle (28h for 1d, labelled `one 1d bar plus one 4h decision
  cycle` in the refusal), so a daily feed that misses a boundary is refused
  once its newest closed bar is over 28h old — the first or second cycle
  after the miss (consecutive cycles are over 4h apart, so at most one lands
  inside the grace window). The 12h cap
  remains for an interval over one cycle and up to three, which no
  configurable interval is (4h is exactly one cycle and takes the uncapped
  `3 x 4h`), so its `capped at` label is not printed by any shipped
  configuration; the host-clock fallback shares the stale limit as its
  future tolerance, so its 1d future bound widened from 12h to 28h with it
  (pinned by a test). Future side (issue #93): on the exchange-clock path a
  candle closing more than sixty seconds AFTER the exchange's clock was
  refused, instead of being tolerated up to the stale limit — the
  still-forming bar a host running AHEAD pulled through `get_candles`'
  host-cut window. Superseded within this same unreleased span by issue
  #124 (next entry), which moves the window cut itself onto the exchange's
  clock so no live fetch can produce such a bar; the tolerance, its
  three-way cause wording and the "candles before the clock" read order
  went with it. Tests (the #92 half): a healthy 1d feed passes every cycle
  of a day and its last second on both clocks, a three-day-old daily feed
  is still refused and a 27h-old one is not, the limit sits between one
  bar and the uncapped bound for every interval.

- **Hyperliquid: the candle and funding windows are cut at the exchange's
  clock, not the host's** (issue #124, **behaviour change**).
  `ExchangeMarketData.get_candles` / `get_funding_history` take a required,
  keyword-only, tz-aware `end` and read no host clock at all;
  `_build_context` reads the exchange's clock (public `l2Book` `time`)
  FIRST and hands that same reading to both fetches (the order is pinned by
  a test, the other way round from #93 — a clock read after the fetch would
  pass a bar that closed during it while the response carried its OHLCV as
  captured before the close). Consequences an operator should know: a host
  running AHEAD no longer admits the forming bar — the context's `as_of` is
  the previous CLOSED bar's close, the guard passes and the cycle decides,
  where #93 refused the cycle and blamed the clock; a host running BEHIND
  no longer truncates either window (the newest funding settlements were
  silently missing from the z-score sample before). The freshness guard's
  exchange-clock path therefore has ONE stale cause ("the feed stopped
  advancing" — the host's clock cannot have truncated a window it did not
  cut; the skew is carried as information) and NO lead tolerance: any
  candle closing after the exchange's clock is a context no live fetch
  produced (replay, hand-built, or candles and clock from different
  fetches). The skew WARNING still fires past one minute and now says what
  a steady offset does reach — the durable record's host-side stamps and
  the settlement hour funding accrual asks for — not the market data, and
  not the rolling decision cadence. `cli._provider`'s funding-rate lookup
  is the one windowed read that deliberately passes the host clock (it
  looks up a past hour; a miss is `pending`, never a wrong rate). The
  residual trust is now on the `l2Book` stamp alone (RUNBOOK §7 says so): a
  venue stamp that regressed would look exactly like a stalled feed. One
  accepted edge: a bar closing in the sub-second gap between the clock
  read and the candle fetch sits outside the window for that cycle, so
  `as_of` — and with it the analysts' `trade_date` — is one bar older;
  with `candle_interval: 1d` at a UTC midnight that is the previous day.
  Tests: the acceptance fixture (4h bars, exchange 3h30 into the forming
  bar, host 90 minutes ahead) returns the previous closed bar and the guard
  passes; the cut is inclusive at a bar's close; both windows end at the
  clock handed in; a naive `end` is refused before any request; `end` has
  no default on the port or the reader; the stale verdict names the feed
  under every skew; any lead — including one inside the old minute — reads
  as a non-live context under every pairing; the module carries no lead
  tolerance.
- **Hyperliquid: the market-context freshness guard and the no-decision
  escalation policy each have their own module.** The exchange-clock rewrite
  (PR #91) had grown the freshness guard to ~200 lines inside
  `engine_bridge`, whose job is composing exchange reads into engine inputs;
  it now lives in `domains/perp/freshness.py` (`freshness_refusal`,
  `ContextRefusal`, the age-limit and clock-skew helpers), SDK-free and
  persistence-free, with `engine_bridge._context_refusal` calling it as the
  last of the four pre-LLM guards. `interval_to_ms` moved beside the
  `CandleInterval` enum in `domains/perp/schema.py` to make that possible
  (**breaking for direct importers:** `exchanges.hyperliquid.market_data`
  no longer exports it). The issue-#50 no-decision policy — threshold,
  recency window, `TrailingFailureStreaks`, the store query,
  `no_decision_shortfall` and the per-cycle `note_cycle_outcome` the two
  running loops call — moved from `paper/validation.py`, a read-only
  acceptance validator by contract, to `paper/no_decision.py`
  (**breaking for direct importers:** `paper.validation` no longer exports
  those five names). The §6.2 `decision_attempts.error_type` vocabulary is
  now defined once in `common.constants.ERROR_TYPES` (public), re-exported
  by `persistence.repository` as the storage vocabulary; `_vocab._ERROR_TYPES`
  is gone. One behaviour change rides along: `ContextRefusal` is a frozen
  dataclass that validates its class against that registry at construction,
  so a misspelt class raises a `ValueError` where the guard is built — in
  the one-shot entry points too — instead of out of the repository on the
  daemon's first refused cycle (the paper daemon still aborts, only earlier;
  the live driver's `_start` fail-closed branch now records it as an
  unclassified `api_failed` instead of arming `pending_fail` and re-raising
  on every pump).
  Two of issue #94's proposals were reviewed
  and deliberately not taken: guarding the `LiveValidationReport`
  streak/shortfall pairing (whether a streak is current depends on `now`,
  which is not a report field — the paper report already records the same
  decision), and withholding `no_decision_shortfall` when the newest cycle
  is stamped after the validator's clock (the live validator reads `now`
  before its store query, so a daemon finalizing a cycle in between produces
  exactly that stamp, and the run must not pass the gate; a test now pins
  the future side as reported). Tests: the freshness bound, floor,
  ceiling and age-format tests now run under both measuring clocks (all but
  the two age bounds ran on the host-clock fallback alone, which production
  never takes), plus the sixty-second cause-wording floor, the
  unpaired-reading branches, the sole-cause skew boundary and the two
  `PerpMarketContext` host-reading rules (issue #94).
- **Breaking for direct callers of two Alpha Vantage getters.** `get_stock`
  refuses a slash-separated or time-suffixed `end_date` it used to serve, and
  `get_news` refuses the intraday `"YYYY-MM-DD HH:MM"`, `"YYYYMMDDTHHMM"` and
  `datetime` forms; both answer the shared `INVALID_*_DATE` sentinel instead.
  The routed tools only ever send `yyyy-mm-dd`, so nothing routed is affected.
  Detail in the Fixed entry on unusable dates below.
- **The configured article count now reaches both news vendors.**
  `news_article_limit` and `global_news_article_limit` are what the tool
  wrappers document as the source of those defaults, and were read by the
  yfinance getters only. Two things this does not equalise: how much comes
  *back* (yfinance fetches that many and filters the window client-side, Alpha
  Vantage filters server-side), and a count set above either vendor's own
  request ceiling. The Alpha Vantage siblings carried literals instead: global news
  asked for 50 articles over a hard-coded 7-day window, and ticker news sent no
  `limit` at all, leaving the endpoint's own default of 50. Both now read the
  same config keys the yfinance getters read. **Article counts change for Alpha
  Vantage users:** global news 50 → 10 (`global_news_article_limit`) and ticker
  news 50 → 20 (`news_article_limit`), so prompts get shorter and cheaper;
  raise either key to restore the old volume. An explicit `look_back_days` or
  `limit` argument still outranks the config. The shipped `news_data` default is
  a single-vendor yfinance chain, so a deployment that has not switched vendors
  is unaffected.

- **One yfinance throttle is now discovered once per cycle, not once per tool.**
  `yf_retry` is the single boundary every yfinance network call goes through,
  and its 2+4+8s backoff ladder ran independently per call. A 429 is Yahoo
  refusing this client rather than one endpoint, so every yfinance-first tool
  queued behind the first one re-discovered the same refusal: each slept
  through a ladder of its own and each made four more attempts against a host
  already turning the client away, learning nothing the first had not already
  established. An exhausted ladder now records a short deadline; while it
  stands, `yf_retry` raises the taxonomy's `VendorRateLimitError` immediately
  without contacting Yahoo, and any answered request drops it. **The call that
  discovers the throttle still pays the full ladder** — the shipped defaults
  give the four yfinance categories a single-vendor chain, so there is no
  fallback vendor to hand a brief throttle to, and lowering `max_retries` would
  have traded resilience away rather than removing waste. The window is far
  shorter than the perp scheduler's cycle interval, so the next cycle always
  re-probes Yahoo. Nothing but an exhausted throttle records a deadline, and no
  caller sees a new failure shape: the same error type is raised from the same
  function, only sooner and fewer times. Operator-visible effect: a throttled
  cycle logs one backoff sequence instead of one per tool. Separately, the test
  that checks each routed yfinance implementation lets a rate limit propagate
  now derives its leaf list from `VENDOR_METHODS` instead of a hand-written
  third list — which had already drifted, leaving `get_stock_data` unchecked.

- **SoSoValue cache-read plumbing deduplicated.** The remaining two
  near-verbatim copies the earlier extraction left behind now live once in
  `sosovalue_common.py`: the cache-file read preamble every `_read_cache`
  opens with (`_read_cache_preamble`, with `_cache_rejecter` owning the
  rejection-log format) and the macro/treasuries dated-history-row shape
  skeleton (`_valid_dated_rows`; the ETF module's `summary_rows` deliberately
  stay on their own strictly-ascending check), plus the shared
  non-negative-count predicate (`_is_non_negative_int`). Behaviour, log
  wording, and rendered reports are unchanged (verified byte-identical
  against fixed cache fixtures).

- **Vendor plumbing deduplicated; a disabled news category is no longer
  advertised.** The SoSoValue vendor family's three near-verbatim copies of the
  cache/TTL/stale-fallback discipline and the two twin per-item sweep loops
  (429 drain + network breaker) now live once in `sosovalue_common.py`
  (`load_rolling_snapshot`, `fetch_each`); each module keeps only its own TTL
  policy and payload shape, and its logger, raised messages and cache formats
  are unchanged; log wording is too, except the 429-drain line's bare
  "histories" noun, which now matches the breaker line's per-module noun
  ("event histories" / "company histories"). The ETF module's fund loop
  deliberately keeps its older per-item-retry rate-limit semantics rather
  than adopting the drain.
  The four-way `_classify_asset` copy (farside / sosovalue / treasuries /
  deribit) became `symbol_utils.classify_crypto_asset`, and the family's
  printable-ASCII text gates and STALE caveat line are shared
  (`_is_safe_text`, `_stale_caveat`). The news analyst's optional-tool
  registration is table-driven (`OPTIONAL_NEWS_TOOLS`), and the news ToolNode
  registers from the same table, so a category can no longer be bound in one
  place and forgotten in the other. One behaviour change rides along: setting
  `macro_data` or `prediction_markets` to `"none"` now removes both the tool
  binding *and* its sentence from the analyst prompt — previously both stayed,
  and the model could spend a tool call only to receive the disabled sentinel.
  Default-config prompts and bindings are byte-identical.

- **The perp decision prompt ships a schema, not a worked example.** The
  output-format contract used to carry a complete, *valid* `maintain_current`
  example (`confidence: 0.55`), and models returned it as their answer: on the
  `paper-BTC` run, 117 of 159 outputs (74%) reproduced its four decision fields
  verbatim, every output carrying exactly 0.55 was one of them, and the run went
  21 days without a fill — the position was frozen because no *target* was ever
  proposed, not because risk gates rejected one. The four typed fields now hold
  type-illegal placeholders (`"<set_target|maintain_current>"`, `"<0.0-1.0>"`,
  …), with `requested_target_margin_pct`'s bounds rendered from the live config
  so they still cannot drift; `rationale` and `key_risks` keep
  legal-string placeholders, since only the typed fields decide whether an
  output is a directional order. An echo keeps landing on the same harmless
  `maintain_current` — the parser fails closed — but is now tagged rather than
  counted as a decision. Which tag depends on the echo: a whole-block echo that
  keeps the block's quoting fails on `decision_mode`, the earliest of the four
  the parser coerces; a partial echo fails on whichever **typed** placeholder it
  kept (one that kept only `rationale` or `key_risks` parses cleanly, by
  design); and an echo that also unquotes the numeric fields stops parsing as
  JSON and lands on `invalid_output`. None of these tags is exclusive to echoing — a
  hallucinated `decision_mode` records identically — so read them as a proxy for
  it, not as proof. The `requested_target_margin_pct` and `confidence`
  placeholders are quoted only so the block stays valid JSON, so the contract
  spells out that those two are written as bare JSON numbers and `null` as the
  JSON literal, while every genuinely-string field keeps its quotes; no
  placeholder offers `|null` inside its quotes, because that is an invitation to
  substitute in place and leave them — the one mistake that costs a real
  proposal rather than an echo. `PROMPT_VERSION` moves to `phase2-target-v3` so
  `ai_inputs.prompt_version` splits before/after when measuring whether the
  proposal rate recovered; a test pins the stamp to a fingerprint of the
  rendered block, since the two live in different modules and nothing makes the
  constant track the text, so a prompt edit that forgot the bump would merge the
  two populations silently.

  **Expect more unparseable cycles while echoing persists** — that is
  previously-hidden echoing becoming visible, not a new defect — and note where
  that lands. No validator has a threshold on `invalid_output_count`, but these
  cycles used to parse as valid `maintain_current` and therefore counted toward
  the live validator's ≥30 `cycle_count` gate, which admits `completed` only; a
  live acceptance run will now need proportionally more cycles. The paper
  validator still counts them toward its own gate — which is the half worth
  saying out loud: its `cycle_count` cannot tell 30 decisions from 30
  unparseable outputs, and unlike the live report it carries no
  `invalid_output_count` to separate them, so read `order_count` and the
  exported `decision_attempts` statuses before trusting `phase3_ready`. The
  one-shot `python -m contrib.hyperliquid_perp.main` path also exits **3**
  (documented in SETUP.md as the model-drift alarm) on an echo that previously
  exited 0; the paper and live daemons do not go through that path.

  Each such cycle now stores `risk_action = invalid_fail_closed` — documented in
  `phase2-data.md` as the model-drift alarm — plus `risk_reason` /
  `decision_reason = invalid_decision_mode`, `confidence = NULL` and an empty
  `key_risks`, where the same echo previously stored `approved` /
  `maintain_current` / `0.55`. The `decision_mode` column still reads
  `maintain_current` for these rows, so grouping by it shows no change at all
  across the boundary unless `risk_action` is filtered too. Expect the alarm
  value in bulk at first. The NULL
  confidence also biases any before/after comparison of the confidence
  distribution: the old echo's `0.55` spike disappears whether or not the model
  changed, so judge the change on the proposal rate and render the NULL bucket
  explicitly if the distribution is plotted at all. The proposal rate needs one
  correction of its own: a fail-closed row stores `requested_target_margin_pct`
  as NULL whatever the model asked for, so the cycles that prove a numeric
  margin was nevertheless supplied must be netted back in, or a recovered model
  reads as one that never proposed. Those are the six tags that can only follow
  a margin the model actually supplied as a figure: `margin_off_step_grid` and
  `margin_out_of_range` (the value itself was rejected), plus
  `flat_with_nonzero_margin`, `directional_side_with_zero_margin` and
  `set_target_without_confidence` — all five sitting past the
  `set_target_without_margin` guard, which is what makes a null margin unable to
  reach them (one of them, `margin_off_step_grid`, is additionally emitted
  inside the coercion block for a non-integral number) — and
  `margin_quoted_number`, the one member that fails *before* the coercion.
  "Anything tagged after the coercion" is the wrong rule — a null margin skips
  the coercion rather than failing it, so
  `invalid_key_risks` and `missing_rationale` are reachable with nothing
  proposed. `margin_not_numeric` and `confidence_not_numeric` are likewise out:
  they now carry only the strings that are not figures at all — an echoed
  placeholder, or a `maintain_current` that quoted its `"null"`. So is
  `confidence_quoted_number`: margin is coerced first and a null margin skips
  that block, so it is reachable with nothing proposed.
- **A quoted figure is tagged apart from an echoed placeholder.** A string in
  `requested_target_margin_pct` / `confidence` is still refused and the cycle is
  still fail-closed — the safety semantics are unchanged — but the tag now says
  which refusal it was: `margin_quoted_number` / `confidence_quoted_number` when
  the string parses as a finite number, `margin_not_numeric` /
  `confidence_not_numeric` otherwise. One tag previously covered a leftover
  placeholder, a quoted `"null"` and a figure typed as `"35"`, and because a
  fail-closed row stores the margin as NULL and the raw response is not
  persisted, the three were indistinguishable afterwards — on the single metric
  this prompt change is judged by. Like `margin_off_step_grid`,
  `margin_quoted_number` is emitted inside the coercion block and reads no
  `decision_mode`, so a `maintain_current` that quoted its margin as `"0"`
  reaches it too: the netted rate counts cycles where the model supplied a
  figure, which is what the proposal rate has always proxied.
- **The Rules preamble no longer advertises maintain_current as the cost of a
  violation.** It said violations are "discarded and treated as
  maintain_current", ten lines under a new sentence saying the same cycle is
  "recorded as a model-format failure" — one page, two answers, and the one it
  gave first is a zero-cost no-op for a model whose failure mode is exactly
  preferring no-ops. The wording is now the same in both places; the discard
  behaviour itself is unchanged.

### Fixed

- **`hyperliquid_perp`: a frozen DTO can no longer contradict the values it
  says it was derived from.** `PerpMarketContext.day_change_pct` is a float
  ratio stored beside the two prices it comes from, and nothing checked them
  against each other: a hand-built or replayed context could render
  "24h change: 40.00%" over a mark and a previous-day price that give 1.7%,
  with every existing guard passing. The rule now lives in
  `schema.derive_day_change_pct` — `context_builder` fills the field with it
  and the DTO checks against it (relative tolerance, so a dust `prevDayPx`
  under a real mark still builds) — and the `None` case is the rule's own:
  `None` exactly when `prev_day_price` is `0` (no 24h reference yet), a value
  otherwise; `prev_day_price` also gains the snapshot's `>= 0` guard.
  `VolumeProfile` gets the four guards its own
  comment listed as definable but unwritten: `shape` is re-derived from the
  three stored fractions with the producer's rule — a profile labelling itself
  `P` with its POC at 6% of the range, which rendered as one
  self-contradicting block, is refused naming the letter its numbers give —
  `candle_count` is pinned to the producer's window floor and `bucket_count`
  to its grid (they admitted 1–11 and anything but 24), and the two volume
  shares get the floors the value-area walk guarantees (`1 / bucket_count`
  for the POC bucket, `VALUE_AREA_FRACTION` for the area). To make that
  possible without a circular import, the shape rule now lives in
  `schema.derive_profile_shape` (called by `classify_shape`, so producer and
  DTO share one definition) and the profile's thresholds and grid
  (`VOLUME_PROFILE_BUCKET_COUNT`, `VALUE_AREA_FRACTION`,
  `THIN_VALUE_AREA_RATIO`, `POC_UPPER_BAND`/`POC_LOWER_BAND`,
  `RANGE_MIDPOINT`) moved to `common/constants.py` beside the window floor;
  `volume_profile` imports the grid (as `BUCKET_COUNT`) and
  `VALUE_AREA_FRACTION` from there, and the four shape thresholds now exist
  only in `common.constants`, read by `schema.derive_profile_shape`. No
  producer output changes — every guard is a floor the producer already
  honoured — but a context or profile built any other way now has to agree
  with itself (issue #100).
- **`hyperliquid_perp`: the run-segmentation signal was wrong in both
  directions.** (1) Resuming a run whose YAML had gained a key at its documented
  default — `market_data.volume_profile_window_candles: 0` copied from the
  newer example config — reported config drift and stamped the
  `config_drift = "drift"` breadcrumb the paper review reads as a regime break,
  although nothing about the run had changed: the drift check compared each
  block whole, and `_DRIFT_KEYS_ADDED_LATER` only covered a block missing
  entirely. Blocks with a typed parser (`RiskConfig`, `DecisionConfig`,
  `MarketDataConfig`, `PaperExecutionConfig` for the resume-effective
  `execution` sub-block) are now compared PARSED rather than as raw YAML — an
  absent key, a `null` block, an empty block and one spelling out every
  default all parse to the same object, and a YAML `"30"` against `30`, or
  `0.7` against `Decimal("0.7")`, is no longer a difference; a side the parser
  refuses (a retired key in an old genesis) falls back to the raw comparison
  so drift is never hidden behind the exception. The same key at a live value
  (`30`) still drifts; `engine`/`indicators` carry no declared defaults and
  keep the raw whole-block comparison (issue #98). (2) A config-only edit that
  changes the prompt's *shape* — switching the volume profile on, editing the
  `indicators` list — needs no deploy and so never bumped `PROMPT_VERSION`,
  and `GROUP BY prompt_version` merged two prompt regimes into one bucket.
  Schema v10 adds `ai_inputs.context_shape` (also in the payload JSON and the
  CSV export, after `input_payload_hash`): the rendered context's section
  structure as one string — `price|market|funding|indicators(rsi_14,…)|
  volume_profile` — covering section headers and indicator rows only, never
  the numbers inside labels or the per-cycle `Mid:`/`Premium:` lines — so it
  changes when a section is added or removed, or the indicator list is
  reordered (a different prompt), and not when a value does. The segmentation
  key is now `(prompt_version, context_shape)`; the RUNBOOK's hand rule for
  the YAML case is retired (issue #97).
- **A date the model cannot be held to is now refused the same way by either
  vendor of the routed news, OHLCV and indicator tools.** The parity the entry
  below established for the four fundamentals getters stopped there; the same
  three inputs (`""`, `"abc"`, `"2026/08/18"`) still got a different answer per
  vendor from `get_news`, `get_global_news` and `get_stock_data`, and which
  vendor `data_vendors` selected is not something the agent can see.
  (`get_indicators` did not diverge — both vendors raised the same `strptime`
  error and its tool wrapper served that one message — but it was the raw
  parser message, with no tag and no retry instruction, beside sibling tools
  answering the shared sentence in the same turn; it now answers it too.) For
  ticker news,
  yfinance parsed the dates inside its broad `except` and came back with an
  "Error fetching news" string the router serves as a successful report, while
  Alpha Vantage raised a bare `ValueError` the router re-raised into the tool
  node. For global news, yfinance's "No global news found for {curr_date}"
  early exit ran *before* the date was parsed, so an unusable date with a quiet
  feed came back as `No global news found for abc` — a coverage claim about a
  day that was never named — and one with a busy feed fell into the same error
  string; Alpha Vantage raised. For OHLCV, yfinance raised a bare `ValueError`
  (a crash: `core_stock_apis` is not an optional category), Alpha Vantage never
  checked `end_date` at all beyond the range filter's `pd.to_datetime` — so
  `""` and `"abc"` became typed no-data, and **`"2026/08/18"` was parsed and
  served real rows** as if it were the ISO date. All eight getters now judge
  the date through the one function in `utils` the fundamentals getters use
  and answer its sentence before any request is made; the sentence names the
  argument being refused (`INVALID_START_DATE`/`INVALID_END_DATE` for the two
  window-bounded tools, `INVALID_CURR_DATE` as before) and what it was meant to
  bound — a window "cannot be resolved" rather than "cannot be bounded to a
  point in time" — and the fundamentals wording is unchanged byte for byte. A
  window names only its first unusable bound. The empty string is refused as
  supplied and unusable on all four tools, as it is for fundamentals, and so is
  `None`: none of the four has a date-less lane to keep. The routed tools
  declare their dates as required strings, so a model cannot send `None` — it
  reaches a getter only from a direct caller, and there it used to be a bare
  `TypeError` from `strptime` on every vendor; the refusal also forecloses what
  dropping that `strptime` without a gate would have opened, yfinance's
  `history(start=None)` answering its default trailing month under a header
  naming a historical end date (measured on an intermediate draft of this
  change, never shipped). The judgement runs after the indicator name and
  before the symbol on these tools, unlike the statement getters, because here
  the dates shape the request rather than filter its result. For
  `get_indicators` this is also a contract change, not only a wording one: a
  refused date used to leave the getter as a `ValueError`, which let
  `route_to_vendor` try the next vendor before the tool wrapper stringified
  it, and now ends the chain as the first vendor's answer — legitimate for a
  caller mistake both vendors would refuse identically, and distinct from the
  vendor-failure strings the entry below stops from ending a chain. An
  unsupported indicator name still raises first, on both vendors, in its own
  untagged register: that verdict is true whatever the date, and turning it
  into a returned sentinel would end the chain on a vendor that merely lacks
  the endpoint. The argument tags are a closed set (`curr_date`,
  `start_date`, `end_date`), and whether a date bounds a point or a window is
  stated by the caller rather than inferred from the argument's name. The
  direct-call verification snapshot
  tool, which carried a third hand-written copy of the sentinel with different
  wording and no "Do not fabricate values", now serves the shared sentence too
  — while keeping its own looser `pd.to_datetime` parse on purpose, since it
  compares a real `Timestamp` numerically rather than a normalised string
  lexically against vendor date fields; a test pins that `"2026/08/18"` is
  still accepted there so the difference cannot be "cleaned up" silently.
  **This narrows what two Alpha Vantage getters accept** — called out under
  Changed as a breaking change for direct callers — in the same way the entry
  below narrowed yfinance's fundamentals: the OHLCV getter refuses a
  slash-separated or time-suffixed date it used to serve, and the ticker-news
  getter refuses the intraday `"YYYY-MM-DD HH:MM"`, `"YYYYMMDDTHHMM"` and
  `datetime` forms `format_datetime_for_api` used to read (#120 later removed
  them from that helper too) — the routed tool only ever sends `yyyy-mm-dd`,
  so this reaches direct callers alone. Both answer with a
  retry instruction rather than an error.
- **Two more vendor failures stop arriving as reports the agent can analyse.**
  `route_to_vendor` never inspects a returned string, so any getter that answers
  prose instead of raising ends the vendor chain and hands the agent that prose
  as data. Two getters still did. The Alpha Vantage indicator getter returned
  five such sentences — a blank or header-only CSV, a CSV missing its `time`
  column, one missing the indicator's own value column, a window the vendor had
  no rows in (reported *inside* a well-formed `## RSI values from … to …` report
  carrying no error wording at all), and `vwma`, which Alpha Vantage has no
  endpoint for and which said so in prose while the yfinance vendor serving the
  same routed tool computes it from OHLCV and was never asked. All five now
  raise `NoMarketDataError`, the lane the same vendor's daily bars getter has
  taken since #30: another configured vendor gets its turn, and a chain with
  only this one emits the router's no-data sentinel with the reason attached.
  The yfinance statement getters answered `"Error retrieving balance sheet for
  AAPL: …"` on fiscal-period columns carrying a timezone, in two distinct ways
  (both measured on pandas 2.3.3): a tz-aware index will not compare against the
  naive cutoff, and labels mixing a tz-aware timestamp with a naive value of
  another type will not coerce as one index at all. Every statement-side reader
  of those labels — the look-ahead filter, the "did any column carry a fiscal
  period" measurement, and the freshness note — now parses them one at a time
  and zone-free through one shared helper — the same zone-free reading the
  OHLCV path already takes — and the filter relabels the survivors so the
  rendered CSV header does not depend on the vendor build. Separately, an indicator registered as supported with no
  request definition or no CSV column mapping now raises before making a
  request: the column-mapping case used to pay for one first, the
  request-definition case never made one, and both used to `return` an "Error: …"
  string that the router recorded as a successful answer. (The agent still reads
  a message rather than seeing the run abort — the indicator tool wrapper
  catches `ValueError` and appends it to the report — but on a multi-vendor
  chain the next vendor now gets its turn.) The
  indicator dispatch is a registry rather than an elif ladder; tests assert set
  equality between it and the supported list in both directions, and pin each
  indicator's request against a table transcribed from the ladder it replaced.

- **A curr_date the model cannot be held to is now refused the same way by
  either fundamentals vendor.** The same routed statement tool used to take
  opposite lanes on the same argument depending on which vendor `data_vendors`
  selected — something the agent cannot see, so the two answers were not
  interpretable as one contract. Three inputs diverged, not just the empty
  string the report started from: `""` was read by yfinance as "no bound
  requested" (unfiltered reports plus a wall-clock note) and by Alpha Vantage as
  "supplied and unusable" (the `INVALID_CURR_DATE` sentinel); `"abc"` fell into
  yfinance's broad `except` and came back as an error string the router reads as
  a successful answer; and `"2026/08/18"` was filtered by yfinance, because
  pandas parses it, while Alpha Vantage rejected it. yfinance's overview getter
  was the quiet one — on all three it served today's ratios with the
  live-snapshot disclosure switched off, which is the exact failure that
  disclosure exists to prevent (a warning log was its only trace, and only on
  two of the three: an empty string left none at all). Both vendors now decide
  "is this curr_date usable?" through one function in `utils` and answer with
  one sentence from another, so a refinement to that judgement reaches both
  rather than one; a test pins that they are the same objects, not two copies.
  **This narrows what yfinance accepts:** the rule is now `strptime`'s, so a
  non-ISO date it used to parse and serve filtered data for — `"2026/08/18"`,
  `"Aug 18 2026"`, an ISO string with a time suffix — is refused instead.
  Non-zero-padded `"2026-8-18"` still works. Nothing in the repo supplies such
  a date; only a model's own tool call can. An omitted `curr_date`
  (`None`) still takes the date-less fallback lane on both vendors, unchanged.
  Vendor emptiness is judged first, matching the Alpha Vantage order: an unknown
  symbol reaches the router's no-data lane either way rather than one vendor
  answering about the date instead. The shared `filter_financials_by_date` now
  tests for `None` rather than falsiness and raises on a bound it cannot use —
  unreachable in production now that the getters answer first, so it stands as
  the contract for a direct caller. Also pinned: the date-less statement
  fallback's 180/181-day bound, which both vendors share and neither had a
  boundary test for. Two yfinance no-data reasons are now distinct where one
  string used to cover both, since the router splices the reason into what the
  agent reads: a frame that empties with no column label on or before
  `curr_date` says so and names the date (correct point-in-time behaviour on any
  backtest older than the vendor's window, so it stays quiet), while a frame
  whose labels are not dates at all — a vendor schema break, which would
  otherwise report every ticker as an uncovered symbol — says that instead and
  is logged. Alpha Vantage already drew that line, and its coverage reasons
  already name `curr_date`; only its schema-break reason omits it, which is left
  to a follow-up.
- **Alpha Vantage getters no longer hand a failure, or a key the vendor wrote,
  to the agent as data.** Three same-family gaps left by the two entries below:
  (1) only HTTP 429 was classified at the request boundary, so any other status
  — an Alpha Vantage 503 outage, say — reached the *indicator* getter's broad
  `except` and came back as `Error retrieving rsi data: 503 Server Error`, a
  string the router reads as a successful answer: the chain stopped at the
  vendor that had just gone down and the agent analysed the error prose as an
  indicator report. That getter now re-raises every `requests` exception
  (statuses, connection resets and timeouts alike) — which is what the other
  Alpha Vantage getters, none of which carries a broad `except`, already did —
  so the router hands the next vendor its turn, or raises on a single-vendor
  chain, exactly as it does for a 429. (2) The two *news* getters served the
  API body raw, so an empty feed arrived as empty JSON while the yfinance
  vendor behind the same routed tool answered in prose, and a vendor-written
  `_freshness_note` key reached the agent looking like a system-issued
  freshness statement with no real disclosure beside it to contradict it. Both
  now answer an empty feed in the yfinance sibling's voice ("No news found for
  AAPL between 2026-06-01 and 2026-06-05") and drop a vendor-supplied note key
  on every served path — the two rules the insider getter in the same module
  took in the entry below. An empty feed riding beside an unclassified
  Information/Note still passes through, so the vendor's own explanation is not
  discarded; the empty verdict reads the `feed` list alone, and the documented
  `items` count plays no part in it. (3) `_make_api_request` and both news
  getters still advertised `dict` return types neither had produced; all three
  now say `str`.
- **Freshness disclosure now covers the rest of the dataflows family.** Three
  same-family gaps left after the fundamentals disclosures below: (1) the
  Alpha Vantage insider-transactions getter served the API body with no
  staleness note, while the yfinance vendor behind the same routed tool flags
  a long-dead filing stream — it now attaches the family's `_freshness_note`
  when the newest `transaction_date` trails the wall clock by more than the
  insider bound, which both vendors now import from a single definition in
  `utils` (the note carrier and its guards — envelope bodies and non-JSON
  bodies are never dressed in a disclosure, vendor-written note keys are
  always stripped on the annotated paths — moved to `alpha_vantage_common`
  for every Alpha Vantage module to share). An empty insider stream also
  answers in one voice now: the Alpha Vantage getter returns the same
  "no insider transactions reported" prose the yfinance vendor uses instead
  of raw `{"data": []}` JSON — unless an unclassified vendor notice rides
  beside the empty list, in which case the body passes through so the
  vendor's own explanation is not discarded. (2) When the model omitted `curr_date` on a statement
  tool, both vendors switched off look-ahead filtering *and* the staleness
  note together, silently; the filter stays off — with no point-in-time bound
  there is nothing to filter against, and pretending otherwise would fake a
  protection — but the note now falls back to judging against the wall clock
  (the insider path's design), the degraded mode is logged, and the
  fundamentals analyst's prompt now tells the model to always pass
  `curr_date`. (3) The OHLCV staleness bound existed as two per-vendor copies
  pinned equal by a test; it now has a single definition in `utils` (stdlib-
  only, so the pure-requests Alpha Vantage module imports it without dragging
  in yfinance/stockstats), with the bounds' values pinned by test.
- **Vendor throttles and rejections now reach the router instead of reading as
  successful answers.** Three same-family gaps around the indicator fix below:
  (1) an exhausted Yahoo Finance 429 re-raised yfinance's own
  `YFRateLimitError` — a type outside the vendor-error taxonomy — so every
  yfinance leaf's broad `except` turned it into `"Error retrieving ..."` prose
  and the router never opened its rate-limit lane; `yf_retry` (the one boundary
  every yfinance network call goes through) now maps exhaustion to
  `VendorRateLimitError`, and all nine yfinance leaves re-raise the taxonomy
  (`except VendorError: raise`, the same shape as the indicator fix) — this is
  the default vendor for every category it serves, so the gap was on the
  every-day path. Two of those leaves needed more than the mapping, because
  yfinance itself swallows the 429 before our boundary can see it (verified on
  1.4.1, the pinned floor): the OHLCV cache now fetches through
  `Ticker.history` (which re-raises throttles) instead of `yf.download` (whose
  per-ticker worker stores the error and answers an empty frame — a throttle
  that read as "no rows"), and the three statement getters go through a
  wrapper that briefly un-hides yfinance's hidden-exception mode — under a
  lock, since parallel tool execution shares the process-global flag — re-
  raising only the throttle and restoring every other failure to the
  swallowed-empty answer the library gives today. (2) An Alpha Vantage HTTP
  429 became a bare
  `requests.HTTPError` at `raise_for_status()` before the body-notice
  classification could see it; a 429 status now raises
  `AlphaVantageRateLimitError` (naming any `Retry-After` the response carried),
  while other 4xx/5xx keep their `HTTPError` behaviour. (3) An Alpha Vantage
  `{"Error Message": ...}` rejection envelope was returned to callers as if it
  were data — news and insider tools served it verbatim and the statement
  filter re-serialized it — so the router never fell back; the shared request
  boundary now raises `NoMarketDataError` with the vendor's wording in the
  detail (so a parameter mistake stays distinguishable in the no-data
  sentinel), a non-object JSON body — no shape this vendor serves data in —
  is classified the same way, and the envelope key list has a single
  definition in `alpha_vantage_common`. The direct-call verification snapshot
  tool keeps a
  throttle transient rather than flattening the newly-typed error into its
  permanent-sounding no-data sentinel.
- **An Alpha Vantage rate limit no longer reads as a successful indicator
  report.** The indicator getter re-raised only the missing-key error and
  caught everything else, returning
  `"Error retrieving <indicator> data: ..."`, which the router reads as a
  successful answer — so once the free tier's daily quota was spent, the
  rate-limit lane never opened and a configured fallback vendor never got its
  turn; the market analyst was handed that prose instead of indicator values.
  The whole vendor-error taxonomy now propagates from that path (caught as the
  base type rather than one leaf at a time), so a chain with a fallback vendor
  moves on to it and a single-vendor chain surfaces a rate limit as a failure
  instead of as a report. That covers the *typed* lane only: the getter's other
  error returns (an unimplemented indicator, an unmapped CSV column, an empty
  range) are still strings the router reads as answers, and an untyped failure
  still degrades to one. An Alpha Vantage indicator config without a fallback
  vendor is therefore a poor fit for the free tier, whose 25-call daily quota
  makes exhaustion routine rather than exceptional.
- **Alpha Vantage fundamentals now carry the same freshness disclosures as the
  yfinance ones.** `get_fundamentals` (the OVERVIEW snapshot) discloses that
  its values are live as of the fetch when the analysis date sits behind the
  wall clock, and the three statement tools disclose a stalled filing stream —
  previously the honesty of a routed fundamentals tool depended on which vendor
  `data_vendors` happened to select, and an Alpha Vantage deployment ran a
  backtest with today's market cap and P/E presented as that date's. The lag
  bound (180 days for quarterlies, 550 for annuals — a fiscal period plus a
  generous filing window in each case) is now shared by both vendors instead of
  living in one of them. Alpha Vantage
  answers in JSON, so the disclosure rides in a `_freshness_note` key rather
  than a header line. Both disclosures need the analysis date, so they fire only
  when the caller supplies `curr_date` — which also remains what turns on the
  look-ahead filter. An Alpha Vantage statement response carries the annual and
  quarterly lists together; whenever a `curr_date` is supplied, only the
  requested cadence is served, so the agent does not receive an unjudged second
  list (a years-old annual balance sheet alongside a current quarterly one) with
  no disclosure attached. Without a `curr_date` the vendor body still passes
  through whole and unfiltered, as it always has.
  A payload with no fundamentals in it — an unknown symbol's `{}`, or no report
  of the requested cadence within the point-in-time bound — now raises
  `NoMarketDataError` like the yfinance path instead of rendering as a
  successful report, so the router falls back or emits its no-data sentinel; an
  unparseable `curr_date` gets the same `INVALID_CURR_DATE` answer from all four
  fundamentals tools. Classifying Alpha Vantage's error envelopes belongs at the
  request boundary and is left to a follow-up.
- **Farside catch-up: cache boundary and caveats aligned with the family's
  decided semantics.** The Farside cache validator now mirrors the invariants
  its parser enforces live (an `asset` echo so a copied/renamed cache file
  cannot serve another asset's flows; strictly-ascending unique dates so a
  newest-first or duplicated-date file cannot mis-date the report or
  double-count a day; the per-row Total-vs-issuer-sum cross-check, same
  tolerances as the parser). Its wording adopts the SoSoValue-side decided
  fixes: the over-cap message names both causes an unknown age collapses to
  ("unparseable **or future-dated** fetch date"), the data-lag cause no
  longer equates snapshot age with row lag on a stale serve ("the stale
  snapshot above may itself be missing newer filings") nor overclaims the
  site's frontier on a fresh one ("no newer filing is visible as of
  curr_date"), the STALE header rides the family's shared template with
  Farside's own cause set, and a table carrying a "not yet posted" cell that
  the Latest line does not explain (an unposted row older than the latest
  day) now gets a legend — previously only an unposted *latest* day was ever
  explained. Farside also adopts the shared cache-read preamble and
  rejecter factory.

- **SoSoValue ETF disclosure gates widened to the facts they hedge.** Four
  disclosures were gated on conditions narrower than what makes them true:
  the revision/restatement caveats now carry a provenance note on **every**
  cache serve (a TTL-fresh serve replays the last fetch's diff — previously
  only a stale serve said so, so repeat calls within one TTL window read as
  repeated revision events); the "no fund reported a flow" scope word hedges
  to "no fetched fund" for **all three** coverage gaps (failed histories,
  a failed fund list, dropped listing entries — previously only failed
  histories); the all-flat-but-material-aggregate breadth verdict hedges on
  dropped listing entries like it already did on failed histories; and a
  table carrying "not yet posted" cells on rows older than the latest day
  now has a legend (the latest day's cell is already explained by the
  Latest line, so it does not re-trigger it). The breadth concentration shares
  ride the treasuries module's near-100 truncation band (now shared as
  `_concentration_share_str`), so a 99.5% top-3 share can no longer print
  as "100%" beside a leaders line showing more funds.

- **The daemon's pre-LLM context guards have a working test again.** When the
  live loop's `on_blocking_read` callback was added to `main._build_context`,
  `test_build_input_refuses_untradeable_indicators`'s two-argument stand-in was
  not updated, so every one of its four cases raised `TypeError` at the call
  site instead of exercising the warm-up / dead-indicator guards it targets —
  and had been doing so since the callback landed. The stand-in now accepts the
  keyword.

- **Perp runs no longer lose the target-JSON contract to structured output.**
  The Hyperliquid Phase 2 target contract is injected as prompt text and only
  survives in the decision agents' free-text answers; with a model whose
  `with_structured_output` succeeds, the Portfolio Manager's rendered markdown
  carried no JSON and every paper cycle fail-closed as `invalid_output`. A new
  `structured_output` engine config key (default `True`) forces the free-text
  path for the gated agents when `False` (Portfolio Manager, Research
  Manager, Trader; the Sentiment Analyst is exempt), and
  `contrib/hyperliquid_perp` defaults it to `False`, keeping
  `engine.structured_output: true` as an explicit escape hatch. The perp
  config loader rejects non-bool values for the key at load time (a quoted
  `"false"` would otherwise read truthy and silently re-enable structured
  output). On the library side a `structured_output` stored as `None` counts
  as unset (default on) rather than a falsy "off"; the perp overlay maps
  unset to `False`. Arming the escape hatch is loud:
  the perp engine-config build warns on both channels (log + stderr) when the
  effective value is `true`, since every cycle would otherwise fail-close with
  only the *absence* of the gate-off INFO lines as a trace.
- **A non-bool `structured_output` also fails loud at agent construction.**
  The library-side gate previously folded any non-`None` value through
  truthiness: a quoted `"false"` injected by an embedding caller that does not
  go through the perp loader would silently keep structured output enabled —
  the exact inversion the loader check exists to prevent. `bind_structured`
  now raises `ValueError` for non-bool non-`None` values, mirroring the
  loader's `bool_from_yaml` contract at the gate every config-gated caller
  passes (exempt agents never read the key).
- **Perp config loader rejects a scalar `indicators:` value.** Same hazard
  class as `coins: BTC`: `indicators: rsi_14` would `list()`-explode into
  per-character names, collapsing the warm-up threshold to 0 and emptying the
  all-dead-indicator guard, so the daemon would reason over an all-`None`
  indicator block forever.
- **Perp config loader validates `indicators:` element names.** List shape
  alone still let a typo'd name (`rsi14`) load as a permanently-`None`
  indicator: an unknown name contributes 0 to the warm-up threshold and the
  all-dead guard's known-names filter excludes it, so every guard passed and
  the LLM context carried a dead row forever. Unknown names are now rejected
  at load, naming the offender and the supported set.
- **Perp config loader rejects a scalar `engine.selected_analysts`.** A bare
  string (`selected_analysts: market`) would `list()`-explode per-character
  into bogus analyst keys that only detonate deep inside `build_graph` — in
  the daemon, an endless retry ladder on a pure config typo, never a named
  config error.
- **A non-empty `indicators:` list must include `atr_14`, `ema_20` and
  `ema_50`.** Such a config can never trade — `classify_regime` fabricates a
  calm RANGING when *any* of the three is missing (a live ATR with dead EMAs
  hid a trending market just as silently as a dead ATR hid a volatile one) —
  and now fails at load instead of leaving the daemon in an endless 4-hourly
  `api_failed` ladder. The trio lives in one `REGIME_INDICATORS` tuple shared
  by the loader and the runtime guard so the two rules cannot drift. An
  explicit empty list keeps its documented "no indicators" meaning.
- **The paper/live daemon now applies the one-shot path's indicator guards.**
  A fully-dead known-indicator set (broken stockstats) or missing/dead regime
  indicators made `classify_regime` silently report a fabricated-calm RANGING
  regime; the one-shot path refused loudly (exit 1) but the daemon's
  `build_input` traded on it. All three pre-LLM context guards (warm-up,
  dead set, missing/dead `atr_14`/`ema_20`/`ema_50`) now live in one ordered
  shared helper (`main._context_refusal_error`) and the daemon rides them down
  the reviewed retry ladder as recurring `api_failed` cycles — no AI spend —
  until the indicator engine or `indicators:` config is fixed.
- **`--context-only` renders the full refusal diagnosis and exits 4 on a
  degraded context.** The diagnostic loop warned on under-warm only; a
  fully-dead indicator set or dead/missing regime indicators rendered as a
  clean-looking context (fabricated-calm RANGING) — precisely where an
  operator investigating a RUNBOOK refusal would look. It now runs the same
  shared guard as the trading paths, warns on both channels while still
  rendering, and exits 4 (the repo's probe convention: command succeeded,
  state degraded) instead of 0, so a keyless deploy preflight can gate on the
  exit code rather than parsing stderr.
- **A zero-price candle can no longer silently force the RANGING regime.**
  `Candle` accepted a `0/0/0/0` bar (OHLC ordering holds vacuously), and a
  zero close flowed into `classify_regime`'s `price <= 0` branch — the same
  silent-RANGING failure mode as a dead indicator, with no guard covering it.
  `Candle` now requires strictly positive prices (parity with
  `MarketSnapshot`), so a broken-feed zero bar is dropped per-bar by
  `map_candles` like any other malformed bar instead of poisoning the
  EMA/ATR series and the regime.
- **`max_recur_limit: None` no longer silently shrinks the recursion budget.**
  A stored `None` survived `.get("max_recur_limit", 100)`, was dropped by
  langchain's `ensure_config`, and left LangGraph running at its own default
  (25) instead of the documented 100; `None` now means "unset, use 100".
- **Alpha Vantage fundamentals look-ahead guard now takes effect.**
  `get_balance_sheet` / `get_cashflow` / `get_income_statement` drop fiscal
  reports dated after `curr_date`; the filter previously ran against the API's
  raw JSON *string* return (never a dict) and silently no-op'd, so future-dated
  reports leaked into point-in-time runs. A malformed `curr_date` now returns an
  `INVALID_CURR_DATE` sentinel instead of silently serving unfiltered data.

## [0.3.0] — 2026-06-22

Stabilization and extensibility release: a CI gate, a unified verified
data-access contract, a provider and data-vendor registry, and a maintenance
sweep that hardened config precedence, the model catalog, data resilience, and
structured output.

### Added

- **CI gate.** GitHub Actions runs the pytest suite across Python 3.10-3.13,
  strict `ruff`, and a clean-install smoke that imports the package and CLI to
  catch undeclared dependencies. (#994, #197)
- **Provider registry.** OpenAI-compatible providers register as a single spec,
  and a generic `openai_compatible` endpoint covers vLLM, LM Studio, and relays.
  Adds NVIDIA NIM, Kimi, Groq, Mistral, and a native Amazon Bedrock client.
- **Macro and prediction-market vendors.** FRED macro indicators and Polymarket
  event probabilities, surfaced to the news and macro analysts.
- **Programmatic report output.** `TradingAgentsGraph.save_reports()` writes the
  same report tree the CLI produces, for headless and API runs. (#1037)
- **Env-configurable reasoning depth** via `TRADINGAGENTS_OPENAI_REASONING_EFFORT`,
  `TRADINGAGENTS_GOOGLE_THINKING_LEVEL`, and `TRADINGAGENTS_ANTHROPIC_EFFORT`,
  each gated to the models that accept it.

### Changed

- **Verified data-access contract.** Symbol normalization on every vendor path
  (identity, returns, CLI, news); the configured vendor list is the exact
  resolution chain with no silent fallback to unselected vendors; a typed
  `VendorError` taxonomy; look-ahead-safe news windows; stale-OHLCV rejection;
  inclusive yfinance date ranges.
- **Config precedence.** An explicit `TRADINGAGENTS_*` value or CLI flag now wins
  over interactive defaults for debate and risk round counts,
  `--checkpoint / --no-checkpoint`, and the Docker provider profile; invalid
  boolean env values fail loudly. (#975, #976, #977)
- **Current-generation model catalog.** Refreshed provider lineups; retired
  `gpt-4.1`, Claude Sonnet 4.5, and the Gemini 2.5 line.
- **Optional vendors degrade** instead of aborting a run: a failed macro or
  prediction-market lookup returns a no-data sentinel.
- **Analyst prompts lead with the current date** so tool-call date ranges anchor
  to the run date rather than the model's training cutoff. (#836)

### Fixed

- **Instrument identity.** Deterministic ticker-to-company resolution prevents
  wrong-company hallucination, and a verified market-data snapshot grounds price
  and indicator claims. (#814, #830)
- **Social and market data sources.** Reddit RSS-first with 429 backoff,
  StockTwits transport hardening, and Alpha Vantage timeout plus
  key-versus-rate-limit handling.
- **Structured output.** Local OpenAI-compatible servers no longer reject
  object-form `tool_choice`; a thinking model that returns no parsed result falls
  back to free text; null-ish strings in optional price fields coerce to `None`.
  (#1038, #1051, #1057)

### Removed

- The no-op `analyst_concurrency_limit` config knob; parallel analyst execution
  is planned for a later release. (#979)
- The unused committed `uv.lock`. (#1030)

### Contributors

Thanks to everyone who shaped this release through code, design, and reports:

[@CadeYu](https://github.com/CadeYu), [@Zavianx](https://github.com/Zavianx), [@weijianz-opc](https://github.com/weijianz-opc), [@naltun](https://github.com/naltun), [@brahmasky](https://github.com/brahmasky), [@nik2208](https://github.com/nik2208), [@thieucong98](https://github.com/thieucong98), [@Derekko-web](https://github.com/Derekko-web), [@LukiPrince](https://github.com/LukiPrince), [@Eddieargenal](https://github.com/Eddieargenal), [@Ghraven](https://github.com/Ghraven), [@ms32035](https://github.com/ms32035), [@yting27](https://github.com/yting27), [@nyxst4ck](https://github.com/nyxst4ck), [@KenCheung-AIxFinance](https://github.com/KenCheung-AIxFinance), [@yangyusheng2n](https://github.com/yangyusheng2n), [@fareloj](https://github.com/fareloj), [@haosenwang1018](https://github.com/haosenwang1018), [@octo-patch](https://github.com/octo-patch), [@seifenk](https://github.com/seifenk), [@CaoYuhaoCarl](https://github.com/CaoYuhaoCarl), [@mihailnica10](https://github.com/mihailnica10), [@Dado-hash](https://github.com/Dado-hash), [@Handsomemikezzz](https://github.com/Handsomemikezzz), [@ydhawesome](https://github.com/ydhawesome), [@macd2](https://github.com/macd2), [@AyushKar2005](https://github.com/AyushKar2005), [@wildhuman](https://github.com/wildhuman), [@robert23kim](https://github.com/robert23kim), [@bngness](https://github.com/bngness), [@tedix-rodrigo](https://github.com/tedix-rodrigo), [@malaccan](https://github.com/malaccan), [@rfalken78](https://github.com/rfalken78), [@dengli1971-droid](https://github.com/dengli1971-droid), [@proofconcept39](https://github.com/proofconcept39), [@prasta1](https://github.com/prasta1), [@liximin](https://github.com/liximin), [@jeffhuen](https://github.com/jeffhuen), [@mazar](https://github.com/mazar), [@soyangelromero](https://github.com/soyangelromero), [@CNQQC](https://github.com/CNQQC), [@dovetaill](https://github.com/dovetaill), [@fperdigon](https://github.com/fperdigon), [@gyx09212214-prog](https://github.com/gyx09212214-prog), [@RSXLX](https://github.com/RSXLX).

## [0.2.5] — 2026-05-11

### Added

- **Grounded Sentiment Analyst.** The renamed `sentiment_analyst` now reads
  real Yahoo News, StockTwits, and Reddit data before generating its report,
  replacing the prior flow that could fabricate social posts under prompt
  pressure. (#557, #607)
- **MiniMax provider** with the full M2.x catalog (M2.7 / M2.5 / M2.1 / M2
  plus highspeed variants, 204K context). Dual-region: Global
  (`MINIMAX_API_KEY`) and China (`MINIMAX_CN_API_KEY`).
- **Dual-region Qwen and GLM** with separate keys per region — international
  (`DASHSCOPE_API_KEY`, `ZHIPU_API_KEY`) and China (`DASHSCOPE_CN_API_KEY`,
  `ZHIPU_CN_API_KEY`), selectable via a secondary region prompt. (#758)
- **`TRADINGAGENTS_*` env-var configurability for `DEFAULT_CONFIG`.** Override
  `llm_provider`, deep/quick model IDs, `backend_url`, `output_language`,
  debate-round counts, checkpoint flag, and benchmark ticker via `.env` with
  type-aware coercion (string / int / bool). (#602)
- **Interactive API-key detection in the CLI.** When the selected provider's
  key is missing, the CLI prompts for it and persists the value to `.env`
  so the analysis run continues without restart.
- **Remote Ollama support.** `OLLAMA_BASE_URL` points the CLI and the
  programmatic client at a remote `ollama-serve`. The CLI surfaces the
  resolved endpoint and warns on common malformed inputs. Adds a
  `"Custom model ID"` option for models pulled via `ollama pull`. (#648, #768)
- **Configurable news-fetch parameters** in `DEFAULT_CONFIG` — per-ticker
  article limit, macro headline limit, lookback window, and macro search
  queries. (#606, #683)
- **Configurable alpha benchmark** for non-US tickers. Replaces hardcoded
  SPY with regional indices for `.NS` (^NSEI), `.T` (^N225), `.HK` (^HSI),
  `.L` (^FTSE), `.TO` (^GSPTSE), `.AX` (^AXJO), `.BO` (^BSESN); explicit
  `benchmark_ticker` override available. Eliminates FX drift dominating
  alpha for non-USD listings. (#628, #684)
- **Multi-language output covers every user-facing agent** — researchers,
  risk debators, research manager, and trader, ending the previous
  partial-localization reports. (#575)
- **Model catalog refresh.** OpenAI GPT-5.5 frontier, Anthropic Claude Opus
  4.7, Gemini 3.1 Flash-Lite GA, xAI Grok 4.20, Qwen 3.6 line. Versioned IDs
  only; auto-shifting aliases moved to the `"Custom model ID"` option.

### Changed

- **Sentiment Analyst** is now consistently named across the CLI dropdown,
  status panel, and final reports (previously the backend was renamed but
  the CLI still said "Social Analyst"). The `AnalystType.SOCIAL = "social"`
  wire value is kept for saved-config back-compat.

### Fixed

- **Structured output works on DeepSeek V4 / reasoner and MiniMax M2.x.**
  Those providers reject `tool_choice` per their tool-calling docs; the
  binding flow now skips it automatically via a capability table.
- **`pip install .` installations pick up the project `.env`** when running
  the CLI as a console script. (#747)
- **Reports save end-to-end** — streamed chunks were previously dropped from
  `complete_report.md`. (#719, #736)
- **Ticker prompt preserves exchange suffixes** (`.SH`, `.SZ`, `.SS`, `.HK`,
  `.T`, etc.) for A-share, HK, Tokyo, and other non-US flows. (#770)
- **Docker permission errors** no longer block first-run write to
  `~/.tradingagents/`. (#519, #627, #672, #771)
- **Config state no longer leaks between runs** when sub-dicts are mutated;
  `set_config` partial updates preserve sibling defaults. (#788)
- **`max_recur_limit` config actually applies** — previously read but not
  forwarded to the propagator. (#764)
- **Missing-API-key error** names the exact env var to set. (#680)
- **Quieter startup** — suppressed the noisy upstream
  `LangChainPendingDeprecationWarning` from langgraph-checkpoint; will be
  removed once that package ships its fix.

### Security

- **Ticker path-traversal validation** at every filesystem-path site (cache,
  checkpoint database, results) so a malicious ticker cannot escape its
  intended directory. (#618)

## [0.2.4] — 2026-04-25

### Added

- **Structured-output decision agents.** Research Manager, Trader, and Portfolio
  Manager now use `llm.with_structured_output(Schema)` on their primary call
  and return typed Pydantic instances. Each provider's native structured-output
  mode is used (`json_schema` for OpenAI / xAI, `response_schema` for Gemini,
  tool-use for Anthropic, function-calling for OpenAI-compatible providers).
  Render helpers preserve the existing markdown shape so memory log, CLI
  display, and saved reports keep working unchanged. (#434)
- **LangGraph checkpoint resume** — opt-in via `--checkpoint`. State is saved
  after each node so crashed or interrupted runs resume from the last
  successful step. Per-ticker SQLite databases under
  `~/.tradingagents/cache/checkpoints/`. `--clear-checkpoints` resets them. (#594)
- **Persistent decision log** replacing the per-agent BM25 memory. Decisions
  are stored automatically at the end of `propagate()`; the next same-ticker
  run resolves prior pending entries with realised return, alpha vs SPY, and
  a one-paragraph reflection. Override path with `TRADINGAGENTS_MEMORY_LOG_PATH`.
  Optional `memory_log_max_entries` config caps resolved entries; pending
  entries are never pruned. (#578, #563, #564, #579)
- **DeepSeek, Qwen (Alibaba DashScope), GLM (Zhipu), and Azure OpenAI**
  providers, plus dynamic OpenRouter model selection.
- **Docker support** — multi-stage build with separate dev and runtime images.
- **`scripts/smoke_structured_output.py`** — diagnostic that exercises the
  three structured-output agents against any provider so contributors can
  verify their setup with one command.
- **5-tier rating scale** (Buy / Overweight / Hold / Underweight / Sell) used
  consistently by Research Manager, Portfolio Manager, signal processor, and
  the memory log; Trader keeps 3-tier (Buy / Hold / Sell) since transaction
  direction is naturally ternary.
- **Pytest fixtures** — lazy LLM client imports plus placeholder API keys so
  the test suite runs cleanly without credentials. (#588)

### Changed

- **`backend_url` default is now `None`** rather than the OpenAI URL. Each
  provider client falls back to its native default. The previous default
  leaked the OpenAI URL into non-OpenAI clients (e.g. Gemini), producing
  malformed request URLs for Python users who switched providers without
  overriding `backend_url`. The CLI flow is unaffected.
- All file I/O passes explicit `encoding="utf-8"` so Windows users no longer
  hit `UnicodeEncodeError` with the cp1252 default. (#543, #550, #576)
- Cache and log directories moved to `~/.tradingagents/` to resolve Docker
  permission issues. (#519)
- `SignalProcessor` reads the rating from the Portfolio Manager's rendered
  markdown via a deterministic heuristic — no extra LLM call.
- OpenAI structured-output calls default to `method="function_calling"` to
  avoid noisy `PydanticSerializationUnexpectedValue` warnings emitted by
  langchain-openai's Responses-API parse path. Same typed result, no warnings.

### Fixed

- Empty memory no longer triggers fabricated past-lessons in agent prompts;
  the memory-log redesign makes this structurally impossible since only the
  Portfolio Manager consults memory and only when entries exist. (#572)
- Tool-call logging processes every chunk message, not just the last one, and
  memory score normalization handles empty score arrays. (#534, #531)

### Removed

- `FinancialSituationMemory` (the per-agent BM25 system) and the dead
  `reflect_and_remember()` plumbing; subsumed by the persistent decision log.
- Hardcoded Google endpoint that caused 404 when `langchain-google-genai`
  changed its API path. (#493, #496)

### Contributors

Thanks to everyone who shaped this release through code, design, and reports:

- [@claytonbrown](https://github.com/claytonbrown) — checkpoint resume (#594), test fixtures (#588), design feedback on cost tracking (#582) and structured validation (#583)
- [@Bcardo](https://github.com/Bcardo) — memory-log redesign (#579), empty-memory hallucination report (#572), encoding fix proposal (#570)
- [@voidborne-d](https://github.com/voidborne-d) — memory persistence design (#564), portfolio manager state fix (#503)
- [@mannubaveja007](https://github.com/mannubaveja007) — structured-output feature request (#434)
- [@kelder66](https://github.com/kelder66) — RAM-only memory issue (#563)
- [@Gujiassh](https://github.com/Gujiassh) — tool-call logging fix (#534), test stub PR (#533)
- [@iuyup](https://github.com/iuyup) — memory score normalization fix (#531)
- [@kaihg](https://github.com/kaihg) — Google base_url fix (#496)
- [@32ryh98yfe](https://github.com/32ryh98yfe) — Gemini 404 report (#493)
- [@uppb](https://github.com/uppb) — OpenRouter dynamic model selection (#482)
- [@guoz14](https://github.com/guoz14) — OpenRouter limited-model report (#337)
- [@samchenku](https://github.com/samchenku) — indicator name normalization (#490)
- [@JasonOA888](https://github.com/JasonOA888) — y_finance pandas import fix (#488)
- [@tiffanychum](https://github.com/tiffanychum) — stale import cleanup (#499)
- [@zaizou](https://github.com/zaizou) — Docker permission issue (#519)
- [@Stosman123](https://github.com/Stosman123), [@mauropuga](https://github.com/mauropuga), [@hotwind2015](https://github.com/hotwind2015) — Windows encoding bug reports (#543, #550, #576)
- [@nnishad](https://github.com/nnishad), [@atharvajoshi01](https://github.com/atharvajoshi01) — encoding fix proposals (#568, #549)

## [0.2.3] — 2026-03-29

### Added

- **Multi-language output** for analyst reports and final decisions, with a
  CLI selector. Internal agent debate stays in English for reasoning quality. (#472)
- **GPT-5.4 family models** in the default catalog, with deep/quick model split.
- **Unified model catalog** as a single source of truth for CLI options and
  provider validation.

### Changed

- `base_url` is forwarded to Google and Anthropic clients so corporate proxies
  work consistently across providers. (#427)
- Standardised the Google `api_key` parameter to the unified `api_key` form.

### Fixed

- Backtesting fetchers no longer leak look-ahead data when `curr_date` is in
  the middle of a fetched window. (#475)
- Invalid indicator names from the LLM are caught at the tool boundary instead
  of crashing the run. (#429)
- yfinance news fetchers respect the same exponential-backoff retry as price
  fetchers. (#445)

### Contributors

- [@ahmedk20](https://github.com/ahmedk20) — multi-language output (#472)
- [@CadeYu](https://github.com/CadeYu) — model catalog typing (#464)
- [@javierdejesusda](https://github.com/javierdejesusda) — unified Google API key parameter (#453)
- [@voidborne-d](https://github.com/voidborne-d) — yfinance news retry (#445)
- [@kostakost2](https://github.com/kostakost2) — look-ahead bias report (#475)
- [@lu-zhengda](https://github.com/lu-zhengda) — proxy/base_url support request (#427)
- [@VamsiKrishna2021](https://github.com/VamsiKrishna2021) — invalid indicator crash report (#429)

## [0.2.2] — 2026-03-22

### Added

- **Five-tier rating scale** (Buy / Overweight / Hold / Underweight / Sell)
  introduced for the Portfolio Manager.
- **Anthropic effort level** support for Claude models.
- **OpenAI Responses API** path for native OpenAI models.

### Changed

- `risk_manager` renamed to `portfolio_manager` to match the role description
  shown in the CLI display.
- Exchange-qualified tickers (e.g. `7203.T`, `BRK.B`) preserved across all
  agent prompts and tool calls.
- Process-level UTF-8 default attempted for cross-platform consistency
  (note: this approach did not actually take effect; replaced in v0.2.4 with
  explicit per-call `encoding="utf-8"` arguments).

### Fixed

- yfinance rate-limit errors are retried with exponential backoff. (#426)
- HTTP client SSL customisation is supported for environments that need
  custom certificate bundles. (#379)
- Report-section writes handle list-of-string content gracefully.

### Contributors

- [@CadeYu](https://github.com/CadeYu) — exchange-qualified ticker preservation (#413)
- [@yang1002378395-cmyk](https://github.com/yang1002378395-cmyk) — HTTP client SSL customisation (#379)

## [0.2.1] — 2026-03-15

### Security

- Patched `langchain-core` vulnerability (LangGrinch). (#335)
- Removed `chainlit` dependency affected by CVE-2026-22218.

### Added

- `pyproject.toml` build-system configuration; the project now installs via
  modern packaging tooling.

### Removed

- `setup.py` — dependencies consolidated to `pyproject.toml`.

### Fixed

- Risk manager reads the correct fundamental report source. (#341)
- All `open()` calls receive an explicit UTF-8 encoding (initial pass).
- `get_indicators` tool handles comma-separated indicator names from the LLM. (#368)
- `Propagation` initialises every debate-state field so risk debaters never
  see missing keys.
- Stock data parsing tolerates malformed CSVs and NaN values.
- Conditional debate logic respects the configured round count. (#361)

### Contributors

- [@RinZ27](https://github.com/RinZ27) — `langchain-core` security patch (#335)
- [@Ljx-007](https://github.com/Ljx-007) — risk manager fundamental-report fix (#341)
- [@makk9](https://github.com/makk9) — debate-rounds config issue (#361)

## [0.2.0] — 2026-02-04

This is the largest release since the initial public version. The framework
moved from single-provider to a multi-provider architecture and grew several
production-ready surfaces.

### Added

- **Multi-provider LLM support** (OpenAI, Google, Anthropic, xAI, OpenRouter,
  Ollama) via a factory pattern, with provider-specific thinking configurations.
- **Alpha Vantage** integration as a configurable primary data provider, with
  yfinance as a community-stability fallback.
- **Footer statistics** in the CLI: real-time tracking of LLM calls, tool
  calls, and token usage via LangChain callbacks.
- **Post-analysis report saving** — the framework writes per-section markdown
  files (analyst reports, debate transcripts, final decision) when a run
  completes.
- **Announcements panel** — fetches updates from `api.tauric.ai/v1/announcements`
  for the CLI welcome screen.
- **Tool fallbacks** so a single vendor outage does not stop the pipeline.

### Changed

- Risky / Safe risk debaters renamed to **Aggressive / Conservative** for
  consistency with the displayed agent labels.
- Default data vendor switched to balance reliability and quota across
  community deployments.
- Ollama and OpenRouter model lists updated; default endpoints clarified.

### Fixed

- Analyst status tracking and message deduplication in the live display.
- Infinite-loop guard in the agent loop; reflection and logging hardened.
- Various data-vendor implementation bugs and tool-signature mismatches.

### Contributors

This release is the first with substantial outside contributions; many community
PRs from late 2025 also landed here.

- [@luohy15](https://github.com/luohy15) — Alpha Vantage data-vendor integration (#235)
- [@EdwardoSunny](https://github.com/EdwardoSunny) — yfinance fetching optimisations (#245)
- [@Mirza-Samad-Ahmed-Baig](https://github.com/Mirza-Samad-Ahmed-Baig) — infinite-loop guard, reflection, and logging fixes (#89)
- [@ZeroAct](https://github.com/ZeroAct) — saved results path support (#29)
- [@Zhongyi-Lu](https://github.com/Zhongyi-Lu) — `.env` gitignore (#49)
- [@csoboy](https://github.com/csoboy) — local Ollama setup (#53)
- [@chauhang](https://github.com/chauhang) — initial Docker support attempt (#47, later reverted; the merged Docker support shipped in v0.2.4)

## [0.1.1] — 2025-06-07

### Removed

- Static site assets that had been bundled with v0.1.0; the public site now
  lives separately.

## [0.1.0] — 2025-06-05

### Added

- **Initial public release** of the TradingAgents multi-agent trading
  framework: market / sentiment / news / fundamentals analysts; bull and bear
  researchers; trader; aggressive, conservative, and neutral risk debaters;
  portfolio manager. LangGraph orchestration, yfinance data, per-agent
  BM25 memory, single-provider OpenAI integration, interactive CLI.

[0.2.4]: https://github.com/TauricResearch/TradingAgents/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/TauricResearch/TradingAgents/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/TauricResearch/TradingAgents/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/TauricResearch/TradingAgents/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/TauricResearch/TradingAgents/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/TauricResearch/TradingAgents/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/TauricResearch/TradingAgents/releases/tag/v0.1.0

---

## Upstream releases (TauricResearch/TradingAgents)

Synced 2026-09-15 (`85946c2` v0.3.0 → `be952b8` v0.4.2). The notes below are upstream's own, kept verbatim; this fork's entries above say what was taken and what was not.

## [0.4.0] — 2026-08-31

Look-ahead and point-in-time fixes across the data and memory layers, clearer
decision signals, working CLI checkpoint resume, and the GPT-5.6 / GLM-5.3 models.

### Fixed

- **FRED macro look-ahead.** Historical macro requests were served from today's
  data vintage, leaking later revisions into a backtest; both the observations
  and metadata requests now pin the vintage to the as-of date. (#1275)
- **Social sentiment look-ahead.** StockTwits and Reddit were fetched with no
  date, so a historical run showed today's chatter as if it were from the as-of
  date; the social path is now trimmed to the analysis window, via one shared
  UTC half-open window rule (`dataflows/date_window`) used by news too. (#1220)
- **Memory point-in-time guard.** `get_past_context` returned every resolved
  lesson regardless of the run date; each resolved entry now records the date
  its outcome became known, and a historical run only sees lessons resolved by
  the trade date. (#1251)
- **Premature reflection.** A decision was settled on a partial return if a rerun
  happened before its holding window fully traded; resolution now waits for the
  full window. (#1169)
- **Latest OHLCV bar dropped.** The newest bar with a NaN close was silently
  dropped before the date cutoff, making the previous trading day look like the
  latest; dates are normalized per element (DST- and non-US-market safe) and a
  missing latest close raises rather than falling back. (#1201)
- **Debate opening fabrication.** The first speaker in each debate round rebutted
  an empty opponent response, fabricating the other side; all five debators now
  open with their own case when no opponent has spoken. (#1176)
- **Silent Hold.** An unparseable Portfolio Manager rating (including a fullwidth
  colon) was coerced to a tradeable Hold; it now surfaces a `REVIEW` sentinel,
  with `parse_rating` keeping its silent default for compatibility callers. (#1170)
- **`--checkpoint` was a no-op on the CLI.** Checkpoint setup lived only in
  `propagate()`; the CLI streamed the checkpointer-less graph. The lifecycle is
  now shared, and a resume feeds `None` so LangGraph continues the interrupted
  run instead of duplicating messages. (#1249)
- **DeepSeek via OpenRouter.** `deepseek/<id>` fell through to default
  capabilities and had object-form `tool_choice` forced on it; the official
  namespace is stripped so it reuses the native DeepSeek quirks. (#1199)
- **Trader price grounding.** The Trader saw only the digested plan; it now also
  receives the technical market report so entry/stop levels anchor to real price
  structure. (#1167)

### Added

- **Configurable output-token cap.** `max_tokens` / `TRADINGAGENTS_MAX_TOKENS`,
  forwarded to every provider (Gemini as `max_output_tokens`), so a model that
  emits unbounded reasoning can be bounded instead of hanging. (#1204)
- **Latest models.** Added the GPT-5.6 family (`gpt-5.6` / `gpt-5.6-terra` /
  `gpt-5.6-luna`) and GLM-5.3 (`glm-5.3`, `glm-5.3-flash`). The default models
  are now `gpt-5.6` (deep) and `gpt-5.6-luna` (quick).

### Contributors

Thanks to everyone who reported these or sent a fix:

[@PyriteResearch](https://github.com/PyriteResearch), [@yiran1268](https://github.com/yiran1268), [@fabiolenine](https://github.com/fabiolenine), [@lx7720](https://github.com/lx7720), [@taro0915](https://github.com/taro0915), [@Jaswanth-Sriram-Veturi](https://github.com/Jaswanth-Sriram-Veturi), [@ariesy](https://github.com/ariesy), [@liangzj1999](https://github.com/liangzj1999), [@zkwang616](https://github.com/zkwang616), [@aniketshukla1](https://github.com/aniketshukla1), [@loulanyue](https://github.com/loulanyue), [@hudsonwa](https://github.com/hudsonwa), [@daleselaji-dev](https://github.com/daleselaji-dev), [@wolfoswald777-crypto](https://github.com/wolfoswald777-crypto).

## [0.3.1] — 2026-07-05

Correctness and stability patch: data look-ahead, graph-router crash-safety,
checkpoint identity, crypto sentiment sources, and configurable resilience.

### Fixed

- **Alpha Vantage look-ahead filter now runs.** The fundamentals payload is a
  JSON string, so the dict-only guard skipped filtering and future-dated reports
  leaked into historical runs; parse before filtering. (#1115, @zachthebird)
- **News analyst prompt matches the tool.** The prompt advertised
  `get_news(query, ...)` but the tool takes a ticker; aligned to stop
  hallucinated free-text query calls. (#1116, @shcheuk)
- **Shared debate/risk routers can't crash mid-run.** Both routers return more
  targets than any one edge mapped; every edge now shares the complete path map,
  so a fall-through under prompt/i18n/refactor drift stays routable.
  (#1088, @Fr3ya, @sa7an7, @Sushanth012)
- **Checkpoint resume respects graph shape.** The thread id folds in selected
  analysts, debate/risk depth, and asset mode, so a resume under different
  choices no longer continues the wrong graph. (#1089, @bossjoker1, @Ghraven)
- **Crypto sentiment sources resolve.** StockTwits lists crypto as `<BASE>.X`
  (Yahoo's `BTC-USD` 404s) and Reddit needs the base symbol to match; the social
  path now maps crypto correctly for both. (#1113, @suremadoreai)

### Added

- **Configurable LLM retry budget.** `llm_max_retries` /
  `TRADINGAGENTS_LLM_MAX_RETRIES` is forwarded to every provider, so a transient
  429 burst no longer aborts a run. (#1091, @yanggaome)
- **Bedrock API-key auth.** `AWS_BEARER_TOKEN_BEDROCK` authenticates Amazon
  Bedrock without AWS access keys and takes precedence over an ambient
  `AWS_PROFILE`. (#1103, @praxstack)
- **Latest Claude models.** Added Claude Sonnet 5 (`claude-sonnet-5`) and
  Fable 5 (`claude-fable-5`); effort control now covers the Claude 5 line.
