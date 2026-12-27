# Review of "Thickness-Dependent Orbital-to-Spin Torque Signatures in Cr/Gd/Co Thin Films"

| | |
|---|---|
| Paper | arXiv:2609.01302v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetometry, TEM, Hall and second-harmonic Hall data on Cr/Gd/Co trilayers in both stacking orders. The compensation behaviour, the Gd-Co intermixing in the imaged sample, and the signs of the fitted damping-like (DL) and field-like (FL) terms are established. The interpretation of the DL results is not. The main reason is that the fit contains no term for the ordinary Nernst effect, which has the same angular dependence, has been reported to produce a non-reversing DL-like signal in Cr/Co, and is not excluded by any control here. In addition, the 2 nm "peak" appears only after division by the anomalous Hall resistance, and the magnetic description rests on one imaged sample and on Gd moments that differ between parts of the analysis.

**In plain language.** The study measures how an electric current twists the magnetization in very thin metal stacks. It finds that one part of the twist does not flip when the stack is built upside down, which would be surprising. A known heating effect could produce the same signal, and the experiments do not rule it out. Several numbers also disagree with each other.

## 2. What the paper establishes

- Temperature-dependent compensation points that move up with Gd thickness in both orders (B-01).
- Gd and Co intermix strongly in the Cr/Gd/Co(5) sample (A-01), and a Gd-related moment persists at 300 K (B-03).
- The anomalous Hall resistance falls and the perpendicular saturation field rises with Gd (C-01).
- The fitted DL-like term keeps its sign on stack reversal while the FL term reverses, at all thicknesses (E-03, E-04), and a Pt/CoFeB pair measured the same way reverses its DL sign (D-02).
- The measured FL field is below the Oersted estimate (D-05).
- Normalizing by the measured areal moment is the right choice over a Co-only model (E-07).
- The Co/Gd/Cr magnitudes agree with published work once signs are put in the same convention (E-10).
- The two-layer 5 K magnetization fit reproduces the data points (B-02).

Sound practice shown: several devices per stack, automated rotation and switching, a reference pair in both orders, a self-torque control, and FMR and AHE as two routes to the saturation field.

## 3. Main problems

### 3.1 Critical

None. Each headline claim that does not stand as written survives in a narrower form. The discussion's statement of an unexplained lack of inversion symmetry (F-02) is Unsupported and is treated under I-1.

### 3.2 Major

#### I-1: Thermal origin of the DL-like signal is not excluded (D-01, F-02)

Eq. 5 separates DL torque (∝ 1/(B_ext + B_sat)) from a field-independent anomalous Nernst term. An ordinary Nernst voltage grows linearly with B_ext and has the same cos φ dependence [C-002]. Over 0-1.05 T with B_sat of 1.5-2.6 T it is hard to tell from the DL form. A July 2026 preprint on Cr(10)/Co(2) (no Gd; 300 K) found the same non-reversal, saw the signal in Cr with no ferromagnet, and required fields of a few tesla to separate it; after correction the DL sign reversed with stack order, though magnitudes still differed several-fold [C-001]. Its correction (about 0.5-0.8 ×10^5 Ω^-1 m^-1) is comparable to the t = 0 values here but smaller than the largest ones, so this is a serious candidate, not a proven explanation. The Pt controls do not test it, and the Co/Gd self-torque control contains no Cr. What would resolve it: a Cr-only or Cr/Co/Cr control, and fits to several tesla including a linear term.

#### I-2: The extracted peak and outlier rest on the normalization (F-01, E-08)

The fit measures R_AHE·B_DL. For Co/Gd/Cr, B_DL/E (Fig. 8a) × R_AHE (Fig. 5) is 1.03, 0.97, 0.86, 1.06, 0.81, 0.43 ×10^-9 Ω T m/V for 0-5 nm: no maximum at 2 nm (calculated here from the plotted values; this is the fitted slope per unit current and field). The peak is produced by the minimum of R_AHE. That is correct if the signal is torque and misleading if it is a voltage that does not scale with R_AHE, so it cannot by itself support orbital-to-spin conversion until I-1 is settled.

#### I-3: No single magnetic description (A-02)

TEM/EDX covers one of the twelve stacks. The Gd moment at 300 K is given as 500/360 kA/m (slopes of the 50 mT magnetization), 320/160 kA/m (saturation-field fits) and 180 kA/m (model); the 160 value predicts net moments well above the SQUID values of the same series (C-02). What is established is that separate Co and Gd layers do not describe Cr/Gd/Co(5), not a quantitative account of the magnetometry. One magnetic model fitted to all data would resolve this.

