# Group B: Liposome validation

### B-01: PC liposome κ

**Claim (verbatim).** "Fitting the corrected spectrum with Eq. 3 recovers a bending rigidity of approximately 10 kBT consistent with a fluid lipid bilayer" (p.5, Fig. 2C; abstract (κ ≈ 10 kBT))

**Internal evidence.** Fig. 2C gives 10.79 ± 2.26 kBT over 6 particles (values about 7.9 to 14.7), so the number is reported consistently. Error bars differ by a factor of about 20 between particles (about ±0.3 to ±6). The PC spectrum in Fig. 2B follows Eq. 2 with the mean κ and σ closely, so the fit itself is consistent; what is at issue is what the coefficient means.

**Literature.** Rawicz et al. [C-005] find about 0.4×10⁻¹⁹ J (about 10 kBT) for PC bilayers with two or more cis double bonds per chain, the main kind in soy PC, so the value is what one would expect.

**Alternatives.** A coefficient fitted to contour noise can land in the expected range; the formula used is not the contour one (A-01).

**Standard practice.** An independent κ on the same preparation (P-11) and a null control. (P-17, P-20, P-21)

**Strongest reading.** The pipeline returns about 10 kBT for six PC objects, a plausible number for soy PC; it is not shown to be a measurement of their bending rigidity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-01, A-02, A-06
- **Basis:** paper: p.5, Fig. 2; C-005
- **Would settle it:** Contour-form refit with a null control and a same-batch independent κ.
- **Summary:** The expected number is returned, but by a fit whose formula and signal are not established.

### B-02: Fitted exponents follow Helfrich

**Claim (verbatim).** "The fitted spectral exponents follow the Helfrich prediction" (p.5)

**Internal evidence.** No exponents are printed. Slopes of the dashed segments (±0.1 to 0.3): Fig. 2B −1.8 and −3.3; Fig. 3C (Aβ42) −3.1 then −2.6; Fig. S4b (DOPC) −2.0 and −2.2. For PC this is largely what Eq. 2 predicts across its crossover: with κ = 10.8 kBT and σ = 181 mN/m (crossover near 2 nm⁻¹) the mean slope is about −2.2 below 1.2 nm⁻¹ and −3.3 from 1.2 to 6 nm⁻¹, and the curve matches the data. Eq. 2 can only steepen with q, so Fig. 3C, which becomes shallower, is not described by one κ and σ; Fig. S4b's high-q window lies on a flattened tail.

**Literature.** The contour-form exponents are −1 and −3 [C-001]; only PC is close to the paper's own form.

**Alternatives.** A flat tail is the usual signature of a noise floor.

**Standard practice.** Local slopes with uncertainties and a stated fit window. The sentence sits in the PC section, where the authors can point to the curve in Fig. 2B. (P-5, P-16)

**Strongest reading.** The PC spectrum is compatible with the crossover form of Eq. 2; no asymptotic −4 regime is shown, no exponent is reported, and the other two spectra do not follow the sequence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2B, 3C, S4b
- **Would settle it:** Publish the spectra with local slopes and fit windows.
- **Summary:** PC is compatible with Eq. 2; no exponents are reported and the other spectra do not show the pattern.

### B-03: Range of flicker values

**Claim (verbatim).** "Our value of ~10 kBT lies within the range reported for PC-family lipids by flicker- and fluctuation-based methods (11-16 kBT)" (p.5)

**Internal evidence.** The quoted ~10 is just below 11 to 16, although the Fig. 2C mean, 10.8 ± 2.3 kBT, overlaps that range. Table 1's own flicker rows include DOPC 15 to 30, so the flicker range for PC-family lipids is not 11 to 16.

**Literature.** For polyunsaturated PC, values near 10 kBT are reported [C-005], which would support the number better than the range quoted.

**Alternatives.** None.

**Standard practice.** Recomputation. (P-3, P-4)

**Strongest reading.** The value agrees within its uncertainty with the lower end of the quoted EggPC range; that range is not the range for PC-family flicker data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5, Table 1
- **Would settle it:** Compare with soy-PC or polyunsaturated values.
- **Summary:** 10.8 ± 2.3 overlaps 11-16, but that is one lipid's range; the table lists a wider one.

### B-04: Platform validated

**Claim (verbatim).** "This agreement validates the LTEM-flicker spectroscopy platform as a reliable tool for extracting bending rigidity of nanoscale soft assemblies in their native hydrated state." (p.5)

**Internal evidence.** The validation is agreement of one fitted number with a literature spread that the paper gives as 3 to over 30 kBT. Over such a spread almost any fitted value of order 10 agrees. σ from the same fits is about 181 mN/m, far above what a bilayer sustains (B-07).

**Literature.** Lipid-specific values are known [C-005]; matching one does not test the method.

**Alternatives.** Fit coefficients set by noise and processing could also lie in this window.

**Standard practice.** A benchmark normally uses the same preparation measured independently, plus an object that must give no signal (P-7, P-11). (P-7, P-10, P-11)

