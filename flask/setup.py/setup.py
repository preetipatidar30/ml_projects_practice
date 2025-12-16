from flask import Flask as fl
#instance of app

app=fl(__name__)
@app.route("/")
def welcome():
    return "Welcome To Home Page 1"

@app.route("/index")
def index():
    return "welcome to index page"
if __name__ =="__main__":
    app.run(debug=True)
