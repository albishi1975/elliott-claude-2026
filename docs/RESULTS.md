# تقرير النتائج — محرك إليوت (Claude)

> **الجولة الأخيرة — run 6 (الملحق H، 2026-12-27 18:04 UTC) يحلّ محل أرقام run 5 أدناه.** بصمة المحرك `4561775b…`، السجل 31,849 صفًا، آخر بصمة `a8fb1b22…`.
> **Final round — run 6 (Addendum H) supersedes the run-5 numbers below.** Engine `4561775b…`, log 31,849 rows, head `a8fb1b22…`.
> **الملحق I (2026-12-28):** عربية في Pine ولوحة بسطر واحد، للعرض فقط؛ البصمة الآن `897417ad…`، والمحرك والسجل وكل الأرقام هنا لم تتغير.
> **Addendum I (2026-12-28):** Arabic in Pine and a one-line panel, display only; fingerprint now `897417ad…`; engine, log and every number here unchanged.
> **الملحق J (2026-12-28):** رسم Pine الجديد (سيناريو مستقبلي للموجات 3-4-5 وبديل) للعرض فقط؛ البصمة الآن `1f12bf90…`، ولا رقم هنا تغيّر.
> **Addendum J (2026-12-28):** new Pine drawing (future wave 3-4-5 scenario and an alternative), display only; fingerprint now `1f12bf90…`; no number here changed.
> **الملحق K (2026-12-28):** عرض Pine بأفكار من استشارة GPT (لوحة في جزء مستقل، النتيجة على شمعة الخروج، الإعداد المعاكس)، للعرض فقط؛ البصمة الآن `52a7d795…`، ولا رقم هنا تغيّر.
> **Addendum K (2026-12-28):** Pine display with ideas from a GPT consultation (panel in its own pane, result on the exit bar, the opposite setup), display only; fingerprint now `52a7d795…`; no number here changed.
> **الملحق L (2026-12-28):** الموجات 0-1-2 قبل كل إشارة بترقيم درجة المحرك، ولوحة بتسعة مواضع وقائمة آخر الإشارات، للعرض فقط؛ البصمة الآن `4702fba5…`.
> **Addendum L (2026-12-28):** the 0-1-2 before every signal in the engine's degree notation, a panel with nine positions and recent signals, display only; fingerprint now `4702fba5…`.
> **الملحق M (2026-12-28):** ألوان حسب درجة الموجة، والدرجة الأعلى على الشارت، ولوحة توافق الفريمات (أعلى / الحالي / أدنى)، للعرض فقط؛ البصمة الآن `48d2b554…`، ولا رقم هنا تغيّر.
> **الملحق N (2026-12-30):** مقارنة الفريمات بصياغة محايدة («نفس الاتجاه / عكس الاتجاه») وسجل الرمز مقسوم حسب الفريم الأعلى، لأن التوافق على الساعة لم يحسّن النتائج؛ للعرض فقط؛ البصمة الآن `a14675f5…`.
> **Addendum N (2026-12-30):** neutral frame wording («same / opposite direction») and the symbol's record split by the higher frame, because agreement did not improve 1H results; display only; fingerprint now `a14675f5…`.
> **Addendum M (2026-12-28):** colours by wave degree, the higher degree on the chart, a frame-alignment panel (higher / this / lower), display only; fingerprint now `48d2b554…`; no number here changed.

