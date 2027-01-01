# Giant Context Forms

Builds and changes the forms on a Giant Context site, and sums up what they collected.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-form-results](skills/giantcontext-form-results/SKILL.md) | Sums up what a Giant Context form collected over a period, with how many entries came in, what people answered, how much spam was stopped and how often visitors send it, and compares forms. | “How's the wholesale form doing?” |
| [giantcontext-forms](skills/giantcontext-forms/SKILL.md) | Builds a form on a Giant Context site or changes the questions and settings of one, and places it on a page. | “Add a phone number to the contact form.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-forms@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
