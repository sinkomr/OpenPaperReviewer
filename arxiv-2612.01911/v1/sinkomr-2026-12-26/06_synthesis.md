# Review of "Influence of Organic-Chain Engineering on Phase Transition Thermodynamics and Phonon Dynamics in Mixed-Ligand 2D Perovskites"

| | |
|---|---|
| Paper | arXiv:2612.01911v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports diffraction, calorimetry and Raman measurements on (DDA)2−n(OA)nCuCl4. The survey results hold: the layer spacing falls with OA content, the transition temperature drops by about 60 K, near-equimolar samples show a single transition with small hysteresis, and both end members show sharp Raman changes. The quantitative and mechanistic reading is weaker. At 40 to 55 % OA the plotted transition entropy does not follow from the plotted enthalpy; the configurational-entropy estimate counts one chain where there are two; the sample at the reported enthalpy minimum shows a second diffraction maximum; and the Raman linewidths of the equimolar compound show no step separate from a gradual rise. The most consequential single point is the first pair: the minimum and its explanation rest on numbers that need to be recomputed. Supplementary material was not available.

**In plain language.** The authors mixed long and shorter organic chains into a layered copper chloride crystal and showed that this changes the temperature at which it absorbs heat. That main effect is well shown. Some of the numbers on how much heat is absorbed, and the explanation of why, do not yet add up.

## 2. What the paper establishes

- Layer spacing contracts by about 24 % across the series (A-04) and volume per formula unit by 20.2 % (A-03).
- The main transition moves from about 330 K to 272 K (E-06, F-02); n = 1.0 and 1.1 show one transition (B-03) and the OA end member two (B-05).
- Calorimetric features are reversible on cooling (B-06), and the equimolar hysteresis is about 3 K (E-05).
- Chain Raman modes lose definition above the transitions (D-01), DDA linewidths step sharply (D-03), and the anomalies track the transitions (D-07).
- The observations are consistent with chain conformational disordering (F-01, B-07, E-07).
- Covering all six compositions with both diffraction and DSC on heating and cooling, and showing linewidth error bars, are sound practice.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails entirely.

### 3.2 Major

#### I-1: Enthalpy and entropy at intermediate compositions do not agree (E-01, E-02)

ΔS = ∫dH/T means ΔH/ΔS is a temperature inside the integration range. Fig. 9c,d give 330 K (n = 0) but 174, 239 and 244 K for n = 0.8, 1.0 and 1.1 (calculation). Every trace starts near 235 K, so at n = 0.8 ΔS can be at most 19.2/0.235 = 82 J K⁻¹ kg⁻¹, against 110 plotted. Re-integrating the Fig. 9a traces suggests 59–67, 94–96 and 101–103 (methods, Topic 1). The traces have no ordinate scale, so they do not show which value is off. If ΔH and ΔS were integrated over different peaks and ΔS is right, ΔH at n = 0.8 would be about 33 J g⁻¹ and the deep minimum at 40 % would disappear (hypothesis; falsified if Table S4 shows one set of limits reproducing both plotted numbers). Plotted ΔS is below both end members only at 40–55 % OA (109–115 against 122 for OA; 128 at 25 %), with no error bars. Resolve with stated integration limits and re-integration.

#### I-2: The configurational-entropy estimate uses one chain per formula unit (E-08)

R ln 3^10 / 0.5781 kg mol⁻¹ = 158 J K⁻¹ kg⁻¹, the quoted "160". (DDA)2CuCl4 has two chains, giving 316; (OA)2CuCl4 gives 235, not 118 (calculation; stoichiometry from the paper). The measured 204 and 112–122 are then about 65 % and 50 % of the limit. The statement that DDA needs additional degrees of freedom does not follow. The text's 112 J K⁻¹ kg⁻¹ for OA also differs from about 122 in Fig. 9d. The cited source of the formula was not readable.

#### I-3: The n = 0.8 sample shows a second low-angle maximum (A-02)

![Low-angle diffraction showing two maxima for the n = 0.8 sample](figures/fig2b.png)

*Look at the blue trace: maxima at 3.30° and 3.08°, the latter at the (DDA)2CuCl4 position. From Fig. 2b of Nonato et al., arXiv:2612.01911v1; cropped and enlarged.*

The likeliest reading is a second, DDA-rich phase (hypothesis; falsified if the higher (00l) orders and a repeat batch show a single phase). The paper does not mention it, and this is the sample at the reported enthalpy minimum. Resolve with a two-phase fit and a repeat synthesis.

#### I-4: "Single direct transition at intermediate compositions" holds only near equimolar (B-04)

The paper's own Sec. 2.2 and Fig. 4 give two transitions at n = 0.5 and 0.8. Only n = 1.0 and 1.1 (50 and 55 % OA) have one.

#### I-5: No resolved linewidth step in the equimolar compound (D-05)

![Linewidths of the equimolar compound against temperature](figures/fig8def.png)

