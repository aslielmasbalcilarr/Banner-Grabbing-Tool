import socket

ip = "192.168.56.101"
baslangic = 3
bitis = 102

print("PORT TARAMA ARACI")
print("Hedef IP:", ip)

for port in range(baslangic, bitis + 1):
    try:
        baglanti = socket.create_connection((ip, port), timeout=0.5)
        print(port, "| Açık")
        baglanti.close()
    except OSError:
        continue

print("Tarama tamamlandı.")
