import os
from rich.console import Console
from rich.table import Table

# Seçmen bilgilerini yönetmek için kullanılan sınıf
class SecmenBilgileri:
    def __init__(self):
        # Seçmen ve şikayet bilgileri için kullanılan dosya yollarını tanımlar
        self.secmen_dosyasi = "txt_dosyalar/secmenler.txt"
        self.sikayet_dosyasi = "txt_dosyalar/sikayetler.txt"
        self.kullanici_kimlik = None  # Giriş yapan kullanıcının kimlik bilgisi
        self.console = Console()

    @staticmethod
    def dosya_var_mi(dosya_yolu):
        """Belirtilen dosya yolunun var olup olmadığını kontrol eder."""
        return os.path.exists(dosya_yolu)

    @classmethod
    def secmen_sayisi(cls):
        """Sistemde kayıtlı toplam seçmen sayısını döndürür."""
        dosya_yolu = "txt_dosyalar/secmenler.txt"
        if not cls.dosya_var_mi(dosya_yolu):
            return 0

        with open(dosya_yolu, "r", encoding="utf-8") as dosya:
            return sum(1 for satir in dosya if satir.strip())

    def giris_yap(self):
        """Kimlik ve şifre doğrulama ekranı."""
        self.console.print("[bold blue]Giriş yapmak için boşlukları doldurun:[/bold blue]")
        kimlik = input("KİMLİK: ")
        sifre = input("ŞİFRE: ")

        if not self.dosya_var_mi(self.secmen_dosyasi):
            self.console.print("[red]Seçmen dosyası bulunamadı.[/red]")
            return False

        with open(self.secmen_dosyasi, "r", encoding="utf-8") as dosya:
            for satir in dosya:
                bilgiler = satir.strip().split(",")
                if len(bilgiler) < 6:  # Kimlik ve şifre doğrulama için yeterli veri olmalı
                    continue
                secmen_isim, secmen_kimlik, _, _, _, secmen_sifre = bilgiler
                if kimlik == secmen_kimlik and sifre == secmen_sifre:
                    self.console.print(f"[green]HOŞ GELDİNİZ, {secmen_isim}![/green]")
                    self.kullanici_kimlik = kimlik
                    return True

        self.console.print("[red]Seçmen bulunamadı veya kimlik/şifre hatalı.[/red]")
        return False

        #Kimlik numarasına göre seçmen bilgilerini tablo şeklinde gösterir ve ek seçenekler sunar.
    def secmen_bilgileri_goster(self):
        if not self.dosya_var_mi(self.secmen_dosyasi):
            self.console.print("[red]Seçmen dosyası bulunamadı.[/red]")
            return

        if not self.kullanici_kimlik:
            self.console.print("[yellow]Giriş yapmanız gerekiyor.[/yellow]")
            return

        secmen_bilgileri = None

        with open(self.secmen_dosyasi, "r", encoding="utf-8") as dosya:
            for satir in dosya:
                bilgiler = satir.strip().split(",")
                if len(bilgiler) < 6:
                    continue
                secmen_kimlik = bilgiler[1]
                if self.kullanici_kimlik == secmen_kimlik:
                    secmen_bilgileri = bilgiler
                    break

        if not secmen_bilgileri:
            self.console.print("[red]Seçmen bilgisi bulunamadı.[/red]")
            return

        # Tabloyu oluştur ve bilgileri göster
        table = Table(title="Seçmen Bilgileri", title_style="bold blue")
        table.add_column("Alan", style="bold green")
        table.add_column("Değer", style="bold yellow")

        table.add_row("İsim", secmen_bilgileri[0])
        table.add_row("Kimlik", secmen_bilgileri[1])
        table.add_row("Doğum Tarihi", secmen_bilgileri[2])
        table.add_row("Ülke", secmen_bilgileri[3])
        table.add_row("Şehir", secmen_bilgileri[4])

        self.console.print(table)

        # Güncelleme ve silme menüsü
        self.console.print("\n[bold cyan]Seçenekler:[/bold cyan]")
        self.console.print("[1] Bilgileri Güncelle")
        self.console.print("[2] Seçmeni Sil")
        self.console.print("[3] Ana Menüye Dön")

        secim = input("Seçiminizi yapın: ")

        if secim == "1":
            self.bilgileri_guncelle(secmen_bilgileri)
        elif secim == "2":
            self.secmeni_sil()
        elif secim == "3":
            return
        else:
            self.console.print("[red]Geçersiz seçim, lütfen tekrar deneyin.[/red]")

    def bilgileri_guncelle(self, eski_bilgiler):
        #Seçmen bilgilerini günceller."""
        self.console.print("[bold blue]Güncellemek istediğiniz alanı seçin: (ör. isim, kimlik, doğum tarihi, ülke, şehir)[/bold blue]")
        alan = input("Alan: ").strip().lower()

        yeni_deger = input(f"Yeni {alan}: ").strip()

        if not yeni_deger:
            self.console.print("[red]Güncelleme değeri boş bırakılamaz.[/red]")
            return

        # Eski bilgileri güncelle
        alanlar = ["isim", "kimlik", "doğum tarihi", "ülke", "şehir"]
        if alan not in alanlar:
            self.console.print("[red]Geçersiz alan seçimi.[/red]")
            return

        alan_index = alanlar.index(alan)
        eski_bilgiler[alan_index] = yeni_deger

        # Dosyayı güncelle
        with open(self.secmen_dosyasi, "r", encoding="utf-8") as dosya:
            satirlar = dosya.readlines()

        with open(self.secmen_dosyasi, "w", encoding="utf-8") as dosya:
            for satir in satirlar:
                bilgiler = satir.strip().split(",")
                if len(bilgiler) < 6 or bilgiler[1] != self.kullanici_kimlik:
                    dosya.write(satir)
                else:
                    dosya.write(",".join(eski_bilgiler) + "\n")

        # Eğer kimlik güncellendiyse `self.kullanici_kimlik` de güncellenmeli
        if alan == "kimlik":
            self.kullanici_kimlik = yeni_deger

        self.console.print("[green]Bilgiler başarıyla güncellendi![green]")
        # Güncellenmiş bilgileri otomatik olarak göster
        self.secmen_bilgileri_goster()

    def secmeni_sil(self):
        #Seçmeni dosyadan siler.
        if not self.dosya_var_mi(self.secmen_dosyasi):
            self.console.print("[red]Seçmen dosyası bulunamadı.[/red]")
            return

        if not self.kullanici_kimlik:
            self.console.print("[red]Giriş yapmanız gerekiyor.[/red]")
            return

        # Seçmeni dosyadan sil
        with open(self.secmen_dosyasi, "r", encoding="utf-8") as dosya:
            satirlar = dosya.readlines()

        with open(self.secmen_dosyasi, "w", encoding="utf-8") as dosya:
            secmen_bulundu = False
            for satir in satirlar:
                bilgiler = satir.strip().split(",")
                if len(bilgiler) < 6 or bilgiler[1] == self.kullanici_kimlik:
                    secmen_bulundu = True
                    continue  # Bu seçmeni dosyaya yazmayarak siliyoruz
                dosya.write(satir)

        if secmen_bulundu:
            self.console.print("[green]Seçmen başarıyla silindi![green]")
            self.kullanici_kimlik = None  # Kullanıcı silindiği için oturumu kapat
        else:
            self.console.print("[red]Seçmen bulunamadı.[/red]")

    def sikayet_ekle(self):
        #Seçmen şikayetlerini kaydeder."""
        if not self.dosya_var_mi(self.sikayet_dosyasi):
            os.makedirs(os.path.dirname(self.sikayet_dosyasi), exist_ok=True)

        if not self.kullanici_kimlik:
            return "[yellow]Giriş yapmanız gerekiyor.[/yellow]"

        self.console.print("[bold blue]Şikayetinizi yazınız:[/bold blue]")
        sikayet_metni = input("> ")
        if not sikayet_metni.strip():
            return "[red]Şikayet metni boş bırakılamaz.[/red]"

        with open(self.sikayet_dosyasi, "a", encoding="utf-8") as dosya:
            dosya.write(f"Kimlik: {self.kullanici_kimlik}, Şikayet: {sikayet_metni}\n")

        return "[green]Şikayet başarıyla kaydedildi.[/green]"

    def ana_menu(self):
        #Giriş sonrası seçim menüsü."""
        while True:
            self.console.print("\n[bold cyan]--- Seçim Menüsü ---[bold cyan]")
            self.console.print("[1] Seçmen Bilgileri", style="bold yellow")
            self.console.print("[2] Şikayet Ekle", style="bold yellow")
            self.console.print("[3] Çıkış", style="bold yellow")

            secim = input("Seçiminizi yapın: ")

            if secim == "1":
                self.secmen_bilgileri_goster()

            elif secim == "2":
                sonuc = self.sikayet_ekle()
                self.console.print(sonuc)

            elif secim == "3":
                self.console.print("[bold green]Çıkış yapılıyor. İyi günler![bold green]")
                break

            else:
                self.console.print("[red]Geçersiz seçim, lütfen tekrar deneyin.[/red]")

# Örnek kullanım
if __name__ == "__main__":
    secmen = SecmenBilgileri()
    toplam_secmen = SecmenBilgileri.secmen_sayisi()
    print(f"Toplam seçmen sayısı: {toplam_secmen}")
    secmen.ana_menu()
