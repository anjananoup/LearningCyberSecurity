### 3-2-1 Backup Rule | 3-2-1 Backup Rule | 11,13
Keep at least 3 copies of important data, on 2 different kinds of storage, with 1 copy somewhere else (offsite or offline). Today many people add one copy that can't be changed or deleted (immutable or offline), so ransomware can't reach it. Sami sets this up for Mom's client files: laptop, external drive, and a cloud backup with versioning.

### Adware | Adware | 9
Software that forces ads on you, often hidden inside "free" apps or cracked software. If full-screen ads suddenly pop up on Ayaan's phone after he installs a game mod, adware is the first suspect.

### AES (Advanced Encryption Standard) | AES (Advanced Encryption Standard) | 6
The most widely used symmetric cipher in the world: the same key locks and unlocks the data. Keys are `128`, `192` or `256` bits long, and when used correctly, guessing the key with today's computers is practically impossible.

### Antivirus | Antivirus | 8,9
A program that finds and blocks known malicious software, such as Microsoft Defender on Mom's Windows laptop. Like a guard who recognizes known troublemakers: very useful, but not perfect against brand-new tricks, so keep it updated.

### API (Application Programming Interface) | API (Application Programming Interface) | 10,11
A defined way for one program to talk to another. When the fundraiser site asks the payment processor to charge a card, it uses the processor's API, so that door also needs authentication, authorization and limits.

### API Key | API Key | 11
A secret string that identifies a program when it calls an API, like a key card for software. It must never be pasted into code or posted publicly: anyone who finds the team site's payment API key could act as the site.

### Asset | Asset | 1,14
Anything valuable that needs protecting: data, devices, accounts, even reputation. The @mapleridgebots Instagram, the fundraiser site and the parent contact list are all assets of the robotics team.

### Asymmetric Encryption | Asymmetric Encryption | 6
Encryption with a matched pair of keys: anything locked with the public key can be opened only with the matching private key. Like a mailbox slot: anyone can drop a letter in, but only the owner has the key to open the box.

### Authenticated Encryption | Authenticated Encryption | 6
Encryption that protects secrecy and also detects tampering, in one step. With a mode like AES-GCM, if anyone changes even one bit of the encrypted file Maya sends to the printer, decryption fails instead of producing garbage that looks real.

### Authentication | Authentication | 2
Checking that you really are who you claim to be. Proving it with a password, a code, a fingerprint or a passkey is authentication, like showing your school ID at the door.

### Authenticator App | Authenticator App | 2
A phone app that creates a new 6-digit code every 30 seconds as a second login step. Safer than SMS codes because a SIM swap can't steal it, but Maya learned the hard way that a fake login page can still trick you into typing it.

### Authorization | Authorization | 2,10
Deciding what you are allowed to do after you prove who you are. Every teammate can log in to the team's shared drive, but only Maya and Ms. Carter can see the donation records: that is authorization.

### Availability | Availability | 1,5
The "A" in the CIA triad: information and services are there when you need them. When the fundraiser site crashes on launch night, or ransomware locks Mom's files, availability is lost.

### Backup | Backup | 8,11,13
A separate copy of important files so you can get them back if the original is lost, damaged or locked. Backups only count if they run regularly and you test a restore now and then, which is how Mom got her files back in chapter 13.

### Baiting | Baiting | 3
Luring someone with something tempting, like a USB stick labeled "Senior Prank Plans" left in the parking lot, or a "free game mod". Curiosity does the rest: plug it in or install it, and the malware gets in.

### Base64 | Base64 | 4,6
A way to write any data using 64 plain characters (A-Z, a-z, 0-9, `+`, `/`). It is encoding, not encryption: no key is needed, and anyone can turn it back into the original instantly.

### Blue Team | Blue Team | 12,15
The defenders, who monitor systems and detect and respond to attacks. Everyone in Sami's SOC is on the blue team.

### Botnet | Botnet | 5,9
An army of malware-infected devices controlled remotely by one person, without their owners knowing. Botnets send spam and run DDoS attacks; the Mirai botnet of 2016 was built from cameras and routers that still used default passwords, which is why the Rahmans changed their router's admin/admin.

### Brute Force Attack | Brute Force Attack | 2,6
Trying every possible password or key until one works, like trying every combination on a locker. The longer the password, the more combinations exist and the longer it takes.

### Bug Bounty | Bug Bounty | 10,15
A program where an organization invites people to find and report security flaws, under published rules, in exchange for rewards or thanks. Testing outside the program's scope is not covered by its permission.

### Business Email Compromise (BEC) | Business Email Compromise (BEC) | 3,13
A scam where criminals pose as a boss, client or vendor by email, often from a hacked or look-alike account, to redirect payments or steal data. The "we changed our bank details, pay the invoice here" email Mom received is classic BEC; the fix is to call the client at a number you already have.

### Caesar Cipher | Caesar Cipher | 6
An ancient cipher that shifts every letter a fixed number of places, so with a shift of 3, `A` becomes `D`. There are only 25 possible keys, so you can break it by hand by trying them all.

### CAN-SPAM Act | CAN-SPAM Act | 14
A US federal law that sets rules for commercial email: no misleading headers or subject lines, a valid physical address, and a working way to unsubscribe that is honored. It applies when the robotics team emails parents about T-shirt sales, too.

