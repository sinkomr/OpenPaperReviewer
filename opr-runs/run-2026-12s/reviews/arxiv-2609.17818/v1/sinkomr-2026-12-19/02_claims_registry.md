# Phase 2: Claims registry

29 claims in seven groups. Page numbers are PDF pages (see `00_extraction.md`). Headline claims: B-02, B-05, D-05, D-06, E-05, F-01.

## Group A: Device, thermometry and calibration

### A-01
- **Text (verbatim):** "can be tuned over a wide range from below 20 µeV to beyond 300 µeV"
- **Location:** Device Characterization, p. 5; Fig. 1(b), p. 17
- **Type:** quantity
- **Tier:** 1, a routine device property
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b) (t_c against V_MG, about ten points); fits in Supplementary Note 3 and Fig. 4(b), (e)
- **References cited for it:** [32], [33]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-28

### A-02
- **Text (verbatim):** "is approximately 200 mK, consistent with the value independently obtained from Coulomb blockade thermometry using an SQD"
- **Location:** Device Characterization, p. 5; Supplementary Note 2, p. 25 (Fig. S2)
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(b): 187.7 ± 0.4 mK (Coulomb blockade) and 188 ± 5 mK (charge sensor)
- **References cited for it:** [4], [8]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-5, P-29

### A-03
- **Text (verbatim):** "The minute temperature difference between the two reservoirs, which is about 10 mK, confirms that no significant thermal imbalance was generated."
- **Location:** p. 5; Fig. 1(c), p. 17
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c), T_e,L and T_e,R against I_heat
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25

### A-04
- **Text (verbatim):** "This observation provides further evidence that our heating method does not induce a current-induced bias in the system."
- **Location:** Supplementary Note 4, p. 29 (Fig. S4); main text p. 5 and Fig. 1(c) inset
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4(c), (d) (peak position with and without current compensation); Fig. 1(c) inset
- **References cited for it:** [8]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-25

### A-05
- **Text (verbatim):** "Together with the previously measured lever-arm values, this yields the temperature rise … ≈ 300 mK."
- **Location:** p. 7; Fig. 3(b), Fig. S5(a)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** fitted Δθ = 0.299 and 0.302 mV (Fig. 3(b), S5(a)); lever arms "previously measured" (no row for Fig. 3 in Table S1)
- **Depends on:** A-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-16

### A-06
- **Text (verbatim):** "Along this path, … well exceeds the average thermal energy scale … ~40 µeV"
- **Location:** p. 6 (also pp. 7–10 wherever k_B T̄_e ~ 40 µeV is used)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** definition T̄_e ≡ (T_e,0 + T_e,1)/2 with 0 nA and 10 nA; Fig. 1(c); A-02, A-05
- **Depends on:** A-02, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15, P-16

### A-07
- **Text (verbatim):** "the reservoir coupling strength … was kept much smaller than the thermal energy scale"
- **Location:** p. 4; Supplementary Note 2, p. 26
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Note 2: no Coulomb-blockade peaks visible in direct transport; conductance noise floor ~0.001 e²/h gives a bound "on the order of several tens of neV"
- **References cited for it:** [5], [11], [36]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-26

### A-08
- **Text (verbatim):** "bias spectroscopy confirms that the observed excited state lies well above the thermal energy scale"
- **Location:** p. 7; Supplementary Note 1, p. 24
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** excited state at 300 µeV seen only for the Fig. 4(a–c) configuration; "no other measurements exhibited similar features within the applied bias range" (range not given)
- **References cited for it:** [22], [41]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-8, P-13

## Group B: The δ-axis protocol

### B-01
- **Text (verbatim):** "the Maxwell relation can be written in terms of the total occupation"
- **Location:** p. 6, Eq. (2); Supplementary Note 5, p. 30 (S6–S9)
- **Type:** model
- **Tier:** 2, a derivation in an established framework
- **Headline:** no
- **Evidence offered in the paper:** derivation from the grand-potential differential in Supplementary Note 5
- **References cited for it:** [8], [10], [5]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-12

### B-02
- **Text (verbatim):** "By shifting both dot levels together at fixed detuning, the entropy is correctly probed with only a single charge sensor."
- **Location:** Abstract, p. 1; pp. 5–6 ("The CS signal therefore directly tracks changes in the total occupation"); Discussion, p. 10
- **Type:** method
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** argument on p. 6 (fixed detuning keeps the relative charge distribution unchanged); numerical test in Fig. 2 and Methods (g_L = g_R); experimental agreement of Figs. 3–5 with expected degeneracies
- **References cited for it:** [23], [32], [33]
- **Depends on:** B-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-13, P-24

