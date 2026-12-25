# Group D: Compensation

### D-01: Ms dip and Hc peak at 50 K, 20 nm

**Claim (verbatim).** "which reveal a compensation-like behaviour around Tcomp= 50 K, where Ms exhibits a dip" (Sec. 2.3, Fig. 4a,b)

**Internal evidence.** Fig. 4b: Ms about 153 (80 K), 134 (50 K), 170 kA/m (20 K); Hc rises to about 2.5 mT at 40-50 K. Loops in Fig. 4a span only +-20 mT with noise of about +-20 kA/m, and no 20 K loop is shown. The substrate subtraction is not described beyond being systematic. Estimate (assumed 0.5 mm substrate, 3 Gd per formula unit, Curie-Weiss theta = -2 K): at 20 K and 20 mT the substrate moment is about 200 times the film moment, so a 0.1 % subtraction error is about 37 kA/m, larger than the 19 kA/m dip.

**Literature.** Hc divergence with an Ms minimum is the usual compensation signature [C-002, C-004].

**Alternatives.** Subtraction error that varies with temperature (the SGGG signal grows roughly as 1/T). The Hc maximum is less sensitive to a linear background than the Ms values.

**Standard practice.** P-10, P-5: bare-substrate measurement at each temperature; raw loops.

**Strongest reading.** An Hc maximum near 50 K in one 20 nm film, and an Ms minimum whose depth is not verifiable.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a,b; Sec. 4.4
- **Would settle it:** Raw loops plus a bare SGGG measured under the same protocol.
- **Summary:** Hc peak stands; the Ms dip rests on an undescribed subtraction of a far larger background.

### D-02: Gd layer gives rise to compensation near 50 K

**Claim (verbatim).** "which gives rise to a magnetic compensation temperature around 50 K." (Abstract; Sec. 2.3)

**Internal evidence.** Evidence: D-01 (20 nm) and D-04 (3 nm, Hall). Hall loops of 8 and 15 nm films, which have the same substrate and growth, show no Hc anomaly at 50 K (Figs. 4d, S4a: Hc rises monotonically on cooling). A model in which the interfacial Gd layer is exchange coupled to the LuIG above gives M_total = M_LuIG + M_Fe,layer - M_Gd; on cooling far below Tc only M_Gd changes much, so M_total should fall monotonically, not pass through a minimum and recover as in Fig. 4b. Breaking the coupling with 20 mT would need Zeeman energy mu0 M H t (about 4e-5 J/m2 for M = 5e5 A/m, t = 3.5 nm) comparable with A/t (about 1e-3 J/m2 for an assumed A = 3.7e-12 J/m), which it is not. No model or fit is given.

**Literature.** Bulk (Y,Gd) iron garnet compensates only for Gd fraction x above about 0.24, with the temperature falling as x falls [C-004], so 50 K is reachable with a modest x. In YIG/GGG the interlayer couples antiparallel to the bulk at low T [C-005]; a mean-field two-layer model there describes a monotonic low-temperature decrease [C-006].

**Alternatives.** Substrate subtraction (D-01); Fe-site dilution by Ga; proximity-induced AHE competing with the spin-Hall AHE for the Hall sign [C-001].

**Standard practice.** P-3: no Gd-free control (other substrate or a buffer). P-4.

**Strongest reading.** The 3 nm film, which may consist largely of interdiffused material, behaves as if compensated near 50 K; Gd diffusion is the likely source. It is not shown that the layer produces compensation in thicker films or the 20 nm magnetometry minimum.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, S4a; C-004; C-005
- **Would settle it:** Element- and depth-resolved magnetometry (PNR or Gd/Fe XMCD) and a Gd-free control film.
- **Summary:** A compensation-like reversal in the 3 nm film is likely Gd-related; the general attribution and the magnetometry dip are not demonstrated.

### D-03: Bulk LuIG keeps total Ms finite

