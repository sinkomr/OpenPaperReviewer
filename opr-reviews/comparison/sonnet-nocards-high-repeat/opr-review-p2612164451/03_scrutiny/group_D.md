# Group D: Magnetoresistance and the weak-antilocalization signature

The MR magnitude and the weak-antilocalization interpretation. Unit conversions used below: e^2/(pi h) = 1.23e-5 S; 1 S/um = 1e6 S/m; sheet conductance = conductivity x thickness.

### D-01: Positive MR approaching 1200% at 2 K and 9 T

**Claim (verbatim).** "We observe a giant positive magnetoresistance approaching 1200% at 2 K (9 T) in the coherently strained films deposited under optimized oxygen-deficient conditions." (Abstract; Sec. III.B, p. 7; Fig. 4a)

**Internal evidence.** Fig. 4a shows MR reaching about 1200% at ±9 T and 2 K for the 11.4 nm film. MR is defined as [rho(B)-rho(0)]/rho(0) and symmetrized. The value is for one film; no repeat sample or uncertainty is given. For the other three films shown, MR is 180-350%.

**Literature.** Related STO-based systems report larger values: SrNbO3/STO up to about 150,000% [C-004] and STA/STO about 40,000% at 9 T [C-002]. Therefore "giant" is relative; the value is not exceptional for this material family.

**Alternatives.** Because conduction at 2 K includes high-mobility STO-side channels (B-06), the magnitude is not intrinsic to the STA film; the claim is, however, an observation and is stated as such.

**Standard practice.** Repeat samples and a statement of contact geometry. Not required for the observation.

**Strongest reading.** The 11.4 nm film reaches about 1200% MR at 2 K and 9 T, as measured.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a; C-004; C-002

### D-02: 1200% is a tenfold enhancement over thicker films

**Check.** Fig. 4: maximum MR at 2 K is about 180% (22.3 nm), about 185% (32.5 nm) and about 345% (41.2 nm), so 1200% is 6.7, 6.5 and 3.5 times larger. The 8.3 and 56.8 nm films are not shown in Fig. 4. No thicker film gives a tenfold ratio in the data shown. The Fig. 4 caption also says "order-of-magnitude".

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a-d

### D-03: MR consistent with values for high-purity STA and SrNbO3 [43]

**Claim (verbatim).** "This pronounced, thickness-dependent positive MR is consistent with values previously reported for high-purity STA and isostructural (4d1 oxide films) SrNbO3 thin films [43]." (Sec. III.B, p. 7)

**Internal evidence.** No numbers from [43] are quoted in the paper.

**Literature.** Ref. [43] (abstract) reports SrNbO3/STO, not STA, with linear MR up to 150,000% at n about 1e21 cm^-3 [C-004]. The STA/STO MR of about 40,000% is in [28] [C-002]. So the comparison is to SrNbO3 only in [43], and the values reported elsewhere are 30-125 times larger than 1200%. "Consistent" holds only in sign and rough form (large positive MR, thickness dependent).

**Alternatives.** Not applicable to a literature comparison.

**Standard practice.** Routine; the checklist items listed in the registry apply (P-8).

**Strongest reading.** Large positive MR of the same kind has been reported in STA/STO [28] and SrNbO3/STO [43], at larger magnitude.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-002
- **Would settle it:** Quote the values from [28] and [43] and the thicknesses and fields they refer to.

### D-04: Classical parabolic MR above 50 K (Kohler)

**Claim (verbatim).** "At high temperatures (T > 50 K), the magnetoresistance exhibits a classical parabolic dependence on the magnetic field (M R ∝ B 2 ), characteristic of Lorentzforce-driven orbital magnetoresistance as described by Kohler’s rule" (Sec. III.B, p. 7; Fig. 4)

**Internal evidence.** Fig. 4 stops at 50 K. No MR at T > 50 K, no B^2 fit and no Kohler scaling (MR against B/rho0) is shown, so the statement is asserted without data.

**Literature.** Kohler [44] (1938) was not opened; the paper cites it for the rule only.

**Alternatives.** Other MR forms at high T, such as linear MR.

**Standard practice.** A Kohler scaling plot would be the test.

**Strongest reading.** None can be stated from the material shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 (no data above 50 K)
- **Would settle it:** MR curves above 50 K and a Kohler scaling plot.

### D-05: Low-field dip is a WAL cusp from strong SOC

