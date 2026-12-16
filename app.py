from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

books = [
    {"id": 1, "title": "Мастер и Маргарита", "author": "Михаил Булгаков"},
    {"id": 2, "title": "1984", "author": "Джордж Оруэлл"},
    {"id": 3, "title": "Преступление и наказание", "author": "Федор Достоевский"},
]

next_id = 4


@app.route("/")
def index():
    query = request.args.get("search", "").strip().lower()
    if query:
        filtered_books = [b for b in books if query in b["title"].lower()]
    else:
        filtered_books = books

    return render_template("index.html", books=filtered_books, search_query=query)


@app.route("/add", methods=["GET", "POST"])
def add_book():
    global next_id
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()

        if title and author:
            books.append({"id": next_id, "title": title, "author": author})
            next_id += 1
            return redirect(url_for("index"))

    return render_template("add.html")


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if book is None:
        return "Книга не найдена", 404

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()

        if title and author:
            book["title"] = title
            book["author"] = author
            return redirect(url_for("index"))

    return render_template("edit.html", book=book)


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
