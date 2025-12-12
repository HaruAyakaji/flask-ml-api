### 0. (sklearn) (config)

- 建立: 已學習模型 (type: LogisticRegression)
- 定義: 配置設定 (LocalConfig)

### 1. run.py

- 環境變數: api.run
- 啟動, 載入設定 (JSON), 註冊藍圖

### 2. (init)

- 定義 Blueprint: 3 個 POST Endpoint, 1 個 Error Handler

### 3. json_validate.py

- 定義: 2 個裝飾器 (檢查 request.json)

### 4. models.py

- 定義: 資料庫模型: ImageInfo

### 5. preparation.py

- 定義: 3 個函式 (模組化設計)
- 修改: extract_filenames() 使用 abort()

### 6. preprocess.py

- 定義: 3 個函式 (模組化設計)

### 7. calculation.py

- 修正程式碼錯誤 1
  - 原本: `accuracy = model.score(img_test, X_true).tolist()`
  - 修正: `accuracy = model.score(img_test, X_true)`
  - AttributeError: 'float' object has no attribute 'tolist'
- 修正程式碼錯誤 2
  - 原本: `jsonify({}, 201)`
  - 修正: `jsonify({}), 201`

## Pytest

- 修正程式碼錯誤 (test_calculation.py)
  - 原本: `json_response.json[0]`
  - 修正: `json_response[0].json`
- Mock 測試資料庫

## 確認運作

```sh
⋙ pip install -r requirements.txt
⋙ flask db init
⋙ flask db migrate && flask db upgrade
⋙ flask run

⋙ curl http://127.0.0.1:5000/v1/check-schema -X POST -H "Content-Type: application/json" -d '{"file_id": 1, "file_name": "handwriting"}'

⋙ curl http://127.0.0.1:5000/v1/check-schema -X POST -H "Content-Type: application/json" -d '{"file_id": 1, "file_name": 12345}'

⋙ curl http://127.0.0.1:5000/v1/file-id -X POST -H "Content-Type: application/json" -d '{"dir_name": "handwriting_pics"}'

⋙ curl http://127.0.0.1:5000/v1/probabilities -X POST -H "Content-Type: application/json" -d '{"file_id": "166baef5-2a04-4bcb-8bdd-beaa7276df57"}'
```
