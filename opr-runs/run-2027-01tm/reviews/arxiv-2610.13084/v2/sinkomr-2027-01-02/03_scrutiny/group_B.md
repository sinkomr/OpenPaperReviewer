# Group B: Low-field magnetoresistance and the anomaly coefficient

### B-01: NLMR seen in all batches

**Claim (verbatim).** "A pronounced NLMR is observed across all sample batches." (Results, p. 5; Figs. 2A-C)

**Internal evidence.** Source data: B3-30 reaches -24 % (25 K, 14 T) but only -4.6 % at 2 K, where MR is +342 % at 14 T. B1-4 at 1.8 K stays within -3 % to +4 % below 9 T; its -18 % at 12.5 T is an oscillation minimum.

**Literature.** NLMR in Te is reported before [C-010], [C-011].

**Alternatives.** Quantum oscillations account for the largest dip in B1-4.

**Standard practice.** State the temperature and field range for each batch (P-8).

**Strongest reading.** Each batch shows negative longitudinal MR in part of the (B, T) range; B1-1 reaches -62 % at 45 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2A-C, 3A
- **Would settle it:** A table of peak negative MR per sample with field and temperature.
- **Summary:** All batches show negative MR somewhere, but not pronounced at all temperatures or fields.

### B-02: Current jetting and contact artefacts excluded

**Check.** A contact- and geometry-dependence test is the right control [C-007], [C-008]. Its data (Figs. S4, S5) could not be read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Figs. S4-S5 not available; C-008
- **Would settle it:** The missing supplementary item named above.
- **Summary:** The control data are only in the supplement, which was not read.

### B-03: Angle dependence supports the anomaly

**Check.** Fig. S6 could not be read. Angle sensitivity is also expected from current redistribution and from orbital magnetoresistance, so it would not be decisive alone [C-008].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 5, Fig. S6 not available
- **Would settle it:** The missing supplementary item named above.
- **Summary:** The angle data are only in the supplement, which was not read.

### B-04: C_W(T) follows the CME formula

**Claim (verbatim).** "the temperature evolution of Cw is well-described by the relation" (Results, pp. 5-6; Fig. 2E)

**Internal evidence.** Source data of Fig. 2E refitted with C_W = A/(T^2 + mu^2/(pi k_B)^2): B1-4 up to 25 K needs mu = 5 meV, B2-14 mu = 2 meV. At 50 K the plotted B1-4 curve is about twice the point and at 100 K about 60 times it. The paper puts the Weyl node near 0.2 eV below the band top, so mu measured from it would be about 165-198 meV, which gives C_W(100 K)/C_W(2 K) = 0.97; measured, 0.0006.

**Literature.** The formula, with mu the chemical potential relative to the Dirac point, is from the CME derivation [C-006].

**Alternatives.** A strongly temperature-dependent tau_v could give any C_W(T); then the fit tests nothing. Fit artefacts (B-07) are the other explanation.

**Standard practice.** Report mu, tau_v and v_F from the fit (P-3); none is given.

**Strongest reading.** Fitted C_W falls with temperature in both samples.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2E; C-006
- **Would settle it:** Fitted mu with uncertainty, compared with E_F minus the node energy, and tau_v(T) from an independent measurement.
- **Summary:** Following the data needs mu of a few meV, not the stated scale, and B1-4 departs strongly above 25 K.

### B-05: Relative MR of B1 is compressed by its small resistivity

**Claim (verbatim).** "the small zero-field resistivity (0) of the highly conductive B1 sample severely compresses its apparent MR amplitude" (Results, p. 6)

**Internal evidence.** Relative anomaly term is rho0 C_W B^2. B1-4: 0.70e-5 x 688 = 4.8e-3 T^-2; B2-14: 1.97e-5 x 122 = 2.4e-3; B3-30: 19.8e-5 x 46 = 9.1e-3. The small rho0 of B1 is already outweighed by its larger C_W, so B1-4 should show a larger relative NLMR than B2-14, yet its raw curve shows less.

