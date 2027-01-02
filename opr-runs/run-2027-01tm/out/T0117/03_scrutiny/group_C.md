# Group C: Skyrmion resonance splitting

### C-01: CCW mode without cycling

**Check.** The branches have the opposite field slopes expected of CCW and breathing modes, as in bare crystals [C-001]. The CCW line in the uncycled cuts (Fig. 3a, b) is weak, a few times the noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S1(c); C-001
- **Summary:** Low-frequency branches with the expected field slopes are visible.

### C-02: two resonances after cycling

**Check.** The shoulder is visible in the unfitted traces of Fig. 3(b) and in all four panels of Fig. S10, above the noise. The second component is weak and broad, and no fit parameters, linewidths or uncertainties are given (P-3, P-9).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(b), S10
- **Summary:** A broad shoulder above the main line is visible in the raw cuts.

### C-03: 238 MHz separation

**Claim (verbatim).** "field cycling resolves two counterclockwise skyrmion resonance branches separated by approximately 238 MHz" (Abstract; Sec. III; S4)

**Internal evidence.** Read from the marker positions in Fig. 3(c), f_r2 - f_r1 is about 150 MHz at 32 mT, 195 MHz at 38 mT, 250 MHz at 54 mT, 145 MHz at 48 mT and 205 MHz at 64 mT (each +/- 20 MHz), about 180 MHz on average over 32-64 mT. The fit labels give 180 MHz at 38 mT (Fig. 3b) and 220, 280, 240 and 140 MHz at 62, 54, 58 and 50 mT (Fig. S10). The Results say "up to" about 238 MHz, which two S10 fits exceed; the abstract, conclusion and S4 give one value for the whole range.

**Literature.** Not a literature question.

**Alternatives.** Scatter of a weak second component in the fit: f_r2 jumps by up to about 90 MHz between neighbouring fields while f_r1 is smooth.

**Standard practice.** A splitting is quoted with its field and uncertainty (P-3).

**Strongest reading.** Two features separated by roughly 140 to 280 MHz, depending on field, typically about 180 MHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3(b,c), S10; Sec. III
- **Would settle it:** Fit table with uncertainties at every field.
- **Summary:** The splitting is not one value: about 140 to 280 MHz by field and fit, typically about 180 MHz.

### C-04: bulk and interfacial assignment

**Claim (verbatim).** "A natural interpretation is that the higher- and lower-frequency branches originate from skyrmions associated with the interfacial and bulk regions of the Cu2 OSeO3 /Bi2 Se3 heterostructure, respectively." (Sec. III, p. 7; Abstract)

**Internal evidence.** No measurement varies depth or interface. The higher branch, assigned to the interface, falls within about 70 MHz of the single line seen without cycling (Fig. 3c), so on this reading uncycled data show only interfacial skyrmions; the paper does not discuss this. Size estimate (this review, order of magnitude): a proximity layer of at most about 10 nm against a 0.5 mm crystal, or against a CPW field reaching roughly 0.1-1 mm, is a volume fraction of 1e-5 to 1e-4, while the second feature carries a sizeable fraction (order 0.1 or more, judged by eye from amplitude and width in Fig. 3b) of the main line. The estimate assumes signal proportional to precessing volume and a mode confined to the proximity layer; a mode extending far along the skyrmion tubes would not be interfacial in the sense claimed.

**Literature.** Bare-crystal studies report the CCW mode after cycling [C-001, C-002]; they are not a control for this platelet.

**Alternatives.** Remaining unconverted (pre-cycling) skyrmion population; non-uniform internal field of a rectangular platelet; anisotropy-induced hybridization of gyration modes, which bare-crystal calculations predict [C-002]; regions under the signal line and gaps. None is excluded.

**Standard practice.** A bare control under the same cycling protocol, and a thickness or overlayer dependence (P-6, P-20). The claim needs at least the first. The wording is hedged, as are the abstract and conclusion ("consistent with"), but the paper goes on to build on the assignment as established (abstract on REXS; S3, S4).

