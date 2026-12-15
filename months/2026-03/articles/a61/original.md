# Don't trust AI agents

When you're building with AI agents, they should be treated as untrusted and potentially malicious. Whether it's prompt injection, a model trying to escape its sandbox, or something nobody's thought of yet, you shouldn't be trusting the agent. The right approach isn't better permission checks or smarter allowlists. It's architecture that assumes agents will misbehave and contains the damage when they do.

That's the principle I built NanoClaw on.

Don't trust the process

OpenClaw runs on the host machine by default. It has an opt-in sandbox mode, but most users never turn it on. Without it, security relies on application-level checks: allowlists, confirmation prompts, "safe" commands. These come from a place of implicit trust that the agent isn't going to do something wrong. Once you accept that an agent is potentially malicious, it's obvious application-level blocks aren't enough.

In NanoClaw, container isolation is core. Each agent runs in its own container, created fresh per invocation and destroyed afterward. The boundary is enforced by the OS, not by the application.

Don't trust other agents

Even with OpenClaw's sandbox enabled, all agents share the same container. Your personal assistant and your work agent sit in the same environment, and information can leak between agents that should be accessing different data.

In NanoClaw, each agent gets its own container, filesystem, and session history. Your personal assistant can't see your work agent's data because they run in completely separate sandboxes.

Don't trust what you can't read

OpenClaw has nearly half a million lines of code and 70+ dependencies. Nobody has reviewed it all. It was written in weeks with no proper review process. Complexity is where vulnerabilities hide.

NanoClaw is ~3,000 lines. A developer can review the entire codebase in an afternoon. New functionality comes through skills. You review exactly what code gets added, and you only add what you need. Every installation is a few thousand lines tailored to the owner's requirements.

![Image](images/a61-001.jpg)

### Book editor: original-image transcription

The image is a treemap labeled OpenClaw, 839,234 lines, and NanoClaw, 3,968 lines. The large red OpenClaw area is subdivided by component. The small teal NanoClaw area at bottom right is labeled “areas to scale”. No dependency count is printed.

| Visible label | Lines |
|---|---:|
| agents | 127,496 |
| extensions | 102,462 |
| auto-reply | 51,952 |
| config | 35,001 |
| ui | 36,452 |
| cli | 36,096 |
| discord | 31,445 |
| telegram | 26,046 |
| gateway | 64,365 |
| infra | 55,318 |
| commands | 54,134 |
| browser | 19,627 |
| channels | 17,943 |
| memory | 16,984 |
| plugins | 11,970 |
| line | 7,932 |
| tui | 7,527 |
| security | 11,323 |
| scripts | 6,866 |
| hooks | 6,622 |
| slack | 15,565 |
| vendor | 14,419 |
| media-a[clipped] | 6,336 |
| daemon | 6,001 |
| cron | 15,053 |
| web | 12,809 |
| signal | 5,057 |
| imessage | 3,154 |
| media | 3,775 |
| process | 3,130 |

`shared`, `plugin-sdk` and `utils` have visible labels but no visible count. Other tiny rectangles are unlabeled. `media-a` is intrinsically clipped; its remainder is not reconstructed. This is an editorial image transcription, not author prose.

### End of image transcription


With a 400K-line monolith, even if you only use two integrations, the rest is still loaded, still part of your attack surface. With skills, the boundary is obvious.

Design for distrust

If a misbehaving agent can cause a security issue, the security model is broken. Security has to be enforced outside the agentic surface. Containers and filesystem isolation exist so that even when an agent does something unexpected, the blast radius is contained.

None of this eliminates risk. But the right response is to make trust as narrow and as verifiable as possible. Don't trust the agent. Build walls around it.
