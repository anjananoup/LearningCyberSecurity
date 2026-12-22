title: Threat Modeling: Finding Trouble Before It Finds You
subtitle: Four questions, one drawing and STRIDE to find the weak spots in a system
short: Threat modeling
from: 1,14
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

You only need [Chapter 1](01-what-is-security.html) (CIA, assets, threats, vulnerabilities, risk). Having seen the risk register in [Chapter 14](14-risk-law.html) helps. You'll learn what threat modeling is and why it pays off, the four key questions, how to draw a data-flow diagram, what a trust boundary is, how to find threats with STRIDE, and how to decide which threats to handle first. About 20 minutes.
</div>

A few weeks before the spring fundraiser, Ms. Carter had a list of new features for mapleridgebots.example: a "Track my order" page where buyers type an order number, a login for parent volunteers so they can see the packing list, and a monthly "Sponsor a part" donation through the payment processor. Leo, who had volunteered to install the plugins, said, "Give me a weekend. It's just a few clicks."

Maya texted Sami. Sami's answer came back in ten seconds: *Before anyone clicks anything, give me one hour. Bring a big sheet of paper and three colored markers.*

That Saturday, at the workshop table, Jess asked what the hour was for.

"We're going to think like burglars, on paper, before the house is built," Sami said. "Every new feature is a new door. It's much cheaper to check the doors on a drawing than after someone walks through one. In security this is called **threat modeling**."

## What threat modeling is

<div class="box math" markdown="1">
<span class="t">Key idea: threat modeling</span>

**Threat modeling** means drawing a picture of a system (an app, a website, a home office's way of working) and then working through it systematically: what can go wrong, which of those things matter most, and what you'll do about them. It isn't a one-time job. When the system changes, the model changes.
</div>

You don't need expensive software. A sheet of paper, a few people who know the system, and four questions.

## The four questions

The most widely used approach rests on four plain questions. Security expert Adam Shostack popularized them, and the Threat Modeling Manifesto, written by a group of practitioners that includes him, uses them as its foundation.

| Question | What it means | For the fundraiser site |
|---|---|---|
| 1. **What are we working on?** | Draw the system: who's involved, where data goes | The site, the payment processor, the orders database, the admin laptop |
| 2. **What can go wrong?** | Look for threats in each part of the drawing | Could someone change a price? See other people's addresses? Steal the admin password? |
| 3. **What are we going to do about it?** | Decide for each threat: reduce it, remove it, hand it off, or accept it | MFA, plugin updates, prices checked on the server |
| 4. **Did we do a good enough job?** | Look back: did the fixes happen? Did we miss anything? | Test before launch, meet again in three months |

"That's like baking," Jess said. "What am I baking, what could burn, what do I do if it burns, and does it taste right?"

Sami grinned. "I couldn't have said it better."

## Question 1: What are we working on? Draw it

The first job is a picture of the system. The most common kind is a **data-flow diagram**, or **DFD**. It uses only five kinds of things:

| Symbol | Name | Meaning | Example |
|---|---|---|---|
| Rectangle | **External entity** | Something you don't control | A buyer, the payment processor |
| Circle | **Process** | Something that does work and changes data | The website, the order checkout |
| Two parallel lines | **Data store** | Where data sits | The orders database, a Google Sheet |
| Arrow | **Data flow** | Data moving from one place to another | An order, a payment notice |
| Dashed line | **Trust boundary** | Where control or trust changes | Between the internet and the web server |

Maya drew, Sami corrected, and after a few tries the sheet looked like this:

<figure>
<svg viewBox="0 0 600 310" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="ah11" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f2d2b"/></marker><marker id="ah11s" markerWidth="8" markerHeight="8" refX="1" refY="4" orient="auto"><path d="M8,0 L0,4 L8,8 z" fill="#1f2d2b"/></marker></defs>
<rect x="200" y="75" width="200" height="225" rx="6" fill="#f3effa" stroke="#7b5cc4" stroke-width="2" stroke-dasharray="7 5"/>
<text x="300" y="292" text-anchor="middle" font-size="11" fill="#7b5cc4">Trust boundary: web host</text>
<rect x="10" y="15" width="150" height="46" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="85" y="43" text-anchor="middle">Admin laptop</text>
<path d="M160 38 L300 38 L300 100" fill="none" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11)"/>
<text x="230" y="31" text-anchor="middle" font-size="12">Admin login</text>
<rect x="10" y="125" width="110" height="50" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="65" y="155" text-anchor="middle">Buyer's phone</text>
<line x1="120" y1="150" x2="250" y2="150" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11)"/>
<text x="160" y="127" text-anchor="middle" font-size="12">Order,</text>
<text x="160" y="142" text-anchor="middle" font-size="12">address</text>
<circle cx="300" cy="150" r="48" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="300" y="146" text-anchor="middle" fill="#1d4e89" font-weight="700">Fundraiser</text>
<text x="300" y="162" text-anchor="middle" fill="#1d4e89" font-weight="700">site</text>
<line x1="300" y1="200" x2="300" y2="226" stroke="#1f2d2b" stroke-width="1.6" marker-start="url(#ah11s)" marker-end="url(#ah11)"/>
<line x1="245" y1="230" x2="355" y2="230" stroke="#2e8b57" stroke-width="2"/>
<line x1="245" y1="260" x2="355" y2="260" stroke="#2e8b57" stroke-width="2"/>
<text x="300" y="250" text-anchor="middle" fill="#2e8b57">Orders database</text>
<line x1="344" y1="130" x2="468" y2="130" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11)"/>
<text x="406" y="122" text-anchor="middle" font-size="12">Checkout</text>
<line x1="468" y1="162" x2="347" y2="162" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11)"/>
<text x="408" y="180" text-anchor="middle" font-size="12">Payment notice</text>
<rect x="470" y="120" width="120" height="52" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="530" y="142" text-anchor="middle">Payment</text>
<text x="530" y="160" text-anchor="middle">processor</text>
<g font-size="11" fill="#5b6b67">
<rect x="430" y="212" width="16" height="11" fill="#fff6e8" stroke="#c0561f"/><text x="452" y="222">External entity</text>
<circle cx="438" cy="238" r="7" fill="#e8eef7" stroke="#1d4e89"/><text x="452" y="242">Process</text>
<line x1="430" y1="253" x2="446" y2="253" stroke="#2e8b57" stroke-width="2"/><line x1="430" y1="261" x2="446" y2="261" stroke="#2e8b57" stroke-width="2"/><text x="452" y="261">Data store</text>
<line x1="430" y1="279" x2="446" y2="279" stroke="#7b5cc4" stroke-width="2" stroke-dasharray="4 3"/><text x="452" y="283">Trust boundary</text>
</g>
</svg>
<figcaption>A data-flow diagram of the fundraiser site with its new features. Every arrow that crosses the dashed line deserves extra attention.</figcaption>
</figure>

