# Group C: Static linewidth and local packing

### C-01: Λ at low T increases with decreasing Mn

**Claim (verbatim).** "The observed effective linewidth Λeff(T) at the low-temperature limit exhibits a remarkable increase with decreasing Mn" (Abstract; Sec. V, p. 5; Figs. 3(b), 4(a))

**Internal evidence.** Fig. 4(a) gives Λ ≈ 0.80 ± 0.10 (0.45k), 0.60 ± 0.16 (1.9k), 0.76 ± 0.10 (32.5k) and 0.47 ± ~0.01 (3.3M) MHz; Fig. 3(b) shows the lowest-temperature Λeff points at 100 K of about 0.78, 0.63, 0.77 and (at 90 K) 0.45 MHz. The sequence is not monotonic: the 1.9k sample lies below the 32.5k sample. The three samples ≤ 33k agree with each other within their error bars; only the 3.3M sample is distinctly lower. The trend therefore rests on one sample. That sample differs in more than Mn: a different (unnamed commercial) supplier, Mw/Mn = 1.39 vs 1.03–1.11 (Table I), and possibly different additives. In addition, the lowest point for 3.3M is at 90 K, 10 K below its T* (100 K), and the next point (110 K) has already dropped to 0.36 MHz, so whether its plateau was reached is not shown (Q-1); the stated range of 50–320 K would allow lower-temperature points, but none appear in Fig. 3. One sample per Mn, no repeats (P-17, P-41).

**Literature.** None cited for the observation.

**Alternatives.** (a) Sample-source effects (additives such as antioxidants, residual solvent, end groups). (b) Microstructure: vinyl 8–15 % and cis 34–49 % vary between samples, and vinyl side groups put protons at different distances. (c) An unsaturated plateau in 3.3M. (d) Ad–Λeff correlation in the fits near T* (B-08). None is excluded (P-7, P-42).

**Standard practice.** Several samples per Mn, ideally from one synthesis route with matched microstructure; data well below T* in every sample; uncertainties in the text.

**Strongest reading.** At about 90–100 K the 3.3M sample has a smaller Λ (0.45–0.47 MHz) than the three shorter-chain samples (0.6–0.8 MHz), which do not differ significantly among themselves.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), 4(a); Table I
- **Would settle it:** Λ measured below 70 K on two or more independently sourced samples at each Mn with matched microstructure.

### C-02: Λ from 0.45 MHz (3.3M) to 0.80 MHz (0.45k)

**Check.** The end-point values match Fig. 3(b) (plateau fits 0.45 and 0.80) and Fig. 4(a) (0.47 and 0.80). The text gives no uncertainties; Fig. 4(a) shows about ±0.10 for 0.45k (P-21). As a statement of the two fitted values it stands; what it means is judged in C-01 and C-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Direct evidence of enhanced local packing in short chains

**Claim (verbatim).** "providing direct microscopic evidence for an increased spatial density of surrounding proton nuclear moments due to the enhanced local packing density in shorter chain systems." (Abstract; Sec. V, p. 6; Sec. VI)

**Internal evidence.** The inference runs: Λ rises with decreasing Mn (C-01) → by Eq. (14) the inter-chain contribution rises → protons are closer → packing is denser. Each step has a gap.

1. The observation itself rests on one sample (C-01).
2. The size of the implied change is not consistent with the paper's own numbers. The paper derives a 0.83-fold inter-chain distance (C-04); that is a (1/0.825)³ ≈ 1.78-fold local proton density (1.91-fold using Λinter). Sec. V uses one density, ρ ≈ 0.95 g/cm³, for all samples, and invokes the Fox-Flory picture in which shorter chains have more free volume, not less (pp. 6–7). A local packing 1.8 times denser around a muon that can sit on any monomer is, averaged over sites, a bulk density change, which the paper neither measures nor discusses (P-13).
3. That Λ is set by inter-chain protons at 0.3–0.5 nm is itself not shown (A-10).

**Literature.** No source is cited for densification of short PB chains. No outside source was opened for PB density vs Mn in this run.

**Alternatives.** As in C-01: sample source and additives; microstructure (vinyl content); chain-end groups (for Mn = 450 Da, about eight monomers per chain, so the end groups are a large fraction of the protons, and their identity is not stated); a different Mu+ site distribution (muons adding at vinyl or end groups); an unsaturated plateau in 3.3M; electronic contributions from dissolved O2 in the liquid samples (degassing not stated). None is tested (P-9).

**Standard practice.** An independent measure of packing (bulk density, or the inter-chain peak of S(Q) by X-ray or neutron diffraction) on the same samples (P-11), and a dipolar-sum calculation showing that the observed change in Λ follows from a realistic change in structure. For a tier-3 claim these are needed, not optional (P-10).

