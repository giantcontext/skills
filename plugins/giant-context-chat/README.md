# Giant Context Chat

Tunes how a Giant Context site's chat answers, works through the visitors it handed to a person, and gathers the week's inbox of who is still waiting.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giant-context) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-chat-escalations](skills/giant-context-chat-escalations/SKILL.md) | Works through the visitors a Giant Context site's chat handed to a person, one at a time. | “Who did the chat pass to us?” |
| [giant-context-chat-tuning](skills/giant-context-chat-tuning/SKILL.md) | Changes how a Giant Context site's chat assistant answers, who it tells and where it shows, using the conversations that went wrong. | “The chat keeps promising next-day cakes. Stop that.” |
| [giant-context-weekly-inbox](skills/giant-context-weekly-inbox/SKILL.md) | Gathers what came in to a Giant Context project over a day or a week, such as form entries, chat visitors who asked for a person and chats with a thumbs down, into one list of who is still waiting for a reply, oldest first. | “What came in this week?” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context@giantcontext
/plugin install giant-context-chat@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## Licence

[MIT](LICENSE)
