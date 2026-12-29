# Group A: Band structure, resonances and twist-angle assignment

### A-01: Moiré period range

**Check.** L_M = a/[2 sin(θ/2)] with a = 0.246 nm gives 0.246 nm / (2 × 0.0654) = 1.88 nm at 7.5°, not 0.9 nm, and 9.40 nm at 1.5°. The quoted 8.9 nm at 1.6° (formula: 8.81 nm) is close.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; p. 1 relation
- **Would settle it:** A one-line correction.
- **Summary:** The period at 7.5° is 1.9 nm, not 0.9 nm; the upper value 9.4 nm is correct.

### A-02: Shift of the lowest resonance from M to Γ

**Claim (verbatim).** "In this regime, the lowest-energy photonic resonance shifts from the M-point saddle point to emerging gapped moiré bands centered at the Γ-point of the moiré superlattice." (Abstract; p. 8)

**Internal evidence.** Figs. 1b and 1d show resonances near 0.30 eV (1.5°), 0.31 eV (1.6°), 0.40 eV (2.0°), 0.43 eV (2.1°). The assignment to Γ-centred moiré bands rests on calculated bands (Figs. 1a, 2a inset, 5c). The data do not by themselves separate it from the M-point law: E = A tanh(Bθ), with the SI's A = 4.75 eV and B = 0.0413 per degree, gives 0.29, 0.31, 0.39 and 0.41 eV at 1.5°, 1.6°, 2.0° and 2.1°, within about 0.02 eV of the measured values. In Fig. 1d the low-angle points lie on that dashed extrapolation. The paper's Γres curve (SI S3 polynomial) gives 0.25 eV at 1.5°. No spectra between 2.1° and 4.2° locate a crossover at 2.5°.

**Literature.** Li et al. [C-001] assign infrared peaks of 0.94-1.67° TBG to flat-to-remote band transitions from a continuum model, which supports that moiré-band transitions occur in this range. The angle law of ref 21 is cited for the M branch [C-003].

**Alternatives.** Continuation of the interlayer saddle-point resonance to low angle: not excluded by the energies. Excitonic shifts: not addressed below 2.5°.

**Standard practice.** An assignment would be tested by angle-resolved energies measured with an independent angle, or by the gate dependence of both resonances (P-17).

**Strongest reading.** Low-angle regions have a mid-infrared resonance consistent with moiré flat-to-remote transitions in the continuum model and in Li et al.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, SI S3; C-001
- **Would settle it:** Resonance energies against independently determined angles (transport or diffraction) from 1° to 4°, compared with both predictions.
- **Summary:** A moiré-band assignment is plausible from models and prior work, but the measured energies equally follow the extrapolated M-point law, and no crossover angle is measured.

### A-03: Angles from an adjusted theory curve

**Claim (verbatim).** "Hence, the θ < 2.5° twist angles are first assigned from this simulated prediction (orange line) after adjusting the Fermi velocity to interlayer coupling parameter ratio to match our best geometric grain alignment angle" (p. 2)

**Internal evidence.** Main text: the Γres curve has its Fermi-velocity to coupling ratio adjusted to the best geometric angle. SI S3 instead gives a fitted quadratic, E = [-84.3(θ+0.2)² + 613.94(θ+0.2) - 553.68]/1000 eV, a different procedure. Solving it for the measured energies gives 1.67° for 0.30 eV (labelled 1.5°), 1.74° for 0.32 eV (labelled 1.6°) and 2.23° for 0.44 eV (labelled 2.0°). Band parameters are not stated.

**Literature.** Li et al. [C-001] fix angles by transport and then fit model parameters, the reverse order.

**Alternatives.** Angles read from the M-law instead would be nearly the same as the labels (see A-02).

**Standard practice.** A calibration curve needs stated parameters, the calibration points used and a resulting uncertainty (P-17, P-18).

**Strongest reading.** Angles below 2.5° are estimates with an uncertainty of about ±0.2°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; SI S3
- **Would settle it:** State the calibration points, parameters and resulting angle uncertainty.
- **Summary:** The stated adjustment and the SI polynomial differ, and the polynomial returns angles 0.1-0.2° above the labels.

### A-04: Geometric and spectral angles agree

**Claim (verbatim).** "The geometric twist angles agree with the prior twist angles assigned by the TA Γres peak energies of 0.41 eV (2.0°) and 0.28 eV (1.6o )." (p. 3)

**Internal evidence.** Fig. 3a,b gives 2.0 ± 0.2° and 1.5 ± 0.2° from hexagon edges. The text pairs the second with 0.28 eV labelled 1.6°, Fig. 3b is labelled 1.6°, and the gating sample is 1.5°. The energy quoted for 2.0° is 0.41 eV here, 0.44 eV in Fig. 3a and p. 6, and 0.46 eV in Fig. 5d.

**Literature.** Sun et al. is cited for the edge method; not opened.

**Alternatives.** Hexagonal domains fix a relative angle only modulo 60°, and edge type (armchair or zigzag) must be assumed.

**Standard practice.** ±0.2° is stated, which is adequate if carried into the labels (P-9).

**Strongest reading.** Edge alignment and spectra agree within about ±0.2°.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; Fig. 5d
- **Would settle it:** Diffraction or transport angle on the same regions.
- **Summary:** Agreement holds only within ±0.2°, and sample labels and resonance energies change between figures.

### A-05: Simulated angles match geometric angles

