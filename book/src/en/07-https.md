title: HTTPS, TLS and Certificates
subtitle: What the padlock tells you, and what it doesn't
short: HTTPS and certificates
---
Maya turned her laptop so Sami could see. On the screen was a website with the Maple Ridge Robotics logo at the top, the team photo from regionals under it, and big orange letters: "EARLY-BIRD HOODIE SALE! 50% OFF. Pay by Venmo to reserve yours."

The address bar read `mapleridgebots-shop.example`. The team's real store is `mapleridgebots.example`. (Both addresses are made up. `.example` is a name reserved just for examples, as you saw in [Chapter 3](03-phishing.html).)

"The parent who texted Ms. Carter has bought shirts from us every year," Maya said. "She said there was a lock icon, so she trusted it. You told me HTTPS means safe!"

Before Sami could answer, Maya typed the real address. Instead of the store, the whole screen turned red: **Your connection is not private**. Under it, small gray text: `NET::ERR_CERT_DATE_INVALID`.

Nobody said anything for a few seconds.

Then Jess, sitting on the arm of the couch, said slowly: "So the thief's store has a padlock, and our real store has a giant red warning?"

"That's exactly what today is about," Sami said. "But first, the urgent stuff."

## First, handle the damage

Sami split the jobs, then sat down to teach.

- **The parent who paid:** open the Venmo app right away, find the payment and report it through the app's help and reporting options, with the date, amount and the account it went to. If she paid by card, she should call the number printed on the back of the card. Speed matters, because money sent to a stranger is often hard to get back. If anyone then calls or messages offering a refund "if you read me the code," that's a second scam ([Chapter 3](03-phishing.html)). Chapter 3 also lists where to report fraud.
- **Maya, warn everyone:** a pinned post on @mapleridgebots and an email to the parent list: "Our only store is mapleridgebots.example. Never pay through any other website or any Venmo account not listed there."
- **Report the fake:** report the site with Google Safe Browsing's phishing report form (browsers use that list to show warnings), report the fake Venmo account inside Venmo, and tell the company hosting the site through its abuse contact. A domain lookup (WHOIS or RDAP) shows which registrar and host to contact.

## What the padlock actually says

"Remember how I called email a postcard?" Sami said. "A plain website, one starting with `http://`, is a postcard too. Whatever you type, your name, address, password, travels in the open. On the coffee shop Wi-Fi from [Chapter 5](05-network.html), someone on the same network could read it."

"And `https://`?"

"The S stands for *Secure*. **HTTPS** is the same HTTP, but running through a locked tunnel. The tunnel is called **TLS** (Transport Layer Security). All the tools from last chapter work together here: Diffie-Hellman, AES, digital signatures."

<div class="box math" markdown="1">
<span class="t">Key idea: HTTPS guarantees three things</span>

1. **Confidentiality:** what passes between your browser and the server can't be read on the way.
2. **Integrity:** nobody on the way can change a single character without being detected.
3. **Server identity:** the server you're talking to has proven that it controls the **domain name** in the address bar.
</div>

Jess read number three again. "The domain name... so the thief's site proved it controls `mapleridgebots-shop.example`. Which it does!"

"Exactly. The padlock says, 'You really are talking to `mapleridgebots-shop.example`, and nobody is eavesdropping.' It doesn't say the name belongs to your team, or that the owner is honest. The thief bought a domain in their own name and got a free certificate for it, all through legitimate steps. So the parent's payment details traveled to the thief very securely, fully encrypted."

| The padlock says | The padlock does NOT say |
|---|---|
| Data is encrypted on the way | The site's owner is honest |
| Nobody changed anything on the way | The domain belongs to the store you think it does |
| The server proved control of this domain | The site has no scams or malware |
| | The deal is real |

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Never trust a site just because of the padlock. Most phishing sites use HTTPS now. Because so many people misread the lock as "trustworthy," Google replaced the padlock in Chrome's address bar with a neutral, settings-style icon starting with Chrome 117 in 2023. Sites without HTTPS still get a "Not secure" label, and Google announced that starting with Chrome 154 (October 2026), Chrome would by default warn you before your first visit to a public site that doesn't use HTTPS.

The real test is **reading the address letter by letter** ([Chapter 3](03-phishing.html)), and when in doubt, checking through the store's known page or a known phone number.
</div>

"So what's the point of the lock?" Maya asked, a little annoyed.

