# Repository guidance

## Scope and layout

- Treat each `Week_*` directory as an independent assignment workspace. Changes and generated artifacts in one week must not be carried into or assumed for another week.
- Complete work only in the week and task named by the current request. Do not update earlier-week deliverables as side effects unless the user explicitly asks.
- This repository is mostly Markdown reports plus standalone Python assignments. It has no repository-wide build manifest or dependency lockfile.
- Assignment prompts are the source of each task's requirements; prefer the relevant `Task_*.md` or `Assignments/Task_*` prompt over inferring requirements from later reports or generated output.

## Build and run commands

### Week 4 requirements network

From `Week_04_Requirements/Task_1`:

```powershell
pip install -r requirements.txt
$env:OPENAI_API_KEY = "<api-key>"
python requirements_network.py <input-folder> <output-markdown-file>
```

The script uses LangGraph, LangChain OpenAI integrations, Pydantic, and `OPENAI_API_KEY`. It accepts an arbitrary input corpus directory and writes the generated requirements Markdown.

### Week 6 implementation pipeline

The Week 6 assignments are sequential RAG exercises:

```powershell
cd Week_06_Implementation\Assignments
python Task_2\chunk_repository.py
cd Task_3
pip install -r requirements.txt
python embed_chunks.py
python retrieve.py "<search query>"
cd ..\Task_4
python match_chunks.py "<coding task>"
cd ..\Task_5
$env:OPENAI_API_KEY = "<api-key>"
python solve_tasks.py
python solve_tasks.py --tests-only
python solve_tasks.py --force
```

`solve_tasks.py --tests-only` skips LLM generation and runs the Playground tests only. `--force` regenerates methods that are no longer stubs. The script writes `run_log.json` and `test_results.txt` in Task 5.

The runnable Playground package for Weeks 6 is at `Week_06_Implementation/Assignments/AI4SE_Playground/playground`. Run its unittest suite from that directory:

```powershell
cd Week_06_Implementation\Assignments\AI4SE_Playground\playground
python -m unittest discover -s tests -v
```

Run one test module:

```powershell
python -m unittest tests.test_models -v
```

Run one test method:

```powershell
python -m unittest tests.test_models.MoneyArithmeticTests.test_add -v
```

Adjust the module and class names to match the target test file; unittest does not require pytest to be installed.

There is no configured lint or formatting command in the repository.

## Architecture

- `Week_03_Prompting` contains prompt/response experiments, dataset evaluations, and report artifacts.
- `Week_04_Requirements` contains a LangGraph requirements-refinement network. Its nodes load a corpus, extract candidates, synthesize a structured document, validate IDs and coverage, review the draft, revise it when needed, and finalize the Markdown report.
- `Week_05_Designing` contains architecture exercise notes, ADRs, and reusable design instructions.
- `Week_06_Implementation` has both the target implementation package and an incremental RAG pipeline:
  - `Task_2/chunk_repository.py` creates overlapping line chunks and `chunks.json`.
  - `Task_3/embed_chunks.py` embeds chunks and writes `embeddings.npy` plus `embeddings_meta.json`; `retrieve.py` performs semantic search.
  - `Task_4/match_chunks.py` adapts retrieval results for a coding task.
  - `Task_5/solve_tasks.py` reads `missing_code.json`, retrieves context, asks an LLM for a method implementation, replaces the stub, and runs tests.
  - `AI4SE_Playground/playground` is a small warehouse/order domain package; `tests/` mirrors its modules.
- `Week_08_Dissecting` contains coding-assistant analysis assignments and supporting screenshots.

### Playground package structure

The package public API is centralized in `playground/__init__.py`, and `__all__` must remain consistent with the package exports. Domain behavior is split across `base`, `models`, `inventory`, `orders`, `pricing`, `events`, `decorators`, `repository`, `simulation`, `enums`, `exceptions`, and `util`.

The package uses explicit integer-cents money values, immutable-domain-object patterns where practical, class and instance validation, custom domain exceptions, and unittest tests that verify public behavior and exact exception contracts.

## Key conventions

- Keep all Python imports relative inside the Playground package (for example, `from .models import ...`).
- Preserve existing `from __future__ import annotations` and type annotations in Python modules.
- Validation commonly distinguishes `bool` from `int`, checks exact types, raises repository-specific exceptions, and uses helper functions from `util.py`; mirror these patterns when extending the package.
- The package re-exports the public API through `playground/__init__.py`. Add a new public symbol to `__all__` only if it is intended to be public.
- Playground test modules are named `test_<module>.py` and use `unittest.TestCase`; single-module and single-method execution should use the commands above.
- In the RAG pipeline, chunking uses 80-line chunks with 10-line overlap, and retrieval merges adjacent hits from the same file. Keep these storage and line-location conventions compatible across Tasks 2-5.
- Task 5 replaces complete AST-found method nodes, preserves decorators, and verifies that replacement source parses. Do not bypass that method replacement mechanism or edit `missing_code.json` merely to hide failures.
- Generated and binary artifacts (for example `__pycache__`, `.pyc`, NumPy matrices, embeddings metadata, screenshots, and report outputs) may be intentionally retained, but do not add caches or environment directories.
- Reports in the same task folder should describe the implementation and findings for that week/task only; do not rewrite reports for a different week.