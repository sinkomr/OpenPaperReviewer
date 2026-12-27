# Group D: Gelation rheology

### D-01: Critical gel point at about 65 min

**Claim (verbatim).** "the tan 𝛿𝛿 curves at the three angular frequencies of 3.14, 6.28, and 31.4 rad/s coincide at the time tgel ~ 65 minutes" (Sec. 3.2.1, Fig. 5A)

**Check.** Read from Fig. 5A: before about 3500 s tan δ rises with frequency, after about 5000 s the order is reversed, and they meet near tan δ 0.27. The curves stay close over a broad interval, so the time is good to perhaps ±15 min.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5A
- **Summary:** The three curves cross near 3900 s and reorder afterwards.

### D-02: d_f = 2.35 at the gel point

**Claim (verbatim).** "we obtain 𝑑𝑑𝑓𝑓−𝑔𝑔𝑔𝑔 = 2.35 agreeing with our proposition that the first step of enzymatic coagulation is an RLCA-like process" (Sec. 3.2.1)

**Check.** tan δ = 0.27 gives n = 0.168 and Eq. 6 gives d_f = 2.35, as stated. The paper notes the relation was derived for crosslinking polymers. Bauland et al. obtain about 1.9 at the gel point of rennet milk gels from the same relation and D = 2.0 from USAXS [C-001]. 2.35 is above the usual RLCA value [C-007].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 6; C-001; C-007
- **Would settle it:** A scattering measurement of D_F at the gel time.
- **Summary:** The arithmetic is right, but the value is model-dependent and does not by itself indicate RLCA.

### D-03: Crossover at about 30 min

**Claim (verbatim).** "the crossover in moduli at the reference angular frequency for the representative 10% w/w reconstituted skim (Figure 5B) occurs at t cross(6.28 rad/s), ~ 30 minutes" (Sec. 3.2.2.2)

**Check.** In Fig. 5A the 6.28 rad/s points reach tan δ = 1 near 1000-1100 s and stay below from about 1200 s; in Fig. 5B G' passes G'' for 10 % near 1100-1200 s. 30 min (1800 s) corresponds to tan δ ≈ 0.55 at this frequency. The ordering crossover before gel point is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5A; paper: Fig. 5B
- **Would settle it:** Tabulated crossover times.
- **Summary:** Both panels put the 6.28 rad/s crossover near 17-20 min.

### D-04: d_f = 2 at the crossover

**Claim (verbatim).** "the Muthukumar relation29 (Eqn. 6) provides 𝑑𝑑𝑓𝑓−𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐𝑐 = 2 at t cross(6.28 rad/s)" (Sec. 3.2.2.2)

**Check.** Eq. 5 and 6 hold where tan δ is independent of frequency. At the 6.28 rad/s crossover the three tan δ values differ widely (about 0.5, 1 and 2), so n is not defined; choosing that frequency fixes tan δ = 1, hence d_f = 2, whatever the gel is like. At 31.4 rad/s the same recipe would apply at a different time.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.1; paper: Fig. 5A
- **Would settle it:** A frequency-independent exponent at that time, or a structural measurement there.
- **Summary:** Eq. 6 applies to a critical gel; the single-frequency crossover is not one, as the paper's own criterion shows.

### D-05: Multi-stage gelation from the sequence of d_f

**Claim (verbatim).** "This indicates that the system has several successive evolutions, a signature typical of aging kinetics." (Sec. 3.2.2.2)

**Check.** The first value is not valid (D-04); the second and third come from different techniques and relations, and USANS D_F is model-dependent (C-02). So the sequence of dimensions shows nothing. The continued rise of G' after the gel point (Sec. 3.2.2.2; Fig. 5B) and the further fall of tan δ (Fig. 6A) do show that the gel keeps evolving; that narrower statement holds without d_f.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Sec. 3.2.2.2; paper: Fig. 5A
- **Would settle it:** D_F from one technique against time across the gel point.
- **Summary:** The gel keeps evolving after the gel point, but the sequence 2 to 2.35 to 2.5 does not show distinct structural stages.

