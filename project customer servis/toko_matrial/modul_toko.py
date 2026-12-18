# ============================================
# MODUL CUSTOM: modul_toko.py
# Sistem Toko Material "Bangun Jaya"
# ============================================

def validasi_jumlah_beli(jumlah):
    """Validasi jumlah barang yang dibeli harus positif"""
    try:
        jumlah_int = int(jumlah)
        if jumlah_int <= 0:
            raise ValueError("Jumlah beli harus lebih dari 0!")
        return True
    except ValueError as e:
        print(f"  [!] Error: {e}")
        return False

def validasi_nomor_hp(nomor):
    """Validasi nomor HP pelanggan"""
    try:
        nomor_int = int(nomor)
        if len(nomor) < 10 or len(nomor) > 13:
            raise ValueError("Nomor HP harus 10-13 digit!")
        return True
    except ValueError as e:
        print(f"  [!] Error: {e}")
        return False

def hitung_diskon_grosir(total_belanja):
    """Menghitung diskon khusus toko material (Grosir/Tukang)"""
    try:
        total = float(total_belanja)
        if total < 0:
            raise ValueError("Total belanja tidak boleh negatif!")
        
        if total >= 5000000:
            diskon = 0.10  
        elif total >= 1000000:
            diskon = 0.05  
        else:
            diskon = 0.00  
        
        potongan = total * diskon
        total_akhir = total - potongan
        return diskon, potongan, total_akhir
    except ValueError as e:
        print(f"  [!] Error: {e}")
        return 0, 0, 0

def generate_no_transaksi(nomor_terakhir):
    """Generate nomor transaksi otomatis"""
    try:
        nomor_baru = int(nomor_terakhir) + 1
        return f"TRX-{nomor_baru:05d}"
    except (ValueError, TypeError) as e:
        print(f"  [!] Error generate transaksi: {e}")
        return "TRX-00001"

def format_rupiah(angka):
    """Format angka menjadi format Rupiah"""
    try:
        angka = float(angka)
        return f"Rp {angka:,.0f}".replace(",", ".")
    except (ValueError, TypeError) as e:
        print(f"  [!] Error format rupiah: {e}")
        return "Rp 0"

# Konstanta dalam modul (Tuple)
KATEGORI_MATERIAL = (
    "Semen & Beton",
    "Cat & Pelapis",
    "Besi & Baja",
    "Perkakas Tangan",
    "Listrik & Lampu"
)

STATUS_PENGIRIMAN = (
    "Menunggu Pembayaran",
    "Sedang Dikemas",
    "Dalam Pengiriman",
    "Selesai Diterima"
)