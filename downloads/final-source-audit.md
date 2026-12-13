# FM9578A final: one-sided formula sheet

## Scope and sources

One US Letter page (8.5 × 11 inches), single-sided, using the established personal handwriting font in medium graphite gray (#505050), including mathematical symbols. The prior two-page course sheets are preserved separately. This edition summarizes the new final-exam material, not Lectures 1–9. Print the PDF at 100% on Letter paper, single-sided.

Only the supplied course documents were used for mathematical content; no online formula sources were consulted:

| Supplied document | Physical pages |
|---|---:|
| Lecture 10 FM9578A.pdf | 37 |
| Lecture 11 - 12 FM9578A.pdf | 40 |
| Lectures 13-14 FM9578A.pdf | 45 |
| Lecture 15 FM9578A.pdf | 40 |
| Lecture 16 FM9578A.pdf | 40 |
| FM9578A_Mock_Final_Questions_and_Solutions1.pdf | 21 |

Total: 202 lecture pages plus the mock. Repeated slide builds are grouped. This is a compact formula and method reference, not a reproduction of all slide text, numerical examples, proofs, or full mock solutions. All ten mock questions and all 34 lettered subparts have a method reference below. The uploaded originals are not republished.

## Formula provenance by printed section

Page numbers are physical PDF pages, starting at 1.

| Sheet section | Source pages | Material retained |
|---|---|---|
| 1 Symbols | L10 pp4–10; L13–14 pp2,35; L15 pp11–17; L16 pp22,32 | State/time derivatives; drift, volatility, value, normal CDF/density, vega and index-unit meanings |
| 2 Brownian squares | L11–12 pp3–11; L10 p8 | Convergence in probability, Chebyshev, normal moments, squared-increment proof, multiplication rules, finite versus limiting squares |
| 3 Itô | L10 pp4–12,16–26; L11–12 pp12–24 | General transformation, conditional drift/variance, curvature, square/square-root/exponential transformations, path integral; Q2 substitution cue |
| 4 Fractional Brownian motion | L11–12 pp35–40 | Hurst parameter, increment variance/covariance, level covariance/correlation, dependence, Cholesky identity |
| 5 Normal/lognormal | L10 pp27–36; L11–12 pp30–33 | Normal MGF and density; lognormal density, moments, CDF, quantiles, mean/median/mode and MGF caveat |
| 6 GBM | L13–14 pp2–13; L10 pp22–26 | Log transformation, exact solution, distribution, price moments, total and annualized log returns, missing-correction interpretation |
| 7 PDE | L13–14 pp14–24 | Assumptions, shared shock, hedged portfolio, cancellation of physical drift, financing, PDE and terminal conditions |
| 8 Valuation | L13–14 pp31–40,44; L15 pp15–22 | Risk-neutral expectation, BSM d-values and prices, parity, normal identities, exercise probability; Q9 scaling follows directly from displayed BSM formulas |
| 9 Greeks | L15 pp11–22,29–34; L16 pp4–5,12 | Definitions, call/put delta/gamma/theta/vega/rho, units, derivative identities, Greek form of PDE |
| 10 Maximum vega | L16 pp7–10 | Differentiate, solve stationarity, sign change, moneyness of maximizer |
| 11 P&L | L15 pp35–40; L16 pp13–15,18 | Taylor approximation, stock-only sketch instructions, unit conversion, scenario analysis, local hedge limitations |
| 12 Dividends and exercise | L16 pp16,23,25; L13–14 pp41,43 | Yield-adjusted prices/parity/Greeks; European/American distinction; zero-volatility limit |
| 13 Neutral hedges | L15 pp21–27,39; L16 pp11,19–20,33–40 | Signed portfolio aggregation, delta/gamma/vega neutrality equations, stock hedge, residual exposure, independent sensitivities |
| 14 Rebalancing | L13–14 pp15–21; L15 pp21–27; mock Q10 | Slide delta hedge with the mock's cash-account bookkeeping stated as steps, including premium, borrowing, accrual and self-financing |
| 15 Insurance | L16 pp17,21–32; L13–14 p40; mock Q8 | Floor, units, put cost, parity replication, premium-inclusive versus existing-wealth allocation, futures delta/multiplier, jump limitations |
| 16 Other claims | L10 pp13–15; L13–14 pp24–30 | Forward price versus contract value, forward dynamics, perpetual first-hitting claim and boundaries |

### Notation fidelity

- `z` is retained for the L10–12 Wiener process; `W` for L13–14. The mock also uses `W`.
- The slide's `N`/`n` and the mock's `Φ`/`φ` are explicitly identified as normal CDF/density.
- Call/put formulas use `S, τ=T−t` as in L15. Time-zero distribution formulas retain `S₀,T` as in L13–14.
- Vega uses the slide's calligraphic V, distinguished from derivative value V.
- `Q` denotes the pricing measure in valuation, but a fixed cash payment in the perpetual-claim example; the distinction is labeled.
- `H` is the Hurst exponent in fractional Brownian motion, the hit level in the perpetual claim, and a futures-unit holding in the insurance example. Each local use is labeled.
- The mock's OU parameters are shown only as inputs to the slide's general Itô formula. The constant `a` in its transformation is distinguished from the slide drift function `a(x,t)`.

## Mock coverage: all 34 subparts

| Question | Parts | Where / how to use |
|---|---|---|
| Q1 quadratic variation | a,b,c | §2: second/fourth moments and independent-increment variance; Chebyshev bound; finite random square versus limiting sum. §3: second-order Taylor correction. |
| Q2 transformed OU / exponential | a,b,c | §3: compute three derivatives and substitute OU drift/diffusion; plug the initial state and square diffusion for variance rate; exponential drift cancellation. |
| Q3 GBM distribution | a,b,c,d | §6: log Itô and integration, price moments; §5: MGF derivation, lower-tail probability, central interval; §6: annualized return mean/variance. |
| Q4 BSM PDE / squared payoff | a,b,c | §7: short derivative plus stock hedge, cancellation and no-arbitrage financing; differentiate given candidate, verify PDE and terminal payoff separately, then substitute numbers. |
| Q5 option prices / probabilities | a,b,c | §8: d-values, call and parity put; pricing probability versus actual-drift lognormal tail; risk-neutral squared-payoff expectation using §5, followed by discounting. |
| Q6 Greeks / maximum / P&L | a,b,c | §9: delta, gamma, vega; §10: derivative, stationary stock level and maximum proof; §11: signed multi-risk Taylor approximation with §9 units. |
| Q7 multi-instrument hedge | a,b,c,d | §13: signed aggregation, gamma hedge then stock and residual vega; two option equations then stock; §11: original line-plus-parabola, delta-only parabola and second-order flat hedge, with local-risk caveat. |
| Q8 portfolio insurance | a,b,c,d | §15: units, strike, premium using §8; parity call/bond; premium-inclusive wealth less delta stock holding; jump/liquidity explanation. |
| Q9 homogeneity | a,b,c | §8: calculate first call; §9: scale S and K together, unchanged delta and inversely scaled gamma, scaled dollar exposure. |
| Q10 financed rebalancing | a,b,c,d | §14: shares and initial cash; accrue cash and mark total position; trade change in shares, update cash and verify unchanged value; explain gamma/time/financing effects. |

## Two source issues handled explicitly

1. **L11–12 p11 variance typo.** The displayed sum after `Var(Qn)=2` is missing the square on `Δt_k`. The preceding fourth moment and the same slide's bound imply `2 Σ(Δt_k)²`. The sheet marks this correction. For equal intervals, substituting `Δt_k=T/n` gives `2T²/n`, as in mock Q1. This is not an online replacement formula.
2. **Insurance cash convention.** L16 p29 allocates the original 360 million between stock and cash. Mock Q8 explicitly adds the put premium to initial wealth. The sheet distinguishes reallocation from a fully funded replica and tells the reader which convention the mock requires. It does not silently equate them.

## Compression choices

The sheet retains the formulas, conditions, variable meanings and decision steps. Numerical slide examples, repeated learning-objective builds, full mock numerical answers, extended prose proofs and decorative figures are not copied. P&L sketch instructions remain. There is no programming pseudocode. The final sheet uses the full single side rather than the old edition's two sides and blank half-page.


## Second audit and print proof

Rechecked all 202 lecture pages and all 34 mock subparts. [The page-by-page map](final-page-audit.json) records each slide title, source-file hash and destination section, including title-only and condensed example/proof pages. No external mathematical sources were used.

Added or made explicit: normal standardization; MGF derivatives; the substituted Chebyshev bound; normal, OU, matrix and hedge-symbol meanings; the truncated stock expectation behind the BSM call derivation; the naked/covered call payoff; the high-stock-price limit; and the maturity/volatility caveat for vega. The Q9 scaling cue is now next to the Greek formulas in section 9. These changes retain the earlier core formulas; repeated wording was tightened, and body size remains 9.1 CSS px (about 6.8 pt).

The PDF is checked as one 612 × 792 point Letter page, with no horizontal formula overflow, missing math renderings or clipped column ends. A rendered print proof is inspected at full-page and enlarged scales. This is a dense, small-print sheet: digital proofing cannot guarantee the output of a particular printer or individual visual comfort. Print at actual size / 100%; avoid shrink-to-fit.

Final-only handwriting changes: slightly stronger letter slants and prose-word baseline variation; steady digits, subscripts and fraction bars; occasional small first-line indents and paragraph offsets; translucent marker strokes with uneven ends, height and overlaps. These are deterministic so the website and PDF match. They do not alter notation or mathematical layout.


Handwriting refinement: paragraph-consistent slant and smooth word baselines replace independent letter jitter. Digits and superscripts keep a stable baseline, angle and width. Graphite is slightly stronger (#505050) for small-print contrast; content and font size are unchanged.


Final font refinement: corrected the width proportions of 37 sampled Latin letters toward the original handwriting, within legibility bounds. Added four genuine alternate n/e/a/r forms from the word Nonlinear in the second sample. Alternates are used only in prose. Unicode mappings and all advance widths remain unchanged; no formula or text content changed. The original handwriting fonts and earlier editions remain intact.
