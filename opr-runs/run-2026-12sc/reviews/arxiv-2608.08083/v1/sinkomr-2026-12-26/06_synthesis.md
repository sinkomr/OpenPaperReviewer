# Review of "Effects of high-pressure synthesis on phase formation and superconducting properties of PrFeAsO1-xFx"

| | |
|---|---|
| Paper | arXiv:2608.08083v1 |
| Notices on the paper | none found (arXiv listing and Crossref record of the published version, doi:10.1016/j.physc.2026.1354944; publisher page not opened) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper treats ambient-pressure PrFeAsO1-xFx pellets (nominal x = 0.2, 0.3, 0.5) at 0.5 GPa and 950 °C and compares them with the untreated material. It establishes visible densification, less PrOF at x = 0.2 and 0.3, much more PrOF and PrAs at x = 0.5, a broader resistive transition at x = 0.2 and only a modest Jc gain there. The largest superconducting claims do not stand. The 6 K rise in Tc at x = 0.3 comes from an onset placed on a flat, noisy tail, while a larger tail in the x = 0.5 specimen is passed over to report a 2 K fall. This is the most important finding.

**In plain language.** The authors squeezed and reheated three superconducting samples and asked whether they got better. The treatment clearly made them denser. The data shown do not show that it raised the superconducting temperature by several degrees in one sample or damaged superconductivity in another. Resistance measurements and properly scaled magnetic data would settle it.

## 2. What the paper establishes

- B-03: the HP-treated x = 0.2 and 0.3 pieces are visibly denser than the ambient ones.
- A-03, A-04: FeAs disappears at x = 0.3; PrOF and PrAs grow strongly at x = 0.5.
- C-02, C-04: the x = 0.2 resistive transition is broader after treatment, with metallic behaviour above it.
- E-01, E-02, E-03: by a standard Bean analysis, Jc at x = 0.2 rises by only about 1.5 times despite densification. The ambient curve agrees with the authors' earlier one [C-001].
- F-09, F-11: the 52 K report under high-pressure synthesis is correctly cited [C-003], and one processing condition cannot settle what is optimal.

The XRD scans are long and finely stepped, and the paper states plainly that transport and Jc were not measured on two specimens and why.

## 3. Main problems

### 3.1 Critical

#### I-1: The +6 K and -2 K changes in magnetic Tc have no consistent criterion (D-02, D-05, F-04)

Figure 5(b) gives 52.7 K for x = 0.3_HIP. The ZFC curve has no clear onset break there: relative to its 5 K value it reads about -0.099 at 46 K, -0.051 at 50 K, -0.036 at 52.7 K and -0.026 at 58 K. The x = 0.5_HIP curve in Fig. 5(c) reads -0.099, -0.092, -0.082 and -0.048 at the same temperatures, a larger signal, yet its Tc is marked at the knee, 46.5 K. Both HP curves have knees near 45 to 46 K. If the tails are background, x = 0.3 shows no onset rise. If they are superconductivity, x = 0.5 shows no fall. A fixed threshold does not rescue the -2 K: read at 3% of the 5 K signal, the HP curve at x = 0.5 is about 15 K above the ambient one (a diagnostic reading, not a Tc). The x = 0.5_HIP curve was also taken at 100 Oe against 20 Oe for the ambient data [C-001].

The paper argues that missing transport data for these two specimens does not change its conclusions (p. 17). These are the specimens for which it matters most. The authors' earlier ambient data include a resistive onset of 48.3 K at x = 0.3 and up to 52.3 K at nominal x = 0.7 [C-001].

![Fig. 5(b) and 5(c) side by side](figures/fig5bc_onsets.png)

*What to look at: the lower curve of each HP pair between 45 and 60 K, and where the two arrows sit on it. From Fig. 5 of Singh et al., arXiv:2608.08083v1; cropped to panels (b) and (c) and placed side by side.*

To resolve: absolute susceptibility to above 70 K at one field, one stated onset construction for all six curves, and resistivity of both specimens.

#### I-2: Suppression of superconductivity at x = 0.5 is not shown (D-06, D-07)

