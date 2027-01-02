# Review of "Quantum Phase Transitions and Fractional Quantized Anomalous Hall Insulators in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2609.09422v1 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field transport in one pentalayer rhombohedral graphene/hBN moiré device, tuned by displacement field D between metallic, fractional Chern insulator (FCI) and insulating states. The measurements are rich and the main qualitative patterns are visible: arc-shaped resistivity trajectories, a temperature crossing at the FCI–insulator transition, and a Hall resistance that stays near h/νe² into the onset of the insulator. The stronger readings are established only in part. The most important reason is that the quantities carrying them are set partly by analysis choices: the factor converting resistance to resistivity is adjusted filling by filling to fit the semicircles and not reported, and the gap values depend on the assumed background. Separately, one stated selection rule for the gap analysis contradicts the paper's own table, although a second criterion given by the authors still picks the same states.

**In plain language.** The researchers changed an electric field and watched how the electrical resistance of a layered carbon device moves between different states. The data do trace half-circle-like curves and show an unusual insulating regime. But the curves were partly scaled to fit, and the quoted energy gaps could be quite different under other reasonable fitting choices. The case for a new kind of insulating phase is suggestive, not closed.

## 2. What the paper establishes

- Nine fractional states show Rxx minima at base temperature (A-03), all in the Jain sequence (E-02).
- The coldest ν ≥ 1/2 data form two arcs with qualitative agreement, filling in towards one large arc on warming, and a tuned effective-medium model resembles them (B-04, B-05, B-07). The two-phase law and the matrix-inversion argument are correct (B-06, C-09).
- ρxx changes the sign of its temperature dependence near D/ε0 = 0.911 V/nm at ν = 3/7, and the I–V curves shown are approximately reflection-symmetric, as in the cited GaAs work (C-05, C-06, C-08).
- Maxima between the strongest FCI states hardly move with temperature (D-01); a T² law describes ν = 1/2 (D-03), and at 2/5 the activated model fits far better than T² (D-02, D-05).
- The order of the gaps at 2/3 and 3/5 survives the refits made (D-07). The order-of-magnitude comparison holds against the graphene source checked; the GaAs side rests on the reviewer's recollection (D-08).
- Methods done well: field (anti)symmetrization, a finite-element estimate of the geometry (A-04, A-05), display of every temperature fit with R² tables, and disclosure that the scale factor was adjusted.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The semicircle test has a fitted, unreported scale, and does not reach the microscopic conclusion (A-06, B-01, B-09, B-10)

The main text gives the conversion factor as "around 1.3". The Methods (pp. 15-16) say 1.32 fits only at ν = 3/7, that other fillings need another factor within 30% (0.92-1.72) "to align the semicircles with the corresponding data", and that the simulation cannot explain this. The values are not given. With the height of each arc fitted, only its shape is tested. Even so, the lowest-temperature 2/5 data sit about 11% above the curve (Fig. 1f), high-temperature 5/11 data about 20% above (Fig. 1e), and ν ≥ 1/2 needs four phases and agrees qualitatively. A semicircle also does not require static spatial domains: semicircular curves can also be obtained from a symmetry of the scaling flow, with one extra assumption and no static domains [C-009], and the evidence is macroscopic transport in one device. The data are compatible with a two-phase mixture; they do not show it microscopically. Resolution: report the factors, plot all arcs with one independently fixed factor and residuals, and probe the domains or their size dependence.

![Resistivity arc at filling 2/5](figures/fig1f_nu25.png)

*Dark-blue (coldest) points lie above the dashed semicircle near its top. From Fig. 1f of Hadjri et al., arXiv:2609.09422v1; CC BY 4.0; cropped.*

#### I-2: The quantized Hall insulator is only approximate at base temperature (C-01, C-03, C-04)

The conductivity semicircle and a constant ρxy = h/νe² are algebraically the same statement (C-02), so there is one observable. At 3/7 it holds to about 10% (the coldest points lie inside the circle, Fig. 3c), and the coldest ρxy curve rises to about 2.9 h/e² against 2.33 where ρxx is about 8 h/e², then falls back to about 2.4 before it ends (Fig. 3d). The 150-250 mK curves stay quantized out to ρxx ≈ 12 h/e². No uncertainty or test of ρxx admixture is shown [C-005]. The same two-phase law gives ρxy = h/νe² for a mixture of FCI and ordinary insulator [C-006], so a distinct phase needs more. A quantized Hall insulator with ρxy = 3h/e² was reported at the field-driven 1/3 transition in GaAs [C-004, C-003]; the new element here is zero field and 3/7 and 4/9. In Landau-level systems a modular-symmetry selection rule would not allow a direct 3/7 or 4/9 to insulator transition [C-009]; whether that applies to a Chern band is an open question, not an objection established here. Resolution: ρxy with uncertainties at base temperature deep into the insulator, raw ±B signals, and a second device.

