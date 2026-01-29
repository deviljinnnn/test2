from core.web_learner import get_web_learner
import time

FORMATIONS = [
    {"url": "https://portswigger.net/web-security", "cat": "web", "name": "PortSwigger"},
    {"url": "https://overthewire.org/wargames/", "cat": "wargames", "name": "OverTheWire"},
    {"url": "https://cryptohack.org/", "cat": "crypto", "name": "CryptoHack"},
    {"url": "https://pwn.college/", "cat": "pwn", "name": "pwn.college"},
    {"url": "https://exploit.education/", "cat": "exploitation", "name": "Exploit Education"},
    {"url": "https://www.root-me.org/", "cat": "challenges", "name": "Root-Me"},
    {"url": "https://ringzer0ctf.com/", "cat": "ctf", "name": "Ringzer0"},
    {"url": "https://www.vulnhub.com/", "cat": "vms", "name": "VulnHub"},
    {"url": "https://www.cybrary.it/", "cat": "learning", "name": "Cybrary"},
    {"url": "https://www.professormesser.com/", "cat": "cert", "name": "Professor Messer"},
    {"url": "https://letsdefend.io/", "cat": "blueteam", "name": "LetsDefend"},
    {"url": "https://cyberdefenders.org/", "cat": "dfir", "name": "CyberDefenders"},
    {"url": "https://www.hacker101.com/", "cat": "bugbounty", "name": "Hacker101"},
    {"url": "https://www.offsec.com/courses-and-certifications/", "cat": "cert", "name": "OffSec"},
    {"url": "https://security.ine.com/certifications/", "cat": "cert", "name": "INE"},
    {"url": "https://certifications.tcm-sec.com/", "cat": "cert", "name": "TCM Security"},
    {"url": "https://www.alteredsecurity.com/", "cat": "cert", "name": "Altered Security"},
    {"url": "https://training.zeropointsecurity.co.uk/", "cat": "cert", "name": "Zero-Point"},
    {"url": "https://www.securityblue.team/", "cat": "cert", "name": "Security Blue Team"},
    {"url": "https://book.hacktricks.xyz/", "cat": "pentest", "name": "HackTricks"},
    {"url": "https://www.thehacker.recipes/", "cat": "pentest", "name": "Hacker Recipes"},
    {"url": "https://www.ired.team/", "cat": "redteam", "name": "ired.team"},
    {"url": "https://gtfobins.github.io/", "cat": "privesc", "name": "GTFOBins"},
    {"url": "https://lolbas-project.github.io/", "cat": "privesc", "name": "LOLBAS"},
    {"url": "https://wadcoms.github.io/", "cat": "ad", "name": "WADComs"},
    {"url": "https://attack.mitre.org/", "cat": "framework", "name": "MITRE ATT&CK"},
    {"url": "https://pentestmonkey.net/", "cat": "cheatsheet", "name": "PentestMonkey"},
    {"url": "https://cheatsheetseries.owasp.org/", "cat": "cheatsheet", "name": "OWASP Cheatsheets"},
    {"url": "https://docs.rapid7.com/metasploit/", "cat": "exploitation", "name": "Metasploit"},
    {"url": "https://portswigger.net/burp/documentation", "cat": "scanner", "name": "Burp Suite"},
    {"url": "https://www.zaproxy.org/docs/", "cat": "scanner", "name": "OWASP ZAP"},
    {"url": "https://docs.projectdiscovery.io/", "cat": "recon", "name": "ProjectDiscovery"},
    {"url": "https://nmap.org/book/", "cat": "recon", "name": "Nmap"},
    {"url": "https://hashcat.net/wiki/", "cat": "cracking", "name": "Hashcat"},
    {"url": "https://bloodhound.readthedocs.io/", "cat": "ad", "name": "BloodHound"},
    {"url": "https://mpgn.gitbook.io/crackmapexec/", "cat": "ad", "name": "CrackMapExec"},
    {"url": "https://sliver.sh/docs/", "cat": "c2", "name": "Sliver"},
    {"url": "https://frida.re/docs/", "cat": "mobile", "name": "Frida"},
    {"url": "https://docs.prowler.cloud/", "cat": "cloud", "name": "Prowler"},
    {"url": "https://hackingthe.cloud/", "cat": "cloud", "name": "Hacking The Cloud"},
    {"url": "https://docs.invicti.com/", "cat": "scanner", "name": "Invicti"},
    {"url": "https://www.acunetix.com/support/", "cat": "scanner", "name": "Acunetix"},
    {"url": "https://owasp.org/www-project-juice-shop/", "cat": "vulnerable", "name": "Juice Shop"},
    {"url": "https://docs.hackerone.com/", "cat": "bugbounty", "name": "HackerOne"},
    {"url": "https://www.kali.org/docs/", "cat": "tools", "name": "Kali Linux"},
]

def main():
    learner = get_web_learner()
    print(f"Total: {len(FORMATIONS)} sources")
    
    for i, f in enumerate(FORMATIONS, 1):
        print(f"\n[{i}/{len(FORMATIONS)}] {f['name']}")
        try:
            learner.crawler.visited = set()
            result = learner.learn_url(f["url"], category=f["cat"], max_pages=5000)
            print(f"  -> {result.get('pages', 0)} pages, {result.get('chunks', 0)} chunks")
        except Exception as e:
            print(f"  -> Erreur: {e}")
        time.sleep(2)
    
    print("\nTermine!")

if __name__ == "__main__":
    main()
