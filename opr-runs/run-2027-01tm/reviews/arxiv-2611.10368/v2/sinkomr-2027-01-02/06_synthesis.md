# Review of "Discovery of Kondo-Kramers Nodal Line Topological State in strongly correlated material CeAuAl3"

| | |
|---|---|
| Paper | arXiv:2611.10368v2 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity and Hall data on the non-centrosymmetric Kondo antiferromagnet CeAuAl3, with DFT and a toy model, and claims a new Kondo–Kramers nodal line state that causes an intrinsic anomalous Hall effect. The symmetry-required nodal lines and a sizeable Hall signal stand. The claim that Kondo correlations are shown to place the lines at the Fermi energy does not, and the priority claim must be narrowed in light of earlier calculations on sister compounds. The most important single reason concerns the transport argument: the fall of the anomalous Hall conductivity above the Kondo temperature reproduces from extrapolating a magnetization that is not yet saturated, and the paper's own two-term Hall formula, applied to points read from its plots, leaves the anomalous coefficient nearly unchanged.

**In plain language.** The crystal's symmetry guarantees a special feature in how its electrons move. The authors say strong interactions put that feature where it controls an electrical signal. The signal is real, but the data shown do not demonstrate that link. A similar feature had been reported by calculation in a sister compound.

## 2. What the paper establishes

- Magnetic order near 1.3 K, in-plane saturation and easy-plane anisotropy (A-01, A-02, A-03), with an enhanced Sommerfeld coefficient and reduced entropy at the transition (A-04, A-05).
- A Hall resistivity that follows the magnetization plus a linear term (B-01), a low-temperature plateau in the extrapolated anomalous Hall conductivity (B-06) and a Hall angle of 0.23° (B-10).
- Symmetry-required doubly degenerate lines along Γ–Z and X–P (C-01), their splitting under a Zeeman field (C-05) and a DFT anomalous Hall conductivity in the symmetry-allowed component for in-plane magnetization (C-06).
- Crystal growth is described clearly, and low-temperature Hall data down to 0.5 K are a useful addition.

## 3. Main problems

### 3.1 Critical

#### I-1: Kondo correlations are not shown to bring the nodal lines to the Fermi surface (C-03)

Without 4f states (Fig. 4a), degenerate Γ–Z bands already cross E_F. Xie et al. [C-004] note that such lines meet the Fermi surface at any Fermi energy if it encloses the relevant time-reversal-invariant momenta. The DFT with itinerant 4f states has no stated U or DMFT, and the toy model's parameters were chosen to resemble DFT. The paper points to Fig. 1c, Fig. S6a and the Hall onset (pp. 2, 4, 6); none is a calculation or measurement of Kondo renormalization for this compound. Renormalized heavy lines near E_F are plausible by symmetry. Showing it for CeAuAl3 needs a correlated calculation or spectroscopy.

### 3.2 Major

#### I-2: The priority claim is wider than the literature allows (D-02)

Wang, Wu and Zhao (npj Comput. Mater. 2026; read as arXiv:2603.06966) [C-005] report, by DFT+DMFT, symmetry-required nodal lines along Γ–Z and X–P within 10 meV of E_F in isostructural CeCoGe3, a Kondo compound. Ivanov et al. [C-013] had found correlation-shifted nodal lines in the same CeTX3 family. Neither uses the name Kramers nodal line, and neither measures a Hall effect, so the paper's "first compound explicitly identified" (abstract; Sec. I) survives only in that narrow sense. The paper should cite both and present CeAuAl3 as a candidate.

#### I-3: The onset near the Kondo temperature is not separated from the extrapolation (B-12, B-05)

| | R0 | R_S, R0 free | R_S, R0 = 0.0085 | Linear-extrapolation intercept (µΩ cm) |
|---|---|---|---|---|
| low T | 0.0078–0.0091 | 0.072–0.078 | 0.074–0.076 | 0.10–0.11 |
| 10 K | 0.0063–0.0069 | 0.081–0.085 | 0.071–0.073 | 0.016–0.031 |

R0 is in µΩ cm/T and R_S in µΩ cm/µB. The intercept reproduces the reported fall from about 160 to some tens of S/cm, while R_S changes by no more than about 15 %. With R0 fixed between 0.0075 and 0.0095, R_S at 10 K is 0.066–0.079; a noise test with R0 free gives a much wider range (0.043–0.085). These are reviewer fits to curve coordinates in Figs. 2a and 3a, with M for H ∥ ab used for Hall data with H ∥ b. They would be overturned if R0 were shown to change strongly with temperature. Please fit R0 and R_S at every temperature using M(H) of the Hall crystal, and plot σ_AH/M against T. The same applies above 10 K, where ρ_zx is linear but its slope still changes from 15 to 30 K (B-02).

#### I-4: The scaling analysis cannot separate mechanisms (B-08, B-09)

![Fig. 3c of the paper](figures/fig3c.png)

*Fig. 3c of arXiv:2611.10368v2 (Bhandari et al.), cropped from the page. The horizontal axis spans 3.70–3.90 ×10⁴ S/cm.*