**Strongest reading.** The cycled spectra contain a second, weaker component near the frequency of the uncycled line. Its origin is open.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c); p. 4
- **Would settle it:** The same crystal without Bi2Se3, same cycling protocol: if the shoulder remains, the interfacial assignment fails.
- **Summary:** Nothing locates either feature at the interface, and the signal size argues against it.

### C-05: distinct energy landscapes

**Claim (verbatim).** "The finite frequency separation indicates that the two skyrmion phases occupy distinct magnetic energy landscapes while retaining similar resonance character." (Abstract)

**Internal evidence.** Two frequencies with similar field slopes are shown (Fig. 3c). No energy or phase measurement is made.

**Literature.** None cited.

**Alternatives.** The same ones as for C-04: one phase with two local environments, or a hybridized second mode.

**Standard practice.** Separate field or temperature ranges, or a depth-resolved probe, would identify two phases (P-7).

**Strongest reading.** The two spectral components have different frequencies.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** Show that the two components have different stability ranges.
- **Summary:** A frequency difference alone does not establish two phases.

### C-06: 34 mT effective field

**Check.** Recomputed: 34 mT. The slope read from Fig. 3(c) is about 6 to 8 GHz/T, giving 30 to 40 mT at 238 MHz (about 26 mT at the typical 180 MHz; see C-03). The value is a conversion, not evidence that the two environments are an interface and a bulk.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S1
- **Summary:** 0.238 GHz / 7 GHz/T = 34 mT.

### C-07: 5 percent DMI and pitch change

**Claim (verbatim).** "an interfacial propagation vector larger by a few percent (∆q/q ≈ 5%, a pitch ∼3 nm shorter)" (Sec. III, p. 8; S4)

**Internal evidence.** Eq. S2 takes f proportional to Hc2 at fixed applied field. Fig. 3(c) shows f rising with field with a non-zero intercept near 1.9 GHz; scaling only the intercept with Hc2 gives dD/D of about 6 percent rather than 5 (about 5 percent for a 180 MHz splitting).

**Literature.** None cited.

**Alternatives.** Any other cause of the splitting (C-04) removes the meaning of the number.

**Standard practice.** State the assumption and an uncertainty (P-4).

**Strongest reading.** If the splitting were due to a DMI difference, it would be of order 5 percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S4, Fig. 3(c)
- **Would settle it:** Resolve the predicted two wavevectors, or a depth-selective measurement.
- **Summary:** Order of magnitude follows only if the DMI assumption holds.

### C-08: linewidth consistent with two populations

**Claim (verbatim).** "would broaden rather than split the low-temperature skyrmion satellites in REXS, consistent with the slightly enhanced LTS linewidth observed here." (Sec. III, p. 8, 11)

**Internal evidence.** No radial profile, width or coherence length is given for either phase. Fig. S8(d3) is an HTS image at 55 K.

**Literature.** None.

**Alternatives.** Coexisting tilted-conical domains (the paper's own explanation on p. 11), different temperature, disorder.

**Standard practice.** Fitted widths with uncertainties and the instrumental resolution (P-3).

**Strongest reading.** Not testable from what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 11, Fig. S8(d3)
- **Would settle it:** Radial width fits for LTS and HTS satellites.
- **Summary:** No LTS linewidth value or profile is shown.

### C-09: splitting shows overlayer modifies energetics

**Claim (verbatim).** "The persistence of the frequency splitting over a broad field range therefore provides evidence that the Bi2 Se3 overlayer modifies the skyrmion energy landscape" (Sec. III, p. 7-8)

**Internal evidence.** The splitting persists from about 32 to 64 mT. No measurement without the overlayer exists.

**Literature.** None.

**Alternatives.** Any cause internal to the crystal would also persist over field.

**Standard practice.** Overlayer control (P-6).

**Strongest reading.** The splitting persists over the measured field range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: no sample without overlayer
- **Would settle it:** Bare control.
- **Summary:** Persistence in field does not involve the overlayer.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04
- Registry changes made in this phase: none
