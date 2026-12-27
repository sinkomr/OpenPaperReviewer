# Review of "High-harmonic generation along a structural phase transition in silicon"

| | |
|---|---|
| Paper | arXiv:2611.17516, version v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps high-harmonic generation (HHG) from silicon against Ga+ dose and reports a large rise in low-order yield, a plateau, laser annealing, and damage behaviour. The central observations hold: h5 rises by about three orders of magnitude and levels off, intense exposure irreversibly moves the response back toward that of crystalline Si, and etching and damage-threshold collapse set in together near 10^16 cm^-2. The interpretive claims are stronger than the evidence: recrystallisation has no structural confirmation, the swelling "correlation" is a shared saturation region, and the low-dose enhancement sits at the noise floor. One stated result, I^5 scaling of the fifth harmonic in crystalline Si, is contradicted by the plotted data, which follow about I^7.

**In plain language.** The researchers damaged silicon with a beam of gallium ions and then watched the light it emits under intense infrared laser pulses. Heavier damage makes it emit much more of some colours, and strong laser light can partly undo the damage. Those observations are convincing. Some of the explanations, and a few details, need more evidence.

## 2. What the paper establishes

- A rise of h5 and other low orders by orders of magnitude between about 2×10^13 and 2×10^14 cm^-2, then a plateau (B-03, B-04, B-05, C-03).
- Changed intensity scaling and a low-intensity shoulder that disappears at high intensity (C-02, C-06, C-08).
- Spectra below the critical dose that combine enhanced low orders with c-Si-like high orders (D-05); preferential excitation of the smaller-gap a-Si, which follows from established strong-field physics [C-001] though it is not measured here (D-08).
- Irreversible, time-dependent modification below the damage threshold, with low orders falling and high orders rising, and recovery of h5 polarization peaks (D-01, D-02, D-04, D-06).
- Damage thresholds that step down above 10^14 and collapse near 10^16, where etching starts (B-07, B-08, E-04, E-06); swelling of about 1 nm (E-02), implying a density deficit that matches the literature value [C-007] (E-03).
- Ga clusters in a laser-damaged lamella that are absent from an undamaged one (E-08). The EDX lamella design, with a sputtered carbon layer separating preparation Ga, is a sound control (A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Low-dose enhancement is not above the noise (B-01, B-02)

The c-Si h5 reference in Fig. 3a (about 105 counts) is at the unlabelled floor line of Fig. 4a, where the c-Si point at 205 GW/cm^2 is about 60 and lower-intensity points scatter at 400–500. A factor of 2–3 is within this spread, so the mid-gap-state explanation, hedged in §III but stated as fact in §VII, has no established effect to explain. Resolve with repeated, longer integrations and a stated floor.

#### I-2: Annealing and recrystallisation rest on optical signatures alone (D-03)

Hysteresis, spectra and polarization are consistent with recrystallisation of small pockets on the c-Si template, and polarization-resolved HHG does sense crystal symmetry. But h11 showed c-Si peaks before exposure, and no Raman, TEM or diffraction on an exposed spot is shown.

#### I-3: The chemical/structural separation is narrower than stated (D-09)

Ga stays in place (not re-measured) while the response moves toward c-Si, so structure dominating is reasonable where Ga is about 10^-4 of atoms. The plateau doses were not tested in this way. §VII ties the separation to regime 2; the abstract and §IV state it generally.

#### I-4: "Strong correlation" with swelling is a shared saturation (E-01)

h5 is already about 90–350 times c-Si where the step is only about 0.2–0.25 nm. Both level off near 2–3×10^14, within about a factor of two in dose. A linear-scale correlation would be high, but it does not show that the orders-of-magnitude enhancement follows the swelling. No error bars or correlation measure are given.

#### I-5: Porosity is inferred, not shown (E-09)

Deep oxygen and a rough surface are shown. The body says "suggests"; the abstract and conclusion state porosity as found. Voids need thickness or tomography evidence and control of air exposure.

#### I-6: The four-regime picture is established for regimes 2–4 only (F-01)

The categories come from the implantation literature. The data show rise, plateau and high-dose degradation; a distinct low-dose HHG regime depends on I-1.

## 4. Minor and cosmetic points

- C-01: the statement that c-Si h5 scales as I^5 is contradicted by Fig. 4a, where both the points above 230 GW/cm^2 and the authors' black guide line rise with a slope of about 7 (±0.5). It should be corrected; the shallower a-Si-rich scaling (C-06) only becomes more pronounced, and no abstract or §VII conclusion depends on it.
- D-05 (no finding): the dose of the Fig. 6 sample should be stated.
- A-04: the critical-dose citation could not be read (an order-of-magnitude estimate agrees).
- C-04, C-05: an optimum dose is plausible but not located.
- C-07, D-07: decoherence and order-by-region assignments are consistent but untested here.
- D-10: the regime is mixed multiphoton/tunnelling (γ about 1.1–1.6); priority could not be confirmed.
- D-11: annealing of buried structures was not tried.
- D-13, D-14: explanations of the threshold step and ionization at threshold are untested.
- E-05: linear etch rate rests on two doses.
- E-07: ref. 65 is on undoped Si and does not address doping-assisted melting.
- E-10: not all bright TEM features match Ga; imaging mode unstated.
- B-06: the Fig. 3 caption swaps "high-" and "low-order". C-09: ref. 61 shoulder not checkable.
- Outside the claim list: Fig. 3a's 1.8×10^13 point (about 900 counts) disagrees with Figs. 4a and 5a first-pass values (about 3.8×10^3) and matches the post-annealing branch (B-03). The text says "3×10^16" where the highest usable point is 2×10^16 (B-05).
- Fig. 4 uses panel letter (e) twice; ref. 36 is dated 2026 but was posted in 2025; refs. 14, 20 and 43 are incomplete.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 36 (same group) supports the a-Si interpretation and was read in full; it cites this paper for annealing, so it is not independent there. Ref. 70 supports its use. Refs. 65 and 28 support in part. Refs. 27, 45, 58 and 61 could not be read beyond abstract or record.

## 7. Methods

Sound: wide dose series, untreated control, TEM/EDX control lamella, density estimate. Gaps: no spot size, intensity uncertainty, error bars, repeats, noise floor definition, exposure history, AFM settings or data statement.

## 8. What would settle the open questions

1. Raman or TEM on annealed and adjacent unexposed spots (I-2).
2. Fresh-spot dose series below annealing onset, with repeats and floor (I-1, I-6).
3. Annealing and before/after spectra at more doses, with c-Si reference and Ga content (I-3).
4. AFM and HHG with error bars at more doses (I-4); void imaging (I-5).
5. The c-Si h5 fit with exponent, range and counts (C-01).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: giant enhancement of low-order harmonics | established |
| D-03: samples can be laser-annealed | established in part |
| D-05: mixed-phase spectra below critical dose | established |
| D-08: preferential deposition in a-Si | established (inferred from the gap, not measured) |
| D-09: structure dominates over chemistry | established in part |
| E-01: enhancement strongly correlated with swelling | established in part |
| E-06: damage sensitivity correlated with etching | established |
| E-08: damage forms Ga-rich nanoparticles | established |
| E-09: damage forms porosity | established in part |
| F-01: four dose regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dose range | 1 | Supported |  | Medium |
| A-02 | Ga depth | 1 | Supported |  | High |
| A-03 | CBED verification | 1 | Supported |  | Medium |
| A-04 | Literature critical dose | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Low-dose enhancement | 2 | Unsupported | Major | Medium |
| B-02 | Mid-gap state mechanism | 2 | Unsupported | Major | Medium |
| B-03 | Three-order rise | 2 | Supported |  | Medium |
| B-04 | Giant enhancement (abstract) | 2 | Supported |  | High |
| B-05 | Saturation | 2 | Supported |  | High |
| B-06 | Figure 3 order labels | 1 | Contradicted | Cosmetic | High |
| B-07 | LIDT above critical dose | 2 | Supported |  | Medium |
| B-08 | Very-high-dose drop | 2 | Supported |  | Medium |
| B-09 | Band gaps | 1 | Supported |  | Medium |
| C-01 | c-Si fifth-harmonic scaling | 2 | Contradicted | Minor | High |
| C-02 | Higher orders non-perturbative | 1 | Supported |  | High |
| C-03 | Higher maximum yield | 2 | Supported |  | High |
| C-04 | Optimal dose exists | 2 | Partially Supported | Minor | Medium |
| C-05 | Optimum near critical dose | 2 | Unsupported | Minor | Medium |
| C-06 | Changed power laws | 2 | Supported |  | Medium |
| C-07 | Origin of the slopes | 2 | Partially Supported | Minor | Medium |
| C-08 | Shoulder and collapse | 2 | Supported |  | High |
| C-09 | Prior c-Si shoulder | 1 | Cannot Evaluate | Cosmetic | Low |
| D-01 | Irreversible change | 2 | Supported |  | High |
| D-02 | Time evolution | 2 | Supported |  | High |
| D-03 | Laser annealing | 2 | Partially Supported | Major | Medium |
| D-04 | Spectral change | 2 | Supported |  | High |
| D-05 | Both phases in one spectrum | 2 | Supported |  | Medium |
| D-06 | Polarization recovery | 2 | Supported |  | Medium |
| D-07 | Which region emits which order | 2 | Partially Supported | Minor | Medium |
| D-08 | Preferential deposition | 2 | Supported |  | Medium |
| D-09 | Chemical versus structural | 2 | Partially Supported | Major | Medium |
| D-10 | First demonstration | 2 | Partially Supported | Minor | Low |
| D-11 | Buried-structure annealing | 2 | Unsupported | Minor | Medium |
| D-12 | Resilient a-Si | 2 | Supported |  | Medium |
| D-13 | Cause of abrupt threshold drop | 2 | Unsupported | Minor | Medium |
| D-14 | Ionization at threshold | 2 | Unsupported | Minor | Medium |
| E-01 | Yield and swelling correlation | 2 | Partially Supported | Major | Medium |
| E-02 | Swelling values | 2 | Supported |  | Medium |
| E-03 | Density reduction | 1 | Supported |  | Medium |
| E-04 | Onset of etching | 2 | Supported |  | High |
| E-05 | Linear etch rate | 2 | Unsupported | Minor | High |
| E-06 | Damage sensitivity and etching | 2 | Supported |  | Medium |
| E-07 | Doping and non-thermal melting | 2 | Unsupported | Minor | High |
| E-08 | Ga-rich nanoparticles | 2 | Supported |  | Medium |
| E-09 | Porosity | 2 | Partially Supported | Major | Medium |
| E-10 | Bright regions | 1 | Partially Supported | Minor | Low |
| F-01 | Four regimes | 2 | Partially Supported | Major | Medium |
| F-02 | Spectroscopic applications | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. N. Purschke et al., arXiv:2511.14678 | full_text | confirmed |
| C-002 | K. Werner et al., doi:10.1038/s41598-019-56384-0 | full_text | confirmed |
| C-003 | V. E. Nefedova et al., doi:10.1063/5.0047421 | full_text | confirmed |
| C-004 | P. Jürgens et al., doi:10.1021/acsphotonics.3c01436 | full_text | confirmed |
| C-005 | G. Vampa et al., doi:10.1364/OE.26.012210 | abstract | confirmed |
| C-006 | P. Suthar et al., doi:10.1038/s42005-022-01075-y | abstract | confirmed |
| C-007 | J. S. Custer et al., doi:10.1063/1.111121 | abstract | confirmed |
| C-008 | A. Claverie et al., doi:10.1063/1.341264 | abstract | confirmed |
| C-012 | M. Sivis et al., doi:10.1126/science.aan2395 | abstract | confirmed |
| C-013 | M. Tamura, doi:10.1007/bf00620733 | metadata | unverified |

## Appendix C: Limits of this review

- Values from figures were read or digitised by eye and pixel position (about ±20 % in counts, ±0.5 in slopes); no raw data were available.
- Refs. 27, 58, 61 (abstract only) and 45 (record only) were not read in full; ref. 27's supplement was not reached.
- Preprint versions were read for refs. 65, 28 and 70; the supplement of ref. 36 was not read.
- Benchmarks for several ad hoc checklist items are the reviewer's unverified judgement.
- References without identifiers were not record-checked.
- The absence of earlier work (D-10) rests on two web searches.
