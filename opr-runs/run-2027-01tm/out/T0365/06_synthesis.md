# Review of "Coalescence of Multiple Topological Orders in Quasi-One-Dimensional Bismuth Halide Chains"

| | |
|---|---|
| Paper | arXiv:2512.08239v1 (published as Nat. Commun. 16, 1163, doi:10.1038/s41467-025-56593-4) |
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

The paper grows Bi4(Br1-xIx)4 crystals across the full composition range and uses STEM, ARPES on two faces, transport and DFT to propose a sequence of topological phases, including coexisting strong and higher-order topology near x=0.8. The structural series and the change in the (100) surface spectrum at Z-bar between x=0.62 and 0.8 are real results. The main claims are stronger than the evidence. The reported bulk-gap minimum comes from a gap measured between the half-maximum edges of broad peaks; the fitted peak positions in the paper's own table show no dip at 62% and no approach to zero. The higher-order half of the "composite" phase rests on calculation, with no edge-state measurement at that composition.

**In plain language.** The authors change the mix of bromine and iodine in a chain-like crystal and argue that its electronic "topology" changes in steps. They show that the crystal and its surface electrons do change. The claim that the energy gap closes on the way is not shown by their measurement, and the claimed combined state has not been observed directly.

## 2. What the paper establishes

- Iodine substitutes for bromine; the lattice expands mainly between the chains; α', γ and α stackings are imaged (A-01 to A-03). The STEM series across compositions is a strength.
- Near-E_F bulk states on the (001) face sit at M-bar (B-01).
- A DFT model of ordered x=0.75 shows a parity change at L (B-05).
- The γ compound's weak-topological assignment agrees with prior work (C-05).
- A layer-resolved calculation accounts for two gapped surface Dirac features (C-06, D-07).
- The x=0 compound is a higher-order insulator in this and prior work (D-01).
- At x=0.8 the second derivative shows two crossings at Γ-bar and one at Z-bar (within the limits of C-03).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The bulk-gap minimum and closing depend on an edge-to-edge definition (B-02, B-03, B-06)

The gap is taken between the half-maximum edges, so it equals the peak-centre separation minus the mean width. From Supp. Table 1, the centre separations are 210, 193, 138, 145, 144 and 249 meV for x = 0, 0.25, 0.5, 0.62, 0.8, 1; the quoted gaps are 135, 77, 48, 17, 29, 137 meV. The 17 meV "minimum" at 62% arises because the two peaks are widest there (mean width 129 meV). The separation does narrow by about a third from x=0, but is flat from 50% to 80%. Fig. 4d draws error bars on the edge values without explaining them. The x=0.25 valence entry is misprinted (−22.9; about −229 is needed and matches Supp. Fig. 5b). The paper's STS gaps for x=0 (0.28, 0.22 eV) are closer to the centre separation than to 135 meV. Surface gaps, by contrast, are measured peak to peak. The zero at x≈0.73 in Fig. 4d has no ARPES sample; it is placed at the one metallic resistance sample, which the supplement calls only a hint, and the DFT values (Fig. R14) reach 10.7 meV, not zero. One photon energy (21.2 eV) was used although k⊥ broadening can be a large part of the short zone along this direction [C-009]. A transition between 0.62 and 0.8 remains plausible from DFT and the surface spectra. Resolve with position-based gaps with uncertainties, a photon-energy scan and samples at 0.70-0.76.

![Peak separation, width and edge gap against iodine content](figures/bulk_gap_decomposition.png)

*The dip of the quoted gap (triangles) at 62% follows the widths; the peak separation (circles) is flat from 50% to 80%. Redrawn by this review from Supplementary Table 1 of Zhong et al., doi:10.1038/s41467-025-56593-4 (CC BY-NC-ND); new plot of tabulated values, with the x=0.25 valence centre taken as −229 meV.*

#### I-2: Coexisting higher-order topology is not observed (D-03, D-04)

At x=0.8 only (100) surface spectra bear on the composite phase; no hinge or step-edge state is measured. The paper notes that the inversions give Z4 = 3, a strong insulator, in the original theory; odd Z4 does not separately diagnose higher order [C-003]. A hybrid phase is possible and has been reported for α-As, on the basis of STM imaging of step-edge states [C-004]. The ribbon calculation offered here plots its "hinge" branches at about -46 to -43 meV, while the surface gap of the same model is 10.2 meV, near -12 to -2 meV, and this offset is not explained. State the composite phase as a prediction, or image the edge states.

#### I-3: The Z-bar single cone and the strong-insulator assignment (C-03, C-04, D-02)

The Γ-bar against Z-bar contrast in second derivatives is good evidence of a change. The same processing resolves two crossings at Γ-bar, but this does not yet exclude a second band at Z-bar that is unresolved or suppressed: the raw Z-bar EDCs are a single broad hump (Supp. Figs. 9e, 10e), the Z-bar "gapless" fit uses one component by construction, and one photon energy is shown. The calculated Z-bar spectrum also has gapped features at finite k that the data lack. The strong index follows from parity in one ordered model. "Confirming" a transition (C-04) should read "consistent with".

#### I-4: Phase labels across the diagram, especially α-Bi4I4 (D-06, E-01)

α-Bi4I4 is called trivial and β weak with a citation to a general theory paper that (in its preprint) does not mention the compound [C-005]. One study agrees it is trivial [C-001]; two report it as higher-order [C-006, C-007], and the paper's own spectra of it look like its higher-order x=0 spectra. The x=0.25 and 0.62 labels rest on spectral similarity that therefore does not discriminate. The abstract's sequence also omits the return to higher-order topology at 0.62 shown in Fig. 4d.

## 4. Minor and cosmetic points

