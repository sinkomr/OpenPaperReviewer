# Review of "Ultrafast Successive Control and Electrical Detection of Long-Lived Valley Polarization in Room-Temperature Germanium"

| | |
|---|---|
| Paper | arXiv:2611.23998v2 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-27) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material was not available, so conversions, fit details, scattering parameters and the energy estimate could not be checked.

## 1. Summary

The paper reports that linearly polarized light creates a valley imbalance in bulk germanium at room temperature, that it lives up to 10 ps, that it can be read as a DC transverse voltage, and that mid-infrared pulses create and reverse it within a picosecond at very low energy. The data show pump-polarization-dependent anisotropic conductivity with a few-picosecond tail, a transverse photovoltage with the expected symmetry, and a mid-infrared-induced anisotropy that changes sign under a second, orthogonal pulse. The stronger statements are not established. The 10 ps is a single fit that the paper's own calculation and mid-infrared data do not support; the reversal trace is not what two equal pulses would give from the single-pulse response; and the low-energy statement covers only the energy deposited by the drive pulse.

**In plain language.** The experiments show that light can briefly make electrons in germanium prefer some directions over others, and that this can be sensed with terahertz light and with wires. How long the preference lasts is probably a few picoseconds for typical conditions, not clearly ten. The claims about flipping it completely, and doing so more cheaply and faster than magnetic memory, need more evidence.

## 2. What the paper establishes

