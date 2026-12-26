# Phase 3: Group D, Temperature, hyperfine interaction and localization

**Digitised values of Fig. 7b** (γ+σ0 in MHz, ±2 MHz, read by pixel position from a 300 dpi crop; T = 3.2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15 K):

- e: 28.6, 28.6, 28.6, 35.8, 43, 53, 68.3, 118.2, 168.2
- h1: 17.7, 19.1, 16.2, 15.4, 16.4, 18.6, 19.2, 26, 32.2, 58.6, 54.2
- h2: 47, 44.8, 41.5, 43.4, 42.2, 49.5, 42.6, 43.5, 63, 95.6, 155.3

**Refit** (unweighted least squares of c + γa exp(−Ea/kBT); aloc from Eq. 6):

| Species | γa free: Ea (meV), γa (MHz), rmsd | γa = 260 | γa = 1000 | γa = 5000 | γa = 20000 |
|---|---|---|---|---|---|
| e | 4.8, 2.1×10⁴, 3.6 | 0.90 (26) | 2.0 (16) | 3.44 (7.1) | 4.7 (3.6) |
| h1 | 2.9, 420, 6.4 | 2.35 (6.6) | 4.0 (6.9) | 6.1 (8.6) | 8.0 (9.8) |
| h2 | 5.5, 8300, 6.4 | 1.7 (20) | 3.0 (12) | 4.9 (6.7) | 6.7 (7.1) |

Fixed-γa cells give Ea with rmsd in MHz in brackets.

### D-01: Abstract

**Claim (verbatim).** "At low temperatures (T ≈ 4 K), hole spin relaxation is dominated by the hyperfine interaction with nuclear spins." (Abstract)

**Internal evidence.** The h2 zero-field shift (Fig. 3b) shows a sizeable quasi-static field, and hole widths are flat below about 8 K (Fig. 7b). The Gaussian width is not fitted: it is fixed to f0/√2, which follows from the shift through Eq. (2). Calculation: Gaussian full width 2.355σ0 = 59 MHz (h2) and 20 MHz (h1). From Fig. 6a and Eq. (3), the Lorentzian width 2γ is 5 to 55 MHz for h2 at all powers, and 6 to 10 MHz for h1 up to 70 W/cm², rising to 24 MHz at 350 W/cm². So the Gaussian part is the larger one except for h1 at the highest power, where the paper invokes heating or photocarriers (Sec. V). Changes of width with probe energy may also reflect other localization volumes, as Sec. IV says.

**Literature.** Refs. [3] and [4] find hyperfine-controlled carrier spin dynamics in MAPbI3 crystals [C-001, C-002]. The preprint of Ref. [7] argues for Dyakonov-Perel relaxation of free holes in a different crystal [C-005].

**Limits.** No free-σ fit is shown, so the line shape itself does not test the split (P-12). With σ fixed, the near-equality of the h2 width at 7 W/cm² to 2.355σ0 is not independent evidence. The h1 shift rests on one field (B-04).

**Strongest reading.** As written, at low probe power; firmer for h2 than h1.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 6a, 7b, Table I, Eq. (2); C-001; C-002
- **Summary:** The zero-field shift implies a nuclear width exceeding the other broadening at low power; no free-width fit tests this, and h1 is weaker than h2.

### D-02: Abstract

**Claim (verbatim).** "The broadening of the spectra with increasing temperature can be attributed to thermally activated hopping of localized holes." (Abstract)

**Internal evidence.** Fig. 7b: hole widths are flat at low T and rise above about 10 K; a digitised refit of Eq. (5) gives rmsd about 6 MHz for both holes. h1 is constrained by a few scattered points and no error bars are shown.

**Literature.** The activated-hopping picture is taken from donor-bound electrons in CdTe quantum wells [C-008].

**Alternatives.** Momentum-scattering (Dyakonov-Perel) relaxation of thermally released carriers, exchange with carriers, heating under 350 W/cm². The abstract says 'can be attributed', which does not claim these are excluded.

