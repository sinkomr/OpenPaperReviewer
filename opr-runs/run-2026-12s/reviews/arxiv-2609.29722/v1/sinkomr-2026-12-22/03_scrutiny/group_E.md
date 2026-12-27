# Group E

### E-01: Band gaps of the fabricated design

**Check.** Fig. 8(a) shows PhC bands below about 362 MHz and above about 405 MHz, consistent with 361–406 MHz. The σz-symmetric range to 605 MHz is not plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(a)
- **Summary:** Fig. 8(a) shows a guided-mode window consistent with the common gap.

### E-02: AS contribution suppressed

**Claim (verbatim).** "Since such a response is not observed experimentally, the contribution of AS modes is strongly suppressed." (Sec. IV)

**Internal evidence.** AS modes have no volumetric strain at z = 0. No analysis of line asymmetry or of a doubled response is shown.

**Literature.** Ref. 43 states that at the mid-plane shear strain dominates for AS and gives a quadratic, one-sided response that would skew the time-integrated line [C-001].

**Alternatives.** A weak quadratic response could be present below the noise; piezoelectric coupling is not discussed in Sec. IV although Ref. 43 treats it.

**Standard practice.** P-6.

**Strongest reading.** AS modes couple to mid-plane QDs only at second order and are expected to be weak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 8(c); C-001
- **Would settle it:** Fit the lines for the asymmetry or second-order broadening a quadratic response would give.
- **Summary:** Symmetry supports weak AS coupling at mid-plane; the absent response is asserted without a line-shape analysis.

### E-03: SAW excitation selects σy-even modes

