# Phase 0: Extraction map

Page numbers refer to the PDF supplied (14 pages: main text pp. 1-5, references pp. 5-6, End Matter pp. 6-8, Supplemental Material pp. 9-14, bundled in the same PDF). Values read off plots were measured on renders at 220-400 dpi; the reading uncertainty is given where it matters.

## 1. Bibliographic header

- **Title:** Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions
- **Authors as printed:** D. Rana, O. S. Kurapati, N. Vanjarapu, J. Zhao, J. B. F. Wolters, Y. Liu, P. Krogstrup, A. L. R. Manesco, S. D. Escribano, E. Prada, S. Vaitiekenas
- **Venue / identifier:** arXiv preprint, cond-mat.mes-hall, arXiv:2611.21593v1, submitted 16 Nov 2026 (PDF dated 17 Nov 2026). Landing page opened: https://arxiv.org/abs/2611.21593v1 (arXiv comment: "14 pages 7+5 figures").
- **Version reviewed:** v1, the only version.
- **Publicly available:** yes (arXiv).
- **Notices on the landing page:** none found (no correction, expression of concern or retraction; no published-version link; no ancillary files listed).

## 2. Abstract (verbatim)

"We report phase-sensitive measurements of Josephson junctions formed in InAs nanowires with epitaxial ferromagnetic EuS and superconducting Al shells. Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps. A remanent phase bias persists at zero applied field and depends on magnetic history. Electrostatic gating strongly modifies the magnitude of the phase response, revealing its sensitivity to the transverse electronic structure of the nanowire. Self-consistent electrostatic simulations show that the effective Rashba spin-orbit coupling follows the measured gate-dependent phase response, suggesting its central role in the electrostatic control of the anomalous Josephson phase."

## 3. Figures, tables and equations

**Fig. 1 (p. 2).** (a) SEM of the interferometer: target junction T (InAs/EuS/Al) and nonmagnetic reference R (InAs/Al), gates V_BG (global back gate), V_PG (plunger), V_TG, V_RG. (b),(c) Differential resistance R(I, mu0 H_par) of the target junction, reference depleted, sweeps positive-to-negative and negative-to-positive after polarising at +-200 mT. VBG = 10 V, VPG = -5 V.
- Superconducting window "approximately between mu0 H_par = +-110 mT" in both sweep directions (text p. 2); abrupt changes near +-25 mT.
- Switching current axis runs 0-50 nA; Delta ~ 110 ueV near zero field "roughly half the bulk Al gap" (p. 2, from SM Fig. S3).

**Fig. 2 (p. 2).** (a),(b) R(I, H_perp) at H_par = 40 mT and -25 mT with sinusoidal fits to the switching-current boundary. (c) Extracted relative phase offset phi_0 vs H_par for the two sweep directions, "An arbitrary common phase offset is subtracted". VBG = 10 V, VPG = 5 V.
- Flux period stated mu0 dH_perp ~ 460 uT (text); read from (a): 0.48 +- 0.03 mT, from (b): 0.46 +- 0.03 mT.
- Switching current modulation read: (a) ~3-7 nA; (b) ~4-13 nA.
- Fit: I_SW(H_perp) = A sin(2 pi H_perp/dH_perp + phi_0) + I_0 (text p. 2).
- phi_0 at saturation, read from (c) (axis 2 pi = 6.28 rad, reading +-0.05 pi): negative-field plateau about +1.3 pi (red 1.27 pi, blue 1.13 pi at -40 mT); positive-field plateau about -1.2 to -1.5 pi (red -1.19 pi, blue -1.51 pi at +40 mT). Excursion phi_0(-40 mT) - phi_0(+40 mT): blue branch 2.64 pi, red branch 2.46 pi (+-0.07 pi). (Marker positions re-measured by image analysis in Phase 7; the first reading gave 2.67 and 2.5 pi.)
- Branches at H_par = 0: red +0.40 pi, blue -0.375 pi, separation 0.78 pi (+-0.05 pi). Zero crossings at about +9 mT (red) and -7 mT (blue). Red arrow points toward increasing field, blue toward decreasing.
- No error bars on (c).

