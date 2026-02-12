# ✅ قائمة مهام نشر SAEED AI على GitHub

## 🔴 خطوات فورية (قبل أي شيء)

### 1. الأمان (أولوية قصوى)
- [ ] تغيير `JWT_SECRET_KEY` في `.env` (استخدم: `python -c "import secrets; print(secrets.token_hex(32))"`)
- [ ] التأكد من عدم وجود أسرار في الكود
- [ ] مراجعة `security_scanner.py` للتأكد من عدم وجود ثغرات

### 2. الملفات الأساسية
- [ ] نسخ `Dockerfile` إلى مجلد المشروع
- [ ] نسخ `.gitignore` إلى مجلد المشروع
- [ ] نسخ `.env.example` إلى مجلد المشروع
- [ ] نسخ `docker-compose.yml` المحدث
- [ ] إنشاء `web/__init__.py`
- [ ] نسخ `style.css` إلى `web/static/css/`
- [ ] نسخ `main.js` إلى `web/static/js/`
- [ ] إنشاء مجلدات `data/`, `models/`, `keys/`, `logs/` مع `.gitkeep`

### 3. تعديلات الكود
- [ ] تعديل `app.py`: إزالة القيمة الافتراضية لمفتاح JWT
- [ ] تعديل `cli.py`: إصلاح مسار استيراد `web.app`
- [ ] تعديل `database.py`: نقل `get_user_by_username` داخل الكلاس
- [ ] نقل `auth.py` و `usage.py` إلى مجلد `web/`

## 🟡 خطوات مهمة

### 4. اختبار محلي
```bash
# 1. إنشاء بيئة افتراضية
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# 2. تثبيت المتطلبات
pip install -r requirements.txt

# 3. إعداد البيئة
cp .env.example .env
# عدل ملف .env وأضف مفتاح سري قوي

# 4. اختبار التشغيل
python cli.py server
```

### 5. اختبار Docker
```bash
# بناء وتشغيل
docker-compose up --build

# أو في الخلفية
docker-compose up -d --build
```

### 6. إنشاء Repository على GitHub
```bash
# في مجلد المشروع
git init
git add .
git commit -m "Initial commit: SAEED AI System v2.0"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/BASYLYWS_AI_SYSTEM.git
git push -u origin main
```

## 🟢 خطوات اختيارية (للتحسين)

- [ ] إضافة `LICENSE` (MIT مثلاً)
- [ ] إضافة `CONTRIBUTING.md`
- [ ] إضافة `CHANGELOG.md`
- [ ] إنشاء مجلد `tests/` مع اختبارات أساسية
- [ ] إضافة GitHub Actions للـ CI/CD
- [ ] تحديث `README.md` مع صور/شروحات

## ⚠️ تحذيرات مهمة

1. **لا ترفع ملف `.env` أبداً!** (تم إضافته في `.gitignore`)
2. **لا ترفع ملفات `.db` أو `.keras` أو `.pem`!**
3. **اختبر محلياً قبل الرفع**
4. **استخدم مفتاح JWT قوي وعشوائي**

## 🚀 بعد النشر

1. فعل GitHub Actions (إذا أضفتها)
2. أضف وصف للمشروع في GitHub
3. أضف Topics مناسبة: `python`, `flask`, `ai`, `code-generation`, `machine-learning`
4. شارك الرابط!
