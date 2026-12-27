# محرك إليوت — Claude · Elliott wave engine (Claude)

محرك عدّ موجات إليوت قائم على القواعد، بلا نظر للمستقبل، مع سجل مختوم وداشبورد ومؤشر Pine.
Rule-based Elliott wave counting engine with no look-ahead, a sealed log, a dashboard and a Pine indicator.

## التسليم — Delivery
| # | البند / Item | المكان / Where |
|---|---|---|
| 1 | الداشبورد العام / public dashboard | رابط GitHub Pages (في `docs/DELIVERY.md` بعد النشر) / GitHub Pages link |
| 2 | Pine + خطوات النشر + المتوقع + المطابقة / Pine + steps + expected + match | `pine/ewc_wave3.pine`, `pine/PUBLISH_AR_EN.md`, `pine/MATCH_CHECK.md` |
| 3 | مصدر المحرك + أمر واحد + الإعدادات / source + one command + settings | `ewc/`, `run.py`, `config.yaml` (below) |
| 4 | السجل المختوم / sealed log | `log/events.jsonl` (+ `log/*_superseded.jsonl.gz`) |
| 5 | تقرير النتائج / results report | `docs/RESULTS.md`, `docs/RESULTS_NUMBERS.md` |
| 6 | سجل النماذج والتكلفة / model and cost log | `docs/cost/usage_log.csv`, `docs/cost/COST_REPORT.md` |
| — | الخطة والملاحق (كل تغيير بتاريخه) / plan and addenda | `docs/BUILD_PLAN.md` |
| — | بصمة التجميد / freeze fingerprint | `docs/FREEZE.json`, `python tools/check_freeze.py` |

## التشغيل بأمر واحد — One command
```
pip install -r requirements.txt
python run.py all
```
- `engine`: يقرأ اللقطة (ويتحقق من بصمتها) ويشغّل الأسبوعي ← اليومي ← الساعة ← 15د لكل الرموز، ويكتب `log/events.jsonl` ويرفض الكتابة إن لم يكن السجل القديم بادئة حرفية للجديد. / runs W→D→H→15m for all symbols; refuses to write unless the old log is an exact prefix.
- `test`: سلسلة التجزئة + مراجعة مستقلة للقواعد الصارمة + اختبار القطع (+5/+10/+50/+100). / hash chain, independent rule audit, cut test.
- `report`: الأرقام من السجل المختوم وحده. / numbers from the sealed log only.
- `site`: بيانات الداشبورد في `site/data/`. / dashboard data.
- التحديث اليومي / daily update: `python tools/update_data.py` (يضيف الشموع المكتملة فقط، ولا يعدّل شمعة مخزنة / appends completed bars only).
- اختبار خط التحديث كاملًا / end-to-end update test: `python tests/test_update_pipeline.py`.
- نظرة سريعة على رمز / quick look: `python tools/try_symbol.py SPY`.

## الإعدادات — Settings (`config.yaml`)
| المفتاح / key | القيمة / value | المعنى / meaning |
|---|---|---|
| `atr_period` | 14 | ATR وايلدر للقمم والقيعان / Wilder ATR for pivots |
| `frames.<fr>.k` | W 2.5 · D/H/15m 3.0 | القمة تُعتمد عند إغلاق يبتعد k×ATR / pivot confirmed at a close k×ATR away |
| `fine_ratio` | 0.5 | قمم دقيقة k×0.5 لعدّ الموجات الداخلية / fine pivots for sub-wave counts |
| `frames.<fr>.degree` | Primary / Intermediate / Minor / Minute | الدرجة والرموز: ①②③ ⒶⒷⒸ · (1)(2)(3) · 1 2 3 · i ii iii |
| `frames.<fr>.window` | 16 / 14 | عدد القمم/القيعان الأخيرة في البحث / pivots searched |
| `frames.<fr>.log_scale` | weekly true | المقياس اللوغاريتمي للأسبوعي الطويل / log scale on weekly |
| `frames.<fr>.log_from` | W/D 2023-01-01 · H 2025-01-01 | بداية نافذة السجل والإشارات / log and signal window |
| `priors`, `weights` | — | ترتيب العدّات فقط، لا تكسر القواعد / ranking only |
| `limits` | zigzag B < 0.9 A; flat B 0.9–2.0 A; flat C ≤ 2.618 A; w3 time ≥ 0.382 w1 | حدود الأنماط / pattern limits |
| `signal.t1`, `signal.t2` | 1.0, 1.618 | T1/T2 = نهاية w2 + نسبة من w1 / wave-2 end + share of wave 1 |
| `softmax_temperature`, `clear_confidence` | 0.1, 40 | الثقة للعرض فقط (تعريف «واضح» = عدّ صالح، بقرار الحكم) / display only |

## البيانات — Data
لقطة مشتركة 2026-12-24 (بصمة الملف المضغوط `9043f4ce…`) في `snapshot/`: أسعار معدّلة للتقسيم، غير معدّلة للأرباح، بتوقيت نيويورك، الجلسة العادية، شموع مكتملة فقط.
Shared snapshot 2026-12-24 in `snapshot/`: split-adjusted, not dividend-adjusted, New York time, regular session, completed bars only.
