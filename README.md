# پومودورو هوشمند (Smart Pomodoro) — مخزن عمومی محتوا و حریم خصوصی

این مخزن عمومی **فقط** شامل فایل‌های عمومی موردنیاز اپلیکیشن **پومودورو هوشمند (`ir.pomoaram.app`)** است و هیچ سورس‌کد یا کلید امنیتی در آن قرار ندارد:

- **صفحه حریم خصوصی (GitHub Pages):** [`docs/index.html`](docs/index.html)
- **تنظیمات و محتوای آنلاین اپ:** [`remote-content/manifest.json`](remote-content/manifest.json)
- **بنرهای تبلیغاتی مستقیم (اسپانسری):** [`remote-content/sponsor-ads.json`](remote-content/sponsor-ads.json) و پوشه `remote-content/sponsor-ads/`

## راهنمای سریع تغییر بنر اسپانسری (بدون آپدیت اپلیکیشن)
1. تصویر بنر جدید با ابعاد `1200×300` (ترجیحاً فرمت `.webp` یا `.jpg`) را در پوشه `remote-content/sponsor-ads/` آپلود کنید.
2. فایل `remote-content/sponsor-ads.json` را ویرایش کرده و آدرس `imageUrl` و `targetUrl` را به‌روزرسانی کنید.
3. برای غیرفعال کردن موقت بنر، مقدار `"sponsorEnabled"` را به `false` تغییر دهید.
4. تغییرات حداکثر ظرف ۱۵ دقیقه روی همه گوشی‌های فعال اعمال می‌شود.
