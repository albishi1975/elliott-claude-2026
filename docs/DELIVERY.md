# التسليم — Delivery (Claude, 2026-12-27)

| # | البند / Item | الرابط / Link |
|---|---|---|
| 1 | الداشبورد العام (يتحدّث يوميًا) / public dashboard (daily update) | https://albishi1975.github.io/elliott-claude-2026/ |
| 2 | سكربت Pine + خطوات النشر + المتوقع + المطابقة / Pine + steps + expected + match | [pine/ewc_wave3.pine](../pine/ewc_wave3.pine) · [PUBLISH_AR_EN.md](../pine/PUBLISH_AR_EN.md) · [MATCH_CHECK.md](../pine/MATCH_CHECK.md) |
| 3 | مصدر المحرك + أمر واحد + الإعدادات / engine source + one command + settings | [README.md](../README.md) · [ewc/](../ewc) · [run.py](../run.py) · [config.yaml](../config.yaml) |
| 4 | السجل المختوم / sealed log | [log/events.jsonl](../log/events.jsonl) (+ superseded runs 1–4, `.gz`) |
| 5 | تقرير النتائج / results report | [RESULTS.md](RESULTS.md) · [RESULTS_NUMBERS.md](RESULTS_NUMBERS.md) |
| 6 | سجل النماذج والتكلفة / model and cost log | [COST_REPORT.md](cost/COST_REPORT.md) · [usage_log.csv](cost/usage_log.csv) |
| — | الخطة والملاحق / plan and addenda A–G | [BUILD_PLAN.md](BUILD_PLAN.md) |
| — | التجميد / freeze | [FREEZE.json](FREEZE.json) — fingerprint `4702fba580e454b63946d2d239efd9ec8041d2d61ab8d22c12d1603bcbd1e51b (Addendum L, 2026-12-28: Pine earlier waves + degree notation + recent-signals panel, display only; before it 52a7d795… Addendum K; before it 1f12bf90… Addendum J; before it 897417ad… Addendum I; before it 4561775b… run 6, and 075dcbfb… at delivery)` |
| — | المستودع / repository | https://github.com/albishi1975/elliott-claude-2026 |
| — | التحديث اليومي / daily update | [.github/workflows/daily.yml](../.github/workflows/daily.yml) — weekdays 23:30 UTC |

**عند التجميد / at freeze (run 6, 2026-12-27 18:04 UTC):** السجل 31,849 صفًا، آخر بصمة `a8fb1b2235b8a77026d9d815ae475843ea13c0fcd163873375e791464db017f9`.
(التجميد الأول 075dcbfb… / 32,331 صفًا / a01e947f… أُلغي بالجولة الأخيرة؛ سجله محفوظ في log/events_run5_superseded.jsonl.gz.)
كل تحديث يومي يجب أن يُبقي هذه الصفوف بادئة حرفية؛ وإلا يرفض النشر.
Every daily update must keep these rows as an exact prefix, or it refuses to publish.

**تنبيه الفشل / failure alert:** بريد GitHub التلقائي لصاحب المستودع عند فشل التشغيل المجدول + شريط أحمر في الداشبورد إذا تأخرت البيانات
أكثر من 3 أيام عمل + تيليجرام اختياري إذا أضاف المالك السرّين `TELEGRAM_TOKEN` و`TELEGRAM_CHAT_ID`.
GitHub's own failure e-mail to the repo owner + a red stale banner on the dashboard + optional Telegram if the owner adds two secrets.
