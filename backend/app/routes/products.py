"""
Route handler untuk endpoint produk (CRUD).
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Product
from app.schemas import ProductCreate, ProductUpdate, ProductResponse, MessageResponse

router = APIRouter(prefix="/products", tags=["Produk"])


@router.get(
    "",
    response_model=list[ProductResponse],
    summary="Ambil Semua Produk",
    description="Mengambil daftar semua produk dengan opsi filter berdasarkan kategori dan status aktif.",
)
def get_products(
    category: Optional[str] = Query(None, description="Filter berdasarkan kategori"),
    is_active: Optional[bool] = Query(None, description="Filter berdasarkan status aktif"),
    search: Optional[str] = Query(None, description="Cari berdasarkan nama produk"),
    db: Session = Depends(get_db),
):
    """Mengambil daftar semua produk dengan opsi filter."""
    query = db.query(Product)

    if category:
        query = query.filter(Product.category == category)
    if is_active is not None:
        query = query.filter(Product.is_active == is_active)
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    products = query.order_by(Product.created_at.desc()).all()
    return products


@router.get(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Ambil Produk Berdasarkan ID",
    description="Mengambil detail satu produk berdasarkan ID.",
)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Mengambil satu produk berdasarkan ID."""
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produk dengan ID {product_id} tidak ditemukan",
        )

    return product


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Tambah Produk Baru",
    description="Membuat produk baru dengan data yang diberikan.",
)
def create_product(product_data: ProductCreate, db: Session = Depends(get_db)):
    """Membuat produk baru."""
    new_product = Product(**product_data.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product


@router.put(
    "/{product_id}",
    response_model=ProductResponse,
    summary="Perbarui Produk",
    description="Memperbarui data produk yang sudah ada berdasarkan ID.",
)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db),
):
    """Memperbarui produk berdasarkan ID."""
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produk dengan ID {product_id} tidak ditemukan",
        )

    # Hanya update field yang dikirim (bukan None)
    update_data = product_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tidak ada data yang diberikan untuk diperbarui",
        )

    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)
    return product


@router.delete(
    "/{product_id}",
    response_model=MessageResponse,
    summary="Hapus Produk",
    description="Menghapus produk berdasarkan ID.",
)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    """Menghapus produk berdasarkan ID."""
    product = db.query(Product).filter(Product.id == product_id).first()

    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Produk dengan ID {product_id} tidak ditemukan",
        )

    product_name = product.name
    db.delete(product)
    db.commit()

    return MessageResponse(
        message="Produk berhasil dihapus",
        detail=f"Produk '{product_name}' (ID: {product_id}) telah dihapus",
    )
