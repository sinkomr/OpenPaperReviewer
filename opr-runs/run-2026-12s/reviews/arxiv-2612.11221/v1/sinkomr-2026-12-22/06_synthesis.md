# Review of "Spectroscopic evidence of P-controlled Mn level hybridization in (Ga,Mn)(As,P)"

| | |
|---|---|
| Paper | arXiv:2612.11221v1 |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies 30 nm (Ga,Mn)(As,P) layers by ellipsometry and hard X-ray photoemission and concludes that adding phosphorus turns Mn states from hybridized, valence-band-like ones into localized, atomic-like ones. The spectra themselves show real composition-dependent features: extra broad optical weight at low P, a distinct maximum near 2.8 eV at y = 0.31, and valence features closer to the Fermi level with Mn. The central interpretation is not established. Neither technique measures Mn-state character, photoemission stops at y = 0.26, the maximum is seen in one composition, and the "atomic-like dd" assignment is untested, and the paper's own schematic draws a different process from the analogy offered for it. Several numbers also disagree between tables, figures and a cited source.

**In plain language.** The authors changed the arsenic-to-phosphorus ratio in a magnetic semiconductor and saw its light absorption and electron energies change. Those changes are real in the plots. The explanation for what the manganese atoms are doing goes further than the measurements can show.

## 2. What the paper establishes

- A sample series with lattice data (A-01) and higher Curie temperatures after annealing (A-02, in part).
- Mn-doped low-P layers have broad extra optical weight at 2-2.8 eV that falls on annealing (B-11, B-12); free-carrier weight at low energy is largest at y = 0.11 (B-03, B-04).
- The y = 0.31 layer has a distinct maximum near 2.8 eV, before and after annealing (within B-16).
- Ga(As,P) reference gaps rise with P, and fitted Mn-layer gaps stay within 1.47-1.50 eV (B-05, B-08).
- Valence features of Mn-doped layers lie closer to the Fermi level than those of the Mn-free layers measured (C-01), and the constant-energy maps pair up as described (C-03).
- At fixed nominal Mn, the y = 0.26 layer has deeper valence features than the y = 0.11 layer, as in the Mn-free pair (C-02); one layer each and no uncertainties.
- Using Mn-free references and bulk-sensitive 3.3 keV photoemission at 25 K is sound practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The dd assignment of the 2.8 eV peak (D-05)

The only evidence is one maximum in one layer and an analogy to a II-VI material that was not opened here. Fig. 5 draws a transition from the Mn2+ d level to in-gap Mn levels, not the intra-shell spin-flip excitation that the analogy refers to. A rough estimate (assumption: about one unit of <ε2> belongs to the peak) gives α of order 4e4 cm^-1, far more than expected from recollection for spin-forbidden Mn2+ lines; that comparison is unverified. A shifted E1 critical point or stack optics are not excluded. Resolved by magneto-optics and a Mn-free reference of matching P and thickness.

#### I-2: The crossover is inferred, not demonstrated (D-06)

No measurement probes Mn orbital character or localization. Photoemission (Figs. 3, 4) covers y ≤ 0.26, while the sharp feature is at y = 0.31. Independent transport work does report that P localizes holes [C-002], so the trend is plausible; the claim that these results demonstrate it is what fails. Resolved by Mn-selective spectroscopy on y = 0.11, 0.26 and 0.31.

### 3.2 Major

#### I-3: Direction and size of the hybridization change (A-04, D-01, D-02)

A deeper acceptor level with P is established elsewhere [C-001] but not measured here. The introduction says this weakens p-d hybridization; the paper's own refs. [11] and the uncited Stone et al. expect stronger Mn-d to anion-p hybridization in the phosphide [C-001, C-002], and Fig. 5 draws the valence band approaching the d level. The paper needs to say which hybridization it means (acceptor level with valence band, or p-d coupling) and measure it. Composition is nominal and T_C and hole density also change.

#### I-4: One sharp peak in one composition, and the fits do not carry the narrative (B-16, B-17)

The spectra are of the film-on-GaAs stack (B-01, section 4). "Sharp, annealing-resistant at high P" rests on one composition, and Table II gives a width of 0.656 ± 0.08 eV as-grown at y = 0.31, not smaller than 0.339 ± 0.5 eV at y = 0.11, halving on annealing. No broadening trend toward low P is resolved. Resolved by showing the optical model, fit components and correlations.

