# Review of "Pressure-induced unconventional charge-density-wave states in kagome metal AV3Sb5 (A = K, Rb, Cs)"

| | |
|---|---|
| Paper | arXiv:2609.22794v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports pressure-dependent 51V NMR on KV3Sb5 and RbV3Sb5 and finds, between two critical pressures, a density-wave regime whose broad lines differ from the ambient 2×2 pattern. That observation is well supported. The reading of that regime as an incommensurate triple-Q state is not established, and the conclusions built on it (beyond DFT, correlated, controlled by van Hove fluctuations) are not shown. The main reason: one broad line per compound does not single that state out (a single Gaussian fits the RbV3Sb5 line better than the triple-Q shape at the stated parameters), no commensurate or disordered model is tried, and the amplitude ratios are not fixed by the data. Separately, the cited transport papers report two superconducting domes where the paper says they report one.

**In plain language.** The measurements show that squeezing these materials changes their electronic ripple pattern into something new and messier. The paper says what the new pattern is, but the signal is a broad hump, with some fine structure in the potassium compound, that more than one kind of pattern could produce. The larger conclusions about why it happens are not tested.

## 2. What the paper establishes

- Ambient-pressure splitting of the 51V line into two equal sets, consistent with the 2×2 state (A-01, A-02), in crystals with sharp transitions (A-03, A-05).
- Dense pressure and temperature maps of spectra and 1/T1T in both compounds, with recoveries near single-exponent form. These show anomalies at Pc1 (C-01), a two-step transition and coexistence in RbV3Sb5 (C-03, C-04), a distinct broadened regime (C-05, C-08), a falling TCDW (C-06) and its disappearance near 1.28 and 2.86 GPa (C-02, C-07). This is the main new result.
- Tc stays fairly flat above Pc1 in the measured window, with no collapse like that in CsV3Sb5 (B-02).
- The KV3Sb5 line at 0.69 GPa, and more weakly at 0.77 GPa, has a reproducible central feature with shoulders (D-08).
- At Pc2, CsV3Sb5 has a much stronger low-temperature rise of 1/T1T and Knight-shift change than the other two (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The incommensurate triple-Q assignment and what rests on it (E-01, D-01, D-02, D-03, D-04, D-05, B-07)

The assignment rests on one overlaid spectrum per compound (Fig. 5c,f).

- **Alternatives.** On traces digitised from Fig. 5, one Gaussian fits RbV3Sb5 with rms 0.017 against 0.036 for the stated triple-Q; single- and double-Q with a free (large) width also do better than the stated values (D-04). No commensurate, short-range or disorder model is tried (D-02). With equal freedom the triple-Q form does fit best of the three multiple-Q forms, and the KV3Sb5 fine structure resembles the theory curve.
- **Parameters.** Free fits prefer very different amplitude ratios (D-03); the text also gives 2:1:1 where the figure gives 2:2:1. The KV3Sb5 overlay misses on the high-frequency side (D-05).
- **Consequence.** "Unconventional beyond DFT" for K and Rb depends on incommensurability, since the calculated and measured Pc2 roughly agree (E-01). The Tc plateau is real but the phase it is attributed to is not identified (B-07).

![Digitised Fig. 5 against the stated recipe and a single Gaussian](figures/fig5_check.png)

*Left: the published histogram follows the dashed independent-phase curve (the large-lattice limit), not the recipe on the stated small lattice (solid blue; see D-07). Right: one Gaussian follows the data more closely than the stated triple-Q. Redrawn from Fig. 5(e,f) of Wu et al., arXiv:2609.22794v1; digitised and overlaid with this review's calculations.*

**What would resolve it:** high-pressure X-ray diffraction between Pc1 and Pc2; the simulation code; fits of competing models to the raw spectra.

#### I-2: A correlated, non-phonon origin is not shown (E-10, E-03, E-04, E-06)

The argument is that harmonic DFT keeps the instability at M and L, so phonons are insufficient and correlations are needed. The phonon supercell and settings are not stated, so the momentum resolution near M and L is unknown (E-03). Static harmonic phonons omit anharmonicity and temperature, and no calculation with correlations is made (E-04). The proposed cooperation of non-local correlations rests on an analogy to doped monolayer TiSe2 [C-011] (E-06). The abstract's "novel correlated quantum state" therefore is not supported (E-10).

**What would resolve it:** a measured wave vector compared with anharmonic calculations, with and without correlations.

#### I-3: Van Hove fluctuations as the "effective knob" (F-06, F-03, F-07)

The evidence is K and 1/T1T at one pressure per compound. No van Hove position is measured or tuned, and no CDW property is correlated with one. K and Rb are nearly identical in K(T) although their CDW ranges differ. The model (Fig. 6c) is in arbitrary units, assigns no curve to a compound and is not overlaid on data (F-03). DFT does put a saddle point closer to the Fermi level in Cs [C-007, C-014] (F-04), but the cited ARPES study reports remarkably similar, aligned van Hove structure across the family [C-008], so the migration is not observed (F-07).

**What would resolve it:** tune filling or van Hove position at fixed pressure; overlay a compound-specific model on K(T) with a fitted orbital shift.

### 3.2 Major

#### I-4: What earlier work reports about the superconducting domes (B-03, B-05)

The paper says refs [22, 23] confirm a single dome. Ref [23] reports a shallow M-shaped double dome in RbV3Sb5 with maxima near 1.5 and 2.4 GPa [C-002]; ref [22] reports a second dome in KV3Sb5 near 22 GPa [C-001]; further work agrees [C-003, C-004]. For KV3Sb5 one dome is right below about 10 GPa. The paper's own RbV3Sb5 points resemble the shallow M. What holds is narrower: no deep, CsV3Sb5-like suppression of Tc occurs below about 3 GPa.

**What would resolve it:** restate with the pressure window and what the cited papers report.

## 4. Minor and cosmetic points

- B-04: the introduction says Tc rises monotonically; both cited sources report a maximum.
- D-07: the stated 80×80×12 lattice with δ = 0.005 cannot reach incommensuration; the Fig. 5 histograms correspond to a much larger lattice. State what was used.
- F-04: say that the ARPES study [C-008] reports a common van Hove alignment, not merely an unresolved one.
- D-06: "2:1:1" for RbV3Sb5 should read 2:2:1.
- E-08: 8/3 a0 is attributed to ref [24], whose preprint says 4a0.
- E-09: the TiSe2 phase diagram is against doping in a monolayer.
- B-01, B-06: KV3Sb5 has no unique Tc maximum within the reading error.
- A-04: no pressure uncertainty; the phonon frequency 2.82×10^-4 MHz has a wrong unit; Fig. S1 labels differ from the text.
- E-02: calculated and measured Pc2 agree only to within about 0.7 GPa.
- E-05: no weak-coupling prediction is given for the amplitudes.
- F-02, F-05: correlation is one of several readings of the 1/T1T contrast; α = 1 lines use unreported orbital shifts.
- The RbV3Sb5 ambient spectrum is at 135.07-135.19 MHz in Figs. 3f and S3a but 134.85-134.96 MHz in Fig. 2b.
- Ref [97] volume should be 41, not 16. Refs [20] and [32] duplicate [11] and [14]. T* in Fig. 1e is not defined. Fig. 11 caption and panel widths differ.

## 6. References

[23] contradicts the single-dome statement for RbV3Sb5, and [22] does so for KV3Sb5 over its wider pressure range. [91] and [84] (preprint) support the DFT van Hove sentence; [70] supports it only through its DFT, while its ARPES finds alignment. [24] supports the DFT remark but not the 8/3 a0 period (preprint). [97] supports line shapes for independent modulations only (abstract read; full text not available). [100] supports the TiSe2 statement for a different system and tuning variable.

## 7. Methods

Spectra and relaxation measurements are sound and densely sampled. Gaps: no uncertainties on pressure, Tc, TCDW or peak positions; line-shape modelling whose stated lattice does not reproduce its figures and not compared against alternatives; no orbital shift or hyperfine sign in the Korringa analysis; no phonon settings; no data or code statement.

## 8. What would settle the open questions

1. **(Resolves I-1.)** X-ray or neutron diffraction between Pc1 and Pc2 for the wave vector and correlation length.
2. **(Resolves I-1.)** Release the simulation code and raw spectra; fit commensurate, disordered and incommensurate models with residuals.
3. **(Resolves I-3.)** Vary van Hove filling at fixed pressure and follow the second CDW.
4. **(Resolves I-2.)** Anharmonic phonon calculations with stated q resolution, with and without correlations.
5. Further local checks: 121Sb NQR or field-dependent 51V spectra across the broad line, and T1 across the line.
6. Error bars on pressure and Tc; independent orbital shift from a K-χ plot.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: double dome absent in K and Rb | established in part |
| C-08: a second CDW regime is identified in both | established |
| D-01: possible incommensurate triple-Q | established in part |
| B-07: it does not strongly suppress Tc (plateau) | established in part |
| E-01: unconventional CDW beyond DFT is common | not established |
| F-06: van Hove fluctuations are an effective knob | not established |
| E-10: a novel correlated quantum state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ambient CDW splitting | 1 | Supported | none | High |
| A-02 | Magnetic origin of the splitting | 1 | Supported | none | Medium |
| A-03 | Sample quality | 1 | Supported | none | Medium |
| A-04 | Pressure calibration | 1 | Partially Supported | Minor | Medium |
| A-05 | Tank-circuit Tc | 1 | Supported | none | Medium |
| B-01 | Tc maxima | 2 | Partially Supported | Minor | Medium |
| B-02 | Slow decrease above Pc1 | 2 | Supported | none | Medium |
| B-03 | Agreement with earlier single dome | 2 | Contradicted | Major | High |
| B-04 | Monotonic enhancement | 1 | Contradicted | Minor | High |
| B-05 | Double dome absent | 2 | Partially Supported | Major | Medium |
| B-06 | Tc maximum at phase boundary | 2 | Partially Supported | Minor | Medium |
| B-07 | Plateau with the new phase | 2 | Partially Supported | Major | Medium |
| C-01 | Anomalies at Pc1 | 2 | Supported | none | High |
| C-02 | Single line above Pc2 | 2 | Supported | none | Medium |
| C-03 | Two-step transition | 2 | Supported | none | High |
| C-04 | Phase coexistence | 2 | Supported | none | Medium |
| C-05 | New phase from broadening | 2 | Supported | none | Medium |
| C-06 | TCDW from 1/T1T | 1 | Supported | none | High |
| C-07 | CDW gap vanishes at Pc2 | 2 | Supported | none | Medium |
| C-08 | Second CDW regime identified | 2 | Supported | none | Medium |
| D-01 | Possible incommensurate triple-Q | 3 | Partially Supported | Major | Medium |
| D-02 | Most plausible candidate | 3 | Unsupported | Major | Medium |
| D-03 | Anisotropic phase revealed | 3 | Unsupported | Major | High |
| D-04 | Single- and double-Q rejected | 2 | Unsupported | Major | Medium |
| D-05 | KV3Sb5 fit | 2 | Partially Supported | Major | Medium |
| D-06 | RbV3Sb5 ratio in text | 2 | Contradicted | Minor | High |
| D-07 | Simulation as described | 2 | Contradicted | Minor | High |
| D-08 | Reproducible line-shape features | 2 | Supported | none | Medium |
| E-01 | Beyond DFT, common to the family | 3 | Unsupported | Critical | Medium |
| E-02 | DFT critical pressure | 1 | Partially Supported | Minor | Medium |
| E-03 | No incommensurate instability in DFT | 2 | Partially Supported | Major | Medium |
| E-04 | Phonons insufficient | 3 | Unsupported | Major | High |
| E-05 | Weak-coupling deviation | 2 | Unsupported | Minor | Medium |
| E-06 | Correlations cooperate with phonons | 3 | Unsupported | Major | Medium |
| E-07 | DFT on the stripe phase | 1 | Supported | none | Medium |
| E-08 | Stripe period attributed to [24] | 1 | Contradicted | Minor | Medium |
| E-09 | TiSe2 calculation | 1 | Partially Supported | Minor | High |
| E-10 | Novel correlated state | 3 | Unsupported | Critical | Medium |
| F-01 | CsV3Sb5 upturn contrast | 2 | Supported | none | High |
| F-02 | Weaker correlation in K, Rb | 2 | Partially Supported | Minor | Medium |
| F-03 | Calculated Knight shift | 2 | Partially Supported | Major | Medium |
| F-04 | High-order vHS position | 2 | Supported | none | Medium |
| F-05 | Korringa ordering | 2 | Partially Supported | Minor | Medium |
| F-06 | vHS as effective knob | 3 | Unsupported | Critical | Medium |
| F-07 | Migration of vHS | 3 | Unsupported | Major | Medium |
| F-08 | CsV3Sb5 DFT against experiment | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Du, Luo, Ortiz et al., Pressure-induced double superconducting domes and charge instability in the kagome metal KV3Sb5, Phys. Rev. B 103, L220504 (2021) | full_text | confirmed |
| C-002 | Wang, Chen, Yin et al., Competition between charge-density-wave and superconductivity in the kagome metal RbV3Sb5, Phys. Rev. Research 3, 043018 (2021) | full_text | confirmed |
| C-003 | Zhu, Yang, Xia et al., Double-dome superconductivity under pressure in the V-based kagome metals AV3Sb5 (A = Rb and K), Phys. Rev. B 105, 094507 (2022) | full_text | confirmed |
| C-004 | Du, Luo, Li et al., Evolution of superconductivity and charge order in pressurized RbV3Sb5, arXiv:2108.09434 (2021) | full_text | confirmed |
| C-005 | Zheng, Wu, Yang et al., Emergent charge order in pressurized kagome superconductor CsV3Sb5, Nature 611, 682 (2022) | full_text | confirmed |
| C-006 | Stier, Haghighirad, Garbarino et al., Pressure-dependent electronic superlattice in the kagome superconductor CsV3Sb5, Phys. Rev. Lett. 133, 236503 (2024) | abstract | confirmed |
| C-007 | Sim, Jeong, Lee, Lee and Han, Chemical effect on the Van Hove singularity in superconducting kagome metal AV3Sb5 (A = K, Rb, and Cs), Phys. Chem. Chem. Phys. 26, 11715 (2024) | full_text | confirmed |
| C-008 | Lan, Lei, Le et al., Common sublattice-pure van Hove singularities in the kagome superconductors AV3Sb5 (A = K, Rb, Cs), Phys. Rev. Lett. 136, 016401 (2026) | full_text | confirmed |
| C-009 | Blinc and Žumer, NMR line shapes and relaxation in incommensurate systems with a multiple-q modulation, Phys. Rev. B 41, 11314 (1990) | abstract | confirmed |
| C-010 | Song, Zheng, Yu et al., Orbital ordering and fluctuations in a kagome superconductor CsV3Sb5, Sci. China Phys. Mech. Astron. 65, 247462 (2022) | full_text | confirmed |
| C-011 | Novko, Torbatian and Lončarić, Electron correlations rule the phonon-driven instability in single-layer TiSe2, Phys. Rev. B 106, 245108 (2022) | full_text | confirmed |
| C-012 | Clogston and Jaccarino, Susceptibilities and negative Knight shifts of intermetallic compounds, Phys. Rev. 121, 1357 (1961) | abstract | corrected |
| C-013 | Parlinski, Li and Kawazoe, First-principles determination of the soft mode in cubic ZrO2, Phys. Rev. Lett. 78, 4063 (1997) | abstract | confirmed |
| C-014 | Wenzel, Ortiz, Wilson et al., Optical study of RbV3Sb5: multiple density-wave gaps and phonon anomalies, Phys. Rev. B 105, 245123 (2022) | full_text | corrected |
| C-015 | Wang, Wang, Poon et al., Giant critical current peak induced by pressure in kagome superconductor RbV3Sb5, arXiv:2511.21195 (2025) | full_text | confirmed |
| C-016 | Wang, Wang, Yip et al., Discovery of a new phase in thin flakes of KV3Sb5 under pressure, arXiv:2502.14347 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened for the sources read as preprints (C-001 to C-003, C-005, C-007, C-008, C-010, C-011, C-014). The findings on domes, the van Hove sentence and the 4a0 period rest on preprint text.
- C-006, C-009, C-012 and C-013 were read as abstracts only.
- The line-shape tests use traces digitised from the paper's figures, not raw data; residual differences below about 0.005 are not meaningful. The recipe recomputation assumes the basis and site positions as printed; a different code could differ. The fit residuals shift by up to about 0.01 with the digitisation calibration and fitting choices.
- Raw data and code were not available. Spectra at 0.77 GPa could not be read finely enough to judge the small central feature.
- Background references without printed identifiers were not record-checked.
