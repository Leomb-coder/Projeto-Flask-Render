from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():                    
    return '<h1>Hello World</h1>'

@app.route('/curso')
def curso():
    return '<h1>Leo Bernardoni</h1>' \
    '<h2>Desenvolvimento de Sistemas</h2>'

if __name__ == "__main__":
    app.run()