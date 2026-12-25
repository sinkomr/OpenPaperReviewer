# Group D: temperature, field, power, defects

### D-01: shape, width and energy independent of temperature

**Claim (verbatim).** "Consequently, its linewidth and central energy are also nearly temperature independent" (p.14)

**Internal evidence.** Fig. 4a: at the lowest temperature the maximum is at 1.44 eV with strong side structure; as temperature rises the 1.49 eV feature overtakes it, and the highest-temperature curves are flat-topped with a maximum near 1.50 eV and relatively more weight above 1.55 eV. The maximum moves by about 50 to 60 meV. A Phase 7 pixel trace of the lowest- and highest-temperature curves gives an intensity-weighted mean of about 1.43 and 1.49 eV and a standard deviation about 25% larger at high temperature (approximate: overlapping curves, weak high-temperature signal). No fitted width or centre against temperature is shown. p.11 makes the same statement about the "overall PL spectral shape".

**Literature.** Not needed.

**Alternatives.** A second, weakly temperature-dependent emission under the main band would give this and would matter for the integrated intensity.

**Standard practice.** Plot centroid and width against T, or normalised spectra (P-9).

**Strongest reading.** The band stays in the same 1.3 to 1.6 eV window and the fringes do not move. The paper says "nearly", but the change in mean energy is comparable to the width itself, so the statement does not hold.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** normalised spectra with first and second moments against temperature.
- **Summary:** The maximum moves from 1.44 to about 1.50 eV and the shape changes.

### D-02: fast decay to TN, weaker above

**Check.** The inset of Fig. 4b shows an approximately exponential fall from 1 to about 0.05 up to 160 K and a much weaker slope above. The guide lines are not fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible change of slope near TN.

### D-03: PL tracks the equal-time correlator

**Claim (verbatim).** "The PL intensity tracks the full equal-time spin-spin correlator, combining static and dynamical contributions" (Abstract)

**Internal evidence.** The calculated line in Fig. 4b is drawn only up to about 70 K, and does not follow the data there: data/line are 0.74/0.87 at 20 K, 0.56/0.76 at 30 K, 0.46/0.62 at 40 K (±0.05). Agreement at 10 K is the normalisation; near 60 to 70 K the two cross. Above 70 K, where 70% of the measured range and TN lie, no calculation is shown.

The line itself is hard to reconcile with a magnet ordered below 166 K. A mean-field estimate for S = 5/2 gives M(70 K)/M(0) = 0.93, so the static nearest-neighbour correlator squared, about (M/M0)^4, is about 0.74; the line has 0.2. Short-range correlations in this layered compound extend far above TN (C-006; susceptibility maximum near 350 K, C-005), which should slow the fall further. Spin-wave theory reduces M somewhat more than mean field, but a fivefold fall by 0.42 TN is not expected. This estimate ignores quantum and two-dimensional corrections. The paper says the static part was checked against Bragg intensity (supplement, not seen).

**Literature.** Reference 51, cited for the intensity law, was not opened.

**Alternatives.** Thermally activated non-radiative quenching gives a monotonic fall of this kind; no lifetime was measured to separate radiative from non-radiative rates (P-4).

**Standard practice.** Show the calculation over the whole range with its definition, and measure lifetime (P-2, P-9).

**Strongest reading.** PL and the calculated curve both fall steeply on heating, agree within about 0.05 near 60 to 70 K, and the PL has a slope change near TN (Fig. 4b and inset). Spin-wave theory is a low-temperature expansion, which may be why the line stops (the main text does not say), and p.14 cites an independent neutron estimate in Supplementary Section 4, not seen. The narrower statement established is that the PL intensity and the calculated correlator both fall steeply between 10 and 70 K. Quantitative tracking, and any tracking above 70 K, are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-005; C-006
- **Would settle it:** the correlator, pair by pair, from 10 to 300 K against radiative rate from time-resolved PL.
- **Summary:** Only a common fall up to 70 K is shown; the theory departs from the data.

### D-04: 2.05 eV band

**Check.** Fig. 4d is flat within scatter (about 0.8 to 1.0) to 200 K and then falls; the Arrhenius curve follows it. Fit parameters are not in the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4d.

### D-05: no field dependence

**Check.** Fig. 4e spectra overlay from 0 to 7 T; integrated intensity varies by a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4e.

### D-06: field null supports the assignment

**Claim (verbatim).** "The absence of a measurable Zeeman splitting in the 1.46 eV PL (Fig. 4e, Supplementary Section 7) further supports its exciton-magnon sideband assignment, distinguishing this response from conventional magnon sidebands." (p.14)

**Internal evidence.** A g = 2 spin-1 Zeeman splitting at 7 T is 2 x 57.9 ueV/T x 7 T = 0.81 meV, about 0.5% of a band roughly 150 meV wide. A null at this resolution is expected for nearly any origin, including spin-conserving on-site or defect transitions. For out-of-plane field and c-axis moments, domain averaging would broaden rather than split, also unresolvable. p.11 concedes that higher fields are needed. The paper's spin-conservation argument applies to exciton-magnon pairs in any antiferromagnet, so it does not itself distinguish this case from conventional sidebands; the comparison is in Supplementary Section 8 (not seen).

**Literature.** Reference 64 (MnF2 in field) was not opened.

**Alternatives.** Franck-Condon or defect emission.

**Standard practice.** State the expected shift for each hypothesis against resolution (P-14).

