# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, version v1 (submitted 4 Dec 2026) |
| Notices on the paper | none found (the arXiv abstract page and the Crossref record of the related DOI 10.1103/lqnh-7d73 were opened on 2026-12-15; neither carries a correction, expression of concern or retraction) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da; modified: all technique and claim checklist cards removed for an ablation test, see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. 28 of 29 outside sources were opened (25 reference deep-dives plus four benchmark sources; abstract level for nine of them, full text for nineteen) and confirmed; one source ([45], Popovic et al.) was confirmed as a bibliographic record only and is unverified. No statement rests on [45].

## 1. Summary

The paper reports a study of the half-Heusler compound DyPtSb (antiferromagnetic below 2.2 K) with magnetometry, heat capacity, resistivity, Hall effect, angular magnetoresistance, infrared reflectivity and band-structure calculations, and concludes that the transport is governed by multiband conduction together with a magnetic-field-induced modification of the Fermi surface near 4 T. The registry has 59 claims in seven groups: 21 Supported, 24 Partially Supported, 12 Unsupported, 2 Contradicted. The measurements themselves are mostly plain and shown: the magnetic order, the shape of the resistivity and magnetoresistance, the nonlinear Hall curves, the plasma edge and Drude response, and the absence of a linear optical conductivity between 130 and 2000 cm^-1 are all visible in the figures. What does not hold is the interpretation built on them. The printed three-band Hall parameters reproduce the Hall conductivity but give a zero-field conductivity about 6.6 times the measured one and a large positive magnetoresistance instead of the measured -3%; the angular-magnetoresistance geometry is described in four incompatible ways; the abstract's statement that both angular components change sign is contradicted by the paper's own Fig. S4(c), where only the four-fold one does; and nothing probes the Fermi surface, so the headline conclusion (G-01) that transport is governed by field-induced electronic evolution is not established. The single most important reason is that the multiband and field-induced-reconstruction readings rest on a Hall model whose parameters fail the paper's own conductivity check, while ordinary explanations (orbital magnetoresistance with saturating spin-disorder scattering, an anomalous Hall term, a magnetic transition near 4 T) are not tested.

**In plain language.** The authors grew crystals of a magnetic semimetal-like material and measured how it conducts electricity, responds to light and behaves in a magnetic field. The measurements are real and clearly shown, and they show that something changes in the electrical behaviour near a field of 4 tesla at 2 kelvin. The explanation they favour, that the electronic structure itself is reshaped by the field, is only one of several possible ones, and several numbers in their analysis do not agree with each other, so the explanation is a suggestion, not a result.

## 2. What the paper establishes

- **Magnetic order and thermodynamics.** Bulk antiferromagnetic-type order at 2.2 K (A-02), a Curie-Weiss moment consistent with Dy3+ (A-03), a weak metamagnetic anomaly near 0.8 T (A-05), a CEF-type heat-capacity hump near 8 K (A-06) and suppression of the ordering by about 3 T (A-07). The composition is close to 1:1:1 within about 2 at.% (A-01).
- **Transport observations.** The resistivity rises on cooling to a broad maximum near 30 K and falls below (B-01); at 2 K the transverse magnetoresistance turns upward above about 4 T and the longitudinal one rises (B-04); the Hall curves are nonlinear and change sign at low temperature (B-08). Only the temperature range above about 30 K is semiconductor-like (B-02, in part).
- **Angular magnetoresistance observations.** A dominant two-fold pattern at low field with higher harmonics emerging (C-02), a four-fold amplitude that changes sign near 4 T at 2 K (C-05), and at 4 K a four-fold amplitude that stays positive with a two-fold to four-fold crossover near 4 T (C-07).
- **Optics.** A temperature-dependent plasma edge at 233 to 278 cm^-1 (D-01), opposite in trend to GdPtBi (D-02), two phonons near 130-150 cm^-1 (D-03), a nearly flat sigma_1 with no linear-in-frequency regime between 130 and 2000 cm^-1 (D-07), and a measured omega_p that falls on warming (D-10). Eq. (3) reproduces the plotted optical dc conductivity from the plotted plasma frequency and scattering rate (D-05; 07_verification, calculation 5).
- **Calculations.** Direction-dependent ferromagnetic valence bands (E-05), a GGA zero-gap inverted structure (E-03), and a trivial band order in the nonmagnetic MBJGGA calculation (E-02, E-01 in part), reported with the sensitivity to functional and lattice parameter stated. The paper does not claim more than 'close to the boundary' (E-09, in part).
- **Literature.** The Fermi-surface-reconstruction idea has been discussed for other magnets (F-04); the T^2 Drude weight law is supported for Cd3As2 and in theory (D-09, in part); the novelty statement is consistent with a limited search (G-03).
- **Practice that supports the results.** Magnetoresistance is symmetrised and Hall resistivity antisymmetrised against contact misalignment; raw reflectivity, optical conductivity and the fit components are shown; the sensitivity of the band order to functional and lattice parameter is stated openly rather than hidden.

