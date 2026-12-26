# Phase 3: Group D, Attribution of the gain to TLS loss

### D-01: Gain arises from reduced TLS loss

**Claim (verbatim).** "Analysis of the temperature and power dependence indicates that this enhancement arises from reduced TLS dissipation" (Abstract)

**Internal evidence.** For the resonators that improved (1, 2, 4, 6), the fitted TLS loss after removal is lower already at n=1 (QTLS 1.90, 1.44, 1.88, 1.62 times the initial value). Qother in the cooldown 3 no-neon fits (1.3e7, 8.7e6, 3e7, 3.9e6) is too large to carry the change, although cooldown 1 fixed it at 3e7. Resonator 1 QTLS,0 goes from 6.3e5 to 1.2e6.

**Literature.** [8] [C-001] uses the same three-channel decomposition; [C-004] recommends TLS extraction because power-independent loss varies between cooldowns.

**Alternatives.** A change in saturation parameters (D, beta2) can add to the high-power gain, which is still a change in TLS dissipation. The fitted split is unreliable for resonators that did not improve, which is judged under D-03 and D-05, not here.

**Standard practice.** Fit every state with the same free and fixed parameters and show Qother sensitivity (P-10). Cooldown 1 has no temperature sweeps, so the before/after comparison rests on power dependence.

**Strongest reading.** The improvement, where there is one, is mainly in the fitted TLS term.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 5; Tables II-IV; C-001; C-004
- **Would settle it:** A joint refit with a common treatment of Qother would confirm the split.
- **Summary:** In the resonators that improved, the fitted TLS loss falls even at single photon and other losses are too small to explain the gain.

### D-02: First deposition lowers QTLS

**Claim (verbatim).** "the first application of neon decreases QT LS for almost all resonators" (Sec. V, p.4)

**Internal evidence.** Recomputed from Tables II-IV: cooldown 2 ratios at n=1 are 0.74, 0.72, 1.33, 0.81, 1.10, 1.07, 0.78, 0.71 (5 below 1). At n=1e5 they are 0.93, 0.92, 2.08, 1.16, 1.19, 2.20, 1.26, 1.02.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Quote the count and photon number.

**Strongest reading.** At single-photon level, five of eight resonators have lower fitted QTLS with the first neon.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c,d
- **Would settle it:** State the photon number and count.
- **Summary:** Only 5 of 8 are lower at n=1, and none clearly at n=1e5.

### D-03: Removal raises QTLS

**Claim (verbatim).** "removing the neon increases QT LS well beyond the original QT LS of the sample." (Sec. V, p.5)

**Internal evidence.** All eight ratios exceed 1 after removal (1.35-4.1 at n=1; 1.7-7.4 at n=1e5). Resonator 8 has Qi 0.46 of initial yet QTLS 1.84 times higher: its fitted Qother went from a fixed 3e7 to 3.2e5. Total loss 1/Qi more than doubled while the fitted TLS part about halved. Resonator 5 gives 4.1 at n=1 from a fit whose QTLS,0 (8.9e3 entry in Table III with >100% uncertainty) is unconstrained.

**Literature.** [C-004] notes power-independent loss can change between cooldowns.

**Alternatives.** The split between a weakly power-dependent TLS term and a constant is poorly constrained when the Qi(n) curve is nearly flat.

**Standard practice.** Same parameter treatment in all states; parameter correlations reported (P-10).

**Strongest reading.** For resonators 1, 2, 4 and 6, fitted TLS loss after removal is lower than initially.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d; Tables II-IV
- **Would settle it:** Fit with Qother fixed to one value per resonator across states, or a global fit, and compare.
- **Summary:** The fitted ratios exceed 1, but where Qi fell or was level they come from moving loss into Qother.

### D-04: Second dose raises QTLS further

**Claim (verbatim).** "Further addition of neon continues to increase QT LS , up to a factor of 6 times in the single photon regime and more than an order of magnitude at high power." (Sec. V, p.5)

**Internal evidence.** The 6 times (5.66) and the 15 times at n=1e5 are resonator 5, whose Qi is 0.90 and 0.89 of initial. Resonator 7 goes from 1.49 to 1.30 (n=1) and 3.75 to 2.49 (n=1e5). Table V gives 38% and 36% uncertainties for resonators 5 and 4.

**Literature.** Not needed.

**Alternatives.** The resonator 5 value follows from the Qother reassignment (D-03).

**Standard practice.** Quote factors only where the split is constrained.

**Strongest reading.** Resonators 1 and 4 show QTLS higher by about 13 times at n=1e5 with neon present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5c,d; Table V
- **Would settle it:** Drop resonator 5 from the maxima or show that its QTLS is constrained.
- **Summary:** The largest factors belong to resonator 5, whose measured Qi fell; resonator 7 decreased.

### D-05: Unimproved resonators: loss moved to Qother

**Claim (verbatim).** "an increase in the fitted QT LS is observed even for resonators that did not show an increase in overall Qi . This indicates a reduction in the QOther parameter between cooldowns." (Sec. V, p.5)

**Internal evidence.** In Tables III and IV resonators 5, 7 and 8 have cooldown 3 Qother of 2.4e5-1.1e6 against a fixed 3e7 earlier.

**Literature.** Not needed.

**Alternatives.** The reduction may be an artefact of fixing Qother in the earlier, sparser fits.

**Standard practice.** Refit earlier states with Qother free or bounded from data.

**Strongest reading.** The cooldown 3 fits assign more power-independent loss to these resonators.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables II-IV
- **Would settle it:** Test whether cooldown 1 data allow Qother near 3e5.
- **Summary:** True as fit bookkeeping, but the earlier Qother was fixed at 3e7, never measured.

### D-06: Short lifetimes hide TLS loss in Qother

**Claim (verbatim).** "When the lifetimes are sufficiently short, the n̄/nc term in equation (3) becomes vanishingly small, resulting in a weak power and temperature dependence" (Sec. V, p.5)

**Internal evidence.** With n/nc to 0, Eq. (3) gives 1/QTLS = tanh(hf/2kT)/QTLS,0. At f = 6 GHz, hf/2k = 0.144 K, so the factor is 1.000 at 20 mK, 0.45 at 0.3 K, 0.14 at 1 K and 0.072 at 2 K: a fall of about 14 times between 20 mK and 2 K. Short lifetimes remove the power dependence, not the temperature dependence.

**Literature.** Eq. (3) is the paper's own; the standard form is in [8] [C-001].

**Alternatives.** A temperature-independent channel absorbed in Qother would have to be something other than resonant TLS absorption.

**Standard practice.** Check temperature dependence of the putative extra loss (resonator 5 is flat, Fig. S5).

**Strongest reading.** Short lifetimes would make TLS loss independent of power.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Would settle it:** Show the temperature dependence of the loss assigned to Qother.
- **Summary:** Unsaturated TLS loss still varies as tanh(hf/2kT); the sentence is a hedged side explanation that no conclusion uses.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-05
- Registry changes made in this phase: none
