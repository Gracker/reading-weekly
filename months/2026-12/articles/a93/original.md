# Why Nvidia will slowly die out (and what will replace it):

Con（@__Con_）· 2026-12-21 · [X Article](https://x.com/i/article/2134167459867324417)

![Cover](images/cover.jpg)

I think one of the biggest threats to Nvidia's long term dominance is AI itself.

As AI becomes increasingly capable of writing its own compilers, designing its own semiconductors, and optimizing the hardware it operates on, the economics of computational infrastructure could fundamentally change.

And I think we're already beginning to see the early stages of this transition.

Let me explain.

---------------------------------------------------------------------------------

## Why Nvidia became so dominant in the first place

To understand why I think Nvidia will gradually lose market share, we first need to understand why it accumulated so much of it.

When the AI revolution began, nobody knew exactly what the future of AI would look like.

Nobody knew which model architectures would become dominant, how large these models would become, or what types of computational workloads would emerge.

Under these circumstances, flexibility was incredibly valuable.

Nvidia's GPUs provided researchers and companies with programmable computational resources that could be applied to a wide variety of problems (so everyone used them).

Researchers could experiment with different model architectures, train increasingly large neural networks, and deploy them without having to design an entirely new semiconductor every time an advancement was made.

And then there's CUDA.

Nvidia spent years developing an entire software ecosystem around its hardware, including compilers, libraries, development tools, and optimization frameworks.

Even if another company developed a technically superior semiconductor, developers would still need to figure out how to efficiently run their software on it (this was their "moat").

This created an enormous competitive advantage.

Nvidia became the default option for an entire industry because it offered both the hardware and the software necessary to actually utilize that hardware.

But what happens when AI becomes capable of developing much of that software itself?

---------------------------------------------------------------------------------

## The transition from training to inference

There are 2 fundamental components to AI computation:

1. Training

2. Inference

Training is the process through which a model develops its capabilities by adjusting its parameters.

Inference is the process through which we utilize those capabilities to generate an output.

When you ask ChatGPT a question, generate an image, or have an AI agent complete a task, you're utilizing inference.

As AI becomes increasingly integrated into our everyday lives, I expect inference to become an increasingly important component of total computational demand (hint: ChatGPT Astra 6.3).

Think about it.

Every employee utilizing AI within their company.

Every autonomous vehicle processing its surroundings.

Every robot interacting with the physical world.

Every AI agent performing thousands of tasks throughout the day.

All of these applications require inference.

And once companies have a relatively good understanding of the computational requirements of a particular workload, they can begin designing semiconductors specifically around those requirements.

This is where custom silicon becomes particularly interesting.

---------------------------------------------------------------------------------

## The rise of custom inference silicon

Imagine you're designing a semiconductor that needs to perform thousands of different types of computational operations.

You need to accommodate a wide variety of workloads, architectures, numerical formats, and software requirements.

Now imagine you're designing a semiconductor primarily to perform inference for a particular family of AI models.

You already have a much better understanding of:

• The mathematical operations the model performs.

• How much memory it requires.

• How frequently data needs to move between different components.

• The numerical precision necessary to maintain adequate performance.

• Which operations are creating computational bottlenecks.

You can begin optimizing the entire semiconductor around those requirements.

This is essentially the opportunity behind ASICs (Application Specific Integrated Circuits).

By specializing hardware around particular workloads, companies can potentially achieve better performance, lower power consumption, and lower costs per token generated (which will be bad for some AI enablers too, which I will explain in another article).

The economics become particularly interesting when you consider the scale at which AI will eventually operate.

Imagine a company spends $100M developing a custom AI accelerator.

If that accelerator allows the company to reduce its annual computational expenditure by $500M, the economics of developing custom silicon become incredibly attractive.

Of course, developing and manufacturing these semiconductors involves significant engineering costs, and the eventual savings depend on utilization, performance, and the longevity of the architecture.

But as inference demand increases, companies have more opportunities to spread those development costs across billions of computational tasks.

And AI itself could substantially reduce the cost of developing these semiconductors.

---------------------------------------------------------------------------------

## Why compilers are so important

I think people underestimate how much semiconductor performance depends on software.

A compiler essentially translates higher level software instructions into operations that the underlying hardware can execute.

When developing custom AI hardware, you need software capable of understanding how to efficiently distribute mathematical operations, utilize memory, and maximize the computational resources available.

Imagine developing a semiconductor with incredible theoretical performance, but your compiler can only efficiently utilize 30% of its computational capacity (it would make no sense to do this).

You're leaving an enormous amount of potential performance unused.

Historically, improving these systems has required teams of highly specialized engineers.

This is one of the reasons CUDA has been such a powerful competitive advantage for Nvidia.

Alternative semiconductor companies could develop impressive hardware, but building the software ecosystem necessary to make that hardware accessible and efficient was an entirely different challenge.

Now consider what happens as AI becomes increasingly capable of writing, testing, debugging, and optimizing code (and even itself).

Imagine an AI system capable of taking a particular model architecture, analyzing the hardware available to it, and automatically generating increasingly efficient ways of running that model.

1. The compiler could be optimized specifically for the underlying semiconductor.

2. The semiconductor could be optimized specifically for the model.

3. And the model itself could be optimized to utilize the semiconductor more efficiently.

All 3 components could evolve together.

Developers would still need to ensure their software is reliable, secure, and compatible with existing systems.

However, the amount of human engineering required to develop alternative computational ecosystems could decrease substantially.

And as that happens, I expect the competitive advantage associated with Nvidia's software ecosystem to gradually become less significant.

---------------------------------------------------------------------------------

## The AI <--> semiconductor design feedback loop

This is where things get REALLY interesting.

What happens when AI becomes sufficiently capable of designing the very semiconductors it operates on?

Imagine giving an AI system the ability to:

1. Analyze the computational requirements of an AI model.

2. Generate possible semiconductor architectures.

3. Simulate their performance, power consumption, and physical constraints.

4. Develop compilers specifically optimized for those architectures.

5. Evaluate the performance of the combined hardware and software.

6. Use those results to improve the next iteration.

And then repeat that process thousands of times.

Through RL (reinforcement learning), the system could gradually discover increasingly efficient combinations of hardware architecture and software implementation.

For those unfamiliar with reinforcement learning, it essentially involves an AI system learning through repeated experimentation and feedback based on how well it accomplishes a particular objective.

In this context, those objectives could include:

• Maximizing computational performance.

• Minimizing power consumption.

• Reducing semiconductor manufacturing costs.

• Improving memory utilization.

• Minimizing latency.

• Maximizing the number of tokens generated per dollar.

Instead of engineers manually exploring a limited number of potential architectures, AI could help them explore a considerably larger number of design configurations.

Physical manufacturing, verification, and testing would still introduce constraints that software alone cannot eliminate.

But the potential acceleration in semiconductor design is enormous.

Now extrapolate that concept across the entire semiconductor industry.

Better AI -> better semiconductor designs -> better computational efficiency -> better AI -> even better semiconductor designs.

The very technology that Nvidia helped enable could become one of the greatest catalysts behind the proliferation of competing semiconductor architectures.

So it's just trying to bank as much money now as possible, because it knows later on, it will fall.

This is why $NVDA looks so "cheap" on paper...

---------------------------------------------------------------------------------

## The falling barriers to entry

Historically, developing a competitive semiconductor company has required several things:

1. Significant amounts of capital.

2. Highly specialized engineering talent.

3. Access to semiconductor manufacturing.

4. Intellectual property.

5. The ability to develop an entire software ecosystem.

AI now has the potential to substantially reduce the first, second, and fifth barriers, particularly the engineering expenditure associated with designing and optimizing hardware and software.

And this is why I think smaller semiconductor companies could become increasingly competitive.

Imagine a team of 50 engineers becoming capable of accomplishing what previously required hundreds of engineers (and it's hard for $NVDA to lay off so many people when not needed).

Then imagine those engineers having access to AI systems that continuously improve their compiler designs, simulate alternative semiconductor architectures, and automate portions of the verification process.

The economics of developing a custom semiconductor begin to change.

A particular computational workload that historically wouldn't have justified the development of specialized hardware could suddenly become economically attractive.

This could lead to hundreds of increasingly specialized semiconductor architectures being developed over time.

Some optimized for particular industries.

Some optimized for particular families of AI models.

Some optimized for particular computational environments.

And some optimized for specific types of inference.

Nvidia would increasingly need to compete against an entire ecosystem of specialized semiconductor companies, each focused on maximizing efficiency within its respective niche.

---------------------------------------------------------------------------------

## Nvidia's customers are becoming its competitors

One of the more interesting aspects of Nvidia's business is that some of its largest customers are simultaneously developing alternatives to its products.

$GOOGL has its TPUs.

$AMZN has Trainium and its associated custom inference silicon.

$META has its MTIA accelerators.

And OpenAI announced a collaboration with $AVGO targeting the deployment of 10GW of custom AI accelerators.

Meta is particularly interesting here.

The company announced in March 2026 that it was developing 4 new generations of MTIA silicon over a 2 year period.

And much of that development is focused on inference.

Meta understands its own computational requirements better than any external semiconductor supplier.

If it can develop hardware specifically around those requirements, it has the potential to reduce the cost of operating its AI systems while maintaining greater control over its technological infrastructure.

Now consider the economics of this.

In its latest quarterly report, Nvidia generated $115.8B in revenue with a GAAP gross margin of approximately 75%.

Its data center segment alone generated $107.6B in quarterly revenue.

These are incredible numbers.

But they also create an enormous economic incentive for Nvidia's customers to develop alternatives and retain more of that value internally. *and for $NVDA to sell all it can now (it is in a sticky situation as it needs to sell more to keep the AI bubble from popping, yet it is killing its business model by selling them in this manner).

Every improvement in computational efficiency has the potential to increase the profitability of the underlying AI application.

And when you're operating at the scale of Google, Amazon, Microsoft, or Meta, the potential financial benefits of improving that efficiency are enormous.

The larger Nvidia becomes, the greater the potential financial incentive for its largest customers to reduce their dependence on it.

---------------------------------------------------------------------------------

## What will replace Nvidia?

I don't think we'll necessarily see another company emerge and capture the same degree of dominance that Nvidia currently enjoys.

Instead, I expect the AI semiconductor industry to become increasingly fragmented across different types of computational workloads.

We'll have semiconductors optimized specifically for:

• Frontier model training.

• High volume inference.

• AI reasoning.

• Autonomous vehicles.

• Robotics, Space, Biotech, etc..

• Personal AI devices.

• Low latency applications.

• Computation under strict power constraints.

Different types of models and applications have different computational requirements.

For example, the computational requirements of an autonomous vehicle are considerably different from those of a large language model generating text within a data center.

An autonomous vehicle needs to process information with extremely low latency under strict power and physical constraints.

A data center operating a large language model might prioritize maximizing token throughput across thousands of simultaneous users.

And a humanoid robot might require a combination of visual processing, spatial reasoning, and continuous decision making within a relatively limited power budget.

Why would we expect all 3 of these applications to indefinitely utilize the same underlying semiconductor architecture?

As the economics of developing custom silicon improve, specializing hardware around these requirements becomes increasingly attractive.

And I think the semiconductor industry could gradually transition toward an environment where the model, compiler, and hardware are developed in conjunction with one another.

This creates a number of particularly interesting investment opportunities.

---------------------------------------------------------------------------------

## The potential beneficiaries of this transition

1) Custom silicon designers

$AVGO and $MRVL are two of the more obvious beneficiaries of this transition.

Broadcom reported $22.3B in quarterly AI semiconductor revenue on December 9th, representing 245% YoY growth.

Management also increased its FY2027 AI semiconductor revenue forecast from $115B to $125B.

Marvell, meanwhile, reported 75% YoY growth within its data center business on December 1st, supported by demand across custom silicon, optical connectivity, storage, and networking.

These companies provide hyperscalers with the engineering expertise and intellectual property necessary to develop their own semiconductor architectures.

As more companies begin designing custom AI accelerators, the demand for these capabilities could increase considerably.

2) Electronic design automation