## 3. Main problems

### 3.1 Critical

**The conclusion that transport is 'governed by' multiband conduction and field-induced electronic evolution (G-01, with G-02, F-01, F-03, F-05, F-06).** Evidence: Sec. V and the abstract state the conclusion as shown. What is wrong: (i) the multiband part rests on the Hall fits, whose 2 K parameters are inconsistent with the zero-field resistivity and the magnetoresistance (B-11; Fig. S3, Fig. 2(a),(b),(d)); an anomalous Hall term is not considered for a Dy compound with a metamagnetic step (B-09; [C-014], [C-018], [C-026]); (ii) the field-induced part rests on a coincidence of field scales within a six-point field grid (C-08), between two slices of the same function rho_xx(B, theta), with the same angular crossover present at 4 K above T_N (C-07) and a heat capacity that puts the end of the AFM state near 3 T (A-07, F-02); (iii) no probe of the Fermi surface is shown and the calculations are ferromagnetic and do not compute transport (E-06); (iv) the relative importance of the mechanisms is asserted, not assessed (F-06). Ordinary alternatives (orbital MR plus saturating spin-disorder scattering, B-06; a field-induced magnetic transition, as at 3.7 T in DyPtBi [C-014]) are untested. What would resolve it: a joint fit of rho_xx(B) and rho_xy(B) with uncertainties and a magnetic term, M(B) and C(T,B) through 3-5 T at 2 K, and a Fermi-surface probe in field.

### 3.2 Major

**Three-band Hall parameters fail the paper's own conductivity check (B-11, B-10, B-09, F-05).** With the printed 2 K values (SM p. 4) e*sum(n_i*mu_i) is 1.54e3 S/cm, against about 2.3e2 S/cm from rho(2 K) of 4.3 mOhm cm (Fig. 2(a)), and the same parameters give MR(9 T) of about +520% where -3% is measured (Fig. 2(b)). The 4 K and 8 K two-band values (read from Fig. S3(f), approximate) give about 2 to 3 times the measured conductivity and positive MR where it is negative. The absolute scale of the measured resistivity is not in doubt, because Eq. (3) gives 133 S/cm at 5 K against about 150 S/cm from transport. Only sigma_xy is fitted, no uncertainties are given, and the number of bands changes with temperature by model choice. The nonlinear Hall curve is consistent with more than one carrier type, but the pocket identification and the Hall corroboration of a reconstruction are not established. Resolve with a joint sigma_xx and sigma_xy fit.

**Angular-magnetoresistance geometry and the two-fold sign change (C-01, C-06, C-04, C-08).** The text puts I along [010] with B rotated in the (010) plane; the Fig. 3 caption puts B in the (001) plane; the SM puts I along [100] with B in the (100) plane (Fig. S4) and in the (010) plane (Fig. S5). For a cubic crystal with I along a cube axis and B perpendicular to I, a 90-degree period is expected by symmetry, which the strong two-fold term at 4 K does not fit (recalled, not an opened source). Separately, the abstract and p. 5 say both the two-fold and four-fold amplitudes change sign near 4 T; Fig. S4(c) shows C_2 between about -0.085 and -0.145 mOhm cm at all six fields, so only the four-fold amplitude changes sign. Amplitudes, phases and uncertainties are not given and the fits miss structure at 7-9 T (C-03). Resolve by stating the geometry per dataset and tabulating amplitudes and phases with uncertainties.

