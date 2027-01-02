# Review of "Giant geometric nonlinear transport in inhomogeneously strained Bi2Se3 single crystalline slabs"

| | |
|---|---|
| Paper | arXiv:2610.13542v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second-harmonic and rectified DC voltages quadratic in current on cleaved 200 µm Bi2Se3 slabs, converts them to a nonlinear responsivity of up to about 1.5e4 µm/V, and attributes it to a classical geometric effect from strain gradients. The quadratic voltages are shown directly (30 K). The mechanism is contradicted: the classical curved-path formula the paper cites gives responsivities thousands of times or more below the claimed value for any plausible mobility and curvature. The rectified DC voltage is 2.5 to 6 times the second-harmonic amplitude, which a single second-order response does not allow, and thermoelectric voltages comparable to the second-harmonic signals are not excluded. The scaling plot that is offered as confirmation leaves out the two temperatures with the largest transverse signals, which lie above the fitted law. The supplementary material was not available.

**In plain language.** A thick, repeatedly split crystal produces a small voltage that grows with the square of the current. The paper says this comes from electrons following curved paths in a bent crystal, but that effect would be far too weak to explain it. Ordinary heating could produce part of the signal and has not been ruled out by measurement.

## 2. What the paper establishes

- Slabs were cleaved to about 200 µm (A-01) and show a spread of lattice orientation of about 1 degree (A-03).
- The first-harmonic response is linear (B-01).
- Transverse second-harmonic voltages quadratic in current appear for both drive directions at 30 K (C-01), and three of four DC channels grow quadratically (C-03). These are dense, clear current sweeps.
- The classical geometric term does not depend on scattering time, and the α = -1 limit matches the cited theory (E-03, E-04).
- The perimeter-contact geometry and the need to correct for it are openly described.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed mechanism cannot produce the signal, and no strain dependence is shown (E-01, F-02)

Calculation, from Eq. 2 of Schade et al. [C-002]: a carrier with drift speed v = µE1 on a path of radius r needs a radial field E2 = m v²/(e r), so E2/E1² = µ² m/(e r). With m = 0.2 m_e:

| µ (m²/Vs) | r = 1 µm | r = 10 µm | r = 0.2 mm | r = 1 mm |
|---|---|---|---|---|
| 0.05 | 2.8e-3 µm/V | 2.8e-4 | 1.4e-5 | 2.8e-6 |
| 0.1 | 1.1e-2 | 1.1e-3 | 5.7e-5 | 1.1e-5 |
| 0.45 | 0.23 | 2.3e-2 | 1.2e-3 | 2.3e-4 |
| 2 | 4.5 | 0.45 | 2.3e-2 | 4.5e-3 |

The claim is 1e4 µm/V. Low-temperature mobilities of bulk Bi2Se3 samples in [C-006] run from 0.05 to 0.45 m²/Vs; the paper gives none. The result scales as µ², and as 1/r and m. The slab's own conductivity (2.9e5 S/m) does not rescue it: µ = 18 m²/Vs would need n as low as 1e17 cm^-3, and even then r = 1 µm gives below 400 µm/V. The cited theory paper [C-002] reports signals above its simple estimate from meandering current paths, by about two orders at most, far less than the shortfall here. The estimate assumes a single carrier type and a drift-curvature origin, which is the mechanism the paper names. It would be overturned by an effective path radius below a nanometre or by mobilities near 100 m²/Vs; neither is suggested by any data shown. The paper's scaling expression leaves α free, but its fit requires α > 1, which is not the classical curved-conductor theory (E-05).

Strain was not controlled: cleaving introduces it (p. 2) and also raises the resistance (Methods), a second sample with a different strain state is only in Supplementary Fig. 14 and mixes strain with contact geometry, there is no less-strained control, and no depth gradient is measured. The claim that strain engineering is established as a route (F-02) therefore does not stand.

Resolution: the artefact tests of I-2 first; then the same crystal and contact geometry with controlled strain gradient, and a quantitative model.

### 3.2 Major

#### I-2: Rectified DC and second harmonic disagree; heating is not excluded (C-04, C-07, C-06, F-03)

The paper's sentence that DC agrees with the second harmonic holds for the quadratic scaling, not for the sizes.

For V = R2 I² with sinusoidal drive the DC shift equals the 2ω amplitude. Read at about 59 mA, 30 K (figure-reading uncertainty of a few tenths of a µV):

| Channel | DC (Fig. 3) | 2ω (Fig. 2e,f) | Ratio |
|---|---|---|---|
| yyy | 13.9 µV | 2.4 µV | 5.8 |
| xyy | 12.7 µV | 5.1 µV | 2.5 |
| yxx | 6.3 µV | 1.41 µV | 4.5 |