**Fig. 3 (p. 3).** (a) delta phi_0 = phi_0(-40 mT) - phi_0(+40 mT) vs V_BG at V_PG = 5 V; insets show I_SW(H_par, H_perp) maps at V_BG = -7 V (colour scale 2-6 nA) and +10 V (10-40 nA). (b) delta phi_0 vs V_PG at V_BG = 10 V. Error bars "combine the propagated phase-fit uncertainties ... with variations arising from the switching-current detection threshold"; target-junction gate adjusted to hold I_R/I_T about constant.
- (a), read (+-0.05 pi): V_BG = -7.5, -5, -2.5, 0, 2.5, 5, 7.5, 10 V: 0.52, 0.70, 1.13, 1.57, 1.82, 2.04, 2.07, 2.14 pi. Text: "delta phi_0 ~ 2 pi at V_BG = 10 V to <~ pi/2 at V_BG = -7 V". Error bars about +-0.03 to 0.05 pi.
- (b), axis runs 2 pi to 2.4 pi; read V_PG = -5, -2.5, 0, 2.5, 5 V: 2.34, 2.30, 2.24, 2.14, 2.13 pi (+-0.03 pi); error bars about +-0.03 to 0.05 pi.

**Fig. 4 (p. 3).** (a) Calculated effective Rashba coupling alpha (colour scale 6-12 meV nm) vs V_BG (-1.6 to 0 V) and V_PG (-1 to 0 V), for the inferred shell orientation. (b)-(d) LDOS maps of the cross section at three marked gate settings with alpha = 7.1, 8.5, 10.3 meV nm; 30 nm scale bar. Map shows stepped, banded structure with a horizontal discontinuity near V_PG = -0.6 V. Text: gate scales "not intended to match experiment quantitatively".

**Fig. 5 (End Matter, p. 6).** (a) I_SW(H_perp, H_D) at H_par = 0 after an axial excursion H_D (-50 to +50 mT). (b) phi_0^- - phi_0^+ vs mu0 H_D, VBG = 10 V, VPG = 5 V; protocol inset: saturate at H_S = 200 mT, excursion, return to zero. Read (+-0.03 pi): H_D = 1, 5, 10, 20, 30, 40, 50, 60 mT: 0.05, 0.01, 0.20, 0.31, 0.38, 0.42, 0.39, 0.41 pi; error bars about +-0.03 pi. Saturates near 0.4 pi (1.3 rad).

**Fig. 6 (p. 6).** (a) |V| vs |I| for repeated sweeps at H = 0; (b) switching-current histograms. I_SW^+ about 5 nA (histogram peak 5.0 nA), |I_SW^-| about 8 nA (peak 7.8 nA); eta = (I+ - |I-|)/(I+ + |I-|) = (-21 +- 2)% (Appendix B). Recomputed: (5.0 - 7.8)/12.8 = -22%; (5 - 8)/13 = -23%. VBG = 10 V, VPG = 5 V.

**Fig. 7 and Appendix C equations (pp. 7-8).** Two-transverse-mode Rashba strip model: H_R = alpha(k_x sigma_y + k_y sigma_x); tight-binding h^(r)_nm(q); BdG-Nambu extension; free energy F(phi)-F(0) = -(1/2 pi) integral Re log det[M(i omega, phi) M^-1(i omega, 0)] d omega; phi_0 = argmin F. Parameters: W = 100 nm, Delta = 0.2 meV, mu_S = 10 meV, mu_N = 2 meV, alpha = 25 meV nm, L_N = 100 nm, B_N = B_S = (0.1, 0.1, 0) meV. (a) band structure; (b) F - F_min up to about 6 ueV with minimum at phi_0 = -0.12 pi; (c) |phi_0|/pi vs alpha (5-25 meV nm) for W = 20-100 nm on a log axis: at W = 100 nm about 0.01 (alpha = 5) rising to about 0.12 (alpha = 25), roughly alpha^1.5; at W = 20 nm 1e-4 to 1e-3. Text: setting mu_S = mu_N reduces phi_0 from -0.12 pi to -0.02 pi.