Another area I find particularly interesting is EDA.

Companies like $SNPS and $CDNS develop the software engineers use to design, simulate, verify, and optimize semiconductors.

Both companies have already integrated AI into their semiconductor development platforms.

Synopsys, for example, utilizes reinforcement learning through DSO.ai to explore design configurations and optimize semiconductor power consumption, performance, and physical area.

If AI reduces the barriers to developing custom semiconductors, we could eventually see significantly more companies designing their own chips.

And every additional semiconductor design creates potential demand for the software, intellectual property, and verification tools required to manufacture it.

I think this is a particularly interesting second order effect of AI becoming better at designing semiconductors.

3) Semiconductor foundries

$TSM occupies a particularly interesting position.

Whether the dominant accelerator architecture comes from Nvidia, Google, Amazon, Broadcom, or a smaller semiconductor company, these chips still need to be physically manufactured.

An increasingly fragmented semiconductor industry could create a considerably broader customer base for advanced foundries.

The same applies to companies involved in advanced packaging, semiconductor testing, metrology, and other underlying manufacturing processes.

These companies can potentially benefit from the proliferation of AI silicon without depending exclusively on one particular accelerator architecture.

4) Memory and interconnects

Another interesting question is how memory architectures evolve alongside custom silicon.

Different computational workloads will require different amounts of memory capacity, bandwidth, and speed.

