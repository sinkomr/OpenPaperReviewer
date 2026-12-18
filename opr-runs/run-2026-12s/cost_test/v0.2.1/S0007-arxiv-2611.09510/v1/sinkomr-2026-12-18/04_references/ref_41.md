# Reference [41]: Venditti et al., Phys. Rev. B 100, 064506 (2019)

**Why it is on the reading list.** High priority in Phase 1 | main outside support for claims B-07, B-08, B-12 and F-04 (the I-V part of the BKT argument) | benchmark C-005 for checklist item P-29

## 1. Record

Record check: matches. As cited in the paper (reference list, p. 8): G. Venditti, J. Biscaras, S. Hurand, N. Bergeal, J. Lesueur, A. Dogra, R. C. Budhani, M. Mondal, J. Jesudasan, P. Raychaudhuri, S. Caprara, L. Benfatto, "Nonlinear I-V characteristics of two-dimensional superconductors: Berezinskii-Kosterlitz-Thouless physics versus inhomogeneity", Phys. Rev. B 100, 064506 (2019). The Crossref record for doi:10.1103/PhysRevB.100.064506 gives the same title, journal, volume 100, article 064506, first authors Venditti, Biscaras, Hurand, and a publication date of 8 Aug 2019. The arXiv version (arXiv:1905.01221v2, 30 Aug 2019) has the title "Non-linear IV characteristics in two-dimensional superconductors: Berezinskii-Kosterlitz-Thouless physics vs inhomogeneity", a wording difference only.
Notices on the source: none found. The Crossref record lists no correction or retraction relation. The publisher page was not opened, so this check covers Crossref only.

## 2. Access

Level reached: full text (arXiv:1905.01221v2, the preprint version, read in full in this run; the published PRB page was not read, so differences between preprint and journal version were not checked). Read at: https://arxiv.org/pdf/1905.01221 (abstract page https://arxiv.org/abs/1905.01221). Record checked at https://api.crossref.org/works/10.1103/PhysRevB.100.064506.

## 3. What the source reports

- System, material or population: two cases. (i) A 3 nm NbN film on MgO, 20 um wide stripline, a standard BKT-type disordered film. (ii) A 10 u.c. LaTiO3/SrTiO3 interface (3x3 mm, van der Pauw, dilution fridge) with a strongly broadened resistive transition. Theory section: random-resistor network in an effective-medium approximation.
- Method: 4-probe I-V curves fitted with V ~ I^a(T), a = 1 + pi Js/T (Eq. 1); Js from I-V (Js^a) is compared with Js from direct two-coil penetration-depth measurements (Js^lambda), with the normalized resistance, and with the universal 2T/pi line. NbN measured in helium exchange gas "to minimize heating effects"; temperature variation in all I-V scans below 30 mK. The inhomogeneity model gives nonlinear I-V because a finite current breaks the weak superconducting links.
- Conditions or regime: near and above the transition, T ~ 0.8-1.8 Tc (NbN scans at 8.5-9.9 K). The source gives no current window or amplitude criterion for the fits. It says only that "some uncertainty in the determination of a(T) stems from the limited fitting range" (LTO/STO).
- Main results:
  - Ideal BKT: a jumps from 3 just below T_BKT to 1 just above (Eq. 3).
  - In real films the jump is smeared by disorder. The intersection of Js with the universal line then "has no particular meaning". The transition is placed where the stiffness vanishes, i.e. a = 1 (Tc^a), to be compared with the Tc where the resistance goes to zero.
  - NbN (BKT-like): Js^a closely matches the directly measured Js^lambda below Tc and vanishes at a slightly larger temperature, Tc^a about 1.1 Tc, ascribed to finite-size effects (the current sets a length scale). I-V is fully linear at T of about 1.1 Tc. The nonlinear regime ends in an abrupt jump at the critical current.
  - LTO/STO (inhomogeneous): nonlinear I-V persists over a wide range above Tc and connects smoothly to the linear regime. Tc^a is about 1.8 Tc, and even the a = 3 crossing is well above Tc. The resistive transition is broadened in a way paraconductivity cannot explain. The authors conclude a BKT analysis is not justified and that the nonlinearity reflects inhomogeneity. They add that similar "apparent" BKT behavior is common in gated 2D superconductors.
  - Screening is checked: the Pearl length (about 2.6 mm) exceeds the sample size, so screening is irrelevant for the NbN BKT claim.
- Limitations its authors state: Tc^a is shifted up by finite-size effects; the LTO/STO a(T) has some uncertainty from the limited fitting range; direct Js^lambda is not available for the LTO/STO sample; the effective-medium model neglects spatial correlations and is qualitative. The source does not discuss Halperin-Nelson fits of R(T) or the relation of such fits to the I-V exponent.

