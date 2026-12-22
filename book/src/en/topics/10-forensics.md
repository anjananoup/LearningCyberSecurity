title: Digital Forensics: When Machines Testify
subtitle: Finding evidence without destroying it, and keeping it so nobody can question it
short: Digital forensics
from: 13
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

Best after [Chapter 13](13-incident.html) (incident response). It helps if you remember the logs and Event IDs from [Chapter 12](12-soc.html), and what a hash is from [Chapter 6](06-crypto.html) or the [hashing deep dive](t-3-hash.html). You'll learn: the kinds of digital evidence, which to collect first (the order of volatility), exact copies and write blockers, hashes to prove integrity, timelines, common Windows artifacts, chain of custody and a few tool names. Reading time: about 20 minutes.
</div>

A week after New Year's. On the desk in Sami's apartment sat a sealed envelope with a chain-of-custody sheet taped to it. Maya had come over to help Sami set up Mom's rebuilt laptop, and she'd brought Jess, who had heard the whole story and had a list of questions.

"On New Year's Eve," Jess said, "why did you make all those copies before you even looked at the laptop? Why not just open it and see what happened?"

Sami held up the envelope. "Ever watch a crime show? If someone moves things around and mops the floor before the detectives arrive, the investigation is ruined. A computer is a crime scene too. Every click you make leaves new marks and can wipe out old ones. The skill of finding evidence without destroying it is called **digital forensics**."

## 1. What digital forensics is

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**Digital forensics** means collecting, preserving, analyzing and presenting evidence from computers, phones, networks or the cloud so that it stays trustworthy, even in court if needed. Four core principles:

1. **Keep the original evidence as untouched as possible.** Work on copies.
2. **Write down everything you do.** Who, when, what, and with which tool.
3. **Prove integrity.** Use hashes to show the copy and the original are identical.
4. **Work so that someone else repeating your steps would get the same results.**
</div>

NIST's guide on the subject, SP 800-86 (*Guide to Integrating Forensic Techniques into Incident Response*, 2006), describes the work in four steps: **collection**, **examination**, **analysis** and **reporting**. The tools have changed a lot since then, but those four steps still describe the job.

There's an old idea in forensic science, named after the French scientist Edmond Locard: every contact leaves a trace. A burglar in a house leaves footprints. An attacker in a computer leaves login records, traces of the programs they ran and marks in files' timestamps. A forensic analyst's job is to find those traces and piece the story together.

## 2. Kinds of evidence

| Evidence | Where it lives | Volatile? | In Mom's case |
|---|---|---|---|
| Memory (RAM) | Inside a running computer | Yes, gone when powered off | Running programs, open connections |
| Network connection state | The running computer and the router | Yes | Which IPs it was talking to |
| Disk | Hard drive or SSD | No, but use changes it | Files, encrypted files, temporary files |
| Logs | Computers, servers, routers, cloud | In between: old entries get overwritten by new ones | The remote-access program's log, `7045`, Defender's log |
| Cloud and online accounts | The provider's servers | Kept for as long as the service's rules allow | Gmail's security activity, the accounting software's login history |
| Mobile phones | The phone's storage and its cloud backup | No, but apps can delete their own data | Scam texts, call history |
| Physical items | On the desk, on the wall | No | The repair shop's old receipt with the "remote support" note |

The last row sounds like a joke, but it's real. Forensics isn't only inside the machine. A note stuck to a monitor, a sticker on a router, a repair receipt: all of them are clues. In Mom's case, an old receipt in her files listed "remote support software installed", which confirmed the date the program arrived.

For online accounts, the evidence lives with the provider, and many let you download it yourself. When @mapleridgebots was stolen in [Chapter 1](01-what-is-security.html), Instagram's login activity and the account's download-your-information feature showed when and from where the thief logged in. Grab that kind of evidence early, because providers keep it only for a limited time.

## 3. The order of volatility: what to collect first

"You wouldn't let anyone turn the laptop off, and you copied the memory first," Jess said. "Why?"

"Because some evidence disappears in seconds and some lasts for years. Whatever vanishes first, you collect first." This is called the **order of volatility**. An internet guideline published in 2002, RFC 3227 (*Guidelines for Evidence Collection and Archiving*), lists it like this, from most short-lived to most lasting:

<figure>
<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<g fill="#fff6e8" stroke="#c0561f"><rect x="40" y="10" width="200" height="30" rx="5"/><rect x="40" y="48" width="270" height="30" rx="5"/></g>
<g fill="#f3effa" stroke="#7b5cc4"><rect x="40" y="86" width="300" height="30" rx="5"/><rect x="40" y="124" width="340" height="30" rx="5"/></g>
<g fill="#e8eef7" stroke="#1d4e89"><rect x="40" y="162" width="400" height="30" rx="5"/><rect x="40" y="200" width="450" height="30" rx="5"/><rect x="40" y="238" width="500" height="30" rx="5"/></g>
<g fill="#1f2d2b"><text x="52" y="30">1. Registers, cache</text><text x="52" y="68">2. Memory, processes, connections</text><text x="52" y="106">3. Temporary file systems</text><text x="52" y="144">4. Disk</text><text x="52" y="182">5. Remote logs and monitoring data</text><text x="52" y="220">6. Physical setup and network layout</text><text x="52" y="258">7. Archives (old backup media)</text></g>
<line x1="575" y1="15" x2="575" y2="262" stroke="#5b6b67" stroke-width="2"/>
<polygon points="569,252 575,266 581,252" fill="#5b6b67"/>
<text x="560" y="30" text-anchor="end" fill="#c0561f" font-size="12">vanishes fast</text>
<text x="560" y="284" text-anchor="end" fill="#1d4e89" font-size="12">lasts a long time</text>
</svg>
<figcaption>The order of volatility from RFC 3227, simplified. Collect the top items first, because they disappear first.</figcaption>
</figure>

Registers and cache are the processor's split-second memory, and in an ordinary investigation they're nearly impossible to capture separately. In practice, analysts start with memory. Remember one thing: capturing memory means running a program on the computer, and that program uses a little memory itself. In forensics there's no such thing as zero impact, only **the smallest possible impact, fully documented**.

## 4. Exact copies: imaging and write blockers

"I can copy files too," Jess said. "Select all, paste onto a USB stick."

"That copies files, not the disk. When you delete a file, the disk usually doesn't erase the data right away. It just marks the space as free. Until something new is written there, the old pieces stay. Copy and paste won't bring those pieces along. A forensic copy will."

> Copying files is like photocopying the chapters of a book. A disk **image** is like photocopying every single page, the pencil marks in the margins, the torn stub of a ripped-out page, the writing inside the cover, all of it exactly.

| | Ordinary file copy | Forensic image |
|---|---|---|
| What you get | Only the files you can see | Every byte of the disk, including free space and deleted fragments |
| File timestamps | May change | Kept exactly |
| Proving integrity | Hard | Easy, with a hash |
| Common formats | A folder | A raw (`dd`) image, or the forensic `E01` format |

One update for modern computers: on **SSDs**, deleted data often doesn't survive as long. SSDs use a feature called **TRIM** that lets the drive actually clear blocks the system has marked as free, sometimes soon after deletion. So on an SSD, recovering deleted files is often much harder than on an old spinning hard drive. That's one more reason to collect quickly, and not to count on undeleting things.

Another problem: simply plugging a disk into a computer can make the operating system write to it on its own, for example updating an index or timestamps. So when copying an original disk, investigators put a **write blocker** in between. It allows reading from the disk but blocks every attempt to write to it. There are small hardware devices, and software write blockers too.

<figure>
<svg viewBox="0 0 600 150" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="f10" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="#2e8b57"/></marker></defs>
<rect x="20" y="45" width="130" height="60" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="85" y="72" text-anchor="middle" fill="#1f2d2b">Original disk</text>
<text x="85" y="92" text-anchor="middle" fill="#5b6b67" font-size="12">evidence</text>
<rect x="235" y="45" width="130" height="60" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/>
<text x="300" y="72" text-anchor="middle" fill="#7b5cc4" font-weight="700">Write blocker</text>
<text x="300" y="92" text-anchor="middle" fill="#5b6b67" font-size="12">read only</text>
<rect x="450" y="45" width="130" height="60" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="515" y="72" text-anchor="middle" fill="#1f2d2b">Analyst's</text>
<text x="515" y="92" text-anchor="middle" fill="#1f2d2b">computer</text>
<line x1="150" y1="65" x2="230" y2="65" stroke="#2e8b57" stroke-width="2" marker-end="url(#f10)"/>
<line x1="365" y1="65" x2="445" y2="65" stroke="#2e8b57" stroke-width="2" marker-end="url(#f10)"/>
<text x="190" y="55" text-anchor="middle" fill="#2e8b57" font-size="12">read</text>
<text x="405" y="55" text-anchor="middle" fill="#2e8b57" font-size="12">read</text>
<line x1="445" y1="88" x2="370" y2="88" stroke="#c0561f" stroke-width="2"/>
<line x1="360" y1="80" x2="376" y2="96" stroke="#c0561f" stroke-width="3"/><line x1="376" y1="80" x2="360" y2="96" stroke="#c0561f" stroke-width="3"/>
<text x="408" y="122" text-anchor="middle" fill="#c0561f" font-size="12">writes blocked</text>
</svg>
<figcaption>A write blocker works like a one-way door: data can come out, nothing can go in. After imaging, analysis happens on a copy of the image.</figcaption>
</figure>

