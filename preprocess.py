import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

# 載入 Kaggle 真實數據
df = pd.read_csv('creditcard.csv')

# 1. 將 Amount 縮放到與 V1-V28 相同的範圍
df['std_amount'] = StandardScaler().fit_transform(df['Amount'].values.reshape(-1, 1))

# 2. 移除原始時間與金額 (我們已經有了 std_amount)
X = df.drop(['Class', 'Time', 'Amount'], axis=1)
y = df['Class']

# 3. 採用 Stratified Split 確保訓練集和測試集的詐欺比例一致
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"訓練集樣本數: {len(X_train)}，其中詐欺案: {sum(y_train)}")