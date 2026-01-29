#!/usr/bin/env python3
"""
CLI pour gérer la base de connaissances RAG
Usage: python knowledge_cli.py [command] [options]
"""
import sys
import argparse
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def cmd_init(args):
    """Initialise la base de connaissances"""
    from core.knowledge_ingester import setup_knowledge_base
    
    print("🔄 Initialisation de la base de connaissances...")
    kb = setup_knowledge_base()
    
    if kb:
        stats = kb.get_stats()
        print(f"\n✅ Base initialisée avec succès!")
        print(f"   Documents: {stats['total_documents']}")
        print(f"   Catégories: {stats.get('by_category', {})}")
    else:
        print("\n❌ Échec de l'initialisation")
        print("   Vérifiez que chromadb est installé:")
        print("   pip install chromadb")
        sys.exit(1)


def cmd_search(args):
    """Recherche dans la base"""
    from core.rag import KnowledgeBase
    
    kb = KnowledgeBase()
    if not kb.initialize():
        print("❌ Base non initialisée. Lancez d'abord: python knowledge_cli.py init")
        sys.exit(1)
    
    query = " ".join(args.query)
    print(f"\n🔍 Recherche: '{query}'")
    print("-" * 50)
    
    results = kb.search(
        query,
        n_results=args.limit,
        category=args.category
    )
    
    if not results:
        print("Aucun résultat trouvé.")
        return
    
    for i, result in enumerate(results, 1):
        doc = result.document
        print(f"\n[{i}] Score: {result.score:.3f}")
        print(f"    Source: {doc.source} | Catégorie: {doc.category}")
        
        # Afficher un extrait
        content = doc.content[:300].replace('\n', ' ')
        print(f"    {content}...")


def cmd_stats(args):
    """Affiche les statistiques"""
    from core.rag import KnowledgeBase
    
    kb = KnowledgeBase()
    if not kb.initialize():
        print("❌ Base non initialisée.")
        sys.exit(1)
    
    stats = kb.get_stats()
    
    print("\n📊 Statistiques de la base de connaissances")
    print("=" * 50)
    print(f"Total documents: {stats.get('total_documents', 0)}")
    print(f"Stockage: {stats.get('storage_path', 'N/A')}")
    
    if stats.get('by_category'):
        print("\nPar catégorie:")
        for cat, count in stats['by_category'].items():
            print(f"  - {cat}: {count}")
    
    if stats.get('by_source'):
        print("\nPar source:")
        for src, count in stats['by_source'].items():
            print(f"  - {src}: {count}")


def cmd_add(args):
    """Ajoute un fichier ou répertoire"""
    from core.rag import KnowledgeBase
    from core.knowledge_ingester import KnowledgeIngester, MarkdownFileSource
    
    kb = KnowledgeBase()
    if not kb.initialize():
        print("❌ Base non initialisée.")
        sys.exit(1)
    
    path = Path(args.path)
    if not path.exists():
        print(f"❌ Chemin non trouvé: {path}")
        sys.exit(1)
    
    ingester = KnowledgeIngester(kb)
    
    if path.is_dir():
        ingester.add_markdown_directory(path, args.source or path.name, args.category)
    else:
        # Fichier unique
        from core.knowledge_ingester import DocumentChunker
        from core.rag import Document
        
        content = path.read_text(encoding='utf-8')
        chunker = DocumentChunker()
        chunks = chunker.chunk_text(content, {"filename": path.name})
        
        count = 0
        for i, chunk in enumerate(chunks):
            doc = Document(
                id=f"custom_{path.stem}_{i}",
                content=chunk["content"],
                metadata=chunk["metadata"],
                source=args.source or "custom",
                category=args.category
            )
            if kb.add_document(doc):
                count += 1
        
        print(f"✅ {count} chunks ajoutés depuis {path.name}")
        return
    
    results = ingester.ingest_all()
    total = sum(results.values())
    print(f"\n✅ {total} documents ajoutés")


