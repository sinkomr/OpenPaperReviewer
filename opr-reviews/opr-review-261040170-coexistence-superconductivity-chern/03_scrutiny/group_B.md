# Group B: Superconducting pocket near ν = −2 (device D1)

Figures re-read for this group: Fig. 2(a)–(f) at 220 and 500 dpi, Fig. 3(f).

### B-01: Low-resistance pocket for D/ε0 ≈ 0.05 to −0.04 V/nm

**Check.** Fig. 2(a) at 10 mK shows a dark-blue (near 0 Ω on a 0–400 Ω scale) pocket around ν ≈ −2.1 to −1.8 spanning roughly D/ε0 ≈ +0.06 to −0.03 V/nm, absent at 300 mK, with a saturated (>400 Ω) region below D/ε0 ≈ −0.05 V/nm. The stated range agrees with the map within reading accuracy.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Sharp transitions with Tc maximized around 180 mK

**Check.** The Fig. 2(b) inset shows drops from ~125–150 Ω to ~20–30 Ω, the ν = −2.1 trace reaching half of RN near 180 mK; Fig. 2(c) peaks at ≈183 mK near ν ≈ −2.13. The criterion (0.5 RN) is stated (P-26). No uncertainty is given and the thermometry and electron temperature are not described in the main text (P-54, P-55); for a value quoted as "around 180 mK" this is adequate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: Residual resistance of about 20 Ω

**Check.** Fig. 2(b) bottoms out at ~15–20 Ω across the pocket and the inset at ~20–30 Ω; RN is ~120–140 Ω, so the residual is about 14–17% of RN. The paper states the value, which P-23 asks for; it does not give it as a fraction of RN or say whether other contact pairs show it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: The pocket is superconducting

**Claim (verbatim).** "We observe a SC pocket near ν = -2 and D = 0" (p. 2; abstract sentence 3)

**Internal evidence.** Four signatures in D1: a sharp resistive drop with a gate-tunable Tc dome (Fig. 2(b),(c)); peaks in dVxx/dI at Idc ≈ ±15–20 nA with a flat low-bias region, disappearing at 300 mK (Fig. 2(d) inset, Fig. 2(f)); suppression of the low-resistance state by B⊥ of a few mT (Fig. 2(e)); and an Ic(ν) dome that tracks Tc(ν) (B-09). These are the standard transport signatures of superconductivity in gated 2D devices. The resistance does not reach zero: ≈20 Ω remains, ~15% of RN (B-03). Only one voltage-probe pair is shown; reproduction in D3 (B-10) is in Fig. S11, not supplied.

**Literature.** [C-002] reports the same phenomenology in twisted bilayer–trilayer at 1.18°, with residual resistance in every case, and names it "incipient superconductivity" because "its resistance does not vanish"; it reproduced the pocket on a second probe pair and over four thermal cycles. [C-003] uses "SC-like" for states that saturate at finite resistance. Neither work is evidence about D1, but both show that the field treats non-vanishing resistance as a qualification.

**Alternatives.** (1) Filamentary or percolative superconductivity in part of the channel, with a normal region in series between the probes (twist-angle inhomogeneity, P-38, P-48): consistent with the residual and not excluded. (2) An anomalous-metal state [C-002]. (3) Heating or contact artefacts mimicking dV/dI peaks: unlikely given the B⊥ and T dependence. (4) Superconductivity in contacts or gates: excluded in practice by the strong gate tunability within a narrow (ν, D) pocket (P-28).

**Standard practice.** Zero resistance within a stated floor, more than one contact pair, and current independence (P-23, P-33, P-34). Magnetization or thermodynamic probes (P-24, P-25) are rarely available for single moiré devices; their absence is a note, not a reason to lower the verdict.

**Strongest reading.** D1 shows a superconducting transition (Tc ≈ 180 mK) in at least part of the current path between the voltage probes, with critical current and critical field; zero resistance across the measured region, that is global superconductivity between the probes, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 3 ("small finite resistance of approximately 20 Ω"); C-002; C-003
- **Would settle it:** Rxx(T) from several voltage-probe pairs, at reduced excitation, showing whether any segment reaches zero resistance, together with a twist-angle map of D1.

### B-05: Nonlinear dVxx/dI versus Idc

**Check.** The Fig. 2(d) inset shows a flat low-bias region and sharp peaks near ±20 nA at 15 mK, and a flat trace at 300 mK; Fig. 2(f) shows the same at D = 0 across ν. The excitation current and frequency are not stated (P-34).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: TBKT ≈ 135 mK from Vxx ∝ Idc³

