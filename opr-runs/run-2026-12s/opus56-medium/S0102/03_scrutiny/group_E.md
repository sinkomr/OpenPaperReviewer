# Group E: Muon sites and dipolar fields

### E-01: Two stable muon sites found

**Claim (verbatim).** "the algorithm identifies two stable muon stopping sites" (Sec. III, p. 9; Fig. 9)

**Internal evidence.** The Ho-compound sites (0.269, 0.356, 0.275) and (0.368, 0.272, 0.250) are 1.0 A apart by my calculation (a = 5.89, c = 14.5 A assumed, close to the known Gd cell). A site 0.025 c off the mirror plane also has its own mirror image 0.7 A away. Muon zero-point motion is of comparable extent, so these may be one site. No energy difference, barrier or occupation is given, and Fig. 9 plots an undefined 'stability index' whose relation to the 'localized potential minima' of its caption is not explained.

**Literature.** The MEOWN paper lists the same sites, but in its benchmark table the literature reference for both ruthenates is this paper [C-003], so neither validates the other. It also says the method is not meant to replace DFT+mu when hyperfine details matter. On LaFeAsO its second site gives 1011 G against 220 G in the literature.

**Alternatives.** A single oxygen-bound site; other sites missed by an electrostatic model.

**Standard practice.** P-11: DFT+mu, or agreement with a measured frequency.

**Strongest reading.** An electrostatic model gives candidate sites near oxygen. Two distinct, equally populated sites are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 9, Fig. 9; C-003
- **Would settle it:** A DFT+mu relaxation of both sites, with energies and the barrier between them.
- **Summary:** Two minima are reported about 1.0 A apart with no energies or barrier; the method's validation table cites this paper for these compounds.

### E-02: Saturation moments used

**Claim (verbatim).** "we calculated the dipolar fields for both scenarios using their respective saturation effective magnetic moments" (Sec. III, p. 9)

**Internal evidence.** Inputs: K1 with Ho 4.952 and Ru 0.524; K2 with Ho 4.127 and Ru 1.105; Gd 7.94 and Ru 1.7 Bohr magnetons. For Gd, 2 x sqrt(3.5 x 4.5) = 7.94 is the effective moment; the ordered saturation value is 2 x 3.5 = 7.0.

**Literature.** Table 1 of Ref. [18] gives exactly these Ho values at 8.1 K; at 1.5 K Ho is 5.856 (K1) and 4.920 (K2). Its text nevertheless calls the total Ho moment 'nearly saturated' at 8.1 K [C-001], which supports the paper's wording for the Ho compound in part.

**Alternatives.** None.

**Standard practice.** State the temperature of the moments used.

**Strongest reading.** Nearly saturated Ho moments were used. The fields apply to about 8 K; Ho-dominated values would be some 18-19 % larger at base temperature and the Gd ones about 12 % smaller. No conclusion depends on this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Sec. III, p. 9
- **Would settle it:** Recompute with the 1.5 K moments, and with 7.0 for Gd.
- **Summary:** The Ho inputs are 8.1 K moments, which Ref. [18] calls nearly saturated but which grow 18-19 % by 1.5 K; for Gd, 7.94 is the effective moment, not the 7.0 saturation value.

### E-03: Calculated fields agree with the Redfield field

**Claim (verbatim).** "providing excellent quantitative agreement with the dynamic root-mean-square local field" (Sec. III, p. 9)

**Internal evidence.** The agreement uses the Table I fields, which are inconsistent with Fig. 7 (D-05). Even with Table I, the values at 30, 50 and 60 K (1102, 842, 781 G) also lie within the calculated 776-1678 G, although the calculation is for the ordered moments near 8 K and no static order exists at 50-60 K. A range that also matches the paramagnet does not test the model.

**Literature.** Not needed.

**Alternatives.** Coincidence with a wide range.

**Standard practice.** Compare static with static fields, and fluctuating with fluctuating.

