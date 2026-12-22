title: Passwords and Identity
subtitle: Why "Nasreen1979" falls in a blink, and which lock even phishing can't open
short: Passwords and MFA
---
Sami sat back down at the kitchen table and pulled a notebook out of her bag. "Maya, using one password everywhere is like having one key that opens the front door, the car, your school locker and the bank's safe deposit box. What happens the day you lose that key?"

"Everything's gone," Maya said quietly.

Sami turned to Mom. "Aunty, don't tell me the password. Just tell me what kind of thing is in it."

Mom lowered her voice. "My first name and the year I was born, capital N. **Nasreen1979**. Gmail, the bank, my bookkeeping software, the client portal. Everything."

Sami closed her eyes and took a long breath. Mom's laptop holds the financial records of a dozen small businesses. She looked around the room. "Anyone else?"

Ayaan, from the couch: "ayaan123. Games, email."

Leo, still on video call: "12345678. Easy to remember."

Jess, who had stayed to fold T-shirts, looked proud. "Mine's strong. **Jessica@2010**. Capital letter, symbol, number, everything."

Maya: "Mine's **Robotics2024!** Same everywhere. I already confessed."

Sami smiled. "Jess, yours is Aunty's password's twin sister. Let's see why."

## Who are you? Identification, authentication, authorization

"Before passwords, three separate jobs," Sami said. "Think about walking into school late."

- At the front office you say, "I'm Maya Rahman." That's **identification** *(Identification)*: a claim. Anyone can say any name.
- The secretary says, "Student ID, please," and checks the photo. That's **authentication** *(Authentication)*: proving the claim is true.
- The secretary gives you a hall pass to your classroom, not to the teachers' lounge. That's **authorization** *(Authorization)*: what you're allowed to do once you're proven.

| Step | The question | On the fundraiser website |
|---|---|---|
| Identification | Who do you claim to be? | Typing your email address on the login page |
| Authentication | What's your proof? | Your password, the code on your phone |
| Authorization | What are you allowed to do? | Jess can manage orders, but can't install plugins or add new admins |

"Look at that last row," Sami said. "The site runs on WordPress with WooCommerce. Right now Maya, Jess and Leo are all full **Administrators**. But Jess only needs to handle orders, so she can have the **Shop Manager** role. Leo only uploads videos to blog posts, so he can be an **Author**. Only Maya and Ms. Carter stay Administrators. Give everyone exactly the access they need and nothing more. That's the **principle of least privilege** *(Principle of Least Privilege)*, and it comes back all through this book."

### Three kinds of proof

| Kind | Examples | Weak spot |
|---|---|---|
| **Something you know** | Password, PIN, the answer to a security question | Can be guessed, leaked, or talked out of you |
| **Something you have** | Your phone, a security key, a bank card | Can be stolen or lost |
| **Something you are** | Fingerprint, face | Can't be changed. If your fingerprint leaks, you can't grow a new finger |

Asking for two **different kinds** of proof is called **multi-factor authentication**, or **MFA** *(Multi-Factor Authentication)*. With exactly two, people often say **2FA**. Two passwords are still one kind, so that isn't MFA.

## How passwords get broken

"A thief can learn your password in about six ways," Sami said, writing them down.

**1. Guessing.** Your name, your birth year, your pet, your phone number. Aunty, your birth year is on your Facebook profile. "Nasreen1979" doesn't even need a machine.

**2. Dictionary attack** *(Dictionary Attack)*. There are huge lists of the passwords people actually use: `123456`, `password`, `12345678`, `iloveyou`, lists of names and words. Attackers add "rules": capitalize the first letter, add a year at the end, swap `a` for `@`, end with `!` or `123`. "Jessica@2010" and "Robotics2024!" are textbook examples of those rules.

**3. Brute force** *(Brute Force)*. Trying every possible combination: `aaaa`, `aaab`, `aaac`... The longer the password, the longer this takes.

**4. Credential stuffing** *(Credential Stuffing)*. One website leaks millions of emails and passwords. Criminals feed that list into software that tries the same email and password on Gmail, Instagram, banks and shops. Everyone who reuses a password gets caught. How "complex" the password is doesn't matter at all here.

**5. Password spraying** *(Password Spraying)*. The opposite trick: instead of many passwords against one account, try one very common password, like `Spring2026!`, against thousands of accounts. It stays under the "too many wrong tries" alarm.

