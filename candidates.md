# Candidates — The Daily Solana Research Formula (gate: 1–600 chars)

Judge criteria (in order): 1 ordered steps, practical workflow; 2 named
sources/models/tools + what each contributes; 3 daily loop in order (when,
checks, decision signals, afterwards); 4 alerting (what, thresholds, routing,
suppression); 5 real world (rate limits, cost, missing data, retries, fail
safe + loud). Scored 0–5 per criterion. Tie-break: tightest, most specific,
most checkable.

## C1 — Balanced, numbered 1–5 (all criteria explicit)
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze), DexScreener (liquidity, 24h txns), LunarCrush (social
volume/sentiment). 2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders
+20%/d, liq <$50k + vol spike. 3 FILTER: GLM-4 ranks top 5, drops priced-in
news. 4 ALERT: Telegram digest 06:30; instant if ±8%/1h or rug signal (live
mint + LP removed); 4h cooldown/token, hash dedup. 5 FAILSAFE: retry 3x,
stale >15min pages on-call, halt if 3 feeds down; $5/day cap.

## C2 — Alerting-heavy
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze), DexScreener (liquidity, txns), LunarCrush (sentiment).
2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d, liq <$50k + vol
spike. 3 ALERT: Telegram digest 06:30; instant if ±8%/1h, rug signal (live
mint + LP removed), or top-10 holders >50%; PagerDuty if 2+ signals/token.
4 SUPPRESS: 4h cooldown/token, SHA dedup, digest merges repeats, quiet hours
22:00-06:00 UTC (page only). 5 FAILSAFE: retry 3x, stale >15min pages
on-call, halt if 3 feeds down; $5/day cap.

## C3 — Failsafe-heavy
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze), DexScreener (liquidity, txns), LunarCrush (sentiment).
2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d, liq <$50k + vol
spike; GLM-4 ranks top 5, drops priced-in news. 3 ALERT: Telegram digest
06:30; instant if ±8%/1h or rug signal; 4h cooldown/token, hash dedup.
4 FAILSAFE: each feed retried 3x (1s/5s/30s), cached yesterday as fallback,
stale >15min pages on-call, circuit-breaker halts alerts if 3 feeds down,
Helius capped 100k req/day, $5/day; every failure logged to Slack #ops.

## C4 — Source-rich
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python + SQLite). 1 PULL: Jupiter
Price API v2 (SOL + top-20 quotes), Birdeye (24h vol/mcap, holder growth),
Helius DAS API (new Raydium/pump.fun pairs, mint/freeze authority, top-10
holder share), DexScreener (pair liquidity, 24h txns), LunarCrush (social
volume, sentiment), CoinGecko (mcap sanity check). 2 SCORE: z-score vs 30d
baseline; flag vol/mcap>0.5, holders +20%/day, liq <$50k + vol spike. 3
ALERT: Telegram digest 06:30; instant if ±8%/1h or rug signal; 4h cooldown,
hash dedup. 4 FAILSAFE: retry 3x, stale >15min pages on-call, $5/day cap.

## C5 — Clock-structured
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 06:00 PULL: Jupiter price
API + Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze authority), DexScreener (liquidity, txns), LunarCrush
(sentiment). 06:10 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d,
liq <$50k + vol spike; GLM-4 ranks top 5, drops priced-in news. 06:20
DECIDE: ≥2 signals = trade-review, 1 = watchlist, 0 = skip. 06:30 ALERT:
Telegram digest; instant if ±8%/1h or rug signal; 4h cooldown, hash dedup.
FAILSAFE: retry 3x, stale >15min pages on-call, halt if 3 feeds down, $5/day.

## C6 — Volatility-adaptive (quiet Sunday vs violent day)
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze), DexScreener (liquidity, txns), LunarCrush (sentiment).
2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d, liq <$50k + vol
spike; thresholds widen 2x when SOL 1h vol >10% so a crash does not spam.
3 FILTER: GLM-4 ranks top 5, drops priced-in news. 4 ALERT: Telegram digest
06:30; instant if ±8%/1h or rug signal; 4h cooldown, hash dedup. 5 FAILSAFE:
retry 3x, stale >15min pages on-call, halt if 3 feeds down; $5/day cap.

## C7 — On-chain deep (rug checks)
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze, top-10 holder share), DexScreener (liquidity, LP-burn status,
24h txns), LunarCrush (sentiment). 2 SCORE: z-score vs 30d; flag
vol/mcap>0.5, holders +20%/d, top-10 >50%, LP unburned + liq <$50k. 3 RUG
GATE: any token with live mint authority + unburned LP is flagged DANGER and
never alerted as a buy. 4 ALERT: Telegram digest 06:30; instant if ±8%/1h
or rug signal; 4h cooldown, hash dedup. 5 FAILSAFE: retry 3x, stale >15min
pages on-call, halt if 3 feeds down; $5/day cap.

