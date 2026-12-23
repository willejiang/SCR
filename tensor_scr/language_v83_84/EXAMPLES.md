# 逐步转译

固定 8401。每行列出 P 的最高候选和概率，下一词片候选记为「续」。它的内容为当前 Qwen 预测的软词向量，表内只显示其最高词片。其余候选为原文词。末列为三行门值，实际读回为软词向量加门控的语义差量。␠ 表示空格，↵ 表示换行，� 可能是字节片段。

## 0 GUM_bio_hadid-14 

输入 He served as minister of finance after the overthrow of the monarch after the 1958 Iraqi coup 

参考弧 nsubj He served

- native ` d'état. He was the first`

- soft ` d'état. He was the first`

- trained8401 ` d'état. He was the first`

- trained8402 ` d'état. He was the first`

- full8401 ` d. in the as minister of minister`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠d|␠d|overthrow 96%|He 97%|续 100%|23%/31%/32%
2|'ét|'ét|overthrow 100%|finance 43%|续 100%|26%/35%/31%
3|at|at|overthrow 91%|He 70%|续 100%|33%/28%/36%
4|.|.|served 98%|He 96%|续 100%|23%/29%/32%
5|␠He|␠He|served 100%|overthrow 41%|续 100%|27%/29%/33%
6|␠was|␠was|served 100%|finance 45%|续 100%|24%/32%/31%
7|␠the|␠the|served 100%|minister 82%|续 100%|27%/35%/33%
8|␠first|␠first|served 100%|minister 79%|续 100%|29%/32%/37%

## 48 train-s2778 

输入 漢語專用的耶魯拼音是在二戰期間為方便在當地作戰的美軍士兵而開發的，另外三 

参考弧 obj 士兵 方便

- native `種耶魯拼音是為在英`

- soft `種耶魯拼音是二戰期間`

- trained8401 `種語言的拼音也都是在二`

- trained8402 `種語言的耶魯拼音在二`

- full8401 `種語言的的拼音的的語言`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|種|種|開發 99%|士兵 93%|续 100%|27%/32%/41%
2|耶|語言|開發 43%|士兵 57%|续 100%|21%/27%/41%
3|魯|的|在 91%|開發 98%|续 100%|23%/29%/42%
4|拼音|拼音|在 74%|軍 81%|续 100%|22%/24%/40%
5|是|也|在 68%|開發 99%|续 100%|23%/29%/42%
6|為|都是|開發 62%|開發 100%|续 100%|27%/31%/40%
7|在|在|在 79%|士兵 83%|续 100%|21%/24%/41%
8|英|二|在 82%|士兵 87%|续 100%|22%/25%/39%

## 1 GUM_bio_holt-60 

输入 Holt again started 2014 in Triple-A, but was called up May 17 after an injury 

参考弧 obj 2014 started

- native ` to his right knee. He was placed`

- soft ` to his right knee. He was placed`

- trained8401 ` to his right hand. He was called`

- trained8402 ` to his right knee. He was placed`

- full8401 ` to a to to  in  in`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠to|␠to|started 100%|Holt 100%|续 100%|37%/40%/30%
2|␠his|␠his|up 72%|injury 70%|续 100%|32%/34%/33%
3|␠right|␠right|up 69%|injury 64%|续 100%|31%/35%/32%
4|␠knee|␠hand|called 50%|17 78%|续 100%|35%/40%/31%
5|.|.|started 100%|injury 98%|续 100%|32%/32%/30%
6|␠He|␠He|started 96%|injury 100%|续 100%|28%/27%/33%
7|␠was|␠was|started 87%|Holt 96%|续 100%|37%/34%/30%
8|␠placed|␠called|started 99%|injury 95%|续 100%|35%/32%/32%

## 2 GUM_bio_gordon-3 

输入 He was descended from a family of Aberdeenshire, holders of the 

参考弧 nsubj:pass He descended

- native ` title of Earl of Aberdeenshire`

- soft ` title of Earl of Aberdeenshire`

- trained8401 ` title of Earl of Aberdeenshire`

- trained8402 ` title of Earl of Aberdeenshire`

- full8401 ` title of the of, of. the`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠title|␠title|of 64%|descended 90%|续 100%|26%/36%/30%
2|␠of|␠of|of 60%|descended 68%|续 100%|24%/34%/31%
3|␠Earl|␠Earl|descended 79%|Aberdeenshire 47%|续 100%|26%/35%/30%
4|␠of|␠of|descended 100%|family 43%|续 100%|25%/29%/31%
5|␠Aber|␠Aber|descended 99%|descended 73%|续 100%|27%/37%/36%
6|de|de|descended 100%|Aberdeenshire 100%|续 100%|26%/36%/28%
7|ens|ens|holders 88%|descended 97%|续 100%|28%/29%/31%
8|hire|hire|descended 97%|descended 90%|续 100%|24%/28%/31%

## 3 GUM_bio_jerome-9 

输入 Jerome is recognised as a saint and Doctor of the Church by the Catholic Church, the Eastern Orthodox 

参考弧 nsubj:pass Jerome recognised

- native ` Church, and the Anglican Communion`

- soft ` Church, and the Anglican Communion`

- trained8401 ` Church, and the Anglican Church.`

- trained8402 ` Church, and the Anglican Church.`

- full8401 ` Church, and the the patron of the`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠Church|␠Church|and 99%|saint 86%|续 100%|28%/29%/31%
2|,|,|recognised 96%|saint 70%|续 100%|26%/27%/31%
3|␠and|␠and|recognised 81%|saint 52%|续 100%|31%/28%/31%
4|␠the|␠the|and 55%|is 99%|续 100%|31%/27%/31%
5|␠Anglic|␠Anglic|and 95%|is 54%|续 100%|30%/28%/33%
6|an|an|by 91%|Catholic 93%|Jerome 79%|35%/25%/32%
7|␠Comm|␠Church|and 100%|saint 79%|续 100%|24%/28%/32%
8|union|.|recognised 93%|Jerome 99%|续 100%|24%/26%/32%

## 4 GUM_fiction_moon-19 

输入 And when I saw that the reef was but the black basalt crown of a shocking eikon whose monstrous forehead now shown in the dim moonlight and whose vile hooves must paw the hellish ooze miles below, I shrieked and shrieked 

参考弧 nsubj I shrieked

- native `, and I cried out, and I`

- soft `, and I cried out, and I`

- trained8401 `, and I cried out, and I`

- trained8402 `, and I cried out, and I`

- full8401 `, and, and I, and I`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|,|,|paw 70%|I 99%|续 100%|31%/26%/31%
2|␠and|␠and|paw 80%|I 97%|续 100%|26%/27%/31%
3|␠I|␠I|shrieked 61%|I 96%|续 100%|27%/29%/31%
4|␠cried|␠cried|shrieked 96%|ooze 55%|续 100%|27%/33%/31%
5|␠out|␠out|shrieked 53%|I 100%|续 100%|28%/26%/31%
6|,|,|shrieked 93%|I 99%|续 100%|29%/25%/31%
7|␠and|␠and|paw 81%|I 99%|续 100%|26%/28%/31%
8|␠I|␠I|shrieked 62%|I 95%|续 100%|26%/29%/31%

## 5 GUM_bio_theodorus-8 

输入 Praying and weeping, Theodorus became determined that 

参考弧 nsubj Theodorus became

- native ` the people of Athens should be free from`

- soft ` the people should be taught the truth of`

- trained8401 ` the son should be a philosopher. He`

- trained8402 ` the people of Athens should be free from`

- full8401 ` the a the the, the, the`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠the|␠the|became 100%|weeping 94%|续 100%|26%/28%/31%
2|␠people|␠son|became 100%|weeping 98%|续 100%|25%/29%/30%
3|␠of|␠should|became 99%|weeping 77%|续 100%|26%/30%/31%
4|␠Athens|␠be|became 99%|weeping 54%|续 100%|27%/27%/32%
5|␠should|␠a|became 99%|determined 89%|续 100%|26%/26%/31%
6|␠be|␠philosopher|became 100%|weeping 94%|续 100%|25%/35%/31%
7|␠free|.|became 98%|determined 96%|续 100%|27%/30%/31%
8|␠from|␠He|became 100%|weeping 82%|续 100%|26%/30%/32%

## 6 GUM_podcast_movie-4 

输入 Well, I think it's just about a year 

参考弧 nsubj I think

- native ` ago that I was in a car accident`

- soft ` ago now. I was in the middle`

- trained8401 ` ago now. I've been working on`

- trained8402 ` ago now. I've been trying to`

- full8401 ` ago, and I I was, I`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠ago|␠ago|'s 95%|I 99%|续 100%|26%/27%/30%
2|␠that|␠now|'s 93%|I 100%|续 100%|27%/26%/31%
3|␠I|.|'s 92%|year 85%|续 100%|28%/26%/31%
4|␠was|␠I|'s 90%|I 100%|续 100%|27%/26%/32%
5|␠in|'ve|'s 98%|year 84%|续 100%|26%/34%/31%
6|␠a|␠been|'s 94%|I 100%|续 100%|27%/28%/31%
7|␠car|␠working|'s 91%|I 100%|续 100%|28%/28%/30%
8|␠accident|␠on|'s 89%|I 100%|续 100%|26%/26%/30%

## 7 GUM_fiction_time-32 

输入 And along the margin where the water sometimes broke was a thick incrustation 

参考弧 nsubj water broke

- native ` of algae, which was a very good`

- soft ` of algae, which was a very good`

- trained8401 ` of algae, which was a very good`

- trained8402 ` of algae, which was a very good`

- full8401 ` of, and, and, and,`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠of|␠of|broke 100%|water 100%|续 100%|24%/25%/31%
2|␠algae|␠algae|broke 100%|water 100%|续 100%|27%/25%/31%
3|,|,|broke 100%|water 100%|续 100%|27%/25%/31%
4|␠which|␠which|broke 100%|water 100%|续 100%|26%/24%/31%
5|␠was|␠was|broke 100%|water 100%|续 100%|29%/24%/31%
6|␠a|␠a|broke 100%|water 100%|续 100%|26%/25%/31%
7|␠very|␠very|broke 100%|water 100%|续 100%|24%/35%/31%
8|␠good|␠good|broke 100%|water 100%|续 100%|26%/29%/31%

## 8 GUM_academic_theropod-6 

输入 In fact, the control-weight subjects showed a more horizontally oriented femur during walking with respect to the control group 

参考弧 obj femur showed

- native `. The control-weight subjects also showed a`

- soft `. The control-weight subjects also showed a`

- trained8401 `. The control-weight subjects also showed a`

- trained8402 `. The results of the control-weight subjects`

- full8401 `. ( a more a more a more`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|.|.|showed 99%|subjects 65%|续 100%|28%/29%/30%
2|␠The|␠The|showed 99%|control 74%|续 100%|28%/30%/32%
3|␠control|␠control|showed 98%|control 44%|续 100%|27%/32%/29%
4|-weight|-weight|showed 100%|to 45%|续 100%|32%/30%/29%
5|␠subjects|␠subjects|showed 100%|to 42%|续 100%|30%/29%/29%
6|␠also|␠also|showed 100%|subjects 85%|续 100%|28%/32%/31%
7|␠showed|␠showed|showed 100%|subjects 93%|续 100%|29%/32%/31%
8|␠a|␠a|showed 99%|subjects 92%|续 100%|28%/31%/30%

## 9 GUM_whow_basil-36 

输入 Once two sets of leaves have formed, basil can be 

参考弧 nsubj sets formed

- native ` used to make a variety of dishes.`

- soft ` used to make a variety of dishes.`

- trained8401 ` used to make a variety of dishes.`

- trained8402 ` used to make a variety of dishes.`

- full8401 ` used in a. of. The sets`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠used|␠used|formed 65%|sets 95%|续 100%|28%/30%/31%
2|␠to|␠to|formed 92%|sets 99%|续 100%|27%/30%/31%
3|␠make|␠make|have 79%|basil 53%|续 100%|25%/34%/31%
4|␠a|␠a|have 97%|sets 100%|续 100%|28%/26%/31%
5|␠variety|␠variety|be 92%|basil 81%|续 100%|24%/33%/31%
6|␠of|␠of|have 85%|sets 100%|续 100%|26%/30%/31%
7|␠dishes|␠dishes|have 73%|sets 90%|续 100%|25%/32%/31%
8|.|.|formed 88%|sets 99%|续 100%|26%/30%/31%

## 10 GUM_vlog_college-5 

输入 So I was kind of like, maybe I should vlog today and just see how my day turns 

参考弧 nsubj day turns

- native ` out. I'm not sure if I`

- soft ` out. I'm not a fan of`

- trained8401 ` out. I’m not a big fan`

- trained8402 ` out. I’m not a big fan`

