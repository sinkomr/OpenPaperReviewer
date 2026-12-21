# Group C: Transport observations

Passages re-read: pp. 3–5 (spin-valve section, discussion), Fig. 3, Fig. 4(a)–(d) (400 dpi crops), Figs. S1, S2 (300 dpi). Sources opened: [34], Bass & Pratt, Tokura & Nagaosa, Rusanov et al.

Two quantitative checks used in several blocks below.

*Reciprocity check (calculation from values read off Fig. 4a, ±0.02 Ω).* For a two-terminal linear resistance, Onsager reciprocity requires R(H, M) = R(−H, −M); the forward branch at field H (M coming from negative saturation) should equal the reverse branch at −H [C-010]. In Fig. 4(a): forward at −150 mT ≈ 0.61 Ω, reverse at +150 mT ≈ 0.12 Ω; forward at +35 mT ≈ 0.02 Ω, reverse at −35 mT ≈ 0.68 Ω. The rough device's R(H) is therefore dominated by a part odd under (H, M) → (−H, −M) of ≈0.25–0.33 Ω, both in the monotonic background (≈ −1.7 Ω/T) and in the switching. Such a part can arise only from a response nonlinear in the current (odd in I, as Fig. 4d indicates for the switching), from a Hall-like admixture in a four-terminal geometry, or from a current-independent voltage divided by I. The paper does not state the terminal configuration, the current, or whether R = V/I with DC bias (Q-1, Q-2). In the authors' earlier device the 4.8 K R(H) background was even in H [C-002].

*Size check (calculation; inputs from Bass & Pratt [C-012] and the paper).* The normal-state resistance of the barrier is R = AR/A with A ≈ 300 nm × 200 nm = 6 × 10⁻¹⁴ m² (p. 3, "typical"). Bulk: ρPt·tPt + ρNi·tNi = (42 nΩm)(30 nm) + (33 nΩm)(20 nm) = 1.26 + 0.66 ≈ 1.9 fΩm². Interfaces: Bass & Pratt list 2AR of 0.1–3.1 fΩm² for the non-magnetic metal pairs they tabulate (F/N interfaces are not tabulated; the same range is assumed for Nb/Pt and Pt/Ni), so four interfaces add ≈0.2–6 fΩm². Total AR ≈ 2–8 fΩm², i.e. R ≈ 0.035–0.13 Ω; with film resistivities three times the cited bulk values, up to ≈0.2 Ω. The smooth devices' flat residual of ≈0.07 Ω (S1) falls in this range. The rough device's ΔR ≈ 0.42 Ω corresponds to AΔR ≈ 25 fΩm², three to twelve times the entire estimated AR of the barrier (about twice, with film resistivities tripled); if the active area is three times smaller than stated, AΔR ≈ 8 fΩm², still comparable to the whole barrier. Most sensitive inputs: area (linear) and film resistivities (linear in the bulk term). A spin-dependent-scattering change cannot exceed the resistance it modulates; a change of order 100 % of the measured resistance (R_2K between 0.02 and 0.68 Ω on the two branches) points to superconducting regions of the circuit whose resistance is being switched, not to the normal Pt/Ni/Pt barrier alone.

### C-01: Smooth devices have a flat R(T) below the electrode transition

**Check.** S1(a),(c): sharp drop at ≈7.8 K to a flat ≈0.07 Ω from ≈7 K to 2 K, as stated. Two devices shown; how many "all devices" are is not stated (P-20).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** S1 shows flat ≈0.07 Ω residual below ≈7 K for both smooth devices shown.

### C-02: Smooth devices' 2 K MR is featureless

**Claim (verbatim).** "irrespective of the thickness of the Ni layer, the 2 K magneto-resistance (R(H)) curves were completely featureless in all devices with smooth interfaces." (p. 4; abstract)

**Internal evidence.** Fig. 4(a),(b) (Ni 20 nm): ΔR within ≈±1 mΩ; S1(b),(d) (Ni 30, 35 nm): 2 K traces flat within ≈±0.2 mΩ on ≈0.07 Ω. Three devices, three Ni thicknesses. The same devices show the usual Ni MR at 10 K (Fig. 3d, S1), so they are working magnetically. The bound on any switching is ≈1 mΩ, i.e. ≥400 times below the rough-device ΔR.

**Literature.** Not needed.

