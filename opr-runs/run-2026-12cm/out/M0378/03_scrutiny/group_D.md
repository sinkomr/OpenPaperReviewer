# Group D: temperature dependence and identification

Heights used below were read from Fig. 5 at 300 dpi by colour-pixel extraction (table in `00_extraction.md`), baseline 703–705.5 eV, reading uncertainty about ±4 px on the enlarged crop. The XAS behind each curve was normalised to 0–1 (p.6), so curves are comparable within a panel.

### D-01: crystalline lineshape unchanged with temperature

**Check.** The five curves of Fig. 5(a) have the same features at the same energies; the 709.5/708.8 height ratio is 0.38–0.42 at every temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Lineshape and peak ratio are constant in Fig. 5(a).

### D-02: crystalline XMCD scales with the magnetisation

**Claim (verbatim).** "and scales uniformly with the magnetisation, as expected for a well-ordered ferrimagnet." (p.6)

**Internal evidence.** No magnetisation against temperature is shown for these films. The 708.8 eV depth is 92, 185, 238, 233 and 217 px at 300, 200, 100, 50 and 10 K: it doubles between 300 and 200 K and then falls slightly on further cooling. YIG orders near 560 K, so its magnetisation is expected to change far less than twofold between 300 and 200 K (recalled, not verified here).

**Literature.** None cited.

**Alternatives.** Normalisation, ice, incomplete saturation or beam drift could set the amplitude.

**Standard practice.** Plot the integrated XMCD against temperature with M(T) (P-14, P-18).

**Strongest reading.** All features scale together (D-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a)
- **Would settle it:** integrated XMCD against temperature beside measured M(T).
- **Summary:** No M(T) is shown, and the amplitude changes look larger than a ferrimagnet far below Tc would give.

### D-03: Fe3+ peaks insensitive to temperature

**Claim (verbatim).** "the peaks due to Td Fe3+ and Oh Fe3+ sub-lattices, at similar energies to those found in the crystalline material, are relatively insensitive to temperature." (p.6)

**Internal evidence.** The 709.5 eV depth is 85, 139, 100, 88 and 94 px from 300 to 10 K: no trend, but 200 K is 1.6 times 300 K. The positive 708.4 eV feature also varies.

**Literature.** Not applicable.

**Alternatives.** Overlap with the growing low-energy feature, and the scale uncertainty seen in D-02.

**Standard practice.** Fitted amplitudes with repeat scans (P-17, P-18).

**Strongest reading.** The 709.5 eV feature has no systematic temperature trend, within a scatter of up to about 60 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(b)
- **Would settle it:** repeat spectra giving the amplitude scatter.
- **Summary:** No trend, but the amplitude scatter is large.

### D-04: antiferromagnetic Oh–Td coupling persists

**Check.** Independent paramagnetic sites would both polarise along the field and give the same XMCD sign; Fig. 5(b) shows opposite signs at the two site energies up to 300 K. This supports coupled, opposed sublattices in the probed layer.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Opposite dichroism signs require opposed moments.

### D-05: a temperature-dependent low-energy signal appears

**Claim (verbatim).** "On cooling to 10 K, an additional, strongly temperature-dependent dichroic signal emerges on the low-energy side of the Fe L3 edge." (abstract)

**Internal evidence.** The area below baseline between 706.2 and 708.3 eV is 15, 17, 130, 180 and 142 (px·eV) at 300, 200, 100, 50 and 10 K. The increase below 200 K is large and visible by eye.

**Literature.** Not applicable.

**Alternatives.** Drift or surface adsorption on cooling could produce a new signal; the number of films, scans and cooling cycles is not stated (P-17). The L2 growth at 10 K (Fig. 6) accompanies it.

**Standard practice.** Repeat on warming. Optional for the existence of the signal.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 5(b), 6
- **Summary:** The low-energy feature grows roughly tenfold between 200 K and 50–10 K.

### D-06: the growth agrees with the Brillouin function

**Claim (verbatim).** "the Brillouin function gives ⟨M ⟩/Msat ≈ 0.02 at 300 K and ≈ 0.57 at 10 K), consistent with the strong, non-linear growth of the feature on cooling." (p.6)

