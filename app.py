from flask import Flask, jsonify, Response, json, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

if not app.debug:
  import logging
  from logging.handlers import RotatingFileHandler
  file_handler = RotatingFileHandler('server.log', maxBytes=2000, backupCount=10)
  # 2000바이트 짜리 파일이 10개 생기는데 넘어가면 처음부터 다시 돌아감
  file_handler.setLevel(logging.WARNING) # 로그 레벨 설정
  app.logger.addHandler(file_handler)

# 로그에 대한 환경설정
# import logging

# logging.basicConfig(filename='test.log', level=logging.ERROR)
# logging.debug("debug")
# logging.info("info")
# logging.warning("warning")
# logging.error("error")
# logging.critical("critical")

@app.errorhandler(404)
def page_not_found(error):
  app.logger.error(error)
  return "<h1>404 Error</h1>", 404

@app.before_request
def before_request_fn():
  print("http요청이 올 때마다 실행")

@app.after_request
def after_request_fn(response):
  app.logger.info("zzzzzzzzz")
  print("http요청 처리가 끝난 후 브라우저에 응답 하기 전 실행")
  return response


@app.route("/") # GetMapping("/")
def test():
  return "<h1>Hello Flask </h1>"

@app.route("/hello")
def hello():
  a = 10 + 20
  return f"<a href='https://naver.com'>{a}이동</a>"

@app.route("/hi")
def hi():
  html = """
  <div>
    <h1>안녕하세요</h1>
    <p>ㅋㅋㅋㅋㅋㅋ</p>
  </div>
  """
  return html

@app.route("/id/<username>")
def get_id(username):
  print(username)
  return f"<h1>요청한 아이디 : {username}</h1>"

@app.route("/add/<int:num>") # 자료형 설정
def add(num):
  return f"<h1>계산 결과 : {num*100} </h1>"

# ======== JSON 리턴시키기 =======
@app.route('/json') # jsonify import 하는 걸 권장(딕셔너리나 리스트를 반환이 되는데 date타입은 에러가 남 이걸 자동으로 변환시켜주는게 jsonify임)
def json_test():
  data = { # 딕셔너리임(읽기 전용)
    'name' : '고길동',
    'age' : 20,
    'gender' : 'M'
  }
  return jsonify(data)

@app.route('/json2')
def json_test2():
  data = { 
    'name' : '고길동',
    'age' : 20,
    'gender' : 'M'
  }
  response = Response(
    response=json.dumps(data), status=200,
    mimetype='application/json',headers={}
  )
  return response

@app.route('/login')
def login_page():
  return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
  username = request.form.get('username')
  password = request.form.get('password')

  return jsonify({'name' : username, 'pw' : password})

# 쿼리스트링 받기
@app.route('/qs')
def qs():
  kw = request.args.get('kw')
  page = request.args.get('page')

  return f"<h1>kw : {kw}, page : {page}</h1>"

@app.route('/api')
def api():
  data = request.get_json()

  print(data)
  name = data.get('username')
  age = data.get('age')

  return f"name : {name}, age : {age}"

# jinja2 템플릿을 활용
@app.route('/index')
def index():
  title = "타이틀!!"
  name = "고길동"
  item_list = ['apple','banana','melon']

  user = {
    "name" : None,
    "items" : ['사과','딸기','배']
  }
  msg = "<b>Heelo Flask</b>"
  today = datetime.now()

  return render_template('index.html', title=title, name="zzzzz", items=item_list,
                         user = user, msg=msg, today=today)

@app.route("/home")
def home():
  return render_template("home.html")

# === url_for ===
# url을 통해서 접근 가능한 라우터들을 함수명으로 접근하도록 해줌
@app.route('/user/<username>')
def show_user(username):
  return f"이름 : {username}"

@app.route('/redirect/<name>')
def redirect_aa(name) : 
  print(f"redirect에서 받은 이름 : {name}")
  return redirect(url_for('show_user', username=name))

# @app.route('/redirect/<name>')
# def redirect(name) : 
#   print(f"redirect에서 받은 이름 : {name}")
#   return redirect(url_for('home'))


if __name__ == '__main__':
  app.run(host="localhost", port="8888", debug=True)