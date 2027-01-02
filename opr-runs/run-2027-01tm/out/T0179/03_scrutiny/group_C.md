# Phase 3: Group C, Ellipsometry, model and validation

### C-01: Extraction of both tensor components

**Claim (verbatim).** "the combination of (i) multiple angles of incidence, (ii) a well-defined multilayer stack (Si/SiO2 /PbTaSe2 ), and (iii) the symmetry-imposed uniaxial tensor form yields a physically consistent extraction of εab and εc" (Results, p. 4)

**Internal evidence.** Table 1 reproduces the plotted fit (reviewer's transfer matrix with approximate Si constants: rms 0.52° in Ψ, 1.13° in Δ on 288 points digitized from Fig. 2B,C). Reviewer refits of those points (unweighted, as Eq. S12): (a) εc forced metallic at all energies (Drude only, ε∞ ≤ 0), same ab form: sum of squares 211 against 219 for Table 1 (234 with ab Drude Γ ≥ 0.1 eV). It has no Type-II window, but is Type-I above about 1.45 eV, and its c-axis Drude weight sits at the upper bound. (b) Same oscillator form as the paper, other starts: 167 (178 with Γ ≥ 0.1, ε∞ ≥ 0.5), with Re εc ≈ −5 to −6 and Re εab ≈ +3 at 2.0 eV, the opposite of Table 1. A second, independent digitization (384 points) gives 287 (Table 1), 227 (best), 276 (a) and 271 (Type-II forbidden everywhere). So the best fits prefer a Type-II window near 1 eV, by about a fifth in sum of squares, but Table 1 itself is no better than fits without one.

**Literature.** Ref. [20] reports that ellipsometry on a high-index layered film has low sensitivity to the out-of-plane component and adds near-field data to fix it [C-001].

**Alternatives.** An isotropic or otherwise constrained response, absorbed into correlated Drude-Lorentz parameters. The 95 % bands come from the local covariance (SI S7) and cannot show separate minima.

**Standard practice.** No residuals, correlation matrix, sensitivity plot or fit bounds (P-18, P-19, P-10).

**Strongest reading.** The data constrain εab near 0.8–1.3 eV well (all reviewer fits agree on its sign and size there); they constrain εc weakly.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, SI S4, S7; C-001
- **Would settle it:** Sensitivity and correlation analysis of εc; Mueller-matrix or thicker-oxide and multi-thickness data; a measurement that couples to Ez.
- **Summary:** εc is not shown to be determined: fits with no Type-II window match the digitized Ψ, Δ about as well as Table 1, though better fits keep one.

### C-02: Isotropic description

**Claim (verbatim).** "an isotropic dielectric description is sufficient to capture the optical response of PbTaSe2 over the measured spectral and angular ranges" (SI S4, p. S18)

**Internal evidence.** Table S1 as printed gives rms 0.63° (Ψ) and 1.56° (Δ) on the digitized points, against 0.52° and 1.13° for Table 1.

**Literature.** None needed.

**Alternatives.** Misfit may reflect the model form in both cases.

**Standard practice.** P-18: a fit metric is needed to call either sufficient.

**Strongest reading.** An isotropic model reproduces the main spectral features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S5A,B
- **Would settle it:** Report the error metric for both models.
- **Summary:** The isotropic fit follows the trends but misses visibly more than the anisotropic one, mainly at 60°.

### C-03: Agreement of experiment with DFT

**Claim (verbatim).** "The experimental dielectric functions εab and εc show good overall agreement with DFT" (Results, p. 4)

**Internal evidence.** At 1.5–2.5 eV the fitted Re εab is −1 to −3 and DFT is +3 to +6. At 0.8 eV Im εab is ≈8.6 (fit) and ≈18 (DFT). Near 0.8 eV Im εc is ≈2 (fit) and ≈8 (DFT). The DFT Δ at 60° lies up to about 20° from the data (Fig. 2C).

**Literature.** None needed.

**Alternatives.** Sample disorder or broadening could explain differences but is not shown.

**Standard practice.** Quantified comparison (P-12). The paper states the εab sign difference at higher energies (p. 4) and calls the agreement qualitative (p. 5).

**Strongest reading.** Both show a metallic εab below 1.1 eV, a sign change of εc near 0.8 eV and an εc resonance near 1.2–1.4 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2B–E, 3, pp. 4–5
- **Would settle it:** State quantitative differences, and compute Ψ, Δ from DFT with an uncertainty.
- **Summary:** Agreement is qualitative, near 0.8–1.1 eV; εab differs in sign above about 1.5 eV and Im ε by factors of two to four.

### C-04: In-plane metallic response

**Check.** Negative Re εab with a large Drude term appears in the fit, in DFT, in every reviewer refit below 1.3 eV; FTIR reflectance is high and flat (≈0.86).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Robust across models and data.

### C-05: Suppressed out-of-plane conduction

**Claim (verbatim).** "the reduced Drude weight and delayed interband onset in εc indicate limited interlayer transport" (Results, p. 4)

**Internal evidence.** Fig. 2F spans 0.1–0.8 eV, almost wholly below the ellipsometry range (0.73–2.58 eV). The best reviewer refits also give a small c-axis Drude weight (about 3–4 eV² against 22–24 in plane), but fits with it equal to or far above the in-plane value match about as well as Table 1. DFT σc equals σab near 0.1 eV and is lower, by up to about 2.5 times, from 0.2 to 0.8 eV (Fig. 2F). The onset of εc interband terms (Lorentz at 1.41 eV, width 0.35) is not earlier or later than the ab terms in any clear sense (ab has one at 0.94 eV).

**Literature.** No transport anisotropy is cited.

**Alternatives.** The fitted low c-axis weight may depend on the fit.

**Standard practice.** Independent c-axis measurement (P-8, P-11).

**Strongest reading.** Table 1, the best refits and DFT above 0.2 eV all put less free-carrier response along c; this suggests, but does not measure, limited interlayer transport. The delayed onset is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-01
- **Basis:** paper: Figs. 2F, 3B, Table 1
- **Would settle it:** Polarized infrared reflectance on an ac face, or anisotropic transport.
- **Summary:** A smaller c-axis free-carrier response is suggested by fits and DFT but not fixed by data; the delayed interband onset is not shown.

### C-06: Fitted Re εab negative throughout

**Check.** Recomputed from Table 1: Re εab is negative from 0.73 to 2.58 eV (−0.8 at its closest to zero). The statement concerns this fit only; whether the data require it is C-01 and D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True of the Table 1 model.

### C-07: Reason for the DFT discrepancy

**Claim (verbatim).** "This discrepancy arises because the DL model emphasizes the low-energy free-carrier response constrained by the ellipsometric window" (Results, p. 4)

**Internal evidence.** No analysis tests the explanation. Reviewer refits of the same form give positive Re εab at 1.7–2.3 eV, so the model form does not force it negative.

**Literature.** None needed.

**Alternatives.** Non-uniqueness of the fit; DFT error; sample quality.

**Standard practice.** A test on synthetic data (P-10).

**Strongest reading.** The window limits what DL parameters can capture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Fit the DFT dielectric function with the same DL model over the same window.
- **Summary:** Asserted as the cause without a test.

### C-08: FTIR validation

**Claim (verbatim).** "The FTIR reflectance therefore directly constrains the Drude contribution of the isotropic model and provides an independent experimental anchor" (SI S4, p. S20)

**Internal evidence.** Fig. S5C: data ≈0.86 ± 0.01 (reading), model ≈0.975, DFT 0.97 to 0.87; the model is at or above the upper +σ envelope over much of the range. The caption says the green curve was extended from the ellipsometry fit, so the FTIR data did not constrain it. Reviewer calculation from Table 1 for a 59 nm film gives 0.91–0.94, still above the data. The gap is about two of the plotted σ. The text also calls the reflectance close to unity.

**Literature.** None needed.

**Alternatives.** Reference or aperture losses, surface scattering, or a different flake; none is examined.

**Standard practice.** Agreement within uncertainty on the same sample (P-21).

**Strongest reading.** The high, flat reflectance shows a metallic response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5C
- **Would settle it:** Fit FTIR jointly with the ellipsometry on the same flake, of stated thickness.
- **Summary:** The measured reflectance (≈0.86) shows a metal but lies below the unfitted model curve (≈0.98), so it does not anchor the Drude term.

### C-09: 635 nm reflectance validation

**Claim (verbatim).** "a reflection spectrum measured at normal incidence (635 nm) is in good agreement with both the experimentally extracted and DFT-predicted permittivity spectra" (Results, p. 4)

**Internal evidence.** The measurement is a single wavelength, not a spectrum. The fit predicts 0.44 (reviewer: 0.444 from Table 1), 26 % above the measured 0.35. The flake reads the same as bare substrate. The substrate check (measured 0.34, simulated 0.35) does not recompute: the reviewer gets 0.13 for 300 nm SiO2 on Si at 635 nm and 0.19 for 285 nm; 0.35 is the value for bare silicon. So the absolute calibration is not verified either. Fig. S7B uses 200 nm PbTaSe2 on 300 nm SiO2, not the 59 nm flake (a 59 nm film would give 0.446). Normal incidence does not probe εc.

**Literature.** None needed.

**Alternatives.** Surface roughness or oxidation of the flake, an error in εab, or a calibration error.

**Standard practice.** Same sample, stated uncertainty (P-21).

**Strongest reading.** The reflectance is of the same order as the models, and closer to DFT (0.38).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S8, Fig. S7
- **Would settle it:** Reflectance spectrum of the ellipsometry flake across 480–1700 nm with an error bar.
- **Summary:** Measured 0.35 against 0.44 predicted by the fit, at one wavelength; the bare-substrate check also fails to recompute.

### C-10: Spectral weight, cited to PbTaSe2

**Claim (verbatim).** "Spin-orbit coupling further redistributes spectral weight without eliminating the underlying anisotropic metallic response, consistent with the behavior observed in PbTaSe2 [23]." (Results, p. 4)

**Internal evidence.** Fig. S6 supports the calculated redistribution.

**Literature.** Ref. [23] (arXiv version read) has no conductivity or dielectric data [C-003].

**Alternatives.** None.

**Standard practice.** P-12.

**Strongest reading.** SOC changes the calculated spectra.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Cite an optical or transport measurement, or drop "observed".
- **Summary:** Ref. [23] reports photoemission of nodal lines and no optical or anisotropy measurement.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-08, C-09
- Registry changes made in this phase: none
