# Review of "UV-induced negative growth of In nanodroplets and mounds from ultrathin In layers on sublimated InP(110)"

| | |
|---|---|
| Paper | arXiv:2612.38186, v1 (accepted manuscript of Cryst. Growth Des. 23, 7207 (2023)) |
| Notices on the paper | none on the arXiv page; publisher page not reachable, so not checked there |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports in situ electron microscopy of thin In on InP(110) that was heated in vacuum and then cooled under ultraviolet light: elongated thin "mounds" on an n-type wafer, and similar features plus nanodroplets on a p-type wafer. The mounds, their lower phosphorus signal, their merging on re-heating, and the nanodroplets' disappearance and return are shown by the images. The explanation is not established. Most importantly, the paper's own work-function offsets (0.45 eV on n-type, 0.60 eV on p-type, oxide minus window) put the p-type surface 0.15 eV *lower* in work function than the n-type one, which is the reverse of the Fermi-level ordering used to explain the nanodroplets. The attribution to conductivity type also leaves dopant species, concentration and final temperature uncontrolled, and the quantum-electronic-stress mechanism is not measured.

**In plain language.** Two slightly different semiconductor wafers grew different metal patterns on their surfaces, and the pictures show this. The paper says the difference comes from whether the wafer conducts by electrons or by holes, and that ultraviolet light stresses the metal film. The first is not yet isolated from other differences between the wafers, and the second is not measured. One of the paper's own measurements points the opposite way from its explanation.

## 2. What the paper establishes

- Droplets of both compact and elongated form appear on heating (A-02), and UV-cooled surfaces grow structures beside them (A-03).
- On n-type InP(110) the background brightens on cooling (B-01) and elongated mounds remain (B-08). Their P 2p signal is lower than the background's (B-04), which supports a thin In-rich overlayer (B-03).
- On re-heating without UV the mounds merge into a continuous dark layer (C-01), with a two-step contrast (C-04); mound material alone is too little to form it (C-02).
- On the p-type wafer, nanodroplets appear beside the large droplets (D-02), show metal-like photoemission (D-04), dissolve on heating (D-06) and re-form partly at new places (D-07), and some etch or merge during slow heating (D-09).
- The oxide-minus-window energy offsets reproduce from the plotted curves (E-02). The UV breakup on InP(100) was reported earlier as cited (A-05).

Methods done well: same-area LEEM and PEEM pairs, real-time series, two focus settings to separate droplet and mound edges, a combined LEEM/XPEEM comparison, and the use of an oxide area as an internal energy reference.

## 3. Main problems

### 3.1 Critical

#### I-1: The measured offsets reverse the Fermi-level argument (E-03, E-04, E-05, F-04, F-05)

With work function = vacuum level minus Fermi level, and the surface that needs the higher electron energy having the higher work function [C-001], the data give work function(p window) = work function(n window) - 0.15 eV if the two oxides are identical, as the paper assumes. With equal electron affinity, the Fermi level of the p-type window is then 0.15 eV *closer to the conduction band* than that of the n-type window. Fig. 9(d) draws the opposite, and Sec. 3.4 says the lower Fermi level on p-type causes the extra outflow. The result does not depend on reading the minimum or the steepest slope (difference 0.16 or 0.19 eV from the digitized curves). A retained conductivity type and a loss of dopants do not follow; surface pinning by metal-induced defects [C-006] is an ordinary cause of a small surface difference that the paper does not consider. The paper itself compares 0.15 eV with the signed 1.29 eV of Fig. 9(c), so the direction is part of its claim. The alternative reading, that the two oxides or windows differ by more than 0.15 eV, removes the comparison altogether. This would be resolved by absolute, signed surface-potential measurements against a common reference on several areas and wafers.

#### I-2: The proposed physical origin and UV mechanism are not shown (F-02, F-03)

No stress or decoupling is measured. An estimate made here (photon flux at most 1e19 cm^-2 s^-1, yield at most 1e-3, hole refill time at most 1 ps) gives a mean photo-hole density of at most 1e4 cm^-2 against about 3e15 cm^-2 electrons per In monolayer. It assumes a steady mean density and does not rule out effects of single excitation events. Heating by the lamp, photon-stimulated adatom motion and surface photovoltage (opposite in sign on n and p) are not excluded. The cited concept [C-002] does not supply the magnitude, and the wetting-threshold reference studies liquids on organic monolayers [C-010]. A work function is also not an adatom chemical potential. Intensity and photon-energy series at matched temperature, and adatom energetics as a function of Fermi level, would test these.

