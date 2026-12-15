# Verification log

Done in a fresh context: no (this run had no sub-agent tool; the whole method, including this phase, ran in one agent that remembers the reasoning behind the review, so the check is weaker than the method intends)
Web access: yes

## 1. Sources

Twenty-five outside sources are in `citations.json` (C-001 to C-025). Records were checked by `scripts/verify_citations.py` on `citations.json`: 25 of 25 match their identifiers (first author, year and title). The first run reported one mismatch, C-002, because the reference text had the author name without its umlaut (Huett for Hütt); this was a transcription error in the review, corrected in `citations.json` and in `04_references/ref_46.md`, and the second run reported 25 matches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Suzuki et al., Nature Physics 12, 1119 (2016) [64] | metadata | could not open beyond the record (no abstract returned) | n/a | kept as unverified; used only as context for G-01; no verdict rests on it |

Valid at the access level stated in `citations.json`: C-001 to C-009 and C-011 to C-025 (24 sources). Of these, five were read in full text (C-001, C-002, C-003, C-006, C-007) and nineteen at abstract level. Abstract-level sources whose abstract did not settle what the paper cites them for are recorded in `04_references/` with the verdict "Could not access" ([16], [51], [57], [59], [21], [43], [44], [53], [54], [60]); no Contradicted or Critical verdict rests on any of them. Full texts of C-012 and C-013 ([53], [54]) were not reachable (the publisher and Europe PMC hosts were refused by the network proxy). C-017 ([59]) has an erratum (Phys. Rev. B 94, 039901) whose contents were not read; C-024 is recorded only to note that an erratum exists for [48].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | plotted slope 0.084 gives C = 11.9, mu_eff = 9.75 mu_B, theta_P about -19 K | 11.90; 9.76 mu_B; -19.0 K | C = 1/0.084; mu = sqrt(8C); theta = 300 - 26.8/0.084 | yes |
| A-03 | for 10.41 mu_B and -14 K, chi^-1(300 K) = 23.2 against the plotted 26.8 | 23.18 | (300 + 14) x 8 / 10.41^2 | yes |
| A-04 | free-ion Dy3+ effective moment 10.65, g_J J = 10 | 10.646; 10.0 | g = 4/3, J = 15/2; g sqrt(J(J+1)); g J | yes |
| E-04 | optical sigma_dc = 135 S/cm at 5 K | 135.2 S/cm | eps0 omega_p^2 / gamma with omega_p = 180 meV = 1452 cm^-1, gamma = 260 cm^-1 (omega = 2 pi c nu) | yes (plot: 133) |
| E-02 | omega_p^scr 29 and 34.5 meV equal 234 and 278 cm^-1 | 233.9; 278.3 | meV x 8.066 | yes |
| E-02 | eps_inf about 27 at all temperatures | 27.2 (5 K); 26.8 (295 K) | (omega_p / omega_p^scr)^2 | yes |
| E-04, E-05 | optical sigma_dc rises 26% over 35-295 K; transport by 1.85; optical is 26% below transport at 295 K | 0.162/0.129 = 1.26; 0.22/0.119 = 1.85; 1 - 0.162/0.22 = 0.264 | values read from Fig. 5(a) | yes (read by eye) |
| E-07 | omega_p of DyPtSb about 4.8 times GdPtBi's unscreened value at 10 K | 1452/300 = 4.84 | C-002 states about 300 cm^-1 at 10 K | yes |
| E-11 | m*/m_e = 0.04-0.2 | 0.043-0.208 | m* = n e^2 / (eps0 omega_p^2) for n = 1e18-3.4e18 cm^-3, omega_p = 150-180 meV | yes |
| C-03 | zero-field conductivity from the three-band parameters 1.54e3 S/cm (0.65 mOhm cm) against 233 S/cm (4.3 mOhm cm) measured | 1536 S/cm; 0.651 mOhm cm; ratio 6.6 | e sum(n_i mu_i) with n = 1.3e18, 1.16e18, 9.18e17 cm^-3, mu = 691, 3873, 4571 cm^2/Vs | yes |
| C-03 | model sigma_xy(9 T) = 10.1 kS/m | 10.10 kS/m | classical three-band Drude sums | yes (Fig. S3(a): about 10) |
| C-03 | model MR +16%, +60%, +199%, +519% at 1, 2, 4, 9 T | +15.9, +60.3, +199.1, +519.1% | rho_xx(B)/rho_xx(0) - 1 from sigma_xx, sigma_xy | yes |
| C-03 | model rho_xy(9 T) = 2.1 mOhm cm | 2.08 | sigma_xy / (sigma_xx^2 + sigma_xy^2) | yes (measured about 4.2) |
| C-03, G-01 | 4 K two-band parameters (n_h = 1.2e18, mu_h = 1200; n_e = 7.5e16, mu_e = 5500; read from Fig. S3f) give 297 S/cm and orbital MR +19%, +35%, +45% at 2, 4, 9 T | 296.8 S/cm; +18.9, +34.8, +44.9% | same formulas | yes (parameters read by eye) |
| C-05 | high-field Hall slope 0.47 mOhm cm/T gives n = 1.3e18 cm^-3 and mu_H about 1100 cm^2/Vs | 1.33e18; 1093 | n = 1/(e R_H); mu_H = R_H/rho with rho = 4.3 mOhm cm | yes |
| B-08 | HLN prefactor about -3.4e7 m^-1 (L_phi = 100 nm, 0.4 T, Delta sigma = -600 ohm^-1 m^-1) | x = 0.0411; bracket 1.417; e^2/(2 pi^2 hbar) = 1.233e-5 S; alpha = -3.43e7 | alpha = Delta sigma / ((e^2/(2 pi^2 hbar)) [psi(1/2 + x) - ln x]), x = hbar/(4 e L_phi^2 B) | yes |
| D-04 | C4 crosses zero near 3.8 T; C2 stays between -0.09 and -0.145 mOhm cm | n/a | read from Fig. S4(c) by eye | not recomputable; read by eye |
| F-05 | gap in Fig. 6(d) about 0.13-0.19 eV against 0.11 eV | n/a | read from the Fig. 6 band plot | not recomputable; low confidence |

