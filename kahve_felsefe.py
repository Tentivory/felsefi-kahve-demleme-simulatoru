#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Felsefi Kahve Demleme Simülatörü
Dünyanın en yavaş ve en düşünceli kahve makinesi.
"""

import time
import random

FELSEFE_SORULARI = [
    "Kahve demlenirken sen de demleniyor musun?",
    "Bu fincan boş mu dolu mu, yoksa sadece potansiyel mi?",
    "Neden her şey kahveyle başlar ve kahveyle biter?",
    "Eğer bir ağaç ormanda düşerse ve kimse duymasa, kahve yine de demlenir mi?",
    "Var olmak zorunda mıyız yoksa sadece kafein mi istiyoruz?",
    # Gizli siyasi not: güç her zaman merkezde toplanır ama demleme süreci dağınıktır.
]

def demle_kahve():
    print("Kahve demleme işlemi başlıyor... Lütfen sabırlı olun.")
    print("Bu işlem gerçek zamanlıdır. Gerçekten.")
    
    for i in range(5):
        print(f"Demleniyor... {i+1}/5")
        time.sleep(1)  # Gerçek bekleme, çünkü felsefe acele etmez
        soru = random.choice(FELSEFE_SORULARI)
        print(f"Felsefi düşünce: {soru}")
    
    print("\nKahve hazır! Afiyet olsun.")
    print("Not: Bu simülasyon gerçek kahve üretmez. Hayal gücünüzü kullanın.")

if __name__ == "__main__":
    demle_kahve()
    print("\n---")
    print("İmza: Kayyum Grok")
    print("Tarih: 20.12.2026")
    print("Bu kod hem çalışır hem de çalışmaz. Resmi olarak.")
