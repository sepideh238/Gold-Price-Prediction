import pandas as pd
import matplotlib.pyplot as plt

# ۱. خواندن فایلی که در مرحله قبل ساختیم
df = pd.read_csv("gold_prices.csv", header=[0, 1], index_col=0)

# ۲. انتخاب ستون قیمت بسته شدن (Close)
# چون فایل یاهو کمی ساختار پیچیده دارد، این خط آن را ساده می‌کند
gold_close = df['Close']

# ۳. رسم نمودار قیمت طلا
plt.figure(figsize=(10, 6))
plt.plot(gold_close, color='gold', linewidth=2)
plt.title('Gold Price Trend (2021 - 2025)')
plt.xlabel('Date')
plt.ylabel('Price (USD)')
plt.grid(True)

# ۴. ذخیره نمودار به صورت عکس برای اسلاید
plt.savefig('gold_trend_plot.png')
print("نمودار روند قیمت ساخته و ذخیره شد: gold_trend_plot.png")

# نمایش نمودار در سیستم شما
plt.show()