**Fig. S1 (p. 9).** Micrographs of target (T) and reference (R) wires after etching, shell orientation inset.
**Fig. S2 (p. 10).** Device 2: (a) phi_0(H_par) both sweeps, axis +-pi, branches separated at zero field by about 0.8 pi (+0.40 and -0.40 pi); (b) delta phi_0 vs V_BG (V_PG = 5 V): two points, about 0.91 pi (-7 V) and 1.13 pi (10 V); (c) delta phi_0 vs V_PG at V_BG = 5 V: two points, about 0.73 pi (-5 V) and 0.99 pi (5 V). Dashed lines "guides to the eye"; error bars at most about 0.02 pi (a small bar visible at -5 V in c). (Values corrected in Phase 7 from 500 dpi renders.)
**Fig. S3 (p. 10).** MAR peaks n = 2-5 of averaged R(V) for five axial fields about zero; |V_n| = 2 Delta/(e n); fit Delta = (110 +- 3) ueV.
**Fig. S4 (p. 11).** Tunnelling device (normal lead, short junction, top tunnel gate), same growth batch; line cut shows peaks near V_SD = +-120 uV. Legend lists InAs, Al, Ti/Au (no EuS entry).
**Fig. S5 (p. 12).** Calculated h_ex (60-140 ueV), Delta (100-230 ueV), alpha (6-12 meV nm) maps. Three marked points (b)->(c)->(d): h_ex 97 -> 83 -> 79 ueV; Delta 190 -> 140 -> 170 ueV; alpha 7.1 -> 8.5 -> 10.3 meV nm.
**Table I (p. 12).** Simulation parameters, e.g. InAs width 80 nm, Al width 10 nm, EuS width 4 nm (experiment: ~100 nm wire, Al ~20 nm, EuS 2 nm), h_ex(EuS) 0.1 eV, Delta(Al) 0.23 meV, T = 10 mK.
**Eqs. S1-S5 (pp. 11-12).** Nambu Hamiltonian of the cross section; Rashba alpha_R(r) = (e P_fit^2/3)[1/Delta_g^2 - 1/(Delta_g + Delta_so)^2] grad(phi) (S3); Poisson equation with Thomas-Fermi mobile charge (S4, S5).

## 4. Methods (as stated)

Samples and device (pp. 1, 9):
- InAs nanowires, MBE VLS growth, ~100 nm diameter, ~10 um long; 2 nm EuS on two facets (180 C, 45 degree tilt), then Al (< -30 C, 27 degree beam angle) on three facets, ~20 nm on the central facet; EuS and Al overlap on one facet (p. 1, p. 9).
- Reference wire: thinner Al (7 nm), no EuS (p. 1).
- Wires placed adjacent on doped Si/SiOx; joined at both ends by ex situ Al contacts (200 nm) to form the loop; junctions by wet etch (TMAH, 50 C, 23 s) of ~100 nm of Al leaving EuS; Ar plasma clean; Ti/Au gates (5/150 nm) on 13 nm HfOx; plunger gates side and top; global back gate (p. 1, p. 9).
- Main text: one representative device (device 1); device 2 in SM.
- Measurements: dc and ac lock-in (0.5 nA at 19.5 Hz), I-V converter gain 1e6, preamp gain 1e3, filtering (65 kHz cutoff), dilution refrigerator, vector magnet (1,1,6) T, base temperature about 20 mK (p. 1, p. 9).
- Procedure: polarise target wire at +-200 mT; asymmetric SQUID with I_SW^R > I_SW^T; sinusoidal fit of switching-current boundary; delta phi_0 defined between +-40 mT along the same sweep direction; correction of H_perp axis for ~1 degree out-of-plane misalignment (SM p. 9); target-junction gate adjusted to hold I_R/I_T about constant when changing back gate or plunger gate.
- Diode measurement: repeated dc I-V at H = 0, offsets corrected "following the procedure described in Ref. [44]".
- Simulations: Poisson with Thomas-Fermi charge, BdG cross-section Hamiltonian, LDOS-weighted averages of alpha, Delta, h_ex; effective two-mode Rashba strip model with embedded Matsubara formulation.

