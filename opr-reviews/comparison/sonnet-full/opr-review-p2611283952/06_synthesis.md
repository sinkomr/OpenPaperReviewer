# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395, version v2 |
| Notices on the paper | none found (arXiv abstract page opened; no correction, expression of concern or retraction shown) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed (no value was shown to the model) |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft that no person has checked. The run was done by a single agent with no sub-agent tool, so the verification phase was not done in a fresh context.

## 1. Summary

The paper reports resonant X-ray diffraction (RXD) at the Ir L3 edge, powder total-scattering diffraction and X-ray photon correlation spectroscopy (XPCS) on flux-grown Sr2IrO4. It claims that the octahedral rotation scales quadratically with the antiferromagnetic order parameter, that the lattice therefore inherits 2D XY critical behaviour, that the magnetic dynamics are compressed-exponential with critical slowing down, and (title and conclusions) that critical magnetic fluctuations are dynamically imprinted on the lattice. The measurements themselves are mostly sound and several observations hold: a two-component magnetic rocking curve, a three-dimensional ordering temperature near 225 K that agrees with earlier work, a rotation increment that switches on near the magnetic transition, smooth lattice parameters through it, and a static control speckle. The interpretation does not follow from the data. No measurement probes lattice dynamics, so the causal and dynamic claims in the title and conclusions (E-01, E-03) are Unsupported, and the exponents used for the 2D XY assignment come from a seven-parameter fit over a wide window that cannot separate universality classes (B-02, B-04, B-05, C-04 to C-08).

**In plain language.** The authors measured how the magnetic order of an iridium oxide fades on warming, how its crystal structure twists in step with it, and how slowly the magnetic pattern flickers. The measurements show that the twist and the magnetism change together, which was already expected. They do not show that magnetic fluctuations are being pushed into the crystal lattice in time, because nothing in the experiment watched the lattice move. The numbers used to name the type of critical behaviour are too uncertain to pick between the candidates.

## 2. What the paper establishes

- **Structure and set-up (A-01 to A-04, A-06).** The room-temperature pattern fits the known I41/acd cell, the resonant selection rule and intensity relation are standard, and a(T) and c(T) vary smoothly through the magnetic transition (SM Fig. 5, SM Table I). A-05 holds in part: the resonant and total-scattering data come from different sample forms.
- **Two-component magnetic peak (B-01, B-07).** Fig. 1(g) and SM Fig. 4(a) show a narrow persistent component and a broader one that vanishes near 225 K. This agrees with earlier reports of critical scattering on a defect-related central peak (Vale 2015, C-001).
- **Rotation onset (C-01, C-07 in part).** Fig. 3(a) shows an extra rotation increment below about 245 K. Absolute values are below neutron values (Ye 2013, C-002) and no error bars are drawn.
- **Static control.** The (3 2 4-bar) speckle is static at 170-190 K, which is a partial control against drift (D-05). That a structural-peak speckle control exists is a strength of the XPCS design, although it covers a different temperature range from the dynamic data.
- **Qualified support.** B-03 (T3D of 225-227 K), B-05, C-04, C-05, C-07, C-08, D-01, D-02, D-04 to D-07, D-09 to D-11 and E-02 each hold in a narrower form described in their scrutiny blocks (`03_scrutiny/`).

## 3. Main problems

### 3.1 Critical

**E-01 and E-03: causal and dynamic lattice claims (title and conclusions).** The title says the magneto-structural criticality drives the dynamics, and the conclusions say critical fluctuations are dynamically imprinted on the lattice. The structural data are static, time-averaged powder and single-crystal values, and XPCS here probes only the magnetic speckle. No measurement shows a lattice fluctuation, a time-resolved lattice response or a link between a structural quantity and a relaxation time. The canting that would carry the coupling is not measured. The correlation of two temperature dependences is also what a static quadratic Landau coupling predicts, so it does not separate cause from effect. This is the single most important reason for the assessment. Resolving it needs one of: XPCS on a structural Bragg peak at the same temperatures, a time-resolved or pump-probe lattice measurement, or rewording to a statement about static coupling.

### 3.2 Major

