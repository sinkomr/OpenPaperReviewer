# Group B: Seebeck coefficient

### B-01: Seebeck sign and temperature trend

**Check.** Vector data: S from -10 uV/K at 300 K to about -0.9 near 120 K and -51 near 29 K, negative throughout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** S is negative at all measured temperatures; its magnitude passes through a minimum near 120 K.

### B-02: rapid increase below TF

**Claim (verbatim).** "The Seebeck coefficient and Nernst signal increase rapidly below TF ∼ 70 K" (Abstract; p.3; summary)

**Internal evidence.** S_xx magnitude: 0.9 uV/K near 120 K, 8 at 80 K, 17 at 71 K, 36 at 55 K. S_yx at 9 T: 0.01 uV/K at 77 K, 0.21 at 68 K, 1.35 at 49 K. The dS/dT maximum in the inset is broad (about 1.1–1.3 uV/K^2 from 50 to 75 K).

**Literature.** Not needed for the observation.

**Alternatives.** None affects the observation.

**Standard practice.** The onset temperature is read by eye; no criterion or uncertainty (P-3).

**Strongest reading.** Steep growth of both signals below roughly 70 K, with the Seebeck rise starting near 100 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) and inset, Fig. 3(b)
- **Summary:** Both signals rise steeply below about 70–80 K; the Seebeck magnitude has already grown about ninefold by 80 K.

### B-03: coincidence with magnetic correlations and resonance

**Check.** Ref. 29 reports an incoherence-to-coherence crossover coinciding with short-range antiferromagnetic order around 72 K [C-003]; Ref. 28 places short-range order at TN about 80 K [C-002]. These are other groups' specimens.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-002; C-003
- **Summary:** Ref. 29 reports resonance coherence and short-range order near 72 K; Ref. 28 reports short-range order at about 80 K.

### B-04: location of the extrema

**Claim (verbatim).** "Both the Seebeck and Nernst responses reach extrema at a lower temperature Tp ∼ 20–25 K" (Abstract; summary)

**Internal evidence.** Vector data: S_xx minimum -51.3 uV/K at 29 K (0 T), -51.0 at 30 K (9 T), within 1% from 26 to 32 K; S_yx maximum 4.37 uV/K at 17 K, within 1% from 15 to 20 K. The dS/dT inset draws Tp at 30 K. Marked non-headline: the abstract's conclusion needs broad low-temperature extrema, not this exact window.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-13, P-15: departs.

**Strongest reading.** Broad extrema, near 29 K for Seebeck and 17 K for Nernst.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), Fig. 3(b)
- **Would settle it:** Quote the two extremum temperatures separately with uncertainties.
- **Summary:** The plotted Seebeck minimum is near 29 K and the Nernst maximum near 17 K; both are broad and neither lies at 20–25 K.

### B-05: bare-band thermopower cannot account

**Claim (verbatim).** "only a few µV K−1 around 20–30 K, whereas the measured |Sxx| is strongly enhanced. This indicates that the bare-band reference alone cannot account for the low-temperature thermopower." (p.3-4, Fig. 2(a))

**Internal evidence.** Direct evaluation of Eqs. (2)-(3) with m0 and the Fig. 1(e) densities gives -3.9 (20 K, r = 0) or -2.6 (r = -1/2) uV/K against about -50 measured.

**Literature.** Standard single-band Boltzmann estimate.

**Alternatives.** Multiband cancellation makes a single-band number only a reference, as the paper says.

**Standard practice.** P-18, P-21.

**Strongest reading.** The claim as written, within a single parabolic band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** With either scattering exponent the bare-mass estimate is 3–4 uV/K against about 50 measured.

### B-06: S_N0 calculated with r = 0

**Claim (verbatim).** "We take the scattering parameter r = 0 in the constant relaxation time approximation" (p.3, Eq. (2))

**Internal evidence.** In the degenerate limit S = (pi^2/3)(kB/e)(r + 3/2)/eta. At 2 K, eta = 551: r = 0 gives 0.77 uV/K and r = -1/2 gives 0.51; the plotted point is 0.51. At 100 K: 4.66 and 3.11 against 3.09 plotted. The m* = 60 value of -170 uV/K at 20 K does match r = 0 (-175).

**Literature.** Textbook Boltzmann result.

**Alternatives.** Using another density would not give a temperature-independent factor of 1.5 across degenerate points from 2 to 100 K.

**Standard practice.** P-14, P-21: departs.

**Strongest reading.** S_N0 is a few uV/K under either exponent, so B-05 is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2), Fig. 2(a)
- **Would settle it:** Recompute Fig. 2(a) with r = 0 or state the exponent used.
- **Summary:** The plotted S_N0 is exactly two thirds of the r = 0 result at all temperatures checked, which is what r = -1/2 gives.

