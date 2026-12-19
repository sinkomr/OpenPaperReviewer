# Group E: The 1.4 THz coherent oscillation

### E-01: Fit parameters of the oscillation

**Claim (verbatim).** "yielding a period of T = 715.9 ± 13.2 fs (frequency f = 1.397 THz), decay time of τ = 411.8 ± 29.3 fs, and phase of φ = 26.6 ± 4.6°" (Results, p. 15)

**Internal evidence.** Fig. 3a shows the residual and the fit; the residual is clearly oscillatory with a period near 0.7 ps (minimum at about 0.28 ps, maximum at about 0.65 ps). The frequency follows from the period: 1/0.7159 ps = 1.397 THz, with an uncertainty of 1.8% (±0.026 THz) that the text does not give. The uncertainties are statistical standard errors of one model (single-exponential background, 30-fs response); the background time constant, the fit window and the treatment of time zero are not reported, so the errors do not include model dependence (E-09). The decay time is 0.58 of a period, so the trace contains about 1.5 visible cycles.

**Literature.** Not applicable.

**Alternatives.** A different background form would change the residual (P-11).

**Standard practice.** The parameters of every fit component and the sensitivity to the background model (P-9, P-11).

**Strongest reading.** A damped oscillation of period about 0.72 ps and decay about 0.4 ps is present in the superlattice trace after subtraction of a stepped-exponential background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Methods pp. 27-28
- **Summary:** a damped oscillation near 1.4 THz is visible and the quoted frequency follows from the period; errors are statistical for one background model.

### E-02: "A single, well-defined frequency"

**Claim (verbatim).** "showing that its spectral weight is dominated by a single, well-defined frequency of ~1.4 THz" (Results, p. 15)

**Internal evidence.** Fig. 3b: the FFT peaks at about 1.4 to 1.5 THz with amplitude about 0.35 (arb.), with neighbouring features of 0.2 to 0.3 at about 0.8 to 1.2 THz and about 2 THz; the peak is about 1 THz wide. A damped sinusoid with τ = 0.41 ps has a Lorentzian full width of 1/(πτ) = 0.77 THz, and a 3.5-ps window resolves about 0.29 THz, so the width is mostly the damping and the window. The window and any apodization are not stated. With about 1.5 cycles, two modes between about 1 and 2 THz cannot be separated.

**Literature.** Not applicable.

**Alternatives.** Two or more modes within 1 to 2 THz.

**Standard practice.** Window and apodization stated; mode count tested by fits with one and two components (P-9, P-11).

**Strongest reading.** The spectrum has one dominant broad peak centred at about 1.4 to 1.5 THz; "well-defined" is more than the width and window support.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** a one-mode against a two-mode fit and the FFT window.
- **Summary:** one broad peak near 1.4 to 1.5 THz; its width is set by the damping and window, so a single sharp frequency is not shown.

### E-03: Acoustic deformations cannot give 1.4 THz

**Check.** For a 100-nm film and 5.88 nm ps-1 the fundamental longitudinal standing-wave frequency is v/(2d) = 5.88 / 200 ps-1 = 0.029 THz = 29 GHz. A macroscopic shear strain has a lower sound velocity and a similar thickness, so it is also in the gigahertz range. Both are far below 1.4 THz. The argument is sound for q → 0 acoustic modes; it does not address other modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 16-17
- **Summary:** acoustic film modes lie near 30 GHz, about 50 times below the observed frequency.

### E-04: Assignment to an interlayer-shear-like mode of the W layer

**Claim (verbatim).** "This frequency correspondence suggests an optical-phonon-like shear motion within the W layer, involving coherent, time-dependent, anti-phase displacements of the Fe2+-rich and Fe3+-rich sheets away from their static, charge-ordered registration, δ." (Results, p. 17)

