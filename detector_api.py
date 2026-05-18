import xgboost as xgb
import numpy as np

# 載入模型
model = xgb.XGBClassifier()
model.load_model('real_fraud_model.json')

def automated_defense(features):
    # 預測詐欺機率 (0.0 ~ 1.0)
    prob = model.predict_proba(np.array([features]))[0][1]
    
    # 自動化防禦邏輯
    if prob > 0.85:
        return "REJECT", "高風險！自動攔截並凍結帳號"
    elif prob > 0.5:
        return "CHALLENGE", "中風險，觸發簡訊驗證 (OTP)"
    else:
        return "APPROVE", "偵測安全"

# 測試：輸入一筆包含 V1~V28 與 std_amount 的資料
# test_data = [...] 
# print(automated_defense(test_data))