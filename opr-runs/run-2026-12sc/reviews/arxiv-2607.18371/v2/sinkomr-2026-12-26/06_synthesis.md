# Review of "Probing synthetic Caroli-de Gennes-Matricon states through critical current in full-shell nanowire Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2607.18371v2 |
| Notices on the paper | none found (arXiv page; Crossref record of doi:10.1103/8vql-tyn3) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the critical current and zero-bias resistance of full-shell InAs/Al Josephson junctions are lopsided within each Little-Parks lobe, and attributes this to Caroli-de Gennes-Matricon (CdGM) analog states in the semiconductor core. The measured lopsidedness is real: it was recomputed here from the deposited raw data and does not depend on the processing choices tested. It is clear in the first lobe and smaller in the second, and its direction matches a published prediction. The quantitative comparison is weaker than described. The code multiplies the calculated critical current by 0.8, which the paper does not mention, and large first-lobe deviations remain. Separately, the absolute critical currents rest on an electron temperature set by an assumption that the conversion model does not bear out; this does not affect the skew. The most important reason for narrowing the conclusion is that a partial, rescaled model agreement supports CdGM analogs as the leading explanation but does not demonstrate that they are the cause.

**In plain language.** A tiny superconducting device carries most current at a magnetic field slightly off the value one would naively expect, and the offset is really there in the data. A computer model with special electron states inside the wire gives an offset in the same direction. The match between model and data is rougher than the paper says, and part of it comes from an unreported scaling. So the explanation is plausible, not proven.

## 2. What the paper establishes

- A skew of the supercurrent in nonzero lobes, rightward in 1L and weaker leftward in 2L, in the main device (B-01, B-02). Against lobe centres at 0.161 and 0.321 T the R0/RN minimum is shifted by +0.034 and -0.026 T.
- High-temperature data symmetric about the lobe centres, which argues against a field offset (B-04).
- A rightward 1L shift in all four devices shown and across gate voltages (E-04), though small in the four-terminal device.
- A model, with lead parameters measured separately, whose saved calculations give a skewed Ic for a filled core and a symmetric one for a depleted core (D-01, D-02, D-07).
- Evidence consistent with CdGM analogs shaping the supercurrent (E-01).
- Raw data, code and saved calculations for the main device are deposited, which is what made most of the checks here possible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The theory curve is rescaled and the agreement is overstated (D-03, D-06)

The deposited plotting code multiplies the calculated Ic by 0.8 before drawing Fig. 3c and converting it into the theory curve of Fig. 3d [C-007]. The text lists five fitting parameters and no scale factor. The paper shows the discrepancy itself: the orange curve of Fig. 3c starts near 116 nA, while Fig. S8 gives 144 nA for the same fitted calculation.

With the factor, the first-lobe R0/RN differs from the data by 0.13 rms and up to 0.25 (at 0.135 T). Without it, at the same Te, the figures are 0.18 and 0.39. The calculated first-lobe minimum is shifted by +0.016 T against +0.034 T measured, and the calculated curve has steps the data lack. The second lobe agrees more closely (rms 0.05 with the factor, 0.04 without). The skew direction and rough magnitude are reproduced; "well captured across the entire B range" is not established. An overall scale could be read as a lower transparency, as S-II.C does for other gate voltages, or in Fig. 3d as Te = 575 mK instead of 460 mK; the paper states neither for this figure. What would resolve it: the unscaled curve with residuals, or a stated physical reason for the factor.

![Measured dV/dI and the model curve; R0/RN with and without the factor](figures/ah_and_prefactor.png)

*Left: the model curve at the paper's parameters misses the measured peaks (see the point on Ic and Te in section 4). Right: theory with and without the factor 0.8, both at Te = 460 mK, against the data (I-1). Redrawn for this review from the deposited data and calculation of Payá et al., Zenodo 10.5281/zenodo.24135623 (GPL-3.0); left panel unsmoothed.*

#### I-2: The model comparison does not show that CdGM analogs are the cause (E-02, E-03)