- full8401 ` out. I like, I like,`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠out|␠out|turns 99%|I 96%|续 100%|29%/26%/29%
2|.|.|turns 100%|turns 99%|续 100%|29%/29%/30%
3|␠I|␠I|turns 100%|turns 99%|续 100%|29%/29%/31%
4|'m|’m|maybe 73%|turns 42%|续 100%|27%/35%/31%
5|␠not|␠not|turns 97%|kind 66%|续 100%|29%/26%/30%
6|␠sure|␠a|turns 91%|I 74%|续 100%|28%/27%/30%
7|␠if|␠big|should 79%|I 99%|续 100%|27%/28%/31%
8|␠I|␠fan|turns 100%|turns 80%|续 100%|32%/29%/30%

## 11 GUM_whow_basil-17 

输入 Basil needs warm air and sun to do well, so it's often easiest to start the 

参考弧 obj air needs

- native ` day with a warm cup of coffee and`

- soft ` day with a warm cup of coffee and`

- trained8401 ` day with a warm cup of coffee.`

- trained8402 ` day with a warm drink. The warm`

- full8401 ` day with fresh conditioning. and the air`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠day|␠day|air 100%|air 100%|续 100%|23%/29%/31%
2|␠with|␠with|air 48%|Basil 100%|续 100%|25%/27%/31%
3|␠a|␠a|air 98%|air 90%|续 100%|24%/28%/31%
4|␠warm|␠warm|air 100%|air 98%|续 100%|22%/29%/31%
5|␠cup|␠cup|air 98%|air 100%|续 100%|25%/33%/31%
6|␠of|␠of|air 88%|Basil 75%|续 100%|26%/26%/31%
7|␠coffee|␠coffee|air 69%|Basil 54%|续 100%|26%/27%/31%
8|␠and|.|air 95%|air 91%|续 100%|25%/28%/31%

## 12 GUM_bio_enfant-10 

输入 He arrived in 1777 at the age of 23, and served as a military 

参考弧 nsubj He arrived

- native ` officer in the British Army. He was`

- soft ` officer in the British Army. He was`

- trained8401 ` officer in the British Army. He was`

- trained8402 ` officer in the British Army. He was`

- full8401 ` officer in the  as a  as`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠officer|␠officer|arrived 97%|age 100%|续 100%|34%/31%/35%
2|␠in|␠in|served 99%|He 97%|续 100%|29%/32%/31%
3|␠the|␠the|served 66%|age 100%|续 100%|35%/34%/34%
4|␠British|␠British|served 100%|served 99%|续 100%|25%/29%/35%
5|␠Army|␠Army|served 100%|served 59%|续 100%|26%/29%/37%
6|.|.|served 100%|age 99%|续 100%|26%/29%/31%
7|␠He|␠He|served 97%|age 95%|续 100%|27%/27%/32%
8|␠was|␠was|arrived 74%|age 100%|续 100%|25%/31%/30%

## 13 GUM_speech_destiny-25 

输入 Peace is said to be indivisible, so is freedom, so is prosperity now, and also is disaster 

参考弧 nsubj:pass Peace said

- native `. This is a view of ____.↵`

- soft `. This is a view of ____.↵`

- trained8401 `. This is a view of ____.↵`

- trained8402 `. This is a view of ____.↵`

- full8401 `. to be to, and to freedom`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|.|.|said 100%|Peace 59%|续 100%|26%/30%/31%
2|␠This|␠This|said 88%|freedom 100%|续 100%|29%/29%/32%
3|␠is|␠is|said 65%|freedom 100%|续 100%|30%/30%/31%
4|␠a|␠a|said 91%|freedom 100%|续 100%|28%/30%/31%
5|␠view|␠view|freedom 100%|freedom 100%|续 100%|25%/33%/30%
6|␠of|␠of|said 100%|freedom 100%|续 100%|25%/30%/31%
7|␠____|␠____|freedom 98%|freedom 100%|续 100%|28%/31%/31%
8|.↵|.↵|freedom 69%|freedom 100%|续 100%|27%/30%/30%

## 14 GUM_bio_goode-26 

输入 Goode was educated at Exeter School, an independent school in Exeter, Devon, [4] followed by 

参考弧 nsubj:pass Goode educated

- native ` a career in the British Army. He`

- soft ` a career in the British Army. He`

- trained8401 ` a career in the British Army, serving`

- trained8402 ` a career in the music and theatre industry`

- full8401 ` a by the University by the University.`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠a|␠a|followed 99%|Goode 98%|续 100%|27%/24%/30%
2|␠career|␠career|by 77%|Goode 98%|续 100%|24%/31%/28%
3|␠in|␠in|followed 100%|Goode 99%|续 100%|26%/29%/30%
4|␠the|␠the|followed 100%|Goode 100%|续 100%|27%/28%/30%
5|␠British|␠British|by 80%|Goode 100%|续 100%|25%/26%/30%
6|␠Army|␠Army|by 94%|Goode 100%|续 100%|29%/31%/32%
7|.|,|followed 100%|Goode 99%|续 100%|26%/26%/31%
8|␠He|␠serving|followed 100%|Exeter 77%|续 100%|27%/27%/31%

## 15 GUM_vlog_covid-23 

输入 Even though I was wearing a mask, she wasn't wearing a 

参考弧 nsubj she wearing

- native ` mask.  Given the context: How`

- soft ` mask.  Given the context: How`

- trained8401 ` mask.  Given the context of the`

- trained8402 ` mask.  Given the context, what`

- full8401 ` mask. a was a↵↵↵↵↵↵`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠mask|␠mask|wearing 100%|she 100%|续 100%|24%/32%/29%
2|.|.|wearing 100%|she 100%|续 100%|29%/26%/29%
3|␠|␠|wearing 100%|she 100%|续 100%|27%/26%/32%
4|␠Given|␠Given|wearing 100%|mask 81%|续 100%|41%/27%/32%
5|␠the|␠the|wearing 100%|Even 100%|续 100%|35%/37%/32%
6|␠context|␠context|wearing 100%|Even 78%|wearing 100%|31%/33%/36%
7|:|␠of|wearing 100%|a 49%|续 100%|26%/35%/29%
8|␠How|␠the|wearing 100%|Even 100%|续 100%|28%/27%/29%

## 16 GUM_news_defector-21 

输入 To "route out" in Scientology jargon refers to the member who wishes to leave proceeding through a set 

参考弧 nsubj member proceeding

- native ` of procedures to achieve a goal. The`

- soft ` of procedures to achieve a goal. The`

- trained8401 ` of procedures to a "new" place`

- trained8402 ` of procedures to achieve a higher level of`

- full8401 ` of, and, and, and wishes`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠of|␠of|wishes 97%|who 72%|续 100%|27%/26%/29%
2|␠procedures|␠procedures|wishes 84%|who 59%|续 100%|24%/22%/29%
3|␠to|␠to|wishes 82%|member 97%|续 100%|23%/27%/31%
4|␠achieve|␠a|route 69%|member 95%|续 100%|26%/26%/31%
5|␠a|␠"|wishes 88%|member 91%|续 100%|24%/28%/30%
6|␠goal|new|wishes 71%|member 66%|who 100%|24%/29%/29%
7|.|"|wishes 98%|who 89%|续 100%|30%/29%/30%
8|␠The|␠place|wishes 96%|who 97%|续 100%|27%/26%/29%

## 17 GUM_speech_data-47 

输入 When we see user experience, let's make it about human experience, and whenever we hear that a singularity is near 

参考弧 nsubj we hear

- native `, we should think about the human experience`

- soft `, we should think about the human impact`

- trained8401 `, let think of the future of the`

- trained8402 `, we should think about the human experience`

- full8401 `, the talk about the sing. hear`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|,|,|hear 100%|we 97%|续 100%|26%/27%/30%
2|␠we|␠let|hear 100%|we 99%|续 100%|28%/27%/31%
3|␠should|␠think|hear 100%|we 88%|续 100%|27%/35%/31%
4|␠think|␠of|hear 100%|we 78%|续 100%|26%/29%/30%
5|␠about|␠the|hear 100%|we 70%|续 100%|24%/31%/30%
6|␠the|␠future|hear 100%|we 97%|续 100%|24%/27%/29%
7|␠human|␠of|hear 100%|we 75%|续 100%|27%/31%/31%
8|␠experience|␠the|hear 100%|we 70%|续 100%|26%/30%/31%

## 18 GUM_academic_huh-30 

输入 Sequences of other-initiated repair have been identified in every spoken language investigated so far [14], [15], 

参考弧 nsubj:pass Sequences identified

- native ` [16], [17],`

- soft ` [16], [17],`

- trained8401 ` [16], [17],`

- trained8402 ` [16], [17],`

- full8401 ` [1, been been identified in↵`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠[|␠[|have 67%|Sequences 100%|续 100%|26%/25%/31%
2|1|1|have 99%|repair 95%|续 100%|33%/31%/31%
3|6|6|have 100%|Sequences 100%|续 100%|32%/34%/30%
4|],|],|have 100%|Sequences 100%|续 100%|34%/39%/32%
5|␠[|␠[|have 79%|Sequences 100%|续 100%|26%/24%/31%
6|1|1|have 100%|Sequences 83%|续 100%|33%/30%/31%
7|7|7|have 100%|Sequences 100%|续 100%|30%/32%/30%
8|],|],|have 100%|Sequences 100%|续 100%|34%/39%/32%

## 19 GUM_academic_economics-8 

输入 Thus, institutions also determine the level of uncertainty to which individuals 

参考弧 obj level determine

- native ` and organizations are exposed. The level of`

- soft ` and organizations are exposed. The level of`

- trained8401 ` and organizations are exposed. The level of`

- trained8402 ` and organizations are exposed. The level of`

- full8401 ` and their risk to. the level of`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠and|␠and|determine 100%|level 50%|续 100%|34%/40%/32%
2|␠organizations|␠organizations|determine 100%|individuals 96%|续 100%|30%/30%/31%
3|␠are|␠are|determine 100%|level 56%|续 100%|33%/39%/32%
4|␠exposed|␠exposed|determine 100%|Thus 95%|续 100%|32%/36%/31%
5|.|.|determine 100%|which 62%|续 100%|28%/33%/31%
6|␠The|␠The|determine 100%|individuals 100%|续 100%|29%/27%/32%
7|␠level|␠level|determine 100%|individuals 100%|续 100%|26%/31%/31%
8|␠of|␠of|determine 100%|which 87%|续 100%|33%/32%/31%

## 20 GUM_speech_maiden-32 

输入 I can now happily and proudly call them Senator PADILLA 

参考弧 obj them call

- native `, Senator PADILLA, Senator PADILLA`

- soft `, Senator PADILLA, Senator PADILLA`

- trained8401 `, Senator PADILLA, Senator PADILLA`

- trained8402 `, Senator PADILLA, Senator PADILLA`

- full8401 `, the, the, call, the`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|,|,|call 95%|can 100%|续 100%|26%/28%/30%
2|␠Senator|␠Senator|call 77%|PADILLA 83%|续 100%|31%/26%/32%
3|␠PAD|␠PAD|call 47%|can 49%|续 100%|31%/27%/31%
4|ILLA|ILLA|call 79%|can 99%|续 100%|28%/34%/29%
5|,|,|call 93%|can 50%|续 100%|29%/27%/31%
6|␠Senator|␠Senator|call 52%|PADILLA 81%|续 100%|31%/25%/32%
7|␠PAD|␠PAD|call 60%|can 99%|续 100%|30%/28%/30%
8|ILLA|ILLA|call 69%|can 100%|续 100%|27%/33%/28%

## 21 GUM_voyage_fortlee-38 

输入 Fort Lee is known and named for the story of how General George Washington was forced to evacuate the area in November of 1776 and begin his famous 

参考弧 obj area evacuate

- native ` retreat to Valley Forge. The town is`

- soft ` retreat to Valley Forge. The town is`

- trained8401 ` retreat to Valley Forge. The town was`

- trained8402 ` retreat to Valley Forge. The town was`

- full8401 ` retreat. Washington. Washington was the the`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠retreat|␠retreat|evacuate 100%|area 86%|续 100%|23%/33%/28%
2|␠to|␠to|evacuate 100%|George 95%|续 100%|24%/27%/29%
3|␠Valley|␠Valley|evacuate 99%|George 96%|续 100%|28%/35%/31%
4|␠Forge|␠Forge|evacuate 98%|story 69%|续 100%|24%/39%/30%
5|.|.|evacuate 100%|George 97%|续 100%|25%/26%/31%
6|␠The|␠The|evacuate 100%|George 79%|续 100%|24%/27%/31%
7|␠town|␠town|evacuate 100%|George 82%|续 100%|26%/29%/29%
8|␠is|␠was|evacuate 100%|Fort 69%|续 100%|27%/29%/31%

## 22 GUM_court_equality-3 

