title: Securing Your Network
subtitle: The front door, the bouncer and a separate room for guests
short: Network Security
---
The next Saturday morning, the yellow sticky note is gone from the fridge. Mom tore it off the moment Sami left. "It's been there for three years," she says, pouring coffee. "The plumber saw it. The piano teacher saw it. Half of Ayaan's friends probably have it memorized."

Sami has the router's settings page open on her laptop. "Taking the note down is a good start, but it doesn't undo anything. Every phone that ever joined with that password still remembers it. Look." On the screen is the router's list of connected devices: MOM-WORK-LAPTOP, Maya's phone, Dad's phone, Ayaan's game console, the smart doorbell, the smart speaker in the kitchen, the living-room TV. And four names nobody recognizes: `android-7f3a`, `DESKTOP-K29Q`, `Pixel-Guest` and `unknown`.

Mom puts the coffee pot down. "Who are they?"

Ayaan suddenly finds his cereal very interesting. "Maybe... Ethan and Noah. From the sleepover. I gave them the Wi-Fi."

"Could be," Sami says. "Or a neighbor. Or someone else. The problem is that right now they're all in the same room as your work laptop, client files and all. And the key to that room, the router's admin password, was admin. Anyone on the Wi-Fi could have changed the router's settings."

"Changed them to do what?" Mom asks.

"For example, change the DNS setting, the contacts list, to point at a resolver they control. Then you type your bank's correct address and land on their fake page instead. That's the danger I mentioned last Sunday."

Mom sits down. "Okay. Where do we start?"

"With the front door."

## The router: your home's front door

As we saw in the last chapter, that little box is a router, a switch, the Wi-Fi, NAT and a firewall all in one. It's the only way out for every device in the house. Whoever controls that box controls the whole home network. So strengthening the router, called **hardening**, is the first job of network security.

| Task | Why | At the Rahman house |
|---|---|---|
| Change the admin password | Factory passwords (admin/admin) are published all over the internet | A long passphrase, saved in the password manager |
| Update the firmware | The software inside the router is called **firmware**. Old firmware has known holes | Check "Firmware update" in settings, turn on automatic updates if offered |
| Replace it if it's end-of-life | When the maker stops releasing updates, holes never get fixed | Check the model's support page; old routers get replaced |
| Turn off WPS | This push-button or 8-digit-PIN way to connect can be cracked by guessing the PIN | Off |
| Turn off remote management | If it's on, anyone on the internet can try to open the router's admin page | Off; admin page only from inside the house |
| Turn off UPnP unless needed | It lets devices inside open doors to the outside on their own | Off (turn on only if a specific game truly needs it) |
| Check the DNS setting | If someone changed it, every device uses a fake contacts list | The ISP's own or a well-known, trusted resolver |
| Review the device list | An unknown device means someone knows the password | Once a month |

The end-of-life point is not theoretical. In May 2025 the FBI warned that criminals were taking over old routers that no longer get security updates and quietly using them as hiding spots, routing their own crimes through ordinary people's home connections. The FBI's advice: replace unsupported routers, install firmware updates, turn off remote management and use a long, unique admin password.

If you want to know more about WPS and how Wi-Fi works inside, read [Deep dive: wireless and IoT](t-9-wireless-iot.html).

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

Only do this on your own home router, or sitting next to the person who owns it.

1. Run `ipconfig` from the last chapter and look for `Default Gateway`, usually `192.168.0.1` or `192.168.1.1`. The address is also printed on the router's label.
2. Type that address into your browser to open the admin page. If you don't know the password, ask whoever set up the internet at home, or your ISP.
3. Look for: the list of connected devices (often called "DHCP clients" or "Attached devices"), the Wi-Fi security type, WPS, remote management and the firmware version.
4. Before changing anything, take screenshots so you can go back if something goes wrong. If you change the admin password, save the new one somewhere safe right away.

Menu names differ by router model. If you can't find something, search for the model number on the manufacturer's own website.
</div>

