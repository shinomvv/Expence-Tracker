import json

NAMA_FILE = "tracker.json"

def muat():
    try:
        with open(NAMA_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def simpan(data):
    with open(NAMA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def rp(n):
    return f"{n:,}".replace(",", ".")

lists = muat()   # ganti "lists = []" jadi ini

def inputan():
    print("\n=== EXPENSE TRACKER ===")
    print("1. Tambah transaksi")
    print("2. Lihat semua transaksi")
    print("3. Ringkasan per kategori")
    print("0. Keluar")
    try:
        return int(input("Masukkan Index Menu: "))
    except ValueError:
        return -1

def menu1():
    jenis = input("Jenis (Masuk/Keluar): ").strip().lower()
    if jenis not in ("masuk", "keluar"):
        print("Jenis harus 'masuk' atau 'keluar'")
        return None
    try:
        jumlah = int(input("Jumlah: "))
    except ValueError:
        print("Jumlah harus angka")
        return None
    kategori = input("Kategori: ").strip().lower()
    keterangan = input("Keterangan: ")

    return {
        "Jenis": jenis,
        "Jumlah": jumlah,
        "Kategori": kategori,
        "Keterangan": keterangan,
    }

def menu2(lists):
    if not lists:
        print("Belum ada transaksi")
        return
    for i, semua in enumerate(lists, start=1):
        print("==================================")
        print(f"Data Ke-{i}")
        print(f"Jenis      : {semua['Jenis']}")
        print(f"Jumlah     : Rp{rp(semua['Jumlah'])}")
        print(f"Kategori   : {semua['Kategori']}")
        print(f"Keterangan : {semua['Keterangan']}")

def menu3(lists):
    total = {}
    masuk = 0
    keluar = 0
    for t in lists:
        if t["Jenis"] == "keluar":
            kat = t["Kategori"]
            total[kat] = total.get(kat, 0) + t["Jumlah"]
            keluar += t["Jumlah"]
        else:
            masuk += t["Jumlah"]

    print("\nPengeluaran per kategori:")
    if not total:
        print("(belum ada pengeluaran)")
    for kat, jumlah in total.items():
        print(f"- {kat:<10}: Rp{rp(jumlah)}")

    print(f"\nPemasukan  : Rp{rp(masuk)}")
    print(f"Pengeluaran: Rp{rp(keluar)}")
    print(f"Saldo      : Rp{rp(masuk - keluar)}")

hasil = inputan()

while hasil != 0:
    if hasil == 1:
        baru = menu1()
        if baru is not None:
            lists.append(baru)
            simpan(lists)          # simpan LIST-nya, bukan cuma 1 dict
            print("Transaksi tersimpan!")
    elif hasil == 2:
        menu2(lists)
    elif hasil == 3:
        menu3(lists)
    else:
        print("Pilihan tidak ada")
    hasil = inputan()

print("===== Terima Kasih =====")
