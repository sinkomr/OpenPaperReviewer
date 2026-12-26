# Review of "Real-space Visualization of Emergent Electron Crystals in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2609.12057, v1 |
| Notices on the paper | none found (arXiv listing opened 2026-12-18; no correction, withdrawal or retraction) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is all: every outside source was opened in Phase 7 and is confirmed or corrected. The full texts of C-001 to C-006 were read; C-007 to C-012 were read at abstract level only (C-007, C-008 for background statements, C-009 to C-012 as benchmarks), and the two corrected sources (C-002, and C-011/C-012 whose abstracts did not carry the points attributed to them) are described in 07_verification.md.

## 1. Summary

The paper reports scanning-tunneling spectroscopy on one rhombohedral hexalayer graphene device, in which gate-tunable periodic modulations of the density of states appear over about −3.4 to −1.1 V: stripe, then an oblique lattice with a period near 30 nm, then a honeycomb lattice. The observations are clear, reproducible across two tips and locations, melt at about 3.1 K (oblique) and 4.2 K (honeycomb), and show an abrupt symmetry change with real-space coexistence. The paper's interpretation goes further: that these are metallic electron crystals in which about a tenth of the carriers crystallize, not nesting-driven density waves, and that the honeycomb phase may be a metallic anomalous Hall crystal and the oblique phase an orbital antiferromagnet, "establish a new paradigm". The measurements support the first set of statements; the interpretation is supported only as a set of possibilities, and the abstract's "establish" is stronger than the paper's own Discussion ("Further studies are needed"). The main reasons: the argument against a Fermi-surface-tied density wave is not discriminating (the crystal density tracks about 0.1 of the carrier density, which is also how a Fermi-surface wavevector scales), the Fermi surface is not extracted at the crystal gate voltages, and no Hall, magnetization or charge-per-site measurement exists for this device.

**In plain language.** The authors used a very sensitive microscope to photograph repeating patterns in the electron density of a thin graphite-like material, and the photographs are convincing: patterns that change shape as electrons are added and melt when warmed. What the patterns are is less clear. The authors suggest they are crystals formed by a small fraction of the electrons and linked to tiny magnetic moments. The evidence is consistent with that suggestion but does not rule out simpler explanations, and the magnetic link was not measured directly in this sample.

## 2. What the paper establishes

- Gate-tunable, temperature-dependent periodic modulations of dI/dV near the Fermi energy, in a sequence of stripe, oblique and honeycomb order, in one R6G device (B-01, B-02, B-05, A-02, A-03). The oblique lattice breaks C3 with a period of about 30 nm and a modulation of more than a factor of two (B-02, B-03); an abrupt symmetry change occurs near VG = −2.57 V with oblique and honeycomb regions coexisting in space (B-04, B-05, C-07). The group's measurements are carefully presented: the gate dependence, temperature series, and Fourier analysis are described and, where recomputed (period, g-factor fit, density ratio), agree with the plots.
- The crystal density is about a tenth of the hole density (nCrystal/|n| ≈ 0.09–0.10 over |n| = 0.6–1.1 × 10¹² cm⁻²), so these are not one-carrier-per-cell Wigner crystals (C-01, C-02), and the honeycomb site density is about 0.2 |n| (C-01).
- Melting at about 3.1 K and 4.2 K, with the honeycomb order sharper at 3.8 K than at 0.3 K (D-01 to D-03, D-05).
- A field-induced A/B splitting in the oblique phase, of slope 0.9 ± 0.1 meV/T (effective g ≈ 16), eight times the spin value and compatible with an orbital origin (E-01 to E-03).
- The hedged suggestions that the honeycomb phase may be an anomalous Hall crystal and the oblique phase an orbital antiferromagnet are compatible with the data (F-01, F-02).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The crystal-versus-density-wave argument and the nesting exclusion are not discriminating (C-05, C-10)

