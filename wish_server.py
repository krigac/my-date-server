import os
from flask import Flask, request, jsonify, send_from_directory
import requests
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# ВСТАВЬ СВОИ ДАННЫЕ СЮДА
BOT_TOKEN = "9239386193:AAHm52AC6u5t7fSvtpplFgByPrhFVpyVlJ4"
CHAT_ID = "9283772617"

# 1. Отдаем главную страницу (index.html), когда заходим на сервер
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

# 2. Отдаем музыку и картинки, чтобы браузер мог их включить
@app.route('/<path:filename>')
def static_files(filename):
    return send_from_directory('.', filename)

# 3. Принимаем сообщения с сайта и шлем в Телеграм
@app.route('/send_wish', methods=['POST'])
def send_wish():
    data = request.json
    text = data.get('text', '')
    
    if not text:
        return jsonify({"status": "error", "message": "Пустой текст"}), 400

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": f"✨ *Новое сообщение с сайта!* ✨\n\n{text}",
        "parse_mode": "Markdown"
    }
    
    response = requests.post(url, json=payload)
    
    if response.status_code == 200:
        return jsonify({"status": "success"}), 200
    else:
        return jsonify({"status": "error", "message": "Ошибка ТГ"}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)