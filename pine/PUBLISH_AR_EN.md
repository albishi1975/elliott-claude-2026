# نشر المؤشر على TradingView — Publishing the indicator

> **الملحق N (2026-12-30):** عمود المقارنة يقول «نفس الاتجاه» أو «عكس الاتجاه» بلون محايد، وتحته سجل هذا الرمز مقسومًا حسب اتجاه الفريم الأعلى
> عند كل تأكيد: الإصابة ومتوسط R وعدد الإشارات. على الساعة في 54 رمزًا منذ 2025 لم يحسّن «نفس الاتجاه» النتائج (60.6% مقابل 71.4%).
> **Addendum N:** the comparison column reads «Same direction» / «Opposite» in a neutral colour; under it, this symbol's record split by the
> higher frame's direction at each confirmation (hit rate, mean R, count). On 1H across 54 symbols since 2025, same direction did not help.

> **الملحق M (2026-12-28) — الشكل الحالي:** لون الموجة يدل على درجتها لا على اتجاهها: الأولية (أسبوعي) بنفسجي ①②③، المتوسطة (يومي) برتقالي
> (1)(2)(3)، الصغرى (ساعة) أزرق 1 2 3، الدقيقة (15 دقيقة) رمادي i ii iii. الأخضر والأحمر للإشارات والوقف والأهداف فقط. على الشارت اليومي
> تظهر موجات الأسبوعي بخط بنفسجي عريض وأرقام أكبر. اللوحة المختصرة: صف لكل فريم (أعلى / الحالي / أدنى) بالدرجة والاتجاه وإعداد الموجة 3
> والحكم «يعزز ✓» أو «يعاكس ✗»، ثم مستويات الإعداد الحي ونسبة الإصابة ومتوسط R. القراءة وآخر الإشارات في «لوحة كاملة».
> **Addendum M — current look:** wave colour shows degree, not direction: Primary (weekly) purple, Intermediate (daily) orange, Minor (1H)
> blue, Minute (15m) grey; green/red for signals, stops and targets only. On a daily chart the weekly swings show thick purple with larger
> numbers. Short panel: one row per frame (higher / this / lower) with degree, swing, wave-3 setup and «Supports ✓» / «Against ✗»; then the
> live levels, hit rate and mean R. Reading and recent signals behind «Full panel».

> **الملحق K (2026-12-28) — الشكل الحالي (يحل محل وصف الملحق J أدناه):** المؤشر في جزء مستقل أسفل الشارت وفيه اللوحة؛ الرسومات السعرية
> على الشارت نفسه. علامة صغيرة «موجة 3» على شمعة التأكيد لا تتغير بعدها، والنتيجة ✓ / ✗ / ملغاة علامة على شمعة الخروج. للإعداد الحي:
> 0-1-2، وسهم متقطع واحد إلى (3) = الهدف 2 (مكتوب «إذا تأكد» قبل التأكيد)، ووسوم الإلغاء/الوقف والتأكيد والهدفين. صفقة مفتوحة تُعرض قبل
> أي إعداد أحدث، والإعداد المعاكس الحي يظهر بمستوياته وفي الصف الثاني من اللوحة. أُزيل مسار (4)(5) والمسار «البديل».
> **Addendum K — current look (supersedes the Addendum J description below):** the indicator sits in its own pane holding the panel;
> price drawings stay on the chart. A small «W3» mark on the confirmation bar is never edited; the outcome ✓ / ✗ / void is a mark on the
> exit bar. For the live setup: 0-1-2, one dashed arrow to (3) = T2 («if confirmed» while waiting), tags for cancel/stop, confirm, T1, T2.
> An open trade is shown before any newer setup; an opposite live setup shows its levels and the panel's second row. The (4)(5) path and
> the «Alt» path are removed.

