# Phase 3: Group B, surface oxide (XPS)

### B-01: oxidation confined to the top surface

**Claim (verbatim).** "X-ray photoelectron spectroscopy shows oxidation confined to the top surface" (Abstract; Sec. 3.1.3, Fig. 5a)

**Internal evidence.** Fig. 5a: the CoO component is large at 0 s, falls to the detection limit after one 45 s step (about 2.5 nm) and does not reappear at the lower interfaces. Only the 10 nm sample was profiled.

**Literature.** A native oxide on uncapped Co is expected [C-005].

**Alternatives.** Ar+ sputtering can reduce cobalt oxide to metal, so a buried oxide could be under-counted; the depth step is coarse. No oxide signal at lower depth is nevertheless what the data show, and the HF-etched Si surface makes a buried oxide unlikely.

**Standard practice.** A cross-section EELS or TEM map would be the direct proof (P-10, P-14). It is optional for this qualitative point.

**Strongest reading.** In the 10 nm sample the Co2+ signal is a near-surface signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-005
- **Summary:** The depth profile shows the oxide signal only at the surface (10 nm sample).

### B-02: the 70/30 oxide-to-metal split

**Claim (verbatim).** "At the initial surface (0 s), the Co 2p spectrum is dominated by oxidized Co (780 eV), accounting for approximately 70% of the fitted Co signal, while the metallic component (778.1 eV) contributes about 30%." (Sec. 3.1.3, p. 4, Fig. 5)

**Internal evidence.** The text says about 70 % oxidized and 30 % metallic. The fitted curves in Fig. 5b were traced from the PDF vector data and integrated above a common linear baseline. The metallic 2p3/2 peak (FWHM 1.19 eV) has area 103; the Co2+ 2p3/2 main line (at 781.3 eV, not 780 eV) 589; its satellite 198; the 2p1/2 pair 259 and 149. The metal fraction is 15 % without satellite, 11.5 % with the 2p3/2 satellite, and 8 % of all components. A ratio of peak heights (43 to 112) gives 28 %.

**Literature.** Co 2p fitting with multiplet and satellite structure is described in ref. [48], which could not be opened [C-002]; this verdict does not use it.

**Alternatives.** A different background (Shirley) changes areas by tens of per cent, not the factor of two needed; the metal 2p1/2 peak is not fitted, and adding about half the metal area does not raise the fraction above 15 %. Using peak heights instead of areas would reproduce the quoted value; that reading is speculation. Fig. 5a plots the same 70/30 at 0 s, but no other surface fit is shown that would give it.

**Standard practice.** Atomic fractions come from fitted areas, with the satellites counted with their parent state (P-12, P-20).

**Strongest reading.** The surface spectrum is dominated by Co2+; on the plotted fit the metallic share is about 10 to 15 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b; Sec. 3.1.3
- **Would settle it:** The fit table (areas, background, constraints) from which 70/30 was taken.
- **Summary:** Integrated areas of the plotted fit give 8 to 15 % metal, not 30 %.

### B-03: 1.1 nm of Co forms a 2 nm oxide

**Claim (verbatim).** "about 1.1 nm of Co forms a CoO-rich layer about 2 nm thick" (Abstract; Sec. 3.1.3; Sec. 4)

**Internal evidence.** The number comes from one overlayer formula applied to the 70/30 split. With that split, d = 1.2 ln(1.76 x 0.7/0.3 + 1) = 1.96 nm and tox = 1.11 nm, so the arithmetic reproduces. With the areas of B-02 (11.5 % metal) the same formula gives d = 3.2 nm and tox = 1.8 nm (range 1.6 to 2.1 nm over the three ways of counting).

**Literature.** The method is a uniform-overlayer model [C-003]; the IMFP source tabulates Co [C-001], value not checked. A native CoO of about 2.5 nm on air-exposed Co is reported in [C-005].

**Alternatives.** Islanded or graded oxide, hydroxide, adventitious carbon, and air-exposure time change the estimate. Only the 10 nm sample was measured and the oxide is assumed identical on the others (the paper says so).

**Standard practice.** Angle-resolved XPS, a layer-resolved XRR fit or cross-section TEM would measure the thickness (P-18, P-21).

**Strongest reading.** A native Co2+ layer a few nanometres thick consumes of order 1 to 2 nm of Co. The value 1.1 nm is one model estimate with an unreliable input and no error bar.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Sec. 3.1.3; Fig. 5b; C-003; C-005
- **Would settle it:** A measured oxide thickness on at least the 4 nm and 10 nm stacks (cross-section TEM or ARXPS).
- **Summary:** The order of magnitude stands; the value 1.1 nm does not follow from the plotted spectrum.

### B-04: a Co2+-rich surface layer consistent with CoO

**Check.** Strong satellites in Fig. 5b are a signature of Co2+. "Consistent with CoO" is cautious. The fitted main line is at 781.3 eV while the text quotes 780 eV, and a hydroxide is not excluded; the reference spectra [48] could not be opened [C-002]. Fig. 5a percentages sum to exactly 100 with only CoO, Co and Ir, so oxygen and carbon are omitted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Satellite structure indicates Co2+; CoO versus hydroxide is open.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03
- Registry changes made in this phase: none
