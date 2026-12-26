# Group A: Samples, calibration and observables

### A-01: Crystal growth and characterization

**Check.** CVT growth of NiPS3 is a standard route, and the growth conditions are given (Methods, p. 6; P-47). The EDX, Raman and XRD results are stated but not shown (P-48, P-49), and which crystal or how many crystals were used for each dataset is not stated (P-43, P-51). What the paper does show is consistent with the stated phase: the SHG pattern fits bulk 2/m symmetry (Fig. S1), the 27 GHz acoustic mode matches the literature (A-04), and the gap matches [22] (A-02). That is enough for a routine claim. The missing characterization data are a disclosure gap, not a reason to doubt the phase.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Gap of 1.8 eV

**Check.** Ref. [22] (read in full, arXiv version [C-002]) reports "an optical gap of about 1.8 eV" from σ1(ω). Fig. 1a shows an onset consistent with that value. The paper calls it a "charge-transfer gap", which matches [22]'s description of NiPS3 as a self-doped negative charge-transfer insulator. The same source also reports weak sub-gap d–d peaks "near 1.1 and 1.7 eV" [C-002]. The paper does not mention them; they matter for C-04 and C-05. The source of the σ1(ω) curve in Fig. 1a (measured here or replotted from [22]) is not stated (P-52).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: ΔR/R ∝ n and E² scaling at 2 eV

**Check.** Fig. 1c shows |ΔR/R|max and Aphonon following E² over 0.45–2 MV/cm. For above-gap pumping, linear absorption should give E², so the data match. The proportionality ΔR/R ∝ n is the leading term of a Taylor expansion in n (S3A). The same argument is made in [12] (read [C-001], S8 of that paper: "the resulting relation of ∆R(ω) ∝ n has been frequently used"). One inconsistency: the Fig. 1 caption defines |ΔR/R|max as the "transient extremum ... near time-zero", while S3A says ΔR/R "is evaluated at a pump–probe delay of 500 fs" (Q-11). Both are plausible proxies, but the paper should say which was used.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: 27 GHz longitudinal acoustic phonon

**Check.** [26] (Sahu et al., read [C-010]) reports "an oscillation at 27 GHz, which can be assigned to the longitudinal coherent acoustic phonon" in NiPS3 with a 1.57 eV probe, nearly the same probe energy as here. [25] (Wright et al., read [C-009]) assigns Brillouin peaks at 27 GHz in NiPS3 to LA phonons. The phase φ = −0.14π (S4) is consistent with displacive generation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: ΔR/R and Aphonon used interchangeably as relative probes of n

**Claim (verbatim).** "We therefore identify both the transient reflectivity amplitude and the coherent phonon response as independent relative probes of n, and use them interchangeably throughout this work." (p. 2)

**Internal evidence.** The two proxies agree in the regimes where they were calibrated: linear absorption (Fig. 1c, E²) and two- and three-photon absorption (Fig. 2c,d, E⁴ and E⁶). In the crossover regime, which carries the headline, no dataset shows both proxies. Fig. 3a–c uses only |ΔR/R|max and Fig. 3d–i uses only Aphonon (caption). The MIR traces have no |ΔR/R|max "due to different sampling in the time domain" (Fig. S10, S11 captions). So the claim that the two probes are interchangeable is tested experimentally only where the excitation is perturbative. S3 adds two model arguments for the strong-field regime. First, a 1D two-band SBE model in which total excitation energy tracks carrier number to within a few tenths of an eV per pair (Fig. S7). Second, Hubbard-model maps adapted from [36] in which nqp, |ΔEkin| and Aph share the same "threshold landscape" (Fig. S8). Neither is a measurement on NiPS3. S3D itself concedes that "exact proportionality is not expected".

**Literature.** [36] (read, arXiv version [C-005]) contains the acoustic-phonon calculation (its Sec. V, Fig. 10) that Fig. S8 adapts. It is a model of a square-lattice Hubbard system, not NiPS3.

**Alternatives.** In the strong-field regime the phonon amplitude could pick up contributions not proportional to the carrier number: energy deposited per pair that varies with field, heating, or impulsive stimulated Raman scattering. S3D argues ISRS would scale as E² and is not seen in the multiphoton regime. In the tunneling regime, however, the measured Aphonon itself scales close to E² at 0.42 eV (C-05), so that argument does not exclude an E²-like contribution there.

**Standard practice.** Validating a proxy in the regime where it is used (P-11, P-27, P-59) would mean showing both proxies on at least one crossover-regime dataset, for example 0.56 eV, where |ΔR/R|max is available.

**Strongest reading.** Both observables are established as proportional relative probes of n for linear, two-photon and three-photon excitation. Model calculations make it plausible that this continues in the crossover, but there it is not shown experimentally.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption ("In (a)-(c), n is determined from |∆R/R|max and in (d)-(i) it is determined from Aphonon"); paper: Figs. 1c, 2c,d; paper: S3; C-005
- **Would settle it:** Field dependence at one crossover-regime photon energy, such as 0.56 eV, extracted from both |ΔR/R|max and Aphonon on the same scans.

### A-06: Pump pulse duration "∼100 fs"

**Claim (verbatim).** "Both near-infrared and mid-infrared pulses have ∼100 fs pulse duration at the sample position (Supplementary Text S2)." (Methods, p. 7)

**Internal evidence.** S2 gives τpump ≈ 75 fs for NIR (from a 100 fs cross-correlation with a 65 fs probe: √(100² − 65²) = 76 fs, consistent) and τpump = 125 fs for MIR (from a 140 fs cross-correlation: √(140² − 65²) = 124 fs, consistent). The pulses therefore differ by a factor of 1.67, not ∼100 fs each. The Hubbard simulation uses 100 fs. The paper does not say which duration was used to convert fluence to peak field in each regime (P-5, P-30). If 100 fs was used for all, the NIR fields would be underestimated by √(100/75) ≈ 1.15 and the MIR fields overestimated by √(125/100) ≈ 1.12. Ep (∝ E²) would then be off by about 25–30%.

**Standard practice.** Cross-correlation and coherent-artefact methods are appropriate. A Gaussian shape is assumed (P-33), and the probe FROG retrieval is not shown (P-35).

**Strongest reading.** Pulse durations are measured and roughly constant within each photon-energy scan (Fig. S4), and are 75 fs (NIR) and 125 fs (MIR).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods p. 7; paper: S2, Figs. S3–S4
- **Would settle it:** A statement of the pulse duration and spatial convention used for each fluence-to-field conversion, with the resulting field uncertainty.

### A-07: Internal field Eint = Ea/2

**Check.** For normal incidence the amplitude transmission is 2/(1 + n). With ε1 ≈ 9 (n ≈ 3) this gives 0.5, so the factor of one half follows. It neglects the 15° incidence and in-plane anisotropy, both of which are small corrections. [22] does not quote ε1 in the text read [C-002]; the paper also cites S[22] and DFT values (S[6]), which were not read for this point. The factor is plausible to within about 10–20%.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (D-01), A-05 (C-04, C-05), A-07 (C-03, D-04)
- Registry changes made in this phase: none