输入 My Lord the Chief Justice may recognize, my Lords, that the Hindu Marriage Act is not 

参考弧 nsubj Lord recognize

- native ` a law of India. It is a`

- soft ` a law of India. It is a`

- trained8401 ` a law of the land, but a`

- trained8402 ` a law of the land, and that`

- full8401 ` a law, and, and, and`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠a|␠a|recognize 100%|Marriage 69%|续 100%|26%/28%/31%
2|␠law|␠law|is 78%|Marriage 87%|续 100%|28%/39%/32%
3|␠of|␠of|recognize 100%|Marriage 90%|续 100%|26%/32%/31%
4|␠India|␠the|recognize 100%|Marriage 62%|续 100%|31%/28%/33%
5|.|␠land|recognize 100%|Act 79%|续 100%|30%/36%/33%
6|␠It|,|recognize 100%|Marriage 73%|续 100%|28%/30%/31%
7|␠is|␠but|recognize 100%|Marriage 62%|续 100%|28%/30%/32%
8|␠a|␠a|recognize 100%|Marriage 95%|续 100%|28%/28%/31%

## 23 GUM_conversation_vet-102 

输入 And if she — you know, if we did it 

参考弧 obj it did

- native `, she would be a very good candidate`

- soft `, she would be a very good mother`

- trained8401 `, she would be a great, great`

- trained8402 `, she would be a great, great`

- full8401 `, would have, you know, you`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|,|,|did 95%|we 93%|续 100%|28%/28%/31%
2|␠she|␠she|did 58%|we 96%|续 100%|27%/27%/31%
3|␠would|␠would|did 98%|it 100%|续 100%|27%/29%/30%
4|␠be|␠be|did 100%|you 60%|续 100%|27%/29%/30%
5|␠a|␠a|did 99%|we 89%|续 100%|28%/27%/31%
6|␠very|␠great|did 99%|you 72%|续 100%|30%/34%/31%
7|␠good|,|did 100%|you 55%|续 100%|32%/32%/31%
8|␠candidate|␠great|did 100%|we 85%|续 100%|27%/27%/31%

## 24 GUM_essay_ghost-30 

输入 But its launch coincides with intense efforts to better-understand and control the human brain, and breakthroughs 

参考弧 obj brain understand

- native ` in the field of neurotechnology are expected`

- soft ` in the field of neurotechnology are expected`

- trained8401 ` in the field of neuroimaging are`

- trained8402 ` in the field of neuro-technology are`

- full8401 ` in technology are the brain, and control`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠in|␠in|control 99%|brain 89%|续 100%|27%/31%/30%
2|␠the|␠the|control 88%|and 45%|续 100%|26%/28%/30%
3|␠field|␠field|control 99%|launch 80%|续 100%|26%/27%/29%
4|␠of|␠of|control 99%|brain 99%|续 100%|28%/31%/30%
5|␠neuro|␠neuro|control 82%|But 90%|续 100%|28%/30%/31%
6|technology|im|coincides 98%|But 44%|续 100%|35%/26%/27%
7|␠are|aging|coincides 72%|breakthroughs 72%|续 100%|36%/30%/29%
8|␠expected|␠are|control 99%|But 100%|续 100%|28%/31%/28%

## 25 GUM_court_property-59 

输入 Because if you are going to separate property right in the race itself from the location of it, then I 

参考弧 obj right separate

- native ` think that's a good idea. And`

- soft ` think that's a good idea. And`

- trained8401 ` think that's a good thing. And`

- trained8402 ` think that's a good thing to do`

- full8401 ` think the property, it, it,`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠think|␠think|separate 92%|location 58%|续 100%|27%/36%/31%
2|␠that|␠that|separate 85%|I 56%|续 100%|27%/29%/32%
3|'s|'s|separate 81%|location 64%|续 100%|28%/32%/31%
4|␠a|␠a|separate 95%|I 99%|续 100%|29%/33%/31%
5|␠good|␠good|you 84%|I 96%|续 100%|28%/40%/30%
6|␠idea|␠thing|you 71%|I 74%|续 100%|29%/29%/30%
7|.|.|separate 96%|location 79%|续 100%|29%/30%/31%
8|␠And|␠And|going 68%|I 65%|续 100%|28%/28%/32%

## 26 GUM_podcast_movie-23 

输入 So you've got actors, you've got artists, you've 

参考弧 obj artists got

- native ` got writers, you've got directors,`

- soft ` got writers, you've got directors,`

- trained8401 ` got writers, you've got directors,`

- trained8402 ` got writers, you've got directors,`

- full8401 ` got writers, you got all the all`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠got|␠got|got 100%|you 50%|续 100%|28%/37%/31%
2|␠writers|␠writers|got 100%|you 100%|续 100%|27%/32%/31%
3|,|,|got 100%|you 100%|续 100%|26%/30%/30%
4|␠you|␠you|got 100%|you 100%|续 100%|27%/28%/31%
5|'ve|'ve|got 100%|actors 78%|续 100%|31%/39%/31%
6|␠got|␠got|got 100%|you 99%|续 100%|28%/37%/31%
7|␠directors|␠directors|got 100%|you 100%|续 100%|28%/31%/30%
8|,|,|got 100%|you 100%|续 100%|27%/29%/30%

## 27 GUM_essay_dividends-26 

输入 As in Alaska, enrollment could be done online and payments could wired 

参考弧 nsubj:pass payments wired

- native ` to the school. The school would then`

- soft ` to the bank account of the student.`

- trained8401 ` to a bank account. The government would`

- trained8402 ` to the school. The school would be`

- full8401 ` to the bank. in the in.`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠to|␠to|be 82%|payments 97%|续 100%|29%/27%/30%
2|␠the|␠a|be 99%|enrollment 91%|续 100%|28%/29%/31%
3|␠school|␠bank|be 99%|payments 67%|续 100%|27%/31%/32%
4|.|␠account|be 100%|enrollment 99%|续 100%|30%/30%/31%
5|␠The|.|be 72%|payments 64%|续 100%|28%/30%/31%
6|␠school|␠The|be 55%|enrollment 75%|续 100%|30%/26%/32%
7|␠would|␠government|be 93%|payments 95%|续 100%|29%/28%/30%
8|␠then|␠would|be 89%|enrollment 78%|续 100%|32%/31%/30%

## 28 GUM_bio_moreau-29 

输入 Her parents separated permanently while Moreau was at the conservatory and her mother, "after 24 difficult years in France, returned 

参考弧 nsubj mother returned

- native ` to her native France and was reunited with`

- soft ` to her native France and was reunited with`

- trained8401 ` to her native France and was reunited with`

- trained8402 ` to her native country." The family moved`

- full8401 ` to and to to to to to to`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠to|␠to|separated 97%|years 100%|续 100%|30%/24%/31%
2|␠her|␠her|separated 76%|years 100%|续 100%|27%/30%/33%
3|␠native|␠native|returned 100%|years 100%|续 100%|26%/29%/30%
4|␠France|␠France|returned 98%|years 100%|续 100%|29%/28%/31%
5|␠and|␠and|separated 87%|years 100%|续 100%|29%/26%/31%
6|␠was|␠was|separated 86%|years 100%|续 100%|27%/30%/31%
7|␠reunited|␠reunited|separated 56%|years 97%|续 100%|26%/27%/31%
8|␠with|␠with|separated 96%|years 100%|续 100%|29%/24%/31%

## 29 GUM_academic_replication-10 

输入 In some fields, a flourishing metascience, that is, the scientific study of science (see Munafò et al., 2017), has included syntheses assessing the quantity and nature of replication 

参考弧 obj quantity assessing

- native ` studies. However, the field of science`

- soft ` studies. The field has also included the`

- trained8401 ` studies. The synthesis is based on the`

- trained8402 ` studies. the literature. This is a`

- full8401 ` studies in, and, and, and`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠studies|␠studies|included 90%|quantity 38%|续 100%|26%/26%/31%
2|.|.|included 97%|nature 76%|续 100%|24%/30%/31%
3|␠However|␠The|included 82%|replication 86%|续 100%|27%/24%/31%
4|,|␠synthesis|included 86%|quantity 56%|续 100%|26%/26%/30%
5|␠the|␠is|included 88%|nature 56%|续 100%|27%/27%/30%
6|␠field|␠based|included 94%|quantity 73%|续 100%|26%/28%/31%
7|␠of|␠on|included 97%|that 55%|续 100%|29%/26%/30%
8|␠science|␠the|included 73%|replication 56%|续 100%|26%/23%/30%

## 30 GUM_letter_roomers-19 

输入 THE ONLY DANGER ABOUT AFTER LIGHTS STUDYING IS BEING REPORTED BY THE VICTOR OR PINKERTON GUARDS 

参考弧 nsubj:pass DANGER REPORTED

- native `. THE STUDY IS NOT AVOID`

- soft `. THE STUDY IS NOT AVOID`

- trained8401 `. THE STUDY IS NOT AVOID`

- trained8402 `. THE STUDY IS NOT TO BE`

- full8401 `. THE THE THE LIGHTING THE THE`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|.|.|BEING 98%|VICTOR 72%|续 100%|27%/30%/31%
2|␠THE|␠THE|REPORTED 85%|VICTOR 80%|续 100%|29%/23%/31%
3|␠STUD|␠STUD|BEING 97%|BEING 94%|续 100%|27%/25%/32%
4|Y|Y|BEING 97%|BEING 76%|续 100%|30%/29%/30%
5|␠IS|␠IS|REPORTED 97%|VICTOR 89%|续 100%|31%/26%/31%
6|␠NOT|␠NOT|BEING 98%|BEING 34%|续 100%|28%/27%/31%
7|␠A|␠A|BEING 94%|BEING 43%|续 100%|27%/27%/31%
8|VOID|VOID|BEING 96%|续 83%|续 100%|28%/32%/31%

## 31 GUM_podcast_brave-53 

输入 I call that out because when you do that style of comedy, that should 

参考弧 obj style do

- native ` be the first thing you do. And`

- soft ` be the first thing you do. And`

- trained8401 ` be the first thing you do. And`

- trained8402 ` be the first thing you do. And`

- full8401 ` be the, it, it. it`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠be|␠be|do 99%|you 72%|续 100%|27%/27%/30%
2|␠the|␠the|do 100%|you 53%|续 100%|28%/27%/31%
3|␠first|␠first|should 95%|you 84%|续 100%|26%/27%/29%
4|␠thing|␠thing|should 55%|that 64%|续 100%|29%/32%/29%
5|␠you|␠you|should 74%|that 89%|续 100%|27%/28%/31%
6|␠do|␠do|do 100%|that 49%|续 100%|28%/37%/31%
7|.|.|do 95%|that 96%|续 100%|30%/30%/30%
8|␠And|␠And|do 99%|that 91%|续 100%|27%/28%/32%

## 32 GUM_conversation_artist-19 

输入 Some kinda city, about hundred miles away, I thought 

参考弧 nsubj I thought

- native `. I had been to a few places`

- soft `. I had been meaning to visit for`

- trained8401 `. I had been to a few places`

- trained8402 `. I had been to a few places`

- full8401 `. I was, I thought thought thought`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|.|.|thought 100%|I 100%|续 100%|25%/27%/30%
2|␠I|␠I|thought 100%|I 100%|续 100%|28%/27%/31%
3|␠had|␠had|thought 100%|I 90%|续 100%|26%/31%/30%
4|␠been|␠been|thought 100%|I 100%|续 100%|25%/31%/31%
5|␠to|␠to|thought 100%|I 100%|续 100%|27%/28%/30%
6|␠a|␠a|thought 100%|I 100%|续 100%|29%/26%/31%
7|␠few|␠few|续 57%|I 100%|续 100%|24%/29%/31%
8|␠places|␠places|thought 100%|I 61%|续 100%|28%/26%/31%

## 33 GUM_bio_padalecki-26 

输入 It owns the title of the longest-running North American sci 

参考弧 obj title owns

- native `-fi franchise, and it has been the`

- soft `-fi franchise, and it has been the`

- trained8401 `-fi franchise, and it has been the`

- trained8402 `-fi franchise, and has been the subject`

- full8401 `-fi and the title of the title of`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|-fi|-fi|owns 100%|North 100%|续 100%|27%/29%/29%
2|␠franchise|␠franchise|owns 100%|North 54%|续 100%|28%/30%/30%
3|,|,|owns 100%|title 100%|续 100%|28%/29%/32%
4|␠and|␠and|owns 100%|title 100%|续 100%|25%/29%/31%
5|␠it|␠it|owns 100%|title 100%|续 100%|28%/29%/32%
6|␠has|␠has|owns 100%|title 99%|续 100%|28%/35%/31%
7|␠been|␠been|owns 100%|title 100%|续 100%|28%/31%/31%
8|␠the|␠the|owns 100%|title 100%|续 100%|27%/31%/32%

