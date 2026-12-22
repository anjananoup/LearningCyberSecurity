title: Mobile Security and Payment Apps
subtitle: Keeping the bank in your pocket safe: permissions, sideloading, SIM swaps and stalkerware
short: Mobile security
from: 3,8
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

Best after [Chapter 3](03-phishing.html) (social engineering) and [Chapter 8](08-device.html) (app permissions, screen lock). No technical knowledge needed, just your own phone in your hand. You'll learn: how Android and iPhone keep apps apart, which permissions are the most dangerous, the risk of installing apps from outside the store, what SIM swapping and port-out fraud are and how to block them, safe habits with Venmo, Zelle and Cash App, and what to do if someone secretly installs monitoring software on your phone. About 25 minutes.
</div>

One Tuesday morning, Ayaan ran into the kitchen. "Someone in my game's Discord says there's an app that gives you free in-game currency! There's a link. Can I download it?"

Before Mom could answer, Dad walked in from his night shift at the hospital, frowning at his phone. "It's said 'SOS only' since about three in the morning. I thought it was the hospital's bad signal. But it still says it here. And I just got an email saying my password reset code was sent." (The story's details.)

Maya grabbed Mom's phone and video-called Sami. Sami listened for ten seconds. "Ayaan, don't touch that link. Uncle, call your carrier right now from Aunty's phone and tell them you didn't ask to move your number. Your number may be on someone else's SIM."

Then she added, "I'll come by tonight. Everyone bring your phone."

## A phone is a small computer, and then some

Every laptop rule applies to phones too: updates, screen lock, encryption, least privilege. But phones have three extra traits that make them juicier targets:

| Trait | Why it's a risk |
|---|---|
| **Your SIM and phone number** | Many accounts send one-time codes and password resets by text. Whoever has the number has a lot of keys. |
| **Always with you** | Phones get lost, stolen and handed to other people. |
| **A wallet in your pocket** | Payment apps, bank apps, saved cards: all on one device. |

## Android and iPhone: where the walls are

Both major mobile operating systems work on the same core idea: every app lives in its own room, called a **sandbox**. One app can't read another app's files, your contacts or the camera unless you give permission.

> "Think of a school," Sami said that evening. "Every student has their own locker. To use the gym or the office phone you need a hall pass from the office. The operating system is the office. But if you hand someone the master key to every locker yourself, what can the office do?"

| Topic | Android | iPhone (iOS) |
|---|---|---|
| Where apps come from | Mainly Google Play; a setting allows installing from elsewhere | Mainly the Apple App Store; installing from elsewhere is much more limited (laws in some regions have opened other routes) |
| App checks | Play Store review plus **Google Play Protect** scanning | App Store review |
| Updates | Google makes them, but many phones get them through the phone's maker; budget phones get fewer years | Apple sends them directly to all supported iPhones |
| Permissions | Asked when an app needs them; Settings has a "Permission manager" | Asked when an app needs them; Settings has "Privacy & Security" |

Both are secure enough **if** they're updated and you don't break the walls yourself. The three usual ways people break them: granting dangerous permissions, installing apps from outside the store, and rooting or jailbreaking.

## The permissions that are really master keys

In [Chapter 8](08-device.html) we saw that a flashlight doesn't need your contacts. But some permissions are so powerful you should learn them by name. On Android, many live under "Special app access" or a similar name in Settings.

| Permission | What it can do | Why it's dangerous |
|---|---|---|
| **Accessibility** | Read what's on screen, tap and type for you | The phone can be driven like a remote control: read your PIN, press "Send" |
| **Notification access** | Read every notification | Reads one-time codes that arrive as notifications |
| **Read SMS** | Read all texts | Steals texted codes |
| **Display over other apps** | Draw its own screen on top of another app | Shows a fake login over your real bank app |
| **Device admin** | Lock or wipe the phone, block its own removal | Makes a bad app hard to delete |
| **Install unknown apps** | Install other apps through this one | Lets a browser or chat app install APKs straight from a link |

Android banking-theft apps ask for exactly these, especially Accessibility. Newer Android versions make that harder for apps from outside the store, so scammers talk people through changing the settings themselves. One rule: **if someone on a call or in a message says "go into Settings and turn this on," stop.**

## Sideloading: Ayaan's link

That evening, Sami didn't open Ayaan's link on any phone. She only read the address. It wasn't the game's official website, just a strange domain that downloaded an `.apk` file.

Installing apps from outside Google Play or the App Store is called **sideloading**. On Android, apps come as `.apk` files. Nobody has checked an APK from outside the store. It can carry the game's logo and colors exactly, and contain anything at all.

"But it has the game's logo!" Ayaan said.

"Anyone can copy a logo. You've seen fake designer bags, right? A real company's app is always in the official store, and its updates come from the store too, never from a Discord link."

<div class="box warn" markdown="1">
<span class="t">Careful: the usual fake-app bait</span>

- "Free in-game currency / free skins / unlimited coins"
- "Your app will stop working, update from this link"
- "See who viewed your profile"
- "Install this app to track your package delivery"

Almost all of them have one thing in common: they ask you to download an APK from a link, then to turn on "Install unknown apps."
</div>

### Rooting and jailbreaking

Some people break through the limits the phone maker set, to take full control. On Android this is **rooting**; on iPhone, **jailbreaking**. It weakens the sandbox walls, can make regular security updates harder to get, and an app with root power can reach every other app's data. Many banking and payment apps refuse to run on rooted phones for exactly this reason. No rooting or jailbreaking on a phone that handles money.

## SIM swaps and port-out fraud: Dad's morning

Dad's carrier confirmed it: at 2:50 a.m., someone had moved his number to a new SIM, claiming to be him. The carrier reversed it within the hour. The thief had already asked Dad's email for a texted reset code, but his email also required an authenticator app, so the thief got nowhere. Sami drew the picture.

<figure>
<svg viewBox="0 0 600 270" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="m8" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6b67"/></marker></defs>
<rect x="15" y="20" width="170" height="80" rx="8" fill="#f3effa" stroke="#7b5cc4"/>
<text x="100" y="45" text-anchor="middle" fill="#7b5cc4" font-weight="700">1. Gather info</text>
<text x="100" y="67" text-anchor="middle" fill="#1f2d2b">Name, number, address</text>
<text x="100" y="87" text-anchor="middle" fill="#5b6b67">Social media, leaks</text>
<rect x="215" y="20" width="170" height="80" rx="8" fill="#fff6e8" stroke="#c0561f"/>
<text x="300" y="45" text-anchor="middle" fill="#c0561f" font-weight="700">2. Move the number</text>
<text x="300" y="67" text-anchor="middle" fill="#1f2d2b">Pose as you to the</text>
<text x="300" y="87" text-anchor="middle" fill="#1f2d2b">carrier: SIM or port</text>
<rect x="415" y="20" width="170" height="80" rx="8" fill="#fff6e8" stroke="#c0561f"/>
<text x="500" y="45" text-anchor="middle" fill="#c0561f" font-weight="700">3. Your SIM dies</text>
<text x="500" y="67" text-anchor="middle" fill="#1f2d2b">Dad's phone suddenly</text>
<text x="500" y="87" text-anchor="middle" fill="#1f2d2b">says "SOS only"</text>
<rect x="215" y="150" width="370" height="80" rx="8" fill="#fff6e8" stroke="#c0561f"/>
<text x="400" y="177" text-anchor="middle" fill="#c0561f" font-weight="700">4. Your codes go to the thief</text>
<text x="400" y="200" text-anchor="middle" fill="#1f2d2b">"Forgot password" → texted code → account taken</text>
<text x="400" y="220" text-anchor="middle" fill="#5b6b67">Email, social media, payment apps, bank</text>
<rect x="15" y="150" width="170" height="80" rx="8" fill="#e8eef7" stroke="#1d4e89"/>
<text x="100" y="177" text-anchor="middle" fill="#1d4e89" font-weight="700">Moment to stop it</text>
<text x="100" y="200" text-anchor="middle" fill="#1f2d2b">Service gone for no</text>
<text x="100" y="220" text-anchor="middle" fill="#1f2d2b">reason? Call carrier</text>
<line x1="185" y1="60" x2="213" y2="60" stroke="#5b6b67" stroke-width="2" marker-end="url(#m8)"/>
<line x1="385" y1="60" x2="413" y2="60" stroke="#5b6b67" stroke-width="2" marker-end="url(#m8)"/>
<line x1="500" y1="100" x2="500" y2="148" stroke="#5b6b67" stroke-width="2" marker-end="url(#m8)"/>
<line x1="215" y1="190" x2="187" y2="190" stroke="#1d4e89" stroke-width="2" stroke-dasharray="5 3" marker-end="url(#m8)"/>
<text x="300" y="258" text-anchor="middle" fill="#5b6b67">Dad blamed bad signal, and those few hours are what a thief needs</text>
</svg>
<figcaption>How a SIM swap works. Once the thief has your number, every code sent by text goes to their phone.</figcaption>
</figure>

In a **SIM swap**, an attacker convinces your mobile carrier to move your number onto a SIM they control, using stolen personal details, fake ID or an inside helper. **Port-out fraud** is the cousin: they move your number to a different carrier. Either way, your SIM goes dead, and every call and text to your number, including one-time codes, now goes to the thief.

That's why in [Chapter 2](02-password.html) Sami said a texted code is far better than nothing, but not the strongest kind. An authenticator app, a passkey or a security key doesn't depend on your phone number. In the US, the FCC adopted rules in November 2023 requiring wireless carriers to use secure ways to verify a customer before moving a number to a new device or carrier, and to notify customers when a SIM change or port-out is requested. That helps, but your own settings matter too.

| To block a SIM swap | Why |
|---|---|
| Add a PIN or password to your carrier account, and turn on your carrier's number lock or port-out protection if it offers one | The thief now needs something not found on social media |
| Use an authenticator app, passkey or security key on important accounts, email first | Losing your number doesn't hand over your codes |
| Don't post your full name, birthday, address and phone number publicly | Those are the raw materials for pretending to be you |
| If your phone suddenly loses service for no reason, especially when others nearby have signal, call your carrier from another phone right away | Every minute counts |
| Take any carrier text or email about a "SIM change" or "port request" you didn't make seriously | It's often the first warning |

If it happens, the FTC's advice is to contact your carrier immediately to get your number back, then change your account passwords, check your bank and card accounts for anything unusual, and visit IdentityTheft.gov if personal numbers may be exposed.

## Payment apps: Venmo, Zelle and Cash App habits

The robotics team takes T-shirt money through Venmo, Mom gets paid by Zelle, and Ayaan's friends use Cash App. Payment apps are great, and scammers love them for the same reason: money moves fast. The FTC puts it simply: sending money through a payment app is like sending cash, and it's very hard to get back.

<div class="box math" markdown="1">
<span class="t">Key idea: the golden rules of payment apps</span>

**Your login, PIN and one-time codes are yours alone.** No real support agent, bank, police officer or company needs them. Your bank will never contact you to tell you to transfer money.

**Know exactly who you're paying.** If someone pressures you to pay right now, or only by payment app, gift card, crypto or wire, stop. Hang up and contact the person or company yourself, at a number you know is real.
</div>

| Common scam | What happens | What to do |
|---|---|---|
| **"I sent it by accident"** | A stranger "accidentally" sends you money, then asks you to send it back | Don't send it back yourself. The original payment may come from a stolen card and get reversed, while your payment is gone. Tell them to contact the app's support. |
| **Fake "payment received" message** | An email or text says you've been paid, so please ship the item | Check the balance inside the app, not in a message. Messages can be faked. |
| **The look-alike account** | A fake `@mapleridgebots` account with a slightly different handle asks parents to pay | Post your official handle and QR code from your real accounts; check the handle and photo before paying. |
| **"Your bank's fraud department"** | A caller says your account is hacked and you must Zelle money to a "safe account" ([Chapter 3](03-phishing.html)) | Hang up. Call the number on your card. |
| **Prize or money-flipping** | "You won! Pay a small fee to claim it," or "Send $100, get $1,000 back" | You can't win a contest you never entered, and nobody multiplies your money. |

A few more everyday habits:

- Turn on multi-factor authentication or a PIN inside the payment app.
- Set payments to private in your app's privacy settings, so strangers can't read who you pay.
- Look at the recipient's name, photo and handle before tapping "Pay"; when you send to someone new, a tiny test payment first is cheap insurance.
- Keep the team's or business's payment account separate from your personal one.

If you sent money to a scammer, contact the payment app's support right away (through the app itself, not a number from a search ad), and report it at [ReportFraud.ftc.gov](https://reportfraud.ftc.gov/).

<div class="box local" markdown="1">
<span class="t">Outside the US</span>

Most countries have their own popular payment apps, a cybercrime reporting portal and a police cyber unit; look them up on your government's official website. (Readers in Bangladesh: switch to the Bangla version for bKash and Nagad safety tips and local help lines.)
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Jess gets a Venmo notification: "@sunny-days-22 paid you $200." A minute later, a message: "OMG I sent that to the wrong person, it was my rent!! Please send it back, I'm begging you." Jess feels terrible for them. What should she do, and which tricks is this scam using?

<details markdown="1"><summary>Show answer</summary>

First, open the app itself (not the notification or a message) and check whether the money really arrived. Even if it did, she shouldn't send it back herself. If the $200 came from a stolen card, it can be pulled back later, and the money Jess sent would be gone for good. She should tell the sender to contact Venmo support, and contact support herself.

The tricks: **sympathy and the urge to help** (rent, begging), **urgency** (right now), and **fake proof** (a payment that may not stick). Almost every element of [Chapter 3](03-phishing.html) in one message.
</details>
</div>

## If your phone is lost: the mobile extras

The full plan is in [Chapter 8](08-device.html). Three phone extras:

- **Write down your IMEI now.** It's your phone's own ID number: dial `*#06#` or check the box. Police reports use it, and carriers can block a stolen phone by it.
- **Suspend your line and lock your money apps first.** Keep your carrier's and bank's numbers on paper, because a lost phone takes its contacts with it.
- **Turn on the theft tools beforehand.** Find My Device (Android) or Find My (iPhone) can locate, lock or erase the phone; Theft Detection Lock (Android) and Stolen Device Protection (iPhone) add extra locks if the phone is snatched, or if a thief who saw your passcode tries to change important settings.

## Stalkerware: when the watcher is someone you know

At the end, Sami lowered her voice. "Not every danger comes from a stranger."

**Stalkerware** is an app installed secretly on someone's phone to send their messages, calls, location, photos and more to someone else. It's often installed by someone close: a partner, an ex, a family member, anyone who had the phone in their hands for a few minutes. It's sometimes sold as "family monitoring" or a "phone tracker." Secretly installing monitoring software on someone else's phone is a serious invasion of privacy, and in many places a crime.

| Possible sign | Keep in mind |
|---|---|
| Someone knows things that were only in your messages or your location | The biggest signal |
| An unknown app, especially with a hidden icon or a bland name like "System Service" or "Sync" | Much stalkerware hides itself |
| Unknown apps under Accessibility, Notification access or Device admin | The master-key list above |
| Battery draining fast, data use up, phone hot | These have plenty of innocent causes too; alone they prove nothing |
| An unknown device on your Google or Apple account, or location sharing you didn't turn on | Tracking can happen through accounts, not just apps |

Not every tracker is an app. Small Bluetooth item trackers can be slipped into a bag, so iPhones and Android phones can now warn you when an unknown tracker seems to be moving with you. Location-sharing features in maps, family and social apps are fine when you chose them, and worth checking when you didn't.

<div class="box warn" markdown="1">
<span class="t">Careful: your safety comes first</span>

If you suspect stalkerware, deleting it right away isn't always the safest move. The person who installed it may notice, and if that person is close to you and dangerous, things could get worse. The FTC advises getting support before making changes, and not using the possibly monitored phone to ask for help.

So first talk to a trusted adult, from another device if you can. Write down what's happening and save evidence (screenshots, dates). In the US, the National Domestic Violence Hotline can help with a safety plan: call 1-800-799-7233, text START to 88788, or chat at [thehotline.org](https://www.thehotline.org/). If you're in immediate danger, call 911. iPhones have **Safety Check**, which shows and stops what you're sharing and with whom; your Google account shows "Your devices" and location sharing. A factory reset and new passwords set from another device often fix the problem, but choose the timing with your safety in mind.
</div>

<div class="box local" markdown="1">
<span class="t">Outside the US</span>

Most countries have domestic-violence and cybercrime help lines and police cyber units; look them up on your government's official website. (Readers in Bangladesh: switch to the Bangla version for local help lines.)
</div>

Jess, who had come over to see the robot footage, was quiet for a while. Then she said, "I think this might be happening to a friend of mine. I'm going to show her this page."

<div class="box lab" markdown="1">
<span class="t">Hands-on: check your phone's master keys (15 minutes)</span>

Only on your own phone. On Android, menu names vary by maker; typing the name into the Settings search bar is easiest.

1. **Accessibility:** Settings, Accessibility. Under "Installed apps" or "Downloaded apps", which apps are turned on? Turn off any you don't recognize or need.

2. **Notification access, Device admin, Install unknown apps:** search Settings for "Special app access" and check all three lists. If your browser, a chat app or a file manager has "Install unknown apps", turn it off.

3. **Play Protect:** Play Store, profile picture, Play Protect. Make sure it's on and run a scan.

4. **iPhone:** Settings, Privacy & Security, and look through each permission. If you have Safety Check, open it and see what you're sharing.

5. **Carrier and IMEI:** check your carrier's app or website for an account PIN and a number lock or port-out protection. Dial `*#06#` and write the IMEI on paper.
</div>

Before bed, Ayaan deleted the "Free Skins Generator", two game mods and a "cashback" app from his phone. Dad set up a carrier account PIN and turned on the number lock. Mom smiled. "We don't let just anyone into the house. Same rule for the phone."

<quiz>
Q: Your phone suddenly shows "SOS only" for no reason, while other people nearby on the same carrier have signal. What's the smartest move?
- Wait until tomorrow, it's probably the tower
+ Call your carrier right away from another phone and check your important accounts, because it may be a SIM swap
- Factory reset the phone
- Buy a new phone
Why: When a thief activates a new SIM with your number, your SIM stops working. The faster you tell the carrier, the less time the thief has.

Q: Which permission lets an app read what's on your screen and tap buttons for you?
- Camera
- Location
+ Accessibility
- Internet
Why: Accessibility was made for assistive technology, but a malicious app can use it to control nearly the whole phone. Much banking malware asks for it.

Q: A stranger sends you $200 on a payment app, then messages that it was a mistake and begs you to send it back. What's the best first step?
+ Check the app itself to see if the money really arrived, and tell them to contact the app's support instead of sending it back yourself
- Send it back right away, keeping someone else's money is wrong
- Give them your login so they can take it back themselves
- Delete the message
Why: The original payment may be from a stolen card and get reversed later, leaving you out the money you sent. Let the app handle returns, and never share your login.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- Android and iPhone keep apps apart in **sandboxes**. That protection holds if the phone is **updated** and you don't break the walls yourself.
- Master-key permissions: **Accessibility**, notification access, SMS, display over other apps, device admin, install unknown apps. If someone says "go into Settings and turn this on," stop.
- **Sideloading** (an APK from a link) and **rooting or jailbreaking** break the walls. Real apps and their updates come only from the official store.
- In a **SIM swap** or **port-out**, your number and codes go to the thief. Add a carrier PIN and number lock, use authenticator apps or passkeys, and call your carrier fast if service vanishes.
- **Payment apps are like cash.** Never share logins or codes, know who you're paying, check balances in the app, and don't send back "accidental" payments yourself. Report scams to the app and ReportFraud.ftc.gov.
- Lost phone: suspend the line, lock payment apps, use Find My, keep your IMEI on paper.
- **Stalkerware** is often installed by someone you know. Safety first: talk to a trusted adult or a hotline, from another device, before you act.
</div>