## The Wi-Fi lock: from WEP to WPA3

To get onto a wired network, you have to walk into the house and plug in a cable. But Wi-Fi is radio. It goes through walls and out to the street. Someone parked outside the Rahman house can pick up their Wi-Fi. That's why every Wi-Fi packet floating through the air is encrypted, and why you need a password to join. The lock has had several generations:

| Type | Status | Use it? |
|---|---|---|
| **WEP** | The oldest. Serious design flaws; can be broken quickly | Never |
| **WPA** (TKIP) | A rushed patch to replace WEP; now weak and retired | No |
| **WPA2** (AES) | The standard for many years. Still good with a long, unique password | Yes, if WPA3 isn't available |
| **WPA3** | Announced by the Wi-Fi Alliance in June 2018. Much stronger against password guessing | Yes, whenever possible |

The Rahmans' router offers a mixed option called "WPA2/WPA3." Sami picks it: newer phones and laptops will connect with WPA3, while the older smart speaker can still use WPA2.

"The lock is better now," Mom says. "But what if everyone knows the key?"

"Exactly. WPA2's biggest weakness isn't the lock, it's the key. With a short, simple password, someone nearby can record a few moments of a device connecting, then go home and test billions of guesses against that recording on their own computer. With a long passphrase, those guesses never finish." WPA3's new way of connecting, called **SAE**, was designed to make that kind of offline guessing much harder, but a long password still matters. It's the lesson from Chapter 2 again: length is strength.

Two popular tricks give a false sense of safety. **Hiding the network name** doesn't hide the network; devices still announce it when they connect, and free tools reveal it. **MAC address filtering** (allowing only listed devices) is easy to fool, because a device's hardware address can be copied. Neither replaces WPA3 and a strong password.

The new Wi-Fi password is a passphrase of four or five random words strung together. Only the family knows it, and it's in the password manager, not on the fridge.

## A separate room for guests: segmentation

"So how do Ayaan's friends play online when they come over?" Mom asks. That's a parenting question as much as a tech question.

Sami smiles. "When guests come over, do you give them the key to your bedroom closet? No, they sit in the living room. Networks work the same way. We'll turn on a **guest network** on the router. Guests get internet, but they can't even see your work laptop."

Dividing a network into separate rooms like this is called **network segmentation**. The goal is simple: if a thief gets into one room, they can't walk into the others. Think of a ship's hull divided into watertight compartments: if one floods, the ship doesn't sink.

<figure>
<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<rect x="245" y="15" width="110" height="40" rx="8" fill="#fff" stroke="#5b6b67" stroke-width="1.5"/>
<text x="300" y="40" text-anchor="middle" fill="#1f2d2b">Internet</text>
<rect x="225" y="85" width="150" height="46" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="300" y="106" text-anchor="middle" fill="#1f2d2b" font-weight="700">Router</text>
<text x="300" y="123" text-anchor="middle" fill="#5b6b67" font-size="12">with firewall</text>
<line x1="300" y1="55" x2="300" y2="83" stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a5)"/>
<g stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a5)"><line x1="250" y1="131" x2="110" y2="168"/><line x1="300" y1="131" x2="300" y2="168"/><line x1="350" y1="131" x2="490" y2="168"/></g>
<rect x="15" y="170" width="180" height="85" rx="8" fill="#eef6f0" stroke="#2e8b57" stroke-width="1.5"/>
<rect x="210" y="170" width="180" height="85" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<rect x="405" y="170" width="180" height="85" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"/>
<g text-anchor="middle" font-size="12" fill="#1f2d2b"><text x="105" y="192" font-weight="700">Main network</text><text x="105" y="214">Mom's work laptop</text><text x="105" y="234">family phones</text><text x="300" y="192" font-weight="700">Guest network</text><text x="300" y="214">visitors' phones</text><text x="300" y="234">internet only</text><text x="495" y="192" font-weight="700">Device network</text><text x="495" y="214">doorbell, speaker, TV</text><text x="495" y="234">Ayaan's console</text></g>
<g stroke="#c0561f" stroke-width="3" stroke-dasharray="6 4"><line x1="202" y1="165" x2="202" y2="262"/><line x1="397" y1="165" x2="397" y2="262"/></g>
<text x="300" y="272" text-anchor="middle" fill="#c0561f" font-size="11">Red dashes: no crossing from one room to another</text>
</svg>
<figcaption>The Rahmans' new layout. Everyone reaches the internet through the same router, but the three rooms can't see each other. Even if a guest's phone has malware, it can't reach Mom's work laptop.</figcaption>
</figure>

