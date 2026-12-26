# Review of "Orbital-Selective Coexistence of Interlayer Spin-Singlet Formation and SDW Order with Anomalous Spin Reconfiguration in Bilayer Nickelate La3Ni2O7 Revealed by 17O-NMR"

| | |
|---|---|
| Paper | arXiv:2608.27917v1 (listed as accepted, J. Phys. Soc. Jpn. 95, 104712; published version not read) |
| Notices on the paper | none found on the arXiv listing; publisher page not reached |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports site-resolved 17O and 139La NMR on one La3Ni2O7 powder sample. The measurements of the spin-density-wave state are largely convincing: three oxygen lines are identified, the planar lines broaden below 150 K, a narrow outer-apical line survives, and the inner-apical line staying narrow down to about 115 K is what antiparallel bilayer stacking predicts. The inner-apical line then fades, which is a clear and interesting observation. The two larger conclusions are not established. A small Knight shift at the outer apical site is read as a small spin susceptibility, and so as interlayer spin singlets, without any determination of the hyperfine coupling that links the two, while the paper's own text invokes a weak coupling at that site (I-1). In its spin-spinless version, the proposed canted structure below 115 K would leave half the inner-apical sites without a field, and the La field it is meant to explain appears in the cited source already at 150 K (I-2).

**In plain language.** The experiment listens to oxygen nuclei inside a nickel oxide that superconducts under pressure. It shows convincingly how the magnetism sets in, and that something changes again at a lower temperature. It does not show that electrons in neighbouring layers have paired into "singlets", and the proposed explanation of the second change does not fit all the data.

## 2. What the paper establishes

