# Review of "Electrostatically Stabilized Cavity-Induced Ferroelectricity"

| | |
|---|---|
| Paper | arXiv:2612.19695, version v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts Al split-ring terahertz resonators on an 85 nm SrTiO3 film and reports room-temperature ferroelectric-like switching inside the capacitive gaps, persistence that depends on the cavity resonance, in-plane atomic displacements in a non-resonant metal gap, and a model in which metal screening stabilizes polar order. The measurements show that a tip bias writes a hysteretic, hours-long electromechanical contrast inside some gaps and not on the bare film. They do not yet show that this is ferroelectric switching, or that resonance is what controls it. The main reasons are that charge-related explanations are not tested, and that the resonant and non-resonant examples also differ in gap width and geometry. The two temperature statements are stronger than the paper's Fig. 3 allows. No finding is rated Critical: each headline claim survives in a narrower form, and several controls are said to be in supplementary figures that were not available.

**In plain language.** The authors placed tiny metal antennas on a material that is normally not ferroelectric and found that an electric "write" leaves a lasting mark between the metal parts. That mark could be real switching of the material or could be trapped electric charge, and the tests that would tell these apart are not shown. The comparison meant to show that the antenna's resonance matters also changes the size of the gap.

## 2. What the paper establishes

- A lower-polariton dip is measured for the 2.3 THz cavity, and a two-oscillator model with the stated parameters gives η of about 0.6 (A-03, A-04; reproduced by the reviewer to about 0.1 THz).
- The tabulated mode volumes span the stated range (A-05).
- Butterfly loops and a 180° phase step are recorded in a resonant gap, with no comparable loop on bare film (B-02, B-03).
- Phase contrast is written in the 3 and 6 µm gaps and not on bare film at ±80 V (B-05).
- Written amplitude contrast is still visible after 2 h in two gaps, and not after 15–30 min in the other structures shown (D-01, D-02).
- A Raman excess near 69 cm⁻¹ is seen in the 3 µm gap (C-04).
- A single resonant mode shifts the soft-mode stiffness negligibly, consistent with a 1/N argument (F-01). In-plane polarization is favoured over out-of-plane in a thin film (F-03).
- The bare-film control shows that film-wide strain is not by itself enough to give the gap response (A-02).
- PFM amplitude is far lower above 300 K than at 294 K, and the Raman feature also weakens on heating (C-05, C-06).
- The bare-film comparisons and delayed imaging are sound parts of the design.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Ferroelectric switching is not separated from charging (B-01, B-05, D-01)

The evidence is PFM loops and poled contrast under 25–80 V tip bias on 85 nm STO. Such loops, post-poling contrast and relaxation also occur in non-ferroelectric films through charge injection and tip forces [C-001, C-002]. The bare-film null at ±80 V and the delayed imaging argue against the simplest transient charging, but not against charge held near metal. No AC-amplitude series, contact-KPFM or KPFM of written areas is shown. Fig. 3A,B show amplitude only, and the inner square is bright in one and dark in the other for the same nominal poling.

![Box-in-box amplitude images from four structures](figures/fig3a-d.png)

*Compare the inner squares of A and B; no phase images accompany them. From Fig. 3A–D of Halder et al., arXiv:2612.19695v1; cropped and resized.*

Established: a writable, persistent response in the gaps. Would resolve: cKPFM, AC-amplitude series, phase and surface-potential images of the written boxes over time.

#### I-2: Resonance is confounded with geometry (D-02, D-03)

Positive examples in Fig. 3 have 6 µm gaps; null examples have 1 µm gaps (a 7.6 THz cavity and a bare electrode pair). Gap, cell size and resonance change together, each case is one structure, and no image just after writing shows that the null devices were written. (Their shorter delay, 30 min against 2 h, does not weaken the nulls.) A 0.5 THz, 6 µm cavity and 5 µm electrodes are mentioned, with any data in the unavailable supplement; if they show no persistence with matched gaps, this issue would weaken. Would resolve: several devices with identical gap and electrode shape, tuned only through the inductive arm, with time series starting at writing.

#### I-3: The screening mechanism rests on an assumed instability and leaves out a conductor (F-02)

The model needs an effective intrinsic stiffness of −(2π × 5 THz)², taken from the TEM displacement, while the measured film soft mode is stable at 2.5 THz. Screening only reduces a penalty. The paper calls the model simplified and the mechanism plausible (p. 13), but the abstract states that the model shows it. The described stack has SrRuO3, a metal, under the whole film, including regions with no order, and Eq. (2) does not include it. A rectangular-block estimate (mine) gives about 2 THz (taking the quoted 6.7 THz as the value for a demagnetizing factor of 1) for the unscreened in-plane depolarization frequency of a 1 µm, 85 nm region, below the 4 THz quoted with screening; the supplementary expression is needed to reconcile them.

