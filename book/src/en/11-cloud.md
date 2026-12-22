title: Cloud, APIs and Backups
subtitle: You can rent someone else's computer, but not someone else's responsibility
short: Cloud and backups
---
Season launch night. The team posted the new T-shirt design at 7 p.m., and from 7 to 9 mapleridgebots.example barely loaded. Parents texted Maya screenshots of a checkout that never finished. The hosting company explained the next morning: the team's cheap shared plan ran on one server with hundreds of other websites, and that server ran out of breath.

On Saturday the team met at the Rahmans' kitchen table: Maya, Jess, Leo, Ms. Carter on a video call, and Mr. Cho, the parent who reported the order-number bug in [Chapter 10](10-web.html) and had offered to help move the site. Sami brought donuts.

Mom looked up from her own laptop. "So the plan is to put everything in 'the cloud.' Which, as far as I can tell, means somebody else's problem."

Sami smiled. "That's the most dangerous idea in this whole chapter, Aunty. Let's start with what the cloud actually is. Then we move the site. And today we'll also build something that might save your business one day: a real backup."

## The cloud is someone else's computer, rented

**Cloud computing** means renting computers, storage and networks in another company's huge data centers over the internet, instead of buying and running your own. You pay for what you use.

> Sami said, "The team doesn't build its own stadium for one big game. You rent the stadium, and only on game day. If the game sells out, you rent the bigger one. The cloud is the stadium, for computers."

Mom nodded slowly. "So it's like the electric bill. You don't own a power plant, you pay by the meter."

| Feature | What it means | For the team |
|---|---|---|
| **On-demand** | A new server in minutes, no phone calls | No waiting for the hosting company |
| **Scalability** | Add power during a rush, remove it after | More on launch night, less in July |
| **Pay as you go** | Billed by use, like a meter | A bigger bill in a sale month, a small one otherwise |
| **Many data centers** | If one place has trouble, another takes over | A power cut in one building doesn't stop the site |

The family already lives in the cloud: Gmail, Google Docs, Instagram and the payment processor all run on someone else's computers. Only the website is new.

## How much do you rent? IaaS, PaaS, SaaS

There are three big styles of cloud service, depending on how much you manage yourself and how much the provider manages. Sami used pizza.

| Style | Full name | Pizza version | Example |
|---|---|---|---|
| **IaaS** | Infrastructure as a Service | Rent a kitchen and an oven, buy and cook everything yourself | Rent a virtual server, install Linux and WordPress yourself |
| **PaaS** | Platform as a Service | The pizza arrives baked, you just set the table | Managed WordPress hosting, app platforms |
| **SaaS** | Software as a Service | Eat at the restaurant, you only order | Gmail, Google Docs, online bookkeeping software |

The further toward SaaS, the less work and the less control. The further toward IaaS, the more control, but updates, firewalls and backups all land on you.

Mr. Cho could easily build a virtual server (IaaS), but he shook his head. "Maya graduates in two years, and I won't be here every week. Who updates Linux at midnight?" They chose managed WordPress hosting (PaaS style): the provider updates the server and operating system and adds capacity during a rush, while WordPress plugins and themes ([Chapter 10](10-web.html)) stay the team's job. They also added a cloud **storage service** for product photos and the PDF receipts that buyers and donors get. Remember that storage.

Whose name goes on the account? "Not Maya's," said Sami. "It belongs to the team, with an adult responsible." Ms. Carter became the owner, with the booster club's card and a team email the school controls. Maya got her own, smaller account.

## Shared responsibility: whose lock is whose

"Good," said Mom. "Then security is the cloud company's job now."

"That's exactly where people go wrong," said Sami.

In the cloud, security is split. This is called the **shared responsibility model**. Roughly: security **of** the cloud is the provider's job (buildings, guards, power, hardware, their own software). Security of what you put **in** the cloud is your job.

> "The stadium owner hires security guards, keeps the fire exits working and fixes the roof. But if you leave the team's locker room unlocked and hand the key to a stranger, the stadium owner won't take the blame."

