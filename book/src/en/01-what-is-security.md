title: What Is Cybersecurity, Anyway?
subtitle: A stolen team account during fundraiser week, and the first lesson in security
short: What is security
---
Fundraiser week. In two days the **Maple Ridge High School** robotics team would open its season with a launch party, and the new team T-shirts would go on sale. The Rahman family's kitchen table in Maple Ridge, a suburb of Columbus, Ohio, had disappeared under a laptop and a stack of order forms.

**Maya Rahman**, 16, a junior, ran the team's Instagram, **@mapleridgebots**, and its fundraiser website, `mapleridgebots.example`, where parents and grandparents bought T-shirts and made donations. It was 11 p.m. on Thursday. Her mom, **Nasreen**, was in the spare-room office finishing a client's month-end books. Her dad, **Karim**, was on night shift at the hospital. Her little brother, **Ayaan**, 12, was supposed to be asleep and was very obviously playing a video game with the sound turned down.

Maya was scheduling Saturday's posts when a message landed in the team's inbox.

It came from an account called **"Meta Support"**. The profile picture was the familiar blue logo. The message said:

> "Notice: Your account has been reported for copyright infringement. If you do not appeal within 24 hours, your account will be permanently removed. Submit your appeal here."

Maya's stomach dropped. Two days before launch? She tapped the link. A page opened that looked exactly like an Instagram login screen: logo, colors, "Confirm your identity to continue." She typed the team's username and password. The next page said, "Enter the 6-digit code we sent to your phone." A real text arrived with a real code. She typed that in too.

The last page said: "Thank you. Your appeal has been submitted. We will review it within 48 hours."

Maya closed the laptop and went to bed, relieved.

## The morning after

At 6:40 a.m. her phone buzzed. It was **Jess Kim**, her best friend and teammate.

"Why is our account called **MapleRidge Merch Official**?? And why are we selling hoodies???"

Maya opened Instagram. It asked her to log in. She typed the password. Wrong. She tried again. Wrong. On Jess's phone they found the account: same followers, same photos, new name. At the top sat a new post:

> "Pre-order the new 2026 season hoodie! Only $45, limited stock. Pay by Venmo to @mrbots-merch and write your kid's name in the note."

Below it were dozens of comments from parents. "Ordered two!"

By 7:30 the kitchen was full of phones. Mom had a text from a team parent asking whether the hoodie was real. **Ms. Carter**, the robotics coach, emailed: "Maya, is this us?" **Leo Martinez**, the teammate who edits the team videos, called to say he had already reshared the post to his own story. "It looked legit! It had our logo!"

Ayaan stood in the doorway in his pajamas. "That's what happened to my game account last year."

