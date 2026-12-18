# ============================================
# PROJECT: SISTEM KASIR & KOMPLAIN TOKO MATERIAL
# Toko Material "Bangun Jaya"
# ============================================

# --- G. MODUL & EKSEPSI: Import modul custom ---
import modul_toko as mt

# ============================================
# A. TIPE DATA & VARIABLE (WAJIB DI BAGIAN ATAS!)
# ============================================
nama_toko = "Toko Material Bangun Jaya"      
versi_sistem = 2.0                            
jumlah_kasir = 3                              
is_toko_buka = True                           
data_transaksi = []                           # <-- INI LIST KOSONGNYA!
nomor_transaksi = 0                           
rating_toko = (5, 4, 3, 2, 1)                

# ============================================
# E. LIST DAN TUPLE - Data awal barang
# ============================================
stok_barang = [
    {"kode": "M001", "nama": "Semen Tiga Roda 50kg", "kategori": "Semen & Beton", "harga": 75000, "stok": 100},
    {"kode": "M002", "nama": "Cat Dulux Interior 5kg", "kategori": "Cat & Pelapis", "harga": 350000, "stok": 50},
    {"kode": "M003", "nama": "Besi Beton 10mm",        "kategori": "Besi & Baja",   "harga": 85000, "stok": 200},
    {"kode": "M004", "nama": "Bor Listrik Makita",     "kategori": "Perkakas Tangan","harga": 1200000, "stok": 15},
    {"kode": "M005", "nama": "Kabel NYM 2x1.5mm",      "kategori": "Listrik & Lampu","harga": 15000, "stok": 500}
]

metode_pembayaran = ("Tunai", "Transfer Bank", "QRIS", "Tempo (Khusus Tukang)")

# ============================================
# F. FUNGSI-FUNGSI
# ============================================

def tampilkan_header():
    print("=" * 55)
    print(f"  {nama_toko}")
    print(f"  Versi Sistem: {versi_sistem} | Kasir Aktif: {jumlah_kasir}")
    print("=" * 55)

def tampilkan_menu():
    print("\n--- MENU UTAMA TOKO ---")
    print("1. Transaksi Pembelian Baru")
    print("2. Lihat Riwayat Transaksi")
    print("3. Cek Stok Barang")
    print("4. Komplain Pengiriman")
    print("5. Hitung Diskon Grosir")
    print("6. Laporan Harian")
    print("0. Tutup Toko (Keluar)")
    print("-" * 30)

def transaksi_pembelian():
    print("\n=== TRANSAKSI PEMBELIAN BARU ===")
    try:
        nama_pembeli = input("Nama Pembeli/Tukang : ").strip().title()
        if len(nama_pembeli) < 3:
            raise ValueError("Nama minimal 3 karakter!")
        
        no_hp = input("Nomor HP              : ").strip()
        if not mt.validasi_nomor_hp(no_hp):
            return
        
        print("\n--- Daftar Barang Tersedia ---")
        for i, barang in enumerate(stok_barang, 1):
            print(f"  {i}. [{barang['kode']}] {barang['nama']} - {mt.format_rupiah(barang['harga'])} (Stok: {barang['stok']})")
        
        pilihan_barang = int(input("\nPilih nomor barang (1-5): "))
        if pilihan_barang < 1 or pilihan_barang > 5:
            raise ValueError("Pilihan barang tidak valid!")
        
        barang_dipilih = stok_barang[pilihan_barang - 1]
        
        jumlah_beli = int(input("Jumlah yang dibeli    : "))
        if jumlah_beli > barang_dipilih['stok']:
            raise ValueError(f"Stok tidak cukup! Sisa stok hanya {barang_dipilih['stok']}")
        if jumlah_beli <= 0:
            raise ValueError("Jumlah beli harus lebih dari 0!")
        
        total_harga = barang_dipilih['harga'] * jumlah_beli
        
        print("\nMetode Pembayaran:")
        for i, metode in enumerate(metode_pembayaran, 1):
            print(f"  {i}. {metode}")
        pilih_bayar = int(input("Pilih metode (1-4): "))
        if pilih_bayar < 1 or pilih_bayar > 4:
            raise ValueError("Metode pembayaran tidak valid!")
        metode_dipilih = metode_pembayaran[pilih_bayar - 1]
        
        barang_dipilih['stok'] -= jumlah_beli
        
        global nomor_transaksi
        nomor_transaksi += 1
        nomor_trx = mt.generate_no_transaksi(nomor_transaksi)
        
        trx = {
            "no_trx": nomor_trx,
            "pembeli": nama_pembeli,
            "hp": no_hp,
            "barang": barang_dipilih['nama'],
            "jumlah": jumlah_beli,
            "total": total_harga,
            "metode": metode_dipilih,
            "status": "Lunas"
        }
        
        data_transaksi.append(trx)
        
        print(f"\n  [✓] Transaksi Berhasil!")
        print(f"  No. Transaksi : {nomor_trx}")
        print(f"  Pembeli       : {nama_pembeli}")
        print(f"  Barang        : {barang_dipilih['nama']} x{jumlah_beli}")
        print(f"  Total Bayar   : {mt.format_rupiah(total_harga)}")
        print(f"  Metode        : {metode_dipilih}")
        
    except ValueError as e:
        print(f"  [!] Error: {e}")
    except Exception as e:
        print(f"  [!] Terjadi kesalahan sistem: {e}")

