const API_BASE_URL = "http://localhost:8000";

/**
 * Helper untuk melakukan fetch dengan penanganan error.
 */
async function apiFetch(endpoint, options = {}) {
  const url = `${API_BASE_URL}${endpoint}`;

  const config = {
    headers: {
      "Content-Type": "application/json",
    },
    ...options,
  };

  const response = await fetch(url, config);

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);
    const message =
      errorData?.detail || `Terjadi kesalahan (HTTP ${response.status})`;
    throw new Error(message);
  }

  return response.json();
}

/**
 * Mengambil semua produk dengan opsi filter.
 */
export async function getProducts({ category, isActive, search } = {}) {
  const params = new URLSearchParams();
  if (category) params.append("category", category);
  if (isActive !== undefined && isActive !== null && isActive !== "")
    params.append("is_active", isActive);
  if (search) params.append("search", search);

  const queryString = params.toString();
  const endpoint = `/products${queryString ? `?${queryString}` : ""}`;

  return apiFetch(endpoint);
}

/**
 * Mengambil satu produk berdasarkan ID.
 */
export async function getProduct(id) {
  return apiFetch(`/products/${id}`);
}

/**
 * Membuat produk baru.
 */
export async function createProduct(productData) {
  return apiFetch("/products", {
    method: "POST",
    body: JSON.stringify(productData),
  });
}

/**
 * Memperbarui produk.
 */
export async function updateProduct(id, productData) {
  return apiFetch(`/products/${id}`, {
    method: "PUT",
    body: JSON.stringify(productData),
  });
}

/**
 * Menghapus produk.
 */
export async function deleteProduct(id) {
  return apiFetch(`/products/${id}`, {
    method: "DELETE",
  });
}
