# Build plan (written 2026-12-27, before any run)

Owner decisions: (1) I build the data snapshot; the owner hands the same folder to the other competitor.
(2) Public dashboard on GitHub Pages, updated daily by GitHub Actions.

## Layout
```
run.py               one command: python run.py all | snapshot | engine | test | report | site | update
config.yaml          every parameter below (frozen at delivery, SHA-256 of engine files in docs/FREEZE.json)
ewc/                 engine package: data, pivots, patterns, counter, signals, sealedlog, engine
tools/               build_snapshot.py, update_store.py
tests/               test_repaint.py (cut points +5/+10/+50/+100), test_rules.py (independent rule audit)
report/              make_report.py -> docs/RESULTS.md + results.json
site/                static dashboard (GitHub Pages) + data/*.json
pine/                elliott_w3.pine, pine_mirror.py (Python twin of the Pine logic), match check
snapshot/            parquet per frame + universe.csv + manifest.json (SHA-256 per file)
log/events.jsonl     sealed hash-chained event log (append-only)
```

## Data (snapshot)
- Universe: SPY QQQ DIA IWM + 50 largest S&P 500 companies by market cap on 2022-12-30 (last close before 2023-01-01).
  Pool = current S&P 500 list (Wikipedia, with GICS sector). Cap = shares outstanding nearest 2022-12-30 x raw close.
  One line per company (GOOGL kept, GOOG dropped; BRK-B). Sector = GICS sector; ETFs = "ETF".
- Source yfinance. Prices: split-adjusted OHLC, NOT dividend-adjusted (auto_adjust=False, Close not Adj Close).
- Daily from 2015-01-01. Weekly built from daily (week ending Friday), completed weeks only.
- Hourly: regular hours only (prepost=False), all that yfinance serves (~730 days). 15m: regular hours, ~60 days (bonus).
- Store is append-only: daily updates add only bars newer than the last stored bar; stored bars never change.

## Engine (per symbol, per frame, bar by bar, point-in-time)
- ATR(14) Wilder, causal. Pivots: zigzag on high/low, a reversal is confirmed on the CLOSE of the bar that ends
  >= k x ATR away from the running extreme. Pivot = the extreme bar; known only from the confirmation bar.
  k (degree level): W 2.5, D 3.0, H 3.0, 15m 3.0. Fine level for sub-wave counting: k/2.
- Degrees: W = Primary (circled 1-5, A-C), D = Intermediate ((1)-(5), (A)-(C)), H = Minor (1-5, A-C), 15m = Minute (i-v, a-c).
  One degree per frame; lower frame is checked for nesting inside the higher frame's current wave (matrix + conflict flag).
- Patterns: impulse, leading/ending diagonal (contracting/expanding), zigzag, flat (regular/expanded/running),
  triangle ABCDE (contracting/expanding), combination WXY and WXYXZ, truncated fifth.
- Strict rules (a candidate breaking one is never produced): w2 not beyond w1 start; w3 not the shortest of 1/3/5;
  w4 not into w1 territory except diagonals; impulse = 5 legs; corrections per allowed patterns; degree discipline.
- Wave endpoints are chosen from degree pivots; each endpoint is the extreme of the legs on both sides (DFS with pruning).
  Window: last 14 pivots (W 16). Ratios on log prices for W, linear for D/H/15m.
- Score (guidelines only): Fibonacci (w2 50-78.6, w3 1.618/2.618, w4 38.2-50, w5 = w1 or 0.618 x (0->3); B, C ratios),
  alternation (w2 vs w4 depth/time), time proportion (w3 >= 0.382 x w1 time), momentum (w3 strongest; divergence at 5),
  sub-wave structure (motive legs 1/5 fine swings, corrective legs 3), simplicity prior
  (impulse 1.0, zigzag .9, flat .8, diagonal .6, triangle .6, WXY .5, truncated .4, WXYXZ .3),
  continuity bonus +0.15 for candidates that keep the previous best count's points (lesson C7: no restart at every pivot).
- Top 3 counts with confidence 0-100 (softmax of scores, T=0.1) and an invalidation level each.
- Clear = a valid best count with confidence >= 40. Unclear = no valid count or confidence < 40. Broken = just invalidated.
- States: Candidate (in-progress wave, may update), Confirmed (wave k end is fixed once wave k+1's end pivot is confirmed;
  written once, never changed), Invalidated (count broken; kept, never deleted or renumbered).
