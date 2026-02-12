from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import mysql.connector
from datetime import datetime, timedelta
from flask import request
import barcode
from barcode.writer import ImageWriter
import os
import uuid
from flask import flash, redirect
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "Chandra123"

db_config_chandra = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "db_gudang_chandra"
}

# Folder untuk menyimpan foto profil
UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Jenis file yang diizinkan
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

# Fungsi untuk cek file
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_db_connection_chandra():
    return mysql.connector.connect(**db_config_chandra)

def generate_kode_barcode():
    return "BRG-" + uuid.uuid4().hex[:8].upper()

def only_admin():
    return session.get("role_chandra") == "admin"

# ================= LOGIN =================
@app.route("/", methods=["GET", "POST"])
def login_chandra():
    if request.method == "POST":
        username = request.form.get("username_chandra", "").strip()
        password = request.form.get("password_chandra", "").strip()

        conn = get_db_connection_chandra()
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT * FROM tbl_user_chandra WHERE username_chandra=%s",
            (username,)
        )
        user = cur.fetchone()

        if user and user["password_chandra"] == password:
            # Simpan session
            session["login_chandra"] = True
            session["role_chandra"] = user["role_chandra"]
            session["id_user_chandra"] = user["id_user_chandra"]
            session["username_chandra"] = user["username_chandra"]

            # Catat aktivitas login SUCCESS
            try:
                cur.execute(
                    "INSERT INTO tbl_activity_chandra (id_user_chandra, username_chandra, status) VALUES (%s,%s,'SUCCESS')",
                    (user["id_user_chandra"], username)
                )
                conn.commit()
            except:
                pass  # Kalau tabel aktivitas belum ada, tetap lanjut

            conn.close()

            # Redirect berdasarkan role
            if user["role_chandra"] == "admin":
                return redirect("/dashboard_admin_chandra")
            else:
                return redirect("/dashboard_user_chandra")

        else:
            # Catat aktivitas login FAILED
            try:
                cur.execute(
                    "INSERT INTO tbl_activity_chandra (username_chandra, status) VALUES (%s,'FAILED')",
                    (username,)
                )
                conn.commit()
            except:
                pass

            conn.close()
            flash("Username atau password salah", "error")
            return render_template("login_chandra.html")

    return render_template("login_chandra.html")

# ================= DASHBOARD ADMIN =================
@app.route("/dashboard_admin_chandra")
def dashboard_admin_chandra():
    if "login_chandra" not in session:
        return redirect("/")

    # Batasi hanya admin
    if session.get("role_chandra") != "admin":
        return redirect("/dashboard_user_chandra")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    # TOTAL BARANG AKTIF
    cur.execute("""
        SELECT COUNT(*) AS total_barang
        FROM tbl_barang_chandra
        WHERE status_barang_chandra = 'AKTIF'
    """)
    total_barang = cur.fetchone()["total_barang"]

    # BARANG MASUK
    cur.execute("""
        SELECT COALESCE(SUM(jumlah_chandra), 0) AS masuk
        FROM tbl_transaksi_chandra
        WHERE jenis_chandra = 'MASUK'
    """)
    masuk = cur.fetchone()["masuk"]

    # BARANG KELUAR
    cur.execute("""
        SELECT COALESCE(SUM(jumlah_chandra), 0) AS keluar
        FROM tbl_transaksi_chandra
        WHERE jenis_chandra = 'KELUAR'
    """)
    keluar = cur.fetchone()["keluar"]

    # DATA USER
    cur.execute("SELECT * FROM tbl_user_chandra")
    data_users = cur.fetchall()

    # AKTIVITAS LOGIN (AMAN: jika tabel belum ada, tidak error)
    try:
        cur.execute("""
            SELECT u.username_chandra, a.status, a.waktu_login
            FROM tbl_activity_chandra a
            JOIN tbl_user_chandra u 
            ON a.id_user_chandra = u.id_user_chandra
            ORDER BY a.waktu_login DESC
            LIMIT 5
        """)
        activity = cur.fetchall()
    except:
        activity = []

    conn.close()

    return render_template(
        "dashboard_admin_chandra.html",
        total_barang=total_barang,
        masuk=masuk,
        keluar=keluar,
        data_users=data_users,
        activity=activity
    )

