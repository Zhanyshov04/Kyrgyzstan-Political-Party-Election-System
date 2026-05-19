from rich.console import Console
from rich.table import Table
import os

class AdayPartiBilgileri:
    def __init__(self):
        # Kapsüllenen (özel) dosya yolları ve konsol nesnesi
        self.__parti_dosya = "txt_dosyalar/partiler.txt"
        self.__aday_dosya = "txt_dosyalar/adaylar.txt"
        self.__program_dosya = "txt_dosyalar/parti_program.txt"
        self.__console = Console()

    # Getter metodları: kontrollü erişim
    def get_parti_dosya(self):
        return self.__parti_dosya

    def get_aday_dosya(self):
        return self.__aday_dosya

    def get_program_dosya(self):
        return self.__program_dosya

    def get_console(self):
        return self.__console

    @staticmethod
    def kontrol_edilecek_dosyalar():
        """Kontrol edilecek dosya yollarını ve açıklamalarını döner."""
        return {
            "parti_dosya": "Seçime katılan partilerin bilgilerini tutar.",
            "aday_dosya": "Partilere ait adayların bilgilerini tutar.",
            "program_dosya": "Parti programlarını tutar."
        }

    @classmethod
    def sistem_durum_raporu(cls):
        """Sistem için gerekli dosyaların durumunu kontrol eder."""
        dosyalar = cls.kontrol_edilecek_dosyalar()
        eksik_dosyalar = []

        obj = cls()  # Örnekleme yaparak erişim
        for dosya, aciklama in dosyalar.items():
            dosya_yolu = getattr(obj, f"get_{dosya}")()  # Getter kullanarak erişim
            if not os.path.exists(dosya_yolu):
                eksik_dosyalar.append((dosya_yolu, aciklama))

        if eksik_dosyalar:
            rapor = "\n".join([f"- {dosya}: {aciklama}" for dosya, aciklama in eksik_dosyalar])
            return f"Eksik dosyalar tespit edildi:\n{rapor}"
        else:
            return "Tüm dosyalar mevcut. Sistem çalışmaya hazır."

    def goster_menu(self):
        """Ana menüyü gösterir."""
        table = Table(title="Bilgi Seçim Menüsü", style="cyan")
        table.add_column("Seçenek", justify="center", style="magenta", no_wrap=True)
        table.add_column("Açıklama", justify="left", style="green")

        table.add_row("1", "Seçime katılan partiler")
        table.add_row("2", "Ana Menüye Dön")

        self.__console.print(table)

    def partileri_goster(self):
        """Parti listesini gösterir."""
        try:
            with open(self.__parti_dosya, "r", encoding="utf-8") as dosya:
                partiler = dosya.readlines()
                partiler = [parti.strip() for parti in partiler if parti.strip()]

                table = Table(title="Seçime Katılan Partiler", style="cyan")
                table.add_column("No", justify="center", style="magenta")
                table.add_column("Parti Adı", justify="left", style="green")

                for idx, parti in enumerate(partiler, start=1):
                    parti_adi = parti.split(",")[0].strip()
                    table.add_row(str(idx), parti_adi)

                self.__console.print(table)

                self.parti_detay_sorgula(partiler)
        except FileNotFoundError:
            self.__console.print("[bold red]Partiler dosyası bulunamadı![/]")

    # Belirtilen parti hakkında detaylı bilgi sorgular
    def parti_detay_sorgula(self, partiler):
        """Belirtilen parti hakkında detaylı bilgi sorgular."""
        while True:
            self.get_console().print("[cyan]Partiler hakkında daha fazla bilgi almak için parti adını yazın (Ana menü için 'kapat' yazın):[/]")
            parti_adi = input("PARTİ ADI: ").strip().lower()

            if parti_adi == "kapat":
                break

            orijinal_parti = None
            for parti in partiler:
                if parti_adi == parti.split(",")[0].strip().lower():
                    orijinal_parti = parti
                    break

            if orijinal_parti:
                self.get_console().print("[bold green]Detaylar yükleniyor...[/]")
                self.parti_bilgileri_goster(orijinal_parti)
            else:
                self.get_console().print("[bold red]Geçersiz parti adı! Lütfen listeden bir parti adı girin.[/]")

    # Belirtilen parti hakkında detaylı bilgi gösterir
    def parti_bilgileri_goster(self, parti):
        """Belirtilen parti hakkında detaylı bilgi gösterir."""
        bilgiler = parti.split(",")
        if len(bilgiler) < 4:
            self.get_console().print("[bold red]Hata: Parti bilgileri eksik! Lütfen dosyayı kontrol edin.[/]")
            return

        detay = {
            "Genel Başkan": bilgiler[2].strip(),
            "Bölge": bilgiler[3].strip(),
            "Ülke": "Kırgızistan",
            "Kuruluş Tarihi": bilgiler[1].strip()
        }

        table = Table(title=f"{bilgiler[0].strip()} Detay Bilgisi", style="cyan")
        table.add_column("Bilgi", justify="left", style="magenta")
        table.add_column("Detay", justify="left", style="green")

        for key, value in detay.items():
            table.add_row(key, value)

        self.get_console().print(table)
        self.detayli_bilgi_menu(bilgiler[0].strip())

    # Kullanıcıya belirtilen parti için daha fazla bilgi seçenekleri sunar.
    def detayli_bilgi_menu(self, parti_adi):
        """Parti hakkında daha fazla bilgi seçenekleri sunar."""
        while True:
            self.get_console().print("[cyan]Daha fazla bilgi için:[/]")
            self.get_console().print("[green]1. Parti Programı\n2. Adaylar\n3. Ana menüye dönmek için[/]")
            secim = input("Seçiminizi yapınız: ")

            if secim == "1":
                self.parti_programi_goster(parti_adi)
            elif secim == "2":
                self.adaylari_goster(parti_adi)
            elif secim == "3":
                break
            else:
                self.get_console().print("[bold red]Geçersiz seçim! Lütfen tekrar deneyin.[/]")

    # Belirtilen partiye ait programı gösterir
    def parti_programi_goster(self, parti_adi):
        """Belirtilen partiye ait programı gösterir."""
        try:
            with open(self.get_program_dosya(), "r", encoding="utf-8") as dosya:
                programlar = dosya.read().split("\n\n")

            for program in programlar:
                if program.split("\n")[0].strip().lower() == parti_adi.lower():
                    self.get_console().print(f"[bold green]Parti Programı ({parti_adi}):\n[/]{program}")
                    return

            self.get_console().print(f"[bold red]Hata:[/] '{parti_adi}' adına ait parti programı bulunamadı.")

        except FileNotFoundError:
            self.get_console().print("[bold red]Parti program dosyası bulunamadı![/]")

    # Adayları dosyadan okuyup parti bazında listeler
    def adaylari_goster(self, parti_adi):
        """Adayları dosyadan okuyup parti bazında listeler."""
        try:
            with open(self.get_aday_dosya(), "r", encoding="utf-8") as dosya:
                adaylar = dosya.readlines()

                table = Table(title=f"{parti_adi} Adayları", style="cyan")
                table.add_column("No", justify="center", style="magenta")
                table.add_column("Ad", justify="left", style="green")
                table.add_column("Soyad", justify="left", style="green")

                aday_listesi = []
                parti_bulundu = False
                for satir in adaylar:
                    if satir.strip() == parti_adi:
                        parti_bulundu = True
                        continue
                    if parti_bulundu:
                        if satir.strip() == "":
                            break
                        bilgiler = satir.split(",")
                        isim_soyisim = bilgiler[0].strip().split()
                        table.add_row(str(len(aday_listesi) + 1), isim_soyisim[0], isim_soyisim[1])
                        aday_listesi.append(satir.strip())

                if aday_listesi:
                    self.get_console().print(table)
                    self.aday_detay_sorgula(aday_listesi)
                else:
                    self.get_console().print(f"[bold red]{parti_adi} partisi için aday bilgisi bulunamadı![/]")

        except FileNotFoundError:
            self.get_console().print("[bold red]Adaylar dosyası bulunamadı![/]")

    def aday_detay_sorgula(self, adaylar):
        """Belirtilen aday hakkında detaylı bilgi sorgular."""
        while True:
            self.__console.print("[cyan]Daha fazla bilgi almak için adayın ismini ya da soyadını yazın (Ana menü için 'çıkış' yazın):[/]")
            aday_adi = input("ADAY İSMİ/ SOYİSMİ: ").strip().lower()

            if aday_adi == "çıkış":
                break

            detay_bulundu = False
            for aday in adaylar:
                bilgiler = aday.split(",")
                isim_soyisim = bilgiler[0].strip().lower()
                if aday_adi in isim_soyisim:
                    self.get_console().print("[bold green]Aday Detayları:[/]")
                    detay = {
                        "Kimlik NO": bilgiler[1].strip(),
                        "Parti Adı": bilgiler[2].strip(),
                        "Parti NO": bilgiler[3].strip(),
                        "Doğum Tarihi": bilgiler[4].strip(),
                        "Doğum yeri": bilgiler[5].strip()
                    }

                    table = Table(title="Aday Detayları", style="cyan")
                    table.add_column("Bilgi", justify="left", style="magenta")
                    table.add_column("Detay", justify="left", style="green")

                    for key, value in detay.items():
                        table.add_row(key, value)

                    self.get_console().print(table)
                    detay_bulundu = True

            if not detay_bulundu:
                self.get_console().print("[bold red]Geçersiz aday adı! Lütfen tekrar deneyin.[/]")