### 3.2 Major

#### I-3: Conductivity type is not isolated (F-01, F-06, B-02)

The wafers differ in type, dopant (S, Zn) and concentration (2.4e18, 3.5e17 cm^-3), and no sample count is given. n-type images shown go down to about 180 C, while p-type nanodroplets are absent at 184 C, faint at about 178 C and clearer from about 171 C down (assuming the Fig. 6(b) ramp is linear). Fig. S4, which might show n-type after further cooling, was not available. What stands: under the conditions shown, the two wafers differ. Matched cycles on concentration-matched wafers with more than one dopant per type would resolve it.

#### I-4: UV necessity rests on unavailable video (A-04)

The UV-off control is only in video V2, and none is reported for p-type. This is a limit of what could be checked, not evidence against the claim.

#### I-5: Growth-mode and transport model (D-03, D-10, D-11)

Layer-plus-droplet images do not separate an SK mode from nucleation at defects; no critical thickness is shown. (n-type also has a layer with droplets, though those formed on heating.) The inflow/outflow model has no measured flux, and the greater p-type outflow is inferred from the morphology it is meant to explain. Droplet volumes against time would test it.

![Window and oxide intensity minima for n-type and p-type samples](figures/offsets.png)

*What to look at. Redrawn for this review from the values in Fig. 9 of Kanjanachuchai et al., arXiv:2612.38186 (CC BY-NC-ND 4.0): only the four minimum energies are plotted, not the curves. Each window-to-oxide arrow is the offset; the longer arrow on p-type means a lower window work function if the oxides are equal.*

## 4. Minor and cosmetic points

- A-01: [4]'s abstract does not include (110).
- B-05: the electron mean free path at about 35 eV is below 1 nm [C-004], so 3 nm is a very loose bound; the mounds are probably much thinner.
- B-06: an In-only overlayer rests on an unavailable survey spectrum.
- B-07: by the paper's own definitions, layer plus droplets is not FM growth.
- B-09, C-03, C-05, D-08: hypotheses without a discriminating measurement.
- B-10: the general VW rule is not in the cited abstract. D-05: AFM sizes unavailable.
- D-01: p-type mounds are faint streaks of unmeasured composition. E-01: windows are assumed bare.
- E-06: InP with these doping levels has about 1e13 to 1e14 intrinsic carriers per cm^3 at 370 C, so it is not intrinsic.
- F-07, F-08, F-09: outlook not demonstrated; UV switching at fixed temperature not shown; LEEM does image thin films on flat surfaces [C-013].
- Fig. 1(a,b) is captioned as one area but droplet positions do not obviously correspond.

## 6. References

[42] supports the method but uses the inflection point rather than the minimum. [23] and [25] support the stress concept in other regimes. [24] does not concern this system. [1] supports a droplet driving force, not a link to the Fermi level. [4] does not list (110). [12] and [30] were read as abstracts only and do not settle the escape depth or the general VW rule. Other references were checked at most for their records.

## 7. Methods

Imaging is well suited to the morphology claims. XPEEM processing is undescribed, the work-function analysis lacks uncertainties and has a sign error, the sample design changes three variables at once, temperature has no stated uncertainty, and the supplementary files are not with this version.

## 8. What would settle the open questions

