# Review of "Magnetic phase evolution and Hall effect modulation in Cr-doped stoichiometric Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2611.36015v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Bi-flux-grown (CrxMn1-x)3Sn crystals, magnetometry on six compositions, Hall loops on four and zero-field neutron diffraction on x = 0.08. The magnetometry stands: about 4-5 % Cr removes the 290 K transition of the parent, and 8 % or more produces a weak ferromagnetic response. The Hall loops show that Bc at 300 K is much smaller at x = 0.04-0.05 than at x = 0.08-0.13, and that x = 0.08 has a strongly temperature-dependent Bc. The claimed symmetry reduction to C2'/c' is not shown by the diffraction, on the paper's own description. The "order of magnitude" and "record" coercivity statements lack an undoped control, rest on single uncorrected low-field loops, and use a literature baseline that conflicts within the paper.

**In plain language.** The authors added chromium to a magnetic material studied for electronics. Their measurements show that a little chromium changes its magnetic behaviour and that some of the doped crystals flip their electrical signal in a small magnetic field. They do not show the new magnetic structure they describe, and the size of the improvement is less certain than stated.

## 2. What the paper establishes

- The parent transition is present at x = 0 and absent at x = 0.04-0.05 (B-01, B-02), with an undoped control and four doped crystals.
- A weak field-induced ferromagnetic response appears at x = 0.08-0.15, largest at x = 0.08 (B-04, B-07).
- Spontaneous Hall resistivities of 2.3-3.3 muOhm cm at 300 K, monotonic rho_H(T) at x = 0.08 and 0.13, and Bc(T) that doubles at x = 0.08 and grows slightly at x = 0.13 (C-05, C-06, C-07, C-09, C-11).
- Parent structure at 473 K and an inverse-triangular fit at 300 K for x = 0.08 (D-01, D-04).
- Methods done well: repeated ICP-OES runs reported individually with exclusions marked; all crystals' susceptibility shown.

## 3. Main problems

### 3.1 Critical

#### I-1: The symmetry reduction to C2'/c' is not shown (D-02)

The paper states that C2'/c' fits "equally as well as" Cmc'm', that the c-axis moment is undetermined, and that the canting exists only in an applied field, while the neutron data were taken in zero field. No Cmc'm' quality factor at 120 K is given. Zhang et al. [C-001], cited by the paper, find no out-of-plane component in their calculations. The authors could point to a remanent c-axis moment at 5 K (Fig. S5c), but that is below the spin-glass temperature, is not diffraction, and at 125 K the paper says the zero-field state is the IT-AFM one (pp. 4, 6). Resolution: in-field diffraction with both models refined on the same data. If it failed to favour C2'/c', the abstract's symmetry statement and the phase diagram label would have to go.

### 3.2 Major

#### I-2: The size and record status of the coercivity reduction (C-01, C-02)