### D-06: Master curve in reduced time

**Claim (verbatim).** "the tan δ curves at different skim milk concentrations appear to nearly collapse onto a single master curve" (Sec. 3.2.2.1, Fig. 6B)

**Check.** Fig. 6B shows a tight collapse for the higher concentrations with two shift parameters per curve and a fixed unit prefactor; the 3.4 % points are scattered and sit well above the master curve at long reduced time. Bauland et al. report a similar exponential decay for 10 % rennet milk [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6B; C-001
- **Would settle it:** Residuals per concentration.
- **Summary:** Curves from 7.5 to 30 % collapse; the 3.4 % data do not.

### D-07: Shift time independent of concentration

**Claim (verbatim).** "For both enzymatic and acid coagulation in our work, 𝑡𝑡𝑠𝑠 remains almost independent of the skim milk concentration" (Sec. 3.2.2.1, Fig. 6B inset)

**Check.** The inset gives ts of roughly 1100, -50, 720, 320, 300 and 200 s (±100 s) from low to high φ. It is near constant only for the upper three. The negative value also sits badly with its reading as the onset of percolation. In Eq. 7, with the prefactor fixed at 1, ts is by construction the time at which tan δ = 1 + k. The acid case is in the SI and was not checked.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6B inset
- **Would settle it:** A table of ts and τ with uncertainties.
- **Summary:** For enzyme gels the plotted ts runs from about -50 to 1100 s.

### D-08: Power law for the characteristic time

**Claim (verbatim).** "𝜏𝜏 shows a strong power law variation with φCM" (Sec. 3.2.2.1)

**Check.** τ is roughly 1380, 2200, 960, 320, 130, 60 s. The fitted curve starts at φ = 0.082. No exponent uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6B inset
- **Would settle it:** Exponent with uncertainty and the fit range stated.
- **Summary:** A power law fits φ ≥ 0.082; the two lowest points have very large errors and do not follow it.

### D-09: Scaling unchanged after gelation, citing Bauland

**Claim (verbatim).** "So the fractal scaling remains the same in that size range, across the critical gel and post-gelation states despite the subtle temporal changes in moduli." (Sec. 3.2.2.2)

**Check.** Bauland et al. report that USAXS gives d_f = 2 at the gel point and 2.2 ten reduced time units later, with coarsening of the network; only after that do microscale rearrangements stop (read as arXiv:2403.10176v1) [C-001]. The statement that nothing rearranges holds for the second aging regime only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Sec. 3.2.2.2
- **Would settle it:** Compare with the published version of reference 58; restrict the statement to the arrested regime.
- **Summary:** The cited study reports d_f rising from 2.0 at the gel point to 2.2 during aging.

### D-10: Sweeps not perturbed by ageing

**Claim (verbatim).** "In order to ensure that the longer time rheological characterization of the mature gels in our work is not perturbed by aging effects" (Sec. 3.2.3)

**Check.** G'FS (frequency sweep, 6.28 rad/s) and G'AS (amplitude sweep, 6.28 rad/s, 1 % strain) measure the same quantity one after the other. Read from Fig. 9A: 0.22 against 0.6 Pa (5 %), 1.8 against 7 Pa (7.5 %), 15.5 against 31 Pa (10 %), 265 against 900 Pa (25 %); at 15 % the order is reversed (85 against 62). A single point shorter than the mutation time does not make the sweep sequence free of ageing. The paper's reply is that G'FS, G'AS and G0 give the same exponents (Table 4 and the sentence before it; Fig. 9), and they do, so the drift changes absolute moduli but not the scaling result or the acid-enzyme ranking.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9A; paper: Fig. 5B; paper: Fig. 7A; paper: Fig. 8A
- **Would settle it:** A time sweep continued through the sweep sequence, or repeated frequency points at start and end.
- **Summary:** Moduli at the same frequency and strain differ by up to about fourfold between sweeps; the fitted exponents still agree.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-08, D-10
- Registry changes made in this phase: none
