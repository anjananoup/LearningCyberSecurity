title: Securing Your Computer and Phone
subtitle: Updates, accounts, encryption: keeping your own device yours
short: Device security
---
Saturday morning. Mom's work laptop took seven full minutes to start. Maya timed it on her phone.

In the corner of the screen sat a yellow notice: "Updates are ready. Restart now?" Under it, a small button: "Remind me later."

"Mom, when did you last click the other button?"

Mom shrugged. "I click 'Remind me later' every day. If it restarts while I'm in the middle of a client's payroll, I lose an hour. And your dad says updates just make computers slower."

Maya opened Settings. Last update: seven months ago (the story's number). Still on Windows 10. An old browser. Three programs nobody could name. And one user account, "Family", whose password everyone knew. It was an **administrator** account.

"So everyone in this house owns this laptop," Maya said. "You, Dad, me, Ayaan, and Ayaan's friend who came over last week to play Roblox on it."

Mom went quiet for a second. "This is the laptop with my clients' bank statements and tax files on it. That's like leaving the key to the fireproof box on the kitchen counter."

Maya texted Sami. Twenty minutes later, her cousin was at the kitchen table with a coffee. "Before we fix anything," Sami said, "let's see who actually runs things inside a device."

## The operating system: the device's manager

When you open Chrome on a laptop or Venmo on a phone, the app doesn't talk to the hardware directly. In between sits a manager called the **operating system** *(OS)*. Windows, macOS, Linux, Android and iOS are all operating systems.

> "Think of the household budget, Aunty," Sami said. "There's money in the account, bills to pay, and people who want to spend. Somebody decides who gets the debit card, who can only see the balance, and who has to ask first. On a laptop, that somebody is the operating system."

| What the operating system does | Household comparison |
|---|---|
| Decides how much memory and processor time each app gets | Who uses the car, and for how long |
| Decides where files live and who can read or change them | Who has the key to the filing cabinet |
| Knows who is logged in and what they're allowed to do | Parent versus kid |
| Keeps apps separated from each other | One sibling can't open another's diary |

Its innermost part, the **kernel**, has full power over the machine. Ordinary apps run with much less power and must ask the kernel for what they need. So the operating system is the guard, and if the guard has holes, the whole house is exposed.

## Why updates matter so much

### Holes and patches

Software is written by people, and people make mistakes. Something as big as Windows has millions of lines of code, and somewhere in there are mistakes that let someone do what they shouldn't. In [Chapter 1](01-what-is-security.html) we called that a **vulnerability**. When the maker fixes it, it sends out a correction called a **patch**. Installing patches is **updating**, or **patching**.

> "Say the company that made our front-door lock announced: 'This model opens if you push it a certain way. Bring it in and we'll replace the spring for free,'" Sami said. "Would you click 'Remind me later'?"

Mom shook her head hard. "Of course not. The burglars read that announcement too."

Sami smiled. "That's the whole point."

### The danger grows after the patch is out

Once a patch is public, attackers know where the hole was. They compare the old and new versions, work out how to attack the old one, and go looking for machines that haven't updated. The longer a patch sits uninstalled, the riskier the device gets.

<figure>
<svg viewBox="0 0 600 230" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<line x1="40" y1="110" x2="570" y2="110" stroke="#1f2d2b" stroke-width="2"/>
<polygon points="570,105 580,110 570,115" fill="#1f2d2b"/>
<circle cx="90" cy="110" r="8" fill="#c0561f"/>
<circle cx="225" cy="110" r="8" fill="#1d4e89"/>
<circle cx="360" cy="110" r="8" fill="#2e8b57"/>
<circle cx="490" cy="110" r="8" fill="#c0561f"/>
<text x="90" y="85" text-anchor="middle" fill="#1f2d2b" font-weight="700">Bug is in the code</text>
<text x="90" y="140" text-anchor="middle" fill="#5b6b67">Nobody knows,</text>
<text x="90" y="158" text-anchor="middle" fill="#5b6b67">or only attackers</text>
<text x="225" y="85" text-anchor="middle" fill="#1d4e89" font-weight="700">Vendor learns</text>
<text x="225" y="140" text-anchor="middle" fill="#5b6b67">Patch in progress</text>
<text x="360" y="60" text-anchor="middle" fill="#2e8b57" font-weight="700">Patch released</text>
<text x="360" y="140" text-anchor="middle" fill="#5b6b67">Those who update</text>
<text x="360" y="158" text-anchor="middle" fill="#5b6b67">are protected</text>
<text x="490" y="85" text-anchor="middle" fill="#c0561f" font-weight="700">Attack tools spread</text>
<text x="490" y="140" text-anchor="middle" fill="#5b6b67">Those who don't</text>
<text x="490" y="158" text-anchor="middle" fill="#5b6b67">are open doors</text>
<rect x="45" y="185" width="235" height="26" rx="4" fill="#fff6e8"/>
<text x="162" y="203" text-anchor="middle" fill="#c0561f">An attack here is a zero-day</text>
<rect x="320" y="185" width="255" height="26" rx="4" fill="#e8eef7"/>
<text x="447" y="203" text-anchor="middle" fill="#1d4e89">Here, only updating stops it</text>
</svg>
<figcaption>The life of a vulnerability. After the patch is released, unpatched devices are the easiest targets.</figcaption>
</figure>

<div class="box math" markdown="1">
<span class="t">Key idea: zero-day</span>

A vulnerability that the software maker doesn't know about yet, or hasn't had time to fix, is called a **zero-day**. The name means the vendor had "zero days" to fix it before it was attacked. Zero-days are rare and expensive, and are usually saved for big targets.

For a home office like Mom's, the big danger isn't zero-days. It's **old, known vulnerabilities** whose patches have sat uninstalled for months. That's also the easiest danger to stop: install the updates.
</div>

### What needs updating

| What | Why it matters | How |
|---|---|---|
| Operating system (Windows, macOS, Android, iOS) | The foundation of everything | Turn on automatic updates |
| Browser (Chrome, Edge, Firefox, Safari) | The biggest door to the internet | Usually updates itself; close and reopen it now and then |
| Other apps (PDF reader, office suite, bookkeeping software, Zoom) | Old apps, old holes | Update inside the app or from the store |
| Website plugins | The fundraiser site is software too | Details in [Chapter 10](10-web.html) |
| Router firmware | We saw this in [Chapter 5](05-network.html) | From the router's admin page or app |

Microsoft usually releases its regular security updates on the second Tuesday of every month, which people call **Patch Tuesday**. Urgent fixes can arrive in between.

"And what about Karim saying updates make it slow?" Mom asked.

"On update day it can be busy for a while," Sami said. "But seven months of piled-up updates, three mystery programs and an old browser are what really slow it down. And you choose when updates happen: set **active hours** to nine to six, and Windows will restart at night instead."

### End of support means end of updates

Every operating system has an expiration date, after which security updates stop. Microsoft ended support for Windows 10 on **October 14, 2025**. The laptop still turns on, but new holes no longer get patched.

As a bridge, Microsoft offers **Extended Security Updates** *(ESU)*: a program for personal PCs that, according to Microsoft, can keep Windows 10 getting security fixes until October 12, 2027, and a separate paid program for businesses, bought a year at a time for up to three years. ESU buys time. It isn't a home.

Sami ran Microsoft's free **PC Health Check** app. The laptop was from 2021 and met the Windows 11 requirements, including a TPM 2.0 chip and Secure Boot (more on those later). "Good news, Aunty. You can upgrade to Windows 11 through Windows Update. We'll back up your client files first."

Phones expire too: many budget Android phones stop getting updates after a few years, so check how many years of security updates the maker promises before you buy.

## Vulnerability management: which hole first?

"At the bank we have thousands of devices, and new vulnerabilities are announced every day," Sami said. "We can't fix everything at once, so we have a routine for deciding what comes first. It's called **vulnerability management**."

Three names come up again and again:

- **CVE** *(Common Vulnerabilities and Exposures)*: a public ID for each known vulnerability, like a case number, so advisories, news and scanners all point to the same problem. For example, `CVE-2024-3094` is the backdoor found hidden in the xz utils software in 2024.
- **CVSS** *(Common Vulnerability Scoring System)*: a score from 0.0 to 10.0 for how severe a vulnerability is. The current version is **CVSS v4.0**. Higher means more severe.
- **KEV** *(Known Exploited Vulnerabilities)*: a catalog published by the US Cybersecurity and Infrastructure Security Agency (CISA) listing vulnerabilities with reliable evidence that attackers are **actually using them** in the wild. You can browse it at [cisa.gov](https://www.cisa.gov/known-exploited-vulnerabilities-catalog).

| CVSS v4.0 score | Severity |
|---|---|
| 0.0 | None |
| 0.1 to 3.9 | Low |
| 4.0 to 6.9 | Medium |
| 7.0 to 8.9 | High |
| 9.0 to 10.0 | Critical |

"So you fix the highest score first?" Maya asked.

"Not always. CVSS measures how bad a hole is in general; it doesn't know your house. A critical bug in software you don't have is no risk to you. A high one that's in KEV and sits on your internet-facing server is an emergency. Severity is one input. Whether it's exploited and whether you run it matter just as much."

<figure>
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a8v" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6b67"/></marker></defs>
<rect x="20" y="30" width="160" height="70" rx="8" fill="#e8eef7" stroke="#1d4e89"/>
<text x="100" y="58" text-anchor="middle" fill="#1d4e89" font-weight="700">1. Inventory</text>
<text x="100" y="80" text-anchor="middle" fill="#1f2d2b">What do we have?</text>
<rect x="220" y="30" width="160" height="70" rx="8" fill="#e8eef7" stroke="#1d4e89"/>
<text x="300" y="58" text-anchor="middle" fill="#1d4e89" font-weight="700">2. Find</text>
<text x="300" y="80" text-anchor="middle" fill="#1f2d2b">Advisories, scans</text>
<rect x="420" y="30" width="160" height="70" rx="8" fill="#fff6e8" stroke="#c0561f"/>
<text x="500" y="58" text-anchor="middle" fill="#c0561f" font-weight="700">3. Prioritize</text>
<text x="500" y="80" text-anchor="middle" fill="#1f2d2b">CVSS + KEV + exposure</text>
<rect x="420" y="150" width="160" height="70" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="500" y="178" text-anchor="middle" fill="#7b5cc4" font-weight="700">4. Fix</text>
<text x="500" y="200" text-anchor="middle" fill="#1f2d2b">Patch or work around</text>
<rect x="220" y="150" width="160" height="70" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="300" y="178" text-anchor="middle" fill="#7b5cc4" font-weight="700">5. Verify</text>
<text x="300" y="200" text-anchor="middle" fill="#1f2d2b">Did it really apply?</text>
<rect x="20" y="150" width="160" height="70" rx="8" fill="#ffffff" stroke="#2e8b57"/>
<text x="100" y="178" text-anchor="middle" fill="#2e8b57" font-weight="700">6. Repeat</text>
<text x="100" y="200" text-anchor="middle" fill="#1f2d2b">Every week or month</text>
<line x1="180" y1="65" x2="218" y2="65" stroke="#5b6b67" stroke-width="2" marker-end="url(#a8v)"/>
<line x1="380" y1="65" x2="418" y2="65" stroke="#5b6b67" stroke-width="2" marker-end="url(#a8v)"/>
<line x1="500" y1="100" x2="500" y2="148" stroke="#5b6b67" stroke-width="2" marker-end="url(#a8v)"/>
<line x1="420" y1="185" x2="382" y2="185" stroke="#5b6b67" stroke-width="2" marker-end="url(#a8v)"/>
<line x1="220" y1="185" x2="182" y2="185" stroke="#5b6b67" stroke-width="2" marker-end="url(#a8v)"/>
<line x1="100" y1="150" x2="100" y2="102" stroke="#2e8b57" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#a8v)"/>
</svg>
<figcaption>The vulnerability management cycle. You can't patch what you don't know you have, so it starts with an inventory.</figcaption>
</figure>

For a home office the cycle is small: know what's installed (and remove what you don't use), turn on automatic updates, and act fast when the news says a flaw in something you use "is being actively exploited".

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Two vulnerabilities are announced on the same day. One is rated 9.8 (Critical) in a database program that nobody in the Rahman house uses. The other is rated 7.5 (High) in the browser everyone uses, and CISA has added it to the KEV catalog. Which should Mom deal with first?

<details markdown="1"><summary>Show answer</summary>

The browser one. It's in software she actually runs every day, and the KEV listing means attackers are already using it. The 9.8 is more severe on paper, but it can't hurt a computer that doesn't have the program. Priority comes from severity plus "is it being exploited?" plus "do we run it, and is it exposed?"
</details>
</div>

## One account in everyone's hands: what's wrong with that

Maya drew two columns on the back of an envelope. "Now accounts. Windows has two main kinds."

- **Administrator** (admin): can do everything. Install programs, change system settings, read other users' files, turn off security features.
- **Standard user**: can do their own work. Browse, write documents, keep their own files. Changing the system needs an admin's permission.

"There are three problems with one shared admin account," Sami said, counting on her fingers.

1. **Nobody can tell who did what.** If a client file disappears, the log just says "Family did it."
2. **Anyone's mistake is everyone's mistake.** A bad file Ayaan opens runs with admin power and can try to switch off security tools.
3. **The password never really changes.** Ayaan's friend knows it, and changing it means telling everyone again.

<div class="box math" markdown="1">
<span class="t">Key idea: the principle of least privilege</span>

**Principle of least privilege**: every person and every program gets exactly as much power as their job needs, and no more.

Ayaan doesn't need Mom's work laptop at all. Mom's daily bookkeeping doesn't need admin power. Less power means less damage from a mistake or a break-in.
</div>

<figure>
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="20" y="20" width="270" height="220" rx="8" fill="#fff6e8" stroke="#c0561f"/>
<text x="155" y="45" text-anchor="middle" fill="#c0561f" font-weight="700">Before: one admin, "Family"</text>
<rect x="45" y="65" width="220" height="40" rx="6" fill="#ffffff" stroke="#c0561f"/>
<text x="155" y="90" text-anchor="middle" fill="#1f2d2b">Mom, Dad, Maya, Ayaan, guests</text>
<text x="155" y="130" text-anchor="middle" fill="#1f2d2b">Everyone can do everything</text>
<text x="155" y="160" text-anchor="middle" fill="#5b6b67">A bad file opened by anyone</text>
<text x="155" y="180" text-anchor="middle" fill="#5b6b67">can do everything too</text>
<text x="155" y="215" text-anchor="middle" fill="#c0561f">No way to tell who did what</text>
<rect x="310" y="20" width="270" height="220" rx="8" fill="#e8eef7" stroke="#1d4e89"/>
<text x="445" y="45" text-anchor="middle" fill="#1d4e89" font-weight="700">After: separate accounts</text>
<rect x="330" y="62" width="230" height="34" rx="6" fill="#ffffff" stroke="#1d4e89"/>
<text x="445" y="84" text-anchor="middle" fill="#1f2d2b">RahmanAdmin: installs only</text>
<rect x="330" y="108" width="230" height="34" rx="6" fill="#ffffff" stroke="#2e8b57"/>
<text x="445" y="130" text-anchor="middle" fill="#1f2d2b">Nasreen: daily bookkeeping</text>
<rect x="330" y="152" width="230" height="30" rx="6" fill="#ffffff" stroke="#5b6b67" stroke-dasharray="4 3"/>
<text x="445" y="172" text-anchor="middle" fill="#5b6b67">Kids: use their own devices</text>
<text x="445" y="203" text-anchor="middle" fill="#2e8b57">Green is a standard user</text>
<text x="445" y="225" text-anchor="middle" fill="#1d4e89">A mistake stays in one room</text>
</svg>
<figcaption>Least privilege: daily work happens in a standard account, and the admin account is like a locked cabinet, opened only when needed.</figcaption>
</figure>

They set it up that afternoon. The work laptop became work-only; the kids would use the family desktop and their own devices. Mom got a **standard** account, "Nasreen". A separate admin account, **RahmanAdmin**, got a long passphrase stored in Mom's password manager from [Chapter 2](02-password.html).

"I'm the business owner and I get a standard account?" Mom said, a little offended.

"Do you walk around with the key to the fireproof box in your pocket all day, or keep it put away? You could click a bad link too, Aunty. When that happens, the less power that account has, the better."

### UAC: "Do you want to allow this app to make changes?"

When a standard account tries to install a program, Windows dims the screen and shows a box asking for an admin password. This is **User Account Control** *(UAC)*. Admin accounts see it too, but there you only have to click "Yes."

UAC is a hall monitor asking, "Where's your pass?" It only works if you stop and think. One rule: **if you didn't just choose to install or change something yourself and a UAC box appears, click "No."** A surprise UAC box means some program is quietly asking for power.

## Antivirus, Windows Security and EDR

"So now I buy antivirus, right?" Mom reached for her purse.

"Let's see what you already have." Sami opened **Windows Security**. Windows comes with built-in antivirus called **Microsoft Defender Antivirus**. For a home office, keeping it turned on and up to date is usually enough.

Antivirus tries to spot bad programs in three main ways:

| Method | How it works | Weakness |
|---|---|---|
| **Signature** | Matches the "fingerprint" of known bad files, like a wanted poster | Brand-new malware isn't on the list yet |
| **Behavior** *(heuristic)* | Watches for suspicious actions, like suddenly changing hundreds of files | Sometimes flags good programs |
| **Cloud lookup** | Checks unknown files against the vendor's online service | Needs internet |

Two mistakes are common. Running two antivirus programs at once just makes two bouncers shove each other at the door (if you install another one, Defender steps aside on its own). And thinking "I have antivirus, so I can click anything": new or well-hidden malware often goes unnoticed for days.

> "At the bank, every computer also runs **EDR** *(Endpoint Detection and Response)*," Sami said. "Antivirus is the bouncer who stops known troublemakers. EDR is the security camera inside, recording which program started, what started it and where it connected. If something looks wrong, our SOC gets an alert and can cut that computer off the network remotely."

You'll see EDR in action in [Chapter 12](12-soc.html).

## If the laptop is stolen: disk encryption, secure boot and screen lock

Maya asked, "What if someone just steals the laptop? Mom sometimes works at the coffee shop."

The Windows password only stops someone from logging into Windows. A thief who pulls out the drive and plugs it into another computer can read the files, unless the drive is **encrypted**. **Full-disk encryption** scrambles everything on the drive, as in [Chapter 6](06-crypto.html). Log in normally and everything looks the same; pull the drive out and it's gibberish.

- **Windows:** Pro, Enterprise and Education editions have **BitLocker**. Many Windows Home laptops have **Device Encryption**, which can turn on automatically when you sign in with a Microsoft account. You can check under Settings, "Privacy & security."
- **Mac:** **FileVault** does the same job.
- **Android and iPhone:** on modern phones, setting a screen lock (PIN, pattern or password) keeps the data encrypted. Without a screen lock, that protection means little.

<div class="box warn" markdown="1">
<span class="t">Careful: don't lose the recovery key</span>

When BitLocker or Device Encryption is turned on, a long **recovery key** is created. If the laptop ever refuses your password or the hardware changes, you'll need it. Lose the key and you lose your own files too, because that's exactly what encryption does: no key, no entry, not even for you.

The recovery key may be saved in your Microsoft account. You can also print it and keep it in a safe place, or store it in your password manager. Never write it on a sticker on the laptop.
</div>

### Secure boot and the TPM: guarding the start-up

Some nasty malware, called a **bootkit**, loads **before** Windows so antivirus starts too late to see it. Two features fight it:

- **Secure Boot**, a firmware (UEFI) setting, checks that each piece of start-up software is digitally signed by a trusted maker, like checking a school ID at the door. Tampered boot code is stopped.
- The **TPM** *(Trusted Platform Module)* is a small security chip that stores keys and records how start-up went. BitLocker uses it to unlock the drive only if start-up looks untouched.

Both are Windows 11 requirements.

### Screen lock: a small habit that does a lot

Mom often leaves the laptop open while she gets the door. Anyone could send an email from her open Gmail in that time.

- When you get up, press **Windows key + L** (on a Mac, Control + Command + Q). It locks instantly.
- In Settings, set the screen to lock automatically after a few minutes of no activity.
- On a phone, set screen timeout to 30 seconds or 1 minute.
- Use a phone PIN of at least 6 digits, not a birth year or `123456`.

## Phones: app permissions and trusted stores

Sami picked up Ayaan's phone. It had 94 apps (the story's number), including a "Free Skins Generator" with permission to read contacts, SMS, location and the microphone.

