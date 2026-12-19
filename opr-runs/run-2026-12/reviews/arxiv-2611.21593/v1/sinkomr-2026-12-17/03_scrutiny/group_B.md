# Group B: Interferometric phase shift versus axial field, remanence and programming

### B-01: Asymmetric regime, sensitive to the target junction

**Claim (verbatim).** "we open the reference junction, … to an asymmetric regime, … such that the flux-dependent modulation is predominantly sensitive to the target junction." (p. 2)

**Internal evidence.** The values of I_SW^R and I_SW^T with the reference open are not given. From Fig. 2(a,b) the switching-current extremes are about 3 and 7 nA at 40 mT and about 4 and 12.5 nA at -25 mT, so mean/half-modulation gives I_R/I_T of about 2.5 and 1.9: asymmetric, but not the I_R >> I_T limit, and the ratio changes with H_par (Q-5). The target wire alone switches at 5 to 8 nA (Fig. 6), consistent with I_T of about 4 nA in the loop. Only the target junction is magnetic, so the H_par-dependent shift is attributable to it in any case.

**Literature.** [21] (C-003) treats asymmetric SQUIDs with nonsinusoidal CPR and defines the phase operationally through the zero-current crossing, because screening and harmonics affect the position of the maximum; [41] (C-001) used a nonmagnetic two-junction loop to calibrate the zero-flux offset.

**Alternatives.** With a ratio near 2 and a nonsinusoidal CPR (eta = -21%), the position of the pattern maximum depends on the harmonic content and on the ratio, so a first-harmonic fit offset is not exactly the junction's ground-state phase; the paper does not show how large the effect is.

**Standard practice.** Asymmetry ratio, A and I_0 along the sweep (P-25); the paper shows none.

**Strongest reading.** The interferometer is moderately asymmetric (ratio about 2), and the shift of its pattern is dominated by the magnetic target junction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b) modulation depths; C-003
- **Would settle it:** I_SW^R, I_SW^T and the fitted A, I_0 versus H_par, and a comparison of the first-harmonic offset with the zero-current crossing definition of [21].
- **Summary:** The ratio of about 2 (not shown, read from Fig. 2) is moderate, so "predominantly sensitive" holds only approximately.

### B-02: Flux period of 460 uT

**Check.** Lobe maxima in Fig. 2(a) at about -0.30, 0.18, 0.67 mT give a period 0.48 +- 0.03 mT; the fit gives 460 uT. Phi_0/460 uT = 4.5 um^2, the same order as the loop in Fig. 1(a) (about 3 to 4 um^2 from the 1 um scale bar). Consistent with one flux quantum.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Period of 0.46 to 0.48 mT matches one flux quantum through a loop of about 4.5 um^2.

### B-03: Pattern shifts with H_par

**Check.** Fig. 2(a) against (b): lobe maxima at about -0.30 mT (40 mT) and about -0.14 mT (-25 mT) are displaced along H_perp by about 0.16 mT (about one third of a period, i.e. about 0.7 pi, modulo the period) without change of period. Whether panels (a,b) are drawn on the tilt-corrected axis is not stated (Q-4); the shift is visible either way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Interference lobes are displaced along H_perp between the two axial fields, with unchanged period.

### B-04: Continuous, hysteretic evolution, in contrast to abrupt 0-pi switching [41]

**Claim (verbatim).** "the phase offset evolves continuously between opposite saturated values [Fig. 2(c)], in contrast to the abrupt 0–π transitions previously associated with discrete magnetic-domain reversals [41]." (p. 2; the sentence begins "As the axial field is reversed,")

**Internal evidence.** Fig. 2(c), read at 500 dpi: about 40 points per branch at 3 to 5 mT spacing; phi_0 falls smoothly from about +1.3 pi (H <= -55 mT) to about -1.5 pi (H = +40 mT), with plateaus at both ends (left plateau slope about 0.0016 pi/mT near -65 mT; the blue branch drifts up by about 0.1 pi between 50 and 70 mT) and no jump larger than about 0.3 pi between neighbours. The branches are separate by about 0.8 pi at H = 0 and cross zero at about +-10 mT. Device 2 (Fig. S2(a)) shows the same continuous, hysteretic behaviour. A tilt of angle theta adds a slope of about 0.075 pi/mT per degree, so the residual tilt compatible with the plateaus is about 0.02 degree on the left and at most about 0.08 degree on the right, so the continuous shape is not a linear tilt artefact (a tilt gives a straight line, not a saturating curve).