**Strongest reading.** Calculated static dipolar fields are of kilogauss order, which agrees with the missing signal and unresolved precession. No quantitative agreement with a measured field is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 9; Eq. (4), Table I, Fig. 7
- **Would settle it:** A corrected Redfield fit, and a direct measurement of the static field at a continuous source.
- **Summary:** The plotted Redfield data imply about 44-68 G at 5-10 K, not 1412-1488 G, and a static calculated field is not the quantity a fluctuating field measures.

### E-04: Calculations confirm coexisting domains as origin

**Claim (verbatim).** "confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites." (Abstract, p. 1; Sec. IV, p. 11)

**Internal evidence.** The calculation yields four discrete values. The experiment gives relaxation rates of a remnant signal, not a field distribution: the part of the signal that carries it is lost at early times (B-02, B-06). The calculation takes the K1 and K2 structures as input, so it cannot confirm that they coexist.

**Literature.** Coexistence below about 10 K is established by neutrons [C-001].

**Alternatives.** Several fields already arise in one phase from two sites and from the inequivalent members of one crystallographic orbit under the magnetic propagation vector.

**Standard practice.** P-11: test against a measured frequency.

**Strongest reading.** Given the neutron result, muons in Ba3HoRu2O9 below TN2 should experience several distinct kilogauss fields. That expectation is untested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 9; C-001
- **Would settle it:** Compare the four predicted frequencies (10.5, 17.3, 19.6, 22.7 MHz) with ZF spectra from a continuous source.
- **Summary:** Below TN2, two neutron-derived structures and two sites would give several different fields, but no field distribution is measured for this to confirm.

### E-05: K1 and K2 coexistence explains data up to 46 K

**Claim (verbatim).** "incomplete LF decoupling up to 46 K are direct microscopic consequences of muons sampling these coexisting" (Sec. III, p. 9)

**Internal evidence.** The paper itself places the coexistence 'below TN2' a few lines earlier on p. 9.

**Literature.** Ref. [18] refines K1 alone at 30 and 11.3 K and reports that K2 emerges below TN2 [C-001]. It also finds a Ho moment of only 1.04 Bohr magnetons at 30 K, about a fifth of the value used here.

**Alternatives.** Single-phase K1 order with fluctuating moments.

**Standard practice.** Match the model to the temperature of the data.

**Strongest reading.** Below about 10 K coexisting structures may contribute. Between 10 and 46 K they cannot.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Sec. III, p. 9
- **Would settle it:** Neutron data between 10 and 46 K showing K2, or restriction of the statement to T < TN2.
- **Summary:** Ref. [18] finds K2 only below TN2 of about 10 K, so between 10 and 46 K there is no K1-K2 coexistence for muons to sample.

### E-06: Gd field scale fits the Gaussian relaxation

**Claim (verbatim).** "aligns perfectly with the homogenous, quasi-static Gaussian relaxation observed experimentally in the Gd system." (Sec. III, p. 9)

**Internal evidence.** 3247.9 G x 0.01355 MHz/G = 44.0 MHz and 5095.2 G gives 69.1 MHz. Sigma of 0.133-0.262 per microsecond corresponds to 1.6-3.1 G. The scales differ by a factor of at least 1000. The two calculated fields also differ from each other by 57 %, which is not a narrow distribution.

**Literature.** ISIS resolves about 6 MHz [C-002]. The paper does not state the magnetic structure used for Gd. The MEOWN paper lists k = (0.5, 0, 0), the Ho compound's vector, for it, with no diffraction reference [C-003].

**Alternatives.** None needed.

**Standard practice.** P-5.

**Strongest reading.** Kilogauss fields agree with the loss of about 70 % of the signal, not with the Gaussian remnant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 9; Fig. 3d; C-002; C-003
- **Would settle it:** Give the magnetic structure assumed for Gd, and measure the ZF frequencies at a continuous source.
- **Summary:** Fields of 3.2 and 5.1 kG would precess at 44 and 69 MHz; the observed Gaussian width corresponds to 1.6-3 G.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
