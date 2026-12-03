#!/usr/bin/env python3
"""Show Herdr agents as a tree of who started whom, grouped per tab.

An agent's parent is the pane named in HERDR_PARENT_PANE, which the herdr-workflow skill
sets with `--env` when it creates the agent's pane, tab or workspace. Agents started
without it are placed under their workspace's Coordinator (marked `~`, inferred) or shown
as roots.

    agent_tree.py               print the tree once
    agent_tree.py --watch [N]   redraw every N seconds (default 3); Ctrl+C to quit
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import time

PARENT_VAR = "HERDR_PARENT_PANE"
COORDINATOR = re.compile(r"coordinator", re.IGNORECASE)

STATUS = {
    "blocked": ("⚠", "31"),
    "working": ("●", "33"),
    "done": ("✓", "32"),
    "idle": ("○", "2"),
    "unknown": ("?", "2"),
}

USE_COLOR = sys.stdout.isatty()


def paint(text, code):
    return f"\x1b[{code}m{text}\x1b[0m" if USE_COLOR and code else text


def herdr(*args):
    out = subprocess.run(["herdr", *args], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["result"]


def parent_pane(pane_id, cache):
    """Read HERDR_PARENT_PANE from the environment of the pane's shell."""
    if pane_id in cache:
        return cache[pane_id]
    parent = None
    try:
        info = herdr("pane", "process-info", "--pane", pane_id)["process_info"]
        with open(f"/proc/{info['shell_pid']}/environ", "rb") as env:
            for entry in env.read().split(b"\0"):
                key, _, value = entry.decode(errors="replace").partition("=")
                if key == PARENT_VAR and value:
                    parent = value
    except (subprocess.CalledProcessError, OSError, KeyError, ValueError):
        return None  # don't cache: the pane may still be starting
    cache[pane_id] = parent
    return parent


def snapshot(cache):
    workspaces = {w["workspace_id"]: w for w in herdr("workspace", "list")["workspaces"]}
    tabs = {}
    for ws in workspaces:
        for tab in herdr("tab", "list", "--workspace", ws)["tabs"]:
            tabs[tab["tab_id"]] = tab["label"]
    panes = {p["pane_id"] for p in herdr("pane", "list")["panes"]}
    agents = {a["pane_id"]: a for a in herdr("agent", "list")["agents"]}
    for pane_id, agent in agents.items():
        agent["parent"] = parent_pane(pane_id, cache)
        agent["inferred"] = False
    return workspaces, tabs, panes, agents


def link(agents, panes):
    """Return {parent pane: [child panes]} and the root panes, adding placeholder nodes."""
    nodes = dict(agents)
    coordinators = {}
    for pane_id, agent in agents.items():
        if COORDINATOR.search(agent.get("name") or ""):
            coordinators.setdefault(agent["workspace_id"], []).append(pane_id)

    for pane_id, agent in agents.items():
        if agent["parent"] or COORDINATOR.search(agent.get("name") or ""):
            continue
        candidates = coordinators.get(agent["workspace_id"], [])
        if len(candidates) == 1 and candidates[0] != pane_id:
            agent["parent"], agent["inferred"] = candidates[0], True

    for agent in list(agents.values()):
        parent = agent["parent"]
        if parent and parent not in nodes:
            nodes[parent] = {
                "pane_id": parent,
                "placeholder": "pane, no agent" if parent in panes else "closed pane",
                "workspace_id": parent.split(":")[0],
                "tab_id": None,
                "parent": None,
            }

    children = {}
    roots = []
    for pane_id, node in nodes.items():
        parent = node.get("parent")
        if parent and not creates_cycle(nodes, pane_id):
            children.setdefault(parent, []).append(pane_id)
        else:
            roots.append(pane_id)
    return nodes, children, roots


def creates_cycle(nodes, pane_id):
    seen = {pane_id}
    parent = nodes[pane_id].get("parent")
    while parent:
        if parent in seen:
            return True
        seen.add(parent)
        parent = nodes.get(parent, {}).get("parent")
    return False


