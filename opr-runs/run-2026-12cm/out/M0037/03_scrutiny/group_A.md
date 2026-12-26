# Group A: Setup and doses

### A-01: what the cleaning test separates

**Claim (verbatim).** "By comparing post-irradiation VUV transmission spectra before and after surface cleaning, we distinguish reversible residual gas condensation on cooled surfaces from permanent lattice damage." (abstract, p. 1)

**Internal evidence.** Fig. 3 shows DC2 and DC3 recovering on an isopropanol wipe and DC1 not. So the wipe separates removable from non-removable loss on the DC crystals. It is reported only for the DC series, not for DT or for the laser crystals UC1 and UC2. It also lowered DC4, which had shown no loss: at 180 nm from 0.89 to 0.81 and at 130 nm from 0.62 to 0.54 (Fig. 3, read to 0.01), so the procedure itself moves a spectrum by about 0.08.

**Literature.** Beam-induced carbon layers on synchrotron beamline optics cause photon flux loss and are treated with oxygen plasma or UV-generated ozone [C-019, the paper's [32]]; the paper's [29] concerns condensation on cold crystals [C-015].

**Alternatives.** A film deposited or cracked under illumination, which a solvent wipe may not remove, would be counted as permanent lattice damage. Nothing in the paper excludes it. Spectrometer drift and repositioning can also leave non-removable differences.

**Standard practice.** P-5, P-13. A cleaning with known effect on hard carbon (UV/ozone), or a thickness comparison, is what the separation of 'surface' from 'bulk' needs.

**Strongest reading.** The wipe shows that much of the loss of the cooled DC crystals sat on the surface. It does not show that what remains is in the lattice.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Sec. III; C-019
- **Would settle it:** Re-measure DC1 and UC1 after UV/ozone cleaning, or after repolishing both faces, or after thermal annealing that removes color centers.
- **Summary:** The wipe identifies removable contamination on the DC crystals only; non-removable loss is not thereby shown to be bulk damage.

### A-02: deposited energies

**Check.** The in situ transmission records behind these values are not shown. The paper says the losses are assumed to be absorption and that the values may be overestimated. Two-surface Fresnel reflection (of order 10 % for n near 1.6, reviewer's estimate) is not absorption, and DC4 is assigned 3.2 J although its spectrum shows no loss (P-2, P-3).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Show the in situ PMT transmission against time for DC1–DC4 and state how reflection is removed.
- **Summary:** The underlying in situ data are not shown; the stated approximation can only overestimate.

### A-03: 0.04 % bound at 297 nm

**Claim (verbatim).** "we estimate an upper bound of 0.04 % for the fraction of incident energy deposited in the 4 mm crystal." (Sec. II, p. 3)

**Internal evidence.** 0.1 %/cm times 0.4 cm is 0.04 %, and 0.04 % of 9500 J and 87 kJ is 3.8 J and 35 J, as in Table I.

**Literature.** The cited Corning data sheet [31] was not found under the product name given; a Corning optical-grade CaF2 sheet quotes internal transmittance above 99.9 %/cm at 248 nm for a typical sample, seen only as a search result [C-020]. It is not a sheet for these crystals.

**Alternatives.** The UC crystals may absorb more than a selected commercial grade, and color centers formed during irradiation can raise absorption at 297 nm while the run proceeds.

**Standard practice.** P-2. Laser calorimetry or a transmission measurement of the crystals used would give a bound.

**Strongest reading.** 0.04 % is an estimate for good pristine material, not a measured upper bound for UC1 and UC2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 3; C-020
- **Would settle it:** Measure the 297 nm absorptance of UC1 before and after irradiation.
- **Summary:** Arithmetic is right; the bound rests on another material's typical value.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
