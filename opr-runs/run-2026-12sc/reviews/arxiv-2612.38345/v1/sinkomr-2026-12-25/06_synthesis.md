# Review of "Spectroscopic evidence for spin-triplet p_z-wave superconductivity in K2Cr3As3"

| | |
|---|---|
| Paper | arXiv:2612.38345v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM and point-contact spectroscopy on K2Cr3As3 and concludes that it is a nodal spin-triplet p_z-wave superconductor. The data show a gap that survives to 14 T across the chains, vortices elongated along the chains, and a sub-gap maximum that sits at zero bias at high junction conductance. They do not establish the pairing symmetry. The main reason is that the sub-gap maximum, the key evidence, first appears at about +0.3 mV and moves to zero as the tip approaches, is absent in tunnelling, and has no control against impurity or contact origins (D-07).

**In plain language.** The authors pressed a fine metal tip onto a superconductor and saw a small bump in the current signal that they read as a fingerprint of an unusual kind of electron pairing. Their own plots show the bump starting away from where the theory puts it and appearing only when the tip is pushed close. The measurements are interesting, but other explanations remain open.

## 2. What the paper establishes

- A K-terminated cleaved surface with resolved chains, and Tc near 6.2 K (A-01 to A-04, A-06).
- A superconducting gap of about 0.85 meV with a V-shaped bottom, resolved along a line cut (B-01).
- A gap still visible at 14 T for fields across the chains, above the simple Pauli estimate, as bulk critical-field data would lead one to expect (B-04).
- Vortices elongated along the chains, with no zero-bias peak at the core examined (C-01, C-05).
- A zero-bias peak that emerges with increasing junction conductance (D-01) and stays over a range of high conductance, with a finely spaced conductance series that makes its evolution visible (D-02). It starts at finite bias, which matters for its interpretation (I-1).
- The cited calculations do favour p_z, and standard theory gives a midgap state for a sign change along the reflected path (D-04, E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The zero-bias peak is not shown to come from a p_z sign change (D-07, D-06)

In Fig. 4c the sub-gap feature first appears near GN = 0.2 (2e²/h) at about +0.2 to +0.3 mV and reaches zero only near 0.35-0.4. The text describes only a zero-bias peak emerging. A midgap state from a sign change is pinned at zero energy. It also should be strong in tunnelling [C-005], yet the tunnelling spectrum has a minimum at zero; the fit reproduces this by setting the chain-direction weight x to 0, then about 0.2 in contact. A rough single-channel estimate with x = 0.2 at GN = 0.13 would put G(0) near three times the background, against about 0.04 measured. The tip approaches along the normal of a face parallel to the chains, where specular reflection does not reverse kz. No temperature, field, repeat-contact or tip test is shown, although point-contact zero-bias peaks have known non-symmetry origins [C-011, C-012], and tip approach can move impurity states [C-013]. The paper suggests that tip approach settles a contact with more chain-direction transport, and that tilt and tip shape leave the injection direction unknown; a side contact could account for the absence in tunnelling, but none is demonstrated and it does not account for the finite-bias start. Even a genuine midgap state would not single out triplet p_z, since the singlet E'' functions in Table 1 are also odd in kz.

![Fig. 4c](figures/fig4c_crop.png)

*The in-gap ridge starts at positive bias near GN 0.2 and moves to zero. From Fig. 4c of Huang et al., arXiv:2612.38345v1; CC BY-NC-ND 4.0; cropped.*

#### I-2: The pairing symmetry and its topological consequences are not established (E-06, E-07)

No single observation fixes spin state or momentum dependence: the V shape does not show nodes (I-4), field survival does not show spin state (I-5), vortex anisotropy is expected for any state on an anisotropic metal, and the peak is open (I-1). Other work supports triplet or odd-parity pairing by other methods [C-002, C-015], so the conclusion may well be right; these data do not decide it. The claim of a coupled Kitaev-chain platform rests on the assignment, and no end or surface state is measured.

### 3.2 Major

#### I-3: The model does not fit the contact spectra quantitatively (D-05)

The text says the spectra are "quantitatively captured". At ±1.5 mV the measured contact curves are 0.73-0.78 and 0.56-0.58, the calculated ones 0.535 and 0.42; the calculation also has gap-edge peaks at ±0.75 mV that the data lack. No parameters are listed.

![Fig. 4e and 4f](figures/fig4ef_crop.png)

*Compare the levels at high bias and the peaks near ±0.75 mV. From Fig. 4e,f of Huang et al., arXiv:2612.38345v1; CC BY-NC-ND 4.0; cropped and stacked.*

#### I-4: A nodal gap is not demonstrated (B-03)

At half the gap energy the measured conductance is about 0.15-0.2 of normal; a simple line-nodal p-wave state gives 0.79. A small V under steep walls can arise from weakly weighted nodes or from nodeless anisotropy. No model is fitted.

#### I-5: Exceeding the Pauli estimate does not establish triplet pairing (B-05)

Only fields across the chains are used. The cited high-field study finds Pauli-limited behaviour along the chains and states that the anisotropy is inconsistent with triplet superconductivity [C-001]; the paper does not discuss this. A later Knight-shift study argues for a triplet state with d along c [C-002], which could account for that anisotropy, so triplet pairing is not excluded; the present field data, taken in one direction, do not test it. Spin-orbit, strong-coupling and multiband effects are not considered.

#### I-6: The coherence lengths and the orbital-limit argument fail (C-02, C-03)

The exponential fits have no stated form, background or uncertainty; the c-direction points alone would give about 24 nm. The implied Hc2 of 3.4 T is contradicted by the paper's own vortices at 12 T and gap at 14 T, and bulk data give about 37 T, orbitally limited [C-001]. The discrepancy points to the extraction, not to unconventional pairing.

#### I-7: The rejection of the chiral state targets a different state (E-04)

The cited px+ipy proposal has point nodes [C-002] and is not fully gapped. The vortex null is taken with the field across the chains, and competing spectra are not calculated for this geometry.

## 4. Minor and cosmetic points

- 2Δ/kBTc recomputes to 3.18, not 3.22 (B-02).
- The positive-bias vortex bound-state peak is only a shoulder (C-06); the quantum-limit reading has no energy scales (C-07).
- The explanation for smooth chains is untested and its cited precedent does not state it in the main text (A-05).
- The V shape and one-dimensionality add little to the case for p_z (D-03).
- UTe2 used a superconducting tip and the UPt3 study concludes singlet (D-08).
- Supplementary Figures 4b and 5 were not supplied (E-02, E-03).
- Eq. 2 appears to mean Δ(kz) = -Δ(-kz); the title of reference [48] is garbled; reference [28] is dated 2025 but first posted in 2024; reference [13] lacks an article number.

## 6. References

References [29] and [30] support their use. [25], [27], [43], [44] and [50] support it in part: in particular [25] argues against the triplet reading of the critical field. [48] and [49] were read only as abstracts (Phase 7). [36] was read only as an abstract and does not concern an orbital-limit estimate. Kong et al. (Phys. Rev. B 91, 020507; abstract read) [C-010] and point-contact artefact studies are not cited.

## 7. Methods

The gap, the field series and the conductance series are clearly presented. There is no methods section, data statement, fit specification, BTK parameter list or statement of how many crystals, contacts and vortices were measured. Controls for the point contact are absent.

## 8. What would settle the open questions

Smallest set for the Critical findings:

1. Repeat approach and retraction on several sites and tips, showing where the sub-gap maximum first appears.
2. Temperature and field dependence of the peak, contact-regime estimate, and a test for a superconducting tip.
3. Spectra on a surface or step edge normal to the chains, in tunnelling.
4. One stated model, including competing states (E', E'', f), fitted across the whole series.

Then: quantitative gap fits; low-field vortex lengths; field series along the chains; the supplement, methods and raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: V gap characteristic of nodes | established in part |
| B-04: gap persists to 14 T | established |
| B-05: Pauli violation supports triplet | established in part |
| C-01: elliptical vortices | established |
| D-01: zero-bias peak emerges | established |
| D-07: peak from p_z sign reversal | not established |
| E-06: nodal triplet p_z | not established |
| E-07: p-wave Kitaev-chain setting | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | — | High |
| A-02 | Chain spacing | 1 | Supported | — | High |
| A-03 | K termination | 1 | Supported | — | Medium |
| A-04 | Reconstructed K lattice | 1 | Supported | — | Medium |
| A-05 | Why the chain direction is smooth | 1 | Partially Supported | Minor | Medium |
| A-06 | Transition temperature | 1 | Supported | — | High |
| B-01 | V-shaped gap with in-gap states | 1 | Supported | — | High |
| B-02 | Gap size and ratio | 1 | Partially Supported | Minor | High |
| B-03 | Nodal order parameter | 2 | Partially Supported | Major | Medium |
| B-04 | Gap persists to 14 T | 2 | Supported | — | High |
| B-05 | Pauli violation and triplet pairing | 3 | Partially Supported | Major | High |
| C-01 | Elliptical vortices | 2 | Supported | — | Medium |
| C-02 | Coherence lengths | 2 | Unsupported | Major | Medium |
| C-03 | Orbital limit discrepancy | 3 | Contradicted | Major | High |
| C-04 | Comparison with UTe2 | 1 | Supported | — | Medium |
| C-05 | Bound states extend further along c | 1 | Supported | — | Medium |
| C-06 | Split peaks away from zero bias | 2 | Partially Supported | Minor | High |
| C-07 | CdGM quantum limit | 2 | Unsupported | Minor | Medium |
| D-01 | Zero-bias peak emerges | 2 | Supported | — | High |
| D-02 | Saturation and plateau | 1 | Supported | — | Medium |
| D-03 | Choice of the p_z state | 2 | Partially Supported | Minor | Medium |
| D-04 | p_z gives a zero-bias peak along the chains | 1 | Supported | — | Medium |
| D-05 | BTK fits quantitative | 2 | Contradicted | Major | High |
| D-06 | Mixing weight and tilt | 2 | Unsupported | Major | Medium |
| D-07 | Origin of the zero-energy peak | 3 | Unsupported | Critical | High |
| D-08 | Similar states in UTe2 and UPt3 | 1 | Partially Supported | Minor | Medium |
| E-01 | Calculations identify p_z | 1 | Supported | — | High |
| E-02 | Chiral state gives a broad peak | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | No edge states at step edges | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | Chiral p_x + ip_y disfavoured | 3 | Unsupported | Major | High |
| E-05 | Accessible temperature scale | 1 | Supported | — | Medium |
| E-06 | Nodal spin-triplet p_z established | 3 | Unsupported | Critical | High |
| E-07 | Intrinsic p-wave and Kitaev-chain platform | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Balakirev et al., Anisotropy reversal of the upper critical field at low temperatures and spin-locked superconductivity in K2Cr3As3, Phys. Rev. B 91, 220505 (2015), doi:10.1103/PhysRevB.91.220505 | full_text | confirmed |
| C-002 | Yang et al., Spin-triplet superconductivity in K2Cr3As3, Sci. Adv. 7, eabl4432 (2021), doi:10.1126/sciadv.abl4432 | full_text | confirmed |
| C-003 | Wu et al., Triplet pz-wave pairing in quasi-one-dimensional A2Cr3As3 superconductors, Phys. Rev. B 92, 104511 (2015), doi:10.1103/PhysRevB.92.104511 | full_text | confirmed |
| C-004 | Zhang et al., Revisitation of superconductivity in K2Cr3As3 based on the six-band model, EPL 113, 37003 (2016), doi:10.1209/0295-5075/113/37003 | abstract | confirmed |
| C-005 | Sengupta et al., Midgap edge states and pairing symmetry of quasi-one-dimensional organic superconductors, Phys. Rev. B 63, 144531 (2001), doi:10.1103/PhysRevB.63.144531 | full_text | confirmed |
| C-006 | Gu et al., Pair wave function symmetry in UTe2 from zero-energy surface state visualization, Science 388, 938 (2025), doi:10.1126/science.adk7219 | abstract | confirmed |
| C-007 | Bisset et al., Determining the superconducting order parameter of UPt3 using scanning tunneling microscopy (2025), arXiv:2512.15845 | abstract | confirmed |
| C-008 | Xu et al., Vortex-like excitations and the onset of superconducting phase fluctuation in underdoped La2-xSrxCuO4, Nature 406, 486 (2000), doi:10.1038/35020016 | abstract | confirmed |
| C-009 | Sharma et al., Observation of persistent zero modes and superconducting vortex doublets in UTe2, ACS Nano 19, 31539 (2025), doi:10.1021/acsnano.5c08406 | abstract | confirmed |
| C-010 | Kong, Bud'ko and Canfield, Anisotropic Hc2, thermodynamic and transport measurements, and pressure dependence of Tc in K2Cr3As3 single crystals, Phys. Rev. B 91, 020507 (2015), doi:10.1103/PhysRevB.91.020507 | abstract | confirmed |
| C-011 | Daghero and Gonnelli, Probing multiband superconductivity by point-contact spectroscopy, arXiv:0912.4858 (2009); Supercond. Sci. Technol. 23, 043001 (2010), arXiv:0912.4858 | full_text | confirmed |
| C-012 | Sheet, Mukhopadhyay and Raychaudhuri, Role of critical current on the point-contact Andreev reflection spectra, Phys. Rev. B 69, 134507 (2004), doi:10.1103/PhysRevB.69.134507 | full_text | confirmed |
| C-013 | Yang et al., Spectral visualization of excitonic pair breaking at individual impurities in Ta2Pd3Te5 (2026), arXiv:2601.01096 | full_text | confirmed |
| C-014 | Bao et al., Superconductivity in quasi-one-dimensional K2Cr3As3 with significant electron correlations, Phys. Rev. X 5, 011013 (2015), doi:10.1103/PhysRevX.5.011013 | full_text | confirmed |
| C-015 | Zhang et al., Evidence of p-wave pairing in K2Cr3As3 superconductors from phase-sensitive measurement (2024), arXiv:2408.07342 | abstract | confirmed |
| C-016 | Hu, Midgap surface states as a novel signature for d-wave superconductivity, Phys. Rev. Lett. 72, 1526 (1994), doi:10.1103/PhysRevLett.72.1526 | abstract | confirmed |
| C-017 | Kashiwaya and Tanaka, Tunnelling effects on surface bound states in unconventional superconductors, Rep. Prog. Phys. 63, 1641 (2000), doi:10.1088/0034-4885/63/10/202 | abstract | confirmed |
| C-018 | Xu et al., Coexistence of nontrivial topological properties and strong ferromagnetic fluctuations in quasi-one-dimensional A2Cr3As3, npj Comput. Mater. 6, 30 (2020), doi:10.1038/s41524-020-0294-9 | abstract | confirmed |
| C-019 | Liu et al., Intrinsic topological superconductivity with exactly flat surface bands in the quasi-one-dimensional A2Cr3As3 superconductors, Phys. Rev. Research 2, 033050 (2020), doi:10.1103/PhysRevResearch.2.033050 | abstract | confirmed |

## Appendix C: Limits of this review

Supplementary Figures 4 and 5 were not available. References [48] [C-016], [49] [C-017], [31] [C-018] and [32] [C-019] were read as abstracts only, as were several others; some were read only in relevant sections. Values from figures were read or digitized from the PDF. The estimate of the expected tunnelling peak is single-channel and ignores broadening. No raw data were available. Phase 7 verification was done in a separate context; it is also AI-assisted.
