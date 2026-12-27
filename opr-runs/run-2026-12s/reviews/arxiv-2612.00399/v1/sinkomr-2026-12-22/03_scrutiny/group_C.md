# Group C

### C-01: 500–600 nΦ0 at 1 Hz

**Claim (verbatim).** "we find a flux noise of 500–600 nΦ0 Hz−1/2 at 1 Hz" (abstract)

**Internal evidence.** Fig. 3c plots 0.50 (160 nm) and 0.60 (340 nm) µΦ0. The text gives 600–1000 nΦ0 for the 340 nm sensor, and Fig. 3b at 1 Hz shows about 0.55, 0.8 and 1.0 µΦ0 at its three fields. So the abstract takes the lowest working point. No 160 nm spectrum at 1 Hz is shown.

**Literature.** Ref. 4 reports about 0.5 µΦ0 at 1 Hz for a 56 nm Pb SOT, and about 60 µΦ0 for a 160 nm one, at 4.2 K [C-001]; devices differ widely.

**Alternatives.** Spectral estimates at 1 Hz with a short record scatter; no averaging time is given.

**Standard practice.** State the range over working points and devices, with temperature (P-6, P-7).

**Strongest reading.** Two sensors reached about 0.5–0.6 µΦ0 at their best working points; one of them ranges to 1.0.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 3b,c
- **Would settle it:** 1 Hz values with uncertainties for both sensors at all working points, and for more sensors.
- **Summary:** abstract quotes the best working points; text gives up to 1000

### C-02: several times better than planar

**Claim (verbatim).** "several times better than in literature studies of planar SQUIDs" (abstract)

**Internal evidence.** Fig. 3c gives literature points of about 0.9 (Anton), 1.7, 2.1 and 3.5 µΦ0 against 0.5–0.6. The ratios are 1.5–1.8 for Anton and 3–7 for the others; against 1.0 µΦ0 (one working point of C-01) the Anton ratio is about 1.

**Literature.** Ref. 30 is a flux qubit, not a dc SQUID [C-005]. Ref. 32 reports 1 Hz noise about 40 times its white level with negligible geometry dependence [C-006]; its full text and ref. 31 were not opened. Koch et al., opened by this review, report that others found about 0.5 and 0.2 µΦ0/√Hz at 1 Hz and 4.2 K in dc SQUIDs of the 1980s [C-008]; those originals were not opened. Both values are at or below the nSOT values.

**Alternatives.** Differences in temperature, loop size and PSD convention can account for part of the ratio.

**Standard practice.** Compare like quantities at matched temperature, including the best planar values (P-10).

**Defence considered.** p. 3 words the comparison as with "typical literature reports of planar SQUIDs", and that narrower statement survives. The abstract's "literature studies" is not restricted to typical ones.

**Strongest reading.** The two nSOTs are below the four plotted values, by under 2 to about 7 times, and below typical reports; they are not shown to be better than the lowest published planar values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c; C-005; C-008
- **Would settle it:** A systematic survey of 1 Hz values for planar dc SQUIDs at matched temperature.
- **Summary:** 1.5–7 times below plotted values; not better than lower literature values cited by Koch et al.

### C-03: comparison set called planar dc SQUIDs

**Check.** The Fig. 3 caption calls refs. 29–32 planar dc SQUIDs. Ref. 30 (Bylander 2011) measures noise in a persistent-current flux qubit of about 2 µm, read out by a separate SQUID [C-005]. Its plotted value also depends on the PSD convention used to convert the qubit result.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Relabelling the panel and stating the conversion used.
- **Summary:** one of the four cited works is a flux qubit

### C-04: universal bound 1–4 µΦ0

**Claim (verbatim).** "…an apparently “universal” bound of 1–4 µΦ0 Hz1/2 at a frequency of 1 Hz…" (p. 3)

**Internal evidence.** Fig. 3c of this paper shows Anton at about 0.9 µΦ0, below the "bound". The units should be Hz^-1/2.

**Literature.** Faoro and Ioffe quote Wellstood et al.: 4–10 µΦ0 at 1 Hz below 0.1 K [C-007]. Koch et al. give a factor of 3 around 10 µΦ0 at 4.2 K for early devices, with lower values found later [C-008].

**Alternatives.** The authors may mean a typical range of later devices.

**Standard practice.** Cite the range from the works that established it.

