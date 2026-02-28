from scapy.all import sniff, IP, TCP, UDP, ICMP

# Function to process each captured packet
def packet_callback(packet):

    if IP in packet:
        print("\n--- Packet Captured ---")

        # Source and Destination IP
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)

        # Protocol detection
        if TCP in packet:
            print("Protocol: TCP")

        elif UDP in packet:
            print("Protocol: UDP")

        elif ICMP in packet:
            print("Protocol: ICMP")

        # Payload (data inside packet)
        if packet.payload:
            print("Payload:", bytes(packet.payload))


# Start sniffing
print("Sniffing started...")
sniff(prn=packet_callback, count=10)