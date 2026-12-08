# Australian Spam Act 2003 and ACMA guidance: cold B2B sales email (current to Dec 2026)

Not legal advice. Several ACMA pages (acma.gov.au) returned HTTP 503 during this research, and AustLII and the OAIC returned 403, so some points rely on the legislation.gov.au compilation of 10 Mar 2016, the Spam Regulations 2021 as made, business.gov.au, law-firm summaries and search-result snippets of ACMA pages. Where a point could not be checked against a primary source, it is marked.

Source-quality note: the Spam Act text quoted below is from the **2016-03-10 compilation** on legislation.gov.au. The legislation.gov.au "latest" page listed C2016C00614 (10 Mar 2016) as the latest compilation, which suggests the operative sections have not been amended since. I could not confirm that against the full current text (see Gaps under Enforcement about the infringement-notice amounts).

---

## 1. Consent: express vs inferred, and conspicuous publication (Sch 2 cl 4)

### Takeaway
Cold B2B email is lawful only with consent. For a recipient with no prior relationship, the only realistic basis is **inferred consent from conspicuous publication** (Sch 2 cl 4). That basis is narrow. The address must be conspicuously published, must not carry a "no unsolicited commercial messages" statement, and the message must relate to the work-related business, functions or duties of the person behind the address. The sender carries the evidential burden of proving consent.

### Cited Findings
- **Core prohibition.** s 16(1): an unsolicited commercial electronic message with an Australian link must not be sent. s 16(2): the prohibition does not apply if the relevant account-holder consented. The section heading is "Unsolicited commercial electronic messages must not be sent" — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- **Burden of proof.** s 16(5): "A person who wishes to rely on subsection (2), (3) or (4) bears an evidential burden in relation to that matter." Subsection (2) is the consent exception — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- **Publication alone is not enough.** Sch 2 cl 4(1): consent "may not be inferred from the mere fact that the relevant electronic address has been published" — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- **The exception.** Sch 2 cl 4(2) allows consent to be inferred where all of these hold (paraphrased; the fetch tool would not return the full clause verbatim) — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html):
  - the address has been **conspicuously published**;
  - it would be reasonable to assume the publication occurred with the agreement of the account-holder;
  - the address enables the public, or a section of the public, to send messages to a particular **employee, director, officer, partner, office-holder or self-employed individual**;
  - the publication is **not** accompanied by a statement that the account-holder does not want to receive unsolicited commercial electronic messages at that address;
  - the message is **relevant to the work-related business, functions or duties** of that person.