"Not having it is far worse. On a site without HTTPS, every order form, every address, and your WordPress admin password would go by postcard. Someone on public Wi-Fi could grab your admin login. The lock isn't a certificate of honesty, but it's the bare minimum of good manners. And tonight we'll get yours working again."

## How the tunnel is built: the TLS handshake

When you open a site with `https://`, before the page even arrives, your browser and the server do a quick introduction. It's called the **TLS handshake**. In the modern version, TLS 1.3, it goes roughly like this:

<figure>
<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="20" y="10" width="140" height="36" rx="8" fill="#e8eef7" stroke="#1d4e89"/><text x="90" y="33" text-anchor="middle" fill="#1d4e89" font-weight="700">Parent's browser</text>
<rect x="440" y="10" width="140" height="36" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="510" y="33" text-anchor="middle" fill="#c0561f" font-weight="700">Store's server</text>
<g stroke="#5b6b67" stroke-dasharray="4 4"><line x1="90" y1="46" x2="90" y2="390"/><line x1="510" y1="46" x2="510" y2="390"/></g>
<g stroke="#1f2d2b" stroke-width="1.6" fill="none"><line x1="92" y1="85" x2="504" y2="85"/><path d="M498 80 L506 85 L498 90"/><line x1="508" y1="150" x2="96" y2="150"/><path d="M102 145 L94 150 L102 155"/><line x1="92" y1="285" x2="504" y2="285"/><path d="M498 280 L506 285 L498 290"/><line x1="508" y1="345" x2="96" y2="345"/><path d="M102 340 L94 345 L102 350"/></g>
<text x="300" y="72" text-anchor="middle" fill="#1f2d2b">1. ClientHello: "Hi! I speak TLS 1.3, I know these locks,</text>
<text x="300" y="104" text-anchor="middle" fill="#1f2d2b">and here's my paint mix (key share)"</text>
<text x="300" y="137" text-anchor="middle" fill="#1f2d2b">2. ServerHello + the server's paint mix</text>
<text x="300" y="170" text-anchor="middle" fill="#1f2d2b">+ certificate + signature made with its private key</text>
<rect x="115" y="190" width="370" height="56" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="300" y="213" text-anchor="middle" fill="#7b5cc4" font-weight="700">3. Each side computes the same session key</text>
<text x="300" y="234" text-anchor="middle" fill="#5b6b67" font-size="12">(Diffie-Hellman; the key never crosses the wire)</text>
<text x="300" y="272" text-anchor="middle" fill="#1f2d2b">4. Browser checks certificate and signature, then:</text>
<text x="300" y="304" text-anchor="middle" fill="#2e8b57" font-weight="700">GET /shop (locked with AES)</text>
<text x="300" y="365" text-anchor="middle" fill="#2e8b57" font-weight="700">The shop page (locked)</text>
<text x="300" y="388" text-anchor="middle" fill="#5b6b67" font-size="12">From here on, everything is locked with the session key</text>
</svg>
<figcaption>The TLS 1.3 handshake, simplified. In one round trip: a key is made, identity is checked, and encrypted conversation begins.</figcaption>
</figure>

Match the steps with last chapter:

1. **ClientHello:** the browser lists which TLS versions and encryption methods it supports and sends its Diffie-Hellman share, the "yellow + secret red" from the paint analogy.

2. **ServerHello:** the server picks a method and sends its own Diffie-Hellman share. Along with it come its **certificate** (more on that in a moment) and a **digital signature** over the handshake conversation, made with its private key. That signature proves the certificate isn't a stolen copy: the matching private key really is on this server.

3. **Session key:** each side mixes in its own secret and arrives at the same key. This key never travels over the wire.

4. **The real conversation:** the actual HTTP requests and replies, all locked with fast symmetric encryption like AES under that session key.

The whole thing takes milliseconds. Every new connection gets a fresh session key, so even if someone records today's encrypted traffic and steals the server's private key years later, they still can't unlock the recording. This property is called **forward secrecy**.

There's a newer twist in step 1 and 2. Since Chrome 131 in late 2024, Chrome's key share mixes the classic elliptic-curve method (X25519) with **ML-KEM**, the post-quantum standard FIPS 203 from [Chapter 6](06-crypto.html). Many large sites support it too. If a future quantum computer breaks one half, the other half still guards the key.

<div class="box math" markdown="1">
<span class="t">Key idea: SSL and TLS, a short name history</span>

