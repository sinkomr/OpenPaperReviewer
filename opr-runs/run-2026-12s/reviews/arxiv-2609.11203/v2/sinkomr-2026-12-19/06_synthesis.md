# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, version v2 (15 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-18) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a set of measurements on bulk CrPS4 and on one CrPS4/In2Se3 stack, and claims a coupled spin-phonon-electronic state that persists to a temperature T* ≈ 120 K, three times the Néel temperature (≈ 38 K), driven by short-range magnetic correlations and a local distortion of the CrS6 octahedra, and a transfer of this effect into the adjacent In2Se3. What holds: several Raman modes depart from a three-phonon reference curve below about 100 K, 1/χ departs from a Curie-Weiss line near 120-130 K, the resistance has a kink at 110-140 K, and the PL sub-structure resolves on cooling; independent work (an arXiv magnetic-PDF study, opened) reports short-range ferromagnetic chain correlations to about 100 K. What does not: T* is not defined by any criterion and the paper's own probes give 110 to 170 K; the Raman departures are not separated from thermal-expansion effects; the statement that only CrS6 modes respond is contradicted by the paper's own supplement; no structural measurement shows a local distortion; the Huang-Rhys analysis compares unlike PL bands across the temperature at which the PL mechanism changes; and the heterostructure result rests on one stack with no control, with departures of 0.1-0.3 cm⁻¹ that the interface (≲ 1% of the probed volume) cannot account for. The single most important reason: the heterostructure "proximity effect" and the causal chain from correlations to distortion to coupling are inferred from coincidence and small departures from fitted curves, without a control or a structural measurement.

**In plain language.** The authors cooled a layered magnetic crystal and looked at its vibrations, light emission and electrical behaviour. Several of these change in a temperature range around 100-170 K, well above the temperature at which the magnetism orders, and an independent neutron study agrees that magnetic correlations survive in that range. The paper goes further and says the changes are linked by a lattice distortion and even reach a second material placed on top. The first part is reasonable; the links and the second material are not demonstrated, because the key measurements (structure at that temperature, a control sample) were not done and the effects seen in the second material are tiny.

## 2. What the paper establishes

- The crystal is c-oriented and ordered at room temperature (A-01, A-02 narrowed), orders magnetically at ≈ 37 K (A-03), and 19 Raman modes are resolved (A-07).
- Several Raman modes (Cr-S and P-S assigned) show departures of 0.1-0.5 cm⁻¹ (A3 up to 3.9 cm⁻¹ at low temperature) from a three-phonon curve below about 100 ± 20 K, with a scatter of ≈ 0.05 cm⁻¹ in the reference region (B-02, B-06 narrowed; Fig. S6). The ordering of the low-temperature shifts, A3 largest, is read directly from data (B-08).
- R(T) of one crystal has a kink at 110-140 K (C-04) and is semiconducting (C-01).
- PL sub-structure grows on cooling, as in the literature (D-02, G-03), and the isolated In2Se3 flake follows its anharmonic curves (E-10); both layers' Raman modes appear in the stack (E-01).
- Short-range ferromagnetic correlations above TN are supported by an independent study (G-07, F-04).
- The supplementary information is complete for the items the text cites, and the data are plotted with error bars on Raman positions and widths.

## 3. Main problems

### 3.1 Critical

#### I-1: The CrPS4/In2Se3 "proximity effect" is not demonstrated (E-07, E-08, E-09)

One stack (In2Se3 ≈ 96 nm on CrPS4 ≈ 42 nm) is compared with an isolated In2Se3 region on SiO2. The frequency departures are 0.1-0.3 cm⁻¹ below ≈ 40 K, and to ≈ 90 K for the 94 cm⁻¹ mode (1-5 times the error bars; Fig. 7d-f) and the linewidth excesses are 0.2-1 cm⁻¹ below ≈ 100 K (Fig. 8c,d); the authors call the frequency deviation at T* "marginal". There is no control stack on a non-magnetic layer, no second device, and no temperature series of the CrPS4 modes in the stack. Strain from differential thermal contraction, including CrPS4's own lattice response, is an ordinary explanation that nothing excludes. An estimate (E-07; assumed absorption coefficient 3×10⁴-3×10⁵ cm⁻¹) puts the 2 nm next to the interface at 0.04-1.5% of the In2Se3 Raman signal; a short-range magnetic proximity effect would be too small to produce 0.1-0.5% shifts (a 0.2 cm⁻¹ shift of the whole line would need the interface layer itself to shift by 13-30 cm⁻¹). A strain route, which the authors might count as an influence, is not the magnetic proximity effect they claim, and it is not tested either. In the end E-08 is narrowed to "small departures in one stack", E-09 depends on E-07. Resolution: the same measurement on a control stack (In2Se3 of the same thickness on a non-magnetic layer), a second CrPS4 stack, a thin In2Se3 flake, and the CrPS4 modes tracked in the stack.

