# Group F: Auxiliary mode and pump optimum

### F-01: auxiliary-mode sensitivity

**Claim (verbatim).** "In this case, the sensitivity appears to be more around nw ≲ 10−2 ." (Sec. V, p. 7; Fig. 4a)

**Internal evidence.** In Fig. 4a the floor is about 1.1e-4 mV and points scatter from 8e-5 to 1.7e-4 mV. Points below n_w ≈ 0.3, including those near 1e-2 and below, share that scatter; several near 1e-2 are higher than points near 0.4. They rise consistently only above about 0.5-1. The drawn line (about 5e-3) sits where the fit is about 0.5 % above its floor.

**Literature.** Not dependent on outside work.

**Alternatives.** A global fit could extrapolate a weak signal, but it assumes the √n_w law below the region where it is tested.

**Standard practice.** P-25 not met.

**Strongest reading.** In the second mode, signals of about 0.5-1 photon and above are resolved.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Repeat at n_w = 0 and 1e-2 with enough repetitions to test separation.
- **Summary:** Data below about 0.5 photon are indistinguishable from the floor.

### F-02: trajectory in the I-Q plane

**Check.** The inset shows an elongated segment about 0.8 mV long, consistent with a partial rotation; its curvature cannot be judged. Fig. 4's caption calls this protocol B although the text and d_IQ axis say protocol A.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a inset
- **Summary:** The points move along a short arc-like segment.

### F-03: optimum coincides with fringe contrast

**Claim (verbatim).** "It is interesting to note that the maximum coincides with the maximum of contrast of the Ramsey fringes." (Sec. V, p. 7; Fig. 4c)

**Internal evidence.** Reading Fig. 4c: the green contrast points and their orange fit peak at n_m ≈ 3.8e4-4.1e4; the blue Ramsey-amplitude points and black curve peak at 2.4e4-2.6e4 (reading uncertainty about ±3e3). At 2.5e4 the contrast is visibly below its maximum, and at 4e4 the Ramsey amplitude has dropped from about 6.2 to 4.6.

**Literature.** Not dependent on outside work.

**Alternatives.** Scatter could shift a peak by a few thousand photons, not by 1.5e4 given the two smooth curves.

**Standard practice.** P-18.

**Strongest reading.** Both quantities have an optimum, at different pump powers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Plot both quantities with error bars and fitted peak positions.
- **Summary:** Interferometer contrast peaks near n_m = 4e4, Ramsey amplitude near 2.5e4.

### F-04: empirical fit and optimum position

**Check.** The curve peaking at 2.5e4 in Fig. 4c follows the blue Ramsey points; the detector contrast peaks near 4e4. The printed formula, A + B n^E/√((n−n_m0)² + C²), with its parameters gives 6.2 at 2.5e4, 3.1 at 5e3 and 3.5 at 8e4: it reproduces the black Ramsey-amplitude curve, not the contrast curve (about 2 on a 1e-5 scale).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Refit the green contrast data and report that fit.
- **Summary:** 2.5e4 is the Ramsey-amplitude peak, not the detector-contrast peak.

### F-05: analogy with measurement-induced dephasing

**Check.** Fringes weaken at high pump power (Figs. 4b, 10d), which is compatible with dephasing, but also with the pull of the circuit frequency and cavity non-linearity. Ref. [35] (arXiv version, abstract and passages found by keyword) derives a cavity Kerr term and photonic dephasing induced by a mesoscopic circuit [C-012]; no passage on an optimum from measurement-induced dephasing in an anharmonic oscillator was found. Ref. [31] is unpublished.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Figs. 4b, 10; C-012
- **Would settle it:** Ramsey decay time against n_m compared with the predicted dephasing rate.
- **Summary:** No T2 or linewidth against pump power is measured; other causes are not excluded.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03
- Registry changes made in this phase: none
