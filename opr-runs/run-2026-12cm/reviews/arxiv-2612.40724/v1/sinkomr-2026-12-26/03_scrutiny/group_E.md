# Phase 3: Group E, 377 cm-1 mode and magnetoelastic coupling

### E-01: 377 cm-1 energy and suppression

**Check.** Digitized 15 K curves put the maximum near 380 cm⁻¹ wherever it is seen, and its integral in a(b*c)a is consistent with zero against 149 in c(aa)c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Both statements are visible in the spectra.

### E-02: Resonance toward long wavelengths

**Check.** Digitized peak heights fall from 561 to 532 to 514 nm and are at noise level at 476 and 457 nm; at 488-501 nm only a trace remains.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S3
- **Summary:** Fig. S3 shows the resonance and disappearance.

### E-03: SM statement of a factor of two

**Claim (verbatim).** "The intensities of the peaks at 230 and 377 cm−1 vary by at most a factor of two between blue (457 nm) and yellow (561 nm) excitation." (SM, p. 9 and Fig. S3 caption)

**Internal evidence.** Fig. S3 shows a strong 377 cm⁻¹ peak at 561 nm and none at 457 nm (height ratio of 561 to 488 nm already above 10). The 230 cm⁻¹ peak varies by about 1.7. The main text says the 377 cm⁻¹ weight has vanished below 488 nm.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Text and figure agree (P-8). (P-8)

**Strongest reading.** The statement holds for the 230 cm⁻¹ peak and also for the 278 cm⁻¹ line (about 1.6 in area and 2 in height by this review's reading of Fig. S3), so "377" may be a slip for "278". The Fig. S3 caption words it as "change intensity to within a factor of two".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3; main text p. 4
- **Would settle it:** Correcting the SM text and caption.
- **Summary:** Fig. S3 and the main text show the 377 cm-1 peak disappearing, far more than a factor of two.

### E-04: Small polarization variation

**Claim (verbatim).** "The variation with polarization of the intensities of the three main peaks is small." (Fig. 3 caption, p. 3)

**Internal evidence.** The panels have different vertical scales. At 15 K the 377 cm⁻¹ integrated weight is 149, 128, 42 and 29 counts mW⁻¹ s⁻¹ cm⁻¹ in c(aa)c, c(rr)c, c(rl)c and c(ab*)c, a factor of five; the two-magnon band varies by about 1.4.

**Literature.** Not needed.

**Alternatives.** The caption may mean variation relative to the background. It does not say which three peaks are "the three main peaks"; this review takes the set to include the 377 cm⁻¹ peak, which Fig. 2 marks together with 278 and 525 cm⁻¹. For that reason the confidence is Medium.

**Standard practice.** Use common scales or state the ratios. (P-8)

**Strongest reading.** Peak positions do not move and the two-magnon weight varies modestly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)-(d)
- **Would settle it:** Deleting the sentence or restricting it to the two-magnon band.
- **Summary:** The 377 cm-1 weight varies by a factor of five among the four basal-plane polarizations.

### E-05: Phonon-assisted magnon from anisotropy modulation

**Claim (verbatim).** "The peak at 377 cm−1 which unexpectedly pops up below TN is attributed to a phonon-assisted one-magnon Raman process enabled by the modulation of the local magnetic anisotropy tensor through lattice displacements." (Conclusion, p. 5; Abstract)

**Internal evidence.** Energy is allowed: phonons reach about 17 meV and magnons about 35 meV, so 46.7 meV sits near the top of the two-excitation range, but many zone-boundary phonon-plus-magnon combinations reach this range. Order of magnitude (this review): zero-point motion of Mn at 17 meV is about 0.05 Å; with the anisotropy D = 0.048 meV changing as d⁻⁵ over d = 2.9 Å, the static change of D is about 5×0.048×0.05/2.9 ≈ 0.004 meV; with the spin factors of the SM's linear Hamiltonian, 2S√(S/2) ≈ 5.6, the matrix element is about 0.02 meV, under a hundredth of J1. The measured weight is about half the two-magnon weight (135 against 290, Fig. S6). The static estimate does not bound a resonant Raman vertex, but nothing in the paper shows the anisotropy channel is large enough; the amplitude is a free fit parameter.

