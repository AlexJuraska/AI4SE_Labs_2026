# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 4.97b out of 5b
- Commentary: The submission is a single-file LangGraph network with 7 nodes: 4 agentic (extract, synthesize, review, revise), 3 deterministic (load, validate, finalize), a bounded review→revise→validate feedback loop, and three distinct OpenAI models (gpt-5-mini, gpt-5.6-luna, gpt-5.4-nano). Every OS spec is backed by a dedicated schema field, prompt instruction, or deterministic validation rule, and the generated document demonstrates each one (unique R-NNN IDs, per-requirement sources, MoSCoW priorities with an explained scale, blacklist and excluded-content sections). All 5 ANS and all 9 OS requirements are met; the only deductions possible are for output-quality nuances that the assignment explicitly exempts, so the full 4.97b (reported as 5b) is awarded.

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

<!-- For every met requirement, provide:
     **ANSx / OSx** - <file:line> — <symbol/function/field/prompt-line> — <one sentence explaining why this satisfies the requirement>
     Leave COMMENTARY blank in the table for met rows; only fill COMMENTARY for rows that are NOT met.
-->

- **ANS1** - `requirements_network.py:306,362,442,479` — `extract_requirements`, `synthesize_requirements`, `review_requirements`, `revise_requirements` — four registered graph nodes each build a `ChatOpenAI` via `make_model(...)` and call `.with_structured_output(...).invoke(...)`, exceeding the 3 agentic-node minimum.
- **ANS2** — `requirements_network.py:272,387,513` — `load_documents`, `validate_requirements`, `finalize` — three nodes are pure-Python (file I/O, regex/ID/coverage checks, dict merging) and invoke no LLM, satisfying the deterministic-node requirement.
- **ANS3** — `requirements_network.py:472-477,546-547` — `route_review` + `graph.add_conditional_edges("review_requirements", ...)` and `graph.add_edge("revise_requirements", "validate_requirements")` — an unapproved review routes to `revise_requirements`, which loops back through `validate_requirements` into `review_requirements`, bounded by `MAX_REVIEW_ROUNDS` (`requirements_network.py:32,474`).
- **ANS4** — `requirements_network.py:24-28` — `MODELS = {"extract": ("gpt-5-mini", ...), "synthesize": ("gpt-5.6-luna", ...), "review": ("gpt-5.4-nano", ...)}` — three distinct LLM models are assigned to different roles (revision reuses the synthesize model), meeting the ≥3-model spec.
- **ANS5** — `requirements_network.py:21,529,549` — `from langgraph.graph import END, START, StateGraph`; `StateGraph(NetworkState)` in `build_network`, nodes added via `graph.add_node`/`add_edge`/`add_conditional_edges`, and `graph.compile()` — the network is implemented in Python's LangGraph framework (dependency pinned at `requirements.txt:2`).
- **OS1** — `requirements_network.py:559-606,621-622` — `render_markdown()` writes one Markdown file (`args.output_file.write_text(...)`) with fixed sections (title, Priority scale, Requirements, Discarded blacklist, Excluded non-requirement content); the produced artifact is the single structured document `generated_requirements.md:1-490`.
- **OS2** — `requirements_network.py:208,375,393-400` — `CandidateRequirement.id` (`"R-NNN"` form), synthesize prompt ("Assign unique IDs R-001, R-002, ...") and `validate_requirements` duplicate-ID check (`seen_ids`) enforce unique IDs; the output contains unique IDs R-001…R-047 (`generated_requirements.md:11,379`).
- **OS3** — `requirements_network.py:368-369,402-408,449` — synthesize prompt ("Merge semantically duplicate candidates into one requirement"), `validate_requirements` duplicate-name check, and the review node's explicit check for "duplicate or overlapping requirements" collectively address semantic deduplication; the generated requirements are distinct (e.g. `generated_requirements.md:163` R-020 vs `generated_requirements.md:171` R-021 are differentiated scope, not duplicates).
- **OS4** — `requirements_network.py:215,356,410-417,581` — `CandidateRequirement.sources` (`min_length=1`), per-document source stamping in `extract_requirements`, the validation that every source is an existing input filename, and the `**Sources:**` render line give per-requirement traceability; visible in `generated_requirements.md:17,25,49`.
- **OS5** — `requirements_network.py:209-213,420-421,575-579` — `name` ("short descriptive name") and `explanation` ("one paragraph of rationale and context") schema fields, plus the `MIN_EXPLANATION_WORDS = 25` paragraph-length gate; the output shows `### R-001: Management reporting scope` followed by a full paragraph (`generated_requirements.md:11-15`).
- **OS6** — `requirements_network.py:214,563-567,424-427` — `priority: Literal["Must","Should","Could","Won't"]`, a rendered "## Priority scale" section explaining each level, and a modal-verb consistency check (`PRIORITY_MODALS`); present at the top of the document (`generated_requirements.md:3-7`) and per requirement (e.g. `generated_requirements.md:12`).
- **OS7** — `requirements_network.py:43-52,449-455,486-492` — shared `STYLE_RULES` (one consistent term per concept, modal verbs per priority) injected into every prompt, a review node that checks for "contradictory requirements" and "inconsistent terminology", and a revise prompt that fixes them; consistent "shall/should" usage and vocabulary are visible throughout `generated_requirements.md`.
- **OS8** — `requirements_network.py:314-315,369-371,429-437` — extract prompt ("do not skip requirements that are stated only once or informally"), synthesize prompt ("Every candidate must end up either merged into a kept requirement or listed in discarded; do not silently drop any"), and the deterministic completeness check that flags any source document whose candidates appear in neither requirements nor discarded.
- **OS9** — `requirements_network.py:221-229,318-319,372-373,588-597` — `DiscardedItem` schema with `category` (`conflicting`/`nonsensical`/`out_of_scope`/`non_requirement`) and `reason`, prompts requiring discarded candidates to be recorded with a concrete reason, and the rendered "## Discarded requirements (blacklist)" section; the output blacklist gives category, reason, and sources per entry (`generated_requirements.md:387-394`).
