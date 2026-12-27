# Review of "Raman Scattering Evidence for Fluctuating Kagome-Plane Moments in B ∥ [111] in Pr2Zr2O7 pyrochlore"

| | |
|---|---|
| Paper | arXiv:2609.24696, version v2 (29 Nov 2026) |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-18): no comment, journal reference, correction or retraction; no ancillary files |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0 to 6). Phase 7 ran in a fresh sub-agent on the same model; effort: none exposed (the tool shows no effort setting for sub-agents) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Supporting information referred to on p. 4 (spectral-weight calculation) was not available; claims resting on it are marked Cannot Evaluate. Two cited sources ([11], [17]) could not be opened, so statements resting on them are unverified.

## 1. Summary

The paper reports magneto-Raman spectra of the 9 meV crystal-field transition (Eg to A1g) of Pr3+ in Pr2Zr2O7 at 2 K up to 14 T. For B ∥ [100] the lines follow a Zeeman calculation to about 10 % between 2 and 8 T. For B ∥ [111] the α sites (one in four) show a line that follows the static Zeeman shift, and most of the remaining spectral weight, assigned to the kagome (β) sites, stays at its zero-field energy and broadens with field. The paper interprets this as β moments fluctuating between Zeeman levels at an energy scale of 2 meV and as an explanation of the reduced [111] magnetization and further evidence for quadrupolar interactions. What holds: the experimental anomaly. My own single-ion calculation with the paper's crystal-field parameters puts the static β line about 0.9 meV above where the data show it, with a robustness range of about ±0.2 meV. What does not hold as written: that this is evidence of fluctuating moments, because the exchange model that gives the broadening at 14 T and 2 K does so through symmetric exchange rates that conflict with the thermal populations it uses, and because no temperature, angle or second-probe test separates fluctuations from static alternatives; and that the result explains the reduced magnetization or evidences quadrupolar interactions, which is not shown and which the paper's own numbers do not support.

**In plain language.** The authors cooled a crystal to 2 K, put it in a strong magnetic field and shone laser light on it to watch how the energies of the magnetic ions change. Most ions behaved as expected. For the three-quarters sitting in the kagome planes, one spectral line did not move as expected, and the authors say these ions flip rapidly. The unexpected line is real; the claim that the ions flip rapidly, and that this explains why the sample is less magnetic than predicted, is a hypothesis that the data and the simple model they use do not establish.

## 2. What the paper establishes

