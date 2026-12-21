# Review of "Self-Trapping Enabled Highly Bright Momentum-Indirect Interlayer Excitons"

| | |
|---|---|
| Paper | arXiv:2609.06927v1 (submitted 7 September 2026) |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material was not available: none is attached to the arXiv record and none was supplied. The paper's method for the quantum yield (Supplementary Note 2), its model for the comparison with TMD bilayers (Note 3) and the details of its self-trapping calculation (Note 4) are all there. Thirteen of the 50 claims could therefore not be evaluated, including three of the eight headline claims.

## 1. Summary

The paper reports that the interlayer exciton (IX) of heterostructures made from a monolayer transition metal dichalcogenide on a two-dimensional lead-iodide perovskite, chiefly MoSe2 on (PEA)2PbI4, emits very efficiently at 77 K: a photoluminescence quantum yield of 35.2 % averaged over 34 devices, more than 50 times that of monolayer MoSe2 and two orders of magnitude above the interlayer exciton of WSe2/MoSe2. It attributes this to self-trapping of the exciton by the soft perovskite lattice, supported by a Huang–Rhys factor of about 18 from both a linewidth fit and a calculation, and says the effect is universal across such heterostructures. What holds: the low-energy band is an interlayer emission, it is reproducibly bright in all 34 devices (12–15 times the detected counts of the MoSe2 exciton at equal incident power, about 30 times those of the WSe2/MoSe2 interlayer band), it is long-lived, and its width shows strong coupling to low-energy vibrations. What cannot be checked: every absolute yield and the factor of 300 against WSe2/MoSe2, because the conversions that produce them are only in the missing supplementary notes, and the correction between the two optical stacks can plausibly be several-fold in either direction. What is not established: that the emission comes from intrinsic self-trapping and that self-trapping causes the brightness. The single most important reason is that no measurement in the main text separates self-trapping from emission through in-gap or interface states, and the theory and experiment agree in the number S while differing twofold in the relaxation energy that S stands for.

**In plain language.** The authors stack two atomically thin crystals and find that light emitted from the junction between them is far brighter than from comparable junctions studied before. The spectra they show do support "much brighter". The exact efficiency they quote, about 35 %, depends on calibration steps described in a supplement that was not published with the preprint, so it could not be checked. Their explanation for the brightness, that the excitation digs itself into the soft crystal and so emits more easily, fits some of the data but has not been tested against simpler explanations such as emission from imperfections.

## 2. What the paper establishes