1. (Critical) Signed surface-potential comparison of n and p against a common reference, repeated (E-03).
2. (Critical) UV intensity and photon-energy series with temperature monitored (F-02, F-03).
3. n and p cooled identically to 150 C or below, with concentration-matched wafers and several dopants (F-01, B-02).
4. Release of Figs. S1-S5 and videos V1-V5 (A-04, D-05).
5. Droplet volumes against time (D-10, D-11).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: UV is necessary | not established |
| B-02: n-type gives mounds only | established in part |
| D-02: nanodroplets on p-type | established |
| D-03: Stranski-Krastanow mode | established in part |
| E-03: residual Fermi-level difference of 0.15 eV | contradicted |
| F-01: morphology depends on conductivity type | established in part |
| F-02: quantum electronic stress mechanism | not established |
| F-03: work function as physical origin | not established |
| F-05: Fermi-level difference influences transport | not established |
| F-06: experimental proof of type dependence | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The cited study's abstract lists (001), (111)A and (111)B, not (110). | 1 | Partially Supported | Minor | Medium |
| A-02 | Fig. 1(a,b) shows both droplet morphologies; annealing conditions are given only as temperature. | 1 | Supported | none | Medium |
| A-03 | Elongated mounds and nanodroplets are visible beside the droplets. | 2 | Supported | none | High |
| A-04 | The only evidence for UV necessity is a video that was not available. | 2 | Cannot Evaluate | Major | Medium |
| A-05 | [12]'s abstract reports this observation and attributes it to quantum electronic stress. | 1 | Supported | none | Medium |
| B-01 | The background visibly brightens across Fig. 2(a-c). | 1 | Supported | none | High |
| B-02 | No nanodroplets are seen on n-type, but only down to about 180 °C, above where most p-type nanodroplets appear. | 2 | Partially Supported | Major | Medium |
| B-03 | Lower P signal under the mounds and their merging on re-heating support an In overlayer. | 2 | Supported | none | Medium |
| B-04 | The contrast is faint as printed but appears clearly once the illumination gradient is removed. | 2 | Supported | none | Medium |
| B-05 | The bound holds, but 3 nm is several times the electron mean free path at this kinetic energy. | 2 | Partially Supported | Minor | Medium |
| B-06 | An In-rich overlayer is supported; 'only In' rests on a survey spectrum that was not available. | 2 | Partially Supported | Minor | Medium |
| B-07 | By the paper's own definitions, layers coexisting with 3D droplets are not Frank-van der Merwe growth. | 2 | Contradicted | Minor | Medium |
| B-08 | The mounds are clearly elongated ellipses. | 1 | Supported | none | High |
| B-09 | No pressure dependence is shown. | 2 | Unsupported | Minor | Medium |
| B-10 | The cited abstract reports one Ag/GaAs(110) case and does not state a general rule; full text not reached. | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Fig. 4 shows merging on re-heating without UV; the with-UV case is only in an unavailable video. | 2 | Supported | none | Medium |
| C-02 | Mounds cover about a fifth of the field in Fig. 4(a), versus nearly all of it in (e). | 2 | Supported | none | Medium |
| C-03 | No droplet volume change is measured; droplets as the source is a hypothesis. | 2 | Unsupported | Minor | Medium |
| C-04 | A two-step contrast is visible in the false-coloured region. | 1 | Supported | none | Medium |
| C-05 | Cooling and heating were imaged with different modes and settings, so the absence is not comparable. | 2 | Unsupported | Minor | Medium |
| D-01 | Faint streaks beside p-type droplets are visible; their thickness and composition were not measured. | 2 | Partially Supported | Minor | Medium |
| D-02 | Nanodroplets are seen in LEEM and PEEM and dissolve and reappear with temperature cycling. | 2 | Supported | none | High |
| D-03 | Nanodroplets beside a thin remnant are consistent with layer-plus-island growth, but no nucleation on a layer or critical thickness is shown. | 2 | Partially Supported | Major | Medium |
| D-04 | Bright photoemission plus the In-P system make metallic In the natural reading. | 1 | Supported | none | Medium |
| D-05 | The AFM data are in supplementary material that was not available. | 1 | Cannot Evaluate | Minor | Low |
| D-06 | The series a1-a6 shows progressive disappearance. | 1 | Supported | none | High |
| D-07 | Patterns in a1 and b6 differ partly; no registration or count is given. | 1 | Supported | none | Medium |
| D-08 | No image shows a pit at a re-nucleation site. | 2 | Unsupported | Minor | Medium |
| D-09 | Droplets 1, 2 vanish and 5 merges in the series. | 1 | Supported | none | Medium |
| D-10 | No flux is measured or estimated; the model is a schematic. | 2 | Unsupported | Major | Medium |
| D-11 | The outflow difference is inferred from the presence of nanodroplets that it is meant to explain. | 3 | Unsupported | Major | Medium |
| E-01 | Windows cover about half the field, but that they are bare InP is assumed. | 2 | Partially Supported | Minor | Medium |
| E-02 | Both offsets (0.45 eV, and 0.60 eV for p-type) reproduce from the plotted curves. | 2 | Supported | none | Medium |
| E-03 | The measured offsets put the p-type work function 0.15 eV below the n-type one, opposite to Fig. 9(d). | 3 | Contradicted | Critical | High |
| E-04 | Retained types would put n above p in Fermi level; under the paper's own assumptions the offsets give the reverse. | 3 | Contradicted | Major | Medium |
| E-05 | No dopant concentration is measured, and surface pinning is not considered. | 3 | Unsupported | Major | Medium |
| E-06 | At 370 °C InP with these doping levels is still strongly extrinsic. | 1 | Contradicted | Minor | High |
| F-01 | The two wafers differ in morphology, but conductivity type is not separated from dopant species, concentration or temperature. | 3 | Partially Supported | Major | Medium |
| F-02 | No stress or decoupling is measured, and the photo-induced change in electron density is estimated to be negligible. | 3 | Unsupported | Critical | Medium |
| F-03 | A work function is an electron property, not an adatom chemical potential, and the causal link is not tested. | 3 | Unsupported | Critical | Medium |
| F-04 | The measured offsets do not give a lower Fermi level on the p-type surface. | 3 | Contradicted | Major | Medium |
| F-05 | An offset difference is measured; its effect on transport is not, and its sign contradicts the model used. | 3 | Unsupported | Critical | Medium |
| F-06 | The results suggest a doping-related effect; they do not prove that conductivity type causes it. | 3 | Partially Supported | Major | Medium |
| F-07 | No film stabilisation strategy or superconductivity measurement is shown. | 2 | Unsupported | Minor | Medium |
| F-08 | Breakup needs cooling under UV; reversal was by heating, with or without UV. | 2 | Partially Supported | Minor | Medium |
| F-09 | LEEM images films a few atomic layers thick on flat surfaces. | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jobst et al., doi:10.1016/j.ultramic.2019.02.018 | full_text | confirmed |
| C-002 | Hu et al., doi:10.1103/PhysRevLett.109.055501 | full_text | confirmed |
| C-003 | Kim et al., doi:10.1103/PhysRevB.91.174434 | abstract | confirmed |
| C-004 | Seah and Dench, doi:10.1002/sia.740010103 | abstract | confirmed |
| C-005 | Fischer, doi:10.1103/PhysRev.142.519 | abstract | confirmed |
| C-006 | Spicer et al., doi:10.1103/PhysRevLett.44.420 | abstract | confirmed |
| C-007 | Kanjanachuchai et al., doi:10.1016/j.apsusc.2020.148549 | abstract | confirmed |
| C-008 | Tersoff et al., doi:10.1126/science.1169546 | abstract | confirmed |
| C-009 | Kanjanachuchai and Euaruksakul, doi:10.1021/cg401693x | abstract | confirmed |
| C-010 | Li et al., doi:10.1007/s12274-022-4094-z | abstract | confirmed |
| C-011 | Smith et al., doi:10.1126/science.273.5272.226 | abstract | confirmed |
| C-012 | Erratum to ref. [39], doi:10.1088/1361-6528/ab174a | metadata | unverified |
| C-013 | Bollmann et al., doi:10.1103/PhysRevLett.107.176102 | abstract | confirmed |

## Appendix C: Limits of this review

- Figs. S1-S5 and videos V1-V5 were not available: not in the arXiv files; the publisher page refused the request (HTTP 403).
- [12], [1], [4], [24], [30] and several others were read as abstracts only; [23], [25], [42] as arXiv versions. A database page for InP band parameters was blocked by the network settings, so the E-06 estimate uses the paper's own doping values and textbook-style scaling.
- The erratum to ref. [39] (C-012) was checked as a record only; nothing rests on it.
- Numbers read from embedded figure images (Fig. 3(c) contrast, Fig. 4(a) coverage, Fig. 6(b) appearance temperature, Fig. 9 digitization) were made by this review and carry the stated approximations.
