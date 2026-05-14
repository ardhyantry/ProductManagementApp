"""
Pydantic schemas untuk validasi request/response produk.
"""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ConfigDict


class ProductBase(BaseModel):
    """Schema dasar untuk produk."""

    name: str = Field(
        ...,
        min_length=1,
        max_length=255,
        description="Nama produk",
        examples=["Kaos Polos Hitam"],
    )
    description: str = Field(
        ...,
        min_length=1,
        max_length=1000,
        description="Deskripsi produk",
        examples=["Kaos polos bahan cotton combed 30s"],
    )
    price: float = Field(
        ...,
        gt=0,
        description="Harga produk (harus lebih dari 0)",
        examples=[75000.0],
    )
    stock: int = Field(
        ...,
        ge=0,
        description="Jumlah stok produk (tidak boleh negatif)",
        examples=[100],
    )
    category: str = Field(
        ...,
        min_length=1,
        max_length=100,
        description="Kategori produk",
        examples=["Pakaian"],
    )
    is_active: bool = Field(
        default=True,
        description="Status aktif produk",
    )


class ProductCreate(ProductBase):
    """Schema untuk membuat produk baru."""

    pass


class ProductUpdate(BaseModel):
    """
    Schema untuk memperbarui produk.
    Semua field bersifat opsional agar bisa partial update.
    """

    name: Optional[str] = Field(
        None,
        min_length=1,
        max_length=255,
        description="Nama produk",
    )
    description: Optional[str] = Field(
        None,
        min_length=1,
        max_length=1000,
        description="Deskripsi produk",
    )
    price: Optional[float] = Field(
        None,
        gt=0,
        description="Harga produk (harus lebih dari 0)",
    )
    stock: Optional[int] = Field(
        None,
        ge=0,
        description="Jumlah stok produk",
    )
    category: Optional[str] = Field(
        None,
        min_length=1,
        max_length=100,
        description="Kategori produk",
    )
    is_active: Optional[bool] = Field(
        None,
        description="Status aktif produk",
    )


class ProductResponse(ProductBase):
    """Schema response untuk produk."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    created_at: datetime
    updated_at: datetime


class MessageResponse(BaseModel):
    """Schema response untuk pesan umum."""

    message: str
    detail: Optional[str] = None