**Literature.** [41] (C-001, full text): abrupt pi-to-0 switch within a narrow superconducting window near the coercive field, attributed to domain flipping. The comparison is accurate; the regimes differ (narrow window there, about +-110 mT here).

**Alternatives.** (i) Remanent perpendicular field of the vector magnet after axial excursions to +-200 mT: hysteretic and sigmoid-like, but cannot produce the gate-dependent amplitude (C-02). (ii) EuS stray flux through the loop: estimated small, since a magnetised thin wire ejects its field along its axis [35] (C-010) and the loop is coplanar with the wires (my estimate: M_s of EuS about 1.2e6 A/m times a cross-section of 2 facets x 50 nm x 2 nm = 2e-16 m^2 gives a pole strength of about 2.4e-10 A m; the end-pole field mu_0 q/(4 pi r^2) is then about 24 uT at r = 1 um, and even if all of it crossed a 4.5 um^2 loop it would be about 0.05 Phi_0, while the field is mostly in the plane, so the vertical flux is of order 0.01 Phi_0 or less, against the roughly 1.3 Phi_0 swing seen); not measured. (iii) Trapped flux or screening in the Al: not excluded by measurement.

**Standard practice.** A nonmagnetic control loop and magnet-offset calibration (P-24, P-27) are absent; they would be good to have, and the gate dependence already argues against a purely ungated artefact.

**Strongest reading.** The extracted offset of the interference pattern varies smoothly, with hysteresis, by about 2.5 pi (device 1, Fig. 2(c)) between two plateaus as the axial field is swept through the EuS coercive region, unlike the single abrupt step of [41].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); SM Fig. S2(a); C-001
- **Summary:** Fig. 2(c) shows a smooth hysteretic sweep of the fitted offset through about 2.5 pi, in contrast to the abrupt switch of [41].

### B-05: Remanent phase bias at zero field depending on history

**Claim (verbatim).** "A remanent phase bias persists at zero applied field and depends on magnetic history." (Abstract)

**Internal evidence.** Fig. 2(c): at H = 0 the two branches differ by about 0.8 pi (red about +0.4 pi, blue about -0.4 pi, +-0.1 pi). Fig. 5: after opposite excursions the interference patterns at H = 0 are displaced along H_perp, up to about 0.4 pi (Fig. 5(b)); device 2 (Fig. S2(a)) also has separated branches at H = 0. The two magnitudes (0.8 pi and 0.4 pi) differ (Q-9; see B-09). I read "phase bias" as the fitted offset of the interference pattern at H = 0; its status as a junction phase is B-06.

**Literature.** Hysteresis and remanence of EuS in these wires are established ([35], [41], [44]).

**Alternatives.** As in B-04. The history dependence correlates with the EuS magnetisation, which favours a junction origin.

**Standard practice.** Time stability and repeatability of the remanent states are not shown (Q-14), but the claim says only that the bias persists.

**Strongest reading.** Two distinct, history-dependent offsets persist at zero applied field, differing by 0.4 to 0.8 pi.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c); Fig. 5; SM Fig. S2(a)
- **Summary:** History-separated branches persist at H = 0 in Fig. 2(c), Fig. 5 and device 2; magnitude differs between figures.

### B-06: The offset is an anomalous phase shift of the target junction

**Claim (verbatim).** "Using a superconducting interferometer, we observe a continuous, hysteretic anomalous phase shift under axial magnetic-field sweeps." (Abstract)

**Internal evidence.** The measured quantity is the first-harmonic offset of an asymmetric SQUID against a nonmagnetic reference (Fig. 2). Four things support that it belongs to the target junction: only the target is magnetic; the offset tracks EuS-like hysteresis (Figs. 2(c), 5); its gate dependence is large (2.15 pi to 0.5 pi, Fig. 3(a)), which an ungated magnet artefact or a tilt (a constant, gate-independent offset in dphi_0) cannot give; and the same pattern appears in device 2. Limits: absolute phase is not determined (B-07); tilt correction of about 1 degree against an effect equal to 0.33 degree per 2 pi over 80 mT, with no stated calibration (Q-3); no nonmagnetic control; ratio about 2 with a nonsinusoidal CPR (B-01); the magnitude (about 2.5 pi) is far above the toy-model scale (E-04).

