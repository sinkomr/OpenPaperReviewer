# Scrutiny, group B: XPS measurement and interface access

### B-01: Si reference

**Check.** The figure shows both values. The level is Si 2p3/2, mislabelled d3/2. The same group reports 99.46 and 0.67 eV for a pristine Si nanomembrane [C-003]; their differences (98.88 and 98.79 eV) disagree by 0.09 eV, which bears on C-01 (the values are from that preprint's text; its table assigns them differently).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured values shown; reproducibility addressed under C-01.

### B-02: overlayer thickness

**Claim (verbatim).** "Prior to the measurements, the Si-NM was thinned to ~188 nm by controlled RIE" (Results, p. 11 (also ~197 nm, p. 12; ~184 nm, p. 14))

**Internal evidence.** In Figs. S4(d), S5(g) and S6(g) the Ge 3d signal is present at the first etch step (15 to 30 s), at roughly 6 % (h-GeSn) to 30 % (m-GeSn) of the Si signal (read off log axes without numbered ticks), and rises smoothly. Fig. S4(b) shows a clear Ge 3d peak in spectrum 1.

**Literature.** Calculation: with the TPP-2M inelastic mean free path [C-005, formula recalled, record only] Ge 3d electrons (kinetic energy about 1457 eV) in Si have λ = 3.2 nm. Through 188 nm, I/I0 = exp(-188/3.2) = exp(-59), about 3e-26. Even λ = 10 nm gives 7e-9. The same group's Si/Ge study states that when both signals are comparable 'the estimated thickness of the remaining Si should be less than 10 nm' [C-003].

**Alternatives.** The stated values are thickness removed, not remaining (leaving about 17 nm from 205 nm): still gives exp(-17/3.2) = 0.5 %, below what is plotted. Pinholes, tears or a locally much thinner membrane within the 400 um spot would give Ge signal from the start; nothing shown excludes this. Cluster-ion removal of about 180 nm in 200 to 600 s would also need a yield and current that are not stated.

**Standard practice.** P-13: overlayer thickness at the start of profiling should be measured (profilometry or ellipsometry).

**Strongest reading.** Ge and Si signals were recorded together during Ar etching; the Si cover over the Ge contributing to the signal was far thinner than stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. S4(d), S5(g), S6(g); pp. 11-14
- **Would settle it:** Measured Si thickness after RIE and after the last etch step, with the sputter rate and an image of the analysed spot.
- **Summary:** Ge seen from the first step is impossible through ~190 nm Si.

### B-03: Si line shape

**Check.** Fig. S4(c) does show a stable peak position. A constant XPS position and width do not test crystallinity: ion-amorphized Si gives a similar Si 2p line, and no diffraction or Raman check after etching is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4(c)
- **Would settle it:** Cross-section TEM or Raman of an etched region.
- **Summary:** XPS line shape cannot establish crystallinity.

### B-04: oxide-free interface

**Claim (verbatim).** "The high-resolution O 1s, C 1s, and Al 2p spectra in Fig. S4(f-h) show no detectable signals, evidencing the absence of oxide and carbon contamination, thereby confirming a clean, oxide-free grafted Si/l-GeSn heterostructure." (SI, p. 27 (same for m, h: pp. 27, 30))

**Internal evidence.** Interface O 1s shows a maximum near 532 to 533 eV in S4(f), S5(i) and clearly in S6(i); the bare-surface O 1s (S5(b), S6(b)) is flat. S6(j) shows a C 1s hump and S6(k) an Al 2p hump near 75.5 eV. The interface Si 2p spectra in Figs. 4(h), 5(h), 6(h) carry two broad components the authors label SiOx, largest for h-GeSn. An Al2O3 layer was deliberately deposited, so oxygen is expected.

**Literature.** The same group describes Si-O bonding at its grafted Al2O3 interface [C-003].

**Alternatives.** Noise: possible for S4(f) or S4(g) alone, not for S6(i) or the SiOx shoulders, which are well above the noise.

**Standard practice.** P-12: quantify O, C and Al at the analysed depth with detection limits.

**Effect on conclusions.** The paper already labels SiOx in Figs. 4-6(h) and states that the offsets are effective values across the Si/Al2O3/GeSn interface (p. 17), and the interface core-level separation changes by at most 0.11 eV (Table 1). The SI sentence needs correction; no conclusion changes because of it alone.

**Strongest reading.** The bare surfaces are clean; the analysed interfaces contain oxygen and oxidized Si, in amounts that appear to differ between samples.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4(h), 5(h), 6(h), S4(f), S5(i), S6(i-k)
- **Would settle it:** Atomic concentrations of O, Al and oxidized Si at the analysis depth for each sample.
- **Summary:** The paper's own spectra show oxygen and SiOx at the interfaces.

### B-05: origin of interface shifts

**Check.** Shifts of 0.2 to 0.4 eV are shown. Charging of the etched stack, ion-induced damage, band bending and oxide formation would also shift levels; no neutralizer or charge-reference procedure for the insulating interlayer is described, and none of these is tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Figs. 4-6
- **Would settle it:** Charge-neutralization description and X-ray flux dependence of the interface peak positions.
- **Summary:** Alternatives for the shifts not excluded.

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04
- Registry changes made in this phase: none