**Identity of the 4 T scale and the Fermi-surface interpretation (F-01, F-02, F-03).** The paper places the 4 T feature 'in the AFM state' and 'in the spin-polarized regime' while its own heat capacity puts the end of the AFM state near 3 T and M is only about 6 mu_B at 7 T; the 4 K data reproduce the angular crossover above T_N; the upturn is also expected from orbital magnetoresistance given the paper's own mobilities (mu*B up to about 4). The sibling compound DyPtBi has field-induced magnetic transitions at 1.4 and 3.7 T [C-014]. The sources cited for the Fermi-surface idea ([43], [44]) raise it as a possibility, not as a demonstrated result for the claimed state (the narrow statement that it was 'previously discussed' is supported, F-04). Resolve with M(B), C(T,B) and magnetostriction or neutron data across 3-5 T, and quantum oscillations or ARPES in field.

**Optical comparisons and the topology inference (D-04, D-06, D-08, E-09).** Optical and transport dc conductivity agree in order of magnitude (8-28% apart) but not in temperature dependence (factor 1.27 against 1.85 between 35 and 295 K), with a single Drude term and no parameter table (D-04). The plasma frequencies are not 'slightly larger' than GdPtBi's: the source gives an unscreened value of about 300 cm^-1 and epsilon_infinity of 70-100 [C-001], so DyPtSb's values are about 4-5 times (unscreened) and about 6.5 to 9 times (screened) larger (D-06). The inference that the missing linear sigma_1 means no three-fold band crossings is informative only if the Fermi energy is small: in doped Cd3As2 the power law starts near 2000 cm^-1 [C-024], and the Hall density of about 1e18 cm^-3 puts 2E_F near 350 cm^-1 for a velocity of 1e5 m/s (inside the measured window) but near 3500 cm^-1 for 1e6 m/s (above it). The paper gives no velocity, no Pauli-blocking estimate and no Drude-tail subtraction (D-08). The statement that DyPtSb is near a trivial/inverted boundary, not a topological semimetal, therefore rests on calculations that change with functional and lattice parameter (E-09).

**The narrow-gap semiconductor conclusion (E-01, E-04).** The 27 meV gap is for a nonmagnetic MBJGGA calculation; the paper's own GGA result is a zero-gap inverted structure, the FM phase has about 15 meV with partial inversion, and a 1% lattice change moves the gap to 0.25 eV. No lattice parameter, antiferromagnetic calculation or measured gap is given, and the Hall density and low-temperature metallic resistivity show carriers. Resolve with the lattice parameter, an AFM calculation and an activation or optical gap.

**Link between the calculated anisotropy and the measured transport (E-06).** The calculated direction-dependent ferromagnetic bands are not turned into a transport or Fermi-surface prediction for the measured geometry; the statement that they 'can account for the observed transport anisotropy' is not shown.

## 4. Minor and cosmetic points