Between 10 and 3.5 K, σ_A changes 4.5-fold while σ_xx changes by under 1 %, so no skew-scattering scaling is shown (skew scattering off fluctuating moments is not tested either way). Below 3.5 K, a 4 % change in σ_xx cannot tell skew, side-jump and intrinsic terms apart. σ_xx ≈ 4×10⁴ S/cm does lie where scattering-independent terms often dominate [C-002], so an intrinsic origin remains plausible. Crystals with different residual resistivity would settle it.

#### I-5: The measured AHE is not traced to the nodal lines (C-09, C-07)

For m ∥ b, σ_zx is allowed for any bands. No k-resolved Berry curvature shows what share comes from near the lines. DFT gives 220 S/cm in the text (about 240 in Fig. 4c) against 160 measured, called "qualitative" in one section and "quantitative" in another. In Fig. 4c σ_zx falls to zero about 0.3 eV above E_F.

## 4. Minor and cosmetic points

- µ_h = 714.4 cm²/V s does not follow from n_h = 7.8×10²² cm⁻³ and ρ ≈ 25.6 µΩ cm, which give about 3 cm²/V s (B-03).
- 160 S/cm assumes ρ_zz = ρ_xx, has no uncertainty, and is quoted at 0.4 K while the Hall data start at 0.5 K (B-04).
- Text disagrees with plots: no resistivity upturn or maximum (A-07), no 50 K hump or −ln T upturn in ρ_mag (A-08), no coherence peak in Fig. S2b (A-09), and M(H ∥ c) at 1.8 K is curved (A-10).
- The text gives σ_A of about 20 S/cm near 10 K; the lowest point in Fig. 3c is about 32 S/cm (B-12).
- Fig. 1f and Fig. S2b give zero-field resistivities of about 26.2 and 24.2 µΩ cm at 2 K. The crystals are not identified.
- Linearity above 10 K does not show the AHE vanishes; the slope still changes from 15 to 30 K (B-02).
- σ_xy calculated with m ∥ b vanishes by symmetry and cannot be compared with the H ∥ c data (C-08).
- T_K is 3 K in one place and 3.5 K in others; the entropy formula is for a paramagnetic impurity (A-06). The reduced moment is not evidence of screening (A-12).
- The MR attribution to a coherence crossover is untested (A-11). σ_xx² is not a signature of skew scattering alone (B-07).
- The ZFC–FC split is read as a ferromagnetic component of the incommensurate spiral. A pure incommensurate helix, as the cited neutron work describes, has no net moment [C-003].
- Narrow bands from itinerant-f DFT are not Kondo renormalization (C-02). The toy model's "gap around the Fermi energy" sits oddly with a metal (C-04), and its Zeeman field direction is not given.
- Reference [50] is "to appear". A correction is on record for [5] [C-010].

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. [12], [47] and [51] support their use. Refs. [55], [28] and [7] support part of it: [55]'s σ_xx² term is not specific to skew scattering, and [28] does not report a ferromagnetic component of the spiral. The uncited CeCoGe3 [C-005] and CeTX3 [C-013] calculations bear directly on the priority claim. Paschen et al. (1998) [C-011], Desgranges–Schotte [C-012] and refs. [23] [C-014] and [21] [C-015] were not opened.

## 7. Methods

