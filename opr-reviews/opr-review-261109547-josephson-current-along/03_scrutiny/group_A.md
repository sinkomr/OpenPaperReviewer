# Group A: Samples and magnetic characterization

Re-read: Sec. II (pp. 2-3), Fig. 1, Fig. 2 (rendered at 100 and 220 dpi).

### A-01: Single-phase F-43m Ti2MnAl from powder XRD

**Check.** Fig. 1 shows a clean powder pattern indexed to F-43m, including the 111 and 200 superstructure reflections expected for the ordered inverse-Heusler (Hg2CuTi-type) structure; no unindexed peaks are visible at the plotted scale. No refinement, lattice parameter or detection limit for secondary phases is given (P-20), and Ti/Mn site disorder, which the paper itself says can break compensation (ref 47), is not quantified (P-17). For phase identification as stated, this is ordinary evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Magnetization confirms full ferrimagnetic compensation

**Claim (verbatim).** "Thus, magnetization measurements not only confirm the full ferrimagnetic compensation for our Ti2MnAl single crystal flakes" (Sec. II, p. 3)

**Internal evidence.** Fig. 2a: for a 4.55 mg flake at 80 K, M(H) is nearly linear up to 15 kOe, reaching about 100 µemu, i.e. about 0.02 emu/g, with no saturating component visible; a 5.81 mg flake looks similar. This is consistent with a very small net moment. However, "full" compensation is not quantified: no upper bound on a spontaneous moment (in µB per formula unit) is extracted, no comparison with the moment expected for partial compensation is made, and the low-field nonlinearity the paper itself points to ("M(H) is non-linear, especially in low fields") is not decomposed. All data are at 80-150 K; transport is at 0.03-1.4 K. The flakes measured are mg-scale pieces, not the device flake (P-18).

**Literature.** The paper cites a thesis (ref 48) for the expected high-field slope; not opened. The compensation of Ti2MnAl is a DFT prediction (ref 35 [C-001] states a vanishing net moment and Curie temperature above 650 K), which is consistent with the reading.

**Alternatives.** A small uncompensated moment from site disorder (ref 47 says disorder can break compensation) could be hidden in the low-field nonlinearity; the paper does not exclude it. A paramagnetic impurity contribution would also give near-linear M(H) at 80 K.

**Standard practice.** A careful demonstration gives the net moment per formula unit with an upper bound and its uncertainty, measured down to the temperature of interest (P-16, P-17, P-18). These are needed for "full" compensation.

**Strongest reading.** At 80-150 K, two mg-scale flakes show small, nearly linear M(H) without a ferromagnetic saturation, consistent with near-compensated ferrimagnetic order.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Sec. II p. 2-3; C-001
- **Would settle it:** M(H) and M(T) down to 2 K with the net moment per formula unit and its upper bound extracted, ideally on a piece of the device flake.

### A-03: Inverted low-field hysteresis at the M(α) minimum

**Claim (verbatim).** "For the M(α) minimum (the green curves), we observe inverted (clockwise) hysteresis in M(H) magnetization within ±1 kOe, while the curves coincide for the M(α) maximum (the blue ones)." (Sec. II, p. 2)

**Internal evidence.** In Fig. 2b (viewed at 220 dpi) the green branches separate by roughly 3-4 µemu near H = 0, against point-to-point noise of about 1-2 µemu; the arrows show the up-sweep branch lying above, i.e. clockwise. The 5.81 mg flake (right inset) shows a clearer loop of the same sense. The blue (maximum) curves overlap within noise. So the observation is visible, but close to the noise, with no repeat loops, no error estimate, and only one angle showing it.

**Literature.** None needed for the observation.

**Alternatives.** A remanent-field offset in the VSM magnet is a classic source of apparently inverted loops in near-linear samples (T-MAGNETOMETRY item 4 lists magnet remanence among artefacts). That the blue curves at a similar slope show no loop argues against a simple field offset, which would affect both angles; this partly excludes the artefact. Sample repositioning between angles is not discussed.

**Standard practice.** Loop repeated, field offset calibrated with a paramagnetic reference, and loop opening quantified with uncertainty (P-16). Optional for an observation of this size, but the loop is near the floor.

**Strongest reading.** Two flakes at 80 K show a small clockwise low-field loop at one field orientation, absent at the orthogonal one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-04: Inverted hysteresis reveals domain walls

**Claim (verbatim).** "The inverted low-field hysteresis and negative remanence reveal contribution of domain walls between the domains of fully compensated ferrimagnetic state49." (Fig. 2 caption)

**Internal evidence.** Only the loop shape (A-03) is offered. No dependence on field-sweep protocol, cooling history or heat pulses is shown, which is what identified domain-wall population in the cited work.

**Literature.** Ref 49 [C-005] reports inverted hysteresis in the all-in-all-out pyrochlore Nd2Hf2O7, measured by ac susceptibility at sub-kelvin temperatures, and explains it by a non-equilibrium population of magnetized domain walls specific to that order; the authors call the mechanism "entirely novel" and show it is strongly protocol-dependent. The paper applies it to a collinear compensated ferrimagnet at 80-150 K without testing protocol dependence. Supports in part.

**Alternatives.** (i) A small uncompensated or impurity phase with exchange coupling to the main phase can give inverted loops; (ii) instrument artefact (A-03); (iii) magnetostatic interactions in a multidomain bulk sample. None is tested.

**Standard practice.** Protocol and history dependence (field-cooled vs zero-field-cooled, minor loops) to tie the loop to domain walls (P-16, P-18).

**Strongest reading.** The loop is consistent with, but does not identify, a domain-wall contribution.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-005
- **Would settle it:** Minor loops and field-cooling protocols showing the history dependence predicted for a domain-wall population, plus a remanent-field calibration.

### A-05: Hysteresis insensitive to temperature below 150 K

**Check.** The Fig. 2b left inset overlays 80 K and 150 K loops for the green orientation; they coincide within the noise. Only two temperatures are shown, so "below 150 K" means "at 80 and 150 K"; nothing is measured below 80 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04 (E-08, E-07)
- Registry changes made in this phase: none
