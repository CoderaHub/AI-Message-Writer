# دليل إنشاء حزم الإضافة وتثبيتها محليًا

يشرح هذا الدليل بناء حزم AI Message Writer الخاصة بكل منصة من نسخة محلية على Windows، وفحص الملفات الناتجة، وتثبيت كل حزمة حيث تدعم المنصة ذلك، ثم إنشاء GitHub Release اختياريًا.

## ما الملفات التي ينشئها البناء؟

شغّل سكربت الحزم من المجلد الأساسي للمشروع. يقرأ رقم الإصدار من `VERSION` ويحفظ النتائج داخل مجلد `dist\` الموجود في المشروع.

| الملف | الغرض |
| --- | --- |
| `AI-Message-Writer-ChatGPT-v2.0.3.zip` | حزمة Plugin لـChatGPT، وتضم manifest والأيقونة والمهارة والمراجع والإعدادات والأمثلة والقوالب. |
| `AI-Message-Writer-Claude-Code-v2.0.3.zip` | حزمة مهارة مساحة عمل Claude Code في `.claude/skills/message-writer/`. |
| `AI-Message-Writer-Antigravity-v2.0.3.zip` | حزمة مهارة مساحة عمل Antigravity في `.agents/skills/message-writer/`. |
| `SHA256SUMS.txt` | قيم SHA-256 للحزم الثلاث. |
| `BUILD-MANIFEST.json` | تفاصيل البناء المحلي ونطاق التحقق البنيوي؛ ليس حزمة توزيع. |

تختلف بنية ZIP وخطوات تثبيته باختلاف المنصة. لا توجد حزمة واحدة تعمل كمثبت موحد. وحزمة Antigravity لا تثبّت المهارة داخل Gemini web chat.

## المتطلبات

- Windows 10 أو أحدث مع PowerShell.
- Python 3.10 أو أحدث ويكون الأمر `python` متاحًا في PowerShell.
- مكتبة PyYAML 6.0.3 لقراءة بيانات YAML أثناء التحقق.
- نسخة محلية كاملة من المشروع، مستنسخة من GitHub أو مستخرجة من أرشيف. حافظ على بنية المجلدات كما هي.

تحقق من إصدار Python:

```powershell
python --version
```

إذا لم يتعرف PowerShell على `python`، ثبّت Python مع تفعيل خيار إضافته إلى PATH، ثم افتح نافذة PowerShell جديدة. إذا كان جهازك يستخدم مشغل Python، فتحقق بالأمر `py -3 --version` واستبدل `python` بـ`py -3` في الأوامر التالية.

## بناء الحزم باستخدام PowerShell

1. افتح PowerShell.
2. انتقل إلى المجلد الذي يحتوي على `README.md` و`VERSION` و`plugin.json` والمجلدين `scripts\` و`skills\`. استبدل المسار التجريبي بالمسار الفعلي على جهازك:

   ```powershell
   Set-Location -LiteralPath 'C:\path\to\AI Message Writer'
   ```

3. ثبّت اعتماد التحقق. هذه المكتبة مطلوبة للفحوصات المحلية فقط، وليست مطلوبة لاستخدام الإضافة:

   ```powershell
   python -m pip install PyYAML==6.0.3
   ```

4. شغّل الاختبارات وفحوصات المشروع:

   ```powershell
   python -m unittest discover -s tests -v
   python scripts\validate_package.py
   python scripts\check_docs.py
   ```

5. أنشئ حزم المنصات الثلاث:

   ```powershell
   python scripts\package_platforms.py
   ```

   ينفذ السكربت فحص ملفات المصدر والوثائق قبل البناء. ثم يتحقق من سلامة ZIP، وعدم تكرار أسماء الملفات أو احتواء المسارات على انتقالات غير آمنة، ووجود المهارة في المسار الصحيح وملفات تعريف الوظائف، وتطابق إصدار manifest، وعدم تضمين ملف `.env`.

6. اعرض الملفات الناتجة ومحتوى checksums:

   ```powershell
   Get-ChildItem -LiteralPath .\dist -File
   Get-Content -LiteralPath .\dist\SHA256SUMS.txt
   ```

7. يمكنك إعادة حساب بصمة إحدى الحزم ومقارنتها بالسطر الموافق لاسمها في `SHA256SUMS.txt`:

   ```powershell
   Get-FileHash -Algorithm SHA256 -LiteralPath .\dist\AI-Message-Writer-ChatGPT-v2.0.3.zip
   ```

يأتي رقم الإصدار في أسماء الملفات من `VERSION`. لا تغيّر اسم ZIP وحده لتمثيل إصدار مختلف. لإعداد إصدار Patch لاحق، حدّث رقم الإصدار في الملفات المرجعية والوثائق وسجل التغييرات وبيانات الإضافة أولًا، ثم أعد بناء الحزم. عند نشر Release، اكتب وصفه العام مباشرةً في GitHub، وأبقِ ملفات الملاحظات الداخلية الخاصة خارج المستودع ومرفقات الإصدار.

## تثبيت الحزمة المناسبة

### إضافة ChatGPT

استخدم `AI-Message-Writer-ChatGPT-v2.0.3.zip` فقط عبر مسار تثبيت أو استيراد Plugins في ChatGPT يدعم صيغة الحزمة. تختلف خيارات الاستيراد حسب الحساب والعميل؛ وضع ZIP في محادثة عادية لا يثبت الإضافة. بعد التثبيت أو التحديث، فعّل AI Message Writer صراحةً. يبدأ الاستخدام باختيار لغة التعليمات ولغة الإخراج، ثم اختيار وظيفة، ثم تفعيل وضع الكتابة. إذا لم تعرض المنصة عناصر تفاعلية، استخدم الاختيارات النصية.

لفحص محتويات الحزمة قبل استيرادها:

```powershell
Expand-Archive -LiteralPath .\dist\AI-Message-Writer-ChatGPT-v2.0.3.zip -DestinationPath .\dist\inspect-chatgpt
Get-ChildItem -LiteralPath .\dist\inspect-chatgpt -Recurse -File
```

يتضمن manifest الحقل `extensions.com.openai.interface.websiteURL` الذي يشير إلى مستودع المشروع. تستطيع الواجهات التي تقرأ هذا الحقل عرض صفحة GitHub في خانة Website. قد يحتفظ العميل ببيانات قديمة مؤقتًا؛ إذا ظلت الخانة غير متاحة، حدّث الحزمة أو أعد تثبيتها عبر إدارة Plugins المتاحة في العميل.

### مهارة Claude Code

فك `AI-Message-Writer-Claude-Code-v2.0.3.zip` داخل المجلد الأساسي للمشروع الذي تستخدم فيه Claude Code. يحتوي الأرشيف على المهارة في المسار:

```text
.claude/skills/message-writer/SKILL.md
```

من جذر المشروع، نفّذ في PowerShell:

```powershell
Expand-Archive -LiteralPath 'C:\path\to\AI-Message-Writer-Claude-Code-v2.0.3.zip' -DestinationPath .
Test-Path .\.claude\skills\message-writer\SKILL.md
```

افتح Claude Code على المشروع واستدعِ `/message-writer` إذا كان إصدارك يدعم المهارات. عند التحديث، احتفظ بأي تعديلات محلية تريدها ثم استبدل مجلد المهارة القديم بمحتوى الإصدار الجديد.

### مهارة Google Antigravity

فك `AI-Message-Writer-Antigravity-v2.0.3.zip` داخل المجلد الأساسي لمساحة عمل Antigravity. يحتوي الأرشيف على المهارة في المسار:

```text
.agents/skills/message-writer/SKILL.md
```

من جذر مساحة العمل، نفّذ في PowerShell:

```powershell
Expand-Archive -LiteralPath 'C:\path\to\AI-Message-Writer-Antigravity-v2.0.3.zip' -DestinationPath .
Test-Path .\.agents\skills\message-writer\SKILL.md
```

افتح Antigravity لمساحة العمل واستدعِ `/message-writer` إذا كان مدعومًا. هذه الحزمة مخصصة لمساحة عمل Antigravity ولا تثبّت الإضافة في Gemini web chat.

## نشر الحزم داخل GitHub Release

إنشاء الحزم يتم محليًا. لإتاحتها للتنزيل، ارفع أولًا ملفات المصدر ومراجعة الإصدار إلى المستودع، وتأكد أن فرع `main` يتضمن نفس الإصدار الذي بُنيت منه الحزم. سجّل الدخول إلى GitHub CLI عند الحاجة:

```powershell
gh auth status
gh auth login
```

من جذر المستودع، أنشئ إصدارًا وارفق ملفات ZIP الثلاثة وchecksums:

```powershell
gh release create v2.0.3 `
  .\dist\AI-Message-Writer-ChatGPT-v2.0.3.zip `
  .\dist\AI-Message-Writer-Claude-Code-v2.0.3.zip `
  .\dist\AI-Message-Writer-Antigravity-v2.0.3.zip `
  .\dist\SHA256SUMS.txt `
  --title 'AI Message Writer v2.0.3' `
  --generate-notes `
  --target main
```