<figure>
<svg viewBox="0 0 600 305" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<text x="260" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">IaaS</text>
<text x="386" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">PaaS</text>
<text x="512" y="22" text-anchor="middle" fill="#1f2d2b" font-weight="700">SaaS</text>
<g text-anchor="end" fill="#1f2d2b">
<text x="190" y="53">Data and who can see it</text>
<text x="190" y="89">Accounts and passwords</text>
<text x="190" y="125">App settings</text>
<text x="190" y="161">Application</text>
<text x="190" y="197">Operating system</text>
<text x="190" y="233">Servers and network</text>
<text x="190" y="269">Data center building</text>
</g>
<g stroke="#ffffff" stroke-width="2">
<rect x="200" y="34" width="120" height="30" fill="#c0561f"/><rect x="326" y="34" width="120" height="30" fill="#c0561f"/><rect x="452" y="34" width="120" height="30" fill="#c0561f"/>
<rect x="200" y="70" width="120" height="30" fill="#c0561f"/><rect x="326" y="70" width="120" height="30" fill="#c0561f"/><rect x="452" y="70" width="120" height="30" fill="#c0561f"/>
<rect x="200" y="106" width="120" height="30" fill="#c0561f"/><rect x="326" y="106" width="120" height="30" fill="#c0561f"/><rect x="452" y="106" width="120" height="30" fill="#c0561f"/>
<rect x="200" y="142" width="120" height="30" fill="#c0561f"/><rect x="326" y="142" width="120" height="30" fill="#c0561f"/><rect x="452" y="142" width="120" height="30" fill="#1d4e89"/>
<rect x="200" y="178" width="120" height="30" fill="#c0561f"/><rect x="326" y="178" width="120" height="30" fill="#1d4e89"/><rect x="452" y="178" width="120" height="30" fill="#1d4e89"/>
<rect x="200" y="214" width="120" height="30" fill="#1d4e89"/><rect x="326" y="214" width="120" height="30" fill="#1d4e89"/><rect x="452" y="214" width="120" height="30" fill="#1d4e89"/>
<rect x="200" y="250" width="120" height="30" fill="#1d4e89"/><rect x="326" y="250" width="120" height="30" fill="#1d4e89"/><rect x="452" y="250" width="120" height="30" fill="#1d4e89"/>
</g>
<rect x="200" y="289" width="12" height="12" fill="#c0561f"/><text x="218" y="300" font-size="12" fill="#1f2d2b">Your job</text>
<rect x="340" y="289" width="12" height="12" fill="#1d4e89"/><text x="358" y="300" font-size="12" fill="#1f2d2b">The cloud provider's job</text>
</svg>
<figcaption>Shared responsibility (simplified). Whatever the style, the top three rows (your data, who can see it, your accounts and your settings) are always yours.</figcaption>
</figure>

Look at the top three rows: orange in every column. Gmail or a rented server, **who can see your data, what each account may do, and whether your settings are right is always your job.** Most cloud leaks come not from broken provider hardware but from a customer's wrong setting, weak password or leaked key.

## IAM: who gets in, and what they can do

The first login of a cloud account can do everything: start and delete servers, wipe data, change the billing card, close the account. Many providers call it the **root account**.

Maya was already typing. "I'll just send Mr. Cho the main login so he can get started."

Sami put a hand over the keyboard. "Remember the shared admin account on your mom's laptop in [Chapter 8](08-device.html)? This is the same problem, just bigger."

The system that decides who can get into a cloud account and what each person can do is called **IAM** *(Identity and Access Management)*. The rules are the old principle of least privilege:

<div class="box math" markdown="1">
<span class="t">Key idea: five rules for a cloud account</span>

1. **Lock up the root account.** A long passphrase, the strongest MFA available (a passkey or security key), and never used for daily work. Only Ms. Carter uses it.

2. **Everyone gets their own login.** Nobody uses anyone else's password, so the logs can show who did what.

3. **Power to match the job.** Mr. Cho is moving the website, so he gets the website and storage, not billing or anything else.

4. **Access expires.** When Mr. Cho is done, his account is switched off. When a student graduates or leaves the team, the same day.

5. **MFA for everyone.** Nobody signs in to the cloud console without it.
</div>

Providers push the same way: AWS has enforced MFA for root users of all account types since 2025, and Google Cloud is phasing in required 2-Step Verification for people signing in to its console. Don't wait to be forced.

