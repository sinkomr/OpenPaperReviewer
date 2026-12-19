# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395, v2 (26 Nov 2026); the supplement `Supplemental_Sr2IrO4.pdf` from the arXiv ancillary files was read |
| Notices on the paper | none found (the arXiv listing was opened; it shows no correction, withdrawal or journal reference) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial (Phase 7 done by a separate agent: 9 sources confirmed, 6 left unverified at record or abstract level; none carries a Critical or Contradicted finding) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resonant X-ray diffraction on a Sr2IrO4 single crystal, X-ray powder diffraction on ground crystals, and X-ray photon correlation spectroscopy (XPCS) at two magnetic Bragg reflections, and concludes that lattice distortions scale quadratically with the antiferromagnetic order parameter, that they inherit its 2D XY-like critical behaviour, and that heterogeneous, compressed-exponential magnetic dynamics with critical slowing down are driven by magneto-structural criticality and lattice coupling. What holds: the two-component (1 2 0) profile and its temperature dependence, smooth lattice parameters, an octahedral-rotation anomaly below about 243 K with an effective exponent near 0.19 that matches the exponent others report for the order parameter, a two-step intermediate scattering function at 100 K whose fast fraction changes across the (1 2 0) peak, and compressed-shape relaxation of the (3 2 4̄) reflection at 200 to 220 K. What does not: the dynamics are measured only at magnetic reflections, no lattice dynamics is measured, and the heterogeneous two-channel result exists only at 100 K, so the title's causal claim and the Conclusions' "dynamically imprinting critical magnetic fluctuations onto the lattice" are not shown; no stability control separates the compressed exponents from instrument drift. The single most important reason is that the causal link between criticality, the lattice and the spin dynamics is asserted but never measured.

**In plain language.** The authors measured how the magnetic order and the crystal structure of an iridium oxide change with temperature, and how slowly the magnetic domains rearrange, using X-rays. Their structural data show that the atoms rearrange below about 243 K in step with the magnetic order, which fits earlier work. Their slow-motion data show that the magnetic pattern changes over seconds to about an hour. But they did not measure any motion of the atoms, and the two-speed pattern was seen only at one low temperature, so the claim that the lattice and the near-critical magnetism together drive the slow dynamics is a hypothesis, not a result.

## 2. What the paper establishes

- **Structure.** The powder pattern is fitted by the I41/acd model, and a(T), c(T) and the cell volume vary smoothly from 15 to 375 K (A-01, C-01). Both XPCS reflections are magnetic, as the body-centred selection rule requires, and show a resonance at the Ir L3 edge (A-05).
- **Magnetic order in (1 2 0) and (3 2 4̄).** The (1 2 0) rocking curve has two overlapping components; the high-angle one stays narrow, with a width of 0.05 to 0.08 deg, up to about 240 K, and the other disappears near 225 K (B-02, B-09). T3D is between 225 and 227 K, in line with 224 to 228.5 K in earlier crystals (C-001, C-002, C-005), and the persisting component has TN between 240 and 244 K (B-03, narrowed).
- **Lattice response.** The refined octahedral rotation rises below about 243 K by about 0.9 deg with an effective exponent of 0.19 ± 0.03, equal within error to the 0.18 to 0.195 published for the order parameter and well below the 3D XY value (C-07, C-08, D-04, narrowed). The 2β exponent therefore is consistent with a quadratic relation, but only through the borrowed literature exponent (D-03, narrowed).
- **XPCS.** The processed intermediate scattering functions show a fast and a slow step at 100 K with a fast fraction that grows from 0.2 to 0.6 across the three regions (E-02, E-03); the (3 2 4̄) correlation is nearly static at 170 to 190 K and decays with compressed-shape ISFs of γ = 1.7 to 2.1 at 200 to 220 K (E-09, E-10), with τF rising from 220 to 650 s (E-11, narrowed). The average exponent is 1.8 (E-07).
- **Methods done well.** The SM shows raw rocking curves, raw g2 curves, resonance scans and the refinement table; widths were corrected for instrumental broadening; the sample was equilibrated for 1 h at each temperature; the (3 2 4̄) fits agree between the main text and SM Fig. 11.

## 3. Main problems

### 3.1 Critical

