from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "bc17c6706b3541aa9e45dcccc0096bb7"  # Replace with your actual API key
API_URL = "https://api.spoonacular.com/recipes/findByIngredients"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        ingredients = request.form["ingredients"]
        params = {
            "ingredients": ingredients,
            "number": 5,
            "apiKey": API_KEY
        }
        response = requests.get(API_URL, params=params)
        data = response.json()
        return render_template("results.html", recipes=data)
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
