import csv
import os
from datetime import datetime
import psutil

sonuclar = "data/metrics.csv"
olcum_araligi = 1     
olcum_sayisi = 20      


def disk_toplam_mb_al():
    disk = psutil.disk_io_counters()
    if disk is None:
        return 0.0
    toplam_byte = disk.read_bytes + disk.write_bytes
    return toplam_byte / (1024 * 1024)


def sistemi_izle():
 
    print("\n- Sistem izleme başlatıldı. (Erken durdurmak için -> Ctrl+C )")
    print(f"\n- Veriler '{sonuclar}' dosyasına kaydedilecek.\n")
    onceki_disk_mb = disk_toplam_mb_al()
    
    dosya_bos = not os.path.exists(sonuclar) or os.path.getsize(sonuclar) == 0
    with open(sonuclar, mode="a", newline="", encoding="utf-8") as dosya:
        yazici = csv.writer(dosya)
        if dosya_bos:
            yazici.writerow(["timestamp", "cpu_percent", "ram_percent", "disk_io_mb"])

        try:
            for adim in range(1, olcum_sayisi + 1):

                cpu = psutil.cpu_percent(interval=olcum_araligi)

                ram = psutil.virtual_memory().percent

                simdiki_disk_mb = disk_toplam_mb_al()
                disk_fark_mb = round(max(0.0, simdiki_disk_mb - onceki_disk_mb), 2)
                onceki_disk_mb = simdiki_disk_mb

                zaman = datetime.now().strftime("%H:%M:%S")

                yazici.writerow([zaman, cpu, ram, disk_fark_mb])
                dosya.flush()

                print(
                    f"[{adim}/{olcum_sayisi}] Saat: {zaman} | "
                    f"CPU: %{cpu} | RAM: %{ram} | Disk I/O: {disk_fark_mb} MB"
                )

        except KeyboardInterrupt:
            print("\nİzlemeyi durdurdunuz.")

    print(f"\n- İzleme tamamlandı. \n- Tüm veriler '{sonuclar}' dosyasına kaydedildi.\n")


if __name__ == "__main__":
    sistemi_izle()