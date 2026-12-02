
#!/bin/bash

# Log Analiz Araci

PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

LOG_FILE="$PROJECT_DIR/data/system.log"
SUMMARY_FILE="$PROJECT_DIR/data/log_summary.txt"

echo "================================"
echo "       LOG ANALIZ ARACI"
echo "================================"

# Log dosyasinin varliginin kontrolu
if [ ! -f "$LOG_FILE" ]; then
    echo "HATA: Log dosyasi bulunamadi: $LOG_FILE"
    exit 1
fi
# Log analiz fonksiyonu
analyze_logs() {
    # Sistemde journalctl aktifse son 20 gercek sistem logunu otomatik cek
    if command -v journalctl >/dev/null 2>&1 && journalctl -n 1 --no-pager >/dev/null 2>&1; then
        journalctl -n 20 --no-pager > "$LOG_FILE"
    fi

# Log seviyelerini saymak için grep kullanımı
ERROR_COUNT=$(grep -ic "ERROR" "$LOG_FILE")
WARNING_COUNT=$(grep -ic "WARNING" "$LOG_FILE")
INFO_COUNT=$(grep -ic "INFO" "$LOG_FILE")
CRITICAL_COUNT=$(grep -ic "CRITICAL" "$LOG_FILE")

echo ""
echo "LOG ANALIZ SONUCLARI"
echo "--------------------"
echo "ERROR: $ERROR_COUNT"
echo "WARNING: $WARNING_COUNT"
echo "INFO: $INFO_COUNT"
echo "CRITICAL: $CRITICAL_COUNT"

# Analiz sonuclarini ozet dosyasina kaydı
cat > "$SUMMARY_FILE" << EOF
LOG ANALIZ OZET RAPORU
----------------------
ERROR Sayisi: $ERROR_COUNT
WARNING Sayisi: $WARNING_COUNT
INFO Sayisi: $INFO_COUNT
CRITICAL Sayisi: $CRITICAL_COUNT
EOF

echo ""
echo "Analiz ozeti kaydedildi: $SUMMARY_FILE"
}


# Log kayitlarini seviyelerine gore filtreleme

show_errors() {
echo ""
echo "========== ERROR KAYITLARI =========="
grep "ERROR" "$LOG_FILE"
}

show_warnings() {
echo ""
echo "========== WARNING KAYITLARI =========="
grep "WARNING" "$LOG_FILE"
}

show_critical() {
echo ""
echo "========== CRITICAL KAYITLARI =========="
grep "CRITICAL" "$LOG_FILE"
}

show_info() {
echo ""
echo "========== INFO KAYITLARI =========="
grep "INFO" "$LOG_FILE"
} 

# Ana menu
while true
do
    echo ""
    echo "========== LOG ANALIZ MENUSU =========="
    echo "1. Tum log analizini yap"
    echo "2. ERROR kayitlarini goster"
    echo "3. WARNING kayitlarini goster"
    echo "4. INFO kayitlarini goster"
    echo "5. CRITICAL kayitlarini goster"
    echo "6. Cikis"
    echo "======================================="

    read -r -p "Seciminizi yapiniz: " choice

    case $choice in
        1)
            analyze_logs
            ;;
        2)
            show_errors
            ;;
        3)
            show_warnings
            ;;
        4)
            show_info
            ;;
        5)
            show_critical
            ;;
        6)
            echo "Log analiz aracindan cikiliyor..."
            exit 0
            ;;
        *)
            echo "Gecersiz secim! Lutfen 1-6 arasinda bir secim yapiniz."
            ;;
    esac

    echo ""
    read -r -p "Ana menuye donmek icin Enter'a basin..."
done