- The ALRC summarises the same rule: consent can be inferred from publication of addresses of employees, directors or officers unless the publication comes with a statement that the account-holder does not want unsolicited commercial messages — [ALRC Report 108, ch 73](https://www.alrc.gov.au/publication/for-your-information-australian-privacy-law-and-practice-alrc-report-108/73-other-telecommunications-privacy-issues/spam-act/)
- **Case law.** In *ACMA v Clarity1* [2006] FCA 410, the Federal Court found the conspicuous-publication defence was not made out where the sender used harvested address lists — [Federal Court, 2006 FCA 410](https://www.judgments.fedcourt.gov.au/judgments/Judgments/fca/single/2006/2006fca0410) (from a search-result summary; the judgment itself was not fetched).
- **ACMA position (from a search-result summary of the ACMA page, which returned 503 when fetched).** ACMA says inferred consent is less reliable than express consent and that the sender bears the burden of proving consent. Inferred consent from a relationship does not extend to unrelated marketing; ACMA's example is a bank selling insurance — [ACMA, Avoid sending spam](https://www.acma.gov.au/Industry/Marketers/Anti-Spam)
- **Express vs inferred, as government business guidance puts it.** Express consent is where "the person knows and accepts that they will receive marketing emails or messages from you". Inferred consent applies where the person has given you their address and it is reasonable to think they would expect marketing. The page says "By law, you must have the customer's permission to send electronic messages before you send them". The page does **not** mention the conspicuous-publication basis — [business.gov.au](https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages)
- **ACMA Statement of Expectations (consent in telemarketing and marketing, June 2024).** ACMA advises against placing contact details on marketing lists or databases without consent. Its example: a website visit or an email to a business is unlikely to be consent to inclusion on a marketing list — [ACMA Statement of Expectations (DOCX)](https://acma.gov.au/sites/default/files/2024-06/ACMA%20-%20Statement%20of%20Expectations%20-%20Use%20of%20consent%20in%20telemarketing%20~%20marketing%20FINAL_0.DOCX) (from a search-result summary; the document was not fetched).

### Inferences
- **Generic info@ / enquiries@ addresses on a provider's website or Google Business Profile.** On the wording of cl 4(2), the address must let the public message "a particular" employee, director, officer, partner, office-holder or self-employed individual. A generic role inbox (info@, admin@, intake@) is not obviously tied to one person. That makes the cl 4 defence **weaker and uncertain** for generic inboxes. The argument that a generic inbox is published for the business's officers and staff as a group is untested in the sources found. The defence is much stronger for:
  - a sole trader whose published address is effectively theirs;
  - a named intake or referrals coordinator whose address is published with their role.
  Treat generic-inbox cold email as **interpretation-uncertain** and flag it for legal review.
- **The relevance test is the main practical control.** An NDIS provider writing to another provider's intake or referrals contact about cross-referrals, or about services that person's clients need, is plausibly related to that person's work-related functions. A general sales pitch to an unrelated role, such as an accounts inbox, is not.
- **Check each source page before sending.** Look for "no unsolicited emails / no marketing" statements on the website contact page, the Google listing and the directory entry. If one is present, cl 4 is unavailable for that address.
- **Scraping is a risk.** Building lists by scraping is a risk factor (see Clarity1). Separately, Part 3 of the Act restricts address-harvesting software and harvested-address lists. I did not fetch Part 3 to quote it (see Gaps). Copying an address by hand from a page where it is conspicuously published is the fact pattern cl 4 contemplates.
- **The Provider Directory dataset.** A third-party provider dataset such as the ~47,848-row Provider Directory is not itself "conspicuous publication" by the account-holder. Consent rests on where *the address* was published with the holder's agreement. Verify it at the provider's own site or listing and record that.

### Gaps
- Could not retrieve current ACMA guidance text on conspicuous publication or B2B (acma.gov.au returned 503). It is unknown whether ACMA has published a current view on generic role addresses (info@).
- No Federal Court authority found that squarely decides whether a generic info@ inbox satisfies cl 4(2).
- Part 3 (address-harvesting software and harvested-address lists, ss 20–22) was not fetched to quote.

---

## 2. Identify requirement (s 17): sender name, contact details, ABN?

### Takeaway
Every commercial email must clearly and accurately identify who **authorised** it and include accurate contact details that stay valid for **at least 30 days** after sending. The Act does not specifically require an ABN.

### Cited Findings
- s 17(1): a commercial electronic message with an Australian link must "clearly and accurately identif[y] the individual or organisation who authorised the sending of the message". It must also include accurate information about how the recipient can readily contact that individual or organisation, and that information must be reasonably likely to be valid for at least 30 days after sending — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- s 17(2)–(3) give exemptions where the sender did not know, and could not reasonably have found out, that the message had an Australian link, and for messages sent by mistake — [same](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- A law-firm summary: identify your business as the sender, and include your business name and contact details — [LegalVision](https://legalvision.com.au/what-are-my-legal-obligations-when-direct-marketing) (from a search-result summary)
- business.gov.au's email-marketing page does not set out name, ABN or contact rules for email. It covers only the SMS Sender ID Register for branded SMS and MMS — [business.gov.au](https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages)

### Inferences
- **What the footer needs.** A compliant footer for H&W would carry:
  - the legal or trading name (The Health & Well-being Hub);
  - at least one working contact method (phone 0433 604 507, the enquiry email, and/or the street address).
- **The ABN.** An ABN is not required by s 17 on the text found. Including it (91 643 237 045) helps "clearly and accurately identify" the organisation, and it fits the trust positioning. It is good practice, not a Spam Act mandate.
- **If a staff member sends from a personal Gmail.** The message must still identify the organisation that authorised it. The organisation, not only the individual, is the authoriser.

### Gaps
- No current ACMA guidance text on identification was retrieved (503).

---

## 3. Unsubscribe requirement (s 18 + Spam Regulations 2021 s 7)

### Takeaway
Every commercial email needs a **functional unsubscribe facility**: a clear and conspicuous statement that the recipient can use an electronic address in the message to unsubscribe. That address must work for at least **30 days**, and requests take effect within **5 business days**. Since 2021 the process must not require any of these:
- a fee;
- a premium service;
- personal information beyond the recipient's address;
- logging in to, or creating, an account.

A reply-to email address can satisfy the Act. A "reply 'no thanks'" line is likely compliant **if** it is clearly and conspicuously worded as an unsubscribe option and the replies are actually actioned.

### Cited Findings
- s 18(1)(c)–(d): the message must include a statement that the recipient may use an electronic address set out in the message to send an unsubscribe message, and the statement must be presented "in a clear and conspicuous manner" — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- s 18(1)(e): the address must be capable of receiving unsubscribe messages "at all times during a period of at least 30 days after the message is sent" — [same](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- **5 business days.** Sch 2 cl 6: withdrawal of consent takes effect "at the end of the period of 5 business days" from when the unsubscribe message was sent or delivered, depending on the message type. A business day is "a day that is not a Saturday, a Sunday or a public holiday" in the relevant place — [same](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- **Spam Regulations 2021, s 7** (the conditions for the unsubscribe address, made for s 18(1)(g)) — [Spam Regulations 2021 (as made)](https://legislation.gov.au/F2021L00285/asmade/2021-03-22/text/original/epub/OEBPS/document_1/document_1.html):
  - (2) must not require use of a premium service;
  - (3) must not cost more than the usual cost of that kind of address, using the same kind of technology the message was received on;
  - (4) must not require a fee or charge to the sender or a related person. There is a carve-out in (5) for carriers and carriage service providers' periodic charges;
  - (6) must not require the recipient to "provide personal information (within the meaning of the Privacy Act 1988) other than the electronic address" to which the message was sent, or to "log in to an existing account, or create a new account".
- business.gov.au restates the rules: unsubscribe instructions must be clear and easy to see; "Remove people from your mailing list no later than 5 working days from them asking you to unsubscribe them"; the unsubscribe option must keep working for at least 30 days; no fee; no extra personal information, login or account creation — [business.gov.au](https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages)
- Clayton Utz (Apr 2025) lists the same elements: clear instructions; acted on within 5 working days; no fee; no more than the usual sending cost; working for at least 30 days; no account creation, login or personal information beyond the recipient's phone number or email address — [Clayton Utz](https://www.claytonutz.com/insights/2025/april/acma-enforcement-action-do-your-marketing-communications-comply-with-the-spam-acts-unsubscribe-rules)
- ACMA's own fact sheet on email and SMS unsubscribe rules (May 2024) exists, but returned 503 when fetched — [ACMA fact sheet PDF](https://acma.gov.au/sites/default/files/2024-05/Fact%20sheet%20-%20email%20and%20SMS%20unsubscribe%20rules.pdf)
- ACMA's Statement of Expectations describes the window as a maximum of 5 business days and asks that requests be acted on as quickly as practicable — [ACMA Statement of Expectations](https://acma.gov.au/sites/default/files/2024-06/ACMA%20-%20Statement%20of%20Expectations%20-%20Use%20of%20consent%20in%20telemarketing%20~%20marketing%20FINAL_0.DOCX) (from a search-result summary)

### Inferences
- **Link or reply-to address.** s 18 requires an "electronic address" to which an unsubscribe message can be sent. A reply-to email address is an electronic address, and so is a web link to an unsubscribe endpoint. Either can satisfy the Act, provided the Regulations s 7 conditions are met (no login, no extra personal information, no fee).
- **"Reply 'no thanks'".** On the text, this is likely acceptable **only if** the statement clearly and conspicuously says that replying will stop further emails. For example: "Don't want more emails from us? Reply 'no thanks' and we'll take you off our list." The risks are:
  - wording that reads as a conversational sign-off rather than an unsubscribe statement (fails "clear and conspicuous");
  - replies that are not monitored or actioned within 5 business days (fails Sch 2 cl 6);
  - insisting on a specific keyword. Any reply expressing a wish to stop should be honoured; requiring an exact phrase is risky.
  This is interpretation, not a confirmed ACMA ruling.
- **"Business days" vs "working days".** The Act says "business days" (Sch 2 cl 6). ACMA and business.gov.au say "working days". These are treated as the same.

### Gaps
- Could not fetch ACMA's 2024 unsubscribe fact sheet to confirm whether ACMA explicitly endorses "reply to unsubscribe" or keyword replies for email.

---

## 4. Follow-up emails: does each one need the same elements?

### Takeaway
Yes, on the structure of the Act. Each email in a sequence is assessed separately. A follow-up that promotes the sender's services is itself a commercial electronic message and needs consent, identification and a working unsubscribe. Any unsubscribe or "no thanks" reply to an earlier email must stop the whole sequence within 5 business days.

### Cited Findings
- ss 16–18 each apply to "a commercial electronic message", with no carve-out for follow-ups in a series — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- ACMA's investigation of the Commonwealth Bank found the bank kept sending commercial messages more than 5 days after unsubscribe requests — [ACMA investigation report, CBA (June 2023)](https://acma.gov.au/sites/default/files/2023-06/Investigation%20report%20-%20Commonwealth%20Bank%20of%20Australia.pdf) (from a search-result summary)
- SpinTel (Nov 2026): $653,400 penalty for "spamming former customers", 99 contraventions in messages sent 9–28 Sep 2025 — [ACMA media release](https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers); [Infringement notice PDF](https://www.acma.gov.au/sites/default/files/2026-11/Infringement%20Notice%20-%20SpinTel%20Pty%20Ltd%20-%20Spam%20Act%202003_Redacted.pdf) (amounts from search snippets; pages returned 503)

### Inferences
- Bump emails such as "just following up" still count. Where the original email was commercial, the follow-up almost certainly is too, because its purpose is to advance the same offer. A one-line bump without a footer is the most common way a compliant first email becomes a non-compliant sequence.
- Consent must still exist at the time of each send. If the recipient adds a "no marketing" statement, or replies asking to stop, later sends lose consent.
- A genuine reply to a question the recipient asked (purely factual, no offer) may fall outside "commercial". This depends on the s 6 definition, which I did not fetch to quote.

### Gaps
- s 6 (definition of commercial electronic message) and the "purely factual" exemption in Sch 1 were not quoted from source.

---

## 5. Record-keeping (proof of where consent came from)

### Takeaway
The Act puts the evidential burden of consent on the sender (s 16(5)). No retrieved source states a specific retention period. In practice the sender needs a record, for each address, of where and when it was conspicuously published and what the page said.

### Cited Findings
- s 16(5): the person relying on consent "bears an evidential burden" — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html)
- business.gov.au: "When you get express consent, you also need to keep a record of who gave permission, when and how." It sets no rule for inferred consent — [business.gov.au](https://business.gov.au/marketing-and-advertising/promoting-your-business-by-email-or-text-messages)
- ACMA states the sender bears the burden of proving consent — [ACMA, Avoid sending spam](https://www.acma.gov.au/Industry/Marketers/Anti-Spam) (from a search-result summary)

### Inferences
- **Record per address for cl 4 consent:**
  - source URL (provider website contact page, Google Business Profile, etc.);
  - date captured;
  - screenshot or archived copy showing the address and showing that there is no "no unsolicited messages" statement;
  - the person or role the address belongs to;
  - why the message is relevant to that role.
- **Log the suppression list too:** unsubscribe and "no thanks" replies with date received and date actioned, to evidence the 5-business-day rule.
- **Where to keep it.** These records are about business contacts, not participants. They would sit in Supabase `referrers` (the lead/referrer table) or a related table, not in git. CLAUDE.md requires that contact details stay out of the repo.

### Gaps
- No ACMA-specified retention period found.

---

## 6. Recent ACMA enforcement (2022–2026) and current penalties

### Takeaway
ACMA is very active on spam. Penalties in 2025–2026 have run from about A$0.6m to about A$4m per matter, mostly by infringement notice, often with enforceable undertakings. Most cases involve consent failures (messaging people who had unsubscribed or never consented) and defective unsubscribe facilities. The Commonwealth penalty unit has been **A$364** since 1 July 2026.

### Cited Findings
- **SpinTel (Nov 2026):** A$653,400 infringement notice, 99 contraventions, messages to former customers sent 9–28 Sep 2025 — [ACMA](https://www.acma.gov.au/articles/2026-11/spintel-pays-653k-penalty-spamming-former-customers); [Infringement notice](https://www.acma.gov.au/sites/default/files/2026-11/Infringement%20Notice%20-%20SpinTel%20Pty%20Ltd%20-%20Spam%20Act%202003_Redacted.pdf) (from search snippets; 503 on fetch)
- **Latitude (notice dated 20 Jan 2026, published Apr 2026):** A$3,960,000 total, "calculated in accordance with the table in subclause 5(1) of Schedule 3 to the Spam Act". ACMA says the breaches occurred more than 2.7 million times — [Latitude infringement notice](https://www.acma.gov.au/sites/default/files/2026-04/Latitude%20-%20Spam%20Infringement%20Notice%20-Redacted.pdf) (from search snippets; 503 on fetch)
- **Betfair (Jul 2025):** A$871,660 infringement notice plus an enforceable undertaking, for spam to VIP customers — [ACMA](https://www.acma.gov.au/articles/2025-07/betfair-pays-871k-vip-customer-spam-breaches)
- **TAB (Jun 2025):** penalised for spamming VIP customers; the URL slug reads "tab-penalised-4-million-spamming-vip-customers". This follows an earlier TAB action that ACMA lists as "TAB pays $2.7m for telemarketing and spam breaches" — [ACMA 2025](https://www.acma.gov.au/articles/2025-06/tab-penalised-4-million-spamming-vip-customers); [ACMA earlier](https://www.acma.gov.au/node/5917) (exact figures not confirmed; snippets were garbled)
- **PointsBet (May 2025):** breached spam and gambling self-exclusion laws — [ACMA](https://www.acma.gov.au/articles/2025-05/pointsbet-breaches-spam-and-gambling-self-exclusion-laws) (amount not retrieved)
- **Telstra (Mar 2025):** A$626,000 infringement notice. About 10.5m SMS were sent, of which more than 10.3m had an unsubscribe process requiring a customer PIN, or full name and date of birth. This breached the no-extra-personal-information rule in Regulations s 7(6). Clayton Utz says A$626,000 was the maximum available by infringement notice for that conduct period. It also says ACMA spam penalties over the previous 18 months exceeded A$16m — [Clayton Utz](https://www.claytonutz.com/insights/2025/april/acma-enforcement-action-do-your-marketing-communications-comply-with-the-spam-acts-unsubscribe-rules); [ACMA](https://www.acma.gov.au/articles/2025-03/telstra-penalised-spam-breaches)
- **Commonwealth Bank (Jun 2023 investigation report):** kept sending commercial messages more than 5 days after unsubscribe requests — [ACMA report](https://acma.gov.au/sites/default/files/2023-06/Investigation%20report%20-%20Commonwealth%20Bank%20of%20Australia.pdf) (penalty amount not retrieved)
- **Civil penalty caps, s 25** (for s 16 contraventions; s 17 and s 18 have parallel caps) — [Spam Act 2003, compilation 10 Mar 2016](https://www.legislation.gov.au/C2004A01214/2016-03-10/2016-03-10/text/original/epub/OEBPS/document_1/document_1.html):
  - body corporate, no prior civil penalty order: 100 penalty units per contravention, capped at 2,000 for two or more contraventions on the same day;
  - body corporate, with a prior order: 500 per contravention, capped at 10,000 per day;
  - individual, no prior order: 20 per contravention, capped at 400 per day;
  - individual, with a prior order: 100 per contravention, capped at 2,000 per day.
- **Penalty unit:** A$364 for conduct on or after 1 July 2026 (Crimes (Amount of a Penalty Unit) Instrument 2026); A$330 for 7 Nov 2024 – 30 Jun 2026. Indexed every third 1 July — [Instrument F2026N00424](https://www.legislation.gov.au/F2026N00424/asmade/2026-06-16/text/original/pdf); [ASIC](https://asic.gov.au/about-asic/asic-investigations-and-enforcement/fines-and-penalties/); [CPA Australia](https://www.cpaaustralia.com.au/taxnews/2-july-2026)

### Inferences
- **Court-ordered exposure, worked example.** For a first-offence body corporate under s 25 as compiled in 2016, at A$364 per unit:
  - about **A$36,400 per contravention**;
  - capped at about **A$728,000 per day** for multiple contraventions on one day;
  - with a prior record, A$182,000 per contravention and A$3.64m per day.
  Each email is potentially a separate contravention.
- **Infringement-notice amounts appear to have risen.** Latitude's A$3.96m notice equals 12,000 penalty units at A$330, which exceeds the cap implied by Telstra's A$626,000 (about 2,000 units at A$313). This suggests the Schedule 3 infringement-notice amounts were raised by an amendment I could not locate, or that the table works differently than assumed. **Unverified — check the current compilation.**
- **Sector relevance.** None of the cases found involve small B2B senders or NDIS providers. ACMA's enforcement pattern targets large consumer senders. A small provider's realistic exposure is complaints leading to ACMA warnings or formal warnings, and reputational damage in a small referral network. That said, the per-message penalty structure applies regardless of size.

### Gaps
- Could not fetch the ACMA enforcement listing (503). This list is drawn from search results and is not complete for 2022–2024 (e.g., Kogan, Mycar, Doordash, Optus, Commonwealth Bank amounts not confirmed).
- Whether the s 25 caps or the Schedule 3 infringement-notice table were amended after 2016 could not be confirmed (see the Latitude figure).
- No enforcement action found specifically about cold B2B email or the conspicuous-publication defence since Clarity1 (2006).

---

## 7. Interaction with the Privacy Act / APP 7 for business contact details

### Takeaway
APP 7 (direct marketing) does **not** apply to the extent the Spam Act applies (APP 7.8). For email, the Spam Act governs consent, identification and unsubscribe. The Privacy Act still matters for how contact details are collected, stored and used (other APPs), if the business is an APP entity. Health service providers are APP entities regardless of turnover.

### Cited Findings
- The OAIC says APP 7 does not apply to the extent that the Do Not Call Register Act 2006, the Spam Act 2003 or other prescribed legislation apply (APP 7.8). APP 7 still applies to acts or practices exempt from those Acts — [OAIC APP Guidelines ch 7](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-7-app-7-direct-marketing) (from a search-result summary; 403 on fetch)
- Where APP 7 does not apply, APP entities must still comply with other APPs, e.g., APP 6 (use and disclosure) — [OAIC direct marketing guidance](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/organisations/direct-marketing) (from a search-result summary)
- The Spam Regulations 2021 s 7(6) cross-refers to "personal information (within the meaning of the Privacy Act 1988)", so unsubscribe processes must not collect personal information beyond the address — [Spam Regulations 2021](https://legislation.gov.au/F2021L00285/asmade/2021-03-22/text/original/epub/OEBPS/document_1/document_1.html)

### Inferences
- **Business contact details are personal information.** A named individual's work email (jane.smith@provider.com.au) is personal information under the Privacy Act, because it identifies an individual. A pure generic inbox (info@) is less clearly so.
- **H&W is likely an APP entity.** As a registered NDIS and allied health provider, it very likely provides a "health service" and holds health information. That would make it an APP entity regardless of the A$3m small-business threshold. This rests on the Privacy Act's health-service-provider rule, which I did not fetch here. If so, collecting and storing outreach contacts should be:
  - covered by its privacy policy (APP 1 / APP 5 notice on collection);
  - used only for the stated purpose (APP 6).
- **Practical effect.** For cold email, Spam Act compliance is the main test. Privacy Act compliance is about the contact list itself: how it was collected, a notice, security, and honouring requests.

### Gaps
- Could not retrieve current OAIC text (403) to confirm paragraph numbers, the OAIC position on business contact details as personal information, or any changes from the Privacy and Other Legislation Amendment Act 2024 that affect direct marketing.
- Did not confirm the health-service-provider exception to the small-business exemption from a primary source in this session.