**Alternatives.** Not applicable to a null observation; what it means is judged in D-05, D-06, D-10.

**Standard practice.** The resolution is stated in the abstract ("within measurement resolutions"); a numerical bound would be better (P-3). The number of devices is not given (P-20).

**Strongest reading.** As written, within ≈1 mΩ, for the three devices shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three smooth devices show no 2 K switching within ≈1 mΩ while showing normal Ni MR at 10 K.

### C-03: Rough devices' 2 K MR shows pronounced switching

**Check.** Fig. 4(a): both sweeps jump by ≈0.2–0.4 Ω at ≈−50 mT and ≈+38 mT; S2(c),(d) show steps in two more devices. Three rough devices. The switching is far above the ≈0.02 Ω noise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large, clean resistance steps in three rough devices at 2 K.

### C-04: Switching opposite in forward and reverse sweeps

**Check.** Fig. 4(a): on the forward sweep (from −150 mT) R jumps up at ≈+38 mT; on the reverse sweep it jumps down at ≈−50 mT. Shown as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4(a) shows an up-step on one sweep and a down-step on the other.

### C-05: Opposite switching is a clear signature of a spin valve

**Claim (verbatim).** "which is a clear signature of a spin valve behavior." (p. 4)

**Internal evidence.** In a conventional two-ferromagnet spin valve the resistance is even in field: both sweeps go P → AP → P, stepping up at the first switching field and down at the second, so the two branches mirror each other under H → −H (standard behaviour, stated here from the reviewer's knowledge, not from a source opened in this run). What Fig. 4(a) shows is different: each sweep has a single step, of opposite sign, and the whole R(H) violates R(H, M) = R(−H, −M) by ≈0.5 Ω (reciprocity check above). The signature is therefore that of a resistance term odd in the Ni magnetization (and, from Fig. 4d, odd in current), sitting on a large odd-in-H background that the paper does not discuss. A pinned-layer spin valve would give single opposite steps, which is the authors' picture with MS as the pinned layer; but the observation alone does not identify the second "layer".

**Literature.** A resistance linear in both current and magnetization is the defining form of nonreciprocal (unidirectional) magnetoresistance, R = R0(1 + βB² + γBI) [C-010]; in Pt/Co bilayers "the longitudinal resistance ... changes when reversing the polarity of the current or the sign of the magnetization" through the ordinary spin Hall effect [C-009]. In a partly superconducting circuit, the switching of a ferromagnet's domains changes the resistance in the transition [C-011]. The authors' own earlier device showed a supercurrent diode effect, i.e. I-odd resistance in Nb/Pt pillars [C-002].

**Alternatives.** (i) Unidirectional (spin-Hall) magnetoresistance; (ii) superconducting diode or magnetochiral response in the resistive state, with the Ni moment as the time-reversal-breaking field; (iii) Ni stray or domain-wall fields acting on partly superconducting Nb (rough devices reach a ≈0.4 Ω residual only through a broad transition, S2, and their 2 K resistance varies by ≈0.6 Ω with field, Fig. 4a); (iv) Hall-like pickup or thermoelectric offset with R = V/I. Each gives steps at the Ni switching field whose sign follows M; (i), (ii) and (iv) also reverse with I. Nothing in the paper tests them (P-8, P-25, P-26).

**Standard practice.** Raw R(H) for both current signs, the I-dependence of ΔR (linear in I for a nonreciprocal term), a test with the Nb normal (T > Tc) at higher current, and an analysis of the odd background (P-10, P-11, P-26).

**Strongest reading.** The rough devices show a two-level, hysteretic resistance tied to the Ni magnetization direction and, in sign, to the current direction: a spin-valve-like unidirectional magnetoresistance. That a Pt spin moment is the second element is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-04
- **Basis:** paper: Fig. 4(a),(d), p. 4; C-009; C-010; C-011
- **Would settle it:** ΔR versus bias current magnitude and sign, with raw R(H) branches for each, and the same measurement above Tc
- **Summary:** Opposite single steps and a non-reciprocal R(H) show an M-odd, I-odd term, which ordinary nonreciprocal mechanisms also give.

### C-06: Switching concurrent with the Ni switching field

**Check.** ΔR plateau edges at ≈−55 and +40 mT (2 K, Fig. 4b); 10 K MR peaks of a rough device at ≈−30/+25 mT (Fig. 3b); magnetometry switching at ≈45 mT (10 K, film, Fig. 2c). Coercive fields grow on cooling, so the 2 K edges are consistent with Ni switching; no 2 K magnetometry is shown for a direct comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 2 K step fields are consistent with Ni switching fields measured at 10 K.

### C-07: ≈400 mΩ between AP and P states

**Claim (verbatim).** "the rough-interface junction exhibits a markedly enhanced valve effect, with a resistance difference of approximately 400 mΩ between the AP and P states [34]." (p. 5)

**Internal evidence.** Fig. 4(b),(d): plateau ≈0.42 ± 0.02 Ω (+I, 2 K); −I gives ≈−0.32 Ω, so the magnitude depends on current sign by ≈25 %; S2(c) gives +0.26/−0.13 Ω. The value is read consistently. The labels AP and P presuppose the mechanism (D-01). The size check above puts AΔR ≈ 25 fΩm², larger than the whole estimated barrier AR (2–8 fΩm²), so ΔR cannot be a change of spin-dependent scattering in the normal barrier alone (P-15, P-27). Defence considered in Phase 7: in [34] a Pt(5)/Ni(20) pillar had a 4.8 K junction resistance of ≈0.42–0.49 Ω attributed "predominantly" to "the Ni-Pt bilayer" [C-002], so the barrier could be more resistive than estimated. But the smooth Ni 20 nm device here, the same stack and nominal area, sits at ≈0.07 Ω (Fig. 4a, right axis), and the rough forward branch falls to ≈0.02 Ω, so the size problem stands. The citation "[34]" after a value measured in this paper reads as if it came from the earlier work; [34] reports only ≈1–1.7 mΩ [C-002].

**Literature.** Bass & Pratt resistivities and interface resistances [C-012].

**Alternatives.** As C-05; the size points to switching of superconducting parts of the circuit (alternatives ii, iii).

**Standard practice.** ΔR/R and AΔR with the junction's normal-state resistance, and the I-dependence (P-27).

**Strongest reading.** The two R(H) branches of the rough device differ by ≈0.42 Ω at 2 K (+I) and ≈0.32 Ω (−I); that this is an AP–P difference of a spin valve is not shown, and its size exceeds what the normal barrier could change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Depends on:** C-03
- **Basis:** paper: Fig. 4(b),(d), Fig. S1, p. 3, p. 5; C-012; C-002
- **Would settle it:** the junction's normal-state resistance and area, with ΔR versus current
- **Summary:** ΔR ≈ 0.42 Ω is read correctly, but its AP/P label rests on D-01 and its size exceeds the barrier's estimated resistance.

### C-08: Switching direction reverses with bias current

**Check.** Fig. 4(d): +I gives a positive plateau ≈+0.42 Ω, −I ≈−0.32 Ω at 2 K; S2(c) (second device) +0.26/−0.13 Ω. The sign reversal holds in two devices; the magnitude is not antisymmetric (25–50 % difference), and the current magnitude is never given (P-5). Raw R(H) for −I is not shown (P-10). The observation stands; its meaning is judged in C-05 and D-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ΔR changes sign with bias reversal in two devices; magnitudes differ by 25–50 % and the current is not stated.

### C-09: Same feature reproducible across Ni thicknesses

**Check.** S2(c) (Ni 20 nm) shows a ±I-reversing plateau like Fig. 4(d). S2(d) (Ni 40 nm) shows a different shape, a +0.21 Ω plateau only between ≈±12 mT with negative dips ≈−0.13 Ω near ±35 mT, for +I only, at an unstated temperature. "Multiple devices across various thicknesses" is two extra devices, at two thicknesses, one of which differs in shape and lacks the current reversal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2(c),(d)
- **Would settle it:** ±I data and temperature for the 40 nm device, and the number of rough devices measured
- **Summary:** Reproduced in one more 20 nm device; the 40 nm device has a different ΔR shape and no −I data.

### C-10: Effect diminishes rapidly with temperature

**Check.** Fig. 4(d): plateau ≈0.42 Ω at 2 K, ≈0.07 Ω at 4 K; three intermediate curves (≈0.42, 0.32, 0.21 Ω) are unlabelled (Q-13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ΔR falls about sixfold from 2 K to 4 K; intermediate temperatures unlabelled.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03, C-04, C-05, C-07, C-08, C-10
- Registry changes made in this phase: none
