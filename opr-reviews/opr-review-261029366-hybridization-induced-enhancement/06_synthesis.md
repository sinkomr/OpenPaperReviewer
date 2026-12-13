# Review of "Hybridization-Induced Enhancement of the Thermoelectric Response in the Kagome Material CsCr6Sb6"

| | |
|---|---|
| Paper | arXiv:2610.29366, v1 |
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

The paper reports resistivity, Hall, Seebeck, Nernst, thermal-conductivity and specific-heat data on CsCr6Sb6 crystals and concludes that hybridization between flat and dispersive bands enhances the thermoelectric response. The measurements stand: Seebeck and Nernst signals grow strongly below ~70 K (C-02, D-01), the derived numbers recompute (C-04–C-07, D-05, D-08), and the 30–80 K Nernst coefficient follows the heavy-fermion scaling form (D-09). What does not stand as written is the attribution to hybridization (C-03, D-03, D-07, D-10, F-01). The most important reason is that the only link is the coincidence of the onset with a temperature at which, in other groups' crystals, flat-band coherence and short-range antiferromagnetic order both set in. This crystal also shows a specific-heat anomaly there, and no measurement separates the two. A second reason is that the quantitative support uses m* = 60 m0, obtained by assigning the whole Sommerfeld coefficient to the single band seen in the Hall effect (D-04).

**In plain language.** The authors measured how much voltage a temperature difference produces in this layered metal, with and without a magnetic field. Below about 70 K these voltages grow a lot. Other experiments show that two things happen at about that temperature: the electrons become heavy (a "Kondo" effect) and the magnetic moments start to order over short distances. The paper argues that the heavy electrons cause the growth. It shows that heavy electrons could account for the size, but not that magnetism is not the cause.

## 2. What the paper establishes

- **Thermoelectric data.** Sxx is negative from 2 to 300 K and grows from ~2 to ~50 µV/K below ~100 K, with its steepest change near TF ~ 70 K (C-01, C-02). The Nernst signal is linear in field, negligible above ~80 K, and peaks at ~4.4 µV/K near 20 K (D-01). Raw field sweeps are shown (Fig. 3a), and the Seebeck coefficient barely changes at 9 T (C-10).
- **Transport and thermodynamic data.** The resistivity crossover with a kink at TF and a saturating upturn (B-01, B-02, B-04), electron-dominated Hall response and apparent density/mobility (B-05, B-06), γ = 90 mJ/mol K², ΘD = 185 K and vs = 1781 m/s (C-06), and a lambda-like Cp anomaly at TF (E-01).
- **Recomputable analysis.** The bare-band diffusion thermopower is only a few µV/K (C-04); a heavy-mass estimate gives ~−170 µV/K (C-05). The paper treats the two as limits, which is the correct reading. The phonon-drag window (18–37 K) and q/2kF values recompute (C-07). The paper's conclusion that phonon drag is kinematically plausible but of undetermined size is stated with appropriate care (C-09, F-03).
- **Descriptive scaling.** Between 30 and 80 K the Nernst coefficient is described by the two-fluid scaling form of Yang [C-004] with T* = 80 K (D-09), and the 20 K point sits near the semiclassical ν/T = 283 µ/EF line (D-08).
- **Cited background** on CsCr6Sb6 (flat bands, 10–15 meV STS gap, coherence crossover near 72 K, short-range order near 80 K) is reported correctly (A-04, A-05) [C-001, C-002, C-003].

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The enhancement is not separated from the concurrent magnetic onset (C-03, D-03, D-10, F-01, F-02).** The Seebeck and Nernst onsets are tied to hybridization by temperature coincidence with ARPES coherence at ~72 K [C-002]. But the same ARPES work reports that the coherence crossover coincides with short-range AFM order [C-002], µSR places short-range order with ~45% volume fraction at ~80 K [C-003], which equals the fitted T* (D-10), and the paper's own crystal shows a lambda-like Cp anomaly at TF (Fig. 2b, E-01). Multiband transport (B-06) and magnetic scattering are not tested; the weak 9 T response (C-10, C-11) is expected for these alternatives too. The paper's introduction itself calls hybridization, magnetism and Kondo screening "closely intertwined". What is established is an enhancement below the temperature where coherence and short-range order both set in. *Would resolve it:* thermoelectric data under a tuning parameter that separates the magnetic onset from coherence (pressure, substitution, thin flakes), or a non-hybridized analogue measured in the same set-up.

