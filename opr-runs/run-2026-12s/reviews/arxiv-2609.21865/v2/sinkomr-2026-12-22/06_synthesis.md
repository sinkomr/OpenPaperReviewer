# Review of "Tunneling Spectroscopy Study of Low Temperature Baked Bulk Niobium for Superconducting RF Cavity Applications"

| | |
|---|---|
| Paper | arXiv:2609.21865v2 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the tunneling density of states of niobium coupons given SRF-cavity treatments and reports that regions with reduced gaps become rarer after low-temperature baking, attributes them to proximity-coupled hydrides, and links their fraction to the onset of the high-field Q-slope. The maps and the main gap near 1.51-1.56 meV stand, and most baked coupons show fewer reduced-gap junctions. The fractions rest on one coupon per state, and the abstract's "only 1%" leaves out a two-step coupon at 15%. The linear relation between minigap fraction and RF onset field is not established: its fourth point, labelled "Q-disease", pairs a literature field with an electropolished coupon of this study, on the strength of a cooldown the other coupons also had.

**In plain language.** The authors looked at small pieces of niobium to find weak spots that might limit particle-accelerator cavities, and saw fewer weak spots after gentle baking. That observation is reasonable but based on few samples. The graph saying performance falls in a straight line with the number of weak spots rests partly on a point that was assigned rather than tested.

## 2. What the paper establishes

