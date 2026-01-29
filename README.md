# 🔒 Pentest Agent

Agent IA autonome/semi-autonome pour tests d'intrusion sur environnements autorisés.

## ⚠️ Avertissement légal

Cet outil est **UNIQUEMENT** destiné à être utilisé sur des systèmes pour lesquels vous avez une autorisation explicite. L'utilisation non autorisée de cet outil est illégale.

## 🏗️ Architecture

```
pentest-agent/
├── config/
│   └── settings.py      # Configuration (whitelist, outils, modes)
├── core/
│   ├── llm.py           # Interface Ollama
│   ├── executor.py      # Exécution sécurisée des outils
│   ├── human_loop.py    # Validation humaine
│   └── agent.py         # Agent principal
├── data/
│   └── knowledge/       # Base de connaissances (Phase 2)
├── logs/                # Logs des sessions
├── main.py              # Point d'entrée
└── requirements.txt
```

## 🚀 Installation

### Prérequis

1. **Python 3.10+**
2. **Ollama** installé et en cours d'exécution
3. **Outils de pentesting** (nmap, nikto, sqlmap, etc.)

### Setup

```bash
# Cloner/copier le projet
cd pentest-agent

# Créer environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Installer dépendances
pip install -r requirements.txt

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

## 🎮 Utilisation

### Mode interactif

```bash
# Mode semi-autonome (recommandé pour débuter)
python main.py 192.168.56.101 --mode semi_auto

# Mode manuel (validation à chaque étape)
python main.py 192.168.56.101 --mode manual

# Mode autonome (garde-fous uniquement)
python main.py 192.168.56.101 --mode autonomous
```

### Commandes interactives

| Commande | Description |
|----------|-------------|
| `auto` | L'agent choisit la prochaine action |
| `status` | Affiche le résumé de session |
| `findings` | Liste les découvertes |
| `quit` | Termine la session |

### Exemples d'instructions

```
🎯 Instruction: scan les ports ouverts
🎯 Instruction: énumère les services web sur le port 80
🎯 Instruction: teste les injections SQL sur /login.php
🎯 Instruction: cherche les répertoires cachés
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
- [ ] **Phase 2**: Système RAG avec ChromaDB
- [ ] **Phase 3**: Intégration outils avancés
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
