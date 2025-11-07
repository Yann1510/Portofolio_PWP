Website ini adalah aplikasi web portofolio pribadi berbasis Flask yang berfungsi untuk menampilkan informasi tentang diri kamu, proyek-proyek yang telah kamu buat, serta keahlian (skills) yang kamu miliki.

Aplikasi ini memiliki dua sisi:
1. Halaman Publik (User View)
Menampilkan profil, foto, biodata singkat
Menampilkan daftar project dan detailnya
Menampilkan daftar skill beserta levelnya

2. Halaman Admin (Admin Dashboard)
Login untuk admin
Mengedit profil (nama, bio, dan foto)
Menambah, mengedit, dan menghapus project
Menambah, mengedit, dan menghapus skill

Dibangun menggunakan:
Backend: Flask (Python)
Frontend: HTML, CSS (Bootstrap)
Database: MySQL
ORM: SQLAlchemy
Form: Flask-WTF

1. Persiapan Awal
Pastikan sudah terinstal:
Python 3
MySQL
pip (package manager)

2. Clone atau Simpan Proyek
Simpan semua file proyek (misalnya app.py, templates/, static/, dll) di satu folder.
Contoh:
D:\flask_portfolio\

3. Buat Virtual Environment (opsional tapi disarankan)
python -m venv venv
venv\Scripts\activate  # di Windows
# atau
source venv/bin/activate  # di Linux/Mac

4. Instal Dependensi
Jalankan perintah ini di terminal:
pip install -r requirements.txt
Jika belum punya file requirements.txt, kamu bisa install manual:
pip install flask flask_sqlalchemy flask_wtf flask_bcrypt mysqlclient

5. Atur Database MySQL
Masuk ke MySQL dan buat database baru:
CREATE DATABASE portfolio;

6. Jalankan Aplikasi
Di terminal, jalankan:
python app.py
Jika berhasil, akan muncul pesan seperti:
 * Running on http://127.0.0.1:5000/
Buka di browser:
http://localhost:5000

7. Login ke Halaman Admin
Buka:
http://localhost:5000/admin/login
Login dengan akun default:
Username: admin
Password: admin123
Setelah login, kamu bisa mengedit profil, menambah project, dan skill.

8. Upload Foto & Tambah Project
Masuk ke menu Edit Profil untuk upload foto.
Masuk ke Projects untuk tambah proyek baru.
Masuk ke Skills untuk tambah skill baru.

<img width="1919" height="1877" alt="screencapture-127-0-0-1-5000-2025-11-07-17_16_46" src="https://github.com/user-attachments/assets/db6484b7-53c7-415c-99ed-392020e00b4e" />
<img width="1919" height="972" alt="image" src="https://github.com/user-attachments/assets/21d2ada4-6042-4695-a935-4f68e5bff9cc" />
<img width="1919" height="970" alt="image" src="https://github.com/user-attachments/assets/fb73f220-0a64-4721-9809-2cad0c31d039" />
<img width="1919" height="972" alt="image" src="https://github.com/user-attachments/assets/aa56351b-0d2f-41ec-a11f-71d6f9bf818c" />
<img width="1919" height="970" alt="image" src="https://github.com/user-attachments/assets/b141a2ba-3e65-4a37-9e09-7a0fd00c9503" />
<img width="1919" height="972" alt="image" src="https://github.com/user-attachments/assets/366d4714-a79b-415d-8f3e-684684a46cbc" />