Hypothesis: a thermoelectric voltage from Joule heating, largely steady at DC and damped at 2ω. The slab's conductivity points to a carrier density of at least about 4e18 cm^-3 (mobility as in [C-006]), so S at 30 K is about 12 to 25 µV/K (extrapolated). The simulated 0.15 K difference at 75 mA then gives 2 to 4 µV, about 1 to 2 µV at 59 mA: comparable to the 2ω signals but only a tenth to a third of the DC signals. To explain the DC excess, contact heating beyond the model would be needed. A thermoelectric artefact of this kind has been traced in bulk FeSe [C-007]. The estimate also assumes the ΔT acts between voltage contacts. The hypothesis would be falsified by DC and 2ω that are equal and independent of frequency from about 1 Hz to 1 kHz. Efficient conversion is not shown (a simple estimate gives about 1e-4), and no high-frequency or weak-signal data support the harvesting statement.

#### I-3: The scaling analysis does not confirm the model (E-05, E-06)

Fig. 4 omits 10 K and 30 K without saying so. Curves read from Fig. 4 predict at σ = 2.9-3.0e5 S/m about 0.7-0.8e3 (yxx) and 5.1-5.6e3 µm/V (xyy); Fig. 2h gives 2.3e3 and 9.5e3 at 10 K, and 1.1e3 and 6.5e3 at 30 K. Between 10 and 50 K σ barely changes while the responsivity changes by more than a factor of two. α > 1 is read from the sign of the fitted b and then presented as an expectation the fit fulfils.

#### I-4: The responsivity values and comparisons are not established as stated (D-01, D-02, D-07)

The maximum, 14.6e3 µm/V, is U_yyy L_y/U_yy² with L_y not given (about 2.7 mm by back-calculation), no uncertainty and no raw 10 K data. Using the same contacts for both harmonics does not make a non-uniform-field ratio local. The printed Methods equations do not reproduce Fig. 2h; the plotted transverse values correspond to δ² U_ijj L_j²/(U_jj² L_i) (D-06). The comparison with a 20 QL film Hall bar is between different quantities; Table I numbers give seven orders, the like-for-like component 6.5.

#### I-5: Strain inhomogeneity is weakly evidenced (A-04, A-06, E-02)

The RSM streak lies along constant |Q|, which shows rotation rather than lattice-parameter variation. The ±0.9 % Raman strain rests on a conversion that is not given and varies from spot to spot. A surface map does not define a curved neutral plane, and no curvature is measured.

## 4. Minor and cosmetic points

- Replication: data from one slab are in the main text; the other samples are said to behave similarly in supplementary figures that were not available, and their number is not given (C-09).
- Uxxx DC rectification is consistent with zero, not "slightly weaker" (C-05).
- Longitudinal responsivities are about 1.4e3 µm/V at 250 K, not vanishing (D-05).
- Table I columns E_yxx and E_xxx carry the values of E_xyy and E_yyy (D-08); T_max is given as 200 K.
- σ ∝ 1/T is contradicted by Fig. 2g, though the derived n(σ) form can be recovered above 50 K (E-07).
- Methods equations: δ and the lengths are misplaced (D-06).
- Two directions do not show "any in-plane direction" (C-02); the linear simulation with adjusted contact positions cannot exclude gradients (B-04).
- A Laue pattern taken under bending does not confirm residual strain (A-05).
- No degradation test (F-04).
- Not checkable without the supplement or a survey: A-02, B-02, B-03, C-08, D-03, D-04, F-01.
- Cosmetic: "Uyxx and Uyxx" (p. 5) should presumably name two channels; Fig. 4 axis "S/m" should be 10^5 S/m; κ is an inverse length.
- "Source data are provided with this paper": none accompany v1. The "up to 13%" efficiency has no citation.

## 6. References

[7] (He et al.) and [9] (Makushko et al.) support their uses; [10] (Schade et al.) supports the effect in curved wires, not its size here; [28] (Ortix et al.) supports the neutral-surface definition for a bent film, not the inference from a surface strain map; [27] (Cavallin et al.) could not be accessed.

## 7. Methods

Sound: dense current sweeps with quadratic fits, 60 s averaging, a linearity reference and second lock-in (both in unavailable figures), a documented XRD setup, disclosed non-local geometry. Gaps: no frequency, phase or lead-reversal tests in the main text; no thermovoltage estimate; no contact spacings or uncertainties; one slab shown; no controlled strain variation.

## 8. What would settle the open questions

Smallest set for the Critical finding:

1. DC and 2ω voltages against drive frequency, with 2ω phase and current- and voltage-lead reversal.
2. Contact resistances and a measured thermovoltage per applied ΔT.
3. A four-probe bar cut from the same slab with stated dimensions, mobility and carrier density.