**Literature.** No outside source needed.

**Alternatives.** The other terms of Eq. (1) cancel most of C_W B^2 in B1-4 (B-07).

**Standard practice.** Plot the anomaly term and the remaining terms separately.

**Strongest reading.** Relative MR depends on rho0 as well as on the added conductivity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2F, Figs. 2A-C
- **Would settle it:** Decomposition of each fit into its terms over the fitted window.
- **Summary:** With the paper's own C_W and rho0, B1-4 should show twice the relative MR of B2-14.

### B-06: C_W ordering holds with or without WAL terms

**Claim (verbatim).** "Cw(B1) > Cw(B2) > Cw(B3), which remains robust and independent of the inclusion or exclusion of the WAL/WL terms (Fig. S7)" (Results, p. 6)

**Internal evidence.** This review fitted sigma = C_W B^2 + sigma0 to the B1-4 1.8 K source data: C_W = -46, -12, -36, +73, +102 for windows 0-5, 0-9, 0-11, 0-12.5, 0-14 T, and about -25 for windows of 2.5 to 4 T. The dashed fits in Fig. 2B cover only about 0-3.8 T for B2-14, where its resistivity falls (a positive coefficient), so over matched low windows the order without WAL terms is B2 above B1, not below. Over 0-14 T, where B2-14 at 2 K ends above its zero-field resistivity, the stated order could hold. Fig. S7 was not read.

**Literature.** None needed.

**Alternatives.** Fig. S7 may use another window or sample.

**Standard practice.** State windows and show the ordering across them (P-2, P-6).

**Strongest reading.** The ordering may hold without WAL terms for the windows and samples used in Fig. S7; it is not independent of the window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, Fig. 2C, Fig. 2F
- **Would settle it:** Fig. S7 values with windows, and C_W versus window for all six samples.
- **Summary:** Without WAL terms the B1-4 coefficient is negative for windows up to 11 T, so the ordering depends on the window.

### B-07: C_W is larger nearer the Weyl node

**Claim (verbatim).** "The systemic enhancement of Cw as EF approaches the Weyl points establishes a definitive link between the NLMR and the microscopic Weyl physics" (Results, p. 6; Fig. 2F)

**Internal evidence.** (i) At B << Bc, Eq. (1) reduces to leading order to sigma0 + (C_W - gamma C_WAL) B^2, so C_W is separated from gamma C_WAL only by data near and above Bc and by the smaller B^2.5 term. (ii) B1-4 has no net NLMR below 9 T, while C_W = 688 alone would give -28 % at 9 T. (iii) The dashed fits in Figs. 2A-C show the windows: about 0-14 T for B1-4, 0-3.8 T for B2-14 and 0-2.5 T for B3-30. Refitting the B1-4 1.8 K source data (C_WAL, gamma >= 0, Bc <= 20 T) over 0-14 T reproduces the quoted value (C_W = 670 to 685, Bc 11 T). Windows ending at 5-11 T give about -10 to 260, and at 11.5-13.5 T about 1000 to 4700. The value therefore rests on the large oscillation minimum at 12.5 T and the recovery after it. Below 3.8 T, the B2-14 window, B1-4 changes by under 0.1 %. (iv) E_F - E_node is 165, 191, 198 meV for B1, B2, B3: a ratio of 1.2, or 1.4 in mu^-2, against C_W ratios of up to 15. (v) Two B1 samples differ by 2.6 (687, 266).

**Literature.** Ref. [C-011] reports an E_F dependence of C_W in Te in a lower density range, where chiral-anomaly behaviour appears in the higher-density samples (abstract only read).

**Alternatives.** Mobility or scattering-time differences between batches; fit cancellation; different fit windows for different batches.

**Standard practice.** Uncertainties, windows and parameter correlations are needed (P-3, P-13).

