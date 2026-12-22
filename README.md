# codemem
Code-aware memory for coding agents. Retrieval is basic RAG-style keyword search (BM25);
the work is in the memory lifecycle: redaction, deduplication, superseding,
file-change invalidation and expiry. Needs Python 3.9+ with SQLite FTS5.

    python codemem.py ingest sample_events.jsonl
    python codemem.py context "which database do we use"
    python codemem.py list
    python -m unittest
    python evaluate.py

## How it works
events (JSONL) -> filter and redact -> SQLite -> refresh statuses -> search -> context

## Limitations
- Events must already be labelled (kind, topic). No automatic capture or LLM extraction yet.
- Keyword search, no embeddings.
- Any file edit marks a memory stale, even a comment change.
- Secret redaction is pattern-based and will miss some secrets.
- evaluate.py uses 3 hand-made cases. It demonstrates behaviour, it is not a benchmark.

## Next steps
1. Capture events from your agent's hooks. 2. LLM extraction of kind and topic.
3. Embeddings plus BM25. 4. Function-level invalidation. 5. Evaluate on real sessions.