**Literature.** Spin-phonon coupling in MnTe has been reported through phonon shifts [C-001]; that does not identify this mechanism.

**Alternatives.** Anisotropic or Dzyaloshinskii-type exchange modulation; a phonon plus two magnons; a multiphonon or defect process resonant below 2.3 eV; an electronic excitation coupled to the in-gap states [C-006]. None is tested.

**Authors' best reply.** The claim says "is attributed", the paper states the width mismatch and calls for further work (Results, p. 4; SM p. 18), and the polarization weights agree (E-06). The severity stays Major: the abstract states the activation as fact ("activates an additional excitation"), and the conclusion goes on to say the calculations demonstrate the coupling.

**Standard practice.** A mechanism is established by an independent prediction that could fail: line shape, temperature dependence, field or strain response, or a computed coupling. (P-4, P-14, P-3)

**Strongest reading.** A weak mode at 377 cm⁻¹, resonant with red light and absent at 330 K, has an energy and polarization behaviour compatible with a phonon-plus-magnon process.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, SM pp. 17-18
- **Would settle it:** Computed spin-orbit derivatives giving the absolute coupling, or a temperature or field dependence that separates the candidates.
- **Summary:** Compatible with the data but not shown: alternatives are untested, the line is 4.6 times narrower than the model and the coupling is not computed.

### E-06: Model symmetry weights

**Claim (verbatim).** "captures the predominant A1g character, comparable spectral weights in c(aa)c̄ and c(rr)c̄ polarizations, and the strong suppression in crossed a(b∗ c)ā polarization (Fig. 4)." (Magneto-elastic coupling, p. 5)

**Internal evidence.** Model XX:RR:XY:RL = 1:0.864:0.136:0.272. This review's 15 K integrals of Fig. 3 give 1:0.86:0.19:0.28, close agreement; a(b*c)a is consistent with zero. The vertex tensors ρ and form factors are set by hand with no stated source, so this is a consistency check rather than a prediction.

**Literature.** Not needed.

**Alternatives.** Any A1g-dominated excitation would give the same ratios.

**Standard practice.** State how the phenomenological tensors were chosen. (P-14)

**Strongest reading.** As written: the model output agrees with these three features of the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, SM p. 18
- **Summary:** Model weights match the measured polarization ratios, with hand-set vertex parameters.

### E-07: Calculations demonstrate magneto-elastic coupling

**Claim (verbatim).** "Calculations incorporating the three-dimensional phonon and magnon dispersions reproduce the characteristic energy scale of this excitation and thus demonstrate magneto-elastic coupling in MnTe." (Conclusion, p. 5)

**Internal evidence.** The model maximum is at 47.1 meV against 46.7 meV, but its width is 13.8 meV against about 3 meV (stated by the paper), and it predicts intensity at 325-350 cm⁻¹ where the data are near zero (Fig. 4a, b). A weighted joint density of states reproducing an energy scale cannot by itself demonstrate the coupling that sets its amplitude, which is fitted.

**Literature.** Independent evidence for spin-phonon coupling in MnTe exists [C-001], which this paper does not cite for that purpose.

**Alternatives.** As for E-05.

**Authors' best reply.** Energy and polarization weights agree (E-06), and spin-phonon coupling in MnTe is known independently [C-001]. Neither shows that this peak comes from the modelled coupling, and the width limitation stated in the Results and SM is not carried into the word "demonstrate".

**Standard practice.** 'Demonstrate' needs a test the alternative explanations fail (P-14). (P-7, P-14)

