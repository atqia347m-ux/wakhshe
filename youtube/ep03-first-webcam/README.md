# TechQissa، قسمت ۳: The First Webcam

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۳۹ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-webcam.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان دقیق هر جمله‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد.
- `audio/align.py`: مکث‌های داخل هر جمله را پیدا می‌کند تا زیرنویس دقیق‌تر با صدا جلو برود.
- `audio/mix.py`: افکت‌ها (خش‌خش تلویزیون، زنگ کلیسا، قدم‌ها، مودم اینترنت دهه‌ی ۹۰، چکش حراج، خاموش شدن مانیتور) و یک موسیقی آرام کافه‌ای می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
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

پیشنهاد: دوشنبه ۲۱ دسمبر (برنامه‌ی دوشنبه، چهارشنبه، جمعه).

## متن آپلود در یوتیوب

**عنوان:**
```
The First Webcam Watched a Coffee Pot ☕
```

**توضیحات کوتاه:**
```
The world's first webcam had one job: watching a coffee pot. In 1991, computer scientists at the University of Cambridge pointed a camera at their coffee pot so they'd stop walking to it for nothing. In 1993 it went on the web, and the world tuned in. ☕

Stories behind the technology we use every day. Subscribe for more!

#shorts #techhistory #webcam #internethistory #coffee
```

**توضیحات بلند، همراه با منابع (اختیاری):**
```
In 1991, computer scientists at the University of Cambridge Computer Laboratory were tired of walking to the coffee pot outside the Trojan Room, only to find it empty. So Quentin Stafford-Fraser and Paul Jardetzky pointed a camera at it and wrote software that showed a small black-and-white picture of the pot on their screens.

In November 1993, the camera was connected to the World Wide Web, and people around the world tuned in to watch a coffee pot. In August 2001, the famous pot sold on eBay for £3,350 (about $4,750), and on August 22, 2001, the camera was switched off for good.

TechQissa: stories behind the technology we use every day.

Sources: University of Cambridge Computer Laboratory; Guinness World Records; The Register; Wikipedia.

#shorts #techhistory #webcam #internethistory #coffee
```

**برچسب‌ها (Tags):**
```
first webcam, Trojan Room coffee pot, coffee pot webcam, University of Cambridge, internet history, tech history, XCoffee, webcam history, 1991, 1993
```

**نظر برای Pin کردن:**
```
Would you have watched a coffee pot online in 1993? ☕
```

## درستی مطالب

- در سال ۱۹۹۱، قهوه‌جوش آزمایشگاه کمپیوتر دانشگاه کمبریج در راهروی بیرون «Trojan Room» بود. کسانی که در جاهای دیگر ساختمان کار می‌کردند، تا آنجا می‌رفتند و گاهی قهوه‌جوش را خالی می‌دیدند.
- Quentin Stafford-Fraser برنامه‌ی نمایش (XCoffee) را نوشت و Paul Jardetzky برنامه‌ی سرور را. دوربین به یک کارت گرفتن تصویر وصل بود و تصویر سیاه‌وسفید ۱۲۸×۱۲۸ پیکسلی روی صفحه‌ی کمپیوترهای آزمایشگاه دیده می‌شد.
- در نوامبر ۱۹۹۳، Daniel Gordon و Martyn Johnson آن را به وب وصل کردند. Guinness World Records هم آن را «اولین وب‌کم» ثبت کرده است.
- دوربین در ۲۲ اگست ۲۰۰۱ برای همیشه خاموش شد. قهوه‌جوش در همان ماه در eBay به ۳۳۵۰ پوند (حدود ۴۷۵۰ دالر) به Spiegel Online فروخته شد.
- نکته: قهوه‌جوشِ فروخته‌شده همان قهوه‌جوش سال ۱۹۹۱ نبود. قهوه‌جوش در این سال‌ها چند بار عوض شده بود و این یکی از ۱۹۹۷ تا ۲۰۰۱ جلوی دوربین بود. ویدیو فقط می‌گوید «the pot»، یعنی قهوه‌جوشی که در وب معروف شد.
- برای تعداد بیننده‌ها رقم دقیقی در دست نیست، برای همین ویدیو فقط می‌گوید «people around the world tuned in».
- ساختمان کمبریج در ویدیو یک نقاشی کلی است، نه ساختمان واقعی آزمایشگاه. لیوانِ پادار نماینده‌ی پژوهشگران است و چهره‌ی هیچ شخص واقعی کشیده نشده. پنجره‌ی مرورگر هم یک نقاشی ساده است؛ نشانی روی آن، نشانی صفحه‌ی قهوه‌جوش در سایت آزمایشگاه کمپیوتر کمبریج است.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