"Why does the dashed line matter so much?" Jess asked.

"A trust boundary is like the front door of a house. Inside, you set the rules. Whatever comes from outside, you don't control. When an order arrives from a buyer's phone, the website can't know whether the buyer typed it or someone changed it on the way. The same goes for a 'payment notice': is it really from the processor? So **most threats hide where an arrow crosses a boundary.** That's exactly where you put the bouncer."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

The drawing has no Google Sheet. But every evening Maya exports the day's orders from the site into a Google Sheet, and parent volunteers open that Sheet on their phones to pack T-shirts. Once a week she also emails the list to the T-shirt printer. If you add these to the drawing, what new arrows and how many new trust boundaries appear?

<details markdown="1"><summary>Show answer</summary>

The Google Sheet is a **data store**, but it lives on Google's servers, so it gets its own trust boundary (the team controls only the account and the sharing settings). The printer is a new **external entity** with its own boundary too.

New arrows: site or laptop to the Sheet (writing), the Sheet to volunteers' phones (reading), and laptop to the printer (the emailed list). The volunteers' phones are external entities that leave the building and can get lost.

This is the real payoff of drawing: it uncovers data paths nobody was thinking about. And it raises the obvious next question: is that Sheet shared with named people, or with "anyone with the link"?
</details>
</div>

## Question 2: What can go wrong? STRIDE

"Now we look for threats," Sami said. "But if you just stare at the drawing and ask 'what could go wrong?', your mind goes blank. So we use a checklist called **STRIDE**."

STRIDE was created at Microsoft in 1999 by Loren Kohnfelder and Praerit Garg. Each letter names a kind of threat, and each one breaks a security property. Several match the CIA triad from Chapter 1 directly.

