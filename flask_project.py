from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
	return "Welcome to my flask_project"

@app.route("/aboutus")
def aboutus():
	return"<h1> this our about channel<h1>"

if __name__ == "__main__":

	app.run(debug=True)