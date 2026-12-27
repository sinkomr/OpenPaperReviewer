# Review of "Interplay of spin-lattice and electronic coupling far above Neel ordering in 2D antiferromagnetic CrPS4 and its interface manifestation"

| | |
|---|---|
| Paper | arXiv:2609.11203, version v2 (15 Sep 2026), main text and appended supplementary information |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in bulk CrPS₄ (TN ≈ 38 K) a coupled spin–phonon–electronic state forms below T* ≈ 120 K, driven by short-range magnetic correlations through a distortion of the CrS₆ octahedra, and that this anomaly carries across an interface into the phonons of an adjacent In₂Se₃ layer. Several observations hold: the 1/χ departure from Curie–Weiss, Raman anomalies above TN (largest for the A3 mode), a resistance plateau, and the appearance of vibronic PL structure on cooling. The proposed mechanism and the interface result do not hold. The paper's own Fig. S5 contradicts the claimed CrS₆-only selectivity of the Raman anomalies. The PL change matches a known switch of emitting state that the paper cites but does not test. In the heterostructure, the overlap and isolated In₂Se₃ linewidths are the same below T* in the paper's own Fig. 8; the "anomaly" comes from fitting them differently. The single most important reason is that the anomalies, placed side by side, do not share one T*: they fall between ≈ 90 and ≈ 170 K, and the ordinary explanations for each are not tested.

**In plain language.** CrPS₄ is a layered magnet that orders at about −235 °C. The authors argue that, several tens of degrees above that, its magnetism already distorts the crystal and changes how it conducts and emits light, and that this even reaches into a neighbouring layer of another material. The measurements do show that magnetic correlations above the ordering temperature affect the crystal's vibrations. But the specific explanation is contradicted by the authors' own supplementary data, the light-emission change has a simpler known cause, and the effect on the neighbouring layer disappears once the two sets of measurements are compared directly.

## 2. What the paper establishes

- **Magnetism and sample.** TN ≈ 38 K (A-03), consistent with neutron work [C-009, C-011]. 1/χ bends away from a Curie–Weiss line below ≈ 110–130 K at both 100 Oe and 2 T (A-04). The crystal is c-oriented and atomically ordered in STEM (A-01 in part, A-02).
- **Raman.** 19 modes, no new modes from 4 to 300 K, hence no symmetry change (B-01, B-02; independent XRD agrees, C-001). Several phonons depart from a high-temperature anharmonic baseline above TN. The departures for B1 and B3 are softenings on cooling, which no anharmonic term produces, and the A3 mode shifts by ≈ 4 cm⁻¹, about eight times its scatter (B-03, strongest reading). A3 has by far the largest anomaly (B-10), in agreement with an independent study that finds the same line most sensitive to in-plane spin order [C-001]. The anomalies at TN agree with earlier reports (B-06). Laser heating at low temperature is small, as the TN feature falls at the right nominal temperature (B-11).
- **Transport and optics, as observations.** The resistance is semiconducting, through extrinsic states with ≈ 34 meV activation (C-01). It has a plateau at ≈ 115–150 K and is flat below ≈ 45 K on one sweep (C-02, strongest reading). The photocurrent falls by ≈ 2.4× between 150 and 70 K (C-03, strongest reading). Structured vibronic PL appears below ≈ 150 K (D-01) from the 2E → 4A2 transition (D-07).
- **Literature used correctly.** Short-range FM intrachain correlations persist to ≈ 100 K (E-04, C-004). In-plane FM exchange exceeds interlayer AFM exchange by an order of magnitude (E-05, C-011). The fluorescence/phosphorescence crossover lies near 100–150 K (E-03, C-003).
- **Heterostructure.** The isolated In₂Se₃ control follows the anharmonic model throughout (F-03), and a ≈ 0.3 cm⁻¹ room-temperature difference between regions is reproducible (F-01).
- **Done well.** The paper combines five probes on one material, includes the full supplementary figure set (all 19 Raman modes, raw I–V curves, stacked spectra), and includes an isolated-layer control in the heterostructure. Those are what make the checks in this review possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The CrS₆-versus-PS₄ selectivity is contradicted by the paper's own Fig. S5 (B-04, B-05, B-07, E-09)