| Letter | Threat | Property it breaks | In a few words |
|---|---|---|---|
| **S** | **Spoofing** | Authentication | Pretending to be someone or something else |
| **T** | **Tampering** | Integrity | Quietly changing data or code |
| **R** | **Repudiation** | Non-repudiation | "I didn't do it!" and no way to prove otherwise |
| **I** | **Information disclosure** | Confidentiality | Someone sees what they shouldn't |
| **D** | **Denial of service** | Availability | The service is down when it's needed |
| **E** | **Elevation of privilege** | Authorization | An ordinary user gains admin powers |

Hold these six questions up to every part of the drawing. In an hour, Sami, Maya and Jess built this list:

| Threat | What it would look like | Where in the drawing |
|---|---|---|
| **S** Spoofing | A phishing page steals the WordPress admin password, and the thief logs in as admin | Laptop-to-site arrow |
| **S** Spoofing | Someone sends the site a fake "payment succeeded" notice, pretending to be the processor | Processor-to-site arrow |
| **T** Tampering | A clever buyer edits the order request so a $25 shirt costs $0.25 | Buyer-to-site arrow |
| **R** Repudiation | A volunteer changes an order and later says "that wasn't me," and there are no logs | Site, database |
| **I** Information disclosure | Changing the order number on "Track my order" shows someone else's address (Mr. Cho's bug from [Chapter 10](10-web.html)) | Site-to-buyer direction |
| **I** Information disclosure | A database backup file sits in a public web folder | Orders database |
| **D** Denial of service | Launch-night traffic, or a flood of junk requests, knocks the site over | Site |
| **E** Elevation of privilege | An outdated plugin's flaw lets an ordinary buyer account gain admin powers; or the volunteer login is given full admin "to keep it simple" | Site |

Jess looked at the list. "Wow. And we haven't even launched."

"That's exactly why we do it now. Eight lines on paper are cheap. Eight problems after launch are expensive."

<div class="box math" markdown="1">
<span class="t">Key idea: how to use STRIDE</span>

- Take **every element** of the drawing (each process, data store and arrow) and ask the six questions: "Could someone pretend here? Change something? Deny doing it? See something? Knock it over? Gain extra power?"
- Not every question fits every element. Spoofing rarely applies to a data store, but tampering, disclosure and denial of service often do.
- **Start with the arrows that cross a trust boundary.** That's where most threats are.
- The goal isn't a perfect list. It's finding the threats nobody would have thought of otherwise.
</div>

## Question 3: What are we going to do about it?

For each threat there are four kinds of decisions. They match the four risk treatments from Chapter 14.

| Decision | What it means | Example |
|---|---|---|
| **Mitigate** | Put a defense in place | MFA on the admin login, plugin updates |
| **Eliminate** | Remove the risky thing entirely | Delete plugins nobody uses; don't collect birthdays at all |
| **Transfer** | Hand the risk to someone better at it | Card numbers go straight to the processor's checkout form, never to the team's server |
| **Accept** | Decide, in writing, to live with it | "If the site is a little slow for ten minutes during the launch rush, we accept that" |