**Strongest reading.** The data do not contradict an exciton-magnon origin, and p.11-12 say that higher-field measurements are needed to confirm it. The limitation is therefore stated by the paper; what remains is to drop "further supports".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e, p.11-12, p.14
- **Would settle it:** a field or strain test whose expected shift exceeds the resolution under one hypothesis only.
- **Summary:** A sub-meV shift cannot be resolved on a 150 meV band.

### D-07: in-plane field and anisotropy

**Claim (verbatim).** "remain nearly insensitive to an in-plane field, 𝐵 ∥ ≤ 7 T (Supplementary Fig. 14b,c), suggesting strong magnetic anisotropy." (p.12)

**Internal evidence.** Data only in the supplement. Insensitivity also follows from 7 T being small beside the exchange field (zJS of order tens of meV, hundreds of tesla), with no strong anisotropy needed.

**Literature.** Exchange constants of a few meV (C-007) with S = 5/2.

**Alternatives.** Large exchange; an optical transition with no spin sensitivity.

**Standard practice.** Magnetometry or a measured anisotropy gap.

**Strongest reading.** No optical change was seen up to 7 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.12; C-007
- **Would settle it:** an independent anisotropy energy.
- **Summary:** Exchange alone explains the insensitivity.

### D-08: power-law exponents

**Check.** Fig. 4f shows smooth sublinear growth without saturation to about 4.8e3 W/cm^2 (150 uW on a 2 um spot). No uncertainties. PL elsewhere was kept below 20 uW to avoid heating (p.25); heating at the top of this series is not addressed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Exponents as plotted.

### D-09: power law rules out defects

**Claim (verbatim).** "The nearly linear excitation power dependence and absence of saturation rule out defect-related emission" (p.4)

**Internal evidence.** The exponents are 0.83 and 0.72, both sublinear.

**Literature.** The cited model (reference 65) gives excitonic emission an exponent between 1 and 2 (C-003). These values fall outside that range. An exponent below 1 is conventionally associated with defect-involved recombination, or with heating or non-radiative competition; only the excitonic range was checked in the abstract opened here.

**Alternatives.** A dense defect or impurity population does not saturate at these powers.

**Standard practice.** Several decades of power, lifetime, and spectra against power (P-11).

**Strongest reading.** No saturation is seen over about two decades of power.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4f, p.12; C-003
- **Would settle it:** time-resolved PL and a wider low-power series.
- **Summary:** Sublinear exponents do not exclude defect-related recombination.

### D-10: crystal quality from STEM

**Claim (verbatim).** "Overall, these findings confirm the high crystalline quality of the La2O3Mn2Se2 crystals." (p.13)

**Internal evidence.** Extended Data Figs. 1 and 2 show an ordered lattice without extended defects in the imaged region of one lamella.

**Literature.** Not needed.

**Alternatives.** Point defects and impurities at levels far below STEM sensitivity can dominate PL.

**Standard practice.** Composition analysis, several regions, a defect-sensitive probe (P-10).

**Strongest reading.** No extended defects or secondary phases in the region imaged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.12-13, Extended Data Figs. 1, 2
- **Would settle it:** trace-impurity and vacancy quantification.
- **Summary:** Imaging shows local order, not absence of optically active point defects.

### D-11: Franck-Condon excluded

**Claim (verbatim).** "As such, the F-C Stokes shift in the PL is unrelated to the magnon energy; only the polarization is affected by magnetic correlations, and the total intensity is quenched by non-radiative pathways" (p.9)

**Internal evidence.** Asserted. The argument that the F-C shift is unrelated to the magnon energy discriminates only if the shift from a known parent energy matches magnons, which rests on 1.56 eV (B-05). The 1.46 eV intensity is also strongly quenched on heating, as this sentence says F-C emission is.

**Literature.** References 52 and 53 were not opened; "only the polarization is affected" is not verified.

**Alternatives.** The F-C emission itself, for example of Mn2+ d states.

**Standard practice.** Excitation spectrum showing d-d levels, lifetime (P-4).

**Strongest reading.** As written, this is a general description of Franck-Condon emission taken from references 52 and 53, not itself an exclusion test; it cannot be judged without them. Whether Franck-Condon emission is excluded here is judged under D-12.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.8-9
- **Would settle it:** lifetime and low-energy PLE compared with the Mn2+ multiplet energies.
- **Summary:** General statement resting on unread references; the exclusion itself is judged in D-12.

### D-12: alternative processes ruled out

**Claim (verbatim).** "and rules out alternative processes." (Abstract)

**Internal evidence.** The tests offered: temperature law (D-03, disagrees), power law (D-09, inconclusive), field (D-06, unable to discriminate), STEM (D-10, not sensitive to point defects), F-C argument (D-11, asserted).

**Literature.** As in those claims.

**Alternatives.** Franck-Condon, defect or impurity, phonon-assisted dark emission.

**Standard practice.** A discriminating measurement for each (P-4).

**Strongest reading.** The absence of saturation disfavours a dilute, saturable defect, and the 2.05 eV band shows that not all emission behaves this way (Fig. 4). Neither addresses Franck-Condon or dense-defect emission, so "rules out" does not survive.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4b,e,f; p.8-13; C-003
- **Would settle it:** time-resolved PL and a non-magnetic or diluted control crystal.
- **Summary:** None of the tests offered excludes the main alternatives.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03, D-12
- Registry changes made in this phase: none
