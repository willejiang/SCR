# CPU 32 步补充样例

固定前八例每语言。FP32 与 T4 结果分列，遇结束符展示截断，统计固定 32 步。相似度指三行回灌向量各自与软词嵌入的余弦。

## GUM_bio_hadid-14 

 He served as minister of finance after the overthrow of the monarch after the 1958 Iraqi coup

- native  d'état. He was the first Iraqi minister of finance to be elected to the House of Representatives. He was a member of the Iraqi National Congress and served

- soft  d'état. He was the first Iraqi minister of finance to be elected to the House of Representatives. He was a member of the Iraqi National Congress and served

- 8401  d'état. He was the first Iraqi minister of finance to be elected to the House of Representatives. He was the first Iraqi minister of finance to be elected

- 8402  d'état. He was the first Iraqi minister of finance to be elected to the House of Representatives. He was the first Iraqi minister of finance to be elected

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠d|overthrow|He|续|0.968/0.928/1.000
2|'ét|overthrow|finance|续|0.961/0.961/1.000
3|at|overthrow|He|续|0.936/0.969/1.000
4|.|served|He|续|0.973/0.951/1.000
5|␠He|served|overthrow|续|0.940/0.972/1.000
6|␠was|served|finance|续|0.947/0.947/1.000
7|␠the|served|minister|续|0.923/0.874/1.000
8|␠first|served|minister|续|0.931/0.933/1.000
9|␠Iraqi|served|minister|续|0.894/0.934/1.000
10|␠minister|served|minister|续|0.937/0.997/1.000
11|␠of|served|finance|续|0.939/0.931/1.000
12|␠finance|served|He|续|0.889/0.928/1.000
13|␠to|served|finance|续|0.942/0.922/1.000
14|␠be|served|minister|续|0.946/0.921/1.000
15|␠elected|served|minister|续|0.918/0.922/1.000
16|␠to|served|minister|续|0.947/0.937/1.000
17|␠the|served|minister|续|0.919/0.947/1.000
18|␠House|served|overthrow|续|0.952/0.969/1.000
19|␠of|served|overthrow|续|0.952/0.951/1.000
20|␠Representatives|served|He|续|0.957/0.982/1.000
21|.|served|overthrow|续|0.968/0.963/1.000
22|␠He|served|overthrow|续|0.936/0.967/1.000
23|␠was|served|finance|续|0.938/0.922/1.000
24|␠the|served|minister|续|0.904/0.869/1.000
25|␠first|served|minister|续|0.927/0.941/1.000
26|␠Iraqi|served|minister|续|0.878/0.934/1.000
27|␠minister|served|minister|续|0.941/0.998/1.000
28|␠of|served|finance|续|0.937/0.902/1.000
29|␠finance|served|He|续|0.884/0.925/1.000
30|␠to|served|finance|续|0.944/0.927/1.000
31|␠be|served|minister|续|0.953/0.942/1.000
32|␠elected|served|minister|续|0.907/0.940/1.000

## GUM_bio_holt-60 

 Holt again started 2014 in Triple-A, but was called up May 17 after an injury

- native  to his right knee. He was placed on the injured list May 24 and was activated May 25. He was 1-1 with a

- soft  to his right knee. He was placed on the injured list on May 25 and was placed on the disabled list on June 1. He was activated

- 8401  to his right hand. He was called in for the first game of the  2014 season, and was able to play in the second game

- 8402  to his right knee. He was placed on the injured list on May 25 and was placed on the injured list again on May 29. He

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠to|started|Holt|续|0.873/0.889/1.000
2|␠his|up|injury|续|0.940/0.949/1.000
3|␠right|up|injury|续|0.954/0.948/1.000
4|␠hand|called|17|续|0.947/0.851/1.000
5|.|started|injury|续|0.938/0.936/1.000
6|␠He|started|injury|续|0.944/0.943/1.000
7|␠was|started|Holt|续|0.888/0.915/1.000
8|␠called|started|injury|续|0.850/0.871/1.000
9|␠in|started|injury|续|0.942/0.926/1.000
10|␠for|started|injury|续|0.947/0.931/1.000
11|␠the|started|Holt|续|0.934/0.959/1.000
12|␠first|up|injury|续|0.900/0.882/1.000
13|␠game|up|Holt|续|0.913/0.959/1.000
14|␠of|started|injury|续|0.958/0.893/1.000
15|␠the|up|Holt|续|0.943/0.932/1.000
16|␠|called|injury|续|0.900/0.849/1.000
17|␠|up|injury|续|0.942/0.926/1.000
18|2|up|injury|续|0.966/0.942/1.000
19|0|up|injury|续|0.928/0.950/1.000
20|1|up|injury|续|0.966/0.918/1.000
21|4|started|Holt|续|0.924/0.968/1.000
22|␠season|up|injury|续|0.921/0.951/1.000
23|,|started|injury|续|0.978/0.941/1.000
24|␠and|started|injury|续|0.904/0.877/1.000
25|␠was|up|17|续|0.921/0.947/1.000
26|␠able|started|injury|续|0.826/0.847/1.000
27|␠to|started|injury|续|0.956/0.942/1.000
28|␠play|up|injury|续|0.963/0.934/1.000
29|␠in|started|injury|续|0.959/0.918/1.000
30|␠the|started|Holt|续|0.960/0.963/1.000
31|␠second|up|17|续|0.951/0.938/1.000
32|␠game|up|injury|续|0.875/0.913/1.000

