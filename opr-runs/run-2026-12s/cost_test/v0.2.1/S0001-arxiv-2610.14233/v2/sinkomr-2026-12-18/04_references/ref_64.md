# Reference [64]: Lin and Bird, J. Phys.: Condens. Matter 14, R501 (2002)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the method used for a headline claim

## 1. Record

Record check: matches. Crossref gives "Recent experimental studies of electron dephasing in metal and semiconductor mesoscopic structures", J. Phys.: Condens. Matter 14(18), R501-R596, issued 26 April 2002, authors Lin and Bird. IOPscience page (fetched via WebFetch) confirms "Topical review", volume 14, number 18, article R501, received 13 Feb 2002.
Notices on the source: none found (Crossref no update-to; no other check possible).

## 2. Access

Level reached: abstract. The abstract was read in full (OpenAlex record, api.openalex.org/works/doi:10.1088/0953-8984/14/18/201) and the IOPscience landing page (https://iopscience.iop.org/article/10.1088/0953-8984/14/18/201) was reached, but it states the full text needs a subscription. The NYCU repository copy (ir.lib.nycu.edu.tw) and scilit were refused by the session's network. The 96-page review was NOT read. Nothing below attributed to [64] comes from its body text.

## 3. What the source reports

- System, material or population: metal and semiconductor mesoscopic structures of various dimensionality and disorder (3D metal films, low-diffusivity films near the metal-insulator transition, semiconductor quantum wires, ballistic quantum dots).
- Method: review of weak-localization and related measurements of the dephasing time tau_phi.
- Conditions or regime: abstract only. "Significant attention is devoted to ... three-dimensional metal films, in which dephasing is found to predominantly arise from the influence of electron-phonon (e-ph) scattering." Electron-electron scattering "is also found to be the dominant source of dephasing in ... semiconductor quantum wires", where the Nyquist mechanism "is the stronger effect at a few kelvins", with a crossover to large-energy-transfer e-e scattering seen "at temperatures as high as 30 K".
- Main results (abstract): e-ph in 3D metal films, Nyquist e-e in low-dimensional semiconductors, and an unexpected saturation of tau_phi below about 1 K. The abstract gives no exponents p.
- Limitations its authors state: "our understanding of the e-ph interaction remains incomplete" (abstract).

Supporting quotation: "Electron-electron scattering is also found to be the dominant source of dephasing in experimental studies of semiconductor quantum wires" (abstract).

Related source actually read (NOT [64]; same first author, different document): J. J. Lin, T. J. Li, Y. L. Zhong, "Electron dephasing near zero temperature: an experimental review", J. Phys. Soc. Jpn. 72 (Suppl. A), 7 (2003), arXiv:cond-mat/0209275, full text read (see ref_extra_lin2003.md). It states: in 3D "tau_i^-1 ~ tau_ep^-1 ~ T^p, with 2 <~ p <~ 4. In lower dimensions, the Nyquist e-e scattering dominates ... tau_i^-1 ~ tau_ee^-1 ~ T^p ... with p = 2/3 in one dimension and p = 1 in two dimensions." Those are exponents of the rate 1/tau, not of the length. I could not confirm that the 2002 review gives the same numbers; its abstract is consistent with them.

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "A value of p = 0.5 is expected for electron-electron scattering while p = 1 corresponds to electron-phonon interaction [22,64]. Our intermediate value of p = 0.7 suggests that both mechanisms contribute to the dephasing, with electron-electron scattering playing the major role." (Results, p. 10) | p = 0.5 for e-e and p = 1 for e-ph, with L_phi proportional to T^-p | D-03 |
| Conclusion p. 14: "The phase-coherence length follows L_phi ~ T^-0.7, indicating contributions from both electron-electron and electron-phonon scattering" | same | D-03 |
| "consistent with the Nyquist theory of expectations for dephasing in a diffusive two-dimensional system [62,63]" (p. 10; this cites [62,63], not [64]) | 2D Nyquist | D-02 |

## 5. Alignment

- Same system, material or population? Not established at this access level. The abstract is about metals and semiconductor wires/dots, not topological-insulator or TCI films.
- Same regime? Unknown for [64]. From the companion review (a different document) for the paper's numbers: 2D Nyquist e-e gives rate T^1, so L_phi proportional to T^-1/2 (p = 0.5), which matches the paper's e-e value. For e-ph the rate goes as T^p_ep with p_ep from 2 to 4, so L_phi proportional to T^-p_ep/2 and p would be 1 to 2, not "p = 1" as a typical value; p = 1 is the lower end (p_ep = 2). So the paper's wording "p = 1 corresponds to electron-phonon interaction" is at best the lower bound of a range, if the 2002 review agrees with its 2003 companion (unverified). Film thickness 50 nm against L_phi of 134 nm (2.5 K) falling to 43-47 nm (10 K): L_phi is below the thickness at the top of the range, so dephasing is 3D there (my inference). The 3D Nyquist e-e exponent for L_phi (tau^-1 proportional to T^(3/2), so p = 3/4) is from recall and unverified; the companion review does not give it. If that value is right, a 2D-to-3D e-e crossover alone could push the fitted p from 0.5 towards 0.75 without any e-ph contribution, so p = 0.7 would not by itself require both mechanisms. Also a low-temperature saturation of tau_phi (the review's central theme) would flatten L_phi(T) and lower p.
- Same quantity? The review discusses tau_phi (time). The paper's p is for L_phi (length), L_phi = sqrt(D tau_phi), so p_length = p_time/2; the paper does not say which it uses for "p = 0.5" and "p = 1" but the numbers only make sense as length exponents.
- Experiment or theory, and does the paper treat it as the right one? Experimental review; the paper uses it as the theoretical expectation, which a review can serve for but with the caveat on dimensionality.
- Does the source report the opposite, or a null result? Not known at this access level.

## 6. Citation verdict

Could not access. Only the abstract (plus the publisher's statement that the full text is subscription-only) was read; it does not settle the exponents. The abstract suggests the review concerns 3D metal films (e-ph) and semiconductor wires (Nyquist e-e), which is not the paper's 2D/3D-crossover TCI film system. A related, different document by the same lead author supports p = 0.5 for 2D e-e (as a length exponent) and gives e-ph rate exponents of 2-4 (length exponents 1-2).

## 7. Consequence

None made. If the full text were read: D-03 (headline: "both mechanisms contribute ... e-e the major role") depends on the exponent values. Subject to confirmation in the full text, D-03 would be narrowed (exponent 0.7 lies between 0.5 and a range 1-2, and a 3D e-e exponent near 0.75 plus a film thickness of 50 nm against L_phi of 43-134 nm leaves an alternative that does not need e-ph); D-02 (2D Nyquist) is weakened by L_phi falling below the thickness at 8-10 K.

Citation id in the citations table: C-015
