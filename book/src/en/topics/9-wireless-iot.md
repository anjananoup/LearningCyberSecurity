title: Wireless and IoT
subtitle: The Wi-Fi handshake, fake hotspots, Bluetooth and the weak spots of smart home devices
short: Wireless and IoT
from: 5
---
<div class="box sum" markdown="1">
<span class="t">Who this page is for</span>

Read [Chapter 5](05-network.html) first (router hardening, WPA2/WPA3, guest networks). You'll learn what happens when you join Wi-Fi and why the password must be long, how fake hotspots work, why WPS's eight-digit PIN falls in 11,000 tries, safe Bluetooth habits, how cameras knocked parts of the internet offline in 2016, and what the US Cyber Trust Mark is. Reading time: about 25 minutes.
</div>

Two weeks ago, packages started disappearing from porches on the Rahmans' street. Dad, who works nights at the hospital, ordered a cheap Wi-Fi camera online and mounted it above the front door. He watched a video tutorial, changed something in the router, and now he can check the porch from his phone during his break at 3 a.m.

"Pretty great, right?" Dad showed Maya the app. "The video said to 'forward a port,' so I can see it from anywhere in the world."

Maya frowned. "From anywhere in the world *you* can see it? Or *anyone* can? What's the camera's password?"

Dad paused. "It was on the sticker. `admin123`. I kept it so I wouldn't forget."

Ayaan laughed from the couch. Maya didn't. That weekend Sami came over. "Let's talk about everything in this house that's wireless or 'smart,'" she said. "These are the most neglected doors in any home."

## 1. What happens when you join Wi-Fi

Wi-Fi traffic floats through the air, so it's encrypted. But when you type the Wi-Fi password on your phone, does the password itself fly to the router? Then anyone could catch it.

"No, the password never travels through the air," Sami explained. In WPA2-Personal, the phone and router swap four short messages, called the **4-way handshake**. Roughly: both already know the password. Each one makes up a fresh random number and sends it openly to the other. Then each mixes the password with those two numbers to build a new key on its own side. If the passwords really match, both keys come out the same. To prove it, each one uses that key to make a small "seal" and sends it, and the other checks that it matches.

<figure>
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="h9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#1d4e89"/></marker><marker id="h10" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c0561f"/></marker></defs>
<rect x="30" y="15" width="140" height="44" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<text x="100" y="35" text-anchor="middle" fill="#1f2d2b" font-weight="700">Phone</text>
<text x="100" y="52" text-anchor="middle" fill="#5b6b67" font-size="11">knows the password</text>
<rect x="430" y="15" width="140" height="44" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<text x="500" y="35" text-anchor="middle" fill="#1f2d2b" font-weight="700">Router</text>
<text x="500" y="52" text-anchor="middle" fill="#5b6b67" font-size="11">knows the password</text>
<g stroke="#5b6b67" stroke-width="1.2"><line x1="100" y1="59" x2="100" y2="200"/><line x1="500" y1="59" x2="500" y2="200"/></g>
<line x1="500" y1="78" x2="102" y2="98" stroke="#1d4e89" stroke-width="2" marker-end="url(#h9)"/>
<line x1="100" y1="112" x2="498" y2="132" stroke="#c0561f" stroke-width="2" marker-end="url(#h10)"/>
<line x1="500" y1="146" x2="102" y2="166" stroke="#1d4e89" stroke-width="2" marker-end="url(#h9)"/>
<line x1="100" y1="176" x2="498" y2="196" stroke="#c0561f" stroke-width="2" marker-end="url(#h10)"/>
<g font-size="12" text-anchor="middle" fill="#1f2d2b"><text x="300" y="82">1. Router's random number</text><text x="300" y="116">2. Phone's random number + seal</text><text x="300" y="150">3. Router's seal + group key</text><text x="300" y="184">4. "Got it, all good"</text></g>
<rect x="60" y="214" width="480" height="38" rx="6" fill="#eef6f0" stroke="#2e8b57"/>
<text x="300" y="230" text-anchor="middle" font-size="12" fill="#1f2d2b">Each side builds: new key = password + number 1 + number 2</text>
<text x="300" y="246" text-anchor="middle" font-size="12" fill="#2e8b57" font-weight="700">The password itself never goes through the air</text>
</svg>
<figcaption>The WPA2-Personal 4-way handshake, simplified. The real math also mixes in the network name and both devices' hardware addresses, but the core idea is this: because both know the same secret, they can each build the same key separately.</figcaption>
</figure>

