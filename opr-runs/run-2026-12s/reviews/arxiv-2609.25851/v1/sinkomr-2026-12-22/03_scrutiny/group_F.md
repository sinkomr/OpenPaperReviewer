# Group F: MOKE

### F-01: Negative gate reduces LMOKE loop

**Claim (verbatim).** "The effect of negative gate voltage (-10 V) on the LMOKE hysteresis loop is clearly reducing the ability to magnetize along the field axis." (Sec. 2.4.2, p.11; Fig. 5a,b)

**Internal evidence.** ΔCmax about -43 %, ΔW about -45 % at -10 V and -23 to -29 % at -7.5 V, with several repeats.

**Literature.** A pure electro-optic term is field independent and offsets the signal [C-006].

**Alternatives.** A gate-dependent optical sensitivity (reflectivity or analyser working point) would rescale amplitude; reflected intensity versus Vg is not reported.

**Standard practice.** Show reflected intensity and the raw, unreferenced loops (P-14).

**Strongest reading.** As written for the loop amplitude; cause discussed in F-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a,b; C-006
- **Summary:** Loop amplitude and area drop by over 40 % at -10 V with repeated points; a field-independent optical offset would not rescale a loop.

### F-02: MOKE implies enhanced PMA

**Claim (verbatim).** "this implies a reduced in-plane tendency of the magnetization for negative voltage, consistent with the enhanced out-of-plane tendency observed in the magnetotransport measurements" (Sec. 2.4.2, p.11-12)

**Internal evidence.** The sign agrees with transport. At -5 V ΔCmax is within a few percent of zero while transport already shifts by +2.3 %; the loss appears at -7.5 and -10 V. The paper notes the nonlinear response (p.12, S5 p.27).

**Literature.** None.

**Alternatives.** Threshold-like processes (ferroelectric switching or strain in SrTiO3, leakage, optical working point).

**Standard practice.** Keff versus Vg measured, not inferred (P-13).

**Strongest reading.** Negative voltage of 7.5 V or more lowers the in-plane Kerr response, compatible in sign with enhanced PMA but not a measure of it. Since the paper states the nonlinearity, a caveat suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 5b
- **Would settle it:** Gate-dependent hard-axis loops or FMR.
- **Summary:** The sign is compatible, but the threshold-like loss differs from the smooth transport shift; the paper notes the nonlinearity.

### F-03: Positive gate reduces PMOKE

**Claim (verbatim).** "For positive voltage, the LMOKE signal does not appreciably change, while the PMOKE signal is slightly reduced." (Sec. 2.4.2, p.12; Fig. 5c)

**Internal evidence.** Read from a 500 dpi crop (±1): PMOKE about -11 at -10 V, +1 to +3.5 at 0 V, +7.5 at +10 V, in both cycles. The signed signal rises monotonically with Vg, and its magnitude rises at +10 V.

**Literature.** A signal odd in voltage is the form of a linear electro-optic term [C-006].

**Alternatives.** Electro-optic effect in SrTiO3 under the electrode (F-05).

**Standard practice.** Report signed values against a zero defined at saturation (P-14).

**Strongest reading.** The polar-channel signal is roughly monotonic in gate voltage, of either sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c; C-006
- **Would settle it:** Raw PMOKE versus Vg with the magnet saturated in both directions.
- **Summary:** Fig. 5c shows the polar signal more than doubling at +10 V, from about 3 to 7.5, the opposite of the text.

### F-04: PMOKE contrast rises at -10 V

**Claim (verbatim).** "Upon application of a -10 V gate voltage, the PMOKE contrast increases significantly" (Sec. 2.4.2, p.12; Fig. 5d)

**Internal evidence.** Visible in Fig. 5d and its enlargements. One image per voltage; grey-scale settings and background subtraction are not stated.

**Literature.** None.

**Alternatives.** Unequal display scaling.

**Standard practice.** State identical processing (P-5).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d
- **Summary:** The Fe region is darker and grainier than the reference at -10 V and not at 0 or +10 V.

### F-05: Gate-induced out-of-plane domains imaged

**Claim (verbatim).** "linked to the formation of out-of-plane oriented or canted magnetic domains" (Sec. 2.4.2, p.12; Sec. 3)

**Internal evidence.** The subtraction uses bare SrTiO3 (p.15-16). The gate field exists only under the Fe electrode, so the reference cannot remove any field-induced optical response. The images are at 30 K and zero magnetic field; contrast is not shown to reverse with prior magnetisation or to vanish on saturation. Micrometre-scale speckle is much coarser than the MFM texture and the simulated 8 nm grains.

**Literature.** Thin SrTiO3 of this type has a large Pockels coefficient at cryogenic temperature [C-001]; voltage-dependent MOKE needs the electro-optic term separated [C-006].

**Alternatives.** Electro-optic or elasto-optic response of polar regions in SrTiO3; strain-induced surface change; display scaling. Replies from the paper: the grain appears at -10 V and not at +10 V, unlike a simple linear term, and LMOKE also falls only at negative voltage. Neither tests the polar image: a ferroelectric film need not respond oddly, and LMOKE concerns the in-plane signal. A uniform out-of-plane field would give no rotation at exactly normal incidence, but the microscope uses oblique illumination (p.15-16).

**Standard practice.** Field-reversal or saturation test, or a non-magnetic electrode on the same SrTiO3 (P-3, P-14).

**Strongest reading.** Negative gate voltage changes the polar optical signal of the electroded region; whether this is magnetic is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d, Sec. Experimental Methods; C-001; C-006
- **Would settle it:** The same imaging on a non-magnetic electrode (Ag only), and Fe images after opposite saturation: magnetic contrast must invert, electro-optic contrast must not.
- **Summary:** The reference region has no electrode, so electro-optic response of the gated SrTiO3 under the Fe is not removed, and no magnetic test is applied to the contrast.

### F-06: Volatile response

**Check.** Fig. 5c returns to baseline after each pulse (the first 0 V interval after -10 V settles over a few points). The word "writing" assumes the signal is magnetic (F-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Summary:** Signals return to their 0 V levels after each pulse within the noise.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-05
- Registry changes made in this phase: none