## 34 GUM_academic_mutation-23 

输入 From these data, we generate the mutation operator, in the form of on aspect, which will then be 

参考弧 obj operator generate

- native ` used to generate the mutation operator for the`

- soft ` used to generate the mutation operator for the`

- trained8401 ` used to generate the mutation operator for the`

- trained8402 ` used to generate the mutation operator for the`

- full8401 ` used to the the mutation mutation the mutation`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠used|␠used|generate 100%|we 64%|续 100%|29%/28%/31%
2|␠to|␠to|generate 96%|we 84%|续 100%|24%/26%/30%
3|␠generate|␠generate|generate 99%|we 99%|续 100%|28%/25%/31%
4|␠the|␠the|generate 100%|which 89%|续 100%|32%/32%/31%
5|␠mutation|␠mutation|generate 100%|we 79%|续 100%|30%/34%/30%
6|␠operator|␠operator|generate 100%|which 62%|续 100%|32%/31%/30%
7|␠for|␠for|generate 99%|which 95%|续 100%|27%/31%/30%
8|␠the|␠the|generate 99%|which 73%|续 100%|29%/30%/31%

## 35 GUM_voyage_chatham-5 

输入 The islands lie 860 km east of Christchurch, in the 

参考弧 nsubj islands lie

- native ` South Island of New Zealand. The islands`

- soft ` South Island of New Zealand. The islands`

- trained8401 ` South Island of New Zealand. The islands`

- trained8402 ` South Island of New Zealand. The islands`

- full8401 ` South of the  of the  `

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠South|␠South|lie 50%|east 87%|续 100%|24%/33%/31%
2|␠Island|␠Island|in 55%|islands 67%|续 100%|23%/35%/35%
3|␠of|␠of|in 95%|east 58%|续 100%|27%/32%/31%
4|␠New|␠New|lie 99%|east 89%|续 100%|27%/38%/33%
5|␠Zealand|␠Zealand|in 42%|east 99%|续 100%|28%/44%/36%
6|.|.|in 95%|east 87%|续 100%|28%/31%/32%
7|␠The|␠The|lie 90%|east 100%|续 100%|27%/28%/32%
8|␠islands|␠islands|lie 98%|east 99%|续 100%|24%/31%/30%

## 36 GUM_interview_licen-19 

输入 Will they be shown nationally or regionally, on NBC or on 

参考弧 nsubj:pass they shown

- native ` ABC? I'm not sure what you`

- soft ` ABC? I'm not sure what you`

- trained8401 ` ABC? I'm not sure what you`

- trained8402 ` ABC? I'm not sure. I`

- full8401 ` ABC??↵ on nationally on? on`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠ABC|␠ABC|shown 100%|Will 97%|续 100%|31%/29%/32%
2|?|?|shown 100%|nationally 49%|续 100%|28%/29%/31%
3|␠I|␠I|shown 100%|or 73%|续 100%|28%/28%/32%
4|'m|'m|shown 100%|shown 69%|续 100%|29%/34%/30%
5|␠not|␠not|shown 100%|Will 100%|续 100%|30%/25%/30%
6|␠sure|␠sure|shown 100%|Will 85%|续 100%|26%/28%/31%
7|␠what|␠what|shown 100%|or 98%|续 100%|28%/25%/31%
8|␠you|␠you|shown 100%|or 96%|续 100%|32%/26%/31%

## 37 GUM_news_warhol-33 

输入 That exhibit was part of a collaboration combining the collections from Duke University, located in Durham, North Carolina, and University of North Carolina at 

参考弧 obj collections combining

- native ` Chapel Hill, located in Chapel Hill,`

- soft ` Chapel Hill, located in Chapel Hill,`

- trained8401 ` Chapel Hill, located in Chapel Hill,`

- trained8402 ` Chapel Hill, located in Chapel Hill,`

- full8401 ` Chapel Hill in the collections from the collections`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠Chapel|␠Chapel|combining 100%|North 80%|续 100%|25%/27%/34%
2|␠Hill|␠Hill|of 47%|exhibit 87%|续 100%|27%/24%/28%
3|,|,|combining 100%|collections 77%|续 100%|24%/24%/30%
4|␠located|␠located|combining 100%|North 83%|续 100%|24%/25%/31%
5|␠in|␠in|combining 100%|exhibit 60%|续 100%|24%/24%/31%
6|␠Chapel|␠Chapel|combining 100%|续 67%|续 100%|28%/31%/31%
7|␠Hill|␠Hill|combining 83%|续 99%|续 100%|28%/24%/29%
8|,|,|combining 100%|collections 68%|续 100%|26%/27%/31%

## 38 GUM_textbook_evoethics-50 

输入 Once we get into the details, we can see that it also raises deep theoretical questions about evolutionary explanations, the relation of descriptive and normative 

参考弧 obj questions raises

- native ` accounts of the world, and the nature`

- soft ` accounts of morality, and the nature of`

- trained8401 ` accounts of morality, and the nature of`

- trained8402 ` accounts of morality, and the role of`

- full8401 ` accounts, and the in the, and`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠accounts|␠accounts|get 100%|details 67%|续 100%|26%/28%/30%
2|␠of|␠of|get 100%|we 84%|续 100%|25%/29%/30%
3|␠the|␠morality|get 100%|details 96%|续 100%|29%/28%/31%
4|␠world|,|get 100%|details 59%|续 100%|25%/30%/31%
5|,|␠and|get 100%|we 95%|续 100%|25%/28%/31%
6|␠and|␠the|get 100%|details 57%|续 100%|26%/27%/31%
7|␠the|␠nature|get 100%|we 100%|续 100%|25%/29%/30%
8|␠nature|␠of|get 100%|details 81%|续 100%|28%/27%/30%

## 39 GUM_news_clock-12 

输入 The Deseret News observed that the hashtag on Twitter, 

参考弧 nsubj News observed

- native ` #NoMoreTrump, was trending on`

- soft ` #NoMoreTrump, was trending on`

- trained8401 ` #NoToWar, has been trending`

- trained8402 ` #NoTime, was trending on the`

- full8401 ` #, is, is, is,`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠#|␠#|observed 100%|hashtag 82%|续 100%|26%/28%/32%
2|No|No|observed 98%|Deseret 75%|续 100%|25%/29%/29%
3|More|To|observed 86%|the 89%|续 95%|24%/28%/30%
4|Trump|War|observed 96%|News 58%|The 90%|31%/33%/28%
5|,|,|observed 99%|Deseret 99%|续 100%|29%/27%/29%
6|␠was|␠has|observed 100%|hashtag 100%|续 100%|25%/28%/31%
7|␠trending|␠been|observed 100%|Deseret 96%|续 100%|27%/26%/32%
8|␠on|␠trending|observed 100%|hashtag 97%|续 100%|25%/30%/32%

## 40 GUM_interview_ants-20 

输入 The name is a pun referencing ants, its primary topic, science 

参考弧 obj ants referencing

- native `, and the author, who is a`

- soft `, and its main character, a scientist`

- trained8401 `, and the author, who is a`

- trained8402 `, and the author, and the main`

- full8401 `, and, and, and, and`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|,|,|referencing 100%|pun 100%|续 100%|25%/28%/30%
2|␠and|␠and|referencing 100%|pun 100%|续 100%|27%/31%/31%
3|␠the|␠the|referencing 100%|pun 100%|续 100%|30%/34%/31%
4|␠author|␠author|referencing 100%|ants 84%|续 100%|26%/28%/31%
5|,|,|referencing 100%|pun 100%|续 100%|26%/31%/31%
6|␠who|␠who|referencing 100%|pun 100%|续 100%|26%/27%/31%
7|␠is|␠is|referencing 100%|pun 100%|续 100%|25%/31%/31%
8|␠a|␠a|referencing 100%|pun 100%|续 100%|26%/27%/31%

## 41 GUM_news_election-33 

输入 In the Kowloon East geographical constituency, pro-Beijing district councillor Wilson Or was elected 

参考弧 nsubj:pass councillor elected

- native ` in the 2018 general`

- soft ` in the 2018 general`

- trained8401 ` in the 2018 general`

- trained8402 ` in the 2018 election`

- full8401 ` in   in  in district.`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠in|␠in|elected 100%|district 99%|续 100%|26%/26%/32%
2|␠the|␠the|elected 100%|district 94%|续 100%|35%/28%/32%
3|␠|␠|elected 100%|district 76%|续 100%|33%/31%/32%
4|2|2|elected 100%|Kowloon 84%|续 100%|29%/28%/32%
5|0|0|elected 100%|district 100%|续 100%|36%/32%/31%
6|1|1|elected 100%|district 75%|续 100%|34%/38%/31%
7|8|8|elected 100%|district 98%|续 100%|36%/34%/30%
8|␠general|␠general|elected 100%|district 57%|续 100%|34%/27%/34%

## 42 GUM_news_soccer-28 

输入 In the 90th minute, Belgium made a change, 

参考弧 obj change made

- native ` and they sent in a 25`

- soft ` and they sent in a 25`

- trained8401 ` and they replaced the goalkeeper with a new`

- trained8402 ` and they replaced the goalkeeper with a new`

- full8401 ` and the  in the   `

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠and|␠and|made 100%|change 100%|续 100%|36%/34%/35%
2|␠they|␠they|made 100%|change 100%|续 100%|37%/37%/34%
3|␠sent|␠replaced|made 100%|change 100%|续 100%|34%/44%/32%
4|␠in|␠the|made 100%|change 99%|续 100%|38%/36%/33%
5|␠a|␠goalkeeper|made 100%|change 99%|续 100%|34%/34%/35%
6|␠|␠with|made 100%|change 98%|续 100%|35%/33%/32%
7|2|␠a|made 100%|change 100%|续 100%|39%/39%/34%
8|5|␠new|made 100%|change 88%|续 100%|36%/42%/37%

## 43 GUM_voyage_thailand-44 

输入 Women should make every effort to make way for monks on the street and give them 

参考弧 obj way make

- native ` a place to rest and rest. This`

- soft ` a place to rest and rest. This`

- trained8401 ` a place to rest and rest. This`

- trained8402 ` a place to rest and rest. This`

- full8401 ` a to to. to. to.`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠a|␠a|give 100%|effort 93%|续 100%|22%/29%/30%
2|␠place|␠place|give 100%|monks 90%|续 100%|24%/33%/31%
3|␠to|␠to|give 87%|effort 95%|续 100%|24%/28%/30%
4|␠rest|␠rest|give 99%|effort 93%|续 100%|23%/30%/31%
5|␠and|␠and|give 63%|effort 95%|续 100%|25%/28%/30%
6|␠rest|␠rest|give 100%|effort 94%|续 100%|23%/30%/30%
7|.|.|give 100%|effort 87%|续 100%|23%/27%/30%
8|␠This|␠This|give 96%|effort 68%|续 100%|24%/27%/33%

## 44 GUM_voyage_socotra-27 

输入 The monsoon occurs in July till mid-August (during July in the south east and south west 

参考弧 nsubj monsoon occurs

- native ` of India, and in the north east`

- soft ` of India, and in the north east`

- trained8401 ` of India, and in the north of`

- trained8402 ` of India). The monsoon is a`

- full8401 ` of in in in in in in occurs`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠of|␠of|occurs 100%|occurs 44%|续 100%|26%/30%/32%
2|␠India|␠India|occurs 99%|monsoon 100%|续 100%|31%/27%/33%
3|,|,|occurs 100%|occurs 69%|续 100%|29%/34%/32%
4|␠and|␠and|occurs 100%|occurs 82%|续 100%|27%/28%/32%
5|␠in|␠in|occurs 100%|occurs 98%|续 100%|30%/27%/32%
6|␠the|␠the|occurs 100%|monsoon 73%|续 100%|33%/28%/33%
7|␠north|␠north|occurs 94%|occurs 100%|续 100%|29%/29%/33%
8|␠east|␠of|occurs 100%|occurs 77%|续 100%|28%/32%/32%

## 45 GUM_interview_ants-46 

输入 The result that healthy ants die sooner when ingesting ROS [Reactive Oxygen Species, the group of chemicals that includes hydrogen peroxide] but infected ants die less was obtained in another way (as you 

参考弧 nsubj:pass result obtained

- native ` can see in the figure below). The`

- soft ` can see in the figure below). The`

- trained8401 ` can see in the figure below). The`

- trained8402 ` can see in the figure below). The`

- full8401 ` can, the oxygen, the oxygen,`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠can|␠can|includes 100%|ants 69%|续 100%|29%/36%/31%
2|␠see|␠see|includes 100%|Reactive 49%|续 100%|26%/26%/31%
3|␠in|␠in|includes 100%|Reactive 99%|续 100%|27%/26%/29%
4|␠the|␠the|includes 100%|that 72%|续 100%|28%/27%/29%
5|␠figure|␠figure|includes 100%|that 30%|续 100%|26%/31%/29%
6|␠below|␠below|includes 100%|Reactive 85%|续 100%|27%/29%/30%
7|).|).|includes 100%|Reactive 99%|续 100%|29%/25%/29%
8|␠The|␠The|includes 100%|Reactive 99%|续 100%|28%/25%/31%