### 3.2 Major

#### I-2: T* is not defined, and the Raman departure is not separated from lattice expansion (B-06, F-01, F-05)

T* is read by eye. The paper's own markers are 120 K (abstract, Figs 2, S5), 130 K (p. 5), ≈ 133 K (Fig. 4a), ≈ 148 K (Fig. 4b), a step at 140-170 K (Fig. 5f) and ≈ 110 K (Fig. 8). The Raman residuals of Fig. S6 resolve a departure only below ≈ 90-100 K, so the "120 K" is not what the data resolve. The reference curve has no volume term, although the paper itself invokes a lattice anomaly near 130 K; an order-of-magnitude estimate (B-06; γG = 1-3, ΔV/V = 3×10⁻⁴-3×10⁻³) gives shifts of 0.03-5.5 cm⁻¹ across the modes, covering every departure above TN and every low-temperature shift except A3's +3.9 cm⁻¹ (the upper bound for that mode is 1.6 cm⁻¹, so a direct spin-phonon term is likely in A3 below TN; this does not bear on persistence to T*). A lattice response to magnetic order is itself a spin-lattice effect and is supported by an independent PDF study; what is not shown is a direct spin-phonon term, or one common T*. Resolution: a stated fit window and criterion, and Raman frequencies against measured lattice parameters on the same crystal.

#### I-3: The statement that only CrS6 modes respond at T* is contradicted by the supplement (B-01, B-05, F-02)

Fig. S5 and Table S1 show that the P-S modes A4, B5 and A10 depart from the curve from ≈ 100-120 K, by ≈ 0.15-0.2 cm⁻¹ at 40-90 K, comparable with B1 and B4, and the Cr-S octahedral breathing modes A5 and B6, and A7, B7, do not depart. The main text names only A8 and A9 as the P-S modes, the two that behave as claimed. The statement that the octahedral distortion is "strongly coupled" to the correlations (F-02, "unequivocally") loses its selective evidence. Resolution: onset temperature and amplitude for all 19 modes, tabulated.

#### I-4: No direct evidence of a local lattice distortion (B-07, C-09)

No structural quantity is measured at T*. The evidence is the Raman departures, a Cr L-edge XAS comparison of room temperature with "~100 K" (the sample temperature is "expected", not measured), and a b-axis anomaly cited from ref. [29] whose full text I could not read. "Isostructural" and "no symmetry changes" mean Raman gives no direct bond-length information. Resolution: temperature-dependent XRD or EXAFS on the same crystals through 80-180 K, or a series of XAS spectra with a multiplet simulation.

#### I-5: The PL Huang-Rhys analysis and the B4 assignment (D-03, D-05, D-06, D-07)

