# Giant Context CRM

Prepares a call, follows up new leads, reviews the accounts that went quiet and keeps the deal pipeline in a Giant Context CRM current.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giant-context) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-account-review](skills/giant-context-account-review/SKILL.md) | Reviews the companies in a Giant Context CRM, showing which have gone quiet, who works at each and what happened lately, and adds a company or contact that is missing. | “Which customers haven't we heard from in a while?” |
| [giant-context-call-prep](skills/giant-context-call-prep/SKILL.md) | Writes a short brief on one person or company in a Giant Context CRM before a call or meeting, from their record, what they did on the site, the emails they got and the notes on file, and logs a note of the call afterwards. | “I'm calling Priya Shah in ten minutes. What do we know?” |
| [giant-context-deal-pipeline](skills/giant-context-deal-pipeline/SKILL.md) | Reviews the deal pipeline in a Giant Context CRM, showing what is open in each stage and what was won and lost over a span, and adds a deal, moves it to another stage, or marks it won, lost or open again. | “What's in our pipeline right now?” |
| [giant-context-lead-follow-up](skills/giant-context-lead-follow-up/SKILL.md) | Reviews new form submissions on a Giant Context site, checks each person against the CRM, tags and logs them, and drafts replies. | “Who filled in the wholesale form in the last two months?” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context@giantcontext
/plugin install giant-context-crm@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## Licence

[MIT](LICENSE)