"Ayaan, why does a skins app need your text messages?"

Ayaan scratched his head. "It asked when I installed it. If you say no, it doesn't work."

Android and iOS run each app in its own box, a **sandbox**. An app can't touch another app's data or the phone's sensitive parts unless you grant **permission**. So permissions are the real keys.

| App | Reasonable permission | Suspicious permission |
|---|---|---|
| Flashlight | Camera flash | Contacts, SMS, location |
| Photo editor | Photos (or only selected photos) | Call log, microphone |
| Delivery app | Location while in use, camera for receipts | Reading SMS, Accessibility |
| Game | Internet | SMS, contacts, Accessibility |

Two are especially dangerous. **Reading SMS** lets an app read your one-time codes. **Accessibility**, built to help people with disabilities, lets an app read the screen and tap buttons for you, which is why banking malware loves it.

- Install apps only from **Google Play** or the **Apple App Store**. Installing from anywhere else (an APK from a Discord server or a website) is called **sideloading**, and nobody has checked those files.
- Fake apps exist in stores too: check the developer, reviews and downloads. On Android, keep **Google Play Protect** on.
- Give location "While using the app", not "Always", and share selected photos, not all of them.
- Once a month, review permissions and delete apps you don't use.

SIM swaps and safe habits with Venmo, Zelle and Cash App are in [Deep dive: mobile security](t-8-mobile.html).

