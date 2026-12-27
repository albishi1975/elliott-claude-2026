# Dashboard data contract (site/data/) and UI brief

Static site in `site/` served by GitHub Pages. No build step, no framework. Files to write: `site/index.html`, `site/app.js`, `site/style.css`.
Only external dependency: TradingView lightweight-charts **v4.2.0** standalone from
`https://unpkg.com/lightweight-charts@4.2.0/dist/lightweight-charts.standalone.production.js`. Font: Tajawal (Google Fonts) with system fallback.
All fetches are relative (`data/meta.json` …). Null values display as "—". Never invent a number that is not in the data.

## Times
- Daily/weekly bar time: `"YYYY-MM-DD"` (weekly = first trading day of the week). Use as lightweight-charts business-day strings.
- Hourly/m15 bar time: `"YYYY-MM-DD HH:MM"` = New York bar START. For the chart convert to a UNIX timestamp treating the NY clock as UTC
  (`Date.UTC(y,m-1,d,H,M)/1000`) so the axis shows NY times.
- `issue_time` / `t` / `last_update`: `"YYYY-MM-DD HH:MM"` New York time when the engine said it (bar close).
- Frames: `weekly` (Primary degree, context only, not scored), `daily` (Intermediate, main), `hourly` (Minor), `m15` (Minute, bonus).

## data/meta.json
`{generated_utc:"YYYY-MM-DD HH:MM", data_last:{weekly,daily,hourly,m15}, snapshot_last:{...}, log_rows:int, head_hash:hex64,
engine_fingerprint:hex64, frames:{<fr>:{degree, log_from, scored:bool}}, symbols:[54], sectors:[...]}`

## data/screener.json — one row per symbol × frame (216 rows)
| field | meaning |
|---|---|
| symbol, name, sector | sector "ETF" for SPY/QQQ/DIA/IWM |
| frame, degree | |
| count | full count text, e.g. `IMP- \| in (3) \| 0:2026-10-06@781.62 (1):2026-11-20@686.75 (2):2026-12-02@741.32` (pattern code + direction sign, state, points `label:time@price`) or `no valid count` |
| pattern | impulse, diagonal, zigzag, flat, triangle, wxy, wxyxz, or null |
| sub | flat: regular/expanded/running; triangle: contracting/expanding/…; impulse: truncated; may be null |
| wave_now | wave in progress in degree notation, e.g. `(3)`, `③`, `C`, `iii`, or `complete` |
| status | `clear` (valid count exists), `unclear`, `broken` (just invalidated) |
| state | `Candidate` (count in progress, last point may still move), `Confirmed` (pattern complete), `Invalidated` (no valid count now) |
| direction | expected direction of the leg in progress: `up` / `down` / `neutral` |
| last_close, last_bar | |
| signal | active wave-3 signal or null: `{state:"setup"\|"confirmed"\|"in trade", dir, trigger, entry, stop, t1, t2, since}` |
| entry, t1, t2, stop | copied from `signal` (null if none). Setup = waiting for a close beyond `trigger` (wave-1 end) |
| rr | reward/risk to T1 from entry (or from trigger for a setup); null if no signal |
| invalidation, inval_side | price level that invalidates the current count; side `above`/`below` |
| confidence | 0–100 (share among the top 3 counts) |
| last_update | issue time of the latest count event |
| conflict | true = count direction disagrees with the higher frame's wave in progress |
| higher_dir | `up`/`down`/null |

## data/signals.json — every wave-3 signal (all frames)
`{symbol, frame, dir:"up"|"down", setup_time, confirm_time, entry_time, entry, stop, t1, t2, exit_time, exit, R, outcome:"win"|"loss"|"void"|"open"|"pending entry", count, in_window:bool}`
`in_window` = inside the scored window (daily/weekly from 2023-01-01, hourly from 2025-01-01). Only daily and hourly are scored.

## data/results.json
`{log_rows, chain_ok, head_hash, coverage:{<fr>:{bars, valid_pct, symbols_end, valid_end_pct}},
signals:{<fr>:{all|up|down:{signals, closed, wins, losses, void, open, t1_hit_pct, mean_R, total_R, max_dd_R}}},
by_year:{<fr>:{<year>:{same fields}}}, conflicts_end:{<fr>:int}, symbols, gates:{daily|hourly:{coverage_ok, signals_ok}},
tests:{chain_ok, counts_audited, rule_violations, cut_series, cut_failures, extra_bars:[0,5,10,50,100]}}`

## data/sym/<SYMBOL>.json (load lazily, ~0.7 MB each)
`{symbol, name, sector, frames:{<fr>:{degree, bars:[[time,o,h,l,c],...], state, labels, signals, timeline}}}`
- `state`: as a screener row plus `points:[{label,time,price,status:"confirmed"|"candidate"}]` (label "0" = start point),
  `alts:[{count, pattern, wave_now, conf, inval}]` (up to 2 alternatives), `ratios:{"w2/w1":0.575,...}` (Fibonacci ratios),
  `parts:{fib, alternation, time, momentum, structure, prior, coverage}` (score parts 0–1, some may be missing), `rules:[text]` (strict rules met),
  `conf`, `inval`, `inval_side`, `active:[signal objects]`.
