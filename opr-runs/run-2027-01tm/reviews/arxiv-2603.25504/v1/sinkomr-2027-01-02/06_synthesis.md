# Review of "Berry curvature induced giant anomalous and spin texture driven Hall responses in the layered kagome antiferromagnet GdTi3Bi4"

| | |
|---|---|
| Paper | arXiv:2603.25504v1 (listed as Phys. Rev. B 113, 134437) |
| Notices on the paper | none found on the arXiv listing or Crossref; publisher page not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, ac susceptibility, magnetoresistance and Hall measurements on GdTi3Bi4 crystals, with DFT. The magnetic and transport observations largely stand: two metamagnetic steps with a 1/3 plateau, hysteresis that indicates first-order transitions, matching steps in resistance and Hall signal, and a frequency-dependent ac peak at 3.4 T. The main headline statements do not stand as written. The anomalous Hall conductivity of 8.6x10^3 Ohm^-1 cm^-1 is obtained by inverting the resistivity tensor as if the two in-plane directions were equal, in an orthorhombic crystal. Another study's resistivity along the second axis is about four times this paper's along the first. The paper's own decomposition puts the Berry-curvature term opposite in sign to the total. The spin-texture Hall signal is a residual of a background model whose carrier densities are implausibly large.

**In plain language.** The measurements show that this crystal changes its magnetic arrangement sharply in a magnetic field and that its electrical response changes with it. The very large number quoted for the sideways (Hall) response probably depends on a shortcut that is not valid for this kind of crystal. The explanations offered in the title, a quantum-geometry origin and swirling spin patterns, are not demonstrated.

## 2. What the paper establishes

- Oriented crystals of the expected phase with low residual resistivity (A-01, A-04), and antiferromagnetic order near 14.2 K with a second feature at 13.2 K (A-02).
- Metamagnetic steps near 1.7 and 3.4 T with a 1/3 plateau (B-01), of first order on the evidence of field and thermal hysteresis (B-03).
- Magnetoresistance steps of about 27 points at both fields (B-06) and negative magnetoresistance above TN (B-09).
- Hall steps that follow the magnetization (D-01) and a sizeable anomalous Hall effect, about 0.17 uOhm cm in resistivity (E-02).
- A frequency-dependent ac peak at 3.4 T that is absent at 0, 1.7 and 3.95 T (C-02). These field controls are a useful piece of work.
- Symmetrisation and antisymmetrisation of the transport data are stated, raw Hall curves are shown, and the DFT uses a dense mesh and a scan of U.

## 3. Main problems

### 3.1 Critical

#### I-1: The headline Hall conductivity rests on an untested in-plane isotropy (E-01, E-05)

*Established (matrix inversion).* For in-plane resistivities rho_aa and rho_bb, sigma_ab = rho_H/(rho_aa rho_bb + rho_H^2). The paper uses rho_H/(rho_aa^2 + rho_H^2) with current along a (p. 7), and the zero-field rho_aa for the high-field term.

*Calculation, with an assumption.* Sharma et al. [C-001] measured the same compound with current along b and report 410 Ohm^-1 cm^-1, an anomalous Hall resistivity of about 0.18 uOhm cm (this paper: 0.17) and rho_bb of about 19.5 uOhm cm at 2 K (read from its figure). With this paper's rho_aa = 4.46, sigma = 0.172x10^-6 / (4.46x10^-6 x 19.5x10^-6) Ohm^-1 m^-1 = 2.0x10^3 Ohm^-1 cm^-1. The 21-fold difference between the two reports is close to (19.5/4.46)^2 = 19. Resistivities at 300 K, less sensitive to sample quality, suggest rho_bb/rho_aa of about 2.6 to 3.3, which would give 2.6 to 3.3x10^3. These combine different crystals (a-axis crystals themselves differ, 4.46 here and about 11.5 in [C-002] at 2 K), so 2 to 3x10^3 is a rough estimate, not a correction. The paper's own Fig. 3g shows about 7700 at 2 K, against 8600 in the text.

The skew and intrinsic values (1.06x10^4 and -2.3x10^3) are fits to the same conductivity. **Resolves it:** rho_aa, rho_bb and rho_H against field on one crystal with dimensions. rho_bb/rho_aa near 1 on this crystal would remove the objection.

#### I-2: Berry curvature does not account for the reported giant response (E-09, E-04)

