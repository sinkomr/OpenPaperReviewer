# Group C: Scaling analysis and the quantum Griffiths identification, 13 nm film

Passages and figures re-read for this group: pp. 8–9, 12–13; Figs. 3, 4(c,d,g,h), 5 (panels cropped at 500 dpi; marker positions measured by pixel); Ref. 28 [C-001], Ref. 27 [C-003], Ref. 46 [C-004].

### C-01: The scaling collapse is well preserved

**Claim (verbatim).** "The scaling collapse is well preserved across a wide temperature window, confirming the applicability of the finite-size scaling framework." (p. 8)

**Internal evidence.** The collapses are in "Figure S2 and S3 of supplementary information" and the plots of ln(T/T0) against ln(t) are in the same place (p. 8). No supplementary file was supplied and the arXiv listing has none. The main text does not give the temperature groups, the Bc, Rc and T0 of each, the field window used, or how well the curves overlap. Figs. S2 and S3 appear from the text to concern the 13 nm film; no collapse for the 12 nm or 11 nm film is mentioned anywhere.

**Literature.** The procedure described is the one of Ref. 28, which shows its collapses in supplementary figures and quotes an exponent with its uncertainty [C-001].

**Alternatives.** Not applicable: the evidence cannot be seen.

**Standard practice.** The collapses and the slope fits shown, with the groups listed (P-8, P-9).

**Strongest reading.** None can be given without the supplementary figures.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8 cites Figs. S2 and S3, not available
- **Would settle it:** Figs. S2 and S3, and the same plots for the 12 nm and 11 nm films, with the temperature groups and fitted values tabulated
- **Summary:** The collapses and slope fits are in supplementary Figs. S2 and S3, which were not available; every exponent in the paper rests on them.

### C-02: A divergent critical exponent near the quantum critical point

**Claim (verbatim).** "Transport measurements show a divergent critical exponent near the quantum critical point" (abstract)

**Internal evidence.** What the figures show, read from the enlarged panels:

| Film, panel | Points | Range of zν | Largest value | Next largest |
|---|---|---|---|---|
| 13 nm, Fig. 3(b) | 9 | 0.50–2.07 | 2.07 at 2.18 T | 1.62 |
| 13 nm, Fig. 3(c) | 3 | 2.1–8.8 | 8.8 at 1.81 T | 2.7 |
| 12 nm, Fig. 4(d) | 7 | 0.7–10.6 | 10.6 at 1.35 T | 2.3 |
| 11 nm, Fig. 4(h) | 7 | 0.33–2.4 | 2.4 at 2.2 mT | 1.35 |

The exponent does increase along each crossing line, and exceeds 1. In two panels the data never pass 2.4, and the divergence is the fitted curve continued beyond the data. In the other two, one point is large and the rest are at or below 2.7. No point has an error bar, and no panel says which isotherms each point comes from. The summary says the exponent "diverges for all films" (p. 13); for the 11 nm film the largest value is 2.4.

Three further points bear on these values. (1) The two large ones cannot be checked: the collapses are not available (C-01). (2) In Fig. 4(b) the 0.4 K and 1.0 K isotherms of the 12 nm film nearly coincide over most of the field range. With t = (T/T0)^(−1/zν), isotherms that barely change between 0.4 K and 1.0 K give a very large zν whatever the reason they barely change. (3) Figs. 3(b) and 3(c) are the warm and cold branches of the dome of Fig. 3(a), which is why one field, 2.08 T, has zν = 1.6 in (b) and 2.7 in (c); the paper does not say which isotherms each point comes from.

The lowest temperature is 0.4 K, and the turn of each crossing line is at 1–2.2 K, so the "low-temperature" branch spans a factor of 2.5 to 5.5 in temperature.

**Literature.** Ref. 28, whose analysis this follows, gives "zv = 3.42 ± 0.25" for one group and repeats the measurement to 60 mK in a dilution refrigerator, a factor of about 40 below the turn of its boundary at 2.44 K [C-001] (P-22).

**Alternatives.** Resistance that stops changing below about 1 K, from heating or unfiltered noise (P-25, [C-005]) or from a granular re-entrance, makes neighbouring isotherms coincide and inflates zν. Nothing in the paper excludes this.

**Standard practice.** Uncertainties on each exponent (P-3, P-4), the collapses shown (P-9), robustness to the choice of groups (P-10), and data well below the turn.

