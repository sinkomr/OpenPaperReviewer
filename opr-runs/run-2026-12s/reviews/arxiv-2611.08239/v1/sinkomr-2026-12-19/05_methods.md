# Phase 5: Methods deep-dive

## Topic 1: Samples and characterisation

**What the paper does.** Two to three crystals: thin hexagonal plates, about 3 mm wide and 0.4 mm thick, grown by arc melting and Cu-B flux (Sec. II, p. 1). Xtal1 (16 mg) and Xtal2 (4 mg) are from different batches; ac χ is on Xtal1 only. "Phase purity ... confirmed via powder X-ray diffraction", no pattern.

**What standard practice requires.** A characterisation that bears on the question asked. Here κ depends on the mean free path, and [3] (C-001) showed that annealing changes the jump and κ. So residual resistivity or RRR, annealing history and a phase check are the relevant items.

**Assessment.** Gap. The sharp transitions (Fig. 1 width about 0.01–0.02 K; the steep high-T edges in Fig. 2) indicate good bulk samples, and the full-screening amplitude in Fig. 1 is consistent with 1 − N ≈ 0.98 (A-03). But no ρ0 or RRR, no annealing information and no pattern are given.

**Claims affected.** A-01, A-02, F-01.

**What would close it.** ρ(T) with RRR for each crystal, the XRD pattern, and the annealing history.

## Topic 2: Field calibration and the zero of field

**What the paper does.** Fields are quoted to 1 Oe in the 10–55 Oe range and are set in a PPMS. No calibration, residual field or sweep protocol is stated.

**What standard practice requires.** At fields comparable to Hc ≈ 17–50 Oe, the remanent field of a superconducting magnet is a first-order correction. It is recalled here that it can be several Oe to tens of Oe and depends on the field history and the sweep direction. No source was opened in this run for the magnitude, so no finding rests on it. A reference superconductor (Pb, Sn) or a measured offset is the usual check.

**Assessment.** Gap. The paper's own data show an offset: the Fig. 3 windows are centred at about −6.5 Oe at both temperatures, and the finite-field transitions in Fig. 1 extrapolate to H = 0 at 0.07 K above the nominal zero-field Tc (about 9 Oe, ±3, of opposite sign). The Fig. 3 offset is 30–40% of Hc at 2.0 K and the up/down shift of 8 Oe is of the same size.

**Claims affected.** E-02, E-03, C-03, D-04, F-01.

**What would close it.** The residual field after zeroing, in each sweep direction, and a loop on a Pb or Sn reference.

## Topic 3: ac susceptibility in a dc field (Fig. 1)

**What the paper does.** χ′(T) at 111 Hz, ac amplitude 0.1 Oe, dc field in the ab-plane, 0–55 Oe, on Xtal1; mass-normalised (cm³/g). Only the real part is shown.

**What standard practice requires.** Both χ′ and χ″, frequency and amplitude dependence, and a sweep of χ′ against dc field at fixed T. The DPE peak should be compared with the intermediate-state expectation for the sample's demagnetisation factor, which here (N ≈ 0.1 from the stated dimensions) predicts a peak about 20 mK wide and about 50 times larger than observed, and an area 30–150 times larger (C-03). Without these the peak cannot be told from the response of a weakly pinned low-κ Type-II sample.

**Assessment.** Gap in the analysis, with sound measurement geometry: the in-plane orientation gives small N and the full screening amplitude is consistent with it.

**Claims affected.** C-02, C-03, F-01, F-03.

**What would close it.** χ″, frequency and amplitude series, and χ′(H) at fixed T.

## Topic 4: Specific heat by thermal relaxation (Fig. 2)

**What the paper does.** C(T, H) by thermal relaxation in a PPMS to 1.7 K, two crystals, H ∥ c; per mole; 3–5 points across each transition (point spacing about 0.02–0.05 K).

**What standard practice requires.** The relaxation analysis appropriate for a first-order transition (latent heat violates the assumptions of a single-τ fit), the addenda and the molar normalisation with the mass uncertainty, and the temperature step small compared with the transition. A first-order transition would be tested by the latent heat from the peak area.

**Assessment.** Gap. The data are consistent between the crystals in the normal state (4.2–4.7 mJ/mol K near 2 K), but the zero-field jumps differ by 1.6 (4.5 and 7.1 mJ/mol K), so the molar normalisation is not under control at the 40% level for the 4 mg crystal. Peak heights rest on few points. The H ∥ c geometry has a large demagnetisation factor (about 0.8 for a thin disc), which the paper does not discuss and which broadens any first-order transition into the asymmetric peaks seen.

**Claims affected.** D-02, D-03, D-04, D-05, F-01, F-03.

**What would close it.** Latent heat from the peak area compared with −(T Vm/4π) Hc dHc/dT; ΔC/γTc with γ for each crystal; and an in-plane field.

## Topic 5: Field-sweep specific heat (Fig. 3)

**What the paper does.** C(H) at 2.00 and 1.90 K, up and down, 2 Oe steps; crystal and orientation not stated.

**What standard practice requires.** The sweep rate, the number of cycles, a statement that the windows are symmetric about zero, and the crystal and orientation.

