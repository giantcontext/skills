# Giant Context Knowledge Base

Writes and organizes the help articles in a Giant Context knowledge base, and finds the questions the site's chat gets that no article answers.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-chat-to-articles](skills/giantcontext-chat-to-articles/SKILL.md) | Finds the questions visitors ask a Giant Context site's chat that the help articles answer badly or not at all, and drafts the missing articles. | “What did people ask our chat this month that we have no article for?” |
| [giantcontext-help-center](skills/giantcontext-help-center/SKILL.md) | Writes, updates and organizes the help articles in a Giant Context knowledge base, from notes, support mail or a product or policy change, and files them in categories. | “Write a help article on how pickup orders work.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-knowledge-base@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