- B-02: 'semiconductor-like' holds only above about 30 K; below it the resistivity falls (the paper calls it metallic transport).
- B-03: the activated plus metallic crossover for rho(T) is conventional but untested; magnetic and CEF scattering are named but not separated.
- B-05: negative TMR and LMR are comparable only above T_N; at 2 K the LMR is positive (+27% at 9 T).
- B-06: the upturn is called unexpected, but the paper's own mobilities make orbital MR large (predicted about +520% at 2 K, -3% measured).
- B-07: the HLN prefactor 'of the order of 10^6' has no units, there are four points per temperature, and the fit range reaches the 0.8 T metamagnetic step; magnetic scattering is not excluded.
- B-12: the multiband explanation of the high-temperature positive MR is asserted without a fit.
- A-04: the 10.48 mu_B value is an effective paramagnetic moment but is called a 'free-ion moment' and compared with the 6 mu_B at 7 T; the saturation moment of Dy3+ is g*J = 10 mu_B, so the shortfall is smaller, and the curve is not saturated although the text says it 'approaches saturation'.
- C-03: the C_0 + C_2 + C_4 fit misses structure at 7-9 T at 2 K; no residuals, parameter table or uncertainties.
- D-05: Eq. (3) is the dc limit of the fitted Drude term and cannot independently test it; ref. [6] reports a similar resistivity shape but no optical parameters.
- D-09: ref. [52] (TaAs) reports a T^2 scattering rate, not a T^2 Drude weight; its plasma frequency decreases slowly on cooling [C-002]. The other cited sources support the law in the stated regimes.
- D-10, D-11: the T^2 test assumes charge neutrality, which the Hall density does not support; 'narrow-gap semimetal or semiconductor-like' is not distinguished from doped Dirac-like carriers.
- D-12, E-10, E-02: refs. [53], [54] and [16] could be read at abstract level only; the abstracts describe semiconductors with gaps and a band-inversion study, not a resemblance to the measured spectra.
- E-04, E-07, E-08: the FM phase is not the measured ground state; the U_eff statement has no supporting calculation; the DOS is compared with the optics only in a general sense (Fig. S6 labels a band near 2.4-2.5 eV as the gap).
- G-04: the broader statement about Sb-based half-Heuslers rests on one compound.
- Cosmetic: the text says 'temperatures ranging from 450 K' (4-50 K is meant); Fig. 2(d) is not described in the caption; the Hall curve is 'nearly linear above 120 K' on p. 5 and nonlinear 'below about 100 K' on p. 10; ref. [32] gives 'J. Phys. Commun.' (the record is Communications Physics) and ref. [11] gives 'Phys. B' (Z. Phys. B); ref. [55] is a book with no publisher or edition and an inapplicable 'Vol. 70 (2001)'; ref. [35] reads 'URL will be inserted by publisher'; the SM contents list 'Sec. S6 Fermi surfaces', which is absent; a 2010 paper is called 'recent' (E-02); no data-availability statement.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Twenty-five references were opened and written up in `04_references/`: 19 at full text, 5 at abstract level ([16], [21], [33], [53], [54]) and 1 as a bibliographic record only ([45]). Citation verdicts: **Supports** for [21] (abstract level), [25], [36], [37], [48], [49], [50], [51], [56], [59] and [62]. **Supports in part** for [6] (Schottky and HLN statements correct; no optical parameters), [33] (abstract level; an Au-Sn analogue with field-manipulated spin textures), [43] and [44] (Fermi-surface reconstruction raised as a possibility, in the field-polarised state of NdAlGe and at the AFM boundary of EuAg4Sb2), [46] (GdPtBi: trend and linear sigma_1 agree, magnitudes differ by factors of 4 to 9), [47] (NiTiSn phonons at 181 and 237 cm^-1, not the 130-150 cm^-1 range), [52] (TaAs: the T^2 law is for the scattering rate, not the Drude weight), [57], [58] and [60] (theory with a doping term, a special case or a compensated regime). **Could not access** well enough to judge: [16], [53] and [54] (abstracts only; the abstracts of [53] and [54] describe non-metallic semiconductors without a free-carrier response, which does not support 'resembling the measured spectra', D-12) and [45] (record only). Reference [25] (DyPtBi) was the main benchmark for field-induced magnetic transitions in a Dy analogue (1.4 and 3.7 T). Four works not cited by the paper were also opened at abstract level: a review of the anomalous Hall effect, a study of weak localisation of bulk channels in topological-insulator films, a study of HoPtSb, and a study of rare-earth palladium antimonides and bismuthides. The published title of [52] differs from the arXiv preprint read; the statements used were found in the preprint.

## 7. Methods

Ten topics (05_methods.md). Sound: symmetrised magnetoresistance and antisymmetrised Hall data, raw optical spectra shown with the fit components, an optical dc conductivity that follows from the plotted Drude parameters, a candid statement of functional and lattice sensitivity in the calculations. Gaps: no lattice parameter, phase-purity check or number of samples (Topic 1); no multi-axis magnetometry or lattice subtraction (Topic 2); no uncertainties or sample dimensions (Topics 3, 9); a Hall analysis not constrained by sigma_xx and with no anomalous term (Topic 4); an angular-MR geometry inconsistently stated and amplitudes without phases (Topic 5); a two-dimensional HLN fit to a bulk crystal with a prefactor without units (Topic 6); undocumented Kramers-Kronig extrapolations, no parameter table and no Pauli-blocking estimate (Topic 7); no AFM or transport calculation (Topic 8); no data availability statement and a missing SM section (Topic 10). Of the 45 checklist items, 38 'depart', 4 'not enough detail to tell', 2 'comply' (P-9 raw data shown beside processed data; P-14 values within established limits) and 1 is 'not applicable' (P-11, no tier-3 claim).