- **B-02, B-04, B-05, B-09 (fits and component assignment).** Eq. 3 has seven free parameters and is fitted over a window reaching a reduced temperature of 0.59, far outside the critical regime. The two power laws are not matched to the two peaks, no residuals or fit uncertainty on the exponent are shown, and beta2 = 0.36 +/- 0.08 cannot discriminate universality classes. beta1 = 0.25 +/- 0.06 is compatible with 2D XY, but it also lies 1.6 sigma from 3D XY (0.345). The offset between the two peaks in rocking angle leaves mosaic blocks or defect scattering open, and there is no L scan.
- **C-04, C-05, C-07, C-08 (lattice inherits 2D XY).** The rotation exponent 0.186 +/- 0.022 matches the literature order-parameter exponent for this compound (0.18 to 0.195; Ye 2013, Vale 2015) and so supports that the rotation follows the bulk order parameter. It does not show a 2D sub-population, because the same value comes from a wide-window effective fit. Quadratic scaling is built into the fit form, so the agreement of 2 beta (0.372 +/- 0.044) with 2 beta1 (0.50 +/- 0.12) is 1.0 sigma and has little discriminating power.
- **D-03 (2D versus 3D from ROI position).** Moving a region of interest along one peak does not establish a dimensionality, and the authors themselves call it suggestive. Mosaic blocks are not excluded.
- **D-04, D-05, D-07, D-08, D-10 (XPCS).** The compressed exponents are above 1 almost everywhere but loosely constrained, and SM Fig. 11 gives 1.07 at 210 K. SM Fig. 9 gives baselines g2(inf) of 1.085, 1.073, 1.004 and 1.002 at 200, 210, 215 and 220 K against contrasts of about 0.003 to 0.012, so the unit-baseline assumption is not supported at 200 and 210 K. Critical slowing down rests on four relaxation times (218, 361, 400, 659 s) that do not follow a power law (log-log slopes 0.99, 0.25 and 0.72), and a 1000 s time is 56 % of a 1800 frame run. No tau(q) test is given.
- **E-02, E-04.** The suggested spin-orbit and local-distortion mechanism is plausible given the static locking but untested (E-02, held in narrower form). Eq. 4 is a generic linear-response result with no estimate of the coupling constant and no prediction of the intermediate scattering function (E-04).

## 4. Minor and cosmetic points

- B-03: the ordering temperature is given as 240, 244, 243.26 and 240.38 K in different places, and T3D carries +/- 0.03 K errors that are not credible for this analysis.
- B-06, B-08: the FWHM change near 210 K is read as a dimensional crossover without an uncertainty, and nu = 0.69 appears only as a figure label.
- C-02, C-03, C-06, C-09: derivative features on a 5 K grid, a dip at 210 K (mislabelled as T3D in the Fig. 3 caption), a beta of 0.258 +/- 0.11 from a linear baseline above 340 K, and ordinary thermal contraction of a(T).
- D-01, D-02, D-06, D-09, D-11: error bars are absent; the ROI trend is not tabulated; 3 of 4 gamma values lie between 1.7 and 2.1; the ps recovery in the cited pump-probe work (Dean 2016, C-006) is not a like-for-like comparison with 200 s relaxation.
- E-05, E-06, E-07: the fluctuation-dissipation argument is not derived, gamma near 1.5 is typical for stress-driven relaxation (Shpyrko 2007, C-003; Bandyopadhyay 2004, C-004) while the data average 1.8, and the general statement about spin-orbit materials is too broad to test.
- Fig. 3c labels its y-axis as a derivative in Angstrom per kelvin with values near 1. The text cites "SM Fig. 6" for 100 K static data, but SM Fig. 6 shows 200 and 205 K.

## 5. Concerns raised at intake

Not applicable (standard review, no concerns given).

## 6. References

Four sources were read in full: Vale 2015 (C-001), Ye 2013 (C-002), Shpyrko 2007 (C-003) and Bandyopadhyay 2004 (C-004). They support the way the review uses them. Fujiyama (C-005) supports an isotropic 2D Heisenberg description of the paramagnetic state, which differs from the XY assignment, and Dean (C-006) reports picosecond recovery. Chikara (C-007), Abeykoon (C-008) and Kukreja (C-009) were opened at abstract level only; for C-007 the abstract does not show whether magnetostriction was studied. Kosterlitz, Cipelletti, Chen 2013, Vale 2019 and the Zafar 2026 paper were checked only by record (C-010 to C-014) and are unverified. In the paper's own list, references 13 and 40 are duplicates and reference 63 repeats the journal location of reference 49. The 2D XY exponent the paper uses (0.26, attributed to the unopened reference 33) differs from the 0.231 quoted for 2D XY in reference 25 (Vale 2015, C-001).

## 7. Methods

