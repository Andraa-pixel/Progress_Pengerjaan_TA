# add_user_visible_password.py
import mysql.connector
from werkzeug.security import generate_password_hash

# ================= CONFIG DATABASE =================
db_config_chandra = {
    "host": "localhost",
    "user": "root",
    "password": "",  # ganti sesuai password MySQL-mu
    "database": "db_gudang_chandra"
}

def get_db_connection():
    return mysql.connector.connect(**db_config_chandra)

# ================= FUNGSI TAMBAH USER =================
def tambah_user():
    print("==== Tambah User Baru ====")
    username = input("Username: ").strip()
    if not username:
        print("Username tidak boleh kosong!")
        return

    # Password terlihat saat diketik
    password = input("Password: ").strip()
    if not password:
        print("Password tidak boleh kosong!")
        return

    role = input("Role (admin/user) [default: user]: ").strip().lower() or "user"
    if role not in ["admin", "user"]:
        print("Role harus 'admin' atau 'user'")
        return

    hashed_password = generate_password_hash(password)

    try:
        conn = get_db_connection()
        cur = conn.cursor()

        # Cek apakah username sudah ada
        cur.execute("SELECT id_user_chandra FROM tbl_user_chandra WHERE username_chandra=%s", (username,))
        if cur.fetchone():
            print(f"Username '{username}' sudah ada. Gunakan username lain.")
            return

        # Tambah user baru
        cur.execute(
            "INSERT INTO tbl_user_chandra (username_chandra, password_chandra, role_chandra) VALUES (%s, %s, %s)",
            (username, hashed_password, role)
        )
        conn.commit()
        print(f"User '{username}' berhasil ditambahkan dengan role '{role}'")
    except mysql.connector.Error as e:
        print("Terjadi error:", e)
    finally:
        conn.close()

# ================= RUN =================
if __name__ == "__main__":
    tambah_user()