## GUM_bio_gordon-3 

 He was descended from a family of Aberdeenshire, holders of the

- native  title of Earl of Aberdeenshire. He was the son of Sir William Aberdeenshire, 1st Baronet, and his wife, Mary

- soft  title of Earl of Aberdeenshire. He was the son of the Earl of Aberdeenshire, and the daughter of the Earl of Aberdeens

- 8401  title of Earl of Aberdeenshire. He was born in 1840 and died in 1896. He was the son of

- 8402  title of Earl of Aberdeenshire. He was born in 1850 in Aberdeenshire, and was educated at the University of Edinburgh

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠title|of|descended|续|0.976/0.886/1.000
2|␠of|of|descended|续|0.996/0.907/1.000
3|␠Earl|descended|Aberdeenshire|续|0.946/0.951/1.000
4|␠of|descended|descended|续|0.928/0.956/1.000
5|␠Aber|descended|descended|续|0.933/0.900/1.000
6|de|descended|Aberdeenshire|续|0.945/0.972/1.000
7|ens|holders|descended|续|0.961/0.948/1.000
8|hire|descended|descended|续|0.970/0.962/1.000
9|.|descended|Aberdeenshire|续|0.955/0.987/1.000
10|␠He|descended|Aberdeenshire|续|0.935/0.969/1.000
11|␠was|descended|Aberdeenshire|续|0.923/0.972/1.000
12|␠born|descended|Aberdeenshire|续|0.860/0.947/1.000
13|␠in|descended|He|续|0.911/0.950/1.000
14|␠|descended|Aberdeenshire|续|0.961/0.971/1.000
15|1|descended|He|续|0.959/0.964/1.000
16|8|descended|He|续|0.923/0.921/1.000
17|4|descended|He|续|0.919/0.889/1.000
18|0|descended|He|续|0.917/0.959/1.000
19|␠and|descended|He|续|0.902/0.937/1.000
20|␠died|descended|He|续|0.885/0.899/1.000
21|␠in|descended|He|续|0.916/0.949/1.000
22|␠|descended|He|续|0.956/0.963/1.000
23|1|descended|He|续|0.964/0.965/1.000
24|8|descended|He|续|0.964/0.937/1.000
25|9|descended|Aberdeenshire|续|0.899/0.942/1.000
26|6|from|Aberdeenshire|续|0.961/0.957/1.000
27|.|descended|He|续|0.949/0.958/1.000
28|␠He|descended|Aberdeenshire|续|0.930/0.977/1.000
29|␠was|descended|He|续|0.909/0.952/1.000
30|␠the|descended|Aberdeenshire|续|0.881/0.964/1.000
31|␠son|descended|续|续|0.958/1.000/1.000
32|␠of|descended|He|续|0.925/0.957/1.000

## GUM_bio_jerome-9 

 Jerome is recognised as a saint and Doctor of the Church by the Catholic Church, the Eastern Orthodox

- native  Church, and the Anglican Communion. He is the patron saint of the United States and Canada. He is also the patron saint of the United Kingdom and

- soft  Church, and the Anglican Communion. He is the first person to be canonized by the Catholic Church. He is also the first person to be canon

- 8401  Church, and the Anglican Church. He is also known as the "Father of the Church" and "The Father of the Church of Rome". He is

- 8402  Church, and the Anglican Church. He is also known as the "Father of the Church". and "Father of the Church". He is the first person

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠Church|and|saint|续|0.921/0.951/1.000
2|,|recognised|saint|续|0.957/0.977/1.000
3|␠and|recognised|saint|续|0.939/0.977/1.000
4|␠the|and|is|续|0.959/0.953/1.000
5|␠Anglic|and|is|续|0.908/0.975/1.000
6|an|by|Catholic|Jerome|0.921/0.972/0.975
7|␠Church|and|saint|续|0.927/0.955/1.000
8|.|recognised|Jerome|续|0.968/0.974/1.000
9|␠He|recognised|saint|续|0.937/0.971/1.000
10|␠is|recognised|Jerome|续|0.905/0.944/1.000
11|␠also|recognised|Jerome|续|0.882/0.946/1.000
12|␠known|recognised|saint|续|0.946/0.949/1.000
13|␠as|recognised|Jerome|续|0.929/0.967/1.000
14|␠the|recognised|Jerome|续|0.886/0.947/1.000
15|␠"|and|Jerome|续|0.979/0.954/1.000
16|Father|recognised|Jerome|recognised|0.979/0.975/0.978
17|␠of|recognised|Jerome|续|0.931/0.953/1.000
18|␠the|and|Jerome|续|0.953/0.951/1.000
19|␠Church|and|Jerome|续|0.939/0.956/1.000
20|"|recognised|Jerome|续|0.943/0.969/1.000
21|␠and|recognised|Jerome|续|0.938/0.949/1.000
22|␠"|recognised|saint|续|0.912/0.944/1.000
23|The|recognised|Jerome|Jerome|0.886/0.952/0.907
24|␠Father|and|续|续|0.946/1.000/1.000
25|␠of|recognised|Jerome|续|0.908/0.958/1.000
26|␠the|and|Jerome|续|0.946/0.961/1.000
27|␠Church|and|Jerome|续|0.936/0.957/1.000
28|␠of|recognised|Jerome|续|0.931/0.960/1.000
29|␠Rome|recognised|Jerome|续|0.825/0.953/1.000
30|".|recognised|Jerome|续|0.952/0.966/1.000
31|␠He|recognised|saint|续|0.942/0.970/1.000
32|␠is|recognised|Jerome|续|0.899/0.934/1.000

