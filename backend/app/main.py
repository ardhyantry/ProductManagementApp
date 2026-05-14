"""
Aplikasi utama FastAPI - Product Management API.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routes.products import router as products_router

# Buat tabel di database
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Management API",
    description=(
        "REST API untuk mengelola produk toko online sederhana. "
        "Mendukung operasi CRUD lengkap dengan validasi data."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Konfigurasi CORS agar frontend bisa mengakses API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Daftarkan router
app.include_router(products_router)


@app.get("/", tags=["Root"])
def root():
    """Endpoint root untuk mengecek status API."""
    return {
        "message": "Selamat datang di Product Management API",
        "version": "1.0.0",
        "docs": "/docs",
    }
