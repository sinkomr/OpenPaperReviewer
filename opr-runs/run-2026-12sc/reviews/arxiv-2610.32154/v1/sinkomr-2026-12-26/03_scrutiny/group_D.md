# Phase 3: Group D, Discrimination metrics and comparison

### D-01: increasing TOA separation (title)

**Claim (verbatim).** "Photon-Number Discrimination from Increasing Time-of-Arrival Separation" (Title)

**Internal evidence.** Fig. 4a: neighbouring µn differences fall from 262 to 96 ps (A) and from about 660 to 260 ps (B). With Eq. (11) the peak spacing for B's n=7,8 pair is about 0.26 ns (Fig. 2b peaks near 15.13 and 14.87 ns). The ratio in Fig. 5a rises because the widths fall faster than the spacing. The abstract and Sec. V say 'relative to their widths'; the title does not.

**Literature.** Decreasing spacing is the usual SNSPD behaviour [C-001].

**Alternatives.** 'Separation' may be meant as the normalised metric; as written a reader takes it as time.

**Standard practice.** Title matched to the result (P-10).

**Strongest reading.** Width-normalised separation of fitted components increases with photon number while absolute separation shrinks.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Fig. 5a
- **Would settle it:** Retitle to width-normalised separation, or show absolute peak spacing increasing with n.
- **Summary:** Absolute arrival-time separation decreases with n in both devices; only the separation relative to component width increases.

### D-02: relative distinguishability increases

**Claim (verbatim).** "Adjacent TOA peaks become more distinguishable relative to their widths at higher photon number" (Abstract; Sec. IV, Fig. 5a)

**Internal evidence.** Fig. 5a: B rises monotonically from 0.55 to 2.15; A 0.76, 0.84, 1.35, 1.12, hence 'generally'. Fig. 2b shows the same by eye: later-n peaks are sharper.

**Literature.** A FWHM-based criterion is in use [C-003].

**Alternatives.** The metric is computed from fitted components, so it inherits the decomposition; the sharpening is visible in the raw points too.

**Standard practice.** Criterion stated (P-18).

**Strongest reading.** Earlier-arriving components are better separated relative to their widths.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The fitted width-normalised separation rises from 0.55-0.76 to 1.1-2.15; A dips at its last pair, within the wording "generally".

### D-03: all pairs n ≥ 3 exceed 1

**Check.** Fig. 5a: A 1.35 and 1.12; B 1.08 and higher. True of the central values; the B (3,4) point is marginal at about one error bar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Central values exceed 1; Device B at n=3 (about 1.08 ± 0.11) is within its error bar of 1.

### D-04: compression contrast

**Claim (verbatim).** "in contrast to the compression of neighboring photon-number timing shifts observed in conventional narrow-wire SNSPDs." (Abstract; Sec. IV)

**Internal evidence.** The sentence contrasts shift behaviour. Fig. 4a shows shifts compressing in both devices (C-03). The n^-1/2 law would give a first-to-seventh step ratio of 0.293/0.024 = 12, against about 2.5 for B, so the compression is weaker.

**Literature.** [C-001] reports µn ∝ 1/√n from independent resistive domains, and Gaussian and exponential jitter that can shrink with n. It does not measure the width-normalised metric used here, so no like-for-like comparison exists.

**Alternatives.** The difference may be one of degree (longer delays, larger τ at low n) rather than of kind.

**Standard practice.** A comparison in the same metric (P-10).

**Strongest reading.** Shift compression is weaker than n^-1/2 and is outpaced by narrowing; it is not absent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Sec. IV; C-001
- **Would settle it:** Fit the measured spacings to Δ ∝ n^-1/2 − (n+1)^-1/2 and compare with a narrow wire read out the same way.
- **Summary:** The timing shifts here compress too (about 2.5-2.7×); what differs is that widths shrink faster, and the decrease is gentler than the n^-1/2 law.

### D-05: R = 2.15 and 99.6 % fidelity

**Claim (verbatim).** "For the components assigned to n = 7 and n = 8, the FWHM-normalized peak separation is 2.15, and the fitted EMG distributions yield an equal-prior pairwise TOA-assignment fidelity of 99.6%." (Abstract; Sec. IV, Fig. 5; Sec. VI)

**Internal evidence.** Cross-check: for two equal-width Gaussians with separation 2.15 FWHM = 5.06σ, fidelity = Φ(2.53) = 99.4 %, consistent with 99.6 % for EMGs with sharp leading edges. The claim says 'components assigned to' and 'fitted EMG distributions'. It excludes Poisson priors, other neighbours and background, and ±0.06 % carries fit uncertainty only (undefined).

**Literature.** The paper's R uses peak times and mean FWHM, while [C-003] uses centre difference against the lower-n FWHM; [C-004] quantifies misassignment over all neighbouring distributions with photon-number weights. The values are therefore not directly comparable with those works.

**Alternatives.** Model misspecification would change the overlap; no residuals are shown.

**Standard practice.** Held-out or tomographic assignment would be needed for an accuracy claim, which is not made here (P-18).

**Strongest reading.** The fitted n=7 and n=8 distributions overlap very little.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Eqs. (11)-(12); C-003; C-004
- **Summary:** As a property of the two fitted distributions the values are consistent; they are not a measured photon-number assignment accuracy.

### D-06: equal-prior fidelity is optimal

**Check.** 1 − ½∫min(p1,p2)dt is one minus the Bayes error for two equally likely classes. The derivation is textbook; it does not depend on the cited work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** This is the standard Bayes two-class result.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05
- Registry changes made in this phase: none
