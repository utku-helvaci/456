# CMPE455 / CMSE456 – Security of Computer Systems and Networks (EMU, 2026-27 Fall)

**Website:** https://utku-helvaci.github.io/456/: read the notes in the browser, on a phone too. No GitHub account is needed, so this is the link to share with classmates.

**All final exam topics in one PDF (130 pages):** [CMPE455_All_Final_Topics_Lecture_Notes.pdf](00_Course_Info/CMPE455_All_Final_Topics_Lecture_Notes.pdf)

**All midterm topics in one PDF (77 pages):** [CMPE455_All_Midterm_Topics_Lecture_Notes.pdf](00_Course_Info/CMPE455_All_Midterm_Topics_Lecture_Notes.pdf)

Few words, many pictures: 140 solved problems and 82 exam-type questions with short answers.

- Calculations (RSA, inverses, Hill cipher, DES, SHA-512, polynomials, AES, elliptic curves, one-time passwords): every step is written down, and many results are checked at the end.
- Protocols and attacks (certificates, SSL, ARP, DNS, authentication, malware): the picture is drawn again at every step.
- Every topic ends with exam questions, typical mistakes and a one-look summary.

> **Final exam topics are marked.** Topics 7 to 16 have a dark blue title and a green label **FINAL EXAM**, on every page and on the website. Topics 1 to 6 have a gray-blue title and the label **MIDTERM TOPIC**.

> **Extra = not in the lecture notes.** Problems 8.7, 8.9, 10.1, 12.16, 13.1, 13.9, 13.12, 13.15, 13.16, 14.4, 14.5, 15.2, 15.3 and 16.1 are own examples or come from another book. They have a violet label in the PDFs and on the website, and so do some short remarks. All other problems come from the course files, homework 1, the board photos, the old exams or the problem sessions.

## Folders

**Final exam topics**

| Folder | Topic | Pages | Solved problems | Exam-type questions with answers |
|---|---|---|---|---|
| [07_SHA512](07_SHA512/07_SHA512_Lecture_Notes.pdf) | **SHA-512**. Padding, the 80 rounds, the hash of "abc" | 9 | 6 | 7 |
| [08_Digital_Signatures](08_Digital_Signatures/08_Digital_Signatures_Lecture_Notes.pdf) | **Digital signatures, certificates, TLS**. RSA signatures, certificates, SSL and TLS, Diffie–Hellman, DSA; Kerberos (for reading) | 15 | 9 | 5 |
| [09_Network_Security_1](09_Network_Security_1/09_Network_Security_1_Lecture_Notes.pdf) | **Network Security 1**. Layers, Ethernet, MAC addresses, CRC-32, ARP spoofing, IP, ping, traceroute, TCP, SYN flood | 15 | 4 | 3 |
| [10_Network_Security_2](10_Network_Security_2/10_Network_Security_2_Lecture_Notes.pdf) | **Network Security 2**. DNS, cache poisoning, DNSSEC, WEP to WPA3; firewalls, tunnels, intrusion detection (for reading) | 10 | 1 | 2 |
| [11_Finite_Fields](11_Finite_Fields/11_Finite_Fields_Lecture_Notes.pdf) | **Finite fields and polynomials**. GF(p), polynomials, long division, GF(2³), GF(2⁸), inverses (see the note below) | 15 | 19 | 7 |
| [12_AES](12_AES/12_AES_Lecture_Notes.pdf) | **Advanced Encryption Standard (AES)**. SubBytes, ShiftRows, MixColumns, AddRoundKey, key expansion, decryption | 18 | 16 | 7 |
| [13_Elliptic_Curves](13_Elliptic_Curves/13_Elliptic_Curves_Lecture_Notes.pdf) | **Elliptic curve cryptography (ECC)**. Adding points mod p and in GF(2⁴), key exchange, encryption, ECDSA | 14 | 16 | 5 |
| [14_Authentication](14_Authentication/14_Authentication_Lecture_Notes.pdf) | **Authentication procedures**. With and without a protected password, X.509 one-, two- and three-way, Lamport's one-time password, small number attack; MD5 (for reading) | 14 | 6 | 5 |
| [15_Malware](15_Malware/15_Malware_Lecture_Notes.pdf) | **Malicious software (malware)**. Viruses, worms, Trojan horses, rootkits, botnets, spyware, insider attacks | 10 | 3 | 4 |
| [16_Cybercrimes](16_Cybercrimes/16_Cybercrimes_Lecture_Notes.pdf) | **Cybercrimes and Turkish law**. Articles 243, 244, 245 and 245/A of the Turkish Penal Code, evidence | 7 | 1 | 6 |