Stated sample sizes: two devices; Fig. 6 histograms of repeated sweeps (counts per bin up to about 20); "20 repetitions" not stated for this paper.

Not stated, that a reader would need:
- How the ~1 degree misalignment was determined, with what uncertainty, and whether it was applied to Figs. 2 and 3 identically; whether H_perp in Fig. 2(a),(b) is corrected.
- Whether the target and reference phases are separated: the reference junction's own response to axial field and to the global back gate; the loop area and inductance (screening parameter).
- Field sweep rate and step, waiting time, number of repeated sweeps, thermal history; whether H_par = 0 states in Fig. 5 and Fig. 6 were prepared by the same protocol; stability of the remanent state in time.
- How delta phi_0 values beyond 2 pi were unwrapped; fit window and switching-current threshold criterion.
- Preparation of the zero-field state for the diode measurement (which field history) and the origin of the +-2% uncertainty in eta; any control on the nonmagnetic reference junction.
- The gate-compensation settings (target-gate voltage used at each point of Fig. 3) and the I_R/I_T values achieved.
- Whether the tunnelling device in Fig. S4 contains EuS.
- Details of the simulation (mesh, convergence, surface-charge value choices); the simulated geometry is scaled; the link from the calculated lead alpha to the junction region.

## 5. Supplementary material

Supplied: the Supplemental Material (pp. 9-14, in the same PDF): sample preparation, measurements, Fig. S1 (shell orientation), device 2 (Fig. S2), subgap transport and spectroscopy (Figs. S3, S4), simulations (Fig. S5, Table I), anomalous-phase calculation details. Looked for separately: arXiv ancillary files (none listed on the landing page); no published version exists.
Referred to but not available: the "Supplemental Material [45]" text mentions "Numerical integration and phase-reconstruction details" and the cross-coupling correction "as detailed in the Supplemental Material"; the SM gives only one sentence on the cross-coupling correction (p. 9) and no details of how the angle was determined. Raw data and code are not supplied.

## 6. Data and code availability

No data or code availability statement found in the paper or SM.

## 7. Headline claims

1. Continuous, hysteretic anomalous phase shift of the ferromagnetic hybrid junction under axial field sweeps, measured with an interferometer (abstract; Fig. 2c). Tier 2.
2. A remanent phase bias persists at zero field and depends on magnetic history; it can be programmed ("Josephson phase battery") (abstract; Fig. 2c, Fig. 5). Tier 2.
3. Electrostatic gating strongly modifies the magnitude of the phase response (Fig. 3, S2). Tier 2.
4. The gate dependence reveals sensitivity to the transverse electronic structure of the nanowire (abstract; Figs. 3, 4, 7). Tier 2.
5. Self-consistent electrostatic simulations show that the effective Rashba coupling follows the measured gate-dependent phase response (Fig. 4, S5). Tier 2.
6. Rashba spin-orbit coupling plays a central role in the electrostatic control (abstract; p. 4). Tier 2.
7. A field-free Josephson diode effect (eta = -21%) in the isolated target junction is independent evidence for intrinsic symmetry breaking (p. 3, Fig. 6, conclusion). Tier 2.
8. The work goes beyond discrete 0-pi switching (p. 1, p. 2). Tier 2 (novelty).
9. These results establish ferromagnetic hybrid nanowires as a platform for magnetically programmable and electrostatically tunable Josephson phase biases (p. 1, conclusion). Tier 2.
10. In an effective multichannel Rashba model the anomalous phase grows with spin-orbit coupling and width (p. 4, Fig. 7). Tier 1.

