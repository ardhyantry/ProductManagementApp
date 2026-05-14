/**
 * Memformat angka sebagai mata uang Rupiah.
 */
export function formatRupiah(number) {
  return new Intl.NumberFormat("id-ID", {
    style: "currency",
    currency: "IDR",
    minimumFractionDigits: 0,
    maximumFractionDigits: 0,
  }).format(number);
}

/**
 * Memformat tanggal ke format Indonesia.
 */
export function formatDate(dateString) {
  return new Intl.DateTimeFormat("id-ID", {
    day: "numeric",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  }).format(new Date(dateString));
}

/**
 * Daftar kategori yang tersedia.
 */
export const CATEGORIES = [
  "Pakaian",
  "Elektronik",
  "Makanan & Minuman",
  "Kesehatan",
  "Peralatan Rumah",
  "Olahraga",
  "Buku",
  "Aksesoris",
  "Lainnya",
];
