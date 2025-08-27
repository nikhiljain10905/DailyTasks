import sqlite3
from flask import Flask, render_template, request, redirect, url_for, g

app = Flask(__name__)
DATABASE = "todo.db"

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
        db.row_factory = sqlite3.Row
    return db

def init_db():
    with app.app_context():
        db = get_db()
        db.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending'
            )
        ''')
        db.commit()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route("/")
def home():
    db = get_db()
    cur = db.execute("SELECT * FROM tasks ORDER BY id")
    tasks = cur.fetchall()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task_text = request.form.get("task")
    if task_text:
        db = get_db()
        db.execute("INSERT INTO tasks (task, status) VALUES (?, 'Pending')", (task_text,))
        db.commit()
    return redirect(url_for("home"))

@app.route("/next/<int:id>")
def next_status(id):
    db = get_db()
    task = db.execute("SELECT * FROM tasks WHERE id = ?", (id,)).fetchone()
    if task:
        new_status = None
        if task["status"] == "Pending":
            new_status = "Working"
        elif task["status"] == "Working":
            new_status = "Done"
        if new_status:
            db.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, id))
            db.commit()
    return redirect(url_for("home"))

@app.route("/prev/<int:id>")
def prev_status(id):
    db = get_db()
    task = db.execute("SELECT * FROM tasks WHERE id = ?", (id,)).fetchone()
    if task:
        new_status = None
        if task["status"] == "Done":
            new_status = "Working"
        elif task["status"] == "Working":
            new_status = "Pending"
        if new_status:
            db.execute("UPDATE tasks SET status = ? WHERE id = ?", (new_status, id))
            db.commit()
    return redirect(url_for("home"))

@app.route("/delete/<int:id>")
def delete_task(id):
    db = get_db()
    db.execute("DELETE FROM tasks WHERE id = ?", (id,))
    db.commit()
    return redirect(url_for("home"))

@app.route("/clear")
def clear():
    db = get_db()
    db.execute("DELETE FROM tasks")
    db.commit()
    return redirect(url_for("home"))

@app.route("/logout")
def logout():
    return redirect(url_for("home"))
if __name__ == "__main__":
    init_db()
    app.run(debug=True)
