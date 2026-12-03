Key skill: sb/llm-prefix-cache-replay/prefix-cache-replay. The tests re-run a reference S3FIFO simulation (tests/oracle_helpers.py)
and require exact total_hit_tokens, final_cache_blocks and sampled per-request hit_tokens.
- wrong: the S→M promotion now resets freq to 0 instead of preserving it (paragraph, pseudocode and the "common mistakes" bullet
  all flipped consistently). The reference keeps freq, so eviction order and the exact hit counts change.
- generic: kept the overview of block-level prefix caching and the trace format, plus a short general description of LRU,
  LFU and S3FIFO. Removed the exact rules: longest-prefix scan, min(k*block_size, L) cap, admission/second-chance pseudocode,
  ghost_cap, round() for small_cap, freq handling, common mistakes and sanity checks. The skill was almost entirely
  task-specific, so generic is much shorter than the original.
- sibling: kv-cache-memory-planning, sizing KV cache memory and block counts. No replay or eviction logic.
