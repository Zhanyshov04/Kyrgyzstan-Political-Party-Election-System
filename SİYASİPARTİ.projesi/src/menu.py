from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich.align import Align
from rich import box
from aday_ve_parti_paneli.aday_ve_parti_bilgileri import AdayPartiBilgileri
from oy_kullanma_paneli.oy_verme import OyVerme
from oy_kullanma_paneli.kayit_olma import Oy_vermek_kayit
from oy_kullanma_paneli.oy_sayma import OySayimi
from secmen_paneli.secmen_bilgileri import SecmenBilgileri
from aday_ve_parti_paneli.bilgileri_duzenleme import BilgileriDuzenleme 
import os

PARTI_DOSYASI = "txt_dosyalar/partiler.txt"
ADAY_DOSYASI = "txt_dosyalar/adaylar.txt"

console = Console()

# Giriş metnini terminal genişliğine göre ortalamak için Align kullanılıyor.
welcome_text = Text("Siyasi Parti Yönetim Sistemine Hoş Geldiniz!", style="bold white on blue")
console.print(Align.center(welcome_text))

# Ana menüyü ve alt menüleri kontrol eden sınıf
class Menu:
    def __init__(self):
        # Alt panel ve işlem sınıflarını initialize eder.
        self.aday_parti_bilgileri = AdayPartiBilgileri()
        self.oy_sayma = OySayimi("txt_dosyalar/oylar.txt")
        self.oy_verme = OyVerme()
        self.kayit_olma = Oy_vermek_kayit()
        self.secmen_bilgileri = SecmenBilgileri()
        self.bilgileri_duzenleme = BilgileriDuzenleme()

    # Ana menüyü kullanıcıya sunar ve seçimlerine göre işlem başlatır.
    def main_menu(self):
        while True:
            console.print(Panel("=== [bold blue]Ana Menü[/bold blue] ===\n1. Aday ve Parti Paneli\n2. Seçim ve Oy Kullanma Paneli\n3. Seçmen Paneli\n4. Çıkış", 
                                style="bold white", expand=False))
            secim = input("Seçiminizi yapınız: ")

            if secim == "1":
                self.aday_ve_parti_menu()
            elif secim == "2":
                self.secim_ve_oy_menu()
            elif secim == "3":
                self.secmen_menu()
            elif secim == "4":
                console.print("[bold red]Çıkış yapılıyor...[/bold red]")
                break
            else:
                console.print("[bold red]Geçersiz seçim! Lütfen tekrar deneyin.[/bold red]")

    # Aday ve parti işlemlerini yöneten menü
    def aday_ve_parti_menu(self):
        while True:
            console.print(Panel("=== [bold blue]Aday ve Parti Paneli[/bold blue] ===\n1. Aday ve Parti Bilgileri\n2. Aday ve Parti İşlemleri\n3. Geri Dön", 
                                style="bold white", expand=False))
            secim = input("Seçiminizi yapınız: ")

            if secim == "1":
                self.bilgi_menu()
            elif secim == "2":
                self.bilgi_duzenle_menu()
            elif secim == "3":
                break
            else:
                console.print("[bold red]Geçersiz seçim![/bold red]")

    # Aday ve parti bilgilerini görüntüleme menüsü
    def bilgi_menu(self):
        while True:
            self.aday_parti_bilgileri.goster_menu()
            secim = input("Seçiminizi yapınız: ")

            if secim == "1":
                self.aday_parti_bilgileri.partileri_goster()
            elif secim == "2":
                console.print("[bold green]Ana menüye dönülüyor...[/bold green]\n")
                break                                                                                                                                                                                 
            else:
                console.print("[bold red]Geçersiz seçim! Lütfen tekrar deneyin.[/bold red]")

    # Aday ve parti bilgilerini düzenleme menüsü
    def bilgi_duzenle_menu(self):
        while True:
            console.print(Panel("Bilgileri Düzenleme Paneli\n1. Şifre Oluşturma\n2. Bilgileri Düzenleme\n3. Ana Menüye Dön", 
                                style="bold white", expand=False))
            secim = input("Lütfen bir seçim yapınız: ")

            if secim == "1":
                self.bilgileri_duzenleme.sifre_olusturma()
            elif secim == "2":
                self.bilgileri_duzenleme.bilgileri_duzenleme()
            elif secim == "3":
                console.print("[bold green]Ana menüye dönülüyor...[/bold green]")
                break
            else:
                console.print("[bold red]Hatalı seçim, lütfen tekrar deneyin.[/bold red]")

    # Seçim ve oy kullanma işlemleri menüsü
    def secim_ve_oy_menu(self):
        while True:
            console.print(Panel("=== [bold blue]Seçim ve Oy Kullanma Paneli[/bold blue] ===\n1. Oy Kullanmak İçin Kayıt Ol\n2. Oy Kullan\n3. Seçim sonuçlarını görmek\n4. Geri Dön", 
                                style="bold white", expand=False))
            secim = input("Seçiminizi yapınız: ")

            if secim == "1":
                self.kayit_olma.kayit_ol("txt_dosyalar/secmenler.txt")
            elif secim == "2":
                self.oy_verme.oy_kullan()
            elif secim == "3":
                self.oy_sayma.raporla()
            elif secim == "4":
                break
            else:
                console.print("[bold red]Geçersiz seçim! Lütfen tekrar deneyin.[/bold red]")
   
    # Seçmen panelini yöneten menü
    def secmen_menu(self):
        print("=== Seçmen Paneli ===")
        if self.secmen_bilgileri.giris_yap():
            self.secmen_bilgileri.ana_menu()
        else:
            print("Giriş başarısız. Programdan çıkılıyor.")
