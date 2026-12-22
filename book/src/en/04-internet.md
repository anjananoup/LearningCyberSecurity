title: How the Internet Works
subtitle: Following one T-shirt order from Texas to Maple Ridge
short: How the Internet Works
---
Sunday afternoon at the Rahman house. The kitchen table is covered with T-shirt order forms, Mom's budget notebook and a plate of samosas that Ayaan keeps raiding. Sami has come over for lunch, and for the first time all week, nobody is talking about scammers.

Maya's phone buzzes. "New order! Two shirts, size L, from San Antonio, Texas." She grins. "It's Leo's grandpa, Mr. José Martinez. He watches every one of our robot videos."

Jess, who came over to help fold shirts, leans over the screen. "Okay, I still want an answer to my question from the other day. Grandpa José tapped a button in Texas. Two seconds later the order is on our website, here in Ohio. What actually happened in between? Did it fly down one long wire?"

Sami puts her tea down. "Not one wire. It passed through at least ten or twelve different machines on the way. And it didn't travel in one piece. It came in pieces."

Mom looks up from her notebook. "In pieces? It's an order, not a jigsaw puzzle."

"Close to a jigsaw puzzle, actually," Sami says. "Let's follow Grandpa José's order from his phone to your website. If you don't understand how the internet moves things, you can't understand how someone sneaks into the middle of it."

## Cutting the letter into pieces: packets

Sami pulls a sheet of paper toward her. "Say you want to mail a 20-page letter to Texas. But the post office has a strange rule: only one page per envelope. What do you do?"

Mom answers like a bookkeeper. "Twenty envelopes. One page in each, the address on the front, and a page number on every one, so the person on the other end can put them back in order."

"That's exactly what the internet does."

<div class="box math" markdown="1">
<span class="t">Key idea</span>

On the internet, any piece of information (an order, a photo, a video) is split into small chunks. Each chunk is called a **packet**. Every packet carries a label saying where it came from, where it's going and which piece it is. A typical packet holds about 1,500 bytes.
</div>

Splitting things into packets has big advantages. If one envelope gets lost, only that envelope needs to be sent again, not the whole letter. And if part of the road is blocked, some envelopes can take a different route. Nobody promises that all the envelopes travel the same way. At the other end, the page numbers are used to put everything back together.

## Addresses: IP addresses

"Envelopes need addresses," Mom says. "What does an internet address look like? '42 Maple Lane, Maple Ridge, Ohio'?"

"An internet address is a set of numbers. It's called an **IP address** (Internet Protocol address)."

The most common form is **IPv4**: four numbers separated by dots, like `198.51.100.20`. Each number can be anything from 0 to 255. Why 255? Because each part is 8 bits, and the biggest number 8 bits can hold is 255. The whole address is 32 bits. (Bits, bytes and binary are explained in [Deep dive: numbers and encoding](t-1-encoding.html).)

With 32 bits you get 2³² addresses, roughly 4.3 billion. That sounds like plenty, but the world now has more phones, laptops, TVs, consoles and doorbells than people. The addresses ran short. So **IPv6** was created: 128-bit addresses, written in hexadecimal with colons, like `2001:db8::20`. IPv6 has so many addresses that running out is not a realistic worry. Today the internet runs both side by side, and your phone very likely uses both without you noticing.

<div class="box warn" markdown="1">
<span class="t">Careful: about the addresses in this book</span>

Every public IP address you see in this book (`192.0.2.x`, `198.51.100.x`, `203.0.113.x`, `2001:db8::`) is set aside officially for books and documentation. On the real internet they belong to nobody, so they're safe to use as examples. In the same way, names ending in `.example` (like `mapleridgebots.example`) are reserved for examples and never point to a real website.
</div>

### Public and private addresses

Ayaan checks his phone's Wi-Fi settings. "Mine says `192.168.1.23`. And Mom's laptop says `192.168.1.10`. So can anyone in Texas send something straight to Mom's laptop using that address?"

