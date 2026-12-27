# Phase 5: Methods deep-dive

## Topic 1: Devices and their characterisation

**What the paper does.** Exfoliation in a glovebox, dry transfer onto pre-patterned Pt, h-BN and graphite top gate; thickness from optical contrast, "tentatively" below 10 nm (pp. 1–2).

**What standard practice requires.** Layer number for each device (AFM or Raman), electrode layout and the measurement configuration behind a sheet resistance.

**Assessment.** Gap. Encapsulation before air exposure is sound practice. Thickness, two- or four-probe wiring, the geometry factor and the axis identification are not given, and the devices differ by a factor of 12 in sheet resistance.

**Claims affected.** A-04, A-05.

**What would close it.** A device table with thickness, channel dimensions, probe configuration and Raman axis.

## Topic 2: Attribution of the gate hysteresis

**What the paper does.** Single top-gate sweeps, forward and backward, at 2 K (Fig. 1d); temperature series deferred to S3.

**What standard practice requires.** Fei et al. separate polarisation switching from density effects with two gates [C-001].

**Assessment.** Gap, limited in effect: the loops resemble published ones and the paper defines "FE hysteresis" as resistance hysteresis, but no dual-gate, sweep-rate or sweep-range test is shown.

**Claims affected.** A-07.

**What would close it.** Loops at two sweep rates and several ranges; dual-gate field reversal at fixed density.

## Topic 3: Loop area, MS and the resistance it is made of

**What the paper does.** S = ∫|R_FS − R_BS| dVg; MS = ∆S/S(0); out-of-plane data symmetrised in B (pp. 2–3).

**What standard practice requires.** A statement of how the area relates to the overall resistance, since S carries ohms, and an uncertainty from repeated loops.

**Assessment.** The integration is simple and reproducible, and the fitted values reproduce from the plotted points. Gap: S is not compared with R, and no uncertainty on S is given. The review's estimate, from the fitted ∆R at Vg = 2 V and zero-field R read from Fig. 1d (branch mean):

| Device | R(0) at 2 V (Ω) | mean ∆R(12 T) (Ω) | R(12)/R(0) | S(12)/S(0) = 1 + MS | ratio of the two |
|---|---|---|---|---|---|
| D1 | 205 | 302 | 2.47 | 5.68 | 2.3 |
| D2 | 790 | 274 | 1.35 | 2.04 | 1.5 |
| D3 | 66.6 | 191 | 3.87 | 2.81 | 0.73 |
| D4 | 655 | 396 | 1.60 | 2.43 | 1.5 |

Calculation, using one gate voltage as representative and assuming the Fig. 1d and Fig. 3 data describe the same sweeps; readings ±5% except D3 ±2%. Across all gate voltages D3 has R(12)/R(0) of about 3.4–4.6, above 2.81 throughout. So in D3 the loop grows less than the resistance: its fractional contrast falls while its absolute area rises.

**Claims affected.** B-01, C-05, E-07 (absolute statements stand).

**What would close it.** Plot S divided by the mean resistance, or ∆R_loop/R, against B for all devices.

## Topic 4: Branch-resolved power-law fits

**What the paper does.** ∆R = β B^m for each branch and gate voltage, both free (p. 3, Fig. 3, with fit error bars).

**What standard practice requires.** Comparison of measured ∆R, or of fits with a shared exponent, with the covariance of β and m; β alone has a unit that depends on m.

**Assessment.** Gap. The data behind the fits are only in S2. Evaluating β·12^m from the plotted parameters (vector data):

| Device | branch difference ∆R_BS − ∆R_FS at 12 T (Ω) |
|---|---|
| D1 | −5, −9, −12, −19, −21, +7, +39, +63, +74, +15, +8 at Vg = −6 … 4 V |
| D2 | +17, +39, +42, +72, +90, +72, +67 at Vg = −4 … 8 V |
| D3 | within −2.3 to +4.2 at all Vg (∆R 161–234 Ω) |
| D4 | −6, −35, +21, +94, +197, −6 at Vg = −6 … 4 V |

Calculation; fit uncertainties cannot be propagated without the covariance. D3's zero-field loop is under 1 Ω wide (Fig. 1d), so differences of a few ohms are the size its area growth needs; they are neither shown nor excluded. D1's +74 Ω at 2 V agrees with the loops of Fig. 2a (about +75 Ω), which checks the digitisation.

**Claims affected.** C-01 to C-05.

**What would close it.** Raw R(B) on both branches, ∆R(12 T) with uncertainties, Hall data.

## Topic 5: Field orientation and parity

**What the paper does.** B ∥ c and B ∥ I on a rotator; ±B symmetrisation for B ∥ c (p. 2).

**What standard practice requires.** Testing both in-plane directions [C-006]; reading even parity against Onsager reciprocity [C-007].

**Assessment.** Gap for B ∥ b. Symmetrisation is standard; the raw ±B loops are not available. The in-plane loops of D1 also show a resistance fall of about 2% by 12 T (Fig. 2b), which the paper does not discuss.

**Claims affected.** B-02, B-03, E-04, E-05, E-06.

**What would close it.** B ∥ b loops; the alignment accuracy; S1.

## Topic 6: Statistics, data availability and consistency

**What the paper does.** Four devices; fit uncertainties on exponents and β, m; none on S or MS. No data or code statement.

**What standard practice requires.** Repeated loops, data availability.

**Assessment.** Four devices with one qualitative outcome is a real strength for this kind of work. Gaps: no repeat-loop scatter, no data statement, supplement not posted with the preprint. Sample lists are consistent (four devices; D1 only for temperature; in-plane for D1–D3, stated).

**Claims affected.** E-08, B-04, B-05 (all stand).

**What would close it.** Post the supplement and the loop data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | complies | claims B-04, B-05 |
| P-3 | uncertainties stated | departs for S, MS, ∆R | Topics 3, 4 |
| P-4 | geometry and calibration | departs | Topic 1 |
| P-5 | null measurement | complies (B ∥ I, 300 K) | B-07, D-01 |
| P-6 | alternatives tested | departs | E-02, C-05 |
| P-7 | unprocessed data shown | not enough detail to tell (S1 missing) | B-03 |
| P-8 | robustness to processing | departs, small effect | B-06 |
| P-9 | evidence proportionate | departs for E-06 | E-06 |
| P-10 | values beyond limits | complies; none seen | — |
| P-11 | internal consistency | departs (β inference; sliding axis) | C-03, A-05 |
| P-12 | replication and scatter | complies for device count; no repeats | E-08 |
| P-13 | origin of gate hysteresis | departs | Topic 2 |
| P-14 | both in-plane directions | departs | B-02 |
| P-15 | parity and reciprocity | departs | E-04, E-05 |
| P-16 | branch difference judged from ∆R | departs | Topic 4 |
| P-17 | fractional contrast | departs | Topic 3 |

## Effect on verdicts

No verdict changed.
