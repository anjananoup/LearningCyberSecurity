title: Ethical Hacking and Penetration Testing
subtitle: Seeing your own house through a burglar's eyes, with permission
short: Ethical hacking
---
Saturday, 10 a.m., the last week of January. The doorbell camera showed a tall man in glasses with a backpack over one shoulder. Ayaan had been hoping for a black hoodie and a room full of green text. Instead, Marcus Bell sat down at the Rahmans' kitchen table, said yes to Mom's coffee, and pulled out not a laptop but a folder.

"Before I touch a single computer," he said, "everyone with authority over these systems has to read this and sign it."

Mom flipped through the pages. "This looks like a mortgage closing."

"Close enough. This paper is the only difference between me and a criminal. Almost everything I'll do today, a burglar would also do. The difference is that you're giving me written permission and drawing the lines: where I may look and where I may not. Without this paper, even gently pushing on one of your doors would be a crime."

Sami, who had driven over with him, smiled at Maya. "Marcus is a **penetration tester**, a pentester for short. Companies pay him to find the holes before a real attacker does."

Ms. Carter had come too, with a letter on school letterhead signed by the principal, because the fundraiser site belongs to the robotics team and the team belongs to Maple Ridge High. Maya and Jess sat at the end of the table with notebooks open.

## Does "hacker" mean criminal?

The word "hacker" is old. It first meant someone who took machines apart to understand them and used them in clever new ways. Later the news attached it to crime. In security, people often sort hackers by the color of an imaginary hat:

| Type | Who | In the eyes of the law |
|---|---|---|
| **White hat** | Tests with the owner's written permission, inside agreed limits, and reports results to the owner | Legal. This is **ethical hacking** |
| **Black hat** | Breaks in without permission to steal money, sell data or blackmail | Crime |
| **Gray hat** | Breaks in without permission but with "good" intentions: tells the owner afterward, sometimes asks for money | Whatever the intention, access without permission is generally a crime |

Jess asked, "What if someone gets in, takes nothing, just looks around and leaves?"

Marcus shook his head. "If someone picked the lock on your house, walked through every room, touched nothing and left, would that be fine? You'd have no idea who was inside, why, or what they saw. Computers are the same."

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

This chapter explains attack techniques at the level of ideas, so you can protect your own systems. Remember:

- **Trying to get into someone else's computer, website, Wi-Fi or account without permission is a crime.** In the US, the federal Computer Fraud and Abuse Act (CFAA) makes it a crime to "intentionally" access a computer "without authorization" or to "exceed authorized access". Every state has its own computer-crime law too. Ohio's, for example, covers knowingly getting into a computer or network without the owner's consent or beyond the consent given ([Chapter 14](14-risk-law.html)).
- **Being a minor does not make it legal.** Teenagers can be charged, in juvenile court or sometimes as adults, and families can be sued for the damage. Schools also discipline students for attacking school systems.
- A friend's Instagram, the school website, the neighbor's Wi-Fi, a game server: doing it "for fun" or "to learn" is still a crime.
- Permission must be **written**, must come from someone who truly owns or is responsible for the system, and you must stay inside the agreed **scope**.
- If you stumble onto a weakness by accident, stop, don't dig further, don't copy anyone's data, and tell the owner.
- Practice only on your own devices or on platforms built for practice. The list is at the end of this chapter.

This is general education, not legal advice.
</div>

<div class="box local" markdown="1">
<span class="t">Outside the US</span>

Most countries have their own computer-crime laws that make unauthorized access a crime; look them up on your government's official website. (Readers in Bangladesh: switch to the Bangla version for local laws.)
</div>

## The paperwork: permission, limits and secrecy

Marcus's folder held three documents.

**1. Authorization letter.** Each owner states in writing that Marcus may test their systems. Mom signed for her home office, with Dad's okay since it's the family's home network. Ms. Carter and the principal signed for the team's website and accounts. If anything goes wrong during the test, or anyone asks questions, this letter is the proof.

**2. Rules of engagement**, the rules of the game. When testing happens, which techniques are allowed and which are not, whom to call if something breaks, and when to stop immediately.

**3. Non-disclosure agreement (NDA).** During the test, Marcus might see customers' addresses or Mom's client records. The NDA says he will tell no one, and will delete everything he collected when the work is done.

