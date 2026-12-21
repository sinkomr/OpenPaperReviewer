# Group A

### A-01: AFM roughness values

**Check.** The low-pressure AFM inset has a colour bar spanning 1.1 nm. For any set of heights spanning a range D, the RMS deviation is at most D/2 = 0.55 nm (Popoviciu bound), so "∼1nm" is inconsistent with the image as scaled (P-7). A clipped colour scale would remove the conflict; the image shows no large saturated areas. The 2.1 nm value fits the 13.9 nm range. No uncertainty, scan count or analysis step is given. The ordering rough > smooth is not in doubt.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 insets; p. 3
- **Would settle it:** The AFM height data with RMS computed from them, and the colour-scale limits.
- **Summary:** An RMS near 1 nm cannot come from a height range of 1.1 nm, unless the colour scale is clipped.

### A-02: Roughness reaches buried interfaces

**Claim (verbatim).** "Surface roughness of the bottom Nb layer translates to the other layers deposited on it." (p. 3)

**Internal evidence.** SEM of rough devices (Figs. 3a, S2) shows a visibly uneven top surface and barrier compared with smooth ones (Figs. 3c, S1). AFM is on single 80 nm Nb films, not the 160 (or 120) nm device layer. No interface metric for the stacks.

**Literature.** No reference is given. Conformal growth on a rough underlayer is common (recollection).

**Alternatives.** Higher Ar pressure also changes Nb grain size, density, oxygen content and resistivity; any of these, not only interface shape, could differ between the two sets. Nothing in the paper excludes this.

**Standard practice.** Buried-interface roughness is normally measured by TEM or XRR (P-12). The claim needs this because the rest of the argument is about the interfaces.

**Strongest reading.** The two deposition conditions give visibly different stacks: the device SEM (Figs. 3a against 3c) answers whether roughness reaches the barrier at the scale SEM resolves. What is missing is a measure of it, a caveat after which the comparison stands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a,c, S1, S2; p. 3
- **Would settle it:** Cross-sectional TEM or X-ray reflectivity giving interface width and correlation length for both stacks.
- **Summary:** Device SEM shows the rough stacks look rougher, but buried Nb/Pt and Pt/Ni roughness is not measured.

### A-03: Saturation fields

**Check.** In the 300 dpi crop both curves still rise between 130 and 200 mT (about 0.97-0.98 to 1.00), and the low-pressure curve is near 0.94 at 90 mT. The values look like loop-closure fields (about 100 and 140 mT), not saturation. The rough stack saturating later is visible. One film each, no uncertainty (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c
- **Would settle it:** State the criterion, show the full loop to higher field, and repeat on more than one film.
- **Summary:** The higher-pressure stack closes its loop later, but 130 and 90 mT have no criterion and neither curve is saturated there.

### A-04: In-plane anisotropy

**Check.** Remanence near 0.72-0.75 of the 200 mT moment (Fig. 2c) is what an in-plane easy axis in a 20 nm Ni film would give, but anisotropy is established by comparing with an out-of-plane loop, which is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; p. 3
- **Would settle it:** An out-of-plane M(H) loop for each stack.
- **Summary:** In-plane loops with high remanence are consistent with in-plane easy axis; no out-of-plane loop is shown.

### A-05: Out-of-plane component from roughness

**Claim (verbatim).** "This indicates additional out-of-plane component of magnetization at the rougher interface, consistent with earlier reports[39, 40]." (p. 3)

**Internal evidence.** The only measurement is in-plane M(H) (p. 3). The rough stack saturates later (Fig. 2c).

**Literature.** [39] is a tight-binding study of moments and interlayer coupling in Fe, Co, Ni / Cr superlattices with diffuse interfaces [C-014]; its abstract does not address demagnetization or out-of-plane moments. [41] (cited for the MR width) computes roughness-induced in-plane demagnetizing factors [C-015]; that this implies local out-of-plane fields at rough surfaces is my inference, not a statement in its abstract. [40] was not read beyond its record [C-018].

**Alternatives.** Later in-plane saturation also follows from domain-wall pinning, grain size, stress or oxygen at the higher-pressure interface. Nothing excludes these.

**Standard practice.** A canted moment is shown with out-of-plane magnetometry (P-12, P-4).

**Strongest reading.** Rough interfaces give local tilts of the Ni moment near the surface in principle, and the rough stack reverses differently. A net or functionally relevant out-of-plane component is not measured.

The narrower statement that roughness changes the Ni reversal behaviour stands, so the headline rule gives Major.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; p. 3; C-014, C-015
- **Would settle it:** Out-of-plane and in-plane M(H), or a depth- and direction-resolved probe (PNR, XMCD), on both stacks.
- **Summary:** Only in-plane data exist; a later in-plane saturation shows a difference in reversal, not a measured out-of-plane moment.

### A-06: Canted-magnetization condition met

**Check.** Uses A-05. The wider coercive field in Fig. 3b and later saturation in Fig. 2c are in-plane quantities. Bergeret and Tokatly require a particular exchange-field orientation relative to the SOC for the long-range component in transverse structures [C-002]; Satchell et al. designed multilayers with large remanence both in and out of plane [C-003], far from what is shown here (P-12). Roughness can produce local tilts, but their size is not estimated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Figs. 2c, 3b; C-002, C-003
- **Would settle it:** Direct measurement of the out-of-plane Ni moment (as in A-05).
- **Summary:** The out-of-plane component it rests on is not measured; a broader in-plane MR curve does not show it.

## Group A summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