Which first? Back to Chapter 1: **risk ≈ likelihood × impact**. They scored each line from 1 to 5 (the numbers are the story's, their own estimates):

| Threat | Likelihood | Impact | Risk | What they'll do |
|---|---|---|---|---|
| Admin password stolen (S) | 4 | 5 | **20** | Passkey or MFA on admin, password manager, only two admins |
| Outdated plugin gives admin powers (E) | 3 | 5 | **15** | Delete unused plugins, auto-update the rest; volunteers get a "view orders" role only |
| Price tampering (T) | 3 | 4 | **12** | The server always looks up prices in its own database; never trusts a price from the buyer |
| Seeing others' orders (I) | 3 | 4 | **12** | Before showing an order, check: does it belong to this buyer? Ask for the order email too |
| Launch-night outage (D) | 3 | 3 | 9 | Better hosting plan, caching, a backup plan to take orders by form |
| Fake payment notice (S) | 2 | 4 | 8 | Use the processor's official plugin, which checks the notice's signature; confirm payment status with the processor |
| No logs, denial (R) | 2 | 2 | 4 | Everyone gets their own account; turn on an activity log |

"See?" Sami said. "Now we don't just tell Leo 'make it secure.' We can hand him a clear to-do list, in order of importance."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

To fix price tampering, Leo says, "No worries. I'll add some JavaScript that locks the price field on the page so buyers can't change it." Does that solve the problem? Explain using the idea of a trust boundary.

<details markdown="1"><summary>Show answer</summary>

No. The JavaScript runs **in the buyer's browser**, which is **outside** the trust boundary. The buyer has full control there: with the browser's developer tools, or by catching the request on its way out, they can send any price they like. The page lock stops honest people, not someone determined to cheat.

The real fix lives **inside** the boundary: the server never trusts a price sent by the buyer. It accepts only which product and how many, then looks the price up in its own database. Remember the rule: **anything that comes from outside the boundary gets checked again on the server.**
</details>
</div>

## Question 4: Did we do a good enough job?

The last question is the one most often skipped. Without it, the first three stay on paper.

- **Check the list.** Did each "what they'll do" actually happen? Is MFA on? Are the unused plugins gone? Put a check or a cross next to each line.
- **Test it.** Before launch, use a test account on the team's own site and see: what happens if you type someone else's order number? (On your own site, with test orders you created.) A deeper test can be done by a professional, with written permission, as you'll see in [Chapter 15](15-ethical-hacking.html).
- **Look for what's missing.** Is any arrow not drawn? The volunteers' phones? The printer?
- **Set the next date.** Meet again when something new is added (a new payment method, a new volunteer role, a new app), or at least once a year. And after any incident ([Chapter 13](13-incident.html)), add its lessons to the model.

## Same tools, different system: Mom's home office

The next weekend, Mom asked Sami to do the same for her business. She was switching from email attachments to a client portal, so clients could upload tax forms safely. The drawing was small:

<figure>
<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="ah11b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f2d2b"/></marker><marker id="ah11bs" markerWidth="8" markerHeight="8" refX="1" refY="4" orient="auto"><path d="M8,0 L0,4 L8,8 z" fill="#1f2d2b"/></marker></defs>
<rect x="170" y="10" width="120" height="100" rx="6" fill="#f3effa" stroke="#7b5cc4" stroke-width="2" stroke-dasharray="7 5"/>
<text x="230" y="104" text-anchor="middle" font-size="11" fill="#7b5cc4">Vendor cloud</text>
<rect x="130" y="135" width="330" height="140" rx="6" fill="#f3effa" stroke="#7b5cc4" stroke-width="2" stroke-dasharray="7 5"/>
<text x="450" y="268" text-anchor="end" font-size="11" fill="#7b5cc4">Home office</text>
<rect x="10" y="30" width="100" height="46" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="60" y="58" text-anchor="middle">Client</text>
<line x1="110" y1="53" x2="194" y2="53" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11b)"/>
<text x="140" y="45" text-anchor="middle" font-size="12">Upload</text>
<circle cx="230" cy="53" r="34" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="230" y="50" text-anchor="middle" fill="#1d4e89" font-weight="700">Client</text>
<text x="230" y="66" text-anchor="middle" fill="#1d4e89" font-weight="700">portal</text>
<line x1="230" y1="87" x2="230" y2="157" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11b)"/>
<text x="238" y="128" font-size="12">Download</text>
<circle cx="230" cy="195" r="36" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="230" y="192" text-anchor="middle" fill="#1d4e89" font-weight="700">Mom's</text>
<text x="230" y="208" text-anchor="middle" fill="#1d4e89" font-weight="700">laptop</text>
<line x1="268" y1="192" x2="318" y2="192" stroke="#1f2d2b" stroke-width="1.6" marker-start="url(#ah11bs)" marker-end="url(#ah11b)"/>
<line x1="320" y1="178" x2="440" y2="178" stroke="#2e8b57" stroke-width="2"/>
<line x1="320" y1="206" x2="440" y2="206" stroke="#2e8b57" stroke-width="2"/>
<text x="380" y="197" text-anchor="middle" fill="#2e8b57">Client files</text>
<path d="M262 178 L340 120 L478 56" fill="none" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11b)"/>
<text x="420" y="112" font-size="12">Books sync</text>
<rect x="480" y="30" width="110" height="46" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="535" y="50" text-anchor="middle" font-size="12">Accounting</text>
<text x="535" y="66" text-anchor="middle" font-size="12">app (cloud)</text>
<path d="M230 231 L230 240 L478 240" fill="none" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah11b)"/>
<text x="300" y="234" font-size="12">Payments (ACH)</text>
<rect x="480" y="217" width="110" height="46" rx="6" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="535" y="245" text-anchor="middle">Bank</text>
</svg>
<figcaption>Mom's home office: three trust boundaries (the portal vendor's cloud, her home office, and everything outside), and every arrow crosses at least one.</figcaption>
</figure>

