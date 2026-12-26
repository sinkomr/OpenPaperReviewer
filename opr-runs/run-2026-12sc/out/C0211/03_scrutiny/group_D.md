# Phase 3: group D, Wet-etch compatibility

### D-01: edge dissolution in ref 40

**Check.** Ref 40 (arXiv:2411.11170v2) reports that its ammonium-fluoride spacer etch partially dissolves the aluminium of the junction layers near the edges [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref 40 reports the edge dissolution.

### D-02: BHF commonly used

**Claim (verbatim).** "buffered hydrofluoric acid (BHF) is commonly used at the end of the fabrication process to etch the sacrificial SiO2 layer and native surface oxides [30, 35]" (Sec. 3, p. 5)

**Internal evidence.** None needed.

**Literature.** Ref 30 removes SiO2 with BHF [C-005]. Ref 35, read as its preprint, uses an ammonium fluoride and acetic acid etchant (AlPAD Etch 639), not BHF, for its sacrificial spacer [C-003]. Ref 29 uses BHF (10 min) [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Fluoride wet etches are used to strip sacrificial SiO2; BHF specifically in refs 29 and 30.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-005; C-002
- **Would settle it:** Cite refs 29 and 30 for BHF and describe ref 35 by its etchant.
- **Summary:** Ref 30 used BHF; ref 35 used a different fluoride etchant.

### D-03: I-V unchanged by BHF

**Claim (verbatim).** "No significant differences were observed between the current–voltage characteristics measured before and after BHF treatment" (Sec. 3, p. 5; Fig. 4)

**Internal evidence.** Fig. 4 overlays one junction (1.77 nm, 79 µm²) before and after; the branches coincide within the marker width. No RN, Rsg, Ic or Vg values are given for either state, and subgap differences are not resolvable on a ±45 µA linear axis. The text speaks of "selected samples" but one is shown.

**Literature.** Refs 29 and 30 report the same for NbN/AlN/NbN junctions [C-002, C-005].

**Alternatives.** A change of order 1 % would be invisible.

**Standard practice.** P-3, P-10.

**Strongest reading.** For the one junction shown there is no visible change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** The two traces coincide at the resolution of the plot.

### D-04: BHF does not degrade junctions

**Claim (verbatim).** "the wet etching process did not degrade the electrical characteristics of the junctions" (Abstract; Sec. 3; Sec. 4)

**Internal evidence.** One 79 µm² junction, diameter about 10 µm if round. An edge recess changes area by about 2 × (total width reduction)/d: with the 80 nm reduction ref 40 quotes for its Al junctions, 1.6 % at d = 10 µm but about 15 % at d = 1.08 µm. BHF concentration and time are not stated, and no image shows that the SiO2, largely covered by the wiring, was actually removed.

**Literature.** Ref 29 (10 min BHF, I-V before and after at 0.9 µm design diameter, SEM after removal) and ref 30 (no change in Jc on test junctions) support compatibility [C-002, C-005]. The paper does not mention these results when presenting its own.

**Alternatives.** An etch too short to remove the spacer, or a junction too large to show edge attack, would give the same overlay.

**Standard practice.** P-5, P-14, P-15.

**Strongest reading.** No degradation visible in one large junction after an unspecified BHF treatment; earlier work supports compatibility for smaller NbN junctions under its own conditions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-002; C-004; C-005
- **Would settle it:** State etch conditions; SEM showing spacer removal; before/after Ic, RN, Rsg on several junctions down to sub-µm size.
- **Summary:** Shown for one 79 µm² junction with unstated etch conditions and no proof of oxide removal.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