**Literature.** [41] (C-001) previously calibrated its zero-flux offset with a nonmagnetic loop and saw a tilt drift; [21] (C-003) states that absolute phi_0 needs microtesla control of B_z while sweeping tens to hundreds of mT in-plane. The paper's use of relative phases only is consistent with that. [19] (C-008) shows gate-tunable phi_0 in a nonmagnetic hybrid.

**Alternatives.** Magnet remanence (cannot account for gate dependence); tilt (linear, non-hysteretic, bounded by the flat plateau); EuS stray flux (estimated small); reference-junction phase (Zeeman energy for g about 10 to 15 at 40 mT is about 15 to 35 ueV, with no EuS); harmonic bias of the fit (not quantified). None is excluded by a dedicated measurement; the gate dependence excludes the largest ungated ones.

**Standard practice.** Control interferometer and offset calibration absent (P-24, P-27); optional for this claim given the gate dependence.

**Strongest reading.** A hysteretic, gate-tunable offset of the target-versus-reference interference pattern of up to about 2.5 pi exists, attributable to the magnetic target junction; calling it the junction's ground-state phase carries the first-harmonic approximation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3(a), 5; SM Fig. S2; C-001; C-003
- **Summary:** Hysteresis and strong gate dependence point to the target junction as the source of the pattern shift; absolute phase, tilt calibration and harmonics are unquantified.

### B-07: Differencing removes the common offset

**Check.** dphi_0 = phi_0(-40 mT) - phi_0(40 mT) removes any common additive phase, as stated. It does not remove a term linear in H_par (tilt), which adds a constant to dphi_0 for all gates; the flat plateau bounds it (B-04). The +-40 mT points are only approximately saturated (Fig. 2(c): the red branch is still changing at +40 mT by about 0.1 pi per 10 mT).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Differencing removes an additive offset; a tilt-linear constant and incomplete saturation remain and are small.

### B-08: Remanent phase difference grows continuously with excursion amplitude

**Check.** Fig. 5(b): phi_0^- - phi_0^+ is about 0.05 pi at H_D = 0 and 5 mT, 0.35 pi at 10 mT, 0.40 pi at 20 mT and 0.41 to 0.45 pi from 30 to 60 mT (error bars about 0.03 pi, nine points). It is continuous in the sense of no gap in sampled values, with a steep rise between 5 and 10 mT. "Consistent with a gradual reconfiguration of the EuS magnetisation" is an interpretation with no magnetometry; it is a soft clause. The plateau of about 0.4 pi is half of the branch separation at H = 0 in Fig. 2(c) (about 0.8 pi), taken under what looks like an equivalent protocol (Q-9); the difference is not explained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5(b) shows a continuous rise to a plateau near 0.4 pi; the magnitude differs from Fig. 2(c) by a factor of about 2.

### B-09: Programmed remanent bias, operation as a phase battery

**Claim (verbatim).** "Controlled excursions of the axial magnetic field further allow the remanent phase bias to be programmed at zero applied field, enabling operation as a Josephson phase battery" (p. 2)

**Internal evidence.** Fig. 5 shows that the offset difference between two history-prepared states depends on the excursion amplitude up to about 0.4 pi. Not shown: retention in time, repeated cycling, thermal cycling, the gate dependence of the remanent offset at H = 0 (Fig. 3 measures the excursion between saturated +-40 mT states), and an absolute bias (all values are differences). Fig. 2(c) and Fig. 5(b) disagree by a factor of 2 on the same states (Q-9).

**Literature.** [20] (C-009, abstract) already reported a phase battery in an InAs nanowire hybrid with Al leads; the paper does not claim to be first.

**Alternatives.** The same flux-offset alternatives as B-04.

**Standard practice.** A battery claim normally includes retention and endurance (P-20, P-22); the paper gives none.

**Strongest reading.** The difference of remanent offsets between history-prepared states can be set between about 0 and 0.4 pi by the amplitude of a field excursion, in one device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b); Fig. 2(c); C-009
- **Would settle it:** Retention over hours, repeated write/readout cycles and the same protocol at two gate settings.
- **Summary:** Programmability of an offset difference up to about 0.4 pi is shown; retention, cycling and a stable absolute bias are not.

## Group B summary

- Verdicts: 7 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-05, B-09
- Registry changes made in this phase: none
