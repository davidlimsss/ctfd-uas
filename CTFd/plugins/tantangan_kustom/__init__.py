from flask import Blueprint, render_template_string, request
import sqlite3

# Membuat 'blueprint' untuk menampung tantangan kustom kita
tantangan_kustom_bp = Blueprint(
    "tantangan_kustom_bp", __name__, template_folder="templates"
)

# Ini adalah route untuk tantangan SQL Injection
@tantangan_kustom_bp.route("/gerbang-terlarang", methods=["GET", "POST"])
def gerbang_terlarang():
    pesan = ""
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        # Koneksi ke database (path relatif dari root CTFd)
        conn = sqlite3.connect("CTFd/ctfd.db")
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()

        # Query yang sengaja dibuat rentan
        query = f"SELECT * FROM users_level3 WHERE username = '{username}' AND password = '{password}'"

        try:
            cursor.execute(query)
            result = cursor.fetchone()
        except sqlite3.Error as e:
            result = None
            pesan = f"SQL Error: {e}"

        conn.close()

        if result:
            pesan = "Login Berhasil! Flag: BSSN{SQL_ADALAH_KUNCI_UTAMA}"
        else:
            if not pesan:
                pesan = "Username atau Password salah!"

    # Menggunakan template HTML terpisah
    return render_template_string("""
    <div style="text-align:center; font-family:sans-serif; padding-top:50px;">
    <form method="post">
        <h2>Gerbang Admin</h2>
        <input type="text" name="username" placeholder="Username" style="width:200px; padding:5px;"><br><br>
        <input type="password" name="password" placeholder="Password" style="width:200px; padding:5px;"><br><br>
        <button type="submit">Login</button>
    </form>
    <h3 style="color:red;">{{ pesan }}</h3>
    </div>
    """, pesan=pesan)


# Fungsi ini wajib ada untuk mendaftarkan blueprint kita ke CTFd
def load(app):
    app.register_blueprint(tantangan_kustom_bp)