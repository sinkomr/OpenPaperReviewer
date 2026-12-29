# Claims registry

## Group A: Dataset and surrogate model

### A-01
- **Text (verbatim):** "The literature CPPP dataset comprises benchmark data (228 discharge-capacity and 191 cycle-retention records) and new data (43 discharge-capacity and 29 cycle-retention records)."
- **Location:** p. 4, Fig. 2A
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-02
- **Text (verbatim):** "Only 23 records involve five non-Na elements, and none contain more than five, whereas all twelve experimentally selected cathodes contain more than five (Table 1)."
- **Location:** p. 6, Fig. 2C, Table 1
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2C, Table 1
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-03
- **Text (verbatim):** "Including processing and protocol descriptors increased the mean cross-validation R2 of LaSAN from 0.49 to 0.87 for discharge capacity and from 0.67 to 0.88 for cycle retention."
- **Location:** p. 7, Fig. 3A
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3A; figs. S2, S3
- **Depends on:** A-01
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-21, P-25

### A-04
- **Text (verbatim):** "LaSAN achieves a mean R2 of 0.88 and MAPE of 5.8% for cycle-retention prediction (Fig. 3A), outperforming all competing approaches."
- **Location:** p. 8, Fig. 3A
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3A; figs. S4–S6
- **Depends on:** A-01
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-21, P-25

### A-05
- **Text (verbatim):** "On the representative validation split, the LaSAN models achieve R2=0.94 for retention and R2=0.98 for capacity (MAPE 2.6% and 7.9%, respectively)."
- **Location:** p. 8, Fig. 3B
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3B
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-22

### A-06
- **Text (verbatim):** "On external validation, the LaSAN models reach MAPE = 11.5% (29 new records in literature) and 4.8% (12 synthesized cathodes) for retention, and MAPE = 9.2% (43 new records in literature) and 5.2% (12 synthesized cathodes) for capacity."
- **Location:** p. 8, Fig. 3B, Table 1
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3B, Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-07
- **Text (verbatim):** "The CPP-based model ... generalizes to unseen samples."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3B, Table 1
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-25

### A-08
- **Text (verbatim):** "These consistently strong results on truly out-of-distribution (OOD) samples demonstrate that LaSAN effectively captures the underlying physical trends"
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table 1, figs. S7–S10
- **Depends on:** A-06
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-8, P-25

### A-09
- **Text (verbatim):** "We use an ensemble of high-performing LaSAN models to improve robustness and to provide uncertainty estimates for active learning."
- **Location:** p. 8, Table 1
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### A-10
- **Text (verbatim):** "when the same map was recomputed under the AI-selected CPP variables, the accessible high-score window expanded markedly and the landscape shifted upward, with the overall score increasing by 9%."
- **Location:** p. 8, Fig. 3C
- **Type:** model
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3C
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-11
- **Text (verbatim):** "In the SHapley Additive exPlanations (SHAP) analysis of the LaSAN model for the cycle retention (Fig. 4C), Cu stood out to show a strong positive contribution."
- **Location:** p. 12, Fig. 4C
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4C
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Search and selection

### B-01
- **Text (verbatim):** "Each closed-loop round screens ~250,000 candidates from a 20-trillion space."
- **Location:** Abstract; p. 9, Fig. 1A
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1A
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-02
- **Text (verbatim):** "The descriptor was designed to favor compositions with a predominantly single-phase P2 framework and the possibility of local cation rearrangement."
- **Location:** p. 20; Eqs. 1–5
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1–5
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### B-03
- **Text (verbatim):** "A phenomenological, structure-motivated atomic-structure propensity index (Ψ) narrows the high-performance set to ~400 candidates, from which four are synthesized for model updating."
- **Location:** Abstract; p. 9
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-22

### B-04
- **Text (verbatim):** "Near 90% predicted retention, the capacity increased from approximately 180 to 200 mAh g-1 between rounds 1 and 3 (Fig. 3D)."
- **Location:** p. 9, Fig. 3D
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3D; figs. S11–S13
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-18

### B-05
- **Text (verbatim):** "This progression, from the literature cluster to R1-4, then to R2-1, and finally to R3-4, shows a strategic exploration of the search."
- **Location:** p. 10, Fig. 3E
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3E
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-06
- **Text (verbatim):** "All twelve AI-selected cathode materials were synthesized as phase-pure P2-type structures, with their crystallinity and phase purity confirmed by X-ray diffraction analysis"
- **Location:** p. 10
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** figs. S15–S26, tables S1–S12
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-26

## Group C: Electrochemical performance

### C-01
- **Text (verbatim):** "Across three rounds, 10 of 12 AI-selected P2 cathodes surpass the Pareto front constructed from the collected literature data."
- **Location:** Abstract; p. 10, Fig. 3F
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3F, Table 1
- **References cited for it:** [8], [37], [38], [39], [40], [41]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-24

