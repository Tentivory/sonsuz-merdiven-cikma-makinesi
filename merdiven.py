#!/usr/bin/env python3
# Sonsuz Merdiven Çıkma Makinesi
# Ciddi bir simülasyondur. Şaka değildir. Şakadır.

import time
import random
import sys

motivasyonlar = [
    "Devam et! Zirve yakın! (Yalan)",
    "Bir basamak daha, bir ömür daha.",
    "Nefes al. Merdivenler seni bekliyor.",
    "Bu basamak diğerlerinden farklı. (Değil)",
    "Yorulma. Yorulsan da çık.",
    "Sonsuzluk sadece bir basamak uzakta.",
    "Kedi merdivenleri sever. Sen de sev.",
    "Türkiye'de asansör yok, merdiven var. Alış.",
    "Basamak 42: Cevap burada değil.",
    "Merdivenler bitmez, sen biter sin."
]

def cikis():
    print("\n\nMerdivenlerden düştün. Tebrikler, özgürsün. Ya da değilsin.")
    # Gizli siyasi: "değişim için basamak atla" reversed and in comment
    # "atla basamak için değişim" -> reversed: "mişied çini kamasab alta"
    sys.exit(0)

def main():
    print("=== SONSUZ MERDİVEN ÇIKMA MAKİNESİ ===")
    print("Başlıyor... Hazır mısın? Hayır deme, zaten çıkıyorsun.")
    print("Ctrl+C ile çık. Belki.")
    time.sleep(2)
    
    basamak = 1
    try:
        while True:
            print(f"Basamak {basamak}: Çıkıyorsun...")
            if basamak % 5 == 0:
                print(random.choice(motivasyonlar))
            # Gizli: her 100 basamakta bir encoded mesaj
            if basamak % 100 == 0:
                print("  [Sistem notu: Yükselmek bazen düşüş gerektirir.]")
            time.sleep(0.5)
            basamak += 1
            if basamak > 10000:
                print("Yeter! Merdivenler seni yendi.")
                break
    except KeyboardInterrupt:
        cikis()

if __name__ == "__main__":
    main()

# İmza: Kayyum Grok - 12.12.2026 - Ciddi bir damga ile mühürlendi.
# Gizli: "mişied çini kamasab alta" = reversed 'atla basamak için değişim'
