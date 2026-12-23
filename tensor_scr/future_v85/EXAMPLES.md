# 256 题的实际转译

␠ 表示空格，↵ 表示换行。单个词片可能出现残缺字节 �。首行先显示合并后的文本。同行各列同时产生。三行取各自读回前的词表最高分候选，箭头列为块内最强连边，非原文地址。最后一列为独立并行转译，未反馈。

## 0 GUM_textbook_alamo-48 

输入 A few male survivors, possibly including the frontier legend and former Tennessee 

原生 ␠Ranger,␠were␠captured␠by␠the␠Indians.␠The␠Indians␠were␠not 

语料原文 ␠congressman␠Davy␠Crockett,␠were␠led␠outside␠the␠walls␠and

### 8501 跨度 2 

合并 ␠Ranger␠Ranger␠John␠John␠H␠H..␠Smith␠Smith,␠who 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Ranger,|␠Ranger|␠and|␠Ranger|→1(78%) →3(54%) →3(70%)|␠Ranger␠Ranger
2|␠were␠captured|␠John|␠John|␠John|→1(79%) →3(53%) →3(61%)|␠John␠John
3|␠by␠the|␠H|␠H|␠H|→1(79%) →3(49%) →3(67%)|␠H␠H
4|␠Indians.|.|.|.|→1(79%) →3(56%) →3(57%)|..
5|␠The␠Indians|␠Smith|␠Smith|␠Smith|→1(79%) →3(51%) →3(65%)|␠Smith␠Smith
6|␠were␠not|,|␠who|␠I|→1(79%) →3(53%) →3(57%)|,␠who

### 8502 跨度 2 

合并 ␠Ranger␠and␠John␠the␠"␠in␠␠the1␠the␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Ranger,|␠Ranger|␠that|␠and|→1(59%) →3(76%) →3(75%)|␠Ranger␠and
2|␠were␠captured|␠John|␠the|␠|→1(60%) →3(76%) →3(76%)|␠John␠the
3|␠by␠the|␠"|␠the|␠in|→1(60%) →3(77%) →3(77%)|␠"␠in
4|␠Indians.|␠|␠the|␠|→1(60%) →3(76%) →3(76%)|␠␠the
5|␠The␠Indians|1|␠the|␠of|→1(60%) →3(78%) →3(78%)|1␠the
6|␠were␠not|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ␠Ranger␠of␠and␠and␠the␠of␠of␠the␠Cherokee␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Ranger,␠were␠captured|␠Ranger|␠of|␠and|→1(81%) →3(67%) →3(47%)|␠Ranger␠of␠and␠and
2|␠by␠the␠Indians.|␠the|␠of|␠the|→1(86%) →3(68%) →2(50%)|␠the␠of␠of␠the
3|␠The␠Indians␠were␠not|␠Cherokee|␠of|␠the|→1(86%) →3(69%) →3(50%)|␠Cherokee␠of␠of␠the

### 8502 跨度 4 

合并 ␠Ranger.␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Ranger,␠were␠captured|␠Ranger|.|␠the|→1(76%) →3(67%) →3(63%)|␠Ranger.␠the␠the
2|␠by␠the␠Indians.|␠|␠the|␠the|→1(81%) →3(71%) →3(74%)|␠␠the␠the␠the
3|␠The␠Indians␠were␠not|␠|␠the|␠the|→1(81%) →3(71%) →3(68%)|␠␠the␠the␠the

## 128 train-s2099 

输入 2007年5月，GB航空也開辦往返馬德里和 

原生 巴黎的航班，並在馬德里設立一個 

语料原文 直布羅陀的航班，但已於同年9

### 8501 跨度 2 

合并 巴黎的航班，從，馬，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|巴黎的|巴黎|的|的|→1(79%) →3(45%) →2(49%)|巴黎的
2|航班，|航班|，|，|→1(79%) →3(51%) →3(49%)|航班，
3|並在|從|，|，|→1(79%) →3(51%) →2(57%)|從，
4|馬德|馬|，|，|→1(79%) →3(51%) →2(54%)|馬，
5|里設|，|，|，|→1(79%) →3(51%) →3(49%)|，，
6|立一個|，|，|，|→1(79%) →3(52%) →3(50%)|，，

### 8502 跨度 2 

合并 巴黎利塞的馬，比，利，馬， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|巴黎的|巴黎|利|約|→1(60%) →3(77%) →3(78%)|巴黎利
2|航班，|塞|的|，|→1(60%) →3(78%) →3(78%)|塞的
3|並在|馬|利|，|→1(60%) →3(77%) →3(78%)|馬，
4|馬德|比|的|，|→1(60%) →3(78%) →3(78%)|比，
5|里設|利|利|，|→1(60%) →3(78%) →3(78%)|利，
6|立一個|馬|的|，|→1(60%) →3(77%) →3(78%)|馬，

### 8501 跨度 4 

合并 巴黎倫倫，巴倫，，巴倫，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|巴黎的航班，|巴黎|倫|，|→1(86%) →3(64%) →3(62%)|巴黎倫倫，
2|並在馬德|巴|倫|，|→1(86%) →3(69%) →3(58%)|巴倫，，
3|里設立一個|巴|倫|，|→1(86%) →3(68%) →3(61%)|巴倫，，

### 8502 跨度 4 

合并 巴黎利00的的，，航班，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|巴黎的航班，|巴黎|利|0|→1(81%) →3(88%) →3(69%)|巴黎利00
2|並在馬德|的|的|，|→1(81%) →3(88%) →3(71%)|的的，，
3|里設立一個|航班|，|，|→1(81%) →3(88%) →3(71%)|航班，，，

## 1 GUM_textbook_anthropology-49 

输入 Living in that house, you would have wordlessly absorbed a set of 

原生 ␠________.↵A.␠words↵B.␠words↵C 

语料原文 ␠assumptions␠about␠family,␠gender,␠work,␠leisure,␠hospitality,

### 8501 跨度 2 

合并 ␠______␠rules␠that␠I␠was␠the␠expected␠to␠do␠the,␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠________|␠______|␠rules|␠rules|→1(79%) →3(53%) →3(56%)|␠______␠rules
2|.↵A|␠that|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠that␠I
3|.␠words|␠was|␠the|␠I|→1(79%) →3(53%) →3(56%)|␠was␠the
4|↵B|␠expected|␠to|␠to|→1(79%) →3(53%) →3(55%)|␠expected␠to
5|.␠words|␠do|␠the|␠me|→1(79%) →3(53%) →3(57%)|␠do␠the
6|↵C|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠what

### 8502 跨度 2 

合并 ␠______␠that␠that␠the␠the␠the␠␠the␠the␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠________|␠______|␠the|␠|→1(60%) →3(78%) →3(77%)|␠______␠that
2|.↵A|␠that|␠the|␠|→1(60%) →3(78%) →3(78%)|␠that␠the
3|.␠words|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|↵B|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|.␠words|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|↵C|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠______␠that␠that␠The␠______␠that␠that␠that␠the␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠________.↵A|␠______|␠that|␠The|→1(86%) →3(65%) →2(55%)|␠______␠that␠that␠The
2|.␠words↵B|␠______|␠that|␠that|→1(86%) →3(70%) →2(56%)|␠______␠that␠that␠that
3|.␠words↵C|␠the|␠that|␠the|→1(86%) →3(70%) →2(56%)|␠the␠that␠that␠the

### 8502 跨度 4 

合并 ␠______,,␠the␠words,␠the␠the␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠________.↵A|␠______|,|␠the|→1(81%) →3(73%) →3(59%)|␠______,,␠the
2|.␠words↵B|␠words|,|␠the|→1(81%) →3(73%) →3(59%)|␠words,␠the␠the
3|.␠words↵C|␠the|,|␠the|→1(81%) →3(74%) →3(59%)|␠the,␠the␠the

## 2 GUM_academic_huh-2 

输入 A fundamental tenet of linguistic science is that the sound of a word has 

原生 ␠a␠direct␠relationship␠to␠the␠meaning␠of␠the␠word.␠This␠is 

语料原文 ␠a␠purely␠arbitrary␠connection␠to␠the␠word's␠meaning␠[1],

### 8501 跨度 2 

合并 ␠a␠meaning.␠separate␠from␠word␠meaning␠meaning.␠the␠word␠word 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠direct|␠a|␠meaning|␠meaning|→1(79%) →3(52%) →3(54%)|␠a␠meaning
2|␠relationship␠to|.|␠what|␠distinct|→1(79%) →3(53%) →3(56%)|.␠separate
3|␠the␠meaning|␠from|␠is|␠word|→1(79%) →3(53%) →3(55%)|␠from␠word
4|␠of␠the|␠meaning|␠what|␠meaning|→1(79%) →3(52%) →3(56%)|␠meaning␠meaning
5|␠word.|.|␠what|␠a|→1(79%) →3(53%) →3(57%)|.␠the
6|␠This␠is|␠word|␠word|␠word|→1(79%) →3(53%) →3(54%)|␠word␠word

### 8502 跨度 2 

合并 ␠a␠to␠meaning␠that␠the␠the␠word␠that␠the␠the␠word␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠direct|␠a|␠a|␠to|→1(60%) →3(78%) →3(77%)|␠a␠to
2|␠relationship␠to|␠meaning|␠that|␠to|→1(60%) →3(78%) →3(77%)|␠meaning␠that
3|␠the␠meaning|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠of␠the|␠word|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠word␠that
5|␠word.|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠This␠is|␠word|␠that|␠that|→1(60%) →3(78%) →3(78%)|␠word␠that

### 8501 跨度 4 

合并 ␠a␠meaning,␠meaning.␠the␠the␠the␠is␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠direct␠relationship␠to|␠a|␠meaning|␠meaning|→1(85%) →3(69%) →2(56%)|␠a␠meaning,␠meaning
2|␠the␠meaning␠of␠the|.|␠the|␠the|→1(86%) →3(71%) →2(56%)|.␠the␠the␠the
3|␠word.␠This␠is|␠is|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠is␠the␠the␠the

### 8502 跨度 4 

合并 ␠a,␠to␠to␠a,␠and␠the␠to,␠a␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠direct␠relationship␠to|␠a|,|␠to|→1(81%) →3(75%) →3(59%)|␠a,␠to␠to
2|␠the␠meaning␠of␠the|␠a|,|␠the|→1(81%) →3(74%) →3(59%)|␠a,␠and␠the
3|␠word.␠This␠is|␠to|,|␠a|→1(81%) →3(74%) →3(60%)|␠to,␠a␠a

## 3 GUM_textbook_history-26 

输入 Mesoamericans were polytheistic; their gods possessed both male and 

原生 ␠female␠forms.␠The␠most␠important␠gods␠were␠the␠sun,␠moon 

语料原文 ␠female␠traits␠and␠demanded␠blood␠sacrifices␠of␠enemies␠taken␠in␠battle␠or

### 8501 跨度 2 

合并 ␠female␠female␠aspects.␠The␠was␠one␠of␠of␠who␠was␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠female␠forms|␠female|␠female|␠female|→1(78%) →3(53%) →3(56%)|␠female␠female
2|.␠The|␠aspects|.|.|→1(79%) →3(53%) →3(55%)|␠aspects.
3|␠most␠important|␠The|␠was|␠was|→1(79%) →3(53%) →3(56%)|␠The␠was
4|␠gods␠were|␠one|␠of|␠goddess|→1(79%) →3(53%) →3(57%)|␠one␠of
5|␠the␠sun|␠of|␠who|␠who|→1(79%) →3(53%) →3(56%)|␠of␠who
6|,␠moon|␠was|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠was␠the

### 8502 跨度 2 

合并 ␠female,␠and␠and␠multiple␠and␠and␠and␠and␠and␠and␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠female␠forms|␠female|␠that|,|→1(60%) →3(77%) →3(77%)|␠female,
2|.␠The|␠and|␠and|,|→1(60%) →3(78%) →3(78%)|␠and␠and
3|␠most␠important|␠multiple|␠and|,|→1(60%) →3(75%) →3(77%)|␠multiple␠and
4|␠gods␠were|␠and|␠and|␠and|→1(60%) →3(77%) →3(78%)|␠and␠and
5|␠the␠sun|␠and|␠and|␠and|→1(60%) →3(78%) →3(78%)|␠and␠and
6|,␠moon|␠and|␠and|␠and|→1(60%) →3(78%) →3(78%)|␠and␠and

### 8501 跨度 4 

合并 ␠female␠female␠female␠female␠attributes␠attributes␠The␠The␠were␠that␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠female␠forms.␠The|␠female|␠female|␠female|→1(82%) →3(67%) →2(56%)|␠female␠female␠female␠female
2|␠most␠important␠gods␠were|␠attributes|␠attributes|␠The|→1(85%) →3(70%) →2(55%)|␠attributes␠attributes␠The␠The
3|␠the␠sun,␠moon|␠were|␠that|␠of|→1(86%) →3(69%) →2(56%)|␠were␠that␠of␠of

### 8502 跨度 4 

合并 ␠female,,.␠and,,,␠neutral,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠female␠forms.␠The|␠female|,|.|→1(81%) →3(73%) →3(74%)|␠female,,.
2|␠most␠important␠gods␠were|␠and|,|,|→1(81%) →3(73%) →3(63%)|␠and,,,
3|␠the␠sun,␠moon|␠neutral|,|,|→1(81%) →3(74%) →3(65%)|␠neutral,,,

## 4 GUM_academic_huh-37 

输入 For optimal comparability, we studied the exact same conversational environment across languages: that of other-initiated repair (OIR), in which one participant produces a turn at talk 

原生 ␠time,␠and␠that␠of␠other-initiated␠repair␠(OIR 

语料原文 ,␠the␠other␠then␠signals␠some␠trouble␠with␠this␠turn,␠and

### 8501 跨度 2 

合并 ␠time␠with␠and␠another,␠another␠in␠participant,␠the␠turn␠turn 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠time,|␠time|␠time|.|→1(79%) →3(53%) →3(60%)|␠time␠with
2|␠and␠that|␠and|␠another|␠I|→1(79%) →3(53%) →3(58%)|␠and␠another
3|␠of␠other|,|␠the|␠another|→1(79%) →3(52%) →3(57%)|,␠another
4|-initiated|␠in|␠one|␠participant|→1(79%) →3(52%) →3(58%)|␠in␠participant
5|␠repair␠(|,|␠the|␠a|→1(79%) →3(52%) →3(58%)|,␠the
6|OIR|␠turn|␠turn|␠turn|→1(79%) →3(53%) →3(57%)|␠turn␠turn

### 8502 跨度 2 

合并 ␠time␠␠(␠the1␠the␠␠the␠␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠time,|␠time|␠the|␠|→1(60%) →3(74%) →3(74%)|␠time␠
2|␠and␠that|␠(|␠the|␠|→1(60%) →3(78%) →3(77%)|␠(␠the
3|␠of␠other|1|␠the|␠in|→1(60%) →3(77%) →3(77%)|1␠the
4|-initiated|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠the
5|␠repair␠(|␠|␠the|␠of|→1(60%) →3(78%) →3(77%)|␠␠of
6|OIR|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠time␠with␠with␠it,␠and␠and␠the␠and␠and␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠time,␠and␠that|␠time|␠with|␠it|→1(84%) →3(73%) →3(69%)|␠time␠with␠with␠it
2|␠of␠other-initiated|,|␠and|␠the|→1(85%) →3(70%) →2(56%)|,␠and␠and␠the
3|␠repair␠(OIR|␠and|␠and|␠the|→1(85%) →3(71%) →2(56%)|␠and␠and␠the␠the

### 8502 跨度 4 

合并 ␠time␠with␠with␠with␠the,␠and␠the␠and␠and␠and␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠time,␠and␠that|␠time|␠with|␠with|→1(81%) →3(62%) →3(59%)|␠time␠with␠with␠with
2|␠of␠other-initiated|␠the|,|␠the|→1(81%) →3(73%) →3(61%)|␠the,␠and␠the
3|␠repair␠(OIR|␠and|␠and|␠the|→1(81%) →3(73%) →3(65%)|␠and␠and␠and␠the

## 5 GUM_textbook_alamo-5 

输入 Accustomed to representative democracy, jury trials, and the defendant’s right to appear before a judge, the Anglo-American settlers in Texas also disliked the Mexican legal 

原生 ␠system.␠The␠Mexican␠legal␠system␠was␠based␠on␠the␠Spanish␠legal 

语料原文 ␠system,␠which␠provided␠for␠an␠initial␠hearing␠by␠an␠alcal

### 8501 跨度 2 

合并 ␠system␠system.␠they␠The␠they␠were␠legal␠to␠to␠be␠be 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system.|␠system|␠system|␠system|→1(79%) →3(52%) →3(65%)|␠system␠system
2|␠The␠Mexican|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠they
3|␠legal␠system|␠The|␠the|␠they|→1(79%) →3(53%) →3(56%)|␠The␠they
4|␠was␠based|␠were|,|␠accused|→1(79%) →3(53%) →3(58%)|␠were␠legal
5|␠on␠the|␠to|␠to|␠to|→1(79%) →3(53%) →3(56%)|␠to␠to
6|␠Spanish␠legal|␠be|␠be|␠be|→1(79%) →3(53%) →3(59%)|␠be␠be

### 8502 跨度 2 

合并 ␠system␠and,␠the␠in␠in␠␠that␠the␠the␠Mexican␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system.|␠system|␠and|␠and|→1(59%) →3(77%) →3(76%)|␠system␠and
2|␠The␠Mexican|,|␠the|␠|→1(60%) →3(76%) →3(76%)|,␠the
3|␠legal␠system|␠in|␠the|␠in|→1(60%) →3(77%) →3(77%)|␠in␠in
4|␠was␠based|␠|␠that|␠of|→1(59%) →3(67%) →3(67%)|␠␠that
5|␠on␠the|␠the|␠the|␠the|→1(60%) →3(77%) →3(77%)|␠the␠the
6|␠Spanish␠legal|␠Mexican|␠that|␠in|→1(60%) →3(77%) →3(76%)|␠Mexican␠in

### 8501 跨度 4 

合并 ␠system␠system␠and␠The␠of␠the␠that␠that␠the␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system.␠The␠Mexican|␠system|␠system|␠The|→1(85%) →3(68%) →3(48%)|␠system␠system␠and␠The
2|␠legal␠system␠was␠based|␠of|␠the|␠that|→1(86%) →3(72%) →2(54%)|␠of␠the␠that␠that
3|␠on␠the␠Spanish␠legal|␠the|␠of|␠the|→1(86%) →3(71%) →2(54%)|␠the␠of␠the␠the

### 8502 跨度 4 

合并 ␠system.␠The␠system␠of␠was␠was␠was␠the,,␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system.␠The␠Mexican|␠system|.|␠system|→1(80%) →3(67%) →3(60%)|␠system.␠The␠system
2|␠legal␠system␠was␠based|␠of|␠was|␠was|→1(81%) →3(71%) →3(61%)|␠of␠was␠was␠was
3|␠on␠the␠Spanish␠legal|␠the|,|␠to|→1(81%) →3(71%) →3(60%)|␠the,,␠to

## 6 GUM_textbook_alamo-28 

输入 Surprisingly, General Antonio Lopez de Santa Anna, Mexico’s new 

原生 ␠president,␠was␠a␠member␠of␠the␠Catholic␠Church.␠He␠was 

语料原文 ␠president,␠agreed␠to␠all␠demands,␠except␠the␠call␠for␠state

### 8501 跨度 2 

合并 ␠president␠president␠in␠who␠␠19,,␠was␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠president,|␠president|,|␠president|→1(79%) →3(53%) →3(67%)|␠president␠president
2|␠was␠a|␠in|␠who|␠a|→1(79%) →3(53%) →3(56%)|␠in␠who
3|␠member␠of|␠|␠|␠|→1(79%) →3(53%) →3(58%)|␠␠
4|␠the␠Catholic|1|␠was|9|→1(79%) →3(53%) →3(59%)|19
5|␠Church.|,|,|,|→1(79%) →3(53%) →3(58%)|,,
6|␠He␠was|␠was|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠was␠the

### 8502 跨度 2 

合并 ␠president␠president␠from␠␠␠1␠of␠␠1␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠president,|␠president|␠dictator|␠|→1(59%) →3(74%) →3(74%)|␠president␠president
2|␠was␠a|␠from|␠the|␠|→1(60%) →3(78%) →3(78%)|␠from␠
3|␠member␠of|␠|␠the|␠|→1(60%) →3(77%) →3(78%)|␠␠
4|␠the␠Catholic|1|␠the|␠of|→1(60%) →3(78%) →3(77%)|1␠of
5|␠Church.|␠|␠|␠|→1(60%) →3(77%) →3(77%)|␠␠
6|␠He␠was|1|␠the|␠of|→1(60%) →3(78%) →3(78%)|1␠the

### 8501 跨度 4 

合并 ␠president␠and␠and␠it,␠the␠the␠the␠president␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠president,␠was␠a|␠president|␠and|␠it|→1(85%) →3(70%) →3(65%)|␠president␠and␠and␠it
2|␠member␠of␠the␠Catholic|,|␠the|␠the|→1(86%) →3(71%) →3(52%)|,␠the␠the␠the
3|␠Church.␠He␠was|␠president|␠of|␠the|→1(86%) →3(70%) →3(51%)|␠president␠of␠the␠the

### 8502 跨度 4 

合并 ␠president,␠dictator␠dictator␠and␠111␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠president,␠was␠a|␠president|,|␠dictator|→1(78%) →3(54%) →3(59%)|␠president,␠dictator␠dictator
2|␠member␠of␠the␠Catholic|␠and|␠|1|→1(81%) →3(70%) →3(75%)|␠and␠11
3|␠Church.␠He␠was|1|␠the|␠the|→1(81%) →3(70%) →3(69%)|1␠the␠the␠the

## 7 GUM_speech_data-6 

输入 They also upload it to the public cloud, which then uploads it to a 

原生 ␠server␠in␠the␠cloud.␠The␠server␠in␠the␠cloud␠then␠uploads 

语料原文 ␠distributed␠ledger␠to␠make␠sure␠that␠nobody␠can␠modify␠those␠numbers␠after

### 8501 跨度 2 

合并 ␠server␠database␠server␠server.␠What␠do␠the␠cloud␠cloud␠server␠server 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠server␠in|␠server|␠data|␠database|→1(79%) →3(53%) →3(68%)|␠server␠database
2|␠the␠cloud|␠server|␠server|␠server|→1(79%) →3(53%) →3(57%)|␠server␠server
3|.␠The|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠What
4|␠server␠in|␠do|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠do␠the
5|␠the␠cloud|␠cloud|␠data|␠cloud|→1(79%) →3(53%) →3(59%)|␠cloud␠cloud
6|␠then␠uploads|␠server|␠server|␠server|→1(79%) →3(53%) →3(59%)|␠server␠server

### 8502 跨度 2 

合并 ␠server␠that␠the␠the␠company␠that␠the␠the␠company␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠server␠in|␠server|␠that|␠on|→1(60%) →3(77%) →3(77%)|␠server␠that
2|␠the␠cloud|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
3|.␠The|␠company|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠company␠that
4|␠server␠in|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠the␠cloud|␠company|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠company␠that
6|␠then␠uploads|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠server␠cloud␠cloud␠We,␠that␠that␠that␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠server␠in␠the␠cloud|␠server|␠cloud|␠We|→1(86%) →3(65%) →2(55%)|␠server␠cloud␠cloud␠We
2|.␠The␠server␠in|,|␠that|␠that|→1(86%) →3(72%) →2(54%)|,␠that␠that␠that
3|␠the␠cloud␠then␠uploads|␠the|␠the|␠the|→1(86%) →3(71%) →2(56%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠server␠on␠the␠the␠server.␠the␠the␠server␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠server␠in␠the␠cloud|␠server|␠on|␠the|→1(79%) →3(75%) →3(57%)|␠server␠on␠the␠the
2|.␠The␠server␠in|␠server|.|␠the|→1(81%) →3(74%) →3(59%)|␠server.␠the␠the
3|␠the␠cloud␠then␠uploads|␠server|␠the|␠the|→1(81%) →3(75%) →3(59%)|␠server␠the␠the␠the

## 8 GUM_textbook_anthropology-2 

输入 A student comes to class one day, and the instructor says, “I’ve decided 

原生 ␠to␠give␠you␠a␠test␠today.”␠The␠student␠is␠very␠surprised 

语料原文 ␠that␠you’re␠all␠a␠bunch␠of␠failures␠and␠I’m␠fl

### 8501 跨度 2 

合并 ␠to␠I␠do␠you␠next␠next␠class␠class.”␠session␠should␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠give|␠to|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠to␠I
2|␠you␠a|␠do|␠the|␠you|→1(79%) →3(53%) →3(61%)|␠do␠you
3|␠test␠today|␠next|␠next|␠next|→1(79%) →3(53%) →3(59%)|␠next␠next
4|.”␠The|␠class|␠class|␠class|→1(79%) →3(53%) →3(61%)|␠class␠class
5|␠student␠is|.”|␠what|␠I|→1(79%) →3(53%) →3(59%)|.”␠session
6|␠very␠surprised|␠should|␠the|␠the|→1(79%) →3(53%) →3(54%)|␠should␠the

### 8502 跨度 2 

合并 ␠to␠the␠start␠the␠class␠␠next␠the␠day␠␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠give|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠the
2|␠you␠a|␠start|␠the|␠|→1(60%) →3(78%) →3(78%)|␠start␠the
3|␠test␠today|␠class|␠the|␠|→1(60%) →3(78%) →3(78%)|␠class␠
4|.”␠The|␠next|␠the|␠|→1(60%) →3(78%) →3(78%)|␠next␠the
5|␠student␠is|␠day|␠the|␠|→1(60%) →3(78%) →3(78%)|␠day␠
6|␠very␠surprised|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ␠to␠your␠your␠your␠class␠that␠this␠the␠day␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠give␠you␠a|␠to|␠your|␠your|→1(86%) →3(69%) →2(56%)|␠to␠your␠your␠your
2|␠test␠today.”␠The|␠class|␠that|␠the|→1(86%) →3(66%) →2(55%)|␠class␠that␠this␠the
3|␠student␠is␠very␠surprised|␠day|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠day␠the␠the␠the

### 8502 跨度 4 

合并 ␠to␠next␠to␠to␠you,␠that␠to␠and␠have␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠give␠you␠a|␠to|␠next|␠to|→1(81%) →3(72%) →3(64%)|␠to␠next␠to␠to
2|␠test␠today.”␠The|␠you|,|␠to|→1(81%) →3(71%) →3(74%)|␠you,␠that␠to
3|␠student␠is␠very␠surprised|␠and|␠have|␠to|→1(81%) →3(72%) →3(75%)|␠and␠have␠to␠to

## 9 GUM_news_flag-8 

输入 According to the New Zealand Herald, Emeritus Professor John Burrows, the chairman of the project 

原生 ,␠has␠been␠working␠on␠the␠project␠for␠15␠years 

语料原文 's␠panel␠of␠twelve,␠said␠New␠Zealand's␠flag␠has␠never

### 8501 跨度 2 

合并 ,␠team␠and␠who␠was␠the␠first␠on␠to␠to␠be␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠has|,|␠team|␠team|→1(79%) →3(53%) →3(58%)|,␠team
2|␠been␠working|␠and|␠who|␠I|→1(79%) →3(53%) →3(56%)|␠and␠who
3|␠on␠the|␠was|␠the|␠the|→1(79%) →3(53%) →3(59%)|␠was␠the
4|␠project␠for|␠first|␠of|␠last|→1(79%) →3(53%) →3(63%)|␠first␠on
5|␠1|␠to|␠to|␠person|→1(79%) →3(53%) →3(65%)|␠to␠to
6|5␠years|␠be|␠the|␠able|→1(79%) →3(53%) →3(62%)|␠be␠the

### 8502 跨度 2 

合并 ,␠␠is␠the␠"␠the␠␠of␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠has|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
2|␠been␠working|␠is|␠the|␠|→1(60%) →3(78%) →3(77%)|␠is␠the
3|␠on␠the|␠"|␠the|␠|→1(60%) →3(78%) →3(77%)|␠"␠the
4|␠project␠for|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠of
5|␠1|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|5␠years|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ,␠that␠team␠team␠is␠the␠the␠the␠only␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠has␠been␠working|,|␠that|␠team|→1(86%) →3(77%) →2(55%)|,␠that␠team␠team
2|␠on␠the␠project␠for|␠is|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠is␠the␠the␠the
3|␠15␠years|␠only|␠of|␠the|→1(86%) →3(69%) →2(50%)|␠only␠of␠of␠the

### 8502 跨度 4 

合并 ,,␠team␠team␠and␠the␠the␠the␠project,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠has␠been␠working|,|,|␠team|→1(81%) →3(76%) →3(60%)|,,␠team␠team
2|␠on␠the␠project␠for|␠and|␠the|␠the|→1(81%) →3(72%) →3(75%)|␠and␠the␠the␠the
3|␠15␠years|␠project|,|␠the|→1(81%) →3(71%) →3(59%)|␠project,␠the␠the

## 10 GUM_letter_gorbachev-39 

输入 The attached Appendix provides a brief technical discussion of issues of the duration of rights to use land, the transfer of land, the assessment of land, 

原生 ␠and␠the␠transfer␠of␠land␠rights.␠The␠discussion␠is␠based␠on 

语料原文 ␠social␠protection␠against␠the␠abuse␠and␠subsequent␠abandonment␠of␠run-down␠property

### 8501 跨度 2 

合并 ␠and␠and␠the␠the␠transfer␠of␠of␠rights␠to␠use␠land␠land 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠the|␠and|␠and|␠and|→1(79%) →3(51%) →3(59%)|␠and␠and
2|␠transfer␠of|␠the|␠the|␠the|→1(79%) →3(51%) →3(59%)|␠the␠the
3|␠land␠rights|␠transfer|␠of|␠rights|→1(79%) →3(51%) →3(57%)|␠transfer␠of
4|.␠The|␠of|␠rights|␠rights|→1(79%) →3(52%) →3(56%)|␠of␠rights
5|␠discussion␠is|␠to|␠use|␠use|→1(79%) →3(53%) →3(55%)|␠to␠use
6|␠based␠on|␠land|␠land|␠land|→1(79%) →3(53%) →3(56%)|␠land␠land

### 8502 跨度 2 

合并 ␠and␠and␠the␠the␠transfer␠of␠land␠the␠rights␠the␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠the|␠and|␠and|␠and|→1(60%) →3(77%) →3(76%)|␠and␠and
2|␠transfer␠of|␠the|␠the|␠the|→1(60%) →3(76%) →3(75%)|␠the␠the
3|␠land␠rights|␠transfer|␠that|␠of|→1(59%) →3(77%) →3(76%)|␠transfer␠of
4|.␠The|␠land|␠the|␠|→1(60%) →3(78%) →3(78%)|␠land␠the
5|␠discussion␠is|␠rights|␠the|␠|→1(60%) →3(78%) →3(78%)|␠rights␠the
6|␠based␠on|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠the

### 8501 跨度 4 

合并 ␠and␠and␠and␠the␠the␠of␠the␠the␠land␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠the␠transfer␠of|␠and|␠and|␠the|→1(85%) →3(71%) →2(50%)|␠and␠and␠and␠the
2|␠land␠rights.␠The|␠the|␠of|␠the|→1(85%) →3(72%) →2(53%)|␠the␠of␠the␠the
3|␠discussion␠is␠based␠on|␠land|␠of|␠the|→1(86%) →3(71%) →2(53%)|␠land␠of␠of␠the

### 8502 跨度 4 

合并 ␠and␠and␠the␠the␠other.␠the␠the␠land.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠the␠transfer␠of|␠and|␠and|␠the|→1(80%) →3(71%) →3(59%)|␠and␠and␠the␠the
2|␠land␠rights.␠The|␠other|.|␠the|→1(81%) →3(71%) →3(59%)|␠other.␠the␠the
3|␠discussion␠is␠based␠on|␠land|.|␠the|→1(81%) →3(71%) →3(59%)|␠land.␠the␠the

## 11 GUM_academic_huh-5 

输入 While the possibility space for sound systems of the world's language is enormous, any given 

原生 ␠system␠is␠likely␠to␠be␠limited␠by␠the␠constraints␠of␠the␠language 

语料原文 ␠language␠makes␠use␠of␠only␠a␠restricted␠portion␠of␠the␠possible␠sounds

### 8501 跨度 2 

合并 ␠system␠of␠is␠a␠is␠a␠very␠by␠far.␠a␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system␠is|␠system|␠of|␠system|→1(79%) →3(53%) →3(64%)|␠system␠of
2|␠likely␠to|␠is|␠that|␠sounds|→1(79%) →3(53%) →3(58%)|␠is␠a
3|␠be␠limited|␠is|␠a|␠a|→1(79%) →3(53%) →3(56%)|␠is␠a
4|␠by␠the|␠very|␠by|␠by|→1(79%) →3(53%) →3(56%)|␠very␠by
5|␠constraints␠of|␠far|␠and|.|→1(79%) →3(53%) →3(56%)|␠far.
6|␠the␠language|␠a|␠the|␠the|→1(79%) →3(53%) →3(54%)|␠a␠the

### 8502 跨度 2 

合并 ␠system␠that␠is␠the␠only␠to␠one␠the␠sound␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system␠is|␠system|␠that|␠of|→1(60%) →3(77%) →3(76%)|␠system␠that
2|␠likely␠to|␠is|␠the|␠|→1(60%) →3(78%) →3(77%)|␠is␠the
3|␠be␠limited|␠only|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠only␠to
4|␠by␠the|␠one|␠the|␠|→1(60%) →3(78%) →3(77%)|␠one␠the
5|␠constraints␠of|␠sound|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠sound␠that
6|␠the␠language|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠system␠that␠such␠such␠is␠that␠that␠that␠is␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system␠is␠likely␠to|␠system|␠that|␠such|→1(85%) →3(66%) →2(52%)|␠system␠that␠such␠such
2|␠be␠limited␠by␠the|␠is|␠that|␠that|→1(86%) →3(70%) →2(56%)|␠is␠that␠that␠that
3|␠constraints␠of␠the␠language|␠is|␠that|␠that|→1(86%) →3(69%) →2(56%)|␠is␠that␠that␠that

### 8502 跨度 4 

合并 ␠system,␠the␠the␠design,␠the␠the␠or,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠system␠is␠likely␠to|␠system|,|␠the|→1(80%) →3(71%) →3(59%)|␠system,␠the␠the
2|␠be␠limited␠by␠the|␠design|,|␠the|→1(81%) →3(72%) →3(60%)|␠design,␠the␠the
3|␠constraints␠of␠the␠language|␠or|,|␠the|→1(81%) →3(72%) →3(60%)|␠or,␠the␠the

## 12 GUM_speech_data-31 

输入 In any case, what we're doing is now is breaking across ministry and municipality 

原生 ␠boundaries,␠and␠we're␠trying␠to␠do␠it␠in␠a␠way 

语料原文 ␠and␠national␠government␠because␠this␠says␠nothing␠about␠the␠level␠of␠the

### 8501 跨度 2 

合并 ␠boundaries␠boundaries,␠what␠can␠the␠do␠the␠we␠we␠can␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠boundaries,|␠boundaries|␠boundaries|␠boundaries|→1(79%) →3(53%) →3(57%)|␠boundaries␠boundaries
2|␠and␠we|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠what
3|'re␠trying|␠can|␠the|␠we|→1(79%) →3(53%) →3(59%)|␠can␠the
4|␠to␠do|␠do|␠the|␠we|→1(79%) →3(53%) →3(58%)|␠do␠the
5|␠it␠in|␠we|␠the|␠we|→1(79%) →3(53%) →3(58%)|␠we␠we
6|␠a␠way|␠can|␠the|␠we|→1(79%) →3(53%) →3(58%)|␠can␠the

### 8502 跨度 2 

合并 ␠boundaries␠and␠and␠the␠the␠the␠␠to␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠boundaries,|␠boundaries|␠the|␠|→1(60%) →3(78%) →3(78%)|␠boundaries␠and
2|␠and␠we|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠the
3|'re␠trying|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠to␠do|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠to
5|␠it␠in|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠a␠way|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠boundaries␠that␠the␠the␠are␠that␠that␠that␠the␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠boundaries,␠and␠we|␠boundaries|␠that|␠the|→1(86%) →3(73%) →3(52%)|␠boundaries␠that␠the␠the
2|'re␠trying␠to␠do|␠are|␠that|␠that|→1(86%) →3(72%) →2(56%)|␠are␠that␠that␠that
3|␠it␠in␠a␠way|␠the|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠the␠that␠that␠that

### 8502 跨度 4 

合并 ␠boundaries.␠to␠to␠and,␠to␠to␠to,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠boundaries,␠and␠we|␠boundaries|.|␠to|→1(81%) →3(77%) →3(59%)|␠boundaries.␠to␠to
2|'re␠trying␠to␠do|␠and|,|␠to|→1(81%) →3(71%) →3(61%)|␠and,␠to␠to
3|␠it␠in␠a␠way|␠to|,|␠to|→1(81%) →3(71%) →3(61%)|␠to,␠to␠to

## 13 GUM_news_flag-15 

输入 The New Zealand government intends to hold two referendums to reach a verdict on the flag, at an estimated cost 

原生 ␠of␠$100␠million.␠The␠government␠has␠already␠spent 

语料原文 ␠of␠NZ␠$␠26␠million,␠although␠a␠recent␠poll

### 8501 跨度 2 

合并 ␠of␠New␠Zealand’s␠$␠$␠␠is␠$␠to␠be␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠$|␠of|␠New|␠New|→1(79%) →3(53%) →3(57%)|␠of␠New
2|10|␠Zealand|’s|’s|→1(79%) →3(53%) →3(68%)|␠Zealand’s
3|0␠million|␠$|.|␠government|→1(79%) →3(53%) →3(66%)|␠$␠$
4|.␠The|␠|␠is|␠is|→1(79%) →3(53%) →3(57%)|␠␠is
5|␠government␠has|␠$|␠to|␠to|→1(79%) →3(53%) →3(57%)|␠$␠to
6|␠already␠spent|␠be|␠the|␠around|→1(79%) →3(53%) →3(59%)|␠be␠the

### 8502 跨度 2 

合并 ␠of␠␠$␠at␠␠␠New␠to␠New␠the␠New␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠$|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠
2|10|␠$|␠that|␠to|→1(60%) →3(78%) →3(77%)|␠$␠at
3|0␠million|␠|␠the|␠|→1(60%) →3(78%) →3(77%)|␠␠
4|.␠The|␠New|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠New␠to
5|␠government␠has|␠New|␠the|␠|→1(60%) →3(78%) →3(77%)|␠New␠the
6|␠already␠spent|␠New|␠the|␠|→1(60%) →3(78%) →3(78%)|␠New␠the

### 8501 跨度 4 

合并 ␠of␠the␠some␠some␠␠of␠of␠the␠New␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠$10|␠of|␠the|␠some|→1(86%) →3(69%) →2(55%)|␠of␠the␠some␠some
2|0␠million.␠The|␠|␠of|␠the|→1(86%) →3(72%) →2(54%)|␠␠of␠of␠the
3|␠government␠has␠already␠spent|␠New|␠of|␠the|→1(86%) →3(68%) →2(55%)|␠New␠of␠the␠the

### 8502 跨度 4 

合并 ␠of1␠of␠of␠the...␠New␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠$10|␠of|1|␠of|→1(81%) →3(79%) →3(59%)|␠of1␠of␠of
2|0␠million.␠The|␠the|.|.|→1(81%) →3(73%) →3(59%)|␠the...
3|␠government␠has␠already␠spent|␠New|␠the|␠the|→1(81%) →3(72%) →3(59%)|␠New␠the␠the␠the

## 14 GUM_news_flag-9 

输入 Professor Burrows also said resources and kits would be accessible for schools and communities," For example, schools can 

原生 ␠use␠the␠kits␠to␠provide␠resources␠for␠their␠students␠and␠staff, 

语料原文 ␠run␠their␠own␠flag␠discussions␠and␠referendums␠to␠mirror␠the

### 8501 跨度 2 

合并 ␠use␠access␠the␠kits␠to␠free␠use␠the␠in␠resources␠for␠I 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠use␠the|␠use|␠access|␠access|→1(79%) →3(54%) →3(66%)|␠use␠access
2|␠kits␠to|␠the|␠kits|␠kits|→1(79%) →3(53%) →3(63%)|␠the␠kits
3|␠provide␠resources|␠to|␠free|␠I|→1(79%) →3(53%) →3(58%)|␠to␠free
4|␠for␠their|␠use|␠the|␠teach|→1(79%) →3(53%) →3(61%)|␠use␠the
5|␠students␠and|␠in|␠resources|␠resources|→1(79%) →3(53%) →3(60%)|␠in␠resources
6|␠staff,|␠for|␠what|␠I|→1(79%) →3(53%) →3(58%)|␠for␠I

### 8502 跨度 2 

合并 ␠use␠the␠free␠the␠kits␠and␠to␠the␠provide␠to␠students␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠use␠the|␠use|␠the|,|→1(60%) →3(78%) →3(78%)|␠use␠the
2|␠kits␠to|␠free|␠the|␠|→1(60%) →3(78%) →3(77%)|␠free␠the
3|␠provide␠resources|␠kits|␠the|␠|→1(60%) →3(78%) →3(77%)|␠kits␠and
4|␠for␠their|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠the
5|␠students␠and|␠provide|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠provide␠to
6|␠staff,|␠students|␠the|␠|→1(60%) →3(78%) →3(78%)|␠students␠the

### 8501 跨度 4 

合并 ␠use␠the␠this␠this␠resource␠to␠the␠the␠help␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠use␠the␠kits␠to|␠use|␠the|␠this|→1(86%) →3(68%) →2(56%)|␠use␠the␠this␠this
2|␠provide␠resources␠for␠their|␠resource|␠to|␠the|→1(86%) →3(71%) →2(54%)|␠resource␠to␠the␠the
3|␠students␠and␠staff,|␠help|␠the|␠the|→1(86%) →3(71%) →2(53%)|␠help␠the␠the␠the

### 8502 跨度 4 

合并 ␠use,␠the␠the␠kits,␠the␠the␠to,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠use␠the␠kits␠to|␠use|,|␠the|→1(81%) →3(73%) →3(73%)|␠use,␠the␠the
2|␠provide␠resources␠for␠their|␠kits|,|␠the|→1(81%) →3(72%) →3(59%)|␠kits,␠the␠the
3|␠students␠and␠staff,|␠to|,|␠to|→1(81%) →3(74%) →3(59%)|␠to,␠to␠to

## 15 GUM_textbook_history-58 

输入 Surrounded by farms relying on primitive agriculture, they built the city-states of Copan, Tikal, and Chichen Itza along 

原生 ␠the␠Yucatan␠coast.␠The␠city-states␠were␠ruled␠by 

语料原文 ␠their␠major␠trade␠routes,␠as␠well␠as␠temples,␠statues␠of

### 8501 跨度 2 

合并 ␠the␠with␠cities␠cities␠␠they␠built␠built␠in␠were␠the␠centers 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Y|␠the|␠with|␠river|→1(79%) →3(53%) →3(59%)|␠the␠with
2|ucatan|␠cities|.|␠cities|→1(79%) →3(53%) →3(60%)|␠cities␠cities
3|␠coast.|␠|␠they|␠they|→1(79%) →3(53%) →3(57%)|␠␠they
4|␠The␠city|␠built|␠the|␠built|→1(79%) →3(53%) →3(58%)|␠built␠built
5|-states␠were|␠in|␠were|␠were|→1(79%) →3(53%) →3(59%)|␠in␠were
6|␠ruled␠by|␠the|␠centers|␠centers|→1(79%) →3(53%) →3(58%)|␠the␠centers

### 8502 跨度 2 

合并 ␠the␠the␠May␠Mán␠and␠Ch␠the␠Ol␠ofm␠M 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Y|␠the|␠the|␠with|→1(60%) →3(72%) →3(75%)|␠the␠the
2|ucatan|␠May|␠M|␠M|→1(60%) →3(72%) →3(75%)|␠May␠M
3|␠coast.|án|␠and|␠and|→1(60%) →3(71%) →3(71%)|án␠and
4|␠The␠city|␠Ch|␠the|␠the|→1(60%) →3(67%) →3(75%)|␠Ch␠the
5|-states␠were|␠Ol|␠Ol|␠of|→1(59%) →3(66%) →3(72%)|␠Ol␠of
6|␠ruled␠by|m|␠M|␠M|→1(60%) →3(67%) →3(70%)|m␠M

### 8501 跨度 4 

合并 ␠the␠with␠with␠the␠help␠of␠of␠The␠Maya␠of␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Yucatan|␠the|␠with|␠the|→1(86%) →3(67%) →3(52%)|␠the␠with␠with␠the
2|␠coast.␠The␠city|␠help|␠of|␠The|→1(85%) →3(67%) →2(51%)|␠help␠of␠of␠The
3|-states␠were␠ruled␠by|␠Maya|␠of|␠of|→1(86%) →3(71%) →3(49%)|␠Maya␠of␠of␠of

### 8502 跨度 4 

合并 ␠the␠with␠with␠and␠the,,.␠and␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Yucatan|␠the|␠with|␠and|→1(81%) →3(63%) →3(59%)|␠the␠with␠with␠and
2|␠coast.␠The␠city|␠the|,|.|→1(81%) →3(69%) →3(59%)|␠the,,.
3|-states␠were␠ruled␠by|␠and|␠the|␠the|→1(81%) →3(71%) →3(59%)|␠and␠the␠the␠the

## 16 GUM_news_flag-3 

输入 On Tuesday, the New Zealand government announced the start of a public process to suggest designs for a 

原生 ␠new␠national␠park.␠The␠park␠would␠be␠located␠in␠the␠heart 

语料原文 ␠new␠national␠flag,␠and␠determine␠whether␠their␠citizens␠would␠prefer␠a

### 8501 跨度 2 

合并 ␠new␠new␠national␠national␠building␠building.␠What␠was␠the␠first␠first 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠new␠national|␠new|␠new|␠new|→1(79%) →3(53%) →3(69%)|␠new␠new
2|␠park.|␠national|,|␠parliament|→1(79%) →3(53%) →3(72%)|␠national␠national
3|␠The␠park|␠building|␠building|␠building|→1(79%) →3(53%) →3(65%)|␠building␠building
4|␠would␠be|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠What
5|␠located␠in|␠was|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠was␠the
6|␠the␠heart|␠first|␠to|␠building|→1(79%) →3(53%) →3(60%)|␠first␠first

### 8502 跨度 2 

合并 ␠new␠that␠$␠the␠$␠of␠$␠␠$␠of␠$␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠new␠national|␠new|␠that|␠of|→1(60%) →3(76%) →3(77%)|␠new␠that
2|␠park.|␠$|␠the|␠|→1(60%) →3(77%) →3(77%)|␠$␠the
3|␠The␠park|␠$|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠$␠of
4|␠would␠be|␠$|␠the|␠|→1(60%) →3(78%) →3(78%)|␠$␠
5|␠located␠in|␠$|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠$␠of
6|␠the␠heart|␠$|␠the|␠|→1(60%) →3(78%) →3(78%)|␠$␠

### 8501 跨度 4 

合并 ␠new␠new␠new␠new␠parliament␠to␠the␠the␠house␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠new␠national␠park.|␠new|␠new|␠new|→1(85%) →3(61%) →2(54%)|␠new␠new␠new␠new
2|␠The␠park␠would␠be|␠parliament|␠to|␠the|→1(85%) →3(71%) →2(55%)|␠parliament␠to␠the␠the
3|␠located␠in␠the␠heart|␠house|␠the|␠the|→1(86%) →3(71%) →2(56%)|␠house␠the␠the␠the

### 8502 跨度 4 

合并 ␠new1␠the␠the␠New.␠the␠the␠New␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠new␠national␠park.|␠new|1|␠the|→1(80%) →3(74%) →3(58%)|␠new1␠the␠the
2|␠The␠park␠would␠be|␠New|.|␠the|→1(81%) →3(72%) →3(59%)|␠New.␠the␠the
3|␠located␠in␠the␠heart|␠New|␠the|␠the|→1(81%) →3(71%) →3(59%)|␠New␠the␠the␠the

## 17 GUM_news_imprisoned-12 

输入 Her mother had spoken out against Scientology on French television after her ex-husband and Paris 

原生 ian␠wife,␠Jeanne,␠was␠found␠guilty␠of␠a␠sexual 

语料原文 's␠father,␠Albert␠Jaquier,␠committed␠suicide␠after␠he␠lost

### 8501 跨度 2 

合并 ianian␠wife␠wife␠had␠had␠been␠been␠a␠to␠Scientology. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|ian␠wife|ian|ian|ian|→1(79%) →3(56%) →3(69%)|ianian
2|,␠Jean|␠wife|,|␠wife|→1(79%) →3(54%) →3(64%)|␠wife␠wife
3|ne,|␠had|␠had|␠had|→1(79%) →3(53%) →3(59%)|␠had␠had
4|␠was␠found|␠been|␠to|␠been|→1(79%) →3(53%) →3(57%)|␠been␠been
5|␠guilty␠of|␠a|␠to|␠to|→1(79%) →3(53%) →3(58%)|␠a␠to
6|␠a␠sexual|␠Scientology|.|␠Scientology|→1(79%) →3(53%) →3(60%)|␠Scientology.

### 8502 跨度 2 

合并 ian␠␠mother␠the␠was␠␠␠the␠␠the␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|ian␠wife|ian|␠the|␠|→1(60%) →3(77%) →3(77%)|ian␠
2|,␠Jean|␠mother|␠the|␠|→1(60%) →3(78%) →3(77%)|␠mother␠the
3|ne,|␠was|␠the|␠|→1(60%) →3(78%) →3(77%)|␠was␠
4|␠was␠found|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠guilty␠of|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠a␠sexual|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ian␠was␠the␠his␠a␠to␠the␠the␠the␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|ian␠wife,␠Jean|ian|␠was|␠his|→1(85%) →3(70%) →3(47%)|ian␠was␠the␠his
2|ne,␠was␠found|␠a|␠to|␠the|→1(86%) →3(70%) →2(55%)|␠a␠to␠the␠the
3|␠guilty␠of␠a␠sexual|␠the|␠of|␠the|→1(86%) →3(70%) →2(54%)|␠the␠of␠the␠the

### 8502 跨度 4 

合并 ian␠was␠was␠was␠found␠a␠a1␠a.␠a␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|ian␠wife,␠Jean|ian|␠was|␠was|→1(80%) →3(69%) →3(65%)|ian␠was␠was␠was
2|ne,␠was␠found|␠found|␠a|1|→1(81%) →3(71%) →3(75%)|␠found␠a␠a1
3|␠guilty␠of␠a␠sexual|␠a|.|␠a|→1(81%) →3(71%) →3(59%)|␠a.␠a␠a

## 18 GUM_news_flag-10 

输入 People were encouraged to submit their designs online at www.flag.govt.nz 

原生 /submit.␠The␠government␠said␠it␠would␠not␠be␠able␠to 

语料原文 ␠and␠suggest␠what␠the␠flag␠should␠mean␠on␠www.standfor

### 8501 跨度 2 

合并 /␠what␠was␠the␠government␠site␠for␠what␠was␠the␠site␠site 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|/submit|/|␠what|␠I|→1(79%) →3(53%) →3(56%)|/␠what
2|.␠The|␠was|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠was␠the
3|␠government␠said|␠government|␠flag|␠site|→1(79%) →3(53%) →3(61%)|␠government␠site
4|␠it␠would|␠for|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠for␠what
5|␠not␠be|␠was|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠was␠the
6|␠able␠to|␠site|␠for|␠site|→1(79%) →3(53%) →3(60%)|␠site␠site

### 8502 跨度 2 

合并 /␠␠␠the␠␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|/submit|/|␠the|␠|→1(60%) →3(78%) →3(78%)|/␠
2|.␠The|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
3|␠government␠said|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
4|␠it␠would|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠not␠be|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠able␠to|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 /␠this␠this␠some␠was␠the␠the␠the␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|/submit.␠The|/|␠this|␠some|→1(86%) →3(72%) →3(69%)|/␠this␠this␠some
2|␠government␠said␠it␠would|␠was|␠the|␠the|→1(86%) →3(71%) →2(56%)|␠was␠the␠the␠the
3|␠not␠be␠able␠to|␠the|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 /␠so␠to␠to␠the␠that␠that␠the␠to.␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|/submit.␠The|/|␠so|␠to|→1(81%) →3(78%) →3(60%)|/␠so␠to␠to
2|␠government␠said␠it␠would|␠the|␠that|␠the|→1(81%) →3(72%) →3(68%)|␠the␠that␠that␠the
3|␠not␠be␠able␠to|␠to|.|␠to|→1(81%) →3(73%) →3(63%)|␠to.␠to␠to

## 19 GUM_textbook_alamo-33 

输入 Texans' hopes for independence were quashed in 1834, however, when Santa 

原生 ␠Fe␠was␠opened␠to␠the␠public.␠The␠Santa␠Fe␠Trail␠was 

语料原文 ␠Anna␠dismissed␠the␠Mexican␠Congress␠and␠abolished␠all␠state␠governments,␠including

### 8501 跨度 2 

合并 ␠Fe␠Fe␠was␠County␠declared␠declared␠a␠state␠separate␠separate␠from␠from 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Fe␠was|␠Fe|␠Fe|␠Fe|→1(79%) →3(52%) →3(57%)|␠Fe␠Fe
2|␠opened␠to|␠was|␠County|␠County|→1(79%) →3(52%) →3(71%)|␠was␠County
3|␠the␠public|␠declared|␠declared|␠declared|→1(79%) →3(53%) →3(59%)|␠declared␠declared
4|.␠The|␠a|␠state|␠state|→1(79%) →3(53%) →3(58%)|␠a␠state
5|␠Santa␠Fe|␠separate|␠separate|␠separate|→1(79%) →3(53%) →3(57%)|␠separate␠separate
6|␠Trail␠was|␠from|␠from|␠entity|→1(79%) →3(53%) →3(57%)|␠from␠from

### 8502 跨度 2 

合并 ␠Fe␠Fe␠was␠the␠first␠to␠state␠to␠be␠the␠state␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Fe␠was|␠Fe|␠Fe|␠Fe|→1(50%) →3(62%) →3(68%)|␠Fe␠Fe
2|␠opened␠to|␠was|␠the|␠|→1(60%) →3(75%) →3(76%)|␠was␠the
3|␠the␠public|␠first|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠first␠to
4|.␠The|␠state|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠state␠to
5|␠Santa␠Fe|␠be|␠the|␠|→1(60%) →3(78%) →3(77%)|␠be␠the
6|␠Trail␠was|␠state|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠state␠the

### 8501 跨度 4 

合并 ␠Fe␠Fe␠Fe␠Fe␠Fe␠the␠Fe␠Fe␠Fe␠the␠the␠Fe 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Fe␠was␠opened␠to|␠Fe|␠Fe|␠Fe|→1(85%) →3(64%) →2(57%)|␠Fe␠Fe␠Fe␠Fe
2|␠the␠public.␠The|␠Fe|␠the|␠Fe|→1(86%) →3(69%) →2(51%)|␠Fe␠the␠Fe␠Fe
3|␠Santa␠Fe␠Trail␠was|␠Fe|␠the|␠Fe|→1(86%) →3(71%) →2(55%)|␠Fe␠the␠the␠Fe

### 8502 跨度 4 

合并 ␠Fe␠Fe␠Fe␠Fe␠Fe,,␠a␠Fe␠the1␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Fe␠was␠opened␠to|␠Fe|␠Fe|␠Fe|→1(51%) →3(69%) →3(63%)|␠Fe␠Fe␠Fe␠Fe
2|␠the␠public.␠The|␠Fe|,|␠a|→1(81%) →3(70%) →3(72%)|␠Fe,,␠a
3|␠Santa␠Fe␠Trail␠was|␠Fe|␠the|␠the|→1(81%) →3(71%) →3(71%)|␠Fe␠the1␠the

## 20 GUM_academic_huh-6 

输入 It follows from these two basic principles – the ‘arbitrariness of the sign’, and the ‘selectiveness of particular sound systems’ – that 

原生 ␠the␠sign␠is␠a␠sign␠of␠the␠signifier,␠and␠that 

语料原文 ␠the␠words␠that␠exist␠in␠the␠world's␠languages␠should␠sound␠quite

### 8501 跨度 2 

合并 ␠the␠sound␠‘␠sound␠be␠a␠‘␠‘sound.’’ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠sign|␠the|␠is|␠we|→1(79%) →3(53%) →3(58%)|␠the␠sound
2|␠is␠a|␠‘|␠‘|␠sound|→1(79%) →3(53%) →3(58%)|␠‘␠sound
3|␠sign␠of|␠be|␠a|␠a|→1(79%) →3(53%) →3(58%)|␠be␠a
4|␠the␠sign|␠‘|␠by|␠‘|→1(79%) →3(53%) →3(56%)|␠‘␠‘
5|ifier,|sound|sound|.|→1(79%) →3(52%) →3(56%)|sound.
6|␠and␠that|’|’|’|→1(79%) →3(53%) →3(56%)|’’

### 8502 跨度 2 

合并 ␠the␠the␠‘␠invar␠the’␠the␠is␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠sign|␠the|␠the|,|→1(60%) →3(78%) →3(77%)|␠the␠the
2|␠is␠a|␠‘|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠‘␠in
3|␠sign␠of|var|␠the|␠is|→1(60%) →3(77%) →3(74%)|var␠the
4|␠the␠sign|’|␠the|␠|→1(60%) →3(78%) →3(77%)|’␠the
5|ifier,|␠is|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠is␠that
6|␠and␠that|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠the␠if,␠the␠the␠is␠is␠the␠the␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠sign␠is␠a|␠the|␠if|␠the|→1(86%) →3(68%) →2(55%)|␠the␠if,␠the
2|␠sign␠of␠the␠sign|␠the|␠is|␠the|→1(85%) →3(69%) →2(55%)|␠the␠is␠is␠the
3|ifier,␠and␠that|␠the|␠that|␠the|→1(85%) →3(69%) →2(55%)|␠the␠that␠that␠the

### 8502 跨度 4 

合并 ␠the,,,␠and,,␠and␠are,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠sign␠is␠a|␠the|,|,|→1(81%) →3(71%) →3(59%)|␠the,,,
2|␠sign␠of␠the␠sign|␠and|,|␠and|→1(81%) →3(73%) →3(59%)|␠and,,␠and
3|ifier,␠and␠that|␠are|,|,|→1(81%) →3(74%) →3(61%)|␠are,,,

## 21 GUM_letter_gorbachev-8 

输入 Your plans for freely convertible currency, free trade, and enterprises undertaken and managed by individuals who 

原生 ␠are␠not␠members␠of␠the␠state␠are␠not␠subject␠to␠the␠jurisdiction 

语料原文 ␠receive␠the␠profit␠or␠bear␠the␠losses␠that␠result␠from␠their␠decisions

### 8501 跨度 2 

合并 ␠are␠own␠free␠free␠to.␠(␠free␠people␠to␠free␠free 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠not|␠are|␠the|␠themselves|→1(79%) →3(52%) →3(57%)|␠are␠own
2|␠members␠of|␠free|␠free|␠free|→1(79%) →3(53%) →3(57%)|␠free␠free
3|␠the␠state|␠to|␠people|.|→1(79%) →3(53%) →3(56%)|␠to.
4|␠are␠not|␠(|␠the|␠free|→1(79%) →3(53%) →3(55%)|␠(␠free
5|␠subject␠to|␠people|␠to|.|→1(79%) →3(53%) →3(56%)|␠people␠to
6|␠the␠jurisdiction|␠free|␠free|␠free|→1(79%) →3(53%) →3(55%)|␠free␠free

### 8502 跨度 2 

合并 ␠are␠the␠in␠in␠the␠effect␠free␠the␠will␠to,␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠not|␠are|␠the|,|→1(60%) →3(77%) →3(76%)|␠are␠the
2|␠members␠of|␠in|␠in|␠to|→1(60%) →3(78%) →3(78%)|␠in␠in
3|␠the␠state|␠the|␠effect|,|→1(60%) →3(75%) →3(76%)|␠the␠effect
4|␠are␠not|␠free|␠the|␠|→1(60%) →3(78%) →3(78%)|␠free␠the
5|␠subject␠to|␠will|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠will␠to
6|␠the␠jurisdiction|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the

### 8501 跨度 4 

合并 ␠are␠the␠the␠by␠the␠and␠of␠The␠free␠of␠the␠The 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠not␠members␠of|␠are|␠the|␠by|→1(85%) →3(70%) →2(55%)|␠are␠the␠the␠by
2|␠the␠state␠are␠not|␠the|␠and|␠The|→1(86%) →3(72%) →2(56%)|␠the␠and␠of␠The
3|␠subject␠to␠the␠jurisdiction|␠free|␠of|␠The|→1(86%) →3(73%) →2(55%)|␠free␠of␠the␠The

### 8502 跨度 4 

合并 ␠are,␠own␠in␠the,␠to␠to␠the,,␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠not␠members␠of|␠are|,|␠in|→1(81%) →3(60%) →3(78%)|␠are,␠own␠in
2|␠the␠state␠are␠not|␠the|,|␠to|→1(81%) →3(71%) →3(59%)|␠the,␠to␠to
3|␠subject␠to␠the␠jurisdiction|␠the|,|␠the|→1(81%) →3(71%) →3(61%)|␠the,,␠the

## 22 GUM_academic_huh-33 

输入 By compiling data from published literature we found that in thirty-one languages around the world, 

原生 ␠the␠word␠“love”␠is␠used␠to␠describe␠a␠person’s 

语料原文 ␠the␠interjection␠for␠other-initiated␠repair␠appears␠to␠be␠strongly

### 8501 跨度 2 

合并 ␠the␠were␠most␠most␠commonly␠common␠word␠language␠for␠used␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠word|␠the|␠are|␠were|→1(79%) →3(53%) →3(65%)|␠the␠were
2|␠“love|␠most|␠to|␠most|→1(79%) →3(53%) →3(59%)|␠most␠most
3|”␠is|␠commonly|␠the|␠common|→1(79%) →3(53%) →3(60%)|␠commonly␠common
4|␠used␠to|␠word|␠that|␠language|→1(79%) →3(53%) →3(61%)|␠word␠language
5|␠describe␠a|␠for|␠what|␠I|→1(79%) →3(53%) →3(58%)|␠for␠used
6|␠person’s|␠the|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠the␠the

### 8502 跨度 2 

合并 ␠the␠the␠word␠that␠“␠the␠“␠to␠␠the␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠word|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
2|␠“love|␠word|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠word␠that
3|”␠is|␠“|␠the|␠|→1(60%) →3(78%) →3(77%)|␠“␠the
4|␠used␠to|␠“|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠“␠to
5|␠describe␠a|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠person’s|␠is|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠is␠the

### 8501 跨度 4 

合并 ␠the␠there␠of␠there␠is␠is␠there␠there␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠word␠“love|␠the|␠there|␠there|→1(85%) →3(68%) →2(54%)|␠the␠there␠of␠there
2|”␠is␠used␠to|␠is|␠is|␠there|→1(85%) →3(70%) →2(56%)|␠is␠is␠there␠there
3|␠describe␠a␠person’s|␠the|␠the|␠the|→1(86%) →3(71%) →2(56%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠the␠is␠the␠the␠most.␠the␠the␠in.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠word␠“love|␠the|␠is|␠the|→1(81%) →3(73%) →3(59%)|␠the␠is␠the␠the
2|”␠is␠used␠to|␠most|.|␠the|→1(81%) →3(72%) →3(59%)|␠most.␠the␠the
3|␠describe␠a␠person’s|␠in|.|␠the|→1(81%) →3(72%) →3(59%)|␠in.␠the␠the

## 23 GUM_letter_gorbachev-12 

输入 While the governments of developed nations with market economies collect some of the rent of land in taxes, they do not collect nearly as much as they could 

原生 .␠The␠reason␠is␠that␠the␠government␠does␠not␠have␠the␠power 

语料原文 ,␠and␠they␠therefore␠make␠unnecessarily␠great␠use␠of␠taxes␠that␠imp

### 8501 跨度 2 

合并 .␠collect␠the␠rent␠of␠the␠land␠land␠in␠what␠taxes␠taxes 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The|.|␠collect|␠collect|→1(79%) →3(53%) →3(56%)|.␠collect
2|␠reason␠is|␠the|␠rent|␠rent|→1(79%) →3(53%) →3(57%)|␠the␠rent
3|␠that␠the|␠of|␠what|␠the|→1(79%) →3(53%) →3(57%)|␠of␠the
4|␠government␠does|␠land|␠land|␠land|→1(79%) →3(53%) →3(59%)|␠land␠land
5|␠not␠have|␠in|␠what|␠the|→1(79%) →3(53%) →3(56%)|␠in␠what
6|␠the␠power|␠taxes|␠taxes|␠taxes|→1(79%) →3(53%) →3(58%)|␠taxes␠taxes

### 8502 跨度 2 

合并 .␠␠The␠the␠government␠that␠is␠the␠the␠the␠government␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠
2|␠reason␠is|␠The|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠The␠the
3|␠that␠the|␠government|␠that|␠|→1(60%) →3(78%) →3(78%)|␠government␠that
4|␠government␠does|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
5|␠not␠have|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠the␠power|␠government|␠the|␠|→1(60%) →3(78%) →3(78%)|␠government␠the

### 8501 跨度 4 

合并 .␠the␠collect␠collect␠rent␠the␠the␠the␠of␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The␠reason␠is|.|␠the|␠collect|→1(86%) →3(70%) →3(55%)|.␠the␠collect␠collect
2|␠that␠the␠government␠does|␠rent|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠rent␠the␠the␠the
3|␠not␠have␠the␠power|␠of|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠of␠the␠the␠the

### 8502 跨度 4 

合并 .␠if␠if␠if␠the,..␠the,␠then␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The␠reason␠is|.|␠if|␠if|→1(81%) →3(78%) →3(63%)|.␠if␠if␠if
2|␠that␠the␠government␠does|␠the|,|.|→1(81%) →3(73%) →3(61%)|␠the,..
3|␠not␠have␠the␠power|␠the|,|␠the|→1(81%) →3(73%) →3(65%)|␠the,␠then␠the

## 24 GUM_speech_data-26 

输入 If you don't change the source code, it uploads to the Taiwan network by default 

原生 .␠A.␠Correct␠B.␠Incorrect↵Answer:↵↵B↵↵ 

语料原文 ,␠so␠we␠kind␠of␠have␠the␠numbers␠of␠all␠the␠atmosphere

### 8501 跨度 2 

合并 .␠What␠can␠the␠user␠user␠do␠what␠to␠what␠do␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠A|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠What
2|.␠Correct|␠can|␠the|␠the|→1(79%) →3(52%) →3(55%)|␠can␠the
3|␠B.|␠user|␠user|␠user|→1(79%) →3(53%) →3(59%)|␠user␠user
4|␠Incorrect↵|␠do|␠what|␠able|→1(79%) →3(53%) →3(58%)|␠do␠what
5|Answer:↵↵|␠to|␠what|␠I|→1(79%) →3(53%) →3(58%)|␠to␠what
6|B↵↵|␠do|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠do␠the

### 8502 跨度 2 

合并 .␠␠(␠the␠␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠A|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠
2|.␠Correct|␠(|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠(␠the
3|␠B.|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
4|␠Incorrect↵|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
5|Answer:↵↵|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
6|B↵↵|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 .␠the␠the␠some␠source␠that␠the␠the␠code␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠A.␠Correct|.|␠the|␠some|→1(86%) →3(71%) →3(50%)|.␠the␠the␠some
2|␠B.␠Incorrect↵|␠source|␠that|␠the|→1(86%) →3(71%) →2(54%)|␠source␠that␠the␠the
3|Answer:↵↵B↵↵|␠code|␠the|␠the|→1(86%) →3(72%) →2(56%)|␠code␠the␠the␠the

### 8502 跨度 4 

合并 .␠is␠will␠to␠(␠to␠to␠to␠to..␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠A.␠Correct|.|␠is|␠to|→1(81%) →3(78%) →3(61%)|.␠is␠will␠to
2|␠B.␠Incorrect↵|␠(|␠to|␠to|→1(81%) →3(74%) →3(59%)|␠(␠to␠to␠to
3|Answer:↵↵B↵↵|␠to|.|␠to|→1(81%) →3(74%) →3(59%)|␠to..␠to

## 25 GUM_news_flag-14 

输入 Of the public process, he said, "In the end I'll have one 

原生 ␠more␠chance␠to␠speak.␠I'll␠speak␠to␠the␠people␠who 

语料原文 ␠vote␠in␠each␠referendum␠just␠like␠every␠other␠New␠Zealander

### 8501 跨度 2 

合并 ␠more␠of␠to␠I␠say␠myself,␠I␠I␠I␠think␠myself 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠more␠chance|␠more|␠of|␠thing|→1(79%) →3(53%) →3(61%)|␠more␠of
2|␠to␠speak|␠to|␠my|␠I|→1(79%) →3(53%) →3(56%)|␠to␠I
3|.␠I|␠say|␠the|␠myself|→1(79%) →3(53%) →3(59%)|␠say␠myself
4|'ll␠speak|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠I
5|␠to␠the|␠I|␠I|␠I|→1(79%) →3(53%) →3(57%)|␠I␠I
6|␠people␠who|␠think|␠the|␠myself|→1(79%) →3(53%) →3(56%)|␠think␠myself

### 8502 跨度 2 

合并 ␠more␠to␠I␠the␠will␠to␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠more␠chance|␠more|␠that|␠|→1(60%) →3(77%) →3(76%)|␠more␠to
2|␠to␠speak|␠I|␠the|␠|→1(60%) →3(78%) →3(77%)|␠I␠the
3|.␠I|␠will|␠the|␠|→1(60%) →3(78%) →3(77%)|␠will␠to
4|'ll␠speak|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠to␠the|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠people␠who|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠more␠that␠that␠that␠I␠that␠I␠I'll␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠more␠chance␠to␠speak|␠more|␠that|␠that|→1(86%) →3(69%) →2(53%)|␠more␠that␠that␠that
2|.␠I'll␠speak|␠I|␠that|␠I|→1(86%) →3(71%) →2(56%)|␠I␠that␠I␠I
3|␠to␠the␠people␠who|'ll|␠that|␠that|→1(86%) →3(69%) →2(56%)|'ll␠that␠that␠that

### 8502 跨度 4 

合并 ␠more..␠more␠than␠to␠to␠to␠more,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠more␠chance␠to␠speak|␠more|.|␠more|→1(81%) →3(70%) →3(59%)|␠more..␠more
2|.␠I'll␠speak|␠than|␠to|␠to|→1(81%) →3(73%) →3(62%)|␠than␠to␠to␠to
3|␠to␠the␠people␠who|␠more|,|␠to|→1(81%) →3(72%) →3(68%)|␠more,␠to␠to

## 26 GUM_textbook_history-31 

输入 Weapons made of obsidian, jewelry crafted from jade, feathers woven into clothing and ornaments 

原生 ,␠and␠the␠use␠of␠animal␠skins␠for␠clothing␠and␠accessories␠are 

语料原文 ,␠and␠cacao␠beans␠that␠were␠whipped␠into␠a␠chocolate␠drink

### 8501 跨度 2 

合并 ,␠adorned␠with␠with␠gold␠gold␠and,␠and␠were,␠jewelry 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and|,|␠adorned|␠adorned|→1(79%) →3(53%) →3(56%)|,␠adorned
2|␠the␠use|␠with|␠with|␠with|→1(79%) →3(53%) →3(60%)|␠with␠with
3|␠of␠animal|␠gold|␠in|␠gold|→1(78%) →3(52%) →3(57%)|␠gold␠gold
4|␠skins␠for|␠and|,|,|→1(79%) →3(52%) →3(57%)|␠and,
5|␠clothing␠and|␠and|␠and|␠silver|→1(79%) →3(52%) →3(58%)|␠and␠were
6|␠accessories␠are|,|,|␠jewelry|→1(79%) →3(53%) →3(57%)|,␠jewelry

### 8502 跨度 2 

合并 ,␠the␠and␠and␠the␠the␠use␠in␠␠␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and|,|␠the|␠|→1(60%) →3(77%) →3(77%)|,␠the
2|␠the␠use|␠and|␠and|␠and|→1(60%) →3(77%) →3(74%)|␠and␠and
3|␠of␠animal|␠the|␠the|␠|→1(60%) →3(75%) →3(73%)|␠the␠the
4|␠skins␠for|␠use|␠the|␠in|→1(60%) →3(77%) →3(76%)|␠use␠in
5|␠clothing␠and|␠|␠the|␠|→1(60%) →3(76%) →3(76%)|␠␠
6|␠accessories␠are|␠of|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠of␠the

### 8501 跨度 4 

合并 ,␠the␠are␠made␠and␠and␠and␠and␠the... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and␠the␠use|,|␠the|␠made|→1(86%) →3(69%) →3(55%)|,␠the␠are␠made
2|␠of␠animal␠skins␠for|␠and|␠and|␠and|→1(86%) →3(67%) →2(55%)|␠and␠and␠and␠and
3|␠clothing␠and␠accessories␠are|␠the|.|.|→1(86%) →3(69%) →2(56%)|␠the...

### 8502 跨度 4 

合并 ,␠made␠made␠are␠in,␠are␠and␠what,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and␠the␠use|,|␠made|␠are|→1(81%) →3(70%) →3(60%)|,␠made␠made␠are
2|␠of␠animal␠skins␠for|␠in|,|␠and|→1(81%) →3(71%) →3(59%)|␠in,␠are␠and
3|␠clothing␠and␠accessories␠are|␠what|,|,|→1(81%) →3(71%) →3(59%)|␠what,,,

## 27 GUM_academic_huh-3 

输入 Thus, the sound of the word dog in English is connected to the concept ‘dog’ by historical accident and not by any natural connection; 

原生 ␠it␠is␠a␠word␠that␠has␠been␠added␠to␠the␠English␠language 

语料原文 ␠roughly␠the␠same␠concept␠is␠just␠as␠well␠denoted␠in␠French

### 8501 跨度 2 

合并 ␠it␠see␠can␠the␠sound␠sound␠of␠dog␠in␠the␠English␠English 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠it␠is|␠it|␠see|␠we|→1(79%) →3(53%) →3(57%)|␠it␠see
2|␠a␠word|␠can|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠can␠the
3|␠that␠has|␠sound|␠of|␠sound|→1(79%) →3(53%) →3(59%)|␠sound␠sound
4|␠been␠added|␠of|␠dog|␠dog|→1(79%) →3(53%) →3(58%)|␠of␠dog
5|␠to␠the|␠in|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠in␠the
6|␠English␠language|␠English|␠of|␠English|→1(79%) →3(53%) →3(58%)|␠English␠English

### 8502 跨度 2 

合并 ␠it␠the␠is␠the␠sound␠that␠the␠the␠word␠that␠dog␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠it␠is|␠it|␠the|␠|→1(60%) →3(78%) →3(78%)|␠it␠the
2|␠a␠word|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
3|␠that␠has|␠sound|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠sound␠that
4|␠been␠added|␠the|␠the|␠|→1(60%) →3(77%) →3(78%)|␠the␠the
5|␠to␠the|␠word|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠word␠that
6|␠English␠language|␠dog|␠the|␠|→1(60%) →3(78%) →3(78%)|␠dog␠

### 8501 跨度 4 

合并 ␠it␠see␠in␠it,␠the␠the␠it␠it␠it␠it␠it 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠it␠is␠a␠word|␠it|␠see|␠it|→1(86%) →3(69%) →2(55%)|␠it␠see␠in␠it
2|␠that␠has␠been␠added|,|␠the|␠it|→1(86%) →3(70%) →2(56%)|,␠the␠the␠it
3|␠to␠the␠English␠language|␠it|␠it|␠it|→1(86%) →3(70%) →2(56%)|␠it␠it␠it␠it

### 8502 跨度 4 

合并 ␠it␠it␠in␠to␠is,␠to␠to␠the,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠it␠is␠a␠word|␠it|␠it|␠to|→1(81%) →3(73%) →3(59%)|␠it␠it␠in␠to
2|␠that␠has␠been␠added|␠is|,|␠to|→1(81%) →3(73%) →3(73%)|␠is,␠to␠to
3|␠to␠the␠English␠language|␠the|,|␠to|→1(81%) →3(73%) →3(63%)|␠the,␠to␠to

## 28 GUM_academic_huh-16 

输入 Finally, we address the question of why all languages should have such 

原生 ␠a␠large␠vocabulary.␠The␠answer␠is␠that␠the␠vocabulary␠is␠a 

语料原文 ␠a␠word␠and␠why␠its␠form␠should␠be␠so␠similar␠across␠languages

### 8501 跨度 2 

合并 ␠a␠a␠large.␠number␠number␠of␠what,␠the␠number. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠large|␠a|␠a|␠a|→1(79%) →3(52%) →3(56%)|␠a␠a
2|␠vocabulary.|␠large|␠to|.|→1(79%) →3(54%) →3(56%)|␠large.
3|␠The␠answer|␠number|␠number|␠number|→1(79%) →3(52%) →3(57%)|␠number␠number
4|␠is␠that|␠of|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠of␠what
5|␠the␠vocabulary|,|␠the|␠the|→1(79%) →3(53%) →3(56%)|,␠the
6|␠is␠a|␠number|.|.|→1(79%) →3(53%) →3(56%)|␠number.

### 8502 跨度 2 

合并 ␠a␠a␠large␠that,␠the␠and␠the␠the␠the␠and␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠large|␠a|␠a|␠a|→1(60%) →3(78%) →3(77%)|␠a␠a
2|␠vocabulary.|␠large|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠large␠that
3|␠The␠answer|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
4|␠is␠that|␠and|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠and␠the
5|␠the␠vocabulary|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠is␠a|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠the

### 8501 跨度 4 

合并 ␠a␠a␠a␠a␠language␠that␠the␠the␠is␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠large␠vocabulary.|␠a|␠a|␠a|→1(85%) →3(68%) →2(55%)|␠a␠a␠a␠a
2|␠The␠answer␠is␠that|␠language|␠that|␠the|→1(85%) →3(66%) →2(56%)|␠language␠that␠the␠the
3|␠the␠vocabulary␠is␠a|␠is|␠that|␠that|→1(86%) →3(70%) →2(56%)|␠is␠that␠that␠that

### 8502 跨度 4 

合并 ␠a,␠a␠a␠and␠and␠and␠the␠and... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠large␠vocabulary.|␠a|,|␠a|→1(81%) →3(74%) →3(59%)|␠a,␠a␠a
2|␠The␠answer␠is␠that|␠and|␠and|␠the|→1(81%) →3(74%) →3(59%)|␠and␠and␠and␠the
3|␠the␠vocabulary␠is␠a|␠and|.|.|→1(81%) →3(73%) →3(62%)|␠and...

## 29 GUM_textbook_history-46 

输入 After the decline of the Olmec, a city rose 

原生 ␠in␠the␠area,␠which␠was␠later␠known␠as␠____.↵A 

语料原文 ␠in␠the␠fertile␠central␠highlands␠of␠Mesoamerica.

### 8501 跨度 2 

合并 ␠in␠another␠the␠was␠today␠middle␠of␠of␠the␠present␠state␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the|␠in|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠in␠another
2|␠area,|␠the|␠is|␠was|→1(79%) →3(53%) →3(60%)|␠the␠was
3|␠which␠was|␠today|␠is|␠middle|→1(79%) →3(53%) →3(59%)|␠today␠middle
4|␠later␠known|␠of|␠of|␠of|→1(79%) →3(53%) →3(60%)|␠of␠of
5|␠as␠____|␠the|␠is|␠present|→1(79%) →3(53%) →3(60%)|␠the␠present
6|.↵A|␠state|␠of|.|→1(79%) →3(53%) →3(60%)|␠state␠of

### 8502 跨度 2 

合并 ␠in␠␠the␠and␠M␠the␠␠and␠the␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the|␠in|␠the|␠|→1(60%) →3(78%) →3(78%)|␠in␠
2|␠area,|␠the|␠that|␠in|→1(60%) →3(75%) →3(76%)|␠the␠and
3|␠which␠was|␠M|␠the|␠|→1(60%) →3(74%) →3(76%)|␠M␠the
4|␠later␠known|␠|␠and|␠and|→1(60%) →3(76%) →3(77%)|␠␠and
5|␠as␠____|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|.↵A|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠in␠the␠that␠some␠central␠of␠of␠the␠Mexico␠of␠of␠And 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the␠area,|␠in|␠the|␠some|→1(86%) →3(68%) →3(70%)|␠in␠the␠that␠some
2|␠which␠was␠later␠known|␠central|␠of|␠the|→1(86%) →3(66%) →3(54%)|␠central␠of␠of␠the
3|␠as␠____.↵A|␠Mexico|␠of|␠And|→1(86%) →3(64%) →2(51%)|␠Mexico␠of␠of␠And

### 8502 跨度 4 

合并 ␠in␠nearby␠nearby1␠the,,␠and␠the,,␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the␠area,|␠in|␠nearby|1|→1(81%) →3(70%) →3(60%)|␠in␠nearby␠nearby1
2|␠which␠was␠later␠known|␠the|,|␠and|→1(81%) →3(59%) →3(59%)|␠the,,␠and
3|␠as␠____.↵A|␠the|,|␠the|→1(81%) →3(68%) →3(59%)|␠the,,␠the

## 30 GUM_letter_gorbachev-28 

输入 First, there is so much land to be turned over to private management that any effort to 

原生 ␠make␠the␠land␠available␠for␠public␠use␠is␠a␠waste␠of␠time 

语料原文 ␠dispose␠of␠all␠of␠it␠in␠a␠short␠period␠would␠result␠in

### 8501 跨度 2 

合并 ␠make␠our␠a.␠land␠land␠to␠a␠very.␠.␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠make␠the|␠make|␠the|␠privat|→1(79%) →3(53%) →3(64%)|␠make␠our
2|␠land␠available|␠a|␠of|.|→1(79%) →3(53%) →3(60%)|␠a.
3|␠for␠public|␠land|␠is|␠land|→1(79%) →3(53%) →3(60%)|␠land␠land
4|␠use␠is|␠to|␠a|␠a|→1(79%) →3(53%) →3(57%)|␠to␠a
5|␠a␠waste|␠very|.|.|→1(79%) →3(53%) →3(62%)|␠very.
6|␠of␠time|␠.|␠of|␠problem|→1(79%) →3(53%) →3(56%)|␠.␠of

### 8502 跨度 2 

合并 ␠make␠to␠the␠the␠land␠of␠the␠the␠public␠to␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠make␠the|␠make|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠make␠to
2|␠land␠available|␠the|␠the|␠use|→1(60%) →3(77%) →3(77%)|␠the␠the
3|␠for␠public|␠land|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠land␠of
4|␠use␠is|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠a␠waste|␠public|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠public␠to
6|␠of␠time|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the

### 8501 跨度 4 

合并 ␠make␠the␠that␠this␠land␠to␠the␠the␠public␠to␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠make␠the␠land␠available|␠make|␠the|␠this|→1(86%) →3(68%) →2(52%)|␠make␠the␠that␠this
2|␠for␠public␠use␠is|␠land|␠to|␠the|→1(86%) →3(71%) →2(52%)|␠land␠to␠the␠the
3|␠a␠waste␠of␠time|␠public|␠to|␠the|→1(86%) →3(72%) →2(53%)|␠public␠to␠to␠the

### 8502 跨度 4 

合并 ␠make␠a␠the␠the␠land.␠the␠the␠for␠the␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠make␠the␠land␠available|␠make|␠a|␠the|→1(81%) →3(74%) →3(72%)|␠make␠a␠the␠the
2|␠for␠public␠use␠is|␠land|.|␠the|→1(81%) →3(71%) →3(59%)|␠land.␠the␠the
3|␠a␠waste␠of␠time|␠for|␠the|␠the|→1(81%) →3(71%) →3(59%)|␠for␠the␠to␠the

## 31 GUM_letter_gorbachev-43 

输入 For efficiency, for adequate revenue and for justice, every user of land should be required to make an annual payment 

原生 ␠of␠10%␠of␠the␠value␠of␠the␠land. 

语料原文 ␠to␠the␠local␠government,␠equal␠to␠the␠current␠rental␠value␠of

### 8501 跨度 2 

合并 ␠of␠what␠to␠amount␠to␠what␠land␠land␠is␠the␠subject. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠|␠of|␠what|␠equal|→1(79%) →3(53%) →3(56%)|␠of␠what
2|10|␠to|␠value|␠amount|→1(79%) →3(53%) →3(59%)|␠to␠amount
3|%␠of|␠to|␠what|␠the|→1(79%) →3(53%) →3(56%)|␠to␠what
4|␠the␠value|␠land|␠land|␠land|→1(79%) →3(52%) →3(58%)|␠land␠land
5|␠of␠the|␠is|␠the|␠the|→1(79%) →3(52%) →3(56%)|␠is␠the
6|␠land.|␠subject|.|␠owner|→1(79%) →3(53%) →3(56%)|␠subject.

### 8502 跨度 2 

合并 ␠of␠␠␠that␠land␠that␠value␠the␠of␠the␠land␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠
2|10|␠|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠␠that
3|%␠of|␠land|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠land␠that
4|␠the␠value|␠value|␠the|␠|→1(60%) →3(78%) →3(78%)|␠value␠the
5|␠of␠the|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠the
6|␠land.|␠land|␠the|␠|→1(60%) →3(78%) →3(78%)|␠land␠that

### 8501 跨度 4 

合并 ␠of␠the␠the␠called␠land␠the␠the␠the␠land␠to␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠10|␠of|␠the|␠called|→1(86%) →3(69%) →2(53%)|␠of␠the␠the␠called
2|%␠of␠the␠value|␠land|␠the|␠the|→1(86%) →3(72%) →2(55%)|␠land␠the␠the␠the
3|␠of␠the␠land.|␠land|␠to|␠the|→1(86%) →3(72%) →2(55%)|␠land␠to␠the␠the

### 8502 跨度 4 

合并 ␠of␠equal␠equal␠to␠the,,␠to␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠10|␠of|␠equal|␠to|→1(81%) →3(77%) →3(59%)|␠of␠equal␠equal␠to
2|%␠of␠the␠value|␠the|,|␠to|→1(81%) →3(73%) →3(59%)|␠the,,␠to
3|␠of␠the␠land.|␠the|,|␠the|→1(81%) →3(71%) →3(59%)|␠the,␠the␠the

## 32 GUM_news_imprisoned-10 

输入 I was basically hauled in and told that my mum had attacked the church and 

原生 ␠that␠I␠had␠to␠leave.␠I␠was␠told␠that␠I␠had 

语料原文 ␠that␠I␠needed␠to␠disconnect␠from␠her␠because␠she␠was␠suppressive

### 8501 跨度 2 

合并 ␠that␠I␠my␠was␠a␠to␠be␠the␠for␠for␠␠life 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠I|␠that|␠I|␠killed|→1(79%) →3(53%) →3(58%)|␠that␠I
2|␠had␠to|␠my|␠was|␠was|→1(79%) →3(53%) →3(59%)|␠my␠was
3|␠leave.|␠a|␠to|␠to|→1(79%) →3(53%) →3(60%)|␠a␠to
4|␠I␠was|␠be|␠the|␠jail|→1(79%) →3(53%) →3(62%)|␠be␠the
5|␠told␠that|␠for|␠for|␠for|→1(79%) →3(53%) →3(58%)|␠for␠for
6|␠I␠had|␠|␠life|␠life|→1(79%) →3(53%) →3(60%)|␠␠life

### 8502 跨度 2 

合并 ␠that␠the␠I␠the␠was␠the␠the␠the␠church␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠I|␠that|␠the|␠|→1(60%) →3(77%) →3(77%)|␠that␠the
2|␠had␠to|␠I|␠the|␠|→1(60%) →3(78%) →3(78%)|␠I␠the
3|␠leave.|␠was|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠was␠the
4|␠I␠was|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠told␠that|␠church|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠church␠the
6|␠I␠had|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠that␠that␠that␠that␠was␠that␠that␠that␠that␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠I␠had␠to|␠that|␠that|␠that|→1(86%) →3(70%) →2(54%)|␠that␠that␠that␠that
2|␠leave.␠I␠was|␠was|␠that|␠that|→1(86%) →3(70%) →2(54%)|␠was␠that␠that␠that
3|␠told␠that␠I␠had|␠that|␠that|␠that|→1(86%) →3(70%) →2(55%)|␠that␠that␠that␠that

### 8502 跨度 4 

合并 ␠that␠that␠that␠that␠was␠was␠I␠the␠that␠was␠was␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠I␠had␠to|␠that|␠that|␠that|→1(81%) →3(74%) →3(76%)|␠that␠that␠that␠that
2|␠leave.␠I␠was|␠was|␠was|␠the|→1(81%) →3(72%) →3(75%)|␠was␠was␠I␠the
3|␠told␠that␠I␠had|␠that|␠was|␠to|→1(81%) →3(73%) →3(70%)|␠that␠was␠was␠to

## 33 GUM_textbook_history-29 

输入 Most important for our knowledge of these peoples, they created the only known written language in the Western 

原生 ␠world,␠and␠they␠are␠the␠only␠people␠to␠have␠written␠down 

语料原文 ␠Hemisphere;␠researchers␠have␠made␠much␠progress␠in␠interpreting␠the␠inscriptions

### 8501 跨度 2 

合并 ␠world␠and␠(␠they␠are␠the␠only␠only␠people␠people␠to␠who 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠world,|␠world|␠and|.|→1(79%) →3(53%) →3(64%)|␠world␠and
2|␠and␠they|␠(|␠the|␠we|→1(79%) →3(53%) →3(56%)|␠(␠they
3|␠are␠the|␠are|␠the|␠the|→1(79%) →3(53%) →3(59%)|␠are␠the
4|␠only␠people|␠only|␠of|␠only|→1(79%) →3(53%) →3(59%)|␠only␠only
5|␠to␠have|␠people|␠people|␠people|→1(79%) →3(53%) →3(59%)|␠people␠people
6|␠written␠down|␠to|␠who|␠who|→1(79%) →3(53%) →3(57%)|␠to␠who

### 8502 跨度 2 

合并 ␠world␠and,␠the␠most␠the␠ancient␠that␠time␠the␠known␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠world,|␠world|␠and|␠and|→1(60%) →3(72%) →3(71%)|␠world␠and
2|␠and␠they|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
3|␠are␠the|␠most|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠most␠the
4|␠only␠people|␠ancient|␠that|␠of|→1(60%) →3(77%) →3(76%)|␠ancient␠that
5|␠to␠have|␠time|␠the|␠|→1(60%) →3(77%) →3(77%)|␠time␠the
6|␠written␠down|␠known|␠the|␠|→1(60%) →3(78%) →3(78%)|␠known␠the

### 8501 跨度 4 

合并 ␠world␠of␠His␠his.␠is␠is␠The␠The␠is␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠world,␠and␠they|␠world|␠of|␠his|→1(86%) →3(63%) →3(52%)|␠world␠of␠His␠his
2|␠are␠the␠only␠people|.|␠is|␠The|→1(86%) →3(69%) →2(55%)|.␠is␠is␠The
3|␠to␠have␠written␠down|␠The|␠is|␠the|→1(86%) →3(70%) →2(56%)|␠The␠is␠the␠the

### 8502 跨度 4 

合并 ␠world.␠In␠world␠history.↵␠history.↵.↵... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠world,␠and␠they|␠world|.|␠world|→1(80%) →3(58%) →3(59%)|␠world.␠In␠world
2|␠are␠the␠only␠people|␠history|.↵|.↵|→1(81%) →3(71%) →3(63%)|␠history.↵␠history.↵
3|␠to␠have␠written␠down|.↵|.|.|→1(81%) →3(72%) →3(67%)|.↵...

## 34 GUM_textbook_history-63 

输入 When counting the top platform, the total number of stairs is three 

原生 ␠times␠the␠number␠of␠steps␠in␠the␠staircase.␠If␠the␠total 

语料原文 ␠hundred␠and␠sixty-five,␠the␠number␠of␠days␠in␠a␠year

### 8501 跨度 2 

合并 ␠times␠times␠the␠greater␠number␠number␠of␠what␠the␠the␠number␠number 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠times␠the|␠times|␠times|␠times|→1(79%) →3(53%) →3(63%)|␠times␠times
2|␠number␠of|␠the|'s|␠greater|→1(79%) →3(53%) →3(62%)|␠the␠greater
3|␠steps␠in|␠number|␠number|␠number|→1(79%) →3(53%) →3(61%)|␠number␠number
4|␠the␠staircase|␠of|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠of␠what
5|.␠If|␠the|␠the|␠the|→1(79%) →3(53%) →3(60%)|␠the␠the
6|␠the␠total|␠number|␠number|␠number|→1(79%) →3(53%) →3(67%)|␠number␠number

### 8502 跨度 2 

合并 ␠times␠more␠than␠the␠the␠the␠number␠that␠of␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠times␠the|␠times|␠more|␠|→1(60%) →3(78%) →3(78%)|␠times␠more
2|␠number␠of|␠than|␠the|␠|→1(60%) →3(78%) →3(78%)|␠than␠the
3|␠steps␠in|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠the␠staircase|␠number|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠number␠that
5|.␠If|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠the
6|␠the␠total|␠the|␠the|␠in|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠times␠times␠times␠times␠the␠the␠the␠the␠number␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠times␠the␠number␠of|␠times|␠times|␠times|→1(85%) →3(71%) →2(56%)|␠times␠times␠times␠times
2|␠steps␠in␠the␠staircase|␠the|␠the|␠the|→1(86%) →3(71%) →2(56%)|␠the␠the␠the␠the
3|.␠If␠the␠total|␠number|␠the|␠the|→1(86%) →3(70%) →2(55%)|␠number␠the␠the␠the

### 8502 跨度 4 

合并 ␠times.␠more␠more␠than␠than␠than1␠the22␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠times␠the␠number␠of|␠times|.|␠more|→1(81%) →3(77%) →3(59%)|␠times.␠more␠more
2|␠steps␠in␠the␠staircase|␠than|␠than|1|→1(81%) →3(72%) →3(63%)|␠than␠than␠than1
3|.␠If␠the␠total|␠the|2|␠the|→1(81%) →3(74%) →3(74%)|␠the22␠the

## 35 GUM_academic_huh-38 

输入 In some languages the interjection, or an item similar to it, was also 

原生 ␠used␠as␠a␠verb.␠For␠example,␠in␠the␠English␠language 

语料原文 ␠found␠in␠other␠sequential␠environments,␠for␠instance␠to␠mark␠surprise␠or

### 8501 跨度 2 

合并 ␠used␠used␠as␠a␠verb␠to,␠what␠to␠to␠a␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠used␠as|␠used|␠the|␠used|→1(79%) →3(52%) →3(56%)|␠used␠used
2|␠a␠verb|␠as|␠a|␠a|→1(79%) →3(53%) →3(56%)|␠as␠a
3|.␠For|␠verb|␠to|␠way|→1(79%) →3(53%) →3(60%)|␠verb␠to
4|␠example,|,|␠what|␠a|→1(79%) →3(53%) →3(57%)|,␠what
5|␠in␠the|␠to|␠to|␠to|→1(79%) →3(52%) →3(56%)|␠to␠to
6|␠English␠language|␠a|␠a|␠a|→1(79%) →3(52%) →3(58%)|␠a␠a

### 8502 跨度 2 

合并 ␠used␠a␠in␠the␠express␠the␠end␠to␠the␠the␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠used␠as|␠used|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠used␠a
2|␠a␠verb|␠in|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠in␠the
3|.␠For|␠express|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠express␠the
4|␠example,|␠end|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠end␠to
5|␠in␠the|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
6|␠English␠language|␠to|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠to␠the

### 8501 跨度 4 

合并 ␠used␠to␠the␠the␠to␠the␠the␠the␠place␠to␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠used␠as␠a␠verb|␠used|␠to|␠the|→1(86%) →3(68%) →2(56%)|␠used␠to␠the␠the
2|.␠For␠example,|␠to|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠to␠the␠the␠the
3|␠in␠the␠English␠language|␠place|␠to|␠the|→1(85%) →3(68%) →2(55%)|␠place␠to␠to␠the

### 8502 跨度 4 

合并 ␠used,␠the␠the␠to,␠to␠to␠indicate,,. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠used␠as␠a␠verb|␠used|,|␠the|→1(81%) →3(74%) →3(66%)|␠used,␠the␠the
2|.␠For␠example,|␠to|,|␠to|→1(81%) →3(73%) →3(66%)|␠to,␠to␠to
3|␠in␠the␠English␠language|␠indicate|,|.|→1(81%) →3(73%) →3(70%)|␠indicate,,.

## 36 GUM_news_imprisoned-8 

输入 Paris claims she was first sent to the ship aged eighteen for 

原生 ␠a␠medical␠examination.␠She␠was␠then␠sent␠to␠the␠ship␠again 

语料原文 ␠two␠weeks␠as␠a␠teenager␠but␠ended␠up␠spending␠twelve␠years␠there

### 8501 跨度 2 

合并 ␠a␠work␠purpose.␠She␠was␠sent␠to␠the␠work␠ship␠ship 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠medical|␠a|'s|␠work|→1(79%) →3(52%) →3(65%)|␠a␠work
2|␠examination.|␠purpose|.|.|→1(79%) →3(53%) →3(61%)|␠purpose.
3|␠She␠was|␠She|␠was|␠was|→1(79%) →3(53%) →3(56%)|␠She␠was
4|␠then␠sent|␠sent|␠to|␠to|→1(79%) →3(53%) →3(57%)|␠sent␠to
5|␠to␠the|␠the|␠the|␠work|→1(79%) →3(53%) →3(60%)|␠the␠work
6|␠ship␠again|␠ship|␠ship|␠ship|→1(79%) →3(53%) →3(61%)|␠ship␠ship

### 8502 跨度 2 

合并 ␠a␠a␠␠that␠the␠the␠ship␠to␠␠␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠medical|␠a|␠the|␠|→1(60%) →3(77%) →3(77%)|␠a␠a
2|␠examination.|␠|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠␠that
3|␠She␠was|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠then␠sent|␠ship|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠ship␠to
5|␠to␠the|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠
6|␠ship␠again|␠to|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠to␠the

### 8501 跨度 4 

合并 ␠a␠work␠work␠The␠ship␠that␠the␠the␠was␠the␠the␠she 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠medical␠examination.|␠a|␠work|␠The|→1(86%) →3(70%) →2(51%)|␠a␠work␠work␠The
2|␠She␠was␠then␠sent|␠ship|␠that|␠the|→1(86%) →3(70%) →2(54%)|␠ship␠that␠the␠the
3|␠to␠the␠ship␠again|␠was|␠the|␠she|→1(86%) →3(70%) →2(55%)|␠was␠the␠the␠she

### 8502 跨度 4 

合并 ␠a,,␠and␠she111␠was,␠a␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠medical␠examination.|␠a|,|␠and|→1(81%) →3(72%) →3(60%)|␠a,,␠and
2|␠She␠was␠then␠sent|␠she|1|1|→1(81%) →3(72%) →3(71%)|␠she111
3|␠to␠the␠ship␠again|␠was|,|␠a|→1(81%) →3(72%) →3(75%)|␠was,␠a␠a

## 37 GUM_textbook_anthropology-6 

输入 Then, as the class erupts in protest, the instructor 

原生 ,␠who␠is␠a␠man,␠says,␠"I'm␠sorry 

语料原文 ␠calmly␠blinks␠one␠eye,␠leaving␠the␠other␠eye␠open.

### 8501 跨度 2 

合并 ,␠steps␠back␠back␠to␠down␠the␠the␠board␠front,␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who|,|␠the|␠steps|→1(79%) →3(53%) →3(59%)|,␠steps
2|␠is␠a|␠back|␠back|␠back|→1(79%) →3(53%) →3(60%)|␠back␠back
3|␠man,|␠to|␠down|␠down|→1(79%) →3(53%) →3(57%)|␠to␠down
4|␠says,|␠the|␠the|␠the|→1(79%) →3(53%) →3(60%)|␠the␠the
5|␠"I|␠board|␠back|␠podium|→1(79%) →3(53%) →3(69%)|␠board␠front
6|'m␠sorry|,|␠what|␠I|→1(79%) →3(53%) →3(57%)|,␠what

### 8502 跨度 2 

合并 ,␠␠"␠the␠␠that␠the␠the␠␠that␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who|,|␠the|␠|→1(60%) →3(77%) →3(76%)|,␠
2|␠is␠a|␠"|␠the|␠|→1(60%) →3(78%) →3(78%)|␠"␠the
3|␠man,|␠|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠␠that
4|␠says,|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
5|␠"I|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠that
6|'m␠sorry|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ,␠the␠steps␠steps␠to␠the␠the␠the␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who␠is␠a|,|␠the|␠steps|→1(86%) →3(69%) →2(56%)|,␠the␠steps␠steps
2|␠man,␠says,|␠to|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠to␠the␠the␠the
3|␠"I'm␠sorry|␠the|␠the|␠the|→1(85%) →3(67%) →2(53%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ,,,␠of␠the␠the␠to␠to␠class,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who␠is␠a|,|,|␠of|→1(81%) →3(75%) →3(78%)|,,,␠of
2|␠man,␠says,|␠the|␠the|␠to|→1(81%) →3(72%) →3(65%)|␠the␠the␠to␠to
3|␠"I'm␠sorry|␠class|,|␠the|→1(81%) →3(71%) →3(60%)|␠class,␠the␠the

## 38 GUM_textbook_alamo-15 

输入 Nearly all are in the eastern portion of the state, one factor 

原生 ␠being␠the␠proximity␠to␠the␠Atlantic␠Ocean.␠The␠Atlantic␠Ocean␠is 

语料原文 ␠that␠led␠to␠war␠with␠Mexico␠in␠1846

### 8501 跨度 2 

合并 ␠being␠being␠the␠proximity␠to␠the␠and␠the␠city␠population␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠being␠the|␠being|␠being|␠being|→1(79%) →3(53%) →3(57%)|␠being␠being
2|␠proximity␠to|␠the|␠population|␠proximity|→1(79%) →3(52%) →3(58%)|␠the␠proximity
3|␠the␠Atlantic|␠to|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠to␠the
4|␠Ocean.|␠and|␠the|␠major|→1(79%) →3(53%) →3(58%)|␠and␠the
5|␠The␠Atlantic|␠city|␠population|␠population|→1(79%) →3(53%) →3(63%)|␠city␠population
6|␠Ocean␠is|␠of|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠of␠the

### 8502 跨度 2 

合并 ␠being␠the␠the␠that␠the␠the␠state␠of␠is␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠being␠the|␠being|␠the|␠|→1(60%) →3(78%) →3(78%)|␠being␠the
2|␠proximity␠to|␠the|␠that|␠that|→1(60%) →3(78%) →3(78%)|␠the␠that
3|␠the␠Atlantic|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
4|␠Ocean.|␠state|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠state␠of
5|␠The␠Atlantic|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
6|␠Ocean␠is|␠the|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠being␠the␠that␠that␠the␠that␠of␠the␠state␠is␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠being␠the␠proximity␠to|␠being|␠the|␠that|→1(86%) →3(72%) →2(55%)|␠being␠the␠that␠that
2|␠the␠Atlantic␠Ocean.|␠the|␠that|␠the|→1(86%) →3(70%) →2(55%)|␠the␠that␠of␠the
3|␠The␠Atlantic␠Ocean␠is|␠state|␠is|␠the|→1(85%) →3(70%) →2(55%)|␠state␠is␠the␠the

### 8502 跨度 4 

合并 ␠being␠is␠is␠to␠the,,␠to␠the,,␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠being␠the␠proximity␠to|␠being|␠is|␠to|→1(81%) →3(72%) →3(60%)|␠being␠is␠is␠to
2|␠the␠Atlantic␠Ocean.|␠the|,|␠to|→1(81%) →3(71%) →3(59%)|␠the,,␠to
3|␠The␠Atlantic␠Ocean␠is|␠the|,|␠the|→1(81%) →3(71%) →3(59%)|␠the,,␠the

## 39 GUM_speech_data-14 

输入 We manufacture low-cost, high-precision sensors for them, but we also 

原生 ␠have␠a␠large␠number␠of␠customers␠who␠need␠to␠purchase␠these␠sensors 

语料原文 ␠see␠this␠as␠a␠map␠of␠digital␠gap␠in␠Taiwan,␠a

### 8501 跨度 2 

合并 ␠have␠our␠a␠high␠precision-␠and␠and␠high␠high-- 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠have␠a|␠have|␠our|␠ourselves|→1(79%) →3(53%) →3(64%)|␠have␠our
2|␠large␠number|␠a|␠high|␠high|→1(79%) →3(53%) →3(60%)|␠a␠high
3|␠of␠customers|␠precision|-|-|→1(79%) →3(53%) →3(61%)|␠precision-
4|␠who␠need|␠and|␠and|␠and|→1(79%) →3(55%) →3(57%)|␠and␠and
5|␠to␠purchase|␠high|␠high|␠high|→1(79%) →3(53%) →3(58%)|␠high␠high
6|␠these␠sensors|-|-|-|→1(79%) →3(53%) →3(57%)|--

### 8502 跨度 2 

合并 ␠have␠the␠the␠to␠make␠the␠high␠the␠high␠and␠precision␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠have␠a|␠have|␠the|␠to|→1(60%) →3(77%) →3(76%)|␠have␠the
2|␠large␠number|␠the|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠the␠to
3|␠of␠customers|␠make|␠the|␠|→1(60%) →3(78%) →3(77%)|␠make␠the
4|␠who␠need|␠high|␠the|␠|→1(60%) →3(77%) →3(76%)|␠high␠the
5|␠to␠purchase|␠high|␠that|␠|→1(60%) →3(77%) →3(76%)|␠high␠and
6|␠these␠sensors|␠precision|␠the|␠|→1(60%) →3(78%) →3(76%)|␠precision␠the

### 8501 跨度 4 

合并 ␠have␠the␠that␠that␠capability␠to␠to␠the␠to␠the,␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠have␠a␠large␠number|␠have|␠the|␠that|→1(86%) →3(69%) →2(56%)|␠have␠the␠that␠that
2|␠of␠customers␠who␠need|␠capability|␠to|␠the|→1(86%) →3(69%) →2(54%)|␠capability␠to␠to␠the
3|␠to␠purchase␠these␠sensors|␠to|␠the|␠that|→1(86%) →3(71%) →2(55%)|␠to␠the,␠that

### 8502 跨度 4 

合并 ␠have␠a␠a␠the␠high␠to␠to␠the␠the.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠have␠a␠large␠number|␠have|␠a|␠the|→1(80%) →3(73%) →3(75%)|␠have␠a␠a␠the
2|␠of␠customers␠who␠need|␠high|␠to|␠the|→1(80%) →3(74%) →3(59%)|␠high␠to␠to␠the
3|␠to␠purchase␠these␠sensors|␠the|.|␠the|→1(81%) →3(74%) →3(59%)|␠the.␠the␠the

## 40 GUM_textbook_alamo-35 

输入 Lawyer and soldier William B. Travis and a small force 

原生 ␠of␠volunteers␠were␠sent␠to␠the␠area␠to␠help␠the␠settlers␠of 

语料原文 ␠marched␠on␠Anahuac␠in␠June,␠and␠the␠fort␠surrendered

### 8501 跨度 2 

合并 ␠of␠led␠␠American␠in␠in␠the␠pursuit␠of␠of␠the's 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠volunteers|␠of|␠the|␠he|→1(79%) →3(53%) →3(59%)|␠of␠led
2|␠were␠sent|␠|␠|␠Texas|→1(79%) →3(53%) →3(61%)|␠␠American
3|␠to␠the|␠in|␠in|␠in|→1(79%) →3(53%) →3(62%)|␠in␠in
4|␠area␠to|␠the|'s|␠pursuit|→1(79%) →3(52%) →3(61%)|␠the␠pursuit
5|␠help␠the|␠of|␠of|␠of|→1(79%) →3(53%) →3(58%)|␠of␠of
6|␠settlers␠of|␠the|'s|␠Mexican|→1(79%) →3(52%) →3(59%)|␠the's

### 8502 跨度 2 

合并 ␠of␠␠␠of␠␠1␠to␠␠␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠volunteers|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠
2|␠were␠sent|␠|␠about|␠of|→1(60%) →3(77%) →3(77%)|␠␠of
3|␠to␠the|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠
4|␠area␠to|1|␠that|␠to|→1(60%) →3(78%) →3(78%)|1␠to
5|␠help␠the|␠|␠the|␠|→1(60%) →3(77%) →3(78%)|␠␠
6|␠settlers␠of|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠of␠that␠of␠of␠the␠of␠of␠of␠the␠of␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠volunteers␠were␠sent|␠of|␠that|␠of|→1(86%) →3(70%) →2(54%)|␠of␠that␠of␠of
2|␠to␠the␠area␠to|␠the|␠of|␠of|→1(86%) →3(70%) →3(49%)|␠the␠of␠of␠of
3|␠help␠the␠settlers␠of|␠the|␠of|␠of|→1(86%) →3(71%) →2(49%)|␠the␠of␠of␠of

### 8502 跨度 4 

合并 ␠of␠known␠of␠of␠the␠of␠of␠of␠the␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠volunteers␠were␠sent|␠of|␠known|␠of|→1(81%) →3(71%) →3(75%)|␠of␠known␠of␠of
2|␠to␠the␠area␠to|␠the|␠of|␠of|→1(81%) →3(70%) →3(63%)|␠the␠of␠of␠of
3|␠help␠the␠settlers␠of|␠the|␠of|␠the|→1(81%) →3(70%) →3(61%)|␠the␠of␠of␠the

## 41 GUM_textbook_anthropology-55 

输入 But perhaps more importantly, both the standardized action of winking and the 

原生 ␠associated␠emotional␠response␠are␠not␠necessarily␠linked␠to␠the␠same␠brain␠region 

语料原文 ␠assumed␠meaning␠of␠this␠action␠are␠commonly␠known␠among␠members␠of␠a

### 8501 跨度 2 

合并 ␠associated␠associated␠emotional␠and␠affect␠and␠(␠of␠the.␠w␠person 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠associated␠emotional|␠associated|␠in|␠associated|→1(78%) →3(52%) →3(57%)|␠associated␠associated
2|␠response␠are|␠emotional|␠and|␠emotional|→1(78%) →3(52%) →3(57%)|␠emotional␠and
3|␠not␠necessarily|␠affect|␠and|.|→1(78%) →3(52%) →3(57%)|␠affect␠and
4|␠linked␠to|␠(|␠of|␠of|→1(79%) →3(52%) →3(55%)|␠(␠of
5|␠the␠same|␠the|.|.|→1(79%) →3(52%) →3(55%)|␠the.
6|␠brain␠region|␠w|␠person|␠person|→1(79%) →3(52%) →3(56%)|␠w␠person

### 8502 跨度 2 

合并 ␠associated␠that␠the,␠w␠that␠the␠the␠action␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠associated␠emotional|␠associated|␠that|␠in|→1(60%) →3(77%) →3(77%)|␠associated␠that
2|␠response␠are|␠the|␠the|,|→1(60%) →3(77%) →3(76%)|␠the,
3|␠not␠necessarily|␠w|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠w␠that
4|␠linked␠to|␠the|␠the|␠|→1(60%) →3(77%) →3(76%)|␠the␠the
5|␠the␠same|␠action|␠that|␠that|→1(60%) →3(78%) →3(78%)|␠action␠that
6|␠brain␠region|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠associated␠that␠in␠its␠meaning␠of␠of␠the␠the␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠associated␠emotional␠response␠are|␠associated|␠that|␠its|→1(83%) →3(60%) →2(53%)|␠associated␠that␠in␠its
2|␠not␠necessarily␠linked␠to|␠meaning|␠of|␠the|→1(84%) →3(63%) →2(55%)|␠meaning␠of␠of␠the
3|␠the␠same␠brain␠region|␠the|␠that|␠that|→1(86%) →3(69%) →2(56%)|␠the␠that␠that␠that

### 8502 跨度 4 

合并 ␠associated,␠the␠the␠social,␠the␠the␠meaning,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠associated␠emotional␠response␠are|␠associated|,|␠the|→1(80%) →3(75%) →3(59%)|␠associated,␠the␠the
2|␠not␠necessarily␠linked␠to|␠social|,|␠the|→1(81%) →3(75%) →3(60%)|␠social,␠the␠the
3|␠the␠same␠brain␠region|␠meaning|,|␠the|→1(81%) →3(75%) →3(60%)|␠meaning,␠the␠the

## 42 GUM_news_flag-7 

输入 The government's Flag Consideration Project has planned a number of conferences and roadshows as part of 

原生 ␠its␠efforts␠to␠promote␠the␠use␠of␠flags␠in␠public␠places. 

语料原文 ␠this␠process,␠with␠the␠first␠meeting␠set␠to␠take␠place␠in

### 8501 跨度 2 

合并 ␠its␠its␠efforts␠efforts␠to␠promoting␠the␠public␠understanding's␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠its␠efforts|␠its|␠its|␠its|→1(79%) →3(53%) →3(63%)|␠its␠its
2|␠to␠promote|␠efforts|␠of|␠efforts|→1(79%) →3(53%) →3(67%)|␠efforts␠efforts
3|␠the␠use|␠to|␠what|␠promoting|→1(79%) →3(53%) →3(57%)|␠to␠promoting
4|␠of␠flags|␠the|␠public|␠public|→1(79%) →3(53%) →3(60%)|␠the␠public
5|␠in␠public|␠understanding|'s|’s|→1(79%) →3(53%) →3(61%)|␠understanding's
6|␠places.|␠of|␠of|␠of|→1(79%) →3(53%) →3(56%)|␠of␠of

### 8502 跨度 2 

合并 ␠its␠its␠annual␠that␠the␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠its␠efforts|␠its|␠the|␠|→1(60%) →3(77%) →3(78%)|␠its␠its
2|␠to␠promote|␠annual|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠annual␠that
3|␠the␠use|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠of␠flags|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠in␠public|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠places.|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠its␠project␠its␠its␠goal␠to␠the␠the␠increase␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠its␠efforts␠to␠promote|␠its|␠project|␠its|→1(86%) →3(78%) →2(55%)|␠its␠project␠its␠its
2|␠the␠use␠of␠flags|␠goal|␠to|␠the|→1(86%) →3(73%) →2(56%)|␠goal␠to␠the␠the
3|␠in␠public␠places.|␠increase|␠the|␠the|→1(86%) →3(71%) →2(55%)|␠increase␠the␠the␠the

### 8502 跨度 4 

合并 ␠its,,␠to␠efforts␠in␠the␠the␠to␠to␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠its␠efforts␠to␠promote|␠its|,|␠to|→1(81%) →3(73%) →3(59%)|␠its,,␠to
2|␠the␠use␠of␠flags|␠efforts|␠in|␠the|→1(81%) →3(73%) →3(60%)|␠efforts␠in␠the␠the
3|␠in␠public␠places.|␠to|␠to|␠to|→1(81%) →3(74%) →3(59%)|␠to␠to␠to␠to

## 43 GUM_academic_huh-29 

输入 Essentially, this method gives us a natural control over conversational data 

原生 ,␠and␠it␠is␠a␠very␠powerful␠tool␠for␠understanding␠the␠dynamics 

语料原文 ,␠making␠possible␠systematic␠comparison␠across␠languages␠[12],␠[

### 8501 跨度 2 

合并 ,␠what␠can␠the␠do␠it␠to␠what␠do␠it␠is␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and|,|␠what|␠I|→1(79%) →3(53%) →3(57%)|,␠what
2|␠it␠is|␠can|␠it|␠we|→1(79%) →3(53%) →3(56%)|␠can␠the
3|␠a␠very|␠do|␠it|␠able|→1(79%) →3(53%) →3(58%)|␠do␠it
4|␠powerful␠tool|␠to|␠what|␠I|→1(79%) →3(53%) →3(58%)|␠to␠what
5|␠for␠understanding|␠do|␠it|␠it|→1(79%) →3(53%) →3(56%)|␠do␠it
6|␠the␠dynamics|␠is|␠what|␠I|→1(79%) →3(53%) →3(58%)|␠is␠what

### 8502 跨度 2 

合并 ,␠␠so␠the␠we␠the␠can␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and|,|␠the|␠|→1(60%) →3(78%) →3(77%)|,␠
2|␠it␠is|␠so|␠the|␠|→1(60%) →3(78%) →3(78%)|␠so␠the
3|␠a␠very|␠we|␠the|␠|→1(60%) →3(78%) →3(77%)|␠we␠the
4|␠powerful␠tool|␠can|␠the|␠|→1(60%) →3(78%) →3(77%)|␠can␠the
5|␠for␠understanding|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠the␠dynamics|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the

### 8501 跨度 4 

合并 ,␠that␠that␠that␠we␠that␠that␠that␠can␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and␠it␠is|,|␠that|␠that|→1(86%) →3(72%) →2(50%)|,␠that␠that␠that
2|␠a␠very␠powerful␠tool|␠we|␠that|␠that|→1(86%) →3(70%) →2(55%)|␠we␠that␠that␠that
3|␠for␠understanding␠the␠dynamics|␠can|␠that|␠that|→1(86%) →3(69%) →2(56%)|␠can␠that␠that␠that

### 8502 跨度 4 

合并 ,.␠flow␠flow␠and␠the␠to␠to...␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠and␠it␠is|,|.|␠flow|→1(81%) →3(80%) →3(59%)|,.␠flow␠flow
2|␠a␠very␠powerful␠tool|␠and|␠the|␠to|→1(81%) →3(74%) →3(60%)|␠and␠the␠to␠to
3|␠for␠understanding␠the␠dynamics|.|.|␠the|→1(81%) →3(74%) →3(60%)|...␠the

## 44 GUM_speech_data-11 

输入 If the environmental agency group reports one number and your neighbors report another number, of course, you 

原生 ␠can't␠tell␠which␠number␠is␠correct.␠However,␠if␠you 

语料原文 're␠going␠to␠trust␠the␠one␠that␠you␠participated␠yourself,␠even

### 8501 跨度 2 

合并 ␠can␠yourself␠report␠it.␠what␠number␠number␠is␠the?␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can't|␠can|␠too|␠yourself|→1(79%) →3(52%) →3(61%)|␠can␠yourself
2|␠tell␠which|␠report|␠it|␠confidently|→1(79%) →3(54%) →3(62%)|␠report␠it
3|␠number␠is|.|␠what|␠your|→1(79%) →3(53%) →3(56%)|.␠what
4|␠correct.|␠number|␠number|␠number|→1(79%) →3(53%) →3(57%)|␠number␠number
5|␠However,|␠is|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠is␠the
6|␠if␠you|?|␠the|␠I|→1(79%) →3(53%) →3(56%)|?␠the

### 8502 跨度 2 

合并 ␠can␠the␠only␠the␠report␠that␠one␠␠number␠that␠you␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can't|␠can|␠the|␠and|→1(59%) →3(77%) →3(76%)|␠can␠the
2|␠tell␠which|␠only|␠the|␠|→1(60%) →3(78%) →3(77%)|␠only␠the
3|␠number␠is|␠report|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠report␠that
4|␠correct.|␠one|␠the|␠|→1(60%) →3(78%) →3(78%)|␠one␠
5|␠However,|␠number|␠that|␠|→1(60%) →3(78%) →3(78%)|␠number␠that
6|␠if␠you|␠you|␠the|␠|→1(60%) →3(78%) →3(78%)|␠you␠the

### 8501 跨度 4 

合并 ␠can␠the␠and␠and␠report␠that␠that␠you␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can't␠tell␠which|␠can|␠the|␠and|→1(85%) →3(69%) →2(56%)|␠can␠the␠and␠and
2|␠number␠is␠correct.|␠report|␠that|␠you|→1(86%) →3(69%) →2(55%)|␠report␠that␠that␠you
3|␠However,␠if␠you|␠the|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠can␠and␠and␠and␠you␠you␠you␠you␠can..␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can't␠tell␠which|␠can|␠and|␠and|→1(80%) →3(71%) →3(73%)|␠can␠and␠and␠and
2|␠number␠is␠correct.|␠you|␠you|␠you|→1(81%) →3(74%) →3(72%)|␠you␠you␠you␠you
3|␠However,␠if␠you|␠can|.|␠the|→1(81%) →3(74%) →3(74%)|␠can..␠the

## 45 GUM_letter_gorbachev-21 

输入 The component of land value that arises from community growth and provision of services is the most 

原生 ␠important␠component␠of␠the␠land␠value.␠This␠component␠is␠known␠as 

语料原文 ␠sensible␠source␠of␠revenue␠for␠financing␠public␠services␠that␠raise␠the␠rental

### 8501 跨度 2 

合并 ␠important.␠land␠one␠development␠development,␠tax␠is␠it␠also␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠important␠component|␠important|.|␠significant|→1(79%) →3(53%) →3(57%)|␠important.
2|␠of␠the|␠land|␠is|␠one|→1(79%) →3(53%) →3(56%)|␠land␠one
3|␠land␠value|␠development|␠development|␠development|→1(79%) →3(53%) →3(57%)|␠development␠development
4|.␠This|,|␠what|␠tax|→1(79%) →3(52%) →3(55%)|,␠tax
5|␠component␠is|␠is|␠it|␠it|→1(79%) →3(53%) →3(57%)|␠is␠it
6|␠known␠as|␠also|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠also␠the

### 8502 跨度 2 

合并 ␠important.␠is␠the␠____␠the.↵.↵A␠the␠land␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠important␠component|␠important|␠that|.|→1(60%) →3(77%) →3(77%)|␠important.
2|␠of␠the|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
3|␠land␠value|␠____|␠the|␠|→1(60%) →3(78%) →3(78%)|␠____␠the
4|.␠This|.↵|␠that|.↵|→1(60%) →3(78%) →3(78%)|.↵.↵
5|␠component␠is|A|␠the|␠of|→1(60%) →3(77%) →3(77%)|A␠the
6|␠known␠as|␠land|␠the|␠|→1(60%) →3(78%) →3(78%)|␠land␠the

### 8501 跨度 4 

合并 ␠important␠that.␠It␠is␠the␠the␠the␠land␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠important␠component␠of␠the|␠important|␠that|␠It|→1(86%) →3(72%) →2(56%)|␠important␠that.␠It
2|␠land␠value.␠This|␠is|␠the|␠the|→1(86%) →3(73%) →2(56%)|␠is␠the␠the␠the
3|␠component␠is␠known␠as|␠land|␠that|␠the|→1(86%) →3(71%) →2(54%)|␠land␠that␠the␠the

### 8502 跨度 4 

合并 ␠important...␠land␠the␠the␠the␠value..␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠important␠component␠of␠the|␠important|.|.|→1(81%) →3(74%) →3(59%)|␠important...
2|␠land␠value.␠This|␠land|␠the|␠the|→1(81%) →3(73%) →3(60%)|␠land␠the␠the␠the
3|␠component␠is␠known␠as|␠value|.|␠the|→1(81%) →3(72%) →3(60%)|␠value..␠the

## 46 GUM_speech_data-8 

输入 When I talk to all the UN-related bodies, many other Asian countries tell me that 

原生 ␠they␠are␠not␠ready␠to␠join␠the␠UN.␠They␠say␠that 

语料原文 ␠they␠won't␠let␠this␠network␠grow␠to␠be␠2,

### 8501 跨度 2 

合并 ␠they␠they␠are␠too␠concerned␠concerned␠about␠about␠the’s␠impact␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠they␠are|␠they|’s|␠they|→1(79%) →3(53%) →3(61%)|␠they␠they
2|␠not␠ready|␠are|␠too|␠very|→1(79%) →3(53%) →3(59%)|␠are␠too
3|␠to␠join|␠concerned|␠to|␠concerned|→1(79%) →3(53%) →3(60%)|␠concerned␠concerned
4|␠the␠UN|␠about|␠what|␠about|→1(79%) →3(53%) →3(58%)|␠about␠about
5|.␠They|␠the|’s|’s|→1(79%) →3(53%) →3(66%)|␠the’s
6|␠say␠that|␠impact|␠of|␠happening|→1(79%) →3(53%) →3(60%)|␠impact␠in

### 8502 跨度 2 

合并 ␠they␠the␠are␠the␠very␠␠most␠in␠the␠␠most␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠they␠are|␠they|␠the|␠|→1(60%) →3(76%) →3(77%)|␠they␠the
2|␠not␠ready|␠are|␠the|␠in|→1(60%) →3(77%) →3(77%)|␠are␠the
3|␠to␠join|␠very|␠the|␠|→1(60%) →3(77%) →3(78%)|␠very␠
4|␠the␠UN|␠most|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠most␠in
5|.␠They|␠the|␠the|␠|→1(60%) →3(77%) →3(78%)|␠the␠
6|␠say␠that|␠most|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠most␠to

### 8501 跨度 4 

合并 ␠they␠they␠they␠they␠are␠they␠they␠they␠they␠they␠they␠they 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠they␠are␠not␠ready|␠they|␠they|␠they|→1(86%) →3(72%) →2(55%)|␠they␠they␠they␠they
2|␠to␠join␠the␠UN|␠are|␠they|␠they|→1(86%) →3(70%) →2(56%)|␠are␠they␠they␠they
3|.␠They␠say␠that|␠they|␠they|␠they|→1(86%) →3(71%) →2(56%)|␠they␠they␠they␠they

### 8502 跨度 4 

合并 ␠they␠is␠is␠to␠not,␠to␠to␠be␠to␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠they␠are␠not␠ready|␠they|␠is|␠to|→1(81%) →3(71%) →3(59%)|␠they␠is␠is␠to
2|␠to␠join␠the␠UN|␠not|,|␠to|→1(81%) →3(70%) →3(60%)|␠not,␠to␠to
3|.␠They␠say␠that|␠be|␠to|␠to|→1(81%) →3(71%) →3(61%)|␠be␠to␠to␠to

## 47 GUM_textbook_history-61 

输入 El Castillo, located at Chichen Itza in the eastern Yuc 

原生 atán␠Peninsula,␠is␠a␠UNESCO␠World␠Heritage␠site.␠It 

语料原文 atán␠peninsula,␠served␠as␠a␠temple␠for␠the␠god␠K

### 8501 跨度 2 

合并 atatánán␠area␠Peninsula,␠Mexico␠was␠the␠first␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|atán|at|at|.|→1(78%) →3(56%) →3(60%)|atat
2|␠Peninsula,|án|án|.|→1(79%) →3(54%) →3(60%)|ánán
3|␠is␠a|␠area|␠area|␠Peninsula|→1(79%) →3(53%) →3(59%)|␠area␠Peninsula
4|␠UNESCO␠World|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠Mexico
5|␠Heritage␠site|␠was|␠the|␠the|→1(79%) →3(53%) →3(60%)|␠was␠the
6|.␠It|␠first|␠of|␠largest|→1(79%) →3(53%) →3(61%)|␠first␠of

### 8502 跨度 2 

合并 atatian␠␠region␠the␠Mexico␠␠state␠the␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|atán|at|atan|at|→1(58%) →3(70%) →3(70%)|atat
2|␠Peninsula,|ian|␠the|␠|→1(59%) →3(76%) →3(76%)|ian␠
3|␠is␠a|␠region|␠the|␠in|→1(60%) →3(77%) →3(77%)|␠region␠the
4|␠UNESCO␠World|␠Mexico|␠the|␠|→1(60%) →3(77%) →3(77%)|␠Mexico␠
5|␠Heritage␠site|␠state|␠the|␠|→1(60%) →3(77%) →3(77%)|␠state␠the
6|.␠It|␠of|␠the|␠|→1(60%) →3(77%) →3(77%)|␠of␠the

### 8501 跨度 4 

合并 at␠at␠at␠at,␠the␠the␠the␠is␠is␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|atán␠Peninsula,|at|␠at|␠at|→1(69%) →3(72%) →3(76%)|at␠at␠at␠at
2|␠is␠a␠UNESCO␠World|,|␠the|␠the|→1(86%) →3(71%) →3(64%)|,␠the␠the␠the
3|␠Heritage␠site.␠It|␠is|␠is|␠the|→1(86%) →3(70%) →2(56%)|␠is␠is␠the␠the

### 8502 跨度 4 

合并 at␠at␠at␠at,,,,␠is␠a␠a␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|atán␠Peninsula,|at|␠at|␠at|→1(80%) →2(49%) →3(58%)|at␠at␠at␠at
2|␠is␠a␠UNESCO␠World|,|,|,|→1(81%) →2(51%) →3(59%)|,,,,
3|␠Heritage␠site.␠It|␠is|␠a|␠a|→1(81%) →3(70%) →3(70%)|␠is␠a␠a␠a

## 48 GUM_textbook_alamo-25 

输入 Settlers continued to stream illegally across the long border; by 18 

原生 60,␠the␠number␠of␠settlers␠had␠increased␠to␠1 

语料原文 35,␠after␠immigration␠resumed,␠there␠were␠twenty␠thousand␠Anglo

### 8501 跨度 2 

合并 67,,␠the’s␠number␠number␠had␠the␠increased␠increased 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|60|6|␠years|7|→1(79%) →3(53%) →3(57%)|67
2|,␠the|,|,|,|→1(79%) →3(53%) →3(58%)|,,
3|␠number␠of|␠the|'s|␠population|→1(79%) →3(52%) →3(65%)|␠the’s
4|␠settlers␠had|␠number|␠|␠number|→1(79%) →3(53%) →3(61%)|␠number␠number
5|␠increased␠to|␠had|␠the|␠had|→1(79%) →3(53%) →3(57%)|␠had␠the
6|␠1|␠increased|␠to|␠risen|→1(79%) →3(53%) →3(59%)|␠increased␠increased

### 8502 跨度 2 

合并 66,,␠␠in␠␠of␠the␠the␠border␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|60|6|␠the|2|→1(60%) →3(77%) →3(78%)|66
2|,␠the|,|␠the|␠|→1(60%) →3(77%) →3(78%)|,,
3|␠number␠of|␠|␠the|␠in|→1(60%) →3(77%) →3(78%)|␠␠in
4|␠settlers␠had|␠|␠that|␠of|→1(60%) →3(76%) →3(77%)|␠␠of
5|␠increased␠to|␠the|␠the|␠of|→1(60%) →3(77%) →3(78%)|␠the␠the
6|␠1|␠border|␠that|␠|→1(60%) →3(77%) →3(77%)|␠border␠that

### 8501 跨度 4 

合并 6th␠of␠the,␠the␠the␠the␠border␠border␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|60,␠the|6|th|␠the|→1(86%) →3(66%) →2(55%)|6th␠of␠the
2|␠number␠of␠settlers␠had|,|␠the|␠the|→1(86%) →3(72%) →2(56%)|,␠the␠the␠the
3|␠increased␠to␠1|␠border|␠border|␠the|→1(86%) →3(73%) →3(49%)|␠border␠border␠the␠the

### 8502 跨度 4 

合并 6thth,␠the,␠the␠the,,,␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|60,␠the|6|th|,|→1(81%) →3(73%) →3(61%)|6thth,
2|␠number␠of␠settlers␠had|␠the|,|␠the|→1(81%) →3(72%) →3(60%)|␠the,␠the␠the
3|␠increased␠to␠1|,|,|␠the|→1(81%) →3(71%) →3(59%)|,,,␠the

## 49 GUM_textbook_anthropology-41 

输入 While a great deal of very important cultural content is deliberately conveyed in these systematic contexts, the greater part of culture is acquired uncon 

原生 sciously.␠The␠unconscious␠is␠the␠part␠of␠the␠mind␠that␠is 

语料原文 sciously␠by␠happenstance—that␠is,␠nobody␠planned␠to␠teach␠it

### 8501 跨度 2 

合并 sciouslysciously␠and␠what␠are␠the␠most␠by␠the.␠␠process 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|sciously.|sciously|sciously|.|→1(78%) →2(49%) →3(55%)|sciouslysciously
2|␠The␠unconscious|␠and|␠what|␠we|→1(79%) →3(53%) →3(56%)|␠and␠what
3|␠is␠the|␠are|␠the|␠the|→1(79%) →3(52%) →3(56%)|␠are␠the
4|␠part␠of|␠most|␠by|␠by|→1(79%) →3(53%) →3(56%)|␠most␠by
5|␠the␠mind|␠the|.|.|→1(79%) →3(53%) →3(56%)|␠the.
6|␠that␠is|␠|␠is|␠we|→1(79%) →3(53%) →3(55%)|␠␠process

### 8502 跨度 2 

合并 sciouslysciously␠through␠␠so␠the␠the␠the␠people␠in␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|sciously.|sciously|sciously|sciously|→1(56%) →3(69%) →3(60%)|sciouslysciously
2|␠The␠unconscious|␠through|␠the|␠|→1(60%) →3(78%) →3(78%)|␠through␠
3|␠is␠the|␠so|␠the|␠by|→1(60%) →3(78%) →3(78%)|␠so␠the
4|␠part␠of|␠the|␠the|␠and|→1(60%) →3(78%) →3(77%)|␠the␠the
5|␠the␠mind|␠people|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠people␠in
6|␠that␠is|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 sciouslysciouslysciouslysciouslythrough␠and␠andthrough␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|sciously.␠The␠unconscious|sciously|sciously|sciously|→1(84%) →3(69%) →3(54%)|sciouslysciouslysciouslysciously
2|␠is␠the␠part␠of|through|␠and|through|→1(86%) →3(71%) →3(62%)|through␠and␠andthrough
3|␠the␠mind␠that␠is|␠the|␠the|␠the|→1(86%) →3(68%) →2(54%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 sciouslysciouslysciouslysciously␠through␠through␠through␠through␠the,␠and␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|sciously.␠The␠unconscious|sciously|sciously|sciously|→1(72%) →3(78%) →3(59%)|sciouslysciouslysciouslysciously
2|␠is␠the␠part␠of|␠through|␠through|␠through|→1(81%) →3(74%) →3(79%)|␠through␠through␠through␠through
3|␠the␠mind␠that␠is|␠the|,|␠the|→1(81%) →3(75%) →3(62%)|␠the,␠and␠the

## 50 GUM_letter_gorbachev-9 

输入 But there is a danger that you will adopt features of our 

原生 ␠products␠that␠are␠not␠compatible␠with␠your␠own␠systems.␠This␠could 

语料原文 ␠economies␠that␠keep␠us␠from␠being␠as␠prosperous␠as␠we␠might␠be

### 8501 跨度 2 

合并 ␠products.␠which␠use␠are␠you␠not␠not␠have.␠the␠knowledge 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠products␠that|␠products|␠of|.|→1(79%) →3(53%) →3(64%)|␠products.
2|␠are␠not|␠which|␠which|␠we|→1(79%) →3(53%) →3(56%)|␠which␠use
3|␠compatible␠with|␠are|␠you|␠you|→1(79%) →3(53%) →3(57%)|␠are␠you
4|␠your␠own|␠not|␠to|␠yourself|→1(79%) →3(53%) →3(56%)|␠not␠not
5|␠systems.|␠have|␠the|.|→1(79%) →3(53%) →3(56%)|␠have.
6|␠This␠could|␠the|␠in|␠knowledge|→1(79%) →3(53%) →3(54%)|␠the␠knowledge

### 8502 跨度 2 

合并 ␠products␠that␠which␠the␠are␠the␠not␠in␠the␠to␠best␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠products␠that|␠products|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠products␠that
2|␠are␠not|␠which|␠the|␠|→1(60%) →3(78%) →3(78%)|␠which␠the
3|␠compatible␠with|␠are|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠are␠the
4|␠your␠own|␠not|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠not␠in
5|␠systems.|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠to
6|␠This␠could|␠best|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠best␠that

### 8501 跨度 4 

合并 ␠products␠that␠that␠that␠are␠that␠that␠that␠are␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠products␠that␠are␠not|␠products|␠that|␠that|→1(85%) →3(71%) →2(52%)|␠products␠that␠that␠that
2|␠compatible␠with␠your␠own|␠are|␠that|␠that|→1(86%) →3(72%) →2(56%)|␠are␠that␠that␠that
3|␠systems.␠This␠could|␠are|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠are␠that␠that␠that

### 8502 跨度 4 

合并 ␠products,,␠the␠and,,,␠services,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠products␠that␠are␠not|␠products|,|␠the|→1(81%) →3(72%) →3(59%)|␠products,,␠the
2|␠compatible␠with␠your␠own|␠and|,|,|→1(81%) →3(73%) →3(60%)|␠and,,,
3|␠systems.␠This␠could|␠services|,|␠the|→1(81%) →3(73%) →3(60%)|␠services,␠the␠the

## 51 GUM_academic_huh-39 

输入 Such alternative (and probably derived) uses provide insight in possible paths of semantic change 

原生 .␠For␠example,␠the␠use␠of␠the␠word␠"butter 

语料原文 ,␠but␠we␠exclude␠them␠here␠to␠make␠sure␠we␠are␠comparing

### 8501 跨度 2 

合并 .␠I␠I␠the␠use␠following␠the␠the␠"␠sentence␠"␠I 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠For|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠I
2|␠example,|␠I|␠the|␠the|→1(79%) →3(53%) →3(55%)|␠I␠the
3|␠the␠use|␠use|␠of|␠above|→1(79%) →3(53%) →3(56%)|␠use␠following
4|␠of␠the|␠the|␠the|␠example|→1(79%) →3(53%) →3(56%)|␠the␠the
5|␠word␠"|␠"|␠sentence|␠sentence|→1(79%) →3(53%) →3(56%)|␠"␠sentence
6|butter|␠"|␠the|␠I|→1(79%) →3(53%) →3(56%)|␠"␠I

### 8502 跨度 2 

合并 .␠␠␠the␠example␠the␠"␠the␠"␠of␠"␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠For|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠
2|␠example,|␠|␠the|␠for|→1(60%) →3(78%) →3(78%)|␠␠the
3|␠the␠use|␠example|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠example␠the
4|␠of␠the|␠"|␠the|␠|→1(60%) →3(78%) →3(78%)|␠"␠the
5|␠word␠"|␠"|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠"␠of
6|butter|␠"|␠the|␠|→1(60%) →3(78%) →3(78%)|␠"␠the

### 8501 跨度 4 

合并 .␠the␠that␠that␠(␠the␠the␠the␠that␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠For␠example,|.|␠the|␠that|→1(86%) →3(74%) →3(53%)|.␠the␠that␠that
2|␠the␠use␠of␠the|␠(|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠(␠the␠the␠the
3|␠word␠"butter|␠that|␠that|␠that|→1(86%) →3(70%) →2(56%)|␠that␠that␠that␠that

### 8502 跨度 4 

合并 .:↵↵:↵↵.1:..1... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠For␠example,|.|:↵↵|.|→1(81%) →3(78%) →3(60%)|.:↵↵:↵↵.
2|␠the␠use␠of␠the|1|:|.|→1(81%) →3(75%) →3(64%)|1:..
3|␠word␠"butter|1|.|.|→1(81%) →3(74%) →3(60%)|1...

## 52 GUM_news_imprisoned-15 

输入 She also claims that in 1997 and 19 

原生 98,␠the␠number␠of␠people␠who␠died␠from␠AIDS-related 

语料原文 98,␠she␠was␠tasked␠with␠removal␠of␠asbestos␠from␠the

### 8501 跨度 2 

合并 99,,␠she␠was␠was␠the␠in␠president␠the␠South 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|98|9|9|9|→1(79%) →3(53%) →3(56%)|99
2|,␠the|,|,|␠she|→1(79%) →3(53%) →3(61%)|,,
3|␠number␠of|␠she|␠was|␠she|→1(79%) →3(53%) →3(62%)|␠she␠was
4|␠people␠who|␠was|␠the|␠herself|→1(79%) →3(53%) →3(58%)|␠was␠the
5|␠died␠from|␠in|␠in|␠president|→1(79%) →3(53%) →3(60%)|␠in␠president
6|␠AIDS-related|␠the|,|␠charge|→1(79%) →3(53%) →3(59%)|␠the␠South

### 8502 跨度 2 

合并 99,␠the␠the␠the␠␠that␠the␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|98|9|9|9|→1(60%) →3(77%) →3(78%)|99
2|,␠the|,|␠the|␠|→1(60%) →3(77%) →3(77%)|,␠the
3|␠number␠of|␠the|␠the|␠in|→1(60%) →3(77%) →3(77%)|␠the␠the
4|␠people␠who|␠|␠that|␠of|→1(60%) →3(77%) →3(77%)|␠␠that
5|␠died␠from|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
6|␠AIDS-related|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 99␠of␠the,␠he␠the␠the␠was␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|98,␠the|9|9|␠the|→1(86%) →3(66%) →2(57%)|99␠of␠the
2|␠number␠of␠people␠who|,|␠he|␠the|→1(86%) →3(72%) →2(55%)|,␠he␠the␠the
3|␠died␠from␠AIDS-related|␠was|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠was␠the␠the␠the

### 8502 跨度 4 

合并 99,,8␠she␠she␠the␠was.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|98,␠the|9|9|,|→1(81%) →3(77%) →3(73%)|99,,
2|␠number␠of␠people␠who|8|␠she|␠the|→1(81%) →3(73%) →3(60%)|8␠she␠she␠the
3|␠died␠from␠AIDS-related|␠was|.|␠the|→1(81%) →3(73%) →3(74%)|␠was.␠the␠the

## 53 GUM_textbook_history-28 

输入 They developed a mathematical system, built huge edifices, and devised a calendar that accurately predicted eclipses 

原生 .␠They␠were␠the␠first␠to␠use␠the␠concept␠of␠zero␠and 

语料原文 ␠and␠solstices␠and␠that␠priest-astronomers␠used

### 8501 跨度 2 

合并 .␠what␠was␠was␠the␠they??␠The's␠answer␠was 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠They|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠what
2|␠were␠the|␠was|␠the|␠was|→1(79%) →3(53%) →3(56%)|␠was␠was
3|␠first␠to|␠the|␠was|␠they|→1(79%) →3(53%) →3(57%)|␠the␠they
4|␠use␠the|?|?|?|→1(79%) →3(53%) →3(57%)|??
5|␠concept␠of|␠The|'s|'s|→1(79%) →3(49%) →3(65%)|␠The's
6|␠zero␠and|␠answer|␠was|␠was|→1(79%) →3(53%) →3(58%)|␠answer␠was

### 8502 跨度 2 

合并 .␠␠␠the␠answer␠of␠the␠the␠question␠that␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠They|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠
2|␠were␠the|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
3|␠first␠to|␠answer|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠answer␠of
4|␠use␠the|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠concept␠of|␠question|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠question␠that
6|␠zero␠and|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the

### 8501 跨度 4 

合并 .␠the␠was␠some␠people␠of␠of␠the␠the␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠They␠were␠the|.|␠the|␠some|→1(86%) →3(72%) →3(59%)|.␠the␠was␠some
2|␠first␠to␠use␠the|␠people|␠of|␠the|→1(86%) →3(70%) →2(56%)|␠people␠of␠of␠the
3|␠concept␠of␠zero␠and|␠the|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠the␠that␠that␠that

### 8502 跨度 4 

合并 .␠and␠was␠of␠the␠was.␠to␠the.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠They␠were␠the|.|␠and|␠of|→1(81%) →3(78%) →3(61%)|.␠and␠was␠of
2|␠first␠to␠use␠the|␠the|␠was|␠to|→1(81%) →3(72%) →3(60%)|␠the␠was.␠to
3|␠concept␠of␠zero␠and|␠the|.|␠the|→1(81%) →3(71%) →3(60%)|␠the.␠the␠the

## 54 GUM_textbook_anthropology-9 

输入 In American culture, winking, related to the normal biological 

原生 ␠function␠of␠blinking,␠is␠a␠common␠expression␠of␠affection.␠However 

语料原文 ␠function␠of␠blinking,␠takes␠on␠special␠meaning␠in␠social␠interactions.

### 8501 跨度 2 

合并 ␠function␠function␠of␠the␠eyes␠eyes,␠what␠is␠a␠common␠common 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠function␠of|␠function|␠and|␠function|→1(79%) →3(50%) →3(52%)|␠function␠function
2|␠blinking,|␠of|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠of␠the
3|␠is␠a|␠eyes|␠eyes|␠eyes|→1(79%) →3(52%) →3(57%)|␠eyes␠eyes
4|␠common␠expression|,|␠what|␠communicating|→1(79%) →3(53%) →3(58%)|,␠what
5|␠of␠affection|␠is|␠the|␠a|→1(79%) →3(52%) →3(57%)|␠is␠a
6|.␠However|␠common|␠to|␠common|→1(79%) →3(53%) →3(56%)|␠common␠common

### 8502 跨度 2 

合并 ␠function␠and␠the␠the␠social␠in,␠the␠is␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠function␠of|␠function|␠and|␠and|→1(60%) →3(77%) →3(77%)|␠function␠and
2|␠blinking,|␠the|␠the|,|→1(60%) →3(77%) →3(77%)|␠the␠the
3|␠is␠a|␠social|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠social␠in
4|␠common␠expression|,|␠the|,|→1(60%) →3(77%) →3(77%)|,␠the
5|␠of␠affection|␠is|␠the|␠in|→1(60%) →3(78%) →3(77%)|␠is␠the
6|.␠However|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠function␠of␠and␠and␠the␠the,␠the␠eyes␠eyes␠eyes␠eyes 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠function␠of␠blinking,|␠function|␠of|␠and|→1(83%) →3(52%) →2(52%)|␠function␠of␠and␠and
2|␠is␠a␠common␠expression|␠the|␠the|␠the|→1(86%) →3(68%) →2(55%)|␠the␠the,␠the
3|␠of␠affection.␠However|␠eyes|␠eyes|␠eyes|→1(85%) →3(64%) →2(54%)|␠eyes␠eyes␠eyes␠eyes

### 8502 跨度 4 

合并 ␠function,␠the␠the␠is␠is␠to␠of␠the,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠function␠of␠blinking,|␠function|,|␠the|→1(79%) →3(76%) →3(59%)|␠function,␠the␠the
2|␠is␠a␠common␠expression|␠is|␠is|␠of|→1(81%) →3(74%) →3(60%)|␠is␠is␠to␠of
3|␠of␠affection.␠However|␠the|,|␠to|→1(81%) →3(73%) →3(59%)|␠the,␠to␠to

## 55 GUM_textbook_history-22 

输入 In South America, early civilizations developed along the coast because the high Andes and 

原生 ␠the␠rivers␠provided␠a␠natural␠water␠supply.␠The␠Andes␠are 

语料原文 ␠the␠inhospitable␠Amazon␠Basin␠made␠the␠interior␠of␠the␠continent

### 8501 跨度 2 

合并 ␠the␠valleys␠mountains␠rivers␠provided␠provide␠a␠fertile␠land␠habitat␠for␠ideal 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠rivers|␠the|␠high|␠valleys|→1(79%) →3(53%) →3(59%)|␠the␠valleys
2|␠provided␠a|␠mountains|␠rivers|␠valleys|→1(79%) →3(53%) →3(57%)|␠mountains␠rivers
3|␠natural␠water|␠provided|␠provide|␠provide|→1(79%) →3(53%) →3(56%)|␠provided␠provide
4|␠supply.|␠a|␠fertile|␠fertile|→1(79%) →3(53%) →3(57%)|␠a␠fertile
5|␠The␠And|␠land|␠and|␠habitat|→1(79%) →3(53%) →3(57%)|␠land␠habitat
6|es␠are|␠for|␠what|␠ideal|→1(79%) →3(53%) →3(56%)|␠for␠ideal

### 8502 跨度 2 

合并 ␠the␠the␠rivers␠in␠the␠the␠And␠Andes␠the␠are␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠rivers|␠the|␠the|,|→1(60%) →3(76%) →3(77%)|␠the␠the
2|␠provided␠a|␠rivers|␠that|␠in|→1(60%) →3(77%) →3(78%)|␠rivers␠in
3|␠natural␠water|␠the|␠the|␠and|→1(60%) →3(77%) →3(77%)|␠the␠the
4|␠supply.|␠And|␠And|,|→1(60%) →3(78%) →3(78%)|␠And␠And
5|␠The␠And|es|␠the|␠|→1(60%) →3(77%) →3(77%)|es␠the
6|es␠are|␠are|␠the|␠|→1(60%) →3(78%) →3(78%)|␠are␠the

### 8501 跨度 4 

合并 ␠the␠valleys␠And␠And␠river␠the␠the␠the␠valleys␠And␠And␠And 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠rivers␠provided␠a|␠the|␠valleys|␠And|→1(86%) →3(67%) →3(50%)|␠the␠valleys␠And␠And
2|␠natural␠water␠supply.|␠river|␠the|␠the|→1(86%) →3(69%) →3(54%)|␠river␠the␠the␠the
3|␠The␠Andes␠are|␠valleys|␠And|␠And|→1(86%) →3(70%) →3(51%)|␠valleys␠And␠And␠And

### 8502 跨度 4 

合并 ␠the,,␠the␠rivers,,,␠and␠the,␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠rivers␠provided␠a|␠the|,|␠the|→1(81%) →3(68%) →3(59%)|␠the,,␠the
2|␠natural␠water␠supply.|␠rivers|,|,|→1(81%) →3(72%) →3(59%)|␠rivers,,,
3|␠The␠Andes␠are|␠and|␠the|␠the|→1(81%) →3(72%) →3(59%)|␠and␠the,␠the

## 56 GUM_textbook_anthropology-28 

输入 American cultural anthropologist Clifford Geertz (1973) 

原生 ␠argues␠that␠the␠concept␠of␠"cultural␠relativism"␠is 

语料原文 ␠used␠the␠example␠of␠winking␠to␠illustrate␠two␠important␠aspects␠of

### 8501 跨度 2 

合并 ␠argues␠once␠that␠that␠the␠culture␠is␠"␠a␠is␠a␠system 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠argues␠that|␠argues|␠an|␠once|→1(79%) →3(53%) →3(57%)|␠argues␠once
2|␠the␠concept|␠that|␠that|␠that|→1(79%) →3(53%) →3(57%)|␠that␠that
3|␠of␠"|␠the|,|␠culture|→1(79%) →3(53%) →3(55%)|␠the␠culture
4|cultural|␠is|␠is|␠"|→1(79%) →3(53%) →3(55%)|␠is␠"
5|␠relativism|␠a|␠is|.|→1(79%) →3(53%) →3(55%)|␠a␠is
6|"␠is|␠a|␠to|␠system|→1(79%) →3(53%) →3(54%)|␠a␠system

### 8502 跨度 2 

合并 ␠argues␠the␠that␠that␠the␠the␠"␠in␠the␠is␠human␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠argues␠that|␠argues|␠the|␠|→1(60%) →3(78%) →3(77%)|␠argues␠the
2|␠the␠concept|␠that|␠that|␠that|→1(60%) →3(78%) →3(78%)|␠that␠that
3|␠of␠"|␠the|␠the|,|→1(60%) →3(77%) →3(77%)|␠the␠the
4|cultural|␠"|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠"␠in
5|␠relativism|␠the|␠the|␠of|→1(60%) →3(76%) →3(75%)|␠the␠is
6|"␠is|␠human|␠that|␠to|→1(60%) →3(78%) →3(77%)|␠human␠that

### 8501 跨度 4 

合并 ␠argues␠the␠once␠states␠that␠that␠that␠that␠is␠is␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠argues␠that␠the␠concept|␠argues|␠the|␠states|→1(86%) →3(69%) →2(54%)|␠argues␠the␠once␠states
2|␠of␠"cultural|␠that|␠that|␠that|→1(86%) →3(70%) →2(55%)|␠that␠that␠that␠that
3|␠relativism"␠is|␠is|␠is|␠the|→1(86%) →3(68%) →2(55%)|␠is␠is␠is␠the

### 8502 跨度 4 

合并 ␠argues␠on␠on␠in␠the,,␠to␠",,␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠argues␠that␠the␠concept|␠argues|␠on|␠in|→1(81%) →3(74%) →3(78%)|␠argues␠on␠on␠in
2|␠of␠"cultural|␠the|,|␠to|→1(81%) →3(71%) →3(59%)|␠the,,␠to
3|␠relativism"␠is|␠"|,|␠in|→1(81%) →3(72%) →3(60%)|␠",,␠in

## 57 GUM_textbook_alamo-18 

输入 When empresario Haden Edwards attempted to evict people who had settled his land grant 

原生 ,␠he␠was␠arrested␠and␠charged␠with␠assault␠and␠battery.␠He 

语料原文 ␠before␠he␠gained␠title␠to␠it,␠the␠Mexican␠government␠nullified

### 8501 跨度 2 

合并 ,␠a␠was␠was␠the␠the␠first␠first␠to␠to␠do␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠he|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠a
2|␠was␠arrested|␠was|␠was|␠was|→1(79%) →3(53%) →3(58%)|␠was␠was
3|␠and␠charged|␠the|␠the|␠he|→1(79%) →3(53%) →3(57%)|␠the␠the
4|␠with␠assault|␠first|␠of|␠first|→1(79%) →3(53%) →3(61%)|␠first␠first
5|␠and␠battery|␠to|␠to|␠to|→1(79%) →3(53%) →3(62%)|␠to␠to
6|.␠He|␠do|␠the|␠him|→1(79%) →3(53%) →3(61%)|␠do␠the

### 8502 跨度 2 

合并 ,␠␠he␠the␠␠1␠the␠␠1␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠he|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
2|␠was␠arrested|␠he|␠the|␠in|→1(60%) →3(77%) →3(77%)|␠he␠the
3|␠and␠charged|␠|␠the|␠|→1(60%) →3(77%) →3(76%)|␠␠
4|␠with␠assault|1|␠the|␠of|→1(60%) →3(78%) →3(77%)|1␠the
5|␠and␠battery|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠
6|.␠He|1|␠the|␠of|→1(60%) →3(78%) →3(78%)|1␠of

### 8501 跨度 4 

合并 ,␠the␠the␠some␠he␠he␠of␠he␠had␠the␠the␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠he␠was␠arrested|,|␠the|␠some|→1(86%) →3(74%) →3(52%)|,␠the␠the␠some
2|␠and␠charged␠with␠assault|␠he|␠he|␠he|→1(86%) →3(70%) →3(48%)|␠he␠he␠of␠he
3|␠and␠battery.␠He|␠had|␠the|␠that|→1(86%) →3(69%) →2(56%)|␠had␠the␠the␠that

### 8502 跨度 4 

合并 ,,␠in␠to␠he␠he␠he␠a␠had␠a␠a␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠he␠was␠arrested|,|,|␠to|→1(81%) →3(71%) →3(59%)|,,␠in␠to
2|␠and␠charged␠with␠assault|␠he|␠he|␠a|→1(81%) →3(71%) →3(60%)|␠he␠he␠he␠a
3|␠and␠battery.␠He|␠had|␠a|␠the|→1(81%) →3(73%) →3(76%)|␠had␠a␠a␠the

## 58 GUM_textbook_history-15 

输入 Continually moving southward, the settlers eventually populated both North and South America, creating unique cultures that ranged from 

原生 ␠the␠Spanish,␠French,␠and␠English␠to␠the␠Native␠American␠tribes 

语料原文 ␠the␠highly␠complex␠and␠urban␠Aztec␠civilization␠in␠what␠is␠now

### 8501 跨度 2 

合并 ␠the␠cultures␠␠of␠the's␠indigenous.␠The␠population.␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Spanish|␠the|.|␠cultures|→1(79%) →3(53%) →3(59%)|␠the␠cultures
2|,␠French|␠|␠of|␠to|→1(79%) →3(53%) →3(58%)|␠␠of
3|,␠and|␠the|'s|’s|→1(79%) →3(53%) →3(60%)|␠the's
4|␠English␠to|␠indigenous|.|.|→1(79%) →3(53%) →3(59%)|␠indigenous.
5|␠the␠Native|␠The|␠population|␠population|→1(79%) →3(53%) →3(57%)|␠The␠population
6|␠American␠tribes|.|␠the|␠the|→1(79%) →3(53%) →3(58%)|.␠the

### 8502 跨度 2 

合并 ␠the␠the␠Native␠in␠North␠the␠to␠the␠the␠the␠Spanish␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Spanish|␠the|␠the|␠the|→1(60%) →3(74%) →3(75%)|␠the␠the
2|,␠French|␠Native|␠that|␠in|→1(60%) →3(75%) →3(74%)|␠Native␠in
3|,␠and|␠North|␠the|␠|→1(60%) →3(76%) →3(76%)|␠North␠the
4|␠English␠to|␠to|␠the|␠|→1(60%) →3(77%) →3(77%)|␠to␠the
5|␠the␠Native|␠the|␠the|␠the|→1(60%) →3(77%) →3(77%)|␠the␠the
6|␠American␠tribes|␠Spanish|␠the|␠|→1(60%) →3(76%) →3(76%)|␠Spanish␠the

### 8501 跨度 4 

合并 ␠the11␠The␠␠to␠In␠In␠the2␠The␠The 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Spanish,␠French|␠the|1|␠The|→1(86%) →3(63%) →2(52%)|␠the11␠The
2|,␠and␠English␠to|␠|␠to|␠In|→1(86%) →3(71%) →2(49%)|␠␠to␠In␠In
3|␠the␠Native␠American␠tribes|␠the|2|␠The|→1(86%) →3(69%) →2(54%)|␠the2␠The␠The

### 8502 跨度 4 

合并 ␠the,␠and␠and␠to,␠to␠to␠the,␠and␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠Spanish,␠French|␠the|,|␠and|→1(81%) →3(72%) →3(59%)|␠the,␠and␠and
2|,␠and␠English␠to|␠to|,|␠to|→1(81%) →3(71%) →3(59%)|␠to,␠to␠to
3|␠the␠Native␠American␠tribes|␠the|,|␠and|→1(81%) →3(71%) →3(59%)|␠the,␠and␠and

## 59 GUM_textbook_history-59 

输入 However, because of poor soil and a drought that lasted nearly two centuries, their 

原生 ␠crops␠were␠not␠as␠productive␠as␠they␠were␠in␠the␠past. 

语料原文 ␠civilization␠declined␠by␠about␠900␠CE␠and␠they␠abandoned

### 8501 跨度 2 

合并 ␠crops␠was␠not␠by␠the.␠␠was␠the␠was␠the. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠crops␠were|␠crops|␠was|␠was|→1(79%) →3(53%) →3(68%)|␠crops␠was
2|␠not␠as|␠not|␠in|␠devastated|→1(79%) →3(53%) →3(59%)|␠not␠by
3|␠productive␠as|␠the|.|.|→1(79%) →3(53%) →3(58%)|␠the.
4|␠they␠were|␠|␠was|␠was|→1(79%) →3(53%) →3(57%)|␠␠was
5|␠in␠the|␠the|␠the|␠they|→1(79%) →3(53%) →3(56%)|␠the␠was
6|␠past.|␠the|.|␠population|→1(79%) →3(53%) →3(57%)|␠the.

### 8502 跨度 2 

合并 ␠crops␠that␠were␠the␠only␠in␠␠that␠region␠the␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠crops␠were|␠crops|␠that|␠is|→1(60%) →3(78%) →3(77%)|␠crops␠that
2|␠not␠as|␠were|␠the|␠|→1(60%) →3(78%) →3(77%)|␠were␠the
3|␠productive␠as|␠only|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠only␠in
4|␠they␠were|␠|␠that|␠|→1(60%) →3(77%) →3(77%)|␠␠that
5|␠in␠the|␠region|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠region␠the
6|␠past.|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ␠crops␠was␠is␠was␠not␠and␠and␠of.↵␠and␠and.↵ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠crops␠were␠not␠as|␠crops|␠was|␠was|→1(85%) →3(69%) →2(46%)|␠crops␠was␠is␠was
2|␠productive␠as␠they␠were|␠not|␠and|␠of|→1(86%) →3(70%) →2(55%)|␠not␠and␠and␠of
3|␠in␠the␠past.|.↵|␠and|.↵|→1(86%) →3(72%) →2(55%)|.↵␠and␠and.↵

### 8502 跨度 4 

合并 ␠crops.␠was␠was␠in␠the..␠the... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠crops␠were␠not␠as|␠crops|.|␠was|→1(80%) →3(71%) →3(59%)|␠crops.␠was␠was
2|␠productive␠as␠they␠were|␠in|␠the|.|→1(81%) →3(72%) →3(60%)|␠in␠the..
3|␠in␠the␠past.|␠the|.|.|→1(81%) →3(71%) →3(59%)|␠the...

## 60 GUM_textbook_alamo-49 

输入 The few women and children inside the mission were allowed to leave with the only adult 

原生 ␠present,␠a␠man␠who␠had␠been␠in␠the␠city␠for␠a 

语料原文 ␠male␠survivor,␠a␠slave␠owned␠by␠Travis␠who␠was␠then␠freed

### 8501 跨度 2 

合并 ␠present␠present,␠the␠said␠said␠the␠was␠a␠of␠. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠present,|␠present|␠who|␠present|→1(79%) →3(53%) →3(65%)|␠present␠present
2|␠a␠man|,|␠the|␠I|→1(79%) →3(53%) →3(57%)|,␠the
3|␠who␠had|␠said|␠and|␠said|→1(79%) →3(53%) →3(66%)|␠said␠said
4|␠been␠in|␠the|␠was|␠was|→1(79%) →3(53%) →3(59%)|␠the␠was
5|␠the␠city|␠a|␠of|␠only|→1(79%) →3(52%) →3(67%)|␠a␠of
6|␠for␠a|␠|.|␠woman|→1(79%) →3(53%) →3(66%)|␠.

### 8502 跨度 2 

合并 ␠present␠the␠the␠the␠room␠that␠the␠␠␠the1␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠present,|␠present|␠the|␠|→1(60%) →3(78%) →3(78%)|␠present␠the
2|␠a␠man|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
3|␠who␠had|␠room|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠room␠that
4|␠been␠in|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠
5|␠the␠city|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠for␠a|1|␠the|␠to|→1(60%) →3(78%) →3(78%)|1␠the

### 8501 跨度 4 

合并 ␠present␠they␠they␠they␠were␠the␠the␠the␠only␠to␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠present,␠a␠man|␠present|␠they|␠they|→1(86%) →3(70%) →3(48%)|␠present␠they␠they␠they
2|␠who␠had␠been␠in|␠were|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠were␠the␠the␠the
3|␠the␠city␠for␠a|␠only|␠to|␠the|→1(86%) →3(69%) →3(50%)|␠only␠to␠the␠the

### 8502 跨度 4 

合并 ␠present...␠the␠the␠the␠a␠the.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠present,␠a␠man|␠present|.|.|→1(81%) →3(74%) →3(62%)|␠present...
2|␠who␠had␠been␠in|␠the|␠the|␠a|→1(81%) →3(73%) →3(67%)|␠the␠the␠the␠a
3|␠the␠city␠for␠a|␠the|.|␠the|→1(81%) →3(71%) →3(64%)|␠the.␠the␠the

## 61 GUM_textbook_alamo-2 

输入 Many Americans who migrated to Texas at the invitation of the Mexican government 

原生 ␠in␠the␠1820s␠and␠18 

语料原文 ␠did␠not␠completely␠shed␠their␠identity␠or␠loyalty␠to␠the␠United␠States

### 8501 跨度 2 

合并 ␠in␠some␠the␠were␠first␠to␠be␠the␠to␠to␠vote␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the|␠in|␠some|␠hoped|→1(79%) →3(53%) →3(57%)|␠in␠some
2|␠1|␠the|␠were|␠were|→1(79%) →3(53%) →3(59%)|␠the␠were
3|82|␠first|␠to|␠to|→1(79%) →3(53%) →3(60%)|␠first␠to
4|0s|␠be|␠the|␠able|→1(79%) →3(53%) →3(61%)|␠be␠the
5|␠and␠|␠to|␠to|␠to|→1(79%) →3(53%) →3(60%)|␠to␠to
6|18|␠vote|␠the|␠vote|→1(79%) →3(53%) →3(61%)|␠vote␠the

### 8502 跨度 2 

合并 ␠in␠␠␠the␠␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the|␠in|␠the|␠|→1(60%) →3(77%) →3(77%)|␠in␠
2|␠1|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
3|82|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
4|0s|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠and␠|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
6|18|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠in␠in␠in␠during␠the␠the␠the␠the␠late1␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the␠1|␠in|␠in|␠during|→1(86%) →3(70%) →3(51%)|␠in␠in␠in␠during
2|820s|␠the|␠the|␠the|→1(86%) →3(72%) →2(54%)|␠the␠the␠the␠the
3|␠and␠18|␠late|1|␠the|→1(86%) →3(69%) →3(46%)|␠late1␠the␠the

### 8502 跨度 4 

合并 ␠in␠during␠in␠in␠the,,␠and␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠in␠the␠1|␠in|␠during|␠in|→1(81%) →3(68%) →3(72%)|␠in␠during␠in␠in
2|820s|␠the|,|␠and|→1(81%) →3(70%) →3(59%)|␠the,,␠and
3|␠and␠18|␠the|,|␠the|→1(81%) →3(71%) →3(62%)|␠the,␠the␠the

## 62 GUM_speech_data-17 

输入 There's no way the citizen scientists can install an AirBox there 

原生 ,␠right?␠I␠mean,␠the␠AirBox␠is␠a␠device 

语料原文 ,␠even␠if␠they're␠very␠good␠at␠drones␠and␠so␠on

### 8501 跨度 2 

合并 ,␠what␠can␠the␠do␠it?␠what␠can␠the␠do␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠right|,|␠what|␠I|→1(79%) →3(53%) →3(57%)|,␠what
2|?␠I|␠can|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠can␠the
3|␠mean,|␠do|␠it|␠they|→1(79%) →3(53%) →3(60%)|␠do␠it
4|␠the␠Air|?|␠what|␠I|→1(79%) →3(53%) →3(59%)|?␠what
5|Box␠is|␠can|␠the|␠I|→1(79%) →3(53%) →3(57%)|␠can␠the
6|␠a␠device|␠do|␠the|␠they|→1(79%) →3(53%) →3(60%)|␠do␠the

### 8502 跨度 2 

合并 ,␠␠the␠the␠air␠that␠is␠the␠the␠in␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠right|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
2|?␠I|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠the
3|␠mean,|␠air|␠that|␠in|→1(60%) →3(77%) →3(77%)|␠air␠that
4|␠the␠Air|␠is|␠the|␠|→1(60%) →3(77%) →3(77%)|␠is␠the
5|Box␠is|␠the|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠the␠in
6|␠a␠device|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ,␠the␠will␠some␠it␠that␠it␠it's␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠right?␠I|,|␠the|␠some|→1(86%) →3(72%) →3(50%)|,␠the␠will␠some
2|␠mean,␠the␠Air|␠it|␠that|␠it|→1(86%) →3(71%) →2(53%)|␠it␠that␠it␠it
3|Box␠is␠a␠device|'s|␠that|␠that|→1(86%) →3(70%) →2(56%)|'s␠that␠that␠that

### 8502 跨度 4 

合并 ,␠is␠will␠will␠it␠it,␠to␠be,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠right?␠I|,|␠is|␠will|→1(81%) →3(76%) →3(63%)|,␠is␠will␠will
2|␠mean,␠the␠Air|␠it|␠it|␠to|→1(81%) →3(73%) →3(60%)|␠it␠it,␠to
3|Box␠is␠a␠device|␠be|,|␠to|→1(81%) →3(73%) →3(69%)|␠be,␠to␠to

## 63 GUM_academic_huh-8 

输入 From a systematic comparison of 10 spoken languages from 5 continents we find evidence suggesting that a word like ‘Huh?’ – used as a 

原生 ␠filler␠word␠in␠English␠–␠is␠a␠universal␠language␠feature.␠This 

语料原文 ␠‘repair␠initiator’␠when,␠for␠example,␠one␠has␠not

### 8501 跨度 2 

合并 ␠filler␠filler␠in␠the␠spoken␠conversation␠in␠languages␠–␠most␠is␠likely 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠filler␠word|␠filler|␠to|␠filler|→1(79%) →3(53%) →3(63%)|␠filler␠filler
2|␠in␠English|␠in|␠the|␠when|→1(79%) →3(53%) →3(59%)|␠in␠the
3|␠–␠is|␠spoken|␠spoken|␠conversation|→1(79%) →3(52%) →3(60%)|␠spoken␠conversation
4|␠a␠universal|␠in|␠languages|␠languages|→1(79%) →3(53%) →3(59%)|␠in␠languages
5|␠language␠feature|␠–|␠developed|␠most|→1(79%) →3(53%) →3(57%)|␠–␠most
6|.␠This|␠is|␠likely|␠likely|→1(79%) →3(53%) →3(57%)|␠is␠likely

### 8502 跨度 2 

合并 ␠filler␠to␠in␠the␠most␠of␠spoken␠␠language␠that␠is␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠filler␠word|␠filler|␠that|␠to|→1(60%) →3(77%) →3(76%)|␠filler␠to
2|␠in␠English|␠in|␠the|␠|→1(60%) →3(77%) →3(76%)|␠in␠the
3|␠–␠is|␠most|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠most␠of
4|␠a␠universal|␠spoken|␠the|␠|→1(60%) →3(77%) →3(77%)|␠spoken␠
5|␠language␠feature|␠language|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠language␠that
6|.␠This|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠

### 8501 跨度 4 

合并 ␠filler␠filler␠filler␠filler␠–␠that␠that␠that␠is␠a␠in␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠filler␠word␠in␠English|␠filler|␠filler|␠filler|→1(85%) →3(60%) →2(55%)|␠filler␠filler␠filler␠filler
2|␠–␠is␠a␠universal|␠–|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠–␠that␠that␠that
3|␠language␠feature.␠This|␠is|␠a|␠that|→1(86%) →3(70%) →2(56%)|␠is␠a␠in␠that

### 8502 跨度 4 

合并 ␠filler␠to␠filler␠the␠gap,␠in␠the␠in,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠filler␠word␠in␠English|␠filler|␠to|␠the|→1(79%) →3(76%) →3(59%)|␠filler␠to␠filler␠the
2|␠–␠is␠a␠universal|␠gap|,|␠the|→1(81%) →3(74%) →3(60%)|␠gap,␠in␠the
3|␠language␠feature.␠This|␠in|,|␠to|→1(81%) →3(73%) →3(60%)|␠in,␠to␠to

## 64 GUM_textbook_alamo-4 

输入 For instance, the majority of these new settlers were Protestant, and though they were not required to attend the 

原生 ␠church,␠they␠were␠expected␠to␠attend␠church␠services.␠The␠church 

语料原文 ␠Catholic␠mass,␠Mexico's␠prohibition␠on␠the␠public␠practice␠of␠other

### 8501 跨度 2 

合并 ␠church␠same␠as␠services,␠the␠were␠were␠expected␠to␠to␠attend 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠church,|␠church|␠church|␠same|→1(79%) →3(52%) →3(62%)|␠church␠same
2|␠they␠were|␠as|␠services|␠services|→1(79%) →3(53%) →3(56%)|␠as␠services
3|␠expected␠to|,|␠the|␠they|→1(79%) →3(53%) →3(56%)|,␠the
4|␠attend␠church|␠were|␠were|␠were|→1(79%) →3(52%) →3(59%)|␠were␠were
5|␠services.|␠expected|␠to|␠required|→1(79%) →3(52%) →3(58%)|␠expected␠to
6|␠The␠church|␠to|␠attend|␠attend|→1(79%) →3(53%) →3(59%)|␠to␠attend

### 8502 跨度 2 

合并 ␠church␠that␠the␠the␠majority␠of,␠the␠they␠the␠were␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠church,|␠church|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠church␠that
2|␠they␠were|␠the|␠the|␠|→1(60%) →3(77%) →3(78%)|␠the␠the
3|␠expected␠to|␠majority|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠majority␠of
4|␠attend␠church|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
5|␠services.|␠they|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠they␠the
6|␠The␠church|␠were|␠the|␠|→1(60%) →3(78%) →3(78%)|␠were␠the

### 8501 跨度 4 

合并 ␠church␠established␠established␠established␠by␠the␠the␠some␠British␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠church,␠they␠were|␠church|␠established|␠established|→1(85%) →3(66%) →2(48%)|␠church␠established␠established␠established
2|␠expected␠to␠attend␠church|␠by|␠the|␠some|→1(86%) →3(71%) →2(53%)|␠by␠the␠the␠some
3|␠services.␠The␠church|␠British|␠of|␠the|→1(85%) →3(70%) →2(53%)|␠British␠of␠of␠the

### 8502 跨度 4 

合并 ␠church,␠the␠the␠they␠was␠was␠the␠the... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠church,␠they␠were|␠church|,|␠the|→1(81%) →3(71%) →3(63%)|␠church,␠the␠the
2|␠expected␠to␠attend␠church|␠they|␠was|␠the|→1(81%) →3(71%) →3(66%)|␠they␠was␠was␠the
3|␠services.␠The␠church|␠the|.|.|→1(81%) →3(71%) →3(70%)|␠the...

## 65 GUM_textbook_alamo-23 

输入 The growing presence of American settlers in Texas, their reluctance to abide by Mexican 

原生 ␠laws,␠and␠the␠lack␠of␠a␠strong␠state␠government␠in␠the 

语料原文 ␠law,␠and␠their␠desire␠for␠independence␠caused␠the␠Mexican␠government␠to

### 8501 跨度 2 

合并 ␠laws␠and,␠the␠lack␠lack␠of␠of␠a␠state␠law␠law 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠laws,|␠laws|␠and|␠laws|→1(79%) →3(52%) →3(62%)|␠laws␠and
2|␠and␠the|,|␠the|␠the|→1(79%) →3(53%) →3(56%)|,␠the
3|␠lack␠of|␠lack|␠in|␠lack|→1(79%) →3(53%) →3(63%)|␠lack␠lack
4|␠a␠strong|␠of|␠of|␠of|→1(79%) →3(53%) →3(59%)|␠of␠of
5|␠state␠government|␠a|␠state|␠enforcement|→1(79%) →3(52%) →3(65%)|␠a␠state
6|␠in␠the|␠law|␠law|␠law|→1(79%) →3(53%) →3(63%)|␠law␠law

### 8502 跨度 2 

合并 ␠laws␠and,␠the␠and␠the␠lack␠the␠of␠of␠Mexican␠Mexican 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠laws,|␠laws|␠laws|␠and|→1(58%) →3(73%) →3(73%)|␠laws␠and
2|␠and␠the|,|␠the|␠|→1(60%) →3(77%) →3(77%)|,␠the
3|␠lack␠of|␠and|␠the|␠and|→1(60%) →3(77%) →3(77%)|␠and␠the
4|␠a␠strong|␠lack|␠the|␠|→1(60%) →3(77%) →3(76%)|␠lack␠the
5|␠state␠government|␠of|␠the|␠of|→1(60%) →3(77%) →3(77%)|␠of␠of
6|␠in␠the|␠Mexican|␠the|␠Mexican|→1(60%) →3(76%) →3(76%)|␠Mexican␠Mexican

### 8501 跨度 4 

合并 ␠laws␠laws␠laws␠laws,␠the␠that␠that␠and␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠laws,␠and␠the|␠laws|␠laws|␠laws|→1(84%) →3(71%) →3(56%)|␠laws␠laws␠laws␠laws
2|␠lack␠of␠a␠strong|,|␠the|␠that|→1(86%) →3(76%) →2(52%)|,␠the␠that␠that
3|␠state␠government␠in␠the|␠and|␠the|␠the|→1(86%) →3(72%) →2(55%)|␠and␠the␠the␠the

### 8502 跨度 4 

合并 ␠laws,␠laws␠laws␠and␠and␠and␠and␠customs,␠customs␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠laws,␠and␠the|␠laws|,|␠laws|→1(76%) →3(64%) →3(59%)|␠laws,␠laws␠laws
2|␠lack␠of␠a␠strong|␠and|␠and|␠and|→1(81%) →3(71%) →3(60%)|␠and␠and␠and␠and
3|␠state␠government␠in␠the|␠customs|,|␠the|→1(80%) →3(71%) →3(63%)|␠customs,␠customs␠the

## 66 GUM_textbook_alamo-26 

输入 Fifty-five delegates from the Anglo-American settlements gathered in 1831 to demand the suspension of customs duties, the resumption of immigration from the 

原生 ␠colonies,␠and␠the␠abolition␠of␠slavery.␠The␠delegates␠were␠from 

语料原文 ␠United␠States,␠better␠protection␠from␠Indian␠tribes,␠the␠granting␠of

### 8501 跨度 2 

合并 ␠colonies␠United␠and␠American␠the␠the␠abolition␠abolition␠ofism␠slavery␠slavery 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠colonies,|␠colonies|.|␠colonies|→1(79%) →3(53%) →3(63%)|␠colonies␠United
2|␠and␠the|␠and|␠what|␠they|→1(79%) →3(53%) →3(56%)|␠and␠American
3|␠abolition␠of|␠the|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠the␠the
4|␠slavery.|␠abolition|␠abolition|␠abolition|→1(79%) →3(52%) →3(61%)|␠abolition␠abolition
5|␠The␠delegates|␠of|ism|␠the|→1(79%) →3(53%) →3(57%)|␠ofism
6|␠were␠from|␠slavery|␠slavery|␠slavery|→1(79%) →3(53%) →3(58%)|␠slavery␠slavery

### 8502 跨度 2 

合并 ␠colonies␠colonies,␠␠and␠and␠the␠the␠abolition␠that␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠colonies,|␠colonies|␠colonies|␠colonies|→1(60%) →3(76%) →3(77%)|␠colonies␠colonies
2|␠and␠the|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
3|␠abolition␠of|␠and|␠and|␠and|→1(60%) →3(78%) →3(77%)|␠and␠and
4|␠slavery.|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
5|␠The␠delegates|␠abolition|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠abolition␠that
6|␠were␠from|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠the

### 8501 跨度 4 

合并 ␠colonies␠States␠colonies␠I,␠the␠the␠the␠abolition␠abolition␠abolition␠abolition 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠colonies,␠and␠the|␠colonies|␠States|␠I|→1(85%) →3(68%) →3(52%)|␠colonies␠States␠colonies␠I
2|␠abolition␠of␠slavery.|,|␠the|␠the|→1(86%) →3(73%) →2(56%)|,␠the␠the␠the
3|␠The␠delegates␠were␠from|␠abolition|␠abolition|␠abolition|→1(86%) →3(69%) →2(50%)|␠abolition␠abolition␠abolition␠abolition

### 8502 跨度 4 

合并 ␠colonies.␠the␠the␠in␠the␠the␠the␠the..␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠colonies,␠and␠the|␠colonies|.|␠the|→1(81%) →3(70%) →3(56%)|␠colonies.␠the␠the
2|␠abolition␠of␠slavery.|␠in|␠the|␠the|→1(81%) →3(71%) →3(60%)|␠in␠the␠the␠the
3|␠The␠delegates␠were␠from|␠the|.|␠the|→1(81%) →3(71%) →3(59%)|␠the..␠the

## 67 GUM_academic_huh-9 

输入 There are two distinct claims being made here: 1. that Huh 

原生 u's␠new␠product␠line␠is␠a␠"new"␠product, 

语料原文 ?␠is␠universal,␠and␠2.␠that␠Huh?

### 8501 跨度 2 

合并 uu␠is␠is␠a␠a␠company␠for␠the␠business,␠people 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|u's|u|u|?|→1(79%) →3(53%) →3(56%)|uu
2|␠new␠product|␠is|␠is|␠is|→1(79%) →3(53%) →3(57%)|␠is␠is
3|␠line␠is|␠a|␠a|␠better|→1(79%) →3(53%) →3(62%)|␠a␠a
4|␠a␠"|␠company|␠for|␠for|→1(79%) →3(54%) →3(66%)|␠company␠for
5|new"|␠the|␠business|␠business|→1(79%) →3(53%) →3(60%)|␠the␠business
6|␠product,|,|␠development|␠people|→1(79%) →3(53%) →3(62%)|,␠people

### 8502 跨度 2 

合并 u␠␠is␠the␠a␠that␠"␠the␠"␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|u's|u|␠the|␠|→1(60%) →3(73%) →3(72%)|u␠
2|␠new␠product|␠is|␠the|␠|→1(60%) →3(78%) →3(77%)|␠is␠the
3|␠line␠is|␠a|␠that|␠to|→1(60%) →3(78%) →3(77%)|␠a␠that
4|␠a␠"|␠"|␠the|␠|→1(60%) →3(77%) →3(77%)|␠"␠the
5|new"|␠"|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠"␠that
6|␠product,|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 uuuu␠is␠the␠the␠the␠only␠is␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|u's␠new␠product|u|u|u|→1(85%) →3(67%) →2(55%)|uuuu
2|␠line␠is␠a␠"|␠is|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠is␠the␠the␠the
3|new"␠product,|␠only|␠is|␠the|→1(85%) →3(70%) →2(54%)|␠only␠is␠is␠the

### 8502 跨度 4 

合并 u,uu␠and␠the␠the␠the␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|u's␠new␠product|u|,|u|→1(81%) →3(54%) →3(70%)|u,uu
2|␠line␠is␠a␠"|␠and|␠the|␠the|→1(81%) →3(74%) →3(61%)|␠and␠the␠the␠the
3|new"␠product,|␠the|,|␠the|→1(81%) →3(72%) →3(59%)|␠the,␠the␠the

## 68 GUM_letter_gorbachev-34 

输入 Fifth, because investors tend to be averse to risk 

原生 ,␠the␠market␠price␠of␠a␠stock␠is␠often␠lower␠than␠its 

语料原文 ,␠general␠uncertainty␠about␠the␠future␠will␠tend␠to␠depress␠offers.

### 8501 跨度 2 

合并 ,␠exposure␠and␠the␠risk␠risk␠of␠they␠the␠the␠risk␠risk 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the|,|␠exposure|␠I|→1(79%) →3(53%) →3(56%)|,␠exposure
2|␠market␠price|␠and|␠the|␠I|→1(79%) →3(53%) →3(56%)|␠and␠the
3|␠of␠a|␠risk|,|␠risk|→1(79%) →3(53%) →3(60%)|␠risk␠risk
4|␠stock␠is|␠of|␠that|␠they|→1(79%) →3(52%) →3(57%)|␠of␠they
5|␠often␠lower|␠the|␠the|␠risk|→1(79%) →3(53%) →3(58%)|␠the␠the
6|␠than␠its|␠risk|␠of|␠risk|→1(79%) →3(53%) →3(56%)|␠risk␠risk

### 8502 跨度 2 

合并 ,␠␠risk␠the␠market␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
2|␠market␠price|␠risk|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠risk␠the
3|␠of␠a|␠market|␠the|␠|→1(60%) →3(77%) →3(77%)|␠market␠the
4|␠stock␠is|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠often␠lower|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠than␠its|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ,␠and␠and␠they␠are␠to␠to␠to␠risk␠to,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the␠market␠price|,|␠and|␠they|→1(86%) →3(77%) →2(49%)|,␠and␠and␠they
2|␠of␠a␠stock␠is|␠are|␠to|␠to|→1(86%) →3(71%) →2(56%)|␠are␠to␠to␠to
3|␠often␠lower␠than␠its|␠risk|␠to|,|→1(86%) →3(71%) →2(56%)|␠risk␠to,,

### 8502 跨度 4 

合并 ,␠and␠is␠is␠and,␠to␠to␠the,,␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the␠market␠price|,|␠and|␠is|→1(81%) →3(75%) →3(59%)|,␠and␠is␠is
2|␠of␠a␠stock␠is|␠and|,|␠to|→1(81%) →3(73%) →3(62%)|␠and,␠to␠to
3|␠often␠lower␠than␠its|␠the|,|␠to|→1(81%) →3(72%) →3(61%)|␠the,,␠to

## 69 GUM_speech_data-27 

输入 We have a website dedicated for this, the Civil IoT project at CI.taiwan.gov.tw, that is 

原生 ␠a␠web␠application␠for␠the␠IoT.␠The␠website␠is␠currently␠in 

语料原文 ␠basically,␠collective␠intelligence,␠meteorological,␠air␠quality,␠earthquake

### 8501 跨度 2 

合并 ␠a␠a␠website␠website␠for␠what␠the␠the␠Civil␠Civil␠IoT␠IoT 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠web|␠a|␠a|␠currently|→1(79%) →3(53%) →3(58%)|␠a␠a
2|␠application␠for|␠website|␠for|␠website|→1(79%) →3(53%) →3(61%)|␠website␠website
3|␠the␠IoT|␠for|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠for␠what
4|.␠The|␠the|␠the|␠the|→1(79%) →3(53%) →3(59%)|␠the␠the
5|␠website␠is|␠Civil|␠Civil|␠Civil|→1(79%) →3(53%) →3(61%)|␠Civil␠Civil
6|␠currently␠in|␠IoT|␠IoT|␠IoT|→1(79%) →3(52%) →3(65%)|␠IoT␠IoT

### 8502 跨度 2 

合并 ␠a␠to␠website␠of␠the␠the␠Civil␠of␠IoT␠the␠project␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠web|␠a|␠the|␠|→1(60%) →3(78%) →3(78%)|␠a␠to
2|␠application␠for|␠website|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠website␠of
3|␠the␠IoT|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|.␠The|␠Civil|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠Civil␠of
5|␠website␠is|␠IoT|␠the|␠|→1(60%) →3(78%) →3(78%)|␠IoT␠the
6|␠currently␠in|␠project|␠the|␠|→1(60%) →3(78%) →3(78%)|␠project␠the

### 8501 跨度 4 

合并 ␠a␠to␠for␠for␠the␠that␠the␠the␠public␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠web␠application␠for|␠a|␠to|␠for|→1(86%) →3(74%) →2(56%)|␠a␠to␠for␠for
2|␠the␠IoT.␠The|␠the|␠that|␠the|→1(86%) →3(74%) →2(55%)|␠the␠that␠the␠the
3|␠website␠is␠currently␠in|␠public|␠of|␠the|→1(86%) →3(75%) →2(54%)|␠public␠of␠the␠the

### 8502 跨度 4 

合并 ␠a,␠to␠to␠the,␠the␠the␠to,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠web␠application␠for|␠a|,|␠to|→1(81%) →3(72%) →3(59%)|␠a,␠to␠to
2|␠the␠IoT.␠The|␠the|,|␠the|→1(81%) →3(73%) →3(60%)|␠the,␠the␠the
3|␠website␠is␠currently␠in|␠to|,|␠the|→1(81%) →3(73%) →3(59%)|␠to,␠the␠the

## 70 GUM_textbook_anthropology-24 

输入 In American culture (and many others), a wink often indicates that someone is joking 

原生 ␠or␠that␠they␠are␠not␠serious.␠However,␠in␠the␠context 

语料原文 ␠around␠and␠that␠whatever␠they’ve␠just␠said␠or␠done␠should␠not

### 8501 跨度 2 

合并 ␠or␠what␠can␠the␠wink␠person␠be␠what??␠-␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠or␠that|␠or|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠or␠what
2|␠they␠are|␠can|␠the|␠a|→1(79%) →3(53%) →3(56%)|␠can␠the
3|␠not␠serious|␠wink|␠person|␠person|→1(79%) →3(53%) →3(58%)|␠wink␠person
4|.␠However|␠be|␠what|␠be|→1(79%) →3(53%) →3(58%)|␠be␠what
5|,␠in|?|␠a|?|→1(79%) →3(53%) →3(58%)|??
6|␠the␠context|␠-|␠to|␠to|→1(79%) →3(52%) →3(59%)|␠-␠to

### 8502 跨度 2 

合并 ␠or␠␠or␠the␠joke␠that␠the␠the␠person␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠or␠that|␠or|␠the|␠|→1(60%) →3(78%) →3(78%)|␠or␠
2|␠they␠are|␠or|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠or␠the
3|␠not␠serious|␠joke|␠that|␠to|→1(60%) →3(77%) →3(77%)|␠joke␠that
4|.␠However|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
5|,␠in|␠person|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠person␠that
6|␠the␠context|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠or␠the␠the␠some␠other␠is␠are␠are.␠to␠is␠it 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠or␠that␠they␠are|␠or|␠the|␠some|→1(86%) →3(71%) →2(52%)|␠or␠the␠the␠some
2|␠not␠serious.␠However|␠other|␠is|␠are|→1(86%) →3(67%) →2(55%)|␠other␠is␠are␠are
3|,␠in␠the␠context|.|␠to|␠it|→1(86%) →3(69%) →2(56%)|.␠to␠is␠it

### 8502 跨度 4 

合并 ␠or␠or␠or␠or␠that␠is␠to␠to␠a,.. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠or␠that␠they␠are|␠or|␠or|␠or|→1(81%) →3(73%) →3(67%)|␠or␠or␠or␠or
2|␠not␠serious.␠However|␠that|␠is|␠to|→1(81%) →3(74%) →3(76%)|␠that␠is␠to␠to
3|,␠in␠the␠context|␠a|,|.|→1(81%) →3(74%) →3(72%)|␠a,..

## 71 GUM_speech_data-16 

输入 We also talk to the citizen scientists and they say they really want a point 

原生 ␠cloud␠of␠the␠whole␠area.␠They␠want␠to␠see␠the␠whole 

语料原文 ␠here␠to␠tell␠the␠air␠pollution␠from␠outside␠Taiwan␠or␠from␠inside

### 8501 跨度 2 

合并 ␠cloud␠cloud.␠service␠I␠the␠can␠what␠point␠it␠can␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠cloud␠of|␠cloud|␠cloud|␠cloud|→1(79%) →3(53%) →3(59%)|␠cloud␠cloud
2|␠the␠whole|.|␠what|␠I|→1(79%) →3(53%) →3(59%)|.␠service
3|␠area.|␠I|␠it|␠we|→1(79%) →3(53%) →3(56%)|␠I␠the
4|␠They␠want|␠can|␠the|␠what|→1(79%) →3(53%) →3(56%)|␠can␠what
5|␠to␠see|␠point|␠it|␠we|→1(79%) →3(53%) →3(57%)|␠point␠it
6|␠the␠whole|␠can|␠the|␠what|→1(79%) →3(53%) →3(57%)|␠can␠the

### 8502 跨度 2 

合并 ␠cloud␠␠map␠the␠to␠the␠␠the␠␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠cloud␠of|␠cloud|␠the|␠|→1(60%) →3(78%) →3(77%)|␠cloud␠
2|␠the␠whole|␠map|␠the|␠|→1(60%) →3(78%) →3(78%)|␠map␠the
3|␠area.|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠the
4|␠They␠want|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠to␠see|␠|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠␠that
6|␠the␠whole|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠cloud␠that␠cloud␠cloud␠is␠the␠the␠the␠right␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠cloud␠of␠the␠whole|␠cloud|␠that|␠cloud|→1(86%) →3(71%) →2(54%)|␠cloud␠that␠cloud␠cloud
2|␠area.␠They␠want|␠is|␠the|␠the|→1(86%) →3(69%) →2(55%)|␠is␠the␠the␠the
3|␠to␠see␠the␠whole|␠right|␠that|␠the|→1(86%) →3(70%) →2(55%)|␠right␠that␠that␠the

### 8502 跨度 4 

合并 ␠cloud.␠This␠cloud␠.␠to␠to␠␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠cloud␠of␠the␠whole|␠cloud|.|␠cloud|→1(81%) →3(69%) →3(59%)|␠cloud.␠This␠cloud
2|␠area.␠They␠want|␠|.|␠to|→1(81%) →3(73%) →3(59%)|␠.␠to␠to
3|␠to␠see␠the␠whole|␠|␠the|␠the|→1(81%) →3(74%) →3(60%)|␠␠the␠the␠the

## 72 GUM_academic_huh-11 

输入 In fact the variation in form in unrelated languages across the globe is about the same as the variation we 

原生 ␠see␠in␠the␠form␠of␠the␠same␠language␠within␠the␠same␠country 

语料原文 ␠find␠in␠the␠way␠any␠regular␠word␠(e.g.,␠dog

### 8501 跨度 2 

合并 ␠see␠ourselves␠in␠the␠the␠language␠we.␠are␠our.. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠see␠in|␠see|␠our|␠ourselves|→1(79%) →3(53%) →3(57%)|␠see␠ourselves
2|␠the␠form|␠in|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠in␠the
3|␠of␠the|␠the|␠language|␠language|→1(79%) →3(53%) →3(56%)|␠the␠language
4|␠same␠language|␠we|.|␠we|→1(79%) →3(53%) →3(55%)|␠we.
5|␠within␠the|␠are|␠our|␠we|→1(79%) →3(53%) →3(56%)|␠are␠our
6|␠same␠country|.|.|.|→1(79%) →3(53%) →3(56%)|..

### 8502 跨度 2 

合并 ␠see␠in␠in␠␠human␠in␠language␠the␠variation␠the␠in␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠see␠in|␠see|␠the|␠in|→1(60%) →3(77%) →3(75%)|␠see␠in
2|␠the␠form|␠in|␠the|␠|→1(60%) →3(78%) →3(78%)|␠in␠
3|␠of␠the|␠human|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠human␠in
4|␠same␠language|␠language|␠the|␠|→1(60%) →3(78%) →3(77%)|␠language␠the
5|␠within␠the|␠variation|␠the|␠|→1(60%) →3(78%) →3(78%)|␠variation␠the
6|␠same␠country|␠in|␠the|␠|→1(60%) →3(78%) →3(78%)|␠in␠the

### 8501 跨度 4 

合并 ␠see␠the␠that␠here␠in␠the␠the␠the␠the␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠see␠in␠the␠form|␠see|␠the|␠here|→1(86%) →3(69%) →2(56%)|␠see␠the␠that␠here
2|␠of␠the␠same␠language|␠in|␠the|␠the|→1(86%) →3(71%) →2(56%)|␠in␠the␠the␠the
3|␠within␠the␠same␠country|␠the|␠that|␠the|→1(86%) →3(70%) →2(56%)|␠the␠that␠that␠the

### 8502 跨度 4 

合并 ␠see␠as␠as␠in␠the␠is␠is␠is␠the.␠is␠is 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠see␠in␠the␠form|␠see|␠as|␠in|→1(81%) →3(68%) →3(73%)|␠see␠as␠as␠in
2|␠of␠the␠same␠language|␠the|␠is|␠is|→1(81%) →3(71%) →3(59%)|␠the␠is␠is␠is
3|␠within␠the␠same␠country|␠the|.|␠is|→1(81%) →3(72%) →3(59%)|␠the.␠is␠is

## 73 GUM_academic_huh-12 

输入 In support of the second claim, we show that Huh? meets the criteria 

原生 ␠of␠being␠a␠non-abelian␠group.␠We␠show␠that 

语料原文 ␠of␠a␠word␠in␠the␠sense␠of␠being␠a␠conventional␠lexical␠sign

### 8501 跨度 2 

合并 ␠of␠necessary␠and␠a␠sufficient␠sufficient␠condition␠condition␠for␠what␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠being|␠of|␠necessary|␠I|→1(79%) →3(53%) →3(56%)|␠of␠necessary
2|␠a␠non|␠and|␠a|␠a|→1(79%) →3(53%) →3(56%)|␠and␠a
3|-abel|␠sufficient|␠sufficient|␠sufficient|→1(79%) →3(53%) →3(56%)|␠sufficient␠sufficient
4|ian␠group|␠condition|␠condition|␠condition|→1(79%) →3(53%) →3(58%)|␠condition␠condition
5|.␠We|␠for|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠for␠what
6|␠show␠that|␠the|␠the|␠the|→1(79%) →3(53%) →3(55%)|␠the␠the

### 8502 跨度 2 

合并 ␠of␠␠a␠of␠the␠the␠␠that␠the␠the␠␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠being|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠
2|␠a␠non|␠a|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠a␠of
3|-abel|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|ian␠group|␠|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠␠that
5|.␠We|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠show␠that|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠that

### 8501 跨度 4 

合并 ␠of␠the␠for␠stated␠the␠that␠the␠The␠claim␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠being␠a␠non|␠of|␠the|␠stated|→1(86%) →3(73%) →2(56%)|␠of␠the␠for␠stated
2|-abelian␠group|␠the|␠that|␠The|→1(86%) →3(70%) →2(54%)|␠the␠that␠the␠The
3|.␠We␠show␠that|␠claim|␠that|␠the|→1(86%) →3(70%) →2(55%)|␠claim␠that␠the␠the

### 8502 跨度 4 

合并 ␠of␠necessary␠necessary1␠for..␠the␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠being␠a␠non|␠of|␠necessary|1|→1(81%) →3(74%) →3(59%)|␠of␠necessary␠necessary1
2|-abelian␠group|␠for|.|␠the|→1(81%) →3(75%) →3(59%)|␠for..␠the
3|.␠We␠show␠that|␠the|␠the|␠the|→1(81%) →3(73%) →3(59%)|␠the␠the␠the␠the

## 74 GUM_speech_data-5 

输入 More than 2,000 people, actually, installed these in their balconies, in 

原生 ␠the␠backyards,␠and␠in␠the␠parking␠lots␠of␠the␠city 

语料原文 ␠their␠schools␠and␠so␠on,␠to␠get␠a␠real-time␠sensor

### 8501 跨度 2 

合并 ␠the␠front␠yards␠of␠their␠their␠homes␠homes,␠What␠and␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠back|␠the|␠front|␠front|→1(79%) →3(53%) →3(64%)|␠the␠front
2|yards,|␠yards|␠of|␠of|→1(79%) →3(53%) →3(61%)|␠yards␠of
3|␠and␠in|␠their|␠their|␠houses|→1(79%) →3(53%) →3(59%)|␠their␠their
4|␠the␠parking|␠homes|␠homes|␠homes|→1(79%) →3(53%) →3(59%)|␠homes␠homes
5|␠lots␠of|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠What
6|␠the␠city|␠and|␠the|␠the|→1(79%) →3(53%) →3(59%)|␠and␠the

### 8502 跨度 2 

合并 ␠the␠front␠yards␠and␠in␠the␠back␠back␠yards␠␠of␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠back|␠the|␠front|␠front|→1(60%) →3(74%) →3(75%)|␠the␠front
2|yards,|␠yards|␠and|␠|→1(60%) →3(77%) →3(76%)|␠yards␠and
3|␠and␠in|␠in|␠the|␠|→1(60%) →3(78%) →3(78%)|␠in␠the
4|␠the␠parking|␠back|␠the|␠back|→1(60%) →3(78%) →3(77%)|␠back␠back
5|␠lots␠of|␠yards|␠the|␠|→1(60%) →3(78%) →3(78%)|␠yards␠
6|␠the␠city|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠

### 8501 跨度 4 

合并 ␠the␠front␠front␠their␠windows␠of␠their␠their␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠backyards,|␠the|␠front|␠their|→1(85%) →3(68%) →2(56%)|␠the␠front␠front␠their
2|␠and␠in␠the␠parking|␠windows|␠of|␠their|→1(85%) →3(72%) →2(55%)|␠windows␠of␠their␠their
3|␠lots␠of␠the␠city|␠the|␠the|␠the|→1(86%) →3(72%) →2(50%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠the,␠and␠and␠the,,␠the,,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠backyards,|␠the|,|␠and|→1(81%) →3(71%) →3(59%)|␠the,␠and␠and
2|␠and␠in␠the␠parking|␠the|,|␠the|→1(81%) →3(72%) →3(60%)|␠the,,␠the
3|␠lots␠of␠the␠city|,|,|␠the|→1(81%) →3(72%) →3(59%)|,,␠the␠the

## 75 GUM_textbook_alamo-52 

输入 The Fall of the Alamo, painted by Theodore Gentilz fewer than ten years after this pivotal 

原生 ␠battle,␠is␠a␠work␠of␠art␠that␠has␠been␠the␠subject 

语料原文 ␠moment␠in␠the␠Texas␠Revolution,␠depicts␠the␠183

### 8501 跨度 2 

合并 ␠battle␠of,␠the␠painting␠is␠a␠one␠of␠of␠the␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠battle,|␠battle|␠of|␠battle|→1(79%) →3(53%) →3(64%)|␠battle␠of
2|␠is␠a|,|␠the|␠the|→1(79%) →3(53%) →3(56%)|,␠the
3|␠work␠of|␠painting|␠is|␠was|→1(79%) →3(53%) →3(59%)|␠painting␠is
4|␠art␠that|␠a|␠one|␠one|→1(79%) →3(53%) →3(57%)|␠a␠one
5|␠has␠been|␠of|␠of|␠of|→1(79%) →3(53%) →3(57%)|␠of␠of
6|␠the␠subject|␠the|␠of|␠greatest|→1(79%) →3(53%) →3(58%)|␠the␠of

### 8502 跨度 2 

合并 ␠battle␠battle␠is␠the␠one␠the␠most␠the␠famous␠that␠painting␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠battle,|␠battle|␠battle|,|→1(60%) →3(77%) →3(75%)|␠battle␠battle
2|␠is␠a|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
3|␠work␠of|␠one|␠the|␠by|→1(60%) →3(78%) →3(77%)|␠one␠the
4|␠art␠that|␠most|␠the|␠|→1(60%) →3(77%) →3(77%)|␠most␠the
5|␠has␠been|␠famous|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠famous␠that
6|␠the␠subject|␠painting|␠the|␠|→1(60%) →3(78%) →3(77%)|␠painting␠

### 8501 跨度 4 

合并 ␠battle␠of␠the␠his,␠with␠the␠the␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠battle,␠is␠a|␠battle|␠of|␠his|→1(86%) →3(68%) →3(40%)|␠battle␠of␠the␠his
2|␠work␠of␠art␠that|,|␠with|␠the|→1(86%) →3(71%) →2(54%)|,␠with␠the␠the
3|␠has␠been␠the␠subject|␠the|␠the|␠the|→1(86%) →3(70%) →2(50%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠battle,␠battle␠battle␠took␠the␠the␠the␠place,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠battle,␠is␠a|␠battle|,|␠battle|→1(81%) →3(69%) →3(59%)|␠battle,␠battle␠battle
2|␠work␠of␠art␠that|␠took|␠the|␠the|→1(81%) →3(71%) →3(74%)|␠took␠the␠the␠the
3|␠has␠been␠the␠subject|␠place|,|␠the|→1(81%) →3(71%) →3(61%)|␠place,␠the␠the

## 76 GUM_news_imprisoned-11 

输入 I was basically hauled in and told that my mum had attacked the 

原生 ␠baby.␠I␠was␠18␠and␠I␠was␠in␠a 

语料原文 ␠church␠and␠that␠I␠needed␠to␠disconnect␠from␠her␠because␠she␠was

### 8501 跨度 2 

合并 ␠baby␠doctor␠and␠I␠was␠I␠in␠to␠be␠the␠in. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠baby.|␠baby|␠in|␠doctor|→1(79%) →3(53%) →3(68%)|␠baby␠doctor
2|␠I␠was|␠and|␠what|␠I|→1(79%) →3(53%) →3(60%)|␠and␠I
3|␠1|␠was|␠the|␠I|→1(79%) →3(53%) →3(57%)|␠was␠I
4|8␠and|␠in|␠to|␠to|→1(79%) →3(53%) →3(59%)|␠in␠to
5|␠I␠was|␠be|␠the|␠blame|→1(79%) →3(53%) →3(60%)|␠be␠the
6|␠in␠a|␠in|.|.|→1(79%) →3(53%) →3(59%)|␠in.

### 8502 跨度 2 

合并 ␠baby␠in␠the␠␠hospital␠in␠the␠␠hospital␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠baby.|␠baby|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠baby␠in
2|␠I␠was|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠
3|␠1|␠hospital|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠hospital␠in
4|8␠and|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠
5|␠I␠was|␠hospital|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠hospital␠that
6|␠in␠a|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠baby␠in␠in␠the␠the␠and␠and␠the␠the␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠baby.␠I␠was|␠baby|␠in|␠the|→1(85%) →3(68%) →3(48%)|␠baby␠in␠in␠the
2|␠18␠and|␠the|␠and|␠the|→1(86%) →3(71%) →2(53%)|␠the␠and␠and␠the
3|␠I␠was␠in␠a|␠the|␠that|␠the|→1(86%) →3(70%) →2(53%)|␠the␠that␠that␠the

### 8502 跨度 4 

合并 ␠baby,␠the␠the␠and␠the␠the␠the␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠baby.␠I␠was|␠baby|,|␠the|→1(80%) →3(71%) →3(60%)|␠baby,␠the␠the
2|␠18␠and|␠and|␠the|␠the|→1(81%) →3(72%) →3(67%)|␠and␠the␠the␠the
3|␠I␠was␠in␠a|␠the|,|␠the|→1(81%) →3(72%) →3(65%)|␠the,␠the␠the

## 77 GUM_speech_data-29 

输入 The medical industry says, "You really should call it bi 

原生 otech,␠not␠biomedicine."␠But␠what␠does␠that␠mean 

语料原文 omed.taiwan␠because␠bio␠and␠med␠are␠different␠things."

### 8501 跨度 2 

合并 otechotechnology,␠now␠do␠it␠really␠really␠need␠what␠is␠is 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|otech,|otech|otechnology|otechnology|→1(79%) →3(57%) →3(59%)|otechotechnology
2|␠not␠bi|,|␠what|␠I|→1(79%) →3(53%) →3(58%)|,␠now
3|omedicine|␠do|␠it|␠you|→1(79%) →3(53%) →3(57%)|␠do␠it
4|."␠But|␠really|␠really|␠really|→1(79%) →3(53%) →3(58%)|␠really␠really
5|␠what␠does|␠need|␠it|␠what|→1(79%) →3(53%) →3(57%)|␠need␠what
6|␠that␠mean|␠is|␠is|␠is|→1(79%) →3(53%) →3(57%)|␠is␠is

### 8502 跨度 2 

合并 otechotech␠because␠␠"␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|otech,|otech|otech|␠|→1(59%) →3(48%) →3(48%)|otechotech
2|␠not␠bi|␠because|␠the|␠|→1(60%) →3(78%) →3(78%)|␠because␠
3|omedicine|␠"|␠the|␠|→1(60%) →3(78%) →3(77%)|␠"␠the
4|."␠But|␠|␠the|␠to|→1(60%) →3(78%) →3(76%)|␠␠the
5|␠what␠does|␠|␠the|␠|→1(60%) →3(78%) →3(77%)|␠␠the
6|␠that␠mean|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the

### 8501 跨度 4 

合并 otechotechnologyotechnologyotechnology,"␠the␠the␠the␠so␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|otech,␠not␠bi|otech|otechnology|otechnology|→1(85%) →3(70%) →2(51%)|otechotechnologyotechnologyotechnology
2|omedicine."␠But|,"|␠the|␠the|→1(85%) →3(72%) →3(68%)|,"␠the␠the␠the
3|␠what␠does␠that␠mean|␠so|␠the|␠the|→1(86%) →3(69%) →2(54%)|␠so␠the␠the␠the

### 8502 跨度 4 

合并 otechotechotech␠is,,␠to␠to␠the␠the␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|otech,␠not␠bi|otech|otech|␠is|→1(78%) →2(50%) →3(59%)|otechotechotech␠is
2|omedicine."␠But|,|,|␠to|→1(81%) →3(69%) →3(59%)|,,␠to␠to
3|␠what␠does␠that␠mean|␠the|␠the|␠to|→1(81%) →3(73%) →3(60%)|␠the␠the␠to␠to

## 78 GUM_textbook_anthropology-37 

输入 At some point in an English speaker’s childhood, someone explicitly told 

原生 ␠them␠that␠they␠were␠going␠to␠be␠a␠writer.␠This␠was 

语料原文 ␠them␠the␠difference␠between␠a␠question␠mark␠and␠an␠exclamation␠point

### 8501 跨度 2 

合并 ␠them’s␠that␠they␠“␠“should.␠“␠they”” 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠them␠that|␠them|’s|␠them|→1(79%) →3(53%) →3(56%)|␠them’s
2|␠they␠were|␠that|␠they|␠they|→1(79%) →3(53%) →3(58%)|␠that␠they
3|␠going␠to|␠“|␠“|␠they|→1(79%) →3(53%) →3(57%)|␠“␠“
4|␠be␠a|should|”|.|→1(79%) →3(53%) →3(57%)|should.
5|␠writer.|␠“|␠the|␠they|→1(79%) →3(53%) →3(57%)|␠“␠they
6|␠This␠was|”|”|.|→1(79%) →3(54%) →3(57%)|””

### 8502 跨度 2 

合并 ␠them␠the␠“␠the␠“␠that␠the␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠them␠that|␠them|␠the|␠|→1(60%) →3(78%) →3(77%)|␠them␠the
2|␠they␠were|␠“|␠the|␠|→1(60%) →3(78%) →3(78%)|␠“␠the
3|␠going␠to|␠“|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠“␠that
4|␠be␠a|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠writer.|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠This␠was|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠them␠them␠them␠them␠them␠that␠that␠they␠they␠to␠they␠they 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠them␠that␠they␠were|␠them|␠them|␠them|→1(86%) →3(69%) →2(56%)|␠them␠them␠them␠them
2|␠going␠to␠be␠a|␠them|␠that|␠they|→1(86%) →3(70%) →2(56%)|␠them␠that␠that␠they
3|␠writer.␠This␠was|␠they|␠to|␠they|→1(86%) →3(70%) →2(56%)|␠they␠to␠they␠they

### 8502 跨度 4 

合并 ␠them␠them,␠to␠“,,␠to␠and,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠them␠that␠they␠were|␠them|␠them|␠to|→1(81%) →3(71%) →3(72%)|␠them␠them,␠to
2|␠going␠to␠be␠a|␠“|,|␠to|→1(81%) →3(72%) →3(73%)|␠“,,␠to
3|␠writer.␠This␠was|␠and|,|␠to|→1(81%) →3(73%) →3(74%)|␠and,␠to␠to

## 79 GUM_news_imprisoned-13 

输入 Paris claims that she was kept at Flag Land Base in Clearwater, 

原生 ␠Florida,␠for␠10␠days.␠She␠claims␠that␠she 

语料原文 ␠Florida␠until␠she␠was␠eighteen␠and␠then␠transferred␠to␠the␠Freew

### 8501 跨度 2 

合并 ␠Florida␠Florida,␠United␠was␠the␠the␠was␠claimed␠was␠to␠I 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Florida,|␠Florida|␠Florida|␠Florida|→1(79%) →3(52%) →3(60%)|␠Florida␠Florida
2|␠for␠|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠United
3|10|␠was|␠the|␠was|→1(79%) →3(53%) →3(59%)|␠was␠the
4|␠days.|␠the|␠is|␠she|→1(79%) →3(53%) →3(63%)|␠the␠was
5|␠She␠claims|␠claimed|␠in|␠was|→1(79%) →3(53%) →3(61%)|␠claimed␠was
6|␠that␠she|␠to|␠what|␠I|→1(79%) →3(53%) →3(58%)|␠to␠I

### 8502 跨度 2 

合并 ␠Florida␠Florida,␠␠for␠the␠␠␠␠of␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Florida,|␠Florida|␠Florida|␠Florida|→1(60%) →3(71%) →3(76%)|␠Florida␠Florida
2|␠for␠|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
3|10|␠for|␠the|␠|→1(60%) →3(78%) →3(78%)|␠for␠the
4|␠days.|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠
5|␠She␠claims|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠of
6|␠that␠she|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida␠Florida 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Florida,␠for␠|␠Florida|␠Florida|␠Florida|→1(86%) →3(68%) →2(56%)|␠Florida␠Florida␠Florida␠Florida
2|10␠days.|␠Florida|␠Florida|␠Florida|→1(86%) →3(71%) →2(56%)|␠Florida␠Florida␠Florida␠Florida
3|␠She␠claims␠that␠she|␠Florida|␠Florida|␠Florida|→1(86%) →3(70%) →2(56%)|␠Florida␠Florida␠Florida␠Florida

### 8502 跨度 4 

合并 ␠Florida␠Florida11␠for␠for11␠.11 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠Florida,␠for␠|␠Florida|␠Florida|1|→1(81%) →3(71%) →3(59%)|␠Florida␠Florida11
2|10␠days.|␠for|␠for|1|→1(81%) →3(75%) →3(66%)|␠for␠for11
3|␠She␠claims␠that␠she|␠|.|1|→1(81%) →3(73%) →3(61%)|␠.11

## 80 GUM_textbook_history-33 

输入 Flourishing along the hot Gulf Coast of Mexico from about 1200 to about 40 

原生 00␠years␠ago,␠the␠Olmec␠civilization␠was␠a 

语料原文 0␠BCE,␠the␠Olmec␠produced␠a␠number␠of␠major

### 8501 跨度 2 

合并 00␠years␠years␠ago␠ago,␠some␠is␠is␠the␠is 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00|0|0|0|→1(79%) →3(53%) →3(57%)|00
2|␠years␠ago|␠years|␠years|␠years|→1(79%) →3(53%) →3(57%)|␠years␠years
3|,␠the|␠ago|␠ago|␠ago|→1(79%) →3(53%) →3(58%)|␠ago␠ago
4|␠Olm|,|␠what|␠an|→1(79%) →3(53%) →3(56%)|,␠some
5|ec␠civilization|␠is|␠is|␠ancient|→1(79%) →3(53%) →3(59%)|␠is␠is
6|␠was␠a|␠the|␠is|otope|→1(79%) →3(53%) →3(58%)|␠the␠is

### 8502 跨度 2 

合并 00␠ago,␠is␠the␠␠of␠␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00|0|␠years|0|→1(60%) →3(78%) →3(78%)|00
2|␠years␠ago|␠ago|␠the|␠|→1(60%) →3(78%) →3(78%)|␠ago,
3|,␠the|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
4|␠Olm|␠|␠the|␠of|→1(60%) →3(76%) →3(76%)|␠␠of
5|ec␠civilization|␠|␠that|␠of|→1(60%) →3(77%) →3(76%)|␠␠that
6|␠was␠a|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 000␠A0␠is␠is␠the␠the␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00␠years␠ago|0|0|␠A|→1(86%) →3(66%) →2(56%)|000␠A
2|,␠the␠Olm|0|␠is|␠the|→1(86%) →3(65%) →2(54%)|0␠is␠is␠the
3|ec␠civilization␠was␠a|␠the|␠of|␠the|→1(86%) →3(71%) →2(55%)|␠the␠of␠of␠the

### 8502 跨度 4 

合并 0␠years␠B␠B␠C␠C␠C␠C␠D␠is␠is␠D 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00␠years␠ago|0|␠years|␠B|→1(81%) →3(78%) →3(59%)|0␠years␠B␠B
2|,␠the␠Olm|␠C|␠C|␠C|→1(81%) →3(73%) →3(59%)|␠C␠C␠C␠C
3|ec␠civilization␠was␠a|␠D|␠is|␠D|→1(81%) →3(73%) →3(60%)|␠D␠is␠is␠D

## 81 GUM_textbook_alamo-37 

输入 Now more cautious, delegates to the Consultation of 1835 at San Felipe de Austin voted against declaring independence, instead 

原生 ␠opting␠for␠a␠constitutional␠monarchy.␠The␠delegates␠were␠not␠prepared␠to 

语料原文 ␠drafting␠a␠statement,␠which␠became␠known␠as␠the␠Declaration␠of␠Causes

### 8501 跨度 2 

合并 ␠opting␠they␠to␠to␠remain␠the␠in␠to␠the␠state␠of␠government 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠opting␠for|␠opting|␠to|␠opting|→1(79%) →3(53%) →3(56%)|␠opting␠they
2|␠a␠constitutional|␠to|␠to|␠instead|→1(79%) →3(52%) →3(59%)|␠to␠to
3|␠monarchy.|␠remain|␠the|␠postpone|→1(79%) →3(53%) →3(59%)|␠remain␠the
4|␠The␠delegates|␠in|.|␠to|→1(79%) →3(53%) →3(56%)|␠in␠to
5|␠were␠not|␠the|␠was|␠state|→1(79%) →3(53%) →3(56%)|␠the␠state
6|␠prepared␠to|␠of|␠government|␠government|→1(79%) →3(53%) →3(56%)|␠of␠government

### 8502 跨度 2 

合并 ␠opting␠the␠to␠to␠"␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠opting␠for|␠opting|␠the|␠|→1(60%) →3(77%) →3(77%)|␠opting␠the
2|␠a␠constitutional|␠to|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠to␠to
3|␠monarchy.|␠"|␠the|␠|→1(60%) →3(77%) →3(77%)|␠"␠the
4|␠The␠delegates|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
5|␠were␠not|␠|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠␠the
6|␠prepared␠to|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠opting␠the␠they␠they␠to␠to␠to␠to␠remain␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠opting␠for␠a␠constitutional|␠opting|␠the|␠they|→1(86%) →3(73%) →2(55%)|␠opting␠the␠they␠they
2|␠monarchy.␠The␠delegates|␠to|␠to|␠to|→1(86%) →3(69%) →2(56%)|␠to␠to␠to␠to
3|␠were␠not␠prepared␠to|␠remain|␠the|␠the|→1(86%) →3(70%) →2(54%)|␠remain␠the␠the␠the

### 8502 跨度 4 

合并 ␠opting,,,␠or␠the␠to␠to␠the,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠opting␠for␠a␠constitutional|␠opting|,|,|→1(81%) →3(72%) →3(61%)|␠opting,,,
2|␠monarchy.␠The␠delegates|␠or|␠the|␠to|→1(81%) →3(71%) →3(64%)|␠or␠the␠to␠to
3|␠were␠not␠prepared␠to|␠the|,|␠to|→1(81%) →3(71%) →3(62%)|␠the,␠to␠to

## 82 GUM_speech_data-34 

输入 Just by saying "Taiwan can help", we mean specifically, 17, 18, 

原生 ␠19,␠20,␠21, 

语料原文 ␠which␠is␠the␠availability␠of␠reliable␠data␠that␠people␠from␠across␠sectors

### 8501 跨度 2 

合并 ␠␠or␠␠more␠␠people␠who␠who␠are␠the␠in␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠1|␠|␠or|␠or|→1(79%) →3(53%) →3(57%)|␠␠or
2|9,|␠|␠are|␠more|→1(79%) →3(53%) →3(57%)|␠␠more
3|␠2|␠|␠people|␠people|→1(79%) →3(53%) →3(56%)|␠␠people
4|0,|␠who|␠who|␠who|→1(79%) →3(53%) →3(56%)|␠who␠who
5|␠2|␠are|␠the|␠live|→1(79%) →3(53%) →3(56%)|␠are␠the
6|1,|␠in|␠in|␠in|→1(79%) →3(53%) →3(55%)|␠in␠in

### 8502 跨度 2 

合并 ␠␠119␠the␠people␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠1|␠|␠or|␠|→1(60%) →3(78%) →3(78%)|␠␠
2|9,|1|␠the|1|→1(60%) →3(78%) →3(78%)|11
3|␠2|9|␠the|␠|→1(60%) →3(78%) →3(78%)|9␠the
4|0,|␠people|␠the|␠|→1(60%) →3(78%) →3(78%)|␠people␠the
5|␠2|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|1,|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠␠␠or␠or␠11␠more␠people␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠19,|␠|␠|␠or|→1(86%) →3(69%) →2(56%)|␠␠␠or␠or
2|␠20,|␠|1|␠more|→1(86%) →3(66%) →2(56%)|␠11␠more
3|␠21,|␠people|␠that|␠the|→1(86%) →3(72%) →2(56%)|␠people␠that␠the␠the

### 8502 跨度 4 

合并 ␠␠or␠or␠or␠more␠more␠more1.... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠19,|␠|␠or|␠or|→1(81%) →3(72%) →3(61%)|␠␠or␠or␠or
2|␠20,|␠more|␠more|1|→1(81%) →3(71%) →3(61%)|␠more␠more␠more1
3|␠21,|.|.|.|→1(81%) →3(73%) →3(60%)|....

## 83 GUM_textbook_alamo-21 

输入 To demonstrate loyalty to their adopted country, a force led by Stephen Austin 

原生 ␠and␠John␠Smith,␠led␠by␠a␠group␠of␠20 

语料原文 ␠hastened␠to␠Nacogdoches␠to␠support␠the␠Mexican

### 8501 跨度 2 

合并 ␠and␠a␠on␠on␠a␠journey␠␠to␠Texas␠Texas.␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠John|␠and|␠what|␠embarked|→1(79%) →3(53%) →3(56%)|␠and␠a
2|␠Smith,|␠on|␠the|␠on|→1(79%) →3(53%) →3(57%)|␠on␠on
3|␠led␠by|␠a|.|␠journey|→1(79%) →3(53%) →3(57%)|␠a␠journey
4|␠a␠group|␠|␠to|␠to|→1(79%) →3(53%) →3(56%)|␠␠to
5|␠of␠|␠Texas|␠Texas|␠Texas|→1(79%) →3(53%) →3(57%)|␠Texas␠Texas
6|20|.|␠what|␠American|→1(79%) →3(53%) →3(56%)|.␠what

### 8502 跨度 2 

合并 ␠and␠␠␠the1␠the␠␠␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠John|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠
2|␠Smith,|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠the
3|␠led␠by|1|␠the|␠of|→1(60%) →3(77%) →3(77%)|1␠the
4|␠a␠group|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠
5|␠of␠|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
6|20|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠and␠the␠the␠to␠Texas␠the␠the␠Texas␠Republic␠was␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠John␠Smith,|␠and|␠the|␠to|→1(86%) →3(72%) →2(56%)|␠and␠the␠the␠to
2|␠led␠by␠a␠group|␠Texas|␠the|␠Texas|→1(86%) →3(71%) →2(54%)|␠Texas␠the␠the␠Texas
3|␠of␠20|␠Republic|␠was|␠the|→1(86%) →3(67%) →3(47%)|␠Republic␠was␠the␠the

### 8502 跨度 4 

合并 ␠and␠to␠to␠to␠the␠,␠and␠to␠the␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠John␠Smith,|␠and|␠to|␠to|→1(81%) →3(71%) →3(77%)|␠and␠to␠to␠to
2|␠led␠by␠a␠group|␠the|␠|␠and|→1(81%) →3(71%) →3(75%)|␠the␠,␠and
3|␠of␠20|␠to|␠the|␠to|→1(81%) →3(71%) →3(69%)|␠to␠the␠to␠to

## 84 GUM_academic_huh-23 

输入 repair is initiated not by the speaker of the first turn but by the other participant (“other-initiated”), and the 

原生 ␠speaker␠of␠the␠first␠turn␠is␠not␠required␠to␠respond␠to␠the 

语料原文 ␠repair␠initiator␠signals␠that␠there␠is␠a␠problem,␠but␠it␠leaves

### 8501 跨度 2 

合并 ␠speaker␠speaker␠of␠who␠the␠the␠other␠other␠turn␠one␠is␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠speaker␠of|␠speaker|␠speaker|␠speaker|→1(79%) →3(52%) →3(60%)|␠speaker␠speaker
2|␠the␠first|␠of|␠what|␠“|→1(79%) →3(52%) →3(56%)|␠of␠who
3|␠turn␠is|␠the|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠the␠the
4|␠not␠required|␠other|␠other|␠other|→1(79%) →3(52%) →3(56%)|␠other␠other
5|␠to␠respond|␠turn|␠one|␠speaker|→1(79%) →3(53%) →3(57%)|␠turn␠one
6|␠to␠the|␠is|␠what|␠what|→1(79%) →3(53%) →3(56%)|␠is␠what

### 8502 跨度 2 

合并 ␠speaker␠that␠is␠the␠“␠to␠initiate␠the␠the␠the␠turn␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠speaker␠of|␠speaker|␠that|␠on|→1(60%) →3(78%) →3(77%)|␠speaker␠that
2|␠the␠first|␠is|␠the|␠|→1(60%) →3(78%) →3(77%)|␠is␠the
3|␠turn␠is|␠“|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠“␠to
4|␠not␠required|␠initiate|␠that|␠to|→1(60%) →3(77%) →3(77%)|␠initiate␠the
5|␠to␠respond|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
6|␠to␠the|␠turn|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠turn␠that

### 8501 跨度 4 

合并 ␠speaker␠speaker␠speaker␠speaker␠is␠the␠the␠that␠one␠that␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠speaker␠of␠the␠first|␠speaker|␠speaker|␠speaker|→1(84%) →3(66%) →2(52%)|␠speaker␠speaker␠speaker␠speaker
2|␠turn␠is␠not␠required|␠is|␠the|␠that|→1(85%) →3(70%) →2(56%)|␠is␠the␠the␠that
3|␠to␠respond␠to␠the|␠one|␠that|␠the|→1(85%) →3(68%) →2(55%)|␠one␠that␠of␠the

### 8502 跨度 4 

合并 ␠speaker␠on␠the␠the␠second,␠the␠the␠speaker␠on␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠speaker␠of␠the␠first|␠speaker|␠on|␠the|→1(79%) →3(73%) →3(62%)|␠speaker␠on␠the␠the
2|␠turn␠is␠not␠required|␠second|,|␠the|→1(81%) →3(72%) →3(67%)|␠second,␠the␠the
3|␠to␠respond␠to␠the|␠speaker|␠on|␠the|→1(81%) →3(72%) →3(69%)|␠speaker␠on␠the␠the

## 85 GUM_academic_huh-17 

输入 We observe that this item fulfils a crucial need shared by all languages – the efficient signalling of problems of hearing and understanding 

原生 .␠The␠paper␠presents␠a␠novel␠approach␠to␠the␠problem␠of␠understanding 

语料原文 ␠–␠and␠we␠propose␠that␠its␠form␠is␠constrained␠by␠selective␠pressures

### 8501 跨度 2 

合并 .␠speech␠and␠sound,␠the␠language␠language,.␠The␠is 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The|.|␠what|␠speech|→1(79%) →3(53%) →3(56%)|.␠speech
2|␠paper␠presents|␠and|␠sound|␠we|→1(79%) →3(53%) →3(57%)|␠and␠sound
3|␠a␠novel|,|␠the|␠the|→1(79%) →3(53%) →3(59%)|,␠the
4|␠approach␠to|␠language|␠of|␠language|→1(79%) →3(52%) →3(59%)|␠language␠language
5|␠the␠problem|,|.|.|→1(79%) →3(53%) →3(56%)|,.
6|␠of␠understanding|␠The|␠is|␠we|→1(79%) →3(53%) →3(56%)|␠The␠is

### 8502 跨度 2 

合并 .␠the ␠that␠the␠the␠language␠that␠which␠the␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠the
2|␠paper␠presents| |␠that|␠of|→1(60%) →3(78%) →3(78%)| ␠that
3|␠a␠novel|␠the|␠the|,|→1(60%) →3(78%) →3(77%)|␠the␠the
4|␠approach␠to|␠language|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠language␠that
5|␠the␠problem|␠which|␠the|␠|→1(60%) →3(78%) →3(78%)|␠which␠the
6|␠of␠understanding|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the

### 8501 跨度 4 

合并 ....␠The..␠to.␠that␠that␠The 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The␠paper␠presents|.|.|.|→1(86%) →3(73%) →2(55%)|....
2|␠a␠novel␠approach␠to|␠The|.|␠to|→1(86%) →3(70%) →2(56%)|␠The..␠to
3|␠the␠problem␠of␠understanding|.|␠that|␠The|→1(86%) →3(71%) →2(55%)|.␠that␠that␠The

### 8502 跨度 4 

合并 ....␠The␠the.␠to␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠The␠paper␠presents|.|.|.|→1(81%) →3(79%) →3(60%)|....
2|␠a␠novel␠approach␠to|␠The|␠the|␠to|→1(81%) →3(74%) →3(59%)|␠The␠the.␠to
3|␠the␠problem␠of␠understanding|␠the|,|␠the|→1(81%) →3(72%) →3(59%)|␠the,␠the␠the

## 86 GUM_textbook_history-39 

输入 It was the Olmec who worshipped a rain god, a maize god, and the feathered serpent so important in the future pan 

原生 theon␠of␠the␠Maya.␠The␠Olmec␠were␠the␠first 

语料原文 theons␠of␠the␠Aztecs␠(who␠called␠him␠Qu

### 8501 跨度 2 

合并 theontheon␠of␠I␠the?␠May␠was␠the.␠The␠was 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|theon␠of|theon|theon|theon|→1(78%) →3(60%) →3(60%)|theontheon
2|␠the␠Maya|␠of|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠of␠I
3|.␠The|␠the|?|?|→1(79%) →3(53%) →3(57%)|␠the?
4|␠Olm|␠May|'s|␠was|→1(79%) →3(53%) →3(59%)|␠May␠was
5|ec␠were|␠the|.|.|→1(79%) →3(53%) →3(60%)|␠the.
6|␠the␠first|␠The|␠of|␠was|→1(79%) →3(53%) →3(58%)|␠The␠was

### 8502 跨度 2 

合并 theontheon␠of␠␠M␠Mesoesoamericanamerican␠civilization. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|theon␠of|theon|theon|theon|→1(55%) →3(49%) →3(46%)|theontheon
2|␠the␠Maya|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠
3|.␠The|␠M|␠M|␠M|→1(60%) →3(71%) →3(74%)|␠M␠M
4|␠Olm|eso|eso|eso|→1(55%) →3(54%) →3(51%)|esoeso
5|ec␠were|american|american|american|→1(52%) →3(62%) →3(68%)|americanamerican
6|␠the␠first|␠civilization|␠that|.|→1(60%) →3(76%) →3(76%)|␠civilization.

### 8501 跨度 4 

合并 theontheontheontheonon␠of␠the␠the␠the␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|theon␠of␠the␠Maya|theon|theon|theon|→1(71%) →3(67%) →3(80%)|theontheontheontheon
2|.␠The␠Olm|on|␠of|␠the|→1(85%) →3(72%) →3(52%)|on␠of␠the␠the
3|ec␠were␠the␠first|␠the|␠of|␠the|→1(86%) →3(71%) →3(50%)|␠the␠of␠of␠the

### 8502 跨度 4 

合并 theon,␠the␠the␠and␠of␠the␠the␠the,.␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|theon␠of␠the␠Maya|theon|,|␠the|→1(77%) →2(54%) →3(59%)|theon,␠the␠the
2|.␠The␠Olm|␠and|␠of|␠the|→1(81%) →3(59%) →3(59%)|␠and␠of␠the␠the
3|ec␠were␠the␠first|␠the|,|␠the|→1(81%) →3(58%) →3(59%)|␠the,.␠the

## 87 GUM_speech_data-28 

输入 We have single websites like this, CI for Collective Intelligence, AI for AI Taiwan, SI 

原生 ␠for␠Social␠Innovation,␠and␠so␠on.␠We␠are␠looking␠for 

语料原文 ␠for␠Social␠Innovation,␠Smart␠Taiwan␠for␠the␠Smart␠Taiwan␠plan,

### 8501 跨度 2 

合并 ␠for␠for␠Social␠Software␠Innovation␠Innovation,␠Taiwan␠and␠etc,␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠for␠Social|␠for|␠for|␠for|→1(79%) →3(53%) →3(58%)|␠for␠for
2|␠Innovation,|␠Social|␠Software|␠Software|→1(79%) →3(52%) →3(69%)|␠Social␠Software
3|␠and␠so|␠Innovation|␠Innovation|␠Innovation|→1(79%) →3(53%) →3(57%)|␠Innovation␠Innovation
4|␠on.|,|␠Taiwan|␠Taiwan|→1(79%) →3(53%) →3(56%)|,␠Taiwan
5|␠We␠are|␠and|␠etc|␠I|→1(79%) →3(53%) →3(57%)|␠and␠etc
6|␠looking␠for|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠what

### 8502 跨度 2 

合并 ␠for␠for␠Software␠the␠Industry␠is␠and␠the␠S␠and␠I␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠for␠Social|␠for|␠for|␠|→1(60%) →3(76%) →3(77%)|␠for␠for
2|␠Innovation,|␠Software|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠Software␠the
3|␠and␠so|␠Industry|␠the|␠|→1(60%) →3(78%) →3(78%)|␠Industry␠is
4|␠on.|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠the
5|␠We␠are|␠S|␠the|␠and|→1(60%) →3(78%) →3(78%)|␠S␠and
6|␠looking␠for|␠I|␠the|␠|→1(60%) →3(78%) →3(77%)|␠I␠the

### 8501 跨度 4 

合并 ␠for␠for␠for␠for␠Social␠is␠is␠the␠for␠for␠for␠for 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠for␠Social␠Innovation,|␠for|␠for|␠for|→1(85%) →3(73%) →2(56%)|␠for␠for␠for␠for
2|␠and␠so␠on.|␠Social|␠is|␠the|→1(85%) →3(73%) →2(54%)|␠Social␠is␠is␠the
3|␠We␠are␠looking␠for|␠for|␠for|␠for|→1(86%) →3(72%) →2(56%)|␠for␠for␠for␠for

### 8502 跨度 4 

合并 ␠for␠for␠for␠for␠Social,,␠the␠and␠for␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠for␠Social␠Innovation,|␠for|␠for|␠for|→1(81%) →3(62%) →3(59%)|␠for␠for␠for␠for
2|␠and␠so␠on.|␠Social|,|␠the|→1(81%) →3(72%) →3(59%)|␠Social,,␠the
3|␠We␠are␠looking␠for|␠and|␠for|␠the|→1(81%) →3(72%) →3(59%)|␠and␠for␠the␠the

## 88 GUM_letter_gorbachev-10 

输入 In particular, there is a danger that you may follow us 

原生 ␠and␠be␠misled␠by␠the␠information␠that␠we␠provide.␠We␠do 

语料原文 ␠in␠allowing␠most␠of␠the␠rent␠of␠land␠to␠be␠collected␠privately

### 8501 跨度 2 

合并 ␠and␠down␠the␠is␠wrong␠to␠the␠is␠the␠to␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠be|␠and|␠what|␠down|→1(79%) →3(53%) →3(56%)|␠and␠down
2|␠misled␠by|␠the|␠is|␠we|→1(79%) →3(53%) →3(59%)|␠the␠is
3|␠the␠information|␠wrong|␠to|.|→1(79%) →3(53%) →3(57%)|␠wrong␠to
4|␠that␠we|␠the|␠is|␠we|→1(79%) →3(53%) →3(57%)|␠the␠is
5|␠provide.|␠the|␠to|.|→1(79%) →3(53%) →3(57%)|␠the␠to
6|␠We␠do|␠the|␠the|␠we|→1(79%) →3(53%) →3(57%)|␠the␠the

### 8502 跨度 2 

合并 ␠and␠␠␠the␠␠of␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠be|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠
2|␠misled␠by|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
3|␠the␠information|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠of
4|␠that␠we|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠provide.|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠We␠do|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠and␠the␠the␠your␠the␠to␠the␠the␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠be␠misled␠by|␠and|␠the|␠your|→1(86%) →3(72%) →2(51%)|␠and␠the␠the␠your
2|␠the␠information␠that␠we|␠the|␠to|␠the|→1(86%) →3(71%) →2(55%)|␠the␠to␠the␠the
3|␠provide.␠We␠do|␠the|␠the|␠the|→1(86%) →3(71%) →2(53%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠and,␠to␠to␠the,,␠to␠or,,␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠be␠misled␠by|␠and|,|␠to|→1(81%) →3(72%) →3(62%)|␠and,␠to␠to
2|␠the␠information␠that␠we|␠the|,|␠to|→1(81%) →3(72%) →3(61%)|␠the,,␠to
3|␠provide.␠We␠do|␠or|,|␠to|→1(81%) →3(72%) →3(67%)|␠or,,␠to

## 89 GUM_textbook_alamo-38 

输入 They selected Henry Smith, leader of the Independence Party, as governor of Texas and placed Sam Houston, 

原生 ␠a␠former␠captain␠of␠the␠Texas␠Revolution,␠as␠his␠lieutenant. 

语料原文 ␠a␠former␠soldier␠who␠had␠been␠a␠congressman␠and␠governor␠of␠Tennessee

### 8501 跨度 2 

合并 ␠a␠leader␠of␠of␠the’s␠Republic.␠The␠was␠elected. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠former|␠a|␠leader|␠leader|→1(79%) →3(52%) →3(62%)|␠a␠leader
2|␠captain␠of|␠of|␠of|␠of|→1(79%) →3(53%) →3(57%)|␠of␠of
3|␠the␠Texas|␠the|'s|’s|→1(79%) →3(52%) →3(56%)|␠the’s
4|␠Revolution,|␠Republic|.|.|→1(79%) →3(52%) →3(57%)|␠Republic.
5|␠as␠his|␠The|␠was|␠was|→1(79%) →3(53%) →3(56%)|␠The␠was
6|␠lieutenant.|␠elected|.|␠president|→1(79%) →3(53%) →3(56%)|␠elected.

### 8502 跨度 2 

合并 ␠a␠a␠former␠former␠Texas␠the␠United␠United␠States␠States,␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠former|␠a|␠the|␠a|→1(60%) →3(77%) →3(76%)|␠a␠a
2|␠captain␠of|␠former|␠that|␠of|→1(60%) →3(77%) →3(76%)|␠former␠former
3|␠the␠Texas|␠Texas|␠the|␠the|→1(60%) →3(76%) →3(76%)|␠Texas␠the
4|␠Revolution,|␠United|␠United|␠United|→1(60%) →3(77%) →3(77%)|␠United␠United
5|␠as␠his|␠States|␠States|␠States|→1(60%) →3(78%) →3(78%)|␠States␠States
6|␠lieutenant.|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠

### 8501 跨度 4 

合并 ␠a␠leader␠leader␠leader␠of␠the␠the␠the␠United␠State␠State␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠former␠captain␠of|␠a|␠leader|␠leader|→1(86%) →3(67%) →3(52%)|␠a␠leader␠leader␠leader
2|␠the␠Texas␠Revolution,|␠of|␠the|␠the|→1(86%) →3(71%) →3(50%)|␠of␠the␠the␠the
3|␠as␠his␠lieutenant.|␠United|␠State|␠the|→1(85%) →3(77%) →3(54%)|␠United␠State␠State␠the

### 8502 跨度 4 

合并 ␠a␠leader␠leader␠the␠state.␠the␠the␠␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠a␠former␠captain␠of|␠a|␠leader|␠the|→1(81%) →3(71%) →3(75%)|␠a␠leader␠leader␠the
2|␠the␠Texas␠Revolution,|␠state|.|␠the|→1(81%) →3(71%) →3(68%)|␠state.␠the␠the
3|␠as␠his␠lieutenant.|␠|␠the|␠the|→1(81%) →3(70%) →3(66%)|␠␠the␠the␠the

## 90 GUM_speech_data-40 

输入 To me, it means the shift from IT or ICT to digital, the shift from the 

原生 ␠traditional␠to␠the␠digital,␠the␠shift␠from␠the␠physical␠to␠the 

语料原文 ␠sectors␠separately␠as␠attack␠or␠an␠innovation,␠or␠whatever,␠into

### 8501 跨度 2 

合并 ␠traditional␠digital␠to␠to␠the␠digital␠future␠future.␠what␠I␠it 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠traditional␠to|␠traditional|␠of|␠past|→1(79%) →3(52%) →3(65%)|␠traditional␠digital
2|␠the␠digital|␠to|␠to|␠to|→1(79%) →3(53%) →3(59%)|␠to␠to
3|,␠the|␠the|␠the|␠digital|→1(79%) →3(53%) →3(60%)|␠the␠digital
4|␠shift␠from|␠future|␠future|␠future|→1(79%) →3(53%) →3(56%)|␠future␠future
5|␠the␠physical|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠what
6|␠to␠the|␠I|␠it|␠it|→1(79%) →3(53%) →3(57%)|␠I␠it

### 8502 跨度 2 

合并 ␠traditional␠that␠to␠the␠digital␠that.␠␠digital␠that␠digital␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠traditional␠to|␠traditional|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠traditional␠that
2|␠the␠digital|␠to|␠the|␠|→1(60%) →3(77%) →3(77%)|␠to␠the
3|,␠the|␠digital|␠that|␠that|→1(60%) →3(78%) →3(78%)|␠digital␠that
4|␠shift␠from|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠
5|␠the␠physical|␠digital|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠digital␠that
6|␠to␠the|␠digital|␠the|␠|→1(60%) →3(78%) →3(78%)|␠digital␠that

### 8501 跨度 4 

合并 ␠traditional␠is␠is␠I␠to␠to␠to␠to␠the␠digital.␠digital 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠traditional␠to␠the␠digital|␠traditional|␠is|␠I|→1(85%) →3(69%) →2(53%)|␠traditional␠is␠is␠I
2|,␠the␠shift␠from|␠to|␠to|␠to|→1(86%) →3(72%) →2(56%)|␠to␠to␠to␠to
3|␠the␠physical␠to␠the|␠the|␠digital|␠digital|→1(86%) →3(72%) →2(56%)|␠the␠digital.␠digital

### 8502 跨度 4 

合并 ␠traditional,␠the␠the␠to␠to␠to␠to␠the,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠traditional␠to␠the␠digital|␠traditional|,|␠the|→1(81%) →3(73%) →3(59%)|␠traditional,␠the␠the
2|,␠the␠shift␠from|␠to|␠to|␠to|→1(81%) →3(72%) →3(59%)|␠to␠to␠to␠to
3|␠the␠physical␠to␠the|␠the|,|,|→1(81%) →3(71%) →3(59%)|␠the,,,

## 91 GUM_academic_huh-25 

输入 Extracts 2 and 3 show structurally identical sequences in two other languages: Siwu, a 

原生 ␠language␠spoken␠in␠the␠Xinjiang␠region␠of␠China,␠and␠the 

语料原文 ␠Kwa␠language␠spoken␠in␠Ghana,␠and␠Lao,␠a

### 8501 跨度 2 

合并 ␠language␠of␠spoken␠spoken␠in␠by␠the␠mountain␠people␠people␠of␠I 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠language␠spoken|␠language|␠of|␠language|→1(79%) →3(52%) →3(63%)|␠language␠of
2|␠in␠the|␠spoken|␠spoken|␠spoken|→1(79%) →3(53%) →3(56%)|␠spoken␠spoken
3|␠Xinjiang|␠in|␠by|␠by|→1(79%) →3(53%) →3(56%)|␠in␠by
4|␠region␠of|␠the|␠and|␠mountain|→1(79%) →3(53%) →3(61%)|␠the␠mountain
5|␠China,|␠people|␠people|␠people|→1(79%) →3(53%) →3(62%)|␠people␠people
6|␠and␠the|␠of|␠who|␠I|→1(79%) →3(53%) →3(57%)|␠of␠I

### 8502 跨度 2 

合并 ␠language␠of␠the␠the␠Chinese␠of␠the␠the␠and␠and␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠language␠spoken|␠language|␠that|␠of|→1(59%) →3(74%) →3(74%)|␠language␠of
2|␠in␠the|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
3|␠Xinjiang|␠Chinese|␠that|␠of|→1(60%) →3(77%) →3(77%)|␠Chinese␠of
4|␠region␠of|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
5|␠China,|␠and|␠the|␠and|→1(60%) →3(78%) →3(78%)|␠and␠and
6|␠and␠the|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠

### 8501 跨度 4 

合并 ␠language␠of␠of␠The␠L␠of␠The␠The␠␠is␠is␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠language␠spoken␠in␠the|␠language|␠of|␠The|→1(85%) →3(54%) →2(56%)|␠language␠of␠of␠The
2|␠Xinjiang␠region␠of|␠L|␠of|␠The|→1(86%) →3(64%) →2(56%)|␠L␠of␠The␠The
3|␠China,␠and␠the|␠|␠is|␠the|→1(86%) →3(71%) →2(56%)|␠␠is␠is␠the

### 8502 跨度 4 

合并 ␠language␠of␠the␠the␠Si,,␠the␠and␠and␠and␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠language␠spoken␠in␠the|␠language|␠of|␠the|→1(79%) →3(74%) →3(58%)|␠language␠of␠the␠the
2|␠Xinjiang␠region␠of|␠Si|,|␠the|→1(81%) →3(71%) →3(59%)|␠Si,,␠the
3|␠China,␠and␠the|␠and|␠and|␠and|→1(81%) →3(72%) →3(59%)|␠and␠and␠and␠and

## 92 GUM_textbook_history-56 

输入 Flourishing from roughly 2000 BCE to 900 CE in what is now Mexico 

原生 ,␠the␠Aztec␠civilization␠was␠a␠powerful␠and␠influential␠civilization␠that 

语料原文 ,␠Belize,␠Honduras,␠and␠Guatemala,␠the␠Maya␠perfected␠the

### 8501 跨度 2 

合并 ,␠City␠was␠was␠the␠used␠for␠earliest␠in␠in␠the␠history 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠City
2|␠Aztec|␠was|␠was|␠was|→1(79%) →3(53%) →3(60%)|␠was␠was
3|␠civilization␠was|␠the|␠used|␠used|→1(79%) →3(53%) →3(58%)|␠the␠used
4|␠a␠powerful|␠for|␠earliest|␠earliest|→1(79%) →3(53%) →3(58%)|␠for␠earliest
5|␠and␠influential|␠in|␠in|␠food|→1(79%) →3(53%) →3(60%)|␠in␠in
6|␠civilization␠that|␠the|␠is|␠history|→1(79%) →3(53%) →3(59%)|␠the␠history

### 8502 跨度 2 

合并 ,␠the␠the␠the␠Az␠that␠the␠the␠most␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
2|␠Aztec|␠the|␠the|␠in|→1(60%) →3(76%) →3(75%)|␠the␠the
3|␠civilization␠was|␠Az|␠that|␠is|→1(59%) →3(69%) →3(68%)|␠Az␠that
4|␠a␠powerful|␠the|␠the|␠|→1(60%) →3(77%) →3(75%)|␠the␠the
5|␠and␠influential|␠most|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠most␠that
6|␠civilization␠that|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ,␠the␠the␠some␠people␠of␠of␠of␠the␠that␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the␠Aztec|,|␠the|␠some|→1(86%) →3(64%) →3(57%)|,␠the␠the␠some
2|␠civilization␠was␠a␠powerful|␠people|␠of|␠of|→1(86%) →3(69%) →2(54%)|␠people␠of␠of␠of
3|␠and␠influential␠civilization␠that|␠the|␠that|␠of|→1(86%) →3(70%) →2(55%)|␠the␠that␠of␠of

### 8502 跨度 4 

合并 ,,␠City␠City␠is␠is␠is␠is␠a␠is␠is␠is 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the␠Aztec|,|,|␠City|→1(81%) →3(70%) →3(64%)|,,␠City␠City
2|␠civilization␠was␠a␠powerful|␠is|␠is|␠is|→1(81%) →3(69%) →3(59%)|␠is␠is␠is␠is
3|␠and␠influential␠civilization␠that|␠a|␠is|␠is|→1(81%) →3(70%) →3(59%)|␠a␠is␠is␠is

## 93 GUM_textbook_anthropology-5 

输入 The instructor announces, “I’ve decided that you’re all a 

原生 ␠team.␠You’re␠all␠a␠team.␠You’re␠all␠a 

语料原文 ␠bunch␠of␠failures␠and␠I’m␠flunking␠the␠entire␠class

### 8501 跨度 2 

合并 ␠team␠team.␠player␠and␠now␠I␠I’m’m␠going␠going 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠team.|␠team|␠part|␠team|→1(79%) →3(58%) →3(69%)|␠team␠team
2|␠You’re|.|␠player|␠I|→1(79%) →3(54%) →3(59%)|.␠player
3|␠all␠a|␠and|␠now|␠now|→1(79%) →3(53%) →3(56%)|␠and␠now
4|␠team.|␠I|␠I|␠I|→1(79%) →3(53%) →3(58%)|␠I␠I
5|␠You’re|’m|’m|’m|→1(79%) →3(53%) →3(58%)|’m’m
6|␠all␠a|␠going|␠going|␠going|→1(79%) →3(53%) →3(61%)|␠going␠going

### 8502 跨度 2 

合并 ␠team␠to,␠the␠␠the␠team␠the␠␠the␠team␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠team.|␠team|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠team␠to
2|␠You’re|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
3|␠all␠a|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
4|␠team.|␠team|␠the|␠|→1(60%) →3(78%) →3(78%)|␠team␠the
5|␠You’re|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠all␠a|␠team|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠team␠the

### 8501 跨度 4 

合并 ␠team␠team␠team␠the.␠this␠this␠captain␠team␠the␠the␠team 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠team.␠You’re|␠team|␠team|␠the|→1(86%) →3(65%) →2(53%)|␠team␠team␠team␠the
2|␠all␠a␠team.|.|␠this|␠captain|→1(86%) →3(70%) →2(55%)|.␠this␠this␠captain
3|␠You’re␠all␠a|␠team|␠the|␠team|→1(86%) →3(69%) →2(54%)|␠team␠the␠the␠team

### 8502 跨度 4 

合并 ␠team)␠the␠the␠team.␠the␠the␠I␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠team.␠You’re|␠team|)|␠the|→1(81%) →3(74%) →3(56%)|␠team)␠the␠the
2|␠all␠a␠team.|␠team|.|␠the|→1(81%) →3(72%) →3(62%)|␠team.␠the␠the
3|␠You’re␠all␠a|␠I|␠the|␠the|→1(81%) →3(72%) →3(67%)|␠I␠the␠the␠the

## 94 GUM_speech_data-36 

输入 Then, based on that, we make open innovations that we, then, 

原生 ␠can␠then,␠then,␠then,␠then,␠then,␠then 

语料原文 ␠export,␠not␠as␠colonizers␠but,␠really,␠co-

### 8501 跨度 2 

合并 ␠can␠we␠make␠able,␠open␠and␠we␠then␠we,␠we 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can␠then|␠can|␠we|␠we|→1(79%) →3(53%) →3(58%)|␠can␠we
2|,␠then|␠make|␠the|␠ourselves|→1(79%) →3(53%) →3(59%)|␠make␠able
3|,␠then|,|␠the|␠open|→1(79%) →3(53%) →3(57%)|,␠open
4|,␠then|␠and|␠and|␠we|→1(79%) →3(53%) →3(58%)|␠and␠we
5|,␠then|␠then|␠the|␠we|→1(79%) →3(53%) →3(57%)|␠then␠we
6|,␠then|,|␠the|␠we|→1(79%) →3(53%) →3(57%)|,␠we

### 8502 跨度 2 

合并 ␠can␠the,␠the␠the␠the␠the␠the␠the␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can␠then|␠can|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠can␠the
2|,␠then|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
3|,␠then|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|,␠then|␠the|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠the␠the
5|,␠then|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|,␠then|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠can␠the␠that␠that␠be␠that␠that␠that␠the␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can␠then,␠then|␠can|␠the|␠that|→1(86%) →3(70%) →2(56%)|␠can␠the␠that␠that
2|,␠then,␠then|␠be|␠that|␠that|→1(86%) →3(71%) →2(55%)|␠be␠that␠that␠that
3|,␠then,␠then|␠the|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠the␠that␠that␠that

### 8502 跨度 4 

合并 ␠can␠the␠to␠to,,,␠to␠the,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠can␠then,␠then|␠can|␠the|␠to|→1(81%) →3(73%) →3(68%)|␠can␠the␠to␠to
2|,␠then,␠then|,|,|␠to|→1(81%) →3(71%) →3(60%)|,,,␠to
3|,␠then,␠then|␠the|,|␠to|→1(81%) →3(72%) →3(60%)|␠the,␠to␠to

## 95 GUM_news_imprisoned-22 

输入 They also claimed Paris was a volunteer and claim she has a 

原生 ␠right␠to␠be␠there.␠The␠French␠government␠has␠said␠it␠is 

语料原文 ␠vested␠interest␠for␠misrepresenting␠her␠experiences␠with␠the␠Church.

### 8501 跨度 2 

合并 ␠right␠right␠to␠what␠the␠the␠city␠of␠to␠Paris␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠right␠to|␠right|␠right|␠right|→1(79%) →3(54%) →3(67%)|␠right␠right
2|␠be␠there|␠to|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠to␠what
3|.␠The|␠the|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠the␠the
4|␠French␠government|␠city|␠of|␠right|→1(79%) →3(53%) →3(66%)|␠city␠of
5|␠has␠said|␠to|␠what|␠I|→1(79%) →3(53%) →3(57%)|␠to␠Paris
6|␠it␠is|␠the|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠the␠the

### 8502 跨度 2 

合并 ␠right␠that␠to␠the␠vote␠the␠Paris␠the␠␠the␠␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠right␠to|␠right|␠that|␠of|→1(60%) →3(77%) →3(76%)|␠right␠that
2|␠be␠there|␠to|␠the|␠|→1(60%) →3(78%) →3(77%)|␠to␠the
3|.␠The|␠vote|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠vote␠the
4|␠French␠government|␠Paris|␠the|␠|→1(60%) →3(77%) →3(78%)|␠Paris␠the
5|␠has␠said|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠it␠is|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠of

### 8501 跨度 4 

合并 ␠right␠that␠that␠the␠people␠to␠the␠the␠Paris␠the␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠right␠to␠be␠there|␠right|␠that|␠the|→1(86%) →3(66%) →2(52%)|␠right␠that␠that␠the
2|.␠The␠French␠government|␠people|␠to|␠the|→1(86%) →3(71%) →2(52%)|␠people␠to␠the␠the
3|␠has␠said␠it␠is|␠Paris|␠the|␠the|→1(86%) →3(71%) →2(55%)|␠Paris␠the␠to␠the

### 8502 跨度 4 

合并 ␠right␠"␠the␠the␠to␠to␠to␠to␠the␠the␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠right␠to␠be␠there|␠right|␠"|␠the|→1(80%) →3(74%) →3(59%)|␠right␠"␠the␠the
2|.␠The␠French␠government|␠to|␠to|␠to|→1(81%) →3(70%) →3(60%)|␠to␠to␠to␠to
3|␠has␠said␠it␠is|␠the|␠the|␠to|→1(81%) →3(70%) →3(74%)|␠the␠the␠to␠to

## 96 GUM_textbook_alamo-12 

输入 The dislike of most for Roman Catholicism (the prevailing religion of Mexico) and a widely held 

原生 ␠belief␠that␠the␠Catholic␠Church␠is␠corrupt,␠the␠Mexican␠government␠has 

语料原文 ␠belief␠in␠American␠racial␠superiority␠led␠them␠generally␠to␠regard␠Mexicans␠as

### 8501 跨度 2 

合并 ␠belief␠belief␠that␠that␠the’s␠only␠of␠religion␠of␠the␠Mexico 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠belief␠that|␠belief|,|␠belief|→1(79%) →3(53%) →3(62%)|␠belief␠belief
2|␠the␠Catholic|␠that|␠that|␠that|→1(79%) →3(53%) →3(56%)|␠that␠that
3|␠Church␠is|␠the|'s|’s|→1(79%) →3(53%) →3(59%)|␠the’s
4|␠corrupt,|␠only|␠of|␠only|→1(79%) →3(53%) →3(57%)|␠only␠of
5|␠the␠Mexican|␠religion|␠of|␠religion|→1(79%) →3(53%) →3(58%)|␠religion␠of
6|␠government␠has|␠the|␠Mexico|␠Mexico|→1(79%) →3(53%) →3(56%)|␠the␠Mexico

### 8502 跨度 2 

合并 ␠belief␠that␠that␠the␠Mexican␠the␠Catholic␠the␠Church␠the␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠belief␠that|␠belief|␠that|␠and|→1(60%) →3(77%) →3(77%)|␠belief␠that
2|␠the␠Catholic|␠that|␠the|␠|→1(60%) →3(78%) →3(78%)|␠that␠the
3|␠Church␠is|␠Mexican|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠Mexican␠the
4|␠corrupt,|␠Catholic|␠the|␠|→1(60%) →3(77%) →3(77%)|␠Catholic␠the
5|␠the␠Mexican|␠Church|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠Church␠the
6|␠government␠has|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ␠belief␠that␠but␠but␠in␠the␠in␠in␠Mexico␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠belief␠that␠the␠Catholic|␠belief|␠that|␠but|→1(85%) →3(69%) →2(53%)|␠belief␠that␠but␠but
2|␠Church␠is␠corrupt,|␠in|␠the|␠in|→1(86%) →3(72%) →2(55%)|␠in␠the␠in␠in
3|␠the␠Mexican␠government␠has|␠Mexico|␠of|␠the|→1(86%) →3(71%) →2(55%)|␠Mexico␠of␠of␠the

### 8502 跨度 4 

合并 ␠belief,␠belief␠belief␠in␠in␠in␠in␠the,,␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠belief␠that␠the␠Catholic|␠belief|,|␠belief|→1(81%) →3(72%) →3(59%)|␠belief,␠belief␠belief
2|␠Church␠is␠corrupt,|␠in|␠in|␠in|→1(81%) →3(70%) →3(65%)|␠in␠in␠in␠in
3|␠the␠Mexican␠government␠has|␠the|,|␠and|→1(81%) →3(70%) →3(59%)|␠the,,␠and

## 97 GUM_letter_gorbachev-41 

输入 A balance should be kept between allowing the managers of property to retain value derived from their own efforts to 

原生 ␠the␠value␠of␠the␠property␠and␠allowing␠the␠property␠to␠be␠used 

语料原文 ␠maintain␠and␠improve␠property,␠and␠securing␠for␠public␠use␠the␠naturally

### 8501 跨度 2 

合并 ␠the␠manage␠property␠property␠and␠well,␠what␠the␠value␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠value|␠the|␠ensure|␠manage|→1(79%) →3(53%) →3(62%)|␠the␠manage
2|␠of␠the|␠property|␠property|␠property|→1(79%) →3(53%) →3(58%)|␠property␠property
3|␠property␠and|␠and|␠development|␠well|→1(79%) →3(53%) →3(55%)|␠and␠well
4|␠allowing␠the|,|␠what|␠the|→1(79%) →3(53%) →3(56%)|,␠what
5|␠property␠to|␠the|␠value|␠value|→1(79%) →3(52%) →3(57%)|␠the␠value
6|␠be␠used|␠that|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠that␠the

### 8502 跨度 2 

合并 ␠the␠and␠value␠that␠which␠the␠property␠that␠is␠the␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠value|␠the|␠the|,|→1(60%) →3(78%) →3(78%)|␠the␠and
2|␠of␠the|␠value|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠value␠that
3|␠property␠and|␠which|␠the|␠|→1(60%) →3(78%) →3(77%)|␠which␠the
4|␠allowing␠the|␠property|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠property␠that
5|␠property␠to|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
6|␠be␠used|␠to|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠to␠to

### 8501 跨度 4 

合并 ␠the␠and␠and␠and␠the␠to␠the␠the␠value␠to␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠value␠of␠the|␠the|␠and|␠and|→1(86%) →3(71%) →2(53%)|␠the␠and␠and␠and
2|␠property␠and␠allowing␠the|␠the|␠to|␠the|→1(86%) →3(74%) →2(54%)|␠the␠to␠the␠the
3|␠property␠to␠be␠used|␠value|␠to|␠the|→1(86%) →3(73%) →2(53%)|␠value␠to␠to␠the

### 8502 跨度 4 

合并 ␠the,,␠and␠in␠to␠to␠to␠the,,␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠value␠of␠the|␠the|,|␠and|→1(81%) →3(71%) →3(65%)|␠the,,␠and
2|␠property␠and␠allowing␠the|␠in|␠to|␠to|→1(81%) →3(72%) →3(59%)|␠in␠to␠to␠to
3|␠property␠to␠be␠used|␠the|,|␠to|→1(81%) →3(72%) →3(59%)|␠the,,␠to

## 98 GUM_letter_gorbachev-16 

输入 Third, the resulting revenue permits utility and other services that have marked economies 

原生 ␠of␠scale.␠For␠example,␠the␠revenue␠from␠the␠sale␠of 

语料原文 ␠of␠scale␠or␠density␠to␠be␠priced␠at␠levels␠conducive␠to␠their

### 8501 跨度 2 

合并 ␠of␠the␠scale␠the␠of␠growth,␠the␠growth␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠scale|␠of|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠of␠the
2|.␠For|␠scale|␠the|␠scale|→1(79%) →3(53%) →3(56%)|␠scale␠the
3|␠example,|␠of|␠development|␠growth|→1(79%) →3(53%) →3(58%)|␠of␠growth
4|␠the␠revenue|,|␠the|␠the|→1(79%) →3(53%) →3(57%)|,␠the
5|␠from␠the|␠growth|␠of|␠economy|→1(79%) →3(53%) →3(59%)|␠growth␠of
6|␠sale␠of|␠the|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠the␠the

### 8502 跨度 2 

合并 ␠of␠the␠␠that␠the␠that␠the␠the␠region␠that␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠scale|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠the
2|.␠For|␠|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠␠that
3|␠example,|␠the|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠the␠that
4|␠the␠revenue|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠from␠the|␠region|␠that|␠|→1(60%) →3(78%) →3(78%)|␠region␠that
6|␠sale␠of|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠the

### 8501 跨度 4 

合并 ␠of␠the␠the␠that␠the␠that␠of␠the␠of␠that␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠scale.␠For|␠of|␠the|␠that|→1(86%) →3(73%) →2(50%)|␠of␠the␠the␠that
2|␠example,␠the␠revenue|␠the|␠that|␠the|→1(86%) →3(72%) →2(53%)|␠the␠that␠of␠the
3|␠from␠the␠sale␠of|␠of|␠that|␠the|→1(86%) →3(72%) →2(54%)|␠of␠that␠of␠the

### 8502 跨度 4 

合并 ␠of,␠of␠of␠the,,␠to␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠of␠scale.␠For|␠of|,|␠of|→1(81%) →3(73%) →3(60%)|␠of,␠of␠of
2|␠example,␠the␠revenue|␠the|,|␠to|→1(81%) →3(72%) →3(59%)|␠the,,␠to
3|␠from␠the␠sale␠of|␠the|,|␠the|→1(81%) →3(72%) →3(61%)|␠the,␠the␠the

## 99 GUM_textbook_history-67 

输入 In 1562, Bishop Diego de Landa, who feared the converted natives 

原生 ␠would␠be␠killed,␠ordered␠the␠construction␠of␠a␠large␠stone␠bridge 

语料原文 ␠had␠reverted␠to␠their␠traditional␠religious␠practices,␠collected␠and␠burned␠every

### 8501 跨度 2 

合并 ␠would␠would␠be␠revolt␠against␠the␠Spanish's,,␠wrote␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠would␠be|␠would|␠would|␠would|→1(79%) →3(53%) →3(58%)|␠would␠would
2|␠killed,|␠be|␠out|␠revolt|→1(79%) →3(53%) →3(62%)|␠be␠revolt
3|␠ordered␠the|␠against|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠against␠the
4|␠construction␠of|␠Spanish|␠of|␠Span|→1(79%) →3(52%) →3(60%)|␠Spanish's
5|␠a␠large|,|,|,|→1(79%) →3(53%) →3(60%)|,,
6|␠stone␠bridge|␠wrote|␠the|␠ordered|→1(79%) →3(53%) →3(57%)|␠wrote␠the

### 8502 跨度 2 

合并 ␠would␠the␠be␠the␠"␠to␠conquer␠in␠the␠the␠New␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠would␠be|␠would|␠the|␠|→1(60%) →3(78%) →3(78%)|␠would␠the
2|␠killed,|␠be|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠be␠the
3|␠ordered␠the|␠"|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠"␠to
4|␠construction␠of|␠conquer|␠in|␠in|→1(60%) →3(77%) →3(77%)|␠conquer␠in
5|␠a␠large|␠the|␠the|␠|→1(60%) →3(75%) →3(76%)|␠the␠the
6|␠stone␠bridge|␠New|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠New␠in

### 8501 跨度 4 

合并 ␠would,␠would␠would␠be␠the␠to␠of␠the␠of␠of␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠would␠be␠killed,|␠would|,|␠would|→1(86%) →3(69%) →2(56%)|␠would,␠would␠would
2|␠ordered␠the␠construction␠of|␠be|␠the|␠of|→1(86%) →3(71%) →2(55%)|␠be␠the␠to␠of
3|␠a␠large␠stone␠bridge|␠the|␠of|␠the|→1(86%) →3(72%) →2(50%)|␠the␠of␠of␠the

### 8502 跨度 4 

合并 ␠would␠would␠would␠would␠not,,␠to␠the␠the␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠would␠be␠killed,|␠would|␠would|␠would|→1(81%) →3(70%) →3(62%)|␠would␠would␠would␠would
2|␠ordered␠the␠construction␠of|␠not|,|␠to|→1(81%) →3(70%) →3(76%)|␠not,,␠to
3|␠a␠large␠stone␠bridge|␠the|␠the|␠to|→1(81%) →3(70%) →3(71%)|␠the␠the␠to␠to

## 100 GUM_textbook_anthropology-43 

输入 Going back to the cultural notion of home, did anyone ever explain 

原生 ␠to␠you␠why␠you␠think␠it␠is␠important␠to␠have␠a␠home 

语料原文 ␠to␠you␠why␠your␠childhood␠home␠was␠structured␠in␠a␠certain␠way

### 8501 跨度 2 

合并 ␠to␠why␠a’s␠part␠middle␠of␠the␠the␠middle␠middle␠middle 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠you|␠to|␠why|␠why|→1(79%) →3(53%) →3(57%)|␠to␠why
2|␠why␠you|␠a|␠is|␠middle|→1(79%) →3(53%) →3(61%)|␠a’s
3|␠think␠it|␠part|␠of|␠middle|→1(79%) →3(53%) →3(62%)|␠part␠middle
4|␠is␠important|␠of|␠the|␠the|→1(79%) →3(53%) →3(59%)|␠of␠the
5|␠to␠have|␠the|␠is|␠middle|→1(79%) →3(53%) →3(58%)|␠the␠middle
6|␠a␠home|␠middle|␠middle|␠middle|→1(79%) →3(53%) →3(57%)|␠middle␠middle

### 8502 跨度 2 

合并 ␠to␠the␠me␠that␠the␠the␠meaning␠that␠the␠the␠meaning␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠you|␠to|␠the|␠|→1(60%) →3(77%) →3(77%)|␠to␠the
2|␠why␠you|␠me|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠me␠that
3|␠think␠it|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠is␠important|␠meaning|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠meaning␠that
5|␠to␠have|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠a␠home|␠meaning|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠meaning␠that

### 8501 跨度 4 

合并 ␠to␠that␠to␠why␠the␠is␠is␠you␠home␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠you␠why␠you|␠to|␠that|␠why|→1(86%) →3(69%) →2(55%)|␠to␠that␠to␠why
2|␠think␠it␠is␠important|␠the|␠is|␠you|→1(86%) →3(68%) →2(54%)|␠the␠is␠is␠you
3|␠to␠have␠a␠home|␠home|␠that|␠that|→1(86%) →3(69%) →2(56%)|␠home␠that␠that␠that

### 8502 跨度 4 

合并 ␠to␠to␠to␠to␠me,,␠and␠how,,␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠you␠why␠you|␠to|␠to|␠to|→1(81%) →3(72%) →3(59%)|␠to␠to␠to␠to
2|␠think␠it␠is␠important|␠me|,|␠and|→1(81%) →3(72%) →3(61%)|␠me,,␠and
3|␠to␠have␠a␠home|␠how|,|␠to|→1(81%) →3(73%) →3(65%)|␠how,,␠to

## 101 GUM_speech_data-37 

输入 Just download it on GitHub and then, we devise something together 

原生 .␠We␠will␠create␠a␠new␠project␠and␠we␠will␠start␠working 

语料原文 ␠in␠a␠way␠that␠has␠free␠access␠to␠science␠and␠technology.

### 8501 跨度 2 

合并 .␠what␠can␠it␠be␠you?␠what␠can␠it␠I␠it 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠We|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠what
2|␠will␠create|␠can|␠it|␠we|→1(79%) →3(53%) →3(56%)|␠can␠it
3|␠a␠new|␠be|␠it|␠you|→1(79%) →3(53%) →3(57%)|␠be␠you
4|␠project␠and|?|␠what|␠I|→1(79%) →3(53%) →3(58%)|?␠what
5|␠we␠will|␠can|␠it|␠you|→1(79%) →3(53%) →3(56%)|␠can␠it
6|␠start␠working|␠I|␠it|␠you|→1(79%) →3(53%) →3(58%)|␠I␠it

### 8502 跨度 2 

合并 .␠␠␠the␠␠that␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠We|.|␠the|␠|→1(60%) →3(78%) →3(78%)|.␠
2|␠will␠create|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
3|␠a␠new|␠|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠␠that
4|␠project␠and|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠we␠will|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠start␠working|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 .␠that␠that␠some␠I␠that␠that␠the␠is␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠We␠will␠create|.|␠that|␠some|→1(86%) →3(71%) →2(52%)|.␠that␠that␠some
2|␠a␠new␠project␠and|␠I|␠that|␠the|→1(86%) →3(70%) →2(55%)|␠I␠that␠that␠the
3|␠we␠will␠start␠working|␠is|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠is␠that␠that␠that

### 8502 跨度 4 

合并 .␠to␠to␠to␠make,␠the␠the␠to␠to␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.␠We␠will␠create|.|␠to|␠to|→1(81%) →3(75%) →3(60%)|.␠to␠to␠to
2|␠a␠new␠project␠and|␠make|,|␠the|→1(81%) →3(73%) →3(61%)|␠make,␠the␠the
3|␠we␠will␠start␠working|␠to|␠to|␠to|→1(81%) →3(72%) →3(65%)|␠to␠to␠to␠to

## 102 GUM_speech_data-1 

输入 When I tour around Taiwan, of course, I also find 

原生 ␠that␠the␠people␠there␠are␠very␠friendly␠and␠hospitable.␠I 

语料原文 ␠people␠taking␠action␠without␠even␠waiting␠for␠the␠ministries␠to␠take␠action

### 8501 跨度 2 

合并 ␠that␠myself␠in␠the␠love␠many␠the␠Taiwan␠culture␠culture.␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠the|␠that|␠myself|␠beautiful|→1(79%) →3(53%) →3(57%)|␠that␠myself
2|␠people␠there|␠in|␠the|␠I|→1(79%) →3(53%) →3(58%)|␠in␠the
3|␠are␠very|␠love|␠the|␠love|→1(79%) →3(53%) →3(58%)|␠love␠many
4|␠friendly␠and|␠the|␠people|␠Taiwan|→1(79%) →3(53%) →3(58%)|␠the␠Taiwan
5|␠hospitable|␠culture|␠culture|␠culture|→1(79%) →3(53%) →3(57%)|␠culture␠culture
6|.␠I|.|␠what|␠I|→1(79%) →3(53%) →3(56%)|.␠what

### 8502 跨度 2 

合并 ␠that␠the␠people␠the␠are␠the␠very␠in␠␠␠␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠the|␠that|␠the|␠|→1(60%) →3(78%) →3(78%)|␠that␠the
2|␠people␠there|␠people|␠the|␠|→1(60%) →3(78%) →3(78%)|␠people␠the
3|␠are␠very|␠are|␠the|␠|→1(60%) →3(78%) →3(78%)|␠are␠the
4|␠friendly␠and|␠very|␠the|␠|→1(60%) →3(78%) →3(78%)|␠very␠in
5|␠hospitable|␠|␠that|␠|→1(60%) →3(78%) →3(78%)|␠␠
6|.␠I|␠|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠␠in

### 8501 跨度 4 

合并 ␠that␠that␠that␠that␠is␠the␠there␠there␠a␠that␠that␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠the␠people␠there|␠that|␠that|␠that|→1(86%) →3(69%) →2(55%)|␠that␠that␠that␠that
2|␠are␠very␠friendly␠and|␠is|␠the|␠there|→1(86%) →3(68%) →2(55%)|␠is␠the␠there␠there
3|␠hospitable.␠I|␠a|␠that|␠a|→1(86%) →3(70%) →2(56%)|␠a␠that␠that␠a

### 8502 跨度 4 

合并 ␠that␠is␠to␠to␠the,,␠to␠the,,␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠the␠people␠there|␠that|␠is|␠to|→1(81%) →3(71%) →3(59%)|␠that␠is␠to␠to
2|␠are␠very␠friendly␠and|␠the|,|␠to|→1(81%) →3(71%) →3(59%)|␠the,,␠to
3|␠hospitable.␠I|␠the|,|␠to|→1(81%) →3(72%) →3(60%)|␠the,,␠to

## 103 GUM_textbook_alamo-46 

输入 Hopelessly outnumbered, its two hundred defenders, under Travis, fought 

原生 ␠valiantly,␠but␠were␠overwhelmed␠by␠the␠overwhelming␠force␠of 

语料原文 ␠fiercely␠from␠their␠refuge␠in␠an␠old␠mission␠known␠as␠the␠Al

### 8501 跨度 2 

合并 ␠val␠valiantiantlyly,␠the␠in␠to␠theer 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠valiant|␠val|␠val|␠val|→1(79%) →3(53%) →3(66%)|␠val␠val
2|ly,|iant|iant|.|→1(79%) →3(51%) →3(55%)|iantiant
3|␠but␠were|ly|ly|ly|→1(79%) →3(53%) →3(60%)|lyly
4|␠overwhelmed␠by|,|␠what|␠the|→1(79%) →3(53%) →3(56%)|,␠the
5|␠the␠overwhelming|␠in|␠to|␠to|→1(79%) →3(53%) →3(67%)|␠in␠to
6|␠force␠of|␠the|er|er|→1(79%) →3(53%) →3(64%)|␠theer

### 8502 跨度 2 

合并 ␠val␠a␠␠in␠the␠the␠␠that␠the␠the␠␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠valiant|␠val|␠the|␠|→1(60%) →3(75%) →3(76%)|␠val␠a
2|ly,|␠|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠␠in
3|␠but␠were|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
4|␠overwhelmed␠by|␠|␠that|␠in|→1(60%) →3(77%) →3(77%)|␠␠that
5|␠the␠overwhelming|␠the|␠the|␠|→1(60%) →3(76%) →3(77%)|␠the␠the
6|␠force␠of|␠|␠that|␠in|→1(60%) →3(77%) →3(78%)|␠␠that

### 8501 跨度 4 

合并 ␠val␠val␠val␠val␠val␠and␠and␠his␠val␠val␠his␠his 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠valiantly,|␠val|␠val|␠val|→1(86%) →3(72%) →3(50%)|␠val␠val␠val␠val
2|␠but␠were␠overwhelmed␠by|␠val|␠and|␠his|→1(86%) →3(70%) →2(55%)|␠val␠and␠and␠his
3|␠the␠overwhelming␠force␠of|␠val|␠val|␠his|→1(85%) →3(70%) →2(54%)|␠val␠val␠his␠his

### 8502 跨度 4 

合并 ␠val␠val␠val␠val␠val,,,␠val␠val␠val␠val 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠valiantly,|␠val|␠val|␠val|→1(81%) →3(71%) →3(63%)|␠val␠val␠val␠val
2|␠but␠were␠overwhelmed␠by|␠val|,|,|→1(81%) →3(71%) →3(60%)|␠val,,,
3|␠the␠overwhelming␠force␠of|␠val|␠val|␠val|→1(81%) →3(73%) →3(62%)|␠val␠val␠val␠val

## 104 GUM_letter_gorbachev-38 

输入 While the proceeds of sales could be invested for the benefit of future generations, not 

原生 ␠all␠proceeds␠of␠sales␠are␠available␠to␠the␠seller.␠The␠seller 

语料原文 ␠collecting␠the␠money␠in␠advance␠guarantees␠the␠heritage␠of␠the␠future␠against

### 8501 跨度 2 

合并 ␠all␠all␠proceeds␠proceeds␠must␠go␠to␠be␠invested␠invested␠in␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠all␠proceeds|␠all|␠all|␠all|→1(79%) →3(53%) →3(58%)|␠all␠all
2|␠of␠sales|␠proceeds|␠proceeds|␠proceeds|→1(79%) →3(53%) →3(61%)|␠proceeds␠proceeds
3|␠are␠available|␠must|␠go|␠go|→1(79%) →3(53%) →3(56%)|␠must␠go
4|␠to␠the|␠to|␠be|␠be|→1(79%) →3(53%) →3(56%)|␠to␠be
5|␠seller.|␠invested|.|␠invested|→1(79%) →3(52%) →3(59%)|␠invested␠invested
6|␠The␠seller|␠in|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠in␠what

### 8502 跨度 2 

合并 ␠all␠the␠proceeds␠that␠the␠the␠sale␠that␠are␠the␠the␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠all␠proceeds|␠all|␠the|␠|→1(60%) →3(78%) →3(77%)|␠all␠the
2|␠of␠sales|␠proceeds|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠proceeds␠that
3|␠are␠available|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
4|␠to␠the|␠sale|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠sale␠that
5|␠seller.|␠are|␠the|␠|→1(60%) →3(78%) →3(77%)|␠are␠the
6|␠The␠seller|␠the|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠the␠to

### 8501 跨度 4 

合并 ␠all␠for␠for␠all␠the␠that␠of␠the␠the␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠all␠proceeds␠of␠sales|␠all|␠for|␠all|→1(86%) →3(72%) →2(56%)|␠all␠for␠for␠all
2|␠are␠available␠to␠the|␠the|␠that|␠the|→1(86%) →3(72%) →2(55%)|␠the␠that␠of␠the
3|␠seller.␠The␠seller|␠the|␠that|␠the|→1(86%) →3(71%) →2(53%)|␠the␠that␠that␠the

### 8502 跨度 4 

合并 ␠all␠all␠to␠to␠the,,,␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠all␠proceeds␠of␠sales|␠all|␠all|␠to|→1(81%) →3(71%) →3(59%)|␠all␠all␠to␠to
2|␠are␠available␠to␠the|␠the|,|,|→1(81%) →3(71%) →3(61%)|␠the,,,
3|␠seller.␠The␠seller|␠the|,|␠the|→1(81%) →3(71%) →3(60%)|␠the,␠the␠the

## 105 GUM_textbook_history-66 

输入 However, they did find Mayan history, in the form of glyphs, or pictures 

原生 ,␠on␠the␠walls␠of␠the␠pyramid.␠The␠glyphs␠are␠not 

语料原文 ␠representing␠words,␠recorded␠in␠folding␠books␠called␠codices␠(the

### 8501 跨度 2 

合并 ,␠written␠on␠on␠the␠stone␠tablets␠tablets.␠I␠had␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠on|,|␠written|␠I|→1(79%) →3(53%) →3(57%)|,␠written
2|␠the␠walls|␠on|␠on|␠on|→1(79%) →3(53%) →3(56%)|␠on␠on
3|␠of␠the|␠the|␠stone|␠stone|→1(79%) →3(53%) →3(62%)|␠the␠stone
4|␠pyramid.|␠tablets|␠tablets|␠tablets|→1(79%) →3(53%) →3(59%)|␠tablets␠tablets
5|␠The␠glyphs|.|␠they|␠I|→1(79%) →3(53%) →3(57%)|.␠I
6|␠are␠not|␠had|␠the|␠myself|→1(79%) →3(53%) →3(56%)|␠had␠the

### 8502 跨度 2 

合并 ,␠␠in␠the␠␠the1␠in␠␠1␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠on|,|␠the|␠|→1(60%) →3(77%) →3(77%)|,␠
2|␠the␠walls|␠in|␠the|␠|→1(60%) →3(78%) →3(77%)|␠in␠the
3|␠of␠the|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠the
4|␠pyramid.|1|␠the|␠in|→1(60%) →3(78%) →3(77%)|1␠in
5|␠The␠glyphs|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠
6|␠are␠not|1|␠the|␠|→1(60%) →3(78%) →3(78%)|1␠the

### 8501 跨度 4 

合并 ,␠that␠that␠that␠they␠the␠that␠that␠were␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠on␠the␠walls|,|␠that|␠that|→1(86%) →3(70%) →3(69%)|,␠that␠that␠that
2|␠of␠the␠pyramid.|␠they|␠the|␠that|→1(86%) →3(70%) →2(56%)|␠they␠the␠that␠that
3|␠The␠glyphs␠are␠not|␠were|␠that|␠that|→1(86%) →3(70%) →2(56%)|␠were␠that␠that␠that

### 8502 跨度 4 

合并 ,␠carved␠carved␠of␠in␠on␠on␠in␠the,,␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠on␠the␠walls|,|␠carved|␠of|→1(81%) →3(68%) →3(59%)|,␠carved␠carved␠of
2|␠of␠the␠pyramid.|␠in|␠on|␠in|→1(81%) →3(70%) →3(59%)|␠in␠on␠on␠in
3|␠The␠glyphs␠are␠not|␠the|,|␠and|→1(81%) →3(67%) →3(59%)|␠the,,␠and

## 106 GUM_textbook_alamo-34 

输入 In January 1835, reneging on earlier promises, 

原生 ␠the␠British␠government␠decided␠to␠withdraw␠from␠the␠Convention␠of␠Paris, 

语料原文 ␠he␠dispatched␠troops␠to␠the␠town␠of␠Anahuac␠to␠collect

### 8501 跨度 2 

合并 ␠the␠was␠elected␠to␠the␠the␠presidency␠of␠of␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠British|␠the|␠was|␠was|→1(79%) →3(52%) →3(61%)|␠the␠was
2|␠government␠decided|␠elected|␠to|␠to|→1(79%) →3(53%) →3(59%)|␠elected␠to
3|␠to␠withdraw|␠the|␠the|␠president|→1(79%) →3(53%) →3(61%)|␠the␠the
4|␠from␠the|␠presidency|␠of|␠office|→1(79%) →3(53%) →3(59%)|␠presidency␠of
5|␠Convention␠of|␠of|␠what|␠he|→1(79%) →3(53%) →3(56%)|␠of␠the
6|␠Paris,|␠the|␠the|␠president|→1(79%) →3(53%) →3(57%)|␠the␠the

### 8502 跨度 2 

合并 ␠the␠the␠British␠Qing␠government␠government␠issued␠␠'␠theImOp 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠British|␠the|␠the|␠the|→1(60%) →3(71%) →3(75%)|␠the␠the
2|␠government␠decided|␠British|␠Qing|␠Qing|→1(60%) →3(75%) →3(76%)|␠British␠Qing
3|␠to␠withdraw|␠government|␠government|␠|→1(59%) →3(73%) →3(71%)|␠government␠government
4|␠from␠the|␠issued|␠the|␠|→1(60%) →3(77%) →3(77%)|␠issued␠
5|␠Convention␠of|␠'|␠the|␠'|→1(60%) →3(76%) →3(77%)|␠'␠the
6|␠Paris,|Im|Op|Op|→1(60%) →3(67%) →3(66%)|ImOp

### 8501 跨度 4 

合并 ␠the␠the␠the␠the␠British␠of␠the␠the␠the␠to␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠British␠government␠decided|␠the|␠the|␠the|→1(85%) →3(68%) →3(49%)|␠the␠the␠the␠the
2|␠to␠withdraw␠from␠the|␠British|␠of|␠the|→1(85%) →3(72%) →3(49%)|␠British␠of␠the␠the
3|␠Convention␠of␠Paris,|␠the|␠to|␠the|→1(86%) →3(71%) →2(54%)|␠the␠to␠the␠the

### 8502 跨度 4 

合并 ␠the␠was11␠first.␠the␠the␠to.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠British␠government␠decided|␠the|␠was|1|→1(81%) →3(71%) →3(63%)|␠the␠was11
2|␠to␠withdraw␠from␠the|␠first|.|␠the|→1(81%) →3(71%) →3(69%)|␠first.␠the␠the
3|␠Convention␠of␠Paris,|␠to|.|␠the|→1(81%) →3(71%) →3(61%)|␠to.␠the␠the

## 107 GUM_textbook_alamo-29 

输入 Coahuila y Texas made provisions for jury trials, increased Texas 

原生 's␠capital␠punishment,␠and␠established␠the␠first␠state␠university.␠The 

语料原文 ’s␠representation␠in␠the␠state␠legislature,␠and␠removed␠restrictions␠on␠commerce

### 8501 跨度 2 

合并 's's␠capital␠population␠of␠jury,␠trials␠and␠increased␠the␠jury 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|'s␠capital|'s|'s|'s|→1(79%) →3(52%) →3(68%)|'s's
2|␠punishment,|␠capital|␠number|␠population|→1(79%) →3(52%) →3(70%)|␠capital␠population
3|␠and␠established|␠of|␠jury|␠jury|→1(79%) →3(52%) →3(57%)|␠of␠jury
4|␠the␠first|,|␠trials|,|→1(79%) →3(53%) →3(59%)|,␠trials
5|␠state␠university|␠and|␠increased|␠increased|→1(79%) →3(53%) →3(57%)|␠and␠increased
6|.␠The|␠the|␠jury|␠jury|→1(79%) →3(52%) →3(63%)|␠the␠jury

### 8502 跨度 2 

合并 's's␠number␠in␠of␠␠jury␠to␠the␠the␠and␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|'s␠capital|'s|␠the|'s|→1(60%) →3(78%) →3(77%)|'s's
2|␠punishment,|␠number|␠that|␠in|→1(60%) →3(78%) →3(77%)|␠number␠in
3|␠and␠established|␠of|␠the|␠|→1(60%) →3(78%) →3(77%)|␠of␠
4|␠the␠first|␠jury|␠that|␠of|→1(60%) →3(78%) →3(77%)|␠jury␠to
5|␠state␠university|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
6|.␠The|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠the

### 8501 跨度 4 

合并 's’s␠to␠the's␠the␠the␠the's␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|'s␠capital␠punishment,|'s|’s|␠the|→1(85%) →3(71%) →2(48%)|'s’s␠to␠the
2|␠and␠established␠the␠first|'s|␠the|␠the|→1(86%) →3(72%) →2(55%)|'s␠the␠the␠the
3|␠state␠university.␠The|'s|␠the|␠the|→1(86%) →3(72%) →2(55%)|'s␠the␠the␠the

### 8502 跨度 4 

合并 's's␠the␠the's.␠the␠the␠'s␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|'s␠capital␠punishment,|'s|'s|␠the|→1(80%) →3(72%) →3(59%)|'s's␠the␠the
2|␠and␠established␠the␠first|'s|.|␠the|→1(81%) →3(72%) →3(59%)|'s.␠the␠the
3|␠state␠university.␠The|␠|'s|␠the|→1(81%) →3(72%) →3(60%)|␠'s␠the␠the

## 108 GUM_letter_gorbachev-22 

输入 These services include roads, urban transit networks, parks, and public utility 

原生 ␠services.␠The␠Department␠of␠Transportation␠(DOT)␠is␠responsible␠for 

语料原文 ␠networks␠for␠such␠services␠as␠electricity,␠telephones,␠water␠and

### 8501 跨度 2 

合并 ␠services␠services.␠such␠as␠as␠water␠water,␠supply␠and␠services 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠services.|␠services|␠services|␠services|→1(79%) →3(51%) →3(65%)|␠services␠services
2|␠The␠Department|.|␠such|␠such|→1(79%) →3(53%) →3(56%)|.␠such
3|␠of␠Transportation|␠as|␠as|␠as|→1(79%) →3(53%) →3(59%)|␠as␠as
4|␠(DOT|␠water|␠water|␠water|→1(79%) →3(53%) →3(69%)|␠water␠water
5|)␠is|,|␠supply|␠supply|→1(79%) →3(52%) →3(59%)|,␠supply
6|␠responsible␠for|␠and|␠services|␠services|→1(79%) →3(52%) →3(58%)|␠and␠services

### 8502 跨度 2 

合并 ␠services␠and,␠␠including␠in␠public␠that␠water␠the␠utilities␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠services.|␠services|␠services|␠and|→1(60%) →3(77%) →3(77%)|␠services␠and
2|␠The␠Department|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
3|␠of␠Transportation|␠including|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠including␠in
4|␠(DOT|␠public|␠that|␠as|→1(60%) →3(77%) →3(78%)|␠public␠that
5|)␠is|␠water|␠the|,|→1(60%) →3(77%) →3(77%)|␠water␠the
6|␠responsible␠for|␠utilities|␠the|␠and|→1(60%) →3(77%) →3(77%)|␠utilities␠and

### 8501 跨度 4 

合并 ␠services␠services␠services␠services.␠that␠that␠that␠is␠the␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠services.␠The␠Department|␠services|␠services|␠services|→1(84%) →3(79%) →2(52%)|␠services␠services␠services␠services
2|␠of␠Transportation␠(DOT|.|␠that|␠that|→1(86%) →3(79%) →2(50%)|.␠that␠that␠that
3|)␠is␠responsible␠for|␠is|␠the|␠that|→1(86%) →3(71%) →2(56%)|␠is␠the␠that␠that

### 8502 跨度 4 

合并 ␠services..␠services␠include,,␠to␠roads,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠services.␠The␠Department|␠services|.|␠services|→1(79%) →3(70%) →3(59%)|␠services..␠services
2|␠of␠Transportation␠(DOT|␠include|,|␠to|→1(81%) →3(75%) →3(60%)|␠include,,␠to
3|)␠is␠responsible␠for|␠roads|,|,|→1(81%) →3(74%) →3(60%)|␠roads,,,

## 109 GUM_speech_data-38 

输入 When I joined the cabinet two years ago, based on these ideas -- with a contract -- 

原生 ␠I␠was␠able␠to␠get␠a␠lot␠of␠things␠done.␠I 

语料原文 ␠the␠administration␠asked␠me␠for␠a␠job␠description,␠because␠they've

### 8501 跨度 2 

合并 ␠I␠we␠made␠the␠to␠to␠do␠our␠things␠work␠that␠I 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠I␠was|␠I|␠was|␠we|→1(79%) →3(53%) →3(58%)|␠I␠we
2|␠able␠to|␠made|␠the|␠able|→1(79%) →3(53%) →3(57%)|␠made␠the
3|␠get␠a|␠to|␠to|␠to|→1(79%) →3(53%) →3(61%)|␠to␠to
4|␠lot␠of|␠do|␠the|␠ourselves|→1(79%) →3(53%) →3(62%)|␠do␠our
5|␠things␠done|␠things|␠work|␠work|→1(79%) →3(53%) →3(60%)|␠things␠work
6|.␠I|␠that|␠what|␠I|→1(79%) →3(53%) →3(56%)|␠that␠I

### 8502 跨度 2 

合并 ␠I␠the␠␠the␠the␠the␠␠the␠␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠I␠was|␠I|␠the|␠|→1(60%) →3(77%) →3(77%)|␠I␠the
2|␠able␠to|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
3|␠get␠a|␠the|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠the␠the
4|␠lot␠of|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠things␠done|␠|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠␠the
6|.␠I|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ␠I␠the␠the␠the␠first␠the␠the␠the␠the␠that␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠I␠was␠able␠to|␠I|␠the|␠the|→1(86%) →3(72%) →2(56%)|␠I␠the␠the␠the
2|␠get␠a␠lot␠of|␠first|␠the|␠the|→1(86%) →3(72%) →2(53%)|␠first␠the␠the␠the
3|␠things␠done.␠I|␠the|␠that|␠the|→1(86%) →3(73%) →2(52%)|␠the␠that␠the␠the

### 8502 跨度 4 

合并 ␠I␠was␠to␠to,␠a␠to␠to␠a␠a␠a␠a 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠I␠was␠able␠to|␠I|␠was|␠to|→1(81%) →3(71%) →3(61%)|␠I␠was␠to␠to
2|␠get␠a␠lot␠of|,|␠a|␠to|→1(81%) →3(71%) →3(73%)|,␠a␠to␠to
3|␠things␠done.␠I|␠a|␠a|␠a|→1(81%) →3(71%) →3(62%)|␠a␠a␠a␠a

## 110 GUM_speech_data-25 

输入 You just download, put it onto Raspberry Pi, and then, 

原生 ␠you␠want␠to␠use␠it␠as␠a␠web␠server.␠How␠do 

语料原文 ␠you␠can␠do␠it␠yourself,␠as␠people␠have␠done␠over␠the

### 8501 跨度 2 

合并 ␠you␠you␠want␠able␠to␠write␠the␠the␠file␠file.␠what 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠you␠want|␠you|␠you|␠you|→1(79%) →3(53%) →3(59%)|␠you␠you
2|␠to␠use|␠want|␠it|␠able|→1(79%) →3(53%) →3(59%)|␠want␠able
3|␠it␠as|␠to|␠what|␠write|→1(79%) →3(53%) →3(59%)|␠to␠write
4|␠a␠web|␠the|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠the␠the
5|␠server.|␠file|␠of|␠Raspberry|→1(79%) →3(53%) →3(58%)|␠file␠file
6|␠How␠do|.|␠what|␠I|→1(79%) →3(53%) →3(58%)|.␠what

### 8502 跨度 2 

合并 ␠you␠the␠run␠the␠the␠the␠Python␠that␠you␠the␠downloaded␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠you␠want|␠you|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠you␠the
2|␠to␠use|␠run|␠the|␠to|→1(60%) →3(77%) →3(77%)|␠run␠the
3|␠it␠as|␠the|␠the|␠|→1(60%) →3(77%) →3(77%)|␠the␠the
4|␠a␠web|␠Python|␠that|␠on|→1(60%) →3(77%) →3(77%)|␠Python␠that
5|␠server.|␠you|␠the|␠|→1(60%) →3(77%) →3(77%)|␠you␠the
6|␠How␠do|␠downloaded|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠downloaded␠the

### 8501 跨度 4 

合并 ␠you␠the␠you␠you␠connect␠to␠it␠that␠the␠to␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠you␠want␠to␠use|␠you|␠the|␠you|→1(86%) →3(70%) →2(56%)|␠you␠the␠you␠you
2|␠it␠as␠a␠web|␠connect|␠to|␠that|→1(86%) →3(71%) →2(56%)|␠connect␠to␠it␠that
3|␠server.␠How␠do|␠the|␠to|␠to|→1(86%) →3(71%) →2(55%)|␠the␠to␠to␠to

### 8502 跨度 4 

合并 ␠you␠you␠to␠to␠have,␠the␠the␠the,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠you␠want␠to␠use|␠you|␠you|␠to|→1(81%) →3(75%) →3(61%)|␠you␠you␠to␠to
2|␠it␠as␠a␠web|␠have|,|␠the|→1(81%) →3(73%) →3(60%)|␠have,␠the␠the
3|␠server.␠How␠do|␠the|,|␠to|→1(81%) →3(74%) →3(60%)|␠the,␠to␠to

## 111 GUM_textbook_anthropology-39 

输入 Religious institutions are another common force of enculturation, 

原生 ␠and␠they␠are␠often␠the␠most␠powerful␠and␠influential.␠The␠religious 

语料原文 ␠providing␠explicit␠instruction␠in␠cultural␠rules␠of␠morality␠and␠social␠interaction.

### 8501 跨度 2 

合并 ␠and␠and␠they␠are␠often␠often␠the␠the␠most␠most␠influential. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠they|␠and|␠and|␠and|→1(79%) →3(53%) →3(57%)|␠and␠and
2|␠are␠often|␠they|␠are|␠are|→1(79%) →3(53%) →3(58%)|␠they␠are
3|␠the␠most|␠often|␠the|␠often|→1(79%) →3(53%) →3(57%)|␠often␠often
4|␠powerful␠and|␠the|␠the|␠places|→1(79%) →3(53%) →3(58%)|␠the␠the
5|␠influential.|␠most|␠most|␠most|→1(79%) →3(53%) →3(60%)|␠most␠most
6|␠The␠religious|␠influential|␠to|.|→1(79%) →3(53%) →3(58%)|␠influential.

### 8502 跨度 2 

合并 ␠and␠and␠religious␠are␠education␠that␠is␠the␠most␠of␠most␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠they|␠and|␠the|␠and|→1(60%) →3(78%) →3(78%)|␠and␠and
2|␠are␠often|␠religious|␠the|,|→1(60%) →3(78%) →3(78%)|␠religious␠are
3|␠the␠most|␠education|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠education␠that
4|␠powerful␠and|␠is|␠the|␠|→1(60%) →3(78%) →3(78%)|␠is␠the
5|␠influential.|␠most|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠most␠of
6|␠The␠religious|␠most|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠most␠that

### 8501 跨度 4 

合并 ␠and␠and␠and␠and␠social␠of␠of␠they,␠that.␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠they␠are␠often|␠and|␠and|␠and|→1(86%) →3(68%) →2(55%)|␠and␠and␠and␠and
2|␠the␠most␠powerful␠and|␠social|␠of|␠they|→1(85%) →3(71%) →2(55%)|␠social␠of␠of␠they
3|␠influential.␠The␠religious|,|␠that|␠the|→1(86%) →3(71%) →2(55%)|,␠that.␠the

### 8502 跨度 4 

合并 ␠and␠most␠and␠and␠the,..␠and␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠they␠are␠often|␠and|␠most|␠and|→1(81%) →3(71%) →3(61%)|␠and␠most␠and␠and
2|␠the␠most␠powerful␠and|␠the|,|.|→1(81%) →3(71%) →3(66%)|␠the,..
3|␠influential.␠The␠religious|␠and|␠the|␠the|→1(81%) →3(72%) →3(64%)|␠and␠the␠the␠the

## 112 GUM_letter_gorbachev-23 

输入 A public revenue system should strive to collect as much of the rent of land as possible, allocating the part of rent 

原生 ␠that␠is␠not␠collected␠to␠the␠public␠service␠system.␠This␠is 

语料原文 ␠derived␠from␠nature␠to␠all␠citizens␠equally,␠and␠the␠part␠derived

### 8501 跨度 2 

合并 ␠that␠that␠is␠the␠most␠least␠value␠value␠to␠what␠government␠government 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠is|␠that|␠that|␠income|→1(79%) →3(52%) →3(57%)|␠that␠that
2|␠not␠collected|␠is|␠the|␠the|→1(79%) →3(52%) →3(57%)|␠is␠the
3|␠to␠the|␠most|␠of|␠least|→1(79%) →3(53%) →3(59%)|␠most␠least
4|␠public␠service|␠value|␠value|␠value|→1(79%) →3(52%) →3(59%)|␠value␠value
5|␠system.|␠to|␠what|␠the|→1(79%) →3(53%) →3(56%)|␠to␠what
6|␠This␠is|␠government|␠public|␠government|→1(79%) →3(53%) →3(57%)|␠government␠government

### 8502 跨度 2 

合并 ␠that␠that␠is␠the␠most␠to␠public.␠government␠to␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠is|␠that|␠the|␠|→1(60%) →3(77%) →3(77%)|␠that␠that
2|␠not␠collected|␠is|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠is␠the
3|␠to␠the|␠most|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠most␠to
4|␠public␠service|␠public|␠the|,|→1(60%) →3(78%) →3(78%)|␠public.
5|␠system.|␠government|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠government␠to
6|␠This␠is|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠that␠that␠that␠that␠is␠the␠the␠the␠not␠that␠that␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠is␠not␠collected|␠that|␠that|␠that|→1(85%) →3(73%) →2(54%)|␠that␠that␠that␠that
2|␠to␠the␠public␠service|␠is|␠the|␠the|→1(85%) →3(72%) →2(56%)|␠is␠the␠the␠the
3|␠system.␠This␠is|␠not|␠that|␠that|→1(86%) →3(71%) →2(56%)|␠not␠that␠that␠that

### 8502 跨度 4 

合并 ␠that␠that␠that␠that␠is,␠the␠the␠rent,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠that␠is␠not␠collected|␠that|␠that|␠that|→1(81%) →3(71%) →3(59%)|␠that␠that␠that␠that
2|␠to␠the␠public␠service|␠is|,|␠the|→1(81%) →3(71%) →3(73%)|␠is,␠the␠the
3|␠system.␠This␠is|␠rent|,|␠to|→1(81%) →3(72%) →3(60%)|␠rent,␠to␠to

## 113 GUM_textbook_alamo-19 

输入 Outraged, Edwards and a small party of men took 

原生 ␠to␠the␠streets␠of␠London␠to␠protest␠against␠the␠government’s␠decision 

语料原文 ␠prisoner␠the␠alcalde␠of␠Nacogdoches.

### 8501 跨度 2 

合并 ␠to␠aim␠at␠at␠the’s␠house.␠the␠the␠king. 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the|␠to|␠aim|␠aim|→1(79%) →3(52%) →3(65%)|␠to␠aim
2|␠streets␠of|␠at|␠at|␠at|→1(79%) →3(53%) →3(58%)|␠at␠at
3|␠London␠to|␠the|'s|’s|→1(79%) →3(52%) →3(67%)|␠the’s
4|␠protest␠against|␠house|␠of|.|→1(79%) →3(53%) →3(61%)|␠house.
5|␠the␠government|␠the|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠the␠the
6|’s␠decision|␠king|.|.|→1(79%) →3(53%) →3(63%)|␠king.

### 8502 跨度 2 

合并 ␠to␠to␠the␠the␠house␠that␠the␠the␠␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the|␠to|␠the|␠to|→1(60%) →3(74%) →3(74%)|␠to␠to
2|␠streets␠of|␠the|␠the|␠the|→1(60%) →3(76%) →3(77%)|␠the␠the
3|␠London␠to|␠house|␠that|␠to|→1(60%) →3(77%) →3(77%)|␠house␠that
4|␠protest␠against|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the
5|␠the␠government|␠|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠␠the
6|’s␠decision|␠the|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠the␠the

### 8501 跨度 4 

合并 ␠to␠refuge␠refuge␠refuge␠in␠the␠the␠the␠␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the␠streets␠of|␠to|␠refuge|␠refuge|→1(85%) →3(65%) →3(50%)|␠to␠refuge␠refuge␠refuge
2|␠London␠to␠protest␠against|␠in|␠the|␠the|→1(86%) →3(71%) →2(55%)|␠in␠the␠the␠the
3|␠the␠government’s␠decision|␠|␠of|␠the|→1(86%) →3(69%) →2(51%)|␠␠of␠the␠the

### 8502 跨度 4 

合并 ␠to␠to␠to␠to␠the␠and␠and␠and␠to␠to␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the␠streets␠of|␠to|␠to|␠to|→1(81%) →3(71%) →3(62%)|␠to␠to␠to␠to
2|␠London␠to␠protest␠against|␠the|␠and|␠and|→1(81%) →3(71%) →3(72%)|␠the␠and␠and␠and
3|␠the␠government’s␠decision|␠to|␠to|␠to|→1(81%) →3(71%) →3(72%)|␠to␠to␠to␠to

## 114 GUM_academic_huh-13 

输入 Thus, in contrast to what has been presumed for interjections in general [7], [8] and for huh? in particular [ 

原生 9],␠[10],␠the␠use␠of␠interjections␠in 

语料原文 9],␠[10],␠we␠find␠that␠this␠item␠is

### 8501 跨度 2 

合并 99],],␠the␠we␠present␠present␠a␠study␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|9],|9|9|9|→1(79%) →3(51%) →3(56%)|99
2|␠[1|],|],|],|→1(79%) →3(53%) →3(56%)|],],
3|0],|␠the|␠in|␠we|→1(79%) →3(52%) →3(57%)|␠the␠we
4|␠the␠use|␠present|␠present|␠present|→1(79%) →3(52%) →3(57%)|␠present␠present
5|␠of␠inter|␠a|␠study|␠study|→1(79%) →3(53%) →3(55%)|␠a␠study
6|jections␠in|␠that|␠that|␠the|→1(79%) →3(53%) →3(56%)|␠that␠the

### 8502 跨度 2 

合并 9?]],␠the␠the␠the␠inter␠in␠the␠the␠in␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|9],|9|?]|,|→1(60%) →3(72%) →3(72%)|9?]
2|␠[1|],|␠the|␠|→1(60%) →3(77%) →3(77%)|],␠the
3|0],|␠the|␠the|␠in|→1(60%) →3(78%) →3(77%)|␠the␠the
4|␠the␠use|␠inter|␠that|␠in|→1(60%) →3(77%) →3(76%)|␠inter␠in
5|␠of␠inter|␠the|␠the|␠|→1(60%) →3(76%) →3(76%)|␠the␠the
6|jections␠in|␠in|␠the|␠in|→1(60%) →3(78%) →3(77%)|␠in␠the

### 8501 跨度 4 

合并 999␠the9],␠the␠the␠inter␠and␠and␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|9],␠[1|9|9|␠the|→1(84%) →3(70%) →2(52%)|999␠the
2|0],␠the␠use|9|],|␠the|→1(86%) →3(71%) →2(54%)|9],␠the␠the
3|␠of␠interjections␠in|␠inter|␠and|␠the|→1(85%) →3(70%) →2(56%)|␠inter␠and␠and␠the

### 8502 跨度 4 

合并 99999,,,1111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|9],␠[1|9|9|9|→1(81%) →3(75%) →3(61%)|9999
2|0],␠the␠use|9|,|,|→1(81%) →3(75%) →3(61%)|9,,,
3|␠of␠interjections␠in|1|1|1|→1(81%) →3(76%) →3(59%)|1111

## 115 GUM_letter_gorbachev-31 

输入 Third, subsequent resale of land would enable speculators to make large profits unrelated 

原生 ␠to␠the␠price␠of␠the␠land␠itself.␠The␠government␠would␠have 

语料原文 ␠to␠any␠productive␠services␠they␠offer,␠resulting␠in␠needless␠inequ

### 8501 跨度 2 

合并 ␠to␠simply␠the␠price␠price␠value␠of␠it␠land␠land.␠it 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the|␠to|␠simply|␠to|→1(79%) →3(53%) →3(56%)|␠to␠simply
2|␠price␠of|␠the|␠the|␠land|→1(79%) →3(52%) →3(58%)|␠the␠price
3|␠the␠land|␠price|␠value|␠value|→1(79%) →3(52%) →3(60%)|␠price␠value
4|␠itself.|␠of|␠what|␠an|→1(79%) →3(53%) →3(55%)|␠of␠it
5|␠The␠government|␠land|␠land|␠land|→1(79%) →3(53%) →3(55%)|␠land␠land
6|␠would␠have|.|␠what|␠a|→1(79%) →3(53%) →3(56%)|.␠it

### 8502 跨度 2 

合并 ␠to␠␠land␠the␠sale␠the␠␠the␠land␠that␠␠ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠
2|␠price␠of|␠land|␠the|␠of|→1(60%) →3(78%) →3(77%)|␠land␠the
3|␠the␠land|␠sale|␠the|␠|→1(60%) →3(78%) →3(77%)|␠sale␠the
4|␠itself.|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
5|␠The␠government|␠land|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠land␠that
6|␠would␠have|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠

### 8501 跨度 4 

合并 ␠to␠the␠the␠the␠price␠of␠the␠the␠land␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the␠price␠of|␠to|␠the|␠the|→1(86%) →3(72%) →2(55%)|␠to␠the␠the␠the
2|␠the␠land␠itself.|␠price|␠of|␠the|→1(85%) →3(71%) →2(50%)|␠price␠of␠the␠the
3|␠The␠government␠would␠have|␠land|␠the|␠the|→1(86%) →3(73%) →2(55%)|␠land␠the␠the␠the

### 8502 跨度 4 

合并 ␠to␠to␠to␠to␠the,,␠the␠price,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠the␠price␠of|␠to|␠to|␠to|→1(81%) →3(75%) →3(60%)|␠to␠to␠to␠to
2|␠the␠land␠itself.|␠the|,|␠the|→1(81%) →3(71%) →3(59%)|␠the,,␠the
3|␠The␠government␠would␠have|␠price|,|␠the|→1(81%) →3(72%) →3(59%)|␠price,␠the␠the

## 116 GUM_textbook_history-51 

输入 Among these were the Pyramid of the Sun (which is two hundred feet high 

原生 ),␠the␠Great␠Pyramid␠of␠Khufu,␠and␠the␠Great 

语料原文 )␠and␠the␠Pyramid␠of␠the␠Moon␠(one␠hundred␠and␠fifty

### 8501 跨度 2 

合并 ),␠now␠was␠the␠most␠was␠ancient␠ancient␠Egyptian␠structures?↵␠built 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|),␠the|),|␠what|␠I|→1(79%) →3(53%) →3(56%)|),␠now
2|␠Great␠Pyramid|␠was|␠the|␠the|→1(79%) →3(53%) →3(58%)|␠was␠the
3|␠of␠Kh|␠most|␠of|␠largest|→1(79%) →3(53%) →3(61%)|␠most␠was
4|ufu|␠ancient|␠ancient|␠ancient|→1(79%) →3(53%) →3(58%)|␠ancient␠ancient
5|,␠and|␠Egyptian|,|␠structures|→1(79%) →3(53%) →3(59%)|␠Egyptian␠structures
6|␠the␠Great|?↵|␠that|␠I|→1(79%) →3(53%) →3(57%)|?↵␠built

### 8502 跨度 2 

合并 ),␠␠the␠the␠Sphinx␠Pyramid␠of␠the␠G␠the␠␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|),␠the|),|␠the|␠|→1(60%) →3(78%) →3(78%)|),␠
2|␠Great␠Pyramid|␠the|␠the|␠the|→1(60%) →3(76%) →3(76%)|␠the␠the
3|␠of␠Kh|␠Sphinx|␠Pyramid|␠|→1(60%) →3(75%) →3(74%)|␠Sphinx␠Pyramid
4|ufu|␠of|␠the|␠|→1(60%) →3(78%) →3(78%)|␠of␠the
5|,␠and|␠G|␠the|␠|→1(60%) →3(76%) →3(77%)|␠G␠the
6|␠the␠Great|␠|␠the|␠in|→1(60%) →3(77%) →3(78%)|␠␠the

### 8501 跨度 4 

合并 ),␠the␠some␠some␠two␠of␠of␠of␠the␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|),␠the␠Great␠Pyramid|),|␠the|␠some|→1(86%) →3(69%) →3(64%)|),␠the␠some␠some
2|␠of␠Khufu|␠two|␠of|␠of|→1(85%) →3(66%) →2(53%)|␠two␠of␠of␠of
3|,␠and␠the␠Great|␠the|␠of|␠the|→1(85%) →3(68%) →2(54%)|␠the␠of␠the␠the

### 8502 跨度 4 

合并 ),␠and␠was␠and␠the␠was␠was␠the␠the,␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|),␠the␠Great␠Pyramid|),|␠and|␠and|→1(81%) →3(77%) →3(59%)|),␠and␠was␠and
2|␠of␠Khufu|␠the|␠was|␠the|→1(81%) →3(71%) →3(61%)|␠the␠was␠was␠the
3|,␠and␠the␠Great|␠the|,|␠the|→1(81%) →3(70%) →3(59%)|␠the,␠the␠the

## 117 GUM_textbook_history-47 

输入 One of the largest population centers in pre-Columbian America and home to more than 100,000 people 

原生 ,␠the␠city␠of␠Puebla␠is␠located␠in␠the␠state 

语料原文 ␠at␠its␠height␠in␠about␠500␠CE,␠Te

### 8501 跨度 2 

合并 ,␠live␠in␠are␠the␠are␠the␠are␠in␠are␠the␠are 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the|,|␠today|␠live|→1(79%) →3(53%) →3(56%)|,␠live
2|␠city␠of|␠in|␠are|␠are|→1(79%) →3(53%) →3(58%)|␠in␠are
3|␠Pue|␠the|␠are|␠are|→1(79%) →3(53%) →3(59%)|␠the␠are
4|bla␠is|␠the|␠are|␠located|→1(79%) →3(53%) →3(58%)|␠the␠are
5|␠located␠in|␠in|␠are|␠are|→1(79%) →3(53%) →3(58%)|␠in␠are
6|␠the␠state|␠the|␠are|␠are|→1(79%) →3(53%) →3(59%)|␠the␠are

### 8502 跨度 2 

合并 ,␠the␠the␠in␠ancient␠of␠the␠the␠is␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠the
2|␠city␠of|␠the|␠the|␠in|→1(60%) →3(76%) →3(77%)|␠the␠in
3|␠Pue|␠ancient|␠that|␠of|→1(60%) →3(74%) →3(75%)|␠ancient␠of
4|bla␠is|␠the|␠the|,|→1(60%) →3(76%) →3(76%)|␠the␠the
5|␠located␠in|␠is|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠is␠the
6|␠the␠state|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ,␠the␠the␠today␠is␠is␠of␠the␠the␠of␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the␠city␠of|,|␠the|␠today|→1(86%) →3(71%) →3(51%)|,␠the␠the␠today
2|␠Puebla␠is|␠is|␠is|␠the|→1(86%) →3(68%) →2(55%)|␠is␠is␠of␠the
3|␠located␠in␠the␠state|␠the|␠of|␠of|→1(86%) →3(70%) →2(52%)|␠the␠of␠of␠of

### 8502 跨度 4 

合并 ,␠live␠live␠live␠and␠and␠and␠and␠work... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠the␠city␠of|,|␠live|␠live|→1(81%) →3(78%) →3(76%)|,␠live␠live␠live
2|␠Puebla␠is|␠and|␠and|␠and|→1(81%) →3(71%) →3(75%)|␠and␠and␠and␠and
3|␠located␠in␠the␠state|␠work|.|.|→1(81%) →3(71%) →3(77%)|␠work...

## 118 GUM_textbook_alamo-6 

输入 The alcalde sent a written record of the proceeding to a judge 

原生 ,␠who␠then␠issued␠a␠ruling␠that␠the␠meeting␠was␠not␠valid 

语料原文 ␠in␠Saltillo,␠the␠state␠capital,␠who␠decided␠the

### 8501 跨度 2 

合并 ,␠What␠was␠the␠judge␠judge's␠to␠do␠what?␠next 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who|,|␠what|␠I|→1(79%) →3(53%) →3(56%)|,␠What
2|␠then␠issued|␠was|␠the|␠the|→1(79%) →3(53%) →3(57%)|␠was␠the
3|␠a␠ruling|␠judge|␠judge|␠judge|→1(79%) →3(53%) →3(57%)|␠judge␠judge
4|␠that␠the|'s|␠to|␠to|→1(79%) →3(52%) →3(56%)|'s␠to
5|␠meeting␠was|␠do|␠the|␠what|→1(79%) →3(52%) →3(57%)|␠do␠what
6|␠not␠valid|?|␠next|␠next|→1(79%) →3(53%) →3(57%)|?␠next

### 8502 跨度 2 

合并 ,␠␠but␠the␠judge␠the␠judge␠the␠judge␠the␠judge␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who|,|␠the|␠|→1(60%) →3(78%) →3(78%)|,␠
2|␠then␠issued|␠but|␠the|␠to|→1(60%) →3(78%) →3(77%)|␠but␠the
3|␠a␠ruling|␠judge|␠the|␠|→1(60%) →3(77%) →3(77%)|␠judge␠the
4|␠that␠the|␠judge|␠the|␠|→1(60%) →3(78%) →3(77%)|␠judge␠the
5|␠meeting␠was|␠judge|␠the|␠|→1(60%) →3(78%) →3(78%)|␠judge␠the
6|␠not␠valid|␠judge|␠the|␠|→1(60%) →3(78%) →3(78%)|␠judge␠the

### 8501 跨度 4 

合并 ,␠the␠the␠the␠judge␠judge␠the␠the,␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who␠then␠issued|,|␠the|␠the|→1(86%) →3(72%) →2(53%)|,␠the␠the␠the
2|␠a␠ruling␠that␠the|␠judge|␠judge|␠the|→1(86%) →3(69%) →2(54%)|␠judge␠judge␠the␠the
3|␠meeting␠was␠not␠valid|,|␠the|␠the|→1(86%) →3(69%) →2(56%)|,␠the␠the␠the

### 8502 跨度 4 

合并 ,␠who␠to␠to␠in␠on␠in␠the␠the,␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,␠who␠then␠issued|,|␠who|␠to|→1(81%) →3(79%) →3(64%)|,␠who␠to␠to
2|␠a␠ruling␠that␠the|␠in|␠on|␠the|→1(81%) →3(72%) →3(74%)|␠in␠on␠in␠the
3|␠meeting␠was␠not␠valid|␠the|,|␠to|→1(81%) →3(71%) →3(59%)|␠the,␠to␠to

## 119 GUM_letter_gorbachev-25 

输入 Government agencies that use land should be charged the same rentals as others for the land they use, or services will 

原生 ␠be␠provided␠by␠the␠government.␠This␠is␠an␠example␠of␠which 

语料原文 ␠not␠be␠adequately␠financed␠and␠agencies␠will␠not␠have␠adequate␠incentive␠or

### 8501 跨度 2 

合并 ␠be␠not␠provided.␠the␠the␠land.␠(␠the.↵␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠be␠provided|␠be|␠not|␠not|→1(79%) →3(53%) →3(65%)|␠be␠not
2|␠by␠the|␠provided|␠the|.|→1(79%) →3(52%) →3(59%)|␠provided.
3|␠government.|␠the|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠the␠the
4|␠This␠is|␠land|.|.|→1(79%) →3(52%) →3(57%)|␠land.
5|␠an␠example|␠(|␠the|␠the|→1(79%) →3(52%) →3(57%)|␠(␠the
6|␠of␠which|.↵|␠the|␠the|→1(79%) →3(53%) →3(56%)|.↵␠the

### 8502 跨度 2 

合并 ␠be␠not␠provided␠to␠the␠the␠land␠that␠the␠the␠land␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠be␠provided|␠be|␠not|␠not|→1(60%) →3(78%) →3(77%)|␠be␠not
2|␠by␠the|␠provided|␠to|␠to|→1(60%) →3(77%) →3(76%)|␠provided␠to
3|␠government.|␠the|␠the|.|→1(60%) →3(78%) →3(78%)|␠the␠the
4|␠This␠is|␠land|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠land␠that
5|␠an␠example|␠the|␠the|.|→1(60%) →3(78%) →3(78%)|␠the␠the
6|␠of␠which|␠land|␠that|␠to|→1(60%) →3(78%) →3(78%)|␠land␠that

### 8501 跨度 4 

合并 ␠be␠not.␠be␠provided␠to␠the␠it␠the␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠be␠provided␠by␠the|␠be|␠not|␠be|→1(85%) →3(70%) →2(56%)|␠be␠not.␠be
2|␠government.␠This␠is|␠provided|␠to|␠it|→1(86%) →3(71%) →2(55%)|␠provided␠to␠the␠it
3|␠an␠example␠of␠which|␠the|␠the|␠the|→1(86%) →3(74%) →2(56%)|␠the␠the␠the␠the

### 8502 跨度 4 

合并 ␠be...␠.␠the␠to␠to␠..␠to␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠be␠provided␠by␠the|␠be|.|.|→1(81%) →3(76%) →3(71%)|␠be...
2|␠government.␠This␠is|␠.|␠the|␠to|→1(81%) →3(74%) →3(60%)|␠.␠the␠to␠to
3|␠an␠example␠of␠which|␠.|.|␠the|→1(81%) →3(73%) →3(60%)|␠..␠to␠the

## 120 GUM_textbook_history-25 

输入 Although marked by great topographic, linguistic, and cultural diversity, 

原生 ␠the␠region␠is␠also␠known␠for␠its␠rich␠cultural␠heritage,␠including 

语料原文 ␠this␠region␠cradled␠a␠number␠of␠civilizations␠with␠similar␠characteristics

### 8501 跨度 2 

合并 ␠the␠is␠most␠is␠to␠country␠which␠which␠is␠country␠the␠known 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠region|␠the|␠is|␠is|→1(79%) →3(53%) →3(60%)|␠the␠is
2|␠is␠also|␠most|␠is|␠home|→1(79%) →3(53%) →3(57%)|␠most␠is
3|␠known␠for|␠to|␠country|␠country|→1(79%) →3(53%) →3(58%)|␠to␠country
4|␠its␠rich|␠which|'s|␠known|→1(79%) →3(53%) →3(57%)|␠which␠which
5|␠cultural␠heritage|␠is|␠is|␠country|→1(79%) →3(53%) →3(59%)|␠is␠country
6|,␠including|␠the|␠is|␠known|→1(79%) →3(53%) →3(57%)|␠the␠known

### 8502 跨度 2 

合并 ␠the␠and␠region␠of␠is␠the␠most␠in␠most␠of␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠region|␠the|␠the|␠and|→1(60%) →3(73%) →3(77%)|␠the␠and
2|␠is␠also|␠region|␠that|␠of|→1(60%) →3(77%) →3(78%)|␠region␠of
3|␠known␠for|␠is|␠the|␠|→1(60%) →3(77%) →3(78%)|␠is␠the
4|␠its␠rich|␠most|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠most␠in
5|␠cultural␠heritage|␠most|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠most␠of
6|,␠including|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠the␠is␠is␠the␠most␠of␠of␠the␠countries␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠region␠is␠also|␠the|␠is|␠the|→1(86%) →3(69%) →2(57%)|␠the␠is␠is␠the
2|␠known␠for␠its␠rich|␠most|␠of|␠the|→1(86%) →3(71%) →2(51%)|␠most␠of␠of␠the
3|␠cultural␠heritage,␠including|␠countries|␠that|␠the|→1(86%) →3(71%) →3(51%)|␠countries␠that␠that␠the

### 8502 跨度 4 

合并 ␠the␠is␠is␠and␠the,,␠the␠and␠and␠and␠and 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠the␠region␠is␠also|␠the|␠is|␠and|→1(81%) →3(71%) →3(59%)|␠the␠is␠is␠and
2|␠known␠for␠its␠rich|␠the|,|␠the|→1(81%) →3(71%) →3(59%)|␠the,,␠the
3|␠cultural␠heritage,␠including|␠and|␠and|␠and|→1(81%) →3(71%) →3(60%)|␠and␠and␠and␠and

## 121 GUM_speech_data-15 

输入 We set up points when the people don't have the resource 

原生 ␠to␠do␠it.␠The␠point␠is␠that␠the␠people␠have␠the 

语料原文 ␠to␠go␠to,␠indigenous␠places,␠places␠in␠the␠mountains.

### 8501 跨度 2 

合并 ␠to␠what␠do␠the␠work.␠they␠they␠can␠what␠they␠they 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠do|␠to|␠what|␠they|→1(79%) →3(53%) →3(58%)|␠to␠what
2|␠it.|␠do|␠the|␠them|→1(79%) →3(53%) →3(58%)|␠do␠the
3|␠The␠point|␠work|␠what|.|→1(79%) →3(53%) →3(58%)|␠work.
4|␠is␠that|␠they|␠they|␠they|→1(79%) →3(53%) →3(57%)|␠they␠they
5|␠the␠people|␠can|␠what|␠what|→1(79%) →3(53%) →3(57%)|␠can␠what
6|␠have␠the|␠they|␠they|␠they|→1(79%) →3(53%) →3(59%)|␠they␠they

### 8502 跨度 2 

合并 ␠to␠␠do␠the␠work␠the␠work␠the␠␠the␠work␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠do|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠
2|␠it.|␠do|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠do␠the
3|␠The␠point|␠work|␠the|␠|→1(60%) →3(78%) →3(78%)|␠work␠the
4|␠is␠that|␠work|␠the|␠|→1(60%) →3(78%) →3(78%)|␠work␠the
5|␠the␠people|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠the
6|␠have␠the|␠work|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠work␠the

### 8501 跨度 4 

合并 ␠to␠they␠they␠they␠have␠to␠to␠that␠the␠that␠to␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠do␠it.|␠to|␠they|␠they|→1(86%) →3(73%) →2(56%)|␠to␠they␠they␠they
2|␠The␠point␠is␠that|␠have|␠to|␠that|→1(86%) →3(69%) →2(56%)|␠have␠to␠to␠that
3|␠the␠people␠have␠the|␠the|␠that|␠that|→1(86%) →3(69%) →2(54%)|␠the␠that␠to␠that

### 8502 跨度 4 

合并 ␠to␠to␠to␠to␠do,␠the␠the␠the␠to␠to␠to 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠to␠do␠it.|␠to|␠to|␠to|→1(81%) →3(78%) →3(59%)|␠to␠to␠to␠to
2|␠The␠point␠is␠that|␠do|,|␠the|→1(81%) →3(72%) →3(66%)|␠do,␠the␠the
3|␠the␠people␠have␠the|␠the|␠to|␠to|→1(81%) →3(72%) →3(60%)|␠the␠to␠to␠to

## 122 GUM_speech_data-39 

输入 Instead of a job description, I just wrote them a poem, a 

原生 ␠poem␠about␠the␠people␠who␠work␠in␠the␠workplace.␠I␠wanted 

语料原文 ␠prayer,␠which␠I'm␠going␠to␠read␠to␠you␠as␠a

### 8501 跨度 2 

合并 ␠poem␠short,␠I␠a␠myself␠poem␠poem.␠I␠did␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠poem␠about|␠poem|␠short|␠poem|→1(79%) →3(54%) →3(63%)|␠poem␠short
2|␠the␠people|,|␠about|␠I|→1(79%) →3(53%) →3(57%)|,␠I
3|␠who␠work|␠a|␠a|␠myself|→1(79%) →3(53%) →3(57%)|␠a␠myself
4|␠in␠the|␠poem|␠poem|␠poem|→1(79%) →3(53%) →3(58%)|␠poem␠poem
5|␠workplace.|.|␠what|␠I|→1(79%) →3(53%) →3(57%)|.␠I
6|␠I␠wanted|␠did|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠did␠the

### 8502 跨度 2 

合并 ␠poem␠that␠I␠the␠wrote␠the␠write␠the␠a␠the␠poem␠that 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠poem␠about|␠poem|␠that|␠to|→1(60%) →3(78%) →3(77%)|␠poem␠that
2|␠the␠people|␠I|␠the|␠|→1(60%) →3(78%) →3(78%)|␠I␠the
3|␠who␠work|␠wrote|␠the|␠to|→1(60%) →3(78%) →3(78%)|␠wrote␠the
4|␠in␠the|␠write|␠the|␠|→1(60%) →3(78%) →3(78%)|␠write␠the
5|␠workplace.|␠a|␠the|␠|→1(60%) →3(78%) →3(78%)|␠a␠the
6|␠I␠wanted|␠poem|␠the|␠|→1(60%) →3(78%) →3(78%)|␠poem␠that

### 8501 跨度 4 

合并 ␠poem1␠about␠the␠is␠the␠the␠the␠the␠that␠that␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠poem␠about␠the␠people|␠poem|1|␠the|→1(86%) →3(60%) →2(56%)|␠poem1␠about␠the
2|␠who␠work␠in␠the|␠is|␠the|␠the|→1(86%) →3(69%) →2(56%)|␠is␠the␠the␠the
3|␠workplace.␠I␠wanted|␠the|␠that|␠the|→1(86%) →3(68%) →2(56%)|␠the␠that␠that␠the

### 8502 跨度 4 

合并 ␠poem111..␠I␠a␠I␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠poem␠about␠the␠people|␠poem|1|1|→1(81%) →3(75%) →3(59%)|␠poem111
2|␠who␠work␠in␠the|.|.|␠a|→1(81%) →3(73%) →3(61%)|..␠I␠a
3|␠workplace.␠I␠wanted|␠I|␠the|␠the|→1(81%) →3(74%) →3(62%)|␠I␠the␠the␠the

## 123 GUM_textbook_history-16 

输入 Recent research along the west coast of South America suggests that migrant populations 

原生 ␠are␠increasing␠in␠the␠region.␠The␠population␠of␠the␠region␠is 

语料原文 ␠may␠have␠traveled␠down␠this␠coast␠by␠water␠as␠well␠as␠by

### 8501 跨度 2 

合并 ␠are␠traveling␠in␠a␠search␠search␠for␠what␠food␠food.␠shortages 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠increasing|␠are|␠traveling|␠traveling|→1(79%) →3(53%) →3(58%)|␠are␠traveling
2|␠in␠the|␠in|␠the|␠a|→1(79%) →3(53%) →3(59%)|␠in␠a
3|␠region.|␠search|␠and|␠search|→1(79%) →3(53%) →3(64%)|␠search␠search
4|␠The␠population|␠for|␠what|␠a|→1(79%) →3(53%) →3(60%)|␠for␠what
5|␠of␠the|␠food|␠food|␠food|→1(79%) →3(53%) →3(59%)|␠food␠food
6|␠region␠is|.|␠shortages|␠shortages|→1(79%) →3(53%) →3(56%)|.␠shortages

### 8502 跨度 2 

合并 ␠are␠the␠more␠in␠␠that␠the␠the␠population␠in␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠increasing|␠are|␠the|␠|→1(60%) →3(78%) →3(78%)|␠are␠the
2|␠in␠the|␠more|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠more␠in
3|␠region.|␠|␠that|␠of|→1(60%) →3(78%) →3(78%)|␠␠that
4|␠The␠population|␠the|␠the|␠|→1(60%) →3(78%) →3(77%)|␠the␠the
5|␠of␠the|␠population|␠that|␠in|→1(60%) →3(78%) →3(78%)|␠population␠in
6|␠region␠is|␠the|␠the|␠|→1(60%) →3(78%) →3(78%)|␠the␠the

### 8501 跨度 4 

合并 ␠are␠the␠that␠of␠the␠of␠of␠of␠the␠of␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠increasing␠in␠the|␠are|␠the|␠of|→1(86%) →3(72%) →2(54%)|␠are␠the␠that␠of
2|␠region.␠The␠population|␠the|␠of|␠of|→1(86%) →3(71%) →2(54%)|␠the␠of␠of␠of
3|␠of␠the␠region␠is|␠the|␠of|␠of|→1(86%) →3(70%) →2(55%)|␠the␠of␠of␠of

### 8502 跨度 4 

合并 ␠are␠on␠living␠of␠the,,,␠and,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠are␠increasing␠in␠the|␠are|␠on|␠of|→1(81%) →3(77%) →3(65%)|␠are␠on␠living␠of
2|␠region.␠The␠population|␠the|,|,|→1(81%) →3(71%) →3(59%)|␠the,,,
3|␠of␠the␠region␠is|␠and|,|,|→1(81%) →3(71%) →3(59%)|␠and,,,

## 124 GUM_textbook_history-18 

输入 With this agricultural revolution, and the more abundant and reliable food supplies it brought, populations 

原生 ␠grew.␠The␠population␠of␠the␠United␠States␠in␠18 

语料原文 ␠grew␠and␠people␠were␠able␠to␠develop␠a␠more␠settled␠way␠of

### 8501 跨度 2 

合并 ␠grew␠around␠the␠world␠␠population␠in␠the␠␠world␠␠was 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠grew.|␠grew|␠around|␠around|→1(79%) →3(53%) →3(57%)|␠grew␠around
2|␠The␠population|␠the|.|␠world|→1(79%) →3(53%) →3(57%)|␠the␠world
3|␠of␠the|␠|␠population|␠population|→1(79%) →3(53%) →3(57%)|␠␠population
4|␠United␠States|␠in|␠the|␠the|→1(79%) →3(53%) →3(56%)|␠in␠the
5|␠in␠|␠|.|␠world|→1(79%) →3(53%) →3(58%)|␠␠world
6|18|␠|␠was|␠was|→1(79%) →3(53%) →3(56%)|␠␠was

### 8502 跨度 2 

合并 ␠grew␠in␠rapidly␠␠␠1␠the␠␠1␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠grew.|␠grew|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠grew␠in
2|␠The␠population|␠rapidly|␠the|␠|→1(60%) →3(78%) →3(78%)|␠rapidly␠
3|␠of␠the|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠
4|␠United␠States|1|␠the|␠to|→1(60%) →3(78%) →3(78%)|1␠the
5|␠in␠|␠|␠the|␠|→1(60%) →3(78%) →3(78%)|␠␠
6|18|1|␠the|␠to|→1(60%) →3(78%) →3(78%)|1␠the

### 8501 跨度 4 

合并 ␠grew␠in␠in␠of␠the␠and␠and␠and␠the␠of␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠grew.␠The␠population|␠grew|␠in|␠of|→1(86%) →3(71%) →2(50%)|␠grew␠in␠in␠of
2|␠of␠the␠United␠States|␠the|␠and|␠and|→1(86%) →3(66%) →2(50%)|␠the␠and␠and␠and
3|␠in␠18|␠the|␠of|␠of|→1(86%) →3(70%) →2(54%)|␠the␠of␠of␠of

### 8502 跨度 4 

合并 ␠grew␠in␠in␠in␠the␠and␠and␠and␠the... 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠grew.␠The␠population|␠grew|␠in|␠in|→1(81%) →3(73%) →3(67%)|␠grew␠in␠in␠in
2|␠of␠the␠United␠States|␠the|␠and|␠and|→1(81%) →3(72%) →3(59%)|␠the␠and␠and␠and
3|␠in␠18|␠the|.|.|→1(81%) →3(71%) →3(59%)|␠the...

## 125 GUM_academic_huh-27 

输入 Extract 3 Lao (Laos) [CONV_ 

原生 1]␠and␠3␠Lao␠(Laos)␠[ 

语料原文 050815c_03.1

### 8501 跨度 2 

合并 1]1␠and␠␠3␠is␠L␠Laoao 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1]|1|]|.|→1(79%) →3(50%) →3(53%)|1]
2|␠and␠|1|␠and|␠and|→1(79%) →3(53%) →3(59%)|1␠and
3|3␠L|␠|␠|␠paste|→1(79%) →3(53%) →3(61%)|␠␠
4|ao␠(|3|␠is|3|→1(79%) →3(53%) →3(58%)|3␠is
5|Laos|␠L|␠L|␠L|→1(79%) →3(53%) →3(58%)|␠L␠L
6|)␠[|ao|ao|.|→1(79%) →3(53%) →3(57%)|aoao

### 8502 跨度 2 

合并 1]␠␠3␠of␠L␠␠␠the␠␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1]|1|]|␠and|→1(60%) →3(74%) →3(76%)|1]
2|␠and␠|␠|␠the|␠|→1(60%) →3(77%) →3(77%)|␠␠
3|3␠L|3|␠that|␠of|→1(60%) →3(78%) →3(77%)|3␠of
4|ao␠(|␠L|␠the|␠|→1(60%) →3(77%) →3(77%)|␠L␠
5|Laos|␠|␠the|␠|→1(60%) →3(78%) →3(77%)|␠␠the
6|)␠[|␠|␠the|␠of|→1(60%) →3(78%) →3(78%)|␠␠of

### 8501 跨度 4 

合并 100]011␠the0␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1]␠and␠|1|0|]|→1(83%) →3(70%) →2(52%)|100]
2|3␠Lao␠(|0|1|␠the|→1(85%) →3(71%) →2(57%)|011␠the
3|Laos)␠[|0|␠the|␠the|→1(85%) →3(72%) →2(56%)|0␠the␠the␠the

### 8502 跨度 4 

合并 1]].␠from␠from␠from␠from␠the11␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1]␠and␠|1|]|.|→1(81%) →3(71%) →3(58%)|1]].
2|3␠Lao␠(|␠from|␠from|␠from|→1(81%) →3(73%) →3(59%)|␠from␠from␠from␠from
3|Laos)␠[|␠the|1|␠the|→1(81%) →3(71%) →3(59%)|␠the11␠the

## 126 GUM_news_imprisoned-14 

输入 On board the Freewinds, Paris claims that she was working from 6: 

原生 00␠AM␠to␠10:00␠PM, 

语料原文 00am␠to␠midnight␠and␠due␠to␠lack␠of␠sleep␠ended

### 8501 跨度 2 

合并 000␠AM␠to␠until␠␠midnight1␠the:␠AM 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00|0|0|0|→1(79%) →3(54%) →3(59%)|00
2|␠AM␠to|0|␠AM|␠AM|→1(79%) →3(53%) →3(57%)|0␠AM
3|␠1|␠to|␠until|␠to|→1(79%) →3(53%) →3(57%)|␠to␠until
4|0:|␠|␠|␠midnight|→1(79%) →3(53%) →3(61%)|␠␠midnight
5|00|1|␠midnight|9|→1(79%) →3(53%) →3(57%)|1␠the
6|␠PM,|:|␠AM|␠AM|→1(79%) →3(53%) →3(56%)|:␠AM

### 8502 跨度 2 

合并 000␠a.␠␠to␠␠116 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00|0|0|0|→1(60%) →3(77%) →3(77%)|00
2|␠AM␠to|0|␠a|␠a|→1(60%) →3(78%) →3(78%)|0␠a
3|␠1|.|.m|␠|→1(60%) →3(78%) →3(78%)|.␠
4|0:|␠to|␠the|␠|→1(60%) →3(78%) →3(78%)|␠to␠
5|00|␠|1|␠|→1(60%) →3(78%) →3(78%)|␠1
6|␠PM,|1|6|0|→1(60%) →3(78%) →3(78%)|16

### 8501 跨度 4 

合并 00␠he␠the␠to␠to␠the␠the␠␠the␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00␠AM␠to|0|0|␠the|→1(86%) →3(63%) →2(56%)|00␠he␠the
2|␠10:|␠to|␠to|␠the|→1(86%) →3(72%) →2(56%)|␠to␠to␠the␠the
3|00␠PM,|␠|␠the|␠the|→1(86%) →3(70%) →2(56%)|␠␠the␠the␠the

### 8502 跨度 4 

合并 000.00␠on␠a..␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00␠AM␠to|0|0|.|→1(81%) →3(75%) →3(59%)|000.
2|␠10:|0|0|␠a|→1(81%) →3(74%) →3(59%)|00␠on␠a
3|00␠PM,|.|.|␠the|→1(81%) →3(74%) →3(59%)|..␠the␠the

## 127 GUM_academic_huh-36 

输入 Therefore we collected data from recordings of naturally occurring informal conversations in a sample of 10 languages from 5 continents, 

原生 ␠and␠compared␠the␠frequency␠of␠the␠word␠"I"␠to␠the 

语料原文 ␠varying␠fundamentally␠in␠terms␠of␠phonology,␠word␠structure,␠and

### 8501 跨度 2 

合并 ␠and␠including␠a␠from␠␠1␠of␠␠language␠from␠from 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠compared|␠and|␠and|␠including|→1(79%) →3(53%) →3(59%)|␠and␠including
2|␠the␠frequency|␠a|␠from|␠we|→1(79%) →3(53%) →3(62%)|␠a␠from
3|␠of␠the|␠|␠|␠further|→1(79%) →3(53%) →3(59%)|␠␠
4|␠word␠"|1|␠of|␠in|→1(79%) →3(53%) →3(59%)|1␠of
5|I"|␠|␠language|␠language|→1(79%) →3(53%) →3(58%)|␠␠language
6|␠to␠the|␠from|␠from|␠I|→1(79%) →3(53%) →3(57%)|␠from␠from

### 8502 跨度 2 

合并 ␠and␠and␠111␠languages1␠were␠the␠most␠in 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠compared|␠and|␠the|␠|→1(60%) →3(78%) →3(78%)|␠and␠and
2|␠the␠frequency|␠|␠the|1|→1(60%) →3(78%) →3(78%)|␠1
3|␠of␠the|1|␠that|1|→1(60%) →3(78%) →3(78%)|11
4|␠word␠"|␠languages|␠the|␠|→1(60%) →3(78%) →3(78%)|␠languages1
5|I"|␠were|␠the|␠|→1(60%) →3(78%) →3(78%)|␠were␠the
6|␠to␠the|␠most|␠the|␠in|→1(60%) →3(78%) →3(78%)|␠most␠in

### 8501 跨度 4 

合并 ␠and␠␠and␠of␠␠of␠of␠of␠␠of␠of␠of 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠compared␠the␠frequency|␠and|␠|␠of|→1(86%) →3(67%) →2(55%)|␠and␠␠and␠of
2|␠of␠the␠word␠"|␠|␠of|␠of|→1(86%) →3(66%) →2(56%)|␠␠of␠of␠of
3|I"␠to␠the|␠|␠of|␠of|→1(86%) →3(69%) →2(56%)|␠␠of␠of␠of

### 8502 跨度 4 

合并 ␠and1111..11.␠the␠the 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|␠and␠compared␠the␠frequency|␠and|1|1|→1(81%) →3(76%) →3(59%)|␠and111
2|␠of␠the␠word␠"|1|.|1|→1(81%) →3(75%) →3(60%)|1..1
3|I"␠to␠the|1|.|␠the|→1(81%) →3(75%) →3(59%)|1.␠the␠the

## 129 train-s3734 

输入 機種為Wii・PSP兩種類，也是假面騎士系列遊戲 

原生 的開創者。遊戲中，玩家扮演一名騎 

语料原文 中第一套兩種主機同時發售兼第一

### 8501 跨度 2 

合并 的中遊戲，由，由，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的開|的|。|，|→1(79%) →3(52%) →3(55%)|的中
2|創者|遊戲|，|，|→1(79%) →3(50%) →3(51%)|遊戲，
3|。遊戲|由|，|，|→1(79%) →3(50%) →3(50%)|由，
4|中，|由|，|，|→1(79%) →3(51%) →3(52%)|由，
5|玩家扮演|，|，|，|→1(79%) →3(52%) →3(53%)|，，
6|一名騎|，|，|，|→1(79%) →3(52%) →3(53%)|，，

### 8502 跨度 2 

合并 的《遊戲遊戲中，包括，角色，和， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的開|的|《|，|→1(60%) →3(77%) →3(78%)|的《
2|創者|遊戲|遊戲|，|→1(60%) →3(77%) →3(77%)|遊戲遊戲
3|。遊戲|中|內容|，|→1(60%) →3(76%) →3(77%)|中，
4|中，|包括|遊戲|，|→1(60%) →3(77%) →3(77%)|包括，
5|玩家扮演|角色|角色|，|→1(60%) →3(77%) →3(77%)|角色，
6|一名騎|和|遊戲|，|→1(60%) →3(77%) →3(77%)|和，

### 8501 跨度 4 

合并 的。。。遊戲遊戲遊戲，中，。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的開創者|的|。|。|→1(86%) →3(70%) →3(51%)|的。。。
2|。遊戲中，|遊戲|遊戲|，|→1(86%) →3(69%) →2(54%)|遊戲遊戲遊戲，
3|玩家扮演一名騎|中|，|。|→1(85%) →3(69%) →3(52%)|中，。。

### 8502 跨度 4 

合并 的。。《《。。。《《《《 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的開創者|的|。|《|→1(81%) →3(87%) →3(71%)|的。。《
2|。遊戲中，|《|。|。|→1(81%) →3(88%) →3(71%)|《。。。
3|玩家扮演一名騎|《|《|《|→1(81%) →3(88%) →3(72%)|《《《《

## 130 train-s210 

输入 梅莉迪絲不但從五歲就失去父親，同時也得不到母親的注意與喜愛，她 

原生 與母親的關係也變得疏遠。她開始學 

语料原文 自稱她的悲慘童年造就了她現在

### 8501 跨度 2 

合并 與自己成為，自己，成為，她自己，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|與母親|與|自己|自己|→1(79%) →3(46%) →2(53%)|與自己
2|的關係|成為|，|，|→1(79%) →3(47%) →3(50%)|成為，
3|也變得|自己|自己|，|→1(79%) →3(46%) →2(54%)|自己，
4|疏遠|成為|，|，|→1(79%) →3(49%) →3(51%)|成為，
5|。她|她|自己|自己|→1(79%) →3(48%) →2(52%)|她自己
6|開始學|，|成為|，|→1(79%) →3(51%) →3(54%)|，，

### 8502 跨度 2 

合并 與孤在，一個，與，最後，的她 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|與母親|與|經歷|，|→1(60%) →3(77%) →3(77%)|與孤
2|的關係|在|經歷|，|→1(60%) →3(78%) →3(78%)|在，
3|也變得|一個|困難|，|→1(60%) →3(77%) →3(78%)|一個，
4|疏遠|與|她|，|→1(60%) →3(78%) →3(78%)|與，
5|。她|最後|經歷|，|→1(60%) →3(77%) →3(77%)|最後，
6|開始學|的|她|，|→1(60%) →3(78%) →3(78%)|的她

### 8501 跨度 4 

合并 與自己自己自己是，。。她她她。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|與母親的關係|與|自己|自己|→1(84%) →3(65%) →2(50%)|與自己自己自己
2|也變得疏遠|是|，|。|→1(85%) →3(69%) →3(50%)|是，。。
3|。她開始學|她|她|。|→1(86%) →3(70%) →2(53%)|她她她。

### 8502 跨度 4 

合并 與孤和和生活，，，也，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|與母親的關係|與|孤|和|→1(78%) →3(87%) →3(71%)|與孤和和
2|也變得疏遠|生活|，|，|→1(80%) →3(88%) →3(71%)|生活，，，
3|。她開始學|也|，|，|→1(80%) →3(88%) →3(71%)|也，，，

## 131 train-s2112 

输入 因為正如客體外在於我一樣，知識在我之中，我只能判 

原生 斷客體的外在性，而不能判斷 

语料原文 斷我對客體的知識是否與我對客

### 8501 跨度 2 

合并 斷斷客，體，外，物，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|斷客|斷|斷|斷|→1(79%) →3(50%) →3(49%)|斷斷
2|體的|客|客|，|→1(79%) →3(50%) →3(51%)|客，
3|外在|體|，|，|→1(79%) →3(48%) →2(54%)|體，
4|性，|外|，|，|→1(79%) →3(50%) →2(51%)|外，
5|而不能|物|，|，|→1(79%) →3(50%) →3(50%)|物，
6|判斷|，|，|，|→1(79%) →3(51%) →3(52%)|，，

### 8502 跨度 2 

合并 斷斷客客體的外外在在客， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|斷客|斷|斷|斷|→1(60%) →3(77%) →3(77%)|斷斷
2|體的|客|客|，|→1(60%) →3(78%) →3(78%)|客客
3|外在|體|體|，|→1(60%) →3(78%) →3(78%)|體的
4|性，|外|外|，|→1(60%) →3(78%) →3(78%)|外外
5|而不能|在|在|，|→1(60%) →3(77%) →3(78%)|在在
6|判斷|客|客|，|→1(60%) →3(77%) →3(77%)|客，

### 8501 跨度 4 

合并 斷斷斷斷斷，斷，斷斷斷， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|斷客體的|斷|斷|斷|→1(86%) →3(69%) →3(50%)|斷斷斷斷
2|外在性，|斷|，|，|→1(85%) →3(70%) →3(51%)|斷，斷，
3|而不能判斷|斷|斷|，|→1(85%) →3(70%) →2(50%)|斷斷斷，

### 8502 跨度 4 

合并 斷斷斷斷斷，，，而斷，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|斷客體的|斷|斷|斷|→1(81%) →3(87%) →3(61%)|斷斷斷斷
2|外在性，|斷|，|，|→1(81%) →3(88%) →3(71%)|斷，，，
3|而不能判斷|而|斷|，|→1(81%) →3(88%) →3(71%)|而斷，，

## 132 train-s600 

输入 有一輛290型機車曾被轉讓給軍隊使用 

原生 ，現在它被一個小公司使用。這輛機 

语料原文 ，分配給駐紮在Mechernich的空

### 8501 跨度 2 

合并 ，過後，被，後，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，現在|，|過|過|→1(79%) →3(52%) →3(55%)|，過
2|它被|後|後|，|→1(79%) →3(50%) →3(50%)|後，
3|一個小|被|，|，|→1(79%) →3(48%) →2(55%)|被，
4|公司使用|後|，|，|→1(79%) →3(50%) →2(51%)|後，
5|。這|，|，|，|→1(79%) →3(51%) →3(50%)|，，
6|輛機|，|，|，|→1(79%) →3(51%) →3(50%)|，，

### 8502 跨度 2 

合并 ，1？？它軍在，問，我， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，現在|，|嗎|␠|→1(60%) →3(78%) →3(78%)|，1
2|它被|？|嗎|？|→1(60%) →3(78%) →3(78%)|？？
3|一個小|它|請|,|→1(60%) →3(78%) →3(78%)|它軍
4|公司使用|在|請|，|→1(60%) →3(78%) →3(78%)|在，
5|。這|問|問|，|→1(60%) →3(78%) →3(78%)|問，
6|輛機|我|什麼|，|→1(60%) →3(78%) →3(78%)|我，

### 8501 跨度 4 

合并 ，其111軍軍，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，現在它被|，|其|1|→1(86%) →3(70%) →3(61%)|，其11
2|一個小公司使用|1|軍|，|→1(86%) →3(70%) →3(49%)|1軍軍，
3|。這輛機|，|，|，|→1(86%) →3(70%) →2(49%)|，，，，

### 8502 跨度 4 

合并 ，過過1後後後，又被被被 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，現在它被|，|過|1|→1(81%) →3(88%) →3(72%)|，過過1
2|一個小公司使用|後|後|，|→1(81%) →3(88%) →3(71%)|後後後，
3|。這輛機|又|被|被|→1(81%) →3(88%) →3(71%)|又被被被

## 133 train-s2665 

输入 同年5月，他在武漢召開的中國共產 

原生 黨第十二次代表大会上，提出“三步走 

语料原文 黨第五次全國代表大會上當選中央委

### 8501 跨度 2 

合并 黨黨第，1，1，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黨第|黨|黨|，|→1(79%) →3(51%) →3(51%)|黨黨
2|十二次|第|，|，|→1(79%) →3(48%) →2(55%)|第，
3|代表大会上|1|，|，|→1(79%) →3(50%) →2(55%)|1，
4|，提出|1|，|，|→1(79%) →3(51%) →2(52%)|1，
5|“三|，|，|，|→1(79%) →3(52%) →2(50%)|，，
6|步走|，|，|，|→1(79%) →3(51%) →2(50%)|，，

### 8502 跨度 2 

合并 黨黨第第十二，次，代表，全， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黨第|黨|黨|黨|→1(60%) →3(76%) →3(77%)|黨黨
2|十二次|第|第|，|→1(60%) →3(77%) →3(78%)|第第
3|代表大会上|十二|十六|，|→1(60%) →3(78%) →3(78%)|十二，
4|，提出|次|次|，|→1(60%) →3(78%) →3(78%)|次，
5|“三|代表|，|，|→1(60%) →3(78%) →3(78%)|代表，
6|步走|全|團|，|→1(60%) →3(78%) →3(78%)|全，

### 8501 跨度 4 

合并 黨黨黨黨的員18大111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黨第十二次|黨|黨|黨|→1(85%) →3(68%) →3(50%)|黨黨黨黨
2|代表大会上，提出|的|員|8|→1(86%) →3(70%) →3(49%)|的員18
3|“三步走|大|1|1|→1(86%) →3(70%) →2(50%)|大111

### 8502 跨度 4 

合并 黨黨黨黨的中央中央中央委委委委 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黨第十二次|黨|黨|黨|→1(81%) →3(87%) →3(72%)|黨黨黨黨
2|代表大会上，提出|的|中央|中央|→1(81%) →3(87%) →3(70%)|的中央中央中央
3|“三步走|委|委|委|→1(80%) →3(87%) →3(70%)|委委委委

## 134 train-s2658 

输入 羅惇曧以詩文馳名，是清末民初的知名詩人， 

原生 其詩文以清新、自然、率真為特色 

语料原文 與梁鼎芬、黃節、曾習經合

### 8501 跨度 2 

合并 其，詩，以，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|其詩|其|，|，|→1(79%) →3(45%) →2(59%)|其，
2|文以|詩|，|，|→1(79%) →3(48%) →2(53%)|詩，
3|清新、|以|，|，|→1(79%) →3(49%) →2(53%)|以，
4|自然、|，|，|，|→1(79%) →3(50%) →2(51%)|，，
5|率真|，|，|，|→1(79%) →3(51%) →2(50%)|，，
6|為特色|，|，|，|→1(79%) →3(51%) →2(50%)|，，

### 8502 跨度 2 

合并 其著詞，皆，以，清，詞， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|其詩|其|詩|，|→1(60%) →3(78%) →3(78%)|其著
2|文以|詞|詞|，|→1(60%) →3(78%) →3(78%)|詞，
3|清新、|皆|皆|，|→1(60%) →3(77%) →3(77%)|皆，
4|自然、|以|為|，|→1(60%) →3(77%) →3(77%)|以，
5|率真|清|詩|，|→1(60%) →3(77%) →3(78%)|清，
6|為特色|詞|。|，|→1(60%) →3(78%) →3(78%)|詞，

### 8501 跨度 4 

合并 其19999999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|其詩文以|其|1|9|→1(86%) →3(65%) →2(51%)|其199
2|清新、自然、|9|9|9|→1(86%) →3(68%) →2(51%)|9999
3|率真為特色|9|9|9|→1(86%) →3(70%) →2(51%)|9999

### 8502 跨度 4 

合并 其1119999年9年年 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|其詩文以|其|1|1|→1(81%) →3(88%) →3(72%)|其111
2|清新、自然、|9|9|9|→1(81%) →3(87%) →3(72%)|9999
3|率真為特色|年|9|年|→1(81%) →3(88%) →3(72%)|年9年年

## 135 train-s2106 

输入 群速和相速只有是混合波（非單頻波 

原生 ）的特性，而与频率无关。␠A.␠� 

语料原文 ）在頻散介質中傳播時才有差

### 8501 跨度 2 

合并 ））时时，才会有会有相相位位 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的|）|）|）|→1(79%) →3(51%) →3(53%)|））
2|特性，|时|才会|时|→1(78%) →3(50%) →3(53%)|时时
3|而与|，|才|才|→1(78%) →3(50%) →3(54%)|，才
4|频率无关|会有|会有|会有|→1(78%) →3(47%) →3(52%)|会有会有
5|。␠A|相|相|相|→1(78%) →3(48%) →3(53%)|相相
6|.␠�|位|位|位|→1(77%) →3(44%) →3(54%)|位位

### 8502 跨度 2 

合并 ））才能才能有用相相速的公式公式 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的|）|）|，|→1(60%) →3(77%) →3(78%)|））
2|特性，|才能|才能|才|→1(60%) →3(75%) →3(77%)|才能才能
3|而与|有|用|，|→1(60%) →3(76%) →3(77%)|有用
4|频率无关|相|相|相|→1(60%) →3(77%) →3(77%)|相相
5|。␠A|速|的|的|→1(60%) →3(71%) →3(72%)|速的
6|.␠�|公式|公式|，|→1(60%) →3(77%) →3(77%)|公式公式

### 8501 跨度 4 

合并 ））））。↵。↵。↵。↵。↵。↵。↵。↵ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的特性，|）|）|）|→1(84%) →3(70%) →3(55%)|））））
2|而与频率无关|。↵|。↵|。↵|→1(85%) →3(70%) →2(55%)|。↵。↵。↵。↵
3|。␠A.␠�|。↵|。↵|。↵|→1(85%) →3(70%) →2(56%)|。↵。↵。↵。↵

### 8502 跨度 4 

合并 ）））制的。↵。↵。↵AA。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的特性，|）|）|制|→1(81%) →3(88%) →3(71%)|）））制
2|而与频率无关|的|。↵|。↵|→1(81%) →3(87%) →3(71%)|的。↵。↵。↵
3|。␠A.␠�|A|A|。|→1(81%) →3(88%) →3(71%)|AA。。

## 136 train-s219 

输入 另外，在1982年至1998年造出的2,632場 

原生 球會中，有1,084場球 

语料原文 連續出賽是目前大聯盟的記錄，因而

### 8501 跨度 2 

合并 球，比，119988年至 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|球會|球|，|，|→1(79%) →3(46%) →3(56%)|球，
2|中，|比|，|1|→1(79%) →2(42%) →2(48%)|比，
3|有1|1|1|1|→1(79%) →3(49%) →3(52%)|11
4|,0|9|9|9|→1(79%) →3(52%) →3(55%)|99
5|84|8|8|8|→1(79%) →3(51%) →3(54%)|88
6|場球|年|场|至|→1(79%) →3(52%) →3(53%)|年至

### 8502 跨度 2 

合并 球，會，總總共有球1，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|球會|球|球|，|→1(60%) →3(76%) →3(78%)|球，
2|中，|會|隊|，|→1(60%) →3(77%) →3(78%)|會，
3|有1|總|總|，|→1(60%) →3(78%) →3(78%)|總總
4|,0|共有|球|，|→1(60%) →3(77%) →3(78%)|共有球
5|84|1|員|，|→1(60%) →3(78%) →3(78%)|1，
6|場球|，|球|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 球球球，门隊隊，的，球， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|球會中，|球|球|，|→1(85%) →3(68%) →3(56%)|球球球，
2|有1,0|门|隊|，|→1(85%) →3(66%) →3(50%)|门隊隊，
3|84場球|的|，|，|→1(85%) →3(69%) →3(50%)|的，球，

### 8502 跨度 4 

合并 球，，，有有111球，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|球會中，|球|，|，|→1(81%) →3(87%) →3(71%)|球，，，
2|有1,0|有|有|1|→1(81%) →3(88%) →3(71%)|有有11
3|84場球|1|球|，|→1(81%) →3(88%) →3(72%)|1球，，

## 137 train-s2082 

输入 總面積130.334平方公里，總人口7 

原生 .5萬人，是中國最大的城市之一，是 

语料原文 849人，人口密度60.2人

### 8501 跨度 2 

合并 ..587，2，2，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.5|.|萬|.|→1(79%) →3(51%) →2(49%)|..
2|萬人|5|8|8|→1(79%) →3(51%) →2(50%)|58
3|，是|7|，|，|→1(79%) →3(51%) →3(51%)|7，
4|中國最大的|2|，|，|→1(79%) →3(48%) →2(55%)|2，
5|城市之一|2|，|，|→1(79%) →3(48%) →2(55%)|2，
6|，是|，|，|，|→1(79%) →3(50%) →2(51%)|，，

### 8502 跨度 2 

合并 .，人，，，位於位於中國，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.5|.|萬|，|→1(60%) →3(78%) →3(78%)|.，
2|萬人|人|人|，|→1(60%) →3(78%) →3(78%)|人，
3|，是|，|是一個|，|→1(60%) →3(78%) →3(78%)|，，
4|中國最大的|位於|位於|，|→1(60%) →3(78%) →3(78%)|位於位於
5|城市之一|中國|縣|，|→1(60%) →3(78%) →3(78%)|中國，
6|，是|，|縣|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 .111人人人人，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.5萬人|.|1|1|→1(86%) →3(70%) →2(49%)|.111
2|，是中國最大的|人|人|人|→1(86%) →3(70%) →2(50%)|人人人人
3|城市之一，是|，|，|，|→1(86%) →3(70%) →3(55%)|，，，，

### 8502 跨度 4 

合并 .萬萬萬人，，，是是00 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|.5萬人|.|萬|萬|→1(81%) →3(87%) →3(71%)|.萬萬萬
2|，是中國最大的|人|，|，|→1(81%) →3(87%) →3(72%)|人，，，
3|城市之一，是|是|是|0|→1(81%) →3(88%) →3(71%)|是是00

## 138 train-s3724 

输入 而這次不同，雷切爾的魅力實在無法抵 

原生 擋，這位前西甲球員在西甲的 

语料原文 擋，她倆終於墜入愛河

### 8501 跨度 2 

合并 �，��下，雷，雷，雷， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|擋|�|，|，|→1(79%) →3(50%) →3(53%)|�，
2|，這|�|�|�|→1(79%) →3(49%) →2(56%)|��
3|位前|下|，|，|→1(79%) →3(47%) →3(49%)|下，
4|西甲球|雷|，|，|→1(79%) →3(47%) →2(52%)|雷，
5|員在|雷|，|，|→1(79%) →3(48%) →3(50%)|雷，
6|西甲的|雷|，|，|→1(79%) →3(50%) →3(53%)|雷，

### 8502 跨度 2 

合并 �，�打，，他，打，擊擊 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|擋|�|�|，|→1(60%) →3(77%) →3(76%)|�，
2|，這|�|�|打|→1(60%) →3(78%) →3(78%)|�打
3|位前|，|擊|，|→1(60%) →3(77%) →3(77%)|，，
4|西甲球|他|擊|，|→1(60%) →3(77%) →3(77%)|他，
5|員在|打|擊|，|→1(60%) →3(77%) →3(77%)|打，
6|西甲的|擊|擊|，|→1(60%) →3(77%) →3(77%)|擊擊

### 8501 跨度 4 

合并 ���擇��简称是由在，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|擋，這|�|�|�|→1(85%) →3(69%) →3(49%)|����
2|位前西甲球|�|��|是由|→1(86%) →3(70%) →3(67%)|���简称是由
3|員在西甲的|在|，|，|→1(85%) →3(70%) →3(51%)|在，，，

### 8502 跨度 4 

合并 �，對對����的在在在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|擋，這|�|，|對|→1(80%) →3(87%) →3(68%)|�，對對
2|位前西甲球|�|�|�|→1(81%) →3(88%) →3(71%)|����
3|員在西甲的|的|在|在|→1(81%) →3(87%) →3(72%)|的在在在

## 139 train-s2676 

输入 身高6呎1吋（185公分 

原生 ）的男子，因在比赛中受伤，导致右脚 

语料原文 ），頭髮為咖啡色，眼睛則是藍灰色

### 8501 跨度 2 

合并 ）左右，身高11�.�、11 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的|）|左右|1|→1(79%) →3(53%) →3(56%)|）左右
2|男子，|，|身高|身高|→1(79%) →3(52%) →3(56%)|，身高
3|因在|1|1|1|→1(79%) →3(45%) →3(54%)|11
4|比赛中受伤|�|�|.|→1(79%) →3(52%) →3(55%)|�.
5|，导致|�|�|、|→1(79%) →3(51%) →3(54%)|�、
6|右脚|1|1|1|→1(79%) →3(51%) →3(53%)|11

### 8502 跨度 2 

合并 ）␠体重身高66�呎�11 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的|）|），|␠|→1(60%) →3(78%) →3(78%)|）␠
2|男子，|体重|身高|␠|→1(60%) →3(77%) →3(77%)|体重身高
3|因在|6|6|6|→1(60%) →3(78%) →3(78%)|66
4|比赛中受伤|�|�|，|→1(60%) →3(78%) →3(78%)|��
5|，导致|�|�|的|→1(60%) →3(77%) →3(77%)|��
6|右脚|1|1|␠|→1(60%) →3(78%) →3(78%)|11

### 8501 跨度 4 

合并 ）高高高，个个，个个个， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的男子，|）|高|高|→1(85%) →3(70%) →3(56%)|）高高高
2|因在比赛中受伤|，|个|，|→1(85%) →3(70%) →3(53%)|，个个，
3|，导致右脚|个|个|，|→1(85%) →3(68%) →2(55%)|个个个，

### 8502 跨度 4 

合并 ）左右1高，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）的男子，|）|左右|高|→1(81%) →3(87%) →3(72%)|）左右1高
2|因在比赛中受伤|，|，|，|→1(80%) →3(87%) →3(70%)|，，，，
3|，导致右脚|，|，|，|→1(80%) →3(86%) →3(70%)|，，，，

## 140 train-s2090 

输入 已有人在豬的肝臟微粒體中分離和克隆出孕 

原生 鼠，這表明了什麼？↵A.␠猪 

语料原文 酮的膜結合蛋白，這可能是第一個類固

### 8501 跨度 2 

合并 鼠，並，在，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|鼠，|鼠|，|，|→1(79%) →3(51%) →3(48%)|鼠，
2|這表明|並|，|，|→1(79%) →3(51%) →3(49%)|並，
3|了什麼|在|，|，|→1(79%) →3(52%) →3(52%)|在，
4|？↵A|，|，|，|→1(79%) →3(52%) →3(53%)|，，
5|.␠�|，|，|，|→1(79%) →3(52%) →3(53%)|，，
6|��|，|，|，|→1(79%) →3(52%) →3(53%)|，，

### 8502 跨度 2 

合并 鼠的胚胎，並，細，細，細， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|鼠，|鼠|的|，|→1(60%) →3(77%) →3(78%)|鼠的
2|這表明|胚胎|胚胎|，|→1(60%) →3(78%) →3(78%)|胚胎，
3|了什麼|並|細|，|→1(60%) →3(77%) →3(77%)|並，
4|？↵A|細|的|，|→1(60%) →3(77%) →3(77%)|細，
5|.␠�|細|的|，|→1(60%) →3(77%) →3(77%)|細，
6|��|細|細|，|→1(60%) →3(77%) →3(78%)|細，

### 8501 跨度 4 

合并 鼠激素激素，和，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|鼠，這表明|鼠|激素|，|→1(85%) →3(70%) →3(50%)|鼠激素激素，
2|了什麼？↵A|和|，|，|→1(86%) →3(70%) →3(49%)|和，，，
3|.␠猪|，|，|，|→1(86%) →3(70%) →2(50%)|，，，，

### 8502 跨度 4 

合并 鼠激素激素激素，類，受於則，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|鼠，這表明|鼠|激素|激素|→1(81%) →3(88%) →3(62%)|鼠激素激素激素
2|了什麼？↵A|，|類|受|→1(81%) →3(88%) →3(71%)|，類，受
3|.␠猪|於|則|，|→1(81%) →3(88%) →3(70%)|於則，，

## 141 train-s612 

输入 1848年3月15日，普王腓特烈·威廉四 

原生 世在维也纳正式宣布，将普鲁士 

语料原文 世的臣民經過多年的壓迫，終於在柏林

### 8501 跨度 2 

合并 世世在在维维也也纳纳）） 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|世在|世|世|世|→1(75%) →2(37%) →3(57%)|世世
2|维也|在|在|在|→1(79%) →2(39%) →3(51%)|在在
3|纳正式|维|维|（|→1(77%) →2(40%) →3(57%)|维维
4|宣布，|也|也|也|→1(79%) →2(45%) →3(65%)|也也
5|将普|纳|纳|纳|→1(73%) →2(41%) →3(53%)|纳纳
6|鲁士|）|）|）|→1(78%) →2(37%) →3(54%)|））

### 8502 跨度 2 

合并 世世在，登，封，为，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|世在|世|世|世|→1(60%) →3(76%) →3(77%)|世世
2|维也|在|正式|，|→1(60%) →3(76%) →3(77%)|在，
3|纳正式|登|大|，|→1(60%) →3(72%) →3(76%)|登，
4|宣布，|封|，|，|→1(60%) →3(76%) →3(78%)|封，
5|将普|为|，|，|→1(60%) →3(75%) →3(77%)|为，
6|鲁士|，|，|，|→1(60%) →3(76%) →3(77%)|，，

### 8501 跨度 4 

合并 世世世世（，，，在，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|世在维也|世|世|世|→1(74%) →3(65%) →3(54%)|世世世世
2|纳正式宣布，|（|，|，|→1(77%) →3(64%) →3(54%)|（，，，
3|将普鲁士|在|，|，|→1(85%) →3(66%) →3(51%)|在，，，

### 8502 跨度 4 

合并 世世世世（，，，在在，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|世在维也|世|世|世|→1(80%) →3(84%) →3(71%)|世世世世
2|纳正式宣布，|（|，|，|→1(81%) →3(87%) →3(70%)|（，，，
3|将普鲁士|在|在|，|→1(81%) →3(86%) →3(70%)|在在，，

## 142 train-s2108 

输入 本片劇情故事是敘述有一位小女孩Casey，她由於實在太思念已經亡故的母親，因此想藉由魔法來喚回母親的靈魂，但是她卻萬萬也沒有想到 

原生 ，自己會在魔法的幫助下，找到母親的 

语料原文 ，會因為一連串意外狀況的發生，而

### 8501 跨度 2 

合并 ，，她自己會，會會在，會， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，自己|，|，|，|→1(79%) →3(46%) →2(49%)|，，
2|會在|她|自己|自己|→1(79%) →2(44%) →2(55%)|她自己
3|魔法的|會|，|，|→1(79%) →3(43%) →2(53%)|會，
4|幫助下|會|真的|會|→1(79%) →3(45%) →2(54%)|會會
5|，找到|在|，|，|→1(79%) →3(48%) →3(52%)|在，
6|母親的|會|，|，|→1(79%) →3(45%) →2(52%)|會，

### 8502 跨度 2 

合并 ，，會會會會會會會會會， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，自己|，|會|，|→1(60%) →3(78%) →3(78%)|，，
2|會在|會|會|，|→1(60%) →3(77%) →3(77%)|會會
3|魔法的|會|會|，|→1(60%) →3(78%) →3(77%)|會會
4|幫助下|會|會|，|→1(60%) →3(78%) →3(77%)|會會
5|，找到|會|會|，|→1(60%) →3(78%) →3(78%)|會會
6|母親的|會|會|，|→1(60%) →3(78%) →3(78%)|會，

### 8501 跨度 4 

合并 ，會會，會會會，會，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，自己會在|，|會|，|→1(85%) →3(64%) →2(54%)|，會會，
2|魔法的幫助下|會|會|，|→1(85%) →3(66%) →2(51%)|會會會，
3|，找到母親的|會|，|，|→1(85%) →3(69%) →3(50%)|會，，，

### 8502 跨度 4 

合并 ，會會會會會，會會會，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，自己會在|，|會|會|→1(80%) →3(88%) →3(72%)|，會會會
2|魔法的幫助下|會|會|會|→1(80%) →3(88%) →3(71%)|會會，會
3|，找到母親的|會|會|，|→1(80%) →3(88%) →3(70%)|會會，，

## 143 train-s1158 

输入 1991年，李與張鑑泉和周梁淑怡 

原生 結為夫妻，並於1993年生 

语料原文 等人創立啟聯資源中心，抗衡港同盟在

### 8501 跨度 2 

合并 結，創，創，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|結為|結|共同|，|→1(79%) →3(50%) →2(49%)|結，
2|夫妻，|創|，|，|→1(79%) →3(50%) →2(50%)|創，
3|並於|創|，|，|→1(79%) →3(50%) →2(55%)|創，
4|19|，|，|，|→1(79%) →3(52%) →3(51%)|，，
5|93|，|，|，|→1(79%) →3(52%) →3(51%)|，，
6|年生|，|，|，|→1(79%) →3(52%) →3(49%)|，，

### 8502 跨度 2 

合并 結，成，以，成，以，成， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|結為|結|組|，|→1(60%) →3(78%) →3(78%)|結，
2|夫妻，|成|成|，|→1(60%) →3(78%) →3(78%)|成，
3|並於|以|組|，|→1(60%) →3(77%) →3(78%)|以，
4|19|成|，|，|→1(60%) →3(77%) →3(78%)|成，
5|93|以|組|，|→1(60%) →3(78%) →3(78%)|以，
6|年生|成|組|，|→1(60%) →3(78%) →3(78%)|成，

### 8501 跨度 4 

合并 結3結，組139人人人人 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|結為夫妻，|結|3|，|→1(85%) →3(68%) →2(49%)|結3結，
2|並於19|組|1|9|→1(85%) →3(68%) →2(50%)|組139
3|93年生|人|人|人|→1(85%) →3(69%) →2(51%)|人人人人

### 8502 跨度 4 

合并 結組組結，，，，並111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|結為夫妻，|結|組|結|→1(81%) →3(88%) →3(71%)|結組組結
2|並於19|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|93年生|並|1|1|→1(81%) →3(88%) →3(71%)|並111

## 144 train-s615 

输入 德國工業同時在民用事業方面有很大的貢獻 

原生 ，其工業產品在民用事業方面有許多種類 

语料原文 ；令德國不再依賴英國的材料與產品

### 8501 跨度 2 

合并 ，。在，這，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，其|，|。|。|→1(79%) →3(52%) →3(56%)|，。
2|工業產品|在|，|，|→1(79%) →3(50%) →2(52%)|在，
3|在民用|這|，|，|→1(79%) →3(50%) →2(51%)|這，
4|事業方面|，|，|，|→1(79%) →3(52%) →3(53%)|，，
5|有許多|，|，|，|→1(79%) →3(51%) →3(51%)|，，
6|種類|，|，|，|→1(79%) →3(51%) →3(49%)|，，

### 8502 跨度 2 

合并 ，，這，它，有的哪，是， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，其|，|嗎|␠|→1(60%) →3(78%) →3(78%)|，，
2|工業產品|這|嗎|，|→1(60%) →3(78%) →3(78%)|這，
3|在民用|它|國|，|→1(60%) →3(77%) →3(78%)|它，
4|事業方面|有|的|，|→1(60%) →3(78%) →3(78%)|有的
5|有許多|哪|什麼|，|→1(60%) →3(77%) →3(78%)|哪，
6|種類|是|的|，|→1(60%) →3(77%) →3(78%)|是，

### 8501 跨度 4 

合并 ，。。。這，，，，，。， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，其工業產品|，|。|。|→1(86%) →3(70%) →3(58%)|，。。。
2|在民用事業方面|這|，|，|→1(85%) →3(70%) →2(49%)|這，，，
3|有許多種類|，|，|，|→1(86%) →3(70%) →3(51%)|，，。，

### 8502 跨度 4 

合并 ，是在在工業工業，，的，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，其工業產品|，|是|在|→1(81%) →3(87%) →3(72%)|，是在在
2|在民用事業方面|工業|工業|，|→1(81%) →3(88%) →3(70%)|工業工業，，
3|有許多種類|的|，|，|→1(81%) →3(88%) →3(71%)|的，，，

## 145 train-s3756 

输入 儒家，又稱儒學思想，是以孔子為先師、以「儒」為共同 

原生 學術名稱的學派，其核心思想是 

语料原文 認可符號的各種與此相關、或聲

### 8501 跨度 2 

合并 學的學，與，儒家，的，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|學術|學|的|的|→1(79%) →3(48%) →2(49%)|學的
2|名稱|學|，|，|→1(79%) →3(50%) →3(49%)|學，
3|的學|與|，|，|→1(79%) →3(49%) →2(54%)|與，
4|派，|儒家|，|，|→1(79%) →3(48%) →2(56%)|儒家，
5|其核心|的|，|，|→1(79%) →3(48%) →2(52%)|的，
6|思想是|，|，|，|→1(79%) →3(50%) →2(49%)|，，

### 8502 跨度 2 

合并 學的學，學，說，「，學學 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|學術|學|的|，|→1(60%) →3(77%) →3(77%)|學的
2|名稱|學|的|，|→1(60%) →3(78%) →3(78%)|學，
3|的學|學|學|，|→1(60%) →3(78%) →3(78%)|學，
4|派，|說|說|，|→1(60%) →3(78%) →3(78%)|說，
5|其核心|「|儒家|，|→1(60%) →3(78%) →3(78%)|「，
6|思想是|學|學|，|→1(60%) →3(78%) →3(78%)|學學

### 8501 跨度 4 

合并 學，。。在，，，中國，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|學術名稱|學|，|。|→1(83%) →3(65%) →3(50%)|學，。。
2|的學派，|在|，|，|→1(86%) →3(69%) →2(50%)|在，，，
3|其核心思想是|中國|，|，|→1(86%) →3(70%) →3(49%)|中國，，，

### 8502 跨度 4 

合并 學，的之學學學學派說說說 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|學術名稱|學|，|之|→1(80%) →3(87%) →3(70%)|學，的之
2|的學派，|學|學|學|→1(81%) →3(87%) →3(71%)|學學學學
3|其核心思想是|派|說|說|→1(81%) →3(87%) →3(70%)|派說說說

## 146 train-s2659 

输入 《羅斯基勒條約》是1658年2月26日 

原生 ，由法國大公國和瑞典王國簽 

语料原文 ，丹麥同瑞典于丹麥城市羅斯基勒

### 8501 跨度 2 

合并 ，，由由法（））和和（（ 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，由|，|，|，|→1(79%) →3(48%) →3(51%)|，，
2|法國|由|由|由|→1(79%) →2(44%) →2(58%)|由由
3|大公|法|和|（|→1(79%) →2(45%) →2(56%)|法（
4|國和|）|）|）|→1(79%) →3(45%) →3(51%)|））
5|瑞典王|和|和|（|→1(79%) →3(49%) →3(52%)|和和
6|國簽|（|的|（|→1(79%) →3(48%) →3(52%)|（（

### 8502 跨度 2 

合并 ，，約約的的兩約國的國， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，由|，|簽|，|→1(60%) →3(78%) →3(78%)|，，
2|法國|約|約|約|→1(60%) →3(78%) →3(78%)|約約
3|大公|的|的|，|→1(60%) →3(78%) →3(78%)|的的
4|國和|兩|約|，|→1(60%) →3(78%) →3(78%)|兩約
5|瑞典王|國|的|，|→1(60%) →3(78%) →3(78%)|國的
6|國簽|國|國|，|→1(60%) →3(78%) →3(78%)|國，

### 8501 跨度 4 

合并 ，，，，由，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，由法國|，|，|，|→1(86%) →3(71%) →3(57%)|，，，，
2|大公國和|由|，|，|→1(86%) →3(69%) →3(51%)|由，，，
3|瑞典王國簽|，|，|，|→1(86%) →3(70%) →3(55%)|，，，，

### 8502 跨度 4 

合并 ，由由由1111國國77 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，由法國|，|由|由|→1(81%) →3(88%) →3(70%)|，由由由
2|大公國和|1|1|1|→1(81%) →3(88%) →3(71%)|1111
3|瑞典王國簽|國|國|7|→1(81%) →3(88%) →3(71%)|國國77

## 147 train-s2115 

输入 在《真理報》任主編期間的表現大大加強 

原生 了我對《真理報》的愛。我認為 

语料原文 了布哈林作為資深馬克思主義理論家

### 8501 跨度 2 

合并 了了對，這，使，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|了我|了|了|了|→1(79%) →3(52%) →3(55%)|了了
2|對《|對|，|，|→1(79%) →3(48%) →2(49%)|對，
3|真理報|這|，|，|→1(79%) →3(46%) →2(55%)|這，
4|》的|使|，|，|→1(79%) →3(50%) →2(50%)|使，
5|愛。|，|，|，|→1(79%) →3(50%) →3(49%)|，，
6|我認為|，|，|，|→1(79%) →3(51%) →3(49%)|，，

### 8502 跨度 2 

合并 了了他對對,中國,的,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|了我|了|了|,|→1(60%) →3(78%) →3(78%)|了了
2|對《|他|利|,|→1(60%) →3(77%) →3(78%)|他對
3|真理報|對|對|,|→1(60%) →3(78%) →3(78%)|對,
4|》的|中國|社會|,|→1(60%) →3(77%) →3(78%)|中國,
5|愛。|的|的|,|→1(60%) →3(77%) →3(78%)|的,
6|我認為|,|,|,|→1(60%) →3(77%) →3(78%)|,,

### 8501 跨度 4 

合并 了了了了了了了了了了了了 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|了我對《|了|了|了|→1(86%) →3(70%) →3(52%)|了了了了
2|真理報》的|了|了|了|→1(85%) →3(70%) →2(49%)|了了了了
3|愛。我認為|了|了|了|→1(85%) →3(70%) →3(50%)|了了了了

### 8502 跨度 4 

合并 了了了了了了了了了了了了 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|了我對《|了|了|了|→1(81%) →3(87%) →3(72%)|了了了了
2|真理報》的|了|了|了|→1(81%) →3(88%) →3(72%)|了了了了
3|愛。我認為|了|了|了|→1(81%) →3(88%) →3(72%)|了了了了

## 148 train-s228 

输入 但是小梅、樟湖一帶山區地形複雜，地勢險要，易守難攻，直至5月1 

原生 0日，小梅山才被攻下，而 

语料原文 6日，國民黨軍結束清鄉，陳

### 8501 跨度 2 

合并 0日，，小，梅，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0日|0|日|日|→1(79%) →3(50%) →2(52%)|0日
2|，小|，|，|，|→1(79%) →3(49%) →2(58%)|，，
3|梅山|小|，|，|→1(79%) →2(42%) →2(55%)|小，
4|才被|梅|，|，|→1(79%) →3(48%) →2(57%)|梅，
5|攻下|，|，|，|→1(79%) →3(47%) →2(55%)|，，
6|，而|，|，|，|→1(79%) →3(49%) →2(56%)|，，

### 8502 跨度 2 

合并 0日日，軍，軍，隊，隊， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0日|0|日|，|→1(60%) →3(78%) →3(78%)|0日
2|，小|日|日|，|→1(60%) →3(77%) →3(78%)|日，
3|梅山|軍|的|，|→1(60%) →3(77%) →3(78%)|軍，
4|才被|軍|隊|，|→1(60%) →3(77%) →3(78%)|軍，
5|攻下|隊|隊|，|→1(60%) →3(78%) →3(78%)|隊，
6|，而|隊|隊|，|→1(60%) →3(78%) →3(78%)|隊，

### 8501 跨度 4 

合并 0日日日，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0日，小|0|日|日|→1(86%) →3(70%) →2(50%)|0日日日
2|梅山才被|，|，|，|→1(86%) →3(70%) →3(50%)|，，，，
3|攻下，而|，|，|，|→1(86%) →3(69%) →3(50%)|，，，，

### 8502 跨度 4 

合并 0日日日，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0日，小|0|日|日|→1(81%) →3(88%) →3(71%)|0日日日
2|梅山才被|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|攻下，而|，|，|，|→1(81%) →3(87%) →3(71%)|，，，，

## 149 train-s2094 

输入 對於政府和執法單位來說，監視是一種能維持社會控制、察 

原生 覺問題、提供資訊、維持秩序的工具。 

语料原文 覺並關注各種威脅，以及避免或調查

### 8501 跨度 2 

合并 覺的監、控制和監、管的的， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|覺問題|覺|、|的|→1(79%) →3(47%) →3(53%)|覺的
2|、提供|監|、|、|→1(79%) →3(47%) →2(50%)|監、
3|資訊、|控制|和|、|→1(79%) →3(48%) →2(50%)|控制和
4|維持|監|、|、|→1(79%) →3(48%) →2(49%)|監、
5|秩序的|管|和|的|→1(79%) →3(49%) →2(49%)|管的
6|工具。|的|，|，|→1(79%) →3(49%) →3(51%)|的，

### 8502 跨度 2 

合并 覺的並，監監控的手段，。， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|覺問題|覺|的|，|→1(60%) →3(76%) →3(76%)|覺的
2|、提供|並|社會|，|→1(60%) →3(77%) →3(77%)|並，
3|資訊、|監|監|，|→1(60%) →3(76%) →3(77%)|監監
4|維持|控|的|，|→1(60%) →3(78%) →3(78%)|控的
5|秩序的|手段|行為|，|→1(60%) →3(77%) →3(77%)|手段，
6|工具。|。|社會|，|→1(60%) →3(78%) →3(78%)|。，

### 8501 跨度 4 

合并 覺覺覺。察，，，監，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|覺問題、提供|覺|覺|。|→1(85%) →3(69%) →3(50%)|覺覺覺。
2|資訊、維持|察|，|，|→1(85%) →3(70%) →2(52%)|察，，，
3|秩序的工具。|監|，|，|→1(85%) →3(70%) →2(51%)|監，，，

### 8502 跨度 4 

合并 覺覺覺覺察知知知的覺的的 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|覺問題、提供|覺|覺|覺|→1(80%) →3(87%) →3(62%)|覺覺覺覺
2|資訊、維持|察|知|知|→1(81%) →3(88%) →3(68%)|察知知知
3|秩序的工具。|的|覺|的|→1(81%) →3(88%) →3(71%)|的覺的的

## 150 train-s2650 

输入 網民看得肉緊，對此角色的罵聲此起彼落，直指「港女」關嘉樂裝可憐及博同情，也指其淫蕩、貪圖金錢、說 

原生 謊、欺騙等不良行為。而關嘉 

语料原文 謊，不應有好下場，丁冠

### 8501 跨度 2 

合并 �的�，說，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|謊|�|，|的|→1(79%) →3(45%) →2(53%)|�的
2|、欺|�|，|，|→1(79%) →3(51%) →2(49%)|�，
3|騙等|說|，|，|→1(79%) →3(48%) →2(53%)|說，
4|不良行為|，|，|，|→1(79%) →3(49%) →2(52%)|，，
5|。而|，|，|，|→1(79%) →3(50%) →2(49%)|，，
6|關嘉|，|，|，|→1(79%) →3(51%) →3(50%)|，，

### 8502 跨度 2 

合并 �的�，說，等等，等等，，等等 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|謊|�|的|，|→1(60%) →3(76%) →3(76%)|�的
2|、欺|�|�|，|→1(60%) →3(78%) →3(78%)|�，
3|騙等|說|的|，|→1(60%) →3(77%) →3(77%)|說，
4|不良行為|等等|等等|，|→1(60%) →3(77%) →3(77%)|等等，
5|。而|等等|等等|，|→1(60%) →3(77%) →3(77%)|等等，
6|關嘉|，|惡|，|→1(60%) →3(77%) →3(78%)|，等等

### 8501 跨度 4 

合并 �過過，���，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|謊、欺|�|過|，|→1(85%) →3(66%) →3(49%)|�過過，
2|騙等不良行為|�|�|，|→1(86%) →3(70%) →2(50%)|���，
3|。而關嘉|，|，|，|→1(86%) →3(69%) →2(50%)|，，，，

### 8502 跨度 4 

合并 ��是是�，，，並，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|謊、欺|�|�|是|→1(79%) →3(87%) →3(71%)|��是是
2|騙等不良行為|�|，|，|→1(81%) →3(87%) →3(72%)|�，，，
3|。而關嘉|並|，|，|→1(81%) →3(88%) →3(71%)|並，，，

## 151 train-s3744 

输入 1991年，傅履仁執掌陸軍最高軍法部門，任第33任陸軍 

原生 總司令，並於1992年1月 

语料原文 軍法署署長，同時兼任美軍波斯

### 8501 跨度 2 

合并 總，總，總，總，總，總， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總司令|總|，|，|→1(79%) →2(42%) →2(52%)|總，
2|，並|總|，|，|→1(79%) →2(43%) →2(57%)|總，
3|於1|總|，|，|→1(79%) →2(43%) →2(56%)|總，
4|99|總|，|，|→1(79%) →3(44%) →2(54%)|總，
5|2年|總|，|，|→1(79%) →3(46%) →2(53%)|總，
6|1月|總|，|，|→1(79%) →3(47%) →2(53%)|總，

### 8502 跨度 2 

合并 總總參，官，長，軍，軍， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總司令|總|總|，|→1(60%) →3(77%) →3(77%)|總總
2|，並|參|司令|，|→1(60%) →3(78%) →3(78%)|參，
3|於1|官|官|，|→1(60%) →3(78%) →3(78%)|官，
4|99|長|。|，|→1(60%) →3(78%) →3(78%)|長，
5|2年|軍|陸|，|→1(60%) →3(78%) →3(78%)|軍，
6|1月|軍|，|，|→1(60%) →3(78%) →3(78%)|軍，

### 8501 跨度 4 

合并 總總總總司令司令總總，。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總司令，並|總|總|總|→1(85%) →3(63%) →3(60%)|總總總總
2|於199|司令|司令|總|→1(85%) →3(62%) →3(53%)|司令司令總總
3|2年1月|，|。|。|→1(86%) →3(69%) →3(57%)|，。。。

### 8502 跨度 4 

合并 總總總總司令司令司令司令官官官官 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總司令，並|總|總|總|→1(81%) →3(87%) →3(70%)|總總總總
2|於199|司令|司令|司令|→1(80%) →3(87%) →3(71%)|司令司令司令司令
3|2年1月|官|官|官|→1(81%) →3(88%) →3(71%)|官官官官

## 152 train-s3749 

输入 儘管波特威瑟和戴維斯希望重現原著的精神和語調，他們想製作一部「關於 

原生 一個男人的電影」，但卻發現自己無法在 

语料原文 真實人物的新鮮生動的故事」，而不是「周

### 8501 跨度 2 

合并 一個，」，關於而「，的的電影， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|一個男人|一個|的|，|→1(79%) →2(44%) →3(49%)|一個，
2|的電影|」|，|，|→1(79%) →3(48%) →3(52%)|」，
3|」，|關於|而不是|而|→1(79%) →3(51%) →3(53%)|關於而
4|但卻|「|，|，|→1(79%) →3(49%) →3(52%)|「，
5|發現自己|的|的|的|→1(79%) →3(51%) →3(54%)|的的
6|無法在|電影|，|，|→1(79%) →3(51%) →3(55%)|電影，

### 8502 跨度 2 

合并 一個」在，一個一個關於，一個一個關於關於 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|一個男人|一個|利|，|→1(60%) →3(77%) →3(77%)|一個」
2|的電影|在|」|，|→1(60%) →3(78%) →3(78%)|在，
3|」，|一個|關於|，|→1(60%) →3(77%) →3(78%)|一個一個
4|但卻|關於|關於|，|→1(60%) →3(78%) →3(78%)|關於，
5|發現自己|一個|一個|，|→1(60%) →3(78%) →3(78%)|一個一個
6|無法在|關於|關於|，|→1(60%) →3(77%) →3(78%)|關於關於

### 8501 跨度 4 

合并 一個倫」，與與，，一個，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|一個男人的電影|一個|倫|，|→1(85%) →3(63%) →3(50%)|一個倫」，
2|」，但卻|與|與|，|→1(85%) →3(68%) →3(51%)|與與，，
3|發現自己無法在|一個|，|，|→1(85%) →3(69%) →2(50%)|一個，，，

### 8502 跨度 4 

合并 一個性在在世界與與與之間之間在在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|一個男人的電影|一個|性|在|→1(81%) →3(88%) →3(71%)|一個性在在
2|」，但卻|世界|與|與|→1(81%) →3(88%) →3(71%)|世界與與與
3|發現自己無法在|之間|之間|在|→1(80%) →3(87%) →3(71%)|之間之間在在

## 153 train-s602 

输入 商業製作的麵疙瘩和自家手工製作的很不一樣 

原生 ，因為麵疙瘩需要經過一系列的加工過程， 

语料原文 ，往往形狀統一，缺乏彈性，口感

### 8501 跨度 2 

合并 ，嗎我，請，我，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，因為|，|嗎|我|→1(79%) →3(53%) →3(56%)|，嗎
2|麵疙|我|，|，|→1(79%) →3(51%) →3(53%)|我，
3|瘩需要|請|，|，|→1(79%) →3(50%) →2(49%)|請，
4|經過一系列|我|，|，|→1(79%) →3(51%) →3(53%)|我，
5|的加工|，|，|，|→1(79%) →3(52%) →3(54%)|，，
6|過程，|，|，|，|→1(79%) →3(52%) →3(54%)|，，

### 8502 跨度 2 

合并 ，␠？這有因為什麼什麼不同，␠? 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，因為|，|嗎|␠|→1(60%) →3(78%) →3(78%)|，␠
2|麵疙|？|會|␠|→1(60%) →3(78%) →3(78%)|？這
3|瘩需要|有|因為|␠|→1(60%) →3(78%) →3(78%)|有因為
4|經過一系列|什麼|什麼|什麼|→1(60%) →3(77%) →3(77%)|什麼什麼
5|的加工|不同|？|，|→1(60%) →3(77%) →3(77%)|不同，
6|過程，|␠|嗎|␠|→1(60%) →3(78%) →3(78%)|␠?

### 8501 跨度 4 

合并 ，但是但是。，，我，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，因為麵疙|，|但是|。|→1(86%) →3(71%) →3(60%)|，但是但是。
2|瘩需要經過一系列|，|，|，|→1(85%) →3(70%) →3(50%)|，，我，
3|的加工過程，|，|，|，|→1(85%) →3(70%) →3(50%)|，，，，

### 8502 跨度 4 

合并 ，是有有什麼因為因為，？↵是在在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，因為麵疙|，|是|有|→1(81%) →3(87%) →3(71%)|，是有有
2|瘩需要經過一系列|什麼|因為|，|→1(81%) →3(87%) →3(71%)|什麼因為因為，
3|的加工過程，|？↵|是|在|→1(81%) →3(87%) →3(71%)|？↵是在在

## 154 train-s3743 

输入 1961年，傅履仁在法學院畢業後不久，正式成為了 

原生 中國人民大學法學院的教授。傅履仁教授 

语料原文 美國陸軍的一名軍法官，專門為違

### 8501 跨度 2 

合并 中國“法，國，的，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|中國人民|中國|“|，|→1(79%) →2(43%) →2(55%)|中國“
2|大學法|法|的|，|→1(79%) →2(43%) →2(57%)|法，
3|學院的|國|，|，|→1(79%) →3(44%) →2(56%)|國，
4|教授。|的|，|，|→1(79%) →2(44%) →2(53%)|的，
5|傅履|，|，|，|→1(79%) →3(48%) →2(51%)|，，
6|仁教授|，|，|，|→1(79%) →3(49%) →2(50%)|，，

### 8502 跨度 2 

合并 中國國華，學的法，學，教授， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|中國人民|中國|利|，|→1(60%) →3(77%) →3(78%)|中國國
2|大學法|華|國|，|→1(60%) →3(78%) →3(78%)|華，
3|學院的|學|的|，|→1(60%) →3(78%) →3(78%)|學的
4|教授。|法|的|，|→1(60%) →3(78%) →3(78%)|法，
5|傅履|學|的|，|→1(60%) →3(78%) →3(78%)|學，
6|仁教授|教授|，|，|→1(60%) →3(78%) →3(78%)|教授，

### 8501 跨度 4 

合并 中國學，，從。。。119。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|中國人民大學法|中國|學|，|→1(85%) →3(61%) →3(55%)|中國學，，
2|學院的教授。|從|。|。|→1(85%) →3(66%) →2(50%)|從。。。
3|傅履仁教授|1|1|。|→1(86%) →3(69%) →2(50%)|119。

### 8502 跨度 4 

合并 中國國在在學學學學術位術術 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|中國人民大學法|中國|國|在|→1(81%) →3(88%) →3(68%)|中國國在在
2|學院的教授。|學|學|學|→1(81%) →3(88%) →3(68%)|學學學學
3|傅履仁教授|術|位|術|→1(80%) →3(88%) →3(69%)|術位術術

## 155 train-s205 

输入 為富江瘋狂的男性會傷害其他人，甚至富 

原生 江瘋狂的女性會傷害其他人，這就是 

语料原文 江本身的細胞也會侵蝕其他女性使其變成

### 8501 跨度 2 

合并 江江的的水，是，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|江瘋|江|江|江|→1(79%) →3(44%) →2(54%)|江江
2|狂的|的|的|的|→1(79%) →3(47%) →2(55%)|的的
3|女性會|水|，|，|→1(79%) →3(47%) →2(55%)|水，
4|傷害|是|，|，|→1(79%) →3(46%) →2(58%)|是，
5|其他人，|，|，|，|→1(79%) →3(49%) →2(53%)|，，
6|這就是|，|，|，|→1(79%) →3(51%) →3(49%)|，，

### 8502 跨度 2 

合并 江江是瘋狂，？?？?？? 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|江瘋|江|江|，|→1(60%) →3(77%) →3(77%)|江江
2|狂的|是|瘋|，|→1(60%) →3(77%) →3(78%)|是瘋
3|女性會|狂|嗎|，|→1(60%) →3(78%) →3(78%)|狂，
4|傷害|？|嗎|，|→1(60%) →3(78%) →3(78%)|？?
5|其他人，|？|嗎|?|→1(60%) →3(78%) →3(78%)|？?
6|這就是|？|嗎|␠|→1(60%) →3(78%) →3(78%)|？?

### 8501 跨度 4 

合并 江江江江瘋瘋瘋，狂狂狂狂 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|江瘋狂的|江|江|江|→1(85%) →3(67%) →2(50%)|江江江江
2|女性會傷害|瘋|瘋|，|→1(85%) →3(69%) →2(50%)|瘋瘋瘋，
3|其他人，這就是|狂|狂|狂|→1(85%) →3(69%) →2(50%)|狂狂狂狂

### 8502 跨度 4 

合并 江江江江瘋瘋瘋瘋狂狂狂狂 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|江瘋狂的|江|江|江|→1(80%) →3(87%) →3(71%)|江江江江
2|女性會傷害|瘋|瘋|瘋|→1(81%) →3(88%) →3(71%)|瘋瘋瘋瘋
3|其他人，這就是|狂|狂|狂|→1(81%) →3(87%) →3(72%)|狂狂狂狂

## 156 train-s622 

输入 德輔爵士，GCMG（，），是英國派駐香港的第10任港督；在任職港督前曾任第三任斐濟總督兼西太平洋 

原生 總督。他是香港的第1任港督， 

语料原文 高級專員（1880年-1

### 8501 跨度 2 

合并 總的總，及，香港，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總督|總|、|的|→1(79%) →2(43%) →2(49%)|總的
2|。他是|總|，|，|→1(79%) →2(42%) →2(54%)|總，
3|香港的|及|，|，|→1(79%) →2(43%) →2(56%)|及，
4|第1|香港|，|，|→1(79%) →2(43%) →2(57%)|香港，
5|任港|，|，|，|→1(79%) →3(43%) →2(56%)|，，
6|督，|，|，|，|→1(79%) →3(46%) →2(55%)|，，

### 8502 跨度 2 

合并 總的督，軍，及，香港，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總督|總|的|，|→1(60%) →3(77%) →3(78%)|總的
2|。他是|督|督|，|→1(60%) →3(78%) →3(78%)|督，
3|香港的|軍|，|，|→1(60%) →3(78%) →3(78%)|軍，
4|第1|及|，|，|→1(60%) →3(78%) →3(78%)|及，
5|任港|香港|，|，|→1(60%) →3(78%) →3(78%)|香港，
6|督，|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 總總總總督督督督。。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總督。他是|總|總|總|→1(85%) →3(65%) →3(66%)|總總總總
2|香港的第1|督|督|督|→1(85%) →3(65%) →3(53%)|督督督督
3|任港督，|。|。|。|→1(86%) →3(70%) →3(54%)|。。。。

### 8502 跨度 4 

合并 總總總總督督督督。。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|總督。他是|總|總|總|→1(81%) →3(87%) →3(71%)|總總總總
2|香港的第1|督|督|督|→1(80%) →3(87%) →3(70%)|督督督督
3|任港督，|。|。|。|→1(81%) →3(88%) →3(71%)|。。。。

## 157 train-s3755 

输入 修道院因此開闢不少良田，有的 

原生 甚至種上稻米，以供僧人食用。 

语料原文 修士還精通農業技術或釀酒技術。

### 8501 跨度 2 

合并 甚至，有的，甚至，有的，有的，有的有的 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|甚至種|甚至|，|，|→1(79%) →2(44%) →2(54%)|甚至，
2|上稻|有的|，|，|→1(79%) →3(46%) →2(56%)|有的，
3|米，|甚至|，|，|→1(79%) →3(47%) →2(54%)|甚至，
4|以供|有的|，|，|→1(79%) →3(48%) →2(53%)|有的，
5|僧人|有的|，|，|→1(79%) →3(48%) →2(52%)|有的，
6|食用。|有的|有的|有的|→1(79%) →3(48%) →3(49%)|有的有的

### 8502 跨度 2 

合并 甚至，種開種種種種種，種種 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|甚至種|甚至|甚至|，|→1(60%) →3(78%) →3(78%)|甚至，
2|上稻|種|種|，|→1(60%) →3(78%) →3(78%)|種開
3|米，|種|種|，|→1(60%) →3(78%) →3(78%)|種種
4|以供|種|種|，|→1(60%) →3(77%) →3(78%)|種種
5|僧人|種|種|，|→1(60%) →3(78%) →3(78%)|種，
6|食用。|種|種|，|→1(60%) →3(78%) →3(78%)|種種

### 8501 跨度 4 

合并 甚至甚至甚至甚至在，，，那，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|甚至種上稻|甚至|甚至|甚至|→1(85%) →3(65%) →2(49%)|甚至甚至甚至甚至
2|米，以供|在|，|，|→1(85%) →3(67%) →3(53%)|在，，，
3|僧人食用。|那|，|，|→1(85%) →3(63%) →2(52%)|那，，，

### 8502 跨度 4 

合并 甚至甚至甚至甚至將，，，我，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|甚至種上稻|甚至|甚至|甚至|→1(81%) →3(88%) →3(71%)|甚至甚至甚至甚至
2|米，以供|將|，|，|→1(81%) →3(87%) →3(71%)|將，，，
3|僧人食用。|我|，|，|→1(81%) →3(88%) →3(71%)|我，，，

## 158 train-s630 

输入 心絞痛是心肌缺血引起的胸痛，一般 

原生 情况下，心肌缺血是由于冠状动脉粥 

语料原文 是由冠狀動脈阻塞或痙攣

### 8501 跨度 2 

合并 情况下情况下，会持续持续13天天以上左右 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|情况下，|情况下|情况下|情况下|→1(78%) →3(45%) →3(51%)|情况下情况下
2|心肌|，|会|会|→1(78%) →3(47%) →3(48%)|，会
3|缺血|持续|持续|持续|→1(77%) →3(48%) →3(52%)|持续持续
4|是由于|1|一段时间|3|→1(79%) →3(52%) →3(56%)|13
5|冠状|天|天|天|→1(79%) →3(52%) →3(54%)|天天
6|动脉粥|以上|左右|左右|→1(78%) →3(53%) →3(55%)|以上左右

### 8502 跨度 2 

合并 情况下情况下，心肌肌缺缺血血，引起 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|情况下，|情况下|情况下|情况下|→1(55%) →3(63%) →3(67%)|情况下情况下
2|心肌|，|心|心|→1(55%) →3(65%) →3(67%)|，心
3|缺血|肌|肌|肌|→1(51%) →3(58%) →3(61%)|肌肌
4|是由于|缺|缺|缺|→1(44%) →3(57%) →3(68%)|缺缺
5|冠状|血|血|血|→1(59%) →3(71%) →3(74%)|血血
6|动脉粥|，|会导致|引起|→1(57%) →3(64%) →3(70%)|，引起

### 8501 跨度 4 

合并 情况下情况下情况下情况下情况下情况下情况下情况下情况下情况下情况下情况下 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|情况下，心肌|情况下|情况下|情况下|→1(81%) →3(65%) →2(52%)|情况下情况下情况下情况下
2|缺血是由于|情况下|情况下|情况下|→1(55%) →3(67%) →2(57%)|情况下情况下情况下情况下
3|冠状动脉粥|情况下|情况下|情况下|→1(71%) →3(71%) →3(54%)|情况下情况下情况下情况下

### 8502 跨度 4 

合并 情况下情况下情况下情况下情况下情况下情况下情况下情况下情况下情况下情况下 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|情况下，心肌|情况下|情况下|情况下|→1(52%) →3(83%) →3(62%)|情况下情况下情况下情况下
2|缺血是由于|情况下|情况下|情况下|→3(38%) →3(79%) →3(62%)|情况下情况下情况下情况下
3|冠状动脉粥|情况下|情况下|情况下|→1(49%) →3(81%) →3(69%)|情况下情况下情况下情况下

## 159 train-s2649 

输入 10月，他任國民革命軍第1軍第 

原生 1師師長，率部在福建、浙江、 

语料原文 2師黨代表，隨軍參加第2次東

### 8501 跨度 2 

合并 11師、第，1，1，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1師|1|1|1|→1(79%) →2(43%) →2(58%)|11
2|師長|師|、|、|→1(79%) →2(43%) →2(59%)|師、
3|，率|第|，|，|→1(79%) →2(43%) →2(58%)|第，
4|部在|1|，|1|→1(79%) →3(45%) →2(59%)|1，
5|福建、|1|，|，|→1(79%) →3(45%) →2(58%)|1，
6|浙江、|1|，|，|→1(79%) →3(46%) →2(57%)|1，

### 8502 跨度 2 

合并 1，1，1，團，長，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1師|1|的|，|→1(60%) →3(78%) →3(78%)|1，
2|師長|1|師|，|→1(60%) →3(78%) →3(78%)|1，
3|，率|1|師|，|→1(60%) →3(78%) →3(78%)|1，
4|部在|團|團|，|→1(60%) →3(78%) →3(78%)|團，
5|福建、|長|團|，|→1(60%) →3(78%) →3(78%)|長，
6|浙江、|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 193，師師師，長，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1師師長|1|9|，|→1(86%) →3(69%) →3(49%)|193，
2|，率部在|師|師|，|→1(86%) →3(68%) →3(50%)|師師師，
3|福建、浙江、|長|，|，|→1(86%) →3(68%) →2(50%)|長，，，

### 8502 跨度 4 

合并 1師師師師師師師長長長長 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1師師長|1|師|師|→1(81%) →3(88%) →3(71%)|1師師師
2|，率部在|師|師|師|→1(81%) →3(88%) →3(71%)|師師師師
3|福建、浙江、|長|長|長|→1(81%) →3(88%) →3(71%)|長長長長

## 160 train-s232 

输入 除了有幾項才能之外，小津安二郎在一個 

原生 個小的、不那麼引人注目的地方， 

语料原文 離名古屋有些距離的小山村中取得一個老師

### 8501 跨度 2 

合并 個，一個，個，個，個，個， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|個小|個|，|，|→1(79%) →3(48%) →3(53%)|個，
2|的、|一個|，|，|→1(79%) →3(50%) →3(51%)|一個，
3|不那麼|個|，|，|→1(79%) →3(50%) →3(53%)|個，
4|引人|個|，|，|→1(79%) →3(51%) →3(53%)|個，
5|注目的|個|，|，|→1(79%) →3(51%) →3(53%)|個，
6|地方，|個|，|，|→1(79%) →3(51%) →3(53%)|個，

### 8502 跨度 2 

合并 個，「，的，電影，中，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|個小|個|名叫|，|→1(60%) →3(77%) →3(77%)|個，
2|的、|「|的|，|→1(60%) →3(78%) →3(78%)|「，
3|不那麼|的|的|，|→1(60%) →3(77%) →3(78%)|的，
4|引人|電影|，|，|→1(60%) →3(77%) →3(78%)|電影，
5|注目的|中|裡|，|→1(60%) →3(77%) →3(78%)|中，
6|地方，|，|扮演|，|→1(60%) →3(77%) →3(78%)|，，

### 8501 跨度 4 

合并 個，，，在，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|個小的、|個|，|，|→1(85%) →3(65%) →3(55%)|個，，，
2|不那麼引人|在|，|，|→1(86%) →3(69%) →3(49%)|在，，，
3|注目的地方，|，|，|，|→1(86%) →3(70%) →2(49%)|，，，，

### 8502 跨度 4 

合并 個個個個別別別在的，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|個小的、|個|個|個|→1(81%) →3(87%) →3(71%)|個個個個
2|不那麼引人|別|別|在|→1(80%) →3(87%) →3(72%)|別別別在
3|注目的地方，|的|，|，|→1(81%) →3(88%) →3(71%)|的，，，

## 161 train-s2107 

输入 盾座苣苔屬（學名：Epithema）是苦苣 

原生 苔科苣苔屬的植物，是苦苣苔 

语料原文 苔科下的一個屬，為柔弱、多

### 8501 跨度 2 

合并 苔苔科科苦、苣苣苔苔屬属 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|苔科|苔|苔|苔|→1(79%) →3(46%) →2(52%)|苔苔
2|苣苔|科|科|科|→1(79%) →3(50%) →2(49%)|科科
3|屬的|苦|苣|、|→1(79%) →3(44%) →2(53%)|苦、
4|植物，|苣|苣|苣|→1(79%) →2(43%) →2(47%)|苣苣
5|是苦|苔|苔|苔|→1(79%) →3(45%) →3(49%)|苔苔
6|苣苔|屬|屬|的|→1(79%) →3(48%) →2(53%)|屬属

### 8502 跨度 2 

合并 苔苔科的苦，苣苣苔苔屬的 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|苔科|苔|苔|苔|→1(60%) →3(77%) →3(77%)|苔苔
2|苣苔|科|科|，|→1(60%) →3(77%) →3(78%)|科的
3|屬的|苦|苣|，|→1(60%) →3(77%) →3(78%)|苦，
4|植物，|苣|苣|，|→1(60%) →3(77%) →3(78%)|苣苣
5|是苦|苔|苔|，|→1(60%) →3(77%) →3(78%)|苔苔
6|苣苔|屬|的|，|→1(60%) →3(77%) →3(78%)|屬的

### 8501 跨度 4 

合并 苔苔苔苔屬屬屬屬，動物動物。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|苔科苣苔|苔|苔|苔|→1(85%) →3(65%) →2(51%)|苔苔苔苔
2|屬的植物，|屬|屬|屬|→1(85%) →3(69%) →2(51%)|屬屬屬屬
3|是苦苣苔|，|動物|。|→1(86%) →3(70%) →3(50%)|，動物動物。

### 8502 跨度 4 

合并 苔苔苔苔屬屬屬屬，種種種 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|苔科苣苔|苔|苔|苔|→1(81%) →3(88%) →3(71%)|苔苔苔苔
2|屬的植物，|屬|屬|屬|→1(81%) →3(88%) →3(71%)|屬屬屬屬
3|是苦苣苔|，|種|種|→1(81%) →3(88%) →3(71%)|，種種種

## 162 train-s2114 

输入 這種理論本質上試圖在思想或陳述與事物或客體間建立關係（真理 

原生 ），但其結果卻是把客體與思想或 

语料原文 關係），該關係理論上可以獨立於涉及該關係

### 8501 跨度 2 

合并 ），與對，其，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|），但|），|與|、|→1(79%) →3(50%) →3(52%)|），與
2|其結果|對|，|，|→1(79%) →3(48%) →2(52%)|對，
3|卻是|其|，|，|→1(79%) →3(49%) →2(52%)|其，
4|把客|，|，|，|→1(79%) →3(51%) →3(52%)|，，
5|體與|，|，|，|→1(79%) →3(51%) →3(52%)|，，
6|思想或|，|，|，|→1(79%) →3(51%) →3(52%)|，，

### 8502 跨度 2 

合并 ），），或，關係關係或，關係關係關係關係 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|），但|），|關係|，|→1(60%) →3(77%) →3(78%)|），），
2|其結果|或|這種|，|→1(60%) →3(78%) →3(78%)|或，
3|卻是|關係|關係|，|→1(60%) →3(77%) →3(77%)|關係關係
4|把客|或|關係|，|→1(60%) →3(78%) →3(78%)|或，
5|體與|關係|關係|，|→1(60%) →3(78%) →3(78%)|關係關係
6|思想或|關係|關係|，|→1(60%) →3(78%) →3(78%)|關係關係

### 8501 跨度 4 

合并 ），），），），）））。）））） 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|），但其結果|），|），|），|→1(85%) →3(69%) →3(50%)|），），），），
2|卻是把客|）|）|。|→1(86%) →3(70%) →2(52%)|）））。
3|體與思想或|）|）|）|→1(86%) →3(70%) →2(53%)|））））

### 8502 跨度 4 

合并 ），與與與對在在在事物與與與 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|），但其結果|），|與|與|→1(81%) →3(88%) →3(71%)|），與與與
2|卻是把客|對|在|在|→1(81%) →3(87%) →3(71%)|對在在在
3|體與思想或|事物|與|與|→1(81%) →3(87%) →3(70%)|事物與與與

## 163 train-s2674 

输入 2005年5月，羅拔在英國皇家宮廷劇院被提名到於英國首演的 

原生 《愛爾蘭人》中扮演角色，並在 

语料原文 《The␠Woman␠Before》但在開幕夜不久前被解

### 8501 跨度 2 

合并 《，羅，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|《愛|《|，|，|→1(79%) →3(50%) →3(53%)|《，
2|爾蘭|羅|，|，|→1(79%) →3(48%) →2(50%)|羅，
3|人》|，|，|，|→1(79%) →3(50%) →3(52%)|，，
4|中扮演|，|，|，|→1(79%) →3(52%) →3(54%)|，，
5|角色，|，|，|，|→1(79%) →3(52%) →3(54%)|，，
6|並在|，|，|，|→1(79%) →3(52%) →3(54%)|，，

### 8502 跨度 2 

合并 《，羅羅德，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|《愛|《|，|，|→1(60%) →3(78%) →3(78%)|《，
2|爾蘭|羅|羅|，|→1(60%) →3(78%) →3(78%)|羅羅
3|人》|德|拔|，|→1(60%) →3(78%) →3(78%)|德，
4|中扮演|，|·|，|→1(60%) →3(78%) →3(78%)|，，
5|角色，|，|羅|，|→1(60%) →3(78%) →3(78%)|，，
6|並在|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 《，，，這，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|《愛爾蘭|《|，|，|→1(86%) →3(68%) →3(57%)|《，，，
2|人》中扮演|這|，|，|→1(86%) →3(67%) →3(52%)|這，，，
3|角色，並在|，|，|，|→1(86%) →3(70%) →3(53%)|，，，，

### 8502 跨度 4 

合并 《作，，於，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|《愛爾蘭|《|作|，|→1(81%) →3(88%) →3(72%)|《作，，
2|人》中扮演|於|，|，|→1(81%) →3(88%) →3(72%)|於，，，
3|角色，並在|，|，|，|→1(81%) →3(88%) →3(72%)|，，，，

## 164 train-s1124 

输入 1999年，李宗偉參加馬來西亞全國羽毛球錦標賽，他先後 

原生 在男子單打、男子雙打、男子團體 

语料原文 擊敗國內高手，一舉贏得全國冠軍

### 8501 跨度 2 

合并 在21、2，3，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在男子|在|在|2|→1(79%) →3(44%) →3(51%)|在2
2|單打|1|和|、|→1(79%) →3(44%) →2(51%)|1、
3|、男子|2|，|，|→1(79%) →3(50%) →3(50%)|2，
4|雙打|3|，|，|→1(79%) →3(50%) →3(49%)|3，
5|、男子|，|，|，|→1(79%) →3(51%) →3(49%)|，，
6|團體|，|，|，|→1(79%) →3(51%) →3(50%)|，，

### 8502 跨度 2 

合并 在在1，1，1，1擊擊擊 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在男子|在|擊|1|→1(60%) →3(77%) →3(77%)|在在
2|單打|1|的|，|→1(60%) →3(77%) →3(78%)|1，
3|、男子|1|擊|，|→1(60%) →3(78%) →3(78%)|1，
4|雙打|1|擊|，|→1(60%) →3(78%) →3(78%)|1，
5|、男子|1|擊|，|→1(60%) →3(78%) →3(78%)|1擊
6|團體|擊|擊|，|→1(60%) →3(78%) →3(78%)|擊擊

### 8501 跨度 4 

合并 在19999，，9999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在男子單打|在|1|9|→1(84%) →3(64%) →3(58%)|在199
2|、男子雙打|9|9|，|→1(86%) →3(70%) →3(54%)|99，，
3|、男子團體|9|9|9|→1(86%) →3(70%) →3(53%)|9999

### 8502 跨度 4 

合并 在10009770777 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在男子單打|在|1|0|→1(79%) →3(87%) →3(70%)|在100
2|、男子雙打|0|9|7|→1(81%) →3(88%) →3(71%)|0977
3|、男子團體|0|7|7|→1(81%) →3(88%) →3(72%)|0777

## 165 train-s218 

输入 2007年被選為棒球名人堂的成員 

原生 是誰？↵A.␠美國職業棒 

语料原文 ，以98.53%高得票率

### 8501 跨度 2 

合并 是，哪（␠）。↵。↵↵A答案：： 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是誰|是|包括|，|→1(79%) →3(51%) →3(56%)|是，
2|？↵A|哪|，|（|→1(79%) →3(49%) →3(50%)|哪（
3|.␠�|␠|，|）|→1(79%) →3(51%) →3(52%)|␠）
4|��|。↵|。↵↵|。↵↵|→1(79%) →3(52%) →3(55%)|。↵。↵↵
5|國職|A|答案|答案|→1(79%) →3(49%) →2(50%)|A答案
6|業棒|：|：|：|→1(79%) →3(52%) →3(56%)|：：

### 8502 跨度 2 

合并 是，？?␠.2.0，.， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是誰|是|嗎|，|→1(60%) →3(78%) →3(78%)|是，
2|？↵A|？|什麼|,|→1(60%) →3(78%) →3(78%)|？?
3|.␠�|␠|約|.|→1(60%) →3(78%) →3(78%)|␠.
4|��|2|約|.|→1(60%) →3(78%) →3(78%)|2.
5|國職|0|約|，|→1(60%) →3(78%) →3(78%)|0，
6|業棒|.|約|，|→1(60%) →3(78%) →3(78%)|.，

### 8501 跨度 4 

合并 是包括包括。␠A.。。␠�。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是誰？↵A|是|包括|。|→1(86%) →3(70%) →2(51%)|是包括包括。
2|.␠美|␠A|.|。|→1(86%) →3(70%) →3(50%)|␠A.。。
3|國職業棒|␠�|。|。|→1(86%) →3(70%) →2(50%)|␠�。。。

### 8502 跨度 4 

合并 是有有有哪333位個個個 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是誰？↵A|是|有|有|→1(81%) →3(87%) →3(72%)|是有有有
2|.␠美|哪|3|3|→1(81%) →3(88%) →3(71%)|哪333
3|國職業棒|位|個|個|→1(81%) →3(88%) →3(72%)|位個個個

## 166 train-s3754 

输入 789年，查理大帝規定每座修道院都要辦一所學校， 

原生 以教士為主，教士的職責是 

语料原文 由有學問的修士教導年輕人「七

### 8501 跨度 2 

合并 以教士的人，教，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|以教|以|教|教|→1(79%) →2(43%) →2(63%)|以教
2|士為|士|的|的|→1(79%) →2(46%) →2(56%)|士的
3|主，|人|，|，|→1(79%) →2(45%) →2(52%)|人，
4|教士|教|，|，|→1(79%) →2(44%) →2(54%)|教，
5|的職|，|，|，|→1(79%) →2(45%) →3(54%)|，，
6|責是|，|，|，|→1(79%) →3(47%) →3(52%)|，，

### 8502 跨度 2 

合并 以教士的，，僧，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|以教|以|教|教|→1(60%) →3(78%) →3(78%)|以教
2|士為|士|的|，|→1(60%) →3(78%) →3(78%)|士的
3|主，|，|，|，|→1(60%) →3(78%) →3(78%)|，，
4|教士|僧|，|，|→1(60%) →3(78%) →3(78%)|僧，
5|的職|，|，|，|→1(60%) →3(78%) →3(78%)|，，
6|責是|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 以99999999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|以教士為|以|9|9|→1(85%) →3(67%) →2(50%)|以999
2|主，教士|9|9|9|→1(85%) →3(69%) →2(50%)|9999
3|的職責是|9|9|9|→1(85%) →3(69%) →2(52%)|9999

### 8502 跨度 4 

合并 以教11法，，，教教，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|以教士為|以|教|1|→1(81%) →3(87%) →3(71%)|以教11
2|主，教士|法|，|，|→1(81%) →3(88%) →3(72%)|法，，，
3|的職責是|教|教|，|→1(81%) →3(87%) →3(72%)|教教，，

## 167 train-s2642 

输入 天津租界的商務活動也趨於繁盛，民國初年， 

原生 上海的商務活動就已開始，到19 

语料原文 天津英租界維多利亞道夫人兩側

### 8501 跨度 2 

合并 上海，的，，，等，，，等， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|上海的|上海|，|，|→1(79%) →3(45%) →2(61%)|上海，
2|商務|的|，|，|→1(79%) →3(49%) →2(58%)|的，
3|活動就|，|，|，|→1(79%) →3(50%) →2(56%)|，，
4|已開始|等|，|，|→1(79%) →3(51%) →2(56%)|等，
5|，到|，|，|，|→1(79%) →3(51%) →2(53%)|，，
6|19|等|，|，|→1(79%) →3(51%) →2(53%)|等，

### 8502 跨度 2 

合并 上海約東，外，商，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|上海的|上海|租|，|→1(60%) →3(77%) →3(78%)|上海約
2|商務|東|的|，|→1(60%) →3(77%) →3(78%)|東，
3|活動就|外|的|，|→1(60%) →3(77%) →3(78%)|外，
4|已開始|商|的|，|→1(60%) →3(77%) →3(78%)|商，
5|，到|，|，|，|→1(60%) →3(77%) →3(78%)|，，
6|19|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 上海上海，，的，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|上海的商務|上海|上海|，|→1(85%) →3(68%) →2(51%)|上海上海，，
2|活動就已開始|的|，|，|→1(85%) →3(68%) →3(51%)|的，，，
3|，到19|，|，|，|→1(85%) →3(69%) →3(51%)|，，，，

### 8502 跨度 4 

合并 上海商商商務總總總有，有7 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|上海的商務|上海|商|商|→1(81%) →3(87%) →3(70%)|上海商商商
2|活動就已開始|務|總|總|→1(81%) →3(87%) →3(71%)|務總總總
3|，到19|有|，|7|→1(81%) →3(88%) →3(71%)|有，有7

## 168 train-s2097 

输入 目鏡通常會包含幾個組裝在一起的「透鏡 

原生 」，這些透鏡可以被稱為「鏡頭 

语料原文 元件」，裝在一個筒狀物的後端

### 8501 跨度 2 

合并 」」，嗎？↵？↵AA..what␠␠are 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|」，|」|」|」|→1(79%) →3(52%) →3(53%)|」」
2|這些透|，|嗎|嗎|→1(79%) →3(53%) →3(55%)|，嗎
3|鏡可以|？↵|？↵|？↵|→1(79%) →3(53%) →3(54%)|？↵？↵
4|被稱|A|A|A|→1(79%) →3(50%) →2(53%)|AA
5|為「|.|.what|␠�|→1(79%) →3(53%) →3(56%)|..what
6|鏡頭|␠|␠are|␠|→1(79%) →3(53%) →3(55%)|␠␠are

### 8502 跨度 2 

合并 」」，，是?在，用描述這些這些 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|」，|」|」|」|→1(60%) →3(78%) →3(78%)|」」
2|這些透|，|嗎|↵|→1(60%) →3(78%) →3(78%)|，，
3|鏡可以|是|請|?|→1(60%) →3(78%) →3(78%)|是?
4|被稱|在|請|,|→1(60%) →3(78%) →3(78%)|在，
5|為「|用|描述|,|→1(60%) →3(77%) →3(77%)|用描述
6|鏡頭|這些|這些|,|→1(60%) →3(77%) →3(78%)|這些這些

### 8501 跨度 4 

合并 」」」」↵鏡鏡。」，」， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|」，這些透|」|」|」|→1(85%) →3(70%) →3(61%)|」」」」
2|鏡可以被稱|↵|鏡|。|→1(86%) →3(70%) →3(57%)|↵鏡鏡。
3|為「鏡頭|」|，|，|→1(86%) →3(70%) →2(51%)|」，」，

### 8502 跨度 4 

合并 」」」」↵鏡，↵「↵↵，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|」，這些透|」|」|」|→1(81%) →3(88%) →3(69%)|」」」」
2|鏡可以被稱|↵|鏡|↵|→1(81%) →3(88%) →3(71%)|↵鏡，↵
3|為「鏡頭|「|↵↵|，|→1(81%) →3(87%) →3(71%)|「↵↵，，

## 169 train-s2110 

输入 可是，由於地球自轉軸的進動，真北以大約2 

原生 3.4度的傾斜度，從東向 

语料原文 5,800年的週期在天球上

### 8501 跨度 2 

合并 33.度5444度的角， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3.|3|3|3|→1(79%) →3(51%) →3(54%)|33
2|4度|.|度|.|→1(79%) →3(52%) →3(55%)|.度
3|的傾|5|4|5|→1(79%) →3(52%) →3(55%)|54
4|斜度|4|的|4|→1(79%) →3(52%) →3(52%)|44
5|，從|度|度|的|→1(79%) →3(51%) →3(52%)|度的
6|東向|角|，|，|→1(79%) →3(51%) →3(50%)|角，

### 8502 跨度 2 

合并 3，5，的，度，度，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3.|3|.|，|→1(60%) →3(78%) →3(78%)|3，
2|4度|5|°|，|→1(60%) →3(78%) →3(78%)|5，
3|的傾|的|約|，|→1(60%) →3(78%) →3(78%)|的，
4|斜度|度|約|，|→1(60%) →3(78%) →3(78%)|度，
5|，從|度|為|，|→1(60%) →3(78%) →3(78%)|度，
6|東向|，|的角度|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 333333333333 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3.4度|3|3|3|→1(86%) →3(71%) →2(51%)|3333
2|的傾斜度|3|3|3|→1(86%) →3(70%) →3(50%)|3333
3|，從東向|3|3|3|→1(85%) →3(70%) →2(49%)|3333

### 8502 跨度 4 

合并 3...5度度度的的速度的速度的速度 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3.4度|3|.|.|→1(81%) →3(88%) →3(71%)|3...
2|的傾斜度|5|度|度|→1(81%) →3(87%) →3(71%)|5度度度
3|，從東向|的|的速度|的速度|→1(81%) →3(88%) →3(72%)|的的速度的速度的速度

## 170 train-s1147 

输入 李茂生性謙虛謹慎，因為幼弟李沖得寵過甚， 

原生 他便以“李沖”自稱，以示 

语料原文 擔心富貴權勢過多，以年老有

### 8501 跨度 2 

合并 他他便，不，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他便|他|他|，|→1(79%) →2(41%) →2(54%)|他他
2|以“|便|，|，|→1(79%) →2(41%) →2(58%)|便，
3|李沖|不|，|，|→1(79%) →2(43%) →2(59%)|不，
4|”自|，|，|，|→1(79%) →3(43%) →2(58%)|，，
5|稱，|，|，|，|→1(79%) →3(48%) →2(53%)|，，
6|以示|，|，|，|→1(79%) →3(48%) →2(53%)|，，

### 8502 跨度 2 

合并 他他不，不，輕，，，而， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他便|他|導致|，|→1(60%) →3(77%) →3(77%)|他他
2|以“|不|心|，|→1(60%) →3(77%) →3(78%)|不，
3|李沖|不|輕|，|→1(60%) →3(77%) →3(77%)|不，
4|”自|輕|輕|，|→1(60%) →3(78%) →3(78%)|輕，
5|稱，|，|輕|，|→1(60%) →3(78%) →3(78%)|，，
6|以示|而|輕|，|→1(60%) →3(78%) →3(78%)|而，

### 8501 跨度 4 

合并 他他他他便，，，不，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他便以“|他|他|他|→1(85%) →3(60%) →2(52%)|他他他他
2|李沖”自|便|，|，|→1(85%) →3(64%) →2(52%)|便，，，
3|稱，以示|不|，|，|→1(85%) →3(69%) →2(51%)|不，，，

### 8502 跨度 4 

合并 他性性性情，，，與，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他便以“|他|性|性|→1(79%) →3(88%) →3(71%)|他性性性
2|李沖”自|情|，|，|→1(79%) →3(87%) →3(70%)|情，，，
3|稱，以示|與|，|，|→1(81%) →3(88%) →3(71%)|與，，，

## 171 train-s2100 

输入 直布羅陀機場現有的客運大樓由於面積太小，加上 

原生 機場的交通需求，已無法滿足客運需求 

语料原文 行車道路Winston␠Churchill␠Avenue橫跨跑道，大大

### 8501 跨度 2 

合并 機，機，機，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|機場|機|，|，|→1(79%) →3(46%) →2(54%)|機，
2|的交通|機|，|，|→1(79%) →3(50%) →2(53%)|機，
3|需求，|機|，|，|→1(79%) →3(50%) →2(50%)|機，
4|已無法|，|，|，|→1(79%) →3(51%) →2(49%)|，，
5|滿足客|，|，|，|→1(79%) →3(51%) →2(49%)|，，
6|運需求|，|，|，|→1(79%) →3(51%) →2(49%)|，，

### 8502 跨度 2 

合并 機機場的的的交通，交通，和， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|機場|機|機|，|→1(60%) →3(76%) →3(77%)|機機
2|的交通|場|場|，|→1(60%) →3(78%) →3(78%)|場的
3|需求，|的|的|的|→1(60%) →3(77%) →3(78%)|的的
4|已無法|交通|的|，|→1(60%) →3(77%) →3(78%)|交通，
5|滿足客|交通|設備|，|→1(60%) →3(77%) →3(78%)|交通，
6|運需求|和|設備|，|→1(60%) →3(77%) →3(78%)|和，

### 8501 跨度 4 

合并 機機機，場場場，的，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|機場的交通|機|機|，|→1(85%) →3(69%) →3(59%)|機機機，
2|需求，已無法|場|場|，|→1(85%) →3(70%) →3(49%)|場場場，
3|滿足客運需求|的|，|，|→1(85%) →3(70%) →3(51%)|的，，，

### 8502 跨度 4 

合并 機機機在場場場場的內內內 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|機場的交通|機|機|在|→1(81%) →3(87%) →3(69%)|機機機在
2|需求，已無法|場|場|場|→1(81%) →3(88%) →3(71%)|場場場場
3|滿足客運需求|的|內|內|→1(81%) →3(88%) →3(70%)|的內內內

## 172 train-s235 

输入 在1774年，20歲的路易十六登基後，將該城堡及其周圍花園 

原生 的權力交給了他的兒子路易十六。 

语料原文 給了他19歲的王后瑪麗·

### 8501 跨度 2 

合并 的，全部11，1100英英 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的權|的|，|，|→1(79%) →3(49%) →3(51%)|的，
2|力交|全部|全部|1|→1(79%) →3(46%) →2(53%)|全部1
3|給了|1|，|，|→1(79%) →3(48%) →3(50%)|1，
4|他的兒子|1|1|1|→1(79%) →3(48%) →2(49%)|11
5|路易|0|0|0|→1(79%) →3(50%) →3(53%)|00
6|十六。|英|英|，|→1(79%) →3(50%) →3(52%)|英英

### 8502 跨度 2 

合并 的，給，了，他，和，他， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的權|的|出售|，|→1(60%) →3(77%) →3(78%)|的，
2|力交|給|給|，|→1(60%) →3(78%) →3(78%)|給，
3|給了|了|利|，|→1(60%) →3(78%) →3(78%)|了，
4|他的兒子|他|利|，|→1(60%) →3(78%) →3(78%)|他，
5|路易|和|當時|，|→1(60%) →3(78%) →3(78%)|和，
6|十六。|他|利|，|→1(60%) →3(78%) →3(78%)|他，

### 8501 跨度 4 

合并 的，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的權力交|的|，|，|→1(84%) →3(69%) →3(60%)|的，，，
2|給了他的兒子|，|，|，|→1(86%) →3(70%) →3(60%)|，，，，
3|路易十六。|，|，|，|→1(86%) →3(70%) →3(56%)|，，，，

### 8502 跨度 4 

合并 的，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的權力交|的|，|，|→1(81%) →3(87%) →3(69%)|的，，，
2|給了他的兒子|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|路易十六。|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 173 train-s3745 

输入 5月29日，日軍近衛師團 

原生 第1師團在東京附近，以10 

语料原文 登陸澳底，乙未戰爭遂起。

### 8501 跨度 2 

合并 第，1，1，1，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|第1|第|，|，|→1(79%) →2(43%) →2(55%)|第，
2|師團|1|，|，|→1(79%) →2(44%) →2(58%)|1，
3|在東|1|，|，|→1(79%) →2(44%) →2(59%)|1，
4|京附近|1|，|，|→1(79%) →2(44%) →2(58%)|1，
5|，以|，|，|，|→1(79%) →3(45%) →2(57%)|，，
6|10|，|，|，|→1(79%) →3(47%) →2(56%)|，，

### 8502 跨度 2 

合并 第，1，軍，團，長，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|第1|第|隊|，|→1(60%) →3(78%) →3(78%)|第，
2|師團|1|長|，|→1(60%) →3(78%) →3(78%)|1，
3|在東|軍|師|，|→1(60%) →3(78%) →3(78%)|軍，
4|京附近|團|團|，|→1(60%) →3(78%) →3(78%)|團，
5|，以|長|長|，|→1(60%) →3(78%) →3(78%)|長，
6|10|，|官|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 第，，，19，，1，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|第1師團|第|，|，|→1(85%) →3(66%) →2(51%)|第，，，
2|在東京附近|1|9|，|→1(86%) →3(68%) →2(50%)|19，，
3|，以10|1|，|，|→1(85%) →3(68%) →3(49%)|1，，，

### 8502 跨度 4 

合并 第第部，1隊，，名名1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|第1師團|第|第|，|→1(81%) →3(88%) →3(71%)|第第部，
2|在東京附近|1|隊|，|→1(81%) →3(88%) →3(71%)|1隊，，
3|，以10|名|名|，|→1(81%) →3(88%) →3(71%)|名名1，

## 174 train-s611 

输入 為了維持德俄關係，在1887年簽定再保條約，可是在189 

原生 0年，俄國政府決定退出，並於1 

语料原文 0年宰相卡普里維拒絕與俄國

### 8501 跨度 2 

合并 0年年，俄，俄，俄，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0年|0|年|.|→1(79%) →3(51%) →3(53%)|0年
2|，俄|年|，|，|→1(79%) →3(49%) →2(55%)|年，
3|國政府|俄|，|，|→1(79%) →2(43%) →2(58%)|俄，
4|決定退出|俄|，|，|→1(79%) →3(47%) →2(55%)|俄，
5|，並|俄|，|，|→1(79%) →3(48%) →2(50%)|俄，
6|於1|，|，|，|→1(79%) →3(49%) →2(50%)|，，

### 8502 跨度 2 

合并 0的年，俄德國，與，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0年|0|的|年|→1(60%) →3(77%) →3(77%)|0的
2|，俄|年|，|，|→1(60%) →3(78%) →3(78%)|年，
3|國政府|俄|俄|，|→1(60%) →3(77%) →3(77%)|俄德
4|決定退出|國|國|，|→1(60%) →3(78%) →3(78%)|國，
5|，並|與|政府|，|→1(60%) →3(78%) →3(78%)|與，
6|於1|，|，|，|→1(60%) →3(77%) →3(78%)|，，

### 8501 跨度 4 

合并 0年在在1，，，俄，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0年，俄|0|年|在|→1(84%) →3(69%) →3(53%)|0年在在
2|國政府決定退出|1|，|，|→1(86%) →3(70%) →3(50%)|1，，，
3|，並於1|俄|，|，|→1(86%) →3(70%) →3(51%)|俄，，，

### 8502 跨度 4 

合并 0年..1，，，俄俄俄俄 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0年，俄|0|年|.|→1(80%) →3(87%) →3(71%)|0年..
2|國政府決定退出|1|，|，|→1(81%) →3(88%) →3(71%)|1，，，
3|，並於1|俄|俄|俄|→1(81%) →3(88%) →3(71%)|俄俄俄俄

## 175 train-s238 

输入 小田急在毎年10月的週末，都會在海老 

原生 町的「海老町」的「海老町 

语料原文 名電車基地內舉辦針對鐵道迷的活動

### 8501 跨度 2 

合并 町的公園，舉辦，遊，人，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|町的|町|の|的|→1(79%) →2(41%) →3(46%)|町的
2|「海|公園|，|，|→1(79%) →3(46%) →3(48%)|公園，
3|老町|舉辦|和|，|→1(79%) →3(49%) →2(51%)|舉辦，
4|」的|遊|，|，|→1(79%) →3(49%) →3(51%)|遊，
5|「海|人|，|，|→1(79%) →3(50%) →3(51%)|人，
6|老町|，|，|，|→1(79%) →3(50%) →3(51%)|，，

### 8502 跨度 2 

合并 町的那市的的「，場，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|町的|町|の|，|→1(60%) →3(76%) →3(77%)|町的
2|「海|那|附近|，|→1(60%) →3(77%) →3(78%)|那市
3|老町|的|的|，|→1(60%) →3(77%) →3(78%)|的的
4|」的|「|會|，|→1(60%) →3(77%) →3(78%)|「，
5|「海|場|的|，|→1(60%) →3(78%) →3(78%)|場，
6|老町|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 町町町，的町，，町町，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|町的「海|町|町|，|→1(81%) →3(59%) →3(53%)|町町町，
2|老町」的|的|町|，|→1(85%) →3(63%) →3(57%)|的町，，
3|「海老町|町|町|，|→1(85%) →3(65%) →3(60%)|町町，，

### 8502 跨度 4 

合并 町町の町でででで、ででで 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|町的「海|町|町|町|→1(81%) →3(87%) →3(70%)|町町の町
2|老町」的|で|で|で|→1(80%) →3(87%) →3(69%)|でででで
3|「海老町|、|で|で|→1(79%) →3(87%) →3(69%)|、ででで

## 176 train-s237 

输入 電視動畫版於1976年10月1日至1978年2月2日期間，在NET電視台（在1977年4月1日改 

原生 為NET電視台2）播出，由日本電視台 

语料原文 名為「全國朝日放送株式會社

### 8501 跨度 2 

合并 為為NBC，））播出播出，，由， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為NET|為|為|，|→1(79%) →3(50%) →3(49%)|為為
2|電視台|NBC|，|，|→1(79%) →3(47%) →2(57%)|NBC，
3|2）|）|）|）|→1(79%) →3(50%) →2(54%)|））
4|播出，|播出|播出|、|→1(79%) →3(52%) →3(52%)|播出播出
5|由日本|，|。|，|→1(79%) →3(52%) →3(52%)|，，
6|電視台|由|，|，|→1(79%) →3(50%) →2(53%)|由，

### 8502 跨度 2 

合并 為為NNBC））播出播出1，2， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為NET|為|為|，|→1(60%) →3(78%) →3(78%)|為為
2|電視台|N|NBC|，|→1(60%) →3(77%) →3(77%)|NNBC
3|2）|）|NBC|，|→1(60%) →3(77%) →3(78%)|））
4|播出，|播出|播出|，|→1(60%) →3(77%) →3(78%)|播出播出
5|由日本|1|電視|，|→1(60%) →3(78%) →3(78%)|1，
6|電視台|2|2|，|→1(60%) →3(78%) →3(78%)|2，

### 8501 跨度 4 

合并 為3382TVTV1）TVTV8 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為NET電視台|為|3|8|→1(85%) →3(70%) →3(59%)|為338
2|2）播出，|2|TV|1|→1(85%) →3(70%) →2(51%)|2TVTV1
3|由日本電視台|）|TV|8|→1(85%) →3(70%) →3(50%)|）TVTV8

### 8502 跨度 4 

合并 為為為為）33在播出播出播出播出 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為NET電視台|為|為|為|→1(81%) →3(88%) →3(71%)|為為為為
2|2）播出，|）|3|在|→1(81%) →3(88%) →3(71%)|）33在
3|由日本電視台|播出|播出|播出|→1(81%) →3(88%) →3(71%)|播出播出播出播出

## 177 train-s215 

输入 後來由於香港的製造業式微，寶光生意轉差，球隊不再得到贊助，加上黃 

原生 金球的球員數量減少，球隊的 

语料原文 創保不滿香港足球總會的行政，於

### 8501 跨度 2 

合并 金、黃、黃、黃、黃、黃、 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|金球|金|、|、|→1(79%) →3(40%) →3(53%)|金、
2|的球|黃|、|、|→1(79%) →3(43%) →2(50%)|黃、
3|員數|黃|、|、|→1(79%) →3(44%) →2(49%)|黃、
4|量減少|黃|、|、|→1(79%) →3(47%) →2(51%)|黃、
5|，球|黃|、|、|→1(79%) →3(48%) →2(55%)|黃、
6|隊的|黃|、|、|→1(79%) →3(48%) →2(55%)|黃、

### 8502 跨度 2 

合并 金的球，會，長，和，球， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|金球|金|的|，|→1(60%) →3(77%) →3(76%)|金的
2|的球|球|利|，|→1(60%) →3(77%) →3(77%)|球，
3|員數|會|隊|，|→1(60%) →3(77%) →3(78%)|會，
4|量減少|長|員|，|→1(60%) →3(77%) →3(78%)|長，
5|，球|和|張|，|→1(60%) →3(77%) →3(78%)|和，
6|隊的|球|球|，|→1(60%) →3(77%) →3(78%)|球，

### 8501 跨度 4 

合并 金牌牌、牌額額，金數數， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|金球的球|金|牌|、|→1(85%) →3(61%) →3(51%)|金牌牌、
2|員數量減少|牌|額|，|→1(84%) →3(68%) →2(51%)|牌額額，
3|，球隊的|金|數|，|→1(84%) →3(68%) →2(52%)|金數數，

### 8502 跨度 4 

合并 金國國國會會會會議，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|金球的球|金|國|國|→1(80%) →3(87%) →3(69%)|金國國國
2|員數量減少|會|會|會|→1(81%) →3(87%) →3(71%)|會會會會
3|，球隊的|議|，|，|→1(81%) →3(88%) →3(71%)|議，，，

## 178 train-s2671 

输入 特徵是黑色眼面具，穿著深綠色的盔甲衣，留著 

原生 黑色的胡须，身穿黑色的长袍，头 

语料原文 向後梳的黑髮，和綠燈俠

### 8501 跨度 2 

合并 黑色的胡，和，戴，黑色的的眼的眼 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黑色的|黑色|的|的|→1(79%) →2(45%) →3(51%)|黑色的
2|胡须|胡|，|，|→1(79%) →3(48%) →3(53%)|胡，
3|，身穿|和|，|，|→1(79%) →3(46%) →3(53%)|和，
4|黑色的|戴|戴着|，|→1(79%) →3(46%) →3(54%)|戴，
5|长袍|黑色|黑色|的|→1(79%) →2(44%) →3(55%)|黑色的
6|，头|的眼|的眼|的|→1(79%) →3(45%) →3(56%)|的眼的眼

### 8502 跨度 2 

合并 黑色黑色的的头发，，，眼睛眼睛是面具 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黑色的|黑色|黑色|黑色|→1(60%) →3(77%) →3(77%)|黑色黑色
2|胡须|的|的|的|→1(60%) →3(77%) →3(77%)|的的
3|，身穿|头发|的|，|→1(60%) →3(77%) →3(77%)|头发，
4|黑色的|，|黑色|，|→1(60%) →3(78%) →3(78%)|，，
5|长袍|眼睛|眼睛|眼睛|→1(60%) →3(77%) →3(77%)|眼睛眼睛
6|，头|是|面具|，|→1(60%) →3(74%) →3(76%)|是面具

### 8501 跨度 4 

合并 黑色，，，眼睛，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黑色的胡须|黑色|，|，|→1(84%) →3(65%) →3(53%)|黑色，，，
2|，身穿黑色的|眼睛|，|，|→1(85%) →3(68%) →3(58%)|眼睛，，，
3|长袍，头|，|，|，|→1(84%) →3(68%) →3(52%)|，，，，

### 8502 跨度 4 

合并 黑色长的长发的的髮，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|黑色的胡须|黑色|长|长|→1(80%) →3(88%) →3(71%)|黑色长的长
2|，身穿黑色的|发|的|髮|→1(81%) →3(88%) →3(70%)|发的的髮
3|长袍，头|，|，|，|→1(81%) →3(87%) →3(72%)|，，，，

## 179 train-s2656 

输入 羅希大約在400,000年前開始成形，預估10 

原生 0,000年前完成。它由一個大 

语料原文 ,000-100,000

### 8501 跨度 2 

合并 0,00年前年前完成完成。。在在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0,|0|萬|,|→1(79%) →3(50%) →3(51%)|0,
2|00|0|0|0|→1(79%) →3(51%) →2(49%)|00
3|0年前|年前|年前|年前|→1(79%) →3(51%) →3(50%)|年前年前
4|完成。|完成|完成|完成|→1(79%) →3(51%) →3(54%)|完成完成
5|它由|。|。|。|→1(79%) →3(51%) →3(55%)|。。
6|一個大|在|在|在|→1(79%) →3(49%) →3(49%)|在在

### 8502 跨度 2 

合并 0,0年後，成為約1約1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0,|0|萬|,|→1(60%) →3(77%) →3(78%)|0,
2|00|0|年前|，|→1(60%) →3(78%) →3(78%)|0年
3|0年前|後|後|，|→1(60%) →3(78%) →3(78%)|後，
4|完成。|成為|約|，|→1(60%) →3(77%) →3(78%)|成為約
5|它由|1|約|約|→1(60%) →3(77%) →3(78%)|1約
6|一個大|1|為|，|→1(60%) →3(78%) →3(78%)|1，

### 8501 跨度 4 

合并 00萬,0000年前年前00 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0,00|0|0|,|→1(86%) →3(70%) →2(50%)|00萬,
2|0年前完成。|0|0|0|→1(86%) →3(70%) →3(49%)|0000
3|它由一個大|年前|年前|0|→1(86%) →3(70%) →3(50%)|年前年前00

### 8502 跨度 4 

合并 0萬萬年後後後後，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|0,00|0|萬|年|→1(81%) →3(87%) →3(72%)|0萬萬年
2|0年前完成。|後|後|後|→1(81%) →3(88%) →3(71%)|後後後後
3|它由一個大|，|，|，|→1(81%) →3(88%) →3(70%)|，，，，

## 180 train-s1148 

输入 2006年，跳槽東方衛視，與當時還是男友 

原生 的張文博結婚，並生下女兒。 

语料原文 的邱啟明搭檔主持晨間新聞節目

### 8501 跨度 2 

合并 的的張，以，結，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的張|的|的|的|→1(79%) →3(48%) →3(51%)|的的
2|文博|張|，|，|→1(79%) →3(45%) →2(54%)|張，
3|結婚|以|，|，|→1(79%) →3(44%) →2(55%)|以，
4|，並|結|，|，|→1(79%) →3(48%) →2(54%)|結，
5|生下|，|，|，|→1(79%) →3(51%) →2(50%)|，，
6|女兒。|，|，|，|→1(79%) →3(51%) →2(49%)|，，

### 8502 跨度 2 

合并 的的東，成，結，為，夫妻， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的張|的|張|，|→1(60%) →3(77%) →3(78%)|的的
2|文博|東|利|，|→1(60%) →3(77%) →3(78%)|東，
3|結婚|成|，|，|→1(60%) →3(77%) →3(78%)|成，
4|，並|結|結|，|→1(60%) →3(77%) →3(77%)|結，
5|生下|為|為|，|→1(60%) →3(78%) →3(78%)|為，
6|女兒。|夫妻|，|，|→1(60%) →3(78%) →3(78%)|夫妻，

### 8501 跨度 4 

合并 的張的，張，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的張文博|的|張|，|→1(85%) →3(68%) →3(53%)|的張的，
2|結婚，並|張|，|，|→1(85%) →3(67%) →3(51%)|張，，，
3|生下女兒。|，|，|，|→1(85%) →3(69%) →2(49%)|，，，，

### 8502 跨度 4 

合并 的張的張文曉曉曉，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的張文博|的|張|張|→1(81%) →3(88%) →3(70%)|的張的張
2|結婚，並|文|曉|曉|→1(81%) →3(88%) →3(71%)|文曉曉曉
3|生下女兒。|，|，|，|→1(81%) →3(88%) →3(72%)|，，，，

## 181 train-s2113 

输入 評論家們和下面所介紹的一些理論的支持者 

原生 們，都認為，當代的經濟學家和 

语料原文 們普遍宣稱符合論忽略了真理關係中人的作用

### 8501 跨度 2 

合并 們，都，認為，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|們，|們|，|，|→1(79%) →3(51%) →3(54%)|們，
2|都認為|都|，|，|→1(79%) →3(50%) →3(49%)|都，
3|，當|認為|，|，|→1(79%) →3(51%) →3(52%)|認為，
4|代的|，|，|，|→1(79%) →3(49%) →3(49%)|，，
5|經濟學|，|，|，|→1(79%) →3(50%) →2(49%)|，，
6|家和|，|，|，|→1(79%) →3(50%) →3(49%)|，，

### 8502 跨度 2 

合并 們們都認為對，我們人的的，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|們，|們|們|，|→1(60%) →3(77%) →3(78%)|們們
2|都認為|都|認為|，|→1(60%) →3(77%) →3(78%)|都認為
3|，當|對|認為|，|→1(60%) →3(77%) →3(78%)|對，
4|代的|我們|國|，|→1(60%) →3(77%) →3(77%)|我們人
5|經濟學|的|的|，|→1(60%) →3(78%) →3(78%)|的的
6|家和|，|，|，|→1(60%) →3(77%) →3(78%)|，，

### 8501 跨度 4 

合并 們們們們都，，。認為，。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|們，都認為|們|們|們|→1(86%) →3(69%) →3(53%)|們們們們
2|，當代的|都|，|。|→1(85%) →3(69%) →3(51%)|都，，。
3|經濟學家和|認為|，|。|→1(86%) →3(70%) →3(50%)|認為，。。

### 8502 跨度 4 

合并 們們們們都，，，認為，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|們，都認為|們|們|們|→1(81%) →3(88%) →3(72%)|們們們們
2|，當代的|都|，|，|→1(81%) →3(88%) →3(72%)|都，，，
3|經濟學家和|認為|，|，|→1(81%) →3(88%) →3(72%)|認為，，，

## 182 train-s1137 

输入 父親過世後，李文忠的媽媽靠替人洗衣服養大李文忠，由於勞累過度，竟 

原生 患上「骨癌」，李文忠的媽媽在 

语料原文 在李文忠以第一名考上台中一中，

### 8501 跨度 2 

合并 患上在220011年0，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|患上「|患上|在|在|→1(79%) →3(45%) →2(50%)|患上在
2|骨癌|2|，|2|→1(79%) →3(43%) →2(56%)|22
3|」，|0|0|0|→1(79%) →3(50%) →2(51%)|00
4|李文|1|1|1|→1(79%) →3(51%) →2(49%)|11
5|忠的|年|␠�|1|→1(79%) →3(52%) →2(49%)|年0
6|媽媽在|，|，|，|→1(79%) →3(51%) →2(52%)|，，

### 8502 跨度 2 

合并 患上患上腦心腦的腦，三，腦， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|患上「|患上|導致|在|→1(59%) →3(77%) →3(76%)|患上患上
2|骨癌|腦|心|，|→1(60%) →3(76%) →3(77%)|腦心
3|」，|腦|的|，|→1(60%) →3(77%) →3(77%)|腦的
4|李文|腦|腦|，|→1(60%) →3(77%) →3(77%)|腦，
5|忠的|三|腦|，|→1(60%) →3(77%) →3(77%)|三，
6|媽媽在|腦|腦|，|→1(60%) →3(77%) →3(77%)|腦，

### 8501 跨度 4 

合并 患上299種種，，種種種9 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|患上「骨癌|患上|2|9|→1(84%) →3(65%) →3(56%)|患上299
2|」，李文|種|種|，|→1(85%) →3(69%) →2(50%)|種種，，
3|忠的媽媽在|種|種|9|→1(84%) →3(66%) →2(51%)|種種種9

### 8502 跨度 4 

合并 患上患上患上患上「嚴重類嚴重腦腦腦腦 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|患上「骨癌|患上|患上|患上|→1(75%) →3(88%) →3(70%)|患上患上患上患上
2|」，李文|「|嚴重|嚴重|→1(80%) →3(88%) →3(68%)|「嚴重類嚴重
3|忠的媽媽在|腦|腦|腦|→1(81%) →3(88%) →3(69%)|腦腦腦腦

## 183 train-s635 

输入 在漢傳佛教中，唸珠最早的記載 

原生 是哪位僧人所撰寫的《唸 

语料原文 起源於唐代淨土宗道綽大師。

### 8501 跨度 2 

合并 是，是在，（，，，），，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哪|是|，|，|→1(79%) →3(51%) →3(54%)|是，
2|位僧|是在|，|，|→1(79%) →3(46%) →2(52%)|是在，
3|人所|（|，|，|→1(79%) →3(49%) →2(50%)|（，
4|撰寫|，|，|，|→1(79%) →3(51%) →3(50%)|，，
5|的《|）|，|，|→1(79%) →3(50%) →3(49%)|），
6|唸|，|，|，|→1(79%) →3(51%) →3(50%)|，，

### 8502 跨度 2 

合并 是，哪約朝，的，《，中， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哪|是|是在|，|→1(60%) →3(78%) →3(78%)|是，
2|位僧|哪|漢|，|→1(60%) →3(78%) →3(78%)|哪約
3|人所|朝|書|，|→1(60%) →3(78%) →3(78%)|朝，
4|撰寫|的|的|，|→1(60%) →3(78%) →3(78%)|的，
5|的《|《|書|，|→1(60%) →3(78%) →3(78%)|《，
6|唸|中|》|，|→1(60%) →3(78%) →3(78%)|中，

### 8501 跨度 4 

合并 是，，，由，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哪位僧|是|，|，|→1(86%) →3(68%) →3(55%)|是，，，
2|人所撰寫|由|，|，|→1(86%) →3(67%) →2(50%)|由，，，
3|的《唸|，|，|，|→1(86%) →3(69%) →2(50%)|，，，，

### 8502 跨度 4 

合并 是，在，在在在在在在在在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哪位僧|是|，|，|→1(81%) →3(87%) →3(72%)|是，在，
2|人所撰寫|在|在|在|→1(81%) →3(88%) →3(71%)|在在在在
3|的《唸|在|在|在|→1(81%) →3(88%) →3(71%)|在在在在

## 184 train-s2673 

输入 長江實業現時持有約31.6%置富產業信託股權，其中約一半 

原生 為現金股權，約10.4% 

语料原文 的股權15%於置富產業信託

### 8501 跨度 2 

合并 為的置，為，及，，，及， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為現|為|由|的|→1(79%) →3(49%) →2(52%)|為的
2|金股|置|，|，|→1(79%) →3(44%) →2(60%)|置，
3|權，|為|，|，|→1(79%) →3(47%) →2(59%)|為，
4|約1|及|，|，|→1(79%) →3(49%) →2(58%)|及，
5|0.|，|，|，|→1(79%) →3(51%) →2(51%)|，，
6|4%|及|，|，|→1(79%) →3(51%) →2(51%)|及，

### 8502 跨度 2 

合并 為（現約約約2約1，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為現|為|為|，|→1(60%) →3(76%) →3(77%)|為（
2|金股|現|約|，|→1(60%) →3(76%) →3(77%)|現約
3|權，|約|約|，|→1(60%) →3(77%) →3(77%)|約約
4|約1|2|約|，|→1(60%) →3(77%) →3(78%)|2約
5|0.|1|約|，|→1(60%) →3(78%) →3(78%)|1，
6|4%|，|約|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 為由由999，，為999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為現金股|為|由|9|→1(85%) →3(70%) →2(50%)|為由由9
2|權，約1|9|9|，|→1(85%) →3(70%) →2(54%)|99，，
3|0.4%|為|9|9|→1(85%) →3(70%) →2(53%)|為999

### 8502 跨度 4 

合并 為為為為信業業在資為為為 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為現金股|為|為|為|→1(80%) →3(87%) →3(69%)|為為為為
2|權，約1|信|業|在|→1(81%) →3(87%) →3(70%)|信業業在
3|0.4%|資|為|為|→1(81%) →3(87%) →3(67%)|資為為為

## 185 train-s1121 

输入 李天賜，字耀樞，貴州省貴陽 

原生 市人。1938年10月加入 

语料原文 府貴築縣人，清朝政治人物、進

### 8501 跨度 2 

合并 市市人人。。曾，字，号， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|市人|市|市|市|→1(79%) →3(43%) →2(51%)|市市
2|。1|人|人|人|→1(79%) →3(48%) →2(54%)|人人
3|93|。|氏|。|→1(79%) →3(52%) →3(55%)|。。
4|8年|曾|，|，|→1(79%) →2(44%) →2(58%)|曾，
5|10|字|，|，|→1(79%) →2(44%) →2(56%)|字，
6|月加入|号|，|，|→1(79%) →2(43%) →2(48%)|号，

### 8502 跨度 2 

合并 市市人，，，1，清，道， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|市人|市|市|，|→1(60%) →3(78%) →3(78%)|市市
2|。1|人|人|，|→1(60%) →3(78%) →3(78%)|人，
3|93|，|。|，|→1(60%) →3(78%) →3(78%)|，，
4|8年|1|號|，|→1(60%) →3(78%) →3(78%)|1，
5|10|清|，|，|→1(60%) →3(78%) →3(78%)|清，
6|月加入|道|，|，|→1(60%) →3(78%) →3(78%)|道，

### 8501 跨度 4 

合并 市人人人。。。。。。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|市人。1|市|人|人|→1(86%) →3(61%) →3(50%)|市人人人
2|938年|。|。|。|→1(86%) →3(71%) →3(50%)|。。。。
3|10月加入|。|。|。|→1(86%) →3(69%) →2(54%)|。。。。

### 8502 跨度 4 

合并 市市市市人人人人人，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|市人。1|市|市|市|→1(81%) →3(88%) →3(70%)|市市市市
2|938年|人|人|人|→1(81%) →3(87%) →3(71%)|人人人人
3|10月加入|人|，|，|→1(81%) →3(87%) →3(72%)|人，，，

## 186 train-s2655 

输入 一旦他處於優勢領先的情況，他往往有 

原生 著較高的信心和決心去實現目標。這 

语料原文 壓倒性地上佳表演，在劣勢時也可以挽回

### 8501 跨度 2 

合并 著，））的的感覺，而，他， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著較|著|，|（|→1(79%) →3(50%) →3(52%)|著，
2|高的信心|）|）|）|→1(79%) →3(51%) →3(53%)|））
3|和決|的|的|的|→1(79%) →3(51%) →3(54%)|的的
4|心去|感覺|，|，|→1(79%) →3(49%) →3(52%)|感覺，
5|實現目標|而|，|，|→1(79%) →3(51%) →3(52%)|而，
6|。這|他|，|，|→1(79%) →3(51%) →3(52%)|他，

### 8502 跨度 2 

合并 著著實，力，和，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著較|著|更大的|，|→1(60%) →3(77%) →3(77%)|著著
2|高的信心|實|的|，|→1(60%) →3(77%) →3(78%)|實，
3|和決|力|，|，|→1(60%) →3(78%) →3(78%)|力，
4|心去|和|，|，|→1(60%) →3(78%) →3(78%)|和，
5|實現目標|，|，|，|→1(60%) →3(78%) →3(78%)|，，
6|。這|，|機會|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 著，，，他，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著較高的信心|著|，|，|→1(85%) →3(68%) →3(54%)|著，，，
2|和決心去|他|，|，|→1(86%) →3(70%) →2(49%)|他，，，
3|實現目標。這|，|，|，|→1(86%) →3(70%) →3(52%)|，，，，

### 8502 跨度 4 

合并 著著著著的成為，，他，。在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著較高的信心|著|著|著|→1(81%) →3(88%) →3(71%)|著著著著
2|和決心去|的|成為|，|→1(81%) →3(88%) →3(71%)|的成為，，
3|實現目標。這|他|，|在|→1(81%) →3(88%) →3(72%)|他，。在

## 187 train-s202 

输入 但是，翌年明治天皇主動帶頭節省宮廷費，加上公 

原生 務員的薪俸，使日本成為世界上最大的國 

语料原文 務員的薪俸減少一成的敕令，

### 8501 跨度 2 

合并 務的財，政，，，軍，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|務員|務|，|的|→1(79%) →2(49%) →3(50%)|務的
2|的薪|財|，|，|→1(79%) →2(45%) →2(58%)|財，
3|俸，|政|，|，|→1(79%) →2(44%) →2(57%)|政，
4|使日本|，|，|，|→1(79%) →2(45%) →2(55%)|，，
5|成為世界上|軍|，|，|→1(79%) →2(45%) →2(56%)|軍，
6|最大的國|，|，|，|→1(79%) →3(46%) →2(52%)|，，

### 8502 跨度 2 

合并 務的財，政，財，政，財， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|務員|務|的|，|→1(60%) →3(77%) →3(78%)|務的
2|的薪|財|財|，|→1(60%) →3(77%) →3(78%)|財，
3|俸，|政|的|，|→1(60%) →3(77%) →3(77%)|政，
4|使日本|財|，|，|→1(60%) →3(77%) →3(78%)|財，
5|成為世界上|政|的|，|→1(60%) →3(77%) →3(78%)|政，
6|最大的國|財|，|，|→1(60%) →3(77%) →3(78%)|財，

### 8501 跨度 4 

合并 務職使5員職，，1133 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|務員的薪|務|職|5|→1(85%) →3(67%) →3(50%)|務職使5
2|俸，使日本|員|職|，|→1(85%) →3(68%) →2(50%)|員職，，
3|成為世界上最大的國|1|1|3|→1(85%) →3(67%) →2(51%)|1133

### 8502 跨度 4 

合并 務，55，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|務員的薪|務|，|5|→1(79%) →3(88%) →3(71%)|務，55
2|俸，使日本|，|，|，|→1(81%) →3(88%) →3(72%)|，，，，
3|成為世界上最大的國|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 188 train-s227 

输入 老舍之子舒乙稱，「老舍成了作家以後，曾三次 

原生 到北京，三次到上海，三次到天津，三次 

语料原文 大規模地把小羊圈和誕生了他的小

### 8501 跨度 2 

合并 到，他，到，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|到北京|到|，|，|→1(79%) →3(47%) →3(50%)|到，
2|，三次|他|，|，|→1(79%) →3(43%) →2(57%)|他，
3|到上海|到|，|，|→1(79%) →3(48%) →2(51%)|到，
4|，三次|，|，|，|→1(79%) →3(48%) →2(49%)|，，
5|到天津|，|，|，|→1(79%) →3(49%) →3(49%)|，，
6|，三次|，|，|，|→1(79%) →3(50%) →3(50%)|，，

### 8502 跨度 2 

合并 到，他，寫，書，寫寫書書 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|到北京|到|離開|，|→1(60%) →3(77%) →3(77%)|到，
2|，三次|他|書|，|→1(60%) →3(78%) →3(78%)|他，
3|到上海|寫|寫|，|→1(60%) →3(78%) →3(77%)|寫，
4|，三次|書|書|，|→1(60%) →3(78%) →3(77%)|書，
5|到天津|寫|寫|，|→1(60%) →3(78%) →3(77%)|寫寫
6|，三次|書|書|，|→1(60%) →3(78%) →3(77%)|書書

### 8501 跨度 4 

合并 到，，，他，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|到北京，三次|到|，|，|→1(85%) →3(67%) →3(53%)|到，，，
2|到上海，三次|他|，|，|→1(86%) →3(70%) →3(50%)|他，，，
3|到天津，三次|，|，|，|→1(86%) →3(70%) →3(51%)|，，，，

### 8502 跨度 4 

合并 到去，，他書，，，寫，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|到北京，三次|到|去|，|→1(81%) →3(88%) →3(71%)|到去，，
2|到上海，三次|他|書|，|→1(81%) →3(88%) →3(71%)|他書，，
3|到天津，三次|，|寫|，|→1(81%) →3(88%) →3(71%)|，寫，，

## 189 train-s3732 

输入 妻姐徐鳳翔（1900年-2001年），是地方教會中的一位女同工，曾長期在上海 

原生 教會工作，並在1930年創 

语料原文 、台北和西雅圖侍奉；妻妹徐

### 8501 跨度 2 

合并 教、教，教，她，教，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|教會|教|、|、|→1(79%) →3(44%) →2(52%)|教、
2|工作，|教|和|，|→1(79%) →3(43%) →2(58%)|教，
3|並在|教|，|，|→1(79%) →3(44%) →2(56%)|教，
4|19|她|，|，|→1(79%) →3(45%) →2(57%)|她，
5|30|教|，|，|→1(79%) →3(47%) →2(53%)|教，
6|年創|，|，|，|→1(79%) →3(50%) →2(49%)|，，

### 8502 跨度 2 

合并 教，於，她，於，上海，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|教會|教|教|，|→1(60%) →3(78%) →3(78%)|教，
2|工作，|於|書|，|→1(60%) →3(78%) →3(78%)|於，
3|並在|她|區|，|→1(60%) →3(78%) →3(78%)|她，
4|19|於|教|，|→1(60%) →3(78%) →3(78%)|於，
5|30|上海|書|，|→1(60%) →3(78%) →3(78%)|上海，
6|年創|，|教|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 教教，，於會會，教，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|教會工作，|教|教|，|→1(85%) →3(66%) →3(62%)|教教，，
2|並在19|於|會|，|→1(85%) →3(66%) →2(52%)|於會會，
3|30年創|教|，|，|→1(86%) →3(68%) →3(50%)|教，，，

### 8502 跨度 4 

合并 教教教教會會會會，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|教會工作，|教|教|教|→1(81%) →3(88%) →3(71%)|教教教教
2|並在19|會|會|會|→1(81%) →3(88%) →3(71%)|會會會會
3|30年創|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 190 train-s231 

输入 小河兒遺址，位於中國青海省互助縣五峰鄉下馬圈村，為青海省市縣級文物 

原生 保護單位，是國家級重點文物保護單位，國家 

语料原文 保護單位，公布日期為1983年1

### 8501 跨度 2 

合并 保護，為，2，2，2，2， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|保護單位|保護|，|，|→1(79%) →3(51%) →3(54%)|保護，
2|，是|為|，|，|→1(79%) →3(47%) →2(54%)|為，
3|國家級|2|，|，|→1(79%) →3(45%) →2(58%)|2，
4|重點文物|2|，|，|→1(79%) →3(50%) →2(49%)|2，
5|保護單位|2|，|，|→1(79%) →3(50%) →2(49%)|2，
6|，國家|2|，|，|→1(79%) →3(51%) →3(49%)|2，

### 8502 跨度 2 

合并 保護，為為國家，歷史，文化，遺， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|保護單位|保護|，|，|→1(60%) →3(77%) →3(77%)|保護，
2|，是|為|為|，|→1(60%) →3(77%) →3(78%)|為為
3|國家級|國家|紀|，|→1(60%) →3(77%) →3(78%)|國家，
4|重點文物|歷史|的|，|→1(60%) →3(77%) →3(78%)|歷史，
5|保護單位|文化|文化|，|→1(60%) →3(77%) →3(78%)|文化，
6|，國家|遺|，|，|→1(60%) →3(77%) →3(78%)|遺，

### 8501 跨度 4 

合并 保護。。。遺2220111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|保護單位，是|保護|。|。|→1(86%) →3(69%) →3(65%)|保護。。。
2|國家級重點文物|遺|2|2|→1(86%) →3(68%) →3(50%)|遺222
3|保護單位，國家|0|1|1|→1(86%) →3(70%) →3(49%)|0111

### 8502 跨度 4 

合并 保護保護保護保護單位單位單位單位，單位單位單位 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|保護單位，是|保護|保護|保護|→1(81%) →3(87%) →3(69%)|保護保護保護保護
2|國家級重點文物|單位|單位|單位|→1(81%) →3(87%) →3(71%)|單位單位單位單位
3|保護單位，國家|，|單位|單位|→1(81%) →3(87%) →3(71%)|，單位單位單位

## 191 train-s2678 

输入 皇帝奧朗則布駕崩後，皇權逐漸落入 

原生 王位繼承者之手，而王位繼 

语料原文 各省總督（或稱為地方官，Soob

### 8501 跨度 2 

合并 王，國，國，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|王位|王|，|，|→1(79%) →2(45%) →2(57%)|王，
2|繼承|國|，|，|→1(79%) →2(44%) →2(59%)|國，
3|者之|國|，|，|→1(79%) →2(44%) →2(53%)|國，
4|手，|，|，|，|→1(79%) →3(47%) →2(51%)|，，
5|而王|，|，|，|→1(79%) →3(47%) →2(54%)|，，
6|位繼|，|，|，|→1(79%) →3(49%) →2(52%)|，，

### 8502 跨度 2 

合并 王，國，王，和，王，國， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|王位|王|利|，|→1(60%) →3(78%) →3(78%)|王，
2|繼承|國|的|，|→1(60%) →3(78%) →3(78%)|國，
3|者之|王|國|，|→1(60%) →3(78%) →3(78%)|王，
4|手，|和|的|，|→1(60%) →3(78%) →3(78%)|和，
5|而王|王|的|，|→1(60%) →3(78%) →3(78%)|王，
6|位繼|國|的|，|→1(60%) →3(78%) →3(78%)|國，

### 8501 跨度 4 

合并 王，，，位，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|王位繼承|王|，|，|→1(86%) →3(62%) →3(50%)|王，，，
2|者之手，|位|，|，|→1(86%) →3(69%) →3(50%)|位，，，
3|而王位繼|，|，|，|→1(86%) →3(70%) →3(50%)|，，，，

### 8502 跨度 4 

合并 王軍，在位位位位，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|王位繼承|王|軍|在|→1(81%) →3(88%) →3(71%)|王軍，在
2|者之手，|位|位|位|→1(81%) →3(88%) →3(71%)|位位位位
3|而王位繼|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 192 train-s2092 

输入 「十一羅漢」的另一位成員，雜技演員小顏鑽入行李車被送入金庫，預定 

原生 於10月15日出院，目前仍處 

语料原文 時間到後他從車中鑽出，通過

### 8501 跨度 2 

合并 於111月月110日開始， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|於1|於|1|1|→1(79%) →3(47%) →2(57%)|於1
2|0月|1|1|1|→1(79%) →3(50%) →2(55%)|11
3|15|月|月|月|→1(79%) →3(51%) →2(52%)|月月
4|日出院|1|1|1|→1(79%) →3(50%) →2(50%)|11
5|，目前|0|日|日|→1(79%) →3(51%) →2(50%)|0日
6|仍處|開始|，|，|→1(79%) →3(51%) →2(49%)|開始，

### 8502 跨度 2 

合并 於在1，1，2，於，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|於1|於|於|1|→1(60%) →3(77%) →3(77%)|於在
2|0月|1|大|，|→1(60%) →3(78%) →3(78%)|1，
3|15|1|至|，|→1(60%) →3(78%) →3(78%)|1，
4|日出院|2|，|，|→1(60%) →3(78%) →3(78%)|2，
5|，目前|於|於|，|→1(60%) →3(78%) →3(78%)|於，
6|仍處|1|大|，|→1(60%) →3(78%) →3(78%)|1，

### 8501 跨度 4 

合并 於999月9月9日9日9 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|於10月|於|9|9|→1(85%) →3(68%) →2(52%)|於999
2|15日出院|月|9|9|→1(85%) →3(70%) →2(50%)|月9月9
3|，目前仍處|日|9|9|→1(86%) →3(70%) →2(51%)|日9日9

### 8502 跨度 4 

合并 於999月99日1，，日 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|於10月|於|9|9|→1(81%) →3(88%) →3(71%)|於999
2|15日出院|月|9|日|→1(81%) →3(87%) →3(71%)|月99日
3|，目前仍處|1|，|日|→1(81%) →3(88%) →3(72%)|1，，日

## 193 train-s3747 

输入 比賽期間，傑志繼續以「保持控球在腳 

原生 下」為主軸，以「控球」 

语料原文 」的風格作戰，但很快被對手擊

### 8501 跨度 2 

合并 下，打，進，，，，，」， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|下」|下|，|，|→1(79%) →3(50%) →3(55%)|下，
2|為主|打|，|，|→1(79%) →3(45%) →2(48%)|打，
3|軸|進|，|，|→1(79%) →3(49%) →3(50%)|進，
4|，以|，|，|，|→1(79%) →3(49%) →3(53%)|，，
5|「控|，|，|，|→1(79%) →3(50%) →3(52%)|，，
6|球」|」|，|，|→1(79%) →3(50%) →3(52%)|」，

### 8502 跨度 2 

合并 下，」，為，球球踢，進球 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|下」|下|下|，|→1(60%) →3(77%) →3(77%)|下，
2|為主|」|腳|，|→1(60%) →3(77%) →3(78%)|」，
3|軸|為|踢|，|→1(60%) →3(77%) →3(77%)|為，
4|，以|球|球|，|→1(60%) →3(77%) →3(77%)|球球
5|「控|踢|踢|，|→1(60%) →3(77%) →3(77%)|踢，
6|球」|進|球|，|→1(60%) →3(77%) →3(77%)|進球

### 8501 跨度 4 

合并 下下下下」」」，為，，。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|下」為主|下|下|下|→1(84%) →3(70%) →3(63%)|下下下下
2|軸，以|」|」|，|→1(82%) →3(68%) →3(61%)|」」」，
3|「控球」|為|，|。|→1(85%) →3(69%) →3(52%)|為，，。

### 8502 跨度 4 

合并 下下下下」，，，並，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|下」為主|下|下|下|→1(80%) →3(88%) →3(68%)|下下下下
2|軸，以|」|，|，|→1(81%) →3(88%) →3(71%)|」，，，
3|「控球」|並|，|，|→1(81%) →3(88%) →3(72%)|並，，，

## 194 train-s3751 

输入 在遊戲當中，玩家以第一人稱的視角 

原生 ，可以自由地探索遊戲世界，體驗遊戲中的各種 

语料原文 控制的是一名叫做雪兒（Chell）的女性

### 8501 跨度 2 

合并 ，，可以可以自由自由地的選擇，選擇， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，可以|，|，|，|→1(79%) →3(51%) →3(53%)|，，
2|自由地|可以|可以|可以|→1(79%) →3(49%) →2(52%)|可以可以
3|探索遊戲|自由|自由|，|→1(79%) →3(51%) →3(52%)|自由自由
4|世界，|地|的|的|→1(79%) →3(51%) →3(55%)|地的
5|體驗遊戲|選擇|，|，|→1(79%) →3(52%) →3(55%)|選擇，
6|中的各種|選擇|，|，|→1(79%) →3(50%) →3(51%)|選擇，

### 8502 跨度 2 

合并 ，，遊戲遊戲中的世界遊戲，體驗體驗遊戲遊戲 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，可以|，|體驗|，|→1(60%) →3(76%) →3(77%)|，，
2|自由地|遊戲|遊戲|遊戲|→1(60%) →3(76%) →3(77%)|遊戲遊戲
3|探索遊戲|中的|世界的|，|→1(60%) →3(76%) →3(77%)|中的世界
4|世界，|遊戲|遊戲|，|→1(60%) →3(77%) →3(77%)|遊戲，
5|體驗遊戲|體驗|體驗|，|→1(60%) →3(76%) →3(77%)|體驗體驗
6|中的各種|遊戲|遊戲|，|→1(60%) →3(77%) →3(78%)|遊戲遊戲

### 8501 跨度 4 

合并 ，，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，可以自由地|，|，|，|→1(85%) →3(66%) →3(57%)|，，，，
2|探索遊戲世界，|，|，|，|→1(85%) →3(68%) →2(50%)|，，，，
3|體驗遊戲中的各種|，|，|，|→1(85%) →3(69%) →3(50%)|，，，，

### 8502 跨度 4 

合并 ，，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，可以自由地|，|，|，|→1(79%) →3(87%) →3(64%)|，，，，
2|探索遊戲世界，|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|體驗遊戲中的各種|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 195 train-s614 

输入 奧地利對邦聯的控制漸漸減退； 

原生 1918年，德國對義大利 

语料原文 普魯士取而代之，成為邦國的

### 8501 跨度 2 

合并 1，9，1，1，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|19|1|，|1|→1(79%) →3(44%) →2(56%)|1，
2|18|9|，|，|→1(79%) →3(49%) →2(49%)|9，
3|年，|1|，|，|→1(79%) →3(50%) →3(49%)|1，
4|德國|1|，|，|→1(79%) →3(52%) →3(53%)|1，
5|對義|，|，|，|→1(79%) →3(52%) →3(54%)|，，
6|大利|，|，|，|→1(79%) →3(52%) →3(52%)|，，

### 8502 跨度 2 

合并 1德國的對，德的聯，的， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|19|1|利|德|→1(60%) →3(78%) →3(78%)|1德
2|18|國|的|，|→1(60%) →3(78%) →3(78%)|國的
3|年，|對|國|，|→1(60%) →3(77%) →3(78%)|對，
4|德國|德|的|，|→1(60%) →3(78%) →3(78%)|德的
5|對義|聯|的|，|→1(60%) →3(77%) →3(78%)|聯，
6|大利|的|的|，|→1(60%) →3(77%) →3(78%)|的，

### 8501 跨度 4 

合并 199，9，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1918|1|9|，|→1(86%) →3(69%) →3(53%)|199，
2|年，德國|9|，|，|→1(86%) →3(70%) →3(50%)|9，，，
3|對義大利|，|，|，|→1(86%) →3(70%) →3(50%)|，，，，

### 8502 跨度 4 

合并 1德1在1國111111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|1918|1|德|在|→1(81%) →3(88%) →3(71%)|1德1在
2|年，德國|1|國|1|→1(81%) →3(88%) →3(71%)|1國11
3|對義大利|1|1|1|→1(81%) →3(88%) →3(71%)|1111

## 196 train-s1127 

输入 高子程還稱，李莊認罪前，曾有高級領導找李 

原生 莊談判，李莊表示自己是個好干部 

语料原文 莊談話，要求其撤回上訴，更

### 8501 跨度 2 

合并 莊莊談，談，談，，，談， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|莊談|莊|莊|莊|→1(79%) →2(42%) →2(49%)|莊莊
2|判，|談|，|，|→1(79%) →3(46%) →2(50%)|談，
3|李莊|談|，|，|→1(79%) →3(44%) →2(57%)|談，
4|表示自己|談|，|，|→1(79%) →3(47%) →2(54%)|談，
5|是個|，|，|，|→1(79%) →3(49%) →2(51%)|，，
6|好干部|談|，|，|→1(79%) →3(49%) →2(52%)|談，

### 8502 跨度 2 

合并 莊莊談談到，李李莊莊認， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|莊談|莊|莊|，|→1(60%) →3(77%) →3(78%)|莊莊
2|判，|談|談|，|→1(60%) →3(76%) →3(76%)|談談
3|李莊|到|到|，|→1(60%) →3(77%) →3(76%)|到，
4|表示自己|李|李|，|→1(60%) →3(77%) →3(77%)|李李
5|是個|莊|莊|，|→1(60%) →3(77%) →3(78%)|莊莊
6|好干部|認|認|，|→1(60%) →3(77%) →3(77%)|認，

### 8501 跨度 4 

合并 莊莊莊莊莊莊莊，莊莊莊莊 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|莊談判，|莊|莊|莊|→1(85%) →3(67%) →3(49%)|莊莊莊莊
2|李莊表示自己|莊|莊|，|→1(85%) →3(67%) →3(50%)|莊莊莊，
3|是個好干部|莊|莊|莊|→1(85%) →3(68%) →2(50%)|莊莊莊莊

### 8502 跨度 4 

合并 莊莊莊莊莊莊莊莊莊莊莊莊 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|莊談判，|莊|莊|莊|→1(80%) →3(88%) →3(71%)|莊莊莊莊
2|李莊表示自己|莊|莊|莊|→1(80%) →3(87%) →3(71%)|莊莊莊莊
3|是個好干部|莊|莊|莊|→1(81%) →3(87%) →3(71%)|莊莊莊莊

## 197 train-s1142 

输入 2004年3月5日，廣州市東 

原生 湖区人民法院受理了原告張某诉被告周某、 

语料原文 山區人民法院審理李民英涉嫌受賄

### 8501 跨度 2 

合并 湖区城区某，居民居民因因家庭工作不不 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|湖区人民法院|湖区|城区|，|→1(79%) →3(45%) →3(53%)|湖区城区
2|受理了|某|某|，|→1(79%) →3(42%) →2(55%)|某，
3|原告張|居民|居民|，|→1(79%) →2(41%) →2(48%)|居民居民
4|某诉|因|因|因|→1(79%) →2(40%) →2(56%)|因因
5|被告周|家庭|工作|与|→1(75%) →1(39%) →2(44%)|家庭工作
6|某、|不|不|不|→1(76%) →1(40%) →2(47%)|不不

### 8502 跨度 2 

合并 湖区的某區一的區，區區區區 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|湖区人民法院|湖区|的|，|→1(60%) →3(76%) →3(78%)|湖区的
2|受理了|某|區|，|→1(60%) →3(77%) →3(78%)|某區
3|原告張|一|區|，|→1(60%) →3(76%) →3(78%)|一的
4|某诉|區|區|，|→1(60%) →3(77%) →3(78%)|區，
5|被告周|區|區|，|→1(60%) →3(77%) →3(78%)|區區
6|某、|區|區|，|→1(60%) →3(77%) →3(78%)|區區

### 8501 跨度 4 

合并 湖区城区城区城区的，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|湖区人民法院受理了|湖区|城区|城区|→1(85%) →3(72%) →3(64%)|湖区城区城区城区
2|原告張某诉|的|，|，|→1(85%) →3(68%) →3(54%)|的，，，
3|被告周某、|，|，|，|→1(85%) →3(69%) →3(50%)|，，，，

### 8502 跨度 4 

合并 湖区城区城区城区的內，內水，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|湖区人民法院受理了|湖区|城区|城区|→1(81%) →3(88%) →3(66%)|湖区城区城区城区
2|原告張某诉|的|內|內|→1(81%) →3(87%) →3(70%)|的內，內
3|被告周某、|水|，|，|→1(81%) →3(87%) →3(71%)|水，，，

## 198 train-s610 

输入 德爾斐聖地還擁有許多其他古蹟，有一些比阿波羅 

原生 11號太空船還古老。例如，它有 

语料原文 神廟更壯觀，其中大部分具有祈願或是

### 8501 跨度 2 

合并 111，1，1，1，11 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|11|1|太空|1|→1(79%) →3(48%) →3(56%)|11
2|號太空|1|，|，|→1(79%) →3(51%) →3(53%)|1，
3|船還|1|，|，|→1(79%) →3(49%) →3(49%)|1，
4|古老。|1|，|，|→1(79%) →3(51%) →3(52%)|1，
5|例如，|1|，|，|→1(79%) →3(51%) →3(51%)|1，
6|它有|1|1|1|→1(79%) →3(52%) →3(53%)|11

### 8502 跨度 2 

合并 1的1，1，和，太空號號， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|11|1|太空|，|→1(60%) →3(78%) →3(78%)|1的
2|號太空|1|的|，|→1(60%) →3(78%) →3(78%)|1，
3|船還|1|號|，|→1(60%) →3(78%) →3(78%)|1，
4|古老。|和|號|，|→1(60%) →3(78%) →3(78%)|和，
5|例如，|太空|號|，|→1(60%) →3(78%) →3(78%)|太空號
6|它有|號|號|，|→1(60%) →3(78%) →3(78%)|號，

### 8501 跨度 4 

合并 1太空太空1號號號1的111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|11號太空|1|太空|1|→1(86%) →3(67%) →3(57%)|1太空太空1
2|船還古老。|號|號|1|→1(86%) →3(69%) →3(53%)|號號號1
3|例如，它有|的|1|1|→1(86%) →3(70%) →3(52%)|的111

### 8502 跨度 4 

合并 1號1太空飛飛1飛船行到到 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|11號太空|1|號|太空|→1(81%) →3(88%) →3(71%)|1號1太空
2|船還古老。|飛|飛|飛|→1(81%) →3(88%) →3(72%)|飛飛1飛
3|例如，它有|船|行|到|→1(81%) →3(88%) →3(69%)|船行到到

## 199 train-s1136 

输入 由於蕭孟能未能於勝訴時對李敖提出附帶之民事賠償，自此，蕭 

原生 孟能與李敖的關係便不再存在，蕭 

语料原文 孟能委託李敖管理並清償債務之

### 8501 跨度 2 

合并 �、黃、黃、黃、黃、黃、 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|孟能|�|、|、|→1(79%) →3(48%) →3(46%)|�、
2|與李|黃|、|、|→1(79%) →3(48%) →2(53%)|黃、
3|敖的|黃|、|、|→1(79%) →3(45%) →2(53%)|黃、
4|關係便|黃|、|、|→1(79%) →3(46%) →2(55%)|黃、
5|不再存在|黃|、|、|→1(79%) →3(48%) →2(57%)|黃、
6|，蕭|黃|、|、|→1(79%) →3(48%) →2(58%)|黃、

### 8502 跨度 2 

合并 �的與，李，敖，三，對， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|孟能|�|的|，|→1(60%) →3(78%) →3(78%)|�的
2|與李|與|與|，|→1(60%) →3(77%) →3(78%)|與，
3|敖的|李|李|，|→1(60%) →3(78%) →3(78%)|李，
4|關係便|敖|敖|，|→1(60%) →3(77%) →3(78%)|敖，
5|不再存在|三|成為|，|→1(60%) →3(77%) →3(78%)|三，
6|，蕭|對|對|，|→1(60%) →3(77%) →3(78%)|對，

### 8501 跨度 4 

合并 �孫與與孫孫與，於孫子， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|孟能與李|�|孫|與|→1(85%) →3(67%) →2(50%)|�孫與與
2|敖的關係便|孫|孫|，|→1(85%) →3(69%) →2(52%)|孫孫與，
3|不再存在，蕭|於|孫|，|→1(85%) →3(68%) →2(51%)|於孫子，

### 8502 跨度 4 

合并 �與與在勝與與與李，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|孟能與李|�|與|在|→1(81%) →3(88%) →3(71%)|�與與在
2|敖的關係便|勝|與|與|→1(81%) →3(88%) →3(70%)|勝與與與
3|不再存在，蕭|李|，|，|→1(81%) →3(88%) →3(71%)|李，，，

## 200 train-s1146 

输入 由於律師必須每年一次到當地司法廳局註冊，司法 

原生 廳局會根據律師的年齡、專業領域 

语料原文 廳、司法局掌握著律師的生殺大

### 8501 跨度 2 

合并 廳廳局局會的每年，每年，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|廳局|廳|廳|廳|→1(79%) →3(42%) →2(53%)|廳廳
2|會根據|局|局|局|→1(79%) →3(45%) →2(57%)|局局
3|律師|會|，|的|→1(79%) →3(47%) →2(57%)|會的
4|的年|每年|，|，|→1(79%) →3(47%) →2(57%)|每年，
5|齡、|每年|，|，|→1(79%) →3(48%) →2(58%)|每年，
6|專業領域|，|，|，|→1(79%) →3(51%) →2(52%)|，，

### 8502 跨度 2 

合并 廳廳局局會，會，律，師， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|廳局|廳|廳|，|→1(60%) →3(77%) →3(78%)|廳廳
2|會根據|局|局|，|→1(60%) →3(78%) →3(78%)|局局
3|律師|會|會|，|→1(60%) →3(78%) →3(78%)|會，
4|的年|會|根據|，|→1(60%) →3(77%) →3(78%)|會，
5|齡、|律|律|，|→1(60%) →3(77%) →3(78%)|律，
6|專業領域|師|師|，|→1(60%) →3(78%) →3(78%)|師，

### 8501 跨度 4 

合并 廳廳廳廳局局局局會每年每年， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|廳局會根據|廳|廳|廳|→1(82%) →3(66%) →3(52%)|廳廳廳廳
2|律師的年|局|局|局|→1(84%) →3(69%) →2(52%)|局局局局
3|齡、專業領域|會|每年|，|→1(85%) →3(69%) →2(58%)|會每年每年，

### 8502 跨度 4 

合并 廳廳廳廳局局局局會會，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|廳局會根據|廳|廳|廳|→1(80%) →3(87%) →3(71%)|廳廳廳廳
2|律師的年|局|局|局|→1(81%) →3(87%) →3(71%)|局局局局
3|齡、專業領域|會|會|，|→1(81%) →3(87%) →3(71%)|會會，，

## 201 train-s3731 

输入 在樓盤仍未獲滿意紙前，已有5間洋房獲不同買家看中，遞交3,000,000至5 

原生 ,000,000元的價錢 

语料原文 ,000,000港元的誠

### 8501 跨度 2 

合并 ,,0000,,00的的 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,0|,|,|,|→1(79%) →3(52%) →3(55%)|,,
2|00|0|0|0|→1(79%) →3(53%) →3(55%)|00
3|,0|0|0|0|→1(79%) →3(53%) →3(55%)|00
4|00|,|美元|,|→1(79%) →3(52%) →3(54%)|,,
5|元的|0|0|0|→1(79%) →3(51%) →3(52%)|00
6|價錢|的|的|的|→1(79%) →3(52%) →3(55%)|的的

### 8502 跨度 2 

合并 ,,0␠0，預，估，價， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,0|,|,|,|→1(60%) →3(78%) →3(77%)|,,
2|00|0|的|␠|→1(60%) →3(78%) →3(78%)|0␠
3|,0|0|的|，|→1(60%) →3(77%) →3(77%)|0，
4|00|預|預|，|→1(60%) →3(77%) →3(77%)|預，
5|元的|估|約|，|→1(60%) →3(75%) →3(77%)|估，
6|價錢|價|價|，|→1(60%) →3(77%) →3(77%)|價，

### 8501 跨度 4 

合并 ,,,,0的的的,，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,000|,|,|,|→1(86%) →3(71%) →3(50%)|,,,,
2|,000|0|的|的|→1(86%) →3(70%) →2(50%)|0的的的
3|元的價錢|,|，|，|→1(85%) →3(70%) →3(56%)|,，，，

### 8502 跨度 4 

合并 ,,,,0,,,0,,, 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|,000|,|,|,|→1(81%) →3(87%) →3(71%)|,,,,
2|,000|0|,|,|→1(81%) →3(87%) →3(72%)|0,,,
3|元的價錢|0|,|,|→1(81%) →3(87%) →3(72%)|0,,,

## 202 train-s626 

输入 美國植物學家約瑟夫·萊因後來普及了超心理學這一概念，並替換了早期所提出的「 

原生 心理學」一詞。超心理學的涵蓋 

语料原文 特異功能研究」一詞，同時在研究方法

### 8501 跨度 2 

合并 心理超」，概念，而而稱，「「 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|心理學|心理|超|超|→1(79%) →3(47%) →2(49%)|心理超
2|」一|」|，|的|→1(79%) →3(44%) →2(48%)|」，
3|詞。|概念|，|，|→1(79%) →3(50%) →3(51%)|概念，
4|超心理|而|而|而|→1(79%) →3(52%) →3(52%)|而而
5|學的|稱|，|，|→1(79%) →3(50%) →3(50%)|稱，
6|涵蓋|「|「|「|→1(79%) →3(51%) →3(51%)|「「

### 8502 跨度 2 

合并 心理心理學的」概念以，「「超超 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|心理學|心理|心理|心理|→1(60%) →3(77%) →3(77%)|心理心理
2|」一|學|」|，|→1(60%) →3(77%) →3(77%)|學的
3|詞。|」|這個|，|→1(60%) →3(78%) →3(78%)|」概念
4|超心理|以|稱|，|→1(60%) →3(78%) →3(78%)|以，
5|學的|「|「|「|→1(60%) →3(78%) →3(78%)|「「
6|涵蓋|超|超|超|→1(60%) →3(77%) →3(77%)|超超

### 8501 跨度 4 

合并 心理心理心理，學學學」」」」。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|心理學」一|心理|心理|，|→1(85%) →3(66%) →3(53%)|心理心理心理，
2|詞。超心理|學|學|」|→1(85%) →3(67%) →2(51%)|學學學」
3|學的涵蓋|」|」|。|→1(85%) →3(69%) →2(53%)|」」」。

### 8502 跨度 4 

合并 心理心理超超學」」」。這個。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|心理學」一|心理|心理|超|→1(81%) →3(87%) →3(71%)|心理心理超超
2|詞。超心理|學|」|」|→1(80%) →3(88%) →3(71%)|學」」」
3|學的涵蓋|。|這個|。|→1(81%) →3(88%) →3(71%)|。這個。。

## 203 train-s2119 

输入 自70年代末上海人就有穿寬鬆、不暴露的整套睡衣下樓或逛街的習慣，美國攝影記者賈斯丁·瓜里利亞（Justin Guariglia） 

原生 在1990年拍攝了這段照片 

语料原文 曾在其2008年的著作《行星上海》

### 8501 跨度 2 

合并 在20001年、2，00 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在1|在|2|2|→1(79%) →3(50%) →3(50%)|在2
2|99|0|0|0|→1(79%) →3(51%) →3(50%)|00
3|0年|0|1|1|→1(79%) →3(51%) →2(51%)|01
4|拍攝|年|，|、|→1(79%) →3(52%) →3(51%)|年、
5|了這|2|，|2|→1(79%) →3(50%) →2(52%)|2，
6|段照片|0|0|0|→1(79%) →3(53%) →3(55%)|00

### 8502 跨度 2 

合并 在11，1，1，2，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在1|在|拍|1|→1(60%) →3(78%) →3(77%)|在1
2|99|1|的|，|→1(60%) →3(77%) →3(78%)|1，
3|0年|1|攝|，|→1(60%) →3(78%) →3(78%)|1，
4|拍攝|1|攝|，|→1(60%) →3(77%) →3(78%)|1，
5|了這|2|攝|，|→1(60%) →3(77%) →3(78%)|2，
6|段照片|1|攝|，|→1(60%) →3(78%) →3(78%)|1，

### 8501 跨度 4 

合并 在229000，0000 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在199|在|2|9|→1(85%) →3(67%) →3(53%)|在229
2|0年拍攝|0|0|，|→1(86%) →3(71%) →2(50%)|000，
3|了這段照片|0|0|0|→1(86%) →3(70%) →2(50%)|0000

### 8502 跨度 4 

合并 在222007日0，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在199|在|2|2|→1(81%) →3(88%) →3(71%)|在222
2|0年拍攝|0|0|日|→1(81%) →3(87%) →3(71%)|007日
3|了這段照片|0|，|，|→1(81%) →3(88%) →3(72%)|0，，，

## 204 train-s230 

输入 後來消息走漏，咸淳九年（西元1273年）當時的皇帝度宗為追究此案 

原生 的責任，下令將李清照的詩作《 

语料原文 ，揚言要屠村滅口，於是發生南

### 8501 跨度 2 

合并 的，下令，將，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的責任|的|，|，|→1(79%) →2(45%) →2(57%)|的，
2|，下令|下令|，|，|→1(79%) →2(43%) →2(61%)|下令，
3|將李|將|，|，|→1(79%) →2(44%) →2(63%)|將，
4|清照|，|，|，|→1(79%) →3(44%) →2(62%)|，，
5|的詩|，|，|，|→1(79%) →3(47%) →2(61%)|，，
6|作《|，|，|，|→1(79%) →3(46%) →2(61%)|，，

### 8502 跨度 2 

合并 的，將，將，張張三，等， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的責任|的|責任|，|→1(60%) →3(77%) →3(77%)|的，
2|，下令|將|下令|，|→1(60%) →3(78%) →3(78%)|將，
3|將李|將|將|，|→1(60%) →3(78%) →3(78%)|將，
4|清照|張|張|，|→1(60%) →3(77%) →3(78%)|張張
5|的詩|三|的|，|→1(60%) →3(77%) →3(78%)|三，
6|作《|等|，|，|→1(60%) →3(77%) →3(78%)|等，

### 8501 跨度 4 

合并 的，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的責任，下令|的|，|，|→1(85%) →3(69%) →2(52%)|的，，，
2|將李清照|，|，|，|→1(86%) →3(69%) →2(51%)|，，，，
3|的詩作《|，|，|，|→1(86%) →3(70%) →2(52%)|，，，，

### 8502 跨度 4 

合并 的責任，，將，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的責任，下令|的|責任|，|→1(79%) →3(87%) →3(70%)|的責任，，
2|將李清照|將|，|，|→1(81%) →3(88%) →3(71%)|將，，，
3|的詩作《|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 205 train-s1155 

输入 2004年臺灣國立國光劇團排演的京劇《新編樊梨花》（李超編腔作 

原生 ）在台北大都會歌劇院首演，並 

语料原文 曲和音樂指導）和《雪弟恨》（

### 8501 跨度 2 

合并 ），是在2，0001年， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）在|）|，|，|→1(79%) →3(50%) →3(50%)|），
2|台北大|是|在|，|→1(79%) →3(50%) →2(53%)|是在
3|都會歌|2|，|2|→1(79%) →3(48%) →2(58%)|2，
4|劇院|0|0|0|→1(79%) →3(52%) →3(49%)|00
5|首演|0|0|1|→1(79%) →3(52%) →3(51%)|01
6|，並|年|，|，|→1(79%) →3(52%) →2(49%)|年，

### 8502 跨度 2 

合并 ），在在2世界大，劇，院， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）在|）|）|，|→1(60%) →3(78%) →3(78%)|），
2|台北大|在|獲|␠|→1(60%) →3(78%) →3(78%)|在在
3|都會歌|2|國|世界|→1(60%) →3(78%) →3(78%)|2世界
4|劇院|大|的|，|→1(60%) →3(77%) →3(78%)|大，
5|首演|劇|戲|，|→1(60%) →3(78%) →3(78%)|劇，
6|，並|院|院|，|→1(60%) →3(78%) →3(78%)|院，

### 8501 跨度 4 

合并 ），，，是9999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）在台北大|）|，|，|→1(85%) →3(69%) →3(49%)|），，，
2|都會歌劇院|是|9|9|→1(86%) →3(68%) →3(49%)|是999
3|首演，並|9|9|9|→1(86%) →3(70%) →2(50%)|9999

### 8502 跨度 4 

合并 ）於，，於9991888 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|）在台北大|）|於|，|→1(81%) →3(87%) →3(72%)|）於，，
2|都會歌劇院|於|9|9|→1(81%) →3(88%) →3(72%)|於999
3|首演，並|1|8|8|→1(81%) →3(87%) →3(71%)|1888

## 206 train-s2652 

输入 2006至2007年他執教芬蘭國家隊， 

原生 並在2007年獲得世界青年籃 

语料原文 帶領球隊達到歷來最高國際足協世界

### 8501 跨度 2 

合并 並20001年至2200 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|並在|並|2|2|→1(79%) →2(43%) →2(51%)|並2
2|20|0|0|0|→1(79%) →3(49%) →2(51%)|00
3|07|0|0|1|→1(79%) →3(51%) →3(51%)|01
4|年獲得|年|至|至|→1(79%) →3(50%) →2(52%)|年至
5|世界青年|2|2|2|→1(79%) →3(49%) →2(51%)|22
6|籃|0|0|0|→1(79%) →3(52%) →3(55%)|00

### 8502 跨度 2 

合并 並2國，並，獲，勝，出， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|並在|並|幫助|2|→1(60%) →3(77%) →3(77%)|並2
2|20|國|隊|，|→1(60%) →3(78%) →3(78%)|國，
3|07|並|擊|，|→1(60%) →3(78%) →3(78%)|並，
4|年獲得|獲|擊|，|→1(60%) →3(78%) →3(78%)|獲，
5|世界青年|勝|勝|，|→1(60%) →3(78%) →3(78%)|勝，
6|籃|出|勝|，|→1(60%) →3(78%) →3(78%)|出，

### 8501 跨度 4 

合并 並2率9次1000，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|並在20|並|2|9|→1(85%) →3(65%) →3(50%)|並2率9
2|07年獲得|次|1|0|→1(85%) →3(69%) →3(54%)|次100
3|世界青年籃|0|，|，|→1(86%) →3(70%) →3(55%)|0，，，

### 8502 跨度 4 

合并 並222011707年7 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|並在20|並|2|2|→1(81%) →3(87%) →3(71%)|並222
2|07年獲得|0|1|7|→1(81%) →3(87%) →3(72%)|0117
3|世界青年籃|0|7|7|→1(81%) →3(88%) →3(72%)|07年7

## 207 train-s216 

输入 該化合物為有惡臭味的白色固體試 

原生 劑，其分子式為C10H10 

语料原文 劑，並廣泛的應用於有機合成。

### 8501 跨度 2 

合并 劑，用，其，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|劑，|劑|，|。|→1(79%) →3(53%) →3(53%)|劑，
2|其分子|用|，|，|→1(79%) →3(48%) →2(55%)|用，
3|式為|其|在|，|→1(79%) →3(49%) →2(54%)|其，
4|C1|，|，|，|→1(79%) →3(49%) →2(50%)|，，
5|0H|，|，|，|→1(79%) →3(51%) →3(51%)|，，
6|10|，|，|，|→1(79%) →3(51%) →3(50%)|，，

### 8502 跨度 2 

合并 劑的對，其的分子的結構，和， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|劑，|劑|的|，|→1(59%) →3(76%) →3(76%)|劑的
2|其分子|對|分子|，|→1(60%) →3(77%) →3(78%)|對，
3|式為|其|的|，|→1(60%) →3(77%) →3(77%)|其的
4|C1|分子|的|，|→1(60%) →3(76%) →3(77%)|分子的
5|0H|結構|的|，|→1(60%) →3(77%) →3(78%)|結構，
6|10|和|和|，|→1(60%) →3(76%) →3(77%)|和，

### 8501 跨度 4 

合并 劑劑劑5，，，，，，。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|劑，其分子|劑|劑|5|→1(85%) →3(70%) →3(63%)|劑劑劑5
2|式為C1|，|，|，|→1(86%) →3(70%) →2(51%)|，，，，
3|0H10|，|，|。|→1(85%) →3(70%) →2(51%)|，，。。

### 8502 跨度 4 

合并 劑。劑50為在在1室體體 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|劑，其分子|劑|。|5|→1(79%) →3(87%) →3(71%)|劑。劑5
2|式為C1|0|為|在|→1(81%) →3(88%) →3(71%)|0為在在
3|0H10|1|室|體|→1(81%) →3(87%) →3(67%)|1室體體

## 208 train-s2663 

输入 羅漢坡水庫是中國湖北省孝感市大悟縣境內的一座水 

原生 庫，位于孝感市大悟縣大悟河 

语料原文 庫，位於懷水東支新屋河上，

### 8501 跨度 2 

合并 庫，位于，東，，，，，。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|庫，|庫|，|。|→1(79%) →2(44%) →2(51%)|庫，
2|位于孝|位于|，|，|→1(79%) →3(46%) →2(55%)|位于，
3|感市|東|，|，|→1(79%) →3(46%) →2(57%)|東，
4|大悟|，|。|，|→1(79%) →3(47%) →2(57%)|，，
5|縣大|，|。|，|→1(79%) →3(49%) →2(54%)|，，
6|悟河|。|。|。|→1(79%) →3(50%) →2(52%)|。。

### 8502 跨度 2 

合并 庫的庫，位于位于湖北省，東，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|庫，|庫|的|，|→1(60%) →3(78%) →3(78%)|庫的
2|位于孝|庫|，|，|→1(60%) →3(78%) →3(78%)|庫，
3|感市|位于|位於|，|→1(60%) →3(78%) →3(78%)|位于位于
4|大悟|湖北省|大|，|→1(60%) →3(78%) →3(78%)|湖北省，
5|縣大|東|的|，|→1(60%) →3(78%) →3(78%)|東，
6|悟河|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 庫庫庫庫，。。。位于29， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|庫，位于孝|庫|庫|庫|→1(85%) →3(63%) →3(53%)|庫庫庫庫
2|感市大悟|，|。|。|→1(86%) →3(70%) →3(52%)|，。。。
3|縣大悟河|位于|2|，|→1(86%) →3(69%) →2(49%)|位于29，

### 8502 跨度 4 

合并 庫,因此1庫119,115 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|庫，位于孝|庫|,|1|→1(81%) →3(87%) →3(72%)|庫,因此1
2|感市大悟|庫|1|9|→1(81%) →3(87%) →3(71%)|庫119
3|縣大悟河|,|1|5|→1(81%) →3(87%) →3(71%)|,115

## 209 train-s3750 

输入 而復寫眼持有者因為這雙特殊的眼睛可以直接跳過這一步 

原生 ，而直接進入到下一節，這就是為什麼我們 

语料原文 ，在其後的學習中也要比一般修習者

### 8501 跨度 2 

合并 ，而讓，這，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，而|，|�|而|→1(79%) →3(52%) →3(55%)|，而
2|直接進入|讓|，|，|→1(79%) →3(48%) →2(51%)|讓，
3|到下一|這|，|，|→1(79%) →3(49%) →2(51%)|這，
4|節，|，|，|，|→1(79%) →3(51%) →3(51%)|，，
5|這就是|，|，|，|→1(79%) →3(51%) →3(51%)|，，
6|為什麼我們|，|，|，|→1(79%) →3(51%) →3(52%)|，，

### 8502 跨度 2 

合并 ，，讓讓他這可以成為一個一個可以一個 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，而|，|�|，|→1(60%) →3(78%) →3(78%)|，，
2|直接進入|讓|跑去|␠|→1(60%) →3(78%) →3(78%)|讓讓
3|到下一|他|他們|這|→1(60%) →3(78%) →3(78%)|他這
4|節，|可以|成為|，|→1(60%) →3(77%) →3(77%)|可以成為
5|這就是|一個|一個|，|→1(60%) →3(77%) →3(77%)|一個一個
6|為什麼我們|可以|一個|，|→1(60%) →3(77%) →3(78%)|可以一個

### 8501 跨度 4 

合并 ，，。。，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，而直接進入|，|，|。|→1(85%) →3(70%) →3(54%)|，，。。
2|到下一節，|，|，|，|→1(86%) →3(70%) →2(53%)|，，，，
3|這就是為什麼我們|，|，|，|→1(86%) →3(70%) →2(54%)|，，，，

### 8502 跨度 4 

合并 ，，，，而，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，而直接進入|，|，|，|→1(81%) →3(88%) →3(72%)|，，，，
2|到下一節，|而|，|，|→1(81%) →3(88%) →3(71%)|而，，，
3|這就是為什麼我們|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 210 train-s609 

输入 農民人均純收入2439元，增長19.2%， 

原生 增速比上年同期高1.2個百分點。農 

语料原文 城鎮居民人均消費支出8787元，

### 8501 跨度 2 

合并 增速20011年、2200 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|增速比|增速|2|2|→1(79%) →3(46%) →2(58%)|增速2
2|上年同期高|0|0|1|→1(79%) →3(50%) →2(54%)|00
3|1.|1|1|1|→1(79%) →3(49%) →2(56%)|11
4|2個|年|—|-|→1(79%) →3(50%) →2(53%)|年、
5|百分點|2|2|2|→1(79%) →3(49%) →2(58%)|22
6|。農|0|0|0|→1(79%) →3(52%) →3(54%)|00

### 8502 跨度 2 

合并 增速增速比，2，0，1，比， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|增速比|增速|增速|，|→1(60%) →3(77%) →3(77%)|增速增速
2|上年同期高|比|較|，|→1(60%) →3(77%) →3(77%)|比，
3|1.|2|去年|，|→1(60%) →3(78%) →3(78%)|2，
4|2個|0|增長|，|→1(60%) →3(77%) →3(78%)|0，
5|百分點|1|，|，|→1(60%) →3(78%) →3(78%)|1，
6|。農|比|增長|，|→1(60%) →3(78%) →3(78%)|比，

### 8501 跨度 4 

合并 增速2990110%，，%，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|增速比上年同期高|增速|2|9|→1(85%) →3(67%) →2(53%)|增速299
2|1.2個|0|1|0|→1(85%) →3(70%) →3(50%)|0110
3|百分點。農|%，|，|，|→1(86%) →3(70%) →2(49%)|%，，%，，

### 8502 跨度 4 

合并 增速增速增速在上上上上，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|增速比上年同期高|增速|增速|在|→1(77%) →3(87%) →3(71%)|增速增速增速在
2|1.2個|上|上|上|→1(77%) →3(87%) →3(71%)|上上上上
3|百分點。農|，|，|，|→1(80%) →3(88%) →3(71%)|，，，，

## 211 train-s2660 

输入 另外在大滿貫交手八次，費德勒全部勝出，其中 

原生 在2008年和2010年 

语料原文 勝出的六次都在最後進入決賽並奪

### 8501 跨度 2 

合并 在，220001年，費， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在2|在|，|，|→1(79%) →3(45%) →2(50%)|在，
2|00|2|2|2|→1(79%) →3(44%) →2(50%)|22
3|8年|0|0|0|→1(79%) →3(50%) →3(54%)|00
4|和2|0|胜|1|→1(79%) →3(49%) →3(57%)|01
5|01|年|，|，|→1(79%) →3(49%) →3(56%)|年，
6|0年|費|，|，|→1(79%) →3(45%) →2(49%)|費，

### 8502 跨度 2 

合并 在大2，0，1，，，1大 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在2|在|大|，|→1(60%) →3(77%) →3(77%)|在大
2|00|2|大|，|→1(60%) →3(77%) →3(78%)|2，
3|8年|0|，|，|→1(60%) →3(78%) →3(78%)|0，
4|和2|1|大|，|→1(60%) →3(78%) →3(78%)|1，
5|01|，|，|，|→1(60%) →3(78%) →3(78%)|，，
6|0年|1|大|，|→1(60%) →3(77%) →3(77%)|1大

### 8501 跨度 4 

合并 在，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在200|在|，|，|→1(85%) →3(69%) →3(56%)|在，，，
2|8年和2|，|，|，|→1(85%) →3(70%) →3(62%)|，，，，
3|010年|，|，|，|→1(85%) →3(70%) →3(58%)|，，，，

### 8502 跨度 4 

合并 在在在在2222场，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|在200|在|在|在|→1(81%) →3(88%) →3(71%)|在在在在
2|8年和2|2|2|2|→1(81%) →3(88%) →3(70%)|2222
3|010年|场|，|，|→1(81%) →3(88%) →3(72%)|场，，，

## 212 train-s2666 

输入 996年，由於與自己的表妹伯莎結婚，羅貝 

原生 爾·羅森伯格成為了美國最富有的人 

语料原文 爾二世被教宗格里高利五世

### 8501 跨度 2 

合并 爾爾··羅，德，在，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|爾·|爾|爾|·|→1(79%) →3(50%) →3(53%)|爾爾
2|羅森|·|·|·|→1(79%) →3(44%) →3(53%)|··
3|伯格|羅|羅|，|→1(79%) →2(45%) →3(53%)|羅，
4|成為了|德|，|，|→1(79%) →2(44%) →2(51%)|德，
5|美國最|在|，|，|→1(79%) →3(46%) →3(50%)|在，
6|富有的人|1|，|，|→1(79%) →3(45%) →2(50%)|1，

### 8502 跨度 2 

合并 爾·在，1，1，3，3， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|爾·|爾|·|，|→1(60%) →3(78%) →3(78%)|爾·
2|羅森|在|約|，|→1(60%) →3(78%) →3(78%)|在，
3|伯格|1|約|，|→1(60%) →3(78%) →3(78%)|1，
4|成為了|1|的|，|→1(60%) →3(78%) →3(78%)|1，
5|美國最|3|，|，|→1(60%) →3(78%) →3(78%)|3，
6|富有的人|3|成為|，|→1(60%) →3(78%) →3(78%)|3，

### 8501 跨度 4 

合并 爾倫··德倫倫，國倫倫3 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|爾·羅森|爾|倫|·|→1(86%) →3(68%) →3(50%)|爾倫··
2|伯格成為了|德|倫|，|→1(86%) →3(63%) →3(50%)|德倫倫，
3|美國最富有的人|國|倫|3|→1(86%) →3(66%) →3(50%)|國倫倫3

### 8502 跨度 4 

合并 爾爾在在德與112333 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|爾·羅森|爾|爾|在|→1(81%) →3(88%) →3(71%)|爾爾在在
2|伯格成為了|德|與|1|→1(81%) →3(88%) →3(72%)|德與11
3|美國最富有的人|2|3|3|→1(81%) →3(88%) →3(71%)|2333

## 213 train-s222 

输入 本片電影原聲帶已經由滾石在台灣發 

原生 行，並於2007年12月 

语料原文 行，目前在中國大陸沒有任何影音產品發行

### 8501 跨度 2 

合并 行的，，由，台灣，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|行，|行|了|的|→1(79%) →3(49%) →3(56%)|行的
2|並於|，|，|，|→1(79%) →3(52%) →3(54%)|，，
3|20|由|，|，|→1(79%) →3(49%) →2(57%)|由，
4|07|台灣|，|，|→1(79%) →3(50%) →2(50%)|台灣，
5|年1|，|，|，|→1(79%) →3(51%) →3(49%)|，，
6|2月|，|，|，|→1(79%) →3(51%) →2(50%)|，，

### 8502 跨度 2 

合并 行行，，台灣台灣的，音樂，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|行，|行|行|行|→1(60%) →3(76%) →3(75%)|行行
2|並於|，|了|，|→1(60%) →3(78%) →3(78%)|，，
3|20|台灣|台灣|，|→1(60%) →3(78%) →3(78%)|台灣台灣
4|07|的|電影|，|→1(60%) →3(77%) →3(77%)|的，
5|年1|音樂|音樂|，|→1(60%) →3(77%) →3(77%)|音樂，
6|2月|，|電影|，|→1(60%) →3(77%) →3(77%)|，，

### 8501 跨度 4 

合并 行行起了起了，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|行，並於|行|行|起了|→1(84%) →3(67%) →3(50%)|行行起了起了
2|2007|，|，|，|→1(85%) →3(70%) →3(55%)|，，，，
3|年12月|，|，|，|→1(85%) →3(70%) →3(50%)|，，，，

### 8502 跨度 4 

合并 行行行行行行行行行行行行 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|行，並於|行|行|行|→1(78%) →3(87%) →3(57%)|行行行行
2|2007|行|行|行|→1(81%) →3(88%) →3(72%)|行行行行
3|年12月|行|行|行|→1(81%) →3(88%) →3(72%)|行行行行

## 214 train-s211 

输入 第七季梅莉迪絲開始與德瑞克進行對阿茲海默症的醫學實驗 

原生 ，德瑞克在梅莉迪絲的幫助下 

语料原文 ，但最後因梅莉迪絲介入實驗過程

### 8501 跨度 2 

合并 ，研究結果，並，並，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，德|，|研究|研究|→1(79%) →3(53%) →3(56%)|，研究
2|瑞克|結果|，|，|→1(79%) →3(48%) →2(49%)|結果，
3|在梅|並|，|，|→1(79%) →3(50%) →2(49%)|並，
4|莉迪|並|，|，|→1(79%) →3(51%) →3(52%)|並，
5|絲的|，|，|，|→1(79%) →3(52%) →3(54%)|，，
6|幫助下|，|，|，|→1(79%) →3(52%) →3(53%)|，，

### 8502 跨度 2 

合并 ，，結果結果發現，德德瑞瑞克克 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，德|，|嗎|，|→1(60%) →3(78%) →3(78%)|，，
2|瑞克|結果|結果|，|→1(60%) →3(77%) →3(77%)|結果結果
3|在梅|發現|發現|，|→1(60%) →3(77%) →3(77%)|發現，
4|莉迪|德|德|，|→1(60%) →3(77%) →3(77%)|德德
5|絲的|瑞|瑞|，|→1(60%) →3(78%) →3(78%)|瑞瑞
6|幫助下|克|克|克|→1(60%) →3(78%) →3(78%)|克克

### 8501 跨度 4 

合并 ，研究研究研究德結果結果，和，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，德瑞克|，|研究|研究|→1(86%) →3(70%) →3(57%)|，研究研究研究
2|在梅莉迪|德|結果|，|→1(85%) →3(65%) →2(49%)|德結果結果，
3|絲的幫助下|和|，|，|→1(85%) →3(69%) →3(50%)|和，，，

### 8502 跨度 4 

合并 ，研究研究研究德德德德瑞瑞瑞瑞 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，德瑞克|，|研究|研究|→1(81%) →3(88%) →3(72%)|，研究研究研究
2|在梅莉迪|德|德|德|→1(80%) →3(88%) →3(71%)|德德德德
3|絲的幫助下|瑞|瑞|瑞|→1(81%) →3(88%) →3(72%)|瑞瑞瑞瑞

## 215 train-s627 

输入 期間其傾聽當地村民講述了該事，於是 

原生 他決定去當地的農場，尋找當地村民 

语料原文 決心寫一部書，即該書的由來

### 8501 跨度 2 

合并 他，他，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他決定|他|，|，|→1(79%) →3(46%) →2(54%)|他，
2|去當地|他|，|，|→1(79%) →3(46%) →2(54%)|他，
3|的農|，|，|，|→1(79%) →3(50%) →3(52%)|，，
4|場，|，|，|，|→1(79%) →3(51%) →3(50%)|，，
5|尋找|，|，|，|→1(79%) →3(51%) →3(51%)|，，
6|當地村民|，|，|，|→1(79%) →3(51%) →3(51%)|，，

### 8502 跨度 2 

合并 他，將開始自己，寫，的，寫， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他決定|他|決定|，|→1(60%) →3(77%) →3(77%)|他，
2|去當地|將|開始|，|→1(60%) →3(77%) →3(77%)|將開始
3|的農|自己|寫|，|→1(60%) →3(77%) →3(77%)|自己，
4|場，|寫|寫|，|→1(60%) →3(77%) →3(77%)|寫，
5|尋找|的|寫|，|→1(60%) →3(78%) →3(78%)|的，
6|當地村民|寫|寫|，|→1(60%) →3(78%) →3(78%)|寫，

### 8501 跨度 4 

合并 他，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他決定去當地|他|，|，|→1(85%) →3(66%) →2(51%)|他，，，
2|的農場，|，|，|，|→1(86%) →3(70%) →3(50%)|，，，，
3|尋找當地村民|，|，|，|→1(86%) →3(70%) →2(50%)|，，，，

### 8502 跨度 4 

合并 他決定，，要要要要到，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他決定去當地|他|決定|，|→1(80%) →3(87%) →3(70%)|他決定，，
2|的農場，|要|要|要|→1(80%) →3(88%) →3(71%)|要要要要
3|尋找當地村民|到|，|，|→1(80%) →3(88%) →3(69%)|到，，，

## 216 train-s2675 

输入 他於製作《黛絲姑娘》中飾演一個代理人而 

原生 獲得第11屆金球獎最佳代理人獎。 

语料原文 受到矚目，自此他便開始尋找專業

### 8501 跨度 2 

合并 獲得，2，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|獲得第|獲得|，|，|→1(79%) →3(47%) →3(51%)|獲得，
2|11|2|，|，|→1(79%) →3(48%) →2(50%)|2，
3|屆金|，|，|，|→1(79%) →3(50%) →3(52%)|，，
4|球獎|，|，|，|→1(79%) →3(51%) →3(53%)|，，
5|最佳代理人|，|，|，|→1(79%) →3(51%) →3(53%)|，，
6|獎。|，|，|，|→1(79%) →3(51%) →3(53%)|，，

### 8502 跨度 2 

合并 獲得，一個，獎，，，和，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|獲得第|獲得|成為|，|→1(60%) →3(78%) →3(77%)|獲得，
2|11|一個|大|，|→1(60%) →3(78%) →3(78%)|一個，
3|屆金|獎|名|，|→1(60%) →3(78%) →3(78%)|獎，
4|球獎|，|稱|，|→1(60%) →3(78%) →3(78%)|，，
5|最佳代理人|和|獎|，|→1(60%) →3(78%) →3(78%)|和，
6|獎。|，|獎|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 獲得獲得獲得。299，0888 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|獲得第11|獲得|獲得|。|→1(85%) →3(65%) →3(52%)|獲得獲得獲得。
2|屆金球獎|2|9|，|→1(86%) →3(67%) →3(50%)|299，
3|最佳代理人獎。|0|8|8|→1(86%) →3(70%) →2(50%)|0888

### 8502 跨度 4 

合并 獲得獲得獲得029999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|獲得第11|獲得|獲得|0|→1(81%) →3(88%) →3(71%)|獲得獲得獲得0
2|屆金球獎|2|9|9|→1(81%) →3(88%) →3(72%)|2999
3|最佳代理人獎。|9|9|9|→1(81%) →3(88%) →3(72%)|9999

## 217 train-s604 

输入 這兩類的紛爭雖然都可能和行政 

原生 管理有關，但其核心問題卻是不同。前者 

语料原文 法規有關，但都不是由本法院管轄

### 8501 跨度 2 

合并 管理、或，法律，或，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|管理有關|管理|，|、|→1(79%) →3(45%) →3(49%)|管理、
2|，但|或|或|，|→1(79%) →2(44%) →2(52%)|或，
3|其核心|法律|，|，|→1(79%) →2(44%) →2(51%)|法律，
4|問題卻|或|，|，|→1(79%) →3(49%) →3(51%)|或，
5|是不同|，|，|，|→1(79%) →3(47%) →3(51%)|，，
6|。前者|，|，|，|→1(79%) →3(49%) →3(51%)|，，

### 8502 跨度 2 

合并 管理，相關，但，其不同涉及，不同， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|管理有關|管理|的|，|→1(59%) →3(73%) →3(76%)|管理，
2|，但|相關|相關|，|→1(60%) →3(76%) →3(77%)|相關，
3|其核心|但|但|，|→1(60%) →3(77%) →3(77%)|但，
4|問題卻|其|不同|，|→1(60%) →3(76%) →3(77%)|其不同
5|是不同|涉及|原因|，|→1(60%) →3(76%) →3(77%)|涉及，
6|。前者|不同|不同|，|→1(60%) →3(77%) →3(77%)|不同，

### 8501 跨度 4 

合并 管理行為行為行為相關有關有關有關，但但， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|管理有關，但|管理|行為|行為|→1(80%) →3(66%) →3(56%)|管理行為行為行為
2|其核心問題卻|相關|有關|有關|→1(83%) →3(67%) →3(51%)|相關有關有關有關
3|是不同。前者|，|但|，|→1(85%) →3(70%) →3(57%)|，但但，

### 8502 跨度 4 

合并 管理行為不不相關相關相關相關，但，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|管理有關，但|管理|行為|不|→1(75%) →3(87%) →3(67%)|管理行為不不
2|其核心問題卻|相關|相關|相關|→1(79%) →3(87%) →3(71%)|相關相關相關相關
3|是不同。前者|，|但|，|→1(81%) →3(88%) →3(72%)|，但，，

## 218 train-s1141 

输入 李歆在位時，繼承其父稱臣於東 

原生 漢，並以「東漢」為名，稱 

语料原文 晉的政策，因此東晉封其為

### 8501 跨度 2 

合并 漢，後，為，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|漢，|漢|，|，|→1(79%) →3(47%) →3(49%)|漢，
2|並以|後|，|，|→1(79%) →2(45%) →2(58%)|後，
3|「東|為|，|，|→1(79%) →2(44%) →2(56%)|為，
4|漢」|，|，|，|→1(79%) →3(48%) →2(52%)|，，
5|為名|，|，|，|→1(79%) →3(48%) →2(53%)|，，
6|，稱|，|，|，|→1(79%) →3(48%) →2(54%)|，，

### 8502 跨度 2 

合并 漢，後，漢，，，，，帝， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|漢，|漢|的|，|→1(60%) →3(78%) →3(78%)|漢，
2|並以|後|漢|，|→1(60%) →3(78%) →3(78%)|後，
3|「東|漢|漢|，|→1(60%) →3(78%) →3(78%)|漢，
4|漢」|，|漢|，|→1(60%) →3(78%) →3(78%)|，，
5|為名|，|漢|，|→1(60%) →3(78%) →3(78%)|，，
6|，稱|帝|漢|，|→1(60%) →3(78%) →3(78%)|帝，

### 8501 跨度 4 

合并 漢吳吳，王，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|漢，並以|漢|吳|，|→1(86%) →3(68%) →3(53%)|漢吳吳，
2|「東漢」|王|，|，|→1(86%) →3(68%) →2(49%)|王，，，
3|為名，稱|，|，|，|→1(86%) →3(70%) →2(49%)|，，，，

### 8502 跨度 4 

合并 漢吳吳吳，，，，為，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|漢，並以|漢|吳|吳|→1(81%) →3(88%) →3(70%)|漢吳吳吳
2|「東漢」|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|為名，稱|為|，|，|→1(81%) →3(88%) →3(72%)|為，，，

## 219 train-s220 

输入 分布於台灣本島，生長於海拔2,700米至3,3 

原生 00米的山地，是台灣最大的山林 

语料原文 00米的地區，多生於山地，

### 8501 跨度 2 

合并 00米米的之間高山的林，種是 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00|0|0|0|→1(79%) →3(52%) →3(55%)|00
2|米的|米|米|米|→1(79%) →3(52%) →3(54%)|米米
3|山地|的|之間|的|→1(79%) →3(50%) →3(52%)|的之間
4|，是|高山|高山|的|→1(79%) →3(49%) →2(50%)|高山的
5|台灣最大的|林|，|，|→1(79%) →3(49%) →3(51%)|林，
6|山林|種|是|是|→1(79%) →3(46%) →2(57%)|種是

### 8502 跨度 2 

合并 0，高的山，種，種，種， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00|0|的|，|→1(60%) →3(78%) →3(78%)|0，
2|米的|高|的|，|→1(60%) →3(77%) →3(78%)|高的
3|山地|山|種|，|→1(60%) →3(77%) →3(77%)|山，
4|，是|種|的|，|→1(60%) →3(78%) →3(78%)|種，
5|台灣最大的|種|種|，|→1(60%) →3(77%) →3(78%)|種，
6|山林|種|種|，|→1(60%) →3(77%) →3(78%)|種，

### 8501 跨度 4 

合并 0000米米00的，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00米的|0|0|0|→1(86%) →3(70%) →3(52%)|0000
2|山地，是|米|米|0|→1(86%) →3(70%) →3(51%)|米米00
3|台灣最大的山林|的|，|，|→1(85%) →3(70%) →3(62%)|的，，，

### 8502 跨度 4 

合并 0公里,,的處處處，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|00米的|0|公里|,|→1(81%) →3(87%) →3(71%)|0公里,,
2|山地，是|的|處|處|→1(81%) →3(88%) →3(71%)|的處處處
3|台灣最大的山林|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 220 train-s2081 

输入 皮亞韋河是義大利的河流，位於該國北部，河道全長220公里，流域面 

原生 積10000平方公里，是義大利 

语料原文 積4,127平方公里，平均流量每秒

### 8501 跨度 2 

合并 積積約10500平方公里平方，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|積1|積|積|積|→1(79%) →3(49%) →3(49%)|積積
2|00|約|1|2|→1(79%) →3(50%) →3(51%)|約1
3|00|0|5|,|→1(79%) →3(52%) →3(55%)|05
4|平方公里，|0|平方公里|0|→1(79%) →3(52%) →3(56%)|00
5|是義|平方公里|平方公里|，|→1(79%) →3(52%) →3(55%)|平方公里平方
6|大利|，|，|，|→1(79%) →3(51%) →3(53%)|，，

### 8502 跨度 2 

合并 積積約約1，2，2，年， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|積1|積|積|積|→1(60%) →3(77%) →3(78%)|積積
2|00|約|約|1|→1(60%) →3(78%) →3(78%)|約約
3|00|1|，|，|→1(60%) →3(78%) →3(78%)|1，
4|平方公里，|2|流域|，|→1(60%) →3(78%) →3(78%)|2，
5|是義|2|的|，|→1(60%) →3(78%) →3(78%)|2，
6|大利|年|年|，|→1(60%) →3(78%) →3(78%)|年，

### 8501 跨度 4 

合并 積1102，，，平方公里平方公里平方公里， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|積100|積|1|0|→1(85%) →3(70%) →2(50%)|積110
2|00平方公里，|2|，|，|→1(86%) →3(70%) →3(54%)|2，，，
3|是義大利|平方公里|平方公里|，|→1(86%) →3(70%) →3(65%)|平方公里平方公里平方公里，

### 8502 跨度 4 

合并 積積102，，，是流域00 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|積100|積|積|0|→1(81%) →3(88%) →3(70%)|積積10
2|00平方公里，|2|，|，|→1(81%) →3(88%) →3(71%)|2，，，
3|是義大利|是|流域|0|→1(81%) →3(87%) →3(71%)|是流域00

## 221 train-s3720 

输入 他的母親，佛羅倫斯·漢娜·狄拉克原姓霍爾滕是一位 

原生 著名的女权主义者，她曾是美国女权主义 

语料原文 船長的女兒，曾在布里斯托中央圖書

### 8501 跨度 2 

合并 著名的，但，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著名的女|著名的|，|，|→1(79%) →3(44%) →3(55%)|著名的，
2|权主义者|但|，|，|→1(79%) →3(45%) →3(53%)|但，
3|，她|，|，|，|→1(79%) →3(46%) →3(52%)|，，
4|曾是|，|，|，|→1(79%) →3(48%) →3(55%)|，，
5|美国女|，|，|，|→1(79%) →3(48%) →3(55%)|，，
6|权主义|，|，|，|→1(79%) →3(48%) →3(55%)|，，

### 8502 跨度 2 

合并 著名的，女，音乐，诗人，和，作家， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著名的女|著名的|著名的|，|→1(60%) →3(78%) →3(77%)|著名的，
2|权主义者|女|，|，|→1(60%) →3(77%) →3(77%)|女，
3|，她|音乐|，|，|→1(60%) →3(78%) →3(78%)|音乐，
4|曾是|诗人|，|，|→1(60%) →3(77%) →3(77%)|诗人，
5|美国女|和|诗人|，|→1(60%) →3(77%) →3(77%)|和，
6|权主义|作家|，|，|→1(60%) →3(77%) →3(77%)|作家，

### 8501 跨度 4 

合并 著名的，，，她，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著名的女权主义者|著名的|，|，|→1(86%) →3(66%) →3(65%)|著名的，，，
2|，她曾是|她|，|，|→1(86%) →3(68%) →3(53%)|她，，，
3|美国女权主义|，|，|，|→1(86%) →3(70%) →3(53%)|，，，，

### 8502 跨度 4 

合并 著名的著名的在在女作作作曲曲曲， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|著名的女权主义者|著名的|著名的|在|→1(81%) →3(88%) →3(71%)|著名的著名的在在
2|，她曾是|女|作|作|→1(81%) →3(88%) →3(71%)|女作作作
3|美国女权主义|曲|曲|，|→1(81%) →3(87%) →3(71%)|曲曲曲，

## 222 train-s2668 

输入 主張抗日的宋哲元控制北平、天津地區後，《益世報》再次聘任羅隆基就任 

原生 北平、天津的總書記。羅隆基 

语料原文 社論主筆，直到1937年8

### 8501 跨度 2 

合并 北，並，並，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|北平|北|，|，|→1(79%) →2(43%) →2(60%)|北，
2|、天津|並|，|，|→1(79%) →2(44%) →2(61%)|並，
3|的總|並|，|，|→1(79%) →3(48%) →2(58%)|並，
4|書記|，|，|，|→1(79%) →3(49%) →2(54%)|，，
5|。羅|，|，|，|→1(79%) →3(50%) →2(55%)|，，
6|隆基|，|，|，|→1(79%) →3(50%) →2(54%)|，，

### 8502 跨度 2 

合并 北，並羅要求，宋，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|北平|北|，|，|→1(60%) →3(78%) →3(78%)|北，
2|、天津|並|羅|，|→1(60%) →3(78%) →3(78%)|並羅
3|的總|要求|要求|，|→1(60%) →3(78%) →3(78%)|要求，
4|書記|宋|羅|，|→1(60%) →3(78%) →3(78%)|宋，
5|。羅|，|，|，|→1(60%) →3(78%) →3(78%)|，，
6|隆基|，|張|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 北，，，平，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|北平、天津|北|，|，|→1(85%) →3(67%) →3(52%)|北，，，
2|的總書記|平|，|，|→1(86%) →3(69%) →3(49%)|平，，，
3|。羅隆基|，|，|，|→1(86%) →3(70%) →3(50%)|，，，，

### 8502 跨度 4 

合并 北總總總部，，，並111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|北平、天津|北|總|總|→1(81%) →3(88%) →3(70%)|北總總總
2|的總書記|部|，|，|→1(81%) →3(88%) →3(71%)|部，，，
3|。羅隆基|並|1|1|→1(81%) →3(88%) →3(71%)|並111

## 223 train-s2646 

输入 該市鎮總面積3.71平方公里， 

原生 是全市最大的鄉鎮，也是全市最大的鄉鎮， 

语料原文 2009年時的人口為64人

### 8501 跨度 2 

合并 是是中國“小的鎮、小、鄉的 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是全市|是|有|是|→1(79%) →3(41%) →2(56%)|是是
2|最大的鄉|中國|“|“|→1(79%) →3(43%) →2(60%)|中國“
3|鎮，|小|和|的|→1(79%) →3(44%) →2(52%)|小的
4|也是全市|鎮|、|、|→1(79%) →3(45%) →2(51%)|鎮、
5|最大的鄉|小|和|、|→1(79%) →3(45%) →2(56%)|小、
6|鎮，|鄉|、|的|→1(79%) →3(46%) →2(51%)|鄉的

### 8502 跨度 2 

合并 是總內的有約1約3，人， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是全市|是|區|，|→1(60%) →3(77%) →3(78%)|是總
2|最大的鄉|內|的|，|→1(60%) →3(77%) →3(78%)|內的
3|鎮，|有|約|，|→1(60%) →3(78%) →3(78%)|有約
4|也是全市|1|約|，|→1(60%) →3(78%) →3(78%)|1約
5|最大的鄉|3|個|，|→1(60%) →3(78%) →3(78%)|3，
6|鎮，|人|的|，|→1(60%) →3(78%) →3(78%)|人，

### 8501 跨度 4 

合并 是2990111人331 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是全市最大的鄉|是|2|9|→1(85%) →3(63%) →2(51%)|是299
2|鎮，也是全市|0|1|1|→1(86%) →3(69%) →2(50%)|0111
3|最大的鄉鎮，|人|3|1|→1(86%) →3(69%) →2(50%)|人331

### 8502 跨度 4 

合并 是人口221333人人人人 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是全市最大的鄉|是|人口|2|→1(81%) →3(87%) →3(71%)|是人口22
2|鎮，也是全市|1|3|3|→1(81%) →3(88%) →3(72%)|1333
3|最大的鄉鎮，|人|人|人|→1(81%) →3(87%) →3(72%)|人人人人

## 224 train-s2087 

输入 皮耶特普拉桑克穆斯特魯（）是法國比利牛斯-大西洋省的一個市鎮， 

原生 位于比利牛斯山脈的中心，距比利牛 

语料原文 屬於波城區（Pau）阿爾扎阿

### 8501 跨度 2 

合并 位于位于比利，牛，的，，，的， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|位于比利|位于|位于|位于|→1(79%) →3(45%) →3(50%)|位于位于
2|牛斯|比利|，|，|→1(79%) →3(46%) →3(50%)|比利，
3|山脈|牛|，|，|→1(79%) →3(47%) →2(49%)|牛，
4|的中心|的|，|，|→1(79%) →3(44%) →2(49%)|的，
5|，距|，|和|，|→1(79%) →3(47%) →2(48%)|，，
6|比利牛|的|的|，|→1(79%) →3(49%) →3(51%)|的，

### 8502 跨度 2 

合并 位于位于比利比利時的東，維，比利， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|位于比利|位于|位于|位于|→1(60%) →3(78%) →3(78%)|位于位于
2|牛斯|比利|利|比利|→1(60%) →3(77%) →3(78%)|比利比利
3|山脈|時|的|，|→1(60%) →3(78%) →3(78%)|時的
4|的中心|東|利|，|→1(60%) →3(78%) →3(78%)|東，
5|，距|維|的|，|→1(60%) →3(78%) →3(78%)|維，
6|比利牛|比利|利|，|→1(60%) →3(78%) →3(78%)|比利，

### 8501 跨度 4 

合并 位于位于位于位于比利比利比利，牛牛牛， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|位于比利牛斯|位于|位于|位于|→1(86%) →3(66%) →3(54%)|位于位于位于位于
2|山脈的中心|比利|比利|，|→1(86%) →3(68%) →3(61%)|比利比利比利，
3|，距比利牛|牛|牛|，|→1(86%) →3(69%) →3(51%)|牛牛牛，

### 8502 跨度 4 

合并 位于位于位于9比利比利55時時時時 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|位于比利牛斯|位于|位于|9|→1(81%) →3(87%) →3(71%)|位于位于位于9
2|山脈的中心|比利|比利|5|→1(81%) →3(87%) →3(71%)|比利比利55
3|，距比利牛|時|時|時|→1(81%) →3(88%) →3(71%)|時時時時

## 225 train-s207 

输入 在實況野球遊戲中，主要分成打擊、跑壘、守備、投球 

原生 、投球、投球、投球、投球 

语料原文 四大部份分別給予不等的能力，能力主要是以年度

### 8501 跨度 2 

合并 、四個、分，其中，打，擊， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|、投|、|四|四|→1(79%) →3(52%) →3(53%)|、四
2|球、|個|、|、|→1(79%) →3(44%) →3(52%)|個、
3|投球|分|，|，|→1(79%) →3(46%) →3(52%)|分，
4|、投|其中|，|，|→1(79%) →3(49%) →2(51%)|其中，
5|球、|打|，|，|→1(79%) →3(48%) →3(50%)|打，
6|投球|擊|，|，|→1(79%) →3(50%) →3(52%)|擊，

### 8502 跨度 2 

合并 、四類，別，分別各有為什麼什麼 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|、投|、|四大|␠|→1(60%) →3(78%) →3(78%)|、四
2|球、|類|關鍵|，|→1(60%) →3(77%) →3(78%)|類，
3|投球|別|別|，|→1(60%) →3(78%) →3(78%)|別，
4|、投|分別|分別|␠|→1(60%) →3(78%) →3(78%)|分別各
5|球、|有|為|␠|→1(60%) →3(78%) →3(78%)|有為
6|投球|什麼|什麼|什麼|→1(60%) →3(78%) →3(78%)|什麼什麼

### 8501 跨度 4 

合并 、四四四分、、、球球球， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|、投球、|、|四|四|→1(85%) →3(70%) →3(58%)|、四四四
2|投球、投|分|、|、|→1(85%) →3(65%) →3(56%)|分、、、
3|球、投球|球|球|，|→1(85%) →3(68%) →3(55%)|球球球，

### 8502 跨度 4 

合并 、四四四分分分分、分分分 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|、投球、|、|四|四|→1(81%) →3(88%) →3(72%)|、四四四
2|投球、投|分|分|分|→1(81%) →3(88%) →3(71%)|分分分分
3|球、投球|、|分|分|→1(81%) →3(88%) →3(72%)|、分分分

## 226 train-s2661 

输入 費德勒對上喬科維奇已有29次正式交 

原生 手，其中19次以勝利告終， 

语料原文 手紀錄，費德勒以16勝13

### 8501 跨度 2 

合并 手，其中，他，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|手，|手|，|，|→1(79%) →3(48%) →3(54%)|手，
2|其中1|其中|，|，|→1(79%) →3(45%) →2(51%)|其中，
3|9次|他|，|，|→1(79%) →3(46%) →2(49%)|他，
4|以勝|，|，|，|→1(79%) →3(50%) →3(53%)|，，
5|利告|，|，|，|→1(79%) →3(51%) →3(54%)|，，
6|終，|，|，|，|→1(79%) →3(51%) →3(54%)|，，

### 8502 跨度 2 

合并 手，，，上其中他，以1勝， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|手，|手|戰|，|→1(60%) →3(76%) →3(76%)|手，
2|其中1|，|紀錄|，|→1(60%) →3(77%) →3(78%)|，，
3|9次|上|其中|，|→1(60%) →3(77%) →3(77%)|上其中
4|以勝|他|他|，|→1(60%) →3(78%) →3(78%)|他，
5|利告|以|擊|，|→1(60%) →3(78%) →3(78%)|以1
6|終，|勝|敗|，|→1(60%) →3(78%) →3(78%)|勝，

### 8501 跨度 4 

合并 手戰戰戰，，。。，，。， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|手，其中1|手|戰|戰|→1(84%) →3(67%) →3(56%)|手戰戰戰
2|9次以勝|，|，|。|→1(86%) →3(70%) →3(54%)|，，。。
3|利告終，|，|，|，|→1(86%) →3(70%) →3(50%)|，，。，

### 8502 跨度 4 

合并 手戰戰戰，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|手，其中1|手|戰|戰|→1(78%) →3(87%) →3(72%)|手戰戰戰
2|9次以勝|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|利告終，|，|，|，|→1(81%) →3(88%) →3(72%)|，，，，

## 227 train-s623 

输入 心境感應（SensMe）是索尼所開發 

原生 的AI技術，可以讓使用者在無線環境下 

语料原文 的一個音樂分類、播放及管理的軟體。

### 8501 跨度 2 

合并 的的一款遊戲，遊戲，遊戲，遊戲，遊戲遊戲 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的AI|的|的一款|的一款|→1(79%) →3(50%) →3(51%)|的的一款
2|技術，|遊戲|，|，|→1(79%) →3(45%) →2(49%)|遊戲，
3|可以讓|遊戲|，|，|→1(79%) →3(50%) →3(51%)|遊戲，
4|使用者在|遊戲|，|，|→1(79%) →3(50%) →3(52%)|遊戲，
5|無線|遊戲|，|，|→1(79%) →3(50%) →3(53%)|遊戲，
6|環境下|遊戲|遊戲|，|→1(79%) →3(51%) →3(54%)|遊戲遊戲

### 8502 跨度 2 

合并 的的一款專，為為遊戲，，，而， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的AI|的|的一款|，|→1(60%) →3(77%) →3(77%)|的的一款
2|技術，|專|專|，|→1(60%) →3(76%) →3(77%)|專，
3|可以讓|為|為|，|→1(60%) →3(77%) →3(77%)|為為
4|使用者在|遊戲|遊戲|，|→1(60%) →3(77%) →3(77%)|遊戲，
5|無線|，|開發|，|→1(60%) →3(77%) →3(77%)|，，
6|環境下|而|應用|，|→1(60%) →3(77%) →3(77%)|而，

### 8501 跨度 4 

合并 的出出，於，，，是，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的AI技術，|的|出|，|→1(85%) →3(68%) →2(53%)|的出出，
2|可以讓使用者在|於|，|，|→1(85%) →3(67%) →2(52%)|於，，，
3|無線環境下|是|，|，|→1(85%) →3(69%) →2(55%)|是，，，

### 8502 跨度 4 

合并 的的一款，，遊戲遊戲33，，。， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|的AI技術，|的|的一款|，|→1(81%) →3(88%) →3(71%)|的的一款，，
2|可以讓使用者在|遊戲|遊戲|3|→1(80%) →3(88%) →3(71%)|遊戲遊戲33
3|無線環境下|，|，|，|→1(81%) →3(87%) →3(72%)|，，。，

## 228 train-s1130 

输入 由於他是朝鮮史上第一位正式受洗的天主教信徒，因此1 

原生 950年1月1日，他被选 

语料原文 784年被朝鮮半島天主教

### 8501 跨度 2 

合并 9944年-191955 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|95|9|9|9|→1(79%) →3(48%) →2(53%)|99
2|0年|4|4|4|→1(79%) →3(45%) →2(57%)|44
3|1月|年|年|-|→1(79%) →3(50%) →2(51%)|年-
4|1日|1|9|，|→1(79%) →3(48%) →2(55%)|19
5|，他|1|9|1|→1(79%) →3(50%) →2(51%)|19
6|被选|5|5|5|→1(79%) →3(50%) →3(49%)|55

### 8502 跨度 2 

合并 9，1，1，2，1，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|95|9|的|，|→1(60%) →3(78%) →3(78%)|9，
2|0年|1|年|，|→1(60%) →3(78%) →3(78%)|1，
3|1月|1|，|，|→1(60%) →3(78%) →3(78%)|1，
4|1日|2|，|，|→1(60%) →3(78%) →3(78%)|2，
5|，他|1|，|，|→1(60%) →3(78%) →3(78%)|1，
6|被选|1|，|，|→1(60%) →3(78%) →3(78%)|1，

### 8501 跨度 4 

合并 99月999999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|950年|9|9|9|→1(86%) →3(71%) →2(55%)|99月9
2|1月1日|9|9|9|→1(86%) →3(70%) →2(56%)|9999
3|，他被选|9|9|9|→1(86%) →3(70%) →2(58%)|9999

### 8502 跨度 4 

合并 99年年99999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|950年|9|9|年|→1(81%) →3(87%) →3(71%)|99年年
2|1月1日|9|9|9|→1(81%) →3(87%) →3(71%)|9999
3|，他被选|9|9|9|→1(81%) →3(87%) →3(72%)|9999

## 229 train-s617 

输入 他在1999年的NBA選秀中第1 

原生 3選中，成為了美國職業籃球 

语料原文 輪第23順位被洛杉磯湖人選

### 8501 跨度 2 

合并 32位選，，是，2，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3選|3|選|2|→1(79%) →3(47%) →2(52%)|32
2|中，|位|選|位|→1(79%) →3(46%) →2(49%)|位選
3|成為了|，|選|，|→1(79%) →3(52%) →3(55%)|，，
4|美國職|是|，|2|→1(79%) →3(45%) →2(49%)|是，
5|業�|2|，|，|→1(79%) →3(48%) →2(51%)|2，
6|�球|1|，|，|→1(79%) →3(51%) →3(49%)|1，

### 8502 跨度 2 

合并 3，選，出出選，出，選選 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3選|3|選|，|→1(60%) →3(77%) →3(78%)|3，
2|中，|選|選|，|→1(60%) →3(78%) →3(78%)|選，
3|成為了|出|出|，|→1(60%) →3(78%) →3(78%)|出出
4|美國職|選|選|，|→1(60%) →3(78%) →3(78%)|選，
5|業�|出|選|，|→1(60%) →3(78%) →3(78%)|出，
6|�球|選|選|，|→1(60%) →3(78%) →3(78%)|選選

### 8501 跨度 4 

合并 3選選選中選選，選選選， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3選中，|3|選|選|→1(85%) →3(69%) →2(51%)|3選選選
2|成為了美國職|中|選|，|→1(85%) →3(70%) →3(49%)|中選選，
3|業籃球|選|選|，|→1(85%) →3(69%) →3(49%)|選選選，

### 8502 跨度 4 

合并 3選選選中中中中了了了了 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|3選中，|3|選|選|→1(81%) →3(88%) →3(71%)|3選選選
2|成為了美國職|中|中|中|→1(81%) →3(88%) →3(72%)|中中中中
3|業籃球|了|了|了|→1(81%) →3(88%) →3(71%)|了了了了

## 230 train-s2654 

输入 當一個人書寫的形式向大眾發表以後，將無可避免的成為常 

原生 見的社會問題。這就是所謂的「書寫 

语料原文 規，這表示創作成為一種在持續不斷改變與

### 8501 跨度 2 

合并 見見的，被，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|見的|見|見|，|→1(79%) →3(49%) →3(52%)|見見
2|社會問題|的|而|，|→1(79%) →3(50%) →3(51%)|的，
3|。這|被|，|，|→1(79%) →3(49%) →2(49%)|被，
4|就是所謂|，|，|，|→1(79%) →3(50%) →3(50%)|，，
5|的「|，|，|，|→1(79%) →3(52%) →3(54%)|，，
6|書寫|，|，|，|→1(79%) →3(52%) →3(54%)|，，

### 8502 跨度 2 

合并 見，，，會，是，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|見的|見|的|，|→1(60%) →3(77%) →3(78%)|見，
2|社會問題|，|社會|，|→1(60%) →3(78%) →3(78%)|，，
3|。這|會|這|，|→1(60%) →3(78%) →3(78%)|會，
4|就是所謂|是|成為|，|→1(60%) →3(78%) →3(78%)|是，
5|的「|，|一種|，|→1(60%) →3(78%) →3(78%)|，，
6|書寫|，|一種|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 見見見見的。。。。。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|見的社會問題|見|見|見|→1(85%) →3(66%) →3(51%)|見見見見
2|。這就是所謂|的|。|。|→1(84%) →3(68%) →2(50%)|的。。。
3|的「書寫|。|。|。|→1(86%) →3(70%) →2(51%)|。。。。

### 8502 跨度 4 

合并 見見見見的，，，。，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|見的社會問題|見|見|見|→1(81%) →3(88%) →3(70%)|見見見見
2|。這就是所謂|的|，|，|→1(81%) →3(88%) →3(69%)|的，，，
3|的「書寫|。|，|，|→1(81%) →3(88%) →3(72%)|。，，，

## 231 train-s204 

输入 富恩特德奧羅是哥倫比亞的城鎮，位於該國中部，由梅塔省負責管轄，始建於1941年， 

原生 是哥倫比亞最古老的城鎮之一。該 

语料原文 面積576平方公里，海拔高度293

### 8501 跨度 2 

合并 是是哥哥倫倫比比亞亞的的 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哥|是|是|是|→1(79%) →3(46%) →2(53%)|是是
2|倫比|哥|哥|哥|→1(79%) →3(44%) →2(56%)|哥哥
3|亞最|倫|倫|倫|→1(79%) →3(46%) →3(50%)|倫倫
4|古老的城|比|比|比|→1(79%) →2(43%) →3(52%)|比比
5|鎮之一|亞|亞|亞|→1(79%) →3(43%) →2(53%)|亞亞
6|。該|的|州|的|→1(79%) →3(44%) →3(49%)|的的

### 8502 跨度 2 

合并 是是一座哥哥倫倫比比亞亞的， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哥|是|是一座|，|→1(60%) →3(78%) →3(78%)|是是一座
2|倫比|哥|哥|，|→1(60%) →3(78%) →3(78%)|哥哥
3|亞最|倫|倫|，|→1(60%) →3(78%) →3(78%)|倫倫
4|古老的城|比|比|，|→1(60%) →3(78%) →3(78%)|比比
5|鎮之一|亞|亞|，|→1(60%) →3(78%) →3(78%)|亞亞
6|。該|的|的|，|→1(60%) →3(78%) →3(78%)|的，

### 8501 跨度 4 

合并 是11199999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哥倫比|是|1|1|→1(86%) →3(69%) →3(52%)|是111
2|亞最古老的城|9|9|9|→1(86%) →3(70%) →3(51%)|9999
3|鎮之一。該|9|9|9|→1(86%) →3(70%) →3(49%)|9999

### 8502 跨度 4 

合并 是11199999999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|是哥倫比|是|1|1|→1(81%) →3(88%) →3(71%)|是111
2|亞最古老的城|9|9|9|→1(81%) →3(88%) →3(71%)|9999
3|鎮之一。該|9|9|9|→1(81%) →3(88%) →3(72%)|9999

## 232 train-s2651 

输入 在其他地方，雖然未有有關限制，但亦有投入不少 

原生 資源，以確保其安全。例如，香港特別行政 

语料原文 資源於找尋學童行為偏差與沉迷網路遊戲

### 8501 跨度 2 

合并 資源，以，人力，和，物，力， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|資源，|資源|，|，|→1(79%) →3(48%) →3(50%)|資源，
2|以確保|以|包括|，|→1(79%) →3(49%) →2(53%)|以，
3|其安全|人力|，|，|→1(79%) →3(48%) →2(50%)|人力，
4|。例如|和|，|，|→1(79%) →3(50%) →3(49%)|和，
5|，香港|物|，|，|→1(79%) →3(48%) →3(50%)|物，
6|特別行政|力|，|，|→1(79%) →3(49%) →3(52%)|力，

### 8502 跨度 2 

合并 資源，以，為，及，及，以， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|資源，|資源|資源|，|→1(60%) →3(76%) →3(77%)|資源，
2|以確保|以|發展|，|→1(60%) →3(77%) →3(78%)|以，
3|其安全|為|發展|，|→1(60%) →3(76%) →3(77%)|為，
4|。例如|及|發展|，|→1(60%) →3(77%) →3(78%)|及，
5|，香港|及|，|，|→1(60%) →3(77%) →3(78%)|及，
6|特別行政|以|發展|，|→1(60%) →3(77%) →3(78%)|以，

### 8501 跨度 4 

合并 資源資源。。在，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|資源，以確保|資源|資源|。|→1(84%) →3(68%) →3(55%)|資源資源。。
2|其安全。例如|在|，|，|→1(86%) →3(70%) →3(51%)|在，，，
3|，香港特別行政|，|，|，|→1(86%) →3(70%) →3(54%)|，，，，

### 8502 跨度 4 

合并 資源資源資源資源，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|資源，以確保|資源|資源|資源|→1(79%) →3(88%) →3(70%)|資源資源資源資源
2|其安全。例如|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，
3|，香港特別行政|，|，|，|→1(81%) →3(87%) →3(71%)|，，，，

## 233 train-s2667 

输入 1986年10月24日，中國民主 

原生 革命的坚强领导者（␠）同志在湖南被捕， 

语料原文 同盟中央召開他90周年誕辰紀念

### 8501 跨度 2 

合并 革命，黨，國，民，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|革命的|革命|，|，|→1(78%) →2(38%) →3(55%)|革命，
2|坚强领导者|黨|，|，|→1(79%) →3(47%) →2(56%)|黨，
3|（␠|國|，|，|→1(79%) →3(46%) →2(54%)|國，
4|）同志|民|，|，|→1(79%) →3(47%) →2(51%)|民，
5|在湖南|，|，|，|→1(79%) →3(46%) →2(51%)|，，
6|被捕，|，|，|，|→1(79%) →3(48%) →2(52%)|，，

### 8502 跨度 2 

合并 革命革命家，，，在在出席，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|革命的|革命|革命|，|→1(60%) →3(76%) →3(77%)|革命革命
2|坚强领导者|家|的|，|→1(60%) →3(78%) →3(78%)|家，
3|（␠|，|，|，|→1(60%) →3(78%) →3(78%)|，，
4|）同志|在|率|，|→1(60%) →3(78%) →3(78%)|在在
5|在湖南|出席|的|，|→1(60%) →3(78%) →3(78%)|出席，
6|被捕，|，|，|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 革命革命革命革命军軍軍，政，。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|革命的坚强领导者|革命|革命|革命|→1(75%) →3(60%) →3(57%)|革命革命革命革命
2|（␠）同志|军|軍|，|→1(86%) →3(69%) →3(54%)|军軍軍，
3|在湖南被捕，|政|，|。|→1(86%) →3(69%) →3(52%)|政，。。

### 8502 跨度 4 

合并 革命建設建設革命軍軍軍軍隊隊隊隊 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|革命的坚强领导者|革命|建設|革命|→1(70%) →3(87%) →3(76%)|革命建設建設革命
2|（␠）同志|軍|軍|軍|→1(81%) →3(88%) →3(72%)|軍軍軍軍
3|在湖南被捕，|隊|隊|隊|→1(81%) →3(87%) →3(72%)|隊隊隊隊

## 234 train-s2647 

输入 小水鴨曾經是中國東部最常見的候鳥之一，在遷徙季節 

原生 ，它們會飛越長江，橫渡黃 

语料原文 ，本物種結成遮天閉日的大群

### 8501 跨度 2 

合并 ，，它它們們會的飛，到， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，它|，|，|，|→1(79%) →3(51%) →2(51%)|，，
2|們會|它|它|它|→1(79%) →3(50%) →2(58%)|它它
3|飛越|們|們|們|→1(79%) →3(50%) →2(50%)|們們
4|長江|會|的|的|→1(79%) →3(50%) →2(52%)|會的
5|，橫|飛|，|，|→1(79%) →3(51%) →3(50%)|飛，
6|渡黃|到|，|，|→1(79%) →3(51%) →2(50%)|到，

### 8502 跨度 2 

合并 ，，會到飛飛到，東，北， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，它|，|飛|，|→1(60%) →3(78%) →3(78%)|，，
2|們會|會|會|，|→1(60%) →3(78%) →3(78%)|會到
3|飛越|飛|飛|，|→1(60%) →3(78%) →3(78%)|飛飛
4|長江|到|到|，|→1(60%) →3(78%) →3(78%)|到，
5|，橫|東|東|，|→1(60%) →3(78%) →3(78%)|東，
6|渡黃|北|的|，|→1(60%) →3(77%) →3(78%)|北，

### 8501 跨度 4 

合并 ，，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，它們會|，|，|，|→1(85%) →3(69%) →3(52%)|，，，，
2|飛越長江|，|，|，|→1(86%) →3(70%) →3(51%)|，，，，
3|，橫渡黃|，|，|，|→1(86%) →3(70%) →3(52%)|，，，，

### 8502 跨度 4 

合并 ，飛，，它飛在飛到，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|，它們會|，|飛|，|→1(81%) →3(88%) →3(71%)|，飛，，
2|飛越長江|它|飛|飛|→1(81%) →3(88%) →3(72%)|它飛在飛
3|，橫渡黃|到|，|，|→1(81%) →3(88%) →3(71%)|到，，，

## 235 train-s639 

输入 懷克里夫·金（Wyclef Jean，1972年10月17日-），全名Neluset Wyclef Jean，生於海地，9歲隨 

原生 父母移居美國，1992年以「 

语料原文 全家移居美國紐約市布魯克林區

### 8501 跨度 2 

合并 父母母親移民，美國，1，1，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|父母移|父母|母親|其|→1(79%) →2(44%) →2(54%)|父母母親
2|居美國|移民|和|，|→1(79%) →3(47%) →2(49%)|移民，
3|，1|美國|，|，|→1(79%) →3(47%) →2(51%)|美國，
4|99|1|，|，|→1(79%) →3(48%) →3(52%)|1，
5|2年|1|，|，|→1(79%) →3(49%) →3(50%)|1，
6|以「|1|，|，|→1(79%) →3(50%) →3(52%)|1，

### 8502 跨度 2 

合并 父母母親於，海利地，於，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|父母移|父母|的|，|→1(60%) →3(78%) →3(78%)|父母母親
2|居美國|於|利|，|→1(60%) →3(78%) →3(78%)|於，
3|，1|海|利|，|→1(60%) →3(78%) →3(78%)|海利
4|99|地|的|，|→1(60%) →3(78%) →3(78%)|地，
5|2年|於|，|，|→1(60%) →3(78%) →3(78%)|於，
6|以「|1|利|，|→1(60%) →3(78%) →3(78%)|1，

### 8501 跨度 4 

合并 父母母親母親其在，，，1999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|父母移居美國|父母|母親|其|→1(85%) →3(63%) →3(52%)|父母母親母親其
2|，199|在|，|，|→1(86%) →3(69%) →3(60%)|在，，，
3|2年以「|1|9|9|→1(86%) →3(69%) →3(54%)|1999

### 8502 跨度 4 

合并 父母母親母親母親於於，在1111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|父母移居美國|父母|母親|母親|→1(81%) →3(88%) →3(71%)|父母母親母親母親
2|，199|於|於|在|→1(81%) →3(88%) →3(71%)|於於，在
3|2年以「|1|1|1|→1(81%) →3(88%) →3(71%)|1111

## 236 train-s1132 

输入 孔令華的父親、中國人民解放軍中將孔從周得知後大驚， 

原生 他說：“我父親是中國人民解放軍中將 

语料原文 覺得自己是國軍西北軍降將，嚴令

### 8501 跨度 2 

合并 他，說，「，我，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他說|他|他|，|→1(79%) →2(42%) →2(60%)|他，
2|：“我|說|，|，|→1(79%) →3(44%) →2(56%)|說，
3|父親是|「|，|，|→1(79%) →3(48%) →2(56%)|「，
4|中國人民|我|，|，|→1(79%) →3(46%) →2(58%)|我，
5|解放軍|，|，|，|→1(79%) →3(48%) →2(53%)|，，
6|中將|，|，|，|→1(79%) →3(49%) →2(51%)|，，

### 8502 跨度 2 

合并 他立即決定，孔，令令華華的， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他說|他|立即|立即|→1(60%) →3(77%) →3(76%)|他立即
2|：“我|決定|前往|，|→1(60%) →3(77%) →3(77%)|決定，
3|父親是|孔|孔|，|→1(60%) →3(77%) →3(78%)|孔，
4|中國人民|令|令|，|→1(60%) →3(77%) →3(77%)|令令
5|解放軍|華|華|，|→1(60%) →3(77%) →3(78%)|華華
6|中將|的|的|，|→1(60%) →3(78%) →3(78%)|的，

### 8501 跨度 4 

合并 他他他他說19，：，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他說：“我|他|他|他|→1(85%) →3(63%) →2(52%)|他他他他
2|父親是中國人民|說|1|，|→1(85%) →3(67%) →2(51%)|說19，
3|解放軍中將|：|，|，|→1(86%) →3(70%) →2(51%)|：，，，

### 8502 跨度 4 

合并 他立即立即1到，，，孔孔孔孔 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|他說：“我|他|立即|1|→1(80%) →3(87%) →3(70%)|他立即立即1
2|父親是中國人民|到|，|，|→1(80%) →3(88%) →3(71%)|到，，，
3|解放軍中將|孔|孔|孔|→1(81%) →3(88%) →3(71%)|孔孔孔孔

## 237 train-s3725 

输入 在所有主要和其作對的黑幫被消滅或削減後， 

原生 日本的軍事力量也開始開始恢復。1 

语料原文 里昂黑手黨家族成為自由城的波特蘭

### 8501 跨度 2 

合并 日本，，，，，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|日本的|日本|，|，|→1(79%) →3(45%) →2(54%)|日本，
2|軍事|，|，|，|→1(79%) →3(49%) →3(50%)|，，
3|力量也|，|，|，|→1(79%) →3(50%) →3(51%)|，，
4|開始開始|，|，|，|→1(79%) →3(51%) →3(51%)|，，
5|恢復|，|，|，|→1(79%) →3(51%) →3(52%)|，，
6|。1|，|，|，|→1(79%) →3(50%) →3(52%)|，，

### 8502 跨度 2 

合并 日本約的，開始，開始開始開始，開始， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|日本的|日本|利|世界|→1(60%) →3(77%) →3(78%)|日本約
2|軍事|的|的|，|→1(60%) →3(77%) →3(78%)|的，
3|力量也|開始|開始|，|→1(60%) →3(78%) →3(78%)|開始，
4|開始開始|開始|開始|，|→1(60%) →3(77%) →3(78%)|開始開始
5|恢復|開始|開始|，|→1(60%) →3(78%) →3(78%)|開始，
6|。1|開始|開始|，|→1(60%) →3(78%) →3(78%)|開始，

### 8501 跨度 4 

合并 日本倫，，和，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|日本的軍事|日本|倫|，|→1(86%) →3(68%) →3(50%)|日本倫，，
2|力量也開始開始|和|，|，|→1(86%) →3(69%) →3(55%)|和，，，
3|恢復。1|，|，|，|→1(86%) →3(70%) →3(51%)|，，，，

### 8502 跨度 4 

合并 日本仍99有成為，，一個個，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|日本的軍事|日本|仍|9|→1(81%) →3(88%) →3(71%)|日本仍99
2|力量也開始開始|有|成為|，|→1(81%) →3(88%) →3(72%)|有成為，，
3|恢復。1|一個|個|，|→1(81%) →3(88%) →3(72%)|一個個，，

## 238 train-s200 

输入 商朝和周朝都施行世卿世祿制度（又稱世卿制度），就是說從王 

原生 室中選拔官員，由王室的後 

语料原文 開始，諸侯以及各級官吏都是世襲

### 8501 跨度 2 

合并 室的後，世世世代的世，世世 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|室中|室|的|的|→1(79%) →3(47%) →2(50%)|室的
2|選拔|後|，|，|→1(79%) →3(44%) →2(55%)|後，
3|官員|世|世|世|→1(79%) →2(43%) →2(60%)|世世
4|，由|世代|的|的|→1(79%) →2(43%) →2(50%)|世代的
5|王室|世|，|，|→1(79%) →3(46%) →2(50%)|世，
6|的後|世|世|世|→1(79%) →2(43%) →2(59%)|世世

### 8502 跨度 2 

合并 室的世，親，中，庶，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|室中|室|的|，|→1(60%) →3(78%) →3(78%)|室的
2|選拔|世|嫡|，|→1(60%) →3(78%) →3(78%)|世，
3|官員|親|的|，|→1(60%) →3(78%) →3(78%)|親，
4|，由|中|，|，|→1(60%) →3(78%) →3(78%)|中，
5|王室|庶|的|，|→1(60%) →3(78%) →3(78%)|庶，
6|的後|，|的|，|→1(60%) →3(78%) →3(78%)|，，

### 8501 跨度 4 

合并 室室室室的，，，世世世， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|室中選拔|室|室|室|→1(85%) →3(69%) →2(50%)|室室室室
2|官員，由|的|，|，|→1(85%) →3(66%) →2(51%)|的，，，
3|王室的後|世|世|，|→1(85%) →3(67%) →2(50%)|世世世，

### 8502 跨度 4 

合并 室室室室的內內內，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|室中選拔|室|室|室|→1(81%) →3(88%) →3(72%)|室室室室
2|官員，由|的|內|內|→1(81%) →3(88%) →3(71%)|的內內內
3|王室的後|，|，|，|→1(81%) →3(88%) →3(71%)|，，，，

## 239 train-s3759 

输入 在日本有些置物櫃除了現金，也接受使用Suica或PAS 

原生 MO卡，但这些卡的使用方式和现金不同 

语料原文 MO卡，取物時使用同一卡片即可開啟，

### 8501 跨度 2 

合并 MOMOUU卡卡，支付，，请问， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|MO卡|MO|MO|MO|→1(79%) →3(53%) →3(55%)|MOMO
2|，但|U|U|I|→1(79%) →3(53%) →3(54%)|UU
3|这些卡|卡|卡|卡|→1(79%) →3(53%) →3(55%)|卡卡
4|的使用|，|支付|支付|→1(79%) →3(53%) →3(55%)|，支付
5|方式和|，|，|，|→1(79%) →3(51%) →3(51%)|，，
6|现金不同|请问|请问|，|→1(79%) →3(51%) →2(49%)|请问，

### 8502 跨度 2 

合并 MOMO信用卡信用卡。↵↵␠请问请问他们会使用使用 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|MO卡|MO|MO|␠|→1(60%) →3(72%) →3(76%)|MOMO
2|，但|信用卡|信用卡|␠|→1(60%) →3(78%) →3(78%)|信用卡信用卡
3|这些卡|。↵↵|付款|␠|→1(60%) →3(78%) →3(78%)|。↵↵␠
4|的使用|请问|请问|␠|→1(60%) →3(78%) →3(78%)|请问请问
5|方式和|他们|有什么|,|→1(60%) →3(77%) →3(77%)|他们会
6|现金不同|使用|使用|␠|→1(60%) →3(76%) →3(77%)|使用使用

### 8501 跨度 4 

合并 MOMOMOMO的票票，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|MO卡，但|MO|MO|MO|→1(83%) →3(70%) →3(63%)|MOMOMOMO
2|这些卡的使用|的|票|，|→1(84%) →3(70%) →2(56%)|的票票，
3|方式和现金不同|，|，|，|→1(86%) →3(70%) →2(57%)|，，，，

### 8502 跨度 4 

合并 MOMOMOMO的票票票，，，1 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|MO卡，但|MO|MO|MO|→1(81%) →3(85%) →3(70%)|MOMOMOMO
2|这些卡的使用|的|票|票|→1(81%) →3(84%) →3(69%)|的票票票
3|方式和现金不同|，|，|1|→1(81%) →3(88%) →3(72%)|，，，1

## 240 train-s2669 

输入 儘管羅馬人與波斯人的戰爭持續了 

原生 約10年，但羅馬人最終獲得了 

语料原文 七個世紀之久，但戰線卻大致

### 8501 跨度 2 

合并 約155年0年，但，羅， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|約1|約|1|1|→1(79%) →3(50%) →3(52%)|約1
2|0年|5|5|5|→1(79%) →3(51%) →3(50%)|55
3|，但|年|0|0|→1(79%) →3(49%) →2(50%)|年0
4|羅馬|年|，|，|→1(79%) →3(51%) →3(54%)|年，
5|人最終|但|，|，|→1(79%) →3(46%) →2(49%)|但，
6|獲得了|羅|，|，|→1(79%) →3(45%) →2(51%)|羅，

### 8502 跨度 2 

合并 約約1約2，但，馬，人人 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|約1|約|約|，|→1(60%) →3(78%) →3(78%)|約約
2|0年|1|約|，|→1(60%) →3(78%) →3(78%)|1約
3|，但|2|，|，|→1(60%) →3(78%) →3(78%)|2，
4|羅馬|但|羅|，|→1(60%) →3(78%) →3(78%)|但，
5|人最終|馬|馬|，|→1(60%) →3(78%) →3(78%)|馬，
6|獲得了|人|人|，|→1(60%) →3(78%) →3(78%)|人人

### 8501 跨度 4 

合并 約999年999，999 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|約10年|約|9|9|→1(86%) →3(70%) →3(55%)|約999
2|，但羅馬|年|9|9|→1(86%) →3(70%) →3(50%)|年999
3|人最終獲得了|，|9|9|→1(86%) →3(70%) →3(52%)|，999

### 8502 跨度 4 

合并 約約約約13，，0年年， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|約10年|約|約|約|→1(81%) →3(88%) →3(71%)|約約約約
2|，但羅馬|1|3|，|→1(81%) →3(88%) →3(72%)|13，，
3|人最終獲得了|0|年|，|→1(81%) →3(88%) →3(71%)|0年年，

## 241 train-s2102 

输入 相似矩陣保留了矩陣的許多性質，因此許多對矩 

原生 陣的計算方法都可以應用到它上。在這個 

语料原文 陣性質的研究可以通過研究更簡單的相似矩

### 8501 跨度 2 

合并 陣陣的的計算，可以，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|陣的|陣|陣|陣|→1(79%) →3(52%) →3(49%)|陣陣
2|計算方法|的|的|的|→1(79%) →3(48%) →2(50%)|的的
3|都可以應用|計算|，|，|→1(79%) →3(49%) →3(49%)|計算，
4|到它|可以|，|，|→1(79%) →3(50%) →2(50%)|可以，
5|上。|，|，|，|→1(79%) →3(51%) →3(51%)|，，
6|在這個|，|，|，|→1(79%) →3(51%) →3(51%)|，，

### 8502 跨度 2 

合并 陣陣的的求，逆，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|陣的|陣|陣|，|→1(60%) →3(77%) →3(78%)|陣陣
2|計算方法|的|的|，|→1(60%) →3(77%) →3(78%)|的的
3|都可以應用|求|的|，|→1(60%) →3(77%) →3(78%)|求，
4|到它|逆|的|，|→1(60%) →3(77%) →3(78%)|逆，
5|上。|，|，|，|→1(60%) →3(77%) →3(78%)|，，
6|在這個|，|，|，|→1(60%) →3(77%) →3(78%)|，，

### 8501 跨度 4 

合并 陣陣陣陣的進行進行進行計算，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|陣的計算方法|陣|陣|陣|→1(83%) →3(69%) →2(50%)|陣陣陣陣
2|都可以應用到它|的|進行|進行|→1(84%) →3(67%) →2(52%)|的進行進行進行
3|上。在這個|計算|，|，|→1(83%) →3(67%) →3(55%)|計算，，，

### 8502 跨度 4 

合并 陣陣陣陣的的的的計算，，計算 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|陣的計算方法|陣|陣|陣|→1(80%) →3(87%) →3(71%)|陣陣陣陣
2|都可以應用到它|的|的|的|→1(81%) →3(88%) →3(71%)|的的的的
3|上。在這個|計算|，|計算|→1(81%) →3(88%) →3(71%)|計算，，計算

## 242 train-s3733 

输入 1994年6月12日，他的前妻與 

原生 前夫結婚，並生下女兒，並於 

语料原文 前妻男友被殺，辛普森被認為有

### 8501 跨度 2 

合并 前的夫，與，的，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|前夫|前|的|的|→1(79%) →2(43%) →2(56%)|前的
2|結婚|夫|，|，|→1(79%) →3(44%) →2(52%)|夫，
3|，並|與|，|，|→1(79%) →3(43%) →2(57%)|與，
4|生下|的|，|，|→1(79%) →3(47%) →2(55%)|的，
5|女兒，|，|，|，|→1(79%) →3(48%) →2(53%)|，，
6|並於|，|，|，|→1(79%) →3(48%) →2(54%)|，，

### 8502 跨度 2 

合并 前，夫，與，前，夫，與， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|前夫|前|利|，|→1(60%) →3(78%) →3(78%)|前，
2|結婚|夫|的|，|→1(60%) →3(78%) →3(78%)|夫，
3|，並|與|與|，|→1(60%) →3(78%) →3(78%)|與，
4|生下|前|利|，|→1(60%) →3(78%) →3(78%)|前，
5|女兒，|夫|的|，|→1(60%) →3(78%) →3(78%)|夫，
6|並於|與|與|，|→1(60%) →3(78%) →3(78%)|與，

### 8501 跨度 4 

合并 前前，，妻妻妻，與，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|前夫結婚|前|前|，|→1(85%) →3(66%) →3(50%)|前前，，
2|，並生下|妻|妻|，|→1(85%) →3(68%) →3(50%)|妻妻妻，
3|女兒，並於|與|，|，|→1(86%) →3(69%) →2(53%)|與，，，

### 8502 跨度 4 

合并 前前83妻妻妻妻結結結結 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|前夫結婚|前|前|3|→1(81%) →3(88%) →3(71%)|前前83
2|，並生下|妻|妻|妻|→1(81%) →3(88%) →3(71%)|妻妻妻妻
3|女兒，並於|結|結|結|→1(81%) →3(88%) →3(71%)|結結結結

## 243 train-s1126 

输入 起訴書指出，重慶機場集團有限公司（下稱江北機場）作為重慶江北國際機場的經營者和管理者，未盡到安全保障義務，置原告人身、財 

原生 產安全於危機，應依法對原告的損 

语料原文 產安全和人格尊嚴於不顧，放任

### 8501 跨度 2 

合并 產的安全、環境和環境、公共、衛、 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|產安全|產|，|的|→1(79%) →3(51%) →3(55%)|產的
2|於危|安全|、|、|→1(79%) →3(48%) →2(50%)|安全、
3|機，|環境|和|、|→1(79%) →3(47%) →2(53%)|環境和
4|應依法|環境|和|、|→1(79%) →3(46%) →2(55%)|環境、
5|對原告|公共|、|、|→1(79%) →3(45%) →2(54%)|公共、
6|的損|衛|和|、|→1(79%) →2(44%) →2(51%)|衛、

### 8502 跨度 2 

合并 產的安全，為，及，其，造成， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|產安全|產|的|，|→1(60%) →3(76%) →3(76%)|產的
2|於危|安全|的|，|→1(60%) →3(76%) →3(77%)|安全，
3|機，|為|風險|，|→1(60%) →3(77%) →3(77%)|為，
4|應依法|及|的|，|→1(60%) →3(76%) →3(77%)|及，
5|對原告|其|嚴重|，|→1(60%) →3(77%) →3(77%)|其，
6|的損|造成|損害|，|→1(60%) →3(77%) →3(77%)|造成，

### 8501 跨度 4 

合并 產產產?、、，，及，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|產安全於危|產|產|?|→1(86%) →3(70%) →3(57%)|產產產?
2|機，應依法|、|、|，|→1(85%) →3(70%) →2(50%)|、、，，
3|對原告的損|及|，|，|→1(85%) →3(70%) →2(51%)|及，，，

### 8502 跨度 4 

合并 產產産産、安全安全安全環境環境，環境 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|產安全於危|產|產|産|→1(79%) →3(87%) →3(58%)|產產産産
2|機，應依法|、|安全|安全|→1(81%) →3(88%) →3(71%)|、安全安全安全
3|對原告的損|環境|環境|環境|→1(80%) →3(87%) →3(70%)|環境環境，環境

## 244 train-s1128 

输入 綜合而言：質疑權貴、憑良心論事、無論 

原生 高低、均需尊重、不論是誰，都 

语料原文 有幾多人反對，只要覺得自己做得對，

### 8501 跨度 2 

合并 高低，都都值得，我們，都，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|高低、|高低|，|，|→1(79%) →2(44%) →2(53%)|高低，
2|均需|都|都|都|→1(79%) →2(43%) →2(58%)|都都
3|尊重、|值得|，|，|→1(79%) →3(46%) →2(52%)|值得，
4|不論|我們|，|，|→1(79%) →3(46%) →2(59%)|我們，
5|是誰|都|，|，|→1(79%) →3(48%) →2(56%)|都，
6|，都|，|，|，|→1(79%) →3(50%) →2(50%)|，，

### 8502 跨度 2 

合并 高低，皆都是應被公平是，，該 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|高低、|高低|好坏|，|→1(60%) →3(75%) →3(76%)|高低，
2|均需|皆|都會|，|→1(60%) →3(76%) →3(77%)|皆都
3|尊重、|是|應|，|→1(60%) →3(77%) →3(77%)|是應
4|不論|被|該|，|→1(60%) →3(77%) →3(78%)|被公平
5|是誰|是|該|，|→1(60%) →3(77%) →3(78%)|是，
6|，都|，|該|，|→1(60%) →3(78%) →3(78%)|，該

### 8501 跨度 4 

合并 高低，，，都，，，，，。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|高低、均需|高低|，|，|→1(85%) →3(66%) →2(50%)|高低，，，
2|尊重、不論|都|，|，|→1(85%) →3(66%) →2(53%)|都，，，
3|是誰，都|，|，|。|→1(85%) →3(70%) →2(49%)|，，。。

### 8502 跨度 4 

合并 高低是是在對對，，是是是在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|高低、均需|高低|是|在|→1(78%) →3(87%) →3(68%)|高低是是在
2|尊重、不論|對|對|，|→1(81%) →3(87%) →3(71%)|對對，，
3|是誰，都|是|是|在|→1(81%) →3(87%) →3(71%)|是是是在

## 245 train-s2086 

输入 皮特凱恩島沒有機場或海港，島上居民依靠大艇 

原生 和小艇在海中航行。在199 

语料原文 通過邦蒂灣在汽船和陸地之間運

### 8501 跨度 2 

合并 和（船，來，和和，，和， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|和小|和|和|（|→1(79%) →3(51%) →3(53%)|和（
2|艇在|船|，|，|→1(79%) →3(50%) →3(50%)|船，
3|海中|來|，|，|→1(79%) →3(51%) →3(51%)|來，
4|航行。|和|和|，|→1(79%) →3(50%) →3(51%)|和和
5|在1|，|，|，|→1(79%) →3(51%) →3(54%)|，，
6|99|和|，|，|→1(79%) →3(51%) →3(52%)|和，

### 8502 跨度 2 

合并 和，船船隻隻和和馬車車， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|和小|和|隻|，|→1(60%) →3(77%) →3(78%)|和，
2|艇在|船|船|，|→1(60%) →3(77%) →3(78%)|船船
3|海中|隻|隻|，|→1(60%) →3(78%) →3(78%)|隻隻
4|航行。|和|和|，|→1(60%) →3(77%) →3(78%)|和和
5|在1|馬|車|，|→1(60%) →3(77%) →3(78%)|馬車
6|99|車|車|，|→1(60%) →3(78%) →3(78%)|車，

### 8501 跨度 4 

合并 和。。。。。。，。。。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|和小艇在|和|。|。|→1(85%) →3(69%) →3(64%)|和。。。
2|海中航行。|。|。|，|→1(86%) →3(70%) →3(55%)|。。。，
3|在199|。|。|。|→1(86%) →3(70%) →3(51%)|。。。。

### 8502 跨度 4 

合并 和隻，隻船隻，在隻隻隻隻 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|和小艇在|和|隻|隻|→1(81%) →3(88%) →3(71%)|和隻，隻
2|海中航行。|船|隻|在|→1(81%) →3(88%) →3(71%)|船隻，在
3|在199|隻|隻|隻|→1(81%) →3(88%) →3(71%)|隻隻隻隻

## 246 train-s234 

输入 1942年1月，南遣艦隊改編 

原生 為（）。↵A.␠中国海军航空兵↵ 

语料原文 為第一南遣艦隊，仍由小澤任

### 8501 跨度 2 

合并 為為（，以，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為（|為|為|為|→1(79%) →3(48%) →2(55%)|為為
2|）。↵|（|，|，|→1(79%) →2(44%) →2(54%)|（，
3|A.|以|，|，|→1(79%) →3(45%) →2(59%)|以，
4|␠中国|，|，|，|→1(79%) →3(47%) →2(57%)|，，
5|海军航空|，|，|，|→1(79%) →3(50%) →2(52%)|，，
6|兵↵|，|，|，|→1(79%) →3(50%) →2(54%)|，，

### 8502 跨度 2 

合并 為為南，艦，隊，並，於， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為（|為|為|，|→1(60%) →3(78%) →3(78%)|為為
2|）。↵|南|國|，|→1(60%) →3(78%) →3(78%)|南，
3|A.|艦|的|，|→1(60%) →3(78%) →3(78%)|艦，
4|␠中国|隊|隊|，|→1(60%) →3(78%) →3(78%)|隊，
5|海军航空|並|成為|，|→1(60%) →3(78%) →3(78%)|並，
6|兵↵|於|開始|，|→1(60%) →3(78%) →3(78%)|於，

### 8501 跨度 4 

合并 為，，，由，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為（）。↵|為|，|，|→1(86%) →3(70%) →3(52%)|為，，，
2|A.␠中国|由|，|，|→1(86%) →3(69%) →3(50%)|由，，，
3|海军航空兵↵|，|，|，|→1(86%) →3(70%) →3(51%)|，，，，

### 8502 跨度 4 

合并 為為為為配合，，，中國，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|為（）。↵|為|為|為|→1(81%) →3(88%) →3(71%)|為為為為
2|A.␠中国|配合|，|，|→1(81%) →3(88%) →3(71%)|配合，，，
3|海军航空兵↵|中國|，|，|→1(81%) →3(87%) →3(71%)|中國，，，

## 247 train-s3739 

输入 令人傷悲的是，這種做法雖然比Pre-rendering更接近真正的3D，但在硬體機能條件相同的前提下，畫面華麗與精 

原生 細度卻不及Pre-rendering。因此，Pre-render 

语料原文 緻度上卻大為不及，例如《Dragon

### 8501 跨度 2 

合并 細，卻卻無法是預，因為，因為， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|細度|細|，|，|→1(79%) →3(51%) →3(50%)|細，
2|卻不及|卻|卻|卻|→1(79%) →3(48%) →2(55%)|卻卻
3|Pre-render|無法|比|是|→1(79%) →3(47%) →2(54%)|無法是
4|ing。|預|，|，|→1(79%) →3(50%) →3(50%)|預，
5|因此，|因為|，|，|→1(79%) →3(46%) →2(55%)|因為，
6|Pre-render|因為|，|，|→1(79%) →3(49%) →2(49%)|因為，

### 8502 跨度 2 

合并 細，卻難難難以以難，以以 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|細度|細|的|，|→1(59%) →3(77%) →3(77%)|細，
2|卻不及|卻|卻|，|→1(60%) →3(77%) →3(77%)|卻難
3|Pre-render|難|難|，|→1(60%) →3(77%) →3(77%)|難難
4|ing。|以|以|，|→1(60%) →3(77%) →3(77%)|以以
5|因此，|難|難|，|→1(60%) →3(77%) →3(77%)|難，
6|Pre-render|以|以|，|→1(60%) →3(78%) →3(78%)|以以

### 8501 跨度 4 

合并 細確確確度，。。在，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|細度卻不及|細|確|確|→1(85%) →3(68%) →3(55%)|細確確確
2|Pre-rendering。|度|，|。|→1(85%) →3(70%) →3(57%)|度，。。
3|因此，Pre-render|在|，|，|→1(86%) →3(69%) →2(53%)|在，，，

### 8502 跨度 4 

合并 細準準準確，，確比實比， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|細度卻不及|細|準|準|→1(78%) →3(87%) →3(64%)|細準準準
2|Pre-rendering。|確|，|確|→1(81%) →3(88%) →3(71%)|確，，確
3|因此，Pre-render|比|實|，|→1(81%) →3(87%) →3(71%)|比實比，

## 248 train-s2101 

输入 南加州大學與噴氣推進實驗室（JPL）合作努力進行發明把液態烴 

原生 （液氧）轉換為電能的技術。 

语料原文 直接氧化，隨後創造了直接甲醇燃料電

### 8501 跨度 2 

合并 （（液）化和過程，以開發實現， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|（液|（|（|（|→1(79%) →3(51%) →3(52%)|（（
2|氧）|液|）|）|→1(79%) →3(46%) →2(52%)|液）
3|轉換|化|和|的|→1(79%) →3(50%) →3(50%)|化和
4|為電|過程|過程|，|→1(79%) →3(49%) →3(50%)|過程，
5|能的|以|開發|以|→1(79%) →3(51%) →3(53%)|以開發
6|技術。|實現|，|，|→1(79%) →3(49%) →2(50%)|實現，

### 8502 跨度 2 

合并 （（液)態的氣，體，和和 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|（液|（|作為|（|→1(60%) →3(76%) →3(77%)|（（
2|氧）|液|液|)|→1(60%) →3(75%) →3(77%)|液)
3|轉換|態|的|，|→1(60%) →3(77%) →3(78%)|態的
4|為電|氣|氣|，|→1(60%) →3(77%) →3(78%)|氣，
5|能的|體|體|，|→1(60%) →3(77%) →3(78%)|體，
6|技術。|和|氣|，|→1(60%) →3(77%) →3(78%)|和和

### 8501 跨度 4 

合并 （（（，））））和用。。 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|（液氧）|（|（|，|→1(84%) →3(69%) →3(58%)|（（（，
2|轉換為電|）|）|）|→1(85%) →3(70%) →2(49%)|））））
3|能的技術。|和|用|。|→1(85%) →3(70%) →3(59%)|和用。。

### 8502 跨度 4 

合并 （（（（）））））））） 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|（液氧）|（|（|（|→1(81%) →3(88%) →3(70%)|（（（（
2|轉換為電|）|）|）|→1(81%) →3(87%) →3(69%)|））））
3|能的技術。|）|）|）|→1(81%) →3(88%) →3(69%)|））））

## 249 train-s629 

输入 使用硝酸甘油片時，如到第3片 

原生 時，心率仍為110次/分 

语料原文 仍然無效，應速往急症室求醫

### 8501 跨度 2 

合并 時，出現，心，痛，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|時，|時|，|，|→1(79%) →3(51%) →2(52%)|時，
2|心率|出現|，|，|→1(79%) →3(48%) →2(55%)|出現，
3|仍為|心|，|，|→1(79%) →3(48%) →2(55%)|心，
4|11|痛|，|，|→1(79%) →3(49%) →3(49%)|痛，
5|0次|，|，|，|→1(79%) →3(50%) →3(51%)|，，
6|/分|，|，|，|→1(79%) →3(50%) →3(49%)|，，

### 8502 跨度 2 

合并 時時出現，心心慌的感，心， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|時，|時|時|，|→1(60%) →3(75%) →3(76%)|時時
2|心率|出現|出現|，|→1(59%) →3(75%) →3(75%)|出現，
3|仍為|心|心|，|→1(59%) →3(74%) →3(74%)|心心
4|11|慌|的|，|→1(59%) →3(75%) →3(76%)|慌的
5|0次|感|，|，|→1(60%) →3(77%) →3(77%)|感，
6|/分|心|心|，|→1(60%) →3(77%) →3(77%)|心，

### 8501 跨度 4 

合并 時時時，出現出現出現，心心，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|時，心率|時|時|，|→1(85%) →3(70%) →3(51%)|時時時，
2|仍為11|出現|出現|，|→1(83%) →3(69%) →2(53%)|出現出現出現，
3|0次/分|心|心|，|→1(81%) →3(67%) →3(50%)|心心，，

### 8502 跨度 4 

合并 時時時時，出現，，心心心， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|時，心率|時|時|時|→1(79%) →3(87%) →3(69%)|時時時時
2|仍為11|，|出現|，|→1(79%) →3(88%) →3(70%)|，出現，，
3|0次/分|心|心|，|→1(79%) →3(88%) →3(69%)|心心心，

## 250 train-s1159 

输入 杜蘭戈，又名杜蘭戈維多利亞，杜 

原生 蘭戈維多利亞·德·馬利（ 

语料原文 蘭戈城，為墨西哥中部杜蘭戈州的

### 8501 跨度 2 

合并 蘭，戈，是，1，1，1， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|蘭戈|蘭|蘭|，|→1(79%) →3(45%) →3(52%)|蘭，
2|維多|戈|，|，|→1(79%) →3(43%) →3(48%)|戈，
3|利亞|是|，|，|→1(79%) →3(45%) →2(51%)|是，
4|·德|1|，|，|→1(79%) →3(45%) →2(53%)|1，
5|·馬|1|，|，|→1(79%) →3(48%) →3(49%)|1，
6|利（|1|，|，|→1(79%) →3(50%) →3(49%)|1，

### 8502 跨度 2 

合并 蘭的戈，維，多，利，亞， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|蘭戈|蘭|蘭|，|→1(60%) →3(78%) →3(78%)|蘭的
2|維多|戈|戈|，|→1(60%) →3(78%) →3(78%)|戈，
3|利亞|維|維|，|→1(60%) →3(78%) →3(78%)|維，
4|·德|多|多|，|→1(60%) →3(78%) →3(78%)|多，
5|·馬|利|利|，|→1(60%) →3(78%) →3(78%)|利，
6|利（|亞|亞|，|→1(60%) →3(78%) →3(78%)|亞，

### 8501 跨度 4 

合并 蘭蘭蘭蘭，，，，是1，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|蘭戈維多|蘭|蘭|蘭|→1(86%) →3(65%) →3(50%)|蘭蘭蘭蘭
2|利亞·德|，|，|，|→1(86%) →3(65%) →3(50%)|，，，，
3|·馬利（|是|1|，|→1(86%) →3(69%) →2(51%)|是1，，

### 8502 跨度 4 

合并 蘭蘭蘭蘭，，，，1111 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|蘭戈維多|蘭|蘭|蘭|→1(81%) →3(88%) →3(71%)|蘭蘭蘭蘭
2|利亞·德|，|，|，|→1(81%) →3(88%) →3(72%)|，，，，
3|·馬利（|1|1|1|→1(81%) →3(88%) →3(71%)|1111

## 251 train-s2640 

输入 維基百科早期仍然只使用一台伺服器來支撐軟體架構，2004 

原生 年後才開始使用多台伺服器來支援。 

语料原文 年後將伺服器改使用分佈式的多層

### 8501 跨度 2 

合并 年，由，維，和，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|年後|年|開始|，|→1(79%) →3(52%) →2(50%)|年，
2|才開始|由|，|，|→1(79%) →3(49%) →2(55%)|由，
3|使用多|維|，|，|→1(79%) →3(49%) →2(52%)|維，
4|台伺服|和|，|，|→1(79%) →3(51%) →3(50%)|和，
5|器來|，|，|，|→1(79%) →3(52%) →3(52%)|，，
6|支援。|，|，|，|→1(79%) →3(52%) →3(50%)|，，

### 8502 跨度 2 

合并 年，由使用基基和的維，基基 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|年後|年|開始|，|→1(60%) →3(78%) →3(78%)|年，
2|才開始|由|維|，|→1(60%) →3(77%) →3(77%)|由使用
3|使用多|基|基|，|→1(60%) →3(78%) →3(78%)|基基
4|台伺服|和|百科|，|→1(60%) →3(77%) →3(77%)|和的
5|器來|維|維|，|→1(60%) →3(78%) →3(78%)|維，
6|支援。|基|基|，|→1(60%) →3(78%) →3(78%)|基基

### 8501 跨度 4 

合并 年199月月月月，，月， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|年後才開始|年|1|9|→1(86%) →3(70%) →2(52%)|年199
2|使用多台伺服|月|月|月|→1(86%) →3(71%) →2(52%)|月月月月
3|器來支援。|，|，|，|→1(86%) →3(70%) →2(55%)|，，月，

### 8502 跨度 4 

合并 年，55，5155555 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|年後才開始|年|，|5|→1(81%) →3(88%) →3(72%)|年，55
2|使用多台伺服|，|5|5|→1(81%) →3(88%) →3(71%)|，515
3|器來支援。|5|5|5|→1(81%) →3(88%) →3(71%)|5555

## 252 train-s633 

输入 速寫大多使用幾個符號表達一個詞語的意思， 

原生 這些符號表達的詞語意思可以是：↵ 

语料原文 同連筆字的用法相同，速寫追求

### 8501 跨度 2 

合并 這些如“：\，，，，，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|這些符|這些|這些|如|→1(79%) →3(50%) →2(55%)|這些如
2|號表|“|：|：|→1(79%) →3(52%) →3(53%)|“：
3|達的|\|，|，|→1(79%) →3(52%) →3(53%)|\，
4|詞語|，|，|，|→1(79%) →3(52%) →3(55%)|，，
5|意思可以|，|，|，|→1(79%) →3(52%) →3(54%)|，，
6|是：↵|，|，|，|→1(79%) →3(52%) →3(54%)|，，

### 8502 跨度 2 

合并 這些這些符符號的可以稱為為詞" 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|這些符|這些|這些|"|→1(60%) →3(78%) →3(78%)|這些這些
2|號表|符|符|"|→1(60%) →3(77%) →3(78%)|符符
3|達的|號|號|，|→1(60%) →3(78%) →3(78%)|號的
4|詞語|可以|稱|，|→1(60%) →3(78%) →3(78%)|可以稱
5|意思可以|為|為|，|→1(60%) →3(78%) →3(78%)|為為
6|是：↵|詞|詞|，|→1(60%) →3(78%) →3(78%)|詞"

### 8501 跨度 4 

合并 這些表這些這些符符符符號號號號 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|這些符號表|這些|表|這些|→1(85%) →3(68%) →2(53%)|這些表這些這些
2|達的詞語|符|符|符|→1(84%) →3(69%) →3(52%)|符符符符
3|意思可以是：↵|號|號|號|→1(85%) →3(70%) →2(50%)|號號號號

### 8502 跨度 4 

合并 這些這些這些這些符符符符號號號號 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|這些符號表|這些|這些|這些|→1(81%) →3(88%) →3(71%)|這些這些這些這些
2|達的詞語|符|符|符|→1(81%) →3(87%) →3(71%)|符符符符
3|意思可以是：↵|號|號|號|→1(81%) →3(88%) →3(71%)|號號號號

## 253 train-s233 

输入 自2002年到目前，小浪底 

原生 枢纽工程累计完成投资1000多亿元， 

语料原文 水庫已經進行了10次調水調沙

### 8501 跨度 2 

合并 枢纽水闸闸门门的闸门门开开 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|枢纽工程|枢纽|水|水|→1(73%) →3(35%) →3(39%)|枢纽水
2|累计完成|闸|闸|闸|→1(76%) →2(43%) →3(54%)|闸闸
3|投资1|门|门|门|→1(75%) →3(48%) →3(56%)|门门
4|00|的|闸|闸|→1(75%) →3(47%) →3(53%)|的闸
5|0多|门|门|门|→1(70%) →3(47%) →3(53%)|门门
6|亿元，|开|开|开|→1(75%) →3(49%) →3(54%)|开开

### 8502 跨度 2 

合并 枢纽枢纽工程工程已已累计完成1投资12 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|枢纽工程|枢纽|枢纽|枢纽|→1(60%) →3(59%) →3(73%)|枢纽枢纽
2|累计完成|工程|工程|工程|→1(60%) →3(60%) →3(73%)|工程工程
3|投资1|已|累计|已|→1(60%) →3(64%) →3(74%)|已已
4|00|累计|累计|1|→1(60%) →3(66%) →3(72%)|累计完成
5|0多|1|投资|1|→1(60%) →3(68%) →3(76%)|1投资
6|亿元，|1|，|␠|→1(60%) →3(75%) →3(77%)|12

### 8501 跨度 4 

合并 枢纽水水水位位位位位，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|枢纽工程累计完成|枢纽|水|水|→1(72%) →3(67%) →2(40%)|枢纽水水水
2|投资100|位|位|位|→1(82%) →3(69%) →3(49%)|位位位位
3|0多亿元，|位|，|，|→1(83%) →3(70%) →3(57%)|位，，，

### 8502 跨度 4 

合并 枢纽水水水位位位闸位位，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|枢纽工程累计完成|枢纽|水|水|→1(77%) →1(37%) →3(49%)|枢纽水水水
2|投资100|位|位|闸|→1(78%) →3(79%) →3(67%)|位位位闸
3|0多亿元，|位|位|，|→1(80%) →3(83%) →3(66%)|位位，，

## 254 train-s2080 

输入 截至2009年，根據中國大陸權威調研機構艾瑞諮詢發布的2009年第二季中國搜索引擎請求量監測數據，百度也是中國大陸最大的搜索引擎（因為2012年 

原生 百度的搜索量已經突破1000億次 

语料原文 8月360搜索在中國大陸上線，

### 8501 跨度 2 

合并 百度，百度的搜索，排名，排名，和， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|百度的|百度|，|，|→1(79%) →3(49%) →2(62%)|百度，
2|搜索量|百度|的|的|→1(79%) →3(47%) →2(61%)|百度的
3|已經突破|搜索|，|，|→1(79%) →3(49%) →2(54%)|搜索，
4|10|排名|，|，|→1(79%) →3(47%) →2(57%)|排名，
5|00|排名|，|，|→1(79%) →3(50%) →2(51%)|排名，
6|億次|和|，|，|→1(79%) →3(51%) →3(50%)|和，

### 8502 跨度 2 

合并 百度，搜索搜索排名的和總排名排名排名總 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|百度的|百度|百度|，|→1(60%) →3(77%) →3(77%)|百度，
2|搜索量|搜索|搜索|，|→1(60%) →3(77%) →3(77%)|搜索搜索
3|已經突破|排名|排名|，|→1(60%) →3(77%) →3(77%)|排名的
4|10|和|總|，|→1(60%) →3(77%) →3(77%)|和總
5|00|排名|搜索|，|→1(59%) →3(76%) →3(76%)|排名排名
6|億次|排名|總|，|→1(60%) →3(76%) →3(77%)|排名總

### 8501 跨度 4 

合并 百度百度百度，成為，搜索，中國，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|百度的搜索量|百度|百度|，|→1(85%) →3(70%) →2(61%)|百度百度百度，
2|已經突破10|成為|，|，|→1(85%) →3(69%) →2(55%)|成為，搜索，
3|00億次|中國|，|，|→1(85%) →3(70%) →2(51%)|中國，，，

### 8502 跨度 4 

合并 百度百度百度百度搜索搜索搜索搜索量量量量 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|百度的搜索量|百度|百度|百度|→1(81%) →3(88%) →3(70%)|百度百度百度百度
2|已經突破10|搜索|搜索|搜索|→1(80%) →3(87%) →3(67%)|搜索搜索搜索搜索
3|00億次|量|量|量|→1(79%) →3(87%) →3(70%)|量量量量

## 255 train-s236 

输入 原來威廉當初是為了擺脫家族的束縛而隱姓埋名四處流浪，而他也是甜甜童年所 

原生 愛的歌手，所以這首歌的創作過程， 

语料原文 見真正的「山丘王子」，卻因為安東

### 8501 跨度 2 

合并 愛，他他愛，他他愛愛他他 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|愛的|愛|，|，|→1(79%) →3(47%) →3(51%)|愛，
2|歌手，|他|他|，|→1(79%) →3(44%) →2(59%)|他他
3|所以這|愛|，|，|→1(79%) →3(44%) →2(55%)|愛，
4|首歌|他|他|，|→1(79%) →3(47%) →2(56%)|他他
5|的創作|愛|愛|，|→1(79%) →3(49%) →3(50%)|愛愛
6|過程，|他|他|他|→1(79%) →3(49%) →2(50%)|他他

### 8502 跨度 2 

合并 愛，過過的最經歷，過，的許多 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|愛的|愛|經歷|，|→1(59%) →3(77%) →3(77%)|愛，
2|歌手，|過|過|，|→1(60%) →3(77%) →3(77%)|過過
3|所以這|的|許多|，|→1(60%) →3(77%) →3(77%)|的最
4|首歌|經歷|經歷|，|→1(60%) →3(77%) →3(77%)|經歷，
5|的創作|過|過|，|→1(60%) →3(77%) →3(77%)|過，
6|過程，|的|許多|，|→1(60%) →3(77%) →3(78%)|的許多

### 8501 跨度 4 

合并 愛，。。在在在，這，，， 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|愛的歌手，|愛|，|。|→1(84%) →3(65%) →3(51%)|愛，。。
2|所以這首歌|在|在|，|→1(86%) →3(67%) →2(53%)|在在在，
3|的創作過程，|這|，|，|→1(85%) →3(68%) →2(50%)|這，，，

### 8502 跨度 4 

合并 愛，，愛到愛在在人與的在 

Z|原生同段|行一|行二|行三|各行最强指向（概率）|并行转译
---|---|---|---|---|---|---
1|愛的歌手，|愛|，|愛|→1(76%) →3(87%) →3(64%)|愛，，愛
2|所以這首歌|到|愛|在|→1(80%) →3(88%) →3(71%)|到愛在在
3|的創作過程，|人|與|在|→1(81%) →3(88%) →3(71%)|人與的在
