import socket
import json
import re
from datetime import datetime

ip = "192.168.56.101"
baslangic = 3
bitis = baslangic + 99
bulgular = []
ilk_zaman = datetime.now()

print("BANNER GRABBING TOOL")
print("Hedef IP:", ip)

for port in range(baslangic, bitis + 1):
    try:
        baglanti = socket.create_connection((ip, port), timeout=0.5)
    except OSError:
        continue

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

    surum = "Bilinmiyor"
    bulunan = re.search(r"[A-Za-z]+[ _/]\d+\.[\w.]+", banner)

    if bulunan:
        surum = bulunan.group()

    if surum == "vsFTPd 2.3.4":
        severity = "Critical"
        oneri = "Servisi kapat, guncel surumu kur"
    elif port == 23:
        severity = "High"
        oneri = "Telnet yerine SSH kullan"
    elif surum != "Bilinmiyor":
        severity = "Medium"
        oneri = "Surumu gizle, guncel olup olmadigini kontrol et"
    else:
        severity = "Low"
        oneri = "Gerekli degilse kapat"

    print(port, "| acik |", banner, "|", surum, "|", severity, "|", oneri)

    bulgular.append({
        "port": port,
        "durum": "acik",
        "banner": banner,
        "surum": surum,
        "severity": severity,
        "öneri": oneri
    })

with open("rapor.json", "w") as dosya:
    json.dump(bulgular, dosya, indent=4, ensure_ascii=False)

print("Sure:", datetime.now() - ilk_zaman)
print("JSON raporu olusturuldu.")
