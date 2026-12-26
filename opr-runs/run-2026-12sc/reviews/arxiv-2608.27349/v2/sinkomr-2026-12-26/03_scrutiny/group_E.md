# Phase 3: Group E, Quasi-periodicity and vortices

### E-01: Narrow-range recordings give higher resolution

**Claim (verbatim).** "This increased resolution was achieved by narrowing the field range (to 30 and 120 Oe) in which the typical quasi-periodic change in the EPR signal occurred against the background of higher field values up to 6000 Oe." (Sec. 3.3, p. 4)

**Internal evidence.** The line vertices of Figs. 7-9 are spaced 1.47 Oe, the spacing of the 4096-point Fig. 2 sweep (6000/4095 Oe), and coincide with its 295 K points after removing one constant per panel, 2.7-3.8e3 a.u. (correlation 0.9996-1.0000, residual below 1e2 a.u., field lag at most 0.5 Oe). Independent recordings would differ by their noise. Fig. 6 matches the first 30 Oe of Fig. 7 by eye. See figures/zoom_overlay.png.

**Literature.** Not needed.

**Alternatives.** "Narrowing the range" may have meant plotting windows; then there is no added resolution.

**Standard practice.** Repeat sweeps to show reproducibility (P-9). (checklist P-3, P-6)

**Strongest reading.** The panels are zooms of one sweep.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 7-9
- **Would settle it:** Actual narrow-range, fine-step sweeps, repeated.
- **Summary:** Figs. 7-9 are the Fig. 2 sweep re-plotted: same 1.47 Oe grid and same values.

### E-02: Quasi-periodic structure, ~20 Oe

**Claim (verbatim).** "the EPR signal is quasi-periodic and has a characteristic period close to 20 Oe." (Sec. 3.3, p. 4)

**Internal evidence.** Maxima spacings in Figs. 7-9 run from 9 to 29 Oe. For the whole digitized sweeps (61-point moving average removed) the median spacing is 19 Oe at 3.6, 25 and 295 K (15-21 Oe for other smoothing windows), but the power spectrum has no peak near 20 Oe; its broad maximum lies at longer periods and moves with the window. The ripples are a few 1e3 a.u. rms on a 6e5 span. One sweep per temperature; no control.

**Literature.** [15] states a 20 Oe modulation amplitude for this spectrometer set-up on the crystal [C-015]; the paper gives none for the powder.

**Alternatives.** Correlated noise from the detection chain, which gives a typical spacing with no sharp period; modulation or filtering at a similar field scale. Speculation: if 20 Oe was used here, structure with a 20 Oe period would be strongly distorted.

**Standard practice.** Repeats, empty-resonator sweep, modulation amplitude well below the period (P-13). (checklist P-4, P-6, P-9, P-13)

**Strongest reading.** The sweep contains irregular fine structure with a typical peak spacing near 19 Oe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 7-9; C-015
- **Would settle it:** Repeated narrow sweeps at 1 Oe modulation, with and without sample.
- **Summary:** Small ripples spaced about 19 Oe exist in one sweep, but irregularly, without a spectral line or repeat.

### E-03: Crystal shows ~20 Oe structure at 7 K

**Claim (verbatim).** "high-resolution EPR signals for a FeSe crystal in a mixed state are also characterized by quasi-periodic EPR signals with an average period value close to 20 Oe." (Sec. 3.3, p. 5)

**Internal evidence.** Figs. 10-11 show peaks roughly 20-28 Oe apart, two windows at one temperature.

**Literature.** Not in the [15] preprint.

**Alternatives.** Instrumental structure; the same window above Tc (11 K, available from Fig. 1) would test it and is not shown.

**Standard practice.** Above-Tc comparison and repeats. (checklist P-4, P-9, P-13)

**Strongest reading.** Irregular ripples of that scale in two windows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 10, 11
- **Would settle it:** Same windows at 11 K.
- **Summary:** Two windows show ripples spaced roughly 20-25 Oe; no 11 K window tests their origin.

### E-04: Ripples caused by vortices at 295 K

**Claim (verbatim).** "which can be caused by the presence of Abrikosov vortices, both in the superconducting single crystal at temperatures below Tc = 8 K and in the Fe-Se-H compound at T = 295 K." (Sec. 3.3, p. 6; Conclusion 1b)