# ================= DASHBOARD USER =================
@app.route("/dashboard_user_chandra")
def dashboard_user_chandra():
    if "login_chandra" not in session:
        return redirect("/")
    
    if session.get("role_chandra") == "admin":
        return redirect("/dashboard_admin_chandra")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    # Total barang aktif
    cur.execute("SELECT COUNT(*) AS total_barang FROM tbl_barang_chandra WHERE status_barang_chandra='AKTIF'")
    total_barang = cur.fetchone()["total_barang"]

    # Total transaksi masuk
    cur.execute("SELECT COALESCE(SUM(jumlah_chandra),0) AS masuk FROM tbl_transaksi_chandra WHERE jenis_chandra='MASUK'")
    masuk = cur.fetchone()["masuk"]

    # Total transaksi keluar
    cur.execute("SELECT COALESCE(SUM(jumlah_chandra),0) AS keluar FROM tbl_transaksi_chandra WHERE jenis_chandra='KELUAR'")
    keluar = cur.fetchone()["keluar"]

    # Ambil filter dari query params
    jenis_filter = request.args.get("jenis")
    tahun_filter = request.args.get("tahun")

    # Ambil daftar jenis barang aktif
    cur.execute("SELECT DISTINCT jenis_barang_chandra FROM tbl_barang_chandra WHERE status_barang_chandra='AKTIF'")
    jenis_list = [row["jenis_barang_chandra"] for row in cur.fetchall()]

    # Ambil semua tahun barang
    cur.execute("SELECT DISTINCT YEAR(tanggal_chandra) AS tahun FROM tbl_barang_chandra WHERE status_barang_chandra='AKTIF' ORDER BY tahun DESC")
    tahun_list = [row["tahun"] for row in cur.fetchall()]

    # Query barang aktif sesuai filter
    query_barang = "SELECT * FROM tbl_barang_chandra WHERE status_barang_chandra='AKTIF'"
    params = []

    if jenis_filter and jenis_filter != "":
        query_barang += " AND jenis_barang_chandra=%s"
        params.append(jenis_filter)

    if tahun_filter and tahun_filter != "":
        query_barang += " AND YEAR(tanggal_chandra)=%s"
        params.append(tahun_filter)

    query_barang += " ORDER BY id_barang_chandra DESC"
    cur.execute(query_barang, params)
    barang = cur.fetchall()

    conn.close()

    return render_template(
        "dashboard_user_chandra.html",
        total_barang=total_barang,
        masuk=masuk,
        keluar=keluar,
        barang=barang,
        jenis_list=jenis_list,
        tahun_list=tahun_list,
        request=request
    )

# ================= TAMBAH USER =================
@app.route("/tambah_user_chandra", methods=["POST"])
def tambah_user_chandra_ajax():
    username = request.form["username_chandra"].strip()
    password = request.form["password_chandra"]
    role = request.form["role_chandra"]

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    # Cek duplikat username
    cur.execute("SELECT * FROM tbl_user_chandra WHERE username_chandra=%s", (username,))
    if cur.fetchone():
        conn.close()
        return jsonify({"status": "error", "message": f"Username '{username}' sudah digunakan!"})

    # Tambah user baru
    cur.execute("""
        INSERT INTO tbl_user_chandra (username_chandra, password_chandra, role_chandra)
        VALUES (%s, %s, %s)
    """, (username, password, role))
    conn.commit()

    user_id = cur.lastrowid
    conn.close()

    return jsonify({
        "status": "success",
        "user": {
            "id_user_chandra": user_id,
            "username_chandra": username,
            "role_chandra": role
        }
    })

# ================= HAPUS USER =================
@app.route("/hapus_user_chandra/<int:id>", methods=["POST"])
def hapus_user_chandra(id):
    conn = get_db_connection_chandra()
    cur = conn.cursor()
    cur.execute("DELETE FROM tbl_user_chandra WHERE id_user_chandra=%s", (id,))
    conn.commit()
    conn.close()

    flash("User berhasil dihapus", "success")
    return redirect("/dashboard_chandra")