The argument that the T* anomaly is a CrS₆ octahedral distortion rests on CrS₆ modes deviating at T* while PS₄ modes deviate only at TN (pp. 5–6, 14). This holds for the six modes chosen for Fig. 2. Fig. S5 applies the same analysis to nine more modes, and with the paper's own Table S1 assignments it shows the opposite pattern. PS₄ modes B5 and A4 (both "In-plane P-S symmetric motion") plateau 0.2–0.35 cm⁻¹ below their baselines from ≈ 100 K, as much as B4. CrS₆ modes A5 ("Cr-S octahedra breathing") and B7 follow their baselines to ≈ 40 K within ≈ 0.1 cm⁻¹ (B-04). The linewidths of the PS₄ modes that deviate are not shown (B-05). The paper's reply could be that its sentence names only A8 and A9 as PS₄ examples; but its inference (p. 5) and its restatement (p. 14: "only phonon modes involving CrS6 octahedral vibration showed strong changes at T*") are about the two classes of mode, and B5 and A4 belong to the PS₄ class by the paper's own Table S1. Outside work agrees that PS₄-type modes couple to the spins: the source of the assignments reports spin-phonon coupling of a P–S mode [C-005], and [29] finds a PS₄-type line whose field response follows χ to 150 K [C-001]. What survives is an isostructural lattice change, the magnetostrictive b-axis anomaly of [29] with a minimum at 140 K [C-001], not a located CrS₆ distortion (B-07, E-09). *Resolves it:* a table of Δω at a fixed temperature for all 19 modes, with uncertainties and assignments, and a structural measurement of Cr–S bond lengths between 80 and 160 K.

#### I-2: The PL change is not shown to be a strengthening of electron–phonon coupling (D-04, D-02, D-03, D-09)

The Huang–Rhys step in Fig. 5(f) lies between 140 and 170 K, not at ~120 K (D-03). It coincides with the change in spectral model. Above it the "S" values compare two broad Gaussians ≈ 86 meV apart, not a zero-phonon line and its 29 meV replica (D-02). Reference [31], which the paper cites, shows that the structured band is 2E phosphorescence, which appears below ≈ 150 K as emission switches from the 4T2 fluorescence (barrier ≈ 10 meV), and that the band's 0-0 energy moves by only 5 meV between 298 and 4 K, so the transitions are "hardly affected by … electron-lattice interaction" [C-003]. That ordinary explanation is not tested (D-04). The proposed mechanism needs the excited-state displacement ΔQ to grow ≈ 1.8×, with no structural change measured (D-09; Methods Topic 5). *Resolves it:* NIR and time-resolved PL from 80 to 180 K that separate the 2E and 4T2 bands, with S extracted from the 2E band alone.

#### I-3: No heterostructure-specific In₂Se₃ anomaly is shown, and the proximity mechanism is untested (F-05, F-06, F-07, F-04)

Compared point by point, the In₂Se₃ linewidths in the overlap and isolated regions coincide below ≈ 110 K: 104 cm⁻¹ mode 0.9–1.2 against 1.1–1.2 cm⁻¹ at 10–40 K; 90 cm⁻¹ mode 1.7–2.45 against 1.93–2.07 cm⁻¹ (Fig. 8). The "deviation from T*" appears only because the overlap fits start from lower Γ(0) than the isolated fits, which span the whole range (F-05). For two of three modes the overlap frequencies at 10 K equal the isolated ones; their low-temperature "deviation at TN" is no larger than the scatter about the fits at 70–90 K and comes from the fit (F-04, F-02). The CrPS₄ layer of the stack was not measured versus temperature, there is one stack and no control stack, and substrate strain and laser heating are not excluded (F-06). Order of magnitude: an interface-only effect on one or two of ≈ 100 In₂Se₃ layers would need a 5–40 cm⁻¹ shift at the interface to move the film average by 0.1–0.4 cm⁻¹ (F-07; Methods Topic 7). *Resolves it:* overlaid data from a second stack and a control stack (In₂Se₃ on a non-magnetic vdW layer), with the CrPS₄ layer's own Raman measured versus temperature, and thickness dependence.

### 3.2 Major

#### I-4: The Raman anomalies start near 90–100 K, and spin-phonon coupling is not separated from lattice effects (B-03, B-08)

