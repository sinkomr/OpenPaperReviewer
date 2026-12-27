# Phase 3: Group E, optical response

Figures re-read for this group: Fig. 4(a), (b) and insets, Fig. 5(a), (b) and inset, Fig. S6. References opened for this group: [46], [51], [52], [56], [57], [58], [59], [6] (full text of the arXiv or publisher versions); [53] and [54] could not be opened beyond the bibliographic record. Recomputed numbers are in `07_verification.md`, section 2.

### E-01: plasma edge and Drude response consistent with transport

**Claim (verbatim).** "The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude response, consistent with the bulk electrical transport data." (Abstract; Sec. III.D, pp. 6-7; Figs. 4, 5)

**Internal evidence.** Fig. 4(a): in the far infrared the reflectivity falls from about 80% to about 40%, and the loss-function peak moves from 230 cm^-1 (295 K) to 278 cm^-1 (5 K). Fig. 4(b) inset: a Drude term, two phonons and Lorentz terms fit the 5 K spectrum. Fig. 5(a): the conductivity from the Drude parameters is 133 S cm^-1 at 5 K, about 129 at its minimum near 35 K and 162 at 295 K; transport gives 149, 119 and 220 (all read from Fig. 5(a)). The minimum and the rising trend are common, but the optical value changes by 26% between 35 and 295 K and the transport value by 85%, and the two differ by -11% (5 K) and -26% (295 K). The text concedes that the minimum and the temperature dependence "are more pronounced in the transport data". A single Drude term is used although the Hall data indicate at least two carrier types; gamma = 262 cm^-1 at 5 K is twice the lowest measured frequency (130 cm^-1); uncertainties are given for omega_p^scr only. With gamma close to omega_p^scr the undamped relation omega_p^scr = omega_p / sqrt(eps_inf) is not exact (a damped Drude loss function with the fitted values peaks near 247 cm^-1, against 278 reported; `07_verification.md` section 2).

**Literature.** The paper compares the trend with GdPtBi [C-001], which shows the opposite sign; no source tests the transport consistency.

**Alternatives.** The agreement of the trends may be partly accidental, since one Drude term absorbs weight that belongs to other low-frequency terms (the broad L1 oscillator) and to multiband conduction.

**Standard practice.** Report fit uncertainties, check the degeneracy between the Drude and low-energy Lorentz terms, and compare with a Hagen-Rubens extrapolation (P-4, P-27).

**Strongest reading.** A far-infrared plasma edge and Drude response whose weight grows on cooling are observed; the derived conductivity follows the sign of the transport trend and its minimum near 35 K but not its size (changes in the ratio of about 1 to 3).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a), Sec. III.D
- **Would settle it:** The Drude-Lorentz fit parameters with uncertainties and a test of the dc limit against the measured resistivity on the same crystal.

### E-02: omega_p and gamma account for sigma_dc(T)

**Claim (verbatim).** "According to Eq. 3, the combined evolution of ωp and γ accounts for the characteristic temperature dependence of σdc and, correspondingly, ρ, in agreement with the transport data and with similar behavior reported for HoPdBi [6]." (Sec. III.D, p. 7)

**Internal evidence.** Eq. (3) is applied consistently: omega_p = 180.3 meV and gamma = 262 cm^-1 give about 135 S cm^-1 (reported 133), and sigma(295 K)/sigma(5 K) = (150.5/180.3)^2 / (152/262) = 1.20 against 1.22 from the figure. The two inputs act against each other: omega_p^2 falls by 30% on warming while gamma falls by 42%, so the optical resistivity rises on cooling through the scattering rate while the Drude weight also rises on cooling, i.e. no carrier freeze-out is seen. The rise of gamma on cooling is not explained. The size of the temperature dependence is not reproduced (E-01).

**Literature.** [6] (C-011) contains no optical data, so "similar behavior" can refer only to the resistivity maximum. Eq. (3) is cited to a textbook [55] (C-015, bibliographic record only; the reference text is incomplete).

**Alternatives.** See E-01.

**Standard practice.** Uncertainties on omega_p and gamma carried into sigma_dc (P-4); a comparison on the same crystal.

**Strongest reading.** Eq. (3) with the fitted omega_p and gamma reproduces the sign of the transport trend and the minimum near 35 K, about a third of its size; the increase of gamma on cooling is what produces the resistivity rise.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** Fit uncertainties on omega_p and gamma and measured optical and transport data on one crystal.

### E-03: no clear linear-in-frequency conductivity

