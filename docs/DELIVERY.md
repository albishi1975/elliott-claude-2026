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
| — | التجميد / freeze | [FREEZE.json](FREEZE.json) — fingerprint `075dcbfbf2e4a38e89471bac23efb722133bdb47ffa761b2040d8ff1a3c38fb2` |
| — | المستودع / repository | https://github.com/albishi1975/elliott-claude-2026 |
| — | التحديث اليومي / daily update | [.github/workflows/daily.yml](../.github/workflows/daily.yml) — weekdays 23:30 UTC |

**عند التجميد / at freeze:** السجل 32,331 صفًا، آخر بصمة `a01e947ffbaa12ba2a0a11848e40c792f9425b496c7e64bbef413f6c038ac18b`.
كل تحديث يومي يجب أن يُبقي هذه الصفوف بادئة حرفية؛ وإلا يرفض النشر.
Every daily update must keep these rows as an exact prefix, or it refuses to publish.

**تنبيه الفشل / failure alert:** بريد GitHub التلقائي لصاحب المستودع عند فشل التشغيل المجدول + شريط أحمر في الداشبورد إذا تأخرت البيانات
أكثر من 3 أيام عمل + تيليجرام اختياري إذا أضاف المالك السرّين `TELEGRAM_TOKEN` و`TELEGRAM_CHAT_ID`.
GitHub's own failure e-mail to the repo owner + a red stale banner on the dashboard + optional Telegram if the owner adds two secrets.