The part written most carefully was the **scope**, the boundary of the test:

| In scope (test allowed) | Out of scope (absolutely not) |
|---|---|
| mapleridgebots.example and its cloud account | Instagram's, Venmo's and the payment processor's own systems |
| The old site still running at the previous host | The school district's network and other school websites |
| The Rahman home router and Wi-Fi | Parents' and customers' phones or accounts |
| Mom's work laptop | Anyone's personal phone |
| A simulated phishing test for the team and Mom, with parents' written consent for the students | Anything that could knock the site offline, like a denial-of-service test |
| Saturday and Sunday, 10 a.m. to 6 p.m. | Ayaan's console and smart speaker (not needed for this test) |

Maya frowned. "Why are Instagram and Venmo out? That's where we lost the account in chapter one."

"Because they aren't yours," Marcus said. "Your Instagram account is yours, but Instagram's servers belong to Meta. You can only give me permission for your own things. I'll check your side of the habits: how many people can log in, whether you use a passkey or an authenticator. Attacking Instagram's systems is not mine to do."

He added, "One more thing. Your site now runs with a cloud provider. Cloud providers publish their own rules for security testing on their platform, and the old hosting company has rules too. I read both before today, because a test looks exactly like an attack."

"And the phishing test?" Mom asked. "Half the team are kids."

"That's why each student's parent signed a consent line, and why the fake page collects nothing. It only counts clicks. Nobody gets shamed. Ms. Carter will hear only the team's total."

<figure>
<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="20" y="20" width="560" height="200" rx="10" fill="#f3effa" stroke="#7b5cc4" stroke-dasharray="6 4"/>
<text x="40" y="44" fill="#7b5cc4" font-weight="700">Out of scope: other people's property</text>
<rect x="40" y="62" width="330" height="140" rx="10" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="205" y="86" text-anchor="middle" fill="#1d4e89" font-weight="700">In scope: owned by those who signed</text>
<g fill="#1f2d2b" text-anchor="middle">
<text x="125" y="118">Team website</text><text x="285" y="118">Old site, old host</text>
<text x="125" y="150">Home router, Wi-Fi</text><text x="285" y="150">Mom's laptop</text>
<text x="205" y="182">Phishing test (with consent)</text>
</g>
<g fill="#5b6b67" text-anchor="middle">
<text x="475" y="90">Instagram's servers</text>
<text x="475" y="118">Venmo, payment processor</text>
<text x="475" y="146">School district network</text>
<text x="475" y="174">Parents' phones</text>
<text x="475" y="202">Denial-of-service tests</text>
</g>
</svg>
<figcaption>Scope: you can only give permission for what you own or are responsible for. The family and the team use everything in the outer area every day, but it belongs to someone else.</figcaption>
</figure>

## The steps of a pentest

With the papers signed, Marcus drew on Ayaan's homework whiteboard. "A pentest roughly follows these steps. Real attackers walk almost the same path, so once you understand the steps, defending gets easier."