*Compare the points around the dashed line at 283 K with the rise before it. From Fig. 8d–f of Nonato et al., arXiv:2612.01911v1; cropped.*

The chain-mode widths rise steeply from about 255 to 285 K and the 250 cm⁻¹ width levels off; no step separate from that rise is resolved. Some bands do vanish at the transition (Fig. 7b). The abstract's "distinct discontinuities" in linewidths are shown for the two end members only. Steps of 1–2 K near the transition would settle it.

#### I-6: The chain-length effect is shown between the end members only (D-06)

For the two bands plotted for both end members, the linewidth step is larger with DDA than with OA (about 8.5 against 3 cm⁻¹ at 250 cm⁻¹; 17 against 11 at 1296 cm⁻¹; read from Fig. 8). The equimolar compound, which also contains C12 chains, shows no resolved step, and the 250 cm⁻¹ position shifts more in OA. The text's "~21 against 7 cm⁻¹" compares different modes (1140 and 1062 cm⁻¹). The statement should be restricted to end-member linewidths.

#### I-7: The 250 cm⁻¹ band is unlikely to be a chain LAM (C-01)

The band is at 249–251 cm⁻¹ at low temperature with C8, mixed and C12 chains (Figs. 5a, 7d–f). A longitudinal chain mode scales roughly as 1/length (ν = sqrt(E/ρ)/2cL), so 250 cm⁻¹ for C8 implies about 170–190 cm⁻¹ for C12 (estimate; assumes an elastic-rod chain with similar E/ρ; end-mass effects change the factor but not the direction). A metal–halide assignment is a hypothesis; a Br analogue or DFT would test it. The Introduction's use of the LAMs to follow chain packing depends on this assignment, and Fig. 8 treats the same band as the inorganic mode. The Conclusions, which rest on C–C and C–H modes, are not affected.

#### I-8: The mechanism statements are not tested (E-09, E-10, F-03)

That mixing lowers LT order and so lowers ΔH, that packing and the hydrogen-bonded interface govern the energetics, and that the organic sublattice drives the transition, are not separated from alternatives. No packing observable is measured, the NH3+ data are in the missing SI, and Sec. 2.3 itself says inorganic distortion cannot be excluded. The defensible statement is that chain disorder is a large part of the transition.

## 4. Minor and cosmetic points

- A-01: composition evidence is only in the SI.
- B-01, B-02: indexing and isostructural transition need the SI; Sec. 2.2 (323 K) and Fig. 4 (328 K) disagree.
- C-02: the 178 cm⁻¹ decrease holds; Fig. 5b "202 cm⁻¹" ratios (2.1–3.5) do not match the Fig. 5a shoulder (0.2–0.5 of the 280 cm⁻¹ band), whose increase with OA depends on how it is measured.
- C-03: Fig. 5 names a (DDA)0.8(OA)1.2CuCl4 sample absent elsewhere; Fig. 9 plots n = 1.1 at 60 % instead of 55 %.
- D-02: NH3+ evidence is in the SI only.
- D-04: the equimolar widths rise steeply near the transition rather than at it; Sec. 2.5 already describes pre-transitional broadening.
- D-08: Cu–Cl and chain modes change together (Fig. 7a–c), which does not measure coupling; Fig. 8's "inorganic" band is the one labelled LAM.
- D-09: pre-transition broadening could also be a spread of transition temperatures.
- E-03: the literature value was not checked.
- E-04: first-order character is not shown for the broad features.
- F-04: the OA transition is at 266–272 K, below the stated 5 °C lower bound.
- F-05: no cycling data; mixed compositions keep 19–37 J g⁻¹.
- F-06, F-07: not verifiable here.
- Table 1 gives (DDA)2CuCl4 spacing 29.15 Å, Fig. 2c about 28.75 Å.
- "C–C bending" for the 1000–1200 cm⁻¹ bands is more usually C–C stretching; "thse", "linewidths linewidths", "Entalphy".

## 6. References

The temperature depressions attributed to Dalley et al. are confirmed from the abstract (F-08). The Soutzidou abstract confirms that LAM frequencies depend on chain length but cannot settle the assignment. Kingsford et al. (abstract) supports mixed-spacer tuning. The sources for the entropy formula and the 35.0 J g⁻¹ value could not be read. Of 74 references, 73 with a DOI match their records; one background reference (59) has a published correction. Reference 10 is printed with pages 4179–4191; the OpenAlex record gives 40179–40191.

## 7. Methods

DSC integration needs stated limits and a ΔH/ΔS check. Phase purity is in question at n = 0.8. Diffraction coverage is good; indexing is in the SI. Raman assignments and fit models need documentation. Temperature steps of 10 K cannot establish discontinuities. No data statement.

## 8. What would settle the open questions