# ================== DATA BARANG ==================
@app.route("/barang_chandra")
def barang_chandra():
    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    # Ambil filter dari query params
    jenis_filter = request.args.get("jenis")
    tahun_filter = request.args.get("tahun")

    # Ambil semua tahun barang aktif
    cur.execute("SELECT DISTINCT YEAR(tanggal_chandra) AS tahun FROM tbl_barang_chandra WHERE status_barang_chandra='AKTIF' ORDER BY tahun DESC")
    tahun_list = [row["tahun"] for row in cur.fetchall()]

    # Query barang aktif sesuai filter
    query = "SELECT * FROM tbl_barang_chandra WHERE status_barang_chandra='AKTIF'"
    params = []

    if jenis_filter and jenis_filter != "":
        query += " AND jenis_barang_chandra=%s"
        params.append(jenis_filter)

    if tahun_filter and tahun_filter != "":
        query += " AND YEAR(tanggal_chandra)=%s"
        params.append(tahun_filter)

    query += " ORDER BY id_barang_chandra DESC"
    cur.execute(query, params)
    barang = cur.fetchall()

    conn.close()

    return render_template(
        "barang_chandra.html",
        barang=barang,
        tahun_list=tahun_list,
        request=request
    )

# ================== HAPUS BARANG ==================
@app.route("/hapus_barang_chandra/<int:id>", methods=["POST"])
def hapus_barang_chandra(id):
    if "login_chandra" not in session:
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor()

    cur.execute("""
        UPDATE tbl_barang_chandra
        SET stok_chandra = 0,
            status_barang_chandra = 'NONAKTIF'
        WHERE id_barang_chandra = %s
    """, (id,))

    conn.commit()
    conn.close()

    flash("Barang berhasil dinonaktifkan (stok = 0)", "success")
    return redirect("/barang_chandra")

# ================== EDIT BARANG ==================
@app.route("/edit_barang_chandra/<int:id>", methods=["GET","POST"])
def edit_barang_chandra(id):
    if "login_chandra" not in session:
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        nama = request.form["nama_barang_chandra"]
        jenis = request.form["jenis_barang_chandra"]

        cur.execute("""
            UPDATE tbl_barang_chandra 
            SET nama_barang_chandra=%s, jenis_barang_chandra=%s
            WHERE id_barang_chandra=%s
        """, (nama, jenis, id))
        conn.commit()
        conn.close()

        flash("✏️ Barang berhasil diupdate", "success")
        return redirect("/barang_chandra")

    cur.execute("SELECT * FROM tbl_barang_chandra WHERE id_barang_chandra=%s", (id,))
    barang = cur.fetchone()
    conn.close()

    return render_template("edit_barang_chandra.html", barang=barang)


# ================== TRANSAKSI BARANG ADMIN ==================
@app.route("/transaksi_admin_chandra", methods=["GET","POST"])
def transaksi_admin_chandra():
    if "login_chandra" not in session:
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        barcode_val = request.form["barcode_chandra"].strip()
        jenis = request.form["jenis_chandra"].upper()
        jumlah = int(request.form["jumlah_chandra"])

        # Cek barang
        cur.execute("""
            SELECT id_barang_chandra, stok_chandra
            FROM tbl_barang_chandra
            WHERE barcode_chandra=%s
        """, (barcode_val,))
        barang = cur.fetchone()

        # Jika belum ada → auto insert + generate barcode image
        if not barang:
            nama = "Barang " + barcode_val

            cur.execute("""
                INSERT INTO tbl_barang_chandra 
                (nama_barang_chandra, barcode_chandra, stok_chandra, jenis_barang_chandra, status_barang_chandra)
                VALUES (%s, %s, 0, 'makanan', 'AKTIF')
            """, (nama, barcode_val))
            conn.commit()

            # Generate barcode image
            CODE128 = barcode.get_barcode_class('code128')
            code = CODE128(barcode_val, writer=ImageWriter())

            folder = os.path.join("static", "barcode")
            os.makedirs(folder, exist_ok=True)
            code.save(os.path.join(folder, barcode_val))

            cur.execute("""
                SELECT id_barang_chandra, stok_chandra
                FROM tbl_barang_chandra
                WHERE barcode_chandra=%s
            """, (barcode_val,))
            barang = cur.fetchone()

        # Hitung stok
        if jenis == "MASUK":
            new_stok = barang["stok_chandra"] + jumlah
        elif jenis == "KELUAR":
            new_stok = barang["stok_chandra"] - jumlah
            if new_stok < 0:
                flash("Stok tidak cukup!", "error")
                return redirect("/transaksi_admin_chandra")
        else:
            flash("Jenis transaksi tidak valid", "error")
            return redirect("/transaksi_admin_chandra")

        # Update stok
        cur.execute("""
            UPDATE tbl_barang_chandra
            SET stok_chandra=%s, status_barang_chandra='AKTIF'
            WHERE id_barang_chandra=%s
        """, (new_stok, barang["id_barang_chandra"]))
        conn.commit()

        # Simpan transaksi
        cur.execute("""
            INSERT INTO tbl_transaksi_chandra (id_barang_chandra, jenis_chandra, jumlah_chandra)
            VALUES (%s, %s, %s)
        """, (barang["id_barang_chandra"], jenis, jumlah))
        conn.commit()

        flash("Transaksi berhasil!", "success")

    conn.close()
    return render_template("transaksi_admin_chandra.html")

