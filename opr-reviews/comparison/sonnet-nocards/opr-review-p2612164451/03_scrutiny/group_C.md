# Phase 3: Group C: Magnetoresistance

### C-01: Giant MR of about 1200% at 2 K, 9 T

**Claim (verbatim).** "We observe a giant positive magnetoresistance approaching 1200% at 2 K (9 T) in the coherently strained films deposited under optimized oxygen-deficient conditions." (Abstract; Sec. III.B, p. 7; Fig. 4a)

**Internal evidence.** Fig. 4a shows MR about 1200% at +-9 T and 2 K for the 11.4 nm film, symmetric in field, positive at all temperatures (symmetrization described). One film per thickness is shown; no repeat is given.

**Literature.** C-001 reports about 40,000% at 9 T for STA/STO and C-005 up to 150,000% for SrNbO3/STO (abstract), so the value is not unusual for this system.

**Alternatives.** MR of the whole conducting stack (film, reduced STO substrate, interface), which is the likely source; the claim does not say otherwise.

**Standard practice.** The MR of a bare treated STO substrate would show how much of the MR belongs to the film (P-6); no replicate.

**Strongest reading.** The measured sample shows a positive MR of about 1200% at 2 K and 9 T for the 11.4 nm film.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a

### C-02: Tenfold increase over thicker films

**Claim (verbatim).** "This represents a tenfold increase compared to thicker films." (Sec. III.B, p. 7; Fig. 4 and caption)

**Internal evidence.** Fig. 4 reads 2 K, 9 T MR of about 180% (22.3 nm), 185% (32.5 nm) and 340% (41.2 nm), so 1200% is larger by 3.5 to 6.7 times, not ten. The caption's "order-of-magnitude" is likewise too large. Data for 8.3 and 56.8 nm are not shown.

**Literature.** None needed.

**Alternatives.** None needed.

**Standard practice.** State the ratios from the plotted values.

**Strongest reading.** The 11.4 nm MR is 3.5-6.7 times that of the 22-41 nm films shown.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b-d
- **Would settle it:** Replot with a table of MR(9 T, 2 K) versus thickness for all six films.

### C-03: MR consistent with earlier STA and SNO values

**Claim (verbatim).** "This pronounced, thickness-dependent positive MR is consistent with values previously reported for high-purity STA and isostructural (4d1 oxide films) SrNbO3 thin films [43]." (Sec. III.B, p. 7)

**Internal evidence.** The trend with thickness is not simple: 11.4 nm 1200%, then 180%, 185% and 340% for 22.3, 32.5 and 41.2 nm (Fig. 4).

**Literature.** C-005 (abstract) concerns SrNbO3/SrTiO3 only, with MR as high as 150,000%; C-001 reports about 40,000% for STA/STO. The 1200% here is 30-120 times lower. Qualitatively all show a large positive, partly linear MR on STO; quantitatively they are not consistent, and [43] says nothing on STA.

**Alternatives.** Different STO substrate reduction in each study.

**Standard practice.** Quote the earlier values.

**Strongest reading.** Large positive MR on STO is also found in earlier STA/STO and SNO/STO work, at much larger values.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-001
- **Would settle it:** Compare with the MR values in C-001 and C-005 at the same field and temperature.

### C-04: Classical Kohler-type MR above 50 K

**Claim (verbatim).** "At high temperatures (T > 50 K), the magnetoresistance exhibits a classical parabolic dependence on the magnetic field (MR ∝ B^2), characteristic of Lorentz-force-driven orbital magnetoresistance as described by Kohler’s rule" (Sec. III.B, p. 7)

**Internal evidence.** Fig. 4 and the supplement show MR only from 2 to 50 K, so no data above 50 K are shown. No Kohler scaling plot (MR against B/rho(0)) is given.

**Literature.** None opened.

**Alternatives.** Not testable from the paper.

**Standard practice.** Show MR at 50-300 K and a Kohler plot.

**Strongest reading.** No statement about MR above 50 K can be checked from the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 (2-50 K only)
- **Would settle it:** MR curves from 50 to 300 K and a Kohler plot.

### C-05: Low-field cusp is weak antilocalization

**Claim (verbatim).** "Near zero magnetic field, a sharp linear dip emerges in the low-temperature MR, signaling the onset of the weak antilocalization (WAL) effect—a hallmark signature of quantum diffusive transport driven by strong SOC." (Abstract (WAL sentence); Sec. III.B, p. 7; Fig. 4 caption)

**Internal evidence.** Fig. 4 shows a low-field region of linear positive MR at low T, in a sample whose total MR reaches 180-1200%. Fig. 5a plots the corresponding magnetoconductance for 22.3 nm: about -5e2 S/um at 5 T and 2 K. The correction a WAL calculation gives is of order e2/(pi h) = 1.23e-5 S per sheet. Divided by the 22.3 nm thickness that is 5.5e-4 S/um, so the fitted change is 1e6 times that scale (the alpha of D-01). In relative terms it is a conductivity change of 40-50%, against about 5e-7 expected per unit alpha for a sheet conductance of about 22 S (22.3 nm at 1e-7 ohm cm). The cusp amplitude is therefore not of quantum-correction size.

**Literature.** C-001 and C-005 show large, mobility-driven, partly linear MR on STO-based systems; C-002 and C-003 analyse WAL in STA and SNO films using the amplitude e2/(pi h) with no large free prefactor, in films where Lin exceeds the thickness and the mean free path was checked (C-003).

**Alternatives.** (i) Classical multi-band or mobility-driven linear MR (C-005 reports exactly this in SNO/STO); (ii) the oxygen-reduced STO substrate and interface, which is conducting in these samples (C-001); (iii) field-range effect: fits to 5-6 T extend far past the transport field. Nothing in the paper excludes (i)-(iii): no parallel-field MR, no angular dependence, no gate dependence.

**Standard practice.** A WAL claim normally shows the correction at its expected size, tests the dependence on field angle or temperature, and keeps the fit to low field (P-24, P-25, P-8).

**Strongest reading.** The MR contains a low-field positive cusp at low temperatures that is compatible with a spin-orbit-influenced interference term. The paper does not show that it is that, and the fitted amplitude is six orders larger than a quantum correction.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a and Sec. III.B p. 8 (alpha ~ 10^6); C-002; C-003; C-005
- **Would settle it:** Fit restricted to |B| below the transport field with alpha bounded to order 1, plus MR with the field parallel to the film; show the same cusp on STA grown on a non-STO insulator.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