**Strongest reading.** The fitted parameter, as obtained, is larger for the two B1 samples than for B2 and B3.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2C, Fig. 2F, Eq. (1)
- **Would settle it:** C_W with covariance and window dependence for all samples, or a model-free comparison of negative MR at matched B/B_QL.
- **Summary:** The largest C_W depends on a 14 T window through quantum oscillations, batches use different windows, and E_F barely moves relative to the node.

### B-08: NLMR grows as E_F moves to the Weyl point

**Claim (verbatim).** "By moving the Fermi level towards the Weyl point, we observe a pronounced enhancement of negative magnetoresistance" (Abstract)

**Internal evidence.** Peak negative MR in source data: B1-1 -62 % (45 T, 30 K), B2-8 -25 % (10 T, 4.2 K), B3-30 -24 % (14 T, 25 K). The latter two are cut off by the upturn, and fields, temperatures and quantum-limit fields differ. At low field B1-4 shows less NLMR than B2-14. E_F moves only 33 meV against a 165-198 meV distance from the node.

**Literature.** None settles it.

**Alternatives.** Batch differences in mobility, impurity content and quantum-limit field; an upturn that ends the negative MR earlier at low density.

**Standard practice.** Several samples per batch at matched conditions (P-11).

**Strongest reading.** In the samples measured to high field, the higher-density B1-1 reaches a larger negative MR than B2-8.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2A-C, 3A, 4H
- **Would settle it:** Peak MR for several samples per batch, and a tuning of E_F large compared with its distance to the node.
- **Summary:** Peak MR is larger in B1-1 than B2-8, but the trend toward the node is not established.

### B-09: Giant NLMR tunable by E_F and field

**Claim (verbatim).** "doped tellurium serves as a versatile platform to realize a giant negative longitudinal magnetoresistance that is highly tunable via the Fermi level and magnetic field" (Abstract)

**Internal evidence.** B1-1 reaches -57 to -62 % at 43-45 T at 4.2-30 K, and field dependence is evident. Across batches, negative MR differs, but not as a controlled function of E_F (B-08). Below 14 T, B1-1 has only -6 %.

**Literature.** NLMR in Te reported before [C-010], [C-011].

**Alternatives.** Artefact controls are in the unread supplement (B-02).

**Standard practice.** Quote the field and temperature with "giant".

**Strongest reading.** Doped Te can show negative longitudinal MR of about -60 % at tens of tesla, tunable by field, with sample-dependent size.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2A-C, 3A
- **Would settle it:** Same as B-08.
- **Summary:** About -60 % at 45 T in one sample and field control are shown; systematic Fermi-level tuning is not.

### B-10: NLMR arises from the chiral anomaly

**Claim (verbatim).** "which arises from chiral anomaly" (Abstract; Results, p. 6)

**Internal evidence.** All E_F values (2-35 meV below the top) lie far above the quoted nodes at 0.2 and 0.36 eV (Fig. 1D). The supporting fits are not robust (B-04, B-07).

**Literature.** In the k.p band of [C-002] the occupied top band at k_x = k_y = 0 is even in k_z, so its lowest level is not a chiral branch (this review's inference, neglecting Zeeman terms). H and H' receive monopoles of the same sign in a related pressure calculation [C-001]. Negative longitudinal MR also occurs without Weyl nodes [C-003].

**Alternatives.** Ionized-impurity scattering near the quantum limit gives positive magnetoconductance in any 3D metal [C-003]; current redistribution [C-008]; orbital or localisation effects. None is excluded by the main-text data.

**Standard practice.** Identify the enclosed nodes and their charges, and test alternatives by measurement (P-5, P-14).

**Strongest reading.** Te shows negative longitudinal MR whose origin may involve Berry curvature; an anomaly of Weyl nodes is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1D, 2; C-001; C-002; C-003
- **Would settle it:** Berry-curvature-resolved Landau-level calculation at the measured E_F showing chiral branches, with transport controls.
- **Summary:** No node is shown inside the Fermi surface, and the supporting coefficient is not determined.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-09, B-10
- Registry changes made in this phase: splits or merges: none