Supporting quotation: "the temperature T_BKT^a where a(T_BKT) = 3 has no particular significance in the realistic case of a smeared jump, but it is still expected to be lower than the real Tc." (Sec. I, p. 4 of the arXiv version)

Second quotation: "one should not focus on the scale where a = 3 ... but with the scale Tc^a where a = 1, and compare it with the Tc where global resistance vanishes." (Conclusions)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Near T_BKT, the current-voltage (I-V) characteristics provide critical insights into the superconducting-to-normal-metal transition mechanism [41, 24]. The BKT transition is characterized by a power-law relation between voltage and current, V ~ I^alpha ... The universal BKT transition is identified by the criterion alpha = 3." (p. 4) | The power-law form and the alpha = 3 criterion for the BKT transition | B-07 |
| "The intersection of the experimentally determined alpha(T) curve with the universal line alpha = 3 yields a BKT transition temperature of T_BKT^alpha about 66.06 K" (p. 4; Fig. 1e-f) | The crossing alpha = 3 is a way to extract T_BKT | B-08 |
| "This value is in close agreement with T_BKT = 66.85 K obtained independently from the resistive transition measurements, further confirming the occurrence of a BKT transition" (p. 4) | Implicitly, that agreement of the alpha = 3 crossing with an R(T) fit confirms BKT | B-09, B-12, F-04 |

The paper's fits (Fig. 1e) use log V = alpha log I over roughly 0.1-2.3 mA on the 65.5-69 K curves, on the high-current end where the curves bend, for one sample (B18).

## 5. Alignment

- Same system, material or population? No. The source studies a 3 nm NbN film and a LaTiO3/SrTiO3 interface; the paper studies 35 nm sputtered BSCCO films (sample B18). The method is general, so the difference matters mainly for the Pearl-length and sample-size checks, which the paper does not report.
- Same regime (temperature, scale, geometry, dose, population)? Partly. The source analyses I-V in the vicinity of and above Tc on films thin enough that screening is irrelevant. The paper does not give a Pearl length (the paper treats the film as quasi-2D from l_phi of about 277 nm against a 35 nm thickness) and gives no direct stiffness measurement.
- Same quantity? Yes for the exponent a/alpha and the ideal-BKT jump (alpha = 3 to 1). The paper's use differs: it takes the alpha = 3 crossing as T_BKT and treats agreement with an R(T) fit as confirmation. The source says that in realistic smeared cases this crossing has no particular significance and the transition should be placed at alpha = 1, compared with the R = 0 temperature.
- Experiment or theory, and does the paper treat it as the right one? Experiment plus model. The paper treats it as the method reference, which is fair for the ideal criterion but omits the source's main caveat.
- Does the source report the opposite, or a null result? For the paper's inference, partly. Its central message is that nonlinear I-V near Tc can come from inhomogeneity and so is not by itself evidence of BKT physics, and that the alpha = 3 crossing is not conclusive. It does not report a null result for BKT in cuprates or BSCCO. Reading Fig. 1f of the paper (approximate, from the plot), alpha stays above 1 until about 77-78 K, about 10 K above the paper's Tc of 66.5 K. In the source's NbN case Tc^a is about 1.1 Tc, and the LTO/STO case (about 1.8 Tc) is flagged as inhomogeneity-driven. The paper does not compute Tc^a, compare it with the R = 0 temperature, measure stiffness directly, or discuss inhomogeneity. This comparison is the reviewer's reading, not a statement in the source, and it does not by itself show the BSCCO film is inhomogeneous.

## 6. Citation verdict

Supports in part. The source supports the general statement the citation is attached to (V ~ I^alpha, ideal BKT value alpha = 3). It does not support, and cautions against, the way the paper uses that criterion (the alpha = 3 crossing as T_BKT, and its agreement with an R(T) fit as confirmation of BKT).

## 7. Consequence

No Phase 3 scrutiny file for these claims existed in 03_scrutiny when this was written, so no file was edited. Recommended inputs for the Phase 3 file and the synthesis:
- B-08 and B-09: the alpha = 3 crossing is not a conclusive BKT marker per [41]. The source treats Tc^a (alpha = 1) compared with the R = 0 temperature, direct stiffness, and the shape of the nonlinear-to-linear crossover as the discriminators. The paper reports none of these. The two temperatures agreeing within 0.8 K, for one sample, does not meet the source's criteria. This supports a "Partially Supported" or weaker verdict with the caveat attached, and does not by itself make the claim Contradicted.
- B-12 and F-04: the BKT interpretation of the I-V data needs the inhomogeneity check that [41] makes the central issue (checklist item P-29). The source is a benchmark and does not show that BSCCO is inhomogeneous or non-BKT.
- The source's own measurement precautions against heating (exchange gas, under 30 mK variation across scans) have no counterpart in the paper's description. The paper's Joule-heating statement is attached to [24], not [41], and was not checked here.

Citation id in the citations table: C-005