### So where's the weakness?

Jess asked a sharp question. "The two random numbers went openly, and so did the seal. What if someone records them?"

"That's exactly WPA2-Personal's weak spot." With a recorded handshake, someone can sit at their own computer and guess passwords: "If the password were `mapleridge123`, what would the seal look like?" Do the math, compare. No match? Next guess. The router never notices, because it all happens on the attacker's own machine. This is **offline guessing**, the same password-cracking trick from [Chapter 2](02-password.html).

So with WPA2, a short password or a dictionary word is dangerous. A long passphrase of four or five random words would take longer than a lifetime to guess.

**WPA3**'s new sign-in method, **SAE** *(Simultaneous Authentication of Equals)*, fixes exactly this. You can't record the handshake and guess at home: each guess means talking to the real router again, which is slow and easy to notice. The Wi-Fi Alliance introduced WPA3 in 2018 with this as its headline benefit. A long passphrase is still the right habit.

<div class="box math" markdown="1">
<span class="t">Key idea: why updates matter, the lesson of KRACK</span>

In 2017, researcher Mathy Vanhoef showed that the WPA2 handshake rules themselves had a flaw that let a nearby attacker weaken the encryption in some cases. It was named **KRACK** *(Key Reinstallation Attack)*. Changing your password didn't fix it. The fix came in **software updates** for phones, laptops and routers. The lesson is simple: even the best lock can turn out to have a flaw, and then updates are the only cure. The full story of updates is in [Chapter 8](08-device.html).
</div>

## 2. Fake hotspots and automatic joining

Sami opened the Wi-Fi list on Maya's phone. It had remembered more than thirty networks in a year: "Airport_Free_WiFi", "CoffeeHouse_Guest", "Mall-WiFi", some with no password at all.

"So what? If I've joined once, it connects automatically next time. That's convenient."

"The convenience is the trap." Phones recognize networks mainly by **name**. If someone in a food court turns on a hotspot called "Mall-WiFi" with no password, many phones that have ever joined an open network with that name may connect to it silently. That's the **evil twin** from Chapter 5, except now you didn't even tap anything.

Faking a password-protected network is harder, because the fake hotspot has to know the real password to finish the handshake. But if the coffee shop's password is written on the chalkboard, the attacker knows it too. A password posted on the wall makes it practically an open network.

<div class="box lab" markdown="1">
<span class="t">Hands-on: clean up your phone's remembered networks</span>

1. In your phone's Wi-Fi settings, open "Saved networks" or "Known networks" (the name differs by phone).
2. **Forget** networks you no longer use, especially open networks with no password.
3. For networks you keep, turn off "Auto-connect" or "Auto-join" on any open ones, if your phone offers it.
4. When you're out and don't need Wi-Fi, use mobile data instead.
</div>

## 3. WPS: the price of convenience

The back of the Rahmans' router has a button labeled "WPS." **WPS** *(Wi-Fi Protected Setup)* was made for convenience: instead of typing a long password, press a button or enter the eight-digit PIN printed on the router.

Eight digits means 10⁸, or one hundred million possibilities. Sounds safe. But in 2011, researchers showed two design flaws:

- When a PIN is wrong, the router's reply reveals **whether the first four digits were right**. So the two halves can be guessed separately.
- **The last digit is a checksum** calculated from the others. So the second half only needs three digits guessed.

Result: 10⁴ = 10,000 for the first half plus 10³ = 1,000 for the second, only **11,000** tries in total. From one hundred million down to eleven thousand! And many routers back then didn't even slow down repeated wrong guesses. US-CERT's advice was blunt: turn off WPS PIN mode.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Say a router accepts at most 10 wrong PIN tries per minute. (a) In the worst case, how long would guessing all one hundred million possibilities take? (b) How long for 11,000 tries?

<details markdown="1"><summary>Show answer</summary>

(a) 100,000,000 ÷ 10 = 10,000,000 minutes. A day has 1,440 minutes, so that's about 6,944 days, more than nineteen years.

(b) 11,000 ÷ 10 = 1,100 minutes, about **18 and a half hours**. Less than a day. (These are example numbers; real speeds vary by router.) One small design mistake can make security thousands of times weaker.
</details>
</div>

The push-button mode needs someone to physically press the button, so remote abuse is harder. Still, if you don't use WPS, turning it off completely is safest. Sami had already done that on the Rahmans' router back in Chapter 5.