def cmd_clear(args):
    """Vide la base"""
    from core.rag import KnowledgeBase
    
    if not args.force:
        confirm = input("⚠️  Êtes-vous sûr de vouloir vider la base? [y/N]: ")
        if confirm.lower() not in ['y', 'yes']:
            print("Annulé.")
            return
    
    kb = KnowledgeBase()
    if not kb.initialize():
        print("❌ Base non initialisée.")
        sys.exit(1)
    
    if kb.clear():
        print("✅ Base vidée avec succès")
    else:
        print("❌ Erreur lors du vidage")


def cmd_test(args):
    """Test le système RAG complet"""
    from core.rag import KnowledgeBase, RAGRetriever
    
    print("🧪 Test du système RAG")
    print("=" * 50)
    
    # 1. Initialiser
    print("\n1. Initialisation...")
    kb = KnowledgeBase()
    if not kb.initialize():
        print("   ❌ Échec")
        return
    print(f"   ✅ OK - {kb.get_stats()['total_documents']} documents")
    
    # 2. Test recherche basique
    print("\n2. Test recherche 'nmap scan'...")
    results = kb.search("nmap scan ports", n_results=2)
    if results:
        print(f"   ✅ {len(results)} résultats trouvés")
        print(f"   Premier résultat (score {results[0].score:.3f}): {results[0].document.content[:100]}...")
    else:
        print("   ⚠️ Aucun résultat - base peut-être vide")
    
    # 3. Test retriever
    print("\n3. Test RAGRetriever...")
    retriever = RAGRetriever(kb)
    context = retriever.get_context_for_action("scan", "nmap", "192.168.1.1")
    if context:
        print(f"   ✅ Contexte généré ({len(context)} chars)")
    else:
        print("   ⚠️ Pas de contexte généré")
    
    # 4. Test enrichissement de prompt
    print("\n4. Test enrichissement de prompt...")
    base_prompt = "Comment scanner les ports?"
    enriched = retriever.enrich_prompt(base_prompt, tool="nmap")
    if len(enriched) > len(base_prompt):
        print(f"   ✅ Prompt enrichi ({len(base_prompt)} → {len(enriched)} chars)")
    else:
        print("   ⚠️ Prompt non enrichi")
    
    print("\n" + "=" * 50)
    print("✅ Tests terminés")


def main():
    parser = argparse.ArgumentParser(
        description="Gestion de la base de connaissances RAG",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples:
  python knowledge_cli.py init              # Initialiser avec les connaissances de base
  python knowledge_cli.py search sqli       # Rechercher 'sqli'
  python knowledge_cli.py stats             # Voir les statistiques
  python knowledge_cli.py add ./notes -c technique  # Ajouter un répertoire
  python knowledge_cli.py test              # Tester le système
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commandes disponibles')
    
    # init
    init_parser = subparsers.add_parser('init', help='Initialiser la base')
    init_parser.set_defaults(func=cmd_init)
    
    # search
    search_parser = subparsers.add_parser('search', help='Rechercher')
    search_parser.add_argument('query', nargs='+', help='Termes de recherche')
    search_parser.add_argument('-n', '--limit', type=int, default=5, help='Nombre de résultats')
    search_parser.add_argument('-c', '--category', help='Filtrer par catégorie')
    search_parser.set_defaults(func=cmd_search)
    
    # stats
    stats_parser = subparsers.add_parser('stats', help='Statistiques')
    stats_parser.set_defaults(func=cmd_stats)
    
    # add
    add_parser = subparsers.add_parser('add', help='Ajouter des documents')
    add_parser.add_argument('path', help='Chemin du fichier ou répertoire')
    add_parser.add_argument('-s', '--source', help='Nom de la source')
    add_parser.add_argument('-c', '--category', default='custom', help='Catégorie')
    add_parser.set_defaults(func=cmd_add)
    
    # clear
    clear_parser = subparsers.add_parser('clear', help='Vider la base')
    clear_parser.add_argument('-f', '--force', action='store_true', help='Sans confirmation')
    clear_parser.set_defaults(func=cmd_clear)
    
    # test
    test_parser = subparsers.add_parser('test', help='Tester le système')
    test_parser.set_defaults(func=cmd_test)
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    args.func(args)


if __name__ == "__main__":
    main()
