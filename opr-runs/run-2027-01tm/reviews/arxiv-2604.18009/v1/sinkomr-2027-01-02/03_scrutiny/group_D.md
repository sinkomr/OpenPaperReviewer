# Phase 3: Group D

### D-01: Pronounced bending of the hole band on cooling

**Claim (verbatim).** "The hole-like band measured with p-polarized light shows an approximately linear dispersion at 100 K, whereas a pronounced bending of the dispersion is observed as the temperature decreases" (p. 3, Fig. 4a)

**Internal evidence.** No dispersion is extracted in the paper. The reviewer converted Fig. 4a back to intensity and took, at nine energies from -0.08 to -0.48 eV, the momentum of the half-maximum on the outer flank of the steep branch. A first trace gave differences of at most 0.009 Å^-1; an independent repeat in Phase 7 gave up to about 0.015 Å^-1 (20 K farther from Γ near -0.16 eV), with no clear kink. With a band velocity of 5.6-9 eV Å, 0.015 Å^-1 is about 85-135 meV in energy, so smaller bending is neither shown nor excluded, and the colour-map method is coarse. The visible change near -0.24 eV at 20 K is a gain of intensity at k ≈ -0.17 Å^-1, where the electron band lies.

**Alternatives.** Sharpening of the electron band below 30 K (Fig. 4f) adds a distinct feature on the inner flank that the eye can read as a kink.

**Standard practice.** MDC positions versus energy at each temperature (P-9, P-17).

**Strongest reading.** The intensity on the inner side of the steep branch changes on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4a, 4f
- **Would settle it:** MDC-fitted dispersions at all five temperatures.
- **Summary:** No dispersion is extracted; tracing Fig. 4a shows only small, method-dependent differences between 100 K and 20 K and no clear bend.

### D-02: Spectral weight moves to higher binding energy

**Claim (verbatim).** "This behavior is accompanied by a transfer of spectral weight from the vicinity of the Fermi level to higher binding energies" (p. 3, Fig. 4b)

**Internal evidence.** Fig. 4b shows this at one momentum. Normalisation is not stated, but the curves coincide at high binding energy. The reviewer's Γ-point profiles from Fig. 3c show the same direction: intensity at -0.04 to -0.10 eV falls by about 0.1 (of 0-1) from 130-150 K to 10-30 K. The 60 K curve has no 0.25 eV peak.

**Alternatives.** Narrowing of the electron band alone moves weight from its tails into its peak; this bears on the interpretation (D-04), not on the observation.

**Strongest reading.** As written, at the momenta shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** The 20 K EDC is lower near E_F and higher near 0.25 eV than the 100 K EDC.

### D-03: Electron band shifts near the crossing

**Claim (verbatim).** "the electron band observed with s-polarization also exhibits a small energy shift near the band crossing at low temperature" (p. 3, Fig. 4c,d)

**Internal evidence.** Measured from Fig. 4d: 10 K lies below 100 K by about 25 ± 5 meV from k_y = -0.28 to -0.21 Å^-1, about 15 meV at -0.19 and near zero from -0.12 to Γ. One temperature pair from an unstated number of preparations (P-19); error-bar meaning not stated.

**Standard practice.** Reproducibility after warming (P-6) would be good to have.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Summary:** Fig. 4d shows a shift of about 25 meV.

### D-04: SOC hybridization appears at low temperature

**Claim (verbatim).** "SOC-induced hybridization becomes well-defined only at low temperatures, as evidenced by spectral-weight redistribution" (abstract; p. 3)

**Internal evidence.** No gap, avoided crossing or orbital mixing is measured. Size: the paper's own DFT gap is 2.5 meV (A-06), against electron-band FWHM of 90-175 meV (Fig. 4f) and 10 meV resolution. Inside the crossing, the shift δ at k_y = -0.19 Å^-1 is about 15-20 meV; with a level separation Δ ≈ 0.17-0.29 eV (steep-band velocity 5.6-9 eV Å, crossing at 0.22 Å^-1), repulsion would need V = sqrt(δ(δ+Δ)) ≈ 50-80 meV, roughly 40-60 times the DFT value. Even if -0.19 were the crossing itself, V would be at least δ, over 10 times the DFT value. Sign: repulsion pushes the electron band down where the steep band lies above it (|k| < 0.22 Å^-1) and up where it lies below (|k| > 0.22 Å^-1). Fig. 4d shows a downward shift on both sides: about 15 meV at -0.19 and about 25 meV from -0.21 out to -0.28 Å^-1, with no change of sign at the crossing. The sign argument relies on the band assignment of Fig. 2d.