- Completion: impulse complete when price crosses the w4 end; zigzag/flat complete when price crosses the B end.
  The next count anchors at the completed pattern's end.

## Wave-3 signal (the only numeric definition)
- Setup: best count = impulse (or leading diagonal) with waves 1 and 2 labelled and the w2 end pivot confirmed.
- Confirmation (up): first close above the w1 end after that (down: mirror). Entry = next bar's open.
- Stop = invalidation = w2 end. T1 = w2 end + 1.000 x w1 length; T2 = w2 end + 1.618 x w1 length (signed).
- Exit at T1 or stop. Same bar touches both = loss. Gap through the stop = filled at that open.
  Entry open already beyond T1 or stop = signal void (logged, not traded).
- One signal per (symbol, frame, degree, direction, wave-1 start pivot). Long and short reported separately.
- Metrics: mean R, T1 hit rate, max drawdown of cumulative R (ordered by exit time); count of signals.
  Windows: D/W from 2023-01-01, H from 2025-01-01 (or first bar), 15m whole snapshot.

## Sealed log
One JSON line per event: symbol, frame, bar_time, count, issue_time, entry, stop, t1, t2, invalidation, status,
reason, seq, prev_hash, hash = SHA-256(prev_hash + canonical JSON of the row). Order: issue_time, symbol, frame, seq.
Daily update recomputes from the start and REFUSES to publish unless the old log is an exact prefix of the new one.

## Model plan
Planning, snapshot, engine, tests, Pine: Opus (critical: correctness, no look-ahead).
Dashboard HTML/JS: Sonnet sub-agent from a written data contract (mechanical); one review by me.
Usage (% of plan windows from get_usage) recorded before/after each phase in docs/cost/.

## Addendum A (2026-12-27 13:25 UTC, after the start message, before any engine run)
- Start of work: 2026-12-27 13:22:29 UTC (16:22:29 Riyadh). Snapshot zip SHA-256 9043f4ce...270a0 verified; all 5 file hashes match.
- Written before the start signal (disclosed): this plan, config.yaml, ewc/pivots.py, ewc/counting.py (never run), snapshot builder.
- Weekly: labels + repaint only; its wave-3 signals are produced but NOT counted in the metrics.
- Minimums per frame: daily coverage >= 60% clear, hourly >= 50%; >= 20 wave-3 signals on daily and on hourly.
- Strict continuity (replaces the +0.15 continuity bonus): the primary count changes only by
  (a) moving its last, still-candidate point to a more extreme pivot, (b) adding the next point, or
  (c) an announced event: invalidation (price trades beyond the count's invalidation level) or pattern completion.
  Points before the last are Confirmed and never change.
- Top-down consistency: frames run in order W -> D -> H -> 15m. At each bar the lower frame reads the higher frame's
  state as of the higher frame's last COMPLETED bar (no peeking). Candidate counts whose net direction (leg-1 direction;
  triangles neutral) matches the higher frame's running leg direction get +0.10 in selection. Disagreement = "conflict"
  flag shown in the dashboard.

## Addendum B (2026-12-27, after the first SPY test run, before any metrics were computed)
Defect seen: SPY daily count held "in (3)" from 2016 to 2026 because the held count's renormalised score beat every
extension (a tiny 2016 wave 1 gives extreme ratios). Fix (general rule, no symbol-specific setting):
at a new degree pivot the primary count takes the extension with the MOST points whose newly completed legs pass
proportion gates; ties broken by score. Gates: corrective leg (2, 4, B, X, D) size >= 0.236 x the leg before it;
leg 3 / C / Y duration >= 0.382 x leg 1 duration; leg 5 / E / Z duration >= 0.2 x leg 3 duration.
Thresholds 40 (clear) and all others unchanged.

## Addendum C (2026-12-27, after test runs on SPY/AAPL/NVDA; disclosed: those runs printed signal outcomes for these 3 symbols)
Two labelling defects, fixed by general rules; signal definition untouched.
1. A complete pattern waited for years (AAPL daily: wave 5 from 2020 to 2026, because completion needed price back at
   the start of the last leg, 103). Completion is now ALSO confirmed when a degree pivot after the last point is
   confirmed and the counter-move reaches >= 0.382 x the last leg.
