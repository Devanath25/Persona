# Daily Reflection Tree — Visual Diagram

```mermaid
flowchart TD
    START([🌙 START\nGood evening...]) --> A1_OPEN

    subgraph AXIS1["⚡ AXIS 1 — LOCUS: Victim ↔ Victor"]
        A1_OPEN{{"Q: Weather report\nfor today?"}}
        A1_D1{DECISION}
        A1_Q_GOOD{{"Q: When things went well,\nwhat drove it?"}}
        A1_Q_MIXED{{"Q: When harder moments hit,\nwhat was your first move?"}}
        A1_Q_HARD{{"Q: When friction came,\nwhere did attention go?"}}
        A1_D2_GOOD{DECISION}
        A1_D2_MIXED{DECISION}
        A1_D2_HARD{DECISION}
        A1_R_INT[/"💡 REFLECTION: Internal\nYou stayed in the driver's seat..."/]
        A1_R_EXT[/"💡 REFLECTION: External\nCircumstances had weight..."/]
        A1_Q2{{"Q: In the moment things\ndidn't go as planned —\nwhat was in your hands?"}}
        A1_D3{DECISION}
    end

    A1_OPEN --> A1_D1
    A1_D1 -->|"Clear skies"| A1_Q_GOOD
    A1_D1 -->|"Partly cloudy"| A1_Q_MIXED
    A1_D1 -->|"Stormy / Foggy"| A1_Q_HARD

    A1_Q_GOOD --> A1_D2_GOOD
    A1_D2_GOOD -->|"Prepared / Good call"| A1_R_INT
    A1_D2_GOOD -->|"Team / Lucky"| A1_R_EXT

    A1_Q_MIXED --> A1_D2_MIXED
    A1_D2_MIXED -->|"What I could change / Pushed through"| A1_R_INT
    A1_D2_MIXED -->|"Waited / Looked for who's in the way"| A1_R_EXT

    A1_Q_HARD --> A1_D2_HARD
    A1_D2_HARD -->|"What I could still do / Get through it"| A1_R_INT
    A1_D2_HARD -->|"How unfair it was / Whose call to fix it"| A1_R_EXT

    A1_R_INT -->|"signal: locus:internal"| A1_Q2
    A1_R_EXT -->|"signal: locus:external"| A1_Q2

    A1_Q2 --> A1_D3
    A1_D3 -->|"More than I used / Played it right"| BRIDGE_1_2
    A1_D3 -->|"Very little / Didn't think about it"| BRIDGE_1_2

    subgraph BRIDGE12["🌉 BRIDGE 1→2"]
        BRIDGE_1_2[["You've looked at how today happened to you\nand through you. Now — what you brought to it."]]
    end

    BRIDGE_1_2 --> A2_OPEN

    subgraph AXIS2["🤝 AXIS 2 — ORIENTATION: Entitlement ↔ Contribution"]
        A2_OPEN{{"Q: Interactions today —\ngiving or receiving?"}}
        A2_D1{DECISION}
        A2_Q_CONTRIB{{"Q: Was there a moment you\ngave something you didn't have to?"}}
        A2_Q_MIXED{{"Q: Wanted recognition —\nhow did it go?"}}
        A2_Q_ENTITLE{{"Q: What felt off —\nthe day's ledger?"}}
        A2_D2_CONTRIB{DECISION}
        A2_D2_MIXED{DECISION}
        A2_D2_ENTITLE{DECISION}
        A2_R_CONTRIB[/"💡 REFLECTION: Contribution\nYou gave without keeping score..."/]
        A2_R_NEUTRAL[/"💡 REFLECTION: Neutral\nYou held your ground today..."/]
        A2_R_ENTITLE[/"💡 REFLECTION: Entitlement\nYou're noticing a gap..."/]
        A2_Q2{{"Q: Did you do anything today\nno one will notice or credit you for?"}}
        A2_D3{DECISION}
    end

    A2_OPEN --> A2_D1
    A2_D1 -->|"Mostly giving"| A2_Q_CONTRIB
    A2_D1 -->|"Fair trade / Did my part"| A2_Q_MIXED
    A2_D1 -->|"Drawing on others"| A2_Q_ENTITLE

    A2_Q_CONTRIB --> A2_D2_CONTRIB
    A2_D2_CONTRIB -->|"Helped outside scope / Unglamorous work"| A2_R_CONTRIB
    A2_D2_CONTRIB -->|"Within role / Can't name a moment"| A2_R_NEUTRAL

    A2_Q_MIXED --> A2_D2_MIXED
    A2_D2_MIXED -->|"Felt fair / Didn't need anything"| A2_R_NEUTRAL
    A2_D2_MIXED -->|"Stung / More focused on credit"| A2_R_ENTITLE

    A2_Q_ENTITLE --> A2_D2_ENTITLE
    A2_D2_ENTITLE -->|"Not recognized / Others did less"| A2_R_ENTITLE
    A2_D2_ENTITLE -->|"Not sure"| A2_R_NEUTRAL

    A2_R_CONTRIB -->|"signal: orientation:contribution"| A2_Q2
    A2_R_NEUTRAL -->|"signal: orientation:neutral"| A2_Q2
    A2_R_ENTITLE -->|"signal: orientation:entitlement"| A2_Q2

    A2_Q2 --> A2_D3
    A2_D3 -->|"Yes, glad I did"| BRIDGE_2_3
    A2_D3 -->|"Yes, bothers me no one noticed"| BRIDGE_2_3
    A2_D3 -->|"No / No bandwidth"| BRIDGE_2_3

    subgraph BRIDGE23["🌉 BRIDGE 2→3"]
        BRIDGE_2_3[["You've looked at your agency and contribution.\nNow — let's widen the frame. Who else was in your day?"]]
    end

    BRIDGE_2_3 --> A3_OPEN

    subgraph AXIS3["🌍 AXIS 3 — RADIUS: Self-Centric ↔ Altrocentric"]
        A3_OPEN{{"Q: Whose experience other\nthan your own comes to mind?"}}
        A3_D1{DECISION}
        A3_Q_SELF{{"Q: Did you get a read on\nhow someone near you was doing?"}}
        A3_Q_OTHER{{"Q: You noticed a colleague\nstruggling — what did you do?"}}
        A3_Q_TEAM{{"Q: Could you have gone faster alone\nbut stayed in sync?"}}
        A3_Q_BEYOND{{"Q: You thought about the person\non the other end — in what way?"}}
        A3_D2_SELF{DECISION}
        A3_D2_OTHER{DECISION}
        A3_D2_TEAM{DECISION}
        A3_D2_BEYOND{DECISION}
        A3_R_ALTRO[/"💡 REFLECTION: Altrocentric\nYou moved outside your own frame..."/]
        A3_R_MID[/"💡 REFLECTION: Middle\nYou're aware of others but mostly inward..."/]
        A3_R_SELF[/"💡 REFLECTION: Self-centric\nToday was about survival — yours..."/]
        A3_Q2{{"Q: Did today feel meaningful —\nbeyond just completing tasks?"}}
        A3_D3{DECISION}
    end

    A3_OPEN --> A3_D1
    A3_D1 -->|"No one specific"| A3_Q_SELF
    A3_D1 -->|"A struggling colleague"| A3_Q_OTHER
    A3_D1 -->|"The team as a whole"| A3_Q_TEAM
    A3_D1 -->|"Client / user / stakeholder"| A3_Q_BEYOND

    A3_Q_SELF --> A3_D2_SELF
    A3_D2_SELF -->|"Checked in briefly"| A3_R_ALTRO
    A3_D2_SELF -->|"Noticed but didn't act"| A3_R_MID
    A3_D2_SELF -->|"Too focused / Full plate"| A3_R_SELF

    A3_Q_OTHER --> A3_D2_OTHER
    A3_D2_OTHER -->|"Reached out / Mental note"| A3_R_ALTRO
    A3_D2_OTHER -->|"Stayed in lane / Absorbed stress"| A3_R_MID

    A3_Q_TEAM --> A3_D2_TEAM
    A3_D2_TEAM -->|"Slowed down / Shared context"| A3_R_ALTRO
    A3_D2_TEAM -->|"Own tasks / No real choice point"| A3_R_MID

    A3_Q_BEYOND --> A3_D2_BEYOND
    A3_D2_BEYOND -->|"Decided with their needs / Course-corrected"| A3_R_ALTRO
    A3_D2_BEYOND -->|"Background thought / Didn't act on it"| A3_R_MID

    A3_R_ALTRO -->|"signal: radius:altrocentric"| A3_Q2
    A3_R_MID -->|"signal: radius:middle"| A3_Q2
    A3_R_SELF -->|"signal: radius:self_centric"| A3_Q2

    A3_Q2 --> A3_D3
    A3_D3 -->|"Trace a line to something that matters"| SUMMARY
    A3_D3 -->|"In flashes / Never thought about it"| SUMMARY
    A3_D3 -->|"About getting through it"| SUMMARY

    SUMMARY[["📋 SUMMARY NODE\nSynthesizes locus + orientation + radius signals\nInterpolates personalised summary text"]] --> END

    END([👋 END\nSee you tomorrow.])

    style START fill:#1a1a2e,color:#e0e0ff
    style END fill:#1a1a2e,color:#e0e0ff
    style AXIS1 fill:#0f3460,color:#fff
    style AXIS2 fill:#16213e,color:#fff
    style AXIS3 fill:#0a3d62,color:#fff
    style BRIDGE12 fill:#2d2d2d,color:#ccc
    style BRIDGE23 fill:#2d2d2d,color:#ccc
    style SUMMARY fill:#4a235a,color:#fff
```

## Node Count Summary

| Node Type | Count |
|---|---|
| start | 1 |
| question | 15 |
| decision | 12 |
| reflection | 9 |
| bridge | 2 |
| summary | 1 |
| end | 1 |
| **Total** | **41** |

## Path Extremes

**Shortest path:** ~10 nodes (e.g., Clear skies → Internal → Team player → Contribution → Altrocentric)

**Longest path:** ~14 nodes (with mixed/hard day + every axis going deep)

**Unique leaf combinations:** 3 (locus) × 3 (orientation) × 3 (radius) = **27 possible summary permutations**