The stated evidence is a lower Tc (I-1), a weaker diamagnetic response and a larger ZFC-FC separation. Curves normalized to their own 5 K value cannot show a weaker response; the paper says a larger field was needed for that reason but gives no moments. The separation depends on temperature. In normalized units it is larger after HP-HTS between about 15 and 45 K (0.17 against 0.01 at 30 K) and much smaller at 5 K (0.21 against 0.82). Impurity growth is real (A-04), so a smaller superconducting fraction is plausible, but it was not measured.

To resolve: matched-field absolute ZFC and FC data for both x = 0.5 specimens, and resistivity.

### 3.2 Major

#### I-3: The 1 K rise at x = 0.2 is not established as an overall Tc enhancement (D-01, C-01)

The resistive onset is higher (48.5 against 47 K, Fig. 6(b)), but the midpoint is about 0.7 K lower, the 10% point about 2 K lower and zero resistance over 4 K lower (read from Fig. 4, ±0.5 K). The magnetic onsets (46.5 and 47.5 K) are placed by arrows with no construction, and the error bars drawn in Fig. 6(b) are not explained. The higher resistive onset is shown and the paper reports the broadening; what needs narrowing is the reading of it as a higher Tc. The HP specimen does screen more completely at intermediate temperature. One specimen was measured per condition. State the criteria and repeat on a second piece.

#### I-4: PrAs at x = 0.2 goes the opposite way from the text (A-01, A-02)

Figure 1(a) shows a clear PrAs reflection near 29.6° after treatment and none resolvable before. The text says its intensity was reduced. PrOF does fall, and x = 0.3 does improve, so the phase-formation claim survives in narrower form. Rietveld phase fractions, which the authors' refinements should already contain, would settle it.

#### I-5: The fluorine gain is not quantified reliably (B-01, B-02, F-02)

No EDX standards, deconvolution, spot count or error definition are given. The ambient surfaces are far rougher than the treated ones, and topography can cause very large EDS errors [C-010] (abstract read). The F K and Fe L lines nearly overlap (recalled, not checked). A smaller a axis and less PrOF suggest some extra F entered the lattice at x = 0.2 and 0.3. The statement that Tc follows the EDX fluorine is not shown by Fig. 6: the gain in x_act is +0.08, +0.05 and +0.13 while the change in Tc is +1, +6.7 and -2.5 K, and x_act = 0.25 appears at both 49 and 52.7 K. WDS on polished sections would resolve this.

#### I-6: Pressure is not separated from the second heat treatment (A-06, F-03)

The HP pellets also received 1 h at 950 °C in a Ta capsule. No zero-pressure run was made, although the group's Sm1111 study used one [C-004]. Lattice changes and broadening cannot be assigned to pressure, and residual strain was not measured. Run the same treatment at ambient pressure.

#### I-7: A solubility limit is inferred from one composition (A-07)

More PrOF and PrAs at x = 0.5 shows decomposition on this treatment. It does not locate a fluorine solubility limit. The authors' earlier ambient series places an effective limit near nominal x = 0.7 [C-001]; a lower limit under pressure is possible but needs a composition series.

#### I-8: Grain connectivity is inferred indirectly (B-04)

At x = 0.2 the 1.5-times Jc gain and the images are consistent with better connectivity. Resistivity is only normalized, and its normal-state ratio does not point to less scattering. At x = 0.3 there is no transport measure. Give absolute resistivity and Jc.

#### I-9: The composition-dependence conclusion is only partly shown (F-01)

The secondary-phase response does differ with composition. The superconducting part rests on I-1, and the "interplay" said to govern it was not tested.

## 4. Minor and cosmetic points

- D-03: the x = 0.2_HIP transition is sharper in normalized units; a larger absolute diamagnetic response is not shown.
- A-05: a and V do not both shrink in all cases; V at 0.3 changes within error and both increase at 0.5.
- B-05: "more homogeneous" is not measured, and 0.5_HIP shows cracks and patches.
- C-03: inhomogeneity is plausible; strain and composition as causes are untested.
- D-04: the ZFC-FC separation is smaller below about 25 K and larger above it; an "enhanced diamagnetic response" is not shown.
- F-05: the Sm1111 preprint reports nearly unchanged Tc and Jc, slightly better at its 900 °C optimum [C-004]; clear gains in both hold for refs. [12] and [18].
- F-06: the published abstract of ref. [18] gives Jc almost twice the parent; larger factors are in the preprint body [C-005].
- F-07: ref. [4] has no high-gas-pressure procedure [C-001].
- F-08: ref. [22] used a cubic anvil, not a diamond-anvil cell [C-002].
- F-10: broadening attributed to ref. [28] could not be checked; only its abstract was read [C-007].
- Not registered as claims: the Fig. 1(d) legend (PrAs) and caption (FeAs) disagree; x_act for ambient x = 0.2 is 0.11 in Fig. 6(a) and 0.12 in the text; Fig. 3 labels Pr2O3 grains without saying how they were identified.

