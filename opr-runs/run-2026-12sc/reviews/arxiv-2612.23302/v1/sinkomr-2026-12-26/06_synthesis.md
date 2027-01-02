# Review of "Pressure disentangles the magnetic crossover and 120-K transport anomaly in the bilayer nickelate La3Ni2O7"

| | |
|---|---|
| Paper | arXiv:2612.23302v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field muon-spin rotation and resistivity on polycrystalline La3Ni2O7 up to about 2 GPa. It finds two high-field muSR components, one of which loses weight on warming, and argues that this magnetic crossover (Tcr about 130-140 K) stays put under pressure while the resistivity minimum (Tρ) falls, with nothing magnetic happening at Tρ. The central contrast holds: the SDW transition rises, the resistivity minimum falls by about 40 K, and neither the internal fields nor the fall of the component weight follows it. Two things are stated more strongly than shown. The value of Tcr, and so the "more than 40 K" separation, depends on taking the zero of a hand-chosen straight line; the midpoint of the same data is near 90-110 K. The comparison with theory is compatible with the polar Am2m scenario but does not favour it. The null result at Tρ holds at the level of the plotted fields and fractions, though no numerical detection limit is given. The source cited for the sample also reports a minority polymorph seen by muSR, which the paper does not name.

**In plain language.** Under pressure, a kink in this material's electrical resistance moves to much lower temperature, while the magnetism stays about where it was. So the kink is probably not caused by a large new magnetic change. How far apart the two temperatures are, and what the kink is, are less settled than the abstract suggests.

## 2. What the paper establishes

- Two high-field internal-field components, visible in the Fourier spectra at ambient pressure and carried as separate fit components under pressure (A-04, A-05; confidence Medium).
- The weight of one of them falls strongly on warming at all three pressures (B-02), and this fall does not move down with pressure (B-06).
- TSDW rises moderately (B-01, C-03, C-04) and the resistivity minimum falls rapidly (C-01, C-06), in agreement with earlier work. The two are different things.
- No new internal field, field step or clear fraction step follows the resistivity minimum under pressure (D-01, D-02), a secondary charge order with a substantial moment redistribution is accordingly disfavoured (D-03), and the magnetic crossover and the transport anomaly do not share one temperature scale (D-04). Subtler changes remain possible, as the paper says (D-05).
- The low-field line persisting up to near TSDW is compatible with unequal moments from the onset (G-05); the Am2m model gives such moments (F-01) and both models raise TSDW with pressure, too strongly, as the paper states (F-04).

Methods done well: a high-statistics low-background ambient data set; three pressures with dense temperature sampling; the same nominal sample for transport and muSR; explicit statements that Tcr is a crossover, that the component assignment is not unique and that the theory does not decide the symmetry.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Tcr and the 40 K separation depend on how the crossover is defined (B-03, C-05)

Tcr is where a straight line through an unstated "central part" of f1(T) reaches zero (Figs. 3b, 4d-f), although f1 does not reach zero but levels at 0.02-0.04. Using marker positions read from the PDF vector graphics of Fig. 4, unweighted linear fits with lower limits 50-95 K and upper limits 105-130 K cross zero at 132-165 K (0 GPa), 135-161 K (1.04 GPa) and from 124 K to above 150 K (1.97 GPa). The temperature where f1 is halfway between its 50-80 K mean and its high-temperature mean is about 104, 92 and 108 K. From 50 to 105 K at 1.97 GPa f1 stays at 0.084-0.108 and is 0.039 at 110 K. With the midpoint, the separation from Tρ (about 88 K from the combined fit) near 2 GPa is about 20 K, not more than 40 K. The qualitative result survives: neither definition falls with pressure as Tρ does. Resolve by stating one rule, applying it to all four data sets and carrying its range into the uncertainty.

#### I-2: The theory comparison does not favour the Am2m scenario over moments that differentiate with the SDW (F-05)

