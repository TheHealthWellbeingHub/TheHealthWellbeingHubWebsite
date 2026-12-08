# Email deliverability and measurement accuracy for B2B cold outreach (2024-2026)

Context for the report writer: a small Australian company sends about 50 cold emails a day through Resend from its own main domain. The emails are designed HTML with an open-tracking pixel and tracked links. 75 of 80 recorded clicks happened within 90 seconds of sending. Research done 8 Dec 2026.

## 1. How Gmail decides Primary vs Promotions vs spam (HTML, images, links, tracking, ESP vs mailbox)

### Takeaway
Google does not publish how it sorts mail into tabs. The sorting is personal to each recipient and learns from their behaviour. What Google does publish is about spam and reputation: authentication, consistent volume, low complaints, and not mixing content types. The strongest documented content-side signal is from Resend itself: it says open-tracking pixels are a known marketing marker and "most likely will impact your inbox placement".

### Cited Findings
- Gmail sorts email into categories automatically on the Default inbox type. Users can choose which tabs show. If a user turns off the Promotions tab, mail that would have gone there lands in Primary. — [Google Gmail Help: Organize your emails into categories](https://support.google.com/mail/answer/3094499)
- Google doesn't publish its tab classifier rules. Third-party guides say engagement, content and sender reputation all feed in, and that sorting is per user, so one email can land in Primary for one person and Promotions for another. These are inferences, not confirmed Google criteria. — [Suped: how does Gmail decide which emails go to the Promotions tab](https://www.suped.com/learn/email-deliverability/how-does-gmail-decide-which-emails-go-to-the-promotions-tab); [GetResponse guide to Gmail tabs](https://www.getresponse.com/blog/gmail-promotions-tab); [Mailjet: Gmail Promotions tab](https://www.mailjet.com/blog/deliverability/gmail-promotions-tab/)
- Recipient actions train Gmail: dragging mail between tabs, filters, stars and turning categories off. — [Suped](https://www.suped.com/learn/email-deliverability/how-does-gmail-decide-which-emails-go-to-the-promotions-tab); [Google Workspace blog: how Gmail sorts your email](https://workspace.google.com/blog/productivity-collaboration/how-gmail-sorts-your-email-based-on-your-preferences)
- Google's sender guidelines: "Don't mix different types of content in the same message"; "Messages of the same category should have the same From: email address"; "Send email at a consistent rate. Avoid sending email in bursts"; "Start with a low sending volume to engaged users, and slowly increase the volume over time." — [Google Email sender guidelines](https://support.google.com/a/answer/81126)
- Resend's tracking docs: open tracking inserts "A 1x1 pixel transparent GIF image". Click tracking means "Resend modifies each link in the body of the HTML email to point to your tracking subdomain." Resend also says: "Though open tracking does not impact whether your email is delivered, it most likely will impact your inbox placement", because inbox providers may treat it "as a signal that your email is promotional, or even spam." It recommends "disabling open rates for transactional email, to maximize inbox placement". Tracking is off by default. — [Resend docs: Open and click tracking](https://resend.com/docs/dashboard/domains/tracking)
- Resend's deliverability insights warn that a shared tracking domain can hurt deliverability, because filters may flag links rewritten through it. The suggested fix is a custom tracking subdomain. — [Resend docs: Deliverability insights](https://resend.com/docs/dashboard/emails/deliverability-insights)
- Vendor evidence on HTML vs plain text in cold email. Hunter analysed about 2.2M emails sent by its users and reports much higher bounce rates for HTML campaigns. Its article gives two inconsistent figures (674% and 652%), so the size of the gap is unreliable. — [Hunter: Is HTML harming your cold email deliverability?](https://hunter.io/blog/is-html-harming-your-cold-email-deliverability/)
- Reply.io says highly stylised emails get lower open and reply rates than plain ones. Sparkle claims plain text beats HTML-heavy email by 15-20% but publishes no method. Both are vendor claims. — [Reply.io](https://reply.io/blog/html-email-builder-vs-plain-text/); [Sparkle](https://sparkle.io/blog/cold-email-open-rate/)

### Inferences
- A designed HTML template, a tracking pixel, rewritten tracked links and an ESP's sending infrastructure together look like a marketing newsletter rather than one-to-one mail. That is the profile the Promotions tab exists for. A short plain-text email from a normal mailbox (Google Workspace/M365) looks like person-to-person mail. No source quantifies this for Gmail specifically.
- Sending through an ESP is not penalised in itself. What matters is what the mail looks like, the reputation of the IPs and domain, and engagement. A normal mailbox also gives replies and threads naturally, which are positive engagement signals.

### Gaps
- No Google document lists the tab-classification signals. No independent controlled study was found that isolates "pixel vs no pixel" or "HTML vs plain text" for Primary vs Promotions placement. Seed-list tools (e.g. [Litmus Gmail category test](https://www.litmus.com/gmail-category-tab-test)) let a sender test their own email.
- Not verified here: how Gmail's image proxy fetches and caches images, and so how it affects pixel-based open counts.

## 2. Microsoft 365 / Outlook: Focused vs Other, and Defender Safe Links scanning

### Takeaway
Defender for Office 365 Safe Links scans every URL before delivery, even when it doesn't rewrite links. It can hold the message until scanning is done, and it "detonates" unknown URLs in the background. That alone can produce tracked "clicks" in the first seconds after delivery. Small Australian businesses on Microsoft 365 Business Premium or E5 have Safe Links on by default through Built-in protection.

### Cited Findings
- "Safe Links provides URL scanning and rewriting of inbound email messages during mail flow, and time-of-click verification of URLs." — [Microsoft Learn: Safe Links overview](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about) (page updated 5 Dec 2026)
- "As long as Safe Links protection is turned on, URLs are scanned prior to message delivery, regardless of whether the URLs are rewritten or not." — [Microsoft Learn](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- "URLs that don't have a valid reputation are detonated asynchronously in the background." — [Microsoft Learn](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- Recommended setting "Wait for URL scanning to complete before delivering the message": "Messages that contain URLs are held until scanning is finished. Messages are delivered only after the URLs are confirmed to be safe." — [Microsoft Learn](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- No default Safe Links policy exists, but the "Built-in protection" preset applies Safe Links to all recipients in any tenant with at least one Defender for Office 365 licence. Example given: an E5 organisation with no policies configured is still protected. — [Microsoft Learn](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- Rewritten links use the prefix `https://<DataCenterLocation>.safelinks.protection.outlook.com`. — [Microsoft Learn](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- A deliverability Q&A reports automatic opens and clicks on Office 365-hosted recipient domains. — [Suped: automatic opens and clicks on Office 365 domains](https://suped.com/email-deliverability/answers/why-are-we-seeing-automatic-opens-and-clicks-on-office-365-hosted-recipient-domains)

### Inferences
- For a list of B2B organisations (NDIS providers, support coordinators, allied health), many on Microsoft 365 with Defender licences, the "75 of 80 clicks within 90 seconds" pattern is what pre-delivery scanning and detonation would produce.
- Focused vs Other is Microsoft's personal sorting, broadly similar to Gmail tabs.

### Gaps
- Microsoft has no current public document on the Focused Inbox classifier signals, and none was found. Microsoft's own docs don't say which user agent or IP ranges the detonation sandbox uses, and don't give timing.

## 3. Google, Yahoo and Microsoft bulk-sender requirements (2024 onward)

### Takeaway
At about 50 a day, the sender is far below the 5,000/day bulk threshold at Gmail, Yahoo and Outlook.com. But "all sender" rules still apply: SPF or DKIM, valid PTR, TLS, RFC 5322 formatting, and a spam rate below 0.3% (target below 0.1%). Full SPF+DKIM+DMARC alignment and one-click unsubscribe are best practice at any volume. Bulk status is permanent once reached, and subdomains count toward their parent domain.

### Cited Findings
**Google (Gmail), effective 1 Feb 2024:**
- All senders: set up SPF or DKIM; valid forward and reverse DNS (PTR); TLS; RFC 5322 format; keep the Postmaster Tools spam rate "below 0.3%". Best practice is below 0.10%. — [Google Email sender guidelines](https://support.google.com/a/answer/81126)
- Bulk senders (5,000+/day): SPF and DKIM and DMARC (policy "can be set to none"). The From: domain must align with the SPF or DKIM domain. DKIM key of 1024 bits or more (2048 recommended). Marketing and subscribed messages must support one-click unsubscribe with `List-Unsubscribe-Post: List-Unsubscribe=One-Click` plus an HTTPS `List-Unsubscribe` header (RFC 2369 / RFC 8058) and a visible unsubscribe link in the body. — [Google Email sender guidelines](https://support.google.com/a/answer/81126)
- Rate limiting: Gmail rejects over-quota mail with 4.7.28. Pause at least 10 minutes. — [Google Email sender guidelines](https://support.google.com/a/answer/81126)
- Bulk sender definition: "any email sender that sends close to 5,000 messages or more to personal Gmail accounts within a 24-hour period." "Senders who meet the above criteria at least once are permanently considered bulk senders." Messages from the same primary domain count together, so subdomain volume adds to the parent domain. — [Google sender guidelines FAQ](https://support.google.com/a/answer/14229414)
- Timeline: Feb 2024 requirements began. Senders with an existing unsubscribe link had until 1 June 2024 to add one-click unsubscribe. From June 2024, a spam rate above 0.3% makes a sender ineligible for mitigation, which returns after 7 consecutive days below 0.3%. "Starting November 2025, Gmail is ramping up its enforcement on non-compliant traffic", with temporary and permanent rejections. Google recommends fulfilling unsubscribe requests within 48 hours. One-click unsubscribe is "required only for marketing and promotional messages", not transactional ones. — [Google sender guidelines FAQ](https://support.google.com/a/answer/14229414)

**Yahoo, enforcement from Feb 2024, rolled out through the first half of 2024:**
- All senders: SPF or DKIM at minimum; spam rate below 0.3%; forward and reverse DNS; RFC 5321/5322 compliance. — [Yahoo Sender Hub best practices](https://senders.yahooinc.com/best-practices/)
- Bulk senders: SPF and DKIM; DMARC at least p=none that passes; relaxed alignment acceptable; a working list-unsubscribe header with one-click (RFC 8058 POST highly recommended, mailto acceptable); unsubscribes honoured within 2 days. Yahoo calculates spam rate on inbox-delivered mail. The page doesn't define "bulk sender". — [Yahoo Sender Hub](https://senders.yahooinc.com/best-practices/)

**Microsoft (Outlook.com consumer: outlook.com, hotmail.com, live.com):**
- Announced 2 April 2025, applies to domains sending more than 5,000 emails a day. SPF must pass; DKIM must pass; DMARC at least p=none and aligned with SPF or DKIM (preferably both). — [Microsoft Tech Community: Outlook's new requirements for high-volume senders](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)
- From 5 May 2025, non-compliant high-volume mail goes to Junk. Rejection with "550; 5.7.515 Access denied, sending domain [SendingDomain] does not meet the required authentication level" is the later step. The post contradicts itself on rejection timing. Safe Sender lists won't override enforcement. Recommended (not mandatory): a valid From/Reply-To that accepts replies, a visible unsubscribe link, list hygiene, consent. — [Microsoft Tech Community](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730); [Microsoft Support: Fix NDR 550 5.7.515](https://support.microsoft.com/en-us/outlook/fix-ndr-error-550-5-7-515-in-outlook-com)
- The rules cover Microsoft's consumer service. The post does not mention Microsoft 365 business tenants, which are filtered by EOP/Defender under each tenant's own policies. — [Microsoft Tech Community](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)

**Resend's own thresholds and policy (critical for this sender):**
- Resend's Acceptable Use Policy bans "sending unsolicited messages of any kind, including cold outreach, purchased lists, or scraped contact data". It also says: "All mail must be sent to recipients who have explicitly opted in"; "some laws allow email to recipients who haven't opted in. This policy does not." Complaint rate must be below 0.08% and bounce rate below 4%, or "your account may be shut down without warning." — [Resend Acceptable Use Policy](https://resend.com/legal/acceptable-use)

### Inferences
- The most urgent finding for this sender is not a mailbox-provider rule. Cold outreach through Resend breaks Resend's own Acceptable Use Policy and risks sudden account closure. If the main domain's transactional mail (form acknowledgements and similar) also goes through Resend, that mail is at risk too.
- Resend's 0.08% complaint ceiling is stricter than Gmail's 0.1% target. At 50 a day, one spam complaint in a week (about 350 sends) is roughly 0.29%.

### Gaps
- Not verified: Australian Spam Act 2003 rules on inferred consent for conspicuously published business addresses, sender identification, and the unsubscribe window (believed to be 5 business days). These should be checked against ACMA guidance and may be covered by another researcher.
- Microsoft hasn't published a firm date for moving from Junk-routing to outright rejection.

## 4. New sending domains: warm-up, safe daily volumes, separate domain/subdomain, reputation tools

### Takeaway
Google's own guidance is to start low with engaged recipients and ramp gradually and consistently. Cold-email vendors converge on 2-4 weeks of warm-up and about 30 cold emails per inbox per day as a conservative ceiling. A separate domain protects the main domain's reputation. A subdomain still counts toward the parent domain's volume at Gmail. Postmaster Tools v2 now shows a compliance dashboard rather than reputation bars, and shows little data at low volume.

### Cited Findings
- Google: "Start with a low sending volume to engaged users, and slowly increase the volume over time"; "Avoid introducing sudden volume spikes"; after changing format or infrastructure, increase traffic gradually. — [Google Email sender guidelines](https://support.google.com/a/answer/81126)
- Instantly (updated Oct 2025): no cold sends for the first few days, then about 10-18 a day in week one. Start production at no more than 30 cold emails per inbox per day. Add more warmed inboxes rather than pushing one higher. Warm new inboxes for at least 2 weeks, brand-new domains for 4 weeks. Use at least 2 inboxes per domain. — [Instantly: slow ramp plan for new cold email domains](https://instantly.ai/blog/slow-ramp-plan-for-new-cold-email-domains-deliverability/); [Instantly: warm up email domain](https://instantly.ai/blog/warm-up-email-domain/)
- Other vendor ranges: Reply.io says 10-20 a day per domain to start. Warmy says 3-4 weeks and 20-40 a day. Unify says start at 5-10 per mailbox, with a ceiling of 30-50 a day. Clay's 2023 guide says 2-3 inboxes per domain at up to 50 a day each. All have a commercial interest. — [Reply.io](https://reply.io/blog/automated-domain-warmup-blueprint/); [Warmy](https://www.warmy.io/blog/email-deliverability/how-to-warm-up-an-email-domain/); [Unify](https://www.unifygtm.com/explore/warm-up-email-for-cold-outreach); [Clay](https://www.clay.com/blog/21-tips-for-keeping-cold-emails-out-of-spam-in-2023)
- Gmail counts subdomain traffic toward the primary domain for the 5,000/day bulk threshold. — [Google sender guidelines FAQ](https://support.google.com/a/answer/14229414)
- Postmaster Tools: the v1 interface and API are being retired. v2 covers most of v1 except domain and IP reputation, and centres on a Compliance Status dashboard (authentication, alignment, unsubscribe, spam rate). — [Google: deprecation of the old Postmaster Tools interface](https://support.google.com/mail/answer/16594218); [Mailgun: Gmail reputation data is dead](https://www.mailgun.com/blog/deliverability/gmail-reputation-data-is-dead-now-what/); [Blueshift: Postmaster Tools v2](https://blueshift.com/blog/google-postmaster-tools-v2/)
- At low volume Postmaster data may not appear. A very low spam rate can mislead, because mail already in the spam folder can't be reported as spam. Compliance status can take up to 7 days to update after a fix. — [Suped: Postmaster v1 vs v2 spam rates](https://www.suped.com/email-deliverability/answers/why-are-google-postmaster-tools-v1-and-v2-spam-rates-different); [Folderly: Postmaster Tools v2 migration guide](https://folderly.com/blog/google-postmaster-tools-v2-migration-guide-2025)

### Inferences
- About 50 a day is within vendor ceilings if split across 2 warmed inboxes on a dedicated outreach domain. Sending it from the main domain puts the domain that carries website form acknowledgements and participant emails at risk.
- At 50 a day, Postmaster Tools will probably show little or nothing. Reply rate, bounce rate and seed/placement tests are more useful health checks.

### Gaps
- The exact general-availability date of Postmaster Tools v2 differs between sources (2025 vs 3 Feb 2026). Unconfirmed.
- No mailbox-provider source gives a numeric "safe" daily volume for a new domain. All numbers are vendor heuristics.

## 5. Why open and click tracking is unreliable (Apple MPP, image proxies, security scanners) and how to detect bot clicks

### Takeaway
Opens are now largely meaningless: Apple Mail Privacy Protection preloads pixels for more than half of all opens. Clicks are also badly polluted in B2B. Industry estimates put automated clicks at 20-80% of recorded B2B clicks, rising to 80-95% for domains behind major security gateways. The sender's pattern of 75 of 80 clicks within 90 seconds is classic scanner behaviour. Those clicks should be treated as non-human unless proven otherwise.

### Cited Findings
- Litmus: more than half of email opens come from devices with MPP on. Apple Mail on iOS 15+ is treated as privacy-affected, and MPP-triggered opens count as opens. — [Litmus: Apple MPP resources](https://www.litmus.com/apple-mail-privacy-protection-resources); [Litmus: MPP for marketers](https://www.litmus.com/blog/apple-mail-privacy-protection-for-marketers/)
- Apple's share of opens: Litmus reported 49.29% in January 2025 (via EmailTooltester). A CMSWire article cites Litmus at 76.56% for September 2026. These conflict and weren't verified against Litmus directly. — [EmailTooltester](https://www.emailtooltester.com/en/blog/apple-mpp-open-rate); [CMSWire](https://www.cmswire.com/digital-marketing/did-apple-and-gmail-break-email-measurement-or-just-expose-it/)
- Resend: open tracking "is not a statistically accurate way" to measure engagement, because some inboxes preload or block images and some open emails before the recipient reads them. — [Resend docs: tracking](https://resend.com/docs/dashboard/domains/tracking); [Resend: why are my open rates not accurate](https://resend.com/docs/knowledge-base/why-are-my-open-rates-not-accurate)
- Prevalence of bot clicks:
  - A Clearout article attributes this to an M3AAWG Non-Human Interactions study: automated activity can be 20%-80% of recorded B2B clicks, against under 10% for B2C. The original wasn't checked. — [Clearout](https://clearout.io/blog/why-is-email-click-rate-dropping/)
  - Omnivery's "State of Email Bots 2026" (vendor) says bot clicks rose from 33.8% in 2025 to about 48% in H1 2026, and that corporate domains behind major security gateways can produce 80-95% automated clicks. An earlier Omnivery estimate was about three-quarters non-human for B2B. — [MartechCube on Omnivery](https://www.martechcube.com/?p=316367); [A Media Operator](https://www.amediaoperator.com/?p=12444)
  - Omeda found the opposite on consumer domains (Gmail, Yahoo), where over 90% of clicks were human (Q4 2025). — [Omeda: bot clicks in email](https://www.omeda.com/resources/report/bot-clicks-in-email/)
- Who clicks and when: Microsoft Defender Safe Links, Proofpoint URL Defense, Mimecast, Barracuda and Google scanning fetch links at delivery, at click time, or on re-checks. Proofpoint sandboxes the destination URL. — [Suped: do email security solutions click hyperlinks](https://www.suped.com/learn/email-deliverability/do-email-security-software-solutions-click-hyperlinks-in-emails); [Suped: Proofpoint click events](https://www.suped.com/learn/email-deliverability/understanding-and-reducing-high-proofpoint-click-events-for-email-marketers); [Microsoft Learn: Safe Links](https://learn.microsoft.com/en-us/defender-office-365/safe-links-about)
- Detection heuristics (vendor rules of thumb, not standards):
  - Clicks within seconds of delivery; one vendor says milliseconds.
  - Several links in one email "clicked" at almost the same moment, including signature and unsubscribe links.
  - Clicks from known security-vendor or datacentre IP ranges, and scanner or headless user agents.
  - A click on the tracking redirect with no matching website session or analytics hit.
  - Some tools use hidden honeypot links that no human can see. — [Mailmodo: track bot clicks](https://www.mailmodo.com/solutions/track-email-bot-clicks/); [Suped: identify and mitigate bot clicks](https://www.suped.com/knowledge/email-deliverability/troubleshooting/how-can-i-identify-and-mitigate-the-impact-of-bot-clicks-on-email-marketing-metrics); [Mailjet: email bot clicks](https://www.mailjet.com/blog/marketing/email-bot-clicks/); [Arternal: clickthroughs triggered by security scanners](https://support.arternal.com/en/articles/15216436-smart-mail-clickthroughs-triggered-by-email-security-scanners)
- CMSWire: click-to-open rate is unstable because its denominator (opens) is inflated, and clicks need bot validation too. — [CMSWire](https://www.cmswire.com/digital-marketing/did-apple-and-gmail-break-email-measurement-or-just-expose-it/)

### Inferences
- 75 of 80 clicks (94%) within 90 seconds of sending matches the 80-95% gateway figure above and Safe Links' pre-delivery scanning. Practically, the campaign probably has about 5 or fewer human clicks, and possibly none. Reported open and click rates shouldn't be used to judge copy or interest.
- Better success measures for about 50 sends a day: replies (human, and the real goal), booked calls, referrals logged, and website sessions with UTM tags that show real on-page behaviour. Optionally, filter out clicks within about 2-5 minutes of delivery and multi-link bursts.

### Gaps
- No Microsoft, Proofpoint or Mimecast documentation was found that publishes scanner user agents, IP ranges or exact timing. Detection relies on vendor heuristics.
- The M3AAWG primary study and the GDMA 2025 benchmark figures weren't retrieved directly.
- Gmail's image proxy (which caches images and hides the recipient's IP and device) wasn't documented from a primary source here.

## 6. Does removing tracking pixels and link tracking improve deliverability or replies?

### Takeaway
There is no independent controlled study. The best evidence is the ESP's own statement (Resend) that open tracking "most likely will impact your inbox placement", plus consistent vendor and practitioner advice to send cold email as plain text without tracking. Removing tracking costs nothing in useful data, because the tracking data is mostly bot noise anyway.

### Cited Findings
- Resend: open tracking "most likely will impact your inbox placement" and may be read "as a signal that your email is promotional, or even spam". It recommends disabling open tracking for transactional mail to maximise inbox placement. — [Resend docs: tracking](https://resend.com/docs/dashboard/domains/tracking)
- Resend's API lets you turn tracking off per domain (`open_tracking`, `click_tracking` on PATCH /domains/:id). — [Resend changelog](https://resend.com/changelog/update-click-open-tracking-via-api)
- Shared tracking domains can hurt deliverability, because filters may flag rewritten links. — [Resend: deliverability insights](https://resend.com/docs/dashboard/emails/deliverability-insights)
- Hunter: a pixel can't load in plain text, so open tracking forces HTML. It suggests tracking only at launch to test, then switching it off. — [Hunter cold email guide: email tracking](https://hunter.io/cold-email-guide/email-tracking)
- Instantly: open tracking can be turned off per campaign while keeping HTML formatting, which separates the two variables. — [Instantly: email open tracking accuracy](https://instantly.ai/blog/email-open-tracking-how-it-works-accuracy-rates-and-why-your-open-metrics-may-be-wrong)
- Anecdote only: a Reddit user reported reply rate rising from 2.5% to 5.8% after turning off open tracking and switching to plain text across two campaigns. No control group. — reported in search results via [FirstSales](https://firstsales.io/blog/plain-text-vs-html-cold-email/) (original thread not verified)

### Inferences
- For this sender, the expected gains from dropping the pixel and link rewriting are better placement (less Promotions or spam), fewer redirect URLs for scanners to treat as suspicious, and a more personal-looking email. Expected loss is close to none, since opens and clicks are mostly bot noise.
- Fewer links helps too. Each link is something scanners will fetch and something filters judge. One plain link (or none, asking for a reply) is the usual cold-email advice.

### Gaps
- No peer-reviewed or independently audited study separates the effect of pixels or link tracking on Gmail or Outlook placement or reply rates. Vendor percentage claims (e.g. "15-20% better") don't publish their methods.

## 7. Sending to generic role addresses (info@, admin@)

### Takeaway
Deliverability and validation vendors generally advise against cold emailing role addresses. Several people read them, which raises the chance that someone marks the mail as spam. Some are abandoned or repurposed as spam traps, some bounce, and many sit on catch-all domains that hide invalid addresses. The evidence is qualitative and comes from vendors. For small NDIS providers, though, info@ or admin@ is often the only published contact, so it can't simply be avoided.

### Cited Findings
- Shared inboxes mean several people see the email and any one of them can report it as spam. — [Mailfloss: role-based emails hurt deliverability](https://mailfloss.com/role-based-emails-hurt-deliverability/); [ZeroBounce: role-based emails](https://www.zerobounce.net/role-based-emails)
- Administrative roles (webmaster@, hostmaster@, postmaster@, sales@, support@) are suppressed by some platforms because they can act as traps. — [Blackbaud: administrative role email addresses](https://webfiles-sc1.blackbaud.com/files/support/helpfiles/rex/content/email-admin-roles.html)
- Abandoned role addresses can be repurposed by spam-monitoring services to catch senders with poor list hygiene. Addresses like postmaster@ or devnull@ may reject all mail and raise bounces. Many role domains are catch-all, so they pass verification even when nobody reads them. — [AbstractAPI: role-based email addresses](https://www.abstractapi.com/guides/email-validation/role-based-email-addresses); [AllClients: the hidden danger of role-based addresses](https://allclients.com/blog-resources/the-hidden-danger-of-role-based-email-addresses)
- Consent is harder to show when mail goes to a group. Advice for cold outreach is generally to avoid role addresses, except for small segmented tests where the role clearly fits the offer. — [EmailListValidation: role-based emails in cold outreach](https://emaillistvalidation.com/blog/role-based-emails-cold-outreach-should-you-send/); [Pipedrive: role-based email address](https://support.pipedrive.com/en/article/role-based-email-address)
- Some ESPs restrict or block sending to role addresses (Mailjet, Omnisend, Wix). — [Mailjet docs](https://documentation.mailjet.com/hc/en-us/articles/360042706654); [Omnisend](https://support.omnisend.com/en/articles/1061861-compliance-understand-role-based-email-addresses); [Wix](https://support.wix.com/en/article/about-role-addresses)

### Inferences
- In the NDIS small-provider market, info@ or admin@ may be the only route in. Mitigations: verify each address before sending; keep role addresses to a small share of daily volume; write so the email reads as relevant to whoever triages the inbox (e.g. "Could you pass this to whoever handles referrals?"); and prefer a named person's address where it is published.
- A role address is often on a shared M365 mailbox with Defender, so the scanner-click effect above is likely heavier for these sends.

### Gaps
- No independent data quantifies the complaint or spam-trap rate of role addresses compared with named addresses. The 3-8% "of B2B lists are role-based" figure is from a single vendor.
