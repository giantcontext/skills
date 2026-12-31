---
name: giant-context-domain-check
description: Explains why a custom domain on a Giant Context site isn't working yet, what it is waiting for, and which DNS records to add or remove at the DNS host, for the bare domain and its www. Use when someone's own domain isn't working, is stuck on pending, shows a certificate error, or is moving to Giant Context. A full check before launch belongs to the launch check skill.
---

# Find out why a domain isn't working

You read where each of the project's domains stands, check its DNS records against public DNS, and tell the person exactly what to change at their DNS host. Nothing here adds a domain or changes DNS. The person does that, and the platform takes it from there.

Tools are written here as `giantcontext:toolName`. If the Giant Context server is connected under another name, use the tool with the same name from that server. If no connected server has `giantcontext:listMyOrganizations`, stop and ask the user to connect one: the address is `https://mcp.giantcontext.com/mcp`, and they sign in through the browser.

## Find the project

Call `giantcontext:listMyOrganizations`, then `giantcontext:listProjects` for each organization that could fit. If one project fits the request, use it and name it in your first message. If several fit, ask which one. Get the website app's id from `giantcontext:listProjectApps`.

Look the ids up each time. Lists come a page at a time, so send `pageSize: 100` and read on while `meta.pageCount` is higher than the page you are on.

## See where each domain stands

Call `giantcontext:listProjectDomains`. Each row has the `hostname`, its app, `isGenerated`, `isPrimary`, `isHome`, `verificationStatus` and `verificationError`.

| `verificationStatus` | What it means |
| --- | --- |
| `pending_dns` | Waiting for the records at the DNS host |
| `verifying_dns` | The records are being checked |
| `provisioning_cert` | Every record is in, and the HTTPS certificate is being issued |
| `provisioning_map` | The certificate is issued, and the domain is being set up to serve the site |
| `active` | Live |
| `failed` | Stopped. `verificationError` says why |

- `isGenerated: true` is the platform's own address for the site. It works with no DNS, so the site can be checked there while the custom domain waits.
- `isHome: true` marks the domain the site lives at. The others forward to it once they are live.

If the domain the person names isn't in the list, nobody added it, or it was removed. A domain whose records never showed is removed fourteen days after it was added, and the project's owners are told. No tool adds a domain. The person adds it in the console, on the project's Domains page, with Add Domain. For a bare domain such as `example.com`, that form also offers to add its www.

## Read its records

For each domain that isn't `active`, call `giantcontext:getDomainVerificationInstructions` with its id. Keep the answer, since you compare against it later.

- **`records`**: every record the domain needs. Each has a `type` (`A`, `CNAME` or `TXT`), a `name` as a DNS editor takes it (`@` for the domain itself, `www`, `_acme-challenge` and so on), the `value` it must hold, and its `state` in public DNS now.
  - `ok`: in place.
  - `missing`: not there. The person adds it.
  - `wrong`: another value is there, or an A record has a second address beside Giant Context's. `found` shows what public DNS answered.
  - `unknown`: the lookup failed. Check again in a few minutes before you say the record is wrong.
- **`blockers`**: records at the DNS host that stop the domain from verifying, with the `name` each sits on.
  - `cname`: a CNAME holds the name, so an A record can't sit beside it. The CNAME comes off.
  - `aaaa`: an IPv6 record sends some visitors elsewhere. It comes off.
  - `acme-txt`: an old TXT record holds the certificate record's name. It comes off.
  - `proxied`: Cloudflare's proxy answers instead of the record. The person turns the proxy off for that record, so it shows as DNS only.
  - `parked`: at GoDaddy the name points elsewhere, usually its Parked record. That record comes off.
- **`dnsHost`**: the company that hosts the domain's DNS, when Giant Context has a guide for it. Name it, so the person knows where to go.
- **`follows`**: set on a www that rides on its bare domain's certificate. It needs only its A record.
- **`oneClick`**: set when the DNS host can add the records itself, by Domain Connect. `provider` names the host and `url` is its page for this domain. It is null when the host does not offer it or every record is already in.

A `TXT` record named `_gc-claim` is asked only when another account held or released the name. It shows that this account is the one claiming it.

Tell the person to remove only what `blockers` names, or a `wrong` value that `found` shows. Leave their email, verification and other records alone.

## Is www set up too

The bare domain and its www are two rows. If the person wants both and one is missing, they add it in the console on the Domains page. Once added, read its records the same way. Say which of the two is the site's home.

## Watch the connecting run

Each domain has a run that connects it. Call `giantcontext:listWorkflowRuns` with `sort: "createdAt:desc"`, `lite: false` and the filter `{ "key": "type", "values": ["domain-connect"] }`.

- A run still going has `progress.waitingOn`, which names the step it waits on: `wait-for-records` or `wait-longer-for-records` for the DNS records, `wait-for-certificate` for the certificate, `wait-for-serving` for the site to answer at the domain. A www added with its bare domain waits for the bare domain's certificate.
- Records are checked every minute for the first hour after the domain was added, then every ten minutes. The person doesn't need to press anything once the records are in.
- A certificate is usually issued within minutes of the last record showing, and can take up to an hour. One that isn't issued in six hours fails the domain, and the owners are told.
- A run that failed: `giantcontext:getWorkflowRun` gives the step and the reason in `failures`. Report both.

## Which domain the site uses

`giantcontext:listWebsiteCustomDomains` with the website app's id lists the site's domains with `isPrimary`, `isVerified` and `isHome`. The primary comes first. `giantcontext:getWebsiteCustomDomain` reads one.

No tool changes the primary. The person does it in the console, in the website's settings on the Domains tab. It republishes the whole site at that domain, and the others forward to it. Say that before they do it.

## Tell the person what to do

When `oneClick` is set, give its `url` first. The person opens it, signs in at `provider`, and approves. The host then adds every record the domain lists, and a bare domain's www when the project holds it. Hosts usually take off the old records on those names as they go, so read the records again afterwards: anything `blockers` still names comes off by hand. Give the list below as well, for anyone who would rather add the records themselves.

Otherwise, give one short list for their DNS host, in the order they do it:

```
At GoDaddy, for example.com:
1. Remove the A record named @ that points to <found value>.
2. Add an A record named @ with the value <value>.
3. Add a CNAME record named _acme-challenge with the value <value>.
```

Copy each `name` and `value` exactly from the answer. Don't write a record from memory, and don't guess a value for a record the answer doesn't list.

DNS changes can take time to show. A host often shows a change within minutes, and some take hours.

## After the records are in

1. Call `giantcontext:getDomainVerificationInstructions` again. Compare each record's `state` with what you read before.
2. When every record reads `ok`, the run carries on by itself. Read `giantcontext:listProjectDomains` for the new status.
3. If the domain is `failed`, the person opens it on the console's Domains page with Set up, then Check now. That starts a new run. The fourteen days still count from when the domain was added.
4. When it is `active`, open `https://<hostname>` and check it shows the site with no certificate warning. Do the same for the www. If you can't open the site, say so and say what you read instead.

## Report

For each domain:

- its status in plain words, and what it waits for
- the records to add and the records to remove, at which DNS host
- how long the next step usually takes
- what the person does in the console, if anything, such as adding the www or changing the primary

Finish with what you couldn't check, such as the site in a browser.
