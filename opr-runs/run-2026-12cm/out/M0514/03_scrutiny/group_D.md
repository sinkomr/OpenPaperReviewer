# Group D: Low-energy exciton dynamics

### D-01: XLE dip below TN

**Check.** Fig. 4a shows the slow constant falling from 3750 ps (4.2 K) to 660 ps (25 K) and partly recovering. There are seven temperatures, with nothing between 15 and 25 K or 25 and 35 K, so the position and sharpness are loosely fixed; the fast component is in Fig. S4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Finer temperature steps between 15 and 35 K.
- **Summary:** A minimum near 25 K is seen in the slow component, coarsely sampled.

### D-02: 42% change

**Claim (verbatim).** "at ∼4.2 K, the (σ − /σ − ) decay component of XLE increases from approximately 3800 ps to 5400 ps, corresponding to a ∼42% increase" (p. 10-11, Fig. 4a,b)

**Internal evidence.** 5400/3800 = 1.42, so the arithmetic is right. For σ+ the plotted values are about 5050 and 3750 ps, a 35% increase. The ratio also depends strongly on temperature: about 6 at 25 K and 1.1 at 55 K. No uncertainty or repeat is given.

**Literature.** Not needed.

**Alternatives.** Different spot size (892 vs 683 nm), fluence and excess energy between the two lines; these bear on the cause (D-03), not on the measured values.

**Standard practice.** Quote both helicities with uncertainties (P-2).

**Strongest reading.** The claim as written names the helicity and temperature, and Figs. 4a,b show those values. It is one device without uncertainties, and it does not generalize to other temperatures or to σ+ (about 35%); the general 42% statement is judged under D-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Summary:** The plotted σ− values at 4.2 K give the stated increase; one device, no uncertainty, and σ+ gives about 35%.

### D-03: Optical control of XLE decay

**Claim (verbatim).** "the same optical excitation enables optical control of the decay dynamics of the low-energy excitons (XLE ) by ∼42%, which is potentially attributed to the modification of interfacial couplings." (Abstract; p. 13; conclusion)

**Internal evidence.** The decay constant differs between the two excitation lines. The paper hedges the cause.

**Literature.** Nothing opened excludes a wavelength dependence of defect emission without any magnet.

**Alternatives.** Excess-energy-dependent relaxation into defect states, fluence and spot differences, charge trapping: all act on bare WSe2.

**Standard practice.** A bare-WSe2 reference at both wavelengths is needed (P-4); reversibility and repeatability are not shown.

**Strongest reading.** The XLE decay constant depends on excitation wavelength; that this is a property of the magnetic interface is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** The same two-wavelength measurement on WSe2 without CrPS4.
- **Summary:** A wavelength dependence is measured; no reference shows it involves the magnet.

### D-04: Crossing of XM and XLE constants

**Check.** Fig. 4b shows XM rising and XLE falling, crossing near 36 K. The crossing of two unrelated constants has no physical meaning by itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Seen directly in the figure.

### D-05: Linear behaviour and kink

**Check.** Figs. 4b,c are sigmoidal in temperature, not linear. What is roughly linear is decay constant against intensity (Figs. 4d,e), with two segments meeting between 30 and 35 K. Direct proportionality of lifetime and intensity for localized WSe2 excitons was reported without a magnet (C-009); the offset and kink here differ from it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b-e; C-009
- **Would settle it:** State the relation as lifetime versus intensity.
- **Summary:** A kink in lifetime versus intensity is seen; linearity versus temperature is not.

### D-06: Nonradiative time near TN

**Claim (verbatim).** "We observe a clear decrease in the non-radiative decay time as the temperature approaches the phase transition temperature of CrPS4" (p. 13, Fig. 4f; conclusion p. 14)

**Internal evidence.** Fig. 4f: τnr ≈ 56 ns (10 K), 27 (15 K), 15 (20 K), 6 (30 K), about 2–3 ns above 40 K. It falls fastest at 10–20 K and is smooth and nearly flat around TN. The sentence as written, a decrease on approaching TN, is therefore true of the plot. The conclusion speaks of "sharp changes in radiative and non-radiative recombination near the phase transition temperature"; no sharp non-radiative change is there. The large low-temperature values follow from setting the 4.2 K yield to one (Eq. 3 gives τnr infinite there).

**Literature.** Thermally opened nonradiative channels quench localized-exciton emission in bare WSe2 (C-009).

**Alternatives.** Ordinary thermal quenching explains a monotonic fall.

**Standard practice.** An absolute quantum yield is needed for absolute τnr.

**Strongest reading.** Within the paper's definitions, τnr falls monotonically on warming towards TN, mostly below 25 K; nothing marks TN itself, so the conclusion's "sharp changes" wording is not shown for τnr. No conclusion about the helicity gap or the excitation dependence rests on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4f
- **Would settle it:** Reword the conclusion, or show a feature at TN with finer temperature steps.
- **Summary:** τnr does fall on warming towards TN, but smoothly and mostly below 25 K; the sharp change near TN stated in the conclusion is not seen.

### D-07: Radiative time

**Check.** Recomputed from Figs. 4d,e and c, τ/(I/I4.2) reproduces about 9.7 ns at 35 K and 9.4 ns at 55 K, saturating from about 30 K, not above TN. Eq. 4 adds the fast and slow constants, which is not a lifetime; amplitude- or intensity-weighted averages are usual, and unit yield at 4.2 K is assumed (C-010 abstract does not give the formula).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3-4, Fig. 4f
- **Would settle it:** Use a weighted mean lifetime and state the yield assumption.
- **Summary:** Trend reproduces within the paper’s definition; the definition of τ and unit-yield assumption are unjustified.

### D-08: Mechanisms via phonons or exchange field

**Check.** Neither phonons nor an exchange field at the XLE emitters is measured. [4] reports magnon–phonon-linked Raman behaviour under field (C-002); [31] reports in-plane-field brightening of defect excitons (C-011). Both are offered as possibilities.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-011
- **Would settle it:** Raman or linewidth data at both wavelengths.
- **Summary:** Hypotheses with no test in this paper.

### D-09: Exciton-phonon control

**Claim (verbatim).** "we can control the decay dynamics and modify exciton-phonon coupling in localized excitons of WSe2 by controlling the interfacial symmetry by tuning the excitation energy" (p. 13; conclusion p. 14)

**Internal evidence.** No phonon spectrum, sideband, linewidth or coupling constant is measured. The conclusion states that the optical knob "modulates exciton-phonon coupling", stronger than the hedged mechanisms of p. 13 and the abstract.

**Literature.** Exciton–phonon sidebands in CrSBr (C-012) are a different material and do not show it here.

**Alternatives.** Lifetime changes from carriers, traps or thermal quenching need no change in coupling.

**Standard practice.** Would need Raman or phonon-sideband measurement.

**Strongest reading.** Lifetimes differ with excitation wavelength; nothing about phonon coupling is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13-14
- **Would settle it:** Phonon-sideband or resonant Raman measurements under both excitations.
- **Summary:** Stated as demonstrated, but no quantity related to phonons was measured.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