**6. Stealing it directly.** Typing it into a phishing page yourself (Maya's story), malware that records keystrokes or copies saved passwords from the browser, or someone looking over your shoulder.

### Online and offline attacks

Mom frowned. "But Instagram blocks you after a few wrong tries. How could anyone try millions?"

"Great question. There are two situations."

- **Online attack**: the thief tries passwords on the real login page. Good sites slow down, block, or ask for extra checks after a few failures. So the thief can only try a handful of the most common or leaked passwords.
- **Offline attack**: a website's database gets stolen. A good site doesn't store your password, it stores a kind of fingerprint of it called a **hash** (more in a minute). The thief takes that list home. Now nobody can stop them. On their own machine they can make billions of guesses per second and check which fingerprint matches.

"Offline attacks are where length really gets tested," Sami said. "Let's do some math."

## Do the math: how many possibilities?

"Aunty, imagine a bike lock with one wheel, digits 0 to 9. How many tries until it's guaranteed open?"

"Ten."

"Two wheels? Every digit on the first wheel with all ten on the second."

"Ten times ten. A hundred."

"Three wheels, a thousand. Four, ten thousand. **Every new wheel multiplies the total.** A password works the same way. Every character is a wheel."

<div class="box math" markdown="1">
<span class="t">Key idea: total possibilities</span>

**Total possibilities = (choices per position)<sup>number of positions</sup>**

- Lowercase English letters only: 26 choices per position.
- Every letter, digit and symbol on a US keyboard: about 95 choices per position.
- A passphrase of random words from a 7,776-word list: 7,776 choices per "position" (per word).

One condition: each position has to be chosen **truly at random**. When people try to be "random" in their heads, they usually aren't.
</div>

Step by step:

**8 lowercase letters:** 26 × 26 × 26 × 26 × 26 × 26 × 26 × 26 = 26<sup>8</sup> = 208,827,064,576. About **209 billion**, or 2.1 × 10<sup>11</sup>.

**8 characters from the whole keyboard:** 95<sup>8</sup> ≈ 6.6 × 10<sup>15</sup>. About 32,000 times more than lowercase only.

**4 random words from a 7,776-word list** (like `maple-river-pencil-cactus`): 7776<sup>4</sup> ≈ 3.7 × 10<sup>15</sup>. About the same as 8 fully random keyboard characters, but much easier to remember.

**5 random words:** 7776<sup>5</sup> ≈ 2.8 × 10<sup>19</sup>. One extra word multiplies the total by 7,776.

Now time. Assume an offline attacker cracking a fast hash on a machine with powerful graphics cards at **10 billion (10<sup>10</sup>) guesses per second**. That speed is a rough assumption for this example; real speeds vary hugely with the hardware and the kind of hash. And this is the worst case for the thief, trying every single possibility. On average the right one turns up halfway.

| Password type | Total possibilities (approx.) | Time to try them all (approx., at 10<sup>10</sup>/s) |
|---|---|---|
| 8 lowercase letters | 2.1 × 10<sup>11</sup> | 21 seconds |
| 4 random words | 3.7 × 10<sup>15</sup> | 4 days |
| 8 characters, any symbol, fully random | 6.6 × 10<sup>15</sup> | 8 days |
| 12 random lowercase letters | 9.5 × 10<sup>16</sup> | 110 days |
| 5 random words | 2.8 × 10<sup>19</sup> | 90 years |
| 6 random words | 2.2 × 10<sup>23</sup> | 700,000 years |

<figure>
<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<g stroke="#d9dfe8"><line x1="216" y1="22" x2="216" y2="262"/><line x1="328" y1="22" x2="328" y2="262"/><line x1="440" y1="22" x2="440" y2="262"/><line x1="552" y1="22" x2="552" y2="262"/></g>
<line x1="160" y1="262" x2="580" y2="262" stroke="#1f2d2b"/>
<g font-size="12" text-anchor="end" fill="#1f2d2b"><text x="152" y="45">8 lowercase letters</text><text x="152" y="85">4 random words</text><text x="152" y="125">8 chars, any symbol</text><text x="152" y="165">12 lowercase letters</text><text x="152" y="205">5 random words</text><text x="152" y="245">6 random words</text></g>
<rect x="160" y="30" width="37" height="22" fill="#c0561f"/>
<rect x="160" y="70" width="156" height="22" fill="#2e8b57"/>
<rect x="160" y="110" width="163" height="22" fill="#1d4e89"/>
<rect x="160" y="150" width="195" height="22" fill="#1d4e89"/>
<rect x="160" y="190" width="265" height="22" fill="#2e8b57"/>
<rect x="160" y="230" width="374" height="22" fill="#2e8b57"/>
<g font-size="12" fill="#1f2d2b"><text x="204" y="46">21 seconds</text><text x="323" y="86">4 days</text><text x="330" y="126">8 days</text><text x="362" y="166">110 days</text><text x="432" y="206">90 years</text></g>
<text x="526" y="246" font-size="12" fill="#ffffff" text-anchor="end">700,000 years</text>
<g font-size="11" fill="#5b6b67" text-anchor="middle"><text x="216" y="282">10<tspan dy="-5" font-size="9">12</tspan></text><text x="328" y="282">10<tspan dy="-5" font-size="9">16</tspan></text><text x="440" y="282">10<tspan dy="-5" font-size="9">20</tspan></text><text x="552" y="282">10<tspan dy="-5" font-size="9">24</tspan></text></g>
<text x="370" y="304" text-anchor="middle" fill="#5b6b67" font-size="12">Total possibilities (log scale: each gridline is 10,000 times more)</text>
</svg>
<figcaption>Bar length shows total possibilities on a log scale. Each step looks small but is thousands of times bigger than the last. Times assume 10<sup>10</sup> guesses per second, a rough estimate.</figcaption>
</figure>

Mom studied the table like a balance sheet. "Two things jump out. Five plain words beat eight characters full of symbols by a mile. And every extra word sends the time through the roof."

"Exactly. **Length beats complexity.** Two warnings, though."

"One: this table is only for **truly random** passwords. 'Nasreen1979' and 'Jessica@2010' aren't on it at all, because thieves don't brute-force them. They use dictionaries and rules. Take a list of 100,000 first names, every year from 1900 to 2026, a few capitalization patterns, a few symbols. That's only tens of millions of guesses. At the speed above, a tiny fraction of a second."

"Two: if a website stores passwords well, with a deliberately **slow hash**, the thief's speed can drop from billions per second to thousands. Then even a four-word passphrase would take thousands of years. But you never know how a site stores your password. So plan for the worst."

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Maya's phone has a 6-digit passcode, digits only. How many passcodes are possible? With so few, why is it still reasonably safe?

<details markdown="1"><summary>Show answer</summary>

10 choices per position, 6 positions: 10<sup>6</sup> = **1,000,000**. A computer could run through that in a moment.

But a phone passcode only allows an **online attack**: it has to be typed into that one phone, and phones make you wait longer and longer after wrong tries. So a thief never gets a million attempts. That's why the real enemies of a passcode are easy guesses (`123456`, `000000`, a birthday) and people looking over your shoulder or **asking you for it**. In the next chapter you'll see that asking is exactly what scammers do.
</details>
</div>

## Passphrases: long but easy to remember

"So what, I memorize a 20-character mess for every site?" Mom asked.

"No. For the few passwords you really have to keep in your head, use a **passphrase** *(Passphrase)*: several random words joined together."

How to build a good one:

1. **The words must be random.** Not song lyrics, sayings or movie quotes. "takemeouttotheballgame" is on attacker lists on day one. The best method is rolling dice to pick words from a long list. The Electronic Frontier Foundation publishes one at [eff.org/dice](https://www.eff.org/dice): five dice give 6<sup>5</sup> = 7,776 possible results, one word for each. That's where the 7,776 comes from. A good password manager can also generate passphrases.
2. **At least 5 words**, 6 for important accounts.
3. **Nothing about you.** No names, birthdays, pets, team names or phone numbers. All of that is on social media.

And the most important rule: **a different password for every site.** The strongest passphrase in the world fails if a weak site leaks it and the thief uses it on your Gmail.

<div class="box math" markdown="1">
<span class="t">Key idea: what the experts say now</span>

NIST, the US standards agency, published the current version of its digital identity guidelines, **SP 800-63-4**, in July 2025. Its password section (SP 800-63B-4) turns several old habits upside down. Websites that follow it:

- require at least **15 characters** when a password is the only login factor, and at least 8 when it's used with MFA, and should allow at least 64;
- **must not** force composition rules like "one capital, one number, one symbol";
- **must not** force password changes on a schedule, only when there's evidence of compromise;
- must check new passwords against a **blocklist** of common, expected and already-leaked passwords;
- must allow password managers and autofill, and should allow pasting;
- must not use password hints or security questions.

The reason is simple: forced rules produce "Jessica@2010", and forced changes every 90 days produce "Jessica@2011".
</div>

## Password managers: a safe for your keys

"I have about thirty accounts," Mom said. "Thirty different passphrases?"

"You'll remember one. A **password manager** *(Password Manager)* remembers the rest."

> A password manager is a strong safe with all your keys hanging inside, each one different. The safe itself has one lock, and its key lives only in your head.

A password manager:

- **generates** a long random password for each site, like a 20-character string nobody could guess;
- stores them **encrypted**, which means locked with math ([Chapter 6](06-crypto.html));
- fills them in for you, and checks the website's **address** first. On a fake look-alike address it won't fill in the real site's password, and that silence is itself a warning sign;
- needs you to remember just one **master password**, a long passphrase you never write on a sticky note and never use anywhere else.

Well-known examples include Bitwarden, 1Password and KeePassXC. Phones and browsers have built-in ones too, such as Apple's Passwords app and Google Password Manager. Any of them is far better than nothing. Whichever you pick, turn on MFA for it.

Mom had one more worry. "Isn't that all my eggs in one basket?"

"Fair question. Yes, so the master password must be strong and MFA must be on. But compare: right now all your eggs are one single egg, 'Nasreen1979'. Any one site leaks and everything's gone. A password manager is thirty separate eggs in one strong basket. One caveat: if malware is already sitting on your computer, no system is fully safe. That's [Chapter 9](09-malware.html)."

## How websites store your password

Jess asked, "Can Instagram's employees see my password?"

"A good site doesn't keep your password at all. It keeps a **hash** *(Hash)*."

A hash is a math function that turns any input into a fixed-length fingerprint. The same password always gives the same fingerprint. Change one character and the fingerprint changes completely. And there's no shortcut to run it backwards from fingerprint to password.

When you log in, the site hashes what you typed and compares fingerprints. If a thief steals the database, all they get is fingerprints, and they have to guess and check. The math above is exactly that guessing.

Good sites do two more things. They mix a random extra value into each password before hashing, called a **salt** *(Salt)*, so two people with the same password get different fingerprints. And they use deliberately slow hashes, so each guess costs the thief more time. The details are in [Deep dive: hashing and password storage](t-3-hash.html).

<div class="box warn" markdown="1">
<span class="t">Careful: a "forgot password" email that shows your old password</span>

If you click "Forgot password" and a site emails you your **old password**, the site is storing passwords in a readable form instead of hashing them. A good site sends only a reset link. Never use a password on such a site that you use anywhere else.
</div>

## MFA: a door with two locks

"Now the mystery of Thursday night," Sami said. "The code on your phone was turned on. So why did the thief get in?"

First, the kinds of MFA. They're not all equal.

| Type | How it works | Good | Weak |
|---|---|---|---|
| **SMS code** | A 6-digit code arrives by text | Easy, works on any phone | **SIM swap**: a criminal talks the carrier into moving your number to their SIM, and your codes go to them. And the code can be typed into a phishing page |
| **Authenticator app** *(TOTP)* | An app makes a new code every 30 seconds | Immune to SIM swap, works offline | You still type the code, so a phishing page can still collect it |
| **Push notification** | Your phone asks "Is this you? Yes / No" | Easy | **MFA fatigue**: attackers send prompt after prompt until someone taps Yes. Number matching helps. Never approve a login you didn't start |
| **Passkey or security key** | Your phone or a small USB key proves who you are to the site; you type nothing | **Phishing-resistant**: it won't work on a fake address | Not every site has it yet; you need a backup if you lose the device |

Sami drew it.

<figure>
<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="ah2" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1f2d2b"/></marker></defs>
<text x="10" y="20" fill="#1f2d2b" font-weight="700">With an SMS or app code: the thief sits in the middle and relays</text>
<rect x="10" y="40" width="110" height="50" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/><text x="65" y="70" text-anchor="middle">Maya</text>
<rect x="245" y="40" width="110" height="50" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/><text x="300" y="62" text-anchor="middle">Fake page</text><text x="300" y="80" text-anchor="middle" font-size="11" fill="#5b6b67">run by the thief</text>
<rect x="480" y="40" width="110" height="50" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/><text x="535" y="70" text-anchor="middle">Real Instagram</text>
<line x1="120" y1="65" x2="242" y2="65" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah2)"/>
<line x1="355" y1="65" x2="477" y2="65" stroke="#1f2d2b" stroke-width="1.6" marker-end="url(#ah2)"/>
<text x="182" y="56" text-anchor="middle" font-size="12">1. password, code</text>
<text x="417" y="56" text-anchor="middle" font-size="12">2. replays it</text>
<path d="M535 92 Q300 150 65 92" fill="none" stroke="#c0561f" stroke-width="1.6" stroke-dasharray="6 4" marker-end="url(#ah2)"/>
<text x="300" y="138" text-anchor="middle" font-size="12" fill="#c0561f">Real Instagram texts a real code to Maya's phone</text>
<line x1="10" y1="165" x2="590" y2="165" stroke="#d9dfe8"/>
<text x="10" y="190" fill="#1f2d2b" font-weight="700">With a passkey: the phone checks the address itself</text>
<rect x="10" y="210" width="110" height="50" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="2"/><text x="65" y="232" text-anchor="middle">Maya's phone</text><text x="65" y="250" text-anchor="middle" font-size="11" fill="#5b6b67">passkey</text>
<rect x="245" y="210" width="110" height="50" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="2"/><text x="300" y="240" text-anchor="middle">Fake page</text>
<line x1="120" y1="235" x2="242" y2="235" stroke="#2e8b57" stroke-width="1.6" stroke-dasharray="4 4"/>
<text x="182" y="226" text-anchor="middle" font-size="12" fill="#2e8b57">wrong address</text>
<text x="370" y="230" fill="#2e8b57" font-weight="700">The passkey won't answer,</text>
<text x="370" y="250" fill="#2e8b57" font-weight="700">the thief gets nothing</text>
</svg>
<figcaption>Top: whatever Maya typed on the fake page, the thief instantly typed on the real Instagram. A 6-digit code lasts 30 seconds to a few minutes, plenty of time. Bottom: a passkey is tied to the real website's address, so on a fake address it simply doesn't respond.</figcaption>
</figure>

"The thief was waiting live," Sami said. "You typed your password on the fake page, and the thief's software typed it on the real Instagram. The real Instagram sent a real code to your phone. You typed that code on the fake page, and it went straight to the real site too. Done. The code was genuine. You just typed it in the wrong place."

Maya groaned. "So what was the point of the code?"

"A lot! Codes stop almost every other attack: credential stuffing, guessing, leaked passwords, spraying. A thief who only knows your password is stuck. On Thursday the thief won because you handed over **both** things yourself. A login where you don't type anything can't be handed over. That's called **phishing-resistant MFA** *(Phishing-resistant MFA)*. NIST's guidelines say it plainly: if a code is typed in by hand, it doesn't count as phishing-resistant."

<div class="box math" markdown="1">
<span class="t">Key idea: how good is each kind of MFA</span>

Roughly, from good to better:

**Nothing** < **SMS code** < **authenticator app** < **passkey or security key**

Turn on whatever you can. Even an SMS code is far, far better than nothing. Where passkeys are offered, use them. And whatever MFA you have: **never tell anyone a code, and open login pages by typing the address yourself or using your saved bookmark or the official app.**
</div>

## Passkeys up close

"How does a passkey even know the address is fake?" Jess asked.

"When you create a passkey, your device makes a pair of keys that belong together," Sami said. "One is **private** and stays locked on your device, or encrypted inside your phone's or your password manager's sync. The other is **public**, and the website stores it. When you log in, the site sends a fresh challenge, your device signs it with the private key, and the site checks the signature with the public key. You unlock the private key with your face, fingerprint or phone PIN, and that check happens on your device. Your fingerprint never goes to the website."

"And the address?"

"The passkey is created for one exact website address, and the browser itself tells it which address is asking. A look-alike address gets nothing, even if it fooled your eyes. People make mistakes. Here the machine doesn't."

Three more good things about passkeys: there's nothing to type, so nothing to phish; the website stores only a public key, so a stolen database contains no secret to crack; and every site gets a different key pair, so there's nothing to reuse. Many big services offer them now, including Google accounts. Keep a second way in, like a second passkey on another device or backup codes, in case you lose your phone.

### Backup codes: for the day you lose your phone

When you turn on MFA, most sites give you a few **backup codes** *(Backup Codes)*. If your phone is lost, each code gets you in once. Sami had Maya print the backup codes for the team Gmail and Instagram and give them to Ms. Carter for the locked cabinet in the robotics office. "Treat them like cash. Not a screenshot in your photos. If your phone is gone, so are your photos."

## "Sign in with Google": SSO and OAuth

"Lots of sites just have a 'Sign in with Google' button," Maya said. "Is that good or bad?"

"Both. That's **single sign-on**, or **SSO** *(Single Sign-On)*: one account proves who you are to many sites. Good: fewer passwords, and if your Google account has a strong passkey, every site behind it gets that protection. Bad: your Google account becomes a master key. Lose it and you lose everything behind it. Your school account probably works the same way."

"Then there's a second thing that looks similar. Sometimes an app asks, 'Allow this app to see and edit your Google Drive files?' That's **OAuth** *(OAuth)*. It's like the valet key some cars come with: it lets the valet drive the car but not open the trunk or glovebox. The app gets a limited permission, and it never sees your password."

"So what can go wrong?"

"You can hand the valet key to a crook. Some phishing doesn't steal your password at all. It shows a real Google consent screen for a malicious app with a nice name and asks for broad permissions, like reading all your email. Read what an app is asking for before you click Allow. And every few months, open your Google account's security settings, look at third-party apps with access, and remove anything you don't use."

## The back door: account recovery

"Here's a weak spot nobody thinks about," Sami said. "Every account has a back door for people who forget their password: the recovery email, the recovery phone number, sometimes security questions. A thief who can't get through the front door tries the back."

They checked Mom's Gmail together. The recovery email was an old address from 2005 that Mom hadn't opened in years. "If that old account gets taken over, someone could use it to reset your Gmail," Sami said. They replaced it with Karim's email address and added Mom's phone number.

- **Recovery email and phone**: keep them current and protected as strongly as the main account.
- **Security questions**: "What was your first pet's name?" is often on Instagram. If a site forces you to use them, give a random answer, like `velvet-tractor-ninety`, and save it in your password manager.
- **Phone number**: a SIM swap gives a criminal your texts. Ask your carrier about a port-out PIN or account lock. More in [Deep dive: mobile security](t-8-mobile.html).

## Has your password already leaked?

Sami opened [haveibeenpwned.com](https://haveibeenpwned.com). "Type an email address and it tells you if that address showed up in a known data breach."

Mom typed hers. The page turned red: an old online photo-printing service she had used once had leaked emails and passwords several years earlier (in our story).

"So even without Thursday's phishing," Sami said, "someday someone would have taken 'Nasreen1979' from that leaked list and tried it on your Gmail, and your bank. You had two open doors."

<div class="box lab" markdown="1">
<span class="t">Hands-on: strengthen your own accounts</span>

Do this only on your own accounts, from your own phone or computer.

1. Check your email at [haveibeenpwned.com](https://haveibeenpwned.com). For every service it lists, and everywhere you reused that password, change it.
2. Take the "master key" email from Chapter 1's list. Give it a new random passphrase of 5–6 words that you use nowhere else.
3. Turn on MFA for that email. Use a passkey or an authenticator app if you can. Print the backup codes and store them somewhere safe.
4. Check its recovery email, recovery phone and the list of apps with access. Remove anything old.
5. Pick a password manager. Each week, move three or four accounts into it with new passwords. In a month you're done.

One caution: don't type your real password into random "how strong is my password?" websites. The password check on haveibeenpwned.com doesn't send your password: your browser hashes it and sends only the first five characters of that hash, so it's considered safe. For any site you're not sure about, don't.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Jess says, "No password manager for me. I'll make one strong passphrase, `velvet-ocean-tractor-mango-pencil`, and use it everywhere. That's 90 years to crack!" Where's the hole in her plan?

<details markdown="1"><summary>Show answer</summary>

The passphrase is strong, but the 90 years only applies to **cracking by guessing**. If any one site stores passwords unhashed and leaks, or Jess ever types it into one phishing page, the thief doesn't need to crack anything. They get the passphrase directly and use credential stuffing to open every one of Jess's accounts. A strong password stops guessing. A **different** password for each site keeps one leak from spreading. You need both.
</details>
</div>

## The family's new rules

By the end of the evening, Maya added to the rules on the fridge:

> **Rule 2.** A different password for every account. The few you must remember are long passphrases. Everything else lives in the password manager.
>
> **Rule 3.** MFA on Gmail, the bank, Instagram and the website admin, with passkeys wherever we can. Nobody shares a code. Not with Jess, not with Sami, not with anyone who calls.
>
> **Rule 4.** Everyone gets only the access they need. Two website Administrators: Maya and Ms. Carter.
>
> **Rule 5.** When someone leaves the team, their access ends that day.
>
> **Rule 6.** Check recovery emails, phone numbers and connected apps twice a year.

Ayaan pulled a face. "Do I have to do this for my game accounts too?"

"Especially yours," Sami said. "Your games reset through your email, and your email's password is also ayaan123. One leaky game site and the thief is in your email first."

<quiz>
Q: After you type your email address on a login page, entering your password is which step?
- Identification
+ Authentication
- Authorization
- Encryption
Why: Typing the email is the identity claim. Proving you're that person with the password is authentication. What you can do once you're in is authorization.

Q: How many 3-character passwords can you make from lowercase English letters only?
- 26 × 3 = 78
- 3 × 3 × 3 = 27
- 26 + 26 + 26 = 78
+ 26 × 26 × 26 = 17,576
Why: Each position can hold 26 letters, and every new position multiplies the total. So it's 26 to the power of 3.

Q: Taking a list of leaked email-and-password pairs from one site and trying them on other sites is called what?
+ Credential stuffing
- Brute force
- Password spraying
- SIM swap
Why: Credential stuffing works because people reuse passwords. The cure is a different password for every site, plus MFA.

Q: Maya had SMS codes turned on. Why was the account still stolen?
- SMS codes don't do anything at all
- Her password was too short
+ She typed both the password and the code into a fake page, and the thief replayed them on the real site right away
- Instagram's servers were hacked
Why: A code typed by hand can be relayed by a phishing page. A passkey or security key is tied to the real address, so this trick doesn't work on it.

Q: What does the 2025 NIST guidance (SP 800-63B-4) say about forcing everyone to change passwords every 90 days?
- Sites must do it to stay secure
- Sites should do it every 30 days instead
+ Sites must not require periodic changes, only a change when there's evidence of compromise
- It only applies to passwords shorter than 15 characters
Why: Forced schedules push people into predictable patterns like adding 1 to the year. NIST says to require a change only when a password may have been compromised.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- **Identification** (who you claim to be), **authentication** (proof), **authorization** (what you may do) are separate jobs. Give people only the access they need: **least privilege**.
- Passwords fall to **guessing**, **dictionary attacks** with rules, **brute force**, **credential stuffing**, **password spraying** and direct theft (phishing, malware, shoulder surfing).
- Total possibilities = (choices per position)<sup>positions</sup>, so **length beats complexity**. A random passphrase of 5–6 words is strong and memorable. NIST SP 800-63B-4 (2025): at least 15 characters for password-only logins, no forced composition rules, no scheduled changes, check against leaked lists.
- **A different password for every site**, kept in a **password manager**. Good sites store a salted, slow **hash**, never the password.
- Turn on **MFA**: SMS < authenticator app < **passkey or security key**. Typed codes can be relayed by a phishing page. Passkeys can't, because they're tied to the real address.
- "Sign in with Google" (**SSO**) makes one account a master key. **OAuth** grants apps limited access: read what you allow and remove old apps.
- The **recovery** email, phone and security questions are a back door. Keep them current and strong. Check [haveibeenpwned.com](https://haveibeenpwned.com) for leaks.
</div>

<p class="cliff">At 9 p.m. Mom's phone rang. An unknown number, but the caller ID said the name of her bank. A calm, polite voice: "Good evening, Mrs. Rahman. This is your bank's fraud department. We've stopped a suspicious $2,400 transfer from your account. To protect your money, we need to verify a few details right now. We've just sent a code to your phone. Could you read it to me?" Mom held the phone to her ear and looked across the table at Sami.</p>
