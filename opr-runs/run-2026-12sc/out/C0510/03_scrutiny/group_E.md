# Group E: Scaled-model experiment

### E-01: Scaled model demonstrates the validity of the design

**Claim (verbatim).** "We also report on the measurement results of a scaled model of the bandpass filter, demonstrating the validity of our proposed filter design." (Abstract; Secs. I, IV)

**Internal evidence.** One 7.5 GHz chip (Figs. 7, 8) shows a bandpass with edges near 6.5 and 8.4 GHz that follow the HFSS curve of the built device. The device differs from the reported designs: its original was a Nb, 50 Ω, BW 40 GHz filter (Sec. IV-A), whereas Table IV is NbTiN with Ls = 1 pH/□, 90 Ω, BW 45/40/40 GHz. The substrate is 5×, not 20×, thicker, and a lossy β-Ta plane was added. No dimensions of the tested filter are given.

**Literature.** Nb films are modelled with about 0.11 pH/□ [C-002], a tenth of the design value, and a kinetic part can be significant in superconducting lines or negligible: about 1% of the geometric inductance for the 10 µm Al line of Göppl et al. [C-001]. That it shrinks in wider lines follows from the Ls/w scaling below, not from that source. Calculation: in the 2 µm line of the NbTiN designs, Ls/w = 0.5 pH/µm, at least 35% of 1.44 pH/µm. In a 40 µm line (assuming 20× scaling) with Nb it is 0.003 pH/µm, below 1%. Then dln f0/dln Ls is of order −0.2 for the designs (−0.5 × the kinetic fraction) and near zero for the model.

**Alternatives.** Agreement of passband edges tests lengths, permittivity and EM modelling of this geometry. It cannot test the NbTiN inductance, mm-wave conductor, dielectric or radiation loss, or the manifold.

**Standard practice.** A validation tests the design that is claimed, with its dimensions stated (P-3, P-9, P-13). Testing a low-frequency analogue is a reasonable first step, not a test of the mm-wave filters.

**Strongest reading.** The same kind of CPW quasi-lumped 8th-order topology, at 7.5 GHz in Nb, gives passband edges and roll-off as its EM simulation predicts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV-A, Sec. III-A, Table IV, Fig. 8; C-001; C-002
- **Would settle it:** Measure a filter with Table IV geometry (or a scaled one with matched kinetic-inductance fraction) and state its dimensions.
- **Summary:** The tested Nb, 50 Ω filter differs from the reported NbTiN, 90 Ω designs; kinetic inductance is untested.

### E-02: Passband and cutoff agree with simulation

**Check.** Fig. 8 (cropped at 500 dpi): measured and HFSS edges coincide to about 0.1 GHz down to about −35 dB. Passband excursions (about +2 to −4.5 dB) and the stopband floor do not agree, which the text states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Summary:** Edges and steep skirts match the simulation.

### E-03: Narrower passband from substrate thickness

**Check.** The simulations of the ideal 20× design are said to confirm this but are not shown (P-7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV-C
- **Would settle it:** Overlay of HFSS results for 1 mm and 4 mm substrates.
- **Summary:** The supporting simulations are not shown.

### E-04: Lossless ground gave spurious resonances

**Check.** The preliminary measurement is not shown; no control trace accompanies Fig. 8 (P-6).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV-A
- **Would settle it:** The lossless-ground transmission trace.
- **Summary:** Control data are not shown.

### E-05: Reference-line normalization

**Claim (verbatim).** "we normalized the transmittance of the BPF by that of the reference line and defined it as the relative transmittance. The reference line was assumed to have smooth and nearly lossless transmission characteristics." (Sec. IV-C, p. 6)

**Internal evidence.** The BPF and reference line use different but nominally identical cable paths, with VNA calibration outside the cryostat (stated). Relative transmittance reaches about +2 dB in the passband (Fig. 8), above unity for a passive filter. The 2% loss figure for the reference is simulated and quoted only below 10 GHz, while data run to 20 GHz. No repeatability or raw traces are given.

**Literature.** Cryogenic two-port calibration at the device plane reaches about 0.1 dB [C-003]; in-situ TRL-based methods exist [C-004].

**Alternatives.** Path mismatch and standing waves at connectors and wire bonds can produce ripple and offsets; the paper names these as possible causes of the ripple.

**Standard practice.** Device-plane calibration or a measured error bound (P-10, P-12, P-14). It matters for insertion loss and ripple, much less for cutoff frequencies.

**Strongest reading.** The normalization is adequate to locate passband edges; it does not fix the absolute level to better than a few dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV-C, Fig. 8; C-003; C-004
- **Would settle it:** Raw traces of both paths, and a repeat with the two paths swapped.
- **Summary:** Removes gross cable loss, but leaves errors of at least about 2 dB.

### E-06: No significant substrate-mode resonances

**Check.** The passband and skirts show no sharp substrate-mode dips. Above 9 GHz the measured level mostly exceeds simulation, typically by 10 to 30 dB and by nearly 50 dB near the simulated dip at 15 GHz, and the paper itself offers substrate-mode coupling as a possible cause. Without the lossless-ground trace the credit to β-Ta is not shown (E-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, Sec. IV-C
- **Would settle it:** Lossy and lossless ground traces from the same setup.
- **Summary:** No disturbing passband resonances; cause and stopband behaviour not established.

### E-07: Cause of the passband ripple

**Check.** Measured excursions are several dB against under 1 dB simulated. Wire bonds or connectors are offered as a possibility; no time-domain, swap or repeat test is shown (P-7).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV-C, Fig. 8
- **Would settle it:** Time-gated response or a repeat with new bonds.
- **Summary:** A plausible but untested explanation.

### E-08: Cutoff frequencies unaffected

**Check.** The edges match HFSS despite the higher stopband floor (Fig. 8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Measured edges agree with simulation.

### E-09: Over-etch has little effect

**Check.** Calculation: 0.46 µm against gaps and widths that are 20 times the 2 µm-scale design (tens of µm) is of order 1%. The statement is an expectation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-B
- **Summary:** Small against the scaled features.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-02, E-05
- Registry changes made in this phase: none
