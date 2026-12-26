# Group E: Field-dependent transport

Re-read before this group: Sec. II.C (field measurements), Sec. III.D (second part), Eq. (1), Fig. 6 (viewed at 300 and 600 dpi). Reference deep-dives for refs. 10, 11 and 13 were written before these verdicts (Phase 4 files).

### E-01: H0 = 4220 Oe for a = 70 nm

**Check.** Φ0/a² = 2.0678 x 10^-15 Wb / (70 x 10^-9 m)² = 0.4220 T, which is 4220 G, quoted as 4220 Oe (H = B/µ0 in CGS units). 3H0 = 12660 Oe = 1.266 T (as µ0H) is also correct. The pitch is the design value; TEM (22 + 48 nm) and AFM (70-nm peak spacing) agree with it. No uncertainty is given (P-53), but the EBL pitch is set by the pattern generator.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Resistance minima at multiples of H0, up to H/H0 = 5 at 11 K

**Claim (verbatim).** "In the resistance vs field measurements in Fig. 6(a), a distinct signature of the vortex matching effect is visible, with resistance minima at multiple values of H0, visible up to H/H0 = 5 for T =11 K." (Sec. III.D)

**Internal evidence.** Fig. 6(a) shows sharp minima falling on the dashed integer lines at H/H0 = 0, ±1, ±2 (11.75 K), up to ±3 (11.5 K), ±4 (11.25 K and 11 K), with a weak kink near ±5 at 11 K, on a rising background. The curves are symmetric in field. The positions agree with H0 computed from the nominal pitch with no free parameter, which is strong evidence that the period is set by the hole lattice. The ±5 feature at 11 K is the weakest. Sweep direction, sweep rate and any remanent-field offset of the MPMS magnet are not stated (P-49, P-50); at 4220 Oe per period a remanent field of tens of Oe would not shift the minima visibly. One device only (P-46).

**Literature.** Matching minima in NbN antidot arrays near TC are reported in ref. 11 at 350-400 nm pitch, up to the eighth matching field at t ≈ 0.92-0.93 (full text) [C-001]; this paper extends the observation to 70 nm pitch and 4220 Oe.

**Alternatives.** Aperiodic magnetoresistance fluctuations would not lock to the computed H0 at every temperature; field miscalibration would scale all positions, which is not seen. Whether the minima reflect pinning or TC(H) oscillation is the question of E-05; it does not affect this observation.

**Standard practice.** Period compared with the geometric value (P-39, P-53): done. Both sweep directions would be good to have (P-54).

**Strongest reading.** As written, with the H/H0 = 5 minimum at 11 K faint.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(a), Eq. (1); C-001

### E-03: Switching current nearly field-independent to 3H0

**Check.** Fig. 6(b) at 4 K: Isw is 50-53 µA from H/H0 ≈ -3 to +3, falls to ~35 µA by ±5.8; at 3H0 it is about 50.5 µA against ~52 µA at zero field (within ~3%). Error bars are standard deviations of 15 sweeps and are ~0.5 µA. The observation is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Switching-current oscillations with a period of one matching field

**Claim (verbatim).** "…and exhibited oscillations with a period corresponding to one matching field." (Sec. III.D; abstract: "switching-current oscillations at magnetic fields set by the hole-array pitch")

**Internal evidence.** At 600 dpi, Fig. 6(b) shows structure of 1-2.5 µA within the plateau, larger than the ~0.5 µA error bars: dips of I+ near H/H0 ≈ -1.9 and -0.8, dips of I- near 0 and +1.8, and local maxima near ±0.5 and +2.2. The structure obeys I+(H) ≈ I-(-H), as expected from symmetry. But the extrema are not systematically at integer H/H0, and commensurate pinning (or fluxoid quantization) would ordinarily give maxima of Isw at the integer matching fields, which is not what the figure shows (for example I- has a dip at H = 0). No Fourier analysis, fit or marked extrema support a period of H0. The plateau itself (E-03) is clear; the periodicity is not.

**Literature.** Ref. 11 reports matching in resistance, not in switching current [C-001]; no source is cited for oscillations in Isw.

**Alternatives.** Non-periodic structure from vortex-entry or switching statistics at particular fields; the self-field-induced polarity asymmetry that gives I+(H) = I-(-H). Nothing in the paper separates a period-H0 component from these.

**Standard practice.** A claimed periodicity is normally demonstrated by extrema at the predicted positions, or a spectral peak at 1/H0 (P-19, P-39).

