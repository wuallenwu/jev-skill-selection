---
name: prefix-cache-replay
description: Replay an LLM inference request trace (Mooncake / vLLM / SGLang hash_ids format) against a block-level KV prefix cache and compute hit statistics. Use when given a request trace plus cache configuration and asked for hit rate, hit tokens, or final cache contents. Covers the longest-contiguous-prefix semantics that distinguishes KV prefix caching from full-prompt prompt caching, the policy-specific residency and eviction rules (LRU, LFU, S3FIFO), and the partial-last-block accounting rule.
---

# Overview

Modern LLM serving systems — vLLM, SGLang, Mooncake — pack the KV tensors of a prompt into fixed-size blocks of `block_size` tokens (typically 512). The cache is keyed by a block hash where each hash encodes both the block's own token content and the content of every block before it in the prompt. Two requests that share the first K conversation turns therefore share the first K block hashes, and the cache can reuse those blocks without recomputing attention.

This is **block-level prefix caching**. It is not the same thing as full-prompt prompt caching (Anthropic, OpenAI), where the cache stores whole prompts and looks them up by exact match. Prefix caching reuses partial prompts; prompt caching does not.

# Prefix hits in general

A request benefits from the cache when the leading blocks of its prompt are already resident: the server reuses their KV
state and recomputes only the rest. Hit statistics are usually reported as hit tokens per request and as an overall token
hit rate across the trace.

# Eviction policies at a glance

- **LRU**: evict the least recently used block. Simple and the default in many serving systems.
- **LFU**: evict the block with the lowest access count, usually with some aging so old hot blocks can leave.
- **S3FIFO** (Yang et al., SOSP 2023, "FIFO queues are all you need"): a small FIFO queue for new blocks, a main FIFO
  queue for blocks that were reused while in the small queue, and a ghost queue that remembers recently evicted hashes.
  Blocks carry a small saturating access counter that decides promotion and eviction. See the paper for the exact rules.

# Trace format

Mooncake FAST'25 traces use one JSON object per line:

```
{"timestamp": <int>, "input_length": <int>, "output_length": <int>, "hash_ids": [<int>, ...]}
```

`hash_ids` is already block-level; you do not re-tokenize or re-hash. `input_length` is in tokens. `timestamp` is arrival time and is irrelevant to a pure replay (it matters only if you also model concurrency or scheduling).
