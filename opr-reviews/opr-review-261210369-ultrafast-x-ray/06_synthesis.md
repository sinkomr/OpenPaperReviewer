# Review of "Ultrafast X-ray tracking of terahertz-driven phonon-polaritons"

| | |
|---|---|
| Paper | arXiv:2612.10369, v1 (7 Dec 2026), with Supplementary Information in the same PDF |
| Notices on the paper | none found (arXiv abstract page, checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives bulk LiNbO3 with strong THz pulses and records (0012) X-ray diffraction with 10-fs XFEL pulses, plus optical transmission and SHG. It shows clearly that the diffraction, the transmission and the SH intensity all respond linearly and in step with the THz field. The time-resolved diffraction has sub-cycle resolution, and the response reverses with field polarity. The paper's quantitative interpretation does not hold up as written. The ~10× "enhanced" electro-optic coefficient comes from converting a 3% transmission change into a 4% refractive-index change through Fresnel losses alone. That conversion is untested, its sign is wrong, and it needs an index change about 14 times what the Pockels effect gives (D-02 to D-05). The effective d33 and electrostriction coefficients are normalized to the free-space THz field rather than the much smaller field inside the crystal (B-04, E-06). The "1.7 THz phonon-polariton" sits at the peak of the pump spectrum, and the low-frequency "A1 branches" behind its assignment contradict the measurement the paper cites for them (C-07, C-09, C-10). The single most important reason the EO headline fails: the mechanism linking ΔT to Δn is assumed, not measured.

**In plain language.** The authors hit a common crystal with very short bursts of terahertz light and watched its atoms with X-ray flashes lasting a hundred-thousandth of a billionth of a second. They see the crystal respond in step with the light's electric field, and that observation is solid. They then convert their signals into textbook material coefficients and conclude that the crystal responds unusually strongly, or unusually weakly, compared with its static behaviour. Those conversions rest on unchecked assumptions about the field inside the crystal and about what the optical signal measures, so the "unusual" values are not yet established.

## 2. What the paper establishes

- **A working sub-cycle THz-pump / XFEL-probe measurement on bulk LiNbO3** (A-02, A-03, A-05): 10-fs pulses with shot-by-shot timing correction to ~20 fs; Fig. 3a resolves changes within half of a 1.7 THz cycle. The reciprocal-space mapping is described in enough detail to reimplement (Methods pp. 16–18).
- **A field-odd shift of the (0012) rocking curve** (B-01, B-02): ±5 × 10⁻⁴° for ±0.14 MV/cm, with a matching derivative-shaped I_Odd (Fig. 2c), a transverse displacement equivalent to a 0.0016° tilt (B-07), and a field-even intensity increase and narrowing (B-08). The arithmetic from Δφ0 to Δc/c (1.4 × 10⁻⁵) and to 1 pm/V per incident field recomputes.
- **Field-following diffraction dynamics with a residual 1.7 THz component** (C-01, C-03, C-04, C-07): ΔI/I0 tracks E(t) and E²(t), and after subtraction a ~2-ps component at the pump's peak frequency remains. The (0012) reflection is A1-selective (C-08). The polariton wavevector is far below the Bragg width (C-12).
- **Optical and SHG responses linear in field** (D-01, E-01, E-02, E-03): ΔT/T at 800 and 400 nm and ΔI_SH/I0 follow E(t), scale linearly, reverse with polarity, and the SHG angle dependence follows 3m symmetry (Fig. S7); the SH signal is shown to be second order (Fig. S6).
- **Citations to prior work are accurate** where checked (A-06, A-07, C-15, C-16, E-09).

## 3. Main problems

### 3.1 Critical

**Electro-optic enhancement rests on an untested ΔT → Δn conversion (D-02, D-03, D-04, D-05, D-07).** Suppl. Note 6 attributes the whole transmission change to Fresnel losses at the faces, so −3% becomes |Δn/n| ≈ 4% (Δn ≈ 0.09). The static Pockels effect (r33 ≈ 30 pm/V, the paper's Fig. S5b) gives Δn ≈ 6 × 10⁻³ at 0.4 MV/cm, i.e. ΔT/T ≈ 0.2%. The ">10×" enhancement is just this factor of 14, re-labelled as an EO coefficient. Several checks fail or are missing. The formula's sign gives +4.05%, not the −4.05% printed. The r33 values reproduce from the stated fields only to within ~15% (428 and 537 pm/V vs 374 and 483). Walk-off between the THz pulse and the probe over 0.5 mm (~3–4 ps; [C-005]) should smear a bulk effect, yet the signal follows E(t). No phase-sensitive measurement or control for beam deflection, spectral shift or polarization effects is shown. The polariton mechanism offered (D-07) places a resonance at 1.7 THz. The A1 spectrum the paper cites has its lowest TO mode at 7.6 THz and no anticrossing below it [C-007]. The lattice part of r33 is dominated by that mode [C-003], which predicts only ~5% dispersion at 1.7 THz. *Resolve by:* a phase-resolved (interferometric or balanced-polarimetric) EO measurement on the same crystal and field, as in [30] (C-008), with the internal field stated.

### 3.2 Major

- **Strain interpretation of the sub-ps Bragg shift (B-03, C-14).** The shift is shown. Reading it as a change of lattice spacing on sub-ps timescales conflicts with acoustic propagation. A homogeneous THz stress gives strain only on the thickness/sound-velocity timescale, as [14] itself shows [C-010], and sound travels ~2 nm in 0.3 ps in LiNbO3 (from [C-006]). The rocking-curve delay and the probed depth are not stated. Structure-factor or refraction effects of the field-driven ionic displacement are not considered.
- **Field normalization of d33 and Q33 (B-04, B-05, E-04, E-06, E-07).** All coefficients use the free-space field. In the z-cut XRD geometry the internal c-axis field is at most ~0.06–0.10 of the incident field, so d33 per internal field could be ~10–17 pm/V, within or above the static 6–16 pm/V. The "eightfold" Q33 departure reduces algebraically to the d33 ratio times 1.1/1.5. With internal fields for the two geometries it shrinks to a factor of about 1.5–2.5. Static d33 itself spans 6–16 pm/V. The ΔP3/P_S ≈ ΔP_NL/P0 step is assumed (E-05).
- **Nature of the 1.7 THz oscillation (C-02, C-09, C-10).** The residual is at the pump's spectral peak (C-07). It comes from subtracting a model built on the free-space waveform, which itself rings for 8 ps. The dispersion near 1.7 THz is model, not measurement: the reflectivity starts near 5 THz, and four oscillators at 1.3–4.1 THz were inserted from ISRS work. Those oscillators are contradicted by [40] [C-007] (C-09, Contradicted). The defensible reading: the THz field inside LiNbO3 is the lower-branch A1 polariton [C-009], and X-rays see its lattice part. A 1.7 THz resonance with an intrinsic 1.6-ps decay is not shown.
- **Conclusions (F-01, F-02).** The "quantitative link" consists of the three coefficients above, none established as a material coefficient and none with an uncertainty.
- **Downstream interpretations (D-06, E-07, E-08)** are Unsupported because they depend on the above.

## 4. Minor and cosmetic points

- B-01: "linear" shift rests on three field points (−, 0, +).
- B-06: oddness, not linearity, is shown.
- B-09: satellite peaks attributed to periodic domain gratings without evidence that the commercial crystal is periodically poled; [36] studied engineered PDI crystals (C-015).
- C-05: polarity reversal is a calculated curve, not a fit; initial deviations acknowledged.
- C-11: "0.6 mÅ … (purple line in Fig. 2a)": Fig. 2a has no purple line, and the conversion is not given. The value equals the rocking-curve strain scaled to 0.42 MV/cm.
- C-13: "no delayed expansion" is shown only to 8 ps at one angle.
- E-04: agreement of SHG with the linear dielectric response holds only with the incident field.
- F-03: the introduction says the electrostriction coefficient "substantially exceed[s]" its static value; the paper's result is eight times smaller (Contradicted by p. 13).
- Δφ0 printed without unit; Suppl. Note 1's ratio "∆Qy/Q ≈ 5.276 × 10−4" is garbled; Suppl. Note 1 refers to the Qx–Qy map as Fig. 2e (it is 2f); Fig. S1 caption panel letters (d–f) differ from the Note (b–d); "teraherz" in the abstract; "comparative" for "comparable" (p. 9).
- Table S1 model static limit (18.5) vs ε33 = 30 used in Suppl. Notes 9–10.
- Suppl. Note 5 ignores refraction of the THz beam into the crystal (internal angle ~10–12°, not 58.6°); the conclusion of C-12 is unchanged.
- No uncertainty on any quantity; no error bars; one crystal per cut; no data-availability statement; supplementary URL blank.
- The φ0 = 31.37° Bragg angle at 10 keV implies c ≈ 14.3 Å; the reviewer recalls c ≈ 13.86 Å for LiNbO3 (unverified), which would suggest an angle offset or a different photon energy (Methods Topic 2).

## 6. References

Deep-dives (`04_references/`): [38] Yamada (d33 = 16.2 pm/V, ε33 = 28.6) and [44] Wemple (P_S = 0.71 C/m²) support the numbers taken from them. [30] Dastrup, [14] Chen, [42] Gollwitzer and [45] Hoang support the sentences they are cited for. [43] Kaminow & Johnston supports a lattice contribution to r33 in part: it places it in the lowest A1 mode, not at 1.7 THz. [40] Kojima contradicts the use made of it for A1 branches below 5 THz. [41] Cavalleri supports in part: X-ray detection of THz polaritons in LiTaO3 is in the abstract, the 1.5 THz value was not checked. [37] Warner could not be checked for the 6 pm/V value (abstract only). [14] carries a published Comment on its intensity modelling (C-012), not on the point the paper cites. Most deep-dives reached only abstracts. APS, AIP and IOP pages were blocked, and the verdicts that rest on [40] and [43] are therefore Medium confidence.

## 7. Methods

Sound: XFEL timing and synchronization; reciprocal-space mapping procedure; polarity-reversal controls in XRD and transmission; SHG signal origin (power law, symmetry). Gaps: THz field inside the sample (Topic 1); rocking-curve delay, probed depth, I0 normalization (Topic 2); delay-trace subtraction and fitting without uncertainties (Topic 3); dielectric function below 5 THz modelled with oscillators inconsistent with [40] (Topic 4); transmission used as an EO measurement (Topic 5); ΔI_SH → ΔP3 conversion (Topic 6); no uncertainties or replication (Topic 7); inconsistent normalizations across samples (Topic 8); no data availability (Topic 9).

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** Phase-resolved EO measurement (interferometric or polarization with balanced detection) at 800 nm on the x-cut crystal at the same THz fields, plus controls for beam deflection and spectral shift. If it gives r33 ≈ 30 pm/V, the transmission signal is not electro-optic.
2. Internal THz field for both geometries from the measured waveform, the THz dielectric tensor and the incidence angle; d33, r33 and Q33 recomputed with propagated uncertainties.
3. Rocking curves at several delays (sub-ps to ~100 ps), with the probed depth, to test whether the Bragg shift follows E(t) or grows on the acoustic timescale; a structure-factor calculation for the A1 displacement.
4. The delay scan repeated with a THz spectrum peaked elsewhere, or with narrowband pulses, to show whether the 1.7 THz oscillation is intrinsic or driven; a fit using the internal field with a response function.
5. THz-TDS of the crystal along c below 5 THz, replacing the inserted oscillators, and the dispersion recomputed.
6. Separation of electronic and ionic contributions to the SH modulation, and a check of phase-mismatch effects.
7. Uncertainties and replication for all quantities; deposit of the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: subcycle THz-driven structural dynamics by 10-fs XFEL diffraction | established |
| B-03: transient lattice deformation (strain ~10⁻⁵) along the polar axis | established in part |
| B-04: effective converse piezoelectric coefficient ≈ 1 pm/V | established in part |
| C-02: coherent oscillation at 1.7 THz with 1.6-ps decay | established in part |
| C-10: oscillation is a coherently driven A1 phonon-polariton | established in part |
| D-05: effective EO coefficients exceed static values by >10× | not established |
| D-07: substantial contribution of the THz-driven phonon-polariton to the EO response | not established |
| E-06: effective Q33 eight times below static, marked departure | established in part |
| F-01: quantitative link between microscopic lattice dynamics and macroscopic responses | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Commercial crystals, room temperature | 1 | Supported | none | High |
| A-02 | Subcycle XRD with 10-fs XFEL pulses | 2 | Supported | none | High |
| A-03 | Timing uncertainty ≈ 20 fs | 1 | Supported | none | Medium |
| A-04 | THz spectrum peak 1.7 THz, to ~4 THz | 1 | Supported | none | High |
| A-05 | THz spot ≫ X-ray spot | 1 | Supported | none | High |
| A-06 | Polaritons enhance THz χ(2) [34] | 1 | Supported | none | High |
| A-07 | THz drives polaritons directly [30] | 1 | Supported | none | High |
| B-01 | Opposite, "linear" peak shifts | 1 | Partially Supported | Minor | High |
| B-02 | Δφ0 = 5 × 10⁻⁴ derivative model | 1 | Supported | none | Medium |
| B-03 | c-axis strain ~10⁻⁵ | 2 | Partially Supported | Major | Medium |
| B-04 | Effective d33 ≈ 1 pm/V | 2 | Partially Supported | Major | Medium |
| B-05 | d33 smaller than static 6, 16 pm/V | 2 | Unsupported | Major | Medium |
| B-06 | Linear dependence consistent with converse piezo | 1 | Partially Supported | Minor | Medium |
| B-07 | Lattice tilt ≈ 0.0016° | 2 | Supported | none | Medium |
| B-08 | Field-even intensity increase, narrowing | 2 | Supported | none | Medium |
| B-09 | Satellites from PDI gratings | 1 | Unsupported | Minor | Medium |
| C-01 | Initial response follows E; E² term needed | 1 | Supported | none | Medium |
| C-02 | Residual 1.7 THz, τ = 1.6 ps | 2 | Partially Supported | Major | Medium |
| C-03 | FFT peaks at 1.7 THz | 1 | Supported | none | High |
| C-04 | Eq. (1) reproduces overall evolution | 1 | Supported | none | Medium |
| C-05 | Polarity reversal reproduced | 2 | Partially Supported | Minor | Medium |
| C-06 | Field-odd consistent with direct coupling | 2 | Supported | none | Medium |
| C-07 | Frequency = pump spectral peak | 1 | Supported | none | High |
| C-08 | (0012) A1-selective | 1 | Supported | none | High |
| C-09 | Dispersion and A1 branches (Fig. 3d) | 2 | Contradicted | Major | Medium |
| C-10 | Attribution to driven A1 polariton | 2 | Partially Supported | Major | Medium |
| C-11 | Amplitude 0.6 mÅ | 2 | Unsupported | Minor | Medium |
| C-12 | k_PP below Bragg width | 1 | Supported | none | Medium |
| C-13 | No delayed expansion | 1 | Partially Supported | Minor | Medium |
| C-14 | Subcycle lattice deformation via polaritons | 2 | Partially Supported | Major | Medium |
| C-15 | BaTiO3 film dynamics [14] | 1 | Supported | none | High |
| C-16 | LaAlO3 film expansion [42] | 1 | Supported | none | High |
| D-01 | ΔT/T follows E, linear, reverses | 1 | Supported | none | High |
| D-02 | ΔT/T → Δn/n ≈ −4% | 3 | Unsupported | Critical | Medium |
| D-03 | ΔT/T attributed to Δn | 2 | Unsupported | Critical | Medium |
| D-04 | r33 ≈ 374, 483 pm/V | 3 | Unsupported | Critical | Medium |
| D-05 | r33 > 10× static | 3 | Unsupported | Critical | Medium |
| D-06 | Contribution beyond nonresonant EO | 3 | Unsupported | Major | Medium |
| D-07 | Polariton resonance contributes to EO | 3 | Unsupported | Critical | Medium |
| E-01 | ΔI_SH follows E, −3%, linear | 1 | Supported | none | High |
| E-02 | SHG θ dependence fits 3m | 1 | Supported | none | Medium |
| E-03 | ΔP_NL/P0 ≈ −1.5% | 1 | Supported | none | Medium |
| E-04 | SHG consistent with linear dielectric response | 1 | Partially Supported | Minor | Medium |
| E-05 | ΔP3/P_S ≈ ΔP_NL/P0 | 2 | Unsupported | Major | Medium |
| E-06 | Q33 eight times below static | 2 | Partially Supported | Major | Medium |
| E-07 | Coupling not described by static counterpart | 2 | Unsupported | Major | Medium |
| E-08 | Polariton modifies electrostriction | 2 | Unsupported | Major | Medium |
| E-09 | BaTiO3 decoupling [45] | 1 | Supported | none | High |
| F-01 | Quantitative link established | 2 | Partially Supported | Major | Medium |
| F-02 | Importance of polariton dynamics | 2 | Unsupported | Major | Medium |
| F-03 | Intro: both coefficients exceed static | 1 | Contradicted | Minor | High |

Totals: 24 Supported, 12 Partially Supported, 13 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Warner, Onoe, Coquin, JASA 42, 1223 (1967) [37] | abstract | unverified |
| C-002 | Wemple, DiDomenico, Camlibel, APL 12, 209 (1968) [44] | abstract | confirmed |
| C-003 | Kaminow, Johnston, Phys. Rev. 160, 519 (1967) [43] | abstract | confirmed |
| C-004 | Barker, Loudon, Phys. Rev. 158, 433 (1967) [39] | abstract | confirmed |
| C-005 | Lu et al., Nat. Commun. 12, 3183 (2021) [34] | full text | confirmed |
| C-006 | Yamada, Niizeki, Toyoda, JJAP 6, 151 (1967) [38] | abstract | confirmed |
| C-007 | Kojima et al., JJAP 55, 10TC02 (2016) [40] | abstract | confirmed |
| C-008 | Dastrup, Hall, Johnson, APL 110, 162901 (2017) [30] | full text | confirmed |
| C-009 | Cavalleri et al., Nature 442, 664 (2006) [41] | abstract | confirmed |
| C-010 | Chen et al., PRB 94, 180104(R) (2016) [14] | full text | confirmed |
| C-011 | Gollwitzer et al., PRL 135, 116906 (2025) [42] | full text | confirmed |
| C-012 | Durbin, Comment on Chen et al., PRB 97, 226101 (2018) | abstract | confirmed |
| C-013 | Hoang et al., Nat. Commun. 16, 7966 (2025) [45] | full text | confirmed |
| C-014 | Yonekura, Jin, Takizawa, JJAP 47, 5503 (2008) [S13] | abstract | confirmed |
| C-015 | Lyford et al., Acta Cryst. A71, 255 (2015) [36] | abstract | confirmed |

## Appendix C: Limits of this review

- Full texts of APS (Phys. Rev., PRB), AIP (APL, JASA) and IOP (JJAP) papers could not be opened from this session (403); [37], [38], [39], [40], [43], [44], [S13] were read at abstract level only. Verdicts resting on [40] and [43] (C-09, C-10, D-05, D-07) are Medium confidence for that reason.
- [37]'s value of d33 = 6 pm/V was not verified (C-001 unverified); no verdict rests on it.
- The X-ray probing depth, the incidence geometry of the optical experiments, the delay of the rocking curves and the composition of the crystals are not stated in the paper; the review's estimates of the internal THz field and of the acoustic distance are reviewer calculations from the paper's own numbers and from [38].
- The reviewer's recollection that c ≈ 13.86 Å for LiNbO3 was not verified against a source and is used only as an open question.
- No raw data were available; values were read from figures.
- The run used a single agent; no sub-agents were available in this session, and Phase 7 was therefore not done in a fresh context.