A quick STRIDE pass gave Mom her own list:

- **S:** an email "from a client" asks her to send a refund to new bank details (BEC); or someone logs in to the portal as Mom. Fix: the call-back rule, a passkey on the portal.
- **T:** malware on the laptop quietly changes the account number on an outgoing payment. Fix: updates, no admin account for daily work, check the payee in the bank app before approving.
- **R:** a client says "I uploaded that form," and Mom can't find it. Fix: the portal's upload log, kept for the season.
- **I:** a portal folder shared with "anyone with the link," or the laptop stolen unencrypted. Fix: share with named clients only, BitLocker.
- **D:** ransomware, again. Fix: the 3-2-1 backups from Chapter 11, tested.
- **E:** a remote-access tool with a weak password, like the one in Chapter 13. Fix: no such tools left installed, standard user account.

"It's the same four questions," Mom said, "just a different kitchen."

## Other methods, at a glance

STRIDE isn't the only approach. Know the names so you can look them up later:

- **Attack trees**: a tree-shaped drawing. At the root is the attacker's goal ("get money out of Mom's business account"); each branch is a way to get there ("fake invoice," "steal the bank login," "SIM swap to grab the codes"). It shows which branch is easiest.
- **LINDDUN**: a checklist designed for privacy threats, useful when you handle a lot of personal data.
- **PASTA**: a larger, formal, step-by-step method that starts from business goals.
- **Tools and games**: OWASP Threat Dragon and Microsoft's Threat Modeling Tool are free drawing tools for DFDs. Card games like Elevation of Privilege and OWASP Cornucopia turn the threat hunt into a game for a team.

For a small team or a home office, the four questions, one DFD and STRIDE are more than enough.

<div class="box lab" markdown="1">
<span class="t">Hands-on: a threat model of your own home</span>

Take a sheet of paper and 30 minutes. The system: your family's online life.

1. **Draw it.** External entities: family members, the bank or payment apps. Processes: each person's phone, the Wi-Fi router, the laptop. Data stores: the photo backup, email. Use arrows to show what connects to what. Draw a trust boundary between the home network and the internet.
2. **Run STRIDE.** Write at least one threat per letter. For example, S: someone calls pretending to be a family member and asks for money. I: a younger sibling's phone gets lost, and it has no lock.
3. **Score and decide.** Likelihood × impact. Write one action for each of the top three.
4. **Pick a date.** Three months from now, check whether the actions happened.

This is only for your own family and your own devices. Never test anyone else's home or organization network without their permission.
</div>

<quiz>
Q: What is the first of the four threat-modeling questions?
- Who is the attacker?
+ What are we working on?
- How much will it cost?
- Which antivirus should we buy?
Why: First you draw the system. Without knowing what's there and where data flows, you can't look for what might go wrong.

Q: Someone changes the order number on "Track my order" and sees another buyer's name and address. Which STRIDE letter is it?
- S (spoofing)
- D (denial of service)
- R (repudiation)
+ I (information disclosure)
Why: Someone sees data they have no right to see. That's information disclosure, which breaks confidentiality.

Q: Where in a data-flow diagram should you pay the most attention?
+ The arrows that cross a trust boundary
- Only the biggest circle
- The boxes with English names
- Nowhere in particular, every part is the same
Why: A trust boundary is where control changes. Data coming from outside can be changed or faked, so most threats sit there.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- **Threat modeling** means drawing a system and systematically working out, before launch, what can go wrong and what you'll do about it. When the system changes, the model changes.
- **Four questions:** What are we working on? What can go wrong? What are we going to do about it? Did we do a good enough job?
- A **DFD** has five symbols: external entity, process, data store, data flow and **trust boundary**. Arrows that cross a boundary hold the most threats.
- **STRIDE**: spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege. Ask all six at each element.
- For each threat, four decisions: **mitigate, eliminate, transfer, accept**. Prioritize with **likelihood × impact**.
- Never trust anything from outside the boundary: check it again on the server.
- The same method works for a website and for a home office.
</div>
