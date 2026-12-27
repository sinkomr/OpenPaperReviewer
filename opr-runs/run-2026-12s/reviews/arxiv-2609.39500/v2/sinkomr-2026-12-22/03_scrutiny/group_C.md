# Group C: fine oscillations

### C-01: Thermal suppression

**Check.** Fig. 3d shows progressive loss of the ripples while H1 persists to 30 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Ripples fade with temperature and are gone by about 15 K.

### C-02: Ripples across all peaks

**Check.** Fig. 2 trace, high-pass filtered: the 3–8 T^-1 ripple on H1 (|B| 1.6–2.4 T) has about 19 Ohm rms and mirrors across ±B (r = 0.92 after a 0.02 T offset). Below 1.6 T it is 2–4 Ohm (r = 0.7–0.85); faster structure does not mirror consistently. The offset is partly fitted: at the 0.011 T offset of the smooth trace the H1 value is r = 0.64.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Fig. 3c
- **Would settle it:** Repeat sweeps and ±B comparison for the inner-peak structure.
- **Summary:** Clear and field-symmetric on H1; on inner peaks only the main period is reproducible and weak.

### C-03: Density-independent period

**Check.** Fig. 5a points scatter about the means within their error bars. In Fig. 3c (Sample B) the spacing I extract rises from about 0.11 to 0.12 T with density, a trend of roughly 10 % that is comparable to the Sample A scatter. No error bars are visible for 150 nm, and the Methods formula ΔB^2/B_win is given without B_win.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** The mean H1 spacing shows no resolved density trend within its scatter in Sample A.

### C-04: Period matches lithography

**Claim (verbatim).** "show a precise matching of the magnetic field periodicity to the lithographic periodic patterning" (Abstract; §2.3, p.11)

**Internal evidence.** a = (h/e ΔB)^0.5 from the dashed means (400, 186, 111, 52 mT) gives 102, 149, 193, 282 nm against 100, 150, 200, 300 (+1.7, −0.7, −3.6, −5.8 %). An independent FFT of the Fig. 2 trace at |B| > 1.7 T gives f = 4.9–5.3 T^-1 (a = 142–148 nm).

**Literature.** Consistent with flux-periodic effects at one quantum per cell area.

**Alternatives.** The same period follows from periodic-orbit quantization (see C-05); the match does not select between mechanisms.

**Standard practice.** P-3, P-4: no uncertainty on a, and the deviation grows with a.

**Strongest reading.** The H1 ripple period equals one flux quantum per lithographic cell to within about 6 %.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a; p.11; Fig. 2
- **Summary:** H1 spacings give periods within 6 % of 2Θ, enough to single out the unit cell; my FFT of Fig. 2 agrees.

### C-05: Identification as Brown-Zak

**Claim (verbatim).** "we observe pronounced Brown-Zak oscillations arising from the quantum commensurability between the magnetic flux quantum and the unit cell of the engineered Bravais lattices." (Abstract; §2.3; Summary)

**Internal evidence.** The paper shows a density-independent period (Fig. 5a), never density-independent positions. I extracted the 12 Fig. 3c traces (vector paths, calibrated on the axis ticks; Sample B, a = 200 nm) and band-passed H1 at both field signs. Each has a comb of maxima spaced 0.10–0.13 T, mirrored in ±B after an offset of 0.010–0.016 T (r = 0.86–0.97). The smooth H1 envelope shows offsets of the same size and mostly the same sign. Across densities (order given by line colour and H1 field) the combs do not line up: adjacent-density correlation at zero lag −0.57 to +0.67 (5 of 11 negative), pooled phase coherence of maxima 0.38 against 0.97 within a trace. The two highest densities peak near 1.51, 1.64, 1.76, 1.88 T and 1.70, 1.83, 1.95, 2.07 T. Twelve other filter and window choices give 0.33–0.41 pooled against 0.87–0.99 within.

**Literature.** Brown-Zak maxima have positions independent of carrier density [C-004, C-005]. Both sources describe them as periodic in 1/B; the main maxima are at φ = φ0/q, with weaker higher-numerator features [C-005], which for a = 200 nm lie mostly below about 0.1 T. The ripples here are periodic in B at roughly 6–20 flux quanta per cell, a regime neither source establishes.

**Alternatives.** Quantization of periodic orbits gives oscillations in antidot arrays with period near one quantum per cell, phase set by the orbit action and hence by Fermi energy, seen at very low temperature and damped exponentially on warming [C-006, C-002]. That fits density-dependent positions and washout by 15 K. Aharonov-Bohm interference and reproducible conductance fluctuations are also not tested.

**Standard practice.** P-7, P-23, P-24: the position test is the discriminating one.

**Strongest reading.** Field-symmetric oscillations on H1 with a period close to φ0/a^2. Caveat: the traces are read from the figure; sweep details and individual densities are not given.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-004; C-005; C-002; C-006
- **Would settle it:** A fine-density map of ripple positions versus B and n, on the same sweep direction: Brown-Zak features stay at fixed B = φ0 p/(q a^2).
- **Summary:** Brown-Zak maxima sit at density-independent fields; the paper does not show this, Fig. 3c maxima differ between densities, and orbit quantization is not excluded.

