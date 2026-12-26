# Phase 3: Group C, power dependence and defect emission

### C-01: Linear power dependence at the band edge

**Claim (verbatim).** "The band edge emission peaks exhibit a linear laser power dependence" (Abstract; p. 6; Fig. 4a)

**Internal evidence.** Fig. 4a gives intensity at 2.6 eV for one compound, CuInP2S6, at eight pulse energies. Digitized (E in microjoule, I in counts): (0.20,115), (0.63,254), (1.03,371), (1.64,506), (2.28,653), (2.99,823), (3.69,890), (4.28,1080), ±10. A log-log fit of I = cE^n gives n = 0.72 ± 0.01 (statistical). Subtracting a constant B before fitting gives n = 0.84 (B = 40), 0.98 (B = 70), 1.28 (B = 100 counts). A straight line I = 115 + 225E fits with rms 32 counts. So n = 1 follows only with an offset of about 70-110 counts that the paper does not state; its formula is I proportional to P^n. No other compound, and no other band-edge peak, is measured. The 2.6 eV value includes tails of P1 and P3.

**Literature.** Schmidt et al. give an exponent between 1 and 2 for excitonic luminescence and relate it to the exponents of free-to-bound transitions [C-001, abstract].

**Alternatives.** Sub-linearity from heating or saturation, or a background that is itself power dependent; not addressed.

**Standard practice.** P-16: state the background and offset, show log-log data, fit integrated component areas.

**Strongest reading.** In CuInP2S6 the 2.6 eV signal rises monotonically and more steeply than the 2.2 eV signal; it is linear if an unstated constant offset is allowed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Power series with a dark and blank subtraction, fitted component areas, for each compound.
- **Summary:** One energy in one compound; n = 1 depends on an unstated offset (0.72 without it).

### C-02: Sub-linear dependence at 2.2 eV

**Claim (verbatim).** "the low energy peak around 2.2 eV exhibits a sub-linear laser power dependence" (Abstract; p. 6; Fig. 4a)

**Internal evidence.** Same data: (0.20,166), (0.63,285), (1.03,469), (1.64,579), (2.28,662), (2.99,739), (3.69,821), (4.28,874). A pure power law gives n = 0.55 ± 0.03; offsets of 40-100 counts give 0.63-0.80, and 70 gives the quoted 0.70. The dependence is sub-linear for every offset in that range.

**Literature.** The paper reads this as saturation of a limited number of defect sites (p. 6), a common interpretation (general knowledge).

**Alternatives.** Heating at higher pulse energy would also give sub-linearity; it does not change the observation.

**Standard practice.** P-16. The value 0.7 needs the offset to be stated (see C-01); measured in CuInP2S6 only.

**Strongest reading.** The CuInP2S6 signal at 2.2 eV is sub-linear in pulse energy.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Sub-linearity holds under any plausible offset; the value of n does not.

### C-03: Linear dependence attests excitons

**Claim (verbatim).** "The linear laser power dependence of the band edge emission peaks attested to the excitonic nature of the PL" (Conclusions)

**Internal evidence.** The only input is the n near 1 of C-01.

**Literature.** In the model of ref. C-001, excitonic intensity varies as L^k with k between 1 and 2 under suitable conditions [C-001]. k = 1 is compatible with excitons but is also what other recombination routes can give (geminate or trap-limited recombination, or any channel that is linear under its injection regime), so it does not identify them.

**Alternatives.** Defect-mediated or continuum recombination with linear response; not excluded. No exciton binding energy, resonance in absorption, or lifetime is reported.

**Standard practice.** P-9: a second signature of excitons.

**Strongest reading.** The power data do not contradict an excitonic origin.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-001
- **Would settle it:** Exciton resonance in absorption or PL excitation, or lifetime and binding-energy measurements.
- **Summary:** A linear power law does not identify excitons.

### C-04: Defect origin proved by sub-linearity

**Claim (verbatim).** "the sub-linear laser power dependence of the low energy peak ~2.2 eV proved its source to be lattice defects" (Conclusions; Abstract)