| Who | What they can do | For how long |
|---|---|---|
| Ms. Carter | Root (locked away), plus a separate everyday account | Permanent |
| Maya | Website admin, security settings, read the logs | While she runs the site |
| Mr. Cho | Set up the website and storage only | Until the move is finished |
| Jess | View and pack orders ("Shop manager" inside WooCommerce), no cloud console | While she's on the team |

Mr. Cho laughed. "Fine by me. The fewer keys I hold, the less I can be blamed for." Least privilege protects the helper too.

## The open box: public storage buckets

In three evenings the site was moved, and fast. Maya set up one part herself: the receipts. Following a ten-minute video, she created a storage container, which most providers call a **bucket**. Every order and donation now dropped a PDF receipt there, with a name, email, home address and amount. The links didn't open at first, and the video said, "Just switch off 'Block public access' and make the bucket public." So she did.

That night Sami, out of habit, opened a private browser window, logged in to nothing, and typed the bucket's address. A list filled the screen: 1,286 PDF file names (the story's number), each opening with a click.

She called Maya. "Donors opening their own receipt is fine. Right now anyone on the internet can open **everyone's**, and see the whole list."

This is a **misconfiguration**, a wrong setting, and one of the cloud's most familiar dangers. Organizations around the world have leaked customer data this way: nobody broke in, the door was open, and attackers run programs that hunt for open buckets around the clock. That's why some providers now block public access on new buckets by default (Amazon S3 has since April 2023). Maya had switched that protection off because a tutorial told her to.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

Sami checked **the team's own** bucket, with the team's permission. If you ever stumble on someone else's open bucket or files, opening, downloading or sharing them is unethical and can be illegal, even if the door was open (the US Computer Fraud and Abuse Act and state laws are covered in [Chapter 14](14-risk-law.html)). If you find someone's data exposed, download nothing and tell the owner responsibly, as Mr. Cho did in [Chapter 10](10-web.html).
</div>

### What Sami and Maya did that night

1. **Close the door.** Maya made the bucket private and turned "Block public access" back on for the whole account, so nobody could reopen it by mistake.

2. **The right way in.** Mr. Cho changed the site: when a logged-in buyer opens their order page, the website first checks that the order is theirs ([Chapter 10](10-web.html)), then creates a link that opens only that file and expires in minutes. This is a **signed URL**.

3. **Did anyone look?** Sami had asked for logging on day one, so the bucket's **access logs** could answer. In the two days it was public they showed only buyers opening their own receipts and Sami's test, no one listing or downloading the lot (in our story). Without logs the team would have had to assume everything leaked and think about warning every family (breach notification is in [Chapter 14](14-risk-law.html)).

4. **Don't keep what you don't need.** The booster club's treasurer keeps the official donation records for taxes. The bucket got a rule: files move to an archive after the season and are deleted later. Data you no longer hold can't leak.

<figure>
<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a11s" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6b67"/></marker></defs>
<rect x="20" y="12" width="160" height="36" rx="8" fill="#e8eef7" stroke="#1d4e89"/>
<text x="100" y="35" text-anchor="middle" fill="#1d4e89" font-weight="700">Parent's browser</text>
<rect x="220" y="12" width="160" height="36" rx="8" fill="#fff6e8" stroke="#c0561f"/>
<text x="300" y="35" text-anchor="middle" fill="#c0561f" font-weight="700">Team website</text>
<rect x="420" y="12" width="160" height="36" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="500" y="35" text-anchor="middle" fill="#7b5cc4" font-weight="700">Private bucket</text>
<line x1="100" y1="48" x2="100" y2="225" stroke="#5b6b67" stroke-dasharray="4 4"/>
<line x1="300" y1="48" x2="300" y2="225" stroke="#5b6b67" stroke-dasharray="4 4"/>
<line x1="500" y1="48" x2="500" y2="225" stroke="#5b6b67" stroke-dasharray="4 4"/>
<text x="200" y="74" text-anchor="middle" fill="#1f2d2b">1. Show my receipt</text>
<line x1="102" y1="82" x2="296" y2="82" stroke="#5b6b67" stroke-width="2" marker-end="url(#a11s)"/>
<rect x="195" y="96" width="210" height="28" rx="6" fill="#ffffff" stroke="#2e8b57"/>
<text x="300" y="115" text-anchor="middle" fill="#2e8b57">2. Is this order yours? Yes</text>
<text x="200" y="146" text-anchor="middle" fill="#1f2d2b">3. Link, valid 5 minutes</text>
<line x1="298" y1="154" x2="104" y2="154" stroke="#5b6b67" stroke-width="2" marker-end="url(#a11s)"/>
<text x="300" y="186" text-anchor="middle" fill="#1f2d2b">4. Open link: the bucket checks its signature</text>
<line x1="102" y1="194" x2="496" y2="194" stroke="#5b6b67" stroke-width="2" marker-end="url(#a11s)"/>
<text x="300" y="252" text-anchor="middle" fill="#c0561f" font-weight="700">Anyone else, or after 5 minutes: access denied</text>
</svg>
<figcaption>A signed URL. The bucket stays private. The website checks ownership first, then hands out a short-lived link that opens one file only.</figcaption>
</figure>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Leo had an idea: "Just give the files long random names. Nobody can guess them, so public is fine." What holes are in that argument?

