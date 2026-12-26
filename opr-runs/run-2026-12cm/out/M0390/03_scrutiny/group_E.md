# Group E: Commissioned performance and benchmarks

### E-01: FIM performance is presented

**Claim (verbatim).** "we will present the performances of our incident flux monitor (FIMs)" (p. 10)

**Internal evidence.** Section V has timing, resolving power, NiO, La2CuO4 and time-resolved data. No figure, table or number on FIM linearity, noise or calibration appears.

**Literature.** Not applicable.

**Alternatives.** A section removed in drafting.

**Standard practice.** Normalisation-monitor noise and linearity set the floor of difference spectra (P-10).

**Strongest reading.** FIMs exist and are read out; their performance is not reported.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 10–14
- **Would settle it:** add the FIM data or remove the sentence.
- **Summary:** The announced FIM performance is absent from the paper.

### E-02: anomaly near −0.1 ps

**Check.** In Fig. 10(a) the raw points dip most at about −0.22 ps (ΔR/R ≈ 0.87) and −0.17 ps; at −0.12 ps the raw value is back near 0.975, with a smaller shortfall again near −0.07 ps. The caption repeats −0.1 ps. The explanation by a timing jump is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 10(a)
- **Would settle it:** correct the value in text and caption.
- **Summary:** The plotted dip is near −0.2 ps.

### E-03: time resolution 0.146(15) ps

**Claim (verbatim).** "Applying the ATM correction restores a smooth decay and yields a time resolution of 0.146(15) ps." (p. 11)

**Internal evidence.** Fig. 10(a) shows the corrected step; its 10–90% width of ≈0.16 ps corresponds to a Gaussian FWHM of ≈0.14 ps, consistent. The scan used undispersed SASE at 102 Hz, stated. The fit model and meaning of the width (FWHM or σ) are not stated.

**Literature.** The monochromator used for RIXS stretches pulses: ref 21, Fig. 5, gives for the 450 l/mm grating an rms of roughly 85 fs at 930 eV and 175 fs near 534 eV (read from its log plot, ±15%) [C-001].

