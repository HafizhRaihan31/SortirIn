# ♻️ Waste Classification API (MobileNetV2 & FastAPI)

Repositori ini berisi kode backend untuk mendeteksi dan mengklasifikasikan 6 kategori sampah utama menggunakan model Deep Learning **MobileNetV2** (Transfer Learning) dan dibangun di atas framework **FastAPI**. API ini dideploy secara publik menggunakan platform **Railway**.

---

## 📋 Fitur Utama
* **Klasifikasi 6 Kelas Sampah:** Kardus, Kaca, Kertas, Logam, Organik, dan Plastik.
* **Performa Tinggi:** Menggunakan FastAPI yang mendukung proses asinkronus (*async/await*) untuk penanganan request yang cepat.
* **Skalabel & Ringan:** Arsitektur MobileNetV2 memangkas penggunaan RAM server tanpa mengorbankan akurasi sistem.
* **Auto Documentation:** Menyediakan dokumentasi interaktif bawaan melalui Swagger UI (`/docs`).

---

## 💻 Panduan Instalasi Lokal (Local Development)

Silakan salin dan jalankan seluruh blok perintah di bawah ini pada terminal atau command prompt perangkat Anda secara berurutan:

```bash
# 1. Clone Repositori & Masuk ke Folder Proyek
git clone [https://github.com/ahmdfqhhhhh/app-backend-sampah.git](https://github.com/ahmdfqhhhhh/app-backend-sampah.git)
cd app-backend-sampah

# 2. Buat & Aktifkan Lingkungan Virtual (Pilih sesuai OS Anda)
# Untuk Linux / macOS:
python3 -m venv venv && source venv/bin/activate
# Untuk Windows (Command Prompt):
# python -m venv venv && venv\Scripts\activate

# 3. Upgrade Pip & Instal Semua Dependensi Library
pip install --upgrade pip
pip install -r requirements.txt

# 4. Jalankan Server Lokal FastAPI Menggunakan Uvicorn
uvicorn app:app --host 127.0.0.1 --port 8080 --reload