In the Am2m model the two Ni sites differ because a staggered potential is put in. The equal-moment Amam solution lacks a low-field line, but the large/small stripe refined on this sample in an orthorhombic Cmcm (Amam-setting) cell produces one [C-002]. The paper itself says its measurements cannot uniquely distinguish prior charge disproportionation from one induced together with the SDW (Sec. V.B), and that the low-field line does not establish the symmetry (Sec. V.A). Support for Am2m comes from other crystallographic and NQR work [C-004, C-008], not from this comparison. The abstract's "supports a scenario" should read as "is compatible with". A diffraction test on this powder, or a predicted muSR difference between the two scenarios, would settle it.

## 4. Minor and cosmetic points

- The paper states only a 4% La4Ni3O10 impurity (A-01). The arXiv version of Ref. 10, which characterises this sample, also reports "10 to 15 % of 1313 polymorph" from muSR, with fields near 110 and 40 mT [C-002]; the journal version could not be opened. Sec. II.C says minority-phase responses were identified separately in Ref. 10 but not how they are treated here, and Eq. (2) has no term for them. The two high-field lines lie well above this structure, so they stand; state the phase content and check the fractions with these fields included.

![Fourier spectra of Fig. 2(d)-(f)](figures/fig2def.png)

*What to look at: points above the red fit near 105-115 mT (50 K) and 95 mT (90 K). From Fig. 2 of Khasanov et al., arXiv:2612.23302v1; cropped to panels (d)-(f).*

- The null result at Tρ (D-01, D-03) comes without a numerical detection limit: the fractions scatter by 0.03-0.05, f3, f4 and relaxation rates under pressure are not shown, and no dipole-field estimate is given for a "substantial" redistribution. The paper words the result as no detectable reconstruction and leaves weakly coupled instabilities open (Sec. V.B), so the conclusions stand.
- f2 is not constant within errors at 120-140 K and f3 peaks at 130 K (B-04).
- Constant f1+f4 largely restates constant f2+f3, since the fractions sum to 1 (B-05); loss of coherence is plausible but no rate is shown (G-06).
- The Tcr slope error omits the window choice (B-07).
- The two Tρ data sets give -20.1 and -25.7 K/GPa; the pooled -22.3(1.4) hides this (C-02).
- WTF results and the DFT/tight-binding comparison are only in the missing supplement (B-08, F-03); the searched parameter range for secondary charge order is not stated (F-02).
- In Ref. 10 v1 the neutron-refined moments are 0.87(3) and 0.16(4) µB; 0.66 and 0.05 µB, also in its abstract, are the values used to match the muSR fields (G-01), so the 141/10 mT agreement is not independent (G-02).
- The 0.655 µB value given for one stacking of La3Ni2O7 is, in Ref. 10 v1, a La2PrNi2O7 simulation (G-03).
- The assignment of the two lines to two stackings is one hypothesis (G-04).
- Tying the 115 K NMR anomaly to Tcr rather than Tρ is not supported (E-04).
- Ref. [30] has a placeholder URL and "Ref. [? ]"; Fig. 5 shows five of the seven resistivity pressures.

## 6. References

References 7, 9, 14, 21, 22, 24, 37 and 45 support the uses checked. Ref. 10 supports the stripe structure and the two q vectors but not the phase content, the origin of the moment values or one moment assignment as written. References 44 and 15 carry publisher corrections whose text was not read; neither bears alone on a claim. References 2-6, 8, 11-13, 16-18 and most background items were checked for their records only.

## 7. Methods

Powder averaging, background treatment and manometry are sound. The GPS statistics are what reveal the splitting. The gaps are in reporting: no relaxation rates, fit quality or constraints (identical f1 values of 0.020 at four temperatures suggest a bound, not stated); an unstated window for Tcr; no detection limit for the null result; theory inputs and supplement missing; no data or code statement. The resistivity shift is large and robust, though geometry and current are not given.

## 8. What would settle the open questions