#### I-4: Cr/Gd/Co(5) exceeding Pt is not secure (E-09)

The margin is 4.87 against 4.08 ×10^5 Ω^-1 m^-1, and the fit carries the unexcluded thermal term of I-1. The sample is near a compensation point, its moment depends on field, its R_AHE and B_sat are not shown and the measurement temperature is not stated. The Ms used agrees with the low-field 300 K loop of Fig. 4a.

#### I-5: No measurement isolates the role of intermixing (F-06)

The two stack orders differ in neighbouring layers as well as in growth, and only one order was imaged. A series with controlled mixing at fixed nominal thickness would test the conclusion.

## 4. Minor and cosmetic points

- Fig. 8 uses the Fig. 6 saturation values for Co/Gd/Cr; the Ms of Cr/Gd/Co is not tabulated, and at 1 nm the efficiencies imply about 440 kA/m where Fig. 3a shows 630 at 50 mT (E-05).
- "500 % larger" should be 4.7 times, or 370 % larger (E-02).
- "Up to a factor of five" is at most about four in Fig. 8 (E-06).
- The FL self-torque efficiency has the opposite sign to its FL field (D-04).
- The non-reversal is not new for Cr/Co; an earlier preprint reports it (F-05).
- The odd-in-n Hamiltonian is offered without derivation or test (F-03).
- The sign change of the FL term is what the Oersted field alone gives; it does not point to an interfacial term (F-04).
- Jint = 10 mJ/m² is not fitted to shown data, and the formula differs from the two-macrospin result (B-05).
- Remanence does not vanish in the 167 K loop (B-06).
- The fitted Gd moment from B_sat conflicts with SQUID (C-02); the Cr/Gd/Co fit is not shown (C-03); B_sat alone is not direct proof of coupling (C-04).
- "Perfect agreement" of FMR and B_sat is agreement within about 8 % (C-05).
- The Meff,Gd fit values carry large unquoted uncertainty (B-04).
- "Similar magnitude as Pt" holds for fitted values only (E-01).
- The Gd-in-Cr EDX signal is probably but not demonstrably an artefact (A-03); the Gd crystallization assignment has no measured spacing and a fringe period is not a bond length (A-04).
- The self-torque control covers one thickness (D-03).
- The Fig. 2b legend says Co(2) for the Co(3) sample.

## 6. References

[14], [15], [17] and [27] support their use (abstract only for [14] and [17]). [16] supports the comparison in part: magnitudes agree, the sign convention is unstated, and it did not study the inverted order. [26] supports the Co value only for a Pt/Co/Pt stack. [27] carries an erratum that was not read. Two relevant works on the ordinary Nernst effect are not cited [C-001, C-002].

## 7. Methods

Sputtering, lithography and the SHH hardware are adequately described. The open methodological issues are the thermal model, the normalization inputs, the magnetic parameter set, structural characterization of only one order, error bars that show device scatter only, an unstated measurement temperature and amplitude convention (peak or rms), and no data or code statement.

## 8. What would settle the open questions

