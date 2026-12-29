# Review of "Homogeneity of the mixed-state microwave surface impedance and vortex physics in REBCO coated conductors"

| | |
|---|---|
| Paper | arXiv:2612.18941v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the microwave surface impedance of three pieces of one commercial REBCO tape, stripped of its metal layers, at about 16 and 26 GHz, 74–85 K and up to 1.3 T, and extracts vortex parameters. The measurements and the main comparative result stand: the three pieces respond alike, the parameters can be reproduced from the plotted data, and the pinning constant near 77 K is several times that of earlier coated conductors. What needs narrowing is mostly what is built on top: uniformity of industrial tapes in general, microscopic properties "almost identical" to single crystals, a columnar-defect pinning mechanism, and extrapolation in frequency. The most important single point is that the broad statements, about industrial tapes in general and about crystal-like microscopic properties, rest on three pieces of one tape and essentially one derived quantity, η.

**In plain language.** A superconducting tape was tested with microwaves in a magnetic field. Three pieces behaved almost the same, and the tape holds magnetic vortices in place better than older tapes did. Some broader statements go further than the measurements. In particular, predictions at other frequencies have not been tested.

## 2. What the paper establishes

- Field and temperature sweeps are mutually consistent (A-02), and the field artefact fits an electron paramagnetic resonance (A-05).
- Three pieces of one tape give closely similar field-induced changes in surface impedance (B-01), with Tc near 90–91 K (B-05), so the layer removal is reproducible (B-03).
- Vortex parameters follow from the data (C-01, C-02). Re-inversions of values read from Fig. 5 gave η within about 25 %, kp within 20 % and χ close to the paper's.
- kp at 74–81 K exceeds the plotted literature values, by 3–4 times over earlier coated conductors at about 75 K (E-02, E-03).
- η is not lower than in the films and crystal plotted (D-04), the carrier density used is supported (D-07) and the cores are moderately clean (D-08).
- kp depends weakly on field (E-01), Eq. 11 describes kp(T) over 74–85 K (E-07), within the model, ignoring flux creep changes the low-frequency prediction by orders of magnitude (F-02), and creep has an important, temperature-dependent role where measured (F-03).

## 3. Main problems

No finding is Critical: no headline claim fails outright.

### 3.2 Major

#### I-1: Homogeneity is shown for three pieces of one tape (B-02)

Each measurement is an area average weighted toward a ring under the sapphire. Agreement of three such averages does not show uniformity within a piece or across industrial tapes. The narrower statement, that three pieces of this tape agree to about 10 % (ΔXs at 26.5 GHz less well), is established.

#### I-2: Microscopic conclusions from η alone (D-05, D-06)

What is compared with crystals is the viscosity, and τ and l derived from it with assumed inputs. η is compared across different materials, frequencies and analyses, with no APC-free tape from the same process. The established statement is that the core viscosity of these tapes is not lower than that of the plotted YBCO samples.

#### I-3: Pinning by oriented columnar defects is not identified (E-08)

kp(T) over t = 0.81–0.93 is fitted equally well by (1 − t²)^1.5 or (1 − t²)^2 as by Eq. 11 (fits made for this review, Tc free). The failure of weak-pinning forms does not single out columns. Field-angle dependence on these tapes would test the mechanism.

#### I-4: "Safe" extrapolation above 10 GHz is not tested on these tapes (F-05)

Only 16 and 26 GHz were measured, both used in the fit. The cited crossover to mean-field behaviour is in other films (abstract seen), and Powell et al. report losses at 8 and 16 GHz in YBCO films consistent with a glassy-state model (abstract only). A third frequency would settle it.

## 4. Minor and cosmetic points

- C-03: the check with all four curves is not shown. In a reconstruction the three-curve parameters over-predict ΔXs at 26.5 GHz by 8–17 % at 82.5 K; the paper says that curve is noisier. No conclusion changes under a four-curve fit, but η rises 25–55 %.
- A-04: the stated input errors (Q 2.2 %, fr 6 ppm), taken as independent, would give ΔXs uncertainties of 10–35 mΩ against bands of about ±0.3 mΩ; λ0 is not propagated. Their source could not be opened (unverified).
- F-04: that creep is the ultimate RF limit is a hedged model extrapolation below the measured band.
- D-12: "excellent agreement" of l with thermal Hall data is within a factor of about two, at different fields.
- D-10: the τ and mean-free-path values of the Fig. 8 inset imply Bc2 = 140(1 − t) T, not the WHH slope stated (140(1 − t)/0.693); if the text is right they are about 1.5 times too large.
- D-01: Fig. 6 labels η in kN s/cm²; the numbers are in about 10⁻⁷ N s/m².
- E-09: Eq. 12 should have χ^(−1/2), not χ^(−2); the plotted Up is right.
- E-06: the Bc expression lacks π; 1 − t^1.52 is the form of Bc2, not ξ.
- A-03: the frequency shift in Fig. 3 is plotted with the opposite sign to its definition and Eq. 8b.
- D-02: Eq. 10 lies 30–45 % above η at 82.5–85 K.
- D-03: sample #1 η is up to about 30 % above the others.
- D-09: the 2.3 T/K slope from Fig. 4 has no stated procedure.
- D-11: no values are shown for the Meissner-state τ comparison (cannot evaluate).
- E-04: the crystal values used for the 20-fold ratio are flagged by their source as imprecise above 70 K.
- E-05: kp uncertainty is not "within the markers" once λ0 is included.
- E-10: the site-filling picture for the field dependence is one untested explanation.
- F-01: in the model, Rs stays near 0.6 of copper at low frequency.
- F-06: retention after processing is not compared with the unprocessed tape.
- B-04: the microwaves do not probe the entire surface and volume.
- C-04: the 5 GHz crossover value could not be checked.
- Other: curve labels "Eq. 11/12" in Figs. 7 and 9 should be 10 and 11; "x = 011, 012" should read 021; the EPR model is Eq. 14, not 13; "He-gas" and "N2 gas" pressure.