**Midterm topics**

| Folder | Topic | Pages | Solved problems | Exam-type questions with answers |
|---|---|---|---|---|
| [01_Introduction](01_Introduction/01_Introduction_Lecture_Notes.pdf) | **Introduction to security**. Confidentiality, integrity, availability; attacks; access control matrix and lists; Bell–LaPadula; passwords; social engineering | 14 | 4 | 7 |
| [02_Physical_Security](02_Physical_Security/02_Physical_Security_Lecture_Notes.pdf) | **Physical security**. Locks, cards, QR codes, biometrics, password files with salt, ATMs (see the note below) | 9 | – | 5 |
| [03_Classical_Encryption](03_Classical_Encryption/03_Classical_Encryption_Lecture_Notes.pdf) | **Classical encryption**. Caesar, key phrase, Hill cipher, one-time pad, rail fence, columns, steganography | 14 | 18 | 3 |
| [04_Modular_Arithmetic](04_Modular_Arithmetic/04_Modular_Arithmetic_Lecture_Notes.pdf) | **Modular arithmetic**. Big powers mod n, prime numbers, Euclid, inverses, permutations | 12 | 14 | 4 |
| [05_DES](05_DES/05_DES_Lecture_Notes.pdf) | **DES: Data Encryption Standard**. One round bit by bit, S-boxes, round keys, decryption | 16 | 15 | 8 |
| [06_RSA](06_RSA/06_RSA_Lecture_Notes.pdf) | **RSA**. Making the keys, encryption, decryption | 9 | 8 | 4 |

