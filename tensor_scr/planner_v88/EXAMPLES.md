# v88 逐块转译

␠ 表示空格，↵ 表示换行。单个词片可能产生残缺字节，按整段合并为准。每行最后四个编号是四行 P 各自权重最大的块内目标，非语义标签。

## 0 GUM_speech_remarks-4 

输入 When he became chairman of this city committee, there were 300,000 more Republicans registered in the city of Philadelphia 

原生 ␠than␠Democrats.␠After␠he␠became␠chairman,␠the␠number␠of␠Republicans 

原文 ␠than␠Democrats,␠and␠it␠is␠a␠source␠of␠satisfaction␠to␠me

### A8801 ␠than␠than␠than␠than␠than␠city␠registered␠registered␠registered␠in␠of␠registered 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠than|␠than|␠than|1 1 1 1
2|␠he␠became␠chairman,|␠than|␠city|␠registered|␠registered|1 1 1 1
3|␠the␠number␠of␠Republicans|␠registered|␠in|␠of|␠registered|1 1 1 1

### A8802 ␠than␠than␠the␠of␠Democrats␠Democrats␠in␠of␠Philadelphia␠Philadelphia.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠than|␠the|␠of|1 1 1 1
2|␠he␠became␠chairman,|␠Democrats|␠Democrats|␠in|␠of|1 1 1 1
3|␠the␠number␠of␠Republicans|␠Philadelphia|␠Philadelphia|.|.|1 1 1 1

### B8801 ,␠the␠said␠the␠New␠of.␠the␠New␠the␠had␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|,|␠the|␠said|␠the|2 2 2 2
2|␠he␠became␠chairman,|␠New|␠of|.|␠the|1 2 2 2
3|␠the␠number␠of␠Republicans|␠New|␠the|␠had|␠the|1 2 2 2

 cut ,␠for␠saided · ,,.↵ed · ,␠had␠saided

### B8802 ␠than␠The␠than␠than␠in␠The␠the␠there␠were␠The␠the␠there 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠The|␠than|␠than|1 1 1 1
2|␠he␠became␠chairman,|␠in|␠The|␠the|␠there|1 1 1 1
3|␠the␠number␠of␠Republicans|␠were|␠The|␠the|␠there|1 1 1 1

 cut ␠than.␠than. · ␠There␠of␠was␠was · .␠of..

### C8801 ␠than␠than␠than␠than␠than␠there,␠the␠number␠number␠of␠number 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠than|␠than|␠than|1 1 1 1
2|␠he␠became␠chairman,|␠than|␠there|,|␠the|1 1 1 1
3|␠the␠number␠of␠Republicans|␠number|␠number|␠of|␠number|1 1 1 1

 offplan ␠than␠the␠than␠the · ␠number␠city␠committee␠The · ␠number␠number␠had␠the

 swap ␠than␠than␠than␠than · ␠than␠there,␠the · ␠number␠number␠of␠number

 cut ␠than.␠than. · ␠There... · ␠Republicans...

### C8802 ␠than␠thaning,␠and␠theers,␠who␠registereded, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠than|ing|,|1 1 1 1
2|␠he␠became␠chairman,|␠and|␠the|ers|,|4 1 1 1
3|␠the␠number␠of␠Republicans|␠who|␠registered|ed|,|4 1 1 1

 offplan ␠than␠Theing, · ␠who␠the␠the. · ␠If␠was␠.

 swap ␠than␠thaning, · ␠and␠theers, · ␠who␠registereders,

 cut ␠than␠thaners, · ␠and.ing, · ␠the␠wasing,

### D8801 ␠than␠the␠␠than␠in␠one␠The␠registered␠Republicans␠in␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠the|␠|␠than|2 2 2 2
2|␠he␠became␠chairman,|␠in|␠one|␠The|␠registered|2 2 2 2
3|␠the␠number␠of␠Republicans|␠Republicans|␠in|␠the|␠of|2 2 2 2

 cut ␠than␠than␠than␠than · ␠than␠registered.. · ␠␠was,,

### D8802 ␠than␠the␠than␠30␠registered␠the␠city␠in␠committee␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠the|␠than|␠|1 1 1 1
2|␠he␠became␠chairman,|3|0|␠registered|␠the|1 1 1 1
3|␠the␠number␠of␠Republicans|␠city|␠in|␠committee|␠in|3 1 1 1

 cut ␠than␠than␠than␠be · ␠in,␠of␠be · ␠in..␠be

### E8801 ␠than␠than,␠the␠city␠had.␠city.␠committee.␠had 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠than|,|␠the|2 2 1 2
2|␠he␠became␠chairman,|␠city|␠had|.|␠city|2 2 1 2
3|␠the␠number␠of␠Republicans|.|␠committee|.|␠had|2 2 1 2

 offplan ␠than␠than,, · ␠and␠was,␠the · ␠city,,␠of

 swap ␠than␠than,␠the · ␠city␠had,␠had · ..,,

 cut ␠than.他␠ · ␠became␠was␠␠was · ..␠␠chairman

### E8802 ␠than␠Pennsylvania␠than␠be␠had␠city␠Philadelphia␠registered␠by␠fewer␠to␠Republicans 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠Democrats.␠After|␠than|␠Pennsylvania|␠than|␠be|4 4 4 4
2|␠he␠became␠chairman,|␠had|␠city|␠Philadelphia|␠registered|4 4 4 4
3|␠the␠number␠of␠Republicans|␠by|␠fewer|␠to|␠Republicans|4 4 4 4

 offplan ␠than␠had␠to␠than · ␠there␠Republicans␠registered␠registered · ␠in␠Philadelphia␠to␠Democrats

 swap ␠than␠Philadelphia␠to␠than · ␠the␠had␠voters␠Republicans · ␠registered␠Philadelphia␠to␠voted

 cut ␠than�heachusetts · .elowy␠registered · ␠Republicans�␠himachusetts

## 96 train-s385 

输入 其間，1927年4月5日， 

原生 中國人民革命軍第三軍第一師第二旅第二營 

原文 巴英額獲授將軍府愙威將

### A8801 中國在的、，在的、在、的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|在|的|、|1 1 1 1
2|第三軍第一師|，|在|的|、|1 1 1 1
3|第二旅第二營|在|、|的|、|1 1 1 1

### A8802 中國“在在”的在國軍軍，軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|“|在|在|1 1 1 1
2|第三軍第一師|”|的|在|國|1 1 1 1
3|第二旅第二營|軍|軍|，|軍|1 1 1 1

### B8801 蘇在的␠、␠␠␠逝世␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|蘇|在|的|␠|2 2 2 2
2|第三軍第一師|、|␠|␠|␠|2 2 2 2
3|第二旅第二營|逝世|␠|的|␠|2 2 2 2

 cut 蘇en␠ande · 的␠在e · 的␠的的

### B8802 中國，（（）的））在，（（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|，|（|（|1 1 1 1
2|第三軍第一師|）|的|）|）|1 1 1 1
3|第二旅第二營|在|，|（|（|1 1 1 1

 cut 中國山の（ · 山））） · 在，（（

### C8801 中國中共中央社␠会的，␠1，，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|中共中央|社|␠|2 1 1 1
2|第三軍第一師|会|的|，|␠|2 1 1 1
3|第二旅第二營|1|，|，|␠|2 1 1 1

 offplan 中國中共中央車␠ · 事人民車␠ · 事人民車␠

 swap 中國中共中央社␠ · 会的，␠ · 1中国，␠

 cut 中國、␠the， · 中國，␠the， · 中國，␠the，

### C8802 中國在1，中國，11，，11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|在|1|，|1 1 1 1
2|第三軍第一師|中國|，|1|1|1 1 1 1
3|第二旅第二營|，|，|1|1|1 1 1 1

 offplan 中國在的中國 · ，（戰上 · ，，，1

 swap 中國在中國的 · 北，，， · ，，11

 cut 中國在1. · 大，1. · 大，軍.

### D8801 蘇在開為革命時開為革命革命開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|蘇|在|開|為|3 2 2 3
2|第三軍第一師|革命|時|開|為|3 2 2 3
3|第二旅第二營|革命|革命|開|為|3 3 2 3

 cut 蘇在開e · 的ao開為 · 革命國開為

### D8802 中國在中國，中國，一個，中國，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|在|中國|，|4 1 1 1
2|第三軍第一師|中國|，|一個|，|4 1 1 1
3|第二旅第二營|中國|，|，|，|3 1 1 1

 cut 中國達間， · 國，，， · 在，，，

### E8801 國上海國國軍政府，國軍政府，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|國|上海|國|國|1 1 1 1
2|第三軍第一師|軍|政府|，|國|2 1 1 1
3|第二旅第二營|軍|政府|，|國|1 1 1 1

 offplan 國人，於 · 國東，國 · 人，，國

 swap 國上海國國 · 軍政府，國 · 軍政府，國

 cut 中國␠N國於 · 國␠�國國 · 民␠國國

### E8802 中國2毛泽东中国共产党共的的成立在，中国 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國人民革命軍|中國|2|毛泽东|中国|4 4 4 4
2|第三軍第一師|共产党|共|的|的|4 4 4 4
3|第二旅第二營|成立|在|，|中国|4 4 4 4

 offplan 中國3毛泽东毛泽东 · 於在的， · 以1会议上，

 swap 中國2毛泽东毛泽东 · 共产党�的的 · 成立李，革命

 cut 中國�oan · 軍�oan · 軍�oan

## 1 GUM_voyage_thailand-13 

输入 If somebody makes a wai to you, a slight bow alone is more than sufficient for ordinary occasions 

原生 .␠But␠if␠you␠are␠in␠a␠situation␠where␠you␠are␠in 

原文 ,␠and␠for␠business,␠most␠Thais␠will␠shake␠hands␠with

### A8801 .␠you␠occasions␠to␠a␠you␠a␠to␠a␠you␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|␠you|␠occasions|␠to|1 1 1 1
2|␠are␠in␠a␠situation|␠a|␠you|␠a|␠to|1 1 1 1
3|␠where␠you␠are␠in|␠a|␠you|␠of|␠to|1 1 1 1

### A8802 .␠but,␠a␠w␠w␠a␠of␠a␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|␠but|,|␠a|1 1 1 1
2|␠are␠in␠a␠situation|␠w|␠w|␠a|␠of|1 1 1 1
3|␠where␠you␠are␠in|␠a|␠a|␠a|␠is|1 1 1 1

### B8801 ,␠I.␠the␠w␠I␠to␠not␠be,␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|,|␠I|.|␠the|2 2 2 2
2|␠are␠in␠a␠situation|␠w|␠I|␠to|␠not|2 2 2 2
3|␠where␠you␠are␠in|␠be|,|␠to|␠the|2 2 2 2

 cut ,,↵↵ing · ␠the,␠saided · ,,␠saided

### B8802 ..␠a␠to␠make␠bow␠a␠is␠to␠a␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|.|␠a|␠to|4 4 1 1
2|␠are␠in␠a␠situation|␠make|␠bow|␠a|␠is|4 1 4 1
3|␠where␠you␠are␠in|␠to|␠a|␠a|␠to|4 4 4 1

 cut .␠of.. · ␠A␠of␠is␠is · ␠more␠of␠for.

### C8801 .␠You,␠and,␠world,␠you..,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|␠You|,|␠and|1 1 1 1
2|␠are␠in␠a␠situation|,|␠world|,|␠you|1 1 1 1
3|␠where␠you␠are␠in|.|.|,|␠you|1 1 1 1

 offplan .␠You,. · ␠,,, · .↵↵␠you,,

 swap .␠You,␠and · ,␠world,␠you · ..,␠you

 cut .␠you,. · ␠,,, · ␠,,,

### C8802 .␠The␠and,␠however␠a␠and,␠is␠are␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|␠The|␠and|,|1 4 1 1
2|␠are␠in␠a␠situation|␠however|␠a|␠and|,|4 4 4 1
3|␠where␠you␠are␠in|␠is|␠are|␠the|,|4 4 4 1

 offplan .␠The␠and. · ␠The␠is␠is. · ␠The␠The␠the.

 swap .␠The␠and, · ␠in␠aed, · ␠is␠is␠the,

 cut ..ing, · ␠a,ing, · ␠the,ing,

### D8801 .␠The␠␠and␠␠not␠the␠is␠a␠a,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|␠The|␠|␠and|2 2 2 2
2|␠are␠in␠a␠situation|␠|␠not|␠the|␠is|2 2 2 2
3|␠where␠you␠are␠in|␠a|␠a|,|␠and|2 2 2 2

 cut .,,, · .,,,, · ,↵↵,,,

### D8802 ...␠to␠which␠a␠a,␠a␠is␠bow␠bow 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|.|.|␠to|1 1 1 1
2|␠are␠in␠a␠situation|␠which|␠a|␠a|,|1 1 1 1
3|␠where␠you␠are␠in|␠a|␠is|␠bow|␠bow|1 1 1 1

 cut .,.␠be · ␠a↵↵'s␠make · ↵↵↵↵↵↵␠be

### E8801 ,␠to交际,␠to␠is宾,␠to␠to宾, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|,|␠to|交际|,|2 2 1 2
2|␠are␠in␠a␠situation|␠to|␠is|宾|,|2 2 1 2
3|␠where␠you␠are␠in|␠to|␠to|宾|,|2 2 1 2

 offplan ,␠they.↵↵␠ · ␠␠a.↵↵␠ · ␠a␠is↵↵␠

 swap ,␠to你, · ␠a␠is你, · ␠is␠is你,

 cut ,ai義␠ · 1ai武, · ␠butai武,

### E8802 .␠you␠to␠be␠a␠polite␠to␠be␠ayou␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠if␠you|.|␠you|␠to|␠be|4 4 4 4
2|␠are␠in␠a␠situation|␠a|␠polite|␠to|␠be|4 4 4 4
3|␠where␠you␠are␠in|␠a|you|␠to|␠be|4 4 4 4

 offplan ␠such你␠to␠be · ␠a。␠to␠be · ␠a。␠to␠be

 swap ␠suchyou␠to␠be · ␠ayou␠to␠be · ␠ayou␠to␠be

 cut ␠suchyou␠to␠be · ␠a��␠to␠be · ␠ayou␠to␠be

## 2 GUM_academic_theropod-3 

输入 The posterior displacement of the CoM produced a more vertically oriented femur during standing (femur in experimental animals was 

原生 ␠placed␠in␠a␠vertical␠position).␠The␠posterior␠displacement␠of␠the␠Co 

原文 ␠40%␠more␠vertical␠than␠control␠subjects),␠and␠increased

### A8801 ␠placed␠shorter␠of␠of␠the␠during␠during␠during␠standing␠standing␠standing␠standing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|␠shorter|␠of|␠of|2 1 1 1
2|␠position).␠The␠posterior|␠the|␠during|␠during|␠during|1 1 1 1
3|␠displacement␠of␠the␠Co|␠standing|␠standing|␠standing|␠standing|1 1 1 1

### A8802 ␠placed␠ly␠of␠the␠the␠the␠of␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|␠|ly|␠of|3 1 1 1
2|␠position).␠The␠posterior|␠the|␠the|␠the|␠of|1 1 1 1
3|␠displacement␠of␠the␠Co|␠the|␠the|␠the|␠of|1 1 1 1

### B8801 ␠,).␠the␠␠of␠of␠of␠the␠was␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠|,|).|␠the|2 2 2 2
2|␠position).␠The␠posterior|␠|␠of|␠of|␠of|1 1 2 2
3|␠displacement␠of␠the␠Co|␠the|␠was|␠|␠the|2 2 2 2

 cut ␠,).ated · ,,␠ed · ,,␠ical

### B8802 ␠placed␠rotated␠a␠and␠the␠of␠the␠was␠placed␠the␠the␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|␠rotated|␠a|␠and|4 4 1 1
2|␠position).␠The␠posterior|␠the|␠of|␠the|␠was|4 1 1 1
3|␠displacement␠of␠the␠Co|␠placed|␠the|␠the|␠was|4 4 1 1

 cut ␠placed-shaped型u · -shaped␠in␠inu · )␠of␠during.

### C8801 ␠placed␠rotated).␠the␠fem␠fem␠of␠the␠experimental␠the␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|␠rotated|).|␠the|1 1 1 1
2|␠position).␠The␠posterior|␠fem|␠fem|␠of|␠the|1 1 1 1
3|␠displacement␠of␠the␠Co|␠experimental|␠the|␠was|␠the|1 1 1 1

 offplan ␠placed))., · ␠can,,, · ,↵↵,,,

 swap ␠placed␠rotated).␠the · ␠posterior␠fem␠of␠the · ␠experimental␠fem␠was␠the

 cut ␠placed)␠the. · ␠The␠of␠of. · ␠The.␠of.

### C8802 ␠placed1ed,␠and␠theed,␠and␠wereed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|1|ed|,|4 1 1 1
2|␠position).␠The␠posterior|␠and|␠the|ed|,|4 4 1 1
3|␠displacement␠of␠the␠Co|␠and|␠were|ed|,|4 1 1 1

 offplan ␠placed1ed, · ␠and␠the1, · 111,

 swap ␠placed1ed, · ␠and1ed, · ␠and␠theed,

 cut ␠placedizeded) · ␠in)ed, · ␠and␠ining,

### D8801 ␠␠the␠␠and␠␠were␠of␠␠and␠the.␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠|␠the|␠|␠and|2 2 2 2
2|␠position).␠The␠posterior|␠|␠were|␠of|␠|2 2 2 2
3|␠displacement␠of␠the␠Co|␠and|␠the|.|␠|2 2 2 2

 cut ␠)), · ␠and␠the,, · ␠and,,,

### D8802 ␠placed␠The))␠than␠theally␠the␠experimental␠position␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|␠The|)|)|1 1 1 1
2|␠position).␠The␠posterior|␠than|␠the|ally|␠the|1 1 1 1
3|␠displacement␠of␠the␠Co|␠experimental|␠position|␠was|␠the|1 1 1 1

 cut ␠placed)ulatedu · .的␠during␠be · ↵↵␠duringulation␠be

### E8801 ␠-like␠placed␠rotated␠␠by位␠by␠,)., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠|-like|␠placed|␠rotated|2 2 1 2
2|␠position).␠The␠posterior|␠|␠by|位|␠by|2 2 1 2
3|␠displacement␠of␠the␠Co|␠|,|).|,|2 2 1 2

 offplan ␠1).␠ · 1␠was,␠the · ␠more␠the␠was␠of

 swap ␠placed-like).␠displaced · ␠the␠toCo␠by · ␠␠to␠the␠the

 cut ␠)義ed · ,,動, · ␠the,␠the␠the

### E8802 ␠placed␠lower␠to␠be␠axis0␠to).␠The0␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠placed␠in␠a␠vertical|␠placed|␠lower|␠to|␠be|4 4 4 4
2|␠position).␠The␠posterior|␠axis|0|␠to|).|4 1 4 1
3|␠displacement␠of␠the␠Co|␠The|0|␠to|␠be|4 4 4 4

 offplan ␠placed␠lower␠to␠longer · ␠axis0␠to). · ␠comparedFig␠to␠showed

 swap ␠placed␠lower␠to␠shorter · ␠axis1␠to␠than · ␠compared␠lower␠to␠standing

 cut ␠placed）␠to␠be · ␠more）␠to␠be · ␠more）␠to␠be

## 3 GUM_voyage_cuba-13 

输入 Please note that if departing from Europe (this may apply to other 

原生 ␠countries␠as␠well),␠you␠will␠need␠to␠check␠the␠specific␠requirements 

原文 ␠countries),␠you␠will␠require␠to␠have␠the␠visa␠before␠boarding␠the

### A8801 ␠countries␠countries␠countries␠countries␠countries␠you␠of),␠you␠you␠of␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|␠countries|␠countries|1 1 1 1
2|␠you␠will␠need␠to|␠countries|␠you|␠of|),|1 1 1 1
3|␠check␠the␠specific␠requirements|␠you|␠you|␠of|␠you|2 1 1 1

### A8802 ␠countries␠countries,␠of␠course␠you␠you␠of␠course␠you␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|,|␠of|1 1 1 1
2|␠you␠will␠need␠to|␠course|␠you|␠you|␠of|1 1 1 1
3|␠check␠the␠specific␠requirements|␠course|␠you|␠the|␠of|1 1 1 1

### B8801 ␠countries␠countries␠countries␠countries,,),␠you␠will␠not␠need␠not 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|␠countries|␠countries|1 2 2 2
2|␠you␠will␠need␠to|,|,|),|␠you|2 2 2 2
3|␠check␠the␠specific␠requirements|␠will|␠not|␠need|␠not|2 2 2 2

 cut ␠countriesland␠countriesions · ,,)␠the · ,land␠theions

### B8802 ␠countries␠countries␠countries␠countries),,␠the␠and␠the␠a␠the␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|␠countries|␠countries|1 1 1 1
2|␠you␠will␠need␠to|),|,|␠the|␠and|4 1 1 1
3|␠check␠the␠specific␠requirements|␠the|␠a|␠the|␠will|1 1 1 1

 cut ␠countries␠levels,i · ␠please␠is␠is␠is · ␠is␠is␠is␠is

### C8801 ␠countries␠countries␠countries␠and␠other␠you),␠the␠travel␠you␠time␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|␠countries|␠and|1 1 1 1
2|␠you␠will␠need␠to|␠other|␠you|),|␠the|1 1 1 1
3|␠check␠the␠specific␠requirements|␠travel|␠you|␠time|␠you|1 1 1 1

 offplan ␠countries␠countries␠countries␠countries · )␠you,␠you · ␠will␠likely,,

 swap ␠countries␠countries␠countries␠and · ␠other␠you),␠the · ␠travel␠you␠time␠you

 cut ␠countries␠countries␠countries, · ␠too)␠the, · ␠you,,,

### C8802 ␠countries),ers␠countries,␠you,,␠and␠you␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|),|ers|␠countries|4 1 1 1
2|␠you␠will␠need␠to|,|␠you|,|,|4 1 1 1
3|␠check␠the␠specific␠requirements|␠and|␠you|␠and|,|4 1 1 1

 offplan ␠countries),␠countries␠countries · ,␠you␠and, · ␠and␠you␠and,

 swap ␠countries␠destinationsers␠countries · ),),),, · ),␠you␠you,

 cut ␠countries␠countriesers, · ␠tooersers, · ␠etcersers,

### D8801 ␠countries␠countries,␠and␠in␠countries,␠and␠in␠the␠not␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|,|␠and|2 2 2 2
2|␠you␠will␠need␠to|␠in|␠countries|,|␠and|2 2 2 2
3|␠check␠the␠specific␠requirements|␠in|␠the|␠not|␠and|2 2 2 2

 cut ␠countries␠countries,, · ␠and,,, · ␠and,,,

### D8802 ␠countries␠countries␠countries␠countries),␠then),␠you␠will,␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|␠countries|␠countries|1 1 1 1
2|␠you␠will␠need␠to|),|␠then|),|␠you|1 1 1 1
3|␠check␠the␠specific␠requirements|␠will|,|␠the|,|1 1 1 1

 cut ␠countriess␠countries, · ␠too,␠the␠be · ␠ist␠willi

### E8801 ,),国,␠the␠will国,␠the,国, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|,|),|国|,|2 2 1 2
2|␠you␠will␠need␠to|␠the|␠will|国|,|2 2 1 2
3|␠check␠the␠specific␠requirements|␠the|,|国|,|2 2 1 2

 offplan ,␠countries␠countries, · ␠as␠is),, · ␠the␠the␠will␠

 swap ,),国, · ␠the␠will国, · ␠the,国,

 cut ␠countriesé國, · ␠too)國␠the · ,)國,

### E8802 ␠countries␠countries␠countries␠countries␠countriesyou␠to␠be␠awareyou␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠countries␠as␠well),|␠countries|␠countries|␠countries|␠countries|4 1 1 1
2|␠you␠will␠need␠to|␠countries|you|␠to|␠be|4 4 4 1
3|␠check␠the␠specific␠requirements|␠aware|you|␠to|␠be|4 4 4 1

 offplan ␠countries国家␠countries␠countries · ),您␠to␠countries · ␠other您␠to␠be

 swap ␠countries美国␠countries␠countries · ),you␠to␠be · ␠awareyour␠to␠be

 cut ␠countries�␠countriesernational · ␠borders）␠to␠be · ␠a�e␠be

## 4 GUM_news_questionnaire-24 

输入 The Guardian cited examples of complicated questions with over fifty words, including: "Were you subject to human trafficking (the recruitment, transportation, transfer, harbouring or receipt of people through force, fraud 

原生 ,␠coercion␠or␠abuse)?"↵The␠Guardian␠also␠cited␠examples␠of 

原文 ␠or␠deception,␠with␠the␠aim␠of␠exploiting␠them␠for␠profit)

### A8801 ␠or␠or␠or␠or␠or␠or␠of)"␠and␠"␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|␠or|␠or|␠or|␠or|1 1 1 1
2|)?"↵The␠Guardian|␠or|␠or|␠of|)"|1 1 1 1
3|␠also␠cited␠examples␠of|␠and|␠"|␠of|␠to|1 1 1 1

### A8802 ␠or␠or,␠of␠course␠the␠any,␠of␠and␠"␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|␠or|␠or|,|␠of|1 1 1 1
2|)?"↵The␠Guardian|␠course|␠the|␠any|,|1 1 1 1
3|␠also␠cited␠examples␠of|␠of|␠and|␠"|␠of|3 1 1 1

### B8801 ,␠the,␠or␠coercion,␠of␠the,,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|␠the|,|␠or|2 2 2 2
2|)?"↵The␠Guardian|␠coercion|,|␠of|␠the|2 2 2 2
3|␠also␠cited␠examples␠of|,|,|,|␠the|2 2 2 2

 cut ,,,␠or · ␠coercion,␠(y · ),)ed

### B8802 ,,␠the␠or␠coercion␠of␠a␠is)␠of␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|,|␠the|␠or|4 4 1 1
2|)?"↵The␠Guardian|␠coercion|␠of|␠a|␠is|4 1 1 1
3|␠also␠cited␠examples␠of|)|␠of|␠a|␠is|4 1 1 1

 cut ␠or,". · ␠The␠of␠was␠was · ␠used␠of␠was.

### C8801 ,,,␠and␠coercion␠of."␠and␠"␠"␠"␠" 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|,|,|␠and|2 1 1 1
2|)?"↵The␠Guardian|␠coercion|␠of|."|␠and|4 1 1 1
3|␠also␠cited␠examples␠of|␠"|␠"|␠"|␠"|1 1 1 1

 offplan ,␠or,, · ␠coercion,,, · ␠or,,,

 swap ,,,␠and · ␠coercion␠of."␠and · ␠"␠".␠"

 cut ,,,, · ␠or,,, · ␠or,,,

### C8802 ,␠or␠or,␠coercion,␠or,␠abuse␠ofment, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|␠or|␠or|,|1 1 1 1
2|)?"↵The␠Guardian|␠coercion|,|␠or|,|4 1 1 1
3|␠also␠cited␠examples␠of|␠abuse|␠of|ment|,|4 1 1 1

 offplan ,␠coercion␠or, · ␠in,␠by, · ␠or,␠of,

 swap ,␠or␠or, · ␠coercion,␠or, · ␠abuse,ment,

 cut ,,ing, · ␠or,ing, · ␠or,ing,

### D8801 ,␠or␠or␠or␠coercion."␠or␠is␠a␠you␠(␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|␠or|␠or|␠or|2 2 2 2
2|)?"↵The␠Guardian|␠coercion|."|␠or|␠is|2 2 2 2
3|␠also␠cited␠examples␠of|␠a|␠you|␠(|␠is|2 2 2 2

 cut ,,,, · ␠or,,, · ␠or,,,

### D8802 ,␠the␠or,␠abuse,,␠the␠exploitation,␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|␠the|␠or|,|1 1 1 1
2|)?"↵The␠Guardian|␠abuse|,|,|␠the|1 1 1 1
3|␠also␠cited␠examples␠of|␠exploitation|,|␠of|,|1 1 1 1

 cut ,,ity, · ␠or,ity, · ␠or"ity␠you

### E8801 ,,,,␠or,,,␠or,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|,|,|,|,|2 2 2 2
2|)?"↵The␠Guardian|␠or|,|,|,|2 2 2 2
3|␠also␠cited␠examples␠of|␠or|,|,|,|2 2 2 2

 offplan ,,␠illegal, · ␠or␠is␠trafficking, · ␠or?""?,

 swap ,,犯罪, · ␠or,,, · ,,,,

 cut ,,害, · ␠or,害, · ␠or"?害,

### E8802 ␠or␠coercion␠to␠coercion␠by)”␠to)?␠Ayou␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠coercion␠or␠abuse|␠or|␠coercion|␠to|␠coercion|4 4 4 1
2|)?"↵The␠Guardian|␠by|)”|␠to|)?|4 4 4 4
3|␠also␠cited␠examples␠of|␠A|you|␠to|␠be|4 4 4 4

 offplan ␠or␠coercion␠to␠or · ␠by从事␠to␠be · ␠a)”)?)?

 swap ␠or␠coercion␠to␠coercion · ␠by)”␠to)? · ␠A␠The␠to␠be

 cut ␠orriminal␠to␠be · ␠aased␠to␠be · ␠a、␠to␠be

## 5 GUM_academic_theropod-2 

输入 We have shown that the addition of an artificial tail during ontogeny can produce postural and locomotory changes in 

原生 ␠the␠developing␠chick.␠We␠have␠also␠shown␠that␠the␠tail␠is 

原文 ␠chickens,␠consistent␠with␠the␠posture␠and␠kinematics␠inferred␠for␠non

### A8801 ␠the␠the␠of␠that␠tail␠body␠and␠during␠development␠development␠of␠development 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠the|␠of|␠that|1 1 1 1
2|␠We␠have␠also␠shown|␠tail|␠body|␠and|␠during|1 1 1 1
3|␠that␠the␠tail␠is|␠development|␠development|␠of|␠development|1 1 1 1

### A8802 ␠the␠␠the␠of␠the␠.␠of␠the␠,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠|␠the|␠of|4 1 1 1
2|␠We␠have␠also␠shown|␠the|␠|.|␠of|1 1 1 1
3|␠that␠the␠tail␠is|␠the|␠|,|␠of|1 1 1 1

### B8801 ␠the␠verte.␠animals,␠and␠(␠the␠tail␠of)␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠verte|.|␠animals|1 1 1 1
2|␠We␠have␠also␠shown|,|␠and|␠(|␠the|2 2 2 2
3|␠that␠the␠tail␠is|␠tail|␠of|)|␠the|2 2 2 2

 cut ␠the,␠(a · ),ianus · ,,␠(us

### B8802 ␠the␠verte␠a␠that␠are␠the␠a␠is.␠of␠a␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠verte|␠a|␠that|4 4 1 1
2|␠We␠have␠also␠shown|␠are|␠the|␠a|␠is|1 4 1 1
3|␠that␠the␠tail␠is|.|␠of|␠a|␠and|4 1 1 1

 cut ␠thefish.. · ␠We␠ofは. · ␠...

### C8801 ␠the␠verte␠the␠and␠that␠tail.␠the␠tail␠tail␠tail␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠verte|␠the|␠and|4 1 1 1
2|␠We␠have␠also␠shown|␠that|␠tail|.|␠the|1 1 1 1
3|␠that␠the␠tail␠is|␠tail|␠tail|␠tail|␠and|1 1 1 1

 offplan ␠the␠verte␠animals␠the · ␠tail..␠The · ␠tail1␠effect␠a

 swap ␠the␠animal␠the␠and · ␠that␠tail.␠the · ␠tail␠tail␠can␠the

 cut ␠the␠the␠the. · ␠The.␠the. · ␠The...

### C8802 ␠the1ers,␠and1ers,␠and␠the␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|1|ers|,|4 1 1 1
2|␠We␠have␠also␠shown|␠and|1|ers|,|4 1 1 1
3|␠that␠the␠tail␠is|␠and|␠the|␠and|,|4 4 1 1

 offplan ␠the␠developingers. · ␠The1␠and. · 211,

 swap ␠the␠verteers, · ␠and␠theers, · ␠and␠anders,

 cut ␠theoders, · ␠andsers, · ␠andsers,

### D8801 ␠the␠adult.␠and,␠fish,␠and,␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠adult|.|␠and|2 4 2 2
2|␠We␠have␠also␠shown|,|␠fish|,|␠and|2 2 2 2
3|␠that␠the␠tail␠is|,|␠the|,|␠and|2 2 2 2

 cut ␠theates.. · ␠Inac,. · ␠and,,,

### D8802 ␠the␠verte.␠the␠tailtail␠tail,␠is␠is␠tail␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠verte|.|␠the|1 1 1 1
2|␠We␠have␠also␠shown|␠tail|tail|␠tail|,|1 1 1 1
3|␠that␠the␠tail␠is|␠is|␠is|␠tail|␠the|1 1 1 1

 cut ␠thean␠animals␠we · ␠haveted␠be · ...␠be

### E8801 ␠the␠verte␠species,␠and␠and.,␠the␠and尾, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠verte|␠species|,|1 2 1 2
2|␠We␠have␠also␠shown|␠and|␠and|.|,|2 1 1 2
3|␠that␠the␠tail␠is|␠the|␠and|尾|,|2 1 1 2

 offplan ␠the␠verte␠species␠ · 1␠and.␠ · 2.␠species␠

 swap ␠the␠verte␠animals, · ␠and␠and., · ␠the␠and尾,

 cut ␠the1體, · ␠and␠and�, · ␠and␠and␠the,

### E8802 ␠the␠verte␠to␠be.␠studied␠to␠be␠a␠verte␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠developing␠chick.|␠the|␠verte|␠to|␠be|4 4 4 4
2|␠We␠have␠also␠shown|.|␠studied|␠to|␠be|4 4 4 4
3|␠that␠the␠tail␠is|␠a|␠verte|␠to|␠be|4 4 4 4

 offplan ␠the␠verte␠to␠animals · .．␠to␠be · ␠a，␠to␠be

 swap ␠the␠verte␠humans␠animals · ␠thatScience␠to␠be · ␠a␠verte␠to␠be

 cut ␠the�␠to␠be · ␠a�␠to␠be · ␠a�␠to␠be

## 6 GUM_conversation_atoms-139 

输入 Oh my gosh, eight balloons into this little container here 

原生 .␠I'm␠going␠to␠make␠a␠balloon␠sculpture.␠I'm 

原文 ,␠I␠bet␠you're␠wondering␠r-␠how␠that␠happened.

### A8801 .␠you␠of!␠I␠you␠of␠of␠you␠you␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|.|␠you|␠of|!|1 1 1 1
2|␠to␠make␠a␠balloon|␠I|␠you|␠of|␠of|2 1 1 1
3|␠sculpture.␠I'm|␠you|␠you|␠of|␠of|1 1 1 1

### A8802 ,␠I␠I␠the␠little␠I␠I␠of␠the␠I,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|,|␠I|␠I|␠the|1 1 1 1
2|␠to␠make␠a␠balloon|␠little|␠I|␠I|␠of|1 1 1 1
3|␠sculpture.␠I'm|␠the|␠I|,|␠of|1 1 1 1

### B8801 ,␠a.␠just␠a␠a␠b␠a␠b␠I␠b␠balloon 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|,|␠a|.|␠just|2 2 2 2
2|␠to␠make␠a␠balloon|␠a|␠a|␠b|␠a|2 2 2 2
3|␠sculpture.␠I'm|␠b|␠I|␠b|␠balloon|2 2 2 2

 cut ,,␠saided · ,,,ed · ,,,ed

### B8802 .␠a␠a␠is␠a␠a␠a␠is␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|.|␠a|␠a|␠is|4 4 1 1
2|␠to␠make␠a␠balloon|␠a|␠a|␠a|␠is|4 4 4 1
3|␠sculpture.␠I'm|␠a|␠a|␠a|␠a|4 4 4 1

 cut .␠of␠is␠is · ␠a␠of.. · ␠I␠of␠is.

### C8801 .␠I.␠and.␠.␠I...␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|.|␠I|.|␠and|1 1 1 1
2|␠to␠make␠a␠balloon|.|␠|.|␠I|1 1 1 1
3|␠sculpture.␠I'm|.|.|.|␠I|2 1 1 1

 offplan .␠I.␠have · ␠eight... · ␠I␠I..

 swap .␠I.␠and · .... · ␠I..␠I

 cut .... · ␠I.␠the. · ␠balloon...

### C8802 ,.ed,␠and␠caned,␠and␠intoed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|,|.|ed|,|4 4 4 1
2|␠to␠make␠a␠balloon|␠and|␠can|ed|,|4 4 4 1
3|␠sculpture.␠I'm|␠and|␠into|ed|,|4 4 4 1

 offplan .␠a.. · ␠I␠I␠I. · ␠I␠I␠I,

 swap ,.ed, · ␠and␠caned, · ␠and,ed,

 cut ,,ing, · ␠it,ing, · ␠it,ing,

### D8801 ,␠I␠can␠and␠I't,␠and␠I␠a␠can␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|,|␠I|␠can|␠and|2 2 2 2
2|␠to␠make␠a␠balloon|␠I|'t|,|␠and|2 2 2 2
3|␠sculpture.␠I'm|␠I|␠a|␠can|␠and|2 2 2 2

 cut ,!,. · ␠I␠the,, · ␠the,,,

### D8802 .␠is␠has␠I␠have␠been␠eight␠the␠have␠recently␠balloons␠for 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|.|␠is|␠has|␠I|1 1 1 1
2|␠to␠make␠a␠balloon|␠have|␠been|␠eight|␠the|1 1 1 1
3|␠sculpture.␠I'm|␠have|␠recently|␠balloons|␠for|1 1 1 1

 cut .␠with␠is␠you · ␠cansh␠here␠be · ␠the␠with␠here␠be

### E8801 ,␠is.,␠is,,,␠is,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|,|␠is|.|,|2 2 1 2
2|␠to␠make␠a␠balloon|␠is|,|,|,|2 2 1 2
3|␠sculpture.␠I'm|␠is|,|,|,|2 2 1 2

 offplan ,␠is,␠ · 8␠is,, · ␠,,,

 swap ,␠is,, · ␠is,,, · ␠is,,,

 cut ,ucky國, · ␠it,我, · ␠the,,,

### E8802 ␠is␠didn␠to␠be␠a␠you␠to␠be␠a␠you␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠going|␠is|␠didn|␠to|␠be|4 4 4 4
2|␠to␠make␠a␠balloon|␠a|␠you|␠to|␠be|4 4 4 4
3|␠sculpture.␠I'm|␠a|␠you|␠to|␠be|4 4 4 4

 offplan ␠is你␠to␠be · ␠a␠�␠to␠be · ␠a␠�␠to␠be

 swap ␠is␠didn␠to␠be · ␠a␠you␠to␠be · ␠a␠you␠to␠be

 cut ␠is.She␠to␠be · ␠a␠she␠to␠be · ␠a她␠to␠be

## 7 GUM_voyage_cuba-25 

输入 Regular tourists who renew their 30 day visa are eligible to depart the country (to any destination) 

原生 ␠within␠30␠days␠of␠the␠expiry␠of␠their␠visa. 

原文 ␠and␠return␠immediately␠enjoying␠a␠further␠60␠days␠(3

### A8801 ␠within␠within␠of␠within␠the␠visa␠visa␠visa␠period␠period␠period␠expiration 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠within|␠of|␠within|1 1 1 1
2|␠days␠of␠the␠expiry|␠the|␠visa|␠visa|␠visa|1 1 1 1
3|␠of␠their␠visa.|␠period|␠period|␠period|␠expiration|1 1 1 1

### A8802 ␠within␠within␠the␠of␠their␠of␠visa␠of␠renewal␠(␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠within|␠the|␠of|3 1 1 1
2|␠days␠of␠the␠expiry|␠their|␠of|␠visa|␠of|1 1 1 1
3|␠of␠their␠visa.|␠renewal|␠(|␠the|␠of|1 1 1 1

### B8801 ␠at␠The␠␠only␠the,␠if␠they␠have␠have␠a␠have 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠at|␠The|␠|␠only|2 2 2 2
2|␠days␠of␠the␠expiry|␠the|,|␠if|␠they|2 2 2 2
3|␠of␠their␠visa.|␠have|␠have|␠a|␠have|2 2 2 2

 cut ␠at␠for␠ly · ,,␠(ed · ,,␠(␠the

### B8802 ␠within␠␠␠only.␠The␠the␠(␠))␠␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠|␠|␠only|1 1 1 1
2|␠days␠of␠the␠expiry|.|␠The|␠the|␠(|1 1 1 1
3|␠of␠their␠visa.|␠)|)|␠|␠is|1 1 1 1

 cut ␠within␠by␠(. · ␠)␠of␠or. · ␠(␠of␠(.

### C8801 ␠within␠they␠␠and␠␠.␠␠␠↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠they|␠|␠and|1 1 1 1
2|␠days␠of␠the␠expiry|␠|␠|.|␠|1 1 1 1
3|␠of␠their␠visa.|␠|␠|↵|␠|1 1 1 1

 offplan ␠within␠they␠␠ · 3␠␠period␠ · ␠.␠␠␠

 swap ␠within␠they␠␠and · ␠␠.␠ · ␠␠.␠

 cut ␠within␠they␠the. · ␠The␠␠the. · ␠The␠..

### C8802 ␠within␠withined,␠provided␠the␠and,␠and␠the␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠within|ed|,|4 1 1 1
2|␠days␠of␠the␠expiry|␠provided|␠the|␠and|,|4 1 1 1
3|␠of␠their␠visa.|␠and|␠the|␠the|,|4 1 1 1

 offplan ␠within␠within␠within␠until · ␠the␠haveed, · ␠unless␠the␠the,

 swap ␠within␠withined, · ␠provided␠the␠and, · ␠and␠the␠the,

 cut ␠withinilesing, · ␠providedileing, · ␠orileing,

### D8801 ␠within␠the␠␠and␠␠the.␠␠A␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠the|␠|␠and|2 2 2 2
2|␠days␠of␠the␠expiry|␠|␠the|.|␠|2 2 2 2
3|␠of␠their␠visa.|␠A|␠the|␠|␠|2 2 2 2

 cut ␠within␠the␠␠ · 1␠days␠␠ · 1␠␠␠

### D8802 ␠within␠a␠for␠10␠month␠11␠period␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠within|␠a|␠for|␠|1 1 1 1
2|␠days␠of␠the␠expiry|1|0|␠month|␠|1 1 1 1
3|␠of␠their␠visa.|1|1|␠period|␠the|1 1 1 1

 cut ␠within␠with␠the␠be · ␠t␠visai · ␠validto.i

### E8801 ␠-free出境␠␠(␠of出境␠␠␠of境␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠|-free|出境|␠|2 2 2 2
2|␠days␠of␠the␠expiry|␠(|␠of|出境|␠|2 2 1 2
3|␠of␠their␠visa.|␠|␠of|境|␠|2 2 1 2

 offplan ␠␠they␠visa␠ · 1␠they有效期␠ · 1␠they␠visa␠

 swap ␠-free出境␠ · ␠(␠citizens出境␠ · ␠␠of出境␠

 cut ␠G國␠ · 3␠國␠ · 3␠國␠

### E8802 ␠by␠only␠to␠be␠allowed␠visa␠to␠be␠issued入境␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠within␠30|␠by|␠only|␠to|␠be|4 4 4 4
2|␠days␠of␠the␠expiry|␠allowed|␠visa|␠to|␠be|4 4 4 4
3|␠of␠their␠visa.|␠issued|入境|␠to|␠be|4 4 4 4

 offplan ␠by出境␠to␠visa · -free出境␠to␠until · ␠the␠expires␠expiration␠expires

 swap ␠by␠only␠to␠be · ␠allowed␠visa␠to␠be · ␠issued␠visa␠to␠be

 cut ␠by）␠to␠be · ␠a）␠to␠be · ␠a）␠to␠be

## 8 GUM_speech_school-16 

输入 Again, the Master plan, with the flagship projects to pilot its implementation, will steer the march towards the digital future that will transform the country 

原生 ’s␠economy␠and␠society.↵The␠Master␠plan,␠with␠the␠flagship 

原文 ␠to␠a␠regional␠technical␠hub,␠raise␠the␠country’s␠competitiveness␠and

### A8801 's␠and␠of␠way␠of␠and␠of's␠life␠and␠of␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|'s|␠and|␠of|␠way|1 1 1 1
2|.↵The␠Master␠plan|␠of|␠and|␠of|'s|1 1 1 1
3|,␠with␠the␠flagship|␠life|␠and|␠of|␠life|1 1 1 1

### A8802 ’s␠and␠the␠of␠the␠and,␠of␠the␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|’s|␠and|␠the|␠of|1 1 1 1
2|.↵The␠Master␠plan|␠the|␠and|,|␠of|1 1 1 1
3|,␠with␠the␠flagship|␠the|␠and|,|␠of|1 1 1 1

### B8801 ,␠to␠into␠as␠a␠a␠as␠a␠new,␠␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|,|␠to|␠into|␠as|2 1 2 2
2|.↵The␠Master␠plan|␠a|␠a|␠as|␠a|2 1 1 2
3|,␠with␠the␠flagship|␠new|,|␠|␠a|2 1 1 1

 cut ,land␠andainment · ,,␠said␠the · ␠land,ional

### B8802 .␠of␠the␠to␠be,␠a␠will␠be␠the␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|.|␠of|␠the|␠to|4 1 1 1
2|.↵The␠Master␠plan|␠be|,|␠a|␠will|4 1 1 1
3|,␠with␠the␠flagship|␠be|␠the|␠a|␠to|1 1 1 1

 cut .␠of.. · ␠(␠of␠(. · ␠of␠of␠(.

### C8801 .␠the␠the␠and␠the␠will␠of␠the␠people␠be,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|.|␠the|␠the|␠and|1 1 1 1
2|.↵The␠Master␠plan|␠the|␠will|␠of|␠the|2 1 1 1
3|,␠with␠the␠flagship|␠people|␠be|,|␠and|1 1 1 1

 offplan .␠to␠into. · ␠(␠The,␠is · ,␠the,,

 swap .␠the␠the␠and · ␠the␠will␠of␠the · ␠people␠be,␠and

 cut .␠the␠the. · ␠the␠the,. · ␠the,,,

### C8802 .␠to␠and,␠and␠to␠the,␠and␠and␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|.|␠to|␠and|,|1 1 1 1
2|.↵The␠Master␠plan|␠and|␠to|␠the|,|4 1 1 1
3|,␠with␠the␠flagship|␠and|␠and|␠and|,|4 1 1 1

 offplan .␠by␠and, · ␠the␠digital␠the, · ␠the␠The␠the,

 swap .␠the␠and, · ␠the␠the␠the, · ␠the,␠the,

 cut .beding, · ␠the␠ising, · ␠the,ing,

### D8801 ␠and␠industry,␠and␠the␠the␠The␠and␠the␠The,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|␠and|␠industry|,|␠and|2 2 2 2
2|.↵The␠Master␠plan|␠the|␠the|␠The|␠and|2 2 2 2
3|,␠with␠the␠flagship|␠the|␠The|,|␠and|2 2 2 2

 cut ,␠industry,␠and · ␠society␠industry,, · ␠and.↵,,

### D8802 .␠the␠into␠to␠the␠digital␠the,␠the␠into␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|.|␠the|␠into|␠to|1 1 1 1
2|.↵The␠Master␠plan|␠the|␠digital|␠the|,|1 1 1 1
3|,␠with␠the␠flagship|␠the|␠into|␠the|␠to|1 1 1 1

 cut .␠with␠into␠be · ␠theanulation␠be · ␠thean␠the␠be

### E8801 ,,'s,␠and,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|,|,|'s|,|2 2 1 2
2|.↵The␠Master␠plan|␠and|,|,|,|2 2 1 2
3|,␠with␠the␠flagship|␠and|,|,|,|2 2 1 2

 offplan ,␠to's␠ · 2,.↵↵␠ · ␠␠the,␠

 swap ,,,, · ␠and,,, · ␠and,,,

 cut ,se國, · ␠andan國␠the · ␠world␠G國,

### E8802 ’s␠China␠to␠be␠a␠China␠to␠be␠a␠China␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|’s␠economy␠and␠society|’s|␠China|␠to|␠be|4 1 1 1
2|.↵The␠Master␠plan|␠a|␠China|␠to|␠be|1 4 1 1
3|,␠with␠the␠flagship|␠a|␠China|␠to|␠be|4 1 4 1

 offplan ’s␠world␠to␠be · ␠a，␠to␠be · ␠a，␠to␠be

 swap ’s␠China␠to␠be · ␠aReuters␠to␠be · ␠a，␠to␠be

 cut ’s�␠to␠be · ␠a.)↵↵↵↵␠to␠be · ␠a.)↵↵↵↵␠to␠be

## 9 GUM_speech_remarks-25 

输入 I still believe in the kind of America which I described in this hall 3 years ago 

原生 .␠I␠still␠believe␠in␠the␠American␠dream.␠I␠still␠believe 

原文 ,␠and␠I␠am␠still␠determined␠that␠this␠Nation␠shall␠continue␠to

### A8801 .␠and␠of␠had␠a␠to␠of␠to␠of␠to␠of␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|.|␠and|␠of|␠had|1 1 1 1
2|␠in␠the␠American␠dream|␠a|␠to|␠of|␠to|1 1 1 1
3|.␠I␠still␠believe|␠of|␠to|␠of|␠who|1 1 1 1

### A8802 ,␠I␠I␠I␠believe␠I␠the␠of␠the␠I␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|,|␠I|␠I|␠I|1 1 1 1
2|␠in␠the␠American␠dream|␠believe|␠I|␠the|␠of|1 1 1 1
3|.␠I␠still␠believe|␠the|␠I|␠the|␠of|1 1 1 1

### B8801 ,␠I.␠the␠,␠of␠the␠␠I␠␠country 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|,|␠I|.|␠the|2 2 2 2
2|␠in␠the␠American␠dream|␠|,|␠of|␠the|2 1 2 2
3|.␠I␠still␠believe|␠|␠I|␠|␠country|2 2 2 2

 cut ,land␠saided · ,land␠saided · ,land␠saided

### B8802 .␠I␠the␠and␠still␠the␠a␠is␠a␠the␠a␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|.|␠I|␠the|␠and|4 1 1 1
2|␠in␠the␠American␠dream|␠still|␠the|␠a|␠is|4 4 1 1
3|.␠I␠still␠believe|␠a|␠the|␠a|␠I|4 4 1 1

 cut .␠of.. · ␠A␠of␠(. · ␠A␠ofの.

### C8801 .␠I,␠and␠many␠world,␠I␠believe.,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|.|␠I|,|␠and|1 1 1 1
2|␠in␠the␠American␠dream|␠many|␠world|,|␠I|2 1 1 1
3|.␠I␠still␠believe|␠believe|.|,|␠I|2 1 1 1

 offplan .␠I,, · ␠␠I,␠ · ,,␠,

 swap .␠I,␠and · ␠many␠world,␠I · ␠believe.,␠I

 cut ..,. · ␠Question.,. · ␠Reason...

### C8802 .␠Ied,␠I␠theed,␠and␠I␠I, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|.|␠I|ed|,|1 4 1 1
2|␠in␠the␠American␠dream|␠I|␠the|ed|,|4 4 1 1
3|.␠I␠still␠believe|␠and|␠I|␠I|,|4 4 4 1

 offplan .␠I,, · ␠I␠a␠I, · ␠I␠I␠I,

 swap .␠Ied, · ␠and␠theed, · ␠and␠I␠I,

 cut .beding, · ␠but,ing, · ␠and,ing,

### D8801 ,␠The␠␠and␠I␠which,␠I␠believe␠the␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|,|␠The|␠|␠and|2 2 2 2
2|␠in␠the␠American␠dream|␠I|␠which|,|␠I|2 2 2 2
3|.␠I␠still␠believe|␠believe|␠the|␠|␠and|2 2 2 2

 cut ,␠the,. · ␠,,, · ␠,,,

### D8802 .，␠ago␠but␠believe，␠the␠the␠kind，␠America␠America 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|.|，|␠ago|␠but|1 1 1 1
2|␠in␠the␠American␠dream|␠believe|，|␠the|␠the|1 1 1 1
3|.␠I␠still␠believe|␠kind|，|␠America|␠America|1 1 1 1

 cut .，␠the␠be · ␠the的改为␠be · ␠the改为改为␠be

### E8801 .,,,,↵.,␠the␠the␠of我, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|.|,|,|,|2 2 1 2
2|␠in␠the␠American␠dream|,↵|.|,|␠the|2 2 1 2
3|.␠I␠still␠believe|␠the|␠of|我|,|2 2 1 2

 offplan ,,,␠ · ␠but,,␠ · ␠I,,␠I

 swap ,,,, · ␠and.,␠the · ␠,我,

 cut ,.文, · ␠the.␠the, · ␠the,␠the,

### E8802 ␠when我␠to␠be␠a␠�␠to␠be␠a我␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠still␠believe|␠when|我|␠to|␠be|4 4 4 4
2|␠in␠the␠American␠dream|␠a|␠�|␠to|␠be|4 4 4 4
3|.␠I␠still␠believe|␠a|我|␠to|␠be|4 4 4 4

 offplan ␠when我␠to…↵↵↵↵ · A我␠to…↵↵↵↵ · B␠�␠to␠be

 swap ␠when␠you␠to␠be · ␠a你␠to␠be · ␠a␠you␠to␠be

 cut ␠when）␠to␠be · ␠a）␠to␠be · ␠a）␠to␠be

## 10 GUM_voyage_cuba-15 

输入 Without a valid visa, boarding will be denied (the airline would otherwise get 

原生 ␠a␠refund).␠The␠airline␠will␠not␠be␠liable␠for␠any␠loss 

原文 ␠a␠$␠1,000␠fine␠from␠the␠Cuban

### A8801 ␠a␠you␠of␠travel).␠you␠of).↵↵Assistant␠you␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠you|␠of|␠travel|4 1 1 1
2|␠airline␠will␠not␠be|).|␠you|␠of|).↵↵|1 1 1 1
3|␠liable␠for␠any␠loss|Assistant|␠you|␠of|␠of|1 1 1 1

### A8802 ␠a␠a␠a␠the␠airline␠to)␠of␠course␠␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠a|␠a|␠the|1 1 1 1
2|␠airline␠will␠not␠be|␠airline|␠to|)|␠of|1 1 1 1
3|␠liable␠for␠any␠loss|␠course|␠|␠a|␠of|1 1 1 1

### B8801 ␠the␠a␠a␠a␠a␠a).↵␠visa,,␠is␠denied 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠the|␠a|␠a|␠a|2 2 2 2
2|␠airline␠will␠not␠be|␠a|␠a|).↵|␠visa|2 2 2 2
3|␠liable␠for␠any␠loss|,|,|␠is|␠denied|2 2 2 2

 cut ␠the's␠aed · ,␠for)ed · ,␠is␠saided

### B8802 ␠a␠␠a␠to␠the␠the␠the␠to␠the␠for␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠|␠a|␠to|4 1 1 1
2|␠airline␠will␠not␠be|␠the|␠the|␠the|␠to|4 1 1 1
3|␠liable␠for␠any␠loss|␠the|␠for|␠the|␠to|4 1 1 1

 cut ␠a␠Pass␠from␠from · ␠the␠of↵i · .␠of↵i

### C8801 ␠the␠the␠a␠the␠airport␠visa).␠the␠visa␠visa␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠the|␠the|␠a|␠the|1 1 1 1
2|␠airline␠will␠not␠be|␠airport|␠visa|).|␠the|1 1 1 1
3|␠liable␠for␠any␠loss|␠visa|␠visa|␠of|␠the|1 1 1 1

 offplan ␠the␠a␠␠the · ␠boarding␠visa).␠ · ␠Given␠␠␠is

 swap ␠the␠the␠a␠the · ␠flight␠visa).␠the · ␠airline␠visa␠of␠the

 cut ␠the␠a␠the. · ␠What)). · ␠A.↵↵.↵.

### C8802 ␠a␠aed,␠but␠theed,␠which␠woulded, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠a|ed|,|4 1 1 1
2|␠airline␠will␠not␠be|␠but|␠the|ed|,|4 1 1 1
3|␠liable␠for␠any␠loss|␠which|␠would|ed|,|4 4 4 1

 offplan ␠a␠aed). · ␠The␠Iing, · ␠the␠a␠the,

 swap ␠a␠aed, · ␠but␠ored, · ␠which␠woulded,

 cut ␠a␠ticketsed, · ␠but␠ising, · ␠as␠ised,

### D8801 ␠a␠from␠(␠and↵␠visa↵␠and↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠from|␠(|␠and|2 2 2 2
2|␠airline␠will␠not␠be|↵|␠visa|↵|␠and|2 2 2 2
3|␠liable␠for␠any␠loss|↵|↵|↵|↵|2 2 2 2

 cut ␠a␠from,␠of · ␠a␠flight↵↵ · a↵↵↵↵↵

### D8802 ␠a␠money␠the␠the␠the).↵↵␠the␠to↵↵↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠money|␠the|␠the|1 1 1 1
2|␠airline␠will␠not␠be|␠the|).↵↵|␠the|␠to|1 1 1 1
3|␠liable␠for␠any␠loss|↵↵|↵↵|↵↵|↵↵|1 1 1 1

 cut ␠ato␠thei · ␠passengers,)i · .es␠thei

### E8801 ␠a's票,␠and).航班,␠without␠will将, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|'s|票|,|2 2 2 2
2|␠airline␠will␠not␠be|␠and|).|航班|,|2 2 2 2
3|␠liable␠for␠any␠loss|␠without|␠will|将|,|2 2 1 2

 offplan ␠a␠the␠visa␠ · 1␠is).↵↵, · ␠can,,,

 swap ␠a␠money票, · ␠and).航班, · ␠the␠would␠flight,

 cut ␠aG國␠ · 1␠國␠ · 1)國␠

### E8802 ␠a␠approval␠to␠visa␠the␠issue␠to␠be␠a中国␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠refund).␠The|␠a|␠approval|␠to|␠visa|4 4 4 4
2|␠airline␠will␠not␠be|␠the|␠issue|␠to|␠be|4 4 4 4
3|␠liable␠for␠any␠loss|␠a|中国|␠to|␠be|4 4 4 4

 offplan ␠a␠approval␠to).↵ · The，␠to␠be · ␠denied，␠to␠be

 swap ␠a␠duty␠to␠be · ␠a␠refused␠to␠be · ␠allowed）␠to␠be

 cut ␠a�om␠be · ated�␠the␠be · ijing�␠to␠be

## 11 GUM_interview_mcguire-39 

输入 We are only doing public domain works, for a number of reasons, partly to 

原生 ␠avoid␠copyright␠issues,␠partly␠to␠avoid␠the␠cost␠of␠paying␠for 

原文 ␠keep␠simplicity␠in␠our␠copyright␠situation␠--␠public␠domain␠means␠its␠as

### A8801 ␠avoid␠avoid␠of␠to␠copyright␠the␠of␠being␠used␠you␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠avoid|␠of|␠to|1 1 1 1
2|␠partly␠to␠avoid␠the|␠copyright|␠the|␠of|␠being|1 1 1 1
3|␠cost␠of␠paying␠for|␠used|␠you|␠of|␠to|2 1 1 1

### A8802 ␠avoid␠avoid␠we␠of␠copyright␠copyright␠copyright␠of␠others␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠avoid|␠we|␠of|1 1 1 1
2|␠partly␠to␠avoid␠the|␠copyright|␠copyright|␠copyright|␠of|1 1 1 1
3|␠cost␠of␠paying␠for|␠others|␠and|,|␠of|1 1 1 1

### B8801 ␠avoid␠a␠the␠prevent␠the␠from␠from␠copyright,␠are.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠a|␠the|␠prevent|2 2 2 2
2|␠partly␠to␠avoid␠the|␠the|␠from|␠from|␠copyright|2 2 2 2
3|␠cost␠of␠paying␠for|,|␠are|.|␠the|2 2 2 2

 cut ␠avoid,␠the␠the · ␠copyright,␠(ions · ,,,ions

### B8802 ␠avoid.␠a␠to␠avoid.␠a␠to␠avoid.␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|.|␠a|␠to|4 1 1 1
2|␠partly␠to␠avoid␠the|␠avoid|.|␠a|␠to|4 1 1 1
3|␠cost␠of␠paying␠for|␠avoid|.|␠a|␠to|4 1 1 1

 cut ␠avoid␠ofの␠( · ␠and␠of,. · ␠and␠of␠(␠(

### C8801 ␠avoid␠public␠the␠and␠partly␠it␠of␠to␠avoid␠be␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠public|␠the|␠and|1 1 1 1
2|␠partly␠to␠avoid␠the|␠partly|␠it|␠of|␠to|1 1 1 1
3|␠cost␠of␠paying␠for|␠avoid|␠be|␠the|␠and|1 1 1 1

 offplan ␠avoid␠protect␠the␠the · ␠copyright␠copyright␠of␠the · ␠works␠of,␠the

 swap ␠avoid␠public␠the␠and · ␠partly␠it,␠to · ␠avoid␠be␠the␠and

 cut ␠avoid␠the␠the, · ␠to,,, · ␠and,,.

### C8802 ␠avoid␠the␠the,␠the␠of␠of,␠the␠ofing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠the|␠the|,|4 4 4 1
2|␠partly␠to␠avoid␠the|␠the|␠of|␠of|,|4 1 1 1
3|␠cost␠of␠paying␠for|␠the|␠of|ing|,|4 4 4 1

 offplan ␠avoid␠the␠the, · ␠the␠copyright␠of, · ␠the␠theing,

 swap ␠avoid␠the␠the, · ␠the␠of␠of, · ␠the␠ofing,

 cut ␠avoidify␠the, · ␠the,ers, · ␠and,ers,

### D8801 ␠avoid␠the.␠and␠to␠have,␠and␠to␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠the|.|␠and|2 2 2 2
2|␠partly␠to␠avoid␠the|␠to|␠have|,|␠and|2 2 2 2
3|␠cost␠of␠paying␠for|␠to|␠the|,|␠and|2 2 2 2

 cut ␠avoid␠the,␠the · ,␠effect,, · ␠and,,,

### D8802 ␠avoid：␠copyright␠the␠works，，␠copyright␠the，，␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|：|␠copyright|␠the|1 1 1 1
2|␠partly␠to␠avoid␠the|␠works|，|，|␠copyright|1 1 1 1
3|␠cost␠of␠paying␠for|␠the|，|，|␠the|1 1 1 1

 cut ␠avoidthe␠the␠be · quesismay · ␠beto'say

### E8801 ␠avoid's,,␠and's,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|'s|,|,|2 2 1 2
2|␠partly␠to␠avoid␠the|␠and|'s|,|,|2 2 1 2
3|␠cost␠of␠paying␠for|␠and|,|,|,|2 2 1 2

 offplan ␠avoid␠the,, · ,,,, · ␠and␠and,,

 swap ␠avoid's,, · ␠and,,, · ␠and,,,

 cut ␠avoidse文, · ␠andse義, · ␠andse義,

### E8802 ␠avoid␠�␠to␠be␠a␠copyright␠to␠be␠a␠copyright␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠avoid␠copyright␠issues,|␠avoid|␠�|␠to|␠be|4 4 4 4
2|␠partly␠to␠avoid␠the|␠a|␠copyright|␠to|␠be|4 4 4 4
3|␠cost␠of␠paying␠for|␠a|␠copyright|␠to|␠be|4 4 4 4

 offplan ␠avoid␠�␠to␠be · ␠a␠copyright␠to␠be · ␠a，␠to␠be

 swap ␠avoid␠�␠to␠be · ␠a␠copyright␠to␠be · ␠a␠copyright␠to␠be

 cut ␠avoid␠�␠to␠be · ␠a␠�␠to␠be · ␠a␠�␠to␠be

## 12 GUM_vlog_college-19 

输入 I'm going to Saxby's right after to just do all 

原生 ␠the␠work␠I␠need␠to␠do.␠I'm␠going␠to␠do 

原文 ␠the␠work␠I␠need␠to␠do␠for␠the␠day,␠so␠yeah

### A8801 ␠of␠the␠of␠I'm␠you␠of's.␠and␠of's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠of|␠the|␠of|␠I|1 1 1 1
2|␠to␠do.␠I|'m|␠you|␠of|'s|1 1 1 1
3|'m␠going␠to␠do|.|␠and|␠of|'s|1 1 1 1

### A8802 ␠my␠of␠the␠of␠my␠I.␠of␠my␠of␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠my|␠of|␠the|␠of|1 1 1 1
2|␠to␠do.␠I|␠my|␠I|.|␠of|1 1 1 1
3|'m␠going␠to␠do|␠my|␠of|␠I|␠of|1 1 1 1

### B8801 ␠the,␠stuff␠work,␠I␠stuff␠stuff,,,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|,|␠stuff|␠work|2 2 2 2
2|␠to␠do.␠I|,|␠I|␠stuff|␠stuff|2 2 2 2
3|'m␠going␠to␠do|,|,|,|␠and|2 2 2 2

 cut ␠the␠'sions · ,␠and'sions · ,,'s's

### B8802 ␠the,␠a␠to␠do,,␠and␠do,␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|,|␠a|␠to|4 4 1 1
2|␠to␠do.␠I|␠do|,|,|␠and|4 4 1 1
3|'m␠going␠to␠do|␠do|,|␠a|␠to|4 4 1 1

 cut ␠the,,. · ␠I␠of,. · ␠I␠of,.

### C8801 ␠my..␠and␠I..␠I...␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠my|.|.|␠and|1 1 1 1
2|␠to␠do.␠I|␠I|.|.|␠I|2 1 1 1
3|'m␠going␠to␠do|.|.|.|␠and|2 1 1 1

 offplan ␠my.␠stuff␠the · ␠day␠I.␠I · ...␠I

 swap ␠the..␠and · ␠I..␠I · ...␠and

 cut ␠the,,. · ␠I,,, · ␠I,,,

### C8802 ␠the'sers,␠and's␠and,␠and's␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|'s|ers|,|4 1 1 1
2|␠to␠do.␠I|␠and|'s|␠and|,|4 4 4 1
3|'m␠going␠to␠do|␠and|'s|␠and|,|4 1 4 1

 offplan ␠the␠of␠and, · ␠and␠and␠and, · ␠I␠I␠I,

 swap ␠the's␠and, · ␠and␠do␠and, · ␠and's␠I,

 cut ␠theinging, · ␠and␠Iing, · ␠and,ing,

### D8801 ␠the␠a␠␠and␠a␠the␠␠and␠a␠and␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|␠a|␠|␠and|2 2 2 2
2|␠to␠do.␠I|␠a|␠the|␠|␠and|2 2 2 2
3|'m␠going␠to␠do|␠a|␠and|␠|␠and|2 2 2 2

 cut ␠the␠workの, · ␠and␠the,, · ␠I,,,

### D8802 ␠the␠a␠stuff␠I␠need，'d␠to␠do，做␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|␠a|␠stuff|␠I|1 1 1 1
2|␠to␠do.␠I|␠need|，|'d|␠to|1 1 1 1
3|'m␠going␠to␠do|␠do|，|做|␠to|4 1 1 1

 cut ␠the的␠exercises␠I · 'm␠will're␠be · ␠doing␠ining␠be

### E8801 ␠the␠work␠stuff,␠the␠is,␠the,'s,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|␠work|␠stuff|,|2 2 1 2
2|␠to␠do.␠I|␠the|␠is|,|␠the|2 2 1 2
3|'m␠going␠to␠do|,|'s|,|,|2 2 1 2

 offplan ␠the␠work␠stuff, · ␠and,,␠the · ,␠is␠will,

 swap ␠the␠work␠stuff, · ␠and␠stuff,␠the · ␠work␠stuff␠stuff,

 cut ␠the's國, · ␠and's國, · ␠and␠and國,

### E8802 ␠the␠you␠to␠be␠a你␠to␠be␠a你␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠need|␠the|␠you|␠to|␠be|4 4 4 4
2|␠to␠do.␠I|␠a|你|␠to|␠be|4 4 4 4
3|'m␠going␠to␠do|␠a|你|␠to|␠be|4 4 4 4

 offplan ␠the我␠to␠be · ␠a，␠to␠be · ␠a，␠to␠be

 swap ␠the␠him␠to␠be · ␠a␠you␠to␠be · ␠a你␠to␠be

 cut ␠the�␠to␠be · ␠a␠�␠to␠be · ␠a␠�␠to␠be

## 13 GUM_bio_moreau-37 

输入 François Truffaut's New Wave film Jules et Jim (1962 

原生 )␠is␠a␠classic␠of␠French␠cinema.␠It␠is␠a␠film 

原文 ),␠her␠biggest␠success␠internationally,␠is␠centered␠on␠her␠magnetic␠starring

### A8801 )␠French␠was)␠(␠and␠the␠of␠the␠the␠of␠film 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠French|␠was|)|1 1 1 1
2|␠of␠French␠cinema.|␠(|␠and|␠the|␠of|1 1 1 1
3|␠It␠is␠a␠film|␠the|␠the|␠of|␠film|2 1 1 1

### A8802 )␠was␠the␠of␠the␠the␠the␠of␠the␠␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠was|␠the|␠of|1 1 1 1
2|␠of␠French␠cinema.|␠the|␠the|␠the|␠of|3 1 1 1
3|␠It␠is␠a␠film|␠the|␠|␠the|␠the|3 1 1 1

### B8801 )␠was␠was␠was␠the␠a's␠the␠first␠film's␠classic 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠was|␠was|␠was|2 2 2 2
2|␠of␠French␠cinema.|␠the|␠a|'s|␠the|2 2 2 2
3|␠It␠is␠a␠film|␠first|␠film|'s|␠classic|2 1 2 2

 cut )en)é · p␠in␠(é · p,␠(é

### B8802 )␠was法国␠was␠a␠for␠a␠a␠French␠in␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠was|法国|␠was|1 1 1 1
2|␠of␠French␠cinema.|␠a|␠for|␠a|␠a|4 1 1 1
3|␠It␠is␠a␠film|␠French|␠in|␠|␠to|4 1 1 1

 cut )))) · ␠and␠of␠(␠( · 1␠of))

### C8801 )␠was)␠and␠his␠film.␠the␠film␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠was|)|␠and|1 1 1 1
2|␠of␠French␠cinema.|␠his|␠film|.|␠the|1 1 1 1
3|␠It␠is␠a␠film|␠film|␠the|␠of|␠the|1 1 1 1

 offplan )␠was␠was␠was · ␠one␠the␠film␠a · ␠that␠that␠The␠the

 swap )␠was)␠French · ␠his␠a.␠the · .␠it␠of␠and

 cut ))), · ␠is␠(,, · ␠,,,

### C8802 )␠French))␠is␠aed,␠a␠aed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠French|)|)|3 4 1 1
2|␠of␠French␠cinema.|␠is|␠a|ed|,|4 4 1 1
3|␠It␠is␠a␠film|␠a|␠a|ed|,|4 4 4 1

 offplan )␠was)) · ␠a␠Theed, · ␠a␠a␠in,

 swap )␠Frenched, · ␠is1ed, · ␠and␠theed,

 cut ))), · ␠aéed, · ␠éé,

### D8801 )␠was␠␠is␠a␠film␠a␠a␠␠film␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠was|␠|␠is|2 2 2 2
2|␠of␠French␠cinema.|␠a|␠film|␠a|␠a|2 2 2 2
3|␠It␠is␠a␠film|␠|␠film|␠the|␠and|2 2 2 2

 cut )))) · ␠and)␠(␠( · 1))␠(

### D8802 )␠was␠French190␠French␠1␠a␠French␠French 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|␠was|␠French|1|1 1 1 1
2|␠of␠French␠cinema.|9|0|␠French|␠|1 1 1 1
3|␠It␠is␠a␠film|1|␠a|␠French|␠French|1 1 1 1

 cut ))). · ␠The的uu · 表示uuu

### E8801 ))),␠the␠film,␠was␠,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|)|)|,|2 2 1 2
2|␠of␠French␠cinema.|␠the|␠film|,|␠was|2 2 1 2
3|␠It␠is␠a␠film|␠|,|,|,|2 2 1 2

 offplan )␠French)␠French · ␠filmette,␠French · ␠film␠,,

 swap ))), · ␠the␠film,␠was · ␠a,,,

 cut ))␠Tr, · ␠the,␠␠a · ,,␠Tr,

### E8802 )was␠to␠film␠a␠film␠to␠be␠a␠filmed␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|)␠is␠a␠classic|)|was|␠to|␠film|4 4 4 4
2|␠of␠French␠cinema.|␠a|␠film|␠to|␠be|4 4 4 4
3|␠It␠is␠a␠film|␠a|␠filmed|␠to|␠be|4 4 4 4

 offplan )他␠to)↵↵ · A导演␠to␠be · ␠a他␠to␠be

 swap )He␠to␠film · ␠noirJean␠to␠be · ␠aJean␠to␠be

 cut )ITTER␠to␠films · ␠by�␠to␠be · ␠aré␠to␠Be

## 14 GUM_academic_theropod-14 

输入 In this framework, scaling differences in femoral geometry between non-avian theropods and birds have 

原生 ␠been␠estimated␠using␠a␠combination␠of␠morphometric␠and␠radiometric␠approaches 

原文 ␠been␠suggested␠to␠be␠the␠result␠of␠postural␠differences␠between␠these

### A8801 ␠been␠been␠been␠been␠studied␠studied␠studied␠studied.␠the␠of␠by 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠been|␠been|␠been|1 1 1 1
2|␠combination␠of␠morphometric|␠studied|␠studied|␠studied|␠studied|1 1 1 1
3|␠and␠radiometric␠approaches|.|␠the|␠of|␠by|1 1 1 1

### A8802 ␠been␠been␠been␠been␠investigated␠by␠studied␠of␠fem␠,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠been|␠been|␠been|1 1 1 1
2|␠combination␠of␠morphometric|␠investigated|␠by|␠studied|␠of|3 1 1 1
3|␠and␠radiometric␠approaches|␠fem|␠|,|␠of|1 1 1 1

### B8801 ␠been␠been␠(␠been␠the,␠investigated␠studied,␠The␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠been|␠(|␠been|2 2 2 2
2|␠combination␠of␠morphometric|␠the|,|␠investigated|␠studied|2 2 2 2
3|␠and␠radiometric␠approaches|,|␠The|␠of|␠the|2 2 2 2

 cut ␠been,␠ed · ,,␠ly · ,,␠ed

### B8802 ␠been␠importance␠a␠been␠studied␠The␠a␠to␠a␠a␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠importance|␠a|␠been|1 1 1 1
2|␠combination␠of␠morphometric|␠studied|␠The|␠a|␠to|4 1 1 1
3|␠and␠radiometric␠approaches|␠a|␠a|␠a|␠of|4 1 1 1

 cut ␠been␠of␠(␠( · ␠(␠of). · ␠The␠of␠(␠(

### C8801 ␠been␠been␠been␠and␠are␠The␠the␠and␠The␠The␠of␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠been|␠been|␠and|1 1 1 1
2|␠combination␠of␠morphometric|␠are|␠The|␠the|␠and|2 1 1 1
3|␠and␠radiometric␠approaches|␠The|␠The|␠of|␠and|1 1 1 1

 offplan ␠been␠been␠been␠been · ␠investigated␠analyzed␠the, · ␠and␠by␠of,

 swap ␠been␠been␠been␠and · ␠are␠The␠the␠and · ␠are␠The␠of␠and

 cut ␠been␠been␠the. · ␠The.␠of. · ␠of...

### C8802 ␠been␠beened,␠and␠theed,␠and␠the␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠been|ed|,|4 1 1 1
2|␠combination␠of␠morphometric|␠and|␠the|ed|,|4 4 1 1
3|␠and␠radiometric␠approaches|␠and|␠the|␠and|,|4 1 1 1

 offplan ␠been␠beened, · ␠and␠the␠and, · ␠and␠the␠and,

 swap ␠been␠beened, · ␠and␠theed, · ␠and␠the␠and,

 cut ␠beeneded, · ␠andillarying, · ␠andillarying,

### D8801 ␠been␠been␠been␠been␠estimated␠by␠to␠and␠to␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠been|␠been|␠been|2 2 2 2
2|␠combination␠of␠morphometric|␠estimated|␠by|␠to|␠and|2 2 2 2
3|␠and␠radiometric␠approaches|␠to|␠the|␠the|␠and|2 2 2 2

 cut ␠been␠been,␠been · ,,,, · ␠and,,,

### D8802 ␠been␠significant␠been␠the␠subject1␠basis␠to␠the␠for␠evolution␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠significant|␠been|␠the|1 1 1 1
2|␠combination␠of␠morphometric|␠subject|1|␠basis|␠to|1 1 1 1
3|␠and␠radiometric␠approaches|␠the|␠for|␠evolution|␠the|1 1 1 1

 cut ␠beento␠beenot · .tallyi · .的al,

### E8801 ␠been␠evolutionary␠been␠been␠the-based,␠by␠the,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|␠evolutionary|␠been|␠been|1 1 1 2
2|␠combination␠of␠morphometric|␠the|-based|,|␠by|2 1 1 2
3|␠and␠radiometric␠approaches|␠the|,|,|,|2 2 1 2

 offplan ␠been␠been␠been␠been · ␠estimated␠and␠analyzed1 · ,␠and,1

 swap ␠been␠evolutionary␠been␠been · ␠the␠and,␠by · ␠the,,,

 cut ␠beenish�, · ,,�, · ␠and,�,

### E8802 ␠beenHer␠to␠been␠a，␠to␠be␠a，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠been␠estimated␠using␠a|␠been|Her|␠to|␠been|4 1 4 1
2|␠combination␠of␠morphometric|␠a|，|␠to|␠be|4 4 4 4
3|␠and␠radiometric␠approaches|␠a|，|␠to|␠be|4 4 4 4

 offplan ␠been␠been␠been␠been · ␠investigated␠studied␠to␠be · ␠the，␠to␠be

 swap ␠been␠been␠been␠been · ␠investigated␠studied␠to␠be · ␠the␠similar␠to␠be

 cut ␠beenurto␠be · ␠explainedur␠to␠be · ␠theur␠to␠be

## 15 GUM_voyage_thailand-37 

输入 The rules are even more strict for foreign visitors, so even if 

原生 ␠you␠are␠a␠local,␠you␠may␠need␠to␠apply␠for␠a 

原文 ␠you␠see␠a␠local␠in␠shorts␠it's␠not␠OK␠for␠everyone

### A8801 ␠you␠you␠of␠is␠a␠you␠of␠to␠visit␠you␠of␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠you|␠of|␠is|2 1 1 1
2|,␠you␠may␠need|␠a|␠you|␠of|␠to|1 1 1 1
3|␠to␠apply␠for␠a|␠visit|␠you|␠of|␠you|1 1 1 1

### A8802 ␠you␠you␠you␠you␠have␠to␠a␠a␠visa␠to␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠you|␠you|␠you|4 1 1 1
2|,␠you␠may␠need|␠have|␠to|␠a|␠a|1 1 1 1
3|␠to␠apply␠for␠a|␠visa|␠to|␠a|␠of|1 1 1 1

### B8801 ␠you␠have␠have␠a␠visa␠visa␠visa␠visa,,,␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠have|␠have|␠a|2 2 2 2
2|,␠you␠may␠need|␠visa|␠visa|␠visa|␠visa|1 1 2 2
3|␠to␠apply␠for␠a|,|,|,|␠be|2 2 2 2

 cut ␠you␠has␠is␠is · ␠a,,ed · ,,,ed

### B8802 ␠you␠is␠a␠is␠not,␠a␠is␠not␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠is|␠a|␠is|4 1 1 1
2|,␠you␠may␠need|␠not|,|␠a|␠is|4 1 1 1
3|␠to␠apply␠for␠a|␠not|␠a|␠a|␠is|4 4 1 1

 cut ␠you␠of␠is␠is · ␠not,␠and. · ␠You␠of␠is␠is

### C8801 ␠you␠have␠you␠you␠have,,␠you␠should␠be␠a␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠have|␠you|␠you|1 1 1 1
2|,␠you␠may␠need|␠have|,|,|␠you|2 1 1 1
3|␠to␠apply␠for␠a|␠should|␠be|␠a|␠you|1 1 1 1

 offplan ␠you␠are␠you␠you · ␠are␠a,␠you · ␠are␠be,␠you

 swap ␠you␠have␠you␠you · ␠have,,␠you · ␠may␠be␠a␠you

 cut ␠you␠you,, · ␠you,,, · ␠you␠you,,

### C8802 ␠you␠caned,␠you␠would␠you,␠you,␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠can|ed|,|4 4 1 1
2|,␠you␠may␠need|␠you|␠would|␠you|,|4 1 4 1
3|␠to␠apply␠for␠a|␠you|,|␠and|,|4 4 4 1

 offplan ␠you␠are␠you␠is · ␠a␠aing, · ␠you␠can␠you,

 swap ␠you␠areed, · ␠you␠have␠you, · ␠you␠you␠and,

 cut ␠you␠ised␠is · ␠a,ed, · ␠or,ing,

### D8801 ␠you␠are␠not␠is␠a,␠you␠and␠your␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠are|␠not|␠is|2 2 2 2
2|,␠you␠may␠need|␠a|,|␠you|␠and|2 2 2 2
3|␠to␠apply␠for␠a|␠your|␠the|,|␠and|2 2 2 2

 cut ␠you␠is␠is␠is · ␠a,,, · ␠or,,,

### D8802 ␠you␠is␠is␠you␠have，␠or,␠you1，␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠is|␠is|␠you|4 1 1 1
2|,␠you␠may␠need|␠have|，|␠or|,|1 1 1 1
3|␠to␠apply␠for␠a|␠you|1|，|␠the|1 1 1 1

 cut ␠you␠is␠isu · ,s␠isu · ,s␠isu

### E8801 ␠you␠is你,␠you␠is你,␠you␠is你, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠is|你|,|2 2 1 2
2|,␠you␠may␠need|␠you|␠is|你|,|2 2 1 2
3|␠to␠apply␠for␠a|␠you|␠is|你|,|2 2 1 2

 offplan ␠you␠you␠is, · ␠you␠you␠you␠ · 1␠a␠you␠

 swap ␠you␠is你, · ␠the␠is你, · ␠the␠is你,

 cut ␠youush文, · ␠you␠is你, · ␠you␠is␠you,

### E8802 ␠you␠you␠you␠be␠a␠you␠to␠be␠a␠�␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠are␠a␠local|␠you|␠you|␠you|␠be|4 4 4 4
2|,␠you␠may␠need|␠a|␠you|␠to|␠be|4 4 4 4
3|␠to␠apply␠for␠a|␠a|␠�|␠to|␠be|4 4 4 4

 offplan ␠you␠you␠to␠be · ␠a，␠to␠be · ␠a，␠to␠be

 swap ␠you␠hadn␠to␠be · ␠aCBC␠to␠be · ␠ayou␠to␠be

 cut ␠you�o␠be · ␠a.)↵↵↵↵␠to␠be · ␠a.)↵↵↵↵␠to␠be

## 16 GUM_interview_ants-59 

输入 This means the experimenter doesn't know which ants belong to which 

原生 ␠species.␠This␠is␠a␠problem␠because␠the␠experimenter␠wants 

原文 ␠treatment,␠so␠it's␠impossible␠to␠influence␠the␠results␠with␠'

### A8801 ␠species␠group␠and␠and␠therefore␠the␠of␠knows␠nothing␠which␠of␠about 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|␠group|␠and|␠and|1 1 1 1
2|␠a␠problem␠because␠the|␠therefore|␠the|␠of|␠knows|2 1 1 1
3|␠experimenter␠wants|␠nothing|␠which|␠of|␠about|1 1 1 1

### A8802 ␠species␠group,␠of␠course␠which␠the␠of␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|␠group|,|␠of|1 1 1 1
2|␠a␠problem␠because␠the|␠course|␠which|␠the|␠of|1 1 1 1
3|␠experimenter␠wants|␠the|␠the|␠the|␠of|1 1 1 1

### B8801 ␠species␠species.␠the␠exper␠is␠is␠the␠the␠a␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|␠species|.|␠the|1 2 2 2
2|␠a␠problem␠because␠the|␠exper|␠is|␠is|␠the|1 2 2 2
3|␠experimenter␠wants|␠the|␠a|␠to|␠the|2 2 2 2

 cut ␠group,␠(ants · ␠in,␠ants · ␠in,␠ants

### B8802 ␠species.␠the␠is␠a␠a␠a␠is␠a␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|.|␠the|␠is|1 1 1 1
2|␠a␠problem␠because␠the|␠a|␠a|␠a|␠is|1 1 1 1
3|␠experimenter␠wants|␠a|␠a|␠a|␠the|4 1 1 1

 cut ␠species... · ␠Can␠of␠is␠is · ␠the␠of?.

### C8801 ␠species..␠and.␠species.␠the.␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|.|.|␠and|1 1 1 1
2|␠a␠problem␠because␠the|.|␠species|.|␠the|2 1 1 1
3|␠experimenter␠wants|.|␠the|.|␠the|4 1 1 1

 offplan ␠species.␠groups␠is · ␠a␠list␠␠a · ␠list␠of␠a␠

 swap ␠species..␠and · ...␠the · ␠exper..␠the

 cut ␠species... · ␠..␠the. · ␠..␠the.

### C8802 ␠species.ers,␠and␠caners,␠and␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|.|ers|,|1 1 1 1
2|␠a␠problem␠because␠the|␠and|␠can|ers|,|4 1 1 1
3|␠experimenter␠wants|␠and|␠the|ers|,|4 4 1 1

 offplan ␠species.␠and, · ␠in␠the␠the, · ␠the␠experiment␠the,

 swap ␠species.ers, · ␠the␠caners, · ␠and␠theers,

 cut ␠speciessers, · ␠andsers, · ␠andsers,

### D8801 ␠species..␠and␠the␠the.␠is␠a␠species.␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|.|.|␠and|2 2 2 2
2|␠a␠problem␠because␠the|␠the|␠the|.|␠is|2 2 2 2
3|␠experimenter␠wants|␠a|␠species|.|␠is|2 2 2 2

 cut ␠species.,. · ␠␠the,, · ␠the,,,

### D8802 ␠species␠group␠group␠The␠exper␠The␠group␠The␠exper␠The␠group␠group 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|␠group|␠group|␠The|1 1 1 1
2|␠a␠problem␠because␠the|␠exper|␠The|␠group|␠The|1 1 1 1
3|␠experimenter␠wants|␠exper|␠The|␠group|␠group|1 1 1 1

 cut ␠species群␠group␠be · ␠the组群␠be · ␠the组群␠be

### E8801 ,.␠species,␠and..,␠the..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|,|.|␠species|,|2 2 2 2
2|␠a␠problem␠because␠the|␠and|.|.|,|2 2 1 2
3|␠experimenter␠wants|␠the|.|.|␠the|2 2 1 2

 offplan ,,␠species, · ␠or␠is,, · ␠the,,,

 swap ,.␠species, · ␠and,,, · ␠the␠is,␠is

 cut ,.巢, · 巢,巢, · 巢,巢,

### E8802 ␠speciesBut␠to␠be␠able␠you␠to␠be␠able␠know␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠species.␠This␠is|␠species|But|␠to|␠be|4 4 1 4
2|␠a␠problem␠because␠the|␠able|␠you|␠to|␠be|4 4 4 4
3|␠experimenter␠wants|␠able|␠know|␠to|␠be|4 4 4 4

 offplan ␠species蚁␠to␠species · .蚁␠to␠species · 蚁蚁␠to␠be

 swap ␠species␠colony␠to␠species · ␠colony␠colony␠colony␠colony · ␠colony␠colony␠to␠be

 cut ␠species）␠to␠be · ␠a）␠to␠be · ␠a）␠to␠be

## 17 GUM_textbook_stats-11 

输入 To score in the 90th percentile of an exam does not 

原生 ␠mean␠that␠you␠have␠to␠score␠90%␠of␠the 

原文 ␠mean,␠necessarily,␠that␠you␠received␠90␠percent␠on

### A8801 ␠necessarily␠mean␠of␠to␠score␠you␠of␠score␠␠you␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠necessarily|␠mean|␠of|␠to|1 1 1 1
2|␠to␠score␠9|␠score|␠you|␠of|␠score|1 1 1 1
3|0%␠of␠the|␠|␠you|␠of|␠of|1 1 1 1

### A8802 ␠mean␠mean␠being␠of␠the␠high␠the␠of␠the␠in␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠mean|␠being|␠of|3 1 1 1
2|␠to␠score␠9|␠the|␠high|␠the|␠of|1 1 1 1
3|0%␠of␠the|␠the|␠in|␠the|␠of|1 1 1 1

### B8801 ␠mean␠a␠a␠the␠exam␠score␠score␠the␠␠a␠score␠highest 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠a|␠a|␠the|2 2 2 2
2|␠to␠score␠9|␠exam|␠score|␠score|␠the|2 2 2 2
3|0%␠of␠the|␠|␠a|␠score|␠highest|1 2 2 2

 cut ␠mean␠is␠the␠the · ␠exam␠is␠equationical · .,'sical

### B8802 ␠mean␠a␠␠mean␠score␠␠␠is␠.␠␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠a|␠|␠mean|4 4 1 1
2|␠to␠score␠9|␠score|␠|␠|␠is|1 1 1 1
3|0%␠of␠the|␠|.|␠|␠is|4 1 1 1

 cut ␠mean␠of,. · ␠A␠of␠is␠is · ␠␠of..

### C8801 ␠mean␠you␠the␠mean␠score␠score.␠you␠have␠␠the␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠you|␠the|␠mean|1 1 1 1
2|␠to␠score␠9|␠score|␠score|.|␠you|1 1 1 1
3|0%␠of␠the|␠have|␠|␠the|␠you|1 1 1 1

 offplan ␠mean␠you␠, · ␠but␠you␠␠has · ␠studied.␠.

 swap ␠mean␠you␠the␠mean · ␠score␠score.␠you · ␠have␠␠a␠you

 cut ␠mean␠score␠the. · ␠-␠score␠. · ␠-␠␠.

### C8802 ␠mean␠the␠the,␠in␠of␠you,␠you␠you␠you, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠the|␠the|,|4 4 4 1
2|␠to␠score␠9|␠in|␠of|␠you|,|4 1 4 1
3|0%␠of␠the|␠you|␠you|␠you|,|4 1 1 1

 offplan ␠mean␠a␠a␠enough · ␠score␠knowledge␠of␠to · ␠be.␠the␠the

 swap ␠mean␠a␠the, · ␠the0␠that, · ␠or␠the␠the,

 cut ␠mean,␠the, · ␠the␠ofing, · ␠the,ing,

### D8801 ␠mean␠require␠a␠mean␠of␠of␠to␠or␠to␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠require|␠a|␠mean|2 2 2 2
2|␠to␠score␠9|␠of|␠of|␠to|␠or|2 2 2 2
3|0%␠of␠the|␠to|␠the|␠|␠|2 2 2 2

 cut ␠mean␠the,, · ␠the,,, · ,,,,

### D8802 ␠mean，␠mean␠mean␠that，␠that␠that␠means，，␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|，|␠mean|␠mean|1 1 1 1
2|␠to␠score␠9|␠that|，|␠that|␠that|1 1 1 1
3|0%␠of␠the|␠means|，|，|␠the|1 1 1 1

 cut ␠meaninclude␠thei · .s␠scoreong · ␠thethe␠scoreong

### E8801 ␠mean␠mean,␠mean␠is␠to.␠score␠as␠to., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|␠mean|,|␠mean|2 2 1 2
2|␠to␠score␠9|␠is|␠to|.|␠score|2 2 1 2
3|0%␠of␠the|␠as|␠to|.|,|2 2 1 2

 offplan ␠mean␠mean,, · ␠can␠is,␠is · ,␠to,,

 swap ␠mean,,␠mean · ,,,␠to · ␠score␠a,␠a

 cut ␠meanice科␠to · ␠the␠to␠␠ · ␠␠to␠␠

### E8802 ␠mean你␠to␠be␠the，␠to␠be␠the，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mean␠that␠you␠have|␠mean|你|␠to|␠be|4 4 4 4
2|␠to␠score␠9|␠the|，|␠to|␠be|4 4 4 4
3|0%␠of␠the|␠the|，|␠to|␠be|4 4 4 4

 offplan ␠mean你␠to␠be · ␠the优秀␠to␠be · ␠the你␠to␠be

 swap ␠mean你␠to␠be · ␠the␠hadn␠to␠be · ␠the␠you␠to␠be

 cut ␠mean王␠to␠be · ␠the␠�␠to␠be · ␠the␠�␠to␠be

## 18 GUM_conversation_atoms-65 

输入 You think, well, okay, w- th- th-, 

原生 ␠uh,␠uh,␠uh,␠uh,␠uh,␠uh, 

原文 ␠I'm␠glad␠I␠never␠saw␠d-␠Citizen␠Kane␠with␠you

### A8801 ␠but␠you␠of␠can't␠you␠of␠what␠you␠you␠of␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠but|␠you|␠of|␠can|2 1 1 1
2|␠uh,␠uh,|'t|␠you|␠of|␠what|1 1 1 1
3|␠uh,␠uh,|␠you|␠you|␠of|␠you|1 1 1 1

### A8802 ␠uh␠and-␠of-␠and--␠uh␠and-- 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠uh|␠and|-|␠of|3 1 1 1
2|␠uh,␠uh,|-|␠and|-|-|1 1 1 1
3|␠uh,␠uh,|␠uh|␠and|-|-|1 1 1 1

### B8801 ␠I␠I␠said␠what,'re␠what␠what,␠I?␠what 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠I|␠I|␠said|␠what|2 2 2 2
2|␠uh,␠uh,|,|'re|␠what|␠what|2 2 2 2
3|␠uh,␠uh,|,|␠I|?|␠what|2 2 2 2

 cut ␠and␠said␠saided · ,,␠saided · ,,␠saided

### B8802 ␠I␠can␠␠I␠can.␠␠1␠I␠␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠I|␠can|␠|␠I|4 4 1 1
2|␠uh,␠uh,|␠can|.|␠|␠|4 4 1 1
3|␠uh,␠uh,|1|␠I|␠|␠I|4 4 1 1

 cut ␠uh␠of␠is␠is · ␠I␠is␠is. · ␠I␠of␠(.

### C8801 ␠I-.␠I-.-␠I-.-␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠I|-|.|␠I|2 1 1 1
2|␠uh,␠uh,|-|.|-|␠I|4 1 1 1
3|␠uh,␠uh,|-|.|-|␠I|4 1 1 1

 offplan ␠I-,- · ␠m-,- · ␠m-,-

 swap ␠I-.␠I · -.-␠I · -.-␠I

 cut ␠I-,- · ␠I--- · ␠I---

### C8802 ␠I␠can␠I,␠uh␠I␠I,␠uh␠can␠I, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠I|␠can|␠I|,|4 4 4 1
2|␠uh,␠uh,|␠uh|␠I|␠I|,|4 4 4 1
3|␠uh,␠uh,|␠uh|␠can|␠I|,|4 4 4 1

 offplan ␠I␠I␠I, · ␠I␠I␠I, · ␠I␠I␠I,

 swap ␠I␠can␠I, · ␠uh␠I␠I, · ␠uh␠can␠I,

 cut ␠I--, · ␠I--, · ␠I---

### D8801 ␠I're␠can␠and-␠I␠␠and-␠can␠can␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠I|'re|␠can|␠and|2 2 2 2
2|␠uh,␠uh,|-|␠I|␠|␠and|2 2 2 2
3|␠uh,␠uh,|-|␠can|␠can|␠and|2 2 2 2

 cut ␠and-,, · ␠and-,, · ␠and-,,

### D8802 ␠but␠I-␠I'm，'m--，↵↵␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠but|␠I|-|␠I|4 1 1 1
2|␠uh,␠uh,|'m|，|'m|-|4 1 1 1
3|␠uh,␠uh,|-|，|↵↵|␠I|1 1 1 1

 cut ␠I--- · ␠I--- · ␠I形--

### E8801 ␠I␠of-␠me,,-,␠I,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠I|␠of|-|␠me|2 2 1 2
2|␠uh,␠uh,|,|,|-|,|2 2 1 2
3|␠uh,␠uh,|␠I|,|,|,|2 2 1 2

 offplan ␠I,,␠I · ,␠I,, · ␠I␠I,␠I

 swap ␠I␠of-␠me · ,,-, · ␠I␠of-,

 cut ␠Ior你- · ␠I--, · ␠I-␠the,

### E8802 ␠uh␠she␠to␠be␠a␠didn␠to␠be␠a␠she␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠uh,␠uh,|␠uh|␠she|␠to|␠be|4 4 4 4
2|␠uh,␠uh,|␠a|␠didn|␠to|␠be|4 4 4 4
3|␠uh,␠uh,|␠a|␠she|␠to|␠be|4 4 4 4

 offplan ␠uh␠�␠to␠be · ␠a，␠to␠be · ␠a，␠to␠be

 swap ␠uh␠she␠to␠be · ␠a␠didn␠to␠be · ␠a␠she␠to␠be

 cut ␠uh␠she␠to␠be · ␠a␠she␠to␠be · ␠a␠she␠to␠be

## 19 GUM_speech_school-30 

输入 By using Open Educational Resources, OER, School of Open is opening up to many students who would have 

原生 ␠otherwise␠been␠unable␠to␠access␠the␠resources␠they␠need.␠This␠is 

原文 ␠otherwise␠missed␠the␠opportunity␠of␠accessing␠education,␠especially␠in␠the␠marginalized

### A8801 ␠otherwise␠been␠difficulty␠access␠to␠to␠resources␠educational.␠institutions␠students␠has 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠otherwise|␠been|␠difficulty|␠access|1 1 1 1
2|␠access␠the␠resources␠they|␠to|␠to|␠resources|␠educational|1 1 1 1
3|␠need.␠This␠is|.|␠institutions|␠students|␠has|1 1 1 1

### A8802 ␠been␠never␠been␠been␠able␠to␠to␠access␠to␠resources␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠never|␠been|␠been|1 1 1 1
2|␠access␠the␠resources␠they|␠able|␠to|␠to|␠access|1 1 1 1
3|␠need.␠This␠is|␠to|␠resources|␠the|␠of|1 1 1 1

### B8801 ␠been␠a␠been␠been␠in␠to␠to␠the␠traditional,␠of␠school 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠a|␠been|␠been|2 2 2 2
2|␠access␠the␠resources␠they|␠in|␠to|␠to|␠the|2 2 2 2
3|␠need.␠This␠is|␠traditional|,|␠of|␠school|1 2 2 2

 cut ␠been,␠theed · ,,↵ed · ,,,ed

### B8802 ␠been␠to␠a␠to␠a␠school␠a␠to␠a.␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠to|␠a|␠to|4 4 1 1
2|␠access␠the␠resources␠they|␠a|␠school|␠a|␠to|4 1 1 1
3|␠need.␠This␠is|␠a|.|␠a|␠to|4 1 1 1

 cut ␠been␠of␠as␠in · ␠the␠of␠or. · ␠The␠of␠(.

### C8801 ␠been␠to␠their␠to␠the␠the.␠the.␠The.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠to|␠their|␠to|1 1 1 1
2|␠access␠the␠resources␠they|␠the|␠the|.|␠the|1 1 1 1
3|␠need.␠This␠is|.|␠The|.|␠the|1 1 1 1

 offplan ␠been␠been␠toed · ␠out␠by␠by␠to · ␠access␠The,␠the

 swap ␠been␠to␠a␠to · ␠the␠the.␠the · ...␠the

 cut ␠been␠been␠to. · ␠TheS,. · ␠.,.

### C8802 ␠beeneded,␠but␠anding,␠and␠theying, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|ed|ed|,|4 4 4 1
2|␠access␠the␠resources␠they|␠but|␠and|ing|,|4 4 4 1
3|␠need.␠This␠is|␠and|␠they|ing|,|4 4 4 1

 offplan ␠been␠toed, · ␠and␠theing, · ␠and␠theing,

 swap ␠beeneded, · ␠but␠anding, · ␠and␠theying,

 cut ␠beenbeded, · ␠andeding, · ␠andeding,

### D8801 ␠been␠the␠to␠not␠the␠the␠the␠and␠the.␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠the|␠to|␠not|2 2 2 2
2|␠access␠the␠resources␠they|␠the|␠the|␠the|␠and|2 2 2 2
3|␠need.␠This␠is|␠the|.|␠the|␠and|2 2 2 2

 cut ␠been␠the,, · ,,,, · ␠and,,,

### D8802 ␠been␠been␠difficulty␠to␠access␠in␠the␠in␠the␠traditional␠era, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠been|␠difficulty|␠to|1 1 1 1
2|␠access␠the␠resources␠they|␠access|␠in|␠the|␠in|4 1 1 1
3|␠need.␠This␠is|␠the|␠traditional|␠era|,|1 1 1 1

 cut ␠been了␠difficulty␠be · ␠ableto␠access␠be · ␠ato␠education␠be

### E8801 ␠been,,␠difficulty␠in␠in,,␠and,., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|,|,|␠difficulty|2 2 1 2
2|␠access␠the␠resources␠they|␠in|␠in|,|,|2 2 1 2
3|␠need.␠This␠is|␠and|,|.|,|2 2 1 2

 offplan ␠been␠been␠been␠difficulty · ␠to␠to␠to␠to · ␠the␠to.,

 swap ␠been␠to,␠to · ,,,, · ␠and␠to,,

 cut ␠beeneng學, · ␠andeng學␠the · ␠traditionaleng學,

### E8802 ␠been␠lacked␠to␠been␠able了␠to␠be␠able␠students␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠otherwise␠been␠unable␠to|␠been|␠lacked|␠to|␠been|4 4 4 4
2|␠access␠the␠resources␠they|␠able|了|␠to|␠be|4 4 4 4
3|␠need.␠This␠is|␠able|␠students|␠to|␠be|4 4 4 4

 offplan ␠been不上␠been␠been · ␠able学校␠to␠be · ␠able的学生␠to␠be

 swap ␠been␠lacked␠to␠been · ␠able了␠to␠be · ␠able␠students␠to␠be

 cut ␠been）␠to␠be · ␠unable）␠to␠be · ␠able）␠to␠be

## 20 GUM_interview_ants-25 

输入 Me and a studymate were keeping a lot of animals during our 

原生 ␠summer␠vacation.␠We␠were␠very␠excited␠to␠see␠the␠animals␠and 

原文 ␠studies,␠from␠beetles,␠to␠butterflies␠and␠mantids,

### A8801 ␠summer␠time␠time␠period.␠and␠of␠was␠very␠keeping␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|␠time|␠time|␠period|1 1 1 1
2|␠were␠very␠excited␠to|.|␠and|␠of|␠was|1 1 1 1
3|␠see␠the␠animals␠and|␠very|␠keeping|␠of|␠to|1 1 1 1

### A8802 ␠summer..␠we␠were␠had␠we␠of␠them␠the␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|.|.|␠we|1 1 1 1
2|␠were␠very␠excited␠to|␠were|␠had|␠we|␠of|1 1 1 1
3|␠see␠the␠animals␠and|␠them|␠the|␠a|␠of|1 1 1 1

### B8801 ␠summer␠vacation␠We␠We␠had,␠a␠the,␠a␠of␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|␠vacation|␠We|␠We|2 2 2 2
2|␠were␠very␠excited␠to|␠had|,|␠a|␠the|2 2 2 2
3|␠see␠the␠animals␠and|,|␠a|␠of|␠a|2 2 2 2

 cut ␠summer.␠weekime · ,␠was␠saided · ␠the,␠saided

### B8802 ␠summer.␠␠and␠we␠was␠a␠was␠a␠a␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|.|␠|␠and|4 1 1 1
2|␠were␠very␠excited␠to|␠we|␠was|␠a|␠was|4 1 1 1
3|␠see␠the␠animals␠and|␠a|␠a|␠a|␠was|4 4 1 1

 cut ␠summer... · ␠We␠of␠was␠was · ␠very␠of..

### C8801 ␠summer␠summer.␠and␠we␠.␠I.␠kept.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|␠summer|.|␠and|1 1 1 1
2|␠were␠very␠excited␠to|␠we|␠|.|␠I|2 1 1 1
3|␠see␠the␠animals␠and|.|␠kept|.|␠the|2 1 1 1

 offplan ␠summer.␠␠ · 1␠␠was␠were · ␠␠.␠

 swap ␠summer␠summer.␠and · ␠we␠.␠I · .␠kept.␠the

 cut ␠summer␠day.. · ␠We... · ␠We...

### C8802 ␠summer␠timeing,␠and␠we␠and,␠we,ed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|␠time|ing|,|4 1 1 1
2|␠were␠very␠excited␠to|␠and|␠we|␠and|,|4 1 1 1
3|␠see␠the␠animals␠and|␠we|,|ed|,|4 4 4 1

 offplan ␠summer... · ␠We␠I.. · ␠We␠We↵↵↵↵

 swap ␠summer␠time␠in, · ␠and.␠and, · ␠we␠we␠we,

 cut ␠summer␠timeing, · ␠and␠anding, · ␠andinging,

### D8801 ␠.␠␠and␠we␠was␠␠and␠and␠were␠were␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠|.|␠|␠and|2 2 2 2
2|␠were␠very␠excited␠to|␠we|␠was|␠|␠and|2 2 2 2
3|␠see␠the␠animals␠and|␠and|␠were|␠were|␠and|2 2 2 2

 cut ␠␠season（. · ␠␠wasは␠ · ␠were␠␠␠

### D8802 ␠vacation␠study␠period␠the␠other␠was␠was␠were␠the，␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠vacation|␠study|␠period|␠the|1 1 1 1
2|␠were␠very␠excited␠to|␠other|␠was|␠was|␠were|1 1 1 1
3|␠see␠the␠animals␠and|␠the|，|␠was|␠the|1 1 1 1

 cut ␠summertime␠period␠i · ␠was␠was␠wasu · ␠was␠wasuu

### E8801 ␠␠study暑假,␠and␠我们␠␠␠was␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠|␠study|暑假|,|2 2 1 2
2|␠were␠very␠excited␠to|␠and|␠|我们|␠|2 2 1 2
3|␠see␠the␠animals␠and|␠|␠was|␠|␠|2 2 1 2

 offplan ␠␠vacation暑假␠ · ␠.，␠ · ␠␠␠␠

 swap ␠␠study暑假, · ␠and␠␠␠ · 1␠was␠␠

 cut ␠␠schoolstudy␠ · ␠andse我們␠ · ␠were␠學␠

### E8802 ␠summerweek␠to␠be␠a）␠to␠be␠adidn␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠summer␠vacation.␠We|␠summer|week|␠to|␠be|4 4 4 4
2|␠were␠very␠excited␠to|␠a|）|␠to|␠be|4 4 4 4
3|␠see␠the␠animals␠and|␠a|didn|␠to|␠be|4 4 4 4

 offplan ␠summer暑假␠period␠be · cas␠�␠to␠be · ␠a␠�␠to␠be

 swap ␠summer军训␠to␠be · ␠a，␠to␠be · ␠a␠�␠to␠be

 cut ␠summer�␠to␠be · ␠a�␠to␠be · ␠a）␠to␠be

## 21 GUM_voyage_cuba-31 

输入 It is important to note that there is also a departure tax of CUC 25, 

原生 000␠per␠year␠for␠each␠of␠the␠first␠1 

原文 ␠to␠be␠paid␠in␠cash␠when␠departing␠Cuba␠by␠airplane;␠this

### A8801 0␠the␠of␠of␠the␠the␠of␠of␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠the|␠of|␠of|1 1 1 1
2|␠year␠for␠each␠of|␠the|␠the|␠of|␠of|1 1 1 1
3|␠the␠first␠1|␠of|␠of|␠of|␠of|1 1 1 1

### A8802 0␠which␠the␠the␠tax␠is␠is␠of␠␠␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠which|␠the|␠the|1 1 1 1
2|␠year␠for␠each␠of|␠tax|␠is|␠is|␠of|1 1 1 1
3|␠the␠first␠1|␠|␠|␠the|␠of|1 1 1 1

### B8801 0␠the␠␠be␠the,␠␠the␠␠of␠␠tax 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠the|␠|␠be|2 2 2 2
2|␠year␠for␠each␠of|␠the|,|␠|␠the|2 1 2 2
3|␠the␠first␠1|␠|␠of|␠|␠tax|2 1 2 2

 cut 0␠␠é · ,,␠é · ,␠␠é

### B8802 0␠␠␠which␠is␠is␠␠is␠.␠␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠|␠|␠which|1 1 1 1
2|␠year␠for␠each␠of|␠is|␠is|␠|␠is|1 1 1 1
3|␠the␠first␠1|␠|.|␠|␠is|1 1 1 1

 cut 0␠of␠(. · ␠)␠of). · ␠A␠of␠(␠(

### C8801 00␠␠which␠is␠be␠the␠the␠tax␠␠tax␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|0|␠|␠which|1 1 1 1
2|␠year␠for␠each␠of|␠is|␠be|␠the|␠the|1 1 1 1
3|␠the␠first␠1|␠tax|␠|␠tax|␠the|1 1 1 1

 offplan 0␠is0␠ · 00␠␠ · 10␠␠

 swap 00␠␠which · ␠is␠be␠the␠the · ␠tax␠␠tax␠the

 cut 0␠␠. · ␠␠␠. · ␠␠␠␠

### C8802 0␠fored,␠which␠theed,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠for|ed|,|4 1 1 1
2|␠year␠for␠each␠of|␠which|␠the|ed|,|4 4 1 1
3|␠the␠first␠1|␠and|␠the|ed|,|4 4 1 1

 offplan 0␠fored, · ␠which␠theed, · ␠and␠the␠and,

 swap 0␠fored, · ␠which␠theed, · ␠and␠theed,

 cut 0éed, · ␠whichéed, · ␠andéed,

### D8801 0␠which␠␠and␠␠the␠␠is␠␠be␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠which|␠|␠and|2 2 2 2
2|␠year␠for␠each␠of|␠|␠the|␠|␠is|2 2 2 2
3|␠the␠first␠1|␠|␠be|␠|␠|2 2 2 2

 cut 0ée,, · ␠fromé,, · ␠fromé,,

### D8802 01␠␠the␠amount␠for␠of␠1␠the␠of␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|1|␠|␠the|3 3 1 1
2|␠year␠for␠each␠of|␠amount|␠for|␠of|␠|1 1 1 1
3|␠the␠first␠1|1|␠the|␠of|␠|1 1 1 1

 cut 0,␠␠be · ␠theted␠be · ␠thet␠tax␠be

### E8801 0␠from税,␠which␠to税,␠is␠is纳税人, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|0|␠from|税|,|2 2 1 2
2|␠year␠for␠each␠of|␠which|␠to|税|,|2 2 1 2
3|␠the␠first␠1|␠is|␠is|纳税人|,|2 2 1 2

 offplan 0␠is税, · ␠which␠is税␠ · 1␠is␠tax␠

 swap 0␠from税, · ␠which␠to税, · ␠is␠is纳税人,

 cut 0é國␠ · 1é國␠ · 1␠␠the␠

### E8802 ␠which0␠to␠VAT␠rates␠VAT␠to␠VAT␠rates。↵␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000␠per|␠which|0|␠to|␠VAT|4 4 1 1
2|␠year␠for␠each␠of|␠rates|␠VAT|␠to|␠VAT|1 1 1 1
3|␠the␠first␠1|␠rates|。↵|␠to|␠be|4 4 1 1

 offplan ␠which␠C␠to␠VAT · ␠the。␠to␠VAT · ␠the。␠to␠be

 swap ␠which0␠to␠VAT · ␠rates␠VAT␠to␠VAT · ␠rates。↵␠to␠VAT

 cut ␠which�␠theernational · ␠tax�␠theernational · ␠tax�␠the␠be

## 22 GUM_whow_quidditch-28 

输入 The creators of Muggle Quidditch thought that it was worth too many 

原生 ␠hours␠of␠work␠to␠make␠a␠game␠that␠was␠not␠fun. 

原文 ␠points␠so␠changed␠the␠value␠of␠the␠snitch␠for␠muggle

### A8801 ␠people␠to␠of␠to␠play␠play␠the␠to␠get␠game␠of␠game 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠people|␠to|␠of|␠to|1 1 1 1
2|␠make␠a␠game␠that|␠play|␠play|␠the|␠to|1 1 1 1
3|␠was␠not␠fun.|␠get|␠game|␠of|␠game|1 1 1 1

### A8802 ␠hours␠of␠the␠of␠making␠to␠to␠to␠make␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠hours|␠of|␠the|␠of|1 1 1 1
2|␠make␠a␠game␠that|␠making|␠to|␠to|␠to|1 1 1 1
3|␠was␠not␠fun.|␠make|␠and|␠the|␠of|1 1 1 1

### B8801 ,␠to␠to␠try,␠a,␠a,,,␠game 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|,|␠to|␠to|␠try|2 2 2 2
2|␠make␠a␠game␠that|,|␠a|,|␠a|2 2 2 2
3|␠was␠not␠fun.|,|,|,|␠game|2 2 2 2

 cut ␠people␠stars␠pointsions · ,,␠toions · ,,,ions

### B8802 ␠people.␠the␠to␠make.␠a␠to␠to.␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠people|.|␠the|␠to|4 4 1 1
2|␠make␠a␠game␠that|␠make|.|␠a|␠to|4 4 1 1
3|␠was␠not␠fun.|␠to|.|␠a|␠was|4 1 1 1

 cut ␠people␠of.. · ____well.↵. · ____↵↵.

### C8801 ␠hours..␠and␠they..␠they...␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠hours|.|.|␠and|1 1 1 1
2|␠make␠a␠game␠that|␠they|.|.|␠they|2 1 1 1
3|␠was␠not␠fun.|.|.|.|␠they|2 1 1 1

 offplan ␠hours.␠games␠the · ␠game␠of␠of␠of · ↵↵↵↵,.

 swap ␠hours..␠and · ␠they␠it.␠they · ...␠they

 cut ␠hours␠of.. · ␠A... · ␠effort.↵.

### C8802 ␠hours␠toers,␠so␠theers,␠a␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠hours|␠to|ers|,|4 1 1 1
2|␠make␠a␠game␠that|␠so|␠the|ers|,|4 4 4 1
3|␠was␠not␠fun.|␠a|␠the|ers|,|4 4 4 1

 offplan ␠hours␠toers␠to · ␠make␠Qu␠a, · ␠but␠a␠a,

 swap ␠hours␠toers, · ␠so␠theers, · ␠a␠theers,

 cut ␠hourssers, · ␠soinging, · ␠andinging,

### D8801 ␠people␠to␠to␠and␠to␠the␠␠and␠to␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠people|␠to|␠to|␠and|2 2 2 2
2|␠make␠a␠game␠that|␠to|␠the|␠|␠and|2 2 2 2
3|␠was␠not␠fun.|␠to|␠the|,|␠and|2 2 2 2

 cut ␠people␠to,, · ␠and␠the,, · ␠and␠the,,

### D8802 ␠hours，␠to␠to␠make，．␠to␠make␠a．␠Qu 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠hours|，|␠to|␠to|1 1 1 1
2|␠make␠a␠game␠that|␠make|，|．|␠to|1 1 1 1
3|␠was␠not␠fun.|␠make|␠a|．|␠Qu|1 1 1 1

 cut ␠hours的ingag · ood了的ag · reed了了ag

### E8801 ␠people␠Qu␠Qu␠to␠be␠Qu␠Qu,␠and␠Qu.␠Qu 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠people|␠Qu|␠Qu|␠to|2 2 2 2
2|␠make␠a␠game␠that|␠be|␠Qu|␠Qu|,|2 2 2 2
3|␠was␠not␠fun.|␠and|␠Qu|.|␠Qu|2 2 1 2

 offplan ,␠to's␠and · ␠to␠the,, · ␠to␠the,␠and

 swap ␠people␠Qu␠Qu␠to · ␠be␠Qu␠Qu, · ␠and␠Qu.␠Qu

 cut ␠peopleucky家's · ␠timeuckym, · ␠soucky␠the␠the

### E8802 ␠hours␠didn␠to␠be␠a␠But␠to␠be␠a␠more␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠hours␠of␠work␠to|␠hours|␠didn|␠to|␠be|4 4 4 4
2|␠make␠a␠game␠that|␠a|␠But|␠to|␠be|4 4 4 4
3|␠was␠not␠fun.|␠a|␠more|␠to|␠be|4 4 4 4

 offplan ␠hours，␠to…↵↵↵↵ · 答案，␠to␠be · ␠spent，␠to␠be

 swap ␠hours␠didn␠to␠be · ␠a␠you␠to␠be · ␠a␠talented␠to␠be

 cut ␠hours�␠to␠be · ␠a�␠to␠be · ␠aowl␠to␠be

## 23 GUM_voyage_york-32 

输入 If you are only visiting for the day but staying until late 

原生 ,␠you␠can␠use␠the␠"Stay"␠button␠to␠stay␠in 

原文 ␠evening,␠you␠will␠need␠to␠use␠a␠city␠centre␠car␠park

### A8801 ␠at␠you␠night␠night,␠you␠of␠night␠can␠you␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|␠at|␠you|␠night|␠night|1 1 1 1
2|␠the␠"Stay"|,|␠you|␠of|␠night|1 1 1 1
3|␠button␠to␠stay␠in|␠can|␠you|␠of|␠to|1 1 1 1

### A8802 ,,,␠you␠can␠can␠you␠of␠a␠the␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|,|,|␠you|1 1 1 1
2|␠the␠"Stay"|␠can|␠can|␠you|␠of|1 1 1 1
3|␠button␠to␠stay␠in|␠a|␠the|␠a|␠of|1 1 1 1

### B8801 ,␠you,␠the,,,␠can,,,␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|␠you|,|␠the|2 2 2 2
2|␠the␠"Stay"|,|,|,|␠can|2 2 2 2
3|␠button␠to␠stay␠in|,|,|,|␠it|2 2 2 2

 cut ,,␠ing · ␠the,␠ising · ␠the,↵↵ing

### B8802 ,,␠␠to␠what,␠,␠␠a␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|,|␠|␠to|4 1 1 1
2|␠the␠"Stay"|␠what|,|␠|,|4 1 1 1
3|␠button␠to␠stay␠in|␠|␠a|␠|␠|1 1 1 1

 cut ,,,, · ␠you␠of␠is␠is · ␠a␠of␠is.

### C8801 ,␠the,␠and␠you␠have,␠you␠can,,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|␠the|,|␠and|1 1 1 1
2|␠the␠"Stay"|␠you|␠have|,|␠you|1 1 1 1
3|␠button␠to␠stay␠in|␠can|,|,|␠you|1 1 1 1

 offplan ,␠the,, · ␠the␠have,␠the · ,,,␠you

 swap ,␠the,␠and · ␠you,,␠you · ,,,␠you

 cut ,,,, · ␠what,,, · ␠is,,,

### C8802 ,␠youing,␠oringing,␠oringing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|␠you|ing|,|4 4 1 1
2|␠the␠"Stay"|␠or|ing|ing|,|4 1 1 1
3|␠button␠to␠stay␠in|␠or|ing|ing|,|4 1 1 1

 offplan ,␠youing, · ␠or␠a␠you, · ␠what␠a␠you,

 swap ,␠youing, · ␠oringing, · ␠oringing,

 cut ,inging, · ␠oringing, · ␠whatinging,

### D8801 ,␠the␠␠and␠␠the␠␠are␠the␠the␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|␠the|␠|␠and|2 2 2 2
2|␠the␠"Stay"|␠|␠the|␠|␠are|2 2 2 2
3|␠button␠to␠stay␠in|␠the|␠the|␠|␠and|2 2 2 2

 cut ,,␠, · ␠␠the,, · ␠,,,

### D8802 ,1␠Sunday,␠you␠a␠you␠you␠have␠to␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|1|␠Sunday|,|1 1 1 1
2|␠the␠"Stay"|␠you|␠a|␠you|␠you|1 1 1 1
3|␠button␠to␠stay␠in|␠have|␠to|␠the|␠the|1 1 1 1

 cut ,，dayi · ␠can的you␠be · ␠more的␠the↵↵

### E8801 ,,你,可以,,,,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|,|,|你|,|2 2 1 2
2|␠the␠"Stay"|可以|,|,|,|2 1 1 2
3|␠button␠to␠stay␠in|,|,|,|,|2 2 1 2

 offplan ,,↵,↵, · ␠and␠your␠might␠ · 1␠is␠stayed␠

 swap ,,你, · 的,,, · 要,,,

 cut ,ai國, · ␠you,國, · ␠,國,

### E8802 ␠at␠weekends␠to␠be␠able你␠to␠be␠able你␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠you␠can␠use|␠at|␠weekends|␠to|␠be|4 4 4 4
2|␠the␠"Stay"|␠able|你|␠to|␠be|4 4 4 4
3|␠button␠to␠stay␠in|␠able|你|␠to|␠be|4 4 4 4

 offplan ␠at你␠to…↵↵↵↵ · What你␠to␠be · ␠a，␠to…↵↵↵↵

 swap ␠night␠weekends␠to␠be · ␠able你␠to␠be · ␠there你␠to␠be

 cut ␠at）to,Yes · ␠a）␠to␠be · ␠a）␠to␠be

## 24 GUM_textbook_stats-28 

输入 When a data set has an even number of data values, the median is equal to the 

原生 ␠average␠of␠the␠two␠middle␠values.␠If␠the␠data␠set␠has 

原文 ␠average␠of␠the␠two␠middle␠values␠when␠the␠data␠are␠arranged␠in

### A8801 ␠average␠average␠value␠value␠of␠the␠data␠values.␠the␠of␠data 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠average|␠value|␠value|1 1 1 1
2|␠middle␠values.␠If|␠of|␠the|␠data|␠values|1 1 1 1
3|␠the␠data␠set␠has|.|␠the|␠of|␠data|1 1 1 1

### A8802 ␠average␠(th␠of␠the␠the␠the␠values).\.␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠(|th|␠of|1 1 1 1
2|␠middle␠values.␠If|␠the|␠the|␠the|␠values|1 1 1 1
3|␠the␠data␠set␠has|).\|.|␠the|␠of|1 1 1 1

### B8801 ␠average␠mean␠of␠mean..␠values␠The␠median␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠mean|␠of|␠mean|1 2 2 2
2|␠middle␠values.␠If|.|.|␠values|␠The|2 2 2 2
3|␠the␠data␠set␠has|␠median|␠of|␠of|␠of|1 1 2 2

 cut ␠average␠mean␠value␠value · ...␠of · ↵↵␠␠'s

### B8802 ␠average␠of␠the␠of..␠the␠and␠the␠the␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠of|␠the|␠of|1 1 1 1
2|␠middle␠values.␠If|.|.|␠the|␠and|1 1 1 1
3|␠the␠data␠set␠has|␠the|␠the|␠the|␠is|1 1 1 1

 cut ␠average␠of.. · ␠-␠of␠. · ␠-␠of␠-.

### C8801 ␠mean␠of␠of␠mean...␠the␠answer␠median␠of␠mean 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠mean|␠of|␠of|␠mean|1 1 1 1
2|␠middle␠values.␠If|.|.|.|␠the|1 1 1 1
3|␠the␠data␠set␠has|␠answer|␠median|␠of|␠mean|4 1 1 1

 offplan ␠average␠of␠of␠of · ␠the␠values␠values. · ␠(.␠.

 swap ␠mean␠of␠of␠mean · .␠and.␠the · ␠answer␠median␠of␠mean

 cut ␠average␠the␠value. · ␠True_␠the. · ␠True.␠the.

### C8802 ␠average␠of␠of␠value..␠in,␠true.␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠of|␠of|␠value|4 1 1 1
2|␠middle␠values.␠If|.|.|␠in|,|1 1 1 1
3|␠the␠data␠set␠has|␠true|.|␠and|,|4 1 1 1

 offplan ␠average␠of␠of␠of · ␠the␠values␠of. · ␠-.\.\.\

 swap ␠average␠of␠of␠value · ..␠and, · ␠is␠the␠the,

 cut ␠averagethed, · ␠andthed, · ␠andedianed,

### D8801 ␠average␠of␠(␠of␠the␠The␠The.␠The␠the␠The␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠of|␠(|␠of|2 2 2 2
2|␠middle␠values.␠If|␠the|␠The|␠The|.|2 2 2 2
3|␠the␠data␠set␠has|␠The|␠the|␠The|␠is|2 2 2 2

 cut ␠average␠value.␠of · ␠the␠the↵↵. · ␠↵↵↵↵↵

### D8802 ␠average␠value␠of␠the␠two␠values␠values␠The␠median.␠value␠value 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠value|␠of|␠the|1 1 1 1
2|␠middle␠values.␠If|␠two|␠values|␠values|␠The|1 1 1 1
3|␠the␠data␠set␠has|␠median|.|␠value|␠value|1 1 1 1

 cut ␠averagesum␠of↵↵ · A↵↵↵↵↵↵ · B↵↵↵↵↵↵

### E8801 ␠average␠of值␠of␠the.␠values␠values...␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|␠of|值|␠of|2 2 1 2
2|␠middle␠values.␠If|␠the|.|␠values|␠values|2 2 2 2
3|␠the␠data␠set␠has|.|.|.|␠of|2 2 1 2

 offplan ␠average␠ofmean␠of · ␠the␠values␠values␠ · 1..␠the

 swap ␠average␠of值␠of · ␠the.␠values␠values · ␠values..␠the

 cut ␠average␠value值␠value · ..↵␠the. · ␠median.␠the␠value

### E8802 ␠averageaverage␠to␠average␠value␠the␠to␠of␠the␠values␠values␠data 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠average␠of␠the␠two|␠average|average|␠to|␠average|4 4 1 4
2|␠middle␠values.␠If|␠value|␠the|␠to|␠of|4 4 4 4
3|␠the␠data␠set␠has|␠the|␠values|␠values|␠data|4 4 4 4

 offplan ␠average␠of␠average␠of · ␠the␠data␠values␠values · .\␠The␠to.\

 swap ␠averageaverage␠to␠value · ␠ofx␠to␠of · ␠the␠data␠values␠data

 cut ␠averageSUM␠to␠average · ␠of␠x␠to␠be · ␠the�␠to␠be

## 25 GUM_interview_mcguire-30 

输入 Browsing the catalog, I find that the quality of the spoken 

原生 ␠language␠is␠very␠good.␠I␠am␠not␠sure␠if␠this␠is 

原文 ␠audio␠varies␠greatly␠from␠text␠to␠text␠or␠even␠from␠chapter␠to

### A8801 ␠language␠is␠is␠is␠very␠very␠of␠the␠the␠the␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠is|␠is|␠is|1 1 1 1
2|.␠I␠am␠not|␠very|␠very|␠of|␠the|1 1 1 1
3|␠sure␠if␠this␠is|␠the|␠the|␠of|␠of|1 1 1 1

### A8802 ␠language␠written␠is␠of␠great␠great␠great␠of␠the␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠written|␠is|␠of|1 1 1 1
2|.␠I␠am␠not|␠great|␠great|␠great|␠of|1 1 1 1
3|␠sure␠if␠this␠is|␠the|␠and|␠the|␠of|1 1 1 1

### B8801 ␠language␠is␠is␠not␠as␠I.␠the␠as␠as.␠level 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠is|␠is|␠not|2 2 2 2
2|.␠I␠am␠not|␠as|␠I|.|␠the|2 2 2 2
3|␠sure␠if␠this␠is|␠as|␠as|.|␠level|2 2 2 2

 cut ␠language␠English␠␠is · ␠the..ed · .,␠ed

### B8802 ␠language␠a␠a␠is␠in␠a␠a␠is␠in␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠a|␠a|␠is|1 1 1 1
2|.␠I␠am␠not|␠in|␠a|␠a|␠is|4 4 4 1
3|␠sure␠if␠this␠is|␠in|␠a|␠a|␠is|4 4 1 1

 cut ␠language␠of␠is␠is · ␠very... · ␠.␠of␠is.

### C8801 ␠language␠is␠of␠is␠very␠I.␠is.␠.␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠is|␠of|␠is|1 1 1 1
2|.␠I␠am␠not|␠very|␠I|.|␠is|1 1 1 1
3|␠sure␠if␠this␠is|.|␠|.|␠is|1 1 1 1

 offplan ␠language's␠is␠is · ␠very␠in.␠ · 1..␠

 swap ␠language␠is␠of␠is · ␠very␠.␠is · .␠.␠is

 cut ␠languageS␠is. · ␠... · ␠.,.

### C8802 ␠language␠have␠is,␠in␠of␠and,␠and␠ofed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠have|␠is|,|4 1 1 1
2|.␠I␠am␠not|␠in|␠of|␠and|,|4 4 4 1
3|␠sure␠if␠this␠is|␠and|␠of|ed|,|4 1 4 1

 offplan ␠language␠is␠is␠in · ␠the␠lower␠and. · ␠The1␠the.

 swap ␠language␠have␠is, · ␠in,ed, · ␠and␠theed,

 cut ␠language␠ising, · ␠the,ing, · ␠and,ing,

### D8801 ␠language␠is␠is␠is␠a␠a␠I␠is␠a␠the.␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠is|␠is|␠is|2 2 2 2
2|.␠I␠am␠not|␠a|␠a|␠I|␠is|2 2 2 2
3|␠sure␠if␠this␠is|␠a|␠the|.|␠is|2 2 2 2

 cut ␠language␠is␠is␠is · ␠a.,. · ␠a.,.

### D8802 ␠language␠is␠is␠in␠the␠lower␠level␠the␠more␠of␠level␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠is|␠is|␠in|1 1 1 1
2|.␠I␠am␠not|␠the|␠lower|␠level|␠the|1 1 1 1
3|␠sure␠if␠this␠is|␠more|␠of|␠level|␠I|1 1 1 1

 cut ␠language語␠languageing · ␠is␠is␠isi · .is.i

### E8801 ,␠language作品,␠is␠of作品,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|,|␠language|作品|,|2 2 1 2
2|.␠I␠am␠not|␠is|␠of|作品|,|2 2 1 2
3|␠sure␠if␠this␠is|␠and|,|,|,|2 2 1 2

 offplan ,␠is,www, · ␠of␠of's, · ␠is␠is,www,

 swap ,␠language作品, · ␠is␠is作品, · ␠and,,,

 cut ,ai語␠ · ␠isai語␠ · ␠isai語␠

### E8802 ␠language␠Chinese␠to␠be␠very␠its␠to␠be␠very她␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠language␠is␠very␠good|␠language|␠Chinese|␠to|␠be|4 4 4 4
2|.␠I␠am␠not|␠very|␠its|␠to|␠be|4 4 4 4
3|␠sure␠if␠this␠is|␠very|她|␠to|␠be|4 4 4 4

 offplan ␠language␠�␠to␠be · ␠a␠�␠to␠be · ␠aChinese␠to␠be

 swap ␠language《␠to␠be · ␠a␠you␠to␠be · ␠a␠spoken␠to␠be

 cut ␠language�␠to␠be · ␠a.She␠to␠be · ␠a.She␠to␠be

## 26 GUM_news_questionnaire-12 

输入 A leaked internal letter seen by Sky News says "failure to return the questionnaire without reasonable explanation may result in an individual's 

原生 ␠name␠being␠removed␠from␠the␠list␠of␠candidates␠for␠the␠next␠election 

原文 ␠asylum␠claim␠being␠withdrawn␠in␠line␠with␠the␠published␠policy",␠but

### A8801 ␠name␠or␠of␠being␠removed␠removed␠of".↵Does␠you␠of's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠or|␠of|␠being|1 1 1 1
2|␠the␠list␠of␠candidates|␠removed|␠removed|␠of|".↵|1 1 1 1
3|␠for␠the␠next␠election|Does|␠you|␠of|'s|1 1 1 1

### A8802 ␠name␠being␠being␠of␠the␠in␠the␠of␠the.↵␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠being|␠of|1 1 1 1
2|␠the␠list␠of␠candidates|␠the|␠in|␠the|␠of|1 1 1 1
3|␠for␠the␠next␠election|␠the|.↵|␠the|␠of|1 1 1 1

### B8801 ␠name␠being␠being␠being␠removed␠in␠on␠removed␠from␠from".↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠being|␠being|2 2 2 2
2|␠the␠list␠of␠candidates|␠removed|␠in|␠on|␠removed|2 2 2 2
3|␠for␠the␠next␠election|␠from|␠from|".↵|␠the|2 1 1 1

 cut ␠name␠ID␠accountation · ,,"ed · .,␠saided

### B8802 ␠name␠being␠a␠being␠removed␠for␠a␠in␠the."↵␠a␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠a|␠being|1 1 1 1
2|␠the␠list␠of␠candidates|␠removed|␠for|␠a|␠in|4 1 1 1
3|␠for␠the␠next␠election|␠the|."↵|␠a|␠in|1 1 1 1

 cut ␠name␠level"i · .↵␠of␠is. · ␠A␠of␠(␠(

### C8801 ␠name␠being␠being␠being␠removed␠removed".↵␠and␠"␠␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠being|␠being|1 1 1 1
2|␠the␠list␠of␠candidates|␠removed|␠removed|".↵|␠and|1 1 1 1
3|␠for␠the␠next␠election|␠"|␠|␠the|␠the|2 1 1 1

 offplan ␠name␠being␠being␠being · ␠removed␠removed␠removed␠used · """.↵␠as

 swap ␠name␠being␠being␠being · ␠removeded".↵␠and · ␠"␠the␠the␠the

 cut ␠name␠of␠the. · ␠""␠of. · ␠...

### C8802 ␠name␠beinged,".↵".↵ed,␠the␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|ed|,|4 1 1 1
2|␠the␠list␠of␠candidates|".↵|".↵|ed|,|4 1 4 1
3|␠for␠the␠next␠election|␠the|␠the|ers|,|4 4 4 1

 offplan ␠name␠beinged␠status · ,␠the␠for".↵ · The␠is␠a,

 swap ␠name␠beingation, · ␠or␠theed, · ␠or␠theed,

 cut ␠nameageding. · ␠"."↵ing, · ␠the␠ising,

### D8801 ␠name␠being␠being␠being␠removed␠in␠(␠or␠in".↵"␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠being|␠being|2 2 2 2
2|␠the␠list␠of␠candidates|␠removed|␠in|␠(|␠or|2 2 2 2
3|␠for␠the␠next␠election|␠in|".↵|"|␠and|2 2 2 2

 cut ␠name␠being␠(␠being · )""" · ␠""""

### D8802 ␠name␠being␠status␠being␠removed␠removed␠in␠the␠database1␠system␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠status|␠being|1 1 1 1
2|␠the␠list␠of␠candidates|␠removed|␠removed|␠in|␠the|1 1 1 1
3|␠for␠the␠next␠election|␠database|1|␠system|␠|1 1 1 1

 cut ␠name"␠rights␠be · ␠taken↵ed↵ · What↵'si

### E8801 ␠name␠being被␠being␠removed,,␠removed,␠from,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|被|␠being|2 2 1 2
2|␠the␠list␠of␠candidates|␠removed|,|,|␠removed|2 2 1 2
3|␠for␠the␠next␠election|,|␠from|,|,|2 2 1 2

 offplan ␠name␠being␠being␠being · ␠removed␠in␠removed␠ · 1␠.↵↵␠

 swap ␠name␠being␠being␠being · ␠removed␠removed␠removed␠removed · ␠removed␠from"␠the

 cut ␠nameai員, · ␠theaim, · ␠andai員,

### E8802 ␠name␠being␠being␠being␠removed␠deleted␠to␠be␠removed␠deleted␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠name␠being␠removed␠from|␠name|␠being|␠being|␠being|4 4 1 4
2|␠the␠list␠of␠candidates|␠removed|␠deleted|␠to|␠be|4 4 4 4
3|␠for␠the␠next␠election|␠removed|␠deleted|␠to|␠be|4 4 4 4

 offplan ␠name姓名␠being␠being · ␠removed删除␠to␠removed · 删除␠deleted␠to".↵

 swap ␠name␠being␠being␠being · ␠removed␠deleted␠to␠be · ␠removed␠deleted␠to␠be

 cut ␠nameCN's␠be · ␠removed�␠being␠be · ␠removedhxng␠be

## 27 GUM_voyage_thailand-42 

输入 Monks are an integral part of Buddhism in Thailand, and Thai men are generally expected 

原生 ␠to␠be␠respectful␠of␠the␠monks.␠However,␠there␠are␠some 

原文 ␠to␠spend␠a␠certain␠amount␠of␠time␠living␠as␠a␠monk␠at

### A8801 ␠to␠to␠to␠to␠their␠their␠the␠their␠monk␠and␠monk␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠to|␠to|␠to|1 1 1 1
2|␠the␠monks.␠However|␠their|␠their|␠the|␠their|1 1 1 1
3|,␠there␠are␠some|␠monk|␠and|␠monk|␠to|1 1 1 1

### A8802 ␠to␠to␠to␠to␠be␠and␠their␠to␠be␠to.␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠to|␠to|␠to|1 1 1 1
2|␠the␠monks.␠However|␠be|␠and|␠their|␠to|1 1 1 1
3|,␠there␠are␠some|␠be|␠to|.|␠of|1 1 1 1

### B8801 ␠to␠be␠to␠be␠in..␠the␠monastery␠of.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠be|␠to|␠be|2 1 2 2
2|␠the␠monks.␠However|␠in|.|.|␠the|2 2 2 2
3|,␠there␠are␠some|␠monastery|␠of|.|␠the|2 2 2 2

 cut ␠to␠to␠to␠to · ␠be␠to␠the␠the · ␠monk,..

### B8802 ␠to␠to␠a␠to␠their.␠a␠to␠their.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠to|␠a|␠to|4 4 4 1
2|␠the␠monks.␠However|␠their|.|␠a|␠to|4 4 4 1
3|,␠there␠are␠some|␠their|.|␠a|␠is|4 4 4 1

 cut ␠to␠of␠to. · ␠This␠of␠(i · )␠of␠(i

### C8801 ␠to␠be␠to␠to␠their.␠their␠and␠to␠The.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠be|␠to|␠to|1 1 1 1
2|␠the␠monks.␠However|␠their|.|␠their|␠and|2 1 1 1
3|,␠there␠are␠some|␠to|␠The|.|.|2 1 1 1

 offplan ␠to␠wear␠to␠to · ␠their␠robes␠to␠the · ␠to␠in..

 swap ␠to␠be␠to␠to · ␠their.␠their␠and · ␠to␠The..

 cut ␠to␠to␠to. · ␠.↵↵.. · ␠.↵.↵↵.↵

### C8802 ␠to␠be␠to␠to␠their␠a␠their,␠but␠and␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠be|␠to|␠to|4 4 4 1
2|␠the␠monks.␠However|␠their|␠a|␠their|,|4 4 4 1
3|,␠there␠are␠some|␠but|␠and|␠and|,|4 3 1 1

 offplan ␠to␠be␠to␠to · ␠the␠monks␠a␠monks · ␠are␠when␠in.

 swap ␠to␠be␠to␠to · ␠the␠a␠their, · ␠but␠a␠and,

 cut ␠to␠to␠to, · ␠or,,, · ␠or,,,

### D8801 ␠to␠wear␠to␠to␠their␠robes␠(␠and␠to␠when,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠wear|␠to|␠to|2 2 2 2
2|␠the␠monks.␠However|␠their|␠robes|␠(|␠and|2 2 2 2
3|,␠there␠are␠some|␠to|␠when|,|␠and|2 2 2 2

 cut ␠to␠to␠to␠to · ␠the␠the,, · ␠a,,,

### D8802 ␠to␠to␠to␠to␠be␠when␠their␠the␠age␠in␠age␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠to|␠to|␠to|1 1 1 1
2|␠the␠monks.␠However|␠be|␠when|␠their|␠the|1 1 1 1
3|,␠there␠are␠some|␠age|␠in|␠age|␠to|1 1 1 1

 cut ␠to␠to␠to␠not · ␠haveto␠them␠not · ␠toto␠themi

### E8801 ␠to␠to他们,␠the␠in他们的,␠and␠of佛教, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠to|他们|,|2 2 1 2
2|␠the␠monks.␠However|␠the|␠in|他们的|,|2 2 1 2
3|,␠there␠are␠some|␠and|␠of|佛教|,|2 2 1 2

 offplan ␠to␠to␠to, · ␠to␠they.They, · ␠to␠the.They,

 swap ␠to␠to他们, · ␠the␠their他们, · ␠the␠they他们的,

 cut ␠to␠to義, · ␠ortha義, · ␠totha義,

### E8802 ␠to␠them␠to␠be␠a␠Buddhist␠to␠be␠a␠respectful␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠be␠respectful␠of|␠to|␠them|␠to|␠be|4 4 4 4
2|␠the␠monks.␠However|␠a|␠Buddhist|␠to|␠be|4 4 4 4
3|,␠there␠are␠some|␠a|␠respectful|␠to|␠be|4 4 4 4

 offplan ␠to␠marry␠to␠be · ␠a，␠to␠monks · ．␠monks␠to.They

 swap ␠to␠marry␠to␠be · ␠a␠monks␠to␠monks · ␠by，␠to␠be

 cut ␠to�␠to␠be · ␠a,Th␠to␠be · ␠a,Th␠to␠be

## 28 GUM_textbook_stats-12 

输入 It means that 90 percent of test scores are the same as or less than your score and 

原生 ␠10␠percent␠are␠the␠same␠as␠or␠more␠than␠your 

原文 ␠that␠10␠percent␠of␠the␠test␠scores␠are␠the␠same

### A8801 ␠␠you␠percent␠percent␠of␠your␠of␠score␠is␠you␠of␠score 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠you|␠percent|␠percent|2 1 1 1
2|␠are␠the␠same␠as|␠of|␠your|␠of|␠score|1 1 1 1
3|␠or␠more␠than␠your|␠is|␠you|␠of|␠score|1 1 1 1

### A8802 ␠␠␠␠1␠␠␠␠␠␠␠score 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠|␠|␠|1 1 1 1
2|␠are␠the␠same␠as|1|␠|␠|␠|1 1 1 1
3|␠or␠more␠than␠your|␠|␠|␠|␠score|1 1 1 1

### B8801 ␠␠␠␠the␠␠␠of␠less␠␠␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠|␠|␠the|2 2 2 2
2|␠are␠the␠same␠as|␠|␠|␠of|␠less|1 2 1 2
3|␠or␠more␠than␠your|␠|␠|␠|␠the|2 1 2 2

 cut ␠␠is␠ent · ␠the␠is␠␠the · ␠␠scores␠score␠score

### B8802 ␠␠␠␠is␠the␠␠␠9␠of␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠|␠|␠is|1 1 1 1
2|␠are␠the␠same␠as|␠the|␠|␠|␠|4 1 1 1
3|␠or␠more␠than␠your|9|␠of|␠the|␠is|1 1 1 1

 cut ␠.␠is. · ␠the␠of␠is. · ␠The␠of␠is␠(

### C8801 ␠␠same␠␠1␠␠score␠␠is␠␠your␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠same|␠|␠|1 1 1 1
2|␠are␠the␠same␠as|1|␠|␠score|␠|2 1 1 1
3|␠or␠more␠than␠your|␠is|␠|␠your|␠|1 1 1 1

 offplan ␠␠␠␠is · ␠the␠␠. · ␠␠␠.

 swap ␠␠same␠␠ · 1␠␠score␠ · ␠is␠␠␠

 cut ␠␠␠. · ␠␠␠. · ␠␠␠.

### C8802 ␠␠other␠you,␠and0␠the,␠and␠you␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠other|␠you|,|4 1 1 1
2|␠are␠the␠same␠as|␠and|0|␠the|,|4 1 1 1
3|␠or␠more␠than␠your|␠and|␠you|␠the|,|4 1 1 1

 offplan ␠␠other␠. · ␠The␠You␠you.\ · n␠You1.\

 swap ␠␠␠you, · ␠on␠the␠the, · ␠are␠score␠the,

 cut ␠␠iss, · ␠and,ing, · ␠and,ing,

### D8801 ␠␠the␠␠1␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠the|␠|␠|2 2 2 2
2|␠are␠the␠same␠as|1|␠|␠|␠|2 2 2 2
3|␠or␠more␠than␠your|1|␠|␠|␠|2 2 2 2

 cut ␠␠is␠␠ · 1␠the␠␠ · 1␠␠␠

### D8802 ␠␠the␠score␠the␠is␠higher␠is␠is␠more␠higher␠higher␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠the|␠score|␠the|1 1 1 1
2|␠are␠the␠same␠as|␠is|␠higher|␠is|␠is|1 1 1 1
3|␠or␠more␠than␠your|␠more|␠higher|␠higher|␠the|1 1 1 1

 cut ␠␠is␠means␠I · ␠haveI␠score␠be · ␠↵↵↵↵␠be

### E8801 ␠␠␠␠is␠the␠␠'s␠score␠score.␠score 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠|␠|␠|␠is|2 2 1 2
2|␠are␠the␠same␠as|␠the|␠|␠|'s|2 2 1 2
3|␠or␠more␠than␠your|␠score|␠score|.|␠score|2 2 1 2

 offplan ␠␠,␠is · ␠the␠'s's · ␠score␠of's␠score

 swap ␠␠,␠is · ␠the's.'s · ␠score␠is.␠score

 cut ␠␠is你's · ␠score␠score␠'s · ␠score␠score␠␠

### E8802 ␠the␠your␠to␠be␠the␠your␠to␠be␠the␠you␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠percent|␠the|␠your|␠to|␠be|4 4 4 4
2|␠are␠the␠same␠as|␠the|␠your|␠to|␠be|4 4 4 4
3|␠or␠more␠than␠your|␠the|␠you|␠to|␠be|4 4 4 4

 offplan ␠the你␠to␠be · ␠the你␠to␠be · ␠the你的␠to␠be

 swap ␠the␠your␠to␠be · ␠the␠your␠to␠be · ␠the␠your␠to␠be

 cut ␠the�␠your␠be · ␠the你␠to␠be · ␠the你␠to␠be

## 29 GUM_bio_holt-49 

输入 On September 4, against the Houston Astros, Holt became only the second Pirates player since  

原生 1990␠to␠hit␠a␠home␠run␠in␠1 

原文 1900␠to␠have␠a␠four-hit␠game␠within␠his

### A8801 1␠the␠of␠to␠hit␠win␠players␠to␠start␠the␠of␠game 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|␠the|␠of|␠to|2 1 1 1
2|␠to␠hit␠a␠home|␠hit|␠win|␠players|␠to|1 1 1 1
3|␠run␠in␠1|␠start|␠the|␠of|␠game|1 1 1 1

### A8802 11␠␠the␠␠␠␠the␠␠␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|1|␠|␠the|3 1 1 1
2|␠to␠hit␠a␠home|␠|␠|␠|␠the|1 1 1 1
3|␠run␠in␠1|␠|␠|␠|␠to|1 1 1 1

### B8801 1␠␠to␠retire␠a␠a␠to␠who,,␠hit␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|␠|␠to|␠retire|2 1 1 1
2|␠to␠hit␠a␠home|␠a|␠a|␠to|␠who|1 1 2 2
3|␠run␠in␠1|,|,|␠hit|␠who|2 1 2 2

 cut 1en␠toson · ,␠to␠to␠to · ␠the,␠on␠the

### B8802 11␠␠to␠hit␠to␠a␠beamer10␠( 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|1|␠|␠to|1 1 1 1
2|␠to␠hit␠a␠home|␠hit|␠to|␠a|␠be|1 1 1 1
3|␠run␠in␠1|amer|1|0|␠(|4 1 1 1

 cut 1on␠toa · ␠hit␠of␠to. · ␠He␠ofの.

### C8801 11␠The␠11␠␠␠to␠␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|1|␠The|␠|1 1 1 1
2|␠to␠hit␠a␠home|1|1|␠|␠|1 1 1 1
3|␠run␠in␠1|␠to|␠|␠the|␠the|1 1 1 1

 offplan 11␠to␠ · 1␠␠to␠ · 10␠in␠hit

 swap 11␠The␠ · 11␠␠ · 1␠␠␠

 cut 1␠␠the. · ␠He␠.. · ␠.␠␠.

### C8802 10ers,␠0ers,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|0|ers|,|4 1 1 1
2|␠to␠hit␠a␠home|␠|0|ers|,|4 1 1 1
3|␠run␠in␠1|␠and|␠the|ed|,|4 4 1 1

 offplan 101, · ␠0␠and, · ␠in␠the,,

 swap 10ers, · ␠0ers, · ␠␠theed,

 cut 1␠toers, · ␠and,ing, · ␠to␠iners,

### D8801 1␠to␠to␠to␠hit␠the␠␠hit,␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|␠to|␠to|␠to|2 2 2 2
2|␠to␠hit␠a␠home|␠hit|␠the|␠|␠hit|2 2 2 2
3|␠run␠in␠1|,|␠the|␠|␠|2 2 2 2

 cut 1␠to␠to␠( · 1␠a␠(, · ␠and␠the,,

### D8802 1␠to␠in␠11␠history␠the␠first␠had␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|␠to|␠in|␠|1 1 1 1
2|␠to␠hit␠a␠home|1|1|␠history|␠the|1 1 1 1
3|␠run␠in␠1|␠first|␠had|␠to|␠to|1 1 1 1

 cut 1␠was'sed · ␠toto␠ton · ␠theto␠the,

### E8801 1␠1␠was␠named␠selected1␠to␠the␠in，␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|␠|1|␠was|2 2 1 2
2|␠to␠hit␠a␠home|␠named|␠selected|1|␠to|2 2 1 2
3|␠run␠in␠1|␠the|␠in|，|␠the|2 2 1 2

 offplan 1␠␠to␠to · ␠hitelli,␠ · 1␠hitting,␠the

 swap 1␠1␠was · ␠named␠selected1␠to · ␠the␠in，␠the

 cut 1é成␠( · 1é)) · ␠toé␠the␠(

### E8802 11␠to␠catcher␠a␠for␠to␠be␠a␠his␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1990|1|1|␠to|␠catcher|4 4 4 4
2|␠to␠hit␠a␠home|␠a|␠for|␠to|␠be|4 4 4 4
3|␠run␠in␠1|␠a|␠his|␠to|␠be|4 4 4 4

 offplan 10␠to␠Babe · ␠Ruth带领␠to␠be · ␠named首发␠to.He

 swap 11␠to␠catcher · ␠a孙␠to␠be · ␠a␠Hank␠to␠be

 cut 1�␠himschlä · ff�␠theball · ␠to�␠to␠be

## 30 GUM_interview_ants-33 

输入 I try to work on a very low budget, and like to build most of the experimental setups myself (we actually have 

原生 ␠a␠lot␠of␠them).␠I␠have␠a␠few␠questions␠about␠the 

原文 ␠equipment␠in␠the␠lab␠nicknamed␠the␠'Nickinator',␠'i

### A8801 ␠a␠a␠of␠to␠build␠the␠of).␠a).␠of). 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠a|␠of|␠to|1 1 1 1
2|).␠I␠have␠a|␠build|␠the|␠of|).|1 1 1 1
3|␠few␠questions␠about␠the|␠a|).|␠of|).|1 1 1 1

### A8802 ␠a␠␠a␠of␠␠,␠of␠␠␠␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠|␠a|␠of|1 1 1 1
2|).␠I␠have␠a|␠|␠|,|␠of|1 1 1 1
3|␠few␠questions␠about␠the|␠|␠|␠|␠of|1 1 1 1

### B8801 ␠a␠a␠experiments␠a␠␠I␠system␠lab,,).␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠a|␠experiments|␠a|2 1 1 2
2|).␠I␠have␠a|␠|␠I|␠system|␠lab|2 2 1 1
3|␠few␠questions␠about␠the|,|,|).|␠it|2 1 1 2

 cut ␠a,␠rons · ,␠and␠ent · ,,␠rons

### B8802 ␠a␠a␠a␠to␠build,␠a␠to␠test,,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠a|␠a|␠to|1 1 1 1
2|).␠I␠have␠a|␠build|,|␠a|␠to|4 1 1 1
3|␠few␠questions␠about␠the|␠test|,|,|␠and|1 1 1 1

 cut ␠a␠of,, · ␠but␠of␠andi · ).).,,

### C8801 ␠a␠␠a␠and␠a␠a␠box␠and␠a␠␠box␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠|␠a|␠and|1 1 1 1
2|).␠I␠have␠a|␠a|␠a|␠box|␠and|1 1 1 1
3|␠few␠questions␠about␠the|␠a|␠|␠box|␠and|1 1 1 1

 offplan ␠a␠␠␠a · ␠,␠box␠ · ␠␠,␠

 swap ␠a␠␠a␠and · ␠a␠a␠box␠and · ␠a␠␠box␠and

 cut ␠a␠a␠, · ␠but␠).␠ · ␠and␠and,.

### C8802 ␠a␠fewers,␠and␠aers,␠and␠aers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠few|ers|,|4 1 1 1
2|).␠I␠have␠a|␠and|␠a|ers|,|4 4 1 1
3|␠few␠questions␠about␠the|␠and|␠a|ers|,|4 4 1 1

 offplan ␠a␠fewers, · ␠and␠a␠and, · ␠but␠a␠and).

 swap ␠a␠fewers, · ␠and␠aers, · ␠and␠aers,

 cut ␠aarsers, · ␠butetsers, · ␠andetsers,

### D8801 ␠a␠large␠a␠and␠a␠a␠␠and␠a␠a␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠large|␠a|␠and|2 2 2 2
2|).␠I␠have␠a|␠a|␠a|␠|␠and|2 2 2 2
3|␠few␠questions␠about␠the|␠a|␠a|␠|␠and|2 2 2 2

 cut ␠a␠traps,, · ␠and,,, · ␠and␠traps,,

### D8802 ␠a␠a␠a,␠but).␠that␠I␠have，␠has␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠a|␠a|,|1 1 1 1
2|).␠I␠have␠a|␠but|).|␠that|␠I|1 1 1 1
3|␠few␠questions␠about␠the|␠have|，|␠has|␠I|1 1 1 1

 cut ␠a␠enough␠machinesu · ␠thatto␠setup, · ␠but␠with␠that␠be

### E8801 ␠a␠in,␠equipment,␠that实验室,␠and).).␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠in|,|␠equipment|2 2 1 2
2|).␠I␠have␠a|,|␠that|实验室|,|2 2 1 2
3|␠few␠questions␠about␠the|␠and|).|).|␠a|2 2 1 2

 offplan ␠a,,␠a · ,␠that).␠and · ␠I␠is,,

 swap ␠a␠boxes,␠a · ␠lab,板␠box · ,␠box箱,

 cut ␠aars家struments · ,)器, · ␠and␠and器struments

### E8802 ␠a␠lab␠to␠be␠able).␠to␠physics␠experiments␠physics␠to␠physics 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠lot␠of␠them|␠a|␠lab|␠to|␠be|4 1 1 1
2|).␠I␠have␠a|␠able|).|␠to|␠physics|4 4 1 1
3|␠few␠questions␠about␠the|␠experiments|␠physics|␠to|␠physics|4 4 1 1

 offplan ␠a实验室␠to␠be · ␠used)，␠to␠be · ␠used␠实␠to␠be

 swap ␠a␠lab␠to␠be · ␠able␠building␠to␠be · ␠a实验室␠to␠be

 cut ␠a）␠to␠be · ␠a�␠to␠be · ␠a）␠to␠be

## 31 GUM_bio_moreau-18 

输入 Most prolific during the 1960s, More 

原生 llo␠was␠a␠major␠contributor␠to␠the␠development␠of␠the␠New 

原文 au␠continued␠to␠appear␠in␠films␠into␠her␠80s

### A8801 l␠has␠was␠was␠a␠the␠of␠to␠the␠and␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠has|␠was|␠was|1 1 1 1
2|␠major␠contributor␠to␠the|␠a|␠the|␠of|␠to|1 1 1 1
3|␠development␠of␠the␠New|␠the|␠and|␠of|␠to|1 1 1 1

### A8802 l␠was's␠of␠the␠the␠the␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠was|'s|␠of|1 1 1 1
2|␠major␠contributor␠to␠the|␠the|␠the|␠the|␠of|1 1 1 1
3|␠development␠of␠the␠New|␠the|␠of|␠of|␠of|1 1 1 1

### B8801 l␠the␠was␠the␠first␠first␠of␠largest,␠to␠to␠species 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠the|␠was|␠the|2 1 2 2
2|␠major␠contributor␠to␠the|␠first|␠first|␠of|␠largest|1 1 1 1
3|␠development␠of␠the␠New|,|␠to|␠to|␠species|1 1 1 2

 cut lton␠(␠was · ␠a␠␠(ed · .,))

### B8802 l,1␠was␠a␠a␠a␠was␠a␠a␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|,|1|␠was|1 1 1 1
2|␠major␠contributor␠to␠the|␠a|␠a|␠a|␠was|4 1 1 1
3|␠development␠of␠the␠New|␠a|␠a|␠a|␠was|4 1 1 1

 cut l␠is␠is␠( · a␠of␠(␠( · ␠)␠of␠(u

### C8801 au␠was␠was␠and␠is␠the.␠and.␠.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|au|␠was|␠was|␠and|2 1 1 1
2|␠major␠contributor␠to␠the|␠is|␠the|.|␠and|1 1 1 1
3|␠development␠of␠the␠New|.|␠|.|␠and|2 1 1 1

 offplan au␠the␠was␠ · 11␠␠ · 10␠␠

 swap au␠was␠was␠and · ␠is␠the.␠and · .␠.␠and

 cut au␠was␠was, · ␠in,,. · ␠,,.

### C8802 l␠wasers,␠a␠wereers,␠and␠aed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠was|ers|,|3 1 1 1
2|␠major␠contributor␠to␠the|␠a|␠were|ers|,|4 1 1 1
3|␠development␠of␠the␠New|␠and|␠a|ed|,|4 4 1 1

 offplan l␠wasers, · ␠a␠a␠and, · ␠were␠aed,

 swap l␠wasers, · ␠a␠wereers, · ␠and␠aed,

 cut l␠wasers, · ␠aeders, · ␠andsers,

### D8801 l␠the␠the␠the␠␠was,␠is,␠a␠a␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠the|␠the|␠the|2 2 2 2
2|␠major␠contributor␠to␠the|␠|␠was|,|␠is|2 2 2 2
3|␠development␠of␠the␠New|,|␠a|␠a|␠and|2 2 2 2

 cut l␠wasは␠is · ␠a,,, · ,ore,,

### D8802 l␠was␠has␠1␠a␠in␠␠␠the␠in␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠was|␠has|␠|1 1 1 1
2|␠major␠contributor␠to␠the|1|␠a|␠in|␠|1 1 1 1
3|␠development␠of␠the␠New|␠|␠the|␠in|␠the|1 1 1 1

 cut lthan␠hasu · ␠hasは␠hasu · ␠has␠is␠hasu

### E8801 l␠was1,␠and,1␠the␠␠was1, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|l|␠was|1|,|2 2 1 2
2|␠major␠contributor␠to␠the|␠and|,|1|␠the|2 2 1 2
3|␠development␠of␠the␠New|␠|␠was|1|,|2 2 1 2

 offplan ,␠was␠was␠ · 1␠,␠the · ␠'s,␠

 swap l␠was␠was, · ␠the,,␠the · ,␠of,,

 cut ,␠was昌, · ␠the,昌, · ␠the,昌,

### E8802 land␠China␠to␠physics␠the␠China␠to␠be␠the␠China␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|llo␠was␠a|land|␠China|␠to|␠physics|4 1 1 1
2|␠major␠contributor␠to␠the|␠the|␠China|␠to|␠be|4 4 4 1
3|␠development␠of␠the␠New|␠the|␠China|␠to|␠be|4 4 4 4

 offplan cam的␠was␠has · ␠a中国␠to␠been · ␠the，␠to␠since

 swap l␠the␠to␠be · ␠ayou␠to␠be · ␠a␠more␠to␠be

 cut land�esbe · auordeo␠be · auuto␠be

## 32 GUM_bio_moreau-10 

输入 Spouse(s) Jean-Louis Richard (m. 1949; div. 19 

原生 55;␠d.␠1970)↵Jean 

原文 64)␠William␠Friedkin␠(m.␠19

### A8801 6␠␠years)↵1␠French␠of␠Jean-L-L␠Richard␠Richard 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|6|␠|␠years|)↵|1 1 1 1
2|.␠19|1|␠French|␠of|␠Jean|1 1 1 1
3|70)↵Jean|-L|-L|␠Richard|␠Richard|1 1 1 1

### A8802 67␠␠11␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|6|7|␠|␠|1 1 1 1
2|.␠19|1|1|␠|␠|1 1 1 1
3|70)↵Jean|1|␠|␠|␠|1 1 1 1

### B8801 5␠␠␠1␠␠␠he,,␠␠died 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|5|␠|␠|␠|2 2 2 2
2|.␠19|1|␠|␠|␠he|2 2 2 2
3|70)↵Jean|,|,|␠|␠died|2 2 2 2

 cut 6␠)é · cr,␠(é · cr,␠é

### B8802 51␠190␠191␠1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|5|1|␠|1|4 1 1 1
2|.␠19|9|0|␠|1|4 1 1 1
3|70)↵Jean|9|1|␠|1|3 1 1 1

 cut 6)). · ␠He␠of␠(␠( · 1␠of)i

### C8801 51␠␠1␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|5|1|␠|␠|4 1 1 1
2|.␠19|1|␠|␠|␠|2 1 1 1
3|70)↵Jean|1|␠|␠|␠|2 1 1 1

 offplan 5␠␠␠ · 10␠␠ · 11␠␠

 swap 51␠␠ · 1␠␠␠ · 11␠␠

 cut 5)␠, · ␠Jean␠␠␠( · m␠␠,

### C8802 60␠,␠0ed,␠1␠, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|6|0|␠|,|3 1 1 1
2|.␠19|␠|0|ed|,|3 1 1 1
3|70)↵Jean|␠|1|␠|,|4 1 1 1

 offplan 60␠, · ␠11)↵ · -␠aed,

 swap 60␠, · ␠0ed, · ␠1␠,

 cut 6.),␠, · ␠éed., · ␠(éé.

### D8801 5␠␠␠1␠␠␠10␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|5|␠|␠|␠|2 2 2 2
2|.␠19|1|␠|␠|␠|2 2 2 2
3|70)↵Jean|1|0|␠|␠|2 2 2 2

 cut 6ère), · ␠Jean.␠(␠( · 1.).

### D8802 50␠190);190␠Jean␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|5|0|␠|1|1 3 1 1
2|.␠19|9|0|);|1|3 3 1 1
3|70)↵Jean|9|0|␠Jean|␠|1 1 1 1

 cut 5)␠. · ␠↵↵.. · ␠␠␠.

### E8801 6␠1␠1␠1,␠;,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|6|␠|1|␠|2 2 1 2
2|.␠19|1|␠|1|,|2 2 1 2
3|70)↵Jean|␠|;|,|,|1 2 1 2

 offplan 6␠)↵␠ · ␠*␠of␠␠Jean · -L↵↵␠

 swap 6␠1␠ · 1␠1, · ␠;;,

 cut 6é法, · ␠é長␠ · 1)法,

### E8802 59␠July␠divorce)↵1␠to␠divorce␠Jean␠Jean␠Jean␠Jean 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|55;␠d|5|9|␠July|␠divorce|4 4 4 4
2|.␠19|)↵|1|␠to|␠divorce|4 4 4 4
3|70)↵Jean|␠Jean|␠Jean|␠Jean|␠Jean|4 4 4 4

 offplan 50);1 · ␠child2␠husband␠Jean · -L␠Jean␠Richard␠Richard

 swap 59␠July␠divorce · )↵␠his␠to␠be · ␠Marie␠Jean␠Jean␠Jean

 cut 5.)↵↵↵↵␠Franceillion · ␠France.)↵↵↵↵itedbe · ␠a.)↵↵↵↵␠Francebe

## 33 GUM_academic_theropod-4 

输入 These results indicate a shift from the standard bird, knee-driven bipedal locomotion to a more hip-driven locomotion, typical of 

原生 ␠the␠human␠bipedal␠locomotion.␠The␠hip-driven␠locom 

原文 ␠crocodilians␠(the␠only␠other␠extant␠archosaur␠group

### A8801 ␠modern␠the␠humans␠locomotion.␠Theogy␠of␠of␠the␠has 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠modern|␠the|␠humans|␠locom|2 1 1 1
2|al␠locomotion.|otion|.|␠The|ogy|1 1 1 1
3|␠The␠hip-driven␠locom|␠of|␠of|␠the|␠has|1 1 1 1

### A8802 ␠modern␠the␠the␠of␠humans␠(.␠of␠humans␠,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠modern|␠the|␠the|␠of|4 1 1 1
2|al␠locomotion.|␠humans|␠(|.|␠of|1 1 1 1
3|␠The␠hip-driven␠locom|␠humans|␠|,|␠of|1 1 1 1

### B8801 ␠the␠human␠birds␠the␠human,␠and␠the␠human␠The␠(␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|␠human|␠birds|␠the|1 1 1 2
2|al␠locomotion.|␠human|,|␠and|␠the|1 1 1 2
3|␠The␠hip-driven␠locom|␠human|␠The|␠(|␠the|1 2 1 2

 cut ␠theon␠(oids · ),)) · ␠and,␠(es

### B8802 ␠the␠hip␠the␠the␠human␠The␠a␠is␠the␠of␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|␠hip|␠the|␠the|4 1 1 1
2|al␠locomotion.|␠human|␠The|␠a|␠is|4 1 1 1
3|␠The␠hip-driven␠locom|␠the|␠of|␠a|␠is|4 1 1 1

 cut ␠modernavian犬u · .␠horses犬. · ␠Thisu犬.

### C8801 ␠modern␠the␠locom␠and␠humans␠human␠locom␠and␠which␠human.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠modern|␠the|␠locom|␠and|1 1 1 1
2|al␠locomotion.|␠humans|␠human|␠locom|␠and|1 1 1 1
3|␠The␠hip-driven␠locom|␠which|␠human|.|␠and|1 1 1 1

 offplan ␠modern␠human␠humans␠the · ␠so.␠of. · ␠The␠The␠locom.

 swap ␠modern␠the␠locom␠and · ␠humans␠human␠locom␠and · ,␠the.␠and

 cut ␠modern␠the␠the. · ␠The.␠the. · ␠The...

### C8802 ␠the␠quadrers,␠which␠theers,␠andersers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|␠quadr|ers|,|4 1 1 1
2|al␠locomotion.|␠which|␠the|ers|,|4 1 1 1
3|␠The␠hip-driven␠locom|␠and|ers|ers|,|4 1 1 1

 offplan ␠the␠quadrers, · ␠which␠theers, · ␠and␠theers,

 swap ␠thehipers, · ␠and␠aers, · ␠and␠theers,

 cut ␠theonters. · ␠andsers, · ␠andersers,

### D8801 ␠the␠fish.␠and␠the␠the,␠the,␠the␠The␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|␠fish|.|␠and|2 2 2 2
2|al␠locomotion.|␠the|␠the|,|␠the|2 2 2 2
3|␠The␠hip-driven␠locom|,|␠the|␠The|␠the|2 2 2 2

 cut ␠thebirds.. · ␠↵の, · ␠in,,,

### D8802 ␠the鸟类␠humans␠the␠modern..␠The␠answer␠human␠humans␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|鸟类|␠humans|␠the|1 1 1 1
2|al␠locomotion.|␠modern|.|.|␠The|1 1 1 1
3|␠The␠hip-driven␠locom|␠answer|␠human|␠humans|␠|1 1 1 1

 cut ␠thean␠animalsary · .ananans · .an.␠the

### E8801 ␠the␠humans的研究,␠which␠and,␠the␠human,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|␠humans|的研究|,|1 2 1 2
2|al␠locomotion.|␠which|␠and|,|␠the|2 1 1 2
3|␠The␠hip-driven␠locom|␠human|,|,|,|1 1 1 2

 offplan ␠the␠the␠species␠ · 1␠.␠ · 1␠␠␠

 swap ␠the␠humans的研究, · ␠which␠and,␠the · ,,,,

 cut ␠thease�, · ␠and␠and�, · ␠the␠and�,

### E8802 ␠the1␠humans␠humans.␠humans␠to␠be␠a␠humans␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠human␠biped|␠the|1|␠humans|␠humans|1 1 1 1
2|al␠locomotion.|.|␠humans|␠to|␠be|4 4 4 4
3|␠The␠hip-driven␠locom|␠a|␠humans|␠to|␠be|4 4 4 4

 offplan ␠the␠hip␠to␠birds · .，␠to␠be · ␠the，␠to␠be

 swap ␠the1␠humans␠humans · .␠Humans␠to␠be · ␠able0␠to␠be

 cut ␠the�o␠physics · ␠of�␠to␠biology · ␠ofuo␠to␠be

## 34 GUM_news_questionnaire-20 

输入 Braverman with France's interior and overseas minister Gérald Dar 

原生 manin,␠who␠is␠also␠the␠head␠of␠the␠French␠Foreign 

原文 manin␠in␠Paris␠on␠November␠14,␠2

### A8801 by␠have␠were's␠been␠been␠of␠to␠discuss␠France␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|by|␠have|␠were|'s|1 1 1 1
2|␠is␠also␠the␠head|␠been|␠been|␠of|␠to|1 1 1 1
3|␠of␠the␠French␠Foreign|␠discuss|␠France|␠of|␠to|1 1 1 1

### A8802 bon,,␠the␠French,␠the␠of␠France␠the,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|bon|,|,|␠the|1 1 1 1
2|␠is␠also␠the␠head|␠French|,|␠the|␠of|1 1 1 1
3|␠of␠the␠French␠Foreign|␠France|␠the|,|␠of|1 1 1 1

### B8801 man␠In␠said␠the␠␠a␠of␠be␠the,␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|man|␠In|␠said|␠the|2 2 2 2
2|␠is␠also␠the␠head|␠|␠a|␠of|␠be|1 2 2 2
3|␠of␠the␠French␠Foreign|␠the|,|␠|␠the|2 2 2 2

 cut man,↵↵é · lected,␠(ed · ited,,ed

### B8802 man1␠the␠is␠a␠The␠a␠to␠France␠of␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|man|1|␠the|␠is|4 1 1 1
2|␠is␠also␠the␠head|␠a|␠The|␠a|␠to|4 1 1 1
3|␠of␠the␠French␠Foreign|␠France|␠of|␠a|␠to|4 1 1 1

 cut man␠ofの↵↵ · A的と↵↵ · Bののの

### C8801 bon␠it␠the␠and␠to␠the␠of␠to␠the␠The.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|bon|␠it|␠the|␠and|2 1 1 1
2|␠is␠also␠the␠head|␠to|␠the|␠of|␠to|1 1 1 1
3|␠of␠the␠French␠Foreign|␠the|␠The|.|␠the|1 1 1 1

 offplan bon␠have␠the1 · 01␠to␠ · 1␠the␠of␠to

 swap bon␠it␠the␠and · ␠to␠the.␠to · ␠the␠The.␠the

 cut bonS␠the. · ␠and␠of␠of, · ␠and␠of␠of,

### C8802 man␠theed,␠and␠theed,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|man|␠the|ed|,|1 4 1 1
2|␠is␠also␠the␠head|␠and|␠the|ed|,|4 4 1 1
3|␠of␠the␠French␠Foreign|␠and|␠the|ed|,|4 1 1 1

 offplan man␠for,, · ␠and,␠the, · ␠and,␠the,

 swap man␠theed, · ␠and␠theed, · ␠and␠theed,

 cut maneded, · ␠andageded, · ␠andageded,

### D8801 by,，␠is␠a␠president，␠and␠a␠president，␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|by|,|，|␠is|2 2 2 2
2|␠is␠also␠the␠head|␠a|␠president|，|␠and|2 2 2 2
3|␠of␠the␠French␠Foreign|␠a|␠president|，|␠and|2 2 2 2

 cut man,↵, · ␠and␠the,, · ␠and,,,

### D8802 man，↵↵,␠the，，␠the↵↵，的↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|man|，|↵↵|,|2 1 1 1
2|␠is␠also␠the␠head|␠the|，|，|␠the|1 1 1 1
3|␠of␠the␠French␠Foreign|↵↵|，|的|↵↵|1 1 1 1

 cut man↵↵↵↵é · qu↵↵␠France. · ␠The↵↵↵↵↵↵

### E8801 man␠to2,␠the,2␠the,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|man|␠to|2|,|2 2 1 2
2|␠is␠also␠the␠head|␠the|,|2|␠the|2 2 1 2
3|␠of␠the␠French␠Foreign|,|,|,|,|2 2 1 2

 offplan man↵↵↵↵↵↵ · The␠,␠France · ,␠the's␠

 swap man␠to2, · ␠the,2␠the · ,␠of,,

 cut boé國, · ␠andé國␠the · ␠é國,

### E8802 by␠France␠to␠France's出席␠to␠be␠aFrance␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|manin,␠who|by|␠France|␠to|␠France|1 4 4 1
2|␠is␠also␠the␠head|'s|出席|␠to|␠be|4 4 1 4
3|␠of␠the␠French␠Foreign|␠a|France|␠to|␠be|4 4 4 4

 offplan by法国␠to␠France · 's法国␠to␠be · ␠the，␠to␠president

 swap by␠France␠to␠France · 's媒体␠to␠be · ␠a␠Paris␠to␠be

 cut by�␠Franceary · 'sou␠Franceernational · ␠minister）ne␠France

## 35 GUM_speech_school-26 

输入 I also thank Michael Murungi (then CEO, National Council for Law Reporting or “ 

原生 NCLR”)␠for␠his␠invaluable␠guidance␠and␠support␠in␠the␠development 

原文 Kenya␠Law”)␠and␠Alex␠Gakuru␠for␠successfully␠conducting

### A8801 N”)”)”)␠for␠and␠of␠to␠the␠you␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|”)|”)|”)|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠for|␠and|␠of|␠to|1 1 1 1
3|␠support␠in␠the␠development|␠the|␠you|␠of|␠the|1 1 1 1

### A8802 NNcl”)␠for␠for␠for␠for␠for␠for␠for␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|N|cl|”)|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠for|␠for|␠for|␠for|1 1 1 1
3|␠support␠in␠the␠development|␠for|␠for|␠for|␠of|1 1 1 1

### B8801 N␠for”)␠who,␠a␠said␠the␠“␠I␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|␠for|”)|␠who|4 1 1 2
2|␠his␠invaluable␠guidance␠and|,|␠a|␠said|␠the|2 2 2 2
3|␠support␠in␠the␠development|␠“|␠I|␠of|␠the|1 2 2 2

 cut N””)”) · ␠for,␠(ions · ,,)’s

### B8802 N”)”)␠was␠a␠for␠a␠to␠the␠the␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|”)|”)|␠was|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠a|␠for|␠a|␠to|4 1 1 1
3|␠support␠in␠the␠development|␠the|␠the|␠the|␠to|4 1 1 1

 cut N”)”).” · ␠(␠of”. · ␠“␠of””

### C8801 N␠for”)␠for␠his␠advice␠the␠and␠his␠development.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|␠for|”)|␠for|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠his|␠advice|␠the|␠and|1 1 1 1
3|␠support␠in␠the␠development|␠his|␠development|.|␠and|1 1 1 1

 offplan N␠Council”)␠for · ␠his␠support␠the␠his · ␠work␠in␠project␠the

 swap N␠for”)␠for · ␠his␠advice␠the␠and · ␠his␠work.␠and

 cut NLC”)” · ␠for”,” · ””,,

### C8802 N”)ers,␠for␠for␠for,␠for␠for␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|”)|ers|,|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠for|␠for|␠for|,|4 4 4 1
3|␠support␠in␠the␠development|␠for|␠for|␠and|,|4 4 4 1

 offplan N”)”)”) · ␠for␠the␠the, · ␠and␠the␠of,

 swap N”)ers, · ␠for␠for␠for, · ␠for␠for␠and,

 cut N”)ers) · ␠for␠foring, · ␠andinging,

### D8801 N␠the”)␠for␠his␠his␠I␠and␠I’s,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|␠the|”)|␠for|2 2 2 2
2|␠his␠invaluable␠guidance␠and|␠his|␠his|␠I|␠and|2 2 2 2
3|␠support␠in␠the␠development|␠I|’s|,|␠and|2 2 2 2

 cut N”)”)i · ␠for␠the,i · ,,,,

### D8802 N”)”)␠for␠for’s␠for␠the␠support，␠his, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|”)|”)|␠for|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠for|’s|␠for|␠the|1 1 1 1
3|␠support␠in␠the␠development|␠support|，|␠his|,|1 1 1 1

 cut N””)u · ␠foruuu · ␠theuuu

### E8801 N␠of”,␠the␠for,␠the␠publication’s,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|␠of|”|,|4 2 1 2
2|␠his␠invaluable␠guidance␠and|␠the|␠for|,|␠the|2 2 1 2
3|␠support␠in␠the␠development|␠publication|’s|,|,|2 2 2 2

 offplan NLC”)␠for · ␠the’s,␠his · ,’s’s␠and

 swap N␠of”, · ␠the␠for,␠the · ␠publication’s,,

 cut NCR法, · ␠the)法) · ␠for.␠the,

### E8802 N”␠to”)␠for␠for␠to␠be␠the␠his␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NCLR”)␠for|N|”|␠to|”)|1 1 1 1
2|␠his␠invaluable␠guidance␠and|␠for|␠for|␠to|␠be|4 4 4 4
3|␠support␠in␠the␠development|␠the|␠his|␠to|␠be|4 4 4 4

 offplan N””)”) · ␠for他␠to…↵↵↵↵ · Assistant他␠to␠him

 swap N”␠to”) · ␠for␠for␠to␠be · ␠the␠his␠to␠be

 cut NCN␠theernational · )�oachusetts · ␠for�␠toernational

## 36 GUM_bio_holt-34 

输入 After transferring to Rice University in 2009, he posted a .348 batting average with 

原生 ␠10␠home␠runs␠and␠50␠RBIs␠in 

原文 ␠12␠home␠runs␠and␠43␠RBIs␠in

### A8801 ␠␠␠hits␠in␠␠and␠games␠and␠a␠and␠hits␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠|␠hits|␠in|1 1 1 1
2|␠runs␠and␠5|␠|␠and|␠games|␠and|1 1 1 1
3|0␠RBIs␠in|␠a|␠and|␠hits|␠in|1 1 1 1

### A8802 ␠␠␠␠11␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠|␠|␠|1 1 1 1
2|␠runs␠and␠5|1|1|␠|␠|1 1 1 1
3|0␠RBIs␠in|1|␠|␠|␠|1 1 1 1

### B8801 ␠␠a␠␠a␠␠␠average␠career,␠with.␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠a|␠|␠a|1 1 1 2
2|␠runs␠and␠5|␠|␠|␠average|␠career|1 1 1 1
3|0␠RBIs␠in|,|␠with|.|␠he|1 1 2 2

 cut ␠␠Hill␠ions · ,,␠ions · ,,␠ions

### B8802 ␠␠1␠and␠␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠|1|␠and|1 1 1 1
2|␠runs␠and␠5|␠|␠|␠|␠|1 1 1 1
3|0␠RBIs␠in|1|␠|␠|␠|1 1 1 1

 cut ␠␠of␠in. · ␠He␠of␠(. · 3␠of␠was.

### C8801 ␠␠,␠1␠,␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠|,|␠|1 1 1 1
2|␠runs␠and␠5|1|␠|,|␠|1 1 1 1
3|0␠RBIs␠in|1|␠|␠|␠|1 1 1 1

 offplan ␠␠␠a␠ · ␠in␠␠in␠ · 2␠␠games␠

 swap ␠␠␠␠ · 1␠␠average␠ · 1␠␠␠

 cut ␠␠␠. · ␠␠␠. · 2␠␠.

### C8802 ␠1␠,␠0␠and,␠0␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|1|␠|,|1 1 1 1
2|␠runs␠and␠5|␠|0|␠and|,|4 1 1 1
3|0␠RBIs␠in|␠|0|␠and|,|4 1 1 1

 offplan ␠1␠, · ␠0␠, · ␠␠␠and,

 swap ␠1␠, · ␠0␠and, · ␠0␠and,

 cut ␠ss, · ␠ss, · ␠andss,

### D8801 ␠␠a␠␠1␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠a|␠|␠|2 2 2 2
2|␠runs␠and␠5|1|␠|␠|␠|2 2 2 2
3|0␠RBIs␠in|1|␠|␠|␠|2 2 2 2

 cut ␠␠bats␠(, · ␠)␠(, · ␠and)))

### D8802 ␠␠a␠a␠10␠average␠the␠following␠in␠his␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠a|␠a|␠|1 1 1 1
2|␠runs␠and␠5|1|0|␠average|␠the|1 1 1 1
3|0␠RBIs␠in|␠following|␠in|␠his|␠|1 1 1 1

 cut ␠sing␠ · 1␠in␠ini · .s␠gamesi

### E8801 ␠␠,␠1␠average␠␠1␠average␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠|␠|,|␠|2 2 1 2
2|␠runs␠and␠5|1|␠average|␠|␠|2 2 1 2
3|0␠RBIs␠in|1|␠average|␠|␠|2 2 1 2

 offplan ␠␠,␠ · 1␠,␠ · 1␠,␠

 swap ␠␠1␠a · ␠␠in,␠ · ␠'s␠␠the

 cut ␠son球, · ␠on球␠ · ␠andon球,

### E8802 ␠a2␠his␠batting␠average␠average␠to␠career-high␠his␠to␠batting 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠10␠home|␠a|2|␠his|␠batting|4 4 1 1
2|␠runs␠and␠5|␠average|␠average|␠to|␠career|4 4 4 1
3|0␠RBIs␠in|-high|␠his|␠to|␠batting|4 4 4 4

 offplan ␠a␠␠to␠over · ␠the他␠to␠over · ␠the他␠to␠his

 swap ␠a3␠his␠batting · ␠average␠his␠to␠average · ␠his␠his␠to␠his

 cut ␠a�␠his␠batting · ␠average��␠the␠batting · ␠averageelow␠to␠be

## 37 GUM_conversation_atoms-14 

输入 This ice here of course is water, I told you there was water in this glass 

原生 .␠But␠I'm␠not␠going␠to␠tell␠you␠what␠it␠is 

原文 ,␠and␠you␠have␠all␠seen␠water␠boil␠at␠home,␠so

### A8801 .␠you␠of␠there's␠you␠of␠there's␠water␠water␠there 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|.|␠you|␠of|␠there|1 1 1 1
2|␠not␠going␠to␠tell|'s|␠you|␠of|␠there|1 1 1 1
3|␠you␠what␠it␠is|'s|␠water|␠water|␠there|1 1 1 1

### A8802 .␠(␠I␠of␠course␠water␠water␠of␠this␠(␠I␠water 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|.|␠(|␠I|␠of|1 1 1 1
2|␠not␠going␠to␠tell|␠course|␠water|␠water|␠of|1 1 1 1
3|␠you␠what␠it␠is|␠this|␠(|␠I|␠water|1 3 1 1

### B8801 ,,.␠the␠water␠a␠is␠not␠the␠a.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|,|,|.|␠the|2 2 2 2
2|␠not␠going␠to␠tell|␠water|␠a|␠is|␠not|2 2 2 2
3|␠you␠what␠it␠is|␠the|␠a|.|␠the|2 2 2 2

 cut ,,␠saided · ,,␠saided · ,,␠saided

### B8802 .␠the↵↵A␠of␠a␠is␠water␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|.|␠the|↵|↵|4 1 1 1
2|␠not␠going␠to␠tell|A|␠of|␠a|␠is|1 1 1 1
3|␠you␠what␠it␠is|␠water|␠a|␠a|␠the|4 4 1 1

 cut ..,. · ␠What␠of␠is␠is · ␠in␠of?.

### C8801 .␠I.␠and.␠glass.␠I...␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|.|␠I|.|␠and|1 1 1 1
2|␠not␠going␠to␠tell|.|␠glass|.|␠I|2 1 1 1
3|␠you␠what␠it␠is|.|.|.|␠I|2 1 1 1

 offplan .␠I␠I␠had · ␠to.␠a␠a · ␠glass...

 swap .␠I.␠and · .␠glass.␠I · ...␠I

 cut .... · ␠What␠WATER.↵. · ␠A␠water.↵.

### C8802 ..ed,␠I␠theed,␠I␠Ied, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|.|.|ed|,|4 1 1 1
2|␠not␠going␠to␠tell|␠I|␠the|ed|,|4 4 1 1
3|␠you␠what␠it␠is|␠I|␠I|ed|,|4 4 4 1

 offplan .␠Ied, · ␠I␠I␠I, · ␠I,␠I,

 swap .␠Ied, · ␠I␠I␠you, · ␠I␠I␠I,

 cut ..ers, · ␠but,ers, · ␠and,ers,

### D8801 ,␠I.␠and␠I␠the␠the␠the␠the␠I␠I␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|,|␠I|.|␠and|2 2 2 2
2|␠not␠going␠to␠tell|␠I|␠the|␠the|␠the|2 2 2 2
3|␠you␠what␠it␠is|␠the|␠I|␠I|␠and|2 2 2 2

 cut ,␠bottle,, · ␠and,,, · ␠and,,,

### D8802 .␠I.She␠the␠glass↵␠water↵the↵␠water␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|.|␠I|.She|␠the|1 1 1 1
2|␠not␠going␠to␠tell|␠glass|↵|␠water|↵|1 1 1 1
3|␠you␠what␠it␠is|the|↵|␠water|␠the|1 1 1 1

 cut .thin.↵↵␠I · 'm地␠here␠be · ␠the地.↵↵↵↵

### E8801 ,,你,␠,,,,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|,|,|你|,|2 2 1 2
2|␠not␠going␠to␠tell|␠|,|,|,|2 1 1 2
3|␠you␠what␠it␠is|,|,|,|,|2 2 1 2

 offplan ,␠the.↵↵, · ␠the␠is,, · ␠the␠is,,

 swap ,,.↵␠ · ␠A␠was的␠I · ␠told↵↵␠was

 cut ,ka冰, · ␠andka冰, · ␠andé冰,

### E8802 ␠a␠you␠to␠be␠aware␠you␠to␠be␠aware␠weren␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠But␠I'm|␠a|␠you|␠to|␠be|4 1 4 4
2|␠not␠going␠to␠tell|␠aware|␠you|␠to|␠be|4 4 4 4
3|␠you␠what␠it␠is|␠aware|␠weren|␠to|␠be|4 4 4 4

 offplan ␠of你␠to␠be · ␠a你␠to␠be · ␠a你␠to␠be

 swap ␠a␠you␠to␠be · ␠aware␠you␠to␠be · ␠aware␠you␠to␠be

 cut ␠ayou␠to␠be · ␠a�␠to␠be · ␠a␠�␠to␠be

## 38 GUM_bio_holt-50 

输入 The only other Pirates player to have a four-hit game so early in his career was Jack Merson, who went 4 

原生 -for-4␠with␠a␠home␠run␠and␠a␠double␠in␠the 

原文 -for-5␠in␠his␠second␠major␠league␠game␠on␠September␠

### A8801 -for␠␠games␠against␠the␠the␠of␠in␠␠games␠games␠game 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-for|␠|␠games|␠against|1 1 1 1
2|␠a␠home␠run␠and|␠the|␠the|␠of|␠in|1 1 1 1
3|␠a␠double␠in␠the|␠|␠games|␠games|␠game|1 1 1 1

### A8802 -for0␠␠of␠his␠his␠the␠the␠␠with␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-for|0|␠|␠of|1 1 1 1
2|␠a␠home␠run␠and|␠his|␠his|␠the|␠the|1 1 1 1
3|␠a␠double␠in␠the|␠|␠with|␠the|␠of|1 1 1 1

### B8801 -␠and␠␠hit␠␠␠in␠his␠␠game␠debut␠game 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-|␠and|␠|␠hit|1 2 2 2
2|␠a␠home␠run␠and|␠|␠|␠in|␠his|1 1 2 2
3|␠a␠double␠in␠the|␠|␠game|␠debut|␠game|1 1 1 2

 cut -␠␠␠in · ␠␠␠own · ington␠'s

### B8802 -for0␠␠in␠␠␠␠in␠␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-for|0|␠|␠in|4 1 1 1
2|␠a␠home␠run␠and|␠|␠|␠|␠in|1 1 1 1
3|␠a␠double␠in␠the|␠|␠|␠|␠|1 1 1 1

 cut -for␠in␠in. · ␠Heon␠was␠was · ␠on␠and.

### C8801 -for0␠his␠10␠␠100␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-for|0|␠his|␠|1 1 1 1
2|␠a␠home␠run␠and|1|0|␠|␠|1 1 1 1
3|␠a␠double␠in␠the|1|0|0|␠|4 1 1 1

 offplan -for␠␠␠ · 10␠in␠ · 2␠␠The␠

 swap -for0␠with␠ · 21␠␠ · 10␠hits␠

 cut -for␠␠. · ␠He␠␠the. · ␠He␠␠the.

### C8802 --for␠in,␠␠his␠,␠0␠in, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-|-for|␠in|,|1 1 1 1
2|␠a␠home␠run␠and|␠|␠his|␠|,|4 1 1 1
3|␠a␠double␠in␠the|␠|0|␠in|,|4 1 1 1

 offplan --␠in␠in · ␠1␠, · ␠but␠The␠his␠in

 swap --hit␠and, · ␠in␠against␠in, · ␠with␠the␠in,

 cut -insers, · ␠inacing, · ␠andinging,

### D8801 -␠␠␠1␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-|␠|␠|␠|2 2 2 2
2|␠a␠home␠run␠and|1|␠|␠|␠|2 2 2 2
3|␠a␠double␠in␠the|1|␠|␠|␠|2 2 2 2

 cut -␠in␠␠ · 1␠the␠␠ · 1␠game␠␠

### D8802 -for0␠in␠1␠games␠games␠11␠in␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-for|0|␠in|␠|1 3 1 1
2|␠a␠home␠run␠and|1|␠games|␠games|␠|1 1 1 1
3|␠a␠double␠in␠the|1|1|␠in|␠|1 1 1 1

 cut -nin␠gameserson · ␠innin␠inerson · ␠thenin␠inerson

### E8801 -␠in,␠with␠the␠in␠␠hitting␠␠in,␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-|␠in|,|␠with|2 2 1 2
2|␠a␠home␠run␠and|␠the|␠in|␠|␠hitting|1 1 1 2
3|␠a␠double␠in␠the|␠|␠in|,|␠in|2 2 1 2

 offplan -␠␠␠ · 1␠␠␠ · 1␠␠in␠

 swap -␠in,␠with · ␠the␠in␠␠hitting · ␠␠in,␠in

 cut -␠M, · ␠with␠in␠␠ · 1␠␠'s

### E8802 -for0␠to␠overtake2␠his␠his␠career2␠to␠career 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-for-4␠with|-for|0|␠to|␠over|4 4 4 4
2|␠a␠home␠run␠and|take|2|␠his|␠his|1 4 4 4
3|␠a␠double␠in␠the|␠career|2|␠to|␠career|4 4 4 1

 offplan -for0␠to␠over · take上␠him␠last · ␠year。␠to␠April

 swap -for0␠to␠with · ␠the␠Pittsburgh␠to␠Pittsburgh · ␠Pirates队␠to␠Pirates

 cut -forallhe␠games · ␠byBYheBe · ␠the�hebe

## 39 GUM_voyage_york-12 

输入 Captured by the Vikings 866, the city quickly took on a new identity as Jorvik (pron 

原生 ounced␠"JOR-veek").␠The␠Vikings␠were␠the 

原文 ounced␠"Yor-vik")␠and␠experienced␠a␠major␠urban

### A8801 ounced␠as␠the)␠in),).).␠The␠and␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|␠as|␠the|)|1 1 1 1
2|-veek").|␠in|),|).|).|1 1 1 1
3|␠The␠Vikings␠were␠the|␠The|␠and|␠of|␠to|1 1 1 1

### A8802 ounced␠")␠"J),␠the␠of␠the␠"␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|␠"|)|␠"|1 1 1 1
2|-veek").|J|),|␠the|␠of|1 1 1 1
3|␠The␠Vikings␠were␠the|␠the|␠"|␠the|␠of|1 1 1 1

### B8801 ounced,).␠the␠name␠of␠of␠name,␠was.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|,|).|␠the|2 2 2 2
2|-veek").|␠name|␠of|␠of|␠name|2 2 2 2
3|␠The␠Vikings␠were␠the|,|␠was|.|␠the|2 2 2 2

 cut ounced,)), · ␠theland␠(on · ␠the))),

### B8802 ounced).␠the␠was␠name␠was␠a␠was␠a␠the␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|).|␠the|␠was|4 4 1 1
2|-veek").|␠name|␠was|␠a|␠was|4 1 1 1
3|␠The␠Vikings␠were␠the|␠a|␠the|␠a|␠was|4 4 1 1

 cut ounced)),) · ␠and␠of␠(. · ␠The␠of␠was␠was

### C8801 ounced␠").␠the␠Viking␠was␠was␠Viking..␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|␠"|).|␠the|4 1 1 1
2|-veek").|␠Viking|␠was|␠was|␠Viking|1 1 1 1
3|␠The␠Vikings␠were␠the|.|.|␠the|␠the|1 1 1 1

 offplan ounced␠it␠the␠the · ),),␠the, · ␠and␠the␠of␠the

 swap ounced␠").␠the · ␠Viking␠was␠was␠Viking · ..␠the␠the

 cut ounced)),. · ␠The.␠the. · ␠Vikings.␠was.

### C8802 ounced␠theed,␠meaning).ed,␠the␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|␠the|ed|,|4 1 1 1
2|-veek").|␠meaning|).|ed|,|4 4 1 1
3|␠The␠Vikings␠were␠the|␠the|␠the|ers|,|4 1 1 1

 offplan ounced).ed). · ␠The␠Theed, · ␠a␠theed,

 swap ounced␠theed, · ␠meaning␠byed, · ␠in).ed,

 cut ounced,ed, · ␠or,ing, · ␠from),ing,

### D8801 ounced),␠the␠the␠name␠of␠(␠the␠Viking.␠(␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|),|␠the|␠the|2 2 2 2
2|-veek").|␠name|␠of|␠(|␠the|2 2 2 2
3|␠The␠Vikings␠were␠the|␠Viking|.|␠(|␠the|2 2 2 2

 cut ounced),),) · ␠and),␠(, · ␠)␠the␠(,

### D8802 ounced).ed,␠the␠the␠the␠the␠the␠city␠city␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|).|ed|,|2 1 1 1
2|-veek").|␠the|␠the|␠the|␠the|1 1 1 1
3|␠The␠Vikings␠were␠the|␠the|␠city|␠city|␠the|1 1 1 1

 cut ounced␠toedu · ick),),) · ␠the地ing␠the

### E8801 .␠was).,␠can.城␠was.␠be城, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|.|␠was|).|,|2 2 1 2
2|-veek").|␠can|.|城|␠was|2 2 1 2
3|␠The␠Vikings␠were␠the|.|␠be|城|,|2 2 1 2

 offplan .␠was␠was␠ · 1␠was)., · ␠can␠was,␠the

 swap .␠was)., · ␠the's的, · ␠the's's,

 cut ouncedor義, · ␠theor義, · ␠theor義,

### E8802 ounced␠its␠to).␠The␠Vikings␠to␠Viking␠had␠were␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ounced␠"JOR|ounced|␠its|␠to|).|4 4 4 1
2|-veek").|␠The|␠Vikings|␠to|␠Viking|4 4 4 4
3|␠The␠Vikings␠were␠the|␠had|␠were|␠to|␠be|4 4 4 4

 offplan ounced).␠to). · ␠TheJ␠to␠be · ␠the，␠to␠be

 swap ounced␠the␠to). · ␠The␠was␠to␠Viking · ␠culture␠Vikings␠to␠be

 cut ounced�ited␠be · ik�␠the␠be · ik�urope␠be

## 40 GUM_podcast_addiction-17 

输入 So what I'd like to find out by the time this episode is 

原生 ␠over␠is␠what␠the␠audience␠thinks␠of␠the␠show.␠I'm 

原文 ␠over␠is␠whether␠I'm␠addicted␠to␠sugar␠or␠I␠just␠really

### A8801 ␠over␠over␠is␠is␠how␠you␠of␠that␠thing␠you␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠over|␠is|␠is|2 1 1 1
2|␠audience␠thinks␠of␠the|␠how|␠you|␠of|␠that|2 1 1 1
3|␠show.␠I'm|␠thing|␠you|␠of|␠to|1 1 1 1

### A8802 ␠over,␠I␠of␠course␠course␠the␠of␠course␠I,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|,|␠I|␠of|1 1 1 1
2|␠audience␠thinks␠of␠the|␠course|␠course|␠the|␠of|1 1 1 1
3|␠show.␠I'm|␠course|␠I|,|␠of|1 1 1 1

### B8801 ␠over␠is␠finished␠finished,␠I␠is␠what␠I,␠is␠what 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠is|␠finished|␠finished|2 2 2 2
2|␠audience␠thinks␠of␠the|,|␠I|␠is|␠what|2 2 2 2
3|␠show.␠I'm|␠I|,|␠is|␠what|2 2 2 2

 cut ␠over␠␠ed · ,␠has␠is␠is · ␠a,␠ed

### B8802 ␠over␠␠␠is␠that␠␠a␠I␠have␠a␠␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠|␠|␠is|4 1 1 1
2|␠audience␠thinks␠of␠the|␠that|␠|␠a|␠I|4 1 1 1
3|␠show.␠I'm|␠have|␠a|␠|␠is|4 1 1 1

 cut ␠over␠is␠is. · ␠I␠of␠(␠( · ␠(␠of).

### C8801 ␠over␠finished,␠and␠I␠the,␠is␠not,,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠finished|,|␠and|1 1 1 1
2|␠audience␠thinks␠of␠the|␠I|␠the|,|␠is|1 1 1 1
3|␠show.␠I'm|␠not|,|,|␠I|2 1 1 1

 offplan ␠over␠finished␠I, · ␠is,,␠is · ,,,␠the

 swap ␠over␠finished,␠and · ␠I␠the.␠I · 'm,,␠I

 cut ␠over,␠the. · ␠I.,. · ␠I,,,

### C8802 ␠over␠finisheded,␠is␠would␠I,␠as␠have␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠finished|ed|,|4 4 1 1
2|␠audience␠thinks␠of␠the|␠is|␠would|␠I|,|4 4 1 1
3|␠show.␠I'm|␠as|␠have|␠a|,|4 4 4 1

 offplan ␠over␠ised␠complete · ,␠of␠of, · ␠of␠of,,

 swap ␠over␠completeed, · ␠is␠would␠I, · ␠if␠have␠the,

 cut ␠over␠ised, · ␠and,ers, · ␠and,ers,

### D8801 ␠over␠is␠␠is␠the␠the␠␠is␠the␠the␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠is|␠|␠is|2 2 2 2
2|␠audience␠thinks␠of␠the|␠the|␠the|␠|␠is|2 2 2 2
3|␠show.␠I'm|␠the|␠the|␠|␠and|2 2 2 2

 cut ␠over␠is␠, · ␠and,,, · ␠and,,,

### D8802 ␠over␠finished␠finished␠I'm，␠finished,␠finished完␠finished␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|␠finished|␠finished|␠I|1 1 1 1
2|␠audience␠thinks␠of␠the|'m|，|␠finished|,|1 1 1 1
3|␠show.␠I'm|␠finished|完|␠finished|␠I|1 1 1 1

 cut ␠over␠finished␠finished␠be · ␠finished␠finished␠finishedu · ␠finished↵↵uu

### E8801 ␠over's完成␠finished.'s,,完成,,␠finished 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠over|'s|完成|␠finished|2 2 1 2
2|␠audience␠thinks␠of␠the|.|'s|,|,|2 2 1 2
3|␠show.␠I'm|完成|,|,|␠finished|2 2 1 2

 offplan ␠over␠finished␠finished␠ · 1,,␠the · ␠,,␠the

 swap ␠over's完成␠finished · ↵↵	的␠is · ␠the␠to的's

 cut ␠overor演, · ␠isor␠the␠is · oror␠the,

### E8802 ␠done␠aired␠to␠be␠theShe␠to␠be␠the她␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠over␠is␠what␠the|␠done|␠aired|␠to|␠be|4 4 4 4
2|␠audience␠thinks␠of␠the|␠the|She|␠to|␠be|4 4 4 4
3|␠show.␠I'm|␠the|她|␠to|␠be|4 4 4 4

 offplan ␠over␠�␠to␠be · ␠a␠主␠to␠be · ␠a，␠to␠be

 swap ␠over␠aired␠to␠be · ␠the？␠to␠be · ␠the？␠to␠be

 cut ␠over�␠to␠be · ␠the.She␠to␠be · ␠a.She␠to␠be

## 41 GUM_news_questionnaire-8 

输入 The forms are part of Prime Minister Rishi Sunak's effort to clear the nation's 

原生 ␠debt␠and␠boost␠the␠economy.↵The␠government␠has␠also␠announced␠plans 

原文 ␠92,000␠asylum␠claim-␠'legacy

### A8801 ␠debt␠air␠of␠debt␠from␠and␠and␠debt␠from␠from␠debt␠debt 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|␠air|␠of|␠debt|1 1 1 1
2|␠economy.↵The␠government|␠from|␠and|␠and|␠debt|1 1 1 1
3|␠has␠also␠announced␠plans|␠from|␠from|␠debt|␠debt|1 1 1 1

### A8802 ␠debts␠of␠of␠£␠£,␠of␠which␠£␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|s|␠of|␠of|3 1 1 1
2|␠economy.↵The␠government|␠£|␠£|,|␠of|1 1 1 1
3|␠has␠also␠announced␠plans|␠which|␠£|␠the|␠of|1 1 1 1

### B8801 ␠debt␠of␠infrastructure␠the␠country␠a␠said␠be␠the,.↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|␠of|␠infrastructure|␠the|1 1 1 1
2|␠economy.↵The␠government|␠country|␠a|␠said|␠be|1 1 2 2
3|␠has␠also␠announced␠plans|␠the|,|.↵|␠the|2 1 2 2

 cut ␠infrastructure␠and.↵ed · ␠the␠to␠saided · ␠the␠to.↵ed

### B8802 ␠infrastructure␠The␠the␠of␠the.↵␠␠to↵↵␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠infrastructure|␠The|␠the|␠of|3 1 1 1
2|␠economy.↵The␠government|␠the|.↵|␠|␠to|1 1 1 1
3|␠has␠also␠announced␠plans|↵|↵|␠a|␠is|4 1 1 1

 cut ␠debt␠of␠(. · ␠)␠of␠). · ␠A␠of␠(␠(

### C8801 ␠debt␠of␠of␠to␠£␠£␠debt␠and␠to␠The␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|␠of|␠of|␠to|1 1 1 1
2|␠economy.↵The␠government|␠£|␠£|␠debt|␠and|1 1 1 1
3|␠has␠also␠announced␠plans|␠to|␠The|␠the|␠to|1 1 1 1

 offplan ␠debt␠of␠of␠and · ␠to␠be␠debt␠debt · .␠The.↵,

 swap ␠debt␠of␠of␠and · ␠debt␠£␠debt␠and · ␠debt␠The␠debt␠debt

 cut ␠debtS␠of, · ␠which,,, · ␠and,␠the,

### C8802 ␠debt␠ofers,␠including␠the␠and,␠the␠the␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|␠of|ers|,|4 1 1 1
2|␠economy.↵The␠government|␠including|␠the|␠and|,|4 4 4 1
3|␠has␠also␠announced␠plans|␠the|␠the|␠and|,|4 4 1 1

 offplan ␠debt␠of␠of␠backlog · ,.↵.↵.↵ · .↵␠the.↵.↵

 swap ␠infrastructure␠of␠of, · ␠which␠and␠and, · ␠and␠and␠and,

 cut ␠debt-packeders, · ␠whichbeding, · ␠andbeding,

### D8801 ␠infrastructure␠of,␠and␠to␠the,,␠and␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠infrastructure|␠of|,|␠and|2 2 2 2
2|␠economy.↵The␠government|␠to|␠the|,|,|2 2 2 2
3|␠has␠also␠announced␠plans|␠and|␠the|,|␠and|2 2 2 2

 cut ␠infrastructure␠by,, · ␠and␠the,, · ,,,,

### D8802 ␠debt␠of␠backlog␠to␠help,␠the␠The␠Prime␠a␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|␠of|␠backlog|␠to|3 1 1 1
2|␠economy.↵The␠government|␠help|,|␠the|␠The|1 1 1 1
3|␠has␠also␠announced␠plans|␠Prime|␠a|␠is|␠the|1 1 1 1

 cut ␠debts␠market␠he · ␠hassled␠be · ␠thetoed␠the

### E8801 ␠infrastructure␠of政,␠and␠and,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠infrastructure|␠of|政|,|2 2 1 2
2|␠economy.↵The␠government|␠and|␠and|,|,|2 2 1 2
3|␠has␠also␠announced␠plans|␠and|,|,|,|2 2 1 2

 offplan ␠␠air,, · ␠and,,␠the · ␠␠to,,

 swap ␠infrastructure␠of政, · ␠and␠to,, · ␠and,政,

 cut ␠infrastructureish政, · ␠whichish␠the␠the · ␠ai國,

### E8802 ␠debt␠of␠to␠debt␠by␠£␠to␠creditors␠by␠the␠to␠creditors 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠debt␠and␠boost␠the|␠debt|␠of|␠to|␠debt|1 1 1 1
2|␠economy.↵The␠government|␠by|␠£|␠to|␠creditors|4 1 1 1
3|␠has␠also␠announced␠plans|␠by|␠the|␠to|␠creditors|4 1 1 1

 offplan ␠debt，␠backlog␠ahead · ␠of␠his␠to.He · ␠said␠Prime␠to␠his

 swap ␠debt␠of␠to␠ahead · ␠of␠his␠to␠debt · ␠deal上␠summit␠announcement

 cut ␠debt�␠the␠security · ␠of␠␠the␠capital · ␠city�␠toury

## 42 GUM_bio_holt-57 

输入 In 2013, Holt played in 26 

原生 ␠games.␠He␠averaged␠60␠minutes␠per␠game.␠How 

原文 ␠games,␠hitting␠.203␠with␠11␠RBI

### A8801 ␠games␠games␠games␠games.␠and␠games␠games␠games␠games␠games␠games 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|␠games|␠games|1 1 1 1
2|␠60␠minutes|.|␠and|␠games|␠games|1 1 1 1
3|␠per␠game.␠How|␠games|␠games|␠games|␠games|1 1 1 1

### A8802 ␠games␠games␠games␠of␠the␠and␠␠he␠played␠␠he␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|␠games|␠of|3 1 1 1
2|␠60␠minutes|␠the|␠and|␠|␠he|4 1 1 1
3|␠per␠game.␠How|␠played|␠|␠he|␠|1 1 1 1

### B8801 ␠games␠games␠games␠games,␠and␠the␠the␠number␠games␠␠games 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|␠games|␠games|1 1 1 1
2|␠60␠minutes|,|␠and|␠the|␠the|2 2 1 1
3|␠per␠game.␠How|␠number|␠games|␠|␠games|1 2 2 2

 cut ␠games␠and␠games␠games · ,␠played␠playeded · ␠in␠games␠games␠games

### B8802 ␠games1␠games␠games.␠The1␠and␠the1␠1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|1|␠games|␠games|1 1 1 1
2|␠60␠minutes|.|␠The|1|␠and|1 1 1 1
3|␠per␠game.␠How|␠the|1|␠|1|4 1 1 1

 cut ␠games␠games␠games␠games · .... · ␠In␠of␠was␠was

### C8801 ␠games␠games␠games␠and␠scored␠␠games␠and␠␠The␠games␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|␠games|␠and|1 1 1 1
2|␠60␠minutes|␠scored|␠|␠games|␠and|1 1 1 1
3|␠per␠game.␠How|␠|␠The|␠games|␠and|1 1 1 1

 offplan ␠games␠games␠games␠games · .␠The,␠the · ,,,,

 swap ␠games␠games␠games␠and · ␠scored␠␠games␠and · ␠␠The␠games␠and

 cut ␠games␠games␠games. · ␠In␠␠gamesed · ␠games␠games␠gamesed

### C8802 ␠games␠games␠games␠games.␠gamesed,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|␠games|␠games|3 1 1 1
2|␠60␠minutes|.|␠games|ed|,|4 1 1 1
3|␠per␠game.␠How|␠and|␠the|ed|,|4 4 1 1

 offplan ␠games␠games␠games␠games · .␠the␠and, · ␠and␠he,,

 swap ␠games␠games␠games␠games · .␠gamesed, · ␠and␠theed,

 cut ␠games␠gamesers, · ␠and␠gamesing, · ␠and␠gamesers,

### D8801 ␠games␠games␠␠␠0␠␠and␠␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|␠|␠|2 2 2 2
2|␠60␠minutes|␠|0|␠|␠and|2 2 2 2
3|␠per␠game.␠How|␠|␠|␠|␠|2 2 2 2

 cut ␠games␠games,␠games · ,␠scored,, · ␠and␠games,,

### D8802 ␠games场␠games␠1␠the␠games␠He..␠games1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|场|␠games|␠|3 1 1 1
2|␠60␠minutes|1|␠the|␠games|␠He|1 1 1 1
3|␠per␠game.␠How|.|.|␠games|1|1 1 1 1

 cut ␠games角␠games␠in · ␠the␠games␠games␠in · ␠the␠games␠the␠play

### E8801 ␠games␠games场␠games...,␠and␠played␠␠played 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|␠games|场|␠games|2 2 1 2
2|␠60␠minutes|.|.|.|,|2 2 1 2
3|␠per␠game.␠How|␠and|␠played|␠|␠played|2 1 1 2

 offplan ␠games␠games␠games␠ · 1␠the,␠ · 2␠,␠

 swap ␠games␠games场␠games · .␠games,, · ␠and␠Holt,␠played

 cut ␠gamesats球␠ · 1ik␠␠played · ␠␠球␠

### E8802 ␠games场␠games␠games␠and␠his␠to␠he␠had␠played␠to.He 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠games.␠He␠averaged|␠games|场|␠games|␠games|4 4 4 4
2|␠60␠minutes|␠and|␠his|␠to|␠he|4 4 4 4
3|␠per␠game.␠How|␠had|␠played|␠to|.He|4 4 4 4

 offplan ␠games场␠games␠games · ␠and全国␠to␠he · .He，␠to.He

 swap ␠games全国␠football␠games · .␠China␠to.He · ␠games␠had␠to␠games

 cut ␠games�␠football␠games · ␠anderry␠to␠games · .erry␠to␠games

## 43 GUM_textbook_stats-21 

输入 You can think of the median as the middle value, but 

原生 ␠it␠is␠not␠always␠the␠middle␠value.␠The␠median␠is␠the 

原文 ␠it␠does␠not␠actually␠have␠to␠be␠one␠of␠the␠observed␠values

### A8801 ␠it␠you␠of␠you␠of␠you␠of␠think␠of␠you␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠it|␠you|␠of|␠you|2 1 1 1
2|␠the␠middle␠value.|␠of|␠you|␠of|␠think|1 1 1 1
3|␠The␠median␠is␠the|␠of|␠you|␠of|␠that|1 1 1 1

### A8802 ␠it␠you␠it␠of␠a␠the␠a␠of␠a␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠it|␠you|␠it|␠of|1 1 1 1
2|␠the␠middle␠value.|␠a|␠the|␠a|␠of|1 1 1 1
3|␠The␠median␠is␠the|␠a|␠of|␠the|␠of|1 1 1 1

### B8801 ␠the␠is␠is␠not␠a␠a␠a␠the␠median␠a.␠median 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠the|␠is|␠is|␠not|2 2 2 2
2|␠the␠middle␠value.|␠a|␠a|␠a|␠the|2 2 2 2
3|␠The␠median␠is␠the|␠median|␠a|.|␠median|2 2 2 2

 cut ␠the␠is␠said␠is · ␠the␠is␠(ical · )))ical

### B8802 ␠in␠of␠a␠is␠not␠a␠a,␠b␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠in|␠of|␠a|␠is|4 1 1 1
2|␠the␠middle␠value.|␠not|␠a|␠a|,|4 1 1 1
3|␠The␠median␠is␠the|␠b|␠a|␠a|␠is|4 1 1 1

 cut ␠in␠of␠is␠is · ␠not␠of,. · ␠The␠of␠is␠is

### C8801 ␠it␠median.␠you␠can␠the.␠you␠can␠calculate.␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠it|␠median|.|␠you|1 1 1 1
2|␠the␠middle␠value.|␠can|␠the|.|␠you|1 1 1 1
3|␠The␠median␠is␠the|␠can|␠calculate|.|␠you|1 1 1 1

 offplan ␠it,␠is␠is · ␠not␠a␠the␠a · ␠number␠number,␠is

 swap ␠it␠median.␠you · ␠can␠you.␠you · ␠can␠you.␠you

 cut ␠it,,. · ␠The,,. · ␠The,,,

### C8802 ␠it␠caners,␠and␠anding,␠and␠theing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠it|␠can|ers|,|4 1 1 1
2|␠the␠middle␠value.|␠and|␠and|ing|,|4 4 1 1
3|␠The␠median␠is␠the|␠and|␠the|ing|,|4 4 1 1

 offplan ␠it␠is␠in␠is · ␠not␠differented, · ␠so␠the␠and.

 swap ␠it␠can␠it, · ␠it␠the␠the, · ␠it␠the␠the,

 cut ␠it␠ising␠is · ␠noteded, · ␠andeding,

### D8801 ␠in␠is␠the␠is␠the␠a␠␠is␠the␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠in|␠is|␠the|␠is|2 2 2 2
2|␠the␠middle␠value.|␠the|␠a|␠|␠is|2 2 2 2
3|␠The␠median␠is␠the|␠the|␠the|,|␠the|2 2 2 2

 cut ␠in␠is␠is␠is · ␠a␠the,, · ␠and,,,

### D8802 ␠the␠median␠the␠the␠middle␠of␠value␠median␠is␠a␠median␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠the|␠median|␠the|␠the|1 1 1 1
2|␠the␠middle␠value.|␠middle|␠of|␠value|␠median|1 1 1 1
3|␠The␠median␠is␠the|␠is|␠a|␠median|␠the|1 1 1 1

 cut ␠the␠is␠isn · ␠thatsallyn · ␠the的␠then

### E8801 ␠the␠can␠always␠is␠a␠to␠a␠to␠to␠to␠median, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠the|␠can|␠always|␠is|2 2 1 2
2|␠the␠middle␠value.|␠a|␠to|␠a|␠to|2 2 2 2
3|␠The␠median␠is␠the|␠to|␠to|␠median|,|2 2 2 2

 offplan ␠the␠in,'s · ␠median,,, · ␠is␠is,,

 swap ␠the␠can␠does␠is · ␠the␠of,␠a · ,..,

 cut ␠the␠is法's · ␠theě␠the's · ␠the␠of␠the,

### E8802 ␠the␠you␠to␠be␠sure␠you␠to␠be␠sure．␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it␠is␠not␠always|␠the|␠you|␠to|␠be|4 4 4 4
2|␠the␠middle␠value.|␠sure|␠you|␠to|␠be|4 4 4 4
3|␠The␠median␠is␠the|␠sure|．|␠to|␠be|4 4 4 4

 offplan ␠the␠isn␠to␠be · ␠the␠lower␠to␠be · ␠the␠数␠to␠be

 swap ␠the␠isn␠to␠be · ␠theyou␠to␠be · ␠the␠middle␠to␠be

 cut ␠the）␠to␠be · ␠the）␠to␠be · ␠the）␠to␠be

## 44 GUM_academic_theropod-34 

输入 Due to the phylogenetic relatedness, extant birds have 

原生 ␠a␠wide␠range␠of␠morphological␠and␠physiological␠adaptations␠to␠their␠environment 

原文 ␠been␠used␠to␠inform␠functional␠aspects␠of␠non-avian␠dinosaur␠locom

### A8801 ␠evolved␠different␠different␠different␠types␠structures␠of␠structures.␠and␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠evolved|␠different|␠different|␠different|1 1 1 1
2|␠morphological␠and␠physiological|␠types|␠structures|␠of|␠structures|1 1 1 1
3|␠adaptations␠to␠their␠environment|.|␠and|␠of|␠to|1 1 1 1

### A8802 ␠evolved␠been␠been␠of␠feathers␠and,␠of␠which␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠evolved|␠been|␠been|␠of|1 1 1 1
2|␠morphological␠and␠physiological|␠feathers|␠and|,|␠of|1 1 1 1
3|␠adaptations␠to␠their␠environment|␠which|␠and|␠the|␠of|1 1 1 1

### B8801 ␠a␠a␠on␠different␠number,␠as␠species,␠a.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|␠a|␠on|␠different|2 2 2 2
2|␠morphological␠and␠physiological|␠number|,|␠as|␠species|2 2 2 2
3|␠adaptations␠to␠their␠environment|,|␠a|.|␠the|2 2 2 2

 cut ␠a,␠al · ,,␠(ical · ,,ianical

### B8802 ␠a␠a␠a␠to␠a,␠a␠to␠a,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|␠a|␠a|␠to|4 1 1 1
2|␠morphological␠and␠physiological|␠a|,|␠a|␠to|4 1 1 1
3|␠adaptations␠to␠their␠environment|␠a|,|␠a|,|4 1 1 1

 cut ␠evolved␠of␠and␠( · ␠))). · .↵␠of.↵.

### C8801 ␠evolved␠same␠a␠and␠b␠as.␠the␠number..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠evolved|␠same|␠a|␠and|1 1 1 1
2|␠morphological␠and␠physiological|␠b|␠as|.|␠the|1 1 1 1
3|␠adaptations␠to␠their␠environment|␠number|.|.|␠the|1 1 1 1

 offplan ␠evolved␠been␠the, · ␠which␠have␠of. · ␠in␠The,.

 swap ␠evolved␠same␠a␠and · ␠b␠be.␠the · ␠correct␠of␠of␠the

 cut ␠evolved␠been␠the. · ␠... · ␠to.␠the.

### C8802 ␠a␠differented,␠orured,␠be,ation, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|␠different|ed|,|4 1 1 1
2|␠morphological␠and␠physiological|␠or|ur|ed|,|4 1 1 1
3|␠adaptations␠to␠their␠environment|␠be|,|ation|,|1 1 1 1

 offplan ␠a␠differented, · ␠or␠than␠and, · ␠from␠aation,

 swap ␠a␠differented, · ␠orured, · ␠be,ation,

 cut ␠asers, · ␠andsers, · ␠andsers,

### D8801 ␠a␠a␠(␠and␠a␠the␠(␠and␠a␠the␠(␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|␠a|␠(|␠and|2 2 2 2
2|␠morphological␠and␠physiological|␠a|␠the|␠(|␠and|2 2 2 2
3|␠adaptations␠to␠their␠environment|␠a|␠the|␠(|␠and|2 2 2 2

 cut ␠a␠bodies,, · ␠andaceous,, · ␠andase,,

### D8802 ␠a␠different␠a␠the␠birdsthan␠relationship␠the␠birds␠a␠family␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|␠different|␠a|␠the|1 1 1 1
2|␠morphological␠and␠physiological|␠birds|than|␠relationship|␠the|1 1 1 1
3|␠adaptations␠to␠their␠environment|␠birds|␠a|␠family|␠the|1 1 1 1

 cut ␠as␠aus · ps␠speciesu · .s␠speciesu

### E8801 ␠a-specific␠evolved,␠and-like␠species,␠the␠birds␠birds, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|-specific|␠evolved|,|2 2 1 2
2|␠morphological␠and␠physiological|␠and|-like|␠species|,|2 2 1 2
3|␠adaptations␠to␠their␠environment|␠the|␠birds|␠birds|,|2 1 1 2

 offplan ␠a␠a␠evolved␠ · 1␠that␠species␠ · 2␠is.↵↵␠

 swap ␠a-specific␠evolved, · ␠and-specific,-specific · ,-specific␠evolved,

 cut ␠ays鳥, · ␠andys鳥, · ␠andys鳥,

### E8802 ␠a␠been␠to␠be␠divided�␠to␠be␠classified␠different␠to␠into 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠wide␠range␠of|␠a|␠been|␠to|␠be|4 1 1 1
2|␠morphological␠and␠physiological|␠divided|�|␠to|␠be|4 4 4 4
3|␠adaptations␠to␠their␠environment|␠classified|␠different|␠to|␠into|4 1 4 4

 offplan ␠a形态␠to␠been · ␠a␠类␠to␠be · ␠a，␠to␠be

 swap ␠a␠been␠to␠be · ␠a�␠to␠be · ␠a␠species␠to␠be

 cut ␠a�␠to␠be · ␠a�␠to␠be · ␠a�␠to␠birds

## 45 GUM_interview_mcguire-49 

输入 While Pride and Prejudice will attract many readers, I don't know 

原生 ␠if␠it␠will␠attract␠many␠writers.␠I␠think␠it␠will␠attract 

原文 ␠about␠O'Reilly's␠latest␠tome␠on␠XML␠...␠though␠I

### A8801 ␠if␠how␠of␠who␠it␠you␠readers␠will␠read␠read␠the␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠if|␠how|␠of|␠who|2 1 1 1
2|␠many␠writers.␠I|␠it|␠you|␠readers|␠will|2 1 1 1
3|␠think␠it␠will␠attract|␠read|␠read|␠the|␠it|1 1 1 1

### A8802 ␠how␠how␠I␠of␠course␠it␠it␠of␠course␠to␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠how|␠how|␠I|␠of|1 1 1 1
2|␠many␠writers.␠I|␠course|␠it|␠it|␠of|1 1 1 1
3|␠think␠it␠will␠attract|␠course|␠to|␠I|␠of|1 1 1 1

### B8801 ␠if␠how's␠how␠many␠will␠will␠will␠be␠will␠the␠read 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠if|␠how|'s|␠how|2 1 2 2
2|␠many␠writers.␠I|␠many|␠will|␠will|␠will|1 1 2 1
3|␠think␠it␠will␠attract|␠be|␠will|␠the|␠read|1 2 1 1

 cut ␠if␠L's's · ␠␠L␠willions · ,␠L␠will␠will

### B8802 ␠how␠the␠a␠to␠be.␠a␠will␠be␠a␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠how|␠the|␠a|␠to|4 4 1 1
2|␠many␠writers.␠I|␠be|.|␠a|␠will|4 1 1 1
3|␠think␠it␠will␠attract|␠be|␠a|␠a|␠to|4 4 1 1

 cut ␠if␠of.. · ____␠of␠is␠is · ↵␠of..

### C8801 ␠how␠number.␠I␠think..␠and.␠I.␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠how|␠number|.|␠I|1 1 1 1
2|␠many␠writers.␠I|␠think|.|.|␠and|2 1 1 1
3|␠think␠it␠will␠attract|.|␠I|.|␠I|1 1 1 1

 offplan ␠if␠what␠I. · ␠will␠will␠will. · ␠I␠I␠will␠a

 swap ␠how␠number.␠I · 'm..␠the · .␠reader.␠I

 cut ␠how␠how,. · ␠is,,. · ␠I,,,

### C8802 ␠how␠whaters,␠the␠caners,␠will␠the␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠how|␠what|ers|,|4 4 4 1
2|␠many␠writers.␠I|␠the|␠can|ers|,|4 4 4 1
3|␠think␠it␠will␠attract|␠will|␠the|␠the|,|4 4 4 1

 offplan ␠how␠how␠how␠how · ␠it␠will␠I. · ␠I␠I␠it.

 swap ␠how␠aers, · ␠the␠caners, · ␠and␠theers,

 cut ␠how␠whaters, · ␠the,ers, · ␠orsers,

### D8801 ␠if␠how␠I␠the␠I␠will␠will␠will,␠to␠␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠if|␠how|␠I|␠the|2 2 2 2
2|␠many␠writers.␠I|␠I|␠will|␠will|␠will|2 2 2 2
3|␠think␠it␠will␠attract|,|␠to|␠|␠be|2 2 2 2

 cut ␠if␠the,, · ␠the,,, · ␠and,,,

### D8802 ␠how␠enough␠how␠what␠it␠is␠has␠it␠not␠is␠readers␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠how|␠enough|␠how|␠what|1 1 1 1
2|␠many␠writers.␠I|␠it|␠is|␠has|␠it|1 1 1 1
3|␠think␠it␠will␠attract|␠not|␠is|␠readers|␠it|1 1 1 1

 cut ␠how的's␠I · ␠willwill␠will␠be · ␠ableI's␠I

### E8801 ␠if␠if,␠how,,,,␠or,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠if|␠if|,|␠how|2 2 1 2
2|␠many␠writers.␠I|,|,|,|,|2 2 1 2
3|␠think␠it␠will␠attract|␠or|,|,|,|2 2 1 2

 offplan ␠how␠how,␠how · ,␠the,, · ␠the,,,

 swap ␠if␠if,␠how · ,␠will,, · ␠or␠will,,

 cut ␠ifora文, · ␠the␠␠␠will · ␠␠␠the␠

### E8802 ␠what␠you␠to␠be␠ayou␠to␠be␠a？␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠will␠attract|␠what|␠you|␠to|␠be|4 4 4 4
2|␠many␠writers.␠I|␠a|you|␠to|␠be|4 4 4 4
3|␠think␠it␠will␠attract|␠a|？|␠to|␠be|4 4 4 4

 offplan ␠what␠�␠how␠how · ␠to␠�␠to␠be · ␠the␠�␠to␠be

 swap ␠what␠you␠to␠be · ␠the你␠to␠be · ␠the？␠to␠be

 cut ␠what�␠to␠be · ␠aelow␠to␠be · ␠aelow␠to␠be

## 46 GUM_fiction_oversite-45 

输入 The doctor has an injection gun and while my mother is focused on my daughter 

原生 ,␠I␠am␠focused␠on␠my␠daughter.␠What␠should␠I␠do 

原文 ,␠she␠puts␠it␠firmly␠against␠my␠mother’s␠arm␠and␠puts

### A8801 's␠she␠she␠she's␠she␠of␠is␠focused␠she␠of␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|'s|␠she|␠she|␠she|1 1 1 1
2|␠on␠my␠daughter.|'s|␠she|␠of|␠is|1 1 1 1
3|␠What␠should␠I␠do|␠focused|␠she|␠of|␠she|1 1 1 1

### A8802 ,,,␠she␠can,␠I␠of␠the␠her␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|,|,|␠she|1 1 1 1
2|␠on␠my␠daughter.|␠can|,|␠I|␠of|1 1 1 1
3|␠What␠should␠I␠do|␠the|␠her|␠the|␠of|1 1 1 1

### B8801 ,,,␠she␠can,,␠use␠the␠to␠to␠medication 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|,|,|␠she|2 2 2 2
2|␠on␠my␠daughter.|␠can|,|,|␠use|2 2 2 2
3|␠What␠should␠I␠do|␠the|␠to|␠to|␠medication|2 2 2 2

 cut ,ie,ing · ␠the␠is,␠the · ,␠is␠the␠the

### B8802 ,,␠a␠I␠can,␠a␠is,.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|,|␠a|␠I|4 4 4 1
2|␠on␠my␠daughter.|␠can|,|␠a|␠is|4 4 4 1
3|␠What␠should␠I␠do|,|.|␠a|␠is|4 4 4 1

 cut ,␠of,, · ␠I␠of␠is. · ␠I␠of␠is.

### C8801 ,,,␠I␠can.␠her␠to␠the␠injection.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|,|,|␠I|1 1 1 1
2|␠on␠my␠daughter.|␠can|.|␠her|␠to|4 1 1 1
3|␠What␠should␠I␠do|␠the|␠injection|.|␠and|1 1 1 1

 offplan ,,,␠she · ␠can.␠the␠shoots · ....

 swap ,,,␠I · ␠can.␠her␠to · ␠the␠injection.␠and

 cut ,,,, · ␠I,␠the. · ␠The,␠the.

### C8802 ,␠sheing,␠she␠caning,␠and,␠her, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|␠she|ing|,|4 4 4 1
2|␠on␠my␠daughter.|␠she|␠can|ing|,|4 4 4 1
3|␠What␠should␠I␠do|␠and|,|␠her|,|4 4 4 1

 offplan ,␠Iing, · ␠she␠caning, · ␠and␠a␠her,

 swap ,␠sheing, · ␠she␠can␠she, · ␠she,␠her,

 cut ,inging, · ␠the,ing, · ␠andinging,

### D8801 ,␠treatment,␠and␠the,,␠and,␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|␠treatment|,|␠and|2 2 2 2
2|␠on␠my␠daughter.|␠the|,|,|␠and|2 2 2 2
3|␠What␠should␠I␠do|,|␠the|,|␠and|2 2 2 2

 cut ,,,, · ␠and,,, · ␠and,,,

### D8802 ,␠she's␠I'm，.She␠injection␠gun␠is注射␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|␠she|'s|␠I|1 1 1 1
2|␠on␠my␠daughter.|'m|，|.She|␠injection|1 1 1 1
3|␠What␠should␠I␠do|␠gun|␠is|注射|␠I|1 1 1 1

 cut ,，，i · 'm的i␠be · ↵↵↵↵␠the␠be

### E8801 ,'s,,␠I,␠her,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|,|'s|,|,|2 2 1 2
2|␠on␠my␠daughter.|␠I|,|␠her|,|2 2 2 2
3|␠What␠should␠I␠do|␠and|,|,|,|2 2 1 2

 offplan ,,'s␠ · 1␠is注射␠ · 1␠I,␠

 swap ,,,, · ␠I,␠can, · ␠the,,,

 cut ,ara婷, · ␠I␠is␠her, · ␠and.␠the.

### E8802 ␠she␠she␠to␠be␠a␠her␠to␠be␠a她␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠I␠am␠focused|␠she|␠she|␠to|␠be|4 4 4 4
2|␠on␠my␠daughter.|␠a|␠her|␠to|␠be|4 4 4 4
3|␠What␠should␠I␠do|␠a|她|␠to|␠be|4 4 4 4

 offplan 's␠she␠to␠be · ␠a她␠to␠be · ␠a她␠to␠be

 swap 's␠she␠to␠be · ␠a␠she␠to␠be · ␠a␠her␠to␠be

 cut 's�␠to␠be · ␠a）␠to␠be · ␠a␠�␠to␠be

## 47 GUM_voyage_phoenix-38 

输入 Phoenix Sky Harbor International Airport (IATA: PHX) +160 

原生 000000000000 

原文 2275-4958␠is␠the␠main

### A8801 0␠is␠of␠is␠a␠the␠of␠airport␠located␠and␠of␠located 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|␠is|␠of|␠is|1 1 1 1
2|0000|␠a|␠the|␠of|␠airport|1 1 1 1
3|0000|␠located|␠and|␠of|␠located|1 1 1 1

### A8802 01,␠of␠which␠␠the␠of␠which␠␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|1|,|␠of|1 1 1 1
2|0000|␠which|␠|␠the|␠of|1 1 1 1
3|0000|␠which|␠|␠of|␠of|1 1 1 1

### B8801 00␠(␠the␠airport␠of␠airport␠the␠airport␠of␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|0|␠(|␠the|2 1 1 1
2|0000|␠airport|␠of|␠airport|␠the|1 1 1 2
3|0000|␠airport|␠of|␠|␠the|1 1 1 2

 cut 0land␠ed · ␠␠␠ed · ␠land␠ed

### B8802 00␠␠is␠a,␠␠a␠major-level␠␠airport 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|0|␠|␠is|1 1 1 1
2|0000|␠a|,|␠|␠a|4 1 1 1
3|0000|␠major|-level|␠|␠airport|1 1 1 1

 cut 0↵↵␠(␠( · ␠)))) · ␠(↵↵␠(␠(

### C8801 00␠Airport␠is␠a␠␠␠1␠␠airport␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|0|␠Airport|␠is|1 1 1 1
2|0000|␠a|␠|␠|␠|1 1 1 1
3|0000|1|␠|␠airport|␠|1 1 1 1

 offplan 00␠(␠is · ␠a␠airport␠Airport␠a · ␠major␠in␠in␠in

 swap 00␠Airport␠is · ␠a␠␠the␠ · ␠airport␠␠airport␠

 cut 01␠Street, · ␠PhoenixLA␠, · ␠Arizona␠Phoenix␠,

### C8802 .␠milesers,␠␠from␠the,␠is␠miles␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|.|␠miles|ers|,|1 1 1 1
2|0000|␠|␠from|␠the|,|4 1 1 1
3|0000|␠is|␠miles|␠the|,|4 1 1 1

 offplan .␠miles␠(, · ␠␠from␠from, · ␠␠Phoenix␠the,

 swap .␠miles␠and, · ␠␠miles␠the, · ␠and␠miles␠and,

 cut 0etersers, · ␠isersed, · ␠isersers,

### D8801 00␠␠is␠a␠a␠a␠a␠␠airport,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|0|␠|␠is|2 2 2 2
2|0000|␠a|␠a|␠a|␠a|2 2 2 2
3|0000|␠|␠airport|,|␠|2 2 2 2

 cut 0.comの↵ · ␠↵↵␠↵ · ␠↵↵↵↵↵↵

### D8802 00↵↵␠11␠airport␠10␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|0|↵↵|␠|1 3 1 1
2|0000|1|1|␠airport|␠|3 3 1 1
3|0000|1|0|␠|␠|3 3 1 1

 cut 0的↵↵i · ata的ani · 表示是是i

### E8801 0,机场,位于,,,机场,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|,|机场|,|2 2 1 2
2|0000|位于|,|,|,|1 2 1 2
3|0000|机场|,|,|,|2 1 1 2

 offplan ,␠Air机场␠ · 1␠机场␠ · 1␠␠␠

 swap 0,机场, · 位于,,, · 机场,,,

 cut 0é國, · 位于in國␠the · ,,國,

### E8802 00␠to␠flight␠information3␠to␠flight␠details，␠to␠flight 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0000|0|0|␠to|␠flight|4 1 1 1
2|0000|␠information|3|␠to|␠flight|1 1 1 1
3|0000|␠details|，|␠to|␠flight|4 4 1 1

 offplan 00␠to,↵↵↵↵ · I机场␠to,↵↵↵↵ · I你␠to,↵↵↵↵

 swap ␠miles0␠to,↵↵↵↵ · What距离␠to␠be · ␠thePhoenix␠to␠be

 cut 0�itedillion · ␠USD�itedillion · ␠USD�␠theernational

## 48 GUM_bio_holt-23 

输入 Brock Wyatt Holt (born June 11, 1988) is an American professional 

原生 ␠wrestler,␠former␠professional␠wrestler,␠and␠former␠professional␠wrestler␠and␠actor 

原文 ␠baseball␠second␠baseman,␠shortstop␠and␠outfielder␠for␠the␠Boston

### A8801 ␠wrestler␠football␠football␠who␠plays␠played␠football␠football␠for␠and␠football␠football 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠football|␠football|␠who|2 1 1 1
2|␠wrestler,␠and␠former|␠plays|␠played|␠football|␠football|1 1 1 1
3|␠professional␠wrestler␠and␠actor|␠for|␠and|␠football|␠football|1 1 1 1

### A8802 ␠wrestler␠football␠football␠of␠the␠he␠the␠of␠the␠he␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠football|␠football|␠of|1 1 1 1
2|␠wrestler,␠and␠former|␠the|␠he|␠the|␠of|1 1 1 1
3|␠professional␠wrestler␠and␠actor|␠the|␠he|␠the|␠of|1 1 1 1

### B8801 ␠wrestler␠figure,␠musician,␠singer␠and␠who,␠a.␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠figure|,|␠musician|1 1 2 2
2|␠wrestler,␠and␠former|,|␠singer|␠and|␠who|2 1 2 2
3|␠professional␠wrestler␠and␠actor|,|␠a|.|␠who|2 1 1 2

 cut ␠wrestlerhead,␠musician · ,␠of,one · ,ie,one

### B8802 ␠wrestler␠baseball␠baseball␠former␠professional␠professional␠professional␠is␠a.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠baseball|␠baseball|␠former|1 4 1 1
2|␠wrestler,␠and␠former|␠professional|␠professional|␠professional|␠is|4 1 1 1
3|␠professional␠wrestler␠and␠actor|␠a|.|␠a|␠is|4 1 1 1

 cut ␠baseball␠goalkeeper␠(␠( · ␠Heawn␠(. · ␠Heellは␠was

### C8801 ␠wrestler.␠football␠and␠baseball..␠and␠he..␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|.|␠football|␠and|1 1 1 1
2|␠wrestler,␠and␠former|␠baseball|.|.|␠and|1 1 1 1
3|␠professional␠wrestler␠and␠actor|␠he|.|.|␠and|1 1 1 1

 offplan ␠wrestler.␠football␠boxer · .␠he,. · ␠he␠have␠is␠the

 swap ␠wrestler.␠basketball␠and · ␠football␠he.␠and · ␠he␠former.␠and

 cut ␠wrestler␠football␠football. · ␠He.,. · ␠He.,.

### C8802 ␠wrestler␠basketballer,␠and␠and␠and,␠a␠the␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠basketball|er|,|1 1 1 1
2|␠wrestler,␠and␠former|␠and|␠and|␠and|,|4 1 1 1
3|␠professional␠wrestler␠and␠actor|␠a|␠the|␠and|,|4 1 1 1

 offplan ␠wrestler␠boxerer␠boxer · .␠boxer␠and. · ␠He␠he␠he.

 swap ␠wrestler␠basketballer, · ␠and␠have␠and, · ␠he␠the␠and,

 cut ␠wrestleretreing, · ␠andeterers, · ␠andeterers,

### D8801 ␠wrestler␠player,␠and␠the␠professional␠former␠former␠of␠the␠The␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠player|,|␠and|4 4 2 2
2|␠wrestler,␠and␠former|␠the|␠professional|␠former|␠former|2 2 2 2
3|␠professional␠wrestler␠and␠actor|␠of|␠the|␠The|␠of|2 2 2 2

 cut ␠wrestler␠player,, · ␠and.,. · ␠He...

### D8802 ␠wrestlerten␠wrestlerist␠the.␠wrestler␠He␠is␠was's, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|ten|␠wrestler|ist|1 1 1 1
2|␠wrestler,␠and␠former|␠the|.|␠wrestler|␠He|1 1 1 1
3|␠professional␠wrestler␠and␠actor|␠is|␠was|'s|,|1 1 1 1

 cut ␠wrestlerh␠basketball␠be · atert.␠be · aterted␠be

### E8801 ␠baseball␠boxer选手␠boxer...,␠can␠is.␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠baseball|␠boxer|选手|␠boxer|2 2 2 2
2|␠wrestler,␠and␠former|.|.|.|,|2 2 1 2
3|␠professional␠wrestler␠and␠actor|␠can|␠is|.|␠is|2 2 1 2

 offplan ␠baseball␠boxer,, · ␠who␠is,␠who · ␠is␠is,␠the

 swap ␠baseball␠sk歌手␠guitarist · ␠and.歌手␠and · ␠the␠of.␠guitarist

 cut ␠baseball'舞, · ␠the.␠the␠the · ␠pitcher.␠the,

### E8802 ␠wrestler␠basketball␠former␠basketball␠player␠former␠player␠basketball␠player␠former␠basketball␠college 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wrestler,␠former␠professional|␠wrestler|␠basketball|␠former|␠basketball|4 4 4 4
2|␠wrestler,␠and␠former|␠player|␠former|␠player|␠basketball|4 4 4 4
3|␠professional␠wrestler␠and␠actor|␠player|␠former|␠basketball|␠college|4 4 4 4

 offplan ␠wrestler␠basketballator␠who · ␠is␠former␠to␠he · ␠was␠basketball␠to␠basketball

 swap ␠wrestler␠basketball␠to␠basketball · ␠player␠former␠to␠college · ␠basketball␠basketball␠basketball␠basketball

 cut ␠wrestler�␠the␠basketball · ␠playerlood␠theachusetts · ␠basketball�hebe

## 49 GUM_interview_ants-54 

输入 We mixed different concentrations of ROS with the spores, plated them out 

原生 ,␠and␠observed␠the␠growth␠of␠the␠spores.␠The␠sp 

原文 ␠on␠petridishes␠with␠an␠agar-solution␠where␠fungus␠can

### A8801 ␠on␠and␠of␠and␠observed␠the␠of␠for␠the␠the␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|␠on|␠and|␠of|␠and|1 1 1 1
2|␠growth␠of␠the␠sp|␠observed|␠the|␠of|␠for|1 1 1 1
3|ores.␠The␠sp|␠the|␠the|␠of|␠to|1 1 1 1

### A8802 ,␠and␠and␠in␠␠,␠of␠the␠the,␠sp 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|␠and|␠and|␠in|1 1 1 1
2|␠growth␠of␠the␠sp|␠|␠|,|␠of|1 1 1 1
3|ores.␠The␠sp|␠the|␠the|,|␠sp|1 1 1 1

### B8801 ,,␠on␠the␠␠a␠surface␠surface,␠the␠with␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|,|␠on|␠the|2 2 2 2
2|␠growth␠of␠the␠sp|␠|␠a|␠surface|␠surface|1 1 1 1
3|ores.␠The␠sp|,|␠the|␠with|␠the|2 2 2 2

 cut ,,␠␠cells · ,,␠(␠cells · ,,␠␠cells

### B8802 ,␠the,␠to␠see,␠a␠to␠see,␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|␠the|,|␠to|4 1 1 1
2|␠growth␠of␠the␠sp|␠see|,|␠a|␠to|4 1 1 1
3|ores.␠The␠sp|␠see|,|␠|␠to|4 1 1 1

 cut ,␠of,, · ␠and␠of,. · ␠The␠of␠was.

### C8801 ,␠on,␠and␠in␠the␠a␠and␠b␠medium␠of␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|␠on|,|␠and|2 1 1 1
2|␠growth␠of␠the␠sp|␠in|␠the|␠a|␠and|1 1 1 1
3|ores.␠The␠sp|␠b|␠medium|␠of|␠and|1 1 1 1

 offplan ,␠on␠on, · ␠and␠a␠plates, · ␠and␠the␠the␠and

 swap ,␠on,, · ␠and,␠plates␠and · ␠observed␠The␠the␠and

 cut ,,␠the, · ␠and,,, · ␠and,,.

### C8802 ,␠theed,␠and␠incubed,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|␠the|ed|,|4 1 1 1
2|␠growth␠of␠the␠sp|␠and|␠incub|ed|,|4 4 4 1
3|ores.␠The␠sp|␠and|␠the|ed|,|4 4 1 1

 offplan ,␠the␠and, · ␠and␠theed, · ␠and␠theed,

 swap ,␠theed, · ␠and␠theed, · ␠and␠theed,

 cut ,,ed, · ␠andeded, · ␠andeded,

### D8801 ,␠the,␠and,␠the␠to␠and,␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|␠the|,|␠and|2 2 2 2
2|␠growth␠of␠the␠sp|,|␠the|␠to|␠and|2 2 2 2
3|ores.␠The␠sp|,|␠the|,|␠and|2 2 2 2

 cut ,␠the,, · ␠and␠the,, · ␠and␠the,,

### D8802 ,,␠and␠and␠observed,␠them␠the␠sp␠sp␠concentration␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|,|␠and|␠and|1 1 1 1
2|␠growth␠of␠the␠sp|␠observed|,|␠them|␠the|1 1 1 1
3|ores.␠The␠sp|␠sp|␠sp|␠concentration|␠to|1 1 1 1

 cut ,,␠and␠and · ␠observedsulated␠the · ␠sps␠concentration␠the

### E8801 ,,,,␠and,,␠the␠sp␠was␠sp␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|,|,|,|,|2 2 1 2
2|␠growth␠of␠the␠sp|␠and|,|,|␠the|2 2 1 2
3|ores.␠The␠sp|␠sp|␠was|␠sp|␠was|2 2 1 2

 offplan ,,,␠ · ␠and,,ed · ,␠to␠into␠to

 swap ,,菌, · ␠and,,, · ␠and,␠the␠to

 cut ,,菌, · ␠and,␠the, · ␠the,␠the,

### E8802 ␠on␠the␠to␠to␠growYou␠to␠be␠ayou␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠observed␠the|␠on|␠the|␠to|␠to|1 1 1 1
2|␠growth␠of␠the␠sp|␠grow|You|␠to|␠be|4 4 4 1
3|ores.␠The␠sp|␠a|you|␠to|␠be|4 4 4 4

 offplan ␠on␠the␠to␠onto · ␠the，␠to␠be · ␠the␠设␠to␠be

 swap ␠on␠the␠to␠to · ␠growYou␠to␠be · ␠a␠you␠to␠be

 cut ␠and．␠to␠be · ␠tested�␠to␠be · ␠tested　␠to␠be

## 50 GUM_academic_theropod-26 

输入 In Carrano & Biewener's study, experimental chickens were housed individually in smaller cages and were only allowed to exercise  

原生 10␠minutes␠per␠day.␠The␠study␠found␠that␠the␠chickens 

原文 20␠minutes␠per␠day,␠3␠days␠per␠week,

### A8801 1␠hours␠of␠per␠day␠per␠per␠per␠day␠cage␠of␠day 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|␠hours|␠of|␠per|1 1 1 1
2|␠day.␠The␠study|␠day|␠per|␠per|␠per|1 1 1 1
3|␠found␠that␠the␠chickens|␠day|␠cage|␠of|␠day|1 1 1 1

### A8802 11␠␠of␠their␠per␠per␠day...␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|1|␠|␠of|3 1 1 1
2|␠day.␠The␠study|␠their|␠per|␠per|␠day|1 1 1 1
3|␠found␠that␠the␠chickens|.|.|.|␠of|1 1 1 1

### B8801 1␠␠␠minutes␠a␠per␠per␠per␠day␠The␠day␠hour 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|␠|␠|␠minutes|2 1 1 2
2|␠day.␠The␠study|␠a|␠per|␠per|␠per|2 1 1 1
3|␠found␠that␠the␠chickens|␠day|␠The|␠day|␠hour|2 1 1 2

 cut 1␠␠␠hours · ␠a,␠ed · .,␠ing

### B8802 11␠␠for␠1␠␠11␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|1|␠|␠for|4 1 1 1
2|␠day.␠The␠study|␠|1|␠|␠|4 1 1 1
3|␠found␠that␠the␠chickens|1|1|␠|␠|4 1 1 1

 cut 1␠of␠(. · 5␠of␠or. · ␠␠of..

### C8801 11␠for␠1␠␠time␠1␠␠for␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|1|␠for|␠|2 1 1 1
2|␠day.␠The␠study|1|␠|␠time|␠|4 1 1 1
3|␠found␠that␠the␠chickens|1|␠|␠for|␠|2 1 1 1

 offplan 1␠minutes␠for. · ␠The␠.. · ␠is␠was␠.

 swap 11␠for␠ · 11␠time␠ · 1␠.␠

 cut 1␠minutes␠time. · ␠The␠␠the. · ␠␠␠of.

### C8802 1␠hoursed,␠while␠pering,␠the␠wereers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|␠hours|ed|,|4 1 1 1
2|␠day.␠The␠study|␠while|␠per|ing|,|4 1 1 1
3|␠found␠that␠the␠chickens|␠the|␠were|ers|,|4 1 1 1

 offplan 1␠hoursed␠times · .␠Each␠per␠per · ch␠was␠was␠was

 swap 1␠hoursed, · ␠while␠fored, · ␠and␠theers,

 cut 1␠minutesers, · ␠whichersers, · ␠andsers,

### D8801 1␠for.␠1␠was.␠the␠␠the␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|␠for|.|␠|2 2 2 2
2|␠day.␠The␠study|1|␠was|.|␠the|2 2 2 2
3|␠found␠that␠the␠chickens|␠|␠the|␠|␠the|2 2 2 2

 cut 1-free␠␠ · 1␠in␠␠ · 1␠daily␠␠

### D8802 11␠per␠to␠␠day␠exercise␠the␠day␠cage␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|1|␠per|␠to|1 1 1 1
2|␠day.␠The␠study|␠|␠day|␠exercise|␠the|1 1 1 1
3|␠found␠that␠the␠chickens|␠day|␠cage|␠was|␠the|1 1 1 1

 cut 1time␠time␠the · ␠daytime␠was␠the · ␠chickenstime␠was␠the

### E8801 1␠for␠cages␠1␠to␠was,␠␠and␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|1|␠for|␠cages|␠|2 2 1 2
2|␠day.␠The␠study|1|␠to|␠was|,|2 2 2 2
3|␠found␠that␠the␠chickens|␠|␠and|␠|␠|2 2 1 2

 offplan 1␠for␠minutes␠ · 3␠per␠each␠ · 2.␠was␠

 swap 1␠for␠cages␠ · 1.., · ␠can,,␠was

 cut 1␠雞␠ · 1␠�␠ · 1␠␠cage␠

### E8802 3hours␠to␠hours␠a␠each␠to␠be␠able实验␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10␠minutes␠per|3|hours|␠to|␠hours|4 4 4 4
2|␠day.␠The␠study|␠a|␠each|␠to|␠be|4 4 1 4
3|␠found␠that␠the␠chickens|␠able|实验|␠to|␠be|4 4 4 4

 offplan 3小时␠to␠hours · ␠a␠Daily␠to␠per · ␠day␠cage␠to␠cage

 swap 3hours␠to␠hours · ␠a␠each␠to␠be · ␠exercised␠exercised␠to␠be

 cut 3h␠to␠cages · ␠per）␠to␠cages · ␠per）␠to␠cages

## 51 GUM_academic_mutation-43 

输入 This error causes the incorrect display of the resulting geometry that should be drawn in the 

原生 ␠correct␠way.␠The␠error␠is␠caused␠by␠the␠fact␠that␠the 

原文 ␠user␠interface␠after␠the␠operation␠applied␠to␠the␠two␠initial␠geometries

### A8801 ␠correct␠shape␠of␠plane.␠or␠of.\A␠you␠of␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠correct|␠shape|␠of|␠plane|2 1 1 1
2|␠error␠is␠caused␠by|.|␠or|␠of|.\|1 1 1 1
3|␠the␠fact␠that␠the|A|␠you|␠of|␠is|1 1 1 1

### A8802 ␠correct␠plane␠the␠of␠the␠the␠the␠the␠the␠.␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠correct|␠plane|␠the|␠of|3 1 1 1
2|␠error␠is␠caused␠by|␠the|␠the|␠the|␠the|1 1 1 1
3|␠the␠fact␠that␠the|␠the|␠|.|␠of|1 1 1 1

### B8801 ␠␠I␠plane␠plane.␠plane␠␠of␠the␠is␠␠plane 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠|␠I|␠plane|␠plane|1 2 1 1
2|␠error␠is␠caused␠by|.|␠plane|␠|␠of|2 4 1 4
3|␠the␠fact␠that␠the|␠the|␠is|␠|␠plane|2 4 2 2

 cut ␠␠geometry␠surfaceizontal · .Geometry␠izontal · .␠is␠ical

### B8802 ␠correct␠a␠a␠is.␠The␠a␠is.␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠correct|␠a|␠a|␠is|1 1 1 1
2|␠error␠is␠caused␠by|.|␠The|␠a|␠is|1 1 1 1
3|␠the␠fact␠that␠the|.|␠a|␠a|␠is|1 1 1 1

 cut ␠..␠file · .↵↵↵↵↵↵ · The␠isの␠is

### C8801 ␠correct␠mode␠of␠and␠with␠The.␠the␠error.␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠correct|␠mode|␠of|␠and|1 1 1 1
2|␠error␠is␠caused␠by|␠with|␠The|.|␠the|1 1 1 1
3|␠the␠fact␠that␠the|␠error|.|␠of|␠the|1 1 1 1

 offplan ␠correct.␠of␠the · ␠geometry... · .↵↵␠is␠of.

 swap ␠correct␠shape␠of␠and · ␠size␠The.␠the · ␠error␠of␠of␠the

 cut ␠correct␠mode.. · ␠The.↵↵␠the. · ␠error...

### C8802 ␠correct1ing,␠and␠and␠and,␠and␠the␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠correct|1|ing|,|4 1 1 1
2|␠error␠is␠caused␠by|␠and|␠and|␠and|,|4 1 1 1
3|␠the␠fact␠that␠the|␠and|␠the|␠the|,|4 1 1 1

 offplan ␠correct1␠layer␠layer · .␠The.. · ␠.␠is␠layer␠layer

 swap ␠correct1ing, · ␠The␠is., · ␠is␠is␠is,

 cut ␠correct␠imageing, · ␠and␠imageing, · ␠and␠imageing,

### D8801 ␠␠plane.␠and␠the␠the␠␠is␠not␠a␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠|␠plane|.|␠and|2 2 2 2
2|␠error␠is␠caused␠by|␠the|␠the|␠|␠is|2 2 2 2
3|␠the␠fact␠that␠the|␠not|␠a|␠the|␠is|2 2 2 2

 cut ␠␠layer.. · ␠I()↵↵. · ␠I()↵↵.

### D8802 ␠form.␠window,␠but␠because␠the.␠is␠is␠is, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠form|.|␠window|,|1 1 1 1
2|␠error␠is␠caused␠by|␠but|␠because|␠the|.|1 1 1 1
3|␠the␠fact␠that␠the|␠is|␠is|␠is|,|1 1 1 1

 cut ␠formform␠window␠file · ...↵↵↵↵ · The↵↵↵↵l

### E8801 ␠␠of域␠window,.↵↵显示,显示↵↵显示窗口 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠|␠of|域|␠window|2 4 2 4
2|␠error␠is␠caused␠by|,|.↵↵|显示|,|2 2 2 2
3|␠the␠fact␠that␠the|显示|↵↵|显示|窗口|2 2 1 2

 offplan ␠␠of.↵↵␠window · ,␠window␠display, · ␠window␠window␠window␠window

 swap ␠␠of域␠window · ,␠window程序, · ␠and␠window域,

 cut ␠␠object義␠geometry · ,␠object圖␠ · ␠and.↵↵圖␠the

### E8802 ␠correct0␠to␠be␠displayed␠drawn␠to␠be␠a0␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠correct␠way.␠The|␠correct|0|␠to|␠be|1 4 1 1
2|␠error␠is␠caused␠by|␠displayed|␠drawn|␠to|␠be|4 4 4 4
3|␠the␠fact␠that␠the|␠a|0|␠to|␠be|4 1 1 4

 offplan ␠correct␠layer␠to␠be · ␠displayed␠layer␠to␠be · ␠displayed␠Display␠to␠be

 swap ␠correct␠layer␠to␠be · ␠displayed␠you␠to␠be · ␠able␠you␠to␠be

 cut ␠correctFigure␠to␠be · ␠displayedFigure␠to␠be · ␠displayedFigure␠to␠be

## 52 GUM_bio_moreau-39 

输入 In 1983, she was head of the jury 

原生 ␠of␠the␠1983␠Cannes␠Film␠Festival.␠She 

原文 ␠at␠the␠33rd␠Berlin␠International␠Film␠Festival.␠[

### A8801 ␠of␠of␠of␠for␠of␠the␠of␠of␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠of|␠of|␠for|1 1 1 1
2|983␠Cannes|␠of|␠the|␠of|␠of|1 1 1 1
3|␠Film␠Festival.␠She|␠of|␠of|␠of|␠of|1 1 1 1

### A8802 ␠of␠of␠the␠of␠the␠of␠of␠of␠the␠and␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠of|␠the|␠of|1 1 1 1
2|983␠Cannes|␠the|␠of|␠of|␠of|1 1 1 1
3|␠Film␠Festival.␠She|␠the|␠and|␠of|␠of|1 1 1 1

### B8801 ,␠for␠for␠who,␠in?↵␠was↵↵↵↵↵␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|,|␠for|␠for|␠who|2 1 2 2
2|983␠Cannes|,|␠in|?↵|␠was|2 1 2 2
3|␠Film␠Festival.␠She|↵|↵↵|↵↵|␠was|2 1 2 2

 cut ,␠for,ed · ,,'s's · ,,'s's

### B8802 ␠of␠for␠the␠for␠the.␠the␠and␠the.␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠for|␠the|␠for|1 1 1 1
2|983␠Cannes|␠the|.|␠the|␠and|1 1 1 1
3|␠Film␠Festival.␠She|␠the|.|␠a|␠was|1 1 1 1

 cut ␠of␠of␠and. · ␠she␠was␠was␠was · ␠she␠of..

### C8801 ␠of␠the␠of␠and␠was␠the␠of␠was.↵␠The.↵␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠the|␠of|␠and|1 1 1 1
2|983␠Cannes|␠was|␠the|␠of|␠was|1 1 1 1
3|␠Film␠Festival.␠She|.↵|␠The|.↵|␠and|1 1 1 1

 offplan ␠of␠the␠the␠the · ␠␠␠of␠was · ␠the␠The,␠the

 swap ␠of␠the␠the␠and · ␠was␠the␠the␠was · .␠she␠of␠and

 cut ␠of␠of␠of. · ␠and␠of␠of. · ␠She␠of␠of.

### C8802 ␠of␠theing,␠the␠theed,␠and␠theing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠the|ing|,|1 1 1 1
2|983␠Cannes|␠the|␠the|ed|,|4 1 1 1
3|␠Film␠Festival.␠She|␠and|␠the|ing|,|4 1 1 1

 offplan ␠of␠theing, · ␠the␠theing, · ␠and␠the␠the,

 swap ␠of␠theing, · ␠the␠theed, · ␠and␠theed,

 cut ␠of␠ofing, · ␠the␠ofing, · ␠and␠ofing,

### D8801 ␠for␠for␠of␠and␠in␠the␠␠and␠in␠the␠was␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠for|␠for|␠of|␠and|2 2 2 2
2|983␠Cannes|␠in|␠the|␠|␠and|2 2 2 2
3|␠Film␠Festival.␠She|␠in|␠the|␠was|␠and|2 2 2 2

 cut ␠for␠companyの, · ␠and,,, · ␠she␠was,,

### D8802 ␠of␠the␠of␠for␠the␠and␠of␠the␠of␠of␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠the|␠of|␠for|1 1 1 1
2|983␠Cannes|␠the|␠and|␠of|␠the|1 1 1 1
3|␠Film␠Festival.␠She|␠of|␠of|␠of|,|1 1 1 1

 cut ␠ofand␠of␠and · ␠theand.↵␠be · ␠thein's␠be

### E8801 ␠for␠for,,␠the,,␠the␠and␠of,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠for|␠for|,|,|2 2 1 2
2|983␠Cannes|␠the|,|,|␠the|2 2 1 2
3|␠Film␠Festival.␠She|␠and|␠of|,|,|2 2 1 2

 offplan ␠ofor's␠ · 1␠,␠and · ␠in␠,␠was

 swap ␠for␠for,␠for · ␠the,,, · ␠and,,,

 cut ␠forse選, · ␠theé␠␠the · ␠é␠the,

### E8802 ␠of␠China␠to␠film␠the␠she␠to␠Be␠the␠She␠to␠film 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠1|␠of|␠China|␠to|␠film|4 4 4 1
2|983␠Cannes|␠the|␠she|␠to|␠Be|4 4 4 4
3|␠Film␠Festival.␠She|␠the|␠She|␠to|␠film|4 4 4 4

 offplan ␠for␠China␠to␠jury · ␠for，␠to␠award · ␠the，␠to.She

 swap ␠for␠the␠to␠jury · ␠for，␠to␠film · ␠by␠her␠to␠be

 cut ␠of�␠theachusetts · ␠juryelowheachusetts · ␠juryelow␠toachusetts

## 53 GUM_interview_mcguire-35 

输入 Indeed our weekly poetry project celebrates this diversity of voice: each week a new short poem is chosen and as many readers as 

原生 ␠possible␠are␠invited␠to␠read␠it.␠The␠poems␠are␠then␠published 

原文 ␠wish␠to␠record␠a␠version,␠so␠you␠get␠20

### A8801 ␠possible␠can␠of␠can␠read␠read␠the␠the␠poem␠poem␠poem␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠can|␠of|␠can|1 1 1 1
2|␠read␠it.␠The|␠read|␠read|␠the|␠the|1 1 1 1
3|␠poems␠are␠then␠published|␠poem|␠poem|␠poem|␠the|1 1 1 1

### A8802 ␠possible␠can␠can␠the␠poem␠the␠it␠of␠their␠and␠it␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠can|␠can|␠the|1 1 1 1
2|␠read␠it.␠The|␠poem|␠the|␠it|␠of|1 1 1 1
3|␠poems␠are␠then␠published|␠their|␠and|␠it|␠of|1 1 1 1

### B8801 ␠possible␠to␠to␠the␠␠We␠to␠Poetry,,␠␠We 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠to|␠to|␠the|2 2 2 2
2|␠read␠it.␠The|␠|␠We|␠to|␠Poetry|1 1 1 2
3|␠poems␠are␠then␠published|,|,|␠|␠We|1 1 2 2

 cut ␠possible␠and␠canions · ,,␠(ions · ,,,ions

### B8802 ␠possible1␠the␠to␠read.␠a␠to␠read.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|1|␠the|␠to|4 1 1 1
2|␠read␠it.␠The|␠read|.|␠a|␠to|4 1 1 1
3|␠poems␠are␠then␠published|␠read|.|␠a|␠is|4 1 1 1

 cut ␠possible␠can␠(␠can · ␠))）. · ␠We␠of␠(␠(

### C8801 ␠possible␠you␠to␠the␠task␠You.␠to␠write␠be.␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠you|␠to|␠the|1 1 1 1
2|␠read␠it.␠The|␠task|␠You|.|␠to|1 1 1 1
3|␠poems␠are␠then␠published|␠write|␠be|.|␠to|1 1 1 1

 offplan ␠possible␠you␠We␠the · ␠poem␠respond,␠to · ␠read␠world.␠the

 swap ␠possible␠you␠to␠the · ␠task␠You.␠to · ␠write␠be.␠to

 cut ␠possible␠you,. · ␠The... · ␠We...

### C8802 ␠possible1ed,␠and␠theed,␠to␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|1|ed|,|4 1 4 1
2|␠read␠it.␠The|␠and|␠the|ed|,|4 4 4 1
3|␠poems␠are␠then␠published|␠to|␠the|ed|,|4 4 4 1

 offplan ␠possible1␠to␠to · ␠read␠the␠it. · ␠The␠is1.

 swap ␠possible1ed, · ␠read␠theed, · ␠and␠theed,

 cut ␠possible␠areers, · ␠ininging, · ␠andinging,

### D8801 ␠possible␠the␠␠are␠invited␠the␠␠read␠to␠to␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠the|␠|␠are|2 2 2 2
2|␠read␠it.␠The|␠invited|␠the|␠|␠read|2 2 2 2
3|␠poems␠are␠then␠published|␠to|␠to|␠|␠to|2 2 2 2

 cut ␠possible␠the␠␠the · ␠␠the␠␠of · ␠␠the␠.

### D8802 ␠possible␠to␠each␠to␠read␠poem␠each␠the␠poem␠poem␠poem␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠to|␠each|␠to|1 1 1 1
2|␠read␠it.␠The|␠read|␠poem|␠each|␠the|1 1 1 1
3|␠poems␠are␠then␠published|␠poem|␠poem|␠poem|␠the|1 1 1 1

 cut ␠possibles␠readers␠be · ␠each␠with␠poemsing · .sing␠the

### E8801 ␠possible␠can␠can,␠and␠to,,␠and␠to,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|␠can|␠can|,|2 2 1 2
2|␠read␠it.␠The|␠and|␠to|,|,|2 2 1 2
3|␠poems␠are␠then␠published|␠and|␠to|,|,|2 2 1 2

 offplan ␠possible␠to␠can, · ␠and␠in,␠ · 2␠the.,

 swap ␠possible␠can␠can, · ␠and,,, · ␠read,发表,

 cut ␠possibleima詩, · ␠andima美, · ␠toor我們,

### E8802 ␠possibleyou␠to␠be␠the␠poets␠to␠be␠the，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠possible␠are␠invited␠to|␠possible|you|␠to|␠be|4 4 4 4
2|␠read␠it.␠The|␠the|␠poets|␠to|␠be|4 4 4 4
3|␠poems␠are␠then␠published|␠the|，|␠to|␠be|4 4 4 4

 offplan ␠possible␠You␠to␠be · ␠a你␠to␠be · ␠a你␠to␠be

 swap ␠possibleyou␠to␠be · ␠the␠poets␠to␠be · ␠theyou␠to␠be

 cut ␠possible�␠to␠be · ␠the�␠to␠be · ␠the␠�␠to␠be

## 54 GUM_academic_mutation-6 

输入 We describe the process for applying the operators and generating mutants, and present 

原生 ␠the␠results␠of␠the␠analysis␠of␠the␠mutants.␠The␠mutants␠were 

原文 ␠a␠case␠study␠where␠these␠mutation␠operators␠are␠applied␠to␠two␠real

### A8801 ␠a␠the␠examples␠results␠of␠the␠of␠of␠the␠the␠of␠mutants 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠a|␠the|␠examples|␠results|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠of|␠the|␠of|␠of|1 1 1 1
3|.␠The␠mutants␠were|␠the|␠the|␠of|␠mutants|2 1 1 1

### A8802 ␠a␠results␠a␠of␠the␠the␠the␠of␠the-,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠a|␠results|␠a|␠of|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠the|␠the|␠the|␠of|4 1 1 1
3|.␠The␠mutants␠were|␠the|-|,|␠of|1 1 1 1

### B8801 ␠the␠results␠results␠results␠of␠for␠of␠for␠the␠for.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠the|␠results|␠results|␠results|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠of|␠for|␠of|␠for|2 2 1 2
3|.␠The␠mutants␠were|␠the|␠for|.|␠the|2 1 2 2

 cut ␠the,␠modelypes · ␠of,␠modelile · ,,␠modelsions

### B8802 ␠the␠results␠a␠results␠of␠a␠a␠and␠a.␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠the|␠results|␠a|␠results|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠of|␠a|␠a|␠and|1 1 1 1
3|.␠The␠mutants␠were|␠a|.|␠|␠to|1 1 1 1

 cut ␠the␠and␠(␠( · ␠)))) · ␠of␠of␠(␠(

### C8801 ␠results␠results␠results␠and␠conclusions␠The␠for␠and␠mutants␠of.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠results|␠results|␠results|␠and|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠conclusions|␠The|␠for|␠and|1 1 1 1
3|.␠The␠mutants␠were|␠mutants|␠of|.|␠and|1 1 1 1

 offplan ␠results␠results␠results␠results · .␠for␠for␠and · ␠for␠and␠systems.

 swap ␠results␠results␠results␠and · ␠conclusions␠The␠for␠and · ␠mutants␠of.␠and

 cut ␠the␠the␠the, · ␠and,,, · ␠and,,,

### C8802 ␠the␠results␠results,␠and␠the␠and,␠and␠for␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠the|␠results|␠results|,|4 1 1 1
2|␠analysis␠of␠the␠mutants|␠and|␠the|␠and|,|4 1 1 1
3|.␠The␠mutants␠were|␠and|␠for|␠and|,|4 1 1 1

 offplan ␠the␠results␠results␠results · ␠of␠the␠of, · ␠and␠mutants␠and,

 swap ␠the␠results␠results␠results · ␠of␠theed, · ␠the␠and␠and,

 cut ␠theacers, · ␠aacers, · ␠andacers,

### D8801 ␠a␠results␠the␠the␠␠of␠of␠and␠␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠a|␠results|␠the|␠the|2 2 2 2
2|␠analysis␠of␠the␠mutants|␠|␠of|␠of|␠and|2 2 2 2
3|.␠The␠mutants␠were|␠|␠the|,|␠and|2 2 2 2

 cut ␠aants,, · ␠and,,, · ␠and,,,

### D8802 ␠the␠results␠results␠results␠of␠the␠of␠for␠the1␠mutants, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠the|␠results|␠results|␠results|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠of|␠the|␠of|␠for|1 1 1 1
3|.␠The␠mutants␠were|␠the|1|␠mutants|,|1 1 1 1

 cut ␠thes␠results, · ␠includingtheity␠be · ␠abletity,

### E8801 ␠the␠results的研究␠results␠for␠of,␠for␠the,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠the|␠results|的研究|␠results|4 4 1 4
2|␠analysis␠of␠the␠mutants|␠for|␠of|,|␠for|2 2 1 2
3|.␠The␠mutants␠were|␠the|,|,|,|2 2 1 2

 offplan ␠the␠results's␠results · .␠for.␠and · ␠the,,␠the

 swap ␠the␠results的研究␠results · ␠for␠of,␠for · ␠the,,,

 cut ␠the1義's · ␠results␠␠the's · ␠results␠␠the's

### E8802 ␠a␠results␠to␠results␠forThe␠to␠be␠a␠mutants␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠results␠of␠the|␠a|␠results|␠to|␠results|1 1 1 1
2|␠analysis␠of␠the␠mutants|␠for|The|␠to|␠be|1 4 4 4
3|.␠The␠mutants␠were|␠a|␠mutants|␠to|␠be|4 4 4 4

 offplan ␠a␠results␠results␠results · ␠obtained␠the␠to␠be · ␠the␠mutants␠to␠be

 swap ␠a␠results␠to␠results · ␠for␠the␠to␠be · ␠used␠mutants␠to␠be

 cut ␠a�␠thebe · auty�␠tobe · ␠aito␠mutants

## 55 GUM_bio_holt-64 

输入 On July 9, 2014, against the Chicago White Sox, Holt drove in Daniel Nava 

原生 ␠with␠a␠single␠to␠right␠field,␠scoring␠the␠eventual␠1 

原文 ␠in␠the␠bottom␠of␠the␠9th␠inning␠for␠the␠first

### A8801 ␠with␠and␠run␠with␠a␠the␠runners␠to␠score␠the␠score␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠and|␠run|␠with|1 1 1 1
2|␠right␠field,␠scoring|␠a|␠the|␠runners|␠to|4 1 1 1
3|␠the␠eventual␠1|␠score|␠the|␠score|␠to|1 1 1 1

### A8802 ␠with␠to␠the␠of␠␠,␠of␠the␠to␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠to|␠the|␠of|1 1 1 1
2|␠right␠field,␠scoring|␠|␠|,|␠of|1 1 1 1
3|␠the␠eventual␠1|␠the|␠to|␠the|␠the|1 1 1 1

### B8801 ,␠with␠to␠who,␠a␠The␠who,,␠and␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|,|␠with|␠to|␠who|1 1 2 2
2|␠right␠field,␠scoring|,|␠a|␠The|␠who|2 1 2 2
3|␠the␠eventual␠1|,|,|␠and|␠who|2 1 2 2

 cut ,␠R␠ed · ␠the␠R,o · ,␠R,␠and

### B8802 ␠with␠with␠a␠to␠right␠The␠a␠to␠right␠the␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠with|␠a|␠to|4 1 1 1
2|␠right␠field,␠scoring|␠right|␠The|␠a|␠to|1 1 1 1
3|␠the␠eventual␠1|␠right|␠the|␠a|␠to|4 1 1 1

 cut ␠with␠of␠with. · ␠The␠of.. · ␠The␠was␠was␠was

### C8801 ␠with␠home␠with␠and␠scored␠The.␠the␠Chicago␠The␠The␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠home|␠with|␠and|1 1 1 1
2|␠right␠field,␠scoring|␠scored|␠The|.|␠the|1 1 1 1
3|␠the␠eventual␠1|␠Chicago|␠The|␠The|␠and|1 1 1 1

 offplan ␠with␠with␠hit␠to · ␠the␠third␠The␠to · ␠score␠the␠hit␠the

 swap ␠with␠home␠with␠and · ␠scored␠The␠to␠the · ␠Chicago␠The␠The␠and

 cut ␠with␠,, · ␠and,,. · ␠He,,.

### C8802 ␠with␠withing,␠the␠aing,␠and␠aing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠with|ing|,|1 1 1 1
2|␠right␠field,␠scoring|␠the|␠a|ing|,|4 1 1 1
3|␠the␠eventual␠1|␠and|␠a|ing|,|4 4 1 1

 offplan ␠with␠with␠and, · ␠and␠theing, · ␠and␠the␠for,

 swap ␠with␠withing, · ␠the␠aing, · ␠and␠aing,

 cut ␠with␠fored, · ␠andinging, · ␠andinging,

### D8801 ␠with␠with␠with␠with␠a␠The␠␠and␠a␠hit,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠with|␠with|␠with|2 2 2 2
2|␠right␠field,␠scoring|␠a|␠The|␠|␠and|2 2 2 2
3|␠the␠eventual␠1|␠a|␠hit|,|␠and|2 2 2 2

 cut ,␠with,, · ␠to␠the,, · ␠and,,,

### D8802 ␠with␠a␠with␠with␠a␠to␠the␠the␠game␠in, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠a|␠with|␠with|1 1 1 1
2|␠right␠field,␠scoring|␠a|␠to|␠the|␠the|4 1 1 1
3|␠the␠eventual␠1|␠|game|␠in|,|3 1 1 1

 cut ␠with␠to␠a, · ␠the␠anding␠the · ␠␠was␠the␠the

### E8801 ␠with␠for,,␠the␠to,␠to,␠to,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠with|␠for|,|,|2 2 1 2
2|␠right␠field,␠scoring|␠the|␠to|,|␠to|2 2 1 2
3|␠the␠eventual␠1|,|␠to|,|␠the|2 2 1 2

 offplan ␠with␠,␠to · ␠become␠the,␠the · ␠first,,␠the

 swap ␠with␠for,, · ␠the␠to,␠to · ,␠to,␠the

 cut ,,␠the, · ␠andase␠the, · ,ase␠the,

### E8802 ␠by␠he␠to␠with␠awho␠to␠his␠left0␠to␠batting 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠single␠to|␠by|␠he|␠to|␠with|4 4 4 4
2|␠right␠field,␠scoring|␠a|who|␠to|␠his|4 4 4 4
3|␠the␠eventual␠1|␠left|0|␠to|␠batting|4 4 4 1

 offplan ␠with␠his␠to␠with · ␠a多␠to␠Sox · 's␠Sox␠to1

 swap ␠with␠he␠to␠with · ␠a␠his␠to␠his · ␠to␠Sox␠to␠fastball

 cut ␠and�␠to␠be · ␠the�␠to␠Be · ␠the␠�␠to␠be

## 56 GUM_voyage_thailand-48 

输入 Theravada Buddhist monks are also supposed to avoid material temptations and as such, are not allowed to touch 

原生 ␠or␠eat␠food.␠However,␠the␠Buddha␠himself␠did␠not␠say 

原文 ␠money,␠so␠offering␠money␠to␠a␠monk␠is␠considered␠to␠be

### A8801 ␠or␠or␠or␠or␠or␠with␠when␠with␠food␠or␠of␠or 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠or|␠or|␠or|␠or|1 1 1 1
2|␠However,␠the␠Buddha|␠or|␠with|␠when|␠with|1 1 1 1
3|␠himself␠did␠not␠say|␠food|␠or|␠of|␠or|1 1 1 1

### A8802 ␠anything␠anything␠anything␠of␠material␠material␠material␠of␠any␠material␠any␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠anything|␠anything|␠anything|␠of|1 1 1 1
2|␠However,␠the␠Buddha|␠material|␠material|␠material|␠of|1 1 1 1
3|␠himself␠did␠not␠say|␠any|␠material|␠any|␠of|1 1 1 1

### B8801 ␠the␠things␠with␠the␠hands␠or␠hands␠They␠are␠The.␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠the|␠things|␠with|␠the|2 1 2 2
2|␠However,␠the␠Buddha|␠hands|␠or|␠hands|␠They|2 2 2 2
3|␠himself␠did␠not␠say|␠are|␠The|.|␠they|2 2 2 2

 cut ␠the,␠or␠or · ␠the,..↵↵ · The,↵↵↵↵

### B8802 ␠or␠objects␠a␠to␠which.␠a␠to␠which.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠or|␠objects|␠a|␠to|4 1 1 1
2|␠However,␠the␠Buddha|␠which|.|␠a|␠to|4 4 1 1
3|␠himself␠did␠not␠say|␠which|.|␠a|␠is|4 1 4 1

 cut ␠or␠of␠or␠( · or)).) · ␠A␠of␠(.

### C8801 ␠or␠material␠or␠or␠to␠it.␠the␠monks␠the.␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠or|␠material|␠or|␠or|4 1 1 1
2|␠However,␠the␠Buddha|␠to|␠it|.|␠the|2 1 1 1
3|␠himself␠did␠not␠say|␠monks|␠the|.|␠is|2 1 1 1

 offplan ␠or␠their␠with. · ␠This␠The,␠is · ␠also␠is,␠is

 swap ␠or␠material␠or␠or · ␠to..␠or · ↵↵↵.↵↵

 cut ␠or␠any,. · ␠A,,. · ␠B,,,

### C8802 ␠or␠Buddhaers,␠and1␠or,␠they,␠them, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠or|␠Buddha|ers|,|4 1 1 1
2|␠However,␠the␠Buddha|␠and|1|␠or|,|4 1 1 1
3|␠himself␠did␠not␠say|␠they|,|␠them|,|4 4 4 1

 offplan ␠or␠withers. · ␠The↵␠or. · ␠is↵␠and↵

 swap ␠or␠Buddhaers, · ␠and␠aers, · ␠or␠aers,

 cut ␠oraneers. · ␠However,ers, · ␠as␠isers,

### D8801 ,,␠(␠or␠to␠any␠␠or␠to.↵↵␠␠or 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|,|,|␠(|␠or|2 2 2 2
2|␠However,␠the␠Buddha|␠to|␠any|␠|␠or|2 2 2 2
3|␠himself␠did␠not␠say|␠to|.↵↵|␠|␠or|2 2 2 2

 cut ,,␠(, · ␠or,,, · ␠or,,,

### D8802 ␠the␠with␠or,␠in␠with␠the␠to.␠of.↵↵, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠the|␠with|␠or|,|1 1 1 1
2|␠However,␠the␠Buddha|␠in|␠with|␠the|␠to|1 1 1 1
3|␠himself␠did␠not␠say|.|␠of|.↵↵|,|1 1 1 1

 cut ␠the␠with␠or␠i · was.They␠i · was␠thei

### E8801 ,␠with器具,␠(␠with器具,␠the␠to器具, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|,|␠with|器具|,|2 2 1 2
2|␠However,␠the␠Buddha|␠(|␠with|器具|,|2 2 1 2
3|␠himself␠did␠not␠say|␠the|␠to|器具|,|2 2 1 2

 offplan ,␠with.They, · ␠in␠the.They␠ · 1␠of.They,

 swap ,␠with器具, · ␠(␠with器具, · ␠the␠to器具,

 cut ,tha寶, · ␠thetha寶, · ␠thetha寶,

### E8802 ␠the␠Buddha␠to␠objects␠such␠they␠to␠be␠a，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠eat␠food.|␠the|␠Buddha|␠to|␠objects|1 1 1 1
2|␠However,␠the␠Buddha|␠such|␠they|␠to|␠be|4 4 4 1
3|␠himself␠did␠not␠say|␠a|，|␠to|␠be|4 4 4 4

 offplan ␠the␠Buddha␠to␠with · ␠their他们␠to␠be · ␠a，␠to␠be

 swap ␠the␠Buddha␠to␠objects · ␠such␠you␠to␠be · ␠a␠you␠to␠be

 cut ␠theever␠to␠be · ␠touchedudd␠to␠monks · ␠or�␠to␠be

## 57 GUM_speech_remarks-16 

输入 Three years ago tomorrow night, I spoke in this hall in the closing days of the 1960 

原生 s.␠I␠was␠a␠young␠man,␠a␠young␠man␠of 

原文 ␠campaign,␠and␠I␠asked␠the␠people␠of␠this␠city␠to␠give

### A8801 s␠and␠election␠election␠of␠of␠of␠election␠of␠of␠election␠election 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|␠and|␠election|␠election|1 1 1 1
2|␠a␠young␠man,|␠of|␠of|␠of|␠election|1 1 1 1
3|␠a␠young␠man␠of|␠of|␠of|␠election|␠election|1 1 1 1

### A8802 ss,␠of␠a␠the␠the␠of␠the␠of,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|s|,|␠of|1 1 1 1
2|␠a␠young␠man,|␠a|␠the|␠the|␠of|1 1 1 1
3|␠a␠young␠man␠of|␠the|␠of|,|␠of|1 1 1 1

### B8801 s␠I.␠election,␠of.␠the.␠I.␠election 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|␠I|.|␠election|1 2 1 1
2|␠a␠young␠man,|,|␠of|.|␠the|2 1 2 2
3|␠a␠young␠man␠of|.|␠I|.|␠election|2 2 2 2

 cut sland␠era␠era · ,␠of’sed · ,,’s’s

### B8802 s␠I␠the␠I.␠I␠a␠was␠a␠the␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|␠I|␠the|␠I|1 1 1 1
2|␠a␠young␠man,|.|␠I|␠a|␠was|1 1 1 1
3|␠a␠young␠man␠of|␠a|␠the|␠a|␠was|4 4 1 1

 cut s␠of.. · ␠A␠ofの. · ␠B␠of␠B.

### C8801 s.␠of␠and␠I␠had,␠I,␠I,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|.|␠of|␠and|1 1 1 1
2|␠a␠young␠man,|␠I|␠had|,|␠I|1 1 1 1
3|␠a␠young␠man␠of|,|␠I|,|␠I|2 1 1 1

 offplan s␠I␠era␠I · ␠was␠had␠. · ␠A␠I␠␠I

 swap s..␠and · ␠I␠had,␠I · ␠had␠,␠I

 cut s... · ␠The... · ␠The↵.↵.

### C8802 s.␠and,␠as␠byed,␠I␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|.|␠and|,|1 1 1 1
2|␠a␠young␠man,|␠as|␠by|ed|,|4 4 4 1
3|␠a␠young␠man␠of|␠I|␠the|ed|,|4 1 4 1

 offplan s.., · ␠can␠I␠I, · ␠be␠I␠the?

 swap s.ing, · ␠I␠Iing, · ␠I␠Ied,

 cut s.., · ␠I␠ofing, · ␠I,ing,

### D8801 s␠I␠I␠and␠the␠was.␠and␠I␠the␠I␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|␠I|␠I|␠and|2 2 2 2
2|␠a␠young␠man,|␠the|␠was|.|␠and|2 2 2 2
3|␠a␠young␠man␠of|␠I|␠the|␠I|␠and|2 2 2 2

 cut s␠season.. · ␠I␠wasは, · ␠and,,,

### D8802 s，.␠I␠was，了␠the.1．␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|，|.|␠I|1 1 1 1
2|␠a␠young␠man,|␠was|，|了|␠the|1 1 1 1
3|␠a␠young␠man␠of|.|1|．|␠the|1 1 1 1

 cut ss.␠I · ␠was了ed␠be · ␠toto␠the␠be

### E8801 s.，,␠I␠was,␠was␠a␠in,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|.|，|,|2 2 1 2
2|␠a␠young␠man,|␠I|␠was|,|␠was|2 2 1 2
3|␠a␠young␠man␠of|␠a|␠in|,|,|2 2 1 2

 offplan s␠I.␠ · 1␠was.␠the · ␠..␠

 swap s.，, · ␠I␠was,␠was · ␠a,,,

 cut s.我, · ␠,,, · ␠,,,

### E8802 s␠national␠to␠physics␠and␠physics␠to␠physics␠students．␠to␠physics 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|s.␠I␠was|s|␠national|␠to|␠physics|4 4 4 4
2|␠a␠young␠man,|␠and|␠physics|␠to|␠physics|4 4 4 4
3|␠a␠young␠man␠of|␠students|．|␠to|␠physics|4 4 4 4

 offplan s，␠to…↵↵↵↵ · A，␠to…↵↵↵↵ · B，␠to…↵↵↵↵

 swap s␠national␠to␠physics · ␠students␠physics␠to␠physics · ␠students␠physics␠to␠physics

 cut s）␠mybe · ijingelowtobe · ijingsheto␠be

## 58 GUM_voyage_york-29 

输入 If you are just visiting York for the day, using a Park and Ride [1] costs a lot less 

原生 ␠than␠taking␠a␠taxi.␠But␠if␠you␠are␠planning␠to␠stay 

原文 ␠than␠trying␠to␠park␠in␠or␠near␠the␠city␠centre,␠and

### A8801 ␠than␠than␠than␠than␠driving␠you␠of␠to␠York␠York␠of␠by 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠than|␠than|␠than|1 1 1 1
2|.␠But␠if␠you|␠driving|␠you|␠of|␠to|1 1 1 1
3|␠are␠planning␠to␠stay|␠York|␠York|␠of|␠by|1 1 1 1

### A8802 ␠than␠than␠than␠parking␠at␠in␠a.␠Parking␠If,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠than|␠than|␠parking|1 1 1 1
2|.␠But␠if␠you|␠at|␠in|␠a|.|1 1 1 1
3|␠are␠planning␠to␠stay|␠Parking|␠If|,|␠you|3 1 1 1

### B8801 ␠than␠a␠than␠than␠a␠car␠to␠car,,.␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠a|␠than|␠than|2 2 2 2
2|.␠But␠if␠you|␠a|␠car|␠to|␠car|2 2 1 2
3|␠are␠planning␠to␠stay|,|,|.|␠you|2 2 2 2

 cut ␠thanton␠saiding · ␠the,␠said␠the · ,,␠saiding

### B8802 ␠than␠than␠the␠to␠pay␠The␠a␠you.␠The␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠than|␠the|␠to|4 1 1 1
2|.␠But␠if␠you|␠pay|␠The|␠a|␠you|4 1 1 1
3|␠are␠planning␠to␠stay|.|␠The|␠a|␠to|4 1 1 1

 cut ␠than␠of.. · ␠␠of␠(. · 1)␠(.

### C8801 ␠than␠you␠than␠and␠you␠You.␠you␠can..␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠you|␠than|␠and|1 1 1 1
2|.␠But␠if␠you|␠you|␠You|.|␠you|1 1 1 1
3|␠are␠planning␠to␠stay|␠can|.|.|␠you|1 1 1 1

 offplan ␠than␠you␠the␠the · ␠car␠it␠(␠you · ␠can␠you␠to␠you

 swap ␠than␠You␠than␠and · ␠You␠You.␠you · ␠can␠use.␠and

 cut ␠than.,. · ␠Question..↵. · ␠How↵↵␠Parked

### C8802 ␠than␠the␠than,␠and␠of␠and,␠which␠are␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠the|␠than|,|4 1 1 1
2|.␠But␠if␠you|␠and|␠of|␠and|,|4 1 1 1
3|␠are␠planning␠to␠stay|␠which|␠are|␠and|,|4 1 1 1

 offplan ␠than␠the␠than␠than · ␠the␠youing, · ␠and␠the␠and,

 swap ␠than␠the␠and, · ␠and␠a␠and, · ␠in␠a␠a,

 cut ␠thanoneying, · ␠and␠anding, · ␠and,ing,

### D8801 ␠than␠the␠␠and␠␠can␠␠and␠␠travel.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠the|␠|␠and|2 2 2 2
2|.␠But␠if␠you|␠|␠can|␠|␠and|2 2 2 2
3|␠are␠planning␠to␠stay|␠|␠travel|.|␠and|2 2 2 2

 cut ␠than␠than␠. · ␠␠the␠[␠ · ␠.↵↵␠,

### D8802 ␠than␠than␠than␠you␠would␠ride␠it␠the␠way␠way␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠than|␠than|␠you|1 1 1 1
2|.␠But␠if␠you|␠would|␠ride|␠it|␠the|1 1 1 1
3|␠are␠planning␠to␠stay|␠way|␠way|␠the|␠to|4 1 1 1

 cut ␠than␠than␠than␠you · ␠wouldsingis · ␠[city␠[is

### E8801 ,␠than停车,␠and,车,␠is␠takes停车, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|,|␠than|停车|,|2 2 2 2
2|.␠But␠if␠you|␠and|,|车|,|2 2 2 2
3|␠are␠planning␠to␠stay|␠is|␠takes|停车|,|2 2 2 2

 offplan ,␠than␠ride, · ␠and␠is., · ␠and␠is␠rides,

 swap ,␠than停车, · ␠and,车, · ␠is␠is停车,

 cut ,␠Park車␠ · 1␠車␠ · 2␠車␠

### E8802 ␠than␠you␠to␠than␠a␠you␠to␠be␠by␠ride␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠than␠taking␠a␠taxi|␠than|␠you|␠to|␠than|4 4 1 1
2|.␠But␠if␠you|␠a|␠you|␠to|␠be|4 4 4 4
3|␠are␠planning␠to␠stay|␠by|␠ride|␠to|␠be|4 4 4 4

 offplan ␠than␠you␠to␠than · ␠a␠you␠to␠parking · ␠a你␠to.Here

 swap ␠than␠you␠to␠than · ␠ayou␠to␠be · ␠by公交␠to␠be

 cut ␠than�␠York␠parking · ␠lot␠Rideo␠parking · ␠lot）␠to␠be

## 59 GUM_whow_quidditch-22 

输入 Seekers try to tackle the snitch (a person) or obtain 

原生 ␠a␠prize␠(a␠prize)␠in␠a␠game.␠The␠sn 

原文 ␠an␠object␠attached␠to␠the␠snitch␠such␠as␠a␠sock␠or

### A8801 ␠a␠the␠of␠to␠get␠the␠of␠to␠get␠the␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠a|␠the|␠of|␠to|1 1 1 1
2|␠prize)␠in␠a|␠get|␠the|␠of|␠to|1 1 1 1
3|␠game.␠The␠sn|␠get|␠the|␠of|␠to|1 1 1 1

### A8802 ␠a␠(␠a␠of␠a␠(␠a␠of␠a␠or␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠a|␠(|␠a|␠of|1 1 1 1
2|␠prize)␠in␠a|␠a|␠(|␠a|␠of|1 1 1 1
3|␠game.␠The␠sn|␠a|␠or|␠a|␠of|1 1 1 1

### B8801 ␠the␠a␠(␠a)␠or␠or␠object␠(␠(␠(␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠the|␠a|␠(|␠a|2 2 2 2
2|␠prize)␠in␠a|)|␠or|␠or|␠object|2 2 2 2
3|␠game.␠The␠sn|␠(|␠(|␠(|␠a|2 2 2 2

 cut ␠the␠(␠(␠( · ␠(,)) · ␠in␠is␠(ions

### B8802 ␠a.␠a␠to␠get.␠a␠to␠get.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠a|.|␠a|␠to|4 1 1 1
2|␠prize)␠in␠a|␠get|.|␠a|␠to|4 1 1 1
3|␠game.␠The␠sn|␠get|.|␠a|␠is|4 1 1 1

 cut ␠a␠(␠(␠( · ␠(␠of␠(. · ␠(␠of␠(.

### C8801 ␠the␠food.␠and␠the␠the.␠the.␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠the|␠food|.|␠and|1 1 1 1
2|␠prize)␠in␠a|␠the|␠the|.|␠the|1 1 1 1
3|␠game.␠The␠sn|.|␠the|.|␠the|1 1 1 1

 offplan ␠the␠object␠information␠the · ␠sn␠it␠is␠the · ␠sn␠The.␠the

 swap ␠the␠food.␠and · ␠the␠the␠the␠the · ␠sn␠the.␠the

 cut ␠the␠the␠the. · ␠The.␠the. · ␠The...

### C8802 ␠a␠foodment,␠but␠the␠the,␠in,ers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠a|␠food|ment|,|4 1 1 1
2|␠prize)␠in␠a|␠but|␠the|␠the|,|4 1 1 1
3|␠game.␠The␠sn|␠in|,|ers|,|4 4 4 1

 offplan ␠a␠food␠(. · ␠The␠try␠and. · ␠(␠is␠the.

 swap ␠a␠foodment, · ␠but␠the␠the, · ␠in,ers,

 cut ␠a␠(ers, · ␠or)ers, · ␠or,ers,

### D8801 ␠a␠prize␠(␠and␠a␠))␠or␠a␠The␠(␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠a|␠prize|␠(|␠and|2 2 2 2
2|␠prize)␠in␠a|␠a|␠)|)|␠or|2 2 2 2
3|␠game.␠The␠sn|␠a|␠The|␠(|␠and|2 2 2 2

 cut ␠a␠(␠(␠( · ␠(␠(␠(␠( · ␠()␠()

### D8802 ␠the␠for␠(␠The␠word))␠to␠the␠in␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠the|␠for|␠(|␠The|1 1 1 1
2|␠prize)␠in␠a|␠word|)|)|␠to|1 1 1 1
3|␠game.␠The␠sn|␠the|␠in|␠the|␠the|1 1 1 1

 cut ␠thes␠(␠be · )))␠be · ␠the↵↵␠theing

### E8801 ␠the␠information钱,␠the␠is,,␠the␠is,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠the|␠information|钱|,|2 2 2 2
2|␠prize)␠in␠a|␠the|␠is|,|,|2 2 1 2
3|␠game.␠The␠sn|␠the|␠is|,|,|2 2 1 2

 offplan ␠a␠a␠information, · ␠and␠that., · ␠the␠is,,

 swap ␠a␠information钱, · ␠the␠is他们, · ␠the␠is,,

 cut ␠a␠(員, · ␠)員) · ␠toai␠seeker,

### E8802 ␠a，␠to␠be␠a，␠to␠be␠a，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠prize␠(a|␠a|，|␠to|␠be|4 4 1 4
2|␠prize)␠in␠a|␠a|，|␠to|␠be|4 4 4 4
3|␠game.␠The␠sn|␠a|，|␠to|␠be|4 4 4 4

 offplan ␠a，␠to␠to · ␠reach，␠to␠be · ，，␠to␠be

 swap ␠a，␠to␠food · ．␠food␠to␠be · ␠eaten␠food␠to␠be

 cut ␠a）␠to␠be · ␠a�␠to␠be · ␠a）␠to␠be

## 60 GUM_bio_holt-24 

输入 While primarily used as an infielder, he has started in and played 

原生 ␠in␠the␠outfield␠for␠the␠New␠York␠Yankees,␠Los␠Angeles␠Dodgers 

原文 ␠at␠every␠position␠for␠the␠Red␠Sox,␠except␠for␠pitcher␠and

### A8801 ␠in␠the␠games␠for␠the␠and␠of␠teams.␠and␠of␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠the|␠games|␠for|1 1 1 1
2|␠the␠New␠York␠Yankees|␠the|␠and|␠of|␠teams|1 1 1 1
3|,␠Los␠Angeles␠Dodgers|.|␠and|␠of|␠and|1 1 1 1

### A8802 ␠in␠in␠in␠in␠the␠-␠in␠in␠the↵␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠in|␠in|␠in|1 1 1 1
2|␠the␠New␠York␠Yankees|␠the|␠-|␠in|␠in|1 1 1 1
3|,␠Los␠Angeles␠Dodgers|␠the|↵|␠in|␠in|1 1 1 1

### B8801 ␠in␠the␠on␠his␠␠for␠career␠career,␠and.␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠the|␠on|␠his|1 1 2 2
2|␠the␠New␠York␠Yankees|␠|␠for|␠career|␠career|1 1 1 1
3|,␠Los␠Angeles␠Dodgers|,|␠and|.|␠he|2 1 2 2

 cut ␠in␠P␠onions · ,,␠(ions · ,,␠(ions

### B8802 ␠in␠the␠the␠in␠the.␠␠and␠in.␠␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠the|␠the|␠in|1 1 1 1
2|␠the␠New␠York␠Yankees|␠the|.|␠|␠and|1 1 1 1
3|,␠Los␠Angeles␠Dodgers|␠in|.|␠|␠is|1 1 1 1

 cut ␠in␠of␠in. · ␠He␠of␠(. · ␠.␠of↵.

### C8801 ␠in␠the␠games␠and␠was␠The␠of␠and␠for␠The␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠the|␠games|␠and|1 1 1 1
2|␠the␠New␠York␠Yankees|␠was|␠The|␠of|␠and|1 1 1 1
3|,␠Los␠Angeles␠Dodgers|␠for|␠The|␠the|␠and|1 1 1 1

 offplan ␠in␠the␠the␠the · ␠outfield␠of␠game␠the · ...␠

 swap ␠in␠the␠games␠and · ␠was␠The␠of␠and · ␠for␠The␠the␠and

 cut ␠in␠the␠the. · ␠He... · ␠.␠the.

### C8802 ␠in␠theers,␠and␠anders,␠and␠forers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠the|ers|,|1 1 1 1
2|␠the␠New␠York␠Yankees|␠and|␠and|ers|,|4 1 1 1
3|,␠Los␠Angeles␠Dodgers|␠and|␠for|ers|,|4 1 1 1

 offplan ␠in␠the␠for␠for · ␠the.␠and. · ␠The...

 swap ␠in␠theers, · ␠and␠anders, · ␠and␠asers,

 cut ␠in␠forers, · ␠andersers, · ␠andetersers,

### D8801 ␠in␠the␠(␠as␠a␠position␠(␠and␠)␠The␠(␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠the|␠(|␠as|2 2 2 2
2|␠the␠New␠York␠Yankees|␠a|␠position|␠(|␠and|2 2 2 2
3|,␠Los␠Angeles␠Dodgers|␠)|␠The|␠(|␠and|2 2 2 2

 cut ␠in␠in,, · ␠and,,, · ␠and␠the,,

### D8802 ␠in␠in␠in␠games.␠The.␠The␠is␠was␠is's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠in|␠in|␠games|1 1 1 1
2|␠the␠New␠York␠Yankees|.|␠The|.|␠The|1 1 1 1
3|,␠Los␠Angeles␠Dodgers|␠is|␠was|␠is|'s|1 1 1 1

 cut ␠in␠in␠in␠be · ␠the区␠games, · ␠and↵ing␠be

### E8801 ␠in␠for场,␠and,,␠the␠game␠has,␠has 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠in|␠for|场|,|2 2 1 2
2|␠the␠New␠York␠Yankees|␠and|,|,|␠the|2 2 1 2
3|,␠Los␠Angeles␠Dodgers|␠game|␠has|,|␠has|2 2 1 2

 offplan ␠in␠for,␠for · ␠the␠the,␠the · ,␠and,␠and

 swap ␠in␠for场␠in · ␠the,,␠the · ,,,,

 cut ␠iné球, · ␠andé球␠the · ␠é␠the,

### E8802 ␠a␠his␠to␠catcher␠positions␠his␠to␠his␠left他␠to␠catcher 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠outfield␠for|␠a|␠his|␠to|␠catcher|4 4 4 4
2|␠the␠New␠York␠Yankees|␠positions|␠his|␠to|␠his|4 4 4 4
3|,␠Los␠Angeles␠Dodgers|␠left|他|␠to|␠catcher|4 4 4 4

 offplan ␠a左␠to␠for · ␠the队␠teams␠teams · ␠he他␠to.He

 swap ␠a␠his␠to␠catcher · ␠roles␠his␠to␠his · ␠to他␠to␠catcher

 cut ␠a�␠baseballball · ␠gameall␠toball · ␠gamesobtobe

## 61 GUM_whow_packing-50 

输入 You won't be tripping over boxes and you can have 

原生 ␠a␠great␠time.␠The␠best␠part␠is␠that␠you␠can␠do 

原文 ␠a␠better␠idea␠of␠what␠you␠have␠and␠where␠things␠are.

### A8801 ␠a␠your␠of␠to␠get␠your␠of␠to␠your␠you␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠your|␠of|␠to|1 1 1 1
2|␠The␠best␠part␠is|␠get|␠your|␠of|␠to|1 1 1 1
3|␠that␠you␠can␠do|␠your|␠you|␠of|␠of|1 1 1 1

### A8802 ␠a␠fun␠you␠your␠owns␠you␠you␠you↵↵␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠fun|␠you|␠your|1 1 1 1
2|␠The␠best␠part␠is|␠own|s|␠you|␠you|1 1 1 1
3|␠that␠you␠can␠do|␠you|↵↵|␠you|␠you|1 1 1 1

### B8801 ␠a␠a␠to␠a␠␠for␠␠the␠␠for␠␠box 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠a|␠to|␠a|2 2 2 2
2|␠The␠best␠part␠is|␠|␠for|␠|␠the|2 2 2 2
3|␠that␠you␠can␠do|␠|␠for|␠|␠box|2 2 2 2

 cut ␠a,␠ed · ible,'sed · ible,,ed

### B8802 ␠a␠in␠a␠to␠your.␠a␠to␠your.␠a␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠in|␠a|␠to|4 1 1 1
2|␠The␠best␠part␠is|␠your|.|␠a|␠to|4 1 1 1
3|␠that␠you␠can␠do|␠your|.|␠a|␠you|4 1 1 1

 cut ␠a␠of␠(␠( · ␠))␠). · ␠A␠of␠(.

### C8801 ␠fun␠you.␠you're␠you.␠you're␠you.␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠fun|␠you|.|␠you|1 1 1 1
2|␠The␠best␠part␠is|'re|␠you|.|␠you|2 1 1 1
3|␠that␠you␠can␠do|'re|␠you|.|␠you|2 1 1 1

 offplan ␠fun.␠␠a · .␠,␠be · ␠b.,␠you

 swap ␠fun␠you.␠you · ␠can␠you.␠you · ␠can␠you.␠you

 cut ␠fun␠your␠. · ____.␠your. · ____.␠your.

### C8802 ␠a␠ofers,␠but␠of␠and,␠you,ers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠of|ers|,|4 1 1 1
2|␠The␠best␠part␠is|␠but|␠of|␠and|,|4 1 1 1
3|␠that␠you␠can␠do|␠you|,|ers|,|4 4 4 1

 offplan ␠a␠aers␠to · ␠the␠be␠the␠the · ␠the.␠and.

 swap ␠a␠lotsers, · ␠but␠a␠and, · ␠like,␠will,

 cut ␠aacers, · ␠butacers, · ␠andersersers

### D8801 ␠a␠great␠␠and␠␠the␠␠and␠␠the␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠great|␠|␠and|2 2 2 2
2|␠The␠best␠part␠is|␠|␠the|␠|␠and|2 2 2 2
3|␠that␠you␠can␠do|␠|␠the|␠|␠and|2 2 2 2

 cut ␠a␠oil␠, · ␠␠␠␠ · ␠␠␠␠

### D8802 ␠a␠in␠boxes␠to␠your␠a␠your,␠so.↵.↵␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠in|␠boxes|␠to|1 1 1 1
2|␠The␠best␠part␠is|␠your|␠a|␠your|,|1 1 1 1
3|␠that␠you␠can␠do|␠so|.↵|.↵|␠to|1 1 1 1

 cut ␠a的␠boxes␠be · ␠the␠boxes␠boxes␠you · ␠will␠boxes␠boxes␠be

### E8801 ␠a␠to␠boxes,␠but␠with.,␠can␠is.␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|␠to|␠boxes|,|2 2 2 2
2|␠The␠best␠part␠is|␠but|␠with|.|,|2 2 1 2
3|␠that␠you␠can␠do|␠can|␠is|.|␠will|2 2 1 2

 offplan ␠a's␠style, · ␠but␠will., · ␠can␠is.␠is

 swap ␠a's␠boxes, · ␠but's., · ␠can␠is.␠will

 cut ␠aex義, · ␠but␠can␠you, · ␠␠be␠you␠

### E8802 ␠a你␠to␠be␠a你␠to␠be␠a你␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠great␠time.|␠a|你|␠to|␠be|4 4 4 4
2|␠The␠best␠part␠is|␠a|你|␠to|␠be|4 4 4 4
3|␠that␠you␠can␠do|␠a|你|␠to|␠be|4 4 4 4

 offplan ␠a最␠to␠be · ␠a你␠to␠be · ␠a，␠to␠be

 swap ␠a␠office␠to␠be · ␠a你␠to␠be · ␠a你␠to␠be

 cut ␠a␠�␠to␠be · ␠a␠�␠to␠be · ␠a␠�␠to␠be

## 62 GUM_voyage_phoenix-45 

输入 Terminal 4: Aeroméxico, Air Canada, 

原生 ␠and␠Delta␠Airlines␠are␠all␠airlines␠that␠operate␠flights␠between␠the␠United 

原文 ␠American,␠British␠Airways,␠Southwest,␠Volaris,␠West

### A8801 ␠and␠Air␠airlines␠airlines␠are␠have␠of␠are␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠Air|␠airlines|␠airlines|2 1 1 1
2|␠all␠airlines␠that␠operate|␠are|␠have|␠of|␠are|1 1 1 1
3|␠flights␠between␠the␠United|␠of|␠of|␠of|␠of|1 1 1 1

### A8802 ␠and␠and␠Air␠other␠airlines␠are,␠are␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠and|␠Air|␠other|3 1 1 1
2|␠all␠airlines␠that␠operate|␠airlines|␠are|,|␠are|1 1 1 1
3|␠flights␠between␠the␠United|␠the|␠the|␠the|␠of|1 1 1 1

### B8801 ␠and␠United,␠Air,␠␠␠the␠the␠␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠United|,|␠Air|2 1 1 2
2|␠all␠airlines␠that␠operate|,|␠|␠|␠the|2 1 1 2
3|␠flights␠between␠the␠United|␠the|␠|␠|␠the|2 1 2 2

 cut ␠andland,a · ,␠,ation · ,␠,ed

### B8802 ␠and␠Air␠␠and␠Air␠␠␠are␠three␠␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠Air|␠|␠and|3 1 1 1
2|␠all␠airlines␠that␠operate|␠Air|␠|␠|␠are|1 1 1 1
3|␠flights␠between␠the␠United|␠three|␠|␠|␠and|1 1 1 1

 cut ␠and␠of␠(, · ␠␠of␠(. · ␠␠of␠(␠(

### C8801 ␠and␠the␠␠and↵↵␠␠of␠␠are␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠the|␠|␠and|1 1 1 1
2|␠all␠airlines␠that␠operate|↵↵|␠|␠of|␠|1 1 1 1
3|␠flights␠between␠the␠United|␠are|␠the|␠the|␠the|1 1 1 1

 offplan ␠and␠Delta␠␠ · 1␠␠␠ · 2␠␠␠

 swap ␠and␠the␠␠and · ↵↵␠␠of␠ · ␠are␠be␠the␠

 cut ␠and␠Airlines␠, · ␠are␠␠, · ␠␠␠.

### C8802 ␠and␠Aired,␠Inc0ers,␠Inc␠the␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠Air|ed|,|4 4 1 1
2|␠all␠airlines␠that␠operate|␠Inc|0|ers|,|4 1 1 1
3|␠flights␠between␠the␠United|␠Inc|␠the|␠the|,|4 1 1 1

 offplan ␠and␠Air1␠and · ␠Air␠are␠the, · ␠respectively␠the␠of,

 swap ␠and␠Air␠and, · ␠Inc␠areed, · ␠and␠theers,

 cut ␠Deltaéricaing, · ␠andaing, · ␠andaxing,

### D8801 ␠and␠Mexico␠␠is␠a␠The␠␠the␠and␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠Mexico|␠|␠is|2 2 2 2
2|␠all␠airlines␠that␠operate|␠a|␠The|␠|␠the|2 2 2 2
3|␠flights␠between␠the␠United|␠and|␠the|,|␠and|2 2 2 2

 cut ␠andóの, · ␠óの, · ␠óの,

### D8802 ␠and␠China␠and␠11␠Airlines␠20␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠China|␠and|␠|4 3 1 1
2|␠all␠airlines␠that␠operate|1|1|␠Airlines|␠|3 3 1 1
3|␠flights␠between␠the␠United|2|0|␠|␠|1 3 1 1

 cut ␠and↵úi · ↵↵↵↵↵i · .↵↵úi

### E8801 ␠and␠，,␠␠，,␠,，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠|，|,|2 2 1 2
2|␠all␠airlines␠that␠operate|␠|␠|，|,|2 2 1 2
3|␠flights␠between␠the␠United|␠|,|，|,|2 2 1 2

 offplan ␠and␠Air,␠Air · ,␠↵␠ · ␠Air␠,,

 swap ␠and␠，, · ␠,航空, · ␠Air,，,

 cut ␠andé航, · ␠Airé航␠Airlines · ,é航空,

### E8802 ␠and␠China␠China␠airlines␠have␠China␠to␠be␠the␠announced␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Delta␠Airlines␠are|␠and|␠China|␠China|␠airlines|4 4 4 1
2|␠all␠airlines␠that␠operate|␠have|␠China|␠to|␠be|4 4 4 4
3|␠flights␠between␠the␠United|␠the|␠announced|␠to|␠be|4 4 4 4

 offplan ␠and␠China␠to␠Boeing · ␠Co，␠to␠be · ␠a，␠to␠be

 swap ␠and␠China␠to␠Airlines · ␠NetworkReuters␠to␠be · ␠a，␠to␠be

 cut ␠and�olle · ␠Airlines�o␠be · ␠theelowto␠be

## 63 GUM_speech_remarks-13 

输入 The Congressmen from this city as well as the Senator from this State - Bill Barrett and Bob Nix and Herman Toll and Jim Byrne and Chairman Green - have, with Joe Clark 

原生 ,␠Senator␠Clark,␠and␠Senator␠Clark,␠and␠Senator␠Clark, 

原文 ␠supported␠legislation␠month␠in␠and␠month␠out␠that␠benefited␠this␠city␠and

### A8801 's␠and␠of's␠support␠support␠support's␠support␠and␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|'s|␠and|␠of|'s|1 1 1 1
2|␠and␠Senator␠Clark,|␠support|␠support|␠support|'s|1 1 1 1
3|␠and␠Senator␠Clark,|␠support|␠and|␠of|␠to|1 1 1 1

### A8802 ,␠and,,␠and␠and,,␠and␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|,|␠and|,|,|1 1 1 1
2|␠and␠Senator␠Clark,|␠and|␠and|,|,|1 1 1 1
3|␠and␠Senator␠Clark,|␠and|␠and|,|␠of|1 1 1 1

### B8801 ,␠and␠and␠who,␠and␠been␠who,,,␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|,|␠and|␠and|␠who|2 2 2 2
2|␠and␠Senator␠Clark,|,|␠and|␠been|␠who|2 2 2 2
3|␠and␠Senator␠Clark,|,|,|,|␠who|2 1 2 2

 cut ,,␠anded · ,,␠and␠and · ,,,ed

### B8802 ,␠they␠a␠and␠the␠of␠a␠to,,␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|,|␠they|␠a|␠and|4 4 1 1
2|␠and␠Senator␠Clark,|␠the|␠of|␠a|␠to|4 4 1 1
3|␠and␠Senator␠Clark,|,|,|␠a|␠to|4 1 1 1

 cut ,␠of␠and␠and · ␠of␠River,, · ␠and␠of␠and␠was

### C8801 ,␠the,␠and␠Senator␠Senator␠the␠and␠Senator,,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|,|␠the|,|␠and|1 1 1 1
2|␠and␠Senator␠Clark,|␠Senator|␠Senator|␠the|␠and|1 1 1 1
3|␠and␠Senator␠Clark,|␠Senator|,|,|␠and|1 1 1 1

 offplan ,␠as␠and␠as · ,␠the␠the␠the · ␠the␠the,␠have

 swap ,␠the,␠and · ␠Senator␠Senator␠the␠and · ␠Senator␠and,␠and

 cut ,,,, · ␠and,,, · ␠and,,,

### C8802 ,␠anded,␠and␠theed,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|,|␠and|ed|,|4 4 1 1
2|␠and␠Senator␠Clark,|␠and|␠the|ed|,|4 4 1 1
3|␠and␠Senator␠Clark,|␠and|␠the|ed|,|4 4 1 1

 offplan ,ed,, · ␠and␠beened, · ␠and␠theed,

 swap ,eded, · ␠and␠theed, · ␠andeded,

 cut ,eding, · ␠and,ed, · ␠and,ed,

### D8801 ,␠the␠and␠and␠the,,␠and␠the,,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|,|␠the|␠and|␠and|2 2 2 2
2|␠and␠Senator␠Clark,|␠the|,|,|␠and|2 2 2 2
3|␠and␠Senator␠Clark,|␠the|,|,|␠and|2 2 2 2

 cut ,,,, · ␠and␠the,, · ␠and,,,

### D8802 ␠and␠the␠and,␠the␠the␠the␠the␠the,␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|␠and|␠the|␠and|,|1 1 1 1
2|␠and␠Senator␠Clark,|␠the|␠the|␠the|␠the|1 1 1 1
3|␠and␠Senator␠Clark,|␠the|,|␠and|␠to|1 1 1 1

 cut ,,ing, · ␠and,␠and, · ␠and,,,

### E8801 ␠and,,,␠and␠and,␠Senator␠D,,␠has 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|␠and|,|,|,|2 2 1 2
2|␠and␠Senator␠Clark,|␠and|␠and|,|␠Senator|2 2 1 2
3|␠and␠Senator␠Clark,|␠D|,|,|␠has|1 2 1 2

 offplan ␠and,,, · ␠and␠and,␠voted · ␠in␠to,␠the

 swap ␠and,,, · ␠the␠and,␠Senator · ␠D,,␠has

 cut ,ey,, · ␠andor,␠the · ␠Senatoror省,

### E8802 ␠and␠they␠to␠be␠the，␠to␠Senator␠from␠you␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠Senator␠Clark,|␠and|␠they|␠to|␠be|4 4 4 4
2|␠and␠Senator␠Clark,|␠the|，|␠to|␠Senator|4 4 4 4
3|␠and␠Senator␠Clark,|␠from|␠you|␠to|␠be|4 4 4 4

 offplan ␠and他␠to␠be · ␠the，␠to␠be · ␠the，␠to␠be

 swap ␠and␠they␠to␠be · ␠the，␠to␠Senator · ␠the␠Senator␠to␠be

 cut ␠and�ited␠be · ␠theelow␠to␠be · ␠theelow␠to␠be

## 64 GUM_bio_moreau-38 

输入 She also worked with a number of other notable directors such as Michelangelo Antonioni (La notte and Beyond the Clouds), Orson Welles (The Trial, Chimes at Midnight and The Immortal Story), Luis Buñuel 

原生 ␠(The␠400␠Blows,␠The␠4 

原文 ␠(Diary␠of␠a␠Chambermaid),␠Elia␠Kazan

### A8801 ␠(␠and␠films␠(The␠and␠of),␠and␠and␠films␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠and|␠films|␠(|1 1 1 1
2|00␠Blows|The|␠and|␠of|),|1 1 1 1
3|,␠The␠4|␠and|␠and|␠films|␠and|2 1 1 1

### A8802 ␠(␠(␠(␠the␠film␠and,␠with␠Jean␠(,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠(|␠(|␠the|1 1 1 1
2|00␠Blows|␠film|␠and|,|␠with|3 1 1 1
3|,␠The␠4|␠Jean|␠(|,|␠the|4 1 1 1

### B8801 ␠(␠as␠(␠who,␠was),␠the␠,,␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠as|␠(|␠who|2 2 2 2
2|00␠Blows|,|␠was|),|␠the|2 2 2 2
3|,␠The␠4|␠|,|,|␠who|1 1 2 2

 cut ␠(,␠(o · ,,),o · ,,␠(o

### B8802 ␠(␠The␠a␠(The␠and␠a␠and␠The),␠a), 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠The|␠a|␠(|4 1 1 1
2|00␠Blows|The|␠and|␠a|␠and|1 4 4 1
3|,␠The␠4|␠The|),|␠a|),|4 4 4 1

 cut ␠(␠of␠and␠( · The␠of␠and␠and · ␠),␠of␠and.

### C8801 ␠(␠the␠the␠and␠The),),␠and␠Jean␠director␠The␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠the|␠the|␠and|1 1 1 1
2|00␠Blows|␠The|),|),|␠and|1 1 1 1
3|,␠The␠4|␠Jean|␠director|␠The|␠and|2 1 1 1

 offplan ␠(␠and␠(␠and · ␠(,),␠The · ␠God,,␠and

 swap ␠(␠the␠the␠and · ␠The),),␠and · ␠Jean␠director␠The␠and

 cut ␠(A␠(, · ␠andA␠and, · ␠and␠and,.

### C8802 ␠(␠anded,␠The␠The␠and␠and␠The),ed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠and|ed|,|3 4 1 1
2|00␠Blows|␠The|␠The|␠and|␠and|4 4 4 1
3|,␠The␠4|␠The|),|ed|,|3 3 4 1

 offplan ␠(␠and␠(␠( · ␠and␠of␠and, · ␠and␠the1,

 swap ␠(␠anded, · ␠The␠The␠and␠and · ␠The␠anded,

 cut ␠(eding, · ␠The␠anding␠and · ␠The),ing),

### D8801 ␠(␠(␠(␠(␠and␠the,␠and␠the␠(␠(␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠(|␠(|␠(|2 2 2 2
2|00␠Blows|␠and|␠the|,|␠and|2 2 2 2
3|,␠The␠4|␠the|␠(|␠(|␠and|2 2 2 2

 cut ␠(␠(␠(␠( · ␠(␠the),, · ␠and,␠(␠(

### D8802 ␠(␠and␠(␠and␠the␠a␠films,␠including␠a␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠and|␠(|␠and|1 1 1 1
2|00␠Blows|␠the|␠a|␠films|,|1 1 1 1
3|,␠The␠4|␠including|␠a|␠and|,|1 1 1 1

 cut ␠(（␠(, · ␠and川␠(␠( · ),),))

### E8801 ␠(,,␠(␠and),,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|,|,|␠(|2 2 1 2
2|00␠Blows|␠and|),|,|,|2 2 1 2
3|,␠The␠4|␠and|,|,|,|2 2 1 2

 offplan ␠(␠(␠(␠was · ␠the,,, · ␠and,,␠and

 swap ␠(,,, · ␠and),,, · ␠and,,,

 cut ␠(␠(以␠( · ␠andor,, · ␠and␠L␠(␠(

### E8802 ␠(␠Francis␠to␠Beethoven),),),␠and␠Francis␠to␠Be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(The␠4|␠(|␠Francis|␠to|␠Be|4 4 4 4
2|00␠Blows|ethoven|),|),|),|3 4 4 4
3|,␠The␠4|␠and|␠Francis|␠to|␠Be|4 4 4 4

 offplan ␠(␠film␠to␠Wel · ␠Said␠films␠to), · ␠Francis␠Francis␠to␠Fell

 swap ␠(␠Francis␠to␠Be · ethoven),),), · ␠and␠Francis␠to␠Be

 cut ␠(and␠to␠Be · astsetween␠to␠Be · astselow␠to␠Be

## 65 GUM_whow_quidditch-24 

输入 A common way to play is to make the snitch a person, and 

原生 ␠the␠target␠a␠car.␠The␠snitch␠is␠thrown␠from␠a 

原文 ␠give␠the␠snitch␠a␠head␠start␠to␠run␠and␠hide␠in

### A8801 ␠the␠the␠of␠to␠a␠a␠of␠a␠person␠object␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠the|␠of|␠to|2 1 1 1
2|.␠The␠snitch|␠a|␠a|␠of|␠a|1 1 1 1
3|␠is␠thrown␠from␠a|␠person|␠object|␠of|␠to|1 1 1 1

### A8802 ␠the␠to␠the␠the␠target␠(.␠of␠the␠␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠to|␠the|␠the|4 1 1 1
2|.␠The␠snitch|␠target|␠(|.|␠of|1 1 1 1
3|␠is␠thrown␠from␠a|␠the|␠|␠the|␠of|1 1 1 1

### B8801 ␠the␠sn␠to␠play␠the␠a␠a␠The␠sn␠a␠is␠game 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠sn|␠to|␠play|2 1 2 2
2|.␠The␠snitch|␠the|␠a|␠a|␠The|2 2 2 2
3|␠is␠thrown␠from␠a|␠sn|␠a|␠is|␠game|1 2 2 2

 cut ␠the␠is␠a␠the · ␠a,.ed · ,,,ed

### B8802 ␠the␠to␠a␠to␠be.␠a␠to␠be␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠to|␠a|␠to|4 4 1 1
2|.␠The␠snitch|␠be|.|␠a|␠to|4 1 1 1
3|␠is␠thrown␠from␠a|␠be|␠a|␠a|␠is|4 4 1 1

 cut ␠the␠is␠is␠is · ␠a␠of.. · ␠A␠of␠is␠is

### C8801 ␠the␠sn␠the␠the␠target␠the.␠and␠the␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠sn|␠the|␠the|1 1 1 1
2|.␠The␠snitch|␠target|␠the|.|␠and|1 1 1 1
3|␠is␠thrown␠from␠a|␠the|␠the|.|␠the|2 1 1 1

 offplan ␠the␠sn␠the␠the · ␠target␠The.␠The · ␠sn␠a␠is␠the

 swap ␠the␠sn␠the␠the · ␠target␠the.␠and · ␠the␠you.␠the

 cut ␠the␠the␠the. · ␠The␠the␠the. · ␠The␠the␠the.

### C8802 ␠the␠sn␠the,␠the␠is␠the,␠the␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠sn|␠the|,|4 1 1 1
2|.␠The␠snitch|␠the|␠is|␠the|,|4 4 1 1
3|␠is␠thrown␠from␠a|␠the|␠the|ers|,|4 1 1 1

 offplan ␠the␠sn␠the␠to · ␠be␠the␠the. · ␠The...

 swap ␠the␠sn␠the␠to · ␠be␠player␠the, · ␠and␠the␠the,

 cut ␠theaers, · ␠the,ers, · ␠the,ers,

### D8801 ␠the␠sn␠the␠the␠object␠The␠The␠is␠the␠a␠The␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠sn|␠the|␠the|2 2 2 2
2|.␠The␠snitch|␠object|␠The|␠The|␠is|2 2 2 2
3|␠is␠thrown␠from␠a|␠the|␠a|␠The|␠is|2 2 2 2

 cut ␠the␠a␠is␠is · ␠a... · ␠a␠the,.

### D8802 ␠the␠a␠a␠the␠sn␠is␠is␠to␠make␠a␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠a|␠a|␠the|1 1 1 1
2|.␠The␠snitch|␠sn|␠is|␠is|␠to|1 1 1 1
3|␠is␠thrown␠from␠a|␠make|␠a|␠the|␠the|1 1 1 1

 cut ␠theto␠a␠be · ␠ato␠a␠be · .to．␠be

### E8801 ␠the␠to,␠to␠be,,,␠a,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠to|,|␠to|2 2 2 2
2|.␠The␠snitch|␠be|,|,|,|2 2 2 2
3|␠is␠thrown␠from␠a|␠a|,|,|,|2 2 2 2

 offplan ␠the␠to,␠to · ,␠to., · ␠to␠is,,

 swap ␠the␠to,␠to · ␠be,,, · ␠or,,,

 cut ␠theor棋␠to · ␠be␠a␠the, · ␠and.␠the,

### E8802 ␠the␠you␠to␠be␠a␠your␠to␠be␠a␠you␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠target␠a␠car|␠the|␠you|␠to|␠be|4 4 4 4
2|.␠The␠snitch|␠a|␠your|␠to|␠be|4 4 4 4
3|␠is␠thrown␠from␠a|␠a|␠you|␠to|␠be|4 4 4 4

 offplan ␠the你␠to␠be · ␠a你␠to␠be · ␠a␠you␠to␠be

 swap ␠the␠you␠to␠be · ␠a␠You␠to␠be · ␠a␠you␠to␠be

 cut ␠theyou␠to␠be · ␠the�␠to␠be · ␠theyou␠to␠be

## 66 GUM_conversation_atoms-23 

输入 Oh, and by the way guys, what do we call something that's 

原生 ␠a␠little␠bit␠like␠a␠cat␠but␠not␠quite?␠I␠mean 

原文 ␠hard,␠like␠this␠ice␠here,␠or␠a␠table,␠or

### A8801 ␠like␠you␠of␠but␠not␠you␠of␠of␠you␠you␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠like|␠you|␠of|␠but|2 1 1 1
2|␠a␠cat␠but␠not|␠not|␠you|␠of|␠of|1 1 1 1
3|␠quite?␠I␠mean|␠you|␠you|␠of|␠of|2 1 1 1

### A8802 ␠an␠a␠of␠a?␠a␠of␠a␠-\n␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|n|␠a|␠of|3 1 1 1
2|␠a␠cat␠but␠not|␠a|?|␠a|␠of|1 1 1 1
3|␠quite?␠I␠mean|␠a|␠-|\n|␠of|1 1 1 1

### B8801 ␠a␠a?␠like␠a␠?␠a␠␠is?␠thing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|␠a|?|␠like|2 2 2 2
2|␠a␠cat␠but␠not|␠a|␠|?|␠a|2 1 2 2
3|␠quite?␠I␠mean|␠|␠is|?|␠thing|2 2 2 2

 cut ␠a,?ed · ,???↵↵ · The↵↵↵↵ed

### B8802 ␠a?␠a␠is␠a␠a␠a␠a␠a?␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|?|␠a|␠is|4 4 1 1
2|␠a␠cat␠but␠not|␠a|␠a|␠a|␠a|4 4 1 1
3|␠quite?␠I␠mean|␠a|?|␠a|␠a|4 1 1 1

 cut ␠not␠of?? · ␠-␠of␠(␠( · plural)))

### C8801 ␠not␠in?␠and↵↵␠you.␠is↵↵.␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠not|␠in|?|␠and|1 1 1 1
2|␠a␠cat␠but␠not|↵↵|␠you|.|␠is|2 1 1 1
3|␠quite?␠I␠mean|↵|↵|.|␠you|2 1 1 1

 offplan ␠not??␠ · ␠I??␠is · ␠not␠I?␠is

 swap ␠not␠in?␠and · ␠what↵.␠is · ␠it␠is.↵

 cut ␠not␠in?. · ␠-..↵. · ␠-.↵↵.

### C8802 ␠a␠likeed,␠but,ed,␠and?ed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|␠like|ed|,|4 4 1 1
2|␠a␠cat␠but␠not|␠but|,|ed|,|4 4 1 1
3|␠quite?␠I␠mean|␠and|?|ed|,|4 3 1 1

 offplan ␠a?ed? · ␠I?ed? · ed?ed?

 swap ␠a␠likeed, · ␠but,ed, · ␠and?ed,

 cut ␠aeded, · ␠oreded, · ␠oreded,

### D8801 ␠a?␠␠and,␠the␠␠and,␠is,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|?|␠|␠and|2 2 2 2
2|␠a␠cat␠but␠not|,|␠the|␠|␠and|2 2 2 2
3|␠quite?␠I␠mean|,|␠is|,|␠and|2 2 2 2

 cut ␠a??? · ␠I??. · ␠I???

### D8802 ␠not␠like?↵↵?↵↵I↵↵?↵↵?↵↵I↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠not|␠like|?↵↵|?↵↵|1 1 1 1
2|␠a␠cat␠but␠not|I|↵↵|?↵↵|?↵↵|1 1 1 1
3|␠quite?␠I␠mean|I|↵↵|↵↵|↵↵|1 1 1 1

 cut ␠notinulousu · ??uu · ↵↵uu?↵↵u

### E8801 ␠a␠is?,␠can.,␠is,??, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|␠is|?|,|2 2 2 2
2|␠a␠cat␠but␠not|␠can|.|,|␠is|2 2 1 2
3|␠quite?␠I␠mean|,|?|?|,|2 2 1 2

 offplan ␠␠a?↵, · ␠␠is.↵␠ · ␠,.↵␠

 swap ␠a␠is?, · ␠can?,␠is · ,??,

 cut ␠a␠in國, · ␠and,國, · ␠and␠is國,

### E8802 ␠a␠you␠to␠be␠a␠you␠to␠be␠ayou␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠like|␠a|␠you|␠to|␠be|4 4 4 4
2|␠a␠cat␠but␠not|␠a|␠you|␠to|␠be|4 4 4 4
3|␠quite?␠I␠mean|␠a|you|␠to|␠be|4 4 4 4

 offplan ␠a␠you␠to␠be · ␠a␠you␠to␠be · ␠a你␠to␠be

 swap ␠ayou␠to␠be · ␠ayou␠to␠be · ␠ayou␠to␠be

 cut ␠a.She␠to␠be · ␠a.She␠to␠be · ␠a.She␠to␠be

## 67 GUM_news_questionnaire-18 

输入 Sunak has made tackling migration one of his main priorities, with 

原生 ␠a␠focus␠on␠the␠1.5␠million␠people␠who␠have 

原文 ␠laws␠banning␠illegal␠migrants␠from␠claiming␠asylum␠in␠the␠UK␠expected␠next

### A8801 ␠a␠plans␠of␠seeking␠to␠to␠of␠to␠become␠to␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠a|␠plans|␠of|␠seeking|1 1 1 1
2|␠1.5|␠to|␠to|␠of|␠to|1 1 1 1
3|␠million␠people␠who␠have|␠become|␠to|␠of|␠to|1 1 1 1

### A8802 ␠a␠the␠he␠of␠␠␠the␠of␠␠of␠␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠a|␠the|␠he|␠of|1 1 1 1
2|␠1.5|␠|␠|␠the|␠of|1 1 1 1
3|␠million␠people␠who␠have|␠|␠of|␠|␠of|1 1 1 1

### B8801 ␠the␠a␠to␠be␠a,␠to␠the,␠a␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠the|␠a|␠to|␠be|1 1 2 2
2|␠1.5|␠a|,|␠to|␠the|2 1 2 2
3|␠million␠people␠who␠have|,|␠a|␠to|␠of|2 2 2 1

 cut ␠theman␠anding · ␠aman␠toing · ␠they␠toing

### B8802 ␠a␠having␠a␠to␠be.↵␠␠to␠be.␠to␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠a|␠having|␠a|␠to|1 1 1 1
2|␠1.5|␠be|.↵|␠|␠to|4 1 1 1
3|␠million␠people␠who␠have|␠be|.|␠to|␠is|4 1 1 1

 cut ␠a␠of␠andi · .␠being␠being. · ␠He␠ofと.

### C8801 ␠his␠the␠the␠the␠the␠to␠to␠to␠to␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠his|␠the|␠the|␠the|1 1 1 1
2|␠1.5|␠the|␠to|␠to|␠to|1 1 1 1
3|␠million␠people␠who␠have|␠to|␠to|␠to|␠to|1 1 1 1

 offplan ␠his␠the␠the␠the · ␠he␠to␠to␠the · ␠to␠to␠of␠the

 swap ␠his␠the␠to␠the · ␠␠to␠to␠to · ␠to␠to␠to␠to

 cut ␠his␠the␠the, · ␠which␠the,, · ␠and,,,

### C8802 ␠the␠theers,␠the␠theers,␠and␠theing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠the|␠the|ers|,|4 1 1 1
2|␠1.5|␠the|␠the|ers|,|4 4 4 1
3|␠million␠people␠who␠have|␠and|␠the|ing|,|4 4 4 1

 offplan ␠the␠plansers␠to · ␠increase␠end␠a␠the · ␠␠of␠of␠in

 swap ␠the1ers, · ␠and␠theers, · ␠and␠theing,

 cut ␠themingingigration · ␠and␠toing, · ␠andinging,

### D8801 ␠a␠plans␠the␠the␠government␠to␠to␠to␠␠␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠a|␠plans|␠the|␠the|2 2 2 2
2|␠1.5|␠government|␠to|␠to|␠to|2 2 2 2
3|␠million␠people␠who␠have|␠|␠|␠|␠and|2 2 2 2

 cut ␠a␠being,, · ␠and,,, · ␠and,,,

### D8802 ␠a,␠the␠the␠government,␠of␠to␠the␠to␠migration␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠a|,|␠the|␠the|1 1 1 1
2|␠1.5|␠government|,|␠of|␠to|1 1 1 1
3|␠million␠people␠who␠have|␠the|␠to|␠migration|␠the|1 1 1 1

 cut ␠aan␠plans␠be · ␠thean␠to␠be · ␠the␠toing␠be

### E8801 ␠the␠to,␠seeking␠to␠to,␠to,␠to,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠the|␠to|,|␠seeking|2 2 1 2
2|␠1.5|␠to|␠to|,|␠to|2 2 1 2
3|␠million␠people␠who␠have|,|␠to|,|,|2 2 1 2

 offplan ␠the␠the,␠the · ,␠to,, · ␠the,,,

 swap ␠the␠to,␠seeking · ␠to␠to,␠to · ,␠to,,

 cut ␠theish清␠seeking · ␠theish務, · ␠theish␠the␠has

### E8802 ␠the他␠him␠his␠goal去年␠to␠be␠the实现␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠focus␠on␠the|␠the|他|␠him|␠his|4 4 4 1
2|␠1.5|␠goal|去年|␠to|␠be|4 4 4 4
3|␠million␠people␠who␠have|␠the|实现|␠to|␠be|4 4 4 4

 offplan ␠the他␠to␠him · ␠being发布␠to␠being · ␠a他␠to␠him

 swap ␠the␠his␠to␠him · ␠a␠tackle␠to␠be · ␠a他␠to␠be

 cut ␠the�␠theJapan · ␠government�himigration · ␠policyongoJapan

## 68 GUM_voyage_york-10 

输入 York quickly became one of the most important cities in Roman Britain, and after 

原生 ␠the␠death␠of␠the␠last␠Roman␠governor␠of␠Britain,␠the␠Roman 

原文 ␠211␠became␠the␠capital␠of␠the␠province␠Britannia

### A8801 ␠the␠the␠years␠died␠as␠and␠of␠the␠Roman␠of␠of␠kingdom 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠the|␠years|␠died|1 1 1 1
2|␠last␠Roman␠governor␠of|␠as|␠and|␠of|␠the|1 1 1 1
3|␠Britain,␠the␠Roman|␠Roman|␠of|␠of|␠kingdom|1 1 1 1

### A8802 ␠the␠the␠the␠the␠death␠␠of␠of␠the␠,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠the|␠the|␠the|1 1 1 1
2|␠last␠Roman␠governor␠of|␠death|␠|␠of|␠of|1 1 1 1
3|␠Britain,␠the␠Roman|␠the|␠|,|␠of|1 1 1 1

### B8801 ␠the␠the's␠the␠first␠of␠of␠of␠the␠the␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠the|'s|␠the|2 2 2 2
2|␠last␠Roman␠governor␠of|␠first|␠of|␠of|␠of|2 2 2 2
3|␠Britain,␠the␠Roman|␠the|␠the|␠to|␠the|2 2 2 2

 cut ␠the␠'sus · urw␠invasionion · ␠the's␠␠the

### B8802 ␠the␠had␠a␠was␠built␠the␠a␠was␠built␠the␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠had|␠a|␠was|4 4 1 1
2|␠last␠Roman␠governor␠of|␠built|␠the|␠a|␠was|4 1 1 1
3|␠Britain,␠the␠Roman|␠built|␠the|␠a|␠was|4 4 1 1

 cut ␠the␠of␠was␠was · ␠established␠of␠made. · ␠The␠of␠was␠was

### C8801 ␠the␠the␠the␠the␠Roman␠the␠of␠and␠the␠it␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠the|␠the|␠the|2 1 1 1
2|␠last␠Roman␠governor␠of|␠Roman|␠the|␠of|␠and|1 1 1 1
3|␠Britain,␠the␠Roman|␠the|␠it|␠was|␠the|2 1 1 1

 offplan ␠the␠death␠was␠the · ␠capital␠of␠of␠ · ␠the␠The␠␠the

 swap ␠the␠the␠the␠the · ␠death␠the␠of␠and · ␠the␠it␠of␠the

 cut ␠the␠the␠the, · ␠he␠was␠of, · ␠he,,.

### C8802 ␠the␠hading,␠the␠wasers,␠and␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠had|ing|,|4 1 1 1
2|␠last␠Roman␠governor␠of|␠the|␠was|ers|,|4 1 1 1
3|␠Britain,␠the␠Roman|␠and|␠the|ers|,|4 4 1 1

 offplan ␠the␠conquesting, · ␠it␠was␠the, · ␠and␠the␠of,

 swap ␠the␠hading, · ␠the␠wasers, · ␠and␠theers,

 cut ␠theminging, · ␠theinging, · ␠andinging,

### D8801 ␠the␠defeat␠the␠was␠the␠the␠the␠was␠the␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠defeat|␠the|␠was|2 2 2 2
2|␠last␠Roman␠governor␠of|␠the|␠the|␠the|␠was|2 2 2 2
3|␠Britain,␠the␠Roman|␠the|␠the|,|␠the|2 2 2 2

 cut ␠theation,, · ␠the,,, · ␠and,,,

### D8802 ␠the␠wars␠the␠the␠Romans，␠built␠the␠most城市␠city␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠wars|␠the|␠the|4 1 1 1
2|␠last␠Roman␠governor␠of|␠Romans|，|␠built|␠the|1 1 1 1
3|␠Britain,␠the␠Roman|␠most|城市|␠city|␠city|1 1 1 1

 cut ␠the的ing, · ␠the␠was␠the␠be · ␠the␠city␠city␠be

### E8801 ␠the's征服's␠of␠was征服,␠the,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|'s|征服|'s|2 2 1 2
2|␠last␠Roman␠governor␠of|␠of|␠was|征服|,|2 2 1 2
3|␠Britain,␠the␠Roman|␠the|,|,|,|2 2 1 2

 offplan ␠the␠the's␠ · 1␠was␠he␠ · 1␠was␠he␠

 swap ␠the's征服's · ␠war's城's · 城␠was城's

 cut ␠the's國's · ␠invasion's國, · ␠the's國's

### E8802 ␠the␠his␠his␠conquest␠of␠he␠to␠be␠the␠He␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠death␠of␠the|␠the|␠his|␠his|␠conquest|4 1 1 1
2|␠last␠Roman␠governor␠of|␠of|␠he|␠to|␠be|4 4 4 1
3|␠Britain,␠the␠Roman|␠the|␠He|␠to|␠be|4 4 4 4

 offplan ␠the␠he's␠he · ␠was␠was␠to␠was · ␠to␠Rome␠to␠be

 swap ␠the␠his␠his␠conquest · ␠of␠he␠to␠be · ␠the␠he␠to␠be

 cut ␠the�oary · ␠period�␠theury · ␠became�␠theury

## 69 GUM_bio_moreau-34 

输入 From the late 1950s, after appearing in several successful 

原生 ␠films,␠the␠actress␠who␠starred␠in␠the␠film␠"The␠Big 

原文 ␠films,␠she␠began␠to␠work␠with␠the␠emerging␠generation␠of␠French

### A8801 ␠films␠and␠films␠films,␠and␠of␠films,␠and␠of␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠and|␠films|␠films|1 1 1 1
2|␠who␠starred␠in␠the|,|␠and|␠of|␠films|1 1 1 1
3|␠film␠"The␠Big|,|␠and|␠of|␠was|1 1 1 1

### A8802 ␠films␠films␠films␠of␠the,,␠of␠the␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|␠films|␠of|1 1 1 1
2|␠who␠starred␠in␠the|␠the|,|,|␠of|4 1 1 1
3|␠film␠"The␠Big|␠the|␠and|,|␠of|1 1 1 1

### B8801 ,␠films␠films␠films,,␠films␠the,␠had,␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|,|␠films|␠films|␠films|1 1 1 2
2|␠who␠starred␠in␠the|,|,|␠films|␠the|2 1 2 2
3|␠film␠"The␠Big|,|␠had|,|␠were|1 2 2 2

 cut ,␠stories␠films␠films · ,,␠haded · ,man␠was␠was

### B8802 ␠films␠films␠␠and␠␠the␠,␠and␠the␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|␠|␠and|1 1 1 1
2|␠who␠starred␠in␠the|␠|␠the|␠|,|4 4 1 1
3|␠film␠"The␠Big|␠and|␠the|␠a|␠was|4 4 1 1

 cut ␠films-based（␠games · ））,, · ␠he␠of␠was␠was

### C8801 ␠films␠films␠films␠and␠television␠the␠films␠and␠television␠film,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|␠films|␠and|1 1 1 1
2|␠who␠starred␠in␠the|␠television|␠the|␠films|␠and|1 1 1 1
3|␠film␠"The␠Big|␠television|␠film|,|␠and|1 1 1 1

 offplan ␠films␠films␠films␠films · ,␠the␠films␠as · ␠a␠were␠were␠a

 swap ␠films␠films␠films␠and · ␠television␠the␠films␠and · ␠television␠film,␠and

 cut ␠films␠films,, · ␠and,,, · ␠he,,,

### C8802 ␠films␠filmsings,␠the␠wereers,␠a␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|ings|,|4 1 1 1
2|␠who␠starred␠in␠the|␠the|␠were|ers|,|4 4 1 1
3|␠film␠"The␠Big|␠a|␠the|ers|,|4 4 1 1

 offplan ␠films␠films␠films␠films · ,␠theed, · ␠and␠theed,

 swap ␠films␠filmsings␠films · ,␠theed, · ␠a␠theed,

 cut ␠filmsageding, · ␠the␠wasing, · ␠and,ed,

### D8801 ␠films␠films,␠and␠in␠␠the␠the␠␠the,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|,|␠and|2 2 2 2
2|␠who␠starred␠in␠the|␠in|␠|␠the|␠the|2 2 2 2
3|␠film␠"The␠Big|␠|␠the|,|␠|2 2 2 2

 cut ␠filmsent,, · ␠and,,, · ␠and,,,

### D8802 ␠films␠films␠films␠films,，␠films␠films␠films，␠films␠films 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|␠films|␠films|1 1 1 1
2|␠who␠starred␠in␠the|,|，|␠films|␠films|1 1 1 1
3|␠film␠"The␠Big|␠films|，|␠films|␠films|1 1 1 1

 cut ␠filmss␠films, · ␠the␠and␠wasing · ␠to␠wasleding

### E8801 ␠films␠films␠films␠films,␠films,␠films,,,␠films 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|␠films|␠films|2 2 2 2
2|␠who␠starred␠in␠the|,|␠films|,|␠films|2 2 1 2
3|␠film␠"The␠Big|,|,|,|␠films|2 2 1 2

 offplan ␠films␠films␠films␠films · ,␠the,␠ · 1,,␠the

 swap ␠films␠films片␠films · ,,,, · ␠the,,␠was

 cut ␠filmsai家␠films · ,,␠the, · ,,␠the,

### E8802 ␠films␠films␠films␠films␠filmsShe␠to␠films␠films␠films␠to␠films 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠films,␠the␠actress|␠films|␠films|␠films|␠films|4 4 4 1
2|␠who␠starred␠in␠the|␠films|She|␠to|␠films|4 4 4 4
3|␠film␠"The␠Big|␠films|␠films|␠to|␠films|4 4 4 4

 offplan ␠films␠movies␠films␠films · ␠films␠his␠to␠films · ␠films␠films␠to␠films

 swap ␠films␠films␠films␠films · ␠films␠films␠to␠films · ␠films␠films␠to␠films

 cut ␠films�␠the␠movies · ␠wereerry␠to␠be · ␠a）␠to␠be

## 70 GUM_voyage_york-16 

输入 The official festivals are the Viking Festival, the Festival of Angels, Early Music, Late Music, Horse Racing (the "Ebor Race 

原生 "),␠and␠the␠Viking␠Festival␠of␠the␠Dead.␠The␠Viking␠Festival 

原文 ␠Meeting"),␠Multicultural␠Food␠and␠Arts,␠Chinese␠New␠Year,

### A8801 "),"),"),"),"),␠and␠of␠the␠"␠and␠of's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|"),|"),|"),|1 1 1 1
2|␠Festival␠of␠the␠Dead|"),|␠and|␠of|␠the|2 1 1 1
3|.␠The␠Viking␠Festival|␠"|␠and|␠of|'s|1 1 1 1

### A8802 "),␠and␠the␠the␠Viking␠Vikingly␠of␠the␠The␠the. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|␠and|␠the|␠the|1 1 1 1
2|␠Festival␠of␠the␠Dead|␠Viking|␠Viking|ly|␠of|3 1 1 1
3|.␠The␠Viking␠Festival|␠the|␠The|␠the|.|1 1 1 1

### B8801 "),␠the␠␠the␠"␠the␠Festival␠Festival,␠and␠Festival␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|␠the|␠|␠the|2 2 2 2
2|␠Festival␠of␠the␠Dead|␠"|␠the|␠Festival|␠Festival|2 2 1 2
3|.␠The␠Viking␠Festival|,|␠and|␠Festival|␠the|2 2 2 2

 cut "),␠␠Race"), · ␠and,␠(␠Festival · ␠of,),),

### B8802 "),),␠and␠is␠also.␠a␠is.1␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|),|␠and|␠is|1 1 1 1
2|␠Festival␠of␠the␠Dead|␠also|.|␠a|␠is|4 1 1 1
3|.␠The␠Viking␠Festival|.|1|␠a|␠is|4 1 1 1

 cut "),"),"),"), · "),␠of",␠( · ␠(␠of),.,

### C8801 "),),),␠and␠the␠Viking.␠the␠Viking␠of␠of␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|),|),|␠and|1 1 1 1
2|␠Festival␠of␠the␠Dead|␠the|␠Viking|.|␠the|1 1 1 1
3|.␠The␠Viking␠Festival|␠Viking|␠of|␠of|␠and|1 1 1 1

 offplan "),),),␠the · ␠Christmas␠Viking,, · ␠and␠the,,

 swap "),),),␠and · ␠the␠Viking.␠the · ␠Viking␠of␠of␠and

 cut "),"),"),), · "),EN,, · ),EN),,

### C8802 "),),"),),),␠and␠and,␠the),␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|),|"),|),|3 1 1 1
2|␠Festival␠of␠the␠Dead|),|␠and|␠and|,|4 1 1 1
3|.␠The␠Viking␠Festival|␠the|),|␠and|,|4 1 1 1

 offplan "),),),"), · ␠and␠the␠the, · ␠which␠The␠and,

 swap "),),"),), · ),␠and␠and, · ␠the),␠and,

 cut "),"),"),), · "),␠ofers, · ␠(,ing,

### D8801 "),),),␠the␠",,␠and␠the␠Festival,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|),|),|␠the|2 2 2 2
2|␠Festival␠of␠the␠Dead|␠"|,|,|␠and|2 2 2 2
3|.␠The␠Viking␠Festival|␠the|␠Festival|,|␠the|2 2 2 2

 cut "),"),")," · ␠and",",", · ",,",,

### D8802 "),␠is),,␠and␠the␠and,␠which␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|␠is|),|,|1 1 1 1
2|␠Festival␠of␠the␠Dead|␠and|␠the|␠and|,|1 1 1 1
3|.␠The␠Viking␠Festival|␠which|␠the|␠the|␠the|1 1 1 1

 cut "),"),"),), · ),",),i · ),,),,

### E8801 ,),␠Festival,␠and␠of␠Festival,␠the.↵↵␠Festival, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|,|),|␠Festival|,|2 2 1 2
2|␠Festival␠of␠the␠Dead|␠and|␠of|␠Festival|,|2 2 1 2
3|.␠The␠Viking␠Festival|␠the|.↵↵|␠Festival|,|2 2 1 2

 offplan ,␠Festival␠Festival␠ · 1),),␠ · ␠and␠Festival␠Festival␠

 swap ,),␠Festival␠ · 1,),, · ␠and␠Festival␠Festival,

 cut ,),國␠ · 族␠Festival國, · ␠and␠Festival國,

### E8802 "),held␠to),␠the␠Music␠to␠be␠celebratedJune␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|"),␠and␠the␠Viking|"),|held|␠to|),|1 1 4 1
2|␠Festival␠of␠the␠Dead|␠the|␠Music|␠to|␠be|1 1 1 1
3|.␠The␠Viking␠Festival|␠celebrated|June|␠to|␠be|4 4 4 4

 offplan "),The␠to), · ␠the␠Festival␠to␠Horse · ␠Racing)，␠to),

 swap "),held␠to), · ␠theJune␠to␠be · ␠theJune␠to␠be

 cut "),�␠the.), · ␠the,Thto␠Festival · ␠and,Th␠touur

## 71 GUM_academic_theropod-39 

输入 Ideally we would have increased tail mass and reduced pectoral 

原生 ␠fin␠size,␠but␠the␠data␠do␠not␠support␠this.␠The 

原文 ␠limb␠mass␠but,␠unfortunately,␠this␠is␠not␠experimentally␠feasible

### A8801 ␠mass␠mass␠of␠to␠achieve␠the␠of␠to␠increase␠and␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠mass|␠of|␠to|1 1 1 1
2|␠the␠data␠do␠not|␠achieve|␠the|␠of|␠to|1 1 1 1
3|␠support␠this.␠The|␠increase|␠and|␠of|␠to|1 1 1 1

### A8802 ␠mass␠mass␠mass␠we␠would␠but␠the␠of␠the␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠mass|␠mass|␠we|1 1 1 1
2|␠the␠data␠do␠not|␠would|␠but|␠the|␠of|1 1 1 1
3|␠support␠this.␠The|␠the|␠and|␠the|␠of|1 1 1 1

### B8801 ␠mass␠mass␠mass␠mass␠mass␠a␠mass␠mass␠mass,␠mass␠mass 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠mass|␠mass|␠mass|1 1 2 2
2|␠the␠data␠do␠not|␠mass|␠a|␠mass|␠mass|2 2 2 2
3|␠support␠this.␠The|␠mass|,|␠mass|␠mass|2 2 2 2

 cut ␠massness␠densityity · ,,␠ity · ,,␠ity

### B8802 ␠mass.␠mass␠to␠p.␠␠is␠the␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|.|␠mass|␠to|1 1 1 1
2|␠the␠data␠do␠not|␠p|.|␠|␠is|1 1 1 1
3|␠support␠this.␠The|␠the|␠a|␠a|␠is|4 4 1 1

 cut ␠mass␠mass.. · ␠We␠of␠is␠is · ␠not␠of␠and.

### C8801 ␠mass␠mass␠mass␠and␠p␠.␠the␠tail␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠mass|␠mass|␠and|1 1 1 1
2|␠the␠data␠do␠not|␠p|␠|.|␠the|1 1 1 1
3|␠support␠this.␠The|␠tail|␠the|␠of|␠the|1 1 1 1

 offplan ␠mass␠mass␠force␠mass · ..␠of. · ␠mass...

 swap ␠mass␠mass␠mass␠and · ␠p␠The.␠the · ␠p␠the.␠the

 cut ␠mass␠mass␠the. · ␠The.␠the. · ␠The...

### C8802 ␠mass␠size␠area,␠but␠the␠and,␠and␠and␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠size|␠area|,|1 1 1 1
2|␠the␠data␠do␠not|␠but|␠the|␠and|,|4 1 1 1
3|␠support␠this.␠The|␠and|␠and|␠and|,|4 1 1 1

 offplan ␠mass␠mass␠area, · ␠but␠the␠and, · ␠and␠the1,

 swap ␠mass␠size␠area, · ␠but␠the␠and, · ␠and␠and␠and,

 cut ␠mass␠sizeers, · ␠butsers, · ␠andsers,

### D8801 ␠mass␠mass,␠and␠the␠mass␠␠and␠p␠be.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠mass|,|␠and|4 2 2 2
2|␠the␠data␠do␠not|␠the|␠mass|␠|␠and|2 2 2 2
3|␠support␠this.␠The|␠p|␠be|.|␠and|2 2 2 2

 cut ␠massid,, · ␠and␠fish,, · ␠and,,,

### D8802 ␠mass␠by␠mass␠to␠have␠a␠mass␠The␠problem␠a␠was␠mass 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠by|␠mass|␠to|2 1 1 1
2|␠the␠data␠do␠not|␠have|␠a|␠mass|␠The|1 1 1 1
3|␠support␠this.␠The|␠problem|␠a|␠was|␠mass|1 1 1 1

 cut ␠fins␠mass␠the · ␠fish␠is␠fish␠be · ␠the␠with␠fish␠be

### E8801 ,␠mass␠mass,␠and␠mass␠mass␠mass,␠mass␠mass, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|,|␠mass|␠mass|,|2 2 1 2
2|␠the␠data␠do␠not|␠and|␠mass|␠mass|␠mass|2 2 1 2
3|␠support␠this.␠The|,|␠mass|␠mass|,|2 2 1 2

 offplan ,␠We␠Our, · ␠and␠and0␠ · 1␠mass0,

 swap ,␠mass␠mass, · ␠and␠mass␠mass␠mass · ,␠mass␠mass,

 cut ,␠mass體, · ␠and␠mass體, · ␠but␠and␠the,

### E8802 ␠mass␠mass␠to␠mass␠ratio␠the␠to␠be␠a，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠fin␠size,␠but|␠mass|␠mass|␠to|␠mass|1 4 1 1
2|␠the␠data␠do␠not|␠ratio|␠the|␠to|␠be|4 1 4 4
3|␠support␠this.␠The|␠a|，|␠to|␠be|4 4 4 4

 offplan ␠mass，␠to␠to · ␠the␠�␠to␠be · ␠the，␠to␠be

 swap ␠mass␠mass␠to␠mass · ␠ratio␠lower␠to␠be · ␠a，␠to␠be

 cut ␠mass�␠to␠mass · ␠by�␠to␠be · ␠aT␠to␠be

## 72 GUM_bio_holt-35 

输入 He also led the Owls with 67 runs scored 

原生 ␠and␠10␠wickets␠taken␠in␠the␠20 

原文 ␠and␠shared␠the␠team␠lead␠with␠11␠stolen␠bases.

### A8801 ␠and␠and␠of␠and␠␠and␠runs␠runs␠scored␠and␠scored␠scored 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|␠and|␠and|␠of|␠and|1 1 1 1
2|␠wickets␠taken␠in|␠|␠and|␠runs|␠runs|1 1 1 1
3|␠the␠20|␠scored|␠and|␠scored|␠scored|1 1 1 1

### A8802 ,␠and␠␠1␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|,|␠and|␠|␠|1 1 1 1
2|␠wickets␠taken␠in|1|␠|␠|␠|1 1 1 1
3|␠the␠20|1|␠|␠|␠|1 1 1 1

### B8801 ,␠the␠␠the␠␠␠␠the␠␠␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|,|␠the|␠|␠the|2 1 2 2
2|␠wickets␠taken␠in|␠|␠|␠|␠the|1 1 1 1
3|␠the␠20|␠|␠|␠|␠the|1 1 1 1

 cut ,ley␠scoreded · ␠ley␠scoreded · ␠ley␠ed

### B8802 ␠in␠␠␠in␠,␠␠11␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|␠in|␠|␠|␠in|4 1 1 1
2|␠wickets␠taken␠in|␠|,|␠|␠|1 1 1 1
3|␠the␠20|1|1|␠|␠|1 1 1 1

 cut ␠and␠of␠and. · ␠He␠of␠was␠was · ␠␠of␠and.

### C8801 ,␠␠in␠11␠␠10␠games␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|,|␠|␠in|␠|1 1 1 1
2|␠wickets␠taken␠in|1|1|␠|␠|1 1 1 1
3|␠the␠20|1|0|␠games|␠|4 1 1 1

 offplan ␠in␠␠the␠ · 1␠␠in␠ · 1␠␠␠

 swap ,␠␠␠ · 10␠␠ · 10␠␠

 cut ,␠␠the, · ␠␠␠. · ␠␠␠.

### C8802 ,␠theed,␠and␠and␠and,␠and␠theing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|,|␠the|ed|,|4 1 1 1
2|␠wickets␠taken␠in|␠and|␠and|␠and|,|4 4 1 1
3|␠the␠20|␠and|␠the|ing|,|4 1 1 1

 offplan ,␠theed, · ␠and␠and␠and, · ␠and␠the␠in,

 swap ,␠theed, · ␠and␠and␠and, · ␠and␠theing,

 cut ,␠anded, · ␠and␠anded, · ␠respectively␠againsting,

### D8801 ,␠the␠␠1␠the␠␠10␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|,|␠the|␠|␠|2 2 2 2
2|␠wickets␠taken␠in|1|␠the|␠|␠|2 2 2 2
3|␠the␠20|1|0|␠|␠|2 2 2 2

 cut ,␠the,␠ · 1␠the,, · ␠,,,

### D8802 ␠in␠the␠in␠1␠The␠match␠2␠The␠was␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|␠in|␠the|␠in|␠|1 1 1 1
2|␠wickets␠taken␠in|1|␠The|␠match|␠|1 1 1 1
3|␠the␠20|2|␠The|␠was|␠|1 1 1 1

 cut ␠in,␠the␠be · ejs␠with␠be · ejs’s␠be

### E8801 ,␠to以,␠and,,␠scored,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|,|␠to|以|,|2 2 1 2
2|␠wickets␠taken␠in|␠and|,|,|␠scored|2 2 1 2
3|␠the␠20|,|,|,|,|2 2 1 2

 offplan ,␠in,␠ · 1␠,␠ · ␠␠and,␠

 swap ␠in,以␠ · ␠,␠␠the · ␠␠of␠team,

 cut ,l成, · ␠th也␠scored · ␠l也␠

### E8802 ␠and␠his␠to␠over␠the␠scored␠to␠innings␠by␠total␠to␠innings 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠10|␠and|␠his|␠to|␠over|4 4 4 4
2|␠wickets␠taken␠in|␠the|␠scored|␠to|␠innings|4 4 4 4
3|␠the␠20|␠by|␠total|␠to|␠innings|1 4 4 4

 offplan ␠and他␠to␠over · take跑␠to␠his · ␠team，␠to.He

 swap ␠and␠his␠to␠over · ␠the3␠to␠his · ␠team␠defeat␠to␠teammates

 cut ␠and）␠to␠be · ␠the）␠to␠be · ␠the）␠to␠be

## 73 GUM_speech_remarks-32 

输入 The rate of unemployment and idle capacity has been cut, and our economy of the United States will shortly pass the $ 600 billion mark, for a 

原生 ␠second␠time␠in␠the␠last␠10␠years.␠The␠unemployment 

原文 ␠record␠rise--for␠a␠record␠rise␠in␠3␠years␠of

### A8801 ␠second␠time␠of␠time.␠we␠of␠the␠economy␠to␠of␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠second|␠time|␠of|␠time|1 1 1 1
2|␠last␠10|.|␠we|␠of|␠the|1 1 1 1
3|␠years.␠The␠unemployment|␠economy|␠to|␠of|␠will|1 1 1 1

### A8802 ␠time␠first␠the␠of␠the␠␠the␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠time|␠first|␠the|␠of|1 1 1 1
2|␠last␠10|␠the|␠|␠the|␠of|1 1 1 1
3|␠years.␠The␠unemployment|␠the|␠of|␠the|␠of|1 1 1 1

### B8801 ␠␠of␠␠period,,.␠the␠␠is␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠|␠of|␠|␠period|1 2 2 2
2|␠last␠10|,|,|.|␠the|2 1 2 2
3|␠years.␠The␠unemployment|␠|␠is|␠|␠the|1 1 1 2

 cut ␠man␠ed · ␠land.ed · ␠,␠saided

### B8802 ␠second␠of␠␠of␠.␠␠to..␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠second|␠of|␠|␠of|1 1 1 1
2|␠last␠10|␠|.|␠|␠to|4 1 1 1
3|␠years.␠The␠unemployment|.|.|␠to|␠to|4 1 1 1

 cut ␠second␠of.. · ␠The␠of␠(. · ␠)␠of␠is␠is

### C8801 ␠second␠of␠of␠and␠␠The.␠the.␠.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠second|␠of|␠of|␠and|1 1 1 1
2|␠last␠10|␠|␠The|.|␠the|1 1 1 1
3|␠years.␠The␠unemployment|.|␠|.|␠the|1 1 1 1

 offplan ␠second␠of␠of␠ · 2␠years␠␠ · 2␠␠␠

 swap ␠second␠of␠of␠the · ␠␠.␠ · ␠␠␠␠

 cut ␠second␠␠. · ␠␠␠. · ␠␠␠␠

### C8802 ␠time␠ofed,␠the␠the␠the,␠the␠will␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠time|␠of|ed|,|1 1 1 1
2|␠last␠10|␠the|␠the|␠the|,|4 1 1 1
3|␠years.␠The␠unemployment|␠the|␠will|␠the|,|4 1 1 1

 offplan ␠second.␠of, · ␠the.␠the, · ␠the,␠of,

 swap ␠time␠ofed, · ␠the␠theing, · ␠the␠the␠and,

 cut ␠timeillioning, · ␠and␠ofing, · ␠and,ing,

### D8801 ␠␠the,␠and␠the␠the,␠and,␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠|␠the|,|␠and|2 2 2 2
2|␠last␠10|␠the|␠the|,|␠and|2 2 2 2
3|␠years.␠The␠unemployment|,|␠the|,|␠and|2 2 2 2

 cut ␠␠the,. · ␠,,, · ␠,,,

### D8802 ␠second.␠of␠the␠United,␠of,␠of␠a␠capacity␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠second|.|␠of|␠the|1 1 1 1
2|␠last␠10|␠United|,|␠of|,|1 1 1 1
3|␠years.␠The␠unemployment|␠of|␠a|␠capacity|␠the|1 1 1 1

 cut ␠secondthe␠of␠be · ␠thein.␠be · ␠the␠the␠the.

### E8801 ␠.,␠of␠the.,,␠the,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠|.|,|␠of|2 2 2 2
2|␠last␠10|␠the|.|,|,|2 2 2 2
3|␠years.␠The␠unemployment|␠the|,|,|,|2 2 1 2

 offplan ␠␠the␠period␠of · ␠␠␠The␠ · 1␠␠␠

 swap ␠␠that., · ...␠to · ␠the␠of,,

 cut ␠.␠the, · ␠the.␠the, · .␠the國,

### E8802 ␠time0␠to␠unemployment␠the␠unemployment␠to␠be␠reduced␠below␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠second␠time␠in␠the|␠time|0|␠to|␠unemployment|4 4 1 1
2|␠last␠10|␠the|␠unemployment|␠to|␠be|4 4 4 4
3|␠years.␠The␠unemployment|␠reduced|␠below|␠to|␠be|4 4 4 4

 offplan ␠time␠�␠to…↵↵↵↵ · A␠�␠to␠be · ␠the↵↵↵␠to…↵↵↵↵

 swap ␠time0␠to␠unemployment · ␠the␠unemployment␠to␠unemployment · ␠the␠unemployment␠to␠unemployment

 cut ␠time�␠the␠economists · ␠believeould␠the␠economists · ␠beould␠to␠be

## 74 GUM_academic_theropod-12 

输入 The orientation of each limb element to the ground reaction force (GRF) indicates the relative contribution of axial and bending forces to 

原生 ␠the␠total␠force.␠The␠axial␠force␠is␠the␠force␠that␠acts 

原文 ␠external␠bone␠loading:␠a␠bone␠perpendicular␠to␠the␠GRF␠is

### A8801 ␠the␠the␠of's␠moment␠weight␠of␠moment␠of's␠of's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠the|␠of|'s|4 1 1 1
2|␠The␠axial␠force␠is|␠moment|␠weight|␠of|␠moment|1 1 1 1
3|␠the␠force␠that␠acts|␠of|'s|␠of|'s|1 1 1 1

### A8802 ␠the␠the␠the␠of␠the␠the.␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠the|␠the|␠of|4 1 1 1
2|␠The␠axial␠force␠is|␠the|␠the|.|␠of|1 1 1 1
3|␠the␠force␠that␠acts|␠the|␠of|␠the|␠of|1 1 1 1

### B8801 ␠the␠reaction.␠force,␠a␠(␠the␠force␠of␠force␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠reaction|.|␠force|1 1 2 1
2|␠The␠axial␠force␠is|,|␠a|␠(|␠the|2 2 2 2
3|␠the␠force␠that␠acts|␠force|␠of|␠force|␠the|1 1 2 2

 cut ␠the␠is␠momentsity · ␠(,␠(ity · ),)ity

### B8802 ␠the.␠the␠the␠moment␠The␠the␠is␠the␠the␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|.|␠the|␠the|4 1 1 1
2|␠The␠axial␠force␠is|␠moment|␠The|␠the|␠is|1 1 1 1
3|␠the␠force␠that␠acts|␠the|␠the|␠the|␠is|4 4 1 1

 cut ␠the␠force␠(. · ␠)␠of␠is. · ␠A␠of␠(.

### C8801 ␠the␠body␠the␠the␠body␠the.␠the␠body␠is␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠body|␠the|␠the|1 1 1 1
2|␠The␠axial␠force␠is|␠body|␠the|.|␠the|1 1 1 1
3|␠the␠force␠that␠acts|␠body|␠is|␠of|␠the|1 1 1 1

 offplan ␠the␠body␠the␠the · ␠body␠is␠is. · ␠A,.↵,

 swap ␠the␠body␠the␠the · ␠limb␠the.␠the · ␠body␠is␠of␠the

 cut ␠the␠the␠the. · ␠A␠axial␠the. · ␠B...

### C8802 ␠the␠moment␠the,␠and␠and␠and,␠respectively␠the␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠moment|␠the|,|1 1 1 1
2|␠The␠axial␠force␠is|␠and|␠and|␠and|,|4 1 1 1
3|␠the␠force␠that␠acts|␠respectively|␠the|␠the|,|4 1 1 1

 offplan ␠the␠moment␠the. · ␠A,␠the, · ␠B␠the␠and,

 swap ␠the␠moment␠the, · ␠and␠and., · ␠respectively␠theers,

 cut ␠theinging, · ␠andinging, · ␠andinging,

### D8801 ␠the␠body␠(␠the␠body).␠the␠the␠body␠the␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠body|␠(|␠the|2 4 2 2
2|␠The␠axial␠force␠is|␠body|).|␠the|␠the|2 2 2 2
3|␠the␠force␠that␠acts|␠body|␠the|␠the|␠is|2 2 2 2

 cut ␠the␠static␠(. · ␠.)). · ␠↵↵↵

### D8802 ␠the␠the.␠The␠force␠the␠of␠force␠is␠the␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠the|.|␠The|3 3 1 1
2|␠The␠axial␠force␠is|␠force|␠the|␠of|␠force|1 1 1 1
3|␠the␠force␠that␠acts|␠is|␠the|␠is|␠the|1 1 1 1

 cut ␠the..␠be · ␠thean␠forcean · ␠thethe␠the␠be

### E8801 ␠the.力␠force.␠of力␠is␠the␠to力␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|.|力|␠force|2 2 1 2
2|␠The␠axial␠force␠is|.|␠of|力|␠is|2 2 1 2
3|␠the␠force␠that␠acts|␠the|␠to|力|␠to|2 2 1 2

 offplan ␠the␠the's's · .␠toforce, · ␠and␠andis␠the

 swap ␠the.力␠force · .␠of力␠is · ␠the␠to力␠force

 cut ␠the's力's · ..力ance · ,␠is力,

### E8802 ␠the␠GR␠to␠force.1␠to1␠the␠axial␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠force.|␠the|␠GR|␠to|␠force|4 1 1 1
2|␠The␠axial␠force␠is|.|1|␠to|1|1 4 1 4
3|␠the␠force␠that␠acts|␠the|␠axial|␠to|␠be|4 4 4 4

 offplan ␠the␠load␠to␠force · ␠the1␠to␠of · ␠the␠The␠to␠force

 swap ␠the␠GR␠to␠force · ␠the␠the␠to␠be · ␠the␠lean␠to␠be

 cut ␠the␠leg␠to␠physics · ␠andF␠to␠physics · ␠andF␠to␠be

## 75 GUM_interview_ants-26 

输入 We had the ants in an observation nest, and I could 

原生 ␠see␠the␠ants␠in␠the␠nest.␠The␠ants␠were␠in␠a 

原文 ␠just␠look␠at␠them␠for␠hours,␠watching␠them␠go␠about.

### A8801 ␠see␠see␠of␠about␠␠ants␠of␠ants␠of␠and␠of␠ants 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠see|␠of|␠about|1 1 1 1
2|␠the␠nest.␠The|␠|␠ants|␠of|␠ants|1 1 1 1
3|␠ants␠were␠in␠a|␠of|␠and|␠of|␠ants|1 1 1 1

### A8802 ␠see␠see␠see␠them␠ants␠I␠the␠of␠the␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠see|␠see|␠them|3 1 1 1
2|␠the␠nest.␠The|␠ants|␠I|␠the|␠of|3 1 1 1
3|␠ants␠were␠in␠a|␠the|␠and|␠the|␠of|1 1 1 1

### B8801 ␠see␠see␠the␠see␠the␠of␠a␠the␠nest␠I␠the␠nest 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠see|␠the|␠see|2 2 2 2
2|␠the␠nest.␠The|␠the|␠of|␠a|␠the|2 2 2 2
3|␠ants␠were␠in␠a|␠nest|␠I|␠the|␠nest|2 2 2 2

 cut ␠not,␠the␠the · ␠ants,␠wased · ,,␠saided

### B8802 ␠see␠it␠a␠wasp␠a␠a␠wasp␠I␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠it|␠a|␠was|4 4 1 1
2|␠the␠nest.␠The|p|␠a|␠a|␠was|4 4 1 1
3|␠ants␠were␠in␠a|p|␠I|␠a|␠was|4 4 1 4

 cut ␠see␠ofの. · ␠I␠of␠is. · ␠␠of␠is.

### C8801 ␠see␠see␠them␠the␠ants␠it.␠and␠they␠I.␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠see|␠them|␠the|1 1 1 1
2|␠the␠nest.␠The|␠ants|␠it|.|␠and|1 1 1 1
3|␠ants␠were␠in␠a|␠they|␠I|.|␠I|2 1 1 1

 offplan ␠see␠see␠with␠the · ␠naked␠that.␠the · ␠ants␠was␠was␠the

 swap ␠see␠see␠them␠the · ␠ants␠it.␠and · ␠they␠I.␠I

 cut ␠see␠see␠the. · ␠ants.␠of. · ␠the...

### C8802 ␠see␠only␠them,␠and␠ining,␠and,ing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠only|␠them|,|4 4 4 1
2|␠the␠nest.␠The|␠and|␠in|ing|,|4 1 4 1
3|␠ants␠were␠in␠a|␠and|,|ing|,|4 4 4 1

 offplan ␠see␠the␠them, · ␠in␠Iing, · ␠and␠the␠the,

 swap ␠see␠the␠them, · ␠but␠hading, · ␠and,ing,

 cut ␠seeify␠them, · ␠and␠ofers, · ␠andsing,

### D8801 ␠see't␠I␠and␠the␠the,␠and␠the␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|'t|␠I|␠and|2 2 2 2
2|␠the␠nest.␠The|␠the|␠the|,|␠and|2 2 2 2
3|␠ants␠were␠in␠a|␠the|␠the|,|␠and|2 2 2 2

 cut ␠not␠the,, · ␠the␠the,. · ␠the␠the,,

### D8802 ␠not␠see␠them␠the␠whole.␠them␠I␠was␠a␠them␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠not|␠see|␠them|␠the|1 1 1 1
2|␠the␠nest.␠The|␠whole|.|␠them|␠I|1 1 1 1
3|␠ants␠were␠in␠a|␠was|␠a|␠them|␠the|1 1 1 1

 cut ␠not地␠them␠be · ␠able␠in␠them␠be · ␠able␠in␠them␠be

### E8801 ␠not␠the␠them,␠the␠to.,␠the␠to., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠not|␠the|␠them|,|2 2 1 2
2|␠the␠nest.␠The|␠the|␠to|.|,|2 2 1 2
3|␠ants␠were␠in␠a|␠the|␠to|.|,|2 2 1 2

 offplan ␠not␠see␠them␠ · 1␠in.␠ · 1␠the.␠

 swap ␠not␠see␠them, · ␠but␠was., · ␠can␠was.␠was

 cut ␠not␠the␠the, · ␠the␠was␠the, · ␠the␠was␠the,

### E8802 ␠see␠only␠to␠be␠a␠eyes␠to␠be␠aShe␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠see␠the␠ants␠in|␠see|␠only|␠to|␠be|4 4 4 4
2|␠the␠nest.␠The|␠a|␠eyes|␠to|␠be|4 4 4 4
3|␠ants␠were␠in␠a|␠a|She|␠to|␠be|4 4 4 4

 offplan ␠see她␠to␠be · ␠a，␠to␠be · ␠a，␠to␠be

 swap ␠see␠smell␠to␠be · ␠a␠ants␠to␠Be · es␠hadn␠to␠be

 cut ␠see�␠to␠be · ␠a）␠to␠be · ␠a）␠to␠be

## 76 GUM_speech_school-20 

输入 With a well mainstreamed ICT society, we are assured of better livelihoods of Ken 

原生 yan␠people.␠However,␠the␠ICT␠sector␠is␠still␠a␠small 

原文 yans␠attainable␠through␠the␠availability␠of␠accessible,␠efficient,

### A8801 yan␠people␠people␠and␠a␠the␠of␠of␠the␠people␠people␠people 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|␠people|␠people|␠and|1 1 1 1
2|,␠the␠ICT␠sector|␠a|␠the|␠of|␠of|1 1 1 1
3|␠is␠still␠a␠small|␠the|␠people|␠people|␠people|1 1 1 1

### A8802 yaners␠people␠of␠all␠and␠the␠of␠all␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|ers|␠people|␠of|1 1 1 1
2|,␠the␠ICT␠sector|␠all|␠and|␠the|␠of|1 1 1 1
3|␠is␠still␠a␠small|␠all|␠and|,|␠of|1 1 1 1

### B8801 y,.␠the,,␠and␠the␠world␠of.␠The 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|y|,|.|␠the|4 2 2 2
2|,␠the␠ICT␠sector|,|,|␠and|␠the|2 1 2 2
3|␠is␠still␠a␠small|␠world|␠of|.|␠The|1 2 2 2

 cut y,␠(ives · ,,␠and␠and · ,land.ions

### B8802 yan.␠people␠and␠a␠the␠a␠is␠a.␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|.|␠people|␠and|4 1 1 1
2|,␠the␠ICT␠sector|␠a|␠the|␠a|␠is|4 1 1 1
3|␠is␠still␠a␠small|␠a|.|␠a|␠is|4 1 1 1

 cut yan␠warriors␠and. · ␠But␠of␠is␠is · ␠not␠of␠and.

### C8801 yan␠people␠people␠and␠businesses␠access␠of␠and␠development␠The.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|␠people|␠people|␠and|3 1 1 1
2|,␠the␠ICT␠sector|␠businesses|␠access|␠of|␠and|1 1 1 1
3|␠is␠still␠a␠small|␠development|␠The|.|␠and|1 1 1 1

 offplan yan␠people␠families␠and · ␠businesses␠education.. · ␠However␠The,␠is

 swap yan␠people␠people␠and · ␠businesses␠access␠of␠and · ␠development␠The.␠and

 cut yanS␠people. · ␠TheS,, · ␠ICTSS,

### C8802 yan␠peopleers,␠and␠bettered,␠moreeded, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|␠people|ers|,|4 1 1 1
2|,␠the␠ICT␠sector|␠and|␠better|ed|,|4 1 1 1
3|␠is␠still␠a␠small|␠more|ed|ed|,|4 1 1 1

 offplan yan␠peopleers, · ␠and␠bettered, · ␠moreiered,

 swap yan␠peopleers, · ␠and␠bettered, · ␠more␠ofed,

 cut yansers, · ␠and␠ofing, · ␠and␠anding,

### D8801 y,␠the␠and␠the␠of,␠and,␠world,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|y|,|␠the|␠and|4 2 2 2
2|,␠the␠ICT␠sector|␠the|␠of|,|␠and|2 2 2 2
3|␠is␠still␠a␠small|,|␠world|,|␠and|2 2 2 2

 cut y␠and,, · ␠and␠the,, · ␠and,,,

### D8802 yan␠people␠people,␠and,␠and␠the␠ICT,␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|␠people|␠people|,|3 1 1 1
2|,␠the␠ICT␠sector|␠and|,|␠and|␠the|1 1 1 1
3|␠is␠still␠a␠small|␠ICT|,|␠of|,|1 1 1 1

 cut yans␠peoplei · .esityi · .s.i

### E8801 y,,,,,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|y|,|,|,|4 2 1 2
2|,␠the␠ICT␠sector|,|,|,|,|2 2 1 2
3|␠is␠still␠a␠small|␠and|,|,|,|2 2 1 2

 offplan y␠and␠members␠ · 2␠citizens., · ␠can␠is.␠the

 swap y,., · ␠can,,␠is · ␠the␠in,,

 cut yu們, · ␠andish國, · ␠andish国,

### E8802 yan␠citizens␠people␠citizens␠have␠ICT␠to␠be␠ableICT␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|yan␠people.␠However|yan|␠citizens|␠people|␠citizens|3 1 4 4
2|,␠the␠ICT␠sector|␠have|␠ICT|␠to|␠be|4 4 4 4
3|␠is␠still␠a␠small|␠able|ICT|␠to|␠be|4 4 4 4

 offplan yan␠people␠people␠people · ␠by␠ICT␠to␠be · ␠able，␠to␠be

 swap yan␠citizens␠people␠people · ␠by媒体␠to␠be · ␠able␠more␠to␠be

 cut yan�ing␠be · ␠it.She␠to␠be · ␠a␠�␠to␠be

## 77 GUM_bio_holt-62 

输入 On June 8, 2014, in order to allow X 

原生 inhua␠News␠Agency␠to␠report␠on␠the␠development␠of␠the␠" 

原文 ander␠Bogaerts␠to␠play␠3rd␠base,␠Holt

### A8801 inh␠to␠to␠to␠a␠his␠the␠to␠to␠to␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|␠to|␠to|1 1 1 1
2|␠to␠report␠on␠the|␠a|␠his|␠the|␠to|1 1 1 1
3|␠development␠of␠the␠"|␠to|␠to|␠of|␠to|1 1 1 1

### A8802 inh␠to␠to␠to␠participate␠to,␠to␠participate␠to,␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|␠to|␠to|1 1 1 1
2|␠to␠report␠on␠the|␠participate|␠to|,|␠to|1 1 1 1
3|␠development␠of␠the␠"|␠participate|␠to|,|␠to|1 1 1 1

### B8801 inh␠to␠to␠be␠a,␠to␠able,,␠to␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|␠to|␠be|1 1 1 2
2|␠to␠report␠on␠the|␠a|,|␠to|␠able|2 1 2 2
3|␠development␠of␠the␠"|,|,|␠to|␠his|1 2 2 2

 cut inh␠to␠to␠to · ␠the,␠toing · ,,␠toing

### B8802 inh␠to␠a␠to␠participate␠to␠to␠to␠to,␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|␠a|␠to|1 1 1 1
2|␠to␠report␠on␠the|␠participate|␠to|␠to|␠to|4 1 1 1
3|␠development␠of␠the␠"|␠to|,|␠a|␠to|4 1 1 1

 cut inh␠to␠to␠to · ␠the,,, · ␠to␠of␠to␠was

### C8801 inh␠to␠users␠to␠use␠use␠the␠the␠internet␠function␠function␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|␠users|␠to|1 1 1 1
2|␠to␠report␠on␠the|␠use|␠use|␠the|␠the|1 1 1 1
3|␠development␠of␠the␠"|␠internet|␠function|␠function|␠the|1 1 1 1

 offplan inh␠to␠to␠to · ␠the␠␠␠the · ␠government␠of,␠was

 swap inh␠to␠users␠to · ␠use␠use␠the␠the · ␠internet␠function␠function␠the

 cut inh␠to␠Company, · ␠a␠to␠Company, · ␠to␠to␠,

### C8802 inh␠toers,␠the0␠to,␠the␠to␠to, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|ers|,|3 1 1 1
2|␠to␠report␠on␠the|␠the|0|␠to|,|4 1 1 1
3|␠development␠of␠the␠"|␠the|␠to|␠to|,|4 4 4 1

 offplan inh␠toers␠to · ␠have␠out␠in␠the · ␠market,,,

 swap inh␠toers, · ␠the1␠to, · ␠and␠to␠the,

 cut inh␠toers, · ␠the␠toers, · ␠and,ed,

### D8801 inh␠Company␠to␠to␠the␠the␠to␠and␠to␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠Company|␠to|␠to|2 2 2 2
2|␠to␠report␠on␠the|␠the|␠the|␠to|␠and|2 2 2 2
3|␠development␠of␠the␠"|␠to|␠the|,|␠and|2 2 2 2

 cut inh␠Company␠to␠to · ␠the␠the,, · ␠the,,,

### D8802 inh，␠to␠to␠the，␠his,␠to␠to，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|，|␠to|␠to|1 1 1 1
2|␠to␠report␠on␠the|␠the|，|␠his|,|1 1 1 1
3|␠development␠of␠the␠"|␠to|␠to|，|,|1 1 1 1

 cut inhX␠tou · ␠toto␠thei · ␠businesst␠toi

### E8801 ,␠to␠to,␠to␠to,␠to,␠to,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|,|␠to|␠to|,|2 2 2 2
2|␠to␠report␠on␠the|␠to|␠to|,|␠to|2 2 1 2
3|␠development␠of␠the␠"|,|␠to|,|,|2 2 1 2

 offplan ,␠to␠to␠ · 2␠to,, · ␠X␠to,␠to

 swap ,␠to␠to, · ␠to␠to,␠to · ,␠to,,

 cut ,ai軍, · ␠to,國␠to · ,,␠the,

### E8802 inh␠to␠to␠students␠to␠he␠to␠be␠a他␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|inhua␠News␠Agency|inh|␠to|␠to|␠students|1 4 1 1
2|␠to␠report␠on␠the|␠to|␠he|␠to|␠be|4 4 4 4
3|␠development␠of␠the␠"|␠a|他|␠to|␠be|4 4 4 4

 offplan inh␠to␠to␠students · ␠to，␠to␠be · ␠a，␠to␠be

 swap inh␠to␠to␠students · ␠to␠Beijing␠to␠be · ␠a␠Beijing␠to␠be

 cut inh�␠to␠be · ␠a␠新␠to␠be · ␠a␠新␠to␠be

## 78 GUM_bio_moreau-27 

输入 Moreau ultimately lost interest in school at age 16, and after attending a performance 

原生 ␠school,␠he␠became␠a␠professional␠dancer.␠He␠was␠a␠member 

原文 ␠of␠Jean␠Anouilh's␠Antigone,␠found

### A8801 ␠school␠school␠school␠school␠school␠school␠school␠school␠school␠school␠school␠school 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠school|␠school|␠school|2 1 1 1
2|␠a␠professional␠dancer.|␠school|␠school|␠school|␠school|1 1 1 1
3|␠He␠was␠a␠member|␠school|␠school|␠school|␠school|1 1 1 1

### A8802 ␠school␠school␠school␠of␠the␠,␠he␠graduated␠was␠went␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠school|␠school|␠of|1 1 1 1
2|␠a␠professional␠dancer.|␠the|␠|,|␠he|1 1 1 1
3|␠He␠was␠a␠member|␠graduated|␠was|␠went|␠his|1 1 1 1

### B8801 ,␠was␠at␠he␠␠He␠to␠who␠␠he␠to␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|,|␠was|␠at|␠he|1 1 2 2
2|␠a␠professional␠dancer.|␠|␠He|␠to|␠who|1 2 2 2
3|␠He␠was␠a␠member|␠|␠he|␠to|␠he|2 2 2 2

 cut ,ie␠Universityive · ,,␠said␠school · ,,,␠he

### B8802 ␠school␠the␠a␠to␠learn␠he␠a␠he␠a.␠a␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠the|␠a|␠to|1 1 1 1
2|␠a␠professional␠dancer.|␠learn|␠he|␠a|␠he|4 4 1 1
3|␠He␠was␠a␠member|␠a|.|␠a|␠was|4 4 1 1

 cut ␠school␠of␠in␠in · ␠␠of,. · ␠He␠of␠was␠was

### C8801 ␠school␠of␠of␠and␠then␠school,␠he␠dropped␠age.␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠of|␠of|␠and|1 1 1 1
2|␠a␠professional␠dancer.|␠then|␠school|,|␠he|1 1 1 1
3|␠He␠was␠a␠member|␠dropped|␠age|.|␠he|1 1 1 1

 offplan ␠school␠in␠school␠the · ␠following,,␠he · ␠began␠to␠the.

 swap ␠school␠of␠of␠and · ␠then␠school,␠he · ␠graduated␠␠his␠he

 cut ␠schoolS,, · ␠he,,. · ␠and,,,

### C8802 ␠school␠he␠at,␠he␠heed,␠he␠heed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠he|␠at|,|1 1 1 1
2|␠a␠professional␠dancer.|␠he|␠he|ed|,|4 1 1 1
3|␠He␠was␠a␠member|␠he|␠he|ed|,|4 4 1 1

 offplan ␠school␠the␠of␠in · ␠,␠, · ␠he␠he␠he␠he

 swap ␠school␠he␠at, · ␠he␠he␠he, · ␠he␠heed,

 cut ␠school␠ating, · ␠he,ed, · ␠and,ing,

### D8801 ␠school␠school,␠for␠␠school,␠he␠was␠to␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠school|,|␠for|2 2 2 2
2|␠a␠professional␠dancer.|␠|␠school|,|␠he|2 2 2 2
3|␠He␠was␠a␠member|␠was|␠to|␠|␠and|2 2 2 2

 cut ␠school␠school␠school␠school · ,␠school,, · ␠and␠school,,

### D8802 ␠of␠the␠school␠at␠the␠in␠age␠age␠␠He␠school␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠of|␠the|␠school|␠at|1 3 1 1
2|␠a␠professional␠dancer.|␠the|␠in|␠age|␠age|4 1 1 1
3|␠He␠was␠a␠member|␠|␠He|␠school|␠|1 1 1 1

 cut ␠ofand␠school, · ␠hean␠was␠be · .toed␠be

### E8801 ␠school␠school剧,␠he␠was,␠was,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠school|剧|,|2 2 1 2
2|␠a␠professional␠dancer.|␠he|␠was|,|␠was|2 1 1 2
3|␠He␠was␠a␠member|,|,|,|,|2 2 1 2

 offplan ,␠school␠school␠ · 1␠was,␠ · 1␠,␠

 swap ␠school␠school学校, · ␠he␠was,␠was · ␠a.,,

 cut ,é軍, · ␠heéou␠was · ␠aé␠the,

### E8802 ␠school␠his␠to␠college␠by␠he␠to␠physics␠by␠He␠to␠physics 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠school,␠he␠became|␠school|␠his|␠to|␠college|4 4 4 1
2|␠a␠professional␠dancer.|␠by|␠he|␠to|␠physics|4 4 4 4
3|␠He␠was␠a␠member|␠by|␠He|␠to|␠physics|4 4 4 4

 offplan ␠by，␠to␠at · ␠the，␠to.He · ␠had她␠to.She

 swap ␠school␠his␠to␠college · ␠by␠he␠to␠physics · ␠by他␠to␠physics

 cut ␠school�␠to␠school · ␠he.Sheto␠be · ␠a.Sheto␠be

## 79 GUM_bio_moreau-44 

输入 Her accomplishments were the subject of the film Calling the Shots (19 

原生 99),␠which␠was␠nominated␠for␠the␠Academy␠Award␠for␠Best 

原文 88)␠by␠Janis␠Cole␠and␠Holly␠Dale.␠[

### A8801 99),)␠and␠and␠of␠of␠the␠and␠of's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|9|),|)|1 1 1 1
2|␠was␠nominated␠for␠the|␠and|␠and|␠of|␠of|2 1 1 1
3|␠Academy␠Award␠for␠Best|␠the|␠and|␠of|'s|1 1 1 1

### A8802 92␠␠of␠which␠␠the␠of␠the␠␠␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|2|␠|␠of|1 1 1 1
2|␠was␠nominated␠for␠the|␠which|␠|␠the|␠of|1 1 1 1
3|␠Academy␠Award␠for␠Best|␠the|␠|␠|␠of|1 1 1 1

### B8801 90␠␠the␠␠of␠film␠film,␠I␠␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|0|␠|␠the|2 1 2 2
2|␠was␠nominated␠for␠the|␠|␠of|␠film|␠film|1 1 2 1
3|␠Academy␠Award␠for␠Best|,|␠I|␠|␠who|1 2 2 2

 cut 9␠␠ed · .,␠ed · .,␠.),

### B8802 91␠190␠a1),1␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|1|␠|1|1 1 1 1
2|␠was␠nominated␠for␠the|9|0|␠a|1|1 1 1 1
3|␠Academy␠Award␠for␠Best|),|1|␠|␠and|1 1 1 1

 cut 9))) · ␠and␠of␠(␠( · ␠)␠of)␠(

### C8801 91␠The␠and␠the␠the,␠and␠the␠The,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|1|␠The|␠and|1 1 1 1
2|␠was␠nominated␠for␠the|␠the|␠the|,|␠and|1 1 1 1
3|␠Academy␠Award␠for␠Best|␠the|␠The|,|␠and|1 1 1 1

 offplan 90␠The␠ · 1␠it).␠ · ␠-␠␠␠

 swap 91␠The␠and · ␠the␠the,␠and · ␠the␠The,␠and

 cut 91), · ␠which␠the␠the. · ␠␠␠the.

### C8802 901,␠which␠and␠and,␠and␠the␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|0|1|,|3 1 1 1
2|␠was␠nominated␠for␠the|␠which|␠and|␠and|,|4 1 1 1
3|␠Academy␠Award␠for␠Best|␠and|␠the|␠and|,|4 4 1 1

 offplan 901, · ␠which␠a␠in), · ␠which␠a␠and,

 swap 901, · ␠which␠and␠and, · ␠and␠the␠and,

 cut 9),ing, · ␠and,ing, · ␠and,ing,

### D8801 91␠␠1␠),␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|1|␠|␠|2 2 2 2
2|␠was␠nominated␠for␠the|1|␠|),|␠|2 2 2 2
3|␠Academy␠Award␠for␠Best|1|␠|␠|␠|2 2 2 2

 cut 9),), · ␠and,␠(, · ␠)␠the␠(,

### D8802 93),1␠and␠a's,␠the␠in␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|3|),|1|1 1 1 1
2|␠was␠nominated␠for␠the|␠and|␠a|'s|,|1 1 1 1
3|␠Academy␠Award␠for␠Best|␠the|␠in|␠the|␠the|1 1 1 1

 cut 91),, · ␠the的␠theu · ␠was的ingu

### E8801 9␠1,␠which,,␠the␠film,,␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|␠|1|,|2 2 1 2
2|␠was␠nominated␠for␠the|␠which|,|,|␠the|2 2 1 2
3|␠Academy␠Award␠for␠Best|␠film|,|,|␠was|2 2 1 2

 offplan 9␠),␠ · 1␠were的␠which · ␠was␠was，␠film

 swap 9␠of1, · ␠which's1␠the · ␠first's1's

 cut 9.␠accomplishments, · ␠andor␠the␠the · ␠ai␠the,

### E8802 99␠to).↵↵Does␠was␠to␠was␠theReuters␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99),␠which|9|9|␠to|).↵↵|4 4 4 4
2|␠was␠nominated␠for␠the|Does|␠was|␠to|␠was|4 4 4 4
3|␠Academy␠Award␠for␠Best|␠the|Reuters|␠to|␠be|4 4 4 4

 offplan 99␠to␠filmed · ␠by他␠to).↵ · A他␠to␠himself

 swap 99␠to).↵↵ · Does␠was␠to␠be · ␠thecall␠to␠be

 cut 9）␠himachusetts · ␠byelow␠to␠be · ␠aelow␠to␠be

## 80 GUM_textbook_stats-45 

输入 Using the same procedure, we can see that the median of the upper half, or the third 

原生 ␠quartile,␠is␠1.5.␠The␠median␠of 

原文 ␠quartile␠(Q3)␠will␠be␠the␠middle␠value␠of

### A8801 ␠quart␠of␠of␠of␠the␠the␠of␠is␠␠the␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|␠of|␠of|␠of|1 1 1 1
2|␠1.5|␠the|␠the|␠of|␠is|1 1 1 1
3|.␠The␠median␠of|␠|␠the|␠of|␠of|1 1 1 1

### A8802 ␠quart,,␠of␠the␠the␠the␠of␠the␠of␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|,|,|␠of|1 1 1 1
2|␠1.5|␠the|␠the|␠the|␠of|1 1 1 1
3|.␠The␠median␠of|␠the|␠of|␠is|␠the|1 1 1 1

### B8801 ␠quart␠of,␠of␠the␠is's␠the␠␠is␠of␠value 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|␠of|,|␠of|1 2 2 2
2|␠1.5|␠the|␠is|'s|␠the|2 1 2 2
3|.␠The␠median␠of|␠|␠is|␠of|␠value|1 2 2 2

 cut ␠quart,␠number␠of · ␠the,␠(ions · ,,)ions

### B8802 ␠quart,␠the␠is␠the␠the␠the␠is␠the.␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|,|␠the|␠is|4 1 1 1
2|␠1.5|␠the|␠the|␠the|␠is|4 1 1 1
3|.␠The␠median␠of|␠the|.|␠the|␠is|4 1 1 1

 cut ␠quart,,, · ␠is␠is␠is␠is · ␠␠of..

### C8801 ␠quart␠of␠of␠is␠␠.␠5␠␠of␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|␠of|␠of|␠is|1 1 1 1
2|␠1.5|␠|␠|.|␠|1 1 1 1
3|.␠The␠median␠of|5|␠|␠of|␠|1 1 1 1

 offplan ␠quart,,, · ␠is␠is␠of␠the · ␠lower␠of␠␠the

 swap ␠quart␠of␠of␠is · ␠␠.␠ · 5␠␠of␠

 cut ␠quart,,, · ␠is␠of␠of, · ␠and...

### C8802 ␠quart,␠of,␠say␠ised,␠is␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|,|␠of|,|1 1 1 1
2|␠1.5|␠say|␠is|ed|,|4 1 1 1
3|.␠The␠median␠of|␠is|␠the|ed|,|4 4 4 1

 offplan ␠quart,,, · ␠is␠the␠of, · ␠and␠theing,

 swap ␠quart,␠of, · ␠the␠is␠the, · ␠the␠the␠of,

 cut ␠quart,,, · ␠is␠of␠the, · ␠and,ing,

### D8801 ␠quart,,␠is␠␠the␠␠is␠␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|,|,|␠is|2 2 2 2
2|␠1.5|␠|␠the|␠|␠is|2 2 2 2
3|.␠The␠median␠of|␠|␠the|␠|␠|2 2 2 2

 cut ,,,, · ␠or␠is,, · ␠,,,

### D8802 ␠quart␠of␠of␠the␠data␠is␠distribution,␠and␠the.␠The 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|␠of|␠of|␠the|1 1 1 1
2|␠1.5|␠data|␠is|␠distribution|,|1 1 1 1
3|.␠The␠median␠of|␠and|␠the|.|␠The|1 1 1 1

 cut ␠quartth␠of, · ␠the␠is␠thean · umber角␠ofan

### E8801 ␠quart,,,␠is␠is␠the,␠the␠of,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|,|,|,|2 2 1 2
2|␠1.5|␠is|␠is|␠the|,|2 2 1 2
3|.␠The␠median␠of|␠the|␠of|,|,|2 2 2 2

 offplan ␠quart␠is,, · ␠is,,, · ␠and␠the.,

 swap ␠quart␠of,, · ␠is␠is,, · ␠the␠of,,

 cut ␠quart␠is數, · ␠theě␠the, · ␠the␠is␠the,

### E8802 ␠quart␠median␠to␠be␠the�␠to␠be␠the�␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠quartile,␠is|␠quart|␠median|␠to|␠be|4 4 4 4
2|␠1.5|␠the|�|␠to|␠be|4 4 4 4
3|.␠The␠median␠of|␠the|�|␠to|␠be|4 4 4 4

 offplan ␠quart，␠to␠of · ␠the␠data␠to…↵↵↵↵ · A，␠to␠be

 swap ␠quart␠median␠to␠be · ␠the�␠to␠be · ␠thex␠to␠be

 cut ␠quartifth␠the␠be · ␠the）␠to␠be · ␠the）␠to␠be

## 81 GUM_academic_theropod-30 

输入 In addition, we reduced the total tail mass to 15% body mass 

原生 ,␠which␠is␠a␠significant␠reduction␠from␠the␠original␠25 

原文 ␠from␠the␠20%␠body␠mass␠used␠by␠Carrano

### A8801 ␠of␠and␠of␠to␠␠the␠of␠mass␠of␠body␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|␠of|␠and|␠of|␠to|1 1 1 1
2|␠significant␠reduction␠from␠the|␠|␠the|␠of|␠mass|1 1 1 1
3|␠original␠25|␠of|␠body|␠of|␠to|1 1 1 1

### A8802 ,␠and,␠of␠course␠course,␠we␠reduced␠we␠we␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|␠and|,|␠of|1 1 1 1
2|␠significant␠reduction␠from␠the|␠course|␠course|,|␠we|1 1 1 1
3|␠original␠25|␠reduced|␠we|␠we|␠of|1 1 1 1

### B8801 ,␠by␠␠by␠␠We␠␠mass,,␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|␠by|␠|␠by|2 1 2 1
2|␠significant␠reduction␠from␠the|␠|␠We|␠|␠mass|2 2 1 2
3|␠original␠25|,|,|␠|␠the|2 2 2 2

 cut ,,␠(␠mass · ␠of␠=␠), · ␠and,␠(ity

### B8802 ,1␠the␠to␠␠␠␠to␠␠the␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|1|␠the|␠to|1 1 1 1
2|␠significant␠reduction␠from␠the|␠|␠|␠|␠to|1 1 1 1
3|␠original␠25|␠|␠the|␠|␠to|1 1 1 1

 cut ,,␠(. · ␠␠ofのi · ))␠is.

### C8801 .␠␠of␠and␠␠.␠the.␠.␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|.|␠|␠of|␠and|1 1 1 1
2|␠significant␠reduction␠from␠the|␠|␠|.|␠the|1 1 1 1
3|␠original␠25|.|␠|.|␠|1 1 1 1

 offplan ,␠␠the␠ · 1␠mass␠mass␠ · 1␠␠mass␠

 swap .␠␠of␠and · ␠␠.␠the · .␠.␠and

 cut ..␠the. · ␠.␠the. · ␠...

### C8802 ,␠of␠by,␠0␠and,␠0␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|␠of|␠by|,|1 1 1 1
2|␠significant␠reduction␠from␠the|␠|0|␠and|,|4 1 1 1
3|␠original␠25|␠|0|␠and|,|4 1 1 1

 offplan ,␠by␠by, · ␠␠the␠, · ␠␠We␠of,

 swap ,␠of␠by, · ␠0␠and, · ␠0␠and,

 cut ,␠(ing, · ␠and,ing, · ␠and␠toing,

### D8801 ,␠the␠␠and␠the␠the␠␠␠and␠the␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|␠the|␠|␠and|2 2 2 2
2|␠significant␠reduction␠from␠the|␠the|␠the|␠|␠|2 2 2 2
3|␠original␠25|␠and|␠the|␠|␠and|2 2 2 2

 cut ,,,, · ␠and␠the,, · ␠and␠mass,,

### D8802 ,1␠of␠Theorem0␠mass␠mass.␠a.␠The 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|1|␠of|␠The|1 1 1 1
2|␠significant␠reduction␠from␠the|orem|0|␠mass|␠mass|1 1 1 1
3|␠original␠25|.|␠a|.|␠The|1 1 1 1

 cut ,␠to␠of␠the · ␠to␠massi · .to␠was␠be

### E8801 ,␠mass值,␠␠mass,␠mass,␠mass值, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|,|␠mass|值|,|2 2 1 2
2|␠significant␠reduction␠from␠the|␠|␠mass|,|␠mass|2 2 1 2
3|␠original␠25|,|␠mass|值|,|2 2 1 2

 offplan ,␠mass␠mass, · ␠and␠mass,␠and · ␠the␠mass,␠mass

 swap ,␠mass., · ␠and␠mass,␠mass · ,␠mass.,

 cut ,␠mass體, · ␠and␠mass體␠mass · ,,體,

### E8802 ␠by␠only␠to␠be␠able0␠to␠be␠a␠lower␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠is␠a|␠by|␠only|␠to|␠be|4 1 1 1
2|␠significant␠reduction␠from␠the|␠able|0|␠to|␠be|4 4 4 4
3|␠original␠25|␠a|␠lower|␠to|␠be|4 4 4 4

 offplan ␠by␠we␠to␠by · ␠the0␠to␠be · ␠the␠lower␠to␠be

 swap ␠fraction␠the␠to␠mass · ␠of␠only␠to␠be · ␠a␠less␠to␠be

 cut ␠by）␠to␠be · ␠a）␠to␠be · ␠a）␠to␠be

## 82 GUM_whow_quidditch-60 

输入 Another variation is where the referee places the snitch somewhere in 

原生 ␠the␠middle␠of␠the␠field,␠and␠the␠players␠are␠allowed␠to 

原文 ␠the␠field␠(in␠this␠case␠it's␠a␠small␠ball).

### A8801 ␠the␠the␠of␠that␠game␠and␠of's␠goal␠the␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|␠the|␠of|␠that|1 1 1 1
2|␠field,␠and␠the|␠game|␠and|␠of|'s|1 1 1 1
3|␠players␠are␠allowed␠to|␠goal|␠the|␠of|␠to|1 1 1 1

### A8802 ␠the␠the␠the␠of␠the␠the␠the␠of␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|␠the|␠the|␠of|3 1 1 1
2|␠field,␠and␠the|␠the|␠the|␠the|␠of|1 1 1 1
3|␠players␠are␠allowed␠to|␠the|␠the|␠the|␠of|1 1 1 1

### B8801 ␠the␠world␠the␠the␠sn,␠is␠the␠sn␠a␠distance␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|␠world|␠the|␠the|2 1 2 2
2|␠field,␠and␠the|␠sn|,|␠is|␠the|2 2 2 2
3|␠players␠are␠allowed␠to|␠sn|␠a|␠distance|␠the|2 2 2 2

 cut ␠the,␠(ory · ,,)ical · ,,␠(ical

### B8802 ␠the,␠a␠and␠b,␠a␠and␠b␠a␠a␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|,|␠a|␠and|1 1 1 1
2|␠field,␠and␠the|␠b|,|␠a|␠and|4 1 1 1
3|␠players␠are␠allowed␠to|␠b|␠a|␠a|␠and|4 1 1 1

 cut ␠the␠of␠and. · ␠The␠of␠is␠is · ␠the␠of..

### C8801 ␠the␠field␠the␠and␠the␠the␠the␠the␠sn␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|␠field|␠the|␠and|1 1 1 1
2|␠field,␠and␠the|␠the|␠the|␠the|␠the|1 1 1 1
3|␠players␠are␠allowed␠to|␠sn|␠the|␠of|␠the|1 1 1 1

 offplan ␠the␠field␠␠the · ␠sn␠the␠of␠the · ␠sn␠is␠is␠the

 swap ␠the␠field␠the␠and · ␠the␠the␠the␠the · ␠sn␠the␠the␠the

 cut ␠the␠the␠the. · ␠␠the␠of. · ␠␠the␠the.

### C8802 ␠the1ed,␠and␠theers,␠and␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|1|ed|,|4 1 1 1
2|␠field,␠and␠the|␠and|␠the|ers|,|4 1 1 1
3|␠players␠are␠allowed␠to|␠and|␠the|ers|,|4 4 1 1

 offplan ␠the␠field␠and, · ␠after␠bying, · ␠the␠the␠the,

 swap ␠the1ed, · ␠and␠the␠the, · ␠and␠theers,

 cut ␠theaing, · ␠andinging, · ␠andinging,

### D8801 ␠the␠field␠the␠and␠the␠the␠the␠the␠sn␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|␠field|␠the|␠and|2 2 2 2
2|␠field,␠and␠the|␠the|␠the|␠the|␠the|2 2 2 2
3|␠players␠are␠allowed␠to|␠sn|␠the|␠the|␠the|2 2 2 2

 cut ␠the␠the,, · ␠and␠field,, · ␠and␠the,,

### D8802 ␠the␠field␠space␠the␠sn␠only␠is␠the␠sn␠and␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|␠field|␠space|␠the|1 1 1 1
2|␠field,␠and␠the|␠sn|␠only|␠is|␠the|1 1 1 1
3|␠players␠are␠allowed␠to|␠sn|␠and|␠of|␠the|1 1 1 1

 cut ␠thethe␠the␠the · ␠gamethe␠is␠the · ␠gamethe␠gamei

### E8801 ␠the's场,␠and's观众,␠and␠then选手␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|'s|场|,|2 2 1 2
2|␠field,␠and␠the|␠and|'s|观众|,|2 2 1 2
3|␠players␠are␠allowed␠to|␠and|␠then|选手|␠the|2 2 1 2

 offplan ␠the␠that's, · ␠and␠the,, · ␠the␠is,,

 swap ␠the's场, · ␠and's观众, · ␠and␠is观众␠the

 cut ␠the's棋, · ␠and␠and棋, · ␠the␠and␠the,

### E8802 ␠the他␠to␠be␠the他␠to␠be␠the他␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠middle␠of␠the|␠the|他|␠to|␠be|4 4 1 4
2|␠field,␠and␠the|␠the|他|␠to|␠be|4 4 4 4
3|␠players␠are␠allowed␠to|␠the|他|␠to|␠be|4 4 4 4

 offplan ␠the␠stadium␠to␠be · ␠the捡␠to␠be · ␠the捡␠to␠be

 swap ␠the他␠to␠be · ␠the．␠to␠be · ␠the．␠to␠be

 cut ␠the␠�␠to␠be · ␠theefore␠to␠be · ␠the␠�␠to␠be

## 83 GUM_voyage_york-30 

输入 However, the last buses from the city centre leave at around 8 pm in the 

原生 ␠evening.␠␠Given␠the␠context:␠Why␠did␠the␠bus␠driver 

原文 ␠evenings␠and␠you␠are␠not␠allowed␠to␠leave␠your␠car␠in␠a

### A8801 ␠evening␠evening␠of␠evening.␠and␠of␠evening␠evening␠evening␠evening␠evening 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠evening|␠of|␠evening|1 1 1 1
2|␠the␠context:␠Why|.|␠and|␠of|␠evening|1 1 1 1
3|␠did␠the␠bus␠driver|␠evening|␠evening|␠evening|␠evening|1 1 1 1

### A8802 ␠evening␠evening␠the␠of␠the␠and,␠of␠the␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠evening|␠the|␠of|3 1 1 1
2|␠the␠context:␠Why|␠the|␠and|,|␠of|1 1 1 1
3|␠did␠the␠bus␠driver|␠the|␠and|␠the|␠of|1 1 1 1

### B8801 ␠evening␠the␠area␠evening␠is␠the␠␠be␠the␠a␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠the|␠area|␠evening|2 2 1 2
2|␠the␠context:␠Why|␠is|␠the|␠|␠be|2 2 2 2
3|␠did␠the␠bus␠driver|␠the|␠a|␠|␠the|2 2 2 2

 cut ␠eveningtown␠area␠area · ,,␠Streetown · ,,␠saidown

### B8802 ␠evening,␠(␠(␠)1␠the␠(␠))␠a␠( 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|,|␠(|␠(|1 1 1 1
2|␠the␠context:␠Why|␠)|1|␠the|␠(|1 1 1 1
3|␠did␠the␠bus␠driver|␠)|)|␠a|␠(|1 1 1 1

 cut ␠evening␠of区. · ␠What␠of␠is. · ␠is␠of␠is.

### C8801 ␠evening␠hour␠of␠and␠the␠The,␠the␠last␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠hour|␠of|␠and|1 1 1 1
2|␠the␠context:␠Why|␠the|␠The|,|␠the|1 1 1 1
3|␠did␠the␠bus␠driver|␠last|␠the|,|␠the|1 1 1 1

 offplan ␠evening.␠and␠the · ␠last␠are␠is␠the · ␠last␠bus.␠the

 swap ␠evening␠hour␠city␠and · ␠the␠city␠the␠the · ␠city␠city␠is␠the

 cut ␠evening␠city,. · ␠The.,. · ␠The...

### C8802 ␠eveningpming,␠and␠theing,␠and␠areers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|pm|ing|,|4 1 1 1
2|␠the␠context:␠Why|␠and|␠the|ing|,|4 4 4 1
3|␠did␠the␠bus␠driver|␠and|␠are|ers|,|4 1 4 1

 offplan ␠eveningpming, · .␠The␠and, · ␠which␠the␠the,

 swap ␠eveningpming, · ␠and␠theing, · ␠and␠areers,

 cut ␠evening␠citying, · ␠and␠ising, · ␠and,ing,

### D8801 ␠evening␠evening␠(␠and␠the␠the␠␠the␠␠the␠␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠evening|␠(|␠and|2 2 2 2
2|␠the␠context:␠Why|␠the|␠the|␠|␠the|2 2 2 2
3|␠did␠the␠bus␠driver|␠|␠the|␠|␠are|2 2 2 2

 cut ␠evening␠evening,, · ␠and␠the,, · ␠␠factory␠is,

### D8802 ␠evening␠city␠city,␠and,␠city,␠the,␠city␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠city|␠city|,|3 1 1 1
2|␠the␠context:␠Why|␠and|,|␠city|,|1 1 1 1
3|␠did␠the␠bus␠driver|␠the|,|␠city|␠the|1 1 1 1

 cut ␠eveningcity␠cityu · .city␠cityu · .↵↵␠cityu

### E8801 ␠evening␠city市区,␠and␠has巴士,␠␠to巴士, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|␠city|市区|,|2 2 1 2
2|␠the␠context:␠Why|␠and|␠has|巴士|,|2 2 1 2
3|␠did␠the␠bus␠driver|␠|␠to|巴士|,|2 2 1 2

 offplan ␠␠city␠month, · ␠and␠␠said␠ · 1␠to␠rides␠

 swap ␠evening␠city␠month, · ␠and␠city巴士␠ · 1␠leaves␠passengers␠

 cut ␠eveningash昌, · ␠andash昌␠ · 1ash␠the␠

### E8802 ␠eveningpm␠to␠eveningpm，␠to␠be␠the．␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠evening.␠␠Given|␠evening|pm|␠to|␠evening|4 1 4 4
2|␠the␠context:␠Why|pm|，|␠to|␠be|4 4 4 4
3|␠did␠the␠bus␠driver|␠the|．|␠to|␠be|4 4 4 4

 offplan ␠evening␠evening␠to␠hour · ␠by，␠to␠be · ␠the，␠to␠be

 swap ␠evening␠month␠to␠evening · ␠week␠night␠to␠be · ␠the0␠to␠be

 cut ␠evening�ited-city · -cent�␠to-city · -cent�o-city

## 84 GUM_whow_packing-27 

输入 Instead of writing "Silver Service - Fragile" you should write something that 

原生 ␠is␠more␠descriptive.␠For␠example,␠you␠could␠write␠"Silver 

原文 ␠makes␠it␠sound␠less␠theft␠inviting␠while␠showing␠the␠fragile␠nature␠of

### A8801 ␠reflects␠you␠the␠what␠you␠you␠you␠you␠you␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠reflects|␠you|␠the|␠what|1 1 1 1
2|␠For␠example,␠you|␠you|␠you|␠you|␠you|1 1 1 1
3|␠could␠write␠"Silver|␠you|␠you|␠you|␠you|1 1 1 1

### A8802 ␠is␠A␠you␠people␠who␠A␠you␠of␠the␠A␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|␠A|␠you|␠people|1 1 1 1
2|␠For␠example,␠you|␠who|␠A|␠you|␠of|1 1 1 1
3|␠could␠write␠"Silver|␠the|␠A|␠the|␠of|1 1 1 1

### B8801 ␠is␠a␠thees,␠a's␠sentence,␠is,␠sentence 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|␠a|␠the|es|2 2 2 2
2|␠For␠example,␠you|,|␠a|'s|␠sentence|2 2 2 2
3|␠could␠write␠"Silver|,|␠is|,|␠sentence|2 2 2 2

 cut ␠is␠is↵ions · ,,↵ions · ,,,ions

### B8802 ␠is␠is␠␠is␠a␠of␠␠the↵↵␠of␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|␠is|␠|␠is|1 1 1 1
2|␠For␠example,␠you|␠a|␠of|␠|␠the|4 1 1 1
3|␠could␠write␠"Silver|↵↵|␠of|␠|␠to|4 1 1 1

 cut ␠is␠of␠is␠is · ␠of␠of␠(␠( · ␠))␠).

### C8801 ␠is␠you.␠you␠should..␠you...␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|␠you|.|␠you|1 1 1 1
2|␠For␠example,␠you|␠should|.|.|␠you|1 1 1 1
3|␠could␠write␠"Silver|.|.|.|␠you|2 1 1 1

 offplan ␠is␠describe␠the␠a · ␠service␠you␠service␠the · ␠customer␠you.␠customer

 swap ␠is␠".␠you · .␠same.␠you · ...␠you

 cut ␠iss↵. · ␠↵.↵↵. · ␠.↵↵↵↵.

### C8802 ␠isbesers,␠likeaticallying,␠andinging, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|bes|ers|,|4 4 1 1
2|␠For␠example,␠you|␠like|atically|ing|,|4 1 1 1
3|␠could␠write␠"Silver|␠and|ing|ing|,|4 3 1 1

 offplan ␠is␠theers␠a · ␠good.er. · ␠↵↵.ing.

 swap ␠is␠theers, · ␠likeaticallyers, · ␠oringing,

 cut ␠ispss, · ␠likeings, · ␠andinging,

### D8801 ␠is␠the␠␠and␠␠of␠␠and␠␠␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|␠the|␠|␠and|2 2 2 2
2|␠For␠example,␠you|␠|␠of|␠|␠and|2 2 2 2
3|␠could␠write␠"Silver|␠|␠|␠|␠and|2 2 2 2

 cut ␠is␠the␠↵ · ␠␠of␠␠of · ␠.↵↵.

### D8802 ␠has␠more"s␠the␠title␠meaning"↵↵␠the␠title␠service␠service␠service 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠has|␠more|"s|␠the|1 1 1 1
2|␠For␠example,␠you|␠title|␠meaning|"↵↵|␠the|1 1 1 1
3|␠could␠write␠"Silver|␠title|␠service|␠service|␠service|1 1 1 1

 cut ␠is␠is↵↵␠be · ␠thethin↵↵␠be · ␠thethin↵↵␠be

### E8801 ␠is␠is服务␠says,.服务,服务,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠is|␠is|服务|␠says|2 2 2 2
2|␠For␠example,␠you|,|.|服务|,|2 2 2 2
3|␠could␠write␠"Silver|服务|,|,|,|2 2 1 2

 offplan ␠is␠is,, · ␠the␠is,␠ · ␠the␠is,,

 swap ␠is␠is服务␠says · ,.脆弱, · 。.,,

 cut ␠is␠has昌, · ␠the,昌, · ␠the,昌,

### E8802 ␠reflects你␠to␠be␠a你␠to␠be␠a␠you␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠more␠descriptive.|␠reflects|你|␠to|␠be|4 4 4 4
2|␠For␠example,␠you|␠a|你|␠to|␠be|4 4 4 4
3|␠could␠write␠"Silver|␠a|␠you|␠to|␠be|4 4 4 4

 offplan ␠reflects你␠to␠be · ␠a你␠to␠be · ␠a你␠to␠be

 swap ␠reflects␠you␠to␠be · ␠a�␠to␠be · ␠a你␠to␠be

 cut ␠reflects，␠to␠be · ␠a␠，␠to␠be · ␠a␠，␠to␠be

## 85 GUM_fiction_oversite-3 

输入 My sixteen-year-old daughter pulls up her T-shirt sleeve to show her bare arm 

原生 .␠She␠is␠a␠very␠good␠dancer␠and␠has␠a␠lot␠of 

原文 ,␠the␠skin␠summer␠brown␠and␠the␠muscle␠swelling␠slightly␠into␠smooth

### A8801 .␠and␠of␠she␠is␠her␠arm␠she␠is␠she␠the␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|.|␠and|␠of|␠she|1 1 1 1
2|␠very␠good␠dancer␠and|␠is|␠her|␠arm|␠she|1 1 1 1
3|␠has␠a␠lot␠of|␠is|␠she|␠the|␠she|1 1 1 1

### A8802 .␠she␠she␠she␠is␠she␠she␠her␠she␠she␠she␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|.|␠she|␠she|␠she|1 1 1 1
2|␠very␠good␠dancer␠and|␠is|␠she|␠she|␠her|1 1 1 1
3|␠has␠a␠lot␠of|␠she|␠she|␠she|␠she|1 1 1 1

### B8801 ,␠I.␠she␠is␠a␠to␠her...␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|,|␠I|.|␠she|2 2 2 2
2|␠very␠good␠dancer␠and|␠is|␠a|␠to|␠her|2 2 2 2
3|␠has␠a␠lot␠of|.|.|.|␠she|1 2 2 2

 cut ,␠is↵ing · ␠the,↵ing · ␠the,↵␠her

### B8802 .␠the␠a␠to␠the␠is␠a␠is↵↵␠a␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|.|␠the|␠a|␠to|4 4 1 1
2|␠very␠good␠dancer␠and|␠the|␠is|␠a|␠is|4 1 1 1
3|␠has␠a␠lot␠of|↵↵|␠a|␠a|␠is|4 4 1 1

 cut .... · ␠She␠of␠is␠is · ␠not␠of..

### C8801 .␠She.␠and.␠arm..␠She... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|.|␠She|.|␠and|1 1 1 1
2|␠very␠good␠dancer␠and|.|␠arm|.|.|1 1 1 1
3|␠has␠a␠lot␠of|␠She|.|.|.|1 1 1 1

 offplan .␠I␠the. · ␠I↵.␠a · .↵.↵

 swap .␠She.␠and · .␠arm.. · .␠She..

 cut ..␠the. · ␠.... · ␠....

### C8802 .␠Sheed,␠a␠sheed,␠is␠aed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|.|␠She|ed|,|4 4 1 1
2|␠very␠good␠dancer␠and|␠a|␠she|ed|,|4 4 4 1
3|␠has␠a␠lot␠of|␠is|␠a|ed|,|4 4 4 1

 offplan .␠Sheed. · ␠She␠She␠she. · ␠She␠She␠She.

 swap .␠Sheed, · ␠a␠sheed, · ␠is,ed,

 cut .eding, · ␠and,ing, · ␠and,ing,

### D8801 ,␠She␠␠and␠␠her␠␠1.␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|,|␠She|␠|␠and|2 2 2 2
2|␠very␠good␠dancer␠and|␠|␠her|␠|␠|2 2 2 2
3|␠has␠a␠lot␠of|1|.|␠|␠|2 2 2 2

 cut ,.␠. · ␠␠her␠, · ␠␠,,

### D8802 .␠the．␠I␠have.She␠her␠her.．．␠her 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|.|␠the|．|␠I|1 1 1 1
2|␠very␠good␠dancer␠and|␠have|.She|␠her|␠her|4 1 1 1
3|␠has␠a␠lot␠of|.|．|．|␠her|1 1 1 1

 cut .␠with．␠i · ．↵↵．． · ．↵↵．．

### E8801 ,␠to同学␠1␠is她,␠to's.␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|,|␠to|同学|␠|2 2 1 2
2|␠very␠good␠dancer␠and|1|␠is|她|,|2 2 1 2
3|␠has␠a␠lot␠of|␠to|'s|.|␠to|2 2 1 2

 offplan ,␠the衫␠ · 1␠she.␠ · 1␠her␠␠

 swap ,␠to同学, · ␠to␠is她, · ␠to␠is她␠to

 cut ,ka秋␠ · 2␠␠the␠ · ␠a␠她␠

### E8802 ␠to␠she␠to␠be␠a她␠to␠be␠a她␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠She␠is␠a|␠to|␠she|␠to|␠be|4 4 4 4
2|␠very␠good␠dancer␠and|␠a|她|␠to|␠be|4 4 4 4
3|␠has␠a␠lot␠of|␠a|她|␠to|␠be|4 4 4 4

 offplan ␠to␠She␠to.She · ␠saysShe␠to.She · ␠saysShe␠to.She

 swap ␠to，␠to␠be · ␠a她␠to␠be · ␠a她␠to␠be

 cut ␠to�␠to␠be · ␠a.She␠to␠be · ␠a.She␠to␠be

## 86 GUM_voyage_phoenix-46 

输入 Valley Metro #13 goes west to S 75th Ave 

原生 .␠and␠13th␠St.␠in␠the␠heart␠of 

原文 ␠along␠S␠Buckeye␠(via␠Greyhound␠depot)␠from␠Terminal

### A8801 ␠and␠and␠of␠to␠West␠the␠of␠Blvd.␠and␠of␠Valley 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|␠and|␠and|␠of|␠to|1 1 1 1
2|3th␠St.|␠West|␠the|␠of|␠Blvd|1 1 1 1
3|␠in␠the␠heart␠of|.|␠and|␠of|␠Valley|1 1 1 1

### A8802 ,␠and␠␠of␠the␠to␠to␠of␠the␠to␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|,|␠and|␠|␠of|1 1 1 1
2|3th␠St.|␠the|␠to|␠to|␠of|1 1 1 1
3|␠in␠the␠heart␠of|␠the|␠to|␠the|␠of|1 1 1 1

### B8801 ,␠the␠␠the␠␠␠␠the␠␠␠␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|,|␠the|␠|␠the|1 1 1 1
2|3th␠St.|␠|␠|␠|␠the|1 1 1 1
3|␠in␠the␠heart␠of|␠|␠|␠|␠be|1 1 2 2

 cut ,␠␠␠Avenue · ,␠␠␠Avenue · ,␠␠way

### B8802 .␠the␠␠to␠.␠␠to␠.␠␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|.|␠the|␠|␠to|1 1 1 1
2|3th␠St.|␠|.|␠|␠to|4 1 1 1
3|␠in␠the␠heart␠of|␠|.|␠|␠is|4 1 1 1

 cut .,↵↵. · ␠.␠of␠is␠is · ↵↵␠of↵↵.

### C8801 .␠␠␠␠␠␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|.|␠|␠|␠|1 1 1 1
2|3th␠St.|␠|␠|␠|␠|1 1 1 1
3|␠in␠the␠heart␠of|1|␠|␠|␠|2 1 1 1

 offplan .,␠␠ · 10␠␠ · 1␠␠␠

 swap .␠␠␠ · ␠␠␠␠ · 1␠␠␠

 cut .␠␠. · ␠␠␠. · ␠␠␠.

### C8802 ,␠and␠and,␠in␠to␠the,␠,␠S, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|,|␠and|␠and|,|1 1 1 1
2|3th␠St.|␠in|␠to|␠the|,|4 1 1 1
3|␠in␠the␠heart␠of|␠|,|␠S|,|4 1 1 1

 offplan .␠The␠and, · ␠then␠the␠the, · ␠then␠the␠the,

 swap ,␠and␠and, · ␠in␠to␠the, · ␠and,␠S,

 cut ,␠toing, · ␠andinging, · ␠andinging,

### D8801 ,␠the␠␠and␠then␠the␠␠␠and␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|,|␠the|␠|␠and|2 2 2 2
2|3th␠St.|␠then|␠the|␠|␠|2 2 2 2
3|␠in␠the␠heart␠of|␠and|␠the|␠|␠|2 2 2 2

 cut ,,␠, · ␠and␠the␠, · ␠and␠the␠,

### D8802 .␠the␠to␠to␠the␠east␠Avenue␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|.|␠the|␠to|␠to|1 1 1 1
2|3th␠St.|␠the|␠east|␠Avenue|␠the|4 1 1 1
3|␠in␠the␠heart␠of|␠|␠the|␠the|␠the|1 3 1 1

 cut .↵↵␠to↵↵ · S川␠Valley. · ␠川↵↵.

### E8801 ,,,,,,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|,|,|,|,|2 2 1 2
2|3th␠St.|,|,|,|,|2 2 1 2
3|␠in␠the␠heart␠of|␠and|,|,|,|2 2 1 2

 offplan ,,,␠ · 1␠,␠ · 1␠is,␠

 swap ,,路␠ · 1␠,, · 路␠路,

 cut ,.路, · ␠and.路, · ␠then.路,

### E8802 ␠to␠You␠to␠be␠a，␠to␠be␠a，␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠and␠1|␠to|␠You|␠to|␠be|4 4 1 1
2|3th␠St.|␠a|，|␠to|␠be|4 4 4 4
3|␠in␠the␠heart␠of|␠a|，|␠to|␠be|4 4 4 4

 offplan ␠and，␠to␠west · ␠to，␠to␠be · ␠a，␠to␠be

 swap ␠and␠You␠to␠be · ␠the␠you␠to␠be · ␠the你␠to␠be

 cut ␠and�␠toapolis · ␠Blvd␠Cityto␠be · ␠a）␠to␠be

## 87 GUM_speech_remarks-11 

输入 And I am glad to be here with Judge Hoffman and Senator 

原生 ␠Smith,␠and␠with␠the␠other␠members␠of␠the␠Senate␠Committee␠on 

原文 ␠Mahady␠who␠also␠run␠this␠fall␠in␠the␠State␠of␠Pennsylvania

### A8801 ␠Smith␠Smith␠of␠to␠discuss␠discuss␠the␠the␠issue␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|␠Smith|␠of|␠to|4 1 1 1
2|␠the␠other␠members␠of|␠discuss|␠discuss|␠the|␠the|1 1 1 1
3|␠the␠Senate␠Committee␠on|␠issue|␠of|␠of|␠of|1 1 1 1

### A8802 ␠Smith.,␠of␠course␠what␠the␠of␠the␠the␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|.|,|␠of|3 1 1 1
2|␠the␠other␠members␠of|␠course|␠what|␠the|␠of|1 1 1 1
3|␠the␠Senate␠Committee␠on|␠the|␠the|␠of|␠of|1 1 1 1

### B8801 ␠D␠to␠to␠discuss␠the␠the’s␠issues,␠I␠said␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠D|␠to|␠to|␠discuss|1 2 2 2
2|␠the␠other␠members␠of|␠the|␠the|’s|␠issues|2 1 2 2
3|␠the␠Senate␠Committee␠on|,|␠I|␠said|␠the|2 2 2 2

 cut ␠D,␠to␠to · ␠the,␠and␠the · ,land,␠of

### B8802 ␠Smith␠I␠to␠to␠discuss␠the␠a␠to␠a␠of␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|␠I|␠to|␠to|4 1 1 1
2|␠the␠other␠members␠of|␠discuss|␠the|␠a|␠to|4 1 1 1
3|␠the␠Senate␠Committee␠on|␠a|␠of|␠a|␠to|4 1 1 1

 cut ␠Smithog.. · ␠Can␠ofの␠is · ␠a的␠in␠in

### C8801 ␠Smith␠to␠I␠to␠discuss␠be␠the␠to␠the␠I␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|␠to|␠I|␠to|1 1 1 1
2|␠the␠other␠members␠of|␠discuss|␠be|␠the|␠to|1 1 1 1
3|␠the␠Senate␠Committee␠on|␠the|␠I|␠of|␠the|1 1 1 1

 offplan ␠Smith␠to␠I␠to · ␠discuss␠the␠the␠the · ␠issues␠of␠of.

 swap ␠Smith␠be␠I␠to · ␠discuss␠be␠the␠to · ␠the␠the␠of␠the

 cut ␠Smith.,. · ␠What␠I.. · ?↵␠I..

### C8802 ␠Smith␠toers,␠and␠theers,␠and␠theers, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|␠to|ers|,|4 4 4 1
2|␠the␠other␠members␠of|␠and|␠the|ers|,|4 4 1 1
3|␠the␠Senate␠Committee␠on|␠and|␠the|ers|,|4 4 1 1

 offplan ␠Smith␠to␠to, · ␠to␠I␠the, · ␠the␠of␠the,

 swap ␠Smith␠toers, · ␠and␠theers, · ␠and␠the␠to,

 cut ␠Smith,ers, · ␠and,ing, · ␠and,ing,

### D8801 ␠D␠to␠to␠to␠discuss␠world␠␠and␠to's.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠D|␠to|␠to|␠to|4 2 2 2
2|␠the␠other␠members␠of|␠discuss|␠world|␠|␠and|2 2 2 2
3|␠the␠Senate␠Committee␠on|␠to|'s|.|␠and|2 2 2 2

 cut ␠D,,, · ␠and,,, · ␠and,,,

### D8802 ␠Smith，␠to␠I␠can，的␠the,,，␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|，|␠to|␠I|1 1 1 1
2|␠the␠other␠members␠of|␠can|，|的|␠the|1 1 1 1
3|␠the␠Senate␠Committee␠on|,|,|，|␠to|1 1 1 1

 cut ␠Smithan.↵↵␠I · ␠haveI␠glad␠be · ␠witht␠the␠be

### E8801 ␠D␠to,,␠to␠to,␠the␠to␠to,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠D|␠to|,|,|1 2 1 2
2|␠the␠other␠members␠of|␠to|␠to|,|␠the|2 2 1 2
3|␠the␠Senate␠Committee␠on|␠to|␠to|,|,|2 2 1 2

 offplan ␠D␠to␠to␠to · ␠discuss␠the,␠the · ,'s,,

 swap ␠D␠to,, · ␠to␠to,␠the · ␠to␠to,,

 cut ␠Dey,, · ␠and.,, · ␠and.,,

### E8802 ␠Smith␠your␠to…↵↵↵↵Does我␠to␠be␠glad你␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Smith,␠and␠with|␠Smith|␠your|␠to|…↵↵↵↵|4 4 4 4
2|␠the␠other␠members␠of|Does|我|␠to|␠be|4 4 4 4
3|␠the␠Senate␠Committee␠on|␠glad|你|␠to|␠be|4 4 4 4

 offplan ␠Smith␠�␠to␠Be · ␠a．␠to␠be · ␠a．␠to␠be

 swap ␠Smith␠your␠to…↵↵↵↵ · Does在␠to␠be · ␠glad句␠to␠be

 cut ␠Smith�␠himachusetts · ␠Republicanouisourachusetts · ␠Republican州␠to␠be

## 88 GUM_bio_moreau-12 

输入 Jeanne Moreau (French pronunciation: [ʒan mɔʁo]; 23 January 192 

原生 7␠–␠27␠January␠2016) 

原文 8␠–␠31␠July␠2017)

### A8801 1␠-␠–)1␠January␠January)␠was␠was␠was␠French 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|1|␠-|␠–|)|1 1 1 1
2|7␠January␠2|1|␠January|␠January|)|1 1 1 1
3|016)|␠was|␠was|␠was|␠French|1 1 1 1

### A8802 7␠␠␠12␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|7|␠|␠|␠|1 1 1 1
2|7␠January␠2|1|2|␠|␠|1 1 1 1
3|016)|1|␠|␠|␠|1 1 1 1

### B8801 1,␠␠born␠␠␠␠in␠,␠␠Paris 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|1|,|␠|␠born|2 1 2 2
2|7␠January␠2|␠|␠|␠|␠in|2 2 2 2
3|016)|␠|,|␠|␠Paris|1 2 1 1

 cut 1␠␠é · ␠␠␠é · ␠␠␠é

### B8802 11␠141␠191␠1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|1|1|␠|1|1 1 1 1
2|7␠January␠2|4|1|␠|1|4 1 1 1
3|016)|9|1|␠|1|4 1 1 1

 cut 7on␠[é · ʁon]]; · ␠bornre␠(é

### C8801 501␠1␠␠January␠2␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|5|0|1|␠|1 1 1 1
2|7␠January␠2|1|␠|␠January|␠|1 1 1 1
3|016)|2|␠|␠|␠|2 1 1 1

 offplan 501␠ · 2␠␠␠ · 1␠␠␠

 swap 501␠ · 1␠␠January␠ · 2␠␠␠

 cut 5␠␠, · ␠␠␠on · ␠)),

### C8802 00␠,␠1ed,␠1␠, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|0|0|␠|,|3 1 1 1
2|7␠January␠2|␠|1|ed|,|4 1 1 1
3|016)|␠|1|␠|,|4 1 1 1

 offplan 00␠, · ␠␠in␠in, · ␠France␠French␠France,

 swap 00␠, · ␠1␠, · ␠0␠,

 cut 1␠ing, · ␠Paris)é, · ␠éé,

### D8801 1),␠1␠Saint,␠␠␠,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|1|)|,|␠|2 2 2 2
2|7␠January␠2|1|␠Saint|,|␠|2 2 2 2
3|016)|␠|␠|,|␠|2 2 2 2

 cut 1␠␠␠ · 1␠␠␠ · 1␠␠␠

### D8802 11␠␠11␠␠11␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|1|1|␠|␠|1 3 1 1
2|7␠January␠2|1|1|␠|␠|1 1 1 1
3|016)|1|1|␠|␠|1 1 1 1

 cut 11␠␠ · 11␠␠ · 1␠␠␠

### E8801 1␠1␠1␠1␠1␠1␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|1|␠|1|␠|2 2 1 2
2|7␠January␠2|1|␠|1|␠|2 1 1 2
3|016)|1|␠|1|␠|2 1 1 2

 offplan 1␠MoreJanuary␠ · 1␠␠January␠ · 1␠February␠

 swap 1;1, · 1␠1␠ · 1␠1␠

 cut 1é女␠ · 1é女␠ · 1é女␠

### E8802 70␠January␠January␠1␠to…)↵↵JeanJean␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7␠–␠2|7|0|␠January|␠January|4 1 4 1
2|7␠January␠2|␠|1|␠to|…)↵↵|4 4 4 4
3|016)|Jean|Jean|␠to|␠be|4 4 4 4

 offplan 70␠to␠January · ␠February␠to…)↵↵ · Born1␠to␠be

 swap 73␠January␠January · ␠1␠to␠July · ␠July␠July␠to␠July

 cut 7�␠French.be · auorde␠French␠be · aernee␠be

## 89 GUM_speech_remarks-26 

输入 And I am gratified to be able to report some progress 

原生 ␠on␠the␠project.␠The␠project␠is␠a␠collaboration␠between␠the␠University 

原文 ␠in␠the␠last␠33␠1/2␠months.

### A8801 ␠on␠on␠of␠on␠of␠the␠of’s␠of␠work␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠on|␠on|␠of|␠on|1 1 1 1
2|␠The␠project␠is␠a|␠of|␠the|␠of|’s|1 1 1 1
3|␠collaboration␠between␠the␠University|␠of|␠work|␠of|␠of|1 1 1 1

### A8802 ␠on␠(␠I␠of␠the␠the␠the␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠on|␠(|␠I|␠of|1 1 1 1
2|␠The␠project␠is␠a|␠the|␠the|␠the|␠of|1 1 1 1
3|␠collaboration␠between␠the␠University|␠the|␠of|␠the|␠of|1 1 1 1

### B8801 ␠in␠the␠on␠made␠in␠of␠of␠project,␠I␠The␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠in|␠the|␠on|␠made|2 2 2 2
2|␠The␠project␠is␠a|␠in|␠of|␠of|␠project|2 2 2 2
3|␠collaboration␠between␠the␠University|,|␠I|␠The|␠the|2 2 2 2

 cut ␠in␠on␠onions · ,,␠(ions · ,,)ions

### B8802 ␠on␠the␠the␠in␠the.␠a␠I..␠a␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠on|␠the|␠the|␠in|4 1 1 1
2|␠The␠project␠is␠a|␠the|.|␠a|␠I|1 1 1 1
3|␠collaboration␠between␠the␠University|.|.|␠a|␠I|4 1 1 1

 cut ␠on␠dataの. · ____␠of、␠is · 、、、↵↵

### C8801 .␠the␠on␠and␠off␠of␠of␠the␠project␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|.|␠the|␠on|␠and|1 1 1 1
2|␠The␠project␠is␠a|␠off|␠of|␠of|␠the|2 1 1 1
3|␠collaboration␠between␠the␠University|␠project|␠of|␠of|␠the|1 1 1 1

 offplan ␠on␠the␠on␠the · ␠way␠project␠of␠the · ␠Department␠of␠of␠I

 swap .␠the␠on␠and · ␠off␠have␠of␠the · ␠␠the␠of␠and

 cut .,,, · ␠I,,. · ␠I,,.

### C8802 ␠in␠theed,␠and␠theing,␠and␠theing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠in|␠the|ed|,|4 1 1 1
2|␠The␠project␠is␠a|␠and|␠the|ing|,|4 4 1 1
3|␠collaboration␠between␠the␠University|␠and|␠the|ing|,|4 4 1 1

 offplan ␠in␠theed, · ␠I␠haveing, · ␠in␠theed,

 swap ␠in␠theed, · ␠and␠theing, · ␠and␠theing,

 cut ␠ineded, · ␠and␠ofing, · ␠and␠ofing,

### D8801 ␠in␠the␠on␠in␠the␠the,␠and␠the,,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠in|␠the|␠on|␠in|2 2 2 2
2|␠The␠project␠is␠a|␠the|␠the|,|␠and|2 2 2 2
3|␠collaboration␠between␠the␠University|␠the|,|,|␠and|2 2 2 2

 cut ␠in␠on,, · ␠and,,, · ␠and,,,

### D8802 ␠in,␠in␠in␠the,␠research␠the,␠a␠of␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠in|,|␠in|␠in|1 1 1 1
2|␠The␠project␠is␠a|␠the|,|␠research|␠the|1 1 1 1
3|␠collaboration␠between␠the␠University|,|␠a|␠of|␠I|1 1 1 1

 cut ␠in的␠in␠I · ␠have的's␠be · ␠able␠ining␠be

### E8801 ␠in␠to,␠has␠been␠been,␠been,␠to,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠in|␠to|,|␠has|2 2 1 2
2|␠The␠project␠is␠a|␠been|␠been|,|␠been|2 2 1 2
3|␠collaboration␠between␠the␠University|,|␠to|,|,|2 2 1 2

 offplan ␠in␠to., · ␠I␠in,␠the · ,,,,

 swap ␠in␠to,␠has · ␠been␠been,␠been · ,␠to,,

 cut ␠inov文, · ␠,,␠the · ,,␠the,

### E8802 ␠on␠you␠to␠be␠ayou␠to␠be␠a␠your␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠the␠project.|␠on|␠you|␠to|␠be|4 4 4 4
2|␠The␠project␠is␠a|␠a|you|␠to|␠be|4 4 4 4
3|␠collaboration␠between␠the␠University|␠a|␠your|␠to|␠be|4 4 4 4

 offplan ␠on我␠to␠be · ␠able␠�␠to␠be · ␠able，␠to␠be

 swap ␠on␠you␠to␠be · ␠a你␠to␠be · ␠a␠you␠to␠be

 cut ␠onyou␠to␠be · ␠a␠�␠to␠be · ␠ayou␠to␠be

## 90 GUM_academic_theropod-32 

输入 Interestingly, the femur kinematics during walking in our control-weight group resembles 

原生 ␠that␠of␠the␠human␠femur.␠The␠femur␠is␠a 

原文 ␠the␠results␠reported␠in␠the␠experimental␠subjects␠of␠Carrano␠and␠B

### A8801 ␠those␠the␠of␠kinematics␠during␠during␠during␠walking␠walking␠walking␠walking 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠those|␠the|␠of|␠kin|2 1 1 1
2|␠femur.␠The|ematics|␠during|␠during|␠during|1 1 1 1
3|␠femur␠is␠a|␠walking|␠walking|␠walking|␠walking|1 1 1 1

### A8802 ␠that␠that␠that␠of␠humans␠,␠of␠which␠␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠that|␠that|␠that|␠of|3 1 1 1
2|␠femur.␠The|␠humans|␠|,|␠of|4 1 1 1
3|␠femur␠is␠a|␠which|␠|␠the|␠of|1 1 1 1

### B8801 ␠the␠a␠motion␠motion␠of␠of␠of␠of␠the..␠human 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠the|␠a|␠motion|␠motion|1 1 2 2
2|␠femur.␠The|␠of|␠of|␠of|␠of|2 1 1 1
3|␠femur␠is␠a|␠the|.|.|␠human|2 1 1 2

 cut ␠the␠and␠dynamicsical · ␠of,␠modelical · ,,␠modelical

### B8802 ␠that␠the␠the␠in␠our␠group␠a␠of␠the1␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠that|␠the|␠the|␠in|4 4 1 1
2|␠femur.␠The|␠our|␠group|␠a|␠of|4 1 1 1
3|␠femur␠is␠a|␠the|1|␠a|␠the|4 1 1 1

 cut ␠that␠ofの. · ␠A␠of␠(a · ␠of␠of␠is.

### C8801 ␠that␠human␠of␠and␠walking1.␠the␠fem␠kin␠of␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠that|␠human|␠of|␠and|1 1 1 1
2|␠femur.␠The|␠walking|1|.|␠the|1 1 1 1
3|␠femur␠is␠a|␠fem|␠kin|␠of|␠and|1 1 1 1

 offplan ␠that␠kin␠kin␠the · ␠walking1␠of. · ␠␠and␠subjects.

 swap ␠that␠human␠of␠and · ␠walking1.␠the · ␠fem␠kin␠of␠the

 cut ␠that␠the␠the. · ␠The.␠the. · ␠The.␠the.

### C8802 ␠that␠theers,␠and␠theing,␠and␠iners, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠that|␠the|ers|,|4 1 1 1
2|␠femur.␠The|␠and|␠the|ing|,|4 4 1 1
3|␠femur␠is␠a|␠and|␠in|ers|,|4 1 1 1

 offplan ␠that␠kin␠of␠kin · ematic␠theers, · ␠but␠the␠and,

 swap ␠the␠theers, · ␠and␠theing, · ␠andkiners,

 cut ␠theining, · ␠and␠walkinging, · ␠andaing,

### D8801 ␠the␠the␠the␠the␠kin␠kin␠kin␠of␠the␠in,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠the|␠the|␠the|␠the|2 2 2 2
2|␠femur.␠The|␠kin|␠kin|␠kin|␠of|2 2 2 2
3|␠femur␠is␠a|␠the|␠in|,|␠and|2 2 2 2

 cut ␠the␠the,, · ␠and␠kin,, · ␠ofus,,

### D8802 ␠the␠the␠kin␠the␠control␠of␠during␠in␠thewalking␠walking␠The 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠the|␠the|␠kin|␠the|1 1 1 1
2|␠femur.␠The|␠control|␠of|␠during|␠in|1 1 1 1
3|␠femur␠is␠a|␠the|walking|␠walking|␠The|3 1 1 1

 cut ␠the的␠kinc · odys␠kinc · ody␠kinodyc

### E8801 ␠the's的研究's␠kin␠of的研究␠kin,'s的研究, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠the|'s|的研究|'s|1 1 1 2
2|␠femur.␠The|␠kin|␠of|的研究|␠kin|2 2 1 2
3|␠femur␠is␠a|,|'s|的研究|,|2 2 1 2

 offplan ␠the's's␠and · ␠the's's's · ,␠of␠kin,

 swap ␠the's的研究's · ␠kin␠of发表␠kin · ematics's的研究,

 cut ␠the␠et義's · ,␠et義, · ␠and␠et義,

### E8802 ␠the␠knee's␠kinematics␠dynamics␠to␠during␠walkingwalking␠walking␠walking 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠of␠the␠human|␠the|␠knee|'s|␠kin|4 4 1 4
2|␠femur.␠The|ematics|␠dynamics|␠to|␠during|4 1 4 1
3|␠femur␠is␠a|␠walking|walking|␠walking|␠walking|4 4 4 4

 offplan ␠the膝␠to␠kin · ematics␠kin␠to␠motion · ␠model，␠to␠kin

 swap ␠the␠human␠to␠physics · ␠model␠kin␠to␠kin · ␠model，␠to␠be

 cut ␠the␠�␠to␠kin · ematics␠she␠to␠physics · ␠physics␠you␠to␠physics

## 91 GUM_whow_quidditch-61 

输入 The seeker has to find the snitch blindfolded, relying 

原生 ␠on␠their␠intuition␠and␠the␠clues␠provided.␠The␠snitch␠is 

原文 ␠only␠on␠the␠coach's␠instructions,␠while␠the␠game␠is␠still

### A8801 ␠on␠on␠of␠to␠three␠the␠of␠to␠three␠the␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠on|␠of|␠to|1 1 1 1
2|␠the␠clues␠provided.|␠three|␠the|␠of|␠to|1 1 1 1
3|␠The␠snitch␠is|␠three|␠the|␠of|␠to|1 1 1 1

### A8802 ␠on␠on␠the␠of␠the␠of␠the␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠on|␠the|␠of|1 1 1 1
2|␠the␠clues␠provided.|␠the|␠of|␠the|␠of|1 1 1 1
3|␠The␠snitch␠is|␠the|␠of|␠the|␠of|1 1 1 1

### B8801 ␠on␠the␠on␠on␠the␠of␠to␠knowledge␠of␠to␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠the|␠on|␠on|2 2 2 2
2|␠the␠clues␠provided.|␠the|␠of|␠to|␠knowledge|2 1 2 2
3|␠The␠snitch␠is|␠of|␠to|␠of|␠of|2 2 2 2

 cut ␠on␠on␠only · ␠the,,␠and · ␠the,.↵ed

### B8802 ␠on␠on␠a␠on␠a.␠a␠to␠find.␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠on|␠a|␠on|4 1 4 1
2|␠the␠clues␠provided.|␠a|.|␠a|␠to|4 1 1 1
3|␠The␠snitch␠is|␠find|.|␠a|␠to|4 1 1 1

 cut ␠on␠on␠and. · ␠-␠of␠and. · ␠-␠of␠and.

### C8801 ␠on␠on␠on␠on␠his␠the.␠the.␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠on|␠on|␠on|1 1 1 1
2|␠the␠clues␠provided.|␠his|␠the|.|␠the|1 1 1 1
3|␠The␠snitch␠is|.|␠the|.|␠the|1 1 1 1

 offplan ␠on␠only␠on␠on · -screen␠and␠to␠the · ␠side␠only␠to␠The

 swap ␠on␠on␠on␠on · ␠his␠ability.␠and · ␠the␠the.␠the

 cut ␠on␠on␠on. · ␠The.␠on. · ␠The.␠blind.

### C8802 ␠on␠on␠on␠on↵↵1ed,␠the,␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠on|␠on|␠on|4 1 1 1
2|␠the␠clues␠provided.|↵↵|1|ed|,|4 1 1 1
3|␠The␠snitch␠is|␠the|,|␠and|,|4 1 1 1

 offplan ␠on␠on␠on␠on · ␠on␠The␠and␠to · ␠on␠the␠to␠to

 swap ␠on␠on␠on␠on · ↵↵1ed, · ␠the,␠and,

 cut ␠oninging, · ␠and,ing, · ␠and,ing,

### D8801 ␠on␠the␠on␠on␠the␠and␠to␠and␠the␠the␠to␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠the|␠on|␠on|2 2 2 2
2|␠the␠clues␠provided.|␠the|␠and|␠to|␠and|2 2 2 2
3|␠The␠snitch␠is|␠the|␠the|␠to|␠and|2 2 2 2

 cut ␠on␠on,, · ␠and,,, · ␠and␠the,,

### D8802 ␠on␠the␠on␠on␠the␠to's␠the␠to␠The␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠the|␠on|␠on|1 1 1 1
2|␠the␠clues␠provided.|␠the|␠to|'s|␠the|1 1 1 1
3|␠The␠snitch␠is|␠to|␠The|␠of|␠to|1 1 1 1

 cut ␠on␠on␠on␠be · 's的'su · 'ssu'su

### E8801 ␠on␠on␠on␠on␠on␠to␠blind␠to␠the's., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠on|␠on|␠on|2 2 1 2
2|␠the␠clues␠provided.|␠on|␠to|␠blind|␠to|2 2 1 2
3|␠The␠snitch␠is|␠the|'s|.|,|2 2 1 2

 offplan ␠on␠on␠on↵ · A␠to's␠ · 1␠to␠to␠

 swap ␠on␠on␠on␠on · ␠on␠to␠blind␠to · ␠the␠to.,

 cut ␠onor師, · ␠theor師, · ␠andor師,

### E8802 ␠on␠he␠to␠be␠able␠able␠to␠be␠blind␠his␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠on␠their␠intuition␠and|␠on|␠he|␠to|␠be|4 4 4 4
2|␠the␠clues␠provided.|␠able|␠able|␠to|␠be|4 4 4 4
3|␠The␠snitch␠is|␠blind|␠his|␠to|␠be|4 4 4 4

 offplan ␠on他␠to␠on · ␠the他␠to␠be · ␠the。␠to␠be

 swap ␠on␠only␠to␠be · ␠able␠able␠to␠be · ␠blind␠you␠to␠be

 cut ␠on�␠to␠be · ␠a�␠to␠be · ␠ahim␠to␠be

## 92 GUM_textbook_stats-40 

输入 1, 1, 2, 2, 4, 6, 6.8, 7. 

原生 6,␠8.8,␠10.4 

原文 2,␠8,␠8.3,␠9

### A8801 6␠,，1␠的，1，␠， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|␠|,|，|2 1 1 1
2|.8,␠|1|␠|的|，|1 1 1 1
3|10.4|1|，|␠|，|1 1 1 1

### A8802 6␠,␠8␠␠␠8␠␠␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|␠|,|␠|3 1 1 1
2|.8,␠|8|␠|␠|␠|3 1 1 1
3|10.4|8|␠|␠|␠of|3 1 1 1

### B8801 6,␠␠the␠␠of␠number␠the␠␠is␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|,|␠|␠the|2 2 2 2
2|.8,␠|␠|␠of|␠number|␠the|2 2 2 2
3|10.4|␠|␠is|␠|␠the|2 2 2 2

 cut 6␠of␠ity · ,,␠ic · ,,␠ical

### B8802 6,␠20的22的，是是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|,|␠|2|1 1 1 1
2|.8,␠|0|的|2|2|1 1 1 1
3|10.4|的|，|是|是|1 1 1 1

 cut 6␠ofの. · ␠的の. · ␠的の.

### C8801 60,␠80,␠81.␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|0|,|␠|1 1 1 1
2|.8,␠|8|0|,|␠|4 1 1 1
3|10.4|8|1|.|␠|2 1 1 1

 offplan 60␠, · ␠␠␠␠ · 80␠␠

 swap 60,␠ · 80,␠ · 81,␠

 cut 61␠. · ␠␠␠. · ␠␠␠.

### C8802 6，0,␠0，,␠，，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|，|0|,|4 1 1 1
2|.8,␠|␠|0|，|,|4 1 1 1
3|10.4|␠|，|，|,|4 1 1 1

 offplan 6，,, · ,，,, · ，，,,

 swap 6，0, · ␠0，, · ␠，，,

 cut 6,ers, · ␠,ers, · ␠,ers,

### D8801 6,␠␠1,␠␠1,,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|,|␠|␠|2 2 2 2
2|.8,␠|1|,|␠|␠|2 2 2 2
3|10.4|1|,|,|␠|2 2 2 2

 cut 6,，, · ␠,,, · ␠,,,

### D8802 6，的␠1的的的的数是↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|，|的|␠|1 1 1 1
2|.8,␠|1|的|的|的|3 1 1 1
3|10.4|的|数|是|↵↵|1 1 1 1

 cut 6↵↵的. · ␠↵↵↵↵↵↵ · 1↵↵↵↵↵↵

### E8801 6␠is的,␠␠is的␠is␠the␠is的, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|␠is|的|,|2 2 1 2
2|.8,␠|␠|␠is|的|␠is|2 2 1 2
3|10.4|␠the|␠is|的|,|2 2 1 2

 offplan 6␠,␠ · 1␠，␠ · 1␠，␠

 swap 6␠的, · ␠,的の · ↵↵,的值

 cut 6↵數␠ · 1␠␠␠ · 1␠␠␠

### E8802 60到␠beijing的到␠beijing北京到␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6,␠8|6|0|到|␠be|4 4 4 4
2|.8,␠|ijing|的|到|␠be|4 4 1 1
3|10.4|ijing|北京|到|␠be|4 4 4 4

 offplan 60到.)↵↵↵↵ · ###：的↵↵↵↵ · ```：的的

 swap 60下列…↵↵↵↵ · Question0␠to␠be · ␠answered…↵↵↵↵␠to␠be

 cut 6）␠to␠be · ␠a）␠to␠be · ␠a）␠to␠be

## 93 GUM_textbook_stats-65 

输入 $33,000; $64,500; $28,000; $54,000; $72,000; $68, 

原生 000;␠$48,000; 

原文 500;␠$69,000;

### A8801 00␠of␠are␠the␠the␠of's␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|␠of|␠are|2 1 1 1
2|␠$48,|␠the|␠the|␠of|'s|1 1 1 1
3|000;|␠of|␠of|␠of|␠of|1 1 1 1

### A8802 0␠$␠$␠the␠average␠␠the␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|␠$|␠$|␠the|1 1 1 1
2|␠$48,|␠average|␠|␠the|␠of|1 1 1 1
3|000;|␠the|␠of|␠of|␠of|1 1 1 1

### B8801 00␠␠the␠␠of␠of␠price␠␠is␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|␠|␠the|2 1 1 1
2|␠$48,|␠|␠of|␠of|␠price|1 1 2 2
3|000;|␠|␠is|␠|␠the|2 2 2 2

 cut 0␠is␠Company␠of · 's,␠Company's · ,,␠Companyory

### B8802 0.␠00␠a.␠is␠the,␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|.|␠|0|1 1 1 1
2|␠$48,|0|␠a|.|␠is|1 1 1 1
3|000;|␠the|,|␠the|␠is|4 1 1 1

 cut 0␠ofの␠is · ␠the␠of␠(. · ␠The␠of␠is␠(

### C8801 00,␠$50.␠$50.␠$ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|,|␠$|1 1 1 1
2|␠$48,|5|0|.|␠$|4 1 1 1
3|000;|5|0|.|␠$|1 1 1 1

 offplan 00␠. · ␠What0␠the␠ · 1␠of␠of1

 swap 00,␠$ · 50.␠$ · 50.␠$

 cut 00␠. · ␠What␠␠the. · ␠␠of␠of.

### C8802 000,␠$0␠the,␠$0␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|0|,|4 1 1 1
2|␠$48,|␠$|0|␠the|,|4 1 1 1
3|000;|␠$|0|␠the|,|4 1 1 1

 offplan 00ed, · ␠$␠The␠the, · ␠$␠the␠average,

 swap 000, · ␠$0␠the, · ␠$0␠the,

 cut 0;␠the, · ␠$,␠the, · ␠$,,,

### D8801 00␠␠1␠the,␠20,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|␠|␠|2 2 2 2
2|␠$48,|1|␠the|,|␠|2 2 2 2
3|000;|2|0|,|␠|2 2 2 2

 cut 0;的␠ · 1值值␠ · 2;␠␠

### D8802 00,␠$5的␠$␠$5，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|,|␠$|1 1 1 1
2|␠$48,|5|的|␠$|␠$|1 1 1 1
3|000;|5|，|的|的|1 1 1 1

 cut 0↵↵的1 · 0度是↵↵ · ↵↵↵↵↵↵↵

### E8801 0,,,,↵↵,,,,↵↵,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|,|,|,|2 2 1 2
2|␠$48,|,↵↵|,|,|,|2 2 1 2
3|000;|,↵↵|,|,|,|2 2 1 2

 offplan 0,,␠$ · 7␠is,, · ␠$␠is,,

 swap 0,,, · ,↵↵,,, · ,↵↵,,,

 cut 0,業, · ␠,的␠the · ␠number␠業,

### E8802 00␠to␠be␠sorted：␠to␠be␠sorted␠sorted␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000;|0|0|␠to|␠be|4 4 4 4
2|␠$48,|␠sorted|：|␠to|␠be|4 4 4 4
3|000;|␠sorted|␠sorted|␠to|␠be|4 4 4 4

 offplan 00␠to…↵↵↵↵ · Question的␠to…↵↵↵↵ · What，␠to…↵↵↵↵

 swap 0。␠to…↵↵↵↵ · What有␠to␠be · 的you␠to␠be

 cut 0月␠to␠be · ␠the␠Company␠to␠be · ␠the␠�␠to␠be

## 94 GUM_interview_ants-51 

输入 We measured the ROS-concentration in the bodies of ants after they 

原生 ␠were␠exposed␠to␠a␠certain␠concentration␠of␠a␠chemical.␠The␠data 

原文 ␠ingested␠the␠food␠with␠the␠medicine␠using␠a␠spectrophot

### A8801 ␠were␠fed␠of␠food.␠and␠and␠and␠and␠was␠were␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠fed|␠of|␠food|1 1 1 1
2|␠certain␠concentration␠of␠a|.|␠and|␠and|␠and|1 1 1 1
3|␠chemical.␠The␠data|␠and|␠was|␠were|␠was|2 1 1 1

### A8802 ␠were␠were␠a␠of␠different␠and␠a␠of␠a␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠were|␠a|␠of|1 1 1 1
2|␠certain␠concentration␠of␠a|␠different|␠and|␠a|␠of|1 1 1 1
3|␠chemical.␠The␠data|␠a|␠and|␠the|␠of|1 1 1 1

### B8801 ␠have␠the␠a␠a␠␠for␠a␠injury.␠a.␠injury 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠have|␠the|␠a|␠a|2 2 2 2
2|␠certain␠concentration␠of␠a|␠|␠for|␠a|␠injury|2 2 2 2
3|␠chemical.␠The␠data|.|␠a|.|␠injury|2 2 2 2

 cut ␠have,␠ed · ,,,ed · ,,␠ed

### B8802 ␠were1␠a␠were␠fed␠of␠a␠and.␠of␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|1|␠a|␠were|4 1 1 1
2|␠certain␠concentration␠of␠a|␠fed|␠of|␠a|␠and|4 1 1 1
3|␠chemical.␠The␠data|.|␠of|␠a|␠of|4 1 1 1

 cut ␠were␠of␠was. · ␠␠of.. · ␠The␠ofの.

### C8801 ␠were␠ing␠a␠and␠food1␠of␠the␠␠The.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠ing|␠a|␠and|4 1 1 1
2|␠certain␠concentration␠of␠a|␠food|1|␠of|␠the|1 1 1 1
3|␠chemical.␠The␠data|␠|␠The|.|␠and|1 1 1 1

 offplan ␠were␠eaten␠a␠the · ␠same1␠by␠the · ␠following1␠of␠the

 swap ␠were␠ing␠a␠and · ␠food1␠of␠the · ␠ants␠The.␠and

 cut ␠wereED␠the. · ␠The.␠the. · ␠The...

### C8802 ␠were1ed,␠and␠anded,␠and␠theed, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|1|ed|,|4 1 1 1
2|␠certain␠concentration␠of␠a|␠and|␠and|ed|,|4 1 1 1
3|␠chemical.␠The␠data|␠and|␠the|ed|,|4 4 1 1

 offplan ␠were␠aed. · ␠The␠theed. · ␠The␠wased␠was

 swap ␠were1ed, · ␠and␠anded, · ␠and␠theed,

 cut ␠weremeded, · ␠andeded, · ␠andeded,

### D8801 ␠were␠a␠␠and␠a␠treated␠␠and␠compared␠for␠␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠a|␠|␠and|2 2 2 2
2|␠certain␠concentration␠of␠a|␠a|␠treated|␠|␠and|2 2 2 2
3|␠chemical.␠The␠data|␠compared|␠for|␠|␠and|2 2 2 2

 cut ␠were␠the.. · ␠The␠the.. · ␠The␠the..

### D8802 ␠were␠were␠the␠found␠in␠in␠of␠the␠laboratory1␠laboratory␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠were|␠the|␠found|3 1 1 1
2|␠certain␠concentration␠of␠a|␠in|␠in|␠of|␠the|1 1 1 1
3|␠chemical.␠The␠data|␠laboratory|1|␠laboratory|␠the|1 1 1 1

 cut ␠weresulated␠find · ␠thes␠the␠find · ␠thes␠concentration␠find

### E8801 ␠were␠exposure␠were,␠and␠to␠to␠to␠to␠to␠ants, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠exposure|␠were|,|2 2 1 2
2|␠certain␠concentration␠of␠a|␠and|␠to|␠to|␠to|2 2 2 2
3|␠chemical.␠The␠data|␠to|␠to|␠ants|,|2 2 1 2

 offplan ␠were␠were␠were␠ · 1␠for␠by␠ · 1␠for0␠

 swap ␠were␠exposure␠were, · ␠and␠to␠to␠to · ␠to␠to␠ants,

 cut ␠have1␠was, · ␠and.␠the, · ␠and␠was␠the,

### E8802 ␠were␠had␠to␠be␠fedBe␠to␠be␠fed␠food␠to␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠exposed␠to␠a|␠were|␠had|␠to|␠be|4 4 4 4
2|␠certain␠concentration␠of␠a|␠fed|Be|␠to|␠be|4 4 1 4
3|␠chemical.␠The␠data|␠fed|␠food|␠to|␠be|4 1 4 4

 offplan ␠were死亡␠had␠were · ␠been␠been␠to␠be · ␠fed．␠to␠be

 swap ␠were␠had␠to␠be · ␠fed，␠to␠be · ␠fed）␠to␠be

 cut ␠were）␠to␠be · ␠fed）␠to␠be · ␠fed）␠to␠be

## 95 GUM_voyage_york-23 

输入 From the south, the quickest route is probably to take the M1 northbound to junction 32, then the M18 eastbound to junction 2 

原生 0,␠then␠the␠M18␠westbound␠to␠junction␠ 

原文 ,␠the␠A1M␠northbound␠to␠junction␠44

### A8801 0␠and␠and␠to␠junction␠the␠junction␠exit␠␠to␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|0|␠and|␠and|␠to|1 1 1 1
2|␠M18␠west|␠junction|␠the|␠junction|␠exit|1 1 1 1
3|bound␠to␠junction␠|␠|␠to|␠of|␠to|1 1 1 1

### A8802 0␠and␠the␠of␠the␠␠␠1␠␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|0|␠and|␠the|␠of|1 1 1 1
2|␠M18␠west|␠the|␠|␠|␠|1 1 1 1
3|bound␠to␠junction␠|1|␠|␠the|␠of|1 1 1 1

### B8801 ,␠the␠(␠the␠M␠of)␠exit,,␠␠The 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|,|␠the|␠(|␠the|2 1 1 2
2|␠M18␠west|␠M|␠of|)|␠exit|2 1 1 2
3|bound␠to␠junction␠|,|,|␠|␠The|1 1 1 2

 cut ,,␠(en · ␠the,␠to␠to · ␠theton␠␠road

### B8802 0␠The␠the␠to␠the␠the␠the␠to␠the␠the␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|0|␠The|␠the|␠to|1 1 1 1
2|␠M18␠west|␠the|␠the|␠the|␠to|4 1 1 1
3|bound␠to␠junction␠|␠the|␠the|␠the|␠to|4 1 1 1

 cut 0,,. · ␠The␠of␠is␠is · ␠␠of␠(.

### C8801 00,␠and␠then␠the␠the␠the␠M␠road␠␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|0|0|,|␠and|1 1 1 1
2|␠M18␠west|␠then|␠the|␠the|␠the|1 1 1 1
3|bound␠to␠junction␠|␠M|␠road|␠|␠to|1 1 1 1

 offplan 0␠and␠The␠The · a␠The,␠The · ␠The␠and,␠then

 swap 00,␠and · ␠then␠the␠the␠the · ␠M␠road␠␠to

 cut ,.␠Street, · ␠then␠␠. · ␠␠␠son

### C8802 ,,␠and,␠from␠then␠the,␠the0␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|,|,|␠and|,|1 1 1 1
2|␠M18␠west|␠from|␠then|␠the|,|4 1 1 1
3|bound␠to␠junction␠|␠the|0|␠the|,|4 1 1 1

 offplan ,,,, · ␠and␠the␠to, · ␠then␠the␠junction,

 swap ,,␠and, · ␠from␠then␠the, · ␠the0␠the,

 cut ,,ing, · ␠and,ing, · ␠then␠toing,

### D8801 ,␠and␠(␠and␠the␠the␠␠the␠M␠road␠The␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|,|␠and|␠(|␠and|2 2 2 2
2|␠M18␠west|␠the|␠the|␠|␠the|2 2 2 2
3|bound␠to␠junction␠|␠M|␠road|␠The|␠the|2 2 2 2

 cut ,,,, · ␠and␠the,, · ␠to␠road,,

### D8802 03,␠The␠M␠exit␠exit␠to␠the␠the␠junction␠junction 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|0|3|,|␠The|1 1 1 1
2|␠M18␠west|␠M|␠exit|␠exit|␠to|3 1 1 1
3|bound␠to␠junction␠|␠the|␠the|␠junction|␠junction|3 1 1 1

 cut 0,,1 · 2,␠to1 · 0,.,

### E8801 ,,高速公路,␠and␠,,␠to␠to高速公路, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|,|,|高速公路|,|2 2 1 2
2|␠M18␠west|␠and|␠|,|,|2 2 1 2
3|bound␠to␠junction␠|␠to|␠to|高速公路|,|2 2 2 2

 offplan ,␠The␠highway␠ · 1␠␠route␠ · 2␠␠south␠

 swap ,,高速公路, · ␠and,,, · ,.高速公路,

 cut ,,昌, · ␠and,昌, · ␠to.昌,

### E8802 03␠to␠be␠on␠south␠to␠northbound，␠to␠road 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0,␠then␠the|0|3|␠to|␠be|1 1 1 1
2|␠M18␠west|␠on|␠south|␠to|␠north|4 1 1 1
3|bound␠to␠junction␠|bound|，|␠to|␠road|1 4 1 1

 offplan 0␠You␠to␠Be · ale␠You␠to␠be · ␠a␠You␠to␠be

 swap 03␠to␠be · ␠taken，␠to␠be · ␠takenyou␠to␠be

 cut 0you␠Junctionlle · ␠andouth␠tolle · ␠totown␠to␠be

## 97 train-s3776 

输入 由1延伸，1月1日稱為「小光棍節」，1月11日和11月1日稱為「中光棍節」，而11月 

原生 11日則稱為「大光棍節」 

原文 11日由於有4個1，所以被稱

### A8801 1稱稱稱為為為。1在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|稱|稱|稱|1 1 1 1
2|稱為「大|為|為|為|。|1 1 1 1
3|光棍節」|1|在|的|，|1 1 1 1

### A8802 11稱稱為大光光棍節節。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|1|稱|稱|1 1 1 1
2|稱為「大|為|大|光|光|1 1 1 1
3|光棍節」|棍|節|節|。|1 1 1 1

### B8801 1，節11␠11月␠節␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|，|節|1|2 2 2 2
2|稱為「大|1|␠|1|1|2 2 2 2
3|光棍節」|月|␠|節|␠|2 2 2 2

 cut 1␠稱en · 為的␠Dayen · 。。,en

### B8802 1111日，11月1稱稱 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|1|1|1|1 1 1 1
2|稱為「大|日|，|1|1|1 1 1 1
3|光棍節」|月|1|稱|稱|1 1 1 1

 cut 1節則は · 「節節a · 」」」」

### C8801 11節␠也則節␠11節␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|1|節|␠|1 1 1 1
2|稱為「大|也|則|節|␠|2 1 1 1
3|光棍節」|1|1|節|␠|2 1 1 1

 offplan 1則節1 · 1111 · 11為1

 swap 11節␠ · 也則節␠ · 11節␠

 cut 11節， · 則為␠Day， · 這，␠Day，

### C8802 1日1」稱，1時光，「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|日|1|」|1 1 1 1
2|稱為「大|稱|，|1|時|1 1 1 1
3|光棍節」|光|，|「|「|1 1 1 1

 offplan 1，12 · 月日節節 · 為，「2

 swap 1日11 · 月年1時 · 稱，1時

 cut 1，，un · 為，，n · un為，為

### D8801 10為為「節開為」為開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|0|為|為|2 3 2 3
2|稱為「大|「|節|開|為|3 2 2 3
3|光棍節」|」|為|開|為|3 3 3 3

 cut 1稱為為 · 「節節。 · 」」為」

### D8802 11節，則，稱，這是1「， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|1|節|，|4 1 1 1
2|稱為「大|則|，|稱|，|4 1 1 1
3|光棍節」|這是|1|「|，|4 1 1 1

 cut 1時節， · 稱陽稱i · 日節節。

### E8801 11則則稱稱稱稱為1為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|1|則|則|1 1 1 1
2|稱為「大|稱|稱|稱|稱|2 1 1 1
3|光棍節」|為|1|為|為|1 1 1 1

 offplan 1111 · 日111 · 111稱

 swap 11則則 · 稱稱稱稱 · 為␠為2

 cut 1日1稱 · 「␠光↵ · 1↵1為

### E8802 121為「「「「大」」節 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|11日則|1|2|1|為|4 4 4 4
2|稱為「大|「|「|「|「|4 4 4 4
3|光棍節」|大|」|」|節|4 4 4 4

 offplan 11為稱 · 為的的的 · 日節。。

 swap 121的 · 稱1「為 · 」」」」

 cut 1月e日 · 稱月eem · 日月e為

## 98 train-s239 

输入 在測試中，最初行駛時為95 km 

原生 /h，後續行駛時為105 

原文 /h，然後開始以5␠km/h的速度逐漸

### A8801 /h，的，車在車車相的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|，|的|，|1 1 1 1
2|行駛時|車|在|車|車|1 1 1 1
3|為105|相|的|的|的|1 1 1 1

### A8802 /h1後車輛1速度車輛1，車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|1|後|車|1 1 1 1
2|行駛時|輛|1|速度|車|1 1 1 1
3|為105|輛|1|，|車|1 1 1 1

### B8801 /h，車␠速度␠速度␠速度，的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|，|車|␠|2 2 2 2
2|行駛時|速度|␠|速度|␠|2 2 2 2
3|為105|速度|，|的|␠|2 2 2 2

 cut /h，車， · 車␠車， · 車,車,

### B8802 /h1車車，，速度速度為1將在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|1|車|車|1 1 1 1
2|行駛時|，|，|速度|速度|1 1 1 1
3|為105|為|1|將|在|1 1 1 1

 cut /h，，， · ，時（， · ，，時.

### C8801 /h，速度␠9␠。␠速度0車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|，|速度|␠|2 1 1 1
2|行駛時|9|␠|。|␠|2 1 1 1
3|為105|速度|0|車|␠|2 1 1 1

 offplan /h速度車速度 · ，車車， · 車車車，

 swap /h，速度␠ · 9␠。␠ · 速度0車␠

 cut /h，車， · 速度車車， · 速度速度車，

### C8802 /h，，速度為在器為1，速度速度 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|，|，|速度|1 1 1 1
2|行駛時|為|在|器|為|1 1 1 1
3|為105|1|，|速度|速度|1 1 1 1

 offplan /h，，速度 · 為為時測 · 速速度速度速度

 swap /h，，速度 · 為在時為 · 1km1速度

 cut /h，，， · ，，，， · ，，，,

### D8801 /h速度後為10開為1車開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|速度|後|為|4 3 4 3
2|行駛時|1|0|開|為|3 3 3 3
3|為105|1|車|開|為|3 3 3 3

 cut /h/h開為 · 1速度為， · 行速度為为

### D8802 /h1，，後，車速度為為為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|1|，|，|2 3 1 4
2|行駛時|後|，|車|速度|4 1 1 1
3|為105|為|為|為|，|2 2 1 2

 cut /h，，， · ，，，， · ，，，i

### E8801 /h速度，速度增加在車會加速	的時 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|速度|，|速度|2 1 1 1
2|行駛時|增加|在|車|會|4 1 1 1
3|為105|加速|	|的|時|2 1 1 1

 offplan /h，，速度 · 為1為速度 · 為00為

 swap /h速度，速度 · 增加以車會 · 計␠，速度

 cut /h␠車於 · 1␠（	 · 	␠車	

### E8802 /h1，，車以速度的為11加速 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|/h，後續|/h|1|，|，|4 4 4 4
2|行駛時|車|以|速度|的|4 4 4 4
3|為105|為|1|1|加速|3 4 4 4

 offplan /h1，， · 車在速度的 · 增加下下時

 swap /h1，， · 然後在速度速度 · 為提高␠1

 cut /h�␠a · ，�的車 · 增加�速度速度

## 99 train-s959 

输入 茶館提供50種茶葉，當中的重點推介是香港四大名 

原生 茶，包括（）和（）。↵龍井∣ 

原文 茶（鳳凰茶、蒙山茶、擔竿

### A8801 茶茶茶，其中茶茶，是茶茶是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|茶|，|1 1 1 1
2|）和（）|其中|茶|茶|，|1 1 1 1
3|。↵龍井∣|是|茶|茶|是|1 1 1 1

### A8802 茶茶茶是什麼（，茶葉的茶茶 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|茶|是|1 1 1 1
2|）和（）|什麼|（|，|茶|1 1 1 1
3|。↵龍井∣|葉|的|茶|茶|1 1 1 1

### B8801 茶茶茶2、0、␠、␠茶␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|茶|2|2 2 2 2
2|）和（）|、|0|、|␠|2 2 2 2
3|。↵龍井∣|、|␠|茶|␠|2 2 2 2

 cut 茶,茶a · 、,,, · 。,茶,

### B8802 茶茶茶茶，，龍，，，龍， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|茶|茶|1 1 1 1
2|）和（）|，|，|龍|，|1 1 1 1
3|。↵龍井∣|，|，|龍|，|1 1 1 1

 cut 茶茶茶、 · 龍茶茶、 · 龍茶茶茶

### C8801 茶茶茶␠、␠�。␠、␠�茶␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|茶|␠|2 2 2 1
2|）和（）|、|␠�|。|␠|2 2 2 1
3|。↵龍井∣|、|␠�|茶|␠|2 1 2 1

 offplan 茶茶茶茶 · ，的。␠ · 這、茶␠

 swap 茶茶茶␠ · 、␠�。␠ · 、␠�茶␠

 cut 茶茶茶， · 其中茶茶, · 是茶茶,

### C8802 茶，的茶葉，，茶葉，1茶 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|，|的|茶|1 1 1 1
2|）和（）|葉|，|，|茶|1 1 1 1
3|。↵龍井∣|葉|，|1|茶|1 1 1 1

 offplan 茶，的茶 · 葉，，茶 · 葉，1茶

 swap 茶，的茶 · 葉，，茶 · 葉，的茶

 cut 茶，茶茶 · 館，的茶 · 葉，，茶

### D8801 茶茶開為茶茶茶為____茶為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|開|為|3 3 3 3
2|）和（）|茶|茶|茶|為|3 2 2 3
3|。↵龍井∣|____|茶|為|為|3 3 3 3

 cut 茶茶開an · 、茶開a · 、、開、

### D8802 茶，，，，，，，，，。↵↵茶 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|，|，|，|1 1 1 1
2|）和（）|，|，|，|，|4 1 1 1
3|。↵龍井∣|，|，|。↵↵|茶|4 1 1 1

 cut 茶茶茶u · 龍，uu · 龍，，u

### E8801 茶茶茶茶，，的茶葉，，茶 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|茶|茶|茶|4 1 1 1
2|）和（）|，|，|的|茶|2 1 1 1
3|。↵龍井∣|葉|，|，|茶|2 1 1 1

 offplan 茶茶茶茶 · 、茶的茶 · 、，，茶

 swap 茶茶茶茶 · ，，的茶 · 葉，，茶

 cut 茶↵茶茶 · 館␠�堂↵ · 香港␠�茶茶

### E8802 茶的的的茶�茶，其中�，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|茶，包括（|茶|的|的|的|3 4 4 4
2|）和（）|茶|�|茶|，|3 4 4 4
3|。↵龍井∣|其中|�|，|的|4 4 4 4

 offplan 茶的的的 · 種龍，龍 · 井的的，

 swap 茶的的的 · 茶茶茶， · 其中的茶的

 cut 茶�aa · ，�aa · 茶�a茶

## 100 train-s1029 

输入 有些出版社及零售書本的書店亦以「 

原生 書店」為名稱，但「書店」 

原文 書房」為名，例如日本的竹書房

### A8801 書」」」為「」名」」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|」|1 1 1 1
2|名稱，但|為|「|」|名|1 1 1 1
3|「書店」|」|」|」|」|1 1 1 1

### A8802 書」」書名、，「書」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|書|1 1 1 1
2|名稱，但|名|、|，|「|1 1 1 1
3|「書店」|書|」|」|」|1 1 1 1

### B8801 書␠」2字0␠␠本0的2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|␠|」|2|2 2 2 2
2|名稱，但|字|0|␠|␠|2 2 2 2
3|「書店」|本|0|的|2|2 2 2 2

 cut 書␠」」 · 為␠␠␠ · 本␠␠␠

### B8802 書」」」為、作為形式，，來來 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|」|1 1 1 1
2|名稱，但|為|、|作為|形式|1 1 1 1
3|「書店」|，|，|來|來|1 1 1 1

 cut 書書」」 · 、「書」」 · 、「書」」

### C8801 書」」␠作為␠␠␠類␠字␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|␠|2 1 1 1
2|名稱，但|作為|␠|␠|␠|2 1 1 1
3|「書店」|類|␠|字|␠|2 1 2 1

 offplan 書」」為 · 名名名␠ · 例如␠。␠

 swap 書」」␠ · 作為␠␠␠ · 類␠字␠

 cut 書」」」 · 為「「， · 「」」，

### C8802 書」」」為，「」」，「」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|」|1 1 1 1
2|名稱，但|為|，|「|」|1 1 1 1
3|「書店」|」|，|「|」|1 1 1 1

 offplan 書」」」 · 為為方式「 · 」「」」

 swap 書」」」 · 為「為」 · 」，名」

 cut 書」」」 · 為，「」 · 」，「」

### D8801 書」」為名名為為，。為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|為|4 2 2 2
2|名稱，但|名|名|為|為|3 2 2 2
3|「書店」|，|。|為|為|2 2 2 2

 cut 書」」」 · 為␠名為為 · 「,，,

### D8802 書」」」為为「」」」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|」|」|」|3 1 1 1
2|名稱，但|為|为|「|」|4 1 1 1
3|「書店」|」|」|」|」|3 1 1 1

 cut 書」」」 · 」」「i · 」」」」

### E8801 書␠」」為␠出版「␠␠的出版社 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|␠|」|」|2 1 1 1
2|名稱，但|為|␠|出版|「|2 1 1 1
3|「書店」|␠|␠|的|出版社|2 1 1 1

 offplan 書␠」」 · （␠的「 · 書␠）「

 swap 書␠」」 · 為␠的「 · 書␠」出版社

 cut 書␠書」 · 的␠書書 · ␠␠書↵

### E8802 書銷售」」為書的「銷售銷售「的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|書店」為|書|銷售|」|」|3 3 4 4
2|名稱，但|為|書|的|「|4 4 4 4
3|「書店」|銷售|銷售|「|的|3 3 4 4

 offplan 書為」」 · 的的的， · 請書，。

 swap 書銷售的」 · 為「「「 · 書銷售的」

 cut 書　e」 · 為�「　 · e　　　

## 101 train-s2531 

输入 紅磡站位於海底隧道的九龍入口旁邊，是東鐵 

原生 東延的始發站，也是東鐵東延 

原文 綫及西鐵綫的重要轉車站及

### A8801 東的的的主站站，是在站站 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|東|的|的|的|1 1 1 1
2|發站，也是|主|站|站|，|1 1 1 1
3|東鐵東延|是|在|站|站|1 1 1 1

### A8802 東的的的主站，站內的內有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|東|的|的|的|1 1 1 1
2|發站，也是|主|站|，|站|3 1 1 1
3|東鐵東延|內|的|內|有|1 1 1 1

### B8801 的的的2號2站2車，站2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|的|的|的|2|2 2 2 2
2|發站，也是|號|2|站|2|2 2 2 2
3|東鐵東延|車|，|站|2|2 2 2 2

 cut 東line␠Line␠Line · 的␠的的 · 站␠station␠station␠line

### B8802 東的的的主站站站，，主要， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|東|的|的|的|1 1 1 1
2|發站，也是|主|站|站|站|1 1 1 1
3|東鐵東延|，|，|主要|，|1 1 1 1

 cut 東山門的 · 出站站站 · ，，門，

### C8801 線線線的始站站␠。↵␠站␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|線|線|線|的|2 1 1 1
2|發站，也是|始|站|站|␠|2 2 2 1
3|東鐵東延|。↵|␠|站|␠|2 1 1 1

 offplan 線鐵線的 · 始站線站 · ，站站␠

 swap 線的線␠ · 3␠站␠ · 之一␠站␠

 cut 線的線的 · 之一站站， · 是站站，

### C8802 東的的的主站主站，，，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|東|的|的|的|1 1 1 1
2|發站，也是|主|站|主|站|1 1 1 1
3|東鐵東延|，|，|，|。|1 1 1 1

 offplan 東的的主要 · 站站站站 · ，，站站

 swap 東的的的 · 主站主站 · ，，，。

 cut 東龍的站 · ，，，站 · 內，站站

### D8801 線線開為九時後為九0開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|線|線|開|為|3 3 3 3
2|發站，也是|九|時|後|為|3 2 2 3
3|東鐵東延|九|0|開|為|3 3 2 3

 cut 線線開為 · 九站開為 · 九站開為

### D8802 東的的的地下，，，位於海底東， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|東|的|的|的|4 1 1 1
2|發站，也是|地下|，|，|，|3 4 1 4
3|東鐵東延|位於|海底|東|，|4 1 1 1

 cut 東龍東u · 站站站u · 的，站u

### E8801 東的的海底隧道站隧道隧道，，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|東|的|的|海底|2 2 2 1
2|發站，也是|隧道|站|隧道|隧道|2 2 2 1
3|東鐵東延|，|，|，|的|2 2 1 1

 offplan 的的的海底 · 隧道隧道站隧道 · ，的的海底

 swap 東的的海底 · 隧道站站站 · ，，，海底

 cut 東新路站 · 的␠路站 · ，␠站,

### E8802 線的的的主海底，，站有，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|東延的始|線|的|的|的|4 4 4 4
2|發站，也是|主|海底|，|，|3 1 1 4
3|東鐵東延|站|有|，|的|4 4 4 4

 offplan 線的的的 · 始、的站 · 點。，海底

 swap 線的的的 · 地下九，站 · ，是，的

 cut 東�a站 · 的�a站 · ，�aan

## 102 train-s3384 

输入 該劇第59集中，孫文的三民主義、五 

原生 人團、五人團的五人團、五 

原文 權憲法的演說，在第一次播出時被

### A8801 人、的、、、的、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|、|的|、|1 1 1 1
2|人團的五|、|、|的|、|1 1 1 1
3|人團、五|、|、|、|、|1 1 1 1

### A8802 人三、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|三|、|、|1 1 1 1
2|人團的五|、|、|、|、|1 1 1 1
3|人團、五|、|、|、|、|1 1 1 1

### B8801 人、、200、200、2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|、|、|2|2 2 2 2
2|人團的五|0|0|、|2|2 2 2 2
3|人團、五|0|0|、|2|2 2 2 2

 cut 人、、、 · 、,、, · 、,,,

### B8802 人，五與孫，三，五，三， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|，|五|與|1 1 1 1
2|人團的五|孫|，|三|，|1 1 1 1
3|人團、五|五|，|三|，|1 1 1 1

 cut 人、、、 · 、，、， · 、，、，

### C8801 人，、␠、、，␠、，。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|，|、|␠|2 2 2 1
2|人團的五|、|、|，|␠|2 2 1 1
3|人團、五|、|，|。|␠|2 1 1 1

 offplan 人、、為 · 其、，␠ · 、、、␠

 swap 人，、， · 以及，。␠ · 陳、、␠

 cut 人的的, · 以及,␠the, · ␠the,,,

### C8802 人，主、副、三、五，三、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|，|主|、|1 1 1 1
2|人團的五|副|、|三|、|1 1 1 1
3|人團、五|五|，|三|、|1 1 1 1

 offplan 人，、、 · 、、三、 · 五、、、

 swap 人，、、 · 、、三、 · 、、三、

 cut 人，政、 · 軍、、、 · 、，、、

### D8801 人與為為為的為為為一起為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|與|為|為|3 2 2 3
2|人團的五|為|的|為|為|3 3 2 3
3|人團、五|為|一起|為|為|3 3 2 3

 cut 人軍為為 · 反與為i · 的軍開i

### D8802 民、，，與，，，與，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|民|、|，|，|3 1 1 1
2|人團的五|與|，|，|，|4 1 1 1
3|人團、五|與|，|，|，|4 1 1 1

 cut 民，，， · 與，，， · 與，，，

### E8801 民民，國民，國國民，，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|民|民|，|國|2 1 1 1
2|人團的五|民|，|國|國|2 1 1 1
3|人團、五|民|，|，|國|2 1 1 1

 offplan 人、的國 · 民，，國 · 民，，國

 swap 人的的國 · 民，，國 · 民，國國

 cut 人，國與 · 國，義、 · 義，義與

### E8802 人的的的軍孫、的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|人團、五|人|的|的|的|3 4 4 4
2|人團的五|軍|孫|、|的|3 4 4 4
3|人團、五|的|的|的|的|4 4 4 4

 offplan 人、、、 · 、、，的 · 組在，、

 swap 人的的的 · 軍、，， · 、孫的的

 cut 人�的的 · 三�o的 · ，�o、

## 103 train-s919 

输入 方尖碑是古埃及的另一件傑作，也是 

原生 埃及最著名的建築之一。它位于尼罗河畔 

原文 除金字塔以外，古埃及文明最富有特色的象徵

### A8801 埃及在的最著名的的的。它在碑碑 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|在|的|最|1 1 1 1
2|之一。它位于|著名的|的|的|。|1 1 1 1
3|尼罗河畔|它|在|碑|碑|1 1 1 1

### A8802 埃及最最古的的的的石碑。碑 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|最|最|古|1 1 1 1
2|之一。它位于|的|的|的|的|1 1 1 1
3|尼罗河畔|石|碑|。|碑|1 1 1 1

### B8801 埃及埃及最␠伟大的的之一的雕塑，。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|埃及|最|␠|2 2 2 2
2|之一。它位于|伟大的|的|之一|的|2 2 2 2
3|尼罗河畔|雕塑|，|。|␠|2 2 2 2

 cut 埃及e的i · 的e的的 · 的e的的

### B8802 埃及的最大的最著名的。碑之一，，是是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|的|最大的|最|1 1 1 1
2|之一。它位于|著名的|。|碑|之一|1 1 1 1
3|尼罗河畔|，|，|是|是|1 1 1 1

 cut 埃及的碑的 · 代表。。。 · 碑山碑.

### C8801 埃及埃及的␠。↵␠。␠。↵↵␠。↵↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|埃及|的|␠|2 2 2 1
2|之一。它位于|。↵|␠|。|␠|2 1 2 1
3|尼罗河畔|。↵↵|␠|。↵↵|␠|2 1 1 1

 offplan 埃及最的最 · 、之一碑碑 · 。在。␠

 swap 埃及埃及碑␠ · 1␠碑␠ · 1␠␠␠

 cut 埃及的的， · 它碑碑. · 在碑..

### C8802 埃及最大的的的石。。。。。石， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|最大的|的|的|1 1 1 1
2|之一。它位于|石|。|。|。|1 1 1 1
3|尼罗河畔|。|。|石|，|1 1 1 1

 offplan 埃及最大的的的 · 石。。。 · 。。。。

 swap 埃及最大的的的 · 石，。。 · 。。石，

 cut 埃及特在的 · 最特，， · 它，。，

### D8801 埃及最最埃及的碑之一最著名的碑，埃及 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|最|最|埃及|3 2 2 2
2|之一。它位于|的|碑|之一|最|2 2 2 2
3|尼罗河畔|著名的|碑|，|埃及|2 2 2 2

 cut 埃及的的的 · 象征碑碑碑 · 。↵↵，␠

### D8802 埃及，最大的的石，。它位于地，了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|，|最大的|的|4 1 1 1
2|之一。它位于|石|，|。|它|2 1 1 1
3|尼罗河畔|位于|地|，|了|1 1 1 1

 cut 埃及的碑␠� · ��，碑u · 0uuu

### E8801 埃及最最最著名的的的的雕塑。碑碑 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|最|最|最|1 1 1 1
2|之一。它位于|著名的|的|的|的|2 1 1 1
3|尼罗河畔|雕塑|。|碑|碑|2 1 1 1

 offplan 埃及最的埃及 · 象↵雕塑␠ · 。↵↵埃及的␠

 swap 埃及最最最 · 著名的的的的 · 雕塑碑碑碑

 cut 埃及é碑的 · 代表，象。 · 在é尖的

### E8802 埃及的的最大的金字塔之一。。它它它埃及 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|埃及最著名的建築|埃及|的|的|最大的|4 4 1 1
2|之一。它位于|金字塔|之一|。|。|3 1 1 1
3|尼罗河畔|它|它|它|埃及|4 4 4 4

 offplan 埃及的的的 · 代表之一。。 · 它它的埃及

 swap 埃及的的最大的 · 金字塔之一碑建筑 · 。它。。

 cut 埃及�␠的am · ulet�ham · let�的am

## 104 train-s2521 

输入 他仰望耶和華，切望上帝為他伸冤 

原生 ，願他受苦，願他受苦，願 

原文 ，因耶和華對他的苦情瞭如指

### A8801 ，，的，，主的，，的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|，|的|，|1 1 1 1
2|苦，願他|，|主|的|，|1 1 1 1
3|受苦，願|，|的|的|，|1 1 1 1

### A8802 ，耶，他向以盼望望上帝上帝上帝上帝 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|耶|，|他|1 1 1 1
2|苦，願他|向|以|盼望|望|1 1 1 1
3|受苦，願|上帝|上帝|上帝|上帝|1 1 1 1

### B8801 。在的␠1␠␠␠2␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|。|在|的|␠|2 2 2 2
2|苦，願他|1|␠|␠|␠|2 2 2 2
3|受苦，願|2|␠|␠|␠|2 2 2 2

 cut ，␠，, · ，,，, · ，,，e

### B8802 ，，上帝，上帝1上帝是上帝上帝上帝是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|，|上帝|，|1 1 1 1
2|苦，願他|上帝|1|上帝|是|1 1 1 1
3|受苦，願|上帝|上帝|上帝|是|1 1 1 1

 cut ，，、↵↵ · 在山の↵↵ · 在山の↵↵

### C8801 ，耶。␠1␠。␠2上帝␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|耶|。|␠|2 2 2 1
2|苦，願他|1|␠|。|␠|2 1 2 1
3|受苦，願|2|上帝|␠|␠|2 2 2 1

 offplan ，，，␠ · 他␠，␠ · 他，␠␠

 swap ，耶。␠ · 1␠。␠ · 2上帝␠␠

 cut ，之␠the， · the，␠the， · ␠the，␠the，

### C8802 ，求，，求，他，求，上帝， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|求|，|，|1 1 1 1
2|苦，願他|求|，|他|，|1 1 1 1
3|受苦，願|求|，|上帝|，|1 1 1 1

 offplan ，，，2 · 0，神， · ，，他，

 swap ，，，␠ · 他，他， · 他，上帝，

 cut ，，，. · ，，，， · ，，，，

### D8801 ，之為為他上帝為為為上帝為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|之|為|為|4 2 2 3
2|苦，願他|他|上帝|為|為|3 3 2 3
3|受苦，願|為|上帝|為|為|3 2 2 3

 cut ，↵為， · 他↵為， · 他↵為↵

### D8802 ，，，上帝為地，，上帝，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|，|，|上帝|3 1 1 4
2|苦，願他|為|地|，|，|4 1 1 1
3|受苦，願|上帝|，|，|，|4 1 1 1

 cut ，，，h · j，，， · j，，，

### E8801 ，	的上帝的	的耶和			 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|	|的|上帝|2 1 1 1
2|苦，願他|的|	|的|耶|1 1 1 1
3|受苦，願|和|	|	|	|4 1 1 1

 offplan ，␠，2 · 01，2 · 0，，2

 swap ，	，上帝 · 的	他耶 · 和	，	

 cut ，␠王的 · 國	的	 · 的	耶	

### E8802 ，的，的，耶，耶，␠�上帝， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，願他受|，|的|，|的|4 4 4 4
2|苦，願他|，|耶|，|耶|4 4 4 4
3|受苦，願|，|␠�|上帝|，|4 4 4 4

 offplan ，上帝，， · 上帝的你， · 上帝耶，，

 swap ，的，的 · ，上帝上帝的 · 恩。↵，，

 cut ，�上帝y · ah␠�ey · ah␠�的y

## 105 train-s2537 

输入 2002年起改由紐約華裔選 

原生 舉人擔任，並於2004年 

原文 美協會和無綫電視（美國）合辦

### A8801 手在的，2在選，2在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|手|在|的|，|1 1 1 1
2|，並於2|2|在|選|，|1 1 1 1
3|004年|2|在|的|，|1 1 1 1

### A8802 舉人，在22位選民選中中 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|舉|人|，|在|1 1 1 1
2|，並於2|2|2|位|選|1 1 1 1
3|004年|民|選|中|中|1 1 1 1

### B8801 手，担任␠2␠的␠2␠教练2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|手|，|担任|␠|2 2 2 2
2|，並於2|2|␠|的|␠|2 2 2 2
3|004年|2|␠|教练|2|2 2 2 2

 cut 手ie和y · 的,和, · 的,,,

### B8802 手↵开始改为在↵成为↵A2开始开始 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|手|↵|开始|改为|1 1 1 1
2|，並於2|在|↵|成为|↵|1 1 1 1
3|004年|A|2|开始|开始|1 1 1 1

 cut 手，門↵ · 在山の. · 華.の.

### C8801 手人公司的紐公司公司␠進行␠公司␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|手|人|公司|的|2 1 1 1
2|，並於2|紐|公司|公司|␠|2 1 1 1
3|004年|進行|␠|公司|␠|2 1 1 1

 offplan 手美国公司選 · 手华公司選 · 手選選為

 swap 手為公司␠ · 2␠公司␠ · 22。␠

 cut 手人␠House␠ · 代表的␠House， · 並，␠House，

### C8802 手，公司，由美国主，由，2， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|手|，|公司|，|1 1 1 1
2|，並於2|由|美国|主|，|1 1 1 1
3|004年|由|，|2|，|1 1 1 1

 offplan 手，成为2 · 來，首的 · 黑，選選

 swap 手，公司， · 由美国主， · 由，2，

 cut 手，，, · ，，,, · ，，，,

### D8801 手公司担任為主職後為，公司後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|手|公司|担任|為|2 2 2 2
2|，並於2|主|職|後|為|3 2 2 2
3|004年|，|公司|後|為|3 2 2 3

 cut 手公司為in · ba公司開為 · 主公司為↵

### D8802 舉成为成为美国的选举选举美国的2，美国 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|舉|成为|成为|美国|4 3 1 3
2|，並於2|的|选举|选举|美国|4 3 1 3
3|004年|的|2|，|美国|4 3 1 3

 cut 舉，，↵ · 紐，，n · ike，，n

### E8801 舉↵↵↵2選2在1選選開始 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|舉|↵|↵|↵|2 1 1 1
2|，並於2|2|選|2|在|1 1 1 1
3|004年|1|選|選|開始|1 1 1 1

 offplan 舉↵，華 · 人選為為 · 22，2

 swap 舉	，担任 · 美國的的美國 · 國選選選

 cut 舉↵↵↵ · 2é選選 · 舉↵選↵

### E8802 舉人的的美國美國，，，美國2， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉人擔任|舉|人|的|的|4 4 4 4
2|，並於2|美國|美國|，|，|3 4 4 4
3|004年|，|美國|2|，|4 4 4 4

 offplan 舉的的公司 · ，為，， · ，華，，

 swap 舉人的的 · 美國華選選 · 舉到的的

 cut 舉�美国an · aron�oachusetts · 選hyachusetts

## 106 train-s816 

输入 而知情者介紹，在故宮內開闢東西向 

原生 的天井，是因為宮殿的布局，是 

原文 道路，也僅為當時眾故宮改造方案之一

### A8801 的的的，有在的，有在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|的|的|，|1 1 1 1
2|是因為宮殿|有|在|的|，|1 1 1 1
3|的布局，是|有|在|的|，|1 1 1 1

### A8802 的的，東側東有是宮的，是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|的|，|東|1 1 1 1
2|是因為宮殿|側|東|有|是|1 1 1 1
3|的布局，是|宮|的|，|是|1 1 1 1

### B8801 的大的100建築200樓2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|大|的|1|2 2 2 2
2|是因為宮殿|0|0|建築|2|2 2 2 2
3|的布局，是|0|0|樓|2|2 2 2 2

 cut 的，門, · 是e,, · 的,,,

### B8802 的，將，這的東，這，這， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|，|將|，|1 1 1 1
2|是因為宮殿|這|的|東|，|1 1 1 1
3|的布局，是|這|，|這|，|1 1 1 1

 cut 的山門， · 是山門， · 是山門i

### C8801 的的廊␠、␠␠␠、是，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|的|廊|␠|2 2 2 1
2|是因為宮殿|、|␠|␠|␠|2 2 1 1
3|的布局，是|、|是|，|␠|2 2 1 1

 offplan 的大廊␠ · 1␠，␠ · 20␠␠

 swap 的的廊␠ · 、␠␠␠ · 、是門␠

 cut 的的門, · 是門門ing · 的門門ing

### C8802 的，的的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|，|的|的|1 1 1 1
2|是因為宮殿|，|，|，|，|1 1 1 1
3|的布局，是|，|，|，|，|1 1 1 1

 offplan 的，的建築 · 有，，， · ，，，，

 swap 的，的的 · ，，，， · ，，，，

 cut 的門的n · 字，，, · ，，，,

### D8801 的通道開為1時開為10開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|通道|開|為|3 3 3 3
2|是因為宮殿|1|時|開|為|3 2 2 3
3|的布局，是|1|0|開|為|3 3 3 3

 cut 的門開為 · “w開i · ”，w開為

### D8802 通道，，這讓，，，讓，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|通道|，|，|這|3 1 1 1
2|是因為宮殿|讓|，|，|，|4 1 1 1
3|的布局，是|讓|，|，|，|4 1 1 1

 cut 通道，，， · 將，，u · 為，uu

### E8801 的門殿宮殿殿殿宮殿宮宮宮 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|門|殿|宮|2 2 1 1
2|是因為宮殿|殿|殿|殿|宮|2 1 1 1
3|的布局，是|殿|宮|宮|宮|1 1 1 1

 offplan 的，殿宮 · 的，宮宮 · 的，的宮

 swap 的門殿宮 · 門殿殿宮 · 殿殿殿宮

 cut 的宮宮, · 是宮國ch · 1宮宮,

### E8802 的的的的宮宮，的，與的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的天井，|的|的|的|的|3 4 4 4
2|是因為宮殿|宮|宮|，|的|3 1 4 4
3|的布局，是|，|與|的|的|4 4 4 4

 offplan 的的的的 · 宮宮，， · 宮宮的的

 swap 的的的的 · 宮宮的的 · ，宮，的

 cut 的�au · ，�o的 · 開�o的

## 107 train-s178 

输入 在2011年甬台溫鐵路列車追尾事故發生後，鐵道部在事故中的 

原生 責任和責任追究工作，已經成為鐵道部的 

原文 調查和處理方法備受社會質疑及譴

### A8801 責任在責任，而在的。（在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|在|責任|，|1 1 1 1
2|工作，已經成為|而|在|的|。|1 1 1 1
3|鐵道部的|（|在|的|。|1 1 1 1

### A8802 責任位，責任人人在是____↵。↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|位|，|責任|1 1 1 1
2|工作，已經成為|人|人|在|是|1 1 1 1
3|鐵道部的|____|↵|。↵|↵|1 1 1 1

### B8801 責任，車，人，的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|，|車|，|2 2 2 2
2|工作，已經成為|人|，|的|，|2 2 2 2
3|鐵道部的|的|，|的|，|2 2 2 2

 cut 責任␠車， · 鐵␠␠and， · ␠,␠Railway,

### B8802 責任，調查要求，山鐵要求鐵，鐵， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|，|調查|要求|1 1 1 1
2|工作，已經成為|，|山|鐵|要求|1 1 1 1
3|鐵道部的|鐵|，|鐵|，|1 1 1 1

 cut 責任，（a · ）））） · ）山（）

### C8801 責任，。␠2責任。␠2責任。↵↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|，|。|␠|2 1 2 1
2|工作，已經成為|2|責任|。|␠|2 1 1 1
3|鐵道部的|2|責任|。↵↵|␠|2 2 1 1

 offplan 責任，率， · 是，率， · 率責任。，

 swap 責任（。␠ · 2事故。␠ · 22。␠

 cut 責任責任。↵␠ · ␠A↵↵␠the↵↵ · ␠↵↵↵

### C8802 責任處工作責任包括，，，，，工作。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|處|工作|責任|1 1 1 1
2|工作，已經成為|包括|，|，|，|1 1 1 1
3|鐵道部的|，|，|工作|。|1 1 1 1

 offplan 責任處工作責任 · ，，，責任 · ，責任工作責任

 swap 責任處工作責任 · ，，，， · ，，工作，

 cut 責任�工作n · 是，，n · ，，，n

### D8801 責任责任為為：0鐵為：責任責任為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|责任|為|為|3 2 2 3
2|工作，已經成為|：|0|鐵|為|3 2 2 3
3|鐵道部的|：|責任|責任|為|3 3 2 3

 cut 責任位為為 · ：ug責任i · ↵↵↵。↵↵↵↵

### D8802 責任，，，責任，，，責任，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|，|，|，|3 1 1 1
2|工作，已經成為|責任|，|，|，|4 1 1 1
3|鐵道部的|責任|，|，|，|1 1 1 1

 cut 責任，責任t · 為，，i · 為，，n

### E8801 責任，，國安↵222↵，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|，|，|國|2 1 1 1
2|工作，已經成為|安|↵|2|2|2 1 1 1
3|鐵道部的|2|↵|，|國|2 1 1 1

 offplan 責任，，國 · 務2國國 · 務	，國

 swap 責任，，行為 · 上	的國 · 有，，國

 cut 責任␠國國 · 國↵國國 · 國↵↵國國

### E8802 責任調查，的鐵以，的責任鐵，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|責任和責任追究|責任|調查|，|的|3 4 4 4
2|工作，已經成為|鐵|以|，|的|4 4 4 4
3|鐵道部的|責任|鐵|，|的|4 4 4 4

 offplan 責任處理，， · 鐵，，， · ，鐵，2

 swap 責任調查，的 · 責任以，的 · 責任調查，的

 cut 責任�o的 · 責任�o的 · ，�o的

## 108 train-s896 

输入 新岩信號場是位於韓國慶尚北道金泉市鳳 

原生 翔區的大型工業基地，是韓國最大的工業 

原文 山面新岩里的一個號誌站，

### A8801 翔區的的岩號號，是在為是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|區|的|的|1 1 1 1
2|工業基地，是|岩|號|號|，|1 1 1 1
3|韓國最大的工業|是|在|為|是|1 1 1 1

### A8802 翔市區區內的的的工業，，號 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|市|區|區|1 1 1 1
2|工業基地，是|內|的|的|的|1 1 1 1
3|韓國最大的工業|工業|，|，|號|1 1 1 1

### B8801 翔的␠200號2號0號2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|的|␠|2|2 2 2 2
2|工業基地，是|0|0|號|2|2 2 2 2
3|韓國最大的工業|號|0|號|2|2 2 2 2

 cut 翔␠的, · ␠�␠␠i · N␠␠␠

### B8802 翔區的的大型號號場，車車， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|區|的|的|1 1 1 1
2|工業基地，是|大型|號|號|場|1 1 1 1
3|韓國最大的工業|，|車|車|，|1 1 1 1

 cut 翔區市的 · 大型山號, · 是山,,

### C8801 翔市區␠1␠線␠1␠線␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|市|區|␠|2 2 1 1
2|工業基地，是|1|␠|線|␠|2 1 1 1
3|韓國最大的工業|1|␠|線|␠|2 1 1 1

 offplan 翔市區的 · 大型鐵線␠ · 、␠線␠

 swap 翔市區␠ · 1␠線␠ · 1␠線␠

 cut 翔市␠Centre␠ · 1␠�␠Centre␠ · 2␠␠␠

### C8802 翔區的的大型，1號線主的號 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|區|的|的|1 1 1 1
2|工業基地，是|大型|，|1|號|1 1 1 1
3|韓國最大的工業|線|主|的|號|1 1 1 1

 offplan 翔區的的 · 大型電站號 · ，，，電

 swap 翔區的的 · 大型機1號 · 機機的機

 cut 翔區升. · 新山1. · 號山1.

### D8801 翔區開為的國開為的車開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|區|開|為|3 3 3 3
2|工業基地，是|的|國|開|為|3 3 2 3
3|韓國最大的工業|的|車|開|為|3 3 3 3

 cut 翔區開為 · 的場開為 · ，場開為

### D8802 翔區區的工業，工業場區，總總 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|區|區|的|3 1 1 1
2|工業基地，是|工業|，|工業|場|3 1 1 1
3|韓國最大的工業|區|，|總|總|4 1 1 1

 cut 翔區區n · -的的n · 號的，n

### E8801 翔市的國立␠號國立␠號國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|市|的|國|1 1 1 1
2|工業基地，是|立|␠|號|國|2 1 1 1
3|韓國最大的工業|立|␠|號|國|2 1 1 1

 offplan 翔的的區 · 位城市國國 · 國,的國

 swap 翔的的區 · 位↵號國 · 道信國國

 cut 翔␠號區 · 的␠␠�	 · 市␠岩號

### E8802 翔的的的鐵、的的鐵的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|翔區的大型|翔|的|的|的|3 4 4 4
2|工業基地，是|鐵|、|的|的|3 4 4 4
3|韓國最大的工業|鐵|的|的|的|4 4 4 4

 offplan 翔的的的 · 岩號號號 · ，的的的

 swap 翔的的的 · 鐵鐵的的 · 鐵、，的

 cut 翔�的的 · 鐵␠�a的 · 主␠�a的

## 109 train-s361 

输入 民國時期的巴哈伊又被稱為「大同教」， 

原生 是巴哈伊教的分支，其創始人 

原文 因為其基本教義里有''世界大同''

### A8801 其在的是，的的。，在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|其|在|的|是|1 1 1 1
2|教的分支，|，|的|的|。|1 1 1 1
3|其創始人|，|在|的|、|1 1 1 1

### A8802 是1在是1的的的宗教的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|是|1|在|是|1 1 1 1
2|教的分支，|1|的|的|的|1 1 1 1
3|其創始人|宗教|的|，|的|1 1 1 1

### B8801 是教的␠10␠的␠1␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|是|教|的|␠|2 2 2 2
2|教的分支，|1|0|␠的|␠|2 2 2 2
3|其創始人|1|␠|的|␠|2 2 2 2

 cut 是␠是, · ␠␠,, · ␠,,,

### B8802 在數巴是時時期中國的巴，教巴 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|在|數|巴|是|1 1 1 1
2|教的分支，|時|時期|中國|的|1 1 1 1
3|其創始人|巴|，|教|巴|1 1 1 1

 cut 在大は␠ · 1山の␠ · 1山（␠

### C8801 是的。␠1␠的␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|是|的|。|␠|2 2 2 1
2|教的分支，|1|␠|的|␠|2 1 2 1
3|其創始人|1|␠|␠|␠|2 1 2 1

 offplan 是教時代宗教 · 教教教宗教 · 的的教␠

 swap 是的。␠ · 1的␠␠ · 1的␠␠

 cut 是是的， · 是的。， · 請↵↵␠the.

### C8802 是巴其的宗教，派宗教，在者。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|是|巴|其|的|1 1 1 1
2|教的分支，|宗教|，|派|宗教|1 1 1 1
3|其創始人|，|在|者|。|1 1 1 1

 offplan 是巴11 · 世年1於 · 巴的的1

 swap 是巴其1 · 9至11 · 世年的1

 cut 是特其. · 巴巴的. · 巴巴在.

### D8801 其認為為為「「為為」」為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|其|認為|為|為|3 3 2 3
2|教的分支，|「|「|為|為|3 3 2 3
3|其創始人|」|」|為|為|3 3 2 3

 cut 在在為為 · 巴時為i · 的政府開為

### D8802 其，巴的信仰，，信仰內容，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|其|，|巴|的|4 1 4 4
2|教的分支，|信仰|，|，|信仰|4 1 1 1
3|其創始人|內容|，|，|，|4 3 1 1

 cut 其體↵↵n · 為，的n · 為，，n

### E8801 是人國認為的的的與哈教的2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|是|人|國|認為|1 1 1 1
2|教的分支，|的|的|的|與|1 1 1 1
3|其創始人|哈|教|的|2|1 1 1 1

 offplan 是人的國 · 教1的國 · 教教的國

 swap 是是的巴 · 哈教的	 · 種↵派中國

 cut 是␠�國於 · 1␠帝	 · 的␠�國國

### E8802 其中國的的教、，的中國是的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是巴哈伊|其|中國|的|的|4 4 4 4
2|教的分支，|教|、|，|的|3 4 4 4
3|其創始人|中國|是|的|的|4 4 4 4

 offplan 其巴的的 · 字是，為 · 「␠�的的

 swap 其中國的的 · 組織教，的 · 組織1的的

 cut 其�oan · 的�oan · 認為�oan

## 110 train-s685 

输入 慈湖陵寢，正式名稱為「先總統蔣公陵寢」，位於台灣桃園 

原生 縣，是蔣介石於1927 

原文 縣大溪鎮福安里，是中華民

### A8801 市的的，是在縣，是在鄉， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|市|的|的|，|1 1 1 1
2|�介石於|是|在|縣|，|1 1 1 1
3|1927|是|在|鄉|，|1 1 1 1

### A8802 縣，區區僅1，，是，是為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|縣|，|區|區|1 1 1 1
2|�介石於|僅|1|，|，|1 1 1 1
3|1927|是|，|是|為|1 1 1 1

### B8801 縣，縣200的200。1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|縣|，|縣|2|2 2 2 2
2|�介石於|0|0|的|2|2 2 2 2
3|1927|0|0|。|1|2 2 2 2

 cut 市son區， · 是␠,, · ␠,,,

### B8802 市區附近附近，，處，為，台北， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|市|區|附近|附近|1 1 1 1
2|�介石於|，|，|處|，|1 1 1 1
3|1927|為|，|台北|，|1 1 1 1

 cut 縣山區i · ，山山i · 為山山i

### C8801 縣市區␠1是區␠111␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|縣|市|區|␠|2 2 2 1
2|�介石於|1|是|區|␠|2 2 2 1
3|1927|1|1|1|␠|2 2 2 1

 offplan 市市區␠ · 11區␠ · 11路␠

 swap 縣市區␠ · 1桃園區␠ · 111␠

 cut 縣的區， · 是為␠Garden, · ␠,,,

### C8802 市區區區，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|市|區|區|區|1 1 1 1
2|�介石於|，|，|，|，|1 1 1 1
3|1927|，|，|，|，|1 1 1 1

 offplan 市區的區 · 內，，區 · 內，，建築

 swap 市區區區 · ，，，， · ，，，，

 cut 市美區山 · 區，，山 · 高圍高山

### D8801 市縣開為「陵開為地之後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|市|縣|開|為|3 3 3 3
2|�介石於|「|陵|開|為|3 2 2 2
3|1927|地|之|後|為|3 2 2 3

 cut 市縣開為 · ，陵區， · 為為為為

### D8802 縣區區，位於在�，東，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|縣|區|區|，|4 1 1 1
2|�介石於|位於|在|�|，|4 1 1 1
3|1927|東|，|，|，|4 1 1 1

 cut 縣山山i · 區，，i · 為，，i

### E8801 市之鄉國立之鄉國立，，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|市|之|鄉|國|2 1 1 1
2|�介石於|立|之|鄉|國|2 1 1 1
3|1927|立|，|，|國|1 1 1 1

 offplan 市，鄉縣 · 名，，縣 · 市，，國

 swap 市城市府國 · 立␠，國 · 立博物國國

 cut 市山鎮↵ · ，␠國國 · 立␠君↵

### E8802 縣的桃園的「，的園區」，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣，是�|縣|的|桃園|的|4 4 4 4
2|�介石於|「|，|的|園|4 4 4 4
3|1927|區|」|，|的|4 4 4 4

 offplan 縣的的的 · 山縣，台北 · 市台北的台北

 swap 縣的桃園的 · 「區，園 · 內內，，

 cut 縣�桃園的 · 「)ng園 · 」�台灣的

## 111 train-s904 

输入 於1824年5月14日， 

原生 他出生在法国巴黎的一个小城镇。他的父亲是一位 

原文 這100位囚犯到達施工場所

### A8801 1在的（）在的）（在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|1|在|的|（|1 1 1 1
2|巴黎的一个小城镇|）|在|的|）|1 1 1 1
3|。他的父亲是一位|（|在|的|，|1 1 1 1

### A8802 他“在年仅1，年时时，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|“|在|年|1 1 1 1
2|巴黎的一个小城镇|仅|1|，|年|1 1 1 1
3|。他的父亲是一位|时|时|，|，|1 1 1 1

### B8801 他在先生在逝世，的␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|在|先生|在|2 2 2 2
2|巴黎的一个小城镇|逝世|，|的|␠|2 2 2 2
3|。他的父亲是一位|1|␠|␠|␠|2 2 2 2

 cut 他l在y · 的l的e · ，l的的

### B8802 他山於在《1他18中11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|山|於|在|1 1 1 1
2|巴黎的一个小城镇|《|1|他|1|1 1 1 1
3|。他的父亲是一位|8|中|1|1|1 1 1 1

 cut 他山の（ · 1））） · （，（（

### C8801 他1先生␠11␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|1|先生|␠|2 1 1 1
2|巴黎的一个小城镇|1|1|␠|␠|2 1 1 1
3|。他的父亲是一位|1|␠|␠|␠|2 1 1 1

 offplan 他逝世先生␠ · 11，1 · 81，在

 swap 他出生先生␠ · 1␠␠␠ · 1␠␠␠

 cut 他上␠House， · 1↵␠， · 1↵␠，

### C8802 他11，出生，1，在，1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|1|1|，|1 1 1 1
2|巴黎的一个小城镇|出生|，|1|，|1 1 1 1
3|。他的父亲是一位|在|，|1|，|1 1 1 1

 offplan 他在在1 · 8号1会议上 · ，发表演讲1

 swap 他在了的 · ，，会， · 他，1，

 cut 他在了. · （，，， · ，，，,

### D8801 他在逝世為止時後為他了開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|在|逝世|為|3 2 2 2
2|巴黎的一个小城镇|止|時|後|為|3 2 2 3
3|。他的父亲是一位|他|了|開|為|3 2 2 3

 cut 他在為e · 1公司開為 · 的公司後i

### D8802 他在出生的那，地，地，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|在|出生|的|4 1 1 1
2|巴黎的一个小城镇|那|，|地|，|4 1 1 1
3|。他的父亲是一位|地|，|，|，|4 1 1 1

 cut 他在在n · ba的公司.edu · 的，，n

### E8801 由被，於1東，於1，，於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|由|被|，|於|1 1 1 1
2|巴黎的一个小城镇|1|東|，|於|1 1 1 1
3|。他的父亲是一位|1|，|，|於|1 1 1 1

 offplan 1在在於 · 1，的1 · 81，1

 swap 1在在於 · 11的1 · 8，，於

 cut 由␠C1於 · 1平的	 · 1	1於

### E8802 他出生出生被在美国的在1美国的出生 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他出生在法国|他|出生|出生|被|4 4 4 4
2|巴黎的一个小城镇|在|美国|的|在|4 4 4 4
3|。他的父亲是一位|1|美国|的|出生|4 4 4 4

 offplan 他他在他 · 出生上海的他 · 出生上海他上海

 swap 他出生出生出生 · 在1到在 · 1的中国巴黎

 cut 他�oachusetts · ，�oam · ane�oan

## 112 train-s702 

输入 調查員亦發現，當時負責指示公務機的管制員，並沒有指示公務機下降至指定 

原生 高度，而是指示公務機以每小時10 

原文 高度（當時公務機應從37,0

### A8801 高度高的，而是在的，而在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|高|的|，|1 1 1 1
2|公務機以|而是|在|的|，|1 1 1 1
3|每小時10|而|在|的|，|1 1 1 1

### A8802 高度高度，該後公有公務機，下降 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|高度|，|該|1 1 1 1
2|公務機以|後|公|有|公|1 1 1 1
3|每小時10|務|機|，|下降|1 1 1 1

### B8801 高度，高度高度的的的␠1␠的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|，|高度|高度|2 2 2 2
2|公務機以|的|的|的|␠|2 2 2 2
3|每小時10|1|␠|的|，|2 2 2 2

 cut 的，的， · 而是␠的， · 並␠␠wased

### B8802 高度，並高度不，並，並，無， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|，|並|高度|1 1 1 1
2|公務機以|不|，|並|，|1 1 1 1
3|每小時10|並|，|無|，|1 1 1 1

 cut 高度，下i · ↵，（i · ），）i

### C8801 高度高度高度␠10。␠以下並。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|高度|高度|␠|2 1 1 1
2|公務機以|1|0|。|␠|2 1 1 1
3|每小時10|以下|並|。|␠|2 1 1 1

 offplan 高度高度線␠ · 11。␠ · 這公。␠

 swap 高度高度高度␠ · 10。␠ · 這␠。␠

 cut 高度的線， · 而是的機， · 並下降機，

### C8802 高度位高度高度，，，，，，公， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|位|高度|高度|1 1 1 1
2|公務機以|，|，|，|，|1 1 1 1
3|每小時10|，|，|公|，|1 1 1 1

 offplan 高度高度高度高度 · ，，以以 · 避免，公為

 swap 高度位高度高度 · ，，，， · ，，公，

 cut 高度高高度。 · ，，下， · ，，，，

### D8801 高度水域後為其水域開為一個水域開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|水域|後|為|3 3 2 3
2|公務機以|其|水域|開|為|3 3 2 3
3|每小時10|一個|水域|開|為|3 3 2 3

 cut 高度水域後為 · 其。↵後， · 管制會為為

### D8802 高度，高度該為，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|，|高度|該|3 1 1 3
2|公務機以|為|，|，|，|4 1 1 4
3|每小時10|，|，|，|，|4 3 1 3

 cut 高度度，n · 飛，員n · 飛時，，

### E8801 高度高度國高度，，，國國，國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|高度|國|高度|2 2 1 1
2|公務機以|，|，|，|國|2 1 1 1
3|每小時10|國|，|國|國|2 1 1 1

 offplan 高度，的高度 · 指令，，國 · 會␠，國

 swap 高度高度國高度 · 國，，國 · 國，國國

 cut 高度␠國於 · 國	國於 · 2␠國國

### E8802 高度的的的指令管制，，而是管制的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|高度，而是指示|高度|的|的|的|3 4 4 4
2|公務機以|指令|管制|，|，|3 4 4 4
3|每小時10|而是|管制|的|的|4 4 4 4

 offplan 高度的的的 · 指令管制，， · 而是管制，，

 swap 高度的的的 · 指令管制，， · 而是管制的的

 cut 高度�o的 · 指令�，， · 而是␠�y，

## 113 train-s1015 

输入 明朝是自古以來景德鎮瓷器生產呈現盛事階段的開始，制瓷技術和瓷器品種均比以前各 

原生 具特色，其中以景德鎮的青瓷為最 

原文 朝代愈加高超和繁多，專門為

### A8801 具高進有別，的。␠在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|具|高|進|有|1 1 1 1
2|以景德鎮的|別|，|的|。|1 1 1 1
3|青瓷為最|␠|在|的|，|1 1 1 1

### A8802 進進進為更高，，。，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|進|進|為|1 1 1 1
2|以景德鎮的|更高|，|，|。|1 1 1 1
3|青瓷為最|，|，|，|，|1 1 1 1

### B8801 進、時代20␠。␠。↵␠瓷␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|、|時代|2|2 2 2 2
2|以景德鎮的|0|␠|。|␠|2 2 2 2
3|青瓷為最|。↵|␠|瓷|␠|2 2 2 2

 cut 具␠時代an · 的,,， · ,␠␠was,

### B8802 進、更更進。發展，品、瓷器以 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|、|更|更|1 1 1 1
2|以景德鎮的|進|。|發展|，|1 1 1 1
3|青瓷為最|品|、|瓷器|以|1 1 1 1

 cut 進期期i · ，，，i · ，，，i

### C8801 進了。␠這␠。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|了|。|␠|2 2 2 2
2|以景德鎮的|這|␠|。|␠|2 2 2 1
3|青瓷為最|這|␠|。|␠|2 1 2 1

 offplan 進時代，， · 在，、在 · ，，，，

 swap 進了。␠ · 這瓷器。␠ · 這瓷器。␠

 cut 進了␠the, · 。␠porcelain␠the, · ␠S,,

### C8802 具發展、更新，，，，，器， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|具|發展|、|更|1 1 1 1
2|以景德鎮的|新|，|，|，|1 1 1 1
3|青瓷為最|，|，|器|，|1 1 1 1

 offplan 具一一更 · ，進，2 · 0年瓷器2

 swap 具進提高更 · 為，水平。 · 在釉，瓷器

 cut 具代高_ · ，，，_ · ，，，n

### D8801 進提高開為，。。為此瓷開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|提高|開|為|3 3 3 3
2|以景德鎮的|，|。|。|為|3 3 3 3
3|青瓷為最|此|瓷|開|為|3 2 2 3

 cut 進期開為 · 高峰。↵，， · ，ji開i

### D8802 進提高發展出現了，瓷器瓷器生產，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|提高|發展|出現|1 1 1 1
2|以景德鎮的|了|，|瓷器|瓷器|1 1 1 1
3|青瓷為最|生產|，|的|的|1 1 1 1

 cut 進地時代i · 水平高，i · 種大品i

### E8801 進的時代中國瓷器的時代瓷器品↵時代中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|的|時代|中國|2 1 1 1
2|以景德鎮的|瓷器|的|時代|瓷器|1 1 1 1
3|青瓷為最|品|↵|時代|中國|1 1 1 1

 offplan 具，時代中國 · 的瓷器瓷器瓷器 · 品↵，中國

 swap 進時代時代出現 · 大␠的的 · 水平，，時代

 cut 進␠鎮期 · 的␠國的 · 水平␠瓷在

### E8802 進個的更為�，。北宋�的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具特色，其中|進|個|的|更|3 4 4 4
2|以景德鎮的|為|�|，|。|3 4 1 4
3|青瓷為最|北宋|�|的|的|4 4 1 4

 offplan 進個提高提高 · ，北宋，的 · 瓷器瓷器瓷器瓷器

 swap 進個的更 · 為的，的 · 確北宋瓷器的

 cut 進�的an · ，�中國an · 的)an瓷器

## 114 train-s174 

输入 該公署成立於1997年7月2日，位於香港金鐘 

原生 區，是香港第一個公署，由香港特別 

原文 堅尼地道42號，臨近香港公園，

### A8801 區街區，是在公，署的的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|街|區|，|1 1 1 1
2|第一個公署|是|在|公|，|1 1 1 1
3|，由香港特別|署|的|的|、|1 1 1 1

### A8802 區，，區內長內為香港香港，地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|，|，|區|1 1 1 1
2|第一個公署|內|長|內|為|1 1 1 1
3|，由香港特別|香港|香港|，|地|1 1 1 1

### B8801 區，街2號␠街1號␠。1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|，|街|2|2 2 2 2
2|第一個公署|號|␠|街|1|2 2 2 2
3|，由香港特別|號|␠|。|1|2 2 2 2

 cut 區␠Street␠Road， · 是ton␠Street， · 香港␠Street␠and，

### B8802 區路區區內1區，是1區由 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|路|區|區|1 1 1 1
2|第一個公署|內|1|區|，|1 1 1 1
3|，由香港特別|是|1|區|由|1 1 1 1

 cut 區街街區 · ，，街， · ，，門，

### C8801 路路區␠1␠路␠1␠街␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|路|路|區|␠|2 1 1 1
2|第一個公署|1|␠|路|␠|2 1 1 1
3|，由香港特別|1|␠|街|␠|2 1 1 1

 offplan 路街區區 · ，為路␠ · 1公區␠

 swap 路路區␠ · 1␠路␠ · 1␠街␠

 cut 區香港␠House， · 是香港␠House， · 是，␠House，

### C8802 路區區區區，中心，是至區區 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|路|區|區|區|1 1 1 1
2|第一個公署|區|，|中心|，|1 1 1 1
3|，由香港特別|是|至|區|區|1 1 1 1

 offplan 路，區區 · ，，中心1 · 至至1樓

 swap 路區區區 · 區，中心， · 是至區區

 cut 路道站. · 公，，. · 公，，,

### D8801 區區開為香港區開為香港職開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|區|開|為|3 3 3 3
2|第一個公署|香港|區|開|為|3 2 2 3
3|，由香港特別|香港|職|開|為|3 3 2 3

 cut 區區開為 · 香港in開， · 為政府為為

### D8802 區，，，為，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|，|，|，|4 1 1 1
2|第一個公署|為|，|，|，|4 1 1 1
3|，由香港特別|，|，|，|，|3 3 1 1

 cut 區，，， · 為，，， · ，，，，

### E8801 區街街區，↵，區內↵，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|街|街|區|2 1 1 1
2|第一個公署|，|↵|，|區|2 1 1 1
3|，由香港特別|內|↵|，|2|1 1 1 1

 offplan 區1街街 · 1，，香港 · 中1，香港

 swap 區街街區 · ，，署區 · 內␠署區

 cut 區␠�道區 · ，文路街 · ，␠�公區

### E8802 區區的區內內，，是區，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|區，是香港|區|區|的|區|3 4 1 1
2|第一個公署|內|內|，|，|3 4 4 4
3|，由香港特別|是|區|，|的|4 4 4 4

 offplan 區區區區 · ，區，區 · 區區，，

 swap 區區的區 · 內內，， · 是區，的

 cut 區�香港land · ，．香港land · ，．香港an

## 115 train-s3178 

输入 義和團在山東的排外斥教行為，引起歐洲各國不滿，1897年11月德國藉口巨野 

原生 縣議員馬克·馬斯克爾（Mark 

原文 教案，武裝侵佔膠澳地區後引起連

### A8801 人在的、1在的、1在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|人|在|的|、|1 1 1 1
2|克·馬斯|1|在|的|、|1 1 1 1
3|克爾（Mark|1|在|的|、|1 1 1 1

### A8802 縣市（市長）））等↵，） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|縣|市|（|市|1 1 1 1
2|克·馬斯|長|）|）|）|1 1 1 1
3|克爾（Mark|等|↵|，|）|1 1 1 1

### B8801 縣、的200縣100的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|縣|、|的|2|2 2 2 2
2|克·馬斯|0|0|縣|1|2 2 2 2
3|克爾（Mark|0|0|的|1|2 2 2 2

 cut 縣en的en · 的en的的 · enen的的

### B8802 縣孔（（今縣與）的縣（（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|縣|孔|（|（|1 1 1 1
2|克·馬斯|今|縣|與|）|1 1 1 1
3|克爾（Mark|的|縣|（|（|1 1 1 1

 cut 縣山（（ · 山山）） · 的山（（

### C8801 人在、␠1、、␠2的、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|人|在|、|␠|2 1 2 1
2|克·馬斯|1|、|、|␠|2 1 1 1
3|克爾（Mark|2|的|、|␠|2 1 1 1

 offplan 縣在、， · 在舉舉舉 · 動的，1

 swap 人在、␠ · 11、␠ · 10、␠

 cut 縣·的， · 被的的， · 被的的，

### C8802 人（團18）1）在，11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|人|（|團|1|1 1 1 1
2|克·馬斯|8|）|1|）|1 1 1 1
3|克爾（Mark|在|，|1|1|1 1 1 1

 offplan 人（會， · 在和11 · 月，反）

 swap 人（會1 · 8）1） · 在在11

 cut 人（者n · ）），n · ），，n

### D8801 縣政府開為反政府後為反政府開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|縣|政府|開|為|3 3 2 3
2|克·馬斯|反|政府|後|為|3 3 2 3
3|克爾（Mark|反|政府|開|為|3 2 2 3

 cut 縣在開為 · 法縣後為 · 反政府開為

### D8802 縣，公的團，會團員，會， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|縣|，|公|的|4 1 4 1
2|克·馬斯|團|，|會|團|4 1 1 4
3|克爾（Mark|員|，|會|，|4 1 4 1

 cut 縣，（n · ）））） · ），，n

### E8801 人人，國會人，於國日國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|人|人|，|國|1 1 1 1
2|克·馬斯|會|人|，|於|1 1 1 1
3|克爾（Mark|國|日|國|國|1 1 1 1

 offplan 縣在，國 · 會的，國 · 會議議會

 swap 縣人，國 · 會，　國 · 會，，國

 cut 縣	和團 · 代表	和	 · 和	義	

### E8802 縣孔的的的孔的的縣在的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|縣議員馬|縣|孔|的|的|3 4 4 4
2|克·馬斯|的|孔|的|的|4 4 4 4
3|克爾（Mark|縣|在|的|的|4 4 4 4

 offplan 縣的的的 · 奧團，的 · 國以，，

 swap 縣孔的的 · 的縣的的 · 縣縣的的

 cut 縣�的an · ataoan · anananan

## 116 train-s3774 

输入 例如，網路遊戲夢幻西遊將11月11日定名為單身節 

原生 ，並在遊戲中設置了許多單身元素 

原文 ，玩家在當天可以領取節日禮物

### A8801 ，，，，，在遊戲，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|，|1 1 1 1
2|中設置了|，|在|遊戲|，|1 1 1 1
3|許多單身元素|，|，|的|，|1 1 1 1

### A8802 ，，，是因為的，玩家可以的可以個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|是|1 1 1 1
2|中設置了|因為|的|，|玩家|1 1 1 1
3|許多單身元素|可以|的|可以|個|1 1 1 1

### B8801 ，␠，201將␠。↵↵␠節2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|␠|，|2|2 2 2 2
2|中設置了|0|1|將|␠|2 2 2 2
3|許多單身元素|。↵↵|␠|節|2|2 2 2 2

 cut ，,␠Day␠Day · ，，,， · ,,,，

### B8802 ，，玩家，，，遊戲，，，玩家， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|玩家|，|1 1 1 1
2|中設置了|，|，|遊戲|，|1 1 1 1
3|許多單身元素|，|，|玩家|，|1 1 1 1

 cut ，，，， · ，，，， · ，，，，

### C8801 ，，，␠這2。␠這1，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|␠|2 1 1 1
2|中設置了|這|2|。|␠|2 1 1 1
3|許多單身元素|這|1|，|␠|2 1 1 1

 offplan ，為，␠ · 1␠，␠ · 10，␠

 swap ，，，␠ · 這2。␠ · 這為遊戲␠

 cut ，EN␠Day, · ␠␠Day␠Day, · ␠␠Day␠Day.

### C8802 ，，，，，，玩家遊戲時，時， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|，|1 1 1 1
2|中設置了|，|，|玩家|遊戲|1 1 1 1
3|許多單身元素|時|，|時|，|1 1 1 1

 offplan ，，，將 · 於於1遊戲 · 中，22

 swap ，，，， · ，，玩家遊戲 · 時，時，

 cut ，，，， · ，，，n · ，，，，

### D8801 ，因為開為單時後為單會開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|因為|開|為|2 3 3 3
2|中設置了|單|時|後|為|3 2 2 3
3|許多單身元素|單|會|開|為|3 2 3 3

 cut ，␠day開i · ，將開為 · 1␠day開，

### D8802 ，，，這是一個，，，這，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|這|1 1 1 1
2|中設置了|是一個|，|，|，|4 1 1 1
3|許多單身元素|這|，|，|，|1 1 1 1

 cut ，，，， · ，，，， · ，，，，

### E8801 ，，，遊客	的202的會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|遊|2 1 1 1
2|中設置了|客|	|的|2|2 1 1 1
3|許多單身元素|0|2|的|會|2 1 1 1

 offplan ，，，2 · 01，會 · 在2，於

 swap ，，，遊 · 客↵國會 · 議↵國會

 cut ，人國↵ · 在	國會 · 的↵國會

### E8802 ，，，203，201，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在遊戲|，|，|，|2|4 4 4 4
2|中設置了|0|3|，|2|4 4 4 4
3|許多單身元素|0|1|，|，|4 4 4 4

 offplan ，，，， · ，遊戲，， · ，，，，

 swap ，，，2 · 012， · 這玩家，玩家

 cut ，�aan · 玩家�ean · 玩家�ean

## 117 train-s3088 

输入 新修的佛頭高12米，直徑8米，重1 

原生 000公斤，是世界上最大的佛像。佛 

原文 40噸左右，風格參考了當地出土的

### A8801 0。公斤。在在的在，在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|。|公斤|。|1 1 1 1
2|，是世界上最大的|在|在|的|在|1 1 1 1
3|佛像。佛|，|在|的|，|1 1 1 1

### A8802 022，是请问佛是什麼的？重 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|2|2|，|1 1 1 1
2|，是世界上最大的|是|请问|佛|是|1 1 1 1
3|佛像。佛|什麼|的|？|重|1 1 1 1

### B8801 0␠。␠佛佛佛␠佛是佛␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|␠|。|␠|2 2 2 2
2|，是世界上最大的|佛|佛|佛|␠|2 2 2 2
3|佛像。佛|佛|是|佛|␠|2 2 2 2

 cut 0，␠， · 是␠␠is， · ␠␠is␠ised

### B8802 002，千克，重量重量比1是是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|0|2|，|1 1 1 1
2|，是世界上最大的|千克|，|重量|重量|1 1 1 1
3|佛像。佛|比|1|是|是|1 1 1 1

 cut 0，。， · ，，の， · 佛，の↵↵

### C8801 001␠00␠␠00␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|0|1|␠|2 1 2 1
2|，是世界上最大的|0|0|␠|␠|2 1 2 1
3|佛像。佛|0|0|␠|␠|2 1 2 1

 offplan 0001 · 千克0是1 · 20的的

 swap 001␠ · 00␠␠ · 00␠␠

 cut 01。. · 5.。. · 公斤。。.

### C8802 .吨2吨，，重。␠A。1。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|.|吨|2|吨|1 1 1 1
2|，是世界上最大的|，|，|重|。|1 1 1 1
3|佛像。佛|␠A|。|1|。|1 1 1 1

 offplan .吨20 · 公斤，1重量 · 是，1重量

 swap .吨2吨 · ，，1。 · ，，佛到

 cut .，，_ · ，高修_ · ，，，_

### D8801 000為，0為為1式為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|0|0|為|3 2 2 3
2|，是世界上最大的|，|0|為|為|3 2 3 3
3|佛像。佛|1|式|為|為|3 2 2 3

 cut 0kg為， · ，↵↵為↵ · A↵為↵

### D8802 0吨1若要，地，請，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|吨|1|若|3 3 1 3
2|，是世界上最大的|要|，|地|，|4 1 1 1
3|佛像。佛|請|，|，|，|4 1 1 1

 cut 0，，n · 個，，n · 個大，n

### E8801 0，，10，佛的高是的會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|，|，|1|2 1 1 1
2|，是世界上最大的|0|，|佛|的|1 1 1 1
3|佛像。佛|高|是|的|會|1 1 1 1

 offplan 0011 · 千克001 · 千克是，米

 swap 0，，1 · 0，，2 · 0，，的

 cut 0，修2 · 0␠修的 · 佛␠修的

### E8802 02。吗？�？吗？␠�？吗 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|000公斤|0|2|。|吗|4 4 4 4
2|，是世界上最大的|？|�|？|吗|4 4 4 4
3|佛像。佛|？|␠�|？|吗|4 4 4 4

 offplan 02，吨 · ，，，， · ，它的的

 swap 02。吗 · ？这个它吗 · ？␠�？？↵↵

 cut 0␠kgo？ · ，�oan · 的�o的

## 118 train-s3141 

输入 這包括舉行選舉，其結果令蘇聯 

原生 政府和人民黨的領導人感到失望，也令 

原文 用來合法地吞併波蘭東部。

### A8801 和在的、以及在的、以及在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|和|在|的|、|1 1 1 1
2|的領導人感到|以及|在|的|、|1 1 1 1
3|失望，也令|以及|在|的|、|1 1 1 1

### A8802 政府和和國民政府政府國民和，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|政府|和|和|國|1 1 1 1
2|的領導人感到|民|政府|政府|國|1 1 1 1
3|失望，也令|民|和|，|國|1 1 1 1

### B8801 政府，的␠10和200的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|政府|，|的|␠|2 2 2 2
2|的領導人感到|1|0|和|2|2 2 2 2
3|失望，也令|0|0|的|，|2 2 2 2

 cut 政府in、y · 、、、、 · 、、、、

### B8802 和，國家由蘇，國家，國家，國家， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|和|，|國家|由|1 1 1 1
2|的領導人感到|蘇|，|國家|，|1 1 1 1
3|失望，也令|國家|，|國家|，|1 1 1 1

 cut 和峰（和 · 在峰、在 · 的峰的的

### C8801 政府的、␠以及␠。␠以及␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|政府|的|、|␠|2 1 1 1
2|的領導人感到|以及|␠|。|␠|2 1 1 1
3|失望，也令|以及|␠|。|␠|2 1 1 1

 offplan 政府俄選選 · 出選選為 · 1，選␠

 swap 政府的、␠ · 以及␠。␠ · 這␠。␠

 cut 和、的， · 以及、。， · 這，␠the，

### C8802 政府成為的的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|政府|成為|的|的|1 1 1 1
2|的領導人感到|，|，|，|，|1 1 1 1
3|失望，也令|，|，|，|，|1 1 1 1

 offplan 政府，的選 · 舉，，選 · 舉，，選

 swap 政府成為的的 · ，，，， · ，，1，

 cut 政府軍在. · 1，，. · ，，，，

### D8801 和政府為為所所後為所政府後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|和|政府|為|為|3 3 2 3
2|的領導人感到|所|所|後|為|3 3 2 3
3|失望，也令|所|政府|後|為|3 3 2 3

 cut 和政府為為 · 所政府黨， · ，;為為

### D8802 成為成為，，成為，，，成為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|成為|成為|，|，|4 1 1 1
2|的領導人感到|成為|，|，|，|4 1 1 1
3|失望，也令|成為|，|，|，|4 1 1 1

 cut 成為，與n · 個，，n · 個大，n

### E8801 政府蘇國國會政府國國會政府，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|政府|蘇|國|國|1 1 1 1
2|的領導人感到|會|政府|國|國|2 1 1 1
3|失望，也令|會|政府|，|國|2 1 1 1

 offplan 政府␠，國 · 會，，國 · 會，，國

 swap 政府政府國國 · 民政府國國 · 民民國國

 cut 政府␠�國國 · 民␠�國國 · 民	國國

### E8802 政府與的的國國，的國國，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|政府和人民黨|政府|與|的|的|4 4 4 4
2|的領導人感到|國|國|，|的|3 4 4 4
3|失望，也令|國|國|，|的|4 4 4 4

 offplan 政府國的的 · 國成為，， · 國蘇，的

 swap 政府與的的 · 國國，的 · 國國的，

 cut 和�aan · 國�o的 · 國�o的

## 119 train-s890 

输入 JR新大阪車站沒有第一~第十月台，從第十一月台開始編號，第 

原生 十一月台為第一月台，第十二月台 

原文 十一~十八月台為在來線，第廿

### A8801 十一月月月台為為，第為為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|月|月|月|1 1 1 1
2|第一月台，|台|為|為|，|1 1 1 1
3|第十二月台|第|為|為|，|1 1 1 1

### A8802 十一月月月台，，為第月，號 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|月|月|月|1 1 1 1
2|第一月台，|台|，|，|為|1 1 1 1
3|第十二月台|第|月|，|號|1 1 1 1

### B8801 十一，月1號␠站1號␠站1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|，|月|1|2 2 2 2
2|第一月台，|號|␠|站|1|2 2 2 2
3|第十二月台|號|␠|站|1|2 2 2 2

 cut 十一␠站en · は␠站en · 。↵。en

### B8802 十一1第一第十一1第第十一1第第 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|1|第一|第|1 1 1 1
2|第一月台，|十一|1|第|第|1 1 1 1
3|第十二月台|十一|1|第|第|1 1 1 1

 cut 十一台（は · ）））） · ），（␠

### C8801 十一為車␠10車␠1第車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|為|車|␠|2 1 1 1
2|第一月台，|1|0|車|␠|2 1 1 1
3|第十二月台|1|第|車|␠|2 1 1 1

 offplan 十一，車， · 是為車␠ · 1車車␠

 swap 十一為車␠ · 10車␠ · 10車␠

 cut 十一月線␠ · 1␠␠Lineon · ␠EN␠Stationon

### C8802 十一台第一到第十位1站，車的站 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|台|第一|到|1 1 1 1
2|第一月台，|第十|位|1|站|1 1 1 1
3|第十二月台|，|車|的|站|1 1 1 1

 offplan 十一台第一第一 · 列，站到 · 第第第第

 swap 十一台第一到 · 第十列第一站 · 為站為站

 cut 十一台站站 · 名為台站 · ，，，站

### D8801 十一0為為（車開為）車開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|0|為|為|3 3 3 3
2|第一月台，|（|車|開|為|3 3 3 3
3|第十二月台|）|車|開|為|3 4 2 4

 cut 十一月為為 · （車開為 · ）車開為

### D8802 十一1為至第，號，第，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|1|為|至|3 3 1 1
2|第一月台，|第|，|號|，|3 1 3 1
3|第十二月台|第|，|，|，|4 1 1 1

 cut 十一，號i · 月，，i · 月在，i

### E8801 十一1車車站↵↵201車車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|1|車|車|1 1 1 1
2|第一月台，|站|↵|↵|2|2 1 1 1
3|第十二月台|0|1|車|車|2 1 1 1

 offplan 十一1，第 · 十一1，第 · 十一1，第

 swap 十一1車車 · 站↵↵1 · 11，車

 cut 十一␠大阪站 · 為␠新車 · 站␠新↵

### E8802 十一111號起到113第1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|十一月台為|十一|1|1|1|4 4 4 4
2|第一月台，|號|起|到|1|4 4 4 4
3|第十二月台|1|3|第|1|4 4 4 4

 offplan 十一111 · 月1台台 · 為的的1

 swap 十一111 · 號起1， · 第為第，

 cut 十一十o车 · 站�車车 · 號�o车

## 120 train-s921 

输入 比較通用的一種解釋是，在大氣濕度接近飽和 

原生 時，氣體的溶解度最大，因此，當 

原文 狀態的時候，大氣中容易形成無數的冰

### A8801 時時的時，，的，，的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|時|的|時|1 1 1 1
2|的溶解度最大|，|，|的|，|1 1 1 1
3|，因此，當|，|的|的|，|1 1 1 1

### A8802 時時，氣體的的會發生和，會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|時|，|氣|1 1 1 1
2|的溶解度最大|體|的|的|會|3 1 1 1
3|，因此，當|發生|和|，|會|1 1 1 1

### B8801 時，的␠。↵0␠␠二氧化碳露值␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|，|的|␠|2 2 2 2
2|的溶解度最大|。↵|0|␠|␠|2 2 2 2
3|，因此，當|二氧化碳|露|值|␠|2 2 2 2

 cut 時␠air␠humidityity · ␠␠is␠ity · ␠,'sity

### B8802 時0當當時，可以可以說1將來 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|0|當|當|1 1 1 1
2|的溶解度最大|時|，|可以|可以|1 1 1 1
3|，因此，當|說|1|將|來|1 1 1 1

 cut 時時の的 · ，，、, · ，，の,

### C8801 時時的␠1␠。␠10濕␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|時|的|␠|2 2 2 1
2|的溶解度最大|1|␠|。|␠|2 2 2 1
3|，因此，當|1|0|濕|␠|2 1 2 1

 offplan 時時時␠ · 會氣。的 · 過程，。␠

 swap 時水平值的 · 變化最大。␠ · 這␠的的

 cut 時的的， · 氣的␠�␠ · 會␠␠�␠

### C8802 時時時時，，的濕度，，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|時|時|時|1 1 1 1
2|的溶解度最大|，|，|的|濕|1 1 1 1
3|，因此，當|度|，|，|。|1 1 1 1

 offplan 時時時条件下 · ，能的氣 · 體，溫溫

 swap 時時時時 · ，，的濕 · 度，，，

 cut 時的時的 · ，，，, · ，，的,

### D8801 時時時為晴值為為1為為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|時|時|為|3 3 3 3
2|的溶解度最大|晴|值|為|為|3 3 3 3
3|，因此，當|1|為|為|為|4 4 4 3

 cut 時␠when時為 · ，會為為 · ，，，，

### D8802 時时时的條件，，，氣，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|时|时|的|3 1 1 3
2|的溶解度最大|條件|，|，|，|2 1 1 1
3|，因此，當|氣|，|，|，|3 1 1 1

 cut 時時時i · ，，，i · 時大，n

### E8801 的濕的時，溫會會接近升濕會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|的|濕|的|時|2 1 1 1
2|的溶解度最大|，|溫|會|會|2 1 1 1
3|，因此，當|接近|升|濕|會|1 1 1 1

 offplan 的的濕濕 · 度中，會 · 有形成的會

 swap 的的濕濕 · 度下中0 · 0，的會

 cut 的時氣的 · 濕␠熱會 · 相␠熱↵

### E8802 時1的的值濕，的值濕的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|時，氣體|時|1|的|的|3 4 4 4
2|的溶解度最大|值|濕|，|的|3 4 4 4
3|，因此，當|值|濕|的|的|3 4 4 4

 offplan 時的的時 · ，1，0 · 01的0

 swap 時1的的 · 值濕，的 · 值在，的

 cut 時�的␠air · ␠�␠o␠air · ␠的␠的的

## 121 train-s3094 

输入 該市鎮總面積46.8平方公里，2 

原生 017年實現農業总产值1.2億元 

原文 009年時的人口為603人

### A8801 0年人人，在人，2在人， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|年|人|人|1 1 1 1
2|實現農業总产值|，|在|人|，|1 1 1 1
3|1.2億元|2|在|人|，|1 1 1 1

### A8802 012個村1，個鄉，，個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|1|2|個|1 1 1 1
2|實現農業总产值|村|1|，|個|1 1 1 1
3|1.2億元|鄉|，|，|個|1 1 1 1

### B8801 00鎮200的100、1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|0|鎮|2|2 2 2 2
2|實現農業总产值|0|0|的|1|2 2 2 2
3|1.2億元|0|0|、|1|2 2 2 2

 cut 0an,， · 2an鎮, · ，,,,

### B8802 0112年1總201總2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|1|1|2|1 1 1 1
2|實現農業总产值|年|1|總|2|1 1 1 1
3|1.2億元|0|1|總|2|1 1 1 1

 cut 0、のi · 市城のi · 市山はi

### C8801 00線，是1線␠1␠鎮␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|0|線|，|2 1 1 1
2|實現農業总产值|是|1|線|␠|2 2 2 1
3|1.2億元|1|␠|鎮|␠|2 2 2 1

 offplan 00線2 · 01線1 · 00線1

 swap 00人口␠ · 1␠總␠ · 1␠。␠

 cut 01␠House, · ␠␠␠House, · ␠␠␠House,

### C8802 0個1區鎮總11個鎮面區 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|個|1|區|1 1 1 1
2|實現農業总产值|鎮|總|1|1|1 1 1 1
3|1.2億元|個|鎮|面|區|1 1 1 1

 offplan 0個1區 · ，共12 · 個，1總

 swap 0個面區 · ，總1總 · 人人口1區

 cut 0鎮1縣 · ，，，. · ，，，.

### D8801 00開為10開為1縣開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|0|開|為|3 3 3 3
2|實現農業总产值|1|0|開|為|3 3 3 3
3|1.2億元|1|縣|開|為|3 3 3 3

 cut 0河開為 · 2河為為 · 1河為為

### D8802 01以上，全市，總，總，數， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|1|以上|，|3 3 1 1
2|實現農業总产值|全市|，|總|，|4 1 1 1
3|1.2億元|總|，|數|，|4 1 1 1

 cut 0，鎮i · 縣，，i · 縣，，i

### E8801 0，，20，，縣鎮↵，縣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|，|，|2|2 1 1 1
2|實現農業总产值|0|，|，|縣|1 1 1 1
3|1.2億元|鎮|↵|，|縣|2 1 1 1

 offplan 00，2 · 00，2 · 00，2

 swap 0，，縣 · 鎮↵，縣 · 鎮↵，縣

 cut 0␠鎮縣 · 1␠鎮↵ · 2↵市↵

### E8802 0011年01，全市0，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|017年|0|0|1|1|3 4 4 4
2|實現農業总产值|年|0|1|，|4 4 4 4
3|1.2億元|全市|0|，|的|4 4 4 4

 offplan 00，， · 總鎮的， · 總全市的，

 swap 0011 · 年0的人口 · 為總為為

 cut 0�oa · 鎮�oa · 總�oo

## 122 train-s1716 

输入 雖然車序一般而言不會變更，但如果有以下情況，控制中心或會要求部份或所有列車更換車序，或改派另一列車行走特定車序，原有 

原生 車序的列車將會被取消，並會 

原文 列車退出營運：港鐵列車（東

### A8801 車車車車序的車車車車車車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|車|車|車|1 1 1 1
2|車將會被|序|的|車|車|1 1 1 1
3|取消，並會|車|車|車|車|1 1 1 1

### A8802 車列車車序的會會被變變會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|列|車|車|1 1 1 1
2|車將會被|序|的|會|會|1 1 1 1
3|取消，並會|被|變|變|會|1 1 1 1

### B8801 車的車的序列、數，以及會車， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|的|車|的|2 2 2 2
2|車將會被|序列|、|數|，|2 2 2 2
3|取消，並會|以及|會|車|，|2 2 2 2

 cut 車␠車的 · 車␠車␠ · 會␠車␠

### B8802 車列車車序的會會被，會會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|列|車|車|1 1 1 1
2|車將會被|序|的|會|會|1 1 1 1
3|取消，並會|被|，|會|會|1 1 1 1

 cut 車車車␠ · 位␠車␠ · 速␠車␠

### C8801 車車車␠位␠�␠␠會會␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|車|車|␠|2 2 2 1
2|車將會被|位|␠�|␠|␠|2 1 1 1
3|取消，並會|會|會|␠|␠|2 1 1 1

 offplan 車車車列 · 車會車␠ · 。↵0。␠

 swap 車車車␠ · 位車␠␠ · 會的車␠

 cut 車車車. · 車車車. · 車車車.

### C8802 車車的車序，位。↵車會車， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|車|的|車|1 1 1 1
2|車將會被|序|，|位|。↵|1 1 1 1
3|取消，並會|車|會|車|，|1 1 1 1

 offplan 車車的車 · 序，配會 · 被，變會

 swap 車車的車 · 序，位， · 或，會，

 cut 車車車un · number，車un · number，車un

### D8801 車車為為車車開為車車開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|車|為|為|3 2 2 3
2|車將會被|車|車|開|為|3 3 2 3
3|取消，並會|車|車|開|為|3 3 2 3

 cut 車車車i · 和會系統為 · 此會系統，

### D8802 車車車的車，車，車，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|車|車|的|3 1 1 1
2|車將會被|車|，|車|，|4 1 1 1
3|取消，並會|車|，|，|，|4 1 2 1

 cut 車車車的 · 車，會t · 會，，↵

### E8801 列車車會被		車序	↵	 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|列|車|車|會|2 2 1 2
2|車將會被|被|	|	|車|2 1 1 1
3|取消，並會|序|	|↵|	|2 1 1 1

 offplan 列車車車 · 位␠，會 · 被␠，會

 swap 列的車車 · 輛↵↵會 · 變	車變

 cut 列車車車 · 次␠↵↵ · A␠車會

### E8802 車的的的車車，的車車的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|車序的列|車|的|的|的|3 4 4 4
2|車將會被|車|車|，|的|3 4 4 4
3|取消，並會|車|車|的|的|4 4 4 4

 offplan 車的的列 · 車號、可能 · 車1的1

 swap 車的的的 · 車車，的 · 車會，的

 cut 車路e的 · 車站e車 · 站Oee

## 123 train-s1700 

输入 溫坡街與威格莫爾街轉角是187 

原生 0年建成的，是當時的威格莫爾 

原文 9年斯特奇斯訴布里奇曼案的

### A8801 0年的，當時在街人轉的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|年|的|，|1 1 1 1
2|，是當時的|當時|在|街|人|1 1 1 1
3|威格莫爾|轉|的|的|，|1 1 1 1

### A8802 01的1811轉角1，轉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|1|的|1|1 1 1 1
2|，是當時的|8|1|1|轉|1 1 1 1
3|威格莫爾|角|1|，|轉|1 1 1 1

### B8801 00的，這␠街␠有␠街␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|0|的|，|2 2 2 2
2|，是當時的|這|␠|街|␠|2 2 2 2
3|威格莫爾|有|␠|街|␠|2 2 2 2

 cut 0␠橋的 · 兩␠␠and, · ␠,,,

### B8802 01與的轉1與與威1之間的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|1|與|的|1 1 1 1
2|，是當時的|轉|1|與|與|1 1 1 1
3|威格莫爾|威|1|之間|的|1 1 1 1

 cut 0的門的 · 對，門↵↵ · 答案的門↵↵

### C8801 00線␠11街␠1␠街␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|0|線|␠|1 1 1 1
2|，是當時的|1|1|街|␠|2 1 1 1
3|威格莫爾|1|␠|街|␠|2 1 1 1

 offplan 00線␠ · 1␠線␠ · 11街␠

 swap 00線␠ · 11街␠ · 11街␠

 cut 0路街, · 是路街, · 是路街,

### C8802 8，1街與與1到威街1街 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|8|，|1|街|1 1 1 1
2|，是當時的|與|與|1|到|1 1 1 1
3|威格莫爾|威|街|1|街|1 1 1 1

 offplan 8，2設計 · 在，的建築 · ，，↵建築

 swap 8，主路 · 與與，到 · 威街街街

 cut 0路車. · ↵，的, · ␠馬,,

### D8801 50開為10開為10開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|5|0|開|為|3 3 3 3
2|，是當時的|1|0|開|為|3 3 2 3
3|威格莫爾|1|0|開|為|4 2 2 3

 cut 5門開為 · 的門開為 · 的門開為

### D8802 01，一個位於，，，位於一個，該 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|1|，|一個|3 3 1 4
2|，是當時的|位於|，|，|，|4 1 1 1
3|威格莫爾|位於|一個|，|該|3 4 1 3

 cut 0，，n · 代表，，n · 代表大，n

### E8801 0街的國界↵街街與↵的與 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|街|的|國|2 1 1 1
2|，是當時的|界|↵|街|街|2 1 1 1
3|威格莫爾|與|↵|的|與|2 1 1 1

 offplan 01的1 · 01，1 · 81的1

 swap 0的的國 · 會↵↵1 · 81的國

 cut 0␠國ch · 國↵的的 · 國␠立	

### E8802 01的的轉1的的數，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|0年建成的|0|1|的|的|4 4 4 4
2|，是當時的|轉|1|的|的|3 4 4 4
3|威格莫爾|數|，|的|的|4 4 4 4

 offplan 01的1 · 02，1 · 80的1

 swap 01的的 · 轉兩，點 · 擊在1的

 cut 0�oa · 的�oa · ，w的的

## 124 train-s3794 

输入 安東尼為了和屋大維重修和好， 

原生 決定要為他建造一座大樓。他決定用 

原文 娶了屋大維的姐姐小屋大薇為

### A8801 他在的和的城的城牆建裡， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|他|在|的|和|1 1 1 1
2|建造一座大樓|的|城|的|城|1 1 1 1
3|。他決定用|牆|建|裡|，|1 1 1 1

### A8802 決定他他他他，，他他他他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|決定|他|他|他|1 1 1 1
2|建造一座大樓|他|，|，|他|1 1 1 1
3|。他決定用|他|他|他|他|1 1 1 1

### B8801 決定在請␠1␠␠␠位0的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|決定|在|請|␠|2 2 2 2
2|建造一座大樓|1|␠|␠|␠|2 2 2 2
3|。他決定用|位|0|的|␠|2 2 2 2

 cut 決定␠␠decideded · ␠to␠to␠to␠to · ␠to␠to␠to␠the

### B8802 他1他他會，他他他，他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|他|1|他|他|1 1 1 1
2|建造一座大樓|會|，|他|他|1 1 1 1
3|。他決定用|他|，|他|他|1 1 1 1

 cut 他，が␠ · 他的の␠ · 他之␠␠

### C8801 決定他了␠1␠。␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|決定|他|了|␠|2 1 1 1
2|建造一座大樓|1|␠|。|␠|2 1 1 1
3|。他決定用|1|␠|␠|␠|2 1 1 1

 offplan 決定在了了 · 個，。␠ · 這␠，␠

 swap 決定他了␠ · 1␠。␠ · 2␠。␠

 cut 決定了了， · 他，。， · ，，，，

### C8802 他就了到法，，，，，法， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|他|就|了|到|1 1 1 1
2|建造一座大樓|法|，|，|，|1 1 1 1
3|。他決定用|，|，|法|，|1 1 1 1

 offplan 他了了1 · 0，1到 · 1，1他

 swap 他就了到 · 一個，，的 · ，，法，

 cut 他上了n · 個的的n · 個，，n

### D8801 他了為為和的，為和他後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|他|了|為|為|3 2 2 3
2|建造一座大樓|和|的|，|為|3 2 2 3
3|。他決定用|和|他|後|為|2 2 2 3

 cut 便了開為 · 和公司開， · 和為為為

### D8802 決定了了他自己的，，的東西，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|決定|了|了|他|4 1 1 1
2|建造一座大樓|自己的|，|，|的|4 1 1 1
3|。他決定用|東西|，|，|，|4 1 1 1

 cut 決定，，n · 個，，n · 個大，n

### E8801 就，國國國在國國國的國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|就|，|國|國|2 1 1 1
2|建造一座大樓|國|在|國|國|1 1 1 1
3|。他決定用|國|的|國|國|1 1 1 1

 offplan 決定在，於 · 1城的於 · 城，，於

 swap 就修國國 · 的的的國 · 國。國國

 cut 就␠東於 · ␠␠國於 · ␠␠東於

### E8802 決定他他的父親在的的父親在的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|決定要為他|決定|他|他|的|4 4 4 4
2|建造一座大樓|父親|在|的|的|3 4 4 4
3|。他決定用|父親|在|的|的|4 4 4 4

 offplan 決定請，， · ，他，， · ，，，，

 swap 決定請他的 · 兒子父親去來 · 幫的，，

 cut 決定�e的 · ，�的的 · ，e的的

## 125 train-s708 

输入 從兩漢一直到唐宋時期，成都平原的蜀綉、蜀錦、藤 

原生 花、蜀豆、蜀椒、蜀椒、蜀 

原文 藝、竹器、漆器等奢侈品營造工

### A8801 花、的、、花、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|的|、|1 1 1 1
2|、蜀椒、|、|花|、|、|1 1 1 1
3|蜀椒、蜀|、|、|、|、|1 1 1 1

### A8802 花、、蜀豆、、蜀草、、蜀 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|、|蜀|1 1 1 1
2|、蜀椒、|豆|、|、|蜀|1 1 1 1
3|蜀椒、蜀|草|、|、|蜀|1 1 1 1

### B8801 �，、，等，等，、，、， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|�|，|、|，|2 2 2 2
2|、蜀椒、|等|，|等|，|2 2 2 2
3|蜀椒、蜀|、|，|、|，|2 2 2 2

 cut 蔓、、、 · 、、、, · 等,,,

### B8802 花、蜀和蜀等等都成為，以以 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|蜀|和|1 1 1 1
2|、蜀椒、|蜀|等|等|都|1 1 1 1
3|蜀椒、蜀|成為|，|以|以|1 1 1 1

 cut 花、、、 · 、、、、 · 、、、、

### C8801 花、、␠、、。␠、␠、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|、|␠|2 2 2 2
2|、蜀椒、|、|、|。|␠|2 2 2 2
3|蜀椒、蜀|、|␠|、|␠|2 2 2 2

 offplan 花、都， · 以及、，␠ · 、、，␠

 swap 花、、␠ · 、、。␠ · 、、、␠

 cut 花、的， · 以及、花， · 等，花，

### C8802 花、蜀、蜀，、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|蜀|、|1 1 1 1
2|、蜀椒、|蜀|，|、|、|1 1 1 1
3|蜀椒、蜀|、|、|、|、|1 1 1 1

 offplan 花，蜀、 · �，、、 · 、、、、

 swap 花都蜀、 · 蜀、出、 · 蜀，、、

 cut 花、、、 · 、、、、 · 、，、、

### D8801 花等開為主種後為主種開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|等|開|為|3 3 3 3
2|、蜀椒、|主|種|後|為|3 3 3 3
3|蜀椒、蜀|主|種|開|為|3 3 2 3

 cut 花等開為 · 主的花卉， · 稱在開為

### D8802 花、、、、、等，都是成為等， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|、|、|1 1 1 1
2|、蜀椒、|、|、|等|，|1 1 1 1
3|蜀椒、蜀|都是|成為|等|，|1 1 1 1

 cut 花、、u · 、、、u · 、、、u

### E8801 花、，、、，，、、，，、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|花|、|，|、|4 1 1 1
2|、蜀椒、|、|，|，|、|1 1 1 1
3|蜀椒、蜀|、|，|，|、|1 1 1 1

 offplan 花、、都 · 花、、蜀 · 花、、蜀

 swap 花，，、 · 、，，、 · 、、，、

 cut 花、、、 · 、␠、、 · 、␠、、

### E8802 蔓�的的種、，，都蜀的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|花、蜀豆|蔓|�|的|的|3 4 4 4
2|、蜀椒、|種|、|，|，|3 4 4 4
3|蜀椒、蜀|都|蜀|的|的|4 4 4 4

 offplan 蔓、、等 · 都的，的 · ，以，，

 swap 蔓蜀、、 · 蜀蜀，蜀 · 蜀蜀、的

 cut 蔓�的的 · 種�的的 · 種␠�的的

## 126 train-s3119 

输入 如果沒有親姐妹，就與王室血統中最近的女 

原生 皇相關。如果王室血統中最近的女 

原文 親屬通婚，如堂姐妹、姪女

### A8801 皇在的。␠在的，␠在的血 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|在|的|。|1 1 1 1
2|王室血統|␠|在|的|，|1 1 1 1
3|中最近的女|␠|在|的|血|1 1 1 1

### A8802 皇女，是誰王王女皇↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|女|，|是|1 1 1 1
2|王室血統|誰|王|王|女|1 1 1 1
3|中最近的女|皇|↵↵|↵↵|↵↵|1 1 1 1

### B8801 皇，是，請，。␠這␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|，|是|，|2 2 2 2
2|王室血統|請|，|。|␠|2 2 2 2
3|中最近的女|這|␠|的|␠|2 2 2 2

 cut 皇ie的的 · 血l有, · 如果l的的

### B8802 皇，誰來是？？是誰，沒有沒有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|，|誰|來|1 1 1 1
2|王室血統|是|？|？|是|1 1 1 1
3|中最近的女|誰|，|沒有|沒有|1 1 1 1

 cut 皇，（. · ）））） · ），（.

### C8801 血血。␠這␠。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|血|血|。|␠|2 2 2 1
2|王室血統|這|␠|。|␠|2 2 2 1
3|中最近的女|這|␠|。|␠|2 1 1 1

 offplan 血，。， · 。的。␠ · 這。。␠

 swap 血血。␠ · 這␠。␠ · 這␠。␠

 cut 係人。， · 這，␠the， · ␠是,,,

### C8802 皇，者嗎？，王，是，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|，|者|嗎|1 1 1 1
2|王室血統|？|，|王|，|1 1 1 1
3|中最近的女|是|，|，|，|1 1 1 1

 offplan 皇，。來 · ，，，家族 · ，，，血

 swap 皇，者， · 王，王， · 王，王，

 cut 皇，婚_ · ，，，_ · 。，。,

### D8801 皇血為為，關係關係是↵的關係關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|血|為|為|3 3 2 3
2|王室血統|，|關係|關係|是|3 2 2 3
3|中最近的女|↵|的|關係|關係|4 2 2 2

 cut 皇係為i · ↵。。i · 和↵↵為i

### D8802 婿，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|婿|，|，|，|4 1 1 1
2|王室血統|，|，|，|，|4 1 1 1
3|中最近的女|，|，|，|，|4 1 1 1

 cut 婿，，c · yr，，n · ina，，i

### E8801 係姓，公主。	的則，，，家族 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|係|姓|，|公主|1 1 1 1
2|王室血統|。|	|的|則|1 1 1 1
3|中最近的女|，|，|，|家族|1 1 1 1

 offplan 係女，會 · 不會↵的↵ · ↵↵↵↵↵↵王

 swap 係姓，會 · 是姓王於 · （的的於

 cut 係or姐妹的 · 親太姐妹son · ，or的,

### E8802 皇的的的女兒王的的女兒的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|皇相關。如果|皇|的|的|的|4 4 4 4
2|王室血統|女兒|王|的|的|4 4 4 4
3|中最近的女|女兒|的|的|的|4 4 4 4

 offplan 皇親，的 · 子。的的 · 女兒孫，，

 swap 皇的的的 · 女兒的的的 · 的的的的

 cut 皇�ean · mar�ean · 結he的

## 127 train-s1829 

输入 無黨團結聯盟可以說彙集了過去民主聯盟、無黨籍 

原生 聯盟、黨派聯盟、團體聯盟 

原文 聯盟與全國民主非政黨聯盟等立

### A8801 聯盟的、無黨組、無黨組、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|盟|的|、|1 1 1 1
2|派聯盟、|無|黨|組|、|1 1 1 1
3|團體聯盟|無|黨|組|、|1 1 1 1

### A8802 聯和黨團結的，的確，，黨 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|和|黨|團|1 1 1 1
2|派聯盟、|結|的|，|的|1 1 1 1
3|團體聯盟|確|，|，|黨|1 1 1 1

### B8801 聯、的␠、␠、␠、␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|、|的|␠|2 2 2 2
2|派聯盟、|、|␠|、|␠|2 2 2 2
3|團體聯盟|、|␠|的|␠|2 2 2 2

 cut 聯、、联盟 · 聯、等、 · 等、等、

### B8802 聯、無的黨、黨無黨、無、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|、|無|的|1 1 1 1
2|派聯盟、|黨|、|黨|無|1 1 1 1
3|團體聯盟|黨|、|無|、|1 1 1 1

 cut 聯、、、 · 、山、、 · 、山、、

### C8801 聯的、␠、黨。␠這、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|的|、|␠|2 2 2 1
2|派聯盟、|、|黨|。|␠|2 2 2 1
3|團體聯盟|這|、|、|␠|2 2 2 1

 offplan 聯、、的 · 優，。, · 這的。,

 swap 聯的、␠ · 、黨。␠ · 這␠。␠

 cut 聯的聯␠ · 、的。␠ · 、␠。↵,

### C8802 聯會、、、團、黨、、的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|會|、|、|1 1 1 1
2|派聯盟、|、|團|、|黨|1 1 1 1
3|團體聯盟|、|、|的|、|1 1 1 1

 offplan 聯團、團 · 體、、團 · 體，等等

 swap 聯團、、 · 、黨、、 · 、等的、

 cut 聯�、、 · 、、團團 · 等，的n

### D8801 聯職為為的的後為，所以為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|職|為|為|3 3 2 3
2|派聯盟、|的|的|後|為|3 2 2 3
3|團體聯盟|，|所以|為|為|3 3 2 3

 cut 聯聯開為 · 的的黨， · 但會為為

### D8802 聯、、的經驗，，兩黨，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|、|、|的|4 1 1 1
2|派聯盟、|經驗|，|，|兩|3 1 1 1
3|團體聯盟|黨|，|，|，|1 1 1 1

 cut 聯軍、c · pi體聯n · 等、等n

### E8801 聯人的會體↵↵20人，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|人|的|會|2 1 1 1
2|派聯盟、|體|↵|↵|2|2 1 1 1
3|團體聯盟|0|人|，|國|2 1 1 1

 offplan 聯的的國 · 民，的國 · 民，，國

 swap 聯人的黨 · 團␠的國 · 民␠的國

 cut 聯␠�政會 · 、	　↵ · A↵黨團

### E8802 聯的的的優、、的優的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|聯盟、黨|聯|的|的|的|3 3 4 4
2|派聯盟、|優|、|、|的|3 4 4 4
3|團體聯盟|優|的|的|的|3 4 4 4

 offplan 聯的的的 · 經驗各，的 · 對於中國的的

 swap 聯的的的 · 優、、的 · 優的的的

 cut 聯�的的 · 優␠�的的 · 組␠�的的

## 128 train-s2535 

输入 紐約地區的14條鐵路線，其中 

原生 12條是鐵路公司運營，另有2 

原文 8條可通往美國各地以及加拿大和墨西哥等。

### A8801 1有線線路在為，1在為線 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|1|有|線|線|1 1 1 1
2|鐵路公司運|路|在|為|，|1 1 1 1
3|營，另有2|1|在|為|線|1 1 1 1

### A8802 11有線鐵1，線路1有有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|1|1|有|線|1 1 1 1
2|鐵路公司運|鐵|1|，|線|1 1 1 1
3|營，另有2|路|1|有|有|1 1 1 1

### B8801 有0鐵␠10線␠10鐵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|有|0|鐵|␠|2 2 2 2
2|鐵路公司運|1|0|線|␠|2 2 2 2
3|營，另有2|1|0|鐵|␠|2 2 2 2

 cut 有␠線a · 、,線， · ,、、、

### B8802 11鐵有鐵1是，鐵1鐵， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|1|1|鐵|有|1 1 1 1
2|鐵路公司運|鐵|1|是|，|1 1 1 1
3|營，另有2|鐵|1|鐵|，|1 1 1 1

 cut 1鐵線i · 為鐵は， · ，，，，

### C8801 有1線␠1␠鐵␠1␠線␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|有|1|線|␠|2 1 2 1
2|鐵路公司運|1|␠|鐵|␠|2 1 1 1
3|營，另有2|1|␠|線|␠|2 1 1 1

 offplan 有線線鐵 · 路線線␠ · 1␠線␠

 swap 有1線␠ · 1␠鐵␠ · 1␠線␠

 cut 1線線, · ␠,線, · ␠,線,

### C8802 有號的線路鐵，至今，1站 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|有|號|的|線|1 1 1 1
2|鐵路公司運|路|鐵|，|至|1 1 1 1
3|營，另有2|今|，|1|站|1 1 1 1

 offplan 有號的線 · 路鐵，。↵ · A紐的鐵

 swap 有號1線 · ，鐵的鐵 · 路，，線

 cut 有田鐵線 · 、田站線 · 、田、線

### D8801 10開為鐵1開為鐵鐵鐵為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|1|0|開|為|3 3 3 3
2|鐵路公司運|鐵|1|開|為|3 4 3 3
3|營，另有2|鐵|鐵|鐵|為|3 3 3 3

 cut 1線開為 · 1為為為 · 1為為為

### D8802 約，鐵鐵路，鐵，鐵，鐵， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|約|，|鐵|鐵|4 1 1 1
2|鐵路公司運|路|，|鐵|，|4 4 1 1
3|營，另有2|鐵|，|鐵|，|4 1 4 1

 cut 約鐵鐵tr · ains，，n · 代表，，n

### E8801 11鐵鐵路線線鐵路↵，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|1|1|鐵|鐵|2 1 1 1
2|鐵路公司運|路|線|線|鐵|2 1 1 1
3|營，另有2|路|↵|，|2|2 1 1 1

 offplan 11的鐵 · 路1，國 · 鐵1，國

 swap 11的鐵 · 路↵11 · 號，，鐵

 cut 1␠國線 · （␠線線 · 線␠路線

### E8802 1有1的鐵，鐵的運運運的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|12條是|1|有|1|的|4 4 4 4
2|鐵路公司運|鐵|，|鐵|的|4 4 4 4
3|營，另有2|運|運|運|的|3 4 4 4

 offplan 1有的的 · 鐵線，1 · 4北京的1

 swap 1有1的 · 鐵鐵鐵鐵 · 鐵鐵，鐵

 cut 1␠�ea · 線�oa · 線�oa

## 129 train-s2373 

输入 利特維年科專長打擊有組織罪案，在1998年，他聲稱鮑里斯·別列佐 

原生 夫（Boris␠Berezovsky）在199 

原文 夫斯基被FSB列入暗殺名單之中，

### A8801 夫在的（）在））被的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|在|的|（|1 1 1 1
2|␠Berezovsky）|）|在|）|）|1 1 1 1
3|在199|被|的|的|，|1 1 1 1

### A8802 夫（（在11））在1犯） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|（|（|在|1 1 1 1
2|␠Berezovsky）|1|1|）|）|1 1 1 1
3|在199|在|1|犯|）|1 1 1 1

### B8801 夫，已23␠的200被␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|，|已|2|2 2 2 2
2|␠Berezovsky）|3|␠|的|2|2 2 2 2
3|在199|0|0|被|␠|2 2 2 2

 cut 夫y、i · 的enyi · 是yyi

### B8802 （的是是個的罪的主他是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|（|的|是|是|1 1 1 1
2|␠Berezovsky）|個|的|罪|的|1 1 1 1
3|在199|主|他|是|，|1 1 1 1

 cut （的（（ · ）））） · ），（）

### C8801 夫為、␠22，␠22、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|為|、|␠|2 2 1 1
2|␠Berezovsky）|2|2|，|␠|2 2 1 1
3|在199|2|2|、|␠|2 1 1 1

 offplan 夫家族，在 · 美國1公司犯罪 · 0的公司1

 swap 夫為、␠ · 2、，␠ · 3是、␠

 cut 夫的的， · 一名的的， · 被的的，

### C8802 （是1的名年組織罪案，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|（|是|1|的|1 1 1 1
2|␠Berezovsky）|名|年|組織|罪|1 1 1 1
3|在199|案|，|的|的|1 1 1 1

 offplan （有1組織 · 罪，罪罪 · 名，1有

 swap （是1的 · 年名組織罪 · 案，主。

 cut 夫（下. · ）））） · ），了，

### D8801 和政府為為反他開為反罪開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|和|政府|為|為|2 3 2 3
2|␠Berezovsky）|反|他|開|為|3 3 2 3
3|在199|反|罪|開|為|3 3 2 3

 cut 和政府為為 · 反案開i · ，案開為

### D8802 夫，，，為，，，與，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|，|，|，|4 4 4 4
2|␠Berezovsky）|為|，|，|，|4 4 4 4
3|在199|與|，|，|的|4 1 4 1

 cut 夫，（or · ）））） · 為，，，

### E8801 夫在犯犯11案22，的後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|在|犯|犯|1 1 1 1
2|␠Berezovsky）|1|1|案|2|1 2 1 1
3|在199|2|，|的|後|2 1 1 1

 offplan （在，曾 · 於，，國 · 國，，國

 swap 夫在犯犯 · 1的案2 · 2的，時

 cut 夫	國於 · 1丹國	 · 國	國	

### E8802 夫在的的犯罪、，的罪被，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|夫（Boris|夫|在|的|的|4 4 4 4
2|␠Berezovsky）|犯罪|、|，|的|3 4 4 4
3|在199|罪|被|，|的|4 4 4 4

 offplan 夫在的的 · 犯罪的，的 · ，法院，的

 swap 夫在的的 · 「2的的 · 」是，的

 cut 夫�oan · （�o案 · ））o的

## 130 train-s710 

输入 在整個戰國時期，有許多偉大的名將 

原生 ，如韓信、張良、蘇秦、蘇 

原文 或軍事家，可參看武廟十哲

### A8801 ，在的。␠在的。␠在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|在|的|。|1 1 1 1
2|、張良、|␠|在|的|。|1 1 1 1
3|蘇秦、蘇|␠|在|的|。|1 1 1 1

### A8802 ，如在他們的的的的戰時，他們 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|如|在|他們|1 1 1 1
2|、張良、|的|的|的|的|1 1 1 1
3|蘇秦、蘇|戰|時|，|他們|1 1 1 1

### B8801 。在在，他們的的␠事␠時代␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|。|在|在|，|2 2 2 2
2|、張良、|他們|的|的|␠|2 2 2 2
3|蘇秦、蘇|事|␠|時代|␠|2 2 2 2

 cut ，,,, · 。,,, · 。␠,,

### B8802 ，戰他們，如，他們他們，，戰， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|戰|他們|，|1 1 1 1
2|、張良、|如|，|他們|他們|1 1 1 1
3|蘇秦、蘇|，|，|戰|，|1 1 1 1

 cut ，，（， · ）））） · ），（）

### C8801 ，在。␠這␠。␠這戰。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|在|。|␠|2 2 2 1
2|、張良、|這|␠|。|␠|2 1 2 1
3|蘇秦、蘇|這|戰|。|␠|2 1 2 1

 offplan ，如，␠ · 、␠，␠ · 、␠，␠

 swap ，如。␠ · 陳␠。␠ · 、␠。␠

 cut ，，，， · ，，␠the， · ，，，，

### C8802 ，在，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|在|，|，|1 1 1 1
2|、張良、|，|，|，|，|1 1 1 1
3|蘇秦、蘇|，|，|，|，|1 1 1 1

 offplan ，在，， · ，，中戰 · 國，戰戰

 swap ，在，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8801 ，政治為為他們的，為他們人民為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|政治|為|為|3 3 2 3
2|、張良、|他們|的|，|為|3 3 2 3
3|蘇秦、蘇|他們|人民|為|為|3 3 2 3

 cut ，在為為 · 國戰爭的 · 過程中中開中

### D8802 ，他們，他們們，，，他們，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|他們|，|他們|1 1 1 1
2|、張良、|們|，|，|，|1 1 1 1
3|蘇秦、蘇|他們|，|，|，|1 1 1 1

 cut ，，，u · 為，uu · 為，，u

### E8801 ，，國國的，國國的，國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|，|國|國|1 1 1 1
2|、張良、|的|，|國|國|2 1 1 1
3|蘇秦、蘇|的|，|國|國|2 1 1 1

 offplan ，在，中國 · 的，國國 · 的的，國

 swap ，，國國 · 的	國國 · 的	，國

 cut ，␠�國↵ · A↵國國 · 國↵國↵

### E8802 ，如，，，�，，，趙，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如韓信|，|如|，|，|4 4 4 4
2|、張良、|，|�|，|，|4 4 4 4
3|蘇秦、蘇|，|趙|，|，|4 4 4 4

 offplan ，在，， · ，中國的， · ，的，，

 swap ，如，， · ，張，的 · ，孙，，

 cut ，�中國s · 史�o的 · 歷史�o軍

## 131 train-s3176 

输入 清朝官服最常見的是一種比袍短而比褂長 

原生 的裝飾，稱為“比褂”，其主要 

原文 的「外套」，或稱「外褂」、「

### A8801 ，的的，其在稱，上的的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|，|的|的|，|1 1 1 1
2|稱為“比|其|在|稱|，|1 1 1 1
3|褂”，其主要|上|的|的|、|1 1 1 1

### A8802 的的，比袍的袍是什麼的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|的|，|比|1 1 1 1
2|稱為“比|袍|的|袍|是|1 1 1 1
3|褂”，其主要|什麼|的|，|，|1 1 1 1

### B8801 的長,␠這種長,␠通常␠,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|長|,|␠|2 2 2 2
2|稱為“比|這種|長|,|␠|2 2 2 2
3|褂”，其主要|通常|␠|,|␠|2 2 2 2

 cut 的␠suit,, · 也,,, · ,,,,

### B8802 的的官的服官官上衣官。上 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|的|官|的|1 1 1 1
2|稱為“比|服|官|官|上|1 1 1 1
3|褂”，其主要|衣|官|。|上|1 1 1 1

 cut 的袍，↵↵ · A山の↵↵ · B山の↵↵

### C8801 的的式␠服是。␠1␠。官 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|的|式|␠|2 2 2 1
2|稱為“比|服|是|。|␠|2 2 1 1
3|褂”，其主要|1|␠|。|官|2 1 1 1

 offplan 的長长␠ · 。↵↵␠式冠 · ↵↵式↵↵冠

 swap 的的式␠ · 。↵↵␠↵↵袍 · ↵↵褂。␠

 cut 的長長, · 稱衣。, · 是衣。,

### C8802 的，的的裝，，。，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|，|的|的|1 1 1 1
2|稱為“比|裝|，|，|。|1 1 1 1
3|褂”，其主要|，|，|，|，|1 1 1 1

 offplan 的，的裝 · 飾，，裝 · 飾，，，

 swap 的比的的 · 裝，式。 · 上，最，

 cut 的，的, · ，，，, · ，，，,

### D8801 的裝裝為____。為為官時時為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|裝|裝|為|4 3 2 3
2|稱為“比|____|。|為|為|3 2 2 3
3|褂”，其主要|官|時|時|為|3 2 2 3

 cut 的袍為為 · 稱↵為↵ · A↵↵↵↵↵↵

### D8802 的的，長袍，，袍領，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|的|，|長|1 1 1 1
2|稱為“比|袍|，|，|袍|1 1 1 1
3|褂”，其主要|領|，|，|，|1 1 1 1

 cut 的，，u · 形，，u · 形，，u

### E8801 的袍官1/官官袍，↵式↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|袍|官|1|2 1 1 1
2|稱為“比|/|官|官|袍|2 1 1 1
3|褂”，其主要|，|↵|式|↵|2 1 1 1

 offplan 的裝官的 · 裝官官␠ · 。↵↵袍袍1

 swap 的袍官官 · 服官官官 · 官官官官

 cut 的式官↵ · A官官服 · ↵↵官↵

### E8802 的裝的的裝官，，稱�，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的裝飾，|的|裝|的|的|4 3 4 4
2|稱為“比|裝|官|，|，|3 4 4 4
3|褂”，其主要|稱|�|，|的|4 4 4 4

 offplan 的裝的的 · 裝是，， · 稱比的，

 swap 的的的的 · 裝裝,的 · 叫�,的

 cut 的�的的 · 裝宋的的 · ，)的的

## 132 train-s803 

输入 撿紅點為一種撲克牌遊戲，在僅用一副 

原生 牌的遊戲中，每張牌的點數都是 

原文 52張牌的情況下僅適合2到4

### A8801 牌牌的牌局中中中，的點， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|牌|的|牌|1 1 1 1
2|，每張牌|局|中|中|中|1 1 1 1
3|的點數都是|，|的|點|，|1 1 1 1

### A8802 牌的牌的遊戲中，為玩家1，牌 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|的|牌|的|1 1 1 1
2|，每張牌|遊戲|中|，|為|1 1 1 1
3|的點數都是|玩家|1|，|牌|1 1 1 1

### B8801 牌，牌的點值數，可以␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|，|牌|的|2 2 2 2
2|，每張牌|點|值|數|，|2 2 2 2
3|的點數都是|可以|␠|的|␠|2 2 2 2

 cut 牌␠牌牌 · 面␠牌␠ · 1␠␠␠

### B8802 牌小紅的牌牌中中獎，�有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|小|紅|的|1 1 1 1
2|，每張牌|牌|牌|中|中|1 1 1 1
3|的點數都是|獎|，|�|有|1 1 1 1

 cut 牌牌牌␠ · 1時紅␠ · 2，，␠

### C8801 牌的牌␠類中中␠一種的。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|的|牌|␠|2 2 2 1
2|，每張牌|類|中|中|␠|2 1 1 1
3|的點數都是|一種|的|。|␠|2 1 1 1

 offplan 牌的牌牌 · 中下中大 · 於小牌␠

 swap 牌的牌␠ · 類中中␠ · 一種的。␠

 cut 牌牌牌, · 每牌牌, · 每牌點,

### C8802 牌紅的牌局，中中等大的點 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|紅|的|牌|1 1 1 1
2|，每張牌|局|，|中|中|1 1 1 1
3|的點數都是|等|大|的|點|1 1 1 1

 offplan 牌，的牌 · 局，中遊戲 · 位，的對

 swap 牌牌的牌 · 局中中遊戲 · ，，的時

 cut 牌�的牌 · 局中中n · 張，的n

### D8801 牌牌為為的牌後為，遊戲為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|牌|為|為|3 2 2 3
2|，每張牌|的|牌|後|為|2 2 2 2
3|的點數都是|，|遊戲|為|為|3 2 2 3

 cut 牌牌牌為 · 1牌為為 · 1點為為

### D8802 牌，的牌點，下，紅，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|，|的|牌|4 1 1 1
2|，每張牌|點|，|下|，|1 1 1 1
3|的點數都是|紅|，|，|，|4 1 1 1

 cut 牌紅牌牌 · 後，，， · ，紅，，

### E8801 牌牌的中國象牌中遊戲。	的2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|牌|的|中國|2 1 2 1
2|，每張牌|象|牌|中|遊戲|2 1 1 1
3|的點數都是|。|	|的|2|2 1 1 1

 offplan 牌牌的牌 · 局中中遊戲 · 。↵者↵

 swap 牌牌的牌 · 遊戲中中遊戲 · 者↵者於

 cut 牌牌牌牌 · 的␠牌↵ · 在	�red

### E8802 牌的的的遊戲來中下一個遊戲，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌的遊戲中|牌|的|的|的|4 4 4 4
2|，每張牌|遊戲|來|中|下|4 4 4 4
3|的點數都是|一個|遊戲|，|的|4 4 4 4

 offplan 牌的的的 · 遊戲中中中 · 間的的的

 swap 牌的的的 · 遊戲下下的 · 遊戲遊戲，的

 cut 牌�的的 · 遊戲)的的 · 遊戲)的的

## 133 train-s944 

输入 11月17日，石原慎太郎剛創建僅四天的太陽黨併入 

原生 日本語語法學研究會，成為該會的 

原文 日本維新會，石原將出任新的維新

### A8801 “在的，而在的。在在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|“|在|的|，|1 1 1 1
2|學研究會，|而|在|的|。|1 1 1 1
3|成為該會的|在|在|的|。|1 1 1 1

### A8802 日本，，為日本的日本日本語，，日本 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|，|，|為|1 1 1 1
2|學研究會，|日本|的|日本|日本|1 1 1 1
3|成為該會的|語|，|，|日本|1 1 1 1

### B8801 日本，的200的200成為2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|，|的|2|2 2 2 2
2|學研究會，|0|0|的|2|2 2 2 2
3|成為該會的|0|0|成為|2|2 2 2 2

 cut 日本␠的a · 股␠公司， · 成為an␠Inca

### B8802 日本，後，日本，石成為日本，日本日本 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|，|後|，|1 1 1 1
2|學研究會，|日本|，|石|成為|1 1 1 1
3|成為該會的|日本|，|日本|日本|1 1 1 1

 cut 日本，の， · 成為，、i · ，，。i

### C8801 日本日本黨␠。↵日本。␠2石。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|日本|黨|␠|2 1 1 1
2|學研究會，|。↵|日本|。|␠|2 1 1 1
3|成為該會的|2|石|。|␠|2 1 1 1

 offplan 日本日本黨␠ · 。↵␠公司␠ · 有限公司0公司␠

 swap 日本日本黨␠ · 。↵日本。␠ · 2石。␠

 cut 日本の公司， · 成為の公司， · 並の公司.

### C8802 了日本，「，，日，，，日， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|了|日本|，|「|1 1 1 1
2|學研究會，|，|，|日|，|1 1 1 1
3|成為該會的|，|，|日|，|1 1 1 1

 offplan 了日本，國際 · 政治，組織組織 · ，，，。

 swap 了日本，「 · ，，日， · ，，日，

 cut 了子，u · 2，力u · 2，，u

### D8801 法國開為法-後為法時開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|法|國|開|為|3 3 2 3
2|學研究會，|法|-|後|為|3 2 2 3
3|成為該會的|法|時|開|為|3 2 2 3

 cut 法公司開為 · 法公司後， · ，公司開為

### D8802 日本，，日本首相，團，首相，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|，|，|日本|3 1 1 3
2|學研究會，|首相|，|團|，|4 1 1 1
3|成為該會的|首相|，|，|，|4 1 1 1

 cut 日本，，i · -n，，u · -n，，u

### E8801 日本日，國會↵，國會↵，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|日|，|國|1 1 1 1
2|學研究會，|會|↵|，|國|2 1 1 1
3|成為該會的|會|↵|，|國|2 1 1 1

 offplan 日本␠，國 · 會，，國 · 會，，國

 swap 日本（，國 · 會↵，國 · 會↵，國

 cut 日本␠國國 · 民␠黨社 · 民␠政↵↵

### E8802 日本的的的軍國，，並與的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|日本語語法|日本|的|的|的|4 4 4 4
2|學研究會，|軍|國|，|，|4 4 4 4
3|成為該會的|並|與|的|的|4 4 4 4

 offplan 日本，的的 · 確總，2 · 01，1

 swap 日本的的的 · 軍日本，， · 並日本的的

 cut 日本�aan · w�aa · ，␠�a的

## 134 train-s145 

输入 東勝鄉位於中華人民共和國四川省資陽市安岳縣，距離龍 

原生 溪鎮約10公里，距離安岳縣政府 

原文 台鎮6公里，位於四川盆地中偏西部，

### A8801 安縣公里，是在勝，安的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|安|縣|公里|，|1 1 1 1
2|0公里，距離|是|在|勝|，|1 1 1 1
3|安岳縣政府|安|的|的|，|1 1 1 1

### A8802 溪市縣縣政府111公里公里，公里 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|溪|市|縣|縣|1 1 1 1
2|0公里，距離|政府|1|1|1|1 1 1 1
3|安岳縣政府|公里|公里|，|公里|1 1 1 1

### B8801 溪市縣200公里000距離1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|溪|市|縣|2|2 2 2 2
2|0公里，距離|0|0|公里|0|2 2 2 2
3|安岳縣政府|0|0|距離|1|2 2 2 2

 cut 溪␠縣2 · 0␠␠， · ␠�␠␠␠

### B8802 安區主距離為1約為11距離距離 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|安|區|主|距離|1 1 1 1
2|0公里，距離|為|1|約|為|1 1 1 1
3|安岳縣政府|1|1|距離|距離|1 1 1 1

 cut 安山門i · 公里1ii · 公里，，i

### C8801 溪市城␠10區␠10␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|溪|市|城|␠|2 2 1 1
2|0公里，距離|1|0|區|␠|2 1 1 1
3|安岳縣政府|1|0|␠|␠|2 1 2 1

 offplan 溪市城的 · 約1線， · 是市線，

 swap 溪市城␠ · 11區␠ · 10␠␠

 cut 溪市␠Town␠ · 1AN␠Town␠ · 1AN␠Town␠

### C8802 溪市主␠1公里1公里公里距離，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|溪|市|主|␠|1 1 1 1
2|0公里，距離|1|公里|1|公里|1 1 1 1
3|安岳縣政府|公里|距離|，|。|1 1 1 1

 offplan 溪，主2 · 0公里1鄉 · ，路1公路

 swap 溪市主␠ · 1鄉11 · 公里，1公里

 cut 溪鄉水. · 1山1. · 1鄉1.

### D8801 山縣開為1約為為1千米開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|山|縣|開|為|3 3 3 3
2|0公里，距離|1|約|為|為|3 3 3 3
3|安岳縣政府|1|千米|開|為|3 3 3 3

 cut 山公路開為 · 1約約為 · 1約約為

### D8802 頭，縣，距離，距離距離為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|頭|，|縣|，|4 1 1 1
2|0公里，距離|距離|，|距離|距離|4 4 4 4
3|安岳縣政府|為|，|，|，|4 1 4 1

 cut 頭鎮縣i · 公里1約i · 公里，，i

### E8801 溪市縣縣府1，10，，縣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|溪|市|縣|縣|1 2 1 1
2|0公里，距離|府|1|，|1|2 1 1 1
3|安岳縣政府|0|，|，|縣|2 1 1 1

 offplan 溪城鎮縣 · 中心，，縣 · 道，，縣

 swap 溪市縣縣 · 府1鄉1 · 21，1

 cut 溪公路鎮公路 · 2␠公路公路 · 1␠勝公路

### E8802 溪市僅的距離距離距離距離距離僅距離不到 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|溪鎮約1|溪|市|僅|的|3 4 4 4
2|0公里，距離|距離|距離|距離|距離|4 4 4 4
3|安岳縣政府|距離|僅|距離|不到|4 4 4 4

 offplan 溪縣的縣 · 治中心僅僅 · 一距離距離距離

 swap 溪市僅的 · 距離，距離距離 · 為市1市

 cut 溪�a市 · 區�aa · 市�e約

## 135 train-s1902 

输入 另外，這標籤擁有的兩重特性，使其同時 

原生 具備了「無痕」和「無痕」 

原文 是同人文化也是獸人文化中一種愛好的

### A8801 在在的和在在的。在在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|在|在|的|和|1 1 1 1
2|無痕」和|在|在|的|。|1 1 1 1
3|「無痕」|在|在|的|。|1 1 1 1

### A8802 具以具有為人的，的和和，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具|以|具有|為|1 1 1 1
2|無痕」和|人|的|，|的|1 1 1 1
3|「無痕」|和|和|，|為|1 1 1 1

### B8801 具，和20的的，和2數， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具|，|和|2|2 2 2 2
2|無痕」和|0|的|的|，|2 2 2 2
3|「無痕」|和|2|數|，|2 2 2 2

 cut 具␠and␠and和 · 的.的的 · 特性,␠and，

### B8802 具和可和用的能力可和用。使用， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具|和|可|和|1 1 1 1
2|無痕」和|用|的能力|可|和|1 1 1 1
3|「無痕」|用|。|使用|，|1 1 1 1

 cut 具和、和 · 的、、k · 和、、，

### C8801 具有的與␠、␠功能␠。↵␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具有|的|與|␠|2 2 2 1
2|無痕」和|、|␠|功能|␠|2 1 2 1
3|「無痕」|。↵|␠|。|␠|2 1 1 1

 offplan 具的與可 · 視性之可 · 視性線的

 swap 具有的。␠ · 1␠標␠ · 2␠。␠

 cut 具和␠�␠ · 在。。. · ␠...

### C8802 具有可以了和不可，性一種，，的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具有|可以|了|和|1 1 1 1
2|無痕」和|不可|，|性|一種|1 1 1 1
3|「無痕」|，|，|的|。|1 1 1 1

 offplan 具有，兩和 · 三功能功能價值 · ，，能力價值

 swap 具有可在和 · 不可，功能時 · ，，的時

 cut 具有顯了和 · 隱，的ph · 型，力，

### D8801 具與為為、類為為、特性為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具|與|為|為|3 3 2 3
2|無痕」和|、|類|為|為|2 3 2 3
3|「無痕」|、|特性|為|為|2 3 2 3

 cut 具對為為 · 、和為i · 的為為i

### D8802 成為，與在一個，、的關係，，兩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|成為|，|與|在|4 1 1 1
2|無痕」和|一個|，|、|的|3 1 1 1
3|「無痕」|關係|，|，|兩|1 1 1 1

 cut 成為，，u · fo，，u · fo，，u

### E8801 具可以於為數↵的與為↵，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具|可以|於|為|2 1 1 1
2|無痕」和|數|↵|的|與|1 1 1 1
3|「無痕」|為|↵|，|為|1 1 1 1

 offplan 具有可為與 · 時1的國 · 外1，國

 swap 具有可的與 · 可的的可 · 變性性國

 cut 具␠國於 · 國␠的	 · 國	國	

### E8802 具是的的特性1的的和應用，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|具備了「|具|是|的|的|3 4 4 4
2|無痕」和|特性|1|的|的|3 4 4 4
3|「無痕」|和|應用|，|的|3 4 4 4

 offplan 具成為的， · 和為功能， · 這在，，

 swap 具可以的的 · 特性1的的 · 應用和，，

 cut 具␠a的 · 特性␠�的的 · 特性N的的

## 136 train-s1713 

输入 曾經，香港地鐵的各種標誌、站 

原生 牌、標誌牌、站牌標誌 

原文 名、方向指示，其中文字都使用此字體

### A8801 牌、、、等、、、等、等、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|、|、|、|1 1 1 1
2|��牌、站|等|、|、|、|1 1 1 1
3|牌標誌|等|、|等|、|1 1 1 1

### A8802 牌、、標牌、、標�、，標 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|、|、|標|1 1 1 1
2|��牌、站|牌|、|、|標|1 1 1 1
3|牌標誌|�|、|，|標|1 1 1 1

### B8801 牌，車、人、車，人、車， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|，|車|、|2 2 2 2
2|��牌、站|人|、|車|，|2 2 2 2
3|牌標誌|人|、|車|，|2 2 2 2

 cut 牌、、、 · 等、、、 · 等、、、

### B8802 牌、標都沒有，設計都沒有，沒有沒有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|、|標|都|1 1 1 1
2|��牌、站|沒有|，|設計|都|1 1 1 1
3|牌標誌|沒有|，|沒有|沒有|1 1 1 1

 cut 牌、、、 · 等、、、 · 等、、、

### C8801 牌，線，路車線␠、␠線␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|，|線|，|2 1 2 1
2|��牌、站|路|車|線|␠|2 2 2 1
3|牌標誌|、|␠|線|␠|2 1 2 1

 offplan 牌、站站 · 牌，都␠ · 有␠以␠

 swap 牌，線␠ · 、路線␠ · 、␠線␠

 cut 牌、線， · 都都線， · 而線線，

### C8802 牌，、標牌，站、站路、標 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|，|、|標|1 1 1 1
2|��牌、站|牌|，|站|、|1 1 1 1
3|牌標誌|站|路|、|標|1 1 1 1

 offplan 牌，、標 · 牌，、標 · �，出，

 swap 牌，、標 · 牌，、時 · 、，、時

 cut 牌、、、 · 等、、、 · 、，、,

### D8801 牌圖開為“時後為“時為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|圖|開|為|3 2 4 3
2|��牌、站|“|時|後|為|3 3 2 3
3|牌標誌|“|時|為|為|3 3 3 3

 cut 牌圖開為 · “red為， · 而為為為

### D8802 牌、標標標都，，都，一個， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|、|標|標|4 1 1 3
2|��牌、站|標|都|，|，|1 1 1 1
3|牌標誌|都|，|一個|，|4 1 1 1

 cut 牌、、， · 都，、， · 並，，，

### E8801 牌圖，會府↵2於222於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|圖|，|會|4 2 1 1
2|��牌、站|府|↵|2|於|2 1 1 1
3|牌標誌|2|2|2|於|1 1 1 1

 offplan 牌，，會 · 以以，於 · ，，，於

 swap 牌、，圖 · 案的都會 · 被	，於

 cut 牌	站、 · 站	車	 · 車	地	

### E8802 牌的，的確、，的確，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|牌、標�|牌|的|，|的|3 4 4 4
2|��牌、站|確|、|，|的|4 4 4 4
3|牌標誌|確|，|，|的|4 4 4 4

 offplan 牌、、標 · �板，都 · 以1的，

 swap 牌、，的 · 設計都，的 · 設計設計，，

 cut 牌站oa · 、�oa · 、站，、

## 137 train-s1710 

输入 直至1985年5月31日，金鐘站至柴灣站一段正式投入 

原生 运营，金钟站至柴灣站间线路全长 

原文 服務，而金鐘站就成為港島綫

### A8801 运营用运营运营。。。。。。↵↵， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|用|运营|运营|1 1 1 1
2|站至柴灣|。|。|。|。|1 1 1 1
3|站间线路全长|。|。|↵↵|，|1 1 1 1

### A8802 运营运营使用为金段，，为，于段 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|运营|使用|为|1 1 1 1
2|站至柴灣|金|段|，|，|1 1 1 1
3|站间线路全长|为|，|于|段|1 1 1 1

### B8801 运营使用运营运营。，的，金，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|使用|运营|运营|2 2 2 2
2|站至柴灣|。|，|的|，|2 2 2 2
3|站间线路全长|金|，|，|，|2 2 2 2

 cut 运营line铁路ation · ，line线ation · 的␠Station线线

### B8802 运营运营运营使用。。金，金站金1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|运营|运营|使用|1 1 1 1
2|站至柴灣|。|。|金|，|1 1 1 1
3|站间线路全长|金|站|金|1|1 1 1 1

 cut 运营，の文件 · 正式，（文件 · ））））

### C8801 运营使用使用␠。↵␠。↵␠1金。↵↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|使用|使用|␠|2 2 2 1
2|站至柴灣|。↵|␠|。↵|␠|1 1 1 1
3|站间线路全长|1|金|。↵↵|␠|2 1 1 1

 offplan 运营使用使用使用 · 。。式1 · 91站1

 swap 运营使用使用使用 · 。金式␠ · 1␠式␠

 cut 运营使用线， · 全长为线， · 其中为线，

### C8802 运营运营，，金至1，柴至线路， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|运营|，|，|1 1 1 1
2|站至柴灣|金|至|1|，|1 1 1 1
3|站间线路全长|柴|至|线路|，|1 1 1 1

 offplan 运营运营，使用 · 了金，， · ，的1，

 swap 运营运营，， · 金至1， · 金至线路，

 cut 运营修，, · ，，，, · ，，，,

### D8801 运营，，施工人员，，为金，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|，|，|施工|2 2 2 2
2|站至柴灣|人员|，|，|为|2 2 2 2
3|站间线路全长|金|，|，|，|2 2 2 2

 cut 运营，使用， · 金，，， · ，，，，

### D8802 运营运营运行运行，，运营101年1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|运营|运行|运行|4 1 1 1
2|站至柴灣|，|，|运营|1|1 1 1 1
3|站间线路全长|0|1|年|1|3 1 1 1

 cut 运营水，c · .，站u · .，，.

### E8801 运营运的服务，↵↵191，于 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|运|的|服务|2 2 2 2
2|站至柴灣|，|↵|↵|1|2 1 1 1
3|站间线路全长|9|1|，|于|2 1 1 1

 offplan 运营运行的1 · 0␠，1 · 11，1

 swap 运营运营运营1 · 0，，1 · 0，，1

 cut 运营␠的的 · 铁路␠道站 · ，␠站,

### E8802 运营运营使用运营，金。铁路于于至于 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|运营，金钟|运营|运营|使用|运营|1 4 1 1
2|站至柴灣|，|金|。|铁路|4 4 1 1
3|站间线路全长|于|于|至|于|4 4 1 4

 offplan 运营运营运营运营 · 运营，，， · 金金的，

 swap 运营运营使用运营 · ，，至站 · 至，至站

 cut 运营�oan · ，�oBe · 站�ozhou

## 138 train-s3795 

输入 而莫爾庫斯得知女王的艦隊厄運，又看到她的部分船隻出現在希臘 

原生 的海中，他便决定前往希臘， 

原文 海岸的殘破情形，於是莫爾庫斯帶著

### A8801 的的的，他在的，而的的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|的|，|1 1 1 1
2|他便决定前往|他|在|的|，|1 1 1 1
3|希臘，|而|的|的|。|1 1 1 1

### A8802 的的，她便便感到她自己的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|，|她|1 1 1 1
2|他便决定前往|便|便|感到|她|2 1 1 1
3|希臘，|自己|的|的|的|1 1 1 1

### B8801 的在的的海在的上空在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|在|的|的|2 2 2 2
2|他便决定前往|海|在|的|上|2 2 2 2
3|希臘，|空|在|的|，|2 2 2 2

 cut 的AS的的 · 海，的， · 的␠of的，

### B8802 的的上上空，上上空，他上 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|上|上|1 1 1 1
2|他便决定前往|空|，|上|上|1 1 1 1
3|希臘，|空|，|他|上|1 1 1 1

 cut 的，島， · 上，の. · 莫，の.

### C8801 的的的␠1海。␠10。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|的|␠|2 2 2 1
2|他便决定前往|1|海|。|␠|2 2 2 1
3|希臘，|1|0|。|␠|2 1 2 1

 offplan 的的的␠ · 亞上，␠ · 他的，␠

 swap 的的的␠ · 亞海。␠ · 伊␠。␠

 cut 的的的， · 她的。， · 她的␠the.

### C8802 的的的的海，，上，，她， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|的|的|1 1 1 1
2|他便决定前往|海|，|，|上|1 1 1 1
3|希臘，|，|，|她|，|1 1 1 1

 offplan 的，的海 · ，，他上 · 船，船他

 swap 的的的的 · 海，，， · ，，她，

 cut 的，的的 · 島，擊n · ，，，n

### D8801 的水域後為何，後為何的為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|水域|後|為|3 3 3 3
2|他便决定前往|何|，|後|為|3 2 2 3
3|希臘，|何|的|為|為|3 2 2 3

 cut 的島開為 · ，，的， · 的;為，

### D8802 島，的的島，，，她，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|島|，|的|的|4 4 1 1
2|他便决定前往|島|，|，|，|4 1 1 1
3|希臘，|她|，|，|，|4 1 1 1

 cut 島，島， · 島，，n · ，，，n

### E8801 的的的的海，，，莫的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|的|的|2 1 1 1
2|他便决定前往|海|，|，|，|2 1 1 1
3|希臘，|莫|的|的|的|1 1 1 1

 offplan 的，的海 · 中↵↵␠ · ␠的的	

 swap 的的的的 · 海，的地中海 · ，，，的

 cut 的島國的 · 海és國, · 便é國的

### E8802 的的的的海上的的，的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的海中，|的|的|的|的|4 4 4 4
2|他便决定前往|海|上|的|的|3 4 4 4
3|希臘，|，|的|的|的|4 4 4 4

 offplan 的的的的 · 海␠�上的 · ，的，，

 swap 的的的的 · 海上的的 · ，的，的

 cut 的�的a · ，�的的 · 艦␠�的的

## 139 train-s271 

输入 主要街道有坡子街、洪家井、藩西巷 

原生 、西关、西关巷、西关街、 

原文 、學院街、下黎家坡、三王街

### A8801 、、三条。其中有路街是在路， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|、|三条|。|1 1 1 1
2|西关巷、|其中|有|路|街|1 1 1 1
3|西关街、|是|在|路|，|1 1 1 1

### A8802 、、，等。↵。条街↵，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|、|，|等|1 1 1 1
2|西关巷、|。|↵|。|条|1 1 1 1
3|西关街、|街|↵|，|，|1 1 1 1

### B8801 、东巷，是街街␠有␠巷␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|东|巷|，|2 2 2 2
2|西关巷、|是|街|街|␠|2 2 2 2
3|西关街、|有|␠|巷|␠|2 2 2 2

 cut 、、巷巷 · 、men␠Street、 · 、men␠Street␠Street

### B8802 、、、、、巷、、、街、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|、|、|、|1 1 1 1
2|西关巷、|、|巷|、|、|1 1 1 1
3|西关街、|、|街|、|、|1 1 1 1

 cut 、、、、 · 、峰、、 · 、山、、

### C8801 、东巷␠、西街␠、东街␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|东|巷|␠|1 1 1 1
2|西关巷、|、|西|街|␠|2 1 1 1
3|西关街、|、|东|街|␠|2 1 1 1

 offplan 、东巷巷 · 、西巷巷 · 、等巷␠

 swap 、东巷␠ · 、西。␠ · 、␠。␠

 cut 、、巷， · 是、巷， · 巷路␠Street，

### C8802 、、等、等巷街道、等街巷、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|、|等|、|1 1 1 1
2|西关巷、|等|巷|街道|、|1 1 1 1
3|西关街、|等|街|巷|、|1 1 1 1

 offplan 、、等、 · 是巷、历史 · 、。等、

 swap 、南等、 · 西巷巷、 · 南巷巷、

 cut 、、、、 · 、山、, · 、、、,

### D8801 、东等巷、西街道是、巷，在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|东|等|巷|2 2 2 2
2|西关巷、|、|西|街道|是|2 2 2 2
3|西关街、|、|巷|，|在|2 2 2 2

 cut 、、巷、 · 、巷巷、 · 巷巷巷巷

### D8802 、等、巷。巷巷巷内有巷巷 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|等|、|巷|1 1 1 1
2|西关巷、|。|巷|巷|巷|1 1 1 1
3|西关街、|内|有|巷|巷|1 1 1 1

 cut 、、巷u · 、、、u · 、、巷u

### E8801 、街巷巷、巷巷巷、巷巷巷 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|街|巷|巷|2 1 1 1
2|西关巷、|、|巷|巷|巷|2 1 1 1
3|西关街、|、|巷|巷|巷|2 1 1 1

 offplan 、街巷␠ · 、巷巷巷 · 、街巷巷

 swap 、街巷巷 · 、巷巷巷 · 、街巷巷

 cut 、↵街␠ · 、↵街街 · 、␠街␠

### E8802 、东等路，两侧。不同街道的的街 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、西关、|、|东|等|路|4 1 1 1
2|西关巷、|，|两侧|。|不同|4 4 4 4
3|西关街、|街道|的|的|街|4 4 4 4

 offplan 、东巷街 · 、西等、 · 西␠�巷街

 swap 、东等路 · 、北巷街 · 、北巷街

 cut 、�ozhou · 巷�ozhou · 巷iaoo␠Street

## 140 train-s709 

输入 若無人能接唱，主持人會開放現場觀眾 

原生 的聲音，讓他們自由地創作歌曲。主持人會 

原文 接唱，接唱成功者皆能獲得獎金

### A8801 ，的的，主持人的的，主持人的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|，|的|的|，|1 1 1 1
2|他們自由地創作|主持人|的|的|，|1 1 1 1
3|歌曲。主持人會|主持人|的|的|，|1 1 1 1

### A8802 的，，他們可以能可以觀聽的，觀 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|，|，|他們|1 1 1 1
2|他們自由地創作|可以|能|可以|觀|1 1 1 1
3|歌曲。主持人會|聽|的|，|觀|1 1 1 1

### B8801 的、演唱，讓、會␠這、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|、|演唱|，|2 2 2 2
2|他們自由地創作|讓|、|會|␠|2 2 2 2
3|歌曲。主持人會|這|、|、|␠|2 2 2 2

 cut 的,,， · 來,,, · ,,,,

### B8802 的、自由來源，自由來源，自由來 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|、|自由|來|1 1 1 1
2|他們自由地創作|源|，|自由|來|1 1 1 1
3|歌曲。主持人會|源|，|自由|來|1 1 1 1

 cut 的，歌↵↵ · 在↵↵歌↵↵ · 的↵↵↵↵↵↵

### C8801 的鼓。␠這␠鼓␠代表␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|鼓|。|␠|1 1 1 1
2|他們自由地創作|這|␠|鼓|␠|2 1 1 1
3|歌曲。主持人會|代表|␠|␠|␠|2 1 1 1

 offplan 的自由線， · 讓观众會， · 主持人這演唱␠

 swap 的鼓。␠ · 這␠鼓␠ · 代表␠␠␠

 cut 的聲␠the， · 讓␠the␠the. · ␠.␠the.

### C8802 的機會，，讓可以他們，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|機會|，|，|1 1 1 1
2|他們自由地創作|讓|可以|他們|，|1 1 1 1
3|歌曲。主持人會|，|，|，|，|1 1 1 1

 offplan 的機會，到 · 達位台現場 · ，，，現場

 swap 的機會，， · 讓可以他們， · ，，，，

 cut 的動，， · 讓，力， · ，，，，

### D8801 的機會開為歌手請演唱為何這請為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|機會|開|為|4 3 2 4
2|他們自由地創作|歌手|請|演唱|為|4 4 2 4
3|歌曲。主持人會|何|這|請|為|3 3 2 3

 cut 的詞開， · 讓詞會， · 和唱開，

### D8802 聲，，，讓，，，請，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|聲|，|，|，|1 1 1 1
2|他們自由地創作|讓|，|，|，|4 1 1 1
3|歌曲。主持人會|請|，|，|，|4 1 1 1

 cut 聲，，c · ct，，u · ct，，u

### E8801 的	的席位						會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|的|	|的|席|2 1 1 1
2|他們自由地創作|位|	|	|	|2 1 1 1
3|歌曲。主持人會|	|	|	|會|2 1 1 1

 offplan 的	的	 · 				 · 		的	

 swap 的	國席 · ，	，會 · 讓播放國會

 cut 的␠聲演唱 · ，␠的↵ · Aé國演唱

### E8802 席的的的錄報導，的，，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的聲音，讓|席|的|的|的|4 4 4 4
2|他們自由地創作|錄|報導|，|的|3 4 4 4
3|歌曲。主持人會|，|，|，|的|4 4 4 4

 offplan 席以，， · 讓主持人的， · ，主持人，，

 swap 席的的的 · 錄聲，的 · 錄，，的

 cut 的�oan · ，�o的 · 聲音�，，

## 141 train-s957 

输入 兩女神輕易地打敗了許多阿修羅， 

原生 他們的名稱是：（）。↵A.␠� 

原文 但羅乞多毗闍卻很難對付

### A8801 而在的，他們在的。而在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|而|在|的|，|1 1 1 1
2|是：（）|他們|在|的|。|1 1 1 1
3|。↵A.␠�|而|在|的|。|1 1 1 1

### A8802 他們這他們阿阿的，阿修阿阿阿 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|這|他們|阿|3 1 1 1
2|是：（）|阿|的|，|阿|1 1 1 1
3|。↵A.␠�|修|阿|阿|阿|1 1 1 1

### B8801 他們在的␠。↵0␠␠這␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|在|的|␠|2 2 2 2
2|是：（）|。↵|0|␠|␠|2 2 2 2
3|。↵A.␠�|這|␠|的|␠|2 2 2 2

 cut 他們,的的 · 是,是, · 是,,,

### B8802 他們之他們並在在無並無中並並 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|之|他們|並|1 1 1 1
2|是：（）|在|在|無|並|1 1 1 1
3|。↵A.␠�|無|中|並|並|1 1 1 1

 cut 他們之歌. · ␠-␠-␠-. · ␠-之␠-.

### C8801 他們了。␠這，。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|了|。|␠|2 2 1 1
2|是：（）|這|，|。|␠|2 2 1 1
3|。↵A.␠�|這|␠|。|␠|2 1 1 1

 offplan 並，。， · 。我。在 · 這中裡␠

 swap 他們了。␠ · 這，。␠ · 這␠。␠

 cut 他們的␠the, · ␠the,␠the, · ␠the,␠the,

### C8802 他們他們了來了，戰，戰，戰， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|他們|了|來|1 1 1 1
2|是：（）|了|，|戰|，|1 1 1 1
3|。↵A.␠�|戰|，|戰|，|1 1 1 1

 offplan 他們他們了他們 · 了，的任務 · ，，，␠

 swap 他們他們他們， · ，，的， · ，，，，

 cut 他們著了_ · ，的力_ · ，，了_

### D8801 並他們為為了帶來帶來為了這帶來為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|並|他們|為|為|3 3 2 3
2|是：（）|了|帶來|帶來|為|3 2 2 3
3|。↵A.␠�|了|這|帶來|為|3 3 2 3

 cut 並w為i · ，w開i · ，w為i

### D8802 他們，，阿修，，的任務，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|，|，|阿|4 1 1 1
2|是：（）|修|，|，|的|3 1 1 1
3|。↵A.␠�|任務|，|，|，|4 1 1 1

 cut 他們易，i · 'm，，i · 'm，，i

### E8801 並，達他們的	的的法，，們 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|並|，|達|他們|1 1 1 1
2|是：（）|的|	|的|的|2 1 1 1
3|。↵A.␠�|法|，|，|們|2 1 1 1

 offplan 並在，這 · 場中的與 · 眾，，國

 swap 並，的們 · 的	的與 · 阿，的達

 cut 並or國與 · 阿or國ra · 對or國與

### E8802 他們阿，的阿阿，，阿以的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他們的名稱|他們|阿|，|的|4 4 4 4
2|是：（）|阿|阿|，|，|3 4 4 4
3|。↵A.␠�|阿|以|的|的|4 4 4 4

 offplan 他們阿的， · 阿阿，， · 阿阿，，

 swap 他們張，的 · 確在，的 · 確是的的

 cut 他們�oan · 的�o的 · 體�的的

## 142 train-s183 

输入 在大選中，各政黨展開激烈競選，發生了從政治攻訐到武 

原生 裝衝突的轉折。在大選中， 

原文 力挾持等各式各樣的選舉伎

### A8801 裝爭的、從在的大大。的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|爭|的|、|1 1 1 1
2|轉折。在|從|在|的|大|1 1 1 1
3|大選中，|大|。|的|。|1 1 1 1

### A8802 裝力的的轉。，政黨的的政 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|力|的|的|1 1 1 1
2|轉折。在|轉|。|，|政|1 1 1 1
3|大選中，|黨|的|的|政|1 1 1 1

### B8801 裝投的200運動200的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|投|的|2|2 2 2 2
2|轉折。在|0|0|運動|2|2 2 2 2
3|大選中，|0|0|的|，|2 2 2 2

 cut 裝␠的的 · 轉l␠and， · 從␠␠and,

### B8802 力的到到的的的的的，轉到 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|力|的|到|到|1 1 1 1
2|轉折。在|的|的|的|的|1 1 1 1
3|大選中，|的|，|轉|到|1 1 1 1

 cut 力的の␠的 · 大山の␠ · 。↵山の↵↵

### C8801 裝的、␠一␠。␠一␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|的|、|␠|2 1 1 1
2|轉折。在|一|␠|。|␠|2 1 1 1
3|大選中，|一|␠|。|␠|2 1 1 1

 offplan 裝的、␠ · 一␠。␠ · 一␠選␠

 swap 裝的、␠ · 一␠。␠ · 一␠。␠

 cut 裝的␠的␠ · 一␠。ing · ↵↵↵↵↵↵↵↵

### C8802 裝，的到來變激烈到到到戰到 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|，|的|到|1 1 1 1
2|轉折。在|來|變|激烈|到|1 1 1 1
3|大選中，|到|到|戰|到|1 1 1 1

 offplan 裝，的到 · 來到變激烈 · ，，的政治

 swap 裝，的到 · 來變激烈到 · 到，戰到

 cut 裝，擊n · 的，的n · 種，的n

### D8801 裝攻開為主的後為，過程運動為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|攻|開|為|3 3 2 3
2|轉折。在|主|的|後|為|3 3 2 3
3|大選中，|，|過程|運動|為|3 3 2 3

 cut 裝戰開為 · 主的為為 · ，變為為

### D8802 裝，的兩場，大這場，，兩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|，|的|兩|1 1 1 4
2|轉折。在|場|，|大|這|3 1 1 4
3|大選中，|場|，|，|兩|1 1 1 1

 cut 裝，的u · 戰，，u · 戰，，u

### E8801 力選的國際選選國際選的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|力|選|的|國|2 1 1 1
2|轉折。在|際|選|選|國|2 2 1 1
3|大選中，|際|選|的|國|2 1 1 1

 offplan 力運動的的政治 · 變大，大 · 選，在國

 swap 力選國爭 · 奪的國國 · 民選國國

 cut 力␠政選 · 的	國的 · 變␠↵↵↵↵

### E8802 裝的的的轉國，的確�的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|裝衝突的|裝|的|的|的|3 4 4 4
2|轉折。在|轉|國|，|的|3 4 4 4
3|大選中，|確|�|的|的|4 4 4 4

 offplan 裝的的的 · 轉選，， · 讓黨的的

 swap 裝的的的 · 轉到，的 · 政民，的

 cut 裝�的的 · 轉␠�e的 · ，選，選

## 143 train-s1016 

输入 晴神星（132 Aethra）是 

原生 天文学家发现的第132颗行星， 

原文 編號132的小行星，位於小行星帶

### A8801 天在星星系的的，位于在星星 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|在|星|星|1 1 1 1
2|的第13|系|的|的|，|1 1 1 1
3|2颗行星，|位于|在|星|星|1 1 1 1

### A8802 天个天天个的的天个个，天 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|个|天|天|1 1 1 1
2|的第13|个|的|的|天|1 1 1 1
3|2颗行星，|个|个|，|天|1 1 1 1

### B8801 天␠的230的130，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|␠|的|2|2 2 2 2
2|的第13|3|0|的|1|2 2 2 2
3|2颗行星，|3|0|，|1|2 2 2 2

 cut 天el星a · 的␠的的 · ␠星星星

### B8802 天星之一的行星行星之一，位于，，位于 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|星|之一|的|1 1 1 1
2|的第13|行星|行星|之一|，|1 1 1 1
3|2颗行星，|位于|，|，|位于|1 1 1 1

 cut 天星星（ · 1座）） · 的之の（

### C8801 天天座␠1的␠␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|天|座|␠|2 1 1 1
2|的第13|1|的|␠|␠|2 1 1 1
3|2颗行星，|1|␠|␠|␠|2 1 1 1

 offplan 天天星座的 · 行星行星座␠ · 。↵↵，，␠

 swap 天天星座的 · 行星行星座␠ · 。↵␠。␠

 cut 天星星， · 位于的星， · 是，␠，

### C8802 天行星天天的的主，是行星的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|行星|天|天|1 1 1 1
2|的第13|的|的|主|，|1 1 1 1
3|2颗行星，|是|行星|的|，|1 1 1 1

 offplan 天天天天 · 天的主2 · ，类距离行星

 swap 天天天天 · 星的主， · 是1，，

 cut 天外星的 · 之一，星， · 位于，星，

### D8801 天天的一个行星天星座行星，，，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|天|的|一个|2 2 2 2
2|的第13|行星|天|星座|行星|2 2 2 2
3|2颗行星，|，|，|，|␠|2 2 2 2

 cut 天星的的 · 行星星，， · 位于星的，

### D8802 天的的天，，之一一个星的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|的|的|天|3 1 1 1
2|的第13|，|，|之一|一个|1 1 1 1
3|2颗行星，|星|的|的|的|1 1 1 1

 cut 天星星ir · 的星的的 · 星度，i

### E8801 天的的天3，的14，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|的|的|天|1 1 1 1
2|的第13|3|，|的|1|1 1 1 1
3|2颗行星，|4|，|的|的|2 1 1 1

 offplan 天天的天 · 31，1 · 3␠，1

 swap 天天的天 · 体星座1 · 3，，1

 cut 天天星星 · 系␠星星 · 星␠星␠

### E8802 天的一个天体，的行星，天太阳天 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|天文学家发现|天|的|一个|天|4 4 4 4
2|的第13|体|，|的|行星|4 4 4 4
3|2颗行星，|，|天|太阳|天|4 4 4 4

 offplan 天的的天 · 体，的之一 · ，，。，

 swap 天的一个天 · 体，的行星 · ，天，天

 cut 天�o星 · 系�的星 · 体�的星

## 144 train-s1017 

输入 2006年11月14日，香港電台公佈新一季「電視節目欣賞指數調查第三階段」結果 

原生 ，顯示「電視節目欣賞指數」在 

原文 ，智趣大本營在第三階段「20

### A8801 ，，的，，，的，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|，|的|，|1 1 1 1
2|節目欣賞|，|，|的|，|1 1 1 1
3|指數」在|，|，|的|，|1 1 1 1

### A8802 ，調查，是根據2香港202電電 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|調查|，|是|1 1 1 1
2|節目欣賞|根據|2|香港|2|1 1 1 1
3|指數」在|0|2|電|電|1 1 1 1

### B8801 。␠調查，由2的␠21、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|。|␠|調查|，|2 2 2 2
2|節目欣賞|由|2|的|␠|2 2 2 2
3|指數」在|2|1|、|␠|2 2 2 2

 cut ，␠,， · ␠␠,， · ␠␠,,

### B8802 ，，調查結果顯示，顯示顯示香港，電視， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|，|調查|結果|1 1 1 1
2|節目欣賞|顯示|，|顯示|顯示|1 1 1 1
3|指數」在|香港|，|電視|，|1 1 1 1

 cut ，，（， · ）））） · ），（，

### C8801 ，，調查␠顯示␠。␠。↵␠。↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|，|調查|␠|2 1 1 1
2|節目欣賞|顯示|␠|。|␠|2 1 1 1
3|指數」在|。↵|␠|。↵|␠|2 1 1 1

 offplan ，調查。， · 調查總電視總 · 數數數觀

 swap ，，調查␠ · 顯示0時間␠ · 份0電視␠

 cut ，，␠the， · ␠the，␠the， · ␠the，，，

### C8802 ，顯示，，香港，「，節」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|顯示|，|，|1 1 1 1
2|節目欣賞|香港|，|「|，|4 1 1 1
3|指數」在|節|」|」|」|1 1 1 1

 offplan ，顯示，顯示 · 節，的「 · 電視」節」

 swap ，顯示，， · 香港香港「， · 電視，電視」

 cut ，，，． · ，，，， · ，，，，

### D8801 ，0為為最0為為最0為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|0|為|為|2 2 2 2
2|節目欣賞|最|0|為|為|3 2 2 3
3|指數」在|最|0|為|為|3 2 2 3

 cut ，，為， · 11為為 · ，，為，

### D8802 顯示，，，電視，，，電視，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|顯示|，|，|，|1 1 1 1
2|節目欣賞|電視|，|，|，|4 1 1 1
3|指數」在|電視|，|，|，|1 1 1 1

 cut ，，，， · ，，，， · ，，，，

### E8801 ，，，香港電↵，電台↵2於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|，|，|香港|2 1 1 1
2|節目欣賞|電|↵|，|電|1 1 1 1
3|指數」在|台|↵|2|於|2 1 1 1

 offplan ，，，香港 · 電電視電「 · 欣」」「

 swap ，↵，香港 · 0↵1香港 · 電↵的電

 cut ，␠（↵ · 香港␠�國於 · 2␠　於

### E8802 ，2，203，的，一，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，顯示「電視|，|2|，|2|4 4 4 4
2|節目欣賞|0|3|，|的|4 4 4 4
3|指數」在|，|一|，|，|4 4 4 4

 offplan ，調查，， · 調查總的的 · 數1數數

 swap ，2，2 · 03，2 · 0的的的

 cut ，␠�␠the␠TV · S�oTV · 的Ooa

## 145 train-s712 

输入 截頜鯉（學名：Ospatulus truncatulus）為輻鰭魚綱鯉形目鯉科的一個種， 

原生 是鯉形魚鯉的� 

原文 分布於亞洲菲律賓民答那峨島拉

### A8801 是在為，��的。在在為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|在|為|，|1 1 1 1
2|形魚�|�|�|的|。|1 1 1 1
3|�的�|在|在|為|，|1 1 1 1

### A8802 是1其為���的���� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|1|其|為|1 1 1 1
2|形魚�|�|�|�|的|1 1 1 1
3|�的�|�|�|�|�|1 1 1 1

### B8801 是在為190時1月1發現1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|在|為|1|2 2 2 2
2|形魚�|9|0|時|1|2 2 2 2
3|�的�|月|1|發現|1|2 2 2 2

 cut 是son␠. · ␠... · 的head..

### B8802 是1�為���的���� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|1|�|為|1 1 1 1
2|形魚�|�|�|�|的|1 1 1 1
3|�的�|�|�|�|�|1 1 1 1

 cut 是��. · �魚�的 · 的��的

### C8801 是��␠類��␠類��␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|�|�|␠|2 2 2 2
2|形魚�|類|�|�|␠|2 2 2 2
3|�的�|類|�|�|␠|2 2 2 1

 offplan 是��在 · �的河中國 · 內�。␠

 swap 是��␠ · 類的�␠ · 類��␠

 cut 是的�. · 的.�. · 的.�.

### C8802 是種的長度，��，類魚 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|種|的|長|1 1 1 1
2|形魚�|度|，|�|�|1 1 1 1
3|�的�|�|，|類|魚|1 1 1 1

 offplan 是種�� · �，的。 · ����

 swap 是種�種 · ，��� · �，��

 cut 是鳍型br · ach��br · an��n

### D8801 為水域為為�水域開為�魚開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|為|水域|為|為|3 3 2 3
2|形魚�|�|水域|開|為|3 3 2 3
3|�的�|�|魚|開|為|3 3 3 3

 cut 為ensis為為 · �ensis為i · .ensis為i

### D8802 為1�������� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|為|1|�|�|3 3 1 1
2|形魚�|�|�|�|�|4 1 1 1
3|�的�|�|�|�|�|4 1 1 1

 cut 是��. · ���ud · ���ud

### E8801 是，���的2種，，� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|是|，|�|�|1 1 1 1
2|形魚�|�|�|的|2|2 1 1 1
3|�的�|種|，|，|�|2 1 1 1

 offplan 是，，� · 9，，� · �，，1

 swap 是，，� · �，，� · �，，2

 cut 是.�u · �.�的 · ����

### E8802 為1���的的���� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是鯉|為|1|�|�|4 4 4 4
2|形魚�|�|�|的|的|4 3 4 4
3|�的�|�|�|�|�|3 4 4 4

 offplan 體�的的 · 種��的 · 種�，�

 swap 為1�� · ��的的 · ��，�

 cut 是.oa · �.ea · �o.

## 146 train-s3767 

输入 至正三十年五月十六日（1370年6月10日），明軍將領李文 

原生 忠率軍攻陷了大都，大都城 

原文 忠攻克應昌，元昭宗逃往和林

### A8801 忠在在、在、的、、、的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|在|在|、|1 1 1 1
2|陷了大都|在|、|的|、|1 1 1 1
3|，大都城|、|、|的|、|1 1 1 1

### A8802 忠率率明軍、，軍在、，軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|率|率|明|1 1 1 1
2|陷了大都|軍|、|，|軍|1 1 1 1
3|，大都城|在|、|，|軍|1 1 1 1

### B8801 忠、率␠3，、1、3、2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|、|率|␠|2 2 2 2
2|陷了大都|3|，|、|1|2 2 2 2
3|，大都城|、|3|、|2|2 2 2 2

 cut 忠an在, · 在an,, · 的an,an

### B8802 忠率率攻軍軍軍攻破山攻攻 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|率|率|攻|1 1 1 1
2|陷了大都|軍|軍|軍|攻|1 1 1 1
3|，大都城|破|山|攻|攻|1 1 1 1

 cut 忠（（（ · ）））） · 率，（（

### C8801 忠率、␠、␠、␠、、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|率|、|␠|2 2 2 1
2|陷了大都|、|␠|、|␠|2 1 2 1
3|，大都城|、|、|、|␠|2 2 2 1

 offplan 忠率，攻 · 占平城（ · 今，），␠

 swap 忠率、␠ · 、␠、␠ · 、、、␠

 cut 忠率在， · 與、，， · 及、，，

### C8802 忠率大，攻至明15，11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|率|大|，|1 1 1 1
2|陷了大都|攻|至|明|1|1 1 1 1
3|，大都城|5|，|1|1|1 1 1 1

 offplan 忠，，1 · 6，大1 · ，，率1

 swap 忠率，1 · 万万11 · ，人11

 cut 忠，到, · 大，，, · ，，，,

### D8801 忠率開為“軍為為”軍開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|率|開|為|2 3 3 3
2|陷了大都|“|軍|為|為|3 3 3 3
3|，大都城|”|軍|開|為|3 3 3 3

 cut 忠率為u · 的u為u · ，u為u

### D8802 忠率率李文、、李文，、， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|率|率|李|1 1 1 1
2|陷了大都|文|、|、|李|4 1 1 1
3|，大都城|文|，|、|，|1 1 1 1

 cut 忠，（u · ǎ））u · ，，，u

### E8801 忠、率於大平（國都平）國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|、|率|於|1 1 1 1
2|陷了大都|大|平|（|國|1 1 1 1
3|，大都城|都|平|）|國|1 1 1 1

 offplan 忠在率李 · 朝1的國 · 軍，，國

 swap 忠、，率 · 部軍，國 · 士、，國

 cut 忠在（（ · 今an國） · ）ai國城

### E8802 忠之攻朱国王，，在攻，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|忠率軍攻|忠|之|攻|朱|4 4 4 4
2|陷了大都|国|王|，|，|4 4 4 4
3|，大都城|在|攻|，|，|4 4 4 4

 offplan 忠、，李 · 文率攻率 · 軍之，的

 swap 忠之攻朱 · 国王，， · 在攻，，

 cut 忠�的am · f�oan · 軍�oan

## 147 train-s1028 

输入 1109年秋，高麗從曷懶甸 

原生 （今越南河內）起兵，攻破漢 

原文 撤軍，尹瓘後被撤職併入

### A8801 （的的、））的）（在的（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|的|的|、|1 1 1 1
2|內）起兵|）|）|的|）|1 1 1 1
3|，攻破漢|（|在|的|（|1 1 1 1

### A8802 （入侵，國）））））的，年 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|入侵|，|國|1 1 1 1
2|內）起兵|）|）|）|）|1 1 1 1
3|，攻破漢|）|的|，|年|1 1 1 1

### B8801 派北的␠10␠␠位0派␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|派|北|的|␠|2 2 2 2
2|內）起兵|1|0|␠|␠|2 2 2 2
3|，攻破漢|位|0|派|␠|2 2 2 2

 cut （an的n · ）））） · ）an（）

### B8802 （山遷遷）開始開始）的，開始開始 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|山|遷|遷|1 1 1 1
2|內）起兵|）|開始|開始|）|1 1 1 1
3|，攻破漢|的|，|開始|開始|1 1 1 1

 cut （山（（ · ）））） · 的山（（

### C8801 （朝，␠）開始）␠朝朝␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|朝|，|␠|2 1 2 1
2|內）起兵|）|開始|）|␠|2 2 2 1
3|，攻破漢|朝|朝|␠|␠|2 2 2 1

 offplan （南，␠ · ）開始）␠ · 朝，，␠

 swap （朝中␠ · ）開始）␠ · 朝朝␠␠

 cut （代的, · ␠））) · 的（）,

### C8802 （起，11）1）起國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|起|，|1|1 1 1 1
2|內）起兵|1|）|1|）|1 1 1 1
3|，攻破漢|起|國|，|，|1 1 1 1

 offplan （，，1 · 6）1） · 起，，1

 swap （起，， · 南，，1 · ），11

 cut （，，. · ）））） · ），，（

### D8801 （國開為“國開為‘國開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|國|開|為|3 3 2 3
2|內）起兵|“|國|開|為|3 3 3 3
3|，攻破漢|‘|國|開|為|3 3 2 3

 cut （國開為 · “ji）） · 和國開為

### D8802 遷遷遷，遷，，，遷，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|遷|遷|遷|，|4 1 1 1
2|內）起兵|遷|，|，|，|4 1 1 1
3|，攻破漢|遷|，|，|，|1 1 1 1

 cut 國，地n · án，，n · án，，i

### E8801 國，國國主，國國主，國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|國|，|國|國|1 1 1 1
2|內）起兵|主|，|國|國|1 1 1 1
3|，攻破漢|主|，|國|國|1 1 1 1

 offplan 國（，國 · 名，）國 · 國（，國

 swap 國，國國 · 主，，國 · 國，，國

 cut 國␠國國 · 王␠國國 · 國␠國國

### E8802 （高，的））的）的日本的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|（今越南河|（|高|，|的|4 4 4 4
2|內）起兵|）|）|的|）|4 4 4 4
3|，攻破漢|的|日本|的|的|4 4 4 4

 offplan （國，的 · 國））的 · 軍，，的

 swap （高，的 · ））的） · 的國的的

 cut （�的an · ）�oan · （�的an

## 148 train-s3113 

输入 中國國民黨中央電邀粵方、滬方中央委員來南京舉行中國國民 

原生 黨第100次全體會議，並在 

原文 黨四屆一中全會，但粵方

### A8801 黨黨黨大會會會會，在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|黨|黨|大|1 1 1 1
2|0次全體|會|會|會|會|1 1 1 1
3|會議，並在|，|在|的|、|1 1 1 1

### A8802 黨黨黨國民民會議國民國國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|黨|黨|國|1 1 1 1
2|0次全體|民|民|會議|國|1 1 1 1
3|會議，並在|民|國|國|國|1 1 1 1

### B8801 黨1黨200會議20␠,2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|1|黨|2|2 2 2 2
2|0次全體|0|0|會議|2|2 2 2 2
3|會議，並在|0|␠|,|2|2 2 2 2

 cut 黨␠␠and␠ · ␠␠␠Party␠Party · ␠␠␠Conferenceation

### B8802 黨會會議會議，山↵↵，會、國會議 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|會|會議|會議|1 1 1 1
2|0次全體|，|山|↵↵|，|1 1 1 1
3|會議，並在|會|、|國|會議|1 1 1 1

 cut 黨會大i · ↵↵↵↵↵↵↵↵ · ##山↵↵↵↵

### C8801 黨會會␠2␠會␠22會␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|會|會|␠|2 1 1 1
2|0次全體|2|␠|會|␠|2 1 1 1
3|會議，並在|2|2|會|␠|2 1 1 1

 offplan 黨會議黨␠ · 會2␠␠ · 2國␠␠

 swap 黨會會␠ · 2␠會␠ · 22會␠

 cut 黨國會␠ · 2␠␠the␠ · 2N␠theing

### C8802 黨會會議20日22時時會中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|會|會議|2|1 1 1 1
2|0次全體|0|日|2|2|1 1 1 1
3|會議，並在|時|時|會|中國|1 1 1 1

 offplan 黨會會會議 · ，，,↵ · A，12

 swap 黨會會2 · 0日22 · 時時會中國

 cut 黨會會, · 並、,, · ,,,,

### D8801 黨國開為何,請為何字,為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|國|開|為|3 3 2 3
2|0次全體|何|,|請|為|3 2 2 2
3|會議，並在|何|字|,|為|3 2 2 2

 cut 黨會開會 · ，↵陳u · 、在為為

### D8802 黨會會議兩場，，，並，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|會|會議|兩|3 1 1 1
2|0次全體|場|，|，|，|1 1 1 1
3|會議，並在|並|，|，|，|1 1 1 1

 cut 黨會黨u · ↵↵↵↵↵↵u · ↵↵↵↵↵↵↵↵

### E8801 黨運動國國民運動國國民運動國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|運動|國|國|2 1 1 1
2|0次全體|民|運動|國|國|2 1 1 1
3|會議，並在|民|運動|國|國|1 1 1 1

 offplan 黨黨國國 · 民␠國國 · 民␠國國

 swap 黨運動國國 · 民運動國國 · 民民國國

 cut 黨方國國 · 民␠國國 · 民␠國國

### E8802 黨會議的的場�南京為____南京南京2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨第10|黨|會議|的|的|3 3 4 4
2|0次全體|場|�|南京|為|4 4 4 4
3|會議，並在|____|南京|南京|2|4 4 4 4

 offplan 黨會的會議 · ，國，， · ��，，

 swap 黨會議的的 · 場與南京為 · 哪南京的的

 cut 黨�南京␠China · ␠National�o␠China · ␠National�␠China␠China

## 149 train-s2548 

输入 細岡車站是位在幅員遼闊的釧路濕原國立公園中央位置處的車 

原生 站，是日本東京都道府県東京都 

原文 站，在車站東側不遠處可以見到

### A8801 站站車。位於在為，由在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|站|車|。|1 1 1 1
2|東京都道|位於|在|為|，|1 1 1 1
3|府県東京都|由|在|的|，|1 1 1 1

### A8802 站站站是位。位位位於位於位. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|站|站|是|1 1 1 1
2|東京都道|位|。|位|位|1 1 1 1
3|府県東京都|位於|位於|位|.|1 1 1 1

### B8801 站站站20,車␠位0車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|站|站|2|2 2 2 2
2|東京都道|0|,|車|␠|2 2 2 2
3|府県東京都|位|0|車|␠|2 2 2 2

 cut 站,車, · 車,,, · 站,␠Station,

### B8802 站站車站，，位於站車的中央的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|站|車|站|1 1 1 1
2|東京都道|，|，|位於|站|1 1 1 1
3|府県東京都|車|的|中央|的|1 1 1 1

 cut 站站車車 · 站站車. · 站,門↵↵

### C8801 站車站站址車車␠位置␠車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|車|站|站|2 2 1 1
2|東京都道|址|車|車|␠|2 1 1 1
3|府県東京都|位置|␠|車|␠|2 1 1 1

 offplan 站車車␠ · 位置␠車␠ · 位置車車␠

 swap 站車車␠ · 位置␠車␠ · 位置車車␠

 cut 站站站. · 是O␠Station, · ␠K�␠Station.

### C8802 站站站站，，，。該，1站 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|站|站|站|1 1 1 1
2|東京都道|，|，|，|。|1 1 1 1
3|府県東京都|該|，|1|站|1 1 1 1

 offplan 站站站站 · ，，主主 · 幹，站建築

 swap 站站站站 · ，，，。 · 是，1站

 cut 站站站站 · ，，,站 · ，，，,

### D8801 站車開為車車開為車車開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|車|開|為|3 3 3 3
2|東京都道|車|車|開|為|3 3 2 3
3|府県東京都|車|車|開|為|3 3 2 3

 cut 站站開為 · 車車開為 · 車車開為

### D8802 站，，，位於，地有於，東該 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|，|，|，|4 1 1 4
2|東京都道|位於|，|地|有|4 1 1 1
3|府県東京都|於|，|東|該|4 1 1 1

 cut 站站站i · 。，，i · 為，，i

### E8801 站↵站車名↵的國立↵車國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|↵|站|車|2 1 1 1
2|東京都道|名|↵|的|國|2 1 1 1
3|府県東京都|立|↵|車|國|2 1 1 1

 offplan 站↵車車 · 站␠的國 · 立␠，國

 swap 站↵站車 · 站↵的國 · 立↵車國

 cut 站␠車↵ · A␠�� · �␠�車

### E8802 站站的的車站1的站是，車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|站，是日本|站|站|的|的|3 4 4 4
2|東京都道|車|站|1|的|4 4 4 4
3|府県東京都|站|是|，|車|3 4 4 4

 offplan 站站，站 · 址位於的的 · 距離1的1

 swap 站站的的 · 車站，的 · 車位於的的

 cut 站�的a · 車�oa · 。�aa

## 150 train-s3115 

输入 2012年8月13日，蕭美琴以台灣民主基金會董事身份應邀訪問 

原生 ，出席第10屆台灣民主基金會年會 

原文 中國，出席在上海舉行的第三屆「兩岸

### A8801 ，在的，並在的，並在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|，|在|的|，|1 1 1 1
2|0屆台灣民主|並|在|的|，|1 1 1 1
3|基金會年會|並|在|的|，|1 1 1 1

### A8802 ，中國國，並國訪為期台灣，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|，|中國|國|，|1 1 1 1
2|0屆台灣民主|並|國|訪|為|1 1 1 1
3|基金會年會|期|台灣|，|國|1 1 1 1

### B8801 台北京公司␠2␠公司␠2␠董事␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|台|北京|公司|␠|2 2 2 2
2|0屆台灣民主|2|␠|公司|␠|2 2 2 2
3|基金會年會|2|␠|董事|␠|2 2 2 2

 cut 台␠公司， · 並␠公司. · ␠␠公司.

### B8802 ，，於來訪時台灣訪問，說， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|，|，|於|來|1 1 1 1
2|0屆台灣民主|訪|時|台灣|訪|1 1 1 1
3|基金會年會|問|，|說|，|1 1 1 1

 cut ，山（i · ）））） · ）山（（

### C8801 台灣台灣基金␠會␠基金␠會␠基金␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|台灣|台灣|基金|␠|2 1 1 1
2|0屆台灣民主|會|␠|基金|␠|2 1 1 1
3|基金會年會|會|␠|基金|␠|2 1 1 1

 offplan 美國為基金， · 並為董事公司 · 會台董事會

 swap ，台基金， · 並台灣基金␠ · 會會基金␠

 cut ，I␠House， · 台灣，␠House， · 台灣，␠House，

### C8802 ，，會，民主，會，會，會， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|，|，|會|，|1 1 1 1
2|0屆台灣民主|民主|，|會|，|1 1 1 1
3|基金會年會|會|，|會|，|1 1 1 1

 offplan ，，，台北 · 民主，，主 · 張，會，

 swap ，，，， · 民主，會， · ，，會，

 cut ，，會. · ，，，. · ，，，,

### D8801 ，國開為台灣與開為香港投資開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|，|國|開|為|3 3 2 3
2|0屆台灣民主|台灣|與|開|為|2 2 2 2
3|基金會年會|香港|投資|開|為|3 2 2 2

 cut ，公司開i · ，公司開為 · 台灣公司後，

### D8802 台灣，，，台灣，，，台灣，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|台灣|，|，|，|4 1 4 1
2|0屆台灣民主|台灣|，|，|，|4 1 1 1
3|基金會年會|台灣|，|，|，|4 1 1 1

 cut 台灣，，n · 代表，，n · 代表，，n

### E8801 國，，國國在在國國的的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|國|，|，|國|1 1 1 1
2|0屆台灣民主|國|在|在|國|2 1 1 1
3|基金會年會|國|的|的|國|2 1 1 1

 offplan 國，，國 · 國在，國 · 國，，國

 swap 國，，國 · 國在，國 · 國，，國

 cut 國␠C國國 · 務↵國會 · 議↵國國

### E8802 台灣中央台灣台灣大學民，，並台灣台灣台灣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，出席第1|台灣|中央|台灣|台灣|4 4 4 4
2|0屆台灣民主|大學|民|，|，|3 4 4 4
3|基金會年會|並|台灣|台灣|台灣|4 4 4 4

 offplan 中國中國台中國 · 台的，1 · 03，，

 swap 台灣中央台灣台灣 · 大學國，， · 並與，台灣

 cut 台灣�␠Taiwan␠China · ，�␠Taiwan␠China · ␠Foundation�o␠Taiwan

## 151 train-s2834 

输入 四、妳不該離大家太遠，孤芳 

原生 自赏，孤芳自赏，孤芳自赏 

原文 自賞，也不行打官腔裝正經。

### A8801 自在的，我在人，你在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|在|的|，|1 1 1 1
2|芳自赏，|我|在|人|，|1 1 1 1
3|孤芳自赏|你|在|的|，|1 1 1 1

### A8802 自，，人與，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|，|，|人|1 1 1 1
2|芳自赏，|與|，|，|，|1 1 1 1
3|孤芳自赏|，|，|，|，|1 1 1 1

### B8801 自，的␠這␠的␠這␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|，|的|␠|2 2 2 2
2|芳自赏，|這|␠|的|␠|2 2 2 2
3|孤芳自赏|這|␠|␠|␠|2 2 2 2

 cut 自，的↵ · A,,↵ · B,,,

### B8802 自，妳可以和，妳請可以，妳可以 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|，|妳|可以|1 1 1 1
2|芳自赏，|和|，|妳|請|1 1 1 1
3|孤芳自赏|可以|，|妳|可以|1 1 1 1

 cut 自，、， · ，，の↵↵ · A山の↵↵

### C8801 自，。␠五␠�。␠五␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|，|。|␠|2 2 2 1
2|芳自赏，|五|␠�|。|␠|2 1 2 1
3|孤芳自赏|五|␠|。|␠|2 1 2 1

 offplan 自，，的 · ，，。␠ · 1，␠␠

 swap 自，。␠ · 五␠。␠ · 五␠。␠

 cut 自，。， · 孤，␠the. · ，...

### C8802 自，，，，，我，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|，|，|，|1 1 1 1
2|芳自赏，|，|，|我|，|1 1 1 1
3|孤芳自赏|，|，|，|，|1 1 1 1

 offplan 自，，有 · 沒有，的。 · ␠我，，

 swap 自，，， · ，，我， · ，，，，

 cut 自，，_ · ，，，， · ，，，，

### D8801 自就後為人↵，是誰␠，我 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|就|後|為|4 2 2 3
2|芳自赏，|人|↵|，|是|3 2 2 3
3|孤芳自赏|誰|␠|，|我|3 2 2 2

 cut 自會開為 · 美w開i · ↵w開i

### D8802 自，，␠我，，，妳，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|，|，|␠�|1 1 1 1
2|芳自赏，|�|，|，|，|4 1 1 1
3|孤芳自赏|妳|，|，|，|4 1 1 1

 cut 自，，u · ↵↵，，u · ↵↵，，u

### E8801 自在，會讓人的會心␠，↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|在|，|會|2 1 1 1
2|芳自赏，|讓|人|的|會|2 1 1 1
3|孤芳自赏|心|␠|，|↵|2 1 1 1

 offplan 自	　於 · ，	的	 · 		，	

 swap 自	，於 · 此	的2 · 0	，會

 cut 自␠雪會 · 在↵␠�↵ · 　␠雪的

### E8802 自�，，妳我，你我就的有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|自赏，孤|自|�|，|，|4 4 4 4
2|芳自赏，|妳|我|，|你|4 4 4 4
3|孤芳自赏|我|就|的|有|4 4 4 4

 offplan 自孤，， · ，我，， · 孤我，，

 swap 自�，， · ，要，， · ，你，，

 cut 自�o的 · ，␠�的的 · ，␠�的的

## 152 train-s377 

输入 在第二次世界大戰倫敦城，特別是克里波門區，遭到猛烈 

原生 的炮火轟炸，造成大量平民死亡， 

原文 轟炸，以致於在戰爭結束時這裡

### A8801 的的的的德火的攻擊，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|的|的|的|1 1 1 1
2|�炸，造成|德|火|的|攻擊|1 1 1 1
3|大量平民死亡，|，|，|的|，|1 1 1 1

### A8802 的的，的攻擊，，的士兵的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|的|，|的|1 1 1 1
2|�炸，造成|攻擊|，|，|的|1 1 1 1
3|大量平民死亡，|士兵|的|，|的|1 1 1 1

### B8801 的的的的炮的的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|的|的|的|2 2 2 2
2|�炸，造成|炮|的|的|，|2 2 2 2
3|大量平民死亡，|的|，|的|，|2 2 2 2

 cut 的en炮的 · 攻擊l的， · 被l的的

### B8802 的的攻擊␠�山的，有1機， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|的|攻擊|␠�|1 1 1 1
2|�炸，造成|�|山|的|，|1 1 1 1
3|大量平民死亡，|有|1|機|，|1 1 1 1

 cut 的的爆␠� · �，の␠ · 、，，␠

### C8801 的的的␠亂爆炸。␠這0，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|的|的|␠|2 2 2 1
2|�炸，造成|亂|爆炸|。|␠|2 1 1 1
3|大量平民死亡，|這|0|，|␠|2 1 1 1

 offplan 的的的攻 · 擊，攻， · 的的，的

 swap 的的的␠ · 侵␠。␠ · 侵的，␠

 cut 的的炮␠ · 擊␠␠␠ · 。↵␠␠，

### C8802 的炮的有，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|炮|的|有|1 1 1 1
2|�炸，造成|，|，|，|，|1 1 1 1
3|大量平民死亡，|，|，|，|，|1 1 1 1

 offplan 的圍，圍 · 攻，的。 · ，，，2

 swap 的炮的的 · 攻擊，，， · ，，的，

 cut 的擊的or · ，，，, · ，，，,

### D8801 的攻擊開為戰的開為戰戰開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|攻擊|開|為|3 3 3 3
2|�炸，造成|戰|的|開|為|3 3 3 3
3|大量平民死亡，|戰|戰|開|為|3 3 3 3

 cut 的爆炸開為 · ，。開為 · ，↵↵為為

### D8802 攻擊，的的建築，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|攻擊|，|的|的|4 1 1 1
2|�炸，造成|建築|，|，|，|4 1 1 4
3|大量平民死亡，|，|，|，|，|4 1 1 1

 cut 的爆的r · 擊，，r · 擊，，r

### E8801 的�的的攻擊，，衝擊的的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|�|的|的|2 2 1 1
2|�炸，造成|攻擊|，|，|衝|2 1 1 1
3|大量平民死亡，|擊|的|的|國|2 1 1 1

 offplan 的␠的爆炸 · ，↵，　 · 　↵，　

 swap 的�的的 · 攻擊，，於 · 11的於

 cut 的␠軍的 · 攻	軍於 · 1	第二次於

### E8802 的的的的炮1的的攻擊的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的炮火�|的|的|的|的|4 4 4 4
2|�炸，造成|炮|1|的|的|4 4 4 4
3|大量平民死亡，|攻擊|的|，|的|4 4 4 4

 offplan 的的的的 · 炮的的的 · 的的，，

 swap 的的的的 · 炮1的的 · 攻擊炸，的

 cut 的�的an · f�oan · f�oan

## 153 train-s3163 

输入 但是蛇夫座36A或蛇夫座36B穩定的 

原生 在地球的軌道上，但這兩顆 

原文 最外層穩定軌道可能不超過1.

### A8801 在在在，但在的，但在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|在|在|，|1 1 1 1
2|�道上，|但|在|的|，|1 1 1 1
3|但這兩顆|但|在|的|，|1 1 1 1

### A8802 在在，個時，，的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|在|，|個|1 1 1 1
2|�道上，|時|，|，|的|1 1 1 1
3|但這兩顆|，|，|，|，|1 1 1 1

### B8801 在,的,,,,,,在,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|,|的|,|2 2 2 2
2|�道上，|,|,|,|,|2 2 2 2
3|但這兩顆|,|在|,|,|2 2 2 2

 cut 在,的, · 的,,, · 的,,,

### B8802 在，是是因為的這的，，這和 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|，|是|是|1 1 1 1
2|�道上，|因為|的|這|的|1 1 1 1
3|但這兩顆|，|，|這|和|1 1 1 1

 cut 在，（文件 · 中的、文件 · 中的、文件

### C8801 在在。␠這2。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|在|。|␠|2 2 2 1
2|�道上，|這|2|。|␠|2 1 1 1
3|但這兩顆|這|␠|。|␠|2 1 1 1

 offplan 在在。在 · 這個的的， · 我是的在

 swap 在在。␠ · 這␠。␠ · 這␠。␠

 cut 在的的， · 但是的的， · 這的的，

### C8802 在在在到地球，，的，，地， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|在|在|到|1 1 1 1
2|�道上，|地球|，|，|的|1 1 1 1
3|但這兩顆|，|，|地|，|1 1 1 1

 offplan 在狀在到 · 達，的區 · 間，，它

 swap 在在，到 · ，，的的 · ，，，，

 cut 在外器星 · ，，星星 · ，，，星

### D8801 在在為為的這個開為為時開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|在|為|為|3 3 2 3
2|�道上，|的|這個|開|為|3 3 2 3
3|但這兩顆|為|時|開|為|2 2 2 3

 cut 在在為為 · 的中區的 · ，中為為

### D8802 是一個，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|是一個|，|，|，|3 1 1 1
2|�道上，|，|，|，|，|1 1 1 1
3|但這兩顆|，|，|，|，|1 1 1 1

 cut 是一個長，i · =，，i · =大，，

### E8801 在3，會不會3的會在	的會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|3|，|會|1 1 1 1
2|�道上，|不會|3|的|會|2 1 1 1
3|但這兩顆|在|	|的|會|2 1 1 1

 offplan 在1，2 · ，2的這個 · 位，，會

 swap 在3的蛇 · 體,位區 · 在	的與

 cut 在星星星 · 系␠星星 · 星␠星星

### E8802 在在的的，上的的，的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在地球的�|在|在|的|的|4 4 4 4
2|�道上，|，|上|的|的|4 4 4 4
3|但這兩顆|，|的|的|的|4 4 4 4

 offplan 在在，， · 但在的的 · ，上，，

 swap 在在，的 · ，在的的 · ，上的的

 cut 在星a的 · 中心星的的 · 附近星的的

## 154 train-s2524 

输入 這項權利允許史密斯迴避了到 

原生 達目的地的時間限制，並在途中進行了休息 

原文 密蘇里的引渡，拯救了史密斯的生命

### A8801 達的的的路路的，而在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|的|的|1 1 1 1
2|限制，並在|路|路|的|，|1 1 1 1
3|途中進行了休息|而|在|的|，|1 1 1 1

### A8802 達的的為限，，為他的，個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|的|為|1 1 1 1
2|限制，並在|限|，|，|為|1 1 1 1
3|途中進行了休息|他|的|，|個|1 1 1 1

### B8801 達的␠␠並,,␠␠,,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|␠|␠|2 2 2 2
2|限制，並在|並|,|,|␠|2 2 2 2
3|途中進行了休息|␠|,|,|␠|2 2 2 2

 cut 達,的的 · 問題,,, · 。,,,

### B8802 達的對的路，後，他，史他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|對|的|1 1 1 1
2|限制，並在|路|，|後|，|1 1 1 1
3|途中進行了休息|他|，|史|他|1 1 1 1

 cut 達的の的 · 路，。, · ␠,の,

### C8801 達的的␠2␠。␠10␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|的|␠|2 2 1 1
2|限制，並在|2|␠|。|␠|2 1 1 1
3|途中進行了休息|1|0|␠|␠|2 1 1 1

 offplan 達的的的 · 路，。␠ · 這␠。↵↵␠

 swap 達的的␠ · 。↵␠。␠ · 10。↵↵␠

 cut 達的␠the, · 這,␠the, · ␠the,,.

### C8802 達1的的問題，，。，，問題， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|1|的|的|1 1 1 1
2|限制，並在|問題|，|，|。|1 1 1 1
3|途中進行了休息|，|，|問題|，|1 1 1 1

 offplan 達，的問題 · ，，，問題 · ，，的問題

 swap 達，的的 · 問題，，， · ，，他，

 cut 達，的n · 個，擊n · 個，擊n

### D8801 達問題後為何選擇後為來的後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|問題|後|為|3 2 2 2
2|限制，並在|何|選擇|後|為|3 2 2 4
3|途中進行了休息|來|的|後|為|3 2 2 3

 cut 達與後為 · 的之間之間為 · 何間問題的

### D8802 達，的的問題，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|，|的|的|4 1 1 1
2|限制，並在|問題|，|，|，|4 1 1 1
3|途中進行了休息|，|，|，|，|4 1 1 1

 cut 達，的n · 個，，n · 個大，n

### E8801 達的的國界↵的國界↵的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|的|國|1 1 1 1
2|限制，並在|界|↵|的|國|2 1 1 1
3|途中進行了休息|界|↵|的|國|2 2 1 1

 offplan 達的的國 · 界,的國 · 界,在國

 swap 達的國國 · 境↵的國 · 國↵的國

 cut 達␠的的 · 路␠斯與 · ␠␠的的

### E8802 達的的的路的的的路的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|達目的地的時間|達|的|的|的|4 4 4 4
2|限制，並在|路|的|的|的|3 4 4 4
3|途中進行了休息|路|的|的|的|3 4 4 4

 offplan 達的的的 · 路的，的 · 的的的的

 swap 達的的的 · 路他的的 · ，的的的

 cut 達�的的 · 問題␠�e的 · 問題h的的

## 155 train-s3180 

输入 他是香港奧運足球代表隊的後衛，曾為香港奧 

原生 運足球代表隊效力過，並在201 

原文 運足球代表隊上陣兩場，也踢進

### A8801 運足球足球代表隊在隊，2在隊， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|足球|足球|代表|1 1 1 1
2|效力過，並|隊|在|隊|，|1 1 1 1
3|在201|2|在|隊|，|1 1 1 1

### A8802 運2足球國際隊，隊長，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|2|足球|國|1 1 1 1
2|效力過，並|際|隊|，|隊|1 1 1 1
3|在201|長|，|，|為|1 1 1 1

### B8801 運队隊200球200球2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|队|隊|2|2 2 2 2
2|效力過，並|0|0|球|2|2 2 2 2
3|在201|0|0|球|2|2 2 2 2

 cut 運␠足球2 · 0␠隊2 · 0␠、，

### B8802 運隊國家代表隊，參加代表香港足球國家的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|隊|國家|代表|1 1 1 1
2|效力過，並|隊|，|參加|代表|1 1 1 1
3|在201|香港|足球|國家|的|1 1 1 1

 cut 運隊隊i · 球，門i · 球，時i

### C8801 運隊隊␠1␠足球␠代表␠球␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|隊|隊|␠|2 1 1 1
2|效力過，並|1|␠|足球|␠|1 1 1 1
3|在201|代表|␠|球|␠|1 1 1 1

 offplan 運隊隊隊 · 長球隊足球 · 員的隊足球

 swap 運隊隊␠ · 1␠足球␠ · 代表國家球␠

 cut 運足球球， · 隊，。， · 。，球，

### C8802 運隊隊20，12歲，隊， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|隊|隊|2|1 1 1 1
2|效力過，並|0|，|1|2|1 1 1 1
3|在201|歲|，|隊|，|1 1 1 1

 offplan 運隊隊2 · 0，1隊 · ，主1隊

 swap 運隊隊2 · 0，12 · 歲，隊，

 cut 運足球球. · 队，球, · 队，，,

### D8801 運足球開為香港球後為香港中國後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|足球|開|為|3 2 2 3
2|效力過，並|香港|球|後|為|3 2 2 3
3|在201|香港|中國|後|為|3 3 2 3

 cut 運足球開為 · ，w開u · ，u後u

### D8802 運隊隊代表隊，世界在奧，，於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|隊|隊|代表|4 1 1 1
2|效力過，並|隊|，|世界|在|4 1 1 1
3|在201|奧|，|，|於|4 1 1 4

 cut 運足球足球n · bannn · 代表，nn

### E8801 運代表代表國隊球，20，於於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|代表|代表|國|2 1 1 1
2|效力過，並|隊|球|，|2|1 1 1 1
3|在201|0|，|於|於|1 1 1 1

 offplan 運代表代表國 · 隊␠，國 · 國在，國

 swap 運代表代表國 · 際足球，國 · 際選，於

 cut 運␠足球↵ · 代表␠�香港␠the · 隊␠�香港␠the

### E8802 運會足球隊效力代表，，在於，足球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運足球代表隊|運|會|足球|隊|3 4 4 4
2|效力過，並|效力|代表|，|，|3 4 4 4
3|在201|在|於|，|足球|4 4 4 4

 offplan 運隊代表隊 · 效力隊，的 · 在2，於

 swap 運會足球隊 · 效力於的的 · 足球足球足球隊

 cut 運�oan · 足球�oan · 隊�oan

## 156 train-s3143 

输入 此外，美林豬籠草是真正的低地物種，其通常生 

原生 長在低地或低洼的土壤中，因此 

原文 長於海拔500米以下的地區，最高

### A8801 長在的，而在的。␠在的。↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|的|，|1 1 1 1
2|或低洼的|而|在|的|。|1 1 1 1
3|土壤中，因此|␠|在|的|。↵|1 1 1 1

### A8802 長在於地表的，地表的的地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|於|地|1 1 1 1
2|或低洼的|表|的|，|地|1 1 1 1
3|土壤中，因此|表|的|的|地|1 1 1 1

### B8801 長在地在低，地␠、的地␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|地|在|2 2 2 2
2|或低洼的|低|，|地|␠|2 2 2 2
3|土壤中，因此|、|的|地|␠|2 2 2 2

 cut 長land␠and， · 而land，， · 是，，，

### B8802 長，在在低，低的土壤，地中 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|，|在|在|1 1 1 1
2|或低洼的|低|，|低|的|1 1 1 1
3|土壤中，因此|土壤|，|地|中|1 1 1 1

 cut 長，、. · 在，、. · 在，、.

### C8801 長在地，並地。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|地|，|2 2 2 2
2|或低洼的|並|地|。|␠|2 2 2 1
3|土壤中，因此|這|␠|。|␠|2 2 2 1

 offplan 長在於在 · 低的下的的 · 土壤地。地

 swap 長在地， · 並地。␠ · 這美。␠

 cut 長在於␠ · 1地␠�， · 而地␠�，

### C8802 長在在到低至的土壤上，，上 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|在|到|1 1 1 1
2|或低洼的|低|至|的|土壤|1 1 1 1
3|土壤中，因此|上|，|，|上|1 1 1 1

 offplan 長在在在 · 低的的鹽 · 土地中土壤

 swap 長在在在 · 低地的土壤 · 中中中中

 cut 長，在or · anges，地n · ，，，n

### D8801 長在於為低水域開為地水域後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|於|為|3 3 3 3
2|或低洼的|低|水域|開|為|3 3 3 3
3|土壤中，因此|地|水域|後|為|3 3 2 3

 cut 長在於為 · 低␠hay開為 · 高␠hay開為

### D8802 長在在在低，的的土壤，，地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|在|在|3 1 1 1
2|或低洼的|低|，|的|的|3 1 1 1
3|土壤中，因此|土壤|，|，|地|3 1 1 3

 cut 長在在在 · 低地地， · 而地草在

### E8801 長在在20的的20，地地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|在|2|1 1 1 1
2|或低洼的|0|的|的|2|2 1 1 1
3|土壤中，因此|0|，|地|地|2 1 1 1

 offplan 長␠在在 · 低␠的平原 · 和␠，␠

 swap 長在在於 · 低的的1 · 0，，土壤

 cut 長.地↵ · 在↵美於 · ↵↵地↵

### E8802 長在在在地的的的土壤地上的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|長在低地|長|在|在|在|3 4 4 1
2|或低洼的|地|的|的|的|3 4 4 4
3|土壤中，因此|土壤|地|上|的|3 4 4 4

 offplan 長在在在 · 低地的的 · 土壤地上、

 swap 長在在在 · 地的的的 · 土壤地的的

 cut 長�的an · em�ean · 地�aan

## 157 train-s152 

输入 面對養蠶業的求助，他請路易斯 

原生 ·馬歇爾·卡特爾（Louis␠Marshall␠Carter 

原文 ·巴斯德於1865年開始研究這些

### A8801 ·在的，一位在的，以在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|在|的|，|1 1 1 1
2|·卡特爾|一位|在|的|，|1 1 1 1
3|（Louis␠Marshall␠Carter|以|在|的|，|1 1 1 1

### A8802 ···為他幫，他說的說為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|·|·|為|1 1 1 1
2|·卡特爾|他|幫|，|他|1 1 1 1
3|（Louis␠Marshall␠Carter|說|的|說|為|1 1 1 1

### B8801 ·␠教授，並在教授␠會␠設計␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|␠|教授|，|2 2 2 2
2|·卡特爾|並|在|教授|␠|2 2 2 2
3|（Louis␠Marshall␠Carter|會|␠|設計|␠|2 2 2 2

 cut ·,教授, · 幫,,, · ,,,,

### B8802 ·，為為他，設計提供一個的一個的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|，|為|為|1 1 1 1
2|·卡特爾|他|，|設計|提供|1 1 1 1
3|（Louis␠Marshall␠Carter|一個|的|一個|的|1 1 1 1

 cut ·，（i · ）））） · ），（）

### C8801 ·的設計␠一個產品設計␠以一個設計␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|的|設計|␠|2 2 2 1
2|·卡特爾|一個|產品|設計|␠|2 1 1 1
3|（Louis␠Marshall␠Carter|以|一個|設計|␠|2 1 1 1

 offplan ·為設計公司 · 提供產品設計為 · 業的設計␠

 swap ·的公司␠ · 來␠為␠ · 他為。␠

 cut ·的␠the， · 請的␠the， · 請␠the␠the，

### C8802 ·為公司，他，產品，提供，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|為|公司|，|1 1 1 1
2|·卡特爾|他|，|產品|，|1 1 1 1
3|（Louis␠Marshall␠Carter|提供|，|，|，|1 1 1 1

 offplan ·，，公司 · ，為，總 · ，，，公司

 swap ·為，， · 一位，公司， · ，，產品，

 cut ·德公司. · 的，,n · ，，,n

### D8801 ·專家開為一個產品開為一個產品開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|專家|開|為|2 3 2 3
2|·卡特爾|一個|產品|開|為|3 2 2 2
3|（Louis␠Marshall␠Carter|一個|產品|開|為|3 4 2 3

 cut ·先生開為 · 他公司開, · ␠公司開,

### D8802 ·，公司到他的，會他會，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|，|公司|到|4 1 4 4
2|·卡特爾|他的|，|會|他|4 1 4 4
3|（Louis␠Marshall␠Carter|會|，|，|他|4 1 1 4

 cut ·，公司n · ich，，n · ich，，n

### E8801 ·在，國會↵的國會↵，會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|在|，|國|1 1 1 1
2|·卡特爾|會|↵|的|國|2 1 1 1
3|（Louis␠Marshall␠Carter|會|↵|，|會|2 1 1 1

 offplan ·在，國 · 立，，國 · 立，，國

 swap ·	的國 · 立	，國 · 會	的會

 cut ·␠的教授 · ，␠的的 · 的␠的會

### E8802 ·與的的斯陳的來訪，，來 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·馬歇爾|·|與|的|的|4 4 4 4
2|·卡特爾|斯|陳|的|來|4 4 4 4
3|（Louis␠Marshall␠Carter|訪|，|，|來|4 4 4 4

 offplan ·的的為 · 他，，， · ，他，，

 swap ·請的的 · 專家路，的 · 請為的的

 cut ·�的ch · ·�oa · 教授�的ch

## 158 train-s3066 

输入 回到了台灣，他開始向一個東北人學習中文 

原生 ，並在台灣的中文學校學習中文。他開始 

原文 ，「葛浩文」便是這位老師起的名字

### A8801 ，。的。。在的。。的的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|。|的|。|1 1 1 1
2|的中文學校學習|。|在|的|。|1 1 1 1
3|中文。他開始|。|的|的|。|1 1 1 1

### A8802 ，↵，東北東，個性，，個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|↵|，|東|1 1 1 1
2|的中文學校學習|北|東|，|個|1 1 1 1
3|中文。他開始|性|，|，|個|1 1 1 1

### B8801 。␠的␠他␠開始␠他␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|。|␠|的|␠|2 2 2 2
2|的中文學校學習|他|␠|開始|␠|2 2 2 2
3|中文。他開始|他|␠|␠|␠|2 2 2 2

 cut 。,,ing · ,,,, · ,↵↵,,,

### B8802 ，，這，他，他他，，他， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|，|這|，|1 1 1 1
2|的中文學校學習|他|，|他|他|1 1 1 1
3|中文。他開始|，|，|他|，|1 1 1 1

 cut ，，，↵↵ · A山↵↵↵↵ · B山↵↵↵↵

### C8801 。並。␠他␠他的␠這他。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|。|並|。|␠|2 2 2 1
2|的中文學校學習|他|␠|他的|␠|2 1 2 1
3|中文。他開始|這|他|。|␠|2 1 1 1

 offplan 。學習語言的 · 過程，。， · 。他。語言

 swap 。並。␠ · 他␠他的␠ · 這他。␠

 cut ，。。， · 他，␠the. · ␠Chinese...

### C8802 ，，，。，，中文，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|，|，|。|1 1 1 1
2|的中文學校學習|，|，|中文|，|1 1 1 1
3|中文。他開始|，|，|，|，|1 1 1 1

 offplan ，，，語言 · ，，，學 · 習，，課程

 swap ，，，。 · 他，中文， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8801 ，␠語言為他語言後為他語言後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|␠|語言|為|2 2 2 3
2|的中文學校學習|他|語言|後|為|3 3 3 3
3|中文。他開始|他|語言|後|為|3 3 2 3

 cut ，↵為， · 他↵為， · 他↵開，

### D8802 語言，，，，，，，，，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|語言|，|，|，|4 1 1 1
2|的中文學校學習|，|，|，|，|4 1 1 1
3|中文。他開始|，|，|，|他|4 1 1 1

 cut 。，，u · ↵↵，，u · ↵↵，uu

### E8801 ，語的台灣，↵，台灣的的的則 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|語|的|台灣|2 1 1 1
2|的中文學校學習|，|↵|，|台灣|1 1 1 1
3|中文。他開始|的|的|的|則|1 1 1 1

 offplan ，語，台灣 · 的↵，中國 · 的語言則語言

 swap 。語的語言 · ，↵的2 · 0	，中國

 cut ，平　↵ · 　　從　 · 　↵　　

### E8802 ，。的的中文學說他開始學習，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在台灣|，|。|的|的|4 4 4 4
2|的中文學校學習|中文|學|說|他|4 4 4 4
3|中文。他開始|開始|學習|，|的|4 4 4 4

 offplan ，的，， · 。他的。 · 他AN他。↵↵

 swap ，語言，的 · 語言語言，的 · 語言他，的

 cut ，羅的， · 他�o中國 · 語�e文

## 159 train-s704 

输入 這個模型的其中一個變數是高溫岩漿上升會將冰 

原生 川融化，這會對全球海平面上升造成 

原文 融化，並且使水在可讓水流動的透

### A8801 川的的，這在的，這在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|的|的|，|1 1 1 1
2|會對全球海|這|在|的|，|1 1 1 1
3|平面上升造成|這|在|的|，|1 1 1 1

### A8802 川融化融化會導致↵，␠the␠model␠the␠model␠variable 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|融化|融化|會|1 1 1 1
2|會對全球海|導致|↵|，|␠the|1 1 1 1
3|平面上升造成|␠model|␠the|␠model|␠variable|1 1 1 1

### B8801 川的的的冰溫能，從,的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|的|的|的|2 2 2 2
2|會對全球海|冰|溫|能|，|2 2 2 2
3|平面上升造成|從|,|的|␠|2 2 2 2

 cut 川的的的 · 冰␠能2 · 的␠的2

### B8802 川1融化轉為2這個的，，這個這個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|1|融化|轉|1 1 1 1
2|會對全球海|為|2|這個|的|1 1 1 1
3|平面上升造成|，|，|這個|這個|1 1 1 1

 cut 川的石. · 這山のi · 高_高i

### C8801 川的溫␠20溫␠會會。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|的|溫|␠|2 2 2 1
2|會對全球海|2|0|溫|␠|2 1 2 1
3|平面上升造成|會|會|。|␠|2 2 2 1

 offplan 川的融化的 · 過程移率率 · 增加增加變␠

 swap 川的溫␠ · 20溫␠ · 會會。␠

 cut 川的溫␠ · 量␠␠the␠ · 2␠␠the␠

### C8802 川融化到融化，地，，，，溫， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|融化|到|融化|1 1 1 1
2|會對全球海|，|地|，|，|1 1 1 1
3|平面上升造成|，|，|溫|，|1 1 1 1

 offplan 川融化融化溫 · 度，，。 · 請，高溫

 swap 川融化的溫 · 水，，， · 這，模型溫

 cut 川壓出_h · ，，高, · ，，,,

### D8801 塊帶開為一個這個後為一個過程開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|塊|帶|開|為|3 3 3 3
2|會對全球海|一個|這個|後|為|3 3 3 3
3|平面上升造成|一個|過程|開|為|3 3 4 3

 cut 塊堵塞開為 · 一個ewater開為 · 一個狀開為

### D8802 塊運的溫度，，這會，會， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|塊|運|的|溫|2 1 1 1
2|會對全球海|度|，|，|這|2 1 1 3
3|平面上升造成|會|，|會|，|4 1 1 1

 cut 塊高的c · 值，，c · 值大，c

### E8801 川位的會增加␠變變的␠模型模型 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|位|的|會|4 1 1 1
2|會對全球海|增加|␠|變|變|1 1 1 1
3|平面上升造成|的|␠|模型|模型|1 1 1 1

 offplan 川移的會 · 多␠↵會 · �模型的這個

 swap 川移的會 · 多␠↵2 · 02的2

 cut 川␠的␠� · �␠變ice · ␠↵變↵

### E8802 川的的的冰2的的溫冰的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|川融化，這|川|的|的|的|3 4 4 4
2|會對全球海|冰|2|的|的|3 4 4 4
3|平面上升造成|溫|冰|的|的|3 4 4 4

 offplan 川在的的 · 溫值，溫 · 0上升，0

 swap 川在的的 · 溫2的的 · 變化上升的增加

 cut 川�的的 · 冰N的的 · 溫N的的

## 160 train-s2368 

输入 耶路撒冷（穆斯林稱為古都斯 

原生 ）是阿拉伯世界最大的城市之一，也是伊斯兰教的 

原文 ）是三大閃米特一神教的共同聖

### A8801 ））））␠在的（（在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|）|）|）|1 1 1 1
2|最大的城市之一，|␠|在|的|（|1 1 1 1
3|也是伊斯兰教的|（|在|的|。|1 1 1 1

### A8802 ）））斯拉（（（（（（（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|）|）|斯|1 1 1 1
2|最大的城市之一，|拉|（|（|（|1 1 1 1
3|也是伊斯兰教的|（|（|（|（|1 1 1 1

### B8801 ）是）␠是␠的␠伊斯兰␠␠2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|是|）|␠|2 2 2 2
2|最大的城市之一，|是|␠|的|␠|2 2 2 2
3|也是伊斯兰教的|伊斯兰|␠|␠|2|2 2 2 2

 cut ）)）） · 是␠（, · ␠,,,

### B8802 ））））），是是阿拉伯的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|）|）|）|1 1 1 1
2|最大的城市之一，|）|，|是|是|1 1 1 1
3|也是伊斯兰教的|阿拉伯|的|的|的|1 1 1 1

 cut ）））） · 是，（（ · ））））

### C8801 ）））␠2␠。␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|）|）|␠|2 1 1 1
2|最大的城市之一，|2|␠|。|␠|2 1 1 1
3|也是伊斯兰教的|1|␠|␠|␠|2 1 2 1

 offplan ））␠␠ · 1␠␠␠ · 2␠␠␠

 swap ）））␠ · 2␠。␠ · 2␠␠␠

 cut ）））， · 是（␠House， · ␠）␠House，

### C8802 ））））是，，，是（1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|）|）|）|1 1 1 1
2|最大的城市之一，|是|，|，|，|1 1 1 1
3|也是伊斯兰教的|是|（|1|，|1 1 1 1

 offplan ）））） · 是，，2 · 0月12

 swap ）））） · 是，，， · 是，1，

 cut ）））） · 是，，， · 是，，，

### D8801 ）城開為一個時開為一個的城市開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|城|開|為|3 3 3 3
2|最大的城市之一，|一個|時|開|為|3 3 2 3
3|也是伊斯兰教的|一個|的城市|開|為|3 3 3 3

 cut ）ah開） · ，ah為為 · ahah為為

### D8802 ））））為，，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|）|）|）|4 1 4 4
2|最大的城市之一，|為|，|，|，|4 1 1 1
3|也是伊斯兰教的|為|，|，|，|4 3 1 1

 cut ）））） · 為，，u · 為，uu

### E8801 ），）耶路城的20，，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|，|）|耶|1 1 1 1
2|最大的城市之一，|路|城|的|2|2 1 1 1
3|也是伊斯兰教的|0|，|，|2|1 1 1 1

 offplan ）））耶 · 地城市為為 · 穆城市的2

 swap ）)）耶 · 路，的國 · 都，，國

 cut ）)）↵) · 的␠國於 · 國	國	

### E8802 ）�的）是為的的中心國家，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|）是阿拉伯世界|）|�|的|）|4 4 4 4
2|最大的城市之一，|是|為|的|的|4 4 4 4
3|也是伊斯兰教的|中心|國家|，|的|4 4 4 4

 offplan ）耶）） · 是1，1 · ，2的的

 swap ）�）） · 是1的的 · 中心2，，

 cut ）�的a · 市�oa · 市�oa

## 161 train-s3101 

输入 該觀點於1972年首次提出，主流科學 

原生 家認為，宇宙的起源可以追溯到大爆炸理論 

原文 家主要以其不夠嚴密為由堅決拒絕

### A8801 家在認為、在在的、在在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|在|認為|、|1 1 1 1
2|的起源可以追溯|在|在|的|、|1 1 1 1
3|到大爆炸理論|在|在|的|、|1 1 1 1

### A8802 家學認為學術的，學術是，學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|學|認為|學|1 1 1 1
2|的起源可以追溯|術|的|，|學|1 1 1 1
3|到大爆炸理論|術|是|，|學|1 1 1 1

### B8801 家，認為200的␠20周期␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|，|認為|2|2 2 2 2
2|的起源可以追溯|0|0|的|␠|2 2 2 2
3|到大爆炸理論|2|0|周期|␠|2 2 2 2

 cut 家,教授, · 研究,,, · 學,,,

### B8802 家，認為在宇宙，量子可以被，可以可以 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|，|認為|在|1 1 1 1
2|的起源可以追溯|宇宙|，|量子|可以|1 1 1 1
3|到大爆炸理論|被|，|可以|可以|1 1 1 1

 cut 家，（（ · ）））） · ），（（

### C8801 家學學的觀，觀␠1認為。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|學|學|的|2 2 2 2
2|的起源可以追溯|觀|，|觀|␠|2 2 2 1
3|到大爆炸理論|1|認為|。|␠|2 1 1 1

 offplan 家學學， · 認為認為理論認為 · 是、運動在

 swap 家論學␠ · 22科學␠ · 22論␠

 cut 家的理論的 · 數性。， · 並的。，

### C8802 家，的論點，，，，，2科學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|，|的|論|1 1 1 1
2|的起源可以追溯|點|，|，|，|1 1 1 1
3|到大爆炸理論|，|，|2|科學|1 1 1 1

 offplan 家，的論 · 文，，認為 · ，宇宙的的

 swap 家認為認為， · ，，的， · ，，，，

 cut 家，的or · ，，論， · ，，，，

### D8801 家學認為為反是後為先科學科學為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|學|認為|為|3 3 2 3
2|的起源可以追溯|反|是|後|為|3 2 2 3
3|到大爆炸理論|先|科學|科學|為|3 3 2 3

 cut 家學為為 · 反認為為為 · 反為為為

### D8802 學，學論家，，，認為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|學|，|學|論|1 1 1 1
2|的起源可以追溯|家|，|，|，|4 1 1 1
3|到大爆炸理論|認為|，|，|，|4 4 1 1

 cut 家度學n · 稱，，n · 為大，n

### E8801 家認為認為國會2，202國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|認為|認為|國|1 1 1 1
2|的起源可以追溯|會|2|，|2|2 1 1 1
3|到大爆炸理論|0|2|國|國|2 1 1 1

 offplan 家2認為國 · 外的，國 · 外2，國

 swap 家	認為2 · 0是的2 · 0，，2

 cut 家人觀於 · 1人觀於 · 1人觀於

### E8802 家認為，的者地球的的質量、，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家認為，宇宙|家|認為|，|的|4 4 4 4
2|的起源可以追溯|者|地球|的|的|4 4 4 4
3|到大爆炸理論|質量|、|，|的|4 4 4 4

 offplan 界認為認為， · 地球的的的 · 宇宙在，，

 swap 界認為，學 · 者的的的 · 行為科學的的

 cut 家�的學 · 說�的學 · 說�o學

## 162 train-s370 

输入 總理由國民大會全體議員選出， 

原生 並由國民大會主席團全體議員 

原文 國民大會成員又是由人民投票選出

### A8801 由在為為，在的、在在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|由|在|為|為|1 1 1 1
2|大會主席團|，|在|的|、|1 1 1 1
3|全體議員|在|在|的|、|1 1 1 1

### A8802 由1由為國國國為國國國為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|由|1|由|為|1 1 1 1
2|大會主席團|國|國|國|為|1 1 1 1
3|全體議員|國|國|國|為|1 1 1 1

### B8801 由，將␠、␠組␠、␠、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|由|，|將|␠|2 2 2 2
2|大會主席團|、|␠|組|␠|2 2 2 2
3|全體議員|、|␠|、|␠|2 2 2 2

 cut 是man␠is, · 的␠的的 · 國␠的,

### B8802 由，國由國選由由，，國選 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|由|，|國|由|1 1 1 1
2|大會主席團|國|選|由|由|1 1 1 1
3|全體議員|，|，|國|選|1 1 1 1

 cut 並山は␠ · 2山選␠ · 2山選␠

### C8801 是國總␠2␠之␠1␠之␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|是|國|總|␠|2 1 1 1
2|大會主席團|2|␠|之|␠|2 1 1 1
3|全體議員|1|␠|之|␠|2 1 1 1

 offplan 是選選為 · 國的選2 · 人選選2

 swap 是選選， · 是國。␠ · 這␠。␠

 cut 是為於， · 國國於， · 國國於，

### C8802 是國國20年2選，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|是|國|國|2|1 1 1 1
2|大會主席團|0|年|2|選|1 1 1 1
3|全體議員|，|，|，|，|1 1 1 1

 offplan 是國12 · 月年選選 · 出，，選

 swap 是國11 · 年年1選 · ，，，，

 cut 是上國n · 級大，n · 級，，n

### D8801 由選為為主組織選為，0後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|由|選|為|為|3 3 2 3
2|大會主席團|主|組織|選|為|3 2 2 3
3|全體議員|，|0|後|為|2 2 2 2

 cut 由會為為 · 主選主席i · ↵ui為i

### D8802 並，國選後，，選舉，，選 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|並|，|國|選|4 1 1 1
2|大會主席團|後|，|，|選|4 1 1 1
3|全體議員|舉|，|，|選|4 1 1 3

 cut 並見為n · 個，為n · 個大，n

### E8801 並大國國會選會國會選，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|並|大|國|國|1 1 1 1
2|大會主席團|會|選|會|國|2 1 1 1
3|全體議員|會|選|，|國|2 1 1 1

 offplan 並選，國 · 民選國國 · 會選，國

 swap 並選，會 · 於↵為國 · 民選國國

 cut 並␠國會 · 議↵選選 · 後↵　↵

### E8802 並國國國會選，選出國國的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並由國民|並|國|國|國|4 4 4 4
2|大會主席團|會|選|，|選|3 4 4 4
3|全體議員|出|國|國|的|4 4 4 4

 offplan 並國，， · 國國，， · 國國，國

 swap 並國，國 · 會選，的 · 民選選選

 cut 並�oa · 選�oa · 選␠�o國

## 163 train-s1709 

输入 為了進一步紓緩鰂魚涌站轉乘的擠迫情況，政府提出了「紓緩鰂魚涌站乘客 

原生 擠迫」的措施，包括：↵1.␠� 

原文 擠塞工程」，決定擴建北角站，

### A8801 轉的」」的的的，包括在為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|的|」|」|1 1 1 1
2|措施，包括：↵|的|的|的|，|1 1 1 1
3|1.␠�|包括|在|為|，|1 1 1 1

### A8802 轉的」」計畫的，計劃將在將為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|的|」|」|3 1 1 1
2|措施，包括：↵|計畫|的|，|計劃|1 1 1 1
3|1.␠�|將|在|將|為|1 1 1 1

### B8801 轉，」2站0轉2站␠轉␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|，|」|2|2 2 2 2
2|措施，包括：↵|站|0|轉|2|2 2 2 2
3|1.␠�|站|␠|轉|␠|2 2 2 2

 cut 轉␠」ation · ␠way␠stationation · ␠␠」ation

### B8802 轉的轉轉」計畫計畫計劃，，將將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|的|轉|轉|1 1 1 1
2|措施，包括：↵|」|計畫|計畫|計劃|1 1 1 1
3|1.␠�|，|，|將|將|1 1 1 1

 cut 轉」」」 · 的車」」 · 」」」」

### C8801 數的車␠速␠」␠一␠方案␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|數|的|車|␠|2 1 1 1
2|措施，包括：↵|速|␠|」|␠|2 1 1 1
3|1.␠�|一|␠|方案|␠|2 1 2 1

 offplan 數的線轉 · 乘車轉␠ · 」」車␠

 swap 數的車␠ · 件措施」␠ · 。↵␠車␠

 cut 數」線␠ · 2␠線␠ · 2␠線␠

### C8802 轉轉的」（計劃，計劃）））） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|轉|的|」|1 1 1 1
2|措施，包括：↵|（|計劃|，|計劃|1 1 1 1
3|1.␠�|）|）|）|）|1 1 1 1

 offplan 轉的的轉 · 乘」」」 · 的，計劃計劃

 swap 轉轉」」 · 的措施，， · 並，乘客到

 cut 轉擠」」 · 的，，， · ，，，，

### D8801 轉」計劃為「0開為10開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|」|計劃|為|3 3 3 3
2|措施，包括：↵|「|0|開|為|3 4 2 4
3|1.␠�|1|0|開|為|3 3 2 3

 cut 轉」」為 · 名詞詞i · ，詞為為

### D8802 轉擠的」計畫措施，，於，該， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|轉|擠|的|」|3 1 1 1
2|措施，包括：↵|計畫|措施|，|，|3 1 1 1
3|1.␠�|於|，|該|，|4 1 4 1

 cut 轉流」」 · 計畫，，ts · u，，i

### E8801 擠	的202」計劃。，，於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|擠|	|的|2|2 1 1 1
2|措施，包括：↵|0|2|」|計劃|2 2 2 2
3|1.␠�|。|，|，|於|2 1 1 1

 offplan 數␠的轉 · 乘␠，系統 · 化␠0於

 swap 擠␠的轉 · 乘␠的2 · 0␠，建議

 cut 轉␠路↵ · 路↵文於 · 2␠　於

### E8802 擠的的的建議計劃」措施，請，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|擠迫」的|擠|的|的|的|3 3 4 4
2|措施，包括：↵|建議|計劃|」|措施|3 4 4 4
3|1.␠�|，|請|，|2|4 4 4 4

 offplan 擠轉的的 · 措施措施」」 · ，該，，

 swap 擠的的的 · 建議建議方案2 · 03，2

 cut 轉�a. · 」�a的 · 建議Ba政府

## 164 train-s3111 

输入 蓬塔德馬塔是委內瑞拉的城鎮，由莫納加斯州負責管轄，位於該國西北部，始建於 

原生 1850年，是委內瑞拉最 

原文 1940年，海拔高度250米

### A8801 1年的，1在人，1在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|年|的|，|1 1 1 1
2|年，是委|1|在|人|，|1 1 1 1
3|內瑞拉最|1|在|的|。|1 1 1 1

### A8802 111年，1，11年年1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|1|1|年|1 1 1 1
2|年，是委|，|1|，|1|1 1 1 1
3|內瑞拉最|1|年|年|1|1 1 1 1

### B8801 1␠的␠10的100的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|␠|的|␠|2 2 2 2
2|年，是委|1|0|的|1|2 2 2 2
3|內瑞拉最|0|0|的|␠|2 2 2 2

 cut 1en␠， · 是en，o · 的en的的

### B8802 1↵↵11世011年1於1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|↵↵|1|1|1 1 1 1
2|年，是委|世|0|1|1|1 1 1 1
3|內瑞拉最|年|1|於|1|1 1 1 1

 cut 1↵↵↵↵↵↵ · 在塔（a · ␠town塔塔a

### C8801 111␠世01␠世11␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|1|1|␠|2 1 2 1
2|年，是委|世|0|1|␠|2 1 2 1
3|內瑞拉最|世|1|1|␠|2 1 2 1

 offplan 11年1 · 月，11 · 年111

 swap 111␠ · 世01␠ · 世11␠

 cut 1，␠a · .d␠␠a · .d␠␠a

### C8802 1111年年，，是，11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|1|1|1|1 1 1 1
2|年，是委|年|年|，|，|1 1 1 1
3|內瑞拉最|是|，|1|1|1 1 1 1

 offplan 1111 · 年，11 · 1年城1

 swap 1世11 · 世年11 · 世，11

 cut 1特，ar · ，，，。 · 城，，。

### D8801 1年代後為，時期開為城城市後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|年代|後|為|3 3 3 3
2|年，是委|，|時期|開|為|3 3 3 3
3|內瑞拉最|城|城市|後|為|3 3 2 3

 cut 1era開u · ，年開為 · 1政府開為

### D8802 11時期的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|1|時期|的|4 3 1 1
2|年，是委|，|，|，|，|4 1 1 1
3|內瑞拉最|，|，|，|，|4 1 1 1

 cut 1，，， · ，，，， · ，，，。

### E8801 1年年12，，於111於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|年|年|1|1 1 1 1
2|年，是委|2|，|，|於|2 1 1 1
3|內瑞拉最|1|1|1|於|1 1 1 1

 offplan 11年1 · 2111 · 年011

 swap 11年1 · 21，2 · 0，的於

 cut 1␠國的 · ，，德， · 德，國於

### E8802 1111年，111111 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1850|1|1|1|1|4 4 4 4
2|年，是委|年|，|1|1|4 4 4 4
3|內瑞拉最|1|1|1|1|4 4 4 4

 offplan 11於前 · 馬1的的 · 城城，，

 swap 1111 · 年1，的 · 委年11

 cut 1�oa · ，�oa · 年�oa

## 165 train-s240 

输入 由於當時新聞媒體也同時乘坐在電車上，朝日新聞和每日新聞於9月26日的 

原生 報導，都提到，日本政府將在202 

原文 晚間以《連結東京與大阪的特快

### A8801 報導在時，都在的都，的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|在|時|，|1 1 1 1
2|，日本政府將|都|在|的|都|1 1 1 1
3|在202|，|的|的|，|1 1 1 1

### A8802 報導時時時不，，時時時時時 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|時|時|時|1 1 1 1
2|，日本政府將|不|，|，|時|1 1 1 1
3|在202|時|時|時|時|1 1 1 1

### B8801 報導，時200的␠2␠車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|，|時|2|2 2 2 2
2|，日本政府將|0|0|的|␠|2 2 2 2
3|在202|2|␠|車|␠|2 2 2 2

 cut 報導an站a · 站␠的, · 站␠站en

### B8802 報導版同時和報導，報導報導，，並並 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|版|同時|和|1 1 1 1
2|，日本政府將|報導|，|報導|報導|1 1 1 1
3|在202|，|，|並|並|1 1 1 1

 cut 報導山報和 · 《山の， · 報導》》》

### C8801 報導新聞版␠《《了␠《《版␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|新聞|版|␠|2 1 1 1
2|，日本政府將|《|《|了|␠|2 1 1 1
3|在202|《|《|版|␠|2 1 1 1

 offplan 報導時車新聞 · ，，車在 · 電東線␠

 swap 報導新聞版␠ · 《報導了␠ · 》《》␠

 cut 報導時線， · 都和線， · 而的線，

### C8802 報導時時時，，報導時，，時時 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|時|時|時|1 1 1 1
2|，日本政府將|，|，|報導|時|1 1 1 1
3|在202|，|，|時|時|1 1 1 1

 offplan 報導會中時 · ，，報導報導 · ，日本的報導

 swap 報導時，報導 · 的的的的 · 內容，的時

 cut 報導列，運動 · 員，的運動 · 生涯，，運動

### D8801 報導報導開為「「後為先」開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|報導|開|為|3 3 2 3
2|，日本政府將|「|「|後|為|3 2 2 3
3|在202|先|」|開|為|3 3 2 3

 cut 報導on開為 · 1時開為 · 1時為為

### D8802 報導，，，報導，，，報導報導，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|，|，|，|4 1 1 1
2|，日本政府將|報導|，|，|，|4 1 1 1
3|在202|報導|報導|，|，|4 4 1 1

 cut 報導，，， · ，，，， · ，，，，

### E8801 報導，，報導稱的的與22的報導 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|，|，|報導|2 1 1 1
2|，日本政府將|稱|的|的|與|1 1 1 1
3|在202|2|2|的|報導|1 1 1 1

 offplan 報導大，新聞 · 報導↵的與 · 朝新聞，新聞

 swap 報導報，報導 · 稱的國國 · 大，，國

 cut 報導l國新聞 · 媒體␠　	 · 　↵國　

### E8802 報導與，時報報導的的報導報導，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|報導，都提到|報導|與|，|時|3 4 4 4
2|，日本政府將|報|報導|的|的|4 4 4 4
3|在202|報導|報導|，|的|4 4 4 4

 offplan 報導1，， · 報導報導的的 · 報導報導的，

 swap 報導與，時 · 報報導的的 · 報導報導的的

 cut 報導�oan · ，�oan · 的�oan

## 166 train-s3136 

输入 2012年1月16日，蘇格蘭皇家銀行以73億美元，出售航空租賃業務 

原生 ，這標誌著蘇格蘭銀行的終 

原文 ，買家為三井住友金融集團，該

### A8801 ，，的，以，美元，的，的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|的|，|1 1 1 1
2|��著蘇格|以|，|美元|，|1 1 1 1
3|蘭銀行的終|的|，|的|。|1 1 1 1

### A8802 ，，，2業，，公司，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|，|2|1 1 1 1
2|��著蘇格|業|，|，|公司|1 1 1 1
3|蘭銀行的終|，|，|，|，|1 1 1 1

### B8801 。,的␠2␠公司␠2␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|。|,|的|␠|2 2 2 2
2|��著蘇格|2|␠|公司|␠|2 2 2 2
3|蘭銀行的終|2|␠|的|␠|2 2 2 2

 cut ，star␠Group， · 成為man␠Group， · 這man␠Group，

### B8802 ，，為，，，投資，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|為|，|1 1 1 1
2|��著蘇格|，|，|投資|，|1 1 1 1
3|蘭銀行的終|，|，|，|，|1 1 1 1

 cut ，峰，， · 成為峰，， · 的峰峰.

### C8801 ，、業務，以及，业务␠。↵，。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|、|業務|，|1 1 1 1
2|��著蘇格|以及|，|业务|␠|1 1 1 1
3|蘭銀行的終|。↵|，|。|␠|2 1 1 1

 offplan ，、公司， · 以及航空公司， · 並航空资产，

 swap ，、资产␠ · 11。␠ · 2␠。␠

 cut ，的␠Asset， · 並公司␠Assetings · ，。␠Asset，

### C8802 ，，，，，，2，，，2， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|，|，|1 1 1 1
2|��著蘇格|，|，|2|，|1 1 1 1
3|蘭銀行的終|，|，|2|，|1 1 1 1

 offplan ，，，至 · ，，主要公司 · 包括，包括航空

 swap ，，，， · ，，2， · ，，2，

 cut ，，，n · ，，其n · ，，，n

### D8801 ，资产资产為11為為，2為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|资产|资产|為|2 2 2 3
2|��著蘇格|1|1|為|為|3 3 2 3
3|蘭銀行的終|，|2|為|為|3 3 2 3

 cut ，公司為為 · 1公司為, · ，公司為為

### D8802 ，，，，，，其，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|，|，|1 1 1 1
2|��著蘇格|，|，|其|，|4 1 4 1
3|蘭銀行的終|，|，|，|，|3 3 1 1

 cut ，，，n · ，，，n · ，，，，

### E8801 ，，，20，，航空業␠的公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|，|2|2 1 1 1
2|��著蘇格|0|，|，|航空|2 1 1 1
3|蘭銀行的終|業|␠|的|公司|2 1 1 1

 offplan ，，，2 · 00，2 · 00，2

 swap ，，，至 · 22，2 · 0，，，

 cut ，␠公司↵ · A↵國␠the · ↵↵銀行銀行

### E8802 ，，，，，蘇，，，中国，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，這標�|，|，|，|，|4 4 1 4
2|��著蘇格|，|蘇|，|，|4 4 4 4
3|蘭銀行的終|，|中国|，|，|4 4 4 4

 offplan ，以，至 · 222， · 出售2，出售

 swap ，，，， · ，公司，， · ，公司，，

 cut ，�␠an · ␠deal�oan · ␠deal�␠theernational

## 167 train-s831 

输入 數據可視化的成功應歸於其背後基本思想的完備性：依據數據 

原生 的特性，選擇適當的視覺化工具，並 

原文 及其內在模式和關係，利用計算機生成的

### A8801 的的的，數據在的，數據在的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|的|的|，|1 1 1 1
2|適當的視覺|數據|在|的|，|1 1 1 1
3|化工具，並|數據|在|的|的|1 1 1 1

### A8802 的的，視圖的的的，，，視 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|的|，|視|1 1 1 1
2|適當的視覺|圖|的|的|的|1 1 1 1
3|化工具，並|，|，|，|視|1 1 1 1

### B8801 的，的，的，的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|，|的|，|2 2 2 2
2|適當的視覺|的|，|的|，|2 2 2 2
3|化工具，並|的|，|的|，|2 2 2 2

 cut 的,的， · 的,的, · 的,,,

### B8802 的，數據來源，數據數據，，數據數據 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|，|數據|來|1 1 1 1
2|適當的視覺|源|，|數據|數據|1 1 1 1
3|化工具，並|，|，|數據|數據|1 1 1 1

 cut 的，、， · ，，、↵↵ · ，，、↵↵

### C8801 的的的␠用␠。␠這、␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|的|的|␠|2 2 2 1
2|適當的視覺|用|␠|。|␠|2 2 2 1
3|化工具，並|這|、|␠|␠|2 2 2 1

 offplan 的的的分析 · 方法，、␠ · 、數據、␠

 swap 的的的的 · 特性數據。␠ · 2數據的␠

 cut 的的的、 · 具的的， · 以及的的，

### C8802 的，的的，，，數據的，的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|，|的|的|1 1 1 1
2|適當的視覺|，|，|，|數據|1 1 1 1
3|化工具，並|的|，|的|。|1 1 1 1

 offplan 的，的標準 · ，，，。 · ␠A數據的數據

 swap 的，的的 · ，，，數據 · 的，的，

 cut 的�的n · ，，性n · ，，，n

### D8801 的理論為為，，設計為，數據為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|理論|為|為|4 4 2 4
2|適當的視覺|，|，|設計|為|2 2 2 4
3|化工具，並|，|數據|為|為|4 3 2 3

 cut 的模型為為 · ，模型設計， · 數據模型為為

### D8802 來，，的數據，，，數據，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|來|，|，|的|1 1 1 1
2|適當的視覺|數據|，|，|，|3 1 1 1
3|化工具，並|數據|，|，|，|1 1 1 1

 cut 來體，s · as，，is · is，，i

### E8801 的的的國域↵↵20數據的圖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|的|的|國|2 1 1 1
2|適當的視覺|域|↵|↵|2|2 1 1 1
3|化工具，並|0|數據|的|圖|2 1 1 1

 offplan 的↵的與 · 數據↵↵數據 · 可↵的視

 swap 的的的與 · 性␠數據性 · 質，，會

 cut 的␠的的 · 特性␠視性 · 質␠視視

### E8802 的分的的特性，，的數據數據，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的特性，選擇|的|分|的|的|3 3 4 4
2|適當的視覺|特性|，|，|的|3 4 4 4
3|化工具，並|數據|數據|，|的|3 4 4 4

 offplan 的分的來 · 源的，， · 數據數據，，

 swap 的分的的 · 特性，，的 · 數據數據，的

 cut 的␠分␠the的 · 特性␠的的 · 特性␠的的

## 168 train-s1927 

输入 京劇司鼓作品頗多，曾與梅葆玖、尚長榮、李崇善、王夢雲 

原生 、張立新、張立新、張立新 

原文 、孫正陽、張學津、關懷、

### A8801 、在組、王在組、王組組、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|在|組|、|1 1 1 1
2|、張立新|王|在|組|、|1 1 1 1
3|、張立新|王|組|組|、|1 1 1 1

### A8802 、等，多部的，，曾以，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|等|，|多|1 1 1 1
2|、張立新|部|的|，|，|1 1 1 1
3|、張立新|曾|以|，|，|1 1 1 1

### B8801 等、等200、，及，、2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|等|、|等|2|2 2 2 2
2|、張立新|0|0|、|，|2 2 2 2
3|、張立新|及|，|、|2|2 2 2 2

 cut 、i、、 · iie、、 · ii、、

### B8802 、等等合作，在多，曾、中， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|等|等|合作|1 1 1 1
2|、張立新|，|在|多|，|1 1 1 1
3|、張立新|曾|、|中|，|1 1 1 1

 cut 、、、、 · 、、、、 · 、、、、

### C8801 、李、␠、、、␠、、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|李|、|␠|2 2 2 1
2|、張立新|、|、|、|␠|2 2 2 1
3|、張立新|、|、|、|␠|2 1 1 1

 offplan 、李、等 · 等、、等 · 、名家、␠

 swap 、李、␠ · 、、、␠ · 、、、␠

 cut 、、␠�, · 等、␠�, · 等,␠the,

### C8802 、共同、、、、創作、、、《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|共同|、|、|1 1 1 1
2|、張立新|、|、|創作|、|1 1 1 1
3|、張立新|、|、|《|《|1 1 1 1

 offplan 、合作、、 · 、，、《 · 、、、《

 swap 、共同、、 · 張、《、 · 張、《》

 cut 、唱，eng · ，，，, · ，，，，

### D8801 、等為為“團團為”是”。為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|等|為|為|3 3 2 3
2|、張立新|“|團|團|為|3 2 2 3
3|、張立新|”|是|”。|為|3 3 2 3

 cut 、等為為 · “ji演唱i · ”””，”

### D8802 等合作等梅派，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|等|合作|等|梅|4 4 1 4
2|、張立新|派|，|，|，|1 1 1 1
3|、張立新|，|，|，|，|1 1 1 1

 cut 等、、u · 來uuu · u，，u

### E8801 、合作、、、，，於1劇國於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|、|合作|、|、|1 1 1 1
2|、張立新|、|，|，|於|1 1 1 1
3|、張立新|1|劇|國|於|1 1 1 1

 offplan 、合作、王 · 少、、國 · 小、、國

 swap 、合作、、 · 、劇，、 · 、，，於

 cut 、␠�、、 · 等␠�、、 · 、␠�、、

### E8802 等王的的等趙等等名家同、名家 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、張立新|等|王|的|的|3 4 4 4
2|、張立新|等|趙|等|等|4 4 4 4
3|、張立新|名家|同|、|名家|3 4 4 4

 offplan 等李等等 · 名家創名家名家 · ，梅，。

 swap 等王的的 · 、趙的的 · 、趙等等

 cut 、�的樂 · 等�的樂 · 團�的樂

## 169 train-s880 

输入 有人認為莫雷爾在九年後所做的紀錄，將船 

原生 隻的航行時間縮短到1000公里 

原文 隻位置和島嶼細節給搞錯了

### A8801 隻在的的「在的，是在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|在|的|的|1 1 1 1
2|縮短到1|「|在|的|，|1 1 1 1
3|000公里|是|在|的|，|1 1 1 1

### A8802 隻的的人壽和，船隻的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|的|的|人|1 1 1 1
2|縮短到1|壽|和|，|船|3 1 1 1
3|000公里|隻|的|的|，|1 1 1 1

### B8801 隻，的，的，的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|，|的|，|2 2 2 2
2|縮短到1|的|，|的|，|2 2 2 2
3|000公里|的|，|的|，|2 2 2 2

 cut 隻␠的的 · 歷史␠的e · 的␠的的

### B8802 隻的歷史與海洋，船與海洋，船的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|的|歷史|與|1 1 1 1
2|縮短到1|海洋|，|船|與|1 1 1 1
3|000公里|海洋|，|船|的|1 1 1 1

 cut 隻的の的 · ，，、. · 、，、.

### C8801 隻的船␠、␠。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|的|船|␠|2 2 2 1
2|縮短到1|、|␠|。|␠|2 2 2 1
3|000公里|這|␠|。|␠|2 1 1 1

 offplan 隻的移船 · ，船船␠ · 、船，␠

 swap 隻的的␠ · 1␠。␠ · 這0。␠

 cut 隻的␠的␠ · 、␠␠， · ␠␠␠the.

### C8802 隻到的到達，，到達，的到 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|到|的|到|1 1 1 1
2|縮短到1|達|，|，|到|1 1 1 1
3|000公里|達|，|的|到|1 1 1 1

 offplan 隻到的歷史 · ，，，歷史 · ，，，到

 swap 隻到的到 · 達，，到 · 達，的到

 cut 隻到到n · 個，海n · 個，，n

### D8801 隻時代為為時0開為時0後為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|時代|為|為|3 2 3 3
2|縮短到1|時|0|開|為|3 3 2 3
3|000公里|時|0|後|為|3 3 2 3

 cut 隻在開為 · 的水域後為 · 何魚為為

### D8802 隻帶的的東西，，到現在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|帶|的|的|4 1 1 1
2|縮短到1|東西|，|，|到|4 1 1 1
3|000公里|現在|，|，|，|4 1 1 1

 cut 隻大與n · 飛，，n · 飛，，n

### E8801 隻的的與船的船的關係運動，會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|的|的|與|2 1 1 1
2|縮短到1|船|的|船|的|1 2 1 1
3|000公里|關係|運動|，|會|2 1 1 1

 offplan 隻1的與 · 1，的國 · 民，，國

 swap 隻運動國國 · 的的國國 · 國，國國

 cut 隻␠的與 · 船␠的␠的 · 關係␠認為與

### E8802 隻的的的歷史在的的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|隻的航行時間|隻|的|的|的|4 4 4 4
2|縮短到1|歷史|在|的|的|3 4 4 4
3|000公里|的|的|的|的|4 4 4 4

 offplan 隻的的的 · 船寫，， · 這莫，，

 swap 隻的的的 · 船␠�，， · 這他的的

 cut 隻�aan · 的␠�的的 · 數␠�的的

## 170 train-s157 

输入 嚴鴻逵，清朝初年浙江湖州人 

原生 ，字鴻逵，号鴻逵 

原文 ，字賡臣，師從呂留良

### A8801 ，，的。␠在的。，的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|，|的|。|1 1 1 1
2|�逵，号|␠|在|的|。|1 1 1 1
3|鴻逵|，|的|的|，|1 1 1 1

### A8802 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|，|，|，|1 1 1 1
2|�逵，号|，|，|，|，|1 1 1 1
3|鴻逵|，|，|，|，|1 1 1 1

### B8801 。在，␠。↵↵␠，␠。↵↵␠，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|。|在|，|␠|2 2 2 2
2|�逵，号|。↵↵|␠|，|␠|2 2 2 2
3|鴻逵|。↵↵|␠|，|␠|2 2 2 2

 cut ，,,, · ,␠of,, · ␠␠of,,

### B8802 ，山元，字号大是，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|山|元|，|1 1 1 1
2|�逵，号|字|号|大|是|1 1 1 1
3|鴻逵|，|，|，|，|1 1 1 1

 cut ，山，， · 字，，， · 号山，，

### C8801 ，中國。␠1␠。␠1␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|中國|。|␠|2 2 2 1
2|�逵，号|1|␠|。|␠|2 1 2 1
3|鴻逵|1|␠|。|␠|2 1 2 1

 offplan ，是，␠ · 《␠，人物 · 传，。␠

 swap ，中國。␠ · 1␠。␠ · 1␠。␠

 cut ，�。, · 字,,, · 。,,,

### C8802 ，，，，，，1，，，人物， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|，|，|，|1 1 1 1
2|�逵，号|，|，|1|，|1 1 1 1
3|鴻逵|，|，|人物|，|1 1 1 1

 offplan ，，，。 · ，，、1 · 8，主创始人

 swap ，，，， · ，，1， · ，，1，

 cut ，，，， · ，，，, · ，，，,

### D8801 ，曾，為，名，為，名，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|曾|，|為|2 2 2 2
2|�逵，号|，|名|，|為|3 3 2 3
3|鴻逵|，|名|，|為|2 2 2 3

 cut ，。開為 · “ji，， · 以為為為

### D8802 ，，，，字，南宋，号，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|，|，|，|1 1 1 1
2|�逵，号|字|，|南宋|，|4 1 1 1
3|鴻逵|号|，|，|，|4 1 1 1

 cut ，，，u · 0，，u · 0，，u

### E8801 ，�，清朝初人，清朝末人派人物 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|�|，|清朝|1 1 1 1
2|�逵，号|初|人|，|清朝|1 1 1 1
3|鴻逵|末|人|派|人物|1 1 1 1

 offplan ，，，清朝 · 末人人1 · 81，1

 swap ，，，清朝 · 末人，↵ · A人，清朝

 cut ，�，, · 字,國於 · 1↵↵↵↵↵

### E8802 ，曾，清朝名浙江江南词派清诗人词 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，字�|，|曾|，|清朝|4 4 4 4
2|�逵，号|名|浙江|江南|词|4 4 4 4
3|鴻逵|派|清|诗人|词|4 4 4 4

 offplan ，曾，， · 字浙江，， · 号1南宋。

 swap ，曾，清朝 · ，明人物人物 · ，清，人物

 cut ，�《an · ，�oan · ，�中國an

## 171 train-s1717 

输入 遊仙寺位於中國山西省高平市河西鎮宰李村遊仙山 

原生 ，是中國道教名山之一，是道教的祖 

原文 ，2001年被列為第五批全國

### A8801 ，，的，，在為。␠在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|，|的|，|1 1 1 1
2|名山之一，|，|在|為|。|1 1 1 1
3|是道教的祖|␠|在|的|。|1 1 1 1

### A8802 ，，，山高，有山，，，山 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|，|，|山|1 1 1 1
2|名山之一，|高|，|有|山|1 1 1 1
3|是道教的祖|，|，|，|山|1 1 1 1

### B8801 的␠寺␠。↵↵山西省␠␠有␠,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|的|␠|寺|␠|2 2 2 2
2|名山之一，|。↵↵|山西省|␠|␠|2 2 2 2
3|是道教的祖|有|␠|,|␠|2 2 2 2

 cut ，␠Tomb␠Mountaini · 是␠Mountain␠Mountaini · 的␠Mountain␠Mountaini

### B8802 ，，東山與山西，南山西北 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|，|東|山|1 1 1 1
2|名山之一，|與|山|西|，|1 1 1 1
3|是道教的祖|南|山|西|北|1 1 1 1

 cut ，山，, · 山山,␠ · 有山,,

### C8801 ，高亭␠1是亭␠1高亭␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|高|亭|␠|2 2 2 1
2|名山之一，|1|是|亭|␠|2 2 1 1
3|是道教的祖|1|高|亭|␠|2 2 1 1

 offplan ，山區␠ · 有0線␠ · 1␠，␠

 swap ，高亭␠ · 1高亭␠ · 21亭␠

 cut ，山␠Garden， · 是，␠Garden, · ␠,,,

### C8802 ，，，。，，山，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|，|，|。|1 1 1 1
2|名山之一，|，|，|山|，|1 1 1 1
3|是道教的祖|，|，|，|，|1 1 1 1

 offplan ，，，主 · 為為有為 · ，，佛，

 swap ，北，， · 西，山， · 南，，，

 cut ，道道. · ，山.. · ，，，.

### D8801 ，廟開為唐1開為元建開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|廟|開|為|3 3 3 3
2|名山之一，|唐|1|開|為|3 3 2 3
3|是道教的祖|元|建|開|為|3 2 2 3

 cut ，區開為 · 唐代w為， · 為w為為

### D8802 ，，山，海拔，高，為1山， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|，|山|，|1 1 1 1
2|名山之一，|海拔|，|高|，|4 1 1 1
3|是道教的祖|為|1|山|，|4 1 1 1

 cut ，，山， · 山，，， · 山，，，

### E8801 ，山道寺為山寺寺名，的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|山|道|寺|2 1 1 1
2|名山之一，|為|山|寺|寺|1 1 1 1
3|是道教的祖|名|，|的|1|2 1 1 1

 offplan ，，的的 · 頂，，寺 · 內，的於

 swap ，上道1 · 間山，寺 · 內名道於

 cut ，城寺山 · 下␠寺↵ · 游␠�仙山

### E8802 ，東，的東與，，西東東的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是中國道教|，|東|，|的|4 4 4 4
2|名山之一，|東|與|，|，|4 4 4 4
3|是道教的祖|西|東|東|的|4 4 4 4

 offplan ，東，的 · 陽與，， · 西3的的

 swap ，東，的 · 東與，， · 西東，，

 cut ，�ozhou · 為�oan · ，�oan

## 172 train-s2832 

输入 戰國後期，趙國與匈奴長期對峙，匈奴騎兵兇 

原生 勇，趙國軍隊則以精良的戰 

原文 悍強壯，比秦國與山東六國

### A8801 勇在的，趙在戰。趙在趙。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|在|的|，|1 1 1 1
2|軍隊則以|趙|在|戰|。|1 1 1 1
3|精良的戰|趙|在|趙|。|1 1 1 1

### A8802 勇，，戰力，，，趙，趙趙 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|，|，|戰|1 1 1 1
2|軍隊則以|力|，|，|，|1 1 1 1
3|精良的戰|趙|，|趙|趙|1 1 1 1

### B8801 勇，的在趙河北戰200。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|，|的|在|2 2 2 2
2|軍隊則以|趙|河北|戰|2|2 2 2 2
3|精良的戰|0|0|。|␠|2 2 2 2

 cut 勇an␠and， · 常an␠and, · 常anan,

### B8802 勇，戰在戰，戰在戰，趙， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|，|戰|在|1 1 1 1
2|軍隊則以|戰|，|戰|在|1 1 1 1
3|精良的戰|戰|，|趙|，|1 1 1 1

 cut 勇，，， · ，，，， · ，，，，

### C8801 勇、，，趙趙。␠這趙。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|、|，|，|2 2 2 2
2|軍隊則以|趙|趙|。|␠|2 2 2 1
3|精良的戰|這|趙|。|␠|2 2 2 1

 offplan 勇、以␠ · 10␠， · 趙，，␠

 swap 勇大，␠ · 且，，␠ · 。↵趙。␠

 cut 勇的␠�␠ · 、軍。, · ␠↵↵↵↵,

### C8802 勇，，趙國軍，20萬3軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|，|，|趙|1 1 1 1
2|軍隊則以|國|軍|，|2|1 1 1 1
3|精良的戰|0|萬|3|軍|1 1 1 1

 offplan 勇，趙趙 · 國軍，戰 · 力，能力數

 swap 勇，，趙 · 國軍國， · 趙趙，2

 cut 勇，，n · ，，擊， · ，，，，

### D8801 勇頻開為敵戰為為，。為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|頻|開|為|3 3 3 3
2|軍隊則以|敵|戰|為|為|3 3 2 3
3|精良的戰|，|。|為|為|3 3 3 3

 cut 勇在開為 · 戰戰為為 · ，時時為

### D8802 勇，戰趙國，，趙國國趙趙 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|，|戰|趙|1 1 1 1
2|軍隊則以|國|，|，|趙|1 1 1 1
3|精良的戰|國|國|趙|趙|4 1 1 1

 cut 勇，，u · 戰，，u · 戰，，u

### E8801 勇頻國趙國↵國國國↵趙趙 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|頻|國|趙|2 2 1 1
2|軍隊則以|國|↵|國|國|2 1 1 1
3|精良的戰|國|↵|趙|趙|2 1 1 1

 offplan 勇在趙趙 · 國城國國 · 都的的國

 swap 勇頻國趙 · 國↵國國 · 國↵趙趙

 cut 勇國國↵↵ · 趙↵↵國國 · ↵↵↵↵↵↵↵↵

### E8802 勇攻，的確趙趙趙趙趙的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勇，趙國|勇|攻|，|的|3 4 4 4
2|軍隊則以|確|趙|趙|趙|4 4 4 4
3|精良的戰|趙|趙|的|的|4 4 4 4

 offplan 勇頻，， · 趙趙，， · 趙趙，，

 swap 勇攻，的 · 確趙趙趙 · 趙�，，

 cut 勇�的an · 軍�oan · 軍�oan

## 173 train-s192 

输入 中國伊斯蘭教由中國伊斯蘭教協會管理，在195 

原生 9年12月19日由中國伊斯蘭 

原文 3年於北京成立，由十個民族的代表

### A8801 1年的、1在的人，在的人 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|1|年|的|、|1 1 1 1
2|月19日|1|在|的|人|1 1 1 1
3|由中國伊斯蘭|，|在|的|人|1 1 1 1

### A8802 91由中國政府伊斯成立地點教，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|1|由|中國|1 1 1 1
2|月19日|政府|伊斯|成立|地|1 1 1 1
3|由中國伊斯蘭|點|教|，|，|1 1 1 1

### B8801 90的␠theisl,的，由,的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|0|的|␠the|2 2 2 2
2|月19日|isl|,|的|，|2 2 2 2
3|由中國伊斯蘭|由|,|的|␠|2 2 2 2

 cut 1an的an · 由an的an · 的anmane

### B8802 91中國191組織191中國1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|1|中國|1|1 1 1 1
2|月19日|9|1|組織|1|1 1 1 1
3|由中國伊斯蘭|9|1|中國|1|1 1 1 1

 cut 9山（. · ）））） · ））（）

### C8801 901␠月1␠␠由␠1␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|0|1|␠|2 1 1 1
2|月19日|月|1|␠|␠|1 1 1 1
3|由中國伊斯蘭|由|␠|1|␠|1 1 1 1

 offplan 901␠ · 月月␠␠ · 10␠␠

 swap 901␠ · 月1␠␠ · 由01␠

 cut 9S␠， · 由I␠the， · I，，，

### C8802 9年11月日成立到，中國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|年|1|1|1 1 1 1
2|月19日|月|日|成立|到|1 1 1 1
3|由中國伊斯蘭|，|中國|，|，|1 1 1 1

 offplan 9年1的 · 1，，1 · 9年1創

 swap 9年11 · 月日成立1 · ，，中國，

 cut 9年1. · 1，中國， · 中國，，,

### D8801 10開為中國組織會中國伊斯伊斯兰會為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|1|0|開|為|2 2 2 3
2|月19日|中國|組織|會|中國|3 3 2 3
3|由中國伊斯蘭|伊斯|伊斯兰|會|為|3 3 2 3

 cut 1年開為 · 一個。會為 · 1ah為i

### D8802 91中國中國伊斯，的，中國，中國， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|1|中國|中國|3 3 1 1
2|月19日|伊斯|，|的|，|4 1 1 1
3|由中國伊斯蘭|中國|，|中國|，|3 1 1 1

 cut 9，中國u · du，（u · du，）u

### E8801 9的伊斯國國會議會會議↵的2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|的|伊斯|國|2 1 1 1
2|月19日|國|會議|會|會|1 1 1 1
3|由中國伊斯蘭|議|↵|的|2|1 1 1 1

 offplan 91伊斯1 · 11的中國 · 伊斯1的伊斯

 swap 9，的1 · 9，，伊斯 · 蘭␠會會

 cut 9␠�伊斯isl · 教	教isl · 教	教isl

### E8802 91中国19中國111中國1中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|9年12|9|1|中国|1|4 4 4 4
2|月19日|9|中國|1|1|4 3 4 4
3|由中國伊斯蘭|1|中國|1|中國|4 3 4 4

 offplan 90的的 · 中國中國下中國 · 伊斯1的的

 swap 90中国1 · 9中國11 · 11的的

 cut 9�中國an · 中國�oan · 成立␠�oah

## 174 train-s2817 

输入 由於胎兒酒精綜合症患者的學習系統受損，行為治療並非經常有效，或 

原生 在某些情況下，可能需要使用其他治療方法。 

原文 長時間有效，尤其是因胎兒酒精綜合症引起的

### A8801 在在的，因此在的，有在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|在|的|，|1 1 1 1
2|，可能需要使用|因此|在|的|，|1 1 1 1
3|其他治療方法。|有|在|的|，|1 1 1 1

### A8802 在在，患者可能的需要會較的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|在|，|患者|3 1 1 1
2|，可能需要使用|可能|的|需要|會|1 1 1 1
3|其他治療方法。|較|的|，|的|1 1 1 1

### B8801 無法、的␠。↵↵␠研究␠。↵↵↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|無法|、|的|␠|2 2 2 2
2|，可能需要使用|。↵↵|␠|研究|␠|2 2 2 2
3|其他治療方法。|。↵↵|↵↵|↵↵|↵↵|2 2 2 2

 cut 在,'s, · ␠,,, · ␠,,,

### B8802 在的學習在中時中中，時會中 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|的|學習|在|1 1 1 1
2|，可能需要使用|中|時|中|中|1 1 1 1
3|其他治療方法。|，|時|會|中|1 1 1 1

 cut 在的が的 · 情況中時， · ，法、↵↵

### C8801 在，。␠這治療。␠這這。↵↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|，|。|␠|2 2 2 1
2|，可能需要使用|這|治療|。|␠|2 1 2 1
3|其他治療方法。|這|這|。↵↵|␠|2 2 2 1

 offplan 無法行為治療治療 · 中中中的 · 患者。。治療

 swap 在，。␠ · 這␠。␠ · 這這。↵↵␠

 cut 在，治療， · 治療的␠the， · 治療，␠the，

### C8802 在，治療治療的的的，，，效果治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|，|治療|治療|4 1 1 1
2|，可能需要使用|的|的|的|，|1 1 1 1
3|其他治療方法。|，|，|效果|治療|1 1 1 1

 offplan 在，治療治療 · 的時間的結果 · ，，，研究

 swap 在，治療治療 · 的的的的 · ，，的治療

 cut 在，的n · 個，的n · 個，的n

### D8801 在治療為為時中後為時會為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|治療|為|為|3 3 2 3
2|，可能需要使用|時|中|後|為|3 2 2 3
3|其他治療方法。|時|會|為|為|3 3 3 3

 cut 在治療為為 · 時時後的 · ，治療開為

### D8802 無法，，研究人員一個的的治療，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|無法|，|，|研究|4 1 1 4
2|，可能需要使用|人員|一個|的|的|4 4 1 1
3|其他治療方法。|治療|，|，|，|3 1 1 1

 cut 無法，，h · ui，，n · ian，，n

### E8801 在的的治療中↵的	的	的會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|在|的|的|治療|1 1 1 1
2|，可能需要使用|中|↵|的|	|2 1 1 1
3|其他治療方法。|的|	|的|會|1 1 1 1

 offplan 在的的無法 · 有效	的	 · ，↵，	

 swap 在的的治療 · 下	沒有會 · 出現	的	

 cut 在在胎治療 · 後␠　↵ · A↵　的

### E8802 無法的，的治療治療，的治療以的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在某些情況下|無法|的|，|的|4 4 4 4
2|，可能需要使用|治療|治療|，|的|4 4 4 4
3|其他治療方法。|治療|以|的|的|4 4 4 4

 offplan 無法的的， · 改善治療，， · 因此在的的

 swap 無法的，的 · 治療的，的 · 治療治療，的

 cut 無法�e的 · 治療�的的 · 治療們的的

## 175 train-s1030 

输入 女主角周迅憑藉此片獲得2009年亞洲電影大 

原生 獎最佳女主角獎，並在2010年 

原文 獎及第27屆中國電影金雞獎最佳

### A8801 獎獎獎，並在為，2在的大 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|獎|獎|，|1 1 1 1
2|，並在2|並|在|為|，|1 1 1 1
3|010年|2|在|的|大|1 1 1 1

### A8802 獎最佳獎獎項，，她也的是是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|最佳|獎|獎|1 1 1 1
2|，並在2|項|，|，|她|1 1 1 1
3|010年|也|的|是|是|1 1 1 1

### B8801 獎影獎,並,獲␠2␠,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|影|獎|,|2 2 2 2
2|，並在2|並|,|獲|␠|2 2 2 2
3|010年|2|␠|,|␠|2 2 2 2

 cut 獎man獎e · 最佳ie的， · 是␠,,

### B8802 獎獎最佳最佳女主角女女主角最佳女主角最佳最佳獎 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|獎|最佳|最佳|1 1 1 1
2|，並在2|女主角|女|女主角|最佳|1 1 1 1
3|010年|女主角|最佳|最佳|獎|1 1 1 1

 cut 獎獎獎獎 · ，獎賞， · 她戰の，

### C8801 獎最佳獎␠。↵最佳獎␠22獎␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|最佳|獎|␠|2 1 1 1
2|，並在2|。↵|最佳|獎|␠|2 1 1 1
3|010年|2|2|獎|␠|2 1 1 1

 offplan 獎最佳獎獎 · 座，獎␠ · 金2獎␠

 swap 獎最佳獎␠ · 2␠。↵␠ · 2␠␠␠

 cut 獎獎獎, · 她金␠the, · 是AN␠the,

### C8802 獎，最佳獎項，，獎項，最佳， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|，|最佳|獎|1 1 1 1
2|，並在2|項|，|，|獎|1 1 1 1
3|010年|項|，|最佳|，|1 1 1 1

 offplan 獎，最佳最佳 · 女主角女主角女主角女主角 · ，，獎獎

 swap 獎，最佳獎 · 項，，， · ，，最佳，

 cut 獎獎獎獎 · ，，獎, · ，，，,

### D8801 獎最佳開為最佳女開為最佳名開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|最佳|開|為|3 3 3 3
2|，並在2|最佳|女|開|為|3 2 2 3
3|010年|最佳|名|開|為|3 2 2 3

 cut 獎獎獎m · ca獎獎i · -奖獎i

### D8802 獎，最佳最佳女主角女主角，她於，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|，|最佳|最佳|3 1 1 1
2|，並在2|女主角|女主角|，|她|4 1 1 4
3|010年|於|，|，|，|4 1 1 1

 cut 獎獎最佳， · 她，，n · ina，，，

### E8801 獎最佳的獎，	獎提名，	，於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|最佳|的|獎|4 1 1 1
2|，並在2|，|	|獎|提名|2 1 1 1
3|010年|，|	|，|於|1 1 1 1

 offplan 獎最佳周獎 · 最佳影獎獎 · ，↵↵中國

 swap 獎最佳影獎 · 最佳獎獎獎 · 。影獎獎

 cut 獎獎獎獎 · ，␠�獎u · obu導u

### E8802 獎�最佳的女主角女主角最佳最佳女主角最佳最佳最佳 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|獎最佳女主角獎|獎|�|最佳|的|3 3 4 3
2|，並在2|女主角|女主角|最佳|最佳|3 3 4 4
3|010年|女主角|最佳|最佳|最佳|3 4 4 4

 offplan 獎獎最佳最佳 · 女主角女主角女女 · 獎獲，提名

 swap 獎獎最佳最佳 · 女主角女主角最佳的 · 演技2，獎

 cut 獎�的a · 類�oa · 獎�aa

## 176 train-s891 

输入 香吉士橙起源於加利福尼亞州，那裏 

原生 的橙子非常有名，而且橙子的種子 

原文 陽光燦爛，生產出來的橙，

### A8801 的有的有橙橙的橙，。。， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|有|的|有|1 1 1 1
2|有名，而且橙|橙|橙|的|橙|1 1 1 1
3|子的種子|，|。|。|，|1 1 1 1

### A8802 的有有橙農的和和有的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|有|有|橙|1 1 1 1
2|有名，而且橙|農|的|和|和|1 1 1 1
3|子的種子|有|的|的|的|1 1 1 1

### B8801 的的的␠1␠有␠2␠是␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|的|的|␠|2 2 2 2
2|有名，而且橙|1|␠|有|␠|2 2 2 2
3|子的種子|2|␠|是|␠|2 2 2 2

 cut 的on的的 · 意思是在的的 · ，，的，

### B8802 的的橙有著，橙和橙，橙是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|的|橙|有|1 1 1 1
2|有名，而且橙|著|，|橙|和|1 1 1 1
3|子的種子|橙|，|橙|是|1 1 1 1

 cut 的山（的 · ）山）） · ），（.

### C8801 的的橘␠有，。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|的|橘|␠|2 2 2 1
2|有名，而且橙|有|，|。|␠|2 2 2 1
3|子的種子|這|␠|。|␠|2 1 1 1

 offplan 的的公司␠ · 1␠␠�␠ · 1␠公司␠

 swap 的的橘␠ · 有是。␠ · 這橙。␠

 cut 的的␠Orange， · 是，␠Orange， · 是，␠Orange，

### C8802 的巴的的橙，有橙的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|巴|的|的|1 1 1 1
2|有名，而且橙|橙|，|有|橙|1 1 1 1
3|子的種子|的|的|的|的|1 1 1 1

 offplan 的的的的 · 橙，和橙 · ，種的的

 swap 的的的的 · 橙，的橙 · 的種的色

 cut 的林的的 · 橙，在n · 的，的n

### D8801 的橙開為橙是開為橙橙開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|橙|開|為|3 3 3 3
2|有名，而且橙|橙|是|開|為|3 2 3 3
3|子的種子|橙|橙|開|為|3 3 3 3

 cut 的橙開為 · 橙橙開為 · 橙橙開為

### D8802 的的的的橙，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|的|的|的|4 1 1 4
2|有名，而且橙|橙|，|，|，|4 1 1 4
3|子的種子|，|，|，|，|4 1 1 1

 cut 的的的的 · 橙，是i · pec的ii

### E8801 的有的的橙，，橙色的的2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|有|的|的|1 1 1 1
2|有名，而且橙|橙|，|，|橙|1 1 1 1
3|子的種子|色|的|的|2|2 1 1 1

 offplan 的有的於 · 11的1 · 91，1

 swap 的有的於 · 1␠的的 · 1，，於

 cut 的	吉的 · 士␠吉␠ · 人␠吉␠

### E8802 的的的的橙、的的橙是的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的橙子非常|的|的|的|的|4 4 4 4
2|有名，而且橙|橙|、|的|的|4 4 4 4
3|子的種子|橙|是|的|的|4 4 4 4

 offplan 的的的的 · 橙橙，1 · 橙1的，

 swap 的的的的 · 橙有的的 · 橙橙的的

 cut 的�的ah · s�eah · s�ech

## 177 train-s1918 

输入 中世紀前期的歐洲黑暗時代（又稱中古時代；英語：Middle Ages；約476 

原生 -1453年）是中世紀的 

原文 年-1453年），日耳曼人

### A8801 -年至至1年））是在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|年|至|至|1 1 1 1
2|3年）是|1|年|）|）|1 1 1 1
3|中世紀的|是|在|的|、|1 1 1 1

### A8802 -1516））151中1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|1|5|1|1 1 1 1
2|3年）是|6|）|）|1|1 1 1 1
3|中世紀的|5|1|中|1|1 1 1 1

### B8801 -␠至，）0）␠由中時代␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|␠|至|，|2 2 2 2
2|3年）是|）|0|）|␠|2 2 2 2
3|中世紀的|由|中|時代|␠|2 2 2 2

 cut -␠至e · .␠）） · 是␠,é

### B8802 -至到1441142）） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|至|到|1|1 1 1 1
2|3年）是|4|4|1|1|3 1 1 1
3|中世紀的|4|2|）|）|1 1 1 1

 cut -至）. · ）））. · 在之（（

### C8801 -0年␠）1）␠1是␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|0|年|␠|1 1 1 1
2|3年）是|）|1|）|␠|2 1 1 1
3|中世紀的|1|是|␠|␠|2 1 2 1

 offplan -0至␠ · 10）1 · 0␠，1

 swap -0年␠ · 1␠）␠ · 由是␠␠

 cut -））， · 是的␠the， · 由，␠the，

### C8802 -至1到1）1）是，1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|至|1|到|1 1 1 1
2|3年）是|1|）|1|）|1 1 1 1
3|中世紀的|是|，|1|，|1 1 1 1

 offplan -至1到 · 1）11 · 世至時期到

 swap -至1到 · 1）1） · 世中11

 cut -至，） · 是勞，or · 基督教，的，

### D8801 -至後為紀␠為為）␠為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|至|後|為|3 3 3 3
2|3年）是|紀|␠|為|為|3 2 3 3
3|中世紀的|）|␠|為|為|3 3 3 3

 cut -至開為 · 1））） · ，在為為

### D8802 -至至48）））是一個，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|至|至|4|3 3 1 1
2|3年）是|8|）|）|）|1 1 1 1
3|中世紀的|是一個|，|，|，|4 1 1 1

 cut -，年至i · ），）i · 為，ii

### E8801 年到）至中世時代末（，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|年|到|）|至|1 1 1 1
2|3年）是|中|世|時代|末|1 1 1 1
3|中世紀的|（|，|的|的|1 1 1 1

 offplan -0年1 · 4␠）1 · 40的1

 swap 年到）至 · 11時代時代 · 的的的的

 cut 年␠世␠ · ～␠世␠ · ））世）

### E8802 -至）400））是至，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-145|-|至|）|4|4 4 4 4
2|3年）是|0|0|）|）|4 4 4 4
3|中世紀的|是|至|，|的|4 4 4 4

 offplan -至到至 · ）1）） · 是中，，

 swap -1）4 · 00）） · 是1的的

 cut -�oury · ）�oury · ，hoan

## 178 train-s1690 

输入 1727年雍正五年正月，清世宗派遣內閣學士僧格、副都統馬喇駐喇薩， 

原生 率軍攻佔喇薩城，並在城中 

原文 「與達賴喇嘛、康濟鼐、阿

### A8801 以在喇、藏、的、、、的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|以|在|喇|、|1 1 1 1
2|喇薩城，|藏|、|的|、|1 1 1 1
3|並在城中|、|、|的|、|1 1 1 1

### A8802 駐喇在喇薩、，喇薩、喇喇 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|駐|喇|在|喇|1 1 1 1
2|喇薩城，|薩|、|，|喇|1 1 1 1
3|並在城中|薩|、|喇|喇|1 1 1 1

### B8801 率，為␠朝␠前往␠。↵↵␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|率|，|為|␠|2 2 2 2
2|喇薩城，|朝|␠|前往|␠|2 2 2 2
3|並在城中|。↵↵|␠|。|␠|2 2 2 2

 cut 率an␠and, · ␠an,, · ␠an,,

### B8802 與，為以喇1清的為在皇帝， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|與|，|為|以|1 1 1 1
2|喇薩城，|喇|1|清|的|1 1 1 1
3|並在城中|為|在|皇帝|，|1 1 1 1

 cut 與山、（ · 、、の. · 、山、.

### C8801 與、喇␠、僧、␠、、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|與|、|喇|␠|2 2 2 1
2|喇薩城，|、|僧|、|␠|2 2 2 2
3|並在城中|、|、|、|␠|2 2 2 1

 offplan 與，、為 · 使、總␠ · 、並、␠

 swap 與、喇␠ · 、共同、␠ · 、␠。␠

 cut 與、喇， · 及，，， · 等，，，

### C8802 率駐喇17，11，，11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|率|駐|喇|1|1 1 1 1
2|喇薩城，|7|，|1|1|1 1 1 1
3|並在城中|，|，|1|1|1 1 1 1

 offplan 率到喇1 · 7，11 · ，，西藏1

 swap 率駐喇1 · 7，11 · ，，11

 cut 以巡西藏和 · ，，，, · ，，，,

### D8801 駐喇為為和喇為為駐前往為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|駐|喇|為|為|3 2 3 3
2|喇薩城，|和|喇|為|為|3 3 3 3
3|並在城中|駐|前往|為|為|3 2 3 3

 cut 與喇為為 · 和喇為i · ，對為i

### D8802 與在喇喇嘛，國的喇，僧喇 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|與|在|喇|喇|4 4 4 1
2|喇薩城，|嘛|，|國|的|3 1 1 1
3|並在城中|喇|，|僧|喇|4 1 4 1

 cut 與，喇u · 對，，u · 對，，u

### E8801 並，，於1城國國都，國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|並|，|，|於|1 1 1 1
2|喇薩城，|1|城|國|國|1 1 1 1
3|並在城中|都|，|國|國|1 1 1 1

 offplan 並在，國 · 境，，國 · 境，，，

 swap 並，，於 · 喇東國國 · 都城國國

 cut 並,國喇 · 薩␠的, · 國␠國喇

### E8802 駐�喇喇駐駐喇的任務喇，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|率軍攻佔|駐|�|喇|喇|3 4 4 4
2|喇薩城，|駐|駐|喇|的|3 4 4 4
3|並在城中|任務|喇|，|，|3 4 4 4

 offplan 駐1，為 · 喇清，， · 駐駐，，

 swap 駐�，喇 · 薩與，， · 喇喇西藏的

 cut 駐�a喇 · 薩�a喇 · 喇喇aan

## 179 train-s3156 

输入 虎鯨的體色圖樣主要由黑與白這兩種對比分明的色彩組成，位於身體腹面的白色區域自下顎往後 

原生 延伸，形成一個三角形，這三角形的頂 

原文 延伸至尾部處，在全黑的胸�

### A8801 延伸，約延伸至的的，而在為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|，|約|延伸|1 1 1 1
2|三角形，這|至|的|的|，|1 1 1 1
3|三角形的頂|而|在|為|，|1 1 1 1

### A8802 延伸，，，，的，這代表的，␠� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|，|，|，|1 1 1 1
2|三角形，這|，|的|，|這|1 1 1 1
3|三角形的頂|代表|的|，|␠�|1 1 1 1

### B8801 延伸的�，是在的␠。↵␠。↵↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|的|�|，|2 2 2 2
2|三角形，這|是|在|的|␠|2 2 2 2
3|三角形的頂|。↵|␠|。↵↵|␠|2 2 2 2

 cut 延伸head�的 · 頭␠�的， · 自fish,，

### B8802 延伸方向延伸，形成2尾到尾的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|方向|延伸|，|1 1 1 1
2|三角形，這|形成|2|尾|到|1 1 1 1
3|三角形的頂|尾|的|的|的|1 1 1 1

 cut 延伸，，， · ，，�， · ，，�.

### C8801 延伸，線␠由，。␠、，。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|，|線|␠|2 2 2 1
2|三角形，這|由|，|。|␠|2 2 2 1
3|三角形的頂|、|，|。|␠|2 2 2 1

 offplan 延伸是延伸␠ · 。↵␠。的 · 黑色↵↵。↵↵↵↵

 swap 延伸，。␠ · 這0。␠ · 這這。␠

 cut 延伸，面， · 自色面， · 自，面，

### C8802 延伸呈，到尾胸的头部，，，。↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|呈|，|到|1 1 1 1
2|三角形，這|尾|胸|的|头部|1 1 1 1
3|三角形的頂|，|，|，|。↵|1 1 1 1

 offplan 延伸，分長 · 約約1長 · ，，到長

 swap 延伸呈，到 · 尾胸的头部 · ，，，。↵

 cut 延伸，，n · ，，的n · ，，，，

### D8801 延伸延伸開為一個狀為為三角的開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|延伸|開|為|3 3 3 3
2|三角形，這|一個|狀|為|為|3 3 3 3
3|三角形的頂|三角|的|開|為|3 3 3 3

 cut 延伸延伸開為 · 一個形開為 · 三角的開為

### D8802 延伸分，兩側分白，兩，兩兩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|分|，|兩|1 1 1 1
2|三角形，這|側|分|白|，|3 1 1 1
3|三角形的頂|兩|，|兩|兩|4 1 1 1

 cut 延伸，，， · 這，，， · 這，，，

### E8801 延伸␠的的白色色，色區的的� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|␠|的|的|1 1 1 1
2|三角形，這|白色|色|，|色|2 1 1 1
3|三角形的頂|區|的|的|�|2 1 1 1

 offplan 延伸↵為為 · 1↵↵1 · ↵�的�

 swap 延伸␠的的 · 白色色，色 · 區�的為

 cut 延伸��面 · ，��↵ · ���的

### E8802 延伸頭，的尾的，的尾在，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|延伸，形成一個|延伸|頭|，|的|4 4 4 4
2|三角形，這|尾|的|，|的|4 4 4 4
3|三角形的頂|尾|在|，|的|4 4 4 4

 offplan 延伸的，延伸 · 到到至到 · 尾的的尾

 swap 延伸頭，的 · 白的，的 · 白頭，的

 cut 延伸側的的 · ，_的� · ��的�

## 180 train-s3188 

输入 西蘭卡普的圖案色彩艷麗，紋理豐富，一般分 

原生 為兩種，一種是細細的紋理， 

原文 為三類：自然物象圖案，幾何

### A8801 為為種，種和種，其中在種， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|為|種|，|1 1 1 1
2|一種是細細|種|和|種|，|1 1 1 1
3|的紋理，|其中|在|種|，|1 1 1 1

### A8802 為為、色、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|為|、|色|1 1 1 1
2|一種是細細|、|、|、|、|1 1 1 1
3|的紋理，|、|、|、|、|1 1 1 1

### B8801 為、和␠三、、␠、、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|、|和|␠|2 2 2 2
2|一種是細細|三|、|、|␠|2 2 2 2
3|的紋理，|、|、|、|␠|2 2 2 2

 cut 為␠and␠and、 · and、、、 · and、、、

### B8802 為時幾和時，兩兩相，相和 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|時|幾|和|1 1 1 1
2|一種是細細|時|，|兩|兩|1 1 1 1
3|的紋理，|相|，|相|和|1 1 1 1

 cut 為和、和 · 、、、、 · 和、、.

### C8801 為為、␠、、、␠、、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|為|、|␠|2 2 2 1
2|一種是細細|、|、|、|␠|2 2 2 1
3|的紋理，|、|、|、|␠|2 2 2 1

 offplan 為，、大 · 、、、， · 其中、。，

 swap 為、、␠ · 、、、␠ · 、、、␠

 cut 為色圖, · 紋,,, · 紋,。,

### C8802 為種、和、兩兩、兩、等等 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|種|、|和|1 1 1 1
2|一種是細細|、|兩|兩|、|1 1 1 1
3|的紋理，|兩|、|等|等|1 1 1 1

 offplan 為、兩幾 · 種，。圖 · 案，主風格

 swap 為、、兩 · 種種，色 · 系，、色

 cut 為、、和 · 四三等_ · 種，↵n

### D8801 為兩為為（圖為為）圖為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|兩|為|為|3 3 3 3
2|一種是細細|（|圖|為|為|3 3 3 3
3|的紋理，|）|圖|為|為|3 3 3 3

 cut 為紋開為 · （和為為 · ）為為為

### D8802 為，、分為、，，兩，，圖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|，|、|分|1 1 1 1
2|一種是細細|為|、|，|，|1 1 1 1
3|的紋理，|兩|，|，|圖|1 1 1 1

 cut 為、、， · ，，，u · 形，，u

### E8801 為	的	和	色圖，↵的	 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|	|的|	|2 1 1 1
2|一種是細細|和|	|色|圖|2 1 1 1
3|的紋理，|，|↵|的|	|2 1 1 1

 offplan 為			 · 和			 · 兩↵的	

 swap 為、的卡 · 、↵的↵ · 種色色↵↵

 cut 為	卡	 · 和	色	 · 兩	色	

### E8802 為兩的的，圖，，和圖的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|為兩種，|為|兩|的|的|3 4 4 4
2|一種是細細|，|圖|，|，|3 4 4 4
3|的紋理，|和|圖|的|的|4 4 4 4

 offplan 為為，、 · 、、，、 · 、、，、

 swap 為兩的的 · 兩三，， · 兩一，的

 cut 為�␠的 · 紋�的的 · 紋、的的

## 181 train-s154 

输入 據報導，雙方核發的進出口許可文件上，進口地為 

原生 中國，出口地為美國，但美國政府卻在 

原文 台北市立動物園，出口地則為中國四川

### A8801 德在的，出口出口為為德的的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|德|在|的|，|1 1 1 1
2|為美國，但|出口|出口|為|為|1 1 1 1
3|美國政府卻在|德|的|的|。|1 1 1 1

### A8802 中國，，，出口出口出口為china。，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|，|，|，|1 1 1 1
2|為美國，但|出口|出口|出口|為|1 1 1 1
3|美國政府卻在|china|。|，|，|1 1 1 1

### B8801 中國，市200公司，出口上海則， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|，|市|2|2 2 2 2
2|為美國，但|0|0|公司|，|2 2 2 2
3|美國政府卻在|出口|上海|則|，|2 2 2 2

 cut 中國y,, · 出口,,, · 。,,,

### B8802 中國，中國，出口，出口出口。中國出口出口 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|，|中國|，|1 1 1 1
2|為美國，但|出口|，|出口|出口|1 1 1 1
3|美國政府卻在|。|中國|出口|出口|1 1 1 1

 cut 中國山、， · 出口山門i · ，，。i

### C8801 中國市區␠、0區␠、␠區␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|市|區|␠|2 2 1 1
2|為美國，但|、|0|區|␠|2 1 1 1
3|美國政府卻在|、|␠|區|␠|2 1 1 1

 offplan 中國市區， · 出口上海區出口 · 地市區␠

 swap 中國市區␠ · 10區␠ · 1␠區␠

 cut 中國市␠Town， · 出口為␠Town， · 兩為␠Town，

### C8802 中國中國中國中國，，，中國中國，中國中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|中國|中國|中國|1 1 1 1
2|為美國，但|，|，|，|中國|1 1 1 1
3|美國政府卻在|中國|，|中國|中國|1 1 1 1

 offplan 中國，的， · ，出口中國中國 · ，，的。

 swap 中國中國的區 · ，，，， · ，中國中國中國

 cut 中國西巴_g · ，，，u · ，，，g

### D8801 香港縣開為「國開為香港國開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|香港|縣|開|為|3 3 3 3
2|為美國，但|「|國|開|為|3 3 3 3
3|美國政府卻在|香港|國|開|為|3 3 3 3

 cut 香港縣開為 · 1red開為 · 1為為為

### D8802 中國，中國，出口中國中國，中國，，中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|，|中國|，|4 4 4 4
2|為美國，但|出口|中國|中國|，|4 4 1 1
3|美國政府卻在|中國|，|，|中國|3 1 1 1

 cut 中國，，， · 出口，，， · 分別，，，

### E8801 中國東，中國出口的國國為，，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|東|，|中國|1 1 1 1
2|為美國，但|出口|的|國|國|1 1 1 1
3|美國政府卻在|為|，|，|國|2 1 1 1

 offplan 中國，，中國 · 出口2國國 · 為，，國

 swap 中國東，中國 · 出口↵國國 · 為↵國國

 cut 中國願，↵ · 出口↵國國 · 為↵國↵

### E8802 中國浙江北京中國海、上海，出口上海上海， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中國，出口地|中國|浙江|北京|中國|4 4 4 4
2|為美國，但|海|、|上海|，|4 4 4 1
3|美國政府卻在|出口|上海|上海|，|4 4 4 4

 offplan 中國的的中國 · 海，，， · ，中國，，

 swap 中國浙江北京中國 · 海、上海， · 出口中國，，

 cut 中國�oan · ，�oan · 為�oan

## 182 train-s122 

输入 「戰役」具有一個特定的故事情節 

原生 ，但並非一個完整的故事情節。例如， 

原文 ，由一系列互相關連的任務串聯起來。

### A8801 ，在的，這在個，，在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|在|的|，|1 1 1 1
2|一個完整的故事情|這|在|個|，|1 1 1 1
3|節。例如，|，|在|的|，|1 1 1 1

### A8802 ，，，是戰的，個別的，個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|，|，|是|1 1 1 1
2|一個完整的故事情|戰|的|，|個|1 1 1 1
3|節。例如，|別|的|，|個|1 1 1 1

### B8801 。在的␠一␠的␠一␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|。|在|的|␠|2 2 2 2
2|一個完整的故事情|一|␠|的|␠|2 2 2 2
3|節。例如，|一|␠|的|␠|2 2 2 2

 cut ，␠,, · ␠,,, · ␠,,,

### B8802 ，，戰，是，這，戰，戰， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|，|戰|，|1 1 1 1
2|一個完整的故事情|是|，|這|，|1 1 1 1
3|節。例如，|戰|，|戰|，|1 1 1 1

 cut ，：のの · 的，の」 · 。，（（

### C8801 ，在。␠1␠。␠2␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|在|。|␠|2 2 2 1
2|一個完整的故事情|1|␠|。|␠|2 1 1 1
3|節。例如，|2|␠|。|␠|2 1 1 1

 offplan ，是。, · 請,。戰 · 役,。戰

 swap ，是。␠ · 1␠。␠ · 2␠。␠

 cut ，「␠the, · ␠the,」, · ␠',␠the,

### C8802 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|，|，|，|1 1 1 1
2|一個完整的故事情|，|，|，|，|1 1 1 1
3|節。例如，|，|，|，|，|1 1 1 1

 offplan ，，，「 · 戰」」」 · ，，的「

 swap ，，，， · ，，，， · ，，，，

 cut ，，點, · 在，,, · 。，,,

### D8801 和並為為一個角色進行為一個。訓練為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|和|並|為|為|4 3 2 3
2|一個完整的故事情|一個|角色|進行|為|3 2 2 3
3|節。例如，|一個|。|訓練|為|4 2 2 3

 cut ，,為, · 一,開, · 戰,開,

### D8802 嗎，，「故事，，，是一個在一個， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|嗎|，|，|「|1 1 1 1
2|一個完整的故事情|故事|，|，|，|4 1 1 1
3|節。例如，|是一個|在|一個|，|1 1 1 1

 cut ，，，i · ↵↵，，i · ↵↵，↵↵i

### E8801 ，,的國民	的國民	的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|,|的|國|2 1 1 1
2|一個完整的故事情|民|	|的|國|2 1 1 1
3|節。例如，|民|	|的|國|2 1 1 1

 offplan ，↵的國 · 人↵國國 · 在↵，國

 swap ，↵的2 · 0，的戰 · 國的國國

 cut ，↵國↵ · 國↵國國 · 國↵國↵

### E8802 ，是，的戰「，的戰戰，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，但並非|，|是|，|的|4 4 4 4
2|一個完整的故事情|戰|「|，|的|4 4 4 4
3|節。例如，|戰|戰|，|的|4 4 4 4

 offplan ，在，， · ，這，， · ，的，，

 swap ，在，的 · 戰中，的 · 戰。的的

 cut ，�oan · 的�oan · 的�o的

## 183 train-s3395 

输入 克拉克明白制止薩德的唯一方法就是用佐 

原生 利尼亞的軍事力量來解決。他說 

原文 勞爾留下的水晶匕首殺了雷克斯。

### A8801 利的的。␠在的。␠在的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|的|的|。|1 1 1 1
2|軍事力量來|␠|在|的|。|1 1 1 1
3|解決。他說|␠|在|的|。|1 1 1 1

### A8802 利的的，他这句话他他现在他他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|的|的|，|1 1 1 1
2|軍事力量來|他|这句话|他|他|1 1 1 1
3|解決。他說|现在|他|他|他|1 1 1 1

### B8801 利的的的武器，。，，，的他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|的|的|的|2 2 2 2
2|軍事力量來|武器|，|。|，|2 2 2 2
3|解決。他說|，|，|的|他|2 2 2 2

 cut 利␠的的 · 武器man的i · ␠man的。

### B8802 治来来来来。来来来，来来 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|治|来|来|来|1 1 1 1
2|軍事力量來|来|。|来|来|1 1 1 1
3|解決。他說|来|，|来|来|1 1 1 1

 cut 治。の␠ · 佐，、␠ · 佐，、↵↵

### C8801 利的。␠以下␠。␠。↵␠。↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|的|。|␠|2 1 1 1
2|軍事力量來|以下|␠|。|␠|2 1 1 1
3|解決。他說|。↵|␠|。↵|␠|2 1 1 1

 offplan 利的。方式 · 是他，␠ · 用␠，用

 swap 利的。␠ · 以下␠。␠ · 选项␠。↵␠

 cut 利的。␠ · ␠␠␠the. · ␠...

### C8802 利，戰。，，一種，，，方式， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|，|戰|。|1 1 1 1
2|軍事力量來|，|，|一種|，|1 1 1 1
3|解決。他說|，|，|方式|，|1 1 1 1

 offplan 利，戰来 · 实现，他2 · 0年战目标

 swap 利，戰来 · ，，的， · ，，，，

 cut 利，射_ · ，，，， · ，，，，

### D8801 利来来阻止。。。␠请问↵说这 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|来|来|阻止|3 2 2 2
2|軍事力量來|。|。|。|␠|3 2 2 2
3|解決。他說|请问|↵|说|这|2 2 2 2

 cut 利來為i · im製開為 · 止。開，

### D8802 利，来的。，。他明白地地了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|，|来|的|4 1 1 1
2|軍事力量來|。|，|。|他|4 1 1 1
3|解決。他說|明白|地|地|了|4 1 1 1

 cut 利，，u · 的，，n · 的，，n

### E8801 利的的10，，来来，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|的|的|1|2 1 1 1
2|軍事力量來|0|，|，|来|2 1 1 1
3|解決。他說|来|，|，|的|2 1 1 1

 offplan 利的的方式 · 。	↵	 · 佐↵的	

 swap 利的的法 · 拉,，法 · 拉	的斯

 cut 利	的	 · 技术	克	 · 克	克	

### E8802 利的的的武器美国，来取代阻止的萨 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|利尼亞的|利|的|的|的|3 4 4 4
2|軍事力量來|武器|美国|，|来|3 4 4 4
3|解決。他說|取代|阻止|的|萨|4 4 4 4

 offplan 利的的的 · 武器。。。 · 佐美国的萨

 swap 利的的的 · 武器来来来 · 。美国的萨

 cut 利�oan · 来�oan · ，␠�o的

## 184 train-s185 

输入 東北地區屬於以漢文化為主體的多元文化圈，還融合了滿洲、蒙古、朝鮮、鄂倫春、鄂 

原生 温克、鄂克素爾等民族的元素。 

原文 溫克、錫伯及俄羅斯等民族

### A8801 温、族、鄂、族、鄂、的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|、|族|、|1 1 1 1
2|克素爾等|鄂|、|族|、|1 1 1 1
3|民族的元素。|鄂|、|的|、|1 1 1 1

### A8802 温、、滿族、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|、|、|滿|1 1 1 1
2|克素爾等|族|、|、|、|1 1 1 1
3|民族的元素。|、|、|、|、|1 1 1 1

### B8801 温、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|、|、|、|2 2 2 2
2|克素爾等|、|、|、|、|2 2 2 2
3|民族的元素。|、|、|、|、|2 2 2 2

 cut 温an、、 · 鄂in、、 · 、in、、

### B8802 温人文化的元素，，，，、這， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|人|文化|的|3 1 1 1
2|克素爾等|元素|，|，|，|1 1 1 1
3|民族的元素。|，|、|這|，|1 1 1 1

 cut 温人文化u · 0，uu · 0山uu

### C8801 温、、␠、、、␠、、、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|、|、|␠|2 2 2 2
2|克素爾等|、|、|、|␠|2 2 2 2
3|民族的元素。|、|、|、|␠|2 2 2 1

 offplan 温、、␠ · 、蒙古、␠ · 、、、␠

 swap 温、、␠ · 、、、␠ · 、、、␠

 cut 温、、、 · 、、、、 · 、、、、

### C8802 温、、等等、、等、等、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|、|、|等|3 1 1 1
2|克素爾等|等|、|、|等|1 1 1 1
3|民族的元素。|、|等|、|、|1 1 1 1

 offplan 温人、文化 · 等，、等 · 多文化文化文化

 swap 温、、、 · 、、、、 · 、、文化、

 cut 温爾、、 · 等勒、u · 等、、u

### D8801 温等文化為主以。為此詞。↵↵為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|等|文化|為|3 3 3 3
2|克素爾等|主|以|。|為|3 3 2 3
3|民族的元素。|此|詞|。↵↵|為|3 3 2 3

 cut 温等族為 · 的文化文化， · 這縣為為

### D8802 温、等滿蒙，文化這塊，，文化 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|、|等|滿|3 1 1 1
2|克素爾等|蒙|，|文化|這|1 1 1 1
3|民族的元素。|塊|，|，|文化|4 1 1 1

 cut 温、、u · 、、、u · u、、u

### E8801 温人、滿族人、、漢人、族 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|人|、|滿|1 1 1 1
2|克素爾等|族|人|、|、|1 1 1 1
3|民族的元素。|漢|人|、|族|1 1 1 1

 offplan 温人、滿 · 族人、漢 · 人人、滿

 swap 温人、滿 · 族文化、、 · 漢文化文化文化

 cut 温ai、、 · 鄂ai、、 · 鄂␠、、

### E8802 温的的的多元中國文化文化。以，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|温克、鄂|温|的|的|的|3 4 4 4
2|克素爾等|多元|中國|文化|文化|3 4 4 4
3|民族的元素。|。|以|，|。|4 4 4 4

 offplan 温的等等 · 文化的的的 · 歷史文化。。

 swap 温的的的 · 多元中國文化文化 · 。在的的

 cut 温�的an · 文化�oan · 文化N文化文化

## 185 train-s2542 

输入 該市和格但斯克、格丁尼亞組 

原生 成的國家足球隊在2018年世界杯 

原文 成的三聯市，名列波蘭第四大都會

### A8801 合在的、以在的、在在的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|合|在|的|、|1 1 1 1
2|隊在20|以|在|的|、|1 1 1 1
3|18年世界杯|在|在|的|、|1 1 1 1

### A8802 合、，格丁斯斯斯克、、格 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|合|、|，|格|1 1 1 1
2|隊在20|丁|斯|斯|斯|1 1 1 1
3|18年世界杯|克|、|、|格|1 1 1 1

### B8801 合、的␠20、␠20、2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|合|、|的|␠|2 2 2 2
2|隊在20|2|0|、|␠|2 2 2 2
3|18年世界杯|2|0|、|2|2 2 2 2

 cut 合,,, · ,,,, · ␠,,,

### B8802 合區兩個和、區將和格山分別和 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|合|區|兩個|和|1 1 1 1
2|隊在20|、|區|將|和|1 1 1 1
3|18年世界杯|格|山|分別|和|1 1 1 1

 cut 合山、、 · 、山、、 · 、山、↵↵

### C8801 成市車␠2␠車␠10車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|成|市|車|␠|2 2 1 1
2|隊在20|2|␠|車|␠|2 1 1 1
3|18年世界杯|1|0|車|␠|2 1 1 1

 offplan 成市車, · 是市車␠ · 1␠車␠

 swap 成為車␠ · 1␠。␠ · 20車␠

 cut 成、␠City， · 是，␠House， · ␠City，，，

### C8802 建，中心、格，12日，12 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|建|，|中心|、|1 1 1 1
2|隊在20|格|，|1|2|1 1 1 1
3|18年世界杯|日|，|1|2|1 1 1 1

 offplan 合，、2 · 0名1與 · ，，隊組

 swap 建，中心、 · 格俄2、 · 格，22

 cut 合、，, · ，，,, · ，，,,

### D8801 合城市開為俄城市開為俄城市開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|合|城市|開|為|3 3 3 3
2|隊在20|俄|城市|開|為|3 3 2 3
3|18年世界杯|俄|城市|開|為|3 3 2 3

 cut 成政府開e · ↵政府開為 · 俄政府開為

### D8802 成，、，為，，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|成|，|、|，|1 1 1 1
2|隊在20|為|，|，|，|4 1 1 1
3|18年世界杯|為|，|，|，|4 1 1 1

 cut 成，但和 · 格，，n · ag，，n

### E8801 建↵的20↵組國民↵的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|建|↵|的|2|2 1 1 1
2|隊在20|0|↵|組|國|2 1 1 1
3|18年世界杯|民|↵|的|國|2 1 1 1

 offplan 建城市的國 · 立，，國 · 立城市，國

 swap 成城市的國 · 立城市國國 · 立城市國國

 cut 建↵↵↵ · 根據і國國 · 務і國і

### E8802 成市的的市市，的市市，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的國家足球|成|市|的|的|3 4 4 4
2|隊在20|市|市|，|的|3 4 4 4
3|18年世界杯|市|市|，|的|3 4 4 4

 offplan 成市的的 · 俄在，和 · 格的的的

 swap 成市的的 · 格市、的 · 格市、，

 cut 成�ea · 市�oa · 市�oa

## 186 train-s3170 

输入 香蕉含有維生素B6，可以提高血清素 

原生 的含量，使心情愉快，改善睡眠，增强免疫力 

原文 濃度，能有助於抵抗抑鬱症。

### A8801 的的的，血血的，可以血的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|的|的|，|1 1 1 1
2|心情愉快，改善|血|血|的|，|1 1 1 1
3|睡眠，增强免疫力|可以|血|的|，|1 1 1 1

### A8802 的，，提高人的的，人的的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|，|，|提高|1 1 1 1
2|心情愉快，改善|人的|的|，|人的|1 1 1 1
3|睡眠，增强免疫力|的|，|，|，|1 1 1 1

### B8801 的水平含量的，，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|水平|含量|的|2 2 2 2
2|心情愉快，改善|，|，|，|，|2 2 2 2
3|睡眠，增强免疫力|，|，|的|，|2 2 2 2

 cut 的，的的 · ，，，， · ，，，，

### B8802 的，含量含量含量，可以可以提高，提高提高 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|，|含量|含量|1 1 1 1
2|心情愉快，改善|含量|，|可以|可以|1 1 1 1
3|睡眠，增强免疫力|提高|，|提高|提高|4 1 1 1

 cut 的，、i · ，，のi · ↵↵，↵↵↵↵

### C8801 的水平水平␠。↵维生素。␠请问␠。↵↵␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|水平|水平|␠|2 2 2 1
2|心情愉快，改善|。↵|维生素|。|␠|2 1 1 1
3|睡眠，增强免疫力|请问|␠|。↵↵|␠|2 1 1 1

 offplan 的水平含量的 · ，所以。， · 请问。。的

 swap 的水平水平␠ · 。↵␠。␠ · 。↵↵␠。↵↵␠

 cut 的的的， · 维生素↵维生素， · 维生素维生素维生素，

### C8802 的，水平含量，，，，，，血， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|，|水平|含量|1 1 1 1
2|心情愉快，改善|，|，|，|，|1 1 1 1
3|睡眠，增强免疫力|，|，|血|，|4 1 1 1

 offplan 的，水平水平 · ，，血血 · 素水平水平水平

 swap 的神经水平含量 · ，，，， · ，神经神经，

 cut 的，，n · ，，，， · ，，，，

### D8801 的水平水平水平，促进水平，改善，，提高 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|水平|水平|水平|3 2 2 4
2|心情愉快，改善|，|促进|水平|，|2 2 2 4
3|睡眠，增强免疫力|改善|，|，|提高|2 2 2 2

 cut 的水平數， · 維素為的 · ，的作用為的

### D8802 含量水平水平含量，血，维生素B2。维生素 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|含量|水平|水平|含量|2 3 1 3
2|心情愉快，改善|，|血|，|维生素|1 3 1 3
3|睡眠，增强免疫力|B|2|。|维生素|2 3 1 3

 cut 含量，，c · ort，，c · ort，，c

### E8801 的，的水平，，，，，，，血 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|，|的|水平|2 1 1 1
2|心情愉快，改善|，|，|，|，|1 1 1 1
3|睡眠，增强免疫力|，|，|，|血|1 1 1 1

 offplan 的，，水平 · ，↵，1 · 0，，维生素

 swap 的，，2 · 0，，維 · 生素↵的2

 cut 的，，␠levels · ，，維␠the · ␠levels␠維␠the

### E8802 的能含量的，，，维生素B能吗的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的含量，使|的|能|含量|的|3 4 4 4
2|心情愉快，改善|，|，|，|维生素|4 4 4 4
3|睡眠，增强免疫力|B|能|吗|的|4 4 4 4

 offplan 的神经的水平 · ，维生素，， · 可以可以的神经

 swap 的神经的的 · 含量2含量吗 · ？2维生素维生素

 cut 的�的的 · 含量h的， · 所以）的维生素

## 187 train-s3752 

输入 小說的主人公高爾德既是猶太政治家，前國務卿基辛格的崇拜者，卻又表示看 

原生 不起基辛格，對基辛格的態度是 

原文 不起基辛格，厭惡基辛格，可

### A8801 不起在的，這在的。␠在的。↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|在|的|，|1 1 1 1
2|，對基辛|這|在|的|。|1 1 1 1
3|格的態度是|␠|在|的|。↵|1 1 1 1

### A8802 不起不，中國文學的，是誰的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|不|，|中國|1 1 1 1
2|，對基辛|文學|的|，|是|1 1 1 1
3|格的態度是|誰|的|，|的|1 1 1 1

### B8801 不起的的␠。↵␠。␠這␠的␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|的|的|␠|2 2 2 2
2|，對基辛|。↵|␠|。|␠|2 2 2 2
3|格的態度是|這|␠|的|␠|2 2 2 2

 cut 不起en's的 · 。.。， · 這␠的的

### B8802 不起的不␠信的高是，。基， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|的|不|␠|1 1 1 1
2|，對基辛|信|的|高|是|1 1 1 1
3|格的態度是|，|。|基|，|1 1 1 1

 cut 不起的（␠ · ）））） · ），（↵↵

### C8801 不起的。␠這␠。␠這␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|的|。|␠|2 2 2 1
2|，對基辛|這|␠|。|␠|2 1 1 1
3|格的態度是|這|␠|。|␠|2 1 1 1

 offplan 不起的␠的 · 作家␠。␠ · 《␠。↵↵␠

 swap 不起的。␠ · 這␠。␠ · 這␠。␠

 cut 不起的的， · 這S。， · 這↵↵␠the，

### C8802 不起，的，，，他，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|，|的|，|1 1 1 1
2|，對基辛|，|，|他|，|1 1 1 1
3|格的態度是|的|，|，|，|1 1 1 1

 offplan 不起，的的 · ，，，。 · ␠，，。

 swap 不起，的的 · ，，，， · ，，的，

 cut 不起，的n · ，，，， · ，，，，

### D8801 不起不為為的的，為何他，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|不|為|為|3 2 2 3
2|，對基辛|的|的|，|為|3 3 2 3
3|格的態度是|何|他|，|為|3 3 2 3

 cut 不起的為i · .w開i · .的開i

### D8802 不起他，，這，，他認為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|他|，|，|4 4 1 4
2|，對基辛|這|，|，|他|4 1 1 1
3|格的態度是|認為|，|，|，|4 1 1 1

 cut 不起，，or · 是，，， · ，，，i

### E8801 不起的的國務人的國務的的國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|的|的|國|1 1 1 1
2|，對基辛|務|人|的|國|2 1 1 1
3|格的態度是|務|的|的|國|1 1 1 1

 offplan 不起是的國 · 務，，國 · 務的國認為

 swap 不起的國國 · 長，，國 · 國的國國

 cut 不起人的的 · 。␠�的, · 的␠的的

### E8802 不起自己的的父親國，的這基的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|不起基辛格|不起|自己|的|的|4 4 4 4
2|，對基辛|父親|國|，|的|4 4 4 4
3|格的態度是|這|基|的|的|4 4 4 4

 offplan 不起的的的 · 美國他，。 · 這高的的

 swap 不起自己的的 · 美國。，。 · 這高的的

 cut 不起�的an · ，�oan · 認為o的的

## 188 train-s2836 

输入 1979年至1985年丈夫畢季龍出任聯合國副秘書長時 

原生 ，他一直以“中國人”為名，從 

原文 ，胡濟邦也到美國紐約，擔任

### A8801 ，的的↵↵1在的。␠在的↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|的|的|↵↵|1 1 1 1
2|“中國人”|1|在|的|。|1 1 1 1
3|為名，從|␠|在|的|↵↵|1 1 1 1

### A8802 ，，，時值，，年，，，年 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|，|，|時|1 1 1 1
2|“中國人”|值|，|，|年|1 1 1 1
3|為名，從|，|，|，|年|1 1 1 1

### B8801 ，,,,。␠,␠。↵↵␠,␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|,|,|,|2 2 2 2
2|“中國人”|。|␠|,|␠|2 2 2 2
3|為名，從|。↵↵|␠|,|␠|2 2 2 2

 cut ，,,, · ,,,, · ,an,,

### B8802 ，1為的中國，曾的中國1他在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|1|為|的|1 1 1 1
2|“中國人”|中國|，|曾|的|1 1 1 1
3|為名，從|中國|1|他|在|1 1 1 1

 cut ，山の↵↵ · 1峰↵↵↵↵ · 在山の↵↵

### C8801 ，總總␠10。␠11。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|總|總|␠|2 2 2 1
2|“中國人”|1|0|。|␠|2 1 2 1
3|為名，從|1|1|。|␠|2 1 2 1

 offplan ，,總在 · 國北京房中國 · 的的房␠

 swap ，總總␠ · 1␠。␠ · 1␠。↵␠

 cut ，,先生, · 在,。， · 為,␠the.

### C8802 ，曾,,，，中國，，，中國， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|曾|,|,|1 1 1 1
2|“中國人”|，|，|中國|，|1 1 1 1
3|為名，從|，|，|中國|，|1 1 1 1

 offplan ，曾的中國 · 人民，總到 · 達，11

 swap ，他,， · ，，中國， · ，，中國，

 cut ，在了. · （，，, · ，，，，

### D8801 ，,為為中國中國為為中國發展為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|,|為|為|2 2 2 3
2|“中國人”|中國|中國|為|為|3 3 2 3
3|為名，從|中國|發展|為|為|3 3 2 3

 cut ，,為i · 2公司開i · 1長時為

### D8802 ，，，，為，他，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|，|，|，|4 1 1 1
2|“中國人”|為|，|他|，|4 1 1 1
3|為名，從|為|，|，|，|4 1 1 1

 cut ，，↵↵c · ↵↵↵↵↵↵↵↵ · A↵↵↵↵↵↵

### E8801 ，,國國民	的國民	↵↵國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|,|國|國|1 1 1 1
2|“中國人”|民|	|的|國|2 1 1 1
3|為名，從|民|	|↵↵|國|2 1 1 1

 offplan ，↵的國 · 務↵，國 · 務↵，國

 swap ，↵的國 · 務↵國國 · 務↵↵國

 cut ，↵國, · 國↵國國 · ↵↵國國

### E8802 ，的的的經歷中國、的的的1的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，他一直以|，|的|的|的|4 4 4 4
2|“中國人”|經歷|中國|、|的|3 4 4 4
3|為名，從|的|的|1|的|4 4 4 4

 offplan ，的的， · 的聯合的他 · ，1的中國

 swap ，的的的 · 經歷楊、的 · 的1的的

 cut ，�的an · 在�oan · 的�oan

## 189 train-s958 

输入 乘客若在兩站間轉乘，無論使用八達通還是單程車票 

原生 ，均需支付車費。若轉乘過程中的 

原文 ，均需當作兩段車程處理，並

### A8801 ，，張，李在元，張，站， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|，|張|，|1 1 1 1
2|車費。若|李|在|元|，|1 1 1 1
3|轉乘過程中的|張|，|站|，|1 1 1 1

### A8802 ，，，計算，，票價的，數 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|，|，|計|1 1 1 1
2|車費。若|算|，|，|票|1 1 1 1
3|轉乘過程中的|價|的|，|數|1 1 1 1

### B8801 ，在車，均，車␠之間，車␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|在|車|，|2 2 2 2
2|車費。若|均|，|車|␠|2 2 2 2
3|轉乘過程中的|之間|，|車|␠|2 2 2 2

 cut ，,,， · ,,␠will, · ,,,,

### B8802 ，，均均需，可需，，免費， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|，|均|均|1 1 1 1
2|車費。若|需|，|可|需|1 1 1 1
3|轉乘過程中的|，|，|免費|，|1 1 1 1

 cut ，，，， · ，，車i · 均，（i

### C8801 ，均票␠費␠。␠请问␠票␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|均|票|␠|1 1 1 1
2|車費。若|費|␠|。|␠|2 1 1 1
3|轉乘過程中的|请问|␠|票|␠|2 1 1 1

 offplan ，均車方式 · 費為票␠ · 1␠␠的␠

 swap ，均票␠ · 1␠。␠ · 请问␠票␠

 cut ，，車， · 票，車， · 票，車.

### C8802 ，均，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|均|，|，|1 1 1 1
2|車費。若|，|，|，|，|1 1 1 1
3|轉乘過程中的|，|，|，|，|1 1 1 1

 offplan ，均可，運 · 費，費票 · ，，，單

 swap ，均，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8801 ，應後為先車開為____車開為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|應|後|為|3 3 3 3
2|車費。若|先|車|開|為|3 3 3 3
3|轉乘過程中的|____|車|開|為|3 2 2 4

 cut ，車開為 · 綠時後為 · 轉時開為

### D8802 ，，，該車，，，都會，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|，|，|該|4 4 4 4
2|車費。若|車|，|，|，|4 1 1 1
3|轉乘過程中的|都會|，|，|，|4 4 4 1

 cut ，，，i · B，，i · C，，i

### E8801 ，，，20，，會獲得，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|，|，|2|2 1 1 1
2|車費。若|0|，|，|會|2 1 1 1
3|轉乘過程中的|獲得|，|，|為|2 1 1 1

 offplan ，，，國 · 立␠，國 · 立␠，國

 swap ，，，會 · 獲得			 · 的	票免費

 cut ，␠路↵ · A↵國會 · ↵↵國↵

### E8802 ，請，，，車，，，車，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，均需支付|，|請|，|，|4 4 4 4
2|車費。若|，|車|，|，|4 4 4 4
3|轉乘過程中的|，|車|，|，|4 4 4 4

 offplan ，到，， · ，車的， · ，␠�，均

 swap ，均，， · ，免費，的 · 。↵↵通過，。

 cut ，�oa · 車�e車 · 車�e車

## 190 train-s193 

输入 中國的其他民族中也有少數人信奉伊斯蘭教的，如 

原生 ____。↵A.␠耶路撒冷人↵ 

原文 蒙古族中的托茂人、藏族中的卡力

### A8801 （在的、（的的、（的的、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|（|在|的|、|1 1 1 1
2|␠耶路|（|的|的|、|1 1 1 1
3|撒冷人↵|（|的|的|、|1 1 1 1

### A8802 波的、斯里、、阿拉、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|波|的|、|斯|1 1 1 1
2|␠耶路|里|、|、|阿|1 1 1 1
3|撒冷人↵|拉|、|、|、|1 1 1 1

### B8801 波、的␠。↵↵␠、␠。↵↵␠�、␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|波|、|的|␠|2 2 2 2
2|␠耶路|。↵↵|␠|、|␠|2 2 2 2
3|撒冷人↵|。↵↵|␠�|、|␠|2 2 2 2

 cut ____anians, · ____inians, · ____inians,

### B8802 （在的，（、印度，的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|（|在|的|，|3 1 1 1
2|␠耶路|（|、|印度|，|1 1 1 1
3|撒冷人↵|的|的|的|的|1 1 1 1

 cut （山（（ · ）山）、） · 。↵↵山（（

### C8801 波波。␠這␠。␠2␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|波|波|。|␠|2 2 2 2
2|␠耶路|這|␠|。|␠|2 1 2 1
3|撒冷人↵|2|␠|。|␠|2 1 1 1

 offplan 波波。民族 · 的波。␠ · 這。。␠

 swap 波波。␠ · 這␠。␠ · 2␠。␠

 cut 波大。， · 请问，␠the， · ␠的。，

### C8802 波南的的穆，、。，，穆， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|波|南|的|的|1 1 1 1
2|␠耶路|穆|，|、|。|1 1 1 1
3|撒冷人↵|，|，|穆|，|1 1 1 1

 offplan 波南、印度 · 、尼、的 · 、亞、等

 swap 波南的的 · 穆，、， · ，的的的

 cut （特（和 · 、（、， · 、、、、

### D8801 ____族中國蒙古人信仰開為教教為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|____|族|中國|蒙古|3 3 3 3
2|␠耶路|人|信仰|開|為|3 3 3 3
3|撒冷人↵|教|教|為|為|3 3 3 3

 cut （族亞、 · 色族開、 · 漢亞亞、

### D8802 阿拉伯，、的阿拉伯，，，等等，的阿拉伯 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|阿拉伯|，|、|的|4 1 4 4
2|␠耶路|阿拉伯|，|，|，|4 4 4 4
3|撒冷人↵|等等|，|的|阿拉伯|4 3 1 3

 cut ____人人u · ↵↵↵↵uu · ↵↵，uu

### E8801 波人的國教↵教↵（人的伊斯 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|波|人|的|國|1 1 1 1
2|␠耶路|教|↵|教|↵|1 1 1 1
3|撒冷人↵|（|人|的|伊斯|1 1 1 1

 offplan ____在的蒙古 · 。↵↵國國 · 在在的國

 swap ____的的印度 · 人人人教 · 。↵人的的

 cut 波丹教的 · 穆丹教k · 、丹教教

### E8802 波的的的穆在的的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|____。↵A.|波|的|的|的|3 4 4 4
2|␠耶路|穆|在|的|的|3 4 4 4
3|撒冷人↵|的|的|的|的|4 4 4 4

 offplan ____蒙古的的 · 穆。↵。↵。↵ · 答案的的的

 swap ____的的的 · 穆在的的 · 穆的的的

 cut ____�eu · 族�ou · 人�eu

## 191 train-s3161 

输入 水庫正常庫容為1003萬立方米，集雨面 

原生 積為10000平方米，若將其 

原文 積為13平方千米，海拔為33.

### A8801 積積為，年年為，年年為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|積|為|，|1 1 1 1
2|000平方米|年|年|為|，|1 1 1 1
3|，若將其|年|年|為|，|1 1 1 1

### A8802 積積為1003，若水蓄庫 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|積|為|1|3 1 1 1
2|000平方米|0|0|3|，|1 1 1 1
3|，若將其|若|水|蓄|庫|1 1 1 1

### B8801 積，積20001平方米␠，0 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|，|積|2|2 2 2 2
2|000平方米|0|0|0|1|2 2 2 2
3|，若將其|平方米|␠|，|0|2 2 2 2

 cut 積␠is為1 · 0.，， · 則␠is的的

### B8802 積積積為111為，，為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|積|積|為|1 1 1 1
2|000平方米|1|1|1|為|1 1 1 1
3|，若將其|，|，|為|，|1 1 1 1

 cut 積為為. · 2，，， · ，，水，

### C8801 積1池␠11。␠1␠。␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|1|池|␠|2 2 2 1
2|000平方米|1|1|。|␠|2 1 2 1
3|，若將其|1|␠|。|␠|2 1 2 1

 offplan 積地積1 · 0001 · 平方米001

 swap 積1積␠ · 11。␠ · 20。␠

 cut 積為為， · 年水為， · 年，為，

### C8802 積總1面积.，11月年蓄庫 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|總|1|面积|1 1 1 1
2|000平方米|.|，|1|1|1 1 1 1
3|，若將其|月|年|蓄|庫|1 1 1 1

 offplan 積積1積 · ，，12 · 月，蓄庫

 swap 積積1面积 · 為，1為 · ，，11

 cut 積為1為 · ，，，n · ，，，n

### D8801 積面积為為10為為10為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|面积|為|為|3 3 3 3
2|000平方米|1|0|為|為|3 3 3 3
3|，若將其|1|0|為|為|3 3 3 3

 cut 積為為為 · 10為為 · 1為為為

### D8802 積，1總積，為，為庫庫蓄 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|，|1|總|3 1 1 3
2|000平方米|積|，|為|，|3 1 1 3
3|，若將其|為|庫|庫|蓄|3 1 1 2

 cut 積度為n · 平方米，，n · 為大為n

### E8801 積1的為11蓄20，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|1|的|為|1 1 1 1
2|000平方米|1|1|蓄|2|1 1 1 1
3|，若將其|0|，|，|，|2 1 1 1

 offplan 積␠為2 · 0000 · 0001

 swap 積蓄積積 · 11為為 · 11，2

 cut 積␠庫為 · 1␠水↵ · A↵水庫

### E8802 積積的10012萬0，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積為10|積|積|的|1|3 4 4 4
2|000平方米|0|0|1|2|4 4 4 4
3|，若將其|萬|0|，|，|3 4 4 4

 offplan 積積面积， · 為1為為 · 11的1

 swap 積積的1 · 02，為 · 1為的的

 cut 積�␠1 · 0m␠³ · /m␠的，
