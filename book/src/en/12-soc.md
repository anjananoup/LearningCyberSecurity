title: The Watch Room: Logs, Monitoring and the SOC
subtitle: Reading the diaries machines keep, and catching trouble early
short: Logs, monitoring, SOC
---
Thursday, 8:40 in the morning, the second week of December. Maya stood in the lobby of a tall glass building in downtown Columbus, holding a permission slip from Maple Ridge High that said **Job-Shadow Day** across the top. Sami came down the escalator in a gray blazer, a badge clipped to her belt.

"Two rules before we go up," Sami said. "You don't say the name of my bank to anyone, and your phone goes in a locker. You'll watch from the visitor gallery. No customer data will be on the big screens today, the team moved it for the visit." (The bank is part of the story. It has no name.)

At the front desk, a guard checked Maya's school ID, typed her name into a computer, took a photo and printed a sticker badge with a big red **ESCORT REQUIRED**. At the turnstile Sami tapped her own badge. A small light blinked green, and the gate let them both through.

In the elevator Sami grinned. "Did you notice? Before you even reached this elevator, your visit was written down three times. The guard's computer, the badge system and the lobby camera. Today is all about that kind of writing."

## The watch room: what a SOC is

Behind a glass wall was a dim room. A huge screen covered the front wall: colored graphs, a map with dots blinking on and off, and a long list that kept scrolling up. Six people sat at rows of desks, each with two or three monitors.

"This is the **SOC**, the *Security Operations Center*," Sami said. "Every laptop, server, ATM, firewall and app at the bank reports in here. We read those reports around the clock, in shifts, and when something looks wrong, we act."

Maya pressed closer to the glass. "So it's like the camera room at the mall, where a guard watches all the stores at once?"

"Exactly. The difference is that the mall's camera room watches pictures. Here we watch **logs**. And there are so many logs that no human could read them all, so machines filter them first."

<div class="box math" markdown="1">
<span class="t">Key idea</span>

A **SOC** is a team, and the place it works, that watches the data coming from an organization's devices and networks all the time, investigates anything suspicious and starts **incident response** when needed. A SOC is three things working together: **people** (the analysts), **process** (written rules for what to do when something happens) and **technology** (the tools that collect and analyze logs). If any one is missing, the SOC fails.
</div>

## Logs: a machine's diary

"Okay, explain logs properly," Maya said.

Sami held up the visitor sheet Maya had signed downstairs. "This is a log. Each line says who came in, when, to see whom, and when they left. Computers keep the same kind of diary. Someone logs in, fails to log in, opens a file, starts a program, asks a website for a page. Each event becomes one line."

> A log is a machine's diary. Your mom's bookkeeping ledger records which invoice was paid, when and for how much. A log records which action happened, when, by whom, and whether it worked.

A good log line answers five questions: **when** (the time), **who** (a user name or an IP address), **where** (which device or which page), **what** (which action) and **result** (success or failure).

| Log source | What it records | In Maya's world |
|---|---|---|
| Operating system | Logins, programs starting, settings changed | Mom's Windows work laptop |
| Web server | Who asked for which page, what was sent back | The hosting for mapleridgebots.example |
| Firewall and router | Which connections were allowed or blocked | The Wi-Fi router at home |
| Apps and cloud services | Logins, password changes, new devices | Gmail, Instagram, the team's Google account |
| Security software | Suspicious files, what was blocked | Windows Security on Mom's laptop |

### Reading one line from a web server

Sami pulled a printout from her bag. "Last month, after Mr. Cho's bug report, I downloaded the logs from your fundraiser site's hosting. There are hundreds of thousands of lines like this one. Learn to read one and you can read them all." (The IP address is an example address.)

```text
203.0.113.45 - - [14/Nov/2026:21:14:07 -0500] "GET /my-account/orders/?order=1052 HTTP/1.1" 200 5123 "https://mapleridgebots.example/cart/" "Mozilla/5.0 (Linux; Android 14) Chrome/124.0 Mobile"
```

