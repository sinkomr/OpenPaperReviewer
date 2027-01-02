# Review of "Optical characterization of Fermi polarons in monolayer MoSe2 encapsulated in amorphous silicon nitride"

| | |
|---|---|
| Paper | arXiv:2611.21931v1 |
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

The paper compares one monolayer MoSe2 stack in 50 nm amorphous silicon-nitride membranes with one hBN-encapsulated stack. The observations hold: the nitride stack shows two resonances about 31 meV apart at all temperatures, its emission is dominated by the lower one, and the stack is clearly more electron-rich than the hBN one. The quantitative case is weaker than worded. The photoluminescence (PL) comparison is not parameter-free or in excellent agreement: it uses a width and energy positions taken from the data, and the repulsive-polaron (RP) emission exceeds the calculation by about 5 times or more at every temperature (about 4 if εT = 24 meV). The density interval 0.8–0.9×10^12 cm^-2 is not an uncertainty; a wider range, about 0.8–1.1×10^12 and conditional on the model, is what this review's refit supports. The most important reason is that the PL agreement, offered as corroboration, covers only the upper part of the attractive-polaron (AP) line.

**In plain language.** A one-atom-thick semiconductor sandwiched in silicon nitride picks up extra electrons, and this changes the colour of the light it absorbs and emits. That is seen clearly. How many electrons there are is known less precisely than the paper says, and its model matches the emitted light only in part. Whether the nitride itself supplies the electrons is likely but not isolated.

## 2. What the paper establishes

- Two resonances in the nitride stack, identified as AP and RP, from 8 to 90 K, redshifting together (B-02, B-03, C-01, C-03), with AP-dominated emission on several islands (B-05, B-07).
- An hBN reference dominated by the neutral exciton with a weaker trion (B-01, B-04), and a larger splitting in the nitride stack (B-06).
- The emission at 8 K is linear in excitation power with a stable width, which argues well against heating or photodoping of the line shape over that range (B-10).
- The resonance splitting is consistent with the Fermi-polaron model at a density of order 10^12 cm^-2 (part of C-06, C-07). This review solved the paper's Eq. (1) independently and reproduced its absorption curves to within about 1 meV and 0.01 in weight.
- The Fermi energy and crossover temperature follow correctly from the stated density (E-11, E-12).
- The log-scale PL comparison (Supp. Fig. 7) is shown in full, which makes the model's limits checkable.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The PL comparison is narrower than claimed (E-02, E-03, E-04, E-05, E-08, E-09)

The abstract says that with n and εT "as the only input parameters" the theory reproduces the PL "in excellent quantitative agreement". The calculation also takes a 10 meV broadening from the low-temperature linewidth (p. 7), and Supp. Fig. 7 shifts every calculated spectrum so that its AP peak sits on the measured one. Each curve is normalized. Read from the vector curves of Supp. Fig. 7, the RP-to-AP height ratio is:

| T (K) | 8.7 | 30 | 40 | 50 | 60 | 80 |
|---|---|---|---|---|---|---|
| measured (4 meV running median) | 0.002 | 0.006 | 0.009 | 0.023 | 0.065 | 0.35 |
| calculated (n = 0.8, εT = 26) | < 0.0001 | 0.00004 | 0.0006 | 0.004 | 0.013 | 0.05 |

The measured values depend on the paper's background subtraction and are noisy; with εT = 24 meV the calculation rises and the gap at 50–80 K is about 4 times.

So the statement of excellent agreement with both branches at the highest temperatures (p. 2) is contradicted by the paper's own figure, and "emergence of the weak RP emission from 40 K upwards" (p. 6) does not match data that show RP emission from 8.7 K. A thermal estimate, (Z_RP/Z_AP)·exp(−ΔE/k_BT) with Z_RP/Z_AP ≈ 4 and ΔE = 31 meV, gives about 10^-19 at 8.7 K and 0.04 at 80 K, far below the data: the two branches are not in thermal equilibrium, or the weak signal contains something else. The paper raises slow thermalization for low temperatures only. The AP line is the same for all parameter sets tried, so it cannot select among them; PL checks consistency and does not independently confirm n or εT. The Fermi-polaron description remains consistent with resonance energies and average weights.

