# Learning Cyber Security · Maya's Cyber School

**Learn cybersecurity from zero, through a story.** A free website in **English** and **বাংলা (Bangla)**. No programming or networking background needed.

Read it here: https://anjananoup.github.io/LearningCyberSecurity/ (English) · https://anjananoup.github.io/LearningCyberSecurity/bn/ (বাংলা)

Every page has a 🌐 language button that opens the same page in the other language. The site remembers the reader's choice; the first visit opens in English.

| | What's inside |
|---|---|
| 📖 **16 core chapters** | From a hijacked Instagram account to passwords, phishing, networks, cryptography, the web, the cloud, incident response, ethical hacking and careers |
| ◆ **14 deep dives** | Encoding, Linux, hashing, the math of RSA, Wireshark, SQL injection, XSS, mobile security, wireless and IoT, forensics, threat modeling, privacy, AI security, secure coding |
| ✏️ **122 quiz questions** | At the end of every chapter and deep dive, with an explanation for each answer. All quizzes are also on one page |
| 📚 **Glossary** | 200 terms in plain language, searchable |
| ✓ **Progress** | Mark each page as finished; the home page shows where you are (saved only in your browser, shared across both languages) |

## The story

Maya Rahman is 16 and lives in Maple Ridge, a fictional suburb of Columbus, Ohio. She runs the Instagram account and the fundraiser website for her high-school robotics team. When the team's account is hijacked two days before its fundraiser launch, her cousin Sami, a security analyst at a bank's SOC, helps her get it back. Chapter by chapter, Sami teaches Maya, her family (Mom, a freelance bookkeeper; Dad, a night-shift nurse; her brother Ayaan, 12) and her team how attacks work and how to stop them.

Each chapter has the story, simple analogies, figures, "think about it" questions (answers hidden), safe hands-on exercises for your own devices, a quiz and a summary. The US setting means US laws, help lines and reporting routes. On eight pages a green box covers readers outside the US: in Bangla it is "বাংলাদেশে থাকলে", with Bangladesh laws, help lines and reporting routes; in English it is "Outside the US", with general pointers.

| Part | Chapters |
|---|---|
| Foundations | 1. What is security · 2. Passwords and MFA · 3. Phishing and scams |
| Networks | 4. How the Internet works · 5. Network security |
| Cryptography | 6. Cryptography · 7. HTTPS and certificates |
| Devices and apps | 8. Device security · 9. Malware · 10. Web app security · 11. Cloud, APIs and backups |
| Defense | 12. Logs, monitoring and the SOC · 13. Incident response · 14. Risk, rules and law |
| Through the attacker's eyes | 15. Ethical hacking · 16. Careers |

## Reading offline

Choose Code → Download ZIP, unzip it and open `index.html` in a browser. It works without internet; only the web fonts need a connection.

## Law and ethics

This book teaches attack techniques only so you can learn to stop them. Getting into someone else's account, computer or network without permission is a crime. Practice on your own devices or on platforms built for practice. Laws, help lines and certifications change over time, so check official sources before relying on them.

## Editing the site

Sources are in two folders with the same file names: `book/src/en/` (English) and `book/src/bn/` (Bangla). Change both when you change one.

- Chapters: `NN-slug.md`; deep dives: `topics/N-slug.md` (the `from:` line lists related chapter numbers)
- Glossary: `glossary.md`, one term per block: `### Term | English term | chapter numbers`
- Quizzes: a `<quiz>` block on any page. Each question starts with `Q:` (Bangla: `প্রশ্ন:`), wrong answers start with `-`, the one right answer with `+`, and the explanation with `Why:` (Bangla: `ব্যাখ্যা:`)
- Boxes: `<div class="box think|warn|lab|sum|local" markdown="1">`

Then run:

```
pip install markdown
python book/validate.py      # checks both languages match page for page
python book/build.py         # builds index.html, book/, bn/index.html and bn/book/
python book/check.py .       # finds broken links and unbalanced tags
```