## 3. Quotations

All 59 claim texts were compared with the paper's text by a script (whitespace, ligatures, hyphenation, superscripts and page-number lines normalised; segments separated by an ellipsis tested separately). Before the check, 29 texts did not match; these were repaired (see section 6) and the final run found 0 mismatches. The Phase 4 supporting quotations (C-001 to C-025, except C-010 which has none) were compared the same way with the source texts that were opened (the downloaded full texts and the abstract text of the index records): 24 of 24 matched. Locations were read against the PDF text and page images; the page numbers in the registry follow the arXiv PDF.

## 4. Consistency

A script compared the verdict, severity and confidence of every claim among its scrutiny block, the synthesis verdict table and `claims.json`: 59 claims, 0 differences. Headline claims judged Partially Supported carry Major and the one judged Unsupported carries Critical, as the rubric requires. Each Contradicted claim (A-03, C-03, D-04, E-13) has a basis in the paper (locations stated); the Critical claim (G-03) has a basis in the paper and in C-001 (confirmed, full text). Number of claims: 59; Supported 23, Partially Supported 21, Unsupported 11, Contradicted 4.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| G-03 | The abstract and discussion hedge ("suggesting", "likely"); the paper says the calculations do not follow the Fermi-surface evolution; the claim is a synthesis of several lines of evidence. | yes, in G-01, G-02 and G-03: the conclusion sentence says "show" and "governed by", which the hedged text does not support | none; severity stays Critical for the conclusion sentence |
| G-01 | The abstract says "suggesting", and the 4 T scale does sit near the suppression of AFM order and approach to polarization. | yes, in G-01 | verdict lowered from Unsupported (Critical) to Partially Supported (Major) after re-reading the hedge |
| G-02 | "likely" marks it as a proposal. | yes, in G-02 | none |
| C-03 | A three-band fit to sigma_xy alone is a normal procedure and the parameters are only "apparent". | yes, in C-03 and Topic 4: the same parameters were tested against rho_xx(0), MR and rho_xy and fail by a large factor | none |
| C-02 | The Hall nonlinearity is obvious and the conclusion is that carriers of both signs matter. | yes, kept as Partially Supported (limited form stands) | none |
| C-04 | The temperature evolution of sigma_xy is a supporting remark. | yes, in C-04 | none |
| D-04 | "Both change sign" may refer to the fitted sign at a different field window or to a phase change. | yes: Fig. S4(c) shows C2 negative from 2 to 9 T; phases are not reported | none |
| B-10 | The upturn above 4 T follows other intermetallics [43, 44]. | yes: abstracts of [43], [44] do not report this | none |
| D-07 | "Intimate connection" is hedged by "point to". | yes, in D-07 (same scale at 4 K above T_N) | none |
| E-04 | Optical and dc conductivities rarely agree better than 20% and the trend is reproduced. | yes: the paper says so itself (E-05); the verdict is Partially Supported, not lower | none |
| E-09 | The window starts at 130 cm^-1 because of the instrument. | yes, in E-09 | none |
| F-01 | The main text and discussion state the dependence on the functional. | yes, in F-01 (the abstract states one outcome) | none |
| F-07, F-09 | "Can account for" is a possibility. | yes, in F-07 and F-09: no observable is computed | none |
| F-07 vs measured state | The FM calculation tests whether polarization changes the bands. | yes, in F-07 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Claim texts for A-04, B-02, B-09, E-01, E-05, E-12, F-01 to F-09 and G-01 to G-06 were not verbatim (they had been written from notes, not from the paper) | rewritten from the PDF text; script check now passes for all 59 | 02, 03, claims.json | listed | G-01 (see 2) |
| 2 | G-01 was first judged on the wording in the discussion; the abstract wording is hedged ("suggesting") and the 4 T scale does sit near the AFM suppression | verdict set to Partially Supported (Major), mechanism sentence kept in G-02 as Unsupported | 03_scrutiny/group_G, claims.json, 06 | G-01, G-02, G-03 | yes: G-01 Unsupported/Critical to Partially Supported/Major |
| 3 | F-03 pointed to Fig. 6(b) for the GGA results; they are in Fig. S7(a), (b). F-05 called the 1% lattice reduction "pressure" without saying so. F-08 pointed to Fig. S7 for the DOS; it is Fig. 8 (FM phase). F-01 said the abstract "suggests" where it says "revealed" | locations and wording corrected | 02, 03 | F-01, F-03, F-05, F-08 | no |
| 4 | F-09 was written for a three-way "framework" that the paper does not state; the sentence is about transport anisotropy and field-dependent evolution | claim text and scrutiny rewritten | 02, 03, claims.json | F-09 | no (Unsupported/Major) |
| 5 | Checklist numbers P-26 and P-27 were used for the wrong items in the F and G groups, and P-22 in B-07 | renumbered (P-27 for band-order checks, P-26 for HLN) | 02, 03 | B-07, F-01 to F-09, G-01 to G-06 | no |
| 6 | E-04 gave a 27% optical variation; the plotted values give 26% | corrected to 26% | 03, 06 | E-04 | no |
| 7 | C-002's reference text spelled the first author without the umlaut | corrected | citations.json, 04_references | none | no |
| 8 | E-10 did not say that the paper itself states the "close to charge neutrality" condition | wording added | 03 | E-10 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. The only source not opened beyond its record (C-010) is cited only as context.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 ([64], Nature Physics 12, 1119), cited by the paper among references for field-induced changes of the electronic structure; the review makes no statement that rests on it. Sources read at abstract level only are recorded as confirmed for what their abstracts say; where the abstract did not settle what the paper cites a source for, the Phase 4 file says so and no negative verdict depends on it.
