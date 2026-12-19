# Phase 5: Methods deep-dive

## Topic 1: Hall analysis and the capping comparison

**What the paper does.** Single-carrier Hall analysis (Eq. 1) of the same sample before and after 20 nm ALD Al2O3 at 200 C (Fig. 2). Error bars from Hall-slope fits. Low-temperature non-ALD data are explicitly flagged as unreliable (Sec. III p. 5).

**What standard practice requires.** A before/after comparison isolates the change, but ALD combines a thermal step, precursor exposure and a dielectric layer. Separating them needs a control that sees the process without the layer, or C-V data on the stack (P-24). Low-temperature Hall densities in disordered films need the EEI correction to R_H considered [C-001].

**Assessment.** Sound for the observation: the numbers are internally consistent (sigma = e n mu reproduces Fig. 2a at 300 K and 1.7 K), and the caution about the non-ALD channel is good practice. Gap for the mechanism (A-09) and for the low-T density drop (A-04), where the alternatives are not tested. One sample only (P-12).

**Claims affected.** A-04, A-06, A-09

**What would close it.** An anneal-only control; C-V of the gate stack; n_H(T) tested against Arrhenius and ln T forms.

## Topic 2: The WL fitting procedure

**What the paper does.** Linear-SOC ILP fits (Eqs. 3-4) with free A_ILP, B_phi and B_so. Data and model are referenced to Ba = 0.1 T, the window is 0.11 (or 0.12) to 4 T, and the uncertainties are fit standard errors (Figs. 3b, 5a).

**What standard practice requires.** The window should cover the characteristic fields (B_phi, B_so) that the claims rest on. The fitted prefactor and parameter correlations should be reported, residuals shown, and results checked for robustness to the window and reference field (P-19, P-25, P-26, P-28) [C-005].

**Assessment.** Gap. At 1.7 K B_phi (0.013 T) and B_so (0.105 T) both lie at or below the lower edge of the window, and the zero-field reference itself is moved to 0.1 T. With A_ILP free, the curve above 0.1 T constrains B_phi and B_so only through their combined effect on the curvature. The fitted parameters (Lphi > L_so) imply an antilocalization minimum in the excluded window [C-004, C-005], and the paper neither shows it nor discusses it. The fits that are shown match the data closely over the window, and the trends with temperature and gate are visible in the raw curves, so the trends are robust while the absolute values and the SOC parameters are not.

**Claims affected.** B-05, D-02, E-03, E-04, E-06, E-07, E-01

**What would close it.** Data and fits through zero field; a nested comparison with B_so = 0; window and Ba scans; A_ILP and the correlation matrix.

## Topic 3: Regime of validity of the theory

**What the paper does.** It applies 2D perturbative WL (ILP, HLN) and AAK theory to a 15.4 nm film with sheet conductance of about 3.3 e^2/h (Hall bar, 1.7 K) and 1.3-2.5 e^2/h (gated device).

**What standard practice requires.** Perturbative WL and AAK need kF l >> 1, i.e. sigma >> e^2/h. Ref. [26] applies AAK where "conductivity significantly exceeds sigma_q" [C-003]. Dimensionality should be judged against Lphi (WL) and L_T (e-e dephasing) (P-19).

**Assessment.** Gap. kF l is about 1-3, so the theory is at the edge of its validity, and ln(sigma h/e^2) in Eq. (8) is 0.2-0.9, which makes the AAK prediction unstable. With kF = (3 pi^2 n3D)^(1/3) of about 7.5e8 m^-1 (n3D = 2.16e13 cm^-2 / 15.4 nm = 1.4e19 cm^-3), the Fermi wavelength is about 8.4 nm, so several subbands may be occupied in a 15.4 nm film. Single-band 2D relations (D proportional to sigma, kF from n2D) are then approximate. Lphi > t supports 2D WL, as the paper says (C-03).

**Claims affected.** B-05, B-07, D-05, D-07, D-08, E-06

**What would close it.** A statement of kF l and of subband occupation, and a discussion of how far the perturbative formulas can be trusted at g of about 1-3.

## Topic 4: The gated device

**What the paper does.** A separate top-gated device, measured at Vg = 0-4 V, 1.7 K (Fig. 5). Conductivity vs Vg is in Fig. S3 (not supplied).

**What standard practice requires.** Gate leakage, n(Vg) from Hall data or capacitance, hysteresis, and relation to the Hall-bar device (P-20, P-21, P-22, P-31).

**Assessment.** Gap. No leakage, n(Vg) or hysteresis data. The gated device's Lphi at Vg = 0 (48 nm) and its conductance (0.049 mS) differ substantially from the Hall bar (112 nm, about 0.13 mS) without comment. n(Vg) is needed to separate kF from tau_tr in the DP analysis (E-06, E-07). The monotonic, reproducible-looking change of MC with Vg (Fig. 5a) is sound evidence that the gate tunes the channel.

**Claims affected.** D-01 (note only), D-03, E-06, E-07, F-04

**What would close it.** I_g(Vg), Hall n(Vg) at 1.7 K, and up/down gate sweeps.

## Topic 5: Consistency of derived quantities

**What the paper does.** It converts fitted fields to lengths and times by Eq. (5), fits power laws (Eq. 6) and the AAK expression (Eq. 8).

**What standard practice requires.** Derived numbers reproducible from those reported (P-3, P-4).

