# Phase 3: Group C, Electrical measurement and resistivity

### C-01: Substrate subtraction yields the intrinsic TaP resistance

**Claim (verbatim).** "The intrinsic TaP sheet resistance (RTaP) was obtained by subtracting the parallel contribution from the p-type Si substrate" (p. 8)

**Internal evidence.** A thickness-dependence study of thin metals grew 90 nm of thermal SiO2 to isolate the films from Si [C-001]. R_Si is given only as "~150 Ω/□" (6.7 mS). The values in Fig. 1E imply TaP sheet conductances of 1.01, 0.90, 1.06, 1.15, 1.25 and 1.80 mS (G = t/ρ). The film is thus only 12–21 % of the measured total. A 1 % error in the Si value is 0.067 mS: 7 % of the 2.3 nm film signal. No spread, wafer matching or temperature control of R_Si is given.

**Literature.** Wafer-to-wafer doping and thickness differences, temperature drift, and changes of the Si during plasma growth or annealing all shift G_TaP by a thickness-independent amount, which looks exactly like a surface channel.

**Alternatives.** P-12: an insulating substrate, or a measured bare value for each wafer before deposition with its uncertainty, and a cross-check by four-point probe on an isolating oxide.

**Standard practice.** Total stack conductance is higher for thicker films. The paper's own stack and 250 °C series limit how much of the inferred film conductance can be a common substrate residue (see Strongest reading), but not the absolute values.

**Strongest reading.** Authors' best reply: one independently measured bare-wafer value is used (p. 8). The 250 °C film at 3.5 nm (Fig. 2C) has only 0.12 mS, so a common over-attribution to the film cannot exceed that; each added stack layer adds 0.64–0.71 mS (Fig. 3F), which a common term cannot produce. This holds if all wafers share one baseline. At 0.12 mS the Fig. 1E values become 257 to 1070 µΩ·cm and the trend remains; the absolute values and wafer-to-wafer scatter stay unverified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 1E; C-001
- **Would settle it:** The thickness series on thick thermal oxide or quartz, or each wafer measured before and after deposition.
- **Summary:** R_Si is one loosely stated value, 4–7 times the film signal, with no spread or per-wafer baseline, so the intrinsic values are not established.

### C-02: 1.5 nm interfacial layer excluded from thickness

**Claim (verbatim).** "The ‘effective’ thickness is defined as the electrically active TaP region after excluding the ~1.5 nm SiNₓ/TaP interfacial layer formed during the N2 plasma SiNx capping process" (Fig. 1 caption)

**Internal evidence.** Ref 12 was read only as an abstract [C-006]: there 1.5 nm is the air-grown surface oxide of epitaxial Nb, not a nitride interface on TaP. No measurement of the layer or of its being non-conducting is shown. With physical thickness 3.8 nm, the 2.3 nm point would be 227 × 3.8/2.3 ≈ 375 µΩ·cm. The trend survives: physical-thickness values run from about 375 to 1080 µΩ·cm. Fig. 3B labels "2.3 nm" across a visible layer, as if it were a physical thickness.

**Literature.** The interface could conduct partly, or be of another width.

**Alternatives.** P-3: the correction needs a measured width and an uncertainty, propagated.

**Standard practice.** Some of the film next to the cap may be nitrided.

**Strongest reading.** Thickness series extrapolation or EELS profile of nitrogen at the interface.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption, Figs. 1D, 3B; C-006
- **Would settle it:** Thickness series extrapolation or EELS profile of nitrogen at the interface.
- **Summary:** No measurement of the excluded layer is shown; it changes the headline value by 65 %. The trend survives with physical thickness.

### C-03: 227 µΩ·cm at ~2.3 nm

**Claim (verbatim).** "reaching 227 µΩ·cm at ~2.3 nm film thickness" (Abstract; p. 4, Fig. 1E)

**Internal evidence.** Fig. 1E gives 227 ± 41 µΩ·cm. The single-layer point at the same effective thickness in Fig. 3F reads about 405 µΩ·cm. Fig. 3C gives about 690 µΩ·cm for the as-deposited film in the anneal series; the text identifies the annealed films as 2.3 nm (XRD, TEM) but the panel states no thickness. The 227 value is close to the annealed values (~230–240). The abstract quotes 227 without an uncertainty or the "effective" definition. Error bars are undefined and no sample count is given.

**Literature.** Sample-to-sample variation of R_Si (C-01) would produce this spread. If Fig. 3C used a thicker film, its 690 does not conflict, but Fig. 3F still does.

**Alternatives.** P-10 and P-11: one value per condition, or repeats showing the spread.

**Standard practice.** Established, under the paper's substrate subtraction: films of about 2.3 nm effective thickness read a few hundred µΩ·cm (227 to 405), below the thicker films of the same series. The single value 227 is not established as the film's resistivity.

**Strongest reading.** Authors' best reply: 227 ± 41 is the measured value of one series (Fig. 1E), and Fig. 3F is another batch that also falls below its thicker films (405 against 605 µΩ·cm). That keeps the low-resistivity conclusion, not the number. Replicate 2.3 nm films on isolating substrates and identify the Fig. 3C and 3F samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1E, 3C, 3F
- **Would settle it:** Replicate 2.3 nm films on isolating substrates and the identity of each plotted sample.
- **Summary:** 227 ± 41 µΩ·cm (Fig. 1E) is the lowest of the paper's 2.3 nm values: Fig. 3F reads about 405, and Fig. 3C apparently 690. Only "a few hundred" stands.

