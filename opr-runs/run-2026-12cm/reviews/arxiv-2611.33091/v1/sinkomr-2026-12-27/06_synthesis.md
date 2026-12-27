# Review of "A model colloidal gel former for the measurement of inter-particle forces"

| | |
|---|---|
| Paper | arXiv:2611.33091v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper adds a dense fluorinated oil to a fluorescent PDMS emulsion, re-optimises the solvent, images depletion gels, and compares them with Langevin simulations. The state-point mapping reproduces, a long sedimentation length is shown for one droplet composition, and normalised stress distributions from experiment and simulation overlap. The central measurement is not established: the piconewton compressive forces in such a gel would flatten droplets over patches a few nanometres across, far below optical resolution, and no calibration links the imaged contact volume to force (D-02). Several statements in the text also run opposite to the plotted data (Figs. 6, 7b, 11), and the table of density differences does not follow from its own sedimentation lengths.

**In plain language.** The paper reports a way to see how hard tiny oil droplets press on each other inside a soft gel. The pictures show which droplets are next to each other, but it is not shown that the brightness between them measures a force. Some descriptions of the graphs do not match the graphs.

## 2. What the paper establishes

- **Sedimentation can be tuned with the added oil.** The profiles of Fig. 2b change sign with composition and are long for X_dense = 0.14 in the test solvent (part of A-07).
- **An index-matching optimum** near a water fraction of 0.48 for the tested droplets (part of A-03).
- **Gel and percolation boundaries** consistent with the plotted state points (B-01, B-02), a growing second peak in g(r) (B-03), and contact counts that follow neighbour counts (B-07).
- **The state-point mapping is quantitatively right.** The AO and Morse second virial coefficients at the quoted depth and range give −1.50 (AO) and −1.46 to −1.55 (Morse, by effective-diameter convention) in an independent integration (C-02), using the corresponding-states law as published [C-008, C-005]. The printed Eq. 7 is nevertheless wrong (C-01).
- **Simulation results:** roughly exponential full-stress distributions (D-05), a modest correlation between full and repulsive stress (D-12), and broader stress for particles in larger clusters (E-01).
- **A consistent tensor definition** for both data sets, an improvement on an unnormalised per-particle sum used before [C-001] (part of D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Interparticle forces are not shown to be measured (D-02, D-01, D-04)

Forces are obtained from F = (γ/R̃)A with A taken as the imaged contact volume to the power 2/3 (Eq. 9), "presumed" to hold.

*Calculation.* The maximum attraction of the mapped potential is αε/2 ≈ 0.5 pN at 17.6 k_BT and 1.1 pN at 39 k_BT. With γ = 9.2 mN/m and R = 1.35 µm, γ/R = 6.8 kPa, so the load-bearing patch is 0.8–1.7×10⁻¹⁶ m², radius 5–7 nm. A many-body network could raise loads several-fold; the radius grows only as the square root. A resolvable patch of radius 0.1 µm would need about 200 pN. Adhesion of the droplets by depletion alone would give facets of similar, nanometre size.

*Established.* In centrifuged emulsions, contacts are resolved above a pressure of about 0.1σ/r [C-003], here about 700 Pa; the repulsive stresses plotted are about 500 k_BT d⁻³, or 0.1 Pa. The earlier paper on this system states that the imaged contact volume is larger than the true contact area and reports relative values only [C-001]. γ is taken from compressed emulsions [C-002].

*Inference.* The voxel count is probably set by overlap of the bright droplet rims and by the processing mask; the sharp cut-off of Fig. 6c,d near 1.5 times the mean in every sample fits this. This would be falsified by v_c rising with a known applied load in the relevant range.

*The likely reply* is that the paper quantifies forces "by mapping" to simulation, and that its absolute experimental stresses (Figs. 9a, 13a) lie in the simulated range. The mapping uses no contact measurement, and the step from voxel counts to stress is not given; unless that scale is independent of simulation, the agreement does not test it. A facet below the resolution might still change the voxel count through its brightness, which is why a calibration would settle the matter.

Consequences: contacts are established only as proximity (D-01); the absolute experimental stresses of Figs. 9 and 13 have no stated conversion (D-04).

**Would resolve it:** a calibration of v_c against controlled load, or demonstration that patches are resolved (for example with much lower γ), plus a no-polymer control.

### 3.2 Major

#### I-2: Text and figures disagree on the main trends (B-05, B-06, C-04)

Under the legends of Fig. 6, the deepest quench (11.7) has the fewest neighbours and contacts (peak 5) and the shallowest (5.3) the most (peak 8–9). The text says the reverse (B-05, B-06). Fig. 7b shows the simulation trend about six times weaker and, like the plot, opposite to the direction the text states (C-04). If the Fig. 6 legend is reversed, the text describes the experiment correctly but experiment and simulation then trend in opposite directions. Three sentences about Fig. 11a are also opposite to the plot (C-07, C-08, C-09; minor, since no conclusion rests on them).

![Neighbour and contact distributions](figures/fig6ab_contacts.png)

*Compare the green (11.7) and blue (5.3) peaks with the text of Sec. III B. From Fig. 6a,b of Cheng et al., arXiv:2611.33091v1; CC BY 4.0; cropped.*

**Would resolve it:** check the sample labels against the raw files and correct the figure or the text.

#### I-3: Agreement between experiment and simulation is overstated (C-05, D-06, D-07, D-09)

"Excellent agreement" covers structure and forces. Cluster fractions differ by up to about threefold (m=6), contact numbers differ, and g(r) is not compared (C-05). Fig. 8 compares box stresses divided by their means, which removes the scale that would test the force conversion (the absolute axes of Figs. 9 and 13 have no stated conversion); shapes agree up to about twice the mean, with longer simulated tails (D-06). Forces themselves are never compared (D-07). The conclusion's emerging high-stress shoulder is not visible in Fig. 8 or 13 (D-09).

**Would resolve it:** absolute, overlaid comparisons with uncertainties, and a null in which all contact volumes are set equal. If the overlap in Fig. 8 survives the null, it does not test forces.

#### I-4: The matching improvements are not quantified against the earlier system (A-04, A-07)

The earlier work already index-matched at a water fraction near 0.51 [C-001], and no depth or attenuation comparison with it is made (A-04). For density, a long gravitational length is shown, but the quoted 0.01 g/cm³ follows from neither it (0.0008 g/cm³, A-06) nor a stated solvent, and the composition of the gel samples is not given (A-07). *Recollection, not a basis:* handbook densities suggest that droplets with X_dense = 0.14 would cream in a 52 wt% glycerol solvent, so the solvent of the density test matters.

**Would resolve it:** compositions of every sample, a sedimentation profile in the gel solvent, and old-versus-new depth profiles.

#### I-5: Attractive forces are announced but not shown (D-10)

Only stresses are plotted. The full stress includes the attraction (Figs. 9c, 10), and Fig. 10 allows the attractive part to be inferred, but no attractive force or attractive stress distribution is shown.

**Would resolve it:** plot them per state point.

#### I-6: Higher stress in clusters is not separated from higher coordination (E-02)

The association appears in simulation (Fig. 13b). In experiment, m=3–5 coincide with all particles and m=10 is a small noisy set. A box sum over contacts grows with the number of contacts, and the earlier work found stress correlated with neighbour number (r = 0.71) [C-001]. The experimental part also rests on I-1.

**Would resolve it:** compare members and non-members at equal coordination number, with uncertainties.

## 4. Minor and cosmetic points

- A-02: the Debye length at 10 mM KCl is about 3 nm, not 6 nm.
- A-05: by Table I the matching point is between X_dense 0.11 and 0.14, not 0.14 and 0.20.
- A-06: the Δρ row is 10–26 times larger than the l_g row implies and is out of order.
- A-03: no uncertainty on r_w = 0.482. A-08: stability and dye response asserted without data.
- B-04: a rendering of tracked output does not verify tracking; weak-gel g(r) is non-zero from 0.5d.
- B-08 (cosmetic): Fig. 6a extends to Z = 15, not 14.
- C-01: Eq. 7 omits the factor 1 + 3/(2q) ≈ 9.2. C-03: no simulated phase behaviour is shown.
- C-06: the m=8 cluster is not rare. C-07, C-08, C-09: see I-2.
- D-03: STED is named but no STED setup is described. D-08: no experimental broadening is visible in Fig. 8.
- D-11: a positive correlation does not support a tendency towards tensile stress at high repulsive stress.
- Fig. 7a's axis reads σ_rep but shows σ_full; concentrations are given as 0.15 and 0.16 g/L and ratios as 11.3 and 11.7.

## 6. References

[53] supports the method's origin but not STED use or calibrated forces. [85] gives γ, for a compressed regime. [62] shows that resolved, heavily loaded contacts are highlighted; it reports no force measurement itself. [34]/[42]: the xanthan radius of gyration is as cited (checked in [42]). [75], [77], [48] and [93] support their use. [84] (Princen) and [92] (Brujić 2003) had no open copy and were not read. [34] was not read.

## 7. Methods

Tracking, TCC, Irving–Kirkwood averaging and the Noro–Frenkel mapping are established tools, and the mapping is applied correctly. Gaps: no force calibration or null; optical resolution, tracking error, sample numbers, gel age and gel solvent composition are not stated; no uncertainties on experimental distributions; no data or code statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** Contact-channel volume against known load down to piconewtons, or proof that contact patches are resolved.
2. **(Same set)** No-polymer or non-adhesive control processed identically, and the Fig. 8 analysis with equal contact volumes.
3. Sample-labelled data behind Figs. 6 and 11.
4. State the voxel-to-stress conversion.
5. Compositions, ages and counts for every sample; corrected Table I.
6. Cluster stress at fixed coordination; attractive-force distributions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: substantially improved index matching and depth | established in part |
| A-07: much smaller density mismatch | established in part |
| C-05: excellent structural agreement | established in part |
| D-01: interdroplet contacts determined | established in part |
| D-02: interdroplet forces quantified | not established |
| D-04: improved, comparable local stress | established in part |
| D-06: similar repulsive-stress distributions | established in part |
| D-07: excellent agreement in repulsive forces | established in part |
| D-10: simulated attractive forces reported | established in part |
| E-02: rigid clusters carry higher stress | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | droplet size | 1 | Supported |  | Medium |
| A-02 | Debye length | 1 | Contradicted | Minor | High |
| A-03 | optimal water fraction | 1 | Partially Supported | Minor | Medium |
| A-04 | substantially improved index matching and deeper imaging | 2 | Partially Supported | Major | High |
| A-05 | matching point between X_dense 0.14 and 0.20 | 1 | Contradicted | Minor | High |
| A-06 | density differences in Table I | 1 | Contradicted | Minor | High |
| A-07 | residual mismatch about 0.01 g cm⁻³, a marked improvement | 2 | Partially Supported | Major | Medium |
| A-08 | stability and solvatochromism preserved | 2 | Partially Supported | Minor | Medium |
| B-01 | gelation concentration | 1 | Supported |  | Medium |
| B-02 | percolation above φ ≈ 0.13 | 1 | Supported |  | Medium |
| B-03 | second peak in g(r) | 1 | Supported |  | High |
| B-04 | tracking verified by rendering | 2 | Unsupported | Minor | High |
| B-05 | neighbour number rises with deeper quench | 2 | Contradicted | Major | High |
| B-06 | 0.16 g/L has fewer contacts | 2 | Contradicted | Major | High |
| B-07 | contacts resemble neighbours | 1 | Supported |  | High |
| B-08 | maximum Z of 14 | 1 | Partially Supported | Cosmetic | High |
| C-01 | Eq. 7 | 1 | Contradicted | Minor | High |
| C-02 | state-point values | 2 | Supported |  | High |
| C-03 | simulated phase behaviour matches experiment | 2 | Unsupported | Minor | High |
| C-04 | similar trend of contact number | 2 | Contradicted | Major | High |
| C-05 | excellent structural agreement | 2 | Partially Supported | Major | High |
| C-06 | dominant local structures | 1 | Partially Supported | Minor | High |
| C-07 | small down, large up from 0.10 to 0.15 g/L | 2 | Contradicted | Minor | High |
| C-08 | all populations increase at 6.7 | 2 | Contradicted | Minor | High |
| C-09 | shift to medium clusters at 11.7 | 2 | Contradicted | Minor | High |
| D-01 | contacts are determined | 2 | Partially Supported | Major | High |
| D-02 | compressive forces are quantified | 2 | Unsupported | Critical | High |
| D-03 | STED is the method used | 2 | Cannot Evaluate | Minor | High |
| D-04 | improved local stress, directly comparable | 2 | Partially Supported | Major | High |
| D-05 | exponential stress distributions widening with c_p | 1 | Supported |  | High |
| D-06 | repulsive-stress distributions very similar | 2 | Partially Supported | Major | High |
| D-07 | excellent agreement in repulsive forces | 2 | Partially Supported | Major | High |
| D-08 | peaks broaden with polymer concentration | 2 | Unsupported | Minor | Medium |
| D-09 | emerging high-stress shoulder | 2 | Contradicted | Major | High |
| D-10 | ensemble measurements of attractive forces | 2 | Partially Supported | Major | High |
| D-11 | high repulsive stress coincides with tensile stress | 2 | Contradicted | Minor | High |
| D-12 | Pearson coefficient 0.34 | 1 | Supported |  | Medium |
| E-01 | cluster members have broader full-stress distributions | 2 | Supported |  | High |
| E-02 | rigid clusters in higher-stress regions | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dong et al., J. Chem. Phys. 156, 214907 (2022) | full_text (arXiv) | confirmed |
| C-002 | Jorjadze et al., Phys. Rev. Lett. 110, 048302 (2013) | full_text (arXiv) | confirmed |
| C-003 | Brujić et al., Phys. Rev. Lett. 98, 248001 (2007) | full_text (arXiv) | confirmed |
| C-004 | Bartlett et al., Phys. Rev. E 85, 021404 (2012) | full_text (arXiv) | confirmed |
| C-005 | Taffs et al., J. Phys.: Condens. Matter 22, 104119 (2010) | full_text (arXiv) | confirmed |
| C-006 | Thijssen et al., Soft Matter 19, 7412 (2023) | full_text (arXiv) | confirmed |
| C-007 | O'Hern et al., Phys. Rev. Lett. 86, 111 (2001) | full_text (arXiv) | confirmed |
| C-008 | Noro and Frenkel, J. Chem. Phys. 113, 2941 (2000) | full_text (arXiv) | confirmed |
| C-009 | Brujić et al., Faraday Discuss. 123, 207 (2003) | metadata | unverified |
| C-010 | Princen, J. Colloid Interface Sci. 91, 160 (1983) | metadata | unverified |
| C-011 | Teece et al., Soft Matter 7, 1341 (2011) | none | unverified |
| C-012 | Malins et al., J. Chem. Phys. 139, 234506 (2013) | abstract (arXiv) | confirmed |
| C-013 | Royall et al., Nature Mater. 7, 556 (2008) | metadata | unverified |
| C-014 | Royall et al., J. Chem. Phys. 148, 044501 (2018) | metadata | unverified |
| C-015 | Elbers et al., Chem. Mater. 27, 1709 (2015) | none | unverified |

## Appendix C: Limits of this review

- Sources that were read were read as arXiv versions; published versions were not opened. C-009 to C-011 and C-013 to C-015 were not read; no verdict rests on them.
- Princen (1983) and Brujić et al. (2003) had no open copy (OpenAlex and arXiv title search) and were not read; the force law is taken as the paper and [C-002] write it.
- The benchmark sources of the core checklist cards were not opened in this run; no verdict rests on them.
- Water–glycerol densities, refractive index and dielectric constant used in side checks are from recollection; no verdict rests on them alone.
- Optical resolution is a typical figure for confocal and STED microscopy, not given by the paper; the D-02 conclusion would change only if it were near 5 nm.
- No raw data were available; values read from plots carry reading error of about ±0.01 in cluster fraction and ±0.5 in peak position.
- The paper refers to no supplementary material.
