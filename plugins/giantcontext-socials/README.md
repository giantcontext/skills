# Giant Context Socials

Writes social posts for each account a Giant Context project posts to, looks after those accounts, and announces a product release.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giantcontext) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giantcontext-releases](skills/giantcontext-releases/SKILL.md) | Posts a product release to a Giant Context site's changelog and drafts the social posts that announce it. | “We shipped 2.4.0. Write the changelog entry from the commits since 2.3.0.” |
| [giantcontext-social-accounts](skills/giantcontext-social-accounts/SKILL.md) | Reviews the social accounts a Giant Context project posts to, such as which are connected, paused or about to lapse, and renames, pauses, resumes or changes the voice of one. | “Stop posting to Discord for now.” |
| [giantcontext-social-posts](skills/giantcontext-social-posts/SKILL.md) | Writes and sends social posts that share a page, blog post, event or announcement from a Giant Context project, worded for each connected account, now or at a set time. | “Share our new blog post on LinkedIn and Bluesky.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giantcontext@giantcontext
/plugin install giantcontext-socials@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## What it sends

Each skill works through the Giant Context MCP server at `https://mcp.giantcontext.com/mcp`, signed in as you, with your role in each project. What you ask your agent to read or change goes there and to no other service. Giant Context keeps what it writes, such as pages, contacts and notes, until you delete it, as the [privacy policy](https://giantcontext.com/en/privacy) describes.



## Licence

[MIT](LICENSE)
