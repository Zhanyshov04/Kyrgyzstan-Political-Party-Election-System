import random
import string
from rich.console import Console
from rich.table import Table

class Oy_vermek_kayit: # Oy verme işlemi için kayıt yönetimini sağlayan sınıf
    def __init__(self):  # Sınıfın yapıcı metodu, bir "Console" nesnesi oluşturur
        self.console = Console()

    def kayit_ol(self, dosya_yolu): # Kayıt olma işlemini gerçekleştirir ve bilgileri bir dosyaya yazar
        self.console.print("\n[bold blue]===[/] [bold yellow]Kayıt Olma İşlemi[/bold yellow] [bold blue]===[/]", style="bold")

        ad_soyad = input("\033[32mAd Soyad: \033[0m")
        kimlik = input("\033[32mKimlik No: \033[0m")
        dogum_tarihi = input("\033[32mDoğum Tarihi (YYYY-MM-DD): \033[0m")
        uyruk = input("\033[32mUyruk: \033[0m")
        
        bolgeler = {
            "01": "Bişkek",
            "02": "Oş",
            "03": "Batken",
            "04": "Calal-Abad",
            "05": "Narın",
            "06": "Ysyk-Göl",
            "07": "Talas",
            "08": "Çüy"
        }

        self.goster_bolgeler(bolgeler)

        bolge = input("\033[32mBölge (ör. 01, 02): \033[0m")
        if bolge not in bolgeler:
            self.console.print("[bold red]Bu bölgede oy kullanamazsınız.[/bold red]", style="bold red")
            return

        if uyruk.lower() != "kyrgyzstan":
            self.console.print("[bold red]Sadece Kyrgyzstan vatandaşları oy kullanabilir.[/bold red]", style="bold red")
            return

        yil = int(dogum_tarihi.split("-")[0])
        if (2024 - yil) < 18:
            self.console.print("[bold red]Oy kullanmak için en az 18 yaşında olmalısınız.[/bold red]", style="bold red")
            return

        sifre = self.sifre_uret()
        self.console.print(f"[bold green]Kayıt başarılı! Şifreniz: [bold yellow]{sifre}[/bold yellow][/bold green]", style="bold green")

        try:
            with open(dosya_yolu, "a", encoding="utf-8") as dosya:
                dosya.write(f"{ad_soyad},{kimlik},{dogum_tarihi},{uyruk},{bolgeler[bolge]},{sifre}\n")
        except FileNotFoundError:
            self.console.print("[bold red]Seçmen dosyası bulunamadı.[/bold red]", style="bold red")
    # Rastgele bir şifre oluşturur
    @staticmethod
    def sifre_uret():
        """Rastgele bir şifre oluşturur."""
        return ''.join(random.choices(string.ascii_letters + string.digits, k=8))
     # Bölgeleri tablo şeklinde gösterir
    @classmethod
    def goster_bolgeler(cls, bolgeler):
        """Bölgeleri tablo şeklinde gösterir."""
        console = Console()
        console.print("\n[bold yellow]Mevcut Bölgeler:[/bold yellow]")
        table = Table(title="Bölgeler", show_header=True, header_style="bold magenta")
        table.add_column("Kod", style="cyan")
        table.add_column("Bölge Adı", style="green")

        for kod, ad in bolgeler.items():
            table.add_row(kod, ad)

        console.print(table)
       
