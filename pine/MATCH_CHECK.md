# فحص المطابقة بين Pine والمحرك — Pine vs engine match check (run 6, Addendum H)

**كيف يُحسب:** `python pine/pine_mirror.py` يعيد تشغيل منطق Pine (الوضع A) شمعة بشمعة بنفس محاور المحرك، ثم يقارن بإشارات
المحرك داخل النافذة (`out/signals.json`). «تطابق كامل» = نفس الشمعة + نفس الاتجاه + نفس الوقف وT1 وT2 + نفس النتيجة ونفس R.
النتيجة في `out/pine_match.json`.

| الفريم | إشارات المحرك | إشارات Pine | تطابق كامل | نسبة إشارات المحرك التي وجدها Pine كاملةً | نسبة إشارات Pine التي هي إشارات المحرك |
|---|---|---|---|---|---|
| يومي | 75 | 656 | 75 | **100%** | 11.4% |
| ساعة | 252 | 2,278 | 252 | **100%** | 11.1% |

- **كل** إشارة للمحرك تظهر في Pine على نفس الشمعة وبنفس المستويات والنتيجة. السبب (الملحق H): المحرك صار يبني إعداد الموجة 3
  من آخر ثلاثة محاور مؤكدة فقط وبقواعد Pine نفسها (التصحيح 0.236–1، والإعداد الأحدث بنفس الاتجاه يستبدل الأقدم).
- Pine يُطلق إشارات أكثر بنحو 9 مرات لأنه بلا فلتر العدّ (لا يستطيع Pine تشغيل بحث العدّ ضمن حدود TradingView). نتائج Pine وحده:
  يومي 541 مغلقة، إصابة 68.6%، متوسط R +0.053؛ ساعة 1,880 مغلقة، إصابة 64.8%، متوسط R −0.044.
- قبل الإصلاح (run 5): 82% نفس الشمعة والاتجاه، ونحو 75% تطابق كامل؛ مثال الحكم: ADBE ساعة 2025-02-10 (−2.21R في المحرك، +1R في Pine)
  بسبب مستويات مختلفة. هذه الإشارة لم تعد إشارة للمحرك في run 6.
- **حدّ لم يُفحص هنا:** هذه مطابقة بين المحرك وتوأم Pine المكتوب بلغة Python على بيانات اللقطة؛ تشغيل Pine نفسه على TradingView يعتمد
  على أسعار TradingView، وقد تختلف قليلًا عن Yahoo.

**AAPL يومي (العرض التوضيحي):** Pine: 11 إشارة منذ 2023-01-01، 7 / 2 / 1؛ آخر إشارة 2026-10-22 (دخول 349.12، وقف 300، T1 370.82، مفتوحة)
= إشارة المحرك الوحيدة على AAPL يومي.

---

**How it is computed:** `python pine/pine_mirror.py` replays the Pine logic (mode A) bar by bar on the engine's own pivots and compares
with the engine's in-window signals. "Full match" = same bar + same side + same stop, T1 and T2 + same outcome and R.

| Frame | Engine signals | Pine signals | Full match | Engine signals fully found by Pine | Pine signals that are engine signals |
|---|---|---|---|---|---|
| daily | 75 | 656 | 75 | **100%** | 11.4% |
| hourly | 252 | 2,278 | 252 | **100%** | 11.1% |

Every engine signal appears in Pine with the same levels and outcome, because the engine now builds its wave-3 setup from the last three
confirmed pivots under Pine's own rules (Addendum H). Pine fires about 9× more signals because it has no counting filter. Before the fix:
82% same bar/side, ~75% full match (ADBE hourly 2025-02-10: −2.21R in the engine vs +1R in Pine, different levels). Not checked here:
TradingView's own prices may differ slightly from Yahoo's.