S = I(0-1)/I(0-0) is obtained from overlapping Gaussians of ≈ 50 meV width at 29 meV spacing at 120 K, and from two bands 87 meV apart at 300 K, so it is not one quantity through the series. Kim et al. (opened; the paper's ref. [31]) report that the multi-peak phosphorescence band is negligible above 150 K because of thermally activated crossing to fluorescence; the step of S at 140-170 K coincides with that crossover. The same paper states that 4A2 and 2E share a t2g³ configuration with very close equilibrium coordinates along the breathing coordinate, adds that a progression would require a displacement along another normal coordinate, and associates a ≈ 32 meV spacing with a different Raman mode (256.6 cm⁻¹). A 29 ± 3 meV spacing fits A4, B4 and B5 (and A5 at the 40 K spacing of ≈ 33 meV), and B4 is of B (non-totally-symmetric) symmetry while the paper's ΔQ formula is for a breathing mode. An estimate (D-07) gives a state-to-state Cr-S displacement of 0.02-0.035 Å to produce S = 0.23-0.8. Resolution: PL methods, separated P and F bands, replica positions tracked from 50 to 200 K, and a calculation of the coupling mode.

#### I-6: Photocurrent evidence cannot locate a change at T* (C-05)

Twelve points, none between 100 and 150 K, two-probe at one bias with non-linear, asymmetric contacts (Fig. S7); the maximum is at 150-200 K and the decline to 50 K is gradual. Resolution: a denser series between 80 and 180 K and a bias-independent, four-probe measurement.

#### I-7: The causal chain is not tested (F-03)

"Spin-phonon coupling above TN originates from local lattice distortions induced by short-range magnetic correlations, which in turn enhance the electron-phonon interaction." The first link has independent support; the distortion (I-4), the isolation of a spin-phonon term (I-2) and the electron-phonon strength (I-5) are not established, and the order of causation cannot follow from coincident changes in data on different samples. Resolution: an experiment that varies the correlations independently, for example field-dependent Raman and PL through T*, with structural data on the same crystal.

## 4. Minor and cosmetic points

- A-02: (00l) reflections show orientation, not crystal quality; a rocking curve is needed.
- A-03, B-02: TN is ≈ 38 K, ≈ 40 K or ≈ 42 K in different places; T* is 110-148 K.
- A-04: Curie-Weiss constants and fit window are not given.
- A-05: no new Raman modes does not "confirm" unchanged symmetry.
- A-06: 3-4 mW at 632.8 nm on an absorbing crystal with no power series; the TN anomaly at the magnetometry TN suggests small heating at 40 K.
- B-03, B-04, B-09, B-10, B-11: linewidth departures are small and A3's error bars are ± 1.5 cm⁻¹; Table 1 lacks units and uncertainties and is built with a model used above its range (Eq. 3 is zero above TN, the curves reach zero at ≈ 100 K); the "breathing" explanation of A3 is not borne out by A5, B6; the mode assignments come from a source I could not read; the Eq. 1-2 reference has no volume term.
- C-02, C-03, C-06, C-07, C-08: "sudden" overstates gradual changes; the flat R below ≈ 48 K (13.6 MΩ at 0.1 µA) is not shown to be intrinsic; the plot ends at 272 K although the methods say 300 K; the XAS differences are small.
- D-01, D-04: the 2E → 4A2 assignment does not describe the 300 K spectrum; the step in S lies at 140-170 K, not at 120 K.
- E-02 to E-06, E-11: the room-temperature shifts of 0.3 cm⁻¹ do not "establish coupling"; the T* line in Fig. 8 is drawn at ≈ 110 K; E-05 is "marginal" by the authors' word; the multifunctionality statements have no measurement.
- G-01, G-02, G-04 to G-06: the statements taken from [29] and [30] (an anomaly at 120-140 K, a b-axis minimum near 130 K, a similar S enhancement, an absorption-edge slope change) could not be checked from their abstracts; [29]'s abstract already links anomalous Raman shifts to lattice parameters.
- Cosmetic: "Budnaik" for Budniak; the printed Franck-Condon relation has an extra e^(-S) factor; a clause is missing before "[45,46]" on p. 5; the reference list follows the supplement; "In2Se3 flakes" are named in the TEM methods for images of CrPS4; no data availability statement; "vibrionic".

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run was automated).

## 6. References

Opened in full (relevant sections read): [31] Kim et al. (arXiv version: supports the P-band assignment and the fluorescence takeover, and reports the P/F crossover at 100-150 K; its equal-coordinate statement concerns the breathing coordinate and it infers a displacement along another coordinate if the sub-peaks are a progression, a point Phase 7 corrected in the review; Supports in part); [59] Baral et al. (Supports; a preprint); [27] Gu et al. (arXiv preprint of the paper; Fano structure, spin-allowed room-temperature PL; Supports in part). Abstract level (unverified for the statements the paper attaches to them): [29] Fąs et al., [30] Budniak et al., [40] Nguyen et al., [55] Riesner et al. ([29] ties anomalous Raman shifts to measured lattice parameters; the b-axis minimum and the absorption-edge slope change could not be checked), and, for the practice they are named as benchmarks for, [49] Lockwood and Cottam, [57] Zhang and Mugiraneza and Hallas (abstracts only; the stated practice is unverified judgement). [60] Buccoliero et al. was read at abstract level with searched passages (Supports in part, for a general statement). Not read or not reached: [28] Pandey et al. (mode assignments; record only), [45] Balkanski et al. and [48] Granado et al. (records only), the other references (records only).

