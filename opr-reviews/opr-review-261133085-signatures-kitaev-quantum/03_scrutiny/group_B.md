# Group B: Temperature dependence under the 8 nm flake (9.59 mT)

Values below are read from the fitted T1 printed in Fig. S4 (on flake-1) and Fig. S6 (off flake), which are the values plotted in Fig. 2a. The flake-induced excess rate Γ_ex = 1/T1,on − 1/T1,off was recomputed by this review, interpolating the off-flake curve linearly to the on-flake temperatures:

| T (K) | T1 on (ms) | T1 off (ms, interp.) | Γ_ex (ms⁻¹) |
|---|---|---|---|
| 250 | 3.93 | ~3.7 | −0.02 |
| 199 | 5.15 | ~5.3 | 0.01 |
| 180 | 5.93 | ~7.1 | 0.03 |
| 160 | 6.86 | 7.55 | 0.01 |
| 150 | 6.25 | 7.55 | 0.03 |
| 120 | 7.10 | ~8.2 | 0.02 |
| 100 | 6.66 | 8.6 | 0.03 |
| 80 | 6.86 | ~8.3 | 0.03 |
| 70 | 6.53 | ~8.1 | 0.03 |
| 60 | 5.81 | ~8.0 | 0.05 |
| 50 | 5.45 | 7.91 | 0.06 |
| 40 | 5.84 | 8.20 | 0.05 |
| 30 | 4.75 | 8.69 | 0.10 |
| 20 | 4.63 | 9.9 | 0.12 |
| 10 | 4.71 | 12.7 | 0.13 |
| 4.3 | 3.29 | ~13.1 | 0.23 |

Fit uncertainties of ±0.15–0.4 ms translate to roughly ±0.005–0.01 ms⁻¹ in Γ_ex above 50 K.

### B-01: On and off flake alike above ~160 K

**Check.** Fig. 2a and the S4/S6 values agree: both rise from ~3–4 ms at 250–266 K to ~6–7.5 ms near 160–175 K, and Γ_ex is within ±0.03 ms⁻¹ of zero (table). The on/off spots are different NV locations, so "comparable" rests on equal baselines that are assumed rather than shown (Q-1), but the data shown support the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: High-T relaxation dominated by diamond background

**Check.** Since on- and off-flake T1 coincide above ~180 K (B-01), the flake adds no resolvable relaxation there and the temperature dependence must come from the NV/diamond environment. The specific mechanism (surface paramagnetic spins vs. phonon-limited relaxation) is not tested, but the claim is only that background dominates; Ref. [52] (not opened) is the conventional citation for phonon-limited ensemble T1.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Divergence below ~160 K and on-flake plateau

**Claim (verbatim).** "Below ~160 K, however, the on and off-flake T1 curves begin to diverge. While the off-flake T1 continues to increase upon cooling, the on-flake T1 remains nearly constant between ~160 and ~100 K, within the experimental uncertainty" (p.4)

**Internal evidence.** The on-flake plateau (6.25–7.32 ms between 160 and 80 K) is shown. The off-flake T1, however, is itself nearly flat over the same range: 7.55 (175.7 K), 7.55 (150 K), 7.99 (127 K), 8.6 (100 K), 8.15 (72 K), 7.91 (50 K) (Fig. S6). It rises by ~14% from 150 to 100 K and then falls again; it resumes a steep rise only below ~30 K. The two curves are offset by ~1–1.5 ms throughout 175–70 K (Γ_ex ≈ 0.01–0.03 ms⁻¹, table), rather than diverging from ~160 K.

**Literature.** Not applicable.

**Alternatives.** A constant offset between two NV spots could come from different intrinsic NV relaxation at the two locations (Q-1) as well as from the flake.

**Standard practice.** P-35: compare rates, not raw T1; P-17: the point-to-point scatter (e.g., 95 K 7.32 vs 100 K 6.66) exceeds the quoted ±0.26 ms in places.

**Strongest reading.** Between ~175 and ~70 K, both on- and off-flake T1 are roughly flat, with the on-flake T1 shorter by ~1–1.5 ms; a small, roughly constant extra relaxation rate (~0.02–0.03 ms⁻¹) is present under the flake from ~180 K down.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S4, S6
- **Would settle it:** Γ_ex(T) with propagated uncertainties, and an off-flake reference measured within a few µm of the flake.

### B-04: Pronounced decrease below ~100 K (headline)

**Claim (verbatim).** "Our measurements reveal a pronounced decrease in the NV spin-lattice relaxation time (T1) below ∼100 K in proximity to the −RuCl3 flakes" (Abstract)