### B-03
- **Text (verbatim):** "Numerical calculations show that applying the Maxwell relation along the 𝛿-axis reproduces the Gibbs entropy across the charge stability diagram, whereas applying it along an individual plunger-gate direction can yield apparent entropy that differs from the Gibbs entropy."
- **Location:** p. 3; Fig. 2, p. 18; Methods, pp. 11–13
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)–(d); parameters in Methods p. 13
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-24

### B-04
- **Text (verbatim):** "A recent report23 extended the approach to a DQD, but the inferred entropy exhibits clear discrepancies with the theoretically expected values in parts of the charge stability diagram, highlighting how this mismatch limits the direct extension of the SQD measurement scheme to larger QD systems."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation [23] only
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### B-05
- **Text (verbatim):** "measure the total entropy of a tunable two-site Hubbard molecule realized in a GaAs double dot"
- **Location:** Abstract, p. 1; Figs. 3–5
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, 5, S5–S7
- **Depends on:** B-01, C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-13

## Group C: Single-dot-like limit (Fig. 3)

### C-01
- **Text (verbatim):** "follows the spin and charge degeneracies expected for the two independent QDs, consistent with prior reports"
- **Location:** p. 7; Fig. 3(d), p. 19; Fig. S5(d), p. 31
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d): ΔS rises to ln 3, dips to ln 2, rises to ln 6 and saturates at ln 4
- **References cited for it:** [4], [5], [23]
- **Depends on:** A-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-17

## Group D: Entropy against interdot tunnelling (Fig. 4)

### D-01
- **Text (verbatim):** "keeping all of the bonding, antibonding, singlet and triplet states thermally accessible"
- **Location:** p. 8; Fig. 4(a–c), p. 20
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c): ETP ≈ ln 5, HTP ≈ ln 8, plateaus ≈ ln 4; t_c = 6.5 ± 8.2 µeV (Fig. 4(b)); J ~ 0.05 µeV
- **References cited for it:** [24]
- **Depends on:** B-02, A-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17, P-28

### D-02
- **Text (verbatim):** "suppressing occupation of the antibonding states and leaving only two bonding states thermally accessible"
- **Location:** p. 8; Fig. 4(d–f), p. 20
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(f): plateau between the triple points ≈ ln 2.0; t_c = 210.2 ± 9.3 µeV (Fig. 4(e))
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17, P-20

### D-03
- **Text (verbatim):** "reducing the contribution of the triplet states to the entropy, leading to … somewhat reduced from"
- **Location:** p. 8; Fig. 4(f)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(f) right-hand plateau (≈ ln 3.4 in the data, ≈ ln 3.15 in the theory line); J ∼ 58 µeV from J = 4t_c²/(E_C − E_Cm) (E_C, E_Cm not given for this data set)
- **References cited for it:** [24], [28]
- **Depends on:** A-06, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15, P-27

### D-04
- **Text (verbatim):** "the measured entropy … follows the behavior expected for sequential one- and two-electron filling of an SQD"
- **Location:** p. 8; Fig. 4(g–i), p. 20; Supplementary Note 7, p. 33
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(i): peaks ≈ ln 3, plateau ≈ ln 2, ends ≈ ln 1; single-level SQD model in gate-voltage units
- **References cited for it:** [4], [21], [22]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17, P-27

### D-05
- **Text (verbatim):** "As interdot tunneling increases, the system evolves from two atomic-like dots through hybridized molecular states to a merged single dot."
- **Location:** Abstract, p. 1; Fig. 1(b), Fig. 4
- **Type:** observation
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a–i): charge stability diagrams and n_L(ε) for three t_c settings; Fig. 1(b)
- **Depends on:** D-01, D-02, D-04, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-06
- **Text (verbatim):** "Across this evolution, the entropy decreases as tunnel-induced energy splitting exceeds the thermal energy and suppresses the occupation of higher-energy states."
- **Location:** Abstract, p. 1; pp. 7–8; Figs. 4–5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(c), (f), (i) (reductions of the one-electron entropy from ln 4 to ln 2); Fig. 5(a), (c)
- **Depends on:** D-01, D-02, D-03, E-01, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-20

## Group E: Detuning dependence (Fig. 5)

### E-01
- **Text (verbatim):** "the entropy develops a peak approaching Δ𝑆(𝜀) = 𝑘, ln 4 near 𝜀 = 0"
- **Location:** p. 9; Fig. 5(a), p. 21
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a), red filled circles, t_c = 6.9 µeV
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-22

### E-02
- **Text (verbatim):** "broadens the entropy feature along the … reducing its magnitude near"
- **Location:** p. 9; Fig. 5(a); Fig. S8, p. 36
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a), blue open circles against red; FWHM = 215 and 302 µeV, both taken from the theory curves; Fig. S8
- **Depends on:** E-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-20, P-22