#### I-1: The dynamics are not shown to involve the lattice or to be driven by criticality (F-07, F-08, F-02, F-06)

The title says magneto-structural criticality drives heterogeneous collective dynamics, and the Conclusions say the work demonstrates, "through static and time-resolved measurements", that octahedral distortions "dynamically imprint" critical magnetic fluctuations on the lattice (p. 9). Both XPCS reflections, (1 2 0) and (3 2 4̄), have h + k + l odd and are forbidden for the body-centred structure, so they carry magnetic scattering only (p. 2; Fig. 4b). The powder measurements are static. No lattice dynamics is measured (F-08, Critical, High confidence). The heterogeneous two-channel dynamics are resolved only at 100 K, about 0.42 TN, and near the transition (200 to 220 K) only a single-channel (3 2 4̄) dynamics is shown, while the (1 2 0) curves at 200 K (exponents uncertain by 0.7 to 1.9) and 205 K (noise level) are too poorly determined to show a channel structure (Fig. 4e to 4h; SM Fig. 6). The static "critical" behaviour is an effective exponent over 150 to 245 K (B-07, D-03, D-04). Heterogeneity at 100 K cannot be shown to be driven by criticality near 240 K (F-07, Critical). "Slow-jammed fluctuations … within the coupled pseudospin-octahedral network" (F-02, hedged by "possible" and rated Minor) and the abstract's SOC-and-distortion mechanism (F-06) are hypotheses: no lattice observable, no wave-vector scaling and no alternative (pinned defects, activated domain-wall motion, drift) is tested. What would resolve it: XPCS at a structurally allowed reflection under the same conditions, and the two-channel dynamics at several temperatures up to and through TN.

### 3.2 Major

#### I-2: No control separates the compressed exponents from instrument drift, and the baseline treatment is unverified (E-01, E-06, E-08)

Compressed exponents of 1.7 to 2.1 are what a steady drift or vibration also gives (a Gaussian decay). The paper shows no stability control: no lattice (charge) reflection, no off-resonance data, no flux test (pp. 2 to 3, 6 to 8). The benchmark XPCS study on an antiferromagnet showed a lattice Bragg speckle static for 5 h (C-003). The speckle contrast is only 0.3 to 2 % (SM Figs. 7 to 9), baselines g2(∞) are 1.0847 and 1.0728 at 200 and 210 K but 1.0039 and 1.0021 at 215 and 220 K, and the 100 K slow channels are fitted with an assumed baseline of 1 on curves that decay only to about 0.5 within the 1800 s window (E-01). The γ > 1 result then holds for the processed (3 2 4̄) data (1.7 to 2.1) and for the (1 2 0) channels at about 2σ for the fast ones (E-06). That γ > 1 means "correlated collective dynamics" is a hypothesis (E-08). Resolve with a static-reflection control at the same temperatures, a flux test, and refits with a free baseline.

#### I-3: The assignment of the channels to 3D and 2D XY-like order rests on overlapping regions at one temperature (E-04, F-01)

Pk1 and Pk2 are 0.09 deg apart and each 0.07 to 0.1 deg wide (Figs. 1g, 2b), so the three small regions of one peak all contain both (Fig. 4c, d). No 2D and 3D fraction per region is computed to set against the fast amplitudes 0.2, 0.5 and 0.6. The paper itself calls the assignment "highly suggestive rather than definitive" (p. 8), but treats it as established in the Discussion and Conclusions. The 2D component is resolved only at 100 K, where its "critical" nature cannot be tested, and its extrinsic origin (a defect-related sharp component, C-001) is not excluded. Resolve with the per-region component fractions, a second crystal, and the control of I-2.

#### I-4: "Critical slowing down" rests on four temperatures below T3D (E-11)

τF rises from 220 to 650 s at 200, 210, 215 and 220 K (Fig. 4i; SM Fig. 11), but there is no point at or above T3D, no exponent z or divergence temperature, and the relaxation at 190 K is static (above 1800 s) and about eight times or more faster at 200 K, so τF is not monotonic over 170 to 220 K. Baselines are treated differently at 200 and 210 K from 215 and 220 K. The rise is what critical slowing down would give and what other causes would also give. Resolve with τF(T) in 1 to 2 K steps from 215 to 235 K and a power-law fit.