- The three resolved lines can be assigned to inner apical, outer apical and planar oxygen (A-02), with shifts of about 0.04, 0.20 and 0.33 % at 160 K (B-01).
- Below 150 K all planar oxygen sites see a field of roughly 0.05 T, while a narrow outer-apical line remains (C-01, C-02, C-03). This is consistent with a single spin-spinless (or large-tiny) stripe and inconsistent with a diagonal double stripe (C-05, C-06).
- The inner-apical line stays narrow above about 115 K. A dipole-field calculation made for this review confirms that only antiparallel bilayer stacking does that (C-07).
- That line fades between 120 and 100 K with no visible change in the outer-apical line (D-01, D-02).
- The La(1) field stays at or below about 10 mT, which excludes parallel and slipped collinear stacking; the paper's field estimates for them are reproduced (D-04, D-05, D-06).
- The shifts fall below 150 K (B-08); strong interlayer exchange and a transport anomaly near this range are reported elsewhere (E-01, E-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The interlayer singlet and orbital-selective conclusions rest on one uncalibrated shift (B-05, B-06)

A Knight shift is a hyperfine coupling times a local susceptibility. Only the product is measured, at one temperature above the transition. The paper states that the outer apical p orbital hybridizes substantially with d3z2−r2 and concludes the susceptibility must be small; a page later it explains why this site has a smaller shift than the inner apical one by "the substantially weakened hybridization" at the longer bond. No calculation or K–χ analysis fixes the coupling, and there is no temperature dependence that would show a spin gap. The La2NiO4 shift shows that an apical site can couple strongly, but that is a different compound, and the paper's own account makes the transfer paths practically negligible at O(2). A weak or cancelling coupling, a small Pauli susceptibility of a nearly filled band, or an offsetting orbital term would give the same small number. The comparisons offered in support do not close the gap (I-5). Strong interlayer exchange from other probes and earlier work makes singlet-like behaviour plausible; this NMR result does not demonstrate it. The data support the narrower observation that transferred spin density at the outer apical oxygen is small compared with that at planar oxygen.

What would resolve it: K(T) at the apical sites from well above 150 K on aligned powder or crystals, with K–χ analysis or a calculated hyperfine tensor.

### 3.2 Major

#### I-2: The canted stacking does not fit the data it is meant to explain (D-07, D-08)

In the spin-spinless model Ia, half the inner-apical sites lie between two spinless Ni, where the fields of the canted moments cancel by symmetry. With the canting that gives 11 mT at La(1) (about 10°), the other half see about 25 mT and these see none, so about half the narrow line should survive. At 100 K only a few per cent remains. Second, the ±11 mT La(1) field comes from single-crystal NMR (ref. 19), where the splitting grows from about 150 K and shows no step near 115 K (arXiv:2402.03952v2, Fig. 2b, d). That is where this paper requires antiparallel collinear spins and no La(1) field. The paper's own La(1) width changes by only about 10 kHz from 120 to 100 K, though that alone is not decisive. The large-tiny version gives the other half only a field set by the tiny moment. Ref. 19 used an oxygen-inhomogeneous crystal and proposed a different magnetic structure, so its field may have another origin; either way it cannot be used as evidence of canting below 115 K.

What would resolve it: field simulations of each structure at O(1) and La(1), and La(1) spectra across 115 K on a crystal that also shows the O(1) loss.

#### I-3: The tilt of the moments needed for the DM mechanism is not shown (D-09)

The argument needs Ni moments tilted away from the a axis and takes this from θ ≈ 88.3° in ref. 16, which is not exactly 90°. θ is the angle of the La(2) internal field to the field-gradient axis, no uncertainty is given, and ref. 16 itself reads the value as favouring moments along a. With the DM vector also along a, collinear moments along a do not cant.

What would resolve it: a direct determination of the moment direction.

#### I-4: A lost line is not yet a new magnetic stacking (D-03)

What is seen is the disappearance of the inner-apical line. The text first calls broadening "most likely" and later says that observing a finite field "demonstrates the collapse" of antiparallel stacking. No field is measured, the missing weight is not located, and relaxation wipe-out, disorder around apical vacancies and a charge instability are not excluded. The claim holds as: the local environment or dynamics at O(1) changes between 120 and 100 K.

What would resolve it: relaxation-corrected integrated intensity and T2 at O(1) between 130 and 90 K.

#### I-5: The La2NiO4 comparison does not isolate interlayer coupling (B-03)

Ref. 24 reports total shifts of La2NiO4+δ with δ = 0.12–0.17 at room temperature, from local moments. The 0.35 % apical shift is there, but comparing raw shifts across different valence, moment size and bond length does not show that interlayer coupling causes the difference.

#### I-6: A reduced ordered moment does not imply singlets (E-02)

Ordered moments below the ionic value are expected in an itinerant or covalent spin-density wave. The neutron study cited for the value names competing interactions and, possibly, covalency and itinerancy.

## 4. Minor and cosmetic points

- The La2NiO4 example given for a negligible orbital shift is not in ref. 24, which reports none; the ruthenate of ref. 25 does support a small value (B-02).
- The fitted outer-apical weight is half the site count (1 : 0.5 : 0.5 : 4) although called reasonably close; no relaxation correction is made, so "nearly half" field-free is not measured (C-04).
- The quality-check NQR spectrum is not shown, and ref. 16 reports vacancy-related La sites in the reference material, not mentioned here (A-01).
- Calculated νQ differ from measured ones by up to about 40 %, with O(1) and O(3,4) reversed (A-03).
- The 160 K simulation misses intensity between 69.5 and 70.0 MHz (A-04).
- No T1 or T2 values are given (B-04).
- The attribution of the larger O(1) shift to bond length has no estimate (B-07); the shift drop below 150 K does not identify singlet growth (B-09).
- The canting argument through a reduced J⊥ rests on unestablished premises (E-03).
- Ambient-pressure data give no insight into the pairing orbital (E-05).
- The outer-apical line doubles in width between 100 and 20 K, which is not discussed (D-02).
- Ref. 28 is printed as Phys. Rev. B 100 (2024); the record is volume 110.

## 6. References

- Ref. 24 (Halat): supports in part; read in PubMed Central.
- Ref. 16 (Yashima): supports the stripe model and La data; does not support the tilt of the moments drawn from it. Read as arXiv v2.
- Ref. 19 (Zhao): its La(1) splitting appears at 150 K, against its use for canting. Read as arXiv v2.
- Ref. 25 (Kitagawa): supports in part. Read as arXiv v2.
- Refs. 12 and 26: support their uses. Ref. 12 has a correction whose text was not reached.
- Ref. 28: the record (abstract page on arXiv) gives Phys. Rev. B 110, not 100 [C-007].

## 7. Methods

Line assignment by pulse conditions and the symmetry use of planar-site broadening are sound. The gaps are the missing hyperfine calibration, no field calculation at O(1), hand-set intensity weights, no relaxation data, no uncertainties and no data statement.

## 8. What would settle the open questions

1. K(T) and χ(T), or calculated hyperfine tensors, for the apical sites (smallest set for I-1, with item 2).
2. K(T) well above 150 K to look for a gap.
3. O(1) integrated intensity and T2 across 115 K.
4. Simulated O(1) and La(1) spectra for each stacking model.
5. La(1) spectra across 115 K on single crystals of known oxygen content.
6. Direct determination of the moment direction.
7. δ, phase purity and NQR of the exchanged powder.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: three O sites assigned | established |
| C-01: planar O see a field below 150 K | established |
| C-03: a narrow O(2) line remains | established |
| C-05: consistent with a single stripe | established |
| C-07: antiparallel stacking above about 115 K | established |
| D-01: O(1) line disappears below about 115 K | established |
| D-02: in-plane order unchanged across TA | established |
| D-03: antiparallel stacking unstable below TA | established in part |
| B-05: small χ at O(2) shows interlayer singlets | not established |
| B-06: orbital-selective spin state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample quality after 17O exchange | 1 | Cannot Evaluate | Minor | High |
| A-02 | assignment of the three O lines | 1 | Supported | none | Medium |
| A-03 | measured against calculated νQ | 1 | Partially Supported | Minor | High |
| A-04 | simulation of the 160 K spectrum | 1 | Partially Supported | Minor | High |
| B-01 | shifts at 160 K | 1 | Supported | none | High |
| B-02 | orbital shift taken as negligible | 2 | Partially Supported | Minor | Medium |
| B-03 | comparison with La2NiO4 | 2 | Partially Supported | Major | Medium |
| B-04 | relaxation times | 1 | Cannot Evaluate | Minor | High |
| B-05 | interlayer spin singlet from the O(2) shift | 2 | Unsupported | Critical | Medium |
| B-06 | orbital-selective spin state | 2 | Unsupported | Critical | Medium |
| B-07 | why K(O1) exceeds K(O2) | 2 | Unsupported | Minor | Medium |
| B-08 | shift decrease below TSDW | 2 | Supported | none | Medium |
| B-09 | shift decrease ascribed to singlet growth | 2 | Unsupported | Minor | Medium |
| C-01 | planar O lines broaden | 1 | Supported | none | High |
| C-02 | internal field at planar O | 1 | Supported | none | Medium |
| C-03 | a narrow O(2) line remains | 1 | Supported | none | High |
| C-04 | intensity ratio against the site ratio | 1 | Partially Supported | Minor | High |
| C-05 | single-stripe order | 2 | Supported | none | Medium |
| C-06 | double stripe excluded | 2 | Supported | none | Medium |
| C-07 | antiparallel stacking above TA | 2 | Supported | none | High |
| D-01 | the O(1) line disappears | 2 | Supported | none | High |
| D-02 | in-plane order unchanged across TA | 2 | Supported | none | Medium |
| D-03 | antiparallel stacking not stable below TA | 3 | Partially Supported | Major | Medium |
| D-04 | La(1) field at most about 10 mT | 1 | Supported | none | Medium |
| D-05 | slipped stacking excluded | 2 | Supported | none | High |
| D-06 | ferromagnetic stacking excluded | 2 | Supported | none | High |
| D-07 | canted AFM explains O(1) and La(1) | 3 | Contradicted | Major | Medium |
| D-08 | canting gives a field at all O(1) sites | 2 | Contradicted | Major | High |
| D-09 | moments deviate from the a axis | 2 | Unsupported | Major | Medium |
| E-01 | J⊥ larger than J∥ | 1 | Supported | none | Medium |
| E-02 | reduced moment implies singlet | 2 | Unsupported | Major | High |
| E-03 | reduced J⊥ explains canting | 2 | Unsupported | Minor | Medium |
| E-04 | transport anomaly near TA | 1 | Supported | none | Medium |
| E-05 | insight into the orbital driving superconductivity | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Halat et al. 2016 | full_text | confirmed |
| C-002 | Yashima et al. 2025 | full_text | confirmed |
| C-003 | Zhao et al. 2025 | full_text | confirmed |
| C-004 | Kitagawa et al. 2007 | full_text | confirmed |
| C-005 | Chen et al. 2024 (RIXS) | full_text | confirmed |
| C-006 | Chen et al. 2026 (neutrons) | full_text | confirmed |
| C-007 | Wang et al. 2024 (record of ref. 28) | abstract | confirmed |

## Appendix C: Limits of this review

- The published JPSJ version was not read (publisher answered HTTP 403); findings apply to arXiv v1.
- Refs. 16, 19, 25, 12 and 26 were read as preprints. Findings I-2 and I-3 rest on the preprints of refs. 19 and 16.
- Supplementary material of refs. 19 and 24 was not read. The correction to ref. 12 was not read.
- Refs. 3–5, 7, 9, 13, 17, 27 and 29 were checked at most by record, not read.
- The field calculation uses point dipoles only; its zeros follow from symmetry, its magnitudes are estimates.
- Widths and intensities were re-read from plotted data points, without the underlying files.
- The O(1) field zeros assume the canting follows the stripe, as the paper's half-and-half La(1) pattern requires.
- No person has checked this review.