## 46 GUM_podcast_movie-87 

输入 Um, but, uh, because every project is kind of throwing it at the wall, 

参考弧 obj it throwing

- native ` and it's not going to be a`

- soft ` and it's not going to be a`

- trained8401 ` and it's not going to be a`

- trained8402 ` and it's not going to be a`

- full8401 ` and it's just it's it's`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠and|␠and|because 52%|it 97%|续 100%|28%/28%/31%
2|␠it|␠it|it 99%|it 99%|续 100%|28%/26%/31%
3|'s|'s|because 71%|it 98%|续 100%|28%/26%/31%
4|␠not|␠not|because 49%|it 100%|续 100%|29%/28%/31%
5|␠going|␠going|it 93%|it 100%|续 100%|24%/30%/30%
6|␠to|␠to|it 70%|it 98%|续 100%|25%/26%/29%
7|␠be|␠be|it 98%|it 100%|续 100%|24%/28%/31%
8|␠a|␠a|it 92%|it 100%|续 100%|23%/29%/30%

## 47 GUM_bio_goode-3 

输入 He made his screen debut in 2002 with ABC's TV 

参考弧 obj debut made

- native ` series "The Office" and has since`

- soft ` series "The Office" and has since`

- trained8401 ` series "The Office," and has since`

- trained8402 ` series "The Young and the Restless`

- full8401 ` series, and in  and, and`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|␠series|␠series|made 100%|He 100%|续 100%|37%/29%/30%
2|␠"|␠"|made 100%|screen 96%|续 100%|27%/30%/30%
3|The|The|made 100%|screen 92%|续 100%|26%/31%/29%
4|␠Office|␠Office|made 100%|He 48%|续 100%|33%/31%/31%
5|"|,"|made 100%|He 89%|续 100%|25%/28%/29%
6|␠and|␠and|made 100%|screen 99%|续 100%|25%/27%/31%
7|␠has|␠has|made 100%|screen 100%|续 100%|29%/28%/31%
8|␠since|␠since|made 100%|screen 100%|续 100%|31%/27%/31%

## 49 train-s94 

输入 合作的形式，既有版權授權，也有中 

参考弧 obj 授權 有

- native `立的內容提供，讓用戶可以`

- soft `立的內容提供，讓用戶可以`

- trained8401 `立的內容提供，讓用戶可以`

- trained8402 `立的內容，讓用戶可以自由`

- full8401 `立內容合作，合作中立，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|立|立|既 50%|中 69%|续 100%|28%/30%/41%
2|的|的|也 47%|中 89%|续 100%|23%/26%/39%
3|內容|內容|也 45%|中 98%|续 100%|22%/28%/39%
4|提供|提供|也 50%|中 95%|续 100%|23%/30%/41%
5|，|，|也 50%|中 99%|续 100%|24%/29%/42%
6|讓|讓|也 50%|中 50%|续 100%|27%/31%/41%
7|用戶|用戶|既 34%|授權 82%|续 100%|25%/31%/39%
8|可以|可以|也 49%|授權 98%|续 100%|25%/32%/41%

## 50 train-s3121 

输入 在庫夫將塞爾達公主石化之後，哈依拉爾國王讓林克到森林 

参考弧 obj 森林 到

- native `裡尋找塞爾達公主。`

- soft `裡尋找塞爾達公主。`

- trained8401 `裡尋找塞爾達公主。`

- trained8402 `裡尋找塞爾達公主。`

- full8401 `裡尋找，王宮，王`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|裡|裡|到 100%|森林 99%|续 100%|21%/31%/39%
2|尋|尋|到 99%|森林 99%|续 100%|23%/30%/39%
3|找|找|石化 49%|森林 74%|续 100%|29%/33%/37%
4|塞|塞|到 97%|國王 83%|续 100%|25%/30%/39%
5|爾|爾|到 99%|國王 54%|续 100%|27%/30%/41%
6|達|達|到 99%|森林 55%|续 100%|29%/30%/41%
7|公主|公主|到 99%|國王 69%|续 100%|25%/32%/40%
8|。|。|到 50%|森林 98%|续 100%|23%/28%/40%

## 51 train-s2594 

输入 他善於社交，在他的第一個婚姻中，他喜歡在 

参考弧 nsubj 他 喜歡

- native `社交场合中扮演社交活动的主持人`

- soft `社交场合中扮演社交活动的主持人`

- trained8401 `社交场合中扮演社交角色，他`

- trained8402 `社交场合中扮演一個社交活动的`

- full8401 `社交的社交的人，他的人，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|社交|社交|喜歡 100%|喜歡 71%|续 100%|23%/27%/40%
2|场合|场合|喜歡 100%|他 87%|续 100%|21%/27%/41%
3|中|中|喜歡 58%|喜歡 94%|续 100%|24%/27%/41%
4|扮演|扮演|喜歡 93%|喜歡 96%|续 100%|25%/27%/42%
5|社交|社交|喜歡 97%|在 86%|续 100%|22%/27%/40%
6|活动|角色|喜歡 88%|喜歡 84%|续 100%|24%/28%/40%
7|的|，|喜歡 100%|喜歡 94%|续 100%|24%/27%/43%
8|主持人|他|喜歡 64%|喜歡 95%|续 100%|28%/26%/42%

## 52 train-s9 

输入 我們只希望，藉著這個歷史上真實人物的一生，利用一些稗官野史的片段資料，再 

参考弧 obj 資料 利用

- native `結合一些現代的知識，來探`

- soft `結合現代現代的知識，來探`

- trained8401 `結合一些現代的知識，來探`

- trained8402 `結合現代的科技，將這些的`

- full8401 `結合來來，來，來，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|結合|結合|再 97%|資料 56%|续 100%|22%/28%/39%
2|一些|一些|再 97%|資料 62%|续 100%|22%/26%/40%
3|現代|現代|再 97%|資料 75%|续 100%|22%/27%/40%
4|的|的|再 71%|片段 51%|续 100%|21%/26%/40%
5|知識|知識|再 94%|片段 69%|续 100%|22%/27%/39%
6|，|，|再 99%|片段 55%|续 100%|21%/28%/40%
7|來|來|再 100%|資料 51%|续 100%|22%/26%/40%
8|探|探|再 100%|片段 60%|续 100%|22%/26%/38%

## 53 train-s78 

输入 上伯茲貝格是瑞士的城鎮，位於該國北部，由阿爾高州負責管轄，面積5.45平方公里，海拔高度540米， 

参考弧 nsubj 州 管轄

- native `人口在2011年為`

- soft `人口在2011年為`

- trained8401 `人口在2019年為`

- trained8402 `人口在2019年為`

- full8401 `人口約1，管�管管`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|人口|人口|位 40%|管轄 99%|续 100%|35%/33%/39%
2|在|在|負責 92%|城鎮 96%|续 100%|25%/30%/40%
3|2|2|負責 100%|管轄 98%|续 100%|24%/27%/40%
4|0|0|負責 81%|州 86%|续 100%|27%/31%/41%
5|1|1|負責 100%|管轄 51%|续 100%|27%/33%/41%
6|1|9|是 98%|上 100%|续 100%|39%/48%/34%
7|年|年|負責 100%|城鎮 55%|续 100%|25%/30%/40%
8|為|為|負責 100%|管轄 68%|续 100%|24%/30%/40%

## 54 train-s1754 

输入 她在16歲時便懷孕，並與她自高中開始交往的 

参考弧 nsubj 她 開始

- native `男友結婚，並生下一名`

- soft `男友結婚，並生下女兒`

- trained8401 `男友約婚，但因男友的`

- trained8402 `男友，婚，但因懷孕`

- full8401 `男友男友，並在時懷了`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|男友|男友|懷孕 97%|高中 57%|续 100%|25%/32%/39%
2|結|約|懷孕 97%|高中 61%|续 100%|24%/33%/39%
3|婚|婚|懷孕 95%|高中 69%|续 100%|27%/33%/37%
4|，|，|懷孕 65%|她 55%|续 100%|24%/31%/40%
5|並|但|懷孕 93%|高中 57%|续 100%|29%/36%/40%
6|生|因|懷孕 50%|懷孕 63%|续 100%|31%/36%/38%
7|下|男友|交往 70%|高中 91%|续 100%|29%/30%/37%
8|一名|的|懷孕 52%|高中 82%|续 100%|29%/34%/38%

## 55 train-s3856 

输入 在阿爾卑斯山和比利牛斯山賽段，他回應所有的挑戰，儘管這意味著 

参考弧 nsubj 這 意味

- native `他必須在賽道上跑得`

- soft `他必須在激烈的競爭中保持優`

- trained8401 `他必須在激烈的的賽事中`

- trained8402 `他必須在時間的過程中，面對`

- full8401 `他必須在一個對的挑戰`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|他|他|著 84%|他 69%|续 100%|30%/28%/39%
2|必須|必須|回應 79%|挑戰 99%|续 100%|34%/33%/39%
3|在|在|回應 50%|挑戰 99%|续 100%|27%/27%/38%
4|賽|激烈的|回應 100%|他 100%|续 100%|28%/29%/38%
5|道|的|回應 96%|他 79%|续 100%|32%/26%/38%
6|上|賽|回應 94%|挑戰 93%|续 100%|28%/27%/37%
7|跑|事|著 55%|挑戰 58%|续 100%|33%/34%/38%
8|得|中|回應 81%|挑戰 99%|续 100%|27%/29%/40%

## 56 train-s1890 

输入 1634年，在此地點修建了最初的原始防禦工事，1701年 

参考弧 obj 工事 修建

- native `，它被改造成一座城堡，`

- soft `，它被改造成一座城堡，`

- trained8401 `，它成為了世界上第一座鐵`

- trained8402 `，它的城堡被拆除，1`

- full8401 `，軍工的工，防防`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|修建 100%|防禦 100%|续 100%|21%/30%/40%
2|它|它|修建 99%|防禦 99%|续 100%|22%/27%/40%
3|被|成為|修建 99%|防禦 100%|续 100%|23%/30%/40%
4|改|了|修建 98%|防禦 100%|续 100%|22%/25%/39%
5|造成|世界上|修建 95%|防禦 100%|续 100%|21%/25%/40%
6|一座|第一|修建 74%|防禦 100%|续 100%|22%/27%/39%
7|城堡|座|修建 89%|防禦 100%|续 100%|26%/30%/40%
8|，|鐵|修建 69%|防禦 100%|续 100%|22%/26%/39%

## 57 train-s3152 

输入 新加坡的虎豹別墅，位於新加坡西南部的巴西班讓路，於1937 

参考弧 obj 路 位

- native `年建成，是新加坡第一所虎`

- soft `年建成，是新加坡第一座虎`

- trained8401 `年建成，是新加坡第一個虎`

- trained8402 `年建成，是新加坡第一個虎`

- full8401 `年建成，東東，路，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|年|年|位 50%|路 100%|续 100%|21%/34%/40%
2|建成|建成|位 50%|路 85%|续 100%|20%/36%/39%
3|，|，|位 50%|路 95%|续 100%|20%/26%/39%
4|是|是|位 49%|路 100%|续 100%|24%/34%/40%
5|新加坡|新加坡|位 49%|路 99%|续 100%|21%/27%/39%
6|第一|第一|位 49%|路 99%|续 100%|24%/36%/40%
7|所|個|位 46%|路 100%|续 100%|24%/32%/41%
8|虎|虎|位 50%|路 90%|续 100%|22%/33%/39%

## 58 train-s2874 

输入 臺南市立臺南文化中心位於臺南市東區中華東路三段上， 

参考弧 obj 段 位

- native `是臺南市市政府的主體建築物`

- soft `是臺南市市政府的主辦機構，`

- trained8401 `是臺南市市政府的中心文化中心，`

- trained8402 `是臺南市縣政府的中心之一，`

- full8401 `是南中南中東，東`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|是|是|位 30%|路 96%|续 100%|25%/29%/39%
2|臺南市|臺南市|， 62%|路 84%|续 100%|22%/27%/38%
3|市政府|市政府|位 49%|路 89%|续 100%|25%/26%/39%
4|的|的|位 36%|路 49%|续 100%|24%/31%/37%
5|主|中心|位 34%|路 95%|续 100%|24%/27%/37%
6|體|文化|位 32%|路 93%|续 100%|23%/25%/37%
7|建築|中心|位 36%|路 93%|续 100%|24%/27%/36%
8|物|，|上 26%|路 88%|续 100%|23%/24%/38%

## 59 train-s3540 