TLS's predecessor was **SSL** (Secure Sockets Layer). All SSL versions, plus TLS 1.0 and 1.1, are now retired as weak (TLS 1.0 and 1.1 were formally deprecated in 2021, RFC 8996). Today we use **TLS 1.2** and **TLS 1.3** (2018, RFC 8446). People still say "SSL certificate" out of habit. When your hosting panel says "SSL," it means TLS.
</div>

## Certificates: a website's ID card

Ayaan wandered in with a snack. "The server sends its public key. But the thief could send their own public key and say 'I'm mapleridgebots.example.' How does the browser know?"

Sami grinned. "That's the most important question in the whole system. The answer: a trusted third party signs a statement saying, 'This public key belongs to this domain.' That signed statement is a **digital certificate**."

> Sami's analogy: your school ID has your photo and name, and Maple Ridge High issued it. At an away game, the security guard doesn't know you, but trusts the school, so trusts your card. A website certificate has a public key instead of a photo, a domain instead of a name, and instead of the school, a **Certificate Authority (CA)**.

What's inside a certificate:

| Field | Meaning | School ID comparison |
|---|---|---|
| Subject / SAN | Which domain(s) (`mapleridgebots.example`, `www.mapleridgebots.example`) | Your name |
| Public key | The site's public key | Your photo |
| Issuer | Which CA issued it | The school |
| Valid from / to | Start and end dates | Expiration date |
| Signature | Made with the CA's private key | The school's seal and hologram |

### How much does the CA check?

Certificates come in roughly three levels:

- **DV (Domain Validation):** the CA only checks that the applicant controls the domain, for example by asking them to place a specific file on the site or a record in the domain's DNS. It doesn't check who the person or organization is. Most sites use DV certificates, and so do thieves.
- **OV (Organization Validation):** some paperwork is checked to confirm the organization exists.
- **EV (Extended Validation):** stricter checks. Browsers used to show the company name in green in the address bar for these; they no longer highlight it.

So the thief's certificate is genuine and valid. It proves they control `mapleridgebots-shop.example`. Nothing more.

## The chain of trust

"How does the browser know which CAs to trust?" Jess asked.

Your phone, laptop or browser comes with a built-in list of a limited number of highly trusted CAs' **root certificates**. This list is called the **trust store**. Browser and operating-system makers admit a CA only after strict rules and regular audits, and they remove CAs that break the rules.

A root CA usually doesn't sign website certificates directly. Its private key is so valuable that it's mostly kept offline in a secure facility. The root signs an **intermediate CA** certificate, and the intermediate signs website certificates. This forms the **chain of trust**.

<figure>
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="20" y="20" width="200" height="260" rx="10" fill="#f3effa" stroke="#7b5cc4" stroke-dasharray="5 4"/>
<text x="120" y="42" text-anchor="middle" fill="#7b5cc4" font-weight="700">Browser's trust store</text>
<text x="120" y="60" text-anchor="middle" fill="#5b6b67" font-size="12">already installed</text>
<rect x="45" y="80" width="150" height="56" rx="8" fill="#fff" stroke="#7b5cc4"/><text x="120" y="104" text-anchor="middle" fill="#1f2d2b" font-weight="700">Root CA</text><text x="120" y="124" text-anchor="middle" fill="#5b6b67" font-size="12">signs itself</text>
<rect x="45" y="160" width="150" height="40" rx="8" fill="#fff" stroke="#c9bfe6"/><text x="120" y="185" text-anchor="middle" fill="#5b6b67" font-size="12">another root CA</text>
<rect x="45" y="215" width="150" height="40" rx="8" fill="#fff" stroke="#c9bfe6"/><text x="120" y="240" text-anchor="middle" fill="#5b6b67" font-size="12">another root CA</text>
<rect x="320" y="80" width="200" height="56" rx="8" fill="#e8eef7" stroke="#1d4e89"/><text x="420" y="104" text-anchor="middle" fill="#1f2d2b" font-weight="700">Intermediate CA</text><text x="420" y="124" text-anchor="middle" fill="#5b6b67" font-size="12">signed by the root</text>
<rect x="320" y="200" width="200" height="56" rx="8" fill="#fff6e8" stroke="#c0561f"/><text x="420" y="224" text-anchor="middle" fill="#1f2d2b" font-weight="700">mapleridgebots.example</text><text x="420" y="244" text-anchor="middle" fill="#5b6b67" font-size="12">signed by the intermediate</text>
<g stroke="#1f2d2b" stroke-width="1.6" fill="none"><line x1="195" y1="108" x2="314" y2="108"/><path d="M308 103 L316 108 L308 113"/><line x1="420" y1="136" x2="420" y2="194"/><path d="M415 188 L420 196 L425 188"/></g>
<text x="255" y="98" text-anchor="middle" fill="#2e8b57" font-size="12">signs</text>
<text x="432" y="170" fill="#2e8b57" font-size="12">signs</text>
<text x="300" y="292" text-anchor="middle" fill="#5b6b67" font-size="12">The browser checks each signature upward and must reach a root in its list</text>
</svg>
<figcaption>The chain of trust. The site sends its own certificate plus the intermediate; the root is already in the browser.</figcaption>
</figure>