**Internal evidence.** Under flake-1 at 9.59 mT, T1 falls from 6.7–7.3 ms (80–130 K) to 5.5–5.8 ms (40–60 K), 4.6–4.8 ms (10–30 K) and 3.3 ms at 4.3 K (Fig. S4). The fall is gradual: T1 at 80 K (6.86) and 70 K (6.53) is within ~1σ of the 100 K value (6.66), so the decrease visibly begins at 60–70 K, not at 100 K. In excess-rate terms (table), the flake contribution is flat at ~0.03 ms⁻¹ from ~180 K to 70 K and grows below ~60 K, steepest below 40 K. The same qualitative drop appears under flake-2 (single-exponential T1 5.8 ms at 100 K → 1.7 ms at 50 K, Fig. S7) and flake-3 (Figs. S10a, 4a), though there the switch to a stretched exponent with falling η complicates a single T1 (D-04). Each flake was measured once.

**Literature.** Not needed for the observation.

**Alternatives.** (i) Intrinsic NV relaxation varies with temperature (off-flake T1 changes 4×), so raw T1 conflates background and flake; the paper's own off-flake curve is flat across 175–30 K, which makes the raw decrease attributable to the flake, but the onset temperature depends on treating rates. (ii) Laser heating of the absorbing flake (38 mW, Q-12) would shift the temperature axis; not checked. (iii) Point scatter beyond error bars (P-17) blurs any onset to ±20 K.

**Standard practice.** P-14, P-35: the onset should be defined on Γ_ex with uncertainties; P-15: one cooldown per flake.

**Strongest reading.** Under all three flakes, T1 decreases on cooling below ~60–80 K, by ~30% (flake-1, 9.59 mT) between ~80 K and 10 K; the flake-induced relaxation rate is small and roughly constant from ~180 K to ~70 K and grows steadily below ~60 K. A distinct onset at ~100 K is not resolved.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, S4, S6, S7, S10
- **Would settle it:** Γ_ex(T) with propagated errors from repeated cooldowns on each flake, defining the onset temperature with an uncertainty.

### B-05: Enhanced GHz-frequency magnetic fluctuations from the flake (headline)

**Claim (verbatim).** "indicating enhanced GHz-frequency magnetic fluctuations" (Abstract); "indicating an increase in the magnetic noise originating from α-RuCl3" (p.4)

**Internal evidence.** At the same nominal temperature the NV under the flake relaxes faster than the off-flake NV, and the difference grows from ~0.03 ms⁻¹ above 70 K to ~0.13 ms⁻¹ at 10 K (table). The thick flakes relax faster still (Fig. S8, Fig. 3b). Relaxation at the f− transition probes noise at ~2.6 GHz.

**Literature.** Standard NV relaxometry reasoning: a sample-induced rate tracks the noise spectral density at the NV frequency [C-009].

**Alternatives.** (i) Electric-field or charge noise from the flake surface: NV T1 is far less sensitive to electric noise and α-RuCl3 is an insulator; not tested but not favoured. (ii) Different intrinsic T1 at the on- and off-flake spots (Q-1): would give an offset, not a growth below 60 K. (iii) Laser heating of the absorbing flake (Q-12) would shift the temperature axis of the on-flake data but does not by itself create extra relaxation; untested. (iv) Magnetic noise from residues (VGE varnish, Note S1) on the flake: would be present at all temperatures.

**Standard practice.** P-6 is met in part (one off-flake reference at 9.59 mT). A field-dependence or distance-dependence check that ties the rate to the flake would be optional strengthening.

**Strongest reading.** The flakes add relaxation at the NV transition frequency (~2.1–2.6 GHz) that grows on cooling below ~60 K; a magnetic origin in the flake is the natural reading and nothing in the paper argues against it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3b, S4, S6, S8; C-009

### B-06: Temperature dependence of T1 governed by the flake's spectral density

**Claim (verbatim).** "As the dipolar coupling is temperature-independent, the temperature dependence of the NV center's T1 is governed by the variation in the noise spectral density of α−RuCl3 with temperature." (p.4)

**Internal evidence.** The paper's own Eq. 3 writes 1/T1 = (1/T1)_i + (sample term). The off-flake T1 (no RuCl3) changes from 2.95 ms at 266 K to 13.1 ms at 5 K (Fig. S6), so the intrinsic term is strongly temperature dependent. Above ~180 K the on-flake temperature dependence is entirely that of the background (B-01). Only the flake-induced part 1/T1 − (1/T1)_i follows the flake's spectral density; the raw on-flake T1 does not.

