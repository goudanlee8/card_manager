from flask import Flask, render_template_string

app = Flask(__name__)

# ========== 首页 ==========
@app.route('/')
def home():
    return '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>卡牌资产管理</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: Arial, sans-serif;
            background: #f0f2f5;
            height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
        }
        .container {
            text-align: center;
            background: white;
            padding: 60px 80px;
            border-radius: 20px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.08);
            min-width: 600px;
        }
        h1 {
            font-size: 48px;
            color: #333;
            margin-bottom: 80px;
            letter-spacing: 2px;
        }
        .menu {
            display: flex;
            justify-content: space-between;
            gap: 100px;
        }
        .btn {
            flex: 1;
            padding: 30px 0;
            font-size: 28px;
            border: none;
            border-radius: 12px;
            cursor: pointer;
            color: white;
            text-decoration: none;
            transition: 0.3s;
            font-weight: bold;
            text-align: center;
        }
        .btn-pokemon {
            background: #4CAF50;
        }
        .btn-pokemon:hover {
            background: #45a049;
            transform: scale(1.05);
        }
        .btn-onepiece {
            background: #2196F3;
        }
        .btn-onepiece:hover {
            background: #1976D2;
            transform: scale(1.05);
        }
        .hint {
            margin-top: 50px;
            color: #bbb;
            font-size: 13px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎴 卡牌资产管理</h1>
        <div class="menu">
            <a href="/pokemon" class="btn btn-pokemon">⚡ 宝可梦</a>
            <a href="#" class="btn btn-onepiece">🏴‍☠️ 海贼王</a>
        </div>
        <div class="hint">点击"宝可梦"进入管理页面</div>
    </div>
</body>
</html>
'''

# ========== 宝可梦管理页面 ==========
@app.route('/pokemon')
def pokemon():
    return '''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>宝可梦 - 卡牌管理</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        body {
            font-family: Arial, sans-serif;
            background: #f0f2f5;
            padding: 30px;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        }
        .header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid #eee;
        }
        .header h1 {
            font-size: 32px;
            color: #333;
        }
        .back-btn {
            padding: 10px 25px;
            background: #666;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            transition: 0.3s;
        }
        .back-btn:hover {
            background: #555;
        }
        .tab-bar {
            display: flex;
            gap: 10px;
            margin-bottom: 30px;
            border-bottom: 2px solid #eee;
        }
        .tab {
            padding: 12px 30px;
            background: none;
            border: none;
            font-size: 18px;
            cursor: pointer;
            color: #666;
            border-bottom: 3px solid transparent;
            transition: 0.3s;
        }
        .tab.active {
            color: #4CAF50;
            border-bottom-color: #4CAF50;
            font-weight: bold;
        }
        .tab:hover {
            color: #333;
        }
        .empty-state {
            text-align: center;
            padding: 60px 20px;
            color: #999;
        }
        .empty-state .icon {
            font-size: 64px;
            margin-bottom: 20px;
        }
        .empty-state h3 {
            font-size: 24px;
            color: #666;
            margin-bottom: 10px;
        }
        .empty-state p {
            font-size: 16px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>⚡ 宝可梦</h1>
            <a href="/" class="back-btn">← 返回首页</a>
        </div>
        
        <div class="tab-bar">
            <button class="tab active">📇 裸卡库存</button>
            <button class="tab">📦 送评批次</button>
            <button class="tab">🏆 评级卡库</button>
        </div>
        
        <div class="empty-state">
            <div class="icon">📭</div>
            <h3>还没有卡牌</h3>
            <p>下一步我们将添加"添加裸卡"功能</p>
        </div>
    </div>
</body>
</html>
'''

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)