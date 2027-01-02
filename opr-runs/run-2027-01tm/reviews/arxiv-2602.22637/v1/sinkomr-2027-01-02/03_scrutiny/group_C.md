# Group C: Josephson spectroscopy on Sb2Te3/FeTe

### C-01: Superfluid density relation

**Check.** Ref. 57 uses superfluid density ∝ (Ic RN)² [C-003, preprint]. The form with zero-bias conductance follows when Ic² ∝ g in the phase-diffusive limit. It is a proxy, not an absolute density.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-003
- **Summary:** The standard (Ic RN)² estimator; valid as a proxy in the phase-diffusive limit.

### C-02: Phase-diffusive regime

**Claim (verbatim).** "confirming that our Josephson STM/S measurements are conducted in the phase-diffusive regime" (Methods, p. 12)

**Internal evidence.** Ambegaokar-Baratoff with Δtip = 1.37 meV reproduces EJ ≈ 7 µeV (Sb, RN 0.92 MΩ) and ≈ 17 µeV (Bi, RN 0.4 MΩ). The deposited RN map behind Fig. 4e averages 0.276 MΩ [C-013], giving EJ ≈ 24 µeV against kBT = 26.7 µeV. Extended Data Fig. 8b goes to 0.148 MΩ, where EJ ≈ 45 µeV exceeds kBT.

**Literature.** Standard Ambegaokar-Baratoff relation.

**Alternatives.** Using Δ1 rather than Δ2 lowers EJ by about 20%.

**Standard practice.** Quote the RN of each dataset (P-3).

**Strongest reading.** Sb2Te3 data are phase-diffusive; Bi2Te3 map data are marginal (EJ ≈ 0.7-0.9 kBT).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Extended Data Fig. 8b,d; C-013
- **Would settle it:** EJ at the actual setpoints, and a check that gJ ∝ RN⁻² there.
- **Summary:** Holds for Sb2Te3; for Bi2Te3 the measured RN is 0.28 MΩ, not 0.4 MΩ, bringing EJ close to kBT.

### C-03: Nb-tip modulation matches PtIr

**Claim (verbatim).** "The modulation observed in the deconvoluted dI/dV spectra (Extended Data Fig. 5c) is consistent with that obtained using a PtIr tip (Fig. 2c,d)." (p. 7)

**Internal evidence.** Extended Data Fig. 5c shows a periodic change of the inner gap region. The outer peak, which gives Δ2, does not visibly move between the Δ2,max and Δ2,min spectra of Fig. 3b or 5b. In the deposited Fig. 3c spectra [C-013] its half-separation drifts from 5.00 to 5.24 meV along 3.8 nm and oscillates at the 0.74-0.76 nm period by at most 0.008 meV, against 0.024 meV for the same measure in Fig. 2c. Deconvolved spectra give 0.004 meV.

**Literature.** None needed.

**Alternatives.** Different area, where the modulation is weaker (amplitude varies ×4 across the Fig. 2 field); a different tip; deconvolution smoothing. The paper tests none.

**Standard practice.** Extract Δ from the Nb-tip data and compare numerically (P-6).

**Effect.** This is a cross-check. The gap modulation rests on the PtIr maps (Fig. 2h-l, p. 5-6) and stands without it; what it leaves open for the anticorrelation is judged under C-08.

**Strongest reading.** The Nb-tip spectra are periodically modulated at low bias; they do not confirm the Δ2 energy modulation at the PtIr amplitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 5b,c; Fig. 3b-d; C-013
- **Would settle it:** Fitted Δ1,2 along the Fig. 3a cut with uncertainties, or both tips' analysis on one field.
- **Summary:** Low-bias spectral shape modulates, but the outer gap peak shifts at most a third as much as with the PtIr tip.

### C-04: Josephson peak seen

**Check.** Fig. 3e-g show a zero-bias peak and I-V extrema that grow monotonically as RN decreases from 2.50 to 0.92 MΩ, as expected for pair tunneling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e-g
- **Summary:** Peak grows as RN falls and the I-V shows the expected shape.

### C-05: Zero-bias signal is periodic

**Check.** NJ along the cut runs from 0.81 to 4.05 (first harmonic ±56% of the mean) with a period of about 0.74 nm [C-013].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3h,i; C-013
- **Summary:** The periodic modulation is large and clear in the deposited data.

### C-06: Direct real-space imaging

**Claim (verbatim).** "Our Josephson STM/S measurements provide direct real-space imaging of the CPDM states with a wavelength corresponding to the periodicity of the moiré superlattice." (Abstract; Fig. 3)

