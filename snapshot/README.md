# لقطة البيانات الموحّدة — Shared data snapshot

## بالعربية

هذه اللقطة واحدة للمتنافسَين. لا تُعدَّل، ولكل ملف بصمة SHA-256 في `manifest.json` للتحقق من أنه لم يتغيّر.

**الملفات**

| الملف | المحتوى |
|---|---|
| `universe.csv` | الكون: SPY وQQQ وDIA وIWM + أكبر 50 شركة في S&P 500 بالقيمة السوقية في 30 ديسمبر 2022، مع القطاع |
| `universe_rank_top70.csv` | ترتيب أول 70 شركة بالقيمة السوقية (للشفافية: يظهر من كان قرب الحدّ) |
| `daily.parquet` | شموع يومية من 2015-01-01 |
| `weekly.parquet` | شموع أسبوعية مبنية من اليومية |
| `hourly.parquet` | شموع الساعة، ساعات التداول الرسمية فقط (كل ما يقدّمه المصدر، نحو 730 يومًا) |
| `m15.parquet` | شموع 15 دقيقة، ساعات التداول الرسمية فقط (نحو 60 يومًا) — اختياري |
| `manifest.json` | البصمات، وعدد الصفوف، وأول وآخر شمعة، وسياسة الأسعار |
| `build_snapshot.py` | البرنامج الذي بنى اللقطة (لإعادة الإنتاج) |

**الأعمدة** (كل ملفات parquet): `symbol, time, open, high, low, close, volume`

**السياسة**
- المصدر: Yahoo Finance عبر yfinance.
- الأسعار معدّلة على تجزئة الأسهم فقط، وليست معدّلة على التوزيعات.
- الوقت بتوقيت نيويورك. اليومي: `YYYY-MM-DD`. الساعة و15 دقيقة: `YYYY-MM-DD HH:MM` وهو وقت **بداية** الشمعة.
- الأسبوعي: الأسبوع من الاثنين إلى الجمعة، ووقت الشمعة = أول يوم تداول في الأسبوع، والأسابيع المكتملة فقط.
- كل الشموع في اللقطة مكتملة؛ لا توجد شمعة جارية.
- القيمة السوقية = عدد الأسهم القائمة الأقرب إلى 30 ديسمبر 2022 × سعر الإغلاق غير المعدّل في ذلك اليوم. شركة واحدة = سطر واحد (حُذف GOOG وبقي GOOGL).
- فترات الإشارات حسب البرومبت: اليومي والأسبوعي من 2023-01-01، والساعة من 2025-01-01. البيانات الأقدم للسياق فقط.

**ملاحظات البناء**
- الخمسون: الأول AAPL والخمسون COP (147.0 مليار)، والأول خارج القائمة HON (144.1 مليار).
- استُبعدت شركات لم يكن لها سعر في 2022 لأنها أُدرجت بعدها (مثل GEV وVLTO وSOLV). الشركات التي غيّرت رمزها وليس لها رقم (مثل COR وCPAY) كانت كلها أصغر بكثير من حدّ الخمسين.
- بيانات الساعة تبدأ فعليًا من 2024-01-30 (هذا ما قدّمه المصدر)، وآخر شمعة يومية 2026-12-24.

**التحقق من البصمة** (PowerShell):
```
Get-FileHash daily.parquet -Algorithm SHA256
```
وقارن الناتج بالقيمة في `manifest.json`.

---

## English

One snapshot for both competitors. Do not modify it; every file has a SHA-256 fingerprint in `manifest.json`.

**Files**

| File | Content |
|---|---|
| `universe.csv` | Universe: SPY, QQQ, DIA, IWM + the 50 largest S&P 500 companies by market cap on 2022-12-30, with sector |
| `universe_rank_top70.csv` | Top-70 ranking by market cap (transparency: shows who was near the cut) |
| `daily.parquet` | Daily bars from 2015-01-01 |
| `weekly.parquet` | Weekly bars built from daily |
| `hourly.parquet` | Hourly bars, regular hours only (all the source serves, about 730 days) |
| `m15.parquet` | 15-minute bars, regular hours only (about 60 days), optional |
| `manifest.json` | Fingerprints, row counts, first/last bar, price policy |
| `build_snapshot.py` | The script that built the snapshot (for reproduction) |

**Columns** (all parquet files): `symbol, time, open, high, low, close, volume`

**Policy**
- Source: Yahoo Finance via yfinance.
- Prices are split-adjusted only, NOT dividend-adjusted.
- Times are New York time. Daily: `YYYY-MM-DD`. Hourly/15m: `YYYY-MM-DD HH:MM` = bar **start** time.
- Weekly: Monday-Friday week, bar time = first trading day of the week, completed weeks only.
- Every bar in the snapshot is complete; there is no live bar.
- Market cap = shares outstanding nearest 2022-12-30 x unadjusted close of that day. One line per company (GOOG dropped, GOOGL kept).
- Signal windows per the prompt: daily/weekly from 2023-01-01, hourly from 2025-01-01. Older data is context only.

**Build notes**
- The fifty: #1 AAPL, #50 COP (147.0 bn); first one out HON (144.1 bn).
- Companies with no 2022 price (listed later, e.g. GEV, VLTO, SOLV) were excluded. Renamed tickers with no figure (e.g. COR, CPAY) were all far below the top-50 cut.
- Hourly data actually starts 2024-01-30 (what the source served); last daily bar 2026-12-24.

**Verify a fingerprint** (PowerShell):
```
Get-FileHash daily.parquet -Algorithm SHA256
```
and compare with the value in `manifest.json`.