**Assessment.** Gap, as in Topic 2: the pattern is that of a rigid shift of 8 Oe with equal window widths, and cannot be told from a direction-dependent field offset. The normal-state C (3.7–3.8 mJ/mol K) is about 15% below that of Fig. 2 (4.2–4.4), which suggests a different crystal, mount or addenda.

**Claims affected.** E-01, E-02, E-03, F-01.

**What would close it.** Topic 2, plus the crystal, orientation and protocol.

## Topic 6: The classification argument (Type I against Type II)

**What the paper does.** Takes κ = 0.10–0.24 from [10, 11] and presents three signatures. It gives no κ, Hc(T) over a wide range, Hc(0), M(H) or imaging.

**What standard practice requires.** For a compound near κ = 1/√2, a magnetisation curve with demagnetisation correction, Hc(0) from the specific heat compared with the measured low-T critical field, κ from λ and ξ, and ideally imaging of the intermediate state (C-001, C-002, C-003).

**Assessment.** Gap, and the central one: the three signatures are each compatible with κ ≈ 1 (C-03, D-04, E-02), and the measured λ(0) of [3] is 14 times the calculated one in [10] (B-05).

**Claims affected.** B-05, F-01, F-02, F-03, F-05.

**What would close it.** M(H) at several T, wide-range Hc(T) and an imaging or μSR test on the crystals used here.

## Topic 7: Statistics, uncertainty and replication

**What the paper does.** No uncertainties on any quantity; no error bars in any figure; one run per condition; two crystals for C and one for ac χ.

**What standard practice requires.** Quoted quantities with uncertainties (P-3, P-4) and a statement of what was repeated.

**Assessment.** Gap, minor in its effect on the main conclusion, which turns on interpretation and not on precision. The point scatter in Figs. 1–3 (about 0.1–0.2 mJ/mol K; 0.1 × 10^-3 cm³/g) is of the size a PPMS relaxation or ac measurement gives, so the data do not show signs of over-smoothing.

**Claims affected.** C-02, D-02, D-03, D-04.

**What would close it.** Error bars from the fits and repeat runs.

## Topic 8: Availability

**What the paper does.** No data, code or supplementary material and no availability statement.

**What standard practice requires.** A repository or a stated reason (C-AVAILABILITY).

**Assessment.** Gap. The plots are low resolution (Fig. 1 is a raster of about 166 ppi), so values can only be read to about 1–2% of the axis range.

**Claims affected.** none directly.

**What would close it.** The raw data of Figs. 1–3 in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 4, 5; C-03 |
| P-3 | Uncertainty on each quantity | departs | Topic 7; D-02 |
| P-4 | Uncertainty carried to derived values | departs | B-04, D-02; Topic 7 |
| P-5 | Calibration, field zero | departs | Topic 2; E-02 |
| P-6 | Control where effect absent | departs | A-02; Topic 6 (no reference superconductor or Type-II control) |
| P-8 | Alternatives tested by measurement | departs | C-03, D-04, E-02, F-01; Topic 6 |
| P-9 | Processing steps described | not enough detail to tell | Topic 4 (relaxation fits, normalisation) |
| P-10 | Unprocessed data available | departs | Topic 8 |
| P-11 | Features robust to processing | not enough detail to tell | D-03, D-04; Topic 4 |
| P-12 | Evidence in proportion to a tier-3 claim | departs | F-01, F-02 |
| P-13 | Independent lines of evidence | complies in form, departs in substance | F-02; Topic 6 |
| P-14 | Conclusions match results | departs | F-01 (abstract "establishing" against Sec. IV "strongly suggest"), F-02, F-03 |
| P-15 | Values beyond limits or previous values | departs | B-04, B-05, F-01 (Hc(0), λ(0) against [3]) |
| P-16 | Same samples and values everywhere | departs | A-04, D-02, Topic 5 (Fig. 3 crystal; Fig. 1 caption to 100 Oe, curves to 55 Oe) |
| P-17 | Derived numbers recomputable | departs | B-04 (Eq. 1), D-02 |
| P-18 | Figures show what the text says | complies in part | C-01, C-02, D-03, E-01; caption range in Fig. 1 |
| P-19 | Separate panels show separate data | complies | A-04; Fig. 2a/2b and 3a/3b show different curves and noise |
| P-20 | Number of independent samples | departs | A-04, Topic 7 (two crystals for C, one for ac χ) |
| P-21 | Effect sizes with uncertainties | departs | Topic 7; C-03 |
| P-22 | Analysis choices disclosed | departs | Topic 5; E-02 (sweep protocol, which curves were shown) |
| P-23 | Scatter fits the measurement | complies | Topic 7 (scatter about 0.1–0.2 mJ/mol K) |
| P-24 | κ, Hc(T) and the Type-II argument of [3] | departs | B-05, F-01 |
| P-25 | M(H) and a direct intermediate-state test | departs | F-01; Topic 6 |
| P-26 | DPE amplitude and width against N; χ″ | departs | C-03; Topic 3 |
| P-27 | Latent heat from the peak area | departs | D-04, D-05; Topic 4 |
| P-28 | Field zero and sweep-direction offset | departs | E-02, E-03; Topic 2 |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts already reflect the topics above.