**Claim (verbatim).** "Angles assigned against the theoretically simulated spectra closely match the geometric stacking angle observed directly from the geometric alignment" (p. 6, conclusions)

**Internal evidence.** The conclusion presents the match as a check. The main text (p. 2) and SI S3 say the simulated curve was adjusted, or refitted, to match geometric and literature angles. Agreement at the points used for adjustment follows from the adjustment.

**Literature.** No outside test.

**Alternatives.** Any smooth curve fitted through the alignment points would agree as well.

**Standard practice.** An independent test needs angles not used in the adjustment (P-17).

**Strongest reading.** A curve consistent with the alignment angles can be constructed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; SI S3
- **Would settle it:** Predict angles for regions not used in the fit and check them by diffraction.
- **Summary:** The curve was adjusted to the geometric angles, so their agreement is not independent confirmation.

### A-06: 7.5° absorption and TA energies

**Check.** Fig. 1d dashed guides are at 1.50 and 1.44 eV, and the Fig. 1b peaks read 1.51 ± 0.02 eV (absorption) and 1.43 ± 0.02 eV (TA). The text gives 1.47 and 1.49 eV, with the TA value above the absorption value. The 0.07 eV difference matters little on the scale of the extrapolation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1d
- **Would settle it:** Tabulated peak energies.
- **Summary:** The figures show absorption about 0.07 eV above TA, not the quoted 1.47 and 1.49 eV.

### A-07: Second resonance 80 meV higher

**Claim (verbatim).** "a secondary peak, Γ2res , is offset by ∼ 80 meV gap energy to match the second moiré band resonance shown in the inset." (p. 3, Fig. 2a)

**Internal evidence.** Two-Gaussian fits give offsets of about 75 meV (1.5°) and 77 meV (2.0°). At 1.5° the data start at 0.30 eV, at the first fitted peak, so its low side is not measured. In the Fig. 2a inset the flat-to-remote gap is about 35-40 meV, and the two arrows end at the same band and differ by about 40 meV. Fig. 5b labels 0.30 eV as Γ2res.

**Literature.** SI Fig. S4 Kubo spectrum at 1.5° has peaks near 0.29 and 0.38 eV, about 90 meV apart.

**Alternatives.** A sloping background under one broad peak; not excluded for the 1.5° shoulder.

**Standard practice.** Peaks should be bracketed and fit parameters given with uncertainties (P-16).

**Strongest reading.** A shoulder or second peak lies about 80 meV above the first in both spectra.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. S4; Fig. 5b
- **Would settle it:** Spectra extended below 0.30 eV.
- **Summary:** The offset is fitted, but the 1.5° main peak is not bracketed and the inset does not show an 80 meV difference.

### A-08: Agreement with Li et al.

**Claim (verbatim).** "The resulting fitted spectral widths and energies are similar to those of the low-angle TBG spectra obtained by Li et al. using the Fourier-transform photocurrent response of low-angle TBG devices." (p. 3)

**Internal evidence.** The paper reports 0.295 and 0.37 eV at 1.5°.

**Literature.** Li et al. [C-001] used room-temperature FTIR transmission extinction, not photocurrent. For their 1.46° device they list peaks at 223, 313, 489 and 666 meV; for 1.67°, 315, 396 (430 after etching) and 572 meV. Neither has a peak near 370 meV. Read as arXiv:2404.05716v1; published version not opened.

**Alternatives.** The first peak (about 0.31 eV) does agree within 20 meV.

**Standard practice.** A comparison should give the values compared (P-9).

**Strongest reading.** The lowest of the compared peaks is close to one of Li et al.'s peaks.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Quote both sets of peak energies and widths.
- **Summary:** The cited work used infrared transmission, and its peaks near 1.5° (313, 489 meV) do not match the 370 meV second peak; only the first agrees.

### A-09: A 60-90 meV gap forms the bottleneck

**Claim (verbatim).** "For 1.5° to 1.6° TBG, the moiré bands have a ∼60-90 meV gap that forms a hot-carrier relaxation bottleneck" (p. 8, conclusions; Figs. 3d, 5c)

**Internal evidence.** The gap is calculated, not measured. Its value differs between panels: about 35-40 meV (Fig. 2a inset, 1.6°), about 80 meV (Fig. 3d, 1.6°), about 90 meV (Fig. 4b inset) and 88 meV (Fig. 5c, 1.5°). The Fig. 2a arrow labelled Γres spans about 0.21 eV while the measured resonance is near 0.3 eV. The interlayer couplings and Fermi velocity are not stated.

**Literature.** Li et al. [C-001] measured activated gaps of 50 (46) meV for electrons (holes) at 1.46° and calculate 39 meV with u0 = 100, u1 = 130 meV. Both are below the 60-90 meV range. Preprint version read.

**Alternatives.** Different lattice relaxation parameters change the gap strongly; the paper does not say which it used.

**Standard practice.** Model parameters and a comparison with measured gaps are needed (P-18).

**Strongest reading.** Continuum models and transport show a flat-to-remote gap of some tens of meV near these angles. No measurement here ties it to the kinetics.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset, Fig. 5c; C-001
- **Would settle it:** State the parameters, use one band structure throughout, and compare with a transport gap on the same sample type.
- **Summary:** The paper's panels give 35 to 90 meV, the cited transport gap at 1.46° is about 50 meV, and no measurement links a gap to the fast decay.

## Group A summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-09
- Registry changes made in this phase: none