<details markdown="1"><summary>Show answer</summary>

First, if the bucket allows **listing**, nobody needs to guess anything: the full list of names appears, exactly what Sami saw.

Second, even with listing off, once a link escapes (a parent forwards the email, it sits in a log or in browser history), it opens forever, with no expiry and no record of who opened it.

Third, this is **security through obscurity**: hiding the door instead of locking it. Hiding can be an extra layer, but it never replaces the lock. The real fix is an ownership check plus a short-lived link.
</details>
</div>

## Secret keys: API keys and other secrets

Next day Jess showed off her project: a small WordPress plugin she wrote while learning to code. Each T-shirt order now goes straight to the printer's system, no copying by hand.

The two programs talk through an **API** *(Application Programming Interface)*, an agreed set of rules for how one program asks another for something. "Think of the cafeteria," said Sami. "You don't walk into the kitchen. You order at the counter, the way the counter expects. The team site tells the printer's API, 'Print this shirt, ship it here,' and the printer answers, 'Done, here's the tracking number.'"

How does the printer know it's really the team? Each request carries a long secret string, an **API key**: a password used by a program instead of a person. Passwords, API keys, tokens: together they're called **secrets**.

Jess had pasted the key into her code. "And it's going on GitHub," she said proudly, "for my college application portfolio."

Sami almost dropped her donut.

<div class="box warn" markdown="1">
<span class="t">Careful: never put secrets in code</span>

Anyone in the world can read a public repository, and automated programs constantly scan new public code for keys. Criminals have used leaked cloud keys to run servers at the owner's expense, for example to mine cryptocurrency.

Deleting the key later doesn't help, because Git remembers every earlier version. **Once a secret leaks, the only real fix is to cancel it and create a new one.** This is called **rotating** the secret.
</div>

The right way:

| Wrong | Right |
|---|---|
| Key written inside the code | Key kept somewhere else: an **environment variable** in the hosting settings, or the cloud's **secrets manager**. The code only asks for it by name. |
| One key that can do everything | A key with only the power it needs: create print orders, not issue refunds or change the account |
| Never changing keys | Change them on a schedule, and right away when someone leaves or something looks wrong |
| Sending keys over text or chat | A password manager's secure sharing, or a secrets manager |

Jess hadn't pushed yet, but she still made a new key, deleted the old one and moved the new one into the hosting settings. GitHub's **push protection**, on by default for personal accounts, blocks many known kinds of secrets from reaching public repositories. A net is not a plan, though. More habits are in [Deep dive: secure code](t-14-secure-code.html).

### API security: the core questions

The team site has a small API of its own, for the order-status screen parents check on their phones. Sami's checklist for any API:

| Question | Why |
|---|---|
| **Who is calling?** (authentication) | Check a key or token on every request |
| **Are they allowed to see this?** (authorization) | Check that this order belongs to this person, every time. It's the IDOR from [Chapter 10](10-web.html), number one on the [OWASP API Security Top 10](https://owasp.org/www-project-api-security) (2023) as "Broken Object Level Authorization" |
| **How often?** (rate limiting) | Stop a thousand calls a minute, so nobody can try every order number |
| **What are they sending?** (input validation) | Reject strange or extra data |
| **How much are we sending back?** | A parent needs the status and tracking number, not the whole database row |
| **Is the road safe?** | HTTPS only ([Chapter 7](07-https.html)) |
| **Is it written down?** | Log every request |