- The text gives surface gaps of ~38 and ~35 meV for x=0; figure labels and table give 32.4 and 27.6 meV, and the x=0 points plotted in Fig. 4d agree with neither set (C-01).
- No Fermi velocities are given for the stated velocity changes; error bars appear in Fig. 4d, but no numerical uncertainties or their derivation (C-02).
- Resistance is not evidence of gap closing, as Supp. Note 5 says (B-04).
- Strain is not separated from chemistry as the cause of gap reduction (E-02).
- "Still elusive" should acknowledge the α-As result (E-03); "ideal platform" lacks a criterion and the bulk conduction band is occupied (E-04).
- Ref. [38] used single crystals, not an "As film" (D-05).
- Ref. [33] article number is 031042, not 031402.
- The supplement labels the item cited as Supp. Fig. 15 "Fig. R14"; "B0.5I0.5", "APRES", "concertation", and "TSCB" for the valence band are typos; Methods and text alternate between STEM and "scanning transmission microscopy".

## 6. References

[21] and [36] support their use. [37] supports the Z4 statement. [38] supports it in part (crystal, not film). [39] does not support the α and β labels in the version read. [33] is used only for lattice data and disagrees with the α label. All but the Bi4I4 micro-ARPES study were read as preprints.

## 7. Methods

Crystal growth and structural imaging are sound. The weak points are the bulk-gap definition and single photon energy; surface gaps similar in size to linewidths, from multi-component fits with unexplained errors; a transport argument the supplement itself discounts; DFT gaps of about 11-16 meV for ordered cells with few computational details; and no deposited data or code.

## 8. What would settle the open questions

Smallest set for the Major findings:
1. Position-based bulk gaps with error bars at several photon energies, including x=0.70-0.76.
2. STS step-edge imaging on x=0.8 crystals, by edge orientation and height.
3. Z-bar ARPES at two photon energies or polarizations with a two-band fit limit.

Also: Z2/Z4 tables per composition and halogen ordering; ribbon bands over the 10 meV gap; Hall data; DFT separating strain from substitution.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: gap closing and inversion near 70% | established in part |
| C-03: single Dirac band at Z-bar at x=0.8 | established in part |
| D-02: strong topological insulator at x=0.8 | established in part |
| D-03: coexisting strong and higher-order phase | established in part |
| E-01: multiple topological transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | I substitutes for Br | 1 | Supported | none | Medium |
| A-02 | Interchain expansion | 1 | Supported | none | High |
| A-03 | α' over a wide range | 1 | Supported | none | High |
| B-01 | Pocket at M-bar only | 1 | Supported | none | High |
| B-02 | Bulk gap values | 2 | Partially Supported | Major | High |
| B-03 | Gap closing near 70% | 2 | Partially Supported | Major | Medium |
| B-04 | Resistance shows closed gap | 2 | Unsupported | Minor | High |
| B-05 | DFT inversion at 0.75 | 2 | Supported | none | Medium |
| B-06 | Gap zero at 0.73 | 2 | Unsupported | Major | High |
| C-01 | x=0 gaps 38 and 35 meV | 1 | Contradicted | Minor | High |
| C-02 | Velocities and gaps change | 2 | Partially Supported | Minor | Medium |
| C-03 | Single Dirac band at Z-bar | 2 | Partially Supported | Major | Medium |
| C-04 | Surface confirms transition | 2 | Partially Supported | Major | Medium |
| C-05 | γ phase is WTI | 1 | Supported | none | Medium |
| C-06 | Two bands from two inversions | 2 | Supported | none | Medium |
| D-01 | x=0 is higher-order | 1 | Supported | none | High |
| D-02 | x=0.8 strong insulator | 2 | Partially Supported | Major | Medium |
| D-03 | Composite phase | 3 | Partially Supported | Major | Medium |
| D-04 | Calculated hinge states | 3 | Partially Supported | Major | Medium |
| D-05 | Similar order in As film | 1 | Contradicted | Cosmetic | High |
| D-06 | α trivial, β weak | 2 | Partially Supported | Major | Medium |
| D-07 | Surface states regardless of indices | 2 | Supported | none | Medium |
| E-01 | Multiple transitions | 2 | Partially Supported | Major | Medium |
| E-02 | Strain as main cause | 2 | Unsupported | Minor | High |
| E-03 | Conjoined topology elusive | 2 | Partially Supported | Minor | High |
| E-04 | Ideal platform | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Noguchi 2021, ref. [21] | full_text (preprint) | confirmed |
| C-002 | Zhong 2023, ref. [36] | full_text (preprint) | confirmed |
| C-003 | Po 2020, ref. [37] | full_text (preprint) | confirmed |
| C-004 | Hossain 2024, ref. [38] | full_text (preprint) | confirmed |
| C-005 | Bradlyn 2017, ref. [39] | full_text (preprint) | confirmed |
| C-006 | Huang 2021, ref. [33] | full_text (preprint) | confirmed |
| C-007 | Zhao 2024, npj Quantum Materials | full_text | confirmed |
| C-009 | Sobota, He, Shen 2021 | full_text (preprint) | confirmed |

## Appendix C: Limits of this review

- The supplement is the published one (from PubMed Central); it may differ from what accompanied v1. The publisher's file host was blocked. The peer-review file was not opened.
- Published versions of the sources, other than C-007, were not opened; preprints were read.
- Refs. [1]-[20], [22]-[32], [34], [35] and [40]-[44] were not read, except record checks noted in Phase 1. The correction to [39] was not opened.
- No raw ARPES data; fit robustness could not be tested.
- That ref. [39] says nothing on Bi4I4 rests on its preprint; the published article and its supplement were not opened.
- Values read from figures carry reading uncertainty of a few percent.