The router had a guest network option with a setting like "Allow guests to see each other and access my local network," which Sami left switched off. Turning on the guest network created a new Wi-Fi name with its own password. That password can go on a card by the door for visitors, because it only opens the living room. Sami sets a reminder to change it every few months.

The smart doorbell, the speaker, the TV and the game console go into their own room. Smart gadgets, often called **IoT** (Internet of Things) devices, frequently have the weakest security in the house and get updates rarely. There's more on them in [Deep dive: wireless and IoT](t-9-wireless-iot.html). If your home router only offers two rooms, use two: your own trusted devices in one, everything else on guest. Larger offices do this much more finely, with a technique called **VLANs**: accounting, guests, servers and cameras each in their own room.

## The firewall: a bouncer with a list

"Who guards those red lines between the rooms?" Ayaan asks.

"The **firewall**. Think of a bouncer at the door with a list of rules. Every time a packet shows up, the bouncer checks: where it's from, where it's going, which port. Then, by the list, either lets it in (allow) or turns it away (deny)."

Sami writes a simple list for the house:

| # | Direction | From | To | Port | Decision |
|---|---|---|---|---|---|
| 1 | Outgoing | Any device in the house | Internet | `80`, `443`, `53` | Allow |
| 2 | Incoming | Guest network | Main network | Any | Deny |
| 3 | Incoming | Internet | Mom's work laptop | `3389` (remote control) | Deny |
| Last | Incoming | Anywhere | Anywhere | Any | Deny |

The bouncer reads the list from top to bottom and follows the first rule that matches. And the last line is the most important: **"everyone else, denied."** This is called **default deny**. If you're not on the list, you don't get in. The opposite approach, "everyone gets in except the people on this list," is never safe, because nobody knows every burglar's name in advance.

### The bouncer's notebook: stateful firewalls

Maya spots a puzzle. "The last rule blocks everything from outside. So when I open Instagram, how does Instagram's reply get in? That's coming from outside too."

"Great question. Modern firewalls keep a notebook. When you send a request to Instagram, the bouncer writes down: 'Maya called Instagram.' When the reply comes, the bouncer checks the notebook: yes, this is an invited guest, let it in. But if someone shows up on their own and knocks, with no entry in the notebook, they get turned away."

A firewall that keeps track of every ongoing conversation like this is called a **stateful firewall**. Almost every home router and computer firewall works this way.

### Two places, two bouncers

| Type | Where it sits | What it blocks |
|---|---|---|
| **Network firewall** | In the router or a separate device, at the door of the whole house | Unwanted packets coming into the network from outside |
| **Host firewall** | Inside each computer, such as Windows Defender Firewall | Packets coming into that computer, even from other devices on the same network |

Keep both. Remember **defense in depth** from Chapter 1: even with a guard at the gate, you still lock the closet.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

On your own Windows computer:

1. Open "Windows Security" from the Start menu, then "Firewall & network protection." Check that the firewall is on for all three profiles (Domain, Private and Public).
2. When you join a new Wi-Fi network, Windows lets you mark it as **Private** or **Public**. Anywhere other than your own home (coffee shop, airport, hotel, school library), choose **Public**. On Public, Windows hides your computer from other devices and turns off file sharing.
3. If an app you don't recognize asks, the first time it runs, "Allow this app on the network?", don't allow it.
</div>

