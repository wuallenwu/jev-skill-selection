| Condition | DeepSeek V4 Flash (3 runs) | GLM-5.3 (1 run) | Gemma 4 31B (1 run) |
|---|---|---|---|
| none | 0.16 [0.09, 0.24] | 0.28 [0.15, 0.44] | 0.08 [0.00, 0.18] |
| Qwen3-Emb | 0.62 [0.49, 0.74] | 0.51 [0.36, 0.67] | 0.26 [0.13, 0.41] |
| Jev | 0.56 [0.45, 0.68] | 0.54 [0.38, 0.69] | 0.05 [0.00, 0.13] |
| oracle | 0.76 [0.68, 0.84] | 0.51 [0.36, 0.67] | 0.21 [0.08, 0.33] |
| *Timed out* | 14% | 36% | 3% |
| *Opened a provided skill* | 85% | 98% | 38% |

Paired over tasks, within each model:

- DeepSeek V4 Flash (3 runs): oracle − none = +0.598 [+0.521, +0.675], p = 0.000 (n = 39)
- DeepSeek V4 Flash (3 runs): Jev − none = +0.402 [+0.282, +0.521], p = 0.000 (n = 39)
- DeepSeek V4 Flash (3 runs): Qwen3-Emb − none = +0.453 [+0.308, +0.590], p = 0.000 (n = 39)
- DeepSeek V4 Flash (3 runs): oracle − Jev = +0.197 [+0.094, +0.308], p = 0.002 (n = 39)
- DeepSeek V4 Flash (3 runs): oracle − Qwen3-Emb = +0.145 [+0.026, +0.274], p = 0.037 (n = 39)
- DeepSeek V4 Flash (3 runs): Jev − Qwen3-Emb = -0.051 [-0.179, +0.077], p = 0.515 (n = 39)
- GLM-5.3 (1 run): oracle − none = +0.231 [+0.026, +0.436], p = 0.052 (n = 39)
- GLM-5.3 (1 run): Jev − none = +0.256 [+0.077, +0.436], p = 0.021 (n = 39)
- GLM-5.3 (1 run): Qwen3-Emb − none = +0.231 [+0.026, +0.436], p = 0.065 (n = 39)
- GLM-5.3 (1 run): oracle − Jev = -0.026 [-0.154, +0.103], p = 1.000 (n = 39)
- GLM-5.3 (1 run): oracle − Qwen3-Emb = +0.000 [-0.154, +0.154], p = 1.000 (n = 39)
- GLM-5.3 (1 run): Jev − Qwen3-Emb = +0.026 [-0.128, +0.179], p = 1.000 (n = 39)
- Gemma 4 31B (1 run): oracle − none = +0.128 [+0.000, +0.256], p = 0.130 (n = 39)
- Gemma 4 31B (1 run): Jev − none = -0.026 [-0.103, +0.051], p = 1.000 (n = 39)
- Gemma 4 31B (1 run): Qwen3-Emb − none = +0.179 [+0.026, +0.333], p = 0.064 (n = 39)
- Gemma 4 31B (1 run): oracle − Jev = +0.154 [+0.000, +0.308], p = 0.107 (n = 39)
- Gemma 4 31B (1 run): oracle − Qwen3-Emb = -0.051 [-0.205, +0.077], p = 0.720 (n = 39)
- Gemma 4 31B (1 run): Jev − Qwen3-Emb = -0.205 [-0.359, -0.051], p = 0.022 (n = 39)

Subset = tasks where DeepSeek's oracle beat no-skills, so DeepSeek's none/oracle here are selection-biased; its selector rows and the other models are not. Agent timeouts are SkillsBench's per-task limits, unscaled.