- Every coupon's gap distribution peaks near the bulk niobium value (C-01, E-05).
- Spatial PCT mapping finds reduced-gap junctions, commonly on electropolished coupons, and two two-step coupons with about 1% (C-06, C-08).
- The cavity tests show the expected high-field Q-slope after electropolishing and its removal by baking, with about 40 and 51 MV/m (A-04); the residual resistances reproduce from Fig. 1b (A-02, E-07).
- One reduced-gap junction has a temperature dependence that a proximity bilayer describes (D-02).
- Also supported: RF values in the literature range (A-03), the two-step record from [6] (A-05), the native-oxide junction method (B-01) and Dynes-like typical spectra (B-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The linear onset-field correlation is not established (E-06)

Fig. 13 plots four points. The "Q-disease" point at 29% is the EP 200 µm coupon before annealing (Table II), placed at a literature Q-disease field of about 10 mT. The paper's reason is the slow PCT cooldown (pp.7-8, 14), but that hold is stated for the PCT measurements generally, including the EP 100 µm coupon plotted as "EP" at 25 MV/m. Longer EP may add hydrogen (p.9); that the 200 µm surface is Q-diseased is not shown. The same coupon after two-step baking (15%) is not plotted; the paper attributes its fraction to damage from the first cooldown, which is untested. The other points are one coupon each, two use EMAX as a lower bound for an onset, and the two bakes' fractions are not resolved from each other. What remains is a contrast between the EP and baked coupons of the EP 100 µm series, not a linear relation. Resolution: matched cavity and coupon sets with every coupon plotted.

### 3.2 Major

#### I-2: Minigap fractions and treatment comparisons rest on single, unequal coupons (C-02, C-03, C-04, C-09, F-01)

Table II gives 29% and 14% for EP coupons and 15%, 1% and 1% for two-step coupons. The abstract's "15-29% on EP" takes 15% from a baked coupon, and its "only 1%" omits the 15% one. p.5 quotes 32% and 14% where the table has 29% and 15%. p.9 warns that EP coupons vary, but the abstract and conclusion do not carry the warning. The 120 °C and two-step ranking (6% against 1%) is smaller than the coupon spread. Resolution: replicates, before/after on the same coupons, junction counts.

#### I-3: Coupon cooldown is not shown to match the cavities (B-02, E-02)

Coupons sit 2-3 h at 85 K, inside the hydride-forming range; the cavity cooldown is not described. p.8 acknowledges a slow cooldown, but the abstract and conclusion carry coupon statistics to cavity performance without it. E-02's averaged-gap argument uses the mean gap, which is not how surface resistance weights gaps; the losses of the low-gap regions would need to be computed.

#### I-4: Mechanism is a hypothesis stated too firmly (D-01, D-03, D-04, F-03)

The text itself reports that 25% of minigaps are not Usadel fits, an exception the abstract and conclusion drop. One junction's temperature dependence is extended to the "large majority". No measurement detects hydrides; oxide inclusions, oxygen-rich layers, carbides and magnetic scattering are not excluded. Resolution: cooldown-rate control and imaging at minigap sites.

#### I-5: RF gap comparisons depend on the fit formula (A-02, E-01)

Eq. (5) omits the 1/T (and logarithmic) prefactor given in the paper's Ref. [17] [C-001]. Refitting digitized Fig. 1b points: Eq. (5) gives 1.31/1.34/1.47 meV (reproducing Table I); with 1/T, 1.54/1.61/1.73; with 1/T and logarithm, 1.49/1.55/1.68. The EP "discrepancy" with PCT then disappears and the two-step "excellent agreement" becomes a 0.17-0.22 meV difference.

#### I-6: Residual-resistance agreement is weaker than stated (E-08)

On the paper's clean-limit curve, Table II's average Γ/Δ of 8% (120 °C coupon) predicts 18 nΩ against 7 nΩ measured, and 11-15% (EP 200 µm) predicts 33-57 nΩ. Gamma-fit means of 4-7% are closer. The agreement is one of order of magnitude.

#### I-7: Irreversible cooling influence (D-05)

The two arms differ in coupon and EP depth as well as cooling history, so no cooling effect is isolated. Resolution: split one EP coupon.

## 4. Minor and cosmetic points

- Priority (F-02): "first direct evidence" is contradicted by the paper's own Ref. [11], which reported tunneling on electropolished cavity-grade Nb before and after mild baking [C-004]. The abstract and conclusion make no priority claim.
- Fig. 14 (E-09): the fit is set by a literature cavity paired with the EP 200 µm coupon, and the printed units of λ³/2ρN are wrong (the SI value is 3.2×10^-14 m²/Ω). The paper says the trend needs more statistics.
- Breakdown estimate (E-04): the scaling from [29] gives 9.4 nm at 106 mT, not 12 nm, and the hydride penetration depth it assumes is not stated.
- Eq. (4) prints Δ where [17] has β; Eq. (3) has 4e/ħ for 4e²/ħ (B-03).
- "Two cavities" with three data sets; temperature range differs between text, caption and Fig. 1b (A-01).
- [9] proposes hydrogen-vacancy complexes, not interstitial oxygen (A-06; abstract read). [7] was not opened; by its title it does not add to the 50 MV/m statement (A-05).
- Defect size from one line cut (C-07); two-step effect at the large scale unresolved (C-05).
- d uses λ for ξS and assumes NN = NS (E-03); EP-depth dependence rests on one coupon each (D-06).
- Dynes Γ does not identify inelastic scattering (E-10); limiting role of the mapped regions not shown (F-04).
- Two equations numbered (5); "HQFS", "supercondutcing" typos. The arXiv listing title lacks the word "Temperature".

## 5. Concerns raised at intake

None (standard review).

## 6. References

Supports: [6], [11], [12] (preprint). Supports in part: [17], [27], [29], [28]. Does not support: [9] for interstitial oxygen. Not accessed: [7], [31], and [3], [30] were not opened. Not cited but relevant: Groll et al. 2018 [C-005].

## 7. Methods

Sound: cavity RF measurements and residual-resistance fits; spatial mapping at two scales; a repeat two-step coupon. Gaps: cryogenic history of coupons, one coupon per state, unreported fit parameters and counts, constant-prefactor RF fit, correlation plots with assigned points, no data statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) cavity tests and PCT on coupons with matched cooldown for each treatment, all coupons plotted; (2) a demonstrated Q-disease surface if that point is kept.

