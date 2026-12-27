# سجل النماذج والتكلفة — Model and cost log

**طريقة التقدير / method:** قراءة بطاقة الاستهلاك في تطبيق Claude (نسبة نافذة الخمس ساعات والنسبة الأسبوعية لكل النماذج) قبل كل مرحلة وبعدها،
عبر أداة `get_usage` نفسها التي تعرض البطاقة. النسب أعداد صحيحة (دقة 1%)، فالمرحلة القصيرة قد تظهر 0–1%. عدد رموز الوكيل الفرعي من تقرير الأداة.
المقارنة داخل المنصة نفسها فقط. / Read from the Claude app usage card (`get_usage`) before and after each phase; integer percent (1% resolution);
sub-agent tokens as reported by the tool. Compare only within the platform.

| المرحلة / phase | النموذج / model | 5 ساعات قبل→بعد | الأسبوعي قبل→بعد | ملاحظة / note |
|---|---|---|---|---|
| تخطيط + بناء اللقطة المشتركة / plan + shared snapshot | Opus 5.5 | 4% → 5% | 5% → 5% | قبل إشارة البدء (ملفات مشتركة للطرفين) |
| المحرك + السجل + الاختبارات / engine + log + tests | Opus 5.5 | 5% → 6% | 5% → 5% | 5 تشغيلات كاملة (36 ث لكل تشغيل) |
| التقرير + خط التحديث + بيانات الداشبورد / report + update + site data | Opus 5.5 | 6% → 7% | 5% → 5% | |
| واجهة الداشبورد / dashboard UI | **Sonnet 5.6** (وكيل فرعي) | — | — | 132,782 رمزًا، 29 استدعاء، 228 ث |
| Pine + المطابقة + التجميد / Pine + match + freeze | Opus 5.5 | 7% → 8% | 5% → 5% | |
| النشر: GitHub + Pages + أول تشغيل تلقائي / publish | Opus 5.5 | 8% → 9% | 5% → 5% | |
| **المجموع حتى التسليم / total to delivery** | | **4% → 9%** | **5% → 5%** | Fable 0% |
| النقد الذاتي + هجوم الجولة 2 / self-critique + round-2 attack | Opus 5.5 + **Sonnet** (وكيل قراءة واحد / one reader agent: 172,801 tokens) | 9% → ? (انتهت النافذة 17:20 بلا قراءة / window reset 17:20, no reading) | 5% → | |
| الجولة الأخيرة: 5 إصلاحات + إعادة تجميد / final round: 5 fixes + re-freeze | Opus 5.5 | نافذة جديدة / new window: 0% → 2% | → 6% | Fable 0% |
| **المجموع الأسبوعي حتى إعادة التجميد / weekly total to re-freeze** | | | **5% → 6%** | Fable 0% |

ملاحظة صريحة: نافذة الـ5 ساعات انتهت 17:20 UTC دون قراءة بين 14:47 وإعادة الضبط، فلا يمكن نسب استهلاك الجولة 2 بدقة؛ القراءة الأسبوعية
(5% → 6%) هي الأوثق لهذه الفترة، وهي على مستوى الحساب كله. / Honest note: the 5-hour window reset at 17:20 UTC with no reading between
14:47 and the reset, so round 2 cannot be attributed exactly; the weekly reading (5% → 6%) is the most reliable for this period, account-wide.

**توزيع النماذج / allocation:** Opus 5.5 للتصميم والمحرك والاختبارات وPine (العمل الذي يحتاج دقة)؛ Sonnet للواجهة (عمل HTML/JS ميكانيكي
من عقد بيانات مكتوب)؛ لا مراجعة متعددة الوكلاء. التفاصيل الخام: `docs/cost/usage_log.csv`.
