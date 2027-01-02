# Review of "Contrasting anisotropic lattice responses of the 5d^1 wolframites MgReO4 and ZnReO4"

| | |
|---|---|
| Paper | arXiv:2611.35074v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports temperature-dependent neutron powder diffraction on MgReO4 and ZnReO4 from 7 to 300 K. Both keep an average P2/c cell; ZnReO4 expands smoothly, while MgReO4 shows a plateau in b and a small minimum in c near 250 K, below a previously reported bulk anomaly at 275–280 K. The main observations stand, and the b plateau is clear. No Critical or Major problem was found. The main caveat concerns the robustness check: Le Bail fits reproduce a minimum in c, but its drop from the 190–210 K level is (0.33 ± 0.56)×10⁻⁴ Å, not distinguishable from zero, a sensitivity the supplement states. Two mechanisms offered for the heat-capacity feature do not account for its narrow, sharply falling shape.

**In plain language.** The authors cooled or warmed two related crystals and measured how their repeating unit changes size. One behaves ordinarily; in the other, one edge stops growing over a range of temperatures, which the data show clearly. A second edge shrinks very slightly, and how much it shrinks just above 200 K depends on how the data are analysed. Why it happens is not known, and the paper says so.

## 2. What the paper establishes

- No new reflections or splitting are resolved, and the average structure is described by P2/c (B-01).
- ZnReO4 expands monotonically, anisotropically, by about 0.20, 0.16 and 0.11 % in a, b and c (C-01, C-02).
- MgReO4 has a plateau in b of about 40–60 K, large compared with its errors and present in Rietveld and Le Bail fits (C-04).
- The Rietveld series of c passes through a shallow minimum near 250 K and rises strongly above it (C-05); the quoted differences reproduce from the plotted points (C-06).
- Le Bail fits of the BS patterns reproduce the b plateau and a minimum in c; its depth below the 200 K level is not resolved (D-01).
- a and V rise monotonically and β rises by 0.14°, levelling off above about 260 K (C-07, C-08, C-03, C-09).
- The cited bulk features and the proposal of a structural transition are reported accurately (E-01, E-02), and the paper claims only proximity to the lattice changes (E-03, E-04).

Done well: slice temperature ranges, fit statistics, fitting ranges and excluded regions are tabulated; a second detector bank and a second fitting method are shown, including where they are weaker; the origin is left open (F-10).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **Depth of the c dip in the Le Bail check (D-01, judged Supported).** Using the paper's windows, the drop from 190–210 K to 245–260 K is (1.75 ± 0.55)×10⁻⁴ Å in the Rietveld fits and (0.33 ± 0.56)×10⁻⁴ Å in the Le Bail fits (values read from the vector drawing of Figs. 3 and S4; formal errors). A minimum remains: from their own 27 K values, the lowest Le Bail c is 1.9×10⁻⁴ Å down (Rietveld 2.2×10⁻⁴ Å), and it rises strongly above 260 K. SM Sec. IV says the depth is sensitive to the refinement method; saying so in Sec. III.C would help. No BS Le Bail fit exists between 112 and 199 K, and the fits reuse the same patterns.

![Percentage change of c from all methods](figures/fig_s4_dc.png)

*Blue diamonds (BS Le Bail) and orange circles (Rietveld): both are lowest near 240–250 K, the blue points less far below their 200 K values. From Fig. S4 of Miniotaite et al., arXiv:2611.35074v1, CC BY 4.0; cropped to the Δc panel.*

- **No static check inside the anomaly (A-06).** MgReO4 static patterns are at 7, 50, 95, 120 and 300 K. Their c values sit 2.3–2.6×10⁻⁴ Å below the time slices at equal temperature; the offset is steady and does not affect trends within a series.
- **Error bars on the c dip.** They are FullProf values scaled by √χ² without a serial-correlation correction [C-002], and the 245–260 K window holds two slices. The quoted significance of about 3σ is probably an upper estimate (C-05, C-06).
- **Slope change at TN (B-02).** Not isolated from ordinary curvature; SM Sec. III says none is resolved.
- **Phonons and the heat-capacity feature (F-04).** The feature falls by about 7 J/(K mol) within 10 K above 275 K. Phonon heat capacity rises smoothly with temperature, and the cited ZrW2O8 result is a low-temperature Einstein contribution [C-008].
- **Short-range correlations and the feature (F-09).** Spin-chain maxima are broad on the scale of their own temperature [C-012]; the observed feature is not.
- **An untested instrumental alternative (E-01).** Apiezon N grease, a common thermal contact in relaxation calorimetry, has anomalies at 220–290 K [C-004]. Neither this paper nor the preprint of Ref. [9] says what was used. The susceptibility change at 280 K is separate evidence.
- **Source not read (F-02).** The 20 GPa stability result could not be checked.
- **Cosmetic (A-04).** Fig. 2a's MgReO4 "7K" labels (4.6777, 5.5766, 5.0120 Å, 91.8828°) are the 6.8 K time-slice values; the stated reference is 4.67746, 5.57642, 5.01176 Å, 91.8834° [C-001]. The curves use the stated reference.
- **Cosmetic (A-05).** Fig. S4 says each series is self-referenced; the static points are referenced to the time-slice value.
- **Data.** Available on request only; lattice parameters per slice are not tabulated.

