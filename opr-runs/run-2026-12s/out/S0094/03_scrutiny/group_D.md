# Group D: Electrical tunability of hybridization

### D-01: Brown-Zak oscillations confined between the stripe peaks

**Check.** Fig. 3a-c (manual D1, 2 K) shows BZ lines across n = ±6×10^11 cm^-2 at D = 0, and at D/ε0 = 0.3 and 0.65 V/nm the lines sit between two bright conductivity bands at |n| ≈ 1-2×10^11 cm^-2 (read from plot). The arrows at flux 1/2, 1/4, 1/6 appear at the same B in the three panels, so the moiré period does not change with D. The observation is shown in one device only (P-20).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3 shows BZ lines confined between the stripe peaks at fixed B positions.

### D-02: Falling hybridization explains weaker BZ oscillations

**Claim (verbatim).** "We also note that the interlayer hybridization generally decreases with increasing displacement field (inset of Fig. 3b), which explains why Brown-Zak oscillations become less pronounced at higher D." (p. 7)

**Internal evidence.** The inset of Fig. 3b is a calculation: ⟨h⟩ averaged over |n| < 2×10^11 cm^-2 falls from 0.225 ± 0.003 at D ≈ 0 to 0.165 ± 0.003 at 0.65 V/nm (read from plot; recalibrated on the tick marks in Phase 7), a change of 27 ± 2 %, on a y-axis whose labelled ticks span only 0.17-0.23. The paper itself adds that "their detailed visibility also depends on the local flatness of the magnetic Bloch bands" (p. 7) and that the layers become polarized at high D (Fig. 2f,h). h is not measured. A 27 % change in a calculated overlap is a modest tuning against the large change in the BZ visibility between Fig. 3a and 3c.

**Literature.** [40] is cited for the dependence of BZ visibility on band flatness; not opened.

**Alternatives.** (1) Layer polarization and mismatch of the two layers' Fermi surfaces, which h includes in the model; (2) magnetic-band flatness, acknowledged; (3) a loss of homogeneity at high D (gate leakage and screening). The model attributes the effect to h; the three effects are not separated.

**Standard practice.** A quantity that is calculated and used as the explanation needs an independent measured counterpart (P-29). Not shown in the main text; Supplementary Note 6 (magnetic focusing) was not available.

**Strongest reading.** The calculated overlap decreases with D, in the same direction as the observed fading of BZ lines; this is consistent with, but is not shown to cause, the fading.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a-c and inset, Fig. 2f, p. 7
- **Would settle it:** the BZ amplitude at flux 1 against D, with the calculated h plotted on the same axis, and a second measured layer-resolved quantity.
- **Summary:** direction matches; the cause is a calculated quantity that is not measured.

### D-03: Hybridization tuned at fixed periodicity; roles disentangled

**Claim (verbatim).** "This twist-with-a-spacer architecture reduces interlayer coupling, such that moiré hybridization can be tuned with a modest displacement field without changing moiré periodicity, allowing us to disentangle the roles of those parameters in miniband formation." (Abstract)

**Internal evidence.** What is shown: in one device (manual D1), D changes the n-D resistance maps (Fig. 2a), the Hall maps (Fig. 2b) and the BZ lines (Fig. 3), while the BZ field positions do not move (Fig. 3); the model attributes the changes to the interlayer hybridization h (Fig. 2f; ED4d-f). The reduction of coupling by a monolayer spacer is shown by the model (C-01: 5 meV against 110 meV) and by the observation that moiré effects appear at 0.18°, not by a measurement of the coupling. What is not shown: (a) a measured h or any independent measure of coupling (D-02); (b) a change of h larger than 27 % (0.225 to 0.165, Fig. 3b inset) over the range of the experiment, where "tuned" is the paper's word; (c) a variation of θ at fixed D in one device, so that periodicity and hybridization are varied in turn; devices with different θ (0.16°-0.42°) differ in other ways; (d) D acting on hybridization alone: D also changes the carrier distribution between layers, the offsets of the Dirac points and the Landau-level crossings (the honeycomb patterns in Fig. 3b,c). "Disentangle" is carried out in the calculation, by adding terms in ED4d-f, not by experiment; the Conclusions say so ("By combining transport measurements with theoretical calculations, we disentangle the respective roles", p. 8), the abstract does not.

