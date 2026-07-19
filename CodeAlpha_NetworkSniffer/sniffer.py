from scapy.all import sniff, IP, TCP, UDP, ICMP, Raw

def packet_callback(packet):

    if packet.haslayer(IP):

        print("="*60)

        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)

        if packet.haslayer(TCP):
            print("Protocol: TCP")

        elif packet.haslayer(UDP):
            print("Protocol: UDP")

        elif packet.haslayer(ICMP):
            print("Protocol: ICMP")

        else:
            print("Protocol: Other")

        print("Packet Size:", len(packet), "bytes")

        if packet.haslayer(Raw):
            print("Payload:")
            print(packet[Raw].load)

print("Starting Network Sniffer...")
sniff(prn=packet_callback, store=False)
