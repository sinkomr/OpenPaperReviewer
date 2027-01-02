# Review of "Fractional High-Chern Insulator in Twisted Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2512.21612v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports transport in twisted bilayer graphene on rhombohedral tetralayer graphene. The integer physics is well supported: Hall steps at h/4e² and h/3e² at ν = 1 and hysteretic quantized states with |C| up to 7 near ν = 3. The headline fractional Chern insulator with C = 7/3 at ν = 2/3 is not established. The Hall resistivity only peaks near 3h/7e² while ρxx stays at 3-5 kΩ. Taking the plotted values as resistivities, the Hall conductivity is about 1.9-2.2 e²/h rather than 7/3 (2.33); if they are unconverted bar resistances it comes closer to 7/3, but the longitudinal conductivity stays well above zero. The activation gaps shown are 12-32 times smaller than the one quoted in the text, and the fan-diagram slope does not single out 7/3. There is a reproducible anomalous Hall feature in three devices that deserves follow-up.

**In plain language.** The authors stacked thin carbon layers with a small twist and measured how electricity flows sideways and forwards. Several whole-number "quantized" effects show up clearly. The most striking claim, a fraction-valued version, rests on a signal that reaches the expected number only at a peak while the sample still resists current strongly. It may be real, but these data do not yet show it.

## 2. What the paper establishes

- A new moiré platform with five characterized devices (A-01), whose continuum and Hartree-Fock models give C = 4 and 3 bands (A-03, A-05).
- Quantized anomalous Hall steps with C = 4 and C = 3 at ν = 1, switched by displacement field and reproduced in a second device (B-01, B-03).
- Hysteretic states near ν = 3 reaching h/Ce² for |C| = 1-7 with small ρxx (C-01, C-02, C-03), scan-history-dependent sign switching (C-05), a set of Chern numbers wider than that of the closest cited report (C-04), and an unusual rise of ρxy on warming for C = 5-7 in two devices (C-08).
- A ρxy maximum, a shallow ρxx dip and hysteretic anomalous Hall loops at ν = 2/3 in three devices from two stacks (D-01, D-05). The peak values lie close to 3h/7e² (D-03).

Done well: replication across devices, fixed-point hysteresis loops for each integer state, stated symmetrization formulae, and a plain statement that other mechanisms are not ruled out.

## 3. Main problems

### 3.1 Critical

#### I-1: The C = 7/3 fractional Chern insulator is not established (D-02, D-08, D-03, D-04, D-06, D-07, F-02)

**No plateau.** ρxy reaches 10.9-11.1 kΩ (3h/7e² = 11.06 kΩ) only as a maximum in ν (Fig. 4g-i) and in D (ED Fig. 3g). A similar peak near 10.7 kΩ appears close to ν = 1 in Fig. 4g, where no such fraction is claimed.

**ρxx is not small.** Calculation from values read off Fig. 4g-i (reading ±0.2 kΩ), σxy = ρxy/(ρxx²+ρxy²), assuming the plotted ρxx is a sheet resistivity:

| Device | ρxy (kΩ) | ρxx (kΩ) | σxy (e²/h) | σxx (e²/h) |
|---|---|---|---|---|
| D2 | 10.9 | 3.2 | 2.18 | 0.64 |
| D1 | 11.0 | 3.9 | 2.09 | 0.74 |
| D5 | 11.1 | 5.4 | 1.88 | 0.92 |

The paper draws the contacts (ED Fig. 1d,f) but does not say how resistivity was obtained, and uses both "resistivity" and "resistance". In ED Fig. 1d the probe spacing looks about twice the channel width (rough measurement). If the plotted values were unconverted resistances with that ratio, σxy would be about 2.2-2.3 and σxx about 0.3-0.5 e²/h. σxy alone therefore does not exclude 7/3; the remaining dissipation and the missing plateau do not depend on this.

**Field dependence and accuracy.** At zero field ρxy is 0.66, 0.78, 0.95 of 3h/7e² (D2, D1, D5). The stated accuracy above 98% for B > 200 mT is not met: 0.2-0.29 T averages are 95% (D2) and 97% (D1) (Fig. 4j,k).

**Slope.** Only guide lines are drawn. Tracing the ridges gives C ≈ 2.0-2.3 from ρxy and 1.9-2.3 from the ρxx minima of D1, the quantity the Methods say is fitted: compatible with 7/3 and with 2.

**Gap.** ED Fig. 8c,f give 0.016 and 0.041 meV at 0.1 T; the text quotes about 0.51 meV at 0.3 T, possibly from a supplement not available here. Yet at 0.3 T the Hall signal in ED Fig. 8d already drops from about 0.97 to 0.77 of 3h/7e² between 0.03 and 0.3 K, far below the 5.9 K that 0.51 meV corresponds to. The ρxx dip disappears by about 0.5 K.