**Internal evidence.** The values recompute: for S = 2, g = 2, 5 T, B = 0.022 (300 K), 0.034 (200 K), 0.067 (100 K), 0.134 (50 K), 0.568 (10 K). Measured from the 300 K value, a paramagnet should grow in the ratio 0.012 : 0.045 : 0.11 : 0.55 at 200, 100, 50 and 10 K, so 10 K should be 4.9 times 50 K and 12 times 100 K. Fig. 5(b) gives areas above the 300 K value of 2, 115, 165 and 127: 10 K is 0.8 times 50 K and 1.1 times 100 K. The depth at the minimum gives the same ordering (48, 125, 146, 124 px). Scaling each curve to its own 709.5 eV peak still puts 10 K below 50 K. The text compares only the two end temperatures, and Fig. 6 subtracts only 300 K from 10 K. Overlap with Fe3+ peaks does not explain it: at 706.8 and 707.2 eV alone the 10 K depth is also below the 50 K one and within 1.4 times the 100 K one (re-read in Phase 7).

**Literature.** Brillouin function, textbook.

**Alternatives.** Zero-field splitting changes the function: the reviewer's ⁵D model of the paper's distorted site (`05_methods.md`, Topic 3) still gives 10 K about 3.4 times 50 K. A magnetic transition or freezing, correlated clusters, saturation by exchange coupling, ice or surface reduction during the run, or the order of measurement could give a step between 200 and 100 K followed by a plateau. Nothing in the paper excludes them.

**Standard practice.** Plot the feature against temperature (and field) with the predicted curve (P-22).

**Strongest reading.** The feature is much larger at 100 K and below than at 200–300 K. Its dependence is not that of isolated S = 2 spins.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5(b), p.6
- **Would settle it:** integrated low-energy XMCD against temperature and field, with repeats on warming.
- **Summary:** The paper's own curves do not grow from 100 K to 10 K, where a paramagnet grows eightfold.

### D-07: Curie-paramagnetic, magnetically decoupled

**Claim (verbatim).** "We attribute this to a minority, Curie-paramagnetic population of magnetically decoupled" (abstract)

**Internal evidence.** The only support for "Curie-paramagnetic" and "decoupled" is the temperature dependence, which IV and V call "Curie-like". Fig. 5(b) does not show it (D-06): the feature is about as large at 100 and 50 K as at 10 K. No fit, no field dependence and no isolated-signal plot is given.

**Literature.** The abstract of [11] reports antiferromagnetic order near 40 K in roller-quenched a-YIG [C-010]; the preprint of [10] reports asperomagnetic order below about 70 K in sputtered a-YIG [C-001]. These are other preparations, but they show that a-YIG need not be paramagnetic in this range.

**Alternatives.** Correlated or freezing moments, a clustered reduced phase, a surface layer formed under the Pt cap (D-10), or a cooling artefact. None is tested.

**Standard practice.** Brillouin or Curie–Weiss fit at several temperatures and fields (P-22); tier-3 evidence (P-9).

**Strongest reading.** A low-energy signal is weak above 200 K and strong at 100 K and below. Its magnetic character is not determined.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 5(b); C-001; C-010
- **Would settle it:** M against H and T for the isolated component (XMCD at 707.2 eV), compared with the Brillouin curve.
- **Summary:** The stated Curie-like behaviour is not in Fig. 5(b).

### D-08: the feature lies below the Oh Fe3+ multiplet

**Check.** Fig. 5 places the new minimum near 707.2–707.3 eV at 10–50 K, below the 707.6 eV first Oh feature of crystalline YIG. The observation holds; at 100 K the minimum is at about 707.6 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 10 K and 50 K minima are below the Oh multiplet onset.

### D-09: difference from magnetite

**Check.** Fig. 6 shows the a-YIG minimum about 0.4 eV below the magnetite Fe2+ minimum, without its 705–706.5 eV shoulder. The alignment of the two energy scales is not described and [38] was not reached, so this rests on the paper's figure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The differences are visible in Fig. 6.