**Literature.** Ref. [37] [C-001] calls the SOC gap of its nodal line NL3, at E_F, negligible and reports no experimental gap on it. NL3 is probably not the crossing studied here; the size argument rests on Fig. 1d.

**Alternatives.** (i) The electron-band width falls by about a third between 30 and 20 K (Fig. 4f), which can produce a sharper EDC peak and less intensity toward E_F (Fig. 4b). Fig. 4b is p-polarized, where the paper says the electron band vanishes (Fig. 2c), but the Fig. 4a maps show the edge of that band at every temperature, 100 K included, so some of its weight is present. (ii) Temperature-dependent shift or broadening from phonons or disorder. (iii) Surface change with time or adsorption during the temperature series. None is excluded by a measurement (P-6, P-7).

**Standard practice.** A gap or avoided crossing in fitted dispersions, compared with its expected size (P-25).

**Strongest reading.** Spectra near the crossing change on cooling: the electron band sharpens and sits up to 25 meV deeper.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1d, 2d, 4b, 4d, 4f; C-001
- **Would settle it:** Both branches fitted through the crossing with resolution well below the predicted gap, on a system or cut where the predicted gap exceeds the linewidth, with warming-cooling reproducibility.
- **Summary:** The observed changes do not have the size or sign expected of SOC hybridization, and line narrowing is not excluded.

### D-05: Clearer redistribution away from Γ

**Claim (verbatim).** "The hybridization-induced intensity redistribution is more clearly observed in ARPES cuts taken away from the Γ point, as illustrated in Fig. 4(e)." (p. 3, Fig. 4e)

**Internal evidence.** Two maps at k_x = 0.2 Å^-1 differ visibly: at 20 K there is less intensity near E_F between the steep features. The dashed lines, "a guide to the eye", show two separated branches, with an offset of order 0.1 eV that no fit supports and that is far larger than the few-meV DFT gap on the Γ-M cut. DFT for this cut is not shown.

**Alternatives.** Narrowing of a second, flat band; Fermi-edge sharpening; cut misalignment between temperatures.

**Standard practice.** EDC stacks across the cut with peak positions (P-8, P-9).

**Strongest reading.** The intensity distribution at k_x = 0.2 Å^-1 differs between 100 and 20 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** EDC and MDC stacks with fitted branches, and the DFT cut.
- **Summary:** The two-branch shape is drawn by hand-placed guides; no positions or spectra are extracted.

### D-06: Gap formed below T_C

**Claim (verbatim).** "the SOC-induced hybridization gap is formed below the ferromagnetic transition temperature" (p. 3; conclusion: "stabilized only in the presence of long-range magnetic order")

**Internal evidence.** No gap is measured. With T_C taken as 85 K: Fig. 4f electron-band FWHM is about 0.15-0.175 eV at every point from 30 to 100 K and drops to 0.10 eV only at 20 K; Fig. 4b at 60 K shows no 0.25 eV peak; Fig. 4a at 40, 60 and 80 K looks like 100 K. Fig. 3c narrows gradually below about 60 K with no feature at 85 K. Long-range order is therefore present over 30-80 K without the reported signatures.

**Alternatives.** A crossover set by phonons, disorder or surface condition would appear at an unrelated temperature. An order parameter that grows slowly below T_C is possible, but no magnetization curve of these samples is shown.

**Standard practice.** A temperature series of the gap itself with T_C measured on the same sample (P-6, P-12).

**Strongest reading.** Some spectral features differ between 20 K and 100 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 4a, 4b, 4f
- **Would settle it:** A hybridization measure versus temperature on a fine grid through T_C, with magnetization of the same sample.
- **Summary:** No change is shown at T_C; the visible changes occur far below it.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-06
- Registry changes made in this phase: none