## 6. References

Read and supporting their use: [8] [C-001], [9] [C-003], [14] [C-005], [20] [C-009], [22] [C-010], [23] [C-011], [25] [C-013]; [24] supports broad maxima but not the application to this feature [C-012]; [18] illustrates transverse-mode contraction in a cubic compound, not anisotropy [C-007]; [19] shows a low-energy phonon contribution, not a peak [C-008]. Not verified: [15], [16], [17], [7].

## 7. Methods

Ramp rates and slice widths are disclosed and adequate for features 40–80 K wide; there is one run per compound, in opposite directions. Refinement errors are formal. The Le Bail check is sound; it does not fix the depth of the c dip below the 200 K level. Exclusions are listed. Reference labels need correction. Heat-capacity mounting is not described. Data are not deposited.

## 8. What would settle the open questions

1. A repeat MgReO4 run with long static patterns at about 150, 200, 250 and 280 K, ideally on heating, analysed by both methods, or capacitance dilatometry on a dense pellet. This is the smallest set that decides the c minimum.
2. Correlation-corrected errors and a fit of c(T) against a smooth baseline.
3. A repeat heat-capacity run with the addenda procedure stated and a high-temperature grease or none.
4. Total scattering or Raman spectroscopy through 200–300 K, as the paper proposes.
5. A per-slice table of lattice parameters and errors.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: P2/c retained, no splitting resolved | established |
| C-01: ZnReO4 smooth anisotropic expansion | established |
| C-04: plateau in b | established |
| C-05: shallow minimum in c | established |
| C-07: a and V monotonic | established |
| D-01: Le Bail fits reproduce plateau and minimum | established; dip depth method-dependent |
| E-03: response extends toward T* | established |
| F-10: origin open, three candidates | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cooling rate | 1 | Supported | — | High |
| A-02 | consistent model | 1 | Supported | — | Medium |
| A-03 | compare within a series | 1 | Supported | — | High |
| A-04 | Fig. 2 reference values for MgReO4 | 1 | Contradicted | Cosmetic | High |
| A-05 | Fig. S4 referencing | 1 | Contradicted | Cosmetic | High |
| A-06 | static data as a cross-check | 2 | Partially Supported | Minor | High |
| B-01 | average symmetry | 2 | Supported | — | Medium |
| B-02 | slope change at TN | 2 | Unsupported | Minor | High |
| C-01 | ZnReO4 expansion | 1 | Supported | — | High |
| C-02 | ZnReO4 β | 1 | Supported | — | High |
| C-03 | smaller b and c expansion in MgReO4 | 1 | Supported | — | High |
| C-04 | b plateau | 2 | Supported | — | High |
| C-05 | c minimum | 2 | Supported | — | Medium |
| C-06 | dip depth numbers | 2 | Supported | — | High |
| C-07 | a and V monotonic | 1 | Supported | — | High |
| C-08 | β increase | 1 | Supported | — | High |
| C-09 | faster volume growth | 1 | Supported | — | High |
| D-01 | Le Bail reproduction | 2 | Supported | — | Medium |
| D-02 | SE bank less precise | 1 | Supported | — | High |
| E-01 | bulk features at T* | 2 | Supported | — | Medium |
| E-02 | proposal of a structural transition | 1 | Supported | — | High |
| E-03 | response extends toward T* | 2 | Supported | — | Medium |
| E-04 | possible connection | 2 | Supported | — | Medium |
| F-01 | wolframite anisotropy | 1 | Supported | — | Medium |
| F-02 | no transition to 20 GPa | 1 | Cannot Evaluate | Minor | Low |
| F-03 | phonon-driven anisotropy | 1 | Supported | — | Medium |
| F-04 | phonons and the heat-capacity feature | 2 | Unsupported | Minor | High |
| F-05 | Ba2MgReO6 transitions | 1 | Supported | — | High |
| F-06 | dynamic Jahn–Teller | 1 | Supported | — | Medium |
| F-07 | 200 meV splitting | 2 | Supported | — | Medium |
| F-08 | exchange hierarchy | 1 | Supported | — | High |
| F-09 | short-range correlations and the feature | 2 | Unsupported | Minor | Medium |
| F-10 | origin left open | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | U. Miniotaite et al., Evidence for crystal-field-selected octupolar order in wolframite oxides, arXiv:2503.18694v3 (v3, 2026; first posted 2025) | full_text | confirmed |
| C-002 | J.-F. Bérar and P. Lelann, E.s.d.'s and estimated probable error obtained in Rietveld refinements with local correlations, J. Appl. Crystallogr. 24, 1 (1991) | abstract | confirmed |
| C-003 | E. Nocerino et al., Magnetic nature of wolframite MgReO4, J. Phys.: Conf. Ser. 2462, 012037 (2023) | full_text | confirmed |
| C-004 | E. Dachs and A. Benisek, A sample-saving method for heat capacity measurements on powders using relaxation calorimetry, Cryogenics (2011) | full_text | confirmed |
| C-005 | D. M. Trots et al., Crystal structure of ZnWO4 scintillator material in the range of 3–1423 K, J. Phys.: Condens. Matter 21, 325402 (2009) | abstract | confirmed |
| C-006 | S. López-Moreno et al., Wolframite-type MgReO4 under pressure, J. Mater. Chem. C 14, 13277 (2026) | metadata | unverified |
| C-007 | T. Chatterji et al., Negative thermal expansion of ReO3, Phys. Rev. B 78, 134105 (2008) | abstract | confirmed |
| C-008 | A. P. Ramirez and G. R. Kowach, Large low temperature specific heat in the negative thermal expansion compound ZrW2O8, Phys. Rev. Lett. 80, 4903 (1998) | abstract | confirmed |
| C-009 | D. Hirai et al., Detection of multipolar orders in the spin-orbit-coupled 5d Mott insulator Ba2MgReO6, Phys. Rev. Research 2, 022063 (2020) | full_text | confirmed |
| C-010 | F. I. Frontini et al., Spin-orbit-lattice entangled state in A2MgReO6, Phys. Rev. Lett. 133, 036501 (2024) | abstract | confirmed |
| C-011 | I. Živković et al., Dynamic Jahn-Teller effect in the strong spin-orbit coupling regime, Nat. Commun. 15, 8587 (2024) | abstract | confirmed |
| C-012 | D. C. Johnston et al., Thermodynamics of spin S=1/2 antiferromagnetic uniform and alternating-exchange Heisenberg chains, Phys. Rev. B 61, 9558 (2000) | full_text | confirmed |
| C-013 | R. Baral et al., Giant spontaneous magnetostriction in MnTe driven by a novel magnetostructural coupling mechanism, Adv. Funct. Mater. 33, 2305247 (2023) | abstract | confirmed |
| C-014 | B. H. Toby, R factors in Rietveld analysis: how good is good enough?, Powder Diffr. 21, 67 (2006) | abstract | confirmed |
| C-015 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016) | abstract | corrected |
| C-016 | G. Zin Elabedine et al., CrystEngComm 27, 1619 (2025) | metadata | unverified |
| C-017 | G. D. Barrera et al., Negative thermal expansion, J. Phys.: Condens. Matter 17, R217 (2005) | metadata | unverified |
| C-018 | A. W. Sleight, New ternary oxides of pentavalent and hexavalent rhenium, Inorg. Chem. 14, 597 (1975) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [15], [16]: publisher refused access (and, for [15], the repository host is not allowed); [16] first abstract sentence only. Refs. [7], [17]: record only.
- Refs. [9], [24], [25] read as preprints.
- Ref. [21] was not opened; F-05 rests on Ref. [20].
- No raw data or refinement files: lattice parameters were read from the vector graphics of the figures, and no refinement was repeated.
- Figs. S2 and S3 were judged by eye; no peak widths or difference patterns could be computed.
