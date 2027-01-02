# Review of "Coexistence of near-EF van Hove singularity and in-gap topological Dirac surface states in superconducting electrides"

| | |
|---|---|
| Paper | arXiv:2511.22995v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES and DFT on the superconductor La3In and claims a directly observed saddle point, a 3D van Hove singularity (VHS) at the Fermi level, and topological Dirac surface states above it. The ARPES shows bands reaching the Fermi level near the zone corner and a hole-like sheet that changes with kz, and the tabulated parities do give a nonzero Z2 index. The main problem is that the saddle point reported as directly observed is not visible as one in the data. The states presented as topological Dirac surface states are also not shown to be the topological ones: the insets show only the Kramers crossings that any spin-split surface band has, and the paper does not trace the branches its index requires.

**In plain language.** The authors looked at how electrons move in a superconducting compound. The measurements show some of the expected features. The saddle-shaped feature it reports seeing comes mainly from a calculation. The special "topological" surface states are only calculated, lie above the energies the experiment can see, and are not shown to be the special ones. The suggestion that the material could easily be tuned to use them is not backed up.

## 2. What the paper establishes

- A-01 and A-03: TC ∼ 9.4 K agrees with the cited study, and the photon-energy to kz assignment recomputes.
- B-01: the calculation gives La 5d and In 5p weight near EF.
- C-05 and C-06: electron-like sheets around Γ/Z and a hole-like sheet around M/R that is larger at kz ∼ π, shown by the cuts of Fig. 2.
- E-01, E-04, E-05: SOC splittings near EF are small; the parity table gives Z2 = 1 for the gap between bands 48 and 50; calculated surface features exist above EF.
- Raw intensity maps are shown beside the second derivatives, and the DFT is compared without an energy shift.

## 3. Main problems

### 3.1 Critical

#### I-1: No saddle point is visible in the data (C-01)

In Fig. 1(c) the saddle point at X is marked on the calculated curve. Near the left-hand X there is a broad, weak intensity maximum compatible with that curve, but no dispersion of both signs, as a saddle needs, can be followed. A calculated saddle point at about −0.5 eV remains. Resolution: second-derivative or EDC-fitted cuts along X–Γ and X–M.

### 3.2 Major

#### I-2: SS3 and SS4 are not shown to be the topological states (E-06, E-07)

In the Fig. 4 insets SS3 is an upper and a lower pair separated at M̄ by about 0.05 eV, so nothing crosses at the quoted 0.30 eV, and SS4 is one hole-like split pair. Each pair has a Kramers crossing at M̄, which is Dirac-like but does not indicate topology. The surface rule of Fu and Kane (C-006) applied to the paper's parity table gives surface fermion parity −1 at Γ̄ and +1 at X̄ and M̄: surface states must cross the gap an odd number of times between Γ̄ and either of the others. SS3 or SS4 could belong to that branch, but the paper does not trace it. The Z2 index itself stands (E-04). The claim of termination-resilient states (E-07) is not supported: the two terminations give visibly different states. Resolution: trace the surface branches across the 48–50 gap along Γ̄–M̄ and Γ̄–X̄.

![Zoomed SS3 and SS4 insets](figures/fig4_insets.png)

*Left, SS3: two pairs with a gap. Right, SS4: one hole-like pair. From Fig. 4 of Yang et al., arXiv:2511.22995v1; the two insets cropped, enlarged and placed side by side.*

#### I-3: The VHS energy and character come from the calculation (C-02, F-01)

The data show a hole-like band reaching EF near M and moving above it toward R. No stationary-point energy or saddle character is measured. In three dimensions a saddle-type critical point gives a finite DOS with a kink, not a divergence (C-003), and the earlier study attributes the large DOS to flat bands (C-001). The link to TC is therefore a hypothesis. Resolution: EDC fits through M along k∥ and kz, and a k-resolved coupling calculation.

#### I-4: Observed surface states are not established (C-07, D-01, D-02)

The ridges marked SS2 sit at |k| ≈ 0.57–0.68 Å⁻¹ at −0.8 eV; the calculated SS2 branch is near 0.30 Å⁻¹ there, and its slope differs (D-02, Contradicted). SS1 matches roughly but is not separated from the bulk band it continues. The termination mixture inferred from the two (D-03) rests on these. The stated "excellent agreement" at kz ∼ 0 also shows offsets of up to about 0.1 Å⁻¹ at EF and more at depth. The earlier ARPES on La3In treats what appears to be a comparable cut as bulk bands with a shift near −1 eV (C-001).

![Measured SS2 positions on the calculated spectrum](figures/ss2_positions.png)

*Black circles: ridge marked SS2 at kz ∼ 0; green squares: at kz ∼ π. The calculated SS2 branch is the line arrowed "SS2", well to the right. From Figs. 2 and 4 of Yang et al., arXiv:2511.22995v1; right panel of Fig. 4 cropped and overlaid with positions digitized from Fig. 2.*

#### I-5: Doping or pressure platform and rarity are not shown (F-02, F-03)

The surface states are 0.30–0.55 eV above EF. A rigid-band integration of the paper's DOS gives about 2–3 extra electrons per formula unit to reach them. Gating cannot appreciably move the bulk Fermi level of this metal, and no calculation shows that pressure brings them to EF. "Rare" is not compared with anything, and VHS, superconductivity and ARPES of La3In were already reported in ref. 16 (C-001). Resolution: a calculation for a specific substitution or pressure.

## 4. Minor and cosmetic points

