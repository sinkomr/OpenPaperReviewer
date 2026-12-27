# Phase 5: Methods deep-dive

## Topic 1: Samples and replication

**What the paper does.** Self-flux crystals "as described in Ref. [26]", ~1 × 1 × 0.01 mm³ (p1, Fig. 1e). No XRD, composition or phase check; number of crystals, and which crystal each figure comes from, not stated.

**What standard practice requires.** Characterization of the measured crystals and a statement of which specimen each data set comes from (P-50–P-53, T-CRYSTAL-GROWTH); results on more than one crystal where a property is compared with other laboratories (P-46, P-47).

**Assessment.** Gap. This matters because the paper's crystal differs from the earlier report [26] [C-001] in two inputs that drive the analysis: the 2 K Hall density (1.3×10²⁰ vs ~10¹⁹ cm⁻³) and γ (90 vs 75 mJ/mol K²), and the Cp anomaly at TF is sharp here but "a subtle kink" in [26]. Whether ρ, Hall, S, ν, κ and Cp come from the same crystal determines whether n, µ and γ can be combined into m*, EF and Syx^sc.

**Claims affected.** A-01, B-06, C-06, D-04, E-01.

**What would close it.** State which crystal(s) each figure used; show XRD and composition; repeat S(T) and ν(T) on a second crystal.

## Topic 2: Thermoelectric and thermal measurements

**What the paper does.** One-heater, two-thermometer configuration for Sxx and Syx; antisymmetrization of Syx; steady-state κ with stated ±5% losses and ±10% geometry (p2). The text says the set-up is "illustrated in Fig. 2(a)", but no schematic appears there.

**What standard practice requires.** Thermometer type and calibration, ΔT used, slope method, lead correction for S (P-25, P-23); a heat-loss estimate method (P-24).

**Assessment.** Gap in disclosure, not in visible data quality. Raw Syx(B) sweeps are shown and are clean and odd in field (Fig. 3a), and Sxx at 0 and 9 T agree, which is sound practice. But the Seebeck procedure and the κ loss estimate cannot be checked (A-02).

**Claims affected.** A-02, C-01, C-02, D-01 (disclosure only; no verdict depends on it).

**What would close it.** A methods paragraph with thermometry, ΔT/T, lead correction and the heat-loss estimate; restore or remove the reference to the schematic.

## Topic 3: Single-band analysis of Hall data and the effective mass

**What the paper does.** Single-band n and µ from ρyx (Fig. 1e,f), used for η in Eq. (3), for kF, EF and µ in Eq. (4); m* = γ/γ0 with γ0 from the free-electron DOS at the Hall n (p5).

**What standard practice requires.** A test of the single-carrier assumption (P-31) and propagation of the model's uncertainty into derived quantities (P-22). Behnia [C-005] notes that a single Fermi energy is questionable in multiband metals.

**Assessment.** Gap, and the most consequential one. All of SN*, EF, Syx^sc and the Fig. 3(c) point use m* = 60 m0, which assumes the electron band seen in the Hall effect carries the whole Sommerfeld coefficient. In a system whose γ is dominated by flat-band states and whose Hall response is from dispersive carriers, this is not given. The paper acknowledges these approximations as "large uncertainties" but does not quantify them; the qualitative conclusions D-06, D-07 rest on them.

**Claims affected.** C-05, D-04, D-05, D-06, D-07, D-08.

**What would close it.** An independent mass for the Hall carriers (ARPES band velocity of the dispersive pocket, quantum oscillations), or a two-band fit of ρxx, ρyx and the thermoelectric tensor; the S/T slope as an independent EF.

## Topic 4: Model fitting (Hamann, Debye, universal scaling)

**What the paper does.** Six-parameter modified Hamann fit below 70 K (Eq. 1); Cp = γT + βT³ below ~10 K; three-parameter Eq. (5) fit to 30–80 K.

**What standard practice requires.** Parameter uncertainties and correlations, residuals, free-parameter count matched to the data, model comparison (P-40–P-45) [model-fitting card].

**Assessment.** Gap. No parameter carries an uncertainty, no residuals are shown, and no alternative form is compared. The fits do reproduce the data (recomputed in B-03, C-06, D-09), and the paper presents TK and the scaling as phenomenological, which is the appropriate reading. Their discriminating power is low (B-03, D-09).

**Claims affected.** B-03, C-06, D-09, D-10.

**What would close it.** Covariance-based uncertainties, residual plots, and the sensitivity of TK and T* to the fit window.

## Topic 5: Controls and alternatives for the headline attribution

**What the paper does.** Attributes the enhancement below TF to hybridization by temperature coincidence with other groups' ARPES and µSR, bracketing diffusion estimates, and a phonon-drag window; discusses phonon drag quantitatively (C-07, C-09) and field dependence (C-10, C-11).

**What standard practice requires.** A comparison in which the effect should be absent (P-7) and alternatives tested by measurement (P-9).

**Assessment.** Gap. Phonon drag is handled carefully and honestly (its magnitude is declared undetermined). The magnetic alternative, which coincides in temperature and has a Cp anomaly in this crystal (E-01), and multiband transport are not tested. [29] itself reports coherence and short-range AFM onset together [C-002]. No reference compound or tuning parameter is used.

**Claims affected.** C-03, D-03, D-10, F-01, F-02.

**What would close it.** Thermoelectric data on a non-hybridized analogue (e.g. CsV6Sb6) in the same set-up, or under a tuning parameter that separates the magnetic onset from the coherence crossover.

## Topic 6: Consistency between quantities and figures

