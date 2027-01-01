# Giant Context Developers

Keeps the guides in a Giant Context developer portal in step with its API reference and SDK.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giant-context) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-developer-docs](skills/giant-context-developer-docs/SKILL.md) | Keeps the hand-written guides in a Giant Context developer portal in step with the synced API reference and SDK, writes new guides and quickstarts, and organizes the guides' categories. | “Which guides mention methods we removed?” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context@giantcontext
/plugin install giant-context-developers@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## Licence

[MIT](LICENSE)
