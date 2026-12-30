# Nmap — comandos esenciales

```bash
nmap -sV objetivo          # versiones de servicios
nmap -sC -sV objetivo      # scripts por defecto + versiones
nmap -p- objetivo          # todos los puertos
nmap -A objetivo           # agresivo: SO, versiones, scripts
nmap -sn 192.168.1.0/24    # descubrir hosts en red local
```

Solo en redes propias o con autorización escrita. GNB Tecnología.
