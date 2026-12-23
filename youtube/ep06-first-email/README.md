# TechQissa، قسمت ۶: The First Email

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۴۳٫۸ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-email.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان شروع و پایان هر کلمه‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`، سرعت ۰٫۸)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد و زمان هر کلمه را از خود مدل می‌گیرد (توضیح پایین).
- `audio/align.py`: هر کلمه را به بخش شنیدنی‌اش می‌بُرد و مکث‌های بین عبارت‌ها را پیدا می‌کند.
- `audio/mix.py`: افکت‌ها (تق تق کلیدها، زنگ رسیدن نامه، چرخش عددهای سال، برخورد @، شمارنده، جلوه‌های گذر بین صحنه‌ها) و یک موسیقی آرام می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk و Playfair Display، با مجوز SIL Open Font License

## چه چیزی نسبت به قسمت ۵ بهتر شد

- **رنگ:** قسمت‌های ۱ تا ۵ همه سرمه‌ای بودند. حالا هر صحنه دنیای رنگی خودش را دارد: بنفش و صورتی (قلاب)، نارنجی و زرد (۱۹۷۱)، بنفش تیره (کلیدها)، آبی (علامت @)، سبز (۳۰۰ میلیارد). بین صحنه‌ها یک دایره‌ی رنگی باز می‌شود. سرمه‌ای فقط در لوگوی آخر می‌ماند.
- **سرعت صدا:** سرعت گوینده از ۱٫۰ به ۰٫۸ رسید، یعنی حدود ۱۴۴ کلمه در دقیقه به جای ۱۸۸ (هر دو از فایل‌های `timings.json` شمرده شده؛ حدود ۲۳٪ آهسته‌تر). ویدیو به همین دلیل ۴۳٫۸ ثانیه شد.
- **هماهنگی زیرنویس:** رنگ زرد کلمه‌ی در حال گفتن اکنون دقیقاً با صدا می‌رود. قبلاً زمان هر کلمه را از روی تعداد حرف‌ها حدس می‌زدیم و گاهی تا ۰٫۷ ثانیه خطا داشت. حالا زمان را خود مدل Kokoro می‌دهد.
- **بلندی افکت‌ها:** بلندترین افکت‌ها (در پنجره‌های ۵۰ میلی‌ثانیه‌ای سنجیده شد) حدود ۵ تا ۷ دسیبل پایین‌تر از میانه‌ی صدای گوینده‌اند، و بیشترشان بیشتر از این. بلندی کل ویدیو هنوز حدود -14 LUFS است، که سطح استاندارد یوتیوب و تیک‌تاک است. (پایین بردن کل صدا فقط ویدیو را از ویدیوهای دیگر داخل فید ساکت‌تر می‌کند.)
- **جزئیات:** رقم «۱» در تابلوی سال ۱۹۷۱ با پایه کشیده شده تا شبیه «۴» خوانده نشود؛ نامه‌ی علامت‌سؤال‌دار روی کاور اول؛ آدم و برچسب نام Ray Tomlinson؛ چیدمان صحنه‌ها بر اساس ناحیه‌ی امن تیک‌تاک (دکمه‌های سمت راست و متن پایین).

در `scene.html` جدول `WORDFIX` برای دستی کردن زمان کلمه‌ها هست، ولی لازم نشد و خالی است.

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
# ۳. ویدیو (به Playwright و ffmpeg نیاز دارد)
node render.cjs
```

`narrate.py` بار اول در پوشه‌ی مدل فایل `kokoro-v1.0-timed.onnx` را می‌سازد: همان مدل Kokoro با یک خروجی اضافه (مدت هر صدا که خود مدل پیش‌بینی می‌کند، به فریم). صدا با خروجی عادی مدل دقیقاً یکی است (بیت به بیت مقایسه شد)؛ فقط زمان‌بندی کلمه‌ها را هم می‌دهد. برای این کار بسته‌ی `onnx` لازم است.

## زمان انتشار

پیشنهاد: تیک‌تاک جمعه ۲۵ دسمبر (کرسمس؛ قسمت ۵ چهارشنبه ۲۳ دسمبر در تیک‌تاک می‌رود)، و یوتیوب دوشنبه ۲۸ دسمبر (قسمت ۵ جمعه ۲۵ دسمبر در یوتیوب می‌رود).

## متن آپلود در یوتیوب

**عنوان:**
```
Nobody Knows What the First Email Said ✉️
```

**توضیحات کوتاه:**
```
Nobody knows what the first email said. ✉️ Not even the man who sent it. In 1971, engineer Ray Tomlinson sent a message between two computers sitting side by side, and he picked the @ sign for the address. Today, over 300 billion emails are sent and received every day.

Stories behind the technology we use every day. Subscribe for more!

#shorts #techhistory #email #inventions #history
```