Then: PCT after fast and slow cooldown on one coupon; three or more coupons per treatment with count tables; Δ(T) on many minigap junctions; Mattis-Bardeen refit; cryogenic imaging at minigap sites.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: Gap distributions peak at bulk value | established |
| C-02: 15-29% minigaps on EP | established in part |
| C-03: 6% after 120 °C bake | established in part |
| C-04: Only 1% after two-step | established in part |
| D-01: Usadel describes minigap spectra | established in part |
| D-04: Normal regions attributed to hydrides | established in part |
| E-06: Linear relation of onset field and minigap fraction | not established |
| E-08: PCT broadening consistent with residual resistance | established in part |
| F-01: Direct evidence that baking suppresses degraded regions | established in part |
| F-03: Two-step reduction supports hydride-performance link | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two cavities, two treatments | 1 | Partially Supported | Minor | High |
| A-02 | RF gap values from the Arrhenius fit | 2 | Partially Supported | Major | High |
| A-03 | RF parameters agree with literature | 1 | Supported | none | Medium |
| A-04 | HFQS in EP, absent after bakes | 1 | Supported | none | High |
| A-05 | Two-step bake record gradients | 1 | Supported | none | High |
| A-06 | Interstitial oxygen as a proposed mechanism | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | PCT probes the as-oxidized surface | 1 | Supported | none | Medium |
| B-02 | Coupons match the cavities | 2 | Partially Supported | Major | High |
| B-03 | Minigap equation | 1 | Contradicted | Minor | High |
| B-04 | Most junctions follow Dynes | 1 | Supported | none | High |
| C-01 | Gap distributions peak at bulk value | 1 | Supported | none | High |
| C-02 | 15-29% minigaps on EP | 2 | Partially Supported | Major | High |
| C-03 | 6% after 120 °C bake | 2 | Partially Supported | Major | High |
| C-04 | Only 1% after two-step | 2 | Partially Supported | Major | High |
| C-05 | Two-step reduces minigaps on one coupon | 2 | Partially Supported | Minor | Medium |
| C-06 | Minigaps vanish on EP 100 µm two-step coupon | 1 | Supported | none | High |
| C-07 | Defect size about 15 µm | 2 | Partially Supported | Minor | Medium |
| C-08 | Third sample reproduces the gap statistics | 1 | Supported | none | High |
| C-09 | Two-step better than 120 °C | 2 | Partially Supported | Major | High |
| D-01 | Usadel describes minigap spectra | 2 | Partially Supported | Major | High |
| D-02 | Temperature dependence of one minigap junction | 2 | Supported | none | Medium |
| D-03 | Large majority of reduced gaps are proximity | 2 | Unsupported | Major | Medium |
| D-04 | Normal regions attributed to hydrides | 3 | Partially Supported | Major | Medium |
| D-05 | Irreversible cooldown damage | 2 | Unsupported | Major | High |
| D-06 | EP depth changes the minigap fraction | 2 | Unsupported | Minor | High |
| E-01 | RF and PCT gaps agree after two-step | 2 | Unsupported | Major | High |
| E-02 | Suppressed regions explain the EP gap | 2 | Unsupported | Major | High |
| E-03 | Normal-layer thickness from α | 2 | Partially Supported | Minor | High |
| E-04 | Proximity thickness compatible with HFQS onset | 3 | Partially Supported | Minor | Medium |
| E-05 | Treatments differ in minigap fraction, not main gap | 1 | Supported | none | High |
| E-06 | Linear relation of onset field and minigap fraction | 3 | Unsupported | Critical | High |
| E-07 | Rres of 5-7 nΩ corresponds to Γ/Δ of 4-5% | 1 | Supported | none | High |
| E-08 | PCT broadening consistent with residual resistance | 2 | Partially Supported | Major | High |
| E-09 | Fig. 14 fit confirms the model trend | 2 | Unsupported | Minor | High |
| E-10 | Inelastic scattering contributes to residual losses | 2 | Partially Supported | Minor | Medium |
| F-01 | Direct evidence that baking suppresses degraded regions | 2 | Partially Supported | Major | High |
| F-02 | First direct evidence of the baking effect | 2 | Contradicted | Minor | High |
| F-03 | Two-step reduction supports hydride-performance link | 3 | Partially Supported | Major | Medium |
| F-04 | Tunneling identifies weak regions | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gurevich and Kubo 2017 | full_text | confirmed |
| C-002 | Romanenko et al. 2013 | full_text | confirmed |
| C-003 | Fauchère and Blatter 1997 | full_text | confirmed |
| C-004 | Proslier et al. 2008 | full_text | confirmed |
| C-005 | Groll et al. 2018 | full_text | confirmed |
| C-006 | Grassellino et al. 2018 | full_text | confirmed |
| C-007 | Visentin et al. 2010 | abstract | confirmed |
| C-008 | Barkov et al. 2012 | abstract | confirmed |
| C-009 | Sung et al. (preprint) | full_text | corrected |
| C-010 | Eozenou et al. 2022 | none | unverified |
| C-011 | Bonin and Röth 1992 | none | unverified |

## Appendix C: Limits of this review

- JACoW, KEK, CORE and NSF-PAR hosts were blocked by the session network policy; [7] and [31] were not read, nor were [3], [30].
- Long sources were read in the passages relevant to the claims, not cover to cover.
- Junction counts and Fig. 1b, 13, 14 values were read from 300 dpi renders; counts carry about ±2.
- The patch-resistance estimate in E-02 assumes fully normal thin films with an assumed resistivity; no verdict rests on it alone.
- No raw spectra or code were available. No search for retractions beyond the pages opened.