**Internal evidence.** Worded "can be caused" here and "possible" in Conclusion 1b, but Sec. 3.3 goes on to call it the second argument for superconductivity and Conclusion 4 states it outright. Spacing does not change between 3.6, 25 and 295 K (E-02), against the paper's own λ(T) dependence (F-01).

**Literature.** No source opened reports vortex counting by CW EPR.

**Alternatives.** Noise, modulation artefacts, holder.

**Standard practice.** Hysteresis between up and down sweeps, repeatability, disappearance above an onset. (checklist P-5, P-13)

**Strongest reading.** Possible only in the sense that nothing measured addresses it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 3.3
- **Would settle it:** Up and down sweeps repeated, above and below any onset, against an empty resonator.
- **Summary:** No test separates vortex entry from instrumental structure or noise.

### E-05: λ of FeSe about 1 µm from ref. 16

**Claim (verbatim).** "It is known [16] that for a single FeSe crystal λ(0) = 0.9×10-6 m, and λ(7 K) ≈ 10-6 m." (Sec. 3.3, p. 6)

**Internal evidence.** The number carries Eq. (3).

**Literature.** [16], read as arXiv:1911.08237, is about an FFLO state and states no λ [C-016]; the published version was not opened. Direct determinations on FeSe crystals give an in-plane λ(0) of about 400 nm [C-017] and 445 nm [C-020].

**Alternatives.** Anisotropy could make an out-of-plane λ much larger, and no pure-FeSe value for it was checked; the paper names no direction, and the powder is not oriented.

**Standard practice.** Cite a measurement of λ. (checklist P-10, P-14)

**Strongest reading.** λ_ab(0) of FeSe is a few hundred nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-016; C-017; C-020
- **Would settle it:** Name the source and component of λ.
- **Summary:** The cited paper (preprint read) gives no penetration depth; in-plane measurements give 400-445 nm.

### E-06: Calculated period matches; ripples count vortices

**Claim (verbatim).** "the calculated period is close to the measured value (20 Oe), and the quasi-periodic changes in the EPR signal with increasing external field shown in Figs. 6-11 correspond to the number of vortices N that entered the powder particles" (Sec. 3.3, p. 6)

**Internal evidence.** The field step that admits one more flux quantum into a particle is set by the particle's cross-section A, not by a vortex's own area: δH ≈ Φ0/(μ0 A). For diameter 200 µm (Sec. 2), A = 3.1e-8 m², δB = 2.07e-15 Wb / 3.1e-8 m² = 6.6e-8 T, so δH = 6.6e-4 Oe, about 3e4 times smaller than 20 Oe; demagnetization changes this by factors, not orders. Φ0/(μ0 π λ²/4) is instead the field at which one quantum fills one vortex area. Its value with the paper's inputs is 2.03e3 A/m = 25.5 Oe, not 22.5 Oe. With λ(0) = 400 nm and a two-fluid λ(T) it is 66 Oe (Tc = 8 K) to 96 Oe (8.8 K).

**Literature.** λ from [C-017]; [14] not opened.

**Alternatives.** Agreement follows from the chosen λ. The paper mentions bundles of vortices, but a 20 Oe step in such a particle means about 3e4 quanta at once; micrometre-sized independent grains are neither reported nor shown.

**Standard practice.** A sensitivity check on λ and particle size. (checklist P-8, P-10, P-14)

**Strongest reading.** None: the relation does not predict a period.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2, Eqs. (1)-(3); C-017
- **Would settle it:** Not repairable by data alone; a model of flux entry for the particle geometry.
- **Summary:** One vortex entering a 200 µm particle corresponds to under 0.001 Oe, not 20 Oe.

### E-07: Ripples are evidence of type-II superconductivity

**Claim (verbatim).** "such changes in the EPR signal from the Fe-Se-H compound are evidence that it belongs to the type-II superconductors" (Sec. 3.3, p. 6)

**Internal evidence.** Depends on E-04 and E-06.

**Literature.** None.

**Alternatives.** As E-02.

**Standard practice.** Independent method (P-7). (checklist P-7)

**Strongest reading.** None.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-06, E-04
- **Basis:** paper: Sec. 3.3
- **Would settle it:** As G-01.
- **Summary:** The inference rests on the vortex-counting relation, which does not hold.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-06, E-07
- Registry changes made in this phase: none
