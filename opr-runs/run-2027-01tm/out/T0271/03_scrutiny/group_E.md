# Phase 3: Group E, Electronic structure calculations

### E-01: DFT narrow-gap semiconductor

**Check.** Fig. 5a-d show the gap; Corps et al. describe a composition-driven metal-semiconductor-metal transition [C-002]. The calculation uses an ordered cell with In at 1a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-002
- **Summary:** Fig. 5 shows a gap of about 0.23 eV.

### E-02: no topological features near E_F

**Check.** Within the calculation (ordered, nonmagnetic, PBE) there are no crossings at E_F. No Berry curvature or invariant is computed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b-d
- **Summary:** The calculated bands are gapped at E_F.

### E-03: Weyl bands above 1 eV

**Claim (verbatim).** "The bands responsible for the linear Weyl crossings and the associated strong Berry curvature in Co3Sn2S2 are shifted to energies above ∼1 eV in Co3SnInS2." (Sec. 4B, p. 10)

**Internal evidence.** Band plots run from -1 to 1 eV and the Weyl bands are not identified, so a position above 1 eV cannot be seen. It also sits uneasily with removing one electron per formula unit, which in a rigid-band picture moves features by a few tenths of an eV.

**Literature.** Not checked.

**Alternatives.** Band assignment.

**Standard practice.** P-14.

**Strongest reading.** The conduction bands start about 0.23 eV above the valence maximum.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Band plot over a wider window with band characters traced from Co3Sn2S2.
- **Summary:** Fig. 5 ends at 1 eV and does not label the bands.

### E-04: Co moment vanishes in DFT

**Check.** Fig. 5b shows degenerate spin channels. Only collinear states were tried; the supplement's In-compound result differs by design.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Summary:** Spin-up and spin-down bands coincide.

### E-05: DFT semiconductor agrees with experiment

**Claim (verbatim).** "the ground state of the system is a nonmagnetic semiconductor, in agreement with our experimental observation." (Introduction summary, p. 4; Conclusions, p. 11)

**Internal evidence.** Calculated: gap 0.23 eV, no moment. Measured: dρ/dT > 0 from about 35 to 300 K, n_h ≈ 1.1-1.35 × 10^21 cm^-3 nearly independent of T, and a saturating moment at 2 and 300 K. With kT = 26 meV at 300 K, an intrinsic 0.23 eV gap carries a factor exp(-Eg/2kT) ≈ 0.012 and would give strongly T-dependent n. Sec. 4B invokes 'external defects which introduce holes' for the small AHC and calls the agreement 'qualitative', but the Conclusions still state agreement without that caveat.

**Literature.** Agreement with insulating single crystals [C-001] would support the calculation, but not the agreement with these data.

**Alternatives.** Hole doping by off-stoichiometry or In/Sn disorder; a metallic secondary phase.

**Standard practice.** P-10.

**Strongest reading.** The calculation agrees with the strong suppression of magnetization; it does not agree with the measured transport of this pellet.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 3c, Fig. 5
- **Would settle it:** Composition measurement and transport on a stoichiometric crystal.
- **Summary:** The pellet has metallic-like transport and about 10^21 holes/cm3, unlike a 0.23 eV gap semiconductor.

### E-06: agreement with previous reports

**Claim (verbatim).** "These results are consistent with previous reports [27, 28]." (Sec. 4B, p. 9)

**Internal evidence.** The citation is the only support.

**Literature.** Saadi et al. had no open copy or abstract [C-008]. Ref. [28] is a dataset entry and was not opened. Independent work predicts a semiconductor [C-002, abstract, reports a semiconducting region].

**Alternatives.** Not applicable.

**Standard practice.** P-9.

**Strongest reading.** Other work reports semiconducting behaviour near x = 1.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-008
- **Would settle it:** The relevant values from [27] and [28].
- **Summary:** Neither cited source could be read.

### E-07: strong correlation

**Claim (verbatim).** "These observations suggest that Co3SnInS2 may lie in a strongly correlated regime, possibly exhibiting pseudogap behavior." (Sec. 4B, p. 10-11)

**Internal evidence.** Bandwidth below 0.5 eV alone does not give U/W; the magnetic argument rests on B-02. No spectroscopy is presented.

**Literature.** Not checked.

**Alternatives.** Disordered narrow-band paramagnet.

**Standard practice.** P-9.

**Strongest reading.** The bands near E_F are narrow.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 5
- **Would settle it:** Spectroscopy or heat capacity with an estimate of U.
- **Summary:** No U is estimated and nothing probes a pseudogap.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
