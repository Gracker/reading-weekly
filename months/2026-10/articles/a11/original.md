![Free bold abstract painting background](images/cover.webp)

# The Brain Sandwich

I was on a 1:1 with Emily, one of our strongest engineers, and we were mostly venting about some of the negatives about AI these days: the crazy amount of code reviews, how the job is changing, and the last one (which is the most relevant for this post), how engineers are sometimes [completely removing their brains from the equation](https://terriblesoftware.org/2026/05/27/using-my-fucking-brain/) and just delegating their entire work to AI.

(Btw, I heard that the cool kids are calling this a [Meat Proxy](https://simonwillison.net/2026/Aug/3/dont-be-a-meat-proxy/).)

But anyway, the reason I decided to post about this is that Emily has a very simple framework that she uses for working with AI, which she calls the “Brain Sandwich”, that solves this. It’s _both_ about taking full advantage of AI without letting your engineering skills atrophy.

The idea is very simple, and can be summarized by: whenever you work on something, you should use:

1.  Your brain, _and then_
2.  AI, _and then_
3.  Your brain

Explaining a bit more…

Before you tell the agent to start building anything, you go there and read and understand it _first_.

You don’t need a complete implementation plan, but you need a rough idea of where you’re going. Otherwise, AI can bias you in the wrong direction. Or even worse, it can nudge you into building something that wasn’t even a problem you needed to solve in the first place!

Now that you have all this context, _that’s_ the time to bring AI. By all means, do it. Fully delegate this part with no shame! And when the agent brings you the solution, you will know if it’s right, or if it’s too much, or if it’s completely solving the wrong problem, etc.

Then, at the end, your brain comes back. Because before sending your stuff to other people for review, you need to make the work _reviewable_. Read the diff, check if the complexity is worth it in this case, improve the freaking PR description, etc. The rule of thumb is: if you can’t explain what’s changing and why, it’s not ready for someone else to take a look.