#### I-5: The theoretical framework does not connect to the measured quantity (F-03, F-04)

Eq. (4) is a first-order cross-correlation of pseudospin and structural-coordinate fluctuations. XPCS measures the time correlation of the magnetic-reflection speckle, and Eq. (4) contains no decay time and no exponent. The claim of a "rigorous theoretical foundation" for the interpretation (F-03) has nothing to compare with the data. The statement that g = 0 "mathematically" gives γ = 1 (F-04) is not derived in the paper or the SM, and the next clause of the same sentence says independent pathways give γ < 1. Resolve with a calculation of the ISF from the model, or drop the claim.

#### I-6: Quadratic scaling is assumed in the fit and not tested against a measured order parameter (D-01, D-02, D-03)

The rotation is fitted with (TN − T)^(2β), assuming Δθ ∝ M², and β is then read as the exponent of M (Fig. 3a). The Landau model of SM Sec. II is mean field and gives β = 1/2; its free energy and wording follow a source on a ferromagnet in a field (C-006). Beyond mean field, a strain coupled through εM² follows an energy-like quantity (the paper itself invokes the thermal expansion and specific heat link, p. 5). The paper's own order-parameter exponents (0.25 ± 0.06, 0.36 ± 0.08, 0.334 ± 0.007) imply Δθ ∝ M^n with n of 1.0 to 1.5, not 2; only the published exponents 0.18(1) and 0.195(4) (C-005, C-001) give n ≈ 2. Since I ∝ M², Δθ ∝ I would be a direct, model-free test with the data in hand and is not shown. Resolve by plotting Δθ against the (1 2 0) intensity on the same crystal.

#### I-7: The "2D XY-like" exponents do not separate 2D from 3D classes, and the decomposition is not shown to be intrinsic (B-04, B-06, B-07, D-04)

The 2D component's exponent β1 = 0.25 ± 0.06 lies within 0.3σ of 0.231, 0.9σ of 0.195 and 1.6σ of 3D XY (0.345); the 3D value is 0.36 ± 0.08 or 0.334 ± 0.007 from a 7-parameter fit with about 8 points in the 2D-only range and a 12-point wide-window fit. Earlier studies of the main order parameter found 0.18(1) and 0.195(4) (C-005, C-001), not 0.33 to 0.36, and the paper does not compare. A sharp component above TN was attributed to defects in C-001. The statement that the lattice "inherits" the 2D XY-like behaviour (D-04) holds through equality with the published order-parameter exponent, not through the paper's decomposition. The 2D value used as benchmark (0.26) is not in an opened source (0.231 for 2D XY, A-04). Resolve with peak-resolved integrated intensities fitted with TN profiled, on two crystals.

#### I-8: Strain and thermal-expansion evidence is ill-defined or at single points (C-06, C-09)

The c-strain plot has an unclear ordinate (Å/K, values near 1), scatter above TN as large as the signal, an exponent of 0.258 ± 0.11 that cannot choose a class, and a baseline fitted over 340 to 375 K from which the data depart near 325 K (C-09). The "second dip" at 210 K in the bond-length derivative is one point on a 5 K grid, and the claim that it "directly matches" the 3D crossover (C-06) rests on a temperature that is itself derived from the crossing of two fitted curves. Resolve with the plotted quantity defined, uncertainties on every point, and a thermodynamic measurement on the same crystal.

## 4. Minor and cosmetic points