### C-06: Not SdH or classical

**Check.** SdH frequency scales with n, unlike Fig. 5a. Classical commensurability does not give 0.05–0.4 T periodic structure. This does not exclude quantized periodic orbits (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; Fig. 3a
- **Summary:** A period independent of density and far finer than the classical peaks excludes SdH and unpinned orbits.

### C-07: Higher bands at √2a, 2a, 3a

**Claim (verbatim).** "Figs. 5(b) and (c) display Fourier maps with flat, highly stable frequency bands corresponding to larger real-space periodicities: a, √2a, 2a, and 3a" (§2.3, p.11; Summary)

**Internal evidence.** Frequencies scale as a_eff^2: the labelled values give f(band)/f(a) = 2.25, 4.39, 8.56 (75 nm) and 2.32, 4.69 (100 nm), against 2, 4, 9, so they do not match Eq. (5) 'exactly' relative to the paper's own fundamental (against lithographic lengths the higher bands agree within 8 %, 100 nm within 2 %). Columns are scaled to their maxima and no noise floor is given. The Fig. 2 trace (same region; density of Fig. 5b unstated) has some weight near the 2a frequency around |B| = 1 T at both signs (22–27 T^-1: 1.3–1.8 Ohm, against 0.3–0.5 Ohm at 29–43 T^-1; H1 fundamental about 20–30 Ohm). Near the 3a frequency (0.3–0.4 Ohm) and √2a it does not stand clearly above neighbouring bands. These components do not mirror consistently in phase, a weak test because the offset uncertainty is comparable to their period.

**Literature.** No cited work reports this sequence.

**Alternatives.** Noise, harmonics, leakage from background subtraction and finite window can give narrow bands that look strong after column normalization. Window width, density and subtraction are unstated; Δf = 1/B_win is about 0.5–1.2 T^-1.

**Standard practice.** P-8, P-10, P-20, P-25, P-26.

**Strongest reading.** The fundamental band a at high field (C-04), and flat bands in two regions that may be real; Fig. 5 may use other sweeps than Fig. 2.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b,c; Fig. 2
- **Would settle it:** Unnormalized FFT amplitude with noise floor, both field signs and repeat sweeps, for stated B_win and density.
- **Summary:** Bands appear only in column-normalized maps without a noise floor, miss ratios 2, 4, 9 against the measured fundamental, and are weak in Fig. 2.

### C-08: Field-dependent effective density

**Claim (verbatim).** "na must be replaced by a dynamic, field-dependent effective density nk" (§2.3, p.10; Fig. 4; Summary)

**Internal evidence.** Eq. (5) replaces n_a by n_a/k by assertion; Fig. 4 is a schematic. The simulation does not show 2a or 3a bands (D-03).

**Literature.** Brown and Zak theory fixes magnetic translations by the potential's primitive cell; a field does not change the lattice. Periods φ0/(k a^2) would correspond to fractions p/k of one quantum per primitive cell, which needs no new lattice (standard theory, recalled).

**Alternatives.** Orbits of different radius enclosing different areas would give different periods by phase accumulation, without any change of lattice.

**Standard practice.** P-7, P-11.

**Strongest reading.** A hypothesis linking orbit size to oscillation period.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Fig. 4; Eq. (5); Fig. 5
- **Would settle it:** Established bands (C-07) plus a transport calculation showing that the dominant flux period switches as k^-1 with field.
- **Summary:** It explains bands that are not established, and no calculation derives it.

### C-09: Wannier-based derivation

**Claim (verbatim).** "At fixed carrier density and for the primary spectral gap (t = 1), adjacent Wannier replicas (s → s + 1) yield a constant magnetic-field interval within consecutive Brown-Zak peaks" (§2.3, p.10)

**Internal evidence.** Eq. (3) is B = φ0(n − s n_a)/t: at fixed n and t = 1 successive s differ by φ0 n_a, algebra that is correct, but the positions move with n. At n = 1.8e12 and a = 150 nm, n/n_a ≈ 400 and Landau filling is about 40, so these are t = 1 gaps with s near 400.

**Literature.** Brown-Zak oscillations arise from band recurrence at rational flux, independent of density [C-004, C-005].

**Alternatives.** None.

**Standard practice.** P-23.

**Strongest reading.** The Diophantine relation gives a field spacing φ0 n_a; it does not show the measured maxima are Brown-Zak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (2)–(4); C-004; C-005
- **Would settle it:** Derive the oscillation positions from magnetic-miniband recurrence at φ/φ0 = p/q.
- **Summary:** Eqs. (3)–(4) give density-dependent gap positions, which describe Landau-fan gaps, not Brown-Zak maxima.

### C-10: Coherence across many cells

**Check.** Oscillations with period φ0/a^2 need coherence around about one cell. 'Fractional flux sub-bands' across multiple cells depend on C-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** paper: Summary p.14; Fig. 5
- **Would settle it:** A phase-coherence length from weak localization or oscillation amplitude in the patterned regions.
- **Summary:** It rests on the higher bands; no coherence length is extracted.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-05, C-07
- Registry changes made in this phase: none
