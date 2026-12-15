#!/usr/bin/env python3
"""Episode 11 script (Season 2, Episode 1), research/plan.pdf: "The town that fought for its boss. Twice." Hershey, Pennsylvania:
the 1937 sit-down strike broken by dairy farmers and loyal workers, and the 2002 fight to stop the company being sold.
Each chapter opens on its year pressed into a chocolate tablet over the place (the chapter's first line, "Philadelphia, 1876", is
spoken over the card). No chapter ends on a question. No "This is Mill Town" line: the Season 2 title card plays with its sound only.
Output: audio/lines.json (AI33 narrator) and script.md. Every fact is in FACTS.md.
Entry: id, chapter, text (spoken, numbers as words), subs (caption lines, digits)."""
import json, os
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = 'elevenlabs_0dPqNXnhg2bmxQv1WKDp'   # Storyteller Oxley, the series narrator
C = []
def L(ch, i, spoken, *subs): C.append((ch, i, spoken, list(subs)))

# ── cold open · Chocolate Avenue ──
L('hook', 'h01', "There is a town in Pennsylvania where the streetlights are shaped like chocolate Kisses.",
  "There is a town in Pennsylvania", "where the streetlights are shaped like chocolate Kisses.")
L('hook', 'h02', "The main street is Chocolate Avenue. Its side streets are named for cocoa beans. On a warm day, the air smells of chocolate.",
  "The main street is Chocolate Avenue.", "Its side streets are named for cocoa beans.", "On a warm day, the air smells of chocolate.")
L('hook', 'h03', "One man built almost all of it. The factory, the houses, the trolley, the park, the school, the hotel. When the Depression came, he kept on building, so the men here would have work.",
  "One man built almost all of it.", "The factory, the houses, the trolley,", "the park, the school, the hotel.", "When the Depression came, he kept on building,", "so the men here would have work.")
L('hook', 'h04', "And on the seventh of April, nineteen thirty-seven, his neighbours came down Chocolate Avenue with clubs and baseball bats, and went into his factory after his own workers.",
  "And on 7 April 1937, his neighbours came down Chocolate Avenue", "with clubs and baseball bats,", "and went into his factory after his own workers.")
L('hook', 'h05', "They weren't police. They weren't hired guards. They were dairy farmers, and men who worked the same machines.",
  "They weren't police. They weren't hired guards.", "They were dairy farmers,", "and men who worked the same machines.")
L('hook', 'h06', "Sixty-five years later, the same town filled the streets again. This time, to stop the company from being sold.",
  "65 years later, the same town filled the streets again.", "This time, to stop the company from being sold.")
L('hook', 'h07', "This is the story of Hershey, Pennsylvania, and of Milton Hershey, the man who built it. The town that fought for its boss. Twice.",
  "This is the story of Hershey, Pennsylvania,", "and of Milton Hershey, the man who built it.", "The town that fought for its boss. Twice.")

# ── 1876 · Three failures ──
L('y1876', 'a01', "Philadelphia, eighteen seventy-six.", "Philadelphia, 1876")
L('y1876', 'a02', "Milton Hershey was born in eighteen fifty-seven, on a farm in Derry Township, Pennsylvania, a few miles from where his town would stand.",
  "Milton Hershey was born in 1857,", "on a farm in Derry Township, Pennsylvania,", "a few miles from where his town would stand.")
L('y1876', 'a03', "His family were Mennonites. His father, Henry, was a dreamer who chased one scheme after another and never stayed long. His mother, Fanny, was the opposite: strict, careful, and certain that work came first.",
  "His family were Mennonites.", "His father, Henry, was a dreamer who chased one scheme after another", "and never stayed long.", "His mother, Fanny, was the opposite:", "strict, careful, and certain that work came first.")
L('y1876', 'a04', "Milton left school at about fourteen. A job with a printer didn't last. Then he was apprenticed to a candy maker in Lancaster, Joseph Royer, for four years. That one stuck.",
  "Milton left school at about fourteen.", "A job with a printer didn't last.", "Then he was apprenticed to a candy maker in Lancaster,", "Joseph Royer, for four years. That one stuck.")
L('y1876', 'a05', "At eighteen, in eighteen seventy-six, the year America turned a hundred, he opened his own candy shop in Philadelphia. His mother and his aunt came to help him wrap the sweets.",
  "At eighteen, in 1876, the year America turned a hundred,", "he opened his own candy shop in Philadelphia.", "His mother and his aunt came to help him wrap the sweets.")
L('y1876', 'a06', "It lasted about six years. Then it failed.", "It lasted about six years. Then it failed.")
L('y1876', 'a07', "He went west, to Denver, and worked for a candy maker there. That's where he learned something that would change everything. Caramels made with fresh milk stayed soft, and tasted better, and kept longer.",
  "He went west, to Denver, and worked for a candy maker there.", "That's where he learned something that would change everything.", "Caramels made with fresh milk stayed soft,", "and tasted better, and kept longer.")
L('y1876', 'a08', "He tried Chicago. He tried New Orleans. He tried New York, where his business lasted three years, and closed in eighteen eighty-six.",
  "He tried Chicago. He tried New Orleans.", "He tried New York, where his business lasted three years,", "and closed in 1886.")
