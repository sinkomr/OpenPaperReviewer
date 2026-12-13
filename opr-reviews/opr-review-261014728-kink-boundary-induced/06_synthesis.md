# Review of "Kink boundary-induced polarity revealed by nonreciprocal charge transport in FeTe0.7Se0.3 superconductor"

| | |
|---|---|
| Paper | arXiv:2610.14728, v1 (10 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that FeTe0.7Se0.3 nanosheets grown by chemical vapour deposition can contain a tall ridge ("kink boundary") with asymmetric flanks, and that devices containing it show a second-harmonic resistance R2ω that is odd in magnetic field, couples to the out-of-plane field, and peaks just below Tc, while a flat nanosheet shows none. The authors attribute this to an in-plane polarity produced by a strain gradient across the kink, and to a combination of vortex ratchet and paraconductivity mechanisms. The observations hold for the devices shown (F-03): the kink-vs-flat contrast is real in the data, the flat device is dissipative, and the Bz selection rule is seen on two kink devices. What does not hold is the attribution to strain: no strain is measured, the curvature (R ≈ 90 nm) is too tight to be elastic, and the Bz coupling is equally expected from geometric, surface-oxide or thermal (vortex-Nernst) asymmetries that the paper does not test (A-05, D-06, F-01, F-02). The paraconductivity contribution is not demonstrated (E-07, E-08), some γ values cannot be reproduced from Eq. (1) (E-04), and the claim of a "general route" rests on one material (F-05). The single most important reason: the paper never measures the strain that gives the paper its title.

**In plain language.** The authors made thin crystals of an iron-based superconductor that sometimes grow with a raised fold. Devices containing the fold conduct slightly differently in the two current directions when a magnetic field is applied, a diode-like effect that a flat crystal does not show. They propose that the fold's lopsided bending strains the crystal and makes it "polar". The diode-like effect is convincingly seen, but the strain was never measured and other ordinary explanations, such as the fold's lopsided shape or uneven heating, could produce the same signal.

## 2. What the paper establishes

- **A nonreciprocal signal tied to the kink, in the devices shown.** Kink devices show B-odd R2ω in both current configurations (C-02, Fig. 2d–e); a flat nanosheet that is itself dissipative (Rω up to 0.38 RN) shows R2ω within noise (C-02, Fig. 2f; Fig. 1f), so the signal is not simply a function of the linear resistance in this comparison and is not distortion in the source or amplifiers. The authors' earlier work independently found no R2ω in flat FeTe0.7Se0.3 nanosheets [C-004] (F-03).
- **A clean out-of-plane-field selection rule.** On two devices, R2ω vanishes for in-plane field, tracks the sign of Bz, is two-fold in polar angle, and shows no systematic azimuthal dependence; normalised γ also vanishes in plane (D-01 to D-04). This is the expected selection rule for an in-plane symmetry-breaking vector [C-001].
- **Location in the transition.** R2ω is confined to the resistive part of the superconducting transition, peaking near 12 K and vanishing above Tc (E-01), consistent with a vortex-related origin (E-05).
- **Sample characterisation.** Superconducting nanosheets with Tc = 12.5 K by a stated criterion (B-01), crystalline continuity across the ridge (A-02), and clearly asymmetric ridge flanks (A-03, Fig. 3a radii 550 and 90 nm). The growth recipe is given in enough detail to attempt a repeat.
- **Routine background.** Centrosymmetric P4/nmm and the Onsager argument (B-04); superconducting enhancement of nonreciprocity (B-05) [C-001, C-002].

## 3. Main problems

### 3.1 Critical

**Generality from one material (F-05).** The abstract's closing claim that kink boundary-induced symmetry breaking is "a general route to engineer nonreciprocal charge transport in centrosymmetric systems" rests on one material, one growth recipe, two labelled kink devices and one flat device (Experimental details; Figs. 1–4), with the mechanism in that material not established (below). This is a tier-3 claim with no evidence beyond the single system. Resolved by: the same effect, with a measured strain origin, in at least one other centrosymmetric material.

### 3.2 Major

**The strain gradient is inferred, not measured (A-05, F-01, F-02, F-04).** The only evidence for strain is the kink's geometry (Fig. 1b, Fig. 3a). The elastic bending strain t/2R for a sheet tens of nanometres thick at R = 90 nm is of order 10–30 %, far beyond elastic limits, so the curvature must be largely accommodated by interlayer slip or kink bands; the real strain field cannot be read from the shape. The cited strain-gradient precedent measured its gradient by X-ray mapping and STEM [C-005]. Resolved by: Raman or nano-beam/4D-STEM strain maps across the measured kink, and γ on kinks of different measured strain asymmetry.

**Bz coupling does not single out strain-induced polarity (D-06, C-07, F-02).** In a thin film, any vortex-borne second harmonic couples to Bz, because Bz creates the vortices. Ordinary alternatives that give a kink-only, B-odd, Bz-coupled R2ω, none excluded by measurement: unequal vortex barriers or current crowding at the two flanks (edge asymmetry alone produces Bz-driven nonreciprocity in centrosymmetric Nb and V films [C-006]); a surface-oxide gradient, which the authors' own earlier work found on these nanosheets and blamed for nonreciprocity in stepped FTS junctions [C-004], and which on a curved sheet has an in-plane component that differs between flanks; and a thermal artefact, in which Joule heating across a partly suspended ridge (Fig. 3a) gives a temperature gradient ∝ I² and a B-odd vortex-Nernst voltage at 2ω (Topic 1). No frequency dependence, lock-in phase, contact permutation or heating check is reported (P-29, P-48). Resolved by: in-phase/quadrature and frequency dependence of V2ω, contact permutation, and devices of varied, measured kink asymmetry.

**Current-direction dependence does not match the invoked symmetry form (C-09).** For ΔR ∝ (P × B)·I [C-001] with P across a straight ridge and B along z, only current along the ridge should respond. The paper's largest signal is for current across the ridge (Figs. 1g, 2d), and γ is "comparable" in both directions (C-05); the direction of P is never stated, and C-08's "multiple tensor components" is untested. Resolved by: R2ω versus current angle to the ridge on one device.

**The paraconductivity contribution is not demonstrated (E-07, E-08).** Eq. (2) has one free amplitude and goes to zero as R → RN, so agreement in the tail above 12.4 K is nearly automatic; γs is described as γ at 12 K but the fitted value (~48) differs from the data there (~80); no window, residuals or uncertainty. The γ maximum lies in the region the paper labels "vortex motion", and R2ω is near zero above Tc, where the cited works place fluctuation enhancement [C-002, C-003]. The narrower statement that stands is a vortex-related response just below Tc. Resolved by: γ(T) at several fields with a paraconductivity model fitted above Tc and the window varied.

**Overall replication and the kink-vs-flat comparison (C-07).** The comparison rests on one flat device of unstated provenance and thickness; more devices are said to be in Supplemental Material that is a placeholder. Resolved by: a device table with thickness, kink geometry and γ for all kink and flat devices.

**Tuning through the kink is claimed but not shown (F-06).** The nonreciprocity varies with field, current and temperature, as in any nonreciprocal superconductor, but no variation of kink geometry or strain is reported, and kink formation is not shown to be controllable (A-01).

## 4. Minor and cosmetic points

- Fig. 1(g) and Fig. 4(c), both D1 at 10 K and ~50 µA, disagree by ~10× in R2ω at +4 T and in sign; the ±4 T data in Fig. 1(g) are unequal though the Methods say R2ω was antisymmetrized (C-01).
- γ versus current in Fig. 4(d) is inconsistent with Eq. (1) applied to the plotted R2ω, Rω, B and I: R2ω/I falls threefold while plotted γ falls by 23 %; a direct recomputation gives ~120 rather than ~20 T⁻¹A⁻¹ (E-04). R0 and the rms/amplitude convention are never stated; the authors' earlier work uses a 1/√2 prefactor [C-004].
- "Approximately two orders of magnitude" for the flat device is closer to 1–1.5 orders, with flat values at the noise level (C-06).
- "γ exhibits a similar monotonic increase" — R2ω saturates within ~15°, γ rises gradually to 90° (D-05).
- "R2ω scales approximately linearly" below 100 µA: it rises 1.6× for a doubling of current; "eventually decreases" rests on one point (E-03).
- The BKT assignment rests only on the α = 3 crossing in a 60 nm flake with switching V–I curves (B-03); "quasi-two-dimensional superconductor" is geometric only (A-04).
- "Suppressed vortex motion" at the kink is not separated from device-to-device differences; the two D1 configurations themselves differ by 2.5× in Rω (C-04).
- The γ enhancement is attributed to fluctuations although it peaks in the vortex tail (E-02); the shoulder in γ (E-06) is suggestive only.
- The kink formation mechanism ("stress relaxation during growth") is asserted (A-01).
- Fig. 3(b, c) are from device D2; the text does not say so.
- Citation form: [9] has the article number of [8] (should be e1602390); [26] and [37] give page "1" (should be 3597 and 866); [34] venue printed as "Science (1979)"; [36] is a "[URL]" placeholder; affiliation 3 is assigned to no author. [15] concerns optical magneto-chiral dichroism and is cited with [16] for a transport expression.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [9] Wakatsuki et al. 2017 (abstract only): supports the superconducting enhancement of nonreciprocity; article number misprinted. [C-002]
- [39] Itahashi et al. 2020 (abstract only): supports in part; the two-regime picture (paraconductivity crossing to vortex origin) is in the abstract, but the Eq. (2) form and the angular data could not be checked. [C-003]
- [33] Li et al. 2024 (full text, arXiv version): supports its use as the CVD platform; it also documents a surface-oxide gradient and a Bz-maximal response in stepped FTS junctions, a non-strain mechanism the paper does not discuss, and finds no R2ω in flat nanosheets. [C-004]
- [13] Yang et al. 2025 (full text, arXiv version): supports in part; strain-gradient nonreciprocity in a different system, with the gradient measured directly. [C-005]
- Not cited by the paper: Hou et al. 2023 (full text, arXiv version) shows Bz-driven nonreciprocity from edge asymmetry in centrosymmetric films. [C-006]
- Record checks: all 44 numbered references were matched; no notices. [11], [40], [8], [41] and [42] were not opened; they are listed as unverified in Appendix B and no verdict rests on them.

## 7. Methods

- Second-harmonic measurement (Topic 1): the flat-device null is a real strength and rules out instrument distortion; lock-in phase, frequency dependence, contacts and heating are not reported, which leaves the thermal alternative open.
- γ extraction (Topic 2): normalisation unstated and not reproducible from Fig. 4; qualitative conclusions survive in the raw R2ω.
- Samples and replication (Topic 3): two kink devices, one flat device in the main text; internal disagreement between D1 data sets.
- Structure and strain (Topic 4): geometry well documented; strain not measured.
- Symmetry analysis (Topic 5): field-direction data thorough; current-direction dependence not reconciled.
- Mechanism near Tc (Topic 6): response confined to the resistive transition (sound); decomposition into mechanisms not tested.
- Availability (Topic 7): no public data; Supplemental Material missing.

## 8. What would settle the open questions

1. A spatially resolved strain map (Raman or nano-beam/4D-STEM) across the kink of a measured device, and γ measured on several kinks of different, measured strain asymmetry. (Together with item 6, the smallest set addressing the Critical finding's mechanistic basis.)
2. In-phase and quadrature R2ω versus frequency, and with current and voltage contacts interchanged, on kink and flat devices, to exclude thermal (Nernst) and contact artefacts.
3. R2ω versus the angle between current and ridge under Bz on one device, with P's direction stated.
4. A device table (kink/flat, thickness, ridge geometry, γ at fixed reduced temperature and field), and the Supplemental Material.
5. The exact γ formula, R0 and current convention, with one worked example per figure; explanation of Fig. 1(g) vs Fig. 4(c).
6. The same effect, with a measured strain origin, in a second centrosymmetric material (needed for the generality claim, F-05).
7. γ(T) at several fields with a paraconductivity model fitted above Tc and the fit window varied; a Halperin–Nelson R(T) fit for the BKT assignment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: nonreciprocal transport in centrosymmetric FTS through kink-induced strain engineering | established in part |
| F-02: asymmetric kink produces a nonuniform strain field and in-plane polarity | established in part |
| F-03: pronounced nonreciprocity under out-of-plane field, current/temperature dependent, absent in flat sheets | established |
| C-07: response tied to inversion breaking at the kink, not to linear resistance | established in part |
| D-06: couples to Bz, supporting a strain-generated in-plane polarity | established in part |
| E-08: combined vortex dynamics and paraconductivity | established in part |
| F-04: strain-induced polarity plays a key role | established in part |
| F-05: a general route for centrosymmetric systems | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVD growth; kink from stress relaxation | 1 | Partially Supported | Minor | Medium |
| A-02 | TEM continuity across boundary | 1 | Supported | none | Medium |
| A-03 | AFM 60 nm, 1664 nm, asymmetric slopes | 1 | Supported | none | Medium |
| A-04 | Curved quasi-2D superconductor | 2 | Partially Supported | Minor | Medium |
| A-05 | Nonuniform strain governed by curvature | 2 | Partially Supported | Major | Medium |
| B-01 | Tc = 12.5 K midpoint | 1 | Supported | none | High |
| B-02 | α = 3 at 11.9 K | 1 | Supported | none | Medium |
| B-03 | BKT-like phase ordering | 2 | Unsupported | Minor | Medium |
| B-04 | P4/nmm centrosymmetric; Onsager | 1 | Supported | none | High |
| B-05 | Enhancement in superconductors | 1 | Supported | none | High |
| C-01 | Linear R2ω(I), sign reversal (Fig. 1g) | 2 | Partially Supported | Minor | Medium |
| C-02 | Antisymmetric R2ω in kink; none in flat | 2 | Supported | none | Medium |
| C-03 | Rω at 7 T: 18 %, 7 %, 38 % | 1 | Supported | none | High |
| C-04 | Kink suppresses vortex motion | 2 | Unsupported | Minor | Medium |
| C-05 | Comparable γ across/along | 2 | Supported | none | Medium |
| C-06 | Flat γ two orders smaller | 2 | Partially Supported | Minor | Medium |
| C-07 | Tied to inversion breaking at kink | 2 | Partially Supported | Major | Medium |
| C-08 | Multiple tensor components | 2 | Unsupported | Minor | Medium |
| C-09 | ΔR ∝ (P × B)·I from polarity | 2 | Partially Supported | Major | Medium |
| D-01 | R2ω vanishes in plane, tracks Bz sign | 2 | Supported | none | High |
| D-02 | No systematic azimuthal dependence | 1 | Supported | none | Medium |
| D-03 | Not just absence of dissipation | 2 | Supported | none | Medium |
| D-04 | Two-fold polar anisotropy | 1 | Supported | none | High |
| D-05 | R2ω saturates; γ similar | 1 | Partially Supported | Minor | High |
| D-06 | Bz coupling supports strain polarity | 2 | Partially Supported | Major | Medium |
| E-01 | R2ω peaks ~12 K, vanishes above Tc | 1 | Supported | none | High |
| E-02 | γ enhancement reflects fluctuations | 2 | Unsupported | Minor | Medium |
| E-03 | R2ω linear then saturating | 1 | Partially Supported | Minor | Medium |
| E-04 | γ versus current (Fig. 4d) | 1 | Contradicted | Minor | Medium |
| E-05 | Vortex ratchet contribution | 2 | Partially Supported | Minor | Medium |
| E-06 | Kinked feature: paraconductivity | 2 | Partially Supported | Minor | Medium |
| E-07 | Eq. (2) fit separates mechanisms | 2 | Unsupported | Major | Medium |
| E-08 | Combined vortex + paraconductivity | 2 | Partially Supported | Major | Medium |
| F-01 | Nonreciprocity via kink strain engineering | 2 | Partially Supported | Major | Medium |
| F-02 | Kink → strain field → in-plane polarity | 2 | Partially Supported | Major | Medium |
| F-03 | Pronounced, OOP, I/T dependent, not in flat | 2 | Supported | none | Medium |
| F-04 | Strain polarity plays key role | 2 | Partially Supported | Major | Medium |
| F-05 | General route for centrosymmetric systems | 3 | Unsupported | Critical | High |
| F-06 | Effective route to induce and tune | 2 | Partially Supported | Major | Medium |

Totals: 15 Supported, 17 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tokura & Nagaosa, Nat. Commun. 9, 3740 (2018) | full_text | confirmed |
| C-002 | Wakatsuki et al., Sci. Adv. 3, e1602390 (2017) | abstract | confirmed |
| C-003 | Itahashi et al., Sci. Adv. 6, eaay9120 (2020) | abstract | confirmed |
| C-004 | Li et al., ACS Nano 18, 31076 (2024) (arXiv:2410.12624) | full_text | confirmed |
| C-005 | Yang et al., Appl. Phys. Rev. 12, 031411 (2025) (arXiv:2509.00942) | full_text | confirmed |
| C-006 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023) (arXiv:2205.09276) | full_text | confirmed |
| C-007 | Zhang et al., Nat. Commun. 11, 5634 (2020) (paper's [11]) | metadata | unverified |
| C-008 | Yasuda et al., Nat. Commun. 10, 2734 (2019) (paper's [40]) | metadata | unverified |
| C-009 | Hoshino et al., Phys. Rev. B 98, 054510 (2018) (paper's [8]) | metadata | unverified |
| C-010 | Itahashi et al., Phys. Rev. Res. 2, 023127 (2020) (paper's [41]) | metadata | unverified |
| C-011 | de Souza Silva et al., Nature 440, 651 (2006) (paper's [42]) | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material [36] was not available (placeholder; no ancillary files on arXiv). Claims C-02, C-07, C-08, F-01 and F-03 mention it; none was judged Cannot Evaluate because the main-text evidence was sufficient to judge them as written.
- The full texts of [9] and [39] (Science Advances) could not be reached (publisher HTTP 403; repository host not reachable); only abstracts were read. The Eq. (2) form and the prefactor of Eq. (1) were therefore not checked against their sources.
- [33], [13] and the uncited Hou et al. were read as arXiv versions, not the published versions.
- Paper references [8], [11], [40], [41], [42] were not opened; no verdict rests on them.
- Values read from figures (Figs. 1–4) are approximate; no raw data are available.
- The whole review ran in a single agent; no human checked it.