Resolution: list every quantity taken from the PL data, use one global energy offset, and compare integrated RP/AP areas.

#### I-2: The density interval and the single-density statement are overstated (C-05, C-06, C-07)

The AP weights are 0.19, 0.245, 0.11, 0.258, 0.089 and 0.144 with bars of 0.008–0.048. A constant gives χ² ≈ 150 for 5 degrees of freedom, and the model varies by less than 0.04 over the series, so the bars, which cover baseline and integration limits only, are far too small or the sample changes. The splitting fixes a combination of n and εT: about 4–5 meV per 10^12 cm^-2 and 1 meV per meV of εT. n is then set by the scattered weights. A joint refit by this review, with the weight errors set to the observed scatter, gives n ≈ 0.9, 95 % range about 0.8–1.1×10^12 cm^-2, εT 25.4–27.5 meV (statistical; m_X = 1.2 m0 assumed; mass choices add about ±0.1 in n). With the plotted bars the model does not fit (χ² ≈ 170 for twelve points). A temperature-independent density is compatible with the splitting; a change of some tens of per cent is not excluded by the weights. The size of the doping survives.

Resolution: repeated spectra, a line-shape (transfer-matrix) analysis, and a stated two-parameter fit.

#### I-3: Attribution of the doping to the nitride and its defects (D-01, D-02)

One stack of each kind was measured. They differ in encapsulant and also in membrane release with nail polish, roughness, and possibly substrate, which is not stated. Plasma-deposited nitride films are known to n-dope WSe2 [C-001], so the nitride is the likely cause, but the deposition method and fixed charge of these membranes are unknown (p. 6). No measurement probes charged defects; similar dielectric constants remove only one other difference (p. 2). Resolution: replicate stacks, a half-nitride/half-hBN device, or a variation of nitride charge.

#### I-4: Broadening above 50 K is not a specific signature of the crossover (E-13)

The AP width is 10–11 meV up to 50 K, then 14 and 22 ± 5 meV. Phonon scattering widens MoSe2 lines with temperature [C-013], and electron recoil and homogeneous broadening shape the trion line in gated MoSe2 [C-005]. Neither is separated, and no density dependence shows the onset moving with E_F. The data are compatible with the crossover picture. Resolution: the same series at other densities or on the hBN stack.

## 4. Minor and cosmetic points

- E-06: Methods state a 10 meV Lorentzian convolution, as the source theory prescribes [C-004], but the plotted 8.7 K curves of Supp. Fig. 7 follow a Gaussian of 10 meV FWHM to within 0.1 in log10 (18 meV below the peak: 1.1×10^-4, against about 7×10^-2 for a Lorentzian). The data's high-energy side follows the Gaussian too, so correcting the Methods leaves the plotted comparison as it is. State the kernel and release the code.

![Measured and calculated 8.7 K PL with Gaussian and Lorentzian line shapes](figures/kernel.png)

*What to look at: the plotted calculation (dots) lies on the Gaussian, not the Lorentzian, and so does the high-energy side of the data. Redrawn from the vector curves of Supplementary Fig. 7a of Paspalides et al., arXiv:2611.21931v1; CC BY 4.0; 8.7 K, n = 0.8×10^12 cm^-2, εT = 26 meV only; line-shape curves added by this review.*

- E-07: the excess low-energy emission is real, but its assignment to nitride disorder is not tested.
- A-03: the paper's upper-bound argument puts εT at or below about 25 meV, but the fit gives 26 or more.
- B-08: the map plots energies below 1.625 eV over much of one island and a few near 1.635 eV, against the stated 1.625–1.632 eV.
- B-09: the map widths are about 7–17 meV inside the islands, not the same everywhere.
- B-11: constancy of the RP/AP ratio with power is not plotted.
- C-02 (cosmetic): the MoSe2 gap shift is cited to a germanium study.
- D-03: the 1.75×10^12 cm^-2 figure from ref. [24] could not be checked (abstract only).
- D-04: ref. [25] reports ZrO2 as inert, not doping.
- F-02: ref. [11] is a simulation, cited as strong coupling already reached.
- F-03: polaron-polaritons are a prospect; none are measured.
- F-05: the comparison of polarization with hBN uses another laboratory's data.
- F-06: the in-plane dipole statement has no fit or limit.
- F-07: the data DOI is a placeholder.
- Also: RP energy 1.657 eV (p. 3) and 1.660 eV (p. 17); average DOP 0.066 (text) and 0.064 (caption).

