title: Risk, Rules and the Law
subtitle: A risk register, a one-binder security plan, and what US law expects
short: Risk, rules and law
---
Two weeks after New Year's Eve, the Rahman kitchen table finally looked normal again. The laptop had been rebuilt, the client files were back from the backup, the IC3 report was filed, and Mom had spent a long afternoon with Sami on one hard question: did anyone's personal information leave the laptop, and who had to be told?

On Saturday morning Mom put a fat green binder on the table. "My household budget binder. Twenty years of rules: who pays what, where the receipts go, what we never buy on credit." She tapped it. "I want the same thing for my business. Written rules. Not fifty pages of legal English. Rules I can actually follow."

Maya's phone buzzed. A text from Ms. Carter: *Can your cousin help the team too? I want written rules for the website and the Instagram before the spring fundraiser.*

Sami laughed. "Two binders, then. What you both want is a **security policy**. But before we write a single rule, we answer one question: which dangers are biggest? You can't spend the same money and time on every risk. First we measure the risks, then we write the rules, and at the end we look at what the law says."

## Risk, one more time

In [Chapter 1](01-what-is-security.html) you learned four words: an **asset** (what you protect), a **threat** (who or what could cause harm), a **vulnerability** (the gap harm gets through) and **risk**.

> Risk answers one question: "How likely is something bad, and how bad would it be?" A leaky roof is likely to drip in a storm. If there's an empty bucket under it, the damage is small. If there's a box of tax records under it, the damage is big.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**Risk ≈ likelihood × impact**

**Likelihood**: how probable the event is. **Impact**: how much harm it would do, in money, reputation, time or legal trouble.

A small business doesn't need precise math. Score each from 1 to 3 (1 = low, 2 = medium, 3 = high) and multiply. Every risk gets a score between 1 and 9.
</div>

## Four steps of risk management

**Risk management** sounds heavy, but it's four simple jobs that repeat in a loop:

1. **Identify**: what could go wrong? Go asset by asset and list it.
2. **Assess**: how likely is each one, and how bad?
3. **Treat**: decide what to do about each one.
4. **Monitor**: businesses change and threats change. Look again at least once a year, and after any incident.

At step 3 there are only four choices. Mom listened and said, "That's just household budgeting!"

| Choice | What it means | Mom's example |
|---|---|---|
| **Avoid** | Stop doing the thing that creates the risk | Uninstall the old remote-access tool completely. Not needed, not kept |
| **Reduce** (mitigate) | Add controls that lower likelihood or impact | MFA on every account, backups, updates |
| **Transfer** | Shift some of the cost to someone else | Cyber insurance; letting the payment processor handle card numbers |
| **Accept** | The fix costs more than the harm, so live with it, on purpose | An hour without internet on a quiet day |

<div class="box warn" markdown="1">
<span class="t">Careful</span>

"Accepting" a risk is not the same as ignoring it. Accepting means someone did the math and wrote the decision down. Closing your eyes is not acceptance, it's neglect. And transfer never moves all of the responsibility: insurance can pay for a cleanup, but if the policy required MFA and you didn't have it, the insurer may push back on the claim, and your clients' trust is still yours to lose.
</div>