"No. Those are **private** addresses." Sami explains with the school building. From the street, Maple Ridge High has one address. Inside, there are room numbers: Room 214, Room 108. Thousands of other schools across the country also have a Room 214, and that's no problem, because a room number only means something inside its own building.

| Type | Example | Where it works |
|---|---|---|
| **Public** | `203.0.113.45` | Across the whole internet. Unique in the world. Your ISP (internet service provider) gives it to you. |
| **Private** | `192.168.1.10` | Only inside your home, school or office. Millions of homes use the very same numbers. |

Three ranges are reserved for private addresses: `10.x.x.x`, `172.16.x.x` to `172.31.x.x`, and `192.168.x.x`. Whenever you see an address in one of these ranges, you know it's a room number inside some building.

There's a fourth range worth recognizing: `100.64.x.x` to `100.127.x.x`. Many internet providers, especially mobile carriers, use it for their own extra layer of sharing, called **carrier-grade NAT**. So when your phone is on cellular data, it may be sharing one public address with many strangers' phones. We'll see what NAT means in a moment.

### NAT: the router as the front office

"Then how does something sent from Ayaan's phone get out and find its way back?" Jess asks.

"The school's front office does that job. At home, the front office is your **router**." A router has two faces. On the inside it has a private address (often `192.168.1.1`). On the outside it has one public address from your ISP. When a device inside sends a packet out, the router erases the sender's private address from the envelope, writes its own public address instead, and notes in a log: "this one came from Ayaan's phone." When the reply comes back, it checks the log and delivers it to the right device.

This trick is called **NAT** (Network Address Translation). It has a nice side effect for security: if a stranger outside sends a packet that nobody inside asked for, the router has no log entry for it, doesn't know which device it's for, and usually drops it. But NAT was invented to save addresses, not to be a security system. The real guard is the firewall, which we'll meet in the next chapter.

Grandpa José's order left his house the same way. Here is the whole trip:

<figure>
<svg viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="a4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<g fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"><rect x="4" y="40" width="104" height="80" rx="8"/><rect x="126" y="40" width="104" height="80" rx="8"/><rect x="248" y="40" width="104" height="80" rx="8"/><rect x="370" y="40" width="104" height="80" rx="8"/></g>
<rect x="492" y="40" width="104" height="80" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<g stroke="#5b6b67" stroke-width="1.5" marker-end="url(#a4)"><line x1="108" y1="80" x2="124" y2="80"/><line x1="230" y1="80" x2="246" y2="80"/><line x1="352" y1="80" x2="368" y2="80"/><line x1="474" y1="80" x2="490" y2="80"/></g>
<g text-anchor="middle" font-size="12" fill="#1f2d2b"><text x="56" y="64" font-weight="700">José's phone</text><text x="56" y="84">Texas</text><text x="56" y="104">192.168.1.23</text><text x="178" y="64" font-weight="700">Home router</text><text x="178" y="84">NAT</text><text x="178" y="104">203.0.113.45</text><text x="300" y="64" font-weight="700">ISP</text><text x="300" y="84">his internet</text><text x="300" y="104">provider</text><text x="422" y="64" font-weight="700">The internet</text><text x="422" y="84">many routers</text><text x="422" y="104">on the way</text><text x="544" y="64" font-weight="700">Team site</text><text x="544" y="84">server</text><text x="544" y="104">198.51.100.20</text></g>
<rect x="25" y="146" width="550" height="34" rx="6" fill="#f3effa" stroke="#7b5cc4"/>
<text x="300" y="168" text-anchor="middle" font-size="12" fill="#1f2d2b">One packet's envelope: from 203.0.113.45 : 51544 → to 198.51.100.20 : 443</text>
<text x="300" y="24" text-anchor="middle" fill="#5b6b67">The journey of Grandpa José's order</text>
</svg>
<figcaption>The phone's private address becomes the router's public address after NAT. Then the packet passes through the ISP and many routers until it reaches the team website's server. The numbers after the colons are ports, explained below.</figcaption>
</figure>

<div class="box think" markdown="1">
<span class="t">Think it through</span>