Three parents had already sent $45 each (all the story's numbers). Mom put down her coffee and picked up her phone. "I'm calling Sami."

## Sami arrives: put out the fire first

**Samira "Sami" Haque** is Maya's cousin. She is 27 and works as a security analyst in the **SOC** *(Security Operations Center)* of a regional bank in Columbus. In plain words, her job is to watch the bank's computers and networks day and night and to spot anyone causing trouble. It was Saturday, her day off. She was there in thirty minutes.

She asked one question before she even sat down. "Story later. Maya, can you still get into the team's Gmail?"

"Yes. Why?"

"Because that Gmail is the key that gets the Instagram back. If the thief gets the email too, everything gets much harder. And if the password is the same in both places..." She didn't finish. She pulled the laptop toward her.

Over the next two hours, Jess wrote down everything Sami did:

1. **Save the email first.** The team Gmail got a new, long password used nowhere else. On Google's security page they checked for sign-ins from unknown devices, and confirmed that the recovery phone number and recovery email still belonged to Maya and Ms. Carter.

2. **Use the official recovery route only.** On Maya's own phone, the one she always used for the account, they opened Instagram's official help page for hacked accounts, `instagram.com/hacked`, and chose the option for a hacked account. The thief had changed the password but had not yet removed the team Gmail, so a login link arrived there. The account was back.

3. **Throw the thief out.** They changed the password again, logged the account out of every other device, checked that the email and phone on the account were the team's, removed anything the thief had added, restored the old name and bio, deleted the fake post and turned on two-step login.

4. **Warn people.** A pinned post and a story went up, and Ms. Carter emailed every team family from the school email: "Our team never sells anything through DMs and never asks you to pay a new Venmo account. Orders are only taken at mapleridgebots.example. If you paid @mrbots-merch, contact Venmo through the app and call your bank today."

5. **Report it.** They reported the fake "Meta Support" account and the scam Venmo account inside each app and saved screenshots of everything as evidence. Mom helped the three parents file a report with the Federal Trade Commission at [ReportFraud.ftc.gov](https://reportfraud.ftc.gov). There is a whole chapter on reporting scams later ([Chapter 3](03-phishing.html)).

By noon the account was back. Mom, a freelance bookkeeper who compares everything to a household budget, made a decision. "Those three families get their $45 back from me, plus a free T-shirt. Money you can earn back. Trust is harder."

<div class="box warn" markdown="1">
<span class="t">Careful: the "recovery hacker" is a second trap</span>

When people lose an account, they ask for help online. Within minutes, someone replies: "DM me, I can get your account back in one hour for $200." Almost all of these are another group of scammers. They take the money, often ask for more personal details, and give nothing back. Use only the platform's **official** recovery route. And know that official recovery does not always take two hours like in this story. Sometimes it takes days. That is exactly why preparing ahead of time matters, and preparing ahead is what this book is about.
</div>

That evening, over takeout, Mom asked, "Sami, it's a high school robotics team. Who would bother attacking *them*? And when people say 'cybersecurity', what do they actually mean?"

Sami put down her fork. "Let's start from the beginning."

## What cybersecurity actually means

"Aunty, why do you keep your clients' paper files in a locked cabinet?"

"So nobody reads them who shouldn't."

"Why do you check that every client's ledger balances at the end of the month?"

"So nobody can change a number without me noticing."

"And why do you answer the phone when a client calls in tax season?"

"Because if I can't open their books when they need them, I'm useless to them!"

Sami smiled. "Doing those same three jobs for computers, phones, networks and the information on them is cybersecurity."

<div class="box math" markdown="1">
<span class="t">Key idea: cybersecurity</span>

**Cybersecurity** is the knowledge and habits that protect computers, phones, networks, apps and the **information** inside them from being stolen, damaged, misused or made unavailable. It includes machines and software, and, most importantly, **people**: what they know, what they do and which rules they follow. It also includes the physical world, because a stolen laptop or an unlocked door can undo the best password.
</div>

"So it's not only a job for computer people," Mom said.

"Not at all. Last night nobody broke a machine. The thief got Maya to open the lock for them. Half of security is technology. The other half is human habits."

## The three pillars: confidentiality, integrity, availability

Sami drew a triangle on the back of an order form. "Security people all over the world start with these three words. From their first letters, people call it the **CIA triad** *(CIA Triad)*. It has nothing to do with the spy agency."

<figure>
<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<polygon points="300,40 110,290 490,290" fill="#e8eef7" stroke="#1d4e89" stroke-width="2.5"/>
<circle cx="300" cy="40" r="26" fill="#1d4e89"/><text x="300" y="45" text-anchor="middle" fill="#fff" font-weight="700">C</text>
<circle cx="110" cy="290" r="26" fill="#c0561f"/><text x="110" y="295" text-anchor="middle" fill="#fff" font-weight="700">I</text>
<circle cx="490" cy="290" r="26" fill="#2e8b57"/><text x="490" y="295" text-anchor="middle" fill="#fff" font-weight="700">A</text>
<text x="340" y="36" fill="#1d4e89" font-weight="700">Confidentiality</text>
<text x="340" y="54" fill="#5b6b67">only the right people see it</text>
<text x="20" y="196" fill="#c0561f" font-weight="700">Integrity</text>
<text x="20" y="214" fill="#5b6b67">nobody can quietly</text>
<text x="20" y="232" fill="#5b6b67">change it</text>
<text x="470" y="196" fill="#2e8b57" font-weight="700">Availability</text>
<text x="470" y="214" fill="#5b6b67">there when</text>
<text x="470" y="232" fill="#5b6b67">you need it</text>
<text x="300" y="185" text-anchor="middle" fill="#1f2d2b" font-weight="700">The team's information</text>
<text x="300" y="205" text-anchor="middle" fill="#5b6b67">families, orders, money</text>
</svg>
<figcaption>The CIA triad: the three pillars of security. Break one and the whole building leans.</figcaption>
</figure>

| Pillar | Meaning | Fundraiser example | When it breaks |
|---|---|---|---|
| **Confidentiality** | Information reaches only people who are allowed to see it | Parents' emails and phone numbers, buyers' addresses, Maya's password | A scammer gets the parent list and starts texting families |
| **Integrity** | Information can't be changed without permission, and changes get noticed | The Venmo handle on the website, T-shirt prices, the order records | Someone quietly swaps the team's Venmo handle for their own, and money goes to the thief |
| **Availability** | Information and services are there when they're needed | The website and Instagram working during launch week | The site is down on launch night and buyers give up |

Maya translated it into school. "Confidentiality is my locker combination. Integrity is nobody changing my grade. Availability is the school bus actually showing up."

"Exactly. And the three can pull against each other. Ten locks on your locker raise confidentiality, but if opening it takes three minutes, availability drops. Good security is a balance."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Which CIA pillars broke during the account theft? Find one event for each.

<details markdown="1"><summary>Show answer</summary>

All three.

- **Confidentiality:** the thief got Maya's password and code, and could read private messages from parents in the team's inbox.
- **Integrity:** the name changed and a fake post went up that parents believed.
- **Availability:** the team couldn't get into its own account in its busiest week.

One incident often breaks all three, which is why security planning looks at all three sides.
</details>
</div>

## Assets, threats, vulnerabilities, risk

"Four more words, and then you can talk like a security person," Sami said. She used the team's fundraiser for every example:

| Word | Meaning | Fundraiser example |
|---|---|---|
| **Asset** | Something valuable enough to protect | The Instagram account, the team Gmail, the website, the parent contact list, the team laptop |
| **Threat** | Someone or something that could cause harm | Scam groups, malware, a stolen phone, even a fire or a flood |
| **Vulnerability** | A weakness that lets harm in | The same password everywhere, a laptop that never gets updates, a "tap every link" habit |
| **Risk** | The chance that a threat uses a vulnerability to harm an asset, and how bad that harm would be | The account getting stolen in launch week and families losing money |

"Use all four in one sentence," Sami said.

Maya thought. "The **Instagram account** is the asset. The **scammer** is the threat. My **rushing to tap the link** was the vulnerability. And the **chance of losing the account during launch week, plus how bad that would be**, is the risk."

"You pass."

> A vulnerability is a broken lock on a window. A threat is a burglar in the neighborhood. A broken lock and no burglar: low risk. A burglar but a strong lock: low risk. Both together, with something valuable inside: that's when risk is high.

### A rough way to measure risk

"We can't fix everything at once," Mom said. "Which first?" Spoken like a bookkeeper.

"Ask two questions," Sami said. "One: how **likely** is it to happen? Two: if it happens, how big is the **impact**? Multiply them and you get a rough order."

<div class="box math" markdown="1">
<span class="t">Key idea: a rough risk score</span>

**Risk ≈ Likelihood × Impact**

Small organizations often score both from 1 to 5, where 1 means very low and 5 means very high. The bigger the product, the sooner you deal with that risk. It isn't precise math. It's a way to talk things through and agree on priorities.
</div>

They scored a few events together (the numbers are the family's own guesses, part of the story):

| Event | Likelihood (1–5) | Impact (1–5) | Risk |
|---|---|---|---|
| The account gets stolen again | 4 | 5 | **20** |
| The team laptop is stolen from the lab | 2 | 3 | 6 |
| The website is down for a day in launch week | 3 | 3 | 9 |
| A fire in the robotics lab | 1 | 5 | 5 |

"Account theft is at the top, so passwords and logins come first. A fire is unlikely but terrible, so we don't forget it either. We'll go much deeper in [Chapter 14](14-risk-law.html)."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Ayaan uses one password for all his game accounts. His game accounts hold no money, just some skins. Mom says, "His risk is low. Impact is 1." Is she right?

<details markdown="1"><summary>Show answer</summary>

Not quite. The game account alone may have a low impact. But if Ayaan uses the **same password** for his email or the family laptop, then a leak from one game site lets a thief into his email too. And his email can probably reset lots of other accounts. When you measure risk, ask what **else** you lose when you lose one thing. That question is the whole next chapter.
</details>
</div>

## Who attacks, and why

"Now your first question," Sami said to Mom. "Who would bother with a robotics team?"

"Yes. I don't get it."

"Aunty, when someone goes fishing with a big net, are they after one particular fish? No. They throw the net and keep whatever comes up. Most cybercriminals work like that. They send the same message to thousands of accounts. If one in a hundred taps the link, they win. Last night Maya was a fish in the net. Nobody picked the team on purpose."

Mom was quiet. It was uncomfortable, but it was true.

Sami listed the kinds of attackers:

| Who | What they want | How they work |
|---|---|---|
| **Cybercriminals** | Money | Phishing, fake offers, stealing and selling accounts, ransomware. By far the most common. |
| **Hacktivists** | To push a political or social message | Defacing websites, leaking data, knocking sites offline |
| **Insiders** | Revenge, greed, or plain carelessness | A former volunteer whose password still works, or a teammate who sends a file to the wrong person |
| **State-sponsored groups** | Spying, money for a government, damage to another country's systems | Long, patient, highly skilled attacks |
| **Script kiddies** | Fun, bragging rights | Run tools they found online without understanding them. Low skill, but enough for an unprotected site |

"Are government hackers real?" Jess asked.

Mom answered before Sami could. "I remember the news from Dhaka. 2016. Bangladesh Bank."

Sami nodded. "Attackers got into the bank's own computers and used the SWIFT international payment system to send fake transfer orders. About 81 million dollars was lost, much of it never recovered. US investigators later tied it to a hacking group linked to North Korea. Bank SOCs still learn from it."

"They won't come for a T-shirt sale," Mom said.

"No. Your real danger is the first row: criminals after money. And the third row: an insider is usually not a bad person, just a careless one." Sami glanced at Leo on video call, who was at that moment opening a link promising free game credits. He saw her face and closed it.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

In this book we learn how attacks work so we can stop them. But getting into someone's account, computer or network without permission, or even trying to, is a crime in the US and almost every other country. In the US that includes the federal Computer Fraud and Abuse Act and state laws. "I was just looking" or "it was a joke" is not a defense, and being a teenager does not make it legal. Practice what you learn only on your own devices, your own network, or on practice platforms built for exactly that purpose.
</div>

## Defense in depth

"Then buy a lock nobody can break," Mom said.

Sami laughed. "That lock doesn't exist. Think about Maya's school. Locked front doors. Visitors check in at the front office for a badge. Students need a hall pass during class. Lockers have combinations. The bake sale money goes in the office safe.

"An intruder has to get past all of those layers. Each one costs time and raises the chance of getting caught. If one fails, the next is still standing. That's **defense in depth** *(Defense in Depth)*."

<figure>
<svg viewBox="0 0 600 330" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="20" y="20" width="560" height="290" rx="14" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/>
<rect x="70" y="60" width="460" height="230" rx="12" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<rect x="120" y="100" width="360" height="170" rx="10" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<rect x="170" y="140" width="260" height="110" rx="8" fill="#ffffff" stroke="#2e8b57" stroke-width="2"/>
<text x="34" y="44" fill="#7b5cc4" font-weight="700">1. People and habits: check links, never share codes</text>
<text x="84" y="84" fill="#c0561f" font-weight="700">2. Accounts: long passwords + MFA</text>
<text x="134" y="124" fill="#1d4e89" font-weight="700">3. Devices: updates, screen lock</text>
<text x="300" y="178" text-anchor="middle" fill="#2e8b57" font-weight="700">4. Data</text>
<text x="300" y="198" text-anchor="middle" fill="#5b6b67">encryption, backups</text>
<text x="300" y="232" text-anchor="middle" fill="#1f2d2b" font-weight="700">Families and orders</text>
</svg>
<figcaption>The team's digital "school building". Even if an outer layer fails, the inner layers stop or slow the intruder.</figcaption>
</figure>

Sami matched school to screens:

| At school | In the team's digital world | Chapter |
|---|---|---|
| The front office that questions strangers | The habit of questioning every link, call and message | Chapter 3 |
| Locked doors and lockers with combinations | Long passwords and two-step login (MFA) | Chapter 2 |
| The fence around the school | The router and firewall | Chapters 4, 5 |
| Fixing a broken window | Keeping laptops and phones updated | Chapter 8 |
| The office safe | Encrypting information | Chapters 6, 7 |
| Security cameras in the halls | Login alerts and monitoring | Chapter 12 |
| Copies of the important records, kept off site | Backups | Chapters 11, 13 |

"How many layers did the team have last night?" Sami asked.

Maya went a little red. "One password and the code on my phone. And I typed the code into the thief's page myself."

"Having the code turned on was a good thing. Why it didn't work this time, and which kind of login does work against this trick, is the next chapter."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Suppose the team Gmail had a different password from the Instagram account, and the thief never got into the Gmail. In defense-in-depth terms, how did that different password save the team?

<details markdown="1"><summary>Show answer</summary>

The Instagram layer fell, but the Gmail layer was still standing, and the Gmail was the key to getting Instagram back. With the Gmail, the thief could have changed the account's recovery email, and getting the account back would have been far harder. The point of defense in depth is that one failure shouldn't bring everything down. That's why the recovery email deserves the strongest protection of all.
</details>
</div>

## Security you can touch: the physical layer

"Is it all screens and passwords?" Jess asked.

"No. Some of the easiest attacks are physical." Sami counted on her fingers.

- **The lab laptop.** Logged in to the team accounts, on a bench, door propped open after school. Anyone could post as the team or carry it out. Lock the screen and the door.
- **Sticky notes.** A password on the monitor belongs to everyone who walks in.
- **Shoulder surfing.** Typing a password while someone stands behind you.
- **Paper.** Printed order lists with home addresses in the recycling bin. Shred them.
- **Tailgating.** Following someone through a locked door. People hold doors to be polite, and attackers count on it.

"A stolen laptop with no screen lock beats the strongest password in the world," Sami said.

## People, process, technology

Jess had been taking notes the whole time. "So if the team buys really good antivirus, are we done?"

"Antivirus is one layer. Security stands on three legs, like a stool."

- **People**: what they know and do. If Leo taps every link, the most expensive software will lose.
- **Process**: the team's rules, like "Orders only through the website" and "Only two people have Instagram admin access."
- **Technology**: password managers, MFA, updates, firewalls, backups.

"If one leg is short, the stool wobbles. Security isn't bought once. It's a habit, like brushing your teeth."

## A map for the whole job: the NIST Cybersecurity Framework

"At the bank, we don't just react," Sami said. "We use a map so we don't forget whole areas of the job. A popular one is the **NIST Cybersecurity Framework** *(CSF)*. NIST is the US National Institute of Standards and Technology. Version 2.0 came out in February 2024, and it's meant for every kind of organization, from huge companies to small schools and nonprofits. It sorts the work into six functions."

<figure>
<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<circle cx="300" cy="160" r="135" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/>
<circle cx="300" cy="160" r="52" fill="#7b5cc4"/>
<text x="300" y="156" text-anchor="middle" fill="#fff" font-weight="700">Govern</text>
<text x="300" y="174" text-anchor="middle" fill="#fff" font-size="12">who decides</text>
<rect x="250" y="22" width="100" height="36" rx="8" fill="#e8eef7" stroke="#1d4e89"/><text x="300" y="45" text-anchor="middle" fill="#1d4e89" font-weight="700">Identify</text>
<rect x="375" y="92" width="100" height="36" rx="8" fill="#e8eef7" stroke="#1d4e89"/><text x="425" y="115" text-anchor="middle" fill="#1d4e89" font-weight="700">Protect</text>
<rect x="375" y="192" width="100" height="36" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="425" y="215" text-anchor="middle" fill="#c0561f" font-weight="700">Detect</text>
<rect x="250" y="262" width="100" height="36" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="300" y="285" text-anchor="middle" fill="#c0561f" font-weight="700">Respond</text>
<rect x="125" y="192" width="100" height="36" rx="8" fill="#ffffff" stroke="#2e8b57"/><text x="175" y="215" text-anchor="middle" fill="#2e8b57" font-weight="700">Recover</text>
<text x="370" y="36" fill="#5b6b67" font-size="12">before: know and</text>
<text x="370" y="52" fill="#5b6b67" font-size="12">protect what you have</text>
<text x="20" y="270" fill="#5b6b67" font-size="12">after: notice, act,</text>
<text x="20" y="286" fill="#5b6b67" font-size="12">get back to normal</text>
</svg>
<figcaption>The six functions of the NIST Cybersecurity Framework 2.0. Govern sits in the middle because it steers all the others.</figcaption>
</figure>

Sami mapped the weekend onto it:

| Function | Question it asks | The team's version |
|---|---|---|
| **Govern** | Who is in charge, and what are the rules? | Ms. Carter and Maya decide who gets admin access and write the team's security rules |
| **Identify** | What do we have, and what could go wrong? | A list of the team's accounts, devices and data, and the risk table above |
| **Protect** | How do we keep it safe? | Unique passwords, stronger logins, updates, a locked lab |
| **Detect** | How would we notice trouble? | Login alerts, and friends like Jess who say "this looks wrong" at 6:40 a.m. |
| **Respond** | What do we do when it happens? | Sami's five steps: secure the email, recover, throw the thief out, warn, report |
| **Recover** | How do we get back to normal and learn? | The account restored, families refunded, trust rebuilt, rules improved |

"Last night the team only had a bit of Protect," Sami said. "Today we did Respond and Recover the hard way. The goal is to do the other four before the next trouble comes."

<div class="box lab" markdown="1">
<span class="t">Hands-on: make your own asset list</span>

Take a notebook or a notes app. Give it fifteen minutes. This is the Identify step, for your own life.

1. Write down all your **digital assets**: email, social media, messaging apps, payment apps, game accounts, school accounts, your phone, your laptop, your photo backups.

2. Next to each one, write: if I lost this, **what would it cost me**? (Money? Embarrassment? Schoolwork?)

3. Next to each one, write: if I lost this, **what would I need to get it back**? (Which email? Which phone number?)

4. Circle in red the email addresses and phone numbers that keep coming up. Those are your "master keys". In the next chapter you'll make those stronger first.

Do not write any passwords on this list. Just the account names.
</div>

## Maya's first rule

That night Maya wrote on the whiteboard in the robotics lab, in big letters, and took a photo for the family fridge:

> "Maple Ridge Bots, Rule 1: If someone rushes you, stop. 'Your account will be deleted', 'your payment failed', 'offer ends tonight': before you do anything, check with someone else, using a phone number or app you already know."

"That's the most valuable rule there is," Sami said. "Last night's thief didn't look for a weakness in a computer. They used fear and hurry. There's a whole chapter on that."

<quiz>
Q: Which is an example of a broken "integrity" pillar?
- The team website is down for a few hours on launch night
- The parent contact list ends up with a stranger
+ Someone quietly replaces the team's Venmo handle on the website with their own
- The team laptop's charger gets lost
Why: Integrity means information can't be changed without permission. Swapping the payment handle breaks integrity directly. The first option is availability and the second is confidentiality.

Q: "Using the same password for every account" is which of the four words?
- Asset
+ Vulnerability
- Threat
- Impact
Why: It's a weakness that lets a threat (like a scammer) in to harm an asset, so it's a vulnerability.

Q: One event has likelihood 4 and impact 2. Another has likelihood 2 and impact 5. By the rough method, which should you handle first?
+ The second, because 2 × 5 = 10 is more than 4 × 2 = 8
- The first, because it happens more often
- They're equal, because their sums are the same
- Neither, low-likelihood events aren't worth thinking about
Why: Risk ≈ likelihood × impact. The second scores 10, the first 8. It's a way to discuss priorities, not exact math.

Q: Why do so many small groups, like a school team, get hit by cyberattacks?
- Hackers search specifically for small teams
- Small groups always have old computers
- Cybersecurity laws don't apply to small groups
+ Many attacks are like a fishing net sent to thousands at once, and whoever falls for it becomes the victim
Why: Criminals after money usually send the same trap to huge numbers of people. You don't have to be a special target to get caught in the net.

Q: Which NIST Cybersecurity Framework 2.0 function covers "who is in charge, and what are the rules"?
- Identify
+ Govern
- Detect
- Recover
Why: Govern, the function added in version 2.0, is about decisions, roles and policies, and it steers the other five functions.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **Cybersecurity** protects devices, networks and information from theft, damage, misuse and outages. It's technology, human habits and physical security together.
- The three pillars, **CIA**: **confidentiality** (only the right people see it), **integrity** (no changes without permission), **availability** (there when you need it).
- Four words: **asset**, **threat**, **vulnerability**, **risk**. Roughly, **risk ≈ likelihood × impact**.
- Attackers include criminals, hacktivists, insiders, state-sponsored groups and script kiddies. For small groups the big danger is criminals throwing a wide net.
- **Defense in depth**: several layers, like a school's locked doors, front office, hall passes and lockers. Security has three legs: **people, process, technology**.
- The **NIST CSF 2.0** gives six functions to organize the job: **Govern, Identify, Protect, Detect, Respond, Recover**.
- If you lose an account, use only the **official** recovery route and save the recovery email first. People who offer "recovery" for money are almost always scammers.
</div>

<p class="cliff">At the front door, car keys in hand, Sami turned around. "Maya, one more thing. What was the Instagram password? Don't tell me. Just tell me: is it different from the team Gmail?" Maya shrugged. "It's the same everywhere. And Mom's is worse." From the kitchen came Mom's voice: "I heard that." Sami put her keys back in her pocket and came back to the table.</p>