**Strongest reading.** The 3.3M sample has a smaller low-temperature diamagnetic-muon linewidth than three shorter-chain samples; the cause is not identified.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-01, A-10
- **Basis:** paper: Fig. 4(a); Sec. V, pp. 6–7
- **Would settle it:** density or X-ray/neutron structure-factor measurements on the same four samples, together with a computed Λ for the measured structures.

### C-04: Inter-chain distance reduced by a factor 0.83

**Claim (verbatim).** "demonstrates that the average |rj,inter| is reduced by a factor (0.45/0.8)^1/3 ≈ 0.83 as polymer chain length is reduced." (Sec. V, p. 6)

**Internal evidence.** Recomputed: (0.45/0.80)^(1/3) = 0.825. Two inconsistencies: (i) the factor uses total Λ, whereas the argument concerns Λinter; with Λinter = (Λ² − Λintra²)^(1/2) = 0.405 and 0.776 MHz, the factor is (0.405/0.776)^(1/3) = 0.805. (ii) Eq. (14) is a second-moment sum over r^-6, under which Λinter ∝ (Σ r^-6)^(1/2) ∝ r^-3 only for a fixed number of protons; the text then states Λinter ∝ Σ r^-3, a different (Lorentzian, concentration-like) scaling. Which model is used is not stated (P-4, P-22). The uncertainty on Λ(0.45k) (±0.1 MHz) is not propagated.

**Literature.** None.

**Alternatives.** As in C-03.

**Standard practice.** Use one model consistently, propagate uncertainties.

**Strongest reading.** If Λ ∝ r^-3 and all of the change were in distance, the ratio would be about 0.81–0.83; that premise is not established.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-10
- **Basis:** paper: Sec. V, p. 6; Eq. (14)
- **Would settle it:** the same computed-Λ calculation requested for C-03.

### C-05: Entangled chains create voids; short chains pack tightly

**Claim (verbatim).** "polymers with chain length longer than the entanglement threshold ... form highly entangled topological networks that create localized spatial voids and non-uniform free volume distributions. Conversely, short oligomers (Mn ≤ Me) lack topological entanglements; unentangled short chains may pack together much more tightly and efficiently" (Sec. V, p. 6)

**Internal evidence.** Asserted. The 32.5k sample is well above Me (about 16 Me) yet has Λ ≈ 0.76 MHz, the same as the 0.45k sample within errors (Fig. 4a), which does not fit a change at the entanglement threshold. The paper's own Fox-Flory discussion (p. 6) states the opposite trend for free volume.

**Literature.** [25, 26] are cited only for Me (C-06).

**Alternatives.** As in C-03.

**Standard practice.** As in C-03.

**Strongest reading.** A hypothesis, not tested here.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Sec. V, pp. 6–7; Fig. 4(a)
- **Would settle it:** the structural measurements requested for C-03, across Me.

### C-06: Me ≈ 2k Da for PB

**Claim (verbatim).** "the entanglement threshold (Me ≈ 2k Da for polybutadiene [25, 26])" (Sec. V, p. 6)

**Internal evidence.** A literature value.

**Literature.** [25] (C-003) was reached only as metadata (publisher page refused, closed access); [26] could not be reached. The value was not checked.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Not assessable from what was read.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** the Me value for PB of matching microstructure from [25] or [26].

### C-07: Eq. (18) fit with β = 0.07(1)

**Claim (verbatim).** "The dashed line in Fig. 4(a) is the result of curve fit using Eq. (18), which reasonably reproduces data with β = 0.07(1) > 0." (Sec. V, p. 7)

**Internal evidence.** Two free parameters (c, β) fitted to four points that are not monotonic (C-01); the 1.9k and 32.5k points lie about one error bar below and above the curve, and the slope is set mainly by the 3.3M point. β = 0.07 over four decades in Mn changes [c/Mn^β] by a factor 2. The quoted uncertainty ±0.01 seems small for four scattered points; how it was obtained is not stated (P-40). The text calls the cage size "inversely proportional to Mn^β", but Eq. (18) makes Λinter ∝ Mn^-β, i.e. a cage size that grows with Mn as Mn^(β/3) under Λ ∝ r^-3: the wording and the equation disagree (P-3). The fitted exponent has no stated physical meaning (P-33).

**Literature.** None.

**Alternatives.** A step between 3.3M and the rest fits equally well.

**Standard practice.** Report χ² and compare with a constant or a step.

**Strongest reading.** An empirical curve through four points with weak Mn dependence.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a); Eq. (18)
- **Would settle it:** more Mn values between 33k and 3.3M, and χ² for Eq. (18) vs a constant.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
