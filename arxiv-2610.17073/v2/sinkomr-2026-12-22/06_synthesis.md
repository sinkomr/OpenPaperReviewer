# Review of "Non-volatile Orbital magnetoelectric effect in a two-dimensional electron gas"

| | |
|---|---|
| Paper | arXiv:2610.17073, v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that reversing a ferroelectric substrate polarization under a LaAlO3/EuTiO3/Ca-SrTiO3 interface changes the Ti orbital splitting (x-ray linear dichroism) and switches an orbital magnetic moment on Eu2+ (circular dichroism), which it attributes to orbital magnetization transferred from the electron gas. The remanent Ti XLD modulation holds up, mainly in the eg splitting, and agrees with an earlier study. The orbital-moment claims are not established. The single most important reason: they rest on the integral of a fluorescence-yield XMCD signal, for which the orbital sum rule is not established; no electron-yield or reference check is shown, and in some states the integral still drifts above the absorption edges. The proposed mechanism does not close either: the two-level model gives no orbital moment by symmetry.

**In plain language.** The authors show fairly convincingly that flipping an electric polarization changes how electrons on titanium atoms are arranged, and that the arrangement is kept when the voltage is removed. They also say it switches a small "orbital" magnet on europium atoms. The measurement used to infer that magnet is known to be able to mislead, and the check that would settle it was not shown. The theory offered to explain it does not produce such a magnet.

## 2. What the paper establishes

- Conducting, hysteretic interface with a ferroelectric-like transition in transport near 35 K (A-01, A-02, A-04, A-05).
- Ti 3d in-plane orbitals lie lower; fits are internally consistent (B-01).
- Remanent polarization modulates the Ti XLD and eg splitting in two sample types (B-05, B-06, B-07), supporting a ferroelectric-like conducting interface in the loose sense (B-09).
- The TFY Eu M4,5 XMCD integral is non-zero at 6 T (C-03) and separates clearly between +80 V and −80 V (C-13). The remanent contrast in Fig. 5c agrees with that of Fig. 5f. These are statements about the yield signal.
- Eu3+ explanations of the integral are reasonably excluded (D-02, D-03), and the authors' own tight-binding result that hybridization alone is far too small is reported as such (D-06).
- In-situ poling with transport and polarization monitoring during spectroscopy is a sound experimental design.

## 3. Main problems

### 3.1 Critical

#### I-1: The orbital moment is read from a fluorescence-yield integral that is not validated (C-04, C-14, E-04, A-07, C-10)

Sum rules are derived for absorption. For fluorescence yield no exact sum rules are established, and the radiative decay can depend strongly on polarization in late rare earths [C-001], though that source does not say so for Eu2+ specifically. Eu2+ 4f7 has L = 0 and an Eu2+ film analysed in electron yield gave zero orbital moment [C-002]. The paper shows no electron-yield, transmission or reference measurement for Eu XMCD, although electron yield was used for Eu XLD (SI Fig. S4) and for Eu XMCD in the earlier related study [C-003]. The authors' best reply is that a fixed yield error would cancel between states, and q changes far more than p. That supports a gate-dependent yield signal, but not its reading as an orbital moment, since gating could change the decay itself. What would resolve it: electron-yield or transmission XMCD on the same states, and a TFY Eu2+ reference analysed identically.

#### I-2: The q2DEG orbital magnetization and its transfer to Eu are not shown (D-09, E-02, D-07, D-10, D-05)

