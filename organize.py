import os
import shutil

# ۱. تعریف پوشه‌های مورد نیاز
folders = ['data', 'scripts', 'visuals']

for folder in folders:
    if not os.path.exists(folder):
        os.makedirs(folder)

# ۲. نقشه جابه‌جایی فایل‌های شما (مطابق تصویر)
move_map = {
    'gold_prices.csv': 'data/',
    'gold_data.py': 'scripts/',
    'analyze_gold.py': 'scripts/',
    'train_model.py': 'scripts/',
    'gold_trend_plot.png': 'visuals/',
    'prediction_vs_actual.png': 'visuals/'
}

# ۳. اجرای جابه‌جایی
for file_name, destination in move_map.items():
    if os.path.exists(file_name):
        shutil.move(file_name, destination + file_name)
        print(f"Moved {file_name} to {destination}")

print("\nانجام شد! حالا پوشه‌های سمت چپ را چک کن.")
