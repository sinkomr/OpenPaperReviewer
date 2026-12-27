# Phase 5: Methods deep-dive

## Topic 1: Multiprobe separation of edge and bulk conduction

**What the paper does.** Fits 4 (SiO₂/Si₃N₄) or 8 (HfO₂) local and nonlocal four-probe resistances at each gate voltage with a two-parameter (σb, Ge) model from Ref. [19], weighted by 1/R, uncertainties from the covariance matrix; λ = (h/e²)Ge, taken at the CNP (S3, p.4).

**What standard practice requires.** Ref. [19] uses all 45 configurations (reducible to 12 by symmetry), shows measured and fitted resistances, and checks sign reversals of interleaved configurations as a qualitative test of edge conduction [C-001].

**Assessment.** Sound in principle; the method is published and the relation λ = (h/e²)Ge is correct, and unit checks against Fig. S1 agree with Fig. 2. Gap: fewer configurations are fitted, no fit-versus-data comparison or residuals are shown, the contact geometry entering the model is not given, and σb is resolved only above ≈0.2 µS, which is the regime of the Table S1 wafer-A values.

**Claims affected.** A-05, A-06, B-03, B-06, F-01.

**What would close it.** A figure of measured and fitted resistances for all configurations at the CNP, the contact dimensions used in the model, and σb with its detection limit at every training state.

## Topic 2: Gate-training protocol and sample history

**What the paper does.** From a pristine state, sweeps +5 V → Vg,min → +5 V, stepping Vg,min by −0.5 V (S2). Hall bars at 4.2 K only. The Corbino training is repeated at each temperature after returning Vg to 0 V, without a stated reset; the 2–10 K data come from another cooldown with a shifted training sequence (Fig. 5 caption).

**What standard practice requires.** For hysteretic gated devices: sweep rate, hold time and maximum bias stated; forward and backward sweeps shown; a defined reference state (P-22, P-29). Ref. [12] notes up/down hysteresis grows with temperature in this platform [C-004].

**Assessment.** Gap. The sweep rate and hold times are not stated. The "untrained down-sweep" reference at T > 4.2 K follows training at lower temperature, and at 30–60 K the least-trained up-sweep already exceeds it, so the high-temperature gains mix sweep-direction hysteresis and training. The paper does flag the cooldown dependence of the training sequence, which is good practice.

**Claims affected.** B-05, D-02, D-05, F-04.

**What would close it.** State sweep rates; reset the device (warming) before each temperature series, or quote gains relative to the least-trained up-sweep at each temperature.

## Topic 3: Corbino measurement

**What the paper does.** Lock-in, 10 nA at 10 Hz; ρb = 2πR/ln(D2/D1), assuming negligible contact resistance (p.6, S2).

**What standard practice requires.** Terminal configuration, contact resistance, linearity in excitation, gate leakage (P-19, P-21, P-23).

**Assessment.** Sound at low temperature: R ≈ 0.8 MΩ at 4.2 K dwarfs contact resistance; at 2 K the voltage across the hop length (≈30 V/m × 0.4 µm ≈ 0.01 meV) is far below kBT, so non-ohmic hopping is unlikely. Gap at 80–110 K, where R ≈ 1.5–3 kΩ and contact resistance, not reported, could matter for the gain ratio and the Arrhenius slope. Gate leakage is not reported; at a 0.8 MΩ device resistance even nA-level leakage would matter at 10 nA excitation.

**Claims affected.** A-07, D-02, D-04.

**What would close it.** Report terminal configuration, contact resistance at high T, gate leakage current over the sweep range, and an excitation-current check.

## Topic 4: Replication and sample size

**What the paper does.** One Hall bar per dielectric on wafer A; one Corbino disk and one Hall bar on wafer B (S1). Uncertainties are fit uncertainties.

**What standard practice requires.** Several devices per condition with the spread reported, especially where Ref. [19] found a five-fold device-to-device spread in Ge on one wafer [C-001] (P-12, P-28).

**Assessment.** Gap. Every comparison between conditions (dielectric, wafer) rests on n = 1 or 2, and no device-to-device or cooldown-to-cooldown spread is given. Within-device comparisons (training effects) are on firmer ground, because each device serves as its own reference.

**Claims affected.** B-06, C-01, F-01, F-03, F-06.

**What would close it.** Several devices per dielectric and per wafer, from one fabrication run, with the distribution of λ and ρb.

## Topic 5: Hopping analysis

**What the paper does.** Fits Mott (p = 1/3) and ES (p = 1/2) laws over 2–10 K; shows only Mott fits; chooses Mott on a slightly better fit plus the gate-screening argument; estimates ξ from gate-screened g(0) (S5).

**What standard practice requires.** Both fits with residuals or a fit statistic; parameter uncertainties and correlations; a self-consistency check of the regime (P-24 to P-27). Ref. [63] requires hop lengths ≫ d for the screened Mott regime [C-003].

**Assessment.** Mostly sound and candidly qualified: the paper says the exponent cannot be fixed over this range, and its Mott-regime self-consistency check (R ≈ 270–470 nm > 2d = 240 nm) is given. Gaps: ES fits and TES are not supplied, parameter uncertainties are absent, and κ ≈ 17.4 is not derived.