**Assessment.** Gap in three places. (i) tau_so is 0.70-0.75 of tau_phi (L_so/Lphi)^2 (E-04). (ii) The Eq. (8) prefactor is 4 times that of ref. [26] Eq. (3) [C-003], though it matches ref. [24] Eq. (2) [C-004]. (iii) p = 1.32 is reproduced only by an unweighted fit; weighting by the stated error bars gives 1.21 (B-06). The Hall-derived quantities and the Lphi-D-tau_phi chain are consistent (A-03, A-05, D-03, D-04).

**Claims affected.** B-06, D-07, E-04

**What would close it.** Corrected values or a statement of the conventions.

## Topic 6: Measurement electronics and symmetrization

**What the paper does.** 100 nA at 5.777 Hz with SR860 lock-ins; symmetrization of R_xx and antisymmetrization of R_xy (Supplementary Note 1, missing). It identifies lock-in input impedance (10 MOhm) and out-of-phase signal as artefacts for the non-ALD channel.

**What standard practice requires.** Plotted lock-in output, phase, time constant and excitation-dependence checks (P-18, P-34); raw data (P-11).

**Assessment.** Sound in what is stated: the excitation is low, and the artefact discussion for the high-resistance channel is explicit and leads to an appropriate exclusion. There is not enough detail to judge the rest: the symmetrization note is missing, and no excitation or heating check is shown. For the capped channel (about 7-20 kOhm/sq x 5 squares, i.e. 35-100 kOhm), the 10 MOhm input impedance is not a concern.

**Claims affected.** none (no verdict depends on it)

**What would close it.** Supplementary Note 1; one curve at two excitation currents.

## Topic 7: Angle-dependent measurement

**What the paper does.** A rotator probe at 15-75 deg; replotting against the projected field abs(B cos(theta - theta0)).

**What standard practice requires.** A stated alignment offset and preferably the 0 and 90 deg end points (P-5, P-6).

**Assessment.** Sound with a disclosure gap: theta0 is undefined and the caption does not match the axis label. The collapse is clear.

**Claims affected.** C-02, C-04

**What would close it.** theta0 value and method; a 90 deg sweep.

## Topic 8: Availability and replication

**What the paper does.** Data on request; supplementary notes referred to but not part of the posted PDF; one film, one Hall bar and one gated device.

**What standard practice requires.** Data for the main figures in a repository; the ILP implementation (P-1, P-2); more than one device (P-12, P-30).

**Assessment.** Gap. The headline DP claim, the HLN comparison and the D values are not checkable from the public record.

**Claims affected.** B-04, D-03, E-02, E-07

**What would close it.** Posting the supplementary material and the data/code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | ILP implementation available | not enough detail to tell | Topic 8; Q-1 |
| P-3 | One value per quantity | departs | E-04; Q-12 |
| P-4 | Derived numbers recompute | departs | Topic 5 |
| P-5 | Figures match text | departs | Topic 7; Q-12 |
| P-6 | Control where effect absent | departs | A-08, A-09, C-02, C-04 |
| P-7 | Alternatives tested | departs | A-04, A-06, A-09, B-07, C-04, D-05 |
| P-8 | Independent lines of evidence | departs | C-03 (complies); D-08, E-07 (depart) |
| P-9 | Conclusions matched to results | departs | F-04 |
| P-10 | Processing steps described | not enough detail to tell | Topic 2, Topic 6 |
| P-11 | Raw data available | departs | Topic 6 |
| P-12 | Number of independent devices | departs | Topic 1, Topic 4 |
| P-13 | Uncertainty beyond fit errors | departs | B-05, B-06 |
| P-14 | Scatter vs error bars | departs | B-06 |
| P-15 | Contacts and terminal configuration | not enough detail to tell | Topic 6 |
| P-16 | Hall offset separation | not enough detail to tell | A-03 |
| P-17 | Single-carrier model justified | departs | A-04, Topic 3 |
| P-18 | Excitation dependence | not enough detail to tell | Topic 6 |
| P-19 | WL regime and free parameters | departs | Topic 2, Topic 3 |
| P-20 | Gate-induced density measured | departs | Topic 4 |
| P-21 | Gate leakage | departs | Topic 4 |
| P-22 | Gate hysteresis | not enough detail to tell | Topic 4 |
| P-23 | Growth and thickness details | departs | A-01 |
| P-24 | Capping vs process effect | departs | A-09, Topic 1 |
| P-25 | Parameter correlations | departs | Topic 2 |
| P-26 | Residuals shown | departs | B-04, Topic 2 |
| P-27 | Model-comparison criterion | departs | B-04, E-01 |
| P-28 | Robustness to window and reference | departs | Topic 2 |
| P-29 | How fit uncertainties obtained | complies | Fig. 3(c), 5(b) captions: standard errors of fits |
| P-30 | Device yield and typicality | departs | Topic 8 |
| P-31 | Device-to-device spread explained | departs | D-02, Topic 4 |
| P-32 | Comparison with prior values in same material | departs | F-03, B-06 |
| P-33 | Lock-in input impedance vs source | complies | A-10, Topic 6 |
| P-34 | Lock-in output and phase | not enough detail to tell | Topic 6 |
| P-35 | Sample temperature at 1.7 K in field | not enough detail to tell | not discussed in paper |
| P-36 | DP vs EY test and alpha_R extraction | departs | E-01, E-06, E-07 |
| P-37 | AAK validity and functional form | departs | D-05, D-07 |
| P-38 | L_so vs Lphi consistent with WL sign | departs | B-05, E-03 |

## Effect on verdicts

No verdict changed.
