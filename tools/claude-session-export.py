#!/usr/bin/env python3
"""Localiza e exporta transcripts locais do Claude Code para Markdown legivel.

Sessoes do Claude Code rodadas localmente ficam so no disco da maquina, em
~/.claude/projects/<cwd-escapado>/<session-id>.jsonl, e nao sobem pra conta.
Este script acha a sessao certa e converte pra Markdown, pra voce conseguir
levar o contexto pra outra maquina / outra sessao.

Uso:
    claude-session-export.py --list
    claude-session-export.py --grep 'revit|dynamo'
    claude-session-export.py --export <session-id> -o saida.md

Sem dependencias externas. Python 3.8+.
"""

import argparse
import json
import os
import pathlib
import re
import sys

PROJECTS = pathlib.Path(os.environ.get("CLAUDE_PROJECTS_DIR", pathlib.Path.home() / ".claude" / "projects"))

# Padroes que costumam indicar credencial vazada num transcript.
SECRET_PATTERNS = [
    (re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}"), "chave de API Anthropic"),
    (re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"), "token do GitHub"),
    (re.compile(r"AKIA[0-9A-Z]{16}"), "access key da AWS"),
    (re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----"), "chave privada"),
    (re.compile(r"(?i)\b(?:password|senha|secret|token)\s*[=:]\s*\S{8,}"), "senha/segredo inline"),
]


def iter_records(path):
    with path.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def sessions():
    """Devolve (path, meta) por transcript, do mais recente pro mais antigo."""
    if not PROJECTS.is_dir():
        return []
    out = []
    for path in PROJECTS.rglob("*.jsonl"):
        meta = {"cwd": "?", "branch": "", "first_prompt": "", "when": "", "turns": 0}
        for rec in iter_records(path):
            if rec.get("type") not in ("user", "assistant"):
                continue
            meta["turns"] += 1
            if rec.get("cwd"):
                meta["cwd"] = rec["cwd"]
            if rec.get("gitBranch"):
                meta["branch"] = rec["gitBranch"]
            if rec.get("timestamp"):
                meta["when"] = meta["when"] or rec["timestamp"]
                meta["last"] = rec["timestamp"]
            if not meta["first_prompt"] and rec.get("type") == "user":
                meta["first_prompt"] = " ".join(text_of(rec.get("message", {})).split())[:100]
        meta["id"] = path.stem
        meta["mtime"] = path.stat().st_mtime
        out.append((path, meta))
    return sorted(out, key=lambda pair: pair[1]["mtime"], reverse=True)


def text_of(message):
    """Extrai o texto de um message, que vem como string ou lista de blocos."""
    content = message.get("content")
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return ""
    parts = []
    for block in content:
        if not isinstance(block, dict):
            continue
        kind = block.get("type")
        if kind == "text":
            parts.append(block.get("text", ""))
        elif kind == "thinking":
            parts.append(block.get("thinking", ""))
        elif kind == "tool_use":
            args = json.dumps(block.get("input", {}), ensure_ascii=False)
            parts.append(f"[ferramenta: {block.get('name')} {args[:400]}]")
        elif kind == "tool_result":
            body = block.get("content")
            if isinstance(body, list):
                body = " ".join(b.get("text", "") for b in body if isinstance(b, dict))
            body = str(body or "")
            parts.append(f"[resultado: {body[:400]}]")
    return "\n".join(p for p in parts if p)


def strip_noise(text):
    """Tira system-reminders, que sao ruido do harness e nao conversa."""
    return re.sub(r"<system-reminder>.*?</system-reminder>", "", text, flags=re.DOTALL).strip()


def export(path, include_tools):
    lines = [f"# Transcript do Claude Code — {path.stem}", ""]
    for rec in iter_records(path):
        kind = rec.get("type")
        if kind not in ("user", "assistant"):
            continue
        if rec.get("isSidechain"):
            continue
        body = strip_noise(text_of(rec.get("message", {})))
        if not include_tools:
            body = re.sub(r"^\[(?:ferramenta|resultado):.*?\]$", "", body, flags=re.MULTILINE).strip()
        if not body:
            continue
        stamp = (rec.get("timestamp") or "")[:19].replace("T", " ")
        who = "Você" if kind == "user" else "Claude"
        lines.append(f"## {who} · {stamp}")
        lines.append("")
        lines.append(body)
        lines.append("")
    return "\n".join(lines)


def warn_secrets(text):
    hits = {label for pattern, label in SECRET_PATTERNS if pattern.search(text)}
    if hits:
        print(
            "AVISO: o export parece conter " + ", ".join(sorted(hits)) +
            ".\nRevise antes de commitar ou colar em qualquer lugar.",
            file=sys.stderr,
        )


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="lista as sessoes encontradas")
    ap.add_argument("--grep", metavar="REGEX", help="mostra so as sessoes cujo conteudo casa com o regex")
    ap.add_argument("--export", metavar="SESSION_ID", help="exporta uma sessao pra Markdown")
    ap.add_argument("-o", "--out", metavar="ARQUIVO", help="grava o export nesse arquivo (padrao: stdout)")
    ap.add_argument("--tools", action="store_true", help="inclui chamadas e resultados de ferramenta no export")
    args = ap.parse_args()

    found = sessions()
    if not found:
        print(f"Nenhum transcript em {PROJECTS} — essa maquina nao rodou Claude Code local.", file=sys.stderr)
        return 1

    if args.export:
        matches = [p for p, _ in found if p.stem.startswith(args.export)]
        if not matches:
            print(f"Sessao '{args.export}' nao encontrada. Rode --list pra ver os ids.", file=sys.stderr)
            return 1
        text = export(matches[0], args.tools)
        warn_secrets(text)
        if args.out:
            pathlib.Path(args.out).write_text(text, encoding="utf-8")
            print(f"Gravado em {args.out} ({len(text)} chars)", file=sys.stderr)
        else:
            print(text)
        return 0

    pattern = re.compile(args.grep, re.IGNORECASE) if args.grep else None
    shown = 0
    for path, meta in found:
        if pattern:
            blob = path.read_text(encoding="utf-8", errors="replace")
            if not pattern.search(blob):
                continue
        shown += 1
        print(f"{meta['id']}")
        print(f"  quando : {meta['when'][:19].replace('T', ' ')} → {meta.get('last', '')[:19].replace('T', ' ')}")
        print(f"  pasta  : {meta['cwd']}" + (f"  ({meta['branch']})" if meta["branch"] else ""))
        print(f"  turnos : {meta['turns']}")
        print(f"  inicio : {meta['first_prompt']}")
        print()
    if pattern and not shown:
        print(f"Nenhuma sessao casou com /{args.grep}/.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
