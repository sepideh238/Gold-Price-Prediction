import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# خواندن داده
df = pd.read_csv("gold_prices.csv", header=[0,1], index_col=0)

# انتخاب قیمت بسته شدن
gold_close = df['Close']

# محاسبه بازده
returns = gold_close.pct_change()

# ساخت ویژگی‌ها (lag)
data = pd.DataFrame()
data['return'] = returns
data['lag1'] = returns.shift(1)
data['lag2'] = returns.shift(2)
data['lag3'] = returns.shift(3)

# حذف مقادیر خالی
data = data.dropna()

# متغیرهای ورودی و خروجی
X = data[['lag1','lag2','lag3']]
y = data['return']

# تقسیم داده
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# ساخت مدل
model = LinearRegression()

# آموزش مدل
model.fit(X_train, y_train)

# پیش‌بینی
predictions = model.predict(X_test)

# ارزیابی
rmse = mean_squared_error(y_test, predictions, squared=False)
r2 = r2_score(y_test, predictions)

print("RMSE:", rmse)
print("R2:", r2)
import matplotlib.pyplot as plt

# تبدیل به سری زمانی برای رسم راحت‌تر
y_test_series = pd.Series(y_test.values, index=y_test.index)
pred_series = pd.Series(predictions, index=y_test.index)

# رسم نمودار
plt.figure(figsize=(10,6))
plt.plot(y_test_series, label='Actual Returns', color='blue')
plt.plot(pred_series, label='Predicted Returns', color='red', alpha=0.7)

plt.title('Actual vs Predicted Returns (Linear Regression)')
plt.xlabel('Date')
plt.ylabel('Return')
plt.legend()
plt.grid(True)

# ذخیره تصویر برای اسلاید
plt.savefig('prediction_vs_actual.png', dpi=300)

print("نمودار مقایسه ذخیره شد: prediction_vs_actual.png")

plt.show()
