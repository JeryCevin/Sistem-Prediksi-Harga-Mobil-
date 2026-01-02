# 🚗 BMW Car Price Prediction System

Sistem prediksi harga mobil bekas BMW menggunakan Machine Learning dengan framework Django. Aplikasi ini menggunakan model Random Forest yang telah dilatih dengan dataset mobil BMW untuk memberikan estimasi harga yang akurat berdasarkan spesifikasi mobil.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Django](https://img.shields.io/badge/Django-4.2.21-green.svg)
![Machine Learning](https://img.shields.io/badge/ML-Random%20Forest-orange.svg)

## 📋 Daftar Isi

- [Fitur Utama](#-fitur-utama)
- [Teknologi yang Digunakan](#-teknologi-yang-digunakan)
- [Struktur Project](#-struktur-project)
- [Instalasi](#-instalasi)
- [Cara Penggunaan](#-cara-penggunaan)
- [Model Machine Learning](#-model-machine-learning)
- [API Endpoints](#-api-endpoints)
- [Screenshot](#-screenshot)
- [Kontributor](#-kontributor)

## ✨ Fitur Utama

- 🤖 **Prediksi Harga Otomatis**: Menggunakan model Random Forest untuk prediksi harga yang akurat
- 🎨 **UI Modern**: Interface yang menarik dengan Tailwind CSS dan animasi interaktif
- 📊 **Validasi Data**: Membandingkan prediksi dengan harga asli dari dataset
- 🔍 **Input Validation**: Dropdown dinamis untuk model, transmisi, dan tipe bahan bakar
- 📱 **Responsive Design**: Tampilan yang optimal di berbagai ukuran layar
- 🌙 **Dark Mode**: Tema gelap yang nyaman untuk mata

## 🛠 Teknologi yang Digunakan

### Backend
- **Django 4.2.21**: Web framework Python
- **Python 3.9+**: Bahasa pemrograman utama
- **SQLite**: Database untuk development

### Machine Learning
- **scikit-learn 0.24.2**: Library untuk model Random Forest
- **pandas 1.2.4**: Data manipulation dan analysis
- **numpy 1.26.4**: Numerical computing
- **joblib 1.5.0**: Model serialization

### Frontend
- **Tailwind CSS**: Utility-first CSS framework
- **HTML5**: Markup language
- **JavaScript**: Client-side scripting

## 📁 Struktur Project

```
carprice/
├── carprice/                 # Konfigurasi utama Django
│   ├── __init__.py
│   ├── settings.py          # Pengaturan project
│   ├── urls.py              # URL routing utama
│   ├── wsgi.py              # WSGI configuration
│   └── asgi.py              # ASGI configuration
│
├── prediction/              # Aplikasi prediksi
│   ├── templates/
│   │   └── prediction/
│   │       └── form.html    # Template form prediksi
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py            # Database models (kosong)
│   ├── views.py             # Logic prediksi
│   ├── urls.py              # URL routing aplikasi
│   ├── bmw.csv              # Dataset BMW
│   ├── rf1_model_with_encoders.pkl  # Model ML + encoders
│   └── rf1_base_rf.pkl      # Model base
│
├── db.sqlite3               # Database SQLite
└── manage.py                # Django management script
```

## 🚀 Instalasi

### Prerequisites

Pastikan Anda telah menginstall:
- Python 3.9 atau lebih tinggi
- pip (Python package manager)
- Virtual environment (recommended)

### Langkah-langkah Instalasi

1. **Clone atau Download Project**
   ```bash
   cd e:\UAS IR\carprice
   ```

2. **Buat Virtual Environment**
   ```bash
   python -m venv .venv
   ```

3. **Aktifkan Virtual Environment**
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Install Dependencies**
   ```bash
   pip install django==4.2.21
   pip install pandas==1.2.4
   pip install numpy==1.26.4
   pip install scikit-learn==0.24.2
   pip install joblib==1.5.0
   ```

5. **Jalankan Migrasi Database** (opsional, karena tidak ada model database)
   ```bash
   python manage.py migrate
   ```

6. **Jalankan Server Development**
   ```bash
   python manage.py runserver
   ```

7. **Akses Aplikasi**
   
   Buka browser dan akses: `http://127.0.0.1:8000/`

## 💻 Cara Penggunaan

### 1. Mengakses Form Prediksi

Setelah server berjalan, buka `http://127.0.0.1:8000/` di browser Anda.

### 2. Mengisi Form

Masukkan spesifikasi mobil BMW yang ingin Anda prediksi harganya:

- **Model**: Pilih model BMW dari dropdown (contoh: " 1 Series", " 3 Series", dll)
- **Tahun**: Masukkan tahun produksi (1995-2022)
- **Jarak Tempuh**: Masukkan jarak tempuh dalam satuan mil
- **Tipe Bahan Bakar**: Pilih jenis bahan bakar (Diesel, Petrol, Hybrid, Electric)
- **Transmisi**: Pilih jenis transmisi (Automatic, Manual, Semi-Auto)
- **Ukuran Mesin**: Masukkan ukuran mesin dalam liter (contoh: 2.0)
- **Pajak Tahunan**: Masukkan nilai pajak tahunan
- **MPG**: Masukkan nilai Miles Per Gallon

### 3. Melihat Hasil Prediksi

Setelah klik tombol **"🔮 Prediksi Harga"**, sistem akan menampilkan:

- ✅ **Spesifikasi Mobil**: Ringkasan input yang Anda masukkan
- 💰 **Prediksi Harga**: Estimasi harga dalam Pound Sterling (£)
- 📊 **Harga Asli (CSV)**: Harga aktual dari dataset (jika ditemukan match yang identik)

## 🤖 Model Machine Learning

### Algoritma

Sistem ini menggunakan **Random Forest Regressor** dari scikit-learn untuk prediksi harga.

### Fitur yang Digunakan

Model dilatih dengan 7 fitur utama:
1. **model**: Model mobil BMW (encoded)
2. **year**: Tahun produksi
3. **transmission**: Jenis transmisi (encoded)
4. **mileage**: Jarak tempuh
5. **fuelType**: Tipe bahan bakar (encoded)
6. **tax**: Pajak tahunan
7. **mpg**: Miles per gallon (efisiensi bahan bakar)

### Preprocessing

- **Label Encoding**: Fitur kategorikal (model, transmission, fuelType) di-encode menggunakan LabelEncoder
- **Data Cleaning**: Whitespace trimming untuk konsistensi data

### Model Files

- `rf1_model_with_encoders.pkl`: Berisi model Random Forest dan 3 LabelEncoder (model, transmission, fuelType)
- `bmw.csv`: Dataset training yang berisi data mobil BMW bekas

## 🔌 API Endpoints

### GET `/`
Menampilkan form prediksi dengan dropdown choices yang diambil dari dataset.

**Response**: HTML form dengan pilihan model, fuel type, dan transmission

### POST `/`
Memproses prediksi harga berdasarkan input user.

**Request Body** (form-data):
```
model: string
year: integer
mileage: integer
fuel: string
trans: string
tax: integer
mpg: float
engine: float (tidak digunakan dalam prediksi saat ini)
```

**Response**: HTML dengan hasil prediksi dan spesifikasi mobil

## 📸 Screenshot

### Form Input
Interface modern dengan dark mode dan gradient background yang menarik.

### Hasil Prediksi
Menampilkan prediksi harga dengan animasi glow effect dan perbandingan dengan harga asli.

## 🎨 Fitur UI/UX

- **Animated Background**: Gradient animation yang smooth
- **Glow Effects**: Input focus dengan purple glow
- **Result Animation**: Prediksi harga dengan pulsing green glow
- **Responsive Grid**: Layout 2 kolom yang responsive
- **Custom Scrollbar**: Scrollbar dengan dark theme
- **Gradient Buttons**: Tombol dengan gradient purple-pink

## 📝 Catatan Penting

1. **Dataset**: Model dilatih dengan dataset BMW dari UK, sehingga harga dalam Pound Sterling (£)
2. **Akurasi**: Prediksi adalah estimasi dan dapat bervariasi tergantung kondisi aktual kendaraan
3. **Validasi**: Sistem mencoba mencocokkan input dengan data asli di CSV untuk validasi
4. **CSRF**: Form menggunakan CSRF protection dengan decorator `@csrf_exempt` pada view

## 🔧 Troubleshooting

### Error: Model tidak ditemukan
Pastikan file `rf1_model_with_encoders.pkl` dan `bmw.csv` ada di folder `prediction/`

### Error: Label tidak dikenali
Pastikan input model, fuel type, dan transmission sesuai dengan yang ada di dataset

### Server tidak bisa diakses
Periksa apakah port 8000 sudah digunakan aplikasi lain, atau gunakan port berbeda:
```bash
python manage.py runserver 8080
```

## 👨‍💻 Kontributor

Project ini dibuat sebagai **Tugas UAS Information Retrieval**.

## 📄 License

Project ini dibuat untuk keperluan akademis.

---

**© 2025 BMW Price Prediction AI. All rights reserved.**

*Dibuat dengan ❤️ menggunakan Django dan Machine Learning*