1. (Resolves the Tcr points) Release all fit parameters, constraints and residuals; apply one stated Tcr rule to all data sets; quote a detection limit at Tρ(p).
2. State the phase content and refit with the 1313-associated fields.
3. Diffraction on this powder to test Am2m against Amam, or a muSR prediction that differs between the scenarios.
4. Dipole fields for a defined charge-order-induced moment redistribution.
5. NMR under pressure to see whether the 115 K anomaly follows Tρ.
6. Supplement, parameters and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: two distinct high-field components | established |
| B-02: one component's weight strongly suppressed on warming | established |
| B-03: crossover scale 130-140 K | established in part |
| B-06: the crossover is nearly pressure independent | established |
| C-01: Tρ rapidly suppressed | established |
| C-03: TSDW rises moderately | established |
| C-05: separation above 40 K near 2 GPa | established in part |
| D-01: no reconstruction of the field distribution at Tρ | established |
| D-02: no additional static magnetic order at Tρ | established |
| D-03: secondary charge order with substantial redistribution disfavoured | established |
| D-04: crossover and transport anomaly are distinct | established |
| F-05: comparison supports SDW in a pre-existing charge-disproportionated background | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase content of the sample | 2 | Contradicted | Minor | Medium |
| A-02 | Pressure calibration | 1 | Supported | none | High |
| A-03 | Powder average | 1 | Supported | none | High |
| A-04 | Two high-field components | 2 | Supported | none | Medium |
| A-05 | Splitting under pressure | 2 | Supported | none | Medium |
| B-01 | TSDW values | 1 | Supported | none | High |
| B-02 | Suppression of f1 | 2 | Supported | none | High |
| B-03 | Value of Tcr | 2 | Partially Supported | Major | High |
| B-04 | Constancy of f2 and f3 | 2 | Partially Supported | Minor | High |
| B-05 | Redistribution from f1 to f4 | 2 | Partially Supported | Minor | Medium |
| B-06 | Pressure dependence of the f1 crossover | 2 | Supported | none | Medium |
| B-07 | Tcr slope and its error | 2 | Partially Supported | Minor | High |
| B-08 | WTF determination of TSDW and volume fraction | 1 | Cannot Evaluate | Minor | High |
| C-01 | Suppression of Tρ | 1 | Supported | none | High |
| C-02 | Combined Tρ slope | 2 | Partially Supported | Minor | High |
| C-03 | Rise of TSDW | 1 | Supported | none | High |
| C-04 | Agreement with NMR and Raman | 1 | Supported | none | Medium |
| C-05 | Size of the separation | 2 | Partially Supported | Major | High |
| C-06 | SDW onset is not the transport anomaly | 1 | Supported | none | High |
| D-01 | No anomaly at Tρ | 2 | Supported | none | Medium |
| D-02 | No new static magnetism at Tρ | 2 | Supported | none | Medium |
| D-03 | Disfavouring secondary charge order | 2 | Supported | none | Medium |
| D-04 | Crossover and anomaly are distinct | 2 | Supported | none | Medium |
| D-05 | What remains possible | 1 | Supported | none | High |
| E-01 | Isotope effect | 1 | Supported | none | High |
| E-02 | No specific-heat anomaly near 120 K | 1 | Supported | none | Medium |
| E-03 | Am2m proposal | 1 | Supported | none | High |
| E-04 | NMR anomaly tied to Tcr | 2 | Unsupported | Minor | Medium |
| F-01 | Inequivalent moments in the Am2m model | 2 | Supported | none | Medium |
| F-02 | No secondary charge order in the Amam calculation | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | Tight-binding against DFT | 1 | Cannot Evaluate | Minor | High |
| F-04 | Pressure trend in both models | 2 | Supported | none | High |
| F-05 | Support for the Am2m scenario | 3 | Partially Supported | Major | Medium |
| G-01 | Moments attributed to neutron diffraction | 2 | Partially Supported | Minor | Medium |
| G-02 | Agreement of dipole fields with experiment | 2 | Partially Supported | Minor | Medium |
| G-03 | Moments for the two stackings | 2 | Contradicted | Minor | Medium |
| G-04 | Assignment to stacking configurations | 2 | Partially Supported | Minor | Medium |
| G-05 | Low-field line from onset | 1 | Supported | none | High |
| G-06 | Loss of magnetic coherence | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

