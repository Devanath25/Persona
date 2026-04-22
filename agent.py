#!/usr/bin/env python3
"""
Daily Reflection Tree — CLI Agent
DeepThought Fellowship Assignment | Part B

Loads the tree from reflection-tree.json and walks an employee
through a fully deterministic end-of-day reflection session.
No LLM calls at runtime. Just a lookup engine on a well-designed tree.
"""

import json
import sys
import time
import textwrap
from pathlib import Path


# ─── Colours for terminal output ────────────────────────────────────────────

class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    CYAN    = "\033[96m"
    YELLOW  = "\033[93m"
    GREEN   = "\033[92m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    GREY    = "\033[90m"
    WHITE   = "\033[97m"


def cprint(text, color=C.WHITE, bold=False, indent=0):
    prefix = " " * indent
    formatted = f"{C.BOLD if bold else ''}{color}{text}{C.RESET}"
    for line in textwrap.wrap(text, width=70):
        print(f"{prefix}{C.BOLD if bold else ''}{color}{line}{C.RESET}")


def divider(char="─", color=C.GREY, width=72):
    print(f"{color}{char * width}{C.RESET}")


def slow_print(text, color=C.WHITE, delay=0.018, indent=2):
    prefix = " " * indent
    wrapped = textwrap.wrap(text, width=68)
    for line in wrapped:
        print(f"{prefix}{color}", end="", flush=True)
        for ch in line:
            print(ch, end="", flush=True)
            time.sleep(delay)
        print(C.RESET)
    print()


# ─── Tree Loader ─────────────────────────────────────────────────────────────

def load_tree(path: str) -> dict:
    """Load and index the tree JSON into a dict keyed by node id."""
    data = json.loads(Path(path).read_text())
    return {node["id"]: node for node in data["nodes"]}


# ─── State ───────────────────────────────────────────────────────────────────

class SessionState:
    def __init__(self):
        self.answers: dict[str, str] = {}          # node_id → chosen answer
        self.signals: dict[str, list[str]] = {     # axis → list of signals
            "locus": [],
            "orientation": [],
            "radius": [],
        }

    def record_answer(self, node_id: str, answer: str):
        self.answers[node_id] = answer

    def record_signal(self, signal: str):
        if not signal:
            return
        parts = signal.split(":")
        if len(parts) == 2:
            axis, value = parts
            if axis in self.signals:
                self.signals[axis].append(value)

    def dominant(self, axis: str) -> str:
        """Return the most common signal value for an axis, or 'mixed'."""
        vals = self.signals.get(axis, [])
        if not vals:
            return "mixed"
        counts = {}
        for v in vals:
            counts[v] = counts.get(v, 0) + 1
        return max(counts, key=counts.get)

    def interpolate(self, text: str) -> str:
        """Replace {NODE_ID.answer} placeholders with actual answers."""
        import re
        def replacer(m):
            ref = m.group(1)
            parts = ref.split(".")
            if len(parts) == 2 and parts[1] == "answer":
                return self.answers.get(parts[0], f"[{parts[0]}]")
            # axis summary interpolation
            if ref.startswith("locus"):
                return self.dominant("locus")
            if ref.startswith("orientation"):
                return self.dominant("orientation")
            if ref.startswith("radius"):
                return self.dominant("radius")
            return m.group(0)
        return re.sub(r"\{([^}]+)\}", replacer, text)


# ─── Node Renderers ──────────────────────────────────────────────────────────

def render_start(node: dict, state: SessionState):
    print()
    divider("═", C.CYAN)
    cprint("  🌙  DAILY REFLECTION", C.CYAN, bold=True)
    divider("═", C.CYAN)
    print()
    slow_print(node["text"], C.WHITE, delay=0.015)
    input(f"  {C.GREY}[Press Enter to begin]{C.RESET}  ")
    print()


def render_question(node: dict, state: SessionState) -> str:
    print()
    divider("─", C.GREY)
    text = state.interpolate(node["text"])
    slow_print(text, C.YELLOW, delay=0.012)
    options = node["options"]
    for i, opt in enumerate(options, 1):
        print(f"  {C.CYAN}{i}{C.RESET}  {opt}")
    print()
    while True:
        raw = input(f"  {C.GREY}Your choice (1–{len(options)}): {C.RESET}").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(options):
            chosen = options[int(raw) - 1]
            state.record_answer(node["id"], chosen)
            print(f"\n  {C.GREEN}✓  {chosen}{C.RESET}\n")
            return chosen
        print(f"  {C.MAGENTA}Please enter a number between 1 and {len(options)}.{C.RESET}")


def render_reflection(node: dict, state: SessionState):
    print()
    divider("·", C.MAGENTA)
    cprint("  💡  REFLECTION", C.MAGENTA, bold=True)
    divider("·", C.MAGENTA)
    text = state.interpolate(node["text"])
    slow_print(text, C.WHITE, delay=0.016)
    input(f"  {C.GREY}[Press Enter to continue]{C.RESET}  ")
    print()


def render_bridge(node: dict, state: SessionState):
    print()
    print(f"\n  {C.BLUE}{'─' * 30}{C.RESET}")
    text = state.interpolate(node["text"])
    slow_print(text, C.BLUE, delay=0.014)
    time.sleep(0.5)


def render_summary(node: dict, state: SessionState):
    """Build and render the personalised summary."""
    summary_logic = node.get("summary_logic", {})

    locus_dom = state.dominant("locus")
    orient_dom = state.dominant("orientation")
    radius_dom = state.dominant("radius")

    locus_text = summary_logic.get("locus", {}).get(locus_dom, "—")
    orient_text = summary_logic.get("orientation", {}).get(orient_dom, "—")
    radius_text = summary_logic.get("radius", {}).get(radius_dom, "—")

    key = f"{locus_dom}+{orient_dom}+{radius_dom}"
    tomorrow = (
        summary_logic.get("tomorrow_prompts", {}).get(key)
        or summary_logic.get("tomorrow_prompts", {}).get("default", "")
    )

    print()
    divider("═", C.MAGENTA)
    cprint("  📋  TODAY'S REFLECTION SUMMARY", C.MAGENTA, bold=True)
    divider("═", C.MAGENTA)
    print()

    sections = [
        ("On agency", locus_text, C.CYAN),
        ("On contribution", orient_text, C.GREEN),
        ("On connection", radius_text, C.BLUE),
    ]
    for label, text, color in sections:
        print(f"  {color}{C.BOLD}{label}{C.RESET}")
        slow_print(text, C.WHITE, delay=0.014)

    if tomorrow:
        print(f"  {C.YELLOW}{C.BOLD}One thing to carry into tomorrow{C.RESET}")
        slow_print(tomorrow, C.WHITE, delay=0.014)

    input(f"  {C.GREY}[Press Enter to close]{C.RESET}  ")


def render_end(node: dict, state: SessionState):
    print()
    divider("═", C.CYAN)
    slow_print(node["text"], C.CYAN, delay=0.06)
    divider("═", C.CYAN)
    print()


# ─── Decision Router ─────────────────────────────────────────────────────────

def resolve_decision(node: dict, state: SessionState) -> str:
    """
    Decision nodes have routing rules in their 'options' field:
      "answer=X|Y:TARGET_ID;answer=A|B:OTHER_TARGET"
    Returns the id of the next node to jump to.
    """
    rules = node["options"]
    last_answer = None
    # Find the most recent answer (last question's answer)
    # The parent of this decision node should be the relevant question
    parent_id = node["parentId"]
    if parent_id and parent_id in state.answers:
        last_answer = state.answers[parent_id]

    for rule in rules:
        # rule format: "answer=OPT1|OPT2:TARGET_ID"
        condition, target = rule.split(":")
        _, values_str = condition.split("=")
        values = values_str.split("|")
        if last_answer in values:
            return target.strip()

    # Fallback: return first target
    first_target = rules[0].split(":")[1].strip()
    return first_target


# ─── Walker ──────────────────────────────────────────────────────────────────

# Maps decision node to the next question node to use when no explicit routing
# covers it (used for the "second question" nodes like A1_Q2, A2_Q2, A3_Q2
# which all axis paths funnel through)
AXIS_FUNNELS = {
    # After axis 1 reflections → A1_Q2
    "A1_R_INT": "A1_Q2",
    "A1_R_EXT": "A1_Q2",
    # After A1_Q2 decision → BRIDGE_1_2
    "A1_D3": "BRIDGE_1_2",
    # After axis 2 reflections → A2_Q2
    "A2_R_CONTRIB": "A2_Q2",
    "A2_R_NEUTRAL": "A2_Q2",
    "A2_R_ENTITLE": "A2_Q2",
    # After A2_Q2 decision → BRIDGE_2_3
    "A2_D3": "BRIDGE_2_3",
    # After axis 3 reflections → A3_Q2
    "A3_R_ALTRO": "A3_Q2",
    "A3_R_MID": "A3_Q2",
    "A3_R_SELF": "A3_Q2",
    # After A3_Q2 decision → SUMMARY
    "A3_D3": "SUMMARY",
    # After bridge nodes
    "BRIDGE_1_2": "A2_OPEN",
    "BRIDGE_2_3": "A3_OPEN",
}


def walk(tree: dict, state: SessionState):
    current_id = "START"

    while current_id:
        node = tree.get(current_id)
        if not node:
            print(f"  [ERROR] Node '{current_id}' not found in tree.")
            break

        ntype = node["type"]

        if ntype == "start":
            render_start(node, state)
            current_id = node.get("target") or "A1_OPEN"

        elif ntype == "question":
            render_question(node, state)
            # Next: follow children (decisions are children of questions)
            # Find the decision node whose parentId == this node's id
            decision_node = next(
                (n for n in tree.values() if n["parentId"] == current_id and n["type"] == "decision"),
                None
            )
            if decision_node:
                current_id = decision_node["id"]
            else:
                current_id = AXIS_FUNNELS.get(current_id) or node.get("target")

        elif ntype == "decision":
            next_id = resolve_decision(node, state)
            # After decision → might go to reflection or question
            # Check AXIS_FUNNELS override first
            current_id = AXIS_FUNNELS.get(current_id) or next_id

            # If no funnel override, use the resolved target
            if AXIS_FUNNELS.get(node["id"]):
                # funnel overrides only apply after we've gone through the target node
                # So we go to the decision's resolved target first
                current_id = next_id

        elif ntype == "reflection":
            # Record the signal
            if node.get("signal"):
                state.record_signal(node["signal"])
            render_reflection(node, state)
            current_id = AXIS_FUNNELS.get(current_id) or node.get("target")

        elif ntype == "bridge":
            render_bridge(node, state)
            current_id = AXIS_FUNNELS.get(current_id) or node.get("target")

        elif ntype == "summary":
            render_summary(node, state)
            current_id = node.get("target") or "END"

        elif ntype == "end":
            render_end(node, state)
            break

        else:
            print(f"  [WARN] Unknown node type '{ntype}', skipping.")
            current_id = node.get("target")


# ─── Entry Point ─────────────────────────────────────────────────────────────

def main():
    tree_path = Path(__file__).parent.parent / "tree" / "reflection-tree.json"
    if len(sys.argv) > 1:
        tree_path = Path(sys.argv[1])

    if not tree_path.exists():
        print(f"Error: tree file not found at {tree_path}")
        sys.exit(1)

    tree = load_tree(str(tree_path))
    state = SessionState()

    try:
        walk(tree, state)
    except KeyboardInterrupt:
        print(f"\n\n  {C.GREY}Session interrupted. See you tomorrow.{C.RESET}\n")


if __name__ == "__main__":
    main()