The paper argues for an electron crystal and against a nesting charge-density wave from (a) continuity of nCrystal across the oblique–honeycomb transition, (b) a gate-dependent orientation, unusual symmetries and large amplitude, and (c) a mismatch between the crystal and QPI wavevectors (p. 6–7). Reading Fig. 2i, nCrystal ≈ 0.1 |n| over most of the range (C-01), so the crystal wavevector scales as |n|^1/2, the same scaling as a Fermi wavevector; continuity and scaling therefore do not separate a localized-carrier crystal from a Fermi-surface-tied order (C-05). Items in (b) are also compatible with a density wave. For (c), which is the claim C-08 (rated Minor after the Phase 7 defence pass, because the "conventional weak-coupling" alternative it names is excluded), the comparison is with the dominant QPI ring, a factor of 2–3 larger than the crystal vector (B-06); the QPI that sets the geometry is taken at VG = −1 V outside the crystal range, the rings are faint inside it (ED7), the Fermi-level band is bottom-layer and weakly seen (ED3), and no Fermi surface is extracted and compared with candidate vectors, such as the inner–outer annulus difference or inter-flavor vectors (C-08, C-10). The theory cited as ref. 9 (C-006) itself ties the crystal wavevector to Mexican-hat scales. What stands: simple 2kF nesting from the visible ring is excluded. What would resolve it: a quantitative Fermi-surface extraction at several crystal gate voltages with all candidate vectors against the crystal peaks, and a period-versus-Fermi-surface test at fixed density.

#### I-2: "metallic electron crystals in which a subset of the carriers crystallizes" is an inference from a density ratio and a contact-limited conductance (C-11, F-04)

The abstract's "supports metallic electron crystals in which a subset of the carriers crystallizes" combines nCrystal ≈ 0.1 |n| with a two-terminal tip-contact conductance of about 75–115 µS at an unstated temperature, which shows a non-insulating state but not metallic temperature dependence (A-08, C-09). There is no measurement of charge per site, compressibility or other localization. The cited bases do not describe this regime: ref. 8 (C-005) reports a crystal with at most 15 % itinerant carriers on the electron side, refs. 7 and 9 (C-004, C-006) near-integer fillings, and the AHC theory of ref. 1 (C-003) one carrier per cell (a ≈ 11 nm at the density considered, against 36–46 nm here, calculation). The paper's picture has about ten carriers per cell and a minority crystallized, and no comparison of periods, fillings or symmetries with any theory is made. The paper's own support for the minority-crystallized picture is that "only a minority of the doped carriers crystallize, while the remainder stays itinerant", "consistent with the coexistence of QPI and a crystalline pattern with different length scales" (p. 6). That shows an itinerant component next to a periodic pattern, which any density wave of a metal also gives (the density wave gaps only part of the Fermi surface), and the QPI rings are faint inside the crystal range (ED7), so it does not show that the crystallized carriers are localized. Consequently what the data establish is a gate-tunable translation-symmetry-breaking order in a conducting state (F-04), not that localized carriers form it. Resolving it needs a charge-per-site or compressibility measurement, temperature-dependent conductance, a quantitative comparison with the cited theories, and a second device.

#### I-3: The orbital-magnetism link rests on a cross-device overlap and an uncontrolled field comparison (E-05, F-05)

The abstract's "the same phase space" as orbital magnetism rests on transport in a different device (ED2) and an estimated STM line whose density axis is reliable to about 10 % but whose field axis is unconstrained (A-01; d, ε, n0 and E0 are not given); the paper itself notes that the anomalous-Hall region varies from device to device, and ref. 59 (C-002) shows the anomalous Hall effect at some densities of the triangle and not at others in another device, without giving a common window. The only STM evidence of magnetic response in the honeycomb phase is sharpening at 50 mT against a zero-field state prepared by a fast gate cycle that the paper describes as metastable (E-04, E-06); for the oblique phase it is a field-induced A/B splitting, with no zero-field signature and one field polarity (E-03). The abstract's final sentence, "These results establish a new paradigm … intertwined with orbital magnetism", contradicts the Discussion ("Further studies are needed to fully establish this connection", p. 12). The narrower form that stands: the order shows a field response compatible with an orbital role. What would settle it: a Hall or magnetization measurement on the STM device or a calibrated (n, E) trajectory, field reversal of the A/B splitting, and a relaxed zero-field control for the honeycomb phase.

## 4. Minor and cosmetic points