## 4. Bluetooth: the nearby door

Ayaan had wireless earbuds in and a game controller in his hand. "Bluetooth only reaches a few meters. What's the danger?"

"A few meters is the seat next to you on the bus, a crowded hallway, a classroom." **Bluetooth** is short-range radio. Connecting two devices for the first time is called **pairing**. The main risks:

| Risk | What happens | What to do |
|---|---|---|
| Unknown pairing request | Someone asks to connect their device; tapping "yes" by accident gives them a way in | Never tap "Pair" for a device you don't recognize |
| Being discoverable | Your device announces its name to everyone nearby | Only stay discoverable while pairing |
| Old software flaws | Bluetooth software has had flaws that allowed break-ins from close range | Keep phones and laptops updated |
| Unwanted files | With nearby sharing open to "everyone," strangers can push photos or files | Set AirDrop or Quick Share to "Contacts only" or off |
| Unknown tracker | A small Bluetooth tracker is hidden in your bag or car | Pay attention when your phone warns about an unknown tracker moving with you |

Simple rule: **if you're not using Bluetooth, turn it off.** It saves battery too. For more on trackers and phone privacy, see [Deep dive: mobile security](t-8-mobile.html).

## 5. IoT: the smart devices at home

Cameras, smart TVs, light bulbs and plugs you control from your phone, video doorbells, smart speakers, baby monitors, even some fridges and thermostats. Ordinary things connected to the internet are called the **Internet of Things (IoT)**.

They are really small computers without a screen or keyboard. That's the problem:

- **Factory passwords:** many devices ship with `admin`/`admin` or a password printed on a sticker, and most people never change it.
- **Few updates:** cheap devices often stop getting updates after a few years, or nobody bothers to install them.
- **Unneeded open doors:** many ship with old-style remote access (like Telnet) switched on.
- **Out of sight:** when a laptop slows down, you notice. When a camera quietly does other work, nobody does.

### The problem with Dad's camera

What the video told Dad to do is called **port forwarding**. He told the router: "Anyone who knocks on this port from outside, send them straight to the camera." In other words, he told the NAT doorman from [Chapter 4](04-internet.html) to stop checking anyone at this one door.

<figure>
<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="p9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c0561f"/></marker><marker id="q9" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2e8b57"/></marker></defs>
<rect x="15" y="30" width="130" height="50" rx="8" fill="#fbe9e1" stroke="#c0561f" stroke-width="1.5"/>
<text x="80" y="52" text-anchor="middle" fill="#1f2d2b">Anyone on</text>
<text x="80" y="70" text-anchor="middle" fill="#1f2d2b">the internet</text>
<rect x="235" y="60" width="130" height="80" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<text x="300" y="92" text-anchor="middle" fill="#1f2d2b" font-weight="700">Home router</text>
<text x="300" y="114" text-anchor="middle" fill="#c0561f" font-size="12">open hole</text>
<rect x="455" y="60" width="130" height="80" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"/>
<text x="520" y="92" text-anchor="middle" fill="#1f2d2b" font-weight="700">Porch camera</text>
<text x="520" y="114" text-anchor="middle" fill="#5b6b67" font-size="12">password admin123</text>
<line x1="145" y1="60" x2="233" y2="92" stroke="#c0561f" stroke-width="2" marker-end="url(#p9)"/>
<line x1="365" y1="100" x2="453" y2="100" stroke="#c0561f" stroke-width="2" marker-end="url(#p9)"/>
<rect x="15" y="150" width="130" height="50" rx="8" fill="#eef6f0" stroke="#2e8b57" stroke-width="1.5"/>
<text x="80" y="172" text-anchor="middle" fill="#1f2d2b">Dad's phone</text>
<text x="80" y="190" text-anchor="middle" fill="#5b6b67" font-size="12">at the hospital</text>
<line x1="145" y1="170" x2="233" y2="125" stroke="#2e8b57" stroke-width="2" marker-end="url(#q9)"/>
<text x="190" y="215" text-anchor="middle" fill="#5b6b67" font-size="11">Both come in through the same hole</text>
</svg>
<figcaption>Port forwarding opened the camera to the internet. Dad gets in with his app, but anyone in the world can reach the camera's login page through the same hole. Then the only thing standing guard is `admin123`.</figcaption>
</figure>

Automated programs knock on millions of internet addresses nonstop, looking for open holes like this and trying well-known easy passwords. Nobody is hunting for Dad's camera in particular. It's just one more open door, and `admin123` is near the top of every list.

