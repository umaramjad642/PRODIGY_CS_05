import os
from scapy.all import rdpcap, IP, TCP, UDP

def analyze_pcap(file_path):
    if not os.path.exists(file_path):
        print(f"[!] Error: The file '{file_path}' does not exist.")
        return

    try:
        packets = rdpcap(file_path)
        print(f"\n--- Analysis Report for: {os.path.basename(file_path)} ---")
        print(f"Total Packets Captured: {len(packets)}")
        print("-" * 50)

        stats = {"TCP": 0, "UDP": 0, "Other": 0}

        for i, packet in enumerate(packets):
            if IP in packet:
                src = packet[IP].src
                dst = packet[IP].dst
                proto_num = packet[IP].proto
                
                if proto_num == 6:
                    proto = "TCP"
                    stats["TCP"] += 1
                elif proto_num == 17:
                    proto = "UDP"
                    stats["UDP"] += 1
                else:
                    proto = "Other"
                    stats["Other"] += 1

                if i < 15:
                    print(f"[{i+1}] {proto:5} | {src} -> {dst}")

        print("-" * 50)
        print("Protocol Distribution Summary:")
        for p, count in stats.items():
            print(f" - {p}: {count} packets ({(count/len(packets))*100:.1f}%)")

    except Exception as e:
        print(f"[!] An error occurred during analysis: {e}")

print("--- Prodigy Tech: Network Forensic Analyzer (Task 05) ---")

while True:
    user_input = input("\nEnter the path to your .pcap file (or 'Q' to quit): ").strip()
    
    user_input = user_input.replace('"', '').replace("'", "")

    if user_input.lower() == 'q':
        print("Exiting Analyzer... Stay secure!")
        break
    
    analyze_pcap(user_input)