# ================== TRANSAKSI BARANG USER ==================
@app.route("/transaksi_user_chandra", methods=["GET","POST"])
def transaksi_user_chandra():
    if "login_chandra" not in session:
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        barcode_val = request.form["barcode_chandra"].strip()
        jenis = request.form["jenis_chandra"].upper()
        jumlah = int(request.form["jumlah_chandra"])

        # Cek barang
        cur.execute("""
            SELECT id_barang_chandra, stok_chandra
            FROM tbl_barang_chandra
            WHERE barcode_chandra=%s
        """, (barcode_val,))
        barang = cur.fetchone()

        # Jika belum ada → auto insert + generate barcode image
        if not barang:
            nama = "Barang " + barcode_val

            cur.execute("""
                INSERT INTO tbl_barang_chandra 
                (nama_barang_chandra, barcode_chandra, stok_chandra, jenis_barang_chandra, status_barang_chandra)
                VALUES (%s, %s, 0, 'makanan', 'AKTIF')
            """, (nama, barcode_val))
            conn.commit()

            # Generate barcode image
            CODE128 = barcode.get_barcode_class('code128')
            code = CODE128(barcode_val, writer=ImageWriter())

            folder = os.path.join("static", "barcode")
            os.makedirs(folder, exist_ok=True)
            code.save(os.path.join(folder, barcode_val))

            cur.execute("""
                SELECT id_barang_chandra, stok_chandra
                FROM tbl_barang_chandra
                WHERE barcode_chandra=%s
            """, (barcode_val,))
            barang = cur.fetchone()

        # Hitung stok
        if jenis == "MASUK":
            new_stok = barang["stok_chandra"] + jumlah
        elif jenis == "KELUAR":
            new_stok = barang["stok_chandra"] - jumlah
            if new_stok < 0:
                flash("Stok tidak cukup!", "error")
                return redirect("/transaksi_user_chandra")
        else:
            flash("Jenis transaksi tidak valid", "error")
            return redirect("/transaksi_user_chandra")

        # Update stok
        cur.execute("""
            UPDATE tbl_barang_chandra
            SET stok_chandra=%s, status_barang_chandra='AKTIF'
            WHERE id_barang_chandra=%s
        """, (new_stok, barang["id_barang_chandra"]))
        conn.commit()

        # Simpan transaksi
        cur.execute("""
            INSERT INTO tbl_transaksi_chandra (id_barang_chandra, jenis_chandra, jumlah_chandra)
            VALUES (%s, %s, %s)
        """, (barang["id_barang_chandra"], jenis, jumlah))
        conn.commit()

        flash("Transaksi berhasil!", "success")

    conn.close()
    return render_template("transaksi_user_chandra.html")

