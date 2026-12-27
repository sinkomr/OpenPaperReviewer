# Group A: Samples, deposition and measurement methods

Re-read before this group: §2 (pp. 3–4), Fig. 1(g), Fig. 3, Fig. 4 top axes.

### A-01: Other deposition parameters held constant to isolate pressure

**Claim (verbatim).** "The deposition pressure was varied from 5 × 10-3 to 1.8 × 10-2 mbar, while the remaining deposition parameters were kept constant to isolate the effect of pressure on the film properties." (§2, p. 3)

**Internal evidence.** The set values held fixed are listed: 400 W, 9% N₂, 50 V bias, ~290 °C. But with the N₂ *fraction* fixed, the N₂ partial pressure rises with total pressure, from about 4.5 × 10⁻⁴ to 1.6 × 10⁻³ mbar (a factor of 3.6, computed from the stated values). At constant power the discharge voltage and the target's reactive state may also change; the discharge voltage is not reported. Deposition time, gas flows and target–substrate distance are not given (P-24). Film composition is not measured (P-26).

**Literature.** Ref. [24], cited in the paper's own Introduction, reports that N content in reactive DC-sputtered NbTiN changes with discharge conditions and Ar:N₂ ratio, and that N excess or deficiency changes the lattice and lowers Tc [C-003].

**Alternatives.** "Pressure" in this series is total pressure at fixed N₂ fraction. Its effects therefore include whatever follows from the rising N₂ partial pressure and from any change in target poisoning. Nothing in the paper separates these.

**Standard practice.** A one-parameter series normally reports the discharge voltage or current and the measured film composition, so that a reader can see what else moved (P-24, P-26).

**Strongest reading.** The set-point parameters other than total pressure were held fixed. This does not isolate pressure from the N₂ partial pressure or the reactive state of the target.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2 p. 3 (fixed 9% N₂ fraction, no composition data); C-003
- **Would settle it:** Discharge voltage for each run, plus quantitative composition (N/(Nb+Ti), Ti/Nb, O) for each film, e.g. by RBS/ERDA or calibrated WDX.

### A-02: Cubic δ-NbTiN phase

**Check.** In Fig. 3 every film shows reflections near the (111) and (200) positions of rock-salt NbTiN and no other peaks in the 34–43.5° window shown. The rest of the measured 20–95° range is not shown (P-29). Within the window, the claim is plainly supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: EDX confirms Nb, Ti and N

**Claim (verbatim).** "The representative EDX spectrum in Fig. 1(g) confirms the presence of Nb, Ti, and N in the film deposited at 1 × 10-2 mbar." (§3, p. 6)

**Internal evidence.** Fig. 1(g) shows Nb L (~2.17 keV), Ti Kα (~4.51 keV), a Nb M peak at ~0.2 keV and one peak near 0.4 keV labelled jointly "N / Ti". The N Kα line (0.39 keV) and the Ti L lines (~0.45 keV) are not resolved by SEM-EDX, so this peak cannot by itself show N. Only one film's spectrum is shown.

**Literature.** No source needed.

**Alternatives.** The 0.4 keV peak could be Ti L alone (P-36). The presence of N is better shown by the rock-salt nitride reflections in Fig. 3 (A-02).

**Standard practice.** N in transition-metal nitrides is normally confirmed by WDX, XPS, ERDA/RBS or EELS, because of the N K / Ti L overlap (P-36).

**Strongest reading.** EDX confirms Nb and Ti. The presence of N follows from XRD, not from the EDX spectrum.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(g) (joint "N Ti" label on one peak)
- **Would settle it:** A WDX or XPS N 1s measurement on each film.

### A-04: O and C signals are surface contamination

**Claim (verbatim).** "A weak oxygen signal was also detected ... These minor signals are attributed to surface oxidation and contamination during sample handling and ambient exposure." (§3, p. 6)

**Internal evidence.** Only the spectrum of the 1 × 10⁻² mbar film is shown. The O peak is small, but nothing in the paper shows where the oxygen is: no depth profile, no comparison after surface cleaning, no spectra for the other films.

**Literature.** Ref. [2] (Zhang et al., surface oxidation layers on NbTiN) is relevant background but was not opened.

**Alternatives.** Oxygen in the bulk of the film, from residual gas or from O entering along column boundaries in the more open high-pressure films, would give the same signal. It would also lower Tc, so it bears on E-03.

**Standard practice.** Depth-resolved composition (XPS sputter profile, ERDA, SIMS) is normally used to assign O to the surface (P-26, P-36).

**Strongest reading.** Weak O, and in some films C, are detected. Their location is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3 p. 6, Fig. 1(g)
- **Would settle it:** An XPS or SIMS depth profile of O and C for the lowest- and highest-pressure films.

### A-05: PAS comparison at 6 keV (~95 nm) in the film region

**Check.** The films are 835–930 nm thick (Fig. 1). At 6 keV the τav and S profiles in Fig. 4 sit on plateaus that extend from about 3 to 12 keV, well away from the surface rise and from the substrate rise above ~14 keV. Comparing films at 6 keV is reasonable. The depth labels on Fig. 4(a) and 4(b) differ slightly at the same energies (151 vs 149 nm at 8 keV; 292 vs 288 nm at 12 keV), a labelling inconsistency with no consequence (P-3).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: Tc from transition midpoint; widths evaluated

**Claim (verbatim).** "The Tc value was determined from the midpoint of the transition, and the transition width was evaluated from the 90–10% range of the normalised signal." (§2, p. 4)

**Internal evidence.** The criterion is stated (P-37). The widths that are said to have been evaluated appear nowhere in the paper, and no transition curve is shown (P-15). The meaning of the Tc error bars in Fig. 5(h) is not stated (P-21). The thermometry calibration is deferred to [37] (P-23).

**Literature.** [37] describes the setup; its JACoW page could not be reached from this environment (host blocked), and it is recorded as unverified [C-012].

**Alternatives.** Not applicable to a method statement. The missing widths matter for E-01 and E-03, because broader transitions at high pressure would point to inhomogeneity, such as a spread in composition or grain coupling, not only to a shift of a uniform Tc.

**Standard practice.** Thin-film Tc studies normally show the transition curves or tabulate the widths (P-15, P-37).

**Strongest reading.** Tc is a midpoint value from a standard inductive method. The transition widths are stated to exist but are not reported.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2 p. 4; Fig. 5(h)
- **Would settle it:** The normalised inductive transition curves, or a table of Tc and ΔTc (90–10%), for all six films.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (design for E-03), A-05 (PAS depth for group D), A-06 (Tc for group E)
- Registry changes made in this phase: none