### ما الذي أُصلح — What was fixed (details: BUILD_PLAN.md, Addendum H)
| # | العيب الذي أثبته الحكم / Judge's finding | الإصلاح / Fix | الدليل بعد الإصلاح / Evidence after |
|---|---|---|---|
| 1 | نقاط مؤكدة تتغير تسميتها دون إبطال صريح / confirmed points relabelled without an event | حدث COUNT_INVALIDATED صريح قبل أي تغيير («count replaced …») | 0 تغيير بلا حدث (كان 124)؛ 197 حدث استبدال معلن؛ اختبار relabel_check |
| 2 | Pine ≠ المحرك (~75% تطابق كامل؛ ADBE −2.21R مقابل +1R) | إعداد الموجة 3 من آخر ثلاثة محاور مؤكدة وبقواعد Pine نفسها | تطابق كامل 100% يومي (75/75) وساعة (252/252) |
| 3 | السكرينر يرقّي Candidate → Confirmed (55 حالة؛ SPY أسبوعي) | الحالة تُنسخ من آخر صف عدّ في السجل المختوم مع رقمه | 216/216 مطابقة؛ البناء يتوقف عند أي اختلاف؛ SPY أسبوعي = Candidate (صف 28195) |
| 4 | صافي الساعة يعتمد على الفجوات | قسم يومي تلقائي: الحكم مقابل بدون فجوات | الجدول أدناه |
| 5 | Pine مزدحم | ملصق واحد لكل إشارة، آخر 3 إشارات وآخر 30 ضلعًا، لوحة بألوان الشارت | — |

### الأرقام — Numbers (sealed log only)
| الفريم | إشارات | قاعدة المحرك: إصابة / متوسط R / تراجع | حكم الفجوة: إصابة / متوسط R / تراجع | فجوات | بدون الفجوات: صافي / متوسط R | حصة الفجوات من الصافي |
|---|---|---|---|---|---|---|
| daily | 75 | 71.2% / +0.083 / 7.79R | 77.0% / +0.269 / 6.94R | 15 | +4.89R / +0.083 | 75.4% |
| hourly | 252 | 63.9% / +0.034 / 9.19R | 68.1% / +0.147 / 7.35R | 29 | +7.53R / +0.034 | 79.4% |

- التغطية: 100% أسبوعي/يومي/ساعة، 15 دقيقة 96.5% عبر الزمن. تعارضات آخر شمعة: يومي 13، ساعة 18، 15 دقيقة 7 (لم تتغير).
- الاختبارات: السلسلة سليمة؛ 10,997 عدًّا بلا مخالفة؛ اختبار القطع 162 سلسلة (كل الرموز × نوافذ اليومي/الساعة/15د، كل الفريمات) بلا اختلاف.
- **بصراحة:** حتى بعد الإصلاح، معظم الصافي يأتي من حكم الفجوة (75–79%). بدونه يبقى الصافي موجبًا لكنه صغير (+0.08R يومي، +0.03R ساعة)
  وليس دليلًا على أفضلية تداول. انخفض عدد الإشارات (100 → 75 يومي، 346 → 252 ساعة) ثمنًا لتوحيد المستويات مع Pine.
- **Honestly:** even after the fixes most of the net comes from the gap ruling (75–79%); without it the net stays positive but small
  (+0.08R daily, +0.03R hourly) — not proof of a trading edge. Signal counts fell (100 → 75 daily, 346 → 252 hourly) as the price of
  identical levels with Pine.

---
# Results report — Elliott engine (Claude)

البيانات: لقطة 2026-12-24 (البصمة 9043f4ce…) — 54 رمزًا — الجداول الكاملة في `docs/RESULTS_NUMBERS.md` (تُبنى آليًا من السجل المختوم).
Data: snapshot 2026-12-24 (fingerprint 9043f4ce…) — 54 symbols — full tables in `docs/RESULTS_NUMBERS.md` (built automatically from the sealed log).

---

## العربية

### 1) الخلاصة في أربعة أسطر
- **لا إعادة رسم:** 48 سلسلة قطع، كل سلسلة أُعيد تشغيلها بعد 5 و10 و50 و100 شمعة؛ كل ما قاله المحرك قبل نقطة القطع بقي حرفيًا كما هو (0 اختلاف).
- **القواعد الصارمة:** مراجعة مستقلة لـ 10,997 عدًّا مكتوبًا في السجل، أُعيد فحصها من الأسعار: 0 مخالفة.
- **التغطية** (بتعريف الحكم: عدّ أولي صالح): يومي 100%، ساعة 100%، أسبوعي 100%، 15 دقيقة 96.5% عبر الزمن.
- **إشارات الموجة 3:** يومي 100 إشارة (إصابة T1 69.6%، متوسط R +0.03، أقصى تراجع 10.3R)، ساعة 346 إشارة (62.8%، −0.02، 14.2R). أي: **لا ربح يُذكر** بتعريف الإشارة المحدد في البرومبت، والسبب في البند 4.

