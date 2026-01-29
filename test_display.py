#!/usr/bin/env python3
from core.finding_display import FindingDisplay, show_vuln

target = "lamaisonshoplingerie.com"

print("\n" + "="*60)
print("  TEST AFFICHAGE VULNÉRABILITÉS AVEC URLs")
print("="*60)

# Vulnérabilités trouvées
show_vuln("high", "Slowloris DoS Attack", target, port=8080, tool="nmap", cve="CVE-2007-6750")
show_vuln("medium", "jQuery 1.11.0 Outdated - XSS", target, port=443, path="/js/jquery/jquery-1.11.0.min.js", tool="manual", cve="CVE-2020-11022")
show_vuln("low", "Directory Found: yshop", target, port=80, path="/yshop/", tool="ffuf")
show_vuln("low", "Directory Found: zeus", target, port=80, path="/zeus/", tool="ffuf")
show_vuln("info", "Port 22 open - SSH OpenSSH 9.2p1", target, port=22, tool="nmap")
show_vuln("info", "Port 21 open - FTP Pure-FTPd", target, port=21, tool="nmap")

print("\n")