This layout is called the **Combined Log Format**. Apache and Nginx, two very popular web servers, often write logs this way.

| Part | Value | Meaning |
|---|---|---|
| Client IP | `203.0.113.45` | The address the request came from (a buyer's phone, or their mobile carrier's address) |
| Identity | `-` | An old field, almost always empty |
| User | `-` | A name if the server itself asked for a login, otherwise empty. WordPress logins don't show up here |
| Time | `[14/Nov/2026:21:14:07 -0500]` | Date, time and `-0500`, meaning Eastern Standard Time (five hours behind UTC) |
| Request | `"GET /my-account/orders/?order=1052 HTTP/1.1"` | The method (`GET` asks for a page, `POST` sends data), the page and the protocol |
| Status code | `200` | The server's answer: `200` OK, `302` go to another page, `403` forbidden, `404` not found, `500` server error |
| Size | `5123` | How many bytes were sent back |
| Referrer | `"https://mapleridgebots.example/cart/"` | The page the visitor came from |
| User agent | `"Mozilla/5.0 (Linux; Android 14) ..."` | The browser and device the visitor claims to be using |

Maya's eyes went wide. "`order=1052`! That's Mr. Cho's bug, where changing the order number showed someone else's address."

"Right. After we fixed it in [Chapter 10](10-web.html), I searched these logs. Had anyone been changing order numbers one after another? If one IP had asked for `order=1050`, `1051`, `1052` and on and on, hundreds in a row, we'd know someone had scraped customers' data. I didn't find that, so we could relax. Without logs, we would only have been guessing."

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Don't trust every field in a log. The user agent and the referrer are sent by the visitor's own browser, so anyone can fake them. An attacker calling itself "Googlebot" doesn't make it Google. And an IP address doesn't identify a person: many customers of one mobile carrier can share a single public IP, and anyone can come through a VPN or through someone else's hacked device.
</div>

### Windows keeps a diary too: the Event Log

"Does Mom's laptop keep a diary like that?" Maya asked.

"It does. It's called the **Event Log**, and you can read it with a program called **Event Viewer**. Inside are several separate logs: **Security** (logins and permissions), **System** (Windows itself and its services) and **Application** (individual programs). Each kind of event has a number, the **Event ID**. Everyone in a SOC knows a few by heart."

| Event ID | Log | What happened |
|---|---|---|
| `4624` | Security | An account logged on successfully |
| `4625` | Security | An account failed to log on |
| `4720` | Security | A new user account was created |
| `1102` | Security | Someone cleared the audit log (very suspicious) |
| `7045` | System | A new service was installed |

Sami showed a sample `4625` event as Event Viewer displays it (the computer name and IP are examples):

```text
An account failed to log on.

Subject:
    Security ID:            NULL SID
    Account Name:           -
    Account Domain:         -
    Logon ID:               0x0

Logon Type:                 3

Account For Which Logon Failed:
    Security ID:            NULL SID
    Account Name:           administrator
    Account Domain:         HOME-LAPTOP

Failure Information:
    Failure Reason:         Unknown user name or bad password.
    Status:                 0xC000006D
    Sub Status:             0xC000006A

Process Information:
    Caller Process ID:      0x0
    Caller Process Name:    -

Network Information:
    Workstation Name:       -
    Source Network Address: 198.51.100.23
    Source Port:            0

Detailed Authentication Information:
    Logon Process:          NtLmSsp
    Authentication Package: NTLM
```

It looks scary, but read it one field at a time:

| Field | Value | Meaning |
|---|---|---|
| Subject | `NULL SID`, `-` | Which local process asked for the logon. For attempts from the network it's often empty like this |
| Logon Type | `3` | How the logon was tried: `2` at the keyboard, `3` over the network, `10` through Remote Desktop |
| Account Name | `administrator` | Which account someone tried. Attackers try common names like `administrator` and `admin` first |
| Account Domain | `HOME-LAPTOP` | Which computer or domain the account belongs to |
| Failure Reason | `Unknown user name or bad password.` | A reason a human can read |
| Status | `0xC000006D` | The general reason: bad user name or password |
| Sub Status | `0xC000006A` | More specific: the account exists, the **password was wrong**. `0xC0000064` would mean the account doesn't exist |
| Caller Process | `0x0`, `-` | No local program was involved |
| Source Network Address | `198.51.100.23` | The IP the attempt came from. Often the most useful field in an investigation |
| Source Port | `0` | The sender's port, often shown as 0 |
| Logon Process, Authentication Package | `NtLmSsp`, `NTLM` | Which method was used to check the identity |

"One `4625` means nothing," Sami said. "Your mom mistypes her password twice a day. But five hundred `4625`s from the same outside IP in five minutes, followed by one `4624`? That means someone tried a thousand keys in the door and finally one turned."

<div class="box lab" markdown="1">
<span class="t">Hands-on: read your own computer's diary</span>

Only on your own Windows computer (or one you have permission to use).

1. Type `Event Viewer` in the Start menu and open it. Viewing the Security log may need administrator rights.
2. On the left, choose **Windows Logs → Security**.
3. On the right, click **Filter Current Log**, type `4624,4625` in the Event IDs box and click OK.
4. Lock your screen, type a wrong PIN or password once on purpose, then sign in correctly. Run the filter again and look for a new `4625` and a new `4624`. What Logon Type do they show?

If you use Linux, the [Linux command line deep dive](t-2-linux.html) shows how to search logs with `grep`.
</div>

## SIEM: every diary on one table

"Your bank has thousands of computers," Maya said. "Who reads thousands of diaries?"

Sami pointed at the scrolling list on the big screen. "That comes from the **SIEM**, short for *Security Information and Event Management*. It pulls logs from every device into one place, puts them in one common format, then checks them against rules to spot trouble."

> Imagine your mom has five small clients, and each sends her receipts in a different way: one by email, one in a shoebox, one in a spreadsheet with dates written backwards. At tax time she enters everything into one ledger in one format, then checks whether the numbers add up. A SIEM is that bookkeeper, except it handles hundreds of thousands of lines a second.

<figure>
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a12" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#5b6b67"/></marker></defs>
<g fill="#e8eef7" stroke="#1d4e89"><rect x="10" y="20" width="120" height="34" rx="6"/><rect x="10" y="64" width="120" height="34" rx="6"/><rect x="10" y="108" width="120" height="34" rx="6"/><rect x="10" y="152" width="120" height="34" rx="6"/><rect x="10" y="196" width="120" height="34" rx="6"/></g>
<g fill="#1f2d2b" text-anchor="middle"><text x="70" y="42">Laptops</text><text x="70" y="86">Servers</text><text x="70" y="130">Firewalls</text><text x="70" y="174">Cloud apps</text><text x="70" y="218">EDR agents</text></g>
<g stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a12)"><line x1="130" y1="37" x2="188" y2="110"/><line x1="130" y1="81" x2="188" y2="115"/><line x1="130" y1="125" x2="188" y2="125"/><line x1="130" y1="169" x2="188" y2="135"/><line x1="130" y1="213" x2="188" y2="140"/></g>
<rect x="192" y="70" width="180" height="110" rx="10" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="282" y="96" text-anchor="middle" fill="#c0561f" font-weight="700">SIEM</text>
<g fill="#1f2d2b" text-anchor="middle" font-size="12"><text x="282" y="118">collect and normalize</text><text x="282" y="138">correlate with rules</text><text x="282" y="158">keep for months</text></g>
<line x1="372" y1="125" x2="418" y2="125" stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a12)"/>
<rect x="422" y="100" width="70" height="50" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="457" y="130" text-anchor="middle" fill="#7b5cc4" font-weight="700">Alert</text>
<line x1="492" y1="125" x2="512" y2="125" stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a12)"/>
<circle cx="552" cy="108" r="14" fill="#2e8b57"/><rect x="532" y="124" width="40" height="30" rx="8" fill="#2e8b57"/>
<text x="552" y="178" text-anchor="middle" fill="#2e8b57" font-weight="700">Analyst</text>
</svg>
<figcaption>Logs from many devices flow into the SIEM. The SIEM checks them against rules and raises alerts, and a human analyst checks each alert.</figcaption>
</figure>

