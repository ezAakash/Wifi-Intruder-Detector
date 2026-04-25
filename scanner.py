from scapy.all import ARP, Ether, srp

arp = ARP(pdst="192.168.31.0/24")
ether = Ether(dst="ff:ff:ff:ff:ff:ff")


packet = ether / arp



result = srp(packet, timeout=2, verbose=1)
answered, unanswered = result

for sent, received in answered:
    print(received.psrc, received.hwsrc)

