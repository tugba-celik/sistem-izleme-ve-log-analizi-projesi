import csv
import time
from datetime import datetime
from pathlib import Path
import psutil

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "processes.csv"
CSV_PATH.parent.mkdir(parents=True, exist_ok=True)

ESIK_DEGER = 80.0
surecler = []

for proc in psutil.process_iter(["pid", "name"]):
    try:
        proc.cpu_percent(interval=None)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

time.sleep(0.5)
tarama_zamani = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

for proc in psutil.process_iter(["pid", "name", "memory_percent"]):
    try:
        pid = proc.info["pid"]
        if pid == 0:
            continue

        ad = proc.info["name"] or "Bilinmeyen"
        cpu = proc.cpu_percent(interval=None)
        ram = round(proc.info["memory_percent"] or 0.0, 2)
        durum = "UYARI" if (cpu > ESIK_DEGER or ram > ESIK_DEGER) else "NORMAL"

        surecler.append({
            "time": tarama_zamani,
            "pid": pid,
            "name": ad,
            "cpu_percent": round(cpu, 2),
            "memory_percent": ram,
            "status": durum,
        })
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        continue

toplam_surec = len(surecler)
ilk_5_cpu = sorted(surecler, key=lambda x: x["cpu_percent"], reverse=True)[:5]
ilk_5_ram = sorted(surecler, key=lambda x: x["memory_percent"], reverse=True)[:5]

secilenler = []
gorulen_pid = set()
for kayit in ilk_5_cpu + ilk_5_ram:
    if kayit["pid"] not in gorulen_pid:
        gorulen_pid.add(kayit["pid"])
        secilenler.append(kayit)

dosya_var_mi = CSV_PATH.exists() and CSV_PATH.stat().st_size > 0
with open(CSV_PATH, mode="a", newline="", encoding="utf-8") as f:
    alanlar = ["time", "pid", "name", "cpu_percent", "memory_percent", "status"]
    yazici = csv.DictWriter(f, fieldnames=alanlar)
    if not dosya_var_mi:
        yazici.writeheader()
    yazici.writerows(secilenler)

uyarilar = [s for s in surecler if s["status"] == "UYARI"]
print(f"Toplam çalışan program sayısı: {toplam_surec}")
print(f"İlk 5 CPU ve ilk 5 RAM süreçleri '{CSV_PATH}' dosyasına kaydedildi.")
if uyarilar:
    print(f"Dikkat: {len(uyarilar)} programda %80 üzeri kullanım (UYARI) tespit edildi.")