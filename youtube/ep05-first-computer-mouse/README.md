# TechQissa، قسمت ۵: The First Computer Mouse

یک ویدیوی Shorts عمودی (۱۰۸۰×۱۹۲۰، ۳۰ فریم، ۳۴٫۷ ثانیه) به زبان انگلیسی، با گوینده، زیرنویس و صداگذاری.

- `first-computer-mouse.mp4`: ویدیوی نهایی، آماده‌ی آپلود
- `scene.html`: کل انیمیشن. اگر با `node render.cjs --serve` باز شود، در مرورگر پخش می‌شود؛ با کلیک، صدا هم پخش می‌شود.
- `render.cjs`: ویدیو، عکس‌های تکی (`--stills`) و فهرست صداها (`--cues`) را می‌سازد.
- `timings.json` و `timings.js`: زمان دقیق هر جمله‌ی گوینده؛ تصویر و زیرنویس با این زمان‌ها هماهنگ می‌شوند.
- `audio/narration.wav`: صدای گوینده (Kokoro، صدای `af_heart`)
- `audio/narrate.py`: صدای گوینده را از متن می‌سازد. Kokoro نام «Engelbart» را «EN-jil-bart» می‌خواند؛ برای همین تلفظ این یک کلمه مستقیم به شکل واج‌ها (`ˈɛŋɡəlbˌɑːɹt`) داده شده و زیرنویس املای درست را نشان می‌دهد.
- `audio/align.py`: مکث‌های داخل هر جمله را پیدا می‌کند تا زیرنویس دقیق‌تر با صدا جلو برود.
- `audio/mix.py`: افکت‌ها (تق تق چوب، کلیک موس، غلتیدن چرخ‌ها، جیک موش واقعی، سکه، دست زدن حاضران، مهر «منقضی»، ورق‌خوردن عددهای سال و جلوه‌های گذر بین صحنه‌ها) و یک موسیقی آرام می‌سازد، با صدای گوینده میکس می‌کند و بلندی صدا را برای یوتیوب (حدود -14 LUFS) تنظیم می‌کند.
- `fonts/`: فونت‌های Space Grotesk، Playfair Display و VT323، با مجوز SIL Open Font License

در `scene.html` جدول `WORDFIX` برای دستی کردن زمان کلمه‌ها هست، ولی این بار لازم نشد و خالی است. چند ویژگی تازه نسبت به قسمت ۴: حرکت آرام نزدیک‌شدن دوربین در هر صحنه، یک لایه‌ی خیلی ظریف دانه‌دانه (grain) که از نوارنوار شدن رنگ‌ها بعد از فشرده‌سازی جلوگیری می‌کند، و ویدیوی کوتاه‌تر (۳۴٫۷ ثانیه به جای ۴۳).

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

پیشنهاد: تیک‌تاک فردا چهارشنبه ۲۳ دسمبر (قسمت ۴ در تیک‌تاک پوست شده است)، و یوتیوب جمعه ۲۵ دسمبر، چون قسمت ۴ چهارشنبه در یوتیوب می‌رود (برنامه‌ی دوشنبه، چهارشنبه، جمعه).

## متن آپلود در یوتیوب

**عنوان:**
```
The First Computer Mouse Was Made of Wood 🖱️
```

**توضیحات کوتاه:**
```
The very first computer mouse was a small wooden block with one button and two wheels. 🖱️ Douglas Engelbart and Bill English built it in 1964, and Engelbart showed it to the world in 1968. But he never earned a cent from it: his employer owned the patent, and it expired in 1987, before mice were on every desk.

Stories behind the technology we use every day. Subscribe for more!

#shorts #techhistory #computermouse #inventions #history
```

**توضیحات بلند، همراه با منابع (اختیاری):**
```
In 1964, Douglas Engelbart's team at SRI (then called the Stanford Research Institute) built the first computer mouse. Engineer Bill English made it: a small wooden block with one button on top and two metal wheels underneath, one for each direction. The cord came out of the back like a tail, so the team started calling it a "mouse."

On December 9, 1968, Engelbart showed the mouse to the world in a live demo in San Francisco. The demo was later nicknamed "the mother of all demos."

The patent (US 3,541,541, "X-Y position indicator for a display system") was filed in 1967 and granted in 1970. It belonged to SRI, and Engelbart received no royalties from it. The patent expired in 1987, before mice were on every desk.

TechQissa: stories behind the technology we use every day.

Sources: SRI International; Computer History Museum; Engineering and Technology History Wiki (ETHW); Smithsonian Magazine; Wikipedia; Scientific American.

#shorts #techhistory #computermouse #inventions #history
```