**Claim (verbatim).** "In contrast to the characteristic feature of three-dimensional Dirac and Weyl semimetals, the optical conductivity of DyPtSb does not exhibit clear linear-in-frequency behavior at low energy." (Abstract; Sec. III.D, p. 6; Fig. 4(b))

**Internal evidence.** Fig. 4(b) inset (5 K): between 130 and about 2000 cm^-1 sigma_1 is low (about 75 to 120 S cm^-1), set by the Drude tail, two phonons and a broad L1 term, and rises steeply only above about 2000 cm^-1; no straight segment through the origin is visible. The statement is hedged ("clear"). The measured window starts at 130 cm^-1, whereas GdPtBi shows its linear regime between 50 and 800 cm^-1 below 50 K.

**Literature.** [46] (C-001) reports the linear regime and ties it to the chemical potential sitting at the node and to a very small Drude term.

**Alternatives.** A modest linear interband term could sit under the Drude tail and the L1 hump; the paper neither subtracts the Drude part nor fits a linear term (P-8, P-27, P-28).

**Standard practice.** A null on linearity is normally shown after subtracting the intraband part.

**Strongest reading.** As written: no clear linear-in-frequency conductivity appears in the measured range; its diagnostic power is limited (E-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: no triple points because no linear conductivity

**Claim (verbatim).** "The absence of such power-law behavior suggests that DyPtSb lacks the three-fold band crossings present in GdPtBi." (Sec. III.D, p. 6)

**Internal evidence.** Only Fig. 4(b) is offered. No spectrum is calculated for DyPtSb. With Hall densities near 10^18 cm^-3 and omega_p = 1450 cm^-1 the chemical potential is far from any node, and interband absorption of a doubly degenerate cone starts at 2 mu: about 0.17 eV (1300 cm^-1) for a velocity of 3 x 10^5 m s^-1 and about 0.55 eV (4500 cm^-1) for 10^6 m s^-1 at n = 2.5 x 10^18 cm^-3 (my estimate with assumed velocities; a single Weyl node gives 0.21 and 0.70 eV), at or above the high end of the range searched.

**Literature.** [46] (C-001) states that the linear regime needs 2 mu below the measurement window and that other band structures "may also provide similar" conductivity.

**Alternatives.** (1) A crossing present but blocked by the chemical potential; (2) a linear term hidden under the Drude tail; (3) no crossing. The paper separates none.

**Standard practice.** A band-topology inference from an optical null needs a calculated interband conductivity for the candidate structure at the measured density (P-7, P-28, P-30).

**Strongest reading.** No GdPtBi-like triple-point response is seen; the absence of crossings is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-001
- **Would settle it:** A calculated interband conductivity for the paper's own band structures at the measured density, compared with the Drude-subtracted spectrum.

### E-05: plasma frequencies "slightly larger, but of the same order" as GdPtBi

**Claim (verbatim).** "Their absolute values are slightly larger, but of the same order as those reported for GdPtBi [46], although the temperature evolution differs." (Sec. III.D, p. 7; Fig. 5(b))

**Internal evidence.** Fig. 5(b): omega_p = 180.3 meV (1454 cm^-1) at 5 K and 150.5 meV (1214 cm^-1) at 295 K; omega_p^scr = 34.4 meV (278 cm^-1) at 5 K and 28.7 meV (230 cm^-1) at 295 K.

**Literature.** [46] (C-001, full text of the arXiv version) gives an unscreened plasma frequency of about 300 cm^-1 at 10 K and epsilon_inf of 70 to 100, so a screened value of about 30 to 36 cm^-1 (my arithmetic). DyPtSb is larger by about 4.8 times (unscreened) and 8 to 9 times (screened). That is not "slightly larger", and the screened ratio approaches an order of magnitude.

**Alternatives.** A different definition of the quantities in [46] would remove the discrepancy; both are plasma frequencies in wavenumber units, so the comparison is like for like.

**Standard practice.** Compare literature values for the same quantity and temperature (P-14, P-16, P-28).

**Strongest reading.** The plasma frequencies of DyPtSb are about 5 (unscreened) and 8 to 9 (screened) times those of GdPtBi at 5 to 10 K.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 5(b)

### E-06: Drude weight proportional to T^2

**Claim (verbatim).** "The resulting Drude spectral weight is therefore expected to follow WD ∝ ωp^2 ∝ T^2 [57–59], as experimentally observed for the well known Dirac semimetal Cd3As2 [51] and the Weyl semimetal TaAs [52]." (Sec. III.D, p. 8)

**Internal evidence.** This is an imported statement; no DyPtSb data enter it.

**Literature.** [57] (C-005): the weight is proportional to mu^2 + pi^2 T^2 / 3, so T^2 dominates when T exceeds the chemical potential. [58] (C-006) and [59] (C-007) give T^2 (mu^2) corrections. [56] (C-004): n + p goes as T^3 above the Fermi temperature in Na3Bi films. [51] (C-003): "The Drude weight exhibits a quadratic temperature dependence" in a Cd3As2 film at 80 to 400 K. [52] (C-002, arXiv version): the plasma frequency falls only slowly on cooling (about 25% between 5 and 300 K by my reading), and the T^2 law found there is for the Drude width, not the weight.

**Alternatives.** Not applicable to a citation statement.

**Standard practice.** Cite for the quantity actually measured (P-28).

**Strongest reading.** A T^2 Drude weight is expected near neutrality and is observed in a Cd3As2 film; for TaAs the cited work supports a weak decrease of the plasma frequency on cooling and a T^2 scattering rate.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High

### E-07: argument against a dominant massless-Dirac contribution

**Claim (verbatim).** "the absence of a Dirac-like optical power law, the opposite trend of ωp, and the multiband Hall response argue against a dominant massless-Dirac contribution." (Sec. III.D, p. 8)

**Internal evidence.** Three legs. (1) No linear conductivity: limited diagnostic power (E-04). (2) The trend of omega_p: for a doped cone at fixed carrier density, the cited weight formula [C-005] with the chemical potential following the density gives a weight that first falls (to about 0.8 of its T = 0 value near T = 0.3 mu_0/k_B) and rises as T^2 only above about 0.75 mu_0/k_B (my calculation, `07_verification.md` section 2), so a falling omega_p on warming is not diagnostic; the paper lists "a shifting chemical potential" among its caveats. (3) A multiband Hall response does not exclude one Dirac pocket among several; the fitted multiband parameters are in any case unreliable (C-04).

**Literature.** See E-06.

**Alternatives.** A doped cone, or a Dirac pocket coexisting with heavier bands.

**Standard practice.** An exclusion needs a diagnostic that differs between the cases (P-7, P-14, P-28).

**Strongest reading.** The data show no sign of a near-neutral Dirac or Weyl semimetal like GdPtBi or Cd3As2; they do not exclude Dirac-like pockets in a doped multiband system, which the paper itself acknowledges.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** Temperature-dependent optics together with a calculated Drude weight for the doped band structure.

### E-08: low-carrier, narrow-gap semimetal or semiconductor-like state

**Claim (verbatim).** "DyPtSb is better described in terms of a low-carrier, narrow-gap semimetal or semiconductor-like state" (Sec. III.D, p. 8)

**Internal evidence.** Net Hall density near 1.5 x 10^18 cm^-3 and omega_p = 180 meV (which needs an optical mass of about 0.04 m_e at n = 10^18 cm^-3, my arithmetic) support "low-carrier". The 27 meV gap is a calculation (functional-dependent, F-01). Not reconciled: electron and hole densities of order 10^18 cm^-3 at 2 K against a gapped structure; a Drude weight that rises on cooling (E-02), which excludes thermal activation of carriers; and an optical window that starts at 16 meV, so no gap is seen or excluded below that.

**Literature.** [53] and [54] could not be opened (E-09).

**Alternatives.** A degenerate, extrinsically doped small-gap semiconductor and a semimetal with a small band overlap both fit the data.

**Standard practice.** A gap is established by activation analysis, optics or tunnelling (P-7, P-13, P-30).

**Strongest reading.** DyPtSb is a low-carrier conductor (about 10^18 cm^-3) with a metallic-like Drude response and a calculated small or zero gap; the data do not choose between narrow-gap semiconductor and semimetal.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** A resistivity activation analysis on several crystals and a low-energy optical window extended below 10 meV.

### E-09: consistent with calculated optics of Li- and Sb-based half-Heuslers

**Claim (verbatim).** "consistent with theoretical optical results for Li- and Sb-based half-Heusler compounds [53, 54]" (Sec. III.D, p. 8; also pp. 6-7)

**Check.** Both sources could be read only as bibliographic records (publisher and repository hosts were not reachable): by title [53] concerns the compounds MCoSb (M = Ti, Zr, Hf) and [54] LiSnAl and LiSiIn, none of them a rare-earth compound (C-012, C-013). What they predict for the optical response, and whether the gaps are narrow, cannot be judged here. The paper itself says the comparison "should not be overinterpreted".

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** The calculated spectra and gaps of [53] and [54] set beside the measured DyPtSb spectra.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-03 (E-04, E-07, F-05), E-07 (E-08), E-02 (E-01)
- Registry changes made in this phase: none
