#!/usr/bin/env python3
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Agent de Pentesting IA")
    parser.add_argument("target", help="Cible (IP ou hostname)")
    parser.add_argument("--mode", choices=["manual", "semi_auto", "autonomous"], default="semi_auto")
    parser.add_argument("--model", default="llama8b")
    parser.add_argument("--no-rag", action="store_true")
    parser.add_argument("--v1", action="store_true")
    args = parser.parse_args()
    
    if args.v1:
        from core.agent import main as agent_main
        sys.argv = [sys.argv[0], args.target, f"--mode={args.mode}", f"--model={args.model}"]
        agent_main()
    else:
        from core.agent_v2 import main as agent_v2_main
        agent_v2_main()

if __name__ == "__main__":
    main()