## GUM_fiction_moon-19 

 And when I saw that the reef was but the black basalt crown of a shocking eikon whose monstrous forehead now shown in the dim moonlight and whose vile hooves must paw the hellish ooze miles below, I shrieked and shrieked

- native , and I cried out, and I wailed, and I wailed, and I wailed, and I wailed, and I wailed, and

- soft , and I cried out, and I wailed, and I wailed, and I wailed, and I wailed, and I wailed, and

- 8401 , and I cried out, I cried out, and I wailed out, and I wailed and wailed, and I wailed and wailed,

- 8402 , and I cried out, and I waked, and I wailed, and I wailed, and I wailed, and I wailed, and

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|,|paw|I|续|0.959/0.966/1.000
2|␠and|paw|I|续|0.958/0.950/1.000
3|␠I|shrieked|I|续|0.976/1.000/1.000
4|␠cried|shrieked|ooze|续|0.972/0.963/1.000
5|␠out|shrieked|I|续|0.955/0.925/1.000
6|,|shrieked|I|续|0.960/0.951/1.000
7|␠I|paw|I|续|0.974/1.000/1.000
8|␠cried|shrieked|ooze|续|0.971/0.955/1.000
9|␠out|shrieked|I|续|0.977/0.944/1.000
10|,|shrieked|I|续|0.982/0.972/1.000
11|␠and|paw|I|续|0.958/0.950/1.000
12|␠I|paw|I|续|0.968/1.000/1.000
13|␠w|shrieked|reef|续|0.926/0.931/1.000
14|ailed|shrieked|shrieked|续|0.966/0.961/1.000
15|␠out|paw|I|续|0.964/0.943/1.000
16|,|shrieked|I|续|0.982/0.972/1.000
17|␠and|paw|I|续|0.957/0.951/1.000
18|␠I|paw|I|续|0.969/1.000/1.000
19|␠w|shrieked|I|续|0.954/0.906/1.000
20|ailed|saw|basalt|续|0.939/0.950/0.999
21|␠and|paw|I|续|0.929/0.939/1.000
22|␠w|shrieked|I|续|0.965/0.914/1.000
23|ailed|shrieked|basalt|forehead|0.940/0.976/0.983
24|,|paw|I|续|0.976/0.969/1.000
25|␠and|paw|I|续|0.958/0.952/1.000
26|␠I|paw|I|续|0.974/1.000/1.000
27|␠w|shrieked|I|续|0.959/0.909/1.000
28|ailed|shrieked|basalt|续|0.959/0.960/0.999
29|␠and|paw|I|续|0.952/0.947/1.000
30|␠w|shrieked|I|续|0.967/0.912/1.000
31|ailed|shrieked|basalt|续|0.939/0.983/0.998
32|,|shrieked|I|续|0.971/0.959/1.000

## GUM_bio_theodorus-8 

 Praying and weeping, Theodorus became determined that

- native  the people of Athens should be free from the tyranny of the tyrant Cleomenes. He sent his son, Theodoros, to the court of Cle

- soft  the people should be taught the truth of the law. He gathered a group of men and gave them a task. He said, "I have a law that

- 8401  the son should be a philosopher. He sent his son to the Academy of Athens, where he was taught the wisdom of the Greeks. He was a student of

- 8402  the people of Athens should be free from the tyranny of the tyrants. He was to make a speech to the people, and he was to make a speech

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠the|became|weeping|续|0.925/0.938/1.000
2|␠son|became|weeping|续|0.936/0.935/1.000
3|␠should|became|weeping|续|0.953/0.963/1.000
4|␠be|became|weeping|续|0.954/0.982/1.000
5|␠a|became|determined|续|0.954/0.959/1.000
6|␠philosopher|became|weeping|续|0.918/0.884/1.000
7|.|became|determined|续|0.966/0.954/1.000
8|␠He|became|weeping|续|0.953/0.965/1.000
9|␠sent|became|Praying|续|0.974/0.975/1.000
10|␠his|became|Praying|续|0.952/0.972/1.000
11|␠son|became|Praying|续|0.942/0.966/1.000
12|␠to|became|weeping|续|0.967/0.972/1.000
13|␠the|became|weeping|续|0.915/0.940/1.000
14|␠Academy|became|became|续|0.962/0.958/1.000
15|␠of|became|Praying|续|0.962/0.975/1.000
16|␠Athens|became|Praying|续|0.962/0.969/1.000
17|,|became|Praying|续|0.974/0.983/1.000
18|␠where|became|weeping|续|0.964/0.983/1.000
19|␠he|became|weeping|续|0.960/0.976/1.000
20|␠was|determined|weeping|续|0.970/0.967/1.000
21|␠taught|became|determined|续|0.975/0.976/1.000
22|␠the|became|became|续|0.933/0.962/1.000
23|␠wisdom|became|became|续|0.971/0.967/1.000
24|␠of|became|Praying|续|0.968/0.977/1.000
25|␠the|became|became|续|0.958/0.941/1.000
26|␠Greeks|became|became|续|0.970/0.954/1.000
27|.|became|weeping|续|0.970/0.969/1.000
28|␠He|became|weeping|续|0.933/0.957/1.000
29|␠was|became|Praying|续|0.967/0.967/1.000
30|␠a|became|weeping|续|0.914/0.961/1.000
31|␠student|became|Theodorus|续|0.957/0.983/1.000
32|␠of|became|weeping|续|0.949/0.972/1.000