## DNS filtering: a contacts list that refuses bad numbers

"One more layer," Sami says. "Remember the contacts list from last week? What if it simply refused to give out the numbers of known scam sites?"

That's **DNS filtering**. You point the router (or a single device) at a resolver that keeps a list of known malicious domains: phishing pages, malware servers, scam shops. When a device asks for one of those names, the resolver doesn't answer with the real address, so the connection never starts. Several well-known public resolvers offer a free version that blocks malware and phishing, and some also offer a family version that blocks adult content.

For the Rahmans, Sami sets the router's DNS to a malware-blocking resolver, and Mom chooses a family-filter option for the device network, where Ayaan's console lives.

| DNS filtering is good at | DNS filtering can't |
|---|---|
| Stopping clicks on known bad links for every device at once, even the doorbell | Block a brand-new scam site that isn't on the list yet |
| Being simple: one setting on the router | Stop an app or browser that uses its own encrypted DNS (DoH) and skips the router |
| Adding a family filter without installing anything | Replace updates, strong passwords and common sense |

It's one more lock, not a magic shield. That's the whole idea of defense in depth.

## The thief in the middle: public Wi-Fi and man-in-the-middle

That afternoon, Maya and Jess walk to Ridge Grounds, the coffee shop near school, to work on the fundraiser site. Maya opens her laptop and sees two networks: `RidgeGrounds_Guest` and `RidgeGrounds-Free-WiFi`.

"Which one?" Jess asks.

Maya remembers what Sami said this morning: in the last chapter we saw that packets pass through many hands. The very first hand is the Wi-Fi you join. What if that hand belongs to a thief?

That attack is called **man-in-the-middle** (MitM). The attacker sits between you and the internet. Your packets go to them first; they read them, change them if they want, then pass them on to the real destination. You notice nothing, because everything seems to work fine.

<figure>
<svg viewBox="0 0 600 210" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="b5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker><marker id="c5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#c0561f"/></marker></defs>
<rect x="20" y="40" width="130" height="50" rx="8" fill="#fff6e8" stroke="#1d4e89" stroke-width="1.5"/>
<text x="85" y="70" text-anchor="middle" fill="#1f2d2b">Maya's laptop</text>
<rect x="450" y="40" width="130" height="50" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<text x="515" y="70" text-anchor="middle" fill="#1f2d2b">Café's router</text>
<line x1="150" y1="58" x2="448" y2="58" stroke="#5b6b67" stroke-width="1.5" stroke-dasharray="5 4" marker-end="url(#b5)"/>
<text x="300" y="48" text-anchor="middle" fill="#5b6b67" font-size="12">The path it should take</text>
<rect x="215" y="130" width="170" height="54" rx="8" fill="#fbe9e1" stroke="#c0561f" stroke-width="2"/>
<text x="300" y="153" text-anchor="middle" fill="#1f2d2b" font-weight="700">Thief in the middle</text>
<text x="300" y="172" text-anchor="middle" fill="#5b6b67" font-size="12">reads, edits, forwards</text>
<g stroke="#c0561f" stroke-width="2" marker-end="url(#c5)"><line x1="120" y1="90" x2="218" y2="138"/><line x1="382" y1="138" x2="480" y2="90"/></g>
<g fill="#c0561f" font-size="12"><text x="40" y="128">"I'm the router"</text><text x="430" y="128">"I'm Maya"</text></g>
</svg>
<figcaption>Man-in-the-middle. The laptop thinks it's talking to the router, and the router thinks it's talking to the laptop. In fact every word passes through the person in the middle.</figcaption>
</figure>

There are a few well-known ways to get into the middle. You only need the idea of how they work, so you can recognize and block them.

**Fake hotspot, or evil twin**: someone opens a hotspot from a laptop or a small gadget, named to look exactly like the real one, such as "RidgeGrounds-Free-WiFi." If Maya's laptop joins it, the thief *is* her router.

