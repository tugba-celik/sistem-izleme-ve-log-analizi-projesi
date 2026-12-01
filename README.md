# Sistem İzleme ve Log Analizi Aracı

Sistem kaynaklarını ve çalışan süreçleri gerçek zamanlı olarak izleyen, sistem loglarını analiz eden ve sonuçları grafikli HTML raporu olarak sunan bir izleme aracı.

## Özellikler
- **Kaynak İzleme (`resource_monitor.py`):** CPU, RAM ve Disk I/O kullanımını periyodik olarak ölçer ve `data/metrics.csv` dosyasına kaydeder.
- **Süreç Takibi (`process_monitor.py`):** En fazla CPU ve RAM tüketen süreçleri listeler, %80 üzeri kullanımları uyarı olarak işaretleyip `data/processes.csv` dosyasına yazar.
- **Log Analizi (`log_analyzer.sh`):** Log dosyalarındaki `ERROR`, `WARNING` ve `INFO` kayıtlarını filtreleyip `data/log_summary.txt` dosyasına özetler.
- **Raporlama (`reporter.py`):** Toplanan verilerden grafikler (`cpu_ram_grafik.png`, `log_grafik.png`) ve süreç tablosu içeren `reports/rapor.html` raporunu üretir.

## Kurulum
```bash
git clone https://github.com/tugba-celik/sistem-izleme-ve-log-analizi-projesi.git
cd sistem-izleme-ve-log-analizi-projesi
pip install -r requirements.txt
```

## Çalıştırma
**Linux / macOS kullanıcıları:**
```bash
bash run.sh
```

**Windows kullanıcıları:**
- **Tüm projeyi (Bash dahil) çalıştırmak için:** Komutları **WSL (Ubuntu)** veya **Git Bash** terminali üzerinden çalıştırın:
```bash
bash run.sh
```
- **Yalnızca Python modüllerini çalıştırmak için:** WSL veya Git Bash kurmadan doğrudan **PowerShell** veya **CMD** üzerinden çalıştırabilirsiniz:
```powershell
python resource_monitor.py
python process_monitor.py
python reporter.py
```

İşlem tamamlandığında `reports/rapor.html` dosyasını tarayıcınızda açarak grafikleri ve sonuçları görüntüleyebilirsiniz.