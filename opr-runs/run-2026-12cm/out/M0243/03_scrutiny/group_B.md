# Phase 3: Group B, Fatigue data

### B-01: Superior mid-R notched fatigue of Ti-407

**Claim (verbatim).** "the notched (Kt = 1.92) mid-R (0.5) high cycle fatigue performance of Ti-407 (containing 0.85% Al) is found to be superior to that of Ti-6Al-4V despite its much lower yield strength." (Abstract; Sec. 3.1, Tables 2 and 3)

**Internal evidence.** Table 3 has five R=0.5 results for Ti-407 (816-986 MPa peak, 0.4-8.8 million cycles) and two for Ti-64 (768 and 816 MPa). The most direct comparison is at 816 MPa, single load level: 8.8 million cycles for Ti-407 and 1.4 million for Ti-64, one specimen each. All Ti-407 results lie at stresses equal to or higher than the Ti-64 ones. No runouts, scatter or uncertainty are reported.

**Literature.** Gao et al. [C-001], abstract only, tested Ti-6Al-4V notches at R=0.5 and 912 MPa peak notch-root stress and report 5.6 million cycles in hard-oriented and 58.6 million in soft-oriented macrozones. That is above the stress at which the Ti-64 here failed (816 MPa, 1.4 million cycles) with a longer life, and those lives are also no shorter than those of the Ti-407 here near that stress (924 MPa: 2.9 million, step; 4.5 million, fresh). The geometry is reported to be Kt=1.92 by the present paper (Sec. 1). Davey et al. [C-002], abstract only, report higher HCF endurance strength of Ti-407 than of a Ti-6Al-4V processed to a similar microstructure.

**Alternatives.** The gap may come partly from this particular Ti-64 forging or cutting orientation (macrozone orientation changes life tenfold in [C-001]), from grain size, or from composition other than Al. None is excluded.

**Standard practice.** Staircase estimates of a fatigue strength use several specimens per condition and report scatter (P-1, P-8). The claim needs replication; a full S-N curve would be good to have.

**Defence.** The authors compare two particular forgings, list every result, and cite [26] for plain fatigue. That supports the ranking for these products, not for Ti-6Al-4V in general, which is how the abstract words it.

**Strongest reading.** In these two products, Ti-407 reached higher stresses at R=0.5 than Ti-64 (fresh specimens: 4.5-8.8 million cycles at 816-924 MPa, against 1.4 million at 816 MPa).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 3; C-001
- **Would settle it:** Replicated single-level R=0.5 tests of both forgings at common stresses, with runouts, and orientation controlled relative to the macrozones.
- **Summary:** Holds for the two forgings tested, on very few specimens; another Ti-6Al-4V notch study at the same R and Kt reports longer lives than this Ti-64.

### B-02: Net-section strengths 460 and 375 MPa

**Claim (verbatim).** "the net section strength at 106 cyclic life is 460 MPa, 70% of the yield stress of 640 MPa, compared to 375 MPa in Ti-64, 40% of the yield stress of 970 MPa" (Abstract; Sec. 3.1, Table 2)

**Internal evidence.** 881/1.92 = 459 MPa and 720/1.92 = 375 MPa; 459/640 = 72%, 375/970 = 39%. These are the 10^7-cycle values of Sec. 3.1, Table 2 and Fig. 3, so '106' in the abstract is wrong. Table 2 gives two Ti-407 values, 926 and 881 MPa (482 and 459 MPa net); the headline uses the lower. Both are reproduced by s = s_prev + ds*N/10^7 from the two Ti-407 step tests (924 MPa, 2.9 million; 986 MPa, 0.4 million) with ds about 61 MPa: 924 - 61*0.71 = 881, 986 - 61*0.96 = 927. But the Ti-407 single-level specimens failed before 10^7 cycles at 816 MPa (8.8 million), 864 (5.0) and 924 (4.5), that is at 425-481 MPa net. So fresh specimens do not support a 10^7 strength of 459 MPa; they indicate a value at or below about 425 MPa (66% of yield). The Ti-64 value of 720 MPa comes from one step test that failed 0.1 million cycles into the 768 MPa block: 768 - 48*0.99 = 720, so it is in effect the previous runout level.

**Literature.** Nicholas's staircase book [22] was not opened; the interpolation formula is reconstructed from the tables.