# ================== ROUTE GENERATE BARCODE ==================
@app.route("/generate_barcode_chandra")
def generate_barcode_chandra():
    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT barcode_chandra FROM tbl_barang_chandra")
    data = cur.fetchall()

    os.makedirs("static/barcode", exist_ok=True)

    for d in data:
        kode = d["barcode_chandra"]
        path = f"static/barcode/{kode}.png"

        if os.path.exists(path):
            continue

        code128 = barcode.get("code128", kode, writer=ImageWriter())
        code128.save(path.replace(".png", ""))

    conn.close()
    flash("Barcode berhasil digenerate", "success")
    return redirect("/barang_chandra")

# ================== MASTER BARANG ==================
@app.route("/master_barang_chandra", methods=["GET","POST"])
def master_barang_chandra():
    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    if request.method == "POST":
        nama = request.form["nama_barang_chandra"]
        jenis = request.form["jenis_barang_chandra"]
        barcode = generate_kode_barcode()

        cur.execute("""
            INSERT INTO tbl_barang_chandra
            (nama_barang_chandra, barcode_chandra, jenis_barang_chandra, stok_chandra)
            VALUES (%s,%s,%s,0)
        """, (nama, barcode, jenis))
        conn.commit()

        flash("Barang berhasil ditambahkan", "success")

    cur.execute("SELECT * FROM tbl_barang_chandra")
    barang = cur.fetchall()
    conn.close()

    return render_template("master_barang_chandra.html", barang=barang)

# ================== TAMBAH BARANG DARI DATA BARANG ==================
@app.route("/tambah_barang_chandra", methods=["POST"])
def tambah_barang_chandra():
    if "login_chandra" not in session:
        return redirect("/")

    nama = request.form["nama_barang_chandra"]
    jenis = request.form["jenis_barang_chandra"]
    barcode = generate_kode_barcode()

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    cur.execute("""
        INSERT INTO tbl_barang_chandra 
        (nama_barang_chandra, barcode_chandra, jenis_barang_chandra, stok_chandra, status_barang_chandra)
        VALUES (%s,%s,%s,0,'AKTIF')
    """, (nama, barcode, jenis))

    conn.commit()
    conn.close()

    flash("Barang berhasil ditambahkan", "success")
    return redirect("/barang_chandra")

# ================= RESET PASSWORD =================
@app.route("/reset_password/<int:id>", methods=["POST"])
def reset_password_user_plain(id):
    if session.get("role_chandra") != "admin":
        return redirect("/")

    default_password = "123456"

    conn = get_db_connection_chandra()
    cur = conn.cursor()
    cur.execute("UPDATE tbl_user_chandra SET password_chandra=%s WHERE id_user_chandra=%s", (default_password, id))
    conn.commit()
    conn.close()

    flash("Password berhasil di-reset", "success")
    return redirect("/dashboard_chandra")


# ================= LOGOUT =================
@app.route("/logout")
def logout_chandra():
    session.clear()
    return redirect("/")


# ================= PROFIL ADMIN =================
@app.route("/profile_admin_chandra")
def profile_admin_chandra():
    if "login_chandra" not in session:
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT username_chandra, role_chandra FROM tbl_user_chandra WHERE id_user_chandra=%s", (session["id_user_chandra"],))
    user = cur.fetchone()
    conn.close()

    foto_url = session.get('foto_chandra', '/static/img/default-avatar.png')
    return render_template("profile_admin_chandra.html",
                           username_chandra=user["username_chandra"],
                           role_chandra=user["role_chandra"],
                           foto_chandra=foto_url)

@app.route("/upload_foto_admin", methods=["POST"])
def upload_foto_admin():
    if 'foto_profile_admin' not in request.files:
        return redirect(url_for('profile_admin_chandra'))

    file = request.files['foto_profile_admin']
    if file.filename == '':
        return redirect(url_for('profile_admin_chandra'))

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)

        # Simpan path untuk tampil di profil
        session['foto_chandra'] = f"/static/uploads/{filename}"
    return redirect(url_for('profile_admin_chandra'))

# ================= PROFIL USER =================
@app.route("/profile_user_chandra")
def profile_user_chandra():
    if "login_chandra" not in session:
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT username_chandra, role_chandra FROM tbl_user_chandra WHERE id_user_chandra=%s", (session["id_user_chandra"],))
    user = cur.fetchone()
    conn.close()

    foto_url = session.get('foto_chandra', '/static/img/default-avatar.png')
    return render_template("profile_user_chandra.html",
                           username_chandra=user["username_chandra"],
                           role_chandra=user["role_chandra"],
                           foto_chandra=foto_url)