The depleted-core calculation shows that, within the model, the skew comes from the core states. It cannot exclude causes the model does not contain, and the fit to the data is partial (I-1). No sweep in both field directions is shown, although hysteresis at lobe transitions has been reported in such wires [C-002], and no measurement changes the core contribution independently and follows the skew. The supported statement is that CdGM analogs are a natural and quantitatively plausible explanation. A test without refitting (skew against wire radius or lobe index) would settle much more.

## 4. Minor and cosmetic points

- Ic and Te are not validated by the measured curves (C-01, C-02, C-03). Ic comes from the zero-bias resistance of the same sweep, with Te = 460 mK chosen to match the dV/dI peak in 1L. With that much thermal smearing the Ambegaokar-Halperin curve does not peak at Ic: at 34.3 nA it peaks at 49 nA with height 1.13 RN, while the data at 0.195 T peak at 32-34 nA with about 1.6 RN. A free fit prefers 21-26 nA and 210-280 mK but fits poorly. Absolute Ic, Te and the fitted transparency are therefore uncertain by tens of percent; the skew is not, since it is already in R0/RN (p. 4).
- Fig. 2 is shown after a 49-point Savitzky-Golay filter (73 nA wide in 2a, 98 mT in 2b) and abs(), none stated; 2a also has an uncorrected current offset of about -12 nA (A-02).
- Fig. 3c is not a zoom of Fig. 2a; the code draws them from different runs (A-03).
- The zero of the corrected resistance needs an unstated 0.95 factor on the excitation (A-04).
- Devices B to D are not identifiable in the deposit (A-05).
- Lead parameters: main text and footnote 37 give one value where Table S1 gives θ = 8° and 5° (A-06).
- No Tc is extracted, and no second-lobe skew of it is resolved (B-03).
- "Same Te reproduces the 2L data" holds by construction; the 2L peak is at 23-25 nA against IcAH = 11 nA (C-04).
- R0/RN is said to isolate the CdGM analogs without a test (C-05).
- The claim that two parameters cannot compensate is not backed by a scan or misfit measure (D-04); the g-dependence statements are not shown (D-05).
- Thermal smearing of a few-nA Ic is enough to explain the metallic windows (D-08).
- The second-lobe leftward skew is not reproduced at VG = 20 and 25 V; a 30 V run present in the code is omitted (E-05).
- Reversibility of the I-V curves is asserted without forward and backward data (A-01).
- Appendix B gives 2.5-5 nA excitation, while Fig. S6 states 10 nA for Device D.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[27], [7], [6], [11], [33], [43] and [13] support the uses checked, read as arXiv versions [C-001 to C-006, C-011]. Ambegaokar-Halperin [30] could not be opened [C-008]; the formula was checked numerically instead. The deposit [40] supports the availability statement only in part [C-007]. Reference [18] carries an editorial expression of concern and a later erratum (records only, not read) [C-009, C-010]; the paper leans on it only for the sketch of the radial potential.

## 7. Methods

Sound: separately measured lead parameters, symmetric high-temperature reference, depleted-core control, several devices, open code and data. Gaps: unstated filtering and scaling; no uncertainties on Ic, Te, Rs, fit parameters or lobe shifts; Te calibration that the conversion model does not reproduce; no reverse field sweeps.

## 8. What would settle the open questions

The first two are the smallest set that addresses the Major findings.