<figure>
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="arr15" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6b67"/></marker></defs>
<g stroke="#1d4e89" stroke-width="1.5">
<rect x="15" y="30" width="130" height="56" rx="8" fill="#e8eef7"/>
<rect x="160" y="30" width="130" height="56" rx="8" fill="#e8eef7"/>
<rect x="305" y="30" width="130" height="56" rx="8" fill="#e8eef7"/>
<rect x="450" y="30" width="135" height="56" rx="8" fill="#e8eef7"/>
</g>
<g stroke="#c0561f" stroke-width="1.5">
<rect x="450" y="150" width="135" height="56" rx="8" fill="#fff6e8"/>
<rect x="305" y="150" width="130" height="56" rx="8" fill="#fff6e8"/>
</g>
<rect x="160" y="150" width="130" height="56" rx="8" fill="#e8f3ec" stroke="#2e8b57" stroke-width="2"/>
<g text-anchor="middle" fill="#1f2d2b">
<text x="80" y="54" font-weight="700">1. Planning</text><text x="80" y="74" font-size="11">permission, scope</text>
<text x="225" y="54" font-weight="700">2. Recon</text><text x="225" y="74" font-size="11">OSINT, public info</text>
<text x="370" y="54" font-weight="700">3. Scanning</text><text x="370" y="74" font-size="11">which doors are open</text>
<text x="517" y="54" font-weight="700">4. Vuln analysis</text><text x="517" y="74" font-size="11">which locks are weak</text>
<text x="517" y="174" font-weight="700">5. Exploitation</text><text x="517" y="194" font-size="11">prove the weakness</text>
<text x="370" y="174" font-weight="700">6. Post-exploit</text><text x="370" y="194" font-size="11">how far from inside</text>
<text x="225" y="174" font-weight="700">7. Report</text><text x="225" y="194" font-size="11">findings and fixes</text>
</g>
<g stroke="#5b6b67" stroke-width="1.5" marker-end="url(#arr15)">
<line x1="145" y1="58" x2="158" y2="58"/><line x1="290" y1="58" x2="303" y2="58"/><line x1="435" y1="58" x2="448" y2="58"/>
<line x1="517" y1="86" x2="517" y2="148"/>
<line x1="450" y1="178" x2="437" y2="178"/><line x1="305" y1="178" x2="292" y2="178"/>
</g>
<path d="M160 178 L80 178 L80 90" fill="none" stroke="#2e8b57" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#arr15)"/>
<text x="20" y="232" fill="#2e8b57" font-size="11">Test again after fixes (retest)</text>
</svg>
<figcaption>Seven steps of a pentest. The blue steps search, the orange steps carefully prove, and the green step is the real product: the report.</figcaption>
</figure>

<div class="box math" markdown="1">
<span class="t">Key idea</span>

Professionals don't invent their own steps each time. They follow published methodologies so tests are complete and repeatable:

- **PTES** (Penetration Testing Execution Standard) has seven sections: pre-engagement interactions, intelligence gathering, threat modeling, vulnerability analysis, exploitation, post-exploitation and reporting. Marcus's whiteboard is close to it.
- **NIST SP 800-115**, the *Technical Guide to Information Security Testing and Assessment*, describes penetration testing in four phases: planning, discovery, attack and reporting.

Different names, same spine: get permission, learn, probe, prove carefully, write it up.
</div>

## Step 1: Planning

The paperwork above is step one. One more choice is made here: how much the tester knows in advance.

| Type | What the tester knows | Like |
|---|---|---|
| **Black box** | Almost nothing, just the team's name and website | An outside stranger |
| **Gray box** | Some things, like an ordinary user's login | An attacker holding a stolen password |
| **White box** | Everything: network layout, site code, settings | Finds the most holes in the least time |

They chose gray box. Sami explained to Maya, "Remember [Chapter 9](09-malware.html)? Leo's cracked video editor stole saved passwords. So we assume an attacker has one ordinary login, a volunteer's Shop Manager account. The question is how far that login can go."

Leo, on a video call from his house, groaned. "I'm never living that down."

## Step 2: Reconnaissance (recon)

**Reconnaissance**, or recon, means gathering information before an attack. A burglar walks around the block first: when does the dog sleep, is there a back window? Recon comes in two kinds:

- **Passive recon**: learning about the target without touching it, from information anyone can see. A big part of this is **OSINT** (open-source intelligence): search engines, social media, public domain records.
- **Active recon**: interacting with the target directly, for example sending requests to its server. This leaves traces in the target's logs.

Until lunch, Marcus did only passive recon. He sent not a single packet to the team's servers. Then he read out his notes, and Mom stopped smiling:

- The site's "Meet the Team" page shows every member's first name, grade and photo. Leo's public profile is linked from it.
- Leo's public post from two weeks ago: "New editing laptop for the team, let's gooo," with the team account tagged.
- The site's page source names WordPress and several plugins, with version numbers.
- Public **certificate transparency** logs ([Chapter 7](07-https.html)) list every certificate issued for the team's domain. One name stood out: `old.mapleridgebots.example`. When the team moved to the cloud in [Chapter 11](11-cloud.html), they pointed the main site to the new home, but the old copy at the previous host was never switched off.

(All findings about the team are part of the story.)