**ARP spoofing**: inside a local network, devices find each other with a very trusting rule. A device shouts, "Who is `192.168.1.1`? What's your hardware address?" and believes whoever answers. That rule is called ARP, and it has no verification. So a thief on the same Wi-Fi can answer, "I'm `192.168.1.1`."

**DNS spoofing**: the contacts-list danger from the last chapter. The thief in the middle sends fake answers to DNS questions, and people type the right name but land on the wrong site.

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

These techniques are described here only so you can recognize and stop them. Setting up fake hotspots, ARP or DNS spoofing someone else's network, or capturing other people's traffic **without permission is illegal**. In the US, both computer-intrusion laws and laws against intercepting other people's communications apply, and almost every other country has similar laws. "I was only looking" is not a defense, and being under 18 doesn't make it legal. If you want to learn, use a separate lab built from your own devices, or a platform made for practice ([Chapter 15](15-ethical-hacking.html)).
</div>

### So how do you stay safe?

Jess frowns. "So we should never use free Wi-Fi?"

"Not fear. Habits," Maya says, counting off what Sami taught her that morning:

- **HTTPS or nothing.** Even if a thief in the middle grabs HTTPS packets, they can't read what's inside; they only see a locked box. And if the browser ever warns "Your connection is not private" or shows a certificate problem, **never click "proceed anyway" on public Wi-Fi.** That warning is the biggest sign of a thief in the middle. (Why, in Chapter 7.)
- **Money on cellular data.** Do banking, Venmo and important logins on your own cellular data or a hotspot from your phone, not on public Wi-Fi.
- **Confirm the hotspot name.** Ask the staff for the exact network name. If you see two nearly identical names, be suspicious.
- **Be careful if the Wi-Fi asks for passwords.** Many free networks open a sign-in page when you join. If that page asks for your Instagram or Google password, it's phishing.
- **Forget it when you're done.** In your device's settings, "Forget" the public network, so you don't automatically join a fake one with the same name later. Many phones also use a private, randomized hardware address for each network, which makes you harder to track from place to place; leave that on.

The barista confirms it: the real network is `RidgeGrounds_Guest`. The other one isn't theirs. Maya joins the right one and still does nothing involving money.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

On a robotics trip to a competition, Jess's hotel has "Hotel_Free_WiFi." When she joins, a page opens: "Log in with Instagram to get free internet," with a form that looks just like Instagram's. What should Jess do, and why?

<details markdown="1"><summary>Show answer</summary>

Type nothing into the form, disconnect from the network and "Forget" it. This could be an evil twin and phishing at the same time: whoever runs the hotspot also built that page, so whatever the address bar shows can't be trusted. Chapter 3's rule applies: type passwords only on the real site you went to yourself, in the real app, or through a known channel. If she needs internet, she can use her own cellular data or ask the front desk for the real network name.
</details>
</div>

## VPN: traveling through a tunnel

Back home, Ayaan has an idea. "My friend told me about a free VPN app. If I turn it on, nobody can see anything, right?"

"Partly right, and partly dangerously wrong," Sami says. A **VPN** (Virtual Private Network) builds an encrypted tunnel between your device and a VPN server. All your packets travel through that tunnel to the VPN server, and from there out to the rest of the internet.

<figure>
<svg viewBox="0 0 600 150" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<rect x="15" y="60" width="110" height="46" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<text x="70" y="88" text-anchor="middle" fill="#1f2d2b">Your phone</text>
<rect x="160" y="30" width="110" height="106" rx="8" fill="#fff" stroke="#5b6b67" stroke-dasharray="4 3"/>
<text x="215" y="50" text-anchor="middle" fill="#5b6b67" font-size="12">Café Wi-Fi</text>
<text x="215" y="125" text-anchor="middle" fill="#5b6b67" font-size="12">and ISP</text>
<rect x="125" y="72" width="215" height="22" rx="11" fill="#e8eef7" stroke="#1d4e89" stroke-width="2"/>
<text x="232" y="88" text-anchor="middle" fill="#1d4e89" font-size="12">encrypted tunnel</text>
<rect x="340" y="60" width="110" height="46" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<text x="395" y="88" text-anchor="middle" fill="#1f2d2b">VPN server</text>
<line x1="450" y1="83" x2="490" y2="83" stroke="#5b6b67" stroke-width="1.5"/>
<rect x="490" y="60" width="100" height="46" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"/>
<text x="540" y="88" text-anchor="middle" fill="#1f2d2b">Website</text>
</svg>
<figcaption>The VPN tunnel. You're hidden from the Wi-Fi and ISP in the middle, but now your trust rests on the VPN company.</figcaption>
</figure>