### E-03
- **Text (verbatim):** "reducing the contribution of the antibonding singlet and thereby suppressing the entropy enhancement to"
- **Location:** p. 10; Fig. 5(c), (d), pp. 21
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c), t_c = 14.4 µeV against 33.7 µeV; level scheme in Fig. 5(d)
- **References cited for it:** [22], [33], [42]
- **Depends on:** B-02, A-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-7, P-20, P-22

### E-04
- **Text (verbatim):** "this larger temperature modulation produced no discernible change in the extracted entropy"
- **Location:** p. 9; Supplementary Note 8, p. 34 (Fig. S6)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6(b), 10 nA and 20 nA traces
- **Supplementary material:** fully needed; available
- **Checklist items:** P-11, P-23

### E-05
- **Text (verbatim):** "The measurements resolve the diminishing contribution of antibonding states and the changing thermal contributions of hybridized singlet and triplet states"
- **Location:** Abstract, pp. 1–2; Figs. 4–5
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(f); Fig. 5(a), (c)
- **Depends on:** D-02, D-03, E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20, P-22

## Group F: Comparison with the model and its meaning

### F-01
- **Text (verbatim):** "in quantitative agreement with a two-site Hubbard model"
- **Location:** Abstract, p. 2; Discussion, p. 10 ("The measured entropy shows quantitative agreement with the Gibbs entropy calculated from a two-site Hubbard model.")
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** theory lines in Figs. 4(c), (f), (i) and 5(a), (c); parameters stated only for Fig. 2 (Methods p. 13)
- **Depends on:** A-06, D-03, E-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-7, P-15, P-22, P-27

### F-02
- **Text (verbatim):** "entropy reveals how tunneling and interactions determine the thermally active states of the minimal Hubbard system"
- **Location:** Abstract, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (it restates D-06, E-05 and F-01 in general terms; the abstract's results rest on those claims)
- **Evidence offered in the paper:** Fig. 4, 5 and the level schemes (Fig. 5(b), (d))
- **Depends on:** D-06, E-05, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

## Group G: Novelty and outlook

### G-01
- **Text (verbatim):** "but these have not yet been resolved experimentally"
- **Location:** p. 3
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; refs. 23 and 36 are cited for related work
- **References cited for it:** [23], [36]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### G-02
- **Text (verbatim):** "provides a practical route toward larger QD-based Hubbard simulators"
- **Location:** p. 4; Discussion, p. 10 ("This scalability opens new opportunities for entropy measurements in larger QD arrays")
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; only a two-dot device was measured
- **References cited for it:** [15]–[20]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Determining which microscopic states remain thermally active…" | framing, no result claimed (G-01 and G-02 cover the paper's framing claims) |
| Abstract 2: "Here we develop an entropy measurement protocol for a double quantum dot…" | B-05, B-01, B-02 |
| Abstract 3: "By shifting both dot levels together at fixed detuning…" | B-02, B-03 |
| Abstract 4: "As interdot tunneling increases, the system evolves…" | D-05, A-01 |
| Abstract 5: "Across this evolution, the entropy decreases…" | D-06, D-02, D-03 |
| Abstract 6: "The measurements resolve the diminishing contribution of antibonding states…" | E-05, E-02, E-03, F-01 |
| Abstract 7: "By distinguishing states with the same charge configuration…" | F-02 |
| Discussion 1: "We have demonstrated entropy spectroscopy of a DQD across a broad range…" | B-05, D-05, F-01 |
| Discussion 2: "A key element of our entropy measurement is the identification of the δ-axis…" | B-01, B-02 |
| Discussion 3: "This scalability opens new opportunities…" | G-02 |
| Discussion 4: "These systems motivate complementary thermodynamic probes…" | G-02 |
| Main p. 3, last sentence of the first paragraph: "Their evolving degeneracies should produce distinct entropy signatures…" | G-01 |
| Main p. 3: "A recent report23 extended the approach to a DQD…" | B-04 |
| Main p. 4: "In the one-electron region, the entropy decreases with increasing interdot tunnel coupling…" | D-02, D-06 |
| Main p. 4: "In the two-electron region, the entropy similarly captures…" | D-03, E-03 |
| Main p. 4: "More broadly, our protocol establishes a thermodynamically consistent framework…" | B-01, G-02 |

## Reading list for Phase 4

Refs. 23 (Kealhofer et al.), 8 (Child et al., Entropy), 4 (Hartman et al.) (high priority in Phase 1), and ref. 36 (Sheekey et al.; medium; it is cited for the weak-coupling condition and is the closest 2026 work, so its abstract is read).
