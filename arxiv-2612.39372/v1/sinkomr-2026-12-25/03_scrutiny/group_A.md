# Phase 3: Group A, Context, design and fabrication

### A-01: Largest circuits to date

**Check.** [1] reports registers of about 809 thousand junctions at 1.33×10⁶ cm⁻² [C-001]; [25] speaks of about one million [C-003]. [2] and [3] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-003
- **Summary:** Opened sources give about 8.1e5 to one million junctions at 1.33e6 per cm².

### A-02: Size and density of the register

**Claim (verbatim).** "comprising 90 792 bits and 363 168 Josephson junctions (JJs) on 5 mm × 5 mm chips, with a circuit density of 4.17 × 10⁶ JJs/cm²" (Abstract; Sec. II.C; Sec. V)

**Internal evidence.** 90 792×4 = 363 168. Four junctions per 12×8 µm pitch give 4/(96×10⁻⁸ cm²) = 4.17×10⁶ cm⁻². 90 792×96 µm² = 8.7 mm², matching 2.8×3.1 mm. Fig. 5 shows the pattern at the last output after 181 584 timesteps.

**Literature.** [25] gives the same 12×8 µm pitch and 4.2×10⁶ cm⁻² for the design [C-003].

**Alternatives.** An output bypassing part of the register would not give the full delay.

**Standard practice.** Density is per cell pitch, excluding input/output circuits, which the paper says for the junction count (P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; paper: Fig. 5
- **Summary:** Counts and density follow from the geometry, and the full output shows the expected delay.

### A-03: Density ratio

**Check.** 300 µm²/96 µm² = 3.13. [16] and [1] both give 1.33×10⁶ cm⁻² for the earlier registers [C-002, C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I; C-002
- **Summary:** 4.17/1.33 = 3.13.

### A-04: Junction-count ratio against earlier registers

**Claim (verbatim).** "and 3.3 times the number of JJs of the shift registers previously used for flux trapping characterization." (Abstract)

**Internal evidence.** 363 168/108 500 = 3.35. The body and conclusion name [16] as the baseline.

**Literature.** [16] has six 4513-bit registers totalling 108 500 junctions [C-002]. The paper's own [1], titled as a flux-trapping diagnostic tool, reports registers of about 33, 65, 144 and 809 thousand junctions and studies flux trapping in them; only one of six of the largest chips was fully operational [C-001].

**Alternatives.** The abstract may mean only the [16] circuits; it does not say so.

**Standard practice.** A comparison should name its baseline (P-8).

**Strongest reading.** 3.3 times the junction count of the circuits of [16]. It is not marked headline: the title and results rest on the absolute numbers, and naming [16] repairs the sentence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; paper: Sec. II.C
- **Would settle it:** Naming [16] in the abstract as the baseline.
- **Summary:** True against the registers of [16]; reference [1] used registers of up to 809 thousand junctions for flux-trapping diagnostics.

### A-05: Process

**Check.** Stated consistently; [25] describes the same 250-nm SC1 register design [C-003]. [26] and [28] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; C-003
- **Summary:** A method statement consistent with the earlier design report.

### A-06: Openings and moats in the cell

**Claim (verbatim).** "we implemented small rectangular openings in the superconducting ground planes below and above inductors and AC transformers inside the cells to increase the self- and mutual inductances, and also used 500-nm-wide slit-type moats placed periodically between the rows of cells for flux sequestration." (Abstract; Secs. II.C, III)

**Internal evidence.** Fig. 3 shows white openings at inductors and transformers and moat bands between rows. The size of the inductance increase is not measured here; the claim states the purpose.

**Literature.** Not needed for the layout.

**Alternatives.** Not applicable.

**Standard practice.** Adequate (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Table I
- **Summary:** The layout figure shows the openings and the moats.

### A-07: Cell shrink beyond linewidth scaling

**Check.** Recomputed: 3.13 against 2.56.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I
- **Summary:** (0.4/0.25)² = 2.56, below 3.13.

### A-08: Moat row pitch and sharing

**Claim (verbatim).** "The slit-type 0.5-µm-wide moats run along the rows of cells on a 16-µm row pitch and are shared between four adjacent cells." (Sec. II.C, p. 3)

**Internal evidence.** Table I gives a cell pitch including moats of 12 µm × 8 µm. In Fig. 3 a moat band lies between every pair of rows, 8.1 ± 0.2 µm apart on the scale of the 12 µm arrow. The Fig. 3 caption says each moat is shared between six cells. A 36 µm moat with a 4 µm bridge (40 µm period) is also not a whole number of 12 µm cells.

**Literature.** Not needed.

**Alternatives.** "16 µm" might mean a two-row unit; the figure shows no alternation of rows with and without moats.

**Standard practice.** One geometry throughout (P-8).

**Strongest reading.** Moats lie between rows at about 8 µm pitch; the number of cells per moat needs stating.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3 and caption; paper: Table I
- **Would settle it:** The drawn moat length, bridge length and row pitch.
- **Summary:** Table I and Fig. 3 show an 8 µm pitch, and the caption says six cells.

### A-09: Moat area fraction

**Claim (verbatim).** "Slit-type moats occupy less than 2% of the circuit area." (Sec. II.C; repeated in Sec. V)

**Internal evidence.** With the caption's 36 µm moats and 4 µm bridges and the 8 µm pitch of Table I: (36×0.5)/(40×8) = 5.6% per ground plane. Even at the 16 µm pitch of the text it is 2.8%. The figure would be under 2% only if divided by the whole chip: about 8.7 mm²×5.6%/25 mm² = 1.9%, which is not the area the density is defined on.

**Literature.** [16] reports under 2% for 0.3 µm moats on its 15 µm pitch [C-002]; [27] gives 6.4% for 36 µm × 1 µm moats in a larger cell [C-005], consistent with the estimate here.

**Alternatives.** A different definition of circuit area (chip area) would rescue the number; the paper does not give one.

**Standard practice.** State the area ratio and its denominator (P-9).

**Strongest reading.** Moats take about 5–6% of the cell area. The measured density already includes it, so the conclusions on operation stand.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 3 and caption
- **Would settle it:** The moat area divided by the cell-array area, from the layout file.
- **Summary:** 0.5 µm moats on an 8 µm pitch cover about 5.6% of the cell area.

### A-10: First measurement of the resistively shunted register

**Check.** [25] ends by saying circuits with over 361 600 junctions "are currently in fabrication" [C-003]. No search for other earlier measurements was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** [25] presents designs only and says the circuits were in fabrication.

### A-11: Earlier evidence on slit moats

**Claim (verbatim).** "Extensive electrical characterization of over 130 registers using repeated thermal cycling as well as direct visualization of magnetic flux expulsion into the moats of various configurations [27] have shown that narrow slit-type moats are highly efficient in sequestering flux" (Sec. II.B)

**Internal evidence.** Imported.

**Literature.** [16] reports 138 registers measured and slit moats fully effective in multilayer conditions it specifies [C-002]. [27] finds slit moats the strongest mitigation per area below 1 µT, and also that moats alone do not remove all trapped flux in non-ideal films [C-005]. The 138 registers served mainly fabrication-spread measurements; not all were thermally cycled for trapping, as far as the passages read show.

**Alternatives.** Not applicable.

**Standard practice.** Adequate.

**Strongest reading.** Slit moats have been shown to be highly effective, not complete, in earlier SFQ5ee circuits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-005
- **Summary:** Both sources report that slit moats are effective at about microtesla fields.

## Group A summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none (the abstract's ratio sentence is split as A-03 and A-04 in the registry)