**Claim (verbatim).** "Near zero magnetic field, a sharp linear dip emerges in the low-temperature MR, signaling the onset of the weak antilocalization (WAL) effect—a hallmark signature of quantum diffusive transport driven by strong SOC." (Abstract; Sec. III.B, p. 7; Figs. 4, 5a, S8)

**Internal evidence.** (1) Fig. 4 shows MR rising roughly linearly from zero field at low T, but at the plotted scale (up to 1200%) the cusp region is not resolved; no low-field zoom is shown. (2) In Fig. 5a and S8 the magnetoconductance is a smooth, monotonic, concave curve to 5-6 T with no visible low-field cusp. (3) Its size is far beyond a quantum correction (and not a small perturbation of sigma, which is what the HLN theory describes): for the 22.3 nm film Delta sigma reaches about -5e2 S/um (5e8 S/m), which is about -11 S per square (x 22.3 nm), or about 9e5 times e^2/(pi h) (1.2e-5 S). Fig. S8a gives -2.7e3 S/um for the 11.4 nm film, about the whole conductivity at 2 K (rho0 = 3.5e-8 Ohm cm gives 2.9e3 S/um): the "magnetoconductance" is the classical MR (1200% MR means sigma falls by 92%). (4) The size of the correction in a WAL fit is of order e^2/h per square; the HLN prefactor here is ~1e6 (see D-06).

**Literature.** Caviglia et al. and Okuma et al. use sheet magnetoconductance in units of e^2/(pi h) with a prefactor near one, and obtain corrections of that size [C-005], [C-001]. Ref. [43] shows that STO-based SrNbO3 films have a mobility-driven linear MR up to 150,000% without any WAL needed [C-004]; a linear low-field MR is an expected classical feature in this family.

**Alternatives.** Classical linear or quadratic orbital MR of a multi-band, high-mobility, parallel-channel system (excluded by nothing in the paper); weak localization in the low-mobility part; sample inhomogeneity. The paper tests none by measurement (no field-angle dependence, no in-plane field, no gate dependence).

**Standard practice.** WAL is usually shown by the cusp at fields below a few tenths of a tesla, in sheet magnetoconductance after subtraction of classical orbital MR, with a prefactor near one and in-plane/out-of-plane field dependence. Not done.

**Strongest reading.** A low-field MR dip exists at low T. That it is the WAL quantum correction is not shown: the analysed magnetoconductance is of classical size.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, S8, Fig. 4; unit conversion in 03_scrutiny/group_D; C-005; C-001
- **Would settle it:** Low-field magnetoconductance (below 0.5 T) in sheet units after removing the classical MR, with a prefactor near one, plus a field-angle or gate dependence.

### D-06: Prefactor alpha ~1e6 is normal for multi-channel 3D conductors

**Claim (verbatim).** "We estimated α (∼ 106 ) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels." (Sec. III.B, p. 8; Eq. 2)

**Internal evidence.** The paper itself writes alpha = -1 per 2D channel for WAL. A film 8.3-56.8 nm thick is about 21-145 unit cells; even counting every unit-cell layer as an independent coherent channel gives alpha of order 1e2 at most, four orders less than 1e6. The units of alpha are not given, and Delta sigma is plotted per micrometre (S/um) but multiplied by e^2/(pi h) in S. Converting to sheet conductance (x t), the data need about 9e5 channels for the 22.3 nm film. With alpha free and ~1e6, together with a free D B^2 term, the fit can absorb a classical MR of any size, which makes B_phi and B_so poorly constrained.

**Literature.** No source is given for "commonly observed". Caviglia [C-005] and Okuma [C-001] fit sheet magnetoconductance in e^2/(pi h) units with a prefactor of order one. The HLN reference [45] was not opened.

**Alternatives.** The fit is describing a classical orbital MR; the digamma-function shape being flexible enough to follow it with free B_phi, B_so and alpha.

**Standard practice.** Fix alpha at its theoretical value, or let it float within an order of magnitude of one, and state the fit range, units and uncertainties.

**Strongest reading.** The fit uses a free prefactor of about 1e6, which cannot be interpreted as a number of coherent channels in these films.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B p. 8 (alpha = -1 and alpha ~1e6 in the same paragraph), Fig. 5a, film thickness 8.3-56.8 nm; C-005
- **Would settle it:** A fit with alpha constrained near one, in sheet conductance units, on magnetoconductance after classical MR removal.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-06
- Registry changes made in this phase: none
