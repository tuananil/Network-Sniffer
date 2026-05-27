
from scapy.all import sniff

def paketi_analiz_et(paket):
   
    if paket.haslayer("IP"):
        kaynak_ip = paket["IP"].src    
        hedef_ip = paket["IP"].dst     
        protokol = "Diğer"
        if paket.haslayer("TCP"):
            protokol = "TCP"
        elif paket.haslayer("UDP"):
            protokol = "UDP"
        elif paket.haslayer("ICMP"):
            protokol = "ICMP (Ping)"

        print(f"🌐 [Paket Yakalandı] Protokol: {protokol} | Kaynak: {kaynak_ip} -> Hedef: {hedef_ip}")


print("🚀 Ağ trafiği dinleniyor... Durdurmak için terminalde Ctrl+C yapabilirsin.\n")

sniff(prn=paketi_analiz_et, store=0)