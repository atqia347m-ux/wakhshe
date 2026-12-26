# TechQissa، قسمت ۷: The First Computer Virus

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۵۲ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-computer-virus.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان شروع و پایان هر کلمه‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`، سرعت ۰٫۸)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد و زمان هر کلمه را از خود مدل می‌گیرد.
- `audio/align.py`: هر کلمه را به بخش شنیدنی‌اش می‌بُرد و مکث‌های بین عبارت‌ها را پیدا می‌کند.
- `audio/mix.py`: افکت‌ها (تایپ چاپگر، بوق هشدار، فنر، دود، چرخش عددهای سال، شمارنده، جلوه‌های گذر بین صحنه‌ها) و یک موسیقی آرام می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk و Playfair Display، با مجوز SIL Open Font License

## چه چیزی نسبت به قسمت ۶ تغییر کرد

این قسمت بر اساس این نکته ساخته شد که **عنوان و نیش (موضوع) کانال باید از همان لحظه‌ی اول دیده شود** تا بیننده بفهمد کانال درباره‌ی چیست.

- **برچسب نیش از ثانیه‌ی صفر:** «TECH STORIES» از اولین فریم بالای ویدیو است و تا آخر می‌ماند. در گرید پروفایل تیک‌تاک و در کاورها هم هر ویدیو همین برچسب را دارد.
- **عنوان بزرگ در همان ثانیه‌ی اول:** «THE FIRST COMPUTER / Virus» بزرگ وسط بالای صفحه است، حدود ثانیه‌ی ۸ کوچک می‌شود و تا آخر در یک قاب بالا می‌ماند. اسم تکنالوژی («virus») هم در جمله‌ی اول گوینده هست.
- **موضوع:** همیشه «اولین …» از یک چیز تکنالوژی که مردم هر روز می‌شناسند. (کمپیوتر، ایمیل، ویروس و آنتی‌ویروس)
- **قلاب:** «Often called the first computer virus, it stole nothing.» همراه با نوار «STOLEN: 0 ✓» و چاپگر کهنه‌ای که تهدیدش را حرف به حرف تایپ می‌کند؛ هر حرف با صدای گوینده می‌رود.
- **حلقه‌ی بسته:** صحنه‌ی آخر («The game of tag never ended»، یعنی بازی دنبال‌گیری هیچ‌وقت تمام نشد) رنگ صحنه‌ی اول را برمی‌گرداند و Creeper و Reaper دور یک مسیر بی‌نهایت می‌دوند.
- **پیوند با قسمت ۶:** «همان Ray Tomlinson که اولین ایمیل را فرستاد.» هر که قسمت ۶ را دیده باشد او را می‌شناسد، و هر که ندیده باشد، دلیلی برای دیدنش دارد.
- **رنگ:** هر صحنه دنیای رنگی خودش را دارد: قرمز-صورتی (قلاب)، آبی با باران صفر و یک (۱۹۷۱)، نارنجی (Reaper)، بنفش (Ray Tomlinson)، سبز-آبی (۴۵۰٬۰۰۰) و بازگشت به قرمز-صورتی. بین صحنه‌ها یک دایره‌ی رنگی باز می‌شود. سرمه‌ای فقط در لوگوی آخر است.
- **سرعت صدا:** مثل قسمت ۶ سرعت Kokoro روی ۰٫۸ است. چون جمله‌ها این بار علامت‌های بیشتری دارند (ویرگول و دونقطه که گوینده روی آن‌ها مکث می‌کند) و دو عدد بلند گفته می‌شود، شمار کلمه در دقیقه پایین‌تر آمد: حدود ۱۱۷ کلمه‌ی کپشن در دقیقه (۹۲ کلمه در ۴۷ ثانیه‌ی گفتار؛ در قسمت ۶، ۹۳ کلمه در ۳۸٫۸ ثانیه، یعنی ۱۴۴). هر دو عدد از فایل‌های `timings.json` شمرده شده‌اند. به همین دلیل ویدیو ۵۲ ثانیه شد. اگر خواستید کوتاه‌تر شود، سرعت را ۰٫۸۵ بگذارید و همه‌ی مرحله‌های «ساختن دوباره» را تکرار کنید.
- **هماهنگی زیرنویس:** مثل قسمت ۶، رنگ زرد کلمه‌ی در حال گفتن با صدا می‌رود؛ زمان هر کلمه را خود مدل می‌دهد.
- **بلندی افکت‌ها:** بلندترین افکت‌ها (در پنجره‌های ۵۰ میلی‌ثانیه‌ای سنجیده شد) حدود ۶ تا ۷ دسیبل پایین‌تر از میانه‌ی صدای گوینده‌اند. بلندی کل ویدیو حدود -14 LUFS است.
- **جزئیات:** نوار «SOURCE: AV-TEST» زیر شمارنده‌ی ۴۵۰٬۰۰۰؛ برچسب «PROGRAMMER» و «ENGINEER» روی اسم‌ها؛ چیدمان صحنه‌ها بر اساس ناحیه‌ی امن تیک‌تاک (دکمه‌های سمت راست و متن پایین).

## ساختن دوباره

```sh
# ۱. صدای گوینده (اختیاری؛ فایلش موجود است). فایل‌های مدل از صفحه‌ی releases پروژه‌ی kokoro-onnx در GitHub
#    (model-files-v1.0: kokoro-v1.0.onnx و voices-v1.0.bin)
pip install kokoro-onnx soundfile onnx
python3 audio/narrate.py <پوشه‌ی مدل> audio af_heart 0.8 && mv audio/timings.json .
python3 -I audio/align.py audio/narration.wav timings.json timings.js
# ۲. صداگذاری
node render.cjs --cues audio/cues.json
python3 -I audio/mix.py audio/narration.wav audio/cues.json audio/mix.wav
# ۳. ویدیو (به Playwright و ffmpeg نیاز دارد؛ حدود ۶ دقیقه)
node render.cjs
```

`narrate.py` بار اول در پوشه‌ی مدل فایل `kokoro-v1.0-timed.onnx` را می‌سازد: همان مدل Kokoro با یک خروجی اضافه (مدت هر صدا که خود مدل پیش‌بینی می‌کند، به فریم). صدا با خروجی عادی مدل دقیقاً یکی است؛ فقط زمان‌بندی کلمه‌ها را هم می‌دهد.

## زمان انتشار

پیشنهاد: تیک‌تاک دوشنبه ۲۸ دسمبر، و یوتیوب چهارشنبه ۳۰ دسمبر.

## متن آپلود در یوتیوب

**عنوان:**
```
The First Computer Virus Said "Catch Me If You Can" 👾
```

**توضیحات کوتاه:**
```
The first computer virus didn't steal a thing. 👾 All it did was say: "I'M THE CREEPER : CATCH ME IF YOU CAN." In 1971, Bob Thomas built a harmless experiment that hopped between computers on ARPANET. Then Ray Tomlinson, the same engineer who sent the first email, wrote Reaper to chase it down and delete it. Reaper is often called the first antivirus.

