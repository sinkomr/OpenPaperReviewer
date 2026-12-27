# Review of "Ultrafast Magnetization Induced from Raman-Active Axial Chiral Phonons"

| | |
|---|---|
| Paper | arXiv:2609.14179, version v1 (12 Sep 2026); the PDF title reads "Induced by" |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-18) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high. Phase 7 sub-agent: Claude Sonnet (alias "sonnet"); effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplement (Supplementary Secs. 3 and 6, Figs. S2–S4, Table S1) was not supplied and is not on arXiv, so claims that rest on it are marked Cannot Evaluate. Of the 30 outside sources in Appendix B, eight were opened in this run (five arXiv full texts, C-001 to C-004 and C-014; one Crossref abstract, C-005; two arXiv abstracts, C-009 and C-010); the other 22 are unverified, 18 at the level of the bibliographic record and 4 not reached or not looked up. Citation verification is partial.

## 1. Summary

The paper reports that a centrifuge pulse (a rotating-linear-polarization field of 139 ps duration at 796 nm) drives a 2.35 THz E(1)g phonon of CeF3, whose population then decays with a time of ≈281 ps at 1.4 K, and that a helicity-odd Faraday rotation of the probe, of 30–50 µrad, follows this population and is attributed to spin magnetization (a "phonon inverse Faraday effect"). What holds: the mode has a field-linear Zeeman splitting (≈0.0067 THz at 7 T, 11 K); the Raman sideband at the mode frequency changes side with centrifuge direction; its decay time is about 280 ps and the Faraday tail decays similarly; the Faraday rotation reverses with helicity, is absent at one detuned frequency, rises faster than linearly with pump energy and cannot be a pump-tail artefact at ≥300 ps. What does not yet hold is the assignment of the rotation to phonon-mediated spin magnetization, as distinct from other responses proportional to the same population, and the interpretation of its temperature dependence, which uses lifetimes that were not measured. The most important single reason is that the Faraday response is measured at only two centrifuge frequencies and without a spin-free control or an applied-field calibration. Supplementary material that the paper leans on was not available.

**In plain language.** The authors spin the atoms in a crystal of CeF3 with a special laser pulse and see a small rotation of a second laser beam's polarization that they say comes from the crystal becoming magnetic. The experiments clearly show that the atoms are set rotating, that they keep rotating for a very long time (about 0.3 ns), and that the polarization signal flips with the direction of the pulse's rotation. The claim that the signal is a true magnetization produced by the atomic rotation, and the account of how it changes with temperature, need further measurements.

## 2. What the paper establishes

- **The mode and its magnetic splitting** (A-01, A-03): a degenerate Raman mode at 2.35 THz that splits linearly with field (0.0067 ± 0.0016 THz at 7 T and 11 K, from Fig. 1B), with a coherence time of at least 6 ps.
- **Resonant, directional excitation** (B-01, B-02, B-06): the centrifuge excites a Raman sideband at the phonon frequency whose side follows the centrifuge direction.
- **A long-lived population** (B-03): the sideband decays with ≈281 ± 7 ps at 1.4 K, and the Faraday tail agrees with a decay of the same order (my fits give 240–300 ps). This is the most unusual number in the paper and it is backed by two signals.
- **A helicity-odd Faraday rotation tied to the driven population** (C-01, C-02, C-05, C-06): equal and opposite for the two helicities (about ±33 µrad at 300 ps), within ±3 µrad of zero at 1.96 THz, rising faster than linearly with pump energy (exponent 2.8 ± 0.55; quadratic fits with χ² 4.2 for 4 degrees of freedom, linear is excluded), and not a pump-tail artefact: a sech² pump has 0.056% of its peak at 350 ps and its tail decays in 39 ps against ≈280 ps measured.
- **Spin-population dependence of the splitting** (D-01 in part): the 7 T splitting follows 1/T from 11 to 80 K within the error bars (χ² 2.5/9; a constant gives 14.7/9).
- **Methods done well**: helicity modulation with lock-in detection; long delay chosen to remove the pump; the field amplitude of Eq. 2 fitted to data and not set by theory; error bars in Figs. 1B, 3B and 4A and two samples in Fig. 4A; open statement of the sources of the theory–experiment gap; the lifetimes from independent signals agree.
- Background statements in the abstract that cite earlier work (F-05, F-06) and the historical statement (A-07) hold.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Assignment of the rotation to phonon-mediated spin magnetization, and the separation of phononic from electronic origins (C-03, D-07, F-01)