What Sami did that afternoon:

1. Deleted the port-forwarding rule on the router, and checked again that **UPnP** was off (with UPnP on, devices can open holes like this by themselves).
2. Changed the camera's password to a long passphrase and saved it in the family's password manager.
3. Updated the camera's firmware from the manufacturer's official site.
4. For viewing from the hospital, set up the manufacturer's own app and its official cloud connection, with a separate account and two-step verification. If a device doesn't offer that, the alternative is a VPN into the home network first, as in Chapter 5.
5. Moved the camera to the **IoT network** set up in Chapter 5, so that even if it were ever taken over, it couldn't reach Mom's work laptop.

<div class="box warn" markdown="1">
<span class="t">Careful: a camera is a privacy question too</span>

Sami noticed one more thing: from its angle, the porch camera could see straight into the neighbors' side window. Dad tilted it down right away. Point cameras at your own property, never into other people's windows or yards, and never put indoor cameras in bedrooms or bathrooms, including when you have guests. Recording audio can fall under wiretapping laws that differ from state to state, which is one reason many people turn the microphone off on outdoor cameras. Decide how long footage is kept and who can see it ([Chapter 14](14-risk-law.html), [Deep dive: privacy](t-12-privacy.html)).
</div>

## 6. Mirai: when cameras took down the internet

"So someone takes over a camera. Big deal," Ayaan said. "Worst case, someone watches our porch."

Sami told him the 2016 story.