**Standard practice.** Measurement at lower power would reduce heating (P-4).

**Strongest reading.** As written: compatible with activated hopping.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b; C-008
- **Summary:** An activated term describes the hole widths; the wording is a possibility claim.

### D-03: Abstract

**Claim (verbatim).** "we estimate hole localization lengths that are consistent with both the hyperfine-induced dephasing rates and the zero-field frequency shifts measured at low temperature" (Abstract)

**Internal evidence.** The paper has one low-temperature number per species: σ0 is defined as f0/√2 (Eq. 2) and fixed in all fits, and Sec. VI compares σ(aloc) only with it. 'Both the dephasing rates and the shifts' is therefore one test. Recomputed: Eq. (7) with A = 72 µeV gives 14.8 MHz (9.1 nm) and 26.4 MHz (6.2 nm), and Eq. (6) reproduces aloc; so the comparison is 15 ± 4.5 against 8.5 ± 3.5 MHz (h1, ratio 1.8, about 1.1 combined σ) and 26 ± 3 against 25 ± 7 MHz (h2, good).

The lengths depend on γa. Digitised refits of Fig. 7b (group D note) reproduce h1 Ea = 2.35 meV at γa = 260 MHz; with γa = 5000 MHz, the value used for the other species, h1 Ea = 6.1 meV, aloc = 5.6 nm and σ = 31 MHz, 3.6 times σ0. That choice is a test of sensitivity only: with γa free the refit gives h1 γa ≈ 420 MHz and Ea = 2.9 meV (aloc 8.1 nm, σ = 18 MHz, 2.1 times σ0), so the plotted points do not favour the common prefactor.

**Literature.** The constant 72 µeV is cited to [3, 4, 6]; see D-05.

**Alternatives.** Agreement within a factor of two is available from a range of aloc; Ea may not be a Coulomb binding energy if hopping is within an impurity band, which the paper's own text allows (Sec. VI), and then Eq. (6) does not apply.

**Standard practice.** Prefactor stated as free or fixed, with the Ea–γa covariance (P-13); an independent Gaussian width (P-12).

**Strongest reading.** For h2, a length from the temperature fit is compatible with the low-temperature shift; for h1 the agreement is marginal and prefactor dependent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Eqs. (2), (7), Table I
- **Would settle it:** Independent σ from low-power line shapes, and Eq. (5) refitted with γa free and with γa common to all species.
- **Summary:** The two quantities are one measurement (σ0 = f0/√2), and the agreement depends on unstated prefactor choices and the coupling constant.

### D-04: Sec. VI, p. 7

**Claim (verbatim).** "Activation energy for the electron spin Eae = 3.4 ± 0.5 meV, yielding localization length aeloc = 7.5 ± 0.5 nm." (Sec. VI, p. 7)

**Internal evidence.** Table I gives γa = 5000 ± 2500 MHz for both electron and h2, which suggests a fixed or bounded parameter; the paper does not say. Digitised refit (unweighted, 9 points): free γa gives Ea = 4.8 meV (4.4–5.2), γa ≈ 2×10⁴ MHz, rmsd 3.6 MHz; γa = 5000 gives Ea = 3.44 meV, matching Table I, with rmsd 7.1 MHz. For h2 the same: free 5.5 meV, at 5000 4.9 meV. The ±0.5 meV does not include this choice.