#### I-4: TEM displacements lack a stated local reference (E-01, E-02)

A uniform 17 pm offset is measured against a reference lattice from a neighbouring region, not stated to be relative to local Sr or O. The near-zero mean outside the gap does not test this if that image is referenced to its own surroundings. Scan distortion or reference extrapolation can give a uniform offset. Taken as Ti motion alone with Z* ≈ 7.3 [C-005] it corresponds to about 33 µC/cm², above the roughly 26 µC/cm² quoted for BaTiO3 [C-006] (a preprint table; conventions may differ). One specimen is shown, it is not a cavity, and its stack is labelled without SrRuO3.

#### I-5: Exclusivity and control-parameter conclusions outrun the data (C-03, F-05)

"Exclusively within the cavities" is not tested with Raman or KPFM on non-resonant metal, and the paper's TEM reports displacements in a non-resonant structure and under metal. The closing claim of cavity control inherits I-1, I-2 and I-3; the paper itself says the model does not explain the resonance dependence.

#### I-6: Surface-potential contrast is not shown to be independent of the electrodes (C-02)

No electrode outline or topography is overlaid on Fig. 2B, and its sign changes are of the kind metal edges at or just beyond the scan would give. The methods mention topography and three lift heights (pp. 28–29) but show neither.

## 4. Minor and cosmetic points

- C-05: the PFM amplitude is suppressed above 300 K, but about 80 % of the drop has happened by 298 K (Fig. 3E). Adsorbed water or tip contact could give such a step; p. 27 mentions cooling before measurement but not whether the 294 K value was recovered.
- C-06: the Raman feature falls about 17 % from 294 to 323 K and changes gradually from 4 K to 373 K, on a different gap from the PFM series; only the direction of the two changes agrees. The paper's conclusions do not rest on this link (pp. 10, 14).

![PFM amplitude and Raman spectra versus temperature](figures/fig3e-f.png)

*Left: the step occurs below 300 K. Right inset: the Raman peak changes gradually. From Fig. 3E–F of Halder et al., arXiv:2612.19695v1; cropped, placed side by side and resized.*

- A-02: the bare-film control answers film-wide strain; local strain from cracks or the Al structures, which could act on defect-related polar regions [C-003], is not mapped. The cited strain paper [C-004] could not be opened and is unverified.
- A-01: supplementary XRD/AFM not available; strain sign not given.
- A-03: no uncertainty on η; one resolved branch.
- A-04: the 1.4 THz lower polariton is not resolved in Fig. 1B.
- A-06: Table 1 vacuum fields do not follow from its frequencies and volumes; Table 1 gives 2.8 THz where the text gives 2.5 THz for the 6 µm resonant cavity.
- B-02: the bare-film phase does show hysteresis, without a butterfly loop.
- B-03: loop shape is not by itself diagnostic.
- B-04: maps unavailable; Fig. 1C phase steps (≈±12 V) lie below the quoted 15–24 V onset for d = 1 µm unless a different cavity was mapped.
- B-06: poling voltages are not thresholds.
- C-01: attribution of the potential contrast to bound charge is untested.
- C-04: one spectrum per gap; the 6 µm excess is modest.
- E-03: methods say Fig. 4D shows magnitudes; it shows signed components.
- F-04: barrier lowering is a hypothesis.
- Reference [42] is printed with a page range that looks like a journal number.

## 6. References

Refs [36]–[38] (read as arXiv preprints) report what the paper cites them for. [32] and [34] (abstracts) support their use; [46] (abstract) supports it in part, as an out-of-plane capacitor analogy. [31] could not be opened.

## 7. Methods

PFM lacks charge-discrimination tests; resonance controls are not matched; the SrRuO3 layer is inconsistently described across measurements; STEM displacement referencing is unspecified; Raman and PFM temperature data are on different gaps without reversibility checks; no data statement was found. Bare-film comparison, delayed imaging, Bose correction of Raman spectra and SEM bars on the temperature series are sound.

## 8. What would settle the open questions

Smallest set for the Major findings on the headline claims (there are no Critical ones), most decisive first:

1. Matched-geometry devices with f_LC varied only through the inductive arm, several of each, with time series (I-2).
2. cKPFM, AC-amplitude series and phase plus surface-potential images of written boxes (I-1).
3. Ti–Sr displacement maps from drift-corrected images of resonant, non-resonant and bare regions, with stack stated (I-4).
4. Eq. (2) derivation with SrRuO3 and real electrode geometry, checked against the measured soft mode (I-3).