بعد نجاح الأمر، افتح صفحة Releases وتأكد من الوسم والعنوان وملاحظات الإصدار والملفات الأربعة. نزّل ZIP واحدًا على الأقل وقارن بصمته بقيمة الملف. نجاح البناء المحلي وحده لا يعني رفع الإصدار. لا ترفق `BUILD-MANIFEST.json` أو أرشيف المصدر أو ملفات مؤقتة أو بيانات اعتماد.

## مشكلات شائعة

| المشكلة | ما الذي ينبغي فحصه؟ |
| --- | --- |
| لا يتعرف PowerShell على `python` | ثبّت Python مع PATH، وافتح نافذة جديدة، أو استخدم `py -3`. |
| `No module named 'yaml'` | نفّذ `python -m pip install PyYAML==6.0.3` ضمن بيئة Python نفسها. |
| التحقق يشير لاختلاف الإصدار | قارن `VERSION` و`plugin.json` وإعدادات المهارة وأرقام إصدارات الأدلة. أصلح ملفات المصدر ثم أعد البناء، ولا تعدل ZIP لإخفاء الاختلاف. |
| فشل التحقق من الوثائق | راجع اللغة والوظيفة المذكورتين في الخطأ، وأكمل الأقسام أو الترجمات أو الروابط المحلية المطلوبة. |
| لم يظهر ZIP أو ملف SHA | تأكد من اكتمال `python scripts\package_platforms.py` واقرأ آخر خطأ ورمز الخروج في PowerShell. |
| فشل `gh auth status` | أكمل `gh auth login` بحساب يملك صلاحية نشر Releases في المستودع. لا تلصق token في ملفات المشروع أو المحادثات. |
| فشل رفع Release | اعتبره غير منشور إلى أن تظهر صفحة الإصدار الوسم وكل الملفات الأربعة. افحص صلاحيات الحساب والمستودع قبل المحاولة التالية. |

## حدود التحقق

تفحص السكربتات بنية المشروع والوثائق وملفات ZIP بطريقة قابلة للتكرار. لكنها لا تثبت الحزمة داخل حساب ChatGPT أو Claude Code أو Antigravity حيّ، ولا تؤكد توفر الواجهة التفاعلية أو جودة الترجمة بمراجعة بشرية متخصصة. اختبر الحزمة في عميل المنصة قبل وصف تثبيت حيّ بأنه ناجح.