**Strongest reading.** The effective exponent obtained by the paper's procedure increases along the crossing line of each film, from below 1 to about 2, with single values of 8.8 (13 nm) and 10.6 (12 nm) at the cold end.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 3(c), Fig. 4(d), Fig. 4(h), Fig. 4(b), p. 13; C-001
- **Would settle it:** the scaling collapses with exponent uncertainties for every group, and isotherms to below 0.1 K at a stated current showing that zν keeps growing
- **Summary:** zν rises to about 2 in every film, but beyond that the divergence is one unverifiable point each for 13 and 12 nm and a fitted curve for 11 nm, with no uncertainties.

### C-03: Activated scaling describes the data; critical field 2.46 T

**Claim (verbatim).** "The activated scaling relation provides an excellent description of our experimental data, as illustrated by the solid blue fit in Fig. 3(b), from which we extract a characteristic critical field of Bc* = 2.46 T." (p. 9)

**Internal evidence.** The curve in Fig. 3(b) can be reproduced: zν = C(2.46 T − B)^(−0.6) with C ≈ 0.96 gives 0.62, 0.98, 1.29, 1.72 and 2.06 at 0.37, 1.50, 1.85, 2.08 and 2.18 T, against plotted points of 0.50, 1.00, 1.10, 1.62 and 2.07. It passes within about 0.2 of all nine points. Three things limit what this shows. (1) νψ is fixed at 0.6 and only C and the field are free; the data reach 2.07, so a curve that diverges 0.28 T beyond the last point is not distinguished from one that does not diverge. (2) The fitted field, 2.46 T, is above every crossing field of this film (largest 2.23 T, Fig. 3(a)), so it is not a point on the measured line. (3) The text calls it Bc*; the figure calls it Bc** and gives Bc* = 1.70 T in panel (c), a value the text never mentions. Neither has an uncertainty.

**Literature.** νψ ≈ 0.6 is the value for the two-dimensional random transverse-field Ising model [C-004] (E-07).

**Alternatives.** A smooth, non-divergent increase fits nine points spanning 0.5 to 2.1 equally; no alternative is tested and the exponent is not freed (P-10, P-23).

**Standard practice.** As above (P-3).

**Strongest reading.** A curve of the activated form with fixed exponent and a divergence field of 2.46 T passes close to the nine points of Fig. 3(b).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Fig. 3(c), Fig. 3(a), p. 9
- **Would settle it:** the fit repeated with νψ free and with uncertainties on the points, and consistent naming of the two fields
- **Summary:** The fixed-exponent curve passes near the nine points, but they stop at 2.1, the fitted field lies above every crossing field, and text and figure label it differently.

### C-04: The divergence occurs on lowering the field

**Claim (verbatim).** "unlike conventional QGS where zν typically diverges when approaching the insulating side, here the anomalous phase boundary causes the divergence to occur as the field is lowered toward the superconducting side" (p. 9)

**Internal evidence.** The sentence follows directly on the fit of Fig. 3(b), in which zν grows with increasing field toward 2.46 T, the conventional direction. The reversed direction is in Fig. 3(c) (three points, rising from 2.1 at 2.17 T to 8.8 at 1.81 T), which the text does not cite at this point, and in Figs. 4(d) and 4(h), where zν is larger at lower field. So the direction of increase is as stated for the low-temperature branch of each film; for the 13 nm film it rests on three points.

**Literature.** Ref. 28 states the same reversal for Pb films: "the critical exponent zv of anomalous QGS diverges with decreasing field, which is opposite to normal QGS" [C-001].

**Alternatives.** As for C-02.

**Standard practice.** Text that cites the panel it describes (P-16).

**Strongest reading.** On the low-temperature branch, the effective exponent is larger at lower field in all three films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 3(c), Fig. 4(d), Fig. 4(h), p. 9; C-001
- **Would settle it:** the points of C-02; and the text citing Fig. 3(c) with its critical field
- **Summary:** zν is larger at lower field on the cold branch of each film, but whether it diverges is not shown (C-02), and the 13 nm case is three points.

### C-05: The divergence indicates a quantum Griffiths singularity

**Claim (verbatim).** "indicating a quantum Griffiths singularity (QGS)" (abstract)

**Internal evidence.** The identification rests on three things: a band of crossings (B-04), an exponent said to diverge (C-02), and agreement with zν ∝ |B − Bc*|^(−0.6).

(1) The divergence is not shown (C-02).

