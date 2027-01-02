# Group C: Temperature-dependent Nernst signal

### C-01: Pronounced Nernst signal near Tc in films

**Claim (verbatim).** "we observe a pronounced Nernst signal near Tc in the (111)-oriented SrRuO3 thin films." (abstract; Fig. 2)

**Internal evidence.** Fig. 2 shows sharp peaks in the plotted voltage: about 87 nV mm⁻¹ K⁻¹ (800 nm, 142 K) and 53 (10 nm, 144 K), against about 10 at 100 K. The loops in Fig. 3a,b are hysteretic and reverse with field, with comparable amplitudes, so the peak voltage is of magnetic origin.

**Literature.** Nernst signals of SrRuO3 films have been measured before [C-009].

**Alternatives.** A smooth change of the temperature drop across film and substrate cannot make a peak this sharp. An ordinary Nernst signal would not give remanent loops.

**Standard practice.** Error bars and repeat runs are missing (P-3, P-19).

**Strongest reading.** At 2 kOe, each film shows a magnetic transverse voltage that peaks near 140–145 K. The statement is about a signal, not a coefficient (see C-09, C-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3a,b
- **Summary:** The peaks and loops are shown directly.

### C-02: Slab signal follows bulk αxy

**Claim (verbatim).** "In the polycrystalline SRO slab, the temperature dependence of the ANE closely follows the temperature dependence of the transverse Peltier coefficient αxy reported for bulk SRO single crystals [57]." (p. 3)

**Internal evidence.** In Fig. 2 the slab reaches its full value by about 140 K, stays at 22–25 down to about 80 K, then falls.

**Literature.** Fig. 3d of ref. [57] (read as arXiv:cond-mat/0610324) shows αxy of a SrRuO3 crystal growing gradually on cooling: roughly 18% of its maximum at 140 K, 65% at 100 K, with the maximum near 60–80 K [C-001]. The slab is at about 100% of its plateau at 140 K. The shapes differ well beyond reading uncertainty. The generic description in [57] (αxy 'almost proportional to M') covers several materials and is not what its SrRuO3 panel shows.

**Alternatives.** Also αxy and an uncorrected voltage are different quantities (αxy needs Sxx, σxx and the Hall angle).

**Standard practice.** Convert to αxy and overlay (P-22).

**Strongest reading.** Both curves rise below Tc and vanish toward T = 0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 2
- **Would settle it:** An overlay of the slab αxy, derived from measured transport, on the crystal data.
- **Summary:** The cited crystal curve has a very different shape.

### C-03: Film signal rises monotonically to Tc

**Claim (verbatim).** "in the case of SRO thin films, the transverse Nernst signal shows a monotonic increase with temperature up to Tc, without any reversal of polarity unlike the AHE" (p. 3)

**Internal evidence.** Polarity does not reverse. The increase is not monotonic to Tc: the 800 nm signal peaks at 141–143 K and has fallen to less than half by 155 K, its quoted Tc, and it has a small bump and dip near 36–42 K.

**Literature.** The AHE of SrRuO3 changes sign with T (Fang et al., arXiv:cond-mat/0310232) [C-014].

**Alternatives.** None.

**Standard practice.** State the peak temperatures.

**Strongest reading.** The film signals keep one sign and peak near 142–145 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2, p. 2
- **Would settle it:** Nothing further; correct the wording.
- **Summary:** Signal turns over below the quoted Tc of the 800 nm film.

### C-04: Film signal scales like ZFC magnetization

**Claim (verbatim).** "it follows a clear scaling trend reminiscent of the ZFC magnetization." (p. 3)

**Internal evidence.** Both have a maximum near 140 K. But for the 800 nm film the ZFC M in Fig. 1b is negative below about 115 K (about −0.025 emu/mm³ at 15 K) while the Nernst voltage in Fig. 2 stays positive there. The field history of Fig. 2 is not given.

**Literature.** None cited.

The 10 nm film alone shows a loose resemblance (both curves peak near Tc and fall toward zero at low T), but not proportionality.

**Alternatives.** Fig. 2 may have been taken after field cooling, in which case the ZFC curve is the wrong comparison.

**Standard practice.** Measure M and V with the same thermal and field history (P-2).

**Strongest reading.** Both curves have a peak near Tc; no scaling relation holds across the range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1b, 2
- **Would settle it:** M(T) and V(T) taken with one protocol, plotted as V against M.
- **Summary:** Signs differ over 100 K in the 800 nm film.

### C-05: Ordering of signals between samples

**Claim (verbatim).** "near Tc, the SRO slab exhibits a lower ANE signal than both SRO thin films, whereas the SRO 800nm thin film shows a higher signal than the SRO 10nm thin film." (p. 3, Figs. 2, 3)

**Internal evidence.** The plotted numbers are ordered as stated. Their unit, nV mm⁻¹ K⁻¹, is a voltage per probe length per temperature difference, not a Nernst coefficient. Derivation: S = (V/l_y)/(ΔT/l_z) = [V/(l_y ΔT)]·l_z, so each curve must be multiplied by the length l_z over which its 10 K falls. l_z is not given for any sample, and for a film most of the drop can be in the substrate and contacts.

**Literature.** The cited setup (ref. [56], read as arXiv:2004.12562) defines ∇T as T2 − T1 across a bulk sample of stated size [C-010].

**Alternatives.** Different l_z, substrate thickness and thermal contacts can change the ordering and ratios; nothing excludes it. The two films are both on c-cut sapphire, so their ratio to each other is more likely to be meaningful than either ratio to the slab, if substrate thickness and mounting were the same; the paper states neither. One sample of each kind.

**Standard practice.** Measure the temperature drop across the ferromagnet, or calibrate with on-chip thermometry (P-22).

**Strongest reading.** The measured voltages per mm and per applied kelvin are ordered this way; the ordering of Nernst coefficients is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; C-010
- **Would settle it:** Sample dimensions and the ∇T in each SrRuO3 layer.
- **Summary:** Signals are not normalised to the gradient in the material.

### C-06: Slab signal low because M is lower

**Claim (verbatim).** "In the polycrystalline SRO slab, the reduced ANE arises from lower magnetization" (p. 3)

**Internal evidence.** Fig. 1 gives the slab M in emu/g and the films in emu/mm³. Converting with the SrRuO3 density, 6.47 g/cm³ (a_pc = 3.93 Å): at 145 K the slab's ZFC value of about 11 emu/g is about 0.07 emu/mm³. The 10 nm film has about 0.022–0.025 emu/mm³ there, the 800 nm film about 0.075–0.085. The slab therefore has about three times the magnetization of the 10 nm film, yet a smaller signal.

**Literature.** None cited.

**Alternatives.** Gradient normalisation (C-05). The conversion uses full density; a porous pellet has less moment per volume, but it would have to be below about a third of full density to fall under the 10 nm film.

**Standard practice.** Compare all samples in one unit (P-16).

**Strongest reading.** The slab's M is comparable to the 800 nm film's and above the 10 nm film's.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a–c
- **Would settle it:** M in the same units and field history for all three, with V divided by a measured ∇T.
- **Summary:** The paper's own data show the slab is not lower in M than the 10 nm film.

### C-07: ANE converse of anomalous Peltier

**Claim (verbatim).** "While ANE is the converse of the anomalous Peltier effect, related via Onsager reciprocity[58]" (p. 3)

**Internal evidence.** Background statement.

**Literature.** The Onsager partner of the transverse thermopower is the transverse Peltier (anomalous Ettingshausen) coefficient. Ref. [58] (read as arXiv:2307.03731) tests αij(H) = αji(−H) for thermoelectric conductivity [C-015].

**Alternatives.** None.

**Standard practice.** Name the Ettingshausen effect.

**Strongest reading.** ANE has an Onsager-reciprocal transverse effect; the name used can be read as the longitudinal Peltier effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-015
- **Would settle it:** Wording change.
- **Summary:** Imprecise name for the reciprocal effect.

### C-08: ANE weighted by E_F

**Claim (verbatim).** "while the ANE is governed by the Berry curvature of states at or near the Fermi level, weighted by Ef[60]." (p. 3)

**Internal evidence.** Background statement.

**Literature.** Berry-phase theory gives a Mott relation for the anomalous Nernst response (ref. [59], abstract) [C-016]: the weight is an entropy-density window around E_F, not E_F itself. The abstract of [60] does not address it [C-023].

**Alternatives.** None.

**Standard practice.** Correct the wording.

**Strongest reading.** ANE is set by Berry curvature of states within about kBT of E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-016
- **Would settle it:** Wording change.
- **Summary:** The weighting is not by E_F.

### C-09: Marked amplification of the Nernst response

**Claim (verbatim).** "the temperature- and magnetic-field-dependent ANE measurements demonstrate a marked amplification of the Nernst response near (Tc) in the (111)-oriented SRO thin films." (conclusion, p. 5)

**Internal evidence.** The peak is in a voltage at a fixed 2 kOe. At 100 K and 55 K the film loops are nearly linear with little remanence (Fig. 3c,d; Fig. 4f) and show no approach to saturation by 2 kOe, so the films are not magnetically saturated there. The low values below about 120 K therefore reflect, at least partly, how little of the magnetization 2 kOe can align, while near Tc the same field aligns nearly all of it (Fig. 3a).

**Literature.** The usual anomalous Nernst analysis takes the saturated, field-odd part extrapolated to H = 0 (ref. [57]) [C-001]. Bulk SrRuO3 αxy peaks near 60–80 K, not near Tc [C-001].

**Alternatives.** Field-limited domain alignment (not excluded); a change of film temperature drop (cannot give a sharp peak); a real maximum of the coefficient near Tc (possible, untested).

**Standard practice.** Loops to saturation at each temperature, and ∇T in the film (P-22, P-23).

**Strongest reading.** The voltage at 2 kOe peaks near Tc. An amplification of the anomalous Nernst coefficient, relative to lower temperatures, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3c,d, 4d,f; C-001
- **Would settle it:** Saturated Nernst loops from 20 to 180 K in fields of several tesla.
- **Summary:** The peak at fixed low field is confounded with incomplete saturation.

### C-10: Slab signal low from averaging and scattering

**Claim (verbatim).** "averaging of magnetic anisotropy due to randomly oriented grains, and additional attenuation from grain boundary scattering and structural defects." (p. 3)

**Internal evidence.** No grain-size, microstructure or scattering analysis is given. The slab's resistivity is several times the films'.

**Literature.** None cited.

**Alternatives.** The difference may come from the unknown l_z (C-05) or porosity.

**Standard practice.** Vary grain size or density at fixed geometry (P-7).

**Strongest reading.** These are candidate contributions only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Gradient-normalised coefficients for pellets of different density and grain size.
- **Summary:** No test of either mechanism.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05, C-09
- Registry changes made in this phase: none