- A two-component decay of the anisotropic THz signal after NIR pumping, with times rising toward low photon energy (B-01, B-03, B-04). The 2D measurement and difference-of-polarizations method are well chosen.
- A transverse photovoltage under bias with a 180° period and maximum at 45° (C-06), with bias along a direction where the Sasaki effect vanishes by symmetry (C-10).
- A MIR-induced anisotropy with a decay of about 4 ps, robust over an eightfold fluence range and similar to a scattering simulation (D-01, D-07).
- The anisotropy angle follows from the quoted polarization (C-03), and the precedents cited for off-resonant valley control are apt (A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 10 ps valley lifetime and its explanation (B-06, B-08)

The slow time is 10.3 ps only at the lowest photon energy; other points are 4.1–6.4 ps (Fig. 2d). The calculated electron time is at most about 5.3 ps at any energy (Fig. 2e), so cooling of hot carriers cannot produce 6 or 10 ps. With four valleys the polarization lifetime is 3/4 of the out-scattering time if Eq. (1) is the total out-scattering rate, and a thermal average of the plotted curve at 300 K gives a valley lifetime near 1.4 ps (review calculation, curve read by eye; uncertain, since the paper's Monte Carlo gives 2.5–3.6 ps). The 10.3 and 6.4 ps points lie at excess energies below the thermal mean, where thermalization would raise the carrier energy. Where electrons had relaxed for 100 ps before the drive, the measured time is 3.6–4.0 ps at all drive fluences (Fig. 3f); the paper's equivalence of these driven electrons with 50–100 meV ones rests on the equal times alone. A few-picosecond room-temperature lifetime is supported; 10 ps needs repeat data, an uncertainty and an explanation. Resolve with longer, repeated 1850 nm scans and a thermally averaged calculation with stated parameters.

#### I-2: Electrons and holes are not separated by a control (B-07)

The assignment of the slow part to electrons and the fast part to holes rests on resemblance to curves that differ from the data by factors of 2 to 5. The authors' silicon study rotated the crystal so that the electron valley signal is forbidden [C-001]. The germanium analogue (pump along [100]/[010], probe at 45°) is not reported in the main text. The assignment is plausible, not demonstrated.

#### I-3: The two-pulse trace cannot be reconciled with two equal pulses (D-06)

![Digitized single-pulse and two-pulse traces with the superposition prediction](figures/fig3_superposition.png)

*What to look at: the measured two-pulse trace (blue) against the single-pulse trace minus its copy delayed by 0.87 ps (dashed). From Fig. 3(c,d) of Shirai et al., arXiv:2611.23998v2; digitized and replotted by the review, with the dashed curve computed by the review.*

Both panels are labelled 15 µJ/cm2 per pulse. Superposition predicts a negative peak near −0.026 and nearly zero net area. The measured peak is −0.045 and the net area is about −60 % of the single-pulse area. A fit needs the second pulse to act 1.7–1.9 times as strongly as the first. The sign does reverse within a picosecond, the two peaks are equal, and the reversed tail is large. A second pulse twice as strong is what a complete reversal would need in linear response; if that was the setting, the claim stands and the panel label is wrong. A different processing of panel (d) or a nonlinearity are not excluded, the main text does not say, and the peaks include the fast hole signal. Showing each pulse alone and both together, with slow-component amplitudes, would settle it.

#### I-4: The transport signal is not shown to be valley-specific (C-05)

For bias along [100] in a cubic crystal, any pump-induced anisotropy gives a sin 2θ transverse voltage peaking at 45°. A long-lived electronic valley population is a reasonable source given the optical data, but no bias reversal, zero-bias null, rotated-crystal control or absolute voltage is reported.

#### I-5: "Extremely low energy consumption" counts only energy deposited by the drive pulse (E-02)

About 1 aJ/µm3 is an estimate of dissipated energy density (its inputs are not available). The pulse delivers 15 µJ/cm2, which is 150 fJ per µm2 of beam. Dissipation is the relevant quantity for heating, but the NIR pre-pump that creates the carriers is not counted: at an assumed 1e16 cm^-3 it deposits about 1 fJ/µm3, about 1000 times more. No energy per operation for a defined volume is given.

## 4. Minor and cosmetic points

- The contrast with 1 fJ-per-bit antiferromagnet switching holds as an energy density (about 1.1e5 aJ/µm3 for the dot), but compares non-equivalent operations (E-03) [C-010].
- "May far exceed" spintronic switching is an outlook: no repetition rate, fidelity or heating was measured (E-04).
- Text gives 53 µJ/cm2 for Fig. 3(c); the panel says 15 (D-05).
- The 75 fs room-temperature MoS2 value was not found in the abstract [C-005] or a related preprint [C-006]; both report 77 K times (A-01). The published full text was not opened.
- Fast times are 2–3 times the calculated hole times (B-05).
- The Si comparison uses a lower bound, so the factor is uncertain (B-10).
- The Pv step lies between 29 and 49 meV, not resolved at 28 meV; the LA-phonon role is untested (C-01, C-02).
- θani and spin Hall angles are different quantities (C-04); electrical detection of the MIR-driven signal is not shown (D-04).
- Fluence linearity does not exclude non-Ohmic behaviour (C-07); the saturation explanation lacks a conductance measurement (C-08).
- The Monte Carlo peak polarization (about 0.13 %) is well below the quoted 0.6 % and this is not discussed (D-08); equal decay times do not show equal carrier energies (D-10).
- Scattering neglected without numbers (B-11); THz-drive scaling ignores saturation at ωτ near 1 (E-05); "ideal platform" is untestable (E-07).
- The bump near 2.8 ps looks like an internal reflection and is not discussed in the main text.
- [26] already reports sub-picosecond two-pulse valley switching in Si and diamond [C-002]; saying so where the switching is presented would place the result.

## 6. References

[24], [26], [25], [46], [47] and [31] support their use (the first, second, [46] and [47] read as arXiv copies; the others as abstracts). [12], [30] and [56] could not be judged for the specific numbers from the abstracts reached. All DOI records in the reference list matched apart from the printed form of the first author of [12]; no retraction or correction notice was returned.

## 7. Methods

The difference measurement, angle and fluence sweeps in transport, and a symmetry-chosen bias direction are sound. Gaps: no hole-only geometry, no uncertainties on times, no thermal average in the rate calculation, no superposition check for two pulses, no bias controls, and no data statement.

## 8. What would settle the open questions

1. Each MIR pulse alone and both together at matched fluence.
2. Repeated long delay scans at 1850 nm with uncertainties.
3. Hole-only geometry in the THz experiment.
4. Bias sweep and reversal and rotated crystal in transport, in volts.
5. Supplemental Material with parameters, conversion and energy inputs.
6. Energy delivered per operation and a repetition-rate test.

There are no Critical findings; items 1 to 3 address the largest Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: electron and hole contributions distinguished | established in part |
| B-08: valley relaxation time reaching 10 ps | established in part |
| C-05: electrical detection of valley polarization | established in part |
| D-06: sub-picosecond complete reversal | established in part |
| E-02: extremely low energy consumption | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MoS2 valley lifetime of 75 fs | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Si valley lifetime above 1.5 ps | 1 | Supported | — | Medium |
| A-03 | Effective-mass anisotropy | 1 | Supported | — | Medium |
| A-04 | Acoustoelectric lifetime near 100 ps below 100 K | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Off-resonant valley polarization precedents | 1 | Supported | — | High |
| B-01 | Two-component fit | 1 | Supported | — | High |
| B-02 | Photogalvanic term small | 1 | Supported | — | Medium |
| B-03 | Times rise toward the edge | 2 | Supported | — | High |
| B-04 | Band-edge times of 1.4 and 10 ps | 2 | Supported | — | Medium |
| B-05 | Fast component matches the hole scattering time | 2 | Partially Supported | Minor | High |
| B-06 | Longer slow times explained by thermalization | 2 | Contradicted | Major | High |
| B-07 | Electron and hole contributions separated | 2 | Partially Supported | Major | Medium |
| B-08 | Valley relaxation time reaching 10 ps | 2 | Partially Supported | Major | Medium |
| B-09 | Agreement with low-temperature extrapolation | 1 | Cannot Evaluate | Minor | Low |
| B-10 | Order of magnitude longer than Si | 2 | Partially Supported | Minor | Medium |
| B-11 | Neglect of carrier and impurity scattering | 1 | Unsupported | Minor | Medium |
| C-01 | Pv rises to 4 % at the LA phonon energy | 2 | Partially Supported | Minor | High |
| C-02 | LA-emission role in valley injection | 2 | Unsupported | Minor | Medium |
| C-03 | Anisotropy angle 0.013 | 1 | Supported | — | Medium |
| C-04 | Angle large compared with spin Hall angles | 2 | Partially Supported | Minor | High |
| C-05 | Electrical detection of the valley polarization | 2 | Partially Supported | Major | Medium |
| C-06 | Peak at 45° | 1 | Supported | — | High |
| C-07 | Linearity shows one-photon absorption and Ohmic response | 1 | Partially Supported | Minor | High |
| C-08 | Saturation from long-lived carriers | 1 | Unsupported | Minor | Medium |
| C-09 | First DC transverse voltage from optical valley polarization | 2 | Supported | — | Low |
| C-10 | No Sasaki effect for bias along [100] | 1 | Supported | — | High |
| D-01 | MIR-induced anisotropy shows off-resonant control | 2 | Supported | — | Medium |
| D-02 | Carrier density unchanged | 1 | Cannot Evaluate | Minor | Medium |
| D-03 | MIR valley polarization of about 0.6 % | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | MIR signal large enough for electrical detection | 2 | Unsupported | Minor | High |
| D-05 | Fluence of Fig. 3(c) | 1 | Contradicted | Minor | High |
| D-06 | Sub-picosecond complete reversal | 2 | Partially Supported | Major | Medium |
| D-07 | Decay times of about 3 and 4 ps | 2 | Supported | — | High |
| D-08 | Monte Carlo confirms the mechanism | 2 | Partially Supported | Minor | Medium |
| D-09 | 100 ps delay equalizes the valleys | 1 | Supported | — | High |
| D-10 | MIR-driven electrons correspond to 50–100 meV photoexcited ones | 2 | Partially Supported | Minor | Medium |
| E-01 | Energy density about 1 aJ/µm3 | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Extremely low energy consumption | 2 | Partially Supported | Major | Medium |
| E-03 | Contrast with 1 fJ-per-bit antiferromagnet switching | 3 | Partially Supported | Minor | Medium |
| E-04 | May far exceed spintronic switching | 3 | Unsupported | Minor | Medium |
| E-05 | Weaker THz fields on chip | 2 | Partially Supported | Minor | Medium |
| E-06 | Applicable to other indirect-gap materials | 1 | Supported | — | Medium |
| E-07 | Ideal platform | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. M. Shirai, Y. Murotani, T. Fujimoto, N. Kanda, J. Yoshinobu, R. Matsunaga, Valley polarization dynamics of photoinjected carriers at the band edge in room-temperature silicon studied by terahertz polarimetry, Phys. Rev. B 111, L121201 (2025) | full_text | confirmed |
| C-002 | A. Gindl, M. Čmel, F. Trojánek, P. Malý, M. Kozák, Ultrafast room-temperature valley manipulation in silicon and diamond, Nat. Phys. 21, 947 (2025) | full_text | confirmed |
| C-003 | K. Ando, E. Saitoh, Observation of the inverse spin Hall effect in silicon, Nat. Commun. 3, 629 (2012) | full_text | confirmed |
| C-004 | J.-C. Rojas-Sánchez et al., Spin pumping and inverse spin Hall effect in germanium, Phys. Rev. B 88, 064403 (2013) | full_text | confirmed |
| C-005 | S. Dal Conte et al., Ultrafast valley relaxation dynamics in monolayer MoS2 probed by nonequilibrium optical techniques, Phys. Rev. B 92, 235425 (2015) | abstract | confirmed |
| C-006 | S. Dal Conte et al., Valley and spin dynamics in monolayer MoS2, arXiv:1502.06817 | full_text | confirmed |
| C-007 | G. Weinreich, T. M. Sanders, H. G. White, Acoustoelectric effect in n-type germanium, Phys. Rev. 114, 33 (1959) | abstract | confirmed |
| C-008 | V. M. Vasetskii, V. N. Poroshin, O. G. Sarbey, M. Asche, Self-induced birefringence of infrared light in n-Ge, Phys. Rev. Lett. 71, 3027 (1993) | abstract | confirmed |
| C-009 | W. C. Dash, R. Newman, Intrinsic optical absorption in single-crystal germanium and silicon at 77 K and 300 K, Phys. Rev. 99, 1151 (1955) | abstract | confirmed |
| C-010 | H. Tsai et al., Picosecond ultralow-power switching device based on an antiferromagnet, Science 392, 761 (2026) | abstract | confirmed |
| C-011 | C. Jacoboni, L. Reggiani, The Monte Carlo method for the solution of charge transport in semiconductors with applications to covalent materials, Rev. Mod. Phys. 55, 645 (1983) | abstract | confirmed |
| C-012 | M. F. Uddin, H. Nakata, E. Otsuka, Off-equilibrium population of holes in the stress-split valence bands in photoexcited silicon and germanium, Phys. Rev. B 41, 3752 (1990) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplemental Material not supplied.
- Published full texts not opened for any source; [24], [26], [46], [47] read as arXiv copies; [12], [25], [30], [31], [37], [44], [56] as abstracts via OpenAlex.
- Spintronics references [49]–[55], Sasaki-effect references and [23] not opened beyond records.
- Figure values were read and digitized from embedded 220 ppi images; readings carry about ±0.002 arb. units in Fig. 3.
- Raw data not available.