![Linecuts at fractional filling for three devices](figures/fig4ghi.png)

*ρxy (blue) peaks near 3h/7e² without flattening, while ρxx (red) stays at several kΩ. From Fig. 4g-i of Li et al., arXiv:2512.21612v2; cropped and enlarged.*

![Arrhenius fits at fractional filling](figures/edfig8cf.png)

*The fitted lines cover a narrow range and give gaps far below 0.5 meV. From ED Fig. 8c,f of Li et al., arXiv:2512.21612v2; cropped.*

The claims that the state is beyond all known theory (D-08) and opens fractional excitations and anyons (F-02) depend on it. Reports of FQAH states in graphene use ρxy plateaus with ρxx dips as the standard [C-003].

**Resolution.** σxy and σxx with stated geometry, a plateau in ν and D at lower temperature or with better contacts, and fitted slopes with uncertainties.

### 3.2 Major

The other Major findings belong to I-1: the accuracy and peak statements (D-03, D-04), the slope (D-06), the activation gap (D-07) and the claim about fractional charges and anyons (F-02). F-02 survives in a narrower form: a new high-Chern platform with an anomaly at ν = 2/3; no charge or statistics is measured.

## 4. Minor and cosmetic points

- C-09, C-10: the anomalous-Hall-crystal reading fits C = 5 but not C = 6, 7. Full melting to |C| = 4 would give ρxy/(h/Ce²) = 1.25, 1.50, 1.75; ED Fig. 6 shows about 1.21, 1.25, 1.27 (σxy about 4.1, 4.7, 5.4 e²/h). The paper already calls this evidence far from conclusive; a probe of charge order would test it.
- C-04: ref. 39 already reports C = 3, 5, 6, 7, including incommensurate C = 5-7 [C-001]. The wider set here holds, but the paper should state the difference.
- E-01: the first proposed mechanism fails state counting. √3×√3 subbands each hold 1/3 electron per moiré cell, so ν(2) = 1/3 fills the second completely (integer σxy), and a 1/3-filled subband would need total ν = 4/9. The paper offers it only as a possibility.
- A-04: the paper's own scaling (ΔU = 3.25 meV at 0.18 V/nm) puts ΔU = 15.35 meV at 0.85 V/nm, not 0.78; observed about 0.74.
- A-07: captions give 10 mK, Methods a 30 mK base temperature.
- B-02: ρxx of the C = 3 state is about 0.5-2 kΩ in places, not vanishing.
- F-01: ref. 33 already reports evidence for a fractional state in a C = −3 band [C-002].
- C-06: the magnetization-reversal mechanism is not tested.
- E-02: the valley-entangled state is a trial construction; the Methods energy function has a factor-of-2 slip in its cross term.
- A-02, A-06, B-04, B-05, C-07, C-11: rest on the supplement, which was not available.
- Labels: ED Fig. 3g shows "7h/3e²" for 3h/7e²; ED Figs. 4 and 5 captions cross device names D1 and D2.

## 6. References

Ref. 39 supports the existence of high-C states and bears on priority [C-001]. Ref. 33 reports a high-C fractional candidate with a large Rxx [C-002]. Ref. 16 gives the plateau-and-dip standard [C-003]. Refs 24 and 23 give high-C fraction series for model bands and mostly bosons [C-004] [C-005]; they are not a survey that could show a state lies beyond all theory. Other references were not opened.

## 7. Methods

Device replication and symmetrization are sound. The gaps are the unstated resistivity geometry at ν = 2/3, the absence of fit data and uncertainties for fan slopes and gaps, and no source data or supplement with the arXiv version.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1 and 2.