## 5. Hashes: the evidence's fingerprint

Right after making an image, the investigator calculates its **hash**, usually `SHA-256`, and writes it down. One property of hashes is exactly what's needed here: change even one byte of a file and the hash changes completely (see the [hashing deep dive](t-3-hash.html)). So six months later, when the evidence goes to court or to another expert, they can calculate the hash again and compare. If it matches, that proves nobody changed anything in between.

<div class="box lab" markdown="1">
<span class="t">Hands-on: one small change, a whole new fingerprint</span>

Do this on your own computer, in Linux, macOS or WSL on Windows:

```bash
printf 'order-1052: 2 T-shirts, $40.00\n' > invoice.txt
sha256sum invoice.txt
printf 'order-1052: 2 T-shirts, $48.00\n' > invoice.txt
sha256sum invoice.txt
```

```text
a43d76ad8dc79861a5aa59acc1e2313f40942f9715e7a036dbba5b12d8bf948f  invoice.txt
bb6e493c637fbffc44ef1e25f0335c3f845b04b463025837f38fd53d3a807366  invoice.txt
```

Only `40` became `48`, one character, yet the hashes have nothing in common. Run exactly these commands and you'll get exactly these two hashes, because the file's bytes are the same. (On macOS, if `sha256sum` isn't available, use `shasum -a 256 invoice.txt`.)

In Windows PowerShell, to see any file's hash:

```powershell
Get-FileHash .\invoice.txt -Algorithm SHA256
```

A file made in Notepad may have slightly different bytes (line endings or encoding), so its hash will differ from the ones above. The experiment is the same: change one character and run it again.
</div>

## 6. Timelines: putting the story in order

The timeline Sami built in [Chapter 13](13-incident.html) is one of the most useful results of forensics. Put timestamps from many sources into one list, and the story tells itself.

Timestamps come from many places:

- **The file system:** Windows' NTFS keeps several times for each file: when it was created, last modified, last accessed, and when its record (the file's metadata) last changed. Analysts often abbreviate these as **MACB** (*Modified, Accessed, Changed, Born*). Be careful with "accessed": Windows doesn't always update it.
- **Event logs:** the time of every event.
- **Program logs:** like the remote-access program's own connection log in Mom's case.
- **Browser history:** which pages were opened, and when.
- **Outside logs:** the router, a web server, the login history in Gmail or Instagram.

<div class="box warn" markdown="1">
<span class="t">Careful: time traps</span>

**Time zones:** many devices and services write logs in UTC, while Columbus, Ohio, is five hours behind UTC in winter (Eastern Standard Time) and four hours behind in summer (Eastern Daylight Time). So 6:12 AM in one log and 1:12 AM in another may be the same winter moment. Always convert everything to one time zone, and write down which one you used.

**Wrong clocks:** a device's clock can be a few minutes fast or slow.

**Fake times:** a skilled attacker can deliberately change a file's timestamps. So don't rely on one source. Check several against each other.
</div>

## 7. Common Windows artifacts

The traces a user or program leaves behind on a system are called **artifacts**. A few well-known ones:

| Artifact | Where (roughly) | What it tells you |
|---|---|---|
| Event logs | `C:\Windows\System32\winevt\Logs\` (for example `Security.evtx`) | Logins, services installed, logs cleared, Defender warnings |
| Prefetch | `C:\Windows\Prefetch\` | Which programs ran, how many times, when last (Windows usually keeps this on) |
| Registry | Windows' database of settings | Programs set to start automatically (a persistence trick), USB devices that were plugged in |
| Recycle Bin | `$Recycle.Bin` on each drive | What was deleted, when, and where it used to be |
| Shortcuts and recent-files lists | Inside the user's profile | Which files were opened, even if they no longer exist |
| Scheduled tasks and services | Task Scheduler, the list of services | Automatic jobs an attacker set up |
| Browser history, downloads, cookies | The browser's profile folder | Which sites were visited, what was downloaded |

In Mom's case, the System log's `7045` showed a new service installed three nights before the attack, and Prefetch showed an unfamiliar program running for the first time on New Year's Eve evening. Two separate sources telling the same story made the conclusion more solid. (The details are the story's.)

## 8. Chain of custody

Jess read the sheet taped to the envelope. "What if this didn't exist?"

"Imagine there's a trial. The defense lawyer says, 'Who says this disk came from that laptop? Where was it for ten days? How do we know nobody added something?' If you can't answer, the evidence gets weaker, no matter how strong it looked."

**Chain of custody** is the evidence's life story. A good record includes:

- What the evidence is: description, serial number, where it came from.
- When and by whom it was collected, with which method and tool.
- The hash at the time of collection.
- Every handoff: date, time, who gave it, who received it, and why.
- Where it's stored (a locked cabinet, a sealed envelope).
- Whether the hash was checked again each time it was opened.

> It's like the cash bag at a school bake sale. Every time it passes from one volunteer to the next, both sign the sheet. If money turns up missing, the sheet shows whose hands it was in and when.

## 9. A few tool names

Professional forensic analysts use many tools. Here are just names and jobs, so you can look them up later:

| Tool | Job |
|---|---|
| **Autopsy** | A free, open-source tool for analyzing disk images, built on The Sleuth Kit. Shows files, deleted files, browser history and timelines in one place |
| **FTK Imager** | A free imaging tool. Copies disks or memory and calculates hashes along the way |
| **Volatility** | An open-source framework for analyzing memory copies. Finds which processes were running and which connections were open |

To learn, you can find practice disk images made for training, and CTF competitions ([Chapter 15](15-ethical-hacking.html)) such as picoCTF often have a forensics category. Practice on those.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

Forensic techniques make it very easy to pry into someone else's private life, and that's exactly why the limits matter.

- **Only on your own devices, or with written permission.** Searching a family member's, friend's, partner's, classmate's or employee's phone or computer without permission is wrong and, in many cases, a crime under federal and state law. "I was suspicious" is not an excuse.
- **Evidence for a legal case** is a job for the police or qualified examiners. If you dig around yourself, you can destroy evidence and weaken the case. In that situation, leave the device untouched and contact the authorities.
- **Keep what you see private.** During an investigation you may see other people's personal photos, messages and data. Looking at them, keeping them or telling anyone beyond what the job requires is a serious breach of professional ethics.
</div>

Sami put the envelope back in the cabinet and added a new line to the chain-of-custody sheet, with the date and time: "Shown to Maya Rahman and Jess Kim, for teaching. Envelope not opened."

Jess laughed. "You have to write that down too?"

"You write everything down. In forensics, if it isn't written down, it didn't happen."

<quiz>
Q: When collecting evidence from a running computer, what should you collect first?
- Old backup tapes
- Files on the hard drive
+ Memory and live connection data
Why: Following the order of volatility, collect what disappears first. Memory is lost when the computer turns off, while disks and archives last much longer.

Q: What does a write blocker do?
- Encrypts the data on the disk
+ Allows reading from the disk but blocks writing to it
- Recovers deleted files
- Calculates the disk's hash
Why: A write blocker is a one-way door, so the original evidence doesn't change while it's being copied.

Q: Six months later, the SHA-256 hash of a disk image is calculated again and matches the one written down at collection. What does that mean?
- The image contains no malware
- The attacker's identity is confirmed
+ Not a single byte of the image has changed since it was made
- The image is encrypted
Why: A matching hash proves integrity: the copy is exactly as it was. It says nothing about what's inside or who is guilty.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- **Digital forensics** means collecting, preserving, analyzing and presenting evidence without destroying it. Work on copies, write everything down. NIST SP 800-86 names the steps: collection, examination, analysis, reporting.
- Kinds of evidence: memory, network state, disk, logs, cloud accounts, phones, even a receipt in a drawer. Download online-account evidence early.
- **Order of volatility** (RFC 3227): collect what vanishes first. Memory first, archives last.
- A **forensic image** copies every byte of a disk, deleted fragments included, though on SSDs **TRIM** often clears deleted data. A **write blocker** stops writes to the original.
- A **hash** (usually `SHA-256`) proves the copy hasn't changed.
- A **timeline** tells the story. Watch out for time zones, wrong clocks and faked timestamps.
- Common **artifacts**: event logs, Prefetch, the registry, the Recycle Bin, browser history.
- **Chain of custody** is the evidence's life story. Tool names: Autopsy, FTK Imager, Volatility.
- Only on your own devices or with permission. Evidence for a legal case belongs with the authorities.
</div>
