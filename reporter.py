import os
import pandas as pd
import matplotlib.pyplot as plt

def generate_report():
    data_dir = 'data'
    reports_dir = 'reports'
    os.makedirs(reports_dir, exist_ok=True)

    print("1. Veriler okunuyor...")
    metrics_df = pd.read_csv(os.path.join(data_dir, 'metrics.csv'))
    metrics_df = metrics_df.tail(20)
    processes_path = os.path.join(data_dir, 'processes.csv')
    if os.path.exists(processes_path) and os.path.getsize(processes_path) > 0:
        processes_df = pd.read_csv(processes_path)
    else:
        processes_df = pd.DataFrame()

    log_counts = {'ERROR': 0, 'WARNING': 0, 'INFO': 0}
    with open(os.path.join(data_dir, 'log_summary.txt'), 'r', encoding='utf-8') as f:
        for line in f:
            if 'ERROR Sayisi:' in line:
                log_counts['ERROR'] = int(line.split(':')[1].strip())
            elif 'WARNING Sayisi:' in line:
                log_counts['WARNING'] = int(line.split(':')[1].strip())
            elif 'INFO Sayisi:' in line:
                log_counts['INFO'] = int(line.split(':')[1].strip())

    print("2. Grafikler çiziliyor...")
    # CPU ve RAM Zamandizini Grafiği
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(metrics_df['timestamp'], metrics_df['cpu_percent'], label='CPU (%)', color='#d55e00', marker='o')
    ax.plot(metrics_df['timestamp'], metrics_df['ram_percent'], label='RAM (%)', color='#0072b2', marker='s')
    ax.set_title('Sistem Kaynak Kullanımı')
    ax.set_xlabel('Zaman')
    ax.set_ylabel('Kullanım Yüzdesi (%)')
    en_yuksek = max(metrics_df['cpu_percent'].max(), metrics_df['ram_percent'].max())
    ax.set_ylim(0, min(100, en_yuksek + 5))
    ax.legend()
    plt.xticks(rotation=45, ha='right', fontsize=8)
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, 'cpu_ram_grafik.png'), dpi=150)
    plt.close(fig)

    # Log Dağılım Grafiği
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(log_counts.keys(), log_counts.values(), color=['#d55e00', '#e69f00', '#009e73'])
    ax.set_title('Log Dağılımı')
    ax.set_ylabel('Adet')
    plt.tight_layout()
    plt.savefig(os.path.join(reports_dir, 'log_grafik.png'), dpi=150)
    plt.close(fig)

    print("3. HTML Raporu üretiliyor...")
    avg_cpu = metrics_df['cpu_percent'].mean()
    avg_ram = metrics_df['ram_percent'].mean()

    if not processes_df.empty:
        processes_html = processes_df.tail(10).to_html(index=False, border=1)
    else:
        processes_html = "<p>Henüz süreç verisi bulunamadı.</p>"

    html_content = f"""<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>Sistem İzleme Raporu</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f4f9; }}
        .card {{ background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); margin-bottom: 20px; }}
        h1 {{ color: #0072b2; }}
        img {{ width: 45%; margin-right: 2%; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="card">
        <h1>📊 Sistem İzleme ve Log Analiz Raporu</h1>
        <p><b>Ortalama CPU Kullanımı:</b> %{avg_cpu:.1f} | <b>Ortalama RAM Kullanımı:</b> %{avg_ram:.1f}</p>
        <hr>
        <h3>Grafikler</h3>
        <hr>
        <h3>Süreç İzleme Tablosu</h3>
        {processes_html}
        <img src="cpu_ram_grafik.png" alt="CPU RAM">
        <img src="log_grafik.png" alt="Log Dağılımı">
    </div>
</body>
</html>"""

    with open(os.path.join(reports_dir, 'rapor.html'), 'w', encoding='utf-8') as f:
        f.write(html_content)

    print("✅ İşlem tamamlandı! Çıktılar 'reports/' klasörüne kaydedildi.")

if __name__ == '__main__':
    generate_report()