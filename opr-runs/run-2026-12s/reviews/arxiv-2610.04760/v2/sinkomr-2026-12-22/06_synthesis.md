# Review of "Unveiling Symmetry Breaking and Orbital Degeneracy Lifting for Graphene Nanoelectronics"

| | |
|---|---|
| Paper | arXiv:2610.04760v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures C K-edge EELS from the buffer layer and the graphene layer above it on 6H-SiC(0001) and interprets the difference with site-resolved calculations. The measured difference is clear, and the picture of partial sp3 bonding at about a quarter of buffer carbons, with in-plane degeneracy lifted locally in the model, stands. What goes further is weaker: the agreement with simulation is qualitative and the 25:75 ratio is an input, the link from the calculated splitting to the measured spectrum is not quantified, and nothing measured or computed establishes an origin of the gap or a quantitative basis for devices. The main reason is that the conclusions beyond the layer contrast rest on calculations that are not tested against alternatives.

**In plain language.** The microscope shows that the carbon sheet touching silicon carbide behaves differently from the sheet above it. That is believable and expected from earlier work. The finer story about how electron orbitals split comes from computer modelling: it is plausible there, but the measurement does not show it directly. The claims about future transistors are not tested.

## 2. What the paper establishes

- The buffer layer's C K-edge differs from that of the graphene above it: weaker π* and σ* peaks and extra intensity below the σ* onset (B-01, B-06), seen in two plotted pairs, with layer-resolved maps (B-03, B-04).
- A bonded fraction near a quarter and partial sp3 rehybridisation with quenched π states at bonded sites are consistent with the model, the spectra and prior work (D-01, E-06, F-05).
- In the structural model, px/py degeneracy is lifted locally at non-bonded sites (F-06); this is a calculated result that the experiment does not resolve.
- The simulation reproduces the two main graphene peaks, the expected channel assignment and degenerate px/py in graphene (C-03, C-04, D-03); calculated trends for the buffer follow the data in direction (D-07, E-01, E-08).
- Local bond lengths and angles are reported clearly (Fig. 3c), and the angular weights recompute to 0.44 and 0.56.

## 3. Main problems

### 3.1 Critical

None. The abstract's central statement of interfacial bonding stands.

### 3.2 Major

#### I-1: The simulation is not shown to reproduce the buffer spectrum quantitatively (D-12)

The conclusion says the changes are "quantitatively reproduced". The calculated π* BL/GL height ratio is about 0.5 against about 0.8 measured (Fig. 3a,b), an overestimate the Results acknowledge; the 25:75 weighting is taken from the structural model and never varied; no residual or metric is given. "Qualitatively reproduced using the model's ratio" is supported. A ratio scan with residuals would settle it.

#### I-2: The out-of-plane simulation channel is not reconciled with dipole selection (C-02)

In a flat sheet, momentum transfer along the normal reaches only pz states [C-001]. The qoop curve has a sharp peak at 295 eV about 0.7 of its π* peak, while the paper's pz density of states there is about 0.2 of its π* value. This may be matrix elements or an axis or channel definition issue; the paper does not allow a decision, and the weighted spectra depend on it. Confidence Medium.

#### I-3: The link from px/py splitting to the measured shoulder is not quantified (E-05)

At the one site shown, one component reaches about 0.3-0.4 eV lower. No spectrum with the splitting removed is given, so its share of the measured shoulder is unknown. SiC signal mixing and C-Si pz states are untested alternatives for the shoulder.

#### I-4: The band-gap discussion rests on a sublattice argument and an outdated ARPES picture (F-02, F-03, F-04)

No sublattice analysis or gap is computed or measured; px/py are σ states. Well-ordered buffer layers show dispersing, gapped π bands in ARPES, and only less ordered ones show the non-dispersing states alone [C-002]. So the absence of dispersive π bands is not a general property and cannot serve as evidence of sublattice breaking. Ref. 45 states that the buffer lacks π orbitals, citing earlier ARPES, but its own data concern graphene above it [C-004]; ref. 46's abstract ties the gap to periodicity [C-003].

#### I-5: No quantitative basis for device tailoring is shown (F-07)

One interface is studied, no design variable is varied and no transport-relevant quantity is derived. The supportable statement is a qualitative orbital picture of this interface.

## 4. Minor and cosmetic points

