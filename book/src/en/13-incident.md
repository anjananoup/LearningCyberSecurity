title: Incident Response: What to Do When Things Go Wrong
subtitle: Not panic, a plan: from New Year's Eve ransomware to a working laptop
short: Incident response
---
New Year's Eve, 9:30 at night. Mom's work laptop glowed red in the corner of the living room. The note in the middle said that every file had been encrypted, that the "decryption key" would be deleted unless $8,000 in bitcoin arrived within 72 hours, and that "your clients' financial records" would be published online. Below it, a clock was counting down. (The amount and the deadline are the story's.)

Ayaan got there first. "Just hold the power button! Restart it and it'll be fine." Then he scratched his head. "Or Mom, plug in your backup drive and check if the files are still there."

Mom was already pulling the external drive out of her desk drawer.

"Don't touch anything!" Maya grabbed the drive out of her hand, then video-called Sami, who was at a friend's party across town. Through the music, Sami's voice was surprisingly calm.

"Maya, listen. Three things, in this order. One: unplug the laptop's network cable if it has one, and turn off Wi-Fi in the bottom-right corner. If you can't, switch off the router. Don't shut the laptop down. Two: take a few photos of the screen with your phone, so the whole note is readable. Three: write on paper what time it is and who saw what first. And that backup drive goes back in the drawer, unplugged. It does not go near that laptop. I'm on my way."

Mom sat down hard. "I have payroll for three clients on January 2nd. Every file I need is on that laptop."

## What an incident is, and why you plan ahead

Sami arrived at 10:15, still in her party clothes, and made everyone a cup of tea first. "Aunty, what we're doing tonight has a name: **incident response**. And rule number one is that doing the wrong thing in a hurry is worse than doing nothing."

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**Event**: anything that happens on a system and gets logged. One failed login is an event.

**Incident**: an event, or a chain of events, that harms or threatens the confidentiality, integrity or availability of information, or breaks a security policy. Ransomware usually hits two at once: availability (you can't open your files) and probably confidentiality (the threat to leak stolen data).

**Incident response**: the planned process of detecting an incident, stopping it, fixing it and learning from it.
</div>

> If a pan catches fire on the stove, the moment of the fire is the worst time to start thinking about what to do. If you already know where the fire extinguisher is, where the gas shutoff is and whom to call, you'll do the right thing even with shaking hands.

## NIST's model: preparing and responding

Sami grabbed a pad of Mom's ledger paper and drew a diagram. "**NIST**, the US National Institute of Standards and Technology, writes the incident response guide that organizations everywhere use. It's called **SP 800-61**. The current version, **Revision 3**, came out in April 2025. It ties incident response to the six functions of the **NIST Cybersecurity Framework 2.0** you met in [Chapter 1](01-what-is-security.html)."

<figure>
<svg viewBox="0 0 600 292" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a13" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#5b6b67"/></marker></defs>
<text x="40" y="24" fill="#1d4e89" font-weight="700">Preparation (before an incident)</text>
<g fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"><rect x="40" y="34" width="160" height="52" rx="8"/><rect x="220" y="34" width="160" height="52" rx="8"/><rect x="400" y="34" width="160" height="52" rx="8"/></g>
<g text-anchor="middle"><text x="120" y="56" fill="#1d4e89" font-weight="700">Govern</text><text x="300" y="56" fill="#1d4e89" font-weight="700">Identify</text><text x="480" y="56" fill="#1d4e89" font-weight="700">Protect</text></g>
<g text-anchor="middle" fill="#1f2d2b" font-size="12"><text x="120" y="76">rules, roles, plan</text><text x="300" y="76">assets, risks</text><text x="480" y="76">backups, MFA, updates</text></g>
<g stroke="#2e8b57" stroke-width="1.5" stroke-dasharray="5 4" fill="none"><line x1="250" y1="120" x2="120" y2="86"/><line x1="300" y1="120" x2="300" y2="86"/><line x1="350" y1="120" x2="480" y2="86"/><line x1="250" y1="170" x2="120" y2="212"/><line x1="300" y1="170" x2="300" y2="212"/><line x1="350" y1="170" x2="480" y2="212"/></g>
<rect x="190" y="120" width="220" height="50" rx="10" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="300" y="141" text-anchor="middle" fill="#c0561f" font-weight="700">Improvement</text>
<text x="300" y="160" text-anchor="middle" fill="#1f2d2b" font-size="12">lessons feed every step</text>
<text x="40" y="284" fill="#7b5cc4" font-weight="700">Incident response (during and after)</text>
<g fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"><rect x="40" y="212" width="160" height="52" rx="8"/><rect x="220" y="212" width="160" height="52" rx="8"/><rect x="400" y="212" width="160" height="52" rx="8"/></g>
<g text-anchor="middle"><text x="120" y="234" fill="#7b5cc4" font-weight="700">Detect</text><text x="300" y="234" fill="#7b5cc4" font-weight="700">Respond</text><text x="480" y="234" fill="#7b5cc4" font-weight="700">Recover</text></g>
<g text-anchor="middle" fill="#1f2d2b" font-size="12"><text x="120" y="254">notice and analyze</text><text x="300" y="254">contain, eradicate</text><text x="480" y="254">restore, get back</text></g>
<g stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a13)"><line x1="200" y1="238" x2="216" y2="238"/><line x1="380" y1="238" x2="396" y2="238"/></g>
</svg>
<figcaption>The model in NIST SP 800-61 Rev. 3, simplified. Govern, Identify and Protect prepare you. Detect, Respond and Recover are the response itself. Lessons learned from every step flow into Improvement and make every function stronger.</figcaption>
</figure>

Many books, courses and exams still teach the older four-phase cycle from Revision 2 (2012). It's worth knowing both, because they describe the same work. Tonight's story follows the four familiar phases:

| Older phase (Rev. 2) | CSF 2.0 functions (Rev. 3) | In the Rahman house tonight |
|---|---|---|
| **1. Preparation** | Govern, Identify, Protect | The 3-2-1 backup from Chapter 11, Sami's phone number, account alerts |
| **2. Detection & Analysis** | Detect | The red screen, digging through logs to find how the attacker got in |
| **3. Containment, Eradication & Recovery** | Respond, Recover | Cut off the network, wipe and rebuild the laptop, restore files from backup |
| **4. Post-Incident Activity** | Improvement (part of Identify) | A meeting after the holidays and a written report |

<div class="box math" markdown="1">
<span class="t">Key idea: what changed in Revision 3</span>

Revision 3 replaced Revision 2. Its main message: incident response isn't a separate emergency activity, it's part of managing cybersecurity risk every day. Preparation (Govern, Identify, Protect) isn't "part of the response" but makes the response possible, and lessons learned don't wait until the end: they feed improvements at every step. NIST also says organizations should use whatever incident response model suits them best. The full document is at [csrc.nist.gov](https://csrc.nist.gov/pubs/sp/800/61/r3/final).
</div>

## The first hour: what to do, what not to do

"Ayaan wanted to hold the power button," Mom said. "What harm would that have done?"

"Two kinds," Sami said. "First, while the computer is on, its memory holds a lot of clues: which programs are running, what they're connected to, sometimes even pieces of encryption keys. Turn it off and all of that is gone. Second, some ransomware damages files even more if it's cut off halfway through. But remember: if there's no way at all to disconnect it from the network and it looks like it's spreading to other devices, shutting it down is the better choice. Stopping the spread comes first."

| Do | Don't |
|---|---|
| Disconnect it from the network: unplug the cable, turn off Wi-Fi | Don't pull the power (unless you can't disconnect it any other way) |
| Photograph the screen, keep the ransom note | Don't delete the note, strange files or programs: they're evidence |
| Write down everything with times: who saw what, who did what | Don't skip notes because you think you'll remember |
| Change important passwords from a different, clean device | Don't type any password on the infected laptop |
| Keep the backup drive separate and safe | Don't plug the backup drive into the infected machine, it can get encrypted too |
| Call someone who knows what to do | Don't pay in a panic, and don't start negotiating with the criminals yourself |

Ayaan looked at his socks. "So restarting was a bad idea."

"And plugging in the backup would have lost us our last lifeline," Sami said, and ruffled his hair. "That drive sitting unplugged in a drawer is what's going to save us tonight."

## Detection and analysis: which door did they use?

Before looking at anything on the laptop, Sami did something that seemed odd to Mom. She took an external drive out of her own bag. With the laptop still running, she first captured a copy of its memory, then copied the Windows event logs and the other log files she needed onto her drive, and calculated a hash of each copy and wrote it on paper. "Evidence first, investigation second. We'll work on copies and leave the original as untouched as possible. Tomorrow I'll turn it off and take an exact copy of the whole disk." How and why this is done is explained in the [digital forensics deep dive](t-10-forensics.html).

Then came the questions. Analysis really means answering five:

1. **What happened?** Ransomware. Every file has a new extension at the end of its name and won't open.
2. **How far did it spread?** The other devices at home look normal. But Mom's Gmail, her bank, her accounting software's online account and her clients' shared folders were all used from this laptop. They're at risk too.
3. **When did it start?** Need to find out now.
4. **How did they get in?** If the same door stays open, they'll come back.
5. **Did data leave?** The note claims it did.

On her own laptop, Sami opened the copied logs. The System log and Microsoft Defender's log told part of the story. But the biggest clue was in a log file Mom didn't know existed: the log of a **remote-access program**.

"Remote access? Who installed that?" Mom asked.

Then she remembered. "Three years ago, when the laptop was new, a technician from a computer repair shop set up my printer and my accounting software. He said he'd install a little program so he could 'fix things from his shop' if I ever had a problem." She went pale. "He set an unattended password. I think it was `help1234`. I never used it again. I forgot it was even there."

Sami nodded slowly. Just three weeks earlier, at the bank, she had hunted for exactly this kind of forgotten door on thousands of laptops. She had never checked her own aunt's.

The program's log showed it all. For ten days, connection attempts with wrong passwords had come from IP addresses all over the world. Then, three nights ago at 1:12 in the morning, one attempt with the right password succeeded. The program was set to accept connections without anyone at the keyboard clicking "allow". Because it connected out to its vendor's relay servers, it didn't need any special router setting. That's why nothing at home looked unusual.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

In [Chapter 2](02-password.html) Mom changed all her passwords, and in [Chapter 8](08-device.html) her laptop got updated and every family member got their own account. Why didn't that close this door?

<details markdown="1"><summary>Show answer</summary>

Because the remote-access program had its own separate password and ran as its own service. Changing Mom's Windows, Gmail or bank passwords didn't touch it, and Windows updates don't remove other companies' programs. What would have found it is an **inventory**: a list of what software is installed and why, reviewed regularly. Remember the last row of the monitoring list in Chapter 12: "review installed apps, starting in January". The attacker came first.
</details>
</div>

Sami put the clues in order as a **timeline**, a list of events sorted by time:

| When (story time) | What happened | Where we learned it |
|---|---|---|
| From 10 days ago | Thousands of failed connection attempts from foreign IPs | Remote-access program's log |
| 3 nights ago, 1:12 AM | Successful unattended session, from `203.0.113.77` | Remote-access program's log |
| 3 nights ago, 1:30 AM | Microsoft Defender real-time protection turned off | Defender's own event log |
| 3 nights ago, 1:40 AM | A new service installed | System log, Event ID `7045` |
| Last night | Client folders packed into an archive and a large upload | Leftover temporary files, router traffic graph |
| Tonight, 9:20 PM | Encryption starts, Windows' own file-recovery copies deleted | File change times, the red screen |
| Tonight, 9:30 PM | Mom sees the red screen | Maya's handwritten note |

<figure>
<svg viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<line x1="30" y1="100" x2="575" y2="100" stroke="#1f2d2b" stroke-width="2"/>
<rect x="30" y="92" width="170" height="16" fill="#fff6e8" stroke="#c0561f"/>
<text x="115" y="80" text-anchor="middle" fill="#c0561f">Password guessing</text>
<text x="115" y="130" text-anchor="middle" fill="#5b6b67" font-size="12">10 days</text>
<circle cx="230" cy="100" r="9" fill="#c0561f"/>
<text x="230" y="60" text-anchor="middle" fill="#1f2d2b">Attacker gets in</text>
<text x="230" y="130" text-anchor="middle" fill="#5b6b67" font-size="12">3 nights ago</text>
<rect x="250" y="92" width="200" height="16" fill="#f3effa" stroke="#7b5cc4"/>
<text x="350" y="84" text-anchor="middle" fill="#7b5cc4">Look around, pack data</text>
<text x="350" y="130" text-anchor="middle" fill="#5b6b67" font-size="12">nobody noticed</text>
<circle cx="490" cy="100" r="10" fill="#c0561f"/>
<text x="490" y="60" text-anchor="middle" fill="#c0561f" font-weight="700">Encryption</text>
<text x="490" y="130" text-anchor="middle" fill="#5b6b67" font-size="12">tonight</text>
<path d="M230 150 L490 150" stroke="#2e8b57" stroke-width="2" fill="none"/>
<path d="M230 144 L230 156 M490 144 L490 156" stroke="#2e8b57" stroke-width="2"/>
<text x="360" y="175" text-anchor="middle" fill="#2e8b57">With login alerts, this window was the chance to catch it</text>
</svg>
<figcaption>The timeline of the attack on Mom's laptop. The red screen was the last step. The attacker had been inside for three nights.</figcaption>
</figure>

"Look at the green line," Sami said. "For three days the attacker was inside, and nobody was watching. This is very typical of ransomware: they get in, quietly look around, switch off the defenses, take data and only then lock everything. Map it to the ATT&CK grid from [Chapter 12](12-soc.html): Initial Access, Defense Impairment, Persistence, Collection, Exfiltration, Impact."

### Was data really stolen?

The laptop held client folders: payroll spreadsheets with employees' names, addresses and Social Security numbers, bank account details for ACH payments, tax documents. There were signs that folders had been packed up and uploaded. How much left the house, nobody could say for sure. This tactic is called **double extortion**: lock the files and demand money, and also threaten to publish the stolen data.

"If we can't be sure, what do we assume?" Mom asked.

"The worst, until we can show otherwise," Sami said. "That means telling your clients and warning them about fraud. We'll get to that."

## Pay the ransom?

It was almost 11. Mom looked at the countdown photo on Maya's phone. "Be honest with me, Sami. If I just pay, doesn't this all go away? Payroll is in two days. If I can't work, I lose clients."

Sami held her hand. "You have every right to ask that. Big companies get stuck on the same question. But here is why the FBI and most security agencies tell people not to pay:"

- **No guarantee.** The FBI says plainly that it does not support paying a ransom, and that paying may not get your data back. The criminals' "key" may not work, or half the files may stay broken.
- **Stolen data doesn't come back.** Even if you pay, they can keep a copy and come back for more later.
- **Payers get targeted again.** Anyone who knows you pay, they or others like them, may return.
- **It funds the next attack.** Every ransom pays for more crime.
- **Legal risk.** In 2021 the US Treasury's Office of Foreign Assets Control (OFAC) issued an advisory warning that paying a ransom to a person or group under US sanctions can break the law, even if the payer didn't know who was on the other end. The advisory says the US government strongly discourages paying, and that reporting the attack to law enforcement quickly and cooperating counts in a victim's favor.

Mom was quiet for a long time. Then she said, "It's like a bill that never stops coming. Pay it once, and next month it's back, bigger."

<div class="box warn" markdown="1">
<span class="t">Careful: the "we'll recover your files" trap</span>

After ransomware, many people search online for "file recovery services". Some of these secretly pay the criminals and add their own fee on top, and some are scams. Security researchers have cracked the keys of some older or weaker ransomware, and **No More Ransom**, a project run by Europol, police agencies and security companies, offers free decryption tools for those. But the most reliable recovery is still one thing: **a tested backup.**
</div>

## Containment: stop the fire from spreading

First job: make sure the damage doesn't grow. That's **containment**.

1. **Isolate the laptop.** Already done.
2. **Close the door.** The laptop stayed offline, so the remote-access program could no longer reach the attacker. Sami also checked the router's settings and the list of connected devices. Nothing else unusual.
3. **Change the keys, from clean devices.** Every account used on that laptop got a new password from Mom's phone and Sami's laptop: Gmail, the bank, the accounting software, the clients' shared folders. For each one they chose "sign out of all devices", so any stolen session cookies stopped working (the lesson from [Chapter 9](09-malware.html)). They checked MFA was still on, and that Gmail had no new forwarding rules (the trick from Chapter 12).
4. **Watch the money.** Mom called her bank using the number on the back of her debit card, not any number from an email. They reviewed recent Zelle and ACH payments together. Nothing unusual. She added alerts for every outgoing payment.
5. **Check the cloud.** The online accounting software's activity log and user list showed no strange logins or new users in the last three days.

## Eradication: get the attacker all the way out

"Can't we just run antivirus on the laptop?" Maya asked.

"No," Sami said firmly. "The attacker was inside for three days, installed their own service and turned off protection. We can't be one hundred percent sure where else they left something behind. If a burglar lived in your house for three days, you don't just sweep. You change every lock."

**Eradication** here meant:

- Once the evidence copies were finished, wipe the whole disk and reinstall a supported version of Windows from Microsoft's official installer.
- Install all updates before connecting to the network.
- No remote-access program left behind. If Mom ever needs remote help again, she will start a one-time session herself, approve it while watching the screen and end it afterwards. Never unattended access.
- Everyone keeps their own standard account, with a separate admin account that isn't used for daily work ([Chapter 8](08-device.html)).
- Microsoft Defender stays on with **Tamper Protection**, which makes it harder for malware to switch off.
- An account lockout rule: too many wrong passwords and the account locks for a while.

## Recovery: the 3-2-1 backup gets its real test

Now came the real exam. In [Chapter 11](11-cloud.html) Sami had set up a 3-2-1 backup for Mom's laptop. Two copies were now in their hands:

| Copy | Where | State |
|---|---|---|
| Original files | The laptop | Encrypted, useless |
| External drive | Mom's desk drawer, unplugged | Last Saturday's copy, untouched |
| Cloud backup | A cloud backup service, with version history kept | Daily copies, but tonight's encrypted files had started syncing up |

Mom's face fell when she saw the last row. Sami smiled. "That's exactly why I turned on **version history**. When the encrypted files arrived, the older versions weren't deleted. We'll pick the versions from before 9:20 tonight."

> A sync is not a backup. A sync is a mirror: whatever happens on the laptop happens in the cloud too, encryption included. Only with version history can you go back to the old copy. And an unplugged drive is your last fortress, where the attacker can't reach.

Sami followed a few rules for the restore:

- **Clean machine first, then files.** Restoring onto a dirty laptop would infect the backup too. Tonight, she restored onto a spare laptop she had brought, freshly set up.
- **The right point in time.** For documents and spreadsheets, the last version before the encryption. But for any program or installer, a copy from before the break-in three nights ago, because the attacker could have changed things in between.
- **Scan and spot-check.** They opened several payroll spreadsheets and invoices and compared totals with the paper records.
- **Most important first.** Payroll files for January 2nd first, last year's archive later.

At 2:40 in the morning on New Year's Day, the payroll files opened on the spare laptop. On January 2nd, all three clients' employees got paid on time. Rebuilding Mom's own laptop took two more days.

Around dawn Mom said quietly, "When you put that drive in my drawer and told me to unplug it every Saturday, I thought you were overdoing it."

## Telling clients, and what the law may require

On January 1st, after a few hours of sleep, Mom and Sami sat down to work out what to tell her clients. Sami gave three rules: **tell the truth, keep it short, and say what people should do.** Don't claim to know what you don't know.

Mom also needed to know what the law requires. Every US state has its own data breach notification law. In Ohio, where Mom works, the law (Ohio Revised Code 1349.19) generally covers a person's name combined with a Social Security number, a driver's license or state ID number, or an account or card number together with the code or password that unlocks it. When such data is accessed and taken in a way that creates a material risk of identity theft or fraud, affected Ohio residents must be told as quickly as possible and no later than 45 days after discovery. Data that was properly encrypted is treated differently. And someone who holds data **for another business**, like a bookkeeper holding clients' payroll records, must tell that business promptly, which is exactly Mom's situation. Some of her clients' employees might live in other states, with their own laws.

"This is not legal advice," Sami said. "Laws change and details matter. Your clients may have their own duties too. Call a lawyer who handles data breaches." The details of US privacy and breach law come in [Chapter 14](14-risk-law.html).

<div class="box math" markdown="1">
<span class="t">Sample message to a client</span>

"Hi Dana, I'm writing to let you know about a security incident. On the night of December 31, my work laptop was hit by ransomware. Your payroll for January 2 is not affected and will run on time. However, the laptop held your payroll files, which include employees' names, addresses, Social Security numbers and bank account details for direct deposit, and the attackers may have copied them.

What I've done: I disconnected the laptop, restored your files from a secure backup, rebuilt the computer, changed all passwords and reported the attack to the FBI. What I recommend: please let your employees know, and suggest they watch their bank accounts and consider a credit freeze. Be careful with anyone who calls or emails in my name asking to change bank details: always call me at the number you already have. I'm sorry for the trouble, and I'm happy to answer any questions. Nasreen"
</div>

They also agreed on internal rules: Mom alone speaks to clients, and during the incident the family discusses things by phone or in person, not over email that might be compromised.

## Reporting to the authorities

"Will the police even do anything?" Mom asked doubtfully.

"Report it anyway," Sami said. "Breaking into someone's computer and demanding money is a crime. A report helps investigators connect attacks by the same group, sometimes leads to recovered keys, and gives you a record for your insurer, your clients and your lawyer."

- **FBI's Internet Crime Complaint Center (IC3).** File a detailed complaint at [ic3.gov](https://www.ic3.gov/). The FBI asks ransomware victims to include details like the ransom amount, the cryptocurrency address, any email address or website the attackers used, the new file extension and whether you paid. Sami's photos of the note had all of that.
- **Local police.** A report at the local police department, using the non-emergency number, gives Mom a case number. Call 911 only for immediate danger, like threats to someone's safety.
- **CISA.** Businesses and organizations can also report incidents to the federal Cybersecurity and Infrastructure Security Agency at [cisa.gov/report](https://www.cisa.gov/report).

<div class="box local" markdown="1">
<span class="t">Outside the US</span>

Most countries have their own cybercrime reporting portal, police cyber unit and data-protection law; look them up on your government's official website. (Readers in Bangladesh: switch to the Bangla version for local help lines and laws.)
</div>

Mom asked one more question. "Would insurance have paid for any of this?"

"Maybe, if you'd had **cyber insurance**," Sami said. "It's a policy that can help pay for things like incident response experts, legal advice, notifying people and lost income. If you have it, call the insurer early, because policies often have rules about how fast you must tell them and which experts you may hire. Read what's covered before you need it." Mom added it to her list for January.

## Handling evidence: chain of custody

Sami put the drive with the evidence copies into an envelope, sealed it and taped a sheet of paper on the front. "This is called **chain of custody**. It records when, by whom and from where the evidence was taken, and whose hands it passed through. If there's ever a court case, or the FBI asks, we can show nobody tampered with it."

| Date and time | What | From | To | Why | Hash matches? |
|---|---|---|---|---|---|
| Dec 31, 10:40 PM | Memory and log copies | (taken from Mom's laptop) | Samira Haque | Investigation | Hashes recorded |
| Jan 1, 11:00 AM | Full disk copy of the laptop | (taken with the laptop off) | Samira Haque | Investigation | Hashes recorded |
| Jan 3, 6:00 PM | Drive with both copies, in sealed envelope | Samira Haque | Nasreen Rahman | Safe storage in a locked file cabinet | Yes |

This is a simple example. In criminal cases, evidence is usually collected by police or trained examiners, who have their own rules and forms. More in the [digital forensics deep dive](t-10-forensics.html).

## After the incident: learning, not blaming

The Saturday after New Year, the family sat around the kitchen table. Mom kept saying, "I should have remembered that program." Ayaan was nervous too, sure he'd be in trouble for the power button idea.

Sami started with a rule. "Nobody is guilty in this meeting. We're looking for which **system** let the danger in, not which **person**. If we hunt for someone to blame, next time everyone hides their mistakes." This is called a **blameless post-mortem**.

Maya typed up a **post-incident report**:

<div class="box math" markdown="1">
<span class="t">Post-incident report outline</span>

1. **Summary:** ransomware on New Year's Eve, recovered from backup, no ransom paid, client payroll data possibly stolen, clients notified, reported to IC3 and local police.
2. **Timeline:** from the first failed connection attempt to the laptop being rebuilt.
3. **Root cause:** a remote-access program left from a tech-support visit three years ago, with unattended access and a weak password, `help1234`. No software inventory, no alerts on that laptop's logins, nobody watching.
4. **What went well:** quick network isolation, the unplugged drive, cloud version history, calm heads, clients notified quickly.
5. **What didn't:** the backup drive almost got plugged in, and nobody except Sami knew what to do.
6. **Action items:** each task, who owns it, and by when.
</div>

| Action item | Owner | By when (story) |
|---|---|---|
| Keep a written list of installed software on the work laptop and why each is there | Mom | Review monthly |
| Turn on alerts for logins and Defender warnings on the work laptop | Sami | One week |
| A one-page "what to do in an emergency" sheet on the fridge, with phone numbers | Maya | One week |
| Restore one file from backup each month to prove it works | Mom | Monthly |
| Keep client files only as long as needed, delete or archive old ones encrypted | Mom | End of January |
| No remote-access software on any family device without asking Mom first | Everyone | Starting today |
| Get quotes for cyber insurance | Mom | End of January |

## Tabletop exercise: fire drills, on paper

When the report was done, Sami said, "You have fire drills at school, right? We'll do a drill too, on paper. It's called a **tabletop exercise**. I describe a situation, you say who does what. Nobody touches a computer."

She read the first card, about the robotics team: "Friday morning of fundraiser week. Maya sees that @mapleridgebots has been renamed, and she can't log in. Ms. Carter is on a field trip with no phone signal."

Maya started, "First I'd use Ms. Carter's backup admin login... oh. Her phone has the MFA app." Everyone went quiet. The gap showed up on paper, not on a real bad day. That same evening Maya texted Ms. Carter, and they agreed the account would have two trusted admins, both with MFA, plus saved backup codes in a safe place.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Make a tabletop card for your own family: "Mom's phone is lost. Her Zelle, bank app and Gmail are all signed in on it." Who does what in the first hour?

<details markdown="1"><summary>Show answer</summary>

One possible answer: from another phone, call the mobile carrier to suspend the line and ask about protecting the number from SIM swaps. Call the bank using the number on the back of the card (not one from a text or email) to lock the account and watch for Zelle payments. From another device, use the phone maker's find-my-device service to lock or erase the phone. Change the Gmail password and sign out of all devices. Report the lost phone to the police if needed. The real lesson is in the questions the drill raises: does anyone know the bank's number without that phone? Where are the backup codes? A drill shows the gaps.
</details>
</div>

<quiz>
Q: What should be the first action after seeing a ransomware note?
- Pull the power and shut the computer down right away
+ Disconnect the computer from the network and photograph the screen
- Plug in the backup drive to check whether the files are safe
- Contact the address in the note and negotiate
Why: Disconnecting stops the spread, and keeping it on preserves clues in memory. Plugging in the backup drive could get it encrypted too.

Q: In NIST SP 800-61 Rev. 3, which CSF 2.0 functions form the "incident response" part itself?
- Govern, Identify, Protect
+ Detect, Respond, Recover
- Identify, Protect, Detect
Why: Govern, Identify and Protect prepare for incidents. Detect, Respond and Recover are the response. Lessons learned feed Improvement, which is part of Identify.

Q: Why was the daily synced cloud backup still useful after the ransomware?
- Ransomware can't reach the cloud
- Syncing was turned off
+ Version history was on, so older versions from before the encryption could be restored
- The cloud service decrypts files automatically
Why: A sync is a mirror, so encrypted files get copied to the cloud too. Only kept older versions let you go back.

Q: According to OFAC's 2021 advisory, what is a risk of paying a ransom?
+ Paying a sanctioned person or group can break US law even if the payer didn't know
- Paying is always illegal for every company in the US
- Paying guarantees the FBI will close the case
- There is no risk if the payment is in cryptocurrency
Why: OFAC warned that payments to sanctioned parties can violate US sanctions rules, with civil penalties even without knowledge. Reporting quickly to law enforcement and cooperating counts in the victim's favor.

Q: What is the main purpose of a chain of custody?
- To encrypt the evidence files
- To delete evidence as fast as possible
- To identify the attacker
+ To record who took the evidence, when and from whom, showing nobody changed it along the way
Why: Recording every handoff and matching hashes keeps evidence trustworthy.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **Incident response** is a planned process. NIST **SP 800-61 Rev. 3** (April 2025) ties it to CSF 2.0: Govern, Identify and Protect prepare; Detect, Respond and Recover are the response; lessons feed **Improvement**. The older four phases (preparation; detection and analysis; containment, eradication and recovery; post-incident activity) describe the same work.
- First hour: **disconnect, photograph, write it down.** Don't delete, don't panic-shutdown, don't plug in backups, don't type passwords on the infected machine.
- Build a **timeline** from logs. The red screen is often the last step: attackers get in days earlier, sometimes through a forgotten remote-access tool.
- **Paying** guarantees nothing, doesn't bring stolen data back, invites repeat attacks and can carry **sanctions risk** (OFAC advisory, 2021). The FBI does not support paying.
- Eradication means wiping, rebuilding and closing the door. Recovery depends on **offline copies and cloud backups with version history**, restored onto a clean machine.
- Tell affected people the **truth, briefly, with what to do**. Check breach notification laws (Ohio: generally within 45 days) and get legal advice. Report to **IC3** and local police.
- **Chain of custody** keeps evidence trustworthy. Finish with a **blameless** review, a written report, action items and **tabletop exercises**.
</div>

<p class="cliff">After the meeting, everyone drifted off, but Mom stayed at the table, reading Maya's list of action items again and again. Then she called Sami. "Listen. Who does what, what's not allowed, which software goes on my laptop. This can't live on scraps of paper anymore. I need written rules for my business." An hour later Maya's phone buzzed. It was Ms. Carter: "Heard what happened. I'm so glad your mom is okay. Could we make the same kind of rules for the team?"</p>