1. SHH on FM-free Cr(10) and Cr/Co/Cr controls, and on the t = 0, 2 and 5 nm stacks to several tesla with a linear-in-B term. (Smallest set for I-1 and I-2.)
2. A per-sample table of raw slope, intercept, R_AHE, B_sat, ρ and Ms, with a stated temperature and rms/peak convention.
3. ST-FMR on the patterns already on the chips, as an independent torque measurement.
4. EDX profiles for both stack orders, and element-specific magnetometry.
5. A controlled-intermixing series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Gd-Co intermixing | established |
| A-02: TEM explains the magnetometry | established in part |
| B-01: compensation points | established |
| E-03: fitted DL keeps sign, FL changes | established |
| E-04: FL torque changes sign | established |
| E-07: areal-moment model is better | established |
| E-09: Cr/Gd/Co(5) exceeds Pt | established in part |
| F-01: peak supports orbital-to-spin conversion | established in part |
| F-06: conversion governed by intermixing | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gd-Co intermixing | 1 | Supported | none | Medium |
| A-02 | TEM gives understanding of the magnetometry | 2 | Partially Supported | Major | Medium |
| A-03 | Gd signal in Cr is an artefact | 1 | Partially Supported | Minor | Medium |
| A-04 | Partial crystallization of Gd | 1 | Partially Supported | Minor | Low |
| B-01 | Compensation points | 1 | Supported | none | High |
| B-02 | Two-layer fit at 5 K | 1 | Supported | none | High |
| B-03 | Raised Curie temperature of the Gd region | 2 | Supported | none | Medium |
| B-04 | Effective Gd magnetization at 300 K | 2 | Partially Supported | Minor | High |
| B-05 | Interface coupling of 10 mJ/m² | 2 | Unsupported | Minor | Medium |
| B-06 | Remanence vanishes at compensation | 1 | Partially Supported | Minor | High |
| C-01 | AHE resistance and saturation field | 1 | Supported | none | High |
| C-02 | Fitted Gd magnetization of 160 kA/m | 2 | Contradicted | Minor | High |
| C-03 | Fit for the Cr/Gd/Co series | 2 | Cannot Evaluate | Minor | High |
| C-04 | B_sat increase as direct evidence for coupling | 2 | Partially Supported | Minor | Medium |
| C-05 | FMR agrees with B_sat | 1 | Partially Supported | Cosmetic | High |
| D-01 | SHH analysis as used | 2 | Partially Supported | Major | Medium |
| D-02 | Pt reference samples reverse sign | 1 | Supported | none | High |
| D-03 | Not a Co/Gd self-torque | 2 | Partially Supported | Minor | Medium |
| D-04 | Self-torque efficiencies | 1 | Contradicted | Minor | High |
| D-05 | Additional field-like torque opposes the Oersted field | 2 | Supported | none | Medium |
| E-01 | Similar magnitude as Pt | 1 | Partially Supported | Minor | Medium |
| E-02 | "500 % larger" outlier | 1 | Contradicted | Minor | High |
| E-03 | DL contribution keeps its sign, FL changes | 3 | Supported | none | Medium |
| E-04 | FL torque changes sign | 1 | Supported | none | High |
| E-05 | Ms used in the alloy model | 1 | Partially Supported | Minor | Medium |
| E-06 | Factor between the models | 1 | Contradicted | Minor | High |
| E-07 | Alloy (areal moment) description is the better one | 1 | Supported | none | High |
| E-08 | Co/Gd/Cr extremum near the Pt value | 2 | Partially Supported | Major | Medium |
| E-09 | Cr/Gd/Co(5) exceeds Pt | 3 | Partially Supported | Major | Medium |
| E-10 | Consistent with Sala et al. | 2 | Supported | none | Medium |
| F-01 | The 2 nm peak supports orbital-to-spin conversion | 2 | Partially Supported | Major | Medium |
| F-02 | Unexplained lack of inversion symmetry | 3 | Unsupported | Major | Medium |
| F-03 | Odd-in-n conversion Hamiltonian | 3 | Unsupported | Minor | Medium |
| F-04 | FL sign change consistent with an interfacial contribution | 2 | Partially Supported | Minor | High |
| F-05 | Novelty of the non-reversal | 3 | Contradicted | Minor | High |
| F-06 | Conversion governed by intermixing | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lyalin, Chiang, Chien, arXiv:2607.27813 (2026) | full_text | corrected |
| C-002 | Roschewsky et al., Phys. Rev. B 99, 195103 (2019) | full_text | confirmed |
| C-003 | Avci et al., Phys. Rev. B 90, 224427 (2014) | full_text | confirmed |
| C-004 | Sala and Gambardella, Phys. Rev. Research 4, 033037 (2022) | full_text | confirmed |
| C-005 | Ueno et al., Sci. Rep. 5, 14858 (2015) | full_text | confirmed |
| C-006 | Scheunert et al., Appl. Phys. Lett. 101, 142407 (2012) | full_text | confirmed |
| C-007 | Ding et al., Phys. Rev. Lett. 132, 236702 (2024) | abstract | corrected |
| C-008 | Andrés et al., Phys. Rev. B 66, 094424 (2002) | abstract | confirmed |
| C-009 | Lee et al., Commun. Phys. 4, 234 (2021) | full_text | confirmed |
| C-010 | Colino et al., Phys. Rev. B 60, 6678 (1999), paper ref. [19] | metadata | unverified |
| C-011 | Erratum to ref. [27], doi:10.1063/1.4764523 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values were read from the plotted vector coordinates and text of the PDF. The arXiv source was downloaded only to take reference details.
- Preprint versions were read for C-001 to C-007 and C-009; published versions may differ. Long sources were read in the relevant sections.
- The erratum to [27] (C-011) and ref. [19] (C-010) were not read. Other background references were not checked.
- R_AHE, B_sat and the B_sat fit of the Cr/Gd/Co series are not shown, so the normalization test could not be done for it.
- The product test in I-2 assumes the R_AHE of Fig. 5 is the value used for Fig. 8.
- Phase 7 records its own checks in 07_verification.md.
