import pickle

import numpy as np
from flask import Response, jsonify

from api.preparation import extract_filenames
from api.preprocess import get_shrinked_img


def evaluate_probs(request) -> tuple[Response, int]:
    """使用測試資料評鑑邏輯回歸的已學習模型輸出"""

    file_id = request.json['file_id']
    filenames = extract_filenames(file_id)
    img_test = get_shrinked_img(filenames)

    with open('model.pickle', mode='rb') as fp:
        model = pickle.load(fp)

    X_true = [int(filename[:1]) for filename in filenames]
    X_true = np.array(X_true)

    predicted_result = model.predict(img_test).tolist()
    accuracy = model.score(img_test, X_true)
    observed_result = X_true.tolist()

    return jsonify(
        {
            'results': {
                'file_id': file_id,
                'observed_result': observed_result,
                'predicted_result': predicted_result,
                'accuracy': accuracy,
            }
        },
    ), 201