## 7. Methods

The room-temperature characterization is sound, the Raman positions are precise, and the isolated In2Se3 reference is a good same-run comparison. Gaps: no statement of the temperature scale near T*, the fit window or the criterion for T*, no volume term, Eq. 3 used outside its range, transport details missing, PL methods absent, XAS at two temperatures, one stack without control, no uncertainties on T*, λ or S, no replication, no data statement. See `05_methods.md`.

## 8. What would settle the open questions

The smallest set that would resolve the Critical finding (I-1): (1) the same Raman series on a control stack, In2Se3 of the same thickness on a non-magnetic van der Waals layer; (2) a second CrPS4/In2Se3 stack with a thin (≲ 10 nm) In2Se3 flake; (3) the CrPS4 mode series in the stack.

Then, most decisive first: temperature-dependent XRD or EXAFS on the same crystals through 80-180 K (I-2, I-4); a stated fit window and a criterion for T* applied to all 19 modes with uncertainties, with a quasi-harmonic term (I-2, I-3); PL with separated phosphorescence and fluorescence bands and tracked replica positions (I-5); a denser four-probe photoconductivity series (I-6); a field-dependent Raman and PL experiment through T* (I-7); a Raman power series at 100-130 K, Curie-Weiss constants with window sweep, I-V linearity and contacts for the transport sample, a rocking curve, and a data statement (Minor points).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: Raman spin-phonon coupling persisting up to T* (~120 K) | established in part |
| B-07: concomitant with local lattice distortion | established in part |
| C-04: electrical transport changes significantly at T* | established |
| C-05: optoelectronic response changes significantly at T* | established in part |
| D-05: vibronic progression suggests stronger electron-phonon coupling around T* | established in part |
| E-07: heterostructure demonstrates the CrPS4 anomaly influences In2Se3 | not established |
| E-08: In2Se3 lattice dynamics significantly modified at T* | established in part |
| F-01: a short-range-correlation-driven coupled state far above TN | established in part |
| F-03: spin-phonon coupling originates from distortions induced by correlations, enhancing electron-phonon coupling | established in part |
| F-05: robust spin-lattice-electron coupling persisting far above TN | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The images show a well-defined, ordered structure with no ... | 1 | Supported |  | Medium |
| A-02 | shows only the (00C) reflection, confirming the high quality ... | 1 | Partially Supported | Minor | High |
| A-03 | The inflection point in χ (M/H) around 40 K ... | 1 | Supported |  | High |
| A-04 | The fit deviates from experimentally observed 1/χ around T*~120 ... | 2 | Partially Supported | Minor | Medium |
| A-05 | confirm the absence of any new Raman modes in ... | 1 | Partially Supported | Minor | Medium |
| A-06 | The power of the laser was kept at ~ ... | 1 | Partially Supported | Minor | Medium |
| A-07 | A total of 19 Raman-active modes were observed in ... | 1 | Supported |  | High |
| B-01 | Raman modes related to CrS6 octahedra showed deviation from ... | 2 | Partially Supported | Major | High |
| B-02 | The fit matches well up to 130 K, while ... | 2 | Partially Supported | Minor | Medium |
| B-03 | The linewidth of Raman modes related to CrS6 octahedral ... | 2 | Partially Supported | Minor | Medium |
| B-04 | We calculated the spin-phonon coupling constant and listed it ... | 2 | Partially Supported | Minor | Medium |
| B-05 | Importantly, only phonon modes involving CrS6 octahedral vibration showed ... | 2 | Contradicted | Major | Medium |
| B-06 | Raman spectroscopy reveals spin-phonon coupling persisting up to T* ... | 2 | Partially Supported | Major | Medium |
| B-07 | concomitant with local lattice distortion | 2 | Partially Supported | Major | Medium |
| B-08 | Among all active Raman modes, the A3 mode associated ... | 1 | Supported |  | Medium |
| B-09 | because the octahedral breathing vibration directly modulate the Cr-S ... | 2 | Unsupported | Minor | Medium |
| B-10 | Among them, B1, B3, B4 and A3 modes are ... | 1 | Cannot Evaluate | Minor | Low |
| B-11 | We adopted the three-phonon decay model of Balkanski et ... | 1 | Partially Supported | Minor | Medium |
| C-01 | The resistance showed an increase with decreasing temperature, indicating ... | 1 | Supported |  | High |
| C-02 | it shows two anomalies: one at T*, below which ... | 2 | Partially Supported | Minor | Medium |
| C-03 | The photoconductivity with temperature also shows a sudden drop ... | 2 | Partially Supported | Minor | Medium |
| C-04 | both the electrical transport also change significantly at T* | 2 | Supported |  | Medium |
| C-05 | both optoelectronic response also change significantly at T* | 2 | Partially Supported | Major | Medium |
| C-06 | The octahedral distortion changes the Cr-S-Cr bond length and ... | 2 | Unsupported | Minor | Medium |
| C-07 | the long-range spin ordering reduces spin dependent scattering, which ... | 2 | Unsupported | Minor | Medium |
| C-08 | Subtle but observable modification in the spectral line shape ... | 2 | Partially Supported | Minor | Medium |
| C-09 | This modification at the Cr L-edge with temperature confirms ... | 2 | Unsupported | Major | Medium |
| D-01 | The observed PL arises from the 2E to 4A2 ... | 1 | Partially Supported | Minor | High |
| D-02 | several sub-peaks or overtones begin to appear as the ... | 1 | Supported |  | High |
| D-03 | We calculated S from the relative intensities of the ... | 2 | Unsupported | Major | Medium |
| D-04 | Interestingly, it also showed a sudden rise at~T*. | 2 | Partially Supported | Minor | Medium |
| D-05 | The setting of vibrionic progression in photoluminescence spectra suggests ... | 2 | Partially Supported | Major | Medium |
| D-06 | confirming that the octahedral shear vibrational mode (B4 Raman ... | 2 | Unsupported | Major | Medium |
| D-07 | Around T*, the octahedral modification in CrS6 leads to ... | 2 | Unsupported | Major | Medium |
| E-01 | Red spectra recorded on the heterostructure region showed the ... | 1 | Supported |  | High |
| E-02 | the E mode peak is observed at 26.7 cm-1 ... | 1 | Supported |  | Medium |
| E-03 | This establishes the coupling between the two layers in ... | 2 | Unsupported | Minor | Medium |
| E-04 | the T-dependence of Raman mode frequencies of In2Se3 deviates ... | 2 | Partially Supported | Minor | Medium |
| E-05 | the E mode (~90 cm-1) of In2Se3 (Figure 7(e)) ... | 2 | Partially Supported | Minor | Medium |
| E-06 | in the heterostructure, deviations from anharmonicity were observed from ... | 2 | Partially Supported | Minor | Medium |
| E-07 | we demonstrate that the anomaly associated with the coupled ... | 3 | Unsupported | Critical | Medium |
| E-08 | The lattice dynamics of In2Se3 is significantly modified across ... | 2 | Partially Supported | Major | Medium |
| E-09 | This is one of the unique studies where the ... | 2 | Unsupported | Major | Medium |
| E-10 | In Figures (a)-(c), no phonon anomaly was observed in ... | 1 | Supported |  | Medium |
| E-11 | This interfacial manifestation opens up new possibilities for achieving ... | 1 | Unsupported | Minor | Medium |
| F-01 | A short-range spin correlation-driven, strongly intercoupled spin-phonon-electronic state far ... | 2 | Partially Supported | Major | Medium |
| F-02 | These observations unequivocally suggest that short-range magnetic correlations persist ... | 2 | Partially Supported | Major | Medium |
| F-03 | The results indicate that spin–phonon coupling above TN in ... | 3 | Partially Supported | Major | Medium |
| F-04 | It is highly likely that the in-plane ferromagnetic exchange ... | 1 | Supported |  | Medium |
| F-05 | we establish robust multifunctional correlations in the van der ... | 2 | Partially Supported | Major | Medium |
| G-01 | temperature-dependent structural and optical measurements revealed pronounced anomalies in ... | 2 | Cannot Evaluate | Minor | Low |
| G-02 | the microscopic origin of this higher-temperature anomaly (around 120-140 ... | 2 | Partially Supported | Minor | Medium |
| G-03 | indicating fluorescence behaviour dominates above 130 K [31] | 1 | Supported |  | Medium |
| G-04 | exhibits a change in the slope of its temperature ... | 1 | Cannot Evaluate | Minor | Low |
| G-05 | Former temperature-dependent X-ray diffraction studies illustrated lattice modification in ... | 2 | Cannot Evaluate | Minor | Low |
| G-06 | Earlier optical absorption studies showed a similar enhancement of ... | 2 | Cannot Evaluate | Minor | Low |
| G-07 | These results are in consonance with recent magnetic pair ... | 2 | Supported |  | High |

## Appendix B: Sources

Access is the level reached in this run (Phase 7 re-opened every source). Status: confirmed or corrected means the source was opened and, as now cited, supports the statement; unverified means it does not.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kim et al., ACS Nano 16, 16385 (2022) [31], arXiv:2206.04194 | full_text | corrected (the review's description of the equilibrium-coordinate statement was incomplete and was fixed) |
| C-002 | Baral et al., arXiv:2605.16541 [59] | full_text | confirmed |
| C-003 | Gu et al., ACS Nano 14, 1003 (2020) [27], arXiv:1910.05164 | full_text | confirmed |
| C-004 | Fąs et al., Adv. Opt. Mater. 13 (2025) [29] | abstract | confirmed (the b-axis statement of the paper stays unverified) |
| C-005 | Budniak et al., Small 16, 1905924 (2020) [30] | abstract | confirmed (the paper's statements about it stay unverified) |
| C-006 | Nguyen et al., J. Mater. Chem. C 12, 12468 (2024) [40] | abstract | confirmed |
| C-007 | Riesner et al., J. Chem. Phys. 156 (2022) [55] | abstract | confirmed |
| C-008 | Buccoliero et al., arXiv:2602.16083 [60] | abstract | confirmed (general statement only) |
| C-009 | Pandey et al., ACS AMI 18, 19797 (2026) [28] | metadata | unverified |
| C-010 | Balkanski, Wallis, Haro, Phys. Rev. B 28, 1928 (1983) [45] | metadata | unverified |
| C-011 | Granado et al., Phys. Rev. B 60, 11879 (1999) [48] | metadata | unverified |
| C-012 | Lockwood and Cottam, J. Appl. Phys. 64, 5876 (1988) [49] | abstract | unverified (details of the formalism not in the abstract) |
| C-013 | Mugiraneza and Hallas, Commun. Phys. 5, 95 (2022), arXiv:2205.07107 | abstract | unverified (recommended practice not in the abstract) |
| C-014 | Zhang, J. Semicond. 40, 091102 (2019) [57] | abstract | unverified (recommended practice not in the abstract) |

Eight of fourteen sources are confirmed or corrected; six are unverified (C-009 to C-014). None of the six carries a Critical or Major finding or the Contradicted verdict; they appear in B-10 (mode assignments not checked), B-11 and A-04 (benchmarks) and in the methods file; B-01 and B-05 rest on the paper's own Table S1 and Fig. S5, not on C-009.

## Appendix C: Limits of this review

- References read only at abstract level or not reached: [29], [30], [40], [55], [60], [49], [57] and the Curie-Weiss tutorial (abstract), [28], [45], [48] (records), the other references (records only). The b-axis anomaly near 130 K, the absorption-edge slope change and the S enhancement attributed to [29] and [30] could not be checked (G-01, G-04, G-05, G-06 are Cannot Evaluate); the mode assignments of [28] could not be checked (B-10). The practice statements in `05_methods.md` that cite C-010 to C-014 are unverified judgement.
- The review reads values off enlarged figure crops with the stated reading uncertainties; raw data were not available. Phase 7 re-read Fig. S5 (A4, B5, A10, A5, B6), Fig. 5f, Fig. 7d-f and Fig. 8c,d at 300-400 dpi and found them consistent with the review within about ± 0.05 cm⁻¹ (frequencies), with one addition (B5, a third P-S mode that departs) and one refinement (the 94 cm⁻¹ In2Se3 offset persists to ≈ 90 K).
- The Raman fit windows, parameters and uncertainties are not given in the paper, so the sensitivity of T* to them could not be tested.
- Order-of-magnitude estimates (E-07 interface fraction, B-06 lattice shifts, D-07 bond displacement) use stated assumed values (absorption coefficient, Grüneisen parameter, strain, bond length, ligand mass), not looked up. Phase 7 recomputed them; the B-06 ranges were corrected (A3's low-temperature shift lies outside the estimated range).
- Baral et al. [59] is a preprint; its results are used as independent support, not as established fact.
- Phase 7 was done by a separate agent with a fresh context that had the phase files but not the reasoning behind the review (see `07_verification.md`).
