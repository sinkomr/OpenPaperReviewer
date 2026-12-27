# Review of "Disentangling spin polarization from driven circular ionic motion in EuTiO3"

| | |
|---|---|
| Paper | arXiv:2609.28214v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper drives an EuTiO3 film with circular terahertz pulses and reports a helicity-dependent optical rotation, elliptical ionic motion from diffraction, a classical ionic moment of 3×10^-8 µB, and no Eu X-ray dichroism signal, with limits of 0.03 µB (M5) and 0.11 µB (L2). The diffraction response, the arithmetic of the classical moment and the absence of a dichroism transient hold. The L2 limit is consistent with the plotted data. The most important problems are that the M5 limit was taken under a drive with little weight at the mode frequency, with one helicity and no diffraction, and that the optical and X-ray comparisons use different drives. No Supplemental material was available.

**In plain language.** The researchers shook atoms in circles with terahertz light and looked for magnetism with X-rays. They saw the atoms move and saw no magnetic signal on europium. How tight that "no signal" limit is, and how far it applies beyond this experiment, is less certain than the paper says.

## 2. What the paper establishes
- A helicity-odd optical rotation is measured from the film-plus-substrate sample (A-03).
- Diffraction shows a quadrature response whose sense follows the drive helicity, so elliptical ionic motion is driven (B-01).
- With the adopted eigenvector, the classical moment of order 10^-8 µB reproduces from the plotted angular momentum (B-05), far below the XMCD limits (D-04).
- No Eu dichroism transient is resolved at M5 or L2, at room and low temperature (C-01).
- The combined L2 limit of 0.11 µB is consistent with the two traces in Fig. 3d (C-04; reviewer estimate, calibration not checked).
- Cited values for SrTiO3 and its oxygen-dominated soft mode agree with the sources (A-01, D-05); the strained-film transitions are restated by a later study (A-02).
Sound methods include simultaneous two-reflection diffraction, helicity switching, measured drive fields at each setup and stated 95% bound construction.

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: The M5 limit is not tied to the measured circular motion (C-02, C-03)
The SwissFEL spectrum (ED Fig. 2e) peaks near 1.5 THz and is at a few percent of its peak or less at 3.8 to 4.4 THz; peak fields are 300 and 165 kV/cm. No diffraction was taken there; the envelope is simulated from LCLS fit parameters and the simulated amplitude is not given. One helicity was measured (stated in the caption) and the µB conversion is not shown. The limit on the dichroism stands; its reading as a bound on circular-phonon magnetism needs the simulated mode amplitude and a static calibration.

#### I-2: The optics against XMCD conclusion crosses different drives (E-02)
Optics used about 1.5 MV/cm, XRD and L2 about 0.85 MV/cm, M5 about 0.3 MV/cm, and the rotation is in arbitrary units. The paper allows that such signals may come from moments below the XMCD sensitivity (p.11), but the conclusion that the work "establishes" non-equivalence does not account for how large a moment the stronger optical drive could produce.

#### I-3: The general conclusions outrun the experiment (E-01, E-03)
"Large-amplitude" is not quantified; the plotted angular momentum implies a Ti radius near 0.002 Å. The null concerns Eu moments in one film and one assigned mode. The L2 null beside measured motion stands; the statement that circular motion alone is insufficient should be limited to these conditions.

#### I-4: Substrate control not available (A-04)
The assignment of the rotation to the film rests on a bare-substrate trace in the Supplemental. The claim cannot be judged; posting that trace would settle it.

## 4. Minor and cosmetic points
- Fig. 3d labels <0.16 µB (σ+) and <0.11 µB (σ−), while the text gives 0.11 µB as the two-helicity average. Averaging the plotted traces does reproduce 0.11 (reviewer estimate), but the rule should be stated; a helicity-odd fit would test a reversing moment directly (about 0.08 µB) (C-04, Supported).
- The 100 mT "equivalent external field" is a static equivalence, not a limit on a transient field; the reviewer obtains about 60 mT (C-07).
- Normalizing by peak E² does not make drives with different spectra comparable, so Fig. 4b does not rank the bounds against SrTiO3; the paper itself does not expect a precise match (D-03).
- The oscillator fit misses diffraction amplitudes by up to about 1.8 times, the data amplitudes change with helicity at similar peak film field, and the phenomenological and oscillator fits imply different b-axis frequencies (B-02).
- The absence of oxygen angular momentum is a property of one bulk shell-model eigenvector (B-04). Fig. 2b labels lattice-unit values as Å.
- The substrate control, TO1 fit and TO1 factor are in the missing Supplemental (B-03, B-06).
- IFE-envelope bounds lack readable amplitudes (C-05); orbital-moment coverage is not calibrated (C-06).
- E×Ė versus Q×Q̇ comparison lacks equal fit freedom and a statistic (D-01, D-02).
- The susceptibility explanation attributed to [28] was not found in its preprint (D-06).
- No data or code availability statement.
- Cited [19] has a published addendum, not read here.

