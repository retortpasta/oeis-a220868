# Perfect matchings for all 24 permutation seams of a four-cycle strip

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A220868](https://oeis.org/A220868) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　4頂点の閉路を連ねた帯の完全マッチングを数えた。両端のつなぎ方24通りのうち、最小漸化式が6次のものは18通り、7次は5通り、8次は1通り。

Start with $n$ copies of the cycle $1,2,3,4,1$. Connect each vertex to the same label in the next copy. Join vertex $i$ of the last copy to $\pi(i)$ of the first for a permutation $\pi$ of four labels. Use a simple graph, so loops are omitted and repeated edges are merged. This convention matters for $n=1,2$.

Let $a_\pi(n)$ count perfect matchings. We prove the empirical generating function in [OEIS A220868](https://oeis.org/A220868) and classify the reduced generating functions for all 24 choices of $\pi$. We use the transfer framework of Steve Butler and Steven Osborne, [Counting tilings by taking walks](https://combinatorialpress.com/article/jcmcc/Volume%20088/vol-088-paper%202.pdf), JCMCC 88 (2014), pp. 17–25, especially pp. 21–22.

## Result

Define five polynomials

$$
A=1-x,\quad B=1+x,\quad C=1-4x+x^2,\quad
D=1+2x-x^2,\quad E=1-2x-x^2.
$$

The table gives the reduced form of $\sum_{n\ge1}a_\pi(n)x^n$. A permutation is written in one-line notation, the list of images of $1,2,3,4$. Representatives are taken under conjugation by the eight symmetries of the four-cycle. Each numerator list begins at the coefficient of $x$ and has zero constant term.

| Representative | Class size | Denominator | Numerator coefficients |
|---|---:|---|---|
| 1234 | 1 | $ABCDE$ | 2, 1, 2, 74, −414, −68, 694, −146, −108, 27 |
| 1243 | 4 | $ABCE$ | 2, −1, 4, −43, −54, 95, 20, −11 |
| 1342 | 8 | $ABCE$ | 2, 1, −8, −33, −14, 45, 8, −5 |
| 1432 | 2 | $BCDE$ | 2, 8, −10, 26, −216, −244, 118, 42, −14 |
| 2143 | 2 | $ACDE$ | 2, 6, 0, −172, 234, −26, −36, 8 |
| 2341 | 2 | $CDE$ | 2, 6, 14, −148, 38, 22, −6 |
| 2413 | 4 | $ABCE$ | 3, −2, −17, −18, 29, 4, −3 |
| 3412 | 1 | $BCDE$ | 3, 15, −45, −61, −27, 33, 5, −3 |

In particular $\pi=(13)(24)$ is 3412. Its denominator has degree seven and the numerator in the last row gives the generating function proposed by Joerg Arndt in 2015. Across all seams the minimal eventual order is six for 18 permutations, seven for five permutations and eight for the identity.

## Proof by a finite polynomial calculation

Use a matrix $M$ indexed by the 16 subsets of four vertices. For disjoint $S,T$, let $M_{S,T}$ be the number of perfect matchings internal to one cycle on the vertices outside $S\cup T$. This count is two if all four remain, one if the remaining set is empty or consists of two adjacent vertices, and zero otherwise. Set the entry to zero if $S,T$ intersect.

For $n\ge3$ the matching edges entering and leaving a layer specify $S$ and $T$. The remaining choices within a layer are independent. Summing over the seam yields

$$
a_\pi(n)=\sum_{S}(M^n)_{S,\pi(S)}.
$$

In fact if $S$ denotes the last outgoing set the transfer runs from $\pi(S)$ to $S$, and the matrix is symmetric. At $n=1,2$ use direct counts from the simple graph.

Put $Q=ABCDE=\sum_{i=0}^8 q_i x^i$. Multiplication of the 16-by-16 matrices gives the Butler–Osborne annihilating identity

$$
\sum_{i=0}^8 q_i M^{8-i}=0.
$$

The verifier checks all 256 entries over the integers. Multiplying by $M^{n-8}$ and summing the indicated entries proves the $Q$ recurrence for every $n\ge11$, because then every index in the recurrence is at least three. Hence the product of the generating function by $Q$ has degree at most ten.

For each permutation, compute that degree-at-most-ten numerator by convolution with the first ten coefficients. Its two starting values come from removing a vertex and summing over the possible partners, with empty graph count one. The other eight values use the powers of $M$. Divide out each of the five factors of $Q$ exactly when the remainder is zero. The three quadratic factors have discriminants 12, 8 and 8, so they are irreducible over the rationals. All five factors are pairwise coprime. This proves the fractions in the table are reduced. A simultaneous relabelling of the layers by a symmetry of the four-cycle conjugates the seam and preserves matchings, which explains the grouping.

An eventual homogeneous constant-coefficient recurrence would multiply the generating function by its lag polynomial to give a polynomial. The reduced denominator must divide every such lag polynomial and itself supplies a recurrence. This proves minimality over the rationals.

## Verification and prior work

Run `python3 -I -B verify.py`. It reconstructs the transfer, checks the matrix identity, evaluates the reduced fractions for every permutation and checks their class sizes. It also verifies the transfer directly by counting simple-graph matchings for $3\le n\le7$.

[OEIS A220868](https://oeis.org/A220868), created 27 December 2012, labels the proposed generating function of 17 November 2015 as empirical. Butler and Osborne already established the twisted transfer rule and the four-cycle matrix polynomial. Their table on p. 22 also gives initial values for the twisted families for $n\ge3$. The calculation here gives the cancellations for each seam and the resulting minimal scalar orders. Searches on 10 December 2026 by identifier and twisted perfect-matching terms, including GitHub issues and Left to Solve pull requests, found no prior table of these reduced denominators. This cannot establish priority.
