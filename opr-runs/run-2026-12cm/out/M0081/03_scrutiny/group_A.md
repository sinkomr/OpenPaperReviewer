# Phase 3: Group A, Optical-tweezer measurement

### A-01: Separation force rises with IPS

**Claim (verbatim).** "The force needed to separate the two cells grows with the Percoll concentration [Fig. 3B]" (p. 4, Fig. 3B)

**Internal evidence.** Fig. 3C shows the first peak rising from about 1.3 to 4.4 pN between IPS 25 and 50% (read, +-0.1 pN). Fig. 3B shows later forces of 3-5.4 pN at all concentrations, and Methods says cells "could not be fully disaggregated in all cases", so the quantity that rises is the first peak, not the force to separate the pair.

**Literature.** No outside source needed for the trend.

**Alternatives.** Trap stiffness drift between sessions would scale all forces; calibration before every set is stated (P-5).

**Standard practice.** Number of doublets, curves and donors per IPS is not stated (P-18). (P-3, P-18)

**Strongest reading.** The first force maximum grows with IPS from 25 to 50%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B-C
- **Would settle it:** Report the number of doublets and donors per concentration and the force at which each pair finally separated.
- **Summary:** The first force peak rises over IPS 25-50%; full separation force was not measured and counts are not given.

### A-02: Two peaks, the second independent of IPS

**Claim (verbatim).** "The second one, at larger extension, originates from bridging by mobile membrane bonds; its height stays constant as the Percoll concentration increases." (p. 4, Fig. 3B)

**Internal evidence.** Only smoothed curves and a point cloud are shown. The later part of the curves has several maxima between about 3 and 5.4 pN (Fig. 3B), no second-peak heights are tabulated, and Methods says the second peak "was not always recorded completely".

**Literature.** A bridging contribution to disaggregation is reported for simulations compared with tweezer data [C-003], abstract only.

**Alternatives.** Cell and membrane stretching at L/L0 above 1.4, or the approach to the trap escape force, would give forces that do not depend on depletant concentration; nothing excludes either.

**Standard practice.** A second-peak height per concentration with uncertainty would be expected. (P-7, P-9)

**Strongest reading.** Forces at large extension show no clear ordering with IPS.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3B; Methods, Optical tweezer force measurements
- **Would settle it:** Tabulate second-peak heights with uncertainties from fully separated pairs.
- **Summary:** Later-extension forces are not quantified and were not always recorded completely.

### A-03: Attribution of the peaks to depletion and bridging

**Claim (verbatim).** "We build the aggregation potential from the first peak alone, and we state this as a working hypothesis." (p. 4)

**Internal evidence.** The argument is that the first peak grows with IPS and the second does not. No measurement without Percoll is shown, and no bridging agent is identified for washed cells in PBS and Percoll.

**Literature.** [C-003] (abstract) finds disaggregation involves both depletion and bridging, so the split between peaks is not established by it.

**Alternatives.** Elastic deformation of the cell pair and bead attachment under load also give a first maximum whose height follows the adhesion strength.

**Standard practice.** A PBS-only control and a second depletant would test the assignment (P-6). (P-7)

**Strongest reading.** The first peak is a concentration-dependent part of the adhesive response.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002; C-003
- **Would settle it:** Repeat the pull in PBS without Percoll and with video-measured contact area.
- **Summary:** Stated as a hypothesis; the assignment of the first peak to depletion alone is not tested.

### A-04: Linear force law

