from multiprocessing import Pool, current_process
import time
import random

# fungsi untuk memproses data
def proses_data(x):
    proses = current_process().name
    print(f"[{proses}] Mulai memproses data: {x}")

    # simulasi proses lama
    waktu = random.uniform(0.5, 1.5)
    time.sleep(waktu)

    hasil = x * x

    print(f"[{proses}] Selesai memproses {x}, hasil: {hasil}")
    return hasil


if __name__ == "__main__":
    # data lebih banyak biar keliatan real
    data = [3, 5, 7, 9, 11, 13, 15]

    print("=== PROGRAM DATA PARALLELISM ===")
    print("Data awal:", data)
    print("Memulai proses paralel...\n")

    start = time.time()

    with Pool(processes=4) as p:  # pakai 4 proses
        hasil = p.map(proses_data, data)

    end = time.time()

    print("\n=== HASIL AKHIR ===")
    print("Hasil kuadrat:", hasil)
    print(f"Waktu eksekusi: {end - start:.2f} detik")