**Internal evidence.** The only evidence for the assignment is that 1.4 THz (46.6 cm-1) is near interlayer shear frequencies of graphite (43 cm-1 = 1.29 THz) and MoS2 (32 cm-1 = 0.96 THz). The ratio to the graphite value is 1.08, to the MoS2 value 1.46. No lattice-dynamics calculation, Raman or THz spectrum of YbFe2O4 or LuFe2O4 in this range, polarization or geometry dependence of the oscillation, or symmetry argument is given.

**Literature.** Tan et al. report the interlayer shear Raman peak at about 43 cm-1 in bulk graphite [C-008, abstract]; Zhao et al. report ultralow-frequency shear modes in few-layer MoS2 and WSe2, described by a nearest-neighbour linear chain [C-009, abstract; the 32 cm-1 value was not seen in the abstract]; Pizzi et al. is a general method paper [C-007, abstract; the 100 cm-1 boundary was not seen in the abstract]. These are van der Waals materials whose layers are bound weakly; the two Fe sheets of a W layer are bonded within a bilayer of edge-sharing FeO5 bipyramids, a different force-constant regime, so the frequency comparison carries no information about the mode here. A THz study of bulk LuFe2O4 reports a collective charge-density mode at 0.85 to 1.15 THz [C-006, abstract].

**Alternatives.** A mode involving the Yb-O layers against the W layer; an optical phonon with a different eigenvector; a collective charge-density (amplitude or phase) mode of the charge order itself, which would make η itself oscillate; a mode with c-axis character that the (0 0 9) reflection is not sensitive to at the sampling shown (B-06).

**Standard practice.** A mode assignment rests on something that fixes its symmetry or eigenvector (P-25; unverified judgement).

**Strongest reading.** A coherent, non-acoustic oscillation of 1.4 THz is present (E-03). Its eigenvector and character are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 17; C-006, C-007, C-008, C-009
- **Would settle it:** a lattice-dynamics calculation or Raman, THz or inelastic-scattering data on the compound, giving the mode symmetry and eigenvector.
- **Summary:** assignment by frequency coincidence with weakly bonded van der Waals shear modes, with no spectroscopy or calculation on this material.

### E-05: Breathing excluded, in-plane shear identified

**Claim (verbatim).** "This excludes breathing-type motion of comparable amplitude and identifies in-plane shear as the oscillating coordinate." (Results, p. 17)

**Internal evidence.** The argument is that (0 0 9) is insensitive to in-plane displacements (h = k = 0) and sensitive to c-axis breathing (l = 9), and shows no oscillation (B-06), whereas the (1/3 1/3 14.5) reflection does. No structure-factor calculation gives the response of either reflection per unit displacement, so "comparable amplitude" has no number and the (0 0 9) null has no stated upper limit on a displacement. The intensity and width channels of (0 0 9) are shown only at 2-ps sampling (B-06). Identification "by elimination" assumes the only candidates are in-plane shear and c-axis breathing; other displacements (mixed, rare-earth-sublattice, oxygen) are not considered, and the (1/3 1/3 14.5) reflection is stated to be more sensitive to the c-axis motion.

**Literature.** Not applicable.

**Alternatives.** Any displacement to which (0 0 9) is insensitive and the superlattice is sensitive; a charge-order amplitude mode (E-08).

**Standard practice.** Compute the structure-factor response for the candidate coordinates and compare it with the observed amplitude (P-25).

**Strongest reading.** The (0 0 9) peak position shows no oscillation above about ±0.2 × 10-3 Å-1 in the first 3 ps; that limits a c-axis breathing component by an amount that has not been calculated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: pp. 17-18, Fig. 2a, SI Fig. 4
- **Would settle it:** structure-factor calculations of both reflections for the candidate displacements, with a quoted upper limit from the (0 0 9) data at sub-ps sampling.
- **Summary:** a null in (0 0 9) is real but not converted into a limit on breathing amplitude; the identification is by elimination of two candidates.

### E-06: THz collective mode in LuFe2O4 at a "similar frequency"