- `labels`: every wave end the engine ever fixed: `{time, price, label, kind:"H"|"L", status:"confirmed", issued, status_later?:"invalidated"}`.
  `issued` = when it was fixed. A label belongs on the chart at date X only if `issued <= X`. Grey it if `status_later` is set.
- `signals`: this symbol/frame's signals (same fields as signals.json).
- `timeline`: sealed-log rows for this symbol/frame in order: `{t, bar, kind, status, reason, seq, ...}`. Kinds:
  `STATE` (state at the log start), `COUNT_UPDATE` (adds `count, points, inval, conf, alts:[text]`), `COUNT_INVALIDATED`, `PATTERN_COMPLETE`,
  `WAVE_CONFIRMED` (adds `price, label`), `SIGNAL_SETUP` / `SIGNAL_CONFIRMED` / `SIGNAL_ENTRY` / `SIGNAL_VOID` / `SIGNAL_RESULT` / `SIGNAL_CANCELLED`
  (add `entry, stop, t1, t2, trigger, exit, R` where known). Rows exist only from the frame's `log_from`.

## UI requirements (judge's list; all mandatory)
1. **Language:** Arabic RTL by default, English toggle; every UI string in one dictionary object. Numbers in Latin digits.
2. **Header:** title «محرك إليوت — Claude», data date (meta.data_last.daily), generated time, log rows + short head hash, short engine fingerprint.
3. **Stale banner (failure alert):** red banner if `meta.json` fails to load, or if `data_last.daily` is more than 3 weekdays (Mon–Fri) behind today's
   New York date: «البيانات متأخرة — قد يكون التحديث التلقائي فشل» / "Data is stale — the automatic update may have failed".
4. **Mode toggle Beginner / Professional.** Beginner: one plain sentence per row instead of codes, e.g. «في الموجة (3) هابطة — يبطل العد إذا تجاوز السعر 741.32»,
   fewer columns, no hashes/score parts. Professional: all columns, count text, score parts.
5. **Screener tab:** table columns: symbol, frame, current count (pattern + wave_now), state, direction, entry, T1, T2, stop, invalidation, confidence,
   last update, plus a conflict flag (⚠). Sortable columns. **Filters:** symbol search + sector select, frame, wave state (state / pattern / wave_now,
   e.g. a quick "wave 3 setups" filter = rows with a signal), minimum reward/risk (rr), update date (last_update on/after a date). Row click → symbol view.
6. **Matrix tab:** rows = symbols, columns = W / D / H (and 15m), cell = wave_now + arrow for direction, coloured by direction; ⚠ red flag where
   `conflict` is true (with a tooltip naming the higher direction). Count of conflicts per frame at the top.
7. **Symbol view:** frame selector; candlestick chart; markers for the current count's points (candidate point visibly different, e.g. hollow / "?");
   toggle for historical confirmed labels; dashed red line at the invalidation level; lines for an active signal's entry/stop/T1/T2; markers for past
   signals (entry ▲/▼, exit ✓/✗).
   **"Why this count" card:** pattern + sub + direction, wave now, confidence, rules met (✓ list), Fibonacci ratios, score parts (small bars, Pro only),
   nearest alternative (count text, confidence, its invalidation), the top-3 list.
   **Time travel «ماذا قال المحرك يوم X؟»:** date (and time for intraday) input. For X: show the last `STATE`/`COUNT_UPDATE` row with `t <= X`
   (count, points, invalidation, confidence, alternatives), note any `COUNT_INVALIDATED`/`PATTERN_COMPLETE` after it with `t <= X`, list the last 15
   timeline rows with `t <= X`, and redraw the chart with bars only up to X, that count's points as markers, and labels with `issued <= X`.
   A "now" button resets. Before the frame's log_from say: «لا سجل قبل <log_from>».
8. **Signals tab:** summary cards from results.json (coverage per frame vs minimum 60%/50%, metrics per frame and side, by year, tests:
   repaint cut test, rule audit, chain check); then the signals table with filters (frame, direction, outcome, in window). Weekly marked
   «للعرض فقط — لا يُقاس»; m15 «يُقاس على النافذة الحية فقط».
9. **About tab:** short method text (Arabic + English): causal pivots (ATR zigzag, a pivot is known only from the confirming close), strict rules,
   degrees (weekly Primary ①②③ ⒶⒷⒸ, daily Intermediate (1)(2)(3), hourly Minor 1 2 3, 15m Minute i ii iii), sealed log with SHA-256 chain,
   the wave-3 signal definition (entry next open after the first close beyond wave-1 end; stop = wave-2 end; T1 = w2 + 100% w1; T2 = w2 + 161.8% w1).
10. Works on desktop and phone width; dark-on-light, readable; no console errors; load meta + screener first, symbol files on demand with a loading note.