Then: an unstrained and controllably strained comparison; all temperatures in the scaling plot; strain from radial RSM analysis and a calibrated Raman conversion; the supplementary material and source data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: inhomogeneous macrostrain of ±0.9 % | established in part |
| C-06: efficient AC-to-DC conversion | established in part |
| D-01: record-high responsivity of 10^4 µm/V | established in part |
| D-02: six orders above thin films | established in part |
| E-01: classical geometric effect from strain gradients | contradicted |
| F-02: strain engineering established as a route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Cleaved slab preparation | 1 | Supported | none | High |
| A-02 | XRD integrity and three-fold symmetry | 1 | Cannot Evaluate | Minor | High |
| A-03 | Misaligned domains | 2 | Supported | none | Medium |
| A-04 | Lattice-parameter variation from the streak | 2 | Unsupported | Major | Medium |
| A-05 | Laue pattern of a bent crystal | 1 | Unsupported | Minor | High |
| A-06 | Raman macrostrain of ±0.9 % | 2 | Partially Supported | Major | Medium |
| B-01 | Linear first-harmonic response | 1 | Supported | none | High |
| B-02 | Metallic, electron-dominated transport | 1 | Cannot Evaluate | Minor | High |
| B-03 | Origin of non-zero Uxy | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Gradients excluded by linear simulation | 2 | Unsupported | Minor | High |
| C-01 | Transverse second harmonic, quadratic | 2 | Supported | none | High |
| C-02 | Any in-plane direction | 2 | Unsupported | Minor | High |
| C-03 | Rectified DC is quadratic | 1 | Supported | none | High |
| C-04 | DC agrees with second harmonic | 2 | Partially Supported | Major | Medium |
| C-05 | Longitudinal Uxxx rectification | 1 | Contradicted | Minor | High |
| C-06 | Efficient AC-to-DC conversion | 3 | Partially Supported | Major | High |
| C-07 | Joule heating excluded | 2 | Unsupported | Major | Medium |
| C-08 | Setup linearity control | 1 | Cannot Evaluate | Minor | High |
| C-09 | Replication across samples | 2 | Cannot Evaluate | Minor | High |
| D-01 | Record responsivity of 10^4 µm/V | 3 | Partially Supported | Major | Medium |
| D-02 | Six orders above thin films | 3 | Partially Supported | Major | Medium |
| D-03 | Higher than any previous nonlinear Hall material | 3 | Cannot Evaluate | Minor | Low |
| D-04 | Maximum Uyyy of 14e3 at 10 K | 3 | Cannot Evaluate | Minor | High |
| D-05 | Vanishing at 250 K | 1 | Contradicted | Minor | High |
| D-06 | Current-density scaling factors | 2 | Partially Supported | Minor | Medium |
| D-07 | Longitudinal needs no scaling | 2 | Unsupported | Major | Medium |
| D-08 | Table I row for this work | 2 | Contradicted | Minor | High |
| E-01 | Classical geometric, strain-driven origin | 3 | Contradicted | Critical | High |
| E-02 | Curved neutral plane from lateral strain | 2 | Unsupported | Major | High |
| E-03 | No dependence on scattering time | 1 | Supported | none | High |
| E-04 | α = -1 recovers classical theory | 1 | Supported | none | Medium |
| E-05 | Signs of β and α | 2 | Unsupported | Major | High |
| E-06 | Data confirm the scaling law | 2 | Contradicted | Major | High |
| E-07 | Conductivity ∝ 1/T | 1 | Contradicted | Minor | High |
| F-01 | Previously only microscale | 2 | Cannot Evaluate | Minor | Low |
| F-02 | Strain engineering as a route | 3 | Unsupported | Critical | High |
| F-03 | Harvesting weak high-frequency signals | 3 | Unsupported | Major | High |
| F-04 | Robust against surface degradation | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | He et al., Nat. Commun. 12, 698 (2021) | full_text | confirmed |
| C-002 | Schade et al., PNAS 116, 24475 (2019), read as arXiv | full_text | confirmed |
| C-003 | Makushko et al., Nat. Electron. 7, 207 (2024), read as arXiv | full_text | confirmed |
| C-004 | Ortix et al., Phys. Rev. B 84, 045438 (2011), read as arXiv | full_text | confirmed |
| C-005 | Cavallin et al., Surf. Sci. 646, 72 (2016) | metadata | unverified |
| C-006 | Fauqué et al., arXiv:1209.1312 | full_text | confirmed |
| C-007 | Terashima et al., arXiv:2502.08928 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Note I and Supplementary Figs. 1-15 were not available (not on arXiv; no published version listed).
- Values from figures were read from rendered panels; ratios carry roughly 10-20 % uncertainty, larger for U_xxx.
- Ref. [27] was not read. Refs. [9], [10], [28] were read as preprints. Most Table I sources were not opened.
- Seebeck values are extrapolated from low-temperature S/T on other crystals; the slab's carrier density and mobility are unknown.
- The effective mass 0.2 m_e and the elastic ratio used in A-06 are assumptions.
- The literature search for higher responsivities was brief.
- No source data were available.