def lihat_transaksi():
    print("\n=== RIWAYAT TRANSAKSI ===")
    if len(data_transaksi) == 0:
        print("  Belum ada transaksi hari ini.")
        return
    
    print(f"{'No':<4} {'No. TRX':<12} {'Pembeli':<15} {'Barang':<25} {'Total':<12}")
    print("-" * 70)
    for index, trx in enumerate(data_transaksi, 1):
        print(f"{index:<4} {trx['no_trx']:<12} {trx['pembeli']:<15} "
              f"{trx['barang']:<25} {mt.format_rupiah(trx['total']):<12}")

def cek_stok():
    print("\n=== CEK STOK GUDANG ===")
    print(f"{'Kode':<6} {'Nama Barang':<25} {'Kategori':<15} {'Sisa Stok':<10} {'Status':<10}")
    print("-" * 70)
    for barang in stok_barang:
        if barang['stok'] <= 20:
            status = "MENIPIS!"
        elif barang['stok'] <= 50:
            status = "Aman"
        else:
            status = "Banyak"
        print(f"{barang['kode']:<6} {barang['nama']:<25} {barang['kategori']:<15} "
              f"{barang['stok']:<10} {status:<10}")

def komplain_pengiriman():
    print("\n=== INPUT KOMPLAIN PENGIRIMAN ===")
    try:
        no_trx = input("Masukkan No. Transaksi: ").strip().upper()
        
        trx_ditemukan = None
        for trx in data_transaksi:
            if trx['no_trx'] == no_trx:
                trx_ditemukan = trx
                break
        
        if trx_ditemukan is None:
            print("  [!] Nomor transaksi tidak ditemukan!")
            return
        
        print(f"  Transaksi atas nama: {trx_ditemukan['pembeli']}")
        print("\nJenis Komplain:")
        print("1. Barang Rusak/Salah Kirim")
        print("2. Pengiriman Terlambat")
        print("3. Barang Belum Sampai")
        print("4. Barang Tidak Sesuai")
        
        jenis = int(input("Pilih jenis komplain (1-4): "))
        
        if jenis == 4:
            print("\n--- BARANG TIDAK SESUAI ---")
            print("Pilih tindakan yang diinginkan:")
            print("1. Kirim Ulang Barang")
            print("2. Retur Barang (Refund)")
            
            tindakan = int(input("Pilih tindakan (1-2): "))
            alamat = input("Masukkan alamat lengkap Anda: ").strip()
            
            if len(alamat) < 10:
                raise ValueError("Alamat terlalu pendek atau tidak valid!")
            
            metode_refund = ("Transfer Bank", "E-Wallet (OVO/Dana/GoPay)")
            
            if tindakan == 1:
                barang_pesanan = input("Masukkan nama barang yang dipesan: ").strip().title()
                if len(barang_pesanan) < 3:
                    raise ValueError("Nama barang tidak valid!")
                print(f"\n  [✓] Komplain dicatat!")
                print(f"  Barang '{barang_pesanan}' akan dikirim ulang ke alamat: {alamat}")
                print("  Estimasi pengiriman ulang: 2-3 hari kerja.")
            elif tindakan == 2:
                print("\nMetode Pengembalian Uang:")
                for i, metode in enumerate(metode_refund, 1):
                    print(f"  {i}. {metode}")
                pilih_metode = int(input("Pilih metode refund (1-2): "))
                if pilih_metode == 1:
                    rekening = input("Masukkan nomor rekening: ").strip()
                    print(f"\n  [✓] Komplain dicatat!")
                    print(f"  Refund via {metode_refund[0]} ke rekening {rekening} akan diproses setelah barang retur diterima.")
                elif pilih_metode == 2:
                    no_hp_ewallet = input("Masukkan nomor HP terdaftar E-Wallet: ").strip()
                    print(f"\n  [✓] Komplain dicatat!")
                    print(f"  Refund via {metode_refund[1]} ke nomor {no_hp_ewallet} akan diproses setelah barang retur diterima.")
                else:
                    raise ValueError("Pilihan metode refund tidak valid!")
            else:
                raise ValueError("Pilihan tindakan tidak valid!")
        elif 1 <= jenis <= 3:
            detail = input("Detail komplain: ").strip()
            if len(detail) < 10:
                raise ValueError("Detail komplain minimal 10 karakter!")
            print(f"\n  [✓] Komplain untuk {no_trx} telah dicatat.")
            print("  Tim logistik kami akan menghubungi Anda dalam 1x24 jam.")
        else:
            raise ValueError("Pilihan jenis komplain tidak valid!")
    except ValueError as e:
        print(f"  [!] Error: {e}")
    except Exception as e:
        print(f"  [!] Error sistem: {e}")