**Check.** A least-squares refit of the six points read from Fig. 3C (1.3, 1.6, 2.65, 3.1, 3.5, 4.4 pN) gives 0.124 pN per percent and -1.88 pN. The linear form holds over IPS 25-50%; it crosses zero near IPS 15, so it is not a law outside the fitted range (see A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3C
- **Summary:** A refit of six read points gives slope 0.124 and intercept -1.88, as stated.

### A-05: Extrapolation above IPS 50%

**Claim (verbatim).** "The force was therefore measured up to IPS 50% and extrapolated to the concentrations at which bands form, IPS 60 to 90%" (p. 4, Fig. 3C)

**Internal evidence.** Disclosed in text and caption. All seven conditions classed as banding use extrapolated W_tw, so the onset between IPS 50 and 60 sits where no force was measured.

**Literature.** AFM data with dextran show adhesion that rises and then falls with depletant concentration [C-002], so linearity is not guaranteed for a depletant.

**Alternatives.** Saturation or softening above IPS 50% would move the higher-concentration energies.

**Standard practice.** Extrapolating a six-point fit over twice its range needs a stated model; only the confidence band of the line is given. (P-4, P-10)

**Strongest reading.** Forces above IPS 50% are a linear extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C; C-002
- **Would settle it:** Measure above IPS 50% with a stiffer trap or with AFM or micropipette.
- **Summary:** Disclosed, but every banding condition depends on the extrapolated values and depletion energy need not stay linear.

### A-06: Bond depth of the cell pair

**Claim (verbatim).** "Here, we combine optical-tweezers disaggregation experiments, which quantify the depth Wtw of the pair bond" (Abstract; p. 4; Methods p. 10)

**Internal evidence.** W_tw is the integral of the averaged force from the first minimum inward (Eq. 16), over "the imposed displacement of the moving trap". Three things separate this from a bond depth. (1) The cells have not separated at that limit: force rises again to 3-5.4 pN and full disaggregation was not always reached. (2) Trap displacement includes bead lag (dx = F/k) and stretching of both cells (L/L0 up to 1.2 at the first peak, up to 2 later), so the integral contains elastic and dissipated work and is not a function of cell separation. (3) W_tw = l_w F_peak with one l_w = 1.13 um for all concentrations by construction, so it carries no information beyond F_peak. Numbers: 0.123 x 87 - 1.85 = 8.85 pN; x 1.13 um = 10.0 aJ, matching the paper. The 10.0 aJ value is extrapolated; measured conditions span about 1.4 to 4.9 aJ.

**Literature.** AFM single-cell force spectroscopy integrates the retraction curve until the cells are no longer in contact and notes that cells stay attached over large withdrawal distances [C-002]. Its dextran energy densities, about 5 to 22 uJ/m^2 over 50.24 um^2, correspond to about 250 to 1100 aJ. Depletant and method differ, so this shows the scale such measurements reach, not the Percoll value.

**Alternatives.** The first maximum may be the onset of cell deformation or partial peeling; nothing distinguishes this from crossing a potential well. A depletion range is set by the depletant size (tens of nanometres for Percoll particles of about 20 nm radius), far below l_w = 1.13 um.

**Standard practice.** Force spectroscopy normally integrates to full separation, subtracts compliance and checks pulling-rate dependence; [C-002] reports a rate dependence. None is shown here (P-22). (P-22, P-23, P-14)

**Strongest reading.** The trap does a work of order attojoules up to the first force minimum; this is a lower-bound-like work scale for the first stage of peeling, not an established pair potential depth.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods, Optical tweezer force measurements; Fig. 3B; C-002
- **Would settle it:** Pull pairs to complete separation, record cell-cell contact area or separation by video, and repeat at two pulling rates.
- **Summary:** The integral stops at the first force minimum, with the cells still attached, over trap displacement; it is not shown to be the pair bond depth.

### A-07: Bond far above thermal energy

**Claim (verbatim).** "Hence, the bond is three orders of magnitude deeper than the thermal energy over the whole range of experimental conditions." (p. 4)

**Internal evidence.** k_BT at 293 K is 4.05e-21 J. 1.4 aJ is 3.5e2 k_BT and 10.0 aJ is 2.5e3 k_BT.

**Literature.** Depletion adhesion energies of RBC pairs measured by AFM are also far above k_BT [C-002].

**Alternatives.** Trap compliance could inflate the number, but an error of a factor of ten still leaves it far above k_BT.

**Standard practice.** No uncertainty on W_tw is given. (P-14)

**Strongest reading.** The adhesion holding a pair is far above k_BT; "three orders" is a rounding of 2.5 to 3.4 orders.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002
- **Summary:** Even the measured first-stage work is hundreds of k_BT, and separation can only need more.

## Group A summary

- Verdicts: 2 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06
- Registry changes made in this phase: none