In the paper's own Fig. S6, Δω ≈ 0 within the scatter at ≥ 120 K for every mode, and the Eq. 3 curves end at ≈ 100 K. In Fig. 2 the 100 and 120 K points lie on the baseline, or above it for B1 and B3. The onset is ≈ 90–100 K, not "below ~130 K" or "up to T* (~120 K)" (B-03). The 20 K grid above 100 K and the unstated fit range limit the precision. All residuals are attributed to spin-phonon coupling, but for CrPS₄ the shifts above TN are largely reproduced by the measured lattice parameters [C-001], and the standard decomposition separates the two [C-013] (B-08). The exception in [29] is the A3-type line, whose shift the lattice calculation does not reproduce [C-001]; this favours a spin origin for A3 (B-10) but does not separate the two terms for the other modes. *Resolves it:* 5 K steps through 80–150 K, a stated fit range with a baseline band, and a lattice-expansion correction or magneto-Raman above TN.

#### I-5: No single T* links the probes, so the coupled "state" and its mechanism are not established (E-10, E-11, E-12, A-05)

The characteristic temperatures spread over ≈ 90–170 K, beyond any reading uncertainty (Methods Topic 8): Raman ≈ 90–100 K, χ ≈ 110–130 K, R ≈ 115–150 K, photocurrent 150–200 K, S step 140–170 K, b-axis minimum 140 K [C-001]. The Curie–Weiss departure lies near 2θ_CW (θ_CW ≈ +63 K read from the inset; ≈ +80–100 K from measured exchanges [C-011]), where departures are generic [C-012], and short-range correlations decay gradually with no onset near 120 K [C-004] (A-05). The mechanism (correlations → local distortion → stronger electron–phonon coupling) therefore keeps only its first link (E-10). The "intercoupled state … identified" and the conclusion that it "macroscopically manifest[s]" in χ, R and PL are not shown (E-11, E-12). *Resolves it:* one table of onset temperatures with uncertainties from fine temperature steps, and a common control parameter (magnetic field above TN) that moves all anomalies together.

#### I-6: Transport and photoconductivity anomalies rest on single sparse sweeps (C-02, C-03)

The resistance plateau is at ≈ 115–150 K (T* line drawn at 133 K), and the rise below it is gradual, not "sudden". There is one cooling sweep, no geometry, no heating sweep, and the flat region below 45 K is untested against a parallel path (C-02). The photocurrent has no point between 100 and 150 K, a broad maximum at 150–200 K, and non-linear two-probe contacts, so no sudden drop at T* is resolved (C-03). *Resolves it:* heating and cooling R(T) on a second sample with stated geometry, and photocurrent every 5 K across 90–160 K with ohmic contacts.

#### I-7: The vibronic spacing does not identify the B4 mode (D-05, D-06)

The spacings read from Fig. 5 are ≈ 29 meV only for the first replicas at 120 K. They are ≈ 25–24 meV for later replicas and ≈ 33–35 meV at 40 K, each ± 3 meV (D-05). The ≈ 32 meV reported in [31] is closer to the 40 K value [C-003]. Within that range, A4, B4, B5 and A5 all qualify, so "confirming that … B4 … primarily mediates" is not supported (D-06). *Resolves it:* replica positions with uncertainties at low temperature, compared with all modes between 200 and 280 cm⁻¹.

#### I-8: Two XAS spectra cannot confirm a CrS₆ distortion (E-07)

Fig. S8 compares RT with an unmeasured "~100 K" spectrum, with no normalisation, noise estimate or multiplet modelling. The difference is not tied to T*, and thermal broadening is not excluded (E-06, E-07). *Resolves it:* spectra at several measured temperatures with a crystal-field multiplet fit.

## 4. Minor and cosmetic points