The abstract's central sentence concerns the q2DEG, but the only q2DEG-species magnetic data are one unpoled Ti spectrum (E-02); the paper itself says Eu XMCD cannot measure the q2DEG magnetization. The transfer argument fails at each step. The tight-binding 4f moment is below 0.02 µB (Fig. 6c). The two-level model couples 4f7 (L=0) to a total-L=5 state by an axial potential without field or spin-orbit coupling; only M=0 mixes, so ⟨Lz⟩ = 0 and Eq. (3) reports a configuration weight times 3, not a moment (D-07). The Eu change of 0.135 µB/Eu over 1.31e15 Eu/cm² (assumed a = 3.905 Å) against 1e13 added carriers/cm² would need about 18 µB per carrier. The Ti-3d and Eu-5d curves are alike in shape, but only about 0.02 µB of the Eu-5d value follows filling (D-05). The carrier estimate tests literal transfer only and is not decisive alone. The fit range 0.25–0.4 µB uses free parameters (D-10). What would resolve it: Ti XMCD in both states, Eu L-edge data for 5d, and a multiplet calculation of ⟨Lz⟩.

### 3.2 Major

#### I-3: The XMCD integrals depend on baseline and limits, and the loop is not repeated (C-06, C-07, C-08, C-11)

Read from Fig. 5c (pixels, about ±0.01 in the ratio 2q/(5p−3q)), the P↓ integral is null at the 1189 eV upper limit, where P↑ is about 0.06; at 1165 eV the values are about 0.07 and 0.10. The paper sets its limit above 1189 eV, but the P↓ and −80 V integrals have not levelled off there. The remanent contrast agrees with Fig. 5f (about 0.06), but the absolute values are 0.02 to 0.04 below the plotted points; background choice could explain much of this. One loop, no repeats. The ±80 V contrast is the most robust part. Resolution: repeated poling cycles with flat post-edge integrals, and a table linking spectra to points.

#### I-4: Alternatives are not all excluded (D-04)

"Experimental artifacts" are said to be excluded. Drain-current effects, self-absorption and the pre-edge line are addressed, and Eu3+ explanations are reasonably excluded. Yield distortion, post-edge baseline, energy drift and a non-ferroelectric control are not tested.

#### I-5: Ferroelectric reversal and band filling are overstated (B-08, B-10)

The Ti dipole changes size but not sign, so reversal of the interfacial component is not observed. No Hall data per state show a Lifshitz transition. The narrower statement (two remanent values of the Ti distortion) survives.

#### I-6: Magnetoelectric coupling is weaker than stated (E-03)

A gate-history dependence of Eu dichroism is seen; directness and a change of q2DEG moments are not shown. Transport evidence for coupling was reported earlier [C-003].

## 4. Minor and cosmetic points

- B-02: below Tc only the eg splitting clearly grows (as p.5 says); the LAO/ETO t2g fit falls from 59 to 45 meV (about 1.6 combined errors).
- C-09: the few-percent spin change is in the sum-rule values, but it comes from the −3q term while p moves the other way.
- C-12: in Fig. 5e the higher-statistics spin moments (blue, P↑, 1.60 µB; cyan, P↓, 1.53 µB) are reversed relative to the loop labels; Fig. 5f agrees with the labels, so a colour slip is likely.
- D-01: the legend and caption of SI Fig. S4 swap colours; the Eu XLD statement holds with the caption's assignment, from one pair of spectra.
- A-03: conductance, not carrier density, is shown for the two states.
- A-06: repeated loops are asserted, not shown.
- B-03, B-04: XLD integrals lack uncertainty; Eq. (1) equates a population ratio with a negative quantity.
- C-02: the Eu3+ site is asserted.
- C-05: Ti moment has no error; an earlier study of the non-ferroelectric stack quotes about −0.05 µB/Ti opposite to the field [C-005].
- C-15: no 0.1 T data.
- C-16: error bars do not match Fig. S2; both orbital histograms are labelled −80 V.
- D-08: the SI parameter condition gives 0.75 µB in Eq. (3), not 0.6; SI Note 5 prints a formula half the size of Eq. (3).
- E-01: non-volatile electrical switching of orbital magnetization was reported in an orbital Chern insulator [C-004].
- E-05: ref. [36] reports no Rashba system [C-006].
- Cosmetic: placeholder supplement URL; growth and transport methods referred to the SI are not in it.

