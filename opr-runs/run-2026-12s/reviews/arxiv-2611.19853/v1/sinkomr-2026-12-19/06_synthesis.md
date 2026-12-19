# Review of "Electrical transport of surface-bound electrons on annealed solid neon"

| | |
|---|---|
| Paper | arXiv:2611.19853, v1 (submitted 15 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, withdrawal or retraction; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: 3 outside sources were opened in full (C-001, C-002, and C-015, which is background only); 21 were confirmed as records only, and 3 could not be reached (C-010, C-013, C-014). Statements that rest on those sources are marked as unverified below.

## 1. Summary

The paper measures the dc response of electrons on the surface of millimetre-thick solid neon (1.4 to 20 K) with a Sommer-Tanner Corbino setup, reports a large and annealing-dependent capacitive cross-talk, and finds that the electron response deviates strongly from the lumped-element model that fits electrons on helium. It then converts the in-phase signal into an effective resistance and reads from it a vapor-atom-limited rise at 16 to 20 K, a plateau below 12 K attributed to surface roughness, a mobility of about 94 m²/Vs, and an electron density about 166 times below the screening value. What holds: the cross-talk observations (B-01, B-02), the helium benchmark (A-02 to A-05), the failure of the lumped model on neon (C-01), the shape of the 16 to 20 K rise (D-02), and the excess at 10 to 16 K (D-08). What does not: the quantities that depend on turning the in-phase signal into a resistance on a response the model does not describe (D-01), the density (D-06) and the mobility and its comparison with earlier work (D-04, D-05). An unverified scattering cross-section (D-09), which scales both, and the scaled V0 (C-05) add uncertainty but are minor findings. The single most important reason is that the paper's own Argand plot (Fig. 4) has a quadrature component 5 to 20 times smaller than its model predicts, so the in-phase resistance is at least about 20 times larger than the phase would give, and the headline numbers carry that uncertainty with no error estimate.

**In plain language.** The authors put electrons on the surface of solid neon and measured how easily they move, by watching a small alternating signal pass through them. The signal looks quite different from what electrons on liquid helium give, so the usual way of turning it into a "resistance" is not clearly valid. They use a simpler reading anyway and obtain a very high mobility and a very low electron density. Those two numbers could be about right in direction, but their size is not established, and the paper says as much in its closing section.

## 2. What the paper establishes

- **Cross-talk (B-01, B-02, B-06).** For a 1.23 mm neon sample the cross-talk capacitance changes by 0.6% between cooling and warming and by 1.5% in an 18 h anneal at 18.2 K (Fig. 3); the paper itself says no evidence links annealing to surface morphology. This matters because the electron signal at 20 K is about 3e-4 of the cross-talk.
- **Helium benchmark (A-02 to A-05).** On helium, the Bessel-series model matches the Argand locus closely, the density from the fit (1.2e12 m^-2) agrees with screening (1.4e12) to 15%, and the in-phase and phase-based resistances agree to about 14%. This was done well: the method is validated on a known system and the fitted pool size is disclosed.
- **Neon response (C-01).** The neon loci (three samples) lie far from the lumped-element prediction: at Vx = 45 µV the model gives Vy = -97 µV, the data -5 µV.
- **Vapor-atom dependence (D-02, D-03).** The effective R between 16 and 20 K rises in proportion to the calculated neon vapor density, to within about 15%, over a factor of about 20 in density; the fit values recompute from Fig. 5.
- **Excess at 10 to 16 K (D-08).** The effective R exceeds the constant-Rs plus vapor model by up to about 25%; a temperature-dependent roughness contribution is one possible cause.
- **Order of magnitude of the mobility (D-04).** The ratio of the plateau resistance to the vapor-scattering slope gives a mobility of the order of 10² m²/Vs; because mobility equals slope divided by Rs, it is insensitive to errors that rescale R at all temperatures (90 to 150 m²/Vs for C between 0.1 and 1 pF, if the vapor mobility formula holds).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The in-phase resistance is extracted with a model that fails on this response (D-01)

The paper's own inset shows that the lumped-element model (C = 0.42 pF, V0 = 255 µV) does not describe the neon response (Fig. 4, C-01). Eq. (5) comes from the same model, and for helium it was checked against the phase-based reading (Fig. 2c). For neon it is used alone. Computed from the paper's numbers (omega = 2 pi x 750 kHz, C = 0.42 pF): at the low-T end (Vx = 45, Vy = -5 µV) the in-phase R is 1.09 MΩ and the phase-based R is 56 kΩ; at 20 K the model implies Vy = -9.2 µV where the figure shows |Vy| below about 0.5 µV, which is at the offset level, so the phase-based R there is a bound (0.05 to 0.8 MΩ), not a value. The authors' reply is partly in the paper: Sec. V (p. 6) says "Nevertheless, we can try to extract the resistance R", and Sec. VI (p. 8) says "it is not clear if the electron response on solid neon can be satisfactorily described by conventional models". But the abstract and Sec. VI then state ns and the mobility as findings, so the finding stays Major. The straight-line relation between R and the calculated vapor mobility at 16 to 20 K (D-02) supports R(T) as an effective quantity. V0 is scaled from the helium run and never observed (the largest Vx is 18% of it, C-05); the paper states that C is an estimate, and re-deriving R with C between 0.1 and 1 pF moves R, ns and the mobility by less than a factor of 2, so that is a Minor point. The distributed model used for helium is not tried on neon, and no frequency or amplitude dependence is shown. Effect on the paper's conclusions: R(T) is an effective quantity; its shape is informative (D-02), its absolute scale is not established. This holds for the abstract's "we managed to extract the resistance" as written. What would resolve it: the full model fitted to the neon loci, the response at two or more frequencies, and the phase-based R shown. Sources: paper Sec. V and Figs. 2, 4, 5; recomputations in `03_scrutiny/group_D.md` (D-01) and `07_verification.md`.

#### I-2: The electron density, "two orders of magnitude" below screening, depends on the extraction and on unverified inputs (D-06)

ns = (ns/gamma) x gamma = 5.6e10 x 0.29 = 1.6e10 m^-2 against 2.7e12 (2.8e12 recomputed). Unlike the mobility, ns depends on the absolute scale of R and on A/b: (i) a phase mapping would give ns between about 3e11 m^-2 (3 to 10 times below screening) and the screening value itself, depending on a Vy at 20 K that is at the offset level, so the low density rests on the in-phase extraction; (ii) the scattering length 0.38 Å is cited to a paper whose title is a density-functional theory of excess-electron states in fluids, which was not opened (C-007), while gas-phase values near 0.2 a0 would give A ten times smaller (unverified web-search summaries, C-010) and ns correspondingly lower (D-09, Minor); (iii) gamma = 0.29 comes from the helium geometry; (iv) the Antoine coefficients are 5% below the triple-point pressure in an opened source (C-001); (v) C between 0.1 and 1 pF changes ns by a factor 0.5 to 1.6. Within the in-phase extraction the density is robust to these; between extractions it spans from about 10 times below screening to the screening value. So the paper's analysis gives a density much lower than screening, and "two orders of magnitude" is one point in a wider range that it cannot narrow. The bulk-charging explanation is an untested hypothesis (E-01). What would resolve it: ns from magnetoresistance or from R against the bias voltage, and the source passage for the scattering length. Sources: paper pp. 6-7, Fig. 5; C-001, C-007, C-010.

#### I-3: The mobility of 94 m²/Vs has no uncertainty and its comparison with earlier values is not like for like (D-04, D-05)

The arithmetic recomputes (94.5 m²/Vs), and because the mobility equals slope divided by Rs it is unaffected by the overall scale of R. What is not covered: the in-phase and phase readings give different resistance ratios at the two ends (a phase reading gives between about 10 and 120 m²/Vs, because Vy at 20 K is at the offset level, so it is no reliable alternative but shows that the in-phase value is not confirmed), the vapor mobility scales as b/A (D-09), and the paper admits that a temperature-dependent surface term cannot be excluded up to 20 K and says "further improvements of the experimental methods are necessary to confirm the results of this work" (Sec. VI, p. 8), yet Sec. V (p. 7) gives 94 m²/Vs and "significantly larger than previously reported" without that qualification. The earlier values (below 10 m²/Vs) assumed the screening density; the paper's own result is that this assumption can fail by a factor of about 100, and it says so itself in one sentence (the value with screening density is 0.57 m²/Vs). The earlier sources were not opened (C-008, C-013), so it is not known whether those studies determined ns independently. Effect: a high mobility, of order 10² m²/Vs, above earlier values, is plausible under the stated assumptions; the number 94 and the comparison need an uncertainty and a like-for-like basis. What would resolve it: magnetoresistance (proposed by the paper), the same analysis on a film with independently known ns. Sources: paper pp. 6-8; C-001, C-008, C-013.

## 4. Minor and cosmetic points

- B-03, B-04, B-05: the annealing removes the history effect by about an order of magnitude, with a 1e-3 residual; Fig. 3(c) shows 0.4% change over 4.75 to 18 K, not the quoted 0.7% over 1.4 to 20 K; the steady cross-talk of the transport sample is asserted, not shown (the random part is bounded by the smooth data, about 0.1 to 0.15 µV).
- C-02: the abstract says the response "cannot be satisfactorily described by conventional models"; only the lumped model is tested, and Sec. VI says "it is not clear if".
- C-03: three samples "showed similar results" with Vx maxima of 45, 25, 12 µV; thickness and annealing are given for one.
- C-04: the screening density recomputes to 2.82e12, not 2.7e12 m^-2.
- C-05, D-09: V0 and C are scaled from helium, as the paper says, and move R, ns and the mobility by a factor of about 2 or less over C = 0.1 to 1 pF; the scattering length 0.38 Å is cited to a source that could not be opened (the only alternative value seen, from unopened summaries, would move ns and the mobility in the direction the paper claims).
- D-07, D-11: the plateau's attribution to roughness is untested; the slope "to be reliably determined" has no uncertainty and no fit range.
- D-10: the Antoine pressure is 5% below 0.43 bar at the triple point; no range of validity is given.
- E-01, E-02: bulk charging and "suitable probe" are untested hypotheses; E-01 is worded as an implication in Sec. I and a possibility in Sec. VI.
- F-03: [35] and [36] concern hydrogen by title; [10] supports the claim for thin neon films.
- Cosmetic: Fig. 2 caption gives 2.3 K, the text 2.17 K; Sec. II says charging at 1.2 K, Sec. V at 1.4 K; the text cites Fig. 2(c) for the fit drawn in Fig. 2(b); reference [8] gives article number 025603 (the record is PRL 132, 250603), [33] volume 83 (record: 85), [35] first author "Classe" (record: Classen), [27] "Harris-Lower" (record: Harris-Lowe); [3] and [9] print truncated author lists; [30] is a bare species-page URL; typos ("Argant", "shower").

## 5. Concerns raised at intake

None: this is a standard review, run non-interactively.

## 6. References

Opened in full: [1] (Zhou et al.), supporting F-02, E-03 and, as a secondary report, F-01; [10] (Matkovic et al.), supporting F-03 for neon thin films; [12] (Dizdar et al.), background only. Record only (title and bibliographic data confirmed, content not read): [14], [24], [25], [29], [35], [36], [23], [28], [8], [13], [16], [17], [18], [19], [20], [22], [27], [31], [32], [33], [37]. Could not be reached: [7], [30]. The five references that carry the headline numbers ([7], [14], [25], [29], [30]) were not readable here, so the review makes no negative statement on them (citation verdict: could not access). Record mismatches: [8], [33], [35] and [27] (details in section 4).

## 7. Methods

Sound: the helium benchmark with the full electrodynamic model and the disclosed fitted pool size; the clear presentation of the cross-talk, history and annealing effects in Fig. 3; the paper's statement of its limits (no morphological evidence; "oversimplified model"). Gaps: model validation on neon (Topic 1), reproducibility of the cross-talk reference (Topic 2), no independent density or mobility (Topics 4, 7), unsourced vapor-scattering parameters (Topic 5), no uncertainties (Topic 6), no data or code statement (Topic 7). See `05_methods.md`.

## 8. What would settle the open questions

1. Fit the full electrodynamic model (Bessel series, as used for helium) to the three neon Argand loci with pool size, C and sigma(T) free, and show the phase-based R (smallest set that resolves I-1).
2. Measure the neon response at two or more frequencies and two drive amplitudes (I-1).
3. Determine ns independently: magnetoresistance in a perpendicular field, as proposed in Sec. VI, or R against bias voltage (I-2, I-3).
4. State the source passages for the electron-neon scattering length and the Antoine fit with its range (D-09, D-10, I-2).
5. Show the cross-talk reference before and after the electron sweep, subtracted, in µV (B-05).
6. Give thickness, annealing and low-T amplitudes for all three samples, and the fit range and uncertainties of Eq. (7).
7. Test the bulk-charging explanation with helium gas or changed emission conditions (E-01).

No Critical finding is raised, so no smallest set for Critical findings applies; items 1 to 3 resolve the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cross-talk varies with T and annealing | established |
| C-01: neon response deviates from the lumped model | established |
| D-01: resistance extracted from the in-phase response | established in part |
| D-02: 16 to 20 K resistance follows vapor-atom scattering | established |
| D-04: mobility of 94 m²/Vs | established in part |
| D-05: mobility larger than previously reported | established in part |
| D-06: density two orders below screening | established in part |
| D-08: 10 to 16 K deviation and T-dependent roughness | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cable capacitance C0 | 1 | Partially Supported | Minor | Medium |
| A-02 | Helium response matches the numerical calculation | 1 | Supported | none | High |
| A-03 | Helium density from the fit | 1 | Supported | none | High |
| A-04 | Geometric factor gamma | 1 | Supported | none | Medium |
| A-05 | In-phase analysis is adequate for helium | 2 | Supported | none | Medium |
| B-01 | Cross-talk varies with T and annealing | 2 | Supported | none | Medium |
| B-02 | 1.5% drop in 18 h | 1 | Supported | none | High |
| B-03 | Annealing removes thermal history "almost completely" | 2 | Partially Supported | Minor | Medium |
| B-04 | ΔCc/Cc of 7e-3 matches the density variation | 1 | Partially Supported | Minor | Medium |
| B-05 | Steady cross-talk after the 36 h anneal | 2 | Partially Supported | Minor | Medium |
| B-06 | No evidence that annealing improves surface morphology | 1 | Supported | none | High |
| C-01 | The neon response deviates from the lumped-element model | 2 | Supported | none | High |
| C-02 | "cannot be satisfactorily described by conventional models" | 2 | Partially Supported | Minor | Medium |
| C-03 | Three samples "showed similar results" | 1 | Partially Supported | Minor | High |
| C-04 | Expected density for the 0.78 mm sample | 1 | Partially Supported | Minor | High |
| C-05 | V0 and C for neon from helium by scaling | 2 | Unsupported | Minor | Medium |
| D-01 | Resistance from the in-phase response | 2 | Partially Supported | Major | Medium |
| D-02 | 16 to 20 K resistance follows vapor-atom scattering | 2 | Supported | none | Medium |
| D-03 | Fit values Rs and ns/γ | 2 | Supported | none | Medium |
| D-04 | Mobility of 94 m²/Vs | 3 | Partially Supported | Major | Medium |
| D-05 | "significantly larger than previously reported" | 3 | Partially Supported | Major | Low |
| D-06 | Density two orders of magnitude below screening | 2 | Partially Supported | Major | Medium |
| D-07 | Plateau below 10 K attributed to surface roughness | 2 | Partially Supported | Minor | Medium |
| D-08 | Deviation at 10 to 16 K and temperature-dependent roughness scattering | 2 | Supported | none | Low |
| D-09 | Scattering cross-section and scattering length | 2 | Cannot Evaluate | Minor | Low |
| D-10 | Antoine sublimation pressure | 1 | Partially Supported | Minor | Low |
| D-11 | its slope "to be reliably determined" | 2 | Partially Supported | Minor | Medium |
| E-01 | Localized bulk charge from incident electrons | 2 | Unsupported | Minor | Medium |
| E-02 | Surface electrons as a probe of neon morphology | 2 | Unsupported | Minor | High |
| E-03 | Electrons on solid neon as a promising platform | 1 | Supported | none | High |
| F-01 | Earlier mobilities below 10 m²/Vs | 1 | Supported | none | Low |
| F-02 | Binding energy of about 17 meV | 1 | Supported | none | Medium |
| F-03 | Structural changes of noble-gas films far below the triple point | 1 | Partially Supported | Minor | Medium |
| F-04 | Annealing enhances the mobility on solid hydrogen | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Zhou et al., Single electrons on solid neon as a solid-state qubit platform, Nature 605, 46 (2022) | full_text | confirmed |
| C-002 | K. Matkovic et al., Characterizing Neon Thin Film Growth with an NbTiN Superconducting Resonator Array, arXiv:2510.21029 (2025) | full_text | confirmed |
| C-003 | T. Kanai, D. Jin, W. Guo, Single-Electron Qubits Based on Quantum Ring States on Solid Neon Surface, Phys. Rev. Lett. 132, 250603 (2024) | metadata | unverified |
| C-004 | J. Classen et al., Resonant scattering of surface acoustic waves by hydrogen crystallites, Phys. Rev. B 52, 11475 (1995) | metadata | unverified |
| C-005 | L. Fleischmann et al., On dewetting dynamics of solid films of hydrogen isotopes and its influence on tritium spectroscopy, Eur. Phys. J. B 16, 521 (2000) | metadata | unverified |
| C-006 | K. Kono, U. Albrecht, P. Leiderer, Surface-state electrons on a hydrogen film. 1. Annealing of the film, J. Low Temp. Phys. 82, 279 (1991) | metadata | unverified |
| C-007 | C. Ebner and C. Punyanitya, Density-functional theory of simple classical fluids. II. Localized excess electron states, Phys. Rev. A 19, 856 (1979) | metadata | unverified |
| C-008 | K. Kajita, A new two-dimensional electron system on the surface of solid neon, Surf. Sci. 142, 86 (1984) | metadata | unverified |
| C-009 | D. Acocella, G. K. Horton, E. R. Cowley, Thermal and elastic properties of solid neon, Phys. Rev. B 61, 8753 (2000) | metadata | unverified |
| C-010 | Accurate ab initio calculation of scattering length and phase shifts at very low energies for electron-neon scattering, OSTI record 6314781 | none | unverified |
| C-011 | S. S. Sokolov, J. P. Rino, N. Studart, Theory of electron transport in a two-dimensional layer on the solid hydrogen surface, Phys. Rev. B 51, 11068 (1995) | metadata | unverified |
| C-012 | M. Saitoh, Warm Electrons on the Liquid 4He Surface, J. Phys. Soc. Jpn. 42, 201 (1977) | metadata | unverified |
| C-013 | A. M. Troyanovskii and M. S. Khaikin, Sov. Phys. JETP 54, 214 (1981) | none | unverified |
| C-014 | NIST Chemistry WebBook, species page for neon (ref. [30] of the paper) | none | unverified |
| C-015 | B. Dizdar, Y. Shi, D. I. Schuster, C. S. Lang, Probing wetting and solidification dynamics of neon thin films with a high-Tc superconducting circuit, arXiv:2610.24167 (2026) | full_text | confirmed |
| C-016 | W. T. Sommer and D. J. Tanner, Mobility of Electrons on the Surface of Liquid 4He, Phys. Rev. Lett. 27, 1345 (1971) | metadata | unverified |
| C-017 | Y. Iye, Mobility of electrons in the surface state of liquid helium, J. Low Temp. Phys. 40, 441 (1980) | metadata | unverified |
| C-018 | R. Mehrotra and A. J. Dahm, Analysis of the Sommer technique for measurement of the mobility for charges in two dimensions, J. Low Temp. Phys. 67, 115 (1987) | metadata | unverified |
| C-019 | Y. Z. Kovdrya, V. A. Nikolaenko, O. I. Kirichek, S. S. Sokolov, V. N. Grigor'ev, Quantum transport of surface electrons over liquid helium in magnetic field, J. Low Temp. Phys. 91, 371 (1993) | metadata | unverified |
| C-020 | L. Wilen and R. Giannetta, Impedance methods for surface state electrons, J. Low Temp. Phys. 72, 353 (1988) | metadata | unverified |
| C-021 | M. A. Paalanen and Y. Iye, Mobile electrons on a solid hydrogen surface, Surf. Sci. 170, 80 (1986) | metadata | unverified |
| C-022 | R. F. Harris-Lowe and K. A. Smee, Thermal Expansion of Liquid Helium II, Phys. Rev. A 2, 158 (1970) | metadata | unverified |
| C-023 | K. Kajita and W. Sasaki, Two-dimensional electrons on the helium film-solid neon system, Surf. Sci. 113, 419 (1982) | metadata | unverified |
| C-024 | D. Cieslikowski, A. J. Dahm, P. Leiderer, Investigation of thin helium films with surface-bound electrons, Phys. Rev. Lett. 58, 1751 (1987) | metadata | unverified |
| C-025 | K. Kono, U. Albrecht, P. Leiderer, Surface state electrons on a hydrogen film. 2. Influence of adsorbed helium films, J. Low Temp. Phys. 85, 423 (1991) | metadata | unverified |
| C-026 | P. W. Adams and M. A. Paalanen, Localization in a Nondegenerate Two-Dimensional Electron Gas, Phys. Rev. Lett. 58, 2106 (1987) | metadata | unverified |
| C-027 | P. Leiderer, Surface Electrons on Solid Quantum Substrates: A Brief Review, J. Low Temp. Phys. 219, 262 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- The primary sources behind the headline numbers could not be read: [7] (no record or open copy), [14], [25], [29] (records only), [30] (host refused). Citation verification is partial.
- The e-Ne scattering length of about 0.22 a0 comes from web-search summaries that were not opened (C-010); it is used only as a sensitivity, never as a basis for a negative verdict.
- No supplementary material or data exist for the paper, so the Argand data and the cross-talk traces were read off the figures (readings are given with their uncertainties in `00_extraction.md`).
- The recomputations in D-01, D-04 and D-06 use the paper's own numbers; the phase-based resistances rest on values read from Fig. 4, where |Vy| near the origin is at the offset level, so phase-based R, ns and mu at 20 K are bounds only.
- The review judges the claims as written in v1; it makes no statement on the authors.
