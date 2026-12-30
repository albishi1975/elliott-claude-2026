# Progress (kept current so work survives a context reset)
- Folder: C:\TRADING_ENGINES\ELLIOTT_COMP_2026-12-27 (this project). Old engine (ELLIOTT_CLAUDE) not reused, only its lessons.
- Owner = judge. Snapshot built by me, delivered as shared/ELLIOTT_SNAPSHOT_2026-12-24.zip, SHA-256 9043f4ce...270a0.
- Owner decisions: snapshot by me; hosting = GitHub Pages (public repo on owner's account) + GitHub Actions daily update;
  gh CLI not installed (install with winget at publish time; owner signs in himself; I never type tokens).
  Telegram failure alert from Actions needs the owner to add secrets himself; fallback = GitHub's own failure e-mail + stale banner.
- Start signal received 2026-12-27 13:22 UTC. Model plan: Opus = engine/tests/Pine; Sonnet sub-agent = dashboard UI.
- Status: plan + config + pivots.py + counting.py written; next: data.py, engine.py (runner, events, signals), sealedlog.py, run.py.
- 2026-12-27 by 13:29 UTC (corrected from file times): engine written (ewc/pivots, counting, engine, data, sealedlog) + run.py. Addenda A, B, C in BUILD_PLAN.
  tools/try_symbol.py SYM = quick look. Next: python run.py engine (full), then report/make_report.py,
  tests/test_repaint.py (cut +5/10/50/100), tests rule audit, site_build/build.py (+ Sonnet agent for site UI), pine/.
  Open question to watch: confidence threshold 40 (pre-registered) may leave coverage < 60% daily / < 50% hourly.
- 2026-12-27 13:29 UTC FULL RUN 1 (36 s, 33,431 sealed rows, 1,275 signals). Engine state = Addenda A+B+C.
  Coverage with the pre-registered rule (clear = conf >= 40): weekly 19%, daily 9%, hourly 9%, m15 19%
  (FAILS daily >= 60% / hourly >= 50%). A valid count exists for 100% of symbols on every frame. Median conf 16-25.
  Top-down conflicts: daily 24/54, hourly 24/54, m15 14/54 (the +0.10 bonus is too weak; spec says conflicts are deducted).
  Signals in window: daily up 65 (T1 71%, meanR +0.30, maxDD 5.0R), daily down 63 (61%, -0.21, 14.3R);
  hourly up 206 (69%, +0.07, 9.2R), hourly down 192 (65%, +0.05, 12.5R); minimum 20 met on both.
  DECISION PUT TO OWNER: keep threshold 40 (coverage fails, signal section zeroed) vs redefine "clear" with disclosure.
  Planned regardless (spec-mandated): top-down consistency as a hard preference (consistent candidates first) and a
  higher-degree completion event that lets the lower frame re-choose among consistent counts.
- Judge ruling received (clear = valid primary count; integrity clause: report my conf>=40 try: W19/D9/H9/m15 19%). Addendum D.
- FULL RUN 2 (Addenda A-D; run-1 log kept as log/events_run1_superseded.jsonl): 32,414 rows, 1,123 signals, 36 s.
  Coverage 100% all frames. Conflicts: daily 13/54, hourly 19/54, m15 8/54, weekly 0.
  Signals: daily up 50 (T1 67%, meanR +0.137, maxDD 6.7R), daily down 50 (69%, -0.124, 6.3R);
  hourly up 183 (68%, +0.06, 9.2R), hourly down 158 (56%, -0.109, 19.7R).
  NEXT: tests/test_repaint.py (cut +5/10/50/100 on random symbols/frames, compare event prefixes), tests/test_rules.py
  (independent audit of every count string in the log), report/make_report.py, site_build/build.py + Sonnet UI agent,
  pine/elliott_w3.pine + pine_mirror.py, GitHub repo + Actions (owner signs in), cost log rows per phase.
- 13:39 UTC FULL RUN 3 (final engine, Addenda A-E): 32,331 rows, 1,124 signals. Tests: chain OK, 10,997 counts audited,
  0 rule violations, 48 cut series / 0 differences. Run-2 log kept as log/events_run2_superseded.jsonl.
  Usage after engine: 5h 6%, weekly 5%. NEXT: report/make_report.py -> docs/RESULTS.md.
- 13:5x-14:00 UTC: FINAL ENGINE = run 5 (Addenda A-G). Log head a01e947f..., 32,331 rows, 1,124 signals. Superseded logs run1-4 kept (+ .gz for git).
  Tests OK (0 violations / 10,997; 48 cut series 0 diff). Windows == Linux (WSL) byte-identical log. RESULTS.md written (update head hash
  if the log changes again!). tools/update_data.py + tests/test_update_pipeline.py: PASSED (cut 12-17 -> appended bars == snapshot, prefix OK).
  Dashboard: site/index.html app.js style.css by Sonnet agent; checked in browser (preview server "ewc-site" in C:\.claude\launch.json,
  backup launch.json.bak_1227). Fixes done: hindsight greying, wave list, alt>primary note, matrix name click. .github/workflows/daily.yml,
  .gitignore, requirements.txt written. NEXT: pine/ (ewc_wave3.pine + pine_mirror.py + MATCH_CHECK.md + PUBLISH_AR_EN.md),
  tools/check_freeze.py + docs/FREEZE.json, README.md, then publish (owner signs in to GitHub; install gh with winget).
- 14:1x UTC: Pine done (pine/ewc_wave3.pine 316 lines, pine_mirror.py, MATCH_CHECK.md, PUBLISH_AR_EN.md). Copy-for-Pine button in site.
  FROZEN: docs/FREEZE.json fingerprint 075dcbfb...; tools/check_freeze.py OK. README.md, docs/cost/COST_REPORT.md written.
  RESULTS.md head hash = a01e947f... (final). NEXT: publish = winget install GitHub.cli; owner runs gh auth login; create public repo;
  push; enable Pages (build_type workflow); run workflow; check link; write docs/DELIVERY.md with the link.
- 14:5x UTC judge accepted delivery (fingerprints recorded). Rulings: clear = valid count; entry open beyond T1 = +1R (scoring only; my 66 voids are all T1 gaps: daily 75.5%/+0.22R, hourly 67.9%/+0.12R, added to RESULTS.md). Live window 8 weeks from 2026-12-28; engine frozen; daily 23:30 UTC must keep prefix. Backup: C:\TRADING_ENGINES\ELLIOTT_COMP_2026-12-27_BACKUP\freeze_2026-12-27 (SHA256SUMS). Judge will publish Pine and report back for match check.
- 18:04 UTC final round (Addendum H): 5 judge findings fixed; run 6 log 31,849 rows head a8fb1b22; freeze 4561775b (17 files); relabels without event 0 (was 124); Pine full match 100% (75/75, 252/252); screener = log 216/216; cut test 162 series 0 diffs; daily 75 sig judge +0.269 (no-gap +0.083), hourly 252 judge +0.147 (no-gap +0.034). Backup ..._BACKUP/freeze_2026-12-27_run6.
- 2026-12-28 09:46 UTC Addendum I (owner, no judge round): Pine Arabic/English display + compact one-line panel at bottom left; trade logic byte-identical (279 lines); freeze 897417ad; log unchanged 31,849 / a8fb1b22.
- 2026-12-28 Addendum J (owner): Pine drawing redesign + future wave 3-4-5 scenario + alternative; trade-state code byte-identical (258 lines); freeze 1f12bf90; log unchanged.
- 2026-12-28 Addendum K (owner; ideas from a GPT consultation, credited): Pine panel in its own pane, results on the exit bar, open trade first, opposite setup; trade-state code identical (252 lines); log unchanged.
- 2026-12-28 Addendum L (owner): Pine earlier 0-1-2 for each shown signal, engine degree notation, 9 panel positions, recent-signals list; trade-state identical; log unchanged.
- 2026-12-28 Addendum M (owner): colour by degree, higher degree on the chart (closed higher bars only), frame-alignment panel, wave-3 end box; trade-state identical; log unchanged.
- 2026-12-30 Addendum N (owner): neutral frame wording; record split by the higher frame's direction (1H data: agreement 60.6% / -0.066R vs 71.4% / -0.011R); trade-state identical; log unchanged.
