# Group C: Conduction mechanism

### C-01: Filaments of oxygen vacancies "confirmed"

**Claim (verbatim).** "confirmed that filaments of oxygen vacancies do contribute to this memristive behaviour [24–27]" (Sec. 1, p. 4)

**Internal evidence.** The only measurement offered is the XPS of the unswitched film (Fig. 1; A-05), taken before the Ag electrode was deposited. No measurement is made on a switched device: no imaging of a filament, no electrode-dependence, no compliance or temperature dependence. The paper itself says on p. 15 that "role of Ag+ ions (conductive bridge) in filament formation in the final device (along with oxygen vacancies) … cannot be ignored", which is inconsistent with "confirmed". The set polarity (positive on the oxidizable Ag electrode, Fig. 2b) is the polarity at which silver is oxidized and migrates, and the first set happens at a field near 0.26 MV/cm. Calculation: 0.44 V across 17 nm.

**Literature.** [24]–[27] are compact-model papers (C-014 to C-017): a model calibrated to HfOx and other oxide cells and a phenomenological ion-transport model; the abstracts describe models, not NiO/Ag experiments. C-008 and C-009 (reviews) describe two separate classes, electrochemical metallization (active metal electrodes such as Ag) and valence change (oxygen vacancies); the first is the standard expectation for an Ag electrode on an oxide, so the mechanism needs to be distinguished, not assumed. C-001 reports for the Ti/Pt/NiO/Ag stack that pre-forming analog switching comes from an interface Schottky barrier change and digital switching after forming from oxygen-vacancy filaments (abstract).

**Alternatives.** Ag-ion filaments (ECM), oxygen-ion-driven interface barrier change, mixed. The paper excludes none by measurement.

**Standard practice.** Distinguishing ECM from VCM normally uses an inert top electrode control, compliance dependence or direct imaging (P-25, P-8, P-13).

**Strongest reading.** The as-deposited film contains an O 1s component the authors assign to oxygen vacancies; whether these vacancies form the switching filament in the Ag-capped device is not tested.

**Severity (Phase 7).** First rated Major. Re-rated Minor: the claim is only that vacancy filaments "do contribute" (not that they are the sole mechanism), the paper states on p. 15 that the Ag⁺ role "along with oxygen vacancies … cannot be ignored", and neither the Abstract nor the Conclusion repeats the filament statement, so no headline conclusion changes once "confirmed" is withdrawn.

- **Headline:** no (the abstract states only the presence of vacancies, judged in A-05)
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-05
- **Basis:** paper: p. 4 against p. 15, Fig. 1, 2b; C-008; C-009
- **Would settle it:** a device with an inert top electrode (Pt) of the same film, or cross-section TEM/EDS of an Ag-capped device in the LRS.
- **Summary:** "Confirmed" rests on XPS of the unswitched film; the paper's own p. 15 says the Ag role cannot be ignored.

### C-02: Ohmic regimes I and IV

**Check.** Fig. 3a, b show slopes of 1.06 and 1 (regime I) and 1 (regime IV) over about two decades of V at the low end; the Ohmic assignment from a unit log–log slope is the standard first-order reading and Fig. 3d, e show the slopes staying near 1.0 across cycles.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Slopes of 1 over a wide range support the Ohmic label.

### C-03: Schottky emission in regime II

**Claim (verbatim).** "The linear dependence of ln(I) on V 1/2, as suggested by the linear fitting with minimal error, indicates the contribution of Schottky emission to charge transport in this regime" (Sec. 3.2, p. 20; Fig. 3c)

**Internal evidence.** Fig. 3c covers V^1/2 ≈ 0.35–0.62 (V ≈ 0.12–0.38 V), a span of a factor 1.8 in V^1/2 and about 1.7 in ln I. The log–log slope in the same window is 1.2 (Fig. 3a), so the current is close to a power law. Calculation: a pure power law I ∝ V^1.2 plotted as ln I against V^1/2 deviates from the straight chord by at most ≈ 0.1 in ln I over this span, about 6 % of the plotted range, which is below what the scatter of the plotted points can resolve; the linear plot therefore cannot tell Schottky emission from a mildly superlinear law. The "minimal error" has no value (no R² or residual). The measured slope of ≈ 6.3 (±0.5) per V^1/2 implies a dielectric constant of ≈ 3.2 (2.7–3.8) if the whole 17 nm drops the field uniformly (Schottky slope = (q/kT)·[q/(4πε0εr d)]^1/2 with q/kT = 38.7 V^-1 at 300 K); an expected εr near 6 (recollection of the NiO high-frequency value, unverified) would give a slope of ≈ 4.6. This is a factor of about 2 in εr, which is neither a confirmation nor a refutation. No temperature series.

**Literature.** [14] and [49] cited; C-005 (Hadiyal, opened) fits the same plot form in a different system (Au/NiO nanoparticles/Au). The standard test for Schottky/Poole–Frenkel emission uses temperature dependence (recollection; C-008 and C-009 are reviews and were reached at abstract level only).

**Alternatives.** Near-Ohmic hopping with weak superlinearity, Poole–Frenkel emission, series resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a, 3c
- **Would settle it:** current–voltage sweeps at several temperatures with the Arrhenius barrier extracted.
- **Summary:** A linear ln I–V^1/2 plot over a factor 1.8 in V^1/2 does not discriminate Schottky from a near-Ohmic power law.

### C-04: T-SCLC in regime III

**Claim (verbatim).** "This behavior is consistent with trap-controlled space-charge-limited conduction (T-SCLC), where the injected carriers progressively occupy the available trap states, resulting in a rapid increase in current" (Sec. 3.2, p. 20)

**Internal evidence.** Regime III (slope ≈ 3 for set, 2.8 for reset; individual cycles 1.9–4.0, Fig. 3d, e) is drawn on the abrupt current jump at set and reset (log V ≈ −0.3 to −0.1, Fig. 3a, b). A slope measured across a switching step reflects the switching event, not a steady-state conduction law; its large scatter between cycles supports that reading. The paper does not fit a T-SCLC form (ohmic–Child's-law–trap-filled limit) or give trap parameters, and a Child's-law region has slope 2, not 3.

**Literature.** [53] (Lampert, C-019) is cited by the paper; its abstract (read in Phase 7) describes the SCLC J–V characteristic bounded by Ohm's law, Child's law (J ∝ V², slope 2) and a steep traps-filled-limit rise, which confirms that a Child's-law region has slope 2. It does not say what slope a switching jump has.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, b, d, e
- **Would settle it:** a quasi-static I–V in the HRS only, to a voltage below the set, fitted to the SCLC form with trap density.
- **Summary:** The slope-3 region is the switching jump, not a steady conduction regime.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (none)
- Registry changes made in this phase: none
- Phase 7: C-01 severity lowered from Major to Minor (see 07_verification.md)
