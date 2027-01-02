# Group C: AC susceptibility and glass dynamics

### C-01: Two susceptibility peaks

**Check.** chi' in Fig. 3a has two large peaks near 11 and 18 K; labelling them freezing and ordering temperatures is interpretation judged under C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two peaks are plainly visible.

### C-02: Minor features as artefacts

**Claim (verbatim).** "these features are not observed in DC magnetization. Therefore, they are unlikely to correspond to intrinsic magnetic phase transitions and are most likely related to background or instrumental effects" (p. 7, Fig. 3a)

**Internal evidence.** Fig. 3a has a small peak near 13.5 K (the text says 15 K) and a large shoulder near 37 K, with chi'' frequency dependent from about 27 to 50 K and a step at 25 K. The only argument is that DC M(T) does not show them.

**Literature.** None needed.

**Alternatives.** A secondary phase (other Mn-Sb-Te stackings or Mn-rich regions) or stacking-dependent ordering. A blank or empty-holder run, which would show an instrumental origin, is not reported.

**Standard practice.** P-3: a DC curve with broad features at 0.5 kOe or more can hide weak transitions that a 5 Oe AC field shows.

**Strongest reading.** The step at 25 K looks instrumental; the other features are unexplained. The paper only calls an instrumental origin "most likely" (p. 7) and rests no abstract or conclusion statement on it; the two-phase alternative for the main peaks is weighed under C-05. A caveat is what is needed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Empty-holder AC run and AC on a second crystal, with phase analysis.
- **Summary:** Features are dismissed without a test; they bear on phase purity.

### C-03: Tf shifts with frequency

**Check.** Fig. 3c,d show Tf moving from 10.70 K to 11.11 K between 250 Hz and 10 kHz; the inset shows the same trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A small upward shift of the lower peak is shown.

### C-04: No shift at Tc

**Check.** The inset of Fig. 3a shows no resolvable shift of the 18 K peak. The paper words the implication as 'possible'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No visible shift at 18 K.

### C-05: Reentrant spin glass

**Claim (verbatim).** "This transition reflects a crossover from an ordered ferromagnetic to a frozen spin-glass-like state [51]." (p. 7; title)

**Internal evidence.** Evidence: a frequency-dependent peak at 11 K below a frequency-independent one at 18 K. The paper also states there is no long-range order (abstract, p. 9), and its phase diagram labels 11-18 K short-range correlations, not a ferromagnet. Fig. 5 and p. 7 therefore disagree on whether an ordered FM state precedes freezing.

**Literature.** The reentrant scenario as reviewed has freezing below a ferromagnetic transition [C-004]. The same review notes it has been argued not to be a true spin-glass state.

**Alternatives.** Two magnetic phases or regions (one freezing at 11 K, one ordering at 18 K); domain-wall pinning in a ferro- or ferrimagnet, which also gives frequency-dependent AC peaks. Neither is excluded.

**Standard practice.** P-9: DC-field dependence of chi_ac, relaxation or memory experiments and a test for long-range order would be expected.

**Strongest reading.** Glass-like slow dynamics set in near 11 K, below a second anomaly at 18 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7, p. 10, Fig. 3a; C-004
- **Would settle it:** Zero-field neutron diffraction, plus aging and memory measurements.
- **Summary:** Reentrance from a ferromagnetic state is not demonstrated.

### C-06: Mydosh parameter

**Claim (verbatim).** "The obtained 𝛿𝑇𝑓 of 0.02 lies within the range of 0.0045 ≤ 𝛿𝑇𝑓 ≤ 0.08 for canonical spin glass systems [56]." (p. 8)

**Internal evidence.** (Reviewer calculation.) (11.11 - 10.70)/(10.70 x log10(40)) = 0.024, consistent with the quoted 0.02. The printed formula is typeset ambiguously.

**Literature.** The quoted canonical range rests on a book [56] not opened [C-012]; it is unverified. Anand et al. quote about 0.005 for the canonical glass CuMn [C-003].

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** The shift per decade is about 0.02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 3; C-003
- **Summary:** Value reproduces from the plotted Tf.

### C-07: Critical slowing-down fit

**Claim (verbatim).** "the fitting of which with the above Eq. 1 yields τ0 = 5.01(6)×10-8 s." (p. 8, Fig. 3b)

**Internal evidence.** The exponent z nu of Eq. 1 is never reported. (Reviewer calculation from Tf values read off Fig. 3d.) With T_SG = 10.62 K the fit gives z nu about 1.8 and tau0 about 1e-7 s. Moving T_SG from 10.50 to 10.68 K moves z nu from 2.8 to 1.1 and tau0 from 7e-9 to 7e-7 s. The quoted 5.01(6)e-8 s (1% error) does not carry this. The points also bend away from the line in Fig. 3b.