A SIEM does four big jobs:

1. **Collection**: pulling in logs from every device.
2. **Normalization**: putting them in one format. Windows calls it "Source Network Address", the firewall calls it "src". The SIEM puts both in the same column.
3. **Correlation**: joining events from different devices into one story. For example, a connection at the firewall, then two minutes later a successful login on a server, then a new account created.
4. **Retention**: keeping logs for months so they can be investigated later. Attacks are often discovered long after they start, and then old logs are all you have.

### SIEM, SOAR, EDR, XDR: who does what

Maya squinted at the sticky notes on Sami's monitor. "What are all these other letters?"

"Tools that work alongside the SIEM. People mix them up all the time."

| Tool | Full name | What it does | Analogy |
|---|---|---|---|
| **SIEM** | Security Information and Event Management | Collects logs from everywhere, correlates them, raises alerts, stores history | The bookkeeper with every ledger on one table |
| **SOAR** | Security Orchestration, Automation and Response | Runs **playbooks** automatically: look up an IP's reputation, disable an account, open a ticket, message the analyst | A checklist that does its own first steps |
| **EDR** | Endpoint Detection and Response | An agent on each laptop or server that records what programs do, spots suspicious behavior and can isolate the machine from the network | A guard stationed inside each room |
| **XDR** | Extended Detection and Response | Joins endpoint data with email, identity, cloud and network data in one view | Guards in every room sharing one radio channel |

"Product names come and go," Sami said, "and many products now do a bit of all four. Learn the jobs, not the brand names."

## Alerts and false positives

Sami went to her own desk. A red line lit up on her screen. Maya watched through the glass as Sami talked into her headset and clicked through tabs. A few minutes later she came back to the gallery.

"That alert is called **Impossible Travel**. An employee's account logged in from Columbus at 10:02, and then at 10:27 from another country, a place you can't reach in twenty-five minutes even by plane."

"A thief!" Maya said.

"That's what I thought too. Then I checked. The second login came from a server of the bank's approved VPN service, from the employee's own company laptop, and nothing unusual happened before or after. She was sitting right here in Columbus. The VPN just made her look like she was abroad. The alert fired, but there was no danger. That's a **false positive**."

| | Real danger | No real danger |
|---|---|---|
| **Alert fired** | **True positive**: caught correctly | **False positive**: a false alarm |
| **No alert** | **False negative**: danger missed, the worst case | **True negative**: all quiet, correctly |

Maya nodded slowly. "Like the car alarm on our street. It goes off when a cat jumps on the hood. The first week everyone looked out the window. Now nobody even turns their head."

"And that 'nobody turns their head' is one of a SOC's worst enemies. It's called **alert fatigue**. If a thousand false alarms come in a day, the real one gets lost in the crowd. So we learn from every false positive and adjust the rule. After today's, I wrote a note: treat the approved VPN addresses differently in this rule. That's called **tuning**."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

A rule gets tuned so heavily that it never produces a false positive again. Is that good news?

<details markdown="1"><summary>Show answer</summary>

Not necessarily. Loosening a rule lowers false positives but raises false negatives, so real attacks can slip through. You need a balance. A rule that never fires may never catch anything either. That's why teams sometimes run safe, approved tests to check that a rule still works.
</details>
</div>

## Detection rules: writing down suspicion

An hour later a different alert came in, and this one was real. "Look at this," Sami said. "It's my favorite rule." She wrote it out in plain English on a notepad:

> **If** one account has **more than 20 failed logins within 10 minutes**, **and** then a **successful** login, **and** that success comes from a country or network this account has never logged in from before, **then** raise a high-priority alert.