**Strongest reading.** At 4 K the switching current is nearly field-independent up to |H| ≈ 3H0, with non-monotonic structure of 1-2.5 µA above the noise; a period of one matching field is not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(b)
- **Would settle it:** Isw(H) with finer field steps and the positions of maxima and minima compared with integer H0 (or a Fourier transform of Isw(H) showing a peak at 1/H0), ideally repeated for a second pitch.

### E-05: Evidence of commensurate vortex pinning by the hole array

**Claim (verbatim).** "The observation of multiple matching fields provides evidence of commensurate vortex pinning by the periodic hole array in the NbN nanowire." (Sec. III.D; abstract: "consistent with enhanced vortex pinning when the vortex configuration matches the patterned lattice")

**Internal evidence.** E-02 establishes resistance minima at integer flux quanta per cell. The step from there to "enhanced vortex pinning" is not tested. The structure is a 500-nm-wide strip that is mostly holes: ~7 cells across, subwires 16-22 nm wide (C-02, A-10). With ξ ≈ 4.3 nm for NbN (ref. 11 [C-001]) and TC = 12.2 K, the Ginzburg-Landau coherence length at 11 K is about ξ(0)/√(1 - T/TC) = 4.3/√0.098 ≈ 14 nm (reviewer's estimate), comparable to the subwire width. In this regime the device behaves as a superconducting wire network, in which the transition temperature itself oscillates with a period of one flux quantum per cell (fluxoid quantization, Little-Parks type); at fixed T in the transition, this produces resistance minima at the same integer fields without any pinning enhancement. The paper does not mention this alternative and has no measurement that separates the two (no TC(H) phase boundary, no parallel-field data, no current dependence of the minima) (P-9, P-52). The Isw plateau at 4 K (E-03) is also expected for 16-22 nm wires, which are too narrow to admit vortices at these fields, independently of commensurability.

**Literature.** Patel et al. (2007), studying Nb films with hole arrays, conclude from perpendicular- and parallel-field comparisons that matching dips near TC "originate from hole-induced suppression of the critical temperature rather than the widely assumed flux pinning enhancement" (abstract) [C-002]. The paper's own ref. 13 reports field-periodic oscillations of TC in a 34-nm-period Nb nanomesh (abstract) [C-007]. Ref. 10 reviews matching in anti-dot arrays and discusses "the dominant mechanism" (abstract) [C-006]. Ref. 11 discusses its NbN data in terms of multi-quanta and interstitial vortices [C-001], at 350-400 nm pitch where the wire-network regime does not apply.

**Alternatives.** (1) Field-periodic TC (wire-network / Little-Parks): not excluded. (2) Pinning enhancement at commensurate fillings: the paper's interpretation; consistent with the data but not singled out. (3) Both, in different parts of the transition: not addressed.

**Standard practice.** Separating (1) from (2) normally uses the TC(H) phase boundary, the dependence of the dips on measuring current, parallel-field controls, or critical currents deep in the superconducting state compared with an unpatterned strip (P-52, P-9).

**Strongest reading.** The resistance near TC is modulated with a period of one flux quantum per hole-lattice cell, showing a commensurability between flux and the patterned lattice; whether this is enhanced vortex pinning or field-periodic suppression of TC in a wire network is not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a,b), Sec. III.D; C-002; C-007; C-001
- **Would settle it:** TC(H) (phase boundary) measured on the same strip, compared with R(H) at fixed T, and the current dependence of the minima; a field-periodic TC(H) of the measured amplitude would account for the minima without pinning.

### E-06: The hole array controls the field dependence, with a field scale set by the pitch

**Claim (verbatim).** "In particular, the observed vortex commensurability effects demonstrate that the periodic hole array controls the magnetic-field dependence of superconducting transport, with a characteristic field scale set by the nanoscale lattice pitch." (Sec. IV)

**Internal evidence.** The field scale is set by the pitch: the minima in Fig. 6(a) fall at the H0 computed from the 70-nm pitch with no adjustable parameter (E-01, E-02). That the array, rather than the film, sets the field dependence is supported by this exact agreement. Only one pitch was measured, and no R(H) of the unpatterned reference strip is shown (P-7, P-46); both would make the dependence on pitch explicit, but a field period equal to Φ0/a² already identifies the lattice as its origin. "Vortex commensurability" carries the mechanism question of E-05, which this claim does not need: commensurability of flux with the lattice holds whichever mechanism applies.

**Literature.** As for E-02 [C-001].

**Alternatives.** None that would give the computed period.

**Standard practice.** A second pitch would be good to have (optional).

**Strongest reading.** As written, read as commensurability of flux with the lattice.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), Eq. (1)

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06 (G-01)
- Registry changes made in this phase: none
