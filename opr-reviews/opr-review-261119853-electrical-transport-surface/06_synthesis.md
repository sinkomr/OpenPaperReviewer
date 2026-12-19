# Review of "Electrical transport of surface-bound electrons on annealed solid neon"

| | |
|---|---|
| Paper | arXiv:2611.19853, v1 (15 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the Sommer-Tanner response of electrons on liquid helium and on annealed solid-neon films, shows that the interelectrode cross-talk on neon depends on thermal history and that annealing largely removes this, and reports that the electron response on neon departs strongly from the lumped-element model. From the in-phase signal alone it extracts a resistance whose rise between 16 and 20 K follows the neon vapour-scattering rate, and from the fit infers a mobile-electron density more than 100 times below the screening value and a roughness-limited mobility of 41-94 m^2/Vs. The helium benchmark and the annealing study hold (A-08, B-05, B-07). The neon density and mobility values are model-conditional (E-02, E-04): the circuit model used to define R misses the quadrature by ~15x, V0 is estimated rather than measured, the high-temperature points rest on sub-microvolt signals after subtracting a millivolt-level cross-talk, and the electron-neon scattering length used (0.38 A) is about three times the values in the opened literature (D-05), which alone shifts ns and mu by ~10x. The single most important reason is that no independent measurement of density or mobility tests the in-phase extraction on neon.

**In plain language.** The authors put electrons on frozen neon and measured how easily they move, using a method that works well on liquid helium. They found that slowly warming the neon makes the measurement stable, but the electrons' signal on neon does not look like the method's textbook model. Using part of the signal anyway, they conclude that far fewer electrons are mobile than expected and that those electrons move unusually easily. Those conclusions depend on several assumptions, one of which (a scattering constant for neon) differs from published values, so the numbers are uncertain by about a factor of ten.

## 2. What the paper establishes

- **Helium benchmark (A-02 to A-08).** On liquid helium the Bessel-series model fits the Argand plot (A-03), the in-phase resistance is linear in the calculated vapour-limited inverse mobility (A-06), and the fitted density 1.2e12 m^-2 agrees with screening (A-04). Validating the analysis on a known system before applying it to neon is a strength. All recomputed numbers agree.
- **Cross-talk and annealing (B-01, B-02, B-04 to B-08).** Fig. 3 shows clearly that Cc between Corbino electrodes under ~1 mm of solid neon shows cooling-warming hysteresis above ~13 K, drifts down during annealing, and that annealing at 18.2 K removes the hysteresis almost completely for the sample shown. Since a 1% change of Cc is ~12 uV of in-phase cross-talk, comparable to the whole electron signal, this is a useful practical result for anyone using this method on solid neon. The paper correctly notes that it says nothing about surface morphology (B-08).
- **The neon response departs from the lumped model (C-02, C-05).** The measured in-phase signal peaks at ~45 uV against 255 uV predicted, and the quadrature is ~15x smaller than predicted.
- **The extracted quantity rises exponentially between 16 and 20 K (D-02)**, with a temperature dependence that tracks the calculated neon vapour density with only an amplitude and offset fitted. This is a genuine shape test.
- Arithmetic throughout is reproducible from the stated inputs (C-01, C-04, D-04, E-06), and the paper states its own limitations openly (Sec. VI).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails outright; the problems below leave narrower forms of the headlines standing.

### 3.2 Major

**M1. Resistance from the in-phase signal where the circuit model fails (D-01, D-07, C-06).** Eq. 5 is used with V0 = 255 uV from a scaled, unmeasured C = 0.42 pF (C-04). By the paper's own numbers the low-temperature plateau R ~ 1.1 MOhm is Eq. 5 evaluated at the largest measured Vx (~45 uV), so its level encodes the signal deficit relative to the assumed V0; at that R the same model predicts Vy ~ -92 uV versus ~ -6 uV measured (Fig. 4). Only the lumped model is tested on neon; the Bessel-series model that fitted helium is not (C-06). A smaller coupling area, a distributed response or immobile charge would each make the Eq. 5 quantity differ from the sheet resistance. Resolve by fitting the Bessel model to the neon data and showing R(T) is insensitive to V0 and frequency.

**M2. High-temperature points rest on sub-microvolt signals (D-01, D-03, D-06, E-01).** At R = 10-14 MOhm the model gives Vx ~ 0.3-0.7 uV, while the in-phase cross-talk subtracted is ~1.2 mV, measured in a separate warming run. Repeatability at the 0.03-0.05% level is not shown, no raw signal or noise floor is given, and the slope that fixes ns/gamma comes from these points (Methods Topic 2).

**M3. Scattering-length input contradicted by the literature (D-05).** The paper uses as = 0.38 A from a density-functional study of localized electrons in fluids [29] (abstract checked; value not visible). Fedus (2014) gives 0.227 a0 and O'Malley (1963) about 0.24 a0 for the neon s-wave scattering length (~0.12 A; C-001, C-002, abstracts). With A = 4 pi as^2 the cross section would be ~10x smaller, making ns ~1.6-1.8e9 m^-2 and mu ~850-950 m^2/Vs. The qualitative direction of E-02 and E-04 survives; the numbers do not. Resolve with a justified momentum-transfer cross section for 1-2 meV electrons and a sensitivity analysis.

**M4. Density and mobility are model-conditional, with no independent check (E-02, E-04, E-05).** ns depends on gamma transferred from helium (with a fitted pool diameter) to a thinner neon sample, on C, on A and b, and on a T-independent RS that the paper itself says may not hold up to 20 K (D-06). No uncertainty is given for any quantity. The "higher than previously reported" comparison (E-05) sets a fitted-density mobility against earlier values that used the screening density; with the screening density this paper's data give ~0.6 m^2/Vs (E-06). Resolve by magnetoconductance on the same sample, which the paper proposes.

**M5. Interpretation of the 10-16 K excess and of the probe's significance (D-08, F-04).** The excess over the T-independent RS model is shown for one sample, is of the size that small errors in V0/Vx would produce, and is not distinguished from model or processing artefacts. The suitability of surface electrons as a morphology probe is a hypothesis: no morphology was measured or varied.

## 4. Minor and cosmetic points

- B-03: "structural changes ... in the bulk" is not separated from thickness change by sublimation or redistribution; CBT before and after anneal would decide it.
- C-03, E-03: the two other samples differ ~4x in signal size; their thickness, anneal protocol, R(T) and fits are not shown, but their density and mobility values are quoted.
- F-01: the Intro says the low density "implies" bulk charging; the Discussion calls it "a possible reason" and lists surface trapping as an alternative.
- Thermometry (type, location, calibration) is not given; a 0.2 K offset changes the neon vapour pressure by ~16% at 18 K (Methods Topic 4).
- Sec. III says "dashed line in Fig. 2(c)"; the dashed sigma^-1 fit is in Fig. 2(b).
- Temperature range for helium: 1.17-2.17 K in the text, 1.17-2.3 K in the Fig. 2 caption.
- p. 6 gives "V0 = Vin(C/C0)" without G, then V0 = Vin G(C/C0).
- C-01: 2.7e12 m^-2 recomputes as 2.8e12 m^-2 from the stated values.
- C0 = 164.674 pF is given to six significant figures with no uncertainty.
- Typos: "Argant", "shower", "Rs" vs "RS".
- Reference list: [3] and [9] have truncated author names; [8] article number printed 025603 (record 250603); [27] "Harris-Lower" (record Harris-Lowe); [33] volume 83 (record 85); [35] author formatting; [30] is a bare URL with no title.
- F-03: the 0.7 eV surface barrier is uncited.

## 6. References

- [29] Ebner and Punyanitya (C-003): abstract read; it is a density-functional theory of localized electron states in fluids using a contact potential. Whether it reports 0.38 A could not be judged. Independent values (C-001, C-002) contradict 0.38 A as the neon scattering length.
- [30] NIST WebBook (C-006): not reachable; Antoine coefficients and their validity for the solid remain unverified. The arithmetic of Eq. 6 reproduces the quoted 1.5 and 39 mbar.
- [25] Saitoh (C-004): abstract confirms treatment of electron-gas-atom scattering on helium; formula not visible. The paper's helium numbers reproduce the plotted mobility range.
- [14] Kajita (C-009): record only; prior-mobility comparison unverified.
- [23] Sokolov et al. (C-005): abstract supports roughness-dominated mobility above 5 K on hydrogen with lateral correlation ~1e-8 m.
- Record checks of 34 references with identifiers all resolved; three have printed volume, article-number or author-spelling mismatches (Section 4).

## 7. Methods

- Topic 1 (Sommer-Tanner model): sound validation on helium; gap on neon, where the model fails and is still used (M1).
- Topic 2 (cross-talk subtraction): annealing to stabilise Cc is sound and useful; repeatability at the sub-uV level is not shown (M2).
- Topic 3 (sample preparation): Fig. 3 sample documented; other samples and purity not; thickness not re-measured after anneal.
- Topic 4 (thermometry): not described.
- Topic 5 (model inputs and fit): inputs stated clearly enough to recompute everything; none has an uncertainty or is varied; scattering length out of line with literature (M3).
- Topic 6 (uncertainty and replication): no error bars; one of three samples shown.
- Topic 7 (availability): no data statement.

## 8. What would settle the open questions

1. Magnetoconductance sigma_xx(B) on the same annealed sample to obtain ns and mu without the vapour-scattering calibration (settles M4, tests M1, E-02, E-04). The paper already proposes it.
2. A Bessel-series (or Green's-function) fit to the neon Argand plots with pool diameter and conductivity free, and Argand plots at two or more frequencies (settles M1, C-06, D-07).
3. Two independent cross-talk warming runs on one annealed sample, with their difference compared against the expected 0.3-1 uV signal at 18-20 K, and raw signals shown (settles M2).
4. A justified momentum-transfer cross section for 1-2 meV electrons in neon, with a sensitivity table for ns and mu against A, b, gamma, C and fit range (settles M3).
5. Fig. 5-type analysis, with uncertainties and residuals, for all three samples (C-03, E-03, D-08).
6. Thermometer type, location and calibration; CBT before and after anneals (Topic 4, B-03).

No finding is Critical; items 1 and 2 together would most directly resolve the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: in-phase analysis adequate on helium | established |
| B-07: cross-talk varies with T and is strongly affected by annealing | established |
| B-05: long annealing removes the thermal-history effect almost completely | established |
| C-06: response cannot be described by conventional models | established in part |
| D-01: resistance extracted from the in-phase response | established in part |
| D-03: 16-20 K behaviour agrees very well with vapour-atom scattering | established in part |
| D-08: lower T consistent with T-dependent roughness scattering | established in part |
| E-02: density two orders of magnitude below screening | established in part |
| E-04: high mobility, 94 m^2/Vs (41, 48) | established in part |
| F-04: surface electrons a suitable probe of morphology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The value of Cc = 1.932 pF was measured... | 1 | Supported | none | Medium |
| A-02 | The density of surface electrons estimated from the electric-field... | 1 | Supported | none | High |
| A-03 | The agreement of the calculated response with the measured... | 1 | Supported | none | High |
| A-04 | From a linear-dependence fit to the data (dashed line... | 1 | Supported | none | Medium |
| A-05 | we can estimate the capacitance C between the surface... | 1 | Supported | none | High |
| A-06 | Our experimental result for R is in good agreement... | 1 | Supported | none | High |
| A-07 | Using ns = 1.2 × 10^12 m^-2 found earlier,... | 1 | Supported | none | Medium |
| A-08 | the analysis based on the in-phase response of the... | 1 | Supported | none | High |
| A-09 | the relative variation of the density ρ in the... | 1 | Supported | none | Medium |
| B-01 | An abrupt decrease in Cc is observed near the... | 1 | Supported | none | High |
| B-02 | at higher temperatures, the measured capacitance differs for the... | 1 | Supported | none | High |
| B-03 | From the observed behavior we conclude that, at sufficiently... | 2 | Partially Supported | Minor | Medium |
| B-04 | After 18 hours of annealing, the capacitance decreases by... | 1 | Supported | none | High |
| B-05 | From this observation we conclude that sufficiently long annealing... | 2 | Supported | none | Medium |
| B-06 | For such annealed samples, the measured capacitance Cc is... | 1 | Supported | none | Medium |
| B-07 | the capacitive cross-talk for the thickness of solid samples... | 2 | Supported | none | Medium |
| B-08 | In particular, such measurements do not provide any evidence... | 1 | Supported | none | High |
| C-01 | The expected electron density from the electric field screening... | 1 | Supported | none | Medium |
| C-02 | As can be seen, the Argand plot of the... | 1 | Supported | none | High |
| C-03 | Three different annealed samples of comparable thickness have been... | 2 | Partially Supported | Minor | Medium |
| C-04 | This gives us an estimate C = 0.42 pF,... | 1 | Supported | none | Medium |
| C-05 | Clearly, unlike for the electron-on-helium system, an observed complex... | 2 | Supported | none | High |
| C-06 | the observed response of electrons differs significantly from that... | 2 | Partially Supported | Major | Medium |
| D-01 | Despite this, we managed to extract the resistance of... | 2 | Partially Supported | Major | Medium |
| D-02 | In the high-temperature range between 16 and 20 K,... | 1 | Supported | none | High |
| D-03 | In a high-temperature range between 16 and 20 K,... | 2 | Partially Supported | Major | Medium |
| D-04 | In the considered temperature range from 16 to 20... | 1 | Supported | none | Medium |
| D-05 | A = 4πa_s^2 = 1.815 × 10^-20 m^2 is... | 2 | Contradicted | Major | Medium |
| D-06 | the observed relationship between R and µ^-1 is almost... | 2 | Partially Supported | Major | Medium |
| D-07 | At temperatures below about 10 K, the resistance is... | 2 | Partially Supported | Major | Medium |
| D-08 | at lower temperatures it is consistent with temperature-dependent scattering... | 2 | Partially Supported | Major | Medium |
| D-09 | This result is not inconsistent with an increase of... | 1 | Supported | none | Medium |
| E-01 | From the linear fit to Eq. (7) shown by... | 2 | Partially Supported | Major | Medium |
| E-02 | Using an earlier estimate for γ = 0.29, we... | 3 | Partially Supported | Major | Medium |
| E-03 | Two other solid samples that were investigated showed similarly... | 2 | Unsupported | Minor | Medium |
| E-04 | From the estimated value of ns/γ, we find the... | 3 | Partially Supported | Major | Medium |
| E-05 | This mobility is significantly larger than previously reported.... | 3 | Partially Supported | Major | Low |
| E-06 | Note that if we used the value of ns... | 1 | Supported | none | High |
| F-01 | This implies the formation of a localized charge inside... | 2 | Unsupported | Minor | Medium |
| F-02 | We also note that formation of localized electron charge... | 1 | Supported | none | High |
| F-03 | which penetrate through the surface barrier of about 0.7... | 1 | Supported | none | Low |
| F-04 | These results suggest surface electrons as a suitable probe... | 2 | Partially Supported | Major | Medium |
| F-05 | Thus, a correct estimate of the electron density is... | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Fedus, Electron Scattering from Neon Via Effective Range Theory, Braz. J. Phys. 44, 622 (2014) | abstract | confirmed |
| C-002 | T. F. O'Malley, Extrapolation of Electron-Rare Gas Atom Cross Sections to Zero Energy, Phys. Rev. 130, 1020 (1963) | abstract | confirmed |
| C-003 | C. Ebner and C. Punyanitya, Density-functional theory of simple classical fluids. II. Localized excess electron states, Phys. Rev. A 19, 856 (1979) | abstract | confirmed |
| C-004 | M. Saitoh, Warm Electrons on the Liquid 4He Surface, J. Phys. Soc. Jpn. 42, 201 (1977) | abstract | confirmed |
| C-005 | S. S. Sokolov, J. P. Rino, N. Studart, Theory of electron transport in a two-dimensional layer on the solid hydrogen surface, Phys. Rev. B 51, 11068 (1995) | abstract | confirmed |
| C-006 | NIST Chemistry WebBook, neon (Antoine equation parameters) | none | unverified |
| C-007 | D. Acocella, G. K. Horton, E. R. Cowley, Thermal and elastic properties of solid neon, Phys. Rev. B 61, 8753 (2000) | abstract | unverified |
| C-008 | R. F. Harris-Lowe and K. A. Smee, Thermal Expansion of Liquid Helium II, Phys. Rev. A 2, 158 (1970) | metadata | unverified |
| C-009 | K. Kajita, A new two-dimensional electron system on the surface of solid neon, Surf. Sci. 142, 86 (1984) | metadata | unverified |
| C-010 | Y. Iye, Mobility of electrons in the surface state of liquid helium, J. Low Temp. Phys. 40, 441 (1980) | metadata | unverified |
| C-011 | R. Mehrotra and A. J. Dahm, Analysis of the Sommer technique for measurement of the mobility for charges in two dimensions, J. Low Temp. Phys. 67, 115 (1987) | metadata | unverified |
| C-012 | M. J. Lea et al., Magnetoconductivity of two-dimensional electrons on liquid helium: Experiments in the fluid phase, Phys. Rev. B 55, 16280 (1997) | metadata | unverified |
| C-013 | A. M. Troyanovskii and M. S. Khaikin, Sov. Phys. JETP 54, 214 (1981) | none | unverified |
| C-014 | M. A. Paalanen and Y. Iye, Mobile electrons on a solid hydrogen surface, Surf. Sci. 170, 80 (1986) | metadata | unverified |
| C-015 | V. S. Edel'man and M. I. Faley, J. Low Temp. Phys. 52, 301 (1983) | metadata | unverified |
| C-016 | P. W. Adams and M. A. Paalanen, Localization in a Nondegenerate Two-Dimensional Electron Gas, Phys. Rev. Lett. 58, 2106 (1987) | metadata | unverified |
| C-017 | T. Kanai, D. Jin, W. Guo, Single-Electron Qubits Based on Quantum Ring States on Solid Neon Surface, Phys. Rev. Lett. 132, 250603 (2024) | metadata | unverified |
| C-018 | K. Kono, U. Albrecht, P. Leiderer, Surface state electrons on a hydrogen film. 2., J. Low Temp. Phys. 85, 423 (1991) | metadata | unverified |
| C-019 | P. Leiderer, Surface Electrons on Solid Quantum Substrates: A Brief Review, J. Low Temp. Phys. 219, 262 (2025) | abstract | confirmed |

## Citation verification

partial. 19 outside sources are cited by this review; 6 were confirmed at abstract level (C-001 to C-005 and C-019), none at full text; 13 remain unverified (C-006 to C-018: record only, abstract without the relevant statement, or not reached). No Contradicted verdict or Critical severity rests on an unverified source: D-05 rests on C-001 and C-002, both confirmed from abstracts that state the values.

## Appendix C: Limits of this review

- No full text of any outside source was read; confirmed sources were read at abstract level.
- The NIST WebBook (ref. [30]) and several publisher sites were not reachable from this session; Kajita [14], Iye [17], Troyanovskii and Khaikin [7] and the other prior-mobility references were reached only as records or not at all, so the "<= 10 m^2/Vs" benchmark is taken from the paper.
- The value 0.38 A may be defined differently in [29] (not visible in its abstract); the review's conclusion on D-05 concerns the paper's description of it as "the scattering length".
- No raw data were available; values were read from the figures at 100 dpi.
- No supplementary material exists for this paper.
- Run single-agent (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
