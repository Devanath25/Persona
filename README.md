# Daily Reflection Tree
### DT Fellowship Assignment — DeepThought CultureTech

A deterministic end-of-day reflection tool. No LLM at runtime. Just a well-designed tree and a lookup engine.

---

## Repository Structure

```
/tree/
  reflection-tree.json       ← Part A: the full tree as structured data (41 nodes)
  tree-diagram.md            ← Part A: Mermaid visual diagram of all branches

/agent/
  agent.py                   ← Part B: CLI agent that walks the tree

/transcripts/
  persona-1-transcript.md    ← Victor / Contribution / Altrocentric path
  persona-2-transcript.md    ← Victim / Entitlement / Self-centric path

write-up.md                  ← Design rationale (questions, branching, sources)
README.md                    ← This file
```

---

## Part A: Reading the Tree

The tree is in `tree/reflection-tree.json`. It's a flat array of node objects, each with:

| Field | Purpose |
|---|---|
| `id` | Unique node identifier |
| `parentId` | Which node this is a child of |
| `type` | `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the employee sees. `{NODE_ID.answer}` placeholders get interpolated. |
| `options` | For `question` nodes: pipe-separated visible choices. For `decision` nodes: routing rules. |
| `target` | Jump target for bridge/start/summary nodes |
| `signal` | What this node records in state — e.g. `locus:internal`, `orientation:contribution` |

### Node Counts

| Type | Count |
|---|---|
| start | 1 |
| question | 15 |
| decision | 12 |
| reflection | 9 |
| bridge | 2 |
| summary | 1 |
| end | 1 |
| **Total** | **41** |

### Decision Node Format

Decision nodes route silently based on the parent question's answer:

```json
"options": [
  "answer=Clear skies — things went my way:A1_Q_GOOD",
  "answer=Partly cloudy — ups and downs:A1_Q_MIXED",
  "answer=Stormy — everything felt like friction:A1_Q_HARD",
  "answer=Foggy — I couldn't find my footing:A1_Q_HARD"
]
```

Format: `answer=VALUE1|VALUE2:TARGET_NODE_ID`

### Axis Signal Tallying

As the employee answers, reflection nodes fire signals:

```
locus:internal   / locus:external
orientation:contribution / orientation:neutral / orientation:entitlement
radius:altrocentric / radius:middle / radius:self_centric
```

The summary node reads the dominant signal per axis and selects from **27 possible summary permutations**.

---

## Part B: Running the Agent

Requires Python 3.8+. No dependencies.

```bash
# From the repo root:
python agent/agent.py

# Or specify a custom tree path:
python agent/agent.py tree/reflection-tree.json
```

The agent:
1. Loads the tree from the JSON file (not hardcoded)
2. Renders each node with appropriate formatting
3. Waits for input at `question` nodes, auto-advances elsewhere
4. Accumulates state (answers + signals) throughout the session
5. Interpolates `{NODE_ID.answer}` placeholders in reflection/summary text
6. Produces a personalised summary based on the path taken

**No LLM calls. No randomness. Same answers → same path → same reflection. Every time.**

---

## The Three Axes

### Axis 1 — Locus (Victim ↔ Victor)
Grounded in Rotter's Locus of Control (1966) and Dweck's Mindset (2006). Questions surface whether the employee located causality inside or outside themselves.

### Axis 2 — Orientation (Entitlement ↔ Contribution)  
Grounded in Campbell et al.'s Psychological Entitlement (2004) and Organ's OCB research (1988). Questions make the "ledger" visible — what they tracked receiving vs. giving.

### Axis 3 — Radius (Self-Centric ↔ Altrocentric)
Grounded in Maslow's Self-Transcendence (1969) and Batson's Perspective-Taking (2011). Questions probe whose experience the employee held in mind beyond their own.

---

## Design Philosophy

The questions are the product. A technically perfect tree with shallow questions is a survey. This tree tries to be a conversation — one that makes a tired employee at 7pm stop and think rather than click through.

The tree guides reflection; it doesn't grade the employee. Someone on the "victim" end of the locus spectrum gets a reflection that gently surfaces their choice — not shame. The tone throughout is a **wise colleague**, not a therapist, not a motivational poster.

See `write-up.md` for full design rationale, trade-offs, and psychological sources.
