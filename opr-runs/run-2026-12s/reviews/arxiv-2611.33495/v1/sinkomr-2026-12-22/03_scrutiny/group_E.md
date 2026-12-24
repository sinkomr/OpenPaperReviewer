# Phase 3: Group E

### E-01: barrier far below band alignment

**Claim (verbatim).** "revealing a barrier height significantly lower than that of the band alignment picture" (Abstract)

**Internal evidence.** The low values (0.40-0.70 eV in the fits, 0.42-0.61 quoted) come from U0,QT with a free prefactor of 5e-12 to 2e-8, and U0,TA from an assumed thermionic form with a free prefactor. With J0 = 1 the low-temperature data are matched by 1.2-2.6 eV (D-08); the 5 nm data by 1.7 eV at the paper's own m2 = 0.25, close to the 1.65 eV of Fig. 5a. No uncertainty is given. The authors' strongest reply is that Arrhenius energies of 0.19-0.32 eV (Fig. 2c, d) need no prefactor and are also low. They are barrier heights only if the activated current is emission over the barrier, which is not shown (D-04); trap-assisted or hopping conduction gives trap energies.

**Literature.** Internal photoemission on TaN/HZO/TaN finds 2.6 and 2.9 eV in pristine devices and 2.1-2.4 eV after poling [C-004]; this is another electrode, so it is a benchmark, not a measurement of these films. Mallick et al. model W/HZO/W with direct tunneling at low bias and a trap 1.05 eV above the W Fermi level [C-001].

**Alternatives.** Parameter degeneracy; local conduction paths; the series amorphous layer, which the model omits; image and trap-charge effects. None is excluded.

**Standard practice.** A tier-3 barrier claim needs an independent measurement (IPE, XPS) or an area-scaled, prefactor-fixed fit (P-8, P-15, P-17).

**Strongest reading.** An effective exponential field slope can be described by U0 near 0.5 eV if the current scale is left free.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 4; C-004
- **Would settle it:** Internal photoemission on these W/HZO/W devices.
- **Summary:** The low height follows from letting the current scale float by eight orders of magnitude; no independent measurement is offered.

### E-02: band-alignment value

**Claim (verbatim).** "U0 should be 1.65 eV, much higher than those obtained from the modeling" (p. 7)

**Internal evidence.** Fig. 5a: 4.5 eV work function, 2.85 eV affinity, so 1.65 eV. No source or uncertainty for the affinity; vacuum-level alignment ignores interface dipoles and the amorphous layer.

**Literature.** Fontanini et al. use an HZO affinity of 2.4 eV [C-011], which would give 2.1 eV; measured barriers to TaN are higher still [C-004].

**Alternatives.** Not applicable.

**Standard practice.** State the source and range of the affinity (P-17).

**Strongest reading.** Simple alignment gives a barrier of order 1.5-2.5 eV, far above the fitted values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-011; C-004
- **Would settle it:** Measured band offset for these interfaces.
- **Summary:** The estimate is of the right order but single-valued, with an unsourced affinity and no interface terms.

### E-03: trap band shown by PEEM

**Check.** The abstract of Vega et al. reports near-conduction-band defect states from oxygen vacancies with the Fermi level inside them [C-003]. It gives neither the 20 nm thickness nor the 0.5 eV width and 0.8 eV position that the paper quotes, and the full text was not reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-003
- **Would settle it:** The full text of ref. 47.
- **Summary:** Only the abstract was read; it supports a near-band-edge defect band but not the quoted numbers or a mobile band.

### E-04: defect level at 0.6 eV