### C-04: Resistivity decreases with decreasing thickness

**Claim (verbatim).** "The resulting TaP films exhibit unconventional resistivity scaling: decreasing resistivity with decreasing thickness" (Abstract; Figs. 1E, 2C, 3F)

**Internal evidence.** Six points in Fig. 1E and three single layers in Fig. 3F (about 405, 605, 745 µΩ·cm) fall as films thin. Two checks from the paper's own data limit a substrate artefact, if one bare-Si value applies to all wafers (p. 8 gives one). The 3.5 nm, 250 °C film has 0.12 mS (Fig. 2C), which bounds a common over-attribution; with that removed, Fig. 1E still runs 257 to 1070 µΩ·cm. And stack increments (1.21−0.57 = 0.64 mS, 1.92−1.21 = 0.71 mS per 2.3 nm, Fig. 3F) cancel any common term: they correspond to about 330–360 µΩ·cm, against about 1170 for thickness added to a single film (0.085 mS/nm, 5.5 to 9 nm). Decreasing resistivity on thinning is also reported for amorphous CoSi [C-007] and NbP on Nb [C-003].

**Literature.** Still open: wafer-to-wafer differences in the Si, thickness-dependent composition or interface nitride, and thickness error at the thinnest films.

**Alternatives.** P-5: a bare wafer given the same plasma and cap, and an isolating substrate; P-8: a second transport method.

**Standard practice.** Established: in the 170 °C SiNx-capped films, under the paper's subtraction, inferred resistivity falls as the layers are made thinner. Magnitudes, and confirmation on an isolating substrate, are missing.

**Strongest reading.** Four-point or Hall data on thick thermal SiO2 for the same thickness series.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1E, 2C, 3F, p. 8; C-007; C-003
- **Would settle it:** Four-point or Hall data on thick thermal SiO2 for the same thickness series, with replicates.
- **Summary:** The paper's stack and 250 °C data argue against a common substrate offset, so the falling trend holds; its size is not secured without isolating substrates or replicates.

### C-05: Nearly an order of magnitude decrease

**Claim (verbatim).** "the room temperature resistivity of amorphous TaP thin films decreases by nearly an order of magnitude as the thickness is scaled from 18 nm down to ~2.3 nm" (p. 4)

**Internal evidence.** The paper's own values give 1000/227 = 4.4.

**Literature.** None.

**Alternatives.** P-10.

**Standard practice.** The inferred value falls by a factor of about 4.4.

**Strongest reading.** Replace with "about a factor of four".

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1E, p. 3
- **Would settle it:** Replace with "about a factor of four".
- **Summary:** 1000/227 is 4.4, not nearly 10.

### C-06: Conventional scaling in Ta-rich films

**Claim (verbatim).** "In contrast, Ta-rich ALD films (250 °C) display conventional metallic scaling with increasing resistivity at reduced thickness." (p. 5, Fig. 2C)

**Internal evidence.** Four points rise from about 880 µΩ·cm (17.5 nm) to about 3000 (3.5 nm), with no error bars. They inherit the substrate subtraction, but the rise is large: the inferred film conductance goes nearly to zero for the thinnest film.

**Literature.** Island growth or a dead layer under CVD-like conditions would give the same rise.

**Alternatives.** P-2: error bars.

**Standard practice.** The 250 °C films' inferred resistivity rises on thinning under the same analysis.

**Strongest reading.** The same series on an isolating substrate with error bars.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C
- **Would settle it:** The same series on an isolating substrate with error bars.
- **Summary:** The rise is shown, without uncertainties and on the same substrate assumption.

### C-07: Resistivity drop on annealing

**Claim (verbatim).** "the resistivity (Fig. 3C) decreases sharply from ~700 µΩ·cm in the as-deposited state to ~220 µΩ·cm after annealing at 300 °C and remains nearly unchanged upon further annealing up to 600 °C" (pp. 6–7, Fig. 3C)

**Internal evidence.** Fig. 3C reads about 690, 240, 228, 235, 235 µΩ·cm, matching the text. The film thickness is not given in the panel or caption. If it is 2.3 nm, the as-deposited 690 conflicts with 227 in Fig. 1E (C-03).

**Literature.** Annealing also changes the resistivity of the Si substrate and its oxide interface; bare-Si anneal controls are not reported.

**Alternatives.** P-5.

**Standard practice.** The inferred value of this sample set drops on the first anneal and then holds. Missing sample thickness and a bare-Si anneal control are caveats: four anneal temperatures give the same plateau (Fig. 3C), and p. 6 introduces the series with 2.3 nm films. The narrowing of "stability" is counted at B-06.

**Strongest reading.** State thickness and R_Si after each anneal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3C, 1E
- **Would settle it:** State thickness and R_Si after each anneal.
- **Summary:** The drop and plateau match Fig. 3C; the panel does not state the thickness and no bare-Si anneal control is reported.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