**Internal evidence.** The Sb2Te3 Josephson evidence is a single 3.8 nm cut, shorter than the 4.7 nm long moiré period, showing a 0.74 nm period. That is also a Te lattice period along this direction: in the deposited gap maps two of the three Bragg vectors project onto the minor diagonal at exactly the wavenumber of Q1 and Q2, so a single cut cannot tell moiré from lattice contrast. No 2D NJ map of Sb2Te3 appears in the main text or Extended Data. NJ varies by a factor of five while the measured gaps vary by about 2%; Ic RN ∝ Δ predicts only a few percent in NJ. Height oscillates by ~30 pm on the same period (Fig. 3i). RN along the cut is not plotted in this version, although the deposit contains an RN trace near 0.92 MΩ with 3% scatter.

**Literature.** Cited SJTM studies normalize by RN as here [C-003].

**Alternatives.** Site-dependent tip-sample coupling (orbital or corrugation effects) changes gJ without a change of the pair condensate; a lattice-periodic component at Q1+Q2. The RN normalization removes only the part that scales with the normal conductance.

**Standard practice.** A 2D map covering several moiré cells, setpoint independence, and a control surface without moiré (P-4, P-5, P-11).

**Strongest reading.** The Josephson signal oscillates strongly with a 0.74 nm period along one cut of Sb2Te3/FeTe.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h-k, Fig. 4e-g; C-013
- **Would settle it:** A 2D NJ map of Sb2Te3/FeTe over several long periods at two or more junction resistances.
- **Summary:** For Sb2Te3 the evidence is one 3.8 nm linecut, along which moiré and lattice periods coincide, with contrast not separated from tip-height effects.

### C-07: NJ maxima at Te+ sites

**Claim (verbatim).** "NJ(r) reaches a maximum at Te+ sites and a minimum between Te- and Te+ sites across adjacent moiré unit cells (Fig. 3i)." (p. 7)

**Internal evidence.** First-harmonic phases of NJ and Z differ by 0.11π in the deposited data.

**Literature.** None needed.

**Alternatives.** The same alignment would follow from tip-height coupling (C-06).

**Standard practice.** Site assignment from an image at the same setpoint.

**Strongest reading.** NJ is highest near height maxima.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i, Extended Data Fig. 3; C-013
- **Summary:** NJ and height peak nearly together in the same scan line; the Te+ labelling rests on the bias-dependent height contrast.

### C-08: Anticorrelation of NJ and gaps

**Claim (verbatim).** "NJ(r) exhibits a nearly zero phase shift relative to the moiré superlattice (Fig. 3k), showing an anticorrelation with Δ1,2 modulations (Fig. 2g)." (p. 7)

**Internal evidence.** NJ comes from a Nb-tip cut, Δ from a PtIr-tip cut in another scan. The link is each one's phase to its own height profile. Both profiles were recorded at 10 mV (captions of Figs. 2 and 3), so the bias dependence of the contrast (Extended Data Fig. 3) is not an objection, but the tips and areas differ. The NJ period on this cut is also a lattice period (C-06), and a lattice-periodic junction effect in step with height would give the same zero phase. The Nb data, where both could be compared directly, show no resolvable Δ2 shift (C-03). Fig. 3k puts all 101 counts in one bin, so it carries no spread.

**Literature.** See C-09.

**Alternatives.** A tip-dependent height registry would flip or shift the inferred relation.

**Standard practice.** Δ and NJ on the same pixels (P-6, P-8).

**Strongest reading.** NJ is roughly in phase with height in one dataset and gaps roughly out of phase with height in another.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, 3k; C-013
- **Would settle it:** Simultaneous Δ(r) and NJ(r) with one Nb tip on one field.
- **Summary:** Inferred by comparing two separate datasets through their own height profiles; not measured point by point.

### C-09: Cuprate analogy

**Claim (verbatim).** "We note that a similar anticorrelation has been reported in cuprates58,59, suggesting that the CPDM states in 1QL Sb2Te3/6UC FeTe bilayers may host an unconventional Cooper-pair wavefunction." (p. 8)

**Internal evidence.** No analysis links the phase relation to pairing symmetry.

**Literature.** Ref. 58 reports an inverse relation between local Ic RN and local gap in Bi-2212 [C-007]; ref. 59 an anticorrelation between two gap maps [C-008]. Both were read as repository manuscripts. Neither concerns a moiré or lattice-periodic modulation.

**Alternatives.** Gap-to-pair-density anticorrelation can arise from competing order or spatially varying density of states.

**Standard practice.** A phase- or symmetry-sensitive test.

**Strongest reading.** An analogous inverse relation exists in cuprates; it does not indicate the wavefunction here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: p. 8; C-007; C-008
- **Would settle it:** A calculation or measurement that distinguishes pairing states by this phase.
- **Summary:** The cited anticorrelations concern nanoscale disorder in cuprates, not a periodic modulation, and do not test the pair wavefunction here.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