## 6. References
[2], [3], [31] and [12] support their use. [29] supports the numbers but for a bulk shell model. [41] supports the static susceptibility only. [28] could not be checked for the cited statement. [34], [35] (the two calibrations) and [19] were not readable. The paper's reference list matched records where checked; several identifiers were located by title search.

## 7. Methods
Drives are measured and shown but not comparable by peak field. Diffraction is well designed but lacks residuals and amplitudes. XMCD nulls are shown with errors at two edges, but calibration and the combination rule need disclosure. The field conversion is static only. The optical substrate control and data statement are missing.

## 8. What would settle the open questions
No Critical findings. The smallest set for the Major ones:
1. Simulated TO2 amplitude and phase at SwissFEL and static XMCD calibration of this film.
2. Absolute rotation angle and XMCD under the optical drive, or moments normalized by mode amplitude.
3. Ionic amplitudes in Å.
4. Substrate trace, Supplemental and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: rotation arises from the film | not established (substrate data not available) |
| B-01: elliptical ionic motion observed | established |
| B-05: classical moment 3×10^-8 µB | established |
| C-01: no XMCD signal | established |
| C-02: M5 limit 0.03 µB | established in part |
| C-04: L2 limit 0.11 µB | established |
| D-04: bounds far above classical value | established |
| E-01: no detectable spin polarization despite optics | established in part |
| E-02: optical signal not equal to spin polarization | established in part |
| E-03: circular motion alone insufficient | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | prior reports of helicity-dependent responses | 1 | Supported | none | Medium |
| A-02 | strained-film phases | 1 | Supported | none | Medium |
| A-03 | helicity-dependent rotation observed | 2 | Supported | none | High |
| A-04 | rotation belongs to the film | 2 | Cannot Evaluate | Major | High |
| B-01 | quadrature diffraction response | 2 | Supported | none | High |
| B-02 | fitted phonon frequencies | 2 | Partially Supported | Minor | Medium |
| B-03 | no appreciable TO1 contribution | 2 | Cannot Evaluate | Minor | High |
| B-04 | oxygen carries no angular momentum in TO2 | 2 | Partially Supported | Minor | Medium |
| B-05 | classical ionic moment | 2 | Supported | none | Medium |
| B-06 | TO1 alternative estimate | 2 | Cannot Evaluate | Minor | High |
| C-01 | no XMCD signal | 2 | Supported | none | High |
| C-02 | M5 upper limit | 2 | Partially Supported | Major | Medium |
| C-03 | M5 envelope represents circular phonon | 2 | Partially Supported | Major | Medium |
| C-04 | L2 upper limit | 2 | Supported | none | Medium |
| C-05 | IFE-envelope bounds | 2 | Cannot Evaluate | Minor | High |
| C-06 | bounds cover orbital moments | 2 | Unsupported | Minor | Medium |
| C-07 | equivalent static field | 2 | Partially Supported | Minor | Medium |
| D-01 | E×Ė fits better than Q×Q̇ | 2 | Partially Supported | Minor | Medium |
| D-02 | field directly produces rotation | 2 | Partially Supported | Minor | Medium |
| D-03 | E² normalization | 2 | Unsupported | Minor | Medium |
| D-04 | bounds far above classical value | 1 | Supported | none | High |
| D-05 | oxygen dominates the SrTiO3 soft mode | 1 | Supported | none | Medium |
| D-06 | why another optical moment was smaller | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | no spin polarization despite circular motion and optics | 2 | Partially Supported | Major | Medium |
| E-02 | optical signal is not spin polarization | 2 | Partially Supported | Major | Medium |
| E-03 | circular motion alone is insufficient | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basini et al. 2024 [3] | abstract | confirmed |
| C-002 | Juraschek et al. 2017 [2] | abstract | confirmed |
| C-003 | Ellis et al. 2012 [29] | abstract | confirmed |
| C-004 | Mankowsky et al. 2026 [31] | abstract | confirmed |
| C-005 | Laguta et al. 2017 [41] | abstract | confirmed |
| C-006 | Biggs et al. 2026 [28], preprint | abstract | confirmed |
| C-007 | Juraschek et al. 2022 [12] | abstract | confirmed |
| C-008 | Liu et al., arXiv:1205.2818 | full_text | removed |
| C-009 | Sellati et al. 2026 [6] | abstract | confirmed |
| C-010 | Rogalev et al. 1997 [34] | metadata | unverified |
| C-011 | Holroyd et al. 2004 [35] | metadata | unverified |
| C-012 | Lee et al. 2010 [19] | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material was not supplied or publicly found; A-04, B-03, B-06 and C-05 cannot be evaluated and parts of other claims rest on it.
- The two XMCD calibration references and the film paper [19] with its addendum could not be read.
- Sources C-001 to C-006 were not read in full (abstract and searched passages); C-007 and C-009 at abstract level.
- One source used in an earlier draft (C-008) was removed in verification.
- Values from plots are reading estimates; the joint L2 bound and amplitude estimates are the reviewer's approximations.
- The review was not checked by a person.
