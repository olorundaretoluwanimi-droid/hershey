#!/usr/bin/env python3
"""Episode 11 script (Season 2, Episode 1), v2 (31 Dec 2026): rewritten with the humanizer rules (no staged contrasts, no dramatic
one-line closers, no forced triads, no stock "This is the story of…" opener) and the Works Town handoff rules: every line has a
FACTS.md row, names that couldn't be checked for pronunciation aren't spoken (Murrie, Behman, Royer, Palmyra, Granada), no two
numbers side by side. Same line ids as v1, so the shot list still fits.
Each chapter opens on its year pressed into a chocolate tablet; the chapter's first line ("Philadelphia, 1876") is spoken over the card.
Output: audio/lines.json (AI33 narrator; respellings from SAY go to the voice, captions keep the real spelling) and script.md."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_0dPqNXnhg2bmxQv1WKDp'   # Storyteller Oxley, the series narrator
SAY = {'Dauphin': 'Daw-fin'}   # pronunciation table in FACTS.md
C = []
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))

# ── cold open · Chocolate Avenue ──
L('hook', 'h01', "In one Pennsylvania town, the streetlights are shaped like chocolate Kisses.",
  "In one Pennsylvania town,", "the streetlights are shaped like chocolate Kisses.")
L('hook', 'h02', "They line Chocolate Avenue, and on a warm day the whole street smells of cocoa.",
  "They line Chocolate Avenue,", "and on a warm day the whole street smells of cocoa.")
L('hook', 'h03', "Almost everything here was built by one man: the factory, the houses, the park and the school. When the Depression came, he went on building, so that the men in his town would have work.",
  "Almost everything here was built by one man:", "the factory, the houses, the park and the school.", "When the Depression came, he went on building,", "so that the men in his town would have work.")
L('hook', 'h04', "On the seventh of April, nineteen thirty-seven, his neighbours walked down Chocolate Avenue carrying clubs and baseball bats, and went into his factory after his own workers.",
  "On 7 April 1937, his neighbours walked down Chocolate Avenue", "carrying clubs and baseball bats,", "and went into his factory after his own workers.")
L('hook', 'h05', "The men with the clubs were dairy farmers from the countryside around the town, along with workers from the same factory.",
  "The men with the clubs were dairy farmers", "from the countryside around the town,", "along with workers from the same factory.")
L('hook', 'h06', "Sixty-five years later the town filled the streets again, this time to stop the company from being sold.",
  "65 years later the town filled the streets again,", "this time to stop the company from being sold.")
L('hook', 'h07', "The town is Hershey, Pennsylvania, and the man who built it was Milton Hershey. Twice, the people of his town fought for his company.",
  "The town is Hershey, Pennsylvania,", "and the man who built it was Milton Hershey.", "Twice, the people of his town fought for his company.")

# ── the channel title card (user, 1 Jan 2027: cold open → "This is Mill Town." on the title card → chapter 1) ──
L('title', 't00', "This is Mill Town.", "This is Mill Town.")

# ── 1876 · Three failures ──
L('y1876', 'a01', "Philadelphia, eighteen seventy-six.", "Philadelphia, 1876")
L('y1876', 'a02', "Milton Hershey was born in eighteen fifty-seven, on a farm in Derry Township, a few miles from where his town stands now.",
  "Milton Hershey was born in 1857,", "on a farm in Derry Township,", "a few miles from where his town stands now.")
L('y1876', 'a03', "His family were Mennonites. His father, Henry, chased one scheme after another and rarely stayed anywhere long, while his mother, Fanny, was strict and believed that work came first.",
  "His family were Mennonites.", "His father, Henry, chased one scheme after another", "and rarely stayed anywhere long,", "while his mother, Fanny, was strict", "and believed that work came first.")
L('y1876', 'a04', "Milton left school at about fourteen. After a job with a printer fell through, he spent four years as an apprentice to a candy maker in Lancaster, and that job stuck.",
  "Milton left school at about fourteen.", "After a job with a printer fell through,", "he spent four years as an apprentice", "to a candy maker in Lancaster, and that job stuck.")
L('y1876', 'a05', "When he was eighteen he opened his own candy shop in Philadelphia, in the year America turned a hundred. His mother and his aunt came to help him wrap the sweets.",
  "When he was eighteen he opened his own candy shop in Philadelphia,", "in the year America turned a hundred.", "His mother and his aunt came to help him wrap the sweets.")
L('y1876', 'a06', "The shop lasted about six years before it failed.", "The shop lasted about six years before it failed.")
L('y1876', 'a07', "He went west to Denver and worked for a candy maker there, where he learned that caramels made with fresh milk stayed soft and kept longer.",
  "He went west to Denver and worked for a candy maker there,", "where he learned that caramels made with fresh milk", "stayed soft and kept longer.")
L('y1876', 'a08', "After that he tried Chicago and New Orleans, and then New York, where his business lasted three years before it closed in eighteen eighty-six.",
  "After that he tried Chicago and New Orleans,", "and then New York, where his business lasted three years", "before it closed in 1886.")
L('y1876', 'a09', "He came home to Lancaster almost broke. His mother's family had lent him money before, and some of them wouldn't lend him any more.",
  "He came home to Lancaster almost broke.", "His mother's family had lent him money before,", "and some of them wouldn't lend him any more.")
L('y1876', 'a10', "So he started again, making caramels with fresh milk, and called it the Lancaster Caramel Company.",
  "So he started again, making caramels with fresh milk,", "and called it the Lancaster Caramel Company.")
L('y1876', 'a11', "This time the business worked. By the early eighteen-nineties it had two factories and more than thirteen hundred workers, and it was shipping caramels as far as England.",
  "This time the business worked.", "By the early 1890s it had two factories", "and more than 1,300 workers,", "and it was shipping caramels as far as England.")

# ── 1893 · The machines in Chicago ──
L('y1893', 'b01', "Chicago, eighteen ninety-three.", "Chicago, 1893")
L('y1893', 'b02', "That year Chicago held the World's Columbian Exposition. Viewers of our last episode have been here before: it's the fair where Bethlehem's giant axle turned the first Ferris wheel.",
  "That year Chicago held the World's Columbian Exposition.", "Viewers of our last episode have been here before:", "it's the fair where Bethlehem's giant axle", "turned the first Ferris wheel.")
L('y1893', 'b03', "Milton Hershey went to see it as a rich caramel maker. In one of the halls, a German company was showing machines that roasted cocoa beans, ground them and pressed the chocolate into bars in front of the crowd.",
  "Milton Hershey went to see it as a rich caramel maker.", "In one of the halls, a German company was showing machines", "that roasted cocoa beans, ground them", "and pressed the chocolate into bars in front of the crowd.")
L('y1893', 'b04', "He stood and watched them for hours, and when the fair closed he bought them and had them shipped to Lancaster.",
  "He stood and watched them for hours,", "and when the fair closed he bought them", "and had them shipped to Lancaster.")
L('y1893', 'b05', "At first he used the chocolate to coat his caramels. Milk chocolate was then a Swiss product, and the Swiss kept the recipe to themselves, so in America it was an expensive import.",
  "At first he used the chocolate to coat his caramels.", "Milk chocolate was then a Swiss product,", "and the Swiss kept the recipe to themselves,", "so in America it was an expensive import.")
L('y1893', 'b06', "Hershey decided that caramels were a fad and that chocolate would last. In nineteen hundred he sold the caramel company, the only business that had ever worked for him, for a million dollars.",
  "Hershey decided that caramels were a fad", "and that chocolate would last.", "In 1900 he sold the caramel company,", "the only business that had ever worked for him,", "for a million dollars.")
L('y1893', 'b07', "He kept the chocolate machines and went looking for milk.", "He kept the chocolate machines and went looking for milk.")

# ── 1903 · A cornfield in Derry Church ──
L('y1903', 'c01', "Derry Church, nineteen-oh-three.", "Derry Church, 1903")
L('y1903', 'c02', "He found it close to the farm where he'd been born. Derry Church was a crossroads in Dauphin County, with a church, a few houses and dairy farms on every side.",
  "He found it close to the farm where he'd been born.", "Derry Church was a crossroads in Dauphin County,", "with a church, a few houses", "and dairy farms on every side.")
L('y1903', 'c03', "Those farms could send fresh milk every day, the creeks had clean water, and a railroad line could bring in sugar and cocoa beans.",
  "Those farms could send fresh milk every day,", "the creeks had clean water,", "and a railroad line could bring in sugar and cocoa beans.")
L('y1903', 'c04', "Building began in a cornfield in the spring of nineteen-oh-three, on a factory that would grow into the largest chocolate plant in the world.",
  "Building began in a cornfield in the spring of 1903,", "on a factory that would grow into the largest chocolate plant in the world.")
L('y1903', 'c05', "Hershey still didn't know how to make milk chocolate, and nobody else in America did either. The Swiss used dried milk, because fresh milk spoils, but Hershey wanted to use it fresh.",
  "Hershey still didn't know how to make milk chocolate,", "and nobody else in America did either.", "The Swiss used dried milk, because fresh milk spoils,", "but Hershey wanted to use it fresh.")
L('y1903', 'c06', "He spent months experimenting, boiling milk and sugar slowly in vacuum kettles until they thickened, then working in the cocoa. It tasted a little tangy beside Swiss chocolate, and Americans liked it anyway.",
  "He spent months experimenting,", "boiling milk and sugar slowly in vacuum kettles until they thickened,", "then working in the cocoa.", "It tasted a little tangy beside Swiss chocolate,", "and Americans liked it anyway.")
L('y1903', 'c07', "The factory opened in nineteen-oh-five. He sold the bars for a nickel, cheap enough for almost anyone, and they sold.",
  "The factory opened in 1905.", "He sold the bars for a nickel,", "cheap enough for almost anyone, and they sold.")
L('y1903', 'c08', "A town grew up around the factory, and in February nineteen-oh-six a new post office there delivered its first mail under the name Hershey.",
  "A town grew up around the factory,", "and in February 1906 a new post office there", "delivered its first mail under the name Hershey.")

# ── 1909 · The perfect town ──
L('y1909', 'd01', "Hershey, nineteen-oh-nine.", "Hershey, 1909")
L('y1909', 'd02', "Hershey knew what company towns of the time looked like, with identical rented shacks and a company store at the end of the street, and he wanted his to be different.",
  "Hershey knew what company towns of the time looked like,", "with identical rented shacks", "and a company store at the end of the street,", "and he wanted his to be different.")
L('y1909', 'd03', "He laid out tree-lined streets with brick and stone houses, each a little different from its neighbour. Many had indoor bathrooms and central heating when plenty of American homes had neither, and workers could rent them or buy their own.",
  "He laid out tree-lined streets with brick and stone houses,", "each a little different from its neighbour.", "Many had indoor bathrooms and central heating", "when plenty of American homes had neither,", "and workers could rent them or buy their own.")
L('y1909', 'd04', "The main street was Chocolate Avenue, and the streets that crossed it were named for places where cocoa grows, like Java, Caracas and Trinidad.",
  "The main street was Chocolate Avenue,", "and the streets that crossed it were named", "for places where cocoa grows, like Java, Caracas and Trinidad.")
L('y1909', 'd05', "A trolley line ran out to the farms and the towns nearby. In nineteen-oh-seven he opened a park, where workers' families picnicked on Sunday afternoons. It's a theme park now, Hersheypark.",
  "A trolley line ran out to the farms and the towns nearby.", "In 1907 he opened a park,", "where workers' families picnicked on Sunday afternoons.", "It's a theme park now, Hersheypark.")
L('y1909', 'd06', "The same year, the factory began making a small drop of chocolate wrapped by hand in silver foil, the Hershey's Kiss.",
  "The same year, the factory began making a small drop of chocolate", "wrapped by hand in silver foil, the Hershey's Kiss.")
L('y1909', 'd07', "Milton had married late, in eighteen ninety-eight. His wife, Catherine Sweeney, was known to everyone as Kitty. They were devoted to each other, and they could not have children.",
  "Milton had married late, in 1898.", "His wife, Catherine Sweeney, was known to everyone as Kitty.", "They were devoted to each other,", "and they could not have children.")
L('y1909', 'd08', "In November nineteen-oh-nine they signed a deed of trust that set aside four hundred and eighty-six acres of farmland for a school for orphan boys. The first four boys arrived the next year and lived in the farmhouse where Milton was born.",
  "In November 1909 they signed a deed of trust", "that set aside 486 acres of farmland", "for a school for orphan boys.", "The first four boys arrived the next year", "and lived in the farmhouse where Milton was born.")
L('y1909', 'd09', "The town's archive keeps a cancelled check for three hundred dollars, made out to the White Star Line in December nineteen eleven. The archive says it was a deposit on a first-class cabin for the Titanic's first voyage.",
  "The town's archive keeps a cancelled check for $300,", "made out to the White Star Line in December 1911.", "The archive says it was a deposit on a first-class cabin", "for the Titanic's first voyage.")
L('y1909', 'd10', "Some historians doubt the check was for that ship. What's certain is that business called Hershey home early that spring, so he crossed on a German liner and was back in his town on the seventh of April, nineteen twelve, three days before the Titanic sailed.",
  "Some historians doubt the check was for that ship.", "What's certain is that business called Hershey home early that spring,", "so he crossed on a German liner and was back in his town", "on 7 April 1912,", "three days before the Titanic sailed.")
L('y1909', 'd11', "Kitty was often ill in those years, and she died in March nineteen fifteen. Milton Hershey never married again.",
  "Kitty was often ill in those years,", "and she died in March 1915.", "Milton Hershey never married again.")

# ── 1918 · He gave it all away ──
L('y1918', 'e01', "Hershey, nineteen eighteen.", "Hershey, 1918")
L('y1918', 'e02', "On the thirteenth of November, nineteen eighteen, two days after the First World War ended, Hershey quietly signed over his fortune.",
  "On 13 November 1918,", "two days after the First World War ended,", "Hershey quietly signed over his fortune.")
L('y1918', 'e03', "He handed over five thousand shares, his controlling stake in the Hershey Chocolate Company, worth about sixty million dollars at the time.",
  "He handed over 5,000 shares,", "his controlling stake in the Hershey Chocolate Company,", "worth about $60 million at the time.")
L('y1918', 'e04', "All of it went to the school's trust, so the orphan boys would own the chocolate company.",
  "All of it went to the school's trust,", "so the orphan boys would own the chocolate company.")
L('y1918', 'e05', "He told almost no one, and the newspapers only heard about it in nineteen twenty-three, when The New York Times reported the gift.",
  "He told almost no one,", "and the newspapers only heard about it in 1923,", "when The New York Times reported the gift.")
L('y1918', 'e06', "From then on, the company, the school and most of the town were bound together, and whatever happened to the chocolate would happen to all of them.",
  "From then on, the company, the school and most of the town", "were bound together,", "and whatever happened to the chocolate", "would happen to all of them.")

# ── 1930 · No breadlines ──
L('y1930', 'f01', "Hershey, nineteen thirty.", "Hershey, 1930")
L('y1930', 'f02', "The stock market crashed in nineteen twenty-nine. Factories closed across America, and by nineteen thirty-two about one worker in four had no job. There were breadlines in every city.",
  "The stock market crashed in 1929.", "Factories closed across America,", "and by 1932 about one worker in four had no job.", "There were breadlines in every city.")
L('y1930', 'f03', "People kept buying nickel chocolate bars, so the factory kept running. Hershey worried about the masons, carpenters and labourers who had built his town, and he started building again.",
  "People kept buying nickel chocolate bars,", "so the factory kept running.", "Hershey worried about the masons, carpenters and labourers", "who had built his town, and he started building again.")
L('y1930', 'f04', "The town's archive records how he is supposed to have explained it.", "The town's archive records how he is supposed to have explained it.")
L('y1930', 'f05', "I have brought about six hundred workmen to this town. If I don't provide work for them, I'll have to feed them. Therefore I have made up my mind that, since building materials are now at the lowest cost level, I am going to build.",
  "\"I have brought about six hundred workmen to this town.", "If I don't provide work for them, I'll have to feed them.", "Therefore I have made up my mind that,", "since building materials are now at the lowest cost level,", "I am going to build.\"")
L('y1930', 'f06', "He built a community building with a theatre whose ceiling is painted like a Venetian sky, then a school and a grand hotel on the hill. After that came a sports arena with no pillars in the way, and later a stadium.",
  "He built a community building with a theatre", "whose ceiling is painted like a Venetian sky,", "then a school and a grand hotel on the hill.", "After that came a sports arena with no pillars in the way,", "and later a stadium.")
L('y1930', 'f07', "People in Hershey still tell a story, which nobody can prove, about a foreman who told him a steam shovel on one of his sites did the work of forty men. Hershey is supposed to have said, take it off, and hire forty men.",
  "People in Hershey still tell a story, which nobody can prove,", "about a foreman who told him a steam shovel on one of his sites", "did the work of forty men.", "Hershey is supposed to have said, take it off, and hire forty men.")
L('y1930', 'f08', "He liked to say that nobody at his company lost a job because of the Depression, and that no salaries were cut.",
  "He liked to say that nobody at his company", "lost a job because of the Depression,", "and that no salaries were cut.")
L('y1930', 'f09', "On the factory floor it felt different. Hours were cut back and the yearly bonuses stopped, while the company went on making millions of dollars in profit every year of the Depression.",
  "On the factory floor it felt different.", "Hours were cut back and the yearly bonuses stopped,", "while the company went on making millions of dollars in profit", "every year of the Depression.")
L('y1930', 'f10', "The arena opened in December nineteen thirty-six. Four months later it would fill with a very different crowd.",
  "The arena opened in December 1936.", "Four months later it would fill with a very different crowd.")

# ── 1937 · The red handkerchief ──
L('y1937a', 'g01', "Hershey, nineteen thirty-seven.", "Hershey, 1937")
L('y1937a', 'g02', "In February nineteen thirty-seven, autoworkers in Flint, Michigan, ended a sit-down strike inside General Motors' plants. They had stayed at their machines for forty-four days, and they won. We told that story in episode three.",
  "In February 1937, autoworkers in Flint, Michigan,", "ended a sit-down strike inside General Motors' plants.", "They had stayed at their machines for 44 days, and they won.", "We told that story in Episode 3.")
L('y1937a', 'g03', "The news reached every factory in America, and workers everywhere started to think they could do the same.",
  "The news reached every factory in America,", "and workers everywhere started to think they could do the same.")
L('y1937a', 'g04', "In Hershey a union drive was already under way. In January, organisers for the new industrial union federation, the C.I.O., had met in secret at a firehouse in the next town down the road, and within weeks several hundred chocolate workers had signed up.",
  "In Hershey a union drive was already under way.", "In January, organisers for the new industrial union federation,", "the CIO, had met in secret at a firehouse", "in the next town down the road,", "and within weeks several hundred chocolate workers had signed up.")
L('y1937a', 'g05', "Their complaints were real. Hours changed from week to week and pay fell with them, foremen picked who got work, and the lines kept speeding up.",
  "Their complaints were real.", "Hours changed from week to week and pay fell with them,", "foremen picked who got work,", "and the lines kept speeding up.")
L('y1937a', 'g06', "In March the company agreed to a raise, to sixty cents an hour for men and forty-five for women. Then some of the union's organisers were laid off. The company called it the usual seasonal slowdown, and the union called it a broken promise.",
  "In March the company agreed to a raise,", "to sixty cents an hour for men and forty-five for women.", "Then some of the union's organisers were laid off.", "The company called it the usual seasonal slowdown,", "and the union called it a broken promise.")
L('y1937a', 'g07', "Milton Hershey was seventy-nine by then. The company was run day to day by its president, who had worked beside Hershey for more than forty years.",
  "Milton Hershey was seventy-nine by then.", "The company was run day to day by its president,", "who had worked beside Hershey for more than forty years.")
L('y1937a', 'g08', "At eleven in the morning on the second of April, the union's president, a man everyone called Bull, stood outside the factory and waved a red handkerchief.",
  "At eleven in the morning on 2 April,", "the union's president, a man everyone called Bull,", "stood outside the factory and waved a red handkerchief.")
L('y1937a', 'g09', "The machines inside were switched off, and within minutes the largest chocolate factory in the world was silent.",
  "The machines inside were switched off,", "and within minutes the largest chocolate factory in the world was silent.")
L('y1937a', 'g10', "Nobody agrees how many sat down. The union said twelve hundred and the company said four hundred, out of about three thousand people who worked there.",
  "Nobody agrees how many sat down.", "The union said 1,200 and the company said 400,", "out of about 3,000 people who worked there.")
L('y1937a', 'g11', "They sat in shifts, and a union kitchen fed them. Hundreds climbed onto the factory roofs above Chocolate Avenue, where the whole town could see them, and someone replaced the American flag with the union's.",
  "They sat in shifts, and a union kitchen fed them.", "Hundreds climbed onto the factory roofs above Chocolate Avenue,", "where the whole town could see them,", "and someone replaced the American flag with the union's.")
L('y1937a', 'g12', "By the next morning the strike was in The New York Times.", "By the next morning the strike was in The New York Times.")
L('y1937a', 'g13', "At first people in Hershey called it a family quarrel. Then the company's president said there would be no talks until the strikers came out, and they stayed where they were.",
  "At first people in Hershey called it a family quarrel.", "Then the company's president said there would be no talks", "until the strikers came out,", "and they stayed where they were.")

# ── 1937 · The milk ──
L('y1937b', 'k01', "Derry Township, April nineteen thirty-seven.", "Derry Township, April 1937")
L('y1937b', 'k02', "The factory had been built where it was because of the milk.", "The factory had been built where it was because of the milk.")
L('y1937b', 'k03', "Every day the dairy farms around Hershey sent it eight hundred thousand pounds of milk, which one historian worked out was enough for a city of a million people.",
  "Every day the dairy farms around Hershey sent it", "800,000 pounds of milk,", "which one historian worked out", "was enough for a city of a million people.")
L('y1937b', 'k04', "With the machines stopped, the milk had nowhere to go, and it couldn't wait. The cows still had to be milked twice a day, and for most of these farmers the Hershey check paid the bills.",
  "With the machines stopped, the milk had nowhere to go,", "and it couldn't wait.", "The cows still had to be milked twice a day,", "and for most of these farmers the Hershey check paid the bills.")
L('y1937b', 'k05', "On the fourth day the farmers went to talk to the strikers, and they agreed that the strikers would run the factory's creamery so the milk could be processed.",
  "On the fourth day the farmers went to talk to the strikers,", "and they agreed that the strikers would run the factory's creamery", "so the milk could be processed.")
L('y1937b', 'k06', "The next day, the Hershey milk trucks didn't come to collect it.", "The next day, the Hershey milk trucks didn't come to collect it.")
L('y1937b', 'k07', "That evening thousands of farmers and loyal workers gathered to support the company. One account puts the rally inside the new Hershey Arena, the building Milton Hershey had put up to keep men in work, and another describes a march through the next town.",
  "That evening thousands of farmers and loyal workers", "gathered to support the company.", "One account puts the rally inside the new Hershey Arena,", "the building Milton Hershey had put up to keep men in work,", "and another describes a march through the next town.")
L('y1937b', 'k08', "By eleven the next morning, the seventh, more than three thousand people were outside the factory. They told the strikers to come out by one o'clock or be thrown out.",
  "By eleven the next morning, the seventh,", "more than 3,000 people were outside the factory.", "They told the strikers to come out by one o'clock", "or be thrown out.")
L('y1937b', 'k09', "Inside, the union's leaders had already agreed to give up, and they asked the company's president to come out and calm the crowd.",
  "Inside, the union's leaders had already agreed to give up,", "and they asked the company's president to come out and calm the crowd.")
L('y1937b', 'k10', "He didn't come in time.", "He didn't come in time.")
L('y1937b', 'k11', "The crowd went in, farmers and loyal workers with clubs, baseball bats and hammers, and they outnumbered the strikers about four to one.",
  "The crowd went in, farmers and loyal workers", "with clubs, baseball bats and hammers,", "and they outnumbered the strikers about four to one.")
L('y1937b', 'k12', "The strikers were beaten in the halls and on the stairs, then driven out between lines of men on Chocolate Avenue. Their leaders were badly hurt. One organiser was hit with a baseball bat and another lost several teeth, and stones were thrown at them as they left.",
  "The strikers were beaten in the halls and on the stairs,", "then driven out between lines of men on Chocolate Avenue.", "Their leaders were badly hurt.", "One organiser was hit with a baseball bat and another lost several teeth,", "and stones were thrown at them as they left.")
L('y1937b', 'k13', "The papers disagreed about how many were hurt, from about twenty-five badly beaten to far more. At least dozens were injured.",
  "The papers disagreed about how many were hurt,", "from about 25 badly beaten to far more.", "At least dozens were injured.")
L('y1937b', 'k14', "Nobody was killed. The sit-down was over in an afternoon, and the machines started again.",
  "Nobody was killed.", "The sit-down was over in an afternoon, and the machines started again.")
L('y1937b', 'k15', "Each side had something to fear. The strikers were afraid of losing work they couldn't live without, and the farmers were afraid of losing the only buyer for their milk. Milton Hershey, who had given away his fortune and kept six hundred men building through the Depression, felt that his own town had turned on him.",
  "Each side had something to fear.", "The strikers were afraid of losing work they couldn't live without,", "and the farmers were afraid of losing the only buyer for their milk.", "Milton Hershey, who had given away his fortune", "and kept six hundred men building through the Depression,", "felt that his own town had turned on him.")
L('y1937b', 'k16', "The men who broke the strike were Hershey's neighbours, the farmers who sold him their milk and the workers from his own factory.",
  "The men who broke the strike were Hershey's neighbours,", "the farmers who sold him their milk", "and the workers from his own factory.")

# ── 1939 · The vote ──
L('y1939', 'm01', "Hershey, nineteen thirty-nine.", "Hershey, 1939")
L('y1939', 'm02', "The union survived the beating.", "The union survived the beating.")
L('y1939', 'm03', "After the strike, the new federal labor board ordered a vote, and a union of loyal workers with close ties to the company won it. The board threw the result out and ordered a second vote.",
  "After the strike, the new federal labor board ordered a vote,", "and a union of loyal workers with close ties to the company won it.", "The board threw the result out and ordered a second vote.")
L('y1939', 'm04', "This time the workers chose the Bakery and Confectionery Workers. The labor board made it official on the thirty-first of March, nineteen thirty-nine, almost two years after the farmers stormed the factory, as Local four sixty-four.",
  "This time the workers chose the Bakery and Confectionery Workers.", "The labor board made it official on 31 March 1939,", "almost two years after the farmers stormed the factory,", "as Local 464.")
L('y1939', 'm05', "The first contract brought paid vacations, better overtime pay and a fair way to settle complaints, much of what the sit-down had been about.",
  "The first contract brought paid vacations, better overtime pay", "and a fair way to settle complaints,", "much of what the sit-down had been about.")
L('y1939', 'm06', "In nineteen thirty-seven, the year of the strike, the Army had also come to Hershey with a strange order, for a chocolate bar that could survive the heat and would taste only a little better than a boiled potato. That's Wednesday's story.",
  "In 1937, the year of the strike, the Army had also come to Hershey", "with a strange order, for a chocolate bar that could survive the heat", "and would taste only a little better than a boiled potato.", "That's Wednesday's story.")
L('y1939', 'm07', "Milton Hershey died in his own town on the thirteenth of October, nineteen forty-five, at the age of eighty-eight.",
  "Milton Hershey died in his own town on 13 October 1945,", "at the age of eighty-eight.")
L('y1939', 'm08', "He had very little left of his own, because he had already given it away, and the company and the town's future belonged to the trust.",
  "He had very little left of his own,", "because he had already given it away,", "and the company and the town's future belonged to the trust.")

# ── 2002 · Not for sale ──
L('y2002', 'n01', "Hershey, two thousand and two.", "Hershey, 2002")
L('y2002', 'n02', "Fifty-seven years after his death, the trust was still in charge. The orphan school had become the Milton Hershey School, for boys and girls from poor families, and the trust still held about three-quarters of the votes in the company.",
  "57 years after his death, the trust was still in charge.", "The orphan school had become the Milton Hershey School,", "for boys and girls from poor families,", "and the trust still held about three-quarters of the votes in the company.")
L('y2002', 'n03', "In two thousand and two the trustees decided that this was too risky. Most of the school's money sat in one company's stock, and a bad decade for chocolate would hurt the school, so they decided to sell.",
  "In 2002 the trustees decided that this was too risky.", "Most of the school's money sat in one company's stock,", "and a bad decade for chocolate would hurt the school,", "so they decided to sell.")
L('y2002', 'n04', "On the twenty-fifth of July they announced that the Hershey company was for sale, and the stock went up by a quarter in a single day.",
  "On 25 July they announced that the Hershey company was for sale,", "and the stock went up by a quarter in a single day.")
L('y2002', 'n05', "In the town, people knew what a sale could mean. A new owner from somewhere else might move the headquarters away, or close the factory on Chocolate Avenue for a cheaper one, as they had seen happen in other towns.",
  "In the town, people knew what a sale could mean.", "A new owner from somewhere else might move the headquarters away,", "or close the factory on Chocolate Avenue for a cheaper one,", "as they had seen happen in other towns.")
L('y2002', 'n06', "Within days, hundreds of people came out for a rally, wearing buttons and carrying signs that said the company was not for sale.",
  "Within days, hundreds of people came out for a rally,", "wearing buttons and carrying signs", "that said the company was not for sale.")
L('y2002', 'n07', "The union's leader, Bruce Hummel, had grown up at the Milton Hershey School himself. He stood up for the factory workers, the grandchildren of the men who had been driven out in nineteen thirty-seven.",
  "The union's leader, Bruce Hummel,", "had grown up at the Milton Hershey School himself.", "He stood up for the factory workers,", "the grandchildren of the men who had been driven out in 1937.")
L('y2002', 'n08', "He told the crowd that this was wrong, and that this was not how you treat people.",
  "He told the crowd that this was wrong,", "and that this was not how you treat people.")
L('y2002', 'n09', "This time the union and the rest of the town were on the same side, and both wanted to keep the company.",
  "This time the union and the rest of the town were on the same side,", "and both wanted to keep the company.")
L('y2002', 'n10', "Pennsylvania's attorney general, Mike Fisher, went to court to stop the sale. A county judge, Warren Morgan, granted a temporary order and wrote that the trustees had shown a capriciousness that is an abuse of their discretion.",
  "Pennsylvania's attorney general, Mike Fisher, went to court to stop the sale.", "A county judge, Warren Morgan, granted a temporary order", "and wrote that the trustees had shown", "\"a capriciousness that is an abuse of their discretion.\"")
L('y2002', 'n11', "The bids came in anyway, and the best was from the Chicago chewing-gum maker Wrigley, at twelve and a half billion dollars.",
  "The bids came in anyway,", "and the best was from the Chicago chewing-gum maker Wrigley,", "at $12.5 billion.")
L('y2002', 'n12', "On the night of the seventeenth of September, the seventeen trustees met to decide. Ten of them voted to stop the sale, and seven voted to go ahead.",
  "On the night of 17 September, the seventeen trustees met to decide.", "Ten of them voted to stop the sale,", "and seven voted to go ahead.")
L('y2002', 'n13', "They had turned down twelve and a half billion dollars, and when the news reached Hershey the town celebrated.",
  "They had turned down $12.5 billion,", "and when the news reached Hershey the town celebrated.")
L('y2002', 'n14', "Within two months, ten of the trustees had agreed to step down. Pennsylvania also changed its law, so that a charity couldn't sell a company like this one without a court weighing what the sale would do to the town.",
  "Within two months, ten of the trustees had agreed to step down.", "Pennsylvania also changed its law,", "so that a charity couldn't sell a company like this one", "without a court weighing what the sale would do to the town.")
L('y2002', 'n15', "Sixty-five years apart, the same town had fought twice, first against a strike and then against a sale, both times for a company it couldn't imagine living without.",
  "65 years apart, the same town had fought twice,", "first against a strike and then against a sale,", "both times for a company it couldn't imagine living without.")

# ── 2012 · The old factory goes quiet ──
L('y2012', 'p01', "West Hershey, twenty twelve.", "West Hershey, 2012")
L('y2012', 'p02', "Keeping the company in Hershey didn't keep everything as it was. In two thousand and seven it announced a new plant a mile or so west of town, faster and cheaper to run.",
  "Keeping the company in Hershey didn't keep everything as it was.", "In 2007 it announced a new plant a mile or so west of town,", "faster and cheaper to run.")
L('y2012', 'p03', "The work moved there in twenty twelve, and the old factory on Chocolate Avenue closed a hundred and seven years after it opened. About five hundred jobs went with it.",
  "The work moved there in 2012,", "and the old factory on Chocolate Avenue closed", "107 years after it opened.", "About 500 jobs went with it.")
L('y2012', 'p04', "Most of the old factory was knocked down, including the buildings where the strikers had sat and where the crowd broke in. Some of what was left became offices.",
  "Most of the old factory was knocked down,", "including the buildings where the strikers had sat", "and where the crowd broke in.", "Some of what was left became offices.")
L('y2012', 'p05', "The two smokestacks were kept, with HERSHEY and COCOA spelled down their sides in white letters, and they still stand over Chocolate Avenue.",
  "The two smokestacks were kept,", "with HERSHEY and COCOA spelled down their sides in white letters,", "and they still stand over Chocolate Avenue.")

# ── Today · The trust ──
L('today', 'r01', "Hershey, today.", "Hershey, today")
L('today', 'r02', "The twenty twenty census counted thirteen thousand, eight hundred and fifty-eight people in Hershey, which has never been a city.",
  "The 2020 census counted 13,858 people in Hershey,", "which has never been a city.")
L('today', 'r03', "The company is still here making chocolate, and the trust still controls it, as Milton Hershey arranged in nineteen eighteen.",
  "The company is still here making chocolate,", "and the trust still controls it,", "as Milton Hershey arranged in 1918.")
L('today', 'r04', "The trust is now worth more than twenty billion dollars. It pays for about two thousand two hundred children to attend the Milton Hershey School free of charge, from the early grades to the end of high school.",
  "The trust is now worth more than $20 billion.", "It pays for about 2,200 children to attend the Milton Hershey School", "free of charge, from the early grades to the end of high school.")
L('today', 'r05', "Some people think it spends too little of that money on the children, and some former students have sued over how they were treated, while others say the school saved their lives.",
  "Some people think it spends too little of that money on the children,", "and some former students have sued over how they were treated,", "while others say the school saved their lives.")
L('today', 'r06', "In nineteen sixty-three the streetlights on Chocolate Avenue were changed to the shape of a Kiss, some wrapped in foil and some unwrapped. People here call them Hinkle's Twinkles, after the company president who wanted them.",
  "In 1963 the streetlights on Chocolate Avenue", "were changed to the shape of a Kiss,", "some wrapped in foil and some unwrapped.", "People here call them Hinkle's Twinkles,", "after the company president who wanted them.")
L('today', 'r07', "And on a warm day, the air on Chocolate Avenue still smells of cocoa.", "And on a warm day,", "the air on Chocolate Avenue still smells of cocoa.")

# ── close · the season ──
L('close', 's01', "In nineteen thirty-seven the town fought for its company, and in two thousand and two it did so again and won.",
  "In 1937 the town fought for its company,", "and in 2002 it did so again and won.")
L('close', 's02', "Not every town got that chance. In South Bend, Indiana, the company left, and what happened to its workers' pensions changed the law for millions of Americans.",
  "Not every town got that chance.", "In South Bend, Indiana, the company left,", "and what happened to its workers' pensions", "changed the law for millions of Americans.")
L('close', 's03', "That's next Sunday on Mill Town.", "That's next Sunday on Mill Town.")
L('close', 's04', "This season we're following the towns that fought back, all the way to the summer of eighteen seventy-seven, when a whole country stopped the trains.",
  "This season we're following the towns that fought back,", "all the way to the summer of 1877,", "when a whole country stopped the trains.")

def say(s):
    for a, b in SAY.items(): s = s.replace(a, b)
    return s
os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V, text=say(sp), shown=sp, subs=su) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · Chocolate Avenue', 'title': 'Title card', 'y1876': '1876 · Three failures', 'y1893': '1893 · The machines in Chicago',
         'y1903': '1903 · A cornfield in Derry Church', 'y1909': '1909 · The perfect town', 'y1918': '1918 · He gave it all away',
         'y1930': '1930 · No breadlines', 'y1937a': '1937 · The red handkerchief', 'y1937b': '1937 · The milk', 'y1939': '1939 · The vote',
         'y2002': '2002 · Not for sale', 'y2012': '2012 · The old factory goes quiet', 'today': 'Today · The trust', 'close': 'Next time'}
out, last = ['# Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike — script (v2)', '',
             'Mill Town, Season 2, Episode 1. Each chapter opens on its year pressed into a chocolate tablet over the place; the Mill Town Season 2 title card ("This is Mill Town.") sits between the cold open and chapter 1.', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    out.append(f'**{i}** ' + ' '.join(su))
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 140:.1f} min of speech')
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 66]; print('long caption lines:', long)
