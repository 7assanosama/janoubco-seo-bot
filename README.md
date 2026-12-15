# Janoubco SEO Bot

An open-source Python SEO automation bot with Google Sheets integration and a desktop interface.

---

## English Documentation

### Overview
**Janoubco SEO Bot** is a Windows-friendly desktop automation tool built with Python, Selenium, and PySimpleGUI. It reads target keywords and URLs from a Google Sheet, searches Google using Chrome, locates the target link across search result pages, and visits either the matching link or a fallback random result.

### Main Features
- Simple desktop GUI (`PySimpleGUI`) to input the Google Sheet URL.
- Google Sheets integration via CSV export (no Google API key required for shared sheets).
- Automated Chrome browser control with `chromedriver-autoinstaller` and `selenium`.
- Configurable target domain validation via `TARGET_DOMAIN` (defaults to `janoubco`).
- Exports fallback random visited URLs to `random urls.xlsx`.

### Requirements
- Windows 10 / 11 (or any OS with Python 3.8+ and Google Chrome installed)
- Python 3.8+
- Google Chrome browser

### Installation & First-Time Setup
1. Clone or download this repository.
2. **Option A (Windows Batch):** Double-click `التشغيل لأول مره\التشغيل لأول مره.bat`.
3. **Option B (Manual):** Open a terminal in the project root and run:
   ```bash
   pip install -r requirements.txt
   ```

### How to Run
- **Windows:** Double-click `Main.bat`.
- **Command Line:**
  ```bash
  cd codes
  python main.py
  ```
Paste your Google Sheet URL into the GUI window and click **Go**.

### Google Sheets Integration
1. Make sure your Google Sheet is shared as **"Anyone with the link can view"**.
2. Your sheet **must** contain these exact column headers:
   - `الكلمات` — Search keywords.
   - `الرابط المطلوب الدخول إلية ` — Target URL to visit (note the trailing space in the header).
   - `إذا ما حصل نفس الرابط (1=يوقف بحث في الكلمة 2= يدخل في اي راط يحصله)` — Fallback behavior (`1` = stop searching for that keyword, `2` = visit a random result URL).

### Configuration
- **`TARGET_DOMAIN`** (optional environment variable): Defaults to `janoubco`. Set it to your own domain before running, or set it to an empty string (`TARGET_DOMAIN=`) to disable domain validation.

### Troubleshooting
- **Check your internet connection / `pd.read_csv` error:** Ensure the Google Sheet is publicly viewable by link and the URL is valid.
- **ChromeDriver issues:** Ensure Google Chrome is installed and up to date; `chromedriver-autoinstaller` will download a matching driver automatically.
- **PySimpleGUI license prompt:** `PySimpleGUI` v5+ may prompt for a license key; if needed, install a 4.x release (`pip install "PySimpleGUI>=4.60.0,<5.0.0"`).

### Known Limitations
- Google Search DOM selectors (`//*[@id="botstuff"]/div/div[2]`) may change over time or trigger CAPTCHAs on frequent automated queries.
- Hardcoded User-Agent string in `codes/main.py`.
- Output file `random urls.xlsx` is written inside the `codes/` directory when launched via `Main.bat`.

### License
This project is licensed under the [MIT License](LICENSE).

---

## التوثيق باللغة العربية

### نظرة عامة
**Janoubco SEO Bot** هو أداة أتمتة مفتوحة المصدر بلغة Python بواجهة سطح مكتب (`PySimpleGUI`) وتكامل مع جداول بيانات Google (Google Sheets). يقوم البرنامج بقراءة الكلمات المفتاحية والروابط المستهدفة من جدول Google، والبحث عنها في Google عبر متصفح Chrome، وزيارة الرابط المطلوب أو رابط عشوائي بديل عند عدم العثور عليه.

### المميزات الرئيسية
- واجهة رسومية بسيطة لإدخال رابط جدول Google.
- تكامل مباشر مع Google Sheets بصيغة CSV دون الحاجة لمفاتيح API.
- تشغيل تلقائي لمتصفح Chrome مع تثبيت `chromedriver` تلقائياً.
- إمكانية تخصيص النطاق المستهدف عبر متغير البيئة `TARGET_DOMAIN` (القيمة الافتراضية `janoubco`).
- حفظ الروابط العشوائية التي تمت زيارتها في ملف `random urls.xlsx`.

### المتطلبات
- نظام Windows 10 / 11 (أو أي نظام يدعم Python 3.8+ ومتصفح Chrome)
- Python 3.8 أو أحدث
- متصفح Google Chrome

### التثبيت والتشغيل لأول مرة
1. قم بتحميل المشروع أو استنساخه.
2. **الطريقة الأولى (تلقائي):** شغّل الملف `التشغيل لأول مره\التشغيل لأول مره.bat`.
3. **الطريقة الثانية (يدوي):** افتح موجه الأوامر في مجلد المشروع ونفّذ:
   ```bash
   pip install -r requirements.txt
   ```

### طريقة التشغيل
- **عبر Windows:** شغّل ملف `Main.bat`.
- **عبر سطر الأوامر:**
  ```bash
  cd codes
  python main.py
  ```
الصق رابط جدول Google في النافذة ثم اضغط **Go**.

### إعداد جدول Google Sheets
1. تأكد من مشاركة الجدول بصلاحية **"أي شخص لديه الرابط يمكنه العرض"**.
2. يجب أن يحتوي الجدول على الأعمدة التالية **بالنص الدقيق**:
   - `الكلمات` — الكلمات المفتاحية للبحث.
   - `الرابط المطلوب الدخول إلية ` — الرابط المطلوب زيارته (مع الانتباه للمسافة في نهاية اسم العمود).
   - `إذا ما حصل نفس الرابط (1=يوقف بحث في الكلمة 2= يدخل في اي راط يحصله)` — السلوك عند عدم العثور على الرابط (`1` لإيقاف البحث، `2` للدخول في رابط عشوائي).

### التخصيص
- **`TARGET_DOMAIN`** (متغير بيئة اختياري): قيمته الافتراضية `janoubco`. يمكنك تغييره إلى اسم نطاقك أو تركه فارغاً لتعطيل التحقق من النطاق.

### الترخيص
هذا المشروع مرخص بموجب [رخصة MIT](LICENSE).
