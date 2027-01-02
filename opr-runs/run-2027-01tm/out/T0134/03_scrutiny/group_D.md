# Phase 3: Group D: Axion-insulator model

### D-01: Imaginary rotation linear in f, microradians

**Claim (verbatim).** "we predict that the TME produces an imaginary Faraday rotation that is linear in frequency and has a magnitude on the order of microradians" (Abstract; Fig. 4b)

**Internal evidence.** Reproduced with an independently written boundary-condition solver (10 nm, n=10, substrate 3.5, sheets +/-e^2/2h): Im = 1.235 urad at 1 THz and 45 degrees, 5.53 urad at grazing incidence, Re = -5.5 nrad; QAH case 4.14 mrad and 16.4 urad.

**Literature.** Consistent with thin-film electrodynamics.

**Alternatives.** Not needed for an ideal model.

**Standard practice.** Ideal lossless sheets assumed. (P-12)

**Strongest reading.** As written, for ideal frequency-independent surfaces.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Independently reproduced.

### D-02: Slope reflects the 4D QHE coefficient

**Claim (verbatim).** "its slope directly reflects the 4D-QHE response coefficient" (Abstract)

**Internal evidence.** In the ideal model slope is proportional to sigma_H times d times an optical factor (Im = 1.24 urad at n_sub=3.5 but 0.54 at n_sub=1; 12.3 at 100 nm). So d, n_sub and angle must be known. The supplement (SM p.11) shows that a constant imaginary offset leaves the slope unchanged and says a frequency-dependent residual "can also contribute"; the abstract and conclusion omit this. An imaginary net Hall term rising linearly to 3e-4 e^2/h at 1 THz equals the 10 nm signal. Slope fits (0.2-2 THz) with a Drude residual of net 0.01 e^2/h give 3.8 (10 fs) and 8.9 urad/THz (100 fs), against 1.24 ideal.

**Literature.** The paper's Drude check varies sigma_L only.

**Alternatives.** Residual unbalanced surfaces with scattering; magnetization-odd dispersion elsewhere. Gapped surfaces below the gap (p.2) would give none; mobile in-gap carriers would. Fig. S9 (another, gated film) shows dc net Hall below 1e-3 e^2/h; that level still biases the slope by 21-62%.

**Standard practice.** A test would separate these, for example by thickness or configuration dependence. (P-7)

**Strongest reading.** In an ideal, balanced, lossless film of known geometry the slope is proportional to the surface Hall conductance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 6-7, SM Eqs. 57-58
- **Would settle it:** Measure Re and Im across the field sweep with microradian precision and model a frequency-dependent residual Hall conductance.
- **Summary:** Holds only for ideal surfaces and known geometry.

### D-03: Real part below 10 nrad

**Claim (verbatim).** "the real part θF′ is essentially zero (below 10 nrad)" (p.4)

**Internal evidence.** Fig. 4c uses d = 10 nm (caption). My solver gives -5.5 nrad at 10 nm but -0.54 urad at 100 nm, the thickness the paper proposes for the experiment (it scales as d^2).

**Literature.** —

**Alternatives.** —

**Standard practice.** — (P-12)

**Strongest reading.** Below 10 nrad for a 10 nm film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c caption, p.5
- **Would settle it:** State the thickness and give the 100 nm value.
- **Summary:** At 100 nm the ideal real part is about 0.5 urad.

### D-04: Asymmetry can be corrected

**Claim (verbatim).** "by monitoring the real-part signals in addition to the imaginary part signals of the Faraday measurements, one can obtain the correct single-surface charge density per unit magnetic field originating from the TME" (p.4; SM Eqs. 56-57)

**Internal evidence.** Eq. 57 uses a ratio R'/R (0.0040 by my calculation at 10 nm) valid for a real, frequency-independent offset. The paper's observable is the slope (SM Eq. 58), which a constant offset does not change. With a Drude residual (2 xi = 0.01 e^2/h), the corrected slope is 3.8 (tau = 10 fs) or 8.9 urad/THz (100 fs), against a true 1.24; at 0.001 e^2/h it is 1.49 or 2.0. The supplement states that such a residual can contribute (SM p.11) but gives no correction; the main-text claim omits the caveat.

**Literature.** Dispersive Hall response is routinely analysed in THz work [C-002].

**Alternatives.** A frequency-independent offset, which the correction and slope handle.

**Standard practice.** The correction should be shown for a complex, dispersive residual. (P-7)

**Strongest reading.** Correct for real, frequency-independent sheet offsets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Eqs. 56-57, Fig. S6
- **Would settle it:** Redo Fig. S6 with a Drude or disorder-broadened residual Hall conductance.
- **Summary:** Fails for a dispersive residual Hall response.

### D-05: Asymmetry error bounds

**Claim (verbatim).** "As long as |ξ|/η ≲ 10−2 , the asymmetry-induced contribution to Im[θF ] is more than one order of magnitude smaller than the signal from η. Even for a sample as thick as 100 nm, the resulting systematic error does not exceed 1 µrad." (SM asymmetry section)

**Internal evidence.** My solver at xi/eta = 0.01: contribution 0.164 urad against 1.235 (ratio 7.5, not above 10) at 10 nm; 1.64 urad at 100 nm. This agrees with Fig. S6b, where xi = eta0 adds about 16-17 urad.

**Literature.** —

**Alternatives.** —

**Standard practice.** — (P-12)

**Strongest reading.** About 13% of the signal at xi/eta = 0.01; 1.6 urad at 100 nm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6b
- **Would settle it:** State the condition as |xi|/eta below about 0.007 for a factor of ten, and below about 0.006 for 1 urad at 100 nm.
- **Summary:** Both bounds are exceeded at the stated limit.

### D-06: Drude longitudinal correction small

**Claim (verbatim).** "Replacing the constant σL with σ(ω) changes Im[θF ] by less than 0.3% over the frequency range shown" (SM Drude section)

**Internal evidence.** My solver with sigma_L = 0.5 e^2/h on both surfaces changes Im by 0.3%, so a dispersive sigma_L cannot change it by much more. It does not cover Hall dispersion (D-04).

**Literature.** —

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** As written, for sigma_L only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S8
- **Summary:** Consistent with an independent estimate.

### D-07: Thickness scaling

**Claim (verbatim).** "if the sample thickness reaches 100 nm [11], the theoretical rotation angle will be on the order of 10 µrad" (p.5)

**Internal evidence.** Solver: 12.3 urad at 100 nm, 45 degrees, 1 THz.

**Literature.** Zhuo et al. report an axion-insulator state in a sample about 106 nm thick [C-009].

**Alternatives.** —

**Standard practice.** — (P-12)

**Strongest reading.** As written for the ideal model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; C-009
- **Summary:** Reproduced; the thickness has been grown.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
