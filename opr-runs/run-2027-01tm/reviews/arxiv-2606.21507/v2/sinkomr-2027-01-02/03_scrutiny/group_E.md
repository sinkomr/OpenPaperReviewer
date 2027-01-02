# Phase 3: Group E, Temperature dependence and magnetic order

### E-01: Agreement with earlier surface spectra

**Claim (verbatim).** "The AR features (within ∼ 10 meV) are immediately thermally smeared and continuously vanish as T → Tc, consistent with previous experiments[41, 48]." (Sec. V, p. 9)

**Internal evidence.** Fig. 5(c) shows the enhancement fading near 14 K.

**Literature.** Park et al. (ref. 48) report a conductance enhancement persisting above Tc to about 18-20 K [C-007]. Tang et al. report point-contact spectra on thin FTS [C-008].

**Alternatives.** Not applicable.

**Standard practice.** P-14.

**Strongest reading.** The data of this paper vanish near Tc; ref. 48 does not agree on that point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Say which features of refs. 41 and 48 are being compared.
- **Summary:** Own data show this; ref. 48 reports an enhancement persisting above Tc.

### E-02: BTK reconstruction of the trivial data

**Claim (verbatim).** "the temperature evolution of these trivial cases can be well reconstructed within a two-gap BTK framework [Fig. 5(f), see Supplemental Materials]" (Sec. V, p. 9)

**Internal evidence.** Fig. 5(h) shows model and data G(0,T) within about 0.1 of each other. Fig. 5(f) spans E/Δ0 = ±2 with Δ0 = 2.3 meV, about ±4.6 meV, while the data of Fig. 5(d) have structure to about ±10 mV. Fit procedure is in the missing supplement.

**Literature.** Not needed.

**Alternatives.** Any BCS-like closing gap reproduces G(0,T) shape.

**Standard practice.** P-2.

**Strongest reading.** The model follows the zero-bias temperature trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d,f,h)
- **Would settle it:** Overlay model and data spectra on one voltage axis.
- **Summary:** The temperature trend is reproduced; the energy range of the model map does not match the data.

### E-03: The perfect-Andreev simulation

**Claim (verbatim).** "the simulation predicts that a low-energy conductance enhancement is strongly reduced upon warming from ∼ 2 K while the remaining gap-related features evolve continuously up to Tc." (Sec. V, p. 9)

**Internal evidence.** Fig. 5(e) is labelled Z = 0, Δ0 = 2.25 meV, Δ1 = 1 meV with colour scale G/GN from 1 to 3.5. The model details are in the missing supplement.

**Literature.** For a normal-metal/superconductor interface the Andreev enhancement is at most 2, reached at Z = 0 [C-006]; a weighted sum of two gaps cannot exceed it.

**Alternatives.** A different model (a second contribution from a Dirac surface state) or a different normalisation may be behind the scale; the main text does not say.

**Standard practice.** P-13, P-15.

**Strongest reading.** Thermal smearing of a spectroscopic feature on a 1 meV scale between 2 and 10 K is expected; the specific simulation cannot be verified. The argument from it (Sec. V) is only that a feature on this scale should smear, which holds whatever the normalisation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(e); C-006
- **Would settle it:** State the simulation equations and normalisation.
- **Summary:** The plotted scale reaches 3.5, above the bound of 2 for the stated model, so the simulation as labelled is not checkable.

### E-04: Flat behaviour below 5 K

**Check.** Fig. 5(a,g,i) show width and G(0) constant below 5 K. Whether this is unconventional is judged in E-05: a switching window set by a critical current that saturates at low temperature behaves the same way.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,g)
- **Summary:** Width and zero-bias value are flat below 5 K in Fig. 5.

### E-05: Reduced thermal decoherence

**Claim (verbatim).** "has markedly reduced thermal decoherence" (Abstract, p. 1)

**Internal evidence.** The evidence is the absence of smearing of a window below 5 K, compared with a BTK simulation (E-03). The window edges coincide with a current-driven jump (C-01), which is not a spectroscopic energy and is not broadened by the Fermi function in the same way.

**Literature.** Critical-current features in contacts are non-spectroscopic [C-004].

**Alternatives.** Temperature-independent I_c below about Tc/3: expected for a superconducting link; not excluded.

**Standard practice.** P-10, P-20.