def order(pane_id):
    ws, _, pane = pane_id.partition(":")
    return (int(ws[1:]) if ws[1:].isdigit() else 0, pane)


def describe(node, parent, workspaces, width):
    if "placeholder" in node:
        return paint(f"{node['pane_id']} ({node['placeholder']})", "2")
    icon, color = STATUS.get(node.get("agent_status"), STATUS["unknown"])
    name = node.get("name") or f"({node.get('agent', 'agent')})"
    marker = paint("~", "2") if node.get("inferred") else " "
    line = f"{paint(icon, color)}{marker}{paint(name, '1')} {paint(node['pane_id'], '2')}"
    if parent is None or parent.get("workspace_id") != node["workspace_id"]:
        label = workspaces.get(node["workspace_id"], {}).get("label", node["workspace_id"])
        line += " " + paint(f"[{label}]", "36")
    title = node.get("terminal_title_stripped") or ""
    room = width - visible_len(line) - 2
    if title and room > 8:
        line += "  " + paint(title if len(title) <= room else title[: room - 1] + "…", "2")
    return line


def visible_len(text):
    return len(re.sub(r"\x1b\[[0-9;]*m", "", text))


def render(workspaces, tabs, nodes, children, roots, width):
    lines = []

    def walk(pane_id, prefix, branch, parent):
        lines.append(prefix + branch + describe(nodes[pane_id], parent, workspaces, width - len(prefix) - 3))
        node = nodes[pane_id]
        inner = prefix + ("" if not branch else "   " if branch == "└─ " else "│  ")
        kids = sorted(children.get(pane_id, []), key=order)
        # Group by tab only within the parent's workspace; elsewhere the workspace label says enough.
        own_tab = [
            k
            for k in kids
            if node.get("tab_id") is None
            or nodes[k]["workspace_id"] != node["workspace_id"]
            or nodes[k].get("tab_id") in (None, node["tab_id"])
        ]
        grouped = {}
        for k in kids:
            if k not in own_tab:
                grouped.setdefault(nodes[k]["tab_id"], []).append(k)
        entries = [("agent", k) for k in own_tab] + [("tab", t) for t in sorted(grouped, key=order)]
        for i, (kind, key) in enumerate(entries):
            last = i == len(entries) - 1
            mark = "└─ " if last else "├─ "
            if kind == "agent":
                walk(key, inner, mark, node)
                continue
            lines.append(inner + mark + paint(f"▸ {tabs.get(key, key)}", "35"))
            tab_inner = inner + ("   " if last else "│  ")
            members = grouped[key]
            for j, member in enumerate(members):
                walk(member, tab_inner, "└─ " if j == len(members) - 1 else "├─ ", node)

    for root in sorted(roots, key=order):
        walk(root, "", "", None)
    return lines


def draw(cache):
    width = shutil.get_terminal_size((100, 40)).columns
    workspaces, tabs, panes, agents = snapshot(cache)
    nodes, children, roots = link(agents, panes)
    lines = render(workspaces, tabs, nodes, children, roots, width) or [paint("No agents running.", "2")]
    legend = "⚠ blocked ● working ✓ done ○ idle ~ guessed"
    return "\n".join(lines + ["", paint(legend, "2")])


def main():
    global USE_COLOR
    parser = argparse.ArgumentParser(description="Herdr agents as a tree of who started whom.")
    parser.add_argument("--watch", nargs="?", const=3.0, type=float, metavar="SECONDS")
    parser.add_argument("--no-color", action="store_true")
    args = parser.parse_args()
    USE_COLOR = USE_COLOR and not args.no_color and "NO_COLOR" not in os.environ

    cache = {}
    if args.watch is None:
        print(draw(cache))
        return
    try:
        while True:
            try:
                frame = draw(cache)
            except (subprocess.CalledProcessError, json.JSONDecodeError) as error:
                frame = paint(f"herdr not reachable: {error}", "31")
            sys.stdout.write("\x1b[H\x1b[2J" + frame + "\n")
            sys.stdout.flush()
            time.sleep(args.watch)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
