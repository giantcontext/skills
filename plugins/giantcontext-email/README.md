# Giant Context Email

Newsletters from a Giant Context project, the emails Mind sends on its own, the queue of what goes out, the header and footer your emails wear, and how sent emails did.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-email-queue](skills/giantcontext-email-queue/SKILL.md) | Shows the emails a Giant Context project is about to send, planned by Mind or queued by a person, and every email one contact has had, then moves, cancels or sends one email to one contact after a yes. | “What emails go out this week?” |
| [giantcontext-email-review](skills/giantcontext-email-review/SKILL.md) | Reports how the emails a Giant Context project sent performed, such as clicks, opens, bounces and unsubscribes for one email or over a period, and suggests what to try next. | “How did last week's newsletter do?” |
| [giantcontext-email-shell](skills/giantcontext-email-shell/SKILL.md) | Changes the header or footer that the emails from a Giant Context project wear, such as the logo, the words and links, the social icons, and the postal address and contact lines printed at the foot. | “Add our opening hours to the bottom of our emails: Tuesday to Sunday, 7am to 3pm.” |
| [giantcontext-mind-emails](skills/giantcontext-mind-emails/SKILL.md) | Writes the emails a Giant Context project's Mind sends on its own when the moment fits, such as a welcome, a note of thanks or a check-in, each with a trigger description that says when it fits, and changes or stops one. | “Write a welcome email for new wholesale customers.” |
| [giantcontext-newsletter](skills/giantcontext-newsletter/SKILL.md) | Prepares a newsletter in a Giant Context project from recent posts, news or notes, with its subject, preheader and audience, ready for a person to review. | “Prepare our January newsletter from the last three blog posts.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-email@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
