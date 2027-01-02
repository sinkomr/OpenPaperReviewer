# Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: KPFM; AFM topography/roughness; AFM contact-mode ironing.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available in usable form? | C-AVAILABILITY | p. 9 |
| P-2 | Does each potential and roughness value carry an uncertainty, propagated to ΔV and ΔC? | C-UNCERTAINTY | Table 1, Figs. 2-7 |
| P-3 | Is the KPFM calibration described and shown to be stable? | C-UNCERTAINTY | Eqs. 2-3 |
| P-4 | Is there a control where the effect should be absent (unironed MoS2, unironed Au)? | C-CONTROLS | Results |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. 2.6 |
| P-6 | Are processing steps (levelling, region choice) described and results robust to them? | C-PROCESSING | Sec. 2.2 |
| P-7 | Do conclusions match specific results? | C-EVIDENCE | Abstract, Sec. 3 |
| P-8 | Do samples, values and figures agree, and can numbers be recomputed from the figures? | C-CONSISTENCY | Figs. 1-7, Table 1 |
| P-9 | Is the unit of replication stated, and are selections (profiles, regions) disclosed? | C-STATISTICS | three samples |
| P-10 | Are KPFM mode, lift height, bias and environment stated, and stray-field/topography effects addressed? | ad hoc (Axt et al. 2018, C-001) | Sec. 2.2 |
| P-11 | Is the comparison made between co-located regions? | ad hoc (unverified judgement) | Figs. 1, 3, 5 |
| P-12 | Do roughness values depend on profile length, levelling and selection? | ad hoc (Nečas et al. 2020, C-010; abstract read) | Figs. 2, 4, 6 |
| P-13 | Are ironing force and scan parameters reported per sample and tied to the outcome? | ad hoc (Palai et al. 2023, C-003) | Sec. 2.2 |
| P-14 | Is flake identity and integrity checked after ironing (optical, Raman/PL)? | ad hoc (unverified judgement) | Sec. 2 |

No core card dropped. Extreme-value item of C-EVIDENCE: no established limit is exceeded.

## B. Reference triage

All 27 records match their DOIs (verify_citations.py, this run); no notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [25] Axt | KPFM artefacts | Sec. 2.2 | matches | medium |
| [17] Ochedowski | numbers on residue work function | Sec. 1.1 | matches | medium |
| [21] Rosenberger | ironing method | Sec. 1.2 | matches | medium |
| [23] Palai | force dependence | Sec. 1.2 | matches | medium |
| [22] Kim | bubble removal | Sec. 1.2 | matches | medium |
| [18] Jain, [19] Tilmann | transfer residues (premise) | Sec. 1.2 | matches | medium |
| [15] Sohn, [16] Pollmann | substrate dependence of potential | Sec. 1.1 | matches | medium |
| [27] Nečas | profile RMS caveat | Sec. 2.2 | matches | medium |
| [26] Markeev | HOPG reference | Sec. 2.2 | matches | low |

Background, low priority, all matching: [1]-[14], [20], [24].

Incomplete or placeholder citations: none.

Relevant work not cited: Khestanova et al., "Graphene bubbles on a substrate: universal shape and van der Waals pressure" (arXiv:1604.00086), on the shapes of blisters formed by trapped substances; relevant to telling interfacial blisters from surface residue.