**Strongest reading.** The window is temperature-independent below 5 K. The separation part of the sentence is D-05 and the flat behaviour is E-04; neither measures decoherence.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: Figs. 3(b), 5(a); C-004
- **Would settle it:** Show that the edges are at a fixed voltage, not a fixed current, across contacts and temperatures.
- **Summary:** A flat window bounded by a switching current is not thermally smeared whatever its coherence; decoherence is not measured.

### E-06: Temperature at which the plateau goes

**Claim (verbatim).** "the plateau shows minimal thermal broadening below T*Kerr and disappears near TKerr rather than Tc." (Abstract, p. 1)

**Internal evidence.** Fig. 5(g): G(0,T)/G(0,18) falls from 43 to about 8 at 10 K and about 1 by 12 K, while the bulk transition is at 14.2 K. The width collapses near 9-10 K.

**Literature.** Not applicable.

**Alternatives.** A contact or edge link with its own lower critical temperature would do the same; that bears on the cause (E-07), not on the observation.

**Standard practice.** P-18: one device.

**Strongest reading.** On the device shown the feature is lost between about 10 and 12 K, below the bulk Tc and near the quoted Kerr onset.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a,g)
- **Summary:** On the device shown the excess is small by 10 K and gone by about 12 K, below Tc = 14.2 K.

### E-07: Is the plateau governed by TRSB?

**Claim (verbatim).** "Its temperature evolution is governed by TRSB" (Abstract, p. 1)

**Internal evidence.** Evidence is that the plateau is lost near the Kerr onset. The onset is uncertain by several kelvin (A-06). Below 5 K θK rises about threefold (Fig. 5(g)) while width and G(0) stay flat. The trivial composition has a comparable Kerr transition (A-08) and no plateau, so TRSB is not sufficient.

**Literature.** The Kerr signal of FeTe1-xSex has been attributed to surface ferromagnetism [C-001].

**Alternatives.** A weak link or contact region whose own critical current vanishes near 10-12 K: gives the same temperature dependence with no role for TRSB; not excluded.

**Standard practice.** P-6, P-11, P-24: no experiment changes TRSB while holding all else fixed.

**Strongest reading.** The two temperature scales are comparable on the device shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(g,i)
- **Would settle it:** Change the Kerr onset or domain state independently (field training, composition, thickness) and show the plateau follows; or measure contact I_c(T) and show it does not account for the collapse.
- **Summary:** A coincidence of onset on one device is not governance, and below 5 K the Kerr signal triples while the plateau does not change.

### E-08: Width against Kerr signal

**Claim (verbatim).** "the plateau width tracks θK across temperature [Fig. 5(i)]." (Discussion, p. 12)

**Internal evidence.** Fig. 5(g,i): θK ≈ 0.83, 0.87, 1.75 and 2.55e-7 rad at 5, 4, 3 and 2 K; the normalised width stays at 1.0. Sec. V states the width is constant below T*Kerr and also that it closely tracks θK. The same section says G(0,T) mirrors the saturation of the magnetization, but the plotted Kerr signal does not saturate.

**Literature.** Farhang et al. note that θK in this material keeps growing at low temperature [C-001].

**Alternatives.** The two quantities share only a decrease above 5 K, as many temperature-dependent quantities would.

**Standard practice.** P-14, P-16.

**Strongest reading.** Width and θK both fall between 5 and 10 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(g,i)
- **Would settle it:** A quantitative relation between width and θK, tested over the full range.
- **Summary:** Between 5 and 2 K θK triples while the width is constant.

### E-09: Width as an energy scale

**Claim (verbatim).** "Notably, the plateau’s width (∼ 0.8 mV) is also comparable to the energy scale associated with TKerr, providing an additional indication that the plateau is tied to the TRSB state." (Introduction, p. 3)

**Internal evidence.** Approximate half-widths: 0.15 and 0.25 mV (Fig. 3(b), two configurations), about 0.5 mV (Figs. 3(f), 5(a)), 0.7-0.8 mV (Fig. 4(d)), 1.0 mV (Fig. 1(k)). Each times the plateau conductance is a current of about 0.17-0.6 mA.

**Literature.** Not applicable.

**Alternatives.** Width = switching current × series resistance, a device property: fits the spread.

**Standard practice.** P-14, P-17.

**Strongest reading.** Some devices have half-widths below 1 mV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1(k), 3(b,f), 4(d), 5(a)
- **Would settle it:** Give widths for all contacts and show that they cluster at one voltage.
- **Summary:** The voltage width differs by several times between the paper's own spectra.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05, E-07
- Registry changes made in this phase: none