**Claim (verbatim).** "We observe a Berezinskii–Kosterlitz–Thouless (BKT) transition temperature TBKT ≈ 135 mK [Fig. 2(d)], identified by Vxx ∝ Idc3 (equivalent to dVxx/dI ∝ Idc2) [40,41]" (p. 3)

**Internal evidence.** Fig. 2(d) plots dVxx/dI against Idc for 15–300 mK on log axes with a dashed slope-2 line; the label "TBKT ≈ 135mK" is placed on one curve, but the curves carry no individual temperature labels, no exponent α(T) is shown, and no uncertainty is given. The low-bias dVxx/dI does not go to zero (residual resistance, B-03), so the power law is matched only on the steep rise of the curves. The ratio TBKT/Tc ≈ 0.75 is plausible.

**Literature.** [C-004] (ref. [41]) uses the same criterion but calls it "a tentative fit". Ref. [40] (Tinkham's textbook, listed under the wrong author name) was not opened (C-008).

**Alternatives.** A slope-2 segment in dV/dI can arise from current-driven heating or from the shape of a broadened critical-current distribution in an inhomogeneous sample, without a BKT transition. Nothing in the paper separates these.

**Standard practice.** Show α(T) from fits over a stated current range and take TBKT where α = 3, with an uncertainty (P-58, P-60, P-64).

**Strongest reading.** The I–V curves become nonlinear below ~250 mK, and one intermediate-temperature curve has a dV/dI ∝ I² segment; the specific value 135 mK and its identification as a BKT transition cannot be checked from the figure.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d) and caption; C-004
- **Would settle it:** a plot of the fitted exponent α against T with the fit range, the temperature of every curve, and an uncertainty on TBKT.

### B-07: Millitesla critical B⊥ and spindle-shaped features

**Check.** Fig. 2(e) shows a low-resistance diamond whose critical current shrinks from ~15 nA at B⊥ = 0 to near zero at about ±8–9 mT. That is a millitesla-scale critical field and a spindle shape, as stated. The panel's ν, D and B// are not stated (P-17).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Fraunhofer-like pattern / phase-sensitive interference

**Claim (verbatim).** "characteristic spindle-shaped features with a Fraunhofer-like pattern [Fig. 2(e)]" (p. 3; abstract: "a signature of phase-sensitive interference patterns")

**Internal evidence.** Fig. 2(e), the only panel cited, shows a single diamond-shaped region: Ic falls monotonically with |B⊥| and no side lobes or periodic modulation of Ic are visible over ±8 mT at 500-dpi rendering. Nowhere else in the main text is an interference pattern shown.

**Literature.** In [C-004] the interference evidence is "oscillations … in the critical current" periodic in B⊥. [C-002] distinguishes a "critical-current diamond characteristic of a superconducting state" from "a Fraunhofer-like pattern of side lobes in Ic(B⊥)", and finds side lobes clearly only in a field-stabilized pocket.

**Alternatives.** A monotonic diamond is what any superconductor whose Ic is suppressed by field shows; it carries no phase-sensitive information.

**Standard practice.** Periodic Ic(B⊥) lobes with the period related to an effective area (P-43, P-65).

**Strongest reading.** B⊥ suppresses the critical current on a mT scale (that is B-07); no interference pattern is shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e); C-002; C-004
- **Would settle it:** dVxx/dI(Idc, B⊥) over a wider B⊥ range showing periodic side lobes, with the period and implied area.

### B-09: Ic dome tracks the Tc dome

**Check.** Fig. 2(f) shows the dVxx/dI peaks (Ic) largest near ν ≈ −2.05 to −2.1 and shrinking towards ν ≈ −1.8 and −2.35; Fig. 2(c) peaks at ν ≈ −2.13. The resemblance is as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: Similar pocket in D3

**Claim (verbatim).** "A similar SC pocket was also observed in device D3 (2+ABC with θ = 1.21° in Fig. S11), confirming its reproducibility." (p. 3)

**Internal evidence.** Only Fig. S11, not supplied.

**Literature.** [C-002] reports a similar pocket near 1.18° in an independent device, which makes reproducibility plausible but is not evidence about D3.

**Alternatives.** Not assessable.

**Standard practice.** P-16, P-61: data from the second device in the paper.

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 cites Fig. S11 only
- **Would settle it:** Fig. S11.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04 (D-01, G-01), B-03
- Registry changes made in this phase: none