The methods are summarised in `05_methods.md` (nine topics). Sound practice: complementary probes on the same material, a lattice-parameter and rotation analysis tied to a temperature scale, and a static structural-peak speckle control. Weaknesses: a seven-parameter fit over a wide window, Rietveld goodness-of-fit of 62-66 with Rwp near 15 % and a negative Uiso for Sr at 15 K (SM Table I), no pair-distribution analysis shown although total scattering is named, different sample forms for the three probes, and no statement on data availability.

## 8. What would settle the open questions

1. XPCS on a structural Bragg peak and a tau(q) series, at the same temperatures as the magnetic data (smallest set for E-01, E-03, D-05).
2. A direct, time-resolved lattice measurement, or rewording of the title and conclusions to a static-coupling statement (E-01, E-03).
3. A single-component fit of the narrow and the broad peaks separately with residuals, window sensitivity and exponent uncertainties, with a series of L scans and rocking curves to test mosaic blocks (B-02, B-04, B-05, B-09, C-08, D-03).
4. Error bars on the rotation, a pair-distribution analysis and a defined baseline for the lattice parameters (A-05, C-01 to C-06, C-09).
5. A free-baseline fit of g2 with contrast and baseline uncertainties, more than four temperatures near T3D, and a power-law fit of tau(T) (D-04, D-07, D-08).
6. Release of raw data and fit inputs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: beta1 = 0.25 +/- 0.06 fits 2D XY but also lies 1.6 sigma from 3D XY; the component is not fitted on its own. | established in part |
| C-04: beta = 0.186 +/- 0.022 from a wide window matches literature order-parameter values; it is an effective exponent. | established in part |
| C-05: Quadratic coupling is built into the fit form; exponents agree only at 1 sigma with large errors. | established in part |
| C-07: Rotation onset near TN is shown; quadratic scaling is assumed in the fit; c-axis result is not distinguishable from baseline. | established in part |
| C-08: Rotation exponent matches the order-parameter exponent in the literature, not a separate 2D XY sub-population. | established in part |
| D-04: Fits give gamma above 1 almost everywhere, loosely constrained; SM gives 1.07 at 210 K; baseline issues. | established in part |
| D-05: Compressed shape is non-diffusive; static speckle at 170-190 K is a partial control; no structural-peak or tau(q) test. | established in part |
| D-07: Four tau values (218-659 s) rise toward T3D; not a power law; static below 190 K; no exponent. | established in part |
| D-10: Each element of the XPCS summary has qualified support; Q dependence and critical slowing are the weakest. | established in part |
| E-01: No measurement links lattice criticality to the dynamics; XPCS probes only magnetic speckle; causal title not shown. | not established |
| E-02: Hedged mechanism is plausible given static locking; untested by the data. | established in part |
| E-03: No time-resolved lattice measurement exists; canting is not measured; 'demonstrate' is not supported. | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pattern fits the known I41/acd cell; powder data cannot alone exclude close subgroups. | 1 | Supported | none | Medium |
| A-02 | Standard selection-rule statement, consistent with the paper's data; not rederived. | 1 | Supported | none | Medium |
| A-03 | Standard relation for resonant magnetic Bragg intensity. | 1 | Supported | none | High |
| A-04 | Fig. 2(c,d), SM Fig. 5 and SM Table I show smooth a(T), c(T). | 1 | Supported | none | High |
| A-05 | Resonant data are from a crystal; XPD is Rietveld analysis of ground powder; no PDF analysis shown. | 1 | Partially Supported | Minor | High |
| A-06 | Procedure statement, plausible; no check that domains had equilibrated. | 1 | Supported | none | Medium |
| B-01 | Fig. 1(g) and SM Fig. 4(a) show a narrow persistent peak and a broader one that vanishes near 225 K. | 1 | Supported | none | High |
| B-02 | Seven-parameter two-power-law fit over a non-critical window; components not matched to the two peaks; no residuals. | 2 | Unsupported | Major | Medium |
| B-03 | T3D of 225-227 K agrees with literature; TN is 240, 244 or 243 K; quoted 0.03 K errors are not credible. | 1 | Partially Supported | Minor | Medium |
| B-04 | beta2 = 0.36 +/- 0.08 cannot discriminate classes; other work finds 0.18-0.195 for this order parameter. | 2 | Unsupported | Major | Medium |
| B-05 | beta1 = 0.25 +/- 0.06 fits 2D XY but also lies 1.6 sigma from 3D XY; the component is not fitted on its own. | 2 | Partially Supported | Major | Medium |
| B-06 | FWHM of Pk2 changes behaviour near 210 K; assignment as a dimensional crossover is interpretation with no uncertainty. | 2 | Partially Supported | Minor | Medium |
| B-07 | Fig. 2(b) shows a flat narrow FWHM; resolution not stated. | 1 | Supported | none | Medium |
| B-08 | nu = 0.69 appears only as a figure label, without uncertainty, window or reference temperature. | 2 | Unsupported | Minor | Medium |
| B-09 | Pk1/Pk2 are offset in rocking angle; mosaic blocks or defect scattering are not excluded; no L scan. | 2 | Unsupported | Major | Medium |
| C-01 | Fig. 3(a) shows a rotation increment below about 245 K; absolute values are below neutron values; no error bars. | 1 | Supported | none | Medium |
| C-02 | Derivative of a noisy bond length on a 5 K grid has several extrema of similar size. | 2 | Unsupported | Minor | Medium |
| C-03 | The 210 K dip is one of several comparable features; matching to a magnetic crossover is not shown. | 2 | Unsupported | Minor | Medium |
| C-04 | beta = 0.186 +/- 0.022 from a wide window matches literature order-parameter values; it is an effective exponent. | 2 | Partially Supported | Major | Medium |
| C-05 | Quadratic coupling is built into the fit form; exponents agree only at 1 sigma with large errors. | 2 | Partially Supported | Major | Medium |
| C-06 | beta = 0.258 +/- 0.11; linear baseline from above 340 K leaves thermal-expansion curvature; plotted quantity mislabelled. | 2 | Unsupported | Minor | Medium |
| C-07 | Rotation onset near TN is shown; quadratic scaling is assumed in the fit; c-axis result is not distinguishable from baseline. | 2 | Partially Supported | Major | Medium |
| C-08 | Rotation exponent matches the order-parameter exponent in the literature, not a separate 2D XY sub-population. | 2 | Partially Supported | Major | Medium |
| C-09 | a(T) is ordinary thermal contraction; the Ir-O-Ir angle moves away from 180 degrees; no overlap data. | 2 | Unsupported | Minor | Medium |
| D-01 | Two-step ISFs are visible at 100 K, but the slow time is comparable to the 1800 s run and has no error bars. | 2 | Partially Supported | Minor | Medium |
| D-02 | Fast amplitude is larger at higher-Q ROIs in Fig. 4(e-g); not tabulated; ROIs lie within one peak. | 2 | Partially Supported | Minor | Medium |
| D-03 | ROI position along one peak does not establish 2D versus 3D; authors call it suggestive; mosaic blocks not excluded. | 2 | Unsupported | Major | Medium |
| D-04 | Fits give gamma above 1 almost everywhere, loosely constrained; SM gives 1.07 at 210 K; baseline issues. | 2 | Partially Supported | Major | Medium |
| D-05 | Compressed shape is non-diffusive; static speckle at 170-190 K is a partial control; no structural-peak or tau(q) test. | 2 | Partially Supported | Major | Medium |
| D-06 | SM Fig. 11 gives 1.95, 1.07, 1.72, 2.09, so 3 of 4 lie in 1.7-2.1; fit errors too small. | 2 | Partially Supported | Minor | Medium |
| D-07 | Four tau values (218-659 s) rise toward T3D; not a power law; static below 190 K; no exponent. | 2 | Partially Supported | Major | Medium |
| D-08 | SM Fig. 9 baselines of 1.07-1.085 against contrasts of about 0.01 do not support a unit baseline at 200-210 K. | 1 | Unsupported | Major | Medium |
| D-09 | Values are of similar size but at different temperatures (100 K versus 200-220 K). | 1 | Partially Supported | Minor | Medium |
| D-10 | Each element of the XPCS summary has qualified support; Q dependence and critical slowing are the weakest. | 2 | Partially Supported | Major | Medium |
| D-11 | Ordering of 2D and 3D recovery agrees, but [50] concerns photoexcited recovery in picoseconds. | 1 | Partially Supported | Minor | Medium |
| E-01 | No measurement links lattice criticality to the dynamics; XPCS probes only magnetic speckle; causal title not shown. | 3 | Unsupported | Critical | High |
| E-02 | Hedged mechanism is plausible given static locking; untested by the data. | 2 | Partially Supported | Major | Medium |
| E-03 | No time-resolved lattice measurement exists; canting is not measured; 'demonstrate' is not supported. | 3 | Unsupported | Critical | High |
| E-04 | Eq. 4 is a generic linear-response result; no estimate of g and no ISF prediction. | 2 | Unsupported | Major | Medium |
| E-05 | No derivation; the FDT does not fix the decay shape. | 1 | Unsupported | Minor | Medium |
| E-06 | gamma near 1.5 is typical for stress-driven relaxation in soft matter and Cr; data average 1.8 and tau(q) is untested. | 1 | Partially Supported | Minor | Medium |
| E-07 | Too general to test; the paper studies one compound, one crystal. | 1 | Unsupported | Minor | High |