#### I-3: Gap values depend on the assumed background (D-06)

The activated term acts over a limited range (above about 0.25 K) and there is no Arrhenius region. Points digitized from ED Fig. 6 reproduce the quoted gaps (269, 151 and 217 µeV against 272, 152 and 217), but other reasonable choices give for 2/5 164 to 359 µeV (constant background 229, linear 305, T² 359, T ≤ 0.45 K 225, Arrhenius above 0.35 K 164), and the coarser points of Fig. 4c give up to 441. With constant, linear or T² backgrounds, 2/3 ranges over 181-395 and 3/5 over 109-162 µeV. A power law without any gap, b + aT^2.9, also fits 2/5 well (R² = 0.9996). The quoted error bars of 4-14 µeV do not include this. The supportable statement is a scale of roughly 0.1-0.4 meV. Resolution: a wider activated range or an independent gap probe, with model spread quoted.

## 4. Minor and cosmetic points

- B-02: the Fig. 1 caption's "all four" lowest-temperature agreement fails at 2/5.
- B-03: the coldest branches towards the insulator tilt 7-18% above h/νe²; only high-temperature ones are vertical. The 2/5 branch is not listed.
- B-08: no EMA parameters or sensitivity runs.
- D-04: the Methods say 2/5, 3/5 and 2/3 are the only fractions where activation plus hopping has a higher R² than T². Extended Data Table 1 also shows this for 4/9, 5/11, 5/9 and 4/7; only 3/7 and 6/11 favour T². The other criterion given (neighbouring maxima that do not move with temperature) does single out the three, so the sentence needs correcting but the choice stands.
- C-02: semicircle and quantized ρxy presented as two indicators.
- C-07: the Fig. 3e symmetry line implies 2.67 kΩ, the marked level is 0.20 h/e² (5.2 kΩ); at 4/9, 3.6 against 7.2 kΩ.
- D-09: ref. 59 gives a pentalayer dielectric constant of about 6-8, not "more than 8" [C-007].
- D-10: self-screening is an untested suggestion.
- A-01, A-02: "hundreds of Ohms" holds for the best fractions; the factor of 15 could not be checked.
- A-03: Extended Data Fig. 3 shows nine states and a faint dip; 1/3 is a 300 mK signature; 6/11 and 6/13 lack Hall data.
- A-07, E-01: no electron thermometry; "lowest electron temperature ... to date" is not shown, and about 40 mK was stated earlier [C-002].
- A-08: the density axis in Fig. 4 reaches ν = 0 at about 8 × 10¹⁰ cm⁻², unexplained.
- E-03: temperature dependence is not cleanly activated.
- Cosmetic: fragment "At ν = 4/9." in the Fig. 3 caption; Fig. 4 caption cites "Fig. 1a" for the line in Fig. 1b; p. 6 cites "Fig. 1b and 1c" where Fig. 3 seems meant; the I–V method is not described and its currents exceed the stated ac limit; ref. 59 volume and article number are wrong in the list.

## 6. References

Refs. 27, 32, 34, 36, 50 and 76 support the uses checked. Ref. 16 supports the first observation; this device's earlier residual resistance could not be read. Ref. 59 does not support the pentalayer value quoted. Refs. 39-47 (GaAs gaps) were not opened. Dolan (arXiv:cond-mat/9805171) is relevant and not cited.

## 7. Methods

Sound: symmetrization, a simulated geometric factor, full display of fits. Gaps in the method: per-filling scale not reported (Topic 1); no test of Hall–longitudinal mixing in the insulator (Topic 2); model dependence of gaps (Topic 3); no electron thermometry (Topic 4); one device (Topic 5); data on request only (Topic 6).

## 8. What would settle the open questions

Smallest set for the Major findings: items 1-3.