## 6. References

[62] supports the carrier density and [59] the critical field. [70] and [71] support the mean-free-path comparison in order of magnitude; [70] does include YBCO data although its title concerns a Hg compound. [26] reports the crystal values with a limitation above 70 K that the paper does not repeat. [27] was measured at 48 GHz without creep. The values of [68] and [69] could not be read, nor the input uncertainties of [48]. Of the record checks made, none showed a retraction; [3], cited as background, has a published correction (record only, unverified).

## 7. Methods

Sound: the differential resonator measurement, the cross-check of field and temperature sweeps, the EPR removal as far as shown, and piece-to-piece replication. Gaps: the error model, the redundancy test not shown, no controls for APCs or layer removal, comparisons at unmatched conditions, an unvalidated extrapolation, several unit and formula errors, and no data statement.

## 8. What would settle the open questions

1. Pieces from distant positions and other batches, with and without APCs (I-1, I-2).
2. kp against field angle, or over a wider temperature range (I-3).
3. Rs at a third frequency, ideally 8 GHz or lower (I-4).
4. Measured against predicted ΔXs(26.5 GHz), and a stated error model with λ0, Tc, Bc2 (C-03, A-04).

No finding is Critical, so no smallest set for Critical findings applies.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: highly homogeneous Zs across samples | established |
| B-02: excellent spatial uniformity of industrial tapes | established in part |
| B-03: reproducible layer removal | established |
| C-01: vortex parameters extracted | established |
| D-04: η matches or exceeds films and crystals | established |
| D-05: core scattering robust against APCs | established in part |
| D-06: microscopic properties as in single crystals | established in part |
| E-02: superior pinning | established |
| F-03: critical role of thermal activation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field sweeps and hysteresis | 1 | Supported | none | Medium |
| A-02 | Temperature and field sweeps agree | 1 | Supported | none | High |
| A-03 | Sign of the plotted frequency shift | 1 | Contradicted | Cosmetic | Medium |
| A-04 | Uncertainty procedure | 2 | Partially Supported | Minor | Medium |
| A-05 | Identification of the field-dependent artefact | 1 | Supported | none | Medium |
| B-01 | Three samples give the same ΔZs | 2 | Supported | none | Medium |
| B-02 | Spatial uniformity of industrial tapes | 2 | Partially Supported | Major | High |
| B-03 | Layer removal is reproducible | 2 | Supported | none | Medium |
| B-04 | What the microwaves probe | 1 | Partially Supported | Minor | Medium |
| B-05 | Zero-field transition | 1 | Supported | none | High |
| B-06 | Insensitivity to film thickness | 1 | Supported | none | Medium |
| C-01 | Parameters are extracted | 2 | Supported | none | Medium |
| C-02 | Three observables give a unique solution | 1 | Supported | none | Medium |
| C-03 | Check against the fourth curve | 2 | Unsupported | Minor | Medium |
| C-04 | Glassy crossover in films | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Units of Fig. 6 | 1 | Partially Supported | Minor | High |
| D-02 | Fit of η(T) | 1 | Partially Supported | Minor | Medium |
| D-03 | Same η in all tapes | 1 | Partially Supported | Minor | Medium |
| D-04 | η matches or exceeds films and crystals | 2 | Supported | none | Medium |
| D-05 | APCs leave core scattering unaffected | 2 | Partially Supported | Major | Medium |
| D-06 | Microscopic properties as in single crystals | 2 | Partially Supported | Major | Medium |
| D-07 | Carrier density | 1 | Supported | none | Medium |
| D-08 | Moderately clean cores | 2 | Supported | none | Medium |
| D-09 | Bc2 slope from Fig. 4 | 1 | Unsupported | Minor | Medium |
| D-10 | Bc2(T) used for τ | 2 | Contradicted | Minor | Medium |
| D-11 | Agreement with Meissner-state τ | 2 | Cannot Evaluate | Minor | Low |
| D-12 | Agreement with thermal Hall mean free path | 2 | Partially Supported | Minor | Medium |
| E-01 | Field dependence of kp | 1 | Supported | none | High |
| E-02 | Superior pinning | 2 | Supported | none | Medium |
| E-03 | Factor over previous-generation tapes | 1 | Supported | none | Medium |
| E-04 | Twenty times the crystal kp at the same η | 2 | Partially Supported | Minor | Medium |
| E-05 | Uncertainty of kp | 1 | Unsupported | Minor | Medium |
| E-06 | Core-pinning scale | 1 | Partially Supported | Minor | Medium |
| E-07 | Eq. 11 fits kp(T) | 1 | Supported | none | Medium |
| E-08 | Columnar defects anchor the cores | 2 | Unsupported | Major | Medium |
| E-09 | Creep-factor definition of Up | 1 | Contradicted | Minor | High |
| E-10 | Field dependence of creep | 2 | Partially Supported | Minor | Medium |
| F-01 | Rs relative to copper | 2 | Partially Supported | Minor | Medium |
| F-02 | Neglecting creep misleads | 2 | Supported | none | Medium |
| F-03 | Critical role of thermal activation | 2 | Supported | none | Medium |
| F-04 | Creep as the ultimate limit | 3 | Unsupported | Minor | Medium |
| F-05 | Safe extrapolation above 10 GHz | 2 | Partially Supported | Major | Medium |
| F-06 | Potential retained after processing | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Pompeo and E. Silva, Reliable determination of vortex parameters from measurements of the microwave complex resistivity, Phys. Rev. B 78, 094503 (2008) | full_text | confirmed |
| C-002 | R. Nicholls et al., Doping dependence of the low-temperature planar carrier density in overdoped YBa2Cu3O7−δ, Phys. Rev. B 112, 064511 (2025) | full_text | confirmed |
| C-003 | Y. Zhang et al., Giant enhancement of the thermal Hall conductivity in the superconductor YBa2Cu3O7, Phys. Rev. Lett. 86, 890 (2001) | full_text | confirmed |
| C-004 | M. Altangerel et al., Thermal Hall conductivity in the strongest cuprate superconductor, Phys. Rev. B 112, 014522 (2025) | full_text | confirmed |
| C-005 | Y. Tsuchiya et al., Electronic state of vortices in YBa2Cu3Oy investigated by complex surface impedance measurements, Phys. Rev. B 63, 184517 (2001) | full_text | confirmed |
| C-006 | N. Pompeo et al., Vortex pinning and flux flow microwave studies of coated conductors, IEEE Trans. Appl. Supercond. 29 (2019) | full_text | confirmed |
| C-007 | J. R. Powell et al., Field, temperature, and frequency dependence of the surface impedance of YBa2Cu3O7 thin films, Phys. Rev. B 57, 5474 (1998) | abstract | confirmed |
| C-008 | D. H. Wu, J. C. Booth and S. M. Anlage, Frequency and field variation of vortex dynamics in YBa2Cu3O7−δ, Phys. Rev. Lett. 75, 525 (1995) | abstract | confirmed |
| C-009 | G. Grissonnanche et al., Direct measurement of the upper critical field in cuprate superconductors, Nat. Commun. 5, 3280 (2014) | full_text | confirmed |
| C-010 | D. A. Bonn et al., Microwave determination of the quasiparticle scattering time in YBa2Cu3O6.95, Phys. Rev. B 47, 11314 (1993) | abstract | confirmed |
| C-011 | D. A. Bonn et al., Evidence for rapid suppression of quasiparticle scattering below Tc in YBa2Cu3O7−δ, Phys. Rev. Lett. 68, 2390 (1992) | abstract | confirmed |
| C-012 | G. Ghigo et al., Combined microwave analysis of vortex pinning and HAADF-STEM structural characterization of YBCO films with columnar defects, Superconductivity 100265 (2026) | abstract | unverified |
| C-013 | S. Badoux et al., Change of carrier density at the pseudogap critical point of a cuprate superconductor, Nature 531, 210 (2016) | full_text | confirmed |
| C-014 | K. Torokhtii et al., Estimation of microwave resonant measurements uncertainty from uncalibrated data, Acta IMEKO 9, 47 (2020) | abstract | unverified |
| C-015 | Publisher correction to reference [3] (FCC feasibility study, Vol. 2), Eur. Phys. J. Spec. Top., doi:10.1140/epjs/s11734-026-02231-z | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code; numbers marked "read" come from figures, with reading errors of a few per cent.
- The full texts of [33] and [48] are openly available but their hosts were not reachable from the review environment.
- The re-inversion assumes Tc = 91 K, Bc2(T) = 140 T·(1 − T/Tc) and Eq. 4; the paper does not state which values its fit used.
- The full text of [48], [20], [21], [68], [69] and [33] was not read; several preprint versions were read in place of the published ones.
- Books, theses and web references were not checked; record lookups for [45] and [75] failed.
- Core-card benchmark sources are not relied on by any finding and are not listed.