**Alternatives.** The step-to-fresh difference may be specimen scatter, or an effect of the earlier load blocks (coaxing, or notch-root residual stress after local yield). The paper does not test which.

**Standard practice.** A fatigue strength normally comes from several specimens with runouts, and step results are checked against single-level ones (P-3, P-8). The claim needs that check, since the two disagree.

**Defence.** The authors followed a published step method [22] and list the fresh results. With one specimen per level, scatter could explain the gap, but then the interpolated values are not established either; the text does not discuss it.

**Strongest reading.** Step-loaded Ti-407 specimens reached R=0.5 interpolated strengths of about 460-480 MPa net; single-level Ti-407 specimens failed at 425-480 MPa net in 4.5-9 million cycles. The Ti-407 to Ti-64 ordering survives.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; paper: Table 2; paper: Table 3
- **Would settle it:** Single-level tests to 10^7 cycles below 816 MPa (Ti-407) and around 720 MPa (Ti-64), with a staircase on fresh specimens.
- **Summary:** The values are 10^7-cycle step-test interpolations, not 10^6; fresh Ti-407 specimens failed below 10^7 cycles at lower stresses.

### B-03: Sustains more than 880 MPa, above yield

**Claim (verbatim).** "Ti-407 could sustain nominal notch root stresses at R=0.5 (in excess of 880 MPa) that exceeded the alloy yield stress by a substantial margin, and exceeded those that Ti-64 could sustain (720 MPa)" (Conclusion 1)

**Internal evidence.** Table 3: fresh Ti-407 specimens at 816, 864 and 924 MPa all failed between 4.5 and 8.8 million cycles. The value above 880 MPa rests on two step-loaded specimens. It is Kt times the net stress; with yield at 640 MPa and a maximum engineering stress of about 735 MPa (Fig. 2; true stress about 800 MPa) the notch root cannot carry 880 MPa as an actual uniaxial stress without constraint hardening. Sec. 3.1 states that some relaxation is expected, and the conclusion says 'nominal'. Ordering against Ti-64 holds (B-01).

**Literature.** None needed.

**Alternatives.** Local yield on the first cycle leaves compressive residual stress and lowers the local mean stress, so the local R is not 0.5 and the nominal value overstates what the material sustains.

**Standard practice.** An elastic-plastic notch analysis would give local stress and strain (P-4); optional for a nominal comparison, needed for the statement about exceeding yield.

**Defence.** The paper says "nominal" and expects relaxation, and fresh specimens did last millions of cycles at 864-924 MPa. That answers the above-yield wording in part, not the gap between step and fresh results against a 10^7 strength.

**Strongest reading.** Step-loaded Ti-407 notched specimens reached nominal elastic peak stresses of about 880-930 MPa, above those of Ti-64.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 3; paper: Fig. 2
- **Would settle it:** Single-level runouts above 880 MPa, or an elastic-plastic notch-root analysis.
- **Summary:** Only step-loaded specimens reached these levels; fresh ones failed below 10^7 cycles at 816-924 MPa, and the figure is an elastic nominal stress.

### B-04: Better at all R except R = 1

**Claim (verbatim).** "Ti-407 outperforms Ti-64 in notch fatigue (all R except R = 1)." (Sec. 3.1, Table 2)

**Internal evidence.** R=-1: 562 against 383 MPa. R=0.5: 881-926 against 720 MPa. R=0.05: 624 against 590 MPa, 6% apart, from one Ti-407 step test (678 MPa, 1.3 million) and one Ti-64 step test (600, 6.0 million); a single-level Ti-64 result at 615 MPa (2.3 million cycles) is marked in Table 3 as collected with the geometry of [13], and Fig. 3 attributes one point to [13]. A 6% difference from one specimen each is within ordinary HCF scatter (judgement).

**Literature.** Davey et al. [C-002] agree in direction for unnotched HCF.

**Alternatives.** Scatter alone for the R=0.05 pair.

**Standard practice.** Replication. (Checklist: P-1, P-8.)

**Strongest reading.** Ti-407 did better at R=-1 and R=0.5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 3
- **Would settle it:** Several specimens per alloy at R=0.05.
- **Summary:** Clear at R = -1 and 0.5 on few specimens; at R = 0.05 the 624 against 590 MPa difference is not resolved.

