# Group D: Interpretation and mechanism

### D-01: The suppression is X-ray-induced valence-bond dephasing

**Claim (verbatim).** "Comparing a valence-sensitive structurally forbidden reflection with a simultaneously measured lattice Bragg peak reveals valence-bond dephasing on sub-20-fs timescales" (abstract)

**Internal evidence.** The observation is that R falls with nominal delay (C-01). Two features of the paper's own data oppose reading the fall as caused by the preceding X-ray dose.
1. No dose dependence. At fixed delay the fluence was varied 25-fold, and up to about 30 fs R does not change (Fig. 4B). The only fluence dependence seen, at later times, is in the opposite sense: more dose, less suppression. The model builds this in: ΔR0·G(t, τ) has no fluence argument, so it predicts the same 2.13 % suppression as F_end → 0, where the paper says it must vanish (p. 7).
2. Size. Calculation: the paper's 0.92 meV/atom at 50 fs (lowest fluence), divided by 3.66 eV per electron-hole pair [C-001], gives at most 2.5×10^-4 pairs per atom, or 6×10^-5 of the four valence electrons, even if the cascade were complete (3.66 eV was measured for 50-1500 eV photons). The fitted suppression at 50 fs is about 19 % of the intensity, 10 % of the amplitude: some 1000 times more. At 30 fs it is about 13 % with less dose. At the highest fluence (25 times the dose) the shortfall is still tens of times. The assumption is that one excitation removes of order one electron's share of bond scattering; a factor of ten either way does not close the gap.
3. The paper's reply. Page 7 says the model does not describe the F_end → 0 limit, which would allow a response already saturated at these fluences. A loss of only about 10 % of the amplitude that no longer grows with 25 times more excitation is not explained, and the excited-state calculation that might do so is deferred (p. 7).

**Literature.** Silicon simulations find that excited-electron numbers rise with fluence and pulse length, at 1-10 µJ/µm², 30 to several thousand times the full fluences here [C-009]. An XFEL study reports excitation on about 10 fs under intense pumping (abstract only) [C-008].

**Alternatives.** The paper checks beam position against setting (Figs. S4, S5), subtracts local background (p. 23) and compares shot fluctuations (p. 24); none of these shows R flat without dose. Anything that depends on the delay setting (the central electron energy) but not on attenuation would produce exactly this pattern: the changing bunch slice that lases at E_Bragg (pointing, divergence, position, seen differently by two rocking curves of different width and offset, Fig. S1), its arrival-time spread, or setting-dependent background and detector response at very low counts. Which, if any, acts is not known. Fig. S5 shows vertical beam drift of about 20 µm at late settings.

**Standard practice.** A null: the same energy scan with no preceding dose (monochromatised or unchirped beam), which should give flat R (P-4). The monochromator was available (p. 25) but no such scan is shown.

**Strongest reading.** R = I222/I220 changes by roughly 20-25 % across the delay settings, identically for all fluences early on. An X-ray-induced, dose-driven electronic origin is not shown, and the data argue against it.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, Table S1, p. 7; C-001
- **Would settle it:** the same delay-setting scan with the preceding part of the spectrum removed; if R still falls, the fall is instrumental.
- **Summary:** Suppression ignores a 25-fold dose change and is far larger than excitations allow.

### D-02: Effect present where direct ionization is negligible

**Claim (verbatim).** "even at fluences where direct ionization is negligible." (abstract)

**Internal evidence.** The doses are indeed small (D-03). The claim that an ionisation-driven dephasing is nevertheless seen rests entirely on D-01. At the lowest fluence, direct and secondary ionisation together affect below 10^-4 of valence electrons at 50 fs (calculation in D-01; about 1 % at most at the highest fluence and 125 fs), so "negligible ionisation" and a 10 % loss of bond amplitude are in conflict.

**Literature.** No source opened reports a bond-charge change of this size at such doses.

**Alternatives.** As in D-01.

**Standard practice.** A tier-3 result of this kind needs the null measurement and a mechanism with the right magnitude (P-9, P-15); the paper defers the mechanism to future calculation (p. 7).

**Strongest reading.** R varies with delay setting at settings where the accumulated dose is very small.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4B, p. 7; C-001
- **Would settle it:** an excited-state calculation of F222 at 10^-4 excitations per electron, with the null measurement.
- **Summary:** No mechanism or control supports a large effect at negligible ionisation.

### D-03: Dose is three orders below damage thresholds