<figure>
<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<text x="300" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">Risk heat map: likelihood × impact</text>
<rect x="150" y="40" width="130" height="80" fill="#c0561f" fill-opacity="0.15" stroke="#5b6b67"/>
<rect x="280" y="40" width="130" height="80" fill="#c0561f" fill-opacity="0.35" stroke="#5b6b67"/>
<rect x="410" y="40" width="130" height="80" fill="#c0561f" fill-opacity="0.6" stroke="#5b6b67"/>
<rect x="150" y="120" width="130" height="80" fill="#2e8b57" fill-opacity="0.15" stroke="#5b6b67"/>
<rect x="280" y="120" width="130" height="80" fill="#c0561f" fill-opacity="0.15" stroke="#5b6b67"/>
<rect x="410" y="120" width="130" height="80" fill="#c0561f" fill-opacity="0.35" stroke="#5b6b67"/>
<rect x="150" y="200" width="130" height="80" fill="#2e8b57" fill-opacity="0.15" stroke="#5b6b67"/>
<rect x="280" y="200" width="130" height="80" fill="#2e8b57" fill-opacity="0.15" stroke="#5b6b67"/>
<rect x="410" y="200" width="130" height="80" fill="#c0561f" fill-opacity="0.15" stroke="#5b6b67"/>
<g text-anchor="middle" fill="#1f2d2b" font-weight="700">
<text x="215" y="85">3</text><text x="345" y="85">6</text><text x="475" y="78">9</text>
<text x="215" y="165">2</text><text x="345" y="165">4</text><text x="475" y="165">6</text>
<text x="215" y="245">1</text><text x="345" y="245">2</text><text x="475" y="245">3</text>
</g>
<text x="475" y="100" text-anchor="middle" fill="#1f2d2b" font-size="11">Handle first</text>
<text x="215" y="265" text-anchor="middle" fill="#2e8b57" font-size="11">Often acceptable</text>
<g text-anchor="end" fill="#5b6b67">
<text x="140" y="85">High (3)</text><text x="140" y="165">Medium (2)</text><text x="140" y="245">Low (1)</text>
</g>
<g text-anchor="middle" fill="#5b6b67">
<text x="215" y="300">Low (1)</text><text x="345" y="300">Medium (2)</text><text x="475" y="300">High (3)</text>
<text x="345" y="322">Impact</text>
</g>
<text x="28" y="160" fill="#5b6b67" text-anchor="middle" transform="rotate(-90 28 160)">Likelihood</text>
</svg>
<figcaption>Multiply likelihood by impact to get a risk score. Handle the top-right squares first; the bottom-left ones can often be accepted.</figcaption>
</figure>

## Mom's risk register

Sami drew a grid on an empty page of the green binder. Big organizations call this a **risk register**: a list of every risk, with scores, a decision and an owner. Mom thought back over the last few months, from the fake fraud-department call to the ransomware night, and they filled it in together. (The scores are the story's: Mom's own judgment for her own business.)

| Risk | Likelihood | Impact | Score | Treatment | Owner |
|---|---|---|---|---|---|
| A fake "we changed our bank details" email makes Mom pay the wrong account (BEC) | 3 | 3 | 9 | Reduce: call-back rule for every payment change, using a number already on file | Mom |
| Phishing takes over Mom's Gmail | 2 | 3 | 6 | Reduce: passkey or security key, password manager | Mom |
| Ransomware again | 2 | 3 | 6 | Avoid and reduce: no remote-access tools left installed, 3-2-1 backups with an offline copy, updates, a standard (non-admin) daily account | Mom, Sami |
| Laptop stolen from the car or a coffee shop | 2 | 3 | 6 | Reduce: full-disk encryption (BitLocker), automatic screen lock | Mom |
| Clients email tax forms with Social Security numbers as plain attachments | 3 | 2 | 6 | Reduce: a secure upload portal; delete attachments from email after saving | Mom |
| Ayaan "borrows" the work laptop for games | 2 | 2 | 4 | Avoid: the work laptop is work-only | Mom, Ayaan |
| Internet outage on a deadline day | 2 | 1 | 2 | Accept: phone hotspot as backup | Mom |

Mom stared at the top row for a while. "The biggest danger isn't some genius hacker. It's an email that looks like it's from Mrs. Alvarez's bakery."

"Most of the time, attackers don't need genius," Sami said. "A believable message and a little time pressure are enough. That's why the top rows get your money and attention first."

Ms. Carter's list for the team looked familiar: an Instagram takeover (score 9), an outdated plugin, the parent list sent to the printer, and one risk nobody had thought of: **graduating seniors who keep admin access**.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Ayaan says, "Mom, just buy one of those expensive firewall boxes and you're done." Looking at the risk register, what would you tell her?

<details markdown="1"><summary>Show answer</summary>

The top risks on the register (payment-redirect email, Gmail phishing, ransomware through a forgotten tool, a stolen laptop) are mostly about habits, account security, encryption and backups. An expensive firewall stops few of them: if Mom types her password into a fake page herself, or pays a fake invoice, the firewall has nothing to block. The same money buys two security keys, an external backup drive, and an evening of practice spotting fakes, which lowers far more risk. That's the whole point of a register: it shows where each dollar does the most good.
</details>
</div>