**Claims affected.** E-01, E-03, E-07.

**What would close it.** Show ES fits and TES values, with uncertainties on TM and ρ0.

## Topic 6: Activation-gap extraction

**What the paper does.** Arrhenius slope of ln ρb,max vs 1/T over 80–110 K for each Vg,min; error bars from shifting the window by ±3 points (Fig. 4c).

**What standard practice requires.** State the functional form (exp(E/kBT) or exp(E/2kBT)), show the Arrhenius plot, and confirm the temperature range is in the band-activation regime. Ref. [36]: the activation energy equals half the gap in the ideal case and reflects the gap only at the highest temperatures [C-002]; Ref. [19] used exp(−Δ/2kBT) [C-001].

**Assessment.** Gap in reporting (form not stated, Arrhenius data not shown), but the approach and the window are appropriate, and the window-shift error bars are a reasonable robustness check.

**Claims affected.** D-04.

**What would close it.** State the fitting form and show ln ρb,max vs 1/T for 80–110 K.

## Topic 7: Consistency between techniques and sections

**What the paper does.** Compares Hall-bar multiprobe and Corbino bulk values (Table S1); quotes Gedges in S3 and λ in Fig. 2.

**What standard practice requires.** Agreement in scale and units where the same quantity is obtained twice (P-3, P-4).

**Assessment.** Sound: Gedges (13 and 19 µS at −5 V) converts to λ ≈ 5.0 and 7.4 µm, matching Fig. 2; the 2D Mott estimate in S5 recomputes; Corbino and multiprobe agree within ≈13 % on wafer B. Minor inconsistencies: the HfO₂ "first training cycle" value of 5.0 µm does not correspond to a plotted point (≈4.6 µm); reference [62] duplicates [25], and [46] lacks volume and page.

**Claims affected.** B-03, B-06, F-02.

**What would close it.** Align the quoted first-cycle value with the figure; fix the reference list.

## Topic 8: Data and code availability

**What the paper does.** No statement on data or code. The multiprobe code is described in Ref. [19] but not provided.

**What standard practice requires.** A data repository for the main results and the analysis code or enough detail to reimplement it (P-1, P-2).

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit the raw resistance data (all configurations, both sweep directions, all temperatures) and the fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Multiprobe fit reimplementable | not enough detail to tell | Topic 1 |
| P-3 | Same value everywhere | complies | Topic 7; B-03 (minor first-cycle value) |
| P-4 | Derived numbers recompute | complies | B-05, E-07, D-03; E-03 not recomputable |
| P-5 | Figures show what text says | complies | B-01, B-07 (HfO₂ correlation weak) |
| P-6 | Control where effect absent | departs | D-02 (baseline mixes sweep direction); Topic 2 |
| P-7 | Alternatives tested by measurement | departs | B-06, B-08, C-01, F-05 |
| P-8 | Independent lines of evidence | departs | F-03 (edge and bulk on different devices) |
| P-9 | Conclusions match results | departs | F-03, F-04, F-06 |
| P-10 | Unprocessed data shown | departs | B-04 (down-sweep λ, nonlocal R not shown) |
| P-11 | Robustness to processing | not enough detail to tell | Topics 1, 6 (window-shift test for Egap given) |
| P-12 | Number of devices stated | complies | stated: one per condition; Topic 4 |
| P-13 | Effect sizes with uncertainties | departs | B-05, B-06, D-02, F-01 |
| P-14 | Representative-data choices disclosed | complies | Fig. 5 caption flags cooldown shift |
| P-15 | Uncertainty propagated | departs | E-07 (no uncertainty on ξ); B-05 |
| P-16 | Edge fraction of conduction | complies | A-05 (at Vg,min = −5 V only) |
| P-17 | Helical-model values in several geometries | not enough detail to tell | A-06 |
| P-18 | Nonlocal vs classical spreading | complies | Topic 1 (model includes bulk spreading) |
| P-19 | Contacts and terminal configuration | not enough detail to tell | A-07; Topic 3 |
| P-20 | Corbino geometry factor | complies | A-07 |
| P-21 | Excitation independence, heating | not enough detail to tell | Topic 3 (estimate suggests no non-ohmic effect) |
| P-22 | Sweep conditions stated | departs | Topic 2 (no sweep rate) |
| P-23 | Gate leakage reported | departs | Topic 3 |
| P-24 | Fit forms stated and justified | departs | D-04 (Arrhenius form); E-01 |
| P-25 | Parameter correlations | not enough detail to tell | E-02, E-05 |
| P-26 | Residuals and model comparison | departs | E-01 (ES fits not shown); A-06 |
| P-27 | How fit uncertainties obtained | complies | S3 covariance; Fig. 4(c) window shifts |
| P-28 | Independent preparations; other differences controlled | departs | A-01, B-06, F-01 |
| P-29 | Sample history stated | departs | D-02; Topic 2 |

## Effect on verdicts

No verdict changed.