The paper's fit gives an intrinsic term of -2.3x10^3 against a total of +8.6x10^3, and the text says extrinsic mechanisms predominate (p. 9). The calculated intrinsic value at E_F is about +420, opposite in sign to the fitted term (the paper states no sign convention linking calculation and experiment). The fit itself uses six temperatures inside the ordered state, where the magnetization changes, a scaling form set up for ferromagnetic films at fixed magnetic state [C-006], and changes by tens of percent with the choice of rho_xx. **Resolves it:** scaling over crystals of different residual resistivity at low temperature, with the full tensor.

#### I-3: The spin-texture Hall signal is not separated from the background model (D-06, D-05, D-02, D-03)

The signal is what remains after removing the Hall steps by linear extrapolation (so steps at HC1 and HC2 are removed by construction), fitting two carrier types and scaling M. The fit needs a hole density of about 8x10^22 cm^-3 at 2 K, about 15 holes per formula unit (Fig. S13a, calculation from the lattice constants), and up to about 35 at higher temperature. The residual is non-zero and nearly linear from 0 to 3 T, including the region below HC1 where no texture is argued, its 0.12 uOhm cm maximum is a narrow feature at a step, and its two field signs differ by about 30% although the data were antisymmetrized. The map in Fig. S14 does not match Fig. 3f in places (at 2 K, near 2 T and 5 T). No texture is measured, and the paper says the textures remain to be resolved. Residual peaks of this kind are a known ambiguity [C-012].

**Resolves it:** same-crystal M(H) and rho(H), background models varied with an error band, and a magnetic-structure measurement at 3.4-4 T. A residual that vanishes under a reasonable alternative background would falsify the texture reading.

#### I-4: The f-electron attribution is not shown by the calculation (F-02, F-01)

No f-resolved Berry curvature is given. The calculated AHC at E_F is about 420 at U = 0 and 230-285 for U = 2-6 eV. The flat bands of the U = 0 calculation lie about 0.25 to 0.6 eV above E_F and move with the Gd U, which suggests (inference) that they are Gd states and not Ti kagome bands. **Resolves it:** orbital-projected bands and AHC at a justified U.

#### I-5: The benchmark claim rests on two unestablished values (G-01)

The claimed benchmark is a large conductivity combined with a spin-texture Hall signal; I-1 and I-3 leave both open. Taken singly, neither is a record in Fig. 4c: some layered materials there have larger anomalous Hall conductivity (read from the log axes: a Ln3Sn7-type compound near 4x10^4, KV3Sb5 near 1.5x10^4, EuAl2Si2 near 10^4), and Cr2.76Te4 has a larger additional Hall resistivity. No layered material in that figure combines both. **Resolves it:** establishing the two values, and stating the class in which the combination is a benchmark.

### 3.2 Major

#### I-6: A spin-cluster glass and its relaxation time are not established (C-06, C-03, C-04)

Tg = 3.96 K is described as the zero-frequency limit of a fit linear in log f. Such a line has no zero-frequency limit; 3.96 K is its value at 1 Hz (calculation: slope 0.117 K per decade, intercept 3.956 K from the four points of Fig. S10d). With Tg left free, tau0 ranges from about 10^-7 to 10^-11 s between Tg = 3.96 and 3.6 K, and further below. The data are four frequencies over 1.4 decades with no chi''. In the authors' favour, the relative shift per decade (0.028, calculation 0.117/4.17) is in the range of spin glasses [C-011] and well below superparamagnets; this shows slow dynamics but does not separate a glass from the alternative below. The 3.4 T field sits on a first-order transition, where domain-wall motion also disperses. **Resolves it:** chi' and chi'' over three or more decades, and memory or relaxation tests. Absence of memory and aging, or dispersion that disappears away from phase coexistence, would count against a glass.

## 4. Minor and cosmetic points