#### I-5: Fermi-level pinning (B-09)

A flat fitted E0 does not locate the Fermi level, and on a GaAs substrate the film gap is weakly constrained.

#### I-6: Interpretation of the annealing response (D-04)

No reason is given why weakening on annealing indicates valence-band-like states; surface oxidation is not excluded.

#### I-7: Assignment of the low-P features (D-03)

The weight comes with Mn doping, but which states are involved is not identified.

#### I-8: Platform claim (E-01)

(Ga,Mn)(As,P) was already used as a tunable platform; controlled tuning of hybridization depends on I-2 and I-3.

## 4. Minor and cosmetic points

- Fig. 1 shows pseudo-dielectric functions of the whole stack, as its caption says, while the text calls them the layers' dielectric function; a feature near 1.42 eV in every sample fits the GaAs substrate (B-01).
- Fig. 2 plots about 1.406 and 1.435 eV for GaAs and (Ga,Mn)As where the arXiv version of [35] gives 1.426 and 1.386 eV [C-005] (journal version not opened); the constancy of E0 stated for 0.11 < y < 0.31 does not use these points (B-13).
- The P-induced photoemission shift rests on one layer per composition, has no uncertainties and is only about 0.1 eV near the Fermi level (note to C-02).
- Fig. 2(c) exchanges as-grown and annealed E_L relative to Table II (B-15).
- Fig. 2(b) plots misfit, not out-of-plane strain (B-14).
- "Does not exceed 1.495 eV" against 1.500 eV in Table II (B-07).
- "Consistently lower" E0 is not resolved at y = 0.11 (B-06).
- Hole concentrations with uncertainties up to several times their value, one at the total Mn density; m* missing (B-10).
- "0.4 eV" is an extrapolation; measured pairs differ by about 0.3 eV (C-07); the comparison with Gray et al. needs the number taken (C-08).
- Density of states at E_F, contour diameter and the X-point light-hole label are weakly supported (C-04, C-05, C-06).
- Level-occupancy and lattice-shift scenarios are asserted (B-18, D-08); annealing mechanism not measured (A-02).
- Ref. [10] is cited as page 822; the record gives 443. Ref. [20] has "[url]". Ref. [2] has a stray "et al.".

## 6. References

Supports: [39] for its GaAs/GaN statement. Supports in part: [11] (binding energy, not the hybridization direction), [12]. Does not support the plotted values: [35] (arXiv version). Could not access well enough: [37], [38], [42]. Uncited but relevant: Stone et al., arXiv:0807.3722.

## 7. Methods

Ellipsometry: references and three angles are good; the layer model, fit curves and correlations are absent. Photoemission: bulk-sensitive and cold, with references; shifts lack uncertainties and matched compositions. Samples: lattice data given, composition and surface state not. Consistency: several table-figure mismatches. Availability: supplement not supplied, "[url]" in its reference.

## 8. What would settle the open questions

Smallest set for the Critical findings (marked *):