## The binder: rules a one-person business can live with

"A policy," Sami said, "is a rule everybody knows, follows, and knows the consequences of. A bank's policies run hundreds of pages. Yours should fit each rule on one page, in sentences Ayaan could follow."

Ayaan looked up from his console. "Why me?"

Everyone laughed.

A good policy usually says: why the rule exists, who it applies to, what to do and not do, and whom to tell. Sami helped Mom write five pages.

### Page 1: Using the work laptop (acceptable use)

This is called an **acceptable use policy**: how the business's devices and accounts may be used.

> **The work laptop and work accounts are for the business only.**
> - Nobody else uses the work laptop. Not for homework, not for games.
> - No new software without a reason, and never "free" cracked versions. Lock the screen when you step away (`Windows + L`).
> - Remote tech support only in a session Mom starts herself, with a known company. The tool gets uninstalled the same day.
> - If something looks wrong, say so right away. Even if you clicked the link. Nobody gets yelled at.

Mom frowned at the last line. "Why no yelling? If you make a mistake, you should hear about it."

Sami shook her head. "That's the biggest lesson from my SOC. Where admitting a mistake gets you punished, people hide mistakes, and hidden mistakes grow. If Leo had told us the day he installed that cracked video editor, we could have reset the team's passwords before anyone logged in from abroad."

### Page 2: Passwords and logins

> - A unique, long passphrase for every account, kept in the password manager.
> - MFA on Gmail, the accounting software, the bank and the client portal. Passkeys or a security key where possible.
> - Never read a code to anyone who calls, whoever they say they are.
> - When someone stops working with you, remove their access that day and change any shared passwords.

That last rule is called **offboarding**, and small organizations forget it most. Ms. Carter put it at the top of the team's binder: every June, graduating seniors lose admin access to the team's accounts, and every account keeps at least two adult admins.

### Page 3: The money rule

> - Any change to where money goes (new bank details, new payee, "urgent" wire) is verified by phone, using a number already on file. Never the number in the email.
> - No payment change is made the same day it's requested.

This single page answers the score-9 risk at the top of the register.

### Pages 4 and 5: Backups, and when something goes wrong

> - Client files back up to the cloud every night; every Friday a full backup goes to an external drive that is then unplugged.
> - Once a month, restore one file and check that it opens. A backup you've never restored is a hope, not a backup.
> - If something goes wrong: unplug from the network, wipe nothing, call Sami, the bank (number on the card) and the insurer, and start a timeline.

That's [Chapter 11](11-cloud.html) and [Chapter 13](13-incident.html) on two short pages. Later in this chapter you'll see why, for Mom's kind of business, these pages are more than a good idea.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**Policy, standard and procedure** are three layers:

- **Policy**: what must happen, and why. "Every account has MFA."
- **Standard**: the exact level required. "MFA means a passkey, security key or authenticator app. Text-message codes only as a fallback."
- **Procedure**: step by step, how. "To turn on a passkey in Gmail: 1, 2, 3..."

In a tiny business, all three can share one page. In a big organization they are separate documents.
</div>

## Rules aren't enough: awareness

When the binder was done, Mom said, "Now everybody signs it."

Sami smiled. "Signing is good. But once a binder goes on a shelf, nobody remembers it after three months. Rules have to become habits."

That's called **security awareness**. The team picked three habits: ten minutes at the first meeting of each month on whatever scam is going around; a shared "creep sheet" (Jess named it) where anyone logs a weird text, call or DM; and praise out loud, with pizza from Ms. Carter for the month's best "phish catcher." Big organizations also send their own fake phishing emails to test staff, called **phishing simulations**, always with the organization's permission and to teach, never to shame.

## Personal data: treat it like something borrowed

The fundraiser site now held a few hundred buyers' names, emails and addresses (the number is the story's). Jess asked, "Is that list an asset?"

