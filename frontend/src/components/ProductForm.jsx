import { useState, useEffect } from "react";
import "./ProductForm.css";
import { CATEGORIES } from "../utils/helpers";

function ProductForm({ product, onSubmit, onClose, loading }) {
  const isEditing = Boolean(product);

  const [formData, setFormData] = useState({
    name: "",
    description: "",
    price: "",
    stock: "",
    category: CATEGORIES[0],
    is_active: true,
  });

  const [errors, setErrors] = useState({});

  useEffect(() => {
    if (product) {
      setFormData({
        name: product.name,
        description: product.description,
        price: String(product.price),
        stock: String(product.stock),
        category: product.category,
        is_active: product.is_active,
      });
    }
  }, [product]);

  const validate = () => {
    const newErrors = {};
    if (!formData.name.trim()) newErrors.name = "Nama produk wajib diisi";
    if (!formData.description.trim()) newErrors.description = "Deskripsi wajib diisi";
    if (!formData.price || Number(formData.price) <= 0) newErrors.price = "Harga harus lebih dari 0";
    if (formData.stock === "" || Number(formData.stock) < 0) newErrors.stock = "Stok tidak boleh negatif";
    if (!formData.category) newErrors.category = "Kategori wajib dipilih";
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: type === "checkbox" ? checked : value,
    }));
    if (errors[name]) {
      setErrors((prev) => ({ ...prev, [name]: undefined }));
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!validate()) return;

    onSubmit({
      name: formData.name.trim(),
      description: formData.description.trim(),
      price: Number(formData.price),
      stock: Number(formData.stock),
      category: formData.category,
      is_active: formData.is_active,
    });
  };

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className="modal-content" onClick={(e) => e.stopPropagation()}>
        <div className="modal-header">
          <h2>{isEditing ? "Edit Produk" : "Tambah Produk Baru"}</h2>
          <button className="modal-close" onClick={onClose}>✕</button>
        </div>

        <form className="product-form" onSubmit={handleSubmit}>
          <div className="form-group">
            <label htmlFor="name">Nama Produk *</label>
            <input id="name" name="name" type="text" value={formData.name} onChange={handleChange}
              placeholder="Masukkan nama produk" className={errors.name ? "input-error" : ""} />
            {errors.name && <span className="error-text">{errors.name}</span>}
          </div>

          <div className="form-group">
            <label htmlFor="description">Deskripsi *</label>
            <textarea id="description" name="description" value={formData.description} onChange={handleChange}
              placeholder="Masukkan deskripsi produk" rows={3} className={errors.description ? "input-error" : ""} />
            {errors.description && <span className="error-text">{errors.description}</span>}
          </div>

          <div className="form-row">
            <div className="form-group">
              <label htmlFor="price">Harga (Rp) *</label>
              <input id="price" name="price" type="number" min="1" step="any" value={formData.price}
                onChange={handleChange} placeholder="0" className={errors.price ? "input-error" : ""} />
              {errors.price && <span className="error-text">{errors.price}</span>}
            </div>
            <div className="form-group">
              <label htmlFor="stock">Stok *</label>
              <input id="stock" name="stock" type="number" min="0" value={formData.stock}
                onChange={handleChange} placeholder="0" className={errors.stock ? "input-error" : ""} />
              {errors.stock && <span className="error-text">{errors.stock}</span>}
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="category">Kategori *</label>
            <select id="category" name="category" value={formData.category} onChange={handleChange}
              className={errors.category ? "input-error" : ""}>
              {CATEGORIES.map((cat) => (
                <option key={cat} value={cat}>{cat}</option>
              ))}
            </select>
            {errors.category && <span className="error-text">{errors.category}</span>}
          </div>

          <div className="form-group-inline">
            <label className="toggle-label">
              <input type="checkbox" name="is_active" checked={formData.is_active} onChange={handleChange} />
              <span className="toggle-switch" />
              <span>Produk Aktif</span>
            </label>
          </div>

          <div className="form-actions">
            <button type="button" className="btn btn-secondary" onClick={onClose} disabled={loading}>
              Batal
            </button>
            <button type="submit" className="btn btn-primary" disabled={loading}>
              {loading ? (
                <><span className="spinner" /> Menyimpan...</>
              ) : (
                isEditing ? "Simpan Perubahan" : "Tambah Produk"
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

export default ProductForm;