**Literature.** The G/hBN/G tunnelling literature [25] shows momentum-conserving tunnelling controlled by twist and bias; the present claim concerns minibands, for which a separate experiment with an hBN spacer reports side peaks and a field-dependent coupling [C-007], and a theory paper discusses the same parameter space [C-008].

**Alternatives.** The same transport changes follow from a purely electrostatic redistribution of carriers between layers acting on an unchanged moiré potential (ED4d,e show what electrostatics alone and electrostatics plus hybridization give); the model separates them, but the data are compared with the full model only.

**Standard practice.** To separate two parameters experimentally, vary one with the other fixed, on the same or on matched devices, and show a measured proxy of each (P-8, P-29). One of them (D at fixed θ) is varied, in one device; the other is not.

**Strongest reading.** At fixed θ, D changes the transport and BZ visibility in the way a rigid-lattice calculation attributes to a reduction (by about 27 % in the window |n| < 2×10^11 cm^-2) of a calculated interlayer overlap; periodicity is unchanged. The separation of the roles of hybridization and periodicity is made in the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 3, ED4d-f; C-007; C-008
- **Would settle it:** the same device at two or more angles (or two devices of known θ) with D scanned, and a measured proxy of the coupling.
- **Summary:** D-dependence at fixed period is shown; "tuned hybridization" and "disentangled" are properties of the calculation.

### D-04: Hybridization belt at |D|/ε0 ≤ 0.13 V/nm

**Claim (verbatim).** "The map of hybridization h in Fig. 2f closely follows the inverse DoS in Fig. 2d, but also reveals a distinct belt of enhanced hybridization around |D|/ε0 ≤ 0.13 V/nm, coinciding with the region of increased Rxx in Figs. 2a,d." (p. 7)

**Internal evidence.** The inverse DoS is Fig. 2c; the text cites "Fig. 2d" (Rxx of CVD D2), a cross-reference slip. In Fig. 2d the bright Rxx region around n ≈ 0 spans D ≈ ±0.15 ± 0.03 V/nm (read from plot), compatible with 0.13. In Fig. 2a the Rxx maximum at negative n extends over the whole D range shown, with a faint belt around D = 0; no edge at 0.13 V/nm can be read from it. The belt in Fig. 2f is a modulation of h between 0.08 and 0.27 (colour bar).

**Literature.** none needed.

**Alternatives.** Speculation (assumption: the electrostatic model of ED4d captures the layers' neutrality points; sensitivity: if it does not, the belt could be purely electrostatic): at D = 0 the neutrality points of the outer layers coincide, so a belt of high resistance near D = 0 is expected without hybridization (ED4d shows a bright central feature already).

**Standard practice.** Compare the width of the belt in D with the model in more than one device (P-23).

**Strongest reading.** In the CVD device D2 the Rxx belt width agrees with 0.13 V/nm within the reading uncertainty; in D1 it cannot be read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,c,d,f, p. 7
- **Would settle it:** the half-width in D of the zero-field resistance belt at the neutrality point, for D1 and D2, against the model.
- **Summary:** agreement is visible in CVD D2 only; the text cites Fig. 2d for the 1/DoS map (Fig. 2c).

### D-05: "Unique feature of our system"

**Claim (verbatim).** "We find that a strong and gate-tunable hybridization between the twisted layers, which is challenging to achieve in other small-angle twisted devices, is a unique feature of our system." (p. 6)

**Internal evidence.** No other device or calculation for a conventional small-angle TBG is shown with the same h. The paper's own value of the coupling is 25 times smaller than in direct contact (C-01), and the change of h with D is 27 % (D-02), so "strong" has no reference. The statement about other devices is not supported by a source.

**Literature.** Displacement-field control of layer polarization and hybridization in TBG and double-bilayer devices is widely studied; none of it is cited here for the comparison. Not opened.

**Alternatives.** none needed; the statement is a comparison without a second arm.

**Standard practice.** A comparison needs the quantity computed or measured for the comparison system (P-6).

**Strongest reading.** In this system a calculated hybridization changes with D; whether this is harder to achieve elsewhere is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2f
- **Would settle it:** h of conventional small-angle TBG computed with the same definition and plotted against D.
- **Summary:** a comparative claim with no comparison.

### D-06: Magnetic focusing in Supplementary Note 6

**Check.** The evidence is in Supplementary Note 6, which was not supplied and is not in the arXiv ancillary files. The verdict cannot be given.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** Supplementary Note 6.
- **Summary:** the evidence is in an unavailable supplementary note.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