- A-01: the electric-field position of the STM line rests on unstated d, ε, n0, E0; the density scale is checkable (≈ 0.33 × 10¹² cm⁻² per volt).
- A-07: the topograph said to show no crystal contrast is not shown.
- A-08, C-09: the Corbino conductance is contact-limited (about 10 kΩ), at an unstated temperature.
- A-09 (Cosmetic): ref. 10 as read does not report the "strongly fluctuating resistance" attributed to it on p. 3; the data are in ED2b.
- B-08: ref. 1 gives a honeycomb-like charge density for the AHC, but not site-resolved spectral inequivalence.
- C-08 (Minor after the Phase 7 defence pass): only the dominant-ring QPI vector is compared quantitatively with the crystal vector; the "conventional weak-coupling" alternative is excluded, other Fermi-surface vectors are not tested (this is the substance of I-1).
- C-03: Fig. 2j shows θCrystal of 73–86° (oblique) and 60–72° (honeycomb), wider than "80–85°" and "about 60°".
- C-06: first-order reorientation rests on a hysteretic point at one gate voltage.
- E-02: g = 16.0 ± 1.1 is the fit through the origin with the printed bars (reproduced: 15.9 ± 1.1); a free intercept gives 15.5 ± 2.4; the 2 T point is low.
- E-06 and F-03: the magnetic attribution lacks a relaxation or field-reversal control; the lack of Hall response in the oblique phase is from another device. The text says larger fields have "little further effect", while the ED12 caption reports a lattice-constant change at 0.5 T and local suppression at 1 T.
- Units: the FT axes are evidently cycles per nm while the Methods use 2π.
- D-01: the q1 peak amplitude in Fig. 3i is not strictly monotonic (a rise of about 25 % at 2.5–2.7 K); "3.1 K" and "4.2 K" are read from drops, not fits.
- Refs 15 and 45 are the same paper (Cosmetic). Ref. 36 is listed as 2026 though first posted in 2025 (the cited version is later).
- No data or code availability statement.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Six references were read in full (C-001 to C-006; C-002 was corrected in Phase 7 for the description of its anomalous-Hall density range): ref. 10 supports the orbital-magnetism region and the hexalayer phase diagram but not the "fluctuating resistance" attributed to it; ref. 1 supports a honeycomb-like AHC charge density but at one carrier per cell and without site-resolved spectra; refs. 7, 8, 9 support the concept of a crystal coexisting with itinerant carriers in different regimes and proportions; ref. 59 shows an anomalous-Hall region that differs between devices and two-fold transport anisotropy in the same triangle. Ref. 36 (C-007) was read at abstract level. Refs. 5 and 48–51 were checked by record only and are not relied on for any verdict; D-04 is judged on the paper's hedged wording, with Rozen et al. (C-010, abstract) as the thermodynamic benchmark. Relevant work not cited, all read at abstract level only: Grüner on charge-density waves (C-011), Fischer et al. on reproducibility in STS (C-012), and Ge et al. on nematic Wigner crystals in tetralayer graphene (C-008); the nesting and STS-practice standards invoked in the review are the reviewer's own reasoning, which these abstracts do not state.

## 7. Methods

STM mapping is carefully done and the electronic origin of the contrast is well indicated by gate, temperature and field dependences, but the topograph is not shown and setpoints change between temperature series. The device is single, with no post-anneal stacking check at the imaged spot and cracks and a relaxed region on the flake. The gate-to-density conversion is only partially recoverable, and the field axis is not. The Fourier analysis is described in outline, with no error bars in Fig. 2i–k and an unstated peak-fitting procedure. QPI is shown outside the crystal range and faintly inside it. The tip-contact transport is a useful check against an insulator but is contact-limited. Temperature and field series have few repeats, one hysteresis point and no field reversal. No data or code are made available.

## 8. What would settle the open questions

