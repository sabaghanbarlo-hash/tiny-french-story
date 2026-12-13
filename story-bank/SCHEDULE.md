# Tiny French - posting calendar (Nov 7 - Dec 6, 2026)

Every script posts at 14:00 UTC (17:30 Tehran, 15:00 Paris) on the date in its file name. The daily refill workflow renders each one about 4 days earlier and puts it in the posting queue.
To move a Reel to another day, rename its two files (`.txt` and `.caption`) with the new date. To add a Reel, drop in `YYYYMMDD1400-name.txt` + `.caption`. To skip one, delete both files.

| # | Date | Pillar | Title | Hook |
|---|---|---|---|---|
| 1 | Sat Nov 07 | Travel | Ordering a Coffee | Order a coffee in France like a local ☕🇫🇷 |
| 2 | Sun Nov 08 | Bugaboo & Cat | The Croissant Thief | Bugaboo & Cat vs. the Croissant Thief 🥐🦸 |
| 3 | Mon Nov 09 | Travel | Taking a Taxi | Taking a taxi in Paris? Say THIS 🚕🇫🇷 |
| 4 | Tue Nov 10 | Actually say | 5 Ways to Say You're Welcome | 5 ways French people actually say "you're welcome" 🙏🇫🇷 |
| 5 | Wed Nov 11 | Conversation | Talking About Your Family | Talk about your family in French 👨‍👩‍👧🇫🇷 (it's easier than you think) |
| 6 | Thu Nov 12 | Mistakes | Never Say Je Suis Faim | Never say "je suis faim" ❌ Say this instead ✅ |
| 7 | Fri Nov 13 | Culture | Friday the 13th | For many French people, Friday the 13th = GOOD luck 🍀🇫🇷 |
| 8 | Sat Nov 14 | Travel | At the Market | Shopping at a French market? Say THIS 🍎🇫🇷 |
| 9 | Sun Nov 15 | Bugaboo & Cat | The Lost Umbrella | Bugaboo loses her umbrella 😂☔ (and a dog finds it) |
| 10 | Mon Nov 16 | Travel | At the Pharmacy | Feeling sick in France? Say THIS at the pharmacy 💊🇫🇷 |
| 11 | Tue Nov 17 | Actually say | When You Don't Understand | Can't follow a French conversation? Use these 5 lifesavers 🛟🇫🇷 |
| 12 | Wed Nov 18 | Conversation | What Do You Do? | How to say what you do in French 💼🇫🇷 |
| 13 | Thu Nov 19 | Mistakes | Tu or Vous? | TU or VOUS? Get this wrong and it gets awkward 😬🇫🇷 |
| 14 | Fri Nov 20 | Culture | Always Say Bonjour | In France, walking into a shop WITHOUT saying this is rude 😳🇫🇷 |
| 15 | Sat Nov 21 | Travel | Food Allergies | Food allergy in France? Say this at the restaurant 🍽️🇫🇷 |
| 16 | Sun Nov 22 | Bugaboo & Cat | Who Stole the Cheese? | Who stole the cheese? 🧀 Bugaboo & Cat investigate |
| 17 | Mon Nov 23 | Travel | Checking Into a Hotel | Checking into a hotel in France? 🏨🇫🇷 Say this |
| 18 | Tue Nov 24 | Actually say | 5 Ways to Say Cool | Sound more French: 5 casual ways to say "cool" 😎🇫🇷 |
| 19 | Wed Nov 25 | Conversation | Talking About the Weather | Small talk in French = talk about the weather ☁️🇫🇷 |
| 20 | Thu Nov 26 | Mistakes | False Friends | These 4 French words DON'T mean what you think 😳🇫🇷 |
| 21 | Fri Nov 27 | Travel | Black Friday Shopping | Black Friday shopping in France? 🛍️🇫🇷 Say THIS |
| 22 | Sat Nov 28 | Culture | At the Cheese Shop | Cheese shop in France? 🧀🇫🇷 Ask for this |
| 23 | Sun Nov 29 | Bugaboo & Cat | The Lost Kitten | Bugaboo & Cat find a lost kitten 🐱💔 |
| 24 | Mon Nov 30 | Travel | Taking the Metro | Taking the Paris metro? Say THIS 🚇🇫🇷 |
| 25 | Tue Dec 01 | Actually say | 5 Ways to Say Goodbye | Stop saying only "au revoir" 👋 Say goodbye like a French person |
| 26 | Wed Dec 02 | Conversation | Happy Birthday | How to say "happy birthday" + talk about your birthday 🎂🇫🇷 |
| 27 | Thu Dec 03 | Mistakes | I Miss You | "I miss you" in French is BACKWARDS 💔🇫🇷 |
| 28 | Fri Dec 04 | Culture | At the Christmas Market | At a French Christmas market 🎄🇫🇷 Say this |
| 29 | Sat Dec 05 | Travel | Ordering a Crêpe | Order a crêpe in France 🥞🇫🇷 Say THIS |
| 30 | Sun Dec 06 | Bugaboo & Cat | Saving Christmas | Bugaboo & Cat save Christmas 🎅🎄 |

## Card Reels (new format, file names end in `-card`)

Four card Reels post at 16:00 UTC on days that have no 18:00 scene Reel. They are rendered by `tiny-scene-reels/cards` and queued like the others.

| Date | Name | Hook |
|---|---|---|
| Wed Dec 23 | pomme-de-terre-card | Apple + of + earth = ? 🍎🌍 |
| Sat Dec 26 | soixante-dix-twist-card | 70 in French is NOT what you think 🔢 |
| Tue Dec 29 | whatsthis-fruits-card | Know these 5 fruits 🍓🍋 |
| Sun Jan 03 | quiz-avoir-card | In French you HAVE hunger 🍽️ |

## Carousel posts (`bank-post/`)

French-flavoured image carousels (fairytale and bakery themes) posted by `daily-post.yml` (Tue, Thu, Sat 16:00 UTC) in file-name order; posted names are in `posted-post.txt`. Needs the `IG_ACCOUNT` variable (already used by the Reels).

## More cards and carousels (added Dec 13)

The regular Reels in this folder end on Jan 5. These four cards (16:00 UTC, every 3 days) continue the plan after that. They are rendered by `tiny-scene-reels/cards`.

| Name | Type | Caption hook |
|---|---|---|
| 202701061600-arc-en-ciel-card | compound | Bow + in + sky = ? 🌈 |
| 202701091600-quiz-couleurs-card | quiz | 4 colors in French. Can you get 4/4? 🎨 |
| 202701121600-whatsthis-bakery-card | what's this | 6 words you need at a French bakery 🥖 |
| 202701151600-porte-monnaie-card | compound | Carries + change = ? 👛 |

Four more carousels in `bank-post/` (Tue, Thu, Sat 16:00 UTC): 03 school, 04 seaside, 05 detective, 06 magic cartoons. That is 6 carousels, 2 weeks.

The same card scripts also run on YouTube as Shorts (see `tiny-french-youtube`, `cards/` folder and `PLAN.md`). The French was written with AI help: have a French speaker check new lines before they post.