L('y1876', 'a09', "He came home to Lancaster almost broke. His mother's family had lent him money before, and some of them wouldn't lend him any more.",
  "He came home to Lancaster almost broke.", "His mother's family had lent him money before,", "and some of them wouldn't lend him any more.")
L('y1876', 'a10', "So he tried one more time. Caramels, made with fresh milk. The Lancaster Caramel Company.",
  "So he tried one more time.", "Caramels, made with fresh milk.", "The Lancaster Caramel Company.")
L('y1876', 'a11', "This time it worked. By the early eighteen-nineties, it had two factories and more than thirteen hundred workers, and its caramels were shipped as far as England.",
  "This time it worked.", "By the early 1890s, it had two factories", "and more than 1,300 workers,", "and its caramels were shipped as far as England.")

# ── 1893 · The machines in Chicago ──
L('y1893', 'b01', "Chicago, eighteen ninety-three.", "Chicago, 1893")
L('y1893', 'b02', "In eighteen ninety-three, Chicago held a World's Fair, the World's Columbian Exposition. If you watched our last episode, you've been here before. This is the fair where Bethlehem's giant axle turned the first Ferris wheel.",
  "In 1893, Chicago held a World's Fair,", "the World's Columbian Exposition.", "If you watched our last episode, you've been here before.", "This is the fair where Bethlehem's giant axle", "turned the first Ferris wheel.")
L('y1893', 'b03', "Milton Hershey, now a rich caramel man, went to see it. In one of the great halls, a German company was showing machines that made chocolate. They roasted the beans, ground them, mixed them, and pressed the chocolate into bars, all in front of the crowd.",
  "Milton Hershey, now a rich caramel man, went to see it.", "In one of the great halls, a German company", "was showing machines that made chocolate.", "They roasted the beans, ground them, mixed them,", "and pressed the chocolate into bars,", "all in front of the crowd.")
L('y1893', 'b04', "Hershey stood and watched them for hours. When the fair was over, he bought them, and had them shipped to Lancaster.",
  "Hershey stood and watched them for hours.", "When the fair was over, he bought them,", "and had them shipped to Lancaster.")
L('y1893', 'b05', "At first, the chocolate was just a coating for his caramels. But in those years, milk chocolate was a Swiss secret. The Swiss made it, and they kept the recipe to themselves. In America it was a luxury, imported and expensive.",
  "At first, the chocolate was just a coating for his caramels.", "But in those years, milk chocolate was a Swiss secret.", "The Swiss made it, and they kept the recipe to themselves.", "In America it was a luxury, imported and expensive.")
L('y1893', 'b06', "Hershey believed caramels were a fad, and that chocolate was for good. So in nineteen hundred, he did something his family must have thought was mad. He sold the caramel company, the one thing that had ever worked for him, for one million dollars.",
  "Hershey believed caramels were a fad,", "and that chocolate was for good.", "So in 1900, he did something his family must have thought was mad.", "He sold the caramel company,", "the one thing that had ever worked for him,", "for one million dollars.")
L('y1893', 'b07', "He kept the chocolate machines. And he went looking for milk.",
  "He kept the chocolate machines.", "And he went looking for milk.")

# ── 1903 · A cornfield in Derry Church ──
L('y1903', 'c01', "Derry Church, nineteen-oh-three.", "Derry Church, 1903")
L('y1903', 'c02', "He found it where he'd started. Derry Church was a crossroads in the farmland of Dauphin County, close to the farm where he was born. A church, a few houses, and dairy farms in every direction.",
  "He found it where he'd started.", "Derry Church was a crossroads in the farmland of Dauphin County,", "close to the farm where he was born.", "A church, a few houses,", "and dairy farms in every direction.")
L('y1903', 'c03', "It had everything a milk chocolate factory needed. Fresh milk from the farms around it. Clean water from the creeks. A railroad line to bring in sugar and cocoa beans. And families who were used to hard work.",
  "It had everything a milk chocolate factory needed.", "Fresh milk from the farms around it.", "Clean water from the creeks.", "A railroad line to bring in sugar and cocoa beans.", "And families who were used to hard work.")
L('y1903', 'c04', "In the spring of nineteen-oh-three, in a cornfield, they started building. It would be the biggest chocolate factory in the world.",
  "In the spring of 1903, in a cornfield, they started building.", "It would be the biggest chocolate factory in the world.")
L('y1903', 'c05', "There was still one problem. Hershey didn't know how to make milk chocolate. Nobody in America did. Milk spoils. The Swiss used dried milk. Hershey wanted fresh milk, by the tank load.",
  "There was still one problem.", "Hershey didn't know how to make milk chocolate.", "Nobody in America did.", "Milk spoils. The Swiss used dried milk.", "Hershey wanted fresh milk, by the tank load.")
L('y1903', 'c06', "So he experimented, for months. He boiled milk and sugar slowly, in vacuum kettles, until it thickened, and then worked the cocoa in. The result tasted different from Swiss chocolate. A little tangy. Americans loved it anyway.",
  "So he experimented, for months.", "He boiled milk and sugar slowly, in vacuum kettles,", "until it thickened, and then worked the cocoa in.", "The result tasted different from Swiss chocolate.", "A little tangy. Americans loved it anyway.")
