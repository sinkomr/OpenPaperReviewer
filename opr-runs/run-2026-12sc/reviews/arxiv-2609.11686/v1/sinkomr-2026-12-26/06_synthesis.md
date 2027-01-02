# Review of "Out-of-equilibrium relaxation dynamics of the superconducting order parameter in CsV3Sb5"

| | |
|---|---|
| Paper | arXiv:2609.11686, v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a longitudinal ultrasound attenuation peak just below Tc in CsV3Sb5 (none in RbV3Sb5), describes it with Landau-Khalatnikov (LK) order-parameter relaxation, τΔ = τN/(1 − T/Tc)^1/2 with τN = 25 ps, and argues that elastic scattering therefore does not relax the condensate. The peak is clear. A refit of the curves recovered from the paper's vector figure reproduces τN ≈ 25 ps and the preference for the 1/2 exponent over 1, within the model. No Critical or Major problem was found. The main reservations are that the inelastic time of 26 ps is the authors' own estimate, derived in a supplement that is not available (the cited work states no scattering time; its data give roughly 45 ps under stated assumptions), so the agreement holds to an order of magnitude; and that the fit needs a spread of Tc that is not listed among its ingredients.

**In plain language.** When sound squeezes this superconductor just below its transition temperature, it loses unusually much energy. The authors explain this as the superconducting state taking about 25 trillionths of a second to readjust, and the data support that explanation within the model used. This time is of the same rough size as one estimated from how the material conducts heat, though that estimate cannot be checked in detail.

## 2. What the paper establishes

- A peak in c33 attenuation just below Tc in the CsV3Sb5 sample shown, at 0.83–1.46 GHz, shrinking with frequency (B-01, B-02), and no peak in RbV3Sb5 at six frequencies (B-04, B-05).
- Steps in c33 at Tc in both compounds, showing that c-axis strain couples to superconductivity (A-06).
- An LK term plus a gap term describes the six traces together; the value τN ≈ 25 ps is reproducible (C-05), and the 1/2 exponent fits clearly better than 1 (C-06). With the exponent free, values near 0.4 fit slightly better still, with τN up to about 35 ps (C-05). Fitting with one parameter set across six frequencies is a demanding test.
- A thermal-transport estimate of the inelastic time is comparable to τN at the order-of-magnitude level (D-05).
- Within the LK framework, elastic scattering does not set the relaxation time (D-02, D-07), and the result is compatible with sign-preserving s-wave (D-08), while an unconventional state is left open, as the paper says (D-09).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- The 26 ps inelastic time cannot be checked: no version of the cited work [C-001] states a scattering time, and the derivation is in the unavailable SI (D-04). Extrapolating that work's thermal data to 2.6 K with the paper's τel, and assuming a similar residual resistivity, gives about 45 ps. "Comparable" holds (D-05); the closeness of 25 and 26 ps should not be read as a quantitative test. No uncertainty is given for either number.
- The fitted model curves are smooth through Tc. Reproducing them needs a Gaussian spread of Tc of about 26 mK about 2.614 K. The Fig. 2 caption mentions strain broadening for the modulus step, but the main text does not list a broadening as part of the fit (C-04).
- The fit's gap is about 1.2 kBTc in my reconstruction, below 1.76 kBTc. It is not reported in the main text, and it bears on how simple an s-wave state is meant.
- Δ(T)τN/ħ is about 1–4 around the peak, not ≫ 1 (C-07).
- Step sizes: text 60 and 10 ppm; Fig. 2 bars 72 and 7 ppm (A-02). "More than an order of magnitude" for the Rb/Cs prefactor ratio is 6 from the text values and about 10 from the bars (C-09).
- Eq. 1 is twice the usual amplitude attenuation; the paper does not give the convention or the sound velocity (C-01).
- "Consistent with the strong pressure dependence" is shown by no estimate, and refs. [34–36] do not cover RbV3Sb5 (A-03).
- Refs. [53–55] report electron-phonon scattering rates in Ag, Cu and Al and do not show that LK peaks were never seen in conventional superconductors (E-05). "Nanoseconds or longer" is not general: Ta, with Tc 4.6 K, has τ0 = 1.78 ns, an upper scale for its inelastic time (E-04). Footnote 52 also qualifies the "never satisfied" of the main text.
- Ref. [40] reports a peak in Th-doped UBe13 at the lower transition, attributed to magnetism; the abstract of [41] reports no peak (E-01). The UTe2 source does not discuss elastic scattering (E-03).
- "Exceptionally strong inelastic scattering" is not established (D-06).
- "kBTc/Δ ∼ (1 − T/Tc)^1/2" is inverted (C-08). "Two orders of magnitude" is a factor 42 (D-03). "Sharper" in RbV3Sb5 holds in kelvin, not relative to Tc (A-04).
- Ref. [7] is printed as 2026; its record is 2022. Ref. [18] has a garbled title. Ref. [26], by its title, treats paramagnetic impurities (not opened). The author of [56] is printed "Holaek".
- Not checkable here: the second sample (B-03), shear data (B-06), velocity dispersion (A-05), Rb suppression calculation (C-10), τel inputs (D-01), the 26 ps derivation (D-04), the data link (E-08), the priority statement (E-06).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Support their use: [56], [12], [43] (for E-02, abstract). Support in part: [51], [42], [34], [35]. Do not show what they are cited for: [40] (abstract), [53]–[55] (abstracts). Could not be judged: [41], [36] (abstracts do not settle it); [46], [45], [26] not opened. A publisher correction is registered for [56]; it was not read.