- Table 1's λ values cannot be reproduced from Eq. 3 with S = 3/2: five modes need φ > 1. The temperature replacing TN in φ, γ, units and uncertainties are missing (B-09; Methods Topic 3).
- The absolute χ scale implies μ_eff ≈ 0.94 μ_B per Cr against 3.87 μ_B for Cr³⁺, a factor ≈ 17 in normalisation. It does not affect the bend temperature (A-04; Methods Topic 4).
- Eq. 2 as written cannot produce the plotted width curves, so an unstated constant term was used. Several measured widths (0.56–0.8 cm⁻¹) are below the stated ≈ 1 cm⁻¹ resolution (B-05, B-12; Methods Topic 2).
- θ-2θ (00l) scans show orientation, not quality (A-01). At 2 T a maximum at TN remains, so the "cusp" is not suppressed (A-06).
- The interpretations of the transport features (C-04, C-05, C-06) are asserted without tests.
- XAS sample temperature not measured (E-06). [30] could not be checked for the slope change or the S enhancement (D-08, E-02). The b minimum is at 140 K in [29], not ~130 K (E-01). A3's motion is described differently in [29] (E-08).
- The RT In₂Se₃ shift does not establish coupling: it vanishes at 10 K for two modes (F-02). "Strongly manifested" overstates ≈ 0.1 cm⁻¹ departures (F-08).
- Novelty and significance statements outrun the results: the origin of the anomalies was already addressed in [29] and [31] (G-01, G-02, G-03, G-04).
- No PL methods paragraph; no laser power for the 532 nm measurements; no data availability statement.
- Cosmetic: "[ ]" with a stray 62 (p. 15); stray "[45,46]" (p. 5); "Budnaik"; "vibrionic"; the methods TEM paragraph names In₂Se₃; "S=3/2 for the unit cell" (S is per Cr³⁺); the Fig. S6 legend sign is reversed; Fig. 7 caption colours do not match the text; R(T) data end at ≈ 272 K although 300 K is stated; ref. [7]'s authors do not match its DOI record (first author Fang); ref. [60]'s title differs from its arXiv record.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Read in full (arXiv versions): [29] Fąs et al. (C-001), Supports in part. The b anomaly exists but has its minimum at 140 K and a magnetostrictive origin. The source also reports the A3-type line's strong spin sensitivity, a PS₄-type line's field response to 150 K, and that most shifts above TN are of structural origin. [31] Kim et al. (C-003), Supports in part. It confirms the 2E → 4A2 assignment and the crossover, but places it at 100–150 K, gives a ≈ 32 meV spacing assigned to a different mode, and offers an untested alternative for the PL change. [59] Baral et al. (C-004), Supports. [25] Calder et al. (C-011), Supports. Mugiraneza & Hallas (uncited; C-012), the Curie–Weiss benchmark. [60] Buccoliero et al. (C-015), background only.

Read as abstracts: [28] Pandey et al. (C-005), Supports in part; it reports spin coupling of a P–S mode. [24] Peng et al. (C-009), Supports. [45] Balkanski et al. (C-007), [49] Lockwood & Cottam (C-008), [48] Granado et al. (C-013), [50] Hung et al. (C-014): each the right source for its formula, applied by the paper partly outside its regime (above TN, without a lattice term). [57] Zhang (C-010), Supports in part.

Could not access for the cited point: [30] Budniak et al. (C-002); its abstract does not mention the slope change or S. [40] Nguyen et al. (C-006); the one-sentence abstract does not settle what it reports above TN.

Record only: the DOI record behind ref. [7] (C-016), whose first author is Fang, not the "X. Wang" printed in the paper.

## 7. Methods

- Anharmonic baseline (Topic 1): range, parameters and band unstated; 20 K grid above 100 K; no lattice-expansion term. Sound: the signs and sizes of the strongest anomalies do not depend on these.
- Linewidth model and resolution (Topic 2): the drawn fits are not Eq. 2 as written; some widths are below the stated resolution.
- Spin-phonon model (Topic 3): an order-parameter form used above TN; Table 1 not reproducible.
- Magnetisation (Topic 4): no fit range, θ_CW or μ_eff; the absolute scale is off by ≈ 17×.
- PL (Topic 5): no methods paragraph; S is defined inconsistently across temperature; the emitting-state crossover is not considered. Sound: the spectra agree qualitatively with [31].
- Transport (Topic 6): extrinsic conduction, single sweeps, no geometry. The reduction of the photocurrent data is internally consistent.
- Heterostructure (Topic 7): one stack, no control stack, CrPS₄ layer not measured; interface dilution argues against an interface-only effect.
- T* consistency (Topic 8): ≈ 90–170 K spread across probes.
- Replication and availability (Topic 9): single samples and sweeps, no data statement. The supplement is complete.

