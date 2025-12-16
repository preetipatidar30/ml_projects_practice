from flask import Flask as fl,render_template
#instance of app

app=fl(__name__)
@app.route("/")
def welcome():
   return render_template('index.html')

@app.route("/index")
def index():
    return "welcome to index page"
if __name__ =="__main__":
    app.run(debug=True)