The browser checks: Is the intermediate's signature on the site certificate genuine? Is the root's signature on the intermediate genuine? Is that root in my list? Is everything within its dates? Does the domain in the certificate match the address bar? If everything matches, the connection proceeds. If even one check fails, you get a red warning.

<div class="box lab" markdown="1">
<span class="t">Hands-on: look at a certificate yourself</span>

Open any well-known HTTPS site (for example letsencrypt.org).

- **Chrome:** click the icon left of the address → "Connection is secure" → "Certificate is valid".
- **Firefox:** click the icon left of the address → "Connection secure" → "More information" → "View Certificate".
- **Safari (Mac):** click the padlock → "Show Certificate".

Find: (1) which domain it's for, (2) who issued it, (3) when it expires, and how many days it was valid in total, (4) how many links are in the chain. Then do the same on another site and compare.
</div>

## When you see the red warning

Someday a site will fill your screen with **"Your connection is not private"**. Below it is a code, such as:

| Code (Chrome) | Meaning | Common cause |
|---|---|---|
| `NET::ERR_CERT_DATE_INVALID` | Expired, or not valid yet | The site forgot to renew, or your computer's clock is wrong |
| `NET::ERR_CERT_COMMON_NAME_INVALID` | The certificate is for a different name | Server misconfigured, or someone is in the middle |
| `NET::ERR_CERT_AUTHORITY_INVALID` | Signed by someone the browser doesn't trust | A self-signed certificate, or an attack in the middle |

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Don't make a habit of clicking "Advanced → Proceed anyway," especially on public Wi-Fi or anywhere you'll type a password or payment details. The man-in-the-middle attack from [Chapter 5](05-network.html) can produce exactly this warning. If you see it on a bank or payment site, stop, try another network (like mobile data), and check the address again.

And if anyone says "just install this certificate and the site will work," be very careful. Adding an unknown root to your trust store hands a stranger the power to open all your HTTPS connections. (A school or company sometimes installs its own root on devices *it* manages, to filter traffic on its network. That's why you shouldn't use a school-managed laptop for private things.)
</div>

## Why the real site's certificate expired

"Okay," Maya said. "So why is OUR site red?"

Sami clicked the warning and opened the certificate details. It had expired the night before.

"Years ago certificates cost money and were a pain to install, so lots of small sites skipped HTTPS. Now a nonprofit CA called **Let's Encrypt** gives out free DV certificates, fully automated. Using a protocol called **ACME**, a small program on the server applies for a certificate, proves control of the domain, installs it, and renews it before it expires. Many hosting companies, including yours, run this for you."

"Then why didn't it renew?"

Sami checked the hosting panel. Last month Maya had changed the domain's DNS records to set up the team's new email, and after that the host's renewal check could no longer prove the team controlled the domain. The host had sent three warning emails. All three went to an old team address nobody had checked in a year.

"And the thief used this same free system to get their certificate," Jess said.

"They did, the way a con artist can rent a shiny storefront. But free, automatic HTTPS also means millions of honest sites now send customer data in sealed envelopes instead of postcards. Scammers had certificates back when they cost money too. The answer isn't to make certificates hard to get. It's to teach people that the padlock doesn't mean honest."

<div class="box math" markdown="1">
<span class="t">Key idea: certificate lifetimes are getting shorter</span>