1. Plot the unscaled calculation with residuals, or justify the factor 0.8.
2. Test a prediction without refitting: skew against wire radius, lobe index or gate, with up and down field sweeps.
3. Determine Te independently, or fit the whole dV/dI(I) with a model that reproduces it.
4. Tabulate lobe shifts with uncertainties for every device and gate voltage, and deposit Devices B to D.
5. State the filters, offsets, masks and excitation calibration.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: experimental evidence for CdGM analogs via skew | established |
| B-01: Ic skewed in nonzero lobes | established |
| B-02: R0/RN similarly skewed | established |
| D-06: good agreement of model and data | established in part |
| E-02: skew is a consequence of CdGM analogs in the core | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Non-hysteretic I-V, overdamped | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Fig. 2 shows measured dV/dI | 1 | Partially Supported | Minor | High |
| A-03 | Fig. 3c is a zoom of Fig. 2a | 1 | Contradicted | Minor | High |
| A-04 | Series resistance correction | 1 | Partially Supported | Minor | High |
| A-05 | Data openly available | 1 | Partially Supported | Minor | High |
| A-06 | Lead parameters from Joule spectroscopy | 1 | Partially Supported | Minor | High |
| B-01 | Ic skew in 1L and 2L | 2 | Supported | none | High |
| B-02 | R0/RN similarly skewed | 2 | Supported | none | High |
| B-03 | Skew of core critical temperature | 2 | Partially Supported | Minor | High |
| B-04 | High-temperature features symmetric | 1 | Supported | none | High |
| B-05 | Ic vanishes at lobe edges, one-sided metallic regions | 1 | Supported | none | Medium |
| C-01 | AH relation gives an independent Ic | 2 | Unsupported | Minor | High |
| C-02 | dV/dI peak marks Ic | 1 | Partially Supported | Minor | High |
| C-03 | Te = 460 mK from the 1L peak | 2 | Unsupported | Minor | High |
| C-04 | Same Te reproduces 2L | 1 | Unsupported | Minor | High |
| C-05 | R0/RN isolates CdGM behaviour | 2 | Unsupported | Minor | Medium |
| D-01 | Model CdGM analogs skewed, opposite in 1L and 2L | 2 | Supported | none | Medium |
| D-02 | Ic inherits LDOS skew | 1 | Supported | none | High |
| D-03 | Five free parameters | 2 | Partially Supported | Major | High |
| D-04 | Parameters separately determined | 2 | Unsupported | Minor | Medium |
| D-05 | g factor behaviour | 2 | Cannot Evaluate | Minor | Medium |
| D-06 | Good agreement over whole field range | 2 | Partially Supported | Major | High |
| D-07 | Depleted core gives symmetric Ic | 1 | Supported | none | High |
| D-08 | Vanishing of Ic must come from CdGM crossings | 2 | Partially Supported | Minor | Medium |
| E-01 | Experimental evidence for CdGM analogs | 2 | Supported | none | Medium |
| E-02 | Skew shown to be a consequence of CdGM analogs | 2 | Partially Supported | Major | Medium |
| E-03 | Depleted calculation confirms measured Ic skew source | 2 | Partially Supported | Major | High |
| E-04 | Reproduced across devices and gates | 2 | Supported | none | Medium |
| E-05 | Behaviour consistent across gate settings | 2 | Partially Supported | Minor | Medium |
| E-06 | Link not previously established | 1 | Supported | none | Medium |
| E-07 | CdGM analog level spacing comparable to gap | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Payá et al. 2025 [27] | full_text | confirmed |
| C-002 | Deng et al. 2025 [7] | full_text | confirmed |
| C-003 | San-Jose et al. 2023 [6] | full_text | confirmed |
| C-004 | Woods et al. 2019 [33] | full_text | confirmed |
| C-005 | Vaitiekėnas et al. 2018 [43] | full_text | confirmed |
| C-006 | Ibabe et al. 2023 [11] | full_text | confirmed |
| C-007 | Zenodo deposit [40] | full_text | confirmed |
| C-008 | Ambegaokar and Halperin 1969 [30] | metadata | unverified |
| C-009 | Science expression of concern on [18] | metadata | unverified |
| C-010 | Science erratum on [18] | metadata | unverified |
| C-011 | Ibabe et al. 2024 [13] | full_text | confirmed |

## Appendix C: Limits of this review

- arXiv v2 was reviewed; the published Phys. Rev. B version was not read.
- The calculations were not re-run; saved outputs in the deposit were used. The pipeline was re-implemented in Python, so filter edge handling may differ slightly.
- Devices B to D could only be judged from the figures.
- Cited papers were read as arXiv versions, in the passages bearing on their use.
- Ambegaokar-Halperin (1969), Tinkham and Gross et al. were not opened. The notices on [18] were seen as records only.
- Ad hoc checklist items rest largely on unverified judgement of standard practice.