1. Table of scale factors, and all arcs replotted with one independent factor with residuals.
2. ρxy and ρxx at ±B with uncertainties deep in the insulator at base temperature.
3. Fit parameters and gaps with model spread, or from an independent probe.
4. Size or geometry dependence, or local imaging, of the intermediate state.
5. A second device.
6. The I–V protocol and the units relating its critical slope to ρxx.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: semicircle relations across the D-driven transitions | established in part |
| B-09: agreement with a two-phase picture | established in part |
| B-10: first evidence of the microscopic two-phase picture | established in part |
| C-01: FCI–insulator follows conductivity semicircles | established in part |
| C-04: a new fractional quantized anomalous Hall insulator | established in part |
| D-06: transport gaps of three states, up to ~0.25 meV | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Residual resistance | 2 | Partially Supported | Minor | High |
| A-02 | Factor of 15 improvement | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | Eleven fractional states | 2 | Partially Supported | Minor | High |
| A-04 | Resistivity from the mixed signal | 1 | Supported | none | Medium |
| A-05 | Simulated geometric factor | 1 | Supported | none | Low |
| A-06 | Conversion factor used for the semicircles | 2 | Partially Supported | Major | High |
| A-07 | Electron temperature | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Filling factor in a field | 1 | Partially Supported | Minor | High |
| B-01 | Semicircle relations across the transitions | 3 | Partially Supported | Major | High |
| B-02 | Lowest-temperature data on the semicircle at four fillings | 2 | Contradicted | Minor | High |
| B-03 | Vertical branch towards the insulator | 2 | Partially Supported | Minor | High |
| B-04 | Qualitative agreement at ν ≥ 1/2 | 1 | Supported | none | High |
| B-05 | Trend towards the large semicircle with temperature | 1 | Supported | none | High |
| B-06 | Two-phase law is exact | 1 | Supported | none | High |
| B-07 | Simulation resembles the data | 1 | Supported | none | Medium |
| B-08 | Insensitivity to parameters | 2 | Unsupported | Minor | Medium |
| B-09 | Agreement with a two-phase picture | 2 | Partially Supported | Major | Medium |
| B-10 | First evidence of the microscopic two-phase picture | 3 | Partially Supported | Major | Medium |
| C-01 | Conductivity semicircle at the FCI–insulator transition | 2 | Partially Supported | Major | Medium |
| C-02 | Semicircle and quantized ρxy as two indicators | 2 | Partially Supported | Minor | High |
| C-03 | Quantized Hall resistance deep in the insulator | 3 | Partially Supported | Major | Medium |
| C-04 | A fractional quantized anomalous Hall insulator | 3 | Partially Supported | Major | Medium |
| C-05 | Temperature crossing of ρxx | 1 | Supported | none | High |
| C-06 | Reflection symmetry of the I–V curves | 2 | Supported | none | Medium |
| C-07 | Critical resistance marked from the I–V curves | 1 | Contradicted | Minor | Medium |
| C-08 | Earlier observation of the symmetry | 1 | Supported | none | High |
| C-09 | Semicircle in one representation implies the other | 1 | Supported | none | High |
| D-01 | Peaks between strong states do not move | 1 | Supported | none | High |
| D-02 | Activation-plus-hopping against T² at 2/5 | 2 | Supported | none | High |
| D-03 | T² description at half filling | 1 | Supported | none | High |
| D-04 | Only three fractions favour activation at 0 T | 2 | Contradicted | Minor | High |
| D-05 | Table reading at 2 T | 1 | Supported | none | High |
| D-06 | Transport gaps of three states | 2 | Partially Supported | Major | Medium |
| D-07 | Gap at 2/3 above 3/5 | 2 | Supported | none | Medium |
| D-08 | Comparison with other FQH gaps | 1 | Supported | none | Low |
| D-09 | Dielectric constants from DFT | 1 | Contradicted | Minor | Medium |
| D-10 | Self-screening as the cause of smaller gaps | 2 | Unsupported | Minor | Medium |
| E-01 | Lowest electron temperature and highest quality to date | 3 | Unsupported | Minor | Medium |
| E-02 | Jain sequence | 2 | Supported | none | Medium |
| E-03 | Temperature dependence like conventional FQHE | 2 | Partially Supported | Minor | Medium |
| E-04 | FQAHE discovered in two platforms | 1 | Supported | none | Medium |
| E-05 | D field absent from conventional 2DEGs | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lu, Z. et al., Fractional quantum anomalous Hall effect in multilayer graphene, Nature 626, 759 (2024) | full_text | confirmed |
| C-002 | Lu, Z. et al., Extended quantum anomalous Hall states in graphene/hBN moiré superlattices, Nature 637, 1090 (2025) | full_text | confirmed |
| C-003 | Hilke, M. et al., Semicircle: an exact relation in the integer and fractional quantum Hall effect, Europhys. Lett. 46, 775 (1999) | full_text | confirmed |
| C-004 | Shahar, D. et al., Evidence for charge-flux duality near the quantum Hall liquid-to-insulator transition, Science 274, 589 (1996) | full_text | confirmed |
| C-005 | Hilke, M. et al., Experimental evidence for a two-dimensional quantized Hall insulator, Nature 395, 675 (1998) | full_text | confirmed |
| C-006 | Ruzin, I. and Feng, S., Universal relation between longitudinal and transverse conductivities in quantum Hall effect, Phys. Rev. Lett. 74, 154 (1995) | full_text | confirmed |
| C-007 | Xiao, R. et al., Density functional investigation of rhombohedral stacks of graphene: topological surface states, nonlinear dielectric response, and bulk limit, Phys. Rev. B 84, 165404 (2011) | full_text | confirmed |
| C-008 | Polshyn, H. et al., Quantitative transport measurements of fractional quantum Hall energy gaps in edgeless graphene devices, Phys. Rev. Lett. 121, 226801 (2018) | full_text | confirmed |
| C-009 | Dolan, B. P., Duality and the modular group in the quantum Hall effect, arXiv:cond-mat/9805171 (1998) | full_text | corrected |
| C-010 | Kou, A. et al., Electron-hole asymmetric integer and fractional quantum Hall effect in bilayer graphene, Science 345, 55 (2014) | full_text | confirmed |
| C-011 | Park, H. et al., Observation of fractionally quantized anomalous Hall effect, Nature 622, 74 (2023) | none | unverified |
| C-012 | Xu, F. et al., Observation of integer and fractional quantum anomalous Hall effects in twisted bilayer MoTe2, Phys. Rev. X 13, 31037 (2023) | none | unverified |
| C-013 | Chang, A. M. et al., Fractional quantum Hall effect at low temperatures, Phys. Rev. B 28, 6133 (1983) | none | unverified |
| C-014 | Ebert, G. et al., Fractional quantum Hall effect at filling factors up to nu = 3, J. Phys. C 17, L775 (1984) | none | unverified |
| C-015 | Boebinger, G. S. et al., Magnetic field dependence of activation energies in the fractional quantum Hall effect, Phys. Rev. Lett. 55, 1606 (1985) | none | unverified |
| C-016 | Wakabayashi, J. et al., Activation energies of the fractional quantum Hall effect in GaAs/AlGaAs heterostructures, J. Phys. Soc. Japan 55, 1319 (1986) | none | unverified |
| C-017 | Wakabayashi, J. et al., Activation energies of the 1/3 and 2/3 fractional quantum Hall effect, Surf. Sci. 170, 136 (1986) | none | unverified |
| C-018 | Clark, R. G. et al., Odd and even fractionally quantized states in GaAs-GaAlAs heterojunctions, Surf. Sci. 170, 141 (1986) | none | unverified |
| C-019 | Boebinger, G. S. et al., Activation energies and localization in the fractional quantum Hall effect, Phys. Rev. B 36, 7919 (1987) | none | unverified |
| C-020 | Willett, R. L. et al., Quantitative experimental test for the theoretical gap energies in the fractional quantum Hall effect, Phys. Rev. B 37, 8476 (1988) | none | unverified |
| C-021 | Villegas Rosales, K. A. et al., Composite fermion mass: experimental measurements in ultrahigh quality two-dimensional electron systems, Phys. Rev. B 106, L041301 (2022) | none | unverified |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions; published versions were not opened. The accepted-manuscript copy of ref. 16 was blocked by the network settings. Refs. 12, 13 and 39-47 were cited by the paper for background or comparison and not opened, so verification is partial.
- Values read from figures carry the stated reading uncertainty. The gap refits use points digitized from figure images; they show model sensitivity and do not replace the raw data. The T² background is especially sensitive to the digitization (359 against 441 µeV at 2/5).
- The search for prior semicircle analyses of D-driven FCI transitions was two web searches; it does not establish priority either way.
- No raw data or code were available.
