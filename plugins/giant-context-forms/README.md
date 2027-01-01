# Giant Context Forms

Builds and changes the forms on a Giant Context site, and sums up what they collected.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giant-context) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-form-results](skills/giant-context-form-results/SKILL.md) | Sums up what a Giant Context form collected over a period, with how many entries came in, what people answered, how much spam was stopped and how often visitors send it, and compares forms. | “How's the wholesale form doing?” |
| [giant-context-forms](skills/giant-context-forms/SKILL.md) | Builds a form on a Giant Context site or changes the questions and settings of one, and places it on a page. | “Add a phone number to the contact form.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context@giantcontext
/plugin install giant-context-forms@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## Licence

[MIT](LICENSE)
