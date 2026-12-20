# TechQissa، قسمت ۴: The First YouTube Video

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۴۳ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-youtube-video.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان دقیق هر جمله‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد. نام «Jawed Karim» برای گوینده به شکل «Jahwed Kareem» نوشته شده تا درست تلفظ شود؛ زیرنویس املای درست را نشان می‌دهد.
- `audio/align.py`: مکث‌های داخل هر جمله را پیدا می‌کند تا زیرنویس دقیق‌تر با صدا جلو برود.
- `audio/mix.py`: افکت‌ها (صدای فیل، پرنده‌های باغ‌وحش، بوق ضبط دوربین، سوت کشویی برای خرطوم، تایپ کیبورد، جیرجیرک، صندوق پول) و یک موسیقی آرام می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk، Playfair Display و VT323، با مجوز SIL Open Font License

در `scene.html`، جدول `WORDFIX` زمان چند کلمه را دستی تعیین می‌کند. گوینده «really, really, really» را پشت هم و بی‌مکث می‌خواند و عددها («$1.65 billion»، «350 million») را با هجاهای زیاد، برای همین تقسیم خودکار زمان بین کلمه‌ها اینجا دقیق نبود.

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

پیشنهاد: چهارشنبه ۲۳ دسمبر (برنامه‌ی دوشنبه، چهارشنبه، جمعه).

## متن آپلود در یوتیوب

**عنوان:**
```
The First YouTube Video Was About Elephants 🐘
```

**توضیحات کوتاه:**
```
The very first video on YouTube is just 19 seconds long, and it's all about elephants. 🐘 On April 23, 2005, co-founder Jawed Karim uploaded "Me at the zoo," filmed at the San Diego Zoo. Today it has more than 350 million views.

Stories behind the technology we use every day. Subscribe for more!

#shorts #techhistory #youtube #internethistory #elephants
```

**توضیحات بلند، همراه با منابع (اختیاری):**
```
On April 23, 2005, Jawed Karim, one of YouTube's three co-founders, uploaded a 19-second video called "Me at the zoo." His friend Yakov Lapitsky filmed it at the San Diego Zoo. Karim stands in front of the elephants and says the cool thing about them is that they have "really, really, really long trunks."

At the time, YouTube was brand new. Its web address had gone live on February 14, 2005, and the site didn't officially launch until December 2005. In October 2006, Google announced it would buy YouTube for $1.65 billion in stock.

"Me at the zoo" is still on YouTube today, and it has been watched more than 350 million times.

TechQissa: stories behind the technology we use every day.

Sources: Wikipedia; Time; Guinness World Records; NPR; eWeek.

#shorts #techhistory #youtube #internethistory #elephants
```

**برچسب‌ها (Tags):**
```
first youtube video, Me at the zoo, Jawed Karim, YouTube history, San Diego Zoo, elephants, internet history, tech history, Google buys YouTube, 2005
```

**نظر برای Pin کردن:**
```
What's the first YouTube video you remember watching? 🐘
```

## درستی مطالب

- «Me at the zoo» در ۲۳ اپریل ۲۰۰۵ آپلود شد. Jawed Karim (یکی از سه بنیان‌گذار یوتیوب، همراه با Chad Hurley و Steve Chen) در آن جلوی فیل‌های باغ‌وحش سن‌دیگو ایستاده است. فیلم را دوستش Yakov Lapitsky گرفته است.
- طول ویدیو ۱۹ ثانیه است (Wikipedia و ABC7). چند سایت ۱۸ ثانیه نوشته‌اند؛ ویدیو با رقم رایج‌تر، ۱۹، رفته است.
- جمله‌ی «really, really, really long trunks» از خود ویدیو است (متن کامل آن در Wikisource و Time آمده).
- «brand-new website»: نشانی youtube.com در ۱۴ فبروری ۲۰۰۵ فعال شد، نسخه‌ی آزمایشی عمومی در می ۲۰۰۵ آمد و راه‌اندازی رسمی در ۱۵ دسمبر ۲۰۰۵ بود.
- گوگل در ۹ اکتوبر ۲۰۰۶ خرید یوتیوب را به ۱.۶۵ میلیارد دالر (به صورت سهام) اعلام کرد؛ یعنی حدود یک سال و نیم بعد از آپلود ویدیو.
- تعداد بازدید: حدود ۳۵۵ میلیون در اپریل ۲۰۲۵ و بیش از ۳۷۶ میلیون در نوامبر ۲۰۲۵ (Guinness World Records). ویدیو با احتیاط می‌گوید «more than 350 million».
- Jawed Karim و دو بنیان‌گذار دیگر بدون چهره کشیده شده‌اند و صحنه‌ی باغ‌وحش یک نقاشی کلی است، نه تصویری از ویدیوی واقعی. پخش‌کننده‌ی ویدیو و صفحه‌ی آپلود هم طرح‌های ساده‌اند و لوگوی یوتیوب و گوگل در آنها نیامده.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