### C-02
- **Text (verbatim):** "R3-4 ... delivers a discharge capacity approximately 70% higher and 100-cycle retention approximately 155% higher than the best reported values in literature at the capacity-retention frontier."
- **Location:** p. 10, Fig. 3F
- **Type:** comparison
- **Tier:** 3, at or beyond established benchmarks
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3F
- **References cited for it:** [8], [38]
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-03
- **Text (verbatim):** "R3-4 simultaneously exceeded the highest predicted literature capacity (186.84 mAh g-1) and retention (91.76%), reaching 203.04 mAh g-1 and 98.85%, respectively."
- **Location:** p. 10
- **Type:** comparison
- **Tier:** 3, at or beyond established benchmarks
- **Headline:** no
- **Evidence offered in the paper:** fig. S27, Table 1
- **Depends on:** A-07
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "The best cathode delivers 203 mAh g-1 at 0.1 C"
- **Location:** Abstract; p. 12, Table 1, Fig. 4A
- **Type:** quantity
- **Tier:** 3, at or beyond established benchmarks
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4A, D
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-12, P-15, P-20, P-24

### C-05
- **Text (verbatim):** "98.9% retention after 100 cycles at 1 C"
- **Location:** Abstract; p. 12, Fig. 4B
- **Type:** quantity
- **Tier:** 3, at or beyond established benchmarks
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4B; figs. S31–S33
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-12, P-20, P-24

### C-06
- **Text (verbatim):** "0.009% average capacity decay per cycle over 4000 cycles at 20 C."
- **Location:** Abstract; p. 12
- **Type:** quantity
- **Tier:** 3, at or beyond established benchmarks
- **Headline:** yes
- **Evidence offered in the paper:** figs. S39–S40
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-12, P-20

### C-07
- **Text (verbatim):** "the Cu‑free sample delivered a higher initial specific capacity of 206.8 mAh g-1 (fig. S34), yet exhibited markedly inferior cycling stability"
- **Location:** p. 12, Fig. 4D
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4D; figs. S34, S35
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6, P-20

### C-08
- **Text (verbatim):** "The R3-4 electrode demonstrated high kinetic reversibility, regaining 95.2% of its original capacity upon returning to 0.5 C after high-rate test"
- **Location:** p. 12, Fig. 4E
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4E
- **Supplementary material:** not needed
- **Checklist items:** P-20

### C-09
- **Text (verbatim):** "This improved kinetics is corroborated by its higher Na+ diffusion coefficients, which were determined by galvanostatic intermittent titration technique (GITT), along with lower interfacial impedance relative to the Cu‑free"
- **Location:** p. 12
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** figs. S36–S38
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-20

### C-10
- **Text (verbatim):** "maintaining 70.2% capacity retention after 1200 cycles at 10 C, substantially higher than the 61.1% retention of the Cu‑free sample (Fig. 4F)."
- **Location:** p. 12, Fig. 4F
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4F
- **Supplementary material:** not needed
- **Checklist items:** P-20

### C-11
- **Text (verbatim):** "compares favorably with recently reported layered oxide cathodes (table S13)."
- **Location:** p. 12
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** table S13
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-24

### C-12
- **Text (verbatim):** "It exhibited a gravimetric energy density of 171.3 Wh kg-1 based on the total pouch mass (table S14)."
- **Location:** p. 12
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** table S14
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-15, P-24

### C-13
- **Text (verbatim):** "The full cell demonstrated a capacity retention of 94.2% over 300 cycles at 0.5 C, along with stable voltage profiles"
- **Location:** p. 12, Fig. 4G, H
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4G, H
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-24

### C-14
- **Text (verbatim):** "demonstrates remarkable cyclability, sustaining an unprecedented lifetime of 4000 cycles even at a high rate of 20 C."
- **Location:** p. 18
- **Type:** significance
- **Tier:** 3, at or beyond established benchmarks
- **Headline:** no
- **Evidence offered in the paper:** figs. S39–S40; table S13
- **Depends on:** C-06
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-12, P-14

## Group D: Structure of the fresh material

### D-01
- **Text (verbatim):** "For R3-4, the (002) and (004) diffraction peaks shift to lower angles (Fig. 5A), indicating a distinct expansion of the lattice along the c-axis"
- **Location:** p. 13, Fig. 5A
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5A
- **Supplementary material:** not needed
- **Checklist items:** P-26

### D-02
- **Text (verbatim):** "X‑ray diffraction combined with Rietveld refinement confirmed that the materials adopt a phase‑pure P2‑type structure"
- **Location:** p. 13, Fig. 5A
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** fig. S41, table S15, Fig. 5A
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6, P-26

### D-03
- **Text (verbatim):** "Cross-sectional HAADF-STEM imaging of the R3-4 cathode reveals periodic intra-particle heterogeneity, manifested as columns with distinct Z-contrast"
- **Location:** p. 14, Fig. 5C, D
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5C, D
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-04
- **Text (verbatim):** "Atomic-resolution STEM reveals Cu-rich coherent atomic layers"
- **Location:** Abstract; p. 14, Fig. 5E, H
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5E, F, H
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-20

