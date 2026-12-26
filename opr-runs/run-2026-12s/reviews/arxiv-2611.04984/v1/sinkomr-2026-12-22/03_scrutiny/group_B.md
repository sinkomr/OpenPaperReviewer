# Group B: Magnetism

### B-01: Rise in chi below 350 K

**Check.** Fig. 2a shows chi rising from about 1e-2 at 350 K to 8.2e-2 cm3/mol at 2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Directly shown.

### B-02: No FM ground state

**Check.** The saturating part is about 0.43-0.45 muB/f.u., no more than the 0.49 muB expected from the refined Mn5Ge3 fraction [C-008], so the main phase carries no sizeable ordered FM moment. A very weak (below about 0.1 muB/f.u.) moment cannot be excluded at this accuracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Sec. 3.1; C-008
- **Summary:** Measured moment is accounted for by the impurity.

### B-03: Impurity origin of the rise

**Check.** Mn5Ge3 orders near 295-298 K [C-008, C-009], where chi rises, and its moment accounts for the magnitude (A-02). The paper words this as likely.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-008; C-009
- **Summary:** Onset temperature and magnitude match Mn5Ge3.

### B-04: High-field slopes as intrinsic susceptibility

**Claim (verbatim).** See registry: "Since FM contributions typically saturate at high fields ... the high-field slopes provide the intrinsic susceptibility χint"

**Internal evidence.** At 2-100 K, M(H) is linear above about 3 T. At 300 K it is visibly curved: from the marker positions in Fig. 2b, dM/dH is 0.026 muB/T between 2 and 4 T, 0.017 between 4 and 6 T and 0.013 between 6 and 8 T, so the slope halves and has not reached a constant. 300 K is at the Curie temperature of Mn5Ge3 (295-298 K [C-008, C-009]); 350 K is just above it, where the impurity's paramagnetic response is large and linear in field. A least-squares line through the 300 K points above 3 T gives 9.2e-3 cm3/mol and above 2 T 1.02e-2, against about 8.5e-3 plotted. The caption states a fit range above 2 T, the text above 3 T.

**Literature.** The BaMn2As2 study [C-002] used this procedure with MnAs impurity after checking that M(H) was linear above saturation.

**Alternatives.** The slopes at 300 and 350 K contain Mn5Ge3 magnetization. At all temperatures they also contain any high-field susceptibility of the impurity itself, so they are upper estimates for the main phase.

**Standard practice.** A fit-range test and an Arrott or two-component analysis (P-5, P-9).

**Authors' reply considered.** Sec. 3.2 says ferromagnetic contributions typically saturate above about 1 T, but the same section says the impurity begins to saturate only for T ≤ 275 K, which does not cover the 300 and 350 K slopes.

**Strongest reading.** Below about 100 K the slopes, near 2e-3 cm3/mol, give the approximate intrinsic-plus-residual susceptibility. At 300 and 350 K they do not isolate the main phase.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. 2a caption; C-002; C-008; C-009
- **Would settle it:** An impurity-free sample, or M(H) to higher field above TC of Mn5Ge3 with the impurity term modelled.
- **Summary:** The method holds at low T but fails at 300-350 K, where the impurity is not saturated.

### B-05: chi_int much less than chi up to 275 K

**Check.** chi_int is plotted only at 2, 20, 100, 300 and 350 K; there is no value at 275 K. The solid line in Fig. 2a is a guide to the eye. At 100 K and below the inequality holds by a factor of about 40; at 300 K chi_int (8.5e-3) is below chi (about 2.7e-2) by a factor of about 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** chi_int at intermediate temperatures, or remove the 275 K boundary.
- **Summary:** Holds at measured points up to 100 K; the 275 K boundary has no data.

### B-06: Decrease of chi_int as AFM evidence

**Claim (verbatim).** See registry: "χint exhibits a decrease with decreasing temperature which is consistent with the hypothesis that SrMn2Ge2 is an AFM with TN > 350 K"

**Internal evidence.** The whole decrease lies between 300 K (8.5e-3) and 100 K (2.1e-3). From 100 to 2 K the values are 2.1, about 1.8 and 2.1e-3, flat within reading error. The two high points are the ones that B-04 shows to contain unsaturated or paramagnetic Mn5Ge3.

**Literature.** A collinear AFM powder well below TN has a susceptibility that falls on cooling; the flat 2-100 K values are compatible with TN much above 100 K but carry no information on 350 K.

**Alternatives.** Impurity magnetization that vanishes on ordering and saturating gives the same apparent decrease.

**Standard practice.** Slopes free of the impurity, or measurements well above 300 K (P-9).

**Strongest reading.** The data do not show a temperature dependence of the main-phase susceptibility that bears on AFM order.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2a; paper: Fig. 2b; C-008
- **Would settle it:** chi(T) to 700 K or more on a sample free of Mn5Ge3.
- **Summary:** The apparent decrease comes from the two temperatures where the impurity contaminates the slope.

### B-07: chi_int(2 K) compared with BaMn2Pn2

**Check.** For BaMn2As2 crystals chi_ab is 1.5e-3 and chi_c about 0.2e-3 cm3/mol at 2 K (ratio 7.5) [C-002], a powder average near 1.1e-3. 2.1e-3 is the same order, about twice as large. The other pnictides were not checked. A value of this size does not by itself identify AFM order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; C-002
- **Would settle it:** State the compared values.
- **Summary:** Same order of magnitude; about twice the BaMn2As2 powder average.

### B-08: AFM ground state with TN above 350 K

**Claim (verbatim).** See registry: "Magnetic susceptibility measurements suggest an antiferromagnetic ground state with a high Neél temperature TN > 350 K"

**Internal evidence.** No transition is seen in Cp to 300 K or in chi to 350 K, but chi is dominated by the impurity (B-03) and the slope evidence fails (B-06). Table 2 puts AFM-G lowest, by 0.14 eV/f.u. below the next tested order. The conclusion says high-temperature and neutron measurements are needed.

**Literature.** CaMn2Ge2 orders antiferromagnetically at 670 K [C-010]; BaMn2As2 at 618 K [C-007]. An AFM state with a high TN is therefore a reasonable expectation by analogy. The G-type structure of the Ca and Ba germanides is from ref. 24, not opened [C-012].

**Alternatives.** A paramagnetic metal, a non-collinear or incommensurate order, or TN between measured temperatures hidden under the impurity signal. The weak FM moment is excluded (B-02); the others are not excluded by measurement.

**Standard practice.** Neutron diffraction or a local probe (Mossbauer is not available for Mn; 55Mn NMR or muSR) (P-4).

**Strongest reading.** An AFM ground state with high TN is consistent with the data and favoured by DFT and analogy. The susceptibility measurements themselves do not establish it or a lower bound of 350 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: Table 2; paper: Sec. 5; C-010
- **Would settle it:** Powder neutron diffraction at 300 K: magnetic Bragg intensity would show order and its type.
- **Summary:** AFM is plausible from DFT and analogy; the susceptibility data cannot show it or bound TN.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