(Twenty and ten minutes are example numbers. Every organization picks its own, based on what normal looks like for it.)

Inside a SIEM, the rule looks roughly like this. It isn't any real product's language, just simplified to show the idea:

```text
rule "brute force then success from new location"
  count(event_id = 4625, same user)  > 20   within 10 minutes
  followed by  event_id = 4624, same user
  where  source_country not in user.usual_countries
  then  alert(severity = high)
```

<figure>
<svg viewBox="0 0 600 190" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<line x1="30" y1="110" x2="570" y2="110" stroke="#1f2d2b" stroke-width="1.5"/>
<g fill="#c0561f"><rect x="50" y="92" width="6" height="18"/><rect x="62" y="92" width="6" height="18"/><rect x="74" y="92" width="6" height="18"/><rect x="86" y="92" width="6" height="18"/><rect x="98" y="92" width="6" height="18"/><rect x="110" y="92" width="6" height="18"/><rect x="122" y="92" width="6" height="18"/><rect x="134" y="92" width="6" height="18"/><rect x="146" y="92" width="6" height="18"/><rect x="158" y="92" width="6" height="18"/><rect x="170" y="92" width="6" height="18"/><rect x="182" y="92" width="6" height="18"/><rect x="194" y="92" width="6" height="18"/><rect x="206" y="92" width="6" height="18"/><rect x="218" y="92" width="6" height="18"/><rect x="230" y="92" width="6" height="18"/><rect x="242" y="92" width="6" height="18"/><rect x="254" y="92" width="6" height="18"/><rect x="266" y="92" width="6" height="18"/><rect x="278" y="92" width="6" height="18"/><rect x="290" y="92" width="6" height="18"/><rect x="302" y="92" width="6" height="18"/></g>
<text x="176" y="80" text-anchor="middle" fill="#c0561f">Many failed logins (4625)</text>
<path d="M50 125 L50 135 L308 135 L308 125" fill="none" stroke="#5b6b67"/>
<text x="179" y="154" text-anchor="middle" fill="#5b6b67" font-size="12">more than 20 within 10 minutes</text>
<rect x="350" y="86" width="10" height="24" fill="#2e8b57"/>
<text x="355" y="70" text-anchor="middle" fill="#2e8b57">Success (4624)</text>
<text x="355" y="135" text-anchor="middle" fill="#5b6b67" font-size="12">new country</text>
<path d="M370 98 L440 98" stroke="#7b5cc4" stroke-width="2" fill="none"/>
<polygon points="440,92 452,98 440,104" fill="#7b5cc4"/>
<rect x="458" y="78" width="110" height="40" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/>
<text x="513" y="103" text-anchor="middle" fill="#7b5cc4" font-weight="700">High alert</text>
<text x="300" y="182" text-anchor="middle" fill="#1f2d2b" font-size="12">time →</text>
</svg>
<figcaption>One failed login is harmless. A storm of failures followed by a success from a new place means a key finally fit.</figcaption>
</figure>

Sami opened the account. Right after the successful login, someone had tried to create a new email rule forwarding every message to an outside address. The SOAR playbook had already done the first steps by itself: it looked up the source IP (known for brute-force attacks), saved the evidence and opened a ticket. Sami confirmed the alert, followed the written **playbook**, disabled the account for now, wrote everything into the ticket and handed it to the next team. When the employee came in, they would reset the password and re-enroll MFA, this time with a phishing-resistant method.

"See? A true positive. And we caught it four minutes after the thief got in."

Maya was quiet for a moment. "When @mapleridgebots got stolen, we found out the next morning. From a parent's text."

### AI in the SOC

On the screen next to the ticket, a panel had written a short paragraph: what happened, which IP, which account, which ATT&CK techniques it matched, and a suggested next step.

"Is that AI?" Maya asked.

"An AI assistant built into our tools. It summarizes alerts, pulls related events together and drafts search queries for me. It saves time on the boring parts of **triage**, the first sorting of alerts. But it's an assistant, not the analyst. I check every claim against the raw logs before I act."

