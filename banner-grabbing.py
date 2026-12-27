import socket
import re

ip = "192.168.56.101"
baslangic = 3
bitis = 102

print("BANNER GRABBING TOOL")
print("Hedef IP:", ip)

for port in range(baslangic, bitis + 1):
    try:
        baglanti = socket.create_connection((ip, port), timeout=0.5)
        baglanti.settimeout(2)

        cevap = ""
        for istek in [b"", b"HEAD / HTTP/1.0\r\n\r\n"]:
            if cevap == "":
                try:
                    baglanti.sendall(istek)
                    cevap = baglanti.recv(4096).decode(errors="ignore").strip()
                except OSError:
                    cevap = ""

        baglanti.close()

        banner = cevap.split("\n")[0].strip()

        for satir in cevap.split("\n"):
            if satir.startswith("Server:"):
                banner = satir.strip()

        if banner == "" or not banner.isprintable():
            banner = "Banner yok"

        bulunan = re.search(r"[A-Za-z]+[ _/]\d+\.[\w.]+", banner)
        surum = bulunan.group() if bulunan else "Bilinmiyor"

        print(port, "|", banner, "|", surum)

    except OSError:
        continue

print("Tarama tamamlandi.")