## GUM_podcast_movie-4 

 Well, I think it's just about a year

- native  ago that I was in a car accident. I was driving my car, and I was driving on the right side of the road, and I was driving on

- soft  ago now. I was in the middle of a project that was a bit of a challenge. I was working on a project that was a bit of a challenge

- 8401  ago now. I've been working on this project for a year now. I've been working on it for a year now. I've been working on it

- 8402  ago now. I've been trying to get my kids to do their homework. I've been trying to get them to do their homework. I've been trying

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠ago|'s|I|续|0.899/0.883/1.000
2|␠now|'s|I|续|0.952/0.944/1.000
3|.|'s|year|续|0.968/0.972/1.000
4|␠I|'s|I|续|0.957/1.000/1.000
5|'ve|'s|year|续|0.941/0.874/1.000
6|␠been|'s|I|续|0.926/0.905/1.000
7|␠working|'s|I|续|0.936/0.920/1.000
8|␠on|'s|I|续|0.958/0.947/1.000
9|␠this|'s|I|续|0.960/0.927/1.000
10|␠project|'s|I|续|0.955/0.935/1.000
11|␠for|'s|I|续|0.956/0.944/1.000
12|␠a|'s|I|续|0.961/0.955/1.000
13|␠year|it|I|续|0.963/0.918/1.000
14|␠now|'s|I|续|0.952/0.945/1.000
15|.|'s|I|续|0.971/0.966/1.000
16|␠I|'s|I|续|0.956/1.000/1.000
17|'ve|'s|year|续|0.957/0.879/1.000
18|␠been|'s|I|续|0.936/0.882/1.000
19|␠working|'s|I|续|0.950/0.935/1.000
20|␠on|'s|I|续|0.952/0.948/1.000
21|␠it|'s|I|续|0.957/0.936/1.000
22|␠for|'s|I|续|0.949/0.948/1.000
23|␠a|'s|I|续|0.957/0.956/1.000
24|␠year|it|I|续|0.965/0.930/1.000
25|␠now|'s|I|续|0.948/0.947/1.000
26|.|'s|I|续|0.972/0.965/1.000
27|␠I|'s|I|续|0.954/1.000/1.000
28|'ve|'s|year|续|0.956/0.880/1.000
29|␠been|'s|I|续|0.931/0.898/1.000
30|␠working|'s|I|续|0.947/0.937/1.000
31|␠on|'s|I|续|0.945/0.948/1.000
32|␠it|'s|I|续|0.958/0.940/1.000

## GUM_fiction_time-32 

 And along the margin where the water sometimes broke was a thick incrustation

- native  of algae, which was a very good thing, because the algae were a good source of food for the fish.  Given the context, fill in the blanks

- soft  of algae, which was a very good thing, because the algae were a good source of food for the fish.  Given the context, choose the correct option

- 8401  of algae, which was a very good source of food for the fish.  Given the context: How would you describe the fish?  Possible answers: a

- 8402  of algae, which was a very good source of food for the fish.  Given the context, choose the correct option to answer the question: What does the

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|␠of|broke|water|续|0.941/0.945/1.000
2|␠algae|broke|water|续|0.926/0.945/1.000
3|,|broke|water|续|0.957/0.969/1.000
4|␠which|broke|water|续|0.930/0.950/1.000
5|␠was|broke|water|续|0.908/0.942/1.000
6|␠a|broke|water|续|0.932/0.946/1.000
7|␠very|broke|water|续|0.920/0.834/1.000
8|␠good|broke|water|续|0.939/0.927/1.000
9|␠source|broke|water|续|0.935/0.925/1.000
10|␠of|broke|water|续|0.981/0.928/1.000
11|␠food|续|water|续|0.999/0.938/1.000
12|␠for|broke|water|续|0.938/0.937/1.000
13|␠the|broke|water|续|0.925/0.942/1.000
14|␠fish|续|water|续|1.000/0.943/1.000
15|.|broke|water|续|0.948/0.956/1.000
16|␠|broke|water|续|0.967/0.966/1.000
17|␠Given|broke|water|续|0.885/0.955/1.000
18|␠the|broke|And|续|0.811/0.827/1.000
19|␠context|续|And|续|0.995/0.917/1.000
20|:|broke|water|续|0.958/0.949/1.000
21|␠How|broke|And|续|0.863/0.966/1.000
22|␠would|broke|water|续|0.889/0.961/1.000
23|␠you|broke|And|续|0.881/0.947/1.000
24|␠describe|broke|water|续|0.862/0.930/1.000
25|␠the|broke|And|续|0.797/0.901/1.000
26|␠fish|续|broke|sometimes|1.000/0.907/0.961
27|?|broke|water|续|0.907/0.919/1.000
28|␠|broke|And|续|0.923/0.966/1.000
29|␠Possible|续|And|续|1.000/0.830/1.000
30|␠answers|sometimes|water|续|0.939/0.894/1.000
31|:|broke|broke|续|0.908/0.897/1.000
32|␠a|broke|water|续|0.837/0.871/1.000