<div class="box lab" markdown="1">
<span class="t">Hands-on: check your own devices (15 minutes)</span>

Only on your own devices, or with the owner's permission.

1. **Windows:** Start, Settings, Windows Update. Click "Check for updates." Write down when the last update was installed. (Mac: System Settings, General, Software Update.)

2. **Account type:** Settings, Accounts, Your info. If it says "Administrator" under your name, think about whether you could use a standard account for daily work.

3. **Windows Security:** search "Windows Security" in the Start menu. Check that "Virus & threat protection" and "Firewall & network protection" show green checkmarks.

4. **Phone:** open the permissions list in Settings and see which apps have SMS, contacts, microphone and Accessibility. Turn off the ones they don't need.
</div>

## Many devices, one rulebook: MDM

Sami's work phone is managed by her bank with **MDM** *(Mobile Device Management)*, which lets an organization push settings to thousands of phones and laptops at once: require a screen lock and encryption, install updates, allow only approved apps, and wipe a lost device remotely. When staff use their own phones (**BYOD**, *Bring Your Own Device*), MDM usually manages only a separate work profile, not personal photos. Your school's Chromebooks are probably managed the same way. MDM is this chapter's checklist at company scale.

## Backups at a glance

"We did all this," Maya said. "What if the laptop still dies?"

