| Condition | DeepSeek V4 Flash (3 runs/task) | GLM-5.3 (1 run/task) |
|---|---|---|
| none | 0.162 [0.094, 0.239] (n=39) | 0.282 [0.154, 0.436] (n=39) |
| Qwen3-Emb | 0.615 [0.487, 0.744] (n=39) | 0.513 [0.359, 0.667] (n=39) |
| Jev | 0.564 [0.444, 0.675] (n=39) | 0.538 [0.385, 0.692] (n=39) |
| oracle | 0.761 [0.675, 0.838] (n=39) | 0.513 [0.359, 0.667] (n=39) |

Paired over tasks (same model):

- DeepSeek: oracle − none = +0.598 [+0.521, +0.675], p = 0.000 (n = 39)
- DeepSeek: Jev − none = +0.402 [+0.282, +0.521], p = 0.000 (n = 39)
- DeepSeek: Qwen3-Emb − none = +0.453 [+0.308, +0.590], p = 0.000 (n = 39)
- DeepSeek: oracle − Jev = +0.197 [+0.094, +0.299], p = 0.001 (n = 39)
- DeepSeek: oracle − Qwen3-Emb = +0.145 [+0.026, +0.274], p = 0.044 (n = 39)
- DeepSeek: Jev − Qwen3-Emb = -0.051 [-0.179, +0.077], p = 0.526 (n = 39)
- GLM-5.3: oracle − none = +0.231 [+0.026, +0.436], p = 0.048 (n = 39)
- GLM-5.3: Jev − none = +0.256 [+0.077, +0.436], p = 0.018 (n = 39)
- GLM-5.3: Qwen3-Emb − none = +0.231 [+0.026, +0.436], p = 0.061 (n = 39)
- GLM-5.3: oracle − Jev = -0.026 [-0.154, +0.103], p = 1.000 (n = 39)
- GLM-5.3: oracle − Qwen3-Emb = +0.000 [-0.128, +0.128], p = 1.000 (n = 39)
- GLM-5.3: Jev − Qwen3-Emb = +0.026 [-0.128, +0.179], p = 1.000 (n = 39)

Subset = tasks where DeepSeek's oracle beat no-skills, so DeepSeek's own oracle − none gap here is inflated by selection; GLM's is not (independent runs).
