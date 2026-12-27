# Phase 3: Group E: Molecular dynamics

### E-01: MD tracks agree with experiment in size

**Check.** Scaled from the 5 nm bars, Fig. 7 gives about 8 nm (rutile) and 9 nm (anatase), ±1 nm. The simulated ion (2375 MeV Ta) matches the anatase image, not the rutile one (2451 MeV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 8 and 8.8 nm against about 8 and 9 nm read from Fig. 7.

### E-02: Hillocks in simulated rutile only

**Check.** Fig. 9a,c show protrusions about 6 nm high; Fig. 9b,d only slight bulges. No anatase hillock measurement is offered, and the number of runs is not stated (P-28).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 9 shows this for the stated model.

### E-03: Pressure differs by nearly a factor of ten

**Claim (verbatim).** "At approximately 15–20 ps, the pressure difference between the two polymorphs reaches nearly an order of magnitude." (§2.3, p. 15; Fig. 9e)

**Internal evidence.** On the smooth curves, rutile and anatase read about 60 and 10 GPa at 15 ps and 50 and 3 GPa at 20 ps; the raw anatase trace is negative there. A ratio of pressures near zero is not a stable measure. The smoothing function is not stated.

**Literature.** No outside source is needed.

**Alternatives.** Cell size and boundary conditions, not given, can set how long pressure persists.

**Standard practice.** Quote the pressure difference in GPa and state the averaging volume and smoothing (P-14, P-16).

**Strongest reading.** Simulated rutile holds several tens of GPa more central pressure than anatase at 15–20 ps.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9e
- **Would settle it:** Raw pressure traces with the smoothing and cell set-up stated.
- **Summary:** The ratio is set by a smoothing curve that crosses zero nearby.

### E-04: Simulated long rutile tracks are hourglass-like

**Check.** Measured from the embedded image, the Fig. 9c track narrows from about 7.5 to 5 nm (±0.5 nm); anatase stays near 8 nm. The effect is moderate, from one run as far as stated, and hard to see by eye; a width-against-depth plot would show it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The image gives about 7.5 nm near the faces and 5 nm mid-film.

### E-05: Rutile crystallizes about ten times faster

**Claim (verbatim).** "The crystallization rate of rutile was found to be nearly an order of magnitude higher than that of anatase, consistent with the differences in swift heavy ion track morphology observed by TEM." (§2.3, p. 17; Fig. 10a)

**Internal evidence.** Fig. 10a: peak rates about 0.028 and 0.003 nm/ps. Fig. 10c at 2600 K: ΔG about +0.037 (rutile) and −0.032 eV/atom (anatase), so anatase lies about 0.07 eV/atom above rutile. Zero crossings are 2990 and 2340 K.

**Literature.** Calorimetry gives anatase 2.61 ± 0.41 kJ/mol above rutile, about 0.009 eV/atom, with similar entropies [C-002]; a tabulation used in [23] has melting points of 2130 and 1949 K [C-003]. An empirical-potential study of Matsui–Akaogi variants finds their phase behaviour not fully consistent with experiment [C-009].

**Alternatives.** The rate contrast may come partly from the potential. Rough check, speculative: with ΔEa kept at the fitted values and anatase Δμ set to rutile's minus 0.009 eV/atom, the ratio at 2200 K falls from about 9 to about 2.4. A refit would change the numbers.

**Standard practice.** Validate the potential on the measured enthalpy gap and melting, or repeat with a second potential (P-27).

**Strongest reading.** In this potential rutile regrows much faster than anatase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 10c; C-002; C-003
- **Would settle it:** Two-phase runs with a potential that reproduces the measured rutile–anatase enthalpy difference.
- **Summary:** True for this potential, whose polymorph stability gap is far larger than measured.

### E-06: Fitted activation energies

**Check.** At 2600 K rutile gives 0.027 nm/ps and at 2000 K anatase gives 0.0027 nm/ps (recomputed with Δμ read from Fig. 10c), matching Fig. 10a. No fit uncertainties are given; k0 is shared by assumption (P-22). The dashed curves (ΔEa = 0.914 eV) are far below what k0 = 90.3 nm/ps would give (about 0.23 nm/ps for rutile at 2600 K), so they use another prefactor, which is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eq. 4 with the stated values reproduces the solid curves.

### E-07: Interface ordering explains the kinetic difference

**Claim (verbatim).** "the observed difference in k(T) may arise mainly from differences in interface-induced ordering in the two phases" (§2.3, p. 19)

**Internal evidence.** No structural analysis of the liquid at either interface is shown; interface orientation is not stated.

**Literature.** [37] is cited for ordering in general.

**Alternatives.** A different prefactor, or orientation dependence, would give the same fit.

**Standard practice.** Layer-resolved ordering analysis at matched undercooling.

**Strongest reading.** A hypothesis, worded as one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 19
- **Would settle it:** Density and order profiles at both interfaces.
- **Summary:** No ordering analysis is reported, and equal k0 is assumed.

### E-08: MD shows recrystallization causes the difference

**Claim (verbatim).** "Molecular dynamics simulations reveal that these differences arise from the distinct recrystallization behavior of the two crystal structures during rapid cooling" (Abstract, p. 1; §2.3, pp. 16–19)

**Internal evidence.** Fig. 9 shows rutile narrowing and anatase not. Fig. S4, the time evolution, was not available. Fig. 10 gives slower anatase regrowth.

**Literature.** Recrystallization governing track formation in other oxides is supported by earlier simulation [C-004].

**Alternatives.** Density difference and hence stress and outflow; potential error (E-05). An MD study found polymorph differences in radiation tolerance disappear once density is matched [C-005].

**Standard practice.** A second potential and repeated runs (P-27, P-28).

**Strongest reading.** Within this model, different regrowth produces the different track shapes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Figs. 9, 10; C-002; C-005
- **Would settle it:** Repeat Fig. 9c,d with a validated potential.
- **Summary:** The model shows this, with a potential that exaggerates the polymorph gap; the experiment does not test it.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
