# TechQissa، قسمت ۸: The First Digital Camera

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۴۱ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-digital-camera.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان شروع و پایان هر کلمه‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`، سرعت ۰٫۸)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد و زمان هر کلمه را از خود مدل می‌گیرد.
- `audio/align.py`: هر کلمه را به بخش شنیدنی‌اش می‌بُرد و مکث‌های بین عبارت‌ها را پیدا می‌کند.
- `audio/mix.py`: افکت‌ها (شاتر دوربین، شارژ فلش، موتور نوار، «هیس»، شمارنده، چرخش عددها، جلوه‌های گذر بین صحنه‌ها) و یک موسیقی آرام می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk و Playfair Display، با مجوز SIL Open Font License

## چه چیزی نسبت به قسمت ۷ تغییر کرد

قانون تازه: **هر ویدیو با یک سؤال «Did you know …?» شروع می‌شود** و بعد داستان ادامه پیدا می‌کند.

- **سؤال در اولین ثانیه:** گوینده اولین چیزی که می‌گوید این است: «Did you know the first digital camera took 23 seconds to save one photo?» (می‌دانستید اولین دوربین دیجیتال ۲۳ ثانیه طول می‌کشید تا یک عکس را ذخیره کند؟) هم‌زمان برچسب زرد «DID YOU KNOW?» از اولین فریم روی صفحه است. اسم تکنالوژی («digital camera») و یک عدد غافلگیرکننده (۲۳ ثانیه) هر دو در همین جمله‌ی اول هستند.
- **جواب را در صحنه‌ی اول هم می‌بینید:** با گفتن «took 23 seconds» یک شمارنده از ۰ تا ۲۳ ثانیه می‌شمارد، و روی «one photo?» دوربین فلش می‌زند و عکس ذخیره می‌شود. بعد داستان از اول گفته می‌شود: سال ۱۹۷۵، Steve Sasson، هشت پوند، عکس‌های سیاه‌وسفید ۱۰۰×۱۰۰ پیکسلی، مدیرانی که گفتند «جالبه، ولی به کسی نگو»، و امروز دو تریلیون عکس در سال.
- **برچسب نیش و عنوان از ثانیه‌ی صفر:** «TECH STORIES» و عنوان بزرگ «THE FIRST DIGITAL / Camera» از اولین فریم هستند. حدود ثانیه‌ی ۶٫۵ عنوان کوچک می‌شود و تا آخر در قاب بالا می‌ماند. (مثل قسمت ۷)
- **حلقه‌ی بسته:** مدیرها در وسط داستان می‌گویند «That's cute», و آخر ویدیو مهر «NOT SO CUTE» (اصلاً هم جالب نبود) روی همان دوربین قدیمی می‌خورد.
- **رنگ:** هر صحنه دنیای رنگی خودش را دارد: بنفش (سؤال و دوربین)، نارنجی (۱۹۷۵ و ترازو)، سبز-آبی با باران صفر و یک (عکس ۱۰۰×۱۰۰)، قرمز-صورتی (مدیرها)، آبی آسمانی (دو تریلیون عکس) که در جمله‌ی آخر به قرمز-صورتی برمی‌گردد. بین صحنه‌ها یک دایره‌ی رنگی باز می‌شود. سرمه‌ای فقط در لوگوی آخر است.
- **تصویرها:** دوربین کارتونی با نوار کاست و دو حلقه‌ی چرخان؛ شمارنده‌ی ورقه‌ای ثانیه؛ ترازوی آشپزخانه که وزن دوربین را (۰ تا ۸ پوند) نشان می‌دهد؛ عکس قاب‌دار که رنگش می‌رود و سیاه‌وسفید می‌شود، با ذره‌بینی که پیکسل‌های درشت را نشان می‌دهد؛ حباب حرف؛ ایموجی «هیس»؛ گوشی که از آن عکس می‌ریزد؛ حلقه‌ی ۹۴٪.
- **سرعت صدا:** مثل قسمت ۶ و ۷ سرعت Kokoro روی ۰٫۸ است. بخش داستان ۶۷ کلمه‌ی کپشن در ۳۳٫۲ ثانیه است، یعنی حدود ۱۲۱ کلمه در دقیقه (در قسمت ۷ حدود ۱۱۷ بود؛ هر دو از فایل‌های `timings.json` شمرده شده‌اند). چون جمله‌ها کوتاه‌ترند، ویدیو ۴۱ ثانیه شد، یعنی ۱۱ ثانیه کوتاه‌تر از قسمت ۷.
- **افکت‌های تازه:** شاتر دوربین (دو کلیک)، شارژ فلش (سوت بالارونده)، موتور نوار (هنگام شمارش)، «هیس». بقیه از قسمت‌های قبل‌اند.
- **بلندی افکت‌ها:** با همان روش قسمت ۷ سنجیده شد (پنجره‌های ۵۰ میلی‌ثانیه‌ای): میانه‌ی صدای گوینده ‎-21٫۵ dBFS است و بلندترین افکت‌ها (مهر، فنر و صدای فرود دوربین روی ترازو) بین ‎-26٫۴ و ‎-29٫۴ dBFS‌اند، یعنی ۵ تا ۸ دسیبل پایین‌تر. بلندی کل ویدیو ‎-14٫۷ LUFS و اوج صدا ‎-1٫۴ dBFS است (قسمت ۷: ‎-14٫۶ و ‎-1٫۵).
- **ناحیه‌ی امن تیک‌تاک:** تصویرهای اصلی بین ارتفاع ۴۳۰ و ۱۲۵۰ و سمت چپ دکمه‌های راست‌اند؛ زیرنویس بالای متن و دکمه‌های پایین است.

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
# ۳. ویدیو (به Playwright و ffmpeg نیاز دارد؛ حدود ۵ دقیقه)
node render.cjs
```

