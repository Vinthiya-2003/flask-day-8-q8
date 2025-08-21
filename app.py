from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

# Sample book data
books = [
    {"title": "Atomic Habits", "author": "James Clear", "genre": "Self-help"},
    {"title": "The Alchemist", "author": "Paulo Coelho", "genre": "Fiction"},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genre": "History"},
    {"title": "Clean Code", "author": "Robert C. Martin", "genre": "Programming"},
    {"title": "Rich Dad Poor Dad", "author": "Robert Kiyosaki", "genre": "Finance"},
]

@app.route("/")
def index():
    return render_template("index.html", title="Book Suggestion System")

@app.route("/api/book/suggest")
def suggest_book():
    return jsonify(random.choice(books))

if __name__ == "__main__":
    app.run(debug=True)