## 8. What would settle the open questions

1. **(Critical, I-1)** A table of Δω with uncertainties for all 19 Raman modes at one temperature (e.g. 60 K), grouped by assignment, and temperature-dependent Cr–S bond lengths (single-crystal refinement or PDF) from 80 to 160 K.
2. **(Critical, I-2)** NIR and time-resolved PL from 80 to 180 K separating the 2E and 4T2 channels, with a single fit model and S from the 2E band alone.
3. **(Critical, I-3)** A second CrPS₄/In₂Se₃ stack and a control stack on a non-magnetic vdW layer, with overlap and isolated data overlaid on one axis, the CrPS₄ layer's own Raman versus temperature, and stated laser power.
4. Raman, transport and PL with 5 K steps across 80–170 K, with onset temperatures and uncertainties tabulated (I-4, I-5, I-6).
5. Magneto-Raman (and magnetotransport) above TN, to test whether the anomalies follow the magnetic correlations (I-4, I-5).
6. Disclosure of fit ranges, functions and parameters (Eqs. 1–3), the sample mass and Curie–Weiss parameters, and the PL methods (Minor points; I-4).

Items 1–3 are the smallest set that would resolve the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: 1/χ departs from Curie–Weiss near 120 K | established |
| B-03: Raman departs from anharmonic behaviour below ~130 K | established in part (onset ≈ 90–100 K) |
| B-04: CrS₆ modes deviate at T*, PS₄ modes only at TN | contradicted |
| B-07: Isostructural CrS₆ distortion around T* | established in part (isostructural lattice change; CrS₆ locus not shown) |
| B-08: Spin-phonon coupling persisting up to T* | established in part (anomalies above TN; spin vs lattice not separated; to ≈ 100 K) |
| B-10: A3 has the largest coupling | established |
| C-02: Resistance anomalies at T* and TN | established in part (plateau ≈ 115–150 K, one sweep) |
| C-03: Photoconductivity drops suddenly around T* | established in part (smooth decrease below 150 K) |
| D-03: S rises suddenly at ~T* | established in part (step at 140–170 K in a ratio that is not S above it) |
| D-04: Stronger electron–phonon coupling around T* | not established |
| D-06: B4 mediates the vibronic progression | established in part (a mode in 215–270 cm⁻¹) |
| E-10: Correlations → local distortion → stronger electron–phonon coupling | established in part (first link only) |
| E-11: A correlation-driven intercoupled spin-phonon-electronic state | established in part (spin–lattice effects above TN) |
| F-04: In₂Se₃ frequencies deviate at TN in the heterostructure | established in part (within the scatter, from the fit) |
| F-05: In₂Se₃ linewidths deviate from T* only in the heterostructure | contradicted |
| F-06: Proximity effect of CrPS₄ magnetic anomalies | not established |
| F-07: Spin correlations modify the ferroelectric layer's lattice dynamics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD (00l) "confirming the high quality" | 1 | Partially Supported | Minor | High |
| A-02 | STEM shows ordered structure | 1 | Supported | — | High |
| A-03 | TN near 40 K | 1 | Supported | — | High |
| A-04 | 1/χ departs from Curie–Weiss near 120 K | 1 | Supported | — | Medium |
| A-05 | Departure indicates the setting in of short-range order at T* | 2 | Partially Supported | Major | Medium |
| A-06 | The TN cusp is suppressed at 2 T | 1 | Partially Supported | Minor | Medium |
| B-01 | 19 Raman modes observed | 1 | Supported | — | Medium |
| B-02 | No new peak, no structural transition | 1 | Supported | — | High |
| B-03 | Departure from anharmonic behaviour below ~130 K | 2 | Partially Supported | Major | Medium |
| B-04 | CrS₆ modes deviate at T*, PS₄ modes only at TN | 2 | Contradicted | Critical | High |
| B-05 | Linewidths: PS₄ modes deviate only near TN | 2 | Partially Supported | Major | Medium |
| B-06 | TN anomalies similar to earlier reports | 1 | Supported | — | Medium |
| B-07 | Isostructural distortion of CrS₆ octahedra around T* | 2 | Partially Supported | Major | Medium |
| B-08 | Raman reveals spin-phonon coupling up to T* (~120 K) | 2 | Partially Supported | Major | Medium |
| B-09 | Spin-phonon coupling constants in Table 1 | 2 | Contradicted | Minor | Medium |
| B-10 | A3 has the largest spin-phonon coupling | 1 | Supported | — | Medium |
| B-11 | Laser power kept low to avoid heating | 1 | Supported | — | Medium |
| B-12 | Spectral resolution ~1 cm⁻¹ | 1 | Unsupported | Minor | Medium |
| C-01 | Semiconducting resistance | 1 | Supported | — | High |
| C-02 | Resistance anomalies at T* and TN | 2 | Partially Supported | Major | Medium |
| C-03 | Photoconductivity drops suddenly around T* | 2 | Partially Supported | Major | Medium |
| C-04 | Octahedral distortion changes hopping and transport | 2 | Unsupported | Minor | Medium |
| C-05 | Reduced spin scattering makes R flat below TN | 2 | Unsupported | Minor | Medium |
| C-06 | Photoconductivity change from octahedral distortion | 2 | Unsupported | Minor | Medium |
| D-01 | Vibronic sub-peaks appear on cooling, enhanced below 150 K | 1 | Supported | — | High |
| D-02 | S extracted as I(0-1)/I(0-0) at each temperature | 1 | Partially Supported | Major | Medium |
| D-03 | S rises suddenly at ~T* | 2 | Partially Supported | Major | Medium |
| D-04 | Vibronic progression indicates stronger electron–phonon coupling around T* | 2 | Unsupported | Critical | Medium |
| D-05 | Average vibronic spacing 29 meV | 1 | Partially Supported | Major | Medium |
| D-06 | The B4 shear mode mediates the progression | 2 | Partially Supported | Major | Medium |
| D-07 | PL from 2E → 4A2 | 1 | Supported | — | High |
| D-08 | Absorption studies showed a similar enhancement of S | 1 | Cannot Evaluate | Minor | Low |
| D-09 | Octahedral modification increases ΔQ, coupling more vibrational states | 2 | Unsupported | Major | Medium |
| E-01 | b-lattice minimum near ~130 K [29] | 1 | Partially Supported | Minor | High |
| E-02 | Absorption-edge slope change at 120–140 K [30] | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Fluorescence dominates above 130 K [31] | 1 | Supported | — | Medium |
| E-04 | FM intrachain correlations persist far above TN [59] | 2 | Supported | — | High |
| E-05 | In-plane FM exchange stronger than interlayer AFM exchange | 1 | Supported | — | High |
| E-06 | XAS line shape changes at low temperature (~T*) | 1 | Partially Supported | Minor | Medium |
| E-07 | XAS confirms local CrS₆ distortion | 2 | Unsupported | Major | Medium |
| E-08 | A3 coupling largest because breathing modulates Cr–S bonds and in-plane exchange | 1 | Partially Supported | Minor | Medium |
| E-09 | Short-range correlations persist above TN and the CrS₆ distortion is strongly coupled to them | 2 | Partially Supported | Major | Medium |
| E-10 | Spin-phonon coupling above TN from correlation-induced distortion, which enhances electron–phonon interaction | 2 | Partially Supported | Major | Medium |
| E-11 | A short-range-correlation-driven coupled spin-phonon-electronic state is identified | 2 | Partially Supported | Major | Medium |
| E-12 | Structural modifications and short-range order manifest in magnetisation, transport and optics | 2 | Partially Supported | Major | Medium |
| F-01 | RT shift of In₂Se₃ modes between regions | 1 | Supported | — | Medium |
| F-02 | The shift establishes interlayer coupling | 2 | Unsupported | Minor | Medium |
| F-03 | Isolated In₂Se₃ shows no anomaly | 1 | Supported | — | High |
| F-04 | Overlap-region In₂Se₃ frequencies deviate at TN | 2 | Partially Supported | Major | Medium |
| F-05 | Overlap-region linewidths deviate from T*, isolated do not | 2 | Contradicted | Critical | Medium |
| F-06 | The In₂Se₃ anomalies are a proximity effect of CrPS₄ magnetic anomalies | 2 | Unsupported | Critical | Medium |
| F-07 | Spin correlations of the magnetic layer modify the ferroelectric layer's lattice dynamics | 3 | Unsupported | Critical | Medium |
| F-08 | Spin–phonon coupling strongly manifested in In₂Se₃ Raman shifts | 2 | Unsupported | Minor | Medium |
| G-01 | Origin of the 120–140 K anomaly unexplored | 1 | Partially Supported | Minor | Medium |
| G-02 | One of the unique studies of interfacial transfer of local distortion | 2 | Unsupported | Minor | Medium |
| G-03 | Opens new possibilities for correlated multifunctionalities | 1 | Unsupported | Minor | Medium |
| G-04 | A robust framework for coupled degrees of freedom | 1 | Unsupported | Minor | Medium |

