# Phase 3: Group B, Non-magnetic YAlGe and LuAlGe

### B-01: YAlGe susceptibility signs

**Claim (verbatim).** "For YAlGe, the magnetization is negative when the field is aligned along the a- and b-directions and positive along the c-axis" (Sec. 3.2.1; Fig. 3a)

**Internal evidence.** Fig. 3a at 400 dpi with its legend (red a, blue b, gold c): above 50 K, b is about +7.7, c about -1 and a about -3.7 (10^-5 emu/mol). The text swaps b and c. The following sentence assigns diamagnetic and Pauli dominance by orientation and inherits the swap.

**Literature.** None needed.

**Alternatives.** The legend colours of b and c are swapped instead; either way text and figure disagree.

**Standard practice.** P-10.

**Strongest reading.** YAlGe is anisotropic with one positive and two negative orientations.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** The data files with their orientation labels.
- **Summary:** Fig. 3a shows H||b positive and H||c negative above 50 K.

### B-02: Impurity tail

**Check.** A Curie-like tail of order 10^-4 emu/mol and the saturating low-field M of LuAlGe (about 10^-3 Bohr magnetons) fit dilute impurities; the wording is hedged.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,e,h
- **Summary:** Hedged and consistent with the small saturating M(H) in LuAlGe.

### B-03: Non-magnetic MR

**Check.** Read 0.35 and 0.23-0.24 at 55 kOe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,g
- **Summary:** Both values match the plots.

### B-04: Onsager areas

**Claim (verbatim).** "represent cross sections of 3.4×10−3 Å−2 and 2.6×10−3 Å−2" (Sec. 3.2.1, below Eq. 1)

**Internal evidence.** S = 2 pi e F / hbar. F = 354 T: 2 pi (1.602e-19 C)(354 T)/(1.0546e-34 J s) = 3.38e18 m^-2 = 3.4e-2 A^-2. F = 272 T: 2.6e-2 A^-2. The paper's figures are 10 times smaller. Its fractions 1.9 % and 1.4 % are consistent with the correct areas: the conventional-cell rectangle (2 pi/a)(2 pi/c) is 1.69 A^-2, giving 2.0 %; for k_x-k_y, twice (2 pi/a)(2 pi/b) (C-centring) is 1.87 A^-2, giving 1.4 %. So this is a power-of-ten error in the quoted areas only.

**Literature.** Onsager relation is standard (not separately cited).

**Alternatives.** None: arithmetic.

**Standard practice.** P-11.

**Strongest reading.** Areas are 3.4e-2 and 2.6e-2 A^-2; the pockets are still small (about 2 %).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 4c,d
- **Would settle it:** Recalculation from Eq. 1.
- **Summary:** Eq. 1 gives areas ten times larger.

### B-05: dHvA observed

**Claim (verbatim).** "The field dependent magnetization measurements on non-moment bearing YAlGe show clear de Haas–van Alphen oscillations" (Abstract; Figs. 3d, 4)

**Internal evidence.** Fig. 4a,b show many periods in 1/H between 4.3 and 5.5 T with point density adequate for 354 T (period 0.0028 T^-1); Fig. 4c,d show single peaks. Fig. 3d shows the onset near 40 kOe.

**Literature.** No citation needed.

**Alternatives.** Instrumental periodicity would not be periodic in 1/H with different frequencies for two orientations, and LuAlGe shows none.

**Standard practice.** P-4, P-6: third-order polynomial background is stated.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Periodic in 1/H with one sharp FFT peak in each of two orientations.

### B-06: Small mobile pockets

**Claim (verbatim).** "indicating the Fermi surface includes small, high mobility pockets" (Abstract; Sec. 5)

**Internal evidence.** Frequencies give about 2 % of the relevant zone cross-section (see B-04). Oscillations visible from about 4 T mean omega_c tau = mu B is not far below 1, so mu of order 10^3 cm^2/Vs or more (order of magnitude). No Dingle analysis gives a number.

**Literature.** Standard dHvA reasoning (from recollection).

**Alternatives.** Impurity-phase pockets: unlikely to give orientation-dependent sharp frequencies.

**Standard practice.** P-15: a Dingle temperature would be normal for a quantified mobility; the claim is qualitative.

**Strongest reading.** As written, qualitatively.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** 354 and 272 T imply about 2 % of the zone; oscillations near 4 T imply fairly high mobility.

### B-07: Low mass

**Claim (verbatim).** "are both consistent with small, low mass pockets" (Sec. 3.2.1)

**Internal evidence.** A frequency fixes the area, not the mass. Only T = 2 K is shown. The Lifshitz-Kosevich factor X/sinh X with X = 14.69 (m*/m_e) T/B at 2 K and 5 T is X = 5.9 m*/m_e: 0.32 at 0.5 m_e, 0.03 at 1 m_e. Visibility therefore only loosely suggests m* below about m_e.

**Literature.** Standard Lifshitz-Kosevich formula (from recollection).

**Alternatives.** A mass near m_e with very low scattering.

**Standard practice.** P-15: temperature dependence of the amplitude.

**Strongest reading.** The pockets are small; a mass much above m_e is unlikely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.1, Fig. 4
- **Would settle it:** FFT amplitude versus temperature.
- **Summary:** Size follows from the frequencies; no effective mass was measured.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