"An asset, and a liability," Sami said. "People gave you their address so you could ship a T-shirt. It's borrowed, not yours. Use it only for what they gave it for. And the more you collect, the more it hurts when it leaks."

This is **privacy** and **data protection**. For a small team or business, the core ideas are simple:

| Principle | Meaning | What they did |
|---|---|---|
| **Collect less** (data minimization) | Take only what the task needs | The order form dropped "birthday". Mom stopped asking for ID copies she didn't need |
| **Keep less** | Don't hold it longer than needed | Shipping addresses deleted a few months after delivery |
| **Use it only for its purpose** | Use data for the reason it was given | Parent emails are never shared with sponsors |
| **Ask first** | Get permission for marketing | A newsletter checkbox on the order form, not pre-checked |
| **Protect it** | Only people who need it can see it | The order sheet is shared with named people, "anyone with the link" turned off |
| **Speak up if it leaks** | Don't hide incidents | The binder says who gets notified and when |

Mom said, "So data I don't have can't be stolen."

"Exactly. It's the cheapest security there is." For more, see [Deep dive: privacy](t-12-privacy.html).

## Frameworks at a glance

Big organizations don't invent all their rules. They follow well-known **frameworks** that work like complete checklists. Sami's bank uses several. Mom doesn't need them yet, but the names show up in job ads constantly.

| Name | What it is | Who uses it |
|---|---|---|
| **NIST Cybersecurity Framework (CSF) 2.0** | Free US framework from NIST, released February 2024. Six functions: Govern, Identify, Protect, Detect, Respond, Recover. Has quick-start guides for small businesses | Any size, any sector |
| **ISO/IEC 27001:2022** | International standard for an information security management system. An organization can be audited and certified | Banks, IT firms, companies with international clients |
| **CIS Controls v8.1** | 18 prioritized controls from the Center for Internet Security. "Implementation Group 1" (56 safeguards) is the essential-hygiene starting set | Small and mid-size organizations, and up |
| **PCI DSS v4.0.1** | Security standard for anyone who stores, processes or transmits payment card data | Merchants, payment processors, banks |
| **SOC 2** | An independent auditor's report on a service company's security controls, based on the AICPA's Trust Services Criteria | Cloud and software vendors show it to customers |

Jess asked, "Our site takes credit cards for T-shirts. Does PCI DSS apply to us?"

"It applies to anyone who accepts cards," Sami said. "But the smartest move is never letting card numbers touch your own server. Your site sends buyers to the payment processor's own checkout form, so the card number goes straight to them. Your share of the work shrinks a lot. That's risk transfer again." How much stays with the team depends on the processor's agreement; Ms. Carter asked the processor which yearly self-assessment form applied to them.

### Third parties: your risk includes their risk

"Every company you hand data or access to becomes part of your risk," Sami said. This is **third-party** or **vendor risk**. In 2013, attackers reached Target's network using credentials stolen from an HVAC vendor. Mom's own ransomware came in through a tool a tech-support person had left behind.

Mom's vendors include the accounting software, the email provider and the client portal; the team's include the web host, the plugins, the payment processor and the T-shirt printer who gets the parent list. For each, ask: what data or access do they get? Do they use MFA and encryption, and can they show a SOC 2 report or similar? Will they tell us fast if they're breached? How do we cut their access and get our data deleted when we part ways?

For a deeper way to find where risk hides, see [Deep dive: threat modeling](t-11-threat-model.html).

## What US law says

That evening Ayaan asked the question everyone had been thinking. "The people who locked Mom's laptop and stole the team's Instagram: can they go to jail? What does the law say?"

Sami answered carefully. "First: I'm not a lawyer, and laws change. What I'll give you is the big picture. Before any real decision, check the official text and talk to a lawyer."

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

This section describes US federal law and Ohio law as checked in December 2026. It is a simplified overview for learning, **not legal advice**. Laws, rules and their interpretation change, and details depend on the facts. Read the official text (for example, the US Code at uscode.house.gov, the Ohio Revised Code at codes.ohio.gov, and guidance at ftc.gov) and ask a licensed attorney about your own situation.
</div>

### Breaking in is a crime: the CFAA and state laws

