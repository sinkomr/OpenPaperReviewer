# Group D: Optical pumping and mechanism

### D-01: pumping enhances the trion, fillings stay suppressed

**Claim (verbatim).** "the WSe2 positive trion signal is significantly enhanced and extends over a broader doping range with increasing pump power, while remaining strongly suppressed at integer and fractional correlated fillings (Fig. S9 [39])." (p. 8)

**Internal evidence.** Figs. 4(a,e), S9 (0.56-170.9 nW) and S7 (Device 2) show it. Fig. 4(d) rises from about 150 to 257 a.u. At the highest 633 nm and 660 nm powers in Fig. S11 the minima partly fill in.

**Literature.** Optical doping of hBN-separated bilayers is known [C-004].

**Alternatives.** Heating would reduce the features (Fig. S13), so it does not explain the rise.

**Standard practice.** Power series in two devices (P-11).

**Strongest reading.** As written over Fig. S9's range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The power series shows enhancement with minima at the fillings.

### D-02: effective hole density 1e10 to 1e11

**Claim (verbatim).** "yield effective photoinduced hole densities of order 1010 − 1011 cm−2 over the measured pump-power range (Fig. S10 [39])." (p. 8)

**Internal evidence.** Fig. S10(e) spans about 2.5e10 to 1.2e11. The calibration (S10(b)) has 0.092 a.u. at n = 0 and about 0.105 a.u. per 1e12 cm^-2, so 4.5e10 is a change of about 0.005 a.u., 5% of the offset. Only the 13.6 nW calibration is shown; no uncertainty. Plausibility (assumes 5% absorption in WSe2): 13.6 nW at 633 nm on a 1 um spot gives about 3e17 pairs cm^-2 s^-1, so 4.5e10 needs (efficiency x lifetime) near 0.15 us, possible given microsecond lifetimes [C-004, C-009].

**Literature.** Lifetimes as above.

**Alternatives.** Background drift or pump-induced line-shape change would move a value of this size.

**Standard practice.** Error bars and all calibrations (P-2).

**Strongest reading.** An order-of-magnitude figure, upper end more secure than lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S10
- **Would settle it:** the calibrations for all powers with baseline uncertainty.
- **Summary:** Order of magnitude only; sensitive to the baseline.

### D-03: density increases substantially with power

**Claim (verbatim).** "The overall effective hole density increases substantially with pump power, reaching values of order 1011 cm−2 at the higher pump powers." (SM Note 10)

**Internal evidence.** Fig. S10(e): 68 and 170 nW exceed 13.6 nW. But the 0 nW (probe only) points near 1/3 reach about 0.108e12, above every 13.6 nW point (maximum about 0.058e12). Elsewhere 0 nW sits at 0.025-0.04e12.

**Literature.** None.

**Alternatives.** Separate calibrations at each power, each with its own baseline, may cause the inversion (not stated).

**Standard practice.** Monotonicity checked or explained (P-10, P-12).

**Strongest reading.** It increases from 13.6 nW upward, and on average from 0 nW away from the 1/3 cluster.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S10(e)
- **Would settle it:** explanation of the 0 nW values near 1/3.
- **Summary:** Probe-only values near 1/3 exceed the 13.6 nW ones.

### D-04: enhancement needs WSe2 excitation

**Check.** Fig. S11 shows rise at 633 and 660 nm, decrease at 752 nm, no change at 810 nm. Absorbed power at each wavelength is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The four-wavelength series shows the stated pattern.

### D-05: filling positions unshifted

**Check.** Fig. S12 (0 and 37 nW) shows no visible shift in moiré or 2s features; shifts below a few percent of a filling would not be seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No shift visible at 37 nW.

### D-06: hot populations in WSe2

**Claim (verbatim).** "the enhancement arises from additional hot excitonic or electron-hole populations in the monolayer WSe2 by optical excitation, rather than from a change in the moiré filling assignment." (p. 8)

**Internal evidence.** Figs. S11 and S12 show it follows WSe2 absorption and not a filling shift. Nothing distinguishes hot from relaxed populations.

**Literature.** Exciton formation times [35-37] were not opened.

**Alternatives.** Relaxed excitons or carriers, dissociating at the spacer, give the same wavelength dependence.

**Standard practice.** Compare resonant pumping of the WSe2 1s line with above-gap pumping at equal absorbed power (P-15).

**Strongest reading.** It arises from optical excitation of WSe2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S11
- **Would settle it:** pump-energy dependence at fixed absorbed power including the 1s resonance.
- **Summary:** WSe2 excitation is shown; the "hot" qualifier is untested.

### D-07: electrons trapped at vacancy-like sites

**Claim (verbatim).** "Near zero electric field, electrons from light-generated hot excitonic or electron-hole populations are trapped by the vacancylike charge configurations in the moiré layer, while the remaining holes contribute to positive trion formation" (Abstract)

**Internal evidence.** Shown: holes in WSe2 (positive trion), filling-selective, enhanced by WSe2 excitation, weak in one 6 nm device. Not shown: where the electrons are. No moiré-layer signal tracks them (Fig. S12 reports no shift), no lifetime is measured, and hotness is untested.

**Literature.** Tüğen et al. [C-004] find that above-gap pumping of MoSe2/hBN/WSe2, with no moiré, transfers electrons to MoSe2 and leaves holes in WSe2, but at µW powers and spacers of at most 5 layers (MoSe2/WSe2).

**Alternatives.** (i) Ordinary photo-induced electron transfer from WSe2 into the MoSe2 conduction band, with rate or retention limited by moiré compressibility. The paper dismisses direct optical injection in one sentence (C-05) and draws the electrons as staying in WSe2 (Fig. 4(g)); neither is tested. (ii) Electron capture by hBN or interface traps, or slow contacts to WSe2, screened differently by the moiré state: argued against (Note 11), not tested on a moiré-free region. These would give much the same filling dependence.

**Standard practice.** Locate both charges; time-resolved pump-probe; moiré-free control on the same stack (P-4, P-15).

**Strongest reading.** Light leaves a filling-dependent hole population in WSe2, consistent with charge separation across the spacer that depends on the moiré layer's state. Trapping of hot electrons at vacancy-like sites is one hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Figs. S11-S15; C-004
- **Would settle it:** the moiré-layer electron number under pumping (or an interlayer-exciton signature), with the trion decay time against filling.
- **Summary:** The holes are seen; the electrons' location and origin are not.

### D-08: nonequilibrium hybrid response, not defects or hBN

**Claim (verbatim).** "These results support a nonequilibrium hybrid-layer response strongly coupled to the underlying correlated states of the moiré layer, rather than WSe2 defect trapping or hBN-related photodoping." (p. 9)

**Internal evidence.** Filling selectivity and wavelength dependence exclude a filling-independent photodoping; Note 11 argues that hBN or defect charging would not depend so strongly on exciting WSe2. The spacer argument rests on one 6 nm device (E-03, E-04).

**Literature.** As D-07.

**Alternatives.** Defect or hBN-trap charging whose rate follows moiré screening is coupled to the correlated states too; wavelength selectivity does not exclude it, since WSe2 absorption can feed traps.

**Standard practice.** A moiré-free region and decay dynamics (P-4, P-15).

**Strongest reading.** The response is tied to the moiré state; trap-mediated routes are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S11, S14, S16
- **Would settle it:** the same pumping on a WSe2 region over the same spacer without the moiré bilayer, or with hBN-only below.
- **Summary:** Moiré dependence is shown; trap-assisted charging is not excluded.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-07
- Registry changes made in this phase: none