## 8. What would settle the open questions

1. **Smallest set resolving the Critical finding.** (a) A joint fit of rho_xx(B) and rho_xy(B) at 2 K and 4 K with one parameter set, uncertainties and a magnetic term, reproducing the zero-field resistivity and the -3% and -27% MR (B-11, B-10, B-12). (b) M(B) and heat capacity at 2 K through 3-5 T to identify the magnetic state at 4 T (A-07, F-02). (c) A Fermi-surface probe in field (quantum oscillations or ARPES) or a computed Fermi surface for the AFM and polarised states (F-01, E-06).
2. State the measurement geometry for each angular dataset and tabulate C_0, C_2, C_4, phi_2, phi_4 with uncertainties on a finer field grid and across T_N; include scans with B perpendicular to and containing I; correct or justify the abstract's 'both change sign' (C-01, C-03, C-04, C-06, C-08).
3. Hall data with M(B) at the same temperatures to separate an anomalous term (B-09).
4. A Drude-Lorentz parameter table with uncertainties, stated Kramers-Kronig extrapolations, a two-Drude-term fit, and an estimate of 2E_F from Hall densities and calculated velocities to test the 'no linear sigma_1' inference (D-04, D-08, D-10).
5. Lattice parameter, powder diffraction and an antiferromagnetic calculation with a U_eff series, and an activation or optical gap to tie the narrow-gap statement to a measurement (E-01, E-04, E-07).
6. Replace the [52] citation with a source reporting the plasma-frequency scaling, restate the GdPtBi comparison with the numbers from [46], and open [53] and [54] in full to check the 'comparable optical responses' statement (D-06, D-09, D-12).
7. A data-availability statement and the missing SM section.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Antiferromagnetic order at 2.2 K | established |
| B-09: Nonlinear Hall effect as multiband transport | established in part (nonlinear Hall data consistent with more than one carrier type; pocket identification not established) |
| C-04: Both components change sign near 4 T at 2 K (abstract) | established in part (four-fold amplitude changes sign; two-fold does not) |
| D-04: Optics "consistent with" transport | established in part (same order of magnitude; temperature dependence not reproduced) |
| D-07: No clear linear-in-frequency sigma_1 at low energy | established (as an observation within 130-2000 cm^-1) |
| E-01: The compound is a narrow-gap semiconductor (calculation) | established in part (27 meV gap in one functional and phase only) |
| E-05: Anisotropic valence bands and sensitivity to magnetic polarisation (calculation) | established (as a calculation result for the ferromagnetic phase) |
| E-09: DyPtSb lies close to the trivial/inverted boundary, not a topological semimetal | established in part (near a boundary in the calculations only) |
| F-01: Field-induced modification of the electronic structure near the AFM to spin-polarised crossover | established in part (a transport change near 4 T at 2 K; Fermi-surface modification not shown) |
| G-01: Transport is "governed by" multiband conduction and field-induced evolution | not established |
| G-02: Characterised as a multiband low-carrier antiferromagnet whose transport is closely tied to its electronic structure | established in part (low-carrier antiferromagnet with nonlinear Hall; multiband assignment and tie to the electronic structure not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS composition | 1 | Supported | none | Medium |
| A-02 | Antiferromagnetic order at 2.2 K (headline) | 1 | Supported | none | High |
| A-03 | Curie-Weiss moment and temperature | 1 | Supported | none | Medium |
| A-04 | Magnetisation of 6 mu_B and the CEF explanation | 1 | Partially Supported | Minor | Medium |
| A-05 | Metamagnetic anomaly at 0.8 T | 1 | Supported | none | Medium |
| A-06 | Schottky hump near 8 K | 1 | Supported | none | Medium |
| A-07 | AFM suppressed near 3 T | 1 | Supported | none | Medium |
| B-01 | Shape of rho(T) | 1 | Supported | none | High |
| B-02 | "Semiconductor-like" resistivity | 1 | Partially Supported | Minor | Medium |
| B-03 | Crossover explanation of rho(T) | 1 | Partially Supported | Minor | Medium |
| B-04 | MR upturn above about 4 T | 1 | Supported | none | Medium |
| B-05 | Chiral anomaly unlikely | 2 | Partially Supported | Minor | Medium |
| B-06 | The high-field upturn is "unexpected" | 2 | Partially Supported | Minor | Medium |
| B-07 | Weak antilocalization from the low-field cusp | 2 | Unsupported | Minor | Medium |
| B-08 | Nonlinear Hall curves | 1 | Supported | none | High |
| B-09 | Nonlinear Hall effect as multiband transport (headline) | 2 | Partially Supported | Major | Medium |
| B-10 | Three-band fit at 2 K, two-band fit at 4-50 K | 2 | Partially Supported | Minor | Medium |
| B-11 | Three-band parameters at 2 K | 2 | Contradicted | Major | Medium |
| B-12 | High-temperature MR from multiband transport | 1 | Unsupported | Minor | Medium |
| C-01 | Measurement geometry of the angular scan | 1 | Unsupported | Major | High |
| C-02 | Two-fold at low field, higher harmonics with field | 1 | Supported | none | Medium |
| C-03 | Quality of the C0 + C2 + C4 fit | 1 | Partially Supported | Minor | Medium |
| C-04 | Both components change sign near 4 T at 2 K (abstract) (headline) | 2 | Partially Supported | Major | High |
| C-05 | Four-fold amplitude changes sign | 2 | Supported | none | Medium |
| C-06 | Two-fold amplitude changes sign | 2 | Contradicted | Major | High |
| C-07 | Behaviour at 4 K | 1 | Supported | none | Medium |
| C-08 | The 4 T scale in MR and AMR is the same and connected | 2 | Partially Supported | Major | Medium |
| D-01 | Screened plasma frequency 230 to 278 cm^-1 | 1 | Supported | none | Medium |
| D-02 | Opposite trend to GdPtBi | 1 | Supported | none | High |
| D-03 | Two phonons near 130-150 cm^-1 | 1 | Supported | none | Medium |
| D-04 | Optics "consistent with" transport (headline) | 2 | Partially Supported | Major | Medium |
| D-05 | Eq. (3) and HoPdBi [6] | 1 | Partially Supported | Minor | High |
| D-06 | Plasma frequencies "slightly larger, but of the same order" as GdPtBi | 1 | Partially Supported | Minor | High |
| D-07 | No clear linear-in-frequency sigma_1 at low energy (headline) | 2 | Supported | none | Medium |
| D-08 | No power law implies no three-fold crossings | 2 | Unsupported | Major | Medium |
| D-09 | T^2 Drude weight in Dirac/Weyl semimetals, cited to [51], [52], [56]-[59] | 2 | Partially Supported | Minor | High |
| D-10 | DyPtSb does not follow T^2 scaling | 2 | Supported | none | Medium |
| D-11 | DyPtSb is a low-carrier narrow-gap semimetal or semiconductor-like state | 2 | Partially Supported | Minor | Medium |
| D-12 | Optical responses predicted for [53] and [54] | 1 | Unsupported | Minor | Low |
| E-01 | The compound is a narrow-gap semiconductor (calculation) (headline) | 2 | Partially Supported | Major | Medium |
| E-02 | Trivial band order, as for LuPtSb [16] | 1 | Partially Supported | Minor | Medium |
| E-03 | GGA gives a zero gap with Fermi level at the Dirac point | 1 | Supported | none | Medium |
| E-04 | Ferromagnetic phase lies near the trivial-inverted boundary | 2 | Partially Supported | Minor | Medium |
| E-05 | Anisotropic valence bands and sensitivity to magnetic polarisation (calculation) (headline) | 2 | Supported | none | Medium |
| E-06 | Calculated anisotropy "can account for" the AMR | 2 | Unsupported | Major | Medium |
| E-07 | U_eff dependence of the 4f position | 1 | Unsupported | Minor | Medium |
| E-08 | DOS consistent with the optical conductivity | 2 | Partially Supported | Minor | Medium |
| E-09 | DyPtSb lies close to the trivial/inverted boundary, not a topological semimetal (headline) | 2 | Partially Supported | Major | Medium |
| E-10 | Sb-based half-Heuslers near the boundary [16] | 1 | Partially Supported | Minor | Low |
| F-01 | Field-induced modification of the electronic structure near the AFM to spin-polarised crossover (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | Electronic states modified in the spin-polarised regime above 4 T | 2 | Partially Supported | Major | Medium |
| F-03 | Same field in two independent measurements implies Fermi-surface reconstruction | 2 | Unsupported | Major | Medium |
| F-04 | Fermi-surface modification "previously discussed" in [43], [44] | 1 | Supported | none | Medium |
| F-05 | Hall data "further corroborate" Fermi-surface reconstruction | 2 | Unsupported | Major | Medium |
| F-06 | Relative importance of the mechanisms assessed | 2 | Unsupported | Major | Medium |
| G-01 | Transport is "governed by" multiband conduction and field-induced evolution (headline) | 2 | Unsupported | Critical | Medium |
| G-02 | Characterised as a multiband low-carrier antiferromagnet whose transport is closely tied to its electronic structure (headline) | 2 | Partially Supported | Major | Medium |
| G-03 | DyPtSb largely unexplored | 1 | Supported | none | Medium |
| G-04 | Broader significance for Sb-based half-Heuslers | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hutt, Yaresko, Schilling, Shekhar, Felser, Dressel, Pronin, Linear-in-Frequency Optical Conductivity in GdPtBi due to Transitions near the Triple Points, Phys. Rev. Lett. 121, 176601 (2018) | full_text | confirmed |
| C-002 | Xu et al., Optical spectroscopy of the Weyl semimetal TaAs, Phys. Rev. B 93, 121110(R) (2016) (arXiv:1510.00470, preprint title 'Optical Signatures of Weyl Points in TaAs') | full_text | confirmed |
| C-003 | Chorsi, Yue, Iyer, Goyal, Schumann, Stemmer, Liao, Schuller, Widely Tunable Optical and Thermal Properties of Dirac Semimetal Cd3As2, Adv. Opt. Mater. 8, 1901192 (2020) | full_text | confirmed |
| C-004 | Liu, Hellerstedt, Edmonds, Fuhrer, Temperature-dependent n-p transition in a three-dimensional Dirac semimetal Na3Bi thin film, Phys. Rev. B 96, 235412 (2017) | full_text | confirmed |
| C-005 | Ashby, Carbotte, Chiral anomaly and optical absorption in Weyl semimetals, Phys. Rev. B 89, 245121 (2014) | full_text | confirmed |
| C-006 | Tabert, Carbotte, Optical conductivity of Weyl semimetals and signatures of the gapped semimetal phase transition, Phys. Rev. B 93, 085442 (2016) | full_text | confirmed |
| C-007 | Tabert, Carbotte, Nicol, Optical and transport properties in three-dimensional Dirac and Weyl semimetals, Phys. Rev. B 93, 085426 (2016) | full_text | confirmed |
| C-008 | Rodionov, Syzranov, Conductivity of a Weyl semimetal with donor and acceptor impurities, Phys. Rev. B 91, 195107 (2015) | full_text | confirmed |
| C-009 | Dhital et al., Multi-k magnetic structure and large anomalous Hall effect in candidate magnetic Weyl semimetal NdAlGe, Phys. Rev. B 107, 224414 (2023) | full_text | confirmed |
| C-010 | Malick, Swiatek, Blawat, Singleton, Klimczuk, Large magnetoresistance and first-order phase transition in antiferromagnetic single-crystalline EuAg4Sb2, Phys. Rev. B 110, 165149 (2024) | full_text | confirmed |
| C-011 | Pavlosiuk, Kaczorowski, Fabreges, Gukasov, Wisniewski, Antiferromagnetism and superconductivity in the half-Heusler semimetal HoPdBi, Sci. Rep. 6, 18797 (2016) | full_text | confirmed |
| C-012 | Hermet, Niedziolka, Jund, A first-principles investigation of the thermodynamic and mechanical properties of NiTiSn Heusler and half-Heusler materials, RSC Adv. 3, 22176 (2013) | full_text | confirmed |
| C-013 | Feng, Xiao, Zhang, Yao, Half-Heusler topological insulators: A first-principle study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010) | full_text | confirmed |
| C-014 | Zhang, Zhu, Qiu, Tian, Cao, Mao, Ke, Field-induced magnetic phase transitions and the resultant giant anomalous Hall effect in the antiferromagnetic half-Heusler compound DyPtBi, Phys. Rev. B 102, 094424 (2020) | full_text | confirmed |
| C-015 | Al-Sawai et al., Topological electronic structure in half-Heusler topological insulators, Phys. Rev. B 82, 125208 (2010) | abstract | confirmed |
| C-016 | Joshi et al., A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M = Ti, Zr and Hf), Heliyon 5, e01155 (2019) | abstract | confirmed |
| C-017 | Mansur et al., First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectronic applications, RSC Adv. 15, 38562 (2025) | abstract | confirmed |
| C-018 | Chen et al., Unconventional Anomalous Hall Effect in the Canted Antiferromagnetic Half-Heusler Compound DyPtBi, Adv. Funct. Mater. 32, 2107526 (2021) | abstract | confirmed |
| C-019 | Ueda et al., Noncentrosymmetric half-Heusler family of RAuSn with controllable band spin texture and colossal magnetoresistance, Phys. Rev. B 111, 035140 (2025) | abstract | confirmed |
| C-020 | Tanner, Use of x-ray scattering functions in Kramers-Kronig analysis of reflectance, Phys. Rev. B 91, 035123 (2015) | full_text | confirmed |
| C-021 | Kuzmenko, Kramers-Kronig constrained variational analysis of optical spectra, Rev. Sci. Instrum. 76, 083108 (2005) | full_text | confirmed |
| C-022 | Hosur, Parameswaran, Vishwanath, Charge Transport in Weyl Semimetals, Phys. Rev. Lett. 108, 046602 (2012) | full_text | confirmed |
| C-023 | Shao et al., Optical signatures of Dirac nodal lines in NbAs2, Proc. Natl. Acad. Sci. U.S.A. 116, 1168 (2019) | full_text | confirmed |
| C-024 | Neubauer, Carbotte, Nateprov, Lohle, Dressel, Pronin, Interband optical conductivity of the [001]-oriented Dirac semimetal Cd3As2, Phys. Rev. B 93, 121202(R) (2016) | full_text | confirmed |
| C-025 | Popovic, Kliche, Liu, Aliev, Vibrational properties of MeNiSn (Me = Ti, Zr, Hf), Solid State Commun. 74, 829 (1990) | metadata | unverified |
| C-026 | Nagaosa, Sinova, Onoda, MacDonald, Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | abstract | confirmed |
| C-027 | Lu, Shen, Weak localization of bulk channels in topological insulator thin film, Phys. Rev. B 84, 125138 (2011) | abstract | confirmed |
| C-028 | Ciesielski et al., Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. (2020) | abstract | confirmed |
| C-029 | Gofryk et al., Magnetic and transport properties of the rare-earth-based Heusler phases RPdZ and RPd2Z (Z = Sb, Bi), Phys. Rev. B 72, 094409 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