## 7. Methods

The technique gives a clear signal and RbV3Sb5 is a useful control against instrumental artefacts. At exponent 1/2, τN is stable under the window, gap and broadening choices tried here; it shifts with the exponent (about 17–35 ps for 0.6–0.4). The description is thin in the main text: velocity, parameters, broadening and both scattering-time derivations are deferred to a supplement that is not on arXiv.

## 8. What would settle the open questions

1. Post the supplement: fit parameters, Tc distribution, the exponent-1 fit, τin and τel derivations. This is the smallest set that would let the inelastic-time comparison and the fit be checked.
2. Overlay the measured c33(T) at each frequency with the velocity dispersion predicted by the same τN. LK predicts half recovery near 1 − T/Tc = 0.025 at 1 GHz and 0.14 at 2.4 GHz.
3. State the α convention and measured sound velocities, and check the amplitude against the modulus step.
4. Repeat on a crystal with a different residual resistivity: elastic-independent relaxation predicts an unchanged τN.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: peak below Tc in CsV3Sb5 | established |
| C-05: τN = 25 ps (within the stated model) | established |
| D-02: τN much longer than the elastic time | established |
| D-05: comparable to the thermal-transport inelastic time | established (order of magnitude) |
| D-07: elastic scattering ineffective (within the LK framework) | established |
| D-08: consistent with sign-preserving s-wave | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Mixed-mode ZnO transducers | 1 | Supported | — | Medium |
| A-02 | Size of the modulus steps | 2 | Partially Supported | Minor | High |
| A-03 | Steps and pressure dependence of Tc | 2 | Unsupported | Minor | Medium |
| A-04 | Smaller step in the Rb compound | 1 | Partially Supported | Cosmetic | Medium |
| A-05 | Cause of the rounding | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | Strain couples to superconductivity | 1 | Supported | — | High |
| B-01 | Attenuation peak below Tc | 2 | Supported | — | High |
| B-02 | Frequency dependence of the peak | 2 | Supported | — | High |
| B-03 | Second sample | 2 | Cannot Evaluate | Minor | High |
| B-04 | No peak in the Rb compound | 2 | Supported | — | High |
| B-05 | Monotonic decrease in the Rb compound | 1 | Supported | — | High |
| B-06 | No shear peak | 2 | Cannot Evaluate | Minor | High |
| B-07 | Why shear shows no LK peak | 1 | Supported | — | Medium |
| C-01 | LK attenuation formula | 1 | Partially Supported | Minor | Medium |
| C-02 | Condition for a peak | 1 | Supported | — | High |
| C-03 | Gap model not crucial | 2 | Supported | — | Medium |
| C-04 | Agreement of the fit | 2 | Supported | — | High |
| C-05 | Value of τN | 2 | Supported | — | Medium |
| C-06 | Exponent of the relaxation time | 2 | Supported | — | Medium |
| C-07 | Scattering-limited regime | 2 | Partially Supported | Minor | Medium |
| C-08 | Factor relating collective and microscopic times | 1 | Contradicted | Cosmetic | High |
| C-09 | Rb prefactor | 2 | Partially Supported | Minor | High |
| C-10 | Suppression of the Rb peak | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Elastic scattering time | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | τN longer than elastic time | 2 | Supported | — | Medium |
| D-03 | Size of the separation | 1 | Partially Supported | Cosmetic | High |
| D-04 | Inelastic time from thermal transport | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Comparable to inelastic time | 2 | Supported | — | Medium |
| D-06 | Strength of inelastic scattering | 2 | Partially Supported | Minor | Medium |
| D-07 | Elastic scattering ineffective | 3 | Supported | — | Medium |
| D-08 | Compatibility with s-wave | 3 | Supported | — | Medium |
| D-09 | Unconventional alternative | 2 | Supported | — | Medium |
| E-01 | Heavy-fermion peaks | 1 | Partially Supported | Minor | Medium |
| E-02 | Miyake-Varma result | 1 | Supported | — | Medium |
| E-03 | Regime in UTe2 | 2 | Partially Supported | Minor | Medium |
| E-04 | Times in s-wave superconductors | 2 | Partially Supported | Minor | Medium |
| E-05 | Why no LK peaks in conventional superconductors | 2 | Unsupported | Minor | Medium |
| E-06 | Priority | 2 | Cannot Evaluate | Minor | Low |
| E-07 | LK peak grows with frequency | 1 | Supported | — | High |
| E-08 | Data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Menil, A. C. Salinas, S. D. Wilson, B. Fauqué and K. Behnia, Electron-electron and electron-phonon collision cross sections in CsV3Sb5 (2026) | full_text | confirmed |
| C-002 | S. Kamat et al., Vanishing Phase Stiffness and Fluctuation-Dominated Superconductivity in UTe2 (2026) | full_text | confirmed |
| C-003 | K. Miyake and C. M. Varma, Landau-Khalatnikov Damping of Ultrasound in Heavy-Fermion Superconductors, Phys. Rev. Lett. 57, 1627 (1986) | abstract | confirmed |
| C-004 | D. J. Bishop et al., Ultrasonic Attenuation in UPt3, Phys. Rev. Lett. 53, 1009 (1984) | abstract | confirmed |
| C-005 | B. Batlogg et al., λ-Shaped Ultrasound-Attenuation Peak in Superconducting (U,Th)Be13, Phys. Rev. Lett. 55, 1319 (1985) | abstract | confirmed |
| C-006 | J. W. Mitchell and R. G. Goodrich, Electron-phonon scattering in silver: Surface Landau-level resonance, Phys. Rev. B 32, 4977 (1985) | abstract | confirmed |
| C-007 | R. E. Doezema and J. F. Koch, Magnetic Surface Levels in Cu-Determination of Electron-Phonon-Scattering Rates, Phys. Rev. B 6, 2071 (1972) | abstract | confirmed |
| C-008 | T. Wegehaupt and R. E. Doezema, Measurement of the anisotropic electron-phonon scattering rates in Al, Phys. Rev. B 18, 742 (1978) | abstract | confirmed |
| C-009 | T. Guruswamy, D. J. Goldie and S. Withington, Nonequilibrium superconducting thin films with sub-gap and pair-breaking photon illumination (2015) | full_text | confirmed |
| C-010 | M. Frachet et al., Colossal c-axis response and lack of rotational symmetry breaking within the kagome plane of the CsV3Sb5 superconductor (2023) | full_text | confirmed |
| C-011 | H. Li et al., Discovery of conjoined charge density waves in the kagome superconductor CsV3Sb5, Nat. Commun. 13, 6348 (2022) | abstract | confirmed |
| C-012 | K. Y. Chen et al., Double Superconducting Dome and Triple Enhancement of Tc in the Kagome Superconductor CsV3Sb5 under High Pressure, Phys. Rev. Lett. 126, 247001 (2021) | abstract | confirmed |
| C-013 | F. H. Yu et al., Unusual competition of superconductivity and charge-density-wave state in a compressed topological kagome metal, Nat. Commun. 12, 3645 (2021) | abstract | confirmed |
| C-014 | M. Roppongi et al., Bulk evidence of anisotropic s-wave pairing with no sign change in the kagome superconductor CsV3Sb5, Nat. Commun. 14, 667 (2023) | full_text | confirmed |
| C-015 | S. C. Holbæk, M. H. Christensen, A. Kreisel and B. M. Andersen, Unconventional superconductivity protected from disorder on the kagome lattice, Phys. Rev. B 108, 144508 (2023) | full_text | confirmed |
| C-016 | A. Schmid, The approach to equilibrium in a pure superconductor: the relaxation of the Cooper pair density, Phys. Kondens. Materie 8, 129 (1968) | none | unverified |
| C-017 | A. A. Abrikosov and L. P. Gor’kov, Contribution to the theory of superconducting alloys with paramagnetic impurities, Zh. Eksp. Teor. Fiz. 39 (1960) | none | unverified |
| C-018 | M. Tinkham, Introduction to Superconductivity (Courier Corporation, 2004) | none | unverified |
| C-019 | H. Li et al., No observation of chiral flux current in the topological kagome metal CsV3Sb5, Phys. Rev. B 105, 045102 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary information was not supplied and was not found (no arXiv ancillary files; no published version located).
- The data repository was not opened (not permitted in this session). Values come from the figures' vector graphics, and the refit is my own model of the paper's description, not the authors' code.
- Several hosts were blocked by the session network policy, so [40], [41] and [43] were read as abstracts although open copies are listed. [53]–[55], [34]–[36] were read as abstracts.
- [46], [45], [26] and the correction to [56] were not read (C-016 to C-018 unverified).
- The priority claim was searched only briefly.
