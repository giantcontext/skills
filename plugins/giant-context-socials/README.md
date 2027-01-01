# Giant Context Socials

Writes social posts for each account a Giant Context project posts to, looks after those accounts, and announces a product release.

Install it beside the [Giant Context](https://github.com/giantcontext/skills/tree/main/plugins/giant-context) plugin, which knows how the platform works.

## Skills

| Skill | What it does | Ask your agent |
| --- | --- | --- |
| [giant-context-releases](skills/giant-context-releases/SKILL.md) | Posts a product release to a Giant Context site's changelog and drafts the social posts that announce it. | “We shipped 2.4.0. Write the changelog entry from the commits since 2.3.0.” |
| [giant-context-social-accounts](skills/giant-context-social-accounts/SKILL.md) | Reviews the social accounts a Giant Context project posts to, such as which are connected, paused or about to lapse, and renames, pauses, resumes or changes the voice of one. | “Stop posting to Discord for now.” |
| [giant-context-social-posts](skills/giant-context-social-posts/SKILL.md) | Writes and sends social posts that share a page, blog post, event or announcement from a Giant Context project, worded for each connected account, now or at a set time. | “Share our new blog post on LinkedIn and Bluesky.” |

## Install

Connect your agent to Giant Context first, as [connecting AI agents to your project](https://giantcontext.com/en/kb/integrations/connecting-ai-agents-to-your-project) describes. Then, in Claude Code:

```
/plugin marketplace add giantcontext/skills
/plugin install giant-context@giantcontext
/plugin install giant-context-socials@giantcontext
```

[giantcontext/skills](https://github.com/giantcontext/skills) lists every Giant Context plugin and its skills.

## Licence

[MIT](LICENSE)