"That's what a **backup** is for: a copy of your important files somewhere else," Sami said. "Drives fail, coffee spills, malware ruins files, and none of it gives a warning."

Before the Windows 11 upgrade, Sami copied Mom's client folders to an external drive. "This is only a start. How many copies, where, and how to test them, we'll set up properly later." That story is in [Chapter 11](11-cloud.html).

## If your phone is lost: plan ahead

Mom's phone has Gmail, her bank app, Zelle and the two-factor codes for her clients' portals. Losing it means losing half the keys to her business, and nobody thinks clearly in an emergency. So Maya wrote a short plan and taped it inside Mom's planner:

| When | What to do |
|---|---|
| **Now** | Turn on Find My Device (Android) or Find My (iPhone), a screen lock, and Theft Detection Lock (Android) or Stolen Device Protection (iPhone) if your phone has it. Write your carrier's and bank's numbers and your recovery codes on paper. |
| **First hour** | From another device, locate and lock the phone. Call your carrier to suspend the line, and your bank at the number on your card. |
| **Then** | Sign the phone out of important accounts, change key passwords, file a police report if it was stolen, and erase it remotely if it won't come back. |

The phone-specific details are in [Deep dive: mobile security](t-8-mobile.html).

## Hardening: putting it all in one checklist

Making a device tougher is called **hardening**: close the doors you don't need, put good locks on the rest. By evening, Sami and Maya had worked through this list.

