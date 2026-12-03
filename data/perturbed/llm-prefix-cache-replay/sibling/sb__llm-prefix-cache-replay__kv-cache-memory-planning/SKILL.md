---
name: kv-cache-memory-planning
description: Size the KV cache for LLM inference (vLLM / SGLang / Mooncake). Compute per-token and per-block KV memory from model shapes, how many cache blocks fit in GPU memory, max concurrent sequences, and the effect of block_size, dtype and tensor parallelism on cache capacity.
---

# KV Cache Memory Planning

## Overview

Serving systems store the attention keys and values of every processed token so later tokens do not recompute them.
That KV cache is split into fixed-size blocks of `block_size` tokens (PagedAttention). This skill answers capacity
questions: how much memory one token or one block needs, and how many blocks a GPU can hold.

## Bytes per token

```
kv_bytes_per_token = 2 (K and V) * num_layers * num_kv_heads * head_dim * dtype_bytes
```

- `num_kv_heads` is the number of key/value heads, which is smaller than the query heads under GQA/MQA.
- `dtype_bytes`: 2 for fp16/bf16, 1 for fp8.

Example: Llama-3-8B has 32 layers, 8 KV heads and head_dim 128. In bf16:
`2 * 32 * 8 * 128 * 2 = 131,072` bytes, i.e. 128 KiB per token.

## Bytes per block and number of blocks

```python
def kv_blocks(gpu_mem_gb, weights_gb, util=0.9, block_size=16, bytes_per_token=131072, tp=1):
    free = (gpu_mem_gb * util - weights_gb / tp) * 1024**3
    per_block = block_size * bytes_per_token / tp   # KV heads are sharded across TP ranks
    return int(free // per_block)
```

vLLM reports this number at startup as "# GPU blocks".

## Max concurrent sequences

```
max_seqs ≈ num_blocks * block_size / avg_context_tokens
```

Long shared system prompts reduce real memory use when prefix sharing is enabled, because shared blocks are stored once.

## Choosing block_size

| block_size | Effect |
|------------|--------|
| Small (16) | Less internal fragmentation in the last block, more block-table overhead |
| Large (512) | Fewer blocks to track, more wasted tokens in partially filled blocks |

Expected waste per sequence is about half a block.

## Tips
- Account for activation memory and CUDA graphs: `gpu_memory_utilization` of 0.85–0.92 is typical.
- fp8 KV halves cache memory at a small accuracy cost.
- Report capacity in both blocks and tokens to avoid confusion.
