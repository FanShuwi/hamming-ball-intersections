# Extremal intersections of separated Hamming balls

Take $m$ binary centers separated pairwise by at least $\lceil\beta n\rceil$ and draw balls of radius $\lfloor\alpha n\rfloor$ around them. For fixed $m$ in the strict interior specified in Theorem 1, the maximal common volume has order

$$\Theta_{m,\alpha,\beta}\big(n^{-m/2}\exp(nF_m(\alpha,\beta))\big).$$

The short paper gives the exponent and a stability statement. At the four-center boundary $(n,k,r)=(10t,6t,4t)$, the maximum is exactly $\binom{2t}{t}^3$. The longer paper treats further boundary and nonbinary regimes.

[Short paper](binary-hamming-intersections.pdf) · [Full paper](hamming-intersections-full.pdf) · [TeX sources, figure, and finite checks](proofs-and-code.zip)

**Prior work.** Vu, Wang and Vu obtained the exponential rate for **three** binary centers at linearly scaling distance and radius. Junnila et al. gave exact intersection formulas for prescribed center configurations and studied extremizers for three centers. We found no matching general fixed-$m$ prefactor, stability theorem or four-center critical classification in those results. [Three-center asymptotic rate](https://arxiv.org/abs/2605.23638) · [Exact intersections for prescribed centers](https://arxiv.org/abs/2606.09158)

Run `python3 check_four.py` and `python3 check_qary.py` for finite profile and occupancy checks. The source archive retains the directory layout used for rebuilding both PDFs.

These are research notes developed with OpenAI ChatGPT/Codex. The mathematical arguments and finite computations are provided for independent review.