- **The method and the baseline.** The zero-field levels follow from the stated crystal-field parameters (A-03; my own diagonalization reproduces them to about 1 meV), the 2 K and 5 K [100] spectra show the expected thermal population of the upper Zeeman level (B-02), and the temperature is plausible (A-02).
- **The α line.** The line from the one-in-four sites whose axis is parallel to the field shifts as the static single-ion calculation says, within about 0.2 meV (C-01).
- **The central observation.** At 14 T and 2 K the dominant β line sits at 9.2 ± 0.1 meV, the zero-field energy, and is broadened, where a static, fully polarized single-ion β site would give 10.1 meV (C-02, D-01). The size of the discrepancy, about 0.9 meV, is about nine times the reading uncertainty and about four times the sensitivity to a 6° field tilt or to a 20 % error in the Zeeman coupling. Orientation spread and a transverse-field distribution of the size of [10] both push the β line up, not to the zero-field energy (C-05). By symmetry the weight outside the α line belongs to the β ions (C-03). The effect is visible in the raw waterfall plot, so it does not depend on a statistical test.
- **Cited statements.** [16] confirms that the [111] magnetization is below the Ising expectation at 90 mK and that its diffraction refinement was non-unique (E-06, F-03, part of E-01); [14] confirms dynamic kagome ice in Nd2Zr2O7 (F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The data do not establish fluctuating moments (D-02, D-03, D-05, D-06)

The headline interpretation (D-02, D-03) is that the β moments fluctuate between Zeeman levels at about 2 meV. What the evidence shows is a non-static β line; the step to dynamics rests on the model of Eq. 3 and has three problems.

1. **The model's broadening comes from symmetric exchange rates, not from thermal populations (D-05).** Eq. 3 has equal up→down and down→up rates (off-diagonal −ωf/2), but weights the two lines with the thermal populations, which at 14 T and 2 K are 1 and 2 × 10⁻⁴ (the paper notes that the upper level "has negligible thermal population", p. 7). A process with a 2 K bath has to satisfy detailed balance, and a 2 meV rate out of a level 1.48 meV lower than its partner is not available at 0.17 meV. In my reconstruction (Topic 2 of `05_methods.md`, assuming Γ = 0.7 meV) Eq. 3 as printed gives FWHM 1.55 meV and a peak at 9.54 meV at 14 T, against 0.70 meV and 10.02 meV for the static line; with the same ωf = 2 meV and detailed-balance rates the line is unchanged (0.70 meV, 10.02 meV), and so it is for any rate from 0.01 to 10⁴ meV (extra width at most 0.0004 meV). The broadening and the missing shift of the simulation therefore do not arise from the populations the paper describes. The paper also reports that the model peak drifts up by about 0.3 meV where the data do not (p. 6), and does not state Γ, ωm or the weights.
2. **No test separates fluctuations from static alternatives (D-02, D-06).** One crystal, one temperature (2 K) and one field direction are shown. A fluctuation interpretation predicts a temperature and a field-angle dependence; neither is presented. Static alternatives that differ between α and β sites are not tested: a field-induced magnetoelastic distortion (the paper itself raises a deformation above 11 T for [100]), coupling of the 9 meV final state to phonons (the authors' earlier work stresses dynamic lattice effects for these lines [17]), molecular fields. I have no evidence for any of these; the point is that the paper offers none against them beyond C-05, and calls the evidence "robust" (D-06).
3. **Internal tension with the magnetization (D-02).** A line at the exchange-averaged position implies a vanishing mean β moment, but Fig. 4 needs the β sites to carry 65 to 85 % of their single-ion moment at 7 T (D-02 block); the Raman line at 14 T would indicate at most about 20 % of the static polarization. The fields differ (7 T and 14 T), the paper does not reconcile them, and the expected trend with field is the opposite.

Also relevant: at 14 T the Zeeman energy of a β moment is 1.48 meV (17 K) against an interaction scale the paper quotes as about 1 K; the paper calls fluctuations at 2 meV at 14 T "an unconventional result" and the precedent [14] is at fields of the interaction scale. What would resolve it: the temperature dependence of the β line (for example 2 to 20 K) and its dependence on the field angle near [111], with fitted positions and widths; a model with detailed-balance rates; ideally a second probe of dynamics.

#### I-2: The implications for magnetization and quadrupolar interactions are not supported (E-02, E-03)

E-02 (the explanation of the reduced [111] magnetization): no estimate links the fluctuation model to a magnetization. The paper's own numbers give either no reduction (with thermal weights the polarization is already in the single-ion value: 97 % of the β moment at 7 T, 1.4 % of M[111]) or about half the measured M (with equal weights, M[111] ≈ 0.62 to 0.69 µB against 1.17 ± 0.02). The deficit in Fig. 4 is not specific to [111]: against the single-ion expectation M[100] is 14 to 26 % low and M[111] is 4 to 18 % low (E-01). The discrepancy cited is from 0.09 K [16] and below 0.06 K [11], while the Raman data are at 2 K. The body of the paper says "We therefore suggest"; the abstract says "natural explanation". E-03 (further evidence of dipole-quadrupole properties): the argument is that fluctuations at 14 T "suggest high values of the quadrupolar interactions"; no measurement discriminates quadrupolar from other mechanisms, and the scale required (2 meV, about 23 K) is about 20 times the interaction scale quoted. What would resolve it: a calculation of M[111](B, T) from the model with its rates, and spectra below 2 K where the discrepancy was measured.

## 4. Minor and cosmetic points

- B-01: "quantitatively described" has no uncertainties or residuals; the G1→G2 markers in Fig. 1d lie about 0.25 meV above the plotted line at 4 T; high-field deviations of up to 10 % are left unexplained; Δi = 0.3 meV is a single value where [10] gives a distribution.
- B-03: the 0.3 meV linewidth decrease is compared with Γ = 0.27 meV of [10], a different quantity; no calculation.
- C-04: the "at least 70 %" statement rests on the supporting information, which was not available (Cannot Evaluate); the arithmetic of 0.247 against 0.33 is consistent (74 % to 79 %). The equal Raman cross-section assumption for α and β is not examined.
- D-04: "well reproduced" is by eye, with a stated 0.3 meV peak drift the data do not show.
- D-07, E-07: "fluctuations" and "probe of dynamics" inherit D-02.
- E-01: the cited deficit at 90 mK is confirmed; the paper gives no expected value for its own Fig. 4 data.
- E-04, F-01: [11] was not opened; the crossover extrapolation and the 2 T transition are not checked.
- E-05: the non-unique [111] refinement in [16] is a model degeneracy at 90 mK, not a time-scale effect; the paper's reason is conjecture.
- Cosmetic: "ωm = (ωup − ωdown)/2 denotes the mean frequency" should be the sum; "meV timescale" is an energy; the signs of ΔωZ in the text and in Eq. 3; "B > kT" written as a field condition in the Fig. 2 caption; "plains" for "planes"; data available "on a reasonable request" only.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[16] (read in full): supports the three citation statements it is used for (E-01, E-06, F-03); the extra use in E-05 goes beyond it. [10] (full text): supports the size of the transverse-field scale (0.27 meV, a Lorentzian distribution); the paper uses a single value. [14] (full text): supports the Nd2Zr2O7 statement; a different regime from this paper's. [11] and [17]: the records match but the sources could not be opened, so the statements that rest on them (F-01, E-04, A-03) are unverified or Cannot Evaluate. The remaining references are background and were not read. The reference list gives no titles or DOIs; I located records by search.

## 7. Methods

Sound: crystal-field parameters that reproduce the zero-field spectrum; the thermal-population treatment at 5 K; an in-sample control (the α line and the [100] data follow the static model in the same measurement), which rules out instrumental drift as the origin of the β anomaly. Gaps: no uncertainties or fits, no peak positions or widths against field for [111], one crystal and one temperature, no description of data processing, no sample thermometry, unspecified model inputs, data on request, supporting information not available (Topics 1 to 8).

## 8. What would settle the open questions

1. The temperature dependence (2 to about 20 K) and field-angle dependence of the β line at 14 T, with fitted positions, widths and uncertainties. **Smallest set for I-1.**
2. A line-shape model with detailed-balance rates and a stated origin of the rate, fitted to the field and temperature series; all inputs stated.
3. A power series at 14 T and a statement of the sample temperature.
4. The same series on a second crystal, and alignment accuracy.
5. The supporting information with the spectral-weight calculation; the raw spectra deposited.
6. For I-2: a calculation of M[111](B, T) from the model, compared with the same-orientation single-ion expectation using a stated calibration, and Raman spectra below 2 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: the kagome-site CEF line does not split or shift as expected and broadens strongly with field | established |
| C-03: the spectra separate into triangular and kagome responses | established |
| D-01: this behaviour is inconsistent with a static polarized configuration | established |
| D-02: moments fluctuating in kagome planes are detected | established in part |
| D-03: a motional-narrowing description with fluctuation on a meV timescale captures it | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystals grown and aligned by XRD | 1 | Supported | none | Medium |
| A-02 | measured at 2 K, fields to 14 T | 1 | Supported | none | Medium |
| A-03 | six zero-field CEF transitions assigned from [17] | 1 | Supported | none | Medium |
| A-04 | samples characterized by magnetization | 1 | Supported | none | Medium |
| B-01 | [100] modes quantitatively Zeeman | 1 | Partially Supported | Minor | Medium |
| B-02 | 5 K simulation reproduces spectra | 1 | Supported | none | Medium |
| B-03 | linewidth decrease agrees with disorder of [10] | 1 | Partially Supported | Minor | Medium |
| C-01 | α line follows Zeeman, full polarization | 2 | Supported | none | Medium |
| C-02 | β line does not split, broadens | 2 | Supported | none | Medium |
| C-03 | spectra separate into α and β responses | 2 | Supported | none | Medium |
| C-04 | at least 70 % from well-oriented domains | 2 | Cannot Evaluate | Minor | Low |
| C-05 | disorder cannot explain β deviation | 2 | Supported | none | Medium |
| D-01 | inconsistent with static polarized state | 2 | Supported | none | Medium |
| D-02 | detection of fluctuating kagome moments | 3 | Partially Supported | Major | Medium |
| D-03 | motional-narrowing, meV timescale | 3 | Partially Supported | Major | Medium |
| D-04 | line shape well reproduced with ωf = 2 meV | 2 | Partially Supported | Minor | Medium |
| D-05 | model valid for CEF excitations | 2 | Unsupported | Major | Medium |
| D-06 | evidence for fluctuations is robust | 3 | Partially Supported | Major | Medium |
| D-07 | fluctuations only in kagome planes in [111] | 2 | Partially Supported | Minor | Medium |
| E-01 | magnetization lower than expected [16], [11] | 2 | Partially Supported | Minor | Medium |
| E-02 | natural explanation of reduced magnetization | 3 | Unsupported | Major | Medium |
| E-03 | further evidence of dipole-quadrupole properties | 2 | Unsupported | Major | Medium |
| E-04 | crossover above 10 T by extrapolation | 2 | Cannot Evaluate | Minor | Low |
| E-05 | neutron diffraction too slow to see it | 2 | Unsupported | Minor | Medium |
| E-06 | [16] diffraction non-unique | 1 | Supported | none | High |
| E-07 | Raman a sensitive probe of dynamics | 1 | Partially Supported | Minor | Medium |
| F-01 | transition at about 2 T [11] | 1 | Cannot Evaluate | Minor | Low |
| F-02 | dynamic kagome ice in Nd2Zr2O7 [14] | 1 | Supported | none | High |
| F-03 | no conclusive neutron evidence [16] | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Petit et al., Phys. Rev. B 94, 165153 (2016) [16] | full_text | confirmed |
| C-002 | J.-J. Wen et al., Phys. Rev. Lett. 118, 107206 (2017) [10] | full_text | confirmed |
| C-003 | E. Lhotel et al., Nat. Commun. 9, 3786 (2018) [14] | full_text | confirmed |
| C-004 | N. Tang et al., JPS Conf. Proc. 30, 011090 (2020) [11] | metadata | unverified |
| C-005 | Y. Xu et al., Phys. Rev. B 104, 075125 (2021) [17] | metadata | unverified |
| C-006 | S. Koohpayeh et al., J. Cryst. Growth 402, 291 (2014) [34] | metadata | unverified |
| C-007 | T. A. Bojesen, S. Onoda, Phys. Rev. Lett. 119, 227204 (2017) [13] | metadata | unverified |
| C-008 | T. An, F. Desrochers, Y. B. Kim, Phys. Rev. B 112, 195109 (2025) [12] | metadata | unverified |
| C-009 | N. Martin et al., Phys. Rev. X 7, 041028 (2017) [18] | metadata | unverified |
| C-010 | S. Muhammad et al., Phys. Rev. B 114, 105139 (2026) [33] | metadata | unverified |
| C-011 | R. Schaffer et al., Phys. Rev. B 88, 174405 (2013) [15] | metadata | unverified |
| C-012 | R. Kubo, Adv. Chem. Phys. 15, 101 (1969) [23] | none | unverified |
| C-013 | K. Yakushi, Crystals 2, 1291 (2012) [24] | metadata | unverified |
| C-014 | N. Hassan et al., Science 360, 1101 (2018) [25] | metadata | unverified |
| C-015 | Y. Xu et al., Phys. Rev. B 105, 075137 (2022) [21] | metadata | unverified |
| C-016 | K. A. Ross et al., Phys. Rev. Lett. 103, 227202 (2009) [22] | metadata | unverified |

## Appendix C: Limits of this review

- Supporting information (the spectral-weight calculation, p. 4) was not supplied; C-04 is Cannot Evaluate.
- [11] and [17] could not be opened (the publisher host was refused by the session's network policy; no open copy was found). [34], [12], [13], [15], [18], [21], [22], [24], [25] and [33] were checked as records only; [23] was not located. [23], [24], [25] (basis of the line-shape model) were not opened; the detailed-balance argument in D-05 is a property of the model, not a literature claim.
- The calculations in Topic 2 are mine, made with the paper's Table I and Eq. 1–2; I could not compare them with the paper's own calculation, which is not shown, and my [100] E(1) shift is 22 % above the data. The Eq. 3 reconstruction assumes Γ = 0.7 meV and my reading of the equation.
- Values read off plots (Figs. 1d, 3c, 4) carry reading uncertainties of 0.05 to 0.1 meV (spectra) and 0.02 µB (magnetization); the line widths of Fig. 3c are estimated by eye.
- No search for uncited relevant work was made, and background references were not read.
- Quotations and the claim texts were matched mechanically against the paper's text.