### 2) كيف يعمل المحرك (الآلية)
1. **القمم والقيعان:** خط متعرج سببي على ATR(14): القمة لا تُعتمد إلا عند إغلاق شمعة تبتعد عنها k×ATR (أسبوعي 2.5، يومي وساعة و15د 3.0). القمة مكانها على شمعتها، لكنها «معروفة» فقط من شمعة التأكيد.
2. **العدّ:** بحث شامل في آخر 14 قمة/قاع (أسبوعي 16) عن كل ترقيم يحقق القواعد الصارمة لكل نموذج: دافعة، قطري، متعرج، مسطح (عادي/ممتد/جارٍ)، مثلث، WXY، WXYXZ، خامسة مبتورة.
3. **الترتيب:** نقاط فيبوناتشي، التناوب، الزمن، الزخم، البنية الداخلية (عدد الموجات الصغيرة داخل كل ساق) — للترتيب فقط، لا تكسر القواعد.
4. **الاستمرارية:** العدّ الأولي لا يتغير إلا بثلاثة طرق: تمدد آخر نقطة مرشحة، أو إضافة النقطة التالية، أو حدث مُعلن (كسر مستوى الإبطال أو اكتمال النموذج) يُكتب في السجل بتاريخه.
5. **من أعلى لأسفل:** الأسبوعي ← اليومي ← الساعة ← 15د. الفريم الأصغر يقرأ حالة الأكبر عند آخر شمعة مكتملة له فقط، ويُفضّل العدّ الذي يتفق اتجاهه مع الموجة الجارية في الأكبر. التعارض المتبقي يظهر في الداشبورد: في آخر شمعة يومي 13 من 54، ساعة 18، 15د 7.
6. **الدرجات:** أسبوعي = Primary ①②③ ⒶⒷⒸ، يومي = Intermediate (1)(2)(3) (A)(B)(C)، ساعة = Minor 1 2 3 A B C، 15د = Minute i ii iii a b c.

### 3) السجل المختوم
- `log/events.jsonl`: 32,331 صفًا، كل صف يحمل بصمة SHA-256 للصف السابق، وآخر بصمة: `a01e947ffbaa12ba2a0a11848e40c792f9425b496c7e64bbef413f6c038ac18b`.
- أنواع الصفوف: حالة البداية، تحديث العدّ (مرشح)، تثبيت نهاية موجة (مؤكد)، إبطال العدّ، اكتمال النموذج، إعداد الإشارة، تأكيدها، الدخول، النتيجة، الإلغاء.
- التحديث اليومي يرفض النشر إن لم يكن السجل القديم بادئة حرفية للجديد.

### 4) لماذا متوسط R قريب من الصفر؟ (حساب لا رأي)
- التعريف: الدخول بعد إغلاق فوق نهاية الموجة 1، والهدف T1 = نهاية الموجة 2 + طول الموجة 1، والوقف عند نهاية الموجة 2.
- عند الدخول يكون السعر قد قطع معظم الطريق إلى T1. الوسيط على اليومي: الربح المتبقي إلى T1 = **0.42** من المخاطرة؛ على الساعة 0.61.
- بهذه النسبة تحتاج إصابة **~70%** لمجرد التعادل على اليومي (~62% على الساعة). الإصابة الفعلية 69.6% يومي و62.8% ساعة: أي تعادل تقريبًا.
- المحرك يميّز الموجة 3 بنسبة إصابة أعلى من 50%، لكن تعريف الدخول والهدف المحدد في البرومبت يأكل الفارق. لم أغيّر التعريف لأنه من الحكم.
- الضعف تركّز في 2025 (يومي: إصابة 45.5%، متوسط R −0.45) وفي الإشارات الهابطة على الساعة (56.8%، أقصى تراجع 17R).

