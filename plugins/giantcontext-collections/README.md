# Giant Context Collections

Designs collections on a Giant Context site, such as events, a menu or a team, and keeps their items up to date.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-collection-setup](skills/giantcontext-collection-setup/SKILL.md) | Designs a new collection on a Giant Context site, such as events, case studies or stockists, with its fields, a page for each item and the page that lists them, and changes or retires the fields of a collection that exists. | “We want an events list, each with its own page.” |
| [giantcontext-collections](skills/giantcontext-collections/SKILL.md) | Keeps a Giant Context collection up to date, such as a menu, price list, team, events or roadmap. | “Lemon stars are $5 now.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-collections@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