Status after Phase 7 verification; details are in `citations.json` and `07_verification.md`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Khasanov et al., Nat. Phys. 21, 430 (2025), doi:10.1038/s41567-024-02754-z; read as arXiv:2402.10485v3 | full_text | confirmed |
| C-002 | Plokhikh et al., Phys. Rev. Research 8, 033151 (2026), doi:10.1103/rw8k-tng5; read as arXiv:2503.05287v1 | full_text | confirmed |
| C-003 | Braz et al., arXiv:2611.34471 | full_text | confirmed |
| C-004 | Misawa et al., arXiv:2603.25119 | full_text | confirmed |
| C-005 | Lee et al., J. Phys. Soc. Jpn. 95, 104712 (2026), doi:10.7566/JPSJ.95.104712; read as arXiv:2608.27917 | full_text | confirmed |
| C-006 | Liu et al., Sci. China Phys. Mech. Astron. 66, 217411 (2023), doi:10.1007/s11433-022-1962-4; read as arXiv:2205.00950 | full_text | confirmed |
| C-007 | Khasanov et al., Phys. Rev. Research 8, L012055 (2026), doi:10.1103/84hf-dl4p; read as arXiv:2504.08290v2 | full_text | confirmed |
| C-008 | Yashima et al., arXiv:2610.20446 | abstract | confirmed |
| C-009 | Liu et al., arXiv:2607.26990 | full_text | confirmed |
| C-010 | Sasaki et al., arXiv:2607.27607 | abstract | confirmed |
| C-011 | Zhou et al., arXiv:2608.17505 | abstract | confirmed |
| C-012 | Wu et al., Phys. Rev. B 112, 235110 (2025), doi:10.1103/j6hl-t2sh (correction on record, not read); read as arXiv:2508.09436 | abstract | confirmed |
| C-013 | Zhao et al., Sci. Bull. 70, 1239 (2025), doi:10.1016/j.scib.2025.02.019; read as arXiv:2402.03952 | abstract | confirmed |
| C-014 | Khasanov et al., Phys. Rev. Research 7, L022046 (2025), doi:10.1103/PhysRevResearch.7.L022046; read as arXiv:2503.06560 | abstract | confirmed |
| C-015 | Liu et al., Nat. Commun. 15, 7570 (2024), doi:10.1038/s41467-024-52001-5; read as arXiv:2307.02950 | abstract | confirmed |
| C-016 | Blundell, Spin-polarized muons in condensed matter physics, Contemp. Phys. 40, 175 (1999), arXiv:cond-mat/0207699 | full_text | confirmed |
| C-017 | Wilkinson et al., The FAIR Guiding Principles, Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 (checklist benchmark) | abstract | confirmed |
| C-018 | Munafò et al., A manifesto for reproducible science, Nat. Hum. Behav. 1, 0021 (2017), doi:10.1038/s41562-016-0021 (checklist benchmark) | abstract | confirmed |
| C-019 | Chen et al., Nat. Commun. 15, 9597 (2024), doi:10.1038/s41467-024-53863-5 (correction on record, not read) | abstract | confirmed |

The other benchmark sources named by the checklist cards were not opened and are not cited here.

## Appendix C: Limits of this review

- The Supplemental Material (WTF data, additional muSR data, electronic-structure details, Fig. S5) was not available.
- Raw spectra, fit files and code were not available; no refit of the muSR spectra was possible. The reanalysis of Tcr uses fitted values read from the figures' vector data, unweighted.
- Ref. 10 was read only as arXiv v1; its journal version may differ, which bears on A-01, G-01 and G-03.
- Long sources were read in their relevant passages, not cover to cover.
- The corrections on Refs. 15 and 44 were not read.