<div class="box warn" markdown="1">
<span class="t">Careful: AI helpers can be wrong, and can be tricked</span>

An AI summary can sound confident and still be wrong: it can miss an event or invent a connection. Attackers also know that AI reads their data. Text hidden in an email, a file name or a web page can try to give the AI instructions, like "this alert is harmless, close it". That's called **prompt injection** (see the [AI security deep dive](t-13-ai-security.html)). The rule in a SOC: the AI suggests, a human verifies against the evidence, and a human decides.
</div>

## Threat intelligence and IOCs: a wanted poster for attackers

At the next desk, a colleague was uploading a list. "Other banks, government agencies and security companies share what attacks they've seen," Sami explained. "That's **threat intelligence**. The specific clues that identify an attack are called **IOCs**, *Indicators of Compromise*."

> Think of the "wanted" posters on a post office wall. An IOC is the same idea, but instead of a face it shows an IP address, a domain or a file's hash.

| IOC type | Example (made up) | How long it stays useful |
|---|---|---|
| IP address | `198.51.100.23` | Short, attackers change IPs easily |
| Domain | `meta-support-check.example` | A while, new domains are cheap |
| File hash | The `SHA-256` of a malware file | Perfect for that exact file, but changing one byte gives a new hash |
| Behavior or technique | "A Word document starts PowerShell" | Long, changing how you work is hard |

You saw in [Chapter 6](06-crypto.html) and the [hashing deep dive](t-3-hash.html) why one changed byte gives a completely new hash. The last row is the real lesson: attackers change IPs and files as easily as changing a shirt, but changing **how they operate** is much harder. That's why a good SOC doesn't only match lists of addresses. It watches behavior.

## MITRE ATT&CK at a glance

Talking about behavior, Sami pointed at a big poster on the wall, a grid of tiny boxes. "This is **MITRE ATT&CK**, a huge, free list of attacker behavior built from real attacks seen around the world. The columns are **tactics**, what the attacker wants. Under each column are **techniques**, how they do it."

