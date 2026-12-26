# Group C: Structural validation and pattern transfer

Re-read before this group: Sec. II.B, Sec. III.C, Fig. 4 (viewed at 300 dpi), Fig. 2 widths.

### C-01: Pattern transferred into ~5-nm NbN by RIE

**Claim (verbatim).** "The nanopatterns were successfully transferred into ∼5-nm-thick NbN films by reactive ion etching (RIE)." (Abstract; Sec. III.C)

**Internal evidence.** Cross-sectional TEM (Fig. 4(a), HSQ6) shows discrete NbN segments under HSQ caps with gaps between them, Au filling the gaps on the sapphire, and some sapphire modification (overetch). SEM after etch (Fig. 2(e-h)), AFM (Fig. 4(b,c)), the higher normal-state resistance and lower switching current of patterned strips (Fig. 5) and the matching-field oscillations (Fig. 6) are four further, independent indications that the NbN between holes was removed. Film thickness: the abstract says ~5 nm; Sec. II.A gives 5-6 nm for "A chips" and 6-7 nm for "B chips" (labels not otherwise defined); the field-transport device is 6.2 nm (Sec. III.D) and the ZEP chips 6.2 and 6.5 nm. So "∼5-nm" fits the HSQ6/HSQ11 films and is slightly low for the others (P-3).

**Literature.** CF4-based RIE of NbN is standard; ref. 7 describes the films (abstract) [C-009].

**Alternatives.** A thin residual NbN layer at the hole bottoms would be hard to see in TEM, but would short the holes and suppress the matching-field signal and the RN increase; Fig. 5 and Fig. 6 argue against it.

**Standard practice.** Cross-section plus electrical evidence (P-11, P-30). Done.

**Strongest reading.** As written, with "∼5-nm" read as 5-7 nm across the chips used.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a), Fig. 2, Fig. 5, Fig. 6, Sec. II.A

### C-02: Subwire ~22 nm and hole ~48 nm by TEM

**Check.** Fig. 4(a) labels a 48-nm hole and a 22-nm subwire; 48 + 22 = 70 nm, the design pitch. One lamella and one representative structure; the number of features measured and the uncertainty are not stated (P-31), and the HSQ-NbN boundary at the subwire edge is not sharp at this magnification. As a representative dimension it is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: NbN removed between subwires; sloped HSQ; overetch into sapphire

**Check.** The Fig. 4(a) inset shows the rounded HSQ caps, discrete NbN under them, and lighter, modified sapphire in the gaps. The FIB preparation used a 3 nm Au layer and Pt deposition, which the paper describes (P-30); the features claimed are not ones FIB preparation would create.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-04: AFM peak heights 11-16 nm; 6-11 nm HSQ remaining

**Claim (verbatim).** "The corresponding line profile in Fig. 4(c) shows a regular sequence of topographic peaks with heights of approximately 11-16 nm. The measured topographic height is lower than the initial combined thickness of the HSQ and NbN layers, with approximately 6–11 nm of HSQ estimated to remain as the masking layer, consistent with the TEM results." (Sec. III.C)

**Internal evidence.** Peak heights read from Fig. 4(c): about 11.0, 13.2, 15.5, 13.8, 15.8, 14.8, 14.3 and 12.1 nm, so 11-16 nm is correct, and the spacing is 70 nm. The HSQ estimate is peak height minus ~5 nm of NbN (11-16 minus 5 = 6-11 nm; arithmetic agrees). It ignores two things the paper itself reports: the overetch into sapphire (C-03), which adds to the measured height, and the possibility that the tip does not reach the bottom of 48-nm-wide holes (tip radius not stated, P-33), which subtracts from it. TEM gives no HSQ thickness value, so "consistent with the TEM results" is qualitative.

**Literature.** Not applicable.

**Alternatives.** As above, overetch depth and tip convolution change the inferred HSQ thickness in opposite directions.

**Standard practice.** Height of a buried layer from AFM needs the other layers' contributions measured; tip radius stated (P-33, P-34).

**Strongest reading.** AFM shows a 70-nm-period relief of 11-16 nm across the strip, consistent with HSQ remaining on the subwires; the 6-11 nm HSQ value is a rough estimate that omits the overetch.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,c), Sec. III.C
- **Would settle it:** the HSQ cap thickness measured on the TEM image, and the overetch depth.

### C-05: SEM, TEM and AFM cross-validate dimensions and etch quality

**Claim (verbatim).** "Structural and dimensional characterization was performed using scanning electron microscopy (SEM), transmission electron microscopy (TEM), and atomic force microscopy (AFM), enabling cross-validation of nanoscale feature dimensions and etch quality." (Abstract; Sec. III.C)

**Internal evidence.** The three techniques were applied to different chips: SEM widths on HSQ10 (16.0-20.0 nm depending on PEC, Fig. 2), TEM on HSQ6 (22 nm subwire, 48 nm hole, Fig. 4(a)), AFM on HSQ14's twin device (heights only; the paper says AFM lateral dimensions "should nevertheless be interpreted with caution"). No feature is measured by two techniques, no uncertainties are given, and AFM contributes no lateral dimension. The quantities agree in scale (subwire ~16-22 nm, pitch 70 nm in all three), which is complementary consistency rather than cross-validation. Etch quality is addressed by TEM (overetch) and SEM; AFM adds the periodic relief.

**Literature.** Not applicable.

**Alternatives.** The 16-20 vs 22 nm spread could be a real chip-to-chip or PEC difference, or a technique bias (SEM edge contrast with Au coating vs TEM boundary); with different chips the two cannot be separated.

**Standard practice.** Cross-validation of a dimension means measuring the same structure (or the same chip) with two methods and comparing values with uncertainties (P-11, P-31).

**Strongest reading.** SEM, TEM and AFM give mutually consistent pictures of the 70-nm-pitch grids on different chips, with subwire widths of about 16-22 nm and pattern transfer through the film.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(e-h), Fig. 4(a-c), Sec. III.C
- **Would settle it:** SEM and AFM (tip-deconvolved) of the same structure that was sectioned for TEM, with subwire width and uncertainty from each.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (A-01, G-01)
- Registry changes made in this phase: none
