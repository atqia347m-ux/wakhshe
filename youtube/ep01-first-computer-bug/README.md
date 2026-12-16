# TechQissa، قسمت ۱: The First Computer Bug

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۴۵ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-computer-bug.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان دقیق هر جمله‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد.
- `audio/align.py`: مکث‌های داخل هر جمله را پیدا می‌کند تا زیرنویس دقیق‌تر با صدا جلو برود.
- `audio/mix.py`: افکت‌ها (ماشین‌تحریر، تق‌تق رله‌ها، آژیر، مهر، زنگ) و یک موسیقی آرام می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk، Playfair Display، Courier Prime و Caveat، با مجوز SIL Open Font License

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

## متن آپلود در یوتیوب

**عنوان:**
```
The First Computer Bug Was a Real Bug 🐛
```

**توضیحات:**
```
On September 9, 1947, the team running Harvard's Mark II computer tracked a problem down to Relay #70, Panel F. Inside was a moth. They taped it into the logbook and wrote: "First actual case of bug being found."

Engineers had been calling glitches "bugs" since the 1870s. This time, the bug was real. Grace Hopper, who worked on the team, loved telling this story, and the logbook page with the moth is now at the Smithsonian.

TechQissa: stories behind the technology we use every day.

Sources: Smithsonian National Museum of American History; Computer History Museum.

#shorts #techhistory #computerhistory #programming #gracehopper
```

**برچسب‌ها (Tags):**
```
first computer bug, computer bug, moth, Harvard Mark II, Grace Hopper, tech history, computer history, debugging, programming history
```

## درستی مطالب

- تاریخ ۹ سپتامبر ۱۹۴۷، رله‌ی شماره‌ی ۷۰ در پنل F و جمله‌ی «First actual case of bug being found» با صفحه‌ی دفترچه‌ی ثبت که در موزه‌ی اسمیتسونین نگهداری می‌شود مطابقت دارد.
- کلمه‌ی «bug» برای خرابی، دست‌کم از دهه‌ی ۱۸۷۰ میان مهندسان رایج بود (مثلاً در نامه‌ی ادیسون در سال ۱۸۷۸).
- گریس هاپر (۱۹۰۶ تا ۱۹۹۲) در تیم Mark II کار می‌کرد و این داستان را زیاد تعریف می‌کرد. احتمالاً یادداشت دفترچه را خودش ننوشته است؛ برای همین ویدیو هم چنین ادعایی نمی‌کند.
- چهره‌ی هیچ شخص واقعی کشیده نشده و ساعت یادداشت دفترچه هم نشان داده نشده، چون منبع محکمی برایش پیدا نشد.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