### 5) سجل النزاهة (إلزامي)
- **تعريف ذاتي جرّبته قبل توضيح الحكم:** «واضح» = عدّ صالح بثقة ≥ 40. النتيجة في التشغيل 1: أسبوعي 19%، يومي 9%، ساعة 9%، 15د 19% (رغم وجود عدّ صالح لكل الرموز). أُلغي بقرار الحكم.
- **تغييرات بعد رؤية نتائج** (كلها مكتوبة في `docs/BUILD_PLAN.md` قبل التشغيل التالي، ولم يستهدف أيٌّ منها نتائج الإشارات):
  - B: SPY اليومي بقي «في (3)» من 2016 إلى 2026 ← قاعدة تقدّم العدّ مع بوابات تناسب.
  - C: نموذج مكتمل انتظر سنوات ← اكتمال عند ارتداد مؤكد ≥ 38.2%؛ وانحياز الدرجة للعدّات القصيرة ← الأجزاء غير المقيسة تُحسب 0.5.
  - D: الاتساق من أعلى لأسفل صار تفضيلًا حاسمًا (التشغيل 1 كان فيه تعارض يومي 24 من 54).
  - E: المراجعة المستقلة وجدت 3 عدّات من 11,003 في 15د: ضجيج أرقام عشرية + قمة وقاع على شمعة واحدة ← تقريب 4 خانات وفصل الشموع.
- **رأيت نتائج الإشارات** أثناء التطوير: SPY/AAPL/NVDA ثم التشغيلين 1 و2 كاملين. السجلات القديمة محفوظة (`log/events_run1_superseded.jsonl` و`_run2_`). لذلك **النافذة الحية (8 أسابيع) هي الاختبار الحقيقي**، والمحرك يُجمَّد ببصمة عند التسليم.

### 6) الحدود
- تغطية 100% تعني أن المحرك يقدّم دائمًا عدًّا، لا أن العدّ صحيح؛ صحته يحكم عليها مقطع الحكم المرقّم يدويًا (±3 شموع).
- معامل k ثابت لكل فريم، بلا ضبط لكل رمز.
- إشارات الأسبوعي للعرض فقط (22 إشارة)؛ إشارات 15د السابقة لا تُقاس (المكافأة على النافذة الحية فقط).

---

## English

