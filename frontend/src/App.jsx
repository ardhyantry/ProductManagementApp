import { useState, useEffect, useCallback } from "react";
import "./App.css";
import Header from "./components/Header";
import ProductList from "./components/ProductList";
import ProductForm from "./components/ProductForm";
import DeleteModal from "./components/DeleteModal";
import Toast from "./components/Toast";
import {
  getProducts,
  createProduct,
  updateProduct,
  deleteProduct,
} from "./services/api";

function App() {
  // State untuk data produk
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // State untuk filter & pencarian
  const [searchQuery, setSearchQuery] = useState("");
  const [filterCategory, setFilterCategory] = useState("");
  const [filterStatus, setFilterStatus] = useState("");

  // State untuk form modal
  const [showForm, setShowForm] = useState(false);
  const [editingProduct, setEditingProduct] = useState(null);
  const [formLoading, setFormLoading] = useState(false);

  // State untuk delete modal
  const [deletingProduct, setDeletingProduct] = useState(null);
  const [deleteLoading, setDeleteLoading] = useState(false);

  // State untuk toast notifications
  const [toast, setToast] = useState(null);

  /**
   * Menampilkan notifikasi toast.
   */
  const showToast = useCallback((message, type = "success") => {
    setToast({ message, type });
  }, []);

  /**
   * Mengambil data produk dari API.
   */
  const fetchProducts = useCallback(async () => {
    setLoading(true);
    setError(null);

    try {
      const data = await getProducts({
        search: searchQuery || undefined,
        category: filterCategory || undefined,
        isActive: filterStatus || undefined,
      });
      setProducts(data);
    } catch (err) {
      setError(err.message || "Gagal memuat data produk");
    } finally {
      setLoading(false);
    }
  }, [searchQuery, filterCategory, filterStatus]);

  useEffect(() => {
    fetchProducts();
  }, [fetchProducts]);

  /**
   * Handler untuk menambah produk.
   */
  const handleAddProduct = () => {
    setEditingProduct(null);
    setShowForm(true);
  };

  /**
   * Handler untuk mengedit produk.
   */
  const handleEditProduct = (product) => {
    setEditingProduct(product);
    setShowForm(true);
  };

  /**
   * Handler untuk submit form (tambah/edit).
   */
  const handleFormSubmit = async (formData) => {
    setFormLoading(true);

    try {
      if (editingProduct) {
        await updateProduct(editingProduct.id, formData);
        showToast("Produk berhasil diperbarui!");
      } else {
        await createProduct(formData);
        showToast("Produk berhasil ditambahkan!");
      }

      setShowForm(false);
      setEditingProduct(null);
      await fetchProducts();
    } catch (err) {
      showToast(err.message || "Gagal menyimpan produk", "error");
    } finally {
      setFormLoading(false);
    }
  };

  /**
   * Handler untuk toggle status aktif produk.
   */
  const handleToggleActive = async (product) => {
    try {
      await updateProduct(product.id, { is_active: !product.is_active });
      showToast(
        product.is_active
          ? `"${product.name}" dinonaktifkan`
          : `"${product.name}" diaktifkan`
      );
      await fetchProducts();
    } catch (err) {
      showToast(err.message || "Gagal mengubah status produk", "error");
    }
  };

  /**
   * Handler untuk konfirmasi hapus produk.
   */
  const handleDeleteConfirm = async () => {
    if (!deletingProduct) return;

    setDeleteLoading(true);
    try {
      await deleteProduct(deletingProduct.id);
      showToast(`"${deletingProduct.name}" berhasil dihapus`);
      setDeletingProduct(null);
      await fetchProducts();
    } catch (err) {
      showToast(err.message || "Gagal menghapus produk", "error");
    } finally {
      setDeleteLoading(false);
    }
  };

  return (
    <div className="app">
      <Header
        onAddProduct={handleAddProduct}
        searchQuery={searchQuery}
        onSearchChange={setSearchQuery}
        filterCategory={filterCategory}
        onFilterCategoryChange={setFilterCategory}
        filterStatus={filterStatus}
        onFilterStatusChange={setFilterStatus}
        productCount={products.length}
      />

      <main className="main-content">
        <ProductList
          products={products}
          loading={loading}
          error={error}
          onEdit={handleEditProduct}
          onDelete={setDeletingProduct}
          onToggleActive={handleToggleActive}
          onRetry={fetchProducts}
        />
      </main>

      {showForm && (
        <ProductForm
          product={editingProduct}
          onSubmit={handleFormSubmit}
          onClose={() => {
            setShowForm(false);
            setEditingProduct(null);
          }}
          loading={formLoading}
        />
      )}

      {deletingProduct && (
        <DeleteModal
          product={deletingProduct}
          onConfirm={handleDeleteConfirm}
          onCancel={() => setDeletingProduct(null)}
          loading={deleteLoading}
        />
      )}

      {toast && (
        <Toast
          message={toast.message}
          type={toast.type}
          onClose={() => setToast(null)}
        />
      )}
    </div>
  );
}

export default App;
