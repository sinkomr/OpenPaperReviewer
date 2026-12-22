# Group B

### B-01: emergence of the pulse

**Check.** Fig. 1a is broad and long-lived; Fig. 1c and the red and blue traces of Fig. 1d show short pulses. The fluence of Fig. 1a is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a-d
- **Summary:** Visible in the data.

### B-02: spot fluences

**Claim (verbatim).** "7.06 and 42.36×103 µJ cm-2" (p. 3; Fig. 2)

**Internal evidence.** Two values are stated, with no spot size, pulse energy, repetition rate or calibration.

**Literature.** Cassidy et al. [C-006] give a 400 nm-class absorption cross-section of 2.3×10⁻¹³ cm² for a CdS/CdSe/CdS quantum shell with a 4.5 nm core (the paper states no particle size), and biexciton ASE thresholds near 10 µJ cm⁻²; Nagamine et al. report 10.6 µJ cm⁻² [C-007]. Order-of-magnitude estimate: 42 mJ cm⁻² ÷ (3.10 eV × 1.60×10⁻¹⁹ J/eV = 4.97×10⁻¹⁹ J) = 8.5×10¹⁶ photons cm⁻²; × 2.3×10⁻¹³ cm² ≈ 2×10⁴ absorbed photons per particle. Even a tenfold smaller cross-section gives 2×10³. The same estimate for 168 µJ cm⁻² (stripe) gives about 80.

**Alternatives.** The unit or the spot area may be wrong by a large factor; or the sample absorbs far fewer photons than estimated; or the film is degrading under excitation.

**Standard practice.** State spot size, pulse energy and repetition rate, and show the signal is reversible (P-5, P-13, P-26). The paper does not discuss why spot fluences are some three orders of magnitude above the stripe and literature values.

**Strongest reading.** Spot data were taken at fluences the authors label 10³–10⁴ µJ cm⁻²; their absolute values cannot be checked and look implausibly high.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; C-007; paper: p. 3, Fig. 2
- **Would settle it:** Pulse energy, beam profile at the sample and a forward-backward power scan.
- **Summary:** No calibration information, and the values imply thousands of excitons per particle.

### B-03: pulse narrowing

**Check.** Digitized widths at half maximum are about 37 ps (7.06×10³) and 21 ps (42.36×10³).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Visible in the traces.

### B-04: three orders of magnitude

**Claim (verbatim).** "The peak intensity rises by nearly three orders of magnitude from the low-excitation SE level." (p. 4, Fig. 1d)

**Internal evidence.** Fig. 1d: green (low fluence) about 180, blue peak 5.2×10⁴, a ratio near 290, or 2.5 orders. Fig. 1a lists N_acc = 1000 and Figs. 1b,c N_acc = 100; if the traces are raw accumulations the per-pulse ratio is about 2900 (3.5 orders). The paper does not say whether Fig. 1d is normalized.

**Literature.** Not applicable.

**Alternatives.** Normalization choice alone changes the number tenfold.

**Standard practice.** State the intensity normalization (P-8).

**Strongest reading.** The peak rises by between about 2.5 and 3.5 orders of magnitude, depending on normalization.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a-d
- **Would settle it:** Statement of how Fig. 1d is normalized.
- **Summary:** The ratio depends on an unstated normalization.

### B-05: delay relative to SE

**Claim (verbatim).** "Both occur later than the low-excitation SE response, indicating a finite buildup process before the strong transient emission." (p. 4, Fig. 1d)

**Internal evidence.** In Fig. 1d the green trace rises near 90–100 ps and is nearly flat from about 110 ps (digitized maximum about 117 ps); the blue maximum is at 111.5 ps and the red at 119–121 ps. Neither is clearly later than the rise of the low-fluence signal. No pump time zero or instrument response is shown.

**Literature.** SF delay is defined from the excitation [C-001, C-005].