- One agent ran every phase in one context; no sub-agent tool was available, so Phase 7 was not done in a fresh context (07_verification.md).
- Figure values (rho(2 K), C_2 and C_4, Hall-fit values at 4-50 K, sigma_dc points, MR percentages) were read from plots in the PDF and are approximate; no raw data or fit tables were available. The 4 K and 8 K Hall-fit comparisons in B-11 and B-12 use values read from a logarithmic plot (Fig. S3(f)) and carry the lowest confidence; the 2 K comparison uses the numbers printed in the SM.
- Abstract-level only: [16], [53], [54], [21], [33] and the four benchmark sources. Publisher full-text hosts for [53], [54] and [16] were not reachable from this environment, so what those papers show beyond their abstracts is unchecked. Record-level only: [45].
- The symmetry argument about allowed harmonics in a cubic crystal (C-01, Topic 5) and the standard criteria for the chiral-anomaly test (B-05) are recalled from the field, not from an opened source, and are marked as such.
- The arXiv v1 PDF with its Supplementary Information was reviewed. The related journal version (Physical Review B 114, 154412, dated 14 Sep 2026 by Crossref) was not obtained and was not compared. The SM contents list names 'Sec. S6 Fermi surfaces', which is absent from the supplied SM; no claim relies on it.
- The calculations (DFT) were not repeated; model results are judged by what the paper reports and by the sources opened.
- The reading of 'DyPtSb largely unexplored' (G-03) rests on a limited index search, not an exhaustive literature search.
- No attempt was made to contact the authors, and nothing about the authors was searched.