- **A bright, broad interlayer band.** MoSe2 on (PEA)2PbI4 shows a band at 1.43–1.47 eV, about 0.2 eV below the MoSe2 exciton, 120–150 meV wide (A-02, C-01). Its assignment to a state involving both layers is supported by several things the paper shows: it appears only where the layers overlap, the MoSe2 exciton is quenched there, the decay is tens of nanoseconds, and across seven material combinations the band energy follows both the TMD and the perovskite (A-03, B-01, A-09).
- **Reproducibility.** All 34 MoSe2/PEA devices emit, and every device is plotted. The markers of Fig. 2f reproduce the quoted statistics exactly: mean 35.2 %, 13 devices above 40 %, a maximum of 65.4 %, and a spread on a log scale half that of the 15 monolayer flakes (C-10). The exclusion of 18 non-emitting WSe2/MoSe2 devices from their mean is stated openly (C-09).
- **Brightness in directly measured terms.** At equal incident power the IX band gives 12–15 times the integrated counts of the MoSe2 exciton lines (C-01, Fig. 2a) and about 30 times those of the WSe2/MoSe2 interlayer band in the same device (D-02, Fig. 2d). The raw spectra are shown beside the derived yields, which is what made these checks possible.
- **A blueshift with power** of about 83 meV over 2.3 decades, with the band staying broad (A-06).
- **Strong coupling to vibrations.** The width grows from about 139 meV at 80 K to 195 meV at 180 K; in a one-mode model this corresponds to S·ħω ≈ 200 meV, robust to whether an inhomogeneous width is included. The WSe2/MoSe2 band broadens far less (E-06, and the part of E-05 that stands).
- **Faster loss of the MoSe2 exciton signal in the heterostructure** in transient absorption, 0.33 ps against 0.61 ps, consistent with transfer out of MoSe2 (B-04).
- **Background statements** on interlayer excitons are supported by the cited work at abstract level (G-01, G-02, G-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The absolute quantum yields cannot be checked, and the stack correction they depend on is large (C-03, C-05, C-06, C-07, F-02)

The headline numbers (35.2 % on average, more than 50 times the monolayer, a best device above 60 %, and 10.3–43.4 % in six further combinations) all come from a counts-to-yield conversion described only in Supplementary Note 2, which is not public with this version. The main text gives no absorbed fraction, no value for the collection efficiency (the author-contribution statement says only that it was measured), and no spectral response or uncertainty.

The paper's own figures show how much rests on that conversion. In detected counts the IX band exceeds the MoSe2 exciton 12–15-fold at 4.47 μW (Fig. 2a), while the reported yields differ 36-fold at the same power (Fig. 2c); for WSe2/PEA against monolayer WSe2 the figures are about 15-fold (11 to 20, depending on how much of the monolayer spectrum is integrated) and 87-fold (Fig. 4). A factor of about 2.3 to 8 of the reported advantage is therefore correction, not measurement. The correction is physically large: the emitting MoSe2 sits on a ~65 nm perovskite flake on 300 nm SiO2/Si, and the reference MoSe2 directly on the oxide. Substrate interference can change the PL of a monolayer about 30-fold [C-015]. This review's own normal-incidence estimate, using an ordinary index of about 2.05 for (PEA)2PbI4 at 633 nm [C-016], gives a pump intensity at the MoSe2 of about 0.17 of the bare-oxide value for a 65 nm flake, and anywhere between 1.08 and 0.06 for flakes of 20–80 nm. That estimate gives the scale only, and the error it points to could go either way: if the weak pump field on the flake was not corrected for, the true yields would be higher than reported, not lower. Flake thickness is given for one device of 34.

Two conditions are also missing from the abstract. The yield falls with power, from 37.7 % at 0.63 μW to 8.1 % at 139 μW (Fig. 2c), and all measurements are at 77 K. "Over 50 times" holds for the device means at ~1 μW (ratio 59) and falls to 15 at 139 μW. The abstract's "highest value exceeding 60%" is one device. For Fig. 4, monolayer WS2 emission is plotted at 2.04–2.08 eV, above the photon energy of the stated 633 nm laser (1.959 eV), so the WS2 samples were excited differently and their absorbed power was obtained in a way the paper does not describe.

What would resolve it: Supplementary Note 2 with, for each device, flake thickness, the absorbed fraction at the pump wavelength (measured or modelled with stated indices), collection efficiency, spectral response and a combined uncertainty; the excitation used for Fig. 4; and the temperature and power stated with the yield.

#### I-2: "Two orders of magnitude" above momentum-direct interlayer excitons rests on an unseen model and on a weak reference (D-04, D-05)

Directly shown, the MoSe2/PEA band is about 30 times brighter in counts than the WSe2/MoSe2 interlayer band in the one device plotted (Fig. 2d), and the ratio of mean reported yields is 72 (Fig. 2f), taken against the nine WSe2/MoSe2 devices that emit. The factor of 250–290 in Fig. 2e, and 160 in a second device, comes from a model of absorption and competing charge transfer in Supplementary Note 3; it multiplies the measured ratio by about 8 and cannot be checked.

The reference is the authors' own WSe2/MoSe2: dry-transferred, with no encapsulation, annealing or twist angle reported; 18 of 27 devices show no interlayer emission, and in the device shown the intralayer lines are as strong as the interlayer band (D-03). The paper's introduction says such bilayers need exactly those steps to emit well. The claim is worded as a statement about "radiative recombination efficiency" and about momentum-direct interlayer excitons in general, but no radiative rate is measured for either exciton. The numbers available point the other way for the rate: the yield and decay of the MoSe2/PEA band imply a radiative lifetime of 12–120 ns, while the paper's reference [25] reports an intrinsic radiative lifetime of 0.40 ns for the direct interlayer exciton of WSe2/MoSe2 [C-020]. The abstract of that reference also describes the photoluminescence mechanism of WSe2/MoSe2 as momentum-indirect (D-01). The narrower statement that stands is that the band is 30 to 70 times brighter than the interlayer band of the emitting WSe2/MoSe2 devices made in this study, which is a difference in yield.

What would resolve it: Supplementary Note 3; lifetimes of both bands at matched power; a reference heterobilayer with measured twist angle and hBN encapsulation.

#### I-3: Self-trapping, and its role in the brightness, are not established (E-02, E-05, E-10)

The evidence offered is a broad band, a linewidth fit giving S = 18.1 ± 2.6, and a calculation giving S = 18.3 and a localized excited state. Each has a gap.

- No test separates self-trapping from ordinary alternatives. Defect-related emission is excluded only by a map at ~1.2 μm resolution (A-05). The intensity is sublinear in power (about P^0.71) and the blueshift is close to logarithmic in power, with 59 % of it below 12.5 μW (A-07, C-04); the paper reads these as annihilation and dipolar repulsion without testing them, and both are also what a finite set of in-gap or interface states gives. For (PEA)2PbI4 itself, a broad sub-gap band once attributed to self-trapping was shown to be extrinsic by below-gap excitation [C-001]; no comparable test is made here.
- Theory and experiment agree in S and nowhere else. In the paper's own linewidth equation the fit corresponds to S·ħω = 205 meV with ħω = 11.3 meV. The calculation's S = 18.3 goes with a deformation energy of 401 meV, which on the standard definition S = ΔE/ħΩ [C-004] means an effective phonon of 21.9 meV; put into the paper's equation these give a width of 231 meV at 80 K against 139 meV measured.
- The fitted S is weakly constrained. The data start at 80 K, the model has no inhomogeneous term, and a fit with a fixed 66 meV inhomogeneous width describes the same points with S undetermined. "Exceeding 18" is inside the fit's own uncertainty. The linewidths at 80 K in Fig. 3e do not match those of the same device at 77 K in Fig. 2d (139 against 120 meV), and the power of the temperature series is not stated.
- The calculation does not show what the text describes. In Fig. 3c the localized density is the electron on about two Mo atoms of MoSe2, while the hole spreads over every Pb–I unit drawn; the text places the trapping in the perovskite lattice hosting the hole. The configuration-coordinate diagram implies emission near 1.0 eV, 0.47 eV below the observed band, which is not discussed (E-03).
- That self-trapping "enables" the brightness is not tested: no correlation between coupling strength and yield is shown.

The paper's body is more cautious ("might be self-trapped", "a plausible explanation", "We suggest") than its title. As a hypothesis, self-trapping is reasonable, and one observation favours an intrinsic origin: all 34 devices are bright within a factor of 6.5.

What would resolve it: intensity and lifetime against power down to low density; PLE or absorption that locates the free interlayer transition and so measures the Stokes shift; linewidths to about 10 K at fixed low power with an inhomogeneous term tested; Supplementary Note 4 with the excited-state cell and a size-convergence test; and the fitted coupling strength against yield across the seven combinations.

#### I-4: "Universal" is drawn from seven combinations, six of them one device each (F-03, F-04)

The generality claim rests on three TMDs with four n = 1 lead-iodide perovskites that differ only in the organic spacer, at 77 K, with one spectrum per combination apart from MoSe2/PEA. All six further spectra do show a broad band (1.39–1.80 eV, 126–161 meV wide), though two of the curves are hidden behind others in Fig. 4a as rendered. Self-trapping is inferred for all six from the width alone; none has a temperature series, a power series or a calculation. The WS2/PEA band, at 1.80 eV under an unstated excitation, lies close to the extrinsic 1.7 eV band of (PEA)2PbI4 itself [C-001], and no perovskite-only spectrum is shown (F-01). What stands is that bright interlayer emission was found in every combination tested.

What would resolve it: several devices and a stated yield method per combination, a perovskite-only control under each excitation, and at least one perovskite outside the n = 1 lead-iodide family.

## 4. Minor and cosmetic points

- **E-07 (Contradicted).** The fitted S = 0.4 for WSe2/MoSe2 is said to be "consistent with previously reported values" and to validate weak coupling, citing [35, 36]. Reference [36], on the same exciton, reports Huang–Rhys factors of 3.1 ± 0.4 and 1.6 ± 0.2 and calls them "indicative of strong e-p coupling" [C-002]. Reference [35] concerns a high-lying exciton in bilayer WSe2 [C-003]. The contrast between the two heterostructures survives; the sentence needs correcting, and the several-fold gap between methods is a caution on the linewidth-derived values.
- **B-03 (Unsupported).** The transient feature at the PEA exciton under a sub-gap femtosecond pump is said to arise only from hole transfer. It is visible only near zero delay, the named control is MoSe2 without PEA, and a sub-gap pump gives an optical Stark signal at this exciton with no carriers transferred [C-014]. B-02 and B-05 are narrowed accordingly.
- **C-11 (Unsupported).** The best yield is attributed to a clean interface and robust coupling with no measurement of either.
- **A-01.** The type-II alignment and the Γ–K labels rest on a PBE supercell calculation with a ~0.1 eV valence offset, without spin–orbit coupling, unfolding or a robustness check stated; the momentum-indirect character has no experimental test in this paper.
- **A-05, A-07, C-04.** A micrometre-resolution map, an untested dipolar reading of the blueshift, and an untested annihilation reading of the falling yield; see I-3.
- **A-08.** "Regardless of the twist-angle": no twist angle is measured or varied.
- **C-08.** "Approximately two orders of magnitude" is, from the paper's own means, a factor of 59 and 72.
- **D-01, D-03.** No twist angle for the reference bilayer; "dominates" overstates an interlayer band that carries about half of the emission.
- **E-01, E-08, G-04.** A citation that supports only part of its sentence; a fitted 11.3 meV matched to a specific mode without uncertainty or a readable source; and a "new material platform" that the paper's own references [14–16] demonstrated earlier.
- **Cannot Evaluate, minor:** A-04 (PLE, Fig. S2), C-02 (monolayer yield), D-06 (Fig. S10), D-07 (Fig. S8), E-03 and E-04 (calculation details), E-09 (reference [34] not readable).
- **Cosmetic.** The power range of Fig. 2b is 2.3 decades, not "nearly three orders of magnitude" (A-06). Reference [42] (DFT-D3) is attached to the vacuum-layer sentence. Fifteen monolayer flakes are plotted in Fig. 2f; the number is not in the text.

## 5. Concerns raised at intake

Not applicable: this is a standard review, and no concerns were given.

## 6. References

All 42 reference records match. Reference [11] carries a publisher correction; no claim leans on it. Deep-dives:

- **Contradicts its use:** [36] Soubelet et al. (full text), cited for weak coupling and S ≈ 0.4, reports S = 1.6–3.1 and strong coupling (E-07).
- **Supports in part:** [14] Chen et al. (abstract): general, robust interlayer emission, without the words momentum-indirect or twist angle. [21] Amani et al. and [22] Mohamed et al. (abstracts): sub-1 % monolayer yields at room temperature, [21] for MoS2 only. [25] Barré et al. (abstract): a direct interlayer exciton in WSe2/MoSe2 with a 0.40 ns intrinsic radiative lifetime, and a momentum-indirect emission mechanism. [28] Roux et al. (abstract): broadband self-trapped emission in twisted hBN, with nothing on efficiency. [29] Luo et al. (abstract and captions): S from temperature-dependent linewidth, the equation itself not seen. [35] Lin et al. (abstract and captions): S below 1 for a different exciton.
- **Could not be read beyond an abstract that does not settle the point:** [34] Li et al. (E-09) and [37] Li et al. (E-08).
- **Supports its use:** [8] Ross et al. and [7] Jiang et al. (abstracts) for the background claims; [16] Yang et al. (abstract) for earlier interlayer emission in WSe2/perovskite heterostructures.
- **Relevant work not cited:** Kahmann et al. 2020 on the extrinsic origin of the broad band of (PEA)2PbI4 [C-001]; Giovanni et al. 2016 on the optical Stark effect in the same compound [C-014].

Not opened: references [6], [9], [10], [17], [19], [23], [24], [32]; nothing in this review rests on them.

## 7. Methods

- **Quantum yield (gap).** Raw spectra are shown, which is sound; the conversion to yield, the per-stack absorption and all uncertainties are missing from the public text (I-1).
- **Reference samples (gap, partly disclosed).** The side-by-side trilayer device is a good design, and the non-emitting references are disclosed; the references are not shown to be representative, and the ratio depends on an unseen model (I-2).
- **Statistics (sound for the main sample).** Thirty-four devices, all plotted, statistics reproducible from the figure; one device per combination elsewhere; no error bars.
- **Linewidth analysis (gap).** The product S·ħω is robust; S and ħω separately are not (I-3).
- **Calculations (gap).** Ground-state settings are stated; spin–orbit coupling, unfolding and the excited-state cell are not, and the calculated observables are not compared with experiment.
- **Time-resolved measurements (mixed).** TRPL is straightforward; the transient-absorption inference of hole transfer lacks the control and the kinetics that would secure it.
- **Controls for self-trapping (gap).** No discriminating test (I-3).
- **Availability (gap).** No supplementary file or data repository accompanies the preprint; one excitation condition (Fig. 4) is unstated.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the Major findings; there are no Critical findings.

1. **Post the supplementary material**, in particular Notes 2, 3 and 4. This alone would allow 13 claims to be judged.
2. **Per-device absorption and thickness** for the yield: the flake thickness of each device, and the pump absorption of the MoSe2 in that stack, measured or modelled, with an uncertainty budget (I-1).
3. **Power-dependent TRPL and a below-resonance excitation test** of the IX band, to separate self-trapping, annihilation and saturable states (I-3).
4. A measured Stokes shift: PLE or absorption locating the free interlayer transition (I-3).
5. Linewidths from about 10 K, at fixed low power, fitted with and without an inhomogeneous term; the calculated phonon energy and predicted linewidth set beside the measured ones (I-3).
6. A WSe2/MoSe2 reference with measured twist angle and encapsulation, and lifetimes of both interlayer bands (I-2).
7. The excitation used for the WS2 samples, perovskite-only spectra under each excitation, and more than one device per combination (I-4).
8. Kinetics of the 2.4 eV transient to long delay, with the same on PEA alone (B-03).
9. The yield against temperature up to 300 K, and the temperature and power stated in the abstract.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: the 1.45 eV band is interlayer exciton emission | established (the momentum-indirect label rests on one calculation and earlier work) |
| C-05: average IX quantum yield of 35.2 % | not established: the method is in unavailable supplementary material; reproducible brightness is established |
| C-06: over 50 times the monolayer yield | not established as a yield ratio; 12–15 times in detected counts is established |
| C-07: 13 devices above 40 %, best above 60 % | not established: same reason as C-05 |
| D-05: two orders of magnitude above momentum-direct IXs in TMD/TMD | established in part: 30–70 times brighter than the emitting WSe2/MoSe2 devices of this study |
| E-05: Huang–Rhys factor of 18.1, consistent with the calculated 18.3 | established in part: strong coupling (S·ħω ≈ 200 meV); the agreement is in S only |
| E-10: brightness originates from self-trapping by the soft perovskite lattice | established in part: a broad, strongly phonon-coupled band; self-trapping and its causal role are a hypothesis |
| F-04: high-yield IX emission is universal for 2D perovskite/TMD | established in part: found in all seven combinations tested |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Type-II alignment, Γ (PEA) to K (MoSe2) | 2 | Partially Supported | Minor | Medium |
| A-02 | Broad band near 1.45 eV in the heterostructure | 1 | Supported | none | High |
| A-03 | Band attributed to IX emission | 2 | Supported | none | Medium |
| A-04 | PLE resonances of both layers (Fig. S2) | 1 | Cannot Evaluate | Minor | High |
| A-05 | Uniform map excludes defect emission | 2 | Partially Supported | Minor | High |
| A-06 | Continuous blueshift over nearly three decades | 1 | Partially Supported | Cosmetic | High |
| A-07 | Blueshift from dipole–dipole repulsion | 2 | Partially Supported | Minor | Medium |
| A-08 | IX emission regardless of twist angle | 2 | Partially Supported | Minor | High |
| A-09 | Earlier reports of robust IX emission [14] | 1 | Supported | none | Medium |
| B-01 | PL decay time up to 43 ± 2 ns | 1 | Supported | none | High |
| B-02 | PEA bleach at 2.4 eV only in the heterostructure | 2 | Partially Supported | Minor | Medium |
| B-03 | Bleach can only arise from hole transfer | 2 | Unsupported | Minor | Medium |
| B-04 | Faster initial decay of the MoSe2 A exciton | 1 | Supported | none | Medium |
| B-05 | TA confirms the IX origin of the band | 2 | Partially Supported | Minor | Medium |
| C-01 | IX emission stronger and broader (Fig. 2a) | 1 | Supported | none | High |
| C-02 | Monolayer MoSe2 PLQY below 1 % | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | IX PLQY about 38 % at low power | 3 | Cannot Evaluate | Major | High |
| C-04 | Faster PLQY drop due to exciton–exciton annihilation | 2 | Partially Supported | Minor | Medium |
| C-05 | Average IX PLQY of 35.2 % | 3 | Cannot Evaluate | Major | High |
| C-06 | Over 50 times the monolayer yield | 3 | Cannot Evaluate | Major | High |
| C-07 | 13 devices above 40 %, highest 65.3 % | 3 | Cannot Evaluate | Major | High |
| C-08 | About two orders above WSe2/MoSe2 IX and MoSe2 XA | 2 | Partially Supported | Minor | High |
| C-09 | WSe2/MoSe2 mean over nine emitting devices | 1 | Supported | none | High |
| C-10 | Narrower sample-to-sample distribution | 1 | Supported | none | Medium |
| C-11 | High PLQY from clean interface and coupling | 2 | Unsupported | Minor | High |
| D-01 | 1.38 eV peak is momentum-direct IX_T/T | 1 | Partially Supported | Minor | Medium |
| D-02 | IX_T/P much stronger than IX_T/T | 1 | Supported | none | High |
| D-03 | IX dominates WSe2/MoSe2 spectrum; efficient coupling | 2 | Partially Supported | Minor | High |
| D-04 | Effective radiative-efficiency ratio about 300 | 3 | Cannot Evaluate | Major | High |
| D-05 | Radiative efficiency two orders above direct IXs | 3 | Partially Supported | Major | High |
| D-06 | Ratio about 160 in a second device | 2 | Cannot Evaluate | Minor | High |
| D-07 | Blueshift and sublinear growth in three regions | 1 | Cannot Evaluate | Minor | High |
| E-01 | Self-trapped excitons emit efficiently where forbidden [28] | 1 | Partially Supported | Minor | Medium |
| E-02 | Calculated IX more localized in MoSe2/PEA | 2 | Partially Supported | Major | Medium |
| E-03 | Est = 70.9 meV, Ed = 401 meV | 2 | Cannot Evaluate | Minor | High |
| E-04 | Calculated S = 18.3 confirms strong coupling | 2 | Cannot Evaluate | Minor | High |
| E-05 | Fitted S = 18.1, consistent with calculation | 2 | Partially Supported | Major | High |
| E-06 | Fitted S = 0.4 for WSe2/MoSe2 | 1 | Supported | none | Medium |
| E-07 | 0.4 consistent with earlier values, weak coupling | 1 | Contradicted | Minor | High |
| E-08 | 11.3 meV matches a Pb–I stretching mode | 2 | Partially Supported | Minor | Low |
| E-09 | S favourable for efficient emission [34] | 1 | Cannot Evaluate | Minor | Low |
| E-10 | Self-trapping by the soft lattice enables the emission | 3 | Partially Supported | Major | Medium |
| F-01 | IX emission in six further combinations | 2 | Partially Supported | Minor | High |
| F-02 | PLQYs of 10.3–43.4 % across combinations | 3 | Cannot Evaluate | Major | High |
| F-03 | Similar width indicates self-trapping in all | 2 | Partially Supported | Major | High |
| F-04 | High-PLQY IX emission is universal | 2 | Partially Supported | Major | High |
| G-01 | IXs have large binding energies and long lifetimes | 1 | Supported | none | Medium |
| G-02 | IX oscillator strength two orders lower | 1 | Supported | none | Medium |
| G-03 | Efficient IX emission is hard to achieve | 1 | Supported | none | Low |
| G-04 | New material platform and radiative mechanism | 2 | Partially Supported | Minor | High |

Counts: 13 Supported, 21 Partially Supported, 2 Unsupported, 1 Contradicted, 13 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kahmann et al., Nat. Commun. 11, 2344 (2020), doi:10.1038/s41467-020-15970-x | full_text | confirmed |
| C-002 | Soubelet et al., Nat. Commun. 16, 8735 (2025), doi:10.1038/s41467-025-64176-6 | full_text | confirmed |
| C-003 | Lin et al., Nat. Nanotechnol. 19, 196 (2024), doi:10.1038/s41565-023-01544-7 | abstract | confirmed |
| C-004 | Alkauskas et al., Phys. Rev. Lett. 109, 267401 (2012), doi:10.1103/PhysRevLett.109.267401 (read as arXiv:1303.3043) | full_text | confirmed |
| C-005 | Chen et al., ACS Nano 14, 10258 (2020), doi:10.1021/acsnano.0c03624 | abstract | confirmed |
| C-006 | Li et al., Chin. Opt. Lett. 19, 103001 (2021), doi:10.3788/COL202119.103001 | abstract | confirmed |
| C-007 | Amani et al., Science 350, 1065 (2015), doi:10.1126/science.aad2114 | abstract | confirmed |
| C-008 | Mohamed et al., Appl. Phys. Express 11, 015201 (2018), doi:10.7567/APEX.11.015201 | abstract | confirmed |
| C-009 | Luo et al., Nature 563, 541 (2018), doi:10.1038/s41586-018-0691-0 | abstract | confirmed |
| C-010 | Li et al., J. Phys. Chem. Lett. 10, 1999 (2019), doi:10.1021/acs.jpclett.8b03604 | abstract | confirmed |
| C-011 | Roux et al., Phys. Rev. X 15, 021067 (2025), doi:10.1103/PhysRevX.15.021067 | abstract | confirmed |
| C-012 | Jiang et al., Nat. Commun. 9, 753 (2018), doi:10.1038/s41467-018-03174-3 | abstract | confirmed |
| C-013 | de Mello et al., Adv. Mater. 9, 230 (1997), doi:10.1002/adma.19970090308 | abstract | confirmed |
| C-014 | Giovanni et al., Sci. Adv. 2, e1600477 (2016), doi:10.1126/sciadv.1600477 | full_text | confirmed |
| C-015 | Lien et al., Nano Lett. 15, 1356 (2015), doi:10.1021/nl504632u | abstract | confirmed |
| C-016 | Steger et al., Nanoscale 14, 752 (2022), doi:10.1039/D1NR06899G | full_text | confirmed |
| C-017 | Smith and Karunadasa, Acc. Chem. Res. 51, 619 (2018), doi:10.1021/acs.accounts.7b00433 | full_text | confirmed |
| C-018 | Yang et al., Adv. Opt. Mater. 11, 2300398 (2023), doi:10.1002/adom.202300398 | abstract | confirmed |
| C-019 | Ross et al., Nano Lett. 17, 638 (2017), doi:10.1021/acs.nanolett.6b03398 | abstract | confirmed |
| C-020 | Barré et al., Science 376, 406 (2022), doi:10.1126/science.abm8511 | abstract | confirmed |

## Appendix C: Limits of this review

- **Supplementary material not available.** Figs. S1–S4 and S7–S12 and Supplementary Notes 1–4 are cited in the main text; none is on the arXiv record and none was supplied. The run was automated, so they could not be requested. Thirteen claims are Cannot Evaluate for this reason or because a cited source could not be read.
- **Sources read only as abstracts.** Fourteen of the 20 outside sources, including the paper's references [14], [21], [22], [25], [28], [34] and [37]; several publisher pages returned HTTP 403 or were outside the network allowance of the run. Verdicts that lean on them carry Medium or Low confidence, and no negative verdict rests on an abstract alone except where the abstract is unambiguous and is quoted.
- **Sources read by a sub-agent.** Giovanni et al. [C-014], Steger et al. [C-016], Smith and Karunadasa [C-017] and Alkauskas et al. [C-004] were opened in full by a reading sub-agent, which returned quotations and locations; all four were opened again in Phase 7 and the quotations confirmed. The refractive-index values from [C-016] are read from a figure (± 0.02), not from a table.
- **Raster figures.** Figs. 1 and 3 are 150-ppi images. Readings from them (Fig. 1c energies, the extent of the Fig. 1f feature, the densities of Fig. 3c, the points of Fig. 3d and 3e) carry the uncertainties given in `00_extraction.md`. The statement that the 2.4 eV feature is confined to early delay rests on a colour map and deserves a check against the underlying data.
- **This review's own estimates.** The thin-film estimate of pump intensity and out-coupling (normal incidence, room-temperature indices, handbook values for Si and SiO2 that are not tied to a cited source, MoSe2 layer and numerical aperture ignored), the dipolar-shift and density estimates, and the alternative linewidth fit are order-of-magnitude checks made for this review. They show sensitivity; they are not measurements of the authors' samples.
- **Not examined.** No raw data or code were available. The authors were not looked up, and no other review of this paper was consulted.
