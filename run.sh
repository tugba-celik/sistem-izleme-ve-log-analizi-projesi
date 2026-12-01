#!/bin/bash

# Proje ana dizinini belirleme
PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Proje ana dizinine geçiş
cd "$PROJECT_DIR" || exit 1

# Ana menu
while true
do
    echo ""
    echo "========================================"
    echo "       SISTEM IZLEME PROJESI"
    echo "========================================"
    echo ""
    echo "1. Sistem kaynaklarini izle"
    echo "2. Calisan surecleri listele"
    echo "3. Log analiz aracini baslat"
    echo "4. Rapor olustur"
    echo "5. Cikis"
    echo ""
    read -r -p "Seciminiz: " choice

    case $choice in

        1)
            echo ""
            echo "Sistem izleme baslatiliyor..."
            python3 "$PROJECT_DIR/resource_monitor.py"
            ;;

        2)
            echo ""
            echo "Surec izleme baslatiliyor..."
            python3 "$PROJECT_DIR/process_monitor.py"
            ;;

        3)
            echo ""
            echo "Log analiz araci baslatiliyor..."
            bash "$PROJECT_DIR/scripts/log_analyzer.sh"
            ;;

        4)
            echo ""
            echo "Raporlama araci baslatiliyor..."
            python3 "$PROJECT_DIR/reporter.py"
            ;;

        5)
            echo ""
            echo "Sistem izleme projesinden cikiliyor..."
            exit 0
            ;;

        *)
            echo ""
            echo "Gecersiz secim! Lutfen tekrar deneyin."
            ;;
    esac

    if [ "$choice" != "5" ]; then
        echo ""
        read -r -p "Ana menuye donmek icin Enter'a basin..."
    fi

done