@app.route("/upload_foto_user", methods=["POST"])
def upload_foto_user():
    if 'foto_profile_user' not in request.files:
        return redirect(url_for('profile_user_chandra'))

    file = request.files['foto_profile_user']
    if file.filename == '':
        return redirect(url_for('profile_user_chandra'))

    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)

        # Simpan path untuk tampil di profil
        session['foto_chandra'] = f"/static/uploads/{filename}"
    return redirect(url_for('profile_user_chandra'))


# ================= AKTIVITAS LOGIN =================
@app.route("/login_activity")
def login_activity_chandra():
    if "login_chandra" not in session or session.get("role_chandra") != "admin":
        return redirect("/")

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT id_activity, username_chandra, status, waktu_login FROM tbl_login_activity ORDER BY waktu_login DESC LIMIT 100")
    activity = cur.fetchall()
    conn.close()
    return render_template("login_activity_chandra.html", activity=activity)

# Route untuk data transaksi mingguan
@app.route("/data_transaksi_mingguan")
def data_transaksi_mingguan():
    if "login_chandra" not in session:
        return jsonify({"error":"Unauthorized"}), 401

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    # Hitung 7 hari terakhir
    today = date.today()
    labels = []
    masuk = []
    keluar = []
    kumulatif = []
    total_stok = 0

    for i in range(6,-1,-1):
        day = today - datetime.timedelta(days=i)
        labels.append(day.strftime("%a"))  # Sen, Sel, etc

        # Barang masuk hari ini
        cur.execute("""
            SELECT SUM(jumlah_chandra) as total
            FROM tbl_transaksi_chandra t
            JOIN tbl_barang_chandra b ON t.id_barang_chandra = b.id_barang_chandra
            WHERE t.jenis_chandra='MASUK' AND DATE(t.waktu_chandra)=%s
        """, (day,))
        masuk_hari = cur.fetchone()["total"] or 0
        masuk.append(masuk_hari)

        # Barang keluar hari ini
        cur.execute("""
            SELECT SUM(jumlah_chandra) as total
            FROM tbl_transaksi_chandra t
            JOIN tbl_barang_chandra b ON t.id_barang_chandra = b.id_barang_chandra
            WHERE t.jenis_chandra='KELUAR' AND DATE(t.waktu_chandra)=%s
        """, (day,))
        keluar_hari = cur.fetchone()["total"] or 0
        keluar.append(keluar_hari)

        # Kumulatif stok
        total_stok += masuk_hari - keluar_hari
        kumulatif.append(total_stok)

    conn.close()
    return jsonify({"labels": labels, "masuk": masuk, "keluar": keluar, "kumulatif": kumulatif})