The main federal hacking law is the **Computer Fraud and Abuse Act (CFAA)**, at 18 U.S.C. § 1030. Among other things, it makes it a crime to intentionally access a computer "without authorization," or to "exceed authorized access," and obtain information. "Protected computer" covers essentially any computer used in or affecting interstate commerce, which in practice means almost any computer on the internet. The CFAA also lets victims who suffer certain kinds of damage or loss sue in civil court.

In 2021, in *Van Buren v. United States*, the Supreme Court read "exceeds authorized access" narrowly: it is about entering parts of a system that are off-limits to you, not about misusing information you were allowed to see. In 2022 the Department of Justice also told federal prosecutors not to charge good-faith security research. Neither of these is a free pass. Guessing someone's password, using stolen credentials, or poking at a site's admin page "just to look" can still be a crime.

States have their own laws too. Ohio's criminal code, for example, makes it a crime to knowingly access a computer, system or network, including by "hacking," without the owner's consent or beyond what the owner allowed (Ohio Revised Code 2913.04).

So the people behind Mom's ransomware and the Instagram takeover committed crimes. And someone who breaks into a system with "good intentions" may be committing one too. Being under 18 does not make it legal. This will matter a lot in the next chapter.

### When data leaks: breach notification laws

All 50 states, plus DC, Guam, Puerto Rico and the US Virgin Islands, have laws requiring businesses to notify people when certain personal information is exposed in a breach. The details differ by state, and what matters is usually **where the affected people live**, not where the business is. Mom's clients are mostly in Ohio, but one moved to Indiana, so Indiana's law could matter for that client.

**Ohio's law** (Ohio Revised Code 1349.19) applies to businesses that operate in Ohio and own or license computerized personal information of Ohio residents. In simplified form:

- "Personal information" means a name together with a Social Security number, a driver's license or state ID number, or a financial account or card number with the code or password that unlocks it.
- A "breach" means someone unauthorized accessed **and acquired** that data, in a way that causes, or is reasonably believed to cause, a material risk of identity theft or other fraud.
- Data that is **encrypted** or redacted so it's unreadable is not "personal information" under this law. That's one more reason for BitLocker.
- Notice must go out as quickly as possible, and no later than **45 days** after discovery (law enforcement can ask for a delay).
- If more than 1,000 Ohio residents are notified, the business must also tell the nationwide consumer reporting agencies.
- The Ohio Attorney General enforces it.