### B-07: renormalized-mass diffusion estimate

**Check.** Recomputed with n = 3.7e20 cm^-3: eta = 1.26, S = -175 uV/K. The paper presents it as a limiting estimate only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2)-(3)
- **Summary:** Direct evaluation gives -175 uV/K at 20 K for m* = 60 and r = 0.

### B-08: phonon-drag window

**Check.** 185/10 and 185/5 give 18.5 and 37 K. The window contains the measured minimum, which is near 29 K rather than 25 K (B-04). q/2kF values recompute to 0.33, 0.43, 0.20 and 0.047.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,b)
- **Summary:** Theta_D/10 to Theta_D/5 is 18.5–37 K and contains the 29 K minimum.

### B-09: phonon drag may contribute

**Claim (verbatim).** "where phonon drag and correlated quasiparticles may both contribute." (Abstract; p.4; summary)

**Internal evidence.** Kinematics (B-08) and a Debye window are shown; the paper states that l_ph/(mu T) cannot be identified quantitatively with S_ph and that the magnitude cannot be determined.

**Literature.** Herring-type drag at Theta_D/10 to /5 is a common rule of thumb.

**Alternatives.** Diffusion thermopower of a renormalized band alone could produce a minimum; the claim does not exclude it.

**Standard practice.** Separating drag would need thickness or disorder variation (P-6).

**Strongest reading.** Both contributions remain possible.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.4-5
- **Summary:** Stated as a possibility, with the paper itself saying the split cannot be determined.

### B-10: weak field response as a sign of phonon drag

**Claim (verbatim).** "respond only weakly to magnetic fields up to 9 T, likely suggesting sizable phonon-drag contributions." (Introduction, p.1)

**Internal evidence.** S_xx at 0 and 9 T overlap above about 10 K. The paper later says the weak response is compatible with drag and does not by itself exclude quasiparticle terms. Nernst data exist at 9 T in Fig. 3(a) and are linear in B.

**Literature.** Ref. 26 reports field suppression of Kondo scattering when the Zeeman energy exceeds TK [C-001].

**Alternatives.** Correlated quasiparticles with a scale of 1 meV or more would also respond weakly.

**Standard practice.** P-7.

**Strongest reading.** The weak field response is compatible with, but not evidence for, phonon drag.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), p.5; C-001
- **Would settle it:** Compare crystals of different thickness or disorder, or apply fields large compared with kB TK.
- **Summary:** A weak 9 T response does not distinguish phonon drag from correlated quasiparticles; the paper says so later.

### B-11: 9 T too small to perturb the state

**Claim (verbatim).** "Thus, 9 T may be insufficient to substantially perturb the correlated electronic state associated with hybridization." (p.5)

**Internal evidence.** 2 x 57.9 ueV/T x 9 T = 1.04 meV; kB x 15 K = 1.29 meV.

**Literature.** Ref. 26 ties field destruction of the heavy state to the Zeeman energy exceeding TK [C-001].

**Alternatives.** The relevant scale may be TK or the coherence scale rather than the gap.

**Standard practice.** P-7.

**Strongest reading.** 9 T is small compared with the gap; whether it is small compared with the Kondo scale is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5; C-001
- **Would settle it:** Compare the Zeeman energy with kB TK and measure at higher field.
- **Summary:** The Zeeman energy is small against the 10–15 meV gap but comparable to kB TK = 1.3 meV from the paper's own fit.

### B-12: weak field response in other Kondo systems

**Claim (verbatim).** "Weak magnetothermopower at comparable laboratory fields has also been reported in other Kondo systems." (p.5)

**Internal evidence.** This is the paper's use of outside sources.

**Literature.** Ref. 54, Fig. 1: the 0 and 9 T thermopower curves of CeRu4Sn6 nearly coincide from a few kelvin to 400 K; below about 6 K, 9 T changes S(T), and the authors stress that sensitivity [C-006]. Ref. 55 reports no obvious field dependence of nu(T), not of S, up to 7 T [C-007].

**Alternatives.** Not applicable.

**Standard practice.** P-15.

**Strongest reading.** One Kondo system, CeRu4Sn6, shows a weak 9 T effect on S except at the lowest temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-007
- **Would settle it:** Say "above a few kelvin" for Ref. 54 and replace Ref. 55 with a Seebeck field study.
- **Summary:** Ref. 54 shows little 9 T effect above a few kelvin but marked change below; Ref. 55's 7 T statement is about the Nernst coefficient, not Seebeck.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