In Maple Ridge, Ayaan's phone has the address `192.168.1.23`. In San Antonio, Grandpa José's phone also has `192.168.1.23`. Why doesn't the internet get confused when both of them go online with the same address?

<details markdown="1"><summary>Show answer</summary>

Because private addresses never leave the house. Each home's router uses NAT to swap in its own, different public address. The internet only ever sees two different public addresses; the inside numbers stay hidden. Just like two schools can both have a Room 214 without any mix-up.
</details>
</div>

## Ports: which door at the address

In the figure, after the address there's a colon and another number: `:443`. Mom taps it with her pen. "And what's this?"

"That's a **port**. Picture the team's web server as a big office building. One street address, many service windows: one window serves the website, one handles email, one lets an administrator log in from far away. The port number is the window number."

A computer has port numbers from 0 to 65535. By long tradition, some numbers belong to specific services:

| Port | Service | What it's for |
|---|---|---|
| `80` | HTTP | Websites, without the lock |
| `443` | HTTPS | Websites, with the lock (encrypted) |
| `53` | DNS | Turning names into IP addresses |
| `22` | SSH | Logging in to a server securely from far away |
| `25` | SMTP | Passing email from one mail server to another |
| `3389` | RDP | Controlling a Windows computer from far away |

A program that sits on a port waiting for requests is called a **service**, and that port is then called "open." Grandpa José's phone also uses a port (in the figure, `51544`), but it picks that number at random for each conversation, so replies find their way back to the right app.

<div class="box math" markdown="1">
<span class="t">Key idea</span>

Every open port is an open service window. The more windows, the more ways for a burglar to try to get in. So the first rule of security here is: **if you don't need a service, close its port.** A Windows remote-control window (`3389`) open to the whole internet with a weak password is exactly this kind of dangerous window.
</div>

## TCP and UDP: certified mail vs the morning announcements

The packets are on their way. But who checks that they all arrived? There are two different rulebooks.

**TCP** (Transmission Control Protocol) is like certified mail. At the start, the two sides introduce themselves. Every time a packet arrives, the receiver sends back a receipt. If one goes missing, it's sent again, and at the other end everything is put back in the right order. The introduction step is called the **three-way handshake**:

1. Grandpa José's phone: "I'd like to talk." (SYN)
2. Server: "I hear you. Can you hear me?" (SYN-ACK)
3. Phone: "Yes. Let's begin." (ACK)

**UDP** (User Datagram Protocol) is like the morning announcements over the school loudspeaker. The message goes out once; who heard it and who didn't, nobody checks. No receipts, no resending. So it's fast and light.

| | TCP | UDP |
|---|---|---|
| Introduction at the start | Yes, the three-way handshake | No |
| Lost packets | Sent again | Simply lost |
| Keeps the order | Yes | No |
| Speed | Slower by comparison | Faster |
| Used for | Websites, email, file downloads | Most DNS questions, video calls, online games |

Ayaan looks up from his samosa. "Is that why my character sometimes teleports in online games?"

"Yes. In a game there's no point fetching a lost packet from half a second ago; the match has already moved on. So games prefer UDP. But in an order form, not one digit can go missing. So websites have traditionally used TCP."

One modern twist: newer websites can also use **HTTP/3**, which runs on top of a protocol called **QUIC**. QUIC travels over UDP but adds its own receipts, resending and encryption. In other words, it rebuilds the reliability of TCP on top of the speed of UDP. You don't need the details yet; just don't be surprised to see web traffic on UDP port `443`.

If you want to see a real handshake with your own eyes, read [Deep dive: capturing packets](t-5-wireshark.html), where you open up packets from your own computer.

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Which is the better fit for each job, TCP or UDP? (a) Mom sending her client's monthly spreadsheet, (b) a video call where Maya shows Grandpa José the new shirt design, (c) Ms. Carter downloading the PDF invoice from the T-shirt printer.

<details markdown="1"><summary>Show answer</summary>

