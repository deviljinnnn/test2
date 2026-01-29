"""Apprendre HackTricks depuis le repo local"""
from pathlib import Path
from core.rag import KnowledgeBase, Document
import hashlib

kb = KnowledgeBase()
kb.initialize()

hacktricks_dir = Path("data/hacktricks")
md_files = list(hacktricks_dir.rglob("*.md"))

print(f"[*] {len(md_files)} fichiers markdown trouvés")

added = 0
for i, f in enumerate(md_files, 1):
    try:
        content = f.read_text(errors='ignore')
        if len(content) < 100:
            continue
        
        # Découper en chunks
        for j in range(0, len(content), 800):
            chunk = content[j:j+1000]
            if len(chunk) < 50:
                continue
            
            doc_id = hashlib.md5(f"{f}{j}".encode()).hexdigest()[:12]
            doc = Document(
                id=doc_id,
                content=chunk,
                metadata={
                    "source": str(f),
                    "category": "pentest",
                    "type": "hacktricks"
                }
            )
            kb.add_document(doc)
            added += 1
        
        if i % 100 == 0:
            print(f"[+] {i}/{len(md_files)} fichiers - {added} chunks")
            
    except Exception as e:
        pass

print(f"\n✅ TOTAL: {added} chunks HackTricks ajoutés!")