**Check.** A SAW incident along the waveguide axis on a mirror-symmetric device drives mainly σy-even modes; Ref. 43 reports that such IDT experiments predominantly generated AS and SS modes [C-001]. Ref. 55 (abstract only) studies SAW-to-nanobeam conversion by simulation and does not by itself settle it for this plate [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-001; C-005
- **Summary:** Mirror symmetry of the drive supports it.

### E-04: A resonance in the QD line broadening

**Claim (verbatim).** "observing a clear resonance in the spectral broadening of the photoluminescence emission from an embedded quantum dot" (Abstract; Sec. IV, Fig. 8(c,d))

**Internal evidence.** Fig. 8(c) shows the line smearing in a narrow band; Fig. 8(d) rises about five times above the off-resonance level with several points on the peak (0.25 MHz steps). Read peak: 397.7 ± 0.3 MHz.

**Literature.** QD line broadening is an established local strain probe [C-003], [C-004].

**Alternatives.** An IDT or electrical resonance would appear at other positions too; Fig. 12(c,d) show no matching sharp feature at the PhC point, and the waveguide map has a different structure. Heating would shift rather than sharply broaden.

**Standard practice.** One QD on one device (P-15); adequate for an observation, not for reproducibility.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8(c,d)
- **Summary:** The peak near 397.7 MHz is clear in both the raw map and the extracted width.

### E-05: Quality factor

**Claim (verbatim).** "The resulting resonance curve yields a mechanical quality factor of Q = 620" (Sec. IV, Fig. 8(d))

**Internal evidence.** f/Δf = 397.7/620 gives Δf = 0.64 MHz. No uncertainty. App. E: 2 µs pulses; line fitted 'with a Lorentzian profile'. The off-resonance value of Fig. 8(d) is about 0.035 meV, not zero.

**Literature.** Refs. 54 and 51 fit a sinusoidally time-modulated Lorentzian, so that ΔE is a modulation amplitude [C-003], [C-004].

**Alternatives.** (i) Calculation: a 2 µs rectangular pulse has a power spectrum of FWHM 0.886/2 µs = 0.44 MHz. Convolving it with a Lorentzian reproduces 0.64 MHz for an intrinsic width near 0.35 MHz (Q ≈ 1100). (ii) If ΔE follows strain amplitude, a Lorentzian fitted to amplitude is sqrt(3) wider than the power linewidth (Q ≈ 1100 from this effect alone). (iii) If ΔE is instead a fitted linewidth, its relation to amplitude is nonlinear. The two corrections are not simply additive; the direction is that Q = 620 is likely low.

**Standard practice.** P-3, P-19, P-21.

**Strongest reading.** The observed response has f/FWHM of about 620.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(d); App. E; C-003; C-004
- **Would settle it:** State the line-shape model, deconvolve the pulse spectrum or use longer pulses, and give the fit uncertainty.
- **Summary:** 620 is the width of the measured response, not an established mechanical Q.

### E-06: Q against literature

**Claim (verbatim).** "consistent with literature values for similar GaAs phononic structures" (Sec. IV)

**Internal evidence.** The text gives no number for comparison.

**Literature.** Ref. 56: GaAs snowflake membranes 1 µm thick near 0.5 GHz, room temperature; L2 cavity–waveguide loaded Q = 600, 1474, 1454 at separations 1, 2, 3; isolated cavities up to 4200 [C-002]. 620 matches their most strongly loaded case, not their separation-2 case.

**Alternatives.** Different thickness, temperature and measurement method make the comparison loose.

**Standard practice.** P-4.

**Strongest reading.** 620 is within the order of magnitude of GaAs snowflake devices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Name the comparison value and conditions.
- **Summary:** The cited work reports loaded Q of 600–1474 and up to 4200 in thicker membranes at room temperature.

### E-07: No response on the PhC inside the gap

**Check.** Fig. 12(c): strong broadening below about 360 MHz, a narrow line from 361 to 406 MHz. It is one QD and a qualitative comparison, and it also shows none above the gap, which the paper ascribes to weak excitation without a test.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12(c)
- **Summary:** The PhC map shows modulation below the gap and none inside it.

### E-08: No waveguide modulation in PhC band ranges

**Claim (verbatim).** "In the frequency regions corresponding to the PhC bands, no pronounced waveguide-related QD modulations are observed." (App. F)

**Internal evidence.** Fig. 12(d) at 325–360 MHz, inside the lower PhC bands, shows wide, strongly modulated lines comparable with those between 360 and 385 MHz. Weaker broadening also appears above 406 MHz.

**Literature.** Not applicable.

**Alternatives.** The authors can read 'waveguide-related' as meaning specific to the waveguide: Fig. 12(c) shows modulation below the gap on the PhC point too. On that reading the claim holds in a narrower form, but the maps are not compared quantitatively.

**Standard practice.** P-14.

**Strongest reading.** The waveguide point shows no modulation in the PhC bands that can be told apart from that of the extended PhC modes; it does show strong modulation below the gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12(c,d); App. F
- **Would settle it:** A plot of ΔE against frequency for the PhC and waveguide points.
- **Summary:** Modulation below the gap is strong at the waveguide point; it is at most not specific to the waveguide, since the PhC point shows it too.

### E-09: Gap features attributed to the SS guided mode

**Check.** The SS branch spans the gap (Fig. 12(b)) and the drive and QD selectivity disfavour the others (E-02, E-03). The many sharp features are probably standing waves in a finite guide (speculation); no transmission test is made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12(b,d); C-001
- **Summary:** The features fall in the SS range and other branches are suppressed by symmetry.

### E-10: Experimental evidence of cavity–waveguide coupling

**Claim (verbatim).** "we provide experimental evidence for cavity–waveguide coupling in a GaAs phononic crystal membrane" (Abstract; Secs. IV, V)

**Internal evidence.** Shown: a resonance at the cavity QD (E-04), modulation at a waveguide QD in the gap (E-09), none at a PhC QD (E-07). The cavity map covers 390–405 MHz only, and the cavity drive was 27 dBm against 25 dBm elsewhere. Calculation from the paper's FEM values: golden-rule loading Δf_wg = 4π g² L/v_g (both directions; units Hz² m / (m/s) = Hz), with g = 0.105 MHz, L = 11 × 4 µm = 44 µm and v_g ≈ 4.7 km/s from the SS slope in Fig. 9, gives 1.3 kHz; the SA branch adds about a third as much. So Q_wg is about 2 × 10^5 against a measured 620: waveguide loading is under 1% of the width. A factor-3 error in g changes this by 9 and not the conclusion.

**Literature.** Ref. 56 establishes coupling in a comparable GaAs device by the change of loaded Q with separation [C-002].

**Alternatives.** (i) Excitation through the finite PhC barrier or the substrate and membrane edges, not through the guide: not excluded; the PhC point is one location farther from the cavity. (ii) A resonance of the cavity alone would look the same whatever its coupling.

**Standard practice.** P-5, P-6, P-10, P-20 not met.

**Strongest reading.** A localized mechanical resonance is excited in a cavity beside a waveguide, consistent with drive through the guide. Sec. V's wording, 'proof-of-principle evidence consistent with cavity–waveguide coupling', is about as far as the data go.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 8; Fig. 12; C-002
- **Would settle it:** Cavity response or loaded Q at two or more cavity–waveguide separations, or a device without the waveguide or with it interrupted.
- **Summary:** A cavity resonance is seen, consistent with excitation through the waveguide, but no measurement depends on the coupling.

### E-11: SSS is the only cavity mode near 398 MHz

**Claim (verbatim).** "Among the cavity modes, the SSS mode is the only one located in the vicinity of the experimentally observed resonance at 398 MHz." (Sec. IV)

**Internal evidence.** Fig. 9 plots 393–395.5 MHz only. The simulated spectra of Figs. 2–7 are for a different geometry: d/a = 220/760 = 0.29 in Ref. 43 against 220/4000 = 0.055 here.

**Literature.** Ref. 56 found five modes of a GaAs snowflake L2 cavity within 0.50–0.58 GHz [C-002], so L2 spectra can be dense.

**Alternatives.** Another cavity mode, or a guided-mode or device resonance, near 398 MHz. Order-of-magnitude estimate (assumption: mode density scales like the 3 GHz L2 design, 23 modes over 1.2 GHz): mean spacing near 7 MHz at 395 MHz, comparable to the offset being interpreted.

**Standard practice.** P-2: the computation that supports the assignment should be shown.

**Strongest reading.** A simulated SSS mode exists at 394.4 MHz with large strain at the QD position.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV; Fig. 9; Fig. 2(a); C-002
- **Would settle it:** The computed frequencies and symmetries of all L2 modes of the fabricated geometry, 361–406 MHz.
- **Summary:** No mode list for the fabricated design is given.

### E-12: Agreement of 398 and 395 MHz

**Claim (verbatim).** "The observed resonance at approximately 398 MHz is in good agreement with the corresponding cavity resonance near 395 MHz predicted by finite-element simulations." (Abstract; Secs. IV, V)

**Internal evidence.** Measured 397.7 ± 0.3 MHz (read), simulated 394.4 MHz (Fig. 9; quoted as 395). Difference 3.3 MHz = 0.8% = about five measured linewidths. No tolerance from lithography, thickness, elastic constants or mesh is given.

**Literature.** Ref. 56 reports that GaAs elastic anisotropy is essential to predict these frequencies [C-002]; the paper does not say what constants were used.

**Alternatives.** A chance match with any of several L2 modes (E-11).

**Standard practice.** P-3, P-4.

**Strongest reading.** The measured resonance lies within 1% of a computed SSS cavity mode that would couple to the QD.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-11
- **Basis:** paper: Fig. 8(d); Fig. 9; Sec. IV
- **Would settle it:** Simulation from measured dimensions with an uncertainty, plus a second matched feature (spatial map or another mode).
- **Summary:** The frequencies differ by 0.8%, but without a mode list or uncertainty the closeness does not identify the mode.

### E-13: Response expected to be dominated by SS

**Check.** Fig. 9 gives 0.209 MHz (SS) against 0.075 MHz (SA), and SA is disfavoured by the drive (E-03). This is an expectation conditional on the SSS assignment (E-12), worded as such.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; Sec. IV
- **Summary:** SS has the larger splitting and SA is weakly driven.

## Group E summary

- Verdicts: 6 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-11
- Registry changes made in this phase: none