No x = 0 Hall loop is shown. The composition named in the abstract (x = 0.04, 84 Oe) is 3.6-7.7 times below the literature points of 300-650 Oe in Fig. 3c, and not below the 80 Oe the text quotes for [1] and Fig. 3c plots for [21], the other Bi-flux study (the abstract's 'x of about 0.04' may be meant to cover x = 0.05 too). Only the x = 0.05 crystal (about 20 Oe) could carry "record": one crystal, a loop not resolvable in Fig. 3b, no field step or remanent-field correction. Trapped magnet fields can reach tens of oersted [C-004]. The two ICP compositions, 4.39 +/- 0.21 and 4.74 +/- 0.06 % Cr, are close, yet Bc differs four-fold, so crystal-to-crystal spread matters. The text's 80 Oe for [1] also conflicts with Fig. 3c (C-03, section 4). Resolution: remanence-corrected loops on an undoped crystal and several low-doped ones.

#### I-3: Stoichiometry is stated as perfect (A-01)

Runs were excluded partly for site occupancy more than 5 points from 100 %, and SEM-EDX reads 95.6-98.7 %. The retained data support 3:1 to about 1-2 %, not 'perfect'.

#### I-4: Canting and the tuning mechanism (D-03, E-01)

An induced c-axis magnetisation is measured (with a remanent part at 5 K, Fig. S5c, below the spin-glass temperature); spin canting is inferred. Doping changes Bc and rho_H, but no structural distortion is shown to cause it.

#### I-5: Device dissipation (E-06)

No switching or dissipation measurement is made.

## 4. Minor and cosmetic points

- C-03: The text gives 80 Oe for Ref. [1]; Fig. 3c plots the same paper ([14]) near 450 Oe and 80 Oe for [21], and Sung et al. [C-002] quote about 500 Oe for it. The Nature article was not opened. The citation needs correcting.
- C-13: The carrier density of about 1e20 cm^-3 is not isolated: field-dependent anomalous terms are not separated, and Supplementary Note 4 itself says the single-band model breaks down. At the literature n = 2e22 cm^-3 [C-003] the ordinary slope would be about 0.031 muOhm cm/T, against about 5.1 and 1.8 read from Fig. S7. The estimate should carry that caveat or be withdrawn; no abstract or conclusion statement uses it.
- A-02: Table S2 shows differences of several combined sigma for B Cr and for Mn in A, E and G.
- A-03: Elemental totals are consistent with, but do not demonstrate, Cr on the Mn site.
- B-03: Cr as cause is plausible; 'prove' and 'excluding' exceed the composition accuracy shown.
- B-05: Nothing shown tests the order of any transition.
- B-06: Onset of weak moment is shown; symmetry breaking is inferred, not shown.
- B-08: Shown mainly for x = 0.08; the trend with doping is thinly sampled.
- B-09: TN1 at x = 0.08 has no data behind it in the paper, and x = 0.13 is misplotted.
- B-10: Three different temperatures are given for the same transition.
- C-04: The growth method shown for Ref. [14] is wrong by the source cited here and by the paper's own introduction.
- C-08: Loops appear somewhat wider at 100-200 K than at 300 K.
- C-10: One asymmetric loop does not establish exchange bias or its origin.
- C-12: Intrinsic origin is inherited from literature, not tested for this sample.
- C-14: Negative plotted slopes give the electron sign under the paper's own equations.
- C-15: Neither the data nor the cited work yields a hundredfold density change.
- D-05: No refined parameter shows the stated trend.
- D-06: The misfit is shown; its cause is a suggestion.
- D-07: An induced moment does not require a lower zero-field symmetry.
- E-02: The known large-AHE, small-moment behaviour holds; the decoupling threshold is undefined.
- E-03: Source gives an optimum window, not a unique composition.
- E-05: Too vague to test; name of the boundary and more compositions would make it testable.
- References [1] and [14] are the same paper; [23] is incomplete; "respectfully" for "respectively" (p. 6); "indicatee" (Fig. 3 caption).
- Fig. 5b draws the x = 0.13 points at x = 0.14.

## 6. References

Zhang et al. [C-001] supports the coplanar-limit statement and an optimum near 4-5 % Cr, but not a "unique composition" or a carrier-density change. Sung et al. [C-002] and Li et al. [C-003] were read and bear against the text's 80 Oe and support the "typical" density. Liu et al. [C-007] is a calculation for a different defect. Yano [C-005] and Park [C-006] were read as abstracts only. The Nature 2015 article [C-008] was not read.

## 7. Methods

Composition is repeated but filtered on the target value. Magnetometry is sound for the qualitative evolution. Hall data lack dimensions, field step, remanence correction and rho_xx. The high-field analysis does not separate anomalous terms from the ordinary slope. Neutron refinements do not compare models. No data availability statement.

## 8. What would settle the open questions

1. In-field (H parallel c) neutron diffraction on x = 0.08 at 120 K, with Cmc'm' and C2'/c' compared (smallest set for the Critical finding).
2. Remanence-corrected Hall loops on an undoped crystal and several x = 0.04-0.05 crystals.
3. The values and methods behind each Fig. 3c point.
4. Multi-term Hall fits, with M(H), to higher field.
5. Composition by an independent quantitative method and a site refinement.
6. Deposit loops and reflection intensities.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Perfect 3:1 stoichiometry | established in part |
| B-02: Incommensurate phase suppressed by Cr | established |
| B-04: Ferromagnetic behaviour at high doping | established |
| C-01: Order-of-magnitude reduction of Bc | established in part |
| C-02: Record low coercivity | established in part |
| C-06: Temperature-dependent transport at x = 0.08 | established |
| D-02: Neutron evidence for symmetry lowering | not established |
| D-03: Out-of-plane ferromagnetic canting | established in part |
| E-01: Tuning the AHE via magnetic distortion | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Perfect 3:1 stoichiometry | 2 | Partially Supported | Major | Medium |
| A-02 | SEM-EDX agreement with ICP-OES | 1 | Contradicted | Minor | High |
| A-03 | Cr substitutes on the Mn site | 2 | Partially Supported | Minor | Medium |
| B-01 | Parent transition near 290 K | 1 | Supported | none | Medium |
| B-02 | Incommensurate phase suppressed by Cr | 2 | Supported | none | Medium |
| B-03 | Excess-Mn route excluded | 2 | Partially Supported | Minor | Medium |
| B-04 | Ferromagnetic behaviour at high doping | 1 | Supported | none | Medium |
| B-05 | First-order change with doping | 2 | Unsupported | Minor | High |
| B-06 | Symmetry breaking read from susceptibility | 2 | Partially Supported | Minor | Medium |
| B-07 | Largest FM contribution at x = 0.08 | 1 | Supported | none | High |
| B-08 | Doping promotes c-axis orientation | 2 | Partially Supported | Minor | Medium |
| B-09 | Transition temperatures in the phase diagram | 2 | Unsupported | Minor | High |
| B-10 | Transition temperature of 170 K | 1 | Partially Supported | Minor | High |
| C-01 | Order-of-magnitude reduction of Bc | 2 | Partially Supported | Major | High |
| C-02 | Record low coercivity | 3 | Partially Supported | Major | Medium |
| C-03 | Nakatsuji's 80 Oe | 1 | Contradicted | Minor | Medium |
| C-04 | Growth-method compilation | 1 | Contradicted | Minor | High |
| C-05 | Spontaneous Hall resistivity 2.3-3.3 | 1 | Supported | none | Medium |
| C-06 | Temperature-dependent transport at x = 0.08 | 1 | Supported | none | High |
| C-07 | Bc(T) at x = 0.08 | 1 | Supported | none | High |
| C-08 | Temperature-independent Bc at x = 0.04 | 1 | Partially Supported | Minor | Low |
| C-09 | Bc(T) at x = 0.13 | 1 | Supported | none | Medium |
| C-10 | Exchange bias at 10 K | 2 | Unsupported | Minor | Medium |
| C-11 | Monotonic rho_H(T) at high doping | 1 | Supported | none | High |
| C-12 | Intrinsic origin from similarity | 2 | Partially Supported | Minor | Medium |
| C-13 | Carrier density of 1e20 cm^-3 | 2 | Unsupported | Minor | Medium |
| C-14 | Hole-type carriers | 1 | Contradicted | Minor | Medium |
| C-15 | Lower density from Fermi-level tuning | 2 | Unsupported | Minor | Medium |
| D-01 | Paramagnetic parent structure | 1 | Supported | none | Medium |
| D-02 | Neutron evidence for symmetry lowering | 2 | Unsupported | Critical | High |
| D-03 | Out-of-plane ferromagnetic canting | 2 | Partially Supported | Major | Medium |
| D-04 | IT-AFM order at 300 K | 1 | Supported | none | Medium |
| D-05 | C2'/c' increasingly stable | 2 | Unsupported | Minor | High |
| D-06 | Misfit at 10 K from spin glass | 2 | Partially Supported | Minor | Medium |
| D-07 | Lower symmetry essential for induced moment | 2 | Unsupported | Minor | Medium |
| E-01 | Tuning the AHE via magnetic distortion | 2 | Partially Supported | Major | High |
| E-02 | AHE decoupled from magnetisation | 2 | Partially Supported | Minor | Low |
| E-03 | Zhang et al. optimum | 1 | Partially Supported | Minor | High |
| E-04 | Zhang et al. coplanar limit | 1 | Supported | none | High |
| E-05 | x = 0.08 near a phase boundary | 2 | Unsupported | Minor | Medium |
| E-06 | Reduced dissipation in devices | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang, Chen, Xie, Luo, Wu, Shen, Anomalous Hall enhancement in fully compensated non-collinear antiferromagnetic Cr-doped Mn3Sn, arXiv (2026) | full_text | confirmed |
| C-002 | Sung, Ronning, Thompson, Bauer, Magnetic phase dependence of the anomalous Hall effect in Mn3Sn single crystals, arXiv (2018) | full_text | corrected |
| C-003 | Li, Xu, Ding, Wang, Shen, Lu, Zhu, Behnia, Anomalous Nernst and Righi-Leduc effects in Mn3Sn: Berry curvature and entropy flow, arXiv (2016; v4 2017) | full_text | corrected |
| C-004 | Sawicki, Stefanowicz, Ney, Sensitive SQUID magnetometry for studying nano-magnetism, arXiv (2011) | full_text | confirmed |
| C-005 | Yano et al., Tuning of Anomalous Hall Effect by Systematic Doping on Mn3Sn, Crystal Growth & Design 24, 6124 (2024) | abstract | confirmed |
| C-006 | Park et al., Nominal kagome antiferromagnetic Mn3Sn: effects of excess Mn and its novel synthesis method, Journal of Materials Chemistry C 13, 11869 (2025) | abstract | confirmed |
| C-007 | Liu et al., Giant Full-Space Anomalous Hall Effect Induced by Non-Coplanar Spin State in Mn-Rich Mn3Sn, arXiv (2026) | full_text | confirmed |
| C-008 | Nakatsuji, Kiyohara, Higo, Large anomalous Hall effect in a non-collinear antiferromagnet at room temperature, Nature 527, 212 (2015) | metadata | unverified |

## Appendix C: Limits of this review

- The Nature 2015 article was not read; full texts of Yano et al. and Park et al. were not reached (several publisher and repository hosts are blocked by the session network policy).
- Sung et al., Li et al. were read as arXiv versions.
- No raw data; plot values carry the stated reading uncertainties.
- The irreducible-representation labels for C2'/c' (p. 6) were not checked and are not registered as a claim.
- No check of notices beyond Crossref search results and the arXiv page.