1. Table S4 with integration limits, and re-integrated ΔH and ΔS with error bars.
2. ΔSc recomputed with two chains.
3. Two-phase analysis and repeat synthesis at n = 0.8, with NMR composition.
4. Raman in 1–2 K steps on n = 0.8 and 1.0.
5. A consistent assignment of the 250 cm⁻¹ band (Br analogue or DFT).
6. Posting of the supplementary information.

There are no Critical findings; items 1 to 3 resolve the most consequential Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: spacing −24 % | established |
| E-06: transition shift 60 K | established |
| E-05: hysteresis 3 K | established |
| B-04: single direct transition at intermediate compositions | established in part |
| E-01: ΔH, ΔS minimum near 40 % | established in part |
| D-05: Raman discontinuities | established in part |
| D-06: stronger in longer chains | established in part |
| D-07: anomalies as dynamic fingerprint | established |
| F-01: chain reorganization consistent | established |
| F-02: composition tunes properties | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | composition control | 2 | Cannot Evaluate | Minor | Medium |
| A-02 | single-phase triclinic compounds | 2 | Partially Supported | Major | Medium |
| A-03 | volume contraction | 1 | Supported | none | High |
| A-04 | interlayer distance −24 % | 1 | Supported | none | High |
| B-01 | DDA phase sequence | 2 | Cannot Evaluate | Minor | Medium |
| B-02 | isostructural transition | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | single transition at 50–55 % | 1 | Supported | none | High |
| B-04 | multistep becomes direct at intermediate compositions | 2 | Partially Supported | Major | High |
| B-05 | OA two transitions | 1 | Supported | none | High |
| B-06 | reversibility | 1 | Supported | none | Medium |
| B-07 | HT phase chain-melted, layers kept | 1 | Supported | none | Medium |
| C-01 | LAM assignment | 2 | Contradicted | Major | Medium |
| C-02 | opposite intensity trends | 2 | Partially Supported | Minor | Medium |
| C-03 | frequency variations | 1 | Supported | none | Medium |
| D-01 | loss of chain-mode definition | 1 | Supported | none | High |
| D-02 | NH3 redshift and broadening | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | DDA linewidth steps | 1 | Supported | none | High |
| D-04 | equimolar linewidth increase at transition | 2 | Partially Supported | Minor | Medium |
| D-05 | Raman discontinuities at transitions | 2 | Partially Supported | Major | High |
| D-06 | stronger in longer chains | 2 | Partially Supported | Major | Medium |
| D-07 | linewidth anomalies as fingerprint | 1 | Supported | none | Medium |
| D-08 | coupled organic–inorganic response | 2 | Partially Supported | Minor | Medium |
| D-09 | pre-transitional disorder in equimolar | 2 | Partially Supported | Minor | Medium |
| E-01 | ΔH and ΔS minimum near 40 % | 2 | Partially Supported | Major | Medium |
| E-02 | ΔH and ΔS from the DSC traces | 2 | Contradicted | Major | High |
| E-03 | OA enthalpy against literature | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | all transitions first order | 2 | Partially Supported | Minor | Medium |
| E-05 | equimolar hysteresis 3 K | 2 | Supported | none | Medium |
| E-06 | transition temperature shift 60 K | 1 | Supported | none | High |
| E-07 | broad entropy accumulation in mixed | 1 | Supported | none | Medium |
| E-08 | configurational entropy comparison | 2 | Contradicted | Major | High |
| E-09 | mechanism of the minimum | 2 | Unsupported | Major | Medium |
| E-10 | packing and H-bond interface govern energetics | 2 | Unsupported | Major | Medium |
| F-01 | consistent with chain reorganization | 1 | Supported | none | High |
| F-02 | composition as tuning parameter | 1 | Supported | none | High |
| F-03 | Raman identifies organic sublattice as driver | 2 | Partially Supported | Major | Medium |
| F-04 | operating window 5–65 °C | 1 | Contradicted | Minor | High |
| F-05 | practical route | 2 | Partially Supported | Minor | Medium |
| F-06 | contrast with monotonic trends | 2 | Cannot Evaluate | Minor | Medium |
| F-07 | no prior systematic Raman study | 2 | Cannot Evaluate | Minor | Low |
| F-08 | bromide mixing depressions | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Delgado-Ferreiro et al. 2025 | abstract | unverified |
| C-002 | Lu et al. 2013 | metadata | unverified |
| C-003 | Dalley et al. 2024 | abstract | confirmed |
| C-004 | Soutzidou et al. 1999 | abstract | confirmed |
| C-005 | Kingsford et al. 2023 | abstract | confirmed |
| C-006 | Correction to reference 59 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary methods, Figs. S1–S22 and Tables S1–S4 were not available.
- No full text of any cited source was read; publisher and most repository hosts refused or were blocked.
- Values from figures carry reading errors. Areas from Fig. 9a depend on baseline choice and the traces have no ordinate scale. Raman ratios from Fig. 5a depend on a Lorentzian fit model.
- The Cu Kα wavelength used for spacings from Fig. 2 is assumed.
- Fit and integration scripts were run in a scratch folder and are not part of this record.
