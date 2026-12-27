# Review of "Industrial RPCVD growth of high-purity 28Si epilayers with 29Si content below 30 ppm for high-fidelity electron spin qubits"

| | |
|---|---|
| Paper | arXiv:2611.11405v1 (the PDF is headed "High-purity 28 Si epilayers (29 Si ≤ 30 ppm) by industrial RPCVD for high-fidelity electron spin qubits"; the arXiv listing carries the title above) |
| Notices on the paper | none found (arXiv abstract page, 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an ≈ 83 nm 28Si epilayer grown by RPCVD from enriched silane on float-zone silicon, a vacuum-anneal series on a 10 nm/10 nm isotope superlattice, Hall-bar magnetotransport, and one Si-MOS double-dot qubit. The growth result is real and good: a strongly enriched layer, 28Si ≈ 99.996–99.997 %, with 29Si in the few-tens-of-ppm range, atomically smooth. The headline numbers around it are weaker than stated. The "29 ppm" label is below what the plotted trace reads (≈ 37 ± 5 ppm) and has no uncertainty; the "below 950 °C" thermal window is narrower than claimed (the top layer is already changed at 950 °C, nothing is tested between 850 and 950 °C, and the device thermal steps are not stated); the quantum lifetime in the abstract cannot be reproduced from the SdH trace shown; and the qubit measures T2* = 0.62 µs, which is the natural-silicon level the paper itself quotes. The interleaved RB fidelities of ≈ 99.9 % do follow from the plotted decays. The most important reason: the paper's closing claim of a route to "high-coherence" qubits is not backed by its own coherence data.

**In plain language.** The authors grew very pure silicon-28 layers in an industrial-type reactor, which is useful because spin qubits in silicon last longer when the magnetic silicon-29 atoms are removed. The layers are clean and smooth, and the authors also showed that heating to about 950 °C or more damages them, which matters for chip making. But the one qubit they built did not live longer than qubits in ordinary silicon, so the paper has not yet shown that the new material helps, and a few of its numbers (how pure, how hot the layers can be, how long the qubit coherence lasts) are stated more precisely, or more strongly, than the data allow.

## 2. What the paper establishes

- A-02, A-05, A-07: an ≈ 83 nm epilayer was grown by RPCVD on FZ-Si from a precursor assayed at 99.99772 ± 0.00025 % 28Si, with a surface RMS of 0.07–0.08 nm.
- A-01 (narrowed): the layer is highly enriched, 28Si ≈ 99.996–99.997 % and 29Si at the few-tens-of-ppm level, consistent with the precursor assay.
- B-01 and the narrower form of B-04: AFM and SIMS show that the 10 nm/10 nm superlattice is unchanged within the instrument's resolution after 850 °C, 5 min in vacuum; the surface pits at 950 °C and the collapse at 1050–1150 °C are as shown.
- C-04 and the shape of C-01: the Hall-bar 2DEG has a peak mobility of ≈ 12.9 × 10^3 cm²/Vs and an effective mass of 0.187 m0, comparable to earlier industrial 28Si/28SiO2 stacks (C-001).
- D-01, D-02, D-03, D-05, E-05: a double dot with coherent Rabi oscillations was made; the Ramsey and Hahn-echo decays are reproduced by the quoted fits (T2* = 0.62 ± 0.02 µs, T2 Hahn = 28.8 ± 0.9 µs); the interleaved X and Y gate fidelities of ≈ 99.9 % (printed 99.91 and 99.90 %, about ± 0.08 point from the scatter of the plotted points) follow from the plotted RB decays and the paper's formula; hyperfine dephasing in natural silicon is the established motivation.
- Done well: the paper reports the precursor isotopic assay with uncertainties; the annealing series spans from no change to complete destruction, with AFM and SIMS on the same type of sample; the Ramsey/echo analysis states the fit model and stretch exponents; the interleaved RB values are reproducible from the plotted points.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The qubit data do not show a coherence benefit, and the dephasing is attributed to nuclear spins without a test (E-01; D-04 is Minor)

The paper's introduction gives T2* ≈ 1 µs for natural silicon, and the device has T2* = 0.62 µs (Fig. 6c). Dots at ≈ 800 ppm 29Si reach T2* = 120 µs (C-002, Si-MOS) and 20 µs (C-003, Si/SiGe), and C-003 attributes the latter to charge noise. Scaling those hyperfine-limited values with the inverse square root of the 29Si fraction to ≤ 40 ppm gives an expected nuclear-limited T2* of ≈ 70–540 µs (a calculation with a stated assumption, D-04); so nuclear spins cannot be what sets 0.62 µs here, and "consistent with the efficient refocusing of slowly fluctuating nuclear-spin and charge noise" is not tested (no noise spectroscopy, CPMG, or control device). The attribution sentence itself is hedged and no conclusion rests on it alone, so D-04 is Minor; the Major rating is carried by E-01. The abstract's closing sentence, that the results "establish industrial RPCVD as a promising route toward high-coherence … silicon spin qubits", therefore holds for "highly enriched material that supports a working qubit", not for "high-coherence". What would resolve it: a natural-silicon control device of the same design, noise spectroscopy on this device, and the wafer structure and thermal budget of the device wafer.

#### I-2: The "29Si below 30 ppm" bound has no stated uncertainty and the plotted trace reads higher (A-01)

Fig. 1a labels 29 ppm; the plotted 29Si trace between 10 and 80 nm reads ≈ 37–39 ppm (± 5) with large point-to-point scatter (≈ 19–130 ppm), and the 30Si "1 ppm" sits on a flat floor. The text states the values are nominal with uncertainty rising near the detection limit, but no detection limit, standard or uncertainty is given. The 28Si purity 99.997 % is robust to this (99.996 % with 39 ppm), the sub-30 ppm bound in the title is not. What would resolve it: SIMS conditions, detection limit and uncertainty, with the mean taken over a stated depth range.

#### I-3: The thermal-budget window is narrower than stated and the vacancy-injection mechanism is not measured (B-03, B-04)

At 950 °C, 5 min, the top 10 nm layer in Fig. 4 shows its 29Si minimum rise from ≈ 7 × 10^-3 % to ≈ 0.8 % (≈ 110×) and its 28Si maximum fall from 99.99 % to ≈ 98.7 %, with surface pits (Fig. 3c) (already at 850 °C that 29Si minimum is ≈ 2.7× higher); yet the abstract says the structure "remains intact" below 950 °C and the text calls the 850–950 °C interval "continuous and intact". There is nothing between 850 and 950 °C, no time series, one sample per point, and no statement of whether the Hall-bar or qubit process (thermal oxide, 2 × 10^15 cm^-2 P implant and its activation, ALD) stays below the window; the device flow of C-001 includes a 1000 °C activation anneal. Separately, the abstract's "injection of non-equilibrium vacancies" is not measured by anything in the paper, and the Fig. 3 caption ("vacancy aggregation") and text (SiO desorption voids) differ. What would resolve it: an anneal series at 800–950 °C at several times, SIMS on the processed device wafer, and a vacancy-sensitive measurement if vacancy injection is retained.

#### I-4: The quantum scattering time in the abstract cannot be reproduced from the SdH data shown, and Fig. 5 is not self-consistent (C-02)

With τq = 0.659 ps and m* = 0.1872 m0, µq = 0.62 m²/Vs and the Dingle factor at 0.5 T is ≈ 4 × 10^-5; Fig. 5d shows oscillations of ≈ 3 % of ρ0 at 0.53 T, about 100 times larger. A Dingle-type fit to the resolved maxima gives τq ≳ 1.3 ps (± 15 %). No Dingle plot or temperature is shown, and the SdH trace (labelled Vg = 2.5 V) implies n ≈ 5.4 × 10^11 cm^-2 from its Hall plateau, against ≈ 1.7 × 10^12 cm^-2 at 2.5 V in Fig. 5b. What would resolve it: the Dingle plot with density, temperature and fit range.

## 4. Minor and cosmetic points

- A-03: the 83–92 nm transition cannot be called a "diffusion-limited interface formed during growth" without separating SIMS mixing (Minor).
- A-04: "atomically abrupt interfaces" is not what SIMS of 10 nm layers with stated instrumental smoothing can show; layers 2 and 3 reach only 98.95 %; the cited [12] (opened in Phase 7, C-007) finds ToF-SIMS interface widths well above atom-probe widths in a Si/SiGe well, which agrees (Minor).
- A-06: "strain-free, defect-free" rests on three few-nm HRTEM fields of unclear sample (Minor).
- B-02, B-05, B-06: the oxide-decomposition model is consistent with the pits but not "validated"; the 1050 °C profile flattening coincides with 2.6 nm RMS roughness and is not separable from bulk diffusion; "liquid-like" and bulk-mixing statements at 1150 °C are unsupported (SIMS over islands plus exposed substrate gives natural abundance) (Minor).
- B-07: the cited self-diffusion references could not be opened (Cannot Evaluate, Minor).
- C-01: the temperature of the Fig. 5 traces is "∼1.5 K" in the abstract and "10 mK to 2700 mK" in the text; one device (Minor).
- C-03: "classically reported value" mislabels a measured value from another device; Γ is 498 µeV in the text and 499 µeV in the abstract (Minor; the 499 value is ħ/2τq).
- C-05: τt = 1.48 ps does not follow from µ = 12,858 cm²/Vs and m* = 0.1872 m0, which give 1.37 ps (Contradicted, Minor).
- C-06: B_eff is marked at ≈ 0.33 T in the figure, "0.5 T" in the text, and the text speaks of "1–3 T" (Minor).
- C-07, C-08: [21] lists higher mobilities (14–23 × 10^3 cm²/Vs) than the device's; "among the cleanest" and "strongly demonstrate … high-coherence spin-qubit devices" outrun the Hall-bar data (Minor).
- D-04: the attribution of the 47-fold echo gain to "nuclear-spin and charge noise" is untested, and a nuclear origin is unlikely at ≤ 40 ppm (Unsupported, Minor; lowered from Major in Phase 7, see `07_verification.md`).
- D-05 (Supported): the interleaved X and Y fidelities (99.91 and 99.90 %) are reproduced from the plotted RB decays, but no error bars, sequence counts or confidence-interval values are shown, the second decimal is not resolved (about ± 0.08 point, 95 %), and the reference value 99.70 % is 99.43 % per Clifford by the paper's own formula (it matches a per-gate normalisation the paper does not state).
- D-06: fidelity is comparable to the cited 28Si dots; T2* and T2 are 30–190× and ≈ 40× shorter (Minor).
- E-02: wafer-scale uniformity is not shown (the paper says so); the closest industrial precedent [11] is not named in the sentence (Minor).
- E-03: the "collaborating group" qubit is uncited (Minor). E-04: [6] does not state "≈ 1 µs in natural silicon" (Minor).
- Cosmetic: reference [11] is given as "Sabbagh, D. et al., … 118–125"; the Crossref record for that title is Mazzocchi, V. et al., 509, 1–7 (C-004, record only). Reference [23] is never cited in the text. The arXiv title differs from the PDF title. The PDF's "MOS-gated" hyphenation in one quoted sentence breaks text matching only.

## 5. Concerns raised at intake

None: this was a standard, automated review; the intake question was not asked.

## 6. References

Opened in full: [21] (C-001) supports a 480 µeV Γ and comparable mobility but lists higher mobilities, so "among the cleanest" is not supported (Supports in part); [6] (C-002) gives T2* = 120 µs at 800 ppm and 360 ns for a natural-Si/SiGe dot but not "≈ 1 µs" (Supports in part); [26] (C-003) gives T2* ≈ 20 µs at ≈ 800 ppm, charge-noise-limited, 99.926 % fidelity (Supports in part for D-06). Opened in Phase 7: [7] (C-008) is a bulk donor-spin ensemble study, not a gate-fidelity demonstration (D-06); [12] (C-007) finds ToF-SIMS interface widths well above atom-probe widths (A-04). Record only (unverified): [11] (wrong first author and pages in the paper's list; C-004), [16] and [14] (C-005, C-006; contents not reached, so B-07 is Cannot Evaluate), and [15], [17], [18], [10], [31] (C-009 to C-013; mentioned only in passing, none carries a verdict). Phase 1's record check of 34 other references with a DOI found matches (not repeated in Phase 7); [31] carries a correction notice in its record (background only); [23] is uncited.

## 7. Methods

Growth and SIMS (Topic 1): precursor assay with uncertainties is good practice; SIMS conditions, detection limit and chemical impurities are missing. Structure (Topic 2): AFM sound; "defect-free" rests on nm-scale HRTEM. Anneal design (Topic 3): informative at the failure end, but sparse at the window itself. Device process (Topic 4): thermal steps unstated. Magnetotransport (Topic 5): mobility curve and LK mass fine; Dingle, density and temperature gaps. Qubit (Topic 6): raw fits reproduce plotted decays and the interleaved RB values; RB error bars, the per-Clifford versus per-gate convention, noise source and control device missing. Statistics (Topic 7): fit errors only. Availability (Topic 8): no data statement; supplementary information not supplied (one detail).

## 8. What would settle the open questions

1. The Dingle plot with density and temperature, and a table of n, ρxx(0), µ, T for the Fig. 5 traces (resolves I-4).
2. RB data with error bars, sequence counts, fit results and the per-Clifford or per-gate convention of the 99.70 % reference (a reporting gap in D-05, not a Major finding).
3. A natural-silicon control device and noise spectroscopy on the present device (I-1). Together with item 1, this is the smallest set that resolves the Major findings on the qubit and transport (there are no Critical findings).
4. SIMS metadata: detection limit, standards, uncertainty and the averaging range for 29Si (I-2).
5. A time series at 800–950 °C and SIMS on the processed device wafer, with the thermal steps of the device flow (I-3).
6. A vacancy-sensitive measurement, if the vacancy-injection statement is kept (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 99.997 % purity, 29Si below 30 ppm | established in part |
| B-04: thermal-budget window below 950 °C | established in part |
| D-03: T2* = 0.62 µs and T2 Hahn = 28.8 µs | established |
| D-05: interleaved RB fidelities up to 99.9 % | established (reproduced from the plotted decays; no error bars shown) |
| E-01: industrial RPCVD as a route to high-coherence, high-fidelity qubits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 28Si purity 99.997 % and 29Si "below 30 ppm" | 2 | Partially Supported | Major | Medium |
| A-02 | precursor assay | 1 | Supported | — | Medium |
| A-03 | transition width at the substrate interface | 1 | Partially Supported | Minor | Medium |
| A-04 | "atomically abrupt interfaces" | 2 | Unsupported | Minor | High |
| A-05 | surface roughness | 1 | Supported | — | High |
| A-06 | "strain-free, defect-free" | 2 | Partially Supported | Minor | Medium |
| A-07 | industrial RPCVD growth on FZ-Si | 1 | Supported | — | Medium |
| B-01 | AFM after vacuum anneals | 1 | Supported | — | High |
| B-02 | oxide decomposition model "validated" | 2 | Partially Supported | Minor | Medium |
| B-03 | "injection of non-equilibrium vacancies" | 2 | Unsupported | Major | High |
| B-04 | thermal-budget window "below 950 °C" | 2 | Partially Supported | Major | Medium |
| B-05 | "long-range bulk diffusion" at 1050 °C | 2 | Unsupported | Minor | Medium |
| B-06 | 1150 °C dewetting | 2 | Partially Supported | Minor | Medium |
| B-07 | self-diffusion mechanisms near 950 °C | 1 | Cannot Evaluate | Minor | Low |
| C-01 | peak Hall mobility | 2 | Partially Supported | Minor | Medium |
| C-02 | quantum scattering time 0.659 ps | 2 | Unsupported | Major | Medium |
| C-03 | comparison of Γ with a cited value | 1 | Partially Supported | Minor | High |
| C-04 | effective mass | 1 | Supported | — | Medium |
| C-05 | transport relaxation time | 1 | Contradicted | Minor | High |
| C-06 | onset of oscillations | 1 | Partially Supported | Minor | Medium |
| C-07 | "among the cleanest reported" | 2 | Partially Supported | Minor | High |
| C-08 | "strongly demonstrate … high-coherence spin-qubit devices" | 2 | Partially Supported | Minor | Medium |
| D-01 | double quantum dot on the enriched structure | 1 | Supported | — | Medium |
| D-02 | Rabi oscillations | 1 | Supported | — | High |
| D-03 | T2* and Hahn-echo T2 | 2 | Supported | — | Medium |
| D-04 | attribution of the echo gain to nuclear-spin and charge noise | 2 | Unsupported | Minor | Medium |
| D-05 | RB single-qubit fidelities | 2 | Supported | — | Medium |
| D-06 | "competitive with early single-qubit demonstrations on laboratory-grown 28Si [7,26]" | 2 | Partially Supported | Minor | Medium |
| E-01 | "establish industrial RPCVD as a promising route toward high-coherence, high-fidelity silicon spin qubits" | 2 | Partially Supported | Major | Medium |
| E-02 | "approaching the level of specialized laboratory enrichment" | 2 | Partially Supported | Minor | Medium |
| E-03 | uncited "ultrafast coherent qubit operation in a collaborating group" | 1 | Unsupported | Minor | High |
| E-04 | "≈ 1 µs in natural silicon) [6]" | 1 | Partially Supported | Minor | High |
| E-05 | nuclear spins limit dephasing | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sabbagh et al., Phys. Rev. Appl. 12, 014013 (2019), arXiv:1810.06521 | full text | confirmed |
| C-002 | Veldhorst et al., Nat. Nanotechnol. 9, 981 (2014), arXiv:1407.1950 | full text | confirmed |
| C-003 | Yoneda et al., Nat. Nanotechnol. 13, 102 (2018), arXiv:1708.01454 | full text | confirmed |
| C-004 | Mazzocchi et al., J. Cryst. Growth 509, 1 (2019) (the record behind the paper's reference [11]) | metadata | unverified |
| C-005 | Bracht, Haller, Clark-Phelps, Phys. Rev. Lett. 81, 393 (1998) | metadata | unverified |
| C-006 | Tromp et al., Phys. Rev. Lett. 55, 2332 (1985) | metadata | unverified |
| C-007 | Klos et al., Adv. Sci. 11, 2407442 (2024), arXiv:2405.19974 (the paper's [12]) | full text | confirmed |
| C-008 | Tyryshkin et al., Nat. Mater. 11, 143 (2012), arXiv:1105.3772 (the paper's [7]) | full text | confirmed |
| C-009 | Watkins and Corbett, Phys. Rev. 121, 1001 (1961) (the paper's [15]) | metadata | unverified |
| C-010 | Ural, Griffin, Plummer, Phys. Rev. Lett. 83, 3454 (1999) (the paper's [17]) | metadata | unverified |
| C-011 | Thompson, Annu. Rev. Mater. Res. 42, 399 (2012) (the paper's [18]) | metadata | unverified |
| C-012 | Abrosimov et al., Metrologia 54, 599 (2017) (the paper's [10]) | metadata | unverified |
| C-013 | Zwerver et al., Nat. Electron. 5, 184 (2022) (the paper's [31]; record carries a correction) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary information (the paper refers to one for mobility power-law fits); no ancillary files; no raw data. Values read from figures carry the reading uncertainties given in `00_extraction.md`: the 29Si level is read from a log-scale trace (±5 ppm), the Dingle slope and RB decay parameters from digitised points (≈ ±15 % for the Dingle slope; the RB parameters were re-fitted in Phase 7 and carry ≈ ± 0.08 percentage point, 95 %).
- Content of references [14], [16], [17], [11], [15], [18] and [10] was not reached (paywalled or not opened); statements resting on them are marked unverified and none supports a Critical or Contradicted verdict. References [7] and [12] were opened in Phase 7 (arXiv versions).
- The comparison values for [6] and [26] come from their arXiv versions; the published versions were not opened.
- The PDF's text extraction drops some hyphens and the micro sign; quotations were matched against the extracted text.
- The one qubit device, one Hall bar and one wafer per structure shown cannot support statements about reproducibility; this is a limit of the paper and of this review.
- Phase 7 was done by a fresh sub-agent started with the tool's default model and effort settings. The tool did not report that sub-agent's model identifier or effort to the parent session, so `run.json` lists the parent's model for all phases; the sub-agent's own model and effort are not independently recorded.