### 1) Summary
- **No repaint:** 48 cut series, each rerun at +5, +10, +50, +100 bars; everything said before the cut stayed byte-identical (0 differences).
- **Strict rules:** independent re-check of 10,997 counts written in the log, from prices: 0 violations.
- **Coverage** (judge's definition: a valid primary count): daily 100%, hourly 100%, weekly 100%, 15m 96.5% over time.
- **Wave-3 signals:** daily 100 (T1 hit 69.6%, mean R +0.03, max DD 10.3R); hourly 346 (62.8%, −0.02, 14.2R). **No meaningful profit** under the prompt's signal definition; reason in section 4.

### 2) How the engine works
1. **Pivots:** causal ATR(14) zigzag; a pivot is accepted only at the close of a bar k×ATR away (weekly 2.5; daily, hourly, 15m 3.0). It sits on its own bar but is known only from the confirming bar.
2. **Counting:** exhaustive search over the last 14 pivots (weekly 16) for every labelling that passes the strict rules of each pattern: impulse, diagonal, zigzag, flat (regular/expanded/running), triangle, WXY, WXYXZ, truncated fifth.
3. **Ranking:** Fibonacci fit, alternation, time, momentum, internal structure (sub-swing count per leg) — ranking only, never overriding rules.
4. **Continuity:** the primary count changes only by extending its last candidate point, adding the next point, or an announced event (invalidation crossed, pattern completed) logged with its time.
5. **Top-down:** weekly → daily → hourly → 15m. A lower frame reads the higher frame's state as of its last completed bar only, and prefers counts whose direction matches the higher running wave. Remaining conflicts are shown in the dashboard: at the last bar daily 13 of 54, hourly 18, 15m 7.
6. **Degrees:** weekly Primary ①②③ ⒶⒷⒸ; daily Intermediate (1)(2)(3) (A)(B)(C); hourly Minor 1 2 3 A B C; 15m Minute i ii iii a b c.

### 3) Sealed log
- `log/events.jsonl`: 32,331 rows, each carrying the SHA-256 of the previous row; head hash `a01e947ffbaa12ba2a0a11848e40c792f9425b496c7e64bbef413f6c038ac18b`.
- The daily update refuses to publish unless the old log is an exact prefix of the new one.

### 4) Why mean R is near zero (arithmetic)
- Entry comes after a close beyond the wave-1 end; T1 = wave-2 end + wave-1 length; stop = wave-2 end.
- At entry most of the distance to T1 is already covered. Median remaining reward to T1 = **0.42 × risk** (daily), 0.61 (hourly).
- Break-even therefore needs **~70%** hits on daily (~62% hourly). Actual: 69.6% daily, 62.8% hourly — about break-even.
- Weakness sits in 2025 (daily hit 45.5%, mean R −0.45) and in hourly short signals (56.8%, max DD 17R). I did not change the signal definition: it is the judge's.

### 5) Integrity record (mandatory)
- **Own definition tried before the judge's ruling:** clear = valid count with confidence ≥ 40. Run 1 coverage: weekly 19%, daily 9%, hourly 9%, 15m 19% (a valid count existed for every symbol). Replaced by the ruling.
- **Changes after seeing results** (each written in `docs/BUILD_PLAN.md` before the next run; none targeted signal outcomes): Addenda B, C, D, E — see the Arabic list above for the cause of each.
- **I saw signal outcomes** during development (SPY/AAPL/NVDA, then full runs 1 and 2; old logs kept). **The 8-week live window is the real test**; the engine is frozen with a fingerprint at delivery.

### 6) Limits
- 100% coverage means the engine always offers a count, not that the count is right; the judge's hand-labelled segments (±3 bars) decide that.
- One k per frame, no per-symbol tuning.
- Weekly signals are display only (22); past 15m signals are not scored (bonus is live-window only).

---

## حكم الفجوة فوق الهدف (2026-12-27) — Judge's gap-above-target ruling
الحكم: افتتاح شمعة الدخول ≥ T1 (صاعد) أو ≤ T1 (هابط) = T1 محقق بقيمة +1R. يغيّر الاحتساب فقط؛ السجل المختوم لم يتغير.
كل الإشارات «الملغاة» في سجلي كانت من هذا النوع (يومي 19، ساعة 47؛ لا توجد أي فجوة عبر الوقف عند الدخول). محسوبة من السجل المختوم وحده:
Ruling: an entry-bar open beyond T1 counts as T1 hit, +1R (scoring only; the sealed log is unchanged). Every void in my log is of this
kind (daily 19, hourly 47; no entry gap through the stop). Computed from the sealed log only:

| الفريم Frame | القاعدة Rule | مغلقة Closed | إصابة T1 | متوسط R | أقصى تراجع Max DD |
|---|---|---|---|---|---|
| daily | محرك / engine (void excluded) | 79 | 69.6% | +0.03 | 10.3R |
| daily | **الحكم / judge** | **98** | **75.5%** | **+0.22** | **8.8R** |
| hourly | محرك / engine | 293 | 62.8% | −0.02 | 14.2R |
| hourly | **الحكم / judge** | **340** | **67.9%** | **+0.12** | **11.4R** |
