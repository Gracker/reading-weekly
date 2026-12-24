# The Unbalanced Group Theorem

The classification of finite simple groups (CFSG) has been called the biggest theorem in mathematics. It is big, not necessarily in terms of its importance, but in the sense that its proof developed over the course of decades and thousands of pages of journal articles.

Two days ago [Axiom](https://cfsg.axiommath.ai/) announced it had formalized the proof of CFSG in 43.1 million lines of Lean. If you click on the link for the accompanying paper, you’ll find that the title of the paper is **The Unbalanced Group Theorem**, not The Classification of Finite Simple Groups. Why is that?

The unbalanced group theorem (UGT) is a key component of the CFSG. In the course of their effort to formalize CFSG Axiom found counterexamples to an assertion that the 1986 proof of UGT depends on. The UGT, and the CFSG that depends on it, is correct, but the proof was flawed. Axiom formalized the entire CFSG but focused their paper on their new proof of the UGT.

\*\*\*

What exactly does the UGT say? For that matter, what is a finite simple group?

A short post like this can only go into so much detail, but I’ll see what I can do.

A group represents some kind of symmetry. Groups can be built out of simple groups sorta like the way integers can be built out of primes. See more on the comparison between simple groups and prime numbers [here](https://www.johndcook.com/blog/2023/09/26/prime-numbers-simple-groups/).

The CFSG says that every finite simple group is cyclic, alternating, of Lie type, or sporadic. The UGT is a technical result used in proving that nothing is missing from this list of possibilities.

What does it mean for a group to be “unbalanced”? This depends on a few preliminary definitions.

-   Define _O_(_G_) to be the largest normal subgroup of _G_ with an odd number of elements.
-   An element _t_ in _G_ is called an involution if it has order 2: _t_ is not the identity but _t_² is.
-   The centralizer of an element _t_ of a group _G_, written _C__G_(_t_), is the set of elements of G that commute with _t_.

A group _G_ is **unbalanced** if _O_(_C__G_(_t_)) is a not a subgroup of _O_(_G_) for some involution _t_.

The UGT is a classification theorem for unbalanced groups.

## Related posts

-   [How big is the monster?](https://www.johndcook.com/blog/2020/08/27/how-big-is-the-monster/)
-   [Orders of finite simple groups](https://www.johndcook.com/blog/2018/09/02/orders-of-finite-simple-groups/)
-   [Overlaps in the CFSG](https://www.johndcook.com/blog/2018/09/09/duplication-in-cfsg/)