2. Score bias toward short counts: parts that cannot be judged yet were dropped (renormalised), so a 1-leg count
   outscored complete five-wave counts. Unjudged parts now count as 0.5 (neutral); weights unchanged.

## Addendum D (2026-12-27 between 13:29 and 13:34 UTC, from log file times; an earlier draft said ~14:30 in error) — judge's ruling + integrity record
Judge's ruling (applies to both): "clear" = the engine produced a valid primary count (did not declare "no valid count").
Confidence and alternatives stay for display only; coverage is computed by the judge from the sealed log.
INTEGRITY RECORD (my own earlier definition, tried before the ruling): clear = valid count with confidence >= 40.
Full run 1 gave coverage weekly 19%, daily 9%, hourly 9%, m15 19% (valid count existed for 100% on every frame).
Spec-mandated change written before run 2: top-down consistency becomes a hard preference — in every selection,
counts whose net direction matches the higher frame's running leg come first (then points, then score); and when the
higher frame's running direction changes and the current count conflicts with it, the lower frame re-chooses among
consistent counts (logged as COUNT_UPDATE "higher-degree wave turned"). Run-1 conflicts: daily 24/54, hourly 24/54, m15 14/54.

## Addendum E (2026-12-27, after the independent rule audit of run 2 found 3 of 11,003 counts flagged; all m15)
Cause 1 (2 cases): float noise in source prices (980.3200073 vs 980.3199768, both 980.32 at the source). The engine's
strict rules saw them as different; the count string printed 2 decimals so the audit saw them equal.
Fix: OHLC rounded to 4 decimals at load (removes noise, keeps split-adjusted precision); counts print 4 decimals.
Cause 2 (PFE m15): a bar that sets a new extreme and closes k x ATR away confirms a pivot on that same bar; the next
extreme search then started on that same bar, so a high and a low could share one bar (order inside the bar unknown).
Fix: after such a pivot the next extreme search starts on the following bar. Run-2 log kept: log/events_run2_superseded.jsonl.

## Addendum F (2026-12-27, display only) — alternatives that are already complete show no invalidation level in the
log text ("inval None"); open setups/trades exposed for the dashboard. Counts and signals unchanged (checked against run 3).
Run-3 log kept: log/events_run3_superseded.jsonl.

## Addendum G (2026-12-27, found while checking the dashboard) — expanding triangles: the engine never enforced an
invalidation level for them (by design, see Addendum A), but the level was still displayed and written in the log.
Now none is shown, written or enforced (one place in the code). Run-4 log kept: log/events_run4_superseded.jsonl.

---

## Addendum H — final round fixes (2026-12-27, after the judge's verified findings)
Ordered by the judge (final-round prompt). Same frozen snapshot only; no new data. Each change below was made, then run 6 was produced from scratch.

1. **Confirmed labels never change silently** (`ewc/engine.py`). The engine keeps the labels of confirmed waves since the last explicit
   `COUNT_INVALIDATED` / `PATTERN_COMPLETE`. If a new primary would give one of those points a different label (higher-degree re-choose,
   or a same-family extension such as A-B-C → W-X-Y), it first writes `COUNT_INVALIDATED` with the reason
   «count replaced (…): confirmed wave X at T becomes Y». Counting itself is unchanged (same WAVE_CONFIRMED / COUNT_UPDATE rows).
   Run-5 log: 124 relabels had no event between them (of 2,721 points that carry two labels; the rest followed an explicit event). Run 6: 0.
   New test `relabel_check` in `tests/test_repaint.py`.
2. **Engine and Pine share the same levels** (`ewc/engine.py`). A wave-3 setup is created only on the bar where wave 2 is confirmed as a
   pivot, only when waves 0-1-2 are the last three confirmed pivots, with 0.236 ≤ retracement < 1, and a newer valid 0-1-2 of the same
   direction replaces an unconfirmed setup — the Pine edition's rules exactly. Result: every engine signal is a Pine signal on the same
   bar, same side, same stop/T1/T2, same outcome and R (100% daily and hourly, `pine/pine_mirror.py` → `out/pine_match.json`). Before:
   82% same bar/side, ~75% full match; the ADBE hourly 2025-02-10 signal (−2.21R in the engine, +1R in Pine) came from different levels.
   Cost: fewer engine signals (daily 100 → 75, hourly 346 → 252).