## train-s2778 

 漢語專用的耶魯拼音是在二戰期間為方便在當地作戰的美軍士兵而開發的，另外三

- native 種耶魯拼音是為在英軍中使用而開發的。耶魯拼音的發音和日本拼音相同，但音節的排列方式

- soft 種耶魯拼音是二戰後由日本軍隊在中國大陸使用，日本軍隊在中國大陸使用的的魯拼音是日本語拼音的

- 8401 種語言的耶魯拼音在二戰期間也使用，但這些語言的拼音系統在二戰期間被廢除，現在的中文拼音系統

- 8402 種語言的耶魯拼音在二戰期間也使用了，但耶魯拼音在二戰期間的使用量較其他語言的使用量要

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|種|開發|士兵|续|0.936/0.917/1.000
2|語言|開發|士兵|续|0.987/0.959/1.000
3|的|在|開發|续|0.980/0.910/1.000
4|耶|在|軍|续|0.981/0.962/1.000
5|魯|在|士兵|续|0.966/0.967/1.000
6|拼音|在|開發|续|0.966/0.969/1.000
7|在|在|開發|续|0.991/0.835/1.000
8|二|在|士兵|续|0.989/0.950/1.000
9|戰|開發|士兵|续|0.953/0.926/1.000
10|期間|開發|開發|续|0.958/0.943/1.000
11|也|開發|開發|续|0.952/0.879/1.000
12|使用|開發|開發|续|0.952/0.907/1.000
13|，|方便|士兵|续|0.989/0.939/1.000
14|但|在|開發|续|0.978/0.944/1.000
15|這些|在|開發|续|0.976/0.939/1.000
16|語言|開發|開發|续|0.981/0.959/1.000
17|的|開發|開發|续|0.912/0.913/1.000
18|拼音|在|軍|续|0.974/0.973/1.000
19|系統|開發|開發|续|0.967/0.893/1.000
20|在|開發|開發|续|0.947/0.890/1.000
21|二|在|士兵|续|0.973/0.960/1.000
22|戰|開發|士兵|续|0.948/0.913/1.000
23|期間|開發|開發|续|0.942/0.957/1.000
24|被|開發|開發|续|0.950/0.900/1.000
25|廢|在|軍|续|0.976/0.952/1.000
26|除|在|開發|续|0.967/0.936/1.000
27|，|開發|軍|续|0.963/0.943/1.000
28|現在|在|士兵|续|0.962/0.957/1.000
29|的|在|士兵|续|0.969/0.949/1.000
30|中文|在|軍|续|0.967/0.966/1.000
31|拼音|在|開發|续|0.964/0.953/1.000
32|系統|在|開發|续|0.957/0.941/1.000

## train-s94 

 合作的形式，既有版權授權，也有中

- native 立的內容提供，讓用戶可以自由選擇。在內容方面，我們提供豐富的內容，包括圖文、動畫、電影、遊戲、

- soft 立的內容提供，讓用戶可以自由選擇。在內容提供方面，我們會根據用戶的喜好和需求，提供豐富多樣的內容，

- 8401 立的內容提供，讓用戶可以自由選擇。在內容方面，我們會根據用戶的喜好和需求，提供豐富多樣的內容，包括

- 8402 立的內容，讓用戶可以自由地使用和分享內容，並可以自由地修改和重制內容。在這個情況下，我們可以自由

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|立|既|中|续|0.931/0.962/1.000
2|的|也|中|续|0.963/0.956/1.000
3|內容|也|中|续|0.967/0.920/1.000
4|提供|也|中|续|0.948/0.909/1.000
5|，|也|中|续|0.958/0.940/1.000
6|讓|也|中|续|0.934/0.951/1.000
7|用戶|既|授權|续|0.941/0.921/1.000
8|可以|也|授權|续|0.943/0.858/1.000
9|自由|也|中|续|0.961/0.943/1.000
10|選擇|也|中|续|0.955/0.922/1.000
11|。|也|中|续|0.937/0.931/1.000
12|在|也|中|续|0.951/0.945/1.000
13|內容|也|中|续|0.962/0.942/1.000
14|方面|也|授權|续|0.915/0.806/1.000
15|，|既|授權|续|0.937/0.871/1.000
16|我們|既|授權|续|0.916/0.897/1.000
17|會|既|授權|续|0.950/0.928/1.000
18|根據|也|中|续|0.954/0.924/1.000
19|用戶|也|中|续|0.949/0.950/1.000
20|的|也|授權|续|0.947/0.875/1.000
21|喜好|也|中|续|0.958/0.924/1.000
22|和|也|中|续|0.953/0.931/1.000
23|需求|也|中|续|0.958/0.944/1.000
24|，|也|中|续|0.963/0.944/1.000
25|提供|也|中|续|0.953/0.927/1.000
26|豐富|也|授權|续|0.967/0.963/1.000
27|多|既|授權|续|0.931/0.920/1.000
28|樣|也|授權|续|0.968/0.923/1.000
29|的|既|的|续|0.884/0.915/1.000
30|內容|也|中|续|0.947/0.934/1.000
31|，|也|中|续|0.952/0.923/1.000
32|包括|也|中|续|0.942/0.944/1.000