**Alternatives.** A spontaneous signal reaches its maximum at once within the instrument response and then decays slowly, so any short pulse with a finite rise, including ASE, peaks after its onset. Streak trigger drift between acquisitions also shifts traces; the L = 3.0 mm and 2.1 mm peaks differ by about 40–50 ps (Fig. 3).

**Standard practice.** A pump-scatter time reference in the same sweep and the instrument response (P-17).

**Strongest reading.** The intense pulses peak roughly 10–25 ps after the signal onset; a delay attributable to coherence buildup is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. 3
- **Would settle it:** Traces with a simultaneous pump reference and measured instrument response.
- **Summary:** Time zero and response are not shown, so buildup delay is not established.

### B-06: peak shift

**Check.** Red and blue maxima differ by 7.5–9 ps in the digitized traces. It assumes a stable time base between the two acquisitions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** Matches the traces as plotted.

### B-07: 1/e decay times

**Check.** Labels on Fig. 1d give 18.49 and 9.71 ps. No fit range or uncertainty is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Summary:** As labelled on the figure.

### B-08: delayed maxima

**Check.** The blue and red traces show second maxima near 240–250 ps and weaker structure later; the low-fluence trace does not.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d
- **Summary:** Delayed maxima are visible at high fluence.

### B-09: Burnham–Chiao ringing

**Claim (verbatim).** "Burnham–Chiao ringing is also observed, revealing the characteristic collective radiation dynamics of SF." (Abstract; p. 4)

**Internal evidence.** Delayed maxima exist (B-08). The reviewer measured their separation from the main pulse in the digitized traces: about 124 ps at 42.36×10³ and 129 ps at 7.06×10³ (L = spot), and 140 ps at both 168.2 and 504.6 µJ cm⁻² (L = 2.1 mm), with about ±3 ps reading uncertainty. Over a 6-fold fluence change the burst width changes from about 37 to 21 ps while the separation stays within about 5 ps. The delayed maximum is also some 6–10 times the fitted τ_R. The paper gives no model of the ringing.

**Literature.** Heinzen et al. [C-014] confirm ringing as an intrinsic feature of SF in a rubidium vapour. In Burnham–Chiao ringing the period is set by the collective coupling: Kobiyama et al. [C-001] describe it as a Rabi-like exchange between field and polarization, and Jho et al. [C-005] give a pulse duration ∼ 1/ω_c ∼ N^-1/2, so the period is expected to shorten as the number of excited emitters rises (the reviewer's inference from these). Kobiyama et al. [C-001], the paper's Ref. 13, observe SF-like ringing at room temperature in ASE with long stripes, reproduce it with a carrier-refilling simulation, and state that ringing is not a unique signature of SF. Their ASE ringing needs long stripes; with small spots they see none. The paper's spot size is not stated, so that case bears more directly on the stripe data than on the spot data.

**Alternatives.** (1) ASE with refilling from hot carriers or higher multiexciton states [C-001]: not excluded. (2) A second emission process or band (D-01): not excluded. (3) A replica of the main pulse from a reflection or electronic echo would explain a fixed separation, but the paper's traces argue against it: a linear replica keeps the shape and relative height of the main pulse, whereas at 504.6 µJ cm⁻² the second peak is broader (about 29 against 18 ps), its relative height falls from about 0.06 to 0.02 between 168.2 and 504.6, and the separation differs between spot and stripe (124–129 against 140 ps). The paper tests none of these.

**Authors' strongest reply.** The delayed maxima appear only at high fluence, in both geometries. This shows that they depend on strong excitation, which ASE with refilling also does.

**Standard practice.** Show the ringing period against fluence, check for replicas with a reference pulse, and compare with a Maxwell–Bloch calculation (P-18, P-22).

**Strongest reading.** Delayed secondary maxima appear after the intense pulse. That they are Burnham–Chiao ringing is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. 3h; C-001; C-005
- **Would settle it:** Delay of the second maximum versus fluence over a wide range, compared with a Maxwell–Bloch and a refilling model.
- **Summary:** Delayed peaks keep a fixed separation as fluence changes, and other causes are not excluded.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-09
- Registry changes made in this phase: none