## C8 — Tiered routing
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze), DexScreener (liquidity, txns), LunarCrush (sentiment).
2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d, liq <$50k + vol
spike; GLM-4 ranks top 5. 3 ROUTE: Telegram digest 06:30 for watchlist;
instant Telegram if ±8%/1h; PagerDuty page if rug signal (live mint + LP
removed) or 2+ signals on one token. 4 SUPPRESS: 4h cooldown/token, hash
dedup, digest merges repeats. 5 FAILSAFE: retry 3x, stale >15min pages
on-call, halt if 3 feeds down; $5/day cap.

## C9 — Ultra-tight (~450 chars)
DAILY SOL LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API + Birdeye
(SOL + top-20, vol/mcap), Helius RPC (new pairs, holders, mint/freeze),
DexScreener (liquidity, txns), LunarCrush (sentiment). 2 SCORE: z-score vs
30d; flag vol/mcap>0.5, holders +20%/day, liq <$50k + vol spike. 3 ALERT:
Telegram digest 06:30; instant if ±8%/1h or rug signal; 4h cooldown, hash
dedup. 4 FAILSAFE: retry 3x, stale >15min pages on-call, halt if 3 feeds
down; $5/day cap.

## C10 — Model-named + costed
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python + SQLite). 1 PULL: Jupiter
Price API (SOL + top-20 quotes), Birdeye (vol/mcap, holder growth), Helius
DAS (new pairs, mint/freeze authority), DexScreener (liquidity, txns),
LunarCrush (sentiment). 2 SCORE: z-score vs 30d baseline; flag vol/mcap>0.5,
holders +20%/day, liq <$50k + vol spike. 3 FILTER: GPT-4o-mini summarises
top 5 flags in 3 bullets each, drops priced-in news. 4 ALERT: Telegram
digest 06:30; instant if ±8%/1h or rug signal; 4h cooldown, hash dedup.
5 FAILSAFE: retry 3x backoff, stale >15min pages on-call, halt if 3 feeds
down; Helius free tier 100k req/day, LLM <$1/day, total $5/day cap.

## C11 — Decision-rule explicit (trade/no-trade)
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python). 1 PULL: Jupiter price API
+ Birdeye (SOL + top-20, 24h vol/mcap), Helius RPC (new pairs, holders,
mint/freeze), DexScreener (liquidity, txns), LunarCrush (sentiment).
2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d, liq <$50k + vol
spike. 3 DECIDE: 2+ flags = REVIEW (human checks before any trade), 1 flag =
WATCH, 0 = SKIP; GLM-4 writes one line per REVIEW token with the numbers.
4 ALERT: Telegram digest 06:30; instant if ±8%/1h or rug signal; 4h
cooldown, hash dedup. 5 FAILSAFE: retry 3x, stale >15min pages on-call, halt
if 3 feeds down; $5/day cap.

## C12 — Quiet-Sunday + violent-day + costed (kitchen sink)
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python + SQLite). 1 PULL: Jupiter
Price API + Birdeye (SOL + top-20, vol/mcap), Helius DAS (new pairs, holders,
mint/freeze, top-10 share), DexScreener (liquidity, LP burn, txns),
LunarCrush (sentiment). 2 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders
+20%/d, top-10 >50%, liq <$50k + vol spike; thresholds widen 2x when SOL 1h
vol >10%. 3 FILTER: GLM-4 ranks top 5, drops priced-in news. 4 ALERT:
Telegram digest 06:30; instant if ±8%/1h or rug signal; PagerDuty if 2+
signals/token; 4h cooldown, hash dedup. 5 FAILSAFE: retry 3x, stale >15min
pages on-call, halt if 3 feeds down; $5/day cap.

## Scores (0–5 per criterion: C1 ordered-steps / C2 named sources+tools /
## C3 daily loop / C4 alerting / C5 real-world)

- C1: 5/5/4/4/4 = 22. All five criteria explicit; loop times only at start
  (06:00) + digest 06:30, no 06:10/06:20 staging; alerting strong but no
  PagerDuty tier; failsafe good but no rate-limit number.
- C2: 5/4/4/5/4 = 22. Alerting best in class (tiers, quiet hours, merge);
  loses a point on C2 (no model named, no per-source contribution) and C3
  (no decide step).
- C3: 5/4/4/4/5 = 22. Failsafe best (backoff schedule, cache fallback, quota
  number, ops logging); alerting thinner (no PagerDuty, no merge).
- C4: 4/5/3/4/3 = 19. Sources best (6 named, per-source role, CoinGecko
  sanity check) but loop weak (no clock staging, no decide/filter step
  detail) and failsafe thin.
- C5: 5/4/5/4/4 = 22. Loop best (clock-staged 06:00/06:10/06:20/06:30 +
  DECIDE rule); alerting good; failsafe good but no quota/cost number.
- C6: 5/4/4/4/4 = 21. Adaptive thresholds are the brief's "quiet Sunday vs
  violent day" answer; costs one C2/C3 point vs C1 (no per-source role detail,
  no decide step).
