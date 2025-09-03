from flask import Flask

app = Flask(__name__)

def test():
    return "ok"

app.add_url_rule("/", view_func=test)

app.run()