L('y1903', 'c07', "The factory opened in nineteen-oh-five. Hershey sold his chocolate cheaply, a nickel a bar, so almost anyone could buy one. And they did.",
  "The factory opened in 1905.", "Hershey sold his chocolate cheaply, a nickel a bar,", "so almost anyone could buy one. And they did.")
L('y1903', 'c08', "Around the factory, a town began to grow. In February nineteen-oh-six, a new post office delivered its first mail. Its name was Hershey.",
  "Around the factory, a town began to grow.", "In February 1906, a new post office delivered its first mail.", "Its name was Hershey.")

# ── 1909 · The perfect town ──
L('y1909', 'd01', "Hershey, nineteen-oh-nine.", "Hershey, 1909")
L('y1909', 'd02', "Hershey had seen the company towns of his time. Rows of identical shacks, rented from the boss, with a company store at the end of the street. He wanted something else.",
  "Hershey had seen the company towns of his time.", "Rows of identical shacks, rented from the boss,", "with a company store at the end of the street.", "He wanted something else.")
L('y1909', 'd03', "His town would have tree-lined streets, and houses of brick and stone, each a little different from the next. Many had indoor bathrooms, electric light and central heating, at a time when plenty of American homes had none of them. Workers could rent, or buy their own.",
  "His town would have tree-lined streets,", "and houses of brick and stone,", "each a little different from the next.", "Many had indoor bathrooms, electric light and central heating,", "at a time when plenty of American homes had none of them.", "Workers could rent, or buy their own.")
L('y1909', 'd04', "The main street was Chocolate Avenue. The streets that crossed it were named for places where cocoa grew: Java, Caracas, Granada, Trinidad.",
  "The main street was Chocolate Avenue.", "The streets that crossed it were named for places where cocoa grew:", "Java, Caracas, Granada, Trinidad.")
L('y1909', 'd05', "There was a trolley line out to the farms and the towns nearby. A bank. A department store. A zoo. And in nineteen-oh-seven, a park, where workers' families picnicked on Sunday afternoons. It's a theme park now. Hersheypark.",
  "There was a trolley line out to the farms and the towns nearby.", "A bank. A department store. A zoo.", "And in 1907, a park,", "where workers' families picnicked on Sunday afternoons.", "It's a theme park now. Hersheypark.")
L('y1909', 'd06', "That same year, nineteen-oh-seven, the factory started making a small drop of chocolate, wrapped by hand in silver foil. The Hershey's Kiss.",
  "That same year, 1907, the factory started making", "a small drop of chocolate, wrapped by hand in silver foil.", "The Hershey's Kiss.")
L('y1909', 'd07', "Milton Hershey had married late, in eighteen ninety-eight, to Catherine Sweeney. Everyone called her Kitty. They loved each other deeply, and they could not have children.",
  "Milton Hershey had married late, in 1898, to Catherine Sweeney.", "Everyone called her Kitty.", "They loved each other deeply,", "and they could not have children.")
L('y1909', 'd08', "So in November nineteen-oh-nine, they signed a deed of trust, and gave four hundred and eighty-six acres of farmland for a school. The Hershey Industrial School, for orphan boys. The first four boys arrived the next year. They lived in the farmhouse where Milton was born.",
  "So in November 1909, they signed a deed of trust,", "and gave 486 acres of farmland for a school.", "The Hershey Industrial School, for orphan boys.", "The first four boys arrived the next year.", "They lived in the farmhouse where Milton was born.")
L('y1909', 'd09', "In the town's archive, there's a cancelled check for three hundred dollars, written to the White Star Line on the eighteenth of December, nineteen eleven. The archive says it was a deposit for a first-class cabin on the Titanic's first voyage.",
  "In the town's archive, there's a cancelled check for $300,", "written to the White Star Line on 18 December 1911.", "The archive says it was a deposit", "for a first-class cabin on the Titanic's first voyage.")
L('y1909', 'd10', "Some historians doubt the check was for that ship. What's certain is that business called Hershey home early that spring, and he sailed on a German liner instead. He was back in his town on the seventh of April, nineteen twelve. The Titanic sailed three days later.",
  "Some historians doubt the check was for that ship.", "What's certain is that business called Hershey home early that spring,", "and he sailed on a German liner instead.", "He was back in his town on 7 April 1912.", "The Titanic sailed three days later.")
L('y1909', 'd11', "Kitty was often ill in those years. She died in March nineteen fifteen. Milton Hershey never married again.",
  "Kitty was often ill in those years.", "She died in March 1915.", "Milton Hershey never married again.")

# ── 1918 · He gave it all away ──
L('y1918', 'e01', "Hershey, nineteen eighteen.", "Hershey, 1918")
L('y1918', 'e02', "Three years after Kitty died, on the thirteenth of November, nineteen eighteen, two days after the First World War ended, Milton Hershey quietly signed over his fortune.",
  "Three years after Kitty died, on 13 November 1918,", "two days after the First World War ended,", "Milton Hershey quietly signed over his fortune.")
