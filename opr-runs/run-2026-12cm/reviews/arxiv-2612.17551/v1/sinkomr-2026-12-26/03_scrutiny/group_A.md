## Group A: Samples, methods and calibration

### A-01: Bernal heptalayer as a gapless control

**Claim (verbatim).** "B7G, which remains gapless throughout [23–25], provides an important control against extrinsic effects unrelated to the displacement field." (p.2)

**Internal evidence.** ED Fig. 6c shows no gap opening in B7G at two doses.

**Literature.** [23] reports that Bernal trilayer stays semimetallic with a tunable band overlap [C-003]; [24] that ABA trilayer stays metallic under large fields [C-004]. [25] is a study of rhombohedral graphite [C-005]. None of the three concerns Bernal heptalayer at the fields quoted here.

**Alternatives.** A small gap in B7G would be hidden by its broad spectra (ED Fig. 6c); nothing measures it below about the linewidth.

**Standard practice.** A same-device reference region is a good control (P-5).

**Strongest reading.** Bernal trilayer is known to stay gapless; the B7G region here shows no visible gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6c; C-003; C-004; C-005
- **Would settle it:** a heptalayer Bernal calculation or measurement at the applied potential.
- **Summary:** Cited works concern trilayer or rhombohedral material, not Bernal heptalayer at these fields.

### A-02: Flat band at E_F in pristine R7G

**Check.** Fig. 1b and ED Fig. 2 show a weakly dispersing feature at E_F around K, as expected for rhombohedral stacking.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the raw spectra of the pristine device.

### A-03: |k|^7 fit

**Claim (verbatim).** "The solid line shows a fit using E(k) = E0 − A|k|7, with the K point defined as k = 0." (ED Fig. 2d)

**Internal evidence.** The exponent is fixed, and the curvature it describes rests on the two outermost points. The blue markers of ED Fig. 2c sit at about −0.010 to −0.023 eV (read at 600 dpi), while the positions in ED Fig. 2d, said to be extracted from those curves, are about −0.004 to −0.006 eV in the central region. The two panels do not agree.

**Literature.** E ∝ k^N is the expected leading form; nothing further is needed.

**Alternatives.** Any steep even function fits these points.

**Standard practice.** A free exponent with its uncertainty (P-3).

**Strongest reading.** The band is flat to a few meV to about |k| = 0.05 Å⁻¹ in the extracted positions and bends down outside it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 2c, 2d
- **Would settle it:** the peak positions with the extraction method, and a free-exponent fit.
- **Summary:** Data are compatible with a flat band but do not test the exponent, and panels c and d disagree.

### A-04: Dosing exceeds gating range

**Check.** ED Fig. 4 shows the CNP shifting by 0.10 to 0.26 eV and growing momentum splitting, far beyond the 6 V and 9 V gating data of ED Fig. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Dosing visibly drives larger band reconstruction than the gating shown.

### A-05: Effective displacement-field calibration

**Claim (verbatim).** "we develop a methodology to extract an effective displacement field from the surface dosing by benchmarking the measured dispersions against calculations under known displacement field strength" (p.2)

**Internal evidence.** ED Fig. 5a: gating references between about (70 meV, 0.5 V/nm) and (105 meV, 0.76 V/nm) define a straight line extrapolated to (820 meV, 6.4 V/nm), about eightfold beyond the highest of them. The caption speaks of two reference points ("red stars"); the panel plots at least three distinct, overlapping circles, and ED Fig. 5b,c show only two gate voltages. No uncertainty is given for U0 or D. The Fig. 2c caption says its field scale is calibrated from the charge-neutrality-point shift, while Methods p.7 describes matching band structures.

**Literature.** For ABC trilayer, the gap saturates near D ~ 3 V/nm because of self-consistent screening [C-004]. A relation between D and the interlayer potential that stays linear to 6.4 V/nm is therefore not to be assumed. The paper's model uses a uniform potential drop with no screening (Eqs. 3, 4).

**Alternatives.** The fitted U0 may be a good effective internal potential while the D assigned to it is wrong by a large factor.

**Standard practice.** Self-consistent electrostatics, or a carrier-density measurement from the Fermi surface, with an error bar (P-4, P-15).

**Strongest reading.** Each dose can be labelled by the model potential difference 6U0 that best matches its spectrum. The V/nm values are an unvalidated linear extrapolation. The paper calls the field "effective" and "estimated" and shows the line as an extrapolation (ED Fig. 5 caption), and its stated conclusions speak of "stronger" fields without V/nm values, so they stand with the numbers read as labels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 5; Eqs. 3, 4; C-004
- **Would settle it:** a self-consistent Hartree calculation of U(D), checked against the Luttinger carrier density at each dose.
- **Summary:** The V/nm scale is a linear extrapolation about eightfold beyond a narrow gating range, without screening or uncertainty; read it as a label.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