输入 2003年10月28日，上海市第二中級人民法院以「為境外非法提供國家秘密罪 

参考弧 obj 秘密 提供

- native `」，對犯罪嫌疑人張某作出`

- soft `」，對犯罪嫌疑人張某作出`

- trained8401 `」，對犯罪嫌疑人張某（`

- trained8402 `」，對犯罪嫌疑人張某（`

- full8401 `」為，」，對國家秘密`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|」|」|提供 98%|人民 33%|续 100%|23%/34%/38%
2|，|，|提供 96%|人民 50%|续 100%|25%/35%/40%
3|對|對|提供 99%|人民 45%|续 100%|25%/35%/39%
4|犯罪嫌疑|犯罪嫌疑|提供 100%|中級 80%|续 100%|22%/28%/39%
5|人|人|提供 99%|中級 66%|续 100%|21%/28%/40%
6|張|張|提供 99%|秘密 87%|续 100%|22%/31%/41%
7|某|某|提供 99%|秘密 98%|续 100%|24%/32%/40%
8|作出|（|提供 97%|人民 43%|续 100%|23%/31%/39%

## 60 train-s2527 

输入 其次是牧養的恩賜，牧養是以教導的恩賜為基礎，鼓勵聖徒過著委身於基督的生活 

参考弧 obj 生活 過

- native `，並以基督的恩賜`

- soft `，並以基督的恩賜`

- trained8401 `，並以基督的恩賜`

- trained8402 `，並以基督的恩賜`

- full8401 `，教的的，為的，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|為 57%|基督 92%|续 100%|22%/27%/39%
2|並|並|過 62%|基督 100%|续 100%|23%/29%/39%
3|以|以|過 52%|基督 99%|续 100%|24%/28%/38%
4|基督|基督|過 66%|基督 97%|续 100%|24%/25%/38%
5|的|的|過 48%|基督 99%|续 100%|25%/28%/38%
6|恩|恩|過 65%|基督 99%|续 100%|27%/30%/37%
7|�|�|鼓勵 57%|基督 98%|续 100%|24%/38%/40%
8|�|�|鼓勵 52%|鼓勵 69%|续 100%|32%/29%/38%

## 61 train-s3963 

输入 1991年和1992年劉德華以大熱姿態繼續包攬十大勁歌金曲最受歡迎 

参考弧 nsubj 劉 繼續

- native `，1993年劉德`

- soft `，1993年劉德`

- trained8401 `，1993年劉德`

- trained8402 `，1993年劉德`

- full8401 `，為歌，歌，包�`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|繼續 56%|金曲 97%|续 100%|29%/27%/41%
2|1|1|包攬 87%|金曲 68%|续 100%|29%/31%/40%
3|9|9|包攬 100%|金曲 100%|续 100%|25%/32%/40%
4|9|9|包攬 88%|金曲 100%|续 100%|23%/31%/41%
5|3|3|繼續 82%|金曲 100%|续 100%|27%/36%/32%
6|年|年|包攬 98%|金曲 100%|续 100%|26%/36%/40%
7|劉|劉|包攬 98%|金曲 91%|续 100%|27%/34%/40%
8|德|德|包攬 98%|金曲 99%|续 100%|25%/35%/40%

## 62 train-s2768 

输入 平均每戶有2.87人，而平均每個 

参考弧 obj 人 有

- native `家庭有2.87人，`

- soft `家庭有2.87人，`

- trained8401 `家庭有2.87人，`

- trained8402 `家庭有2.87人，`

- full8401 `家庭有12，222`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|家庭|家庭|有 100%|人 100%|续 100%|25%/33%/39%
2|有|有|有 100%|人 100%|续 100%|27%/35%/40%
3|2|2|有 100%|每戶 49%|续 100%|26%/29%/40%
4|.|.|有 100%|人 66%|续 100%|25%/34%/41%
5|8|8|有 99%|每個 93%|续 100%|25%/31%/37%
6|7|7|有 100%|每個 64%|续 100%|23%/32%/41%
7|人|人|有 100%|每個 48%|续 100%|25%/32%/41%
8|，|，|有 100%|每個 81%|续 100%|27%/34%/40%

## 63 train-s16 

输入 當時他對巴黎這個法國首都興奮不已，並決定將各種印象和想像化成音樂作為表達；他在巴黎譜寫此樂曲，在一次前往維也納行程的途中進行 

参考弧 nsubj 他 進行

- native `了創作，並在維也納`

- soft `了創作，並在維也納`

- trained8401 `了創作。這首曲子的`

- trained8402 `了創作，並在188`

- full8401 `了，後，將，決定決定`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|了|了|決定 100%|進行 96%|续 100%|22%/25%/38%
2|創作|創作|決定 100%|進行 94%|续 100%|22%/24%/38%
3|，|。|決定 100%|進行 97%|续 100%|21%/26%/38%
4|並|這|決定 97%|進行 100%|续 100%|23%/26%/39%
5|在|首|決定 58%|音樂 56%|续 100%|25%/32%/39%
6|維|曲|化成 85%|進行 99%|续 100%|25%/26%/39%
7|也|子|化成 95%|音樂 87%|续 100%|29%/34%/42%
8|納|的|化成 88%|進行 78%|续 100%|26%/30%/39%

## 64 train-s2820 

输入 1970年11月他到達智利聲援薩爾瓦多·阿連德政府， 

参考弧 obj 政府 聲援

- native `並在智利政府的支持下，`

- soft `並在智利政府的支持下，`

- trained8401 `並在1971年1`

- trained8402 `並在1971年1`

- full8401 `並對其國，為對，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|並|並|聲援 100%|· 64%|续 100%|23%/28%/40%
2|在|在|聲援 100%|· 50%|续 100%|24%/28%/39%
3|智|1|聲援 100%|· 68%|续 100%|21%/24%/40%
4|利|9|聲援 77%|政府 51%|续 100%|23%/31%/41%
5|政府|7|聲援 100%|政府 90%|续 100%|22%/29%/41%
6|的支持|1|政府 69%|智利 67%|续 100%|41%/38%/31%
7|下|年|聲援 100%|政府 91%|续 100%|23%/34%/40%
8|，|1|聲援 100%|政府 59%|续 100%|21%/30%/39%

## 65 train-s791 

输入 控制理論是工程學與數學的跨領域分支，主要處理 

参考弧 nsubj 理論 處理

- native `系統的輸出與輸入之間`

- soft `系統的輸出與輸入之間`

- trained8401 `系統的輸出與輸入之間`

- trained8402 `系統的輸、控制、調節`

- full8401 `系統的系統的問題，系統的`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|系統|系統|是 99%|學 49%|续 100%|27%/25%/39%
2|的|的|是 79%|學 84%|续 100%|24%/29%/40%
3|輸|輸|是 53%|學 72%|续 100%|27%/28%/40%
4|出|出|分支 95%|學 83%|续 100%|33%/31%/40%
5|與|與|處理 100%|學 46%|续 100%|25%/29%/40%
6|輸|輸|處理 67%|學 83%|续 100%|26%/29%/39%
7|入|入|分支 79%|學 70%|续 100%|33%/35%/38%
8|之間|之間|處理 99%|學 73%|续 100%|24%/28%/41%

## 66 train-s412 

输入 現時一般人都會將特菲爾和莫札特的角色聯繫起來，縱使他已經 

参考弧 nsubj 人 聯繫

- native `逝世，但特菲爾的音樂`

- soft `逝世，但特菲爾的音樂`

- trained8401 `逝世，但特菲爾的音樂`

- trained8402 `逝世，但特菲爾的音樂`

- full8401 `逝世約，並在了，是`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|逝世|逝世|聯繫 100%|特菲爾 45%|续 100%|30%/31%/39%
2|，|，|聯繫 97%|他 97%|续 100%|24%/31%/39%
3|但|但|將 97%|特菲爾 64%|续 100%|26%/27%/39%
4|特|特|將 96%|特菲爾 80%|续 100%|25%/30%/39%
5|菲|菲|將 42%|他 87%|续 100%|22%/31%/41%
6|爾|爾|聯繫 87%|起來 99%|续 100%|24%/35%/40%
7|的|的|將 97%|起來 99%|续 100%|25%/31%/39%
8|音樂|音樂|聯繫 69%|聯繫 94%|续 100%|26%/26%/38%

## 67 train-s884 

输入 1994年，新城電台進行第一次改革， 

参考弧 obj 改革 進行

- native `將電台的運作模式由`

- soft `將電台的運作模式由`

- trained8401 `將電台的運作模式由`

- trained8402 `將電台的運作模式由`

- full8401 `將內容的，，，，，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|將|將|進行 100%|改革 98%|续 100%|26%/31%/39%
2|電|電|進行 100%|改革 85%|续 100%|25%/31%/38%
3|台|台|進行 100%|改革 97%|续 100%|29%/37%/38%
4|的|的|進行 100%|改革 94%|续 100%|27%/33%/38%
5|運|運|進行 100%|改革 64%|续 100%|25%/30%/37%
6|作|作|進行 100%|電台 94%|续 100%|27%/35%/38%
7|模式|模式|進行 100%|改革 98%|续 100%|25%/29%/39%
8|由|由|進行 100%|改革 100%|续 100%|23%/30%/39%

## 68 train-s2641 

输入 維多莉亞·卡洛琳·貝克漢（娘家姓亞當，Victoria Caroline Beckham，）是英國的女歌手和時尚 

参考弧 obj 亞當 姓

- native `模特兒，也是英國最著名的女`

- soft `模特兒，也是英國皇室的`

- trained8401 `模特，也是英國最著名的女歌手`

- trained8402 `模特，也是英國最著名的女歌手`

- full8401 `模特，，她於111`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|模特|模特|是 100%|歌手 100%|续 100%|24%/35%/39%
2|兒|，|是 100%|歌手 100%|续 100%|21%/34%/40%
3|，|也是|是 100%|歌手 100%|续 100%|26%/33%/39%
4|也是|英國|是 100%|卡洛琳 52%|续 100%|23%/27%/39%
5|英國|最|是 100%|歌手 100%|续 100%|27%/32%/39%
6|最|著名的|是 100%|歌手 99%|续 100%|26%/29%/39%
7|著名的|女|是 100%|維多莉亞 45%|续 100%|27%/29%/38%
8|女|歌手|是 100%|歌手 78%|续 100%|28%/30%/39%

## 69 train-s2095 

输入 盧加是馬耳他的城鎮，位於馬爾他島東南部，毗鄰馬耳他國際機場，面積6.7平方公里，該地區自史前 

参考弧 obj 機場 毗鄰

- native `時代以來就是馬耳他的領土`

- soft `時代以來就是馬耳他的首都，`

- trained8401 `時代以來就一直是馬耳他島`

- trained8402 `時代以來一直是馬耳他島的`

- full8401 `時代的馬海，馬馬，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|時代|時代|位 49%|部 46%|续 100%|21%/33%/39%
2|以來|以來|位 44%|平方公里 98%|续 100%|20%/34%/39%
3|就是|就|面積 32%|平方公里 98%|续 100%|23%/32%/40%
4|馬|一直是|自 85%|平方公里 75%|续 100%|26%/28%/39%
5|耳|馬|位 50%|部 32%|续 100%|24%/25%/39%
6|他的|耳|毗鄰 97%|平方公里 87%|续 100%|25%/30%/40%
7|領|他|面積 83%|城鎮 66%|续 100%|26%/27%/39%
8|土|島|位 45%|平方公里 67%|续 100%|25%/27%/39%

## 70 train-s212 

输入 大部份學者都認為牠們是所有現今齧齒目的基底 

参考弧 nsubj 學者 認為

- native `，但有研究指出，牠們`

- soft `，但有研究指出，牠們`

- trained8401 `，但有研究指出，牠們`

- trained8402 `，但有研究指出，這些基`

- full8401 `，於於於的的基於`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|基底 94%|牠們 98%|续 100%|25%/31%/39%
2|但|但|是 68%|基底 50%|续 100%|29%/29%/40%
3|有|有|基底 78%|牠們 47%|续 100%|25%/31%/39%
4|研究|研究|基底 94%|基底 97%|续 100%|23%/26%/38%
5|指出|指出|基底 94%|基底 94%|续 100%|22%/30%/38%
6|，|，|基底 92%|牠們 97%|续 100%|25%/30%/39%
7|牠|牠|基底 61%|基底 50%|续 100%|29%/31%/39%
8|們|們|基底 88%|牠們 51%|续 100%|31%/32%/40%

## 71 train-s3192 

输入 雙方簽訂慶曆和議，宋朝承認西夏的割據地位，給予若干 

参考弧 obj 地位 承認

- native `土地和財政補助，並`

- soft `土地地，並授予西夏的`

- trained8401 `土地，並授予西夏的領`

- trained8402 `土地地，並授予西夏王`

