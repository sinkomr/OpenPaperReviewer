# Phase 3: Group D, Magnetic structure and simulation

### D-01: As(1) line implies 2D incommensurate order

**Claim (verbatim).** "The NQR spectra at the As(1) site imply an internal field with an incommensurate distribution, indicating a two-dimensional incommensurate modulation of the magnetic structure superimposed on a Q = 0 A-type AFM component" (Abstract)

**Internal evidence.** The As(1) line is a single broadened peak. Fig. 4 shows that a commensurate or one-dimensional distribution gives a two-peaked shape at broadening w = 0.03 MHz, and cos·cos a single peak. The comparison uses one chosen w; the narrow-w curves of no model resemble the data.

**Literature.** Neutron scattering finds only dynamic (π,π) correlations and bounds static order at that wave vector at 0.31 µB [C-006]; it does not test small-q modulation.

**Alternatives.** Any distribution of static fields centred near zero gives this shape: random canting or short-range in-plane components from disorder or domains, or a long-period commensurate modulation. None is tested.

**Standard practice.** A single broadened line cannot fix a propagation vector (P-17); the paper itself says q has little effect on the spectrum. (P-6, P-17)

**Strongest reading.** As(1) nuclei see a spread of static fields weighted toward zero, mainly in plane, which a 2D incommensurate in-plane modulation can reproduce.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 4(a-d), S3(f)
- **Would settle it:** Neutron or resonant x-ray diffraction for satellites around Q = 0, or a quantitative lineshape comparison against random-field and short-range models with fitted widths.
- **Summary:** The line shape is consistent with a 2D modulation but does not single it out.

### D-02: 1D modulation rejected

**Check.** The arcsine distribution of one cosine weights the extremes; broadened enough to remove the dip it would be flat-topped, while the data are peaked (Fig. S3(b)). This rejects a single-harmonic field, not other one-dimensional structures.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a), 4(b), S3(b)
- **Summary:** At the measured width a single-harmonic distribution would show a flat or double-horned top.

### D-03: Proposed magnetic structure

**Claim (verbatim).** "the most plausible magnetic structure is a combination of a Q = 0 A-type AFM structure with magnetic moment along the c axis [15] and an in-plane two-dimentional incommensurate modulation" (p.3; title)

**Internal evidence.** The paper words this as plausible. SM III rejects three alternatives. Fig. S3(f) (q near π) matches the As(1) NQR line better than the chosen model (Fig. 4(d)) and is rejected on H||ab NMR alone, where baselines are noisy.

**Literature.** A q = 0 c-axis A-type order was proposed from the early sample [C-002] and fits symmetry analysis [C-014].

**Alternatives.** Random or short-range in-plane components; other q = 0 mixtures with disorder. The title states the modulation as revealed, which is stronger than 'plausible candidate' on p.3.

**Standard practice.** Moment sizes, coordinates and code are not given (P-2). (P-6, P-17)

**Strongest reading.** A c-axis staggered component consistent with As(2), plus an unresolved distribution of in-plane field at As(1).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S3, S4; C-002; C-014
- **Would settle it:** Diffraction, or single-crystal NQR/NMR field-rotation data fitted jointly with stated moments.
- **Summary:** The c-axis A-type part is supported; the in-plane modulation is one candidate.

### D-04: Stated simulation parameters

**Claim (verbatim).** "we calculated with the propagation vectors q1 = [0.07π, 0, 0], q2 = [0, 0.07π, 0] and with an in-plane component half the size of the c-axis moment" (p.3, Figs. 4(d,e))

**Internal evidence.** Dipole sum over P4/nmm positions, with the c moment set by 26 mT at As(2) (0.20 µB). In-plane half of that gives at most 5.1 mT at As(1) and lines within ±37 kHz. Fig. 4(d) is labelled about 13 mT and its narrow-broadening curve spans about ±107 kHz. The label needs an in-plane amplitude about 1.27 times the c moment; the plotted span needs about 1.45 times (15 mT). The S3(f) label (17 mT against 6.7 mT) differs by the same factor. As(2) labels are reproduced with the stated ratio. See 05_methods Topic 4.

**Literature.** Coordinates from the structure report of the compound [C-015] are an input only.

**Alternatives.** A different definition of the in-plane amplitude, an added hyperfine term or another q convention could account for it; the paper states none. Equal half-size components along both a and b, staggered or not between Ce layers, reach at most 8.7 mT. A larger in-plane component also adds up to 16-18 mT of in-plane field at As(2).

**Standard practice.** State moments, coupling and code. (P-2, P-18)

**Strongest reading.** An in-plane component of about 0.25-0.29 µB, larger than the 0.20 µB c-axis moment, reproduces the As(1) width; the stated half-size does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(d), 4(e), S3(f); C-015
- **Would settle it:** The authors' moment values and simulation code.
- **Summary:** With these values the As(1) field peaks near 5 mT, not the plotted 13 mT.

### D-05: Model reproduces NMR

