from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
  data = {
    "title":"Flask first_day",
    "user":"Gyeong Yong",
    "is_admin":True,
    "item_list":["oz", "coding", "school"]
  }

  return render_template("index.html", data=data)

if __name__ == "__main__":
  app.run(debug=True)