**Strongest reading.** The calculation is consistent with magneto-elastic activation of the mode.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4, SM p. 18
- **Would settle it:** A line shape or coupling strength computed with final-state interaction and fixed parameters that matches the data.
- **Summary:** Agreement in energy scale shows consistency, not a demonstration; the model line is 4.6 times too broad.

### E-08: Second-order anisotropy tensor

**Claim (verbatim).** "For an orbitally nondegenerate electronic ground state, second-order perturbation theory in the spin–orbit interaction gives the local anisotropy tensor" (SM, p. 16)

**Internal evidence.** The formula is the textbook one for a general orbital singlet. For high-spin Mn2+ (3d5, ⁶S) every d orbital is singly occupied, so the orbital momentum operator has no matrix element within spin-5/2 states and the printed tensor vanishes (this review's derivation). The main text says the anisotropy arises from higher-order spin-orbit coupling. The numerical vertex uses a geometric approximation and does not use the formula.

**Literature.** Not checked against a source.

**Alternatives.** Ligand (Te) spin-orbit coupling or covalency gives nonzero terms outside the free-ion picture.

**Standard practice.** State the order of the process used. (P-8)

**Strongest reading.** Anisotropy depends on the local environment and can be modulated by phonons.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 16; main text p. 4
- **Would settle it:** Replacing the formula by the higher-order or ligand mechanism intended.
- **Summary:** The second-order single-ion formula vanishes for the 3d5 S state the paper describes.

### E-09: Linear coupling from anisotropy, not isotropic exchange

**Check.** The expansion in the SM is correct: the linear term of Si·Sj vanishes for transverse fluctuations in a collinear state, and off-diagonal anisotropy gives a linear term. Other spin-orbit terms can too.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SM p. 16
- **Summary:** The derivation is correct.

### E-10: Insensitivity to altermagnetic splitting

**Claim (verbatim).** "The resulting spectra are nearly indistinguishable from those obtained with the full magnetic Hamiltonian, demonstrating that the calculated phonon–magnon response is largely insensitive to the altermagnetic splitting." (SM, p. 18)

**Internal evidence.** The J10 = J11 spectra are not shown. The result is expected, as a 2 meV splitting is small against a 13.8 meV calculated width.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show the comparison or give the difference. (P-1)

**Strongest reading.** Plausible on the stated widths.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SM p. 18
- **Would settle it:** The two calculated spectra overlaid.
- **Summary:** The comparison spectra are not shown.

### E-11: Fingerprint of altermagnetism

**Claim (verbatim).** "the additional peak popping up below TN may be another fingerprint of the structural peculiarities at the heart of the altermagnetism of MnTe." (Results, p. 4)

**Internal evidence.** The paper's own SM finds the calculated phonon-magnon response largely insensitive to the altermagnetic splitting, and the proposed coupling needs only a collinear antiferromagnet with off-diagonal anisotropy.

**Literature.** Not needed.

**Alternatives.** The same mechanism in a conventional antiferromagnet.

**Standard practice.** Show a feature that differs between altermagnetic and conventional order. (P-7)

**Strongest reading.** The mode may involve the local Mn coordination.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM p. 18
- **Would settle it:** A calculation or measurement that differs with and without the altermagnetic sublattice symmetry.
- **Summary:** Hedged, and the paper's own model shows no sensitivity to altermagnetism.

### E-12: Platform for ultrafast magnetic control

**Claim (verbatim).** "the anisotropy modulation mechanism discussed here offers a qualitatively different route towards ultrafast magnetic control, making MnTe a promising platform for future time-domain studies." (Conclusion, p. 5)

**Internal evidence.** No coupling strength is computed or measured, and the mechanism itself is not established (E-05).

**Literature.** Not checked.

**Alternatives.** Not applicable.

**Standard practice.** An estimate of the achievable torque or field. (P-7)

**Strongest reading.** Time-domain studies could test the mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: conclusion
- **Would settle it:** A computed coupling or a pump-probe measurement.
- **Summary:** No coupling strength supports the prospect.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other claims depend on: E-05
- Registry changes made in this phase: none