- TN is 240, 243, 244 K and T3D 210, 225, 226, 227 K in different places; the stated uncertainties (± 0.8 K, ± 0.03 K) are inconsistent with the spread and the 5 K spacing (B-03; Q-1, Q-2).
- The 2D XY benchmark is quoted as 0.26, a value not found in the opened literature, which gives 0.231 for 2D XY and 0.195(4) for XY with fourfold anisotropy (A-04); the paper uses both classes without saying which exponent each predicts (C-08).
- [24] reports isotropic Heisenberg behaviour and is cited for strong XY anisotropy (A-03).
- ν ≈ 0.69 rests on 7 points with no uncertainty, and the Pk2 widths above 210 K (0.7 to 0.97 deg) exceed the angular extent of the SM profiles (B-10).
- The narrow-component origin is "speculation" without a test (B-11); the narrow rocking widths and survival above T3D are equally what a defect component would show.
- The Ir-O-Ir angle falls by about 1.4 deg between 250 and 195 K and is nearly flat below that, so it does not drop "sharply untill 150 K" (the inset stops at 160 K), and the rotation (8.3 to 9.25 deg) and Ir-O1 (1.9625 to 1.9648 Å) are about 2.5 deg and 0.017 Å below the neutron values (C-03, C-04, C-005).
- The c-axis anomaly begins about 85 K above TN, not only "within the 200–240 K range" (C-02); the bond-length derivative minima are single points (C-05).
- The "enhanced 5d-2p overlap" mechanism is not computed, and a(T) is ordinary thermal contraction (C-10).
- The slow time of about 2900 s at Q1 lies beyond the 1800 s window (E-05); the comparison of (3 2 4̄) and (1 2 0) times is made 100 K apart (E-12); the temperature and wave-vector dependence rests on few points (E-13).
- The pump-probe RIXS result [50] reports faster recovery of 2D than of 3D correlations, as the paper says, but after photo-excitation over picoseconds, so it is not independent support for the XPCS channel assignment (E-14; abstract read). Novelty ("remains unexplored") cannot be judged here (G-01). The last two framing sentences are too general to test (G-02, G-04).
- References: [13] and [40] are one paper; [49] and [63] carry one journal volume and page, which is Kukreja et al.; [62] does not match the record at its cited volume and page; [32] is a Sr3Ir2O7 study cited as a benchmark; [43] and [36] carry publisher corrections that concern figure placement and a figure label and do not touch the statements cited. The SM figure caption has "Fig. ??" and the text cites "SM Fig. S6" for a static 100 K decomposition that SM Fig. 6 does not show.
- No data or code availability statement; the supplement is available only as an ancillary arXiv file and is not mentioned on the PDF.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Opened in full: [25] Vale et al. (supports XY anisotropy and an XY-h4 exponent; does not decompose the order and ascribes a sharp component to defects: supports in part); [24] Fujiyama et al. (reports isotropic Heisenberg behaviour, the opposite of its use for XY anisotropy: contradicts); [48] Shpyrko et al. (supports the fit form and a compressed exponent, and shows the stability control that is missing here: supports); [61] Bouchaud and Pitard (3/2 is an early-time exponent, with 5/4 and an exponential at later times: supports in part); [18] Ye et al. (structure and β = 0.18(1) from neutrons: supports in part); [29] Sharma et al. (the Landau model of a ferromagnet in a field: supports in part). Abstract only: [50] Dean et al. (reports 2D in-plane correlations recovering in a few picoseconds and 3D order in a few hundred picoseconds after photo-excitation, as the paper says; a different regime: supports in part); [38] Zafar et al. (abstract on total scattering and local distortions; no c-axis anomaly at TN or collective response mentioned: not confirmed). Not reached beyond the record: [49] and [63] (the same record), [37], [41], [32] (a Sr3Ir2O7 study). Record checks of the rest of the list are in `01_checklist_and_references.md`: 59 of the 64 entries match by first author, year and location; [62] and [63] are mismatches (above) and the books [28], [30] and [57] were not checked.

## 7. Methods

The review's methods topics (`05_methods.md`) found: sample characterization missing (crystal number, size, composition); the RXD critical fits are wide-window and not separated by peak; the refined oxygen-dependent quantities are not shown with uncertainties and sit below neutron values; baselines and derived quantities for the c strain are ill-defined; XPCS has no stability, flux or energy information, and processing of the contrast and baselines is uneven; values of TN and T3D are not unified; no data or code statement. Sound: the supplement shows raw rocking curves, raw g2 curves, resonance scans and the refinement table; instrument broadening was corrected; equilibration was 1 h; main-text and SM fits agree for (3 2 4̄).

## 8. What would settle the open questions

Most decisive first. The smallest set that would resolve the Critical findings is items 1 and 2.

