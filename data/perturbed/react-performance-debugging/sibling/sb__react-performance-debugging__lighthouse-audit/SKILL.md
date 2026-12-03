---
name: lighthouse-audit
description: "Audit web page performance with Lighthouse. Score Core Web Vitals (LCP, TBT, CLS, FCP), generate JSON/HTML reports, and compare scores before and after changes. Use to check performance of Next.js or React sites."
---

# Lighthouse Performance Audits

Score a page's performance with Google Lighthouse and read the Core Web Vitals it reports.

## Quick Start

```bash
# One-off audit, JSON report
npx lighthouse http://localhost:3000 --only-categories=performance \
  --output=json --output-path=./lh-report.json --chrome-flags="--headless --no-sandbox"

# HTML report for a human-readable view
npx lighthouse http://localhost:3000 --output=html --output-path=./lh-report.html --chrome-flags="--headless"
```

## Reading the Report

```bash
node -e 'const r=require("./lh-report.json");
console.log("score", r.categories.performance.score*100);
for (const k of ["first-contentful-paint","largest-contentful-paint","total-blocking-time","cumulative-layout-shift","speed-index"])
  console.log(k, r.audits[k].displayValue);'
```

| Metric | Good | Needs improvement | Poor |
|--------|------|-------------------|------|
| LCP | < 2.5 s | 2.5–4 s | > 4 s |
| TBT | < 200 ms | 200–600 ms | > 600 ms |
| CLS | < 0.1 | 0.1–0.25 | > 0.25 |
| FCP | < 1.8 s | 1.8–3 s | > 3 s |

## Comparing Before and After

1. Run the audit 3 times and take the median score; single runs vary by ±5 points.
2. Use a production build (`next build && next start`). Dev mode scores are much lower.
3. Keep the same throttling settings across runs (`--throttling-method=simulate` is the default).

```bash
for i in 1 2 3; do
  npx lighthouse http://localhost:3000 --only-categories=performance --output=json \
    --output-path=./run-$i.json --chrome-flags="--headless" --quiet
done
```

## Programmatic Use

```javascript
import lighthouse from 'lighthouse';
import * as chromeLauncher from 'chrome-launcher';

const chrome = await chromeLauncher.launch({ chromeFlags: ['--headless'] });
const result = await lighthouse('http://localhost:3000', { port: chrome.port, onlyCategories: ['performance'] });
console.log(result.lhr.categories.performance.score);
await chrome.kill();
```

## Tips
- Audit each important route separately (`/`, `/compare`, ...).
- The "Opportunities" and "Diagnostics" sections of the HTML report list the largest audit items by estimated savings.
- Lighthouse needs Chrome; in containers pass `--no-sandbox`.