**Strongest reading.** The pipeline produces numbers of the expected order for κ and unphysical ones for σ.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-01, A-06, B-01
- **Basis:** paper: p.5, Table 1, Fig. 2D
- **Would settle it:** Blind test on objects of known, contrasting κ and on a rigid object.
- **Summary:** A single coincidence within a tenfold literature spread, with unphysical σ, does not validate.

### B-05: DOPC κ

**Claim (verbatim).** "Fitting the corrected spectrum with Eq. 3 recovers a bending rigidity of approximately 26.2 kBT, consistent with established flicker-spectroscopy estimates for DOPC" (p.5, Fig. S4)

**Internal evidence.** One object. Its high-q dashed segment runs from about 3×10⁻⁵ nm² at q = 2.7 nm⁻¹ to 7×10⁻⁶ at 5 nm⁻¹. Under Eq. S5 with σ = 127 mN/m, those points need κ of about 660 and 220 kBT, not 26.2; the low-q segment does agree with 127 mN/m, and the same equation and normalisation reproduce the PC plot. The object in Fig. S4a is about 0.7×1.1 µm (200 nm scale bar), although DOPC was extruded through 100 nm.

**Literature.** Rautu et al. [C-002], the cited source, obtain 19 ± 1 kBT with their projection correction and quote 27 ± 2 as earlier flicker values. 26.2 ± 9.0 overlaps both.

**Alternatives.** The large object may be an aggregate or a different structure; it is not discussed.

**Standard practice.** Several vesicles of known size and a fit that reproduces the plotted data. (P-5, P-21)

**Strongest reading.** A value of 26.2 ± 9.0 kBT is stated; the plotted spectrum does not reproduce it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; C-002
- **Would settle it:** Show the fitted curve over the data with the parameters and prefactor used.
- **Summary:** The plotted high-q fit is inconsistent with the quoted κ under the paper's equation.

### B-06: Lipid-specific differences resolved

**Claim (verbatim).** "LTEM-flicker spectroscopy accurately resolves lipid-specific mechanical differences across PC-family bilayers" (p.5)

**Internal evidence.** The comparison is 6 PC objects (10.8 ± 2.3) against one DOPC object (26.2 ± 9.0) of different size, with the DOPC fit inconsistent with its plot (B-05).

**Literature.** Pan et al. [C-010] study cholesterol effects in synthetic PCs; the abstract and tables read do not address soy PC.

**Alternatives.** Object size, contrast and noise differ between the two.

**Standard practice.** Several DOPC vesicles analysed identically. (P-17, P-18)

**Strongest reading.** Two different numbers were obtained.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p.5, Figs. 2, S4
- **Would settle it:** Matched-size PC and DOPC populations, analysed blind.
- **Summary:** One DOPC object with an inconsistent fit cannot show resolution of lipid differences.

### B-07: PC interfacial tension

**Claim (verbatim).** "The interfacial tension values extracted from LTEM flicker spectroscopy are systematically higher (Fig. 2D) than those reported for free-standing lipid bilayers" (p.5; Fig. 2D (mean 181.48 ± 39.03 mN/m))

**Internal evidence.** The mean is 181 mN/m for intact liposomes. The statement that the fitted values are higher than those of free bilayers holds; calling them interfacial tensions of the liposomes does not. The text speaks of an "apparent" tension but reports and compares it as σ.

**Literature.** Micropipette lysis tensions of fluid PC bilayers are about 9 to 10 mN/m for monounsaturated chains, about 5 with two cis double bonds in a chain and 3 for diC18:3 [C-006, abstract].

**Alternatives.** The fitted σ is an artefact of the formula, normalisation or noise.

**Standard practice.** A value this far above the rupture tension must be tested as an error first (P-13). (P-13)

**Strongest reading.** Narrower statement established: the fitted low-q coefficient is far above published bilayer tensions. At 20 to 60 times lysis tension it cannot be the tension of an intact bilayer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2D; C-006
- **Would settle it:** Refit with the correct expression; report σ against lysis tension.
- **Summary:** The fitted values are higher, but an intact bilayer cannot carry about 181 mN/m.

### B-08: Elevated σ accounted for

**Claim (verbatim).** "together they quantitatively account for the systematically elevated σ values observed across all assembly types in this study" (p.5-6)

**Internal evidence.** No calculation is given. With the paper's κ = 10 kBT and R = 50 nm, κ/R² = 4.1×10⁻²⁰ J / 2.5×10⁻¹⁵ m² = 1.6×10⁻⁵ N/m = 0.016 mN/m, about 10⁴ times below 181 mN/m. Even R = 5 nm gives 1.6 mN/m. No number is offered for confinement.

**Literature.** The confinement effect is cited to a book [35] not opened, so its possible size is not judged here.

**Alternatives.** A fit or normalisation error explains the size without any new physics.

**Standard practice.** A number for each mechanism, and σ versus liquid thickness (proposed only as future work, p.15). (P-4, P-13)

**Strongest reading.** No quantitative account is given. The one term that can be computed is about 10⁴ times too small; confinement is left unquantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.5-6 arithmetic
- **Would settle it:** Compute each term; vary the spacer thickness.
- **Summary:** No calculation is given; the curvature term falls four orders short and confinement is unquantified.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: splits or merges, none