Growth and transport contact procedures are described, and field (anti)symmetrization is stated. Gaps: extrapolation window and saturation (Topic 1), no disorder series (Topic 2), ρ_zz not measured (Topic 3), crystals not identified (Topic 4), DFT settings for correlation, k-mesh and Wannier projection not given (Topic 5), and data only on request (Topic 6).

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** DFT+DMFT or ARPES for CeAuAl3 showing where the Γ–Z doublet lies, with a discussion of the CeCoGe3 and CeTX3 work.
2. R0 and R_S fits at all temperatures with M(H) of the Hall crystal, and σ_AH/M against T.
3. Crystals of different disorder, and ρ_zz.
4. k-resolved Berry curvature and its share near the lines.
5. Data and analysis files in a repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: KNLs on Γ–Z and X–P | established |
| B-05: large AHE below T_K | established in part |
| B-06: plateau below T_K | established |
| B-09: plateau shows intrinsic origin | established in part |
| C-03: Kondo effect brings KNLs to E_F | not established |
| C-09: AHE from gapped KNLs | established in part |
| D-02: first Kondo-KNL compound | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | AFM order at 1.3 K | 1 | Supported | — | High |
| A-02 | In-plane saturation 1.42 µB | 1 | Supported | — | Medium |
| A-03 | Easy-plane anisotropy | 1 | Supported | — | High |
| A-04 | γ = 73 mJ/mol K² | 1 | Supported | — | Medium |
| A-05 | Entropy values | 2 | Supported | — | Medium |
| A-06 | T_K ≈ 3 K from entropy | 2 | Partially Supported | Minor | Medium |
| A-07 | Resistivity upturn and maximum | 1 | Contradicted | Minor | High |
| A-08 | Magnetic resistivity hump | 1 | Contradicted | Minor | High |
| A-09 | Coherence peak moves with field | 1 | Contradicted | Minor | High |
| A-10 | Linear M(H ∥ c) | 1 | Contradicted | Minor | High |
| A-11 | MR from coherence crossover | 2 | Unsupported | Minor | Medium |
| A-12 | Entropy and moment show screening | 2 | Partially Supported | Minor | Medium |
| B-01 | AHE follows M | 2 | Supported | — | High |
| B-02 | AHE vanishes above 10 K | 2 | Unsupported | Minor | Medium |
| B-03 | Carrier density and mobility | 1 | Contradicted | Minor | High |
| B-04 | AHC 160 S/cm | 2 | Partially Supported | Minor | High |
| B-05 | Large AHE below T_K | 2 | Partially Supported | Major | Medium |
| B-06 | Plateau below T_K | 2 | Supported | — | Medium |
| B-07 | σ_xx² skew scaling | 1 | Partially Supported | Minor | High |
| B-08 | Skew scattering 3.5–10 K | 2 | Unsupported | Major | High |
| B-09 | Plateau means intrinsic | 2 | Partially Supported | Major | High |
| B-10 | Hall angle 0.23° | 1 | Supported | — | High |
| B-11 | Comparable to other compounds | 1 | Supported | — | Medium |
| B-12 | AHC falls above T_K | 2 | Unsupported | Major | Medium |
| C-01 | KNLs on Γ–Z, X–P | 2 | Supported | — | High |
| C-02 | 4f moves KNLs to E_F | 2 | Partially Supported | Minor | Medium |
| C-03 | Kondo brings KNLs to E_F | 3 | Unsupported | Critical | Medium |
| C-04 | Toy model features | 2 | Partially Supported | Minor | Medium |
| C-05 | Zeeman splits KNLs | 1 | Supported | — | Medium |
| C-06 | DFT AHC for m ∥ b | 2 | Supported | — | Medium |
| C-07 | Quantitative DFT match | 2 | Partially Supported | Major | High |
| C-08 | σ_xy and H ∥ c null | 2 | Unsupported | Minor | High |
| C-09 | AHE from gapped KNLs | 3 | Partially Supported | Major | Medium |
| D-01 | State of the field | 1 | Supported | — | Medium |
| D-02 | First Kondo-KNL compound | 3 | Partially Supported | Major | Medium |
| D-03 | Search pathway | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tian, Ye, Jin, PRL 103, 087206 (arXiv:0903.5360) | full_text | confirmed |
| C-002 | Nagaosa et al., RMP 82, 1539 (arXiv:0904.4154) | full_text | confirmed |
| C-003 | Adroja et al., PRB 91, 134425 (arXiv:1501.00286) | full_text | confirmed |
| C-004 | Xie et al., Nat. Commun. 12, 3064 (arXiv:2008.03967) | full_text | confirmed |
| C-005 | Wang, Wu, Zhao, npj Comput. Mater. 12, 171 (arXiv:2603.06966) | full_text | corrected |
| C-006 | Kotegawa et al., PRL 133, 106301 (arXiv:2409.04071) | full_text | confirmed |
| C-007 | Cheng et al., arXiv:2302.12113 | full_text | confirmed |
| C-008 | Deyerling et al., SciPost Phys. Proc. 11, 008 | abstract | confirmed |
| C-009 | Alam et al., PRB 107, 085102 (arXiv:2210.09764) | full_text | confirmed |
| C-010 | Siddiquee et al., Nat. Commun. 14, 527 | abstract | confirmed |
| C-011 | Paschen et al., Eur. Phys. J. B 2, 169 | metadata | unverified |
| C-012 | Desgranges and Schotte, Phys. Lett. A 91, 240 | none | unverified |
| C-013 | Ivanov, Wan, Savrasov, PRB 103, L041112 (arXiv:2005.09129) | full_text | confirmed |
| C-014 | Li et al., PRB 112, 165142 (ref. [23]) | none | unverified |
| C-015 | Shen et al., PRB 113, L081107 (ref. [21]) | none | unverified |

## Appendix C: Limits of this review

Values were read from plots (for the Eq. (1) check, from the vector coordinates of Figs. 2a, 3a and 3b); raw data are not public. The Eq. (1) fit uses M for H ∥ ab against Hall data for H ∥ b and assumes R0 does not change strongly with temperature. The published versions of the preprint-read sources were not opened. Deyerling et al. was read as an abstract only (the publisher's site is blocked in this session). Paschen et al. (1998), Desgranges–Schotte and refs. [21], [23] were not opened; the statement that the entropy formula applies to a paramagnetic impurity (A-06) rests on the unopened Desgranges–Schotte paper. The prior-literature search was brief. No DFT was rerun.

## Citation verification

Partial. Sources read in full or as abstracts are confirmed or corrected (Appendix B); C-011, C-012, C-014 and C-015 remain unverified, and no Critical finding or Contradicted verdict rests on them.