**M2. The heavy mass that carries the quantitative support rests on a one-band assignment (D-04, D-06, D-07).** m* = 60 m0 comes from γ/γ0, with γ0 computed for a free-electron band at the Hall density (arithmetic verified: γ0 = 1.51 mJ/mol K², m* = 59.8). This assigns all of γ, which in a flat-band system is largely flat-band DOS, to the electron band that dominates the Hall effect. The "good agreement" with [26] is numerical only: [26] obtained m* = 60 from γ = 75 and n ~ 10¹⁹ cm⁻³ [C-001], whereas this paper has γ = 90 and n = 1.3×10²⁰. With the bare mass, EF is ~60 times larger and the semiclassical Nernst estimate falls far short, so the agreement in Fig. 3(b,c) follows from the m* choice. Eq. (4) is also applied at 20 K, where T/TF ~ 0.55, outside the T ≪ TF regime of its source [C-005]. *Would resolve it:* an independent mass and EF for the Hall carriers (ARPES band velocity, quantum oscillations, or the low-T S/T slope), or a two-band analysis.

## 4. Minor and cosmetic points

- A-02 (Minor): the ±5% heat-loss and ±10% geometry uncertainties for κ are asserted without method; the thickness of a ~10 µm crystal needs a stated measurement.
- B-03 (Minor): the six-parameter modified-Hamann fit reproduces ρ(T) (recomputed), but TK = 15 K has no uncertainty, and ρ0 and A are fit parameters, not set from the 100–200 K line as the text implies (A = 1.2×10⁻³ vs a 100–200 K slope of ~6×10⁻⁴ mΩ cm/K).
- B-07 (Minor): the density comparison with CsV6Sb6 holds (1.3×10²⁰ vs 2.1×10²¹ cm⁻³ [C-006]); the mobility comparison rests on [42], which could not be read [C-009].
- C-08 (Minor): κph lacks a peak, but its attribution to magnetic phonon scattering is untested; boundary scattering in a 10 µm platelet or defects are alternatives.
- C-11 (Minor): [55] reports field independence of the Nernst coefficient, not the Seebeck coefficient, of CeCu2Si2 (preprint read) [C-007]; [54] could not be read, and its title names NMR and specific heat [C-010].
- D-06 (Minor): the semiclassical estimate matches within a factor ~2 only below ~20 K.
- D-11 (Minor): the asymmetric-DOS explanation is a proposal; the STS Fano result [27] could not be read [C-008].
- E-02 (Minor): the attribution of the sharp Cp anomaly to short-range order is untested; no entropy or field dependence is given, and [26] reported only a subtle kink on its crystal.
- D-02 (Cosmetic): Fig. 3(a) shows Syx < 0 at +9 T, but Fig. 3(b) plots "Syx measured at 9 T" as positive.
- Fig. 2(a) is said to illustrate the measurement configuration but contains no schematic.
- ℓph in Fig. 2(d) is about 2.3 times larger than 3κph/(Cph vs) recomputed from Fig. 2(b,c) at both 20 and 80 K (C-09); no conclusion depends on it.
- The paper does not state how many crystals were measured or whether all data come from one crystal; no quantity except κ carries an uncertainty.
- Ref. [4]: "Lodon" for London.

## 5. Concerns raised at intake

Not applicable: standard review with no concerns given.

## 6. References

- [26] Song et al. 2025 (full text) supports the background it is cited for (flat bands, 10–15 meV gap, Kondo picture). It supports the m* comparison only in part, because its inputs (γ, n) differ [C-001].
- [29] Zhang et al. 2026 (full text) supports TF ~ 72 K. It also states that the crossover coincides with short-range AFM [C-002].
- [28] Liu et al. (preprint full text) supports short-range order, at ~80 K with 45% volume fraction [C-003].
- [56] Yang 2020 (preprint full text) supports the scaling as used. Its T* is fitted, and its author notes that two compounds deviate and that other explanations cannot be excluded [C-004].
- [30] Behnia 2009 (preprint full text) supports Eq. (4) for T ≪ TF; the paper applies it at T/TF ~ 0.5 [C-005].
- [43] Shi et al. 2022 (full text) supports the CsV6Sb6 density only [C-006].
- [55] Sun & Steglich (preprint full text) reports field-independent Nernst, not Seebeck, data [C-007].
- Not read beyond metadata: [27] [C-008], [42] [C-009], [54] [C-010].
- Records of 25 references checked against Crossref all match; [44] carries a correction notice, and no claim depends on the corrected content.