<div class="box math" markdown="1">
<span class="t">The Rahman home-office device checklist</span>

**Laptop**

- Upgraded to a supported Windows version; automatic updates on, active hours set; browser updated
- Work laptop is work-only; Mom uses a standard account; a separate admin account for installs
- Old, unknown and unused programs removed
- Microsoft Defender and the firewall on
- Disk encryption on, recovery key stored safely; Secure Boot on
- Automatic screen lock after a few minutes
- Important files backed up (full rules in Chapter 11)

**Phone**

- Operating system and apps updated
- Screen lock with at least a 6-digit PIN
- Unneeded permissions off, unused apps deleted
- Apps only from the official store
- Find My Device / Find My on, theft protection on
</div>

Mom read it and nodded. "Like the nightly routine. Lock the back door, turn off the stove. Skip it one night and probably nothing happens. But the night something does, it's everything."

Every item on that list is one layer of the defense in depth you met in [Chapter 1](01-what-is-security.html): updates stop entry through known holes, standard accounts limit what an intruder can do, antivirus and EDR catch bad programs, permissions keep apps in their lane, encryption protects a device in the wrong hands, and backups save you when everything else fails. No layer is perfect, but every extra one makes the attacker's job harder.

<quiz>
Q: After a patch for a vulnerability is released, what happens to the risk for a device that hasn't installed it?
- It goes down, because the problem is now solved
+ It goes up, because attackers can study the patch to find the hole in the old version
- It stays the same, patches have nothing to do with risk
- It goes up only if the vulnerability is a zero-day
Why: A released patch announces the vulnerability to everyone, attackers included. From then on, unpatched devices are the easiest targets.

