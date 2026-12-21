# Group B: Dynamics (time-resolved PL and transient absorption)

### B-01: Decay time of the IX emission

**Check.** Fig. 1e shows a decay over 0–90 ns with a biexponential fit and printed constants τ1 = 4.2 ± 0.3 ns and τ2 = 43 ± 2 ns; the data span about two lifetimes of the slow component, which is enough to fix it to the stated precision. "Up to 43 ± 2 ns" is the slow component; the amplitudes of the two components and the excitation fluence are not given, so the mean decay time is shorter and unknown (P-3). Tens of nanoseconds is in the range reported for interlayer excitons: the abstract of [7] gives "tens of nanosecond for interlayer excitons" [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1e shows a biexponential decay whose slow component is 43 ± 2 ns, in the range reported for interlayer excitons.

### B-02: A PEA feature near 2.4 eV in the pump–probe map

**Claim (verbatim).** "Under 633 nm pumping, a PEA ground-state bleaching at ~2.4 eV appears exclusively in the heterostructure region, but is absent in monolayer MoSe2 (Fig. 1f and Fig. S4)." (p. 3; Fig. 1f)

**Internal evidence.** Fig. 1f shows a faint positive feature inside the dashed circle, at about 2.40–2.50 eV. It is at the level of the diagonal streaks that cross the whole map, on a colour scale of −4 to 9 × 10⁻³, and it sits next to the region labelled X_C. As far as the 150-ppi raster can be read, it is visible only between about 0 and 0.3 ps. No kinetic trace at 2.4 eV is shown in the main text. The comparison with monolayer MoSe2 is in Fig. S4, which I do not have.

**Literature.** Not needed for the observation.

**Alternatives.** That the feature belongs to the nearby MoSe2 C-exciton response is not excluded by Fig. 1f alone; the comparison in Fig. S4 is meant to address it.

**Standard practice.** A kinetic trace at the feature with its noise level, and the same map for the control regions (P-6). The control that isolates the perovskite's own response to the pump is PEA without MoSe2; the control named is MoSe2 without PEA.

**Strongest reading.** A weak positive ΔT/T feature near 2.4–2.5 eV is present at early delay in the heterostructure map. That it is absent from monolayer MoSe2 cannot be judged here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** Fig. S4, and a kinetic trace at 2.4 eV for the heterostructure, monolayer MoSe2 and PEA alone.
- **Summary:** A faint early-delay feature near 2.4–2.5 eV is visible in Fig. 1f; its absence in monolayer MoSe2 is only in Fig. S4, and no PEA-only control is named.

### B-03: The feature taken as proof of hole transfer

**Claim (verbatim).** "As the pump energy is ~400 meV below the PEA bandgap, only MoSe2 is directly excited and the PEA bleaching observed in the heterostructure can only arise from the transfer of photogenerated holes." (p. 3)

**Internal evidence.** The pump photon energy is 1.959 eV, 0.44 eV below the feature, so one-photon excitation of the PEA exciton is excluded. The sentence goes further: hole transfer is said to be the only possible source. But the feature in Fig. 1f is visible only near zero delay (B-02), whereas holes that stay in the perovskite for tens of nanoseconds (B-01) would bleach its exciton throughout the 2 ps window. The pump is a 35 fs amplified pulse (p. 8) of unstated fluence.

**Literature.** In this same compound a femtosecond pump below the exciton produces a transient at the exciton with no carriers transferred, the optical Stark effect, for "the excitonic absorption peak of PEPI at E0 ~ 2.39 eV and the pump pulse of ~2.16 eV (that is, detuned by Δ ≈ 0.23 eV)"; it lasts about as long as the pulse, with a weaker two-photon bleach on top [C-014]. Strong two-photon absorption in these compounds is also noted in [C-001].

**Alternatives.** (a) Optical Stark shift of the PEA exciton by the sub-gap pump: it needs no MoSe2 and lasts only while pump and probe overlap, as Fig. 1f shows. (b) Two-photon absorption in the perovskite (2 × 1.96 eV exceeds its gap). (c) A shift of the PEA exciton by carriers in the adjacent MoSe2, without transfer. (d) The MoSe2 C-exciton response. A PEA-only measurement under the same pump would test (a) and (b); the paper names only a MoSe2-only control.

**Standard practice.** Exclusion of coherent artefacts by showing the signal beyond the pump–probe overlap, and a control on the layer whose response is being interpreted (P-6, P-7, P-28).

**Strongest reading.** Direct one-photon excitation of PEA is excluded by the pump energy. Hole transfer is one of several mechanisms that can put a transient at the PEA exciton; the evidence shown does not single it out, and the short persistence of the feature fits a coherent effect better.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; paper: Methods p. 8; C-014
- **Would settle it:** the 2.4 eV kinetics out to hundreds of picoseconds in the heterostructure, with the same measurement on PEA alone at the same pump fluence.
- **Summary:** A sub-gap femtosecond pump can produce a transient at the PEA exciton without charge transfer (optical Stark effect, two-photon absorption); the feature is seen only near zero delay and no PEA-only control is shown.

### B-04: Faster initial decay of the MoSe2 A-exciton signal

**Check.** Fig. 1g shows the heterostructure trace falling faster in the first picoseconds, with printed fits of τ1 = 0.33 ± 0.05 ps against 0.61 ± 0.04 ps for monolayer MoSe2. The claim is worded as "consistent with" hole transfer, and it is. Two caveats for anyone using the number: the heterostructure trace needs three exponentials and has a slower tail (104 ± 16 ps) than the monolayer, and the TA sample is hBN/MoSe2/PEA on quartz (p. 8), so the two traces also differ in dielectric environment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1g shows a faster initial decay in the heterostructure (0.33 against 0.61 ps), which is consistent with an added decay channel such as hole transfer.

### B-05: TA said to confirm the interlayer origin of the band

**Claim (verbatim).** "Combined with the PL characteristics, the TA results further confirm that the broad emission peak originates from IXs." (p. 4)

**Internal evidence.** The TA results are the feature of B-02 and B-03 and the faster decay of B-04. The second is consistent with carriers leaving the MoSe2 A-exciton state faster in the heterostructure. Neither measurement probes the 1.45 eV band or links a transferred population to it: no rise of a signal on the timescale of the A-exciton loss is shown, and the probe window starts at 1.55 eV.

**Literature.** Not needed.

**Alternatives.** A faster A-exciton decay also follows from energy transfer, from added non-radiative channels at the interface, or from the different dielectric environment of the TA sample. The quenching of MoSe2 emission in the PL (A-03) already shows that excitations leave the MoSe2 exciton state in the heterostructure.

**Standard practice.** Confirmation of charge transfer by TA normally shows the bleach of the acceptor layer rising as the donor signal falls and then persisting (P-12).

**Strongest reading.** The TA data are compatible with fast transfer out of the MoSe2 exciton state. They add little to the PL evidence for the assignment, which stands on that evidence (A-03).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 1f, 1g
- **Would settle it:** a persistent PEA bleach that rises with the 0.33 ps loss of the A-exciton signal.
- **Summary:** TA shows a faster MoSe2 exciton decay, compatible with transfer, but the PEA feature is not shown to be a transferred-hole bleach and nothing ties TA to the 1.45 eV band.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01 (C-04, A-03)
- Registry changes made in this phase: none