`narrate.py` بار اول در پوشه‌ی مدل فایل `kokoro-v1.0-timed.onnx` را می‌سازد: همان مدل Kokoro با یک خروجی اضافه (مدت هر صدا که خود مدل پیش‌بینی می‌کند، به فریم). صدا با خروجی عادی مدل دقیقاً یکی است؛ فقط زمان‌بندی کلمه‌ها را هم می‌دهد.

## زمان انتشار

پیشنهاد: تیک‌تاک چهارشنبه ۳۰ دسمبر، و یوتیوب جمعه اول جنوری ۲۰۲۷. (الگوی دوشنبه، چهارشنبه، جمعه؛ اگر اول جنوری را نمی‌خواهید، شنبه ۲ جنوری هم خوب است.)

## متن آپلود در یوتیوب

**عنوان:**
```
Did you know the first digital camera took 23 seconds to save one photo? 📸
```

**توضیحات کوتاه:**
```
Did you know the first digital camera took 23 seconds to save one photo? 📸 In 1975, Kodak engineer Steve Sasson built it. It weighed about eight pounds and took black-and-white photos of just 100 by 100 pixels. Sasson says his bosses told him: "That's cute, but don't tell anyone." Today, people take about 2 trillion photos every year, almost all on phones.

Stories behind the technology we use every day. Subscribe for more!

#shorts #techhistory #digitalcamera #kodak #didyouknow
```

**توضیحات بلند، همراه با منابع (اختیاری):**
```
In 1975, Steven Sasson, an engineer at Eastman Kodak, built the first portable digital camera. It weighed about 8 pounds (3.6 kg), roughly the size of a toaster. Its sensor was a CCD of 100 x 100 pixels (0.01 megapixel), the pictures were black and white, and each one was saved to a cassette tape. Recording a single image took about 23 seconds.

Sasson has said that when he showed it to company managers, the reaction was something like: "That's cute, but don't tell anyone about it." The wording varies a little between interviews. Kodak received a patent for the camera in 1978 but never put that prototype into production. The common claim that Kodak "hid digital photography for 25 years" is an oversimplification: Kodak kept developing digital cameras and sold its first commercial one in 1991. The original prototype is now in the Smithsonian's National Museum of American History.

Today, people take roughly 2 trillion photos every year (2024-25 estimates), and around 94% of them are taken on smartphones.

TechQissa: stories behind the technology we use every day.

Sources: IEEE Spectrum, "The First Digital Camera"; Wikipedia, "Steven Sasson"; PetaPixel, "How Steve Sasson Invented the Digital Camera"; Snopes, "Did Kodak Invent the First Digital Camera?"; TechRadar, "How Kodak invented the digital camera in 1975"; PetaPixel, "The number of photos taken in 2025 is expected to exceed two trillion"; Photutorial, "Photos statistics".

#shorts #techhistory #digitalcamera #kodak #didyouknow
```

**برچسب‌ها (Tags):**
```
first digital camera, Kodak digital camera, Steve Sasson, Steven Sasson, 1975, history of digital photography, CCD sensor, how many photos are taken every year, tech history, did you know
```

**نظر برای Pin کردن:**
```
What was the first digital camera (or phone camera) you ever used? 📸
```

**متن تیک‌تاک:**
```
Did you know the first digital camera took 23 seconds to save one photo? 📸 #techhistory #didyouknow #digitalcamera #kodak #tech
```

در تیک‌تاک این‌ها را هم یادتان نرود: گزینه‌ی «AI-generated content» را روشن کنید (صدای گوینده ساختگی است)، و عکس روی ویدیو (cover) را از حدود ثانیه‌ی ۲٫۳ انتخاب کنید که برچسب TECH STORIES، عنوان بزرگ، برچسب «DID YOU KNOW?»، دوربین و زیرنویس «digital camera» هر پنج با هم دیده می‌شوند.

## درستی مطالب