1. *XAS/XMCD or resonant photoemission of Mn 3d weight on y = 0.11, 0.26, 0.31.
2. *Magneto-optical spectroscopy across 2-3 eV, with a Mn-free Ga(As0.69P0.31) reference of equal thickness.
3. Layer-resolved ε2 with model, fit components and covariance; a second high-P layer.
4. HARPES at y = 0.31 and Mn-free references at matched y, with edge uncertainties.
5. Measured composition; oxide etch before and after annealing.
6. Corrected Fig. 2 and Table II; the supplement and data in a repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: P said to weaken p–d hybridization | established in part |
| B-11: Broad low-P features | established |
| B-12: Weakening on annealing | established |
| B-16: Sharp robust peak at high P | established in part |
| C-01: Mn raises the valence band | established |
| C-02: P lowers the band at constant Mn | established |
| D-01: P separates Mn levels from valence band | established in part |
| D-02: Systematic tuning of hybridization | established in part |
| D-03: Low-P features assigned to hybridized states | established in part |
| D-05: Peak assigned to atomic dd transitions | not established |
| D-06: Crossover demonstrated | not established |
| E-01: Versatile platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample set | 1 | Supported |  | Medium |
| A-02 | Effect of annealing | 1 | Partially Supported | Minor | Medium |
| A-03 | Acceptor binding energies | 1 | Supported |  | High |
| A-04 | P said to weaken p–d hybridization | 2 | Partially Supported | Major | Medium |
| B-01 | Dielectric functions of the layers | 1 | Partially Supported | Minor | High |
| B-02 | Common spectral shape | 1 | Supported |  | High |
| B-03 | Free-carrier weight at y=0.11 | 1 | Supported |  | Medium |
| B-04 | Free carriers weaken with P | 1 | Supported |  | Medium |
| B-05 | Reference gap rises with P | 1 | Supported |  | Medium |
| B-06 | Mn layers have lower gap | 2 | Partially Supported | Minor | Medium |
| B-07 | Upper bound on E0 | 1 | Contradicted | Minor | High |
| B-08 | Gap nearly constant | 1 | Supported |  | Medium |
| B-09 | Fermi-level pinning | 2 | Unsupported | Major | Medium |
| B-10 | Hole concentrations from Drude fit | 1 | Partially Supported | Minor | High |
| B-11 | Broad low-P features | 1 | Supported |  | Medium |
| B-12 | Weakening on annealing | 1 | Supported |  | High |
| B-13 | Literature points in Fig. 2 | 1 | Contradicted | Minor | Medium |
| B-14 | Fig. 2(b) strain axis | 1 | Contradicted | Minor | High |
| B-15 | E_L versus P in Fig. 2(c) | 1 | Contradicted | Minor | High |
| B-16 | Sharp robust peak at high P | 2 | Partially Supported | Major | High |
| B-17 | Broadening toward low P | 2 | Unsupported | Major | High |
| B-18 | Level occupancy from annealing | 2 | Unsupported | Minor | Medium |
| C-01 | Mn raises the valence band | 2 | Supported |  | Medium |
| C-02 | P lowers the band at constant Mn | 2 | Supported |  | Medium |
| C-03 | Two groups of maps | 1 | Supported |  | Medium |
| C-04 | Larger edge contour with Mn | 1 | Partially Supported | Minor | Medium |
| C-05 | Highest DOS at E_F | 1 | Unsupported | Minor | Medium |
| C-06 | Assignment of 3 and 7 eV maxima | 1 | Partially Supported | Minor | Low |
| C-07 | 0.4 eV shift with Mn | 2 | Partially Supported | Minor | High |
| C-08 | Agreement with Gray et al. | 2 | Partially Supported | Minor | Low |
| C-09 | Edge visible despite shift | 1 | Supported |  | Medium |
| D-01 | P separates Mn levels from valence band | 2 | Partially Supported | Major | Medium |
| D-02 | Systematic tuning of hybridization | 2 | Partially Supported | Major | Medium |
| D-03 | Low-P features assigned to hybridized states | 2 | Partially Supported | Major | Medium |
| D-04 | Weakening implies valence-band character | 2 | Unsupported | Major | Medium |
| D-05 | Peak assigned to atomic dd transitions | 3 | Unsupported | Critical | Medium |
| D-06 | Crossover demonstrated | 3 | Unsupported | Critical | Medium |
| D-07 | Mahadevan–Zunger framework | 1 | Supported |  | High |
| D-08 | Favoured scenario for high P | 2 | Unsupported | Minor | Medium |
| E-01 | Versatile platform | 1 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scarpulla et al. 2005 | full_text | confirmed |
| C-002 | Stone et al., arXiv:0807.3722 | full_text | confirmed |
| C-003 | Mahadevan and Zunger 2004 | full_text | confirmed |
| C-004 | Gray et al. 2012 | abstract | confirmed |
| C-005 | Yastrubchak et al. 2011 | full_text | confirmed |
| C-006 | Dobrowolska et al. 2012 | abstract | confirmed |
| C-007 | Chapman and Hutchinson 1967 | metadata | unverified |
| C-008 | Aspnes and Studna 1983 | metadata | unverified |
| C-009 | Lee and Ramdas 1984 | none | unverified |
| C-010 | Dong et al. 2021 | metadata | unverified |
| C-011 | Yu et al. 2002 | metadata | unverified |
| C-012 | Edmonds et al. 2004 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement (XRD, SQUID, SE fit procedure, Table 1s) was not available.
- Some publisher pages were blocked by the network settings or bot checks; [37], [42], the journal version of [35] and the full text of [38] were not read.
- Lee and Ramdas [37]: record confirmed, text not read [C-009].
- The Mn2+ dd intensity comparison and the GaAs X-point assignment rest on recollection.
- Values from plots were read by hand or digitized from embedded images; no raw data.