3. **Screener state = sealed log** (`site_build/build.py`). The state is copied from the last count row of the sealed log for that
   symbol/frame (with its `log_seq`), never derived from the count's shape; the build stops if any row differs. Before: 55 rows showed
   Confirmed where the log said Candidate (e.g. SPY weekly).
4. **Gap dependence documented every day** (`report/make_report.py`). RESULTS_NUMBERS.md now shows, per frame, the judge's +1R ruling
   and the result without gap hits, with the share of the net that comes from gaps.
5. **Pine drawing cleaned** (`pine/ewc_wave3.pine`, drawing only; trade logic untouched). One label per signal, updated in place
   (✓ T1 / ✗ stop / void); only the last N signals (default 3) and the last N zigzag legs (default 30) stay on the chart; stop/T1 lines
   run from confirmation to the exit bar; compact 5-row panel in the chart's own colours, position selectable, can be hidden; mode-B rows
   only when mode B is used; T2 line off by default.
6. **Cut test widened** (`tests/test_repaint.py`): all 54 symbols, one random cut in the daily, hourly and 15m windows each, reruns at
   +0 and +100 bars, every event of all four frames compared (was 8 symbols × weekly/daily/hourly).

## Addendum I — 2026-12-28 09:46 UTC: Arabic display in Pine (owner's instruction, display only)
**Why:** the owner found the Pine text English-only and the panel at the top right covering the chart.
He told me to go ahead without going back to the judge (2026-12-28, live-window day 1). This addendum records that openly.
1. `pine/ewc_wave3.pine`: input «Language / اللغة» (Arabic by default) for signal labels, outcome tags, Mode B status and the panel;
   bilingual input titles; panel compact by default (one line, bottom left, small text; position: 6 choices; text size: 3 choices);
   the full panel puts the Arabic labels on the right.
2. **Nothing else changed.** Proof: once every `f_t("عربي", "English")` is put back to its English text, the 279 lines from the
   zigzag to the confirmation step are byte-identical to the 4561775b edition. Engine, sealed log (31,849 rows, head a8fb1b22),
   report numbers and the 100% engine/Pine match are unchanged. The panel shows the same values.
3. Re-frozen: fingerprint `897417adacff7fc89decaa68ad17a9b7ea79902382ff4a47da35f53cdcef38b0`. The earlier Pine and FREEZE.json
   are kept outside the repo (…_BACKUP/freeze_4561775b_before_addendumI).
4. **Not checked by me:** TradingView compiling and the Arabic rendering. TradingView is blocked in my browser, so the owner checks it.

## Addendum J — 2026-12-28: Pine drawing redesign and future scenario (owner's instruction, display only)
**Why:** the owner found the Addendum-I drawing too small, short on information and without targets. He asked for the information of a rich
drawing without overlapping boxes, and for future scenarios (where wave 3 may end, and the alternative), attacked before delivery.
1. Signal labels: a triangle under or over the bar with «موجة 3 / W3», outcome added beneath it, the full details (confirmation, entry, stop,
   T1, T2, wave-1 start, wave-2 retracement) in the hover tooltip. Size input: Small / Normal / Large (default Normal).
2. The newest live mode-A setup or trade (if any) is drawn: its 0-1-2 in bold with labels; a dashed scenario (3) = 1.618 × wave 1 (= T2),
   (4) = 38.2% retracement of wave 3, (5) = wave-1 length, prices shown; a red dashed alternative (a close beyond the wave-2 end voids the
   count; the next level is the wave-1 start). Level tags (stop, confirmation when pending, T1, T2) right of the last bar, staggered.
   Timing is capped (wave 3 within 15-80 bars) and marked as a rough guide. These are Fibonacci guides, not signals or probabilities.