def hitung_diskon_menu():
    print("\n=== KALKULATOR DISKON GROSIR ===")
    try:
        nama = input("Nama Tukang/Kontraktor: ").strip().title()
        total = float(input("Estimasi Total Belanja (Rp): "))
        diskon, potongan, total_akhir = mt.hitung_diskon_grosir(total)
        persen = diskon * 100
        print(f"\n  --- Rincian Diskon ---")
        print(f"  Nama         : {nama}")
        print(f"  Total Awal   : {mt.format_rupiah(total)}")
        print(f"  Potongan     : {persen:.0f}% ({mt.format_rupiah(potongan)})")
        print(f"  Total Akhir  : {mt.format_rupiah(total_akhir)}")
        print(f"\n  {'=' * 30}")
        print(f"  Hemat {mt.format_rupiah(potongan)} untuk {nama}!")
        print(f"  {'=' * 30}")
    except ValueError:
        print("  [!] Input harus berupa angka!")
    except Exception as e:
        print(f"  [!] Error: {e}")

def laporan_harian():
    print("\n=== LAPORAN HARIAN ===")
    if len(data_transaksi) == 0:
        print("  Belum ada data transaksi.")
        return
    total_omzet = 0
    total_barang_terjual = 0
    for trx in data_transaksi:
        total_omzet += trx['total']
        total_barang_terjual += trx['jumlah']
    print(f"  Total Transaksi   : {len(data_transaksi)}")
    print(f"  Total Item Terjual: {total_barang_terjual}")
    print(f"  Total Omzet Hari Ini: {mt.format_rupiah(total_omzet)}")
    print(f"\n  Status Pengiriman Tersedia: {mt.STATUS_PENGIRIMAN}")
    print(f"  Kategori Material: {mt.KATEGORI_MATERIAL}")

# ============================================
# PROGRAM UTAMA
# ============================================
def main():
    print("\n" + "★" * 55)
    print("  SELAMAT DATANG DI SISTEM KASIR TOKO MATERIAL")
    print("★" * 55)
    
    while True:
        tampilkan_header()
        tampilkan_menu()
        try:
            pilihan = input("Pilih menu (0-6): ").strip()
            if pilihan == "1":
                transaksi_pembelian()
            elif pilihan == "2":
                lihat_transaksi()
            elif pilihan == "3":
                cek_stok()
            elif pilihan == "4":
                komplain_pengiriman()
            elif pilihan == "5":
                hitung_diskon_menu()
            elif pilihan == "6":
                laporan_harian()
            elif pilihan == "0":
                print("\n  Toko ditutup. Terima kasih telah menggunakan sistem ini!")
                print(f"  {nama_toko} v{versi_sistem}")
                print("  Sampai jumpa besok! 👋\n")
                break
            else:
                print("  [!] Pilihan tidak valid! Masukkan 0-6.")
        except KeyboardInterrupt:
            print("\n\n  Program dihentikan paksa.")
            break
        except Exception as e:
            print(f"  [!] Terjadi kesalahan tak terduga: {e}")

if __name__ == "__main__":
    main()