import yfinance as yf

# دانلود داده قیمت طلا
print("در حال دریافت داده‌ها از یاهو فایننس...")
data = yf.download("GC=F", start="2021-01-01", end="2025-12-31")

# نمایش ۵ سطر اول داده‌ها
print("\n۵ سطر اول داده‌های دریافت شده:")
print(data.head())

# ذخیره داده‌ها در یک فایل اکسل (CSV) برای استفاده‌های بعدی
data.to_csv("gold_prices.csv")
print("\nفایل با موفقیت ذخیره شد: gold_prices.csv")
