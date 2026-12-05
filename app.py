from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
import requests
import os

from enc import decrypt_msg, encrypt_msg
from slot_machine import spin_once
from weather import get_weather_report
from word_chain import play_turn, start_game
from rpg_web import start_rpg, step_rpg

app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/husky", methods=["GET", "POST"])
def run_job():
    답 = requests.get("https://dog.ceo/api/breed/husky/images/random", timeout=10)
    데이터 = 답.json()

    print("받아온 것:", 데이터)
    print()

    사진주소 = 데이터["message"]
    print("사진 주소:", 사진주소)

    # ② 그 주소에서 사진을 내려받아 파일로 저장
    사진 = requests.get(사진주소, timeout=10)

    with open("강아지.jpg", "wb") as f:      # "wb" ← b 가 붙었어!
        f.write(사진.content)                # .text 가 아니라 .content

    print()
    print("✅ 강아지.jpg 저장 완료!")
    print("   왼쪽 폴더 목록에서 더블클릭해봐")

    return jsonify({
        "message": "파이썬 실행 성공!",
        "image_url": 사진주소
    })

@app.route("/enc", methods=["GET", "POST"])
def enc_job():
    data = request.get_json(silent=True) or {}
    text = str(data.get("text", ""))
    mode = str(data.get("mode", "E")).strip().upper()

    if mode in ("D", "DECRYPT"):
        result = decrypt_msg(text)
    else:
        result = encrypt_msg(text)

    return jsonify({"result": result})

@app.route("/slot", methods=["GET", "POST"])
def slot_job():
    data = request.get_json(silent=True) or {}
    coins = data.get("coins")
    max_coins = data.get("max_coins")

    result = spin_once(coins=coins, max_coins=max_coins)
    return jsonify(result)

@app.route("/weather", methods=["GET", "POST"])
def weather_job():
    data = get_weather_report()
    return jsonify(data)

@app.route("/word", methods=["GET", "POST"])
def word_job():
    data = request.get_json(silent=True) or {}
    action = data.get("action", "turn")

    if action == "start":
        return jsonify(start_game())

    result = play_turn(
        user_word=data.get("user_word", ""),
        current_word=data.get("current_word", ""),
        words=data.get("words", []),
        used_words=data.get("used_words", []),
        score=int(data.get("score", 0)),
    )
    return jsonify(result)

@app.route("/rpg")
def rpg_page():
    return send_from_directory(".", "rpg.html")

@app.route("/rpg/start", methods=["POST"])
def rpg_start_job():
    data = request.get_json(silent=True) or {}
    return jsonify(start_rpg(data.get("name", "")))

@app.route("/rpg/action", methods=["POST"])
def rpg_action_job():
    data = request.get_json(silent=True) or {}
    return jsonify(step_rpg(data.get("game_id", ""), data.get("choice", "")))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
