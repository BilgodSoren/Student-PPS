
from flask import Flask, request, jsonify
from database import connect_db, create_table
from auth import generate_token

app = Flask(__name__)
create_table()

@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    conn = connect_db()
    conn.execute("INSERT INTO users (username, password) VALUES (?, ?)",
                 (data["username"], data["password"]))
    conn.commit()
    return {"message": "User created"}

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    conn = connect_db()
    user = conn.execute("SELECT * FROM users WHERE username=? AND password=?",
                        (data["username"], data["password"])).fetchone()

    if user:
        token = generate_token(data["username"])
        return {"token": token}
    return {"error": "Invalid credentials"}

app.run(debug=True)