The paper's evidence is a helicity-odd rotation that appears at the 2.35 THz resonance, not at 1.96 THz, with a quadratic energy dependence and a decay that follows the phonon population (Figs. 3A, 3B; B-03). These facts are compatible with spin magnetization produced by the population, and also with any other response proportional to the same population and odd in its angular momentum, such as a gyrotropy of the rotating lattice itself. The one lattice mechanism the paper estimates (polarization drag, 10^-8 rad) is derived in the supplement, which was not supplied, and the cited paper (ref 53) concerns gases. There is no spin-free control crystal (LaF3 is used only for a Raman line), no calibration of the rotation against an applied field, the conversion of the rotation to an effective field of about 10 µT (p. 10) uses a Verdet constant that the paper says was extrapolated and does not give, and the Faraday response is measured at two centrifuge frequencies, not scanned across the phonon and crystal-field frequencies. Direct crystal-field excitation is spectrally far (4.2 and 8.8 THz, per ref 21), but ref 21 itself, a preprint on the same crystal, reports a crystal-field route with vibronic mixing of crystal-field states with E1g Raman phonons (near 3.2 and 8.8 THz, not shown for the 2.35 THz mode), and the paper concedes that the phonon "always contains a small CEF component" (p. 8). "Clearly separate the phononic and electronic origins" is therefore stronger than what is shown. Evidence: Fig. 3A, 3B; pp. 7–8; C-001. What would resolve it: the same measurement on LaF3 or another crystal with no 4f spins; rotation against an applied field; a Faraday spectrum against centrifuge frequency with error bars.

The paper's own replies (p. 7 on the Kerr, polarization-drag and OIFE routes; p. 8 on the hybrid CEF route; the order-of-magnitude agreement of p. 9) were weighed in Phase 7 and leave the finding in place: they exclude a flat electronic response and a coherent hybrid term, not a lattice gyrotropy that follows the same population or the route through the CEF admixture of the phonon itself. D-07 is the narrowest of the three: direct resonant excitation of a crystal-field transition at 2.35 THz is excluded on spectral grounds, and only the admixture route remains open.

#### I-2: Temperature dependence attributed to PIFE through lifetimes that were not measured (D-04)

