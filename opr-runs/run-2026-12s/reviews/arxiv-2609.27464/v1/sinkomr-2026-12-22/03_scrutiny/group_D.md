# Group D: Device implications and significance

### D-01: Read directly from single transfer curves at fixed current criteria

**Check.** Fig. 5f shows both crossings; widths agree with the figure. One 2 um device of each at VDS 1 V, 300 K; no device statistics, so 'significantly' means numerically larger. The upper panel's x axis is offset from the labelled lower axis. Ref. 24, cited for the metric, reports VTR below 80 mV for crystalline-channel FETs with its own extraction scheme [C-005], so 0.61 V is not comparable with that benchmark without matching definitions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f; C-005
- **Summary:** Read directly from single transfer curves at fixed current criteria.

### D-02: Thickness, composition and mobility also differ, the DOS is not established, and SS does not show a larger trap density in IZO

**Claim (verbatim).** "This wider VTR directly reflects a broader transition region in the IZO device, which originates from its significantly higher subgap DOS" (p. 13)

**Internal evidence.** DOS is extracted at 2 K on Hall bars; VTR at 300 K on transistors; no model links them. SS at 300 K is lower for IZO (about 66) than for In2O3 (about 72 mV/dec) (Fig. 2c,d). The fixed 1e-6 A/um upper criterion needs more overdrive when mobility is about 3.4 times lower (A-02, A-03).

**Literature.** Ref. 24 attributes large VTR in amorphous oxide FETs to shallow traps and lists several sources [C-005].

**Alternatives.** Mobility, 8 vs 3 nm thickness, contacts, gate-voltage dependence of mobility.

**Standard practice.** Vary DOS with other factors fixed (P-7, P-8).

**Strongest reading.** The IZO device has a wider VTR; shallow traps may contribute.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d, Fig. 5f; C-005
- **Would settle it:** VTR corrected for mobility on thickness-matched films of varied disorder.
- **Summary:** Thickness, composition and mobility also differ, the DOS is not established, and SS does not show a larger trap density in IZO.

### D-03: Both field-effect and Hall mobility are several times higher in In2O3

**Check.** muFE 145.6 vs 42.4 and muHall 105.1 vs 39.1 cm2/Vs at 300 K. The comparison is between two materials of different composition and thickness, which the sentence as quoted does not contradict.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1g,h, Fig. 3c,e
- **Summary:** Both field-effect and Hall mobility are several times higher in In2O3.

### D-04: A narrower VTR is measured in one device pair

**Claim (verbatim).** "but also significantly reduces the supply voltage (VDD) because of the smaller transition region enabled by the much-suppressed subgap DOS" (Abstract)

**Internal evidence.** No circuit, VDD or delay measurement. VTR differs by 0.30 V (D-01). Cause: D-02.

**Literature.** Ref. 24 presents VTR as informing how far VDD can be reduced [C-005].

**Alternatives.** As D-02.

**Standard practice.** Demonstrate or estimate VDD at matched off-current and drive (P-10).

**Strongest reading.** This In2O3 transistor has a transition region 0.30 V narrower than this IZO transistor.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5f; C-005
- **Would settle it:** A VDD comparison at matched off and on current.
- **Summary:** A narrower VTR is measured in one device pair; VDD is not measured and the DOS cause is not shown.

### D-05: Two films differing in crystallinity, composition and thickness differ in behaviour

**Claim (verbatim).** "structural disorder critically influences the device operation in the subthreshold and transition regions of oxide semiconductor transistors" (Abstract)

**Internal evidence.** One material pair. SS is similar in both (Fig. 2c,d). Mobility, MR and VTR differ.

**Literature.** Ref. 24 names several sources of shallow traps in amorphous oxide FETs [C-005].

**Alternatives.** Zn content, thickness and interfaces.

**Standard practice.** Compare amorphous and crystalline films of the same composition and thickness (P-7), which the as-deposited/annealed In2O3 pair could provide.

**Strongest reading.** A crystalline In2O3 and an amorphous IZO device differ in low-temperature MR, mobility and VTR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 2, 4, 5; C-005
- **Would settle it:** As-deposited versus annealed In2O3 of equal thickness.
- **Summary:** Two films differing in crystallinity, composition and thickness differ in behaviour; disorder is not isolated.

### D-06: Priority cannot be established by the searches made

**Claim (verbatim).** "For the first time, we develop a subgap density of states (DOS) extraction method" (Abstract)

**Internal evidence.** Asserted.

**Literature.** A web search in this run found no earlier MR-based DOS extraction for oxide transistors; that is not proof of priority.

**Alternatives.** Not applicable.

**Standard practice.** A comparison with earlier MR analyses of localization in oxides.

**Strongest reading.** No earlier instance was found.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Abstract
- **Would settle it:** A systematic literature search by a specialist.
- **Summary:** Priority cannot be established by the searches made.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
