# Group F: Molecular dynamics

### F-01: MD TBC values

**Check.** The interatomic potentials, interface registry, method and finite-size checks are in S20, which was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5, p. 17
- **Would settle it:** S20 with input files.
- **Summary:** Potentials, cell and method are only in S20.

### F-02: Overlap and spacing govern material variation

**Claim (verbatim).** "The variation in TBC across the four monolayers is mainly governed by the spectral overlap between the TMDC and substrate vibrational modes and the equilibrium spacing between layers." (Sec. 3.5, p. 17)

**Internal evidence.** Spacings 3.06, 3.11, 3.34, 3.48 A follow the simulated ordering. The text (pp. 17-18) says the simulated phonon density of states shows stronger overlap for the sulphides, but shows no spectra or overlap values; they are cited to S20, which was not available. Experimentally, Raman ranks the selenides above, SThM ranks Mo above W, FDTR ranks MoS2 > WS2 > WSe2 > MoSe2.

**Literature.** The paper cites theory [14, 27, 82] that was not opened.

**Alternatives.** Potential parametrisation (the Lennard-Jones terms set both spacing and coupling), strain of 0.3-0.5%.

**Standard practice.** Separate the two factors by varying mass and spacing independently (P-23).

**Strongest reading.** In the simulation, G falls with increasing spacing.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5; Fig. 5
- **Would settle it:** S20 overlap spectra and a calculation changing one factor at a time.
- **Summary:** The overlap result is described but shown only in the unavailable S20; spacing and mass are not varied separately.

### F-03: MD overestimates all experiments

**Claim (verbatim).** "The computed values overestimate the experimental results from all three techniques" (Sec. 3.5, p. 17)

**Internal evidence.** MD: WSe2 13.34 +/- 2.01, MoSe2 16.56 +/- 1.98; Raman: WSe2 15.2 +/- 4.2, MoSe2 13.5 +/- 7; FDTR WSe2 11.5 +/- 1.3.

**Literature.** None.

**Alternatives.** The error bars overlap, so 'comparable' would be right for WSe2.

**Standard practice.** Not applicable.

**Strongest reading.** MD exceeds the other measured values, mostly by large factors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.5; Fig. 5
- **Would settle it:** State the exception.
- **Summary:** Holds except for Raman WSe2 (15.2 +/- 4.2), which is comparable to the computed 13.34 +/- 2.01.

### F-04: Overestimate due to perfect interface

**Claim (verbatim).** "as the simulations model a perfect crystalline interface free of the voids, contamination and structural defects present in exfoliated and transferred samples." (Sec. 3.5, p. 17)

**Internal evidence.** The simulated values exceed most measured ones by 1.2 to 25 times.

**Literature.** Not checked.

**Alternatives.** Force-field error, classical phonon statistics at 300 K, neglect of electronic effects.

**Standard practice.** Simulate defects or gaps and show the reduction (P-22).

**Strongest reading.** Imperfect contact would lower G.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.5
- **Would settle it:** Simulations with controlled gaps or residue; a potential benchmark against first principles.
- **Summary:** Plausible but untested; potential and parameter choices are an equal alternative.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