## 6. References

Refs. [12] and [23] support their use. Refs. [4], [7], [15], [18] and [24] support in part. Ref. [22] contradicts the apparatus named for it. Ref. [28] could not be read beyond its abstract. Ref. [21] differs only in year from the registry record.

## 7. Methods

XRD data collection is sound, but no phase fractions are reported. The Bean analysis is standard. Magnetization lacks absolute units, one onset criterion and matched fields. Resistivity exists for one pair. EDX is undocumented. There is no zero-pressure control, no replicate of any HP specimen, unexplained error bars on Tc, and data are available only on request.

## 8. What would settle the open questions

1. Absolute ZFC/FC susceptibility to above 70 K at one field for all six specimens, with one onset construction. (Needed for both Critical findings.)
2. Resistivity of x = 0.3_HIP and 0.5_HIP. (Needed for both Critical findings.)
3. Zero-pressure 950 °C, 1 h controls.
4. Rietveld phase fractions.
5. WDS fluorine on polished grains.
6. A second piece per condition.

Items 1 and 2 are the smallest set.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: better phase formation at x = 0.2, 0.3 | established in part |
| B-01: more fluorine incorporated | established in part |
| B-03: denser microstructure | established |
| B-04: better grain connectivity | established in part |
| C-01: resistive onset up about 1 K | established in part |
| D-01: magnetic Tc up about 1 K at x = 0.2 | established in part |
| D-02: Tc up about 6 K at x = 0.3 | not established |
| D-06: superconductivity suppressed at x = 0.5 | not established |
| E-01: only marginal Jc gain | established |
| F-01: strongly composition dependent | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase formation improves at x = 0.2 and 0.3 | 2 | Partially Supported | Major | High |
| A-02 | PrAs intensity reduced at x = 0.2 | 1 | Contradicted | Major | High |
| A-03 | FeAs gone at x = 0.3 | 1 | Supported | none | High |
| A-04 | More PrOF and PrAs at x = 0.5 | 1 | Supported | none | High |
| A-05 | a and V shrink after HP-HTS | 1 | Partially Supported | Minor | High |
| A-06 | Anisotropic change means permanent pressure-induced modification | 2 | Unsupported | Major | High |
| A-07 | Fluorine solubility limit exceeded at x = 0.5 | 2 | Unsupported | Major | Medium |
| B-01 | More fluorine incorporated at x = 0.2 and 0.3 | 2 | Partially Supported | Major | Medium |
| B-02 | EDX fluorine values | 2 | Unsupported | Major | Medium |
| B-03 | Denser microstructure at x = 0.2 and 0.3 | 2 | Supported | none | Medium |
| B-04 | Improved grain connectivity at x = 0.2 and 0.3 | 2 | Partially Supported | Major | Medium |
| B-05 | Denser and more homogeneous in all compositions | 2 | Partially Supported | Minor | Medium |
| C-01 | Resistive onset rises by about 1 K | 2 | Partially Supported | Major | High |
| C-02 | Broader resistive transition | 1 | Supported | none | High |
| C-03 | Broadening attributed to strain and compositional variation | 2 | Partially Supported | Minor | Medium |
| C-04 | Metallic normal state | 1 | Supported | none | High |
| D-01 | Magnetic Tc up about 1 K at x = 0.2 | 2 | Partially Supported | Major | Medium |
| D-02 | Magnetic Tc up about 6 K at x = 0.3 | 3 | Unsupported | Critical | High |
| D-03 | Stronger diamagnetic response after HP-HTS | 2 | Partially Supported | Minor | Medium |
| D-04 | Smaller ZFC-FC separation at x = 0.3 after HP-HTS | 2 | Partially Supported | Minor | High |
| D-05 | Tc falls about 2 K at x = 0.5 | 2 | Unsupported | Major | High |
| D-06 | Superconductivity suppressed at x = 0.5 | 2 | Unsupported | Critical | Medium |
| D-07 | Enhanced ZFC-FC separation at x = 0.5 | 2 | Unsupported | Major | Medium |
| E-01 | Only a marginal Jc gain | 2 | Supported | none | Medium |
| E-02 | Densification alone insufficient for Jc | 2 | Supported | none | Medium |
| E-03 | Bean-model Jc | 1 | Supported | none | Medium |
| F-01 | Composition-dependent effectiveness | 2 | Partially Supported | Major | High |
| F-02 | Tc follows fluorine content | 2 | Unsupported | Major | Medium |
| F-03 | Two concurrent effects of HP-HTS | 2 | Unsupported | Major | High |
| F-04 | Transport absence does not alter conclusions | 2 | Unsupported | Major | High |
| F-05 | Sm1111 and others improved both Tc and Jc | 1 | Partially Supported | Minor | Medium |
| F-06 | Fe(Se,Te) gains | 1 | Partially Supported | Minor | Medium |
| F-07 | HP procedure follows refs [7] and [4] | 1 | Partially Supported | Minor | Medium |
| F-08 | Karpinski crystals grown in diamond-anvil cells | 1 | Contradicted | Cosmetic | High |
| F-09 | Prior HP synthesis reached 52 K | 1 | Supported | none | High |
| F-10 | Pressure broadens transitions in situ | 1 | Cannot Evaluate | Minor | Low |
| F-11 | Further optimization needed | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Singh et al., Electronic phase diagram and enhanced superconductivity in fluorine-doped PrFeAsO1-xFx, J. Alloys Compd. 1072, 188942 (2026) | full_text | confirmed |
| C-002 | J. Karpinski et al., Single crystals of LnFeAsO1-xFx and Ba1-xRbxFe2As2, Physica C 469, 370 (2009) | full_text | confirmed |
| C-003 | Z.-A. Ren et al., Superconductivity at 52 K in iron based F doped layered quaternary compound Pr[O1-xFx]FeAs, Mater. Res. Innov. 12, 105 (2008) | full_text | confirmed |
| C-004 | M. Azam et al., High-pressure growth effects on the superconducting properties of Sm-based oxypnictide superconductors, Ceram. Int. 51, 13734 (2025) | full_text | confirmed |
| C-005 | M. Azam et al., High-Pressure Synthesis and the Enhancement of the Superconducting Properties of FeSe0.5Te0.5, Materials 16, 5358 (2023) | full_text | confirmed |
| C-006 | M. Manasa et al., Enhancement of Superconducting Properties of Polycrystalline CaKFe4As4 by High-Pressure Growth, IEEE Trans. Appl. Supercond. 34, 7300605 (2024) | full_text | confirmed |
| C-007 | S. Arumugam et al., Effect of pressure on normal and superconducting state properties of PrFeAsO0.6Fy, Sci. Rep. 7, 11731 (2017) | abstract | confirmed |
| C-008 | P. Singh et al., Effect of Mn substitution on superconductivity in PrFeAs(O,F): Role of magnetic impurities, J. Phys. Chem. Solids 218, 113933 (2026) | full_text | confirmed |
| C-009 | P. Singh et al., High-pressure growth effect on the properties of high-Tc iron-based superconductors: A short review, Cryogenics 147, 104028 (2025) | full_text | confirmed |
| C-010 | D. E. Newbury and N. W. M. Ritchie, Is Scanning Electron Microscopy/Energy Dispersive X-ray Spectrometry (SEM/EDS) Quantitative?, Scanning 35, 141 (2013) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1 and S2 were not available; the publisher page of the published version was not opened, and the published text may differ from arXiv v1.
- Most sources were read as arXiv preprints. Ref. [28] and Newbury and Ritchie were read as abstracts only; [28] was not reached after trying the publisher, Europe PMC, NCBI and an arXiv title search.
- Refs. [19], [20], [21] and the other background references were checked for record only (or not read).
- Values read from figures carry the stated reading uncertainties. No raw data were available.
- The X-ray line energies in I-5 are recalled, not checked.