| What a VPN does | What a VPN doesn't do |
|---|---|
| Hides your packets from the café or hotel Wi-Fi owner and from a thief in the middle | Stop phishing. Type your password into a fake page, and the tunnel delivers it to the thief |
| Keeps your ISP from seeing which sites you visit | Stop malware |
| Gives employees a safe way into the office network from home | Make you anonymous. Log in to a site and the site knows exactly who you are |
| Websites see the VPN server's address, not yours | Hide anything from the VPN company itself. If it's dishonest, things get worse |

"Ever wonder how a free VPN pays its bills?" Sami asks Ayaan. "Servers cost money. Some show ads, some sell your browsing data, and some free VPN apps have been found to contain malware. If you use a VPN, pick a well-known service with a good reputation, or at work, the one your employer provides."

There's one real job for a VPN-style tunnel in this house. Mom sometimes wants to reach files on her work laptop while she's at a client's office. The worst possible way would be to open the laptop's remote-control door (`3389`) straight to the internet. The safer way is to go through a secure tunnel or a remote-access service that requires strong sign-in with MFA, and only then reach the laptop. Sami checks the router's port-forwarding page: empty. Good. "Remote-support apps that connect out to their own company's cloud won't show up here, though," she adds. "That's a question about the laptop itself, for another day."

## Zero Trust: never trust, always verify

"Here's the bigger idea behind everything today," Sami says. "The old way of thinking was a castle with a moat: everything inside the walls is trusted, everything outside isn't. The problem? Today we just found four strangers inside the walls."

**Zero Trust** flips that. Being on the network doesn't make you trusted. Every request to reach something valuable has to prove itself each time: who you are (strong sign-in, ideally phishing-resistant MFA from Chapter 2), whether your device is healthy (updated, protected), and whether you actually need that thing (least privilege). NIST describes the approach in a publication called SP 800-207, *Zero Trust Architecture*, published in 2020.

| Castle-and-moat thinking | Zero Trust thinking |
|---|---|
| "You know the Wi-Fi password, so you're one of us." | "Knowing the Wi-Fi password gets you internet, nothing more." |
| One big wall at the edge | Checks at every door: identity, device, need |
| Once inside, you can wander anywhere | Each person and device gets only what it needs |

You don't need enterprise software to use the idea at home. Mom's client files shouldn't be protected only by "you're on our Wi-Fi." Her accounts need MFA, her laptop needs its own sign-in and its own firewall, and the family shouldn't share her work account. Big companies build Zero Trust with special tools; for a family, it's mostly a mindset.

## IDS and IPS: cameras and guards

A firewall checks who's coming and through which door. But what if someone who's allowed in does something suspicious once inside? Say something harmful arrives through door `443`, which has to stay open.

For that there are two kinds of watchers:

- **IDS** (Intrusion Detection System): like the security cameras and alarm in a store. It looks inside packets and raises an alert when it sees something suspicious, but doesn't block anything itself.
- **IPS** (Intrusion Prevention System): like a guard standing at the door. When it sees something suspicious, it blocks it on the spot.

They recognize trouble in two ways. **Signature** detection matches known attack patterns, like a "wanted" poster. **Anomaly** detection learns what normal looks like and gets suspicious about anything outside it: for example, Mom's laptop suddenly sending gigabytes of data to an unknown server overseas at 3 a.m. Snort and Suricata are two open-source IDS/IPS tools used in many places.

