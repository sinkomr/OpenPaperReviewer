# Review of "Strong metamagnetic switching and anisotropic magnetotransport in the distorted kagome magnet Tb6Ti4Al43"

| | |
|---|---|
| Paper | arXiv:2610.06732, version v1 (5 Oct 2026) |
| Notices on the paper | none found (arXiv listing checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, specific heat, ac susceptibility, magnetoresistance and Hall measurements on flux-grown crystals of Tb6Ti4Al43. Its core experimental findings hold: the compound orders antiferromagnetically near 19 K, has strong easy-axis anisotropy along c, and for H ∥ c switches near 1 T from a compensated state to full saturation (9 μB per Tb) with a hysteresis loop at 2–5 K that leaves the saturated state remanent at zero field; the resistivity changes by 15–18 % at the switching, and the Hall resistivity has an anomalous part that follows the magnetization. What does not hold is the paper's headline interpretation of the Hall data: that a significant intrinsic contribution to the anomalous Hall conductivity has been observed and that it reflects a topological band structure. The single piece of evidence is a two-term scaling fit over a 10 % range of resistivity, taken across the ordering temperature, whose inputs disagree with another panel of the same figure and whose output (two terms of about +2400 and −2000 S cm⁻¹) is implausible for a metal of this resistivity by the paper's own references. No band-structure evidence is presented. Two further headline statements are only partly supported: the transition for field in the plane is observed but not shown to be a spin flop, and the closing claims about lattice coupling and multifunctionality go beyond the measurements.

**In plain language.** The authors grew crystals of a terbium compound and showed convincingly that a modest magnetic field along one crystal direction flips it between a non-magnetic-looking state and a fully magnetized one, and that this flip can be read out as a change in electrical resistance. They also claim that part of the sideways (Hall) voltage they measure comes from an exotic property of the material's electronic structure. That claim rests on a curve fit that cannot bear the weight: it uses a narrow range of data, mixes temperatures where the magnetism itself is changing, and gives numbers that do not agree with the paper's own figure. The measurements are useful; the exotic interpretation is not demonstrated.

## 2. What the paper establishes

- **The phase and its orientation.** The diffraction peaks fall at the angles computed from the stated cell and obey the conditions of the stated space group (A-02, A-03); the Laue pattern supports single-crystal quality (A-04). The Tb atoms lie in layers that are distorted kagome nets, as the structure type implies (A-01).
- **Antiferromagnetic order near 19 K** (B-01). Magnetization, specific heat and resistivity all show the transition; the c-axis magnetization vanishes below it while the full Tb moment is recovered in field.
- **Strong easy-axis anisotropy along c** (B-02): a susceptibility ratio of about 15 at T_N, saturation along c by 1.6 T against half-saturation at 7 T in the plane, and a crystal that physically rotates towards c (D-06). The supplement documents this rotation and its effect on the data openly.
- **Curie–Weiss moment** of 10.2 μB per Tb as stated (10.4 μB recomputed from the plot without the constant term), close to the free-ion value of 9.72 μB (B-04).
- **Specific heat.** The high-temperature value agrees with Dulong–Petit (C-01); the peak marks the ordering (C-02); the magnetic entropy at T_N is 50–56 J mol⁻¹ K⁻¹, close to 6R ln 3 (C-04).
- **Metamagnetic switching for H ∥ c** (D-01 to D-04, D-07 to D-09): a jump to 54 μB/f.u. near 1 T, full remanence, collapse at about −0.2 T applied field, a virgin curve outside the later loop, and the corresponding evolution of M(T) and Cp(T) in field. These are seen consistently in magnetization and transport measured in different instruments.
- **Magnetotransport tied to the magnetic state** (F-01, F-02, H-04): a 15 % drop in ρzz and 18 % changes in ρxx at the switching fields; an electrical readout of the magnetic state at 2–5 K.
- **An anomalous Hall effect proportional to M** (F-01, G-03), with a zero-field difference of about 1.1 μΩ cm between the two remanent states. The paper shows the as-measured Hall traces, which is what made that check possible (G-02 is a correct statement of why simple antisymmetrization fails there).
- **Frequency-dependent ac response** just below T_N in a dc field (E-02).
- **The side-jump estimate** is arithmetically right and uses the cited expression (G-06), and the HoAgGe precedent is cited accurately (A-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The intrinsic anomalous Hall contribution and the topological band structure are not established (G-05, G-07, G-08, G-09)

The abstract states that "a significant intrinsic contribution to the anomalous Hall conductivity is observed" and that it shows Berry-curvature effects from "momentum-space topology". The evidence is the fit ρAyx/ρxx = A + Bρxx in Fig. 8(h), read as a skew-scattering term of ≈ 2500 S cm⁻¹ and a quadratic (intrinsic plus side-jump) term of ≈ 2000 S cm⁻¹ of opposite sign.

What is wrong, with locations:

- **The lever arm.** The seven distinguishable points of Fig. 8(h) span ρxx = 34.4–38.0 μΩ cm, a 10 % window, and four of them lie within 0.45 μΩ cm. The intercept A is an extrapolation to ρxx = 0 over ten times the window. Refitting the values read from the figure reproduces the printed A and B with all points, but gives B = 1950, 1790 and 1230 S cm⁻¹ as the one, two and three highest points are left out. The printed ± 40.59 S cm⁻¹ is the error of one line, not the uncertainty of B.
- **The magnetization is not constant.** Temperature is the hidden variable, 2 to 25 K, and T_N ≈ 19 K lies inside the range. The points that set the slope are those at 15–25 K, where the anomalous signal is falling because the magnetization is (Fig. 8(g): 497 S cm⁻¹ at 2 K, about 360 at 15 K, 65 at 25 K). The fit attributes that fall to a 10 % rise in resistivity. The review article the paper cites as [9] describes this separation with coefficients that depend on M, normalized by M(T) and restricted to T < 0.8 T_C [C-002]; a separate study shows that the plain plot against ρxx with temperature as the variable is flawed in any case [C-003].
- **Internal inconsistency.** Fig. 8(g) gives 497 S cm⁻¹ at 2 K and 65 at 25 K. The points of Fig. 8(h) imply 379 and 149, as does the "Total" curve of Fig. 8(i). The text says the two fitted terms give "a net anomalous Hall conductivity of approximately 500 S cm−1"; from the printed A and B they give 377. How ρAyx in panel (h) was obtained is not stated.
- **Implausible size.** A = −0.083 is a skew-scattering Hall angle of 8.3 % at σxx = 2.9 × 10⁴ S cm⁻¹. The paper's reference [40] says the intrinsic mechanism dominates once ρxx exceeds about 1–10 μΩ cm and that skew scattering is large only in the superclean case [C-001]; reference [9] puts skew dominance above σxx ∼ 10⁶ (Ω cm)⁻¹ [C-002]. Two terms of 6–7 e²/ha cancelling to about one e²/ha are the signature of an over-extrapolated straight line.
- **No band-structure evidence.** "The topological band structure" is asserted on p. 10 with no calculation or spectroscopy anywhere in the paper. An intrinsic anomalous Hall effect is a general property of spin-polarized bands with spin-orbit coupling [C-001]; it does not indicate topological band features by itself.

What survives is the measured total: an anomalous Hall conductivity of 380–520 S cm⁻¹ in the polarized state below about 10 K (G-04), of the order of e²/ha, in a conductivity range where scattering-independent mechanisms usually dominate. That makes a largely intrinsic origin plausible on general grounds, but it is not the paper's argument and it is not an observation of an intrinsic term.

What would resolve it: the anomalous Hall conductivity against residual resistivity at fixed T ≪ T_N on crystals of different purity, or a first-principles Hall conductivity for the polarized state.

### 3.2 Major

#### I-2: The in-plane transition is observed but not identified as a spin flop (D-05)

Fig. 4(d) shows a reproducible, hysteretic step of 8–10 μB/f.u. at 3–6.5 T for nominal H ⊥ c. Nothing identifies it as a spin flop, and a spin flop is not the expected response to a field along the hard direction of an easy-axis magnet. The paper's own body text says "spin-flop–like transitions" (p. 5); the abstract and the Conclusion state a spin flop without the qualifier. One ordinary alternative fits the step size and the up-sweep field: a tilt of about 10° puts enough field along c to trigger the c-axis transition, adding M_s sin δ ≈ 8–10 μB/f.u. at an applied field of (1.05–1.4 T)/sin δ ≈ 5.7–9.5 T, which overlaps the observed up-sweep field. The paper shows that this crystal rotates under torque (Fig. S1) and reports no check of the orientation after the clamped runs. The down-sweep field at 2 K and the absence of remanence at zero field in Fig. 4(d) do not follow from a simple projection, so the alternative is not proven; the point is that the paper does not exclude it. An angular scan of the transition field would settle it.

#### I-3: The significance claims go beyond the measurements (H-01, H-02)

The abstract claims an "interplay of spin, charge, and lattice degrees of freedom" and a platform for "electrically readable magnetic switching, spin manipulation, and magneto-mechanical functionalities". Spin–charge coupling and electrical readout are shown (at 2–5 K, in fields near 1 T). No measurement involves the lattice. "Spin manipulation" is undefined. The "magneto-mechanical" item is the rotation of the whole crystal on its holder, which is the torque on any anisotropic magnet and is reported as an experimental difficulty. The Conclusion replaces "lattice" with "topology", which fails with I-1.

## 4. Minor and cosmetic points

- **Demagnetization (D-02, D-03, D-10, H-03; Methods topic 2).** No sample dimensions are given and all fields are applied fields. With μ0M_s = 0.675 T (reviewer's calculation), the demagnetizing field at saturation is 0.27–0.49 T for plausible shapes: half the switching field and more than the "small reverse field" of 0.2 T. The "unequal write and erase fields" comparison depends on sample shape.
- **Frustration (A-06).** No measure of frustration is given; θ ≈ +29 K against T_N ≈ 19 K suggests little. From the structure type the nearest Tb neighbour (about 3.5 Å) is between paired layers, not within the kagome net (5.5 Å); the paper does not mention this.
- **Weiss temperature (B-03).** Fitted for H ∥ c only; in an anisotropic rare-earth magnet one direction does not fix the sign of the exchange.
- **"Uncompensated moments" (B-05).** A finite in-plane susceptibility below T_N is ordinary antiferromagnetic behaviour; no remanence is shown.
- **Origin of the anisotropy (B-07).** Attributed to the kagome layer in the Conclusion without evidence; single-ion crystal-field anisotropy is the ordinary explanation.
- **Specific-heat fit (C-03, C-05).** γ = 146 mJ mol⁻¹ K⁻² cannot be determined from a fit above 80 K. A lattice curve fitted to the total above 80 K removes any higher-temperature magnetic contribution by construction, so the entropy plateau does not "confirm" where the upper crystal-field levels lie.
- **ac susceptibility (E-01, E-03, E-04, E-05).** The "additional magnetic state" sits where the known metamagnetic boundary is crossed in a temperature sweep. The critical-slowing-down fit uses five points over 0.25 K; refits of equal quality give τ0 from about 10⁻¹² to 10⁻⁶ s, so τ0 and the "cluster-like" reading are not determined. The fitted points correspond to 1, 3, 7, 13 and 29 Hz, while the legend lists 1, 3, 13, 29, 93 and 273 Hz. τ is taken as 1/f rather than 1/(2πf).
- **ac against dc scale (Methods topic 4).** χ′ac is about 30 times smaller than the dc M/H at the same field and temperature, including in the paramagnetic state at 25 K.
- **Magnetoresistance peaks (F-03, F-04, F-05).** The peaks span the M ≈ 0 plateau and at 5 K equal the antiferromagnetic-state resistivity, so they need no "enhanced magnetic disorder". The virgin ρxx differs between the 2 K and 3 K runs (33.8 against 37.1 μΩ cm), so the starting states differed.
- **Hall raw data (G-01).** The as-measured traces carry a longitudinal pickup of about 18 % of ρxx; antisymmetrizing against the opposite-direction sweep would remove it.
- **AHC value (G-04).** 380–520 S cm⁻¹ depending on extraction; the extraction is not described.
- **EDS (A-05).** No numbers.
- **Prior work (A-08).** What reference [22] reports for this compound could not be checked.
- **Cosmetic.** Fig. 3(b) plots Cmag/T while the caption says Cmag(T). The text's "virgin magnetization curve (curve 4)" refers to the curve labelled 1 in Fig. 4(a). The caption of Fig. 8 writes ρyx = R0H + RSM where Eq. (6) has R0μ0H. The resistance axis of Fig. S1(b) is labelled μΩ. The titles printed for references [30] and [32] differ from the titles on their records. Reference [34] gives no page. No uncertainties accompany T_N, θ, μeff, the lattice parameters or the fit parameters.

## 5. Concerns raised at intake

Not applicable: this is a standard review, and the intake question could not be asked because the run was automated.

## 6. References

- **[9] Nagaosa et al.** (read in full as the preprint): supports Eq. (6) and the link between intrinsic AHE and Berry curvature; its account of how skew and intrinsic terms are separated (M-dependent coefficients, T < 0.8 T_C) and its conductivity regimes do not support the paper's scaling analysis. Supports in part.
- **[40] Onoda et al.** (read in full as the preprint): supports the side-jump estimate; its regime picture conflicts with the fitted skew term. Supports in part.
- **[21] Roychowdhury et al.** (read in full): says what the introduction attributes to it, for HoAgGe. Supports.
- **[26] Karakchieva et al.** (read in full): documents the structure type and space group for the isotypic Dy and Ho compounds, not for the Tb compound. Supports in part. Its atomic positions were used for the reviewer's Tb–Tb distance calculation.
- **[22] Wolff et al.**: could not be opened; only the record was confirmed. Could not access.
- All other references were checked at the level of the bibliographic record only, apart from [10], [13] and [34], which were not checked. Records match except for the printed titles of [30] and [32]. Reference [42] has a correction relation on its Crossref record, not opened.
- Not cited and relevant: Tian, Ye and Jin, Phys. Rev. Lett. 103, 087206 (2009) [C-003], which shows why the scaling plot used in Fig. 8(h) is unreliable.

## 7. Methods

1. **Crystals and replication.** Growth and orientation are documented; the number of crystals and which crystal gave which data set are never stated; no EDS numbers; no structure refinement. Gap of reporting.
2. **dc magnetometry.** Careful about the rotation problem for H ⊥ c; no sample shape or demagnetization correction, which matters at the level of tenths of a tesla. Gap.
3. **Specific heat.** Fit and integration are internally consistent; the lattice term is not independent of the magnetic one above about 50 K. Gap with a sound core.
4. **ac susceptibility.** Absolute scale inconsistent with the dc data by a factor of about 30; the dynamic fit is under-constrained and its frequencies do not match the legend. Gap.
5. **Magnetoresistance.** Numbered sweeps and two geometries; the starting state of each isotherm is not controlled or stated. Sound for the headline, gap for the peak-height interpretations.
6. **Hall processing.** Raw traces shown; large longitudinal pickup; extraction of the anomalous part not described and inconsistent between panels. Mixed.
7. **Anomalous-Hall scaling.** Departs from the conditions under which such a separation is valid. Gap; carries issue I-1.
8. **Uncertainties and availability.** Almost no uncertainties; no data statement. Gap.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical finding.

1. **The anomalous Hall conductivity against residual resistivity at fixed T ≪ T_N**, on crystals of different purity, or failing that the existing data normalized by M(T) and limited to T < 10 K, with one stated extraction of ρAyx used in every panel (I-1).
2. **A first-principles band structure and intrinsic Hall conductivity for the field-polarized state**, compared with the measured 380–520 S cm⁻¹ (I-1).
3. **An angular scan of the in-plane transition field**, with the orientation verified in situ (I-2).
4. **Sample dimensions for every measurement**, and M(H) and the H–T diagram replotted against internal field (demagnetization; D-10, E-01, H-03).
5. **A table of samples**: which crystal gave which figure, and the thermal and field history before each isotherm (F-03 to F-05).
6. **The specific heat of a non-magnetic analogue** (C-03, C-05).
7. **ac susceptibility at zero dc field, the ac calibration, and peak temperatures at every frequency with a joint three-parameter fit** (E-01 to E-05).
8. **Curie–Weiss fits for both field directions; neutron diffraction for the magnetic structure; Tb–Tb distances from a refinement** (A-06, B-03).
9. **Magnetostriction or diffraction across the transition**, if a lattice coupling is to be claimed (H-01).
10. **Hall loops at 2–5 K antisymmetrized against the opposite-direction sweep** (G-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Tb atoms form a distorted kagome lattice | established |
| B-01: antiferromagnetic ordering at about 19 K | established |
| B-02: pronounced magnetic anisotropy | established |
| D-01: strong metamagnetic switching with asymmetric hysteresis for H ∥ c | established |
| D-05: a spin-flop transition for field in the ab plane | established in part |
| F-01: magnetoresistance anomalies and an anomalous Hall contribution from the field-induced states | established |
| G-08: a significant intrinsic contribution to the anomalous Hall conductivity is observed | not established |
| G-09: an intrinsic mechanism generated by a topological band structure | not established |
| H-01: interplay of spin, charge and lattice degrees of freedom | established in part |
| H-02: a promising platform for field-tunable multifunctional behaviour | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tb atoms form a distorted kagome lattice | 1 | Supported | none | Medium |
| A-02 | Ho6Mo4Al43 structure type, P6₃/mcm | 1 | Supported | none | Medium |
| A-03 | Lattice parameters a = 11.03 Å, c = 17.7 Å | 1 | Supported | none | High |
| A-04 | Single crystal without domains or twinning | 1 | Supported | none | Medium |
| A-05 | EDS composition close to 6:4:43 | 1 | Unsupported | Minor | High |
| A-06 | A geometrically frustrated lattice | 2 | Unsupported | Minor | Medium |
| A-07 | HoAgGe: distortion gives Berry curvature and enhanced AHE [21] | 1 | Supported | none | High |
| A-08 | Earlier polycrystalline work reported metamagnetism [22, 23] | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Antiferromagnetic ordering at about 19 K | 2 | Supported | none | High |
| B-02 | Pronounced magnetic anisotropy | 2 | Supported | none | High |
| B-03 | θ about 29 K, predominant ferromagnetic exchange | 2 | Partially Supported | Minor | Medium |
| B-04 | Effective moment about 10.2 μB per Tb | 1 | Supported | none | High |
| B-05 | Finite in-plane M below T_N from uncompensated moments | 2 | Unsupported | Minor | High |
| B-06 | Resistivity kink at T_N from loss of spin-disorder scattering | 1 | Supported | none | High |
| B-07 | Anisotropy likely due to the kagome layer | 2 | Unsupported | Minor | Medium |
| C-01 | Cp(250 K) close to 3NR | 1 | Supported | none | High |
| C-02 | Peak at 19 K is second-order AFM ordering | 2 | Supported | none | Medium |
| C-03 | Debye–Einstein fit parameters and γ | 1 | Partially Supported | Minor | High |
| C-04 | Smag about 6R ln 3 at T_N | 2 | Supported | none | Medium |
| C-05 | Higher CEF levels inaccessible up to 50 K | 2 | Partially Supported | Minor | Medium |
| D-01 | Metamagnetic switching with asymmetric hysteresis | 2 | Supported | none | High |
| D-02 | Transition around 1 T to a saturated state | 2 | Supported | none | High |
| D-03 | Full remanence, collapse in a small reverse field | 2 | Supported | none | High |
| D-04 | Envelope loop inside the virgin curve | 1 | Supported | none | High |
| D-05 | Spin-flop transition for field in the ab plane | 2 | Partially Supported | Major | Medium |
| D-06 | Crystal rotates towards the easy axis | 1 | Supported | none | High |
| D-07 | Step in M(T) at 0.7 T below 10 K | 1 | Supported | none | High |
| D-08 | Smooth M(T) above 1 T | 1 | Supported | none | High |
| D-09 | Cp peak shifts down and weakens with field | 1 | Supported | none | High |
| D-10 | Kink indicates a field-induced magnetic phase | 2 | Partially Supported | Minor | Medium |
| E-01 | An additional magnetic state below T_N | 2 | Unsupported | Minor | Medium |
| E-02 | ac peak falls and shifts with frequency | 1 | Supported | none | High |
| E-03 | Slow relaxation, possibly glassy | 2 | Partially Supported | Minor | Medium |
| E-04 | Relaxation time τ0 about 4.82 × 10⁻⁹ s | 2 | Unsupported | Minor | High |
| E-05 | Nanosecond τ0 supports cluster-like dynamics | 2 | Unsupported | Minor | High |
| F-01 | Magnetoresistance anomalies and an anomalous Hall contribution | 2 | Supported | none | High |
| F-02 | Sharp resistivity drop at the metamagnetic transition | 1 | Supported | none | High |
| F-03 | Resistivity peak from enhanced magnetic disorder | 2 | Unsupported | Minor | Medium |
| F-04 | Peak grows with temperature from thermal fluctuations | 2 | Partially Supported | Minor | Medium |
| F-05 | Anomalies more pronounced in the in-plane configuration | 2 | Partially Supported | Minor | Medium |
| G-01 | Irreversible Hall response following M | 2 | Partially Supported | Minor | High |
| G-02 | Conventional antisymmetrization not applicable in the hysteretic range | 1 | Supported | none | High |
| G-03 | 7 K fit shows magnetic origin of the AHE | 1 | Supported | none | Medium |
| G-04 | AHC reaches 500 S/cm at 2 K | 2 | Partially Supported | Minor | High |
| G-05 | Quadratic term about 2000 S/cm, intrinsic plus side jump | 3 | Unsupported | Major | Medium |
| G-06 | Side-jump estimate about 3.5 S/cm | 1 | Supported | none | Medium |
| G-07 | Skew term about 2500 S/cm compensating, net 500 S/cm | 3 | Unsupported | Major | Medium |
| G-08 | A significant intrinsic contribution is observed | 3 | Unsupported | Critical | Medium |
| G-09 | Intrinsic mechanism from a topological band structure | 3 | Unsupported | Critical | High |
| H-01 | Interplay of spin, charge and lattice | 2 | Partially Supported | Major | High |
| H-02 | Promising platform for multifunctional behaviour | 2 | Partially Supported | Major | Medium |
| H-03 | Reminiscent of unequal write and erase fields | 1 | Partially Supported | Minor | Medium |
| H-04 | Strong 4f–conduction coupling, electrical readout | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Onoda, N. Sugimoto, N. Nagaosa, Phys. Rev. Lett. 97, 126602 (2006); arXiv:cond-mat/0605580 | full_text | confirmed |
| C-002 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Rev. Mod. Phys. 82, 1539 (2010); arXiv:0904.4154 | full_text | confirmed |
| C-003 | Y. Tian, L. Ye, X. Jin, Phys. Rev. Lett. 103, 087206 (2009); arXiv:0903.5360 | full_text | confirmed |
| C-004 | M. Roy-Chowdhury, M. S. Seehra, S. Thota, Optimized analysis of the ac magnetic susceptibility data in several spin-glass systems using the Vogel-Fulcher and power laws, arXiv:2310.13706 | full_text | confirmed |
| C-005 | R. Prozorov, V. G. Kogan, Phys. Rev. Applied 10, 014030 (2018); arXiv:1712.06037 | full_text | confirmed |
| C-006 | S. Roychowdhury et al., Proc. Natl. Acad. Sci. 121, e2401970121 (2024) | full_text | confirmed |
| C-007 | N. Karakchieva et al., Materials 15, 8584 (2022) | full_text | confirmed |
| C-008 | M. W. Wolff, S. Niemann, T. Ebel, W. Jeitschko, J. Magn. Magn. Mater. 223, 1 (2001) | metadata | unverified |

## Appendix C: Limits of this review

- **References not read.** The publisher pages for [22]–[25] could not be reached from this run. Those four, and [27]–[32], [34]–[39] and [41]–[43], which were not attempted beyond the record, were checked at the level of the bibliographic record or not at all. What [22] reports for Tb6Ti4Al43 is therefore unknown to this review, and claim A-08 is Cannot Evaluate. Statements here about the conditions for valid anomalous-Hall scaling rest on [9] and [40], read as preprints, and on [C-003].
- **Two checklist items rest on the reviewer's judgement without an opened benchmark** (P-27, lattice specific heat; P-28, Hall antisymmetrization in a hysteretic loop).
- **Values read from plots.** Numbers quoted from figures were read from panels rendered at 400–500 dpi and carry the reading uncertainties given in `00_extraction.md`. The refits of Fig. 6(g), (h) and Fig. 8(h) use those read values; they reproduce the paper's printed fit parameters.
- **The reviewer's demagnetization and Tb–Tb distance estimates** use Z = 2 and atomic positions for the isotypic Ho compound from [C-007], not a refinement of this compound, and a range of assumed sample shapes.
- **No raw data** were available; none are deposited.
- **Background references** [10] and [13] were not record-checked (rate limiting; no identifier printed).
- The supplementary material was available in full. Web access was available throughout.