## The cloud's diary: logs and billing alerts

After the bucket scare Mom understood: no logs, no answers. Sami switched on three kinds:

- **Audit logs:** who signed in to the console, when, which settings they changed, which accounts they created. Who made the bucket public? This is where you'd find out.
- **Access logs:** which file in storage was opened, when, and by whom.
- **Website logs:** which pages were visited and where logins failed.

Plus a **budget alert**: if the bill passes a normal month, Ms. Carter and Maya get an email. If someone secretly runs servers on a stolen key, the bill often screams first.

But someone has to read the logs. That's Sami's day job, and the next chapter.

## Locking down the team's Google account

In [Chapter 9](09-malware.html) the team's shared Google account was opened from abroad after Leo's cracked editor stole saved passwords and session cookies. Instagram's recovery email, the printer portal and every "forgot password" link hang off that account, so this SaaS account needs the same care as the cloud console:

- **Stop sharing one password.** Each member uses their own account, and team files live where an adult controls them. Ms. Carter asked the school's IT staff about a shared drive in the school's **Google Workspace**, whose admin console can require 2-Step Verification for everyone, show sign-in alerts and remove a student's access the day they leave.
- **Strong second factor.** An authenticator app beats SMS codes, and a **passkey** or **security key** beats both, because it doesn't work on a fake login page ([Chapter 2](02-password.html)).
- **Recovery info that's really yours.** Ms. Carter's or the team's, not a graduate's or Leo's old phone.
- **Sign out everywhere after a scare.** Stolen session cookies work until those sessions end.
- **Monthly Security Checkup.** It shows unknown devices and third-party apps with access. Sami found a "free PDF converter" add-on that could read the whole Drive. Nobody remembered installing it. Removed.
- **Check sharing.** A Drive file shared as "Anyone with the link" is another open bucket. The order sheet is now shared with named people only.

## Backups: the 3-2-1 rule

Then Sami turned to the job she had waited for since [Chapter 8](08-device.html). "Aunty, if your work laptop, your Google Drive and your email all vanished tomorrow, how long until you could do your clients' books again?"

Mom was quiet a long time. "Years of invoices, bank statements, payroll. In the middle of tax season..." She didn't finish.

"Then today we build backups properly. The rule is **3-2-1**."

<div class="box math" markdown="1">
<span class="t">Key idea: the 3-2-1 backup rule</span>

- **3** copies of your data: the original plus at least two more.
- **2** different types of storage: for example the cloud and an external hard drive, so one kind of failure can't take everything.
- **1** copy somewhere else: if there's a fire or a burglary at home, at least one copy is outside the house.

For today's threats, add two things: at least one copy is **offline or immutable** (it can't be changed or deleted, even by someone who has your password), and you do regular **restore tests**. A backup you've never restored from is just a hope.
</div>

CISA, the US government's cybersecurity agency, recommends this rule for small businesses on its [backup guidance page](https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/back-up-business-data), with automatic backups, offline copies and tested restores.

> Mom said, "So it's like the house deed. The original in the file cabinet, a copy in the bank's safe-deposit box, and one more with my sister in another state. If the house burns down, the deed survives." Sami clapped. "Exactly. And now and then you open the box to check the copy is still there and still readable."

