from flask import Flask as fl,render_template,request
#instance of app

app=fl(__name__)
@app.route("/")
def welcome():
    return "Welcome To Home Page 1"

@app.route("/index",methods=['GET','POST'])
def index():
    if request.method=='POST':
        name=request.form['name']
        return f'HELLO{name}'
    return "welcome to index page"
if __name__ =="__main__":
    app.run(debug=True)