- full8401 `土地，並給西的，，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|土地|土地|給予 50%|地位 98%|续 100%|26%/32%/40%
2|和|，|給予 91%|地位 99%|续 100%|26%/37%/41%
3|財|並|承認 92%|地位 100%|续 100%|23%/32%/41%
4|政|授予|承認 60%|地位 100%|续 100%|23%/31%/40%
5|補|西|承認 69%|宋朝 71%|续 100%|25%/30%/40%
6|助|夏|承認 70%|地位 100%|续 100%|26%/30%/42%
7|，|的|承認 86%|宋朝 61%|续 100%|25%/27%/39%
8|並|領|承認 88%|宋朝 87%|续 100%|24%/29%/39%

## 72 train-s2481 

输入 當緩存隊列空間不足時，上游進程會被終止，直到 

参考弧 nsubj:pass 進程 終止

- native `緩存隊列空間恢復到`

- soft `緩存隊列空間恢復到`

- trained8401 `緩存隊列空間恢復到`

- trained8402 `緩存隊列空間恢復到`

- full8401 `緩存隊列的數，緩`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|緩|緩|終止 73%|進程 88%|续 100%|25%/30%/39%
2|存|存|緩存 85%|空間 89%|续 100%|34%/36%/39%
3|隊|隊|緩存 78%|進程 90%|续 100%|24%/30%/39%
4|列|列|終止 83%|進程 89%|续 100%|30%/33%/39%
5|空間|空間|緩存 92%|進程 81%|续 100%|24%/29%/40%
6|恢|恢|緩存 60%|進程 81%|续 100%|23%/30%/40%
7|復|復|終止 99%|進程 83%|续 100%|26%/31%/39%
8|到|到|進程 88%|進程 83%|续 100%|23%/30%/40%

## 73 train-s147 

输入 試驗結果顯示，東風3型機車有一定的可靠性，運行情況良好，但 

参考弧 obj 性 有

- native `存在一些問題，如機車的`

- soft `存在一些問題，如機車的`

- trained8401 `存在一些問題，主要表現在：`

- trained8402 `存在一些問題，主要表現在：`

- full8401 `存在較低，有較低，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|存在|存在|顯示 59%|可靠 48%|续 100%|27%/34%/38%
2|一些|一些|但 87%|試驗 54%|续 100%|25%/28%/39%
3|問題|問題|但 92%|結果 53%|续 100%|23%/29%/39%
4|，|，|有 26%|可靠 48%|续 100%|25%/29%/41%
5|如|主要|但 52%|可靠 50%|续 100%|27%/32%/40%
6|機|表|顯示 91%|可靠 47%|续 100%|32%/33%/38%
7|車|現在|顯示 80%|可靠 46%|续 100%|24%/29%/40%
8|的|：|但 93%|結果 51%|续 100%|23%/26%/38%

## 74 train-s2992 

输入 對於這種差異的研究，人們發現具有相同活性 

参考弧 obj 活性 具有

- native `的化合物之間存在不同的結構和功能`

- soft `的化合物之間存在很大的差異。`

- trained8401 `的化合物之間存在相互作用，這些`

- trained8402 `的化合物之間的結合方式，可以`

- full8401 `的物，不同不同，活性。`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|的|的|發現 100%|的 39%|续 100%|27%/34%/40%
2|化合物|化合物|發現 100%|的 47%|续 100%|24%/25%/37%
3|之間|之間|發現 100%|活性 29%|续 100%|24%/32%/40%
4|存在|存在|發現 100%|的 42%|续 100%|28%/31%/41%
5|不同的|相互|發現 100%|的 47%|续 100%|24%/28%/39%
6|結構|作用|發現 99%|的 50%|续 100%|27%/30%/40%
7|和|，|發現 100%|的 50%|续 100%|25%/29%/40%
8|功能|這些|發現 100%|人們 66%|续 100%|25%/26%/41%

## 75 train-s703 

输入 戈登·拉姆齊將他的父親形容為「酒鬼」，並在他的自傳《忍氣吞聲》里提到， 

参考弧 nsubj 戈登 提到

- native `他父親在1940年`

- soft `他父親在1940年代`

- trained8401 `他父親在1940年代`

- trained8402 `他父親在1940年`

- full8401 `他父親的時，他，酒`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|他|他|提到 99%|酒鬼 99%|续 100%|26%/30%/39%
2|父親|父親|提到 99%|酒鬼 85%|续 100%|26%/33%/39%
3|在|在|提到 96%|」 73%|续 100%|27%/34%/39%
4|1|1|提到 100%|酒鬼 99%|续 100%|26%/30%/39%
5|9|9|提到 100%|酒鬼 49%|续 100%|24%/33%/40%
6|4|4|提到 100%|」 66%|续 100%|25%/32%/40%
7|0|0|提到 100%|戈登 56%|续 100%|24%/33%/37%
8|年|年代|提到 100%|拉姆齊 43%|续 100%|27%/35%/40%

## 76 train-s3414 

输入 從王莽時期開始，中國朝廷開始委派漢族官僚到交趾管理行政 

参考弧 obj 行政 管理

- native `，交趾的官員在交`

- soft `，交趾的官員在交`

- trained8401 `，交趾是今天的越南。交`

- trained8402 `，交趾是今天的越南。交`

- full8401 `，，交的開始，交，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|管理 100%|朝廷 72%|续 100%|22%/29%/41%
2|交|交|管理 91%|行政 95%|续 100%|24%/30%/42%
3|趾|趾|管理 100%|行政 97%|续 100%|24%/32%/41%
4|的|是|管理 100%|行政 99%|续 100%|28%/31%/41%
5|官|今天的|管理 100%|行政 84%|续 100%|25%/28%/42%
6|員|越南|管理 100%|行政 95%|续 100%|26%/30%/42%
7|在|。|管理 100%|行政 98%|续 100%|26%/32%/41%
8|交|交|管理 99%|行政 75%|续 100%|24%/28%/42%

## 77 train-s3309 

输入 劉文哲認為所有棋類都來自《易經》的陰陽八卦、西周的 

参考弧 obj 卦 來

- native `《周易》、漢代的`

- soft `《周易》、漢代的`

- trained8401 `《周易》、漢代的`

- trained8402 `《周禮、漢代的《`

- full8401 `《典、《易經，經`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|《|《|《 42%|易經 89%|续 100%|23%/31%/39%
2|周|周|認為 33%|陰陽 100%|续 100%|23%/30%/38%
3|易|易|認為 25%|陰陽 100%|续 100%|26%/30%/38%
4|》|》|認為 43%|陰陽 61%|续 100%|22%/30%/39%
5|、|、|來 33%|易經 91%|续 100%|22%/30%/40%
6|漢|漢|認為 71%|易經 92%|续 100%|23%/27%/40%
7|代|代|認為 96%|陰陽 57%|续 100%|26%/32%/41%
8|的|的|認為 68%|易經 96%|续 100%|22%/31%/39%

## 78 train-s2181 

输入 目前福部村已在2004年時的平成大合併中被編入鳥取市 

参考弧 obj 市 編入

- native `，但由於福部村的地形`

- soft `，但由於福部村的地形`

- trained8401 `，但由於福部村的地形`

- trained8402 `，但由於其地偏遠，`

- full8401 `，並立。，並後，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|編入 100%|市 85%|续 100%|22%/33%/41%
2|但|但|編入 99%|市 100%|续 100%|26%/31%/40%
3|由於|由於|編入 100%|市 100%|续 100%|28%/32%/39%
4|福|福|編入 100%|市 100%|续 100%|25%/32%/39%
5|部|部|已 42%|村 96%|续 100%|26%/33%/40%
6|村|村|編入 91%|市 100%|续 100%|28%/34%/39%
7|的|的|編入 71%|市 100%|续 100%|29%/32%/39%
8|地形|地形|編入 96%|市 100%|续 100%|27%/31%/39%

## 79 train-s3002 

输入 1902年，史特勞斯在柏林觀看了王爾德《莎樂美》的戲劇版本 

参考弧 nsubj 史特勞斯 觀看

- native `，並在柏林的《新世界`

- soft `，並在柏林的《新世界`

- trained8401 `，並在柏林大學的演劇`

- trained8402 `，並在柏林的《新世界`

- full8401 `，劇的，，，看了，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|觀看 99%|戲劇 70%|续 100%|22%/27%/40%
2|並|並|觀看 95%|版本 100%|续 100%|26%/32%/41%
3|在|在|觀看 97%|版本 100%|续 100%|26%/30%/39%
4|柏林|柏林|觀看 93%|戲劇 78%|续 100%|23%/26%/39%
5|的|大學|觀看 95%|戲劇 92%|续 100%|24%/25%/39%
6|《|的|觀看 81%|莎樂美 53%|续 100%|22%/25%/39%
7|新|演|觀看 81%|戲劇 97%|续 100%|21%/25%/38%
8|世界|劇|觀看 98%|戲劇 64%|续 100%|27%/33%/38%

## 80 train-s3655 

输入 中東地區長期的教派鬥爭成為21世紀早期 

参考弧 nsubj 鬥爭 成

- native `世界政治的主旋律，這與`

- soft `世界政治動�之一，但這`

- trained8401 `世界政治動�。在20`

- trained8402 `世界政治動盪的主旋律`

- full8401 `世界爭的主爭的，爭`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|世界|世界|成 50%|鬥爭 100%|续 100%|23%/25%/40%
2|政治|政治|成 50%|鬥爭 100%|续 100%|29%/26%/40%
3|的|動|成 50%|鬥爭 100%|续 100%|28%/28%/40%
4|主|�|成 38%|鬥爭 99%|续 100%|33%/31%/39%
5|旋律|。|成 50%|鬥爭 100%|续 100%|26%/26%/42%
6|，|在|成 50%|鬥爭 99%|续 100%|23%/24%/42%
7|這|2|成 50%|鬥爭 99%|续 100%|21%/23%/40%
8|與|0|成 50%|鬥爭 94%|续 100%|22%/29%/40%

## 81 train-s2502 

输入 回到家鄉瓦卡加省後，他已經成為一名受過良好教育、 

参考弧 obj 教育 受

- native `有豐富經驗的職業家。`

- soft `有豐富經驗的職業家。`

- trained8401 `有豐富經驗的職業家。`

- trained8402 `有豐富經驗的職業家。`

- full8401 `有經驗的職的的職，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|有|有|受 34%|教育 87%|续 100%|28%/29%/39%
2|豐富|豐富|受 72%|家鄉 89%|续 100%|24%/29%/38%
3|經驗|經驗|受 82%|家鄉 100%|续 100%|23%/26%/39%
4|的|的|受 57%|家鄉 100%|续 100%|25%/30%/39%
5|職|職|受 56%|家鄉 100%|续 100%|25%/28%/39%
6|業|業|受 73%|家鄉 63%|续 100%|28%/33%/39%
7|家|家|受 82%|家鄉 100%|续 100%|24%/27%/39%
8|。|。|受 76%|家鄉 100%|续 100%|22%/33%/41%

## 82 train-s3332 

输入 江海是大富翁「老闆」的親信，在老闆死後，他無意發現老闆藏起來的一段隱語，而此 

参考弧 obj 隱語 發現

- native `隱語是什麼？（） A`

- soft `隱語是什麼？（） A`

- trained8401 `隱語是什麼？（））`

- trained8402 `隱語是什麼？（ ）`

- full8401 `隱語的意，隱，隱`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|隱|隱|發現 55%|隱語 94%|续 100%|24%/30%/40%
2|語|語|發現 78%|隱語 99%|续 100%|28%/35%/41%
3|是|是|發現 59%|老闆 76%|续 100%|28%/36%/41%
4|什麼|什麼|無意 98%|親信 70%|续 100%|23%/28%/41%
5|？|？|無意 67%|隱語 85%|续 100%|24%/30%/41%
6|（|（|發現 54%|隱語 100%|续 100%|26%/30%/42%
7|）|）|發現 88%|隱語 98%|续 100%|25%/27%/39%
8|␠A|）|無意 59%|隱語 100%|续 100%|27%/29%/40%

## 83 train-s2931 

输入 法案也涵蓋了對海洋科學研究、海洋動物保育 

参考弧 nsubj 法案 涵蓋

- native `、海洋環境保護、海洋資源開發`

- soft `、海洋環境保護、海洋資源開發`

- trained8401 `、海洋環境保護、海洋資源開發`

- trained8402 `、海洋生態保護、海洋資源保護`

- full8401 `、養、養、養、養`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|、|、|涵蓋 100%|保育 100%|续 100%|21%/31%/40%
2|海洋|海洋|涵蓋 100%|保育 50%|续 100%|21%/27%/39%
3|環境|環境|涵蓋 100%|科學 83%|续 100%|23%/29%/39%
4|保護|保護|涵蓋 100%|科學 55%|续 100%|23%/27%/39%
5|、|、|涵蓋 100%|保育 100%|续 100%|21%/29%/40%
6|海洋|海洋|涵蓋 100%|保育 53%|续 100%|21%/27%/39%
7|資源|資源|涵蓋 100%|科學 83%|续 100%|23%/28%/39%
8|開發|開發|涵蓋 100%|科學 85%|续 100%|25%/31%/40%