### D-10: the signal is from Fe2+

**Claim (verbatim).** "Fe2+ ions at strongly distorted, under-coordinated sites." (abstract). Judged here: the valence, Fe2+. The geometry is judged in E-02 and E-06.

**Internal evidence.** The feature lies about 1.6 eV below the Td Fe3+ position, has little weight at the Fe3+ peaks and has L2 dichroism. Distorted Fe3+ calculations put the main peak about 2 eV higher (Figs. S3, E-03). This favours Fe2+. The K edge does not detect it (C-03).

**Literature.** The 1.5–1.7 eV Fe2+–Fe3+ shift is cited to [39, 40]; neither was reached.

**Alternatives.** The 2 nm Pt cap was deposited by pulsed laser ablation in vacuum on the film after annealing (p.3), and TEY probes only the top few nanometres. Surface reduction under the cap would give Fe2+ there and none in the bulk-averaging K edge. A thin reducing overlayer can do this: Co on an Fe oxide produced a new feature at 706.9 eV assigned to Fe2+ [C-004]; Pt is far less reactive, but energetic deposition is untested here. The paper has no uncapped control and does not discuss the cap as a source. The crystalline film was capped too (p.3) and Fig. 5(a) shows no growing low-energy feature, which argues against reduction by any Pt deposition; it does not settle it, since an amorphous network may reduce more easily and the ten-times stronger crystalline dichroism could mask a weak feature.

**Standard practice.** Uncapped or ex-situ-capped control, or a bulk-sensitive mode (P-5, P-20).

**Strongest reading.** The probed, Pt-capped surface contains Fe2+-like dichroism; whether the as-grown film does is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 7, Fig. S3; C-004
- **Would settle it:** Fe L-edge XMCD on an uncapped or differently capped film (or fluorescence yield).
- **Summary:** Energy favours Fe2+, but its origin under the Pt cap rather than in the film is not excluded.

### D-11: XAS difference shows wiggles, not an Fe2+ peak

**Claim (verbatim).** "XAS difference spectra (see figure S1) between crystalline YIG and a-YIG reveal derivative-like wiggles flanking the main absorption edge rather than a distinct, chemically shifted Fe2+ absorption peak" (p.8)

**Internal evidence.** Fig. S1 covers 704–708.5 eV only, below the L3 maximum, so it cannot show both flanks. The difference has positive maxima near 706.8 and 707.45 eV, where Fe2+ would add intensity, about 5 % of the shoulder height.

**Literature.** Not applicable.

**Alternatives.** Broadening, energy drift and normalisation to the shoulder all give such structure.

**Standard practice.** Show the whole edge.

**Strongest reading.** The pre-edge difference shows no single isolated Fe2+ peak.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1
- **Would settle it:** the difference over the full L3 and L2 range.
- **Summary:** The figure shows only the low-energy side.

### D-12: the minority dominates because it is strongly polarised

**Claim (verbatim).** "This minority nevertheless dominates the low-temperature XMCD because, unlike the largely compensated Fe3+ network, it is strongly polarised at low temperature." (abstract)

**Internal evidence.** At 10 K the low-energy feature is comparable to or larger than the Fe3+ features (Figs. 5, 6). The explanation rests on Curie paramagnetism: polarisation 0.57 at 10 K. Fig. 5(b) shows the same size at 100 K, where free spins would be polarised 0.067 (D-06).

**Literature.** Not applicable.

**Alternatives.** A larger number of weakly polarised or cooperatively aligned moments, concentrated in the TEY depth.

**Standard practice.** An estimate of the Fe2+ fraction needed from the measured amplitude, against the K-edge limit (P-3, P-22).

**Strongest reading.** A feature not visible at the K edge contributes strongly to the low-temperature surface XMCD, and a small compensated Fe3+ network makes that possible.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-07, D-10
- **Basis:** paper: Figs. 5(b), 6
- **Would settle it:** sum-rule moment of the isolated component with its temperature dependence.
- **Summary:** The dominance is seen; the paramagnetic reason for it is not shown.

## Group D summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-05, D-10
- Registry changes made in this phase: none
