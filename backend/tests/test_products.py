"""
Unit tests untuk endpoint produk.
Menggunakan database SQLite in-memory untuk isolasi test.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app

# Database in-memory untuk testing
TEST_DATABASE_URL = "sqlite:///./test_products.db"
test_engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    """Override dependency database untuk testing."""
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_database():
    """Setup dan teardown database untuk setiap test."""
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


# === Data contoh untuk testing ===

SAMPLE_PRODUCT = {
    "name": "Kaos Polos Hitam",
    "description": "Kaos polos bahan cotton combed 30s",
    "price": 75000.0,
    "stock": 100,
    "category": "Pakaian",
    "is_active": True,
}

SAMPLE_PRODUCT_2 = {
    "name": "Celana Jeans Slim Fit",
    "description": "Celana jeans pria model slim fit",
    "price": 250000.0,
    "stock": 50,
    "category": "Pakaian",
    "is_active": True,
}


# === Test Root Endpoint ===


class TestRootEndpoint:
    """Test untuk endpoint root."""

    def test_root_returns_welcome_message(self):
        """Root endpoint harus mengembalikan pesan selamat datang."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data


# === Test POST /products ===


class TestCreateProduct:
    """Test untuk membuat produk baru."""

    def test_create_product_success(self):
        """Berhasil membuat produk dengan data valid."""
        response = client.post("/products", json=SAMPLE_PRODUCT)
        assert response.status_code == 201

        data = response.json()
        assert data["name"] == SAMPLE_PRODUCT["name"]
        assert data["description"] == SAMPLE_PRODUCT["description"]
        assert data["price"] == SAMPLE_PRODUCT["price"]
        assert data["stock"] == SAMPLE_PRODUCT["stock"]
        assert data["category"] == SAMPLE_PRODUCT["category"]
        assert data["is_active"] is True
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_create_product_missing_name(self):
        """Gagal membuat produk tanpa nama."""
        invalid_data = {**SAMPLE_PRODUCT}
        del invalid_data["name"]
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_missing_description(self):
        """Gagal membuat produk tanpa deskripsi."""
        invalid_data = {**SAMPLE_PRODUCT}
        del invalid_data["description"]
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_negative_price(self):
        """Gagal membuat produk dengan harga negatif."""
        invalid_data = {**SAMPLE_PRODUCT, "price": -100}
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_zero_price(self):
        """Gagal membuat produk dengan harga nol."""
        invalid_data = {**SAMPLE_PRODUCT, "price": 0}
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_negative_stock(self):
        """Gagal membuat produk dengan stok negatif."""
        invalid_data = {**SAMPLE_PRODUCT, "stock": -5}
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_empty_name(self):
        """Gagal membuat produk dengan nama kosong."""
        invalid_data = {**SAMPLE_PRODUCT, "name": ""}
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_empty_category(self):
        """Gagal membuat produk dengan kategori kosong."""
        invalid_data = {**SAMPLE_PRODUCT, "category": ""}
        response = client.post("/products", json=invalid_data)
        assert response.status_code == 422

    def test_create_product_default_is_active(self):
        """Produk baru default-nya aktif jika is_active tidak dikirim."""
        data = {**SAMPLE_PRODUCT}
        del data["is_active"]
        response = client.post("/products", json=data)
        assert response.status_code == 201
        assert response.json()["is_active"] is True


# === Test GET /products ===