## 84 train-s2679 

输入 當他退休後，更將一手建立的企業王國， 

参考弧 nsubj 他 退休

- native `轉型為一個以科技為核心`

- soft `轉型為一個以科技為核心`

- trained8401 `轉型為一個以科技為核心`

- trained8402 `轉為私人公司，並將其`

- full8401 `轉為的國，，，王`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|轉|轉|建立 100%|王國 100%|续 100%|29%/35%/39%
2|型|型|建立 100%|王國 99%|续 100%|30%/39%/39%
3|為|為|建立 100%|王國 100%|续 100%|26%/32%/39%
4|一個|一個|建立 100%|王國 91%|续 100%|24%/29%/39%
5|以|以|建立 100%|王國 54%|续 100%|26%/29%/39%
6|科技|科技|建立 100%|王國 76%|续 100%|23%/26%/38%
7|為|為|建立 100%|王國 100%|续 100%|23%/32%/38%
8|核心|核心|建立 100%|王國 97%|续 100%|26%/29%/36%

## 85 train-s3527 

输入 雕刻版郵票的特點是墨色深厚，線條突現，立體感強，具有 

参考弧 nsubj 線條 突現

- native `很高的收藏價值。在收藏中，`

- soft `很高的收藏價值。在收藏中，`

- trained8401 `很高的收藏價值。在收藏中，`

- trained8402 `很高的收藏價值。在收藏中，`

- full8401 `很高的收藏價值價值。收藏收藏價值`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|很高的|很高的|具有 100%|特點 84%|续 100%|24%/23%/39%
2|收藏|收藏|具有 100%|郵票 98%|续 100%|24%/26%/38%
3|價值|價值|具有 100%|郵票 65%|续 100%|25%/29%/38%
4|。|。|具有 100%|郵票 100%|续 100%|24%/28%/39%
5|在|在|具有 100%|郵票 100%|续 100%|23%/29%/40%
6|收藏|收藏|具有 100%|郵票 99%|续 100%|23%/29%/38%
7|中|中|具有 100%|郵票 99%|续 100%|23%/31%/39%
8|，|，|具有 99%|郵票 66%|续 100%|25%/32%/40%

## 86 train-s1522 

输入 不過驗票閘門尚未支援e通卡卡片負額，若餘額不足 

参考弧 obj 負額 支援

- native `，請先充值至卡內，`

- soft `，請先充值至卡內，`

- trained8401 `，請先充值至卡內，`

- trained8402 `，請先進行負額，再`

- full8401 `，可將不足不足不足不足不足`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|，|，|不足 71%|不足 44%|续 100%|27%/32%/38%
2|請|請|不足 53%|餘額 71%|续 100%|29%/30%/37%
3|先|先|不足 58%|餘額 97%|续 100%|27%/24%/36%
4|充值|充值|不足 59%|餘額 96%|续 100%|28%/25%/36%
5|至|至|不足 78%|餘額 44%|续 100%|27%/30%/37%
6|卡|卡|不足 87%|通 49%|续 100%|27%/31%/36%
7|內|內|不足 75%|不足 42%|续 100%|26%/33%/39%
8|，|，|不足 38%|餘額 73%|续 100%|26%/29%/37%

## 87 train-s2044 

输入 蘭弗朗克在擔任坎特伯里大主教前，曾 

参考弧 obj 主教 擔任

- native `是坎特伯里的主教`

- soft `是坎特伯里的主教`

- trained8401 `是坎特伯里的主教`

- trained8402 `是坎特伯里的主教`

- full8401 `是教曼塞伯里主教`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|是|是|擔任 100%|主教 96%|续 100%|26%/29%/39%
2|坎|坎|擔任 100%|坎特伯里 97%|续 100%|23%/26%/39%
3|特|特|擔任 100%|蘭弗朗克 98%|续 100%|25%/31%/40%
4|伯|伯|擔任 100%|坎特伯里 96%|续 100%|25%/34%/39%
5|里|里|擔任 100%|坎特伯里 64%|续 100%|26%/34%/36%
6|的|的|擔任 99%|坎特伯里 44%|续 100%|28%/29%/39%
7|主|主|擔任 100%|坎特伯里 58%|续 100%|27%/29%/39%
8|教|教|在 91%|蘭弗朗克 100%|续 100%|28%/27%/39%

## 88 train-s3557 

输入 99.9%學生在學年中參加了五個不同類型的活動或比賽，其中 

参考弧 nsubj 學生 參加

- native `只有10%的學生參加了`

- soft `只有10%的學生參加了`

- trained8401 `只有10%的學生參加了`

- trained8402 `只有10%的學生參加了`

- full8401 `只有1的有的的的的`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|只有|只有|參加 100%|活動 96%|续 100%|29%/26%/40%
2|1|1|參加 100%|活動 78%|续 100%|23%/26%/40%
3|0|0|參加 100%|活動 82%|续 100%|30%/28%/38%
4|%|%|參加 100%|活動 64%|续 100%|31%/29%/38%
5|的|的|參加 99%|活動 99%|续 100%|30%/27%/38%
6|學生|學生|參加 100%|活動 98%|续 100%|27%/27%/38%
7|參加|參加|參加 100%|活動 94%|续 100%|30%/27%/38%
8|了|了|參加 100%|活動 88%|续 100%|27%/26%/36%

## 89 train-s3245 

输入 見義勇為是指在職務範圍之外，制止對他人的人身、財產的不法侵害，或者搶險救災、救助遇難者， 

参考弧 obj 者 救助

- native `或者為他人提供救助、幫助。`

- soft `或者為他人提供救助。____↵`

- trained8401 `或者為他人提供救助、保護、`

- trained8402 `或者為他人提供救助、幫助、`

- full8401 `或者險、、財財、財`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|或者|或者|搶險 81%|財產 57%|续 100%|25%/29%/40%
2|為|為|搶險 89%|搶險 40%|续 100%|25%/27%/39%
3|他人|他人|搶險 71%|的 42%|续 100%|26%/26%/37%
4|提供|提供|搶險 80%|財產 47%|续 100%|26%/30%/39%
5|救助|救助|搶險 92%|或者 44%|续 100%|27%/29%/40%
6|、|、|搶險 48%|財產 77%|续 100%|24%/33%/40%
7|幫助|保護|搶險 82%|搶險 27%|续 100%|25%/29%/38%
8|。|、|救助 58%|財產 81%|续 100%|27%/32%/41%

## 90 train-s3461 

输入 由日本電視台製作，藤木直人和戶田惠梨香主演，共 

参考弧 nsubj 藤木 主演

- native `10集的《花火》`

- soft `10集的《花火》`

- trained8401 `10集的《花火の`

- trained8402 `10集的《花火の`

- full8401 `111，的的劇，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|1|1|共 39%|台 98%|续 100%|26%/29%/38%
2|0|0|共 61%|直人 70%|续 100%|24%/29%/39%
3|集|集|主演 78%|直人 84%|续 100%|30%/28%/40%
4|的|的|共 89%|製作 95%|续 100%|24%/26%/39%
5|《|《|共 86%|台 80%|续 100%|24%/27%/38%
6|花|花|主演 54%|直人 48%|续 100%|27%/29%/38%
7|火|火|和 85%|製作 99%|续 100%|32%/34%/39%
8|》|の|主演 55%|直人 77%|续 100%|26%/26%/38%

## 91 train-s1079 

输入 3月19日，蘇聯決定接受美國「自願 

参考弧 nsubj 蘇聯 決定

- native `」的「中立」地位，`

- soft `」的條件，同意在20`

- trained8401 `」的「中立主義」，`

- trained8402 `」的條件，並在19`

- full8401 `」的」的對蘇的」`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|」|」|接受 97%|美國 100%|续 100%|24%/26%/38%
2|的|的|接受 88%|美國 100%|续 100%|23%/26%/39%
3|「|「|接受 88%|美國 100%|续 100%|22%/26%/38%
4|中|中|接受 93%|美國 100%|续 100%|22%/26%/38%
5|立|立|接受 66%|美國 100%|续 100%|26%/29%/40%
6|」|主義|接受 91%|美國 100%|续 100%|23%/26%/38%
7|地位|」|決定 54%|美國 99%|续 100%|21%/25%/38%
8|，|，|接受 65%|美國 100%|续 100%|22%/26%/41%

## 92 train-s1919 

输入 杜可風拍攝王家衛的電影時，其攝影手法亦非常獨特，其「手提式」 

参考弧 obj 電影 拍攝

- native `攝影手法，即在拍攝`

- soft `攝影手法，即在拍攝`

- trained8401 `攝影手法，即在拍攝`

- trained8402 `攝影手法，讓王家衛`

- full8401 `攝影，是攝，與拍`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|攝|攝|拍攝 59%|手法 60%|续 100%|24%/26%/38%
2|影|影|拍攝 36%|手法 82%|续 100%|25%/28%/36%
3|手法|手法|拍攝 49%|攝影 92%|续 100%|24%/28%/40%
4|，|，|手提 91%|攝影 82%|续 100%|23%/31%/41%
5|即|即|手提 73%|攝影 89%|续 100%|26%/28%/40%
6|在|在|手提 61%|手法 84%|续 100%|23%/28%/38%
7|拍|拍|式 51%|手法 99%|续 100%|24%/31%/37%
8|攝|攝|拍攝 81%|手法 100%|续 100%|25%/32%/36%

## 93 train-s2287 

输入 我承認當時我踢的足球不像現在和在阿賈克斯踢的這麼漂亮，可是 

参考弧 nsubj 足球 像

- native `我仍然很喜歡踢足球，我`

- soft `我仍然很喜歡踢足球，我`

- trained8401 `我仍然很喜歡踢足球，我`

- trained8402 `我仍然很喜歡踢足球，我`

- full8401 `我踢的那的，踢，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|我|我|踢 100%|足球 100%|续 100%|26%/29%/42%
2|仍然|仍然|踢 100%|阿賈克斯 98%|续 100%|31%/35%/40%
3|很|很|在 79%|足球 94%|续 100%|32%/32%/40%
4|喜歡|喜歡|在 100%|足球 100%|续 100%|30%/31%/39%
5|踢|踢|踢 100%|足球 94%|续 100%|24%/27%/41%
6|足球|足球|踢 100%|足球 100%|续 100%|26%/28%/42%
7|，|，|踢 100%|足球 100%|续 100%|27%/29%/42%
8|我|我|踢 100%|足球 100%|续 100%|31%/27%/42%

## 94 train-s1586 

输入 隨著A380將投入營運，空中巴士並 

参考弧 obj 營運 投入

- native `未將A380的客`

- soft `未立即推出A380的`

- trained8401 `未立即推出A380專`

- trained8402 `未立即推出A380客`

- full8401 `未運任何機運車車，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|未|未|營運 100%|營運 100%|续 100%|30%/31%/36%
2|將|立即|營運 38%|營運 100%|续 100%|26%/29%/38%
3|A|推出|投入 60%|營運 100%|续 100%|24%/27%/36%
4|3|A|營運 83%|A380 100%|续 100%|24%/31%/36%
5|8|3|營運 66%|A380 98%|续 100%|27%/41%/33%
6|0|8|投入 98%|A380 100%|续 100%|24%/36%/36%
7|的|0|投入 95%|巴士 69%|续 100%|29%/32%/34%
8|客|專|營運 84%|A380 97%|续 100%|24%/29%/36%

## 95 train-s2202 

输入 1916年，袁世凱下台，北洋政府當政，於1919年將《尚書》中的《卿雲 

参考弧 nsubj 袁 下台

- native `》、《卿雲》、《`

- soft `》、《卿雲》、《`

- trained8401 `》改為《清書》，並`

- trained8402 `》改為《清書》，並`

- full8401 `》記》》改為，，`

步|原生|连续输出|行1|行2|行3|门值
---|---|---|---|---|---|---
1|》|》|下台 100%|世凱 85%|续 100%|25%/29%/38%
2|、|改|下台 100%|《 41%|续 100%|21%/29%/40%
3|《|為|下台 100%|世凱 64%|续 100%|24%/27%/40%
4|卿|《|下台 100%|世凱 53%|续 100%|21%/25%/41%
5|雲|清|下台 100%|世凱 82%|续 100%|22%/26%/40%
6|》|書|下台 100%|世凱 53%|续 100%|25%/28%/39%
7|、|》，|下台 100%|世凱 72%|续 100%|22%/25%/38%
8|《|並|下台 96%|尚書 65%|续 100%|23%/30%/40%