<figure>
<svg viewBox="0 0 600 285" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a11b" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6b67"/></marker></defs>
<rect x="200" y="15" width="200" height="70" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="300" y="42" text-anchor="middle" fill="#1d4e89" font-weight="700">1. The original</text>
<text x="300" y="64" text-anchor="middle" fill="#1f2d2b">Mom's work laptop</text>
<rect x="20" y="150" width="260" height="100" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/>
<text x="150" y="176" text-anchor="middle" fill="#7b5cc4" font-weight="700">2. Cloud backup</text>
<text x="150" y="198" text-anchor="middle" fill="#1f2d2b">Every night, automatic</text>
<text x="150" y="218" text-anchor="middle" fill="#1f2d2b">Old versions locked 30 days</text>
<text x="150" y="238" text-anchor="middle" fill="#5b6b67">Medium: cloud · Place: off-site</text>
<rect x="320" y="150" width="260" height="100" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/>
<text x="450" y="176" text-anchor="middle" fill="#c0561f" font-weight="700">3. External drives</text>
<text x="450" y="198" text-anchor="middle" fill="#1f2d2b">Every Saturday, then unplugged</text>
<text x="450" y="218" text-anchor="middle" fill="#1f2d2b">Two drives take turns</text>
<text x="450" y="238" text-anchor="middle" fill="#5b6b67">Medium: disk · Offline</text>
<line x1="250" y1="85" x2="170" y2="147" stroke="#5b6b67" stroke-width="2" marker-end="url(#a11b)"/>
<line x1="350" y1="85" x2="430" y2="147" stroke="#5b6b67" stroke-width="2" marker-end="url(#a11b)"/>
<text x="300" y="125" text-anchor="middle" fill="#2e8b57" font-weight="700">3 copies · 2 media · 1 off-site</text>
<text x="300" y="275" text-anchor="middle" fill="#5b6b67">One drive always sits at Sami's apartment, outside the house</text>
</svg>
<figcaption>Mom's 3-2-1 backup. The cloud copy keeps locked old versions; the drive copy is unplugged as soon as the backup finishes.</figcaption>
</figure>

### Sync is not backup

Maya frowned. "Mom's work folder already syncs to the cloud. Isn't that a backup?"

"**Sync** keeps the same thing in two places," said Sami. "Delete a file on the laptop, and it's gone from the cloud too. If malware encrypts the laptop's files, the scrambled files sync up and replace the good ones. Sync saves you when a laptop is lost, not from mistakes or attacks."

A real backup needs:

- **Versions:** older copies are kept, so you can bring back yesterday's file. Better, recent versions are **locked** for a set time so nobody can delete them, not even with Mom's password. Services call this immutability or object lock.
- **Separation:** the external drive is plugged in only for the backup, so malware on the laptop can't reach it. The cloud backup has its own account, strong password and MFA, separate from Mom's everyday login.

### The family backup plan

They made a table: what, where, how often, and who checks.

| Data | Copy 2 (cloud) | Copy 3 (offline drive) | Who checks |
|---|---|---|---|
| **Mom's client files** (records, invoices, statements) | Cloud backup service, nightly, versions locked 30 days | Every Saturday, then unplugged | Mom |
| **Bookkeeping software data** | The software's own backup file, saved into the backed-up folder | Same as above | Mom |
| **Mom's work email** | The provider keeps it; a full export once a month | Export saved to the drive | Mom |
| **Team website** (database and files) | Host's daily backups, plus a copy in a separate storage account where old copies can't be deleted for a set time | Downloaded once a week | Maya |
| **Family photos** | Photo service with versions | Monthly copy | Maya |

There are two encrypted drives ([Chapter 8](08-device.html)), since they hold clients' financial records. One stays in Mom's desk, one at Sami's apartment. Mom backs up on Saturday and unplugs; at Sunday dinner they swap. One drive is always out of the house and disconnected.

### An untested backup is only a hope

"Now pretend the laptop died," said Sami. "Bring back the Henderson Bakery folder as it was last Tuesday."

It took Mom twenty-five minutes, because nobody remembered where the backup password was. That's why you test: find the gaps on a calm Sunday, not on the worst night of the year. The password went into her password manager, the steps onto one printed page in the household binder, and her calendar now says on the first Sunday of each month: **"Restore one file from backup."**

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Three situations: (a) Mom deletes a client's whole folder by mistake. (b) A burglar takes the laptop and the drive in Mom's desk. (c) Malware encrypts the laptop and every drive plugged into it. In each case, which copy in the plan saves her?

<details markdown="1"><summary>Show answer</summary>

(a) The cloud backup's **older versions** bring the folder back as it was before the deletion. Failing that, last Saturday's drive copy.

(b) The **cloud backup** and **the drive at Sami's apartment**. That's why "1 copy somewhere else" exists. And because the drives are encrypted, the burglar can't read the stolen one.

