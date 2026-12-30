#!/usr/bin/env python3
# GNB Tecnologia - Escaner de red local (solo tu red)
import socket, concurrent.futures, ipaddress, sys
red = sys.argv[1] if len(sys.argv) > 1 else "192.168.1.0/24"
def vivo(ip):
    s = socket.socket(); s.settimeout(0.3)
    try:
        s.connect((str(ip), 80)); return str(ip)
    except Exception:
        return None
    finally:
        s.close()
with concurrent.futures.ThreadPoolExecutor(50) as ex:
    for r in ex.map(vivo, ipaddress.ip_network(red).hosts()):
        if r: print("Activo:", r)