**Check.** Mallick et al. report a level 0.6 ± 0.1 eV below the conduction band edge from Poole-Frenkel fits, in 10 nm W/HZO/W, supported by photoluminescence [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. VI; C-001
- **Summary:** The source says what it is cited for.

### E-05: vacancy density in ultrathin HZO

**Claim (verbatim).** "the concentration of the oxygen vacancies in ultrathin HZO was shown previously to be as high as 7 × 1019 cm−3 54 , exceeding significantly the Mott criterion55" (p. 7)

**Internal evidence.** The density and Mott threshold carry the argument that vacancy states merge into a band.

**Literature.** Ref. 54 (Engl et al., arXiv version) measures 0.7e20 cm^-3 near the top of a 10 nm HZO film under AlOx, the lower of two samples (5.3e20 with NbOx) [C-002]. It is neither ultrathin in the sense used here (3.5-5 nm) nor W/HZO/W. The number exists, and the higher second value would only help the Mott argument, so the source is not contradicting it; the transfer to these films is the gap.

**Alternatives.** The threshold uses no stated Bohr radius. For a deep state with binding E the decay length is ħ/sqrt(2 m E); at 1 eV and m = 0.25 m0 it is 0.39 nm, and (0.25/a)^3 = 2.6e20 cm^-3, above 7e19 (at 0.6 eV, 1.3e20). So exceeding the criterion depends on the radius assumed.

**Paper's caveat.** It conditions the band on a "sufficiently high" concentration (p. 7), yet concludes that the data support the band strongly.

**Standard practice.** Measure vacancy density in these films and state a_B (P-8, P-11).

**Strongest reading.** A vacancy density near 7e19 cm^-3 has been reported in a different HZO stack.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI; C-002
- **Would settle it:** XPS or EELS vacancy quantification of the 3.5 and 5 nm films.
- **Summary:** The number was measured in a 10 nm HZO/AlOx stack, not in ultrathin films like these; the Mott comparison depends on the assumed defect radius.

### E-06: defect band edge matches U0

**Claim (verbatim).** "the lowest energy of the defect states will be 0.6 eV above the Fermi energies of W, the value of U0,QT for the 5 nm device and within 0.1 eV of that of the 3.5 nm device" (pp. 7-8)

**Internal evidence.** 0.6 eV follows from 1.65 - 0.8 - 0.25 (band centre 0.8 below Ec, width 0.5, from ref. 47). The values compared with it are the prefactor-dependent U0 (D-08).

**Literature.** The other measured level the paper cites, 0.6 eV below Ec [29], sits 1.05 eV above the W Fermi level, as that source itself states [C-001]. The ref. 47 numbers could not be checked [C-003]. The text also speaks of states roughly 1 eV below Ec.

**Alternatives.** With several literature levels between about 0.6 and 1 eV below Ec, and two free barrier values, a near match is likely.

**Standard practice.** An agreement claim needs uncertainties on both sides (P-3, P-10).

**Strongest reading.** One literature-derived estimate of a band bottom is near the fitted values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; C-001; C-003
- **Would settle it:** Spectroscopy of the gap states on these films.
- **Summary:** The match selects one study's band edge, unverified here, against fit values that are not determined.

### E-07: lowering caused by a shallow trap band

**Claim (verbatim).** "an unexpected finding attributable to the emergence of a shallow trap band" (Abstract)

**Internal evidence.** No measurement in this work probes gap states, vacancy density, mobility edge or band formation. The support is literature from other films (E-03, E-05, E-06) and the low fitted barrier (E-01). The text also says the levels 'were not determined directly in the present work'.

**Literature.** Haglund et al. attribute barrier lowering after poling to charged vacancies, but measure barriers of 2.1-2.4 eV [C-004], not 0.5 eV.

**Alternatives.** Sec. VII words this as a suggestion, but the abstract calls the lowering attributable to the band, and no narrower form survives without E-01. Fit degeneracy; local filaments or weak spots; interface states; conduction through the amorphous layer. A band of mobile states at 0.6 eV above EF would also still be a barrier to tunnel under, with its own decay length, which is not analysed.

**Standard practice.** Tier 3: direct spectroscopy, vacancy variation with a matching change in barrier, and area scaling (P-6, P-8).

**Strongest reading.** A vacancy-related state band is a hypothesis worth testing.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Sec. VI; Fig. 5a; C-002
- **Would settle it:** Vary vacancy content and measure both gap states and barrier height.
- **Summary:** No measurement here shows the band, and the lowering it is meant to explain is not established.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
