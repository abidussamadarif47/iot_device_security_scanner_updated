import requests
import socket
from scapy.all import ARP, Ether, srp

def scan_subnet(subnet):
    live_hosts = []
    try:
        for i in range(1, 5):  # Simple simulation of scanning
            ip = f"{subnet[:-1]}{i}"
            try:
                socket.gethostbyaddr(ip)
                live_hosts.append({"ip": ip, "status": "Active"})
            except socket.herror:
                continue
    except Exception as e:
        live_hosts.append({"error": str(e)})
    return live_hosts

def get_devices(network="192.168.0.0/24"):
    devices = []
    arp = ARP(pdst=network)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")
    packet = ether/arp
    result = srp(packet, timeout=3, verbose=0)[0]

    for sent, received in result:
        devices.append({"ip": received.psrc, "mac": received.hwsrc})
    return devices