L('y1918', 'e03', "Five thousand shares. His controlling stake in the Hershey Chocolate Company. About sixty million dollars at the time.",
  "5,000 shares.", "His controlling stake in the Hershey Chocolate Company.", "About $60 million at the time.")
L('y1918', 'e04', "He gave it all to the school's trust. The orphan boys would own the chocolate company.",
  "He gave it all to the school's trust.", "The orphan boys would own the chocolate company.")
L('y1918', 'e05', "He told almost no one. The newspapers only found out five years later, in nineteen twenty-three, when The New York Times reported it.",
  "He told almost no one.", "The newspapers only found out five years later, in 1923,", "when The New York Times reported it.")
L('y1918', 'e06', "It meant something nobody in the town could have guessed. From then on, the company, the school, and most of the town around them were tied together in one knot. Whatever happened to the chocolate would happen to all of them.",
  "It meant something nobody in the town could have guessed.", "From then on, the company, the school,", "and most of the town around them were tied together in one knot.", "Whatever happened to the chocolate", "would happen to all of them.")

# ── 1930 · No breadlines ──
L('y1930', 'f01', "Hershey, nineteen thirty.", "Hershey, 1930")
L('y1930', 'f02', "In nineteen twenty-nine, the stock market crashed. Across America, factories closed. By nineteen thirty-two, about one worker in four had no job. Men stood in breadlines in every city.",
  "In 1929, the stock market crashed.", "Across America, factories closed.", "By 1932, about one worker in four had no job.", "Men stood in breadlines in every city.")
L('y1930', 'f03', "People still bought a nickel chocolate bar. The factory kept running. But Hershey worried about the men who built things, the masons, the carpenters, the labourers. So he started building.",
  "People still bought a nickel chocolate bar.", "The factory kept running.", "But Hershey worried about the men who built things,", "the masons, the carpenters, the labourers.", "So he started building.")
L('y1930', 'f04', "As the town's archive tells it, he explained it like this.", "As the town's archive tells it, he explained it like this.")
L('y1930', 'f05', "I have brought about six hundred workmen to this town. If I don't provide work for them, I'll have to feed them. Therefore I have made up my mind that, since building materials are now at the lowest cost level, I am going to build.",
  "\"I have brought about six hundred workmen to this town.", "If I don't provide work for them, I'll have to feed them.\"")
L('y1930', 'f06', "And he did. A community building with a theatre, with a ceiling painted like a Venetian sky. A school. A grand hotel on the hill. A sports arena with no pillars in the way, one of the biggest concrete roofs of its kind. Then a stadium.",
  "And he did. A community building with a theatre,", "with a ceiling painted like a Venetian sky.", "A school. A grand hotel on the hill.", "A sports arena with no pillars in the way,", "one of the biggest concrete roofs of its kind.", "Then a stadium.")
L('y1930', 'f07', "There's a story, told so often in Hershey that nobody can say for sure it happened, that he once saw a steam shovel digging on one of his building sites. The foreman told him it did the work of forty men. Hershey said, then take it off, and hire forty men.",
  "There's a story, told so often in Hershey", "that nobody can say for sure it happened,", "that he once saw a steam shovel digging on one of his building sites.", "The foreman told him it did the work of forty men.", "Hershey said, then take it off, and hire forty men.")
L('y1930', 'f08', "He liked to say that no man at his company lost his job because of the Depression, and that no salaries were cut.",
  "He liked to say that no man at his company", "lost his job because of the Depression,", "and that no salaries were cut.")
L('y1930', 'f09', "That was how it looked from the hill. On the factory floor, it looked different. The hours were cut back. The yearly bonuses stopped. And the company was still making money. Millions of dollars of profit, every year of the Depression.",
  "That was how it looked from the hill.", "On the factory floor, it looked different.", "The hours were cut back. The yearly bonuses stopped.", "And the company was still making money.", "Millions of dollars of profit, every year of the Depression.")
L('y1930', 'f10', "The arena, the last of the big buildings before the strike, opened in December nineteen thirty-six. Four months later, it would fill with a very different crowd.",
  "The arena, the last of the big buildings before the strike,", "opened in December 1936.", "Four months later, it would fill with a very different crowd.")

# ── 1937 · The red handkerchief ──
L('y1937a', 'g01', "Hershey, nineteen thirty-seven.", "Hershey, 1937")
L('y1937a', 'g02', "In February nineteen thirty-seven, in Flint, Michigan, autoworkers ended a sit-down strike inside General Motors' plants. They had sat at their machines for forty-four days, and they'd won. We told that story in episode three.",
  "In February 1937, in Flint, Michigan,", "autoworkers ended a sit-down strike inside General Motors' plants.", "They had sat at their machines for 44 days,", "and they'd won.", "We told that story in Episode 3.")
L('y1937a', 'g03', "The news went through every factory in America. If they could do it at General Motors, they could do it anywhere.",
  "The news went through every factory in America.", "If they could do it at General Motors,", "they could do it anywhere.")
L('y1937a', 'g04', "In Hershey, the union drive had already started. In January, organisers for the new industrial union federation, the C.I.O., held a secret meeting at a firehouse in Palmyra, the next town down the road. Within weeks, several hundred chocolate workers had signed up.",
  "In Hershey, the union drive had already started.", "In January, organisers for the new industrial union federation,", "the CIO, held a secret meeting at a firehouse in Palmyra,", "the next town down the road.", "Within weeks, several hundred chocolate workers had signed up.")