1. XPCS on a structurally allowed (charge) reflection, and off-resonance, at the same temperatures and times, with a flux test: separates drift and beam effects from sample dynamics and tests lattice dynamics (I-1, I-2).
2. The two-channel (1 2 0) dynamics at several temperatures up to and through TN, with τF(T) from 215 to 235 K in 1 to 2 K steps and a power-law fit (I-1, I-3, I-4).
3. The Pk1 and Pk2 intensity fractions in each ROI against the fast amplitudes, on a second crystal (I-3).
4. Δθ plotted against the (1 2 0) integrated intensity on one crystal (I-6).
5. Peak-resolved integrated intensities fitted with TN free and profiled, with windows from 0.9 TN to TN (I-7).
6. Refits of the 100 K ISFs with g∞ and the background treatment free, and the longest delay restricted (I-2).
7. Refinement uncertainties and a neutron comparison for the rotation and Ir-O1; the plotted c-strain defined with errors (I-8).
8. A calculation of the ISF from Eq. (4), or removal of F-03 and F-04 (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: persisting (1 2 0) component is 2D XY-like and two-dimensional | established in part |
| D-03: distortions scale quadratically with the order parameter | established in part |
| D-04: the lattice distortion inherits 2D XY-like critical behaviour | established in part |
| E-06: compressed exponents (γ > 1) in all cases | established in part |
| E-11: τF increases toward T3D, consistent with critical slowing down | established in part |
| F-01: slow channel with 3D order, fast channel with 2D XY-like order | established in part |
| F-06: SOC and local distortions as the possible mechanism | established in part |
| F-07: title: magneto-structural criticality driving the dynamics | not established |
| F-08: octahedral distortions dynamically imprint critical fluctuations on the lattice | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Room-temperature powder X-ray diffraction pattern confirming the I41 /acd space group. | 1 | Supported | none | Medium |
| A-02 | finely ground Sr2 IrO4 powder (particle size < 20 µm) from the … | 1 | Supported | none | Medium |
| A-03 | Pronounced quasi2D critical fluctuations persist well into the paramagnetic (PM) regime (T … | 1 | Partially Supported | Minor | High |
| A-04 | the 2D XY (β ≈ 0.26) universality class [24, 30, 33] | 1 | Partially Supported | Minor | Medium |
| A-05 | The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane … | 1 | Supported | none | Medium |
| B-01 | The integrated magnetic Bragg scattering intensity (I) is proportional to the square … | 1 | Supported | none | High |
| B-02 | the (1 2 0) rocking curve comprises two distinct components: a lowangle … | 2 | Supported | none | High |
| B-03 | yielding TN ≈ 240 K and T3D ≈ 225 K | 1 | Partially Supported | Minor | Medium |
| B-04 | accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system … | 2 | Partially Supported | Major | Medium |
| B-05 | Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) … | 2 | Partially Supported | Minor | Medium |
| B-06 | This value is close to the 2D XY (β ≈ 0.26) universality … | 2 | Partially Supported | Major | Medium |
| B-07 | The critical exponent β2 extracted from this analysis falls within the standard … | 2 | Partially Supported | Major | Medium |
| B-08 | Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which … | 2 | Partially Supported | Minor | Medium |
| B-09 | The quasi-2D component exhibits a sharp, nearly temperature-independent, FWHM with negligible broadening … | 1 | Supported | none | High |
| B-10 | The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM … | 2 | Unsupported | Minor | Medium |
| B-11 | We speculate that the persistence of 2D XY domain behavior even below … | 2 | Unsupported | Minor | Medium |
| C-01 | both the in-plane (a) and out-of-plane (c) lattice parameters evolve continuously from … | 1 | Supported | none | High |
| C-02 | The c-axis lattice parameter exhibits a distinct anomalous response within the 200–240 … | 2 | Partially Supported | Minor | Medium |
| C-03 | Below ∼ 250 K, the in-plane basal Ir − O1 − Ir … | 2 | Partially Supported | Minor | Medium |
| C-04 | Concurrently, the basal bond length increases abruptly below ∼ 250 K before … | 2 | Partially Supported | Minor | Medium |
| C-05 | a sharp negative drop to its absolute minimum precisely at TN = … | 2 | Partially Supported | Minor | Medium |
| C-06 | Crucially, this structural leveling directly matches the crossover to the 3D long-range … | 2 | Unsupported | Major | Medium |
| C-07 | The fit yields TN = 243 K and β = 0.186 | 2 | Partially Supported | Minor | Medium |
| C-08 | consistent with the critical exponent associated with the 2D XY h4 universality … | 2 | Partially Supported | Minor | Medium |
| C-09 | following a critical scaling form ∆cmag ∝ (TN − T )2β with … | 2 | Unsupported | Major | Medium |
| C-10 | Mechanistically, the continuous contraction of the in-plane (a) lattice parameter brings adjacent … | 2 | Unsupported | Minor | Medium |
| D-01 | the equilibrium strain ϵ and magnetic order parameter M are obtained by … | 2 | Partially Supported | Major | Medium |
| D-02 | This behavior supports a quadratic coupling between the octahedral distortion and the … | 2 | Unsupported | Major | Medium |
| D-03 | we observe that spontaneous structural distortions scale quadratically with the magnetic order … | 2 | Partially Supported | Major | Medium |
| D-04 | the lattice distortion inherits the characteristic 2D XY -like critical behavior of … | 2 | Partially Supported | Major | Medium |
| E-01 | the asymptotic baseline g∞ is taken to be unity for simplicity | 1 | Partially Supported | Major | Medium |
| E-02 | At 100 K and across the Q-regions, the dynamics exhibit two distinct … | 2 | Supported | none | Medium |
| E-03 | with the fast component becoming increasingly dominant over the slow component as … | 2 | Supported | none | Medium |
| E-04 | the low-Q region (Q1 ) is primarily sensitive to 3D correlations … … | 2 | Partially Supported | Major | Medium |
| E-05 | A slow relaxation channel (∼ 103 s) … a faster channel (∼ … | 2 | Partially Supported | Minor | Medium |
| E-06 | The value of the exponent (γ) was found to be > 1 … | 2 | Partially Supported | Major | Medium |
| E-07 | Across all measured dynamical channels and antiferromagnetic reflections, the average value of … | 1 | Supported | none | High |
| E-08 | The observation of exponents γ > 1 indicates that the measured magnetic … | 2 | Partially Supported | Major | Medium |
| E-09 | exhibit nearly static /F (q, τ )/2 at 170–190 K, with relaxation … | 1 | Supported | none | High |
| E-10 | The correlation curves are characterized by a compressed exponential with γ ≈ … | 1 | Supported | none | High |
| E-11 | Above 200 K, τF increases systematically toward T3D ≈ 225 K, indicating … | 2 | Partially Supported | Major | Medium |
| E-12 | The characteristic relaxation times (τF ) and compressedexponential exponents (γ) extracted from … | 2 | Partially Supported | Minor | Medium |
| E-13 | X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics | 2 | Partially Supported | Minor | Medium |
| E-14 | This interpretation is consistent with previous time-resolved resonant inelastic X-ray scattering (RIXS) … | 2 | Partially Supported | Minor | Medium |
| F-01 | A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic … | 2 | Partially Supported | Major | Medium |
| F-02 | The observed dynamics shows slow-jammed fluctuations possible originating from discrete domain-wall rearrangements … | 3 | Unsupported | Minor | Medium |
| F-03 | This formalism provides a rigorous theoretical foundation for interpreting the dynamics resolved … | 2 | Unsupported | Major | Medium |
| F-04 | In the uncoupled limit (g = 0), the subsystems fluctuate independently via … | 2 | Unsupported | Major | Medium |
| F-05 | the collective, ballistic-like relaxation and dissipation of internal structural stresses across the … | 2 | Partially Supported | Minor | Medium |
| F-06 | These findings suggest the role of spin-orbit coupling and local structural distortions … | 3 | Partially Supported | Major | Medium |
| F-07 | Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2 IrO4 | 3 | Unsupported | Critical | Medium |
| F-08 | We demonstrate through static and time-resolved measurements that local octahedral distortions are … | 3 | Unsupported | Critical | High |
| G-01 | Although static pseudospin-lattice coupling is well documented [3, 11, 26, 27] … … | 2 | Cannot Evaluate | Minor | Low |
| G-02 | More broadly, our complementary experimental approach enables the investigation of correlated fluctuations … | 1 | Unsupported | Minor | Medium |
| G-03 | Elucidating the cooperative behaviors of these systems requires a precise probing of … | 1 | Supported | none | Medium |
| G-04 | Correlated quantum phenomena arising from spin-orbit-coupled degrees of freedom provide foundational paradigms … | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

Statuses are the final ones set in Phase 7. The entries below are the outside sources this review relies on or names as evidence. Record checks of the rest of the paper's reference list were run with `scripts/verify_citations.py` and are summarized in `01_checklist_and_references.md`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. G. Vale et al., Phys. Rev. B 92, 020406(R) (2015), arXiv:1506.07720 (paper's ref. [25]) | full_text | confirmed |
| C-002 | S. Fujiyama et al., Phys. Rev. Lett. 108, 247212 (2012), arXiv:1203.1983 ([24]) | full_text | confirmed |
| C-003 | O. G. Shpyrko et al., Nature 447, 68 (2007), doi:10.1038/nature05776, arXiv:cond-mat/0702265 ([48]) | full_text | confirmed |
| C-004 | J. P. Bouchaud and E. Pitard, Eur. Phys. J. E 6, 231 (2001), doi:10.1007/s101890170005, arXiv:cond-mat/0107465 ([61]) | full_text | confirmed |
| C-005 | F. Ye et al., Phys. Rev. B 87, 140406(R) (2013), arXiv:1302.2890 ([18]) | full_text | confirmed |
| C-006 | S. Sharma et al., Phys. Rev. Mater. 5, 064409 (2021), arXiv:2008.00057 ([29]) | full_text | confirmed |
| C-007 | R. Kukreja et al., Phys. Rev. Lett. 121, 177601 (2018), doi:10.1103/PhysRevLett.121.177601: the record behind [49] and [63] | metadata | unverified |
| C-008 | Götze and Sperl, Phys. Rev. E 66, 011405 (2002), doi:10.1103/PhysRevE.66.011405: the record at the location cited for [62] | metadata | unverified |
| C-009 | M. P. M. Dean et al., Nature Materials 15, 601 (2016), doi:10.1038/nmat4641 ([50]) | abstract | confirmed |
| C-010 | J. Vale et al., J. Phys.: Condens. Matter 31, 185803 (2019), doi:10.1088/1361-648x/ab0471 ([32]; a Sr3Ir2O7 study) | metadata | unverified |
| C-011 | S. D. Wilson et al., Phys. Rev. B 79, 184519 (2009), doi:10.1103/PhysRevB.79.184519 ([41]; a BaFe2As2 neutron study) | metadata | unverified |
| C-012 | A. M. M. Abeykoon et al., Phys. Rev. Lett. 111, 096404 (2013), doi:10.1103/PhysRevLett.111.096404 ([37]) | metadata | unverified |
| C-013 | A. Zafar et al., Phys. Rev. Res. 8, L032024 (2026), doi:10.1103/g3cv-g5zj ([38]) | abstract | unverified |
| C-014 | Publisher Correction to [43], npj Quantum Mater. 7, 96 (2022), doi:10.1038/s41535-022-00510-1 (misplaced figures; does not touch the statement [43] is cited for) | full_text | confirmed |
| C-015 | Publisher Correction to [36], Nat. Commun. 10, 2325 (2019), doi:10.1038/s41467-019-10314-w (a figure label; does not touch the statement [36] is cited for) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement was not part of the PDF given; it was found as an ancillary file on the arXiv listing and read. It has no raw data files.
- Not read in full: [50] (Dean et al.) and [38] (Zafar et al.), of which only the abstracts were read; [49] and [63], [37], [41] (records only) and the books [28], [30], [57]; Kosterlitz [33] (supplier of the 2D XY number 0.26) and Crawford [39] were not opened. The publisher corrections to [43] and [36] were opened: they concern figure placement and a figure label.
- Values read from plots carry the uncertainty stated for each; the re-fit of Fig. 3a (C-07) used values read from the plot and is indicative only.
- No raw XPCS images or refinement files were available; no check of the speckle statistics beyond what the figures show was possible.
- The argument that, beyond mean field, strain follows an energy-like quantity (D-01) is reasoning from the paper's own framework, not an opened source, and is Medium confidence.
- Novelty (G-01) was checked by a limited arXiv search only.
- The review reads the paper as published on arXiv and does not assess its authors. This is an AI-assisted draft for a qualified person to check.
