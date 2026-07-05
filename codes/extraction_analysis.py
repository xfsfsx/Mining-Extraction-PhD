# تحلیل داده‌های استخراج معدن
import pandas as pd
import numpy as np

def calculate_efficiency(tonnage, grade, recovery):
    """محاسبه راندمان استخراج"""
    return (tonnage * grade * recovery) / 100

# نمونه داده
data = {
    'نوع ماده معدنی': ['مس', 'آهن', 'طلا'],
    'توناز (تن)': [5000, 8000, 2000],
    'عیار (%)': [2.5, 60, 0.5],
    'بازیابی (%)': [85, 90, 75]
}

df = pd.DataFrame(data)
df['راندمان'] = calculate_efficiency(df['توناز (تن)'], df['عیار (%)'], df['بازیابی (%)'])
print(df)