**Alternatives.** Estimate (reviewer's): FWHM = 2.355σ gives ≈0.20 ps and ≈0.41 ps; in quadrature with 0.146 ps this is ≈0.25 ps at Cu L and ≈0.44 ps at O K, if the slit and grating illumination match ref 21's assumptions and the 450 l/mm grating is used.

**Standard practice.** Give resolution for the RIXS configuration (P-9).

**Strongest reading.** 0.146(15) ps for the zero-order configuration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11, Fig. 10; C-001
- **Would settle it:** a cross-correlation with the monochromator at the RIXS setting.
- **Summary:** The value holds for the undispersed beam, not for monochromatic RIXS.

### E-04: elastic lines are Gaussian

**Claim (verbatim).** "The profile remains sharp and symmetric at all X-ray energies measured and can be well reproduced by a Gaussian function." (p. 11)

**Internal evidence.** Reviewer's refit of the markers digitized from the image in Fig. 11(a), each with free amplitude, centre, width and constant offset. rms residual, Gaussian against pseudo-Voigt: 0.018/0.009 (400 eV), 0.025/0.023 (530), 0.021/0.014 (850), 0.018/0.009 (930), in peak-normalized units. The pseudo-Voigt mixing is 0.3–0.5 Lorentzian. Between one and two FWHM from centre the data lie above the Gaussian (400 eV: 0.055 against 0.024). The pseudo-Voigt resolving powers, 13.0, 11.3, 11.4 and 11.3 ×10³, match Fig. 11(b) more closely than the Gaussian ones (12.2, 10.9, 10.9, 11.0). The plotted fit lines have the same pointed peak and long tails.

![Fig. 11(a) of the paper](../figures/fig11a.png)

*What to look at. From Fig. 11(a) of Shen et al., arXiv:2611.36999v1; cropped. The tails at 400 and 930 eV fall off much more slowly than a Gaussian of the same width.*

**Literature.** Not applicable.

**Alternatives.** Grating scatter or detector charge spread would give such tails.

**Standard practice.** Name the fitted function and give widths with uncertainty (P-4, P-8).

**Strongest reading.** Symmetric lines with non-Gaussian tails, described by a Voigt-like shape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11(a)
- **Would settle it:** publish the fit function, parameters and residuals.
- **Summary:** The lines have tails a Gaussian misses; a pseudo-Voigt fits better.

### E-05: resolving power above 10,000 from O K to Cu L at 33 kHz

**Claim (verbatim).** "a resolving power above 10,000 across the soft X-ray window from the O K to the Cu L edges at a 33 kHz repetition rate" (abstract)

**Internal evidence.** Fig. 11(b): E/ΔE ≈ 13.0, 11.8, 11.4, 11.4 ×10³ at 400–930 eV on carbon tape; all four stay above 10⁴ for Gaussian or pseudo-Voigt fits (E-04). Not stated: monochromator grating, exit slit, spectrometer order, repetition rate, count time, eV-per-pixel calibration, uncertainty. On samples the paper quotes ≈0.05 eV at O K (E/ΔE ≈ 10,700, agrees) but ≈0.1 eV at Cu L (≈9,400), and the low-loss peaks of Figs. 13 and 14 are ≈0.14–0.17 eV wide (F-04).

**Literature.** Ref 72 states its spectrometer resolution directly, 37 meV at Cu L3 [C-004].

**Alternatives.** Sample lines include unresolved phonons, so they overstate the instrument width; carbon-tape conditions may have used a narrower slit or longer count than science runs.

**Standard practice.** Settings and calibration with the number (P-8).

**Defence pass.** Sec. V B 1 and Fig. 11 give the combined resolution on an elastic scatterer under the 1500 l/mm grating, above 10⁴ at all four energies, and footnote a of Table I says the Achieved values were commissioned at 33 kHz. The smallest refitted value (about 11,000) is still above the threshold. The quoted ≈0.1 eV at Cu L is one figure and marked approximate, and sample peak widths include phonons. The claim stands as written; settings, calibration and uncertainty are a documentation gap.

**Strongest reading.** As written, for elastic scattering from carbon tape. Fig. 11 does not itself state the repetition rate or the other settings, and no sample spectrum demonstrates the number at Cu L.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V B 1, Fig. 11, Table I footnote a
- **Summary:** Carbon-tape lines clear 10⁴ at four energies; settings, calibration and uncertainty are not given.

### E-06: NiO features reproduced

**Check.** Fig. 12(b) shows peaks near 1.1 and 1.7 eV and broad weight with structure at 4–5 and above 5 eV. The abstract of ref 70 reports dd excitations at 1 eV, double-singlet creation at 1.75 eV, nonlocal charge transfer at 4–5 eV and local charge transfer above 5 eV [C-003]; the full text was not reached.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 12; C-003
- **Summary:** The features match those listed in ref 70's abstract.

### E-07: ten times better resolution than ref 70

**Check.** ≈0.05 eV agrees with E/ΔE ≈ 1.1×10⁴ at 534 eV. The 0.5 eV of ref 70 is not in its abstract [C-003], and its full text could not be opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** the resolution stated in ref 70's full text.
- **Summary:** The comparison value could not be checked.

### E-08: La2CuO4 spectrum reproduced

**Claim (verbatim).** "these data confirm that qRIXS reproduces the canonical Cu L3-edge spectrum of La2CuO4, resolving the dd excitations and the high-energy charge-transfer response and, most importantly, the low-energy magnetic excitations" (pp. 12–13)

**Internal evidence.** Fig. 13(b): a 0.32 eV peak of ≈0.31 ± 0.035 counts/s against a 0.06–0.10 valley, a shoulder near 0.47 eV, and dd peaks near 1.8 eV. The error bars fit 270 s of Poisson counting (N = (0.31/0.035)² ≈ 80; 80/0.31 s⁻¹ ≈ 260 s). The momentum is self-consistent: E = 937.7 eV and 2θ = 145.58° give |q| = 2(E/ħc)sin(2θ/2) = 0.908 Å⁻¹, matching (0.29, 0.29, 1.28) with a ≈ 3.80 Å, c ≈ 13.15 Å (recalled lattice constants).

**Literature.** Ref 72 reports magnon, multimagnon (about 400–600 meV) and dd excitations in La2CuO4 at 931.5 eV [C-004].

**Alternatives.** The 6 eV offset between nominal 937.7 and 931.5 eV is explained as monochromator calibration (ref 71 footnote); the absorption curve is a single peak as expected.

**Standard practice.** Count time and errors given (P-7).

**Strongest reading.** As written; the charge-transfer continuum is weak on the inset's scale.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13; C-004
- **Summary:** Magnetic and dd features appear with adequate counting statistics.

### E-09: out of reach of earlier LCLS spectrometers

**Check.** The earlier LBCO tr-RIXS used 0.7 eV resolution [C-002], which cannot separate a 0.32 eV magnon from the elastic line. Refs 29–32 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Earlier 0.7 eV resolution could not resolve a 0.32 eV excitation.

## Group E summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
