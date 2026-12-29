# Group B: Gate, temperature and generality

### B-01: Switching branches and negative dV/dI are visible down to about 0.15×1

**Claim (verbatim).** "On the electron-doped side, supercurrent emerges above a carrier density of approximately 0.3 × 1012 cm−2 , coinciding with the onset of NDLR." (Sec. II, p. 2)

**Check.** In the Fig. 2c image, finite switching branches and a weak negative band (about −0.05 kΩ) appear from about 0.15×10¹² cm⁻². Both do appear together, so the coincidence holds; the threshold depends on a criterion that is not stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** State the criterion for the onset density.
- **Summary:** Switching branches and negative dV/dI are visible down to about 0.15×10¹² cm⁻².

### B-02: Faint negative branches and small switching currents on the hole side

**Claim (verbatim).** "On the hole-doped side, the NDLR is likewise observed, although the overall supercurrent is weaker" (Sec. II, p. 2)

**Check.** Fig. 2c shows a weak negative band (about −0.025 kΩ) outside switching branches near ±0.1 µA for n < 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Faint negative branches and small switching currents on the hole side.

### B-03: Standard explanation; the cited work reports it for edge contacts

**Claim (verbatim).** "due to the presence of p–n barriers in the graphene near the contacts" (Sec. II, p. 2)

**Check.** Jang et al. report that a p–n junction forms near the edge contact under hole doping and weakens the proximity effect [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** Standard explanation; the cited work reports it for edge contacts.

### B-04: Smooth in Fig. 2c; no negative region in Fig. 2d

**Claim (verbatim).** "Across the full gate range, the NDLR evolves smoothly with carrier density and is observed only in the internal four-probe voltage." (Sec. II, p. 2)

**Check.** Fig. 2c shows a continuous negative branch and Fig. 2d none. Fig. 2d uses a ±2 kΩ scale, about seven times coarser, but Fig. 1c,d independently shows no negative two-terminal signal. Only V23 and V14 were compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c,d
- **Summary:** Smooth in Fig. 2c; no negative region in Fig. 2d.

### B-05: No up and down sweeps or sweep direction are shown

**Claim (verbatim).** "The I–V characteristics exhibit no measurable hysteresis, indicating that the NDLR is unlikely to arise from thermal runaway or switching instabilities" (Sec. II, p. 2)

**Check.** The maps are symmetric in ±I14, which would indicate switching equals retrapping if each was swept monotonically, but the direction is not stated. Courtois et al. show that hysteresis in proximity junctions comes from electron heating [C-007]; its absence argues against thermal bistability but not against smooth self-heating. Shcherbakova et al. [C-011] attribute a back-bending retrapping branch in Al tunnel junctions to self-heating. P-11.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e,f; C-007
- **Would settle it:** Overlay up and down sweeps at 10 mK.
- **Summary:** No up and down sweeps or sweep direction are shown.

### B-06: Clear to about 0.5 K; at 0.6 K it is at the colour resolution

**Claim (verbatim).** "Moreover, the effect persists up to 0.6 K, exceeding half of the superconducting critical temperature Tc of the leads (1 K)." (Sec. II, pp. 2–3)

**Check.** Colour-bar reading of Fig. 2e gives a dV23 minimum of −0.16 kΩ at 0.02 K, −0.02 kΩ at 0.5 K and −0.003 kΩ (about one colour step) at 0.6 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** Line cuts at 0.5 and 0.6 K.
- **Summary:** Clear to about 0.5 K; at 0.6 K it is at the colour resolution.

### B-07: Data are nearer the short than the long curve, but the plotted short c

**Claim (verbatim).** "The observed dependence is most consistent with a junction in or near the short-ballistic regime" (Sec. II, p. 3)

**Check.** The green curve reaches zero at 0.60 K although Tc of the leads is stated as 1 K; a clean short junction (Kulik–Omelyanchuk form, BCS gap, Tc = 1 K) gives Ic(T)/Ic(0) ≈ 0.86, 0.67, 0.47 at 0.2, 0.4, 0.6 K. The outer dV14 peak read from Fig. 2f, relative to 0.575 µA, is 0.99, 0.82, 0.52 at those temperatures, well above the green curve (about 0.95, 0.57, 0). The black curve falls like exp(−T/0.2 K), close to the long ballistic scale ħvF/2πL ≈ 0.2 K for L = 6 µm of Borzenets et al. [C-004]. Neither formula is given, and a multiterminal network need not follow a two-terminal law, which the paper itself says. The data exclude the long form more clearly than they select the short one. P-10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; C-004
- **Would settle it:** State both formulas, the gap and length used, and plot extracted switching currents with them.
- **Summary:** Data are nearer the short than the long curve, but the plotted short curve is not reproducible and undershoots them.

### B-08: Rests on a regime assignment that is not secured; simple estimates put

**Claim (verbatim).** "This interpretation further suggests that the induced minigap is comparable in magnitude to the parent superconducting gap." (Sec. II, p. 3)

**Check.** With Tc = 1 K the BCS gap is 1.76 K. For L = 6 µm, ħvF/L ≈ 1.3 K, and the paper's own alternative estimate is 0.64 K (about 0.17 K with the diffusive-limit prefactor of [C-002]). None shows a minigap comparable to Δ for transport across the device.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 3; C-002
- **Would settle it:** A spectroscopic minigap measurement, or an Ic(T) analysis with stated formula.
- **Summary:** Rests on a regime assignment that is not secured; simple estimates put the scale below the gap.

### B-09: The arithmetic is right as an order of magnitude; it is the diffusive 

**Claim (verbatim).** "In that case, the characteristic minigap may be estimated as Egap = ℏvF l/d2 ≈ 0.64 K" (Sec. II, p. 3)

**Check.** ħ(10⁶ m/s)(3 µm)/(6 µm)² / kB = 0.64 K. Beenakker's review gives Egap ≃ (ħvF l/d²)·min(1, d²/l²) for an impure NS junction, and 0.78 ħD/d² with D = vF l/3 for d ≫ l [C-002]; with d/l = 2 the latter gives about 0.17 K. The paper calls this the long-ballistic regime, but the formula is the impurity-limited one.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Call it an order-of-magnitude dwell-time estimate and state the prefactor.
- **Summary:** The arithmetic is right as an order of magnitude; it is the diffusive dwell-time scale, without a prefactor that would lower it about fourfold.

### B-10: The six-device data are not available

**Claim (verbatim).** "Despite device-to-device variations in superconducting contact materials, graphene thickness, gate design, and device geometry, all devices exhibit the characteristic NDLR behavior" (Sec. II, p. 4)

**Check.** The main text shows one device. No trace, map or table for the other five is in the paper or on arXiv, so reproducibility and the insensitivity argument cannot be judged. P-7.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 3–4
- **Would settle it:** Supply the SI with NDLR traces and parameters for all six devices.
- **Summary:** The six-device data are not available.

### B-11: The devices and their environments are not shown

**Claim (verbatim).** "this mechanism is unlikely here, as we have fabricated devices with different on-chip environments" (Sec. II, p. 4)

**Check.** Pedersen et al. support that a cavity can produce negative differential resistance [C-008]. Whether the authors' devices vary the environment cannot be seen. The dc dependence on gate and field already argues against a fixed-frequency resonance.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-008
- **Would settle it:** Show the other devices and their substrates.
- **Summary:** The devices and their environments are not shown.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
