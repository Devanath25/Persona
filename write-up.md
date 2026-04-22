# Write-Up: Design Rationale
## Daily Reflection Tree — DT Fellowship Assignment

---

### Why These Questions

Every question in this tree was designed to do one specific thing: make the employee locate themselves on a spectrum **without knowing that's what they're doing**. If someone reads a question and thinks "this is testing me," they'll game it. If they read it and think "hm, actually..." — that's the tree working.

**Axis 1 — Locus of Control:** The weather metaphor at the opening was deliberate. "How was your day?" invites narrative. "If today were a weather report" forces a metaphorical label — and metaphor is harder to lie about than direct self-report. The follow-up question ("what was in your hands?") is drawn from the core of Rotter's locus scale, which asks people to locate causality — did things happen *to* you or *through* you? The options are designed to be honest, not loaded: "Very little — the situation was beyond me" is a real and valid answer, not a trap.

**Axis 2 — Entitlement vs Contribution:** The hardest axis to design because entitlement is invisible to the person holding it. The "ledger" framing (what the day *owed* you vs. what you *owed* the day) surfaces this implicitly. The most probing question — "Did you do anything today that no one will notice or credit you for?" — is drawn from Organ's OCB research: the defining feature of genuine contribution is that it's discretionary and unseen. The option "Yes — and honestly, it bothers me a little that no one noticed" was the most important to include, because it captures the exact hybrid state: you gave something, but the internal accounting was running.

**Axis 3 — Self-Centrism vs Altrocentrism:** Maslow's late paper argued that self-actualization wasn't the peak — self-transcendence was. The peak is when you genuinely care about something beyond yourself. Batson's perspective-taking research shows that people who cognitively model others' experiences don't suppress their own stress; they contextualize it. So Axis 3 doesn't ask "did you ignore your own needs?" It asks "who came to mind?" — a softer but more honest probe. The four options (self, colleague, team, stakeholder) represent four radii of concern, each progressively wider.

---

### How the Branching Was Designed

The tree branches on two types of signals:

1. **Opening branch (Axis 1):** The first question splits the tree into three emotional starting points — good day, mixed day, hard day. This is important because the same *question about agency* would feel tone-deaf if someone had a genuinely rough day and we skipped straight to "but where was your choice?" The branching lets the tree acknowledge their emotional weather before probing for agency.

2. **Internal signal tallying:** Each axis has reflection nodes that record whether the employee leaned toward the internal or external pole. This accumulates across the session. The summary node reads the dominant signal for each axis and produces one of 27 possible permutations. No two permutations give the same text.

**Trade-offs made:**

- I chose *depth over breadth* — two good questions per axis that actually land, rather than five that feel like a survey. The assignment asked for 8+ question nodes; this tree has 15, but I tried to ensure each one earns its place.
- I kept the middle-path options everywhere (e.g., "orientation:neutral") because the world isn't binary. Someone who "held their role, nothing more" isn't failing — they're at a different point on the spectrum. Forcing binary choices would produce shame, not self-awareness.
- Bridge nodes do heavy lifting: they're not filler. The bridge from Axis 1 to 2 ("You've looked at how today happened to you and through you — now what you brought to it") links the two axes causally. Agency isn't separate from contribution; they're sequentially related. Someone who finds their agency first tends to find their contribution more naturally.

---

### Psychological Sources

- **Rotter, J.B. (1966).** *Generalized expectancies for internal versus external control of reinforcement.* Psychological Monographs. — The foundational locus of control scale; options in Axis 1 are modelled on Rotter's forced-choice format.
- **Dweck, C.S. (2006).** *Mindset: The New Psychology of Success.* — The growth/fixed spectrum informed the framing of Axis 1 reflections: "noticing where your hands were on the wheel" rather than grading effort or outcome.
- **Campbell, W.K., Bonacci, A.M., et al. (2004).** *Psychological Entitlement: Interpersonal Consequences and Validation of a Self-Report Measure.* Journal of Personality Assessment. — The core insight: entitlement is a stable belief about *deserving more*, independent of behaviour. This is why Axis 2 doesn't ask "were you selfish?" — it asks about the ledger, which is entitlement's operational form.
- **Organ, D.W. (1988).** *Organizational Citizenship Behavior: The Good Soldier Syndrome.* — The "did you do something unglamorous so the team could move?" option is a direct adaptation of OCB's operational definition.
- **Maslow, A.H. (1969).** *The Farther Reaches of Human Nature.* Journal of Transpersonal Psychology. — The Axis 3 framing ("whose experience other than your own comes to mind?") is drawn from Maslow's self-transcendence theory: the peak is moving from "what do I need?" to "what does this situation need from me?"
- **Batson, C.D. (2011).** *Altruism in Humans.* — The "who came to mind" question design is influenced by Batson's perspective-taking research, which shows that imagining another's experience is a better predictor of prosocial action than abstract moral reasoning.

---

### What I'd Improve With More Time

1. **Axis interleaving.** The current tree runs axes in strict sequence. A more sophisticated design would let signals from Axis 1 inform the *framing* of Axis 2 questions — so a person who showed high external locus might get a slightly different opening question on contribution. The JSON format supports this via conditional target resolution; I ran out of time to implement it.

2. **The neutral path.** The "orientation:neutral" signal is undercooked. "You held your ground" is a weak reflection. With more time, I'd design a genuinely interesting branch for people in the middle of the contribution/entitlement spectrum — the reflection should make them want to reach, not just shrug.

3. **Session-to-session state.** The tree is built for a single session. In a real product, you'd accumulate signals across 5–10 sessions and surface trends: "three days this week, you've been on the external locus path — what's happening?" That requires persistent state, which is a product design problem more than a tree design problem.

4. **More personas in testing.** I stress-tested this tree against two simulated personas. In production, I'd want to test against at least five archetypes — including a "high-performer who can't stop taking credit," a "burned-out caregiver who never takes space," and "someone who genuinely had a bad day through no fault of their own" — to make sure the reflections land without either validating dysfunction or shaming honesty.

5. **Qualitative escape hatch.** The constraint of no free text is right for determinism. But I'm aware that some of the most honest things people would say don't fit any of the four options. A future version might allow an optional free-text "anything else?" at the end of each axis — not to branch on, just to capture for the employee's own log. This preserves determinism while acknowledging that no tree fully contains a person.

---

*This tree was designed as a knowledge engineering exercise — taking psychological frameworks and encoding them as navigable, auditable structure. The LLM was used to research source material, stress-test question options ("would a real person distinguish between B and C?"), and iterate on reflection tone. The structure, branching logic, and question design are the author's own.*