### Certificate Authority (CA) | Certificate Authority (CA) | 7
A trusted organization that checks who controls a website and then issues its digital certificate, for example Let's Encrypt. Browsers trust a certificate because a trusted CA signed it, like a school office stamp on a hall pass.

### Certificate Transparency | Certificate Transparency | 7
A system of public, append-only logs where certificate authorities record every website certificate they issue. Site owners can watch the logs, so Maya could spot a certificate issued for a look-alike of mapleridgebots.example.

### Chain of Custody | Chain of Custody | 13
A written record of who collected a piece of evidence, when, where, and whom they handed it to. It shows the evidence wasn't changed along the way, which matters a lot if a case goes to court.

### Children's Online Privacy Protection Act (COPPA) | Children's Online Privacy Protection Act (COPPA) | 14
A US federal law, enforced by the FTC, that requires websites and online services aimed at children under 13 (or that knowingly collect their data) to get verifiable parental consent before collecting personal information. It is why 12-year-old Ayaan sees "ask a parent" screens in some games; the FTC updated the rule in 2025.

### CIA Triad | CIA Triad | 1
The three basic goals of security: Confidentiality (only the right people can see it), Integrity (it hasn't been changed without permission) and Availability (it works when needed). Almost every attack in this book breaks at least one of the three.

### Ciphertext | Ciphertext | 6
The scrambled output you get after encryption. Without the key, anyone reading it sees only a meaningless string of characters.

### CIS Controls | CIS Controls | 14
A prioritized list of practical security safeguards from the Center for Internet Security, grouped into 18 controls (version 8.1 at the time of writing). Its first "Implementation Group" is a good starting checklist for a small business like Mom's.

### Cloud Computing | Cloud Computing | 11
Renting someone else's computers, storage and software over the internet instead of owning them. The team's Google Workspace and the hosted fundraiser site both run in the cloud, on machines in a provider's data center.

### Cloud Storage Bucket | Cloud Storage Bucket | 11
A container for files in cloud storage. If its setting is accidentally "public", anyone on the internet can list and download what's inside, which is how the team's invoice PDFs almost leaked before Sami caught it.

### Computer Fraud and Abuse Act (CFAA) | Computer Fraud and Abuse Act (CFAA) | 14,15
The main US federal law against hacking: it makes accessing a computer without authorization, or beyond what you are authorized to do, a crime. States have their own computer crime laws too, and being a teenager does not make unauthorized "testing" legal.

### Confidentiality | Confidentiality | 1
The "C" in the CIA triad: only people who are allowed to see information can see it. If a stranger gets the parent contact list, confidentiality is broken.

### Cookie | Cookie | 9,10
A small piece of data a website stores in your browser, for example to remember that you are logged in. If a login (session) cookie is stolen, a thief can get into the account without the password or the MFA code.

### Credential Stuffing | Credential Stuffing | 2
Taking email and password pairs leaked from one site and trying them on many other sites. Because Mom used "Nasreen1979" everywhere, one leak could have opened every account she had.

### CSRF (Cross-Site Request Forgery) | CSRF (Cross-Site Request Forgery) | 10
While you are logged in to one site, a malicious page quietly sends a request to that site in your name, such as changing your shipping address. Defenses include a secret CSRF token in each form and SameSite cookies.

### CTF (Capture the Flag) | CTF (Capture the Flag) | 15,16
A security puzzle competition where you find a hidden "flag" by solving challenges. Platforms like picoCTF are a legal, safe way for students like Maya and Jess to practice.

### CVE (Common Vulnerabilities and Exposures) | CVE (Common Vulnerabilities and Exposures) | 8,15
A public catalog that gives each known vulnerability an ID, such as `CVE-2017-0144`, the Windows flaw WannaCry used in 2017. The shared ID lets everyone know exactly which problem they are talking about.

### CVSS (Common Vulnerability Scoring System) | CVSS (Common Vulnerability Scoring System) | 8,15
A method for scoring how severe a vulnerability is, from 0 to 10; the current version is CVSS v4.0. A high score helps decide what to fix first, but whether a flaw is being exploited right now (see KEV) matters too.

### Cyber Insurance | Cyber Insurance | 13,14
Insurance that can help cover costs after a cyber incident, such as recovery help, legal advice and notifying customers. Insurers usually ask about basics like MFA and backups first, and policies differ, so Mom would have to read what hers actually covers.

### CyberPatriot | CyberPatriot | 16
A US national youth cyber defense competition run by the Air & Space Forces Association, where student teams find and fix security problems in practice computers. Ms. Carter thinks it would be a great next season for the robotics kids.

### Cybersecurity | Cybersecurity | 1
The knowledge and habits that protect computers, networks, accounts and data from theft, damage and misuse. In Mom's words: the locks, the guard and the bookkeeping for everything you do online.

### Data Breach | Data Breach | 2,14
When protected information reaches someone not authorized to have it, such as millions of users' emails and passwords. You can check whether your email appeared in a known breach at haveibeenpwned.com.

### Data Breach Notification Law | Data Breach Notification Law | 13,14
A law that requires organizations to tell affected people, and sometimes regulators, when certain personal information is breached. All 50 US states have one, with different rules, which is why Mom had to check whether her clients needed to be notified after the ransomware attack.

### Data Broker | Data Broker | 14
A company that collects and sells personal information, such as names, addresses, phone numbers and relatives, gathered from public records and online activity. Some states let you ask brokers to delete your data, which can make doxxing harder.

### Data Minimization | Data Minimization | 14
Collecting and keeping only the personal data you actually need, for only as long as you need it. The fundraiser site doesn't need a parent's birthday to sell a T-shirt, so it shouldn't ask for one: data you never collect can't leak.

### DDoS (Distributed Denial of Service) | DDoS (Distributed Denial of Service) | 5
Flooding a website or server with fake traffic from many devices at once until real users can't get through. Like a thousand people crowding the school store's door so real buyers can't get in.

### Deepfake | Deepfake | 3,15
A fake video, picture or voice made with AI that looks or sounds like a real person. If "Maya's voice" calls Mom crying for money, the family code word and a call back to Maya's real number will reveal the truth.

### Defense in Depth | Defense in Depth | 1
Using several layers of protection instead of trusting just one. Like a house: a fence, a locked door, an alarm and a safe; if one layer fails, the next one still holds.

### Dictionary Attack | Dictionary Attack | 2
Trying words, names and popular passwords from a list instead of every possible combination. Passwords like "password123" or "robotics2026" fall in seconds this way.

### Diffie-Hellman Key Exchange | Diffie-Hellman Key Exchange | 6,7
A method that lets two parties agree on a shared secret key while talking in public, without an eavesdropper learning it. It is often explained with mixing paint colors: easy to mix, almost impossible to un-mix.

### Digital Certificate | Digital Certificate | 7
A website's digital ID card: it holds the site's name and public key and is signed by a certificate authority. Your browser checks it to make sure the encrypted connection really goes to mapleridgebots.example and not an impostor.

### Digital Forensics | Digital Forensics | 13
Collecting and examining digital evidence carefully, in a way that holds up later, to work out what happened. After the ransomware, Sami copied logs and made a timeline before anything was wiped.

### Digital Signature | Digital Signature | 6,7
A mathematical seal made with a private key that proves who created a message and that it hasn't changed since. Anyone can check it with the matching public key.

### DKIM (DomainKeys Identified Mail) | DKIM (DomainKeys Identified Mail) | 3
An email authentication method where the sending server adds a digital signature to each message, and receivers check it against a public key published in the sender's DNS. It shows the email really came from that domain and wasn't altered on the way.

### DMARC (Domain-based Message Authentication, Reporting and Conformance) | DMARC (Domain-based Message Authentication, Reporting and Conformance) | 3
A DNS policy that tells receiving mail servers what to do with email that fails SPF and DKIM checks (deliver, send to spam or reject) and sends reports to the domain owner. It makes it harder for scammers to send email that pretends to be from a domain.

### DNS (Domain Name System) | DNS (Domain Name System) | 4
The internet's phone book: it turns a name like `mapleridgebots.example` into an IP address like `203.0.113.10`. People remember names; computers need numbers.

### DNS Filtering | DNS Filtering | 5
Using a DNS service that refuses to look up known malicious or unwanted websites, so devices can't reach them. Set on the home router, it protects every device in the Rahman house, even the smart doorbell.

### DNS over HTTPS (DoH) | DNS over HTTPS (DoH) | 4,5
Sending DNS lookups inside an encrypted HTTPS connection, so people on the same network (like at a coffee shop) can't see or change which sites you look up. It hides the lookup, not the fact that you then connect to the site.

### DNS Spoofing | DNS Spoofing | 5
Feeding a device a fake DNS answer, so a real name leads to a fake site. Maya could type the right address and still land on a fake page.

### Double Extortion | Double Extortion | 9,13
A ransomware tactic: criminals steal copies of the data before encrypting it, then threaten to publish it if the victim doesn't pay. Even good backups don't stop the leak threat, which is why preventing data theft matters too.

### Doxxing | Doxxing | 3,14
Digging up and publishing someone's private information, like a home address or phone number, to harass or scare them. Limiting what you post publicly and checking data broker sites makes it harder.

### EDR (Endpoint Detection and Response) | EDR (Endpoint Detection and Response) | 9,12
Security software that watches what happens on a computer (processes, files, network connections), spots suspicious behavior and can isolate the machine. Unlike classic antivirus, it can catch an attack that uses no known malware file.

### Encryption | Encryption | 6
Scrambling data with a key so only someone with the right key can read it. A stolen encrypted laptop shows the thief nothing useful.

### End of Life (EOL) | End of Life (EOL) | 8
The point when a vendor stops releasing security updates for a product. Windows 10 reached end of support on October 14, 2025; a computer still running it stays exposed to every new flaw found after that date.

### End-to-End Encryption (E2EE) | End-to-End Encryption (E2EE) | 6
Encryption where only the sender and receiver can read the messages, not even the service in the middle. Apps like Signal and WhatsApp use it for chats.

### Ethical Hacking | Ethical Hacking | 15
Testing a system for weaknesses with the owner's written permission, so the problems can be fixed. Without permission, the same actions are a crime.

### Evil Twin | Evil Twin | 5
A fake Wi-Fi hotspot with the same name as a real one, like "MapleRidge_Coffee_Free", set up to watch or tamper with your traffic. Be careful on public Wi-Fi, and stick to HTTPS or a trusted VPN.

### Exploit | Exploit | 8,15
Code or a technique that takes advantage of a vulnerability. If the vulnerability is the broken lock, the exploit is the trick that opens it.

### False Positive | False Positive | 12
An alert that looks like an attack but is actually harmless. Sami's alarm about a "login from a strange place" turns out to be a coworker on vacation: a false positive.

### Firewall | Firewall | 5
A guard between networks that allows or blocks traffic based on rules. The home router's firewall stops outsiders from connecting to devices inside the house.

### FTC Safeguards Rule | FTC Safeguards Rule | 14
An FTC rule under the Gramm-Leach-Bliley Act that requires many non-bank "financial institutions", including tax preparation firms, to run a written information security program. Since May 2024, covered businesses must also tell the FTC within 30 days about certain breaches affecting 500 or more people; whether it applies to a given bookkeeper depends on the services offered, so Mom checks the FTC's guidance.

### Full Disk Encryption | Full Disk Encryption | 8
Encrypting a computer's entire drive, such as with BitLocker on Windows or FileVault on a Mac. If Mom's laptop is stolen, her clients' files stay unreadable without her sign-in.

### Gift Card Scam | Gift Card Scam | 3
A scam where someone posing as a boss, a government agency, tech support or a relative tells you to pay with gift cards and read them the numbers. No real agency or business asks for payment in gift cards; that request alone means it's a scam.

### GRC (Governance, Risk and Compliance) | GRC (Governance, Risk and Compliance) | 14,16
The side of security that deals with rules, risk management and meeting laws and standards. A good career path for people who like planning and writing as much as tech.

### Hash Function | Hash Function | 2,6
A one-way function that turns any data into a fixed-size "fingerprint". The same input always gives the same output, but you can't go backwards, which is why websites store password hashes, not passwords.

### HSTS (HTTP Strict Transport Security) | HSTS (HTTP Strict Transport Security) | 7
A website setting that tells the browser: "Only ever connect to me over HTTPS." It stops an attacker from quietly downgrading the connection to plain HTTP.

### HTTP (Hypertext Transfer Protocol) | HTTP (Hypertext Transfer Protocol) | 4,7
The language browsers and web servers use to request and send web pages. Plain HTTP is not encrypted, so anyone on the path can read it.

### HTTPS (HTTP Secure) | HTTPS (HTTP Secure) | 7
HTTP protected with TLS encryption. The padlock means the connection is encrypted, not that the site is honest: the look-alike fundraiser site had a padlock too.

### IaaS (Infrastructure as a Service) | IaaS (Infrastructure as a Service) | 11
Renting basic computing parts, like virtual servers, storage and networks, in the cloud. You manage the operating system and everything above it.

### IAM (Identity and Access Management) | IAM (Identity and Access Management) | 11
The system that controls who can sign in and what each person or program can do. In the cloud, careful IAM with least privilege is one of the most important protections.

### IC3 (Internet Crime Complaint Center) | IC3 (Internet Crime Complaint Center) | 3,13
The FBI's website for reporting internet crime, at ic3.gov. Mom reported the ransomware attack there, and fraud reports can also go to the FTC at ReportFraud.ftc.gov.

### IDOR (Insecure Direct Object Reference) | IDOR (Insecure Direct Object Reference) | 10
A flaw where changing an ID in the address or request shows someone else's data, because the server doesn't check ownership. Mr. Cho changed the order number in the URL and saw other parents' addresses: textbook IDOR.

### IDS (Intrusion Detection System) | IDS (Intrusion Detection System) | 5,12
A system that watches network or computer activity and raises an alert when it sees signs of an attack. It warns, but doesn't block.

### Incident Response | Incident Response | 13
A planned way to handle a security incident: prepare, detect, contain, remove the cause, recover and learn. NIST's current guide, SP 800-61 Rev. 3, ties these steps to the NIST Cybersecurity Framework 2.0.

### Infostealer | Infostealer | 9
Malware that grabs saved browser passwords, session cookies, crypto wallets and other secrets and sends them to criminals. The "free" cracked video editor Leo installed carried one.

### Integrity | Integrity | 1,6
The "I" in the CIA triad: information is accurate and hasn't been changed without permission. If someone quietly changes the bank details on an invoice, integrity is broken.

### IOC (Indicator of Compromise) | IOC (Indicator of Compromise) | 12
A clue that a system may have been attacked, such as a known malicious IP address, a suspicious file hash or a strange domain. SOC analysts search their logs for IOCs.

### IoT (Internet of Things) | IoT (Internet of Things) | 5
Everyday devices connected to the internet, like the Rahmans' smart doorbell, smart speaker and Wi-Fi thermostat. Change default passwords, keep them updated and put them on a separate guest or IoT network.

### IP Address | IP Address | 4
A number that identifies a device on a network, like `192.168.1.20` at home or `203.0.113.10` on the internet. IPv4 addresses look like that; IPv6 addresses are longer and written in hexadecimal.

### IPS (Intrusion Prevention System) | IPS (Intrusion Prevention System) | 5,12
Like an IDS, but it can also block suspicious traffic automatically. A guard who doesn't just shout, but closes the door.

### ISO/IEC 27001 | ISO/IEC 27001 | 14
An international standard for running an information security management system (the current edition is from 2022). Organizations can be certified against it by an independent auditor.

### Keylogger | Keylogger | 9
Malware or a device that records every key you type, including passwords and messages. A big reason never to type passwords on a shared or public computer.

### Known Exploited Vulnerabilities (KEV) Catalog | Known Exploited Vulnerabilities (KEV) Catalog | 8
A list kept by the US Cybersecurity and Infrastructure Security Agency (CISA) of vulnerabilities that attackers are actually using in the wild. If a flaw on your computer is in KEV, patch it first, whatever its CVSS score.

### Least Privilege | Least Privilege | 8,11
Giving each person or program only the access it needs, and nothing more. Ayaan gets a standard account on Mom's laptop, not the admin account.

### Linux | Linux | 8,12,15
A free, open-source operating system that runs most web servers, cloud machines and many security tools. Learning its command line is a big step toward working in security.

### Living off the Land | Living off the Land | 9
When attackers use tools already built into the system, such as PowerShell or remote management tools, instead of bringing their own malware. Because these tools are legitimate, the activity blends in, so defenders watch for unusual behavior, not just bad files.

### Log | Log | 12
A record of events on a computer or service: who signed in, when, from where, and what failed. Without logs, you can't tell what happened after an incident.

### Look-alike Domain | Look-alike Domain | 3,7
A web address made to look like a real one, such as `mapleridge-bots.example` or `mapleridgebots-shop.example` instead of `mapleridgebots.example`. Check the real domain carefully, or use a bookmark, before you log in or pay.

### Malware | Malware | 9
Short for malicious software: any program made to harm, spy or steal, including viruses, worms, trojans, ransomware, spyware and infostealers.

### Man-in-the-Middle (MitM) | Man-in-the-Middle (MitM) | 5,7
An attack where someone secretly sits between two parties and reads or changes their traffic. HTTPS with a valid certificate is the main defense.

### MDM (Mobile Device Management) | MDM (Mobile Device Management) | 8
Software that lets an organization manage its phones and laptops centrally: enforce passcodes and encryption, push updates, and wipe a lost device. Schools and companies use it; for a one-person business like Mom's, built-in settings may be enough.

### MFA (Multi-Factor Authentication) | MFA (Multi-Factor Authentication) | 2
Logging in with two or more different kinds of proof: something you know (password), something you have (phone, security key) or something you are (fingerprint). A stolen password alone is no longer enough.

### MFA Fatigue | MFA Fatigue | 3
An attack where someone who already has your password sends login approval prompts again and again, hoping you'll tap "Approve" just to make them stop (also called push bombing). If you get prompts you didn't start, deny them and change your password.

### MITRE ATT&CK | MITRE ATT&CK | 12
A free public knowledge base of how real attackers behave, organized as tactics (their goals at each stage) and techniques (how they do it). SOC teams use it to describe attacks and check what they can detect.

### NAT (Network Address Translation) | NAT (Network Address Translation) | 4
How a home router lets many devices with private addresses (`192.168.1.x`) share one public IP address on the internet. The router keeps track of which reply belongs to which device.

### Network Segmentation | Network Segmentation | 5
Splitting a network into separate parts so a problem in one can't easily spread. The Rahmans put the doorbell, speaker and console on a guest/IoT network, away from Mom's work laptop.

### NICE Framework | NICE Framework | 16
The NICE Workforce Framework for Cybersecurity from NIST: a common list of cybersecurity work roles and the knowledge and skills each needs. Maya uses it to see which roles match what she enjoys.

### NIST Cybersecurity Framework (CSF) | NIST Cybersecurity Framework (CSF) | 1,14
A widely used guide from the US National Institute of Standards and Technology for managing cybersecurity risk. Version 2.0 (2024) has six functions: Govern, Identify, Protect, Detect, Respond and Recover.

### Nmap | Nmap | 15
A free network scanner that finds which devices are on a network and which ports and services they have open. Scan only your own network or targets you have permission to scan, like scanme.nmap.org.

### Non-repudiation | Non-repudiation | 6
Proof that someone can't later deny sending or signing something. A digital signature made with Mom's private key shows she approved an invoice, because only she holds that key.

### OAuth | OAuth | 2
A standard that lets you give one app limited access to your account on another service without sharing your password. When a T-shirt design app asks to "see your Google Drive files", that's OAuth: read what it asks for before you click Allow.

### OSINT (Open Source Intelligence) | OSINT (Open Source Intelligence) | 12,15
Gathering information from public sources like websites, social media and public records. Attackers use it to plan scams; defenders use it to see what's exposed about them.

### OTP (One-Time Password) | OTP (One-Time Password) | 2,3
A code that works only once or for a short time, sent by SMS or made by an app. Never share it with anyone, even someone who says they're from your bank: the real bank never asks for it.

### OWASP API Security Top 10 | OWASP API Security Top 10 | 10
OWASP's list of the most critical security risks for APIs (latest edition 2023), led by broken object-level authorization, the API version of IDOR. Useful when the fundraiser site's app talks to other services.

### OWASP Top 10 | OWASP Top 10 | 10
The Open Worldwide Application Security Project's list of the ten most critical web application security risks. The 2025 edition starts with Broken Access Control, Security Misconfiguration and Software Supply Chain Failures.

### PaaS (Platform as a Service) | PaaS (Platform as a Service) | 11
A cloud service where the provider runs the servers and operating system, and you just deploy your app. You still own your code, data and settings.

### Packet | Packet | 4
A small chunk of data sent across a network, with a header saying where it comes from and where it's going. A T-shirt order travels to the fundraiser site as many packets.

### Parameterized Query | Parameterized Query | 10
A way of sending database queries where user input is passed separately from the command, so it can never be run as code. The main fix for SQL injection.

### Passkey | Passkey | 2
A password replacement that uses a key pair stored on your device, unlocked with your fingerprint, face or PIN. It only works on the real website it was made for, so it can't be phished the way Maya's password and code were.

### Passphrase | Passphrase | 2
A long password made of several random words, like "violin-taco-orbit-maple". Long, easy to remember, and hard to guess.

### Password Manager | Password Manager | 2
An app that creates, stores and fills strong, unique passwords for every site. You remember one strong master password; it remembers the rest, and it won't fill a password on a fake site.

### Patch | Patch | 8
A software update that fixes a bug or security flaw. Mom's ignored update pop-ups were patches waiting to be installed.

### PCI DSS (Payment Card Industry Data Security Standard) | PCI DSS (Payment Card Industry Data Security Standard) | 14
The security standard for anyone who stores, processes or transmits card data (version 4.0.1 at the time of writing). Using a payment processor's hosted checkout keeps card numbers off the fundraiser site and shrinks what the team must handle.

### Peer-to-Peer (P2P) Payment App | Peer-to-Peer (P2P) Payment App | 3
Apps like Venmo, Zelle and Cash App that send money between people instantly. Payments are fast and often can't be reversed, which is why scammers love them: only pay people you know and have verified.

### Penetration Testing | Penetration Testing | 15
An authorized, simulated attack to find weaknesses before real attackers do, ending in a report with fixes. Marcus tested the fundraiser site only after Mom, Ms. Carter and the school signed the scope.

### Phishing | Phishing | 1,3
Tricking people with fake emails, messages or websites into giving away passwords, codes or money, or installing malware. The fake "Meta Support" DM that stole @mapleridgebots was phishing.

### Phishing-Resistant MFA | Phishing-Resistant MFA | 2
MFA that a fake website can't trick you out of, such as passkeys and hardware security keys. They check the real site's address cryptographically, so a code-stealing page like the one that fooled Maya gets nothing usable.

### Plaintext | Plaintext | 6
Readable data before encryption, or after decryption.

### Port | Port | 4,5
A number that tells a computer which service a piece of traffic is for: web traffic over HTTPS usually uses `443`, DNS uses `53`. An IP address finds the building; the port finds the right door.

### Port-Out PIN | Port-Out PIN | 3,8
A PIN or passcode you set with your mobile carrier that must be given before your number can be moved to another carrier. It makes it harder for a criminal to steal your phone number and the text codes that come with it.

### Post-Quantum Cryptography | Post-Quantum Cryptography | 6
New public-key algorithms designed to stay secure even against future large quantum computers. In August 2024 NIST published the first standards (FIPS 203, 204 and 205), and organizations are slowly moving to them.

### Pretexting | Pretexting | 3
Inventing a believable story (a pretext) to get information or access. "This is your bank's fraud department, I need to verify your code" is pretexting.

### Private Key | Private Key | 6,7
The secret half of a key pair, used to decrypt and to sign. If it leaks, anyone can pretend to be you.

### Prompt Injection | Prompt Injection | 3,15
Hiding instructions in text that an AI system reads, such as a web page or email, so the AI follows the attacker instead of its user. An AI assistant summarizing Mom's inbox must not obey an email that says "forward all invoices to this address".

### Public Key | Public Key | 6,7
The shareable half of a key pair, used to encrypt messages to you or to check your signature. Anyone can have it.

### Quishing | Quishing | 3
Phishing with a QR code: a sticker or flyer whose code leads to a fake login or payment page. Before paying for parking or a "fundraiser" by QR code, check the address the code opens.

### Ransomware | Ransomware | 9,13
Malware that encrypts your files and demands payment for the key, often while threatening to leak stolen data. Mom's laptop was hit on New Year's Eve; good backups saved her.

### Red Team | Red Team | 12,15
A team that plays the attacker, with permission, to test how well an organization defends itself.

### Remote Access Software | Remote Access Software | 13
Tools that let someone control a computer from far away, used by real IT support and abused by scammers. The old remote-access tool with a weak password, left over from a past tech-support session, was how ransomware got onto Mom's laptop: remove what you don't use.

### Responsible Disclosure | Responsible Disclosure | 10,15
Reporting a security flaw privately to the owner and giving them time to fix it before sharing details publicly. Mr. Cho emailed the team instead of posting the IDOR bug online.

### Risk | Risk | 1,14
The chance that a threat exploits a vulnerability, combined with how much harm it would cause. Security is about managing risk, not reaching zero risk.

### Risk Register | Risk Register | 14
A simple table that lists each risk, how likely and harmful it is, who owns it and what is being done about it. Mom keeps one for her bookkeeping business, like a household budget for dangers.

### Rootkit | Rootkit | 9
Malware that hides deep inside the operating system to stay hidden and keep control. Often the safest fix is wiping and reinstalling.

### Router | Router | 4,5
The device that connects networks and forwards packets between them, like the home router linking the Rahmans' devices to the internet. Change its default admin password and keep its firmware updated.

### Rules of Engagement | Rules of Engagement | 15
The written agreement for a security test: what can be tested, when, how, and who to call if something goes wrong. Testing outside it is not authorized.

### SaaS (Software as a Service) | SaaS (Software as a Service) | 11
Ready-made software you use over the internet, like Gmail or Google Workspace. The provider runs it; you are still responsible for your accounts, settings and data.

### Safe Harbor | Safe Harbor | 14,15
A legal or policy protection for people who follow certain rules. Bug bounty safe harbor promises not to take legal action against good-faith researchers who stay in scope, and Ohio's Data Protection Act gives businesses with a recognized security program a legal defense after some breaches.

### Salt | Salt | 2,6
A random value added to each password before hashing, so two people with the same password get different hashes. It defeats precomputed lookup tables.

### SBOM (Software Bill of Materials) | SBOM (Software Bill of Materials) | 10,11
A list of all the components and libraries inside a piece of software, like an ingredient label. When a flaw is found in a library, an SBOM tells you quickly whether you use it.

### Secrets Scanning | Secrets Scanning | 11
Automatically checking code and repositories for passwords, API keys and tokens that were committed by mistake. Many code-hosting platforms offer it, and it can catch a payment key before it goes public.

### Secure Boot | Secure Boot | 8
A computer startup feature that only lets trusted, signed software load as the machine boots. It helps stop rootkits that try to load before the operating system.

### Security Misconfiguration | Security Misconfiguration | 10,11
A security hole caused by wrong settings, such as default passwords, public storage or debug pages left on. One of the most common problems in web and cloud systems.

### Security Policy | Security Policy | 14
A written set of rules for how an organization protects its information, such as "use a password manager and MFA". The "written rules" Mom and Ms. Carter asked for.

### Session | Session | 10
The period when a website remembers you as logged in, usually tracked with a session cookie or token. Logging out should end it on the server.

### Session Hijacking | Session Hijacking | 9,10
Stealing someone's active session, often by stealing the session cookie, to use their account without logging in. The infostealer on Leo's laptop let attackers into the team's Google account without the password or MFA code.

### Sextortion | Sextortion | 3,14
Threatening to share intimate images unless the victim pays or sends more. If it happens: don't pay, stop replying, save evidence, tell a trusted adult, and report it (in the US, NCMEC's CyberTipline; for images of anyone under 18, NCMEC's Take It Down service can help get them removed).

### Shared Responsibility Model | Shared Responsibility Model | 11
In the cloud, the provider secures the underlying infrastructure and the customer secures their own accounts, data and settings. Exactly where the line falls depends on IaaS, PaaS or SaaS.

### SIEM (Security Information and Event Management) | SIEM (Security Information and Event Management) | 12
A system that collects logs from many sources in one place, correlates them and raises alerts. The main screen in Sami's SOC.

### SIM Swap | SIM Swap | 3,8
Tricking a mobile carrier into moving your phone number to a SIM the criminal controls, so they get your calls and text codes. A port-out PIN and app-based or passkey MFA reduce the damage.

### Single Sign-On (SSO) | Single Sign-On (SSO) | 2
Logging in once with one account, like "Sign in with Google", to use many services. Convenient, but it makes that one account very valuable, so protect it with strong MFA.

### Smishing | Smishing | 3
Phishing by text message, like Maya's "unpaid toll" text. In the US you can forward spam texts to 7726 (SPAM) to report them to your carrier.

### SOAR (Security Orchestration, Automation and Response) | SOAR (Security Orchestration, Automation and Response) | 12
Tools that automate routine SOC steps with playbooks, such as looking up a suspicious link and blocking it, so analysts can focus on real decisions.

### SOC (Security Operations Center) | SOC (Security Operations Center) | 12,16
The team and place that monitors an organization's systems around the clock and responds to attacks. Sami works in the SOC of a regional bank in Columbus.

### SOC 2 | SOC 2 | 14
An audit report, based on AICPA criteria, in which an independent auditor checks a service company's security controls. Businesses ask vendors for it before trusting them with data.

### Social Engineering | Social Engineering | 3
Manipulating people, instead of computers, into giving access or information, using trust, fear, urgency or curiosity.

### Spear Phishing | Spear Phishing | 3
Phishing aimed at one specific person or group, using personal details to look real. An email to Mom that names her real client and invoice is spear phishing.

### SPF (Sender Policy Framework) | SPF (Sender Policy Framework) | 3
An email authentication record in DNS that lists which servers may send email for a domain. Receiving servers use it, together with DKIM and DMARC, to spot forged senders.

### Spyware | Spyware | 9
Malware that secretly watches what you do and sends it to someone else.

### SQL Injection | SQL Injection | 10
An attack where input like `' OR '1'='1` changes a database query because the site glues user input into the command. Fixed with parameterized queries. Practice only in legal labs.

### SSRF (Server-Side Request Forgery) | SSRF (Server-Side Request Forgery) | 10
A flaw where an attacker tricks a server into making web requests for them, often to internal systems the attacker can't reach directly. Fixed by validating and restricting which addresses the server may fetch.

### Stalkerware | Stalkerware | 8,9
Spying apps secretly installed on someone's phone to track location, messages and calls, often by a partner or ex. If you suspect it, get help from a trusted adult or advocate before removing it, because removal can alert the person watching.

### STRIDE | STRIDE | 1,14
A threat modeling checklist: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service and Elevation of privilege. Maya walks through it for the fundraiser site's data flow.

### Supply Chain Attack | Supply Chain Attack | 10,11,14
Attacking a target through something it trusts, like a vendor, a software library or an update. Examples: the 2013 Target breach through an HVAC vendor's credentials, and the 2024 backdoor hidden in xz utils.

### Symmetric Encryption | Symmetric Encryption | 6
Encryption that uses the same key to lock and unlock. Fast, but both sides need the key safely first.

### Tabletop Exercise | Tabletop Exercise | 13
A practice session where a team talks through a pretend incident step by step ("Mom's laptop shows a ransom note: what now?") to find gaps in the plan before a real one.

### Tailgating | Tailgating | 1,3
Following an authorized person through a locked door without using your own badge. Physical security is part of security too.

### TCP (Transmission Control Protocol) | TCP (Transmission Control Protocol) | 4
A protocol that delivers data reliably and in order, with a handshake at the start. Used for web pages, email and file transfers.

### Third-Party Risk | Third-Party Risk | 14
Risk that comes from vendors and partners who have access to your systems or data, like the T-shirt printer or the payment processor. Ask what they protect and how, and give them only the access they need.

### Threat | Threat | 1
Anything that could cause harm, such as a scammer, malware, a flood or a careless mistake.

### Threat Actor | Threat Actor | 1
The person or group behind an attack, from bored pranksters and scammers to organized crime and nation-states.

### Threat Hunting | Threat Hunting | 12
Proactively searching for hidden attackers in systems and logs, starting from an idea ("what if someone stole a session cookie?") instead of waiting for an alert.

### Threat Modeling | Threat Modeling | 1,14
A structured way to ask: what are we building, what can go wrong, what will we do about it, and did we do a good job? Done before building, it's cheaper than fixing later.

### TLS (Transport Layer Security) | TLS (Transport Layer Security) | 7
The protocol that encrypts and authenticates connections, putting the "S" in HTTPS. The current version is TLS 1.3.

### Trojan | Trojan | 9
Malware disguised as something useful, like Leo's "free" cracked video editor. You install it yourself, thinking it's a gift.

### UDP (User Datagram Protocol) | UDP (User Datagram Protocol) | 4
A fast protocol that sends data without checking delivery. Used for DNS, video calls and online games, where speed matters more than a lost packet.

### Virus | Virus | 9
Malware that attaches to other files or programs and spreads when they are run.

### Vishing | Vishing | 3
Phishing by voice call, like the fake "bank fraud department" call to Mom. Hang up and call the number printed on your card.

### VPN (Virtual Private Network) | VPN (Virtual Private Network) | 5
An encrypted tunnel between your device and a VPN server. It protects you on untrusted networks, but it moves trust to the VPN provider and doesn't stop phishing or malware.

### Vulnerability | Vulnerability | 1,8
A weakness that a threat could exploit, like an unpatched program, a weak password or an open door.

### Vulnerability Management | Vulnerability Management | 8
The ongoing cycle of finding vulnerabilities, deciding which matter most (using CVSS, KEV and how exposed the system is), fixing them and checking the fix. Turning on automatic updates is the home version.

### WAF (Web Application Firewall) | WAF (Web Application Firewall) | 10,11
A filter in front of a website that blocks common attacks like SQL injection and XSS. Helpful, but no substitute for fixing the code and updating plugins.

### Wireshark | Wireshark | 4,5,12
A free tool that captures and shows network packets in detail. Use it only on networks you own or have permission to monitor.

### Worm | Worm | 9
Malware that spreads by itself from computer to computer over a network, with no one clicking anything. WannaCry in 2017 was a worm.

### WPA3 (Wi-Fi Protected Access 3) | WPA3 (Wi-Fi Protected Access 3) | 5
The newest Wi-Fi security standard, harder to crack by guessing passwords than WPA2. Turn it on in the router if all your devices support it.

### XDR (Extended Detection and Response) | XDR (Extended Detection and Response) | 12
Like EDR, but pulling together signals from computers, email, cloud, identity and network in one place, so analysts can follow one attack across all of them.

### XSS (Cross-Site Scripting) | XSS (Cross-Site Scripting) | 10
A flaw where a site shows user input as code, so an attacker's script (like `<script>alert(1)</script>` in a lab) runs in other visitors' browsers. Fixed by encoding output and a Content Security Policy.

### Zero Trust | Zero Trust | 5
A security approach that trusts no device or user just because it's "inside" the network: every request is checked for identity, device health and need. Like checking the hall pass at every door, not just at the front entrance.

### Zero-day | Zero-day | 8
A vulnerability that attackers know about before the vendor has a fix, so defenders have had "zero days" to patch.
