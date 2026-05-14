# 🛍️ Product Management Mini App

Aplikasi manajemen produk sederhana untuk toko online, dibangun dengan **FastAPI** (backend) dan **React + Vite** (frontend).

## 📋 Fitur

### Backend (REST API)
- ✅ CRUD lengkap produk (Create, Read, Update, Delete)
- ✅ Validasi field wajib dengan Pydantic
- ✅ HTTP status code yang sesuai (200, 201, 400, 404, 422)
- ✅ Penanganan error (not found, validasi)
- ✅ Filter berdasarkan kategori, status aktif, dan pencarian nama
- ✅ Database SQLite dengan SQLAlchemy ORM
- ✅ Unit tests (25 test cases)
- ✅ Dokumentasi API otomatis (Swagger UI)

### Frontend (React UI)
- ✅ Daftar produk dalam bentuk card
- ✅ Form tambah produk baru
- ✅ Form edit produk
- ✅ Hapus produk dengan konfirmasi
- ✅ Toggle status aktif/nonaktif
- ✅ Pencarian dan filter (kategori, status)
- ✅ Loading state (skeleton)
- ✅ Error state dengan tombol retry
- ✅ Notifikasi toast
- ✅ Responsive layout
- ✅ Dark theme modern

## 🛠️ Tech Stack

| Layer    | Teknologi                  |
|----------|----------------------------|
| Backend  | Python, FastAPI, SQLAlchemy |
| Database | SQLite                     |
| Frontend | React, Vite, Vanilla CSS   |
| Testing  | Pytest                     |

## 📁 Struktur Proyek

```
Product Management Mini App/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py          # Entry point FastAPI
│   │   ├── database.py      # Konfigurasi database
│   │   ├── models.py        # Model SQLAlchemy
│   │   ├── schemas.py       # Pydantic schemas
│   │   └── routes/
│   │       └── products.py  # Endpoint CRUD produk
│   ├── tests/
│   │   └── test_products.py # Unit tests
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/      # Komponen React
│   │   ├── services/        # API service layer
│   │   ├── utils/            # Helper functions
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
├── .gitignore
└── README.md
```

## 🚀 Cara Menjalankan

### Prasyarat
- Python 3.10+ (dengan `uv` atau `pip`)
- Node.js 18+

### 1. Backend

```bash
# Masuk ke folder backend
cd backend

# Buat virtual environment & install dependencies
uv venv .venv
uv pip install -r requirements.txt

# ATAU jika menggunakan pip biasa:
# python -m venv .venv
# .venv\Scripts\activate  (Windows)
# source .venv/bin/activate  (Mac/Linux)
# pip install -r requirements.txt

# Jalankan server
.venv/Scripts/uvicorn app.main:app --reload --port 8000
```

Server akan berjalan di `http://localhost:8000`

📖 **Dokumentasi API**: Buka `http://localhost:8000/docs` untuk Swagger UI

### 2. Frontend

```bash
# Masuk ke folder frontend
cd frontend

# Install dependencies
npm install

# Jalankan dev server
npm run dev
```

Frontend akan berjalan di `http://localhost:5173`

## 📡 API Endpoints

| Method | Endpoint         | Deskripsi                    | Status Code    |
|--------|------------------|------------------------------|----------------|
| GET    | `/products`      | Ambil semua produk           | 200            |
| GET    | `/products/:id`  | Ambil produk berdasarkan ID  | 200 / 404      |
| POST   | `/products`      | Tambah produk baru           | 201 / 422      |
| PUT    | `/products/:id`  | Perbarui produk              | 200 / 404 / 422|
| DELETE | `/products/:id`  | Hapus produk                 | 200 / 404      |

### Query Parameters (GET /products)

| Parameter   | Tipe    | Deskripsi                     |
|-------------|---------|-------------------------------|
| `search`    | string  | Cari berdasarkan nama produk  |
| `category`  | string  | Filter berdasarkan kategori   |
| `is_active` | boolean | Filter berdasarkan status     |

### Contoh Request Body (POST /products)

```json
{
  "name": "Kaos Polos Hitam",
  "description": "Kaos polos bahan cotton combed 30s",
  "price": 75000,
  "stock": 100,
  "category": "Pakaian",
  "is_active": true
}
```

### Contoh Response

```json
{
  "id": 1,
  "name": "Kaos Polos Hitam",
  "description": "Kaos polos bahan cotton combed 30s",
  "price": 75000.0,
  "stock": 100,
  "category": "Pakaian",
  "is_active": true,
  "created_at": "2026-05-12T18:00:00",
  "updated_at": "2026-05-12T18:00:00"
}
```

## 🧪 Menjalankan Tests

```bash
cd backend
.venv/Scripts/python -m pytest tests/ -v
```

Hasil: **25 test cases** mencakup:
- CRUD operations
- Validasi input (harga negatif, field kosong, dll)
- Error handling (404 not found)
- Filter dan pencarian
- Toggle status aktif