**What the paper does.** Derives many numbers from measured inputs.

**What standard practice requires.** P-3–P-5: same values everywhere, recomputable numbers, figures that show what the text says.

**Assessment.** Sound for most numbers: γ0, m*, EF, ΘD, vs, q/2kF, SN0, SN*, Zeeman energy, ν/T and the Hamann curve all recompute (see Phase 7). Three discrepancies: the sign of Syx in Fig. 3(b) vs 3(a) (D-02); the missing schematic in Fig. 2(a); and ℓph in Fig. 2(d) about 2.3 times larger than 3κph/(Cph vs) recomputed from Fig. 2(b,c) with the stated vs and V (C-09). The last does not affect any conclusion because ℓph is used only qualitatively.

**Claims affected.** C-09, D-02.

**What would close it.** Correct or explain the sign convention and the ℓph normalization.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** P-1, P-2.

**Assessment.** Gap. The analysis is described well enough to repeat (equations and parameters given), but no data are available.

**Claims affected.** none (no verdict depends on it).

**What would close it.** A data-availability statement and deposited curves.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis detail | complies | Topic 7 (equations and parameters given) |
| P-3 | Same value everywhere | complies | Topic 6; TF, Tp consistent within rounding |
| P-4 | Numbers recomputable | complies | Topic 6; Phase 7 numbers |
| P-5 | Figures show what text says | departs | D-02; Topic 2; Topic 6 |
| P-6 | Separate measurements differ | complies | C-10 (0 T, 9 T curves distinct below 250 K) |
| P-7 | Control where effect absent | departs | Topic 5 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 4 (fit windows chosen without stated rule) |
| P-9 | Alternatives tested | departs | Topic 5; C-03, D-03 |
| P-10 | Tier-3 evidence strength | not applicable | no tier-3 claim |
| P-11 | Independent lines of evidence | departs | F-01 (spectroscopy only by citation) |
| P-12 | Conclusions matched to results | departs | F-01 ("reveal" vs "most likely") |
| P-13 | Values beyond limits | complies | D-04 (m* = 60 m0 large but within heavy-fermion range) |
| P-14 | Processing steps described | complies | A-03 |
| P-15 | Unprocessed data shown | complies | Fig. 3(a) field sweeps |
| P-16 | Robustness to processing choices | departs | Topic 3, Topic 4 |
| P-17 | Number of samples stated | departs | Topic 1 |
| P-18 | Effect sizes with uncertainties | departs | Topic 4 |
| P-19 | Analysis choices disclosed | complies | fit windows stated (below 70 K, 30–80 K) |
| P-20 | Scatter fits measurement | complies | D-01 (noise ~±0.2 µV/K, consistent across sweeps) |
| P-21 | Uncertainty stated | departs | Topic 4; only κ has one |
| P-22 | Uncertainty propagated | departs | Topic 3 |
| P-23 | Calibration described | departs | Topic 2 |
| P-24 | Heat-flow accounting | not enough detail to tell | A-02 |
| P-25 | Seebeck probe method | not enough detail to tell | Topic 2 |
| P-26 | Lorenz number justified | complies | C-08 (κel small for any reasonable L) |
| P-27 | Other carriers/phonons excluded for Nernst | departs | D-03 |
| P-28 | Terminal configuration, ohmic contacts | not enough detail to tell | B-01 |
| P-29 | Geometry conversion | not enough detail to tell | A-02 |
| P-30 | Hall offsets | complies | A-03 |
| P-31 | Single-band model tested | departs | Topic 3 |
| P-32 | Current homogeneity | not enough detail to tell | Topic 2 |
| P-33 | Excitation and heating | not enough detail to tell | Topic 2 |
| P-34 | Sample mass and share | not enough detail to tell | C-06, E-01 |
| P-35 | Addenda subtraction | not enough detail to tell | C-06 |
| P-36 | Thermal contact | not enough detail to tell | E-01 |
| P-37 | Sharp-transition data taking | not enough detail to tell | E-01 |
| P-38 | Lattice/Schottky backgrounds | departs | C-06 (fit-range sensitivity not shown) |
| P-39 | Anomaly size and entropy | departs | E-02 |
| P-40 | Model choice, parameter count | departs | Topic 4 |
| P-41 | Correlated parameters | departs | B-03 |
| P-42 | Residuals | departs | Topic 4 |
| P-43 | Model comparison | departs | D-09 |
| P-44 | Fixed parameters stated | complies | r = 0, constant m*, stated |
| P-45 | Fitted uncertainties | departs | Topic 4 |
| P-46 | Samples measured | departs | Topic 1 |
| P-47 | Comparison with other labs | departs | Topic 1 (differences with [26] not discussed) |
| P-48 | Eq. (4) regime | departs | D-06 (T/TF ~ 0.55 at 20 K) |
| P-49 | Scaling T* fixed or fitted, range | complies | D-09 (fitted, as in [56]; range as in [56]) |
| P-50 | Growth route | complies | A-01 (by reference to [26]) |
| P-51 | Flux residues | not enough detail to tell | Topic 1 |
| P-52 | Measured composition | departs | Topic 1 |
| P-53 | Which sample each measurement | departs | Topic 1 |
| P-54 | Order parameter at transition | departs | E-02 |
| P-55 | Transition or crossover | not enough detail to tell | E-02 |
| P-56 | Bulk signature and volume fraction | departs | E-02 (Cp sharp vs 45% µSR fraction elsewhere) |
| P-57 | Width of transition | not enough detail to tell | E-01 |

## Effect on verdicts

No verdict changed.