The signal at 350 ps falls from ≈52 µrad at 8 K to ≈3 µrad at 32 K and is 24 µrad at 1.4 K (Fig. 4B, no error bars, pump energy not stated). The paper explains the fall above 25 K by a shorter phonon lifetime and the drop at 1.4 K by slower spin excitation. Neither τph(T) nor τs(T) is measured. At a fixed delay the signal scales as n(350 ps) × τs, so a shorter spin lifetime (ref 8 shows 39 ps at 10 K falling to 2 ps at 150 K), a shorter phonon lifetime or sample heating would each produce the same trend. A rough estimate (this review's, with stated assumptions) suggests that stimulated decay into two acoustic phonons alone changes the rate by only a factor 1.4 at 30 K, where a factor ≈2.8 is needed. The statement that the decay rate rises with the acoustic phonon population (D-05) is true as physics but is an untested explanation here (Minor). The abstract's "consistent with the phonon inverse Faraday effect" therefore stands only as a weak statement, and the sentence that Fig. 4B "further distinguishes the PIFE, OIFE, and mechanical Faraday mechanisms" (p. 9) is not supported. What would resolve it: time-resolved Raman and Faraday decays at several temperatures at a fixed, stated pump energy.

## 4. Minor and cosmetic points

- The 74 ± 5 ps spin lifetime is not constrained by the data shown (C-04, Minor after the Phase 7 re-rating). Eq. 2 with a free amplitude B0 gives M(t) ∝ B0 τs n(t) for delays well after the pump; Fig. 3A shows only 300–600 ps, where the signal follows n(t) with decay ≈280 ps and τs enters only as a factor degenerate with B0. A refit of the plotted points (both helicities, several drive shapes) gives equal χ² for τs up to ≈40 ps, Δχ² ≈ 3 at 74 ps and excludes ≳100–150 ps depending on the assumptions, so the data bound τs from above and do not give ±5 ps. The conclusion that the phonon lifetime "surpasses the paramagnetic spin relaxation time" (B-04) stands with an upper bound. What would resolve it: delays before 300 ps, or a measured n(t) fitted jointly with the rise.
- The comparison with higher-frequency phonons has no data in the main text (F-02, Minor after the Phase 7 re-rating). The text says that "a more sizable spin response is observed" when the centrifuge aligns with this mode than with higher-frequency phonons, "as measured experimentally by time-resolved Faraday rotation" (p. 3). The main text shows Faraday data at 2.35 and 1.96 THz only; the Raman scan covers 1–7 THz, below the strongly split Eg lines at 9.5–11.9 THz (Fig. 1A), and the paper says only one resonance was seen. The supplement may hold such data; the text points to none. Neither the abstract nor the summary uses the comparison. What would resolve it: Faraday traces with the centrifuge tuned to the other modes.
- The 0.07 moment equals the splitting/(μB·B/h) (0.068); with the usual definition of splitting as 2μB it would be 0.034. The definition and the ≈25% uncertainty are not stated (A-02).
- The quadratic energy dependence uses four non-zero points over a factor 2.5 in energy; a cubic law fits as well (exponent 2.8 ± 0.55). Three 796 nm photons (4.67 eV) exceed the stated 4.5 eV gap (C-05, E-04).
- The off-resonance control is described as "below 1 µrad" but the points scatter ±3 µrad with no error bars (C-08).
- The solid curve of Fig. 4A is a 1/T form that exceeds the stated saturation of 0.008 THz below ≈10 K; the g-factor is not given (D-01).
- "Inhomogeneous broadening dominates" is inferred from a resolution-limited lower bound on the coherence time (B-05).
- The explanation of the long lifetime by limited three-phonon phase space (A-06) and the tesla-scale projection (E-04) are asserted without calculation.
- "Strong spin-phonon coupling" in the conclusion contradicts the body, which calls the coupling weaker or moderate (F-07).
- The title says "ultrafast", and the data are 300–600 ps after a 139 ps pump (F-04). The abstract's outlook sentence is one crystal below 33 K (F-03).
- The mode "has previously been overlooked in the literature" (A-08), yet it is also listed in LaF3 Raman data. The 422 fs oscillation period is 0.8% off the static 2.35 THz line (B-09).
- The pump energy and temperature are missing for Figs. 3A and 4B; the 350 ps value differs among Fig. 3A (≈29 µrad), Fig. 4B (≈24 µrad at 1.4 K) and Fig. 3B (≈3–20 µrad).
- The reference list holds entries 60–73 that no main-text citation reaches; there is no data or code availability statement.
- Not cited: Merlin's paper (C-004), which argues that phonon "magnetic moments" arise through electron-phonon coupling and depend on |Q|², relevant to how the moment in A-02 is read.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full (arXiv version): ref 8 (supports: lifetimes 0.6 ps and 39 ps, used as the paper uses them), ref 21 (supports in part: the polariton remark; its main result is a competing route in the same crystal), ref 53 (supports in part: gases only). Opened in full in Phase 7 (arXiv version): ref 14 (supports: the model gives a phonon moment inversely proportional to temperature). Opened at abstract level: ref 33 (supports; shows circular phonon trajectories in quartz were already controlled with shaped pulses). Not reachable (record only): refs 34, 23/24/41, 70/71, 40, 44 (whose record carries a publisher correction notice, content not opened), 42, 43. All 29 records looked up in Phase 1 match as cited; six further refs named in the Phase 1 triage (10, 48, 50, 51, 57, 66) were looked up in Phase 7 and match, and three (45, 55, 56) have no identifier. None of these nine was opened.

## 7. Methods

Sound: helicity modulation and lock-in detection; delay chosen to remove the pump; fitted rather than imposed field amplitude; error bars and two samples in Fig. 4A; open discussion of the amplitude gap. Gaps: no spin-free control or field calibration; Faraday spectrum at two frequencies; τs degenerate with B0; τph(T) and τs(T) not measured; pump energy and sample details missing; moment and fit function undefined; no data availability statement.

## 8. What would settle the open questions

1. Faraday rotation against centrifuge frequency (1–5 THz) with error bars, and the same on LaF3 or another crystal without 4f spins (the smallest set for I-1).
2. Time-resolved Raman and Faraday decays at 10, 20 and 30 K at a stated pump energy (I-2).
3. Faraday data before 300 ps with a joint fit of n(t) and M(t) (C-04).
4. Faraday traces at the 9.5–11.9 THz modes (F-02).
5. Rotation against an applied field in the same cryostat, with the Verdet constant of the sample (E-02, I-1).
6. The supplement, and a statement of the definition of the moment, the fit function with g, pump energies and error bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: field-split Raman pair at 2.35 THz | established |
| B-02: centrifuge direction sets the sign of the Raman peak | established |
| B-03: population lifetime of 281 ps at 1.4 K | established |
| B-08: centrifuge "never applied to solids before" | established (Low confidence: a negative literature search) |
| C-02: Faraday rotation switches sign with helicity | established |
| C-03: "phonon-mediated spin dynamics" | established in part |
| C-05: quadratic dependence on pulse energy | established |
| D-04: temperature dependence "consistent with the phonon inverse Faraday effect" | established in part |
| D-07: direct crystal-field excitation ruled out | established in part |
| F-01: "clearly separate" phononic and electronic origins | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A field-split Raman pair at 2.35 THz | 2 | Supported | none | High |
| A-02 | Moment of 0.07, much larger than nuclear | 2 | Partially Supported | Minor | Medium |
| A-03 | Elastic scattering lifetime above 6 ps | 2 | Supported | none | Medium |
| A-04 | Mode assigned to the lattice | 1 | Supported | none | Medium |
| A-05 | Shear displacement from DFPT | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Why the lifetime is long | 2 | Unsupported | Minor | Medium |
| A-07 | Early CeF3 phonon Zeeman effect | 1 | Supported | none | Medium |
| A-08 | Mode "previously been overlooked in the literature" | 2 | Partially Supported | Minor | Low |
| B-01 | Resonance at the phonon frequency | 2 | Supported | none | Medium |
| B-02 | Handedness of the drive sets the sign of the Raman peak | 2 | Supported | none | Medium |
| B-03 | Population lifetime of 281 ps | 3 | Supported | none | Medium |
| B-04 | Comparison with other modes and with the spin lifetime | 2 | Partially Supported | Minor | Medium |
| B-05 | Inhomogeneous broadening | 2 | Unsupported | Minor | Medium |
| B-06 | Angular momentum persists under dephasing | 2 | Supported | none | Medium |
| B-07 | Effective field proportional to the population | 2 | Partially Supported | Minor | Medium |
| B-08 | "Never applied to solids before" | 3 | Supported | none | Low |
| B-09 | Averaging of the birefringence oscillation | 1 | Supported | none | Medium |
| C-01 | Rotation vanishes off resonance | 2 | Supported | none | Medium |
| C-02 | Sign of the rotation follows the helicity | 2 | Supported | none | High |
| C-03 | The rotation is phonon-mediated spin dynamics | 3 | Partially Supported | Major | Medium |
| C-04 | Fitted spin lifetime of 74 ± 5 ps | 2 | Unsupported | Minor | Medium |
| C-05 | Quadratic pump-energy dependence | 2 | Supported | none | Medium |
| C-06 | Pump-field Kerr effect is negligible at 350 ps | 2 | Supported | none | High |
| C-07 | Mechanical Faraday effect | 2 | Cannot Evaluate | Minor | Low |
| C-08 | Remnant OIFE below 1 µrad | 2 | Partially Supported | Minor | Medium |
| D-01 | Zeeman splitting follows spin polarization | 2 | Partially Supported | Minor | Medium |
| D-02 | Quasi-static PIFE gives the right order of magnitude | 2 | Cannot Evaluate | Minor | Low |
| D-03 | Fast decrease above 25 K | 1 | Supported | none | Medium |
| D-04 | "Consistent with the phonon inverse Faraday effect from many-body spin-phonon coupling" | 2 | Partially Supported | Major | Medium |
| D-05 | Phonon decay rate rises with temperature | 2 | Unsupported | Minor | Medium |
| D-06 | Fall below 10 K, "contradicts the mechanical Faraday picture" | 2 | Unsupported | Minor | Medium |
| D-07 | Direct crystal-field excitation is ruled out | 2 | Partially Supported | Major | Medium |
| D-08 | OIFE needs electronic coherence, PIFE only phonon coherence | 2 | Supported | none | Medium |
| E-01 | Projected phonon amplitude | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Observed effective field of 10 µT at 10 K | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Two effects cost two orders of magnitude | 2 | Cannot Evaluate | Minor | Low |
| E-04 | Tesla-scale projection | 1 | Unsupported | Minor | Medium |
| F-01 | "Clearly separate the phononic and electronic origins" | 3 | Partially Supported | Major | Medium |
| F-02 | Larger response on this mode than on higher-frequency phonons | 2 | Unsupported | Minor | Medium |
| F-03 | A new avenue | 1 | Partially Supported | Minor | Medium |
| F-04 | "Ultrafast" in the title | 2 | Partially Supported | Minor | Medium |
| F-05 | Limits of IR-active phonon driving | 1 | Supported | none | Medium |
| F-06 | Axial phonons and magnetic moments | 1 | Supported | none | Medium |
| F-07 | "Strong spin-phonon coupling" | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Zalewski et al., A crystal-field route to THz-driven magnetization, arXiv:2607.08519 (2026) | full_text | confirmed |
| C-002 | J. Luo et al., Large effective magnetic fields from chiral phonons in rare-earth halides, Science 382, 698 (2023) | full_text | confirmed |
| C-003 | A. A. Milner, U. Steinitz, I. Sh. Averbukh, V. Milner, Observation of mechanical Faraday effect in gaseous media, Phys. Rev. Lett. 127, 073901 (2021) | full_text | confirmed |
| C-004 | R. Merlin, Magnetophononics and the chiral phonon misnomer, PNAS Nexus 4, pgaf002 (2025) | full_text | confirmed |
| C-005 | M. M. Wefers, H. Kawashima, K. A. Nelson, Optical control over two-dimensional lattice vibrational trajectories in crystalline quartz, J. Chem. Phys. 108, 10248 (1998) | abstract | confirmed |
| C-006 | A. Korobenko, A. A. Milner, V. Milner, Direct observation, study, and control of molecular superrotors, Phys. Rev. Lett. 112, 113004 (2014) | metadata | unverified |
| C-007 | A. S. Oreshonkov et al., Structural, electronic and vibrational properties of LaF3 according to density functional theory and Raman spectroscopy, J. Phys.: Condens. Matter 30, 255901 (2018) | metadata | unverified |
| C-008 | G. Schaack, Observation of circularly polarized phonon states in an external magnetic field, J. Phys. C 9, L297 (1976) | metadata | unverified |
| C-009 | A. A. Milner, V. Milner, Controlled excitation of rotons in superfluid helium with an optical centrifuge, arXiv:2306.01955 (2023) | abstract | confirmed |
| C-010 | K. Wang, A. Hardikar, A. A. Milner, V. Milner, An optical centrifuge with zero rotational acceleration, arXiv:2507.12689 (2025); published as Phys. Rev. A 112, 053102 (2025) | abstract | confirmed |
| C-011 | C. Leycuras et al., Magnetic susceptibility and Verdet constant in rare earth trifluorides, J. Appl. Phys. 55, 2161 (1984) | metadata | unverified |
| C-013 | T. Lin et al., Exceptional optical phonon coherence in enriched cubic boron arsenide via suppression of three-phonon scattering, Phys. Rev. Lett. 136, 116903 (2026) | metadata | unverified |
| C-014 | S. Chaudhary, D. M. Juraschek, M. Rodriguez-Vega, G. A. Fiete, Giant effective magnetic moments of chiral phonons from orbit-lattice coupling, Phys. Rev. B 110, 094401 (2024) | full_text | confirmed |
| C-015 | G. Schaack, Magnetic phonon splitting in rare earth trichlorides, Phys. B+C 89, 195 (1977) | metadata | unverified |
| C-016 | H. Gerlinger, G. Schaack, Crystal-field states of the Ce3+ ion in CeF3: a demonstration of vibronic interaction in ionic rare-earth compounds, Phys. Rev. B 33, 7438 (1986) | metadata | unverified |
| C-017 | V. Vasyliev et al., UV-visible Faraday rotators based on rare-earth fluoride single crystals: LiREF4 (RE = Tb, Dy, Ho, Er and Yb), PrF3 and CeF3, Opt. Express 20, 14460 (2012) | metadata | unverified |
| C-018 | A. Kirilyuk, A. V. Kimel, T. Rasing, Ultrafast optical manipulation of magnetic order, Rev. Mod. Phys. 82, 2731 (2010) | metadata | unverified |
| C-019 | C. Aku-Leh et al., Long-lived optical phonons in ZnO studied with impulsive stimulated Raman scattering, Phys. Rev. B 71, 205211 (2005) | metadata | unverified |
| C-020 | D. M. Juraschek, N. A. Spaldin, Orbital magnetic moments of phonons, Phys. Rev. Mater. 3, 064405 (2019) | metadata | unverified |
| C-021 | R. W. Boyd, Nonlinear Optics, 3rd ed. (2008) | none | unverified |
| C-022 | P. S. Pershan, J. P. Van Der Ziel, L. D. Malmstrom, Theoretical discussion of the inverse Faraday effect, Raman scattering, and related phenomena, Phys. Rev. 143, 574 (1966) | metadata | unverified |
| C-023 | S. Maehrlein, A. Paarmann, M. Wolf, T. Kampfrath, Terahertz sum-frequency excitation of a Raman-active phonon, Phys. Rev. Lett. 119, 127402 (2017) | metadata | unverified |
| C-024 | A. V. Savinkov, S. L. Korableva, M. S. Tagirov, H. Suzuki, K. Matsumoto, S. Abe, Revised measurements and interpretation of magnetic properties of oriented CeF3 single crystals, J. Low Temp. Phys. 185, 603 (2016) | metadata | unverified |
| C-025 | M. Battiato, G. Barbalinardo, P. M. Oppeneer, Quantum theory of the inverse Faraday effect, Phys. Rev. B 89, 014413 (2014) | metadata | unverified |
| C-026 | D. M. Juraschek, T. Neuman, P. Narang, Giant effective magnetic fields from optically driven chiral phonons in 4f paramagnets, Phys. Rev. Res. 4, 013129 (2022) | metadata | unverified |
| C-027 | D. M. Juraschek, P. Narang, N. A. Spaldin, Phono-magnetic analogs to opto-magnetic effects, Phys. Rev. Res. 2, 043035 (2020) | metadata | unverified |
| C-028 | P. D. Maker, R. W. Terhune, C. M. Savage, Intensity-dependent changes in the refractive index of liquids, Phys. Rev. Lett. 12, 507 (1964) | metadata | unverified |
| C-029 | P. Thalmeier, P. Fulde, Rare earth systems in a magnetic field: coupling of elastic and magnetic properties, Z. Phys. B 22, 359 (1975) | none | unverified |
| C-030 | P. Thalmeier, P. Fulde, Optical phonons of rare-earth halides in a magnetic field, Z. Phys. B 26, 323 (1977) | none | unverified |
| C-031 | J. M. Baker, R. S. Rubins, Electron spin resonance in two groups of lanthanon salts, Proc. Phys. Soc. 78, 1353 (1961) | none | unverified |

## Appendix C: Limits of this review

- The supplement (Supplementary Secs. 3 and 6, Figs. S2–S4, Table S1) was not supplied and is not on arXiv; claims resting on it (A-05, B-09 in part, C-07, D-02, E-01, E-03) are Cannot Evaluate or limited.
- Publisher hosts were not reachable: refs 34, 23, 24, 40, 41, 42, 43, 44, 70 and 71 were checked at record level only, and the benchmarks in the Phase 1 checklist were not opened. The paper's description of these works is therefore unverified.
- Ref 8 and the other opened arXiv texts are preprint versions and may differ from the published ones.
- Values read from plots (Figs. 1B, 3A, 3B, 4A, 4B) are read from 300 dpi crops with the uncertainties stated; the fits in C-04, C-05 and D-01 are this review's calculations on those readings and inherit their uncertainty.
- The negative literature claim in B-08 rests on a limited web search and is Low confidence.
- The review is an AI-assisted draft that a qualified person should check.