L('y1937a', 'g05', "They had real complaints. Hours that changed from week to week. Pay cut by the shorter hours. Foremen who decided who got work, and who didn't. And speed-ups on the lines.",
  "They had real complaints.", "Hours that changed from week to week.", "Pay cut by the shorter hours.", "Foremen who decided who got work, and who didn't.", "And speed-ups on the lines.")
L('y1937a', 'g06', "In March, the company agreed to a raise. Sixty cents an hour for men, forty-five for women. Then some of the union's organisers were laid off. The company called it the usual seasonal slowdown. The union called it a broken promise.",
  "In March, the company agreed to a raise.", "Sixty cents an hour for men, forty-five for women.", "Then some of the union's organisers were laid off.", "The company called it the usual seasonal slowdown.", "The union called it a broken promise.")
L('y1937a', 'g07', "Milton Hershey was seventy-nine. The company was run day to day by its president, William Murrie, who'd worked beside Hershey for more than forty years.",
  "Milton Hershey was seventy-nine.", "The company was run day to day by its president, William Murrie,", "who'd worked beside Hershey for more than forty years.")
L('y1937a', 'g08', "On the second of April, nineteen thirty-seven, at eleven in the morning, the union's president, Russell Behman, a man everyone called Bull, stood outside the factory and waved a red handkerchief.",
  "On 2 April 1937, at eleven in the morning,", "the union's president, Russell Behman,", "a man everyone called Bull,", "stood outside the factory and waved a red handkerchief.")
L('y1937a', 'g09', "Inside, the machines stopped. Within minutes, the biggest chocolate factory in the world was silent.",
  "Inside, the machines stopped.", "Within minutes, the biggest chocolate factory in the world was silent.")
L('y1937a', 'g10', "Nobody agrees how many sat down. The union said twelve hundred. The company said four hundred. Out of about three thousand people who worked there.",
  "Nobody agrees how many sat down.", "The union said 1,200. The company said 400.", "Out of about 3,000 people who worked there.")
L('y1937a', 'g11', "They sat in shifts. A union kitchen fed them. Hundreds climbed onto the factory roofs above Chocolate Avenue, where the whole town could see them. Someone took down the American flag and put up the union's flag.",
  "They sat in shifts. A union kitchen fed them.", "Hundreds climbed onto the factory roofs above Chocolate Avenue,", "where the whole town could see them.", "Someone took down the American flag", "and put up the union's flag.")
L('y1937a', 'g12', "The next morning, it was in The New York Times.", "The next morning, it was in The New York Times.")
L('y1937a', 'g13', "At first, people in Hershey called it a family quarrel. Then the company's president said there would be no talks until the strikers came out. And they stayed in.",
  "At first, people in Hershey called it a family quarrel.", "Then the company's president said", "there would be no talks until the strikers came out.", "And they stayed in.")

# ── 1937 · The milk ──
L('y1937b', 'k01', "Derry Township, April nineteen thirty-seven.", "Derry Township, April 1937")
L('y1937b', 'k02', "Remember why the factory was here. Milk.", "Remember why the factory was here. Milk.")
L('y1937b', 'k03', "Every day, the dairy farms around Hershey sent their milk to the factory. Eight hundred thousand pounds of it. Enough, one historian worked out, to supply a city of a million people.",
  "Every day, the dairy farms around Hershey sent their milk to the factory.", "800,000 pounds of it.", "Enough, one historian worked out,", "to supply a city of a million people.")
L('y1937b', 'k04', "With the machines stopped, the milk had nowhere to go. And milk doesn't wait. The farmers had cows to milk twice a day, every day, and a check from Hershey was how most of them paid their bills.",
  "With the machines stopped, the milk had nowhere to go.", "And milk doesn't wait.", "The farmers had cows to milk twice a day, every day,", "and a check from Hershey was how most of them paid their bills.")
L('y1937b', 'k05', "On the fourth day, the farmers went to talk to the strikers. They made a deal. The strikers would run the factory's creamery, so the milk could be processed.",
  "On the fourth day, the farmers went to talk to the strikers.", "They made a deal.", "The strikers would run the factory's creamery,", "so the milk could be processed.")
L('y1937b', 'k06', "The next day, the Hershey milk trucks didn't come to pick it up.", "The next day, the Hershey milk trucks didn't come to pick it up.")
L('y1937b', 'k07', "On the evening of the sixth of April, thousands of farmers and loyal workers gathered to stand up for the company. One account puts that rally inside the new Hershey Arena, the building Milton Hershey had put up so that men would keep their jobs. Another has them marching through Palmyra. Either way, the crowd was there for the company, and against the strike.",
  "On the evening of 6 April, thousands of farmers and loyal workers", "gathered to stand up for the company.", "One account puts that rally inside the new Hershey Arena,", "the building Milton Hershey had put up so that men would keep their jobs.", "Another has them marching through Palmyra.", "Either way, the crowd was there for the company,", "and against the strike.")
