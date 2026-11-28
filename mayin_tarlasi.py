import random
import tkinter as tk
from tkinter import messagebox

class MayinTarlasi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Mayın Tarlası")
        self.pencere.resizable(False, False)

        self.boyut = 10
        self.giris_ekrani()

    def giris_ekrani(self):
        for widget in self.pencere.winfo_children():
            widget.destroy()

        cerceve = tk.Frame(self.pencere, padx=30, pady=25)
        cerceve.pack()

        tk.Label(cerceve, text="Tahta Boyutunu Giriniz (en az 10):", font=("Arial", 11, "bold")).pack(pady=5)

        self.boyut_giris = tk.Entry(cerceve, font=("Arial", 12), justify="center", width=10)
        self.boyut_giris.insert(0, "10")
        self.boyut_giris.pack(pady=8)
        self.boyut_giris.focus()

        # Enter tuşuna basınca da oyunu başlatır
        self.boyut_giris.bind("<Return>", lambda event: self.boyut_kontrol())

        tk.Button(
            cerceve,
            text="Oyunu Başlat",
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=15,
            pady=5,
            command=self.boyut_kontrol
        ).pack(pady=5)

    def boyut_kontrol(self):
        deger = self.boyut_giris.get().strip()
        if not deger.isdigit() or int(deger) < 10:
            messagebox.showwarning("Hatalı Giriş", "Lütfen 10 veya 10'dan büyük bir tam sayı giriniz!")
            return
        self.boyut = int(deger)
        self.oyunu_baslat()

    def oyunu_baslat(self):
        for widget in self.pencere.winfo_children():
            widget.destroy()

        self.hamle = 0
        self.oyun_bitti = False
        self.secilen_konum = set()

        # Toplam hücrelerin %15'i kadar birbirinden farklı mayın konumu seç
        self.mayin_sayisi = int((self.boyut * self.boyut) * 0.15)
        tum_hucreler = [(i, j) for i in range(self.boyut) for j in range(self.boyut)]
        self.mayinlar = set(random.sample(tum_hucreler, self.mayin_sayisi))

        # Üst bilgi çubuğu
        ust_panel = tk.Frame(self.pencere, pady=8)
        ust_panel.pack()

        self.etiket_puan = tk.Label(ust_panel, text="Puan: 0", font=("Arial", 12, "bold"))
        self.etiket_puan.pack(side=tk.LEFT, padx=15)

        self.etiket_mayin = tk.Label(ust_panel, text=f"Toplam Mayın: {self.mayin_sayisi}", font=("Arial", 12, "bold"), fg="darkred")
        self.etiket_mayin.pack(side=tk.LEFT, padx=15)

        # Oyun alanı ızgarası
        tahta_cerceve = tk.Frame(self.pencere, padx=10, pady=10)
        tahta_cerceve.pack()

        self.butonlar = {}
        for i in range(self.boyut):
            for j in range(self.boyut):
                btn = tk.Button(
                    tahta_cerceve,
                    text="?",
                    width=3,
                    height=1,
                    font=("Arial", 11, "bold"),
                    bg="#d9d9d9",
                    command=lambda r=i, c=j: self.hucreye_tikla(r, c)
                )
                btn.grid(row=i, column=j, padx=2, pady=2)
                self.butonlar[(i, j)] = btn

    def cevre_mayin_say(self, satir, sutun):
        sayac = 0
        for i in range(satir - 1, satir + 2):
            for j in range(sutun - 1, sutun + 2):
                if 0 <= i < self.boyut and 0 <= j < self.boyut and (i, j) != (satir, sutun):
                    if (i, j) in self.mayinlar:
                        sayac += 1
        return sayac

    def hucreye_tikla(self, satir, sutun):
        if self.oyun_bitti or (satir, sutun) in self.secilen_konum:
            return

        # Mayına basıldıysa
        if (satir, sutun) in self.mayinlar:
            self.oyun_bitti = True
            self.tum_tarlayi_goster(patlayan=(satir, sutun))
            tekrar = messagebox.askyesno(
                "Kaybettiniz!",
                f"Mayına bastınız!\nPuanınız: {self.hamle}\n\nTekrar oynamak ister misiniz?"
            )
            if tekrar:
                self.giris_ekrani()
            else:
                self.pencere.destroy()
            return

        # Güvenli hücre açıldıysa
        self.secilen_konum.add((satir, sutun))
        self.hamle += 1
        self.etiket_puan.config(text=f"Puan: {self.hamle}")

        cevre = self.cevre_mayin_say(satir, sutun)
        renkler = {0: "gray", 1: "blue", 2: "green", 3: "red", 4: "purple"}
        yazi_rengi = renkler.get(cevre, "darkred")

        btn = self.butonlar[(satir, sutun)]
        btn.config(
            text=str(cevre) if cevre > 0 else "0",
            bg="#f2f2f2",
            fg=yazi_rengi,
            relief=tk.SUNKEN,
            state=tk.DISABLED,
            disabledforeground=yazi_rengi
        )

        # Tüm güvenli hücreler açıldıysa kazanma kontrolü
        if len(self.secilen_konum) == (self.boyut * self.boyut) - self.mayin_sayisi:
            self.oyun_bitti = True
            self.tum_tarlayi_goster()
            tekrar = messagebox.askyesno(
                "Tebrikler!",
                f"Tüm güvenli alanları açtınız ve oyunu kazandınız!\nPuanınız: {self.hamle}\n\nTekrar oynamak ister misiniz?"
            )
            if tekrar:
                self.giris_ekrani()
            else:
                self.pencere.destroy()

    def tum_tarlayi_goster(self, patlayan=None):
        for (i, j), btn in self.butonlar.items():
            if (i, j) in self.mayinlar:
                arka_plan = "#ff4d4d" if (i, j) == patlayan else "#ffcccc"
                btn.config(text="X", bg=arka_plan, state=tk.DISABLED, disabledforeground="black")
            elif (i, j) not in self.secilen_konum:
                btn.config(text="?", bg="#e6e6e6", state=tk.DISABLED, disabledforeground="gray")


if __name__ == "__main__":
    kok = tk.Tk()
    uygulama = MayinTarlasi(kok)
    kok.mainloop()