**Check.** The qualitative point that a partially compensating sublayer cannot zero the total is sound, but it does not explain the recovery of Ms below 50 K (see D-02) (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A two-layer model fitted to Ms(T).
- **Summary:** Explains a non-zero total, not the shape of Ms(T).

### D-04: Hall sign change and Hc peak, 3 nm

**Claim (verbatim).** "The Hall sign changes around T = 50 K, along with a peak in the coercive field, exhibiting the compensation temperature (Tcomp)." (Sec. 2.3, Fig. 4e,f)

**Internal evidence.** Fig. 4e shows step polarity reversing between 60 and 40 K directly in the loops; Fig. 4f shows Hc about 46 mT at 50 K. Visible well above noise.

**Literature.** A sign change with divergent coercive field identifies magnetization compensation in heavy-metal/garnet bilayers [C-002]; a sign change alone can arise without compensation [C-001].

**Alternatives.** Proximity versus spin-Hall AHE competition changes sign without a coercivity divergence [C-001]; the divergence here disfavours it.

**Standard practice.** P-12: met for Hc and sign; one device.

**Strongest reading.** As written: the 3 nm device shows a compensation signature near 50 K (between 40 and 60 K).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e,f; C-002
- **Summary:** Sign reversal together with a coercivity maximum is shown.

### D-05: No sign change in 15 nm

**Check.** The absence of a sign change is shown (Fig. 4d). With a rigidly coupled stack the 15 nm film is dominated by uncompensated LuIG, so no reversal is expected whether or not Pt touches the Gd layer; no contact alone is an incomplete explanation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4d, S4a
- **Would settle it:** Layer-resolved model.
- **Summary:** Observation holds; the stated mechanism is incomplete.

### D-06: Direct proof of Gd-induced compensation

**Claim (verbatim).** "Thus, the interface-sensitive transport measurements provide direct proof of magnetic compensation arising from Gd diffusion in LuIG films" (Sec. 2.3)

**Internal evidence.** Hall data show compensation in the 3 nm film. That film has no TEM, EELS, XRD or magnetometry; its Gd content and thickness are not measured. The EELS and VSM cited as consistent were on 20 nm and 7 nm films, and VSM temperature dependence on 20 nm only.

**Literature.** Gd interdiffusion in films on Gd garnets is established [C-005, C-006, C-007].

**Alternatives.** Off-stoichiometry can produce or shift compensation in thin garnet films [C-002]; not excluded.

**Standard practice.** P-3: a film of the same thickness without a Gd source.

**Strongest reading.** Transport directly shows a compensation signature; that Gd diffusion causes it is an inference, a reasonable one.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Secs. 2.3, 4; C-002
- **Would settle it:** Gd quantification on the 3 nm film and a Gd-free control.
- **Summary:** Compensation is measured; its origin is inferred on an uncharacterized sample.

### D-07: Cited reports of unexpected compensation

**Check.** Ref 5 (Ding et al., Pt/TmIG) reports a Hall sign change near 80 K and states that it excludes a dominant compensation point [C-001]. Ref 35 does report a compensation-like minimum in TmIG near 50 K, attributed to Tm sublattice interactions under strain [C-003]; ref 12 reports compensation in some TmIG films, attributed to likely cation off-stoichiometry [C-002]. Ref 12's TmIG films were grown on Nd3Ga5O12, which holds no Gd [C-002], so Gd diffusion from the substrate cannot explain them; ref 35 used GGG, where it is not excluded [C-003].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Cite ref 5 as an alternative mechanism instead.
- **Summary:** Ref 5 excludes compensation as the cause, and ref 12 used a Gd-free substrate.

### D-08: Gd content tunes compensation

**Check.** Ref 25 shows this for bulk polycrystalline or mixed garnet (Y,Gd), not for films [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Say bulk.
- **Summary:** Holds for bulk mixed garnets.

### D-09: Fig. 4f amplitude versus loops

**Check.** Read from Fig. 4e (scale bar 5 mOhm), the 240 K loop has a saturation step of about 0.8 mOhm and a hump-to-hump swing of about 1.75 mOhm, but Fig. 4f plots about 2.95 mOhm at 240 K; at 290 K (step 2.6 mOhm) and 160 K (0.5 mOhm) they agree. Reading ±0.15 mOhm (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f
- **Would settle it:** Recheck the 240 K point and define amplitude.
- **Summary:** The 240 K amplitude does not match the loop shown.

## Group D summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
