# Group E: Mechanism and models

### E-01: pn ≠ p−n for θ ≠ 0, π

**Check.** Recomputed from Eq. 31 at θ = −π/2 with m = 0, ±1: Q+1 = J3(α1)J1(α2) + J1(α1)J0(α2) + J1(α1)J1(α2) and Q−1 = J1(α1)J1(α2) − J1(α1)J0(α2) + J3(α1)J1(α2), as in Eqs. 41–42, so |Q+1| ≠ |Q−1| in general. At θ = 0, substituting m → −m and using J−k = (−1)^k Jk gives Q−n = (−1)^n Qn, so pn = p−n and transport is reciprocal, as the paper states. Since I(−V) = −Σ p−n I0(V + nhf/e), pn ≠ p−n is what breaks reciprocity. The derivation (SI 5.1) is the standard Jacobi-Anger expansion of the Tien-Gordon phase factor [32]; [C-005] reached metadata only, but the algebra was checked here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Extended Tien-Gordon model in "remarkable agreement … across all operating regimes"

**Claim (verbatim).** "The numerical results obtained from this extended Tien-Gordon framework (Fig. 2c,d, blue curves) show remarkable agreement with the experimental data across all operating regimes of the quasiparticle diode." (p. 6)

**Internal evidence.** Fig. 2c,d overlay the model on one trace (θ = −π/2, Vac labelled 2.10 Δ/e). The forward onset, reverse plateau and breakdown are reproduced, and η(V) matches up to ~50 µV. "All operating regimes" is not tested: no model curves are shown for the other amplitudes (Fig. 2a,b), for θ = +π/2, or for B = 0. The model parameters (Supp. Fig. 12) are T = 200 mK (bath 80 mK), V1 = 291 and V2 = 58 (printed as "mV"; ratio 0.2, not the stated 0.5), plus a Gaussian smoothing σ = 3 µV, so three quantities are adjusted rather than fixed by calibration (P-30). In Fig. 2d inset the data dip below zero at 150–250 µV where the model does not. Supp. Fig. 12 axes do not match the data: the x-axis ±0.15 eV/Δ corresponds to only ±28 µV and the current axis reaches 300 Δ/eRN ≈ 0.37 mA, both inconsistent with Fig. 2c (breakdown near −120 µV, currents of 0.1–2 µA), so the figure as labelled cannot be checked against the data (P-5).

**Literature.** None beyond [32].

**Alternatives.** A classical adiabatic average of the undriven I–V over the waveform (SI Sec. 6) would likely fit equally well in this regime (α1 ≈ 50); not compared.

**Standard practice.** Fit with calibrated amplitudes and bath or measured electron temperature fixed, show residuals, and test several amplitudes and phases with one parameter set (P-28–P-30).

**Strongest reading.** With adjusted temperature, drive ratio and voltage smoothing, the model reproduces one ideal-diode trace.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d and inset; Supp. Fig. 12 and caption
- **Would settle it:** model curves for all amplitudes and both phases in Fig. 2a,b with one parameter set fixed by the calibration.

### E-03: Mechanism is multi-photon quantum interference ("photon-assisted interference")

**Claim (verbatim).** "By leveraging multi-photon quantum interference, the relative drive phase θ breaks time-reversal symmetry electrodynamically … and simultaneously controls both dissipative quasiparticle and non-dissipative Cooper-pair transport channels." (Conclusions, p. 9)

**Internal evidence.** The extended Tien-Gordon formalism (SI 5) writes the asymmetry as interference between Bessel-function pathways (Eqs. 31, 38, 40–42) and fits one trace (E-02). Three points limit what this shows about the mechanism. (1) Regime: hf = 5.8 µeV at 1.405 GHz, so α1 = eV1/hf ≈ 50 in the QP regime and hf ≪ Δ; in this limit the Tien-Gordon sum approaches the time average of the undriven I–V over the waveform, i.e. classical rectification of an asymmetric zero-mean drive. The paper's own SI Sec. 6 gives exactly this "semiclassical picture" to derive Von and VBD from the waveform extrema, and the 3 µV Gaussian smoothing removes the hf/e = 5.8 µV sideband structure that would distinguish the two. (2) The supercurrent diode is modelled with a classical RSJ equation at ω = 0.001 (Fig. 3f, SI 7), and the cited theory explains it as "an adiabatic modulation of the bias current" [C-004]. (3) No measurement isolates a quantum signature: no frequency dependence at fixed amplitude, no resolved photon sidebands in the diode traces, no comparison of quantum and adiabatic predictions. The "interference" terms are the Fourier (Jacobi-Anger) decomposition of the classical drive phase; they are formally correct but do not by themselves indicate a quantum effect beyond Tien-Gordon.