In April 2025 the CA/Browser Forum, where certificate authorities and browser makers set the rules, approved a schedule that shrinks the maximum life of a public TLS certificate ([the ballot](https://cabforum.org/2025/04/11/ballot-sc081v3-introduce-schedule-of-reducing-validity-and-data-reuse-periods/)):

| Issued | Maximum validity |
|---|---|
| Before March 15, 2026 | 398 days |
| From March 15, 2026 | 200 days |
| From March 15, 2027 | 100 days |
| From March 15, 2029 | 47 days |

Let's Encrypt is already shorter: 90 days by default, an optional 6-day certificate, a planned switch to a 64-day default on February 10, 2027, and a 45-day maximum by February 2028 ([Let's Encrypt](https://letsencrypt.org/docs/cert-lifetimes/)).

The lesson: **renewing by hand is over.** Keep automatic renewal on, make sure expiry warnings go to an inbox someone reads, and set up a second alert of your own.
</div>

Why make them shorter? If a server's private key is stolen, the CA can **revoke** the certificate, and browsers learn about revocations from published lists. Let's Encrypt now publishes only these Certificate Revocation Lists; it turned off its older OCSP checking service in August 2025. Revocation checking has always been patchy, though, so short lifetimes act as the safety net: a stolen or mistaken certificate soon expires on its own.

### Certificate Transparency: a public logbook

Sami showed one more trick. Every certificate a public CA issues must be written into public, append-only logs called **Certificate Transparency (CT)** logs. Major browsers such as Chrome and Safari refuse certificates that aren't logged. Anyone can search the logs, for example on a public search site like crt.sh.

Sami searched for "mapleridgebots" and there it was: a certificate for `mapleridgebots-shop.example`, issued three days earlier (a story event). "Big organizations watch these logs for new certificates that look like their name," Sami said. "You can spot a fake site the day it gets its certificate, sometimes before it goes live. Some free services will email you when a matching certificate appears."

## HSTS: closing the first-step gap

Even with HTTPS working, there's a gap. If a parent types just `mapleridgebots.example`, the browser may first try plain `http://`, and the server answers "go to https." In that first unlocked moment, an attacker on public Wi-Fi can sit in the middle and keep the parent on http, while the attacker talks to the real site over https. This trick is called **SSL stripping**. The parent might never notice the "Not secure" label.

The fix is **HSTS** (HTTP Strict Transport Security). When the server first answers over HTTPS, it sends an instruction:

```text
Strict-Transport-Security: max-age=31536000; includeSubDomains
```

It means: "For the next 31,536,000 seconds (one year), never come here over http, always https." The browser remembers. After that, even if someone types http, the browser switches to https by itself, and if there's a certificate problem it won't even show a "Proceed anyway" button.

You can close the very-first-visit gap too: browsers share an **HSTS preload list**. Sites on it are known to be https-only before the first visit.

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Once HSTS is on, browsers remember it until `max-age` runs out. Don't set a long value until you're sure HTTPS works everywhere, including every subdomain. Start with `max-age=300` (five minutes), and raise it step by step if all is well. Joining the preload list is an even bigger decision, because getting removed is slow.
</div>

## Mixed content: a half-locked door

After the certificate was fixed, one page still showed a warning and the sponsor logos were missing. The page loaded over `https://`, but an old sponsor widget and its images were still linked with `http://` addresses. This is called **mixed content**.

> Sami's analogy: you put a great lock on the front door and leave the back window open. The page came through the locked tunnel, but a script came down the open street. If someone swaps that script on the way, they control the whole page.

That's why modern browsers block `http://` scripts on HTTPS pages outright, and try to load images, audio and video over https instead, blocking them if that fails. The fix: change every link inside the site to `https://`.

## Fixing the fundraiser site, step by step

That evening Maya and Sami sat down with the team's WordPress site. The hosting control panel had a section called "SSL/TLS" with a button to turn on Let's Encrypt or "AutoSSL." Most hosts have something similar. On your own server, the EFF's **Certbot** tool does the same job.

<div class="box lab" markdown="1">
<span class="t">Hands-on: HTTPS on your own WordPress site</span>

Only on a site you own or have admin permission for.

1. **Back up first:** the whole site and the database ([Chapter 11](11-cloud.html) has more).
2. **Certificate:** turn on Let's Encrypt or automatic SSL in the hosting panel. Open `https://your-domain` and check the certificate, both with and without `www`.
3. **WordPress settings:** in Settings → General, set "WordPress Address (URL)" and "Site Address (URL)" to start with `https://`. (You may need to log in again.)
4. **Redirect:** send every `http://` request permanently (a 301 redirect) to `https://`. Many hosts have a "Force HTTPS" switch.
5. **Fix mixed content:** update old `http://` image and script links in posts, widgets and the theme. Search-and-replace tools for the database exist, but confirm your backup first.
6. **HSTS:** after a few days of everything working, start with a small `max-age`.
7. **Renewal:** confirm automatic renewal is on, make sure the host's contact email is one someone reads, and put the expiry date in a shared calendar so a failed renewal doesn't surprise you.
</div>

By nine o'clock the red warning was gone. Maya opened the site on her phone a few times, just to be sure. "So what do I tell the parents? 'Don't trust the lock, but don't shop without it'?"

"Exactly right," Sami said. "**No lock: be careful. Lock: still not proof.** The real question is: is this exactly our address? Put the correct address in the Instagram bio, on the shirt tags, on the order emails. And keep saying it: the team never sells through any other site."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Maya is at a coffee shop on free Wi-Fi and logs in to the team's WordPress admin page over `https://`. What can the Wi-Fi owner see, and what can't they?

<details markdown="1"><summary>Show answer</summary>

**Can see:** which server IP address Maya's device connects to, and usually which domain (from the DNS lookup and the start of the TLS handshake, unless those are also encrypted with DNS over HTTPS and Encrypted Client Hello). When, for how long, and roughly how much data.

**Can't see:** which page she opened (the full URL), her password, order details, anything inside the pages. All of that is inside the TLS tunnel.

But if the owner tries to sit in the middle with a fake certificate that triggers the red warning, and Maya clicks "Proceed anyway," all bets are off.
</details>
</div>

<quiz>
Q: A site shows a padlock or HTTPS. What can you say for sure?
- The site's owner is honest and there's no risk of fraud
- The site is approved by the government
+ Data between the browser and the server is encrypted on the way, and the server proved control of that domain
- The site has no malware
Why: HTTPS only protects the path and confirms the domain. A phishing site can have a perfectly valid certificate.

Q: In the TLS handshake, why does the server sign with its private key?
- To make the page load faster
+ To prove it really holds the private key that matches the certificate's public key
- To hash the customer's password
- To extend the certificate's life
Why: Anyone can copy a certificate, but without the matching private key nobody can make a valid signature over the handshake. The signature proves ownership.

Q: On what basis does a browser trust a website's certificate?
- The site's own claim
- The site's logo and photos
- The more expensive the certificate, the more trust
+ The chain of signatures leads to a root CA in the browser's trust store
Why: The intermediate signs the site's certificate, the root signs the intermediate, and the root must already be in the browser's list for the chain to be complete.

Q: What does turning on HSTS do?
+ The browser remembers to always go straight to https for this site, closing the first http step and blocking SSL stripping
- Certificates never need renewing again
- It marks the site as different from phishing sites
- It makes passwords stronger
Why: After the HSTS instruction, the browser upgrades http requests to https by itself for the set time, and won't offer a way to click past certificate errors.

Q: Why do shrinking certificate lifetimes make automatic renewal essential?
- Short certificates use weaker encryption
- Browsers stop showing the padlock for short certificates
+ Certificates expire more often, so a missed manual renewal quickly turns into a red warning for every visitor
- Automatic renewal makes the site immune to phishing
Why: With maximum lifetimes dropping toward 47 days, renewals happen many times a year. Only automation plus monitoring keeps an expired certificate from breaking the site, as happened to the team.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **HTTPS = HTTP + TLS.** It gives confidentiality and integrity on the way, plus proof of the **domain**.
- **A padlock is not honesty.** Phishing sites get free, valid certificates too. Read the address letter by letter. But never type anything into a site without HTTPS.
- **TLS handshake:** Diffie-Hellman makes the session key (now often mixed with post-quantum ML-KEM), the certificate and a private-key signature prove identity, then fast AES-style encryption. Fresh keys per connection give **forward secrecy**.
- **Certificate** = domain + public key + CA's signature. DV only checks control of the domain.
- **Chain of trust:** site → intermediate → a root CA in the browser's trust store.
- Don't click "Proceed anyway" on red warnings. Don't install unknown root certificates.
- **Let's Encrypt** is free and automatic. Lifetimes are shrinking (200 days now, 47 by 2029), so automatic renewal and expiry alerts are a must. **CT logs** let you spot look-alike certificates.
- **HSTS** closes the http gap; fix **mixed content** by making every link https.
</div>

<p class="cliff">With the site fixed, Maya borrowed Mom's work laptop to email the parents, since hers was charging. It took almost five minutes just to start. In the corner, a yellow icon: "Updates are available," and the dates showed nobody had touched them in months. It was still running an old version of Windows. "Mom, which account do you log in with?" Mom looked puzzled. "Account? There's only one. I use it, Dad checks his schedule on it, Ayaan plays his games on it. Everybody knows the password." Under the account name, Maya read one word: Administrator.</p>
