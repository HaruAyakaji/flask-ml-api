from functools import wraps

from flask import current_app, jsonify, request
from jsonschema import ValidationError, validate
from werkzeug.exceptions import BadRequest


def validate_json(f):
    @wraps(f)
    def wrapper(*args, **kw):
        # 檢查請求內容的格式是否為 JSON
        ctype = request.headers.get('Content-Type', '')
        method_ = request.headers.get('X-HTTP-Method-Override', request.method)
        if method_.lower() == request.method.lower() and 'json' in ctype:
            try:
                # 檢查是否有 body 內文
                _ = request.json
            except BadRequest:
                msg = 'This is an invalid json'
                return jsonify({'error': msg}), 400
            return f(*args, **kw)

    return wrapper


def validate_schema(schema_name: str):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kw):
            try:
                # 檢查是否如同前面定義的 json 檔案來傳送 json 的 body 內文
                validate(request.json, current_app.config[schema_name])
            except ValidationError as e:
                return jsonify({'error': e.message}), 400
            return f(*args, **kw)

        return wrapper

    return decorator
