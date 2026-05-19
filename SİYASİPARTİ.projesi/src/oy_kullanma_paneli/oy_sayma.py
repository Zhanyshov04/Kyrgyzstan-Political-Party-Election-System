from collections import Counter, defaultdict
import matplotlib.pyplot as plt
from rich.console import Console
from rich.table import Table

class OySayimi:
    def __init__(self, oy_dosya):
        self.oy_dosya = oy_dosya
        self.console = Console()

    def oylari_oku(self):
        #Oylar dosyasını okuyup liste olarak döndürür."""
        oylar = []
        try:
            with open(self.oy_dosya, "r", encoding="utf-8") as dosya:
                for satir in dosya:
                    bilgiler = satir.strip().split(",")
                    if len(bilgiler) == 4:
                        kimlik, bolge, parti, aday = bilgiler
                        oylar.append({"kimlik": kimlik, "bolge": bolge, "parti": parti, "aday": aday})
        except FileNotFoundError:
            self.console.print(f"[bold red]{self.oy_dosya} dosyası bulunamadı![/bold red]")
        return oylar

    def genel_oy_sayisi(self, oylar):
        #Genel seçim sonucunda kullanılan toplam oy sayısını döndürür."""
        return len(oylar)

    def partilere_gore_oy_sayisi(self, oylar):
        #Partilere göre oy sayısını hesaplar."""
        parti_oylari = Counter([oy["parti"] for oy in oylar])
        return sorted(parti_oylari.items(), key=lambda x: x[1], reverse=True)

    def adaylara_gore_oy_sayisi(self, oylar):
        #Adaylara göre oy sayısını hesaplar."""
        aday_parti = {oy["aday"]: oy["parti"] for oy in oylar}
        aday_oylari = Counter([oy["aday"] for oy in oylar])
        return sorted([(aday, aday_parti[aday], oy) for aday, oy in aday_oylari.items()], key=lambda x: x[2], reverse=True)

    def bolgelere_gore_parti_oylari(self, oylar):
        #Bölgelere göre partilerin aldığı oyları hesaplar."""
        bolge_parti_oylari = defaultdict(Counter)
        for oy in oylar:
            bolge_parti_oylari[oy["bolge"]][oy["parti"]] += 1
        return bolge_parti_oylari

    def parti_ve_aday_oy_grafik(self, oylar):
        #Partilere ve adaylara göre oy dağılımını yan yana pasta grafiğinde gösterir."""
        parti_oylari = Counter([oy["parti"] for oy in oylar])
        aday_oylari = Counter([oy["aday"] for oy in oylar])

        if not parti_oylari or not aday_oylari:
            self.console.print("[bold red]Grafik oluşturmak için yeterli veri bulunmamaktadır.[/bold red]")
            return

        # Partilere göre oy grafiği
        plt.figure(figsize=(16, 8))
        plt.subplot(1, 2, 1)
        labels = parti_oylari.keys()
        sizes = parti_oylari.values()
        plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140, colors=plt.cm.Paired.colors)
        plt.title("Partilere Göre Oy Dağılımı")

        # Adaylara göre oy grafiği
        plt.subplot(1, 2, 2)
        labels = aday_oylari.keys()
        sizes = aday_oylari.values()
        plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140, colors=plt.cm.Paired.colors)
        plt.title("Adaylara Göre Oy Dağılımı")

        plt.tight_layout()
        plt.show()

    @staticmethod
    def dogrula_oy(oy):
        #Verilen oyun geçerli bir formatta olup olmadığını kontrol eder."""
        if not isinstance(oy, dict):
            return False
        gerekli_alanlar = {"kimlik", "bolge", "parti", "aday"}
        return gerekli_alanlar.issubset(oy.keys())

    @classmethod
    def bos_oy_sayimi(cls, oylar):
        #Boş oyların sayısını hesaplar."""
        bos_oylar = [oy for oy in oylar if oy["parti"] == "" or oy["aday"] == ""]
        return len(bos_oylar)

    @classmethod
    def oy_dosyasi_yolu(cls):
        #Varsayılan bir oy dosyası yolu döndürür."""
        return "txt_dosyalar/oylar.txt"

    @staticmethod
    def oy_oranlarini_hesapla(oylar):
        #Oyların oranlarını döndürür."""
        toplam_oy = len(oylar)
        if toplam_oy == 0:
            return {}
        parti_oylari = Counter([oy["parti"] for oy in oylar])
        return {parti: oy / toplam_oy for parti, oy in parti_oylari.items()}

    def raporla(self):
        #Sonuçları ekrana yazdırır."""
        while True:
            oylar = self.oylari_oku()  # Oyları her seferinde güncelle

            self.console.print("\n[bold blue]=== Seçim Sonuçları Raporu ===[/bold blue]")
            self.console.print("1. Partilere Göre Oy Sayısı")
            self.console.print("2. Adaylara Göre Oy Sayısı")
            self.console.print("3. Bölgelere Göre Oy Sayısı")
            self.console.print("4. Sonuçlar Grafik Şekilde")
            self.console.print("5. Boş Oy Sayısı")
            self.console.print("6. Ana Menü")

            secim = input("Seçiminizi yapınız: ").strip()

            if secim == "1":
                self.console.print("\n[bold green]Partilere Göre Oy Sayısı:[/bold green]")
                genel_oy = self.genel_oy_sayisi(oylar)
                self.console.print(f"Genel Oy Sayısı: {genel_oy}")
                table = Table(title="Partilere Göre Oy Sayısı")
                table.add_column("Sıra", justify="right")
                table.add_column("Parti", justify="left")
                table.add_column("Oy Sayısı", justify="right")

                for i, (parti, oy) in enumerate(self.partilere_gore_oy_sayisi(oylar), start=1):
                    table.add_row(str(i), parti, str(oy))

                self.console.print(table)

            elif secim == "2":
                self.console.print("\n[bold green]Adaylara Göre Oy Sayısı:[/bold green]")
                genel_oy = self.genel_oy_sayisi(oylar)
                self.console.print(f"Genel Oy Sayısı: {genel_oy}")
                table = Table(title="Adaylara Göre Oy Sayısı")
                table.add_column("Sıra", justify="right")
                table.add_column("Aday", justify="left")
                table.add_column("Aday Partisi", justify="left")
                table.add_column("Oy Sayısı", justify="right")

                for i, (aday, parti, oy) in enumerate(self.adaylara_gore_oy_sayisi(oylar), start=1):
                    table.add_row(str(i), aday, parti, str(oy))

                self.console.print(table)

            elif secim == "3":
                self.console.print("\n[bold green]Bölgelere Göre Partilerin Aldığı Oylar:[/bold green]")
                genel_oy = self.genel_oy_sayisi(oylar)
                self.console.print(f"Genel Oy Sayısı: {genel_oy}")
                table = Table(title="Bölgelere Göre Partilerin Aldığı Oylar")
                table.add_column("Bölge", justify="left")
                table.add_column("Parti", justify="left")
                table.add_column("Oy Sayısı", justify="right")

                bolge_oylari = self.bolgelere_gore_parti_oylari(oylar)
                for bolge, parti_oylari in bolge_oylari.items():
                    for parti, oy in parti_oylari.items():
                        table.add_row(bolge, parti, str(oy))

                self.console.print(table)

            elif secim == "4":
                self.console.print("\n[bold green]Partilere ve Adaylara Göre Oy Dağılımı (Grafik):[/bold green]")
                self.parti_ve_aday_oy_grafik(oylar)

            elif secim == "5":
                self.console.print("\n[bold green]Boş Oy Sayısı:[/bold green]")
                bos_oy_sayisi = self.bos_oy_sayimi(oylar)
                self.console.print(f"Boş Oy Sayısı: {bos_oy_sayisi}")

            elif secim == "6":
                self.console.print("[bold yellow]Ana Menüye dönülüyor...[/bold yellow]")
                break

            else:
                self.console.print("[bold red]Geçersiz seçim! Lütfen tekrar deneyiniz.[/bold red]")
