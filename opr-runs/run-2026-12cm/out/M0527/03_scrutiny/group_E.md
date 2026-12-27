# Phase 3: Group E, Morphology and damage

### E-01: Yield and swelling correlation

**Claim (verbatim).** "The phase transition manifests as a giant enhancement in yield of low-order harmonics, which is strongly correlated with surface swelling as measured by atomic force microscopy." (Abstract; §V)

**Assessment.** h5 reaches its plateau at 1.6×10^14; swelling is about 0.7 nm there and reaches 1.2 nm at 3×10^14. At 3.5–7.8×10^13 h5 is already about 90–350 times c-Si while the step is only 0.2–0.25 nm. The two therefore share a saturation region (within about a factor of two in dose) but are not proportional, and no correlation measure or AFM error bar is given. On a linear yield scale the two would correlate closely, and the paper's body speaks of the saturations coinciding; the abstract ties the whole "giant enhancement" to swelling, which the orders-of-magnitude view does not bear out. "Strongly correlated" should read as coincident saturation onset.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, 7c
- **Would settle it:** AFM and HHG on the same fields with error bars at more doses between 3×10^13 and 3×10^14.
- **Summary:** Both level off near 2–3×10^14, but most of the h5 rise happens before measurable swelling.

### E-02: Swelling values

**Claim (verbatim).** "The swelling gradually begins to grow at an ion dose around 1014 cm−2 and peaks around 1 nm step height at a dose of 3 × 1014 cm−2" (§V, Fig. 7c)

**Assessment.** Read ±0.1 nm from the plot; one field per dose apparently, no error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7c
- **Summary:** Fig. 7c shows 0.7 nm at 1.6×10^14 and 1.0–1.2 nm from 3×10^14 to 5×10^15.

### E-03: Density reduction

**Check.** Recomputed: 1/70 = 1.4 %, 1.2/60 = 2.0 %. Custer et al. report 1.8 ± 0.1 % [C-007], abstract. The paper neglects implanted volume, fair at 3×10^14 (about 0.06 nm) but not at 5×10^15, where 5×10^15 cm^-2 of Ga is about 1 nm of material; sputter removal of the opposite sign (about 2 nm for an assumed yield of 2) then also enters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 1.0–1.2 nm over 60–70 nm is 1.4–2.0 %, matching the literature 1.8 %.

### E-04: Onset of etching

**Claim (verbatim).** "this higher-dose regime is also correlated with the onset of etching at a Ga dose around 1016 cm−2" (§V, Fig. 7)

**Assessment.** Fig. 7c and the lineout of Fig. 7b agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7b,c
- **Summary:** The step turns negative at 10^16 and reaches −4 nm at 2×10^16.

### E-05: Linear etch rate

**Claim (verbatim).** "We observed an approximately linear etch rate with dose." (§V)

**Assessment.** Points exist at 10^16 (two) and 2×10^16 only; two doses cannot test linearity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7c
- **Would settle it:** AFM at three or more further doses between 10^16 and 4×10^16.
- **Summary:** Only two doses lie in the etching region.

### E-06: Damage sensitivity and etching

**Claim (verbatim).** "At very high dose, we observe an increased sensitivity to laser-induced damage, which is correlated with FIB-induced etching." (Abstract; §V)

**Assessment.** Fig. 3b falls from about 400 to 130–265 GW/cm^2 above 5×10^15 and Fig. 7c turns negative at 10^16. The statement is a correlation and claims no causation. LIDT determination is not described (P-16).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 7c
- **Summary:** Threshold collapse and etching both set in near 10^16 cm^-2.

### E-07: Doping and non-thermal melting

**Claim (verbatim).** "the extremely high doping fraction could make the lattice less stable to non-thermal melting [65]" (§V)

**Assessment.** Werner et al. [C-002] study single mid-IR pulse damage of undoped Si(100). It reports ultrafast melting and amorphisation, not doping-assisted non-thermal melting. The paper words the point as a possibility. Ga segregation and low-melting Ga-rich regions would be another route.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A source on doping-dependent non-thermal melting, or drop the citation.
- **Summary:** The cited study is on undoped silicon and does not address doping or non-thermal melting.

### E-08: Ga-rich nanoparticles

**Claim (verbatim).** "Energy dispersive x-ray spectroscopy reveals that laser damage leads to the formation of Ga-rich nanoparticles" (Abstract; §VI)

**Assessment.** Fig. 8d shows localised Ga-rich spots; Fig. 2d,f show a smooth Ga layer at 4×10^16 without irradiation. This is one damaged spot and one lamella. Particle composition is not quantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 8d
- **Summary:** Ga clusters appear in the damaged lamella and not in the undamaged one at the same dose.

### E-09: Porosity

**Claim (verbatim).** "Energy dispersive x-ray spectroscopy reveals that laser damage leads to the formation of Ga-rich nanoparticles and porosity at the surface." (Abstract; §VI)

**Assessment.** Fig. 8c–e show a highly irregular surface, oxygen around the Ga-rich features well below it, and local Si deficits. The body text says the oxygen "suggests" porosity; the abstract and conclusion state it as found. Oxide formed in molten material, or oxidation after opening of cracks, gives the same map. No pore imaging or thickness-corrected density is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §VI, Fig. 8
- **Would settle it:** HAADF tomography or EELS thickness mapping to show voids, and a lamella capped or handled without air exposure.
- **Summary:** Roughening and deep oxygen are shown; porosity is inferred from the oxygen.

### E-10: Bright regions

**Claim (verbatim).** "the bright regions in the TEM image correspond to Ga-rich nanoparticles" (§VI, Fig. 8)

**Assessment.** Overlaying panels by position, the two buried bright particles coincide with Ga spots ringed by O. Some large bright patches near the surface show no matching concentration. The imaging mode of panel c is not stated, so bright contrast cannot be read as heavy element or as void.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 8c,d
- **Would settle it:** State the mode and give an overlay of c and d.
- **Summary:** Two deeper bright features match Ga spots; several other bright areas do not clearly.

## Group E summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