(c) The drive that wasn't plugged in, meaning **the drive at Sami's apartment**, and the cloud's **locked older versions**, which the malware can't change or delete even if it steals Mom's everyday password. An always-connected drive or plain sync would not have saved her. This kind of attack is ransomware, which you met in [Chapter 9](09-malware.html).
</details>
</div>

<div class="box lab" markdown="1">
<span class="t">Hands-on: audit your own cloud (20 minutes)</span>

Only on your own accounts.

1. **Find open files:** In Google Drive or whatever you use, check the sharing settings of your important files. Which ones say "Anyone with the link"? Do they really need to be open to everyone?

2. **Security Checkup:** Run your Google account's Security Checkup (or your provider's equivalent). Read every suggestion. Look for apps with access you don't recognize.

3. **Your own 3-2-1:** On paper, draw three columns: what data would hurt most to lose (photos, schoolwork, projects), how many copies exist now, and where. What's missing to reach 3-2-1?

4. **Restore test:** From whatever backup you have, bring back one old file and open it. Write down how long it took.
</div>

<quiz>
Q: Under the shared responsibility model, what is always the customer's job, even with SaaS like Gmail?
- Power and security guards at the data center
- Updating the servers' operating system
+ Your own account's password, MFA and who can see which files
- Replacing a failed hard drive
Why: The provider protects the foundation, but your accounts, settings and data permissions are your job in every kind of cloud.

Q: Donor receipts are stored in a cloud bucket. What's the best way to let each donor see only their own receipt?
- Keep the bucket public but give files random names
- Put all receipts in one ZIP file with a public link
+ Keep the bucket private, check the order belongs to the logged-in donor, then give a signed link that expires in minutes
- Keep the bucket public but don't link to it from the website
Why: Hiding names or links doesn't replace a lock. An ownership check plus a short-lived link gives the right person the right file.

Q: An API key was accidentally pushed to a public GitHub repository. What's the most urgent step?
- Delete the key from the code and push a new commit
- Rename the repository
- Wait to see whether anyone noticed
+ Cancel the key, create a new one, then fix the code
Why: Git remembers old versions, and automated programs scan public code very quickly. Rotating the leaked secret is the only sure fix.

Q: In the 3-2-1 backup rule, what does the "1" mean?
+ At least one copy is kept somewhere other than the main location
- Take a backup once a month
- Use only one hard drive
- Only one person is in charge of backups
Why: A fire, flood or burglary can take every device in one place at once. A copy kept elsewhere survives.

Q: Mom's work folder is synced to the cloud. Ransomware encrypts the files on her laptop. What can happen?
- The cloud copy is always safe, because the cloud is separate
- Sync automatically removes the ransomware
- The cloud decrypts the files again
+ The encrypted files sync up and can ruin the cloud copy too, unless older versions are kept
Why: Sync copies every change, good or bad. That's why backups need versions and an offline or immutable copy.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **The cloud** is someone else's computers, rented: on demand, scalable, pay as you go. **IaaS** (rent the kitchen), **PaaS** (the pizza arrives baked), **SaaS** (eat at the restaurant). The account should belong to the organization, with an adult responsible.
- **Shared responsibility:** the foundation is the provider's job, but your data, accounts and settings are always yours.
- **IAM:** lock the root account, one login per person, power to match the job, access that expires, MFA for everyone.
- **Public buckets** are the cloud's best-known mistake. Block public access, give out signed links after an ownership check, keep logs on from day one, and don't keep data you don't need.
- **Secrets** never go in code or on GitHub. If one leaks, rotate it. For APIs: authenticate, check each object's ownership, rate-limit, use HTTPS and log.
- **SaaS accounts** like Google Workspace: no shared passwords, passkeys or security keys, real recovery info, sign out everywhere after a scare, monthly Security Checkup, careful sharing.
- **3-2-1 backups:** 3 copies, 2 media, 1 off-site, plus an offline or immutable copy and regular restore tests. **Sync is not backup.**
</div>

<p class="cliff">At eleven that night, Sami packed up her laptop. Maya walked her to the car. "Sami, all those logs we switched on today. Who actually reads them? You can't stare at a screen all night." Sami laughed. "Some people do, and they're very good at it. My bank is running a job-shadow day for high school students in a couple of weeks. If your school says yes, I'll sign you up. Come see what a SOC looks like from the inside."</p>