**Check.** 0.92 meV against 0.65 eV is a factor of 710, "nearly three orders". The thresholds appear in the cited simulation paper [C-002]. 0.22 nJ/µm² with a 29 µm absorption length in Si gives 0.9 meV/atom (reviewer estimate, tabulated attenuation coefficient recalled, not opened). The t² profile behind 0.22 nJ/µm² would overstate, not understate, the early dose (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 7; C-002
- **Summary:** Arithmetic and cited thresholds agree.

### D-04: Outer electrons shown to be more susceptible

**Check.** The fall of R is read as selective damage to outer electrons (Fig. 4 caption). Since the fall does not follow the dose (D-01), the figure does not show damage susceptibility; greater susceptibility of valence electrons is expected on general grounds but is not what is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Fig. 4B
- **Would settle it:** the null measurement of D-01.
- **Summary:** The ratio's fall is not shown to be damage.

### D-05: Agreement with optical few-femtosecond responses

**Claim (verbatim).** "It is virtually independent of fluence and agrees with the few-femtosecond electronic response reported in optical studies of silicon" (p. 6)

**Internal evidence.** Fitted τ = 18.6 ± 2.1 fs; independence of fluence is imposed by the model, one τ for all traces.

**Literature.** The sources report about 450 as (step rise, XUV) [C-005], 5.2 fs (10-90 % rise of absorption) [C-003] and 10 fs momentum relaxation with other constants of 4 to 150 fs [C-004], all after near-infrared excitation and measuring different quantities. None measures X-ray-driven bond charge.

**Alternatives.** Any sub-50 fs time could be matched to one of these.

**Standard practice.** Compare like quantities (P-7).

**The paper's qualification.** Page 6 says the cited studies assume different excitation mechanisms and energy densities and claims only a common fast carrier response; the fit and the abstract do not rest on them.

**Strongest reading.** Optical excitation of silicon produces electronic responses from below 1 fs to beyond 100 fs; τ lies inside that range, which does not test it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-004; C-005
- **Would settle it:** a calculation predicting τ for X-ray excitation of F222.
- **Summary:** Different excitation and quantities; 18.6 fs does not match 0.45-5 fs.

### D-06: Support from Inoue et al.

**Check.** The abstract of [12] reports X-ray-induced electron excitation in Si on about 10 fs and delayed disordering [C-008]; it does not mention (222), and the full text is not reachable here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** the full text of ref. 12, with its fluence and (222) data.
- **Summary:** The full text of the cited source was not reachable.

### D-07: Restoring term is a coherent optical phonon

**Claim (verbatim).** "We attribute the restoring term ΔRph to a coherent displacement of a zone-center optical phonon of silicon" (p. 6)

**Internal evidence.** The fluence-dependent recovery is real (C-02). The oscillation is described only as "recognizable" in one trace. The model lets a sublattice displacement settle at a fluence-dependent equilibrium F/(F+Fs).

**Symmetry (derivation).** The zone-centre optical mode of Si is the triply degenerate Γ25' (T2g) mode. A linear force on coordinate u_i requires the excitation to have a component of the same symmetry. An excited population that keeps the cubic symmetry is A1g, so the force is zero; only a polarisation- or direction-dependent (anisotropic) excitation, a field or a spatial grating can supply it. A lasting equilibrium shift that grows with fluence, as in bismuth's fully symmetric mode, is therefore not expected. The beam is linearly polarised (p. 22), so a brief anisotropic component is not excluded, but the paper makes no such argument. Optical work sees the mode in the Γ25' geometry only [C-007].

**Literature.** The hard X-ray transient-grating study saw 16 THz modulation at (222) with a spatially periodic pump, fitted it as a guide to the eye and calls the mechanism unclear [C-006]. It does not test displacive drive by a uniform pulse.

**Alternatives.** The fluence-dependent recovery could come from a change in I220, from anharmonic lattice heating of the (222) structure factor, from a setting-dependent effect that scales with intensity, or from detector response; none is examined (P-5, P-16).

**Standard practice.** An oscillation resolved over at least a period with a polarisation or azimuth dependence.

**Strongest reading.** Higher fluence raises R at late times, and an undamped oscillator form with about 15 THz fits it somewhat better than an instantaneous form.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4B, Eqs. S5-S7; C-007; C-006
- **Would settle it:** azimuth or polarisation dependence of the recovery matching the Raman tensor.
- **Summary:** Identification rests on a fit; the assumed displacive drive conflicts with symmetry.

### D-08: Fitted frequency matches the optical mode

**Check.** Table S1 gives 15.1 ± 1.5 THz against 15.6 THz. In Fig. 4C the minimum (χ² about 503) lies 17 below the instant-drive limit (about 520) and 12 below a second minimum near 24 THz (about 515); divided by χ²ν = 2.27 these are about 7 and 5, a preference of roughly 2 to 3 standard deviations that assumes the oscillator model and time axis are right (P-11, B-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C, Table S1
- **Would settle it:** the frequency fit repeated with the measured time profile.
- **Summary:** Numerically consistent but weakly preferred and model-dependent.

### D-09: Ref. 31 shows hard X-rays drive the mode

**Check.** The source reports 16 ± 0.7 THz at (222) after a 5 keV, about 7 fs pump [C-006], as quoted. Its pump is a transient grating, the fit is a guide to the eye and the authors say the mechanism remains unclear, so it supports that the mode can appear, not that a uniform pulse drives it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** an observation with a single uniform X-ray pump.
- **Summary:** Supports in part; grating geometry differs from this experiment.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-07
- Registry changes made in this phase: none