**Alternatives.** Weighted fits (the paper's weights are unknown) could move the free values.

**Effect.** With the free-fit value (aloc ≈ 6.3 nm, σ ≈ 8 MHz) the electron mismatch of Sec. VI remains, and Sec. VIII already says the intrinsic electron dephasing time cannot be reliably extracted.

**Strongest reading.** Electron activation energy of order 3–5 meV, conditional on the prefactor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, Table I
- **Would settle it:** Statement of how γa was treated, fit covariance, and data with error bars.
- **Summary:** The value is reproduced only with γa = 5000 MHz; a free fit of the plotted points gives about 4.8 meV.

### D-05: Sec. VI, p. 7

**Check.** **Literature.** The arXiv version of Ref. [3] states a hole hyperfine coupling 'of about A = 100 µeV' [C-002]. No 72 µeV was found in the text of the arXiv version of Ref. [4] [C-001]. Ref. [6] was read only as an abstract, and published versions of [3] and [4] were not read, so the value may well be in one of them.

**Effect.** σ is proportional to A: with 100 µeV the hole predictions become 21 and 37 MHz.

**Strongest reading.** 72 µeV is a plausible constant whose source was not confirmed.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001; C-002
- **Would settle it:** The table or equation in a cited work that gives 72 µeV.
- **Summary:** The preprints of [3] and [4] do not give 72 µeV; [3] quotes about 100 µeV. Ref. [6] was not read.

### D-06: Abstract

**Claim (verbatim).** "the electron spin dynamics cannot be explained by the hyperfine interaction alone" (Abstract)

**Internal evidence.** Electron T2* changes from 3.1 to 7.4 ns with probe power (Fig. 6a); a static Overhauser width does not depend on power. At 7 W/cm², 3.1 ns corresponds to a full width of about 100 MHz against about 42 MHz from σ0 alone. The second argument, σ from aloc three times below σ0, is weak (D-07) and is not needed.

**Alternatives.** Fit degeneracy with the zero-frequency background at low power.

**Standard practice.** Error bars on the power series (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, Sec. VI
- **Summary:** The power dependence of electron T2* cannot come from a static nuclear width alone.

### D-07: Sec. VI, p. 7

**Check.** Calculation: (18 − 6)/sqrt(7² + 3²) = 1.6. The electron coupling constant is not stated (with the hole value, Eq. 7 at 7.5 nm would give 20 MHz). With the free-fit Ea of D-04 (aloc ≈ 6.3 nm) σ rises by (7.5/6.3)^1.5 = 1.3, to about 8 MHz. Ref. [3] describes the electron constant as several µeV [C-002].

**Strongest reading.** A possible, weakly significant mismatch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** The electron constant used and a smaller uncertainty on f0.
- **Summary:** The electron constant used is not given, and the two values differ by only about 1.6 combined σ.

### D-08: Sec. VIII, p. 9

**Check.** The sentence is made for low temperature. A nonzero zero-field precession frequency is not what motionally narrowed Dyakonov-Perel relaxation gives, and Ref. [9] concludes that the mechanism is inactive in orthorhombic MAPbI3 crystals [C-003]. h1, with the smaller shift, is less constrained.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-003
- **Summary:** A zero-field frequency shift and earlier work on MAPbI3 crystals support it at low temperature.

### D-09: Sec. IX, p. 9

**Check.** Sec. VI names hopping 'into conduction or valence band', back, or within impurity bands. Eq. (5) has the same form for all of these.

**Strongest reading.** Compatible with thermally activated hopping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** An independent measure of the acceptor depth, e.g. thermal quenching of hole-related PL.
- **Summary:** Compatible with activation, but the data do not single out the valence band.

### D-10: Sec. VI, p. 6

**Claim (verbatim).** "the SN signal fades out more rapidly for electrons, than for holes, which is consistent with previous observations [33]" (Sec. VI, p. 6)

**Internal evidence.** Fig. 7a: the electron peak is gone by about 10–11 K, holes persist longer.

**Literature.** Ref. [33] studies FAPbBr3 crystals by time-resolved Kerr ellipticity. Its abstract reports weakening of the hyperfine mechanism above 12 K and says nothing about electrons against holes; the full text was not accessible [C-009].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a; C-009
- **Would settle it:** The passage of Ref. [33] meant.
- **Summary:** The observation is visible; [33] concerns FAPbBr3 and its abstract does not address the comparison.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