### B-05: 74% of yield at R = 0.05

**Claim (verbatim).** "At R = 0.05, the fatigue strength of Ti-64 is 74% of the yield strength" (Sec. 3.1)

**Internal evidence.** Table 2 gives 590 MPa at R=0.05 and Table 1 a yield of 970 MPa: 61%. 720/970 = 74% is the R=0.5 entry. The sentence then compares it with Ti-407 at R=0.5 (140%), so the intended comparison appears to be at R=0.5.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Arithmetic check. (Checklist: P-2.)

**Strongest reading.** At R=0.5 the Ti-64 nominal strength is 74% of yield.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; paper: Table 1
- **Would settle it:** Correcting the R value in the sentence.
- **Summary:** 590/970 is 61%; 74% is the R = 0.5 value (720/970).

### B-06: Range-mean dip less apparent in Ti-407

**Claim (verbatim).** "this dip is much less apparent in Ti-407." (Sec. 3.1)

**Internal evidence.** Goodman line with notch values: peak P at R=0.5 satisfies (P/4)/Sa + (3P/4)/UTS = 1, with Sa the R=-1 value and UTS the R=1 value. Ti-407 (562, 1689): P = 1125 MPa; observed 881-926 gives 0.78-0.82. Ti-64 (383, 2283): P = 1019 MPa; observed 720 gives 0.71. With the single-level Ti-407 failure at 816 MPa the ratio is at most 0.73, the same as Ti-64 within the data. No Goodman line is drawn in the paper.

**Literature.** Oberwinkler [27] was not opened.

**Alternatives.** Scatter of single specimens; step-loading history.

**Standard practice.** A plotted Goodman or Haigh line with replicated points. (Checklist: P-3.)

**Strongest reading.** Both alloys fall below a Goodman line at R=0.5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Table 3
- **Would settle it:** Haigh diagram with replicated single-level data at R = -1 and 0.5.
- **Summary:** A Goodman estimate from the paper's own values gives similar dips once single-level Ti-407 data are used.

### B-07: Fig. 3 shows 10^7-cycle strengths

**Claim (verbatim).** "The range-mean diagram for a 107 cycles-to-run-out fatigue strength from the samples tested is shown in Fig. 3." (Sec. 3.1, Fig. 3)

**Internal evidence.** Read from Fig. 3 at 400 dpi: at R=-1 points at ranges 1160, 1000 and 800 MPa, which are twice the Table 3 failure peaks 580, 500 and 400, not twice the Table 2 strengths 562 and 383. At R=0.5 the points correspond to the failure peaks 768, 816, 864, 924 and 986. The R=1 points read about 1655 and 2210 MPa (each +/-20) against 1689 and 2283 in Table 2. The y axis is labelled 'Alternating' but is the peak-to-minimum range, as the label also says.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** The plotted quantity should match the caption. (Checklist: P-2.)

**Strongest reading.** Fig. 3 shows the stresses at which the listed specimens failed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Table 3; paper: Table 2
- **Would settle it:** Re-plotting Table 2 values, or relabelling the figure as failure data.
- **Summary:** Fig. 3 plots individual failure stresses of Table 3, not the interpolated strengths of Table 2.

### B-08: Notch-root stress relaxation expected

**Check.** An elastic peak of 881 MPa against a 640 MPa yield requires local plasticity. The stated test duration of 31 h for 10^7 cycles does not follow from 80 Hz, which gives 34.7 h (see the synthesis, minor points); it does not affect the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.1; paper: Fig. 2
- **Summary:** A nominal elastic peak above yield must relax or redistribute.

### B-09: Consistent with Davey et al.

**Check.** The abstract [C-002] says Ti-407 shows superior HCF endurance strength despite lower tensile and yield strength, against a Ti-6Al-4V of similar but non-standard microstructure. The full text was not reachable, so test type and run-out count are unchecked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** The abstract of [26] reports higher HCF endurance strength of Ti-407 than of Ti-6Al-4V.

### B-10: Macrozone notch debit of an order of magnitude

**Check.** 58.6/5.6 = 10.5 [C-001, abstract]. The reduction is relative to a soft-oriented macrozone at the notch.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The abstract reports 5.6 against 58.6 million cycles for hard and soft macrozones.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