**Internal evidence.** n below 1 at 2.2 eV in CuInP2S6 (C-02).

**Literature.** Saturation of a limited number of defect states gives sub-linear exponents (general knowledge; the paper argues the same on p. 6), so the data fit that picture. The cited prior reports do not add power-dependence evidence in the versions read (C-08).

**Alternatives.** Heating, saturation of another channel, or the overlapping tail of P2 and a constant background could shape the exponent. No temperature, lifetime or defect-density variation isolates the 2.2 eV component.

**Standard practice.** P-9: vary defect density (stoichiometry, annealing) and follow the peak.

**Strongest reading.** The sub-linearity is consistent with defect emission; it does not prove it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** PL of crystals with controlled S or Cu deficiency, with lifetime and temperature dependence of the 2.2 eV component.
- **Summary:** A sub-linear exponent is consistent with defects but is not proof.

### C-05: Oxidized vacancy assignment

**Check.** Stated as tentative. It rests on calculated formation energies, a Raman study of exfoliated flakes and other PL reports; no measurement here varies oxidation or vacancy content. Yan et al. attribute their 500-700 nm emission in CuInP2S6 to Cu deficiency [C-007], a different defect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 6; C-007
- **Would settle it:** PL against controlled vacancy content and oxygen exposure.
- **Summary:** A hedged assignment with no test in this work.

### C-06: Defect emission near 2.2 eV in the compounds studied

**Claim (verbatim).** "PL emission from … defect states (~2.2 eV)" (Abstract; Conclusions)

**Internal evidence.** The abstract states it for the bands of all four. Fig. 2a (P1, 2.19 eV, weak) and Fig. 2d (components at 2.14 and 2.20 eV) show it. Fig. 2b (AgInP2S6) has no component there: its lowest is at 2.39 eV. Fig. 2c (CuScP2S6) has only a barely visible component near 2.27 eV.

**Literature.** Ref. 30 (preprint) sees CuInP2S6 defect emission near 2.07 eV [C-004].

**Defence.** The abstract speaks of the four bands collectively and need not mean that each holds a 2.2 eV component, and the power law is measured only in CuInP2S6. As a headline statement it still has to be narrowed to the compounds that show the component; experts may read the collective wording differently.

**Alternatives.** Narrow low-energy features could include instrumental ones; no blank is shown.

**Standard practice.** P-10, P-11: say for which compounds.

**Strongest reading.** A component near 2.2 eV is fitted in CuInP2S6 and AgScP2S6; its defect origin is the subject of C-04.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 2c
- **Would settle it:** Restrict the statement, or show the component with uncertainties in all four.
- **Summary:** The 2.2 eV component is absent or barely present in two of the four spectra.

### C-07: Vacancy formation energies

**Check.** Compares a CuInP2S6 value (0.8-1 eV, ref. 35) with MoS2 (ref. 36) and concludes chalcogen vacancies are the most prevalent defect. The abstract of ref. 35 gives no formation energy [C-013]; the abstract of ref. 36 confirms 2.35 eV for MoS2 in S-rich conditions [C-018]. A comparison with MoS2 cannot rank vacancy types within MCPs, which needs formation energies of Cu, In and P vacancies on the same footing.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-013; C-018
- **Would settle it:** Formation energies of all native defects under the same chemical potentials.
- **Summary:** The CuInP2S6 source value could not be checked.

### C-08: Prior reports of sub-linear behaviour

**Check.** Preprints of refs. 32 and 33 report defect PL but no power series [C-002, C-003]; abstracts of refs. 22 and 29 concern nonlinear absorption and report no PL power dependence [C-014, C-015]; ref. 28 abstract mentions PL only in passing [C-012]. Published versions were not opened, so the citation cannot be ruled wrong.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-002; C-003
- **Would settle it:** The specific figures in refs. 22, 28, 29, 32, 33, or removal of those without them.
- **Summary:** No opened version shows the cited power dependence.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