## 6. References

[11] supports the XLD statements. [33] supports hybridization and spin polarization, not orbital transfer. [36] does not support the sentence citing it. Other references were checked at record level only or not at all; ref. [1] has a published corrigendum (doi:10.1038/nature04773) [C-007]; only its record was checked.

## 7. Methods

XLD with in-situ poling is largely sound (two sample types, earlier agreement). The XMCD analysis shows its pre-edge sensitivity, a good practice, but lacks validation of the yield mode, post-edge convergence, repeats and a control. No data or code statement. The theory reports its negative tight-binding result, but the two-level model is not valid for an expectation value.

## 8. What would settle the open questions

1. **(Resolves Critical)** Eu M4,5 XMCD in TEY or transmission for P↑, P↓ and ±80 V, several cycles. Equal and zero q would falsify the orbital switching.
2. **(Resolves Critical)** The same TFY analysis on an Eu2+ reference.
3. **(Resolves Critical)** A multiplet calculation with field and spin-orbit coupling giving ⟨Lz⟩, and a moment budget against the carrier change.
4. Ti XMCD in both remanent states.
5. Gate sequence on LAO/ETO/STO as a control.
6. Flat post-edge integrals; table of p, q, r per point; corrected Fig. 5e and S4 labels.
7. Hall analysis per state.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-02: switching of q2DEG orbital magnetization | not established |
| B-06: polarization controls Ti splitting and occupancy | established |
| B-09: ferroelectric-like metallic state | established |
| C-14: switching of the Eu2+ orbital moment | not established |
| C-04: sizeable Eu2+ orbital moment | not established |
| D-09: transfer via Eu-5d/4f hybridization | not established |
| E-03: direct magnetoelectric coupling | established in part |
| E-04: spectroscopic evidence of FE control of orbital magnetism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Onset of ferroelectricity in transport | 1 | Supported | none | Medium |
| A-02 | Carrier density and its anomaly | 1 | Supported | none | High |
| A-03 | Polarization changes density and conductance | 2 | Partially Supported | Minor | High |
| A-04 | Hysteresis direction excludes trapping | 1 | Supported | none | Medium |
| A-05 | Switching voltage | 1 | Supported | none | Medium |
| A-06 | Reproducibility of remanent states | 1 | Unsupported | Minor | High |
| A-07 | TFY is reliable under gate | 2 | Partially Supported | Major | Medium |
| B-01 | Sign of crystal-field splitting | 1 | Supported | none | Medium |
| B-02 | Splitting grows below Tc in t2g and eg | 2 | Partially Supported | Minor | High |
| B-03 | XLD integral shows more xz,yz occupation | 2 | Partially Supported | Minor | Medium |
| B-04 | Sum-rule formula for occupancy | 1 | Partially Supported | Minor | Medium |
| B-05 | Spontaneous state is P-up | 1 | Supported | none | Medium |
| B-06 | Non-volatile control of Ti splitting and occupancy | 2 | Supported | none | Medium |
| B-07 | Larger eg splitting in P-down | 1 | Supported | none | Medium |
| B-08 | Interfacial dipole component reverses | 2 | Partially Supported | Major | Medium |
| B-09 | Ferroelectric-like metallic state | 2 | Supported | none | Medium |
| B-10 | P-up reaches the multiband regime | 2 | Unsupported | Major | Medium |
| C-01 | Saturated Eu2+ spin moment | 1 | Supported | none | Medium |
| C-02 | Origin of the Eu3+ fraction | 1 | Unsupported | Minor | High |
| C-03 | Measured XMCD integral is non-zero | 1 | Supported | none | High |
| C-04 | Large Eu2+ orbital moment | 3 | Unsupported | Critical | Medium |
| C-05 | Ti orbital moment | 2 | Partially Supported | Minor | Medium |
| C-06 | Remanent-state XMCD modulation | 2 | Partially Supported | Major | Medium |
| C-07 | Integral rises with gate, near zero in P-down | 2 | Partially Supported | Major | Medium |
| C-08 | Hysteresis loop of the Eu moments | 2 | Partially Supported | Major | Medium |
| C-09 | Spin moment changes with gate | 2 | Partially Supported | Minor | Medium |
| C-10 | Orbital moment varies by more than half | 3 | Unsupported | Major | Medium |
| C-11 | Integral null in P-down, finite in P-up | 2 | Partially Supported | Major | Medium |
| C-12 | Higher-statistics points in Fig. 5e,f | 1 | Contradicted | Minor | High |
| C-13 | Contrast larger under ±80 V | 1 | Supported | none | Medium |
| C-14 | Non-volatile switching of the Eu2+ orbital moment | 3 | Unsupported | Critical | Medium |
| C-15 | Orbital signal at 0.1 T | 2 | Unsupported | Minor | High |
| C-16 | Origin of the error bars | 1 | Contradicted | Minor | Medium |
| D-01 | Eu XLD anisotropy excludes a structural origin | 1 | Partially Supported | Minor | Medium |
| D-02 | Van Vleck Eu3+ excluded | 1 | Supported | none | Medium |
| D-03 | Exchange-enhanced Eu3+ excluded | 1 | Supported | none | Medium |
| D-04 | Artefacts and trivial origins excluded | 3 | Partially Supported | Major | High |
| D-05 | Ti-3d and Eu-5d moments rise alike | 2 | Partially Supported | Major | Medium |
| D-06 | Hybridization alone is too small | 2 | Supported | none | Medium |
| D-07 | Two-level model gives a 4f orbital moment | 3 | Contradicted | Major | High |
| D-08 | Parameter condition for 0.6 µB | 1 | Contradicted | Minor | High |
| D-09 | Orbital moment transferred to Eu via 5d-4f hybridization | 3 | Unsupported | Critical | High |
| D-10 | Parameters reproduce the experiment | 2 | Unsupported | Major | High |
| E-01 | Novelty of non-volatile orbital control | 2 | Contradicted | Minor | Medium |
| E-02 | Switching of the q2DEG orbital magnetization | 3 | Unsupported | Critical | High |
| E-03 | Direct magnetoelectric coupling | 2 | Partially Supported | Major | Medium |
| E-04 | Spectroscopic evidence of FE control of orbital magnetism | 3 | Unsupported | Critical | Medium |
| E-05 | Comparison with VI3 | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | van Veenendaal and Benoist, arXiv:cond-mat/9703077 | full_text | confirmed |
| C-002 | Schumacher et al., arXiv:1409.4272 | full_text | confirmed |
| C-003 | Bréhin et al., arXiv:2206.03843 | full_text | confirmed |
| C-004 | Polshyn et al., arXiv:2004.11353 | abstract | confirmed |
| C-005 | Di Capua et al., arXiv:2109.06138 | full_text | confirmed |
| C-006 | Hovančík et al., arXiv:2210.11278 | full_text | confirmed |
| C-007 | Ohtomo et al., corrigendum, doi:10.1038/nature04773 | metadata | unverified |

## Appendix C: Limits of this review

- Raw spectra are not available; integrals and ratios were read from published figures (pixel measurement at 400 dpi). Line thickness limits the reading to about ±0.01 in the ratio; the unknown background and integration limit add more (roughly ±0.02 at −80 V, from SI Fig. S1).
- "full_text" sources were opened as preprints and read in the relevant passages, not cover to cover.
- The fluorescence-yield argument rests on atomic theory [C-001] (a 1997 preprint treating rare earths generally, with its numerics cited from other work), not on a direct TFY/TEY comparison for Eu2+; none was found. Confidence for C-04 and C-14 is therefore Medium. Some publisher and repository hosts were blocked by the session's network policy.
- Most paper references were not opened; references [9], [26] and others were not record-checked.
- Growth and transport methods are absent from the supplement.
