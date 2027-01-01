# Giant Context Developers

Keeps the guides in a Giant Context developer portal in step with its API reference and SDK.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-developer-docs](skills/giantcontext-developer-docs/SKILL.md) | Keeps the hand-written guides in a Giant Context developer portal in step with the synced API reference and SDK, writes new guides and quickstarts, and organizes the guides' categories. | “Which guides mention methods we removed?” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-developers@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
