import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1. 載入真實數據
df = pd.read_csv('creditcard.csv')

# 2. 特徵工程：標準化金額
# 因為 V1-V28 已經過縮放，我們也要把 Amount 縮放到類似範圍
df['std_amount'] = StandardScaler().fit_transform(df['Amount'].values.reshape(-1, 1))
df = df.drop(['Time', 'Amount'], axis=1) # 移除原始欄位

# 3. 切分資料並保持詐欺比例 (Stratified)
X = df.drop('Class', axis=1) # 標籤欄位為 Class
y = df['Class']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# 4. 關鍵：處理不平衡樣本 (比例約 578:1)
ratio = float(len(y_train[y_train == 0])) / len(y_train[y_train == 1])

# 5. 訓練 XGBoost 模型
model = xgb.XGBClassifier(
    n_estimators=1000,
    max_depth=4,
    learning_rate=0.05,
    scale_pos_weight=ratio, # 告訴模型重視少數的詐欺樣本
    tree_method='hist',     # 加速大規模數據訓練
    eval_metric='aucpr'     # 針對不平衡數據，關注 PR 曲線面積
)

model.fit(X_train, y_train)
model.save_model('real_fraud_model.json')
print("✅ 真實數據模型訓練完成！")