- **«اولین دوربین دیجیتال»:** مثل بیشتر منابع (IEEE Spectrum، ویکی‌پدیا و دیگران)، دوربینی که Steve Sasson در Kodak ساخت «اولین دوربین دیجیتال» نامیده شده. دقیق‌تر: اولین دوربین دیجیتالِ قابل‌حمل و کامل (با باتری، بدون اتصال به دستگاه دیگر). پیش از آن هم دستگاه‌های تصویربرداری دیجیتال آزمایشگاهی بودند.
- **۱۹۷۵:** اولین عکس‌ها با این دوربین در دسمبر ۱۹۷۵ گرفته شد (منابع روز ۹ یا ۱۲ دسمبر نوشته‌اند؛ ویدیو فقط سال را می‌گوید). Sasson در Kodak مهندس بود.
- **۸ پوند:** حدود ۸ پوند (۳٫۶ کیلوگرم)، منابع همین را نوشته‌اند. ظاهرش در منابع «به اندازه‌ی یک توستر» است. تعداد باتری‌ها بین منابع فرق دارد و در ویدیو نیامده.
- **۱۰۰×۱۰۰ پیکسل:** حسگر CCD ساخت Fairchild با ۱۰٬۰۰۰ پیکسل (۰٫۰۱ مگاپیکسل)، سیاه‌وسفید. ویدیو می‌گوید «black and white, just 100 by 100 pixels».
- **۲۳ ثانیه:** زمان ضبط یک عکس روی نوار کاست. چند منبع (ویکی‌پدیا، TechRadar، PetaPixel) همین عدد را می‌نویسند؛ خواندن دوباره‌ی عکس از نوار و نمایش آن روی تلویزیون هم زمان بیشتری می‌برد. ویدیو فقط می‌گوید «save one photo» (ذخیره‌ی یک عکس).
- **حرف مدیرها:** این جمله خاطره‌ی خود Sasson است (مصاحبه‌ی ۲۰۰۸ با نیویورک‌تایمز که در منابع زیادی نقل شده)، با کمی تفاوت در لفظ. برای همین ویدیو می‌گوید «Sasson says his bosses told him…» (Sasson می‌گوید مدیرانش به او گفتند…). ویدیو نمی‌گوید Kodak عمداً دوربین را پنهان کرد؛ این ادعا بین منابع بحث‌برانگیز و بیش‌ازحد ساده است (Snopes: ترکیبی از واقعیت و افسانه؛ Kodak به ساخت نمونه‌های دیجیتال ادامه داد و اولین محصول تجاریِ دیجیتالش را در ۱۹۹۱ عرضه کرد). فقط می‌گوییم مدیران گفتند «جالبه، ولی به کسی نگو».
- **حق ثبت و موزه:** Kodak برای این دوربین در ۱۹۷۸ پتنت گرفت (US 4,131,919) ولی هیچ‌وقت این نمونه را تولید نکرد. نمونه‌ی اصلی در موزه‌ی تاریخ آمریکای Smithsonian است. این دو در ویدیو نیامده‌اند و فقط در توضیحات بلند یوتیوب هستند.
- **دو تریلیون عکس در سال:** برآوردها: Photutorial حدود ۱٫۹ تریلیون برای ۲۰۲۴ و حدود ۲٫۱ تریلیون برای ۲۰۲۵؛ PetaPixel (۱۸ ژوئن ۲۰۲۵): «انتظار می‌رود از دو تریلیون بگذرد». چون برآورد است، ویدیو می‌گوید «about two trillion» و روی صفحه «2024–25 ESTIMATES» نوشته شده. (آمار دقیق وجود ندارد.)
- **۹۴٪ روی گوشی:** Photutorial برای ۲۰۲۴ حدود ۹۴٪ نوشته (PetaPixel برای ۲۰۲۳ حدود ۹۲٫۵٪). ویدیو می‌گوید «almost all on phones»، با حلقه‌ی ۹۴٪.
- **تصاویر:** دوربین و عکس‌ها طرح کارتونی‌اند و دقیقاً شبیه دوربین واقعی نیستند؛ عکسِ داخل قاب یک پرتره‌ی کارتونی ساخته‌شده با کد است، نه عکس واقعی آن روز. آدم‌ها بدون چهره‌ی واقعی کشیده شده‌اند، و روی دستگاه‌ها و لباس‌ها لوگوی هیچ شرکتی نیست؛ «Kodak» فقط به‌صورت متن در زیرنویس و برچسب نام آمده.

## منابع

- IEEE Spectrum: https://spectrum.ieee.org/first-digital-camera-history
- Wikipedia، Steven Sasson: https://en.wikipedia.org/wiki/Steven_Sasson
- PetaPixel، ماجرای ساخت دوربین: https://petapixel.com/how-steve-sasson-invented-the-digital-camera/
- Snopes (آیا Kodak دوربین را پنهان کرد؟): https://www.snopes.com/fact-check/eastman-kodak-invented-first-digital-camera/
- TechRadar: https://techradar.com/news/cameras/photography-video-capture/how-kodak-invented-the-digital-camera-in-1975-364822
- NBC News: https://www.nbcnews.com/id/wbna9261340
- PetaPixel، شمار عکس‌ها در ۲۰۲۵: https://petapixel.com/2025/06/18/the-number-of-photos-taken-in-2025-is-expected-to-exceed-two-trillion
- Photutorial، آمار عکس: https://photutorial.com/photos-statistics/
- PetaPixel، سهم گوشی‌ها (۲۰۲۳): https://petapixel.com/2023/06/20/almost-all-photos-are-now-taken-on-smartphones-according-to-study

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
