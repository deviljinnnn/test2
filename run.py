#!/usr/bin/env python3
"""
Pentest Agent V4 Ultra - Lanceur principal avec toutes les fonctionnalités
"""
import sys
import argparse
import json
from pathlib import Path

def main():
    parser = argparse.ArgumentParser(description="Pentest Agent V4 Ultra")

    subparsers = parser.add_subparsers(dest="mode", help="Mode de lancement")

    # === WEB ===
    web_parser = subparsers.add_parser("web", help="Interface web")
    web_parser.add_argument("-p", "--port", type=int, default=5000, help="Port")

    # === SCAN V4 ===
    v4_parser = subparsers.add_parser("v4", help="Agent V4 Ultra")
    v4_parser.add_argument("-t", "--target", required=True, help="Cible")
    v4_parser.add_argument("-s", "--strategy", choices=["stealth", "normal", "aggressive"], default="normal")
    v4_parser.add_argument("--max-tasks", type=int, default=200)
    v4_parser.add_argument("-i", "--interactive", action="store_true")
    v4_parser.add_argument("--no-ai", action="store_true")
    v4_parser.add_argument("--report", choices=["html", "pdf", "json", "all"], default="html")
    v4_parser.add_argument("--notify", action="store_true", help="Envoyer notifications")

    # === MULTI-TARGET ===
    multi_parser = subparsers.add_parser("multi", help="Scan multi-cibles")
    multi_parser.add_argument("-t", "--targets", nargs="+", required=True, help="Liste de cibles")
    multi_parser.add_argument("-f", "--file", help="Fichier avec cibles (une par ligne)")
    multi_parser.add_argument("-s", "--strategy", choices=["stealth", "normal", "aggressive"], default="normal")
    multi_parser.add_argument("--parallel", action="store_true", default=True)
    multi_parser.add_argument("--max-parallel", type=int, default=3)

    # === SCHEDULE ===
    sched_parser = subparsers.add_parser("schedule", help="Scans programmés")
    sched_parser.add_argument("action", choices=["list", "add", "remove", "start", "stop"])
    sched_parser.add_argument("--id", help="ID du schedule")
    sched_parser.add_argument("--name", help="Nom du scan")
    sched_parser.add_argument("-t", "--targets", nargs="+", help="Cibles")
    sched_parser.add_argument("--type", choices=["once", "daily", "weekly", "monthly"], default="daily")
    sched_parser.add_argument("--time", default="02:00", help="Heure (HH:MM)")
    sched_parser.add_argument("--day", type=int, default=0, help="Jour (0-6 weekly, 1-31 monthly)")
    sched_parser.add_argument("-s", "--strategy", default="normal")

    # === RAG ===
    rag_parser = subparsers.add_parser("rag", help="RAG Ultra")
    rag_parser.add_argument("-q", "--query", help="Query directe")
    rag_parser.add_argument("--update", action="store_true", help="Mettre à jour la base")

    # === RESTORE ===
    restore_parser = subparsers.add_parser("restore", help="Restaurer session")
    restore_parser.add_argument("--state", help="Fichier état")
    restore_parser.add_argument("--list", action="store_true", help="Lister les états")

    # === REPORT ===
    report_parser = subparsers.add_parser("report", help="Générer rapport")
    report_parser.add_argument("--session", required=True, help="Session ID")
    report_parser.add_argument("--format", choices=["html", "pdf", "json", "csv", "all"], default="all")

    # === RECON ===
    recon_parser = subparsers.add_parser("recon", help="Reconnaissance externe")
    recon_parser.add_argument("-t", "--target", required=True, help="IP ou domaine")
    recon_parser.add_argument("--shodan", action="store_true")
    recon_parser.add_argument("--virustotal", action="store_true")
    recon_parser.add_argument("--all", action="store_true")

    # === ADVANCED SCANS ===
    adv_parser = subparsers.add_parser("advanced", help="Scans avancés")
    adv_parser.add_argument("scan_type", choices=["container", "api", "takeover", "s3", "secrets", "ssl"])
    adv_parser.add_argument("-t", "--target", required=True)

    # === CONFIG ===
    config_parser = subparsers.add_parser("config", help="Configuration")
    config_parser.add_argument("action", choices=["show", "set", "api-keys"])
    config_parser.add_argument("--key", help="Clé de config")
    config_parser.add_argument("--value", help="Valeur")

    # === UPDATE ===
    update_parser = subparsers.add_parser("update", help="Mettre à jour les bases de vulnérabilités")

    args = parser.parse_args()

    if not args.mode:
        parser.print_help()
        sys.exit(0)

    # === HANDLERS ===

    if args.mode == "web":
        from core.web import run_web
        print(f"[*] Interface web: http://localhost:{args.port}")
        print(f"[*] Dashboard: http://localhost:{args.port}/dashboard")
        run_web(port=args.port)

    elif args.mode == "update":
        from core.updater import update_databases
        update_databases()

    elif args.mode == "v4":
        from core.agent_v4 import AutonomousAgentV4, AttackStrategy
        from core.reports.generator import report_generator
        from core.integrations.notifications import notifications

        strategy_map = {
            "stealth": AttackStrategy.STEALTH,
            "normal": AttackStrategy.NORMAL,
            "aggressive": AttackStrategy.AGGRESSIVE
        }

        agent = AutonomousAgentV4(
            target=args.target,
            strategy=strategy_map.get(args.strategy, AttackStrategy.NORMAL),
            max_tasks=args.max_tasks,
            use_ai=not args.no_ai
        )

        try:
            summary = agent.start(interactive=args.interactive)

            report_data = {
                "target": args.target,
                "session_id": agent.session_id,
                "strategy": args.strategy,
                "findings": agent.findings,
                "summary": summary
            }

            if args.report == "all":
                reports = report_generator.generate_all(report_data)
                print(f"\n[*] Rapports générés:")
                for fmt, path in reports.items():
                    print(f"    - {fmt}: {path}")
            else:
                if args.report == "html":
                    path = report_generator.generate_html(report_data)
                elif args.report == "pdf":
                    path = report_generator.generate_pdf(report_data)
                elif args.report == "json":
                    path = report_generator.generate_json(report_data)
                print(f"\n[*] Rapport: {path}")

            if args.notify:
                notifications.notify_scan_complete(summary)
                print("[*] Notifications envoyées")

        except KeyboardInterrupt:
            print("\n[*] Arrêt...")
            agent.state_manager.save_state(agent)
            agent._cleanup()

    elif args.mode == "multi":
        from core.agent_v4 import AutonomousAgentV4
        from core.integrations.scheduler import init_multi_scanner

        targets = args.targets or []

        if args.file:
            try:
                with open(args.file, 'r') as f:
                    file_targets = [line.strip() for line in f if line.strip()]
                    targets.extend(file_targets)
            except Exception as e:
                print(f"[!] Erreur lecture fichier: {e}")

        if not targets:
            print("[!] Aucune cible spécifiée")
            sys.exit(1)

        print(f"[*] Scan multi-cibles: {len(targets)} cibles")
        scanner = init_multi_scanner(AutonomousAgentV4)
        scan_id = scanner.create_scan(targets=targets, strategy=args.strategy, parallel=args.parallel, max_tasks=100)

        def on_target_complete(target, result):
            print(f"  [{target}] {result.get('findings_total', 0)} findings")

        try:
            results = scanner.start_scan(scan_id, callback=on_target_complete)
            print(f"\n[*] Terminé: {results['targets_completed']}/{results['targets_total']}")
        except KeyboardInterrupt:
            print("\n[*] Arrêt...")

    elif args.mode == "schedule":
        from core.integrations.scheduler import scheduler, ScheduledScan
        import uuid

        if args.action == "list":
            schedules = scheduler.list_schedules()
            for s in schedules:
                print(f"  {s['id']}: {s['name']} - {s['schedule']}")
        elif args.action == "add":
            scan = ScheduledScan(id=str(uuid.uuid4())[:8], name=args.name, targets=args.targets, strategy=args.strategy, schedule_type=args.type, schedule_time=args.time, schedule_day=args.day)
            scheduler.add_schedule(scan)
            print(f"[+] Ajouté: {scan.id}")
        elif args.action == "remove":
            scheduler.remove_schedule(args.id)
        elif args.action == "start":
            scheduler.start()
            print("[*] Scheduler démarré")
        elif args.action == "stop":
            scheduler.stop()

    elif args.mode == "rag":
        from core.rag_ultra import RAGUltra
        rag = RAGUltra()
        if args.update:
            rag.update_knowledge_base()
        elif args.query:
            result = rag.query(args.query)
            for r in result.get('results', [])[:5]:
                print(f"  - {r.get('content', '')[:100]}...")

    elif args.mode == "restore":
        from core.agent_v4 import StateManager
        sm = StateManager()
        if args.list:
            for s in sm.list_states():
                print(f"  - {s}")

    elif args.mode == "report":
        from core.database import db
        from core.reports.generator import report_generator
        findings = db.get_findings(session_id=args.session)
        data = {"session_id": args.session, "findings": findings}
        reports = report_generator.generate_all(data)
        for fmt, path in reports.items():
            print(f"  - {fmt}: {path}")

    elif args.mode == "recon":
        from core.integrations.external_apis import external_apis
        print(f"[*] Recon: {args.target}")

    elif args.mode == "advanced":
        from core.integrations.advanced_scans import advanced_scans
        print(f"[*] Scan: {args.scan_type} sur {args.target}")

    elif args.mode == "config":
        config_file = Path("data/config.json")
        if args.action == "show":
            if config_file.exists():
                print(json.dumps(json.load(open(config_file)), indent=2))

if __name__ == "__main__":
    main()