**برچسب‌ها (Tags):**
```
first computer mouse, computer mouse history, Douglas Engelbart, Bill English, mother of all demos, SRI, wooden mouse, tech history, inventions, 1968
```

**نظر برای Pin کردن:**
```
What was the first computer mouse you ever used? 🖱️
```

**متن تیک‌تاک:**
```
The first computer mouse was made of wood, and its inventor never earned a cent from it. 🖱️ #techhistory #computermouse #history #didyouknow #tech
```

در تیک‌تاک این‌ها را هم یادتان نرود: گزینه‌ی «AI-generated content» را روشن کنید (صدای گوینده ساختگی است)، و عکس روی ویدیو (cover) را از حدود ثانیه‌ی ۳ انتخاب کنید که عنوان و موس چوبی و زیرنویس «was made of wood.» هر سه دیده می‌شوند.

## درستی مطالب

- نمونه‌ی اولیه‌ی موس را Bill English برای تیم Douglas Engelbart در SRI ساخت: یک بلوک چوبی کوچک با یک دکمه و دو چرخ فلزی عمود بر هم (Computer History Museum؛ جنس چوب را ردوود نوشته و ساخته‌ی کارگاه SRI می‌داند).
- سال ساخت: موزه‌ی تاریخ کمپیوتر شیء را به ۱۹۶۴ نسبت می‌دهد، ولی ETHW و چند منبع دیگر ۱۹۶۳ تا ۱۹۶۴ نوشته‌اند. ویدیو با تاریخ موزه رفته است («In 1964»).
- نام «mouse»: سیم از پشت دستگاه مثل دم بیرون می‌آمد (ETHW).
- نمایش عمومی: ۹ دسمبر ۱۹۶۸ در کنفرانس Fall Joint Computer Conference در سان‌فرانسیسکو. لقب «the mother of all demos» را بعدها (۱۹۹۴، Steven Levy) روی آن گذاشتند؛ ویدیو درست می‌گوید «now called».
- پتنت US 3,541,541 («X-Y position indicator for a display system»): ثبت ۲۱ جون ۱۹۶۷، صدور ۱۹۷۰ (۱۷ نوامبر ۱۹۷۰ طبق IEEE)، مدت اعتبار ۱۷ سال، پایان ۱۹۸۷. صاحب پتنت SRI بود و در متن ویدیو برای همین نوشته‌ایم «the patent» نه «his patent».
- «never earned a cent» یعنی Engelbart از موس حق‌الامتیاز (royalty) نگرفت (Smithsonian Magazine). او کارمند حقوق‌بگیر SRI بود و SRI صاحب پتنت بود. این جمله نمی‌گوید که او از کارش هیچ جایزه یا درآمد دیگری نداشت.
- «by the time mice were on every desk» ساده‌سازی است: پتنت ۱۹۸۷ تمام شد و موس در دهه‌ی ۱۹۹۰ روی همه‌ی میزها آمد، ولی استفاده از آن از چند سال قبل‌تر شروع شده بود.
- ادعای رایج «اپل ۴۰ هزار دالر به SRI پرداخت» منبع دست اول ندارد و در ویدیو نیامده.
- نقاشی‌ها ساده‌شده‌اند: رنگ دکمه و جزئیات بدنه‌ی موس چوبی، صحنه‌ی سالن و تصویر روی پرده‌ی نمایش ۱۹۶۸ طرح کلی‌اند، نه عکس واقعی. افراد بدون چهره کشیده شده‌اند و لوگوی هیچ شرکتی در ویدیو نیست.

## مجوزها

- صدای گوینده با مدل Kokoro-82M ساخته شده که مجوز Apache-2.0 دارد و استفاده‌ی تجاری از آن آزاد است.
- فونت‌ها: SIL Open Font License (متن مجوزها در پوشه‌ی `fonts/` است)
- تصاویر، افکت‌ها و موسیقی همه با کد همین پوشه ساخته شده‌اند.