**Literature.** z nu is typically between 4 and 12 for spin glasses [C-003].

**Alternatives.** The data span under two decades in frequency and a 4% range in Tf, so a power law is barely constrained; a different dynamics (domain walls, clusters) is possible.

**Standard practice.** P-10: z nu, T_SG with its uncertainty and the fit procedure are needed.

**Strongest reading.** Tf depends on frequency; the critical parameters are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8, Fig. 3b,d; C-003
- **Would settle it:** Data from 0.1 Hz upward and a joint fit reporting z nu, T_SG, tau0 with covariances.
- **Summary:** z nu is unreported, about 2 from the plot, and tau0 is not constrained.

### C-08: Clusters from tau0

**Claim (verbatim).** "This value is much higher than 10-12 s, the typical value for a canonical spin glass system [49], suggesting the presence of strongly interacting clusters in Mn2Sb2Te5." (p. 8)

**Internal evidence.** The inference uses only tau0 from C-07.

**Literature.** Anand et al. use a large tau0 in the same way, with z nu = 10.9 and tau0 = 2e-10 s [C-003].

**Alternatives.** A badly constrained fit gives any tau0 over two orders of magnitude (C-07).

**Standard practice.** P-10.

**Strongest reading.** A slow attempt time would be consistent with clusters if the fit were established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: p. 8; C-003
- **Would settle it:** A constrained dynamic fit.
- **Summary:** Rests on an unconstrained tau0.

### C-09: Arrhenius fails

**Claim (verbatim).** "the linear dependence between ln(ν) and 1/Tf expected from the above Arrhenius formalism does not hold for Mn2Sb2Te5" (p. 9, Fig. 3c)

**Internal evidence.** Fig. 3c deviates from a line at low frequency. (Reviewer calculation.) An Arrhenius fit needs Ea/kB about 880 K and nu0 about 1e39 rad/s, which is unphysical for a freezing at 11 K.

**Literature.** Topping and Blundell note such Arrhenius parameters are typically unphysical for spin glasses [C-004].

**Alternatives.** Arrhenius blocking of independent clusters is excluded by the parameters.

**Standard practice.** P-10.

**Strongest reading.** Independent single-barrier activation does not describe the shift.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-004
- **Summary:** Arrhenius description is unphysical, as claimed.

### C-10: Vogel-Fulcher parameters

**Claim (verbatim).** "Vogel-Fulcher law reproduces the data very well, yielding an activation energy 𝐸𝑎 of 0.97 meV and Vogel-Fulcher temperature T0 of 9.65 K." (p. 9, Fig. 3d)

**Internal evidence.** (Reviewer calculation.) Fig. 3d is labelled ln(nu0/nu) but its values (0.09-0.13) are the reciprocal, and they match 1/ln(nu0/f) with f in Hz and nu0 = 1/tau0. The text defines nu = 2 pi f. Refitting with nu = f reproduces Ea = 0.99 meV, T0 = 9.65 K; with nu = 2 pi f, as defined, Ea = 0.63 meV and T0 = 9.90 K.

**Literature.** Anand et al. fix nu0 = 1/tau0 similarly [C-003].

**Alternatives.** None: the match to 1/ln(nu0/f) is within reading error at all but the first point.

**Standard practice.** P-6.

**Strongest reading.** T0 is near 10 K and nonzero; Ea depends strongly on the frequency convention and on tau0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 3d
- **Would settle it:** Refit with one definition of frequency and propagate the tau0 uncertainty.
- **Summary:** Quoted Ea follows from f where the text defines 2 pi f.

### C-11: Spin-glass state

**Claim (verbatim).** "AC susceptibility confirmed a spin-glass state, with strong FM correlations." (p. 4; abstract; conclusion)

**Internal evidence.** ZFC/FC split at 0.5 kOe (Fig. 2b) and a frequency-dependent chi' and chi'' peak near 11 K (Fig. 3a) are shown. The dynamical analysis that would identify a spin glass is flawed (C-07, C-10).

**Literature.** Glassy behaviour is reported in the sister compound MnSb2Te4 [C-005]. Ref. [39] already reported a spin-glass signature near 11 K in this compound [C-001].

**Alternatives.** Domain-wall freezing or pinning in a ferro/ferrimagnetic state; blocking of clusters; a second phase.

**Standard practice.** P-9: relaxation, aging/memory and DC-field dependence of the AC peak are absent.

**Strongest reading.** There is glass-like, probably cluster-type, freezing near 11 K at low field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, 3a; C-005; C-001
- **Would settle it:** Aging and memory measurements below 11 K.
- **Summary:** Glass-like freezing is indicated; a spin-glass state is not confirmed.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