Counts: 16 Supported, 22 Partially Supported, 14 Unsupported, 3 Contradicted, 2 Cannot Evaluate. Severities: 5 Critical, 18 Major, 18 Minor.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fąs et al., Adv. Opt. Mater. 13 (2025) [paper ref 29], arXiv:2407.17912 | full_text | confirmed |
| C-002 | Budniak et al., Small 16, 1905924 (2020) [ref 30] | abstract | unverified |
| C-003 | Kim et al., ACS Nano 16, 16385 (2022) [ref 31], arXiv:2206.04194 | full_text | confirmed |
| C-004 | Baral et al., arXiv:2605.16541 (2026) [ref 59] | full_text | confirmed |
| C-005 | Pandey et al., ACS AMI 18, 19797 (2026) [ref 28] | abstract | confirmed |
| C-006 | Nguyen et al., J. Mater. Chem. C 12, 12468 (2024) [ref 40] | abstract | unverified |
| C-007 | Balkanski, Wallis & Haro, PRB 28, 1928 (1983) [ref 45] | abstract | confirmed |
| C-008 | Lockwood & Cottam, J. Appl. Phys. 64, 5876 (1988) [ref 49] | abstract | confirmed |
| C-009 | Peng et al., Adv. Mater. 32, 2001200 (2020) [ref 24] | abstract | confirmed |
| C-010 | Zhang, J. Semicond. 40, 091102 (2019) [ref 57] | abstract | confirmed |
| C-011 | Calder et al., PRB 102, 024408 (2020) [ref 25], arXiv:2006.12539 | full_text | confirmed |
| C-012 | Mugiraneza & Hallas, Commun. Phys. 5, 95 (2022), arXiv:2205.07107 (not cited by the paper) | full_text | confirmed |
| C-013 | Granado et al., PRB 60, 11879 (1999) [ref 48] | abstract | confirmed |
| C-014 | Hung et al., J. Nanosci. Nanotechnol. 10 (2010) [ref 50] | abstract | confirmed |
| C-015 | Buccoliero et al., arXiv:2602.16083 (2026) [ref 60] | full_text | confirmed |
| C-016 | Fang et al., Science Bulletin 60, 156 (2015), doi:10.1007/s11434-014-0628-4 (the record behind ref 7) | metadata | unverified |

Statuses as checked in Phase 7 (`citations.json`). C-016 is used only for the cosmetic point that ref. [7]'s printed authors do not match its DOI record; the record itself was looked up, but no abstract or full text was opened.

## Appendix C: Limits of this review

- [30] Budniak et al. and [40] Nguyen et al. could be read only as abstracts that do not settle the points the paper cites them for; D-08 and E-02 are Cannot Evaluate. [28], [24], [45], [48], [49], [50], [57] were read as abstracts only, so their detailed content (for example the mode-by-mode assignments of [28]) was not checked.
- [29], [31] and [25] were read in their arXiv versions; differences from the published versions, if any, are unknown.
- The paper's other references, including [43] for the mode comparison and [35] for prior interfacial work, were not opened.
- All values read from figures carry the reading uncertainties stated in the blocks (typically ± 0.05–0.1 cm⁻¹ for Raman, ± 1–2 nm for PL peak centres, ± 10 K for temperatures). No raw data were available.
- The mean-field θ_CW estimate assumes coordination numbers that were not verified.
- The supplementary information was complete; nothing was missing.