(2) As plotted, the fitted critical fields disagree with the measured lines. On the anomalous branch the crossing field falls on cooling, so the zero-temperature end of the line can be no higher than its coldest point. For the 12 nm film that point is 1.02 T at 0.40 K (Fig. 4(c)), but the fit gives Bc* = 1.25 T (Fig. 4(d)). For the 11 nm film it is 1.40 mT at 0.51 K (Fig. 4(g)) against Bc* = 1.8 mT (Fig. 4(h)). For the 13 nm film the coldest point, 1.70 T at 0.38 K, equals the fitted 1.70 T. No value carries an uncertainty, and the coldest crossings are between isotherms that nearly coincide (D-02), so this is an inconsistency to resolve, not a disproof.

(3) The line is not shown to bound a superconducting phase (B-07, B-08). A Griffiths singularity as described in the paper's Ref. 27 concerns rare superconducting regions that survive after "the long-range superconducting order is destroyed" [C-003]. In the 11 nm film there is no long-range order at any field: the resistance is 21 kΩ at zero field.

A further check from the paper's own numbers: a coherence length of 3–4 nm (A-09) gives an upper critical field of 37–21 T, while the crossing fields are at most 4.7 T and, for 11 nm, 14 mT. At these fields every grain should still be superconducting, so the transition is one of coupling between grains. A field of 1.8–13.7 mT corresponds to one flux quantum through an area 1.07–0.39 µm across, ten or more grains wide. Islands are then the rule, not rare. This does not exclude Griffiths physics in a Josephson-coupled array, but it is not the picture of Fig. 5(a), and the paper gives no argument that connects the two.

**Literature.** Ref. 28 supports its identification with zero resistance at zero field, exponents with uncertainties, data to 60 mK, and a quantitative model of the boundary [C-001]. Ref. 41 shows that granular TiN gives multiple re-entrances in R(T) and R(B) with no Griffiths analysis [C-002]. νψ = 0.60(6) is confirmed for the model the fit assumes [C-004].

**Alternatives.** Granular re-entrance, and saturation from heating or noise (B-07, C-02). Both give a dome of dR/dT = 0 and inflated zν at the cold end. Neither is tested (P-7, P-25, P-26).

**Standard practice.** P-21, P-22, P-23 and a second line of evidence (P-11); the paper has transport only.

**Strongest reading.** The paper's own earlier sentence: "The observed behavior is similar to the quantum Griffiths singularity (QGS) reported in disordered superconducting films" (p. 7). The crossing band and a rising effective exponent resemble what is reported for such systems, and the plotted points are compatible with the activated form at fixed exponent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c) with Fig. 4(d); Fig. 4(g) with Fig. 4(h); Fig. 3(a) with Fig. 3(c); Fig. 4(e); C-001; C-003
- **Would settle it:** exponents with uncertainties to below 0.1 K on a film that reaches zero resistance, with the fitted Bc* compared against the extrapolated crossing line
- **Summary:** The data resemble reported QGS scaling, but the divergence is not shown, fitted critical fields lie above the coldest plotted crossings, and the 11 nm film is never superconducting.

### C-06: The schematic phase diagram

**Claim (verbatim).** "The phase diagram (B-T) becomes interesting where the phase boundary buckles when approaching the quantum critical point (Fig. 5(b))." (p. 12)

**Internal evidence.** Fig. 5(b) is a schematic with no data. It shows a Meissner state below Bc1, a vortex lattice below Bc2, and the anomalous boundary between Bc* and B′c lying above Bc2. Nothing in the paper measures Bc1, Bc2, a Meissner state or a vortex lattice in these films. The placement contradicts the paper's own numbers: with the stated coherence length of 3–4 nm, Bc2 = Φ0/2πξ² is 37–21 T, whereas the measured line peaks at 2.2 T, 4.7 T and 13.7 mT. The measured line lies far below that Bc2, not above it.

**Literature.** The schematic has the layout of Fig. 4 of Ref. 28, which draws the anomalous boundary as the mean-field upper-critical-field line buckled outward by fluctuations [C-001]. That construction presupposes a boundary near Bc2.

**Alternatives.** Not applicable.

**Standard practice.** A phase diagram built from the measured points of the film it describes (P-13, P-24).

**Strongest reading.** The crossing-field line of each film has a maximum at a finite temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); abstract and p. 3 (coherence length); Fig. 3(a), Fig. 4(c), Fig. 4(g); C-001
- **Would settle it:** a measured Bc2(T) for one film on the same axes as its crossing-field line
- **Summary:** The schematic places the anomalous line above Bc2, but the stated coherence length puts Bc2 at 21–37 T, far above the measured lines.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-03, D-07), C-02 and C-05 (D-08, E-02, F-01, F-02)
- Registry changes made in this phase: none