- **Topic 2 (physical security)** is not in the list of final topics. But question 12 of the final problem session of 1 January 2026 asks about it.
- **Topic 11 (finite fields)** has no line of its own in the list of final topics. But AES and elliptic curves need it, and question 4 of the same problem session asks for a calculation with polynomials.
- **Topic 16 (cybercrimes)** has no slides. The course page only links [an article about the Turkish laws](https://advocateturkey.com/2026/05/08/turkish-cyber-crimes-law-cybercrime-offences-and-penalties-in-turkey/). The notes retell it, and the exam questions there are our own. It is not legal advice.

Inside a topic folder:

- `NN_<Topic>_Lecture_Notes.pdf`: the notes written for this topic
- `Course_Files/`: slides, handouts and examples from the course page. For topic 13, the 2025 versions are in `Older_version_2025/`.
- `12_AES/Class_Photos/`: the board on 3 December 2026
- `11_Finite_Fields/Homework_1/`: homework 1 with two study guides

`00_Course_Info/` has the two big PDFs, `Problem_Sessions/` (midterm 27.10.2025 and final 1.1.2026) and `Previous_Years/` (old exams, problem sessions and handouts of CMSE353).

## The colours

| Colour | Meaning |
|---|---|
| Orange | this step; a message on its way |
| Blue | a value we read; a public key |
| Green | the answer; right, allowed |
| Red | wrong; an attacker; a private key |
| Violet | extra: not in the lecture notes |
| Gray label "for reading" | the file or the slide says "for reading" |

## Exam questions: where are the answers?

A number like 8.4 is a solved problem. "Topic 8" means the section "Exam questions" at the end of that topic. The website has the same list with links, and the two big PDFs have it with page numbers.

| Paper | Where are the answers? |
|---|---|
| Final problem session, 1 January 2026 | Q1: topic 8, 8.4 · Q2: topic 8, 8.6 · Q3: topic 8, 8.8 · Q4: topic 12, 11.7 · Q5: topic 12, 12.15 · Q6: topic 9 · Q7: topic 9, 9.1 · Q8: topic 9, 9.2, 9.3 · Q9: topic 10 · Q10: topic 14 · Q11: topic 13, 13.11, 13.13 · Q12: topic 2 · Q13: topic 15 |
| Final exam, 3 January 2019 | Q1: topic 15 · Q2: 3.10 · Q3: 5.11 · Q4: 4.9 · Q5: topic 12, 12.11 · Q6: 6.7 · Q7: 14.1 · Q8: 14.6 · Q9: – · Q10: 9.2 |
| Final exam, 5 January 2018 | Q1: 15.1 · Q2: topic 3, 3.1 · Q3: 3.11 · Q4: 5.7 · Q5: 4.12 · Q6: 4.2 · Q7: 4.5 · Q8: 11.18 · Q9: 12.10 · Q10: 6.6 · Q11: 8.1 · Q12: 14.2 · Q13: – · Q14: – · Q15: topic 9, 9.3 |
| Midterm problem session, 27 October 2025 | Q1: topic 1 · Q2: topic 1 · Q3: 3.6 · Q4: topic 1, 1.1 · Q5: topic 1, 1.3 · Q6: 4.13 · Q7: topic 5 · Q8: topic 5 · Q9–Q10: topic 5 · Q11: topic 5 · Q12: topic 6 · Q13: topic 6, 6.1 · Q14: topic 6 · Q15: topic 6 · Q16: 4.6 · Q17: 4.2 · Q18: topic 4, 4.3 · Q19: topic 4, 4.4 · Q20: topic 4, 4.5 · Q21: 4.8 · Q22: topic 7 · Q23: topic 7, 7.3 · Q24: topic 8 · Q25: topic 8 · Q26: topic 8 |
| Midterm exam, December 2022 | Q1: topic 1 · Q2: topic 1 · Q3: 5.13 · Q4: 11.17 |
| Midterm exam, 13 November 2019 | Q1: topic 1 · Q2: topic 1 · Q3: 3.13 · Q4: 5.9 |
| Midterm exam, 28 November 2018 | Q1: 1.2 · Q2: 3.5 · Q3: 3.12 · Q4: 5.15 · Q5: 5.5 · Q6: topic 4, 4.10 · Q7: 12.5 |

A dash means: not a topic of this year.

## Corrections found while checking the material

The notes use the right values.

**Slides and handouts**

- **Introduction**, slide 51: `/usr/passwd` must be `/etc/passwd`. roberto has r, x on `/usr/bin/`, and backup has only r on `/etc/passwd`. Slide 72: signatures are usually made on the hash (the word "not" is missing), and SHA-1 gives 160 bits, not 256.
- **Locks**, slide 14: lockpicking gives an *unauthorized* entry.
- **Ch08_0, classical encryption**, p. 14: the keys of the one-time pad have wrong letters. In key 1, letter 12 is u. In key 2, letters 1, 3 and 36 are p, t and g. P. 16: the rail fence result has one A too many. P. 18: "of by-packet" must be "on by-products".
- **Ch08_1_1, modular arithmetic**, p. 4: −11 mod 8 is 5 mod 8, not −5 mod 8. P. 5: −4 mod 8 is 4. P. 21: gcd(73, 20) is B₃ = 1, and 11 is the inverse. P. 25: the result has nine numbers, (578632149).
- **Ch08_2, DES**, p. 10 and 17: it must be F(R(i−1), K(i)), not F(R(i), K(i)). P. 8: the second 28 in the table is 29. P. 20: 32 and 30 bits are different in this example, not 34 and 35. P. 22, Table 4.4, round 15: 27, not 33.
- **DES examples**, example 2: the 5th byte of K₁ is a1, not b1. Example 5: the first four bits go to S₁, and also to S₂ and S₈.
- **Ch8_4, RSA**, p. 7: 32 mod 91, not mod 92. P. 10: 7 is the public and 23 the private key, the names are exchanged. "Adelman" is Adleman.
- **SHA512_Part2**, p. 360: a block has 1024 bits, not 512. P. 361: the "circular left shift by one bit" belongs to SHA-1. In SHA-512 the four words are added.
- **Digital Signatures**, p. 4: the missing words are "unique sequence number". **Digital Signatures_Examples**, p. 1: h(x) = x mod 11, not 16 mod 11.
- **Link layer**, slide 63: static ARP tables do *not* stop MAC spoofing. **Transport layer**, slide 18: 65536ᵏ combinations, not 65536k.
- **Ch08_1_2, finite fields**, Table 4.7, iteration 2: B₂ = x⁴+x³+x+1, not x²+1. P. 17: gcd(73, 20) is B₃ = 1. P. 30: one rest that is not 0 does not prove that a polynomial is irreducible.
- **Ch08_3, AES**: "Joan Daemon" is Joan Daemen.
- **Elliptic curves**, key exchange example: 241G = O, not 240G, and 203(2,2), not 203(2,3).
- **Authentication Procedures**: "meet-in-the-middle" is man-in-the-middle. "Derived from the passport" is *password*. The result of MD5 is the last value CV_L, not the one before it, and one step changes one of the four *words*, not bytes.

**Old exams and problem sessions**

- **Final 2019, Q10**: 8·16 + 4 is 132, not 152. **Q7**: the printed solution also sends the password. It must not be sent.
- **Midterm session 2025, Q3**: "basalisk" is basilisk. **Q6**: the result has nine numbers, (578632149). **Q17**: "2137 mod 25" means 21³⁷ mod 25.
- **Problem session of January 2023**: "the 2nd 3 bits" of a MAC address are 3 bytes.

## What these notes leave out

- Electronic cash (final 2018 Q13, final 2019 Q9) and the group key exchange of Biswas (final 2018 Q14): not in this year's topics.
- The parts of the older handouts that are not in this year's files, for example the block cipher modes (ECB, CBC, CFB, OFB, CTR).
- Lab work.

## Sources from outside the course files

- Topic 2: the table of biometrics is from A. K. Jain, A. Ross, S. Prabhakar, "An introduction to biometric recognition", 2004.
- Topic 12: Problem 12.16 is the example of the AES standard, FIPS 197, Appendix B.
- Topic 16: the article above.

## Editing or rebuilding the notes

Everything is in `_notes_source/`:

- `NN_topic.tex`: the text of one topic. `cmpe455.sty`: the look.
- `data.py`: which topic belongs to which exam, the list `EXTRA` (violet label), and the list `EXAMS` (where each exam question is answered).
- `algos.py` runs the algorithms (DES, AES, SHA-512, Euclid, elliptic curves and more), and the `gen_*.py` files draw each step from the result.
- `check_answers.py`: checks the numbers a second time in another way (ready libraries, or try everything), and against the answers in the class material (3619 checks). It stops if one number is different, or if a problem that is not from class has no violet label.
- `make_site.py`: makes `index.html` and `notes/` from the PDFs.

`./build.sh` does all of it (about 3 minutes on 16 cores); `./build.sh 12_aes` rebuilds one topic, the two big PDFs and the website. It needs TeX Live, poppler (`pdfinfo`) and Python with pycryptodome, sympy, PyMuPDF and Pillow. After a rebuild, commit `index.html` and `notes/` together with the PDFs.
