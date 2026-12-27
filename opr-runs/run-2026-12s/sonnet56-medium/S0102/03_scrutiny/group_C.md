# Group C: Zero-field muSR, Ba3GdRu2O9

### C-01: Asymmetry reduction in Gd

**Check.** A1+A2 falls from 16.9 % at 50 K to 5.0 % at 5 K (read from Fig. 3c, about 0.2 %), a remainder of 0.30, close to the 1/3 expected when a powder is statically ordered throughout [C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-009
- **Summary:** Large loss consistent with static order.

### C-02: Rate peak in Gd

**Check.** λ peaks at about 2.1 per µs at 15 K, the point nearest 14.5 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Clear peak at the transition.

### C-03: Which component dominates in cold Gd

**Claim (verbatim).** "The slowly relaxing component increases above this temperature, while the fast relaxing component dominates at low temperatures." (Sec. III, Fig. 3c)

**Internal evidence.** For Gd, A1 is the exponential with λ about 0.7 to 2 per µs and A2 the Gaussian with σ about 0.11 to 0.26 per µs (Eq. 3, Fig. 3c,d), so A2 is the slow component. At 5 K A1 is 1.4 % and A2 3.6 %.

**Literature.** Not needed.

**Alternatives.** The labels may be exchanged; the legend colours of Fig. 3a and 3c are also swapped.

**Standard practice.** Text and figure must agree (P-17).

**Strongest reading.** At low temperature the slow Gaussian component is the larger one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3), Fig. 3c,d
- **Would settle it:** Correct the sentence or the labels.
- **Summary:** Fig. 3c shows the slow Gaussian component dominating.

### C-04: Gaussian as narrow static field distribution

**Claim (verbatim).** "with Gaussian relaxation consistent with a narrow static field distribution" (Abstract; Sec. III, Eq. (3))

**Internal evidence.** σ is 0.135 per µs at 5 K (Fig. 3d). With γµ = 0.0852 rad/µs per G this is a field width of 1.6 G. The paper calculates static fields of 3248 and 5095 G at the Gd sites, about 2000 to 3000 times larger. σ also falls on cooling below 15 K (0.26 to 0.135 per µs), the opposite of a static order parameter. What remains at 5 K is about the 1/3 tail (C-01); the signal from the static moments has already left the time window.

**Literature.** In a statically ordered powder the muons that see the ordered field precess or depolarize rapidly and a 1/3 tail remains; the tail relaxes through dynamics [C-009]. A static Gaussian distribution gives the Kubo-Toyabe form, not a pure Gaussian decay to background.

**Possible reply.** The width could be meant as a spread about a large mean field. Such a signal would oscillate at the mean frequency, and Eq. (3) has no oscillating term: at this source it is lost from the fit, so the fitted Gaussian cannot describe it. A narrow spread about kG fields is therefore not excluded, but it is not measured.

**Alternatives.** The weak Gaussian decay of the remaining signal can be nuclear or slow electronic relaxation of the tail, or muons stopping outside the ordered sample.

**Standard practice.** The magnitude of a relaxation width is compared with γ times the expected field (P-25).

**Strongest reading.** Gd loses asymmetry as expected for static order; the Gaussian term says nothing about the width of the ordered-state field distribution.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: Sec. III, Gd dipolar fields; C-009
- **Would settle it:** Continuous-source ZF spectra resolving the Gd precession frequencies and their damping.
- **Summary:** Read as the static field distribution, the 1.6 G width is incompatible with the asymmetry loss and the calculated kG fields.

### C-05: Homogeneous AFM ground state in Gd

**Claim (verbatim).** "Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K" (Abstract; Sec. III; Sec. IV)

**Internal evidence.** The asymmetry loss shows static magnetism through essentially the whole probed volume (C-01). The argument for homogeneity is the Gaussian shape (C-04, which fails) and the A1/A2 ratio (C-06, which fails). The Ho compound retains an even smaller fraction, so volume fraction does not separate the two. Gd was measured only in ZF, on a different spectrometer (HIFI) with 11 % background.

**Literature.** Susceptibility and heat capacity give an antiferromagnetic-type anomaly at 14.8 K [C-004]; no magnetic structure is cited.

**Alternatives.** Incommensurate order, several phases or short correlation length would all give the same loss of asymmetry at a pulsed source; none is excluded.

**Standard practice.** Homogeneity is shown by resolved, sharp precession frequencies or by neutron diffraction (P-12).

**Strongest reading.** Gd orders near 14.5 K with static fields in essentially the whole probed volume.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; C-004
- **Would settle it:** Resolved ZF precession or neutron diffraction on an isotope-enriched Gd sample.
- **Summary:** Static order is shown; homogeneity is not tested.

### C-06: 1:2 amplitude ratio confirms homogeneity

**Claim (verbatim).** "This perfect match with the 1:2 geometric expectation confirms that the Gd compound behaves exactly as expected for a simple, homogeneous, and static magnetic ground state." (Sec. III, Fig. 4)

**Internal evidence.** The paper's own calculation places both Gd sites on 24l, so multiplicity gives 1:1, not 1:2. A1 and A2 multiply different line shapes (exponential and Gaussian, Eq. 3), not two sites. The ratio is 2.1 at 50 K and 1.4 at 15 K and reaches about 0.45 only where 70 % of the signal is gone. No derivation of 1:2 is given.

**Literature.** None.

**Possible reply.** A powder splits a static signal 2:1 into transverse and longitudinal parts. That does not give A1/A2 = 1:2 here: the transverse part is the signal already lost (C-01), and both fitted terms belong to what remains.

**Alternatives.** The low-temperature ratio reflects how a free fit divides the residual tail.

**Standard practice.** A geometric expectation is derived from site occupations (P-16).

**Strongest reading.** The fitted ratio is about 0.45 between 5 and 10 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, Gd sites both 24l; paper: Eq. (3), Fig. 4
- **Would settle it:** State the origin of 1:2, or withdraw the argument.
- **Summary:** The paper's own two 24l sites imply 1:1.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05
- Registry changes made in this phase: none
