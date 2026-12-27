# Phase 3: Group C, XMCD, sum rules and gate dependence

### C-01: Saturated Eu2+ spin moment

**Check.** 7 µB × 0.9 = 6.3 µB matches. Data are shown at 6 T only; no uncertainty or jj-mixing correction is quoted (Schumacher et al. quote a small correction for Eu2+ [C-002]). TFY yield effects also apply to this number (A-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; C-002
- **Summary:** Consistent with 7 µB and about 10% non-magnetic Eu3+.

### C-02: Origin of the Eu3+ fraction

**Check.** Fig. 5a supports a minor Eu3+ fraction. Nothing shown says which site or layer it occupies. Depth- or site-resolved spectroscopy would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The Eu3+ site is asserted; XAS cannot locate it.

### C-03: Measured XMCD integral is non-zero

**Check.** Fig. 5a shows p ≈ −0.64 and q ≈ −0.14 (integral drawn ×8). This gives 2q/(5p−3q) ≈ 0.10, matching the quoted ratio. It is a statement about the TFY signal only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The 6 T TFY integral ends clearly below zero.

### C-04: Large Eu2+ orbital moment

**Claim (verbatim).** "revealing a very unusual sizeable orbital contribution corresponding to a morb /mspin ratio up to 0.1 and a calculated morb =0.6 µB /Eu." (Sec. II.B, p.7; Fig. 5a)

**Internal evidence.** Arithmetic is consistent: γ = 2q/(5p−3q) = 0.28/(3.20−0.42) ≈ 0.10 and 0.10 × 6.4 ≈ 0.6 µB. The paper notes that the orbital sum rule should be taken with caution for Eu2+ but then treats the moment as real and models it. The measured line shape also departs from the Eu2+ multiplet calculation, including at M4 (Fig. 5a).

**Literature.** Fluorescence-yield integrals need not follow absorption; the decay is strongly polarization dependent for late rare earths [C-001]; the source does not say this for Eu2+ specifically. For 4f7 Eu measured in TEY the orbital moment was zero within error [C-002].

**Alternatives.** (i) Polarization-dependent fluorescence decay; (ii) background and integration limits; (iii) genuine 4f6 admixture. SI Note 4 treats Eu3+ only. Neither (i) nor a 20% 4f6 admixture (needed for 0.6 µB from µ=3|b|² µB) is excluded: the XAS shows about 10% Eu3+, attributed by the paper to another site.

**Standard practice.** An exceptional moment needs a second detection mode and an Eu2+ reference run through the same analysis (P-10, P-11).

**Strongest reading.** The TFY-detected Eu M4,5 dichroism has a non-zero integral. It is not shown to be an orbital moment.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Sec. II.B; C-001; C-002
- **Would settle it:** Same spectra in TEY or transmission, plus a TFY Eu2+ reference with identical analysis. A TEY q consistent with zero would falsify the moment.
- **Summary:** The only evidence is a TFY integral, for which the orbital sum rule is not established; no reference or TEY check.

### C-05: Ti orbital moment

**Check.** The integral in Fig. 5b is still changing near 466–470 eV, and no error or background test is given for 0.005 µB. An earlier study by an overlapping group on LAO/ETO/STO quotes about −0.05 µB/Ti, opposite to the field [C-005]; that is a different substrate, and the paper does not discuss the difference.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; C-005
- **Summary:** Integral is non-zero in Fig. 5b but its value has no uncertainty or baseline test.

### C-06: Remanent-state XMCD modulation

**Claim (verbatim).** "In the remnant (Vgate = 0) P↓ and P↑ states (Fig. 5c), a clear modulation of the XMCD spectra is observed" (Sec. II.B, p.7; Fig. 5c)

**Internal evidence.** Fig. 5c shows nearly equal M5 and M4 amplitudes in the two states. The visible differences are a shift of the M5 dip by about 0.2 eV and integrals that separate progressively from 1165 to 1190 eV, where there is no absorption feature. Pixel measurement of the P↓ integral: q/p ≈ 0.15 at 1165 eV and ≈ 0 at 1189 eV.

**Literature.** Not applicable.

**Alternatives.** Monochromator energy drift between scans; a residual baseline slope. Neither is addressed (SI Note 1 varies the pre-edge line, limits and cut-off). The M5 offset also appears between the ±80 V spectra (Fig. 5d), so random drift alone is unlikely.

**Standard practice.** Repeat switching and show XMCD differences reproduce, with the energy scale checked (P-9).

**Strongest reading.** The two remanent-state spectra differ in this measurement; how much of that is magnetism is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Several P↑/P↓ cycles with interleaved spectra and a simultaneous energy reference.
- **Summary:** Difference is mainly a small M5 energy offset and a slowly accumulating tail above the M4 edge; no repeats.

### C-07: Integral rises with gate, near zero in P-down

**Claim (verbatim).** "equivalently, the XMCD intensity in the P↑ state is higher than that in the P↓ state, where it is close to zero." (Sec. II.B, p.7; Fig. 5c,d)

**Internal evidence.** The sentence means the XMCD integral. Measured from Fig. 5d, 2q/(5p−3q) = 0.116 at +80 V, matching Fig. 5f, and ≈ 0.007 at −80 V. Evaluated at 1165 eV instead of 1189 eV the values are about 0.15 and 0.07. In SI Fig. S1 the −80 V integral is still rising at 1190 eV, and the plateau between M5 and M4 also slopes.

**Literature.** Not applicable.

**Alternatives.** A small positive baseline in one data set cancels its integral.

**Standard practice.** Show that q is flat above M4, or subtract and report a two-sided background (P-5).

**Defence.** SI Note 1 sets the upper limit above 1189 eV, where the plotted P↓ and −80 V integrals are indeed near zero. But they have not levelled off there, and Fig. 5f itself gives 0.035 (P↓) and 0.025 (−80 V), not zero.

**Strongest reading.** The +80 V integral is more negative than the −80 V one at either limit (difference about 0.08–0.11 in the ratio). 'Close to zero' is not robust.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d; SI Fig. S1
- **Would settle it:** XMCD integrals that reach a plateau, from data with a post-edge baseline constraint.
- **Summary:** The integrals differ, but the near-zero value depends on a drift above the M4 edge.

### C-08: Hysteresis loop of the Eu moments

**Claim (verbatim).** "A clear hysteresis loop is observed, demonstrating full modulation of the Eu2+ moments." (Sec. II.B, p.7; Fig. 5e,f)

**Internal evidence.** Fig. 5f: 0.095 and 0.035 at 0 V, bars about ±0.015. From the Fig. 5c integrals at 1189 eV (pixel reading, about ±0.01) P↑ gives about 0.06 and P↓ about 0.00, while Fig. 5f has 0.095 and 0.080 (P↑), 0.035 and 0.020 (P↓). The absolute values sit 0.02 to 0.04 low; the P↑−P↓ difference (about 0.06) agrees. For −80 V the Fig. 5d curve gives 0.007 against 0.025 plotted. One loop, one sample. 'Full modulation' is not defined.

**Literature.** Not applicable.

**Alternatives.** A baseline offset of about this size (the SI Fig. S1 pre-edge band alone spans roughly ±0.02 in the ratio at −80 V) could explain the mismatch; scan-to-scan variation of that size would also shape the loop.

**Standard practice.** At least two loops and a stated relation between the spectra shown and the points plotted (P-9).

**Defence.** The remanent contrast in Fig. 5c matches Fig. 5f, and Fig. 5f points come from averaged background fits (SI Note 1). This supports a remanent contrast in these data, not its reproducibility over cycles.

**Strongest reading.** The TFY integral ratio depends on gate history in one measured loop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c-f
- **Would settle it:** State which spectra give each point in Fig. 5f and repeat the loop.
- **Summary:** One loop of the TFY ratio; its remanent contrast agrees with Fig. 5c, the absolute values do not.

### C-09: Spin moment changes with gate

**Claim (verbatim).** "While the change in the spin moment at 0.5 T is of the order of a few percent" (Sec. II.B, p.7; Fig. 5e)

**Internal evidence.** Fig. 5e and SI Fig. S2 give 1.50 (+80 V) and 1.60 µB (−80 V), a 6% difference. Measured from Fig. 5d, |p| is about 9% larger at +80 V while 5p−3q is about 6% smaller, so the sum-rule spin difference comes from the −3q term.

**Literature.** TFY integrals need not equal absorption integrals [C-001].

**Alternatives.** Errors in q from baseline or yield effects move m_spin directly.

**Standard practice.** Show p, q and r separately for each point (P-2).

**Defence.** The claim is one of size, and the plotted sum-rule values do differ by a few percent (Fig. 5e, SI Fig. S2).

**Strongest reading.** The sum-rule spin value differs by about 6% between gate extremes; that this is a physical spin change is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d,e
- **Would settle it:** Tabulated p, q, r for all points and a TEY measurement.
- **Summary:** A few-percent change in the sum-rule value is shown; it comes from the -3q term, so a physical spin change is not isolated.

### C-10: Orbital moment varies by more than half

**Claim (verbatim).** "the orbital moment varies by up to more than 50%." (Sec. II.B, p.7; Fig. 5f, Fig. S2)

**Internal evidence.** SI Fig. S2 gives 0.039 µB at −80 V and 0.174 µB at +80 V, so the fitted values differ by far more than 50%. The conversion of q to a moment is the step C-04 does not establish.

**Literature.** See C-04 [C-001].

**Alternatives.** Gate-dependent yield or baseline effects.

**Standard practice.** As C-04.

**Strongest reading.** q/p from TFY varies strongly with gate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 5f; C-001
- **Would settle it:** As C-04.
- **Summary:** The variation is that of the TFY integral q, not shown to be an orbital moment.

### C-11: Integral null in P-down, finite in P-up

**Claim (verbatim).** "Actually, the XMCD-integral (q, in Fig. 5c) is almost null in the P↓, while it becomes clearly different from zero in the P↑ configuration." (Sec. II.B, p.7; Fig. 5c)

**Internal evidence.** Pixel measurement of Fig. 5c at 400 dpi: q/p at 1189 eV is 0.13 (P↑) and ≈0 (P↓); at 1165 eV it is 0.21 and 0.15. The contrast shrinks from 0.13 to 0.06 and neither is null.

**Literature.** Not applicable.

**Alternatives.** Baseline slope.

**Standard practice.** Show convergence with the upper limit (P-5).

**Defence.** At the upper limit the paper states (above 1189 eV, SI Note 1) the plotted P↓ integral is null, as written; it has not levelled off there, and Fig. 5f gives 0.02 to 0.035 for P↓.

**Strongest reading.** P↑ has the more negative integral; a null state is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** Integrals with a demonstrated plateau.
- **Summary:** True only at the 1189 eV upper limit; at 1165 eV both states have a sizeable integral.

### C-12: Higher-statistics points in Fig. 5e,f

**Claim (verbatim).** "Blue scatter data (P↑) and cyan scatter data (P↓) in (e) and (f) were acquired with higher statistics." (Fig. 5 caption, p.6)

**Internal evidence.** Fig. 5e: the loop gives m_spin ≈ 1.58 at 0 V on the branch labelled P↓ and 1.51 on the branch labelled P↑. By the caption the higher-statistics values are P↑ 1.60 and P↓ 1.53, the reverse. In Fig. 5f the same colours agree with the loop (blue 0.080 upper, cyan 0.020 lower). So either a caption, colour or label is wrong, or the higher-statistics data reverse the spin-moment result.

**Literature.** Not applicable.

**Alternatives.** Colour swap in one panel; a mislabelled branch.

**Standard practice.** Panels of one data set agree (P-8).

**Defence.** In Fig. 5f the two colours agree with the loop labels, and the orbital claims rest on that panel, so a colour or label slip in Fig. 5e is the likely reading. No headline conclusion depends on the two spin values.

**Strongest reading.** The higher-statistics points differ by about 0.07 µB and 0.06 in ratio; their assignment is unreliable.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5e,f, caption
- **Would settle it:** The spectra behind the two points with their polarization states.
- **Summary:** In Fig. 5e the blue (P↑) spin moment is 1.60 and cyan (P↓) 1.53, opposite to the loop labels in the same panel.

### C-13: Contrast larger under ±80 V

**Check.** Fig. 5d and S1 show the larger separation; pre-edge changes do not remove it. This is a statement about TFY integrals.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d, SI Fig. S1
- **Summary:** The ±80 V integrals separate clearly and survive the pre-edge variation.

### C-14: Non-volatile switching of the Eu2+ orbital moment

**Claim (verbatim).** "X-ray magnetic circular dichroism shows a polarization-controlled switching of the Eu2+ orbital magnetic moment" (Abstract; Sec. II.B)

**Internal evidence.** The spectral shape is nearly unchanged between states; the effect sits in the integral, which drifts above the M4 edge (C-07, C-11) and whose absolute 0 V values in Fig. 5c differ from Fig. 5f, though the contrast agrees (C-08). The +80/−80 V contrast is the most robust part.

**Literature.** FY integrals are not covered by exact sum rules [C-001]; Eu2+ in TEY gave zero orbital moment [C-002].

**Alternatives.** Gate- or field-dependent fluorescence decay (for example through the changing interfacial electric field and hybridization), baseline drift, energy drift. None is tested by measurement.

**Standard practice.** A second detection mode, a non-ferroelectric LAO/ETO/STO control under the same gate sequence, and repeated loops (P-3, P-9, P-10).

**Defence.** A state-independent yield error would cancel between states, and q changes far more than p, so a fixed distortion of an unchanged Eu2+ state does not explain the ±80 V difference. That supports a gate-dependent yield signal. It does not fix its meaning: gating changes the interfacial field and hybridization, which could change the decay, and no second detection mode or control separates the two.

**Strongest reading.** The Eu M4,5 TFY dichroism depends on gate history. An orbital-moment switching is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 5c-f; C-001; C-002
- **Would settle it:** TEY XMCD on the two remanent states over several cycles. Equal TEY integrals would falsify it.
- **Summary:** Rests on a TFY integral that is baseline sensitive and not validated as an orbital moment.

### C-15: Orbital signal at 0.1 T

**Check.** Data are shown at 0.5 T and 6 T only. The 0.1 T spectra and integrals would settle it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; SI
- **Summary:** No 0.1 T data appear in the text or SI.

### C-16: Origin of the error bars

**Check.** At +80 V Fig. S2 gives 2σ ≈ 0.005 µB (spin) and ≈0.002 µB (orbital), a ratio uncertainty near 0.002; Fig. 5 shows about ±0.023 µB and ±0.016. The plotted bars are the larger, so this does not inflate significance, but they are not the described quantity. Both orbital histograms are also labelled −80 V. Repeat-scan noise is in neither.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S2; Fig. 5e,f
- **Summary:** The 2σ widths in Fig. S2 are several times smaller than the Fig. 5e,f bars at +80 V.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 5 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-07, C-14
- Registry changes made in this phase: none