That year, a piece of malware called **Mirai** started roaming the internet. Its trick was surprisingly simple. No fancy new vulnerability: it constantly searched for devices with Telnet open, mostly cameras, video recorders and home routers, then tried a short list of factory usernames and passwords (CISA's alert lists 62 pairs, like `admin`/`admin` and `root`/`root`). Huge numbers of owners had never changed them, so huge numbers of devices were taken over. Together they formed a giant **botnet**, the army of hijacked devices from Chapter 5.

Then came the DDoS attacks:

| When (2016) | Target | What happened |
|---|---|---|
| September 20 | KrebsOnSecurity, security journalist Brian Krebs's website | More than 620 gigabits per second of junk traffic, one of the largest attacks known at the time |
| Late September | French hosting company OVH | At least 1.1 terabits per second, a new record |
| October 21 | Dyn, a DNS provider for many big websites | With Dyn down, Twitter, GitHub and many popular sites wouldn't load for lots of users |

Connect that last one to Chapter 4: the sites themselves were fine, but with the address book down, nobody could find them. In late September, Mirai's source code was posted online, and many people built copies and new versions.

<div class="box math" markdown="1">
<span class="t">Key idea: the lessons of Mirai</span>

- If Dad's camera gets taken over, the damage isn't only to the Rahmans. It becomes a weapon for knocking someone else's site offline.
- One of the biggest attacks ever ran on the most ordinary mistake: **never changing the factory password.**
- CISA's advice: change all default passwords, install updates, and turn off UPnP on the router unless you need it. Mirai lived in a device's memory, so a reboot erased it, but without a password change the device was often taken over again soon.
</div>

## 7. Buying smarter: labels and standards

Dad asked the obvious question. "How was I supposed to know this camera was a bad one when I bought it?"

Until recently, you mostly couldn't. Governments are starting to change that:

- **The US Cyber Trust Mark.** The FCC, the US agency that regulates communications devices, created a voluntary label for consumer smart devices, a bit like the Energy Star label for appliances. Products that qualify would show a shield logo and a QR code linking to security details, such as how long the maker promises to provide updates. The program was announced in January 2025, but the rollout has been slow. In April 2026 the FCC picked a new organization to help run it, and as of late 2026 it was still finishing the technical requirements, so labeled products were not yet widely in stores. Check [fcc.gov/CyberTrustMark](https://www.fcc.gov/CyberTrustMark) for the current status.
- **Matter.** Matter is a smart home standard launched in 2022 by the Connectivity Standards Alliance, so that devices from different brands can work together. It includes security basics like verifying that a device is genuine before it joins your home. It's a good sign on the box, but it doesn't replace updates or good passwords.
- **Laws elsewhere.** Since 29 April 2024, the UK has required consumer connected devices to have either a unique password per device or one the user sets, so universal default passwords like `admin123` are banned there.

Until labels are common, ask before you buy: how many years of updates does the maker promise, and does the app support two-step verification?

## 8. A smart home security checklist

| What to do | Why |
|---|---|
| **Make a list** | You can't protect devices you don't know are connected |
| **Change factory passwords** | The first and cheapest defense against attacks like Mirai |
| **Check for updates** | Turn on automatic updates in the app or device settings if available |
| **Turn off what you don't use** | Remote access features, UPnP, unused app connections |
| **Avoid port forwarding** | For remote viewing, use the maker's official app (with 2FA) or a VPN |
| **Use a separate network** | Put devices on the guest or IoT network, away from laptops and phones |
| **Research before buying** | How long updates last, whether the maker responds to security reports, labels like the Cyber Trust Mark |
| **Wipe before you say goodbye** | Factory reset before selling or recycling |

<div class="box lab" markdown="1">
<span class="t">Hands-on: an inventory of your home's smart devices</span>

Only on your own home's router, with permission from whoever runs it:

1. Open the list of connected devices on your router's admin page (the Chapter 5 lab). Make a table: device name, whose it is, password changed or not, last update.
2. If there's a name you can't identify, turn devices off one at a time and see which disappears. If you still can't identify it, change the Wi-Fi password.
3. Look in the router's "Port Forwarding," "Virtual Server" or "NAT" section for any rules. For each rule ask: who set this up, and is it still needed?
4. If the router shows a UPnP list (often on a "UPnP" page), see which devices opened doors by themselves.
</div>

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

Searching the internet for other people's exposed cameras or devices and trying to log in, even with `admin`/`admin` "just to look," is unauthorized access to someone else's system. In the US that's a crime under the Computer Fraud and Abuse Act and state laws, and it's a crime in almost every other country. Watching someone else's camera footage is also a direct invasion of their privacy. The three people behind Mirai were 20 and 21 years old when they pleaded guilty in US federal court in December 2017. Learn and test only on your own devices, or with permission ([Chapter 15](15-ethical-hacking.html)). If you find a flaw in a device, report it responsibly to the manufacturer.
</div>

<quiz>
Q: In WPA2-Personal, what happens to the password when a phone joins Wi-Fi?
- The password is sent to the router in plain text
- The password is sent encoded in Base64
+ The password never goes through the air; both devices mix it with random numbers to build the same key separately
- The password is sent only the first time, then never again
Why: In the 4-way handshake, only the random numbers and proof seals travel openly. But those can be recorded and used to guess a weak password offline, so you need a long passphrase or WPA3.

Q: Why can an eight-digit WPS PIN be cracked in only 11,000 tries?
- Because the PIN only uses the digits 0 and 1
+ Because the two halves are checked separately and the last digit is a checksum
- Because every router has the same PIN
- Because the PIN travels through the air unencrypted
Why: The first four digits have 10,000 possibilities and the three remaining digits of the second half have 1,000, for 11,000 total. The fix is to turn WPS off.

Q: How did the 2016 Mirai botnet take over huge numbers of devices?
- With a newly discovered, complex vulnerability
- By sending people phishing emails
- By breaking into the factories that made the devices
+ By trying easy factory passwords on cameras and routers with Telnet open to the internet
Why: Mirai tried a list of 62 factory username and password pairs. Devices whose owners never changed the password became its victims.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Topic summary</span>

- In WPA2-Personal's **4-way handshake** the password never travels through the air, but a recorded handshake lets someone **guess a weak password offline**. Use a long passphrase. **WPA3's SAE** blocks offline guessing.
- **KRACK** (2017) showed that good locks can have flaws, and the fix is **updates**.
- Phones recognize networks by name. **Forget** old open networks and turn off auto-join. A password on the wall is practically an open network.
- A **WPS** PIN takes not one hundred million but only **11,000** tries. Turn WPS off.
- **Bluetooth**: off when not in use, no unknown pairings, not discoverable, keep updated, heed unknown-tracker alerts.
- **IoT** devices' big weaknesses are factory passwords, few updates and holes opened by **port forwarding** or UPnP. Point cameras only at your own property.
- **Mirai** (2016) hijacked cameras and routers with factory passwords and launched huge DDoS attacks on KrebsOnSecurity, OVH and the DNS provider Dyn. Your neglected device can become a weapon against others.
- The **US Cyber Trust Mark** is a voluntary FCC security label still being rolled out; **Matter** is a smart home standard with built-in device checks. Until labels are common, ask about update support before you buy.
</div>