"None of this is hacking," Marcus said. "It was all lying in the open. A scammer would start right here and message Leo: 'Hey Leo, the new laptop needs this plugin for the team's video tool.' Remember spear phishing in [Chapter 3](03-phishing.html)?"

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Of Marcus's four recon findings, which do you think is the most dangerous, and why? Suggest one fix for each.

<details markdown="1"><summary>Show answer</summary>

Many people would pick the forgotten `old.` copy. Nobody updates what everybody forgot, and an old copy may still hold real customer orders or an old admin password. Fix: export anything needed, then delete the old site and its DNS name completely.

The others: showing first names is normal, but the team should know that a message using their name can still be fake. Leo can make his profile private and stop tagging the team in posts about equipment. Plugin versions can be hidden, but the real fix is to always run the latest version, so knowing the version gives an attacker nothing.
</details>
</div>

## Step 3: Scanning and enumeration

Now the active work began. **Scanning** means checking which machines are running and which doors are open on them. Remember ports from [Chapter 4](04-internet.html): a server is like a big building, and each service sits behind its own numbered door. Websites usually use door `443`, the remote-login service SSH uses `22`.

The best-known port scanner is **Nmap**, free and open source. It knocks on each door and records the answer:

| State | Meaning |
|---|---|
| `open` | The door is open, a service is waiting behind it |
| `closed` | You can reach the door, but no one is inside |
| `filtered` | Something in the way, usually a firewall, blocks the knock, so you can't tell |

The Nmap project runs a practice server, `scanme.nmap.org`, and gives everyone permission to scan it with Nmap. A first command to learn with looks like this:

```bash
nmap scanme.nmap.org
```