- A-03: Curie-Weiss moments 7-13% below 7.94 mu_B, called good agreement.
- B-02: third transition given as 4.5 T (main) and 3.95 T (SI).
- B-04: kinetic arrest not tested.
- B-05: the plateau mechanism invokes kagome spin triangles; the magnetic Gd atoms form zigzag chains.
- B-07: electron-hole compensation contradicts the fitted n_e/n_h of about 10^-4.
- B-08, C-05: layer alignment and exclusion of superparamagnetism are stated more firmly than shown.
- C-01: the moving peak is near 4.1 K, not 3.5 K.
- C-07: "bubble" domains could not be checked in [16].
- D-04: the residual does not vanish above 4.2 T in Fig. S14, nor near 7 T in Fig. 3f.
- D-07: 0.12 uOhm cm is not larger than the 0.16 quoted for MnGe.
- E-03: AHA 3.45% matches only the in-field resistivity (0.172/4.46 = 3.86%), unlike the quoted conductivity; Fig. 3g and 3i give different conductivities (for example about 1200 and 2900 Ohm^-1 cm^-1 at 10 K).
- E-06: the log-log slope in Fig. S15b is -0.96, not +1.
- E-08: a position on the universal plot does not identify a mechanism.
- F-03, F-04: sign mismatch with experiment not stated; orbital character asserted.
- Wording: the caption of Fig. 3g mislabels its axes' quantities; [19] gives "[URL]"; [61]/[64] and [29]/[52] appear duplicated.

## 5. Concerns raised at intake

None (standard review).

## 6. References

The comparison values [51], side-jump estimate [57] and exfoliation statement [14] support their use. [13] supports the domain-density statement only. [16] could not be checked for bubble domains. [28] is applied outside the conditions it was set up for. [44] supports the model but not how Tg was obtained. [80] agrees with the paper's anomalous Hall resistivity and reports a conductivity 21 times smaller, which the paper does not mention.

## 7. Methods

Characterization and the field controls in ac susceptibility are sound. The gaps that matter are the one-axis resistivity used to invert the tensor, a Hall background with no robustness test or error band, a narrow ac frequency window, DFT without orbital projections, and no sample dimensions, sample count, error bars on the temperature series or data statement.

## 8. What would settle the open questions

The first four address the Critical findings.