## train-s3121 

 在庫夫將塞爾達公主石化之後，哈依拉爾國王讓林克到森林

- native 裡尋找塞爾達公主。林克在森林裡尋找塞爾達公主時，發現了塞爾達公主的遺蹟，

- soft 裡尋找塞爾達公主。林克在森林裡尋找塞爾達公主時，發現了塞爾達公主的遺體，但

- 8401 裡尋找塞爾達公主。林克在森林裡尋找塞爾達公主時，發現了塞爾達公主的遺蹟，

- 8402 裡尋找塞爾達公主。林克在森林裡尋找塞爾達公主時，發現塞爾達公主已經被一個名叫「黑

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|裡|到|森林|续|0.966/0.922/1.000
2|尋|到|森林|续|0.961/0.929/1.000
3|找|石化|森林|续|0.970/0.937/1.000
4|塞|到|國王|续|0.961/0.969/1.000
5|爾|到|國王|续|0.950/0.982/1.000
6|達|到|森林|续|0.944/0.969/1.000
7|公主|到|國王|续|0.960/0.972/1.000
8|。|到|森林|续|0.979/0.927/1.000
9|林|到|森林|续|0.953/0.955/1.000
10|克|到|森林|续|0.956/0.930/1.000
11|在|到|森林|续|0.920/0.893/1.000
12|森林|到|森林|续|0.950/0.993/1.000
13|裡|到|森林|续|0.955/0.917/1.000
14|尋|到|森林|续|0.930/0.906/1.000
15|找|讓|森林|续|0.962/0.908/1.000
16|塞|到|國王|续|0.961/0.960/1.000
17|爾|到|國王|续|0.955/0.973/1.000
18|達|到|林克|续|0.954/0.979/1.000
19|公主|到|國王|续|0.956/0.972/1.000
20|時|讓|森林|续|0.957/0.883/1.000
21|，|到|森林|续|0.960/0.890/1.000
22|發現|到|森林|续|0.901/0.895/1.000
23|了|到|國王|续|0.945/0.968/1.000
24|塞|到|森林|续|0.960/0.974/1.000
25|爾|到|國王|续|0.954/0.975/1.000
26|達|到|森林|续|0.946/0.969/1.000
27|公主|到|國王|续|0.954/0.966/1.000
28|的|到|森林|续|0.952/0.911/1.000
29|遺|到|森林|续|0.917/0.922/1.000
30|�|到|森林|续|0.931/0.954/1.000
31|�|续|林克|，|1.000/0.972/0.973
32|，|到|森林|续|0.968/0.929/1.000

## train-s2594 

 他善於社交，在他的第一個婚姻中，他喜歡在

- native 社交场合中扮演社交活动的主持人，他非常擅长与人沟通，他善于倾听，善于表达，他善于与人建立良好的人际关系。请问

- soft 社交场合中扮演社交活动的主持人，他非常在社交场合中扮演主持人，他经常在社交场合中扮演主持人，他经常在社交场合

- 8401 社交场合中扮演社交角色，他很擅长与人交往，他喜欢在社交场合中扮演社交角色，他喜欢在社交场合中扮演社交

- 8402 社交场合中扮演一個社交活动的主持人角色。请问，他可能喜欢哪种类型的社交活动？
A. 以朋友为话题的活动
B

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|社交|喜歡|喜歡|续|0.968/0.973/1.000
2|场合|喜歡|他|续|0.978/0.959/1.000
3|中|喜歡|喜歡|续|0.983/0.953/1.000
4|扮演|喜歡|喜歡|续|0.969/0.960/1.000
5|社交|喜歡|在|续|0.947/0.920/1.000
6|角色|喜歡|喜歡|续|0.978/0.967/1.000
7|，|喜歡|喜歡|续|0.960/0.948/1.000
8|他|喜歡|喜歡|续|0.972/0.955/1.000
9|很|在|喜歡|续|0.886/0.903/1.000
10|擅长|喜歡|他|续|0.939/0.937/1.000
11|与|喜歡|喜歡|续|0.951/0.963/1.000
12|人|喜歡|喜歡|续|0.963/0.975/1.000
13|交往|喜歡|他|续|0.964/0.930/1.000
14|，|喜歡|他|续|0.950/0.931/1.000
15|他|喜歡|喜歡|续|0.934/0.955/1.000
16|喜欢|在|喜歡|续|0.888/0.976/1.000
17|在|在|在|续|1.000/0.994/1.000
18|社交|喜歡|他|续|0.959/0.944/1.000
19|场合|喜歡|他|续|0.975/0.925/1.000
20|中|在|喜歡|续|0.968/0.938/1.000
21|扮演|喜歡|喜歡|续|0.973/0.942/1.000
22|社交|在|喜歡|续|0.925/0.954/1.000
23|角色|喜歡|他|续|0.961/0.939/1.000
24|，|喜歡|喜歡|续|0.929/0.924/1.000
25|他|喜歡|喜歡|续|0.917/0.942/1.000
26|喜欢|在|他|续|0.918/0.969/1.000
27|在|喜歡|在|续|0.971/0.993/1.000
28|社交|喜歡|他|续|0.946/0.922/1.000
29|场合|喜歡|他|续|0.971/0.902/1.000
30|中|在|喜歡|续|0.981/0.917/1.000
31|扮演|喜歡|喜歡|续|0.942/0.923/1.000
32|社交|在|喜歡|续|0.931/0.968/1.000

