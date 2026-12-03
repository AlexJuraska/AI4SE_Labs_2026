# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a clean 7-node LangGraph pipeline over the corpus with 4 agentic (LLM) nodes (extract, synthesize, review, revise), 3 deterministic nodes (load, validate, finalize), and a review→revise→validate→review feedback loop capped at MAX_REVIEW_ROUNDS=2. It uses 3 distinct allowed models (gpt-5-mini, gpt-5.6-luna, gpt-5.4-nano) and a Pydantic schema that enforces unique R-NNN IDs, per-requirement sources, paragraph-length explanations, MoSCoW priorities with a documented scale, and a discarded blacklist section. All 14 ANS/OS requirements (5 ANS + 9 OS) are addressed by code, prompts, or schema.

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

**ANS1** — `requirements_network.py:306` (`extract_requirements`) calls `make_model("extract").with_structured_output(Extraction)`; `requirements_network.py:362` (`synthesize_requirements`) calls `make_model("synthesize")`; `requirements_network.py:442` (`review_requirements`) calls `make_model("review")`; `requirements_network.py:479` (`revise_requirements`) calls `make_model("synthesize")`. Four distinct node functions each invoke a ChatOpenAI model.

**ANS2** — `requirements_network.py:272` (`load_documents`) is documented as "Deterministic node: load and normalize every supported corpus file" and performs only file IO with `Path.rglob` and `read_text`; `requirements_network.py:387` (`validate_requirements`) is documented as "Deterministic node: enforce rules that do not need an LLM" and only runs regex/count logic; `requirements_network.py:513` (`finalize`) is documented as "Deterministic node: merge". At least one deterministic node is present.

**ANS3** — `requirements_network.py:546` registers `graph.add_conditional_edges("review_requirements", route_review, ...)`, and `route_review` (`requirements_network.py:472`) returns "revise" when the review is not approved and the round cap is not reached; `requirements_network.py:547` adds the back edge `graph.add_edge("revise_requirements", "validate_requirements")`, which leads back to `review_requirements` via `requirements_network.py:545`. This forms the review→revise→validate→review feedback loop.

**ANS4** — `requirements_network.py:24` defines `MODELS = {"extract": ("gpt-5-mini", ...), "synthesize": ("gpt-5.6-luna", ...), "review": ("gpt-5.4-nano", ...)}`, three distinct model identifiers; `make_model` (`requirements_network.py:290`) reads the role and returns a `ChatOpenAI` with that model, and all three are in the allowed list from `Task_1.md`.

**ANS5** — `requirements_network.py:21` imports `from langgraph.graph import END, START, StateGraph`; `requirements_network.py:529` builds `graph = StateGraph(NetworkState)`; `requirements_network.py:540` calls `graph.add_node(...)`, `requirements_network.py:541-548` register edges and conditional edges, `requirements_network.py:549` calls `graph.compile()`, and `requirements_network.py:617` invokes the compiled network.

**OS1** — `requirements_network.py:559` (`render_markdown`) is the single renderer that builds one document with fixed sections (priority scale, requirements, blacklist, excluded content); `requirements_network.py:622` writes it via `args.output_file.write_text(render_markdown(result["final"]), ...)` to one output file. The generated artifact `generated_requirements.md` is a single structured Markdown document.

**OS2** — `requirements_network.py:208` declares `id: str = Field(description="Unique identifier in the form R-NNN, for example R-001")`; the synthesizer prompt (`requirements_network.py:374-375`) instructs "Assign unique IDs R-001, R-002, ... in thematic order"; `validate_requirements` (`requirements_network.py:395-400`) enforces `re.fullmatch(r"R-\d{3}", req.id)` and flags duplicate IDs.

**OS3** — The synthesize prompt (`requirements_network.py:368-369`) instructs the model to "Merge semantically duplicate candidates into one requirement"; the review prompt (`requirements_network.py:449`) checks for "duplicate or overlapping requirements"; `validate_requirements` (`requirements_network.py:402-408`) detects requirements sharing the same normalized name.

**OS4** — `requirements_network.py:215` declares `sources: list[str] = Field(min_length=1, description="Exact input filenames this was derived from")`; `extract_requirements` (`requirements_network.py:354-358`) tags each candidate's `sources` with its originating document name; `validate_requirements` (`requirements_network.py:410-417`) verifies every source is a known input file; output renders `**Sources:**` per requirement (`requirements_network.py:581`).

**OS5** — `requirements_network.py:209` declares `name` ("Short descriptive name"); `requirements_network.py:211-213` declares `explanation` ("One paragraph of rationale and context"); `validate_requirements` (`requirements_network.py:419-423`) enforces `len(req.explanation.split()) < MIN_EXPLANATION_WORDS` (`MIN_EXPLANATION_WORDS = 25`); output renders both fields (`requirements_network.py:575,579`).

**OS6** — `requirements_network.py:214` declares `priority: Literal["Must", "Should", "Could", "Won't"]`; the extract prompt (`requirements_network.py:315-317`) explains MoSCoW priorities; `requirements_network.py:36-41` defines `PRIORITY_MODALS` used to validate modal usage; `render_markdown` (`requirements_network.py:563-567`) emits a "## Priority scale" section explaining each priority; output renders `**Priority:**` per requirement (`requirements_network.py:576`).

**OS7** — `requirements_network.py:43-52` (`STYLE_RULES`) mandates consistent terminology and modal-verb usage; the review prompt (`requirements_network.py:449`) checks for "contradictory requirements" and "inconsistent terminology"; `validate_requirements` (`requirements_network.py:424-427`) verifies each statement uses the modal matching its priority via `PRIORITY_MODALS`.

**OS8** — The extract prompt (`requirements_network.py:313-315`) states "do not skip requirements that are stated only once or informally"; the synthesize prompt (`requirements_network.py:368-373`) states "Every candidate must end up either merged into a kept requirement or listed in discarded; do not silently drop any"; `validate_requirements` (`requirements_network.py:429-437`) computes the set of contributing candidates and reports any whose source is neither in a requirement's `sources` nor in `discarded`; the review prompt (`requirements_network.py:450`) checks for "candidates whose meaning was dropped".

**OS9** — `requirements_network.py:218` defines `DiscardCategory = Literal["conflicting", "nonsensical", "out_of_scope", "non_requirement"]`; `requirements_network.py:221-229` (`DiscardedItem`) requires `category`, `reason` ("One or two sentences explaining why it was discarded"), and `sources`; `render_markdown` (`requirements_network.py:588-605`) renders a separate "## Discarded requirements (blacklist)" section (and an "Excluded non-requirement content" section) listing each item with its category label, reason, and sources; the generated artifact's blacklist section lists discarded items with category and reason.