L('y1937b', 'k08', "The next morning, the seventh, more than three thousand people were outside the factory by eleven o'clock. They gave the strikers an ultimatum. Come out by one, or be thrown out.",
  "The next morning, the seventh,", "more than 3,000 people were outside the factory by eleven o'clock.", "They gave the strikers an ultimatum.", "Come out by one, or be thrown out.")
L('y1937b', 'k09', "Inside, the union's leaders had already agreed to give up. They asked the company's president to come out and calm the crowd.",
  "Inside, the union's leaders had already agreed to give up.", "They asked the company's president to come out and calm the crowd.")
L('y1937b', 'k10', "He didn't come in time.", "He didn't come in time.")
L('y1937b', 'k11', "The crowd went in. Farmers and loyal workers, with clubs, baseball bats and hammers. The strikers were outnumbered four to one.",
  "The crowd went in.", "Farmers and loyal workers,", "with clubs, baseball bats and hammers.", "The strikers were outnumbered four to one.")
L('y1937b', 'k12', "They were beaten in the halls and on the stairs, and driven out through a line of men on Chocolate Avenue. The union's leaders were beaten badly. One organiser was hit with a baseball bat. Another lost several teeth. Stones were thrown at them as they left.",
  "They were beaten in the halls and on the stairs,", "and driven out through a line of men on Chocolate Avenue.", "The union's leaders were beaten badly.", "One organiser was hit with a baseball bat.", "Another lost several teeth.", "Stones were thrown at them as they left.")
L('y1937b', 'k13', "How many were hurt depends on which paper you read. Some counted about twenty-five badly beaten. Others said far more. What's certain is that dozens were hurt.",
  "How many were hurt depends on which paper you read.", "Some counted about 25 badly beaten.", "Others said far more.", "What's certain is that dozens were hurt.")
L('y1937b', 'k14', "Nobody was killed. The sit-down was over in an afternoon. The machines started again.",
  "Nobody was killed.", "The sit-down was over in an afternoon.", "The machines started again.")
L('y1937b', 'k15', "It's worth saying what each side was afraid of. The strikers feared losing work they couldn't live without. The farmers feared losing the only buyer for their milk. And Milton Hershey, who had given away his fortune, and kept six hundred men building through the Depression, felt his own town had turned on him.",
  "It's worth saying what each side was afraid of.", "The strikers feared losing work they couldn't live without.", "The farmers feared losing the only buyer for their milk.", "And Milton Hershey, who had given away his fortune,", "and kept six hundred men building through the Depression,", "felt his own town had turned on him.")
L('y1937b', 'k16', "In the end, it wasn't the boss who broke the strike. It was the town.",
  "In the end, it wasn't the boss who broke the strike.", "It was the town.")

# ── 1939 · The vote ──
L('y1939', 'm01', "Hershey, nineteen thirty-nine.", "Hershey, 1939")
L('y1939', 'm02', "But the union didn't go away.", "But the union didn't go away.")
L('y1939', 'm03', "After the strike, the government's new labor board ordered a vote. The winner was a union of loyal workers, set up close to the company. The board threw that result out, and ordered a second vote.",
  "After the strike, the government's new labor board ordered a vote.", "The winner was a union of loyal workers,", "set up close to the company.", "The board threw that result out,", "and ordered a second vote.")
L('y1939', 'm04', "This time the workers chose a real union, the Bakery and Confectionery Workers. On the thirty-first of March, nineteen thirty-nine, almost two years after the farmers stormed the factory, the labor board made it official. Local four sixty-four.",
  "This time the workers chose a real union,", "the Bakery and Confectionery Workers.", "On 31 March 1939, almost two years after the farmers stormed the factory,", "the labor board made it official.", "Local 464.")
L('y1939', 'm05', "The first contract brought paid vacations, better overtime pay, and a fair way to settle complaints. The things the sit-down had been about, won with a vote instead.",
  "The first contract brought paid vacations, better overtime pay,", "and a fair way to settle complaints.", "The things the sit-down had been about,", "won with a vote instead.")
L('y1939', 'm06', "That same year, nineteen thirty-seven, the Army had come to Hershey with a strange order. A chocolate bar that would survive the heat, and taste only a little better than a boiled potato. That's Wednesday's story.",
  "That same year, 1937, the Army had come to Hershey with a strange order.", "A chocolate bar that would survive the heat,", "and taste only a little better than a boiled potato.", "That's Wednesday's story.")
L('y1939', 'm07', "Milton Hershey died on the thirteenth of October, nineteen forty-five, in his own town. He was eighty-eight.",
  "Milton Hershey died on 13 October 1945,", "in his own town. He was eighty-eight.")
L('y1939', 'm08', "He left almost nothing of his own. He'd already given it away. The company, and the town's future, belonged to the trust.",
  "He left almost nothing of his own.", "He'd already given it away.", "The company, and the town's future, belonged to the trust.")

# ── 2002 · Not for sale ──
L('y2002', 'n01', "Hershey, two thousand and two.", "Hershey, 2002")
L('y2002', 'n02', "Fifty-seven years later, the trust was still in charge. The orphan school had grown into the Milton Hershey School, for boys and girls from poor families. And the trust still controlled the company, with about three-quarters of the votes.",
  "57 years later, the trust was still in charge.", "The orphan school had grown into the Milton Hershey School,", "for boys and girls from poor families.", "And the trust still controlled the company,", "with about three-quarters of the votes.")