- The CB spectrum is calculated, so it is not "direct spectroscopic evidence" of sp3 bonding (D-05).
- The simulation matches the buffer changes in direction, with π* loss overestimated (D-06).
- The 25:75 ratio is "consistent" with the data only in that no other was tried, and was not established by this comparison (D-10, D-11).
- The px/py splitting (about 0.3-0.5 eV) is shown at one site without site statistics (E-02).
- The three causes offered for the shoulder are not separated (D-09).
- Peak energies are about 2 eV above graphene C K values [C-006]; no calibration is described (B-02). Relative GL/BL comparisons are unaffected.
- "Comparable continuum" follows from the normalisation (B-05).
- The extra intensity appears from about 291 eV, not 288.5 eV (B-07); the calculated CNB excess is mainly above 290.5 eV (D-04).
- The pre-onset feature near 286 eV is at noise level (B-08).
- Screening, disorder, corrugation, core-hole and channeling attributions are untested (B-09, D-08, D-13).
- The SI argument that scattering near θE dominates is wrong: about 11% of the Lorentzian signal lies within θE (D-14).
- "Free-standing" for epitaxial capped layers (A-02); resolution not demonstrated (A-01).
- The weighted GL sum reproduces main peaks only (C-01).
- Non-local propagation and robustness across models are overstated (E-03, E-04); the pz bonding state is not plotted (E-07).
- Germanium mobility comparison not found in the preprint of ref. 1 (F-01).
- "Accessible only" to core-level spectroscopy, earlier resolution as the limit, and absence of prior theory are unestablished (F-08, F-09, F-10).
- Fig. S3 multiplicities need two on-axis sites (D-02). Fig. S10 caption says 1.47 Å where the panel shows 1.479 Å. The Fig. 1(b) caption calls the spectral map a HAADF image. The SI title differs from the main title.

## 6. References

Ref. 40 supports its use. Ref. 1 supports in part. Ref. 45 supports in part: it reports the buffer's lack of π states second-hand. Ref. 46 could not be judged beyond its abstract. Ref. 41 was confirmed by record only.

## 7. Methods

Layer-resolved monochromated EELS gives clear contrast. Missing: energy calibration, acquisition and repeat details, a signal-mixing test, a ratio scan, site statistics, ground-state electronic structure, and data or code availability. See 05_methods.md.

## 8. What would settle the open questions