# ================= API TRANSAKSI UNTUK CHART =================
@app.route("/api_transaksi_chandra")
def api_transaksi_chandra():
    if "login_chandra" not in session or session.get("role_chandra") != "admin":
        return jsonify({"labels": [], "masuk": [], "keluar": []})

    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    periode = request.args.get("periode_chandra", "hari")  # hari, minggu, bulan, tahun

    labels = []
    masuk_data = []
    keluar_data = []

    if periode == "hari":
        # 24 jam
        labels = [f"{h}:00" for h in range(0, 24, 6)]
        for h in range(0, 24, 6):
            cur.execute("""
                SELECT
                    SUM(CASE WHEN jenis_chandra='MASUK' THEN jumlah_chandra ELSE 0 END) AS masuk,
                    SUM(CASE WHEN jenis_chandra='KELUAR' THEN jumlah_chandra ELSE 0 END) AS keluar
                FROM tbl_transaksi_chandra
                WHERE DATE(tanggal_chandra)=CURDATE() AND HOUR(tanggal_chandra)=%s
            """, (h,))
            row = cur.fetchone()
            masuk_data.append(row["masuk"] or 0)
            keluar_data.append(row["keluar"] or 0)

    elif periode == "minggu":
        for i in range(6,-1,-1):
            day = (datetime.now() - timedelta(days=i)).date()
            labels.append(day.strftime("%a"))
            cur.execute("""
                SELECT
                    SUM(CASE WHEN jenis_chandra='MASUK' THEN jumlah_chandra ELSE 0 END) AS masuk,
                    SUM(CASE WHEN jenis_chandra='KELUAR' THEN jumlah_chandra ELSE 0 END) AS keluar
                FROM tbl_transaksi_chandra
                WHERE DATE(tanggal_chandra)=%s
            """, (day,))
            row = cur.fetchone()
            masuk_data.append(row["masuk"] or 0)
            keluar_data.append(row["keluar"] or 0)

    elif periode == "bulan":
        # 4 minggu terakhir
        for i in range(4,0,-1):
            week_start = datetime.now() - timedelta(weeks=i-1)
            labels.append(f"Minggu {i}")
            cur.execute("""
                SELECT
                    SUM(CASE WHEN jenis_chandra='MASUK' THEN jumlah_chandra ELSE 0 END) AS masuk,
                    SUM(CASE WHEN jenis_chandra='KELUAR' THEN jumlah_chandra ELSE 0 END) AS keluar
                FROM tbl_transaksi_chandra
                WHERE YEARWEEK(tanggal_chandra,1)=YEARWEEK(%s,1)
            """, (week_start,))
            row = cur.fetchone()
            masuk_data.append(row["masuk"] or 0)
            keluar_data.append(row["keluar"] or 0)

    elif periode == "tahun":
        for m in range(1,13):
            labels.append(datetime(2026,m,1).strftime("%b"))
            cur.execute("""
                SELECT
                    SUM(CASE WHEN jenis_chandra='MASUK' THEN jumlah_chandra ELSE 0 END) AS masuk,
                    SUM(CASE WHEN jenis_chandra='KELUAR' THEN jumlah_chandra ELSE 0 END) AS keluar
                FROM tbl_transaksi_chandra
                WHERE MONTH(tanggal_chandra)=%s AND YEAR(tanggal_chandra)=YEAR(CURDATE())
            """, (m,))
            row = cur.fetchone()
            masuk_data.append(row["masuk"] or 0)
            keluar_data.append(row["keluar"] or 0)

    conn.close()
    return jsonify({"labels": labels, "masuk": masuk_data, "keluar": keluar_data})

# ================= API GRAFIK BARANG PER JENIS =================
@app.route("/api_transaksi_per_jenis_chandra")
def api_transaksi_per_jenis_chandra():
    periode = request.args.get("periode_chandra", "hari")
    conn = get_db_connection_chandra()
    cur = conn.cursor(dictionary=True)

    now = datetime.now()
    if periode == "hari":
        start_date = now.replace(hour=0, minute=0, second=0, microsecond=0)
    elif periode == "minggu":
        start_date = now - timedelta(days=now.weekday())
        start_date = start_date.replace(hour=0, minute=0, second=0, microsecond=0)
    elif periode == "bulan":
        start_date = now.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    elif periode == "tahun":
        start_date = now.replace(month=1, day=1, hour=0, minute=0, second=0, microsecond=0)
    
    # Ambil semua jenis barang
    cur.execute("SELECT DISTINCT jenis_barang_chandra FROM tbl_barang_chandra")
    jenis_list = [row['jenis_barang_chandra'] for row in cur.fetchall()]

    masuk_list = []
    keluar_list = []

    for j in jenis_list:
        cur.execute("""
            SELECT
                SUM(CASE WHEN jenis_chandra='masuk' THEN jumlah_chandra ELSE 0 END) as masuk,
                SUM(CASE WHEN jenis_chandra='keluar' THEN jumlah_chandra ELSE 0 END) as keluar
            FROM tbl_transaksi_chandra t
            JOIN tbl_barang_chandra b ON t.id_barang_chandra = b.id_barang_chandra
            WHERE b.jenis_barang_chandra=%s AND t.tanggal_chandra >= %s
        """, (j, start_date))
        row = cur.fetchone()
        masuk_list.append(row['masuk'] or 0)
        keluar_list.append(row['keluar'] or 0)

    return jsonify({"labels": jenis_list, "masuk": masuk_list, "keluar": keluar_list})

if __name__ == "__main__":
    app.run(debug=True)