- A-02: an unassigned shoulder near −22 eV and the oxygen band qualify "excellent sample quality".
- B-02: Fig. 1(e,f) supports only coarse agreement.
- B-03: the saddle point at −0.5 eV does not contribute to states near EF.
- B-04: ref. 32 is a study of oxygen-evolution catalysis and does not support oxygen occupying electride sites.
- B-05: the hybridization origin of interstitial states is asserted without evidence.
- C-03: "exactly at EF" has no uncertainty.
- C-04: periodic modulation is clear for α/β intensity, not along M.
- C-08: the correlation explanation is untested.
- D-03: a mixture of terminations is not shown; no conclusion rests on it.
- E-02: SOC does not simply scale as Z⁴/l.
- E-03: the gap is shown only on high-symmetry lines.
- F-04: device applications are speculation.
- The Fig. 2(c) caption says "Same as (d)" where (b) is meant.
- The paper does not mention that ref. 16 already presents ARPES of La3In; say what is new.

## 6. References

Refs. 16, 36 (in part) and 37 support their use. Ref. 32 does not. The remaining references were record-checked only; their content was not verified.

## 7. Methods

The acquisition conditions and kz procedure are stated and recompute, and raw maps are shown. Missing: EDC/MDC analysis, photon energies per panel, polarization, second-derivative parameters, number of cleaves, DFT valence and surface model, and any data statement.

## 8. What would settle the open questions

1. Surface-branch tracing across the 48–50 gap, Γ̄–M̄ and Γ̄–X̄ (for I-2; no new experiment).
2. Overlay of the Fig. 4 spectra on the Fig. 2 data, and peak positions against photon energy.
3. Second-derivative and EDC analysis along two directions at X (for I-1; existing data may suffice) and through M.
4. A doped or pressurized calculation that brings a topological state to EF.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: bands near EF from La 5d and In 5p | established |
| C-01: saddle point directly observed | not established |
| C-02: 3D VHS crosses EF at the zone corner | established in part |
| E-04: Z2 = 1 | established |
| E-05: surface states in a gap above EF | established |
| E-06: topological Dirac surface states SS3, SS4 | established in part |
| F-01: VHS likely enhances TC | established in part |
| F-02: platform through doping or pressure | established in part |
| F-03: rare coexistence | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TC and comparison with La | 1 | Supported | — | Medium |
| A-02 | core levels and sample quality | 1 | Partially Supported | Minor | Medium |
| A-03 | kz assignment | 1 | Supported | — | High |
| B-01 | orbital character | 1 | Supported | — | Medium |
| B-02 | DFT against wide-range ARPES | 1 | Partially Supported | Minor | Medium |
| B-03 | predicted VHS and SP and the DOS | 1 | Partially Supported | Minor | High |
| B-04 | oxygen assignment | 2 | Unsupported | Minor | High |
| B-05 | origin of interstitial states | 2 | Unsupported | Minor | High |
| C-01 | saddle point "directly observed" | 2 | Unsupported | Critical | High |
| C-02 | 3D VHS crossing EF at the zone corner | 2 | Partially Supported | Major | High |
| C-03 | VHS exactly at EF | 2 | Partially Supported | Minor | High |
| C-04 | photon-energy modulation | 1 | Partially Supported | Minor | Medium |
| C-05 | electron-like and hole-like sheets | 1 | Supported | — | High |
| C-06 | γ sheet larger at kz ∼ π | 2 | Supported | — | Medium |
| C-07 | "excellent agreement" at kz ∼ 0 | 2 | Partially Supported | Major | Medium |
| C-08 | discrepancy attributed to correlation | 2 | Unsupported | Minor | High |
| D-01 | SS1 as a La(2) surface state | 2 | Partially Supported | Major | Medium |
| D-02 | SS2 observed | 2 | Contradicted | Major | High |
| D-03 | mixture of terminations | 2 | Unsupported | Minor | High |
| E-01 | SOC near EF | 1 | Supported | — | High |
| E-02 | SOC scaling argument | 1 | Partially Supported | Minor | Medium |
| E-03 | continuous gap between bands 48 and 50 | 2 | Partially Supported | Minor | Medium |
| E-04 | Z2 = 1 | 2 | Supported | — | High |
| E-05 | surface states in a gap above EF | 2 | Supported | — | Medium |
| E-06 | Dirac surface states of topological origin | 2 | Partially Supported | Major | Medium |
| E-07 | disentangled and termination-resilient | 2 | Unsupported | Major | High |
| F-01 | VHS likely enhances correlations and TC | 2 | Partially Supported | Major | Medium |
| F-02 | platform by doping or pressure | 2 | Partially Supported | Major | High |
| F-03 | rare coexistence | 2 | Partially Supported | Major | Medium |
| F-04 | applications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tu et al., arXiv:2410.10443 | full_text | confirmed |
| C-002 | Yun et al. 2021 | full_text | confirmed |
| C-003 | Van Hove 1953 | abstract | confirmed |
| C-004 | Damascelli et al. 2003 | full_text | confirmed |
| C-005 | Heiniger et al. 1973 | abstract | confirmed |
| C-006 | Fu and Kane 2007 | full_text | confirmed |
| C-007 | Wang et al. 2013 | full_text | confirmed |

## Appendix C: Limits of this review

- Values were read from compressed figure images (150–225 ppi embedded); no raw data or input files were available.
- Several sources were read as preprints, and two (C-003, C-005) as abstracts. Refs. 10–12, 14, 15 and 35, and the other background references, were not read. The series ranking in A-01 rests partly on them. "All" refers to the sources this review cites.
- The DOS integration assumes rigid bands and uses the DOS without SOC.
- The valence-electron count and the triviality of lower-band parities are the reviewer's derivation.
- Whether the data of Fig. 2(a) are the same as those in ref. 16 could not be decided.