## 8. Open questions

- Q-1 (pp. 2-3, Fig. 2c vs Fig. 3): phi_0(-40 mT) - phi_0(+40 mT) reads 2.5-2.65 pi in Fig. 2c, but 2.13-2.14 pi in Fig. 3a,b at the same nominal V_BG = 10 V, V_PG = 5 V (text: "approximately 2 pi"). Which is right, and why do they differ?
- Q-2 (p. 2, SM p. 9): how was the ~1 degree cross-coupling determined, to what uncertainty? 1 degree over +-40 mT is 1.4 mT, about 3 flux periods, larger than the total excursion in Fig. 2c.
- Q-3 (p. 2): is the interference-pattern shift the phase of the target junction alone? Are flux from the EuS stray field, trapped vortices in the Al after +-200 mT polarisation at ~1 degree tilt, and the reference junction's own axial-field and back-gate response excluded? No nonmagnetic control interferometer is shown.
- Q-4 (p. 6 vs p. 2): remanent difference phi_0^- - phi_0^+ saturates at about 0.42 pi in Fig. 5b but the branches at H = 0 in Fig. 2c differ by about 0.78 pi, at the same V_BG and V_PG.
- Q-5 (p. 2): phi_0 is only defined relative to an arbitrary common offset; is a nonzero absolute phase bias at zero field established, or only a difference between branches?
- Q-6 (p. 3): the back gate also acts on the reference wire; compensation uses only the target gate; the I_SW scale changes from 10-40 nA to 2-6 nA between V_BG = 10 and -7 V. Is I_R/I_T really constant, and is the reference junction's contribution to delta phi_0 constant?
- Q-7 (p. 3, Fig. 3b; SM Fig. S2): the plunger-gate effect in device 1 is 0.21 pi over 10 V; device 2's gate dependences rest on two points each with only small error bars, and the plunger trend is opposite.
- Q-8 (p. 7, Fig. 7c; p. 2): the effective model gives |phi_0| of about 0.01-0.12 pi, while the measured excursion is 2.1-2.65 pi; not discussed.
- Q-9 (SM p. 5, Fig. S5): h_ex decreases with V_BG (opposite to the measured trend), Delta is non-monotonic, alpha rises 7.1 -> 10.3 meV nm (45%) while the measured delta phi_0 changes about fourfold; simulated gate voltages (-1.6 to 0 V) differ from experimental (-7 to 10 V).
- Q-10 (p. 8): the model needs an exchange component along y (transverse), while the experiment sweeps the axial field; the noncollinearity is attributed to [43,44] but not shown for this device.
- Q-11 (p. 6): how was the zero-field state prepared for the diode measurement, does eta change sign on reversing the magnetisation, and what does the nonmagnetic reference junction give? Ref. [44] reports that reversing the global magnetisation does not invert the diode polarity.
- Q-12 (p. 2, SM p. 11): the Delta ~ 110 ueV "highlights magnetic proximity"; the tunnelling device with peaks at +-120 uV has no EuS in its legend; is there a comparison without EuS?
- Q-13 (p. 3, SM p. 11): main text says "coupled Schrodinger-Poisson equations"; SM describes Poisson with Thomas-Fermi charge and a BdG step. Which was done?
- Q-14 (pp. 2-3): the fits assume a sinusoidal current-phase relation, but the paper invokes higher harmonics for the diode effect; Fig. 2b looks skewed. How large is the bias on phi_0?
- Q-15 (p. 4): the alpha shown (Fig. 4) is for the proximitized leads next to the junction; the junction region itself has the Al removed. Is the lead alpha the relevant quantity?
- Q-16: no data or code availability statement.
- Q-17 (reference list): ref. [44] is cited as "Voltage-tunable field-free Josephson diode"; this is the title of arXiv v1, and v2 is titled "Voltage-tunable Josephson diode at zero applied field" (checked in Phase 7; not an error).