**Strongest reading.** Many devices lie near a few µΦ0; this is a typical scale, not a bound.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-007; C-008
- **Would settle it:** A typical range with its sources.
- **Summary:** literature range is wider and values below 1 exist

### C-05: noise is mostly flux noise

**Claim (verbatim).** "The large enhancement in noise at the magnetically sensitive points is consistent with the bulk of the noise arising from input flux noise." (p. 3)

**Internal evidence.** At 1 Hz the current-state noise is about 0.03–0.05 nA against 0.1–0.3 nA at sensitive points (Fig. 3a). Below about 0.2 Hz the current-state trace is comparable to the others. Converted traces (Fig. 3b) differ by about 2 at 1 Hz and more lower down, where pure flux noise would coincide.

**Literature.** Not needed.

**Alternatives.** Critical-current noise also vanishes from the output in the current state, so this comparison cannot separate it from flux noise. Drifts are another source below 0.2 Hz.

**Standard practice.** Bias reversal, or noise against transfer function across working points (P-9).

**Strongest reading.** Most of the 1 Hz noise is not from the readout chain; it enters through the SQUID, and the converted values are upper limits on flux noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Bias-reversal measurement at the same working points.
- **Summary:** excess over current state shown; flux versus Ic noise not separated

### C-06: picture attributed to ref. 34

**Claim (verbatim).** "…a simple picture34 in which low frequency noise arises from uniformly distributed fluctuating spins within the SQUID loop" (p. 3)

**Internal evidence.** Asserted; no estimate of what that picture predicts is given.

**Literature.** Faoro and Ioffe (ref. 34) place the spins at superconductor–insulator boundaries, include the non-uniform current distribution, and predict size independence at fixed R/W [C-007].

**Alternatives.** Another source may hold the uniform-spin picture; it is not the one cited.

**Standard practice.** Cite the model meant and compute its expectation.

**Strongest reading.** A loop-area scaling is inconsistent with the data; that is not what ref. 34 proposes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Citing the intended model.
- **Summary:** ref. 34 proposes interface spins, not uniform spins in the loop

### C-07: no spin-hosting surface in the loop

**Claim (verbatim).** "our tips contain no surface hosting spins within the loop itself" (p. 3)

**Internal evidence.** Asserted. The loop sits on the end of a hollow quartz capillary.

**Literature.** Not checked against an outside source.

**Alternatives.** The quartz of the bore and of the apex inside the metal edge could host spins that couple flux to the loop.

**Standard practice.** A geometry-based estimate of the coupled flux.

**Strongest reading.** No film or substrate spans the open bore.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3, Fig. 1a
- **Would settle it:** A cross-section of the apex showing which oxide surfaces lie inside the loop.
- **Summary:** asserted without showing the apex surfaces

### C-08: origin of low noise is geometry

**Claim (verbatim).** "…dominant contributors … are indeed on the superconductor surface, and that the improvement we observe arises from the distinct nSOT geometry…" (p. 3)

**Internal evidence.** Two sensors; no variation of geometry, surface treatment or temperature. The wording is hedged.

**Literature.** The perimeter/surface picture is established in refs. such as [C-007, C-008], but it does not by itself predict this improvement.

**Alternatives.** Clean In surfaces, deposition conditions, temperature, or selection of two good sensors could each give lower noise.

**Standard practice.** A test would vary line width or surface at fixed material (P-3).

**Strongest reading.** A hypothesis consistent with the data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 3c
- **Would settle it:** Noise against bridge width and lead width over many tips at one temperature.
- **Summary:** a hedged hypothesis with no discriminating measurement

### C-09: deposition gives the low noise

**Claim (verbatim).** "our improved cryogenic deposition results in a smooth, polycrystalline In film, with which we demonstrate … a significantly reduced quasi-dc 1/ f α noise" (p. 5)

**Internal evidence.** The film and the noise are both measured; no device made without the improvement is measured. The reduction is relative to planar literature, not to earlier nSOTs.

**Literature.** Ref. 4 already shows about 0.5 µΦ0 at 1 Hz in an nSOT [C-001].

**Alternatives.** Geometry, material or device selection could give the same noise with an ordinary film.

**Standard practice.** A comparison across deposition conditions (P-3).

**Strongest reading.** Devices made with this process showed low 1 Hz noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-001
- **Would settle it:** Noise of tips deposited warmer and colder, several of each.
- **Summary:** no comparison links the film to the noise

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 3 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