## train-s9 

 我們只希望，藉著這個歷史上真實人物的一生，利用一些稗官野史的片段資料，再

- native 結合一些現代的知識，來探討這個時代的社會與政治，以及這個時代的社會與政治，以及這個時代的社會與政治，

- soft 結合現代現代的知識，來探討這個時代的社會與政治，以及當時的社會與政治，以及當時的社會與政治，以及當時

- 8401 結合一些現代的知識，來探討這個時代的社會，以及當時的社會問題。我們我們的目標，就是希望能夠讓讀者們

- 8402 結合現代的科技，將這些的歷史，重新呈現給世人，讓我們能夠重新認識歷史，重新認識自己，重新認識自己所處的

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|結合|再|資料|续|0.958/0.964/1.000
2|一些|再|資料|续|0.933/0.953/1.000
3|現代|再|資料|续|0.960/0.964/1.000
4|的|再|片段|续|0.974/0.958/1.000
5|知識|再|片段|续|0.950/0.952/1.000
6|，|再|片段|续|0.964/0.957/1.000
7|來|再|資料|续|0.956/0.966/1.000
8|探|再|片段|续|0.958/0.961/1.000
9|討|利用|片段|续|0.968/0.964/1.000
10|這個|再|資料|续|0.938/0.966/1.000
11|時代|再|資料|续|0.949/0.960/1.000
12|的|再|資料|续|0.969/0.931/1.000
13|社會|再|片段|续|0.957/0.961/1.000
14|，|再|片段|续|0.915/0.910/1.000
15|以及|再|片段|续|0.949/0.959/1.000
16|當時|再|片段|续|0.929/0.954/1.000
17|的|再|資料|续|0.956/0.941/1.000
18|社會|再|片段|续|0.951/0.960/1.000
19|問題|再|片段|续|0.955/0.965/1.000
20|。|再|片段|续|0.926/0.943/1.000
21|我們|再|片段|续|0.862/0.915/1.000
22|我們|再|資料|续|0.880/0.919/1.000
23|的|再|資料|续|0.944/0.936/1.000
24|目標|再|片段|续|0.950/0.968/1.000
25|，|再|資料|续|0.934/0.947/1.000
26|就是|再|資料|续|0.928/0.948/1.000
27|希望|再|資料|续|0.960/0.966/1.000
28|能夠|再|資料|续|0.939/0.960/1.000
29|讓|再|片段|续|0.943/0.958/1.000
30|讀|再|資料|续|0.954/0.972/1.000
31|者|再|資料|续|0.965/0.971/1.000
32|們|再|片段|续|0.951/0.967/1.000

## train-s78 

 上伯茲貝格是瑞士的城鎮，位於該國北部，由阿爾高州負責管轄，面積5.45平方公里，海拔高度540米，

- native 人口在2011年為1,100人。該城鎮位於伯伯茲貝格河的東岸，河口

- soft 人口在2011年為1,107人。該城鎮位於伯伯茲貝格河的東岸，河東

- 8401 人口在2019年為2,107人。該城鎮的主街是伯茲貝格大街，是瑞士最

- 8402 人口在2019年為2,107人。該城鎮的官方語言是法語，而該城鎮的官方語言

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|人口|位|管轄|续|0.922/0.954/1.000
2|在|負責|城鎮|续|0.951/0.941/1.000
3|2|負責|管轄|续|0.965/0.978/1.000
4|0|負責|州|续|0.963/0.925/1.000
5|1|負責|管轄|续|0.951/0.972/1.000
6|9|是|上|续|0.883/0.741/1.000
7|年|負責|城鎮|续|0.949/0.973/1.000
8|為|負責|管轄|续|0.947/0.967/1.000
9|2|管轄|城鎮|续|0.984/0.979/1.000
10|,|面積|州|续|0.982/0.951/1.000
11|1|位|州|续|0.974/0.923/1.000
12|0|負責|州|续|0.933/0.901/1.000
13|7|負責|州|续|0.934/0.893/1.000
14|人|負責|州|续|0.964/0.925/1.000
15|。|負責|州|续|0.934/0.912/1.000
16|該|負責|州|续|0.938/0.945/1.000
17|城|負責|管轄|续|0.943/0.971/1.000
18|鎮|負責|管轄|续|0.946/0.968/1.000
19|的|管轄|管轄|续|0.919/0.906/1.000
20|主|負責|州|续|0.948/0.960/1.000
21|街|管轄|管轄|续|0.973/0.981/1.000
22|是|負責|管轄|续|0.944/0.938/1.000
23|伯|負責|州|续|0.968/0.962/1.000
24|�|負責|負責|续|0.966/0.970/1.000
25|�|負責|管轄|续|0.966/0.972/1.000
26|貝|負責|管轄|续|0.961/0.973/1.000
27|格|負責|管轄|续|0.968/0.970/1.000
28|大街|負責|城鎮|续|0.963/0.969/1.000
29|，|負責|管轄|续|0.964/0.975/1.000
30|是|負責|管轄|续|0.939/0.942/1.000
31|瑞士|負責|管轄|续|0.955/0.967/1.000
32|最|負責|管轄|续|0.950/0.943/1.000

## train-s1754 

 她在16歲時便懷孕，並與她自高中開始交往的

