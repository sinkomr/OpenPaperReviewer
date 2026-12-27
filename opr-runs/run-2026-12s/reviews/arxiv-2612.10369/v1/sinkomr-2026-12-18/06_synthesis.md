# Review of "Ultrafast X-ray tracking of terahertz-driven phonon-polaritons"

| | |
|---|---|
| Paper | arXiv:2612.10369, version v1 (submitted 7 Dec 2026) |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2612.10369v1); no ancillary files listed |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: of the 15 outside sources the review uses, 7 were opened (C-001 to C-004, C-012, C-014, C-015; the last two at abstract level only), 7 were only identified from their bibliographic records (C-005 to C-011) and 1 could not be reached (C-013). No Critical verdict and no Contradicted verdict rests on an unverified source: the Critical finding (I-1) rests on the paper's own numbers and a calculation. Statements that rest on the unverified sources are marked in place.

## 1. Summary

The paper reports a terahertz-pump, hard-X-ray-diffraction-probe experiment on LiNbO3 at an XFEL, together with THz-pump optical-transmission and second-harmonic probes, and draws four conclusions: an effective converse piezoelectric coefficient of about 1 pm/V, a coherent 1.7 THz phonon-polariton oscillation with a 1.6-ps decay, effective electro-optic coefficients more than ten times the static ones, and an effective electrostriction coefficient eight times below the static value. What holds is the measurement itself: a field-odd c-axis shift of the (0012) Bragg peak of order 10⁻⁵ in strain, a time-resolved diffraction signal that follows the THz waveform, and clear THz-field-linear transmission and second-harmonic changes of a few percent. What does not hold is the quantitative conversion of those signals into coefficients. Every coefficient is referred to the free-space THz amplitude, although the z-cut X-ray crystal and the x-cut optical crystal see very different fields inside (the c-axis field in the z-cut geometry is about 4% of the free-space amplitude, by the paper's own permittivity), and the eightfold "departure" of the electrostriction coefficient is about the size of that geometry difference. The 1.7 THz oscillation is at the maximum of the driving spectrum, in a drive that itself rings at that frequency, and nothing separates a lattice resonance from the drive. The single most important reason: the paper's central quantitative claims compare responses measured in different crystals and geometries at the same nominal free-space field.

**In plain language.** The authors hit a lithium niobate crystal with very short, strong radio-like (terahertz) pulses and watched, with X-rays and with light, how the crystal responds. The responses are real and sizeable. But to turn them into numbers that say "this crystal behaves differently under terahertz pulses than under a steady electric field", you have to know the field acting inside the crystal, which depends on how the crystal was cut and oriented. The paper uses the field outside the crystal for everything, and when that is corrected the claimed differences largely disappear or become unclear. The reported oscillation may be a ringing in the pulse itself and not a vibration of the crystal.

## 2. What the paper establishes

- **A THz-driven, field-odd c-axis lattice response in z-cut LiNbO3** (B-01, B-03, B-04): a peak shift of about 5 × 10⁻⁴° at a free-space amplitude of 0.14 MV/cm, a strain of order 10⁻⁵ whose size is consistent between the rocking curve and the reciprocal-space map, accompanied by a transverse response (B-07, size not established) and a field-even response (B-08).
- **A prompt, time-resolved diffraction response** that follows the THz waveform with sub-picosecond resolution (A-01, A-02, C-01).
- **Clear, reversible, field-linear changes of transmission at 800 and 400 nm and of SH intensity in x-cut LiNbO3** (D-01, D-02, E-01), several times larger than the paper's own Pockels formula gives with the static r33.
- **Symmetry and geometry arguments** that are standard and correct: (0012) is first-order sensitive to c-axis A1 distortions (C-09); the polariton wavevector is much smaller than the Bragg peak width (C-06); the THz spot is much larger than the X-ray spot (A-03).
- **A complete and transparent supplementary derivation trail**: each conversion step and constant is written out, which is what made the recomputations here possible (B-03, D-03, E-05, E-06 reproduce).

## 3. Main problems

### 3.1 Critical

#### I-1: Coefficients referred to the free-space field, and combined across two crystal geometries (B-05, B-06, E-04, F-01)

The effective piezoelectric coefficient (B-05), its comparison with static values (B-06), the effective electrostriction coefficient (E-04) and the "quantitative link" built from them (F-01) all use E_THz, the free-space waveform measured at the sample position, as the field.
- *z-cut (X-ray) geometry.* The THz is p-polarized at 58.6° from the normal, which is the c axis (Fig. 1b; Supp. Note 5). The normal component of D is continuous, so for ε33 ≈ 30 (the paper's own value, Supp. Note 9) the c-axis field inside is |E_z|/E ≈ 0.042–0.046 (calculation; ε33 = 28.6–30, in-plane ε 28.6–43, lossless plane wave). The 1 pm/V per free-space field is then ≈ 23 pm/V per internal c-axis field, above the static 6–16 pm/V instead of below them (the in-plane internal component, ≈ 0.25 of the free-space amplitude, is not treated by the paper either).
- *x-cut (SHG) geometry.* E ∥ c is tangential, so the internal field is t = 2/(1 + n) ≈ 0.31 of the free-space amplitude.
- *Q33.* Q33 = (Δc/c)/(2 P_S ΔP3) takes Δc/c from the first geometry and ΔP3 from the second at the same nominal amplitude. Referring each to its own internal field multiplies Q33 by t/ζ = 6.8–7.4, giving 1.4–1.5 × 10⁻² m⁴/C², 85–90% of the paper's static 1.65 × 10⁻² (67–73% if the SH point is taken at ≈ 0.24 MV/cm, where Fig. 4h,i draw it, instead of the quoted 0.3 MV/cm); the claimed eightfold departure (ratio 8.1) is mostly the geometry factor. Against the larger static d33 of 16 pm/V a factor 3–4 would remain, so a smaller departure is neither shown nor excluded.
- The polarization input is itself confounded (I-2), and the static comparator is uncertain by 2.7× on the paper's own two d33 values (E-06).
- Further, Δφ0, the rocking-curve peak shift behind d33, contains any tilt of the lattice about the scan axis, and the paper's own tilt estimate exceeds Δφ0 by a factor 3, with the transverse displacement taken from lobe separation (B-05, B-07).

What would resolve it: the internal field from the interface equations (or a reference crystal in the same geometry), the Qz displacement alone with uncertainties at several fields, and both responses measured in one crystal.

### 3.2 Major

#### I-2: The SH modulation is not separated from linear-optical changes (E-02, E-03)

The −3.0% SH change has the sign, a similar shape (Fig. 4e vs 4h) and the size that the paper's own linear transmission changes at 800 and 400 nm give through the Fresnel interfaces alone (≈ −3.1% at the field where Fig. 4h,i draw the SH dip, ≈ 0.24 MV/cm, against −3.1% observed; ≈ −4.0% against −3.0% at the quoted 0.3 MV/cm; Supp. Note 6), and the fundamental's transmission changes by −2.3% at −0.3 MV/cm. For a 0.5-mm crystal with Δk L ≈ 1.2 × 10³ rad, the detected SH is not a bulk polarization measurement. The step to ΔP_NL/P0 = −1.5% and to ΔP3/P_S (E-03, a stated assumption, in a paper whose own list of materials with this effect includes non-polar ones) is therefore not established. What would resolve it: the linear transmission at ω and 2ω measured in the same shots, or a thin sample.

#### I-3: The 1.7 THz oscillation is not separated from the driving pulse (C-02, C-04)

The residual is what remains after subtracting a E(t) + b E²(t) with the free-space waveform (eight free parameters, no uncertainties). The 1.7 THz frequency is the maximum of the drive spectrum (Fig. 3c), and the measured drive itself rings with a ≈ 0.6-ps spacing for its first ≈ 3 ps and with weaker structure through the 8-ps window (Fig. 3a), so an imperfect subtraction leaves a narrow residual at that frequency as well (a narrow line does not separate the two); the transfer function from the free-space to the internal field is not frequency independent. At 1.7 THz the paper's own dielectric model (Table S1) has ε ≈ 28, with lattice resonances only at ≥ 5.6 THz, so the "phonon-polariton" there is mostly the THz wave in the crystal; there is no wavevector selection by the probe (C-06), unlike the optical case of [30] (C-001). No variation of the drive spectrum, field-strength dependence, crystal thickness or orientation is shown. What does hold: a residual component at the drive's peak frequency and A1-compatible symmetry (C-09, C-03). What would resolve it: shifting the drive spectrum, and amplitude-versus-field data.

#### I-4: The transmission-derived "effective electro-optic coefficient" and the polariton explanation (D-05, D-07)

The 3% transmission change (D-01) is about 14 times the Pockels estimate by the paper's own formula (D-03), a real observation. Converting it to a bulk r33 ignores that, in 0.5 mm, the THz-to-probe walk-off is ≈ 5 ps (THz index ≈ 5.3, probe group index ≈ 2.3, from the paper's own numbers) against a 0.6-ps period, that the paper's dielectric model has a THz field decay length of ≈ 54 µm at 1.7 THz, and that the field in the crystal is ≈ 0.31 of the free-space amplitude; and no control or analyser-based measurement excludes beam steering, scattering or other effects. The polariton explanation (D-07; D-08 is its hedged restatement) has no calculation behind it: with the paper's own Table S1 the lattice-resonance factor at 1.7 THz is only 1.06–1.10, not ≈ 12; with the paper's fitted 1.7 THz resonance (1.6-ps decay) its formula gives ≈ 9–17 exactly on resonance but ≈ 1.1–3 averaged over the 1.5-THz-wide drive, and it presupposes the resonance (I-3). What would resolve it: an analyser-based measurement in a thinner or phase-matched sample with a reference crystal, and the enhancement computed from measured dielectric data.

## 4. Minor and cosmetic points

- B-02: the "linear" shift rests on three points, 0 and ±0.14 MV/cm.
- B-07: the 0.0016° tilt is derived from the separation of lobes in an odd difference map, which depends on peak width, not displacement; the lobes along Qz are ≈ 10 times farther apart than the stated longitudinal displacement.
- B-08: the field-even response rests on a hand-tuned curve through scattered data (Fig. S1a).
- B-03 and Methods: the paper's φ0 = 31.3724° with 10 keV implies c = 14.29 Å, against ≈ 13.87 Å (unverified, C-013); the delay of Fig. 2, how ± fields were made, and every uncertainty are missing (Q-1, Q-3).
- C-03: sign reversal is shown with early-time deviations and is not specific to a lattice mode.
- C-05: the measured spectrum (Fig. S3) starts at ≈ 5 THz; the 1.3–4.1 THz oscillators are borrowed polariton frequencies; k at 1.7 THz is 1.9 × 10³ cm⁻¹ by the paper's own table against 1.5 × 10³ cm⁻¹ quoted.
- C-07: the 0.6-mÅ conversion is not shown and cites "Fig. 2a" (Fig. 3a is meant).
- C-08: no delayed expansion in 8 ps is expected for a bulk crystal whatever the mechanism.
- D-03 and D-04: the quoted r33 values are 9–13% below what the stated inputs give; the field used is not stated.
- D-08: "may therefore contribute" is a hedge with no estimate; the paper's own fitted resonance would give the observed order of magnitude only on resonance, and its existence is the C-04 question.
- D-06, E-05, E-06, F-02: hedged or arithmetic points with caveats given in the blocks.
- F-04 (Cosmetic): [39], a 1967 study, is cited for 800-nm ISRS oscillations; the abstract's "teraherz" is misspelt; the supplementary-information address is blank; no data or code statement.

## 5. Concerns raised at intake

None. This was a standard review; the intake question was not asked because the run is automated.

## 6. References

Opened in full: [30] Dastrup et al. (supports what it is cited for; its observed 3.9 THz mode is set by the probe's wavevector selection, absent for the X-ray probe here), [14] Chen et al. (supports in part: it also reports a prompt response, and its delayed expansion is at thickness/sound-velocity, 15 ps for 90 nm), [34] Lu et al. (supports). Abstract only: [36] Lyford et al. (consistent), the erratum to [S10] (concerns the doped crystal only), [45] Hoang et al. (a photocarrier mechanism in BaTiO3, not the present one) and [42] Gollwitzer et al. (a LaAlO3 thin-film study). Could not be read (publisher pages refused): [37], [38], [43], [44], [S11], [S13] and [39]; the review relies on none of their content, and the values the paper takes from them (static d33 of 6 and 16 pm/V, P_S, static r33) are as given by the paper, unverified here. [39] is cited for a statement a 1967 record cannot carry (F-04). Records: 53 of 54 looked up match; [35]'s date differs by the online/print convention. Corrections exist on records [13] and [16] (not relied on); a published Comment on [14] was not read.

## 7. Methods

Sound: the XFEL platform, timing, spot sizes, reciprocal-space conversion, symmetry analysis of the SHG polarization dependence, and the transparency of the supplementary derivations. Gaps: the field referencing between crystals (Topic 2, I-1); the absence of uncertainties, delay and polarity protocol for Fig. 2 (Topics 1, 3, 9); a subtraction model that cannot separate a resonance from the drive (Topic 4, I-3); a dielectric model without data below ≈ 5 THz (Topic 5); transmission analysis that ignores propagation (Topic 6, I-4); SHG without the linear transmission divided out (Topic 7, I-2); and no data or code statement (Topic 10).

## 8. What would settle the open questions

Smallest set that would resolve the Critical finding (I-1) is marked ★.

1. ★ The internal THz field for each geometry from the interface equations with measured ε(ω) (or a reference crystal of known piezoelectric and polarization response in the same geometry), and all three coefficients re-evaluated with it.
2. ★ The Qz displacement of the Bragg peak from separate three-dimensional fits of I(+E) and I(−E), with uncertainties, at four or more field strengths and stated delays.
3. ★ The SH signal with the linear transmission at 800 and 400 nm recorded in the same shots and divided out, or measured in a thin crystal.
4. The 1.7 THz component versus THz spectrum, field strength and crystal thickness, with fits including uncertainties and the internal-field transfer function.
5. An analyser-based electro-optic measurement in thin or phase-matched samples with a reference crystal; the lattice enhancement factor evaluated from measured dielectric data below 5 THz.
6. Data and code deposit; fit uncertainties; correction of the reference and figure-number slips.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: a transient lattice deformation along the polar axis | established |
| B-05: effective converse piezoelectric coefficient of about 1 pm/V | established in part (a strain per free-space field; the coefficient is not) |
| C-02: a 1.7 THz oscillation with a 1.6-ps decay | established in part (a residual at the drive's maximum; lifetime and independence from the drive are not shown) |
| C-04: the oscillation is a coherently driven phonon-polariton | established in part |
| D-05: effective EO coefficients more than ten times the static ones | established in part (an anomalously large transmission change; the bulk coefficient is not) |
| D-07: a substantial polariton contribution to the EO response | established in part (a hedged hypothesis, not excluded, not supported by an estimate) |
| E-04: an effective electrostriction coefficient far below the static value | not established |
| F-01: a quantitative link between lattice dynamics and macroscopic responses | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 10-fs XFEL pulses and subcycle time resolution | 1 | Supported | none | Medium |
| A-02 | Arrival-time timing uncertainty | 1 | Supported | none | Medium |
| A-03 | Uniform THz excitation over the X-ray spot | 1 | Supported | none | High |
| A-04 | Weak satellite peaks near the Bragg peak | 1 | Supported | none | Medium |
| A-05 | Two crystals and cuts | 1 | Supported | none | High |
| B-01 | Field-odd shift of the Bragg peak | 2 | Supported | none | Medium |
| B-02 | Linear shift with field | 1 | Partially Supported | Minor | High |
| B-03 | Strain of order 10⁻⁵ | 2 | Supported | none | Medium |
| B-04 | A transient lattice deformation along the polar axis | 2 | Supported | none | Medium |
| B-05 | Effective converse piezoelectric coefficient of approximately 1 pm/V | 2 | Partially Supported | Major | Medium |
| B-06 | "Smaller than the reported static values" | 2 | Partially Supported | Major | Medium |
| B-07 | Transverse lattice tilt of about 0.0016° | 2 | Partially Supported | Minor | Medium |
| B-08 | Field-even response | 2 | Partially Supported | Minor | Low |
| C-01 | Prompt response followed by oscillations | 1 | Supported | none | Medium |
| C-02 | A 1.7 THz oscillation with 1.6-ps decay | 2 | Partially Supported | Major | Medium |
| C-03 | Polarity reversal and "direct coupling of a lattice mode" | 2 | Partially Supported | Minor | Medium |
| C-04 | The oscillation is a coherently driven phonon-polariton (A1) | 3 | Partially Supported | Major | Medium |
| C-05 | The polariton dispersion in Fig. 3d | 2 | Partially Supported | Minor | Medium |
| C-06 | Polariton wavevector is smaller than the Bragg peak width | 1 | Supported | none | Medium |
| C-07 | Amplitude of about 0.6 mÅ | 2 | Partially Supported | Minor | Low |
| C-08 | Contrast with thin-film dynamics | 2 | Partially Supported | Minor | Medium |
| C-09 | (0012) is first-order sensitive to A1 distortions | 1 | Supported | none | Medium |
| D-01 | ΔT/T0 follows E_THz(t) and is linear in the field | 1 | Supported | none | Medium |
| D-02 | Polarity reversal of ΔT/T0 | 1 | Supported | none | High |
| D-03 | Conversion to Δn/n0 of −4.05% and −4.34% | 1 | Partially Supported | Minor | Medium |
| D-04 | r33 ≈ 374 pm/V (800 nm) and 483 pm/V (400 nm) | 2 | Partially Supported | Minor | High |
| D-05 | Effective electro-optic coefficients more than an order of magnitude above static values | 3 | Partially Supported | Major | Medium |
| D-06 | An additional contribution beyond the conventional response | 2 | Partially Supported | Minor | Medium |
| D-07 | The phonon-polariton as the origin of the enhanced response | 3 | Partially Supported | Major | Medium |
| D-08 | Spectral overlap with the 1.7 THz resonance "may contribute" | 2 | Partially Supported | Minor | Medium |
| E-01 | SH intensity follows E_THz(t), −3% at −0.3 MV/cm, linear in field | 1 | Supported | none | Medium |
| E-02 | ΔP_NL/P0 ≈ −1.5% | 2 | Unsupported | Major | Medium |
| E-03 | ΔP3/P_S taken equal to ΔP_NL/P0 | 2 | Unsupported | Major | Medium |
| E-04 | Effective electrostriction coefficient and the "marked departure from static" | 3 | Unsupported | Critical | Medium |
| E-05 | SHG magnitude consistent with the linear dielectric response | 1 | Partially Supported | Minor | Medium |
| E-06 | Static Q33 of 1.65 × 10⁻² m⁴/C² | 1 | Partially Supported | Minor | Medium |
| F-01 | A quantitative link between microscopic lattice dynamics and macroscopic responses | 3 | Partially Supported | Major | Medium |
| F-02 | Direct resolution of coherent phonon-polariton dynamics | 2 | Partially Supported | Minor | Medium |
| F-03 | Phonon-polaritons enhance the second-order nonlinear susceptibility at THz frequencies [34] | 1 | Supported | none | High |
| F-04 | Oscillations at 1.3–4.1 THz detected by an 800-nm probe [39] | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [30] Dastrup et al., APL 110, 162901 (2017) | full_text | confirmed |
| C-002 | [14] Chen et al., PRB 94, 180104(R) (2016) | full_text | confirmed |
| C-003 | [34] Lu et al., Nat. Commun. 12, 3183 (2021) | full_text | confirmed |
| C-004 | [36] Lyford et al., Acta Cryst. A71, 255 (2015) | abstract | confirmed |
| C-005 | [39] Barker, Loudon, Phys. Rev. 158, 433 (1967) | metadata | unverified |
| C-006 | [37] Warner et al., JASA 42, 1223 (1967) | metadata | unverified |
| C-007 | [38] Yamada et al., JJAP 6, 151 (1967) | metadata | unverified |
| C-008 | [43] Kaminow, Johnston, Phys. Rev. 160, 519 (1967) | metadata | unverified |
| C-009 | [44] Wemple et al., APL 12, 209 (1968) | metadata | unverified |
| C-010 | [S11] De Toro et al., Opt. Commun. 154, 23 (1998) | metadata | unverified |
| C-011 | [S13] Yonekura et al., JJAP 47, 5503 (2008) | metadata | unverified |
| C-012 | Erratum to [S10], JOSA B 43, 2788 (2026) | abstract | confirmed |
| C-013 | LiNbO3 lattice constants, Acta Cryst. B (2017) (snippet only) | none | unverified |
| C-014 | [45] Hoang et al., Nat. Commun. 16, 7966 (2025) | abstract | confirmed |
| C-015 | [42] Gollwitzer et al., Phys. Rev. Lett. 135, 116906 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Seven references that supply numbers or the mechanism the paper relies on could not be read (publisher pages refused the request): [37], [38], [39], [43], [44], [S11], [S13]. The static d33, P_S and static r33 values are used as the paper states them, unverified.
- Reference [S12] (a conference abstract) and the supplementary references [S1]–[S9], [S14]–[S34] other than those listed in Appendix B were not looked up; the main-text reference list was checked by record only.
- The Phase 4 reading was limited to the references behind headline claims; the PDF of the published erratum to [S10] and the Comment on [14] were not read.
- The internal-field calculation (I-1) assumes a lossless uniaxial slab and plane-wave incidence, with the in-plane THz permittivity taken as a range (28.6–43) not given in the paper; absorption at 1.7 THz, which the paper's own table makes large, would change the factors. The calculation is a first-order check of the paper's referencing, not a replacement for it.
- The lattice constant of LiNbO3 (≈ 13.87 Å) used in Q-8 and C-07 rests on a source not opened (C-013).
- Values read from plots (Fig. 2b inset, 2d–f, 3a, 4, S1, S3, S4, S7) carry the reading uncertainties stated where used; raw data were not available.
- The review judged each claim from the paper's text, figures and supplementary notes only; no raw data, code or ancillary files exist.