No Critical finding; most decisive first:
1. Ratio scan and alternative models with residuals, including SiC reference mixing.
2. qoop for isolated flat graphene with stated polarisation axes.
3. Site-resolved px/py statistics and a shoulder simulation with the splitting removed.
4. Ground-state band structure with sublattice weights.
5. Energy calibration, difference spectra from several regions, data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: measured BL/graphene difference | established |
| D-12: 25:75 decomposition reproduces the changes | established in part |
| F-05: partial sp3 and quenched π at bonded carbon | established |
| F-06: in-plane degeneracy lifted (calculated, local; not resolved experimentally) | established |
| F-07: quantitative basis for device tailoring | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Energy resolution | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Specimen | 1 | Partially Supported | Minor | Medium |
| B-01 | BL differs from overlying graphene | 1 | Supported | none | Medium |
| B-02 | Peak energies of the graphene layer | 1 | Contradicted | Minor | High |
| B-03 | Excitonic resonance localised per layer | 1 | Supported | none | Medium |
| B-04 | Upper layers alike | 1 | Supported | none | Medium |
| B-05 | Continuum comparable | 1 | Partially Supported | Minor | High |
| B-06 | Weaker peaks in BL | 1 | Supported | none | High |
| B-07 | Extra intensity window | 1 | Partially Supported | Minor | High |
| B-08 | Pre-onset increase | 2 | Unsupported | Minor | Medium |
| B-09 | Cause of reduced intensity | 2 | Unsupported | Minor | Medium |
| C-01 | Weighted sum reproduces GL | 2 | Partially Supported | Minor | Medium |
| C-02 | Out-of-plane channel content | 2 | Partially Supported | Major | Medium |
| C-03 | Assignment of GL features | 1 | Supported | none | High |
| C-04 | GL in-plane degeneracy | 1 | Supported | none | High |
| D-01 | Quarter of carbon bonded | 1 | Supported | none | High |
| D-02 | Site reduction | 1 | Partially Supported | Cosmetic | Medium |
| D-03 | CNB channel decomposition | 1 | Supported | none | High |
| D-04 | Pre-σ* fingerprint in CNB | 2 | Partially Supported | Minor | Medium |
| D-05 | CB spectrum as evidence of sp3 | 2 | Partially Supported | Minor | High |
| D-06 | Simulation reproduces BL | 2 | Partially Supported | Minor | High |
| D-07 | Simulated π*-σ* separation | 2 | Supported | none | Medium |
| D-08 | Cause of the reduction | 2 | Unsupported | Minor | Medium |
| D-09 | Shoulder as combined effect | 2 | Unsupported | Minor | Medium |
| D-10 | Agreement supports 25% bonded | 2 | Partially Supported | Minor | High |
| D-11 | Ratio quantitatively established | 2 | Partially Supported | Minor | High |
| D-12 | Conclusion: decomposition reproduces changes | 2 | Partially Supported | Major | High |
| D-13 | Sources of discrepancy | 2 | Unsupported | Minor | Medium |
| D-14 | Angular weighting argument | 1 | Contradicted | Minor | High |
| E-01 | CB sites keep degeneracy | 2 | Supported | none | Medium |
| E-02 | Splitting at CNB sites | 2 | Partially Supported | Minor | Medium |
| E-03 | Non-local propagation | 2 | Partially Supported | Minor | Medium |
| E-04 | Robust across two models | 2 | Partially Supported | Minor | Medium |
| E-05 | Splitting feeds the measured shoulder | 2 | Partially Supported | Major | Medium |
| E-06 | Partial sp3 from pz distribution | 1 | Supported | none | Medium |
| E-07 | pz localised in bonding state | 2 | Partially Supported | Minor | Medium |
| E-08 | π bonding retained at CNB | 1 | Supported | none | Medium |
| F-01 | Cited gap and mobility | 1 | Partially Supported | Minor | Medium |
| F-02 | Sublattice symmetry and gap | 2 | Unsupported | Major | Medium |
| F-03 | No dispersive π bands | 1 | Contradicted | Major | Medium |
| F-04 | Insight into the gap | 2 | Unsupported | Major | Medium |
| F-05 | Partial sp3 and quenched π | 1 | Supported | none | High |
| F-06 | Lifted in-plane degeneracy | 2 | Supported | none | Medium |
| F-07 | Basis for transistor tailoring | 3 | Partially Supported | Major | Medium |
| F-08 | Only core-level spectroscopy | 2 | Unsupported | Minor | Medium |
| F-09 | Prior theory lacking | 2 | Cannot Evaluate | Minor | Low |
| F-10 | Earlier resolution too coarse | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. T. Titantah (arXiv:cond-mat/0310325) | full_text | confirmed |
| C-002 | M. S. Nevius et al. (arXiv:1505.00435) | full_text | confirmed |
| C-003 | M. N. Nair et al. (doi:10.1021/acs.nanolett.7b00509) | abstract | confirmed |
| C-004 | S. Y. Zhou et al. (doi:10.1038/nmat2003) | full_text | corrected |
| C-005 | J. Zhao et al. (doi:10.1038/s41586-023-06811-0) | full_text | confirmed |
| C-006 | D. Pacilé et al. (arXiv:0805.2269) | full_text | confirmed |
| C-007 | G. Radtke and M. Lazzeri (arXiv:2506.16166) | full_text | confirmed |
| C-008 | M. Conrad et al. (arXiv:1707.02232) | full_text | confirmed |
| C-009 | F. Varchon et al. (doi:10.1103/PhysRevLett.99.126805) | abstract | confirmed |
| C-010 | G. Nicotra et al. (doi:10.1021/nn305922u) | abstract | corrected |
| C-013 | C. Hébert et al. (doi:10.1016/j.ultramic.2006.04.030) | metadata | unverified |
| C-014 | Author Correction: Ultrahigh-mobility semiconducting epitaxial graphene on silicon carbide (doi:10.1038/s41586-026-11528-x) | full_text | confirmed |

## Appendix C: Limits of this review

Published versions of several sources were read as preprints; refs 46, 32 and Varchon by abstract only; refs 33, 34 and most background references were not read. Raw spectra, structures and FDMNES inputs were not available, so no calculation was rerun. Values read from figures carry about ±0.2 eV.
