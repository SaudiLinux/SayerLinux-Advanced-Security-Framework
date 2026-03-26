# 🚀 SayerLinux Advanced Security Framework (SLF)
### Deep Vulnerability Scanner & Intelligence Engine for .IL Scope

![Developer](https://img.shields.io/badge/Developer-SayerLinux-blue.svg)
![Version](https://img.shields.io/badge/Version-3.5--Ultimate-red.svg)
![Python](https://img.shields.io/badge/Python-3.8+-green.svg)

**SayerLinux Framework (SLF)** هو إطار عمل أمني متطور مصمم خصيصاً لاكتشاف الثغرات العميقة والمخفية في المواقع التي تقع ضمن نطاق `.il`. يتميز الأداة بقدرتها على التخفي التام وتوليد تقارير PDF احترافية مدعومة بصور إثبات (Screenshots).

---

## 🛠️ الميزات البرمجية (Core Features)
*   **Stealth Engine:** تجاوز جدران الحماية (WAF) عبر تزييف الـ IP وتغيير الـ User-Agent بشكل عشوائي.
*   **Deep Crawler:** استخراج المسارات المخفية من ملفات JavaScript والـ Robots.txt والـ Sitemaps.
*   **Intelligence Engine:** اكتشاف الثغرات الزمنية (Time-Based) والسلوكية (Behavioral) مثل SQLi و XSS و LFI.
*   **Automated PoC:** توليد كود الاستغلال (Proof of Concept) تلقائياً لكل ثغرة مكتشفة.
*   **Visual Proof:** التقاط صور للموقع المصاب (Screenshots) تلقائياً.
*   **PDF Reporting:** توليد تقرير أمني منسق يحمل اسم المبرمج SayerLinux.

---

## 📦 التثبيت (Installation)

### 1. المتطلبات (Prerequisites)
تأكد من تثبيت Python 3.8 أو أحدث على نظامك (Linux أو Windows أو MacOS).

### 2. تحميل الأداة (Clone/Download)
قم بتحميل ملفات الأداة في مجلد خاص، ثم افتح الطرفية (Terminal) داخل المجلد.

### 3. تثبيت المكتبات اللازمة
قم بتشغيل الأمر التالي لتثبيت كافة التبعيات البرمجية:
```bash
pip install -r requirements.txt

4. تهيئة محرك التصوير (Playwright Setup)

الأداة تستخدم Playwright لالتقاط صور الإثبات، لذا يجب تثبيت متصفح Chromium الخفي:


playwright install chromium


🚀 التشغيل (Execution)

1. إضافة الأهداف (Targets)

افتح ملف sayer_main.py وقم بإضافة المواقع التي تريد فحصها في قائمة targets_to_hit في نهاية الملف:


targets_to_hit = [
    "https://example-target.il",
    "https://sub.gov.il"
]

2. بدء الفحص (Running)

قم بتشغيل الملف الرئيسي للأداة:


python sayer_main.py


📂 هيكل المشروع (Project Structure)

SayerLinuxFramework/
├── sayer_main.py             # الملف الرئيسي للتشغيل
├── requirements.txt          # مكتبات Python اللازمة
├── README.md                 # هذا الملف (طريقة الاستخدام)
├── core/                     # محركات الأداة
│   ├── stealth.py            # محرك التخفي
│   ├── crawler.py            # محرك الزحف العميق
│   ├── vulnerability_engine.py # محرك الذكاء الاصطناعي
│   └── reporter.py           # محرك التقارير والصور
└── utils/                    # أدوات مساعدة
    └── display.py            # واجهة الأداة والشعار


✉️ التواصل (Contact)

Developer: SayerLinux
Email: SayerLinux1@gmail.com
Note: هذه الأداة مخصصة لأغراض البحث العلمي واختبار الاختراق الأخلاقي فقط.


© 2026 SayerLinux Security Framework. All Rights Reserved.