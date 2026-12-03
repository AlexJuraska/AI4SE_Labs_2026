# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 4.25b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: Nice use of existing frameworks, succint explanations

## Task 2
- Awarded: 1b
- Commentary: Cool that report mentions exact model; visualizations from Task 4; with STAR, on line 67 in results, the model cheated by hard-coding results instead of transforming the natural text into SQL

## Task 3
- Awarded: 1b
- Commentary: Nice choice for production environments with constrained budget; Seems like RTF is the best production choice, right (best time and token cost with good accuracy)?

## Task 4
- Awarded: 1.25b
- Commentary: I appreciate breakdown by question type, comments on distracting text, and interpretation of data in relation to the model; report states significance of differences between data, but does not say how it came to that conclusion - what statistical tests (normality first, difference between data samples second) with what results (p-value) were performed on what significance level (alpha value)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: good that you process documents by agent individually (som reasonable batching might also work); in case of (really) huge corpora, loading all documents in the first deterministic step might cause trouble; I appreciate the deterministic validation node - determinist 'gates' are great for feedback for AI's behaviour; max rounds is important for any AI feedback loop; careful about stuff like MIN_EXPLANATION_WORDS - you might end up forcing LLM to hallucinate (i.e. to bullshit)
- Breakdown:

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