<figure>
<svg viewBox="0 0 600 425" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="ah14" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f2d2b"/></marker></defs>
<text x="300" y="24" text-anchor="middle" fill="#1f2d2b" font-weight="700">Do we have to notify? (Ohio, simplified)</text>
<rect x="20" y="40" width="330" height="60" rx="6" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="185" y="64" text-anchor="middle" fill="#1f2d2b">Did someone unauthorized access AND</text>
<text x="185" y="82" text-anchor="middle" fill="#1f2d2b">take computerized personal data?</text>
<rect x="20" y="140" width="330" height="60" rx="6" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="185" y="160" text-anchor="middle" fill="#1f2d2b">Name plus SSN, license number, or</text>
<text x="185" y="176" text-anchor="middle" fill="#1f2d2b">account number with its code?</text>
<text x="185" y="192" text-anchor="middle" fill="#1f2d2b">And unencrypted?</text>
<rect x="20" y="240" width="330" height="60" rx="6" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="185" y="264" text-anchor="middle" fill="#1f2d2b">Does it create a material risk of</text>
<text x="185" y="282" text-anchor="middle" fill="#1f2d2b">identity theft or other fraud?</text>
<rect x="395" y="40" width="190" height="60" rx="6" fill="#f3effa" stroke="#7b5cc4"/>
<text x="490" y="60" text-anchor="middle" fill="#1f2d2b" font-size="12">Not a breach under</text>
<text x="490" y="75" text-anchor="middle" fill="#1f2d2b" font-size="12">this law. Still write</text>
<text x="490" y="90" text-anchor="middle" fill="#1f2d2b" font-size="12">down what happened.</text>
<rect x="395" y="140" width="190" height="60" rx="6" fill="#f3effa" stroke="#7b5cc4"/>
<text x="490" y="160" text-anchor="middle" fill="#1f2d2b" font-size="12">Not covered by this</text>
<text x="490" y="175" text-anchor="middle" fill="#1f2d2b" font-size="12">law. Check other laws</text>
<text x="490" y="190" text-anchor="middle" fill="#1f2d2b" font-size="12">and your contracts.</text>
<rect x="395" y="240" width="190" height="60" rx="6" fill="#f3effa" stroke="#7b5cc4"/>
<text x="490" y="260" text-anchor="middle" fill="#1f2d2b" font-size="12">No notice under this</text>
<text x="490" y="275" text-anchor="middle" fill="#1f2d2b" font-size="12">law. Record why you</text>
<text x="490" y="290" text-anchor="middle" fill="#1f2d2b" font-size="12">decided that.</text>
<rect x="20" y="340" width="565" height="56" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="302" y="363" text-anchor="middle" fill="#1f2d2b">Notify affected Ohio residents within 45 days of discovery.</text>
<text x="302" y="382" text-anchor="middle" fill="#1f2d2b">Over 1,000 people: also tell the nationwide credit bureaus.</text>
<g stroke="#1f2d2b" stroke-width="1.6" fill="none">
<line x1="350" y1="70" x2="393" y2="70" marker-end="url(#ah14)"/>
<line x1="350" y1="170" x2="393" y2="170" marker-end="url(#ah14)"/>
<line x1="350" y1="270" x2="393" y2="270" marker-end="url(#ah14)"/>
<line x1="185" y1="100" x2="185" y2="138" marker-end="url(#ah14)"/>
<line x1="185" y1="200" x2="185" y2="238" marker-end="url(#ah14)"/>
<line x1="185" y1="300" x2="185" y2="338" marker-end="url(#ah14)"/>
</g>
<g font-size="12" font-weight="700">
<text x="358" y="62" fill="#7b5cc4">No</text><text x="358" y="162" fill="#7b5cc4">No</text><text x="358" y="262" fill="#7b5cc4">No</text>
<text x="193" y="124" fill="#c0561f">Yes</text><text x="193" y="224" fill="#c0561f">Yes</text><text x="193" y="324" fill="#c0561f">Yes</text>
</g>
<text x="300" y="417" text-anchor="middle" fill="#5b6b67" font-size="11">Simplified from Ohio Revised Code 1349.19. Other states differ. Not legal advice.</text>
</svg>
<figcaption>A simplified walk through Ohio's breach-notification law. Real cases need a lawyer, and people in other states are covered by their own state's law.</figcaption>
</figure>

### Ohio's Data Protection Act: a reward for doing it right

Ohio went a step further. Its **Data Protection Act** (Ohio Revised Code Chapter 1354, in effect since November 2018) offers a business an **affirmative defense**: if it is sued in an Ohio tort case claiming its weak security caused a data breach, it can argue it had a **written cybersecurity program** that **reasonably conforms to a recognized framework**. The law lists frameworks such as the NIST Cybersecurity Framework, CIS Controls and the ISO/IEC 27000 family; PCI DSS counts only together with one of those; businesses already regulated under laws like GLBA or HIPAA can point to those rules. The program is judged by the business's size and resources, so a one-person office isn't expected to look like a bank.

It's a defense in court, not immunity. It doesn't excuse breach notices or anything else the law requires. But it shows why Mom's green binder, written to match a framework, is worth the effort.

### Mom's business and the FTC Safeguards Rule

Here's a surprise for many small offices. A federal law called the Gramm-Leach-Bliley Act (GLBA) covers "financial institutions," and the FTC's **Safeguards Rule** that carries it out defines them by what they do, not by what they call themselves. The rule's own examples include "an accountant or other tax preparation service that is in the business of completing income tax returns."

Mom keeps books all year, and every spring she also prepares income tax returns for some of her clients. That tax work is exactly what the example describes. Whether bookkeeping alone would be covered depends on the services, which is a question for a lawyer or accountant, so Mom planned as if the rule applies. The IRS says the same thing to tax and accounting professionals: they need a written information security plan, and it publishes a free sample (Publication 5708).

