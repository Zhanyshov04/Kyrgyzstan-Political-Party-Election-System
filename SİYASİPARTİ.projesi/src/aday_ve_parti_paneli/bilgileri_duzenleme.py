import os
import random
import hashlib
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt
from rich.panel import Panel
from rich import print

class BilgileriDuzenleme:
    def __init__(self):
        self.console = Console()
        self.adaylar_dosya_yolu = "txt_dosyalar/adaylar.txt"
        self.sifre_dosya = "txt_dosyalar/aday_sifresi.txt"
        self.partiler_dosya_yolu = "txt_dosyalar/partiler.txt"

    #Kullanıcıdan bilgileri alır ve kontrol eder. Bilgiler doğruysa şifre oluşturur
    def sifre_olusturma(self):
        """
        Kullanıcıdan bilgileri alır ve kontrol eder. Bilgiler doğruysa şifre oluşturur.
        """
        self.console.rule("[bold blue]Şifre Oluşturma")

        ad_soyad = input("Ad Soyad: ").strip()
        kimlik = input("Kimlik Numarası: ").strip()
        parti_adi = input("Parti Adı: ").strip()
        parti_numarasi = input("Parti Numarası: ").strip()

        if self.aday_dogrula(ad_soyad, kimlik, parti_adi, parti_numarasi):
            sifre = self.sifre_uret(ad_soyad, kimlik)
            self.console.print(f"[bold green]Şifre başarıyla oluşturuldu: [white]{sifre}")
            self.sifre_kaydet(ad_soyad, kimlik, sifre, parti_adi, parti_numarasi)
        else:
            self.console.print("[bold red]Hata: Girilen bilgiler adaylar.txt dosyasında bulunamadı. Şifre oluşturulamadı.")

    # Aday bilgilerini adaylar.txt dosyasından kontrol eder
    def aday_dogrula(self, ad_soyad, kimlik, parti_adi, parti_numarasi):
        """
        Aday bilgilerini adaylar.txt dosyasından kontrol eder.
        """
        try:
            with open(self.adaylar_dosya_yolu, "r", encoding="utf-8") as dosya:
                for satir in dosya:
                    satir = satir.strip()
                    if not satir or satir.startswith("Yeni-Güç Partisi") or satir.startswith("Turan Partisi"):
                        continue  # Boş satırları veya başlıkları atla
                    bilgiler = satir.split(", ")
                    if len(bilgiler) != 6:
                        continue  # Beklenmeyen formatlı satırları atla
                    dosya_ad_soyad, dosya_kimlik, dosya_parti, dosya_parti_numarasi, _, _ = bilgiler
                    if (
                        dosya_ad_soyad.lower() == ad_soyad.lower() and
                        dosya_kimlik == kimlik and
                        dosya_parti.lower() == parti_adi.lower() and
                        dosya_parti_numarasi == parti_numarasi
                    ):
                        return True
        except FileNotFoundError:
            self.console.print("[bold red]Hata: adaylar.txt dosyası bulunamadı.")
        return False

    #  Kullanıcı için rastgele bir şifre üretir.
    def sifre_uret(self, ad_soyad, kimlik):
        """
        Kullanıcı için rastgele bir şifre üretir.
        """
        salt = str(random.randint(1000, 9999))
        sifre_ham = ad_soyad + kimlik + salt
        sifre = hashlib.sha256(sifre_ham.encode()).hexdigest()[:8]
        return sifre

    # Üretilen şifreyi ve aday bilgilerini dosyaya kaydeder.
    def sifre_kaydet(self, ad_soyad, kimlik, sifre, parti_adi, parti_numarasi):
        #Üretilen şifreyi ve aday bilgilerini dosyaya kaydeder.
        with open(self.sifre_dosya, "a", encoding="utf-8") as dosya:
            # Dosya boyutunu kontrol eder, eğer boşsa başlık satırı ekler
            if os.path.getsize(self.sifre_dosya) == 0:
                dosya.write("Adayların şifreleri:\n")
            dosya.write(f"{ad_soyad}, {kimlik}, {sifre}, {parti_adi}, {parti_numarasi}\n")
        self.console.print("[bold green]Şifre ve aday bilgileri dosyaya kaydedildi.")

    def bilgileri_duzenleme(self):
        self.console.print(Panel("[bold cyan]Bilgileri Düzenleme[/bold cyan]", expand=False))
        
        # Kullanıcıdan kimlik numarası ve şifre girişi yapılır
        kimlik = Prompt.ask("[bold yellow]Kimlik Numarası[/bold yellow]")
        self.console.print("[bold yellow]Şifre[/bold yellow]: ", end="")
        mevcut_sifre = input()

        # Şifre dosyasının varlığını kontrol eder, yoksa hata mesajı gösterir.
        if not os.path.exists(self.sifre_dosya):
            self.console.print("[bold red]Adaylar dosyası bulunamadı.[/bold red]")
            return

        with open(self.sifre_dosya, "r", encoding="utf-8") as dosya:
            adaylar = dosya.readlines()

        for aday in adaylar:
            bilgiler = aday.strip().split(",")
            if len(bilgiler) >= 4 and bilgiler[1].strip() == kimlik:
                kayitli_sifre = bilgiler[2].strip()
                if mevcut_sifre == kayitli_sifre:
                    self.console.print("[bold green]Şifre doğrulandı! İşlem menüsüne yönlendiriliyorsunuz...[/bold green]")
                    self.islem_menu()
                    return
                else:
                    self.console.print("[bold red]Hatalı şifre girdiniz.[/bold red]")
                    return

        self.console.print("[bold red]Girdiğiniz kimlik numarasıyla eşleşen bir aday bulunamadı.[/bold red]")

    def islem_menu(self):
        while True:
            # Menü Başlığı için Panel
            self.console.print(Panel("[bold cyan]İşlem Seçim Menüsü[/bold cyan]", expand=False))

            # Tablo ile seçenekleri göster
            table = Table(show_header=True, header_style="bold magenta")
            table.add_column("No", justify="center")
            table.add_column("İşlem")
            table.add_row("1", "Yeni Parti Ekleme")
            table.add_row("2", "Mevcut Partiyi Silme")
            table.add_row("3", "Parti Bilgilerini Güncelleme")
            table.add_row("4", "Yeni Aday Ekleme")
            table.add_row("5", "Mevcut Adayı Silme")
            table.add_row("6", "Aday Bilgilerini Güncelleme")
            table.add_row("7", "Çıkış")
            
            self.console.print(table)

            secim = Prompt.ask("[bold yellow]Lütfen bir işlem seçiniz[/bold yellow]")

            if secim == "1":
                self.yeni_parti_ekle()
            elif secim == "2":
                self.parti_sil()
            elif secim == "3":
                self.parti_guncelle()
            elif secim == "4":
                self.aday_ekle()
            elif secim == "5":
                self.aday_sil()
            elif secim == "6":
                self.aday_guncelle()
            elif secim == "7":
                self.console.print("[bold red]Çıkış yapılıyor...[/bold red]")
                break
            else:
                self.console.print("[bold red]Hatalı seçim, lütfen tekrar deneyin.[/bold red]")

    # Yeni bir parti eklemek için kullanıcıdan gerekli bilgileri alır
    def yeni_parti_ekle(self):
        self.console.print(Panel("[bold cyan]Yeni Parti Ekleme[/bold cyan]", expand=False))

        parti_adi = Prompt.ask("[bold yellow]Parti Adı[/bold yellow]")
        kurulus_tarihi = Prompt.ask("[bold yellow]Kuruluş Tarihi[/bold yellow]")
        genel_baskan = Prompt.ask("[bold yellow]Genel Başkan[/bold yellow]")
        bolge = Prompt.ask("[bold yellow]Bölge[/bold yellow]")

        with open(self.partiler_dosya_yolu, "a", encoding="utf-8") as dosya:
            dosya.write(f"{parti_adi}, {kurulus_tarihi}, {genel_baskan}, {bolge}\n")

        self.console.print("[bold green]Yeni parti başarıyla eklendi.[/bold green]")

    # Mevcut bir partiyi silmek için kullanıcıdan parti adı alır.
    def parti_sil(self):
        self.console.print(Panel("[bold cyan]Mevcut Partiyi Silme[/bold cyan]", expand=False))

        parti_adi = Prompt.ask("[bold yellow]Silmek istediğiniz parti adı[/bold yellow]")

        if not os.path.exists(self.partiler_dosya_yolu):
            self.console.print("[bold red]Partiler dosyası bulunamadı.[/bold red]")
            return

        with open(self.partiler_dosya_yolu, "r", encoding="utf-8") as dosya:
            partiler = dosya.readlines()

        with open(self.partiler_dosya_yolu, "w", encoding="utf-8") as dosya:
            silindi = False
            for parti in partiler:
                bilgiler = parti.strip().split(", ")
                if len(bilgiler) >= 2 and bilgiler[0].strip().lower() == parti_adi.lower():
                    self.console.print(f"[bold green]{parti_adi} partisi başarıyla silindi.[/bold green]")
                    silindi = True
                else:
                    dosya.write(parti)

            if not silindi:
                self.console.print(f"[bold red]{parti_adi} partisi bulunamadı.[/bold red]")

    def parti_guncelle(self): # Parti bilgilerini güncellemek için kullanıcıdan parti adı alır.
        self.console.print(Panel("[bold cyan]Parti Bilgilerini Güncelleme[/bold cyan]", expand=False))

        parti_adi = Prompt.ask("[bold yellow]Güncellemek istediğiniz parti adı[/bold yellow]")

        if not os.path.exists(self.partiler_dosya_yolu):
            self.console.print("[bold red]Partiler dosyası bulunamadı.[/bold red]")
            return

        with open(self.partiler_dosya_yolu, "r", encoding="utf-8") as dosya:
            partiler = dosya.readlines()

        yeni_icerik = []
        parti_bulundu = False

        for parti in partiler:
            bilgiler = parti.strip().split(", ")
            if len(bilgiler) >= 1 and bilgiler[0].strip().lower() == parti_adi.lower():
                parti_bulundu = True
                self.console.print("[bold yellow]Hangi bilgiyi güncellemek istiyorsunuz?[/bold yellow]")
                table = Table(title="[bold yellow]Bilgi Seçenekleri[/bold yellow]", show_header=False)
                table.add_column("No")
                table.add_column("Bilgi")

                table.add_row("1", "Parti Adı")
                table.add_row("2", "Kuruluş Tarihi")
                table.add_row("3", "Genel Başkan")
                table.add_row("4", "Bölge")

                self.console.print(table)

                secim = Prompt.ask("[bold green]Seçiminiz[/bold green]")

                if secim == "1":
                    bilgiler[0] = Prompt.ask("[bold yellow]Yeni Parti Adı[/bold yellow]")
                elif secim == "2":
                    bilgiler[1] = Prompt.ask("[bold yellow]Yeni Kuruluş Tarihi[/bold yellow]")
                elif secim == "3":
                    bilgiler[2] = Prompt.ask("[bold yellow]Yeni Genel Başkan[/bold yellow]")
                elif secim == "4":
                    bilgiler[3] = Prompt.ask("[bold yellow]Yeni Bölge[/bold yellow]")
                else:
                    self.console.print("[bold red]Geçersiz seçim.[/bold red]")

            yeni_icerik.append(", ".join(bilgiler) + "\n")

        if not parti_bulundu:
            self.console.print(f"[bold red]{parti_adi} partisi bulunamadı.[/bold red]")
        else:
            with open(self.partiler_dosya_yolu, "w", encoding="utf-8") as dosya:
                dosya.writelines(yeni_icerik)
            self.console.print(f"[bold green]{parti_adi} partisi başarıyla güncellendi.[/bold green]")

    # Yeni bir aday eklemek için kullanıcıdan gerekli bilgileri alır.
    def aday_ekle(self):
        self.console.print(Panel("[bold cyan]Yeni Aday Ekleme[/bold cyan]", expand=False))

        # Kullanıcıdan bilgileri al
        ad_soyad = Prompt.ask("[bold yellow]Ad Soyad[/bold yellow]")
        kimlik = Prompt.ask("[bold yellow]Kimlik Numarası[/bold yellow]")
        parti_adi = Prompt.ask("[bold yellow]Parti Adı[/bold yellow]")
        parti_numarasi = Prompt.ask("[bold yellow]Parti Numarası[/bold yellow]")
        dogum_tarihi = Prompt.ask("[bold yellow]Doğum Tarihi (YYYY-AA-GG)[/bold yellow]")
        dogum_yeri = Prompt.ask("[bold yellow]Doğum Yeri[/bold yellow]")

        # Dosya yoksa oluştur
        if not os.path.exists(self.adaylar_dosya_yolu):
            with open(self.adaylar_dosya_yolu, "w", encoding="utf-8"):
                pass

        # Dosya içeriğini oku ve kontrol yap
        with open(self.adaylar_dosya_yolu, "r", encoding="utf-8") as dosya:
            adaylar = dosya.readlines()

        parti_bulundu = False
        yeni_icerik = []
        for satir in adaylar:
            if satir.strip() == parti_adi:
                parti_bulundu = True
                yeni_icerik.append(satir)
                yeni_icerik.append(f"{ad_soyad}, {kimlik}, {parti_adi}, {parti_numarasi}, {dogum_tarihi}, {dogum_yeri}\n")
            else:
                yeni_icerik.append(satir)

        if not parti_bulundu:
            yeni_icerik.append(f"\n{parti_adi}\n")
            yeni_icerik.append(f"{ad_soyad}, {kimlik}, {parti_adi}, {parti_numarasi}, {dogum_tarihi}, {dogum_yeri}\n")

        # Güncellenmiş içeriği dosyaya yaz
        with open(self.adaylar_dosya_yolu, "w", encoding="utf-8") as dosya:
            dosya.writelines(yeni_icerik)

        # İşlem sonucu
        self.console.print(
            Panel(
                f"[bold green]Yeni aday başarıyla eklendi![/bold green]\n\n"
                f"[bold]Ad Soyad:[/bold] {ad_soyad}\n"
                f"[bold]Kimlik Numarası:[/bold] {kimlik}\n"
                f"[bold]Parti Adı:[/bold] {parti_adi}\n"
                f"[bold]Parti Numarası:[/bold] {parti_numarasi}\n"
                f"[bold]Doğum Tarihi:[/bold] {dogum_tarihi}\n"
                f"[bold]Doğum Yeri:[/bold] {dogum_yeri}",
                title="[bold cyan]Aday Ekleme Başarılı[/bold cyan]",
                expand=False,
            )
        )

    # Print a title panel for deleting a candidate
    def aday_sil(self):
        self.console.print(Panel("[bold cyan]Mevcut Adayı Silme[/bold cyan]", expand=False))
        kimlik = Prompt.ask("[bold yellow]Silmek istediğiniz adayın kimlik numarası[/bold yellow]")

        if not os.path.exists(self.adaylar_dosya_yolu):
            self.console.print("[bold red]Adaylar dosyası bulunamadı.[/bold red]")
            return

        with open(self.adaylar_dosya_yolu, "r", encoding="utf-8") as dosya:
            adaylar = dosya.readlines()

        with open(self.adaylar_dosya_yolu, "w", encoding="utf-8") as dosya:
            silindi = False
            for aday in adaylar:
                bilgiler = aday.strip().split(",")
                if len(bilgiler) >= 2 and bilgiler[1].strip() == kimlik:
                    silindi = True
                    self.console.print(f"[bold green]{kimlik} kimlik numaralı aday silindi.[/bold green]")
                else:
                    dosya.write(aday)

            if not silindi:
                self.console.print(f"[bold red]{kimlik} kimlik numaralı aday bulunamadı.[/bold red]")

    # Kullanıcıya aday bilgilerini güncelleme başlığını göster
    def aday_guncelle(self):
        self.console.print(Panel("[bold cyan]Aday Bilgilerini Güncelleme[/bold cyan]", expand=False))

        kimlik = Prompt.ask("[bold yellow]Güncellemek istediğiniz adayın kimlik numarası[/bold yellow]")

        # Dosya yoksa hata göster
        if not os.path.exists(self.adaylar_dosya_yolu):
            self.console.print("[bold red]Hata:[/bold red] Adaylar dosyası bulunamadı.", style="bold red")
            return

        # Dosyayı oku
        with open(self.adaylar_dosya_yolu, "r", encoding="utf-8") as dosya:
            adaylar = dosya.readlines()

        yeni_icerik = []
        aday_bulundu = False

        for aday in adaylar:
            bilgiler = aday.strip().split(", ")

            # Eksik veya hatalı satırları işlem dışı bırak
            if len(bilgiler) < 6:
                yeni_icerik.append(aday)
                continue

            # Kimlik numarasını kontrol et
            if bilgiler[1].strip() == kimlik:
                aday_bulundu = True

                # Güncelleme seçeneklerini göster
                table = Table(title="[bold cyan]Bilgi Seçenekleri[/bold cyan]", box=None)
                table.add_column("Seçenek", justify="center")
                table.add_column("Bilgi Türü", justify="left")
                table.add_row("1", "Ad Soyad")
                table.add_row("2", "Kimlik numarası")
                table.add_row("3", "Parti Adı")
                table.add_row("4", "Parti Numarası")
                table.add_row("5", "Doğum Tarihi")
                table.add_row("6", "Doğum Yeri")
                self.console.print(table)

                secim = Prompt.ask("[bold yellow]Hangi bilgiyi güncellemek istiyorsunuz?[/bold yellow]")

                if secim == "1":
                    bilgiler[0] = Prompt.ask("[bold yellow]Yeni Ad Soyad[/bold yellow]")
                elif secim == "2":
                    bilgiler[1] = Prompt.ask("[bold yellow]Yeni Kimlik numarası[/bold yellow]")
                elif secim == "3":
                    bilgiler[2] = Prompt.ask("[bold yellow]Yeni Parti Adı[/bold yellow]")
                elif secim == "4":
                    bilgiler[3] = Prompt.ask("[bold yellow]Yeni Parti Numarası[/bold yellow]")
                elif secim == "5":
                    bilgiler[4] = Prompt.ask("[bold yellow]Yeni Doğum Tarihi[/bold yellow]")
                elif secim == "6":
                    bilgiler[5] = Prompt.ask("[bold yellow]Yeni Doğum Yeri[/bold yellow]")
                else:
                    self.console.print("[bold red]Geçersiz seçim![/bold red]")

            # Güncellenmiş veya aynı satırı ekle
            yeni_icerik.append(", ".join(bilgiler) + "\n")

        # Aday bulunamadıysa uyarı ver
        if not aday_bulundu:
            self.console.print(f"[bold red]Hata:[/bold red] {kimlik} numaralı aday bulunamadı.", style="bold red")
        else:
            # Güncellenmiş içeriği dosyaya yaz
            with open(self.adaylar_dosya_yolu, "w", encoding="utf-8") as dosya:
                dosya.writelines(yeni_icerik)
            self.console.print(f"[bold green]{kimlik} numaralı aday başarıyla güncellendi![/bold green]")