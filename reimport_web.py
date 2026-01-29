"""Réimporter les données web dans ChromaDB"""
import json
import hashlib
from pathlib import Path
from core.rag import KnowledgeBase, Document

kb = KnowledgeBase()
kb.initialize()

web_dir = Path("data/knowledge/web")
added = 0

# Parcourir tous les fichiers JSON
for domain_dir in web_dir.iterdir():
    if domain_dir.is_dir() and domain_dir.name != "learned_web.json":
        print(f"[*] {domain_dir.name}...")
        
        for json_file in domain_dir.glob("*.json"):
            try:
                data = json.load(open(json_file))
                content = data.get("content", "")
                
                if len(content) < 50:
                    continue
                
                # Découper en chunks
                chunk_size = 1000
                overlap = 200
                
                for i in range(0, len(content), chunk_size - overlap):
                    chunk = content[i:i+chunk_size]
                    if len(chunk) < 50:
                        continue
                    
                    doc_id = hashlib.md5(f"{json_file}{i}".encode()).hexdigest()[:12]
                    doc = Document(
                        id=doc_id,
                        content=chunk,
                        metadata={
                            "source": data.get("url", str(json_file)),
                            "title": data.get("title", ""),
                            "type": "web"
                        }
                    )
                    kb.add_document(doc)
                    added += 1
                    
                    if added % 1000 == 0:
                        print(f"    {added} chunks ajoutés...")
                        
            except Exception as e:
                pass

print(f"\n✅ TOTAL: {added} chunks ajoutés à ChromaDB!")