"Does your bank have these?" Mom asks.

"It does. Reading their alerts is a big part of my job. The tricky part is that they sometimes mistake innocent things for burglars. That's a story for another day." (Chapter 12.) A family home doesn't need a separate IDS. The router's and computers' built-in protections plus good habits are enough. But knowing the idea helps you understand how bigger organizations guard themselves.

## DDoS: a crowd of fake customers at the door

Think of back-to-school night, when the team opens its T-shirt table in the school lobby. The table is swamped. Now imagine someone pays five hundred people to show up who won't buy anything; they just block the table and ask pointless questions. Real customers can't get through. Nothing was stolen, but the day's sales are gone.

That's **DoS** (Denial of Service): stopping people from getting service. When the crowd comes from thousands of different places at once, it's **DDoS** (Distributed Denial of Service). It's a direct hit on the **availability** part of the CIA triad from Chapter 1.

Where do those thousands of devices come from? Usually they're other people's hacked computers, routers and cameras, whose owners have no idea. A group of captured devices like that is called a **botnet**. The Mirai botnet of 2016 is the famous example: it was built mostly from cameras and routers that still had their factory passwords. More in [Deep dive: wireless and IoT](t-9-wireless-iot.html). In other words, if the Rahmans' doorbell kept its factory password, it could one day help knock someone else's site offline.

DDoS attacks come in a few flavors:

| Type | What it does | At the T-shirt table |
|---|---|---|
| Flood (volumetric) | Sends so many packets that the connection itself fills up | Traffic jam in the parking lot; nobody reaches the table |
| Protocol tricks | For example, starting thousands of TCP handshakes and never finishing them, filling the server's waiting list | Everyone says "hold on, I'll be right back" and keeps a spot in line |
| Application load | Requests pages that take the server a lot of work to build, over and over | Everyone asks for a custom size chart at the same time |

### How sites stay standing

A small website's server can never handle a big DDoS alone; the road itself fills up. So defense happens at a bigger scale:

- **CDNs and DDoS protection services**: huge networks spread around the world stand in front of your site, filter out the fake crowd and let real customers through. Many hosting companies include a basic version.
- **Rate limiting**: a cap on how many requests one visitor can make per minute (this is where status code `429` from the last chapter comes in).
- **Caching**: preparing frequently requested pages in advance, so the server doesn't have to rebuild them every time.
- **Planning ahead**: knowing how to reach your hosting company's support before launch day.

<div class="box warn" markdown="1">
<span class="t">Careful</span>

Ayaan mentions that a kid in one of his game lobbies sells "boots": for a few dollars, he floods a rival player's internet connection and kicks them out of the match. Sami's face turns serious. That's DDoS, just small. Renting or running these "booter" or "stresser" services is **illegal**. The FBI and the Justice Department, working with police in other countries in an effort called Operation PowerOFF, have repeatedly seized booter websites (including in May 2025) and say they hold both the people who run these services and the people who use them accountable. Losing a match is much better than facing charges.
</div>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

The week before the new season's merch launch, the team website suddenly gets very slow and sometimes won't load at all. Jess says, "It must be a DDoS!" What else could it be, and what should they check first?

<details markdown="1"><summary>Show answer</summary>

Besides a DDoS, it could be: a crowd of real customers (a popular post or a shout-out from another team), a problem at the hosting company, a plugin or huge images putting heavy load on the server, or the hosting plan hitting its limits. First, check traffic and server health in the hosting control panel, then contact the hosting company's support. Not every slowdown is an attack. Looking at evidence before jumping to conclusions is a core habit in security work.
</details>
</div>

## The family network rules

By evening the work is done. Sami writes the house rules into Mom's notebook, right after the monthly budget.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

**The Rahman home network rules**