**توضیحات بلند، همراه با منابع (اختیاری):**
```
In 1971, Ray Tomlinson, an engineer at the research company BBN in Cambridge, Massachusetts, sent the first email between two computers on a network. He combined two programs he knew well: SNDMSG, which let users of the same computer leave messages for each other, and CPYNET, which could copy files from one computer to another across the ARPANET. The two computers sat side by side in the same room.

Nobody kept the text of that first message, and Tomlinson himself did not remember it exactly. He said it was something like "QWERTYUIOP", the top row of letters on a keyboard, so we say it was probably that.

To separate a person's name from the name of their computer, he chose the @ sign. It reads naturally as "user at host", and almost nothing else on a computer was using it. He built all of this on his own, because it seemed like a neat idea.

Today, more than 300 billion emails are sent and received every day (Radicati Group, 2024).

TechQissa: stories behind the technology we use every day.

Sources: Lemelson-MIT; Wikipedia; EBSCO Research Starters; Computing History (UK); Guinness World Records; NPR; The Register; Smithsonian Magazine; InfoWorld; Radicati Group, Email Statistics Report 2024-2028.

#shorts #techhistory #email #inventions #history
```

**برچسب‌ها (Tags):**
```
first email, history of email, Ray Tomlinson, at sign, @ symbol, ARPANET, BBN, SNDMSG, tech history, inventions, 1971
```

**نظر برای Pin کردن:**
```
What was the first email you ever sent? ✉️
```

**متن تیک‌تاک:**
```
Nobody knows what the first email said. Not even the man who sent it. ✉️ #techhistory #email #history #didyouknow #tech
```

در تیک‌تاک این‌ها را هم یادتان نرود: گزینه‌ی «AI-generated content» را روشن کنید (صدای گوینده ساختگی است)، و عکس روی ویدیو (cover) را از حدود ثانیه‌ی ۴٫۵ انتخاب کنید که عنوان، نامه‌ی علامت‌سؤال‌دار، آدم کنار حباب فکر و زیرنویس «who sent it.» هر چهار با هم دیده می‌شوند.

## درستی مطالب

- Ray Tomlinson مهندس (برنامه‌نویس) شرکت BBN در کمبریج ماساچوست بود و در ۱۹۷۱ اولین ایمیل بین دو کمپیوتر روی شبکه را فرستاد. تاریخ دقیق روز معلوم نیست (منابع پاییز ۱۹۷۱ را می‌نویسند)، برای همین ویدیو فقط می‌گوید «In 1971».
- او دو برنامه‌ی SNDMSG و CPYNET را به هم وصل کرد تا پیام از یک کمپیوتر به کمپیوتر دیگر روی ARPANET برسد. اولین پیام بین دو کمپیوتری رفت که «کنار هم» در یک اتاق بودند (یک منبع دو PDP-10 را نام می‌برد). نوع دستگاه‌ها را در ویدیو نگفته‌ایم و تصویر کمپیوترها یک طرح کلی است، نه مدل واقعی.
- متن اولین پیام ثبت نشده و خود Tomlinson آن را دقیق یادش نبود؛ او گفت «something like QWERTYUIOP» (چیزی شبیه این). بعضی جاها (مثلاً Guinness) آن را قطعی نوشته‌اند و ویکی‌پدیا هشدار می‌دهد که این جمله اغلب اشتباه نقل می‌شود. برای همین ویدیو می‌گوید «probably» (احتمالاً) و فقط «ردیف بالای کیبورد» را نام می‌برد.
- علامت @: او آن را انتخاب کرد چون تنها نشانه‌ای بود که معنی «در» (at، یعنی یک جا) می‌دهد و «user at host» خوانده می‌شود، و تقریباً در کمپیوترها جای دیگری به کار نمی‌رفت. جمله‌ی ویدیو («It means "at": a person, at a computer») ساده‌شده‌ی همین است.
- «He built it just because it seemed like a neat idea»: ویکی‌پدیا می‌نویسد او این کار را به ابتکار خودش و چون «ایده‌ی جالبی به نظر می‌رسید» دنبال کرد.
- ایمیل بین کاربران یک کمپیوتر مشترک قبل از او هم بود (مثلاً CTSS MAIL در ۱۹۶۵). کار Tomlinson اولین ایمیل بین دو کمپیوتر روی شبکه بود؛ ویدیو هم فقط همین را می‌گوید («a message between two computers»).
- جمله‌ی معروف «Don't tell anyone! This isn't what we're supposed to be working on» را بیشتر منابع به Tomlinson (خطاب به Jerry Burchfiel) نسبت می‌دهند ولی Gizmodo برعکس می‌نویسد. چون منابع با هم نمی‌خوانند، در ویدیو نیامده.
- «over 300 billion emails are sent and received every day»: Radicati Group در گزارش ۲۰۲۴ تا ۲۰۲۸ برای سال ۲۰۲۴ حدود ۳۶۱٫۶ میلیارد ایمیل در روز را می‌نویسد (جدول آن «sent/received» است؛ ۳۴۷٫۳ میلیارد برای ۲۰۲۳). عدد در ویدیو عمداً گردشده و کمتر از آماری است که گزارش می‌دهد.
- نقاشی‌ها ساده‌شده‌اند: آدم‌ها بدون چهره کشیده شده‌اند، نام و لوگوی هیچ شرکتی روی دستگاه‌ها نیست و پیام اول («QWERTYUIOP») فقط نمایشی است.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
