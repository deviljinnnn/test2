from core.web_learner import get_web_learner
import time

PLATFORMS = [
    {"url": "https://tryhackme.com/resources", "cat": "learning", "name": "TryHackMe"},
    {"url": "https://www.hackthebox.com/blog", "cat": "learning", "name": "HackTheBox"},
    {"url": "https://pentesterlab.com/exercises", "cat": "web", "name": "PentesterLab"},
    {"url": "https://portswigger.net/web-security", "cat": "web", "name": "PortSwigger"},
    {"url": "https://picoctf.org/resources", "cat": "ctf", "name": "PicoCTF"},
    {"url": "https://overthewire.org/wargames/", "cat": "wargames", "name": "OverTheWire"},
    {"url": "https://underthewire.tech/wargames", "cat": "wargames", "name": "UnderTheWire"},
    {"url": "https://www.vulnhub.com/", "cat": "vms", "name": "VulnHub"},
    {"url": "https://www.hackthissite.org/", "cat": "challenges", "name": "HackThisSite"},
    {"url": "https://www.root-me.org/", "cat": "challenges", "name": "Root-Me"},
    {"url": "https://ringzer0ctf.com/challenges", "cat": "ctf", "name": "Ringzer0"},
    {"url": "https://cryptohack.org/", "cat": "crypto", "name": "CryptoHack"},
    {"url": "https://pwn.college/", "cat": "pwn", "name": "pwn.college"},
    {"url": "https://exploit.education/", "cat": "exploitation", "name": "Exploit Education"},
    {"url": "https://github.com/digininja/DVWA", "cat": "vulnerable", "name": "DVWA"},
    {"url": "https://owasp.org/www-project-juice-shop/", "cat": "vulnerable", "name": "Juice Shop"},
    {"url": "https://owasp.org/www-project-webgoat/", "cat": "vulnerable", "name": "WebGoat"},
    {"url": "https://docs.rapid7.com/metasploit/metasploitable-2/", "cat": "vulnerable", "name": "Metasploitable"},
    {"url": "https://www.offensive-security.com/documentation/", "cat": "cert", "name": "OffSec"},
    {"url": "https://academy.hackthebox.com/catalogue", "cat": "learning", "name": "HTB Academy"},
    {"url": "https://tcm-sec.com/", "cat": "learning", "name": "TCM Security"},
    {"url": "https://ine.com/blog", "cat": "cert", "name": "INE"},
    {"url": "https://www.sans.org/blog/", "cat": "cert", "name": "SANS"},
    {"url": "https://www.cybrary.it/blog/", "cat": "learning", "name": "Cybrary"},
    {"url": "https://www.immersivelabs.com/resources/", "cat": "learning", "name": "Immersive Labs"},
    {"url": "https://www.rangeforce.com/resources", "cat": "learning", "name": "RangeForce"},
    {"url": "https://avatao.com/blog/", "cat": "secure-coding", "name": "Avatao"},
    {"url": "https://application.security/", "cat": "appsec", "name": "Kontra"},
    {"url": "https://ctftime.org/", "cat": "ctf", "name": "CTFtime"},
    {"url": "https://ctf.hacker101.com/", "cat": "ctf", "name": "Hacker101 CTF"},
    {"url": "https://capturetheflag.withgoogle.com/", "cat": "ctf", "name": "Google CTF"},
    {"url": "https://ctf.nahamcon.com/", "cat": "ctf", "name": "NahamCon CTF"},
    {"url": "https://docs.hackerone.com/", "cat": "bugbounty", "name": "HackerOne"},
    {"url": "https://www.bugcrowd.com/resources/", "cat": "bugbounty", "name": "Bugcrowd"},
    {"url": "https://blog.intigriti.com/", "cat": "bugbounty", "name": "Intigriti"},
    {"url": "https://blog.yeswehack.com/", "cat": "bugbounty", "name": "YesWeHack"},
    {"url": "https://www.synack.com/resources/", "cat": "bugbounty", "name": "Synack"},
]

def main():
    learner = get_web_learner()
    print(f"Apprentissage de {len(PLATFORMS)} plateformes...")
    
    for i, p in enumerate(PLATFORMS, 1):
        print(f"\n[{i}/{len(PLATFORMS)}] {p['name']}")
        try:
            learner.crawler.visited = set()
            result = learner.learn_url(p["url"], category=p["cat"], max_pages=5000)
            print(f"  -> {result.get('pages', 0)} pages")
        except Exception as e:
            print(f"  -> Erreur: {e}")
        time.sleep(2)
    
    print("\nTermine!")

if __name__ == "__main__":
    main()
