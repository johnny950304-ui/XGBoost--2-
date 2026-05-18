import xgboost as xgb
import numpy as np
import pandas as pd
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='static')
CORS(app)

# 載入模型
MODEL_PATH = 'real_world_fraud_model.json'
model = xgb.XGBClassifier()
model.load_model(MODEL_PATH)

# 金額縮放參數 (從 creditcard.csv 計算得出，暫時硬編碼以提高效能)
# 在實際應用中應從 saved scaler 載入
AMOUNT_MEAN = 88.3496
AMOUNT_STD = 250.1201

# 預先載入一些樣本資料以供前端測試 (使用輕量化的 test_samples.csv 提升啟動效能並防止記憶體溢出)
try:
    print("正在從 CSV 載入測試樣本...")
    df_full = pd.read_csv('test_samples.csv')
    df_full['Class'] = df_full['Class'].astype(int)
    fraud_samples = df_full[df_full['Class'] == 1].drop(['Class', 'Time'], axis=1)
    safe_samples = df_full[df_full['Class'] == 0].drop(['Class', 'Time'], axis=1).sample(500)
    print(f"成功載入 {len(fraud_samples)} 筆欺詐樣本與 {len(safe_samples)} 筆安全樣本。")
except Exception as e:
    print(f"載入 CSV 失敗: {e}")
    fraud_samples = pd.DataFrame()
    safe_samples = pd.DataFrame()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        # 獲取 V1-V28
        v_features = [float(data.get(f'V{i}', 0)) for i in range(1, 29)]
        # 獲取原始金額並縮放
        raw_amount = float(data.get('Amount', 0))
        std_amount = (raw_amount - AMOUNT_MEAN) / AMOUNT_STD
        
        # 合併特徵
        features = v_features + [std_amount]
        
        # 預測機率
        prob = model.predict_proba(np.array([features]))[0][1]
        
        # 風險等級判斷
        if prob > 0.8:
            status = "DANGER"
            message = "偵測到極高欺詐風險！建議立即攔截交易。"
            color = "#ff4d4d"
        elif prob > 0.3:
            status = "WARNING"
            message = "中度風險，建議進行人工審核或二次驗證。"
            color = "#ffa64d"
        else:
            status = "SAFE"
            message = "交易正常，未偵測到明顯異常。"
            color = "#4dff88"
            
        return jsonify({
            "status": status,
            "message": message,
            "probability": float(prob),
            "risk_score": round(float(prob) * 100, 1),
            "color": color
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/sample', methods=['GET'])
def get_sample():
    type = request.args.get('type', 'safe')
    if type == 'fraud' and not fraud_samples.empty:
        sample = fraud_samples.sample(1).iloc[0].to_dict()
    elif not safe_samples.empty:
        sample = safe_samples.sample(1).iloc[0].to_dict()
    else:
        return jsonify({"error": "No samples available"}), 404
    
    # 注意：CSV 裡的 Amount 是原始金額，V1-V28 也是原始特徵
    return jsonify(sample)

if __name__ == '__main__':
    # 支援雲端託管平台的動態 Port 綁定，本地預設為 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', debug=False, port=port)