**Claim (verbatim).** "This magnetic structure consistently reproduces the NMR spectra in Figs. 3(a)-(c)" (p.3, Figs. S4(a-c))

**Internal evidence.** S4(a): predicted As(2) peaks near 8.675 and 9.04 MHz stand where the data show shoulders without peaks, and the background is not modelled. S4(b): predicted peak 9.517 against observed 9.491 MHz, with a different shape. S4(c): a broad curve through a noisy spectrum with arbitrary width.

**Literature.** None needed.

**Alternatives.** Broad data would agree with many distributions.

**Standard practice.** Residuals or a fit measure; stated background. (P-11, P-18)

**Strongest reading.** Widths and signs are compatible with the model, which is enough for the structure as p.3 words it, "a plausible candidate"; SM IV concedes the smaller shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S4(a-c), 3(a-c)
- **Would settle it:** A joint fit with stated broadening and background, with residuals.
- **Summary:** Agreement is qualitative: the shift is half of that observed and the predicted As(2) peaks are not resolved.

### D-06: NQR simulations against data

**Claim (verbatim).** "Figures 4(d) and 4(e) show the NQR-spectrum simulations based on the dipole magnetic field in this magnetic structure" (p.3, Figs. 4(d,e))

**Internal evidence.** Fig. 4(e): the simulation is near zero at 10.75 MHz while the 0.09 K data hold about 0.45 of the peak height, plus wide tails. The text does not discuss this. Fig. 4(d) reproduces the width roughly.

**Literature.** None needed.

**Alternatives.** A remaining paramagnetic fraction, a broad second phase, or noise floor; a paramagnetic fraction at 0.09 K would matter for B-11 and the structure.

**Standard practice.** Explain or model the residual. (P-11, P-18)

**Strongest reading.** The simulations reproduce peak positions at As(2) and approximate the As(1) width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e)
- **Would settle it:** Spectrum with baseline estimate and a fit including a central component.
- **Summary:** The As(1) shape is approximated; the As(2) curve misses the large central intensity.

### D-07: Small q not determined

**Check.** For a slowly varying envelope each site samples cos·cos uniformly in phase, so the histogram is independent of q. The same fact means the data cannot distinguish an incommensurate from a long-period commensurate modulation (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.3
- **Summary:** For long wavelength the field histogram depends on the envelope, not on q.

### D-08: What [26, 27] report

**Claim (verbatim).** "incommensurate modulations near q ∼ [π, π, 0], as reported by ARPES and neutron scattering measurement [26, 27]" (p.3)

**Internal evidence.** Cited as reported modulations.

**Literature.** Chen et al. (neutrons) report dynamic (π,π) antiferromagnetic correlations [C-006]; Chen et al. (ARPES) a nesting vector aligned with magnetic excitations [C-007]. Neither reports incommensurate static order.

**Alternatives.** Not applicable.

**Standard practice.** Cite as fluctuations near (π,π). (P-9)

**Strongest reading.** Both point to correlations near (π,π).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** Wording correction.
- **Summary:** The sources report dynamic (π,π) fluctuations and a Fermi-surface nesting vector, not an incommensurate modulation.

### D-09: q near π rejected

**Claim (verbatim).** "cannot reproduce observed NMR spectrum because the internal field at the As(1) site has a larger c-axis component in such a q-vector" (p.3, Figs. S3(e-h))

**Internal evidence.** With q = 0.93 the recalculated As(1) field is 6.7 mT along c against 0.9 mT in plane, opposite to C-05. The rejection covers in-plane moments at this q with dipole coupling only.

**Literature.** None.

**Alternatives.** Transferred hyperfine coupling could change the direction.

**Standard practice.** One alternative tested on one dataset. (P-6)

**Strongest reading.** As written, within the dipole model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3(h); paper: Fig. 3(c)
- **Summary:** Recalculation confirms a mainly c-axis As(1) field for q near π with in-plane moments.

### D-10: UPt2Si2 precedent

**Check.** Kon et al. report Q = 0 order with a transverse modulation at the charge-density-wave vector (about 0.42, 0, 0) [C-010]. There the modulation shows as diffraction satellites, the evidence lacking here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-010
- **Summary:** The cited neutron study reports exactly this.

### D-11: Modulation tied to phase I

**Claim (verbatim).** "The incommensurate modulation in CeRh2 As2 is related to the order parameter in the phase I and might originate from the locally noncentrosymmetric crystal structure" (p.3)

**Internal evidence.** NQR shows no line-shape change between TN and T0.

**Literature.** The UPt2Si2 analogy concerns a charge-density wave seen by x rays [C-010]; none is reported for CeRh2As2 in the paper.

**Alternatives.** The modulation, if present, may be independent of phase I.

**Standard practice.** A periodicity measured in phase I would be needed. (P-6)

**Strongest reading.** A speculation worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: p.3
- **Would settle it:** X-ray or neutron search for a phase-I wave vector.
- **Summary:** No measurement links a modulation to phase I; As(1) shows no broadening there.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
