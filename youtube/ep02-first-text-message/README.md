# TechQissa، قسمت ۲: The First Text Message

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۴۱ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-text-message.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان دقیق هر جمله‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد.
- `audio/align.py`: مکث‌های داخل هر جمله را پیدا می‌کند تا زیرنویس دقیق‌تر با صدا جلو برود.
- `audio/mix.py`: افکت‌ها (بوق تلفن‌های قدیمی، کیبورد، باد زمستان، زنگوله، ترقه‌ی جشن، ورق خوردن تقویم) و یک موسیقی آرام با جعبه‌موسیقی می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk، Playfair Display و VT323، با مجوز SIL Open Font License

## ساختن دوباره

```sh
# ۱. صدای گوینده (اختیاری؛ فایلش موجود است). فایل‌های مدل از صفحه‌ی releases پروژه‌ی kokoro-onnx در GitHub
#    (model-files-v1.0: kokoro-v1.0.onnx و voices-v1.0.bin)
pip install kokoro-onnx soundfile
python3 audio/narrate.py <پوشه‌ی مدل> audio af_heart && mv audio/timings.json .
python3 -I audio/align.py audio/narration.wav timings.json timings.js
# ۲. صداگذاری
node render.cjs --cues audio/cues.json
python3 -I audio/mix.py audio/narration.wav audio/cues.json audio/mix.wav
# ۳. ویدیو (به Playwright و ffmpeg نیاز دارد)
node render.cjs
```

## زمان انتشار

موضوع این قسمت کرسمس است، پس باید **پیش از ۲۵ دسمبر** منتشر شود. پیشنهاد: قسمت ۱ روز جمعه ۱۸ دسمبر و این قسمت روز دوشنبه ۲۱ دسمبر.

## متن آپلود در یوتیوب

**عنوان:**
```
The First Text Message Ever Sent Was Just 2 Words 🎄
```

**توضیحات:**
```
On December 3, 1992, 22-year-old engineer Neil Papworth was testing a new messaging system for Vodafone in Newbury, England. Phones had no way to type a text yet, so he typed it on a computer: "Merry Christmas."

The message went to Vodafone director Richard Jarvis, who was at the office Christmas party with an Orbitel 901 phone. Jarvis couldn't text back: sending a text from a phone only became possible in 1993.

Today, people send billions of text messages every single day.

TechQissa: stories behind the technology we use every day.

Sources: Vodafone UK; NPR; History.com; Mobile Phone Museum; CTIA.

#shorts #techhistory #textmessage #sms #christmas
```

**برچسب‌ها (Tags):**
```
first text message, first SMS, Merry Christmas, Neil Papworth, Vodafone, SMS history, text message history, tech history, Orbitel 901, 1992
```

## درستی مطالب

- در ۳ دسمبر ۱۹۹۲، Neil Papworth، مهندس ۲۲ ساله‌ی شرکت Sema Group که برای Vodafone کار می‌کرد، در نیوبری انگلستان سیستم پیام کوتاه (SMS) را آزمایش می‌کرد. او «Merry Christmas» را با کمپیوتر تایپ کرد، چون آن زمان با تلفن نمی‌شد پیام نوشت.
- گیرنده Richard Jarvis، از مدیران Vodafone، بود که در جشن کرسمس دفتر بود و تلفن Orbitel 901 داشت؛ یک تلفن «قابل حمل» حدود ۲ کیلوگرامی. عنوان دقیق شغل او در منابع کمی فرق دارد، برای همین ویدیو فقط می‌گوید «director».
- Jarvis نمی‌توانست جواب بدهد. فرستادن پیام از خود تلفن از سال ۱۹۹۳ ممکن شد (با تلفن‌های Nokia).
- جمله‌ی «billions of messages every single day»: طبق گزارش سالانه‌ی CTIA، فقط در امریکا در سال ۲۰۲۴ حدود ۲.۲ تریلیون پیام SMS و MMS رد و بدل شد؛ یعنی روزانه حدود ۶ میلیارد پیام، تنها در امریکا و بدون حساب WhatsApp و برنامه‌های مشابه.
- یک نکته: Dave Pearce، که آن زمان مدیر محصول SMS در Vodafone بود، می‌گوید پیش از آن، در مرحله‌ی ساختن سیستم، مهندسی به نام Ian Harris یک پیام آزمایشی فرستاده بود. با این حال، همه‌جا، از جمله خود Vodafone، «Merry Christmas» را اولین SMS می‌دانند.
- آدم‌ها، ساختمان و تلفن‌ها نقاشی ساده‌اند و چهره‌ی هیچ شخص واقعی کشیده نشده. تلفن جشن فقط شبیه Orbitel است و نشان تجاری هیچ شرکتی در ویدیو نیست.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
