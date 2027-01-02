# Group B: Electronic-structure calculations

### B-01: DFT confirms tilted Weyl points

**Claim (verbatim).** "in excellent agreement with our DFT calculations, which confirm the existence of tilted Weyl points arising from crossings of nearly three-dimensional (3D) flat-bands" (Abstract; Results p. 4; Fig. 1a; SI S7-S8; Figs. S12-S15)

**Internal evidence.** The Wilson loops (Fig. S12) and Fermi arcs are a calculation at a = 6.13 Å, which A-02 does not support. The paper's own scan (Fig. S15b) shows a gap of roughly 33 meV at 5.80 Å and still about 22-28 meV at 5.83-5.89 Å, closing only near 6.00 Å; Fig. S14 states that at 5.8 Å the Weyl points lie 0.9 eV below EF. Text places the points along L-W; Figs. S12 and S13 draw them on a W-Γ-W' path. Bands in Fig. S12a disperse by more than 0.2 eV, so 'nearly flat' is not evident there.

**Literature.** Sakai et al. find a nodal web around L, gapped by spin-orbit coupling, at a = 5.80 Å [C-001].

**Alternatives.** At the measured lattice constant the crossing is gapped (the paper's own Fig. S15).

**Standard practice.** Convergence and sensitivity to lattice constant reported; structure relaxed or experimental value verified. (P-9, P-15)

**Strongest reading.** At an expanded cell of 6.13 Å, the authors' calculation gives band crossings identified as Weyl points. It does not show them in these crystals.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S15b; paper: Fig. S14; C-001
- **Would settle it:** A verified lattice constant and a calculation at it.
- **Summary:** Weyl points appear only for an expanded cell; at the about 5.85 Å indicated by the paper's own TEM, its own strain scan shows a gap.

### B-02: Calculated AHC reaching 2200 S/cm

**Claim (verbatim).** "We find that such flat-band-derived Weyl points, when lying in proximity to the Fermi level, can generate a giant AHC up to 2200 S/cm" (Results, p. 4; Fig. 1a; Fig. S13a)

**Internal evidence.** The digitised Fig. S13a peak is about 2150 S/cm at 15.8 meV with a full width at half maximum of about 4.4 meV (the text says the maximum is at 18 meV). Away from the two narrow peaks the curve is near 0-100 S/cm, including 37 S/cm at E = 0.

**Literature.** No source needed for what the figure shows.

**Alternatives.** k-mesh and smearing effects on a 4 meV feature.

**Standard practice.** State the convergence with k-mesh for such a narrow peak. (P-15)

**Strongest reading.** For the 6.13 Å cell the calculation has a narrow peak near 2100 S/cm at about 16 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S13a
- **Summary:** The computed peak is shown, about 2100 S/cm and about 4 meV wide, for the 6.13 Å cell.

### B-03: Highest intrinsic AHC reported to date

**Claim (verbatim).** "we obtain the highest intrinsic anomalous Hall conductivity reported to date, reaching 2200 S/cm" (Summary, p. 10)

**Internal evidence.** No survey is offered. Fig. S5 compares measured AHC of many compounds, not calculated maxima, so it does not support the priority claim.

**Literature.** A screen of 266 ferromagnets reports calculated values from -2051 to 2040 S/cm [C-007], comparable to the claimed peak before any search for larger ones.

**Alternatives.** None.

**Standard practice.** A literature comparison, and the Fermi level at which each value is quoted. (P-13)

**Strongest reading.** The computed peak is among large calculated values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Summary, p. 10; C-007
- **Would settle it:** A documented survey.
- **Summary:** No survey is given, and comparable calculated values exist.

### B-04: Fermi level fixed at 11 meV, on the Weyl points

**Claim (verbatim).** "we infer that the Fermi energy in the CVT‐grown D0₃–Fe₃Ga single crystals is at EF = 11 meV, lying almost exactly at the Weyl points" (SI S1; Fig. S13)

**Internal evidence.** In Fig. S13a the line labelled 11 meV is drawn at about 14.2 meV. The digitised curve gives about 200 S/cm at 11 meV, about 1300 at 14 meV and 1400 at the drawn line (14.25 meV), so the stated Fermi level does not reproduce 1400 S/cm. A slip in the label (14 for 11 meV) would remove that mismatch but not the circularity; Fig. S13b puts the Weyl points at about 11-12 meV, not at 14. The method fits EF to the measured AHC and then cites EF as agreeing with it. 1400 S/cm is met on both flanks of a narrow peak, and no independent probe (ARPES, quantum oscillations, specific heat) is given.

**Literature.** None needed.

**Alternatives.** Any EF, if the measured AHC has another origin or the cell differs.

**Standard practice.** EF from an independent measurement. (P-15)

**Strongest reading.** No value of EF is determined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S13a
- **Would settle it:** ARPES or quantum oscillations.
- **Summary:** At 11 meV the paper's own curve gives about 200 S/cm, not 1400; the plotted line sits near 14 meV, and EF is fitted to the quantity it explains.

### B-05: AHC in excellent agreement with DFT

**Claim (verbatim).** "accompanied by the emergence of giant intrinsic anomalous Hall conductivity (AHC), in excellent agreement with our DFT calculations" (Abstract; Figs. 2b, S13a)

**Internal evidence.** The calculated intrinsic sigma(T) follows from Fig. S13a by weighting with -df/dE, the expression of SI S1. Digitised and convolved, with EF at the drawn line (14.25 meV): 1400 S/cm at 2 K, 570 at 50 K, 330 at 100 K, 160 at 300 K (EF = 11 meV: 200, 460, 310, 170). No EF from -40 to +60 meV gives more than about 170 S/cm at 300 K. The measured value is about 1200-1400 S/cm at 2, 100 and 300 K (Figs. 2a-b, S5). At 300 K, kT = 26 meV, six times the peak width. Agreement at 2 K is by construction (B-04).

**Literature.** Sakai et al. measured a Hall conductivity of several hundred S/cm, about 600 in the compilation of [C-006], against about 1200 calculated [C-001].

**Alternatives.** A broad Berry-curvature background or extrinsic terms could give a T-independent value; the calculated narrow peak cannot.

**Standard practice.** Compare the calculated temperature dependence, not one fitted energy. (P-15, P-3)

**Strongest reading.** One number at 2 K can be matched by choosing EF.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. S13a; paper: Figs. 2a-b, S5; paper: SI S1
- **Would settle it:** A calculation at the measured cell whose sigma(T) follows the data.
- **Summary:** The paper's own calculated curve predicts about 160 S/cm at 300 K; about 1200 S/cm is measured.

### B-06: Largest transverse thermoelectric factor

**Claim (verbatim).** "this system exhibits the largest reported transverse thermoelectric conductivity factor to date, exceeding 500 A/(m·K)—over 100 times greater than the highest values previously documented" (Summary, p. 10)

**Internal evidence.** No Nernst measurement, no calculation, no method and no figure of alpha_xy appear anywhere in the paper or its supplement.

**Literature.** Sakai et al. report a transverse thermoelectric conductivity of about 5 A/(K m) for Fe3Ga, and a computed maximum of 3.0 [C-001]. The claimed value is 100 times the former.

**Alternatives.** A unit or factor slip.

**Standard practice.** A stated calculation with the Mott or finite-T Berry-curvature formula, or a measurement. (P-1, P-13)

**Strongest reading.** Nothing on this quantity is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Summary, p. 10; C-001
- **Would settle it:** Deleting it, or showing alpha_xy(E,T).
- **Summary:** No calculation or measurement of this quantity is presented anywhere.

### B-07: Earlier flat band 74 meV below EF

**Claim (verbatim).** "Recently, a nearly 3D flat-band in D03-phase Fe3Ga has attracted great attention, which is estimated to lie only 74 meV below the Fermi level" (Introduction, p. 3)

**Internal evidence.** Citation only.

**Literature.** Sakai et al. place the nodal web above the calculated Fermi level: E about +74 meV [C-001].

**Alternatives.** None.

**Standard practice.** Check the sign. (P-14)

**Strongest reading.** The web is about 74 meV above the calculated EF; the source's fit to its data places the sample's Fermi level there, so it does not put the band 74 meV below the Fermi level either.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Correcting the sign.
- **Summary:** The cited work places the web 74 meV above, not below, the Fermi level.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-05
- Registry changes made in this phase: none