class TestGetProducts:
    """Test untuk mengambil daftar produk."""

    def test_get_products_empty(self):
        """Mengembalikan list kosong jika belum ada produk."""
        response = client.get("/products")
        assert response.status_code == 200
        assert response.json() == []

    def test_get_products_with_data(self):
        """Mengembalikan semua produk yang ada."""
        client.post("/products", json=SAMPLE_PRODUCT)
        client.post("/products", json=SAMPLE_PRODUCT_2)

        response = client.get("/products")
        assert response.status_code == 200

        data = response.json()
        assert len(data) == 2

    def test_get_products_filter_by_category(self):
        """Filter produk berdasarkan kategori."""
        client.post("/products", json=SAMPLE_PRODUCT)
        client.post(
            "/products",
            json={**SAMPLE_PRODUCT_2, "category": "Elektronik"},
        )

        response = client.get("/products?category=Pakaian")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["category"] == "Pakaian"

    def test_get_products_filter_by_active_status(self):
        """Filter produk berdasarkan status aktif."""
        client.post("/products", json=SAMPLE_PRODUCT)
        client.post("/products", json={**SAMPLE_PRODUCT_2, "is_active": False})

        response = client.get("/products?is_active=true")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["is_active"] is True

    def test_get_products_search_by_name(self):
        """Cari produk berdasarkan nama."""
        client.post("/products", json=SAMPLE_PRODUCT)
        client.post("/products", json=SAMPLE_PRODUCT_2)

        response = client.get("/products?search=Kaos")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert "Kaos" in data[0]["name"]


# === Test GET /products/:id ===


class TestGetProduct:
    """Test untuk mengambil satu produk berdasarkan ID."""

    def test_get_product_success(self):
        """Berhasil mengambil produk yang ada."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        response = client.get(f"/products/{product_id}")
        assert response.status_code == 200
        assert response.json()["id"] == product_id
        assert response.json()["name"] == SAMPLE_PRODUCT["name"]

    def test_get_product_not_found(self):
        """Mengembalikan 404 untuk produk yang tidak ada."""
        response = client.get("/products/99999")
        assert response.status_code == 404
        assert "tidak ditemukan" in response.json()["detail"]


# === Test PUT /products/:id ===


class TestUpdateProduct:
    """Test untuk memperbarui produk."""

    def test_update_product_success(self):
        """Berhasil memperbarui produk."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        update_data = {"name": "Kaos Polos Putih", "price": 85000.0}
        response = client.put(f"/products/{product_id}", json=update_data)
        assert response.status_code == 200
        assert response.json()["name"] == "Kaos Polos Putih"
        assert response.json()["price"] == 85000.0
        # Field lain tetap sama
        assert response.json()["description"] == SAMPLE_PRODUCT["description"]

    def test_update_product_partial(self):
        """Berhasil memperbarui hanya satu field."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        response = client.put(f"/products/{product_id}", json={"stock": 200})
        assert response.status_code == 200
        assert response.json()["stock"] == 200
        assert response.json()["name"] == SAMPLE_PRODUCT["name"]

    def test_update_product_not_found(self):
        """Mengembalikan 404 untuk produk yang tidak ada."""
        response = client.put("/products/99999", json={"name": "Test"})
        assert response.status_code == 404

    def test_update_product_invalid_price(self):
        """Gagal memperbarui dengan harga tidak valid."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        response = client.put(f"/products/{product_id}", json={"price": -100})
        assert response.status_code == 422

    def test_update_product_toggle_active(self):
        """Berhasil mengubah status aktif produk."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        response = client.put(f"/products/{product_id}", json={"is_active": False})
        assert response.status_code == 200
        assert response.json()["is_active"] is False


# === Test DELETE /products/:id ===


class TestDeleteProduct:
    """Test untuk menghapus produk."""

    def test_delete_product_success(self):
        """Berhasil menghapus produk."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        response = client.delete(f"/products/{product_id}")
        assert response.status_code == 200
        assert "berhasil dihapus" in response.json()["message"]

        # Pastikan produk sudah tidak ada
        get_response = client.get(f"/products/{product_id}")
        assert get_response.status_code == 404

    def test_delete_product_not_found(self):
        """Mengembalikan 404 untuk produk yang tidak ada."""
        response = client.delete("/products/99999")
        assert response.status_code == 404

    def test_delete_product_no_longer_in_list(self):
        """Produk yang dihapus tidak muncul di daftar."""
        create_response = client.post("/products", json=SAMPLE_PRODUCT)
        product_id = create_response.json()["id"]

        client.delete(f"/products/{product_id}")

        response = client.get("/products")
        assert response.status_code == 200
        assert len(response.json()) == 0