1. State the Hall-bar geometry and give σxx, σxy at ν = 2/3 against ν, D, B and T.
2. Show a plateau with ρxx falling toward zero, in a better-contacted or lower-temperature device.
3. Release fan-diagram points and fits, and Arrhenius data at 0.1 and 0.3 T.
4. Probe charge order for the C = 5-7 states.
5. Exact diagonalization of the projected model at ν = 2/3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new moiré system | established |
| B-01: C = 4 and 3 at ν = 1 | established |
| C-01: plateaus to h/7e² | established |
| C-03: \|C\| = 1 to 7 | established |
| C-04: unprecedented richness | established, against the closest cited report |
| D-02: FCI with C = 7/3 | not established |
| D-08: beyond all known theory | not established |
| F-02: beyond Landau-level basis, anyon platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | In this work, we investigate a new type of … | 1 | Supported | none | High |
| A-02 | The twist angles are inferred from the carrier density … | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | As ∆U increases, the band undergoes a topological transition … | 2 | Supported | none | Medium |
| A-04 | See Fig. 2c, there is indeed a transition between … | 2 | Contradicted | Minor | High |
| A-05 | At ν = 1, we find a fully spin-valley … | 2 | Supported | none | Medium |
| A-06 | The phase diagram is asymmetric under positive and negative … | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Low-temperature transport measurements were performed in a dilution refrigerator … | 1 | Contradicted | Minor | High |
| B-01 | Notably, this state at v = 1 can be … | 2 | Supported | none | High |
| B-02 | Both states exhibit vanishing ρxx with ρxy quantized to … | 1 | Partially Supported | Minor | Medium |
| B-03 | Both states follow the Středa formula and persist at … | 2 | Supported | none | Medium |
| B-04 | The C = 4 state shows an unprecedentedly high … | 3 | Cannot Evaluate | Minor | Medium |
| B-05 | Such C = 4 and C = 3 Chern … | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | A series of Hall plateaus with \|ρxy\| = h/e2, … | 2 | Supported | none | Medium |
| C-02 | Figures 3d-j display the corresponding magnetic hysteresis loops for … | 2 | Supported | none | Medium |
| C-03 | We discover an unprecedented richness of quantum anomalous Hall … | 2 | Supported | none | Medium |
| C-04 | We discover an unprecedented richness of quantum anomalous Hall … | 2 | Supported | none | Medium |
| C-05 | This behavior reflects a first-order transition between competing valley-polarized … | 2 | Supported | none | Medium |
| C-06 | The two components compete as the carrier density is … | 2 | Unsupported | Minor | Medium |
| C-07 | determined the energy gaps, ranging from D ~ 0.25 … | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | the states with C = 5, 6 and 7 … | 2 | Supported | none | High |
| C-09 | thermal fluctuations first weaken and melt the CDW (AHC) … | 3 | Partially Supported | Minor | Medium |
| C-10 | These observations support a picture where the high-Chern states … | 3 | Partially Supported | Minor | Medium |
| C-11 | increasing the excitation current, which effectively raises the electronic … | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | Near v = 2/3, clear local minimums in ρxx … | 2 | Supported | none | Medium |
| D-02 | Remarkably, we observe an exotic fractional Chern insulator with … | 3 | Unsupported | Critical | Medium |
| D-03 | the ρxy is quantized to ρxy = 3h/7e2 with … | 3 | Partially Supported | Major | High |
| D-04 | decent quantization of ρxy = 3h/7e2 with an accuracy … | 2 | Contradicted | Major | Medium |
| D-05 | The FCI state further shows typical anomalous Hall effect … | 2 | Supported | none | High |
| D-06 | both ρxx and ρxy of the state strictly follow … | 3 | Partially Supported | Major | Medium |
| D-07 | which exhibit clear activation behavior with ~ 0.51 meV … | 2 | Unsupported | Major | Medium |
| D-08 | which is beyond all known fractional Chern insulators described … | 3 | Unsupported | Critical | Medium |
| E-01 | Filling the lowest folded band occupies a filling of … | 3 | Contradicted | Minor | High |
| E-02 | Consequently, the resulting state constitutes a valley-entangled topological phase, … | 3 | Unsupported | Minor | Medium |
| F-01 | High Chern bands typically feature more complex orbital textures … | 2 | Partially Supported | Minor | Medium |
| F-02 | Our work expands the understanding of fractionally charged excitations … | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., arXiv:2507.11347 | full_text | confirmed |
| C-002 | Dong et al., arXiv:2507.09908 | full_text | confirmed |
| C-003 | Lu et al., Nature 626, 759 (read as arXiv:2309.17436v4) | full_text | confirmed |
| C-004 | Möller and Cooper, PRL 115, 126401 (read as arXiv:1504.06623v2) | full_text | confirmed |
| C-005 | Sterdyniak et al., PRB 87, 205137 (read as arXiv:1207.6385v2) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. 1-12 and source data were not available (arXiv has no ancillary files; no published version found).
- Values from plots and colour maps were read from embedded images; uncertainties are stated where findings rest on them. Ridge tracing of colour maps is coarser than a fit to raw data.
- The continuum and Hartree-Fock calculations were not repeated.
- References other than the five above were not opened; key anomalous Hall crystal and magnetization references were not checked.
- The priority behind C-04 was compared only with ref. 39; refs 33-38 were not surveyed for their sets of Chern numbers.
- "All" for citation verification refers to the sources this review relies on.