**Check.** The abstract of ref. 46 [C-006] reports a low-energy collective excitation in LuFe2O4 whose central resonance frequency hardens from 0.85 to 1.15 THz on cooling from 300 to 40 K, attributed to a charge-density-wave collective excitation. The paper reports this accurately. At room temperature, the temperature of this experiment, the value is 0.85 THz, 40% below 1.4 THz, in a different compound; and the mode is described as a collective charge-density excitation, which is an alternative to a purely ionic shear (E-04, E-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** the cited range is quoted correctly but is 0.85 THz at room temperature and is attributed to a charge-density excitation.

### E-07: Displacive-excitation expression

**Check.** For F = ½aη² + ½KuIS² + g(η0 − η)uIS, ∂F/∂uIS = K uIS + g(η0 − η) = 0 gives uIS = −g(η0 − η)/K, as printed. This is the standard displacive-excitation result: the excited-state quasi-equilibrium is displaced and the coordinate oscillates about it, with a cosine time dependence [C-005, abstract: "oscillations in the reflectivity R are excited with a cos(ω0t) dependence"]. The algebra is correct; the parameters are not given and the model is not fitted, so it is a framework and not a test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 18; C-005
- **Summary:** the equilibrium shift follows from the stated expansion and matches the displacive-excitation picture.

### E-08: The oscillation is of uIS alone; η does not oscillate

**Claim (verbatim).** "The oscillation observed in the (1/3 1/3 14.5) reflection therefore reflects uIS(t) alone, without any accompanying oscillation of η." (Results, p. 18)

**Internal evidence.** The only evidence that η does not oscillate is the SHG trace "apart from a partial recovery within ~1 ps" (p. 18). No fit or FFT of the SHG is shown. Fig. 2c has a minimum of about -0.35 at about 0.25 ps, a rebound to about -0.25 to -0.28 by about 0.7 to 1 ps, and a scatter of about ±0.02 (no error bars). Those are the same delays as the superlattice's first minimum (0.28 ps) and rebound (0.6 ps), and the rebound is about 0.1 against the noise of about 0.02. A 100-fs Gaussian response attenuates a 1.4 THz modulation only by exp(-(2π × 1.4 THz × 42.5 fs)²/2) = 0.93, so the SHG could show it. The SHG drop is 26 to 35%, so a relative modulation like that of the superlattice (3 to 4% of its intensity) would be small, but the observed rebound is larger. Ref. 22 [C-001] attributes the equivalent partial recovery of about 0.29 ps in LuFe2O4 to relaxation of some excited regions, not to a coherent mode, so the SHG rebound has other possible causes, but nothing in the paper decides. The premise that SHG is insensitive to uIS is itself unsupported (F-04).

**Literature.** Ref. 46 [C-006] reports a collective charge-density mode in the same frequency range, which is a candidate for an oscillating η.

**Alternatives.** A coherent charge-order amplitude mode that modulates both η and the superlattice; a sum of the two.

**Standard practice.** The absence of a component in one channel is shown by the same analysis applied to that channel, with an upper limit (P-11, P-13).

**Strongest reading.** The superlattice contains a 1.4 THz oscillation; whether η oscillates is not tested, because the SHG trace was not analysed for it and shows a feature at the relevant delays.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3a, p. 18; C-001, C-006
- **Would settle it:** the SHG trace fitted with the same damped sinusoid, with an upper limit on the amplitude, at the fluence of the X-ray data.
- **Summary:** the SHG trace was not analysed for the oscillation and has a dip and rebound at the superlattice's delays.

### E-09: A phase near the cosine limit supports displacive excitation

**Claim (verbatim).** "The phase obtained from fitting the oscillation residual, φ = 26.6 ± 4.6° (Methods), lies close to the cosine limit (φ = 0°) and well away from the sine limit expected for an impulsively driven mode (φ = 90°), providing independent support for the displacive assignment." (Results, p. 19)

**Internal evidence.** The phase of the residual depends on the background model and the time zero. In Fig. 3a the measured trace has no positive first lobe; it falls from 0 to about -0.03 at about 0.05 ps and to about -0.06 at about 0.1 ps. The positive first lobe (+0.04 at about 0.03 ps) exists in the residual because the fitted background steps to -0.065 within about 0.07 ps, faster than the data. A slower background (finite τbg, not reported) would move the lobe and with it the phase. The 26.6° is 53 fs, 7% of a period, with a statistical error of 9 fs; the time-zero uncertainty (jitter 7 fs r.m.s.; t0 determination not described) and the model dependence are not included. The observable is the intensity of a superlattice reflection, and the relation of its modulation to the coordinate (sign, linear response) is not discussed.

**Literature.** Zeiger et al. [C-005, abstract] predict a cos(ω0t) dependence for displacive excitation of fully symmetric modes. A near-cosine phase is also expected for an impulsive drive that is resonant with the electronic transition, in which the two are not separated by the phase alone (recalled, not checked).

**Alternatives.** Resonant impulsive excitation with a near-cosine phase; a slower electronic drive.

**Standard practice.** Time zero fixed independently, the phase tested against the background model (P-24).

**Strongest reading.** The fitted phase is close to cosine for the model used; its sensitivity to the background and to time zero is not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Methods pp. 27-28; C-005
- **Would settle it:** the phase from fits with a finite-rise background and with time zero fixed from an independent signal.
- **Summary:** a near-cosine phase is fitted, but the early lobe is created by the background model and time zero and model dependence are not quantified.

### E-10: "A phonon mode that follows, not drives, charge-order melting"

**Claim (verbatim).** "A coherent oscillation at ~1.4 THz in the … reflection is consistent with a phonon mode that follows, not drives, charge-order melting" (Abstract)

**Internal evidence.** What stands: a damped 1.4 THz oscillation is present in the superlattice (E-01, E-03); the order of events in the DECP framework is consistent with its near-cosine fitted phase (E-09). What does not: the character of the mode is not determined (E-04); the exclusion of an oscillating η rests on an SHG trace that was not analysed (E-08) and on a calculation-free elimination (E-05); the phase test is model dependent (E-09). The temporal order cannot be read from the data: the oscillation starts at t = 0 inside a 30-fs response while the half period is 0.36 ps, and the melting is itself only a partial step (C-01). The mode is called a "phonon"; the abstract hedges with "consistent with".

**Literature.** Rettig et al. [C-003, full text] report in a manganite a coherent mode at about 2.3 THz which "primarily modulates the lattice, but does not strongly affect the charge order", established by resonant diffraction below and at the Mn K edge with the charge and structural scattering terms separated. The comparison supports the logic; the present experiment has no such separation and the paper names resonant Fe K-edge scattering as needed (p. 22).

**Alternatives.** A collective charge-density mode (E-04, C-006); a mixed charge-lattice mode; a mode that drives part of the initial drop.

**Standard practice.** A "follows, not drives" statement needs the charge and the lattice channels measured independently (P-13, P-24, P-25).

**Strongest reading.** The superlattice shows a damped non-acoustic 1.4 THz oscillation that begins with the electronic drop and has a near-cosine fitted phase, as a displacive response to an abrupt change would. Whether it is a lattice phonon and whether it follows rather than drives are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 2c, pp. 17-19; C-003, C-005
- **Would settle it:** resonant Fe K-edge diffraction separating the charge and displacement terms of the superlattice, with the SHG analysed for the same oscillation.
- **Summary:** a near-cosine, non-acoustic 1.4 THz mode is seen; its lattice character and its ordering relative to the melting are not shown.

### E-11: Manganite precedent for a lattice mode launched by charge-order suppression

**Check.** Ref. 48 [C-003] (arXiv version, full text): "Our finding of a coherent structural mode at around 2.3 THz, which primarily modulates the lattice, but does not strongly affect the charge order, confirms the picture of the charge order being the driving force." The paper's description is accurate. In ref. 48 the separation was made with resonant x-ray diffraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** the cited paper reports a lattice mode launched by charge-order suppression, separated by resonant diffraction.

## Group E summary

- Verdicts: 4 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05, E-08, E-09 (E-10), E-08 (F-01)
- Registry changes made in this phase: none