The rule asks for a **written information security program**: a "Qualified Individual" in charge (for Mom, herself), a written risk assessment (the register above), access controls, encryption and MFA for customer information, training, oversight of service providers, and a written incident response plan. Since May 2024, a business must also notify the FTC within 30 days of discovering a security event involving the unencrypted information of at least 500 consumers. Businesses with customer information on fewer than 5,000 consumers are exempt from some requirements, but not from having a program.

Mom closed the binder slowly. "So this isn't just a good habit. For my tax clients, it's expected."

### COPPA, CAN-SPAM, and the missing federal privacy law

**COPPA**, the Children's Online Privacy Protection Act, protects children **under 13**. Websites, apps and online services directed at kids under 13, or that know they're collecting a young child's personal information, must get verifiable parental consent first and protect what they collect. The FTC updated the COPPA Rule in 2025, with most changes required by April 2026. That's why Ayaan, who is 12, keeps hitting age checks, and why lying about his age to get past them is a bad idea. For the team: if they ever build a sign-up page for a robotics day camp for younger kids, the information should come from parents.

**CAN-SPAM** sets rules for commercial email, including business-to-business email. When the team emails donors about the spring T-shirt sale, the message needs honest "From" and subject lines, has to identify itself as an ad, include a valid postal address, and offer a working opt-out that is honored within 10 business days. The FTC lists penalties of up to $53,088 per violating email.

Finally, the US has **no single comprehensive federal privacy law** like Europe's GDPR. Instead it has laws for specific sectors (GLBA for financial data, HIPAA for health care, COPPA for young children, FERPA for school records) plus state laws. As of late 2026, about two dozen states, starting with California, have comprehensive consumer privacy laws; counts differ slightly depending on what is included. Most of them apply only to businesses above certain size or data thresholds. Ohio has seen privacy bills proposed, but none had become law when this was written.

## Where to report in the US

On the ransomware night, Mom hadn't known where to start. Sami wrote a list for the binder:

| Where | When |
|---|---|
| **911 or local police** | Immediate danger, threats or extortion; a police report also helps with banks and insurers |
| **FBI's IC3** ([ic3.gov](https://www.ic3.gov)) | Cyber-enabled crime and fraud: ransomware, BEC, scams. File even if you're unsure it qualifies |
| **FTC: ReportFraud.ftc.gov** | Scams and fraud, so patterns can be tracked |
| **FTC: IdentityTheft.gov** | If someone uses your identity; it builds a recovery plan |
| **CISA** (cisa.gov/report, 24/7 at 888-282-0870) | Cyber incidents, phishing and vulnerabilities, especially for organizations |
| **The platform involved** | Instagram, Gmail, Venmo, the bank: use the official app or the number on your card, never one from a message |
| **Ohio Attorney General** | Consumer complaints and identity-theft help for Ohio residents |

<div class="box local" markdown="1">
<span class="t">Outside the US</span>

Most countries have their own cybercrime reporting portal, police cyber unit and data-protection law; look them up on your government's official website. (Readers in Bangladesh: switch to the Bangla version for local help lines and laws.)
</div>

### Gather evidence before you report

Bring **screenshots** that show the URL and the date and time; the scammer's profile link, phone number or email; any **transaction IDs**, dates and amounts; and a **timeline** of what happened. The timeline from the ransomware night went straight into Mom's IC3 report. Don't wipe the original device or files, and don't send angry messages to the scammer: that only warns them to delete things.

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Contact details change: check the official website before you report. And watch for **recovery scams**: after people report a loss, fraudsters sometimes call pretending to be the FBI, a lawyer or a "fund recovery" service, offering to get the money back for a fee. Real agencies don't charge you to investigate. If someone calls you first and asks for money or codes, hang up.
</div>

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

Make a one-page rule book for your family or a small club.

1. List five assets (a parent's banking app, family photos, your Gmail, the club's Instagram).
2. Write one risk for each, score likelihood and impact from 1 to 3, and multiply.
3. For the two highest scores, write one rule each that the youngest person at home can follow.
4. At the bottom, write whom to call and where to report, checked on official websites. Review it in six months.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Jess suggests, "Let's send birthday shout-outs to everyone who bought a T-shirt. Can we put the birthday field back on the order form?" What should the team's new rules say?

