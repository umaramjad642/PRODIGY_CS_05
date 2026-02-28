# Network Packet Analyzer (Ethical) 📡🛡️

This project is a **PCAP-based Network Packet Analyzer** developed in Python as **Task-05** during a **Cyber Security Internship at Prodigy InfoTech**. 
The tool serves as a forensic utility to analyze captured network traffic from PCAP files, providing critical insights into IP communication and protocol distribution.



### ⚠️ Ethical Use Notice

This tool is designed strictly for **educational purposes and authorized security research**. 
* **No Live Sniffing:** This version specifically focuses on the forensic analysis of pre-captured files to ensure safe execution in any environment.
* **Privacy Respect:** Ensure you have the right to analyze the network traffic contained within the provided PCAP files.
* **Authorized Lab Use:** Best used in controlled lab environments for understanding network protocols and threat hunting.

### 2. ⚙️ How It Works

The analyzer utilizes the `Scapy` library to perform deep packet inspection (DPI) on offline capture files.

1.  **File Validation:** The script uses the `os` module to verify the existence of the user-provided file path.
2.  **Packet Parsing:** `rdpcap` is used to read the global header and packet data from the `.pcap` file.
3.  **Header Extraction:** The tool iterates through each packet, specifically targeting the **IP Layer** to extract source and destination addresses.
4.  **Protocol Identification:** It maps protocol numbers (e.g., TCP = 6, UDP = 17) to human-readable names.
5.  **Statistical Baseline:** The script calculates the percentage of each protocol, allowing for immediate traffic pattern analysis.



### 🛠️ Features

* **Interactive CLI:** Users can provide file paths in real-time without restarting the script.
* **Protocol Distribution:** Generates a statistical summary of TCP, UDP, and Other traffic.
* **Forensic Preview:** Displays a detailed breakdown of the first 15 packets for immediate verification.
* **Sanitized Input:** Handles path formatting (like quotes) automatically for a seamless user experience.

### 🚀 How to Run

#### Requirements
* Python 3.x
* `Scapy` library

#### 1. Install Dependencies:
```bash
pip install scapy
```

#### 2. Run the Script:
```bash
python network-packet-analyzer.py
```

#### 📝 Example Output (keylog.txt):
```bash
--- Analysis Report for: ipv4frags.pcap ---
Total Packets Captured: 3
--------------------------------------------------
[1] Other | 2.1.1.2 -> 2.1.1.1
[2] Other | 2.1.1.2 -> 2.1.1.1
[3] Other | 2.1.1.1 -> 2.1.1.2
--------------------------------------------------
Protocol Distribution Summary:
 - TCP: 0 packets (0.0%)
 - UDP: 0 packets (0.0%)
 - Other: 3 packets (100.0%)
```