Totals: 8 Supported, 19 Partially Supported, 15 Unsupported, 0 Contradicted, 0 Cannot Evaluate (42 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. G. Vale et al., The importance of XY anisotropy in Sr2IrO4 revealed by magnetic critical scattering experiments, Phys. Rev. B 92, 020406(R) (2015) (arXiv:1506.07720) | full_text | confirmed |
| C-002 | F. Ye et al., Magnetic and crystal structures of Sr2IrO4: a neutron diffraction study, Phys. Rev. B 87, 140406(R) (2013) (arXiv:1302.2890) | full_text | confirmed |
| C-003 | O. G. Shpyrko et al., Direct measurement of antiferromagnetic domain fluctuations, Nature 447, 68 (2007) (doi:10.1038/nature05776) | full_text | confirmed |
| C-004 | R. Bandyopadhyay et al., Evolution of Particle-Scale Dynamics in an Aging Clay Suspension, Phys. Rev. Lett. 93, 228302 (2004) (arXiv:cond-mat/0410376) | full_text | confirmed |
| C-005 | S. Fujiyama et al., Two-dimensional Heisenberg behavior of Jeff=1/2 isospins in the paramagnetic state of the spin-orbital Mott insulator Sr2IrO4, Phys. Rev. Lett. 108, 247212 (2012) (doi:10.1103/PhysRevLett.108.247212) | abstract | confirmed |
| C-006 | M. P. M. Dean et al., Ultrafast energy- and momentum-resolved dynamics of magnetic correlations in the photo-doped Mott insulator Sr2IrO4, Nat. Mater. 15, 601 (2016) (doi:10.1038/nmat4641) | abstract | confirmed |
| C-007 | S. Chikara et al., Giant magnetoelectric effect in the Jeff=1/2 Mott insulator Sr2IrO4, J. Appl. Phys. 107, 09D910 (2010) (doi:10.1063/1.3362912) | abstract | confirmed |
| C-008 | A. M. M. Abeykoon et al., Evidence for short-range-ordered charge stripes far above the charge-ordering transition in La1.67Sr0.33NiO4, Phys. Rev. Lett. 111, 096404 (2013) (doi:10.1103/PhysRevLett.111.096404) | abstract | confirmed |
| C-009 | R. Kukreja et al., Orbital Domain Dynamics in Magnetite below the Verwey Transition, Phys. Rev. Lett. 121, 177601 (2018) (doi:10.1103/PhysRevLett.121.177601) | abstract | confirmed |
| C-010 | J. M. Kosterlitz, The critical properties of the two-dimensional xy model, J. Phys. C 7, 1046 (1974) (doi:10.1088/0022-3719/7/6/005) | metadata | unverified |
| C-011 | L. Cipelletti, S. Manley, R. C. Ball, D. A. Weitz, Universal aging features in the restructuring of fractal colloidal gels, Phys. Rev. Lett. 84, 2275 (2000) (doi:10.1103/PhysRevLett.84.2275) | metadata | unverified |
| C-012 | S.-W. Chen et al., Jamming behavior of domains in a spiral antiferromagnetic system, Phys. Rev. Lett. 110, 217201 (2013) (doi:10.1103/PhysRevLett.110.217201) | metadata | unverified |
| C-013 | J. Vale et al., Critical fluctuations in the spin-orbit Mott insulator Sr3Ir2O7, J. Phys.: Condens. Matter 31, 185803 (2019) (doi:10.1088/1361-648x/ab0471) | metadata | unverified |
| C-014 | A. Zafar et al., When spin-orbit coupling meets local lattice distortions in Mott-like insulator iridates, Phys. Rev. Research 8 (2026) (doi:10.1103/g3cv-g5zj) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary file (13 pages, arXiv ancillary) was read. Raw data, Rietveld inputs, pair-distribution analysis and magnetometry were not supplied, so fit quality could not be rederived.
- Seven sources were not opened beyond metadata or abstract (see Appendix B); statements resting on C-007 and C-008 are limited to what their abstracts show, and those on C-010 to C-014 are unverified.
- No sub-agent tool was available, so the verification phase was done by the same agent that wrote the review.
- Reasoning effort was not shown to the model by the tool and is recorded as "none exposed" (the orchestrating brief said "unknown"; the validator rejects that value).
- No journal version was searched for. No person has checked this review.