<details markdown="1"><summary>Show answer</summary>

A birthday isn't needed to ship a T-shirt, so "collect less" removed it. If the team wants it back, at least three things should happen: make the field optional, say clearly why it's being asked (birthday messages), and only use it for that. Some buyers may be kids, and if any are under 13 COPPA questions come up, so ask parents. Even better: ask only for month and day, never the year. Less data still does the job, and a leak would hurt less.
</details>
</div>

<quiz>
Q: One of Mom's risks has likelihood 2 and impact 3. What is its risk score?
- 5
+ 6
- 1
- 9
Why: Risk ≈ likelihood × impact, so 2 × 3 = 6. Higher scores get handled first.

Q: Mom uninstalls the old remote-access tool completely. Which risk treatment is that?
+ Avoid
- Transfer
- Accept
- None of these
Why: The thing that created the risk is gone, so the risk no longer exists. That's avoidance.

Q: Under Ohio's breach-notification law, which of these is most likely to require notifying people?
- An intruder saw a list of T-shirt sizes
- A fully encrypted laptop was stolen, but the key was not
+ An intruder copied unencrypted client names with Social Security numbers
- Someone downloaded the team's public photo
Why: Ohio's law covers a name plus items like an SSN, unencrypted, acquired by someone unauthorized, when it creates a material risk of identity theft or fraud. Encrypted data and public information don't trigger it.

Q: What does Ohio's Data Protection Act offer a business?
- Immunity from all lawsuits and from breach notices
- A free government security audit
- Permission to skip notifying customers
+ A possible defense in certain data-breach lawsuits, if it follows a written program that reasonably conforms to a recognized framework
Why: It's an affirmative defense in Ohio tort cases, not immunity, and it doesn't change notification duties.

Q: Leo says, "I only logged into the rival team's website admin page to look around. I didn't change anything, and I'm 16." What's true?
- It's legal because nothing was damaged
+ It can still be a crime: accessing a system without authorization is illegal even "just to look," and minors aren't exempt
- It's legal because he's under 18
- It's legal as long as he reports it afterward
Why: The CFAA and state laws like Ohio's make unauthorized access itself a crime. Intent to "just look," or being a teenager, doesn't make it authorized.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **Risk ≈ likelihood × impact.** For a small business, scoring 1 to 3 is enough.
- Risk management: identify, assess, treat, monitor. Four treatments: **avoid, reduce, transfer, accept** (accepting means deciding on purpose, in writing).
- A **risk register** shows where money and time do the most good.
- A **policy** is a rule everyone knows: acceptable use, passwords, money changes, backups, incidents. Short and practical gets followed. **Offboarding** is the rule most often forgotten.
- **Awareness** turns rules into habits: regular short talks, no blame for reporting mistakes, praise for spotting phish.
- Personal data is borrowed: **collect less, keep less, protect it**.
- Frameworks: **NIST CSF 2.0, ISO/IEC 27001:2022, CIS Controls v8.1, PCI DSS v4.0.1, SOC 2**. Your vendors' risk is your risk.
- US law: the **CFAA** and state laws make unauthorized access a crime; all states have **breach-notification** laws (Ohio: 45 days); Ohio's **Data Protection Act** rewards framework-based programs; the **FTC Safeguards Rule** covers tax preparers; **COPPA** protects kids under 13; **CAN-SPAM** governs marketing email; no single federal privacy law, about two dozen state laws.
- Report to **IC3**, the **FTC**, **CISA**, police and the platform. Gather evidence first. Not legal advice: check official sources.
</div>

<p class="cliff">It was late. Mom closed the green binder, and Ms. Carter's binder sat next to it. "The rules are written," Mom said. "But how do I know the locks actually work? A burglar won't send me a warning first." Maya looked at Sami. Sami was already scrolling through her contacts. "I have a friend, Marcus. Thinking like a burglar is his job. Now let's see how an attacker thinks. With permission."</p>
