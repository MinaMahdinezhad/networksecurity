import pandas as pd
from scipy.io import arff

# مسیر فایل ARFF
arff_path = "Training Dataset.arff"

# مسیر فایل CSV خروجی
csv_path = "Network_Data.csv"

# خواندن فایل ARFF
data, meta = arff.loadarff(arff_path)

# تبدیل به DataFrame
df = pd.DataFrame(data)

# بعضی فایل‌های ARFF دارای داده‌های bytes هستند
for column in df.columns:
    if df[column].dtype == object:
        df[column] = df[column].apply(
            lambda x: x.decode("utf-8") if isinstance(x, bytes) else x
        )

# ذخیره به CSV
df.to_csv(csv_path, index=False)

print("ARFF converted to CSV successfully!")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"CSV file: {csv_path}")