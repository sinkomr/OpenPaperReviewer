# Group C: Transport, magnetism and decoupling

### C-01: Parent is metallic superconductor

**Check.** Inset shows the step and R/R300 ≈ 0.011 just above it, giving RRR ≈ 91; consistent with the 8.6 K reported for a 90.1 nm crystal [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4a shows zero resistance at 8.7 K and R(300 K)/R(9 K) ≈ 90.

### C-02: Intercalates insulating, no SC

**Claim (verbatim).** "all amine-intercalated samples are insulating (dR/dT < 0), with resistance increasing upon cooling and no superconducting transition observed." (2.3, p. 7)

**Internal evidence.** ED Fig. 3a: R(2 K)/R(300 K) about 9 (R), 4 (S), 45 (rac), 200 (HexA), 21 (DDA). ED Fig. 3b: no diamagnetic step.

**Literature.** None needed.

**Alternatives.** Cracked or granular crystals would also raise R on cooling; that concerns the interpretation (C-07), not the observed sign.

**Standard practice.** P-14 departs: one curve per composition, no absolute resistivity. A limitation on interpretation.

**Strongest reading.** As written, as an observation on one crystal per composition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Every intercalated sample shows dR/dT < 0 and no transition down to 2 K in transport or magnetisation.

### C-03: Activation energies vs DFT gap

**Claim (verbatim).** "The insulating states exhibit activation energies of 20-50 meV (Ea, Fig. S23), broadly consistent with the calculated band gap of monolayer 1T′-WS2 (∼0.1 eV, corresponding to roughly 2Ea, Fig. S25).[5]" (2.3, p. 7)

**Internal evidence.** With Ea = 21 meV (Ea/k = 244 K), activation from 300 K predicts R(200 K)/R(300 K) = e^0.41 = 1.50; the curve in Fig. 4a reads 1.34 there (800 dpi crop), which would correspond to about 15 meV, so the printed value is not reproduced from the plot. The same law gives R(20 K)/R(300 K) = e^11.4 ≈ 9×10⁴ and R(2 K)/R(300 K) ≈ e^121; Fig. 4a shows about 4 and 8. The window 200-300 K spans a resistance change of only about 1.34, over which many conduction laws fit. The Arrhenius plots (S23) are not supplied. 2Ea from 20-50 meV is 40-100 meV against 93-124 meV from PBE (ED Fig. 6).

**Literature.** Ref [5] gives a PBE-level fundamental gap of about 0.12 eV for 1T′-WS2 [C-001]; it does not predict transport activation energies.

**Alternatives.** Semimetal or degenerately doped narrow-gap conductor with localisation; hopping between cracked or stacking-faulted regions; contact or interlayer-current effects; edge conduction (not testable here). The factor-two spread between enantiomer curves (9 vs 4), which should be equivalent, points to sample-dependent disorder.

**Standard practice.** P-16 departs: no resistivity, no Arrhenius plot in the main text, no second sample, no gate or optical/STS gap.

**Strongest reading.** The high-temperature resistance of the intercalates rises on cooling with a logarithmic slope equivalent to 20-50 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, ED Figs. 3a, 6; C-001
- **Would settle it:** Resistivity on several crystals with Zabrodskii (reduced activation energy) analysis, plus STS or IR optical gap.
- **Summary:** R(T) is far from activated outside the fitted window, and 2Ea (40-100 meV) is not a measurement of the calculated 0.1 eV gap.

### C-04: Gap matches isolated monolayer

**Claim (verbatim).** "Controlled (de)intercalation reversibly switches the system between a superconducting metal and an insulator with an activation gap matching that of the isolated monolayer." (Abstract, p. 1 (gap clause))

**Internal evidence.** The only comparison offered is with a calculated gap (C-03). R(T) is not activated below 200 K.

**Literature.** Lai et al. [C-002], cited as ref [9], report superconductivity at 5.7 K in single-layer 1T′-WS2 and describe the material as semi-metallic; Song et al. [C-004] (ref [34]) restate that the exfoliated monolayer was reported metallic. Neither reports an insulating gap to match.

**Alternatives.** As for C-03: disorder-driven localisation in a semimetal. The paper's ref [18] (introduction, p. 3; not opened) is given for a narrow-gap state in mixed 2H/1T′ nanosheets, which by that description is not an isolated 1T′ monolayer. The body text (2.3, p. 7) compares with the calculated gap only.

**Standard practice.** P-16, P-7 depart.

**Strongest reading.** High-temperature activation energies have the same order of magnitude as half of the PBE monolayer gap. No narrower form keeps 'gap matching the isolated monolayer', so the headline does not stand.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, ED Fig. 3a; C-002
- **Would settle it:** A spectroscopic gap on the intercalate and on an isolated monolayer measured the same way.
- **Summary:** No isolated-monolayer gap is measured or cited, the transport energy is not an established gap, and exfoliated monolayers are reported superconducting and semimetallic.

### C-05: Reversible metal-insulator switching

**Claim (verbatim).** "Controlled (de)intercalation reversibly switches the system between a superconducting metal and an insulator" (Abstract, p. 1; 2.3, p. 8)

**Internal evidence.** Forward: SC lost (Fig. 4b), R(T) turns negative-slope (Fig. 4a). Back: PXRD (Fig. 2b) and χ (Fig. 4b, about 46 % of the original shielding). No R(T) for de-intercalated crystals.

**Literature.** None needed.

**Alternatives.** Partial recovery from filaments or surface regions is limited by the 46 % shielding signal.

**Standard practice.** P-7, P-12: transport of the recovered state is needed for 'metal'.

**Strongest reading.** Amine intercalation suppresses bulk superconductivity and acid treatment restores the 2M structure and a large diamagnetic signal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 4b, ED Fig. 5
- **Would settle it:** R(T) on the same crystal before, after intercalation and after de-intercalation.
- **Summary:** Superconductivity and structure are switched back and forth; the recovered sample's metallic resistance is never shown.

### C-06: SC survives in few misaligned layers

**Claim (verbatim).** "indicating that superconductivity does not require perfect bulk 2M-WS2 stacking and can survive in regions of only a few imperfectly stacked 1T′-WS2 layers" (2.3, p. 8)

**Internal evidence.** ED Fig. 4f: x = 0.34 sample has χ about −5 emu/(Oe mol) at 2 K, against −72; ED Fig. 5b: 2 h de-intercalation about −11. No domain-thickness analysis.

**Literature.** Restacked monolayer films superconduct [C-004].

**Alternatives.** Thick residual 2M domains, which the caption itself reports in the 0.34 sample.

**Standard practice.** P-6 departs.

**Strongest reading.** Partially intercalated samples retain weak superconductivity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: ED Figs. 4, 5
- **Would settle it:** Domain-size statistics from STEM correlated with shielding.
- **Summary:** No thickness of the surviving superconducting regions is measured.

### C-07: Insulation from electronic decoupling

**Claim (verbatim).** "yielding superlattices in which the 1T′ layers are structurally preserved but electronically decoupled by neutral molecular spacers." (Abstract, p. 1; 2.3, p. 8)

**Internal evidence.** Spacing rises to 10-41 Å (ED Fig. 2a), Raman changes (Fig. 2d), SC disappears. No k_z-resolved, anisotropy or spectroscopic measurement of electronic decoupling.

**Literature.** Single-layer 1T′-WS2 is reported superconducting at 5.7 K and semimetallic [C-002], and restacked monolayer films superconduct below 7.3 K [C-004]. A stack of unperturbed decoupled monolayers would therefore not be expected to be a non-superconducting insulator on this evidence. Xu et al. [C-005] support by calculation that larger spacing removes k_z dispersion.

**Alternatives.** Disorder from intercalation, strain or microcracking; a change in carrier density (amine donation, loss of residual K or vacancies) that XPS cannot resolve; superconductor-insulator behaviour in thin disordered layers. None is tested.

**Standard practice.** P-6, P-7 depart.

**Strongest reading.** Intercalation separates the layers and removes the bulk superconducting, metallic behaviour; strong reduction of interlayer hopping is very probable from the spacing, but the insulating state need not be that of the clean monolayer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4; C-002
- **Would settle it:** ARPES or resistivity anisotropy, plus carrier density (Hall) before and after intercalation.
- **Summary:** The layers are spatially separated and bulk behaviour is lost; that the insulation comes from decoupling into pristine monolayers is not shown.

### C-08: Matches predicted monolayer ground state

**Claim (verbatim).** "the resulting insulating superlattices match the insulating ground state predicted for isolated monolayer 1T′-WS2.[5, 16]" (2.3, p. 9)

**Internal evidence.** Same data as C-03.

**Literature.** Ref [5] predicts a gapped monolayer at PBE level [C-001]; ref [16] as read (abstract) concerns superconductivity in atomically thin 2M-WS2 [C-006]; reported monolayers are metallic [C-002].

**Alternatives.** As C-07.

**Standard practice.** P-8 departs.

**Strongest reading.** The intercalates' non-metallic R(T) is not inconsistent with a gapped, disordered layer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 4a; C-002
- **Would settle it:** As C-04.
- **Summary:** A resistance upturn of undetermined origin does not show the calculated ground state, and experiments on monolayers report a metal.

### C-09: Monolayer insulating nature not yet established

**Claim (verbatim).** "the intrinsic insulating nature of the monolayer has not been established experimentally, apart from photoemission evidence of a narrow-gap state in mixed 2H/1T′ nanosheets.[18]" (1, p. 3)

**Internal evidence.** Introduction, p. 3.

**Literature.** Lai et al. [C-002]: single layer Tc 5.7 K, semi-metallic.

**Alternatives.** Disorder or doping in those flakes could mask a gap.

**Standard practice.** P-8.

**Strongest reading.** An insulating ground state of the monolayer has not been established; published exfoliated monolayers behaved as metals.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Gate-dependent transport on monolayers.
- **Summary:** No insulating nature is established, but the text omits that the monolayer was reported metallic and superconducting by its own ref [9].

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-07
- Registry changes made in this phase: none
