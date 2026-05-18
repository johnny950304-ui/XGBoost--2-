import pandas as pd
import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix

# 1. 必須重新載入並處理數據，才能獲得測試集 (X_test, y_test)
df = pd.read_csv('creditcard.csv')
df['std_amount'] = StandardScaler().fit_transform(df['Amount'].values.reshape(-1, 1))
X = df.drop(['Class', 'Time', 'Amount'], axis=1)
y = df['Class']

# 保持與訓練時相同的切分方式
_, X_test, _, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 2. 載入訓練好的模型
print("正在載入模型並評估...")
model = xgb.XGBClassifier()
model.load_model('real_world_fraud_model.json')

# 3. 進行預測
y_pred = model.predict(X_test)

# 4. 輸出報告
print("\n--- 真實數據評估報告 ---")
print("混淆矩陣：")
print(confusion_matrix(y_test, y_pred))
print("\n分類報告：")
print(classification_report(y_test, y_pred))