Further: heating and cooling cycles near 295 K with Raman on the same gap (C-05, C-06); strain mapping (A-02); co-registered KPFM and topography (I-6); release of the supplement and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: room-temperature polarization switching | established in part |
| B-05: switchable polar domains in gaps | established in part |
| C-03: distortions exclusively within cavities | established in part |
| D-01: persistent domains in resonant structures | established in part |
| D-02: no persistence in bare or non-resonant structures | established in part |
| D-03: resonance dependence | established in part |
| E-01: aligned in-plane displacements | established in part |
| F-01: single mode cannot explain distortions | established |
| F-02: metallic screening can stabilize order | established in part |
| F-05: cavities as control parameters | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film relaxation and strain | 1 | Cannot Evaluate | Minor | High |
| A-02 | strain excluded as the origin | 2 | Partially Supported | Minor | Medium |
| A-03 | coupling strength | 2 | Partially Supported | Minor | Medium |
| A-04 | lower polariton resolved at both frequencies | 1 | Partially Supported | Minor | High |
| A-05 | mode volumes | 1 | Supported | none | Medium |
| A-06 | vacuum fields in Table 1 | 1 | Partially Supported | Minor | High |
| B-01 | room-temperature polarization switching | 3 | Partially Supported | Major | Medium |
| B-02 | no hysteresis outside cavities | 2 | Partially Supported | Minor | High |
| B-03 | loops in the resonant gap | 2 | Partially Supported | Minor | High |
| B-04 | nucleation bias grows with gap width | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | switchable polar domains in gaps | 3 | Partially Supported | Major | Medium |
| B-06 | poling voltage falls with gap width | 2 | Partially Supported | Minor | Medium |
| C-01 | surface potential and local polar order | 2 | Partially Supported | Minor | Medium |
| C-02 | contrast not from electrode edges | 2 | Unsupported | Major | Medium |
| C-03 | distortions exclusively within cavities | 2 | Partially Supported | Major | High |
| C-04 | Raman enhancement near 69 cm-1 | 2 | Partially Supported | Minor | Medium |
| C-05 | PFM amplitude falls above 300 K | 2 | Partially Supported | Minor | High |
| C-06 | Raman and PFM share a temperature dependence | 2 | Partially Supported | Minor | High |
| D-01 | persistent domains in resonant and quasi-resonant gaps | 3 | Partially Supported | Major | Medium |
| D-02 | no persistence in bare or non-resonant structures | 2 | Partially Supported | Major | Medium |
| D-03 | resonance dependence of persistence | 3 | Partially Supported | Major | Medium |
| E-01 | aligned in-plane displacements without resonance | 3 | Partially Supported | Major | Medium |
| E-02 | 17 pm mean Ti displacement | 3 | Partially Supported | Major | Medium |
| E-03 | what Fig. 4D histograms contain | 1 | Contradicted | Minor | High |
| F-01 | single cavity mode cannot account for distortions | 2 | Supported | none | Medium |
| F-02 | metallic screening can stabilize polar order | 2 | Partially Supported | Major | Medium |
| F-03 | in-plane favoured over out-of-plane | 1 | Supported | none | Medium |
| F-04 | barrier lowering by cavity coupling | 3 | Unsupported | Minor | Medium |
| F-05 | cavities as control parameters for ferroelectricity | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Balke et al., ACS Nano 9, 6484 (2015) | full_text | confirmed |
| C-002 | Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017) | full_text | confirmed |
| C-003 | Jang et al., PRL 104, 197601 (2010) | abstract | confirmed |
| C-004 | Haeni et al., Nature 430, 758 (2004) | metadata | unverified |
| C-005 | Ghosez et al., arXiv:cond-mat/9805013 | full_text | confirmed |
| C-006 | Azam et al., arXiv:2610.30210 | full_text | confirmed |
| C-007 | Ashida et al., PRX 10, 041027 (2020) | full_text | confirmed |
| C-008 | Latini et al., PNAS 118, e2105618118 (2021) | full_text | confirmed |
| C-009 | Curtis et al., PRR 5, 043118 (2023) | full_text | confirmed |
| C-010 | Štrkalj et al., PRL 123, 147601 (2019) | abstract | confirmed |
| C-011 | Rabuffetti et al., Chem. Mater. 20, 5628 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary text and figures S1–S34 were not available; several controls and the model derivation are only there.
- Ref. [31] was not reached (repository host refused by the network, publisher page unavailable). Background references without identifiers were not checked.
- Refs [36]–[38] and the Born-charge source were read as preprints.
- The listing-page abstract was not compared word for word with the PDF.
- Plot values were read by eye from 300 dpi crops; no raw data are available.
- Phase 7 was done in a separate context; its log is `07_verification.md`.
- No person has checked this review.
