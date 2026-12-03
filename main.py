from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')

# 占いアプリの入力フォーム
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')
# 占いアプリの結果表示画面
@app.route('/uranai/play', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday", "").strip()

    # 入力不備の判定（名前または生年月日が未入力の場合）
    if not name or not birthday:
        return render_template('uranai_play.html',
                               name=name if name else "名無し",
                               omikuji_img=None,
                               result_message="おみくじは引けませんでした",
                               advice="名前と生年月日を両方入力してください。")

    # 名前の文字コード合計と生年月日の数字を合算
    name_score = sum(ord(c) for c in name)
    birth_score = int(birthday.replace("-", ""))
    score = (name_score + birth_score) % 5

    # 5段階（大吉・中吉・吉・凶・大凶）の判定
    if score == 0:
        result_message = "大吉"
        omikuji_img = "omikuji_daikichi.png"
        advice = "最高の一日！新しいことに挑戦すると大成功します。"
    elif score == 1:
        result_message = "中吉"
        omikuji_img = "omikuji_chuukichi.png"
        advice = "運気上昇中！周りの人との会話にラッキーがあります。"
    elif score == 2:
        result_message = "吉"
        omikuji_img = "omikuji_kichi.png"
        advice = "穏やかで安定した一日。コツコツ進めると吉です。"
    elif score == 3:
        result_message = "凶"
        omikuji_img = "omikuji_kyou.png"
        advice = "少し慎重に行動しよう。忘れ物やケアレスミスに注意！"
    else:
        result_message = "大凶"
        omikuji_img = "omikuji_daikyou.png"
        advice = "あとは上がるだけ！甘いものを食べてリフレッシュしよう。"

    return render_template('uranai_play.html',
                           name=name,
                           omikuji_img=omikuji_img,
                           result_message=result_message,
                           advice=advice)

# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])

# 接待モードのチェック状態を取得
    is_settai = bool(request.form.get("is_settai"))

    # 接待モードがONのときの処理
    if is_settai:
        # 手が未選択の場合はグーとして扱う
        if hand is None:
            hand = "rock"
        
        # プレイヤーの手に対してCPUが必ず負ける手を設定する
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"

    # 勝敗フラグの初期値（勝利時のみTrue）
    is_win = False

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)