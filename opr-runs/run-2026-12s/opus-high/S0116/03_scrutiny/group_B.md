# Group B: Static valence band (ARPES and resonant photoemission)

Passages re-read: Sec. III pp. 2–4; Fig. 1 (page and 400-dpi crop of panel g), Fig. 2 (400-dpi crop), Fig. 4a, b (400-dpi crop).

### B-01: p-type valence band crossing EF

**Check.** Fig. 1c, d show spectral weight up to EF along Γ–M, as expected for flux-grown MST, which [18] describes as a p-type conductor [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c, d show the valence band reaching EF, consistent with the known p-type character.

### B-02: polarization dependence from matrix elements

**Check.** Fig. 1d (S) shows the arrowed bands that are absent in Fig. 1c (P), and the V-shaped band appears in both. Attributing such differences to dipole matrix elements, and so to orbital symmetry, is standard [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The polarization contrast is visible and its matrix-element reading is standard.

### B-03: no striking differences at 95 eV; Mn 3d flat band at 3.2 eV

**Check.** Fig. 1e, f look alike; the Mn 3d peak in Fig. 1g reads −3.3 ± 0.1 eV, in agreement with "3.2 eV".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The two 95 eV maps look alike and the flat band sits at the stated energy within reading error.

### B-04: transfer of spectral weight from 8.5 eV towards EF

**Claim (verbatim).** "With the intake of H+ , we observe a transfer of spectral weight from EB =8.5 eV towards the bands next to the Fermi level and at the proximity of the Mn 3d band which appears to be slightly broader." (p. 2, Fig. 1g)

**Internal evidence.** Fig. 1g (400-dpi crop) shows one as-grown and one hydrogenated k-integrated EDC and their difference. Read from the crop (±0.05 arb. units): at −2.1 eV 1.72 vs 2.00 (+16 %), at −1.25 eV 1.56 vs 1.78 (+14 %), at −8.8 eV 1.27 vs 1.05 (−17 %). The difference is positive from EF to −3.0 eV (A1) and from −3.7 to −5.9 eV (A2), negative from −6 to −13 eV (A3), with a dip at the Mn 3d peak; the arrowed minimum of A3 is at −8.8 ± 0.2 eV, against "8.5 eV" in the text. So a redistribution of ≈15 % is visible in this pair. What is not given: how the two curves were normalized (they coincide at the Mn 3d maximum and at −12.5 eV, which suggests a normalization, unstated); the number of crystals, cleaves and spots behind each curve; any uncertainty (P-10, P-20, P-3).

**Literature.** Photoemission intensity is the spectral function multiplied by a matrix element that depends on photon energy and polarization, plus a background of secondaries [C-008]; intensity differences between two samples measured separately reflect the spectral function only if those are the same for both.

**Alternatives.** (1) Spot-to-spot or cleave-to-cleave variation: the 5 µm beam probes a small area of crystals with tens of percent antisite disorder, and a 15 % change in k-integrated weight is the size such variation can produce; nothing in the paper measures it. (2) A different secondary-electron background between cleaves, which would raise weight at high binding energy. (3) The normalization choice: a different normalization point moves the zero of the difference curve. (4) Effects of 46 h in aqueous acid other than hydrogen uptake (etching, Cl). No control excludes these (P-6, P-8, P-12).

**Standard practice.** A comparison of spectral weight between samples needs several spots or cleaves per sample, or the same crystal before and after treatment, a stated normalization and a robustness check (P-12, P-20, P-24). These are needed here because the effect is ≈15 %.

**Strongest reading.** In one pair of spectra, normalized in an unstated way, the hydrogenated FM sample has ≈15 % more weight between EF and −3 eV and ≈15 % less near −9 eV than the as-grown sample.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; paper: Sec. II (no sample numbers or normalization); C-008
- **Would settle it:** spectra from several spots and cleaves of each sample (or one crystal before and after hydrogenation, and after hydrogen release), with the normalization stated, showing the difference exceeds the spread between spots.
- **Summary:** A ≈15 % redistribution is visible in one pair of spectra; normalization, replication and controls are missing.

### B-05: A1 + A2 + A3 = 0 means conservation of spectral weight

**Claim (verbatim).** "The total sum of the areas below the integrated profiles equals zero (A1 + A2 + A3 = 0), indicating the conservation of the total spectral weight in the specific region of the Brillouin zone." (p. 2)

**Internal evidence.** The areas are not given, only the statement. If the two EDCs were normalized to equal area over the window, the sum is zero by construction; if they were normalized at a point (as the coincidence at the Mn 3d peak suggests), the sum depends on that choice. The normalization is not stated (P-10).

**Literature.** Measured intensity includes matrix elements and an inelastic background [C-008], so equal integrated intensity in one cut at one photon energy is not by itself a conservation of the spectral function.

**Alternatives.** Normalization artefact; background change.

**Standard practice.** State the normalization and give the areas with uncertainties.

**Strongest reading.** Under the authors' unstated normalization, the positive and negative areas of the difference curve are similar in size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1g, p. 2; C-008
- **Would settle it:** the normalization used and the three areas with uncertainties, under at least two normalizations.
- **Summary:** Zero net area may follow from the unstated normalization and is not a conservation law for one cut.

### B-06: hydrogen modifies charge density at specific lattice sites

**Claim (verbatim).** "This suggests that hydrogenation modifies locally the charge density around specific lattice sites, altering the hybridization between the Mn 3d and the Te/Sb p orbitals." (p. 2)

**Internal evidence.** The only evidence is the redistribution in Fig. 1g (B-04). Nothing in this section is site-resolved; the link to particular sites comes later from resPES energies (B-08) and XPS (Group F).

**Literature.** [18] proposes Mn–H–Te bonding from XPS and DFT in its supplementary material, which was not read [C-001]; it supports the idea as a hypothesis, not as a result of these spectra.

**Alternatives.** The same EDC change could come from the alternatives listed under B-04, or from a change in band filling or disorder broadening that is not tied to any site.

**Standard practice.** A site-specific claim needs a site-specific probe or a calculation of the spectral change for H at the proposed sites (P-13, P-29).

**Strongest reading.** (This is the body sentence behind abstract sentence 2; the headline flag sits on G-07, so B-06 is judged as a supporting interpretation, Major because G-07 must be narrowed if it is right.) Hydrogenation is accompanied by a redistribution of valence-band spectral weight in one pair of spectra; a local, site-specific origin is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1g, p. 2; C-001
- **Would settle it:** a calculation of the valence-band spectral change for H bound at the proposed sites compared with Fig. 1g, or resPES on the hydrogenated sample.
- **Summary:** The spectra show a redistribution but nothing that ties it to specific sites or to Mn–Te/Sb hybridization.

### B-07: resPES gives the Mn 3d partial DOS at 0.5, 3.2 and 6–9 eV

**Claim (verbatim).** "These measurements reflect the partial DOS, projected on the Mn 3d orbitals, revealing two main components, namely at 0.5 eV and 3.2 eV below EF , and a broad feature in the range between -6 eV and -9 eV of binding energies." (p. 3)

**Internal evidence.** Fig. 2a shows resonant enhancement at hν ≈ 640.1 ± 0.2 eV of a peak at −3.2 ± 0.2 eV, a shoulder at −0.4 ± 0.2 eV and a broad tail from about −5 to −10 eV, matching the text within reading error. The caption is one sentence; what Fig. 2b plots is not stated. Above resonance the broad feature changes shape with photon energy, and the paper does not show whether it stays at constant binding energy (resonant photoemission) or at constant kinetic energy (Auger emission). Resonant spectra also contain final-state satellites, so "partial DOS" is an approximation.

**Literature.** No source cited for the assignment.

**Alternatives.** L3VV Auger emission contributing at and above resonance; charge-transfer satellite rather than ground-state partial DOS for the 6–9 eV feature.

**Standard practice.** Show the feature positions against photon energy, or the constant-initial-state profile, to separate resonant and Auger channels.

**Strongest reading.** The features at −3.2 and −0.4 eV resonate at the Mn L3 edge and so have Mn 3d character; the 6–9 eV feature resonates too, but its nature is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, b, p. 3
- **Would settle it:** a plot of feature binding energy against photon energy through the L3 edge.
- **Summary:** Mn 3d character at −3.2 and −0.4 eV is shown; the 6–9 eV feature's nature and the PDOS reading are not.

### B-08: the bands affected by hydrogen are the Mn 3d-related ones

**Claim (verbatim).** "Coming back to Fig. 1c, it is now clear that the bands affected by hydrogen are the ones related to the Mn 3d states." (p. 3)

**Internal evidence.** The changes in Fig. 1g are at −0.7, −1.8 and −8.8 eV (arrows, ±0.1–0.2 eV); the Mn-resonant features in Fig. 2 are at −0.4, −3.2 and −5 to −10 eV. Two of the three arrows fall in Mn-resonant regions; the −1.8 eV change, the largest positive one, has no resonant Mn component in Fig. 2. resPES was measured only on the as-grown sample, so no Mn-resolved change on hydrogenation is shown. The sentence refers to Fig. 1c, which shows no hydrogenated data; Fig. 1g is presumably meant (P-18).

**Literature.** [9] finds Te p states dominating near the valence-band maximum [C-003], so the region near EF is not Mn 3d alone.

**Alternatives.** The changed weight near EF and at −1.8 eV could be of Te or Sb p character; energy coincidence does not identify orbital character.

**Standard practice.** resPES on both samples, or difference spectra on and off resonance (P-13).

**Strongest reading.** Part of the changed weight (near EF and at 6–10 eV) lies at energies where Mn 3d-derived states also contribute.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 1g, Fig. 2a, p. 3; C-003
- **Would settle it:** resonant (on/off Mn L3) spectra of the hydrogenated sample compared with the as-grown one.
- **Summary:** Energies only partly coincide, the −1.8 eV change has no Mn counterpart, and no resPES on hydrogenated MST is shown.

### B-09: the flat band at −3.2 eV is not affected

**Claim (verbatim).** "Interestingly, the localized states forming the flat band at -3.2 eV binding energy are not affected by hydrogen. This points to hydrogen primarily modifying the delocalized states that participate in the hybridization with Te or Sb orbitals" (p. 3)

**Internal evidence.** On p. 2 the paper says the Mn 3d band "appears to be slightly broader" on hydrogenation, and the difference curve in Fig. 1g has a dip at −3.2 to −3.4 eV with positive values on both flanks, the signature of broadening. The paper's own description and data therefore say the flat band does change, in width if not in peak height.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Fit the peak width in both spectra.

**Strongest reading.** The Mn 3d peak height is unchanged under the chosen normalization.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: p. 2 ("slightly broader"); paper: Fig. 1g difference curve at −3.2 to −3.4 eV
- **Would settle it:** fitted widths and positions of the Mn 3d peak in both spectra with uncertainties.
- **Summary:** The paper itself describes the flat band as broadened, and the difference curve shows it.

### B-10: increased weight at V1 and V2 in both FM and AFM

**Claim (verbatim).** "For both FM and AFM samples it is evident that hydrogenation results in the increase of spectral weight in the low energy band structure below EF , particularly at the V1 and V2 regions as shown in Figs. 4(a) and (b)." (p. 4)

**Internal evidence.** Read from the 400-dpi crop (±0.05 arb. units): FM (Fig. 4a), hydrogenated higher by ≈0.2 from −2.8 eV to EF, which is ≈10–12 % near V1 and −2 eV but ≈25 % at V2 (≈0.95 vs ≈0.75 at −0.35 eV; corrected in Phase 7 from "10–15 %"); AFM (Fig. 4b), higher at V1 (1.20 vs 1.02) and V2 (1.20 vs 1.05), but lower from −3.0 to −1.8 eV. The curves coincide near −3.2 eV in FM and near −1.0 eV and at EF in AFM, so the two panels appear normalized differently; no normalization, beamline, photon energy or temperature is given for these panels (P-10), and n = 1 per condition (P-20).

**Literature.** As under B-04 [C-008].

**Alternatives.** As under B-04; in addition, a different normalization point would change the sign of the AFM difference between −3 and −1.8 eV.

**Standard practice.** As under B-04 (P-12, P-24).

**Strongest reading.** In each pair, under unstated normalizations, the hydrogenated spectrum has ≈10–25 % more weight at V1 and V2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b; C-008
- **Would settle it:** the normalization and source of Fig. 4a, b, and repeat spectra on further spots or cleaves.
- **Summary:** An increase at V1 and V2 is visible in single pairs, with unstated, apparently different normalizations.

### B-11: orbital character of VBM and CBM from DOS calculations

**Claim (verbatim).** "From DOS calculations it is known that the valence band maximum is dominated by the partially hybridized Te 5p with the Mn 3d states, while the lowest part of the conduction band is a mixture of Mn 3d and Sb 5p states [9, 30, 31]." (p. 4)

**Internal evidence.** None; imported.

**Literature.** [9] states that "Te-p orbitals dominate the variation of the density of states near the VBM" [C-003]. The conduction-band composition and the Mn 3d admixture were not found in [9]; [30] and [31] were not opened [C-014], [C-015].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Te p character dominates near the VBM.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003; C-014; C-015
- **Would settle it:** the projected DOS in [30] or [31].
- **Summary:** The opened source confirms Te p at the VBM; the conduction-band statement was not confirmed.

## Group B summary

- Verdicts: 3 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-08, B-10 (G-04, G-05, G-07, G-10)
- Registry changes made in this phase: none
