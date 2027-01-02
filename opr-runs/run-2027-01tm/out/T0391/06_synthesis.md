# Review of "Visible and Terahertz Nonlinear Responses in the Topological Noble Metal Dichalcogenide PdTe2"

| | |
|---|---|
| Paper | arXiv:2511.11493v3 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports optical second-harmonic generation (SHG) and four-wave mixing (FWM) from a PdTe2 crystal, a resonance of the SHG due to topological surface states, and second- and third-order responses under terahertz (THz) reflection. The optical detection of SHG and FWM and their polarization patterns hold. Three headline statements do not: the printed formula for the second-order susceptibility is about 1000 times larger than the method it cites gives; the measured spectrum shows no resonance; and most of the high-frequency excess over the mirror is not third-harmonic generation. The THz power series does indicate some nonlinearity, but less, and less securely, than claimed.

**In plain language.** Shining laser light on this crystal produces new colours, and that part is convincing. The stated strength of the effect appears to be much too large, and the claimed special resonance is not visible in the data. With terahertz light there are signs of a small nonlinear effect, but the larger differences from the reference mirror may come from how the two were measured.

## 2. What the paper establishes

- SHG at twice the pump energy with square-law power dependence (B-01), with a six-lobed azimuth pattern matching a three-fold surface (B-02), in line with an earlier heterodyne study of PdTe2.
- Bright defect or step regions with a two-fold pattern (A-02), on a crystal whose Raman and AFM data are consistent with 1T-PdTe2 (A-01).
- A FWM signal with the expected separate dependences on pump and probe power (C-01) and polarization (C-02); an order-of-magnitude effective χ(3) of 2×10^-21 m²/V² whose arithmetic reproduces (C-03, C-04).
- In the THz power series, a 0.1 THz bin that rises quadratically with power and bins near 2 THz that rise somewhat faster than linearly, while the 0.7 THz bin is linear (D-06, D-07). This is one series without errors or a mirror control.
- Sound elements of method: a quartz and fused-silica reference under the same objective, independent pump and probe series, power control after the THz emitter, and a purged-box measurement of the air path.

## 3. Main problems

### 3.1 Critical

#### I-1: The second-order susceptibility does not follow from the method cited (B-03, B-04)

Eq. B1 has the prefactor 2.8×10^-18 m²/V. The cited comparative formula [C-001], with the constants of [C-003], gives χ_q π NA² f/(4 n k0) = 2.86×10^-21 m²/V: the same digits, a factor of about 1000 apart. Heterodyne SHG on PdTe2 at the same pump energy gives an in-plane element of 0.037 nm²/V for an oxidized surface [C-002], about 120 times below the 4.5 nm²/V reported here. With the same quartz-referenced method, monolayer semiconductors give about 0.002–0.05 nm²/V [C-003]. The ranking against 2D materials (Table I) depends on this value. Table I's other checked entries agree with their sources, although the MoS2 entry omits a value about 20 times larger for exfoliated flakes. The measured intensity ratio R is not reported, so the review cannot tell whether the values or only the printed formula are wrong; publishing R and the derivation would settle it.

#### I-2: No resonance is shown (B-05, B-06)

Fig. 2d spans 2.70–3.06 eV and varies by 15%; a constant gives χ² = 18.4 for 11 degrees of freedom, and there is no maximum with falling sides. The band diagram is a schematic and no surface-state energies are measured for the unoccupied side. In the defect study (Fig. 7l) the signal falls steadily toward 3 eV. The cited precedent [C-004] argues that transitions between the two Dirac cones do not explain its data. A wider spectrum with a peak, and independent state energies, would be needed.

#### I-3: The high-frequency excess is not mainly third-harmonic generation (D-05)

At 2.0 THz the sample returns about 2.5 times the mirror intensity (Fig. 4b), while by the paper's own fit (Fig. 5a) only about a fifth of the sample output is superlinear. About two thirds of the excess is therefore linear in the input. If the mirror is not a one-to-one measure of the input, the size of the excess is not established at all (I-4). The quadratic and cubic terms are nearly collinear, as the paper says, so even the superlinear part is not securely third order.

### 3.2 Major

#### I-4: The excess over the mirror is not by itself evidence of nonlinearity (D-02, D-03)