(a) TCP: not one number in the accounts can go missing. (b) UDP: if one video frame is blurry, no harm done, but if the call lags, the conversation freezes. (c) TCP: if even one byte of the PDF is lost, the file won't open. The rule of thumb: when accuracy matters most, TCP; when timing matters most, UDP.
</details>
</div>

## DNS: the internet's contacts list

Mom adjusts her glasses. "Wait a minute. Grandpa José didn't type `198.51.100.20`. He typed the website's name."

"Exactly right. People remember names; computers work with numbers. In between, a translator called **DNS** (Domain Name System) does the work. It's the internet's contacts list. You look up 'Sami' on your phone, and it hands you the phone number."

When Grandpa José opened `mapleridgebots.example`, this is what happened:

1. His phone first checked its own memory (the cache). If he'd visited the site in the last little while, it remembers the address, and it's done.
2. If not, the phone sent the question to a **resolver**, usually a server run by his ISP. The resolver is like an experienced mail carrier who knows how to find any address.
3. If the resolver didn't know either, it asked a **root server**. The root said, "I don't keep track of individual websites. Ask the servers in charge of names ending in `.example`."
4. Those servers said, "The name `mapleridgebots.example` is handled by that particular server over there. Ask it."
5. That server, the site's own name server, whose word is final, answered: `198.51.100.20`.
6. The resolver passed the answer to the phone and also remembered it for a while, so the next person who asks gets a quick answer. How long to remember is written right in the answer (it's called the TTL, time to live).

The root of the whole system is smaller than you might think: there are 13 root server identities, named with the letters A through M, run by 12 independent organizations. But each identity is copied to many locations around the world, so the root is served from a large number of sites, not from 13 single machines.

(One honest note: `.example` is reserved for examples and doesn't exist in real DNS. A real fundraiser site would end in `.org` or `.com`, and the steps would be exactly the same.)

<figure>
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<defs><marker id="b4" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5b6b67"/></marker></defs>
<rect x="20" y="105" width="110" height="50" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<text x="75" y="135" text-anchor="middle" fill="#1f2d2b" font-weight="700">José's phone</text>
<rect x="196" y="105" width="148" height="50" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<text x="270" y="126" text-anchor="middle" fill="#1f2d2b" font-weight="700">Resolver</text>
<text x="270" y="145" text-anchor="middle" fill="#5b6b67" font-size="12">the ISP's address finder</text>
<g fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"><rect x="410" y="20" width="185" height="44" rx="8"/><rect x="410" y="108" width="185" height="44" rx="8"/><rect x="410" y="196" width="185" height="44" rx="8"/></g>
<g text-anchor="middle" fill="#1f2d2b" font-size="12"><text x="502" y="47">Root servers</text><text x="502" y="135">.example servers</text><text x="502" y="223">The site's own name server</text></g>
<g stroke="#5b6b67" stroke-width="1.5" marker-start="url(#b4)" marker-end="url(#b4)"><line x1="134" y1="130" x2="192" y2="130"/><line x1="348" y1="122" x2="406" y2="46"/><line x1="348" y1="130" x2="406" y2="130"/><line x1="348" y1="138" x2="406" y2="214"/></g>
<g fill="#1d4e89" font-size="12" text-anchor="middle"><text x="163" y="120">1 and 6</text><text x="370" y="76">3</text><text x="380" y="122">4</text><text x="370" y="192">5</text></g>
<text x="270" y="20" text-anchor="middle" fill="#5b6b67" font-size="12">Question: where is mapleridgebots.example?</text>
<text x="200" y="200" text-anchor="middle" fill="#2e8b57" font-size="12" font-weight="700">Answer: 198.51.100.20</text>
</svg>
<figcaption>A DNS lookup. The phone asks the resolver; the resolver asks the root, then the servers for the ending, then the site's own name server, step by step, and brings back the answer. The numbers match the steps in the list above.</figcaption>
</figure>

<div class="box warn" markdown="1">
<span class="t">Careful: what if the contacts list lies?</span>

Phones trust DNS completely. If someone could change the contacts list's answers, say by getting into a home router's settings and pointing it at a resolver they control, then Grandpa José could type the correct name and still land on someone else's server, built to look exactly like the team's shop. This is the core idea of **DNS spoofing**. How to defend against it comes in the next chapter.
</div>

### Who can see your DNS questions?

Here's a privacy detail most people never think about. Traditional DNS questions travel as plain, unencrypted messages. Your ISP, and whoever runs the Wi-Fi you're on, can see which names you look up, even if the website itself is encrypted.

Newer methods put DNS questions inside an encrypted connection. The best known is **DNS over HTTPS** (DoH), which wraps the question in the same kind of HTTPS connection websites use. There's also DNS over TLS (DoT), which uses its own port, `853`. Many browsers and operating systems can turn these on.

| What encrypted DNS does | What it doesn't do |
|---|---|
| Hides your lookups from the coffee-shop Wi-Fi and from people snooping along the way | Hide them from the resolver you send them to; that company still sees every question |
| Makes it much harder for someone in the middle to slip in a fake answer | Stop you from typing your password into a phishing site |

So encrypted DNS moves your trust; it doesn't remove the need for it. Choose a resolver you trust, the same way you'd choose a mail carrier.

## HTTP: request and response

The address is found and the TCP handshake is done. Now for the real conversation. Browsers and websites talk in a language called **HTTP** (HyperText Transfer Protocol). The rule is as simple as a school cafeteria line: the customer makes a **request**, and the server gives a **response**. (HTTP has newer versions, HTTP/2 and HTTP/3, that are faster, but the request-and-response idea is the same.)

When Grandpa José tapped "Place order," his browser sent the server something roughly like this:

```http
POST /checkout HTTP/1.1
Host: mapleridgebots.example
User-Agent: Mozilla/5.0 (Linux; Android 15)
Content-Type: application/x-www-form-urlencoded

name=Jose+Martinez&item=team-tee-L&qty=2&address=12+Oak+St,San+Antonio,TX
```

The first line says what is wanted: `POST` means "I'm submitting some information," and to which page (`/checkout`). If he were only viewing a page, it would be `GET`. Then come a few **headers**: which site, which browser, what kind of data. After a blank line comes the actual data: name, item, quantity, address.

Notice what's missing: his card number. On the team site, card details are typed into a payment form provided by the payment processor and go straight to that company, not to the team's server. That's on purpose. The less sensitive data a small website ever touches, the less there is to steal. (Maya liked that a lot.)

The server answered:

```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8

<html> ... Thank you! Your order number is 1042 ... </html>
```

The number in the first line of the response is the **status code**. A few are worth knowing:

| Code | Meaning | At the school store |
|---|---|---|
| `200` | OK | "Here's what you asked for." |
| `301` | Moved permanently | "The store moved to the gym lobby." |
| `403` | Forbidden | "Sorry, you're not allowed back here." |
| `404` | Not found | "We don't sell anything by that name." |
| `429` | Too many requests | "Slow down, one at a time!" |
| `500` | Internal server error | "Something broke in the back room." |

Jess stares at the request for a while. Then she says, "Wait. That's an open letter. Name, address, everything, in plain text. Can any of those ten or twelve machines in the middle just read it?"

"With plain HTTP, yes. It's like a postcard: any mail carrier who wants to can read it. That's why **HTTPS** exists, where the S stands for Secure. The letter travels inside a locked box. Your site already uses HTTPS; that's the padlock in the address bar. What you're looking at is what's *inside* the locked box." Sami taps the screen. "How the lock works is [Chapter 6](06-crypto.html), and what the padlock really promises is Chapter 7."

## Layers: how the pieces fit together

Mom rubs her forehead. "IP, ports, TCP, HTTP, DNS... How do I keep all of this in my head?"

"Think in layers," Sami says. Picture shipping a T-shirt to Texas. Maya folds the shirt into a plastic bag. Mom puts the bag in a box and writes Grandpa José's address on it. The post office puts the box in a big sack headed for Texas. A truck carries the sack. Each step only knows its own job. The truck driver has no idea whether the sack holds T-shirts or shoes.

Networks are built in layers the same way. The internet actually runs on the four-layer **TCP/IP model**:

<figure>
<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" font-family="Noto Sans, system-ui, sans-serif" font-size="13">
<g stroke-width="1.5"><rect x="20" y="20" width="250" height="42" rx="6" fill="#fff6e8" stroke="#c0561f"/><rect x="20" y="70" width="250" height="42" rx="6" fill="#f3effa" stroke="#7b5cc4"/><rect x="20" y="120" width="250" height="42" rx="6" fill="#e8eef7" stroke="#1d4e89"/><rect x="20" y="170" width="250" height="42" rx="6" fill="#eef6f0" stroke="#2e8b57"/></g>
<g fill="#1f2d2b" font-size="12"><text x="34" y="46">4. Application layer: HTTP, DNS</text><text x="34" y="96">3. Transport layer: TCP, UDP</text><text x="34" y="146">2. Internet layer: IP</text><text x="34" y="196">1. Link layer: Wi-Fi, Ethernet</text></g>
<rect x="300" y="30" width="290" height="176" rx="8" fill="#eef6f0" stroke="#2e8b57" stroke-width="1.5"/>
<rect x="315" y="62" width="260" height="134" rx="8" fill="#e8eef7" stroke="#1d4e89" stroke-width="1.5"/>
<rect x="330" y="94" width="230" height="92" rx="8" fill="#f3effa" stroke="#7b5cc4" stroke-width="1.5"/>
<rect x="345" y="126" width="200" height="50" rx="8" fill="#fff6e8" stroke="#c0561f" stroke-width="1.5"/>
<g font-size="12" fill="#1f2d2b"><text x="310" y="50">Wi-Fi frame (next device's address)</text><text x="325" y="82">IP packet (sender and receiver IP)</text><text x="340" y="114">TCP segment (ports, order number)</text><text x="445" y="156" text-anchor="middle">HTTP: the order details</text></g>
<text x="445" y="228" text-anchor="middle" fill="#5b6b67" font-size="12">Shirt in a bag, bag in a box, box in a sack</text>
</svg>
<figcaption>Left: the four layers of the TCP/IP model. Right: each layer wraps the layer above it in its own envelope. This wrapping is called encapsulation.</figcaption>
</figure>

When sending, data moves down the layers, and each layer adds its own envelope. This is called **encapsulation**. At the other end, the reverse happens: each lower layer opens its envelope and hands the contents up.

In textbooks you'll also meet a seven-layer model, the **OSI model**. It divides things more finely, and it comes up a lot in exams and job interviews. The two models line up roughly like this:

| TCP/IP model | OSI model |
|---|---|
| Application | 7 Application, 6 Presentation, 5 Session |
| Transport | 4 Transport |
| Internet | 3 Network |
| Link | 2 Data link, 1 Physical |

Security people often say "a layer 7 attack" or "a layer 3 attack." Those numbers come from the OSI model. Layer 7 means a weakness inside a website or app; layer 3 means trouble at the level of IP packets.

## The hardware along the way

In the corner of the living room, a small box with blinking green lights sits on a shelf. "So that's the router?" Mom asks.

"That box is actually four or five devices squeezed into one."

| Device | Job | Comparison |
|---|---|---|
| **Switch** | Moves packets between devices on the same network, using each device's hardware address (MAC address) | The hall monitor who knows every classroom |
| **Router** | Moves packets from one network to another, choosing a path by IP address | The post office that sorts mail by state |
| **Access point** | Connects devices by radio instead of cable: Wi-Fi | A door with no wires |
| **Modem or ONT** | Connects the home network to the ISP's cable or fiber line | The on-ramp to the highway |
| **ISP** | The internet service provider: gives you a public address and connects you to the rest of the world | The national postal service |

The little box at home is a router, switch, access point, NAT and a basic firewall all at once. So the security of that box is the security of your home's front door. On cellular data, the mobile carrier's network does these jobs instead.

<div class="box lab" markdown="1">
<span class="t">Hands-on</span>

These commands are completely safe: they only show information about your own computer or send ordinary questions. On Windows, type `cmd` in the Start menu to open Command Prompt. (On Mac or Linux, open Terminal; the differences are noted below.) Your screen will show different addresses and times; we've put example addresses below.

**1. See your own address.**

```text
C:\> ipconfig

Wireless LAN adapter Wi-Fi:
   IPv4 Address. . . . . . . . . . . : 192.168.1.10
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.1.1
```

`IPv4 Address` is your private address. `Default Gateway` is the router, the one that gets every letter headed outside. (On Linux use `ip addr`; on Mac, `ifconfig`.)

**2. See if someone answers.**

```text
C:\> ping example.com

Pinging example.com [203.0.113.10] with 32 bytes of data:
Reply from 203.0.113.10: bytes=32 time=48ms TTL=56
Reply from 203.0.113.10: bytes=32 time=51ms TTL=56
Reply from 203.0.113.10: bytes=32 time=47ms TTL=56
Reply from 203.0.113.10: bytes=32 time=49ms TTL=56

Ping statistics for 203.0.113.10:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
```

`ping` sends a tiny packet that asks, "Are you there?" `time` is how many milliseconds the round trip took. Some servers don't answer pings for security reasons, so no answer doesn't automatically mean a site is down. (On Mac and Linux, ping keeps going; press `Ctrl+C` to stop it.)

**3. See the path.**

```text
C:\> tracert example.com

Tracing route to example.com [203.0.113.10]
over a maximum of 30 hops:

  1     2 ms     1 ms     1 ms  192.168.1.1
  2     8 ms     7 ms     9 ms  10.20.0.1
  3    12 ms    11 ms    12 ms  198.51.100.1
  4     *        *        *     Request timed out.
  5    47 ms    48 ms    46 ms  203.0.113.10

Trace complete.
```

Each line is one router on the path, called a **hop**. The first is your own router. The second starts with `10.`, which means it's inside your ISP's private network. `* * *` means that router chose not to answer, which is normal. (On Mac and Linux the command is `traceroute`.)

**4. Open the contacts list.**

```text
C:\> nslookup example.com

Server:  UnKnown
Address:  192.168.1.1

Non-authoritative answer:
Name:    example.com
Addresses:  2001:db8::10
          203.0.113.10
```

`Server` is the resolver that answered (here the router is passing the question on to the ISP). `Non-authoritative` means the answer didn't come directly from the site's own name server; it came from the resolver's memory. You got back one IPv6 and one IPv4 address for the same name.
</div>

<div class="box warn" markdown="1">
<span class="t">Law and ethics</span>

`ping`, `tracert` and `nslookup` are everyday troubleshooting tools that millions of people run. But the next step up, such as probing someone's server to see which ports are open, is something you **never do on another person's computer or network without the owner's written permission.** In the US, the Computer Fraud and Abuse Act and state laws make unauthorized access to computers a crime, and almost every other country has similar laws. Being a teenager doesn't make it okay. Where you can practice legally is covered in [Chapter 15](15-ethical-hacking.html).
</div>

## The whole picture, through a security lens

Sami turns to a fresh page and draws a table. "Every step we just learned has a weak spot. Keep this list in mind; for the next several chapters, we'll be fixing these one by one."

| Layer | What can go wrong | Where we fix it |
|---|---|---|
| Link (Wi-Fi) | A stranger joins your Wi-Fi, or sits in the middle pretending "I'm the router" | Chapter 5 |
| Internet (IP) | A flood of packets from thousands of devices knocks a site offline | Chapter 5 |
| Transport (ports) | Open ports nobody needs, protected by weak passwords | Chapters 5 and 8 |
| Application (DNS) | Fake answers in the contacts list send people to a fake site | Chapters 5 and 7 |
| Application (HTTP) | The open postcard: someone in the middle reads or changes it | Chapters 6 and 7 |
| Application (website) | Mistakes in the website's own code | Chapter 10 |

<div class="box think" markdown="1">
<span class="t">Think it through</span>

Ayaan says, "I only use my phone's data, not our Wi-Fi. So none of this stuff applies to me." Where is he wrong?

<details markdown="1"><summary>Show answer</summary>

Cellular data runs on exactly the same system: packets, IP, ports, TCP, DNS, HTTP. The mobile carrier just does the router's job. The open postcard of plain HTTP, fake DNS answers and apps with open doors are all risks on cellular too. And whenever Ayaan joins free Wi-Fi at the mall or a friend's house, he's using someone else's router, run by someone he doesn't know.
</details>
</div>

<quiz>
Q: How does the internet send a large file?
- The whole file goes down one long wire in a single piece
+ It's split into small packets, each labeled with addresses and a piece number
- It's turned into a picture first
- Only if the receiver's router gives permission; otherwise it can't be sent
Why: Data is split into packets, which may even take different routes, and at the other end the piece numbers are used to reassemble it. If one is lost, only that one is resent.

Q: Which of these addresses is private, meaning it only works inside a home or office?
- `198.51.100.20`
- `203.0.113.45`
+ `192.168.1.10`
- `192.0.2.8`
Why: `10.x.x.x`, `172.16.x.x` to `172.31.x.x` and `192.168.x.x` are reserved for private use. On the way out, the router's NAT swaps them for a public address.

Q: What does DNS do?
- Resends lost packets
- Encrypts website data
- Blocks viruses
+ Translates names like `example.com` into IP addresses
Why: DNS is the internet's contacts list. People remember names, machines use numbers, and DNS translates between them.

Q: Why do online games and video calls usually prefer UDP?
+ An old packet that arrives late is useless, so sending fast without receipts works better
- UDP guarantees every packet arrives
- UDP encrypts data on its own
- Video can't be sent any other way
Why: UDP skips receipts and resending, so it's fast. When timing matters more than perfect accuracy, as in video calls and games, UDP fits.

Q: If the team's site used plain HTTP instead of HTTPS, what would happen to the order details?
- They'd be locked automatically, because the router uses NAT
- Only Maya could read them, because it's her site
+ Anyone in the middle who got hold of the packets could read the name and address
- They couldn't be sent at all; the browser would refuse
Why: Plain HTTP is like an open postcard: the contents are plain text. HTTPS encrypts that letter, as Chapters 6 and 7 explain.
</quiz>

<div class="box sum" markdown="1">
<span class="t">Chapter summary</span>

- On the internet, data is split into small **packets**, each carrying a sender, a receiver and a piece number.
- An **IP address** is the address. IPv4 is 32 bits (like `198.51.100.20`), IPv6 is 128 bits. **Private** addresses only work inside; the router's **NAT** swaps them for a **public** address. Carriers often add another layer of sharing (carrier-grade NAT).
- A **port** is a window number at an address (`80` HTTP, `443` HTTPS, `53` DNS). Every open port is a possible door.
- **TCP** is certified mail: handshake, receipts, correct order. **UDP** is the loudspeaker: fast, no guarantees. **HTTP/3** rebuilds reliability on top of UDP with QUIC.
- **DNS** translates names into addresses. If the contacts list lies, people land on fake sites. **DNS over HTTPS** hides your lookups from the network in between, but not from the resolver.
- **HTTP** is the language of requests and responses, and on its own it's an open postcard. The lock is HTTPS.
- Networks are built in layers: the four layers of **TCP/IP**, alongside the seven-layer **OSI** model. Each layer has its own kinds of danger.
- `ipconfig`, `ping`, `tracert` and `nslookup` let you see all of this on your own computer.
</div>

<p class="cliff">As Sami gets up to leave, she stops at the fridge to grab a water bottle. Stuck between Ayaan's spelling test and a dentist reminder is a yellow sticky note: "WIFI: RahmanHome / maya2010". She glances at the router on the shelf, flips it over to read the label, then opens `192.168.1.1` on her phone and types admin, password admin. The settings page opens. Sami turns to Mom and says quietly, "The key to your front door is stuck to the fridge. And the lock still has the factory combination."</p>
