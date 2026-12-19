# Reference [49]: Zavaritsky, Springford and Alexandrov, Physica B 294-295, 363 (2001)

**Why it is on the reading list.** High priority in Phase 1 | the cited basis, with [48], for the Bc2(0) = 50-150 T range that sets the allowed range of D (C-03) and thereby the fits behind C-04, C-05 and C-06.

## 1. Record

Record check: matches, with one title difference. Crossref (doi:10.1016/S0921-4526(00)00678-5) gives the title "Negative magnetoresistance and Hc2 of Bi2Sr2CaCu2O8", Physica B 294-295, 363-366 (Jan 2001), authors Zavaritsky, Springford, Alexandrov. The paper cites the title as "Negative magnetoresistance and upper critical field of Bi2Sr2CaCu2O8". The arXiv version (cond-mat/0006089) is titled "C-axis negative magnetoresistance and upper critical field of Bi2Sr2CaCu2O8". Volume, pages, year and authors agree; the title wording is a minor variant (Cosmetic).
Notices on the source: none found.

## 2. Access

Level reached: full text, of the arXiv preprint cond-mat/0006089v2 (7 Jun 2000, 4 pages of text plus figures), not the Physica B version. Read at: https://arxiv.org/pdf/cond-mat/0006089 (abstract page https://arxiv.org/abs/cond-mat/0006089). Figure 3 was read from the rendered figure, so the Hc2 numbers below are read off a plot (about +-3 T). The published text may differ from the preprint.

## 3. What the source reports

- System, material or population: five Bi2Sr2CaCu2O8 single crystals, Tc0 about 91-93 K (one example at 78 K with Tc0 = 92 K), in-plane size from about 85 x 110 to 26 x 30 um^2, thickness 1.5-4.3 um. No doping series; one nominal doping.
- Method: out-of-plane (c-axis) resistance, longitudinal geometry (field and current along c), pulsed fields up to 50 T. Hc2(T) is taken as the intersection of a linear flux-flow positive magnetoresistance and a linear negative normal-state magnetoresistance. The authors say this "avoid[s] to large extent an ambiguity due to fluctuations in the crossover region".
- Conditions or regime: 0.2 <= T/Tc0 <= 1 (about 18 K to 92 K). Hc2(T) is strongly temperature dependent and "divergent": read from Fig. 3 it is roughly 20 T at T/Tc0 = 0.45, about 27 T at 0.4, about 40 T at 0.3, about 45-50 T at 0.27 and 57-64 T at 0.2 (a theoretical curve, the bipolaron Bose-Einstein-condensation field, rises faster still at low T). The source gives no value of Hc2(0) and no number at T = 0; the data end at about 60 T at the lowest temperature.
- Main results: positive linear MR below Hc2, negative linear MR in the normal state (attributed to bipolaron theory); divergent, non-BCS Hc2(T), consistent with a Bose-Einstein condensation field of pre-formed charged bosons.
- Limitations its authors state: "the extrapolating procedure might underestimate the magnitude of the upper critical field"; at low temperatures "the high-field range is too short to define a linear high-field portion", so the zero-field normal-state resistance had to be extrapolated; the identification of the high-field part with normal-state negative MR is an assumption ("assumed to be above Hc2"). The authors also state that the negative c-axis MR above Tc0 is "a normal state feature rather than a signature of some fluctuations in the superconducting state", and that there is no change of resistivity slope above Tc "as would be the case of superconducting domains formed well above the transition temperature".

Supporting quotation (within the rubric's limit): "While the extrapolating procedure might underestimate the magnitude of the upper critical field, its unusual temperature dependence is robust" (p. 3).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Hc2(0) [Eq. (13)], which for high-Tc cuprates such as BSCCO is typically reported to lie in the range of 50 and 150 T [48, 49]" (p. 6) | That Bc2(0) for BSCCO lies in the range 50-150 T | C-03; underlies the D bounds used in C-04, C-05, C-06 |

## 5. Alignment

- Same system, material or population? Same compound (Bi2212) but bulk single crystals with Tc0 91-93 K, against the paper's films with Tc about 66.5 K; doping is not matched, and Hc2 is known to depend on doping.
- Same regime (temperature, scale, geometry, dose, population)? Partly. The source measures down to about 0.2 Tc0 and with field along c and current along c. The paper fits in-plane magnetoconductance at 68-80 K (above its Tc of 66.5 K) in fields up to about 1 T.
- Same quantity? Partly. The source reports the resistive Hc2(T) from c-axis magnetoresistance, a temperature-dependent line, not Hc2(0). It does not give a 50-150 T range for Hc2(0). The only range one can read from its Fig. 3 is about 57-64 T at 0.2 Tc0 (about 18 K) with no saturation; the curve diverges towards lower T, so Hc2(0) from this source is a lower bound (at least about 60 T), not a value, and the authors warn that the extraction may underestimate it. The Bc2(0) that enters Eq. (13) is therefore not fixed by this source.
- Experiment or theory, and does the paper treat it as the right one? Experiment, interpreted by the authors in a bipolaron theory (a Bose-Einstein condensation field), not as a Gaussian-fluctuation quantity. The paper uses it as a plain value source and does not mention that the Hc2 in it is divergent.
- Does the source report the opposite, or a null result? It does not report a different number range; it reports that Hc2 has no BCS-like saturation, which is at odds with using a single Bc2(0) for D in a Gaussian-fluctuation formula. Its statement that negative c-axis magnetoresistance above Tc0 is not a fluctuation effect concerns a different geometry (c-axis) and does not address the paper's in-plane fluctuation fit.

## 6. Citation verdict

Supports in part. The source is a measurement of the resistive Hc2 in Bi2212, and the values it reaches (tens of T, about 60 T at 0.2 Tc0, still rising) are consistent with a lower end near 50-60 T. It does not report a 50-150 T range, does not give Hc2(0), and warns that its values may be underestimates.

## 7. Consequence

C-03 (a method statement, Tier 1) stands as a description of what the authors did, but its stated justification is only partly sourced: [49] supports "Hc2 of tens of tesla" in Bi2212 for a different doping and geometry, not "50-150 T". Phase 3 files were not edited here. The consequence for C-04, C-05 and C-06 comes mainly through the width of the allowed D range, set out in ref_48.md (the Bc2 values quoted there imply D between about 3e-5 and 1e-4 m^2/s at Tc = 66.5 K, whereas the paper allows 1e-6 to 1e-4 m^2/s). Calculation for this source's own numbers: with Bc2 = 60 T, D = (pi/(2 x 1.78)) x kB Tc/(e Bc2) = 0.8825 x 5.730e-3 V / 60 T = 8.4e-5 m^2/s; since Hc2(0) here is at least that large, D from this source is at most about 8e-5 m^2/s.

Citation id in the citations table: C-014