L('y2002', 'n03', "In two thousand and two, the trustees decided that was too risky. Most of the school's money was in one company's stock. If chocolate had a bad decade, the school would too. So, they said, the answer was to sell.",
  "In 2002, the trustees decided that was too risky.", "Most of the school's money was in one company's stock.", "If chocolate had a bad decade, the school would too.", "So, they said, the answer was to sell.")
L('y2002', 'n04', "On the twenty-fifth of July, they announced it. The Hershey company was for sale. In one day, the stock went up by a quarter.",
  "On 25 July, they announced it.", "The Hershey company was for sale.", "In one day, the stock went up by a quarter.")
L('y2002', 'n05', "In the town, people heard what that could mean. A new owner from somewhere else. Headquarters moved away. The factory on Chocolate Avenue, closed for a cheaper one. They'd seen it happen to other towns.",
  "In the town, people heard what that could mean.", "A new owner from somewhere else.", "Headquarters moved away.", "The factory on Chocolate Avenue, closed for a cheaper one.", "They'd seen it happen to other towns.")
L('y2002', 'n06', "So they fought. Within days, hundreds of people turned out for a rally. Workers, retirees, shop owners, graduates of the school. They wore buttons and carried signs that said the company was not for sale.",
  "So they fought.", "Within days, hundreds of people turned out for a rally.", "Workers, retirees, shop owners, graduates of the school.", "They wore buttons and carried signs", "that said the company was not for sale.")
L('y2002', 'n07', "The union's leader was a man named Bruce Hummel. He'd grown up in the Milton Hershey School himself. Now he stood up for the factory workers, the grandchildren of the men who'd been carried out in nineteen thirty-seven.",
  "The union's leader was a man named Bruce Hummel.", "He'd grown up in the Milton Hershey School himself.", "Now he stood up for the factory workers,", "the grandchildren of the men who'd been carried out in 1937.")
L('y2002', 'n08', "He told the crowd: This is wrong, and this is not how you treat people.",
  "He told the crowd:", "\"This is wrong, and this is not how you treat people.\"")
L('y2002', 'n09', "This time, the union and the loyal town were on the same side. Not against the company, but for it.",
  "This time, the union and the loyal town were on the same side.", "Not against the company, but for it.")
L('y2002', 'n10', "Pennsylvania's attorney general, Mike Fisher, went to court to stop the sale. A county judge, Warren Morgan, gave him a temporary order, and wrote that the trustees had shown a capriciousness that is an abuse of their discretion.",
  "Pennsylvania's attorney general, Mike Fisher, went to court to stop the sale.", "A county judge, Warren Morgan, gave him a temporary order,", "and wrote that the trustees had shown", "\"a capriciousness that is an abuse of their discretion.\"")
L('y2002', 'n11', "The bids came in anyway. The best one came from the chewing gum maker Wrigley, of Chicago. Twelve and a half billion dollars.",
  "The bids came in anyway.", "The best one came from the chewing gum maker Wrigley, of Chicago.", "$12.5 billion.")
L('y2002', 'n12', "On the night of the seventeenth of September, two thousand and two, the seventeen trustees met to decide. Ten voted to stop the sale. Seven voted to go ahead.",
  "On the night of 17 September 2002, the seventeen trustees met to decide.", "Ten voted to stop the sale.", "Seven voted to go ahead.")
L('y2002', 'n13', "Twelve and a half billion dollars, turned down. When the news reached Hershey, the town celebrated.",
  "$12.5 billion, turned down.", "When the news reached Hershey,", "the town celebrated.")
L('y2002', 'n14', "Within two months, ten of the trustees had agreed to step down, and Pennsylvania changed its law, so that a charity could not sell a company like this one without the courts weighing what it would do to the town.",
  "Within two months, ten of the trustees had agreed to step down,", "and Pennsylvania changed its law, so that a charity", "could not sell a company like this one", "without the courts weighing what it would do to the town.")
L('y2002', 'n15', "Sixty-five years apart, the same town had fought twice. Once against a strike. Once against a sale. Both times, for the company it couldn't imagine living without.",
  "65 years apart, the same town had fought twice.", "Once against a strike. Once against a sale.", "Both times, for the company it couldn't imagine living without.")

# ── 2012 · The old factory goes quiet ──
L('y2012', 'p01', "West Hershey, twenty twelve.", "West Hershey, 2012")
L('y2012', 'p02', "Saving the company didn't save everything. In two thousand and seven, it announced a new plant, a mile or so west of town, faster and cheaper to run.",
  "Saving the company didn't save everything.", "In 2007, it announced a new plant,", "a mile or so west of town, faster and cheaper to run.")
L('y2012', 'p03', "In twenty twelve, the work moved there, and the old factory on Chocolate Avenue closed, a hundred and seven years after it opened. About five hundred jobs went with it.",
  "In 2012, the work moved there,", "and the old factory on Chocolate Avenue closed,", "107 years after it opened.", "About 500 jobs went with it.")
