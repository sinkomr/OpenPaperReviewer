# Review of "Generation of an anomalous linearly dispersing spin-polarized band in Bi-based topological insulators"

| | |
|---|---|
| Paper | arXiv:2605.22370v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Ar-ion sputtering and annealing of Bi2Se3/(Bi,Sb)2(Te,Se)3 films produces an extra linear band, wider than the bulk gap, with spin helicity opposite to the topological surface state (TSS) and the same Fermi velocity. One spectrum (Fig. 1a) does show a clear extra V-shaped band. The opposite helicity is not established: the measured sign reversal is what the ordinary TSS gives on its own, above and below its Dirac point, and no measurement isolates the spin of the new band. The evidence that the band appears at several thicknesses and at a second facility is weaker than the abstract says.

**In plain language.** The authors bombard a special material with argon ions, heat it, and see a new set of electron states. One measurement shows them clearly. The claim that their electron spins point the opposite way to the usual surface electrons is not yet shown. A spatially patchy surface, which would be a simpler explanation for much of the data, has not been ruled out.

## 2. What the paper establishes

- An extra V-shaped band, superimposed on the usual spectrum, in a 27 QL film after treatment (B-02), spanning more than the roughly 0.3 eV bulk gap (B-03).
- A slope for it of about 5 × 10^5 m/s, consistent with this review's reading of Fig. 1(a) (C-03).
- Spin polarization antisymmetric in momentum that reverses near the TSS Dirac point (C-01).
- Treatment visibly changes the surface morphology (A-04).
- The discussion openly leaves the origin unassigned (E-03), and the relocation and Bi-rich-layer remarks are sound (D-03, D-04). The film design follows published work (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The spin data do not show opposite helicity (C-02)

At k = +0.06 Å⁻¹ the polarization is positive above about −0.2 eV and negative below it (Fig. 2d). The TSS alone does this, since its upper and lower cones carry opposite spin at the same momentum. The authors can answer that their band, with the −0.50 eV apex the text gives for this spectrum, crosses that momentum near −0.30 eV, where the polarization does have the reversed sign. But the TSS lower cone, from the −0.15 eV point given for the same spectrum, crosses it near −0.35 eV with the same predicted sign, and the intensity there is broad. The paper does not say which points belong to the new band. The spin data come from the film in which that band is weak (Fig. 1b = Fig. 2c); the film where it is clear has none, and no error bars or detector parameters are given. Spin-resolved momentum cuts through separated cones on the Fig. 1(a) film would resolve this.

### 3.2 Major

#### I-2: Generation, thickness and second-facility evidence (B-01, B-06, B-07)

No Elettra film is shown before treatment. The 6 and 8 QL spectra (Fig. 2a, b) each mark a single cone that nothing distinguishes from the TSS with a shifted Dirac point, so the band is not shown to be present in them, nor (B-09, Minor) to move with thickness: films of the same thickness already differ by 150 meV. The paper notes that the cone moves while the bulk background does not, but gives no band positions. The second-facility data (Fig. S1) have "very low" contrast; momentum cuts of the rendered panel show essentially only the Dirac cone. Before-and-after spectra with both cones, for each film, would resolve this.

#### I-3: The velocity equality is not shown (C-04)

The TSS value, 5.3 ± 0.5 × 10^5 m/s, comes with no fit or data, and in Fig. 1(a) the TSS is too faint to give its own momentum peaks. The paper uses the equality to constrain mechanisms. It would also follow, without any new state, if the two cones were the same TSS in surface regions with different band bending; this possibility is not tested, although the treated surface is visibly inhomogeneous (Fig. 3). Fits of both bands and a beam-position series would resolve it.

## 4. Minor and cosmetic points

- D-08, D-09: the paper says Virk and Yazyev [26] showed a substantially larger confining gap on high-index surfaces. The published article states no such result (its Supplementary Information was not reached). It reports anisotropic Dirac cones with generally lower velocities and the same spin rotation sense as on (0001) [C-007], which does not favour this scenario. It needs a different source or a calculation; the paper adopts no mechanism, so its conclusions stand.
- B-08: the "simultaneous shift of (i)–(iii)" includes a feature absent from one of the two spectra.
- B-04, B-05: crossing and strict linearity are drawn, not fitted. B-10: the second crossing is hard to see in Fig. 2(c).
- Fig. 1(b) and Fig. 2(c) are one spectrum, quoted with apexes of −0.50 and −0.58 eV; state this and give one value. "Shifted to higher binding energy" should read lower. The Fig. 1(c) TSS apex (about −0.26 eV) differs from the text's −0.22 eV.

![Fig. 1b and Fig. 2c](figures/fig1b_2c.png)

*The two panels are one measurement. From Figs. 1(b) and 2(c) of Kronseder et al., arXiv:2605.22370v1; embedded images extracted without overlays, flipped to plot orientation and resized to a common size.*

- A-05: rms height estimated from Fig. 3 rises for the thick film (0.69 → 1.29 nm) but not clearly for the thin one (0.57 → 0.53 nm), across different samples. A-06: AFM does not give disorder depth.
- A-02, A-03: decapped spectra and core levels are described but not shown.
- D-10 (Contradicted): the paper places the origin of the Bi1Te1 linear bands at non-Γ points, but the linear band in [27] is centred at Γ, so "at Γ" does not exclude it; its lower velocity and weak polarization would be the better arguments.
- D-01, D-02, D-05, D-06, D-07: mechanism arguments are stronger than the data or sources allow.
- E-01, E-02: both depend on the two cones sharing one surface area.

## 6. References

Read in full (mostly as preprints): [6], [8], [13], [15] support their use; [14], [17], [22] support in part; [26] does not support; [27] does not support the "non-Γ" description; [28] (preprint) adds nothing that does; [21] could not be judged from the preprint; [20] only as abstract. [18, 19] were not opened.

## 7. Methods

Sound: comparison of ±k spin traces; repeating the treatment at a second facility; AFM of the surfaces after the beamtime. Gaps: no dispersion fits; no untreated control for Elettra films; spin analysis without uncertainties or detector parameters; no test of spatial inhomogeneity; no LEED or shown core levels; resolution, spot size and azimuth not stated; no data statement.

## 8. What would settle the open questions

1. Spin-resolved momentum cuts through separated TSS and ALS peaks, with error bars (resolves I-1, the Critical finding).
2. A beam-position series or nano-ARPES, to test for two surface regions.
3. Before and after spectra of the same films at each thickness.
4. MDC fits of both bands.
5. LEED or STM and core-level spectra after treatment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: treatment generates a new band | established in part |
| B-02: band superimposed on the regular structure | established |
| B-03: spans up to ~650 meV, beyond the gap | established |
| C-02: helicity opposite to the TSS | not established |
| C-03: vF = (5.1 ± 0.4) × 10^5 m/s | established |
| C-04: vF indistinguishable from the TSS | established in part |
| B-06: reproducible across thickness | established in part |
| B-07: confirmed at two facilities | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | heterostructure design | 1 | Supported | none | High |
| A-02 | EF in the gap after decapping | 1 | Cannot Evaluate | Minor | High |
| A-03 | core levels inconclusive | 1 | Cannot Evaluate | Minor | High |
| A-04 | morphology changes | 1 | Supported | none | High |
| A-05 | substantially higher roughness | 1 | Partially Supported | Minor | Medium |
| A-06 | depth of disorder | 2 | Unsupported | Minor | Medium |
| B-01 | band generated by sputter-anneal | 3 | Partially Supported | Major | Medium |
| B-02 | band superimposed on the regular structure | 2 | Supported | none | Medium |
| B-03 | span of about 650 meV, beyond the gap | 3 | Supported | none | Medium |
| B-04 | Dirac-like crossing at Γ | 2 | Partially Supported | Minor | Medium |
| B-05 | strict linearity over 650 meV | 2 | Partially Supported | Minor | Medium |
| B-06 | reproducible across thicknesses | 2 | Partially Supported | Major | Medium |
| B-07 | confirmed at two facilities | 2 | Partially Supported | Major | Medium |
| B-08 | simultaneous shift implies coupling | 2 | Unsupported | Minor | High |
| B-09 | thickness dependence of the crossing | 2 | Unsupported | Minor | Medium |
| B-10 | two crossing points at 27 QL | 2 | Partially Supported | Minor | Medium |
| C-01 | spin-momentum locking of the TSS | 1 | Supported | none | Medium |
| C-02 | opposite helicity of the ALS | 3 | Unsupported | Critical | Medium |
| C-03 | ALS Fermi velocity | 2 | Supported | none | Medium |
| C-04 | indistinguishable velocities | 3 | Partially Supported | Major | Medium |
| D-01 | Rashba states very unlikely | 2 | Partially Supported | Minor | Medium |
| D-02 | spin-ARPES on Rashba states [14] | 1 | Partially Supported | Minor | Medium |
| D-03 | relocation gives one TSS | 2 | Supported | none | Medium |
| D-04 | Bi-rich surface not ruled out | 1 | Supported | none | Medium |
| D-05 | Bi2Te2Se excluded | 2 | Cannot Evaluate | Minor | Low |
| D-06 | no Rashba pairs seen | 2 | Partially Supported | Minor | Medium |
| D-07 | high-index ripples excluded | 2 | Partially Supported | Minor | Medium |
| D-08 | what [26] showed | 2 | Unsupported | Minor | Medium |
| D-09 | facets explain the energy range | 3 | Unsupported | Minor | Medium |
| D-10 | exclusion of the Bi1Te1 scenario | 2 | Contradicted | Minor | Medium |
| E-01 | velocity equality as a constraint | 2 | Partially Supported | Minor | Medium |
| E-02 | enhanced density of states | 2 | Partially Supported | Minor | Medium |
| E-03 | no definitive assignment | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bömerich et al. 2017 | full_text | confirmed |
| C-002 | Mayer et al. 2021 | full_text | confirmed |
| C-003 | Benia et al. 2011 | full_text | confirmed |
| C-004 | Jozwiak et al. 2016 | full_text | confirmed |
| C-005 | Queiroz et al. 2016 | full_text | confirmed |
| C-006 | Yue et al. 2024 | full_text | confirmed |
| C-007 | Virk and Yazyev 2016 | full_text | confirmed |
| C-008 | Eschbach et al. 2017 | full_text | confirmed |
| C-009 | Aguilera et al. 2019 | abstract | unverified |
| C-010 | Klimovskikh et al. 2024 | full_text | confirmed |
| C-011 | Bianchi et al. 2015 | full_text | confirmed |
| C-012 | Morgenstern et al. 2021 | full_text | confirmed |

## Appendix C: Limits of this review

- Numbers read from figures and the momentum-cut fits use the rendered images in the PDF, not raw data; colour-map inversion, binning and overlapping peaks limit them. They are supporting checks, not a reanalysis.
- AFM rms values are estimated from colour scales.
- Preprints were read for most sources; [20] abstract only; [18], [19] and background references were not checked for content; the Supplementary Information of [26] was not reached.
- No data or code are available from the paper.