> **الملحق J (2026-12-28) — ما يظهر الآن على الشارت (يحل محل وصف اللوحة والملصقات أدناه):**
> - ملصق «موجة 3» بمثلث تحت الشمعة أو فوقها، وتُضاف تحته النتيجة (✓ الهدف / ✗ الوقف / ملغاة). التفاصيل كاملة عند تمرير الفأرة.
> - للإعداد أو الصفقة الحيّة فقط: الموجات 0-1-2 بخط عريض، ثم سيناريو متقطع (3) عند 1.618 × الموجة 1، و(4) تصحيح 38.2%، و(5) بطول الموجة 1،
>   مع السعر تحت كل رقم؛ وخط أحمر متقطع «بديل»: إغلاق بعد نهاية الموجة 2 يُلغي العدّ، والمستوى التالي بداية الموجة 1. الزمن تقريبي فقط.
> - وسوم الوقف والتأكيد والهدفين يمين آخر شمعة. اللوحة أسفل اليسار بلا إطار، كل خلية بلغة واحدة.
> - مثال AAPL يومي: صفقة موجة 3 مفتوحة؛ 0 = 273.75، 1 = 344.57، 2 = 300.00؛ الهدف 1 370.82، الهدف 2 و(3) 414.59، (4) 370.82، (5) 441.64، البديل 273.75.
> - لا يُرسم سيناريو حين لا يوجد إعداد حيّ (مثل MRNA يومي الآن)؛ اللوحة تقول «لا يوجد إعداد نشط».
>
> **Addendum J — what the chart shows now (supersedes the panel/label description below):** «W3» triangle labels with the outcome added
> under them and full details on hover; for the live setup or trade only: 0-1-2 drawn bold, a dashed scenario (3) = 1.618 × wave 1,
> (4) = 38.2% retracement, (5) = wave 1, prices under each number, and a red dashed «Alt» path (a close beyond the wave-2 end voids the count;
> next level = wave-1 start). Timing is a rough guide. Level tags right of the last bar; panel bottom left, no frame, one language per cell.
> AAPL 1D example: open wave-3 trade; 0 = 273.75, 1 = 344.57, 2 = 300.00; T1 370.82, T2 = (3) 414.59, (4) 370.82, (5) 441.64, Alt 273.75.

الملف / File: `pine/ewc_wave3.pine` (Pine Script v6)

## العربية — خطوة بخطوة
1. افتح TradingView وسجّل الدخول بحسابك، ثم افتح شارت **NASDAQ:AAPL** على الفريم **اليومي (1D)**، والجلسة العادية (بدون ساعات ممتدة)، وبدون تعديل الأرباح (الإعداد الافتراضي).
2. من أسفل الشاشة افتح **Pine Editor**.
3. احذف النص الموجود، والصق محتوى الملف `ewc_wave3.pine` كاملًا.
4. اضغط **Save** وسمِّه: `EWC — Elliott wave-3 (Claude engine)`.
5. اضغط **Add to chart**. يجب ألا تظهر أخطاء في لوحة المحرر.
6. للنشر: اضغط **Publish script** ← اختر **Public** أو **Invite-only/Private** حسب رغبتك ← العنوان نفسه ← الوصف: انسخ قسم «الوصف المقترح» أدناه ← فئة **Indicators** ← **Publish**.
7. بعد النشر انسخ رابط السكربت وأضفه لملف التسليم.

**الوضع B (عدّ المحرك نفسه):** افتح الداشبورد ← تبويب «الرمز» ← اختر الرمز والفريم ← زر **«نسخ إلى Pine»** ← في TradingView افتح إعدادات المؤشر (الترس) ← الصق السطر في خانة **Engine count line** ← OK. ملاحظة: الفريم في TradingView يجب أن يطابق فريم السطر.

### النتيجة المتوقعة على شارت العرض (AAPL يومي، الإعدادات الافتراضية)
- اللوحة (الملحق I): بالعربية افتراضيًا، سطر واحد أسفل اليسار بألوان الشارت: `EWC W3 · الإشارات 11 · هدف/وقف/ملغاة 7/2/1 · الإصابة 77.8% · متوسط R 0.26` (والإشارة الحادية عشرة ما زالت مفتوحة). إلغاء «لوحة مختصرة» يعرض اللوحة الكاملة ومعها **المحاور 117**. اللغة والمكان وحجم الخط من الإعدادات ← Display / العرض.
- على الشارت: آخر 3 إشارات فقط (لكل إشارة ملصق واحد «موجة 3 ▲» تُضاف إليه «✓ الهدف» أو «✗ الوقف» أو «ملغاة»؛ وبالإنجليزية W3 / ✓ T1 / ✗ stop / void)، وآخر 30 ضلعًا من الزجزاج. يمكن تغيير العددين وموضع اللوحة وإخفاؤها من الإعدادات ← Display.
- علامات W3 (التأكيد) على هذه التواريخ:

| الاتجاه | التأكيد | الدخول | الوقف | T1 | النتيجة |
|---|---|---|---|---|---|
| ▲ | 2023-03-20 | 157.32 | 143.90 | 177.11 | ✓ T1 |
| ▼ | 2023-09-27 | 169.34 | 189.98 | 163.71 | ✗ stop |
| ▼ | 2023-10-26 | 166.91 | 182.34 | 159.98 | ✗ stop |
| ▼ | 2024-03-01 | 176.15 | 196.38 | 176.93 | ملغاة (الافتتاح تجاوز T1) |
| ▲ | 2024-09-30 | 229.52 | 213.92 | 250.84 | ✓ T1 |
| ▲ | 2024-12-02 | 239.81 | 219.71 | 243.28 | ✓ T1 |
| ▲ | 2025-08-07 | 220.83 | 201.50 | 224.48 | ✓ T1 |
| ▲ | 2025-09-19 | 248.30 | 225.95 | 265.77 | ✓ T1 |
| ▲ | 2026-05-05 | 281.92 | 245.51 | 283.00 | ✓ T1 |
| ▲ | 2026-07-15 | 328.01 | 273.75 | 345.64 | ✓ T1 |
| ▲ | 2026-10-22 | 349.12 | 300.00 | 370.82 | مفتوحة — **وهي نفسها إشارة المحرك الوحيدة على AAPL يومي** |

- آخر القمم والقيعان: H 2026-07-29 @344.57، L 2026-07-31 @300.00، H 2026-11-13 @360.83، L 2026-12-16 @323.20.
- **الوضع B على SPY يومي:** الصق هذا السطر:
  `EWC|SPY|daily|IMP-|(3)|0~2026-10-06~781.62,(1)~2026-11-20~686.75,(2)~2026-12-02~741.32|inval~741.32|trigger~686.75|stop~741.32|t1~646.45|t2~587.82034`
  المتوقع: نقاط زرقاء 0 / (1) / (2) عند 781.62 و686.75 و741.32، خط أحمر متقطع عند 741.32 (الإبطال)، وحالة «setup: waiting for a close beyond 686.75» ما لم يتغير السعر بعد 2026-12-24.
- فروق صغيرة ممكنة فقط إن اختلفت أسعار TradingView عن Yahoo لنفس الشمعة.

### الوصف المقترح (للنشر)
Causal Elliott wave-3 tool from the Claude engine. Mode A: ATR zigzag pivots identical to the engine (a pivot is drawn only from the bar whose close confirms it) and a wave-3 signal from the last three pivots (entry next open after the first close beyond wave 1; stop = wave-2 end; T1 = w2 + 100% w1; T2 = w2 + 161.8% w1). Mode B: paste the engine's count from the dashboard to draw it with its invalidation level. No repainting, no future data.

## English — step by step
1. Open TradingView, sign in, open **NASDAQ:AAPL**, **1D**, regular session, dividends not adjusted (default).
2. Open **Pine Editor**, delete the template, paste the whole of `ewc_wave3.pine`.
3. **Save** as `EWC — Elliott wave-3 (Claude engine)`, then **Add to chart** (no errors expected).
4. **Publish script** → Public or Invite-only/Private → same title → description above → category Indicators → **Publish**.
5. Mode B: dashboard → Symbol tab → pick symbol and frame → **Copy for Pine** → indicator settings → paste into **Engine count line**. Chart timeframe must match the line's frame.

**Expected result on the demo chart (AAPL 1D, defaults; Addendum I: Arabic by default, one line at the bottom left):** panel `Signals 11`, `T1 / stop / void = 7 / 2 / 1`,
`Hit · mean R 77.8% · 0.26` (untick the compact panel to see `Pivots 117`; Language → English for English text); the chart keeps only the last 3 signals (one label each, updated to ✓ T1 / ✗ stop / void)
and the last 30 zigzag legs (Settings → Display); the last signal (2026-10-22, entry 349.12, stop 300, T1 370.82,
open) is the engine's only AAPL daily signal. Mode B on SPY 1D with the line above: blue points 0/(1)/(2), red dashed invalidation at 741.32,
status "setup: waiting for a close beyond 686.75". Small differences can appear only where TradingView's prices differ from Yahoo's.
