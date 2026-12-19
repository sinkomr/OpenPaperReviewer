# Phase 0: Extraction

Page convention: "p. N" is the printed page of the main text (PDF pp. 1–8, which includes the End Matter on pp. 6–8). "SM p. N" is the printed page of the Supplemental Material, which is appended to the same PDF (PDF pp. 9–14). The PDF was read as text (`pdftotext`) and every figure page was viewed as an image.

## 1. Bibliographic header

- **Title:** Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions
- **Authors as printed:** D. Rana, O. S. Kurapati, N. Vanjarapu, J. Zhao, J. B. F. Wolters, Y. Liu, P. Krogstrup, A. L. R. Manesco, S. D. Escribano, E. Prada, S. Vaitiekėnas
- **Venue:** arXiv preprint, cond-mat.mes-hall; "14 pages 7+5 figures" (arXiv comments); no journal reference given.
- **Identifier:** arXiv:2611.21593 (arXiv-issued DOI 10.48550/arXiv.2611.21593)
- **Version reviewed:** v1, submitted 16 Nov 2026, PDF dated 17 November 2026 (read on 2026-12-16)
- **Publicly available:** yes (https://arxiv.org/abs/2611.21593v1)
- **Notices on the paper:** the arXiv abstract page (https://arxiv.org/abs/2611.21593v1) shows no correction, expression of concern, withdrawal or retraction, and no journal reference. A web search for the title found only the arXiv record; no published version was found.

## 2. Abstract (verbatim)

"We report phase-sensitive measurements of Josephson junctions formed in InAs nanowires with epitaxial ferromagnetic EuS and superconducting Al shells. Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps. A remanent phase bias persists at zero applied field and depends on magnetic history. Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire. Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response, suggesting its central role in the electrostatic control of the anomalous Josephson phase."

Sentences are numbered Abstract 1–5 in the order above.

## 3. Figures, tables and equations

Readings from plots carry the reading uncertainty the axes allow (about ±0.1π on the phase axes, ±5 mT on field axes).

**Fig. 1 (p. 2).** (a) SEM of the interferometer: target (T) InAs/EuS/Al junction and nonmagnetic reference (R) InAs/Al junction, gates V_BG, V_PG, V_TG, V_RG. (b), (c) dV/dI of the target junction vs I and μ0H∥, reference depleted; field swept positive→negative (b) and negative→positive (c) after polarising at ±200 mT. V_BG = 10 V, V_PG = −5 V (caption). Text values: superconducting window about ±110 mT for both sweep directions; abrupt changes near ±25 mT; Δ ≈ 110 μeV "roughly half the bulk Al gap" (p. 2, text citing [45]). Current axis 0–50 nA.

**Fig. 2 (p. 2).** (a), (b) dV/dI vs I and μ0H⊥ at μ0H∥ = 40 mT and −25 mT with sinusoidal fits (white dashed) to the switching-current boundary. (c) Extracted φ0 vs H∥ for the two sweep directions, arbitrary common offset subtracted; V_BG = 10 V, V_PG = 5 V. Text values: flux period μ0δH⊥ ≈ 460 μT (one flux quantum); fit I_SW(H⊥) = A sin(2πH⊥/δH⊥ + φ0) + I0; I_SW^R > I_SW^T. Read from (c) in Phase 7 against the ±2π frame and the −40, 0, 40 mT ticks (±0.05π): markers every 5 mT from about −65 to +65 mT (about 27 per branch); φ0 ≈ +1.25π (red) and +1.1π (blue) at −40 mT, ≈ −1.2π (red) and −1.5π (blue) at +40 mT, so δφ0 from (c) is about 2.4π (red) or 2.6π (blue); plateaus near +1.35π on the left and −1.3π (red) or −1.4 to −1.5π (blue) on the right; the branches cross zero phase near +8 and −8 mT and are separated at H∥ = 0 by about 0.77π (markers at about ±0.39π). Data points carry no error bars. No uncorrected (raw) version of (c) is shown.

**Fig. 3 (p. 3).** (a) δφ0 = φ0(−40 mT) − φ0(40 mT) vs V_BG at V_PG = 5 V, eight points, with two I_SW(H∥, H⊥) map insets (V_BG = −7 V and 10 V). Read: 0.5π (−7 V), 0.7π (−5 V), 1.1π (−2.5 V), 1.6π (0 V), 1.8π (2.5 V), 2.0π (5 V), 2.1π (7.5 V), 2.1π (10 V), each ±0.1π (Phase 7 reading: 0.52π, 0.70π, 1.14π, 1.58π, 1.83π, 2.05π, 2.09π, 2.15π); text: "δφ0 ≈ 2π at V_BG = 10 V to ≲ π/2 at V_BG = −7 V". Error bars are small. (b) δφ0 vs V_PG at V_BG = 10 V, five points, y-axis only from 2π to 2.4π: about 2.34π (−5 V), 2.30π (−2.5 V), 2.24π (0 V), 2.15π (2.5 V), 2.13π (5 V) (±0.03π; Phase 7 reading), a span of about 0.2π. Caption: target junction gate adjusted to keep I_SW^R/I_SW^T approximately constant; error bars combine fit uncertainty at ±40 mT with the detection-threshold variation.

**Fig. 4 (p. 3).** (a) Calculated effective Rashba α (6–12 meV nm colour scale) vs simulated V_BG (−1.5 to 0 V) and V_PG (−1 to 0 V); three marked points: 7.1 (V_BG ≈ −1.4 V, V_PG ≈ −0.15 V), 8.5 (V_BG ≈ −0.4 V, V_PG ≈ −0.15 V), 10.3 (V_BG ≈ −0.4 V, V_PG ≈ −0.8 V) (marker positions as read in Phase 7, ±0.05 V). α is an LDOS-weighted average of the transverse Rashba components over the cross-section of the proximitized leads. (b)–(d) LDOS maps at the three marked points. Text: simulated geometry "scaled down", "calculated gate-voltage scales are not intended to match experiment quantitatively" (p. 4).

**Fig. 5 (p. 6, End Matter).** (a) I_SW vs H⊥ and preceding excursion field H_D (measured at H∥ = 0). (b) φ0⁻ − φ0⁺ vs μ0H_D (0–60 mT): rises from about 0 at H_D ≈ 1–5 mT to about 0.2π at 10 mT, 0.31π at 20 mT and 0.38–0.42π (±0.03π) at H_D ≥ 30 mT, with one lower point near 50 mT; error bars about ±0.02π; the inset sketches the protocol (saturate at 200 mT, go to H_D⁻, return to 0, go to H_D⁺, return to 0). V_BG = 10 V, V_PG = 5 V.

**Fig. 6 (p. 6).** (a) |V| vs |I| for repeated dc sweeps of both polarities at zero field. (b) Histograms of I_SW⁺ (≈ 5.0–5.5 nA) and |I_SW⁻| (≈ 7.5–8.0 nA). Text: I_SW⁺ ≈ 5 nA, |I_SW⁻| ≈ 8 nA, η = (I⁺ − |I⁻|)/(I⁺ + |I⁻|) = (−21 ± 2)%. Corrected for instrumental offsets "following the procedure described in Ref. [44]".

**Fig. 7 (p. 7) and Eq. (End Matter, p. 7).** Two-mode Rashba nanowire model (W = 100 nm, Δ = 0.2 meV, μS = 10 meV, μN = 2 meV, α = 25 meV nm, L_N = 100 nm, B_N = B_S = (0.1, 0.1, 0) meV). (a) band structure; (b) F(φ) − F_min with minimum at φ0 ≈ −0.12π (≈ −0.38 rad); (c) |φ0|/π vs α (5–25 meV nm) for W = 20–100 nm, on a log axis from 1e-4 to 1e-1: at W = 100 nm roughly 3×10⁻⁴ at α = 5 meV nm rising to 0.1 at 25 meV nm; at W = 20 nm about 1×10⁻⁴ to 2.5×10⁻⁴. Text (p. 8): setting μS = μN reduces φ0 from about −0.12π to −0.02π. Free-energy formula F(φ) − F(0) = −(1/2π)∫₀^∞ dω Re log det[M(iω,φ)M⁻¹(iω,0)].

**Fig. S1 (SM p. 1).** SEMs of the target/reference wires after etching and the ≈100 nm etched junction; inset: inferred shell orientation relative to the gates.

**Fig. S2 (SM p. 2).** Device 2. (a) φ0 vs H∥, two sweep branches separated at zero field, φ0 spanning about ±0.8π. (b) δφ0 vs V_BG at V_PG = 5 V: two points (−7 V and 10 V), read about 0.9π and 1.1π, joined by a dashed guide line. (c) δφ0 vs V_PG at V_BG = 5 V: two points (−5 V and 5 V), read about 0.8π and 1.0π, dashed guide line. No error bars. (Caption of (a) says V_BG = 10 V, V_PG = 5 V.)

**Fig. S3 (SM p. 2).** (a) R vs V averaged over five axial-field values near zero, peaks assigned to MAR orders n = 2–5. (b) |V_n| vs 1/n, fit |V_n| = 2Δ/(en): Δ ≃ (110 ± 3) μeV. Text: "Additional peaks deviating from the MAR sequence may originate from subgap structure in the leads or localized states within the junction".

**Fig. S4 (SM p. 3).** Separate tunnelling device (nanowire "from the same growth batch", normal-metal lead): G(V_SD, V_C) and a line cut with conductance peaks near V_SD = ±120 μV.

**Fig. S5 (SM p. 4).** Calculated h_ex (60–140 μeV; 97 → 83 → 79 at the three marked points), Δ (100–230 μeV; 190 → 140 → 170), α (6–12 meV nm; 7.1 → 8.5 → 10.3) vs V_BG, V_PG. Text: "Increasing VBG reduces the calculated hex [Fig. S5(a)], opposite to the measured trend in δφ0". The horizontal stripe near V_PG ≈ −0.6 V is dark in α and bright in h_ex and Δ.

**Table I (SM p. 4).** Simulation parameters: InAs width 80 nm, Al 10 nm (+2 nm oxide), EuS 4 nm (experiment: 100 nm wire, Al 20 nm, EuS 2 nm), m_eff(InAs) = 0.023 m0, Δ_Al = 0.23 meV, h_ex(EuS) = 0.1 eV, ρ_surf = 2×10⁻³ e/nm³, HfO2 12 nm (experiment 13 nm).

**Equations.** SM Eq. (S1) BdG Hamiltonian with Rashba term, h_ex σx τ0 (exchange along x only) and Δ σ0 τx; (S3) α_R(r) = (eP_fit²/3)[1/Δg² − 1/(Δg + Δso)²] ∇φ(r); (S4) Poisson equation; (S5) Thomas–Fermi mobile charge. End Matter: Rashba H_R = α(k_x σ_y + k_y σ_x), tight-binding h_nm^(r)(q), Nambu structure, free-energy formula above.

**Quantities computed from the paper's own numbers (for later phases):** loop area from δH⊥ = 460 μT: A = Φ0/δH⊥ = 2.07×10⁻¹⁵ Wb / 4.6×10⁻⁴ T ≈ 4.5 μm². Flux cross-talk from the stated ≈1° misalignment, taking the loop plane as the chip plane: 40 mT × sin 1° = 0.70 mT ≈ 1.5 flux periods at +40 mT; over the 80 mT between −40 and +40 mT, 1.40 mT ≈ 3.0 periods ≈ 19 rad ≈ 6.1π. Diode efficiency from the stated currents: (5 − 8)/(5 + 8) = −23%; from the histogram centres (about 5.1 and 7.8 nA) −21% (Phase 7 reading of the bin counts of Fig. 6b: means about 5.17 and 7.80 nA, η ≈ −20%). Remanent branch separation in equivalent perpendicular field: 0.4π (Fig. 5b) is 0.2 period ≈ 92 μT, and 0.77π (Fig. 2c, zero field) is 0.385 period ≈ 177 μT.

## 4. Methods

Stated, with pages:

- Devices: InAs nanowire (hexagonal, about 100 nm diameter, about 10 μm long; SM p. 1) with 2 nm EuS on two facets and about 20 nm Al on three facets, overlapping on one facet (p. 1; SM p. 1). Reference wire: 7 nm Al, no EuS (p. 1). Two nanowires placed side by side on doped Si/SiOx, joined at both ends by ex situ Al contacts (200 nm Al; SM p. 1). Junctions: about 100 nm of Al shell etched (10 mN TMAH, 50 °C, 23 s), EuS left (SM p. 1). Ti/Au junction gates on 13 nm HfOx; plunger gates; global back gate (p. 1; SM p. 1).
- Measurement: dilution refrigerator, three-axis (1, 1, 6) T vector magnet, base temperature about 20 mK; four-terminal ac lock-in, 0.5 nA at 19.5 Hz; dc I–V with I–V converter gain 10⁶ and preamp gain 10³; RC/rf filters with 65 kHz cutoff (SM p. 1).
- Field protocol: polarise at μ0H∥ = ±200 mT before each measurement (p. 2); sweeps at fixed H∥ of H⊥ to get interference patterns (p. 2); in-plane field aligned with the wire axis (SM p. 1); H⊥ axis "corrected for geometric cross-talk arising from an approximately 1° out-of-plane misalignment" (SM p. 1); H∥ and H⊥ cross-coupling correction (p. 3).
- Phase extraction: sinusoidal fit of the I_SW(H⊥) boundary, I_SW = A sin(2πH⊥/δH⊥ + φ0) + I0; asymmetric interferometer with I_SW^R > I_SW^T (p. 2).
- Gate scans: target junction gate adjusted to hold I_SW^R/I_SW^T approximately constant (p. 3).
- Gap: MAR peaks n = 2–5 fitted to 2Δ/(en) (SM p. 2); separate tunnelling device (SM p. 3).
- Diode: repeated dc I–V sweeps, offsets corrected per Ref. [44]; mean switching currents (p. 6).
- Simulations: Schrödinger–Poisson, Thomas–Fermi, BdG in the (y, z) cross-section with translational invariance along x; Rashba α only in InAs from the local field (S3); piecewise-constant parameters; surface-shell disorder included; geometry scaled down (SM pp. 3–5). Effective model: two hard-wall transverse modes, embedded Matsubara free energy, φ0 = arg min F (p. 7; SM p. 5).
- Sample sizes: device 1 (main text), device 2 (SM p. 2); the tunnelling device is a third sample.

Not stated:

- How the "geometric cross-talk" correction is determined (angle, how measured, uncertainty), and whether the data in Figs. 2 and 3 are shown before or after it.
- Which switching-current polarity (I⁺ or |I⁻|) and which detection threshold define I_SW in the interference patterns, and whether patterns were compared for both polarities (the paper reports a 21% diode asymmetry on the target junction).
- A control measurement of the interference pattern against H∥ with a nonmagnetic target (for example the reference junction opened and the target depleted).
- How the phase is unwrapped across the 2π range and across gate settings.
- The ratio I_SW^R/I_SW^T at each point, the reference junction's depletion level during the diode measurement, and the critical-current and normal-resistance values of the target junction.
- Which sweep direction and which sign of φ0 define "φ0(−40 mT) − φ0(40 mT)" for each gate setting, and how many repeated sweeps or cooldowns were measured.
- Whether the gate dependence in Fig. 3 was measured in a single thermal cycle and whether the magnetic state was reset (polarised) before each gate setting.
- EuS magnetic characterisation of these devices (coercive field, domain state, direction of magnetisation), and the actual junction geometry of the EuS in the etched region.
- Simulation: the Fermi-level reference and doping used to map simulated to measured voltages; how the simulated cross-section's α is related to the junction region; convergence tests; the cross-section orientation used for device 1 (only an inferred sketch).
- Exchange direction used in the simulation (S1 has h_ex along x only) versus the transverse exchange component the effective model requires.

## 5. Supplementary material

Supplied (appended to the arXiv PDF, SM pp. 1–6): sample preparation, measurement details, shell orientation, device-2 data (Fig. S2), subgap transport and tunnelling spectroscopy (Figs. S3, S4), electrostatic simulation description and results (Fig. S5, Table I), phase-calculation details, references.

Referred to in the main text and not supplied in full: the procedure for the "geometric cross-coupling" correction ("as detailed in the Supplemental Material", p. 3) — the SM has only two sentences on it (SM p. 1); "Numerical integration and phase-reconstruction details are provided in the Supplemental Material" (p. 7) — SM p. 5 has a short description only; the "procedure described in Ref. [44]" for the diode offsets (external). No ancillary files exist on the arXiv record (the ancillary-file listing returned 404; the abstract page lists none) and no published version was found.

## 6. Data and code availability

The paper has no data- or code-availability statement; the simulation package is cited as Zenodo software [6] in the SM (doi 10.5281/zenodo.3974288).

## 7. Headline claims

1. The interferometer measurements show "a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps" (abstract; Fig. 2c; p. 2). Tier 2.
2. The shift evolves continuously, "in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals" (p. 2); novelty claim "we go beyond discrete 0–π switching" (p. 1). Tier 2.
3. "A remanent phase bias persists at zero applied field and depends on magnetic history" (abstract; Fig. 2c, Fig. 5). Tier 2.
4. The remanent bias can be programmed and the junction "operates as a programmable Josephson phase battery" (p. 2, p. 6, p. 4 conclusion). Tier 2.
5. "Electrostatic gating strongly modifies the magnitude of the phase response" (abstract; Fig. 3; δφ0 ≈ 2π → ≲ π/2 with V_BG). Tier 2.
6. The gating "reveal[s] its sensitivity to the transverse electronic structure of the nanowire" (abstract; p. 3). Tier 2.
7. "Self-consistent electrostatic simulations show that the effective Rashba spin–orbit coupling follows the measured gate-dependent phase response" (abstract; Fig. 4, Fig. S5). Tier 2.
8. This suggests "its central role in the electrostatic control of the anomalous Josephson phase" (abstract; p. 4). Tier 3 (an interpretation that must exclude other gate-dependent quantities).
9. The zero-field diode efficiency of −21% in the isolated target junction is "independent evidence for intrinsic symmetry breaking" (p. 3; p. 4; End Matter). Tier 2.
10. "These results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases" (p. 1, p. 4). Tier 2.

## 8. Open questions

- Q-1. The paper corrects the H⊥ axis for an "approximately 1°" out-of-plane misalignment (SM p. 1). At 1° this cross-talk is about 19 rad (≈6.1π) over the ±40 mT window, about three times the reported δφ0 ≈ 2π. How was the angle determined, with what uncertainty, and how much of Fig. 2c's shape and size depends on the correction? (p. 3; SM p. 1)
- Q-2. Is there a control showing zero phase shift versus H∥ with a nonmagnetic target (for example the reference junction as the probed junction, or a nonmagnetic interferometer)? (Fig. 2, p. 2)
- Q-3. How do the EuS stray fields thread the interferometer loop, and is the pattern shift separated from a flux offset caused by the magnetised wire? The text names stray-field orbital effects as a possible contribution (p. 3) but does not estimate them. (Fig. 2c; p. 3)
- Q-4. The fit uses a pure sinusoid, but the paper itself reports a 21% diode asymmetry that, per its own cited theory, needs higher harmonics. Does the phase of the first harmonic equal φ0 here, and is the phase the same when taken from I⁺ and from |I⁻| patterns? Which polarity is used? (p. 2; p. 3; Fig. 6)
- Q-5. The data in Fig. 2c and Fig. 3 carry no stated uncertainty for φ0 in Fig. 2c, and the V_PG trend in Fig. 3b (about 0.2π across 10 V, y-axis truncated to 2π–2.4π) is small against the stated error bars at some points. Is the V_PG trend significant? (Fig. 3b, p. 3)
- Q-6. Device 2 (SM p. 2) shows δφ0 of about 0.9π–1.1π for V_BG from −7 V to 10 V, against 0.5π–2.1π in device 1, and two points per gate scan with a guide line. Is the "consistent" back-gate response quantitative, and how many points support the trend? (Fig. S2b)
- Q-7. In device 2 the plunger-gate response has the opposite sign to device 1 (SM p. 2). The simulations cover only device 1's orientation; the device-2 reversal is explained qualitatively. Does the Rashba model predict the sign for device 2 when run? (SM p. 2; Fig. 4)
- Q-8. The calculated exchange field decreases with V_BG, "opposite to the measured trend in δφ0" (SM p. 4), and Δ also changes; why is α, and not another gate-dependent quantity (h_ex, Δ, hybridisation, subband count, junction transparency), singled out? (SM p. 4)
- Q-9. The effective model (End Matter) requires an exchange component along y, while the field is applied along the wire axis and the simulation exchange is along x (S1). Which magnetisation component produces the measured φ0, and does it vary with the gate? (p. 7; SM Eq. S1)
- Q-10. The model's calculated |φ0| is 0.12π at α = 25 meV nm and 10⁻³–10⁻² π at α ≈ 10 meV nm (Fig. 7c), against a measured δφ0 ≈ 2π and Fig. 4's α of 6–12 meV nm. Is a model whose φ0 is one to three orders of magnitude smaller than the measurement evidence for the same mechanism? (Fig. 7c; Fig. 3a; Fig. 4a)
- Q-11. The simulated gate voltages are −1.5 V to 0 V and the experimental ones −7 V to +10 V (Fig. 4a; Fig. 3); the simulated geometry has EuS 4 nm and Al 10 nm, against 2 nm and 20 nm. How is the correspondence of "trends" established if the voltage mapping is not? (SM Table I; p. 4)
- Q-12. How is δφ0 = 2π identified as such, and not as 0, given that interference patterns are periodic in 2π? How is the phase tracked through the sweep and between gate settings? (p. 3)
- Q-13. "roughly half the bulk Al gap": the bulk Al gap is about 0.18 meV (recollection), and the simulation uses 0.23 meV for the shell (SM Table I); 110 μeV is 0.5–0.6 of either. Is the reduction due to magnetic proximity or to shell thickness, disorder or the ex situ contacts? The MAR assignment uses four peaks (n = 2–5) and the tunnelling device is a different wire. (p. 2; SM p. 2–3)
- Q-14. Is the reference junction fully depleted in the diode measurement, and does a residual reference supercurrent make the interferometer itself the source of the nonreciprocity? The text says the diode cannot arise from interference between two reciprocal junctions, but gives no reference-junction I_SW. (p. 3; End Matter App. B)
- Q-15. The quoted uncertainty η = (−21 ± 2)% is not derived in the text; the spread of the histograms looks smaller than 2 percentage points. How was it obtained? (Fig. 6, p. 6)
- Q-16. The phase-battery claim rests on one remanent state of one junction inside a loop (Fig. 5b). Is there a demonstration of a phase bias being applied to a circuit, retention over time, or cycling reproducibility? (p. 6)
- Q-17. Is the Fig. 2c shape independent of the preceding thermal cycle and of the number of sweeps? No repeat measurements are shown. (Fig. 2c)
- Q-18. Does the paper contain text addressed to a reviewer or an AI system? None found.