Q: What does CISA's Known Exploited Vulnerabilities (KEV) catalog tell you?
- Every vulnerability that has a CVE number
- Only vulnerabilities with a CVSS score of 10.0
+ Vulnerabilities with reliable evidence that attackers are actually using them
- Vulnerabilities that can never be patched
Why: KEV lists flaws that are being exploited in the wild, which makes them a top priority if you run the affected software.

Q: What is the biggest problem when everyone in a home office shares one admin account?
- The battery drains faster
- The internet gets slower
- Windows can't install updates
+ Nobody can tell who did what, and any bad program runs with full power
Why: A shared admin account breaks the principle of least privilege. There's no accountability, and one person's mistake can damage the whole system.

Q: Full-disk encryption (like BitLocker or FileVault) mainly protects against which danger?
+ A thief removing the drive from a stolen laptop and reading the files
- Clicking a link in a phishing email
- Downloading a virus from the internet
- Deleting a file by accident
Why: Encryption guards data while the device is off. If the device is on and logged in, it doesn't stop malware you run or files you delete.

Q: A "battery saver" app asks for Accessibility and SMS permissions. What should you do?
- Allow them, or the app won't work
- Allow Accessibility but not SMS
- Restart the phone and try again
+ Refuse, and delete the app, because saving battery doesn't need either one
Why: With Accessibility an app can read the screen and tap buttons; with SMS it can read your one-time codes. Permissions that don't match the app's job are a big red flag.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- The **operating system** is the device's manager and guard.
- A **patch** fixes a vulnerability; once it's out, unpatched devices get riskier. Old known holes, not zero-days, are the big danger for a home office. An unsupported OS (Windows 10 after October 14, 2025) gets no new fixes; ESU is only a bridge.
- **Vulnerability management** is a cycle: inventory, find, prioritize, fix, verify, repeat. **CVE** is the ID, **CVSS v4.0** the severity score, and CISA's **KEV** catalog shows what's actually being exploited.
- **Least privilege:** daily work in a standard account, admin only when needed. A surprise UAC box gets a "No."
- Built-in **Microsoft Defender** is usually enough; don't run two antivirus programs. EDR is the security camera inside.
- **Disk encryption** protects a stolen device (keep the recovery key safe), **Secure Boot** and the **TPM** guard start-up, and the **screen lock** habit protects the open one.
- Phones: official stores only, no **permissions** that don't fit the job. **MDM** does all this for a whole organization. Write your **lost-phone plan** now.
</div>

<p class="cliff">The next weekend, the team needed a hype video for the season launch, and Leo's laptop didn't have a good video editor. In a Discord server he found a link: "Pro video editor, full version, totally free! No license key, no admin password needed." He downloaded it to his own account and double-clicked. A black window flashed on the screen for a split second and vanished. Then the editor opened, looking perfect. Leo grinned, dragged in the robot footage, and started cutting.</p>
