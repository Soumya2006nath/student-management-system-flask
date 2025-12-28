from flask import Flask, render_template, request, redirect, url_for
import pymysql

app = Flask(__name__)

# -----------------------------
# Database Connection
# -----------------------------
def get_connection():
    return pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="root",
        database="school",
        port=3306
    )

# -----------------------------
# READ (Home Page)
# -----------------------------
@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM student")
    students = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template("index.html", students=students)

# -----------------------------
# CREATE
# -----------------------------
@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        marks = request.form["marks"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO student (name, marks) VALUES (%s, %s)",
            (name, marks)
        )
        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("index"))

    return render_template("add.html")

# -----------------------------
# UPDATE
# -----------------------------
@app.route("/update/<int:id>", methods=["GET", "POST"])
def update_student(id):
    conn = get_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["name"]
        marks = request.form["marks"]

        cursor.execute(
            "UPDATE student SET name=%s, marks=%s WHERE id=%s",
            (name, marks, id)
        )
        conn.commit()
        cursor.close()
        conn.close()
        return redirect(url_for("index"))

    cursor.execute("SELECT * FROM student WHERE id=%s", (id,))
    student = cursor.fetchone()
    cursor.close()
    conn.close()

    return render_template("update.html", student=student)


# -----------------------------
# DELETE
# -----------------------------
@app.route("/delete/<int:id>")
def delete_student(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM student WHERE id=%s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for("index"))

@app.route("/reset")
def reset_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("TRUNCATE TABLE student")
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for("index"))


# -----------------------------
# RUN APP
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