Smallest set that would resolve I-1 to I-3, most decisive first:
1. A Fermi-surface extraction at crystal gate voltages with all candidate vectors against the crystal peaks, and a measurement of how the period changes with Fermi-surface size at fixed density (I-1).
2. A measurement of charge per site, compressibility or charging in the crystal range, and temperature-dependent conductance (I-2).
3. A Hall or magnetization measurement of the STM device, or a calibrated (n, E) trajectory; field reversal of the A/B splitting; a slowly relaxed zero-field control for the honeycomb pattern (I-3).
4. The device geometry (d, ε, n0, E0), error bars on nCrystal, θ and amplitudes, topographs beside the maps, a second device, and a data and code deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: crystal density about ten times lower than the hole density | established |
| C-07: honeycomb to oblique through a first-order quantum transition | established |
| C-10: Fermi surface lacks the geometry for nesting | established in part |
| C-11: metallic electron crystals in which a subset crystallizes | established in part |
| E-02: linear splitting, g = 16.0 ± 1.1 | established |
| E-04: 50 mT sharpens the honeycomb pattern | established |
| E-05: honeycomb in the same region as orbital magnetism | established in part |
| F-01: honeycomb may be a metallic AHC | established (as a stated possibility) |
| F-02: oblique phase consistent with an orbital antiferromagnet | established (as a stated possibility) |
| F-04: visualized emergent electronic crystals | established in part |
| F-05: a new paradigm intertwining charge order and orbital magnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we estimate that the gate-voltage trajectory accessed in our experimen… | 2 | Partially Supported | Minor | Medium |
| A-02 | The gate-dependent tunneling spectra in Fig. 1f exhibit pronounced flu… | 1 | Supported | — | High |
| A-03 | These fluctuations are consistent across repeated measurements and are… | 2 | Supported | — | Medium |
| A-04 | We assign the lower- and middle-energy peaks to the van Hove singulari… | 2 | Supported | — | Medium |
| A-05 | A pronounced Mexican-hat-shaped valence band is observed… | 1 | Supported | — | High |
| A-06 | with no indication of spontaneous rotational symmetry breaking in the … | 2 | Supported | — | Medium |
| A-07 | Simultaneously acquired topographic images showed no discernible elect… | 2 | Partially Supported | Minor | Medium |
| A-08 | The resulting conductance trace (blue curve in Fig. 1f) confirms the c… | 2 | Partially Supported | Minor | Medium |
| A-09 | Previous transport measurements on a dual-gated device revealed strong… | 1 | Partially Supported | Cosmetic | Medium |
| A-10 | This region likely corresponds to the electron crystal phases responsi… | 2 | Supported | — | Medium |
| B-01 | spectroscopic imaging near the Fermi energy reveals a sequence of stri… | 2 | Supported | — | Medium |
| B-02 | The resulting pattern explicitly breaks the threefold rotational symme… | 2 | Supported | — | High |
| B-03 | with the dI/dV signal differing by more than a factor of two between t… | 2 | Supported | — | High |
| B-04 | Further increasing the gate voltage causes an abrupt reorientation of … | 2 | Supported | — | Medium |
| B-05 | The rotated state persists over a narrow gate voltage interval of 0.04… | 2 | Supported | — | Medium |
| B-06 | Throughout the crystalline regime, the crystal wavevectors’ magnitudes… | 2 | Supported | — | Medium |
| B-07 | site A exhibits a broader peak at higher energy, whereas site B displa… | 2 | Supported | — | Medium |
| B-08 | The inequivalent local electronic structures of the two basis sites in… | 2 | Partially Supported | Minor | Medium |
| B-09 | This rotation is hysteretic: forward and backward gate sweeps yield di… | 2 | Supported | — | Medium |
| C-01 | the crystal density is approximately an order of magnitude lower than … | 2 | Supported | — | Medium |
| C-02 | inconsistent with a conventional Wigner crystal containing one doped c… | 2 | Supported | — | High |
| C-03 | It remains near 80-85° throughout the oblique phase before jumping to … | 2 | Partially Supported | Minor | Medium |
| C-04 | nCrystal evolves continuously across the oblique-to-honeycomb transiti… | 2 | Supported | — | Medium |
| C-05 | This behavior suggests that a well-defined population of carriers crys… | 3 | Unsupported | Major | Medium |
| C-06 | The abrupt reorientation, together with its gate-voltage hysteresis, i… | 2 | Partially Supported | Minor | Medium |
| C-07 | we observe electronic lattice patterns that evolve from a honeycomb st… | 2 | Supported | — | Medium |
| C-08 | the gate-dependent crystal orientation, unconventional crystal symmetr… | 3 | Partially Supported | Minor | Medium |
| C-09 | Both crystals emerge in a metallic regime… | 2 | Partially Supported | Minor | Medium |
| C-10 | The Fermi surface extracted from quasiparticle-interference measuremen… | 2 | Partially Supported | Major | Medium |
| C-11 | Together with metallic transport and a crystal-site density much lower… | 3 | Partially Supported | Major | Medium |
| D-01 | the peak amplitudes decrease monotonically with temperature and drop s… | 2 | Supported | — | Medium |
| D-02 | Upon further warming to 4.2 K (Fig. 3e), the long-range order rapidly … | 2 | Supported | — | Medium |
| D-03 | the honeycomb crystal becomes increasingly ordered, developing a clear… | 2 | Supported | — | Medium |
| D-04 | is reminiscent of the Pomeranchuk effect, in which entropy associated … | 2 | Supported | — | Medium |
| D-05 | The critical carrier density for the oblique-to-honeycomb transition i… | 2 | Supported | — | Medium |
| E-01 | At 1.5 T, a clear √2 × √2 superstructure emerges in the real-space ima… | 2 | Supported | — | Medium |
| E-02 | The splitting increases linearly as the magnetic field increases (Fig.… | 2 | Supported | — | Medium |
| E-03 | This large g-factor, far exceeding the free-electron value, indicates … | 3 | Supported | — | Medium |
| E-04 | a field as small as B = 50 mT noticeably sharpens the honeycomb patter… | 2 | Supported | — | Medium |
| E-05 | the honeycomb crystal emerges in the same region of the phase diagram … | 2 | Partially Supported | Major | Medium |
| E-06 | The marked response to a small magnetic field may be interpreted as fi… | 3 | Partially Supported | Minor | Medium |
| F-01 | These observations suggest that the honeycomb phase may be a metallic … | 3 | Supported | — | Medium |
| F-02 | the magnetic-field response of the oblique crystal is consistent with … | 3 | Supported | — | Medium |
| F-03 | The cancellation of these opposing orbital moments naturally accounts … | 2 | Partially Supported | Minor | Medium |
| F-04 | Here we use scanning tunneling microscopy and spectroscopy to visualiz… | 3 | Partially Supported | Major | Medium |
| F-05 | These results establish a new paradigm of electron crystallization in … | 3 | Partially Supported | Major | High |
| F-06 | Direct real-space observation of these unconventional crystalline stat… | 1 | Supported | — | Low |
| F-07 | Strongly interacting electrons can spontaneously break spatial symmetr… | 1 | Supported | — | High |
| F-08 | Recent theoretical and experimental studies of topological flat bands … | 1 | Supported | — | Medium |
| F-09 | The coexistence with itinerant carriers provides a natural explanation… | 2 | Supported | — | Medium |

Counts: 33 Supported, 16 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate. Severities: 6 Major, 10 Minor, 1 Cosmetic.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Deng et al., arXiv:2508.15909 (paper's ref. 10) | full text | confirmed |
| C-002 | Morissette et al., arXiv:2503.09954 (ref. 59) | full text | corrected |
| C-003 | Dong et al., PRL 133, 206503 / arXiv:2311.05568 (ref. 1) | full text (arXiv version) | confirmed |
| C-004 | Dong et al., arXiv:2604.00114 (ref. 7) | full text | confirmed |
| C-005 | Han et al., arXiv:2604.00113 (ref. 8) | full text | confirmed |
| C-006 | Abouelkomsan et al., arXiv:2608.00167 (ref. 9) | full text | confirmed |
| C-007 | Qin et al., arXiv:2504.05129 (ref. 36) | abstract | confirmed |
| C-008 | Ge et al., arXiv:2607.17027 (uncited) | abstract | confirmed |
| C-009 | Xiao, Chang, Niu, Rev. Mod. Phys. 82, 1959 (2010) | abstract | confirmed |
| C-010 | Rozen et al., Nature 592, 214 (2021) | abstract | confirmed |
| C-011 | Grüner, Rev. Mod. Phys. 60, 1129 (1988) | abstract | corrected |
| C-012 | Fischer et al., Rev. Mod. Phys. 79, 353 (2007) | abstract | corrected |

## Appendix C: Limits of this review

- One device and one preprint version (v1); no raw data; no supplementary file beyond the Extended Data in the PDF.
- Values read off plots carry reading uncertainties stated where used (typically ±5–15 %).
- Refs. 2–6, 11–35, 36–58 (other than those in Appendix B) and 60–61 were not opened. The benchmark works C-007 to C-012 were read at abstract level only (the APS publisher pages were blocked, so the abstracts of C-009, C-011 and C-012 were read from the open record).
- Novelty (F-06) rests on a limited arXiv title search.
- The reference-record lookup used identifiers that I supplied for journal papers; two (refs 31 and 56) did not resolve and were not further checked.
- Phase 7 was run by a separate agent (see 07_verification.md); the synthesis was corrected afterwards, and the changes are logged there.