### D-05
- **Text (verbatim):** "Geometric phase analysis (GPA) further reveals localized compressive lattice strain around the Cu-enriched atomic layers"
- **Location:** p. 14, Fig. 5G
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5G
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-18, P-28

### D-06
- **Text (verbatim):** "localized strain fields are consistent with pinning TMO2 slabs and suppressing irreversible phase transitions, providing a structural basis for long-life Na+ storage."
- **Location:** Abstract; pp. 14, 16
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5G, 7
- **References cited for it:** [27]
- **Depends on:** D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### D-07
- **Text (verbatim):** "Atomic-resolution EDS elemental mapping corroborates the homogeneous distribution of Mn, Ni, Fe, Al, and Zn"
- **Location:** p. 14, Fig. 5H, I
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5H, I
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group E: Charge compensation and structural evolution

### E-01
- **Text (verbatim):** "These observations establish the involvement of lattice oxygen in the electrochemical response."
- **Location:** p. 15, Fig. 6A–F
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6A–F
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-27

### E-02
- **Text (verbatim):** "Together, these results identify Ni, Fe, and lattice oxygen as contributors to charge compensation and indicate a limited direct redox contribution from Cu."
- **Location:** p. 15, Fig. 6G–I
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-03
- **Text (verbatim):** "both materials form a continuously evolving P2/O2 intergrowth structure via an intermediate OP4 phase, resulting in a reversible P2-OP4-P2 phase transition"
- **Location:** p. 16, Fig. 7A, C
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7A, C
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-04
- **Text (verbatim):** "R3-4 exhibits markedly suppressed structural distortion at 4.2 V, with a c-axis contraction (Δc) of 1.76% and unit-cell volume shrinkage (ΔV) of 1.71%, significantly lower than the 2.35% and 2.79% observed in Cu-free counterpart"
- **Location:** p. 16, Fig. 7B, D
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7A–D
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-18

### E-05
- **Text (verbatim):** "This attenuated structural response originates from the Cu-enriched atomic configuration, in which Cu-containing layers act as rigid pins that constrain slab gliding."
- **Location:** p. 16
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 7
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-06
- **Text (verbatim):** "The exceptional redox reversibility of R3-4 is confirmed by its nearly identical pristine and cycled spectra (Fig. 7E), and further supported by EXAFS analysis (Fig. 7F)"
- **Location:** p. 16, Fig. 7E–H
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7E–H
- **Supplementary material:** not needed
- **Checklist items:** P-20

### E-07
- **Text (verbatim):** "Direct observation via HAADF-STEM reveals that R3-4 retains a well-defined layered structure without microcrack formation even after prolonged cycling (Fig. 7I)."
- **Location:** p. 16, Fig. 7I
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7I, J
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-08
- **Text (verbatim):** "such architecture provides dual stabilization: preserving local coordination environments while enabling highly reversible anionic redox chemistry."
- **Location:** pp. 16–17
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 7
- **Depends on:** E-06, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group F: Significance

### F-01
- **Text (verbatim):** "this AI-enhanced conditional modeling approach coupled with hypothesis-guided filtering provides an interpretable and scalable paradigm for accelerated materials discovery"
- **Location:** p. 18
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** the campaign as a whole
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Title: "Ultra-high-capacity and Stable Cathodes…" | C-04, C-05, C-06 |
| Abstract 1: "Sodium-ion batteries are widely…" | background, no claim of the paper |
| Abstract 2: "Trial-and-error discovery is slow…" | background; tested in part by A-03 |
| Abstract 3: "A lifecycle-aware active-learning framework encodes…" | A-01, F-01 |
| Abstract 4: "The CPP-based model improves…" | A-03, A-07 |
| Abstract 5: "Each closed-loop round screens…" | B-01 |
| Abstract 6: "A phenomenological, structure-motivated…" | B-02, B-03 |
| Abstract 7: "Across three rounds…" | C-01 |
| Abstract 8: "The best cathode delivers…" | C-04, C-05, C-06 |
| Abstract 9: "Atomic-resolution STEM reveals…" | D-04, D-06 |
| Discussion: "We efficiently explored… validated ten cathodes" | C-01, F-01 |
| Discussion: "The candidate R3-4 delivers… unprecedented lifetime" | C-04, C-05, C-14 |
| Discussion: "Ni, Fe, and lattice oxygen participate…" | E-02, D-06, E-04, E-06 |
| Discussion: "lifecycle-aware prediction captures…" | A-03, A-08 |
| Discussion: "The Ψ index further provides…" | B-02 |
| Discussion: "Collectively, this AI-enhanced…" | F-01 |

## Reading list for Phase 4

Refs. 8, 37, 38, 39, 40, 41 (frontier points behind C-01 and C-02), 25, 36, 43.