1. Router admin password: long, unique, in the password manager. Firmware updates on; replace the router when the maker stops supporting it.
2. WPS, remote management and UPnP: off.
3. Wi-Fi: WPA2/WPA3, a long passphrase, known only to the family.
4. Visitors use the guest network; its password changes every few months.
5. Doorbell, speaker, TV and console on the device network, with factory passwords changed.
6. Firewall on in every computer. No door open from the internet straight to Mom's work laptop.
7. DNS filtering on the router: known scam and malware sites blocked.
8. No money on public Wi-Fi. Never click "proceed anyway" on a certificate warning.
9. Check the router's connected-devices list once a month.
</div>

<quiz>
Q: Which Wi-Fi security option should you never use today?
- WPA3
- WPA2 (AES) with a long password
+ WEP
- WPA2/WPA3 mixed mode
Why: WEP has serious design flaws and can be broken quickly. Use WPA3 if possible, otherwise WPA2 with a long passphrase.

Q: What is the main benefit of a separate guest network?
- Guests get faster internet
+ Guests' devices can't see or reach the family's laptop or smart devices
- You no longer need a router admin password
- Viruses on guests' phones are deleted automatically
Why: This is network segmentation. Trouble in one room doesn't spread to the others.

Q: What is the name for the "everyone else is denied" rule at the end of a firewall's list?
- Stateful inspection
- Rate limiting
- NAT
+ Default deny
Why: Whoever isn't on the list doesn't get in. Since you can't know every burglar's name in advance, this is the safe rule.

Q: Someone types their password into a fake Instagram page while a VPN is turned on. What happens?
- The VPN recognizes the fake page and blocks it
+ The password travels through the encrypted tunnel and reaches the fake page's owner anyway
- The password never arrives, because the VPN hides everything
- The VPN changes the password automatically
Why: A VPN only hides the path between you and the VPN server. Whoever you hand your information to still receives it. A VPN does nothing against phishing.

Q: A DDoS attack mainly hits which part of the CIA triad?
- Confidentiality, because data gets stolen
- Integrity, because data gets changed
+ Availability, because real users can't get service
- None of them
Why: A DDoS usually doesn't steal or change anything; it just floods the service until it stops working. That's an attack on availability.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- The **router** is your home's front door. Change the admin password, update the firmware, replace end-of-life routers, turn off WPS, remote management and unneeded UPnP, and check the DNS setting and the device list.
- For Wi-Fi, never **WEP** or old **WPA**. Use **WPA3**, or **WPA2** with a long passphrase. Hiding the network name and MAC filtering are not real protection.
- **Segmentation**: your own devices, guests and smart devices in separate rooms. A **guest network** is the easiest start.
- A **firewall** is a bouncer with a list. **Default deny**, and a **stateful** firewall remembers who invited whom. Use both a network and a host firewall.
- **DNS filtering** refuses to look up known bad sites for every device at once, but can't catch brand-new ones.
- **Man-in-the-middle**: evil twins, ARP spoofing, DNS spoofing. Stay safe with HTTPS, by never ignoring certificate warnings, and by doing money tasks on cellular data.
- A **VPN** hides the path in the middle but doesn't stop phishing or malware, and your trust moves to the VPN company. For remote access, use a secure tunnel with MFA, never an open door.
- **Zero Trust**: being on the network isn't a reason to trust. Verify identity, device and need every time.
- An **IDS** watches and alerts; an **IPS** blocks. Signature and anomaly detection.
- **DDoS** attacks availability and is powered by **botnets**. Defenses: CDNs, rate limiting, caching and planning ahead. Booter services are illegal to run and to use.
</div>

<p class="cliff">That night, Maya opens the team spreadsheet to finish the T-shirt order. The printer has asked for the list by email: every family's name, parent email, phone number, home address for delivery and shirt sizes, sixty-two rows in all. Her finger hovers over "Send." "Sami," she texts, "this list goes through all those machines we talked about, right? What if someone reads it on the way?" Three dots, then Sami's reply: "Then we write it in a language only the printer can read. Tomorrow: secret writing."</p>