L('y2012', 'p04', "Most of the old factory came down. The buildings where the strikers had sat, and where the crowd broke in, were cleared away. Some of the rest became offices.",
  "Most of the old factory came down.", "The buildings where the strikers had sat,", "and where the crowd broke in, were cleared away.", "Some of the rest became offices.")
L('y2012', 'p05', "But one thing was kept. The two smokestacks, with HERSHEY COCOA spelled down their sides in white letters. They're still there, over Chocolate Avenue.",
  "But one thing was kept.", "The two smokestacks,", "with HERSHEY COCOA spelled down their sides in white letters.", "They're still there, over Chocolate Avenue.")

# ── Today · The trust ──
L('today', 'r01', "Hershey, today.", "Hershey, today")
L('today', 'r02', "The twenty twenty census counted thirteen thousand, eight hundred and fifty-eight people in Hershey. It was never a city. It never needed to be.",
  "The 2020 census counted 13,858 people in Hershey.", "It was never a city. It never needed to be.")
L('today', 'r03', "The company is still here, and still making chocolate. And the trust still controls it, just as Milton Hershey left it in nineteen eighteen.",
  "The company is still here, and still making chocolate.", "And the trust still controls it,", "just as Milton Hershey left it in 1918.")
L('today', 'r04', "That trust is now worth more than twenty billion dollars. It pays for about two thousand two hundred children at the Milton Hershey School, free of charge, from the youngest grades to the end of high school.",
  "That trust is now worth more than $20 billion.", "It pays for about 2,200 children at the Milton Hershey School,", "free of charge, from the youngest grades to the end of high school.")
L('today', 'r05', "Not everyone thinks it spends enough of that money on the children. Some former students have sued over how they were treated. Others say the school saved their lives. Both are true for someone.",
  "Not everyone thinks it spends enough of that money on the children.", "Some former students have sued over how they were treated.", "Others say the school saved their lives.", "Both are true for someone.")
L('today', 'r06', "In nineteen sixty-three, the streetlights on Chocolate Avenue were changed to the shape of a Kiss. Some wrapped in foil, some unwrapped. People here call them Hinkle's Twinkles, after the company president who wanted them.",
  "In 1963, the streetlights on Chocolate Avenue", "were changed to the shape of a Kiss.", "Some wrapped in foil, some unwrapped.", "People here call them Hinkle's Twinkles,", "after the company president who wanted them.")
L('today', 'r07', "And on a warm day, the air on Chocolate Avenue still smells of chocolate.",
  "And on a warm day, the air on Chocolate Avenue", "still smells of chocolate.")

# ── close · the season ──
L('close', 's01', "In nineteen thirty-seven, a town fought for its company. In two thousand and two, it fought for it again, and won.",
  "In 1937, a town fought for its company.", "In 2002, it fought for it again, and won.")
L('close', 's02', "Not every town got that chance. In South Bend, Indiana, the company left. And what happened to its workers' pensions changed the law for millions of Americans.",
  "Not every town got that chance.", "In South Bend, Indiana, the company left.", "And what happened to its workers' pensions", "changed the law for millions of Americans.")
L('close', 's03', "That's next Sunday on Mill Town.", "That's next Sunday on Mill Town.")
L('close', 's04', "This season, the towns that fought back. All the way to the summer of eighteen seventy-seven, when a whole country stopped the trains.",
  "This season, the towns that fought back.", "All the way to the summer of 1877,", "when a whole country stopped the trains.")

os.makedirs(os.path.join(D, 'audio'), exist_ok=True)
json.dump([dict(id=i, chapter=ch, voice=V, text=sp, subs=su) for ch, i, sp, su in C],
          open(os.path.join(D, 'audio', 'lines.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
names = {'hook': 'Cold open · Chocolate Avenue', 'y1876': '1876 · Three failures', 'y1893': '1893 · The machines in Chicago',
         'y1903': '1903 · A cornfield in Derry Church', 'y1909': '1909 · The perfect town', 'y1918': '1918 · He gave it all away',
         'y1930': '1930 · No breadlines', 'y1937a': '1937 · The red handkerchief', 'y1937b': '1937 · The milk', 'y1939': '1939 · The vote',
         'y2002': '2002 · Not for sale', 'y2012': '2012 · The old factory goes quiet', 'today': 'Today · The trust', 'close': 'Next time'}
out, last = ['# Milton Hershey Built His Workers a Perfect Town. Then They Went on Strike — script', '',
             'Mill Town, Season 2, Episode 1. Each chapter opens on its year pressed into a chocolate tablet over the place. No chapter ends on a question.',
             'The Season 2 title card plays after the cold open with its sound only (no "This is Mill Town" line).', ''], None
for ch, i, sp, su in C:
    if ch != last: out += ['', f'## {names[ch]}', '']; last = ch
    out.append(f'**{i}** ' + ' '.join(su))
open(os.path.join(D, 'script.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
w = sum(len(sp.split()) for _, _, sp, _ in C); print(len(C), 'lines', w, 'words', f'~{w / 140:.1f} min of speech')
long = [(i, s) for _, i, _, su in C for s in su if len(s) > 64]; print('long caption lines:', long)