1. rho_aa(H), rho_bb(H) and rho_H(H) on one crystal with dimensions (I-1, I-2).
2. Scaling across crystals of different disorder (I-2).
3. Same-crystal M(H), alternative background models with error bands, and a magnetic-structure probe at 3.4-4 T (I-3).
4. Orbital-resolved AHC at a justified U (I-4).
5. chi'' over a wide frequency range with memory tests (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: first-order field-induced transitions | established |
| C-06: spin-cluster glass from noncollinear textures | established in part |
| D-05: additional Hall resistivity of 0.12 uOhm cm | established in part |
| D-06: spin-texture-driven Hall response | not established |
| E-01: AHC 8.6x10^3 | not established |
| E-04: coexisting skew and intrinsic parts | established in part |
| E-09: Berry-curvature-induced giant response | contradicted |
| F-01: flat band near E_F | established in part |
| F-02: large f-electron intrinsic response | not established |
| G-01: new benchmarks | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal quality and composition | 1 | Supported | — | High |
| A-02 | Néel temperature and second kink | 1 | Supported | — | High |
| A-03 | Curie-Weiss moments | 1 | Partially Supported | Minor | Medium |
| A-04 | residual resistivity and RRR | 1 | Supported | — | High |
| A-05 | resistivity drop below TN | 2 | Supported | — | Medium |
| B-01 | two metamagnetic steps and a 1/3 plateau | 1 | Supported | — | High |
| B-02 | third transition at 4.5 T | 1 | Partially Supported | Minor | High |
| B-03 | first-order field-induced transitions | 2 | Supported | — | High |
| B-04 | kinetic arrest | 3 | Unsupported | Minor | Medium |
| B-05 | up-up-down mechanism from spin-frustrated kagome triangles | 3 | Unsupported | Minor | High |
| B-06 | size of the magnetoresistance steps | 1 | Supported | — | High |
| B-07 | low-field MR from electron-hole compensation | 2 | Contradicted | Minor | High |
| B-08 | GMR-like layer alignment | 3 | Partially Supported | Minor | Medium |
| B-09 | negative MR above TN | 2 | Supported | — | Medium |
| C-01 | which ac peak moves with frequency | 1 | Partially Supported | Minor | High |
| C-02 | no shift at 0, 1.7 and 3.95 T | 1 | Supported | — | Medium |
| C-03 | Tg taken from a linear fit of Tf against log f | 2 | Contradicted | Major | High |
| C-04 | relaxation time and exponent | 2 | Unsupported | Major | High |
| C-05 | no superparamagnetism | 2 | Partially Supported | Minor | Medium |
| C-06 | spin-cluster glass from noncollinear textures | 3 | Partially Supported | Major | Medium |
| C-07 | what the MFM studies observed | 2 | Partially Supported | Minor | Medium |
| D-01 | Hall jumps follow magnetization jumps | 1 | Supported | — | High |
| D-02 | carrier densities and mobilities from the two-band fit | 2 | Unsupported | Major | High |
| D-03 | removing the jumps before fitting the ordinary part | 2 | Partially Supported | Major | Medium |
| D-04 | the additional term vanishes above 4.2 T | 2 | Contradicted | Minor | Medium |
| D-05 | maximum of the additional Hall resistivity | 2 | Partially Supported | Major | Medium |
| D-06 | the Hall residual is driven by spin textures | 3 | Unsupported | Critical | Medium |
| D-07 | comparison with MnSi, MnP and MnGe | 1 | Contradicted | Minor | High |
| E-01 | anomalous Hall conductivity of 8.6x10^3 | 2 | Unsupported | Critical | Medium |
| E-02 | a large anomalous Hall effect | 1 | Supported | — | Medium |
| E-03 | anomalous Hall angle of 3.45% | 1 | Partially Supported | Minor | Medium |
| E-04 | coexisting skew and intrinsic parts | 3 | Partially Supported | Major | Medium |
| E-05 | values of the skew and intrinsic terms | 2 | Unsupported | Major | Medium |
| E-06 | simpler models verify skew dominance | 2 | Contradicted | Minor | High |
| E-07 | side jump is small | 2 | Supported | — | Medium |
| E-08 | mechanism read from the universal scaling plot | 3 | Unsupported | Minor | Medium |
| E-09 | Berry curvature induced giant anomalous Hall response | 3 | Contradicted | Critical | Medium |
| F-01 | flat band near the Fermi level | 2 | Partially Supported | Major | Medium |
| F-02 | Gd f electrons give a large intrinsic Hall response | 3 | Unsupported | Critical | Medium |
| F-03 | calculated against experimental intrinsic AHC | 2 | Partially Supported | Minor | High |
| F-04 | Ti bands dominate at E_F | 2 | Partially Supported | Minor | Low |
| G-01 | new benchmarks for layered magnets | 3 | Unsupported | Critical | Medium |
| G-02 | potential for exfoliation and devices | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sharma et al., PRB 113, L060402 (2026), read as arXiv:2601.07578v1 | full text | corrected |
| C-002 | Cheng et al., arXiv:2409.01365v1 | full text | corrected |
| C-003 | Guo et al., PRL 134, 226704 (2025), read as arXiv:2604.14012v1 | full text (no supplement) | confirmed |
| C-004 | Han et al., arXiv:2503.05545v1 | full text | confirmed |
| C-005 | Ortiz et al., Chem. Mater. 35, 9756 (2023), read as arXiv:2308.16138v2 | full text | confirmed |
| C-006 | Hou et al., PRL 114, 217203 (2015), read as arXiv:1503.03236v1 | full text | confirmed |
| C-007 | Onoda et al., PRL 97, 126602 (2006), read as arXiv:cond-mat/0605580v2 | full text | confirmed |
| C-008 | Nagaosa et al., RMP 82, 1539 (2010), read in part as arXiv:0904.4154v1 | full text | confirmed |
| C-009 | Anand et al., PRB 85, 014418 (2012), read as arXiv:1407.5201v1 | full text | confirmed |
| C-010 | Vistoli et al., Nat. Phys. 15, 67 (2019), read as arXiv:1909.09305v1; correction notice not read | full text | confirmed |
| C-011 | Topping and Blundell, J. Phys.: Condens. Matter 31, 013001 (2019), read as arXiv:2203.00989v1 | full text | confirmed |
| C-012 | Kimbell et al., Commun. Mater. 3, 19 (2022) | full text | confirmed |

## Appendix C: Limits of this review

- The published version and the publisher's page were not read (HTTP 403); the review is of arXiv v1.
- Cited works were read as arXiv versions. The supplement of [16] and the correction to [51] were not read. References [25], [26], [34], [37], [38], [41], [42], [48], [50] were not opened, and no finding rests on them.
- Plot values were read from rendered figures; reading uncertainties are a few percent on linear axes and about a factor of 1.3 on the log axes of Fig. 4.
- The estimate of 2 to 3x10^3 for the conductivity combines different crystals.
- No raw data were available.
