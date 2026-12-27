# مطابقة Pine مع المحرك — Pine vs engine match check

يُعاد إنتاجه بأمر واحد / Reproduce with one command: `python pine/pine_mirror.py` → `out/pine_match.json`

## العربية

**ما الذي يطابق حرفيًا:**
- **القمم والقيعان:** السكربت يحسبها بنفس خوارزمية المحرك سطرًا بسطر (`ewc/pivots.py`): ATR وايلدر 14 يبدأ بمتوسط أول 14 شمعة، k = 3.0 (أسبوعي 2.5)، القمة تُعتمد عند إغلاق يبتعد k×ATR، لا قمتان على شمعة واحدة، ونفس نقطة البداية (يومي 2015-01-02، ساعة 2024-01-30 09:30). التوأم في بايثون يستعمل كلاس المحرك نفسه، فالمطابقة بالبناء. على TradingView قد تظهر فروق صغيرة فقط إذا اختلفت أسعار المصدر (Yahoo مقابل مزوّد TradingView).
- **قواعد الصفقة:** نفس قواعد المحرك: الدخول افتتاح الشمعة التالية، الوقف نهاية الموجة 2، T1 = w2 + 100% w1، T2 = 161.8%، فجوة عبر الوقف تُنفَّذ بالافتتاح، شمعة تلمس الاثنين = خسارة، فجوة فوق T1 تخرج عند T1، إلغاء إن لُمس الوقف قبل التأكيد.

**ما الذي لا يطابق ولماذا (بصراحة):**
- المحرك يُطلق الإشارة فقط حين يكون **أفضل عدّ** دافعة في الموجة 2 (بحث في آلاف الترقيمات + ترتيب). هذا البحث أثقل من حدود تنفيذ Pine، فالوضع A يستعمل قاعدة مبسّطة: آخر ثلاث قمم/قيعان = 0-1-2 لدافعة (الموجة 2 لا تتجاوز بداية 1، وتصحيحها بين 23.6% و100%).

| الفريم | إشارات المحرك | إشارات Pine (A) | على نفس الشمعة ونفس الاتجاه | المحرك الذي وجده Pine | Pine الذي وجده المحرك |
|---|---|---|---|---|---|
| يومي | 100 | 656 | 82 | **82.0%** | 12.5% |
| ساعة | 346 | 2,278 | 287 | **82.9%** | 12.6% |

- أي: 82% من إشارات المحرك تظهر في Pine على نفس الشمعة، وPine يُطلق إشارات أكثر بـ 6.5 مرات لأنه بلا فلتر العدّ.
- **نتيجة محرجة لكنها مهمة:** فلتر العدّ الكامل لم يحسّن النتيجة بتعريف الإشارة هذا: يومي المحرك متوسط R = +0.03 وإصابة 69.6%، وPine المبسّط +0.05 وإصابة 68.6%؛ ساعة المحرك −0.02 / 62.8% وPine −0.04 / 64.8%.
- **المطابقة الحرفية للعدّ نفسه = الوضع B:** زر «نسخ إلى Pine» في الداشبورد ينسخ عدّ المحرك (النقاط، الإبطال، التفعيل، الوقف، T1، T2)، والمؤشر يرسمه على شارت TradingView ويتابع الإشارة على شموعه.

**النتيجة المتوقعة على شارت العرض:** انظر `pine/PUBLISH_AR_EN.md` (AAPL يومي، و SPY يومي للوضع B).

## English

**Exact by construction:** pivots (same algorithm as `ewc/pivots.py`, same Wilder ATR(14) seeding, same k, same start bar, no two pivots
on one bar) and the trade rules (entry next open, stop = wave-2 end, T1/T2, gap and same-bar rules, cancel on a stop touch before
confirmation). On TradingView small differences can appear only where the price feed differs from Yahoo's.

**Not identical, by design:** the engine fires only when its best count (search over thousands of labellings + ranking) is an impulse
in wave 2; that search exceeds Pine's execution limits, so mode A uses the last three pivots as waves 0-1-2 (wave 2 not beyond the
start of wave 1, retracement 23.6%–100%). Table above: 82% of the engine's signals appear in Pine on the same bar and side; Pine fires
6.5× more. The full count filter did **not** improve results under this signal definition (daily engine mean R +0.03 / hit 69.6% vs
Pine +0.05 / 68.6%; hourly −0.02 / 62.8% vs −0.04 / 64.8%). **Exact match of the count itself is mode B**: the dashboard's
"Copy for Pine" line draws the engine's count, invalidation and signal levels on the TradingView chart and tracks the signal on its bars.