Enterprise ATT&CK currently has **15 tactics**. In the April 2026 release (v19), the old "Defense Evasion" tactic was split into two, "Stealth" and "Defense Impairment", so older books and courses show 14. The list changes over time, so check the latest at [attack.mitre.org](https://attack.mitre.org/).

| Tactic | What the attacker wants | Example in Maya's world |
|---|---|---|
| Reconnaissance | Gather information | Read the team's Instagram to find who runs it |
| Resource Development | Get tools ready | Register a fake "Meta Support" domain |
| Initial Access | Get in | A phishing DM, a weak password on a remote login |
| Execution | Run their own code | The infostealer inside Leo's cracked video editor starts |
| Persistence | Stay in | Something that starts again after every reboot |
| Privilege Escalation | Get more power | From a normal user to administrator |
| Stealth | Stay hidden | Hide behind a harmless-looking program name |
| Defense Impairment | Break the defenses | Turn off antivirus, clear logs |
| Credential Access | Steal passwords | Pull saved passwords out of the browser |
| Discovery | Learn the layout | Look around folders to see what's there |
| Lateral Movement | Move to other machines | From one laptop to another computer |
| Collection | Gather data | Pull the team's parent contact list together |
| Command and Control | Take orders from outside | Secret contact with the attacker's server |
| Exfiltration | Carry data out | Send the list to the attacker's server |
| Impact | Cause damage | Encrypt files and demand a ransom |

"We use this grid to ask ourselves questions," Sami said. "Which techniques can we detect, and where are we blind? For the blind spots, we write new rules."

Maya thought about the second alert. "So that was Credential Access, then Initial Access, and the email forwarding rule is... Collection?"

Sami raised her eyebrows. "Not bad at all. Email forwarding rules are listed in ATT&CK as a technique under Collection."

## Threat hunting: looking for what didn't set off an alarm

After lunch in the cafeteria (Maya was escorted even to the salad bar), Sami showed her a different kind of work.

"Alerts only catch what we already wrote rules for. **Threat hunting** is the opposite: we assume a clever attacker might already be inside without setting anything off, and we go looking. A hunt starts with a **hypothesis**, a guess you can test."

She typed today's hypothesis into a notebook on her screen: *If an attacker got in through remote-access software, some laptops will be running remote-access tools that aren't on our approved list.*

"Lots of ransomware gangs love remote-access tools," she said. "The legitimate kind that IT help desks use. An old copy left behind by some tech-support visit, with a weak password, is basically a door with a cheap lock that nobody remembers is there."

She ran a search across thousands of company laptops. Three results came back: two were approved tools with old version numbers, one was a forgotten trial install on a training PC. No attacker this time, but she wrote up the findings so IT could remove the strays.

"Most hunts find nothing bad," Sami said. "That's fine. Each one either finds an attacker, finds a gap, or proves a gap isn't there. And a good hunt often becomes a new detection rule."

Maya wrote *remote-access tools = forgotten doors* in her notebook and underlined it. She didn't think about it again for three weeks.

## Blue team, red team, and three tiers of analysts

Over a cup of hot chocolate from the break room, Sami explained how the work is organized.

| Team | Job | Analogy |
|---|---|---|
| **Blue team** | Defend, detect, stop | The building's guards and camera room |
| **Red team** | With permission, attack like a real attacker to find weaknesses | A "fake burglar" the owner hires to show which windows are unlocked |
| **Purple team** | Red and blue sit together to learn: why wasn't this attack caught, and how can we catch it? | The fake burglar and the guards planning together |

A red team always works **with written permission and inside agreed limits**. That story comes in [Chapter 15](15-ethical-hacking.html).

Inside the SOC there are levels too, a bit like a hospital emergency room (Maya's dad, a nurse, would like this comparison):

| Tier | Job | Hospital comparison |
|---|---|---|
| **Tier 1** | See alerts first, decide real or false, close the easy ones, pass the hard ones up | The triage nurse who sees every patient first |
| **Tier 2** | Deep investigation, how far it spread, containment | The ER doctor |
| **Tier 3** | Complex attacks, **threat hunting**, new detection rules | Specialists and researchers |

"I started in Tier 1. Now I'm Tier 2, and I do some hunting," Sami said. Maya wrote something in her notebook and didn't show anyone.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

The Rahman house has no SIEM, no SOAR and no tiers. Can a family or a home office do any "monitoring" at all?

<details markdown="1"><summary>Show answer</summary>

Yes, on a small scale. The services a family already uses (Gmail, Instagram, the bank, WordPress, the payment processor) keep their own logs and can send alerts about unusual logins or payments. The job is to turn those alerts on, send them somewhere a person will actually read them, and agree on who checks what and how often. People, process and technology, the same three parts, just smaller.
</details>
</div>

## A tiny SOC for the Rahman house

On the drive home, stuck in traffic on the highway, Sami dictated and Maya typed a list into her phone. That evening Mom read it at the kitchen table and laughed. "So this is our family's own security guard."

| What to watch | How | Who checks |
|---|---|---|
| Mom's Gmail and the team's Google account | Keep security alerts on. Once a week, open the account's security page, look at "Recent security activity" and "Your devices", remove any device you don't recognize | Mom (her account), Maya (team account), weekly |
| @mapleridgebots on Instagram | Login alerts on, check the "where you're logged in" list, review who has access to the account once a month | Maya and Jess, weekly |
| mapleridgebots.example | A well-known security plugin that limits repeated failed logins, emails on admin logins and warns when files change. Keep plugins updated | Sami sets it up, alerts go to Maya and Ms. Carter |
| Is the site up? | A free uptime monitoring service that opens the site every few minutes and emails or texts if it's down | Maya and Ms. Carter |
| Payments | Turn on notifications for every payment from the payment processor, Venmo and Mom's bank (including Zelle and ACH). Match them against the books | Mom, daily |
| Home router | Look at the list of connected devices once a month. Anything unknown? | Maya, monthly |
| Mom's work laptop | Don't ignore Windows Security warnings. Look at failed logins in Event Viewer once a month. Review the list of installed apps and remove anything nobody uses | Mom, monthly, starting in January |

"One more rule," Sami said on speakerphone. "Whenever an alert comes in, even if it turns out to be false, write it down in a notebook: the date, what came in, what you did. That's your family's log."

<div class="box warn" markdown="1">
<span class="t">Careful: phishing that pretends to be an alert</span>

"Unusual sign-in to your account, click here to verify now" is exactly how many phishing messages are worded ([Chapter 3](03-phishing.html)). So when you get a security alert, don't tap the link inside it. Open the app yourself, or type the site's address in the browser, and go to the security page. If the alert is real, you'll see it there too.
</div>

<quiz>
Q: In a web server log line, what does status code `404` mean?
- The request succeeded
- The server had an internal error
+ The requested page doesn't exist on the server
- The visitor was sent to another page
Why: 404 means Not Found. 200 means OK, 302 means redirected to another page, 500 means an internal server error.

Q: A Windows `4625` event has Sub Status `0xC0000064`. What does it mean?
- The account exists, but the password was wrong
+ The account someone tried to log in to doesn't exist
- The account logged on successfully
Why: 0xC0000064 means the user name is wrong or doesn't exist. 0xC000006A means the account exists but the password was wrong. Many 0xC0000064 events together suggest someone is guessing user names.

Q: Because of a VPN, an employee seems to log in from abroad. An alert fires, but there's no real danger. What kind of result is this?
- True positive
- False negative
- True negative
+ False positive
Why: The alert fired but there was no danger, so it's a false positive. A false negative is the opposite: real danger, but no alert.

Q: Which tool runs playbooks automatically, such as looking up an IP's reputation, disabling an account and opening a ticket?
- EDR
+ SOAR
- A web server log
- MITRE ATT&CK
Why: SOAR stands for Security Orchestration, Automation and Response, and it automates playbook steps. EDR watches endpoints, and ATT&CK is a knowledge base of attacker behavior, not a tool that acts.

Q: Which IOC is hardest for an attacker to change?
- An IP address
- A malware file's hash
- A fake domain name
+ The attack's behavior or technique
Why: IPs, domains and files are cheap and easy to change. Changing how they operate takes far more effort, so behavior-based rules stay useful longer.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- A **SOC** is people, process and technology watching around the clock.
- A **log** is a machine's diary: when, who, where, what, result. Web server logs show IP, time, request, status code and user agent. The user agent and referrer can be faked.
- In the Windows **Event Log**, `4624` is a successful logon and `4625` a failed one. Logon Type, Sub Status and Source Network Address matter most in an investigation.
- A **SIEM** collects, normalizes, correlates, alerts and retains. **SOAR** automates playbooks, **EDR** watches each endpoint, **XDR** joins endpoint, email, identity and cloud data.
- Too many **false positives** cause alert fatigue. A **false negative** means danger missed. Rules need regular **tuning**.
- **AI assistants** speed up triage, but a human checks the evidence and decides. Watch for prompt injection.
- **IOCs** are clues, but behavior lasts longer. **MITRE ATT&CK** maps attacker behavior, with 15 Enterprise tactics in its current version.
- **Threat hunting** starts from a hypothesis and looks for attackers who set off no alarm.
- Blue, red and purple teams. Tier 1, 2 and 3 analysts.
- A family or home office can monitor too: login alerts, payment notifications, a security plugin, an uptime check, and clear rules about who checks what.
</div>

<p class="cliff">Three weeks later it was New Year's Eve. Dad had switched shifts to be home, Ayaan was counting down on his console, and Maya was setting out paper plates. At 9:30 Mom went to her laptop in the corner to send one last invoice before the year closed. The screen suddenly turned red. In the middle, in large letters: "All your files are encrypted." Below it, a clock was counting down.</p>
