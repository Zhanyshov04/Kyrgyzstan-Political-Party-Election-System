import os
from rich.console import Console
from rich.table import Table
from rich import box
from rich.prompt import Prompt
from colorama import Fore

class OyVerme:
    def __init__(self):
        self.console = Console()
        self.secmen_dosya = "txt_dosyalar/secmenler.txt"
        self.oy_dosya = "txt_dosyalar/oylar.txt"
        self.partiler_dosya = "txt_dosyalar/partiler.txt"
        self.adaylar_dosya = "txt_dosyalar/adaylar.txt"
        self.dosya_kontrol_ve_olustur(self.secmen_dosya)
        self.dosya_kontrol_ve_olustur(self.oy_dosya)
        self.dosya_kontrol_ve_olustur(self.partiler_dosya)
        self.dosya_kontrol_ve_olustur(self.adaylar_dosya)

    def dosya_kontrol_ve_olustur(self, dosya_yolu):
        #Dosya yoksa oluşturur.
        dizin = os.path.dirname(dosya_yolu)
        if not os.path.exists(dizin):
            os.makedirs(dizin)
        if not os.path.exists(dosya_yolu):
            with open(dosya_yolu, "w", encoding="utf-8") as dosya:
                pass

    def oy_kullan(self):
        self.console.print("[bold cyan]Oy kullanma sistemine hoş geldiniz![/bold cyan]")

        kimlik = input(Fore.YELLOW + "Kimlik numaranız: " + Fore.WHITE + " ").strip()
        sifre = input(Fore.YELLOW + "Şifreniz: " + Fore.WHITE + "").strip()

        try:
            with open(self.secmen_dosya, "r", encoding="utf-8") as file:
                secmenler = file.readlines()

            with open(self.oy_dosya, "r", encoding="utf-8") as oy_file:
                oylar = oy_file.readlines()
                oy_vermis_kimlikler = [oy.strip().split(",")[0] for oy in oylar]

            secmen_bolge = None

            for secmen in secmenler:
                bilgiler = secmen.strip().split(",")
                if len(bilgiler) >= 6 and bilgiler[1] == kimlik and bilgiler[5] == sifre:
                    if kimlik in oy_vermis_kimlikler:
                        self.console.print(f"[bold red]{bilgiler[0]}, daha önce oy kullanmışsınız. Oy kullanamazsınız.[/bold red]")
                        return

                    secmen_bolge = bilgiler[4].strip()
                    break

            if secmen_bolge is None:
                self.console.print("[bold red]Kimlik veya şifre hatalı. Lütfen tekrar deneyiniz.[/bold red]")
                return

            self.console.print(f"[bold green]\nBölgeniz: {secmen_bolge}[/bold green]")
            
            with open(self.partiler_dosya, "r", encoding="utf-8") as partiler_file:
                partiler = [p.strip().split(",")[0] for p in partiler_file.readlines()]

            parti_tablosu = Table(title="Partiler", box=box.ROUNDED, show_lines=True)
            parti_tablosu.add_column("Sıra No", justify="center", style="cyan")
            parti_tablosu.add_column("Parti İsmi", style="magenta")

            for index, parti in enumerate(partiler, start=1):
                parti_tablosu.add_row(str(index), parti)

            self.console.print(parti_tablosu)

            parti = Prompt.ask("[bold yellow]Hangi partiye oy vermek istersiniz[/bold yellow]").strip()

            if parti.lower() not in [p.lower() for p in partiler]:
                self.console.print("[bold red]Geçersiz parti ismi. Lütfen geçerli bir parti giriniz.[/bold red]")
                return

            with open(self.adaylar_dosya, "r", encoding="utf-8") as adaylar_file:
                adaylar = [a.strip().split(",") for a in adaylar_file.readlines()]

            aday_tablosu = Table(title=f"Adaylar - {parti}", box=box.ROUNDED, show_lines=True)
            aday_tablosu.add_column("Sıra No", justify="center", style="cyan")
            aday_tablosu.add_column("Aday İsmi", style="magenta")
            aday_tablosu.add_column("Parti No", style="green")

            valid_adaylar = [a for a in adaylar if len(a) >= 6 and a[2].strip().lower() == parti.lower()]

            for index, aday in enumerate(valid_adaylar, start=1):
                aday_tablosu.add_row(str(index), aday[0], aday[3])

            self.console.print(aday_tablosu)

            parti_no = Prompt.ask(f"[bold yellow]{parti} partisinden hangi adayın Parti No'suna oy vermek istersiniz[/bold yellow]").strip()

            valid_aday = None
            for aday_bilgisi in valid_adaylar:
                if aday_bilgisi[3].strip() == parti_no:
                    valid_aday = aday_bilgisi[0].strip()
                    break

            if valid_aday is None:
                self.console.print("[bold red]Geçersiz aday bilgisi.[/bold red]")
                return

            with open(self.oy_dosya, "a", encoding="utf-8") as oy_file:
                oy_file.write(f"{kimlik},{secmen_bolge},{parti},{valid_aday}\n")

            self.console.print(f"[bold green]Başarıyla oy kullandınız! Oy verdiğiniz aday: {valid_aday}[/bold green]")

        except FileNotFoundError:
            self.console.print("[bold red]Dosyalar bulunamadı. Lütfen kayıt olun.[/bold red]")

    @staticmethod
    def gecerli_kimlik_no(kimlik):
        """
        Kimlik numarasının geçerli olup olmadığını kontrol eder.
        """
        return kimlik.isdigit() and len(kimlik) == 8

    @classmethod
    def oy_sistemi_raporu(cls):
        """
        Oy verme sistemine ait dosyaları kontrol eden bir rapor oluşturur.
        """
        rapor = [
            ("Secmen Dosyası", cls.dosya_durum("txt_dosyalar/secmenler.txt")),
            ("Oy Dosyası", cls.dosya_durum("txt_dosyalar/oylar.txt")),
            ("Partiler Dosyası", cls.dosya_durum("txt_dosyalar/partiler.txt")),
            ("Adaylar Dosyası", cls.dosya_durum("txt_dosyalar/adaylar.txt")),
        ]
        console = Console()
        table = Table(title="Oy Sistemi Raporu", box=box.ROUNDED, show_lines=True)
        table.add_column("Dosya", style="magenta")
        table.add_column("Durum", style="green")

        for dosya, durum in rapor:
            table.add_row(dosya, durum)

        console.print(table)

    @staticmethod
    def dosya_durum(dosya_yolu):
        """
        Belirtilen dosyanın mevcut olup olmadığını kontrol eder.
        """
        return "Mevcut" if os.path.exists(dosya_yolu) else "Eksik"