## 7. Methods

- Samples: no characterization, crystal count or crystal-to-figure map. The crystal differs from [26] in n, γ and the Cp anomaly (Topic 1, gap).
- Thermoelectric technique: clean, antisymmetrized raw Nernst sweeps and 0/9 T Seebeck comparison are sound. Thermometry and loss estimates are not described (Topic 2).
- Single-band Hall and m*: the most consequential gap (Topic 3).
- Fits: they reproduce the data and are presented as phenomenological. They have no uncertainties or residuals and little discriminating power (Topic 4).
- Controls: phonon drag is treated carefully. The magnetic and multiband alternatives are not tested (Topic 5).
- Numbers: nearly all recompute. Three figure inconsistencies are noted (Topic 6).
- No data availability statement (Topic 7).

## 8. What would settle the open questions

1. Thermoelectric measurements under a parameter that separates the short-range magnetic onset from the flat-band coherence crossover, or on a non-hybridized analogue such as CsV6Sb6 in the same set-up (resolves M1). **Smallest set for the Major findings: items 1 and 2.**
2. An independent effective mass and Fermi energy for the Hall carriers (ARPES band velocity, quantum oscillations, or the S/T slope), or a two-band analysis of ρxx, ρyx, Sxx and Syx (resolves M2).
3. A statement of which crystal(s) each figure used, with XRD and composition, and S(T), ν(T) on a second crystal.
4. Entropy under the Cp anomaly and Cp in field (E-02).
5. Fit uncertainties and residuals for Eq. (1) and Eq. (5); the sensitivity of TK and T* to the fit window.
6. Correction of the sign in Fig. 3(b), the Fig. 2(a) schematic reference and the ℓph normalization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: CsCr6Sb6 a flat-band Kondo system with 10–15 meV gap (cited) | established |
| A-05: TF ~ 70 K coherence crossover with short-range AFM (cited) | established |
| C-02: Seebeck enhancement below ~100 K, steepest at TF | established |
| C-03: Seebeck onset from hybridization-driven reconstruction | established in part |
| D-01: Nernst negligible above TF, rises below, peaks near 20 K | established |
| D-03: Nernst enhancement from correlated quasiparticles, not phonon drag at 30–80 K | established in part |
| D-07: Nernst magnitude reflects small renormalized EF and high mobility | established in part |
| D-09: Nernst 30–80 K follows heavy-fermion universal scaling | established |
| D-10: T* ≈ 80 K ties Nernst signal to correlated quasiparticle state | established in part |
| F-01: hybridization-induced enhancement of the thermoelectric response | established in part |
| F-02: CsCr6Sb6 established as platform for flat-band Kondo thermoelectrics | established in part |
| F-03: extrema at 20–25 K with phonon drag and quasiparticles both possible | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-flux crystals, 1×1×0.01 mm³ | 1 | Supported | none | High |
| A-02 | κ uncertainty ±5% losses, ±10% geometry | 1 | Unsupported | Minor | Medium |
| A-03 | Antisymmetrization of transverse signals | 1 | Supported | none | High |
| A-04 | Flat bands, 10–15 meV gap, Kondo-insulating crossover [26] | 1 | Supported | none | High |
| A-05 | TF ~ 70 K crossover with short-range AFM [28,29] | 1 | Supported | none | High |
| A-06 | Kagome flat bands a route to correlations | 1 | Supported | none | Medium |
| B-01 | Resistivity crossover, kink at TF | 1 | Supported | none | High |
| B-02 | log T below 20 K, saturation below 10 K | 1 | Supported | none | Medium |
| B-03 | Modified Hamann fit, TK = 15 K | 2 | Partially Supported | Minor | Medium |
| B-04 | −T² below 4 K | 1 | Supported | none | Medium |
| B-05 | Electron-dominated Hall | 1 | Supported | none | High |
| B-06 | Apparent n falls, µ rises | 1 | Supported | none | High |
| B-07 | Lower n, higher µ than CsV6Sb6 | 1 | Partially Supported | Minor | Medium |
| B-08 | Low n consistent with Kondo hybridization | 2 | Supported | none | Medium |
| C-01 | Sxx negative | 1 | Supported | none | High |
| C-02 | Seebeck enhancement, dS/dT peak at TF | 1 | Supported | none | High |
| C-03 | Seebeck onset from hybridization | 2 | Partially Supported | Major | Medium |
| C-04 | SN0 few µV/K, too small | 1 | Supported | none | High |
| C-05 | SN* ≈ −170 µV/K at 20 K | 1 | Supported | none | High |
| C-06 | γ = 90, ΘD = 185 K, vs = 1781 m/s | 1 | Supported | none | Medium |
| C-07 | Phonon-drag window 18–37 K, q/2kF | 1 | Supported | none | High |
| C-08 | Glasslike κph coupled to magnetism | 2 | Partially Supported | Minor | Medium |
| C-09 | Phonon drag plausible, size undetermined | 1 | Supported | none | Medium |
| C-10 | 0 T and 9 T Seebeck overlap | 1 | Supported | none | High |
| C-11 | 9 T too weak to perturb hybridized state | 1 | Partially Supported | Minor | Medium |
| D-01 | Nernst linear in B, rises below TF, peak ~20 K | 1 | Supported | none | High |
| D-02 | Fig. 3(b) "Syx measured at 9 T" | 1 | Partially Supported | Cosmetic | High |
| D-03 | Nernst from correlated quasiparticles, not phonon drag 30–80 K | 2 | Partially Supported | Major | Medium |
| D-04 | m* ≈ 60 m0, agrees with [26] | 2 | Partially Supported | Major | Medium |
| D-05 | EF ~ 18 K and ~36 K | 1 | Supported | none | High |
| D-06 | Syx^sc reproduces order of magnitude | 2 | Partially Supported | Minor | High |
| D-07 | Nernst magnitude from renormalized quasiparticles | 2 | Partially Supported | Major | Medium |
| D-08 | Fig. 3(c) point at 20 K | 1 | Supported | none | High |
| D-09 | Universal scaling 30–80 K, T* = 80 K | 2 | Supported | none | Medium |
| D-10 | T* ≈ 80 K ties Nernst to correlated state | 2 | Partially Supported | Major | Medium |
| D-11 | Asymmetric DOS, Fano lineshape | 2 | Unsupported | Minor | Low |
| E-01 | Lambda-like Cp anomaly at TF | 1 | Supported | none | High |
| E-02 | Anomaly from short-range magnetic ordering | 2 | Unsupported | Minor | Medium |
| F-01 | Hybridization-induced enhancement | 2 | Partially Supported | Major | Medium |
| F-02 | Platform for flat-band Kondo thermoelectrics | 2 | Partially Supported | Major | Medium |
| F-03 | Extrema at Tp with mixed contributions | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Song et al., Nat. Commun. 16, 5643 (2025) [26] | full_text | confirmed |
| C-002 | Zhang et al., Nat. Commun. 17, 4013 (2026) [29] | full_text | confirmed |
| C-003 | Liu et al., Phys. Rev. Lett. 136, 256601 (2026) [28], read as arXiv:2508.08580v1 | full_text | confirmed |
| C-004 | Yang, Phys. Rev. Res. 2, 033105 (2020) [56], read as arXiv:2003.08183v2 | full_text | confirmed |
| C-005 | Behnia, J. Phys.: Condens. Matter 21, 113101 (2009) [30], read as arXiv:0810.3887 | full_text | confirmed |
| C-006 | Shi et al., Nat. Commun. 13, 2773 (2022) [43] | full_text | confirmed |
| C-007 | Sun & Steglich, Phys. Rev. Lett. 110, 216408 (2013) [55], read as arXiv:1212.1962v1 | full_text | confirmed |
| C-008 | Yang et al., Phys. Rev. B 113, 155128 (2026) [27] | metadata | unverified |
| C-009 | Yin et al., Chin. Phys. Lett. 38, 127401 (2021) [42] | metadata | unverified |
| C-010 | Brüning et al., Phys. Rev. B 82, 125115 (2010) [54] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; the supplementary figures of [26] (STS, Hall) were not opened.
- [27], [42] and [54] were reached only as bibliographic records; statements resting on them (D-11, the mobility part of B-07, the CeRu4Sn6 part of C-11) are unverified.
- [28], [30], [55], [56] were read as arXiv preprints, not the published versions.
- Background references [1]–[25], [31]–[41], [44]–[53], [57]–[68] were not read; 25 records were checked against Crossref.
- No raw data were available; values read from figures carry reading uncertainty of roughly 5–10%, which affects the ℓph and scaling comparisons.
- The whole review was done by one agent, without sub-agents, and Phase 7 was not done in a fresh context.