Some accelerators might benefit from greater quantities of HBM.

Others might prioritize SRAM integrated directly into the semiconductor.

And others might utilize LPDDR memory to operate within more restrictive power budgets.

I expect there to be increasing specialization across memory architectures as well.

And as companies begin combining different types of specialized accelerators within their computational infrastructure, efficiently transferring data between them becomes increasingly important.

This creates additional opportunities within photonics, advanced packaging, and semiconductor interconnects.

The underlying bottlenecks will evolve alongside the architectures utilizing them.

5) Edge inference

I also think a significant amount of inference will eventually migrate away from centralized data centers.

As AI models become more computationally efficient, running increasingly capable models directly on consumer devices, robots, vehicles, and specialized computers becomes more economically feasible.

This provides several potential advantages:

1. Lower latency.

2. Greater privacy.

3. Reduced dependence on internet connectivity.

4. Lower recurring cloud inference costs.

5. Greater control over personalized AI systems.

Companies like $QCOM, $ARM, and $AMBA become particularly interesting to research within this context.

And I expect entirely new companies to emerge around custom inference hardware optimized for particular end markets.

Imagine eventually having a personal AI system that continuously operates within your own device, understands your preferences, processes your personal information, and performs tasks autonomously without needing to send every computational request to a centralized data center.