- native 男友結婚，並生下一名男孩，但當時她並沒有告知男友，直到她懷孕的第三個月時，她才告訴男友

- soft 男友結婚，並生下女兒女孩，但這女孩在出生後不久就夭折了，她因此感到非常遺憾。她決定要

- 8401 男友約婚，但因男友在婚前性行為中使用了避孕藥物，導致懷孕，她因此與男友分手，並開始與

- 8402 男友，育了女兒。她說，她一直以來都沒有過性行為，但現在她已經懷孕，她很擔心自己會懷孕

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|男友|懷孕|高中|续|0.975/0.963/1.000
2|約|懷孕|高中|续|0.959/0.932/1.000
3|婚|懷孕|高中|续|0.969/0.954/1.000
4|，|懷孕|她|续|0.979/0.952/1.000
5|但|懷孕|高中|续|0.930/0.921/1.000
6|因|交往|懷孕|续|0.962/0.973/1.000
7|男友|交往|高中|续|0.964/0.937/1.000
8|在|交往|高中|续|0.935/0.921/1.000
9|婚|懷孕|高中|续|0.972/0.962/1.000
10|前|懷孕|交往|续|0.975/0.942/1.000
11|性|懷孕|懷孕|续|0.975/0.970/1.000
12|行為|懷孕|高中|续|0.974/0.946/1.000
13|中|懷孕|交往|续|0.966/0.868/1.000
14|使用|懷孕|16|续|0.962/0.862/1.000
15|了|懷孕|高中|续|0.970/0.965/1.000
16|避孕|懷孕|高中|续|0.980/0.966/1.000
17|藥|懷孕|她|续|0.944/0.913/1.000
18|物|懷孕|她|续|0.983/0.919/1.000
19|，|懷孕|她|续|0.978/0.957/1.000
20|導致|交往|高中|续|0.928/0.934/1.000
21|懷|交往|歲|续|0.911/0.957/1.000
22|孕|懷孕|她|续|0.980/0.927/1.000
23|，|懷孕|她|续|0.967/0.916/1.000
24|她|交往|她|续|0.952/0.988/1.000
25|因此|交往|交往|续|0.937/0.934/1.000
26|與|交往|懷孕|续|0.834/0.901/1.000
27|男友|交往|高中|续|0.975/0.963/1.000
28|分手|交往|高中|续|0.974/0.956/1.000
29|，|交往|高中|续|0.943/0.947/1.000
30|並|交往|高中|续|0.936/0.930/1.000
31|開始|交往|懷孕|续|0.917/0.949/1.000
32|與|懷孕|高中|续|0.934/0.868/1.000

## train-s3856 

 在阿爾卑斯山和比利牛斯山賽段，他回應所有的挑戰，儘管這意味著

- native 他必須在激烈的競爭中與其他車手競爭，但他的表現令人印象深刻。在這段賽段中，他以1分58秒

- soft 他必須在激烈的競爭中保持優勢，但他的表現令人印象深刻。在2019年，他以1分08秒48

- 8401 他必須在激烈的的賽事中保持平衡，但他的表現令人印象深刻。在2019年，他以1分58秒5

- 8402 他必須在時間的過程中，面對著巨大的壓力和挑戰。但他的表現仍然令人印象深刻，並在最後的賽段中，勝利

步 | 8401 输出 | 行1 | 行2 | 行3 | 余弦
---|---|---|---|---|---
1|他|著|他|续|0.928/0.997/1.000
2|必須|回應|挑戰|续|0.937/0.907/1.000
3|在|回應|挑戰|续|0.968/0.959/1.000
4|激烈的|回應|他|续|0.934/0.877/1.000
5|的|回應|他|续|0.943/0.959/1.000
6|賽|回應|挑戰|续|0.968/0.972/1.000
7|事|著|挑戰|续|0.944/0.948/1.000
8|中|回應|挑戰|续|0.976/0.953/1.000
9|保持|回應|挑戰|续|0.965/0.954/1.000
10|平衡|回應|他|续|0.941/0.911/1.000
11|，|著|他|续|0.941/0.951/1.000
12|但|著|他|续|0.962/0.952/1.000
13|他的|回應|挑戰|续|0.966/0.965/1.000
14|表現|回應|挑戰|续|0.969/0.973/1.000
15|令人|回應|挑戰|续|0.953/0.934/1.000
16|印象深刻|回應|挑戰|续|0.982/0.976/1.000
17|。|著|挑戰|续|0.899/0.945/1.000
18|在|回應|他|续|0.968/0.954/1.000
19|2|回應|比利牛斯|续|0.978/0.983/1.000
20|0|回應|他|续|0.972/0.912/1.000
21|1|挑戰|他|续|0.976/0.926/1.000
22|9|回應|他|续|0.969/0.936/1.000
23|年|回應|他|续|0.974/0.961/1.000
24|，|回應|他|续|0.972/0.962/1.000
25|他|回應|他|续|0.967/0.998/1.000
26|以|回應|比利牛斯|续|0.965/0.966/1.000
27|1|回應|他|续|0.974/0.971/1.000
28|分|回應|他|续|0.975/0.895/1.000
29|5|回應|他|续|0.968/0.924/1.000
30|8|回應|他|续|0.962/0.893/1.000
31|秒|回應|他|续|0.963/0.894/1.000
32|5|回應|比利牛斯|续|0.972/0.960/1.000
