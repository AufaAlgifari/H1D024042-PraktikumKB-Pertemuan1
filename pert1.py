import random
from datetime import datetime

latihan_boxing = []

motivasi = [
    "Tetap menyerah dan jangan semangat!",
    "Motivasi tanpa aksi hanyalah ambativasi!",
    "Tinju dibalas tinju!",
    "Gerak woi gaboleh mager!"
]

while True:
    print("\n=== SISTEM CATATAN LATIHAN BOXING ===")
    print("1. Tambah Data Latihan")
    print("2. Lihat Data Latihan")
    print("3. Statistik Latihan")
    print("4. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        jenis = input("Jenis latihan: ")
        durasi = int(input("Durasi latihan (menit): "))

        data = {
            "jenis": jenis,
            "durasi": durasi,
            "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        latihan_boxing.append(data)

        print("Data latihan berhasil ditambahkan!")
        print("Motivasi:", random.choice(motivasi))

    elif pilihan == "2":

        if len(latihan_boxing) == 0:
            print("Belum ada data latihan.")
        else:
            for i, data in enumerate(latihan_boxing):
                print(f"\nLatihan {i+1}")
                print("Jenis:", data["jenis"])
                print("Durasi:", data["durasi"], "menit")
                print("Tanggal:", data["tanggal"])

    elif pilihan == "3":

        total = 0

        for data in latihan_boxing:
            total += data["durasi"]

        print("Total latihan:", len(latihan_boxing))
        print("Total durasi latihan:", total, "menit")

    elif pilihan == "4":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid.")