import "./ProductCard.css";
import { formatRupiah, formatDate } from "../utils/helpers";

function ProductCard({ product, onEdit, onDelete, onToggleActive, style }) {
  return (
    <div className={`product-card ${!product.is_active ? "inactive" : ""}`} style={style}>
      <div className="card-header">
        <div className="card-badges">
          <span className={`badge badge-category`}>{product.category}</span>
          <span
            className={`badge ${product.is_active ? "badge-active" : "badge-inactive"}`}
            onClick={() => onToggleActive(product)}
            role="button"
            tabIndex={0}
            title={product.is_active ? "Klik untuk nonaktifkan" : "Klik untuk aktifkan"}
          >
            <span className="status-dot" />
            {product.is_active ? "Aktif" : "Nonaktif"}
          </span>
        </div>
      </div>

      <div className="card-body">
        <h3 className="card-title">{product.name}</h3>
        <p className="card-description">{product.description}</p>

        <div className="card-meta">
          <div className="meta-item">
            <span className="meta-label">Harga</span>
            <span className="meta-value price">{formatRupiah(product.price)}</span>
          </div>
          <div className="meta-item">
            <span className="meta-label">Stok</span>
            <span className={`meta-value stock ${product.stock <= 10 ? "low-stock" : ""}`}>
              {product.stock} unit
            </span>
          </div>
        </div>
      </div>

      <div className="card-footer">
        <span className="card-date" title={formatDate(product.updated_at)}>
          Diperbarui {formatDate(product.updated_at)}
        </span>
        <div className="card-actions">
          <button className="btn-icon btn-edit" onClick={() => onEdit(product)} title="Edit produk">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
              <path d="M11 4H4a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2v-7" />
              <path d="M18.5 2.5a2.121 2.121 0 013 3L12 15l-4 1 1-4 9.5-9.5z" />
            </svg>
          </button>
          <button className="btn-icon btn-delete" onClick={() => onDelete(product)} title="Hapus produk">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round">
              <polyline points="3 6 5 6 21 6" />
              <path d="M19 6v14a2 2 0 01-2 2H7a2 2 0 01-2-2V6m3 0V4a2 2 0 012-2h4a2 2 0 012 2v2" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  );
}

export default ProductCard;