Stories behind the technology we use every day. Subscribe for more!

#shorts #techhistory #computervirus #cybersecurity #history
```

**توضیحات بلند، همراه با منابع (اختیاری):**
```
In 1971, Bob Thomas, a programmer at the research company BBN, wrote an experimental program called Creeper. It moved from computer to computer across ARPANET and printed one message on the terminal: "I'M THE CREEPER : CATCH ME IF YOU CAN". It did no damage and stole nothing.

Creeper is often called the first computer virus. Many historians point out that it behaved more like a worm, because it moved between machines instead of attaching itself to other programs. A later version that copied itself was written by Ray Tomlinson, and that version is generally accepted as the first computer worm.

Then came Reaper, a program written to find Creeper and delete it. Its author is usually given as Ray Tomlinson, the same engineer who sent the first email in 1971. Reaper is often called the first antivirus, although whether that is true depends on how you define "antivirus", and the records from that time are incomplete.

Today, the independent lab AV-TEST registers over 450,000 new malicious programs (malware) and potentially unwanted applications every day.

TechQissa: stories behind the technology we use every day.

Sources: Wikipedia, "Creeper and Reaper"; Jeremy Norman's History of Information; SANS Internet Storm Center; CloudSEK; AV-TEST, malware statistics page.

#shorts #techhistory #computervirus #cybersecurity #history
```

**برچسب‌ها (Tags):**
```
first computer virus, Creeper virus, Reaper, first antivirus, Bob Thomas, Ray Tomlinson, ARPANET, BBN, history of computer viruses, cybersecurity history, tech history, 1971
```

**نظر برای Pin کردن:**
```
What's the first virus (or antivirus) you remember on a computer? 👾
```

**متن تیک‌تاک:**
```
The first computer virus didn't steal anything. It just said: "Catch me if you can." 👾 #techhistory #computervirus #history #didyouknow #tech
```

در تیک‌تاک این‌ها را هم یادتان نرود: گزینه‌ی «AI-generated content» را روشن کنید (صدای گوینده ساختگی است)، و عکس روی ویدیو (cover) را از حدود ثانیه‌ی ۳٫۶ انتخاب کنید که برچسب TECH STORIES، عنوان بزرگ، نوار «STOLEN: 0 ✓»، حشره‌ی Creeper و زیرنویس «it stole nothing.» هر پنج با هم دیده می‌شوند.

## درستی مطالب

- **Creeper:** برنامه‌ای آزمایشی از Bob Thomas در شرکت BBN، ۱۹۷۱. روی کمپیوترهای DEC PDP-10 با سیستم TENEX روی ARPANET می‌رفت و پیام «I'M THE CREEPER : CATCH ME IF YOU CAN» را روی ترمینال چاپ می‌کرد. آسیبی نمی‌زد و چیزی نمی‌دزدید. مدل کمپیوترها در ویدیو نیامده و تصویر کمپیوترها فقط یک طرح کلی است.
- **«اولین ویروس»:** این عنوان رایج است ولی دقیق نیست. ویروس به برنامه‌های دیگر می‌چسبد؛ Creeper خودش از یک کمپیوتر به کمپیوتر دیگر می‌رفت (نسخه‌ی اول فقط خودش را جابه‌جا می‌کرد، نه کپی). نسخه‌ای که خودش را کپی می‌کرد از Ray Tomlinson بود، و آن نسخه را معمولاً «اولین کرم کمپیوتری» (worm) می‌دانند. برای همین ویدیو با «Often called …» (اغلب… نامیده می‌شود) شروع می‌شود، نه «was the first».
- **Reaper:** برنامه‌ای که Creeper را پیدا و پاک می‌کرد. سال ۱۹۷۲ و نویسنده‌اش Ray Tomlinson ذکر می‌شود؛ مدرک‌های آن دوره ناقص‌اند (ویکی‌پدیا هم برای بخشی از آن «citation needed» دارد). ویدیو سال را نمی‌گوید و فقط می‌گوید «Then Ray Tomlinson wrote Reaper».
- **«اولین آنتی‌ویروس»:** بستگی به تعریف «آنتی‌ویروس» دارد (SANS هم همین را می‌گوید). ویدیو می‌گوید «often called the first antivirus».
- **همان Ray Tomlinson:** همان مهندسی که اولین ایمیل بین دو کمپیوتر را در ۱۹۷۱ فرستاد (منابع قسمت ۶).
- **۴۵۰٬۰۰۰ در روز:** AV-TEST می‌نویسد «over 450,000 new malicious programs (malware) and potentially unwanted applications (PUA)» هر روز ثبت می‌کند. عدد گرد شده و شامل «برنامه‌های ناخواسته» هم هست؛ برای همین ویدیو می‌گوید «malicious or unwanted» و روی صفحه «SOURCE: AV-TEST» نوشته شده. تعداد روزانه در گزارش‌های مختلف فرق می‌کند.
- **تصاویر:** Creeper به شکل حشره (caterpillar) و Reaper به شکل ربات با تور پروانه‌گیری، شخصیت‌های خیالی‌اند؛ کاغذ چاپگر و پیام آن نمایشی است. آدم‌ها بدون چهره کشیده شده‌اند و نام و لوگوی هیچ شرکتی روی دستگاه‌ها نیست.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
