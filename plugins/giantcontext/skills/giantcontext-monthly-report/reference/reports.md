# Reports

Each row is a `dimension` for `giantcontext:getAnalyticsReport` unless it names another tool.

## Contents

- Visitors and pages
- Leads
- Email
- Chat
- What was published
- Social posts
- Usage

## Visitors and pages

| Number | Dimension | Notes |
| --- | --- | --- |
| Visitors | `website-visitors`, `interval: "month"` | One person on two days counts once in a month and twice by day |
| Page views | `website-traffic`, `interval: "month"` | |
| Popular pages | `website-pages`, `limit: 20` | Rows of `value` and `count`. One page can appear under more than one address, such as with and without its language, so add those up for one page |
| Where visitors came from | `website-referrers` | The site's own address shows up here. Leave it and `localhost` out |
| Countries and devices | `website-countries`, `website-devices` | Mention only if it changes what to do |
| Addresses that don't exist | `website-404-paths` | Mostly bots trying addresses such as `/wp-login.php` and hidden files whose names start with a dot. Keep those that look like a page the site had or links to |

## Leads

| Number | Source | Notes |
| --- | --- | --- |
| Form entries | `giantcontext:listFormSubmissions` per form, filters `createdAt_gte` and `createdAt_lt` | `meta.total` is the count. No analytics report has this |
| New people in the CRM | `people-created-over-time` | Includes imports. One import can hide the trend |
| Where they came from | `people-by-source` | |
| Spam stopped | `giantcontext:getFormBlockedSubmissions` | |

## Email

| Number | Dimension | Notes |
| --- | --- | --- |
| Sends | `email-sends-over-time` | |
| Opens and clicks by day | `email-engagement-over-time` | Rows of `date`, `opened` and `clicked` |
| Open and click rate | `email-rates-over-time` | In percent. Some mail apps open each message on their own, so opens run high. Lead with clicks |
| Bounces | `email-bounce-rate` | |
| By email | `email-by-template` | `value` is the email's slug |

## Chat

| Number | Source | Notes |
| --- | --- | --- |
| Conversations | `chat-conversations-over-time` | |
| Asked for a person | `chat-escalations-over-time` | |
| Thumbs up and down | `chat-feedback-by-rating` | Few visitors rate. Give the count |
| Still waiting | `giantcontext:listChatEscalations` | Status `submitted` has no reply yet |

## What was published

| Number | Source | Notes |
| --- | --- | --- |
| New posts | `giantcontext:listContents` with `website_post` | Count `publishDate` in the period with `status` published |
| New articles | `giantcontext:listContents` with `kb_article` | Drafts are in the list, so check `status` |

## Social posts

`socials-posts-over-time` counts posts. No tool here has likes, replies or reach. Say the platforms' own pages have those.

## Usage

Only when the user asks: `spend-by-part` for what the balance went to, and `billable-tokens-over-time` for the trend.
