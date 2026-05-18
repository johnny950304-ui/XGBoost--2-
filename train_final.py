import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1. 載入 Kaggle 真實數據
print("正在讀取數據...")
df = pd.read_csv('creditcard.csv')

# 2. 特徵工程
# 將 Amount 標準化，並移除不需要的 Time 與原始 Amount
df['std_amount'] = StandardScaler().fit_transform(df['Amount'].values.reshape(-1, 1))
X = df.drop(['Class', 'Time', 'Amount'], axis=1)
y = df['Class']

# 3. 切分數據 (確保變數 X_train, y_train 等被定義)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 4. 計算處理不平衡樣本的權重
ratio = float(len(y_train[y_train == 0])) / len(y_train[y_train == 1])

# 5. 配置 XGBoost
model = xgb.XGBClassifier(
    n_estimators=1000,
    max_depth=4,
    learning_rate=0.05,
    scale_pos_weight=ratio, 
    tree_method='hist',     
    eval_metric='aucpr',
    early_stopping_rounds=10
)

# 6. 開始訓練
print("開始訓練模型...")
model.fit(
    X_train, y_train,
    eval_set=[(X_test, y_test)],
    verbose=50
)

# 7. 儲存模型
model.save_model('real_world_fraud_model.json')
print("✅ 模型訓練完成並已儲存為 real_world_fraud_model.json")