Multiply that across billions of devices.

Large centralized data centers will continue serving many computationally intensive workloads, but the opportunity to distribute inference across billions of physical devices is something I think deserves considerably more attention.

---------------------------------------------------------------------------------

## Will Nvidia actually decline?

There is an important distinction between declining market share and declining revenue.

Imagine Nvidia controls 80% of a hypothetical $100B market.

That's $80B in revenue.

Now imagine that market expands to $300B, while Nvidia's market share declines to 40%.

Nvidia would still generate $120B in revenue.

Its market share would have been cut in half, yet its revenue would have increased by 50% (and the future outlook would be worse).

This is entirely possible within the AI industry.

Nvidia also continues to develop increasingly efficient inference systems, expand its networking business, and collaborate with hyperscalers on future semiconductor architectures.

Amazon, despite developing its own Trainium accelerators, announced plans to deploy another 2 million Nvidia GPUs throughout 2027 and 2028.

So I expect this transition to occur gradually. It's not like $NVDA is going to 0 tomorrow. But, it will slowly lose market share, and die out...

What I'm particularly interested in is how Nvidia's pricing power, margins, and competitive advantages evolve as its customers gain access to increasingly capable alternatives.

As more custom silicon enters the market, Nvidia could face competition across workloads that previously relied almost exclusively on its hardware.

And when a company is valued based on expectations of sustained market dominance, even a gradual deterioration in that dominance can have significant implications for its valuation.

---------------------------------------------------------------------------------

## My Final Thoughts

I think we're approaching a point where AI will begin fundamentally changing the economics of its own infrastructure.

The first phase of the AI revolution was largely about acquiring enough computational resources to develop increasingly intelligent models.

The next phase could increasingly revolve around optimizing how those computational resources are utilized.

And as AI becomes capable of improving algorithms, writing compilers, and contributing to semiconductor design, the barriers to creating specialized computational hardware could gradually decline.

This transition is incredibly exciting, think about the potential for thousands of previously uneconomical semiconductor designs becoming economically viable.

Entirely new companies could emerge within niches that don't currently exist.

And many of the companies supplying the underlying technologies required to develop and manufacture these semiconductors could become increasingly valuable.

*This does not mean I'm bearish on the short term, actually, I'm quite bullish. This just gives due to ideas of long term concerns (and we know the market is forward looking, so be careful).

For my X subs, I'll be going over my full outlook on this transition, the specific companies I believe are best positioned to benefit from custom silicon and edge inference, and some of the smaller companies that I think offer particularly interesting asymmetry.

I'm particularly interested in finding the companies that can benefit from the growth of AI regardless of which semiconductor architecture ultimately becomes dominant.

We'll have some great buying opportunities soon. You can join subs here to know what they are: https://x.com/__Con_/creator-subscriptions/subscribe 

And if you enjoyed reading this, make sure to follow me, I post daily trading/investing content.

Con, out...
