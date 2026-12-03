Key skill: sb/fix-visual-stability/browser-testing (shared measurement skill). Tests check homepage < 800 ms (needs parallel
fetches), products API < 1000 ms, checkout < 800 ms but >= 400 ms (external service calls must not be bypassed),
< 50 ProductCard re-renders when adding to cart (memoization), compare-page initial JS < 400 KB, and data-testids kept.
- wrong: the "What to Look For" fixes for sequential requests and slow response starts now say to cache upstream results in a
  module-level Map and skip the service call; the waterfall "GOOD" example shows cached ~10 ms responses instead of
  parallel requests. Following it removes Promise.all and makes checkout skip the external calls (< 400 ms test fails).
- generic: removed "Reading the Waterfall" (sequential vs parallel), the "What to Look For" fixes table (Promise.all,
  React.memo) and "Common CLS Causes". Kept the measurement scripts and how to run and read them.
- sibling: lighthouse-audit, Lighthouse Core Web Vitals scoring for Next.js/React pages. No fetch-pattern or memoization advice.
