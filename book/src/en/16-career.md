title: A Career in Cybersecurity
subtitle: Maya's first steps, and the road ahead of you
short: Careers
---
After Marcus drove off, nobody in the Rahman house went to bed early. Mom made tea, Dad had an hour before leaving for his night shift, Sami took the armchair by the window, and Maya sat cross-legged on the living-room rug with her notebook. Ayaan pretended to play his console with the sound off, which meant he was listening.

"You're serious?" Mom asked. "You want to be a computer security guard?"

Maya nodded, a little nervous. "I'm serious. But I'm not a coding genius. I'm in regular computer science, not AP. I clicked Marcus's fake link. Can someone like me actually do this?"

Sami laughed. "You know who catches the best alerts on my team? A guy who used to work at a call center. The biggest qualities in this field are curiosity and sticking with it. These past months you've shown both. You tracked down the fake hoodie site, you helped write the incident timeline after New Year's Eve, you copied every line of Marcus's report and fixed his typos. And clicking once is how you learn that urgency works on everyone. Grades and degrees help, but skills open the door."

Dad put down his mug. "At the hospital, the security team visits every unit once a year to drill us on phishing. I always thought they were a bit annoying. Now I think they might be the busiest people in the building."

"So where do I start?" Maya asked.

"First, let's see how many different jobs there are," Sami said. "Then you'll pick a direction."

## One field, many rooms

"Cybersecurity" isn't one job. It's a neighborhood of jobs. Almost every chapter of this book hides a different career.

| Role | What they do | Where you saw it in this book |
|---|---|---|
| **SOC analyst** | Watches logs and alerts, digs into suspicious events. Many careers start here | Sami's watch room ([Chapter 12](12-soc.html)) |
| **Incident responder** | Puts out the fire: isolate, clean up, recover | New Year's Eve ransomware ([Chapter 13](13-incident.html)) |
| **Penetration tester** | Tests like an attacker, with permission, to find holes | Marcus ([Chapter 15](15-ethical-hacking.html)) |
| **Security engineer** | Builds and runs defenses: firewalls, MFA, logging, encryption | Setting up the home network ([Chapter 5](05-network.html)) |
| **Cloud security** | Protects cloud settings, access and secret keys | The publicly listable receipts ([Chapter 11](11-cloud.html)) |
| **Application security** | Works with developers so code is safe from the start | The order-number bug ([Chapter 10](10-web.html)) |
| **GRC analyst or auditor** | Governance, risk and compliance: policies, laws, standards | Mom's written rules ([Chapter 14](14-risk-law.html)) |
| **Digital forensics** | Collects and analyzes evidence after an incident | [Deep dive: digital forensics](t-10-forensics.html) |
| **Threat intelligence** | Tracks which attacker groups use which techniques, and warns others | Indicators and MITRE ATT&CK ([Chapter 12](12-soc.html)) |

Maya stared at the table for a long time. "They all sound fun."

"Everyone feels that at the start," Sami said. "The good news: the first year or two is the same foundation for all of them. You can choose a room later."

<div class="box math" markdown="1">
<span class="t">Key idea</span>

Roughly, the roles fall into three groups:

- **Blue team**: defends. SOC, incident response, security engineering, forensics.
- **Red team**: attacks with permission to show weaknesses. Pentesting, red teaming.
- **GRC**: rules, risk and accountability. Policy, audit, compliance.

When red and blue work side by side, people call it purple teaming. There are usually more openings on the blue and GRC sides. Red team work sounds exciting, but to be good at it you have to deeply understand defense too.
</div>

### A map of the roles: the NICE Framework

"Is there an official list?" Jess asked. She had come over after dinner and was sharing the rug.

"There is," Sami said. "In the US, NIST publishes the **NICE Workforce Framework for Cybersecurity**, usually just called the NICE Framework. Schools, employers and government agencies use it as a shared dictionary of cybersecurity work."

It sorts dozens of work roles into seven categories:

| Category | In plain words |
|---|---|
| Oversight and Governance | Leading, planning, policy, law, training |
| Design and Development | Designing and building secure systems and software |
| Implementation and Operation | Installing, running and maintaining systems and networks |
| Protection and Defense | Watching, detecting and responding to attacks |
| Investigation | Investigating cybercrime and analyzing digital evidence |
| Cyberspace Intelligence | Gathering and analyzing intelligence about cyber threats |
| Cyberspace Effects | Authorized operations in cyberspace, mostly government and military |