Even there, there are rules: the permission covers Nmap scans only, not exploits or attacks that could knock it over, and the project asks people not to run more than about a dozen scans a day. The details are on [nmap.org](https://nmap.org). Scanning your own home router is fine too, because it's your own network.

Following the authorization letter, Marcus scanned the team's cloud server. Part of the result looked like this (a story example with a documentation address):

```text
Nmap scan report for 203.0.113.25
PORT     STATE    SERVICE
22/tcp   open     ssh
80/tcp   open     http
443/tcp  open     https
3306/tcp open     mysql
```

"Look at that last line," he said. "`3306` is the MySQL database. Your website talks to its database from inside the cloud. That door doesn't need to be open to the whole world. When the database was set up during the move, someone opened its firewall rule to 'anywhere' to get it working and never closed it. It's like leaving the cash box on the sidewalk. It's locked, but anyone can walk up and try keys."

After scanning comes **enumeration**: for each open door, listing exactly what software runs behind it, which version, which usernames. Marcus also found that the site's login page let him try wrong passwords as many times as he liked, with no slowdown.

At home, the scan from inside the network was mostly good news. The old remote-access tool from the ransomware night was gone, the doorbell and console sat on the separate IoT network from [Chapter 5](05-network.html), and Mom's laptop showed no open doors at all. One thing stood out: the router still had **WPS** switched on, a push-button pairing feature with a history of weaknesses.

## Step 4: Vulnerability analysis

Now Marcus had a list: which software, which version, which settings. Next, he checked which of them were weak.

Known vulnerabilities have a worldwide catalog where each one gets an ID: a **CVE** (Common Vulnerabilities and Exposures) number like `CVE-year-number` ([Chapter 8](08-device.html)). If an old plugin version has a known CVE, that's an open invitation to attackers.

A **vulnerability scanner** automates much of this matching. But scanners make mistakes: they report problems that aren't there (false positives, just like alerts in [Chapter 12](12-soc.html)). So a good pentester checks each result by hand.

Marcus confirmed three things: an old version of a contact-form plugin with a known vulnerability; the forgotten `old.` site running a WordPress version two years out of date; and, on the main site, a store-settings plugin that let a Shop Manager change settings that only admins should touch.

## Step 5: Exploitation (the idea)

**Exploitation** means actually using a weakness to get in. In a pentest the goal is not theft but **proof**: "This isn't only a theory, it really works."

Professionals are extremely careful at this step:

- Only inside the scope, following the rules of engagement.
- Only as much as needed for proof. Instead of downloading the customer list, show that downloading it was possible.
- If something might break, ask the owner first.

The most memorable "exploit" of the weekend wasn't in any software. With everyone's consent, Marcus had sent the team and Mom a fake message on Wednesday: "Robotics state regional: registration closes tonight, confirm your team spot here." The link went to his own harmless page, which only counted who clicked and saved nothing anyone typed. Out of fourteen people, two clicked (story numbers).

Who? Everyone looked at Leo. But Leo had forwarded the message to Ms. Carter within a minute: "This looks phishy, the regional site doesn't use that address." He was the first to report it.

One of the two clicks was Maya's.

Maya went red. "I was at practice, I was in a hurry, and it said tonight!"

Mom laughed so hard she had to put her coffee down. "The girl who taught this whole house about phishing."

"That's the real value of the test," Marcus said. "Not to embarrass anyone, but to learn. Urgency beats experts too. And look at Leo: the person who once clicked everything is now the first to catch it. Also notice what saved you, Maya: you have a passkey on the team account now. Even if you'd typed something on my page, there was no password to steal."

## Step 6: Post-exploitation (the idea)

Once inside, what does an attacker do next? Answering that is **post-exploitation**. These ideas matter because SOC analysts hunt for exactly these behaviors:

| Idea | Meaning | House comparison |
|---|---|---|
| **Privilege escalation** | Going from an ordinary user to admin | Getting into the living room and finding the key to the owner's safe |
| **Lateral movement** | Moving from one machine to others on the network | Walking from one room to the next |
| **Persistence** | Leaving a hidden way to get back in later | Leaving a window unlatched on the way out |

In a pentest, these happen only within the agreement, and at the end the tester removes everything they placed, so the test itself leaves no new holes. This cleanup is written into the report too.

Marcus showed one path: with the gray-box Shop Manager login, the store-settings plugin could be used to create a new admin account. He proved the path with a screenshot of the permission screen, stopped there, and changed nothing. He also noted that the forgotten `old.` site used the same database password as the new one, which meant one break-in could lead straight to the other.

## Step 7: The report

Sunday evening Marcus said, "The real product of a pentest is the report. If the holes aren't explained clearly, they won't get fixed, and the whole test was wasted."

A good report has:

- **Executive summary**: for the owners, one page, no jargon. Overall picture, top three risks.
- **Each finding**: what was found, how it was proven, what damage it could cause, how severe it is, and how to fix it.
- **Positive findings**: what is already done well, so nobody undoes it.
- **Cleanup notes**: what the tester left and how it was removed.

A popular way to rate severity is **CVSS** (Common Vulnerability Scoring System). Its current version, CVSS v4.0, was published by FIRST in 2023. It gives a vulnerability a score from 0 to 10, and the score maps to a rating:

| CVSS score | Rating |
|---|---|
| 0.0 | None |
| 0.1 to 3.9 | Low |
| 4.0 to 6.9 | Medium |
| 7.0 to 8.9 | High |
| 9.0 to 10.0 | Critical |

The score you usually see in public is the **base** score, which v4.0 labels **CVSS-B**: how bad the flaw is in general. Version 4.0 also lets you add **threat** information (is anyone exploiting it right now?) and **environmental** information (how much does it matter in your setup?), giving labels like CVSS-BT or CVSS-BTE. For an organization the real risk also depends on its own situation, the likelihood × impact from [Chapter 14](14-risk-law.html). A good report considers both.

Marcus's findings table (ratings are the story's, based on the team's situation):

| Finding | Rating | Fix |
|---|---|---|
| Shop Manager can become admin (store-settings plugin) | High | Update the plugin, remove unused plugins, review roles |
| Database port `3306` open to the internet | High | Close the firewall rule, allow only the web server |
| Forgotten `old.` site with old WordPress and a shared database password | High | Delete the old site and its DNS name, change the password |
| Unlimited login attempts | Medium | Rate limiting, passkeys or MFA for every account |
| Simulated phishing: 2 of 14 clicked | Medium | Short refreshers, report button, passkeys everywhere |
| WPS on at home | Medium | Turn WPS off |
| Team equipment details in public posts | Low | Privacy settings, a team social media guideline |
| Positive: backups, IoT network, no remote access tool | Good | Keep it that way |

The next weekend Maya, Jess and Sami fixed everything. Then Marcus came back to check the fixes, which is called a **retest**.

## Scan, pentest, red team: what's the difference?

Jess asked, "Sami said her bank has a red team. Is that a pentest too?"

| | Vulnerability scan | Pentest | Red team |
|---|---|---|---|
| What | Automated tools list known weaknesses | People find and prove as many holes as possible within a scope | Act like a real attacker to reach one goal, quietly |
| Question | "Which known weaknesses do we have?" | "Where are the holes, and how bad?" | "If a real attack came, would we notice and stop it?" |
| Time | Minutes to hours, regularly | Days to weeks | Weeks to months |
| Who knows | Everyone | Usually the IT team | Very few people, so the blue team's real response is tested |

"When the red team and the blue team sit together, attack, watch, and fix in real time, some people call it **purple teaming**," Sami added.

For a small team website and a home office, regular scans plus an occasional small pentest is plenty. Red teams are for large organizations with their own SOC, like Sami's bank.

## Bug bounties and coordinated disclosure

Remember Mr. Cho in [Chapter 10](10-web.html), who found he could see other families' addresses by changing an order number? He didn't publish it. He told the team privately. That's **responsible disclosure**, now often called **coordinated disclosure**: tell the owner privately first, give them time to fix it, and only then, if needed, talk about it publicly. The team's site now publishes a security contact in a `security.txt` file for exactly this.

Many large organizations run a formal version called a **bug bounty**: "You may test these systems, under these rules. Report what you find, and we'll pay a reward based on severity." Good programs include **safe harbor** language: a promise not to take legal action against researchers who follow the rules in good faith.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

A bug bounty's published rules are your permission slip, so follow every condition: which domains are in scope, which techniques are banned, how much data you may look at. Safe harbor covers only testing that follows those rules, and it comes from that organization alone. It doesn't bind other companies, and it can't change the law.

The US Justice Department's 2022 charging policy tells federal prosecutors not to charge good-faith security research under the CFAA. That is guidance for prosecutors, not a license: it creates no enforceable right, and it doesn't cover state charges or lawsuits.

If an organization has no bug bounty or disclosure program, saying "I found a hole, now pay me" sounds like extortion and can bring serious legal trouble. And if you happen to notice a weakness, like Mr. Cho did, stop poking, take no one's data, and tell the owner.
</div>

## Where to practice legally

Mom looked worried. "So where is Maya supposed to learn? Everything needs permission."

Marcus grinned. "There are whole playgrounds built for this, where breaking things is the point."

| Where | What |
|---|---|
| **CTF** (Capture The Flag) competitions | Security puzzles; solve one and you get a secret "flag". For beginners, picoCTF by Carnegie Mellon University is excellent and free. Since May 2026 its practice site is called the [CyLab Security Academy](https://cylabacademy.org) (the old picoctf.org address leads there), and it still runs an annual competition for US middle and high school students |
| [TryHackMe](https://tryhackme.com) | Step-by-step lessons and labs in the browser. Many rooms are free |
| [Hack The Box](https://www.hackthebox.com) | Deliberately vulnerable machines, a bit more advanced |
| [PortSwigger Web Security Academy](https://portswigger.net/web-security) | Free web security labs |
| OWASP Juice Shop, DVWA | Deliberately vulnerable websites you run on your own computer |
| `scanme.nmap.org` | Nmap practice target, within its rules |
| Your own home lab | Virtual machines on your own computer, see below |

<div class="box lab" markdown="1">
<span class="t">Hands-on: your own home lab</span>

An ordinary computer, ideally with at least 8 GB of RAM, is enough to start. Ask a parent before installing software on a family computer.

1. Install **VirtualBox** (free). It runs separate "pretend computers", called virtual machines, inside your computer.
2. In one virtual machine, install a Linux. There are Linux versions made for security work, such as Kali Linux. For the command-line basics, see [Deep dive: the Linux command line](t-2-linux.html).
3. In another virtual machine, run a deliberately vulnerable target, such as Metasploitable or OWASP Juice Shop. These exist for practice.
4. Most important: set the virtual machines' network to **Host-only** or **Internal Network**, so the vulnerable machine can't reach the internet or other devices in your home.
5. From your Linux machine, run Nmap against the vulnerable machine. Which ports are open? Which services? Write it down as if you were writing a pentest report, executive summary included.

This lab is yours, so break anything you like inside it. Not a single packet outside it.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

That night Ayaan said, "My friend's Minecraft server keeps lagging. I'll scan it with Nmap and find the problem for him. That's helping!" If you were Marcus, what would you tell Ayaan?

<details markdown="1"><summary>Show answer</summary>

Good intention, wrong method. The server isn't Ayaan's, and nobody who runs it gave him written permission. His friend may not even own the machine: many game servers are rented from a hosting company, which would see the scan as an attack, and its rules may ban scanning outright. Being twelve doesn't change any of this. The right way: tell his friend what he suspects, and let whoever runs the server check it or ask the host. To practice, Ayaan can use his own home lab with a parent's help, `scanme.nmap.org`, or the beginner rooms on TryHackMe.
</details>
</div>

<quiz>
Q: What is the main difference between an ethical hacker and a criminal hacker?
- The ethical hacker uses better tools
- The ethical hacker only looks and never takes anything
+ The ethical hacker has the owner's written permission and an agreed scope
- The ethical hacker only works at night
Why: The techniques can be almost the same. Legality comes from the owner's written permission and staying inside the scope. "Just looking" without permission is still a crime.

Q: Why were Venmo's and the payment processor's systems out of scope for Marcus's test?
+ They belong to those companies, and the family and team can only authorize testing of what they own
- They're perfectly secure, so testing them is pointless
- Testing them would take too long
- Marcus doesn't use Venmo
Why: Only the owner, or someone responsible for a system, can give permission. The team uses Venmo but doesn't own its servers.

Q: Searching social media, public records and certificate transparency logs without sending anything to the target's servers is called what?
- Exploitation
- Port scanning
- Privilege escalation
+ Passive recon, or OSINT
Why: Passive recon doesn't touch the target directly; it uses information that's already public. Scanning is active.

Q: In an Nmap result, what does a port marked `filtered` usually mean?
- A service is running on the port
- Nothing is on the port, but you can reach it
+ Something in the way, often a firewall, is blocking the probe, so the state can't be determined
- The port is infected with a virus
Why: open means a service is waiting, closed means reachable but empty, and filtered means the answer is being blocked.

Q: A vulnerability has a CVSS v4.0 base score of 8.1. What is its rating?
- Medium
+ High
- Critical
- Low
Why: 7.0 to 8.9 is High. Critical starts at 9.0. The rating bands are the same as in CVSS v3.1.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **Ethical hacking** means security testing with the owner's **written permission**, inside an agreed **scope**, following rules. Getting in without permission, even with good intentions, is a crime under the CFAA and state laws, and being a minor doesn't change that.
- Paperwork: authorization letter, rules of engagement, NDA. You can only authorize testing of what you own. Simulated phishing on students needs parents' consent and must collect nothing.
- Pentest steps: planning, recon (OSINT), scanning and enumeration, vulnerability analysis, exploitation, post-exploitation, report, then retest. Published methodologies include **PTES** and **NIST SP 800-115**.
- **Nmap** shows port states: open, closed, filtered. Practice on `scanme.nmap.org` within its rules, and in your own isolated lab.
- Exploitation aims at proof, not damage. Testers clean up everything they placed.
- The report is the real product: summary, findings, **CVSS** ratings (v4.0: base, threat, environmental), fixes and positive findings.
- Vulnerability scans, pentests and red teams answer different questions. Purple teaming brings attack and defense together.
- **Coordinated disclosure** and **bug bounties**: follow the rules, tell the owner privately. Safe harbor covers only in-scope, good-faith work.
- Practice: picoCTF (now CyLab Security Academy), TryHackMe, Hack The Box, PortSwigger, Juice Shop and your own home lab, isolated from the internet.
</div>

<p class="cliff">Marcus was packing his backpack. For two days Maya had sat beside him, writing down every step, and she had even caught two typos in his report draft. At the front door she suddenly said, "Marcus, Sami, I want to do this for a living. Where do I start?" Behind her, Mom leaned against the kitchen doorway and tried, not very hard, to hide a smile.</p>