**Literature.** [C-004] treats the biharmonic tunnel-junction diode within the classical RSJ model and harmonic mixing. Biharmonic rectification with a controlled phase shift in a uniform Josephson junction was observed classically (fluxon ratchet) in [C-006], uncited.

**Alternatives.** Classical adiabatic rectification by the waveform's asymmetric extrema explains polarity, θ dependence (zero at 0, π), the ideal window and the opposite polarity of the two channels (C-05). Nothing in the paper excludes it.

**Standard practice.** A mechanism claim requires an observation that the competing explanation cannot produce (P-9, P-42).

**Strongest reading.** The phase of a biharmonic drive breaks the waveform symmetry and controls rectification in both channels; this is consistent with, and formally described by, an extended Tien-Gordon model, which in this regime coincides with classical adiabatic rectification. A specifically quantum-interference mechanism is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Sec. 6 (semiclassical Von, VBD); SI 5.3 (σ = 3 µV); Fig. 3f and SI 7 (ω = 0.001); C-004; C-006
- **Would settle it:** diode I–V at fixed peak amplitude over a range of f from hf ≪ eV-resolution to hf comparable to the onset width, compared with quantum and adiabatic predictions (sideband structure at hf/e or frequency-dependent onset).

### E-04: Polarity inversion "highlights complementary underlying physics"

**Claim (verbatim).** "This polarity inversion highlights complementary underlying physics: phase-controlled interference that promotes single-quasiparticle tunneling under forward bias simultaneously modulates multi-photon phase locking for Cooper pairs in reverse bias." (p. 6)

**Internal evidence.** No calculation links the two channels: the QP model (SI 5) and the RSJ model (SI 7) are separate, and neither is shown to predict the relative polarity. The statement is not specific enough to test as written ("multi-photon phase locking" is not defined or computed). A simple account exists without it: the larger positive excursion of the waveform lets QP current reach the gap edge in one bias direction and drives the supercurrent to switch earlier in the same direction, which gives opposite diode polarities.

**Literature.** None cited.

**Alternatives.** The semiclassical extremum argument above.

**Standard practice.** A single model of both channels, or a quantitative prediction of each polarity from the stated mechanism.

**Strongest reading.** The opposite polarities are observed (C-05); their attribution to "complementary" interference physics is asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; SI Secs. 5–7
- **Would settle it:** a calculation, with one parameter set, predicting both polarities from the stated mechanism; testable form: the QP and supercurrent polarities should both follow the sign of max + min of Vdrive.

### E-05: Semiclassical prediction |VBD| = Δ/e ≈ 190 µV

**Claim (verbatim).** "Inserting Eq. (45) into the reverse breakdown condition … determines the reverse breakdown voltage: |VBD| = … ∆/e ≈ 190 µV." (SI Sec. 6, Eq. 46)

**Internal evidence.** Algebra recomputed: with V1 = 4Δ/3e and |Vpeak,−| = 0.75V1 = Δ/e, |VBD| = 2Δ/e − Δ/e = Δ/e ≈ 189 µV. The arithmetic is right, but the paper's own data at the ideal-diode condition show breakdown near 100–120 µV (Fig. 2c; main text "VBD … ≈ 100 µV"; Fig. 2d inset). So the SI prediction for the stated condition disagrees with the measured breakdown by nearly a factor of 2, and the main text and SI give different values for the same quantity (P-3). Using the figure label Vac = 2.10 Δ/e instead gives 2 − 1.575 = 0.43 Δ/e ≈ 80 µV, closer to the data, but then Von = 2 − 3.15 < 0, contradicting the observed onset at V ≈ 0.

**Literature.** None needed.

**Alternatives.** A drive ratio V2/V1 below 0.5 (as the fit's 0.2 suggests) would reconcile Von ≈ 0 with a smaller VBD; this points back to the calibration (A-08).

**Standard practice.** Not applicable.

**Strongest reading.** The semiclassical framework predicts a finite reverse window; its quantitative prediction at the stated drive does not match the data.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Eqs. 45–46; p. 5 (VBD ≈ 100 µV); Fig. 2c, 2d inset
- **Would settle it:** the calibrated V1, V2 at the junction inserted into Eqs. 43–44 and compared with the measured Von and VBD.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03 (F-05)
- Registry changes made in this phase: none