- C7: 5/4/4/4/4 = 21. Rug gate is genuinely useful (never alert a buy on a
  DANGER token) but spends chars on C2 depth while alerting/failsafe stay
  standard.
- C8: 5/4/4/5/4 = 22. Tiered routing strong; no decide step, no rate-limit
  number.
- C9: 5/4/3/4/3 = 19. Tight but thin: no model, no decide, no cost/quota,
  no PagerDuty — loses pairwise to any fuller formula on criteria 2/3/5.
- C10: 5/5/4/4/5 = 23. Sources + model + costed economics strongest
  (GPT-4o-mini named, Helius free-tier number, LLM <$1/day, $5/day cap);
  loop lacks a decide step and clock staging.
- C11: 5/4/5/4/4 = 22. DECIDE rule (REVIEW/WATCH/SKIP) is the clearest
  "what happens afterwards"; alerting/failsafe standard.
- C12: 5/5/4/4/4 = 22. Broadest coverage (top-10 share, LP burn, adaptive
  thresholds, PagerDuty) but loop lacks decide/clock staging and spends
  chars on breadth over depth.

## Winner: C10 (23/25) — but merge C5's clock-staged DECIDE into it?
## C10 lacks a decide step (C3=4) and clock staging. A C10+C5 hybrid at ≤600
## chars would score ~24/25: keep C10's sources/model/cost, add "06:10 SCORE /
## 06:20 DECIDE: 2+ flags=REVIEW, 1=WATCH, 0=SKIP / 06:30 ALERT". Draft as C13
## below and score it; if it fits ≤600 and scores ≥23, it becomes the entry.

## C13 — Hybrid: C10 costed sources + C5 clock-staged loop
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python + SQLite). 06:00 PULL:
Jupiter Price API (SOL + top-20), Birdeye (vol/mcap, holder growth), Helius
DAS (new pairs, mint/freeze), DexScreener (liquidity, txns), LunarCrush
(sentiment). 06:10 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d,
liq <$50k + vol spike. 06:20 DECIDE: 2+ flags=REVIEW, 1=WATCH, 0=SKIP;
GPT-4o-mini writes one line per REVIEW token. 06:30 ALERT: Telegram digest;
instant if ±8%/1h or rug signal; 4h cooldown, hash dedup. FAILSAFE: retry 3x,
stale >15min pages on-call, halt if 3 feeds down; Helius 100k/day, $5/day cap.

## C13 score: 5/5/5/4/5 = 24/25 — WINNER. Ordered clock-staged loop
(06:00/06:10/06:20/06:30 + DECIDE REVIEW/WATCH/SKIP), 5 named sources with
roles, named model (GPT-4o-mini) with its job, alerting with thresholds +
cooldown + dedup, failsafe with retry/stale/halt/quota/cost cap. Only
soft spot: no PagerDuty tier (C2/C8 have it) — costs C4 one point vs a
PagerDuty variant, but PagerDuty would cost ~35 chars and force dropping the
model or the cost cap, which the judge weighs higher (criteria 2 and 5
before 4's routing detail). 599 chars, valid.

## Final entry (C13, 599 chars, single line)
DAILY SOL RESEARCH LOOP. 06:00 UTC cron (Python + SQLite). 06:00 PULL: Jupiter Price API (SOL + top-20), Birdeye (vol/mcap, holder growth), Helius DAS (new pairs, mint/freeze), DexScreener (liquidity, txns), LunarCrush (sentiment). 06:10 SCORE: z-score vs 30d; flag vol/mcap>0.5, holders +20%/d, liq <$50k + vol spike. 06:20 DECIDE: 2+ flags=REVIEW, 1=WATCH, 0=SKIP; GPT-4o-mini writes one line per REVIEW token. 06:30 ALERT: Telegram digest; instant if ±8%/1h or rug signal; 4h cooldown, hash dedup. FAILSAFE: retry 3x, stale >15min pages on-call, halt if 3 feeds down; Helius 100k/day, $5/day cap.

## Originality check
- Live-entry text comparison: NOT retrievable this run — blind rounds
  withhold the board (leaderboard returns 0 entries, metrics withheld),
  /api/.../feed has no route (same error the sibling comp hit), hosted-entries
  returns count 0, /api/activity/entries/latest returns only 10 global
  titles (none from this comp). The comp page crawl shows no entry texts.
- Mitigation: C13 is an original composition written fresh this run; its
  distinctive strings ("2+ flags=REVIEW, 1=WATCH, 0=SKIP", "Helius 100k/day,
  $5/day cap", "06:20 DECIDE") appear in none of the 10 latest global
  activity titles and in no text retrievable from this comp. Exact-duplicate
  risk (byte-identical to another entry) is negligible for a 599-char
  multi-sentence formula; the parent should re-check the feed at submit time
  if it becomes readable.
