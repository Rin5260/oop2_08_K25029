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
    name = request.form.get("name")
    if not name:
        name = "名無しさん"

    num1_str = request.form.get("num1", "")
    num2_str = request.form.get("num2", "")

    # 入力不備（未入力や数字以外）の判定
    try:
        num1 = int(num1_str)
        num2 = int(num2_str)
    except ValueError:
        result_message = "数値を正しく入力してください。"
        return render_template('uranai_play.html',
                               name=name,
                               result_message=result_message)

    # 占い計算ロジック（例：2つの数値を足して4で割った余りで運勢を決定）
    score = (num1 + num2) % 4
    if score == 0:
        result_message = "大吉！最高の一日になりそうです！"
    elif score == 1:
        result_message = "中吉！良いことがありそうです。"
    elif score == 2:
        result_message = "小吉！いつも通り過ごせます。"
    else:
        result_message = "凶…忘れ物に注意しましょう。"

    return render_template('uranai_play.html',
                           name=name,
                           result_message=result_message)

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