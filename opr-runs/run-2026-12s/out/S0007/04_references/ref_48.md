# Reference [48]: Wang et al., Science 299, 86 (2003)

**Why it is on the reading list.** High priority in Phase 1 | the cited basis, with [49], for the Bc2(0) = 50-150 T range that sets the allowed range of D (C-03) and thereby the fits behind C-04, C-05 and C-06.

## 1. Record

Record check: matches. Crossref (doi:10.1126/science.1078422) gives "Dependence of Upper Critical Field and Pairing Strength on Doping in Cuprates", Science 299(5603), 86-89, 3 Jan 2003, authors Wang, Ono, Onose, Gu, Ando, Tokura, Uchida, Ong. An arXiv version could not be found (title and author searches on the arXiv API returned nothing).
Notices on the source: none found in the Crossref record. Later literature disputes the Nernst-based Hc2 values (see below), but that is not a notice on the source.

## 2. Access

Level reached: abstract only for the source itself (the publisher abstract as given in the Crossref record, https://api.crossref.org/works/10.1126/science.1078422). The full text could not be opened: science.org returned a bot-check page (HTTP 403) and the author-site and PubMed routes were blocked by the proxy. The numerical Bc2 values below come from secondary sources that I did read in full text in this run, and are not verified against the original paper: Wang, Li and Ong, "The Nernst effect in high-Tc superconductors" (https://arxiv.org/pdf/cond-mat/0510470, the same group, which cites the 2003 paper as its ref. 21), and Li and She, "A quantitative description of Nernst effect in high-temperature superconductors" (https://arxiv.org/pdf/1701.01832, which quotes the 2003 paper's values as its ref. 5). Search-engine snippets of a lecture handout giving the same numbers were not opened and are not relied on.

## 3. What the source reports

From the abstract of [48]:
- System, material or population: bismuth-based cuprates, "single and bilayer" (Bi2201 and Bi2212), a doping series of crystals.
- Method: the Nernst effect, "measuring the voltage induced by vortex flow in a driving temperature gradient", in fields up to 45 T; Hc2 is read from the Nernst signal.
- Conditions or regime: not stated in the abstract.
- Main results: Hc2 "decreased steeply as doping increased", the pairing potential trends opposite to the superfluid density, and the pair coherence length tracks the photoemission gap.
- Limitations its authors state: not available at abstract level.

From secondary sources (not verified against [48] itself):
- Li and She (2017; C-018), p. 29 of the arXiv version, say that, in Bi2212, their own linear-extrapolation analysis gives Hc2 of 137 +- 23 T, 52 +- 2.1 T and 43 +- 3.3 T as doping increases, "close to the results of Wang et al. [5] who reported Hc2 being 144, 67 and 50 T, respectively, for three dopings" (their [5] is the 2003 Science paper). These are Hc2 values near Tc, which the Nernst data show to be nearly temperature independent. A lecture-slide snippet seen in a web search labels the three Bi2212 samples as underdoped (Tc = 50 K), optimal (Tc about 90 K) and overdoped (Tc about 65 K); that labelling was not read at its source.
- Wang, Li and Ong (2005; C-006), Sec. III (near its Eq. 11; Phase 7 corrected the location from Sec. VII): "in the cuprates, where kappa ~ 100 and Hc2 ~ 50-150 T, resolving the greatly suppressed M in high fields has been a formidable challenge". This is the only place I found the phrase "50-150 T"; it is a general statement for cuprates (the torque-magnetometry context), not a Bi2212 result. Its Sec. VII calls Hc2 "a rather poorly established quantity" in hole-doped cuprates, says that in most cuprates it exceeds the 45 T maximum field, and describes the method as an assumption: "we assume that linear extrapolation of the high-field Nernst signal to zero gives a reliable determination of the scale of Hc2". It also notes that flux-flow resistivity experiments have given "a very low estimate of Hc2".
- Li and She (2017) say "Hc2 is too high to measure in cuprates, and reported estimates show sharp contradictions", and that Chang et al. (a different group) define Hc2 differently and find a non-monotonic doping dependence in Eu-LSCO. Their own RE (linear extrapolation) and FT (full model) values differ in Bi2212 (for example 182 +- 17, 44.2 +- 9.9, 54.7 +- 16.8 T), so "the determination of Hc2 is error-sensitive in Bi-2212".

Supporting quotation (within the rubric's limit): "We found that Hc2 decreased steeply as doping increased, in both single and bilayer cuprates." (abstract of [48], via Crossref).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "Hc2(0) [Eq. (13)], which for high-Tc cuprates such as BSCCO is typically reported to lie in the range of 50 and 150 T [48, 49]" (p. 6) | That Bc2(0) for BSCCO lies between 50 and 150 T | C-03; underlies the D bounds used in C-04, C-05, C-06 |

## 5. Alignment

- Same system, material or population? Bi2212 is included, but as one of a doping series; the paper's Tc (66.5 K) is only roughly comparable with one of three crystals, and the paper does not say which doping it takes its range from or where its films sit.
- Same regime (temperature, scale, geometry, dose, population)? Mostly low-temperature, with Hc2 nearly temperature independent, in-plane Nernst signal in fields to 45 T; the paper fits at 68-80 K and under 1 T.
- Same quantity? Hc2 as defined by linear extrapolation of the Nernst signal to zero, which is a vortex-signal scale, not necessarily a mean-field Bc2(0) in Eq. (13). The source (abstract) calls it the upper critical field; its reliability is described in the same group's later review as an assumption, and the quantity is contested in later work.
- Experiment or theory, and does the paper treat it as the right one? Experiment. The paper uses it correctly as an experimental estimate, but without the caveats.
- Does the source report the opposite, or a null result? No. From the secondary sources, the spread of values (about 50 to about 144 T across doping) is consistent with "50 and 150 T" as the span across dopings, but it is a doping dependence, not an uncertainty on one sample.

## 6. Citation verdict

Could not access. Only the abstract of [48] was read; it settles that Hc2 was measured by the Nernst effect in Bi-based cuprates and decreases with doping, but it gives no values, no doping labels and no caveats. The secondary sources suggest that the paper's range matches the values reported in [48] for three Bi2212 dopings (about 50 to 144 T), which would mean Supports in part (the range is a doping span from one Nernst-based definition, not a general "typically reported" value for BSCCO, and the paper does not say which doping applies to its films). This cannot be confirmed without the original.

## 7. Consequence

None to the Phase 3 files from this source alone; verdict for C-03's citation is unverified at the level of the source. The numerical consequence is in the next lines.

Diffusion constant implied by Eq. (13), D = (pi/(2 gamma)) x kB Tc / (e Bc2(0)), gamma = 1.78, Tc = 66.5 K:
- kB Tc / e = (1.380649e-23 J/K x 66.5 K) / (1.602177e-19 C) = 5.730e-3 V; pi/(2 x 1.78) = 0.8825; product = 5.057e-3 V.
- Bc2 = 50 T: D = 5.057e-3 V / 50 T = 1.01e-4 m^2/s (V/T = m^2/s).
- Bc2 = 67 T: 7.5e-5 m^2/s; Bc2 = 100 T: 5.06e-5 m^2/s; Bc2 = 144 T: 3.5e-5 m^2/s; Bc2 = 150 T: 3.37e-5 m^2/s.
- Bc2 = 43 T (lowest secondary value): 1.18e-4 m^2/s.
- Bc2 = 60 T (about the highest field point of [49] at 0.2 Tc0, a lower bound for Hc2(0)): 8.4e-5 m^2/s.
- The paper's bounds correspond to Bc2 = 5.06e-3 V / 1e-4 m^2/s = 51 T (upper bound of D) and Bc2 = 5.06e-3 V / 1e-6 m^2/s = about 5.1e3 T (lower bound of D).

So the quoted 50-150 T implies D of about 3.4e-5 to 1.0e-4 m^2/s, a factor of 3. The allowed range of 1e-6 to 1e-4 m^2/s spans a factor of 100. The upper edge agrees with the 50 T end; the lower edge is about 34 times below what 150 T gives, and corresponds to a Bc2 of about 5000 T, far outside anything in [48] or [49]. The fit constraint is therefore wider than the cited values justify, by about a factor of 30 on the low side, so the cited field range does not itself explain the choice of 1e-6 as the lower limit. This is arithmetic on the paper's own Eq. (13); it does not say whether the fits would give different values of tau_phi or l_phi with a narrower range.

Citation id in the citations table: C-013
