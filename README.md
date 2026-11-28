# Mayın Tarlası (Python Tkinter)

Python ve standart `tkinter` arayüz kütüphanesi kullanılarak geliştirilmiş, dinamik tahta boyutuna sahip grafik arayüzlü Mayın Tarlası oyunu.

## Özellikler
- **Özelleştirilebilir Tahta Boyutu:** Oyun başlangıcında en az `10x10` olacak şekilde istenilen boyutta oyun alanı oluşturma.
- **Rastgele ve Dengeli Mayın Dağılımı:** Seçilen tahta boyutuna göre toplam hücrelerin `%15`'i kadar birbirinden farklı konumlara mayın yerleştirme.
- **Etkileşimli Grafik Arayüz:** Kutucuklara fareyle tıklayarak açma, çevredeki mayın sayısını renk kodlarıyla görüntüleme ve anlık puan takibi.
- **Oyun Sonu Görünümü ve Yeniden Başlatma:** Mayına basıldığında patlayan mayını ve tahtadaki tüm gizli mayınları (`X`) gösterme, tek tıkla yeni oyuna geçebilme.

## Gereksinimler
- **Python 3.x** (Ekstra kütüphane kurulumu gerekmez; Python'ın standart `tkinter` ve `random` modüllerini kullanır.)

## Kurulum ve Çalıştırma
1. Depoyu bilgisayarınıza klonlayın:
   ```bash
   git clone https://github.com/Safiyeural/mayin-tarlasi.git
   cd mayin-tarlasi
   ```
2. Uygulamayı çalıştırın:
   ```bash
   python mayin_tarlasi.py
   ```
