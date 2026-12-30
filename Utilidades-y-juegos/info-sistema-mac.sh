#!/bin/bash
# GNB Tecnologia - Info del sistema Mac/Linux
echo "=== Sistema ==="; uname -a
echo "=== Disco ==="; df -h
echo "=== Red ==="; ifconfig 2>/dev/null || ip a
echo "=== Puertos ==="; lsof -i -P -n 2>/dev/null | grep LISTEN || ss -tulpn