Read from Fig. 4b, the sample returns about 0.2–0.5 of the mirror intensity between 0.5 and 0.9 THz. PdTe2 crystals have σ ≈ 3×10^6 S/m or more at room temperature [C-007], for which the Hagen–Rubens estimate gives about 0.99 reflection at 0.7 THz. The shortfall points to different collection from sample and mirror, which can also make the ratio exceed one elsewhere. No noise floor or repeat scan is shown. The power series of Fig. 5a, measured on the sample alone, is not affected by this and does indicate some nonlinear output.

Resolving experiment: coat the sample with gold in place, and compare field dependence of sample and coated reference.

#### I-5: The power series supports less than is drawn from it (D-06, D-07, D-08)

The 0.1 THz bin does grow quadratically, but it is one bin, with a non-zero offset that Eq. 4 does not contain, and no errors, noise floor or mirror series. The axis of Fig. 5a reads "rel. |E|" where it must be power. The third-order assignment rests on a fit that the paper says cannot separate the two nonlinear terms. The cubic coefficient near 0.7 THz, the largest one, is about 4% of the linear one, with no sign or error, so a "strong" enhancement of the fundamental is not shown.

#### I-6: The device promise is stated more broadly than the data allow (F-01)

Frequency mixing is shown at optical frequencies and a low-frequency second-order-like THz signal is indicated. No rectification or conversion efficiency is measured, and nothing supports beam focusing.

#### I-7: "Strong" third order and harmonics in both bands overstate the results (C-05, F-02)

The paper's own χ(3) is one to two orders below TMD monolayers and graphene. No optical third harmonic was measured, and no THz harmonic is resolved. The supported statement is: optical SHG and FWM are observed, with signs of nonlinearity at THz frequencies.

#### I-8: The model is not compared with the data (E-02, E-05)

Predicted third-order maxima (about 1.05 and 2.6 THz) do not coincide with the fitted ones (near 0.35, 0.7, 2.0 THz), although both have weight near 2.2–2.6 THz. No overlay of model and data is shown.

## 4. Minor and cosmetic points

- E-04: injection current vanishes under linearly polarized light in a non-magnetic, time-reversal-symmetric material [C-005], and the cited study treats injection under circular polarization [C-006]. The kernel may serve as phenomenology, as the paper's next paragraph suggests, but the mechanism should not be named.
- D-04: the reference is not zero below 0.2 THz (about half the sample value at 0.15 THz), and no noise floor shows whether either is signal.
- C-03: Eq. B2 ignores absorption depth and the reference's effective length; no uncertainty.
- E-03: the laboratory transmission is applied over the whole path to a harmonic that travels only part of it; "∼1.75 eV" and "∼1.5 eV" should be THz.
- F-03: the photogalvanic or photon-drag suggestion is hedged and untested.
- Fig. 1 caption says Se for Te; the text gives "I²_probe" for the pump series; the Fig. 7 caption points to "(i)" for "(l)"; the Acknowledgments mention a "PtSe2 crystal".
- The printed DOI of Ref. [62] is that of Ref. [14]; Refs. 18/23 and 27/46 are duplicates.
- Eq. 6 and Eqs. C6–C7 differ by factors of n; plotted spectra are normalized.

## 6. References

Contradicts: [13]. Supports in part: [37] (method present, prefactor does not follow), [60]. Supports: [46] for the symmetry (its magnitudes conflict with the paper), [40], [67], [68], [71], [18], [19].

## 7. Methods

The optical measurements are sound in design but under-described, and the absolute conversion is in doubt. The THz experiment lacks a description of its source and detector, a noise floor, a validated reference and a control for the power series. The fit hardly separates the two nonlinear orders. No data or code statement is given.

## 8. What would settle the open questions

Smallest set for the Critical findings and the THz reference question:
1. R, quartz counts and the derivation of Eq. B1.
2. THz reflection with in-situ gold overcoat, noise floor, repeats, and field series on both.
3. SHG spectroscopy over about 2.2–3.6 eV with fixed pulse conditions.