Each role is described by tasks, knowledge and skills, and the framework also defines competency areas. NIST updates the components from time to time (version 2.2.0 came out in April 2026), so check the [NICE Framework resource center](https://www.nist.gov/itl/applied-cybersecurity/nice) for the current list. A handy trick: when a job post confuses you, find the closest NICE work role and read its tasks. That tells you what the job really involves.

## The skills ladder

Sami drew a ladder in Maya's notebook. "Think of it like a house. If the foundation isn't solid, you can't pour the roof."

<figure>
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="40" y="230" width="520" height="50" rx="6" fill="#e8eef7" stroke="#1d4e89"/>
<text x="300" y="252" text-anchor="middle" fill="#1d4e89" font-weight="700">Foundation: computers, networking, Windows and Linux</text>
<text x="300" y="270" text-anchor="middle" fill="#5b6b67" font-size="11">Chapters 4, 5, 8 and the Linux deep dive</text>
<rect x="90" y="165" width="420" height="50" rx="6" fill="#fff6e8" stroke="#c0561f"/>
<text x="300" y="187" text-anchor="middle" fill="#c0561f" font-weight="700">Tools: Python scripting, command line, logs</text>
<text x="300" y="205" text-anchor="middle" fill="#5b6b67" font-size="11">automate small jobs, dig through data</text>
<rect x="140" y="100" width="320" height="50" rx="6" fill="#e8f3ec" stroke="#2e8b57"/>
<text x="300" y="122" text-anchor="middle" fill="#2e8b57" font-weight="700">Core security ideas</text>
<text x="300" y="140" text-anchor="middle" fill="#5b6b67" font-size="11">this whole book: CIA, crypto, web, IR, risk</text>
<rect x="190" y="35" width="220" height="50" rx="6" fill="#f3effa" stroke="#7b5cc4"/>
<text x="300" y="57" text-anchor="middle" fill="#7b5cc4" font-weight="700">One specialty</text>
<text x="300" y="75" text-anchor="middle" fill="#5b6b67" font-size="11">SOC, pentest, cloud, GRC...</text>
<text x="40" y="22" fill="#1f2d2b" font-weight="700">From the bottom up</text>
</svg>
<figcaption>The skills ladder. Many people want to jump straight to the roof ("I'll be a hacker"), but without the lower steps the top one doesn't hold.</figcaption>
</figure>

### Foundation: computers and networks

If you don't know how packets travel, or how IP, ports, DNS and HTTP work, no alert will make sense. [Chapter 4](04-internet.html) and [Chapter 5](05-network.html) are the start. You need to be comfortable with both Windows and Linux, because most office laptops run Windows and most servers run Linux.

### Tools: a little programming

"Do I have to become a programmer?" Maya asked.

"Not a full-time software developer, but you should be able to write small tools," Sami said. "Say a log file has ten thousand lines, and you need to know which IP address had the most failed logins. Count by hand? Ten lines of Python does it." She wrote in the notebook:

```python
from collections import Counter

counts = Counter()  # failed password attempts per IP address in auth.log
with open("auth.log", encoding="utf-8") as f:
    for line in f:
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            counts[ip] += 1

for ip, n in counts.most_common(5):
    print(ip, n)
```

"Run it on logs from your own lab. The first time you won't understand it. By the tenth time you'll be changing it yourself."

AI coding assistants can help explain code like this, Sami added, but only if you check what they produce and understand every line before you run it. "An employer is hiring your judgment, not your chatbot's."

### People skills: the part nobody teaches

Sami paused. "Here's something people don't tell you. Half of this job is writing and explaining. Think of Marcus's report: if Mom and Ms. Carter couldn't understand it, two days of testing would have been wasted. At the end of my shift I write a handover note, and the next shift starts from it."

| Skill | Why it matters |
|---|---|
| Clear writing | Reports, incident notes, policies |
| Explaining simply | Helping non-technical people understand risk |
| Teamwork | Incidents are solved by teams, not lone heroes |
| A calm head | When an attack happens at 3 a.m. |
| Honesty and ethics | You'll hold the keys to other people's secrets |

After reading the last row, Mom said, "That's the real one. I don't give my clients' files to just anyone."

## Your own lab: a place to practice

In [Chapter 15](15-ethical-hacking.html), Marcus described a home lab. With Sami's help, the family set aside an old laptop that nobody used anymore, wiped clean and ready for experiments.

- **VirtualBox** with a few virtual machines: a Linux, a Windows evaluation version, and a deliberately vulnerable target.
- Virtual network set to **Host-only**, so nothing in the lab reaches the internet or the family's other devices.
- Turn on logging in the lab's Linux, type wrong passwords on purpose, see what shows up in the log, and count it with the Python script above. One lab, both attack and defense.
- Building a lab in the cloud? Careful: once you pass the free tier, bills arrive, and one wrong setting can expose a vulnerable machine to the entire internet. Start on your own computer, and ask a parent before signing up for anything that needs a card.

## Paths for teens: start now

"Do I have to wait for college?" Maya asked.

"Not at all," Sami said. "Some of the best people I know started in high school, through competitions and clubs."

| Path | What it is |
|---|---|
| **CyberPatriot** | The Air & Space Forces Association's national youth cyber education program. Its National Youth Cyber Defense Competition has teams of middle and high school students, with an adult coach, securing simulated computers and networks. High school teams compete in the Open or All Service division, and there's a Middle School division. See [uscyberpatriot.org](https://www.uscyberpatriot.org) |
| **picoCTF** | Carnegie Mellon's free capture-the-flag program. Since May 2026 its year-round practice lives at the [CyLab Security Academy](https://cylabacademy.org), which still runs an annual competition for US middle and high school students |
| **National Cyber League (NCL)** | Seasonal CTF-style games for students in US and Canadian high schools and colleges, with a year-round practice "Gymnasium", an individual game and a team game. There's a season fee, so check [nationalcyberleague.org](https://nationalcyberleague.org) |
| **School clubs and classes** | A cyber or computer club, computer science classes, a career-tech program, or college courses through dual enrollment, where your school offers them |
| **Free learning sites** | TryHackMe, PortSwigger Web Security Academy, OverTheWire's Bandit game (see below) |

Ms. Carter, who had stopped by to drop off the signed report, heard the word "CyberPatriot" from the hallway. "I've been asked to coach a team for years," she said. "If you, Jess and Leo sign up, I'll do it next fall."

Leo, still on the video call, said, "Only if I get to be the one who catches the phishing."

## Portfolio: show what you learned

"In interviews everyone says 'I learned this'," Maya said. "How do I stand out?"

"With proof," Sami said. "A certificate is one kind of proof. Your own work is stronger proof."

- **Write-ups**: explain step by step how you solved a CTF puzzle or lab. But don't publish solutions while a competition is running, or where the platform's rules forbid it.
- **GitHub**: your small scripts, like the log counter. Never put passwords or API keys in code. Remember [Chapter 11](11-cloud.html)?
- **A blog**: explaining what you learned in plain words helps others, and proves you really understand it.
- **Lab diary**: how you built your home lab, what broke, what you learned.
- **Competition results**: your CyberPatriot or NCL results, and what your team learned.

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Never put a real organization's data, anyone's password, results of scans done without permission, or anything confidential from a job or school in your portfolio. If Maya wants to write about Marcus's pentest of the team site, she'll ask Ms. Carter and Mom first, and leave out the team's name, addresses and technical details. Knowing how to keep secrets is part of proving you're qualified.

Also keep your own privacy: don't put your home address, school schedule or phone number in a public portfolio, especially while you're under 18.
</div>

## Certifications at a glance

A certification is proof that you passed a recognized exam. Employers often use them to filter applications. But remember, a certificate doesn't replace skill. It's one piece of evidence of skill.

| Certification | For whom | What it covers |
|---|---|---|
| **ISC2 CC** (Certified in Cybersecurity) | Absolute beginners | Security principles, risk, networks, access control, incident response |
| **CompTIA Security+** | Entry level, very widely known | A broad foundation in security |
| **CompTIA CySA+** | Heading toward SOC or analyst work | Log analysis, threat detection, response |
| **CompTIA PenTest+** | Heading toward pentesting | Planning, scoping, testing and reporting |
| **OSCP** (OffSec) | Serious about pentesting | A tough hands-on exam: break into a real lab within a time limit and write a report |
| **GIAC** (many certifications) | Specialists, often after SANS training | Deep, focused topics like incident handling or forensics |
| **CISSP** (ISC2) | Experienced professionals and managers | Security management and design. Full certification needs about five years of paid work experience |

A few updates, checked as this book was written (December 2026):

- ISC2 ran a "One Million Certified in Cybersecurity" program that gave free CC training and a free exam. It closed to new enrollments on May 20, 2026, and free exam codes already issued must be used by December 31, 2026. After that the standard exam fee applies (US$199 at the time of writing, plus a yearly membership fee once certified). Check [isc2.org](https://www.isc2.org) for current prices.
- CompTIA launched the new Security+ (V8, exam code `SY0-801`) on November 17, 2026. The previous English exam, `SY0-701`, is scheduled to retire on June 11, 2027. Check [comptia.org](https://www.comptia.org) before you book.
- Since November 2024, new OSCP passes also earn **OSCP+**, which expires after three years unless renewed. The plain OSCP doesn't expire.
- Age rules and parental-consent requirements for teen test-takers differ between exam providers, so check the official site.

<div class="box warn" markdown="1">
<span class="t">Careful</span>

- Exam fees are not small. Before spending money, make sure the certification fits your goal, check the official website for current information, and ask whether your school, a program or a future employer will pay.
- Don't buy "leaked questions" or "dumps". It breaks the exam rules, can get your certificate revoked, and interviewers spot the gap in the first technical question.
- Ads promising "pay us and get a guaranteed certificate and job" are almost always scams. So are "recruiters" who ask you to pay for training or equipment before you start. Remember the greed traps in [Chapter 3](03-phishing.html).
</div>

## Free places to learn

The good news: most of this field's knowledge is free. What it costs is time and patience.

| Topic | Where |
|---|---|
| Puzzles and CTFs | picoCTF, now at the [CyLab Security Academy](https://cylabacademy.org): the best beginner start |
| Linux command line | OverTheWire's Bandit game, and [Deep dive: Linux](t-2-linux.html) |
| Step-by-step labs | [TryHackMe](https://tryhackme.com)'s free rooms |
| Web security | [PortSwigger Web Security Academy](https://portswigger.net/web-security), [OWASP](https://owasp.org) |
| Packets and networks | [Wireshark](https://www.wireshark.org) and [Deep dive: Wireshark](t-5-wireshark.html) |
| Frameworks and standards | [NIST](https://www.nist.gov) cybersecurity publications, [CISA](https://www.cisa.gov) guidance |
| Certification prep | Many instructors post full courses free on YouTube, for example Professor Messer for Security+ |

Don't just read. Find places where you have to use your hands. And instead of starting ten courses at once, finish one.

## Learn with others, not alone

Security people are surprisingly happy to help. Sami's advice for Maya:

- Join or start a club at school. CyberPatriot and NCL teams are the easiest way in, and competing as a team is the most fun way to learn.
- Organizations like OWASP have local chapters with meetups, and many cities host low-cost community conferences called BSides. Ask a parent to come along to your first one.
- Ask questions in online forums and groups, but walk away from anyone offering to "teach hacking" or "get into someone's account". Good communities are strict about ethics, and no real mentor asks a teenager for private photos, money or secrecy.
- Once you've learned a bit, help beginners. Teaching is learning twice.

Sami added, more softly, "And Maya, there still aren't many women in this field. Someone will tell you it's not for girls. Don't listen. Some of the best threat hunters on my team are women. Groups like Women in CyberSecurity (WiCyS) exist exactly so you're never the only one in the room. This field needs people like you."

## Where the jobs are

Mom is a bookkeeper, so her question was direct. "She studies, she learns. Then who hires her?"

Sami deliberately didn't name a salary. "Pay varies a lot with the employer, the skills, the experience and the city, and the market changes fast. But I can tell you who hires security people."

- **Banks and financial companies**: strict regulations, their own security teams and SOCs. Where Sami works.
- **Hospitals and healthcare**: patient records and life-critical systems. Where Dad works.
- **Government**: federal, state and local agencies. Some jobs require US citizenship and a security clearance, which means a background check where honesty and a clean record matter a lot.
- **Tech and cloud companies**: product security, cloud security, application security.
- **Managed security service providers (MSSPs)**: companies that run SOCs or do pentests for other organizations. Marcus works for one.
- **Schools, universities, utilities and retailers**: everyone with data or systems to protect.

"Lots of people's first job isn't called 'security' at all," Sami said. "IT help desk, network or system administrator: starting there and moving into security is a very common path. That's where the foundation gets solid."

<div class="box local" markdown="1">
<span class="t">Outside the US</span>

Programs, competitions and job markets differ by country; look for national cyber competitions, university clubs and your government's official cybersecurity agency. (Readers in Bangladesh: switch to the Bangla version for a short guide to getting started from there.)
</div>

## Maya's six-month plan

It was past eleven. Dad had left for his shift with a hug and a "proud of you". Sami and Maya made a plan in the notebook. School and robotics come first, so about five or six hours a week: two weeknight evenings and part of the weekend.

| Month | Learn | Hands-on | Proof at month's end |
|---|---|---|---|
| 1 | Computer and network basics: IP, ports, DNS, HTTP | `ping`, `traceroute`, `nslookup`, Wireshark on her own traffic | A write-up in her own words: "How one T-shirt order travels the internet" |
| 2 | Linux command line, file permissions, logs | Build the home lab, OverTheWire Bandit | First lab diary entry |
| 3 | Python basics | The log-counting script, small puzzles | First script on GitHub |
| 4 | Core security ideas: this book again, with the deep dives | Easy picoCTF puzzles | Three write-ups |
| 5 | Web security and blue-team work: logs, alerts, incidents | PortSwigger labs, a SOC-style learning path on TryHackMe | A practice incident report |
| 6 | Start studying for an entry-level certification, polish the portfolio | Practice tests, sign up for NCL or a CyberPatriot team | Updated résumé and portfolio, a summer internship or job-shadow application |

"Six months won't make you an expert," Sami warned. "But in six months you'll know which direction you want, and you'll have a real foundation. This isn't a sprint. It's a long walk."

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

Make your own six-month plan.

1. Write down honestly how many hours a week you can give. Even three is fine, as long as it's regular. Sleep, school and family come first.
2. Start from the table above. Skip or shorten months you already know.
3. Set one piece of "proof" for the end of each month: a write-up, a script, a lab diary entry.
4. Find a partner, a friend or someone from a club, and compare progress every week.
5. Mark a date six months from now on your calendar. That day, open this plan and see how far you came.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Leo said, "I'll spend six months just learning hacking tools. Networks are boring." If you were Sami, what would you tell Leo?

<details markdown="1"><summary>Show answer</summary>

Learning to run a tool is easy. Understanding what the tool tells you is hard. If Nmap says port `3306` is open, you need to understand networks and servers to know why that's dangerous. Tools change, new ones appear every few years, but foundational knowledge stays. And tools must only be run in your own lab or on platforms that allow it. Leo's love of video editing can help too: explaining a concept in a short video, or making a walkthrough of a finished CTF puzzle, is a great portfolio piece. And CTFs are games, ones you can only win with the foundation.
</details>
</div>

## One year later

The next October. Fundraiser week again, the same flood of T-shirt orders. Leo was editing the hype video on a legally licensed editor the school paid for. Ayaan had a different passphrase on every game account, all saved in a password manager, and had taught two friends to do the same. The doorbell and the console hummed along on their own network.

Last week a DM had arrived on @mapleridgebots: "Meta Support: copyright violation, your account will be removed in 24 hours." Jess took a screenshot, reported it from inside the app, posted a warning in the parents' group chat, and went back to the order spreadsheet. A year earlier the same message had cost them the account.

Mom's bookkeeping business had a one-page set of rules taped beside her desk, offline backups that she tested every month, and two new clients who had chosen her partly because, as one put it, "you actually know what to do with our data." She had started giving a short talk on payment scams at the small-business association downtown.

Maya's CyberPatriot team, coached by Ms. Carter, had just finished its first practice round. Her blog had eight write-ups, her GitHub had a few small scripts, and over the summer she had spent two weeks as an intern on the IT help desk at Dad's hospital. Her supervisor wrote in her evaluation: "Her incident notes were clearer than some of our experienced staff's."

On the night before the fundraiser closed, Sami came over with a box of donuts. Mom was writing something on the last page of her notebook, the one where she kept the business rules.

"What are you writing, Mom?" Maya asked.

Mom turned the notebook around. In neat handwriting:

> "Security isn't something you buy once and install. It's a habit, like locking the front door, and you do it every day. The strongest lock is learning to ask 'is this real?', and when you make a mistake, saying so instead of hiding it."

Sami read it for a long time. "I've done this work for years," she said. "Nobody has ever put it better."

<quiz>
Q: Which role, where many careers begin, watches logs and alerts to find suspicious events?
- GRC auditor
+ SOC analyst
- Penetration tester
- Application developer
Why: SOC analysts monitor and investigate security alerts. That's exactly Sami's job.

Q: What is the bottom step, the foundation, of the skills ladder?
- Running hacking tools
- An advanced certification
+ Knowledge of computers, networking and operating systems
- Winning a bug bounty
Why: Without understanding networks and operating systems, no alert, scan result or attack makes sense. Everything else stands on this.

Q: What is the NICE Framework?
- A free hacking toolkit from NIST
- A certification exam for SOC analysts
- A US law about cybercrime
+ NIST's shared dictionary of cybersecurity work roles, tasks, knowledge and skills
Why: The NICE Workforce Framework for Cybersecurity organizes work roles into categories so schools, employers and learners can describe cybersecurity work the same way.

Q: Which of these should NOT go in your portfolio?
- Your home lab diary
- A write-up of a CTF that has ended
+ Real logs from a workplace and results of scans done without permission
- A log-analysis script you wrote
Why: Other people's confidential data or unauthorized work is wrong both ethically and legally. Knowing how to protect secrets is part of being qualified.

Q: Someone messages you: "Pay $500 for our course and we guarantee a certificate and a bank security job." What is the most likely explanation?
+ A greed-based scam, like the social engineering in Chapter 3
- A great opportunity you should grab before it's gone
- A new government program
- A bank's official hiring process
Why: Real hiring doesn't sell guaranteed jobs. Urgency and promises of easy rewards are classic social engineering.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- Cybersecurity is a neighborhood of jobs: SOC, incident response, pentesting, security engineering, cloud, application security, GRC, forensics, threat intelligence. Blue, red, purple and GRC teams.
- The **NICE Framework** from NIST maps the field into seven categories of work roles, with tasks, knowledge and skills. Use it to decode job posts.
- The skills ladder: **foundation** (networks, operating systems), **tools** (Python, command line), **core security ideas**, then **one specialty**.
- Writing, explaining, teamwork, a calm head and honesty matter as much as technology.
- Teens can start now: **CyberPatriot**, **picoCTF** (CyLab Security Academy), the **National Cyber League**, school clubs and classes.
- Build an isolated **home lab**. Show your own work in a **portfolio**, never anyone's secrets, and protect your own privacy.
- Certifications (ISC2 CC, Security+ `SY0-801`, CySA+, PenTest+, OSCP, GIAC, CISSP) help but don't replace skill. Details change, so check official sites. Avoid dumps and "guaranteed job" scams.
- Jobs are in banks, healthcare, government, tech, MSSPs and more. Many people start in IT support.
- A realistic six-month plan, regular practice, and one piece of proof every month.
</div>

<p class="cliff">And you, who have been sitting at the Rahmans' kitchen table all this time: you now know what a phishing message looks like, why passwords should be long, which road a packet takes, why a site with a padlock can still be fake, what to do first on the night of an attack, and why permission comes before everything. Use it to protect yourself first. Then stand beside the people around you, your parents, your brothers and sisters, your grandparents, the small business down the street, who may not have a Sami to call. And if, like Maya, you've started wondering, "Could I do this for a living?", the answer is yes, you can. Take the first step today. Maya's Cyber School ends here, but your road is just beginning.</p>