## 6. References

Supports its use: [23], [26], [27], [28], [30], [31], [32], [41]. Supports in part: [11] (theory only), [25] (not for ZrO2), [33] (MoS2), [34] (germanium), [46] (17 % seen; 6.7 % not seen). Could not access: [24] (abstract only), [36] (supplier page not reached). All DOI and arXiv records matched; ref. [45] carries an erratum, not opened.

## 7. Methods

Differential reflectivity gives clear resonance positions; the weights need a line-shape treatment and repeatability. The density comparison lacks a stated fit, m_X and the reflectance construction. The PL comparison has the gaps of I-1, and its stated kernel does not match the plotted curves (E-06). Power series and spatial maps are sound checks within the one nitride stack. Controls and replicates for attribution are missing. Data and code are not available.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Release code and data; state the kernel actually used; recompute Fig. 3 and Supp. Fig. 7 with a single energy offset; tabulate RP/AP areas.
2. Fit n and εT jointly with repeat spectra and a transfer-matrix analysis; or measure n by gating or transport.
3. Replicate nitride stacks and a matched hBN/nitride control.
4. Temperature series at more than one density.
5. Time-resolved PL to test branch thermalization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: AP and RP resonances ∼31 meV apart | established |
| B-05: emission dominated by the AP | established |
| C-06: n = (0.8–0.9)×10^12 cm^-2, εT ≃ 26 meV | established in part |
| C-07: one temperature-independent density explains both observables | established in part |
| D-01: the nitride induces substantial electron doping | established in part |
| E-03: theory reproduces PL with only n and εT | established in part |
| E-09: PL corroborates the Fermi-polaron description | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample assembly | 1 | Supported | none | High |
| A-02 | Similar optical dielectric constants | 1 | Supported | none | Medium |
| A-03 | Trion binding energy window | 2 | Partially Supported | Minor | Medium |
| B-01 | hBN reference shows only X0 in reflectance | 1 | Supported | none | High |
| B-02 | AP and RP in the nitride stack | 1 | Supported | none | High |
| B-03 | AP weight shows resident carriers | 1 | Supported | none | Medium |
| B-04 | hBN PL: X0 and a weaker trion | 1 | Supported | none | High |
| B-05 | Nitride stack PL dominated by AP | 1 | Supported | none | High |
| B-06 | Splitting larger than in hBN | 1 | Supported | none | Medium |
| B-07 | AP dominates in several islands | 1 | Supported | none | High |
| B-08 | Peak-energy window of the map | 1 | Contradicted | Minor | High |
| B-09 | Uniform low-temperature linewidth | 1 | Partially Supported | Minor | High |
| B-10 | Power independence | 1 | Supported | none | High |
| B-11 | RP/AP ratio with power | 1 | Partially Supported | Minor | Medium |
| C-01 | Both resonances redshift together | 1 | Supported | none | High |
| C-02 | Shift follows the MoSe2 gap (cited) | 1 | Partially Supported | Cosmetic | Medium |
| C-03 | Splitting nearly constant | 1 | Supported | none | High |
| C-04 | AP weight fluctuates without trend | 1 | Supported | none | High |
| C-05 | Error bars from Monte Carlo | 2 | Partially Supported | Major | High |
| C-06 | Electron density and trion energy | 2 | Partially Supported | Major | Medium |
| C-07 | One density explains both observables | 2 | Partially Supported | Major | High |
| C-08 | Doping comparable with other substrates | 1 | Supported | none | High |
| C-09 | εT close to the hBN separation | 1 | Supported | none | Medium |
| D-01 | The nitride induces the doping | 2 | Partially Supported | Major | Medium |
| D-02 | Charged defects set the response | 2 | Unsupported | Major | Medium |
| D-03 | Density consistent with nitride films | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Cited dielectric doping in MoS2 | 1 | Contradicted | Minor | Medium |
| D-05 | Doping by nitride encapsulation unexplored | 2 | Supported | none | Low |
| D-06 | Charge trapping broadens WS2 on nitride | 1 | Supported | none | High |
| D-07 | Stoichiometry must be controlled | 1 | Supported | none | Medium |
| E-01 | RP emission grows with temperature | 1 | Supported | none | High |
| E-02 | Branch intensities are thermally weighted | 2 | Contradicted | Major | High |
| E-03 | Theory reproduces PL with only n and εT | 2 | Partially Supported | Major | High |
| E-04 | Listed features reproduced | 2 | Partially Supported | Major | High |
| E-05 | Excellent agreement with both branches at high T | 2 | Contradicted | Major | High |
| E-06 | Lorentzian convolution of the PL | 2 | Contradicted | Minor | High |
| E-07 | Low-energy tail assigned to disorder | 2 | Unsupported | Minor | Medium |
| E-08 | PL model supports the reflectance parameters | 2 | Unsupported | Major | High |
| E-09 | PL corroborates the polaron description | 2 | Partially Supported | Major | Medium |
| E-10 | AP width and intensity with temperature | 1 | Supported | none | High |
| E-11 | Fermi energy and crossover temperature | 1 | Supported | none | High |
| E-12 | Regime changes across the series | 2 | Supported | none | Medium |
| E-13 | Broadening is a signature of the crossover | 2 | Unsupported | Major | Medium |
| F-01 | Silicon nitride platform | 1 | Supported | none | Low |
| F-02 | Strong coupling already reached | 1 | Partially Supported | Minor | Medium |
| F-03 | Route to polaron-polaritons | 2 | Partially Supported | Minor | Medium |
| F-04 | Polarization texture is momentum-dependent | 1 | Supported | none | Medium |
| F-05 | Nitride less perturbative than hBN | 2 | Partially Supported | Minor | Medium |
| F-06 | AP radiates as an in-plane dipole | 2 | Unsupported | Minor | Medium |
| F-07 | Data availability | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al. 2014 [24] | abstract | confirmed for n-doping only |
| C-002 | Shao et al. 2022 [23] | full_text | confirmed |
| C-003 | Loh et al. 2026 [25] | abstract | confirmed |
| C-004 | Tiene et al. 2023 [28] | full_text | confirmed |
| C-005 | Ross et al. 2013 [32] | full_text | confirmed |
| C-006 | Mak et al. 2013 [33] | full_text | confirmed |
| C-007 | Viña et al. 1984 [34] | abstract | confirmed |
| C-008 | Cao et al. 2020 [11] | abstract | confirmed |
| C-009 | Shan et al. 2026 [26] | full_text | confirmed |
| C-010 | Wu et al. 2026 [27] | full_text | confirmed |
| C-011 | Goryca et al. 2019 [41] | full_text | confirmed |
| C-012 | Han et al. 2022 [46] | abstract | confirmed |
| C-013 | Selig et al. 2016 | full_text | confirmed |
| C-014 | Sidler et al. 2017 [30] | full_text | confirmed |
| C-015 | Efimkin and MacDonald 2017 [31] | full_text | confirmed |
| C-016 | Deng et al. 2026 [12] | full_text | confirmed |
| C-017 | Ted Pella specification [36] | none | unverified |

## Appendix C: Limits of this review

- Not read: ref. [24] full text (publisher refused, no preprint found), [25], [34], [11], [46] full texts, [36] (host blocked), refs. [1], [2], [47], [48] and most background references (records only). Read as arXiv versions, not published: [23], [26]–[28], [30]–[33], [41] and Selig et al.
- No raw data or code exists to check. Plot values were taken from the PDF's vector paths or read from panels; ratios from Supp. Fig. 7 depend on the paper's background subtraction and are noisy for weak features; the running median used still leaves perhaps tens of per cent.
- The density refit uses this review's implementation of Eq. (1) with assumed m_X and reflectance weights taken as absorption areas; it is a sensitivity test, not a replacement analysis.
- Ref. [29] and the errata on ref. [45] were not opened.
- No systematic literature search for prior nitride-encapsulation studies was made.