Further: narrow-band or high-field THz pumping with harmonic filters; azimuth and incidence-angle dependence of the THz signal; model overlaid on data; a measured rectification or conversion figure before device statements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: three-fold surface symmetry of optical response | established |
| B-03: surface χ(2) of 4.3–5.0 nm²/V | contradicted |
| B-05: resonant SHG from surface states | not established |
| C-05: strong third-order response | established in part |
| D-02: THz excess over the mirror | established in part |
| D-03: excess shows nonlinearity | established in part |
| D-05: high-frequency excess is THG | contradicted |
| D-06: low-frequency excess is second order | established in part |
| D-07: both orders extracted in THz | established in part |
| F-01: promising for rectification, mixing, focusing | established in part |
| F-02: harmonics present in both bands | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal quality | 1 | Supported |  | Medium |
| A-02 | defects lower the symmetry | 1 | Supported |  | Medium |
| A-03 | bare surface dominates | 1 | Supported |  | Low |
| B-01 | SHG observed and quadratic | 1 | Supported |  | High |
| B-02 | C3v symmetry | 1 | Supported |  | High |
| B-03 | surface susceptibility values | 2 | Contradicted | Critical | Medium |
| B-04 | comparison with 2D materials | 2 | Unsupported | Major | Medium |
| B-05 | resonant SHG from surface states | 3 | Unsupported | Critical | High |
| B-06 | precedent in topological insulators | 2 | Contradicted | Major | High |
| C-01 | cubic FWM | 1 | Supported |  | High |
| C-02 | FWM polarization | 1 | Supported |  | High |
| C-03 | χ(3) value | 2 | Partially Supported | Minor | Medium |
| C-04 | χ(3) below other 2D materials | 1 | Supported |  | Medium |
| C-05 | strong third-order response | 2 | Partially Supported | Major | High |
| D-01 | lower integrated power | 1 | Supported |  | High |
| D-02 | excess bands | 3 | Partially Supported | Major | Medium |
| D-03 | excess shows nonlinearity | 3 | Partially Supported | Major | Medium |
| D-04 | no excitation at low frequency | 2 | Unsupported | Minor | Medium |
| D-05 | high-frequency excess is THG | 3 | Contradicted | Critical | Medium |
| D-06 | low-frequency excess is second order | 3 | Partially Supported | Major | Medium |
| D-07 | both orders extracted | 3 | Partially Supported | Major | Medium |
| D-08 | third-order enhancement of the fundamental | 3 | Unsupported | Major | Medium |
| E-01 | Drude linear response | 1 | Supported |  | High |
| E-02 | theory matches the fitted bands | 2 | Unsupported | Major | Medium |
| E-03 | air absorption explains the peak offset | 2 | Partially Supported | Minor | Medium |
| E-04 | injection current, ~100 fs | 3 | Contradicted | Minor | Medium |
| E-05 | experiment reproduced | 2 | Unsupported | Major | High |
| F-01 | device promise | 2 | Partially Supported | Major | Medium |
| F-02 | harmonics clearly present in both bands | 2 | Partially Supported | Major | High |
| F-03 | photogalvanic or photon-drag effects | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Malard et al. 2013 | full_text | confirmed |
| C-002 | Faizanuddin et al. 2023 | full_text | confirmed |
| C-003 | Lafeta et al. 2021 | full_text | confirmed |
| C-004 | Pan et al. 2017 | full_text | confirmed |
| C-005 | Dai and Rappe 2022 (preprint) | full_text | confirmed |
| C-006 | Braun et al. 2016 | full_text | confirmed |
| C-007 | Zheng et al. 2018 | full_text | confirmed |
| C-008 | Janisch et al. 2014 | full_text | confirmed |
| C-009 | Kumar et al. 2013 | full_text | confirmed |
| C-010 | Rosa et al. 2018 | full_text | confirmed |
| C-011 | Clark et al. 2018 | full_text | confirmed |
| C-012 | Hu et al. 2025 (record of the DOI printed for Ref. 62) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [61]–[64], [66], [69], [70], [72]–[74] and background references were not opened. [72] and the refractive indices [66] are unchecked.
- [13], [37], [40], [60], [68], [71], [18], [19] were read as arXiv versions.
- The conflict in I-1 rests partly on a preprint [C-002] and on the constant f from [C-003]; the quartz-method supplement of [37] was not read.
- Values were read from figures; the reading uncertainty on the Fig. 4b ratios is about a factor 1.5.
- No raw data are available. No supplementary material exists for this version.