3. Panel: two columns, one language per cell (fixes the mixed-text order of Addendum I's one-line panel); summary plus the live levels;
   bottom left by default, 8 positions, 3 text sizes, light backdrop, no frame.
4. **Trade logic untouched.** Proof: with the English text restored and the drawing helpers (f_px, f_tip, f_open, f_close) set aside,
   the 258 trade-state lines equal the 4561775b edition byte for byte; no new line changes a counter, an array of setups/trades or an entry.
   Engine, sealed log (31,849 rows, head a8fb1b22) and all numbers unchanged.
5. Self-attack found and fixed before delivery: field access on a possibly-empty object (explicit checks instead of relying on lazy
   evaluation); a scenario running hundreds of bars off screen (time capped, tags moved next to the last bar); projected prices hidden in
   tooltips (now shown). Left as known limits: no scenario when no setup is live; only the newest of two opposite live setups is drawn;
   no pattern names in mode A (that would be a second count; the engine's count comes through Mode B); not compiled by me (TradingView is
   blocked in my browser).
6. Re-frozen: fingerprint `1f12bf90c61ff9790bac322f5f985ab0dfc6292d2a3a88b8ee67886cec9e006e`; the previous edition and FREEZE.json are
   kept in …_BACKUP/freeze_897417ad_before_addendumJ.

## Addendum K — 2026-12-28: Pine display, ideas taken from a GPT consultation (owner's instruction, display only)
**Source, stated openly:** the owner asked GPT (the opponent) to advise on the Pine display and told me to build its sound ideas into my
script rather than take its file. Taken from GPT's advice: (1) a past label is not edited after its result: the outcome is a new mark on
the exit bar; (2) no duplicated levels: (3) = T2 drawn once, the (4)(5) path removed; (3) an open trade is shown before a newer setup;
(4) the opposite live setup is shown with its own confirm/cancel levels, replacing my «Alt» path, which was not an engine setup;
(5) the panel moves to the indicator's own pane (`overlay = false`, price drawings with `force_overlay = true`), so it covers no candles;
(6) smaller signal markers. **Kept from my side, against GPT's version:** the zigzag, the 0-1-2 labels and the wave-3 end on the chart
(GPT's file drew no waves and no targets). The panel's reading sentence holds no numbers, so Arabic text keeps its order.
**Trade logic untouched.** Proof: with the English text restored, drawing helpers set aside and drawing calls/handles removed, the 252
trade-state lines equal the 4561775b edition; no drawing line changes a counter, a setup/trade array or an entry. Engine, sealed log
(31,849 rows, head a8fb1b22) and all numbers unchanged. GPT's own report showed the Addendum J script running on TradingView (MRNA 1D:
13 signals, 7 / 3 / 3); this edition is not compiled by me (TradingView is blocked in my browser).
Re-frozen: fingerprint `52a7d795466d9b395e1f4904a58bed7c0c87d600e0730947fa21a9b6e2576646`; the previous edition and FREEZE.json are kept in …_BACKUP/freeze_1f12bf90_before_addendumK.

## Addendum L — 2026-12-28: earlier waves and degree in Pine (owner's instruction, display only)
**Why:** the owner saw several wave-3 marks without knowing their degree or the waves before them, and wanted every placement option for
the panel and all the information in one box (he places the pane above his MACD; pane order is a TradingView setting, not code).
1. For every signal still shown, its 0-1-2 is drawn (thin, faded; the live setup bold), each pivot labelled once.
2. Wave numbers use the engine's degree for the timeframe (config.yaml): weekly Primary ①②③, daily Intermediate (1)(2)(3),
   1H Minor 1 2 3, 15m Minute i ii iii; the panel's reading line names the degree; signal marks read «موجة (3)» on daily, etc.
3. Panel: nine positions; a «recent signals» block (up to 5: direction, entry, stop, T1, entry date, result taken from the exit mark).
4. Trade logic untouched: the 252 trade-state lines equal the 4561775b edition; no drawing line changes state. Engine, sealed log
   (31,849 rows, head a8fb1b22) and numbers unchanged. Not compiled by me (TradingView blocked in my browser).
Re-frozen: fingerprint `4702fba580e454b63946d2d239efd9ec8041d2d61ab8d22c12d1603bcbd1e51b`; the K edition is kept in …_BACKUP/freeze_1f12bf90_before_addendumK/ewc_wave3_K_52a7d795.pine.

## Addendum M — 2026-12-28: colour by degree, the higher degree, frame alignment (owner's instruction, display only)
**Why:** the owner could not tell waves apart by degree or colour, found the panel crowded, and could not read whether the higher or
lower frame supports the current one. He asked me to look at how known Elliott analysts and sites draw. What I found: colour marks the
degree, not up/down (TradingView «Elliott Wave Atlas»); Prechter/EWI notation ① / (1) / 1 / i (StockCharts, Chip Anderson 2010); no
single colour standard; the higher frame sets the bias and the lower frame times the entry, and a higher-frame pivot counts only once
its bar has closed (zSph «Wave Degree Timing», «EW Convergence HUD»); Elliott Wave Forecast marks reaction areas as boxes.
1. Waves coloured by degree: Primary purple, Intermediate orange, Minor blue, Minute grey (zigzag, 0-1-2, scenario). Green/red stay for
   signals, stops and targets only.
2. The higher degree on the chart: the same causal zigzag and wave-3 rule (engine k per frame) run on the next frame up through
   `request.security(..., f_ctx()[1], lookahead_on)` = the last fully closed higher bar only; its last swings drawn thick in its colour,
   its live 0-1-2 labelled in its notation, larger.
3. Panel, short by default: rows higher / this / lower frame (degree, swing, wave-3 setup, confirm/cancel, verdict «يعزز ✓» / «يعاكس ✗»
   against this frame's live setup, else its swing); then the live levels with hit rate and mean R; the opposite setup. Reading line
   and recent signals behind «لوحة كاملة». Lower frame via `lookahead_off`.
4. The wave-3 end as a light box between T1 and T2, only right of the last bar.
5. Checks: the frame-context zigzag is line-for-line the main zigzag (55 lines, names mapped); a Python twin on frozen bars reads e.g.
   LLY daily falling vs weekly rising = «يعاكس», META weekly waiting rising at 779.82 / 558.68 like the daily = «يعزز». The context keeps
   one waiting setup and one trade (simplified), is never traded or counted, and is not the engine's full count (that stays in Mode B).
6. Trade logic untouched: the 252 trade-state lines equal the 4561775b edition; no new line changes state. Engine, sealed log
   (31,849 rows, head a8fb1b22) and numbers unchanged. Not compiled by me (TradingView blocked in my browser).
Re-frozen: fingerprint `48d2b554f5fc0a5989d2fd84e6433a336ee27132ed31384c1eea420a34eef61e`; the L edition and FREEZE.json are kept in …_BACKUP/freeze_4702fba5_before_addendumM.

## Addendum N — 2026-12-30: neutral frame wording + record split by the higher frame (owner's yes, display only)
**Why:** a 1H scan for the owner measured the Pine twin's 1,883 closed 1H signals (54 symbols, 2025-01-01 to 2026-12-29): T1 hit 64.8%,
mean R -0.045. Split by the daily frame's direction at confirmation (the Addendum M panel logic, last closed daily bar): same direction
1,148 signals, 60.6%, -0.066R; opposite 735, 71.4%, -0.011R; the same order in 2025 and 2026 and in both directions. So «يعزز ✓ /
يعاكس ✗» implied an advantage that the data does not show.
1. The frame column now reads «مقارنة بالحالي»: «نفس الاتجاه» / «عكس الاتجاه», in the neutral text colour.
2. A two-row record under the frame rows: this symbol's closed, counted signals on this timeframe, split by the higher frame's
   direction at confirmation: hit rate, mean R and count for each side; the 54-symbol 1H figures are in the tooltip. The exit price
   is rebuilt in f_close exactly as in step (2). Expected on 1H with the same history (Python twin): AAPL same 23 / 56.5% / -0.06R,
   opposite 20 / 75.0% / -0.18R; NVDA same 31 / 77.4% / +0.44R, opposite 20 / 80.0% / +0.02R. Small samples per symbol.
3. The frame-context block moved above f_open (inside the drawing helpers) so f_open can read the higher frame; nothing else moved.
4. Trade logic untouched: the 252 trade-state lines equal the 4561775b edition; the new code only writes its own map and array.
   Engine, sealed log and numbers unchanged. Not compiled by me (TradingView blocked in my browser).
Re-frozen: fingerprint `a14675f5a27fc48afc61daaff1c2674fe5980487154e3e6b7f7fa16183f3ea47`; the M edition and FREEZE.json are kept in …_BACKUP/freeze_48d2b554_before_addendumN.