**Literature.** Not needed.

**Alternatives.** None that rescue the statement as written.

**Standard practice.** P-35: subtract the intrinsic rate before interpreting T-dependence.

**Strongest reading.** The temperature dependence of the flake-induced rate Γ_ex is governed by the flake's noise spectral density (if the coupling geometry is fixed); the raw T1 is governed by both that and the strongly temperature-dependent intrinsic relaxation.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 3; Figs. 2a, S6
- **Would settle it:** Re-plotting all on-flake data as Γ_ex(T) using an off-flake reference measured at each temperature and field.

### B-07: Dips near ~14 K and ~7 K

**Claim (verbatim).** "At lower temperatures, additional features are observed in the on-flake T1 data, including pronounced dips near ~14 K and ~7 K." (p.4)

**Internal evidence.** Fig. S4 values (ms): 6 K 3.95±0.24, 7 K 4.32±0.17, 8 K 3.75±0.2, 9 K 3.81±0.33, 10 K 4.71±0.35, 12 K 4.43±0.37, 13 K 4.23±0.29, 15 K 4.62±0.37, 18 K 4.94±0.32. The dotted lines in the Fig. 2a inset sit at ~9 K and ~13 K. There is a dip at 8–9 K of ~0.5–0.9 ms relative to 7 K and 10 K (≈2σ). The value at 7 K is a local maximum, not a dip. At 13 K the value is within 1σ of both neighbours; no dip is resolved there. Each point is a single measurement. At 27.86 mT (Fig. S5) no consistent dips appear at these temperatures (errors ±0.3–0.7 ms).

**Literature.** Transitions at ~7–8 K and ~14 K in bulk α-RuCl3 are established (refs [10]–[13], records checked; Do et al. place TN at 6.5 K in stacking-fault-free crystals [C-001]).

**Alternatives.** Point-to-point scatter of comparable size occurs elsewhere (e.g., 95 K vs 100 K differ by 0.66 ms with ±0.26 ms errors), so a single 2σ dip is within the scatter seen in the data set.

**Standard practice.** P-16, P-17, P-24: repeated temperature sweeps or a finer grid with repeated points would establish the anomalies.

**Strongest reading.** One ~2σ dip in T1 at 8–9 K, close to the lower bulk transition, in a single sweep; no resolved feature near 14 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a inset; Fig. S4
- **Would settle it:** Repeated sweeps through 4–20 K with several T1 measurements per temperature.

### B-08: Signatures of magnetic transitions

**Claim (verbatim).** "Our measurements capture signatures of magnetic transitions through distinct anomalies in T1." (p.2)

**Internal evidence.** Rests on B-07: one marginal dip at 8–9 K; no resolved feature at 14 K; the "~160 K" feature is assessed in E-01.

**Literature.** Enhanced noise near ordering transitions is expected generically (ref. [53], not opened).

**Alternatives.** As B-07.

**Standard practice.** As B-07.

**Strongest reading.** A possible T1 anomaly near the lower AFM transition, at the ~2σ level in one sweep.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 2a inset; Fig. S4
- **Would settle it:** As B-07.

### B-09: ~160 K divergence and the structural transition

**Claim (verbatim).** "The onset of this divergence near ~160 K occurs close to the structural transition of α−RuCl3, suggesting that structural change in the flake may contribute to an additional magnetic-noise contribution from the flake13,14." (p.4)

**Internal evidence.** The coincidence in temperature is real in the sense that Γ_ex becomes non-zero around 180–150 K (table), and bulk α-RuCl3 has a structural transition there (Do et al. note "The spike at 165 K is due to a structural phase transition" [C-001]). But the off-flake T1 also stops rising at ~175 K (Fig. S6), so the shape change near 160–175 K is common to both spots; whether a flake-specific change occurs there is within the scatter. Nothing measures the flake's structure.

**Literature.** [C-001] confirms a bulk structural anomaly at ~165 K. Whether it survives in 8 nm flakes is not addressed.

**Alternatives.** The ~160–175 K change of slope is present without the flake (off-flake), i.e., it can be a property of the diamond background.

**Standard practice.** P-25: cooling/warming protocol across a hysteretic transition; P-8.

**Strongest reading.** A small flake-related rate appears below ~180 K, in the same range as the bulk structural transition; a causal link is a hypothesis.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, S4, S6; C-001
- **Would settle it:** Warming vs. cooling sweeps across 140–190 K on the flake and off it, showing hysteresis only under the flake.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05 (F-05, F-06, F-07, G-03)
- Registry changes made in this phase: none
