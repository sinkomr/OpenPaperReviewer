### B-01: CrSBr redshift to about 1.8 T

**Check.** Fig. 2c shows a continuous redshift that flattens near the dashed lines at about 1.9 T, as expected for canting to saturation along c [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2c.

### B-02: monolayer g about 4.8, consistent with previous reports

**Claim (verbatim).** "The corresponding slope gives a trion g-factor of ~ 4.8, consistent with previous reports of bright excitons' Zeeman splitting." (p. 4)

**Internal evidence.** A straight-line fit to the digitized 1L points gives 0.285 meV/T, g = 4.9 ± 0.1 (fit scatter only); |B| below 2 T alone gives 4.8, while the points above 2 T give slopes of 3.4-3.9.

**Literature.** Neutral A exciton g in WS2 is about -4 [C-008], and bright trions -4.0 and -3.9 [C-009]. No reference is given for 'previous reports'.

**Alternatives.** A doping-dependent trion g, peak-fitting bias on a structured line (Fig. 2b shows shoulders), or field calibration.

**Standard practice.** A value compared with literature needs an uncertainty and the reference (P-4, P-16, P-20).

**Strongest reading.** The 1L splitting is linear within scatter with a slope near g = 4.8; this is somewhat above common literature values of about 4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d; C-008; C-009
- **Would settle it:** Fit uncertainties and the cited values for this trion at this doping.
- **Summary:** Slope reproduces; agreement with prior values is loose and uncited.

### B-03: larger HS slope below saturation

**Claim (verbatim).** "in the HS region, the K-K' energy splitting shows a larger slope with increasing magnetic field below the saturation fields, with an effective g-factor of ~ 9. Above the saturation fields, the slope falls back" (p. 4-5, Fig. 2d)

**Internal evidence.** Fits to the digitized points give g = 8.8 ± 0.3 for |B| ≤ 2 T, and 5.1 ± 0.7 (positive) and 4.5 ± 1.1 (negative) above 2 T, against 4.9 for 1L. The kink sits at the CrSBr saturation field.

**Literature.** Not needed.

**Alternatives.** A fitting artefact from the lineshape would not be expected to switch at the CrSBr saturation field.

**Standard practice.** No spectral fits or uncertainties are shown, and the splittings (about 1 meV) are far below the linewidth of roughly 15 meV seen in Fig. 2a (P-10, P-16). The smooth field dependence and the 1L control (P-7) support them.

**Strongest reading.** The HS splitting has a slope close to twice that of 1L below about 2 T and returns toward it above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2d shows the two-slope behaviour with a monolayer control.

### B-04: proximity effect seen as enhanced Zeeman splitting

**Claim (verbatim).** "the magnetic proximity effects from CrSBr, manifested by an enhanced Zeeman valley splitting in the WS2 layer" (Abstract)

**Internal evidence.** The HS region has a larger splitting than 1L, and the extra part saturates where CrSBr does (Figs. 2c,d).

**Literature.** Proximity exchange in CrSBr/TMD stacks has been reported, at few-meV level for MoSe2 [C-002].

**Alternatives.** Different doping in HS and 1L changing the trion g would not produce a kink at the CrSBr saturation field. The stray field of an extended, uniformly magnetized thin flake is near zero away from its edges, so a dipolar field is unlikely to give a Tesla-scale shift (calculation from magnetostatics).

**Standard practice.** A gate-dependent repeat at matched doping and a second device would strengthen it (P-9, P-15).

**Strongest reading.** One device shows an extra valley splitting that follows the CrSBr magnetization, consistent with interfacial exchange.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The saturating extra splitting with a monolayer control supports a proximity effect.

### B-05: canting law

**Check.** For a field along the hard c axis, M_z = M H/H_sat up to saturation is the standard uniform-canting result, consistent with Fig. 2c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard relation, used within its range.

### B-06: effective proximity field about 2.4 T

**Claim (verbatim).** "Based on the HS region Zeeman splitting, we estimate an effective proximity magentic field of ~ 2.4 T" (p. 5)

**Internal evidence.** Registered as not headline: the value is in the introduction and Results, not in the title, abstract or Discussion, and the proximity effect itself (B-04) does not depend on it. No formula is given. From Fig. 2d the extra splitting (HS minus 1L, averaged over both field signs) is 0.43 meV at 2 T and 0.51 meV at 3 T. With B_eff = dE/(g mu_B), mu_B = 0.0579 meV/T and the paper's g = 4.8: 1.55 T and 1.85 T. From the slopes, (8.85 - 4.93)/4.93 × 2 T = 1.6 T.

**Literature.** A g of 4 [C-008, C-009] would give 1.9-2.2 T.

**Alternatives.** A different definition of splitting or of the reference g could account for part of the gap; 2.4 T needs g of about 3.1-3.7, which the paper does not use or measure.

**Standard practice.** A derived headline number needs its formula and uncertainty (P-4, P-16).

**Strongest reading.** The data give an effective field of about 1.5-1.9 T using the paper's own g.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, p. 4-5
- **Would settle it:** State the formula, g value and data points used, with uncertainties.
- **Summary:** The paper's Fig. 2d and g factor give about 1.5-1.9 T, not 2.4 T.

### B-07: MoSe2 and WSe2 proximity effects elusive

**Claim (verbatim).** "the magnetic proximity effects between CrSBr and other TMDs like MoSe2 and WSe2 remain elusive21-24, with experimental results deviating from the expected in-plane spin canting effects." (p. 5)

**Internal evidence.** The statement imports refs 21-24.

**Literature.** Ref 22 [C-002] observes a proximity-induced exchange interaction in MoSe2/CrSBr with orthogonal spin textures and traces it to band structure calculations; ref 24 [C-004] links polarization to the CrSBr order. The observations depart from a naive in-plane picture.

**Alternatives.** None.

**Standard practice.** Summary of prior work should reflect that some mechanisms have been proposed.

**Strongest reading.** Prior results show effects not expected from in-plane canting alone, and their interpretation differs between studies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-004
- **Would settle it:** Say which observations remain unexplained.
- **Summary:** 'Elusive' understates results in the cited works; 'deviating' is fair.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
