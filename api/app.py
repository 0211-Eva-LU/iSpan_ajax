from flask import Flask, render_template
from flask_restful import Api,Resource


app = Flask(__name__)

api=Api(app)

class Helloworld(Resource):
    def get(self):
        return{'message':'Hello, RESTful API!!'}

api.add_resource(Helloworld,'/api')

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/page1")
def page1():
    return render_template("page1.html")

if __name__  == '__main__':
    app.run(debug=True)