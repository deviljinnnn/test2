# 🔒 Pentest Agent

Agent IA autonome/semi-autonome pour tests d'intrusion sur environnements autorisés.

## ⚠️ Avertissement légal

Cet outil est **UNIQUEMENT** destiné à être utilisé sur des systèmes pour lesquels vous avez une autorisation explicite. L'utilisation non autorisée de cet outil est illégale.

## 🏗️ Architecture

```
pentest-agent/
├── config/
│   └── settings.py          # Configuration (whitelist, outils, modes)
├── core/
│   ├── llm.py               # Interface Ollama
│   ├── executor.py          # Exécution sécurisée des outils
│   ├── human_loop.py        # Validation humaine
│   ├── agent.py             # Agent v1 (sans RAG)
│   ├── agent_v2.py          # Agent v2 (avec RAG)
│   ├── rag.py               # Système RAG avec ChromaDB
│   └── knowledge_ingester.py # Ingestion des connaissances
├── data/
│   ├── knowledge/           # Fichiers markdown personnalisés
│   └── chroma_db/           # Base vectorielle persistante
├── logs/                    # Logs des sessions
├── main.py                  # Point d'entrée
├── knowledge_cli.py         # CLI gestion base de connaissances
└── requirements.txt
```

## 🚀 Installation

### Prérequis

1. **Python 3.10+**
2. **Ollama** installé et en cours d'exécution
3. **Outils de pentesting** (nmap, nikto, sqlmap, etc.)

### Setup

```bash
# Aller dans le dossier du projet
cd pentest-agent

# Créer environnement virtuel (OBLIGATOIRE sur Kali)
python3 -m venv venv
source venv/bin/activate

# Installation minimale
pip install httpx

# Installation complète (avec RAG)
pip install httpx chromadb

# Vérifier Ollama
ollama list
# Si pas de modèle: ollama pull llama3.1:8b
```

### Configuration des cibles (IMPORTANT)

Éditer `config/settings.py` pour ajouter vos cibles autorisées :

```python
TargetConfig(
    name="Ma-VM-Test",
    ip="192.168.1.100",
    ports=[],  # Vide = tous les ports
    allowed=True,
    notes="VM de test locale"
),
```

## 📚 Système RAG (Base de connaissances)

Le RAG enrichit l'agent avec des connaissances sur les techniques de pentesting.

### Initialiser la base

```bash
# Initialiser avec les connaissances intégrées
python knowledge_cli.py init

# Vérifier
python knowledge_cli.py stats

# Rechercher
python knowledge_cli.py search "sql injection"

# Ajouter vos propres notes
python knowledge_cli.py add ./mes_notes -c technique

# Tester le système
python knowledge_cli.py test
```

### Connaissances incluses

- Nmap, Gobuster, SQLMap, Hydra
- SQL Injection, XSS, LFI/RFI, Command Injection
- IDOR, SSRF, Authentication bypass
- Privilege escalation Linux/Windows

## 🎮 Utilisation

### Mode interactif

```bash
# Agent v2 avec RAG (recommandé)
python main.py 192.168.56.101 --mode semi_auto

# Sans RAG
python main.py 192.168.56.101 --no-rag

# Agent v1 (legacy)
python main.py 192.168.56.101 --v1

# Mode manuel
python main.py 192.168.56.101 --mode manual
```

### Commandes interactives

| Commande | Description |
|----------|-------------|
| `auto` | L'agent choisit la prochaine action |
| `status` | Affiche le résumé de session |
| `findings` | Liste les découvertes |
| `kb <question>` | Interroge la base de connaissances |
| `quit` | Termine la session |

### Exemples d'instructions

```
🎯 > scan les ports ouverts
🎯 > énumère les services web sur le port 80
🎯 > kb comment exploiter une sqli union based
🎯 > teste les injections SQL sur /login.php
🎯 > cherche les répertoires cachés
```

## 🛡️ Modes d'autonomie

| Mode | Comportement |
|------|--------------|
| `manual` | Validation humaine pour CHAQUE action |
| `semi_auto` | Validation pour actions HIGH/CRITICAL uniquement |
| `autonomous` | Exécution libre, validation CRITICAL seulement |

## 🔧 Outils supportés

| Outil | Risque | Description |
|-------|--------|-------------|
| nmap | LOW | Scan de ports |
| whatweb | LOW | Fingerprinting web |
| gobuster | LOW | Énumération répertoires |
| nikto | MEDIUM | Scanner vulnérabilités web |
| sqlmap | HIGH | Injection SQL |
| hydra | HIGH | Brute force |

## 📊 Logs et rapports

Les sessions sont loggées dans `logs/agent.log` avec :
- Timestamp de chaque action
- Commandes exécutées
- Résultats et findings
- Décisions utilisateur

## 🔜 Roadmap

- [x] **Phase 1**: Architecture de base + LLM
- [x] **Phase 2**: Système RAG avec ChromaDB
- [ ] **Phase 3**: Intégration outils avancés (Burp, Metasploit)
- [ ] **Phase 4**: Boucle agent autonome améliorée
- [ ] **Phase 5**: Interface web + reporting

## 🤝 Contribution

1. Fork le projet
2. Créer une branche (`git checkout -b feature/amélioration`)
3. Commit (`git commit -m 'Ajout feature'`)
4. Push (`git push origin feature/amélioration`)
5. Ouvrir une Pull Request

## 📝 License

MIT - Usage éducatif et tests autorisés uniquement.
