# v87 逐块转译

␠ 表示空格，↵ 表示换行。单个词片可能产生残缺字节，按整段合并为准。每行最后四个编号是四行 P 各自权重最大的块内目标，非语义标签。

## 0 GUM_vlog_covid-58 

输入 I don't really know exactly how it tastes because I can only like I can kind of taste the 

原生 ␠food.␠But␠I␠know␠that␠it's␠a␠very␠good␠place 

原文 ␠cheese,␠um␠the␠saltiness,␠but␠it's␠more␠so

### A8701 ␠food...␠Can␠I␠I␠what␠would␠I?↵↵?↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|.|.|.|2 1 2 1
2|␠know␠that␠it's|␠Can|␠I|␠I|␠what|2 2 2 1
3|␠a␠very␠good␠place|␠would|␠I|?↵↵|?↵↵|2 1 2 2

### A8702 ␠flavors␠of␠food␠of␠myself␠and␠but␠but␠uh␠is␠is␠me 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠flavors|␠of|␠food|␠of|1 3 1 1
2|␠know␠that␠it's|␠myself|␠and|␠but|␠but|1 1 1 1
3|␠a␠very␠good␠place|␠uh|␠is|␠is|␠me|3 1 1 1

### B8701 ␠food␠and,␠of␠course,,,␠but␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|␠and|,|␠of|1 1 1 1
2|␠know␠that␠it's|␠course|,|,|,|1 1 1 1
3|␠a␠very␠good␠place|␠but|␠is|,|␠of|3 1 1 1

### B8702 ␠food,␠but␠the␠food,␠is␠the␠best,␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|,|␠but|␠the|2 2 2 3
2|␠know␠that␠it's|␠food|,|␠is|␠the|2 2 2 3
3|␠a␠very␠good␠place|␠best|,|␠is|␠the|2 2 2 3

### C8701 ␠food␠stuff␠of␠are␠of␠that␠a␠are␠of␠food␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|␠stuff|␠of|␠are|4 4 1 1
2|␠know␠that␠it's|␠of|␠that|␠a|␠are|4 4 4 4
3|␠a␠very␠good␠place|␠of|␠food|␠a|␠are|4 4 4 1

### C8702 ␠food␠stuff.␠a␠lot␠I␠is␠a␠lot␠mix.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|␠stuff|.|␠a|4 1 1 1
2|␠know␠that␠it's|␠lot|␠I|␠is|␠a|4 1 1 1
3|␠a␠very␠good␠place|␠lot|␠mix|.|␠a|4 1 1 1

### D8701 ␠food...␠What␠to␠a␠the␠food␠the?? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|.|.|.|3 3 3 3
2|␠know␠that␠it's|␠What|␠to|␠a|␠the|3 3 3 3
3|␠a␠very␠good␠place|␠food|␠the|?|?|3 3 3 3

### D8702 ␠food␠and␠and␠and␠it␠and␠and␠to␠me␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|␠and|␠and|␠and|4 1 1 1
2|␠know␠that␠it's|␠it|␠and|␠and|␠to|4 1 1 1
3|␠a␠very␠good␠place|␠me|␠and|␠and|␠and|1 1 1 1

### E8701 ␠food␠things␠things␠things.␠but␠things␠things␠things␠things␠things␠things 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|␠things|␠things|␠things|2 1 1 1
2|␠know␠that␠it's|.|␠but|␠things|␠things|1 1 1 1
3|␠a␠very␠good␠place|␠things|␠things|␠things|␠things|1 1 1 1

### E8702 ␠food␠things␠of␠that␠place␠place.␠but␠I␠food␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠food.␠But␠I|␠food|␠things|␠of|␠that|3 3 3 3
2|␠know␠that␠it's|␠place|␠place|.|␠but|3 3 3 1
3|␠a␠very␠good␠place|␠I|␠food|␠of|␠that|3 3 1 1

## 96 train-s2294 

输入 中共在1982年將中共中央主要負責人由黨主席改回1943年以前的總書記，同時重新設立 

原生 中央政治局，並將中央政治局常委的組 

原文 自1975年被廢除的國家主席

### A8701 中央中央，，其開始是，是由，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|中央|，|，|2 2 2 2
2|並將中央政治|其|開始|是|，|2 2 2 2
3|局常委的組|是|由|，|，|2 2 2 2

### A8702 中央會，，並總，為中央，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|會|，|，|1 1 1 1
2|並將中央政治|並|總|，|為|1 1 1 1
3|局常委的組|中央|，|，|，|1 1 1 1

### B8701 中央黨，，即為的為（。↵黨↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|黨|，|，|1 1 1 1
2|並將中央政治|即|為|的|為|1 1 1 1
3|局常委的組|（|。↵|黨|↵|1 1 1 1

### B8702 中央的為為（中央中國為中央中央將為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|的|為|為|3 3 3 3
2|並將中央政治|（|中央|中國|為|3 3 3 3
3|局常委的組|中央|中央|將|為|3 3 3 3

### C8701 中央了，，並的了，是的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|了|，|，|1 1 1 1
2|並將中央政治|並|的|了|，|1 1 1 1
3|局常委的組|是|的|，|，|1 1 1 1

### C8702 中央中央（的））））局，為（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|中央|（|的|1 1 1 1
2|並將中央政治|）|）|）|）|1 1 1 1
3|局常委的組|局|，|為|（|1 1 1 1

### D8701 中央的，總書書的總書的為總 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|的|，|總|3 3 3 3
2|並將中央政治|書|書|的|總|3 3 3 3
3|局常委的組|書|的|為|總|3 3 3 3

### D8702 中央委，，並，，在1黨中央， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|中央|委|，|，|1 1 1 1
2|並將中央政治|並|，|，|在|1 1 1 1
3|局常委的組|1|黨|中央|，|1 1 1 1

### E8701 ____總總黨委總為黨總。↵總黨 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|____|總|總|黨|1 1 1 1
2|並將中央政治|委|總|為|黨|1 1 1 1
3|局常委的組|總|。↵|總|黨|1 1 1 1

### E8702 黨，的，黨，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中央政治局，|黨|，|的|，|1 1 1 1
2|並將中央政治|黨|，|，|，|1 1 1 1
3|局常委的組|，|，|的|，|1 1 1 1

## 1 GUM_whow_parachute-6 

输入 This may seem obvious, but deep, even breathing (despite the rushing 

原生 ␠air)␠can␠help␠you␠relax.␠It␠is␠a␠simple␠technique 

原文 ␠slipstream)␠and␠controlling␠your␠heart-rate␠are␠essential␠to␠your

### A8701 ␠air)␠and␠of␠course␠the␠breathing␠the␠of␠taken␠you␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠air|)|␠and|␠of|2 1 2 2
2|␠you␠relax.␠It|␠course|␠the|␠breathing|␠the|2 2 2 2
3|␠is␠a␠simple␠technique|␠of|␠taken|␠you|␠is|2 2 2 2

### A8702 ␠air␠command␠comment␠in␠the)))␠helps␠to␠can␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠air|␠command|␠comment|␠in|1 3 1 1
2|␠you␠relax.␠It|␠the|)|)|)|1 3 1 1
3|␠is␠a␠simple␠technique|␠helps|␠to|␠can|␠is|3 3 1 1

### B8701 ␠of␠of))␠can␠is␠is␠of␠the␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|␠of|)|)|1 1 1 1
2|␠you␠relax.␠It|␠can|␠is|␠is|␠of|1 1 1 1
3|␠is␠a␠simple␠technique|␠the|␠is|,|.|1 1 1 1

### B8702 ␠heart)␠is)␠is␠help␠helps␠the␠body␠help␠help␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠heart|)|␠is|)|2 2 2 3
2|␠you␠relax.␠It|␠is|␠help|␠helps|␠the|2 2 2 3
3|␠is␠a␠simple␠technique|␠body|␠help|␠help|␠the|2 2 2 3

### C8701 ␠of␠of))␠can␠can␠a␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|␠of|)|)|4 1 1 1
2|␠you␠relax.␠It|␠can|␠can|␠a|␠are|4 4 4 4
3|␠is␠a␠simple␠technique|␠of|␠of|␠a|␠are|4 4 4 1

### C8702 ␠of))␠in␠a␠the␠is␠a␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|)|)|␠in|4 1 1 1
2|␠you␠relax.␠It|␠a|␠the|␠is|␠a|4 1 4 1
3|␠is␠a␠simple␠technique|␠a|␠a|␠a|␠a|4 1 1 1

### D8701 ␠of)))␠is␠the␠a␠the␠most␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|)|)|)|2 3 2 3
2|␠you␠relax.␠It|␠is|␠the|␠a|␠the|3 3 3 3
3|␠is␠a␠simple␠technique|␠most|␠the|.|␠the|3 3 3 3

### D8702 ␠of␠and␠and␠of␠your␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|␠and|␠and|␠of|4 1 1 1
2|␠you␠relax.␠It|␠your|␠and|␠and|␠and|4 1 1 1
3|␠is␠a␠simple␠technique|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠of␠of)␠nature␠of␠the␠is␠of␠the␠the␠is␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|␠of|)|␠nature|2 1 1 1
2|␠you␠relax.␠It|␠of|␠the|␠is|␠of|1 1 1 1
3|␠is␠a␠simple␠technique|␠the|␠the|␠is|␠is|1 1 1 1

### E8702 ␠of)␠of␠that␠part␠can␠of␠that␠part␠can␠can␠can 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠air)␠can␠help|␠of|)|␠of|␠that|3 3 3 3
2|␠you␠relax.␠It|␠part|␠can|␠of|␠that|3 3 3 3
3|␠is␠a␠simple␠technique|␠part|␠can|␠can|␠can|3 3 3 3

## 2 GUM_voyage_isfahan-32 

输入 1596, dating from the Saffavid era, 

原生 ␠is␠a␠19th-century␠Persian␠novel␠by␠the␠Persian 

原文 ␠the␠avenue␠is␠the␠most␠historically␠famous␠in␠all␠of␠Persia

### A8701 ␠is␠the␠the␠the␠oldest␠of␠of␠of␠the␠the␠of. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠the|␠the|␠the|2 2 2 2
2|9th-century␠Persian|␠oldest|␠of|␠of|␠of|2 2 2 2
3|␠novel␠by␠the␠Persian|␠the|␠the|␠of|.|2 2 2 2

### A8702 ␠was␠the␠is␠of␠the␠of␠in␠of␠the␠of␠conference␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠was|␠the|␠is|␠of|4 1 1 1
2|9th-century␠Persian|␠the|␠of|␠in|␠of|4 1 1 1
3|␠novel␠by␠the␠Persian|␠the|␠of|␠conference|␠of|4 1 1 1

### B8701 ␠is␠is␠is␠is␠a␠is,␠of␠the␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠is|␠is|␠is|1 1 1 1
2|9th-century␠Persian|␠a|␠is|,|␠of|1 1 1 1
3|␠novel␠by␠the␠Persian|␠the|␠is|,|␠of|1 1 1 1

### B8702 ␠is␠is␠the␠the␠oldest␠␠of␠the␠␠␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠is|␠the|␠the|3 3 2 3
2|9th-century␠Persian|␠oldest|␠|␠of|␠the|1 1 1 3
3|␠novel␠by␠the␠Persian|␠|␠|␠of|␠of|1 1 1 3

### C8701 ␠is␠is␠the␠were␠of␠of␠of␠of␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠is|␠the|␠were|1 1 1 1
2|9th-century␠Persian|␠of|␠of|␠of|␠of|1 1 1 1
3|␠novel␠by␠the␠Persian|␠of|␠of|␠of|␠of|1 1 1 1

### C8702 ␠is␠is␠the␠the␠oldest␠of␠of␠of␠the␠and␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠is|␠the|␠the|4 1 1 1
2|9th-century␠Persian|␠oldest|␠of|␠of|␠of|4 1 1 1
3|␠novel␠by␠the␠Persian|␠the|␠and|␠in|␠in|4 1 1 1

### D8701 ␠is␠the␠a␠the␠oldest␠of␠of␠of␠the␠of.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠the|␠a|␠the|3 3 2 3
2|9th-century␠Persian|␠oldest|␠of|␠of|␠of|3 3 3 3
3|␠novel␠by␠the␠Persian|␠the|␠of|.|.|3 3 2 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠and|␠and|␠and|␠and|1 1 1 1
2|9th-century␠Persian|␠and|␠and|␠and|␠and|1 1 1 1
3|␠novel␠by␠the␠Persian|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠isains␠was␠period␠of␠the␠period␠period␠of␠of␠period␠period 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|ains|␠was|␠period|1 1 1 1
2|9th-century␠Persian|␠of|␠the|␠period|␠period|1 1 1 1
3|␠novel␠by␠the␠Persian|␠of|␠of|␠period|␠period|1 1 1 1

### E8702 ␠is␠of␠of␠the␠most␠of␠of␠that␠of␠historical␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠1|␠is|␠of|␠of|␠the|3 3 3 1
2|9th-century␠Persian|␠most|␠of|␠of|␠that|3 3 3 1
3|␠novel␠by␠the␠Persian|␠of|␠historical|␠of|␠of|3 3 3 3

## 3 GUM_bio_hadid-31 

输入 Her fourth-year student project was a painting of a hotel in the form of a bridge 

原生 .␠The␠bridge␠was␠made␠of␠a␠large␠sheet␠of␠paper, 

原文 ,␠inspired␠by␠the␠works␠of␠the␠Russian␠suprematist␠artist

### A8701 .␠bridge␠between.␠The␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|␠bridge|␠between|.|2 2 2 2
2|␠made␠of␠a␠large|␠The|␠the|␠the|␠the|2 2 2 2
3|␠sheet␠of␠paper,|␠the|␠the|␠the|␠the|2 2 2 2

### A8702 ␠over␠the␠bridge␠of␠dreams.␠bridge.␠dreams␠the␠was␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|␠over|␠the|␠bridge|␠of|1 1 1 1
2|␠made␠of␠a␠large|␠dreams|.|␠bridge|.|1 1 1 1
3|␠sheet␠of␠paper,|␠dreams|␠the|␠was|␠of|3 3 1 1

### B8701 .␠bridge,␠of␠course,,␠of,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|␠bridge|,|␠of|1 1 1 1
2|␠made␠of␠a␠large|␠course|,|,|␠of|1 1 1 1
3|␠sheet␠of␠paper,|,|,|,|,|1 1 1 1

### B8702 .,␠which␠the␠students␠was␠was␠the␠first␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|,|␠which|␠the|3 2 2 3
2|␠made␠of␠a␠large|␠students|␠was|␠was|␠the|2 2 2 3
3|␠sheet␠of␠paper,|␠first|␠of|␠of|␠the|2 2 2 3

### C8701 .↵.␠were↵↵↵␠were↵↵↵␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|↵|.|␠were|1 1 1 1
2|␠made␠of␠a␠large|↵|↵|↵|␠were|4 1 1 1
3|␠sheet␠of␠paper,|↵|↵|↵|␠were|4 4 1 1

### C8702 ..␠the␠the␠bridge␠the␠is␠the␠bridge␠a␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|.|␠the|␠the|4 1 4 1
2|␠made␠of␠a␠large|␠bridge|␠the|␠is|␠the|4 1 1 1
3|␠sheet␠of␠paper,|␠bridge|␠a|␠the|␠the|4 1 1 1

### D8701 .␠the.␠the..␠the␠the.␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|␠the|.|␠the|3 3 3 3
2|␠made␠of␠a␠large|.|.|␠the|␠the|3 3 3 3
3|␠sheet␠of␠paper,|.|␠the|␠the|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|␠and|␠and|␠and|␠and|1 1 1 1
2|␠made␠of␠a␠large|␠and|␠and|␠and|␠and|1 1 1 1
3|␠sheet␠of␠paper,|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 .␠the.␠city.␠the␠was␠city.␠the␠the␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|␠the|.|␠city|1 1 1 1
2|␠made␠of␠a␠large|.|␠the|␠was|␠city|1 1 1 1
3|␠sheet␠of␠paper,|.|␠the|␠the|␠city|1 1 1 1

### E8702 .␠which.␠the.↵↵␠of␠the.↵↵␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠bridge␠was|.|␠which|.|␠the|3 3 1 1
2|␠made␠of␠a␠large|.|↵↵|␠of|␠the|3 3 1 1
3|␠sheet␠of␠paper,|.|↵↵|␠of|␠the|3 3 1 1

## 4 GUM_letter_marcie2-21 

输入 I'm supposed to go to the Winter Carnival this Sat. with Ed Davison, but 

原生 ␠I'm␠not␠sure␠if␠I␠can␠go.␠I'm␠not 

原文 ␠haven't␠seen␠or␠heard␠from␠him␠since␠Sunday␠when␠he␠walked

### A8701 ␠I␠I␠can␠I␠can␠I␠I␠I␠can␠have␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠I|␠can|␠I|2 2 2 2
2|␠if␠I␠can␠go|␠can|␠I|␠I|␠I|2 2 2 2
3|.␠I'm␠not|␠can|␠have|␠I|␠I|2 2 2 2

### A8702 ␠I␠me␠is␠the␠last␠to.␠of␠the␠me.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠me|␠is|␠the|3 3 1 1
2|␠if␠I␠can␠go|␠last|␠to|.|␠of|1 3 1 1
3|.␠I'm␠not|␠the|␠me|.|.|1 1 1 1

### B8701 ␠I␠is␠is␠is␠not␠is␠to.␠I␠is␠I. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠is|␠is|␠is|2 1 1 1
2|␠if␠I␠can␠go|␠not|␠is|␠to|.|1 1 1 1
3|.␠I'm␠not|␠I|␠is|␠I|.|4 1 1 1

### B8702 ␠I␠I␠I␠I␠can,␠I␠I␠I␠I␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠I|␠I|␠I|3 3 2 3
2|␠if␠I␠can␠go|␠can|,|␠I|␠I|2 3 2 3
3|.␠I'm␠not|␠I|␠I|␠I|␠I|2 3 2 3

### C8701 ␠I␠is␠is␠are␠not␠busy␠to␠on.␠day.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠is|␠is|␠are|4 4 4 1
2|␠if␠I␠can␠go|␠not|␠busy|␠to|␠on|4 4 4 4
3|.␠I'm␠not|.|␠day|.|.|4 4 4 4

### C8702 ␠I␠I␠I␠the␠day␠I␠I␠the␠day␠I␠I␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠I|␠I|␠the|4 1 1 1
2|␠if␠I␠can␠go|␠day|␠I|␠I|␠the|4 1 1 1
3|.␠I'm␠not|␠day|␠I|␠I|␠the|4 1 1 1

### D8701 ␠I␠a␠not␠the␠only...␠I␠to␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠a|␠not|␠the|3 3 3 3
2|␠if␠I␠can␠go|␠only|.|.|.|3 3 3 3
3|.␠I'm␠not|␠I|␠to|␠a|␠the|3 3 3 3

### D8702 ␠I␠I␠and␠to␠the␠me␠and,␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠I|␠and|␠to|1 1 1 1
2|␠if␠I␠can␠go|␠the|␠me|␠and|,|1 1 1 1
3|.␠I'm␠not|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠I␠I␠is␠is␠not␠to␠is␠is␠not␠to␠I␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠I|␠is|␠is|2 1 1 1
2|␠if␠I␠can␠go|␠not|␠to|␠is|␠is|1 1 1 1
3|.␠I'm␠not|␠not|␠to|␠I|␠it|1 1 1 1

### E8702 ␠I␠my␠of␠that.␠because␠of␠that.␠I␠of␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I'm␠not␠sure|␠I|␠my|␠of|␠that|3 3 1 1
2|␠if␠I␠can␠go|.|␠because|␠of|␠that|3 3 1 1
3|.␠I'm␠not|.|␠I|␠of|␠I|3 3 1 1

## 5 GUM_fiction_wedding-32 

输入 I got dressed, but my page was quicker than I was 

原生 ␠used␠to.␠I␠was␠wondering␠if␠there␠was␠a␠way␠to 

原文 ␠and␠ran␠out␠of␠the␠chamber␠to␠see␠what␠was␠what.

### A8701 ␠expecting...␠I␠I␠did↵↵A␠I␠was↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠expecting|.|.|.|2 1 2 1
2|␠was␠wondering␠if␠there|␠I|␠I|␠did|↵↵|2 2 2 1
3|␠was␠a␠way␠to|A|␠I|␠was|↵↵|3 2 2 1

### A8702 ␠expectingING␠said.↵↵What↵↵␠said↵↵is↵↵?↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠expecting|ING|␠said|.↵↵|3 3 1 1
2|␠was␠wondering␠if␠there|What|↵↵|␠said|↵↵|3 3 1 1
3|␠was␠a␠way␠to|is|↵↵|?↵↵|↵↵|3 3 1 1

### B8701 ␠able...␠.␠is␠I␠of␠the?↵↵?↵↵?↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠able|.|.|.|1 1 1 1
2|␠was␠wondering␠if␠there|␠.|␠is|␠I|␠of|3 1 1 1
3|␠was␠a␠way␠to|␠the|?↵↵|?↵↵|?↵↵|1 1 1 1

### B8702 ␠used.␠but了____↵␠was了↵↵␠was了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠used|.|␠but|了|2 3 2 3
2|␠was␠wondering␠if␠there|____|↵|␠was|了|1 3 1 3
3|␠was␠a␠way␠to|↵|↵|␠was|了|1 1 3 3

### C8701 ␠able␠expected.␠were␠you␠to␠a␠were␠you␠of␠a␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠able|␠expected|.|␠were|4 4 4 4
2|␠was␠wondering␠if␠there|␠you|␠to|␠a|␠were|4 4 4 4
3|␠was␠a␠way␠to|␠you|␠of|␠a|␠were|4 4 4 4

### C8702 ␠used..␠a␠page↵␠was␠a␠page↵␠page␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠used|.|.|␠a|4 1 1 1
2|␠was␠wondering␠if␠there|␠page|↵|␠was|␠a|1 1 1 1
3|␠was␠a␠way␠to|␠page|↵|␠page|␠a|4 1 1 1

### D8701 ....␠I␠was␠a␠the␠bathroom... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|.|.|.|.|3 3 3 3
2|␠was␠wondering␠if␠there|␠I|␠was|␠a|␠the|3 3 3 3
3|␠was␠a␠way␠to|␠bathroom|.|.|.|3 3 3 3

### D8702 ␠expecting␠to␠and␠to␠be␠to␠and␠to␠to␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠expecting|␠to|␠and|␠to|1 1 1 1
2|␠was␠wondering␠if␠there|␠be|␠to|␠and|␠to|1 1 1 1
3|␠was␠a␠way␠to|␠to|␠and|␠and|␠to|1 1 1 1

### E8701 ␠used␠to.↵↵.␠.␠what␠was句意␠was什么意思区别 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|␠used|␠to|.↵↵|.|1 1 1 1
2|␠was␠wondering␠if␠there|␠.|␠what|␠was|句|4 1 1 1
3|␠was␠a␠way␠to|意|␠was|什么意思|区别|1 1 1 1

### E8702 ..↵↵.␠that␠I␠my␠was␠it.↵↵.↵↵␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠used␠to.␠I|.|.↵↵|.|␠that|3 3 3 1
2|␠was␠wondering␠if␠there|␠I|␠my|␠was|␠it|3 3 1 1
3|␠was␠a␠way␠to|.↵↵|.↵↵|␠of|␠that|3 3 1 1

## 6 GUM_voyage_isfahan-17 

输入 Isfahan International Airport or Isfahan Shahid Beheshti ( 

原生 IHA)␠is␠a␠major␠international␠airport␠in␠Isfahan 

原文 IATA:␠IFN)␠was␠a␠military␠air␠base␠before

### A8701 also)))␠is␠is␠is␠is␠a␠the␠airport␠airport 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|also|)|)|)|1 1 1 1
2|␠a␠major␠international␠airport|␠is|␠is|␠is|␠is|2 2 2 2
3|␠in␠Isfahan|␠a|␠the|␠airport|␠airport|2 2 2 2

### A8702 Iran)))␠is␠is␠is␠is␠a␠to␠airport␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|Iran|)|)|)|4 1 1 1
2|␠a␠major␠international␠airport|␠is|␠is|␠is|␠is|1 3 1 1
3|␠in␠Isfahan|␠a|␠to|␠airport|␠of|1 1 1 1

### B8701 also␠Shah::␠"␠Shah-e␠Shahid))) 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|also|␠Shah|:|:|1 1 1 1
2|␠a␠major␠international␠airport|␠"|␠Shah|-e|␠Shah|1 1 1 1
3|␠in␠Isfahan|id|)|)|)|1 1 1 1

### B8702 I␠Is␠is␠is␠a␠is␠is␠the␠main␠airport␠airport␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|I|␠Is|␠is|␠is|1 3 3 3
2|␠a␠major␠international␠airport|␠a|␠is|␠is|␠the|3 3 3 3
3|␠in␠Isfahan|␠main|␠airport|␠airport|␠the|3 3 3 3

### C8701 also␠abbreviated简称)␠is简称␠is␠is␠the␠airport␠airport␠airport 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|also|␠abbreviated|简称|)|1 1 1 1
2|␠a␠major␠international␠airport|␠is|简称|␠is|␠is|4 1 1 1
3|␠in␠Isfahan|␠the|␠airport|␠airport|␠airport|4 1 1 1

### C8702 I简称简称)␠is简称是机场,是国机场 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|I|简称|简称|)|1 1 1 1
2|␠a␠major␠international␠airport|␠is|简称|是|机场|4 1 1 1
3|␠in␠Isfahan|,|是|国|机场|1 1 1 1

### D8701 also)))␠is␠the␠a␠the␠main␠airport␠airport␠airport 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|also|)|)|)|1 3 3 3
2|␠a␠major␠international␠airport|␠is|␠the|␠a|␠the|3 3 2 3
3|␠in␠Isfahan|␠main|␠airport|␠airport|␠airport|3 3 3 3

### D8702 I)))␠is␠is␠is␠is␠a␠airport␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|I|)|)|)|1 1 1 1
2|␠a␠major␠international␠airport|␠is|␠is|␠is|␠is|1 1 1 1
3|␠in␠Isfahan|␠a|␠airport|␠is|␠of|1 1 1 1

### E8701 also简称))␠is␠abbreviated␠is机场,␠the␠is机场 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|also|简称|)|)|1 1 1 1
2|␠a␠major␠international␠airport|␠is|␠abbreviated|␠is|机场|1 1 1 1
3|␠in␠Isfahan|,|␠the|␠is|机场|1 1 1 1

### E8702 I␠)␠Shah␠Shahid␠Shah␠airport␠is␠located␠the␠ofest 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|IHA)␠is|I|␠)|␠Shah|␠Shah|1 1 1 1
2|␠a␠major␠international␠airport|id|␠Shah|␠airport|␠is|1 1 1 1
3|␠in␠Isfahan|␠located|␠the|␠of|est|3 1 1 1

## 7 GUM_bio_fillmore-24 

输入 In language, such an event can be expressed in a variety of different ways, 

原生 ␠and␠the␠choice␠of␠which␠to␠use␠is␠often␠determined␠by␠the 

原文 ␠e.g.␠using␠the␠verb␠'to␠sell'␠or␠the

### A8701 ␠depending␠the␠the␠the␠speaker␠of␠of␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠depending|␠the|␠the|␠the|2 2 2 2
2|␠which␠to␠use␠is|␠speaker|␠of|␠of|␠of|2 1 2 2
3|␠often␠determined␠by␠the|␠the|␠of|␠of|␠of|2 2 2 2

### A8702 ␠dependingING␠what␠the␠speaker␠is␠is␠is␠tryingING␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠depending|ING|␠what|␠the|3 3 1 1
2|␠which␠to␠use␠is|␠speaker|␠is|␠is|␠is|3 3 1 1
3|␠often␠determined␠by␠the|␠trying|ING|␠is|␠of|3 3 1 3

### B8701 ␠and␠is␠being␠of␠the␠to,.␠The␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠and|␠is|␠being|␠of|4 1 1 1
2|␠which␠to␠use␠is|␠the|␠to|,|.|1 1 1 1
3|␠often␠determined␠by␠the|␠The|␠is|,|␠of|4 1 1 1

### B8702 ␠depending␠depending␠depending␠the␠context␠context␠how␠the␠speaker,␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠depending|␠depending|␠depending|␠the|3 2 2 3
2|␠which␠to␠use␠is|␠context|␠context|␠how|␠the|3 3 2 3
3|␠often␠determined␠by␠the|␠speaker|,|␠the|␠the|2 3 2 3

### C8701 ␠but␠depending,␠are␠the␠to,␠are,,,␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠but|␠depending|,|␠are|4 4 1 1
2|␠which␠to␠use␠is|␠the|␠to|,|␠are|4 4 4 4
3|␠often␠determined␠by␠the|,|,|,|␠are|4 1 4 1

### C8702 ␠and␠depending␠depending␠a␠particular␠the's␠the␠way␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠and|␠depending|␠depending|␠a|4 1 4 1
2|␠which␠to␠use␠is|␠particular|␠the|'s|␠the|4 1 1 1
3|␠often␠determined␠by␠the|␠way|␠the|␠the|␠the|4 1 1 1

### D8701 ␠and␠the␠a␠the␠most␠is␠a␠the␠the␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠and|␠the|␠a|␠the|3 3 3 3
2|␠which␠to␠use␠is|␠most|␠is|␠a|␠the|3 3 3 3
3|␠often␠determined␠by␠the|␠the|␠the|␠a|␠the|3 3 3 3

### D8702 ␠and␠the␠and␠of␠the␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠and|␠the|␠and|␠of|4 1 1 1
2|␠which␠to␠use␠is|␠the|␠and|␠and|␠and|1 1 1 1
3|␠often␠determined␠by␠the|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠depending␠depending␠depending␠versions␠of␠of␠of.␠The␠such␠is␠language 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠depending|␠depending|␠depending|␠versions|2 1 1 1
2|␠which␠to␠use␠is|␠of|␠of|␠of|.|1 1 1 1
3|␠often␠determined␠by␠the|␠The|␠such|␠is|␠language|1 1 1 1

### E8702 ␠depending␠different␠of␠the␠ways␠can␠of␠the␠event␠are␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠choice␠of|␠depending|␠different|␠of|␠the|3 3 3 3
2|␠which␠to␠use␠is|␠ways|␠can|␠of|␠the|3 3 3 3
3|␠often␠determined␠by␠the|␠event|␠are|␠of|␠the|3 3 3 3

## 8 GUM_podcast_addiction-14 

输入 Oh, but one of the things I forgot is one of 

原生 ␠the␠things␠that␠I␠really␠like␠about␠the␠book.␠It's 

原文 ␠the␠things␠is␠a␠negative␠impact␠on␠your␠health␠as␠well.

### A8701 ␠the␠the's␠that␠I's␠I␠is␠the␠I␠that, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠the|'s|␠that|2 2 2 1
2|␠really␠like␠about␠the|␠I|'s|␠I|␠is|2 1 2 1
3|␠book.␠It's|␠the|␠I|␠that|,|2 1 2 1

### A8702 ␠the␠to␠the␠the␠things␠function␠project␠of␠the␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠to|␠the|␠the|3 1 1 1
2|␠really␠like␠about␠the|␠things|␠function|␠project|␠of|3 3 1 1
3|␠book.␠It's|␠the|␠is|␠is|␠of|3 3 1 1

### B8701 ␠the␠the's.␠I␠is␠is␠is␠a␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠the|'s|.|2 1 1 1
2|␠really␠like␠about␠the|␠I|␠is|␠is|␠is|4 1 1 1
3|␠book.␠It's|␠a|␠is|,|.|1 1 1 1

### B8702 ␠my␠one␠things␠the␠most␠the␠is␠the␠thing␠that␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠my|␠one|␠things|␠the|2 2 2 3
2|␠really␠like␠about␠the|␠most|␠the|␠is|␠the|2 2 2 3
3|␠book.␠It's|␠thing|␠that|␠is|␠the|2 2 2 3

### C8701 ␠the␠my␠the␠that␠of␠that␠is␠are␠of␠that␠that␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠my|␠the|␠that|4 4 1 1
2|␠really␠like␠about␠the|␠of|␠that|␠is|␠are|4 4 1 1
3|␠book.␠It's|␠of|␠that|␠that|␠are|4 4 4 1

### C8702 ␠the␠the's␠the␠one␠the␠in␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠the|'s|␠the|4 1 1 1
2|␠really␠like␠about␠the|␠one|␠the|␠in|␠the|4 1 1 1
3|␠book.␠It's|␠the|␠the|␠the|␠the|4 1 1 1

### D8701 ␠the␠the␠the␠the␠things␠the␠that␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠the|␠the|␠the|3 3 3 3
2|␠really␠like␠about␠the|␠things|␠the|␠that|␠the|3 3 3 3
3|␠book.␠It's|␠the|␠the|␠the|␠the|3 3 3 3

### D8702 ␠the␠the␠and␠to␠be␠and␠and␠to␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠the|␠and|␠to|4 1 1 1
2|␠really␠like␠about␠the|␠be|␠and|␠and|␠to|1 1 1 1
3|␠book.␠It's|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠the␠the␠is␠the␠the␠the␠things␠things␠that␠that␠things␠things 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠the|␠is|␠the|2 1 1 1
2|␠really␠like␠about␠the|␠the|␠the|␠things|␠things|1 1 1 1
3|␠book.␠It's|␠that|␠that|␠things|␠things|1 1 1 1

### E8702 ␠the␠my␠of␠that.␠that␠of␠that.␠who␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠things␠that␠I|␠the|␠my|␠of|␠that|3 3 3 1
2|␠really␠like␠about␠the|.|␠that|␠of|␠that|3 3 3 3
3|␠book.␠It's|.|␠who|␠of|␠that|3 3 3 1

## 9 GUM_voyage_isfahan-5 

输入 An ancient town and capital of Persia from 1598 to 1 

原生 925.␠The␠town␠is␠located␠in␠the␠province␠of 

原文 722,␠it␠was␠long␠noted␠for␠its␠fine␠carpets

### A8701 9␠␠␠1␠the␠was␠␠the␠␠of␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|␠|␠|␠|2 1 2 2
2|␠The␠town␠is␠located|1|␠the|␠was|␠|2 2 2 2
3|␠in␠the␠province␠of|␠the|␠|␠of|␠|2 2 2 2

### A8702 9␠the␠is␠of␠what␠the␠which␠of␠ancient␠type␠type?↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|␠the|␠is|␠of|3 1 1 1
2|␠The␠town␠is␠located|␠what|␠the|␠which|␠of|1 1 1 1
3|␠in␠the␠province␠of|␠ancient|␠type|␠type|?↵↵|3 1 1 1

### B8701 99␠␠of␠the␠is␠the␠of␠the␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|9|␠|␠of|1 1 1 1
2|␠The␠town␠is␠located|␠the|␠is|␠the|␠of|4 1 1 1
3|␠in␠the␠province␠of|␠the|␠is|,|␠of|1 1 1 1

### B8702 9111␠was1␠was11111 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|1|1|1|1 2 3 3
2|␠The␠town␠is␠located|␠was|1|␠was|1|3 3 1 3
3|␠in␠the␠province␠of|1|1|1|1|3 3 1 3

### C8701 90␠was␠were␠in␠of␠by␠were␠of␠of␠of␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|0|␠was|␠were|4 1 1 1
2|␠The␠town␠is␠located|␠in|␠of|␠by|␠were|4 1 1 1
3|␠in␠the␠province␠of|␠of|␠of|␠of|␠were|4 1 1 1

### C8702 99␠␠the␠city␠␠is␠the␠capital␠␠city␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|9|␠|␠the|4 1 1 1
2|␠The␠town␠is␠located|␠city|␠|␠is|␠the|4 1 1 1
3|␠in␠the␠province␠of|␠capital|␠|␠city|␠of|4 1 1 1

### D8701 9␠was.␠the␠city␠of..____... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|␠was|.|␠the|3 3 3 3
2|␠The␠town␠is␠located|␠city|␠of|.|.|3 3 3 3
3|␠in␠the␠province␠of|____|.|.|.|3 3 3 3

### D8702 9␠of␠and␠and␠is␠is␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|␠of|␠and|␠and|1 1 1 1
2|␠The␠town␠is␠located|␠is|␠is|␠and|␠and|1 1 1 1
3|␠in␠the␠province␠of|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 9␠␠␠is␠the␠the␠of␠city␠of␠the␠of␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|␠|␠|␠is|1 1 1 1
2|␠The␠town␠is␠located|␠the|␠the|␠of|␠city|1 1 1 1
3|␠in␠the␠province␠of|␠of|␠the|␠of|␠city|1 1 1 1

### E8702 9␠of␠was10␠of␠of␠the␠world␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|925.|9|␠of|␠was|1|3 3 3 3
2|␠The␠town␠is␠located|0|␠of|␠of|␠the|3 3 1 1
3|␠in␠the␠province␠of|␠world|␠of|␠of|␠the|3 3 3 3

## 10 GUM_essay_distraction-22 

输入 The secret is to do it every day, weekends included, to keep the momentum going 

原生 .␠I␠have␠a␠few␠tips␠for␠you␠to␠help␠you␠get 

原文 ,␠and␠to␠allow␠your␠thoughts␠to␠wander␠to␠your␠next␠day

### A8701 .↵␠and↵And↵␠to␠to␠keep␠keep␠to␠keep 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|↵|␠and|↵|2 2 2 2
2|␠few␠tips␠for␠you|And|↵|␠to|␠to|3 1 2 2
3|␠to␠help␠you␠get|␠keep|␠keep|␠to|␠keep|2 2 2 2

### A8702 .↵↵␠to!↵↵↵↵to↵↵␠is↵↵to␠to's↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.↵↵|␠to|!↵↵|↵↵|1 1 1 1
2|␠few␠tips␠for␠you|to|↵↵|␠is|↵↵|3 3 1 1
3|␠to␠help␠you␠get|to|␠to|'s|↵↵|3 3 1 1

### B8701 .␠and..␠The␠is␠the␠of␠the␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|␠and|.|.|1 1 1 1
2|␠few␠tips␠for␠you|␠The|␠is|␠the|␠of|4 1 1 1
3|␠to␠help␠you␠get|␠the|␠to|␠to|␠of|1 1 1 1

### B8702 .,␠means␠to␠do,␠means␠to␠do␠to␠means␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|,|␠means|␠to|2 2 2 3
2|␠few␠tips␠for␠you|␠do|,|␠means|␠to|2 2 2 3
3|␠to␠help␠you␠get|␠do|␠to|␠means|␠to|2 2 2 3

### C8701 ...␠are␠you␠you␠a␠are␠you␠you␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|.|.|␠are|4 4 1 1
2|␠few␠tips␠for␠you|␠you|␠you|␠a|␠are|4 4 1 4
3|␠to␠help␠you␠get|␠you|␠you|␠a|␠are|4 4 4 4

### C8702 ...␠the␠secret␠answer␠to␠is␠to␠to␠to␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|.|.|␠the|4 4 4 1
2|␠few␠tips␠for␠you|␠secret|␠answer|␠to|␠is|4 1 1 1
3|␠to␠help␠you␠get|␠to|␠to|␠to|␠a|4 1 1 1

### D8701 ..␠a␠the␠secret␠to␠to␠the␠success␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|.|␠a|␠the|3 3 3 3
2|␠few␠tips␠for␠you|␠secret|␠to|␠to|␠the|3 3 3 3
3|␠to␠help␠you␠get|␠success|␠to|␠to|␠to|3 3 3 3

### D8702 ␠and␠to␠and␠to␠keep␠to␠and␠to␠keep␠to␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|␠and|␠to|␠and|␠to|1 1 1 1
2|␠few␠tips␠for␠you|␠keep|␠to|␠and|␠to|1 1 1 1
3|␠to␠help␠you␠get|␠keep|␠to|␠and|␠to|1 1 1 1

### E8701 .␠to␠to␠to␠to␠to␠to␠to␠to␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|␠to|␠to|␠to|2 1 1 1
2|␠few␠tips␠for␠you|␠to|␠to|␠to|␠to|1 1 1 1
3|␠to␠help␠you␠get|␠to|␠to|␠to|␠to|1 1 1 1

### E8702 .␠forward␠of.␠to↵↵␠of␠the.↵↵␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠have␠a|.|␠forward|␠of|.|3 3 3 1
2|␠few␠tips␠for␠you|␠to|↵↵|␠of|␠the|3 3 3 1
3|␠to␠help␠you␠get|.|↵↵|␠of|␠to|3 3 3 1

## 11 GUM_news_election-42 

输入 Pro-Beijing DAB's Starry Lee and Holden Chow were successfully elected in this constituency, while pro-Beijing 

原生 ␠DAB's␠Wang␠Hong␠and␠Liang␠Hong␠were␠unsuccessful.↵ 

原文 ␠veteran␠politician␠Wong␠Kwok-hing␠of␠FTU␠was␠defeated

### A8701 ␠D␠candidate␠candidate␠candidate␠Wang␠Li␠was␠was␠unsuccessful␠elected␠elected␠failed 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|␠candidate|␠candidate|␠candidate|2 2 2 2
2|␠Hong␠and␠Liang|␠Wang|␠Li|␠was|␠was|2 2 2 2
3|␠Hong␠were␠unsuccessful.↵|␠unsuccessful|␠elected|␠elected|␠failed|2 2 2 2

### A8702 ␠Democratic's␠was␠Wang␠Hong␠and␠and␠of␠Chen␠were␠were␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠Democratic|'s|␠was|␠Wang|1 1 1 1
2|␠Hong␠and␠Liang|␠Hong|␠and|␠and|␠of|1 1 1 1
3|␠Hong␠were␠unsuccessful.↵|␠Chen|␠were|␠were|␠was|1 1 1 1

### B8701 ␠D␠Li␠was␠Lee's's's␠of␠this.↵.↵. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|␠Li|␠was|␠Lee|2 1 1 1
2|␠Hong␠and␠Liang|'s|'s|'s|␠of|1 1 1 1
3|␠Hong␠were␠unsuccessful.↵|␠this|.↵|.↵|.|1 1 1 1

### B8702 ␠Democratic0␠candidate␠and␠former␠␠candidate␠was␠elected␠elected␠elected␠elected 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠Democratic|0|␠candidate|␠and|3 2 2 3
2|␠Hong␠and␠Liang|␠former|␠|␠candidate|␠was|2 2 2 3
3|␠Hong␠were␠unsuccessful.↵|␠elected|␠elected|␠elected|␠elected|3 3 3 3

### C8701 ␠D␠candidate␠Chen␠were␠unsuccessful␠unsuccessful␠in␠in␠this␠this␠the␠election 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|␠candidate|␠Chen|␠were|3 1 1 1
2|␠Hong␠and␠Liang|␠unsuccessful|␠unsuccessful|␠in|␠in|4 1 1 1
3|␠Hong␠were␠unsuccessful.↵|␠this|␠this|␠the|␠election|4 1 1 1

### C8702 ␠D␠D␠Li␠Liang␠and␠was␠was␠elected␠elected␠elected␠elected 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|␠D|␠Li|␠Li|4 1 1 1
2|␠Hong␠and␠Liang|ang|␠and|␠was|␠was|1 1 1 1
3|␠Hong␠were␠unsuccessful.↵|␠elected|␠elected|␠elected|␠elected|4 1 1 1

### D8701 ␠Du␠elected␠was␠unsuccessful␠unsuccessful..␠Can.␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|u|␠elected|␠was|3 3 3 3
2|␠Hong␠and␠Liang|␠unsuccessful|␠unsuccessful|.|.|3 3 3 3
3|␠Hong␠were␠unsuccessful.↵|␠Can|.|␠a|␠the|3 3 3 3

### D8702 ␠D␠candidate␠Liu␠Li␠and␠in␠and␠in␠were␠constitu␠constitu␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|␠candidate|␠Liu|␠Li|1 1 1 1
2|␠Hong␠and␠Liang|␠and|␠in|␠and|␠in|1 1 1 1
3|␠Hong␠were␠unsuccessful.↵|␠were|␠constitu|␠constitu|␠were|1 1 1 1

### E8701 ␠Dout␠was␠candidate␠in␠in␠was␠party.↵.↵␠constituency␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|out|␠was|␠candidate|2 1 1 1
2|␠Hong␠and␠Liang|␠in|␠in|␠was|␠party|1 1 1 1
3|␠Hong␠were␠unsuccessful.↵|.↵|.↵|␠constituency|␠party|1 1 1 1

### E8702 ␠D␠were␠of␠Liang␠and␠and␠and.␠were␠of␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠DAB's␠Wang|␠D|␠were|␠of|␠Li|1 1 1 1
2|␠Hong␠and␠Liang|ang|␠and|␠and|␠and|1 1 1 1
3|␠Hong␠were␠unsuccessful.↵|.|␠were|␠of|␠were|1 1 1 1

## 12 GUM_whow_parachute-38 

输入 Some humans who have, for various reasons, become aware of their impending death, develop psychological 

原生 ␠symptoms␠of␠grief.␠These␠symptoms␠can␠include␠feelings␠of␠sadness, 

原文 ␠coping␠strategies␠to␠deal␠with␠this;␠for␠instance,␠the␠Kub

### A8701 ␠and␠responses␠disorders␠and␠are␠become␠become␠the␠"␠known␠known. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|␠responses|␠disorders|␠and|2 2 2 2
2|␠These␠symptoms␠can␠include|␠are|␠become|␠become|␠the|2 2 2 2
3|␠feelings␠of␠sadness,|␠"|␠known|␠known|.|2 2 2 2

### A8702 ␠symptoms.␠syndrome.␠What␠the␠is␠the␠psychological␠of␠syndrome␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠symptoms|.|␠syndrome|.|3 3 1 1
2|␠These␠symptoms␠can␠include|␠What|␠the|␠is|␠the|3 3 1 1
3|␠feelings␠of␠sadness,|␠psychological|␠of|␠syndrome|␠of|3 3 1 1

### B8701 ␠and␠responses,.␠The␠is␠the␠of␠the␠is␠to. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|␠responses|,|.|1 1 1 1
2|␠These␠symptoms␠can␠include|␠The|␠is|␠the|␠of|4 1 1 1
3|␠feelings␠of␠sadness,|␠the|␠is|␠to|.|4 1 1 1

### B8702 ␠symptoms,␠they␠and␠behaviors,␠are␠the␠victims____␠they␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠symptoms|,|␠they|␠and|1 2 2 1
2|␠These␠symptoms␠can␠include|␠behaviors|,|␠are|␠the|4 2 2 3
3|␠feelings␠of␠sadness,|␠victims|____|␠they|␠to|2 2 2 1

### C8701 ␠and␠of.␠that␠can␠may␠the␠are␠of␠of␠to␠or 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|␠of|.|␠that|4 4 1 4
2|␠These␠symptoms␠can␠include|␠can|␠may|␠the|␠are|4 4 1 1
3|␠feelings␠of␠sadness,|␠of|␠of|␠to|␠or|4 4 4 1

### C8702 ␠symptoms␠problems,␠a..␠may␠the␠psychological␠cause␠develop␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠symptoms|␠problems|,|␠a|4 1 1 1
2|␠These␠symptoms␠can␠include|.|.|␠may|␠the|4 1 1 1
3|␠feelings␠of␠sadness,|␠psychological|␠cause|␠develop|␠a|4 1 1 1

### D8701 ␠and...␠.␠the.␠the..␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|.|.|.|2 3 3 3
2|␠These␠symptoms␠can␠include|␠.|␠the|.|␠the|3 3 3 3
3|␠feelings␠of␠sadness,|.|.|␠a|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|␠and|␠and|␠and|4 1 1 1
2|␠These␠symptoms␠can␠include|␠and|␠and|␠and|␠and|1 1 1 1
3|␠feelings␠of␠sadness,|␠and|␠and|␠and|␠to|1 1 1 1

### E8701 ␠anders␠death␠beliefs.␠that␠death␠beliefs␠areers␠death␠beliefs 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|ers|␠death|␠beliefs|2 1 1 1
2|␠These␠symptoms␠can␠include|.|␠that|␠death|␠beliefs|1 1 1 1
3|␠feelings␠of␠sadness,|␠are|ers|␠death|␠beliefs|1 1 1 1

### E8702 ␠and␠or␠of␠that␠of␠who␠of␠they.␠themselves␠of␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠symptoms␠of␠grief.|␠and|␠or|␠of|␠that|4 3 3 3
2|␠These␠symptoms␠can␠include|␠of|␠who|␠of|␠they|3 3 3 3
3|␠feelings␠of␠sadness,|.|␠themselves|␠of|␠they|3 3 3 3

## 13 GUM_whow_parachute-15 

输入 It is likely that the shock will dislocate or break both your 

原生 ␠ribs,␠but␠the␠pain␠will␠be␠localized␠and␠will␠be␠felt 

原文 ␠arms;␠nevertheless␠this␠is␠a␠small␠price␠to␠pay␠for␠your

### A8701 ␠ribs␠and's␠and␠you␠you␠will.␠You␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|'s|␠and|2 1 2 2
2|␠pain␠will␠be␠localized|␠you|␠you|␠will|.|2 2 2 2
3|␠and␠will␠be␠felt|␠You|␠you|␠you|␠you|2 2 2 2

### A8702 ␠ribs␠and␠and␠and␠your␠your's.↵↵Does␠is␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|1 1 1 1
2|␠pain␠will␠be␠localized|␠your|␠your|'s|.↵↵|3 1 1 1
3|␠and␠will␠be␠felt|Does|␠is|␠is|␠the|3 3 1 1

### B8701 ␠ribs␠and␠and␠and␠your␠will,␠of␠which.,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|1 1 1 1
2|␠pain␠will␠be␠localized|␠your|␠will|,|␠of|1 1 1 1
3|␠and␠will␠be␠felt|␠which|.|,|.|1 1 1 1

### B8702 ␠ribs␠and␠your␠and␠your,␠will␠will␠be␠be␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠your|␠and|2 1 2 3
2|␠pain␠will␠be␠localized|␠your|,|␠will|␠will|2 2 2 3
3|␠and␠will␠be␠felt|␠be|␠be|␠you|␠you|2 2 2 3

### C8701 ␠ribs␠and␠and␠and␠of␠your␠the␠are␠of␠probably.␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|4 1 1 1
2|␠pain␠will␠be␠localized|␠of|␠your|␠the|␠are|4 4 4 4
3|␠and␠will␠be␠felt|␠of|␠probably|.|␠are|4 4 4 1

### C8702 ␠ribs␠and␠and␠and␠your␠and␠you␠the␠and␠and␠will␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|4 1 1 1
2|␠pain␠will␠be␠localized|␠your|␠and|␠you|␠the|4 1 1 1
3|␠and␠will␠be␠felt|␠and|␠and|␠will|␠will|4 1 1 1

### D8701 ␠ribs␠and␠and␠and␠your␠the.␠the.... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|3 3 2 3
2|␠pain␠will␠be␠localized|␠your|␠the|.|␠the|3 3 3 3
3|␠and␠will␠be␠felt|.|.|.|.|3 3 3 3

### D8702 ␠ribs␠and␠and␠and␠and␠in␠and␠to␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|1 1 1 1
2|␠pain␠will␠be␠localized|␠and|␠in|␠and|␠to|1 1 1 1
3|␠and␠will␠be␠felt|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠ribsers␠and␠bones.␠your␠bones␠bones␠willers␠bones␠bones 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|ers|␠and|␠bones|2 1 1 1
2|␠pain␠will␠be␠localized|.|␠your|␠bones|␠bones|1 1 1 1
3|␠and␠will␠be␠felt|␠will|ers|␠bones|␠bones|1 1 1 1

### E8702 ␠ribs␠and␠and␠and␠your␠bones␠of␠the␠spine↵↵␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ribs,␠but␠the|␠ribs|␠and|␠and|␠and|3 3 3 1
2|␠pain␠will␠be␠localized|␠your|␠bones|␠of|␠the|3 3 3 3
3|␠and␠will␠be␠felt|␠spine|↵↵|␠of|␠that|3 3 3 3

## 14 GUM_bio_fillmore-36 

输入 Fillmore served as President of the Linguistic Society of America in 1991 and was 

原生 ␠a␠member␠of␠the␠American␠Academy␠of␠Arts␠and␠Sciences.␠He 

原文 ␠awarded␠an␠honorary␠doctorate␠from␠the␠University␠of␠Chicago␠in␠

### A8701 ␠a␠a␠appointed␠the␠first␠of␠the␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠a|␠a|␠appointed|␠the|2 2 2 2
2|␠American␠Academy␠of␠Arts|␠first|␠of|␠the|␠of|2 2 2 2
3|␠and␠Sciences.␠He|␠the|␠of|␠of|␠of|2 2 2 2

### A8702 ␠the␠to's␠of␠the␠in␠in␠in␠␠␠in␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠the|␠to|'s|␠of|1 1 1 1
2|␠American␠Academy␠of␠Arts|␠the|␠in|␠in|␠in|1 1 1 1
3|␠and␠Sciences.␠He|␠|␠|␠in|␠of|3 1 1 1

### B8701 ␠the␠president␠the␠of␠the␠in␠in␠of␠the␠in␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠the|␠president|␠the|␠of|2 1 1 1
2|␠American␠Academy␠of␠Arts|␠the|␠in|␠in|␠of|4 1 1 1
3|␠and␠Sciences.␠He|␠the|␠in|␠in|␠in|2 1 1 1

### B8702 ␠elected␠elected1␠the␠American1␠American1␠Academy␠in11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠elected|␠elected|1|␠the|3 3 2 3
2|␠American␠Academy␠of␠Arts|␠American|1|␠American|1|2 3 2 3
3|␠and␠Sciences.␠He|␠Academy|␠in|1|1|2 3 3 3

### C8701 ␠the␠president␠the␠on␠the␠the␠of␠in␠␠the␠the␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠the|␠president|␠the|␠on|3 1 1 1
2|␠American␠Academy␠of␠Arts|␠the|␠the|␠of|␠in|4 1 1 1
3|␠and␠Sciences.␠He|␠|␠the|␠the|␠in|4 1 1 1

### C8702 ␠a␠the␠President␠the␠American␠American␠of␠the␠Lingu␠in␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠a|␠the|␠President|␠the|4 1 1 1
2|␠American␠Academy␠of␠Arts|␠American|␠American|␠of|␠the|4 1 4 1
3|␠and␠Sciences.␠He|␠Lingu|␠in|␠in|␠in|4 1 1 1

### D8701 ␠the␠President␠in␠the␠American␠year␠in␠Society␠of␠in␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠the|␠President|␠in|␠the|3 3 3 3
2|␠American␠Academy␠of␠Arts|␠American|␠year|␠in|␠Society|3 3 3 3
3|␠and␠Sciences.␠He|␠of|␠in|␠in|␠in|3 3 3 3

### D8702 ␠a␠the␠and␠of␠the␠and␠and␠of␠the␠in␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠a|␠the|␠and|␠of|1 1 1 1
2|␠American␠Academy␠of␠Arts|␠the|␠and|␠and|␠of|1 1 1 1
3|␠and␠Sciences.␠He|␠the|␠in|␠and|␠of|1 1 1 1

### E8701 ␠the␠the␠President␠president␠of␠of␠of␠conference␠of␠the␠society␠lingu 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠the|␠the|␠President|␠president|2 1 1 1
2|␠American␠Academy␠of␠Arts|␠of|␠of|␠of|␠conference|1 1 1 1
3|␠and␠Sciences.␠He|␠of|␠the|␠society|␠lingu|1 1 1 1

### E8702 ␠the␠President␠of␠the␠American␠of␠of␠in␠␠␠of1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠member␠of␠the|␠the|␠President|␠of|␠the|1 1 1 1
2|␠American␠Academy␠of␠Arts|␠American|␠of|␠of|␠in|3 1 1 1
3|␠and␠Sciences.␠He|␠|␠|␠of|1|3 3 1 1

## 15 GUM_whow_parachute-2 

输入 While skydiving, it is possible (yet extremely unlikely) that both your primary 

原生 ␠and␠secondary␠parachutes␠will␠deploy␠simultaneously.␠This␠is␠because␠the 

原文 ␠and␠reserve␠parachutes␠will␠malfunction,␠leaving␠you␠with␠no␠method

### A8701 ␠and␠and␠and␠and␠and␠will␠will␠will␠be␠will␠be␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|2 1 2 1
2|␠will␠deploy␠simultaneously.|␠and|␠will|␠will|␠will|2 2 2 2
3|␠This␠is␠because␠the|␠be|␠will|␠be|␠be|2 2 2 2

### A8702 ␠parachute␠and␠and␠and␠backup␠parachute␠parachute␠parachute␠parachute␠will␠will␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠parachute|␠and|␠and|␠and|1 1 1 1
2|␠will␠deploy␠simultaneously.|␠backup|␠parachute|␠parachute|␠parachute|1 1 1 1
3|␠This␠is␠because␠the|␠parachute|␠will|␠will|␠will|1 3 1 1

### B8701 ␠and␠and␠and␠and␠and␠will␠will␠will␠be␠will␠will. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|1 1 1 1
2|␠will␠deploy␠simultaneously.|␠and|␠will|␠will|␠will|1 1 1 1
3|␠This␠is␠because␠the|␠be|␠will|␠will|.|1 1 1 1

### B8702 ␠parachute␠and␠and␠and␠secondary␠secondary␠parachute␠parachute␠will␠will␠will␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠parachute|␠and|␠and|␠and|2 1 2 3
2|␠will␠deploy␠simultaneously.|␠secondary|␠secondary|␠parachute|␠parachute|2 2 2 3
3|␠This␠is␠because␠the|␠will|␠will|␠will|␠will|1 2 2 3

### C8701 ␠and␠and␠and␠and␠and␠will␠will␠will␠be␠be␠a␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|4 1 1 1
2|␠will␠deploy␠simultaneously.|␠and|␠will|␠will|␠will|4 4 4 4
3|␠This␠is␠because␠the|␠be|␠be|␠a|␠will|4 4 4 4

### C8702 ␠and␠and␠and␠and␠and␠will␠will␠will␠be␠be␠will␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|4 1 1 1
2|␠will␠deploy␠simultaneously.|␠and|␠will|␠will|␠will|4 1 1 1
3|␠This␠is␠because␠the|␠be|␠be|␠will|␠a|4 1 1 1

### D8701 ␠and␠and␠and␠and␠and␠to␠in␠the␠sky... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|2 3 3 3
2|␠will␠deploy␠simultaneously.|␠and|␠to|␠in|␠the|3 3 3 3
3|␠This␠is␠because␠the|␠sky|.|.|.|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠to␠and␠to␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|1 1 1 1
2|␠will␠deploy␠simultaneously.|␠and|␠to|␠and|␠to|1 1 1 1
3|␠This␠is␠because␠the|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠and␠and␠and␠and␠will␠will␠will␠wings.ing␠will␠wings 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|2 1 1 1
2|␠will␠deploy␠simultaneously.|␠will|␠will|␠will|␠wings|1 1 1 1
3|␠This␠is␠because␠the|.|ing|␠will|␠wings|4 1 1 1

### E8702 ␠and␠and␠and␠and␠and␠will␠will␠will␠be␠themselves␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠secondary␠parachutes|␠and|␠and|␠and|␠and|1 3 3 3
2|␠will␠deploy␠simultaneously.|␠and|␠will|␠will|␠will|3 3 3 3
3|␠This␠is␠because␠the|␠be|␠themselves|␠of|␠the|3 3 3 3

## 16 GUM_vlog_covid-24 

输入 And so that prolonged period of time, we were probably in the car with each 

原生 ␠other,␠and␠we␠were␠talking␠about␠the␠weather,␠and␠we 

原文 ␠other␠for␠like␠40␠minutes␠because␠we␠drove␠one␠way

### A8701 ␠other␠of␠of␠and␠the,␠we,␠we␠we␠had, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠of|␠of|␠and|2 2 2 2
2|␠were␠talking␠about␠the|␠the|,|␠we|,|2 2 2 2
3|␠weather,␠and␠we|␠we|␠we|␠had|,|2 2 2 2

### A8702 ␠other␠of␠and␠of␠course␠of␠until␠of␠course␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠of|␠and|␠of|1 3 1 1
2|␠were␠talking␠about␠the|␠course|␠of|␠until|␠of|3 3 1 1
3|␠weather,␠and␠we|␠course|␠of|␠the|␠of|3 3 1 1

### B8701 ␠other␠of,␠of␠the,,␠of␠the␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠of|,|␠of|1 1 1 1
2|␠were␠talking␠about␠the|␠the|,|,|␠of|4 1 1 1
3|␠weather,␠and␠we|␠the|␠and|,|␠of|3 1 1 1

### B8702 ␠other,␠we␠the␠kids,␠we了，␠we␠we了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|,|␠we|␠the|2 2 2 3
2|␠were␠talking␠about␠the|␠kids|,|␠we|了|2 2 2 3
3|␠weather,␠and␠we|，|␠we|␠we|了|3 2 2 3

### C8701 ␠of␠other␠of␠on␠the␠day␠and␠were␠able␠that␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠of|␠other|␠of|␠on|4 4 4 1
2|␠were␠talking␠about␠the|␠the|␠day|␠and|␠were|4 4 4 1
3|␠weather,␠and␠we|␠able|␠that|␠the|␠were|4 4 4 4

### C8702 ␠other␠other␠in␠in␠the␠a␠we␠a␠a␠a␠we␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠other|␠in|␠in|4 1 1 1
2|␠were␠talking␠about␠the|␠the|␠a|␠we|␠a|4 1 1 1
3|␠weather,␠and␠we|␠a|␠a|␠we|␠a|4 1 1 1

### D8701 ␠other␠of,␠the␠car␠of,␠the␠car␠of,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠of|,|␠the|3 3 3 3
2|␠were␠talking␠about␠the|␠car|␠of|,|␠the|3 3 3 3
3|␠weather,␠and␠we|␠car|␠of|,|␠the|3 3 3 3

### D8702 ␠other␠and␠and␠and␠the␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠and|␠and|␠and|1 1 1 1
2|␠were␠talking␠about␠the|␠the|␠and|␠and|␠and|1 1 1 1
3|␠weather,␠and␠we|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠other␠of␠of␠of␠the␠the␠of␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠of|␠of|␠of|2 1 1 1
2|␠were␠talking␠about␠the|␠the|␠the|␠of|␠of|1 1 1 1
3|␠weather,␠and␠we|␠the|␠of|␠of|␠of|1 1 1 1

### E8702 ␠other␠other␠of␠that,␠time␠of␠that.␠was␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠other,␠and␠we|␠other|␠other|␠of|␠that|3 3 3 3
2|␠were␠talking␠about␠the|,|␠time|␠of|␠that|3 3 3 3
3|␠weather,␠and␠we|.|␠was|␠of|␠that|3 3 3 3

## 17 GUM_voyage_isfahan-61 

输入 In the sixth floor music room, deep circular niches are found 

原生 ,␠each␠with␠a␠diameter␠of␠1␠meter.␠The␠nich 

原文 ␠in␠the␠walls,␠having␠not␠only␠aesthetic␠value,␠but␠also

### A8701 ,,␠the␠the␠center,␠the,␠and,␠there, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|,|,|␠the|␠the|2 2 2 2
2|␠diameter␠of␠1|␠center|,|␠the|,|2 2 2 2
3|␠meter.␠The␠nich|␠and|,|␠there|,|2 2 2 2

### A8702 ␠around␠in␠to␠the␠walls␠the␠floor␠room␠are␠the␠has␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|␠around|␠in|␠to|␠the|3 1 1 1
2|␠diameter␠of␠1|␠walls|␠the|␠floor|␠room|3 1 1 1
3|␠meter.␠The␠nich|␠are|␠the|␠has|␠the|3 1 1 1

### B8701 ␠in␠the,.␠The␠is,␠of␠the␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|␠in|␠the|,|.|1 1 1 1
2|␠diameter␠of␠1|␠The|␠is|,|␠of|4 1 1 1
3|␠meter.␠The␠nich|␠the|␠is|␠is|␠of|1 1 1 1

### B8702 ␠at,␠where␠the␠nich␠␠are␠are␠arranged␠␠arranged␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|␠at|,|␠where|␠the|3 2 2 3
2|␠diameter␠of␠1|␠nich|␠|␠are|␠are|2 2 1 3
3|␠meter.␠The␠nich|␠arranged|␠|␠arranged|␠the|2 3 2 3

### C8701 ,.␠by␠are␠of␠filled␠the␠are␠of␠of␠of␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|,|.|␠by|␠are|4 4 1 4
2|␠diameter␠of␠1|␠of|␠filled|␠the|␠are|4 4 1 1
3|␠meter.␠The␠nich|␠of|␠of|␠of|␠are|4 4 1 1

### C8702 ␠in..␠the␠answer␠answer↵␠the␠question␠answer␠music␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|␠in|.|.|␠the|4 4 4 1
2|␠diameter␠of␠1|␠answer|␠answer|↵|␠the|4 1 1 1
3|␠meter.␠The␠nich|␠question|␠answer|␠music|␠the|4 1 1 1

### D8701 .␠the.␠the␠nich␠nich␠the␠the␠nich..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|.|␠the|.|␠the|3 3 3 3
2|␠diameter␠of␠1|␠nich|␠nich|␠the|␠the|2 3 3 3
3|␠meter.␠The␠nich|␠nich|.|.|␠the|3 3 3 3

### D8702 ␠in␠in␠and␠to␠the␠to␠and␠to␠the␠to␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|␠in|␠in|␠and|␠to|1 1 1 1
2|␠diameter␠of␠1|␠the|␠to|␠and|␠to|1 1 1 1
3|␠meter.␠The␠nich|␠the|␠to|␠and|␠of|1 1 1 1

### E8701 ␠at␠toed␠to.␠to␠to␠corners.␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|␠at|␠to|ed|␠to|2 1 1 1
2|␠diameter␠of␠1|.|␠to|␠to|␠corners|1 1 1 1
3|␠meter.␠The␠nich|.|␠to|␠to|␠to|1 1 1 1

### E8702 .␠in␠of␠the␠nich␠are␠are␠the␠same␠of␠of␠music 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠each␠with␠a|.|␠in|␠of|␠the|3 3 3 1
2|␠diameter␠of␠1|␠nich|␠are|␠are|␠the|3 3 3 1
3|␠meter.␠The␠nich|␠same|␠of|␠of|␠music|3 3 1 1

## 18 GUM_whow_parachute-28 

输入 If you do not have any religious beliefs, or are for another 

原生 ␠religion,␠what␠is␠your␠favorite␠religion?␠What␠is␠your␠favorite 

原文 ␠reason␠unwilling␠to␠appeal␠to␠your␠patron␠deity,␠skip␠this␠step

### A8701 ␠religion␠religion␠than␠religion,,␠you␠is␠not␠a␠you␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠religion|␠than|␠religion|2 2 2 2
2|␠your␠favorite␠religion?|,|,|␠you|␠is|2 2 2 2
3|␠What␠is␠your␠favorite|␠not|␠a|␠you|␠a|2 2 2 2

### A8702 ␠religion␠religious␠or,␠what␠your␠what␠the␠is␠is␠is␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠religious|␠or|,|3 3 1 1
2|␠your␠favorite␠religion?|␠what|␠your|␠what|␠the|3 3 1 1
3|␠What␠is␠your␠favorite|␠is|␠is|␠is|␠is|3 3 1 1

### B8701 ␠religion␠religion,,␠what␠is␠is,␠what␠is?↵↵, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠religion|,|,|1 1 1 1
2|␠your␠favorite␠religion?|␠what|␠is|␠is|,|3 1 1 1
3|␠What␠is␠your␠favorite|␠what|␠is|?↵↵|,|3 1 1 1

### B8702 ␠religion,␠you␠you␠can␠be␠you␠the␠same␠(␠you␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|,|␠you|␠you|2 2 2 3
2|␠your␠favorite␠religion?|␠can|␠be|␠you|␠the|2 2 2 1
3|␠What␠is␠your␠favorite|␠same|␠(|␠you|␠the|2 2 1 1

### C8701 ␠religion␠reason,,␠can␠what␠a␠are␠the␠a␠a? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠reason|,|,|4 4 1 1
2|␠your␠favorite␠religion?|␠can|␠what|␠a|␠are|4 4 1 1
3|␠What␠is␠your␠favorite|␠the|␠a|␠a|?|4 4 4 4

### C8702 ␠religion,,␠than␠you␠you␠you␠the␠religion␠the␠you␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|,|,|␠than|4 1 1 1
2|␠your␠favorite␠religion?|␠you|␠you|␠you|␠the|4 1 1 1
3|␠What␠is␠your␠favorite|␠religion|␠the|␠you|␠a|4 1 1 1

### D8701 ␠religion␠religion,,␠can␠what␠a␠the␠religion␠the?␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠religion|,|,|3 3 3 3
2|␠your␠favorite␠religion?|␠can|␠what|␠a|␠the|3 3 3 3
3|␠What␠is␠your␠favorite|␠religion|␠the|?|␠the|3 3 3 3

### D8702 ␠religion␠beliefs␠and,␠what␠you,␠to␠what␠your␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠beliefs|␠and|,|1 1 1 1
2|␠your␠favorite␠religion?|␠what|␠you|,|␠to|1 1 1 1
3|␠What␠is␠your␠favorite|␠what|␠your|␠and|␠to|1 1 1 1

### E8701 ␠religion␠reasons␠religion␠religion␠is␠your␠is␠religion␠religion␠the␠is␠religion 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠reasons|␠religion|␠religion|1 1 1 1
2|␠your␠favorite␠religion?|␠is|␠your|␠is|␠religion|1 1 1 1
3|␠What␠is␠your␠favorite|␠religion|␠the|␠is|␠religion|1 1 1 1

### E8702 ␠religion␠reason␠than␠than,␠religion␠of␠you,␠yourself␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠religion,␠what␠is|␠religion|␠reason|␠than|␠than|3 3 3 3
2|␠your␠favorite␠religion?|,|␠religion|␠of|␠you|3 3 3 3
3|␠What␠is␠your␠favorite|,|␠yourself|␠of|␠that|3 3 3 1

## 19 GUM_bio_fillmore-33 

输入 Over time, construction grammar developed into a research area of its own, 

原生 ␠with␠a␠focus␠on␠the␠study␠of␠the␠grammatical␠structure␠of 

原文 ␠and␠a␠number␠of␠variants␠have␠been␠proposed␠over␠the␠years␠by

### A8701 ␠with␠becoming␠became␠the␠study␠of␠of␠of␠the␠the␠grammar␠grammar 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠becoming|␠became|␠the|2 2 2 2
2|␠the␠study␠of␠the|␠study|␠of|␠of|␠of|2 2 2 2
3|␠grammatical␠structure␠of|␠the|␠the|␠grammar|␠grammar|2 2 2 2

### A8702 ␠withing␠and␠the␠field␠of␠project.␠The␠is␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|ing|␠and|␠the|3 3 1 1
2|␠the␠study␠of␠the|␠field|␠of|␠project|.|3 3 1 1
3|␠grammatical␠structure␠of|␠The|␠is|␠is|␠the|3 3 1 1

### B8701 ␠with␠called␠the␠of␠the.␠grammar.␠The␠is␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠called|␠the|␠of|1 1 1 1
2|␠the␠study␠of␠the|␠the|.|␠grammar|.|4 1 1 1
3|␠grammatical␠structure␠of|␠The|␠is|␠the|␠of|4 1 1 1

### B8702 ␠with␠with␠it␠the␠development␠development␠development␠and␠development,␠development␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠with|␠it|␠the|2 2 2 3
2|␠the␠study␠of␠the|␠development|␠development|␠development|␠and|3 3 2 3
3|␠grammatical␠structure␠of|␠development|,|␠development|␠and|3 3 3 3

### C8701 ␠with␠with␠the␠were␠the␠a␠of␠were␠of␠of.␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠with|␠the|␠were|4 4 1 1
2|␠the␠study␠of␠the|␠the|␠a|␠of|␠were|4 4 1 1
3|␠grammatical␠structure␠of|␠of|␠of|.|␠were|4 4 1 1

### C8702 ␠with␠with␠the␠the␠development␠development␠the␠a␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠with|␠the|␠the|4 1 4 1
2|␠the␠study␠of␠the|␠development|␠development|␠the|␠a|4 1 1 1
3|␠grammatical␠structure␠of|␠the|␠the|␠the|␠the|4 1 1 1

### D8701 ␠with␠the␠the␠thes␠of␠a␠thes␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠the|␠the|␠the|3 3 3 3
2|␠the␠study␠of␠the|s|␠of|␠a|␠the|3 3 3 3
3|␠grammatical␠structure␠of|s|␠the|␠a|␠the|3 3 3 3

### D8702 ␠and␠the␠and␠to␠have␠and␠and␠of␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠and|␠the|␠and|␠to|4 1 1 1
2|␠the␠study␠of␠the|␠have|␠and|␠and|␠of|1 1 1 1
3|␠grammatical␠structure␠of|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠with␠with␠by␠research␠anders␠of␠research␠onersers␠research 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠with|␠by|␠research|2 1 1 1
2|␠the␠study␠of␠the|␠and|ers|␠of|␠research|1 1 1 1
3|␠grammatical␠structure␠of|␠on|ers|ers|␠research|1 1 1 1

### E8702 ␠with␠which␠of␠that␠of␠fields␠of␠the␠study␠earliest␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠with␠a␠focus␠on|␠with|␠which|␠of|␠that|3 3 3 3
2|␠the␠study␠of␠the|␠of|␠fields|␠of|␠the|3 3 3 3
3|␠grammatical␠structure␠of|␠study|␠earliest|␠of|␠the|3 3 3 3

## 20 GUM_academic_mutation-9 

输入 Mutation-based testing [1] is a test technique that involves 

原生 ␠using␠a␠set␠of␠test␠cases␠to␠identify␠bugs␠in␠a␠program 

原文 ␠artificially␠introducing␠errors␠into␠a␠System␠Under␠Test␠(SUT).

### A8701 ␠using␠the␠the␠testing␠of␠of␠of␠of␠the␠a␠to␠testing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠using|␠the|␠the|␠testing|2 1 2 1
2|␠test␠cases␠to␠identify|␠of|␠of|␠of|␠of|1 1 2 2
3|␠bugs␠in␠a␠program|␠the|␠a|␠to|␠testing|2 2 2 2

### A8702 ␠testing␠the␠to␠the␠extent␠of␠model␠of␠the␠to␠and␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠testing|␠the|␠to|␠the|3 3 1 1
2|␠test␠cases␠to␠identify|␠extent|␠of|␠model|␠of|3 3 1 1
3|␠bugs␠in␠a␠program|␠the|␠to|␠and|␠the|3 3 1 1

### B8701 ␠the␠testing-based␠analysis␠of␠of␠of␠of␠the␠of.␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠the|␠testing|-based|␠analysis|4 1 1 1
2|␠test␠cases␠to␠identify|␠of|␠of|␠of|␠of|1 1 1 1
3|␠bugs␠in␠a␠program|␠the|␠of|.|␠of|1 1 1 1

### B8702 ␠testing␠testing␠testing␠the␠correctness␠of␠testing␠the␠testing␠testing␠testing␠testing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠testing|␠testing|␠testing|␠the|3 3 2 3
2|␠test␠cases␠to␠identify|␠correctness|␠of|␠testing|␠the|2 2 2 3
3|␠bugs␠in␠a␠program|␠testing|␠testing|␠testing|␠testing|2 2 2 3

### C8701 ␠the␠a␠a␠are␠of␠a␠a␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠the|␠a|␠a|␠are|4 4 4 1
2|␠test␠cases␠to␠identify|␠of|␠a|␠a|␠are|4 4 4 1
3|␠bugs␠in␠a␠program|␠of|␠of|␠a|␠are|4 4 4 1

### C8702 ␠the␠a␠testing␠a␠system␠a␠a␠a␠set␠system␠test␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠the|␠a|␠testing|␠a|4 1 1 1
2|␠test␠cases␠to␠identify|␠system|␠a|␠a|␠a|4 1 1 1
3|␠bugs␠in␠a␠program|␠set|␠system|␠test|␠a|4 1 1 1

### D8701 ␠the␠testingized␠the␠test␠of.␠the␠test..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠the|␠testing|ized|␠the|3 3 3 3
2|␠test␠cases␠to␠identify|␠test|␠of|.|␠the|3 3 3 3
3|␠bugs␠in␠a␠program|␠test|.|.|␠the|3 3 3 3

### D8702 ␠testing␠a␠and␠to␠find␠and␠and␠and␠and␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠testing|␠a|␠and|␠to|3 1 1 1
2|␠test␠cases␠to␠identify|␠find|␠and|␠and|␠and|1 1 1 1
3|␠bugs␠in␠a␠program|␠and|␠and|␠and|␠to|4 1 1 1

### E8701 ␠theinging␠testing␠of␠the␠testing␠testing␠ofing␠testing␠testing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠the|ing|ing|␠testing|2 1 1 1
2|␠test␠cases␠to␠identify|␠of|␠the|␠testing|␠testing|1 1 1 1
3|␠bugs␠in␠a␠program|␠of|ing|␠testing|␠testing|1 1 1 1

### E8702 ␠theively␠of␠orients␠testing␠of␠the␠test␠based␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠using␠a␠set␠of|␠the|ively|␠of|␠or|3 3 3 3
2|␠test␠cases␠to␠identify|ients|␠testing|␠of|␠the|3 3 3 3
3|␠bugs␠in␠a␠program|␠test|␠based|␠of|␠that|3 3 3 3

## 21 GUM_news_election-16 

输入 For the Pro-Beijing camp, Elizabeth Quat of DAB was elected 

原生 ␠as␠the␠first␠female␠president␠of␠the␠club.␠She␠was␠elected 

原文 ␠with␠58,825␠votes,␠the␠highest

### A8701 ␠as␠the␠the␠the␠␠of␠of␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠as|␠the|␠the|␠the|2 2 2 2
2|␠president␠of␠the␠club|␠|␠of|␠of|␠of|2 2 2 2
3|.␠She␠was␠elected|␠the|␠of|␠of|␠of|2 2 2 2

### A8702 ␠as␠to's␠for␠the␠and␠.␠The.↵↵␠conference.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠as|␠to|'s|␠for|1 1 1 1
2|␠president␠of␠the␠club|␠the|␠and|␠|.|1 3 1 1
3|.␠She␠was␠elected|␠The|.↵↵|␠conference|.↵|3 1 1 1

### B8701 ␠to␠the␠president␠of␠the␠in,␠of␠the␠and,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠to|␠the|␠president|␠of|1 1 1 1
2|␠president␠of␠the␠club|␠the|␠in|,|␠of|2 1 1 1
3|.␠She␠was␠elected|␠the|␠and|,|.|2 1 1 1

### B8702 ␠to␠␠to␠to␠the␠␠to␠the␠␠␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠to|␠|␠to|␠to|3 3 2 3
2|␠president␠of␠the␠club|␠the|␠|␠to|␠the|3 3 3 3
3|.␠She␠was␠elected|␠|␠|␠to|␠the|3 2 2 3

### C8701 ␠to␠in␠member␠on␠␠behalf␠the␠on␠of␠of␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠to|␠in|␠member|␠on|4 1 1 1
2|␠president␠of␠the␠club|␠|␠behalf|␠the|␠on|4 1 1 1
3|.␠She␠was␠elected|␠of|␠of|␠the|␠were|4 1 1 1

### C8702 ␠as␠as␠the␠in␠the␠of␠of␠in␠the␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠as|␠as|␠the|␠in|4 1 1 1
2|␠president␠of␠the␠club|␠the|␠of|␠of|␠in|1 1 1 1
3|.␠She␠was␠elected|␠the|␠the|␠of|␠the|4 1 1 1

### D8701 ␠as␠the.␠the␠th.␠of␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠as|␠the|.|␠the|3 3 3 3
2|␠president␠of␠the␠club|␠|th|.|␠of|3 3 3 3
3|.␠She␠was␠elected|␠the|␠the|␠the|␠the|3 3 3 3

### D8702 ␠as␠the␠and␠to␠the␠the␠␠of␠the␠and,.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠as|␠the|␠and|␠to|1 1 1 1
2|␠president␠of␠the␠club|␠the|␠the|␠|␠of|1 1 1 1
3|.␠She␠was␠elected|␠the|␠and|,|.↵|1 1 1 1

### E8701 ␠to␠the␠the␠candidate␠of␠of␠the␠party.␠the␠the␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠to|␠the|␠the|␠candidate|2 1 1 1
2|␠president␠of␠the␠club|␠of|␠of|␠the|␠party|1 1 1 1
3|.␠She␠was␠elected|.|␠the|␠the|␠party|1 1 1 1

### E8702 ␠as␠president␠of␠the␠␠board␠of␠the␠␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠the␠first␠female|␠as|␠president|␠of|␠the|1 1 1 1
2|␠president␠of␠the␠club|␠|␠board|␠of|␠the|3 3 1 1
3|.␠She␠was␠elected|␠|␠of|␠of|␠the|3 1 1 1

## 22 GUM_news_election-8 

输入 In the New Territories West geographical constituency, nonpartisan pan-democrat Eddie Chu was elected with  

原生 51%␠of␠the␠vote.␠The␠incumbent,␠Tony␠Tan 

原文 84,121␠votes,␠the␠most␠given␠to

### A8701 11␠of␠votes....␠What␠how␠did␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|1|1|␠of|␠votes|2 2 2 2
2|␠the␠vote.␠The|.|.|.|.|2 2 2 2
3|␠incumbent,␠Tony␠Tan|␠What|␠how|␠did|␠was|2 2 2 2

### A8702 5␠␠as␠and␠was␠to␠was.␠What␠to␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|5|␠|␠as|␠and|3 3 1 1
2|␠the␠vote.␠The|␠was|␠to|␠was|.|1 3 1 1
3|␠incumbent,␠Tony␠Tan|␠What|␠to|␠the|␠of|3 1 1 1

### B8701 5␠of␠␠of␠the␠in␠votes.␠The␠was␠was␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|5|␠of|␠|␠of|4 1 1 1
2|␠the␠vote.␠The|␠the|␠in|␠votes|.|4 1 1 1
3|␠incumbent,␠Tony␠Tan|␠The|␠was|␠was|␠of|2 1 1 1

### B8702 4111␠votes␠votes11%␠␠he␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|4|1|1|1|3 3 3 3
2|␠the␠vote.␠The|␠votes|␠votes|1|1|3 2 2 3
3|␠incumbent,␠Tony␠Tan|%|␠|␠he|␠and|2 3 3 3

### C8701 1␠votes␠the␠on␠the␠election␠the␠election␠of␠ballot␠was␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|1|␠votes|␠the|␠on|4 4 1 1
2|␠the␠vote.␠The|␠the|␠election|␠the|␠election|1 1 1 1
3|␠incumbent,␠Tony␠Tan|␠of|␠ballot|␠was|␠were|1 1 1 1

### C8702 11␠␠1␠votes␠in␠votes␠cast␠held␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|1|1|␠|␠|4 1 1 1
2|␠the␠vote.␠The|1|␠votes|␠in|␠votes|1 1 1 1
3|␠incumbent,␠Tony␠Tan|␠cast|␠held|␠the|␠the|4 1 1 1

### D8701 1␠votes.␠the␠constituency␠vote␠␠the␠constituency␠constituency␠␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|1|␠votes|.|␠the|3 3 3 3
2|␠the␠vote.␠The|␠constituency|␠vote|␠|␠the|3 3 3 3
3|␠incumbent,␠Tony␠Tan|␠constituency|␠constituency|␠|␠was|3 3 3 3

### D8702 1␠votes␠and␠of␠the␠candidate-␠1␠␠party␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|1|␠votes|␠and|␠of|1 1 1 1
2|␠the␠vote.␠The|␠the|␠candidate|-|␠|1 1 1 1
3|␠incumbent,␠Tony␠Tan|1|␠|␠party|␠|1 1 1 1

### E8701 5␠␠votes␠party␠leaderering␠␠party.␠theering␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|5|␠|␠votes|␠party|1 1 1 1
2|␠the␠vote.␠The|␠leader|ering|␠|␠party|1 1 1 1
3|␠incumbent,␠Tony␠Tan|.|␠the|ering|␠party|1 1 1 1

### E8702 2␠votes␠votes␠the␠first␠election␠of␠the␠new␠constituency.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51%␠of|2|␠votes|␠votes|␠the|3 3 1 1
2|␠the␠vote.␠The|␠first|␠election|␠of|␠the|3 3 1 1
3|␠incumbent,␠Tony␠Tan|␠new|␠constituency|.|␠the|3 3 1 1

## 23 GUM_bio_fillmore-22 

输入 Following his move to the University of California, Berkeley, in 1971, this 

原生 ␠was␠the␠first␠time␠that␠he␠had␠been␠in␠the␠United␠States 

原文 ␠theory␠eventually␠evolved␠into␠a␠broader␠cognitive␠linguistic␠theory␠called␠Frame␠Sem

### A8701 ␠was␠was␠was␠was␠a␠a␠he␠a␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|␠was|␠was|2 2 2 2
2|␠that␠he␠had␠been|␠a|␠a|␠he|␠a|2 2 2 2
3|␠in␠the␠United␠States|␠a|␠a|␠a|␠a|2 2 2 2

### A8702 ␠was␠was␠was␠was␠was␠to␠was␠of␠the␠the.↵␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|␠was|␠was|1 1 1 1
2|␠that␠he␠had␠been|␠was|␠to|␠was|␠of|1 1 1 1
3|␠in␠the␠United␠States|␠the|␠the|.↵|␠of|3 1 1 1

### B8701 ␠professor␠is␠was␠was␠the␠is␠the␠of␠the␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠professor|␠is|␠was|␠was|2 1 1 1
2|␠that␠he␠had␠been|␠the|␠is|␠the|␠of|2 1 1 1
3|␠in␠the␠United␠States|␠the|␠is|,|.|2 1 1 1

### B8702 ␠was,␠was␠was,,␠was␠the,,␠was␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|,|␠was|␠was|2 3 3 3
2|␠that␠he␠had␠been|,|,|␠was|␠the|2 2 2 3
3|␠in␠the␠United␠States|,|,|␠was|␠was|3 2 2 3

### C8701 ␠was␠was␠was␠was␠was␠of␠was␠were␠of␠of␠was␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|␠was|␠was|3 1 1 1
2|␠that␠he␠had␠been|␠was|␠of|␠was|␠were|4 1 1 1
3|␠in␠the␠United␠States|␠of|␠of|␠was|␠were|4 1 1 1

### C8702 ␠was␠was␠was␠was␠a␠a␠was␠the␠was␠was␠was␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|␠was|␠was|4 1 1 1
2|␠that␠he␠had␠been|␠a|␠a|␠was|␠the|4 1 1 1
3|␠in␠the␠United␠States|␠was|␠was|␠was|␠a|4 1 1 1

### D8701 ␠was␠was␠a␠the␠first␠of.␠the␠two... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|␠a|␠the|3 3 3 3
2|␠that␠he␠had␠been|␠first|␠of|.|␠the|3 3 3 3
3|␠in␠the␠United␠States|␠two|.|.|.|3 3 3 3

### D8702 ␠was␠was,␠was␠a␠and,␠and,␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|,|␠was|1 1 1 1
2|␠that␠he␠had␠been|␠a|␠and|,|␠and|1 1 1 1
3|␠in␠the␠United␠States|,|␠and|␠and|␠and|1 1 1 1

### E8701 ␠wasy␠was␠philosopher␠and␠the␠philosopher␠philosopher␠The␠his␠was␠philosopher 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|y|␠was|␠philosopher|2 1 1 1
2|␠that␠he␠had␠been|␠and|␠the|␠philosopher|␠philosopher|1 1 1 1
3|␠in␠the␠United␠States|␠The|␠his|␠was|␠philosopher|1 1 1 1

### E8702 ␠was␠was␠of␠was␠a␠who␠of␠the␠first␠who␠of␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠was␠the␠first␠time|␠was|␠was|␠of|␠was|3 3 1 1
2|␠that␠he␠had␠been|␠a|␠who|␠of|␠the|3 3 3 1
3|␠in␠the␠United␠States|␠first|␠who|␠of|␠who|3 3 3 1

## 24 GUM_essay_distraction-23 

输入 Try to find one or two vivid sensory details to work into the next page, or a 

原生 ␠few␠sentences␠to␠describe␠the␠scene.␠Then,␠write␠a␠descriptive 

原文 ␠bon␠mot,␠so␠that␠you’ve␠already␠got␠some␠material␠when

### A8701 ␠few␠to␠or␠to␠add␠the␠create␠the␠scene␠a␠scene␠story 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠few|␠to|␠or|␠to|2 2 2 2
2|␠the␠scene.␠Then|␠add|␠the|␠create|␠the|2 2 2 2
3|,␠write␠a␠descriptive|␠scene|␠a|␠scene|␠story|2 2 2 2

### A8702 ␠paragraph␠a␠page␠the␠story␠the␠is␠the␠story␠the␠story␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠paragraph|␠a|␠page|␠the|3 3 1 1
2|␠the␠scene.␠Then|␠story|␠the|␠is|␠the|3 3 1 1
3|,␠write␠a␠descriptive|␠story|␠the|␠story|␠the|3 3 1 1

### B8701 ␠paragraph␠paragraph␠to␠of␠the␠to,.␠The␠is␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠paragraph|␠paragraph|␠to|␠of|1 1 1 1
2|␠the␠scene.␠Then|␠the|␠to|,|.|4 1 1 1
3|,␠write␠a␠descriptive|␠The|␠is|␠the|␠of|4 1 1 1

### B8702 ␠few␠to␠to␠the␠beginning,␠to␠the␠end␠create␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠few|␠to|␠to|␠the|3 2 2 3
2|␠the␠scene.␠Then|␠beginning|,|␠to|␠the|2 2 2 3
3|,␠write␠a␠descriptive|␠end|␠create|␠to|␠the|2 2 2 3

### C8701 ␠few␠sentence␠a␠style,␠you␠the␠are␠writing␠to␠to␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠few|␠sentence|␠a|␠style|4 4 4 1
2|␠the␠scene.␠Then|,|␠you|␠the|␠are|4 4 4 1
3|,␠write␠a␠descriptive|␠writing|␠to|␠to|␠are|4 4 4 1

### C8702 ␠paragraph␠paragraph␠to␠the␠end␠next.'s␠a␠␠you␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠paragraph|␠paragraph|␠to|␠the|4 1 1 1
2|␠the␠scene.␠Then|␠end|␠next|.|'s|4 1 1 1
3|,␠write␠a␠descriptive|␠a|␠|␠you|␠was|4 1 1 1

### D8701 ␠few␠or␠to␠the␠end..␠the␠story␠is␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠few|␠or|␠to|␠the|3 3 3 3
2|␠the␠scene.␠Then|␠end|.|.|␠the|3 3 3 3
3|,␠write␠a␠descriptive|␠story|␠is|␠a|␠the|3 3 3 3

### D8702 ␠few␠to␠of␠to␠help␠the␠and␠to␠come␠the␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠few|␠to|␠of|␠to|1 1 1 1
2|␠the␠scene.␠Then|␠help|␠the|␠and|␠to|1 1 1 1
3|,␠write␠a␠descriptive|␠come|␠the|␠and|␠to|1 1 1 1

### E8701 ␠paragraph␠the␠sentence␠sentence.␠the␠to␠sentence␠to␠page␠should␠should 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠paragraph|␠the|␠sentence|␠sentence|1 1 1 1
2|␠the␠scene.␠Then|.|␠the|␠to|␠sentence|1 1 1 1
3|,␠write␠a␠descriptive|␠to|␠page|␠should|␠should|1 1 1 1

### E8702 ␠few␠paragraph␠of␠or␠a␠about␠of␠that␠scene␠scene..↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠few␠sentences␠to␠describe|␠few|␠paragraph|␠of|␠or|3 3 3 3
2|␠the␠scene.␠Then|␠a|␠about|␠of|␠that|3 3 3 3
3|,␠write␠a␠descriptive|␠scene|␠scene|.|.↵↵|3 3 3 3

## 25 GUM_whow_parachute-32 

输入 Alternatively, if life has not been good to you so far, (and considering your current situation 

原生 ),␠you␠can␠ask␠for␠a␠job␠offer.␠If␠you␠are 

原文 ␠this␠seems␠more␠likely)␠consider␠how␠lucky␠you␠are␠that␠it

### A8701 ),,),,),␠you␠you␠you␠you␠you␠to␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|),|,|),|,|2 2 2 1
2|␠for␠a␠job␠offer|),|␠you|␠you|␠you|2 2 2 2
3|.␠If␠you␠are|␠you|␠you|␠to|␠you|2 2 2 2

### A8702 ),␠you␠is␠has␠been␠the.com␠the␠best␠to.com␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|),|␠you|␠is|␠has|3 3 3 1
2|␠for␠a␠job␠offer|␠been|␠the|.com|␠the|3 3 1 1
3|.␠If␠you␠are|␠best|␠to|.com|␠of|3 3 1 1

### B8701 ),␠is),)␠you␠is␠is␠of␠the␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|),|␠is|),|)|1 1 1 1
2|␠for␠a␠job␠offer|␠you|␠is|␠is|␠of|3 1 1 1
3|.␠If␠you␠are|␠the|␠is|,|.|1 1 1 1

### B8702 ),),␠you␠you␠can,␠you␠yourself␠can,␠you␠yourself 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|),|),|␠you|␠you|3 2 2 3
2|␠for␠a␠job␠offer|␠can|,|␠you|␠yourself|2 2 2 3
3|.␠If␠you␠are|␠can|,|␠you|␠yourself|2 2 2 3

### C8701 ,),␠are␠you␠you␠a␠are␠you␠person␠a? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|,|)|,|␠are|4 4 4 1
2|␠for␠a␠job␠offer|␠you|␠you|␠a|␠are|4 4 1 4
3|.␠If␠you␠are|␠you|␠person|␠a|?|4 4 4 1

### C8702 ),,␠considering␠the␠following␠possibility␠you␠a)␠a␠is␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|),|,|␠considering|␠the|4 1 1 1
2|␠for␠a␠job␠offer|␠following|␠possibility|␠you|␠a|4 1 1 1
3|.␠If␠you␠are|)|␠a|␠is|␠a|4 1 1 1

### D8701 ))),␠the␠best␠is␠to␠the␠best␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|)|)|),|␠the|3 3 2 3
2|␠for␠a␠job␠offer|␠best|␠is|␠to|␠the|3 3 3 3
3|.␠If␠you␠are|␠best|␠to|␠to|␠the|3 3 3 3

### D8702 ␠and␠you␠and␠to␠whom␠you␠and␠and␠to␠you␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|␠and|␠you|␠and|␠to|1 1 1 1
2|␠for␠a␠job␠offer|␠whom|␠you|␠and|␠and|1 1 1 1
3|.␠If␠you␠are|␠to|␠you|␠and|␠to|1 1 1 1

### E8701 ),),),),),␠the),),),␠your),), 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|),|),|),|),|1 1 1 1
2|␠for␠a␠job␠offer|),|␠the|),|),|1 1 1 1
3|.␠If␠you␠are|),|␠your|),|),|1 1 1 1

### E8702 )),␠of␠that,␠you␠of␠you,␠yourself␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|),␠you␠can␠ask|)|),|␠of|␠that|3 3 3 3
2|␠for␠a␠job␠offer|,|␠you|␠of|␠you|3 3 3 3
3|.␠If␠you␠are|,|␠yourself|␠of|␠that|3 3 3 3

## 26 GUM_vlog_hair-11 

输入 So this product line is the Angelic Coco line, and I 

原生 'm␠a␠big␠fan␠of␠the␠Angelic␠Coco␠line.␠I 

原文 ␠have␠been␠working␠on␠this␠line␠since␠2019

### A8701 'm'm␠have␠have␠a␠with␠with␠with␠with␠with␠with␠with 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|'m|␠have|␠have|1 1 2 2
2|␠of␠the␠Angelic|␠a|␠with|␠with|␠with|2 2 2 2
3|␠Coco␠line.␠I|␠with|␠with|␠with|␠with|2 2 2 2

### A8702 'm␠it␠is␠the␠one␠of␠line␠of␠Coco␠the␠products␠products 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|␠it|␠is|␠the|1 1 1 1
2|␠of␠the␠Angelic|␠one|␠of|␠line|␠of|1 1 1 1
3|␠Coco␠line.␠I|␠Coco|␠the|␠products|␠products|1 1 1 1

### B8701 'm␠have␠the␠the␠the␠is␠to␠of␠the␠is␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|␠have|␠the|␠the|1 1 1 1
2|␠of␠the␠Angelic|␠the|␠is|␠to|␠of|1 1 1 1
3|␠Coco␠line.␠I|␠the|␠is|␠is|.|1 1 1 1

### B8702 'm,␠is␠the␠Angel,␠is␠the␠the,␠is, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|,|␠is|␠the|2 1 2 3
2|␠of␠the␠Angelic|␠Angel|,|␠is|␠the|2 2 2 3
3|␠Coco␠line.␠I|␠the|,|␠is|,|2 2 2 3

### C8701 ␠think'm␠a␠are␠of␠that␠a␠are␠of␠of␠is␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|␠think|'m|␠a|␠are|4 4 4 1
2|␠of␠the␠Angelic|␠of|␠that|␠a|␠are|4 1 1 1
3|␠Coco␠line.␠I|␠of|␠of|␠is|␠are|4 4 1 1

### C8702 'm␠have␠have␠a␠lot␠a␠a␠a␠lot␠a.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|␠have|␠have|␠a|4 1 1 1
2|␠of␠the␠Angelic|␠lot|␠a|␠a|␠a|4 1 1 1
3|␠Coco␠line.␠I|␠lot|␠a|.|␠a|4 1 1 1

### D8701 'm␠a␠a␠the␠fan,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|␠a|␠a|␠the|3 3 3 3
2|␠of␠the␠Angelic|␠fan|,|,|,|3 3 3 3
3|␠Coco␠line.␠I|␠and|,|,|,|3 3 3 3

### D8702 'm␠it␠and␠to␠be␠and␠and␠to␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|␠it|␠and|␠to|1 1 1 1
2|␠of␠the␠Angelic|␠be|␠and|␠and|␠to|1 1 1 1
3|␠Coco␠line.␠I|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 'm␠believe␠it␠it'sly␠it␠it's␠it␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|'m|␠believe|␠it|␠it|1 1 1 1
2|␠of␠the␠Angelic|'s|ly|␠it|␠it|1 1 1 1
3|␠Coco␠line.␠I|'s|␠it|␠it|␠it|1 1 1 1

### E8702 ␠think␠think␠of␠that␠as␠that␠of␠that␠of␠kind␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠a␠big␠fan|␠think|␠think|␠of|␠that|3 3 1 1
2|␠of␠the␠Angelic|␠as|␠that|␠of|␠that|3 3 3 1
3|␠Coco␠line.␠I|␠of|␠kind|␠of|␠that|3 3 3 1

## 27 GUM_podcast_addiction-90 

输入 And I mean, there are similarities in terms of the surface behavior, but in 

原生 ␠terms␠of␠the␠core␠behavior,␠there␠are␠differences.␠And␠I 

原文 ␠terms␠of␠the␠psychology␠and␠the␠neurobiology,␠there␠seem␠to

### A8701 ␠terms␠the␠there,␠the,␠of,␠the,␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠the|␠there|,|2 2 2 2
2|␠behavior,␠there␠are|␠the|,|␠of|,|2 2 2 2
3|␠differences.␠And␠I|␠the|,|␠of|,|2 1 2 2

### A8702 ␠terms␠the␠the␠the␠physics␠and␠project␠is␠different␠to␠is␠different 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠the|␠the|␠the|1 3 1 1
2|␠behavior,␠there␠are|␠physics|␠and|␠project|␠is|1 3 1 1
3|␠differences.␠And␠I|␠different|␠to|␠is|␠different|3 3 1 1

### B8701 ␠terms␠the,,␠the␠of,,␠the␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠the|,|,|4 1 1 1
2|␠behavior,␠there␠are|␠the|␠of|,|,|3 1 1 1
3|␠differences.␠And␠I|␠the|␠is|,|␠of|4 1 1 1

### B8702 ␠terms,␠it␠the␠surface,␠it␠the␠surface,␠it␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|,|␠it|␠the|2 2 2 3
2|␠behavior,␠there␠are|␠surface|,|␠it|␠the|2 2 2 3
3|␠differences.␠And␠I|␠surface|,|␠it|␠the|2 2 2 1

### C8701 ␠terms␠terms␠the␠they␠are␠are␠the␠are␠the␠different␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠terms|␠the|␠they|4 4 4 1
2|␠behavior,␠there␠are|␠are|␠are|␠the|␠are|4 4 4 1
3|␠differences.␠And␠I|␠the|␠different|␠the|␠are|4 4 4 4

### C8702 ␠terms␠the␠in␠the␠core␠the␠the␠the␠core␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠the|␠in|␠the|4 1 4 1
2|␠behavior,␠there␠are|␠core|␠the|␠the|␠the|4 1 4 1
3|␠differences.␠And␠I|␠core|␠the|␠the|␠the|4 1 1 1

### D8701 ␠terms␠sense,␠the␠surface␠is␠is␠the␠surface␠of.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠sense|,|␠the|2 3 3 3
2|␠behavior,␠there␠are|␠surface|␠is|␠is|␠the|2 3 3 3
3|␠differences.␠And␠I|␠surface|␠of|.|␠the|3 3 3 3

### D8702 ␠terms␠the␠and␠of␠the␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠the|␠and|␠of|4 1 1 1
2|␠behavior,␠there␠are|␠the|␠and|␠and|␠and|4 1 1 1
3|␠differences.␠And␠I|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠terms␠particular␠terms␠terms,,␠terms␠terms␠of␠the␠terms␠terms 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠particular|␠terms|␠terms|2 1 1 1
2|␠behavior,␠there␠are|,|,|␠terms|␠terms|2 1 1 1
3|␠differences.␠And␠I|␠of|␠the|␠terms|␠terms|1 1 1 1

### E8702 ␠terms␠terms␠of␠that,␠are␠of␠the␠same␠that␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠terms␠of␠the␠core|␠terms|␠terms|␠of|␠that|3 3 3 3
2|␠behavior,␠there␠are|,|␠are|␠of|␠the|4 3 3 3
3|␠differences.␠And␠I|␠same|␠that|␠of|␠that|3 3 3 3

## 28 GUM_vlog_hair-49 

输入 So I could not come out with a cream and tell you guys just – "You can use it on your wash-n-go's" when that 

原生 's␠not␠the␠case.␠I␠have␠a␠lot␠of␠hair␠that 

原文 ␠would␠kinda␠go␠against␠all␠that␠I've␠always␠said␠on␠my

### A8701 's␠was␠was␠was␠not␠was␠the.␠I␠I␠I. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|'s|␠was|␠was|␠was|2 1 2 1
2|.␠I␠have␠a|␠not|␠was|␠the|.|2 1 2 1
3|␠lot␠of␠hair␠that|␠I|␠I|␠I|.|2 2 2 1

### A8702 ␠wasn␠you!I␠me␠myself␠you␠was␠of␠course␠you␠what␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|␠wasn|␠you|!I|␠me|1 1 1 1
2|.␠I␠have␠a|␠myself|␠you|␠was|␠of|1 1 1 1
3|␠lot␠of␠hair␠that|␠course|␠you|␠what|␠of|1 1 1 1

### B8701 ␠is␠is␠is␠is␠not␠not␠to.␠I␠is␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|␠is|␠is|␠is|␠is|1 1 1 1
2|.␠I␠have␠a|␠not|␠not|␠to|.|1 1 1 1
3|␠lot␠of␠hair␠that|␠I|␠is|␠is|.|2 1 1 1

### B8702 ␠is,␠you␠is␠not␠not␠you␠a␠you,␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|␠is|,|␠you|␠is|2 2 2 1
2|.␠I␠have␠a|␠not|␠not|␠you|␠a|2 2 2 1
3|␠lot␠of␠hair␠that|␠you|,|␠you|␠you|2 2 2 3

### C8701 ␠was␠was␠was␠were␠not␠I␠to␠were.␠I␠a␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|␠was|␠was|␠was|␠were|4 4 4 4
2|.␠I␠have␠a|␠not|␠I|␠to|␠were|4 4 4 4
3|␠lot␠of␠hair␠that|.|␠I|␠a|␠were|4 4 4 4

### C8702 ␠is␠was␠is␠a␠a␠a␠I␠a␠a␠a.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|␠is|␠was|␠is|␠a|4 1 1 1
2|.␠I␠have␠a|␠a|␠a|␠I|␠a|4 1 4 1
3|␠lot␠of␠hair␠that|␠a|␠a|.|␠a|4 1 1 1

### D8701 's␠a␠a␠the␠a...␠I... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|'s|␠a|␠a|␠the|3 3 3 3
2|.␠I␠have␠a|␠a|.|.|.|3 3 3 3
3|␠lot␠of␠hair␠that|␠I|.|.|.|3 3 3 3

### D8702 ␠was␠the-␠be-␠and␠and␠to␠me␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|␠was|␠the|-|␠be|1 1 1 1
2|.␠I␠have␠a|-|␠and|␠and|␠to|1 1 1 1
3|␠lot␠of␠hair␠that|␠me|␠and|␠and|␠to|1 1 1 1

### E8701 's␠was␠was␠is␠not␠we␠was␠it␠was␠was␠was␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|'s|␠was|␠was|␠is|2 1 1 1
2|.␠I␠have␠a|␠not|␠we|␠was|␠it|1 1 1 1
3|␠lot␠of␠hair␠that|␠was|␠was|␠was|␠it|1 1 1 1

### E8702 's␠happened␠was␠was.␠my␠of␠that.␠I␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠not␠the␠case|'s|␠happened|␠was|␠was|3 3 3 1
2|.␠I␠have␠a|.|␠my|␠of|␠that|3 3 3 1
3|␠lot␠of␠hair␠that|.|␠I|␠of|␠that|3 3 3 3

## 29 GUM_essay_distraction-11 

输入 It’s informed my creativity and aesthetics, it’s benefited me professionally and personally 

原生 .␠I’m␠a␠big␠fan␠of␠the␠work␠of␠the␠late 

原文 ,␠and␠for␠every␠moment␠it␠steals,␠it␠gives␠back␠a

### A8701 ,.␠and,␠it,␠I,␠it,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|,|.|␠and|,|2 1 2 2
2|␠big␠fan␠of␠the|␠it|,|␠I|,|2 2 2 2
3|␠work␠of␠the␠late|␠it|,|,|,|2 2 2 2

### A8702 .↵↵.↵↵␠is␠my␠opinion()␠project.↵↵Sure␠me␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.↵↵|.↵↵|␠is|␠my|3 1 1 1
2|␠big␠fan␠of␠the|␠opinion|()|␠project|.↵↵|3 3 1 1
3|␠work␠of␠the␠late|Sure|␠me|␠is|␠the|3 3 1 1

### B8701 .␠is,.␠What␠is␠is␠of␠the?↵?↵? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|␠is|,|.|1 1 1 1
2|␠big␠fan␠of␠the|␠What|␠is|␠is|␠of|4 1 1 1
3|␠work␠of␠the␠late|␠the|?↵|?↵|?|1 1 1 1

### B8702 .,␠it␠it’s,␠it␠my␠creativity,␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|,|␠it|␠it|3 3 2 3
2|␠big␠fan␠of␠the|’s|,|␠it|␠my|3 2 2 3
3|␠work␠of␠the␠late|␠creativity|,|␠it|␠it|3 2 2 3

### C8701 ...␠are␠the␠of␠a␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|.|.|␠are|4 4 4 1
2|␠big␠fan␠of␠the|␠the|␠of|␠a|␠are|4 4 4 4
3|␠work␠of␠the␠late|␠of|␠of|␠a|␠are|4 4 4 4

### C8702 .,.␠a.␠is␠is␠a.␠a␠is␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|,|.|␠a|4 4 4 1
2|␠big␠fan␠of␠the|.|␠is|␠is|␠a|4 1 1 1
3|␠work␠of␠the␠late|.|␠a|␠is|␠a|4 1 1 1

### D8701 .↵↵␠a␠the␠same↵↵␠a␠the␠same↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|↵↵|␠a|␠the|3 3 3 3
2|␠big␠fan␠of␠the|␠same|↵↵|␠a|␠the|3 3 3 3
3|␠work␠of␠the␠late|␠same|↵↵|↵↵|↵↵|3 3 3 3

### D8702 ␠and␠and␠and␠to␠the␠me␠and␠to␠my␠me␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|␠and|␠and|␠and|␠to|1 1 1 1
2|␠big␠fan␠of␠the|␠the|␠me|␠and|␠to|1 1 1 1
3|␠work␠of␠the␠late|␠my|␠me|␠and|␠and|1 1 1 1

### E8701 ..lyly↵↵␠the↵↵↵↵'s␠the␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|.|ly|ly|1 1 1 1
2|␠big␠fan␠of␠the|↵↵|␠the|↵↵|↵↵|1 1 1 1
3|␠work␠of␠the␠late|'s|␠the|␠it|␠it|1 1 1 1

### E8702 .␠my␠of␠that.␠my␠of␠that..↵↵␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I’m␠a|.|␠my|␠of|␠that|3 3 3 1
2|␠big␠fan␠of␠the|.|␠my|␠of|␠that|3 3 3 3
3|␠work␠of␠the␠late|.|.↵↵|␠of|␠that|3 3 3 3

## 30 GUM_bio_fillmore-4 

输入 Fillmore spent ten years at The Ohio State University and a year as a Fellow at the Center for Advanced Study in 

原生 ␠the␠Behavioral␠Sciences␠at␠Stanford␠University.␠He␠has␠also␠taught␠at 

原文 ␠the␠Behavioral␠Sciences␠at␠Stanford␠University␠before␠joining␠Berkeley's␠Department␠of

### A8701 ␠the␠the␠Mathematics.␠He␠he␠he,␠spent␠spent␠spent␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠the|␠Mathematics|.|2 2 2 2
2|␠Stanford␠University.␠He|␠He|␠he|␠he|,|2 2 2 2
3|␠has␠also␠taught␠at|␠spent|␠spent|␠spent|␠and|2 2 2 2

### A8702 ␠the...␠What␠question.↵.␠What␠is␠is? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|.|.|.|4 1 1 1
2|␠Stanford␠University.␠He|␠What|␠question|.↵|.|3 1 1 1
3|␠has␠also␠taught␠at|␠What|␠is|␠is|?|3 3 1 1

### B8701 ␠the␠Science,.␠He␠is␠spent␠of␠the␠is␠in␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠Science|,|.|2 1 1 1
2|␠Stanford␠University.␠He|␠He|␠is|␠spent|␠of|4 1 1 1
3|␠has␠also␠taught␠at|␠the|␠is|␠in|␠of|1 1 1 1

### B8702 ␠the␠␠Princeton␠the␠University␠he␠he␠the␠University␠spent␠he␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠|␠Princeton|␠the|1 3 3 3
2|␠Stanford␠University.␠He|␠University|␠he|␠he|␠the|2 3 3 3
3|␠has␠also␠taught␠at|␠University|␠spent|␠he|␠the|2 3 3 3

### C8701 ␠the␠Princeton␠the.␠He␠How␠the␠are␠of␠of␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠Princeton|␠the|.|1 1 1 1
2|␠Stanford␠University.␠He|␠He|␠How|␠the|␠are|4 1 1 1
3|␠has␠also␠taught␠at|␠of|␠of|␠the|␠are|4 1 1 1

### C8702 ␠the␠Princeton␠Princeton␠the␠University..␠the␠university␠he␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠Princeton|␠Princeton|␠the|4 1 4 1
2|␠Stanford␠University.␠He|␠University|.|.|␠the|4 1 1 1
3|␠has␠also␠taught␠at|␠university|␠he|␠was|␠the|4 1 1 1

### D8701 ␠the␠Science..␠How␠what␠a␠the␠Ohio␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠Science|.|.|2 3 3 3
2|␠Stanford␠University.␠He|␠How|␠what|␠a|␠the|3 3 3 3
3|␠has␠also␠taught␠at|␠Ohio|␠the|␠the|␠the|3 3 3 3

### D8702 ␠the␠America,.␠and␠and␠anding␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠America|,|.|4 1 1 1
2|␠Stanford␠University.␠He|␠and|␠and|␠and|ing|1 1 1 1
3|␠has␠also␠taught␠at|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠the␠the.␠University␠of␠the.␠university.␠the␠the␠university 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠the|.|␠University|2 1 1 1
2|␠Stanford␠University.␠He|␠of|␠the|.|␠university|1 1 1 1
3|␠has␠also␠taught␠at|.|␠the|␠the|␠university|1 1 1 1

### E8702 ␠the␠Cambridge␠of␠the␠National␠Sciences.␠the␠University␠of␠of␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Behavioral␠Sciences␠at|␠the|␠Cambridge|␠of|␠the|1 1 1 1
2|␠Stanford␠University.␠He|␠National|␠Sciences|.|␠the|1 3 1 1
3|␠has␠also␠taught␠at|␠University|␠of|␠of|␠he|3 1 1 1

## 31 GUM_bio_hadid-17 

输入 Hadid studied mathematics at the American University of Beirut before moving, in 1 

原生 999,␠to␠the␠United␠States.␠She␠received␠her 

原文 972,␠to␠London␠to␠study␠at␠the␠Architectural

### A8701 9␠7,␠to,␠to␠to␠study␠the␠she, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠|7|,|2 2 2 2
2|␠to␠the␠United␠States|␠to|,|␠to|␠to|2 2 2 2
3|.␠She␠received␠her|␠study|␠the|␠she|,|2 2 2 2

### A8702 9␠to,,␠to␠to␠to␠of␠mathematics.↵↵␠in. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠to|,|,|3 3 1 1
2|␠to␠the␠United␠States|␠to|␠to|␠to|␠of|3 1 1 1
3|.␠She␠received␠her|␠mathematics|.↵↵|␠in|.|3 1 1 1

### B8701 9,,,␠to␠to␠to␠of␠the␠in,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|,|,|,|1 1 1 1
2|␠to␠the␠United␠States|␠to|␠to|␠to|␠of|1 1 1 1
3|.␠She␠received␠her|␠the|␠in|,|.|2 1 1 1

### B8702 9␠␠to␠to␠the,␠to␠the␠University␠University␠University␠University 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠|␠to|␠to|2 3 3 3
2|␠to␠the␠United␠States|␠the|,|␠to|␠the|3 3 3 3
3|.␠She␠received␠her|␠University|␠University|␠University|␠University|3 3 3 3

### C8701 9␠year␠to,␠to␠to␠to␠to␠the␠university␠the. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠year|␠to|,|4 1 1 1
2|␠to␠the␠United␠States|␠to|␠to|␠to|␠to|4 4 1 1
3|.␠She␠received␠her|␠the|␠university|␠the|.|4 1 1 1

### C8702 99,␠the␠to␠to␠to␠to␠the␠to␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|9|,|␠the|4 1 1 1
2|␠to␠the␠United␠States|␠to|␠to|␠to|␠to|4 1 1 1
3|.␠She␠received␠her|␠the|␠to|␠in|␠in|4 1 1 1

### D8701 9,,␠the␠year.␠a␠the␠University,␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|,|,|␠the|3 3 3 3
2|␠to␠the␠United␠States|␠year|.|␠a|␠the|3 3 3 3
3|.␠She␠received␠her|␠University|,|␠a|␠the|3 3 3 3

### D8702 9␠and,,␠to␠to,␠to␠the␠University,␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠and|,|,|1 1 1 1
2|␠to␠the␠United␠States|␠to|␠to|,|␠to|1 1 1 1
3|.␠She␠received␠her|␠the|␠University|,|␠in|1 1 1 1

### E8701 9␠␠␠1␠of␠␠year␠␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠|␠|␠|1 1 1 1
2|␠to␠the␠United␠States|1|␠of|␠|␠year|1 1 1 1
3|.␠She␠received␠her|␠|␠to|␠to|␠to|1 1 1 1

### E8702 9␠to␠year␠2␠to␠to␠to␠the␠University␠University␠university 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|999,|9|␠to|␠year|␠|3 3 3 3
2|␠to␠the␠United␠States|2|␠to|␠to|␠to|3 3 3 1
3|.␠She␠received␠her|␠the|␠University|␠University|␠university|3 1 1 1

## 32 GUM_vlog_hair-5 

输入 Um, which you always want to focus on the moisture of your hair 

原生 ,␠and␠you␠can␠use␠a␠hair␠mask␠to␠help␠you␠achieve 

原文 ,␠but␠the␠colder␠months␠in␠some␠areas␠of␠the␠world␠can

### A8701 ,,,,␠and␠you␠you,␠you,␠always, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|,|,|,|,|2 2 2 2
2|␠use␠a␠hair␠mask|␠and|␠you|␠you|,|2 2 2 2
3|␠to␠help␠you␠achieve|␠you|,|␠always|,|2 2 2 2

### A8702 ??↵↵␠your!I␠hair…↵↵↵↵␠your…↵↵↵↵??↵↵␠your␠your…↵↵↵↵…↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|??↵↵|␠your|!I|␠hair|1 1 1 1
2|␠use␠a␠hair␠mask|…↵↵↵↵|␠your|…↵↵↵↵|??↵↵|1 3 1 1
3|␠to␠help␠you␠achieve|␠your|␠your|…↵↵↵↵|…↵↵↵↵|3 1 1 1

### B8701 ,,,␠of␠the␠is,,␠of,,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|,|,|,|␠of|1 1 1 1
2|␠use␠a␠hair␠mask|␠the|␠is|,|,|1 1 1 1
3|␠to␠help␠you␠achieve|␠of|,|,|␠of|1 1 1 1

### B8702 ,,␠you␠the␠moisture,␠you␠the␠moisture,␠you␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|,|,|␠you|␠the|1 1 2 3
2|␠use␠a␠hair␠mask|␠moisture|,|␠you|␠the|2 2 1 1
3|␠to␠help␠you␠achieve|␠moisture|,|␠you|␠the|2 2 1 1

### C8701 ,.,␠are␠you␠often␠a␠are␠you␠often␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|,|.|,|␠are|4 4 4 1
2|␠use␠a␠hair␠mask|␠you|␠often|␠a|␠are|4 4 1 1
3|␠to␠help␠you␠achieve|␠you|␠often|␠a|␠are|4 4 4 1

### C8702 ,,␠you␠the␠hair␠the␠you␠the␠hair␠the␠you␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|,|,|␠you|␠the|4 1 1 1
2|␠use␠a␠hair␠mask|␠hair|␠the|␠you|␠the|4 1 1 1
3|␠to␠help␠you␠achieve|␠hair|␠the|␠you|␠the|4 1 1 1

### D8701 ,,␠a␠the␠moisture,,␠the␠moisture␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|,|,|␠a|␠the|3 3 3 3
2|␠use␠a␠hair␠mask|␠moisture|,|,|␠the|3 3 3 3
3|␠to␠help␠you␠achieve|␠moisture|␠the|,|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠to␠and␠and␠and␠to␠and␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|␠and|␠and|␠and|␠to|1 1 1 1
2|␠use␠a␠hair␠mask|␠and|␠and|␠and|␠to|1 1 1 1
3|␠to␠help␠you␠achieve|␠and|␠and|␠and|␠to|1 1 1 1

### E8701 ..␠your␠hair␠isers␠your␠hair␠isers␠your␠hair 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|.|.|␠your|␠hair|1 1 1 1
2|␠use␠a␠hair␠mask|␠is|ers|␠your|␠hair|1 1 1 1
3|␠to␠help␠you␠achieve|␠is|ers|␠your|␠hair|1 1 1 1

### E8702 .␠especially␠of␠that.␠you␠of␠that.␠you␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠you␠can|.|␠especially|␠of|␠that|3 3 3 1
2|␠use␠a␠hair␠mask|.|␠you|␠of|␠that|3 3 3 3
3|␠to␠help␠you␠achieve|.|␠you|␠of|␠that|3 3 3 3

## 33 GUM_bio_fillmore-14 

输入 In 1963, his seminal article The position 

原生 ␠of␠the␠theory␠of␠relativity␠in␠the␠theory␠of␠quantum␠mechanics 

原文 ␠of␠embedding␠transformations␠in␠a␠Grammar␠introduced␠the␠transformational␠cycle.

### A8701 ␠of␠of␠of␠of␠the␠in␠in␠in␠in␠in␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠of|␠of|2 2 2 2
2|␠relativity␠in␠the|␠the|␠in|␠in|␠in|2 2 2 2
3|␠theory␠of␠quantum␠mechanics|␠in|␠in|␠in|␠in|2 2 2 2

### A8702 ␠of␠of␠system␠of␠the␠was␠published␠the␠first␠was␠was␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠system|␠of|3 3 1 1
2|␠relativity␠in␠the|␠the|␠was|␠published|␠the|3 3 1 1
3|␠theory␠of␠quantum␠mechanics|␠first|␠was|␠was|␠of|3 3 1 1

### B8701 ␠of␠of␠of␠of␠the␠in␠in␠in␠in␠in␠in␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠of|␠of|1 1 1 1
2|␠relativity␠in␠the|␠the|␠in|␠in|␠in|4 1 1 1
3|␠theory␠of␠quantum␠mechanics|␠in|␠in|␠in|␠of|1 1 1 1

### B8702 ␠of␠of1␠was␠a11␠was1111 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|1|␠was|3 3 2 3
2|␠relativity␠in␠the|␠a|1|1|␠was|3 3 2 3
3|␠theory␠of␠quantum␠mechanics|1|1|1|1|2 2 2 3

### C8701 ␠of␠of␠is␠are␠of␠to␠the␠was␠of␠of␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠is|␠are|1 4 1 1
2|␠relativity␠in␠the|␠of|␠to|␠the|␠was|4 4 1 1
3|␠theory␠of␠quantum␠mechanics|␠of|␠of|␠the|␠were|4 4 1 1

### C8702 ␠of␠of␠the␠in␠a␠the␠society␠in␠a␠was␠was␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠the|␠in|4 1 1 1
2|␠relativity␠in␠the|␠a|␠the|␠society|␠in|4 1 1 1
3|␠theory␠of␠quantum␠mechanics|␠a|␠was|␠was|␠in|4 1 1 1

### D8701 ␠of␠the␠a␠the␠a␠was␠a␠the␠a␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠the|␠a|␠the|3 3 3 3
2|␠relativity␠in␠the|␠a|␠was|␠a|␠the|3 3 3 3
3|␠theory␠of␠quantum␠mechanics|␠a|␠the|␠a|␠the|3 3 3 3

### D8702 ␠of␠and␠and␠of␠the␠and␠and␠was␠published␠and␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠and|␠and|␠of|1 1 1 1
2|␠relativity␠in␠the|␠the|␠and|␠and|␠was|1 1 1 1
3|␠theory␠of␠quantum␠mechanics|␠published|␠and|␠and|␠of|1 1 1 1

### E8701 ␠of␠of␠was␠of␠the␠the␠was␠was␠the␠was␠was␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠was|␠of|2 1 1 1
2|␠relativity␠in␠the|␠the|␠the|␠was|␠was|1 1 1 1
3|␠theory␠of␠quantum␠mechanics|␠the|␠was|␠was|␠was|1 1 1 1

### E8702 ␠of␠of␠of␠of␠the␠in␠in␠in␠in␠was␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠theory␠of|␠of|␠of|␠of|␠of|3 3 3 3
2|␠relativity␠in␠the|␠the|␠in|␠in|␠in|3 3 3 1
3|␠theory␠of␠quantum␠mechanics|␠in|␠was|␠of|␠the|3 3 3 1

## 34 GUM_news_soccer-41 

输入 Four minutes later, Tunisia's goalkeeper Mouez Hassen was substituted off 

原生 ␠the␠bench␠and␠replaced␠by␠a␠25-year-old␠Tunis 

原文 ␠due␠to␠injury␠and␠replaced␠by␠Farouk␠Ben␠Mustaph

### A8701 ␠the↵␠for,␠and,␠he,␠too␠made␠was, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|↵|␠for|,|2 2 2 2
2|␠by␠a␠2|␠and|,|␠he|,|2 2 2 2
3|5-year-old␠Tunis|␠too|␠made|␠was|,|2 2 2 2

### A8702 ␠the␠the␠for␠and␠replaced␠to␠Stadium␠the␠by␠the.↵␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠the|␠for|␠and|1 1 1 1
2|␠by␠a␠2|␠replaced|␠to|␠Stadium|␠the|1 1 1 1
3|5-year-old␠Tunis|␠by|␠the|.↵|␠of|3 1 1 1

### B8701 ␠the␠after␠for.␠The␠was␠H␠of␠the␠for␠. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠after|␠for|.|2 1 1 1
2|␠by␠a␠2|␠The|␠was|␠H|␠of|2 1 1 1
3|5-year-old␠Tunis|␠the|␠for|␠|.|2 1 1 1

### B8702 ␠the␠the␠and␠the␠Tunis␠␠was␠the␠␠␠and␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠the|␠and|␠the|2 2 2 3
2|␠by␠a␠2|␠Tunis|␠|␠was|␠the|2 2 2 3
3|5-year-old␠Tunis|␠|␠|␠and|␠the|2 2 2 3

### C8701 ␠theensively␠for␠for␠the␠␠the.␠The␠goal␠was␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|ensively|␠for|␠for|1 1 1 1
2|␠by␠a␠2|␠the|␠|␠the|.|4 1 1 1
3|5-year-old␠Tunis|␠The|␠goal|␠was|␠were|4 1 1 1

### C8702 ␠the␠the␠the␠in␠the␠the␠position␠in␠the␠the␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠the|␠the|␠in|4 1 1 1
2|␠by␠a␠2|␠the|␠the|␠position|␠in|1 1 1 1
3|5-year-old␠Tunis|␠the|␠the|␠in|␠in|4 1 1 1

### D8701 ␠the␠the..␠Question...␠What␠what␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠the|.|.|2 3 3 3
2|␠by␠a␠2|␠Question|.|.|.|3 3 3 3
3|5-year-old␠Tunis|␠What|␠what|␠the|␠the|3 3 3 3

### D8702 ␠the␠the␠and␠to␠replace␠to␠and␠to␠and␠to␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠the|␠and|␠to|1 1 1 1
2|␠by␠a␠2|␠replace|␠to|␠and|␠to|1 1 1 1
3|5-year-old␠Tunis|␠and|␠to|␠and|␠and|1 1 1 1

### E8701 ␠the␠the␠for␠goal.␠the.␠for␠the␠the␠the.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠the|␠for|␠goal|2 1 1 1
2|␠by␠a␠2|.|␠the|.|␠for|1 1 1 1
3|5-year-old␠Tunis|␠the|␠the|␠the|.↵|1 1 1 1

### E8702 ␠the␠for␠of␠the␠␠game␠of␠the␠␠match␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠bench␠and␠replaced|␠the|␠for|␠of|␠the|1 1 1 1
2|␠by␠a␠2|␠|␠game|␠of|␠the|3 1 1 1
3|5-year-old␠Tunis|␠|␠match|␠of|␠the|3 1 1 1

## 35 GUM_vlog_covid-55 

输入 So, for example, I tested if I could drink alcohol, and I drank 

原生 ␠it.␠I␠was␠very␠intoxicated.␠I␠was␠very␠drunk. 

原文 ␠a␠Truly,␠and␠I␠can␠still␠taste␠the␠alcohol␠like␠burning

### A8701 ␠it.␠it.␠I␠I␠I␠I␠drank␠I␠drunk␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠it|.|␠it|.|2 1 2 1
2|␠very␠intoxicated.␠I|␠I|␠I|␠I|␠I|2 2 2 1
3|␠was␠very␠drunk.|␠drank|␠I|␠drunk|␠I|2 1 2 1

### A8702 ␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol␠alcohol 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠alcohol|␠alcohol|␠alcohol|␠alcohol|1 3 1 1
2|␠very␠intoxicated.␠I|␠alcohol|␠alcohol|␠alcohol|␠alcohol|3 3 1 1
3|␠was␠very␠drunk.|␠alcohol|␠alcohol|␠alcohol|␠alcohol|3 3 1 1

### B8701 ␠it.,.␠Can␠is␠the␠of␠the␠is␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠it|.|,|.|3 1 1 1
2|␠very␠intoxicated.␠I|␠Can|␠is|␠the|␠of|4 1 1 1
3|␠was␠very␠drunk.|␠the|␠is|␠the|␠of|3 1 1 1

### B8702 ␠alcohol,␠and了，␠I␠means了,,␠means了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠alcohol|,|␠and|了|2 2 2 3
2|␠very␠intoxicated.␠I|，|␠I|␠means|了|3 3 3 3
3|␠was␠very␠drunk.|,|,|␠means|了|3 3 3 3

### C8701 .␠amount.␠amount␠of␠I.␠were.␠I.␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|.|␠amount|.|␠amount|4 4 4 4
2|␠very␠intoxicated.␠I|␠of|␠I|.|␠were|4 4 4 1
3|␠was␠very␠drunk.|.|␠I|.|␠were|4 4 4 1

### C8702 ␠it␠it.␠a..␠is␠was␠b␠b␠was␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠it|␠it|.|␠a|4 1 1 1
2|␠very␠intoxicated.␠I|.|.|␠is|␠was|4 1 1 1
3|␠was␠very␠drunk.|␠b|␠b|␠was|␠a|4 1 1 1

### D8701 ␠it...␠I␠what␠I␠the␠alcohol␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠it|.|.|.|3 3 3 3
2|␠very␠intoxicated.␠I|␠I|␠what|␠I|␠the|3 3 3 3
3|␠was␠very␠drunk.|␠alcohol|␠the|␠a|␠the|3 3 3 3

### D8702 ␠alcohol␠alcohol␠alcohol␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠alcohol|␠alcohol|␠alcohol|␠and|4 1 1 1
2|␠very␠intoxicated.␠I|␠and|␠and|␠and|␠and|1 1 1 1
3|␠was␠very␠drunk.|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠it␠was␠alcohol␠alcohol..␠alcohol␠alcohol␠alcoholal␠alcohol␠alcohol 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠it|␠was|␠alcohol|␠alcohol|2 1 1 1
2|␠very␠intoxicated.␠I|.|.|␠alcohol|␠alcohol|1 1 1 1
3|␠was␠very␠drunk.|␠alcohol|al|␠alcohol|␠alcohol|1 1 1 1

### E8702 ␠it␠enough␠of␠that.␠it␠of␠that.␠it␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠it.␠I␠was|␠it|␠enough|␠of|␠that|3 3 3 3
2|␠very␠intoxicated.␠I|.|␠it|␠of|␠that|3 3 3 3
3|␠was␠very␠drunk.|.|␠it|␠of|␠that|3 3 3 3

## 36 GUM_vlog_hair-30 

输入 As I mentioned, one of the ingredients is pure honey, 

原生 ␠and␠I␠have␠been␠using␠it␠for␠years.␠I␠have␠been 

原文 ␠along␠with␠a␠lot␠more␠nutrient-dense␠botanicals␠and␠herbs

### A8701 ␠and␠it␠I␠that␠is␠is␠can,␠it␠be␠is␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠and|␠it|␠I|␠that|2 1 2 1
2|␠using␠it␠for␠years|␠is|␠is|␠can|,|2 2 2 2
3|.␠I␠have␠been|␠it|␠be|␠is|␠is|2 2 2 2

### A8702 ␠which␠to␠honey␠said␠was␠is␠is␠that␠honey␠to␠honey␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠which|␠to|␠honey|␠said|1 1 1 1
2|␠using␠it␠for␠years|␠was|␠is|␠is|␠that|1 1 1 1
3|.␠I␠have␠been|␠honey|␠to|␠honey|␠of|1 1 1 1

### B8701 ␠which␠is␠a␠of␠the.↵..␠.↵␠is␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠which|␠is|␠a|␠of|4 1 1 1
2|␠using␠it␠for␠years|␠the|.↵|.|.|1 1 1 1
3|.␠I␠have␠been|␠.↵|␠is|␠the|␠of|3 1 1 1

### B8702 ␠which␠I␠I␠the␠most,␠is␠the␠honey,␠which␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠which|␠I|␠I|␠the|2 2 2 3
2|␠using␠it␠for␠years|␠most|,|␠is|␠the|2 2 2 3
3|.␠I␠have␠been|␠honey|,|␠which|␠the|2 2 2 3

### C8701 ␠and␠which␠which␠are␠the␠␠a␠are␠of␠both␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠and|␠which|␠which|␠are|4 4 4 1
2|␠using␠it␠for␠years|␠the|␠|␠a|␠are|4 4 1 1
3|.␠I␠have␠been|␠of|␠both|␠and|,|4 4 1 1

### C8702 ␠which␠which␠which␠a␠honey␠is␠is␠the␠honey␠a␠is␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠which|␠which|␠which|␠a|4 4 4 1
2|␠using␠it␠for␠years|␠honey|␠is|␠is|␠the|4 1 1 1
3|.␠I␠have␠been|␠honey|␠a|␠is|␠a|4 1 1 1

### D8701 ␠and␠the␠a␠the␠honey␠the␠a␠the␠honey␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠and|␠the|␠a|␠the|3 3 3 3
2|␠using␠it␠for␠years|␠honey|␠the|␠a|␠the|3 3 3 3
3|.␠I␠have␠been|␠honey|␠the|␠the|␠the|3 3 3 3

### D8702 ␠and␠honey␠and␠and␠honey␠are␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠and|␠honey|␠and|␠and|4 1 1 1
2|␠using␠it␠for␠years|␠honey|␠are|␠and|␠and|1 1 1 1
3|.␠I␠have␠been|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠which␠which␠honey␠honey␠is?␠is␠honey␠honey␠the␠honey␠honey 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠which|␠which|␠honey|␠honey|2 1 1 1
2|␠using␠it␠for␠years|␠is|?|␠is|␠honey|1 1 1 1
3|.␠I␠have␠been|␠honey|␠the|␠honey|␠honey|1 1 1 1

### E8702 ␠which␠which␠of␠that␠is␠can␠of␠is␠of?↵↵␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠I␠have␠been|␠which|␠which|␠of|␠that|3 3 3 1
2|␠using␠it␠for␠years|␠is|␠can|␠of|␠is|3 3 3 3
3|.␠I␠have␠been|␠of|?↵↵|␠of|␠that|3 3 3 3

## 37 GUM_voyage_isfahan-44 

输入 One of the architectural masterpieces of Safavid Iranian architecture, 

原生 ␠the␠Shah␠Mosque␠(also␠known␠as␠the␠Shah␠Mosque␠of␠Shir 

原文 ␠this␠mosque␠is␠considered␠to␠be␠the␠most␠beautiful␠in␠Iran.

### A8701 ␠the␠the␠the␠is␠a␠a␠of␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠the|␠the|␠is|2 2 2 2
2|also␠known␠as␠the|␠a|␠a|␠of|␠of|2 2 2 2
3|␠Shah␠Mosque␠of␠Shir|␠the|␠of|␠of|␠of|2 2 2 2

### A8702 ␠the␠is␠is␠was␠largest␠of␠project␠of␠Shah␠of␠in␠Shah 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠is|␠is|␠was|2 1 1 1
2|also␠known␠as␠the|␠largest|␠of|␠project|␠of|1 1 1 1
3|␠Shah␠Mosque␠of␠Shir|␠Shah|␠of|␠in|␠Shah|4 1 1 1

### B8701 ␠the␠is␠is␠is␠the␠is,␠of␠the␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠is|␠is|␠is|4 1 1 1
2|also␠known␠as␠the|␠the|␠is|,|␠of|1 1 1 1
3|␠Shah␠Mosque␠of␠Shir|␠the|␠is|,|.|1 1 1 1

### B8702 ␠the␠the␠is␠the␠largest,␠is␠the␠most,␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠the|␠is|␠the|2 1 1 3
2|also␠known␠as␠the|␠largest|,|␠is|␠the|1 1 1 3
3|␠Shah␠Mosque␠of␠Shir|␠most|,|␠is|␠the|1 1 1 3

### C8701 ␠the␠is␠is␠is␠a␠a␠of␠of␠the␠of␠which␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠is|␠is|␠is|1 1 1 1
2|also␠known␠as␠the|␠a|␠a|␠of|␠of|1 1 1 1
3|␠Shah␠Mosque␠of␠Shir|␠the|␠of|␠which|␠of|1 1 1 1

### C8702 ␠the␠the␠the␠is␠a␠located␠the␠the␠city␠the␠in␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠the|␠the|␠is|4 1 1 1
2|also␠known␠as␠the|␠a|␠located|␠the|␠the|4 1 1 1
3|␠Shah␠Mosque␠of␠Shir|␠city|␠the|␠in|␠city|4 1 1 1

### D8701 ␠the␠the␠is␠is␠a␠the␠of␠the␠Saf␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠the|␠is|␠is|2 3 2 3
2|also␠known␠as␠the|␠a|␠the|␠of|␠the|3 3 3 3
3|␠Shah␠Mosque␠of␠Shir|␠Saf|␠the|␠of|␠the|3 3 3 3

### D8702 ␠the␠and␠and␠and␠are␠in␠and␠of␠the␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠and|␠and|␠and|4 1 1 1
2|also␠known␠as␠the|␠are|␠in|␠and|␠of|1 1 1 1
3|␠Shah␠Mosque␠of␠Shir|␠the|␠and|␠and|␠and|1 1 1 1

### E8701 ␠the␠the␠was␠architecture␠of␠of␠was␠complex␠ofern␠was␠architectural 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠the|␠was|␠architecture|2 1 1 1
2|also␠known␠as␠the|␠of|␠of|␠was|␠complex|1 1 1 1
3|␠Shah␠Mosque␠of␠Shir|␠of|ern|␠was|␠architectural|1 1 1 1

### E8702 ␠the␠is␠of␠the␠Shah␠is␠of␠the␠most␠nature␠ofest 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Shah␠Mosque␠(|␠the|␠is|␠of|␠the|3 3 1 1
2|also␠known␠as␠the|␠Shah|␠is|␠of|␠the|3 3 1 1
3|␠Shah␠Mosque␠of␠Shir|␠most|␠nature|␠of|est|3 3 3 3

## 38 GUM_bio_fillmore-21 

输入 These participants were called "cases" in his original paper, but later came to be known 

原生 ␠as␠"cases"␠in␠his␠later␠work.␠The␠term␠" 

原文 ␠as␠semantic␠roles␠or␠thematic␠relations,␠which␠are␠similar␠to␠theta

### A8701 ␠as␠as␠asも..␠(.␠(␠he␠as↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|も|2 2 2 1
2|␠in␠his␠later␠work|.|.|␠(|.|1 1 1 1
3|.␠The␠term␠"|␠(|␠he|␠as|↵↵|2 2 1 1

### A8702 ␠as␠as␠as␠of␠the.↵↵␠is.␠The.↵↵␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|␠of|1 1 1 1
2|␠in␠his␠later␠work|␠the|.↵↵|␠is|.|3 3 1 1
3|.␠The␠term␠"|␠The|.↵↵|␠is|␠of|3 3 1 1

### B8701 ␠as␠as␠as.␠The␠is,␠of␠the␠is␠is␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|.|1 1 1 1
2|␠in␠his␠later␠work|␠The|␠is|,|␠of|2 1 1 1
3|.␠The␠term␠"|␠the|␠is|␠is|␠is|2 1 1 1

### B8702 ␠as␠as␠were␠and␠were,␠were␠the,␠are␠are␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠were|␠and|3 2 2 3
2|␠in␠his␠later␠work|␠were|,|␠were|␠the|3 2 2 3
3|.␠The␠term␠"|,|␠are|␠are|␠and|2 2 2 3

### C8701 ␠as␠as␠as␠were,..␠were␠were␠of␠was␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|␠were|4 4 1 1
2|␠in␠his␠later␠work|,|.|.|␠were|4 1 1 1
3|.␠The␠term␠"|␠were|␠of|␠was|␠were|4 4 1 1

### C8702 ␠as␠as␠as␠as␠"␠".␠a.␠"␠was␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|␠as|4 1 1 1
2|␠in␠his␠later␠work|␠"|␠"|.|␠a|4 1 1 1
3|.␠The␠term␠"|.|␠"|␠was|␠a|4 1 1 1

### D8701 ␠as␠as␠as␠the␠"...".""" 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|␠the|3 3 2 3
2|␠in␠his␠later␠work|␠"|.|.|.|3 3 3 3
3|.␠The␠term␠"|".|"|"|"|3 3 3 3

### D8702 ␠as␠as␠and␠as.␠the␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠and|␠as|1 1 1 1
2|␠in␠his␠later␠work|.|␠the|␠and|␠and|1 1 1 1
3|.␠The␠term␠"|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠as␠as␠as.␠The␠what␠was␠is␠the␠the␠is␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|.|1 1 1 1
2|␠in␠his␠later␠work|␠The|␠what|␠was|␠is|2 1 1 1
3|.␠The␠term␠"|␠the|␠the|␠is|␠is|1 1 1 1

### E8702 ␠as␠as␠as␠as␠"␠who␠of␠the␠".↵↵␠of␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠as␠"cases"|␠as|␠as|␠as|␠as|3 3 3 3
2|␠in␠his␠later␠work|␠"|␠who|␠of|␠the|3 3 3 3
3|.␠The␠term␠"|␠|".↵↵|␠of|␠who|3 3 3 1

## 39 GUM_news_election-45 

输入 Shiu Ka-chun of the Social Welfare constituency defeated their opponents, hence the pan 

原生 -Asianist␠label.␠The␠party␠won␠1,0 

原文 -democrats'␠seats␠in␠the␠functional␠constituencies␠increased␠from␠

### A8701 -␠of␠of␠of␠the␠of␠of␠of␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|␠of|␠of|␠of|1 2 2 2
2|.␠The␠party␠won|␠the|␠of|␠of|␠of|2 2 2 2
3|␠1,0|␠of|␠of|␠of|␠of|2 2 2 2

### A8702 theon␠of␠campaign␠of␠the.↵↵␠in.␠↵↵␠campaign↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|theon|␠of|␠campaign|␠of|1 1 1 1
2|.␠The␠party␠won|␠the|.↵↵|␠in|.|1 1 1 1
3|␠1,0|␠|↵↵|␠campaign|↵↵|3 1 1 1

### B8701 -␠of␠of␠of␠the␠of␠of␠of␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|␠of|␠of|␠of|1 1 1 1
2|.␠The␠party␠won|␠the|␠of|␠of|␠of|1 1 1 1
3|␠1,0|␠of|␠of|␠of|␠of|1 1 1 1

### B8702 -,␠was␠and␠-␠are␠are␠and␠-␠-␠are␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|,|␠was|␠and|2 1 2 3
2|.␠The␠party␠won|␠-|␠are|␠are|␠and|3 2 2 3
3|␠1,0|␠-|␠-|␠are|␠the|2 2 2 3

### C8701 ␠of␠vote␠of␠were.␠by␠the␠were,␠the␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|␠of|␠vote|␠of|␠were|1 1 1 1
2|.␠The␠party␠won|.|␠by|␠the|␠were|4 1 1 1
3|␠1,0|,|␠the|␠the|␠were|4 1 1 1

### C8702 -..␠in␠the␠the's␠the's␠election's␠election 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|.|.|␠in|1 1 1 1
2|.␠The␠party␠won|␠the|␠the|'s|␠the|4 1 1 1
3|␠1,0|'s|␠election|'s|␠election|1 1 1 1

### D8701 -␠of..␠A...␠B␠B␠B␠B 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|␠of|.|.|2 3 3 3
2|.␠The␠party␠won|␠A|.|.|.|3 3 3 3
3|␠1,0|␠B|␠B|␠B|␠B|3 3 3 3

### D8702 -␠and␠of␠of␠the␠and␠of␠of␠the␠and␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|␠and|␠of|␠of|1 1 1 1
2|.␠The␠party␠won|␠the|␠and|␠of|␠of|1 1 1 1
3|␠1,0|␠the|␠and|␠and|␠of|1 1 1 1

### E8701 -␠of␠of␠party␠in␠the␠of␠party␠of␠of␠of␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|␠of|␠of|␠party|1 1 1 1
2|.␠The␠party␠won|␠in|␠the|␠of|␠party|1 1 1 1
3|␠1,0|␠of|␠of|␠of|␠party|1 1 1 1

### E8702 -␠of␠of␠that␠the␠who␠of␠the.␠who␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-Asianist␠label|-|␠of|␠of|␠that|1 1 1 1
2|.␠The␠party␠won|␠the|␠who|␠of|␠the|1 1 1 1
3|␠1,0|.|␠who|␠of|␠the|3 1 1 1

## 40 GUM_vlog_covid-18 

输入 So, I assumed oh that like maybe it was just like a sore 

原生 ␠spot␠or␠something␠like␠that,␠and␠I␠was␠like,␠" 

原文 ␠throat␠gotten␠because␠I␠didn't␠bother␠to␠you␠know␠blow␠dry

### A8701 ␠throat,␠or␠or␠maybe␠was␠it,␠or␠I␠I, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠throat|,|␠or|␠or|2 2 2 2
2|␠that,␠and␠I|␠maybe|␠was|␠it|,|2 1 2 1
3|␠was␠like,␠"|␠or|␠I|␠I|,|2 2 2 1

### A8702 ␠throat␠or␠thing␠or␠happened␠to␠what␠me␠because␠it␠but␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠throat|␠or|␠thing|␠or|1 3 1 1
2|␠that,␠and␠I|␠happened|␠to|␠what|␠me|1 3 1 1
3|␠was␠like,␠"|␠because|␠it|␠but|␠and|1 3 1 1

### B8701 ␠spot␠or,.␠I␠was,␠or␠I␠was,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠spot|␠or|,|.|1 1 1 1
2|␠that,␠and␠I|␠I|␠was|,|␠or|3 1 1 1
3|␠was␠like,␠"|␠I|␠was|,|,|3 1 1 1

### B8702 ␠spot,␠and,␠uh,␠it了,,␠it了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠spot|,|␠and|,|2 2 2 3
2|␠that,␠and␠I|␠uh|,|␠it|了|2 2 2 3
3|␠was␠like,␠"|,|,|␠it|了|3 3 2 3

### C8701 ,␠that␠or␠or,␠something␠a␠were,␠like␠a␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|,|␠that|␠or|␠or|4 4 4 4
2|␠that,␠and␠I|,|␠something|␠a|␠were|4 4 4 1
3|␠was␠like,␠"|,|␠like|␠a|␠were|4 4 4 4

### C8702 ␠spotness,␠a␠little␠a␠it␠a␠little␠a␠it␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠spot|ness|,|␠a|4 1 1 1
2|␠that,␠and␠I|␠little|␠a|␠it|␠a|4 1 1 1
3|␠was␠like,␠"|␠little|␠a|␠it|␠a|4 1 1 1

### D8701 ␠throat␠or,,␠and,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠throat|␠or|,|,|3 3 3 3
2|␠that,␠and␠I|␠and|,|,|,|3 3 3 3
3|␠was␠like,␠"|␠and|,|,|,|3 3 3 3

### D8702 ␠spot␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠spot|␠and|␠and|␠and|1 1 1 1
2|␠that,␠and␠I|␠and|␠and|␠and|␠and|1 1 1 1
3|␠was␠like,␠"|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠spotem␠thing␠thing␠that␠it␠thing␠thing␠thingthing␠thing␠thing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠spot|em|␠thing|␠thing|1 1 1 1
2|␠that,␠and␠I|␠that|␠it|␠thing|␠thing|1 1 1 1
3|␠was␠like,␠"|␠thing|thing|␠thing|␠thing|1 1 1 1

### E8702 ␠throat␠or␠or或者其他␠something␠thing␠or␠or␠something␠something␠that␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠spot␠or␠something␠like|␠throat|␠or|␠or|或者其他|3 3 3 3
2|␠that,␠and␠I|␠something|␠thing|␠or|␠or|3 3 3 3
3|␠was␠like,␠"|␠something|␠something|␠that|␠that|3 3 3 1

## 41 GUM_academic_mutation-3 

输入 Presented at the 2nd XoveTIC Congress, A Cor 

原生 uña,␠Spain,␠2017.↵The 

原文 uña,␠Spain,␠5–6␠September␠2

### A8701 u␠of␠of␠of␠the␠␠and,␠,␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|␠of|␠of|␠of|1 2 2 2
2|,␠20|␠the|␠|␠and|,|2 2 2 2
3|17.↵The|␠|,|␠of|,|2 2 2 2

### A8702 uS,,␠Barcelona,,,␠␠by,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|S|,|,|1 1 1 1
2|,␠20|␠Barcelona|,|,|,|4 1 1 1
3|17.↵The|␠|␠by|,|␠of|4 1 1 1

### B8701 u␠of,␠of␠the,,␠of␠the,,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|␠of|,|␠of|1 1 1 1
2|,␠20|␠the|,|,|␠of|1 1 1 1
3|17.↵The|␠the|,|,|␠of|1 1 1 1

### B8702 u,2␠and␠presented22␠the␠,22 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|,|2|␠and|2 2 2 3
2|,␠20|␠presented|2|2|␠the|3 3 3 3
3|17.↵The|␠|,|2|2|3 3 2 3

### C8701 u␠University␠was␠are␠the␠that␠to␠are␠to␠that␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|␠University|␠was|␠are|1 1 1 1
2|,␠20|␠the|␠that|␠to|␠are|4 4 1 1
3|17.↵The|␠to|␠that|␠the|␠are|4 1 1 1

### C8702 uo↵␠in␠Italy␠␠the␠the␠␠␠the␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|o|↵|␠in|1 1 1 1
2|,␠20|␠Italy|␠|␠the|␠the|4 1 1 1
3|17.↵The|␠|␠|␠the|␠a|4 1 1 1

### D8701 u↵↵␠a␠the␠↵↵␠a␠the␠↵↵↵↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|↵↵|␠a|␠the|2 3 3 3
2|,␠20|␠|↵↵|␠a|␠the|3 3 3 3
3|17.↵The|␠|↵↵|↵↵|␠the|3 3 3 3

### D8702 u␠and␠and␠of␠the␠and,␠in␠the␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|␠and|␠and|␠of|1 1 1 1
2|,␠20|␠the|␠and|,|␠in|1 1 1 1
3|17.↵The|␠the|␠and|␠and|␠and|1 1 1 1

### E8701 u␠is␠was␠approach␠to␠the␠to␠approach␠to␠to␠to␠approach 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|␠is|␠was|␠approach|1 1 1 1
2|,␠20|␠to|␠the|␠to|␠approach|1 1 1 1
3|17.↵The|␠to|␠to|␠to|␠approach|1 1 1 1

### E8702 u␠of␠of␠the␠European␠of␠of␠the␠European␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|uña,␠Spain|u|␠of|␠of|␠the|1 3 3 1
2|,␠20|␠European|␠of|␠of|␠the|3 3 3 1
3|17.↵The|␠European|␠of|␠of|␠the|3 3 3 1

## 42 GUM_news_election-24 

输入 The other two anti-establishment camp elects were Hui Chi-fung from the Democratic Party 

原生 ␠of␠the␠Hong␠Kong␠People␠and␠the␠Chinese␠Nationalist␠Party, 

原文 ␠and␠Tanya␠Chan␠of␠the␠Civic␠Party,␠both␠considered␠to

### A8701 ␠of␠and␠and␠and␠and,␠from␠from␠the␠the␠Party. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠and|2 2 2 2
2|␠People␠and␠the␠Chinese|␠and|,|␠from|␠from|2 2 2 2
3|␠Nationalist␠Party,|␠the|␠the|␠Party|.|2 2 2 2

### A8702 ␠of␠and␠and␠and␠Wong␠from␠from␠from␠the.↵↵.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠and|1 1 1 1
2|␠People␠and␠the␠Chinese|␠Wong|␠from|␠from|␠from|1 1 1 1
3|␠Nationalist␠Party,|␠the|.↵↵|.|.|3 1 1 1

### B8701 ␠of␠and␠and␠of␠the,,,␠and␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠of|1 1 1 1
2|␠People␠and␠the␠Chinese|␠the|,|,|,|2 1 1 1
3|␠Nationalist␠Party,|␠and|␠and|,|␠of|1 1 1 1

### B8702 ␠of␠and␠and␠and␠and␠from␠and␠from␠Taiwan␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠and|3 3 2 3
2|␠People␠and␠the␠Chinese|␠and|␠from|␠and|␠from|3 3 3 3
3|␠Nationalist␠Party,|␠Taiwan|␠and|␠and|␠and|3 3 3 3

### C8701 ␠of␠and␠the␠group␠of␠from␠from␠from␠from␠election␠the␠from 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠the|␠group|1 1 1 1
2|␠People␠and␠the␠Chinese|␠of|␠from|␠from|␠from|1 1 1 1
3|␠Nationalist␠Party,|␠from|␠election|␠the|␠from|4 1 1 1

### C8702 ␠of␠and␠and␠from␠the␠the␠T␠from␠the␠the.␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠from|4 1 1 1
2|␠People␠and␠the␠Chinese|␠the|␠the|␠T|␠from|4 1 1 1
3|␠Nationalist␠Party,|␠the|␠the|.|␠party|4 1 1 1

### D8701 ␠and␠and␠and␠and␠from␠from␠from␠from␠the... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠and|␠and|␠and|␠and|3 3 3 3
2|␠People␠and␠the␠Chinese|␠from|␠from|␠from|␠from|3 3 3 3
3|␠Nationalist␠Party,|␠the|.|.|.|3 3 3 3

### D8702 ␠of␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠and|1 1 1 1
2|␠People␠and␠the␠Chinese|␠and|␠and|␠and|␠and|1 1 1 1
3|␠Nationalist␠Party,|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠of␠and␠and␠party␠leader␠of..␠The␠the␠was␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠and|␠party|2 1 1 1
2|␠People␠and␠the␠Chinese|␠leader|␠of|.|.|1 1 1 1
3|␠Nationalist␠Party,|␠The|␠the|␠was|␠party|1 1 1 1

### E8702 ␠of␠and␠of␠and␠Tan␠candidate␠of␠the..↵↵␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠Hong␠Kong|␠of|␠and|␠of|␠and|1 1 1 1
2|␠People␠and␠the␠Chinese|␠Tan|␠candidate|␠of|␠the|1 1 1 1
3|␠Nationalist␠Party,|.|.↵↵|␠of|␠the|3 1 1 1

## 43 GUM_bio_hadid-12 

输入 He co-founded the left-liberal al-Ahali group in 1932, 

原生 ␠which␠was␠the␠first␠group␠to␠openly␠oppose␠the␠Nazi␠regime. 

原文 ␠a␠significant␠political␠organisation␠in␠the␠1930s

### A8701 ␠which␠he␠he␠the␠first␠was␠was␠of␠the␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠which|␠he|␠he|␠the|2 2 2 2
2|␠group␠to␠openly␠oppose|␠first|␠was|␠was|␠of|2 2 2 2
3|␠the␠Nazi␠regime.|␠the|␠to|␠to|␠to|2 2 2 2

### A8702 ␠which␠with␠and␠of␠the␠the␠were␠and␠the␠the␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠which|␠with|␠and|␠of|3 1 1 1
2|␠group␠to␠openly␠oppose|␠the|␠the|␠were|␠and|3 1 1 1
3|␠the␠Nazi␠regime.|␠the|␠the|␠and|␠of|3 1 1 1

### B8701 ␠which␠was␠the␠the␠first␠of␠of␠of␠the␠in,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠which|␠was|␠the|␠the|2 1 1 1
2|␠group␠to␠openly␠oppose|␠first|␠of|␠of|␠of|1 1 1 1
3|␠the␠Nazi␠regime.|␠the|␠in|,|.|2 1 1 1

### B8702 ␠which␠he␠which␠the␠main␠was␠was␠the␠first␠the␠and␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠which|␠he|␠which|␠the|3 3 3 3
2|␠group␠to␠openly␠oppose|␠main|␠was|␠was|␠the|2 2 2 3
3|␠the␠Nazi␠regime.|␠first|␠the|␠and|␠the|2 2 2 3

### C8701 ␠and␠which␠the␠was␠the␠chairman␠of␠in␠␠the␠the? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠and|␠which|␠the|␠was|4 1 1 1
2|␠group␠to␠openly␠oppose|␠the|␠chairman|␠of|␠in|4 1 1 1
3|␠the␠Nazi␠regime.|␠|␠the|␠the|?|4 1 1 1

### C8702 ␠which␠which␠was␠the␠first␠first␠the␠the␠first␠the␠to␠group 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠which|␠which|␠was|␠the|4 1 1 1
2|␠group␠to␠openly␠oppose|␠first|␠first|␠the|␠the|1 1 1 1
3|␠the␠Nazi␠regime.|␠first|␠the|␠to|␠group|4 1 1 1

### D8701 ␠and␠the␠a␠the␠group␠group␠group␠group␠in␠the␠in␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠and|␠the|␠a|␠the|3 3 3 3
2|␠group␠to␠openly␠oppose|␠group|␠group|␠group|␠group|3 3 3 3
3|␠the␠Nazi␠regime.|␠in|␠the|␠in|␠the|3 3 3 3

### D8702 ␠and␠the␠as␠and␠the␠group,␠in␠␠the␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠and|␠the|␠as|␠and|4 1 1 1
2|␠group␠to␠openly␠oppose|␠the|␠group|,|␠in|1 1 1 1
3|␠the␠Nazi␠regime.|␠|␠the|␠and|␠of|1 1 1 1

### E8701 ␠andering␠the␠party␠was␠the␠was␠party␠of␠the␠was␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠and|ering|␠the|␠party|2 1 1 1
2|␠group␠to␠openly␠oppose|␠was|␠the|␠was|␠party|1 1 1 1
3|␠the␠Nazi␠regime.|␠of|␠the|␠was|␠party|1 1 1 1

### E8702 ␠which␠of␠of␠the␠following␠who␠of␠the␠following␠who␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠which␠was␠the␠first|␠which|␠of|␠of|␠the|3 1 1 1
2|␠group␠to␠openly␠oppose|␠following|␠who|␠of|␠the|3 1 1 1
3|␠the␠Nazi␠regime.|␠following|␠who|␠of|␠the|3 1 1 1

## 44 GUM_bio_fillmore-19 

输入 In 1968, he published his theory of Case Grammar (Fillmore 1 

原生 968).␠In␠1970,␠he 

原文 968),␠which␠highlighted␠the␠fact␠that␠syntactic␠structure

### A8701 9␠␠␠2␠␠␠3␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|␠|␠|␠|1 1 1 1
2|␠In␠19|2|␠|␠|␠|2 2 2 2
3|70,␠he|3|␠|␠|␠|2 2 2 1

### A8702 9),),␠␠whichING␠was␠of␠the␠to␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|),|),|␠|1 1 1 1
2|␠In␠19|␠which|ING|␠was|␠of|3 1 1 1
3|70,␠he|␠the|␠to|␠the|␠the|3 3 1 1

### B8701 9),␠).␠The␠is,␠of␠the␠is␠is␠( 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|),|␠|).|1 1 1 1
2|␠In␠19|␠The|␠is|,|␠of|4 1 1 1
3|70,␠he|␠the|␠is|␠is|␠(|4 1 1 1

### B8702 91␠which␠and␠his,␠he␠the␠theory,␠which␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|1|␠which|␠and|2 2 2 3
2|␠In␠19|␠his|,|␠he|␠the|3 3 3 3
3|70,␠he|␠theory|,|␠which|␠the|2 2 3 3

### C8701 9),),)␠and␠that␠the␠were␠a␠a␠to␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|),|),|)|4 1 1 1
2|␠In␠19|␠and|␠that|␠the|␠were|4 4 1 1
3|70,␠he|␠a|␠a|␠to|␠were|4 4 4 1

### C8702 99␠),␠which␠which␠which␠the␠theory␠was␠proposed␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|9|␠|),|1 1 1 1
2|␠In␠19|␠which|␠which|␠which|␠the|4 4 4 1
3|70,␠he|␠theory|␠was|␠proposed|␠the|4 1 1 1

### D8701 9).␠a␠the␠The␠the␠a␠the␠a␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|).|␠a|␠the|3 3 3 3
2|␠In␠19|␠The|␠the|␠a|␠the|3 3 3 3
3|70,␠he|␠a|␠the|␠a|␠the|3 3 3 3

### D8702 9␠and␠and␠and␠␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|␠and|␠and|␠and|1 1 1 1
2|␠In␠19|␠|␠and|␠and|␠and|1 1 1 1
3|70,␠he|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 9),),),␠which␠which),␠theory␠of␠the)␠theory 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|),|),|),|1 1 1 1
2|␠In␠19|␠which|␠which|),|␠theory|1 1 1 1
3|70,␠he|␠of|␠the|)|␠theory|1 1 1 1

### E8702 9).).19␠of␠of␠the.␠were␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|968).|9|).|).|1|3 3 3 1
2|␠In␠19|9|␠of|␠of|␠the|3 3 3 1
3|70,␠he|.|␠were|␠of|␠that|3 3 3 3

## 45 GUM_whow_parachute-30 

输入 As you approach the Earth at, or close to, terminal velocity, you may 

原生 ␠notice␠that␠the␠air␠resistance␠is␠much␠greater␠than␠the␠force␠of 

原文 ␠wish␠to␠contemplate␠your␠past␠existence,␠and␠the␠possibility␠of␠a

### A8701 ␠notice␠experience␠experience␠a␠sensation␠sudden␠of␠of␠the␠the␠you. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠experience|␠experience|␠a|2 1 2 2
2|␠resistance␠is␠much␠greater|␠sensation|␠sudden|␠of|␠of|2 2 2 2
3|␠than␠the␠force␠of|␠the|␠the|␠you|.|2 2 2 1

### A8702 ␠notice␠the␠will␠a␠sensation␠to␠website␠a␠balloon␠the’s␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠the|␠will|␠a|3 3 1 1
2|␠resistance␠is␠much␠greater|␠sensation|␠to|␠website|␠a|1 3 1 1
3|␠than␠the␠force␠of|␠balloon|␠the|’s|␠the|1 3 1 1

### B8701 ␠notice␠feel␠feel␠of␠the␠yourself..␠The␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠feel|␠feel|␠of|3 1 1 1
2|␠resistance␠is␠much␠greater|␠the|␠yourself|.|.|4 1 1 1
3|␠than␠the␠force␠of|␠The|␠is|␠is|␠of|4 1 1 1

### B8702 ␠notice␠be␠feel␠to␠be␠␠feel␠the␠air␠␠feel␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠be|␠feel|␠to|1 3 2 3
2|␠resistance␠is␠much␠greater|␠be|␠|␠feel|␠the|2 2 2 3
3|␠than␠the␠force␠of|␠air|␠|␠feel|␠the|2 2 2 3

### C8701 ␠be␠a␠a␠are␠of␠a␠to␠are␠of␠of.␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠be|␠a|␠a|␠are|4 4 4 1
2|␠resistance␠is␠much␠greater|␠of|␠a|␠to|␠are|4 4 4 1
3|␠than␠the␠force␠of|␠of|␠of|.|␠are|4 4 4 4

### C8702 ␠notice␠feel␠be␠a␠sensation..␠a..␠you␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠feel|␠be|␠a|4 1 4 1
2|␠resistance␠is␠much␠greater|␠sensation|.|.|␠a|4 1 4 1
3|␠than␠the␠force␠of|.|.|␠you|␠a|4 1 1 1

### D8701 ␠notice␠feel␠experiencing␠the␠sensation␠of..␠The... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠feel|␠experiencing|␠the|3 3 3 3
2|␠resistance␠is␠much␠greater|␠sensation|␠of|.|.|3 3 3 3
3|␠than␠the␠force␠of|␠The|.|.|.|3 3 3 3

### D8702 ␠notice␠to␠and␠to␠yourself␠you␠and␠and␠you␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠to|␠and|␠to|1 1 1 1
2|␠resistance␠is␠much␠greater|␠yourself|␠you|␠and|␠and|1 1 1 1
3|␠than␠the␠force␠of|␠you|␠and|␠and|␠and|1 1 1 1

### E8701 ␠not␠the␠a␠the␠air␠your␠of␠a.␠the.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠not|␠the|␠a|␠the|4 1 1 1
2|␠resistance␠is␠much␠greater|␠air|␠your|␠of|␠a|1 1 1 1
3|␠than␠the␠force␠of|.|␠the|.|.|1 1 1 1

### E8702 ␠notice␠notice␠of␠that␠you␠you␠of␠that␠you␠you␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠notice␠that␠the␠air|␠notice|␠notice|␠of|␠that|3 3 3 3
2|␠resistance␠is␠much␠greater|␠you|␠you|␠of|␠that|3 3 3 3
3|␠than␠the␠force␠of|␠you|␠you|␠of|␠that|3 3 3 3

## 46 GUM_whow_parachute-41 

输入 Water landings: if you have successfully attached to a companion whose chute opens, keep in mind that both your arms may be 

原生 ␠in␠the␠air␠at␠the␠same␠time.␠If␠you␠have␠not 

原文 ␠broken␠or␠dislocated,␠and␠you␠may␠be␠unable␠to␠swim

### A8701 ␠attached␠in␠attached␠the␠the.␠you.␠You␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠attached|␠in|␠attached|␠the|2 1 2 2
2|␠the␠same␠time.|␠the|.|␠you|.|2 2 2 2
3|␠If␠you␠have␠not|␠You|␠you|␠you|␠you|2 2 2 1

### A8702 ␠attached␠to␠to␠the␠chute␠to␠chute’s␠chute.␠chute. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠attached|␠to|␠to|␠the|1 1 1 1
2|␠the␠same␠time.|␠chute|␠to|␠chute|’s|1 1 1 1
3|␠If␠you␠have␠not|␠chute|.|␠chute|.|1 1 1 1

### B8701 ␠in␠in,.␠If␠is␠the␠of␠the␠is␠landing, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|␠in|,|.|1 1 1 1
2|␠the␠same␠time.|␠If|␠is|␠the|␠of|4 1 1 1
3|␠If␠you␠have␠not|␠the|␠is|␠landing|,|1 1 1 1

### B8702 ␠attached␠attached␠you␠to␠your␠your␠you␠the␠chute␠chute␠you␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠attached|␠attached|␠you|␠to|3 2 2 1
2|␠the␠same␠time.|␠your|␠your|␠you|␠the|2 2 2 1
3|␠If␠you␠have␠not|␠chute|␠chute|␠you|␠the|2 2 2 1

### C8701 ␠in␠to␠to␠on␠the␠side.␠or,␠your␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|␠to|␠to|␠on|4 4 4 4
2|␠the␠same␠time.|␠the|␠side|.|␠or|4 4 4 1
3|␠If␠you␠have␠not|,|␠your|␠the|␠are|4 4 4 1

### C8702 ␠in␠in␠in␠in␠the␠the␠you␠position..␠you␠may 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|␠in|␠in|␠in|4 1 1 1
2|␠the␠same␠time.|␠the|␠the|␠you|␠position|4 1 4 1
3|␠If␠you␠have␠not|.|.|␠you|␠may|4 1 1 1

### D8701 ␠in␠to.␠the␠chute...␠the.␠in␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|␠to|.|␠the|3 3 3 3
2|␠the␠same␠time.|␠chute|.|.|.|3 3 3 3
3|␠If␠you␠have␠not|␠the|.|␠in|␠the|3 3 3 3

### D8702 ␠in␠in␠and␠to␠the␠and␠and␠and␠and␠to␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|␠in|␠and|␠to|4 1 1 1
2|␠the␠same␠time.|␠the|␠and|␠and|␠and|1 1 1 1
3|␠If␠you␠have␠not|␠and|␠to|␠and|␠to|1 1 1 1

### E8701 ␠ininged␠to␠the␠your␠your␠to␠the␠your␠your␠side 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|ing|ed|␠to|2 1 1 1
2|␠the␠same␠time.|␠the|␠your|␠your|␠to|1 1 1 1
3|␠If␠you␠have␠not|␠the|␠your|␠your|␠side|1 1 1 1

### E8702 ␠in␠to␠of␠the␠the␠chute.␠the␠chute␠may␠of␠should 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠air␠at|␠in|␠to|␠of|␠the|3 3 3 3
2|␠the␠same␠time.|␠the|␠chute|.|␠the|3 3 3 3
3|␠If␠you␠have␠not|␠chute|␠may|␠of|␠should|3 3 3 3

## 47 GUM_voyage_isfahan-20 

输入 From the Airport you can take cab for c. IRR 

原生 ␠=␠0.00000000 

原文 200,000␠to␠the␠city␠centre.

### A8701 ␠=␠␠of␠of␠the␠␠of␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠=|␠|␠of|␠of|1 1 2 2
2|0000|␠the|␠|␠of|␠of|2 2 2 2
3|0000|␠the|␠of|␠of|␠of|2 2 2 2

### A8702 ␠is␠the␠is␠of␠the␠to␠to␠of␠the␠the␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠is|␠the|␠is|␠of|3 3 1 1
2|0000|␠the|␠to|␠to|␠of|3 3 1 1
3|0000|␠the|␠the|␠to|␠of|3 3 1 1

### B8701 ␠is␠is␠␠of␠the␠is␠of␠of␠the␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠is|␠is|␠|␠of|1 1 1 1
2|0000|␠the|␠is|␠of|␠of|1 1 1 1
3|0000|␠the|␠is|␠is|␠of|1 1 1 1

### B8702 ␠is␠␠you␠the␠cost␠␠you␠the␠cost␠␠you␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠is|␠|␠you|␠the|3 3 2 3
2|0000|␠cost|␠|␠you|␠the|2 2 2 3
3|0000|␠cost|␠|␠you|␠the|3 2 2 3

### C8701 ␠of␠airport␠is␠are␠of␠I.␠are␠of␠of␠of␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠of|␠airport|␠is|␠are|4 4 1 1
2|0000|␠of|␠I|.|␠are|4 4 4 1
3|0000|␠of|␠of|␠of|␠are|4 4 4 1

### C8702 ␠iss␠the␠the␠the␠the␠the␠a.␠a␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠is|s|␠the|␠the|4 1 1 1
2|0000|␠the|␠the|␠the|␠a|4 1 1 1
3|0000|.|␠a|␠the|␠the|4 1 1 1

### D8701 .␠␠a␠the␠airport␠airport␠a␠the␠airport␠airport␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|.|␠|␠a|␠the|3 3 3 3
2|0000|␠airport|␠airport|␠a|␠the|3 3 3 3
3|0000|␠airport|␠airport|␠a|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠to␠the␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|␠and|␠and|␠and|␠to|1 1 1 1
2|0000|␠the|␠and|␠and|␠and|1 1 1 1
3|0000|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 .␠the␠is␠city.␠the␠city␠city␠is␠the␠city␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|.|␠the|␠is|␠city|1 1 1 1
2|0000|.|␠the|␠city|␠city|1 1 1 1
3|0000|␠is|␠the|␠city|␠city|1 1 1 1

### E8702 .␠to␠of␠the␠airport␠to␠of␠the␠airport␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠=␠0.|.|␠to|␠of|␠the|3 3 1 1
2|0000|␠airport|␠to|␠of|␠the|3 3 3 1
3|0000|␠airport|␠to|␠to|␠of|3 3 3 3

## 48 GUM_news_election-3 

输入 The Hong Kong legislative election was held on Sunday, with a record-breaking 

原生 ␠turnout␠of␠99.5%␠in␠the␠city. 

原文 ␠turnout␠of␠around␠2␠million␠voters␠and␠turnout␠rate␠of␠

### A8701 ␠turnout␠of␠turnout␠of␠people␠␠voters␠people...↵↵. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠of|␠turnout|␠of|2 2 2 2
2|9.5%|␠people|␠|␠voters|␠people|2 2 2 2
3|␠in␠the␠city.|.|.|.↵↵|.|2 2 2 2

### A8702 ␠turnout␠of␠number␠winning␠voters␠to.,␠what␠the␠is␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠of|␠number|␠winning|3 3 1 1
2|9.5%|␠voters|␠to|.|,|3 3 1 1
3|␠in␠the␠city.|␠what|␠the|␠is|␠was|3 3 1 1

### B8701 ␠turnout␠of␠of␠of␠voters␠voters␠voters␠of␠Hong␠of␠Hong␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠of|␠of|␠of|1 1 1 1
2|9.5%|␠voters|␠voters|␠voters|␠of|1 1 1 1
3|␠in␠the␠city.|␠Hong|␠of|␠Hong|␠of|4 1 1 1

### B8702 ␠turnout␠turnout␠turnout10␠1␠of␠voters␠␠voters1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠turnout|␠turnout|1|3 3 3 3
2|9.5%|0|␠|1|␠of|3 3 3 3
3|␠in␠the␠city.|␠voters|␠|␠voters|1|3 3 3 3

### C8701 ␠turnout␠number␠of␠were␠in.␠the␠were␠in␠the␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠number|␠of|␠were|4 1 1 1
2|9.5%|␠in|.|␠the|␠were|4 1 1 1
3|␠in␠the␠city.|␠in|␠the|␠the|␠were|4 1 1 1

### C8702 ␠turnout␠␠turnout␠turnout␠of␠of␠of␠the␠electorate␠people.␠population 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠|␠turnout|␠turnout|4 1 1 1
2|9.5%|␠of|␠of|␠of|␠the|4 4 1 1
3|␠in␠the␠city.|␠electorate|␠people|.|␠population|4 1 1 1

### D8701 ␠turnout␠of␠of.␠The..␠the␠election... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠of|␠of|.|3 3 3 3
2|9.5%|␠The|.|.|␠the|3 3 3 3
3|␠in␠the␠city.|␠election|.|.|.|3 3 3 3

### D8702 ␠turnout␠election␠and␠of␠␠voters␠and␠to␠elect␠the␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠election|␠and|␠of|1 1 1 1
2|9.5%|␠|␠voters|␠and|␠to|1 1 1 1
3|␠in␠the␠city.|␠elect|␠the|␠and|␠to|1 1 1 1

### E8701 ␠turnout␠of␠number␠coalition␠members␠people␠number␠party␠members␠number␠number␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠of|␠number|␠coalition|2 1 1 1
2|9.5%|␠members|␠people|␠number|␠party|1 1 1 1
3|␠in␠the␠city.|␠members|␠number|␠number|␠party|1 1 1 1

### E8702 ␠turnout␠number␠of␠the␠␠who␠of␠1␠voters␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠turnout␠of␠9|␠turnout|␠number|␠of|␠the|3 1 1 1
2|9.5%|␠|␠who|␠of|␠|3 1 1 1
3|␠in␠the␠city.|1|␠voters|␠of|␠the|3 1 1 1

## 49 GUM_vlog_covid-13 

输入 And the thing is, on Sunday night, I had gotten back from 

原生 ␠a␠trip␠to␠the␠United␠States,␠and␠I␠was␠in␠a 

原文 ␠work␠around␠9:00␠pm,␠so␠I␠took

### A8701 ␠a␠a␠a␠and␠uh␠a␠trip␠and␠uh␠and␠had␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠a|␠a|␠a|␠and|2 2 2 2
2|␠United␠States,␠and|␠uh|␠a|␠trip|␠and|2 2 2 2
3|␠I␠was␠in␠a|␠uh|␠and|␠had|␠and|2 2 2 2

### A8702 ␠my␠the␠and␠the␠uh␠and␠conference␠and␠uh␠my␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠my|␠the|␠and|␠the|4 3 1 1
2|␠United␠States,␠and|␠uh|␠and|␠conference|␠and|3 1 1 1
3|␠I␠was␠in␠a|␠uh|␠my|␠and|␠and|3 3 1 1

### B8701 ␠the␠and,␠and␠I␠was,,␠and␠was,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠the|␠and|,|␠and|2 1 1 1
2|␠United␠States,␠and|␠I|␠was|,|,|3 1 1 1
3|␠I␠was␠in␠a|␠and|␠was|,|␠of|3 1 1 1

### B8702 ␠my␠a␠and␠the␠uh␠and␠had␠and␠had␠had␠had了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠my|␠a|␠and|␠the|3 2 2 3
2|␠United␠States,␠and|␠uh|␠and|␠had|␠and|3 3 2 3
3|␠I␠was␠in␠a|␠had|␠had|␠had|了|2 2 2 3

### C8701 ␠the␠in␠and␠on,␠day␠and,␠and␠and␠and␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠the|␠in|␠and|␠on|4 1 1 1
2|␠United␠States,␠and|,|␠day|␠and|,|4 1 1 1
3|␠I␠was␠in␠a|␠and|␠and|␠and|␠were|4 4 1 4

### C8702 ␠a␠a␠in␠a␠trip␠a␠a␠a␠trip␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠a|␠a|␠in|␠a|4 1 1 1
2|␠United␠States,␠and|␠trip|␠a|␠a|␠a|4 1 1 1
3|␠I␠was␠in␠a|␠trip|␠a|␠a|␠a|4 1 1 1

### D8701 ␠a,,␠the,,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠a|,|,|␠the|3 3 3 3
2|␠United␠States,␠and|,|,|,|,|3 3 3 3
3|␠I␠was␠in␠a|␠and|,|,|,|3 3 3 3

### D8702 ␠a␠a␠and␠and␠I␠trip␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠a|␠a|␠and|␠and|4 1 1 1
2|␠United␠States,␠and|␠I|␠trip|␠and|␠and|1 1 1 1
3|␠I␠was␠in␠a|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠the␠the␠to␠to␠the␠the␠to␠conference␠and␠to␠conference␠conference 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠the|␠the|␠to|␠to|2 1 1 1
2|␠United␠States,␠and|␠the|␠the|␠to|␠conference|1 1 1 1
3|␠I␠was␠in␠a|␠and|␠to|␠conference|␠conference|1 1 1 1

### E8702 ␠a␠work␠of␠that.␠who␠of␠that?␠who␠was␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠trip␠to␠the|␠a|␠work|␠of|␠that|3 3 1 1
2|␠United␠States,␠and|.|␠who|␠of|␠that|3 3 3 1
3|␠I␠was␠in␠a|?|␠who|␠was|␠that|3 3 3 1

## 50 GUM_news_election-9 

输入 Other anti-establishment candidates elected in this district were localist camp's Cheng Chung-tai of Civic Passion, 

原生 ␠and␠the␠localist␠camp's␠Wang␠Sheng␠of␠the␠People 

原文 ␠pan-democracy␠camp's␠Kwok␠Ka-ki␠and␠Andrew

### A8701 ␠and␠the␠the␠and␠the␠of␠of␠of␠the.., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠and|␠the|␠the|␠and|2 2 2 2
2|␠camp's␠Wang␠Sh|␠the|␠of|␠of|␠of|2 2 2 2
3|eng␠of␠the␠People|␠the|.|.|,|2 2 2 2

### A8702 ␠who␠and␠and␠Cheng␠Chung␠the␠of␠of␠Civic␠the␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠who|␠and|␠and|␠Cheng|1 1 1 1
2|␠camp's␠Wang␠Sh|␠Chung|␠the|␠of|␠of|1 1 1 1
3|eng␠of␠the␠People|␠Civic|␠the|␠and|,|1 1 1 1

### B8701 ␠who␠and␠T␠of␠the␠were,␠of␠the␠and,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠who|␠and|␠T|␠of|2 1 1 1
2|␠camp's␠Wang␠Sh|␠the|␠were|,|␠of|2 1 1 1
3|eng␠of␠the␠People|␠the|␠and|,|,|2 1 1 1

### B8702 ␠who␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠who|␠and|␠and|␠and|4 3 2 3
2|␠camp's␠Wang␠Sh|␠and|␠and|␠and|␠and|3 3 3 3
3|eng␠of␠the␠People|␠and|␠and|␠and|␠and|3 3 3 3

### C8701 ␠and␠and␠Chen␠candidate␠of␠of␠of␠of␠of␠party␠of. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠and|␠and|␠Chen|␠candidate|4 1 1 1
2|␠camp's␠Wang␠Sh|␠of|␠of|␠of|␠of|1 1 1 1
3|eng␠of␠the␠People|␠of|␠party|␠of|.|4 1 1 1

### C8702 ␠a␠and␠and␠Liang␠Li␠of␠Liang␠Li.␠Party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠a|␠and|␠and|␠Li|4 1 1 1
2|␠camp's␠Wang␠Sh|ang|␠Li|␠of|␠Li|1 1 1 1
3|eng␠of␠the␠People|ang|␠Li|.|␠Party|1 1 1 1

### D8701 ␠and␠of,␠of␠the..,␠and.,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠and|␠of|,|␠of|3 3 3 3
2|␠camp's␠Wang␠Sh|␠the|.|.|,|3 3 3 3
3|eng␠of␠the␠People|␠and|.|,|,|3 3 3 3

### D8702 ␠and␠and␠and␠of␠the␠and,␠of␠the␠and␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠and|␠and|␠and|␠of|1 1 1 1
2|␠camp's␠Wang␠Sh|␠the|␠and|,|␠of|1 1 1 1
3|eng␠of␠the␠People|␠the|␠and|␠and|␠of|1 1 1 1

### E8701 ␠and␠and␠camp␠candidate␠Chen␠of␠Chen␠candidate..↵.␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠and|␠and|␠camp|␠candidate|2 1 1 1
2|␠camp's␠Wang␠Sh|␠Chen|␠of|␠Chen|␠candidate|1 1 1 1
3|eng␠of␠the␠People|.|.↵|.|␠party|1 1 1 1

### E8702 ␠who␠Wang␠of␠the␠People␠party␠of␠the␠Chinese␠won␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠localist|␠who|␠Wang|␠of|␠the|1 1 1 1
2|␠camp's␠Wang␠Sh|␠People|␠party|␠of|␠the|3 1 1 1
3|eng␠of␠the␠People|␠Chinese|␠won|␠of|␠the|1 1 1 1

## 51 GUM_bio_hadid-7 

输入 Her major works include the aquatic centre for the London 2012 Olympics, Michigan 

原生 ␠State␠University,␠and␠the␠University␠of␠Michigan.␠He␠has␠also 

原文 ␠State␠University's␠Broad␠Art␠Museum␠in␠the␠US,␠and␠the

### A8701 ␠State,,,␠and␠and␠and,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠State|,|,|,|2 2 2 2
2|␠the␠University␠of␠Michigan|␠and|␠and|␠and|,|2 2 2 2
3|.␠He␠has␠also|␠and|,|,|,|2 2 2 2

### A8702 ␠State,,,␠Michigan␠the␠and␠and␠the␠the.↵.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠State|,|,|,|1 1 1 1
2|␠the␠University␠of␠Michigan|␠Michigan|␠the|␠and|␠and|3 1 1 1
3|.␠He␠has␠also|␠the|␠the|.↵|.↵|1 1 1 1

### B8701 ␠State␠Museum,␠of␠which␠and,␠of␠the␠and,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠State|␠Museum|,|␠of|1 1 1 1
2|␠the␠University␠of␠Michigan|␠which|␠and|,|␠of|1 1 1 1
3|.␠He␠has␠also|␠the|␠and|,|␠of|1 1 1 1

### B8702 ␠State,␠the␠and␠.↵,␠and␠and␠.↵↵␠are␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠State|,|␠the|␠and|3 2 2 3
2|␠the␠University␠of␠Michigan|␠.↵|,|␠and|␠and|3 3 2 3
3|.␠He␠has␠also|␠.↵|↵|␠are|␠the|3 3 2 3

### C8701 ,␠University␠for,␠and␠and␠and,␠and␠and␠and␠for 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|,|␠University|␠for|,|1 1 1 1
2|␠the␠University␠of␠Michigan|␠and|␠and|␠and|,|4 1 1 1
3|.␠He␠has␠also|␠and|␠and|␠and|␠for|4 1 1 1

### C8702 ␠State␠and,␠the␠University␠␠the␠in␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠State|␠and|,|␠the|4 1 1 1
2|␠the␠University␠of␠Michigan|␠University|␠|␠the|␠in|4 1 1 1
3|.␠He␠has␠also|␠the|␠the|␠the|␠the|4 1 1 1

### D8701 ’s,,,␠and,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|’s|,|,|,|3 3 3 3
2|␠the␠University␠of␠Michigan|␠and|,|,|,|3 3 3 3
3|.␠He␠has␠also|␠and|,|,|,|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠and|␠and|␠and|␠and|1 1 1 1
2|␠the␠University␠of␠Michigan|␠and|␠and|␠and|␠and|1 1 1 1
3|.␠He␠has␠also|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠Stateake,,␠and␠theake,␠and␠the.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|␠State|ake|,|,|1 1 1 1
2|␠the␠University␠of␠Michigan|␠and|␠the|ake|,|1 1 1 1
3|.␠He␠has␠also|␠and|␠the|.|.|1 1 1 1

### E8702 ,␠of␠of␠the␠the␠of␠of␠the␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠State␠University,␠and|,|␠of|␠of|␠the|3 3 3 1
2|␠the␠University␠of␠Michigan|␠the|␠of|␠of|␠the|3 3 1 1
3|.␠He␠has␠also|␠of|␠of|␠of|␠of|3 1 1 1

## 52 GUM_vlog_covid-46 

输入 So, from there, I had gotten um a complete 180 and went from everything being like really heightened sense of taste and even the 

原生 ␠ability␠to␠taste,␠to␠being␠able␠to␠taste␠a␠lot␠more 

原文 ␠smell,␠because␠I␠remember␠I␠was␠gargling␠apple␠cider␠vinegar

### A8701 ␠ability␠the␠the,␠the␠to␠to␠to␠be␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠the|␠the|,|2 2 2 2
2|␠to␠being␠able␠to|␠the|␠to|␠to|␠to|2 2 2 2
3|␠taste␠a␠lot␠more|␠be|␠to|␠to|␠to|2 2 2 2

### A8702 ␠smell␠of␠stuff␠and␠really␠to␠was␠to␠uh␠to␠yeah␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠smell|␠of|␠stuff|␠and|3 3 1 1
2|␠to␠being␠able␠to|␠really|␠to|␠was|␠to|1 1 1 1
3|␠taste␠a␠lot␠more|␠uh|␠to|␠yeah|␠of|3 3 1 1

### B8701 ␠ability␠was,␠of␠course␠being␠to␠of␠to␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠was|,|␠of|1 1 1 1
2|␠to␠being␠able␠to|␠course|␠being|␠to|␠of|1 1 1 1
3|␠taste␠a␠lot␠more|␠to|␠to|␠to|␠of|1 1 1 1

### B8702 ␠ability,␠the␠the␠ability,␠to␠to␠taste␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|,|␠the|␠the|2 2 2 3
2|␠to␠being␠able␠to|␠ability|,|␠to|␠to|2 2 2 3
3|␠taste␠a␠lot␠more|␠taste|␠to|␠to|␠to|2 2 2 3

### C8701 ␠ability␠ability␠was␠were␠able␠to␠to␠were␠able␠able␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠ability|␠was|␠were|4 4 4 4
2|␠to␠being␠able␠to|␠able|␠to|␠to|␠were|4 4 4 4
3|␠taste␠a␠lot␠more|␠able|␠able|␠the|␠were|4 4 4 4

### C8702 ␠ability␠ability␠the␠a␠sense␠to␠to␠a␠sense␠a␠to␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠ability|␠the|␠a|4 1 4 1
2|␠to␠being␠able␠to|␠sense|␠to|␠to|␠a|4 1 1 1
3|␠taste␠a␠lot␠more|␠sense|␠a|␠to|␠a|4 1 4 1

### D8701 ␠ability␠of␠and␠the␠ability␠of␠and␠the␠ability␠of,␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠of|␠and|␠the|3 3 3 3
2|␠to␠being␠able␠to|␠ability|␠of|␠and|␠the|3 3 3 3
3|␠taste␠a␠lot␠more|␠ability|␠of|,|␠to|3 3 2 3

### D8702 ␠ability␠and␠and␠and␠to␠to␠and␠to␠and␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠and|␠and|␠and|4 1 1 1
2|␠to␠being␠able␠to|␠to|␠to|␠and|␠to|1 1 1 1
3|␠taste␠a␠lot␠more|␠and|␠and|␠and|␠to|1 1 1 1

### E8701 ␠ability␠the␠sense␠sense␠of␠of␠was␠sense␠of␠of␠was␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠the|␠sense|␠sense|2 1 1 1
2|␠to␠being␠able␠to|␠of|␠of|␠was|␠sense|1 1 1 1
3|␠taste␠a␠lot␠more|␠of|␠of|␠was|␠was|1 1 1 1

### E8702 ␠ability␠were␠of␠that,␠everything␠of␠that,␠were␠was␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠ability␠to␠taste,|␠ability|␠were|␠of|␠that|3 3 3 3
2|␠to␠being␠able␠to|,|␠everything|␠of|␠that|3 3 3 3
3|␠taste␠a␠lot␠more|,|␠were|␠was|␠that|3 3 3 3

## 53 GUM_vlog_hair-6 

输入 Um, it's not like super cold w- where I am just 

原生 ␠a␠little␠bit␠chilly,␠but␠I'm␠not␠really␠cold. 

原文 ␠yet,␠but␠it's␠getting␠there,␠so␠ignore␠my␠hair

### A8701 ␠a,␠and,␠and␠a␠I,␠I,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|,|␠and|,|2 2 2 2
2|,␠but␠I'm|␠and|␠a|␠I|,|2 2 2 2
3|␠not␠really␠cold.|␠I|,|,|,|2 2 2 1

### A8702 ␠sitting␠it␠what␠of␠what␠it??↵↵␠the␠answer␠the␠said␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠sitting|␠it|␠what|␠of|1 3 1 1
2|,␠but␠I'm|␠what|␠it|??↵↵|␠the|1 1 1 1
3|␠not␠really␠cold.|␠answer|␠the|␠said|␠of|3 3 1 1

### B8701 ␠a␠and,.␠I␠is␠is␠of␠the␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠and|,|.|1 1 1 1
2|,␠but␠I'm|␠I|␠is|␠is|␠of|3 1 1 1
3|␠not␠really␠cold.|␠the|␠is|,|.|1 1 1 1

### B8702 ␠a,␠it␠the␠question,␠it␠the␠question␠it␠it␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|,|␠it|␠the|2 2 2 3
2|,␠but␠I'm|␠question|,|␠it|␠the|2 2 2 3
3|␠not␠really␠cold.|␠question|␠it|␠it|␠the|2 2 2 1

### C8701 ␠a␠of␠a␠are␠of␠city␠a␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠of|␠a|␠are|4 4 4 4
2|,␠but␠I'm|␠of|␠city|␠a|␠are|4 1 1 1
3|␠not␠really␠cold.|␠of|␠of|␠a|␠are|4 1 1 1

### C8702 ␠a␠a␠is␠a␠a␠a.␠a␠a␠a.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠a|␠is|␠a|4 4 1 1
2|,␠but␠I'm|␠a|␠a|.|␠a|4 1 1 1
3|␠not␠really␠cold.|␠a|␠a|.|␠a|4 1 1 1

### D8701 ␠a␠cold..␠Can␠a␠a.␠be␠a?␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠cold|.|.|3 3 3 3
2|,␠but␠I'm|␠Can|␠a|␠a|.|3 3 3 3
3|␠not␠really␠cold.|␠be|␠a|?|␠a|3 3 3 3

### D8702 ␠a␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠and|␠and|␠and|1 1 1 1
2|,␠but␠I'm|␠and|␠and|␠and|␠and|1 1 1 1
3|␠not␠really␠cold.|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠a␠the␠it␠it's␠the␠it␠it's␠the␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠the|␠it|␠it|1 1 1 1
2|,␠but␠I'm|'s|␠the|␠it|␠it|1 1 1 1
3|␠not␠really␠cold.|'s|␠the|␠it|␠it|1 1 1 1

### E8702 ␠a␠now␠of␠that.␠thing␠of␠that.␠thing␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠little␠bit␠chilly|␠a|␠now|␠of|␠that|3 3 3 1
2|,␠but␠I'm|.|␠thing|␠of|␠that|3 3 3 3
3|␠not␠really␠cold.|.|␠thing|␠of|␠that|3 3 3 3

## 54 GUM_fiction_wedding-33 

输入 He soon came back and gave me the good news that I actually hadn’t overslept; all 

原生 ␠the␠work␠I␠had␠done␠was␠just␠fine.␠I␠was␠so 

原文 ␠I’d␠done␠was␠miss␠breakfast:␠they␠hadn’t␠wanted␠to

### A8701 ␠the␠the␠was␠had␠been␠to␠to␠the␠the␠day␠was␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠the|␠the|␠was|␠had|2 2 2 2
2|␠done␠was␠just␠fine|␠been|␠to|␠to|␠the|2 2 2 2
3|.␠I␠was␠so|␠the|␠day|␠was|␠was|2 2 2 2

### A8702 ␠was␠the␠had␠had␠been␠to␠had␠the␠had␠to␠hotel␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠was|␠the|␠had|␠had|3 1 1 1
2|␠done␠was␠just␠fine|␠been|␠to|␠had|␠the|3 3 1 1
3|.␠I␠was␠so|␠had|␠to|␠hotel|␠the|3 3 1 1

### B8701 ␠the␠was␠was␠of␠the␠was␠being.␠The␠was␠was␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠the|␠was|␠was|␠of|1 1 1 1
2|␠done␠was␠just␠fine|␠the|␠was|␠being|.|1 1 1 1
3|.␠I␠was␠so|␠The|␠was|␠was|␠of|4 1 1 1

### B8702 ␠my␠all␠I␠the␠day␠had␠had了␠to␠␠was了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠my|␠all|␠I|␠the|3 2 2 3
2|␠done␠was␠just␠fine|␠day|␠had|␠had|了|2 2 2 3
3|.␠I␠was␠so|␠to|␠|␠was|了|2 3 2 3

### C8701 ␠of␠of␠was␠were␠in␠of.␠were␠of␠of␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠of|␠of|␠was|␠were|4 4 4 4
2|␠done␠was␠just␠fine|␠in|␠of|.|␠were|4 4 4 4
3|.␠I␠was␠so|␠of|␠of|␠the|␠were|4 1 4 1

### C8702 ␠my␠I␠had␠had␠was␠was␠was␠a␠good␠a.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠my|␠I|␠had|␠had|4 1 1 1
2|␠done␠was␠just␠fine|␠was|␠was|␠was|␠a|4 1 1 1
3|.␠I␠was␠so|␠good|␠a|.|␠a|4 1 1 1

### D8701 ␠the␠was␠the␠the␠time␠was␠the␠the␠time␠was␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠the|␠was|␠the|␠the|3 3 3 3
2|␠done␠was␠just␠fine|␠time|␠was|␠the|␠the|3 3 3 3
3|.␠I␠was␠so|␠time|␠was|␠the|␠the|3 3 3 3

### D8702 ␠of␠the␠and␠to␠my␠had␠and␠had␠to␠to␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠of|␠the|␠and|␠to|1 1 1 1
2|␠done␠was␠just␠fine|␠my|␠had|␠and|␠had|1 1 1 1
3|.␠I␠was␠so|␠to|␠to|␠and|␠to|1 1 1 1

### E8701 ␠the␠the␠was␠things␠were␠were␠were␠things␠were␠the␠was␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠the|␠the|␠was|␠things|1 1 1 1
2|␠done␠was␠just␠fine|␠were|␠were|␠were|␠things|1 1 1 1
3|.␠I␠was␠so|␠were|␠the|␠was|␠were|1 1 1 1

### E8702 ␠the␠of␠of␠the.␠were␠were␠were.␠were␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠work␠I␠had|␠the|␠of|␠of|␠the|3 3 3 1
2|␠done␠was␠just␠fine|.|␠were|␠were|␠were|3 3 3 3
3|.␠I␠was␠so|.|␠were|␠of|␠that|3 3 3 1

## 55 GUM_letter_marcie2-31 

输入 It's funny how so many people remarked, "How Oh 

原生 -so-soft,␠how␠soft,␠how␠soft,␠how␠soft 

原文 ␠what␠a␠good␠girl␠you␠are,␠you␠went␠to␠church."

### A8701 -so!!",␠when␠I␠I␠I'm␠I␠was␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-so|!|!"|,|2 2 2 2
2|␠how␠soft,␠how|␠when|␠I|␠I|␠I|2 2 2 2
3|␠soft,␠how␠soft|'m|␠I|␠was|␠I|2 1 2 1

### A8702 -so␠you!"␠the␠way␠the␠is␠the␠way␠operator␠site␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-so|␠you|!"|␠the|1 1 1 1
2|␠how␠soft,␠how|␠way|␠the|␠is|␠the|3 3 1 1
3|␠soft,␠how␠soft|␠way|␠operator|␠site|␠of|3 3 1 1

### B8701 -so?",!"␠I␠is,␠of␠course␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-so|?"|,|!"|1 1 1 1
2|␠how␠soft,␠how|␠I|␠is|,|␠of|3 1 1 1
3|␠soft,␠how␠soft|␠course|␠is|,|.|1 1 1 1

### B8702 -,␠"!␠"␠when␠when␠to␠me,␠but␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-|,|␠"|!|2 2 2 3
2|␠how␠soft,␠how|␠"|␠when|␠when|␠to|2 2 2 3
3|␠soft,␠how␠soft|␠me|,|␠but|␠to|2 3 2 3

### C8701 ,!"␠it␠are,␠my␠to␠are,... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|,|!"|␠it|␠are|4 4 4 4
2|␠how␠soft,␠how|,|␠my|␠to|␠are|4 4 4 4
3|␠soft,␠how␠soft|,|.|.|.|4 4 4 4

### C8702 -so!␠is␠is␠a␠a.␠a.␠a.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-so|!|␠is|␠is|1 1 1 1
2|␠how␠soft,␠how|␠a|␠a|.|␠a|4 1 1 1
3|␠soft,␠how␠soft|.|␠a|.|␠a|4 1 1 1

### D8701 -!!!␠I␠the!"␠the␠other..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-|!|!|!|3 3 3 3
2|␠how␠soft,␠how|␠I|␠the|!"|␠the|3 3 3 3
3|␠soft,␠how␠soft|␠other|.|.|␠the|3 3 3 3

### D8702 -!"␠and␠to␠say␠me␠and␠to␠my␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-|!"|␠and|␠to|1 1 1 1
2|␠how␠soft,␠how|␠say|␠me|␠and|␠to|1 1 1 1
3|␠soft,␠how␠soft|␠my|␠and|␠and|␠to|1 1 1 1

### E8701 -so?"?"!"␠How␠what?"?"␠How␠what?"?" 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-so|?"|?"|!"|1 1 1 1
2|␠how␠soft,␠how|␠How|␠what|?"|?"|1 1 1 1
3|␠soft,␠how␠soft|␠How|␠what|?"|?"|1 1 1 1

### E8702 -!"!␠that␠I␠when␠of␠that.␠myself␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|-so-soft,|-|!"|!|␠that|1 3 1 1
2|␠how␠soft,␠how|␠I|␠when|␠of|␠that|3 3 1 1
3|␠soft,␠how␠soft|.|␠myself|␠of|␠that|3 3 3 1

## 56 GUM_vlog_covid-32 

输入 And I remember at one point I checked my temperature's only like 98.7, but 

原生 ␠I␠was␠like,␠"Oh,␠I'm␠not␠feeling␠well 

原文 ␠at␠another␠point␠it␠was␠like␠101␠or␠something

### A8701 ␠I␠was␠I␠I␠was␠I␠was␠I␠was␠I␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠I|␠was|␠I|␠I|2 1 2 2
2|␠"Oh,␠I|␠was|␠I|␠was|␠I|2 2 2 2
3|'m␠not␠feeling␠well|␠was|␠I|␠I|␠I|2 2 2 2

### A8702 ␠uh␠my␠it␠me␠checked␠it␠said␠the␠temperature␠to␠yeah␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠uh|␠my|␠it|␠me|3 1 1 1
2|␠"Oh,␠I|␠checked|␠it|␠said|␠the|1 3 1 1
3|'m␠not␠feeling␠well|␠temperature|␠to|␠yeah|␠the|1 3 1 1

### B8701 ␠I␠was␠was␠was␠just␠and␠␠of␠course␠and␠and. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠I|␠was|␠was|␠was|3 1 1 1
2|␠"Oh,␠I|␠just|␠and|␠|␠of|1 1 1 1
3|'m␠not␠feeling␠well|␠course|␠and|␠and|.|1 1 1 1

### B8702 ␠I␠I␠it␠I␠was,␠it了,␠I␠it了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠I|␠I|␠it|␠I|2 2 2 3
2|␠"Oh,␠I|␠was|,|␠it|了|2 2 2 3
3|'m␠not␠feeling␠well|,|␠I|␠it|了|3 3 3 3

### C8701 ␠of␠then␠was␠are␠like␠like␠a␠were␠able␠of␠and␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠of|␠then|␠was|␠are|4 4 4 1
2|␠"Oh,␠I|␠like|␠like|␠a|␠were|4 4 4 4
3|'m␠not␠feeling␠well|␠able|␠of|␠and|␠were|4 4 4 4

### C8702 ␠I␠then␠I␠awoke␠a␠it␠a␠little␠␠I␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠I|␠then|␠I|␠a|4 1 4 1
2|␠"Oh,␠I|woke|␠a|␠it|␠a|1 1 1 1
3|'m␠not␠feeling␠well|␠little|␠|␠I|␠a|4 1 1 1

### D8701 ␠I␠was␠like␠the␠␠was␠␠high.... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠I|␠was|␠like|␠the|3 3 3 3
2|␠"Oh,␠I|␠|␠was|␠|␠high|3 3 3 3
3|'m␠not␠feeling␠well|.|.|.|.|3 3 3 3

### D8702 ␠it␠it␠and␠was␠like␠and␠and␠to␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠it|␠it|␠and|␠was|1 1 1 1
2|␠"Oh,␠I|␠like|␠and|␠and|␠to|1 1 1 1
3|'m␠not␠feeling␠well|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠it␠my␠was␠it␠was␠my␠was␠it␠was␠my␠was␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠it|␠my|␠was|␠it|2 1 1 1
2|␠"Oh,␠I|␠was|␠my|␠was|␠it|1 1 1 1
3|'m␠not␠feeling␠well|␠was|␠my|␠was|␠it|1 1 1 1

### E8702 ␠I␠I␠of␠that␠I␠it␠was␠that␠I␠something␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠was␠like,|␠I|␠I|␠of|␠that|3 3 3 1
2|␠"Oh,␠I|␠I|␠it|␠was|␠that|3 3 3 3
3|'m␠not␠feeling␠well|␠I|␠something|␠of|␠that|3 3 3 3

## 57 GUM_vlog_covid-48 

输入 So, for example, if you can see my Bath and Body Works candle, I try to smell that every morning 

原生 .␠I␠don't␠know␠if␠it's␠because␠it's␠a 

原文 ␠to␠see␠if␠my␠change␠in␠smell␠changes,␠and␠I␠have

### A8701 .,␠so,␠what␠I␠can,␠can␠I␠can?↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|,|␠so|,|2 1 2 2
2|␠know␠if␠it's|␠what|␠I|␠can|,|2 2 2 2
3|␠because␠it's␠a|␠can|␠I|␠can|?↵|2 2 2 2

### A8702 ␠before␠to!I␠me␠myself␠my␠candle␠me␠myself␠me␠candle␠me 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|␠before|␠to|!I|␠me|1 1 1 1
2|␠know␠if␠it's|␠myself|␠my|␠candle|␠me|1 1 1 1
3|␠because␠it's␠a|␠myself|␠me|␠candle|␠me|1 1 1 1

### B8701 .␠and␠I.␠I␠is,␠of␠the␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|␠and|␠I|.|1 1 1 1
2|␠know␠if␠it's|␠I|␠is|,|␠of|3 1 1 1
3|␠because␠it's␠a|␠the|␠is|,|.|1 1 1 1

### B8702 ␠to,␠you␠the,,␠I␠the,,␠to, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|␠to|,|␠you|␠the|2 2 2 3
2|␠know␠if␠it's|,|,|␠I|␠the|2 2 2 3
3|␠because␠it's␠a|,|,|␠to|,|2 2 2 3

### C8701 ...␠are␠you␠they␠a␠are␠they␠they␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|.|.|␠are|4 4 4 1
2|␠know␠if␠it's|␠you|␠they|␠a|␠are|4 4 1 1
3|␠because␠it's␠a|␠they|␠they|␠a|␠are|4 4 4 1

### C8702 ..␠because␠the␠scent.␠I␠the␠scent␠it␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|.|␠because|␠the|4 1 4 1
2|␠know␠if␠it's|␠scent|.|␠I|␠the|4 1 1 1
3|␠because␠it's␠a|␠scent|␠it|␠the|␠the|4 1 4 1

### D8701 ..␠I␠the␠first␠to␠a␠the␠first␠to.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|.|␠I|␠the|3 3 3 3
2|␠know␠if␠it's|␠first|␠to|␠a|␠the|3 3 3 3
3|␠because␠it's␠a|␠first|␠to|.|␠the|3 3 3 3

### D8702 ␠and␠to␠and␠to␠and␠to␠and␠to␠and␠to␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|␠and|␠to|␠and|␠to|1 1 1 1
2|␠know␠if␠it's|␠and|␠to|␠and|␠to|1 1 1 1
3|␠because␠it's␠a|␠and|␠to|␠and|␠to|1 1 1 1

### E8701 .inging␠morning.ing␠morning␠morning.ing␠morning␠morning 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|ing|ing|␠morning|2 1 1 1
2|␠know␠if␠it's|.|ing|␠morning|␠morning|1 1 1 1
3|␠because␠it's␠a|.|ing|␠morning|␠morning|1 1 1 1

### E8702 .␠before␠to␠that.␠it␠of␠that.␠it␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I␠don't|.|␠before|␠to|␠that|3 3 3 3
2|␠know␠if␠it's|.|␠it|␠of|␠that|3 3 3 3
3|␠because␠it's␠a|.|␠it|␠of|␠that|3 3 3 3

## 58 GUM_voyage_isfahan-13 

输入 They were allocated land and rebuilt a prosperous community that was a key part 

原生 ␠of␠the␠city’s␠development.␠The␠community␠was␠named␠after␠the 

原文 ␠of␠an␠Armenian␠trade␠network␠extending␠from␠Singapore␠and␠India␠to␠Venice

### A8701 ␠of␠of␠of␠of␠the␠the␠growth's␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠of|␠of|2 2 2 2
2|␠development.␠The␠community|␠the|␠the|␠growth|'s|2 2 2 2
3|␠was␠named␠after␠the|␠of|␠of|␠of|␠of|2 2 2 2

### A8702 ␠of␠of␠in␠of␠the␠the␠in.↵↵␠era␠of␠project␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠in|␠of|1 3 1 1
2|␠development.␠The␠community|␠the|␠the|␠in|.↵↵|3 1 1 1
3|␠was␠named␠after␠the|␠era|␠of|␠project|␠of|3 1 1 1

### B8701 ␠of␠of␠of␠of␠the␠of.↵↵␠of␠the␠of's␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠of|␠of|1 1 1 1
2|␠development.␠The␠community|␠the|␠of|.↵↵|␠of|2 1 1 1
3|␠was␠named␠after␠the|␠the|␠of|'s|␠of|1 1 1 1

### B8702 ␠of␠of␠of␠of␠the,the␠the␠development␠of␠era␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠of|␠of|3 2 3 3
2|␠development.␠The␠community|␠the|,|the|␠the|3 3 3 3
3|␠was␠named␠after␠the|␠development|␠of|␠era|␠the|3 3 3 3

### C8701 ␠of␠of␠of␠were␠of␠the␠of␠were␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠of|␠were|4 4 1 1
2|␠development.␠The␠community|␠of|␠the|␠of|␠were|4 1 1 1
3|␠was␠named␠after␠the|␠of|␠of|␠of|␠of|4 1 1 1

### C8702 ␠of␠of␠the␠the␠citys's␠movement␠towards␠towards␠toward␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠the|␠the|4 1 1 1
2|␠development.␠The␠community|␠city|s|'s|␠movement|4 1 1 1
3|␠was␠named␠after␠the|␠towards|␠towards|␠toward|␠the|4 1 1 1

### D8701 ␠of␠the's␠the␠city␠of.␠the␠city␠the↵↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠the|'s|␠the|3 3 3 3
2|␠development.␠The␠community|␠city|␠of|.|␠the|3 3 3 3
3|␠was␠named␠after␠the|␠city|␠the|↵↵|␠the|3 3 3 3

### D8702 ␠of␠in␠of␠of␠the␠development␠and␠and␠of␠and␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠in|␠of|␠of|1 1 1 1
2|␠development.␠The␠community|␠the|␠development|␠and|␠and|1 1 1 1
3|␠was␠named␠after␠the|␠of|␠and|␠and|␠of|1 1 1 1

### E8701 ␠of␠of␠of␠development␠in␠the␠of␠development␠in␠of␠of␠period 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠of|␠development|1 1 1 1
2|␠development.␠The␠community|␠in|␠the|␠of|␠development|1 1 1 1
3|␠was␠named␠after␠the|␠in|␠of|␠of|␠period|1 1 1 1

### E8702 ␠of␠of␠of␠of␠the␠history␠of␠the␠city␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠city’s|␠of|␠of|␠of|␠of|3 3 3 1
2|␠development.␠The␠community|␠the|␠history|␠of|␠the|3 3 1 1
3|␠was␠named␠after␠the|␠city|␠of|␠of|␠the|3 3 1 1

## 59 GUM_bio_fillmore-37 

输入 His legacy continues with his many notable students, including Adele Goldberg, Laura Michaelis, Christopher 

原生 ␠R.␠Smith,␠and␠many␠others.␠He␠was␠a␠member 

原文 ␠Johnson,␠Miriam␠R.␠L.␠Petruck,␠Len

### A8701 ␠R,,,␠and␠and,,␠and␠and␠as, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|,|,|2 2 2 2
2|␠and␠many␠others.|␠and|␠and|,|,|2 2 2 2
3|␠He␠was␠a␠member|␠and|␠and|␠as|,|2 2 2 2

### A8702 ␠Martin,,,␠and␠and␠and␠and␠David.↵↵.↵.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠Martin|,|,|,|1 1 1 1
2|␠and␠many␠others.|␠and|␠and|␠and|␠and|3 1 1 1
3|␠He␠was␠a␠member|␠David|.↵↵|.↵|.↵|1 1 1 1

### B8701 ␠R,,,␠and␠and,,␠and␠and,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|,|,|2 1 1 1
2|␠and␠many␠others.|␠and|␠and|,|,|2 1 1 1
3|␠He␠was␠a␠member|␠and|␠and|,|,|3 1 1 1

### B8702 ␠R,␠and,␠most,␠many␠the␠students␠his␠who. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|␠and|,|2 2 2 3
2|␠and␠many␠others.|␠most|,|␠many|␠the|3 2 2 3
3|␠He␠was␠a␠member|␠students|␠his|␠who|.|2 2 2 3

### C8701 ␠R,,,␠and,␠and,␠and␠among␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|,|,|1 1 1 1
2|␠and␠many␠others.|␠and|,|␠and|,|4 1 1 1
3|␠He␠was␠a␠member|␠and|␠among|␠and|,|4 4 1 1

### C8702 ␠R,,␠and␠many␠.␠David␠is␠␠has␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|,|␠and|4 1 1 1
2|␠and␠many␠others.|␠many|␠|.|␠David|4 1 1 1
3|␠He␠was␠a␠member|␠is|␠|␠has|␠is|4 1 1 1

### D8701 ␠R,,,␠and,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|,|,|2 3 2 3
2|␠and␠many␠others.|␠and|,|,|,|3 3 2 3
3|␠He␠was␠a␠member|␠and|,|,|,|3 3 2 3

### D8702 ␠R,,,␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|,|,|1 1 1 1
2|␠and␠many␠others.|␠and|␠and|␠and|␠and|1 1 1 1
3|␠He␠was␠a␠member|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠R,␠Christopher,␠and␠and,,␠and␠and.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|,|␠Christopher|,|1 1 1 1
2|␠and␠many␠others.|␠and|␠and|,|,|2 1 1 1
3|␠He␠was␠a␠member|␠and|␠and|.|.|2 1 1 1

### E8702 ␠R␠and,␠and␠many␠who␠of␠whoA␠who␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠R.␠Smith,|␠R|␠and|,|␠and|3 3 1 1
2|␠and␠many␠others.|␠many|␠who|␠of|␠who|3 3 1 1
3|␠He␠was␠a␠member|A|␠who|␠of|␠the|3 3 3 1

## 60 GUM_news_election-17 

输入 Other pro-Beijing candidates elected in this constituency were Gary Chan of 

原生 ␠the␠New␠Democratic␠Party␠and␠the␠Chinese␠Communist␠Party,␠and␠the 

原文 ␠DAB␠and␠Eunice␠Yung␠of␠New␠People's

### A8701 ␠the␠the␠the,␠and␠Democratic␠party␠party,␠for␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠the|␠the|,|2 2 2 2
2|␠and␠the␠Chinese␠Communist|␠and|␠Democratic|␠party|␠party|2 2 2 2
3|␠Party,␠and␠the|,|␠for|␠of|␠of|2 2 2 2

### A8702 ␠the␠and␠and,␠the␠and␠of␠of␠the␠and␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠and|␠and|,|1 1 1 1
2|␠and␠the␠Chinese␠Communist|␠the|␠and|␠of|␠of|2 1 1 1
3|␠Party,␠and␠the|␠the|␠and|␠and|,|1 1 1 1

### B8701 ␠the␠District,␠and␠theu␠Tan␠of␠the␠County.↵.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠District|,|␠and|2 1 1 1
2|␠and␠the␠Chinese␠Communist|␠the|u|␠Tan|␠of|2 1 1 1
3|␠Party,␠and␠the|␠the|␠County|.↵|.↵|4 1 1 1

### B8702 ␠New␠and␠and␠and␠Li␠and␠and␠of␠New␠and␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠New|␠and|␠and|␠and|4 3 2 3
2|␠and␠the␠Chinese␠Communist|␠Li|␠and|␠and|␠of|2 2 3 3
3|␠Party,␠and␠the|␠New|␠and|␠of|␠of|3 3 3 3

### C8701 ␠the␠District␠District,␠and␠and␠of␠of␠the␠constituency␠the. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠District|␠District|,|1 1 1 1
2|␠and␠the␠Chinese␠Communist|␠and|␠and|␠of|␠of|4 1 1 1
3|␠Party,␠and␠the|␠the|␠constituency|␠the|.|1 1 1 1

### C8702 ␠the␠the␠the␠party␠of␠and␠Li␠of␠the␠and␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠the|␠the|␠party|4 1 1 1
2|␠and␠the␠Chinese␠Communist|␠of|␠and|␠Li|␠of|1 1 1 1
3|␠Party,␠and␠the|␠the|␠and|␠of|␠of|1 1 1 1

### D8701 ␠the,,,␠and,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|,|,|,|3 3 3 3
2|␠and␠the␠Chinese␠Communist|␠and|,|,|,|3 3 3 3
3|␠Party,␠and␠the|␠and|,|,|,|3 3 3 3

### D8702 ␠the␠and,␠and,,,␠of␠the␠and,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠and|,|␠and|4 1 1 1
2|␠and␠the␠Chinese␠Communist|,|,|,|␠of|1 1 1 1
3|␠Party,␠and␠the|␠the|␠and|,|␠and|1 1 1 1

### E8701 ␠the␠the,␠party␠and␠the␠party␠party.␠of.↵␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠the|,|␠party|2 1 1 1
2|␠and␠the␠Chinese␠Communist|␠and|␠the|␠party|␠party|1 1 1 1
3|␠Party,␠and␠the|.|␠of|.↵|␠party|1 1 1 1

### E8702 ␠the␠Hong␠of␠the␠People␠of␠of␠of␠the␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠New␠Democratic␠Party|␠the|␠Hong|␠of|␠the|4 1 1 1
2|␠and␠the␠Chinese␠Communist|␠People|␠of|␠of|␠of|1 1 1 1
3|␠Party,␠and␠the|␠the|␠of|␠of|␠the|3 1 1 1

## 61 GUM_news_soccer-9 

输入 Korea substituted Park Joo-Ho in the 28th minute 

原生 ␠of␠the␠match␠to␠replace␠the␠injured␠player,␠but␠the␠game 

原文 ␠of␠the␠game␠due␠to␠injury␠and␠was␠replaced␠by␠Kim␠Min

### A8701 ␠of␠of␠of,␠the␠to␠the,␠and␠in␠to, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠of|␠of|,|2 2 2 2
2|␠replace␠the␠injured␠player|␠the|␠to|␠the|,|2 2 2 2
3|,␠but␠the␠game|␠and|␠in|␠to|,|2 2 2 2

### A8702 ␠after␠of␠to␠of␠the␠to's␠the␠game␠game␠match's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠after|␠of|␠to|␠of|1 1 1 1
2|␠replace␠the␠injured␠player|␠the|␠to|'s|␠the|1 1 1 1
3|,␠but␠the␠game|␠game|␠game|␠match|'s|1 1 1 1

### B8701 ␠of␠after␠to␠of␠the␠to␠to.␠The␠is␠Park␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠after|␠to|␠of|1 1 1 1
2|␠replace␠the␠injured␠player|␠the|␠to|␠to|.|2 1 1 1
3|,␠but␠the␠game|␠The|␠is|␠Park|␠of|2 1 1 1

### B8702 ␠to␠␠to␠the␠␠␠but␠the␠game␠␠he␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠to|␠|␠to|␠the|3 2 2 3
2|␠replace␠the␠injured␠player|␠|␠|␠but|␠the|2 3 2 3
3|,␠but␠the␠game|␠game|␠|␠he|␠the|2 2 2 3

### C8701 ␠of␠of␠to␠for␠the␠replacement␠the␠to␠of␠the␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠of|␠to|␠for|4 4 1 1
2|␠replace␠the␠injured␠player|␠the|␠replacement|␠the|␠to|4 1 1 1
3|,␠but␠the␠game|␠of|␠the|␠the|␠to|4 1 1 1

### C8702 ␠of␠after␠the␠the␠first␠team␠was␠in␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠after|␠the|␠the|4 1 1 1
2|␠replace␠the␠injured␠player|␠first|␠team|␠was|␠in|4 1 1 1
3|,␠but␠the␠game|␠the|␠the|␠the|␠the|4 1 1 1

### D8701 ␠and␠the␠in␠the␠th.␠the␠..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠and|␠the|␠in|␠the|3 3 3 3
2|␠replace␠the␠injured␠player|␠|th|.|␠the|3 3 3 3
3|,␠but␠the␠game|␠|.|.|␠the|3 3 3 3

### D8702 ␠of␠and␠and␠to␠score␠the␠and␠in␠the␠the␠and␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠and|␠and|␠to|1 1 1 1
2|␠replace␠the␠injured␠player|␠score|␠the|␠and|␠in|1 1 1 1
3|,␠but␠the␠game|␠the|␠the|␠and|␠in|1 1 1 1

### E8701 ␠of␠the␠of␠for␠the␠the␠of␠Korea's␠the␠of␠team 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠the|␠of|␠for|2 1 1 1
2|␠replace␠the␠injured␠player|␠the|␠the|␠of|␠Korea|2 1 1 1
3|,␠but␠the␠game|'s|␠the|␠of|␠team|1 1 1 1

### E8702 ␠of␠of␠of␠the␠␠game␠of␠␠to␠Japan␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠the␠match␠to|␠of|␠of|␠of|␠the|3 3 1 1
2|␠replace␠the␠injured␠player|␠|␠game|␠of|␠|3 1 1 1
3|,␠but␠the␠game|␠to|␠Japan|␠of|␠the|3 1 1 1

## 62 GUM_news_soccer-25 

输入 Panama's attempt in the 54th minute, by 

原生 ␠the␠Brazilian,␠was␠a␠goal␠that␠was␠not␠a␠goal. 

原文 ␠Michael␠Murillo,␠was␠saved␠by␠Thibaut␠Courto

### A8701 ␠a␠the␠the,␠was␠a␠the,␠a␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠a|␠the|␠the|,|2 2 2 2
2|␠a␠goal␠that␠was|␠was|␠a|␠the|,|2 2 2 2
3|␠not␠a␠goal.|␠a|␠the|␠the|␠the|2 2 2 2

### A8702 ␠LuisING,␠the␠goalkeeper␠the␠was␠the␠goal␠to's␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠Luis|ING|,|␠the|4 1 1 1
2|␠a␠goal␠that␠was|␠goalkeeper|␠the|␠was|␠the|1 3 1 1
3|␠not␠a␠goal.|␠goal|␠to|'s|␠of|3 3 1 1

### B8701 ␠they,,␠was␠was,␠of␠the,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠the|y|,|,|2 1 1 1
2|␠a␠goal␠that␠was|␠was|␠was|,|␠of|1 1 1 1
3|␠not␠a␠goal.|␠the|,|,|,|1 1 1 1

### B8702 ␠Luis␠␠was␠the␠first␠␠the␠the␠goal␠goal␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠Luis|␠|␠was|␠the|4 2 2 3
2|␠a␠goal␠that␠was|␠first|␠|␠the|␠the|2 2 2 3
3|␠not␠a␠goal.|␠goal|␠goal|␠was|␠the|2 2 2 3

### C8701 ␠Luis␠goalkeeper␠was,␠in␠the␠the␠were,␠of␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠Luis|␠goalkeeper|␠was|,|1 1 1 1
2|␠a␠goal␠that␠was|␠in|␠the|␠the|␠were|4 1 1 1
3|␠not␠a␠goal.|,|␠of|␠the|␠were|4 4 1 1

### C8702 ␠a␠the␠Carlos␠Juan,,␠was␠the␠first␠the␠the␠team 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠a|␠the|␠Carlos|␠Juan|4 1 1 1
2|␠a␠goal␠that␠was|,|,|␠was|␠the|4 1 1 1
3|␠not␠a␠goal.|␠first|␠the|␠the|␠team|1 1 1 1

### D8701 ␠the␠player,,␠was␠the,␠the,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠the|␠player|,|,|2 3 2 3
2|␠a␠goal␠that␠was|␠was|␠the|,|␠the|3 3 3 3
3|␠not␠a␠goal.|,|,|,|,|3 3 3 3

### D8702 ␠Diego␠the-,␠was␠the-␠to␠score␠the-␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠Diego|␠the|-|,|4 1 1 1
2|␠a␠goal␠that␠was|␠was|␠the|-|␠to|1 1 1 1
3|␠not␠a␠goal.|␠score|␠the|-|␠of|1 1 1 1

### E8701 ␠the␠the,,␠to␠was␠was␠team,␠was␠team␠team 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠the|␠the|,|,|2 1 1 1
2|␠a␠goal␠that␠was|␠to|␠was|␠was|␠team|1 1 1 1
3|␠not␠a␠goal.|,|␠was|␠team|␠team|1 1 1 1

### E8702 ␠the␠players␠of␠the␠␠of␠of␠the␠␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠Brazilian,␠was|␠the|␠players|␠of|␠the|1 1 1 1
2|␠a␠goal␠that␠was|␠|␠of|␠of|␠the|1 1 1 1
3|␠not␠a␠goal.|␠|␠of|␠of|␠the|3 1 1 1

## 63 GUM_essay_distraction-38 

输入 The biggest impediment to concentration is your computer’s ecosystem of interruption technologies 

原生 .␠The␠most␠common␠interruptions␠are␠the␠mouse,␠keyboard,␠and 

原文 :␠IM,␠email␠alerts,␠RSS␠alerts,␠Skype␠rings,

### A8701 .,␠that.␠is,␠you,␠your,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|,|␠that|.|2 2 2 1
2|␠interruptions␠are␠the␠mouse|␠is|,|␠you|,|2 2 2 2
3|,␠keyboard,␠and|␠your|,|,|,|2 2 2 2

### A8702 .↵↵.↵↵↵↵␠the␠computer␠is␠is␠is␠a␠to's␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.↵↵|.↵↵|↵↵|␠the|3 3 1 1
2|␠interruptions␠are␠the␠mouse|␠computer|␠is|␠is|␠is|3 3 1 1
3|,␠keyboard,␠and|␠a|␠to|'s|␠of|3 3 1 3

### B8701 ..,.␠What␠is␠the␠of␠the?↵'s␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|.|,|.|1 1 1 1
2|␠interruptions␠are␠the␠mouse|␠What|␠is|␠the|␠of|4 1 1 1
3|,␠keyboard,␠and|␠the|?↵|'s|␠of|1 1 1 1

### B8702 .↵↵,␠including␠the␠internet,␠screen␠the␠mouse,␠keyboard␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.↵↵|,|␠including|␠the|3 3 2 3
2|␠interruptions␠are␠the␠mouse|␠internet|,|␠screen|␠the|2 2 2 3
3|,␠keyboard,␠and|␠mouse|,|␠keyboard|␠and|2 2 2 3

### C8701 ...␠are␠the␠to␠a␠are␠the␠the.␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|.|.|␠are|4 4 4 1
2|␠interruptions␠are␠the␠mouse|␠the|␠to|␠a|␠are|4 4 1 1
3|,␠keyboard,␠and|␠the|␠the|.|␠are|4 4 4 1

### C8702 ..␠like␠the␠internet..␠the␠internet␠internet.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|.|␠like|␠the|4 4 4 1
2|␠interruptions␠are␠the␠mouse|␠internet|.|.|␠the|4 1 1 1
3|,␠keyboard,␠and|␠internet|␠internet|.|␠the|4 1 1 1

### D8701 ...␠the␠most␠is␠of␠the␠computer␠of.␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|.|.|␠the|3 3 3 3
2|␠interruptions␠are␠the␠mouse|␠most|␠is|␠of|␠the|3 3 3 3
3|,␠keyboard,␠and|␠computer|␠of|.|␠of|3 3 3 3

### D8702 .␠your␠and␠to␠keep␠your␠and␠to␠keep␠your␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|␠your|␠and|␠to|1 1 1 1
2|␠interruptions␠are␠the␠mouse|␠keep|␠your|␠and|␠to|1 1 1 1
3|,␠keyboard,␠and|␠keep|␠your|␠and|␠to|1 1 1 1

### E8701 .␠the␠your.␠the␠your␠your␠computer’s␠is␠is␠technology 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|␠the|␠your|.|2 1 1 1
2|␠interruptions␠are␠the␠mouse|␠the|␠your|␠your|␠computer|1 1 1 1
3|,␠keyboard,␠and|’s|␠is|␠is|␠technology|1 1 1 1

### E8702 .␠like␠of␠the␠most␠are␠of␠the␠most␠computer␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠most␠common|.|␠like|␠of|␠the|3 3 3 3
2|␠interruptions␠are␠the␠mouse|␠most|␠are|␠of|␠the|3 3 3 3
3|,␠keyboard,␠and|␠most|␠computer|␠of|␠that|3 3 3 3

## 64 GUM_letter_marcie2-15 

输入 Arosa said it was terrible, I just can’t 

原生 ␠believe␠it.␠I’ve␠been␠a␠fan␠of␠the␠band␠since 

原文 ␠write␠comps.,␠so␠I’ve␠got␠a␠confer.␠this␠after

### A8701 ␠believe␠to␠to␠it␠people.␠it.␠I␠it␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠to|␠to|␠it|2 2 2 2
2|’ve␠been␠a␠fan|␠people|.|␠it|.|2 2 2 2
3|␠of␠the␠band␠since|␠I|␠it|␠it|␠it|2 2 2 1

### A8702 ␠believe␠it␠said␠it␠was␠me␠was␠was␠wasING␠said␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠it|␠said|␠it|3 3 1 1
2|’ve␠been␠a␠fan|␠was|␠me|␠was|␠was|1 3 1 1
3|␠of␠the␠band␠since|␠was|ING|␠said|␠of|1 3 1 1

### B8701 ␠believe␠it␠it.␠I␠is␠said␠of␠the␠is,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠it|␠it|.|3 1 1 1
2|’ve␠been␠a␠fan|␠I|␠is|␠said|␠of|3 1 1 1
3|␠of␠the␠band␠since|␠the|␠is|,|,|1 1 1 1

### B8702 ␠believe␠understand␠it␠it’s␠is␠it␠it’s␠it␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠understand|␠it|␠it|1 3 2 3
2|’ve␠been␠a␠fan|’s|␠is|␠it|␠it|2 3 2 3
3|␠of␠the␠band␠since|’s|␠it|␠it|␠it|2 2 2 3

### C8701 ␠believe␠it␠it␠on␠the␠I␠it␠it␠was␠it␠it␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠it|␠it|␠on|4 4 4 1
2|’ve␠been␠a␠fan|␠the|␠I|␠it|␠it|4 4 1 1
3|␠of␠the␠band␠since|␠was|␠it|␠it|␠were|4 4 1 1

### C8702 ␠believe␠understand␠it␠the␠way↵↵↵↵␠the␠way␠the␠is␠said 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠understand|␠it|␠the|4 1 1 1
2|’ve␠been␠a␠fan|␠way|↵↵|↵↵|␠the|4 1 1 1
3|␠of␠the␠band␠since|␠way|␠the|␠is|␠said|4 1 1 1

### D8701 ␠believe␠understand␠to␠it..␠a.␠negative␠b␠b␠b 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠understand|␠to|␠it|3 3 3 3
2|’ve␠been␠a␠fan|.|.|␠a|.|3 3 3 3
3|␠of␠the␠band␠since|␠negative|␠b|␠b|␠b|3 3 3 3

### D8702 ␠understand␠it␠of␠to␠be␠me␠and␠and␠to␠me␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠understand|␠it|␠of|␠to|1 1 1 1
2|’ve␠been␠a␠fan|␠be|␠me|␠and|␠and|1 1 1 1
3|␠of␠the␠band␠since|␠to|␠me|␠of|␠to|1 1 1 1

### E8701 ␠believe␠it␠it␠it␠was␠the␠it␠it’s␠it␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠it|␠it|␠it|1 1 1 1
2|’ve␠been␠a␠fan|␠was|␠the|␠it|␠it|1 1 1 1
3|␠of␠the␠band␠since|’s|␠it|␠it|␠it|1 1 1 1

### E8702 ␠believe␠think␠of␠it.␠happening␠of␠that.↵↵␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠believe␠it.␠I|␠believe|␠think|␠of|␠it|3 3 3 1
2|’ve␠been␠a␠fan|.|␠happening|␠of|␠that|3 3 1 1
3|␠of␠the␠band␠since|.|↵↵|␠of|␠that|3 3 3 1

## 65 GUM_vlog_covid-7 

输入 For those of you who hadn't already watched that video, I 

原生 ␠highly␠recommend␠it.␠It's␠a␠great␠example␠of␠how␠to 

原文 'm␠gonna␠link␠that␠video␠right␠here␠so␠that␠you␠can␠watch

### A8701 'm'm'm␠that␠a,␠I,␠I␠I␠I, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|'m|'m|␠that|1 1 2 2
2|␠It's␠a␠great|␠a|,|␠I|,|2 2 2 2
3|␠example␠of␠how␠to|␠I|␠I|␠I|,|2 2 2 2

### A8702 'm␠your␠is␠the␠story␠of␠video␠of␠the␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠your|␠is|␠the|1 1 1 1
2|␠It's␠a␠great|␠story|␠of|␠video|␠of|1 1 1 1
3|␠example␠of␠how␠to|␠the|␠and|␠the|␠of|1 1 1 1

### B8701 ␠highly␠have␠the␠is␠the␠and␠video␠of␠the.'s. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|␠highly|␠have|␠the|␠is|1 1 1 1
2|␠It's␠a␠great|␠the|␠and|␠video|␠of|1 1 1 1
3|␠example␠of␠how␠to|␠the|.|'s|.|2 1 1 1

### B8702 'm␠is␠is␠will␠be,␠is␠the␠first,␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠is|␠is|␠will|2 2 2 3
2|␠It's␠a␠great|␠be|,|␠is|␠the|3 3 2 3
3|␠example␠of␠how␠to|␠first|,|␠is|␠the|2 2 2 3

### C8701 'm␠hope␠a␠are␠of␠of␠a␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠hope|␠a|␠are|4 4 4 1
2|␠It's␠a␠great|␠of|␠of|␠a|␠are|4 4 1 1
3|␠example␠of␠how␠to|␠of|␠of|␠a|␠are|4 4 1 1

### C8702 'm␠will␠have␠a␠lot␠discussion␠in␠a␠few..␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠will|␠have|␠a|4 1 1 1
2|␠It's␠a␠great|␠lot|␠discussion|␠in|␠a|4 1 1 1
3|␠example␠of␠how␠to|␠few|.|.|␠a|4 1 1 1

### D8701 ␠highly␠to␠going␠a␠to␠to..␠I.␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|␠highly|␠to|␠going|␠a|3 3 3 3
2|␠It's␠a␠great|␠to|␠to|.|.|3 3 3 3
3|␠example␠of␠how␠to|␠I|.|␠a|␠the|3 3 3 3

### D8702 'm␠you_␠to␠explain␠you_␠to␠watch␠the_␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠you|_|␠to|1 1 1 1
2|␠It's␠a␠great|␠explain|␠you|_|␠to|1 1 1 1
3|␠example␠of␠how␠to|␠watch|␠the|_|␠to|1 1 1 1

### E8701 'm␠hope␠I␠it's␠the␠you.␠It␠here␠you␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠hope|␠I|␠it|1 1 1 1
2|␠It's␠a␠great|'s|␠the|␠you|.|1 1 1 1
3|␠example␠of␠how␠to|␠It|␠here|␠you|␠it|2 1 1 1

### E8702 'm␠want␠sorry␠it.␠it␠of␠that.␠who␠of␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠highly␠recommend␠it.|'m|␠want|␠sorry|␠it|3 1 1 1
2|␠It's␠a␠great|.|␠it|␠of|␠that|3 3 3 1
3|␠example␠of␠how␠to|.|␠who|␠of|␠was|3 3 1 1

## 66 GUM_news_election-28 

输入 In the Kowloon West geographical constituency, pro-Beijing councillors Ann Chiang of DAB and Priscilla Leung of B 

原生 NP,␠and␠the␠pro-Beijing␠candidate,␠Mr. 

原文 PA␠were␠successfully␠re-elected,␠as␠well␠as␠pan-democratic

### A8701 NPK␠were␠are␠theed␠to␠the␠K␠for␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|NP|K|␠were|␠are|1 2 2 2
2|␠pro-Beijing|␠the|ed|␠to|␠the|2 2 2 2
3|␠candidate,␠Mr.|␠K|␠for|␠the|␠of|2 2 2 2

### A8702 HK␠were␠were␠the␠most␠to␠and␠of␠the␠in␠in. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|HK|␠were|␠were|␠the|1 1 1 1
2|␠pro-Beijing|␠most|␠to|␠and|␠of|1 1 1 1
3|␠candidate,␠Mr.|␠the|␠in|␠in|.|3 1 1 1

### B8701 NP␠are␠are␠were␠the␠the's␠of␠the.␠constituency. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|NP|␠are|␠are|␠were|1 1 1 1
2|␠pro-Beijing|␠the|␠the|'s|␠of|1 1 1 1
3|␠candidate,␠Mr.|␠the|.|␠constituency|.|2 1 1 1

### B8702 NP,␠are␠were␠elected␠elected␠but␠the␠pro␠pro␠are␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|NP|,|␠are|␠were|2 3 3 1
2|␠pro-Beijing|␠elected|␠elected|␠but|␠the|3 3 3 3
3|␠candidate,␠Mr.|␠pro|␠pro|␠are|␠and|3 3 3 3

### C8701 NP␠are␠were␠are␠in␠both␠the␠on␠of␠election␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|NP|␠are|␠were|␠are|4 1 1 1
2|␠pro-Beijing|␠in|␠both|␠the|␠on|4 4 1 1
3|␠candidate,␠Mr.|␠of|␠election|␠the|␠are|4 1 1 1

### C8702 AC␠were␠have␠are␠the␠respectively␠Li␠the␠K␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|AC|␠were|␠have|␠are|1 1 1 1
2|␠pro-Beijing|␠the|␠respectively|␠Li|␠the|4 1 1 1
3|␠candidate,␠Mr.|␠K|␠and|␠the|␠the|1 1 1 1

### D8701 NP␠were␠the␠the␠most␠most.␠the␠most..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|NP|␠were|␠the|␠the|3 3 3 3
2|␠pro-Beijing|␠most|␠most|.|␠the|3 3 3 3
3|␠candidate,␠Mr.|␠most|.|.|␠the|3 3 3 3

### D8702 NP␠are,␠to␠date␠the,,␠the␠the,␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|NP|␠are|,|␠to|1 1 1 1
2|␠pro-Beijing|␠date|␠the|,|,|1 1 1 1
3|␠candidate,␠Mr.|␠the|␠the|,|␠to|1 1 1 1

### E8701 AC␠were␠were␠are␠in␠the␠of␠in␠the␠the␠in.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|AC|␠were|␠were|␠are|3 1 1 1
2|␠pro-Beijing|␠in|␠the|␠of|␠in|1 1 1 1
3|␠candidate,␠Mr.|␠the|␠the|␠in|.↵|1 1 1 1

### E8702 AC␠were␠were␠were␠in␠who␠of␠the␠constituency␠constituency␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|NP,␠and␠the|AC|␠were|␠were|␠were|1 1 1 1
2|␠pro-Beijing|␠in|␠who|␠of|␠the|3 3 1 1
3|␠candidate,␠Mr.|␠constituency|␠constituency|␠of|␠the|3 1 1 1

## 67 GUM_essay_distraction-5 

输入 We know that our readers are distracted and sometimes even overwhelmed by the myriad distractions that lie one click away on the Internet, but of course writers face the same 

原生 ␠problem.␠The␠problem␠is␠that␠the␠Internet␠is␠a␠very␠fast 

原文 ␠glorious␠problem:␠the␠delirious␠world␠of␠information␠and␠communication

### A8701 ␠problem␠challenge␠of.␠The␠we␠we␠we␠we␠we␠to␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|␠challenge|␠of|.|2 2 2 2
2|␠is␠that␠the␠Internet|␠The|␠we|␠we|␠we|2 2 2 2
3|␠is␠a␠very␠fast|␠we|␠we|␠to|␠is|2 2 2 2

### A8702 ␠problem␠of␠problem␠of␠finding...␠The␠the␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|␠of|␠problem|␠of|3 3 1 1
2|␠is␠that␠the␠Internet|␠finding|.|.|.|3 3 1 3
3|␠is␠a␠very␠fast|␠The|␠the|␠is|␠the|3 3 1 1

### B8701 ␠problem.␠of.␠The␠is␠of.␠The␠is␠to. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|.|␠of|.|1 1 1 1
2|␠is␠that␠the␠Internet|␠The|␠is|␠of|.|4 1 1 1
3|␠is␠a␠very␠fast|␠The|␠is|␠to|.|4 1 1 1

### B8702 ␠problem␠problem␠problem␠problem␠problem,␠they␠problem␠problem␠problem␠need␠problem 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|␠problem|␠problem|␠problem|2 2 2 1
2|␠is␠that␠the␠Internet|␠problem|,|␠they|␠problem|2 2 2 3
3|␠is␠a␠very␠fast|␠problem|␠problem|␠need|␠problem|2 2 2 1

### C8701 .␠problem.␠problem␠of␠of␠is␠are␠of␠often.␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|.|␠problem|.|␠problem|4 4 1 1
2|␠is␠that␠the␠Internet|␠of|␠of|␠is|␠are|4 4 1 1
3|␠is␠a␠very␠fast|␠of|␠often|.|␠are|4 4 4 1

### C8702 ␠problem..␠the␠writer␠problem␠is␠a␠common␠problem␠that␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|.|.|␠the|4 1 4 1
2|␠is␠that␠the␠Internet|␠writer|␠problem|␠is|␠a|4 1 1 1
3|␠is␠a␠very␠fast|␠common|␠problem|␠that|␠that|4 1 4 1

### D8701 ␠problem..␠the␠writer␠is␠a␠the␠one␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|.|.|␠the|3 3 3 3
2|␠is␠that␠the␠Internet|␠writer|␠is|␠a|␠the|3 3 3 3
3|␠is␠a␠very␠fast|␠one|␠of|␠of|␠the|3 3 3 3

### D8702 ␠problem␠and␠and␠of␠course␠to␠and␠to␠and读者␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|␠and|␠and|␠of|4 1 1 1
2|␠is␠that␠the␠Internet|␠course|␠to|␠and|␠to|1 1 1 1
3|␠is␠a␠very␠fast|␠and|读者|␠and|␠to|1 1 1 1

### E8701 ␠problem␠problem␠challenges␠problem.␠the␠of␠problem␠problem␠the␠problem␠problem 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|␠problem|␠problem|␠challenges|␠problem|2 1 1 1
2|␠is␠that␠the␠Internet|.|␠the|␠of|␠problem|1 1 1 1
3|␠is␠a␠very␠fast|␠problem|␠the|␠problem|␠problem|1 1 1 1

### E8702 .␠problem␠of␠problem.␠writers␠of␠they␠have␠need␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠problem.␠The␠problem|.|␠problem|␠of|␠problem|4 3 3 3
2|␠is␠that␠the␠Internet|.|␠writers|␠of|␠they|3 3 3 3
3|␠is␠a␠very␠fast|␠have|␠need|␠of|␠that|3 3 3 1

## 68 GUM_news_soccer-21 

输入 Belgium started the game with attacking style with Romelu Lukaku, Yannick Carrasco, 

原生 ␠and␠Nemanja␠Matic.␠The␠team␠was␠able␠to 

原文 ␠and␠Dries␠Mertens␠making␠early␠attempts␠to␠put␠Belgium

### A8701 ␠and␠and␠and,␠but,.,␠can,␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|,|2 2 2 2
2|␠Matic.␠The|␠but|,|.|,|2 2 2 2
3|␠team␠was␠able␠to|␠can|,|␠of|,|2 2 2 2

### A8702 ␠and␠and␠and␠the␠Belgium␠of..␠Question␠the␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠the|4 1 1 1
2|␠Matic.␠The|␠Belgium|␠of|.|.|3 1 1 1
3|␠team␠was␠able␠to|␠Question|␠the|␠was|␠the|3 3 1 1

### B8701 ␠and␠and,␠and,,,.␠The␠was␠Luk␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|,|␠and|2 1 1 1
2|␠Matic.␠The|,|,|,|.|2 1 1 1
3|␠team␠was␠able␠to|␠The|␠was|␠Luk|␠of|2 1 1 1

### B8702 ␠and␠and␠but，␠but␠but␠but，␠but␠but␠but， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠but|，|4 2 2 3
2|␠Matic.␠The|␠but|␠but|␠but|，|2 2 2 3
3|␠team␠was␠able␠to|␠but|␠but|␠but|，|2 2 2 3

### C8701 ␠and␠and␠and␠and␠and␠Mario␠David.␠The␠but␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠and|1 1 1 1
2|␠Matic.␠The|␠and|␠Mario|␠David|.|4 1 1 1
3|␠team␠was␠able␠to|␠The|␠but|␠the|␠were|4 1 1 1

### C8702 ␠and␠and␠and␠and␠and..␠in␠the..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠and|4 1 1 1
2|␠Matic.␠The|␠and|.|.|␠in|4 1 1 1
3|␠team␠was␠able␠to|␠the|.|.|␠the|4 1 1 1

### D8701 ␠and␠and␠and␠and␠and...␠Question..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠and|2 3 2 3
2|␠Matic.␠The|␠and|.|.|.|3 3 2 3
3|␠team␠was␠able␠to|␠Question|.|.|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and.␠with␠a␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠and|4 1 1 1
2|␠Matic.␠The|␠and|␠and|.|␠with|4 1 1 1
3|␠team␠was␠able␠to|␠a|␠and|␠and|␠and|4 1 1 1

### E8701 ␠and␠and␠and␠striker...␠striker␠What␠what␠was␠play 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠striker|2 1 1 1
2|␠Matic.␠The|.|.|.|␠striker|1 1 1 1
3|␠team␠was␠able␠to|␠What|␠what|␠was|␠play|1 1 1 1

### E8702 ␠and␠and␠and␠and....␠The↵↵␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠Nemanja|␠and|␠and|␠and|␠and|1 1 1 1
2|␠Matic.␠The|.|.|.|.|3 1 1 1
3|␠team␠was␠able␠to|␠The|↵↵|␠of|␠the|3 3 1 1

## 69 GUM_academic_mutation-21 

输入 Reflection allows us to obtain the list of classes and methods of the SUT 

原生 ␠(the␠system␠under␠test)␠and␠the␠list␠of␠the␠methods 

原文 ,␠so␠the␠user␠can␠decide␠the␠methods␠to␠wish␠the␠operators

### A8701 ␠(␠class␠package␠class)...␠We␠we␠we␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|␠(|␠class|␠package|␠class|1 1 1 1
2|␠test)␠and␠the|)|.|.|.|1 1 1 1
3|␠list␠of␠the␠methods|␠We|␠we|␠we|␠we|4 1 1 1

### A8702 ␠that␠class␠package.␠This␠is␠is␠the␠way␠of␠method␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|␠that|␠class|␠package|.|3 3 1 1
2|␠test)␠and␠the|␠This|␠is|␠is|␠the|3 3 1 1
3|␠list␠of␠the␠methods|␠way|␠of|␠method|␠of|3 3 1 3

### B8701 ␠(␠class,.␠method␠is,␠of␠the␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|␠(|␠class|,|.|1 1 1 1
2|␠test)␠and␠the|␠method|␠is|,|␠of|1 1 1 1
3|␠list␠of␠the␠methods|␠the|␠is|,|␠of|1 1 1 1

### B8702 ␠(,␠which␠the␠object␠method␠we␠the␠test␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|␠(|,|␠which|␠the|1 1 2 3
2|␠test)␠and␠the|␠object|␠method|␠we|␠the|2 2 2 3
3|␠list␠of␠the␠methods|␠test|␠to|␠to|␠to|2 3 2 1

### C8701 .␠object.␠are.␠class.␠are...␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|.|␠object|.|␠are|4 4 4 1
2|␠test)␠and␠the|.|␠class|.|␠are|4 4 4 1
3|␠list␠of␠the␠methods|.|.|.|␠are|4 4 4 1

### C8702 ..␠in␠the␠same␠context␠we␠the␠list␠can␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|.|.|␠in|␠the|4 1 1 1
2|␠test)␠and␠the|␠same|␠context|␠we|␠the|4 1 1 1
3|␠list␠of␠the␠methods|␠list|␠can|␠the|␠the|4 1 1 1

### D8701 .␠the.␠the.␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|.|␠the|.|␠the|3 3 3 3
2|␠test)␠and␠the|.|␠the|␠the|␠the|3 3 3 3
3|␠list␠of␠the␠methods|␠the|␠the|␠the|␠the|3 3 3 3

### D8702 ␠and␠class␠and␠and␠method␠methods␠and␠to␠the␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|␠and|␠class|␠and|␠and|1 1 1 1
2|␠test)␠and␠the|␠method|␠methods|␠and|␠to|1 1 1 1
3|␠list␠of␠the␠methods|␠the|␠and|␠and|␠and|1 1 1 1

### E8701 .ers␠class␠system.ain␠class␠class␠system␠system␠class␠class 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|.|ers|␠class|␠system|4 1 1 1
2|␠test)␠and␠the|.|ain|␠class|␠class|1 1 1 1
3|␠list␠of␠the␠methods|␠system|␠system|␠class|␠class|1 1 1 1

### E8702 .␠class␠of␠that␠method␠are␠is␠the␠list␠of␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠(the␠system␠under|.|␠class|␠of|␠that|3 3 3 3
2|␠test)␠and␠the|␠method|␠are|␠is|␠the|3 3 3 3
3|␠list␠of␠the␠methods|␠list|␠of|␠of|␠that|3 3 3 1

## 70 GUM_vlog_covid-45 

输入 I guess that's like what happens when you lose your taste buds, 

原生 ␠right?␠You␠can't␠taste␠anything␠anymore.␠But␠that's 

原文 ␠I␠don't␠know,␠olfactory␠nerves,␠I␠don't

### A8701 ␠you␠you␠you␠you␠can␠you␠you␠you␠you␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠you|␠you|␠you|␠you|2 2 2 2
2|'t␠taste␠anything␠anymore|␠can|␠you|␠you|␠you|2 1 2 2
3|.␠But␠that's|␠you|␠you|␠you|␠you|2 1 2 2

### A8702 ␠uh␠your.But␠said␠goodbye␠is␠is␠of␠course␠to.But.↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠uh|␠your|.But|␠said|3 1 1 1
2|'t␠taste␠anything␠anymore|␠goodbye|␠is|␠is|␠of|1 3 1 1
3|.␠But␠that's|␠course|␠to|.But|.↵↵|3 3 1 1

### B8701 ␠you␠is␠the␠of␠the␠is.↵↵.␠.␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠you|␠is|␠the|␠of|4 1 1 1
2|'t␠taste␠anything␠anymore|␠the|␠is|.↵↵|.|1 1 1 1
3|.␠But␠that's|␠.|␠is|␠is|␠of|4 1 1 1

### B8702 ␠right␠you␠you␠the␠taste␠you␠you␠you␠have␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠right|␠you|␠you|␠the|2 2 2 3
2|'t␠taste␠anything␠anymore|␠taste|␠you|␠you|␠you|2 2 2 1
3|.␠But␠that's|␠have|␠you|␠you|␠you|2 2 2 3

### C8701 ␠but␠because␠the␠are␠so␠so␠a␠are,␠so␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠but|␠because|␠the|␠are|4 4 1 1
2|'t␠taste␠anything␠anymore|␠so|␠so|␠a|␠are|4 4 4 1
3|.␠But␠that's|,|␠so|␠a|␠are|4 4 4 1

### C8702 ␠right␠because␠because␠a␠lot␠lot␠can␠a␠lot␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠right|␠because|␠because|␠a|4 1 4 1
2|'t␠taste␠anything␠anymore|␠lot|␠lot|␠can|␠a|4 1 1 1
3|.␠But␠that's|␠lot|␠a|␠a|␠a|4 1 1 1

### D8701 ␠you␠you␠a␠the␠same␠of.␠the␠same␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠you|␠you|␠a|␠the|3 3 3 3
2|'t␠taste␠anything␠anymore|␠same|␠of|.|␠the|3 3 3 3
3|.␠But␠that's|␠same|␠the|.|␠the|3 3 3 3

### D8702 ␠and␠you␠and␠to␠a␠your␠and␠to␠a␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠and|␠you|␠and|␠to|4 1 1 1
2|'t␠taste␠anything␠anymore|␠a|␠your|␠and|␠to|1 1 1 1
3|.␠But␠that's|␠a|␠and|␠and|␠to|1 1 1 1

### E8701 ␠because␠because␠that␠are␠not␠your␠you␠are␠not␠to␠you␠things 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠because|␠because|␠that|␠are|2 1 1 1
2|'t␠taste␠anything␠anymore|␠not|␠your|␠you|␠are|1 1 1 1
3|.␠But␠that's|␠not|␠to|␠you|␠things|1 1 1 1

### E8702 ␠and␠you␠of␠you.␠yourself␠of␠that.␠you␠of␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠right?␠You␠can|␠and|␠you|␠of|␠you|3 3 3 1
2|'t␠taste␠anything␠anymore|.|␠yourself|␠of|␠that|3 3 3 3
3|.␠But␠that's|.|␠you|␠of|␠you|3 3 3 3

## 71 GUM_fiction_wedding-36 

输入 My spirits recovered, and as soon as I had got into my 

原生 ␠bed,␠I␠was␠able␠to␠sleep␠soundly.␠I␠was 

原文 ␠habit,␠I␠followed␠him␠to␠the␠garden␠I␠have␠already␠told

### A8701 ␠bed␠bed,,␠I␠I␠I␠I␠I␠went␠was␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|␠bed|,|,|2 1 2 2
2|␠able␠to␠sleep␠sound|␠I|␠I|␠I|␠I|2 2 2 1
3|ly.␠I␠was|␠I|␠went|␠was|␠was|2 2 2 1

### A8702 ␠bed,␠room␠I␠went␠the␠was␠was␠was␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|,|␠room|␠I|1 1 1 1
2|␠able␠to␠sleep␠sound|␠went|␠the|␠was|␠was|1 1 1 1
3|ly.␠I␠was|␠was|␠to|␠to|␠the|3 3 1 1

### B8701 ␠bed,,,␠I␠I␠was␠the␠first␠I,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|,|,|,|2 1 1 1
2|␠able␠to␠sleep␠sound|␠I|␠I|␠was|␠the|3 1 1 1
3|ly.␠I␠was|␠first|␠I|,|␠of|1 1 1 1

### B8702 ␠bed,␠I,␠too␠went␠went了．␠␠went了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|,|␠I|,|1 1 2 3
2|␠able␠to␠sleep␠sound|␠too|␠went|␠went|了|2 2 2 3
3|ly.␠I␠was|．|␠|␠went|了|3 3 2 3

### C8701 ␠bed␠seat,,␠I␠I␠the␠were␠of␠I␠a␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|␠seat|,|,|4 1 1 1
2|␠able␠to␠sleep␠sound|␠I|␠I|␠the|␠were|4 4 4 1
3|ly.␠I␠was|␠of|␠I|␠a|␠were|4 4 4 1

### C8702 ␠bed␠own,␠a␠littlewoke␠was␠came␠to␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|␠own|,|␠a|4 1 1 1
2|␠able␠to␠sleep␠sound|␠little|woke|␠was|␠came|1 1 1 1
3|ly.␠I␠was|␠to|␠to|␠to|␠to|4 1 1 1

### D8701 ␠bed,,,␠I␠the␠I␠the␠bed,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|,|,|,|3 3 3 3
2|␠able␠to␠sleep␠sound|␠I|␠the|␠I|␠the|3 3 3 3
3|ly.␠I␠was|␠bed|,|,|␠the|3 3 3 3

### D8702 ␠bed␠bed␠house␠and␠I␠my␠and␠to␠my␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|␠bed|␠house|␠and|1 1 1 1
2|␠able␠to␠sleep␠sound|␠I|␠my|␠and|␠to|4 1 1 1
3|ly.␠I␠was|␠my|␠and|␠and|␠and|1 1 1 1

### E8701 ␠bed␠a␠I␠bed␠was␠the␠was␠was␠the␠the␠was␠world 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|␠a|␠I|␠bed|1 1 1 1
2|␠able␠to␠sleep␠sound|␠was|␠the|␠was|␠was|1 1 1 1
3|ly.␠I␠was|␠the|␠the|␠was|␠world|1 1 1 1

### E8702 ␠bed␠I,␠I,␠myself␠of␠that.␠were␠was␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bed,␠I␠was|␠bed|␠I|,|␠I|3 3 3 1
2|␠able␠to␠sleep␠sound|,|␠myself|␠of|␠that|3 3 3 3
3|ly.␠I␠was|.|␠were|␠was|␠that|3 3 3 3

## 72 GUM_voyage_isfahan-2 

输入 Isfahan (Persian: اصفهان, also known as Esfahan) 

原生 ␠is␠a␠city␠in␠the␠western␠part␠of␠Iran,␠located␠on 

原文 ␠is␠a␠city␠in␠central␠Iran,␠south␠of␠Tehran␠and␠is

### A8701 ␠is␠city␠city␠is␠located␠in␠located␠in␠the␠Iran␠province, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠city|␠city|␠is|2 2 2 2
2|␠the␠western␠part␠of|␠located|␠in|␠located|␠in|2 2 2 2
3|␠Iran,␠located␠on|␠the|␠Iran|␠province|,|2 2 2 2

### A8702 ␠is␠is␠is␠of␠Iran␠the␠province␠of␠Is␠of␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠is|␠is|␠of|1 1 1 1
2|␠the␠western␠part␠of|␠Iran|␠the|␠province|␠of|3 1 1 1
3|␠Iran,␠located␠on|␠Is|␠of|␠is|␠of|4 1 1 1

### B8701 ␠is␠is␠is␠of␠the␠Iran␠Iran␠of␠the␠is␠Iran. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠is|␠is|␠of|1 1 1 1
2|␠the␠western␠part␠of|␠the|␠Iran|␠Iran|␠of|1 1 1 1
3|␠Iran,␠located␠on|␠the|␠is|␠Iran|.|4 1 1 1

### B8702 ␠is␠is␠is␠the␠capital␠capital␠the␠the␠Persian␠city␠city␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠is|␠is|␠the|3 1 1 3
2|␠the␠western␠part␠of|␠capital|␠capital|␠the|␠the|2 1 1 3
3|␠Iran,␠located␠on|␠Persian|␠city|␠city|␠the|2 1 1 3

### C8701 ␠is␠is␠the␠are␠of␠city␠of␠of␠the␠Persian␠of, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠is|␠the|␠are|1 1 1 1
2|␠the␠western␠part␠of|␠of|␠city|␠of|␠of|1 1 1 1
3|␠Iran,␠located␠on|␠the|␠Persian|␠of|,|1 1 1 1

### C8702 ␠is␠is␠is␠the␠capital␠largest␠city␠of␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠is|␠is|␠the|4 1 1 1
2|␠the␠western␠part␠of|␠capital|␠largest|␠city|␠of|4 1 1 1
3|␠Iran,␠located␠on|␠the|␠the|␠the|␠the|4 1 1 1

### D8701 ␠is␠the␠a␠the␠capital␠city␠of␠the␠province␠Persian␠of␠province 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠the|␠a|␠the|3 3 3 3
2|␠the␠western␠part␠of|␠capital|␠city|␠of|␠the|3 3 3 3
3|␠Iran,␠located␠on|␠province|␠Persian|␠of|␠province|3 3 3 3

### D8702 ␠is是␠and␠in␠the伊朗␠and␠and␠is和␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|是|␠and|␠in|1 1 1 1
2|␠the␠western␠part␠of|␠the|伊朗|␠and|␠and|1 1 1 1
3|␠Iran,␠located␠on|␠is|和|␠and|␠and|1 1 1 1

### E8701 ␠is␠is␠is␠city␠in␠of␠in␠Iran␠of␠the␠Iran␠Iran 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠is|␠is|␠city|1 1 1 1
2|␠the␠western␠part␠of|␠in|␠of|␠in|␠Iran|1 1 1 1
3|␠Iran,␠located␠on|␠of|␠the|␠Iran|␠Iran|1 1 1 1

### E8702 ␠is␠the␠of␠Persian␠and␠of␠of␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠city␠in|␠is|␠the|␠of|␠Persian|3 3 1 1
2|␠the␠western␠part␠of|␠and|␠of|␠of|␠of|3 1 1 1
3|␠Iran,␠located␠on|␠the|␠of|␠of|␠of|3 3 3 1

## 73 GUM_fiction_wedding-30 

输入 My page jumped out of bed as if crazed, looking more dead than alive, and you 

原生 ␠can't␠even␠tell␠if␠it's␠a␠real␠person␠or␠a 

原文 ␠can␠imagine␠how␠I␠felt␠when␠he␠cried,␠“They're

### A8701 ␠could'd␠can␠you␠tell␠see␠to.␠I␠I␠was␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠could|'d|␠can|␠you|2 1 2 2
2|␠if␠it's␠a|␠tell|␠see|␠to|.|2 2 2 2
3|␠real␠person␠or␠a|␠I|␠I|␠was|␠is|2 2 2 1

### A8702 ␠couldn␠me␠had␠the␠feeling␠to␠site␠the␠page␠of␠website.↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠couldn|␠me|␠had|␠the|1 3 1 1
2|␠if␠it's␠a|␠feeling|␠to|␠site|␠the|1 3 1 1
3|␠real␠person␠or␠a|␠page|␠of|␠website|.↵↵|1 3 1 1

### B8701 ␠can␠are,␠me,␠is,.␠I␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠can|␠are|,|␠me|1 1 1 1
2|␠if␠it's␠a|,|␠is|,|.|1 1 1 1
3|␠real␠person␠or␠a|␠I|␠is|,|␠of|3 1 1 1

### B8702 ␠could,␠you了.,␠you了,,␠you了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠could|,|␠you|了|2 2 2 3
2|␠if␠it's␠a|.|,|␠you|了|3 3 2 3
3|␠real␠person␠or␠a|,|,|␠you|了|3 3 2 3

### C8701 ␠can␠can␠the␠were.␠that␠a␠were.␠that␠a␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠can|␠can|␠the|␠were|4 4 4 1
2|␠if␠it's␠a|.|␠that|␠a|␠were|4 4 4 1
3|␠real␠person␠or␠a|.|␠that|␠a|␠were|4 4 4 1

### C8702 ␠can␠couldn␠it␠a␠light..␠in␠a␠a␠the␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠can|␠couldn|␠it|␠a|4 1 1 1
2|␠if␠it's␠a|␠light|.|.|␠in|4 1 1 1
3|␠real␠person␠or␠a|␠a|␠a|␠the|␠a|4 1 1 1

### D8701 ␠can␠the␠a␠the␠page...␠I.␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠can|␠the|␠a|␠the|3 3 3 3
2|␠if␠it's␠a|␠page|.|.|.|3 3 3 3
3|␠real␠person␠or␠a|␠I|.|␠a|␠the|3 3 3 3

### D8702 ␠can␠me␠and␠to␠and␠me␠and␠to␠and␠me␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠can|␠me|␠and|␠to|1 1 1 1
2|␠if␠it's␠a|␠and|␠me|␠and|␠to|1 1 1 1
3|␠real␠person␠or␠a|␠and|␠me|␠and|␠to|1 1 1 1

### E8701 ␠couldinged␠it␠with␠it␠it␠it␠iting␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠could|ing|ed|␠it|1 1 1 1
2|␠if␠it's␠a|␠with|␠it|␠it|␠it|1 1 1 1
3|␠real␠person␠or␠a|␠it|ing|␠it|␠it|1 1 1 1

### E8702 ␠can␠were␠of␠that.␠it␠was␠it.␠that␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠can't␠even␠tell|␠can|␠were|␠of|␠that|3 3 3 1
2|␠if␠it's␠a|.|␠it|␠was|␠it|3 3 3 3
3|␠real␠person␠or␠a|.|␠that|␠of|␠that|3 3 3 1

## 74 GUM_fiction_wedding-2 

输入 A ROMANCE IN EIGHT DAYS by JOHANN VALENTIN AND 

原生 ERSON↵↵The␠story␠of␠the␠life␠of␠the␠great␠American 

原文 REAE␠in␠a␠new␠version␠by␠JOHN␠CROWLEY␠illustrated

### A8701 ER␠THE␠I,␠a␠a␠the,␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|␠THE|␠I|,|4 1 2 2
2|␠story␠of␠the␠life|␠a|␠a|␠the|,|2 2 2 2
3|␠of␠the␠great␠American|␠a|␠a|␠a|,|2 2 2 2

### A8702 REW↵↵↵↵␠of␠the␠the␠is␠of␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|REW|↵↵|↵↵|␠of|2 1 1 1
2|␠story␠of␠the␠life|␠the|␠the|␠is|␠of|1 1 1 1
3|␠of␠the␠great␠American|␠the|␠the|␠the|␠of|3 3 1 1

### B8701 ER↵↵↵↵↵↵THE␠is,␠of␠all,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|↵↵|↵↵|↵↵|4 1 1 1
2|␠story␠of␠the␠life|THE|␠is|,|␠of|1 1 1 1
3|␠of␠the␠great␠American|␠all|,|,|,|1 1 1 1

### B8702 ER␠␠THE␠THEAT,is␠of␠course␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|␠|␠THE|␠THE|2 2 2 3
2|␠story␠of␠the␠life|AT|,|is|␠of|2 1 2 1
3|␠of␠the␠great␠American|␠course|␠a|␠a|␠the|2 2 2 3

### C8701 ER↵↵␠is␠are␠a␠a␠a␠are␠a␠a␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|↵↵|␠is|␠are|4 4 1 1
2|␠story␠of␠the␠life|␠a|␠a|␠a|␠are|4 4 1 1
3|␠of␠the␠great␠American|␠a|␠a|␠a|␠are|4 1 1 1

### C8702 ER↵␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|↵|␠the|␠the|4 1 4 1
2|␠story␠of␠the␠life|␠the|␠the|␠the|␠the|4 1 1 1
3|␠of␠the␠great␠American|␠the|␠the|␠the|␠the|4 1 1 1

### D8701 ER.↵↵␠the␠story␠of␠a␠the␠love␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|.|↵↵|␠the|3 3 3 3
2|␠story␠of␠the␠life|␠story|␠of|␠a|␠the|3 3 3 3
3|␠of␠the␠great␠American|␠love|␠of|␠of|␠the|3 3 3 3

### D8702 ER␠the␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|␠the|␠and|␠and|1 1 1 1
2|␠story␠of␠the␠life|␠and|␠and|␠and|␠and|1 1 1 1
3|␠of␠the␠great␠American|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ER␠by␠is␠love␠story␠the␠love␠love␠story␠story␠story␠love 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|␠by|␠is|␠love|4 1 1 1
2|␠story␠of␠the␠life|␠story|␠the|␠love|␠love|1 1 1 1
3|␠of␠the␠great␠American|␠story|␠story|␠story|␠love|1 1 1 1

### E8702 ER␠of␠of␠the␠␠of␠of␠and␠of␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ERSON↵↵The|ER|␠of|␠of|␠the|4 3 1 1
2|␠story␠of␠the␠life|␠|␠of|␠of|␠and|3 3 3 1
3|␠of␠the␠great␠American|␠of|␠of|␠of|␠the|3 3 3 3

## 75 GUM_essay_distraction-18 

输入 When I’m working on a story or novel, I set a modest daily goal — usually a page 

原生 ␠or␠two␠a␠day.␠I’m␠not␠trying␠to␠write␠a 

原文 ␠or␠two␠—␠and␠then␠I␠meet␠it␠every␠day,␠doing

### A8701 ␠or␠or␠per␠or␠a...␠I␠I␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|␠or|␠per|␠or|1 1 2 1
2|.␠I’m␠not|␠a|.|.|.|2 1 2 1
3|␠trying␠to␠write␠a|␠I|␠I|␠I|␠I|2 2 2 2

### A8702 ␠per␠or␠or␠or␠pages␠of␠days.␠Then␠to␠is␠me 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠per|␠or|␠or|␠or|3 3 1 1
2|.␠I’m␠not|␠pages|␠of|␠days|.|3 1 1 1
3|␠trying␠to␠write␠a|␠Then|␠to|␠is|␠me|3 3 1 1

### B8701 ␠or␠or,␠of␠the...␠The␠is␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|␠or|,|␠of|1 1 1 1
2|.␠I’m␠not|␠the|.|.|.|4 1 1 1
3|␠trying␠to␠write␠a|␠The|␠is|␠I|␠of|4 1 1 1

### B8702 ␠or1␠and␠or␠two␠␠and1.␠to␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|1|␠and|␠or|3 3 3 3
2|.␠I’m␠not|␠two|␠|␠and|1|3 3 2 3
3|␠trying␠to␠write␠a|.|␠to|␠and|␠to|3 3 2 3

### C8701 ␠of␠or␠or␠or.␠or.␠of␠the..␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠of|␠or|␠or|␠or|4 4 4 4
2|.␠I’m␠not|.|␠or|.|␠of|4 4 4 4
3|␠trying␠to␠write␠a|␠the|.|.|␠to|4 4 4 4

### C8702 ␠or␠or␠or␠a␠chapter␠.␠a␠day.␠I␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|␠or|␠or|␠a|4 1 1 1
2|.␠I’m␠not|␠chapter|␠|.|␠a|4 1 1 1
3|␠trying␠to␠write␠a|␠day|.|␠I|␠a|4 1 4 1

### D8701 ␠or␠a.␠a␠chapter...␠I␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|␠a|.|␠a|3 3 3 3
2|.␠I’m␠not|␠chapter|.|.|.|3 3 3 3
3|␠trying␠to␠write␠a|␠I|␠a|␠a|␠the|3 3 3 3

### D8702 ␠or␠or␠or␠to␠a␠and␠and␠to␠write␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|␠or|␠or|␠to|1 1 1 1
2|.␠I’m␠not|␠a|␠and|␠and|␠to|1 1 1 1
3|␠trying␠to␠write␠a|␠write|␠and|␠and|␠to|1 1 1 1

### E8701 ␠or ␠or␠or␠two␠to␠day␠word...␠day 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or| |␠or|␠or|1 1 1 1
2|.␠I’m␠not|␠two|␠to|␠day|␠word|4 1 1 1
3|␠trying␠to␠write␠a|.|.|.|␠day|1 1 1 1

### E8702 ␠or␠or␠worth␠worth.␠attention␠of␠of.␠myself␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠or␠two␠a␠day|␠or|␠or|␠worth|␠worth|3 3 3 3
2|.␠I’m␠not|.|␠attention|␠of|␠of|3 3 3 3
3|␠trying␠to␠write␠a|.|␠myself|␠of|␠that|3 3 3 3

## 76 GUM_news_election-11 

输入 Two pan-democratic veteran politicians Lee Cheuk-yan of the Labour Party and Frederick Fung of ADPL 

原生 ,␠who␠are␠both␠from␠the␠same␠party,␠are␠the␠only 

原文 ␠were␠defeated␠in␠this␠constituency,␠with␠Junius␠Ho␠defeating␠Lee

### A8701 ,␠the␠were␠have␠been␠been␠been␠the␠most␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|,|␠the|␠were|␠have|2 2 2 2
2|␠from␠the␠same␠party|␠been|␠been|␠been|␠the|2 2 2 2
3|,␠are␠the␠only|␠most|␠to|␠to|␠of|2 2 2 2

### A8702 ␠were␠been␠were␠the␠winners␠to,␠of␠the␠the,␠elections 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|␠were|␠been|␠were|␠the|1 1 1 1
2|␠from␠the␠same␠party|␠winners|␠to|,|␠of|1 1 1 1
3|,␠are␠the␠only|␠the|␠the|,|␠elections|3 1 1 1

### B8701 ␠are␠are␠have␠the␠candidates␠are␠of␠of␠the␠are␠politics␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|␠are|␠are|␠have|␠the|1 1 1 1
2|␠from␠the␠same␠party|␠candidates|␠are|␠of|␠of|1 1 1 1
3|,␠are␠the␠only|␠the|␠are|␠politics|␠of|2 1 1 1

### B8702 ␠have␠have␠have␠the␠opportunity␠to␠to␠the␠National␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|␠have|␠have|␠have|␠the|3 3 3 3
2|␠from␠the␠same␠party|␠opportunity|␠to|␠to|␠the|3 3 2 3
3|,␠are␠the␠only|␠National|␠to|␠to|␠the|3 3 3 3

### C8701 ␠are␠both␠the␠were␠in␠of␠to␠on␠the␠election␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|␠are|␠both|␠the|␠were|4 1 1 1
2|␠from␠the␠same␠party|␠in|␠of|␠to|␠on|4 1 1 1
3|,␠are␠the␠only|␠the|␠election|␠the|␠were|4 1 1 1

### C8702 ␠areS␠have␠the␠chance␠opportunity␠been␠a␠chance␠chance␠to␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|␠are|S|␠have|␠the|4 1 1 1
2|␠from␠the␠same␠party|␠chance|␠opportunity|␠been|␠a|1 1 1 1
3|,␠are␠the␠only|␠chance|␠chance|␠to|␠in|4 1 1 1

### D8701 ,␠the␠the␠the␠National,␠a␠the␠Democratic␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|,|␠the|␠the|␠the|3 3 3 3
2|␠from␠the␠same␠party|␠National|,|␠a|␠the|3 3 3 3
3|,␠are␠the␠only|␠Democratic|␠the|␠the|␠the|3 3 3 3

### D8702 ,␠the,␠to␠be␠a,␠of␠the␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|,|␠the|,|␠to|1 1 1 1
2|␠from␠the␠same␠party|␠be|␠a|,|␠of|1 1 1 1
3|,␠are␠the␠only|␠the|␠the|,|,|1 1 1 1

### E8701 ␠areake␠a␠party␠in␠to␠the␠party␠of␠of␠the␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|␠are|ake|␠a|␠party|2 1 1 1
2|␠from␠the␠same␠party|␠in|␠to|␠the|␠party|1 1 1 1
3|,␠are␠the␠only|␠of|␠of|␠the|␠party|1 1 1 1

### E8702 ,␠have␠of␠the␠␠who␠of␠the␠␠are␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠who␠are␠both|,|␠have|␠of|␠the|1 1 1 1
2|␠from␠the␠same␠party|␠|␠who|␠of|␠the|3 1 1 1
3|,␠are␠the␠only|␠|␠are|␠of|␠the|3 1 1 1

## 77 GUM_voyage_isfahan-40 

输入 Built during the Safavid period, it is an excellent example of Islamic architecture 

原生 .␠The␠mosque␠is␠a␠large,␠rectangular␠building␠with␠a␠central 

原文 ␠of␠Iran,␠and␠regarded␠as␠one␠of␠the␠masterpieces␠of

### A8701 .␠the␠it␠that␠is␠is␠it␠is␠a␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|.|␠the|␠it|␠that|2 2 2 2
2|␠a␠large,␠rectangular|␠is|␠is|␠it|␠is|2 2 2 2
3|␠building␠with␠a␠central|␠a|␠the|␠the|␠the|2 2 2 2

### A8702 ␠dating␠your␠is␠design␠style␠of␠is.␠The␠the␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|␠dating|␠your|␠is|␠design|3 1 1 1
2|␠a␠large,␠rectangular|␠style|␠of|␠is|.|3 1 1 1
3|␠building␠with␠a␠central|␠The|␠the|␠is|␠of|4 1 1 1

### B8701 ␠in␠Iran,.␠The␠is␠is␠of␠the␠is␠architecture␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|␠in|␠Iran|,|.|1 1 1 1
2|␠a␠large,␠rectangular|␠The|␠is|␠is|␠of|4 1 1 1
3|␠building␠with␠a␠central|␠the|␠is|␠architecture|␠of|1 1 1 1

### B8702 ␠in,␠with␠and␠many,␠the␠the␠most,␠is, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|␠in|,|␠with|␠and|1 1 1 3
2|␠a␠large,␠rectangular|␠many|,|␠the|␠the|3 1 1 3
3|␠building␠with␠a␠central|␠most|,|␠is|,|3 1 1 3

### C8701 ...␠are␠of␠of␠of.␠of␠of␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|.|.|.|␠are|3 4 1 1
2|␠a␠large,␠rectangular|␠of|␠of|␠of|.|4 1 1 1
3|␠building␠with␠a␠central|␠of|␠of|␠the|␠are|4 1 1 1

### C8702 ...␠the␠architectures␠is␠is␠a␠located␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|.|.|.|␠the|4 4 1 1
2|␠a␠large,␠rectangular|␠architecture|s|␠is|␠is|4 1 1 1
3|␠building␠with␠a␠central|␠a|␠located|␠the|␠the|4 1 1 1

### D8701 ␠and␠the␠and␠the␠most...␠Question.␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|␠and|␠the|␠and|␠the|3 3 2 3
2|␠a␠large,␠rectangular|␠most|.|.|.|3 3 3 3
3|␠building␠with␠a␠central|␠Question|.|␠a|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|␠and|␠and|␠and|␠and|1 1 1 1
2|␠a␠large,␠rectangular|␠and|␠and|␠and|␠and|1 1 1 1
3|␠building␠with␠a␠central|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠in.␠architecture␠architecture␠architectureers␠architecture␠architecture␠architecture␠architecture␠architecture␠architecture 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|␠in|.|␠architecture|␠architecture|1 1 1 1
2|␠a␠large,␠rectangular|␠architecture|ers|␠architecture|␠architecture|1 1 1 1
3|␠building␠with␠a␠central|␠architecture|␠architecture|␠architecture|␠architecture|1 1 1 1

### E8702 ..␠of␠the␠building␠is␠of␠the␠type␠type␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠mosque␠is|.|.|␠of|␠the|3 3 3 3
2|␠a␠large,␠rectangular|␠building|␠is|␠of|␠the|3 3 3 1
3|␠building␠with␠a␠central|␠type|␠type|␠of|␠that|3 3 3 3

## 78 GUM_news_soccer-14 

输入 In the injury time, Hwang Hee-Chan's header went 

原生 ␠wide,␠but␠the␠23-year-old␠was␠able␠to 

原文 ␠wide␠to␠the␠left,␠missing␠a␠chance␠to␠equalise␠for

### A8701 ␠wide␠the␠left␠and␠the␠the␠the␠the␠the.␠was. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠wide|␠the|␠left|␠and|2 2 2 2
2|␠23-year|␠the|␠the|␠the|␠the|2 2 2 2
3|-old␠was␠able␠to|␠the|.|␠was|.|2 2 2 2

### A8702 ␠wide␠to'sless␠than␠the's'score␠to's's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠wide|␠to|'s|less|4 3 1 1
2|␠23-year|␠than|␠the|'s|'s|3 1 1 1
3|-old␠was␠able␠to|core|␠to|'s|'s|3 1 1 1

### B8701 ␠wide␠the,␠the␠goal␠was,␠of␠course,,.↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠wide|␠the|,|␠the|2 1 1 1
2|␠23-year|␠goal|␠was|,|␠of|2 1 1 1
3|-old␠was␠able␠to|␠course|,|,|.↵|2 1 1 1

### B8702 ␠wide␠into␠but␠to␠the␠␠but␠the␠ball␠␠was␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠wide|␠into|␠but|␠to|2 2 2 3
2|␠23-year|␠the|␠|␠but|␠the|3 3 2 3
3|-old␠was␠able␠to|␠ball|␠|␠was|␠was|2 2 2 3

### C8701 ␠in␠way␠wide␠to␠the␠␠the␠of␠the␠␠the. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠in|␠way|␠wide|␠to|4 1 1 1
2|␠23-year|␠the|␠|␠the|␠of|4 1 1 1
3|-old␠was␠able␠to|␠the|␠|␠the|.|4 1 1 1

### C8702 ␠in␠into␠the␠the␠goal␠'s's...'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠in|␠into|␠the|␠the|4 1 1 1
2|␠23-year|␠goal|␠|'s|'s|4 1 1 1
3|-old␠was␠able␠to|.|.|.|'s|4 1 1 1

### D8701 ␠wide␠the.␠the....␠The... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠wide|␠the|.|␠the|3 3 3 3
2|␠23-year|.|.|.|.|3 3 3 3
3|-old␠was␠able␠to|␠The|.|.|.|3 3 3 3

### D8702 ␠wide␠the␠and␠and␠was␠the,,␠the␠the,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠wide|␠the|␠and|␠and|4 1 1 1
2|␠23-year|␠was|␠the|,|,|1 1 1 1
3|-old␠was␠able␠to|␠the|␠the|,|␠of|1 1 1 1

### E8701 ␠in␠through␠to␠the␠goal␠the's␠goal.␠the␠goal␠goal 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠in|␠through|␠to|␠the|2 1 1 1
2|␠23-year|␠goal|␠the|'s|␠goal|2 1 1 1
3|-old␠was␠able␠to|.|␠the|␠goal|␠goal|1 1 1 1

### E8702 ␠in␠into␠of␠the␠goal␠goal.␠the␠goal␠goal␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠wide,␠but␠the|␠in|␠into|␠of|␠the|3 3 1 1
2|␠23-year|␠goal|␠goal|.|␠the|1 1 1 1
3|-old␠was␠able␠to|␠goal|␠goal|␠of|␠the|3 1 1 1

## 79 GUM_academic_mutation-12 

输入 In the state of the art, we have found mutation operators, both general purpose 

原生 ␠and␠specialized,␠that␠can␠be␠used␠to␠create␠new␠operators. 

原文 ␠and␠specific␠to␠different␠technologies,␠languages␠and␠paradigms␠[

### A8701 ␠and␠and␠and␠and,,␠operators␠operators␠that␠that␠operators␠operators 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|2 1 2 1
2|␠can␠be␠used␠to|,|,|␠operators|␠operators|2 1 2 1
3|␠create␠new␠operators.|␠that|␠that|␠operators|␠operators|2 1 2 1

### A8702 ␠operators␠and␠and␠and␠operators␠operators␠operators␠operators␠operators␠operators␠operators␠operators 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠operators|␠and|␠and|␠and|3 3 3 1
2|␠can␠be␠used␠to|␠operators|␠operators|␠operators|␠operators|3 3 1 1
3|␠create␠new␠operators.|␠operators|␠operators|␠operators|␠operators|3 3 1 1

### B8701 ␠and␠and␠operators␠and␠specific␠are␠operators.␠The␠is␠operators␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠operators|␠and|1 1 1 1
2|␠can␠be␠used␠to|␠specific|␠are|␠operators|.|1 1 1 1
3|␠create␠new␠operators.|␠The|␠is|␠operators|␠is|4 1 1 1

### B8702 ␠and␠and␠and␠and␠operators,␠which␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|3 2 2 3
2|␠can␠be␠used␠to|␠operators|,|␠which|␠and|3 3 2 3
3|␠create␠new␠operators.|␠and|␠and|␠and|␠and|3 3 3 3

### C8701 ␠and␠and␠and␠and,␠and,␠are␠of..␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|4 4 4 4
2|␠can␠be␠used␠to|,|␠and|,|␠are|4 4 4 1
3|␠create␠new␠operators.|␠of|.|.|␠are|4 4 4 1

### C8702 ␠and␠and␠and␠and␠and␠and.␠operators...␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|4 1 4 1
2|␠can␠be␠used␠to|␠and|␠and|.|␠operators|4 1 4 1
3|␠create␠new␠operators.|.|.|.|␠a|4 1 1 1

### D8701 ␠and␠and␠and␠and␠and...␠and↵↵␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|3 3 2 3
2|␠can␠be␠used␠to|␠and|.|.|.|3 3 3 3
3|␠create␠new␠operators.|␠and|↵↵|␠a|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|3 1 1 1
2|␠can␠be␠used␠to|␠and|␠and|␠and|␠and|4 1 1 1
3|␠create␠new␠operators.|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠and␠and␠operators␠and␠that␠specifically␠operators␠operators␠that␠operators␠operators␠operators 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠operators|␠and|2 1 1 1
2|␠can␠be␠used␠to|␠that|␠specifically|␠operators|␠operators|2 1 1 1
3|␠create␠new␠operators.|␠that|␠operators|␠operators|␠operators|1 1 1 1

### E8702 ␠and␠and␠and␠and.␠specific␠of␠that␠state␠particular␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠specialized,␠that|␠and|␠and|␠and|␠and|3 3 3 3
2|␠can␠be␠used␠to|.|␠specific|␠of|␠that|3 3 3 3
3|␠create␠new␠operators.|␠state|␠particular|␠of|␠that|3 3 3 3

## 80 GUM_academic_mutation-33 

输入 A Geofence is determined by a geographical location expressed in 

原生 ␠latitude␠and␠longitude.␠The␠Geofence␠is␠a␠set␠of 

原文 ␠terms␠of␠latitude,␠longitude,␠and␠a␠radius␠around␠that␠location

### A8701 ␠latitude␠a␠coordinates␠and␠a␠a␠the␠a␠time␠time␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|␠a|␠coordinates|␠and|2 2 2 2
2|␠The␠Geofence|␠a|␠a|␠the|␠a|2 2 2 2
3|␠is␠a␠set␠of|␠time|␠time|␠of|␠of|2 2 2 2

### A8702 ␠latitude␠coordinates␠format␠coordinates(latitude␠and␠in.␠The␠the␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|␠coordinates|␠format|␠coordinates|4 3 1 1
2|␠The␠Geofence|(latitude|␠and|␠in|.|3 3 3 3
3|␠is␠a␠set␠of|␠The|␠the|␠is|␠the|3 3 1 1

### B8701 ␠latitude␠units␠format.␠The␠is␠is␠is␠the␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|␠units|␠format|.|4 1 1 1
2|␠The␠Geofence|␠The|␠is|␠is|␠is|4 1 1 1
3|␠is␠a␠set␠of|␠the|␠is|␠is|␠of|1 1 1 1

### B8702 ␠latitude␠coordinates␠latitude␠the␠location␠longitude␠longitude␠the␠location␠the␠location␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|␠coordinates|␠latitude|␠the|4 3 2 3
2|␠The␠Geofence|␠location|␠longitude|␠longitude|␠the|3 3 3 3
3|␠is␠a␠set␠of|␠location|␠the|␠location|␠the|3 3 3 3

### C8701 ␠the␠coordinates␠format␠are␠of␠latitude.␠are␠of␠of␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠the|␠coordinates|␠format|␠are|4 1 1 1
2|␠The␠Geofence|␠of|␠latitude|.|␠are|4 4 1 4
3|␠is␠a␠set␠of|␠of|␠of|␠the|␠are|4 1 4 1

### C8702 ␠a␠a␠a␠the␠ge␠a␠and␠a␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠a|␠a|␠a|␠the|4 4 1 1
2|␠The␠Geofence|␠ge|␠a|␠and|␠a|4 1 1 1
3|␠is␠a␠set␠of|␠a|␠a|␠a|␠a|4 1 1 1

### D8701 ␠latitude...␠A.␠the␠the␠B␠B␠B␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|.|.|.|3 3 3 3
2|␠The␠Geofence|␠A|.|␠the|␠the|3 3 3 3
3|␠is␠a␠set␠of|␠B|␠B|␠B|␠the|3 3 3 3

### D8702 ␠latitude␠latitude-␠and␠longitude␠longitude␠and␠longitude␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|␠latitude|-|␠and|4 1 1 1
2|␠The␠Geofence|␠longitude|␠longitude|␠and|␠longitude|1 1 1 1
3|␠is␠a␠set␠of|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠latitude␠the.␠format.␠the␠format␠format␠is␠provided␠is␠format 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠latitude|␠the|.|␠format|2 1 1 1
2|␠The␠Geofence|.|␠the|␠format|␠format|1 1 1 1
3|␠is␠a␠set␠of|␠is|␠provided|␠is|␠format|1 1 1 1

### E8702 ␠the␠coordinates␠of␠distance␠and␠distance␠from␠distance,␠or␠or␠or 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠latitude␠and␠longitude.|␠the|␠coordinates|␠of|␠distance|4 3 1 1
2|␠The␠Geofence|␠and|␠distance|␠from|␠distance|3 3 3 3
3|␠is␠a␠set␠of|,|␠or|␠or|␠or|3 3 3 3

## 81 GUM_voyage_isfahan-62 

输入 It is rich in naturalistic wall paintings by Reza Abbassi 

原生 ,␠a␠renowned␠Iranian␠artist,␠and␠the␠work␠is␠a␠perfect 

原文 ,␠the␠court␠painter␠of␠Shah␠Abbas␠I,␠and␠his␠pupils

### A8701 ,,,,␠and␠a␠is,␠in,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|,|,|,|,|2 2 2 2
2|␠artist,␠and␠the|␠and|␠a|␠is|,|2 2 2 2
3|␠work␠is␠a␠perfect|␠in|,|,|,|2 2 2 2

### A8702 ␠Shir␠and␠and␠of␠Iranian␠the␠the␠of␠Iranian␠the␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|␠Shir|␠and|␠and|␠of|1 1 1 1
2|␠artist,␠and␠the|␠Iranian|␠the|␠the|␠of|3 1 1 1
3|␠work␠is␠a␠perfect|␠Iranian|␠the|␠and|␠of|1 1 1 1

### B8701 ␠and␠and,␠and␠the␠is,␠of␠course␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|␠and|␠and|,|␠and|1 1 1 1
2|␠artist,␠and␠the|␠the|␠is|,|␠of|1 1 1 1
3|␠work␠is␠a␠perfect|␠course|␠is|,|␠of|1 1 1 1

### B8702 ,,␠and␠and,,␠are,␠and,␠and, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|,|,|␠and|␠and|1 2 2 3
2|␠artist,␠and␠the|,|,|␠are|,|2 2 2 3
3|␠work␠is␠a␠perfect|␠and|,|␠and|,|2 2 2 3

### C8701 ,␠the␠the␠are␠of␠of␠of␠of␠of␠of␠of␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|,|␠the|␠the|␠are|1 1 1 1
2|␠artist,␠and␠the|␠of|␠of|␠of|␠of|4 1 1 1
3|␠work␠is␠a␠perfect|␠of|␠of|␠of|␠are|4 1 1 1

### C8702 ␠and␠and␠the␠the␠artists␠is␠the␠most␠a.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|␠and|␠and|␠the|␠the|4 1 1 1
2|␠artist,␠and␠the|␠artist|s|␠is|␠the|4 1 1 1
3|␠work␠is␠a␠perfect|␠most|␠a|.|␠the|4 1 1 1

### D8701 ␠and␠the␠and␠the␠works␠of␠of␠the␠artist... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|␠and|␠the|␠and|␠the|3 3 3 3
2|␠artist,␠and␠the|␠works|␠of|␠of|␠the|2 3 2 3
3|␠work␠is␠a␠perfect|␠artist|.|.|.|3 3 3 3

### D8702 ␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|␠and|␠and|␠and|␠and|1 1 1 1
2|␠artist,␠and␠the|␠and|␠and|␠and|␠and|1 1 1 1
3|␠work␠is␠a␠perfect|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠and␠the␠and␠style␠of␠of␠of␠style␠of␠of␠of␠style 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|␠and|␠the|␠and|␠style|1 1 1 1
2|␠artist,␠and␠the|␠of|␠of|␠of|␠style|1 1 1 1
3|␠work␠is␠a␠perfect|␠of|␠of|␠of|␠style|1 1 1 1

### E8702 ,␠who␠of␠and␠the␠who␠of␠the␠␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠a␠renowned␠Iranian|,|␠who|␠of|␠and|3 3 1 1
2|␠artist,␠and␠the|␠the|␠who|␠of|␠the|3 3 1 1
3|␠work␠is␠a␠perfect|␠|␠of|␠of|␠the|3 3 1 3

## 82 GUM_whow_parachute-25 

输入 If you are of a religious turn of mind, you may wish at this point 

原生 ␠to␠have␠a␠look␠at␠the␠Bible.␠The␠Bible␠is␠the 

原文 ␠to␠offer␠a␠prayer␠to␠a␠god,␠goddess,␠protective␠spirit

### A8701 ␠to␠to␠you␠that␠you␠is␠is␠is␠a␠you␠you␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠you|␠that|2 2 2 2
2|␠at␠the␠Bible.|␠you|␠is|␠is|␠is|2 2 2 2
3|␠The␠Bible␠is␠the|␠a|␠you|␠you|␠is|2 2 2 2

### A8702 ␠to␠your␠to␠to␠God␠your␠conference␠the␠day␠function␠event␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠your|␠to|␠to|3 3 1 3
2|␠at␠the␠Bible.|␠God|␠your|␠conference|␠the|3 3 1 1
3|␠The␠Bible␠is␠the|␠day|␠function|␠event|␠of|3 3 1 1

### B8701 ␠to␠to␠to␠to␠the␠to␠to.␠The␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠to|␠to|3 1 1 1
2|␠at␠the␠Bible.|␠the|␠to|␠to|.|4 1 1 1
3|␠The␠Bible␠is␠the|␠The|␠to|␠to|␠of|4 1 1 1

### B8702 ␠to␠to␠to␠to␠read␠to␠to␠the␠Bible,␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠to|␠to|2 3 2 3
2|␠at␠the␠Bible.|␠read|␠to|␠to|␠the|2 2 2 3
3|␠The␠Bible␠is␠the|␠Bible|,|␠to|␠to|2 1 1 3

### C8701 ␠to␠to␠a␠were␠of␠of␠a␠that␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠a|␠were|4 4 4 4
2|␠at␠the␠Bible.|␠of|␠of|␠a|␠that|4 4 1 1
3|␠The␠Bible␠is␠the|␠of|␠of|␠a|␠are|4 4 1 1

### C8702 ␠to␠to␠to␠a␠religious␠a␠to␠the␠religious␠a␠to␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠to|␠a|4 1 4 1
2|␠at␠the␠Bible.|␠religious|␠a|␠to|␠the|4 1 1 1
3|␠The␠Bible␠is␠the|␠religious|␠a|␠to|␠a|4 1 1 1

### D8701 ␠to␠to␠to␠the␠Bible␠of,␠the␠Bible␠of,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠to|␠the|3 3 3 3
2|␠at␠the␠Bible.|␠Bible|␠of|,|␠the|3 3 3 3
3|␠The␠Bible␠is␠the|␠Bible|␠of|,|␠the|3 3 3 3

### D8702 ␠to␠to␠of␠to␠the␠the␠and␠to␠the␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠of|␠to|1 1 1 1
2|␠at␠the␠Bible.|␠the|␠the|␠and|␠to|1 1 1 1
3|␠The␠Bible␠is␠the|␠the|␠and|␠and|␠to|1 1 1 1

### E8701 ␠to␠to␠to␠to␠think␠the␠to␠religion␠to␠to␠to␠view 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠to|␠to|␠to|2 1 1 1
2|␠at␠the␠Bible.|␠think|␠the|␠to|␠religion|1 1 1 1
3|␠The␠Bible␠is␠the|␠to|␠to|␠to|␠view|1 1 1 1

### E8702 ␠to␠that␠to␠that␠to␠particular␠of␠that.␠you␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠have␠a␠look|␠to|␠that|␠to|␠that|3 3 3 3
2|␠at␠the␠Bible.|␠to|␠particular|␠of|␠that|3 3 3 3
3|␠The␠Bible␠is␠the|.|␠you|␠of|␠that|3 3 3 3

## 83 GUM_news_election-15 

输入 Pan-democrat Lam Cheuk-ting from the Democratic Party and local 

原生 ␠politician,␠has␠been␠arrested␠on␠suspicion␠of␠corruption␠and␠money␠laundering 

原文 ist␠group␠Youngspiration's␠Baggio␠Leung␠were␠successfully

### A8701 ␠politician␠Lam␠leader,␠have␠a␠the,␠and␠been␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|␠Lam|␠leader|,|2 2 2 2
2|␠arrested␠on␠suspicion␠of|␠have|␠a|␠the|,|2 2 2 2
3|␠corruption␠and␠money␠laundering|␠and|␠been|␠they|␠of|2 2 2 2

### A8702 ␠politician␠chairman,␠Teng,␠from,␠the␠the␠Party␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|␠chairman|,|␠T|1 1 1 1
2|␠arrested␠on␠suspicion␠of|eng|,|␠from|,|1 1 1 1
3|␠corruption␠and␠money␠laundering|␠the|␠the|␠Party|␠of|1 1 1 1

### B8701 ␠politicianang␠leader␠of␠the␠is,␠of␠the␠is␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|ang|␠leader|␠of|2 1 1 1
2|␠arrested␠on␠suspicion␠of|␠the|␠is|,|␠of|2 1 1 1
3|␠corruption␠and␠money␠laundering|␠the|␠is|␠the|␠of|2 1 1 1

### B8702 ␠politician,1␠the␠main,␠said␠the␠main,␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|,|1|␠the|3 2 2 3
2|␠arrested␠on␠suspicion␠of|␠main|,|␠said|␠the|2 2 2 3
3|␠corruption␠and␠money␠laundering|␠main|,|␠is|␠the|3 2 2 3

### C8701 ␠politician␠party␠leader␠are␠among␠to␠the␠are␠the␠the␠the␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|␠party|␠leader|␠are|1 1 1 1
2|␠arrested␠on␠suspicion␠of|␠among|␠to|␠the|␠are|4 1 1 1
3|␠corruption␠and␠money␠laundering|␠the|␠the|␠the|␠are|4 1 1 1

### C8702 ␠politician代表␠Li␠Li␠from␠from␠have␠Li␠Ke␠have␠Party␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|代表|␠Li|␠Li|1 1 1 1
2|␠arrested␠on␠suspicion␠of|␠from|␠from|␠have|␠Li|1 1 1 1
3|␠corruption␠and␠money␠laundering|␠Ke|␠have|␠Party|␠the|1 1 1 1

### D8701 ␠politician-,␠the␠first-,␠the␠first-␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|-|,|␠the|2 3 3 3
2|␠arrested␠on␠suspicion␠of|␠first|-|,|␠the|3 3 3 3
3|␠corruption␠and␠money␠laundering|␠first|-|␠a|␠the|3 3 3 3

### D8702 ␠politician␠in-,␠has␠a,␠of␠a␠the,␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠politician|␠in|-|,|1 1 1 1
2|␠arrested␠on␠suspicion␠of|␠has|␠a|,|␠of|1 1 1 1
3|␠corruption␠and␠money␠laundering|␠a|␠the|,|␠to|1 1 1 1

### E8701 ␠leaderi␠Li␠Party␠of␠the␠have␠party␠have␠the␠Li␠party 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠leader|i|␠Li|␠Party|1 1 1 1
2|␠arrested␠on␠suspicion␠of|␠of|␠the|␠have|␠party|1 1 1 1
3|␠corruption␠and␠money␠laundering|␠have|␠the|␠Li|␠party|1 1 1 1

### E8702 ␠leader␠have␠of␠the␠the␠who␠of␠the␠␠who␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠politician,␠has␠been|␠leader|␠have|␠of|␠the|1 1 1 1
2|␠arrested␠on␠suspicion␠of|␠the|␠who|␠of|␠the|3 1 1 1
3|␠corruption␠and␠money␠laundering|␠|␠who|␠of|␠the|3 1 1 1

## 84 GUM_vlog_covid-53 

输入 When you drink, you can still, for example, I took like 

原生 ␠a␠drink␠of␠water,␠I␠can␠still␠feel␠the␠water␠in 

原文 ␠a␠ginger␠shot␠this␠morning,␠and␠it␠had␠cayenne

### A8701 ␠a␠a␠a␠a␠a␠a␠to␠a␠a␠a␠to␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|␠a|␠a|␠a|2 1 2 1
2|,␠I␠can␠still|␠a|␠a|␠to|␠a|2 1 2 1
3|␠feel␠the␠water␠in|␠a|␠a|␠to|␠a|2 1 2 2

### A8702 ␠this␠to␠to␠of␠my␠the␠to␠the␠my␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠this|␠to|␠to|␠of|1 3 1 1
2|,␠I␠can␠still|␠my|␠the|␠to|␠the|1 3 1 1
3|␠feel␠the␠water␠in|␠my|␠to|␠to|␠of|1 1 1 1

### B8701 ␠a␠to␠to.␠I␠to,.␠I␠to␠to, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|␠to|␠to|.|1 1 1 1
2|,␠I␠can␠still|␠I|␠to|,|.|3 1 1 1
3|␠feel␠the␠water␠in|␠I|␠to|␠to|,|3 1 1 1

### B8702 ␠a,␠you␠the,,␠you␠the␠drink,␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|,|␠you|␠the|2 2 2 3
2|,␠I␠can␠still|,|,|␠you|␠the|2 2 2 3
3|␠feel␠the␠water␠in|␠drink|,|␠you|␠you|1 2 2 3

### C8701 ,␠I␠a␠were,␠I,␠were,␠I,␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|,|␠I|␠a|␠were|4 4 4 1
2|,␠I␠can␠still|,|␠I|,|␠were|4 4 4 1
3|␠feel␠the␠water␠in|,|␠I|,|␠were|4 4 4 1

### C8702 ␠a␠a␠in␠a␠sentence␠a␠in␠a␠in␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|␠a|␠in|␠a|4 1 4 1
2|,␠I␠can␠still|␠sentence|␠a|␠in|␠a|4 1 1 1
3|␠feel␠the␠water␠in|␠in|␠a|␠a|␠a|4 1 1 1

### D8701 ␠a␠drink␠a␠the␠water␠of.␠the␠water↵↵␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|␠drink|␠a|␠the|3 3 3 3
2|,␠I␠can␠still|␠water|␠of|.|␠the|3 3 3 3
3|␠feel␠the␠water␠in|␠water|↵↵|␠a|␠the|3 3 3 3

### D8702 ␠a␠and␠and␠to␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|␠and|␠and|␠to|1 1 1 1
2|,␠I␠can␠still|␠and|␠and|␠and|␠and|1 1 1 1
3|␠feel␠the␠water␠in|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠this␠a␠a␠the␠a␠the␠a␠a␠a␠the␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠this|␠a|␠a|␠the|1 1 1 1
2|,␠I␠can␠still|␠a|␠the|␠a|␠a|1 1 1 1
3|␠feel␠the␠water␠in|␠a|␠the|␠a|␠a|1 1 1 1

### E8702 ␠a␠things␠of␠that.␠yesterday␠of␠that..↵↵␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠drink␠of␠water|␠a|␠things|␠of|␠that|3 3 3 3
2|,␠I␠can␠still|.|␠yesterday|␠of|␠that|3 3 3 3
3|␠feel␠the␠water␠in|.|.↵↵|␠of|␠that|3 3 3 3

## 85 GUM_bio_fillmore-2 

输入 Charles J. Fillmore (August 9, 1929 – February 13,  

原生 2016)␠was␠an␠American␠politician␠who␠served␠as 

原文 2014)␠was␠an␠American␠linguist␠and␠Professor

### A8701 2␠))␠was␠was␠was␠was␠a␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|␠|)|)|2 2 2 2
2|)␠was␠an␠American|␠was|␠was|␠was|␠was|2 2 2 2
3|␠politician␠who␠served␠as|␠a|␠a|␠a|␠the|2 2 2 2

### A8702 1␠to␠is␠of␠the␠the,␠of␠the␠and␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|1|␠to|␠is|␠of|3 1 1 1
2|)␠was␠an␠American|␠the|␠the|,|␠of|1 1 1 1
3|␠politician␠who␠served␠as|␠the|␠and|␠and|␠of|1 1 1 1

### B8701 2),␠of␠the␠is,␠of␠the,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|)|,|␠of|1 1 1 1
2|)␠was␠an␠American|␠the|␠is|,|␠of|2 1 1 1
3|␠politician␠who␠served␠as|␠the|,|,|,|2 1 1 1

### B8702 2␠␠was191119111 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|␠|␠was|1|3 3 3 3
2|)␠was␠an␠American|9|1|1|1|2 2 2 3
3|␠politician␠who␠served␠as|9|1|1|1|3 2 2 3

### C8701 2␠of␠was␠were␠a␠of␠a.␠of␠of␠of␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|␠of|␠was|␠were|4 1 1 1
2|)␠was␠an␠American|␠a|␠of|␠a|.|4 1 1 1
3|␠politician␠who␠served␠as|␠of|␠of|␠of|␠were|1 1 1 1

### C8702 22)␠was␠an␠a␠a␠a␠a␠a␠who␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|2|)|␠was|1 1 1 1
2|)␠was␠an␠American|␠an|␠a|␠a|␠a|4 1 1 1
3|␠politician␠who␠served␠as|␠a|␠a|␠who|␠who|1 1 1 1

### D8701 2)␠ein␠the␠German␠of␠a␠theosoph␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|)|␠ein|␠the|3 3 2 3
2|)␠was␠an␠American|␠German|␠of|␠a|␠the|3 3 3 3
3|␠politician␠who␠served␠as|osoph|␠of|␠of|␠the|3 3 3 3

### D8702 1州,␠1州,,␠Michigan州,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|1|州|,|␠|1 1 1 1
2|)␠was␠an␠American|1|州|,|,|1 1 1 1
3|␠politician␠who␠served␠as|␠Michigan|州|,|,|1 1 1 1

### E8701 2␠))␠was␠was␠was␠president␠of␠of␠president␠president 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|␠|)|)|1 1 1 1
2|)␠was␠an␠American|␠was|␠was|␠was|␠president|1 1 1 1
3|␠politician␠who␠served␠as|␠of|␠of|␠president|␠president|1 1 1 1

### E8702 2␠was)␠was␠a␠of␠of␠the␠United␠of␠of␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2016|2|␠was|)|␠was|1 1 1 1
2|)␠was␠an␠American|␠a|␠of|␠of|␠the|1 1 1 1
3|␠politician␠who␠served␠as|␠United|␠of|␠of|␠who|3 1 1 1

## 86 GUM_bio_fillmore-6 

输入 A three–day conference was held at UC Berkeley in celebration of his 

原生 ␠life␠and␠work.␠The␠conference␠was␠organized␠by␠the␠Berkeley␠Center 

原文 ␠80th␠birthday␠in␠2009.

### A8701 ␠life.'s.␠The,␠The,␠conference,␠he, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|.|'s|.|2 2 2 2
2|␠The␠conference␠was␠organized|␠The|,|␠The|,|2 2 2 2
3|␠by␠the␠Berkeley␠Center|␠conference|,|␠he|,|2 2 2 2

### A8702 ␠life.␠conference.␠The␠the␠was␠was␠attended␠to␠conference␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|.|␠conference|.|1 1 1 1
2|␠The␠conference␠was␠organized|␠The|␠the|␠was|␠was|3 3 1 1
3|␠by␠the␠Berkeley␠Center|␠attended|␠to|␠conference|␠of|3 3 1 1

### B8701 ␠life␠and,.␠The␠is,␠of␠course␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|␠and|,|.|1 1 1 1
2|␠The␠conference␠was␠organized|␠The|␠is|,|␠of|4 1 1 1
3|␠by␠the␠Berkeley␠Center|␠course|␠is|,|.|2 1 1 1

### B8702 ␠life,␠was␠and␠his␠his␠was␠his.,␠was. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|,|␠was|␠and|3 2 2 3
2|␠The␠conference␠was␠organized|␠his|␠his|␠was|␠his|3 3 3 3
3|␠by␠the␠Berkeley␠Center|.|,|␠was|.|2 2 2 3

### C8701 ␠␠death␠and.␠of␠of␠the␠were␠of␠of␠of␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠|␠death|␠and|.|1 1 1 1
2|␠The␠conference␠was␠organized|␠of|␠of|␠the|␠were|4 4 1 1
3|␠by␠the␠Berkeley␠Center|␠of|␠of|␠of|␠were|4 1 1 1

### C8702 ␠life逝世.␠the␠conference␠conference␠was␠was␠held␠called␠held␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|逝世|.|␠the|4 1 1 1
2|␠The␠conference␠was␠organized|␠conference|␠conference|␠was|␠was|4 1 1 1
3|␠by␠the␠Berkeley␠Center|␠held|␠called|␠held|␠the|4 1 1 1

### D8701 ␠lifeth..␠The␠was␠a␠the␠conference␠day␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|th|.|.|3 3 3 3
2|␠The␠conference␠was␠organized|␠The|␠was|␠a|␠the|3 3 3 3
3|␠by␠the␠Berkeley␠Center|␠conference|␠day|␠of|␠of|3 3 3 3

### D8702 ␠life␠and␠and␠and␠his␠and␠and␠of␠his␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|␠and|␠and|␠and|1 1 1 1
2|␠The␠conference␠was␠organized|␠his|␠and|␠and|␠of|1 1 1 1
3|␠by␠the␠Berkeley␠Center|␠his|␠and|␠and|␠and|1 1 1 1

### E8701 ␠life␠anniversary␠birthday␠contributions␠to␠to␠his␠contributions␠to␠to␠mathematics␠mathematics 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠life|␠anniversary|␠birthday|␠contributions|2 1 1 1
2|␠The␠conference␠was␠organized|␠to|␠to|␠his|␠contributions|1 1 1 1
3|␠by␠the␠Berkeley␠Center|␠to|␠to|␠mathematics|␠mathematics|1 1 1 1

### E8702 ␠work␠death.ness.␠of␠of␠the.␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠life␠and␠work.|␠work|␠death|.|ness|3 3 1 1
2|␠The␠conference␠was␠organized|.|␠of|␠of|␠the|3 3 3 1
3|␠by␠the␠Berkeley␠Center|.|␠of|␠of|␠the|3 3 3 1

## 87 GUM_podcast_addiction-57 

输入 In May 2013, video game addiction was added to the Diagnostic and 

原生 ␠Statistical␠Manual␠of␠Mental␠Disorders␠(DSM-5).␠The 

原文 ␠Statistical␠Manual␠of␠Mental␠Disorders␠in␠the␠conditions␠for␠further␠study␠section

### A8701 ␠Statisticalication␠Statistical␠criteria␠for␠for␠for.␠The,␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|ication|␠Statistical|␠criteria|1 1 2 1
2|␠Disorders␠(DSM|␠for|␠for|␠for|.|1 2 2 1
3|-5).␠The|␠The|,|␠the|,|2 2 2 1

### A8702 ␠Statisticaling␠('s))).␠The␠by␠is, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|ing|␠(|'s|3 1 1 1
2|␠Disorders␠(DSM|)|)|)|.|3 1 1 1
3|-5).␠The|␠The|␠by|␠is|,|3 1 1 1

### B8701 ␠Statistical␠Statistical␠Classification␠of␠Mental␠Mental␠disorders␠Disorders␠(␠by␠(␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|␠Statistical|␠Classification|␠of|2 1 1 1
2|␠Disorders␠(DSM|␠Mental|␠Mental|␠disorders|␠Disorders|4 1 1 1
3|-5).␠The|␠(|␠by|␠(|␠of|1 1 1 1

### B8702 ␠Statistical,␠Diagnostic␠of␠Mental,␠which␠the␠DSM␠is␠Diagnostic␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|,|␠Diagnostic|␠of|3 3 3 3
2|␠Disorders␠(DSM|␠Mental|,|␠which|␠the|2 2 2 3
3|-5).␠The|␠DSM|␠is|␠Diagnostic|␠the|2 2 2 3

### C8701 ␠Statistical␠Statisticalation.com␠(␠(␠(␠list.'s.) 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|␠Statistical|ation|.com|2 1 1 1
2|␠Disorders␠(DSM|␠(|␠(|␠(|␠list|4 4 4 1
3|-5).␠The|.|'s|.|)|4 4 1 1

### C8702 ␠Statistical␠Statistical␠in␠of␠the..␠the␠Diagnostic..␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|␠Statistical|␠in|␠of|4 1 1 1
2|␠Disorders␠(DSM|␠the|.|.|␠the|4 1 1 1
3|-5).␠The|␠Diagnostic|.|.|␠a|4 1 1 1

### D8701 ␠Statisticalationization␠of␠the␠mental.␠the␠Diagnostic␠is␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|ation|ization|␠of|4 3 3 3
2|␠Disorders␠(DSM|␠the|␠mental|.|␠the|3 3 3 3
3|-5).␠The|␠Diagnostic|␠is|␠is|␠the|3 3 3 3

### D8702 ␠Statisticalation␠and␠of␠the␠of.␠of␠the␠of␠and␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|ation|␠and|␠of|3 1 1 1
2|␠Disorders␠(DSM|␠the|␠of|.|␠of|1 1 1 1
3|-5).␠The|␠the|␠of|␠and|␠of|1 1 1 1

### E8701 ␠Statistical␠criteria␠of目录␠of␠the␠of精神疾病reatmentmental疾病 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|␠criteria|␠of|目录|2 1 1 1
2|␠Disorders␠(DSM|␠of|␠the|␠of|精神|1 1 1 1
3|-5).␠The|疾病|reatment|mental|疾病|1 1 1 1

### E8702 ␠Statistical␠Classification␠of␠of␠the␠(␠of␠that␠the.↵↵␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Statistical␠Manual␠of␠Mental|␠Statistical|␠Classification|␠of|␠of|3 3 3 3
2|␠Disorders␠(DSM|␠the|␠(|␠of|␠that|3 3 3 3
3|-5).␠The|␠the|.↵↵|␠of|␠the|3 3 3 3

## 88 GUM_academic_mutation-16 

输入 In addition, we present the implementation of these operators and as proof of concept 

原生 ,␠we␠present␠a␠simple␠example␠of␠a␠program␠that␠uses␠these 

原文 ␠we␠apply␠these␠operators␠to␠two␠real-world␠GIS␠applications␠and␠we

### A8701 ,,␠we,␠present␠present␠present␠present␠present␠present␠present, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|,|␠we|,|2 2 2 2
2|␠simple␠example␠of␠a|␠present|␠present|␠present|␠present|2 2 2 2
3|␠program␠that␠uses␠these|␠present|␠present|␠present|,|2 1 2 2

### A8702 ␠we␠the␠in␠the␠the␠operator␠project.␠We␠and␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|␠we|␠the|␠in|␠the|3 3 1 1
2|␠simple␠example␠of␠a|␠the|␠operator|␠project|.|3 3 1 1
3|␠program␠that␠uses␠these|␠We|␠and|␠is|␠of|3 3 1 1

### B8701 ,␠the,␠of␠the.,.␠The␠is,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|␠the|,|␠of|1 1 1 1
2|␠simple␠example␠of␠a|␠the|.|,|.|4 1 1 1
3|␠program␠that␠uses␠these|␠The|␠is|,|␠of|4 1 1 1

### B8702 ,,␠we␠the␠use␠use␠present␠the␠implementation,␠implementation␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|,|␠we|␠the|3 2 2 3
2|␠simple␠example␠of␠a|␠use|␠use|␠present|␠the|2 3 2 3
3|␠program␠that␠uses␠these|␠implementation|,|␠implementation|␠the|3 2 2 3

### C8701 ,,␠is␠are␠of␠a.␠are␠of␠of,␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|,|␠is|␠are|4 4 1 1
2|␠simple␠example␠of␠a|␠of|␠a|.|␠are|4 4 1 1
3|␠program␠that␠uses␠these|␠of|␠of|,|␠are|4 1 1 1

### C8702 ,,␠we␠a␠simple␠a␠a␠a␠a␠a␠that␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|,|␠we|␠a|4 4 1 1
2|␠simple␠example␠of␠a|␠simple|␠a|␠a|␠a|4 1 4 1
3|␠program␠that␠uses␠these|␠a|␠a|␠that|␠a|4 1 1 1

### D8701 ,␠a␠a␠a␠simple..␠the.␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|␠a|␠a|␠a|3 3 2 3
2|␠simple␠example␠of␠a|␠simple|.|.|␠the|3 3 3 3
3|␠program␠that␠uses␠these|.|␠the|␠a|␠the|3 3 3 3

### D8702 ,␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|␠and|␠and|␠and|1 1 1 1
2|␠simple␠example␠of␠a|␠and|␠and|␠and|␠and|1 1 1 1
3|␠program␠that␠uses␠these|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ,ness␠and␠operators␠inain␠operator␠operator.␠operator␠operator␠operator 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|ness|␠and|␠operators|2 1 1 1
2|␠simple␠example␠of␠a|␠in|ain|␠operator|␠operator|2 1 1 1
3|␠program␠that␠uses␠these|.|␠operator|␠operator|␠operator|1 1 1 1

### E8702 ,␠we␠of␠the␠implementation␠operator␠of␠the␠operator␠operator␠of␠operator 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠we␠present␠a|,|␠we|␠of|␠the|3 3 3 3
2|␠simple␠example␠of␠a|␠implementation|␠operator|␠of|␠the|4 3 3 3
3|␠program␠that␠uses␠these|␠operator|␠operator|␠of|␠operator|4 3 3 3

## 89 GUM_vlog_covid-30 

输入 I get tested on Wednesday, and when I'm tested on Wednesday, I remember that night 

原生 .␠I'm␠not␠sure␠if␠I'm␠pregnant␠or␠not. 

原文 ,␠um␠I␠believe␠that␠was␠the␠day␠where␠I␠had␠actually

### A8701 .␠was␠I␠was␠tested␠tested␠tested?↵↵I␠I␠I↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|␠was|␠I|␠was|2 2 2 1
2|␠sure␠if␠I'm|␠tested|␠tested|␠tested|?↵↵|2 2 2 2
3|␠pregnant␠or␠not.|I|␠I|␠I|↵↵|3 2 2 1

### A8702 ␠was␠is␠was␠was␠yesterday.␠night␠night␠night↵↵␠night↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|␠was|␠is|␠was|␠was|1 1 1 1
2|␠sure␠if␠I'm|␠yesterday|.|␠night|␠night|1 3 1 1
3|␠pregnant␠or␠not.|␠night|↵↵|␠night|↵↵|3 3 1 1

### B8701 .␠I␠is.␠To␠is␠I␠of␠the␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|␠I|␠is|.|1 1 1 1
2|␠sure␠if␠I'm|␠To|␠is|␠I|␠of|4 1 1 1
3|␠pregnant␠or␠not.|␠the|␠is|␠is|␠of|1 1 1 1

### B8702 ␠I,␠I␠the␠night,␠was␠the␠day,␠I␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|␠I|,|␠I|␠the|2 2 2 3
2|␠sure␠if␠I'm|␠night|,|␠was|␠the|2 2 2 3
3|␠pregnant␠or␠not.|␠day|,|␠I|␠the|2 2 2 3

### C8701 .␠I␠is␠were,␠that␠the␠were.␠I␠the␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|␠I|␠is|␠were|4 4 4 4
2|␠sure␠if␠I'm|,|␠that|␠the|␠were|4 4 4 4
3|␠pregnant␠or␠not.|.|␠I|␠the|␠were|4 4 4 1

### C8702 ..␠I␠was␠in␠on␠tested␠on␠Wednesday␠Wednesday␠Wednesday␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|.|␠I|␠was|4 1 1 1
2|␠sure␠if␠I'm|␠in|␠on|␠tested|␠on|4 1 1 1
3|␠pregnant␠or␠not.|␠Wednesday|␠Wednesday|␠Wednesday|␠the|4 1 1 1

### D8701 ..␠a␠the␠next␠the␠I␠the␠night␠the␠tested␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|.|␠a|␠the|3 3 3 3
2|␠sure␠if␠I'm|␠next|␠the|␠I|␠the|3 3 3 3
3|␠pregnant␠or␠not.|␠night|␠the|␠tested|␠the|3 3 3 3

### D8702 ␠and␠and␠and␠to␠my␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|␠and|␠and|␠and|␠to|1 1 1 1
2|␠sure␠if␠I'm|␠my|␠and|␠and|␠and|1 1 1 1
3|␠pregnant␠or␠not.|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 .␠was␠was␠day␠before␠Wednesdayday␠day␠before␠before␠dayday 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|␠was|␠was|␠day|1 1 1 1
2|␠sure␠if␠I'm|␠before|␠Wednesday|day|␠day|1 1 1 1
3|␠pregnant␠or␠not.|␠before|␠before|␠day|day|1 1 1 1

### E8702 .␠were␠was␠that␠test?↵↵?↵↵?↵↵Assistant␠test␠test␠test 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠I'm␠not|.|␠were|␠was|␠that|3 3 3 1
2|␠sure␠if␠I'm|␠test|?↵↵|?↵↵|?↵↵|3 3 3 3
3|␠pregnant␠or␠not.|Assistant|␠test|␠test|␠test|3 3 3 1

## 90 GUM_vlog_covid-56 

输入 So, you can kind of distinguish if it's like sweet or salty or tart um 

原生 ami␠or␠savory␠or␠spicy␠or␠bitter␠or␠sour␠or␠sweet␠or 

原文 ,␠but␠you␠can't␠really␠taste␠it␠to␠its␠fullest␠if

### A8701 ami,␠you,␠but,␠you,␠you,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|,|␠you|,|2 1 2 2
2|␠spicy␠or␠bitter␠or|␠but|,|␠you|,|2 1 2 1
3|␠sour␠or␠sweet␠or|␠you|,|,|,|2 1 1 1

### A8702 ami␠the␠what␠the␠flavor␠is␠sauce?↵↵What↵↵'s↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|␠the|␠what|␠the|3 1 1 1
2|␠spicy␠or␠bitter␠or|␠flavor|␠is|␠sauce|?↵↵|1 3 1 1
3|␠sour␠or␠sweet␠or|What|↵↵|'s|↵↵|3 1 1 1

### B8701 ami?,.␠Can␠is␠is␠of␠the␠is?␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|?|,|.|1 1 1 1
2|␠spicy␠or␠bitter␠or|␠Can|␠is|␠is|␠of|4 1 1 1
3|␠sour␠or␠sweet␠or|␠the|␠is|?|␠of|1 1 1 1

### B8702 ami,␠but,␠um,␠it␠it's,␠it␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|,|␠but|,|3 2 2 3
2|␠spicy␠or␠bitter␠or|␠um|,|␠it|␠it|2 2 2 3
3|␠sour␠or␠sweet␠or|'s|,|␠it|␠you|2 2 2 3

### C8701 ,␠I␠a␠are,.␠a␠are,.␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|,|␠I|␠a|␠are|4 4 4 1
2|␠spicy␠or␠bitter␠or|,|.|␠a|␠are|4 4 4 1
3|␠sour␠or␠sweet␠or|,|.|␠a|␠are|4 1 1 1

### C8702 ami,?␠a␠flavor␠combination␠is␠a␠combination␠combination?␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|,|?|␠a|4 1 4 1
2|␠spicy␠or␠bitter␠or|␠flavor|␠combination|␠is|␠a|4 1 1 1
3|␠sour␠or␠sweet␠or|␠combination|␠combination|?|␠a|4 1 4 1

### D8701 ami...␠And.␠a␠the␠um␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|.|.|.|3 3 3 3
2|␠spicy␠or␠bitter␠or|␠And|.|␠a|␠the|3 3 3 3
3|␠sour␠or␠sweet␠or|␠um|␠the|.|␠the|3 3 3 3

### D8702 ami␠and␠and␠and␠and␠and␠and␠to␠me␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|␠and|␠and|␠and|1 1 1 1
2|␠spicy␠or␠bitter␠or|␠and|␠and|␠and|␠to|1 1 1 1
3|␠sour␠or␠sweet␠or|␠me|␠and|␠and|␠to|1 1 1 1

### E8701 ami␠the␠is.␠it␠the␠is␠it␠the␠the␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|ami|␠the|␠is|.|1 1 1 1
2|␠spicy␠or␠bitter␠or|␠it|␠the|␠is|␠it|1 1 1 1
3|␠sour␠or␠sweet␠or|␠the|␠the|␠it|␠it|1 1 1 1

### E8702 ,␠but␠of␠that,␠whether␠of␠that,␠that␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ami␠or␠savory␠or|,|␠but|␠of|␠that|3 3 3 3
2|␠spicy␠or␠bitter␠or|,|␠whether|␠of|␠that|3 3 3 3
3|␠sour␠or␠sweet␠or|,|␠that|␠of|␠that|3 3 3 3

## 91 GUM_whow_parachute-35 

输入 There is a minuscule chance that your impact will result in non-life-threatening injuries; if this seems incredibly far-f 

原生 etched,␠you␠might␠be␠right.␠But␠if␠you’re␠a 

原文 etched,␠comfort␠yourself␠that␠double␠chute␠failure␠in␠modern␠times␠is

### A8701 etched,␠away,␠then␠consider␠you␠you␠are␠have␠and␠will 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|,|␠away|,|2 2 2 2
2|␠be␠right.␠But|␠then|␠consider|␠you|␠you|2 2 2 2
3|␠if␠you’re␠a|␠are|␠have|␠and|␠will|2 2 2 2

### A8702 etched␠your␠is␠the␠wrong␠to␠team␠of␠experts... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|␠your|␠is|␠the|4 3 1 1
2|␠be␠right.␠But|␠wrong|␠to|␠team|␠of|3 3 1 1
3|␠if␠you’re␠a|␠experts|.|.|.|1 3 1 1

### B8701 etched,,,␠the␠is␠a␠of␠a␠is␠to. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|,|,|,|2 1 1 1
2|␠be␠right.␠But|␠the|␠is|␠a|␠of|3 1 1 1
3|␠if␠you’re␠a|␠a|␠is|␠to|.|1 1 1 1

### B8702 etched,␠it␠to␠be␠be␠you␠be␠a␠to␠you␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|,|␠it|␠to|2 3 2 3
2|␠be␠right.␠But|␠be|␠be|␠you|␠be|2 2 2 3
3|␠if␠you’re␠a|␠a|␠to|␠you|␠to|2 2 2 3

### C8701 etched,,␠are␠you␠you␠a␠a␠human␠person␠or? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|,|,|␠are|4 4 4 4
2|␠be␠right.␠But|␠you|␠you|␠a|␠a|4 4 4 4
3|␠if␠you’re␠a|␠human|␠person|␠or|?|4 4 4 1

### C8702 etched,,␠a␠small␠significant␠is␠is␠possible␠likely␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|,|,|␠a|4 1 1 1
2|␠be␠right.␠But|␠small|␠significant|␠is|␠is|4 1 1 1
3|␠if␠you’re␠a|␠possible|␠likely|␠a|␠a|4 1 4 1

### D8701 etched,,,␠it␠a␠a␠the␠chance... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|,|,|,|2 3 3 3
2|␠be␠right.␠But|␠it|␠a|␠a|␠the|3 3 3 3
3|␠if␠you’re␠a|␠chance|.|.|.|3 3 3 3

### D8702 etched␠from␠and␠to␠your␠you␠and,␠in␠you␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|␠from|␠and|␠to|4 1 1 1
2|␠be␠right.␠But|␠your|␠you|␠and|,|1 1 1 1
3|␠if␠you’re␠a|␠in|␠you|␠and|␠to|4 1 1 1

### E8701 etchedunately␠from␠to␠the␠your␠that␠perspective,␠the␠that␠perspective 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|unately|␠from|␠to|4 1 1 1
2|␠be␠right.␠But|␠the|␠your|␠that|␠perspective|1 1 1 1
3|␠if␠you’re␠a|,|␠the|␠that|␠perspective|1 1 1 1

### E8702 etched␠to␠to␠than,␠you␠of␠that,␠yourself␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|etched,␠you␠might|etched|␠to|␠to|␠than|3 3 3 3
2|␠be␠right.␠But|,|␠you|␠of|␠that|3 3 3 3
3|␠if␠you’re␠a|,|␠yourself|␠of|␠that|3 3 3 3

## 92 GUM_vlog_hair-48 

输入 But I will say with wash-n-go's a- on my channel, I 

原生 'm␠not␠a␠fan␠of␠the␠way␠they␠handle␠their␠customers. 

原文 ␠always␠show␠you␠guys␠wash-n-go's␠where␠I␠put␠a

### A8701 'm␠have'm␠a␠lot␠a␠person,␠but␠I␠I, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠have|'m|␠a|2 2 2 2
2|␠of␠the␠way␠they|␠lot|␠a|␠person|,|2 2 2 2
3|␠handle␠their␠customers.|␠but|␠I|␠I|,|2 2 2 2

### A8702 'm␠my␠is␠the␠biggest␠the␠yeah␠of␠them␠you's␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠my|␠is|␠the|1 1 1 1
2|␠of␠the␠way␠they|␠biggest|␠the|␠yeah|␠of|1 1 1 1
3|␠handle␠their␠customers.|␠them|␠you|'s|␠the|1 1 1 1

### B8701 'm␠a␠a.␠I␠is␠a.␠I␠is␠a␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠a|␠a|.|1 1 1 1
2|␠of␠the␠way␠they|␠I|␠is|␠a|.|3 1 1 1
3|␠handle␠their␠customers.|␠I|␠is|␠a|␠is|4 1 1 1

### B8702 'm,␠you我,,␠you我,,␠you, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|,|␠you|我|2 2 2 3
2|␠of␠the␠way␠they|,|,|␠you|我|2 2 2 3
3|␠handle␠their␠customers.|,|,|␠you|,|2 2 2 3

### C8701 ␠can␠I␠a␠are,␠that␠a␠are,,␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|␠can|␠I|␠a|␠are|4 4 4 1
2|␠of␠the␠way␠they|,|␠that|␠a|␠are|4 4 4 4
3|␠handle␠their␠customers.|,|,|␠a|␠are|4 4 4 1

### C8702 'm␠will␠have␠a␠lot␠a␠in␠a␠lot␠a.␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠will|␠have|␠a|4 1 1 1
2|␠of␠the␠way␠they|␠lot|␠a|␠in|␠a|4 1 1 1
3|␠handle␠their␠customers.|␠lot|␠a|.|␠a|4 1 1 1

### D8701 'm␠a␠a␠the␠a␠a..␠Can␠what␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠a|␠a|␠the|3 3 3 3
2|␠of␠the␠way␠they|␠a|␠a|.|.|3 3 3 3
3|␠handle␠their␠customers.|␠Can|␠what|␠a|␠the|3 3 3 3

### D8702 'm␠a␠and␠to␠be␠with-␠to␠be␠to-␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠a|␠and|␠to|1 1 1 1
2|␠of␠the␠way␠they|␠be|␠with|-|␠to|1 1 1 1
3|␠handle␠their␠customers.|␠be|␠to|-|␠to|1 1 1 1

### E8701 'm␠the␠I␠it's␠I␠it␠it's␠I␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠the|␠I|␠it|1 1 1 1
2|␠of␠the␠way␠they|'s|␠I|␠it|␠it|1 1 1 1
3|␠handle␠their␠customers.|'s|␠I|␠it|␠it|1 1 1 1

### E8702 'm␠got␠of␠that.␠thing␠of␠that.␠thing␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'m␠not␠a␠fan|'m|␠got|␠of|␠that|3 3 1 1
2|␠of␠the␠way␠they|.|␠thing|␠of|␠that|3 3 3 1
3|␠handle␠their␠customers.|.|␠thing|␠of|␠that|3 3 3 1

## 93 GUM_podcast_addiction-33 

输入 Well, one of them we probably won't, because I 

原生 ␠think␠it's␠a␠good␠idea␠to␠have␠a␠little␠bit␠of 

原文 ␠think␠we're␠going␠to␠have␠an␠episode␠specifically␠on␠that.

### A8701 ␠think␠have'm␠have'm␠to␠to␠to␠have.␠to, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|␠have|'m|␠have|2 2 2 2
2|␠good␠idea␠to␠have|'m|␠to|␠to|␠to|2 2 2 2
3|␠a␠little␠bit␠of|␠have|.|␠to|,|2 2 2 2

### A8702 'm␠it's␠the␠one␠of␠who␠of␠them␠you␠who␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|'m|␠it|'s|␠the|1 1 1 1
2|␠good␠idea␠to␠have|␠one|␠of|␠who|␠of|1 3 1 1
3|␠a␠little␠bit␠of|␠them|␠you|␠who|␠of|3 3 1 1

### B8701 ␠think'm␠have.␠I␠is␠is␠is␠is␠is,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|'m|␠have|.|1 1 1 1
2|␠good␠idea␠to␠have|␠I|␠is|␠is|␠is|3 1 1 1
3|␠a␠little␠bit␠of|␠is|␠is|,|.|1 1 1 1

### B8702 ␠think,␠we了，␠we␠we了，␠�␠we了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|,|␠we|了|2 1 2 3
2|␠good␠idea␠to␠have|，|␠we|␠we|了|3 3 2 3
3|␠a␠little␠bit␠of|，|␠�|␠we|了|3 3 3 3

### C8701 ␠think␠that␠a␠are␠of␠a␠a␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|␠that|␠a|␠are|4 4 4 1
2|␠good␠idea␠to␠have|␠of|␠a|␠a|␠are|4 4 4 4
3|␠a␠little␠bit␠of|␠of|␠of|␠a|␠are|4 4 1 4

### C8702 ␠think'll␠will␠a␠lot␠a␠will␠a␠lot␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|'ll|␠will|␠a|4 1 1 1
2|␠good␠idea␠to␠have|␠lot|␠a|␠will|␠a|4 1 1 1
3|␠a␠little␠bit␠of|␠lot|␠a|␠a|␠a|4 1 1 1

### D8701 ␠think␠a␠a␠the␠first␠a␠a␠the␠first␠the␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|␠a|␠a|␠the|3 3 3 3
2|␠good␠idea␠to␠have|␠first|␠a|␠a|␠the|3 3 3 3
3|␠a␠little␠bit␠of|␠first|␠the|␠a|␠the|3 3 3 3

### D8702 'm␠you-␠to␠be␠and-␠to␠be␠and␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|'m|␠you|-|␠to|1 1 1 1
2|␠good␠idea␠to␠have|␠be|␠and|-|␠to|1 1 1 1
3|␠a␠little␠bit␠of|␠be|␠and|␠and|␠to|1 1 1 1

### E8701 ␠think␠the␠I␠people␠not␠the␠will␠thing.␠the␠thing␠thing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|␠the|␠I|␠people|1 1 1 1
2|␠good␠idea␠to␠have|␠not|␠the|␠will|␠thing|1 1 1 1
3|␠a␠little␠bit␠of|.|␠the|␠thing|␠thing|1 1 1 1

### E8702 ␠think␠think␠of␠that.␠that␠of␠that.␠who␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠think␠it's␠a|␠think|␠think|␠of|␠that|3 3 1 1
2|␠good␠idea␠to␠have|.|␠that|␠of|␠that|3 3 3 1
3|␠a␠little␠bit␠of|.|␠who|␠of|␠that|3 3 3 1

## 94 GUM_voyage_isfahan-49 

输入 Started in AD842, this is the first Islamic building to 

原生 ␠be␠built␠in␠the␠city␠of␠Mecca.␠It␠was␠built 

原文 ␠adopt␠the␠four-courtyard␠layout␠of␠Sassanid␠pal

### A8701 ␠be␠be␠be␠the␠first␠of␠of␠of␠the␠the␠to␠Islamic 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠be|␠the|2 2 2 2
2|␠city␠of␠Mecca|␠first|␠of|␠of|␠of|2 2 2 2
3|.␠It␠was␠built|␠the|␠the|␠to|␠Islamic|2 2 2 2

### A8702 ␠be␠the␠in␠in␠the␠of,␠of␠Islamic␠of␠region␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠the|␠in|␠in|3 1 1 1
2|␠city␠of␠Mecca|␠the|␠of|,|␠of|3 1 1 1
3|.␠It␠was␠built|␠Islamic|␠of|␠region|␠of|3 1 1 1

### B8701 ␠be␠be␠the.␠The␠is␠is␠of␠the␠is␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠the|.|1 1 1 1
2|␠city␠of␠Mecca|␠The|␠is|␠is|␠of|4 1 1 1
3|.␠It␠was␠built|␠the|␠is|␠is|␠of|4 1 1 1

### B8702 ␠be␠be␠be␠the␠main,␠the␠to␠be␠main␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠be|␠the|1 3 1 3
2|␠city␠of␠Mecca|␠main|,|␠the|␠to|2 1 2 1
3|.␠It␠was␠built|␠be|␠main|␠of|␠the|1 1 1 1

### C8701 ␠be␠be␠the␠on␠of␠of␠of.␠and␠of␠in␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠the|␠on|4 4 1 1
2|␠city␠of␠Mecca|␠of|␠of|␠of|.|4 1 4 1
3|.␠It␠was␠built|␠and|␠of|␠in|␠are|4 4 1 1

### C8702 ␠be␠be␠be␠the␠first␠in␠in␠in␠the␠the␠in␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠be|␠the|4 1 4 1
2|␠city␠of␠Mecca|␠first|␠in|␠in|␠in|4 1 1 1
3|.␠It␠was␠built|␠the|␠the|␠in|␠the|4 1 4 1

### D8701 ␠be␠builtized␠the␠site...␠The␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠built|ized|␠the|2 3 3 3
2|␠city␠of␠Mecca|␠site|.|.|.|3 3 3 3
3|.␠It␠was␠built|␠The|␠the|␠the|␠the|3 3 3 3

### D8702 ␠be␠in␠and␠in␠the␠and␠and␠and␠and␠and␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠in|␠and|␠in|1 1 1 1
2|␠city␠of␠Mecca|␠the|␠and|␠and|␠and|4 1 1 1
3|.␠It␠was␠built|␠and|␠and|␠and|␠and|1 1 1 1

### E8701 ␠be␠be␠the␠style␠of␠of␠of␠style␠of␠of␠of␠style 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠the|␠style|1 1 1 1
2|␠city␠of␠Mecca|␠of|␠of|␠of|␠style|1 1 1 1
3|.␠It␠was␠built|␠of|␠of|␠of|␠style|1 1 1 1

### E8702 ␠be␠be␠of␠that␠type␠size␠of␠type␠of␠of␠of␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠be␠built␠in␠the|␠be|␠be|␠of|␠that|3 3 3 3
2|␠city␠of␠Mecca|␠type|␠size|␠of|␠type|3 3 3 3
3|.␠It␠was␠built|␠of|␠of|␠of|␠that|3 3 3 3

## 95 GUM_podcast_addiction-34 

输入 But drug abuse, of course, is a pattern use of a substance drug in which 

原生 ␠the␠individual␠is␠unable␠to␠control␠the␠use␠of␠the␠drug. 

原文 ␠the␠user␠consumes␠the␠substance␠in␠amounts␠or␠with␠methods␠which␠are

### A8701 ␠the␠the␠the,␠the␠the␠the,␠the␠the␠the␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠the|␠the|,|2 2 2 1
2|␠to␠control␠the␠use|␠the|␠the|␠the|,|2 2 2 2
3|␠of␠the␠drug.|␠the|␠the|␠the|␠is|2 2 2 2

### A8702 ␠the␠is␠is␠the␠use␠to␠drug␠of␠a␠to␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠is|␠is|␠the|3 3 1 3
2|␠to␠control␠the␠use|␠use|␠to|␠drug|␠of|3 3 3 3
3|␠of␠the␠drug.|␠a|␠to|␠is|␠the|3 3 1 3

### B8701 ␠the␠is␠the␠of␠the␠is␠to␠of␠the␠is␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠is|␠the|␠of|3 1 1 1
2|␠to␠control␠the␠use|␠the|␠is|␠to|␠of|3 1 1 1
3|␠of␠the␠drug.|␠the|␠is|␠to|␠of|3 1 1 1

### B8702 ␠a␠a␠it␠the␠drug␠use␠drug␠the␠person␠a␠drug␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠a|␠a|␠it|␠the|2 2 2 3
2|␠to␠control␠the␠use|␠drug|␠use|␠drug|␠the|2 2 2 3
3|␠of␠the␠drug.|␠person|␠a|␠drug|␠the|2 2 2 3

### C8701 ␠the␠the␠is␠are␠not␠or␠to␠are␠of␠of␠a␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠the|␠is|␠are|4 4 4 4
2|␠to␠control␠the␠use|␠not|␠or|␠to|␠are|4 4 4 4
3|␠of␠the␠drug.|␠of|␠of|␠a|␠are|4 4 4 4

### C8702 ␠a␠a␠is␠a␠drug␠a␠is␠a␠drug␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠a|␠a|␠is|␠a|4 1 1 1
2|␠to␠control␠the␠use|␠drug|␠a|␠is|␠a|4 1 1 1
3|␠of␠the␠drug.|␠drug|␠a|␠a|␠a|4 1 1 1

### D8701 ␠the␠drug␠is␠the␠primary␠object.␠the␠drug␠drug␠drug␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠drug|␠is|␠the|3 3 3 3
2|␠to␠control␠the␠use|␠primary|␠object|.|␠the|3 3 3 3
3|␠of␠the␠drug.|␠drug|␠drug|␠drug|␠the|3 3 3 3

### D8702 ␠the␠a␠and␠of␠the␠the␠and␠to␠the␠the␠and␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠a|␠and|␠of|3 1 1 1
2|␠to␠control␠the␠use|␠the|␠the|␠and|␠to|1 1 1 1
3|␠of␠the␠drug.|␠the|␠the|␠and|␠to|1 1 1 1

### E8701 ␠the␠a␠the␠amount␠of␠the␠of␠amount␠of␠the␠of␠amount 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠a|␠the|␠amount|2 1 1 1
2|␠to␠control␠the␠use|␠of|␠the|␠of|␠amount|1 1 1 1
3|␠of␠the␠drug.|␠of|␠the|␠of|␠amount|1 1 1 1

### E8702 ␠the␠it␠of␠the␠drug␠drug␠is␠is␠not␠used␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠individual␠is␠unable|␠the|␠it|␠of|␠the|4 3 3 3
2|␠to␠control␠the␠use|␠drug|␠drug|␠is|␠is|3 3 3 3
3|␠of␠the␠drug.|␠not|␠used|␠of|␠the|3 3 3 3

## 97 train-s2301 

输入 據官方媒體新華社報導，熱比婭的弟弟和兒女再次確認，熱比婭事先知情 

原生 ，並同意將其遺體捐出，以幫助 

原文 並指導了此次暴力事件，並在事發前

### A8701 ，，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|，|，|，|2 2 2 2
2|其遺體捐|，|在|，|，|2 2 2 2
3|出，以幫助|，|，|，|，|2 2 2 2

### A8702 並了，的她了是，的的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|並|了|，|的|1 1 1 1
2|其遺體捐|她|了|是|，|1 1 1 1
3|出，以幫助|的|的|的|，|1 1 1 1

### B8701 ，，，，，時的，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|，|，|，|1 1 1 1
2|其遺體捐|，|時|的|，|1 1 1 1
3|出，以幫助|，|，|，|，|1 1 1 1

### B8702 ，的她的父親的是為她的的公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|的|她|的|3 3 3 3
2|其遺體捐|父親|的|是|為|3 3 3 3
3|出，以幫助|她|的|的|公司|3 3 3 3

### C8701 ，了了，熱的了，熱的了， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|了|了|，|1 1 1 1
2|其遺體捐|熱|的|了|，|1 1 1 1
3|出，以幫助|熱|的|了|，|1 1 1 1

### C8702 ，並在的確時的的1下了的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|並|在|的|1 1 1 1
2|其遺體捐|確|時|的|的|1 1 1 1
3|出，以幫助|1|下|了|的|1 1 1 1

### D8701 ，的的中國人的是中國人的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|的|的|中國|3 3 3 3
2|其遺體捐|人|的|是|中國|3 3 3 3
3|出，以幫助|人|的|的|的|3 3 3 3

### D8702 ，，，，，熱，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|，|，|，|1 1 1 1
2|其遺體捐|，|熱|，|，|1 1 1 1
3|出，以幫助|，|，|，|，|1 1 1 1

### E8701 ，了大中國。！大關係人大大關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|了|大|中國|1 1 1 1
2|其遺體捐|。|！|大|關係|1 1 1 1
3|出，以幫助|人|大|大|關係|1 1 1 1

### E8702 ，，的，熱他的的，已經在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並同意將|，|，|的|，|1 1 1 1
2|其遺體捐|熱|他的|的|，|1 1 1 1
3|出，以幫助|已經|在|的|，|1 1 1 1

## 98 train-s2303 

输入 查德的分裂使法國在其國內的勢力崩潰，北部鄰國利比亞 

原生 和波蘭也加入了法國的分裂。18 

原文 便乘勢填補了法國的位置，並介入

### A8701 和法，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|法|，|，|2 2 2 2
2|加入了法國的|，|在|，|，|2 2 2 2
3|分裂。18|，|，|，|，|2 2 2 2

### A8702 和了和，也了和的的了，了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|了|和|，|1 1 1 1
2|加入了法國的|也|了|和|的|1 1 1 1
3|分裂。18|的|了|，|了|1 1 1 1

### B8701 和被的的勢也勢的崩分裂被的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|被|的|的|1 1 1 1
2|加入了法國的|勢|也|勢|的|1 1 1 1
3|分裂。18|崩|分裂|被|的|1 1 1 1

### B8702 和利東成為法的法成為法法法成為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|利|東|成為|3 3 3 3
2|加入了法國的|法|的|法|成為|3 3 3 3
3|分裂。18|法|法|法|成為|3 3 3 3

### C8701 和和了，法的的，法的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|和|了|，|1 1 1 1
2|加入了法國的|法|的|的|，|1 1 1 1
3|分裂。18|法|的|的|，|1 1 1 1

### C8702 和和在的利崛起在的法利在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|和|在|的|1 1 1 1
2|加入了法國的|利|崛起|在|的|1 1 1 1
3|分裂。18|法|利|在|的|1 1 1 1

### D8701 和的的法國的的法國的的利 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|的|的|法|3 3 3 3
2|加入了法國的|國|的|的|法|3 3 3 3
3|分裂。18|國|的|的|利|3 3 3 3

### D8702 和國，在1利，，1國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|國|，|在|1 1 1 1
2|加入了法國的|1|利|，|，|1 1 1 1
3|分裂。18|1|國|，|，|1 1 1 1

### E8701 和␠的大戰在開法戰中中大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|和|␠的|大|戰|1 1 1 1
2|加入了法國的|在|開|法|戰|1 1 1 1
3|分裂。18|中|中|大|戰|1 1 1 1

### E8702 的在，，，在的，，在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|和波蘭也|的|在|，|，|1 1 1 1
2|加入了法國的|，|在|的|，|1 1 1 1
3|分裂。18|，|在|的|，|1 1 1 1

## 99 train-s983 

输入 星形膠質細胞是所有膠質細胞中體 

原生 積最大的一種，其細胞核大，核質 

原文 積最大的一種，它的數量是神經元的

### A8701 積的最大的的，，，,，，，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|的|最大的|的|2 2 2 2
2|其細胞核|，|，|，|,|2 2 2 2
3|大，核質|，|，|，|,|2 2 2 2

### A8702 積的的細胞↵↵↵↵細胞s↵↵細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|的|的|細|1 1 1 1
2|其細胞核|胞|↵↵|↵↵|細|1 1 1 1
3|大，核質|胞|s|↵↵|細|1 1 1 1

### B8701 積最最大的的細，，，，，形, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|最|最大的|的|1 1 1 1
2|其細胞核|細|，|，|，|1 1 1 1
3|大，核質|，|，|形|,|1 1 1 1

### B8702 積的細的細↵細細的細細細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|的|細|的|3 3 3 3
2|其細胞核|細|↵|細|細|3 3 3 3
3|大，核質|的|細|細|細|3 3 3 3

### C8701 積的細，其且ium是細的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|的|細|，|1 1 1 1
2|其細胞核|其|且|ium|是|1 1 1 1
3|大，核質|細|的|，|，|1 1 1 1

### C8702 積最在的，且且的細細在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|最|在|的|1 1 1 1
2|其細胞核|，|且|且|的|1 1 1 1
3|大，核質|細|細|在|的|1 1 1 1

### D8701 積的的細胞。，細胞膠在細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|的|的|細|3 3 3 3
2|其細胞核|胞|。|，|細|3 3 3 3
3|大，核質|胞|膠|在|細|3 3 3 3

### D8702 積最細最細，，，，細，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|最|細|最|1 1 1 1
2|其細胞核|細|，|，|，|1 1 1 1
3|大，核質|，|細|，|，|1 1 1 1

### E8701 積數細性最大的細膠細胞細細膜 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|數|細|性|1 1 1 1
2|其細胞核|最大的|細|膠|細|1 1 1 1
3|大，核質|胞|細|細|膜|1 1 1 1

### E8702 積最的的細，，，，細的是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積最大的一種，|積|最|的|的|1 1 1 1
2|其細胞核|細|，|，|，|1 1 1 1
3|大，核質|，|細|的|是|1 1 1 1

## 100 train-s3547 

输入 郭家窯鄉是中華人民共和國山西省 

原生 大同市雲陽縣的縣名，位于雲 

原文 大同市新榮區下轄的一個鄉

### A8701 大縣縣省級的級的鄉，鄉, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|縣|縣|省|2 2 2 2
2|陽縣的縣|級|的|級|的|2 2 2 2
3|名，位于雲|鄉|，|鄉|,|2 2 2 2

### A8702 大省鄉縣，,，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|省|鄉|縣|1 1 1 1
2|陽縣的縣|，|,|，|，|1 1 1 1
3|名，位于雲|，|，|，|，|1 1 1 1

### B8701 大縣縣的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|縣|縣|的|1 1 1 1
2|陽縣的縣|，|，|，|，|1 1 1 1
3|名，位于雲|，|，|，|，|1 1 1 1

### B8702 大中省縣級縣縣縣縣縣縣縣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|中|省|縣|3 3 3 3
2|陽縣的縣|級|縣|縣|縣|3 3 3 3
3|名，位于雲|縣|縣|縣|縣|3 3 3 3

### C8701 忻級市，是是1，是的1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|忻|級|市|，|1 1 1 1
2|陽縣的縣|是|是|1|，|1 1 1 1
3|名，位于雲|是|的|1|，|1 1 1 1

### C8702 大省縣省級級名的鄉之一縣村 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|省|縣|省|1 1 1 1
2|陽縣的縣|級|級|名|的|1 1 1 1
3|名，位于雲|鄉|之一|縣|村|1 1 1 1

### D8701 大縣的縣名，，。2的是␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|縣|的|縣|3 3 3 3
2|陽縣的縣|名|，|，|。|3 3 3 3
3|名，位于雲|2|的|是|␠the|3 3 3 3

### D8702 大縣縣，位于縣，，是縣，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|縣|縣|，|1 1 1 1
2|陽縣的縣|位于|縣|，|，|1 1 1 1
3|名，位于雲|是|縣|，|，|1 1 1 1

### E8701 大ǎ大鄉鎮縣大鄉鎮縣大鄉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|ǎ|大|鄉|1 1 1 1
2|陽縣的縣|鎮|縣|大|鄉|1 1 1 1
3|名，位于雲|鎮|縣|大|鄉|1 1 1 1

### E8702 大批批省級級的的鄉鄉的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大同市雲|大|批|批|省|1 1 1 1
2|陽縣的縣|級|級|的|的|1 1 1 1
3|名，位于雲|鄉|鄉|的|，|1 1 1 1

## 101 train-s1299 

输入 桑德威斯狸藻（學名：Utricularia sand 

原生 wici）是一種淡水浮游植物，是水 

原文 withii）為狸藻屬似多年生小型食

### A8701 wi））是，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|i|）|）|1 1 2 1
2|一種淡水浮游|是|，|，|，|2 2 2 2
3|植物，是水|，|，|，|，|2 2 2 2

### A8702 wri））是是是␠the一種的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|ri|）|）|1 1 1 1
2|一種淡水浮游|是|是|是|␠the|1 1 1 1
3|植物，是水|一種|的|的|的|1 1 1 1

### B8701 wi））是是是,一種個的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|i|）|）|1 1 1 1
2|一種淡水浮游|是|是|是|,|1 1 1 1
3|植物，是水|一種|個|的|的|1 1 1 1

### B8702 w）也）是是是為的的是為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|）|也|）|2 1 3 3
2|一種淡水浮游|是|是|是|為|3 3 3 3
3|植物，是水|的|的|是|為|3 3 3 3

### C8701 wiensis）是是一是，是是是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|i|ensis|）|1 1 1 1
2|一種淡水浮游|是|是一|是|，|1 1 1 1
3|植物，是水|是|是|是|，|1 1 1 1

### C8702 wi）ensis是是在是1的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|i|）|ensis|1 1 1 1
2|一種淡水浮游|是|是|在|是|1 1 1 1
3|植物，是水|1|的|在|的|1 1 1 1

### D8701 w）ica）是是␠a␠the␠only類␠species␠species 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|）|ica|）|2 3 2 3
2|一種淡水浮游|是|是|␠a|␠the|3 3 2 3
3|植物，是水|␠only|類|␠species|␠species|3 3 3 3

### D8702 w）））是，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|）|）|）|1 1 1 1
2|一種淡水浮游|是|，|，|，|1 1 1 1
3|植物，是水|，|，|，|，|1 1 1 1

### E8701 wensisaria）是emaria種的種␠species類 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|ensis|aria|）|1 1 1 1
2|一種淡水浮游|是|em|aria|種|1 1 1 1
3|植物，是水|的|種|␠species|類|1 1 1 1

### E8702 w），ensis）是是種是種的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|wici）是|w|），|ensis|）|1 1 1 1
2|一種淡水浮游|是|是|種|是|1 1 1 1
3|植物，是水|種|的|的|的|1 1 1 1

## 102 train-s3889 

输入 凌冰在古巴任職期間，還曾為取消 

原生 對外貿易限制、推動國際貿易 

原文 《外僑登記條例》而奔走

### A8701 “的的的”””””的”” 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|“|的|的|的|2 1 2 2
2|易限制、推動|”|”|”|”|2 2 2 2
3|國際貿易|”|的|”|”|2 2 2 2

### A8702 對的、的、、、、等等等、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|對|的|、|的|1 1 1 1
2|易限制、推動|、|、|、|、|1 1 1 1
3|國際貿易|等|等|等|、|1 1 1 1

### B8701 對的的的「，，，，進行。， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|對|的|的|的|1 1 1 1
2|易限制、推動|「|，|，|，|1 1 1 1
3|國際貿易|，|進行|。|，|1 1 1 1

### B8702 對的等公司，等等等等等等等 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|對|的|等|公司|3 3 3 3
2|易限制、推動|，|等|等|等|3 3 3 3
3|國際貿易|等|等|等|等|3 3 3 3

### C8701 「的遊戲，「的，，「的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|「|的|遊戲|，|1 1 1 1
2|易限制、推動|「|的|，|，|1 1 1 1
3|國際貿易|「|的|，|，|1 1 1 1

### C8702 1掉在的國家車在與1車在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|1|掉|在|的|1 1 1 1
2|易限制、推動|國家|車|在|與|1 1 1 1
3|國際貿易|1|車|在|的|1 1 1 1

### D8701 1的的國家1的的國家1的的國家 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|1|的|的|國家|3 3 3 3
2|易限制、推動|1|的|的|國家|3 3 3 3
3|國際貿易|1|的|的|國家|3 3 3 3

### D8702 1人公司、21、、2人、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|1|人|公司|、|1 1 1 1
2|易限制、推動|2|1|、|、|1 1 1 1
3|國際貿易|2|人|、|、|1 1 1 1

### E8701 國家␠the大國家的國家大國家的國家大國家 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|國家|␠the|大|國家|1 1 1 1
2|易限制、推動|的|國家|大|國家|1 1 1 1
3|國際貿易|的|國家|大|國家|1 1 1 1

### E8702 國家的的的國和作出，為的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對外貿|國家|的|的|的|1 1 1 1
2|易限制、推動|國|和|作出|，|1 1 1 1
3|國際貿易|為|的|的|，|1 1 1 1

## 103 train-s1317 

输入 在中學的時候一直被拿來和和也比較，被帶 

原生 到學校，被帶到家，被帶到朋友 

原文 上了笨哥哥的帽子，不過其實有不輸弟弟

### A8701 到，，，，被，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|，|，|，|2 2 2 2
2|帶到家，|，|被|，|，|2 2 2 1
3|被帶到朋友|，|，|，|，|2 2 1 1

### A8702 到了，，，了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|了|，|，|1 1 1 1
2|帶到家，|，|了|，|，|1 1 1 1
3|被帶到朋友|，|了|，|，|1 1 1 1

### B8701 到，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|，|，|，|1 1 1 1
2|帶到家，|，|，|，|，|1 1 1 1
3|被帶到朋友|，|，|，|，|1 1 1 1

### B8702 到的我的，我我了，我我了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|的|我|的|3 3 3 3
2|帶到家，|，|我|我|了|3 3 3 3
3|被帶到朋友|，|我|我|了|3 3 3 3

### C8701 到的，，，的,，，的,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|的|，|，|1 1 1 1
2|帶到家，|，|的|,|，|1 1 1 1
3|被帶到朋友|，|的|,|，|1 1 1 1

### C8702 到出去了的，，在，，，在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|出去|了|的|1 1 1 1
2|帶到家，|，|，|在|，|1 1 1 1
3|被帶到朋友|，|，|在|，|1 1 1 1

### D8701 到的的我，的，我，的的我 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|的|的|我|3 3 3 3
2|帶到家，|，|的|，|我|3 3 3 3
3|被帶到朋友|，|的|的|我|3 3 3 3

### D8702 到，，，，我，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|，|，|，|1 1 1 1
2|帶到家，|，|我|，|，|1 1 1 1
3|被帶到朋友|，|，|，|，|1 1 1 1

### E8701 到␠�大東西，了大都會，␠�大都 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|␠�|大|東西|1 1 1 1
2|帶到家，|，|了|大|都會|1 1 1 1
3|被帶到朋友|，|␠�|大|都|1 1 1 1

### E8702 到，的，被，的，的↵↵的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|到學校，被|到|，|的|，|1 1 1 1
2|帶到家，|被|，|的|，|1 1 1 1
3|被帶到朋友|的|↵↵|的|，|1 1 1 1

## 104 train-s2725 

输入 1918年1月9日，伍德 

原生 罗·威尔逊在《纽约时报》上发表《 

原文 羅·威爾遜總統宣布他支持修正案

### A8701 罗在在在《的的的》》》》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|在|1 1 1 1
2|在《纽约时报|《|的|的|的|4 1 1 2
3|》上发表《|》|》|》|》|1 1 1 1

### A8702 罗在在的演讲上会议上的演讲了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|的|1 1 1 1
2|在《纽约时报|演讲|上|会议上|的|1 1 1 1
3|》上发表《|演讲|了|，|，|3 1 1 1

### B8701 罗在在的《发表大学中学生》》》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|的|1 1 1 1
2|在《纽约时报|《|发表|大学|中|1 1 1 1
3|》上发表《|学生|》|》|》|1 1 1 1

### B8702 罗在在在《的发表的《《提出了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|在|3 3 3 3
2|在《纽约时报|《|的|发表|的|3 3 3 3
3|》上发表《|《|《|提出|了|3 3 3 3

### C8701 罗在在在《中中上》》》》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|在|1 1 1 1
2|在《纽约时报|《|中|中|上|1 1 1 1
3|》上发表《|》|》|》|》|1 1 1 1

### C8702 罗在在在《的的的的》》》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|在|1 1 1 1
2|在《纽约时报|《|的|的|的|1 1 1 1
3|》上发表《|的|》|》|》|1 1 1 1

### D8701 罗在在英国的的的举行演讲次，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|英国|3 3 3 3
2|在《纽约时报|的|的|的|举行|3 3 3 3
3|》上发表《|演讲|次|，|1|3 3 3 3

### D8702 罗人在在《会议上的的》》》》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|人|在|在|1 1 1 1
2|在《纽约时报|《|会议上|的|的|1 1 1 1
3|》上发表《|》|》|》|》|1 1 1 1

### E8701 罗在在革命党革命中会议上发表发表大党 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|在|在|革命|4 1 1 1
2|在《纽约时报|党|革命|中|会议上|1 1 1 1
3|》上发表《|发表|发表|大|党|1 1 1 1

### E8702 罗（在在英国␠中中）␠）， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|罗·威尔逊|罗|（|在|在|1 1 1 1
2|在《纽约时报|英国|␠|中|中|1 1 1 1
3|》上发表《|）|␠|）|，|1 1 1 1

## 105 train-s1175 

输入 《傑克托爾》的編劇羅伯特·卡洛克獲得了 

原生 2019年美國最佳電視劇獎。該 

原文 黃金時段艾美獎傑出喜劇劇

### A8701 2個的獎項，，,，成為,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|個|的|獎|2 2 2 2
2|年美國最佳電視|項|，|，|,|2 2 2 2
3|劇獎。該|，|成為|,|,|2 2 2 2

### A8702 2獎獎獎。獎獎的是獎於， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|獎|獎|獎|1 1 1 1
2|年美國最佳電視|。|獎|獎|的|1 1 1 1
3|劇獎。該|是|獎|於|，|1 1 1 1

### B8701 2次獎獎，，，↵在的·的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|次|獎|獎|1 1 1 1
2|年美國最佳電視|，|，|，|↵|1 1 1 1
3|劇獎。該|在|的|·|的|1 1 1 1

### B8702 2的2獎，他是獎項的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|的|2|獎|3 3 3 3
2|年美國最佳電視|，|他|是|獎|3 3 3 3
3|劇獎。該|項|的|的|的|3 3 3 3

### C8701 2獎man，是是，，2的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|獎|man|，|1 1 1 1
2|年美國最佳電視|是|是|，|，|1 1 1 1
3|劇獎。該|2|的|，|，|1 1 1 1

### C8702 222獎項的獎的,,在在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|2|2|獎|1 1 1 1
2|年美國最佳電視|項|的|獎|的|1 1 1 1
3|劇獎。該|,|,|在|在|1 1 1 1

### D8701 22的20的的22分的2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|2|的|2|3 3 3 3
2|年美國最佳電視|0|的|的|2|3 3 3 3
3|劇獎。該|2|分|的|2|3 3 3 3

### D8702 22獎2的獎，，22，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|2|獎|2|1 1 1 1
2|年美國最佳電視|的|獎|，|，|1 1 1 1
3|劇獎。該|2|2|，|，|1 1 1 1

### E8701 2的大創奖獎獎獎金␠the大獎 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|的|大|創|1 1 1 1
2|年美國最佳電視|奖|獎|獎|獎|1 1 1 1
3|劇獎。該|金|␠the|大|獎|1 1 1 1

### E8702 22個獎項,的，包括␠個是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2019|2|2|個|獎|1 1 1 1
2|年美國最佳電視|項|,|的|，|1 1 1 1
3|劇獎。該|包括|␠|個|是|1 1 1 1

## 106 train-s1183 

输入 周吉與兩位舊友相約酒店，各自訴說著對兒女的失望，直到酩酊大醉才回到 

原生 家中。在酒後，他發現自己與舊友 

原文 長女家，並導致長女生氣的說，

### A8701 家中家的。在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|家中|家|的|。|2 2 2 2
2|後，他發現|在|，|，|，|2 2 2 2
3|自己與舊友|，|，|，|，|2 2 2 2

### A8702 酒店。。的。了，，。了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|酒店|。|。|的|1 1 1 1
2|後，他發現|。|了|，|，|1 1 1 1
3|自己與舊友|。|了|，|，|1 1 1 1

### B8701 家中。。。。，，：（，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|家中|。|。|。|1 1 1 1
2|後，他發現|。|，|，|：|1 1 1 1
3|自己與舊友|（|，|，|，|1 1 1 1

### B8702 酒店的在的，他在地獄的地的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|酒店|的|在|的|3 3 3 3
2|後，他發現|，|他|在|地|3 3 3 3
3|自己與舊友|獄|的|地|的|3 3 3 3

### C8701 酒店的。，這的是，這的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|酒店|的|。|，|1 1 1 1
2|後，他發現|這|的|是|，|1 1 1 1
3|自己與舊友|這|的|的|，|1 1 1 1

### C8702 現實家家的屋。在，他的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|現實|家|家|的|1 1 1 1
2|後，他發現|屋|。|在|，|1 1 1 1
3|自己與舊友|他|的|的|的|1 1 1 1

### D8701 酒店的的酒店。。的酒店的的␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|酒店|的|的|酒店|3 3 3 3
2|後，他發現|。|。|的|酒店|3 3 3 3
3|自己與舊友|的|的|␠the|␠the|3 3 3 3

### D8702 酒店家，，最後人，，最後人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|酒店|家|，|，|1 1 1 1
2|後，他發現|最後|人|，|，|1 1 1 1
3|自己與舊友|最後|人|，|，|1 1 1 1

### E8701 現實就给大家大🏼酒酒🏼🏼🏼🏼🏼🏼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|現實|就给大家|大|🏼|1 1 1 1
2|後，他發現|酒|酒|🏼|🏼|1 1 1 1
3|自己與舊友|🏼|🏼|🏼|🏼|1 1 1 1

### E8702 家中家的家園。。。。␠的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家中。在酒|家中|家|的|家|1 1 1 1
2|後，他發現|園|。|。|。|1 1 1 1
3|自己與舊友|。|␠|的|，|1 1 1 1

## 107 train-s1180 

输入 與搭檔亞當活潑甚至有些幼稚的行為比起來，他以 

原生 一種更成熟的方式，對自己進行了反思。他 

原文 他的冷靜、邏輯、嚴肅的

### A8701 自己的的的堅，，，，在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|自己|的|的|的|2 2 2 2
2|，對自己進行|堅|，|，|，|2 2 2 2
3|了反思。他|，|在|，|，|2 2 2 2

### A8702 一個的的的態度，，，，了，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|一個|的|的|的|1 1 1 1
2|，對自己進行|態度|，|，|，|1 1 1 1
3|了反思。他|，|了|，|的|1 1 1 1

### B8701 一種的的的態度，感，和，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|一種|的|的|的|1 1 1 1
2|，對自己進行|態度|，|感|，|1 1 1 1
3|了反思。他|和|，|，|，|1 1 1 1

### B8702 一的在的行為的在的在的是的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|一|的|在|的|3 3 3 3
2|，對自己進行|行為|的|在|的|3 3 3 3
3|了反思。他|在|的|是|的|3 3 3 3

### C8701 一種的為，他的將，他的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|一種|的|為|，|1 1 1 1
2|，對自己進行|他|的|將|，|1 1 1 1
3|了反思。他|他|的|，|，|1 1 1 1

### C8702 自己自己在的行為方式在的，他在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|自己|自己|在|的|1 1 1 1
2|，對自己進行|行為|方式|在|的|1 1 1 1
3|了反思。他|，|他|在|的|1 1 1 1

### D8701 一種的的一個個的的一個個的的一個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|一種|的|的|一個|3 3 3 3
2|，對自己進行|個|的|的|一個|3 3 3 3
3|了反思。他|個|的|的|一個|3 3 3 3

### D8702 自己的人的的行為人，，在人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|自己的|人|的|的|1 1 1 1
2|，對自己進行|行為|人|，|，|1 1 1 1
3|了反思。他|在|人|，|，|1 1 1 1

### E8701 大em大觀的的大觀的來大觀 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|大|em|大|觀|1 1 1 1
2|，對自己進行|的|的|大|觀|1 1 1 1
3|了反思。他|的|來|大|觀|1 1 1 1

### E8702 一種的的的態度，的，的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|一種更成熟的方式|一種|的|的|的|1 1 1 1
2|，對自己進行|態度|，|的|，|1 1 1 1
3|了反思。他|的|的|的|的|1 1 1 1

## 108 train-s2284 

输入 2003年，曼寧宣布退役，此 

原生 后的10年里，他一直致力于慈善事业， 

原文 後重返母校擔任籃球助理教練。

### A8701 后的后，，他他，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|后|，|，|1 1 1 1
2|里，他一直|他|他|，|，|2 2 1 1
3|致力于慈善事业，|，|，|，|，|3 1 1 1

### A8702 后的为成为成为2的，，2是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|为|成为|成为|1 1 1 1
2|里，他一直|2|的|，|，|1 1 1 1
3|致力于慈善事业，|2|是|，|，|3 1 1 1

### B8701 后的之后在的他，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|之后|在|的|1 1 1 1
2|里，他一直|他|，|，|，|1 1 1 1
3|致力于慈善事业，|，|，|，|，|1 1 1 1

### B8702 后的他他為了的與為的的與為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|他|他|為|3 3 3 3
2|里，他一直|了|的|與|為|3 3 3 3
3|致力于慈善事业，|的|的|與|為|3 3 3 3

### C8701 后的后的是系列电影的，，，是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|后的|是|系列|1 1 1 1
2|里，他一直|电影|的|，|，|1 1 1 1
3|致力于慈善事业，|，|是|，|，|4 1 1 1

### C8702 后的后的在在2的在，2在在在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|后的|在|在|1 1 1 1
2|里，他一直|2|的|在|，|1 1 1 1
3|致力于慈善事业，|2|在|在|在|1 1 1 1

### D8701 后的是是他的2的的10次是2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|是|是|他的|3 3 3 3
2|里，他一直|2|的|的|1|3 3 3 3
3|致力于慈善事业，|0|次|是|2|3 3 3 3

### D8702 后的他在在22和，22，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|他|在|在|1 1 1 1
2|里，他一直|2|2|和|，|1 1 1 1
3|致力于慈善事业，|2|2|，|，|1 1 1 1

### E8701 后的urn是关系家他的关系。关系关系关系 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|urn|是|关系|1 1 1 1
2|里，他一直|家|他|的|关系|1 1 1 1
3|致力于慈善事业，|。|关系|关系|关系|1 1 1 1

### E8702 后的␠为他，␠，，他他年， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|后的10年|后的|␠|为|他|1 1 1 1
2|里，他一直|，|␠|，|，|1 1 1 1
3|致力于慈善事业，|他|他|年|，|1 1 1 1

## 109 train-s3883 

输入 冰河龍的屬名意為「冰河蜥蜴」，因其化石 

原生 在冰川期的沉积物中發現，所以得 

原文 是在南極橫貫山脈的比爾德莫

### A8701 在的在的冰地的，而，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|的|在|的|2 2 2 2
2|的沉积物中|冰|地|的|，|2 2 2 2
3|發現，所以得|而|，|，|，|2 2 2 2

### A8702 在為發現發現於的的的冰中地的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|為|發現|發現|1 1 1 1
2|的沉积物中|於|的|的|的|1 1 1 1
3|發現，所以得|冰|中|地|的|1 1 1 1

### B8701 在在在為冰，的，所以為為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|在|在|為|1 1 1 1
2|的沉积物中|冰|，|的|，|1 1 1 1
3|發現，所以得|所以|為|為|，|1 1 1 1

### B8702 在在在為冰的在的，在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|在|在|為|3 3 3 3
2|的沉积物中|冰|的|在|的|3 3 3 3
3|發現，所以得|，|在|在|的|3 3 3 3

### C8701 在的為，所以的為，其的為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|的|為|，|1 1 1 1
2|的沉积物中|所以|的|為|，|1 1 1 1
3|發現，所以得|其|的|為|，|1 1 1 1

### C8702 在的在的冰河河河冰的河的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|的|在|的|1 1 1 1
2|的沉积物中|冰|河|河|河|1 1 1 1
3|發現，所以得|冰|的|河|的|1 1 1 1

### D8701 在的的冰川中的發現而而的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|的|的|冰|3 3 3 3
2|的沉积物中|川|中|的|發現|2 3 3 3
3|發現，所以得|而|而|的|1|3 3 3 3

### D8702 在和，，，冰，，，地，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|和|，|，|1 1 1 1
2|的沉积物中|，|冰|，|，|1 1 1 1
3|發現，所以得|，|地|，|，|1 1 1 1

### E8701 在␠fossils動物時代中的大時代中期間大時代 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|在|␠fossils|動物|時代|1 1 1 1
2|的沉积物中|中|的|大|時代|1 1 1 1
3|發現，所以得|中|期間|大|時代|1 1 1 1

### E8702 發現的的的冰中的是的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在冰川期|發現|的|的|的|1 1 1 1
2|的沉积物中|冰|中|的|是|1 1 1 1
3|發現，所以得|的|，|的|，|1 1 1 1

## 110 train-s2281 

输入 丸都山城於246年和36 

原生 6年被攻陷，城址在今（2 

原文 7年先後兩次被毀，後又重建

### A8701 6年年年建建，，是在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|年|年|年|1 2 1 2
2|陷，城址|建|建|，|，|2 2 2 2
3|在今（2|是|在|，|，|2 2 2 2

### A8702 6被，的都了在，是是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|被|，|的|1 1 1 1
2|陷，城址|都|了|在|，|1 1 1 1
3|在今（2|是|是|，|，|1 1 1 1

### B8701 6被的的，，都，是，，： 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|被|的|的|1 1 1 1
2|陷，城址|，|，|都|，|1 1 1 1
3|在今（2|是|，|，|：|1 1 1 1

### B8702 621於其在為於，於為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|2|1|於|3 3 3 3
2|陷，城址|其|在|為|於|3 3 3 3
3|在今（2|，|於|為|為|3 3 3 3

### C8701 6年年，是皆␠，是的␠， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|年|年|，|4 1 1 1
2|陷，城址|是|皆|␠|，|1 1 1 1
3|在今（2|是|的|␠|，|1 1 1 1

### C8702 6年都的，，在的，是在是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|年|都|的|1 1 1 1
2|陷，城址|，|，|在|的|1 1 1 1
3|在今（2|，|是|在|是|1 1 1 1

### D8701 6的被被攻的的11年11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|的|被|被|3 3 3 3
2|陷，城址|攻|的|的|1|3 3 3 3
3|在今（2|1|年|1|1|3 3 3 3

### D8702 6城城，是城，和城的城的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|城|城|，|1 1 1 1
2|陷，城址|是|城|，|和|1 1 1 1
3|在今（2|城|的|城|的|1 1 1 1

### E8701 6年大战争中␠the大战争中␠the大战争 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|年|大|战争|4 1 1 1
2|陷，城址|中|␠the|大|战争|1 1 1 1
3|在今（2|中|␠the|大|战争|1 1 1 1

### E8702 6年被，被␠，，被␠，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年被攻|6|年|被|，|3 1 1 1
2|陷，城址|被|␠|，|，|1 1 1 1
3|在今（2|被|␠|，|，|1 1 1 1

## 111 train-s2315 

输入 1990年代中期，本線仍然使用丹尼士喝采巴士行走，可是客量已大不如前，班次 

原生 也由每天一班改为每天两班，客量 

原文 每每在15分鐘以上，當時掛牌車有

### A8701 也也也也少少少，本本本， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|也|也|1 1 1 1
2|班改为每天两|少|少|少|，|4 1 1 1
3|班，客量|本|本|本|，|3 3 1 1

### A8702 也的的也少了了，，请问了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|的|的|也|1 1 1 1
2|班改为每天两|少了|了|，|，|4 1 1 1
3|班，客量|请问|了|，|，|1 1 1 1

### B8701 也也也，因此已也，本开始也， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|也|，|1 1 1 1
2|班改为每天两|因此|已|也|，|3 1 1 1
3|班，客量|本|开始|也|，|1 1 1 1

### B8702 也也已少，。本。本本本的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|已|少|3 3 3 3
2|班改为每天两|，|。|本|。|3 3 3 3
3|班，客量|本|本|本|的|3 3 3 3

### C8701 也也，，，的，，，的,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|，|，|4 1 1 1
2|班改为每天两|，|的|，|，|4 1 1 1
3|班，客量|，|的|,|，|4 1 1 1

### C8702 也也已也少少了，于是本在也 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|已|也|1 1 1 1
2|班改为每天两|少|少|了|，|1 1 1 1
3|班，客量|于是|本|在|也|1 1 1 1

### D8701 也少也减少。。，19年␠the1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|少|也|减少|3 3 3 3
2|班改为每天两|。|。|，|1|3 3 3 3
3|班，客量|9|年|␠the|1|3 3 3 3

### D8702 也客多也减少减少，减少的客的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|客|多|也|1 1 1 1
2|班改为每天两|减少|减少|，|减少|1 1 1 1
3|班，客量|的|客|的|，|1 1 1 1

### E8701 也也也也大少大。本urn大🏼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|也|也|4 1 1 1
2|班改为每天两|大|少|大|。|4 1 1 1
3|班，客量|本|urn|大|🏼|4 1 1 1

### E8702 也也也，因此了的了，人的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|也由每天一|也|也|也|，|3 1 1 1
2|班改为每天两|因此|了|的|了|1 1 1 1
3|班，客量|，|人|的|，|1 1 1 1

## 112 train-s3710 

输入 例如在便利店高買一百元貨品，可能被監 

原生 察員發現，但高買一百元貨品的 

原文 禁一個月，平均每元坐監0.3天

### A8701 察者，，，要求，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|者|，|，|2 2 2 2
2|但高買一百|，|要求|，|，|2 2 2 2
3|元貨品的|，|，|，|，|2 2 1 1

### A8702 察，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|，|，|，|1 1 1 1
2|但高買一百|，|，|，|，|1 1 1 1
3|元貨品的|，|，|，|，|1 1 1 1

### B8701 察員員，會會會，會會會， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|員|員|，|1 1 1 1
2|但高買一百|會|會|會|，|1 1 1 1
3|元貨品的|會|會|會|，|1 1 1 1

### B8702 察的␠�的，的␠such會是的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|的|␠�|的|3 3 3 3
2|但高買一百|，|的|␠such|會|3 3 3 3
3|元貨品的|是|的|的|的|3 3 3 3

### C8701 察的，，，的␠，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|的|，|，|1 1 1 1
2|但高買一百|，|的|␠|，|3 1 1 1
3|元貨品的|，|的|，|，|4 1 1 1

### C8702 察␠在␠�␠在␠1␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|␠|在|␠�|1 1 1 1
2|但高買一百|�|␠|在|␠|4 1 1 1
3|元貨品的|1|␠|␠|␠|1 1 1 1

### D8701 察員，並要求的，␠the␠price␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|員|，|並|3 3 3 3
2|但高買一百|要求|的|，|␠the|3 3 3 3
3|元貨品的|␠price|␠the|,|␠the|3 3 3 3

### D8702 察，，，，人，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|，|，|，|1 1 1 1
2|但高買一百|，|人|，|，|1 1 1 1
3|元貨品的|，|，|，|，|1 1 1 1

### E8701 察␠�␠�貨品者大貨品案大貨 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|␠�|␠�|貨|1 1 1 1
2|但高買一百|品|者|大|貨|4 1 1 1
3|元貨品的|品|案|大|貨|4 1 1 1

### E8702 察，的，的，的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|察員發現，|察|，|的|，|1 1 1 1
2|但高買一百|的|，|的|，|1 1 1 1
3|元貨品的|的|，|的|，|1 1 1 1

## 113 train-s1314 

输入 位於梭羅北部14公里的Adisumarmo國際機場有直接飛往吉隆坡 

原生 的航班，但由於機場的運行人員不足 

原文 ，新加坡，並在朝覲季節，沙

### A8701 的的的的航班機，，在在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|的|2 2 2 2
2|由於機場的|航班|機|，|，|2 2 2 2
3|運行人員不足|在|在|，|，|2 2 2 2

### A8702 的的的的航班機航班機場，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|的|1 1 1 1
2|由於機場的|航班|機|航班|機|1 1 1 1
3|運行人員不足|場|，|，|，|1 1 1 1

### B8701 的的的的航班航班航班␠Air␠飛航班␠Air 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|的|1 1 1 1
2|由於機場的|航班|航班|航班|␠Air|1 1 1 1
3|運行人員不足|␠|飛|航班|␠Air|1 1 1 1

### B8702 的新加坡新加坡的飛新加坡新加坡飛機飛新加坡飛 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|新加坡|新加坡|的|3 3 3 3
2|由於機場的|飛|新加坡|新加坡|飛|3 3 3 3
3|運行人員不足|機|飛|新加坡|飛|3 3 3 3

### C8701 的的的，機的␠，機的␠， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|，|1 1 1 1
2|由於機場的|機|的|␠|，|1 1 1 1
3|運行人員不足|機|的|␠|，|1 1 1 1

### C8702 的的都的航班飛飛飛。至飛飛 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|都|的|1 1 1 1
2|由於機場的|航班|飛|飛|飛|1 1 1 1
3|運行人員不足|。|至|飛|飛|1 1 1 1

### D8701 的的的11的的航班。。12 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|1|3 3 3 3
2|由於機場的|1|的|的|航班|3 3 3 3
3|運行人員不足|。|。|1|2|3 3 3 3

### D8702 的機機，機機，在2機，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|機|機|，|1 1 1 1
2|由於機場的|機|機|，|在|1 1 1 1
3|運行人員不足|2|機|，|，|1 1 1 1

### E8701 的的的航班。↵↵航班航班号␠flight航班航班 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|航班|1 1 1 1
2|由於機場的|。|↵↵|航班|航班|1 1 1 1
3|運行人員不足|号|␠flight|航班|航班|1 1 1 1

### E8702 的的的的航班航班航班。航班␠的有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的航班，但|的|的|的|的|1 1 1 1
2|由於機場的|航班|航班|航班|。|1 1 1 1
3|運行人員不足|航班|␠|的|有|1 1 1 1

## 114 train-s3541 

输入 鄭案的辯護律師認為這兩份資料根據 

原生 《刑事訴訟法》第100條 

原文 《保守國家秘密法》都不應歸為國家機

### A8701 《法的的條》》法規的法法 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|法|的|的|2 1 2 2
2|�法》第|條|》|》|法|2 2 2 2
3|100條|規|的|法|法|2 2 2 2

### A8702 證和的的內容證證的，證認為的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|證|和|的|的|1 1 1 1
2|�法》第|內容|證|證|的|1 1 1 1
3|100條|，|證|認為|的|1 1 1 1

### B8701 《的法的適用，律法，的的␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|的|法|的|1 1 1 1
2|�法》第|適用|，|律|法|3 1 1 1
3|100條|，|的|的|␠of|1 1 1 1

### B8702 《的是的》的《的的的《的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|的|是|的|3 3 3 3
2|�法》第|》|的|《|的|3 3 3 3
3|100條|的|的|《|的|3 3 3 3

### C8701 證的法，是的是，「的案， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|證|的|法|，|1 1 1 1
2|�法》第|是|的|是|，|1 1 1 1
3|100條|「|的|案|，|1 1 1 1

### C8702 《的在的條規定法法》的法的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|的|在|的|1 1 1 1
2|�法》第|條|規定|法|法|1 1 1 1
3|100條|》|的|法|的|1 1 1 1

### D8701 2的的法規律是是不的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|2|的|的|法|3 3 3 3
2|�法》第|規|律|是|是|3 3 3 3
3|100條|不|的|的|的|3 3 3 3

### D8702 《人，，《法律，，《法律，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|人|，|，|1 1 1 1
2|�法》第|《|法律|，|，|1 1 1 1
3|100條|《|法律|，|，|1 1 1 1

### E8701 《案大關係》案大原則，的大原則 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|案|大|關係|1 1 1 1
2|�法》第|》|案|大|原則|1 1 1 1
3|100條|，|的|大|原則|1 1 1 1

### E8702 《的的的條規定原則原則原則的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《刑事訴�|《|的|的|的|1 1 1 1
2|�法》第|條|規定|原則|原則|3 1 1 1
3|100條|原則|的|的|，|1 1 1 1

## 115 train-s2057 

输入 1997年在Novogrudok區建立了一清真 

原生 寺，是什叶派穆斯林的宗教活动 

原文 寺，19世紀前多數清真寺

### A8701 寺寺寺寺寺，1，21，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|寺|寺|寺|2 1 2 1
2|叶派穆斯|寺|，|1|，|1 1 1 1
3|林的宗教活动|2|1|，|，|2 1 1 2

### A8702 寺教堂教堂中心的的,,是了,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|教堂|教堂|中心|1 1 1 1
2|叶派穆斯|的|的|,|,|1 1 1 1
3|林的宗教活动|是|了|,|,|1 1 1 1

### B8701 寺寺，:11在的1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|寺|，|:|1 1 1 1
2|叶派穆斯|1|1|在|的|1 1 1 1
3|林的宗教活动|1|，|，|，|1 1 1 1

### B8702 寺清清的清在在清的清清清 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|清|清|的|3 3 3 3
2|叶派穆斯|清|在|在|清|3 3 3 3
3|林的宗教活动|的|清|清|清|3 3 3 3

### C8701 寺的，，是是是，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|的|，|，|1 1 1 1
2|叶派穆斯|是|是|是|，|1 1 1 1
3|林的宗教活动|，|的|，|，|1 1 1 1

### C8702 寺堂教堂清真寺寺寺的的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|堂|教堂|清|1 1 1 1
2|叶派穆斯|真|寺|寺|寺|1 1 1 1
3|林的宗教活动|的|的|在|的|1 1 1 1

### D8701 寺寺，学校1在1伊斯兰教的11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|寺|，|学校|3 3 3 3
2|叶派穆斯|1|在|1|伊斯兰|3 3 3 3
3|林的宗教活动|教|的|1|1|3 3 3 3

### D8702 寺人，，2人，，2人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|人|，|，|1 1 1 1
2|叶派穆斯|2|人|，|，|1 1 1 1
3|林的宗教活动|2|人|，|，|1 1 1 1

### E8701 寺rist大寺rist␠the大宗教ristrist大宗教 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|rist|大|寺|1 1 1 1
2|叶派穆斯|rist|␠the|大|宗教|1 1 1 1
3|林的宗教活动|rist|rist|大|宗教|1 1 1 1

### E8702 寺的的的穆是是是↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|寺，是什|寺|的|的|的|1 1 1 1
2|叶派穆斯|穆|是|是|是|1 1 1 1
3|林的宗教活动|↵|↵|↵|↵|1 1 1 1

## 116 train-s2755 

输入 至此，義大利軍隊到達其推進最遠處 

原生 的基爾，並在基爾附近開始了進 

原文 ，第1黑衫軍師佔領了西迪

### A8701 的，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|，|，|，|2 2 2 2
2|並在基爾|，|在|，|，|2 2 2 2
3|附近開始了進|，|，|，|，|2 2 2 2

### A8702 的，，，，了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|，|，|，|1 1 1 1
2|並在基爾|，|了|，|，|1 1 1 1
3|附近開始了進|，|了|，|，|1 1 1 1

### B8701 的，，␠並，軍，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|，|，|␠|1 1 1 1
2|並在基爾|並|，|軍|，|1 1 1 1
3|附近開始了進|，|，|，|，|1 1 1 1

### B8702 的約約為11距離為11距離為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|約|約|為|3 3 3 3
2|並在基爾|1|1|距離|為|3 3 3 3
3|附近開始了進|1|1|距離|為|3 3 3 3

### C8701 ，1，，並的，，並的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|，|1|，|，|1 1 1 1
2|並在基爾|並|的|，|，|1 1 1 1
3|附近開始了進|並|的|，|，|1 1 1 1

### C8702 的約達的1，在的1東在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|約|達|的|1 1 1 1
2|並在基爾|1|，|在|的|1 1 1 1
3|附近開始了進|1|東|在|的|1 1 1 1

### D8701 的的的聖加的的聖地的的聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|的|的|聖|3 3 3 3
2|並在基爾|加|的|的|聖|3 3 3 3
3|附近開始了進|地|的|的|聖|3 3 3 3

### D8702 ，，，，，約，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|，|，|，|，|1 1 1 1
2|並在基爾|，|約|，|，|1 1 1 1
3|附近開始了進|，|，|，|，|1 1 1 1

### E8701 的約大邊關點大邊關。大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|約|大|邊|1 1 1 1
2|並在基爾|關|點|大|邊|1 1 1 1
3|附近開始了進|關|。|大|戰|1 1 1 1

### E8702 的，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的基爾，|的|，|，|，|1 1 1 1
2|並在基爾|，|，|，|，|1 1 1 1
3|附近開始了進|，|，|，|，|1 1 1 1

## 117 train-s2292 

输入 不同於法語或德語，大量丹麥語 

原生 詞語的詞彙在德語中並未 

原文 詞彙在形式上並不符合發音規則

### A8701 詞的詞的語在在，在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|的|詞|的|2 1 2 2
2|彙在德|語|在|在|，|2 2 2 2
3|語中並未|在|，|，|，|2 2 2 2

### A8702 詞語的語源語語語源的語語 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|語|的|語|1 1 1 1
2|彙在德|源|語|語|語|1 1 1 1
3|語中並未|源|的|語|語|1 1 1 1

### B8701 詞語語語語，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|語|語|語|1 1 1 1
2|彙在德|語|，|，|，|1 1 1 1
3|語中並未|，|，|，|，|1 1 1 1

### B8702 的的在的語的在的語在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|的|的|在|的|3 3 3 3
2|彙在德|語|的|在|的|3 3 3 3
3|語中並未|語|在|在|的|3 3 3 3

### C8701 詞的語在德中中中間的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|的|語|在|1 1 1 1
2|彙在德|德|中|中|中|1 1 1 1
3|語中並未|間|的|，|，|1 1 1 1

### C8702 的人在語音中國在的語，在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|的|人|在|語|1 1 1 1
2|彙在德|音|中國|在|的|1 1 1 1
3|語中並未|語|，|在|的|1 1 1 1

### D8701 詞的␠в中文中有␠в␠в沒有的.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|的|␠в|中文|3 3 2 2
2|彙在德|中|有|␠в|␠в|3 3 2 3
3|語中並未|沒有|的|.|␠the|3 3 2 3

### D8702 的人，語音人，，或人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|的|人|，|語|1 1 1 1
2|彙在德|音|人|，|，|1 1 1 1
3|語中並未|或|人|，|，|1 1 1 1

### E8701 詞␠speakers詞國家的詞詞語言學詞詞關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|␠speakers|詞|國家|1 1 1 1
2|彙在德|的|詞|詞|語言|1 1 1 1
3|語中並未|學|詞|詞|關係|1 1 1 1

### E8702 詞在的在語中中中間，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|詞語的詞|詞|在|的|在|1 1 1 1
2|彙在德|語|中|中|中|1 1 1 1
3|語中並未|間|，|的|，|1 1 1 1

## 118 train-s3555 

输入 1953年7月23日港督葛量洪爵士主持啟鑰典禮， 

原生 並宣讀了《中華人民共和國香港特別 

原文 而在場參禮嘉賓有鄧鏡波，

### A8701 宣宣布，香港為「，，並在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|宣|宣布|，|香港|2 2 2 2
2|《中華人民|為|「|，|，|2 2 2 2
3|共和國香港特別|並|在|，|，|2 2 2 2

### A8702 並了於與之為為的，為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|並|了|於|與|1 1 1 1
2|《中華人民|之|為|為|的|1 1 1 1
3|共和國香港特別|，|為|，|，|1 1 1 1

### B8701 1日港，1港港，1港港， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|1|日|港|，|1 1 1 1
2|《中華人民|1|港|港|，|1 1 1 1
3|共和國香港特別|1|港|港|，|1 1 1 1

### B8702 並香港啟為港香港港為港港港港 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|並|香港|啟|為|3 3 3 3
2|《中華人民|港|香港|港|為|3 3 3 3
3|共和國香港特別|港|港|港|港|3 3 3 3

### C8701 並香港␠the，並的，，並的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|並|香港|␠the|，|1 1 1 1
2|《中華人民|並|的|，|，|1 1 1 1
3|共和國香港特別|並|的|，|，|1 1 1 1

### C8702 並香港在陳家的先生的主持下在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|並|香港|在|陳|1 1 1 1
2|《中華人民|家|的|先生|的|1 1 1 1
3|共和國香港特別|主持|下|在|的|1 1 1 1

### D8701 1年1香港1的1香港1的11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|1|年|1|香港|3 3 3 3
2|《中華人民|1|的|1|香港|3 3 3 3
3|共和國香港特別|1|的|1|1|3 3 3 3

### D8702 宣約1在1港香港，並11， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|宣|約|1|在|1 1 1 1
2|《中華人民|1|港|香港|，|1 1 1 1
3|共和國香港特別|並|1|1|，|1 1 1 1

### E8701 並_{大華}}}}{}_{大會議 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|並|_{|大|華|1 1 1 1
2|《中華人民|}|}|}|}|1 1 1 1
3|共和國香港特別|{}|_{|大|會議|1 1 1 1

### E8702 宣␠香港中華政府，，並宣告為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並宣讀了|宣|␠|香港|中|1 1 1 1
2|《中華人民|華|政府|，|，|1 1 1 1
3|共和國香港特別|並|宣告|為|，|1 1 1 1

## 119 train-s3702 

输入 供給（supply），指特定市場上在一定時期內，與每一 

原生 個特定的產品或服務的供應者之間的 

原文 銷售價格相對應，生產者願意且能供

### A8701 個個商品的供供有關的量量。。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|個|商品|的|2 1 2 2
2|或服務的供|供|供|有關|的|2 2 2 2
3|應者之間的|量|量|。|。|2 2 2 2

### A8702 個產品產品之間的的之間的關係。。。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|產品|產品|之間|1 1 1 1
2|或服務的供|的|的|之間|的|1 1 1 1
3|應者之間的|關係|。|。|。|1 1 1 1

### B8701 個個的的供的之間之間的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|個|的|的|1 1 1 1
2|或服務的供|供|的|之間|之間|1 1 1 1
3|應者之間的|的|的|的|的|1 1 1 1

### B8702 個特定特定的產品特定供產品的的供的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|特定|特定|的|3 3 3 3
2|或服務的供|產品|特定|供|產品|3 3 3 3
3|應者之間的|的|的|供|的|3 3 3 3

### C8701 個或多之間，供的或，供的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|或多|之間|，|1 1 1 1
2|或服務的供|供|的|或|，|1 1 1 1
3|應者之間的|供|的|的|，|1 1 1 1

### C8702 個個（的）））））的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|個|（|的|1 1 1 1
2|或服務的供|）|）|）|）|1 1 1 1
3|應者之間的|）|的|在|的|1 1 1 1

### D8701 個特定的特定產品供的供給。。。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|特定|的|特定|3 3 3 3
2|或服務的供|產品|供|的|供|3 3 3 3
3|應者之間的|給|。|。|。|3 3 3 3

### D8702 個商品產品產品的供物供給人市場。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|商品|產品|產品|1 1 1 1
2|或服務的供|的|供|物|供|1 1 1 1
3|應者之間的|給|人|市場|。|1 1 1 1

### E8701 個產品之間產品的的之間關係。。之間關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|產品|之間|產品|1 1 1 1
2|或服務的供|的|的|之間|關係|1 1 1 1
3|應者之間的|。|。|之間|關係|1 1 1 1

### E8702 個產品產品的供之間的的數數數。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|個特定的產品|個|產品|產品|的|1 1 1 1
2|或服務的供|供|之間|的|的|3 1 1 1
3|應者之間的|數|數|數|。|3 1 1 1

## 120 train-s1193 

输入 監督是大主教瑪·亞普芮·慕肯，大主教 

原生 的兒子，也是大主教的長子。他 

原文 轄區由超過二十八間教會和一個

### A8701 的斯，的主，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|斯|，|的|2 2 2 2
2|大主教的|主|，|，|，|2 2 2 2
3|長子。他|，|，|，|，|2 2 2 2

### A8702 的的，，是是是，是是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|的|，|，|1 1 1 1
2|大主教的|是|是|是|，|1 1 1 1
3|長子。他|是|是|，|，|1 1 1 1

### B8701 的的·的在，。。，的的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|的|·|的|1 1 1 1
2|大主教的|在|，|。|。|1 1 1 1
3|長子。他|，|的|的|。|1 1 1 1

### B8702 的的在的在的在的在的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|的|在|的|3 3 3 3
2|大主教的|在|的|在|的|3 3 3 3
3|長子。他|在|的|在|的|3 3 3 3

### C8701 阿的␠ch，1的␠ch，1的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|阿|的|␠ch|，|1 1 1 1
2|大主教的|1|的|␠ch|，|1 1 1 1
3|長子。他|1|的|的|，|1 1 1 1

### C8702 的的在的圖的的的的的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|的|在|的|1 1 1 1
2|大主教的|圖|的|的|的|1 1 1 1
3|長子。他|的|的|在|的|1 1 1 1

### D8701 的的的聖職的的聖職的是聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|的|的|聖|3 3 3 3
2|大主教的|職|的|的|聖|3 3 3 3
3|長子。他|職|的|是|聖|3 3 3 3

### D8702 的·，，，·，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|·|，|，|1 1 1 1
2|大主教的|，|·|，|，|1 1 1 1
3|長子。他|，|，|，|，|1 1 1 1

### E8701 的的大統領大大統領大大統 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|的|大|統|1 1 1 1
2|大主教的|領|大|大|統|1 1 1 1
3|長子。他|領|大|大|統|4 1 1 1

### E8702 的␠的，他␠的，大␠的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的兒子，也是|的|␠|的|，|1 1 1 1
2|大主教的|他|␠|的|，|1 1 1 1
3|長子。他|大|␠|的|，|1 1 1 1

## 121 train-s3010 

输入 戰後他曾擔任多國大使：開羅（1950至1954年）、北約（1954 

原生 至1956年）、蘇聯（19 

原文 年）、華盛頓（1955到1

### A8701 至1␠）、南（（（1（）、）、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|1|␠|）、|2 2 2 2
2|6年）、蘇|南|（|（|（|2 2 2 2
3|聯（19|1|（|）、|）、|2 2 2 2

### A8702 至）、、）、蘇（（、）、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|）、|、|）、|1 1 1 1
2|6年）、蘇|蘇|（|（|、|1 1 1 1
3|聯（19|）、|、|、|、|1 1 1 1

### B8701 至至）、）及的（（11）） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|至|）、|）|1 1 1 1
2|6年）、蘇|及|的|（|（|1 1 1 1
3|聯（19|1|1|）|）|1 1 1 1

### B8702 至11、11蘇（11巴黎（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|1|1|、|3 3 3 3
2|6年）、蘇|1|1|蘇|（|3 3 3 3
3|聯（19|1|1|巴黎|（|3 3 3 3

### C8701 至至）、，以及（（，1的）， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|至|）、|，|1 1 1 1
2|6年）、蘇|以及|（|（|，|1 1 1 1
3|聯（19|1|的|）|，|1 1 1 1

### C8702 至11）及、及（1111 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|1|1|）|1 1 1 1
2|6年）、蘇|及|、|及|（|1 1 1 1
3|聯（19|1|1|1|1|1 1 1 1

### D8701 至1））、中（（（1）、（1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|1|）|）、|3 3 3 3
2|6年）、蘇|中|（|（|（|3 3 3 3
3|聯（19|1|）、|（|1|3 3 3 3

### D8702 至、，、1（（（（大使，、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|、|，|、|1 1 1 1
2|6年）、蘇|1|（|（|（|1 1 1 1
3|聯（19|（|大使|，|、|1 1 1 1

### E8701 至至）、）、蘇）↵大）、南）↵大大使 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|至|）、|）、|1 1 1 1
2|6年）、蘇|蘇|）↵|大|）、|1 1 1 1
3|聯（19|南|）↵|大|大使|1 1 1 1

### E8702 至至至191））和␠（， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|至195|至|至|至|1|1 1 1 1
2|6年）、蘇|9|1|）|）|1 1 1 1
3|聯（19|和|␠|（|，|1 1 1 1

## 122 train-s357 

输入 2002年，鞏曉彬以33歲的年齡 

原生 ，成為了中國第一位在國際奧林匹克運動 

原文 再次被徵招入國家隊參加了世錦

### A8701 ，，，，，成為，，，成為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|，|，|，|2 2 2 2
2|第一位在國際奧|，|成為|，|，|2 2 2 2
3|林匹克運動|，|成為|，|，|2 2 2 2

### A8702 成為成為，，成為成為成為成為成為的的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|成為|成為|，|，|1 1 1 1
2|第一位在國際奧|成為|成為|成為|成為|1 1 1 1
3|林匹克運動|成為|的|的|。|1 1 1 1

### B8701 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|，|，|，|1 1 1 1
2|第一位在國際奧|，|，|，|，|1 1 1 1
3|林匹克運動|，|，|，|，|1 1 1 1

### B8702 ，在成為成為中國的成為的同時在成為成為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|在|成為|成為|3 3 3 3
2|第一位在國際奧|中國|的|成為|的|3 3 3 3
3|林匹克運動|同時|在|成為|成為|3 3 3 3

### C8701 ，了了，成為的，，，的了， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|了|了|，|1 1 1 1
2|第一位在國際奧|成為|的|，|，|1 1 1 1
3|林匹克運動|，|的|了|，|1 1 1 1

### C8702 ，成為在␠the␠␠的隊員員隊。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|成為|在|␠the|1 1 1 1
2|第一位在國際奧|␠|␠|的|隊|1 1 1 1
3|林匹克運動|員|員|隊|。|1 1 1 1

### D8701 ，的的成為2的的公司總的，公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|的|的|成為|3 3 3 3
2|第一位在國際奧|2|的|的|公司|3 3 3 3
3|林匹克運動|總|的|，|公司|3 3 3 3

### D8702 ，上，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|上|，|，|1 1 1 1
2|第一位在國際奧|在|，|，|，|1 1 1 1
3|林匹克運動|，|，|，|，|1 1 1 1

### E8701 ，成為大大學的家大大學。門大大學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|成為|大|大學|1 1 1 1
2|第一位在國際奧|的|家|大|大學|1 1 1 1
3|林匹克運動|。|門|大|大學|1 1 1 1

### E8702 ，成為被，成為中國的，成為中國的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，成為了中國|，|成為|被|，|1 1 1 1
2|第一位在國際奧|成為|中國|的|，|1 1 1 1
3|林匹克運動|成為|中國|的|的|1 1 1 1

## 123 train-s3003 

输入 莎莉，Sara Lee，是一定數量冷凍包裝食物 

原生 的零售商。她有1000個冷� 

原文 的品牌，在東南亞廣告口號是「莎莉

### A8701 的的的的。，。。，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|的|的|1 1 1 1
2|有100|。|，|。|。|1 1 1 1
3|0個冷�|，|，|，|，|1 1 1 1

### A8702 的的的。她。，，她她，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|的|。|1 1 1 1
2|有100|她|。|，|，|1 1 1 1
3|0個冷�|她|她|，|，|1 1 1 1

### B8701 的的的的。，。，。，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|的|的|1 1 1 1
2|有100|。|，|。|，|1 1 1 1
3|0個冷�|。|，|，|，|1 1 1 1

### B8702 的的在的，在在的，在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|在|的|3 3 3 3
2|有100|，|在|在|的|3 3 3 3
3|0個冷�|，|在|在|的|3 3 3 3

### C8701 的的，，她的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|，|，|1 1 1 1
2|有100|她|的|，|，|1 1 1 1
3|0個冷�|，|的|，|，|1 1 1 1

### C8702 的的在在，。在。。。在。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|在|在|1 1 1 1
2|有100|，|。|在|。|1 1 1 1
3|0個冷�|。|。|在|。|1 1 1 1

### D8701 的的的的的的的101的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|的|的|3 3 3 3
2|有100|的|的|的|1|3 3 3 3
3|0個冷�|0|1|的|1|3 3 3 3

### D8702 的人，，她她，，，她，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|人|，|，|1 1 1 1
2|有100|她|她|，|，|1 1 1 1
3|0個冷�|，|她|，|，|1 1 1 1

### E8701 的的食物食物。的_food食物。的食物食物 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|食物|食物|1 1 1 1
2|有100|。|的|_food|食物|1 1 1 1
3|0個冷�|。|的|食物|食物|1 1 1 1

### E8702 的的的的稱。的。。␠的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的零售商。她|的|的|的|的|1 1 1 1
2|有100|稱|。|的|。|1 1 1 1
3|0個冷�|。|␠|的|的|1 1 1 1

## 124 train-s1285 

输入 1935年他成為榮譽SS區隊長，軍階相等於準將 

原生 ，並在1941年被授予「榮 

原文 /大校，並成為魯道夫·赫斯

### A8701 ，，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|，|，|，|2 2 2 2
2|941年|，|在|，|，|2 2 2 2
3|被授予「榮|，|，|，|，|2 2 2 2

### A8702 級，，，，於於，於於於， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|級|，|，|，|1 1 1 1
2|941年|，|於|於|，|1 1 1 1
3|被授予「榮|於|於|於|，|1 1 1 1

### B8701 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|，|，|，|1 1 1 1
2|941年|，|，|，|，|1 1 1 1
3|被授予「榮|，|，|，|，|1 1 1 1

### B8702 ，他在為國的軍軍事軍為了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|他|在|為|3 3 3 3
2|941年|國|的|軍|軍|3 3 3 3
3|被授予「榮|事|軍|為|了|3 3 3 3

### C8701 ，的，，，的,，，的,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|的|，|，|1 1 1 1
2|941年|，|的|,|，|1 1 1 1
3|被授予「榮|，|的|,|，|1 1 1 1

### C8702 ，，，，，，在，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|，|，|，|1 1 1 1
2|941年|，|，|在|，|1 1 1 1
3|被授予「榮|，|，|，|，|1 1 1 1

### D8701 ，的的軍官級是軍官級，軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|的|的|軍|3 3 3 3
2|941年|官|級|是|軍|3 3 3 3
3|被授予「榮|官|級|，|軍|3 3 3 3

### D8702 ，，，，，軍，，，軍，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|，|，|，|1 1 1 1
2|941年|，|軍|，|，|1 1 1 1
3|被授予「榮|，|軍|，|，|1 1 1 1

### E8701 ，級大軍長隊大軍長隊大軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|級|大|軍|1 1 1 1
2|941年|長|隊|大|軍|1 1 1 1
3|被授予「榮|長|隊|大|軍|1 1 1 1

### E8702 ，級級，中，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在1|，|級|級|，|1 1 1 1
2|941年|中|，|，|，|1 1 1 1
3|被授予「榮|，|，|，|，|1 1 1 1

## 125 train-s3019 

输入 2011年7月3日開始的《華人星光大道》第一屆賽事 

原生 ，由中央電視台與華人協會共同舉辦， 

原文 ，以百位以上的初賽參賽者為起

### A8701 ，華，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|華|，|，|2 2 2 2
2|台與華人|，|，|，|，|2 2 2 2
3|協會共同舉辦，|，|，|，|，|2 2 2 2

### A8702 ，了，張家了，張家了，張 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|了|，|張|1 1 1 1
2|台與華人|家|了|，|張|1 1 1 1
3|協會共同舉辦，|家|了|，|張|1 1 1 1

### B8701 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|，|，|，|1 1 1 1
2|台與華人|，|，|，|，|1 1 1 1
3|協會共同舉辦，|，|，|，|，|1 1 1 1

### B8702 ，在將了2的由的主持的將為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|在|將|了|3 3 3 3
2|台與華人|2|的|由|的|3 3 3 3
3|協會共同舉辦，|主持|的|將|為|3 3 3 3

### C8701 ，時是，由的為，為的為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|時|是|，|1 1 1 1
2|台與華人|由|的|為|，|1 1 1 1
3|協會共同舉辦，|為|的|為|，|1 1 1 1

### C8702 ，在在在2的在的22在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|在|在|在|1 1 1 1
2|台與華人|2|的|在|的|1 1 1 1
3|協會共同舉辦，|2|2|在|的|1 1 1 1

### D8701 ，在受到在2年的中國大陸的的主持 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|在|受到|在|3 3 3 3
2|台與華人|2|年|的|中國|3 3 3 3
3|協會共同舉辦，|大陸|的|的|主持|3 3 3 3

### D8702 ，2名，由人，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|2|名|，|1 1 1 1
2|台與華人|由|人|，|，|1 1 1 1
3|協會共同舉辦，|，|，|，|，|1 1 1 1

### E8701 ，␠�大華人為大華人樂大音樂 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|␠�|大|華|1 1 1 1
2|台與華人|人|為|大|華|1 1 1 1
3|協會共同舉辦，|人|樂|大|音樂|1 1 1 1

### E8702 ，在被了中國的的的廣廣位， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由中央電視|，|在|被|了|1 1 1 1
2|台與華人|中國|的|的|的|1 1 1 1
3|協會共同舉辦，|廣|廣|位|，|1 1 1 1

## 126 train-s3684 

输入 1909年，香港大學籌備委員會成立 

原生 ，由李嘉诚擔任總理，並由 

原文 ，何啟更出任捐助董事會主席，香港各界

### A8701 ，，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|，|，|，|2 2 2 2
2|诚擔任總|，|在|，|，|2 2 2 2
3|理，並由|，|，|，|，|2 2 2 2

### A8702 ，，，，，了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|，|，|，|1 1 1 1
2|诚擔任總|，|了|，|，|1 1 1 1
3|理，並由|，|了|，|，|1 1 1 1

### B8701 ，，，，，年，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|，|，|，|1 1 1 1
2|诚擔任總|，|年|，|，|1 1 1 1
3|理，並由|，|，|，|，|1 1 1 1

### B8702 ，香港香港為香港香港香港大學的香港為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|香港|香港|為|3 3 3 3
2|诚擔任總|香港|香港|香港|大學|3 3 3 3
3|理，並由|的|香港|為|為|3 3 3 3

### C8701 ，了，，，的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|了|，|，|1 1 1 1
2|诚擔任總|，|的|，|，|1 1 1 1
3|理，並由|，|的|，|，|1 1 1 1

### C8702 ，，在，，，在的指導，（的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|，|在|，|1 1 1 1
2|诚擔任總|，|，|在|的|1 1 1 1
3|理，並由|指導|，|（|的|1 1 1 1

### D8701 ，年，香港大學的的大學會成立成立成立 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|年|，|香港|3 3 3 3
2|诚擔任總|大學|的|的|大學|3 3 3 3
3|理，並由|會|成立|成立|成立|3 3 3 3

### D8702 ，，，，，香港，，，大學，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|，|，|，|1 1 1 1
2|诚擔任總|，|香港|，|，|1 1 1 1
3|理，並由|，|大學|，|，|1 1 1 1

### E8701 ，為大運動會學大運動會學大運動 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|為|大|運動|1 1 1 1
2|诚擔任總|會|學|大|運動|1 1 1 1
3|理，並由|會|學|大|運動|1 1 1 1

### E8702 ，了一，，，，的，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，由李嘉|，|了一|，|，|1 1 1 1
2|诚擔任總|，|，|的|，|1 1 1 1
3|理，並由|，|，|，|，|1 1 1 1

## 127 train-s979 

输入 北美首映日期2007年8月10日， 

原生 由美国导演克里斯托弗·诺兰执导，莱 

原文 台灣於2007年10月19

### A8701 由次是电影公司制作制作，由在在于 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|次|是|电影|3 1 1 1
2|托弗·诺|公司|制作|制作|，|1 1 1 1
3|兰执导，莱|由|在|在|于|3 1 1 1

### A8702 由电影，，制作首主演的，电影，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|电影|，|，|4 1 1 1
2|托弗·诺|制作|首|主演|的|1 1 1 1
3|兰执导，莱|，|电影|，|，|1 1 1 1

### B8701 由原·的导演原·执导，，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|原|·|的|1 1 1 1
2|托弗·诺|导演|原|·|执导|1 1 1 1
3|兰执导，莱|，|，|，|的|1 1 1 1

### B8702 由首首导演，制作主演主演的的在主演 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|首|首|导演|3 3 3 3
2|托弗·诺|，|制作|主演|主演|3 3 3 3
3|兰执导，莱|的|的|在|主演|3 3 3 3

### C8701 由是电影，导演是电影，主演电影电影， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|是|电影|，|1 1 1 1
2|托弗·诺|导演|是|电影|，|1 1 1 1
3|兰执导，莱|主演|电影|电影|，|1 1 1 1

### C8702 由是在在2的在在2在在在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|是|在|在|1 1 1 1
2|托弗·诺|2|的|在|在|1 1 1 1
3|兰执导，莱|2|在|在|在|1 1 1 1

### D8701 2111年1121112 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|2|1|1|1|3 3 3 3
2|托弗·诺|年|1|1|2|3 3 3 3
3|兰执导，莱|1|1|1|2|3 3 3 3

### D8702 由利电影在日本电影电影，由电影电影， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|利|电影|在|1 1 1 1
2|托弗·诺|日本|电影|电影|，|1 1 1 1
3|兰执导，莱|由|电影|电影|，|1 1 1 1

### E8701 由1为电影《电影电影电影》1电影》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|1|为|电影|4 1 1 1
2|托弗·诺|《|电影|电影|电影|1 1 1 1
3|兰执导，莱|》|1|电影|》|1 1 1 1

### E8702 由␠110␠110␠导演1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美国导演克里斯|由|␠|1|1|1 1 1 1
2|托弗·诺|0|␠|1|1|1 1 1 1
3|兰执导，莱|0|␠|导演|1|1 1 1 1

## 128 train-s1291 

输入 2009年6月，貝爾接受膝蓋手術， 

原生 並於2010年1月，獲得骨 

原文 需要8星期時間康復，因而缺席所有季前

### A8701 並在，，，開始，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|在|，|，|2 2 2 2
2|10年1|，|開始|，|，|2 2 2 2
3|月，獲得骨|，|，|，|，|2 2 2 2

### A8702 並了，，貝了於，貝了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|了|，|，|1 1 1 1
2|10年1|貝|了|於|，|1 1 1 1
3|月，獲得骨|貝|了|，|，|1 1 1 1

### B8701 並時時，他時的，他時，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|時|時|，|1 1 1 1
2|10年1|他|時|的|，|1 1 1 1
3|月，獲得骨|他|時|，|，|1 1 1 1

### B8702 並他貝為在他在為他的進行的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|他|貝|為|3 3 3 3
2|10年1|在|他|在|為|3 3 3 3
3|月，獲得骨|他|的|進行|的|3 3 3 3

### C8701 並的將，貝的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|的|將|，|1 1 1 1
2|10年1|貝|的|，|，|1 1 1 1
3|月，獲得骨|，|的|，|，|1 1 1 1

### C8702 2並在的22在，22在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|2|並|在|的|1 1 1 1
2|10年1|2|2|在|，|1 1 1 1
3|月，獲得骨|2|2|在|的|1 1 1 1

### D8701 2年的一個月的的傷害。，貝 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|2|年|的|一個|3 3 3 3
2|10年1|月|的|的|傷|3 3 3 3
3|月，獲得骨|害|。|，|貝|3 3 3 3

### D8702 2膝，，22，，22，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|2|膝|，|，|1 1 1 1
2|10年1|2|2|，|，|1 1 1 1
3|月，獲得骨|2|2|，|，|1 1 1 1

### E8701 並且大🏼術了大運動。。大運動 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|且|大|🏼|1 1 1 1
2|10年1|術|了|大|運動|1 1 1 1
3|月，獲得骨|。|。|大|運動|1 1 1 1

### E8702 並後的，他，的，在␠，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並於20|並|後|的|，|1 1 1 1
2|10年1|他|，|的|，|1 1 1 1
3|月，獲得骨|在|␠|，|，|1 1 1 1

## 129 train-s3033 

输入 一文稱，2004年11月中旬，趙建銘的叔叔趙福來帶其女兒到華視，關說朱立熙讓趙福來的女兒在 

原生 華視看趙建銘的畫作，趙 

原文 華視新聞部工作；當時華視總經理

### A8701 華時2的拍上，，趙趙，趙 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|時|2|的|2 2 2 2
2|建銘的|拍|上|，|，|2 2 2 2
3|畫作，趙|趙|趙|，|趙|2 2 1 2

### A8702 華上，趙建，說說趙，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|上|，|趙|1 1 1 1
2|建銘的|建|，|說|說|1 1 1 1
3|畫作，趙|趙|，|，|，|1 1 1 1

### B8701 華時上上門，，，，趙時， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|時|上|上|1 1 1 1
2|建銘的|門|，|，|，|1 1 1 1
3|畫作，趙|，|趙|時|，|3 1 1 1

### B8702 華趙趙的女兒趙趙趙趙趙趙趙 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|趙|趙|的|3 3 3 3
2|建銘的|女兒|趙|趙|趙|3 3 3 3
3|畫作，趙|趙|趙|趙|趙|3 3 3 3

### C8701 華上上上，的上，趙的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|上|上|上|1 1 1 1
2|建銘的|，|的|上|，|1 1 1 1
3|畫作，趙|趙|的|，|，|1 1 1 1

### C8702 華上在的時上在的時上在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|上|在|的|1 1 1 1
2|建銘的|時|上|在|的|1 1 1 1
3|畫作，趙|時|上|在|的|1 1 1 1

### D8701 1的的華視視上華視的，趙 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|1|的|的|華|3 3 3 3
2|建銘的|視|視|上|華|3 3 3 3
3|畫作，趙|視|的|，|趙|3 3 3 3

### D8702 華上，，趙趙，，趙趙，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|上|，|，|1 1 1 1
2|建銘的|趙|趙|，|，|1 1 1 1
3|畫作，趙|趙|趙|，|，|1 1 1 1

### E8701 華上上之間的了大之間的的的互動 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|上|上|之間|1 1 1 1
2|建銘的|的|了|大|之間|1 1 1 1
3|畫作，趙|的|的|的|互動|1 1 1 1

### E8702 華里的上1，上12，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華視看趙|華|里|的|上|1 1 1 1
2|建銘的|1|，|上|1|1 1 1 1
3|畫作，趙|2|，|的|，|1 1 1 1

## 130 train-s3070 

输入 自7世紀起，阿拉伯帝國的疆域便開始擴大至伊比利亞半島， 

原生 並開始與東方國家進行對抗。在1 

原文 基督教國家為了重新征服這片土地，便開展長

### A8701 並在到的中，，的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|並|在|到|的|2 2 2 2
2|方國家進行對|中|，|，|的|2 2 2 2
3|抗。在1|，|，|，|，|2 2 2 2

### A8702 並了，的1了的的擴了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|並|了|，|的|1 1 1 1
2|方國家進行對|1|了|的|的|1 1 1 1
3|抗。在1|擴|了|，|，|1 1 1 1

### B8701 1時的的海，和，和的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|1|時|的|的|1 1 1 1
2|方國家進行對|海|，|和|，|1 1 1 1
3|抗。在1|和|的|的|的|1 1 1 1

### B8702 並在從為期的開始的11開始開始 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|並|在|從|為|3 3 3 3
2|方國家進行對|期|的|開始|的|3 3 3 3
3|抗。在1|1|1|開始|開始|3 3 3 3

### C8701 並並1，1的，，1的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|並|並|1|，|1 1 1 1
2|方國家進行對|1|的|，|，|1 1 1 1
3|抗。在1|1|的|，|，|1 1 1 1

### C8702 1而東的波東在的11在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|1|而|東|的|1 1 1 1
2|方國家進行對|波|東|在|的|1 1 1 1
3|抗。在1|1|1|在|的|1 1 1 1

### D8701 1年的東方的是阿拉伯3的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|1|年|的|東|3 3 3 3
2|方國家進行對|方|的|是|阿拉伯|3 3 3 3
3|抗。在1|3|的|的|的|3 3 3 3

### D8702 到約，，阿拉伯地，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|到|約|，|，|1 1 1 1
2|方國家進行對|阿拉伯|地|，|，|1 1 1 1
3|抗。在1|，|，|，|，|1 1 1 1

### E8701 並且且大戰的不斷大戰的不斷大之間 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|並且|且|大|戰|1 1 1 1
2|方國家進行對|的|不斷|大|戰|1 1 1 1
3|抗。在1|的|不斷|大|之間|1 1 1 1

### E8702 並␠的，成為␠的，␠the，的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|並開始與東|並|␠|的|，|3 1 1 1
2|方國家進行對|成為|␠|的|，|1 1 1 1
3|抗。在1|␠the|，|的|。|1 1 1 1

## 131 train-s3905 

输入 1982年12月17日，凱倫在巴克利中學的多功能教室 

原生 中，以一種全新的方式，向學生們講解 

原文 里為教子和同學們聖誕頌歌

### A8701 ，，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|，|，|，|，|2 2 2 2
2|全新的方式，向|，|在|，|，|2 2 2 2
3|學生們講解|，|，|，|，|2 2 2 2

### A8702 中上中，她了，，她了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|上|中|，|1 1 1 1
2|全新的方式，向|她|了|，|，|1 1 1 1
3|學生們講解|她|了|，|，|1 1 1 1

### B8701 中，，中學的，，以，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|，|，|中|1 1 1 1
2|全新的方式，向|學|的|，|，|1 1 1 1
3|學生們講解|以|，|，|，|1 1 1 1

### B8702 中的講了課一講了課他␠the了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|的|講|了|3 3 3 3
2|全新的方式，向|課|一|講|了|3 3 3 3
3|學生們講解|課|他|␠the|了|3 3 3 3

### C8701 ，了了，他的，，他的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|，|了|了|，|1 1 1 1
2|全新的方式，向|他|的|，|，|1 1 1 1
3|學生們講解|他|的|，|，|1 1 1 1

### C8702 中上在的課課在的1␠在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|上|在|的|1 1 1 1
2|全新的方式，向|課|課|在|的|1 1 1 1
3|學生們講解|1|␠|在|的|1 1 1 1

### D8701 中上␠the␠the␠class↵↵␠the␠class␠class␠in␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|上|␠the|␠the|3 3 3 3
2|全新的方式，向|␠class|↵|↵|␠the|3 3 3 3
3|學生們講解|␠class|␠class|␠in|␠the|3 3 3 3

### D8702 ，，，，，1，，，1，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|，|，|，|，|1 1 1 1
2|全新的方式，向|，|1|，|，|1 1 1 1
3|學生們講解|，|1|，|，|1 1 1 1

### E8701 中完成了大音樂作品樂大音樂作品。大音樂 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|完成了|大|音樂|1 1 1 1
2|全新的方式，向|作品|樂|大|音樂|1 1 1 1
3|學生們講解|作品|。|大|音樂|1 1 1 1

### E8702 中上了了第一課的，她。，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，以一種|中|上|了|了|1 1 1 1
2|全新的方式，向|第一|課|的|，|1 1 1 1
3|學生們講解|她|。|，|，|1 1 1 1

## 132 train-s2720 

输入 每枚紀念幣，重5.67公克、直徑24.3公分（0.9 

原生 公分）。↵紀念幣的面額為1 

原文 55英吋），均以美國國父兼

### A8701 公）），），，，（，，，（， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|）|），|），|2 1 1 1
2|紀念幣的|，|，|（|，|2 2 1 2
3|面額為1|，|，|（|，|2 2 1 1

### A8702 公）））。↵為，，，為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|）|）|）|1 1 1 1
2|紀念幣的|。↵|為|，|，|1 1 1 1
3|面額為1|，|為|，|，|1 1 1 1

### B8701 公）））。↵，，（，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|）|）|）|1 1 1 1
2|紀念幣的|。↵|，|，|（|1 1 1 1
3|面額為1|，|，|，|，|1 1 1 1

### B8702 公）厚）。↵↵為為紀為為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|）|厚|）|3 3 3 3
2|紀念幣的|。↵|↵|為|為|3 3 3 3
3|面額為1|紀|為|為|為|3 3 3 3

### C8701 公英寸），面的為，1的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|英寸|）|，|1 1 1 1
2|紀念幣的|面|的|為|，|1 1 1 1
3|面額為1|1|的|，|，|1 1 1 1

### C8702 3英寸））。↵，在的1下在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|3|英寸|）|）|1 1 1 1
2|紀念幣的|。↵|，|在|的|1 1 1 1
3|面額為1|1|下|在|的|1 1 1 1

### D8701 3）））、。↵（,191）1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|3|）|）|）、|3 3 3 3
2|紀念幣的|。↵|（|,|1|3 3 2 3
3|面額為1|9|1|）|1|3 3 2 3

### D8702 3）），以黃，在背面上，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|3|）|）|，|1 1 1 1
2|紀念幣的|以|黃|，|在|1 1 1 1
3|面額為1|背面|上|，|，|1 1 1 1

### E8701 公），），），）>為為為為為🏼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|），|），|），|4 1 1 1
2|紀念幣的|）|>|為|為|1 1 1 1
3|面額為1|為|為|為|🏼|1 1 1 1

### E8702 公）））9，的19，的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|公分）。↵|公|）|）|）|1 1 1 1
2|紀念幣的|9|，|的|1|1 1 1 1
3|面額為1|9|，|的|1|1 1 1 1

## 133 train-s1318 

输入 它們的刺向四方八面伸出，成對的或是三條一組，在 

原生 空中飛舞，像一串串的鷹 

原文 樹幹上以環狀排列，可以將凝結

### A8701 空中一的的上上上上上上上上 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|空中|一|的|的|2 2 2 2
2|像一串串|上|上|上|上|2 2 2 2
3|的鷹|上|上|上|上|2 2 2 2

### A8702 樹的的的枝上，下垂到的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|樹|的|的|的|1 1 1 1
2|像一串串|枝|上|，|下|1 1 1 1
3|的鷹|垂|到|的|，|1 1 1 1

### B8701 空中間上的交，，，，，間， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|空中|間|上|的|1 1 1 1
2|像一串串|交|，|，|，|1 1 1 1
3|的鷹|，|，|間|，|1 1 1 1

### B8702 一在這的，的這地，的這的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|一|在|這|的|3 3 3 3
2|像一串串|，|的|這|地|3 3 3 3
3|的鷹|，|的|這|的|3 3 3 3

### C8701 樹的上，下下，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|樹|的|上|，|1 1 1 1
2|像一串串|下|下|，|，|1 1 1 1
3|的鷹|，|的|，|，|1 1 1 1

### C8702 空中地的的，，在的，在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|空中|地|的|的|1 1 1 1
2|像一串串|，|，|在|的|1 1 1 1
3|的鷹|，|在|在|的|1 1 1 1

### D8701 樹的的一個個的的一個地方的的一個 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|樹|的|的|一個|3 3 3 3
2|像一串串|個|的|的|一個|3 3 3 3
3|的鷹|地方|的|的|一個|3 3 3 3

### D8702 地人的，或人，，地地，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|地|人|的|，|4 1 1 1
2|像一串串|或|人|，|，|1 1 1 1
3|的鷹|地|地|，|，|1 1 1 1

### E8701 空中下大之間的動大之間的動大之間 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|空中|下|大|之間|1 1 1 1
2|像一串串|的|動|大|之間|1 1 1 1
3|的鷹|的|動|大|之間|1 1 1 1

### E8702 空中的的的空，的，的的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|空中飛舞，|空中|的|的|的|1 1 1 1
2|像一串串|空|，|的|，|1 1 1 1
3|的鷹|的|的|的|，|1 1 1 1

## 134 train-s3065 

输入 在第三紀元3019年11月3日，薩魯曼與巧言·葛力馬 

原生 ·阿卜杜勒·哈米德·阿卜 

原文 爭執中，巧言用小刀割破薩

### A8701 （在，的）在））的在（的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|（|在|，|的|2 2 2 2
2|勒·哈米|）|在|）|）|2 2 2 2
3|德·阿卜|的|在|（|的|2 2 2 2

### A8702 爾在在的馬中會議的上了會議， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|爾|在|在|的|1 1 1 1
2|勒·哈米|馬|中|會議|的|1 1 1 1
3|德·阿卜|上|了|會議|，|1 1 1 1

### B8701 德·（（）））））的的（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|德|·|（|（|1 1 1 1
2|勒·哈米|）|）|）|）|1 1 1 1
3|德·阿卜|）|的|的|（|1 1 1 1

### B8702 ·k馬·哈（在·馬的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|·|k|馬|·|3 3 3 3
2|勒·哈米|哈|（|在|·|3 3 3 3
3|德·阿卜|馬|的|在|的|3 3 3 3

### C8701 德的（，1的），在的ah， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|德|的|（|，|1 1 1 1
2|勒·哈米|1|的|）|，|1 1 1 1
3|德·阿卜|在|的|ah|，|1 1 1 1

### C8702 ·␠····（····· 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|·|␠|·|·|1 1 1 1
2|勒·哈米|·|·|（|·|1 1 1 1
3|德·阿卜|·|·|·|·|1 1 1 1

### D8701 ·的的聖經的的聖經的的聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|·|的|的|聖|3 3 3 3
2|勒·哈米|經|的|的|聖|3 3 3 3
3|德·阿卜|經|的|的|聖|3 3 3 3

### D8702 ·人（在1）））在人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|·|人|（|在|1 1 1 1
2|勒·哈米|1|）|）|）|1 1 1 1
3|德·阿卜|在|人|，|，|1 1 1 1

### E8701 ·達結戰，了大戰。。大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|·|達|結|戰|1 1 1 1
2|勒·哈米|，|了|大|戰|1 1 1 1
3|德·阿卜|。|。|大|戰|1 1 1 1

### E8702 爾，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·阿卜杜|爾|，|，|，|1 1 1 1
2|勒·哈米|，|，|，|，|1 1 1 1
3|德·阿卜|，|，|，|，|1 1 1 1

## 135 train-s1828 

输入 《無雙OROCHI 2》的故事發生在無雙OROCHI蛇魔再臨故事結束的幾 

原生 年後，主角小龍在一次意外中，被 

原文 年，當無雙英傑們把遠呂

### A8701 年年年後，，，,，，,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|年|後|2 2 2 2
2|小龍在一次|，|，|，|,|2 2 2 2
3|意外中，被|，|，|,|，|2 2 2 2

### A8702 年年時代的後。。,,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|時代|的|1 1 1 1
2|小龍在一次|後|。|。|,|1 1 1 1
3|意外中，被|,|,|,|,|1 1 1 1

### B8701 年十年後後，，。,。，,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|十年|後|後|1 1 1 1
2|小龍在一次|，|，|。|,|1 1 1 1
3|意外中，被|。|，|,|,|1 1 1 1

### B8702 年年在的日本2在的後,在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|在|的|3 3 3 3
2|小龍在一次|日本|2|在|的|3 3 3 3
3|意外中，被|後|,|在|的|3 3 3 3

### C8701 年年年，玩家的大，是的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|年|，|1 1 1 1
2|小龍在一次|玩家|的|大|，|1 1 1 1
3|意外中，被|是|的|，|，|1 1 1 1

### C8702 年年年年年,在的2的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|年|年|1 1 1 1
2|小龍在一次|年|,|在|的|1 1 1 1
3|意外中，被|2|的|的|的|1 1 1 1

### D8701 年後的20年，世界已經被的舊 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|後|的|2|3 3 3 3
2|小龍在一次|0|年|，|世界|3 3 3 3
3|意外中，被|已經|被|的|舊|3 3 3 3

### D8702 年年年，而人，在這人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|年|，|1 1 1 1
2|小龍在一次|而|人|，|在|1 1 1 1
3|意外中，被|這|人|，|，|1 1 1 1

### E8701 年年年世界。。大之間的！大時代 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|年|世界|4 1 1 1
2|小龍在一次|。|。|大|之間|1 1 1 1
3|意外中，被|的|！|大|時代|1 1 1 1

### E8702 年年年年年,年，在,個的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|年後，主角|年|年|年|年|1 1 1 1
2|小龍在一次|年|,|年|，|1 1 1 1
3|意外中，被|在|,|個|的|1 1 1 1

## 136 train-s975 

输入 明納努小禮拜堂設在明納努公園西北端， 

原生 是當地最古老的教堂，建於1850 

原文 附近景點包括皮雅福斯花園和明

### A8701 是在是，一個建，的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|在|是|，|2 2 2 2
2|教堂，建於|一個|建|，|的|2 2 2 2
3|1850|，|，|，|，|2 2 2 2

### A8702 是在是，1的的的設，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|在|是|，|1 1 1 1
2|教堂，建於|1|的|的|的|1 1 1 1
3|1850|設|，|的|的|1 1 1 1

### B8701 是為是，一個個的的教堂個，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|為|是|，|1 1 1 1
2|教堂，建於|一個|個|的|的|1 1 1 1
3|1850|教堂|個|，|，|1 1 1 1

### B8702 是是是為在的為的，的為的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|是|是|為|3 3 3 3
2|教堂，建於|在|的|為|的|3 3 3 3
3|1850|，|的|為|的|3 3 3 3

### C8701 是是一座␠，是␠是，是是是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|是一座|␠|，|1 1 1 1
2|教堂，建於|是|␠|是|，|1 1 1 1
3|1850|是|是|是|，|1 1 1 1

### C8702 是是一座在的2的的的1的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|是一座|在|的|2 1 1 1
2|教堂，建於|2|的|的|的|1 1 1 1
3|1850|1|的|的|的|1 1 1 1

### D8701 1的的一個小的的聖堂的，聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|1|的|的|一個|3 3 3 3
2|教堂，建於|小|的|的|聖|3 3 3 3
3|1850|堂|的|，|聖|3 3 3 3

### D8702 是約，，，人，，人人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|約|，|，|1 1 1 1
2|教堂，建於|，|人|，|，|1 1 1 1
3|1850|人|人|，|，|1 1 1 1

### E8701 是ina大之間的的大區，。大橋 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|是|ina|大|之間|1 1 1 1
2|教堂，建於|的|的|大|區|1 1 1 1
3|1850|，|。|大|橋|1 1 1 1

### E8702 占地，的的，，的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是當地最古老的|占地|，|的|的|1 1 1 1
2|教堂，建於|，|，|的|，|1 1 1 1
3|1850|的|，|的|，|1 1 1 1

## 137 train-s3906 

输入 他們在1978年9月4日拉斯維加斯 

原生 舉行的第26屆世界大賽中， 

原文 米高梅大酒店的演出後停止了一切的巡

### A8701 的的的的的的，，，在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|的|的|的|2 2 2 2
2|26屆世界|的|的|，|，|2 2 2 2
3|大賽中，|，|在|，|，|2 2 2 2

### A8702 舉了酒店的開，，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|舉|了|酒店|的|1 1 1 1
2|26屆世界|開|，|，|，|1 1 1 1
3|大賽中，|，|了|，|，|1 1 1 1

### B8701 的的的的馬，的的的的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|的|的|的|1 1 1 1
2|26屆世界|馬|，|的|的|1 1 1 1
3|大賽中，|的|的|的|，|1 1 1 1

### B8702 的的拉斯了，在在了的的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|的|拉斯|了|3 3 3 3
2|26屆世界|，|在|在|了|3 3 3 3
3|大賽中，|的|的|在|的|3 3 3 3

### C8701 舉的的，是的代表，是的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|舉|的|的|，|1 1 1 1
2|26屆世界|是|的|代表|，|1 1 1 1
3|大賽中，|是|的|是|，|1 1 1 1

### C8702 的的在的「了在的1在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|的|在|的|1 1 1 1
2|26屆世界|「|了|在|的|1 1 1 1
3|大賽中，|1|在|在|的|1 1 1 1

### D8701 的的的一個1的的␠the␠的的␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|的|的|一個|2 3 3 3
2|26屆世界|1|的|的|␠the|3 3 3 3
3|大賽中，|␠|的|的|␠the|3 3 3 3

### D8702 的州赌场，以1，，11，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|州|赌场|，|1 1 1 1
2|26屆世界|以|1|，|，|1 1 1 1
3|大賽中，|1|1|，|，|1 1 1 1

### E8701 的exas大電影節場大電影節場上電影 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|的|exas|大|電影|1 1 1 1
2|26屆世界|節|場|大|電影|1 1 1 1
3|大賽中，|節|場|上|電影|1 1 1 1

### E8702 舉的的，當時，個是美國1個的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|舉行的第|舉|的|的|，|1 1 1 1
2|26屆世界|當時|，|個|是|1 1 1 1
3|大賽中，|美國|1|個|的|1 1 1 1

## 138 train-s1286 

输入 從2000年開始哥利茲市內 

原生 的居民開始使用一種新的電力系統，這使得 

原文 高等中學畢業的學生可以在當地參加飛行員

### A8701 的足球的的球，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|足球|的|的|2 2 2 2
2|一種新的電力|球|，|，|，|2 2 2 2
3|系統，這使得|，|，|，|，|2 2 1 1

### A8702 的的的已經開始了的已經有的這個的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|的|的|已經|1 1 1 1
2|一種新的電力|開始|了|的|已經|1 1 1 1
3|系統，這使得|有|的|這個|的|1 1 1 1

### B8701 的的的的的的，的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|的|的|的|1 1 1 1
2|一種新的電力|的|的|，|的|1 1 1 1
3|系統，這使得|的|的|的|的|1 1 1 1

### B8702 的的有的有的有的有的有的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|的|有|的|3 3 3 3
2|一種新的電力|有|的|有|的|3 3 3 3
3|系統，這使得|有|的|有|的|3 3 3 3

### C8701 的的大，到的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|的|大|，|1 1 1 1
2|一種新的電力|到|的|，|，|1 1 1 1
3|系統，這使得|，|的|，|，|1 1 1 1

### C8702 的有有的有車在的有有有的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|有|有|的|1 1 1 1
2|一種新的電力|有|車|在|的|1 1 1 1
3|系統，這使得|有|有|有|的|1 1 1 1

### D8701 的的的開始開始的的開始開始開始的開始 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|的|的|開始|3 3 3 3
2|一種新的電力|開始|的|的|開始|3 3 3 3
3|系統，這使得|開始|開始|的|開始|3 3 3 3

### D8702 的人，，，人，，，人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|人|，|，|1 1 1 1
2|一種新的電力|，|人|，|，|1 1 1 1
3|系統，這使得|，|人|，|，|1 1 1 1

### E8701 的為大聯事家大運動會出大運動 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|為|大|聯|1 1 1 1
2|一種新的電力|事|家|大|運動|1 1 1 1
3|系統，這使得|會|出|大|運動|1 1 1 1

### E8702 的的個的數有的的的有的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的居民開始使用|的|的|個|的|1 1 1 1
2|一種新的電力|數|有|的|的|1 1 1 1
3|系統，這使得|的|有|的|，|1 1 1 1

## 139 train-s3015 

输入 公司自行設計的第一台發動機為R1，也是 

原生 第一台發動機，它由一個大氣室 

原文 全美國第一台成功的高動力星形發動

### A8701 第一在的第一台發發發動機，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|在|的|第一|2 2 2 2
2|機，它由|台|發|發|發|2 2 2 2
3|一個大氣室|動|機|，|，|2 1 2 2

### A8702 第一了設計發動的的的車。，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|了|設計|發|1 1 1 1
2|機，它由|動|的|的|的|1 1 1 1
3|一個大氣室|車|。|，|，|1 1 1 1

### B8701 第一時第一的發，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|時|第一|的|1 1 1 1
2|機，它由|發|，|，|，|1 1 1 1
3|一個大氣室|，|，|的|，|1 1 1 1

### B8702 第一第一為為R的發發動發發發 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|第一|為|為|3 3 3 3
2|機，它由|R|的|發|發|3 3 3 3
3|一個大氣室|動|發|發|發|3 3 3 3

### C8701 第一的公司，它的公司，是的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|的|公司|，|1 1 1 1
2|機，它由|它|的|公司|，|1 1 1 1
3|一個大氣室|是|的|，|，|1 1 1 1

### C8702 第一1在的1的在的發。在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|1|在|的|1 1 1 1
2|機，它由|1|的|在|的|1 1 1 1
3|一個大氣室|發|。|在|，|1 1 1 1

### D8701 1的的的發的的發動的是1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|1|的|的|的|3 3 3 3
2|機，它由|發|的|的|發|3 3 3 3
3|一個大氣室|動|的|是|1|3 3 3 3

### D8702 第一1，，在發，，，發，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|1|，|，|1 1 1 1
2|機，它由|在|發|，|，|1 1 1 1
3|一個大氣室|，|發|，|，|1 1 1 1

### E8701 第一為大發動車。車身說大車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|為|大|發|1 1 1 1
2|機，它由|動|車|。|車|1 1 1 1
3|一個大氣室|身|說|大|車|1 1 1 1

### E8702 第一第一的的發發發。發，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|第一台發動|第一|第一|的|的|1 1 1 1
2|機，它由|發|發|發|。|1 1 1 1
3|一個大氣室|發|，|的|，|1 1 1 1

## 140 train-s2748 

输入 歷任團長中，1951年-1955年駐任的團長蔡 

原生 倫是誰？↵A.␠蔡倫↵B 

原文 斯任期最久，長達4年，爾後

### A8701 其文，，1在，，1在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|其|文|，|，|2 2 2 2
2|A.␠�|1|在|，|，|2 2 2 2
3|�倫↵B|1|在|，|，|2 2 2 2

### A8702 倫是，是____↵↵↵A↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|倫|是|，|是|1 1 1 1
2|A.␠�|____|↵|↵|↵|1 1 1 1
3|�倫↵B|A|↵↵|↵↵|↵↵|1 1 1 1

### B8701 倫，，，，，團，，，團， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|倫|，|，|，|1 1 1 1
2|A.␠�|，|，|團|，|1 1 1 1
3|�倫↵B|，|，|團|，|1 1 1 1

### B8702 中是為為中國的中國的軍中國中國為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|中|是|為|為|3 3 3 3
2|A.␠�|中國|的|中國|的|3 3 3 3
3|�倫↵B|軍|中國|中國|為|3 3 3 3

### C8701 其是是，1是是，1是是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|其|是|是|，|1 1 1 1
2|A.␠�|1|是|是|，|1 1 1 1
3|�倫↵B|1|是|是|，|1 1 1 1

### C8702 明為在是時時的的中為在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|明|為|在|是|1 1 1 1
2|A.␠�|時|時|的|的|1 1 1 1
3|�倫↵B|中|為|在|，|1 1 1 1

### D8701 其是是在1年的中國人民的的中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|其|是|是|在|3 3 3 3
2|A.␠�|1|年|的|中國|3 3 3 3
3|�倫↵B|人民|的|的|中國|3 3 3 3

### D8702 其，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|其|，|，|，|1 1 1 1
2|A.␠�|，|，|，|，|1 1 1 1
3|�倫↵B|，|，|，|，|1 1 1 1

### E8701 大陳是為何中國大主義的？↵↵大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|大|陳|是|為|1 1 1 1
2|A.␠�|何|中國|大|主義|1 1 1 1
3|�倫↵B|的|？↵↵|大|戰|1 1 1 1

### E8702 倫，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|倫是誰？↵|倫|，|，|，|1 1 1 1
2|A.␠�|，|，|，|，|1 1 1 1
3|�倫↵B|，|，|，|，|1 1 1 1

## 141 train-s1287 

输入 總面積12.90平方公里，總人口875人，其中男性420人，女性 

原生 455人，其中，農村人口42 

原文 455人（2011年12

### A8701 45人人，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|5|人|人|1 1 1 2
2|，其中，農|，|，|，|，|2 2 2 2
3|村人口42|，|，|，|，|2 2 2 2

### A8702 4人，，平均是是是男性_的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|人|，|，|1 1 1 1
2|，其中，農|平均|是|是|是|1 1 1 1
3|村人口42|男性|_|的|，|1 1 1 1

### B8701 454：在個比例，其中個為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|5|4|：|1 1 1 1
2|，其中，農|在|個|比例|，|3 1 1 1
3|村人口42|其中|個|為|，|3 1 1 1

### B8702 45總人，總是的，總是為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|5|總|人|3 3 3 3
2|，其中，農|，|總|是|的|3 3 3 3
3|村人口42|，|總|是|為|3 3 3 3

### C8701 4人1，1的1，是的1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|人|1|，|1 1 1 1
2|，其中，農|1|的|1|，|1 1 1 1
3|村人口42|是|的|1|，|1 1 1 1

### C8702 4411人人，，2，在是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|4|1|1|1 1 1 1
2|，其中，農|人|人|，|，|1 1 1 1
3|村人口42|2|，|在|是|1 1 1 1

### D8701 4511人的1總0的是1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|5|1|1|3 3 3 3
2|，其中，農|人|的|1|總|3 3 3 3
3|村人口42|0|的|是|1|3 3 3 3

### D8702 4人44人人，，2人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|人|4|4|1 1 1 1
2|，其中，農|人|人|，|，|1 1 1 1
3|村人口42|2|人|，|，|1 1 1 1

### E8701 4␠人人口的換大比例。換大變 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|␠|人|人口|1 1 1 1
2|，其中，農|的|換|大|比例|1 1 1 1
3|村人口42|。|換|大|變|1 1 1 1

### E8702 42人1人，，，，，個， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|455人|4|2|人|1|3 1 1 1
2|，其中，農|人|，|，|，|1 1 1 1
3|村人口42|，|，|個|，|1 1 1 1

## 142 train-s3559 

输入 鄭周敏生於中國福建省，5歲時隨家人移民菲律賓， 

原生 1998年在菲律賓出生，20 

原文 居住在呂宋島北甘馬粦省

### A8701 1在在於1時大學，1在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|在|在|於|2 2 2 2
2|年在菲律賓|1|時|大學|，|2 2 2 2
3|出生，20|1|在|，|，|2 2 2 2

### A8702 1了於，1，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|了|於|，|1 1 1 1
2|年在菲律賓|1|，|，|，|1 1 1 1
3|出生，20|1|，|，|，|1 1 1 1

### B8701 1年時，因被於為人的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|年|時|，|1 1 1 1
2|年在菲律賓|因|被|於|為|1 1 1 1
3|出生，20|人|的|的|的|1 1 1 1

### B8702 自在在於在的在為在在在為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|自|在|在|於|3 3 3 3
2|年在菲律賓|在|的|在|為|3 3 3 3
3|出生，20|在|在|在|為|3 3 3 3

### C8701 1後為，1後為，1是一名為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|後|為|，|1 1 1 1
2|年在菲律賓|1|後|為|，|1 1 1 1
3|出生，20|1|是一名|為|，|1 1 1 1

### C8702 1後在於2的的的學校家家的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|後|在|於|1 1 1 1
2|年在菲律賓|2|的|的|的|1 1 1 1
3|出生，20|學校|家|家|的|1 1 1 1

### D8701 1年的菲律賓的的父母於生，她 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|年|的|菲律|3 3 3 3
2|年在菲律賓|賓|的|的|父母|3 3 3 3
3|出生，20|於|生|，|她|3 3 3 3

### D8702 1人，19，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|人|，|1|1 1 1 1
2|年在菲律賓|9|，|，|，|1 1 1 1
3|出生，20|1|，|，|，|1 1 1 1

### E8701 1於大大學畢業學大大學，職大大學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|於|大|大學|1 1 1 1
2|年在菲律賓|畢業|學|大|大學|1 1 1 1
3|出生，20|，|職|大|大學|1 1 1 1

### E8702 1後年，她在年，獲的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1998|1|後|年|，|1 1 1 1
2|年在菲律賓|她|在|年|，|1 1 1 1
3|出生，20|獲|的|，|，|1 1 1 1

## 143 train-s3897 

输入 幾內亞於1959年10月4日同中華人民共和國建交 

原生 ，並於1960年1月1日 

原文 ，是撒哈拉以南非洲國家第一個同

### A8701 ，後，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|後|，|，|2 2 2 2
2|960年|，|在|，|，|2 2 2 2
3|1月1日|，|，|，|，|2 2 2 2

### A8702 ，，，，，，於，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|，|1 1 1 1
2|960年|，|，|於|，|1 1 1 1
3|1月1日|，|，|，|，|1 1 1 1

### B8701 ，，，:1，，，，，於， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|:|1 1 1 1
2|960年|1|，|，|，|1 1 1 1
3|1月1日|，|，|於|，|1 1 1 1

### B8702 ，11為中國中國中國為中中國中國中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|1|1|為|3 3 3 3
2|960年|中國|中國|中國|為|3 3 3 3
3|1月1日|中|中國|中國|中國|3 3 3 3

### C8701 ，，,，，的,，，的,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|,|，|1 1 1 1
2|960年|，|的|,|，|1 1 1 1
3|1月1日|，|的|,|，|1 1 1 1

### C8702 ，，在的1下（的11在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|在|的|1 1 1 1
2|960年|1|下|（|的|1 1 1 1
3|1月1日|1|1|在|的|1 1 1 1

### D8701 ,年是19年是11月是1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|,|年|是|1|3 3 3 3
2|960年|9|年|是|1|3 3 3 3
3|1月1日|1|月|是|1|3 3 3 3

### D8702 ，，，，，國，，，國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|，|1 1 1 1
2|960年|，|國|，|，|1 1 1 1
3|1月1日|，|國|，|，|1 1 1 1

### E8701 ，。大關係緊關大關係緊關大關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|。|大|關係|1 1 1 1
2|960年|緊|關|大|關係|1 1 1 1
3|1月1日|緊|關|大|關係|1 1 1 1

### E8702 ，,後，中國與同，於,同， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|,|後|，|1 1 1 1
2|960年|中國|與|同|，|1 1 1 1
3|1月1日|於|,|同|，|1 1 1 1

## 144 train-s3534 

输入 戰爭中，新四軍蘇北支隊也以邳 

原生 州、沛州、徐州、淮阴、泗水 

原文 縣北部與山東南部微山湖一帶為

### A8701 州、為的，，，，，在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|、|為|的|2 2 2 2
2|、徐州、淮|，|，|，|，|2 2 2 2
3|阴、泗水|，|在|，|，|2 2 2 2

### A8702 州為為的戰戰，，擊了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|為|為|的|1 1 1 1
2|、徐州、淮|戰|戰|，|，|1 1 1 1
3|阴、泗水|擊|了|，|，|1 1 1 1

### B8701 州、為為主，軍，軍為軍， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|、|為|為|1 1 1 1
2|、徐州、淮|主|，|軍|，|1 1 1 1
3|阴、泗水|軍|為|軍|，|1 1 1 1

### B8702 州徐州為為主在在了，的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|徐州|為|為|3 3 3 3
2|、徐州、淮|主|在|在|了|3 3 3 3
3|阴、泗水|，|的|在|的|3 3 3 3

### C8701 州的為，擊的了，並的␠， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|的|為|，|1 1 1 1
2|、徐州、淮|擊|的|了|，|1 1 1 1
3|阴、泗水|並|的|␠|，|1 1 1 1

### C8702 州␠為為主␠的的，，在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|␠|為|為|1 1 1 1
2|、徐州、淮|主|␠|的|的|1 1 1 1
3|阴、泗水|，|，|在|的|1 1 1 1

### D8701 州的的戰事為，蘇北的的新 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|的|的|戰|3 3 3 3
2|、徐州、淮|事|為|，|蘇|3 3 3 3
3|阴、泗水|北|的|的|新|3 3 3 3

### D8702 州、為，擊戰，，擊，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|、|為|，|1 1 1 1
2|、徐州、淮|擊|戰|，|，|1 1 1 1
3|阴、泗水|擊|，|，|，|1 1 1 1

### E8701 州為大戰場點大戰。。大軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|為|大|戰|1 1 1 1
2|、徐州、淮|場|點|大|戰|4 1 1 1
3|阴、泗水|。|。|大|軍|1 1 1 1

### E8702 州␠的，擊為為，擊␠，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|州、沛州|州|␠|的|，|1 1 1 1
2|、徐州、淮|擊|為|為|，|1 1 1 1
3|阴、泗水|擊|␠|，|，|1 1 1 1

## 145 train-s3713 

输入 當時在電視里播出的由梁贊諾夫導演的 

原生 《大衛》系列電影，是中國大陸的經 

原文 電影《命運的捉弄》正描述了此

### A8701 《《，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|《|，|，|2 2 2 2
2|系列電影，是|，|在|，|，|2 2 2 2
3|中國大陸的經|，|，|，|，|2 2 2 2

### A8702 《系列電影的》》》》》了，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|系列|電影|的|1 1 1 1
2|系列電影，是|》|》|》|》|1 1 1 1
3|中國大陸的經|》|了|，|,|1 1 1 1

### B8701 《個電影，》》》》》在，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|個|電影|，|1 1 1 1
2|系列電影，是|》|》|》|》|1 1 1 1
3|中國大陸的經|》|在|，|,|1 1 1 1

### B8702 《《這的》》是》的《《的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|《|這|的|3 3 3 3
2|系列電影，是|》|》|是|》|3 3 3 3
3|中國大陸的經|的|《|《|的|3 3 3 3

### C8701 《的電影，是的是，是的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|的|電影|，|1 1 1 1
2|系列電影，是|是|的|是|，|1 1 1 1
3|中國大陸的經|是|的|是|，|1 1 1 1

### C8702 《《在電影中》》》在在在在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|《|在|電影|1 1 1 1
2|系列電影，是|中|》|》|》|1 1 1 1
3|中國大陸的經|在|在|在|在|1 1 1 1

### D8701 《集的電影》》》》》的␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|集|的|電影|3 3 3 3
2|系列電影，是|》|》|》|》|3 3 3 3
3|中國大陸的經|》|的|␠the|␠the|3 3 3 3

### D8702 《人，，是人，，》一部，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|人|，|，|1 1 1 1
2|系列電影，是|是|人|，|，|1 1 1 1
3|中國大陸的經|》|一部|，|，|1 1 1 1

### E8701 《》大電影，將大電影的！大電影 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|》|大|電影|1 1 1 1
2|系列電影，是|，|將|大|電影|1 1 1 1
3|中國大陸的經|的|！|大|電影|1 1 1 1

### E8702 《␠個《》》》》》␠的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|《大衛》|《|␠|個|《|1 1 1 1
2|系列電影，是|》|》|》|》|1 1 1 1
3|中國大陸的經|》|␠|的|，|1 1 1 1

## 146 train-s3543 

输入 咸康四年（338年），郗鑒升任太尉，征西將軍庾亮想罷黜王導，並尋求郗鑒 

原生 的幫助。郗鑒說：“王導是我的 

原文 的支持，但郗鑒表示反對；庾亮

### A8701 的助的，郗，，，，在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|助|的|，|2 1 2 2
2|鑒說：“|郗|，|，|，|2 2 2 2
3|王導是我的|，|在|，|，|2 2 2 2

### A8702 的之的之助，，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|之|的|之|1 1 1 1
2|鑒說：“|助|，|，|，|1 1 1 1
3|王導是我的|，|了|，|，|1 1 1 1

### B8701 的的的，郗，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|的|的|，|1 1 1 1
2|鑒說：“|郗|，|，|，|1 1 1 1
3|王導是我的|，|，|，|，|1 1 1 1

### B8702 的的郗的回，郗為其的與為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|的|郗|的|3 3 3 3
2|鑒說：“|回|，|郗|為|3 3 3 3
3|王導是我的|其|的|與|為|3 3 3 3

### C8701 的的，，郗的了，庾的了， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|的|，|，|1 1 1 1
2|鑒說：“|郗|的|了|，|1 1 1 1
3|王導是我的|庾|的|了|，|1 1 1 1

### C8702 的的支持的的，，，的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|的支持|的|的|1 1 1 1
2|鑒說：“|，|，|，|的|1 1 1 1
3|王導是我的|，|，|，|，|1 1 1 1

### D8701 的的的的意見，，。王年↵↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|的|的|的|3 3 3 3
2|鑒說：“|意見|，|，|。|3 3 3 3
3|王導是我的|王|年|↵↵|␠the|3 3 3 3

### D8702 的力，，郗郗，，以力，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|力|，|，|1 1 1 1
2|鑒說：“|郗|郗|，|，|1 1 1 1
3|王導是我的|以|力|，|，|1 1 1 1

### E8701 的助大意見。文�思想大出大思想 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|助|大|意見|1 1 1 1
2|鑒說：“|。|文|�|思想|4 1 1 1
3|王導是我的|大|出|大|思想|1 1 1 1

### E8702 的，，，以，，，，，，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的幫助。郗|的|，|，|，|1 1 1 1
2|鑒說：“|以|，|，|，|1 1 1 1
3|王導是我的|，|，|，|。|1 1 1 1

## 147 train-s3049 

输入 實際上這是為抵抗燃燒軍團的進攻 

原生 而發動的。在1942年， 

原文 做準備，但是麥迪文此時並沒有說明。

### A8701 而準備的的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|準備|的|的|2 2 2 2
2|。在19|，|，|，|，|2 2 2 2
3|42年，|，|，|，|，|2 2 2 2

### A8702 而了的的這是是在為的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|了|的|的|1 1 1 1
2|。在19|這|是|是|在|1 1 1 1
3|42年，|為|的|的|的|1 1 1 1

### B8701 而的的␠這␠␠↵↵的的的↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|的|的|␠|1 1 1 1
2|。在19|這|␠|␠|↵↵|1 1 1 1
3|42年，|的|的|的|↵↵|1 1 1 1

### B8702 ，的在了，的的的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|，|的|在|了|3 3 3 3
2|。在19|，|的|的|的|3 3 3 3
3|42年，|的|的|的|的|3 3 3 3

### C8701 而而了，它的是，是的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|而|了|，|1 1 1 1
2|。在19|它|的|是|，|1 1 1 1
3|42年，|是|的|是|，|1 1 1 1

### C8702 而而而的，。在的，下在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|而|而|的|1 1 1 1
2|。在19|，|。|在|的|1 1 1 1
3|42年，|，|下|在|的|1 1 1 1

### D8701 而的的一個行動的，。1的的␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|的|的|一個|3 3 3 3
2|。在19|行動|的|，|。|3 3 3 3
3|42年，|1|的|的|␠the|3 3 3 3

### D8702 ，。軍，。。軍在1軍軍， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|，|。|軍|，|1 1 1 1
2|。在19|。|。|軍|在|1 1 1 1
3|42年，|1|軍|軍|，|1 1 1 1

### E8701 而而而軍的的大戰。。大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|而|而|軍|1 1 1 1
2|。在19|的|的|大|戰|1 1 1 1
3|42年，|。|。|大|戰|1 1 1 1

### E8702 而而而了的的的。。↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|而發動的|而|而|而|了|1 1 1 1
2|。在19|的|的|的|。|1 1 1 1
3|42年，|。|↵↵|↵↵|↵↵|1 1 1 1

## 148 train-s3034 

输入 2013年9月11日，馬薩在自己的推 

原生 特上發文稱：“我現在在馬薩爾 

原文 特宣布2014年自己將不再為法

### A8701 特上上上了一了，，馬馬，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|上|2 2 2 2
2|稱：“我現在|了一|了|，|，|2 2 1 1
3|在馬薩爾|馬|馬|，|，|2 2 1 1

### A8702 特上上頁發了，的帖子，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|頁|1 1 1 1
2|稱：“我現在|發|了|，|的|1 1 1 1
3|在馬薩爾|帖子|，|，|，|1 1 1 1

### B8701 特上上上了一，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|上|1 1 1 1
2|稱：“我現在|了一|，|，|，|1 1 1 1
3|在馬薩爾|，|，|的|，|1 1 1 1

### B8702 特上上上，的寫了：“““了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|上|3 3 3 3
2|稱：“我現在|，|的|寫|了|3 3 3 3
3|在馬薩爾|：“|“|“|了|3 3 3 3

### C8701 特上上，表示了了，他的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|，|1 1 1 1
2|稱：“我現在|表示|了|了|，|1 1 1 1
3|在馬薩爾|他|的|是|，|1 1 1 1

### C8702 特上上博客上發在了“他在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|博客|1 1 1 1
2|稱：“我現在|上|發|在|了|1 1 1 1
3|在馬薩爾|“|他|在|的|1 1 1 1

### D8701 特上上上了一的的␠the␠1,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|上|3 3 3 3
2|稱：“我現在|了一|的|的|␠the|3 3 3 3
3|在馬薩爾|␠|1|,|␠the|3 3 3 3

### D8702 特上上上了一，，，馬他，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|上|1 1 1 1
2|稱：“我現在|了一|，|，|，|1 1 1 1
3|在馬薩爾|馬|他|，|，|1 1 1 1

### E8701 特上上網站上說發表觀點␠�大觀 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|網站|1 1 1 1
2|稱：“我現在|上|說|發表|觀|1 1 1 1
3|在馬薩爾|點|␠�|大|觀|1 1 1 1

### E8702 特上上上了一，，，，在的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|特上發文|特|上|上|上|1 1 1 1
2|稱：“我現在|了一|，|，|，|1 1 1 1
3|在馬薩爾|，|在|的|，|1 1 1 1

## 149 train-s1312 

输入 另一方面，日軍要徵召文英任教的學校的學生，文英為救學生而 

原生 死，是因為他認為，如果他不教， 

原文 與池田交涉，卻被眾人認為她是

### A8701 被，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|被|，|，|，|2 2 2 2
2|他認為，如果|，|，|，|，|2 2 2 2
3|他不教，|，|，|，|，|2 2 2 2

### A8702 死了，，這了，說日了是的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|了|，|，|1 1 1 1
2|他認為，如果|這|了|，|說|1 1 1 1
3|他不教，|日|了|是|的|1 1 1 1

### B8701 死時，，日日軍的的的軍， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|時|，|，|1 1 1 1
2|他認為，如果|日|日|軍|的|1 1 1 1
3|他不教，|的|的|軍|，|1 1 1 1

### B8702 自在在為日的為的教他為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|自|在|在|為|3 3 3 3
2|他認為，如果|日|的|為|的|3 3 3 3
3|他不教，|教|他|為|為|3 3 3 3

### C8701 死於了，這的了，日的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|於|了|，|1 1 1 1
2|他認為，如果|這|的|了|，|1 1 1 1
3|他不教，|日|的|是|，|1 1 1 1

### C8702 死在在的，，在的，，在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|在|在|的|1 1 1 1
2|他認為，如果|，|，|在|的|1 1 1 1
3|他不教，|，|，|在|的|1 1 1 1

### D8701 死的的日本軍的的日本軍的的日本 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|的|的|日本|3 3 3 3
2|他認為，如果|軍|的|的|日本|3 3 3 3
3|他不教，|軍|的|的|日本|3 3 3 3

### D8702 死，，，，文，，，文，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|，|，|，|1 1 1 1
2|他認為，如果|，|文|，|，|1 1 1 1
3|他不教，|，|文|，|，|1 1 1 1

### E8701 死urn大戰。軍大戰的年大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|urn|大|戰|1 1 1 1
2|他認為，如果|。|軍|大|戰|1 1 1 1
3|他不教，|的|年|大|戰|1 1 1 1

### E8702 死於，，日本將的，日本將的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|死，是因為|死|於|，|，|1 1 1 1
2|他認為，如果|日本|將|的|，|1 1 1 1
3|他不教，|日本|將|的|，|1 1 1 1

## 150 train-s3689 

输入 教育學院成立於1981年4月，原名為佛山地區教師進修 

原生 班，1998年12月，佛山 

原文 學院，1984年經教育部審批備

### A8701 所院，，1於，，，改，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|所|院|，|，|2 2 2 2
2|98年1|1|於|，|，|2 2 2 2
3|2月，佛山|，|改|，|，|2 2 2 2

### A8702 班，，學會為為於佛山，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|班|，|，|學|1 1 1 1
2|98年1|會|為|為|於|1 1 1 1
3|2月，佛山|佛山|，|，|，|1 1 1 1

### B8701 會院，，1年於為佛山，級， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|會|院|，|，|1 1 1 1
2|98年1|1|年|於|為|1 1 1 1
3|2月，佛山|佛山|，|級|，|1 1 1 1

### B8702 會研1學院，1是為佛山1佛山為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|會|研|1|學院|3 3 3 3
2|98年1|，|1|是|為|3 3 3 3
3|2月，佛山|佛山|1|佛山|為|3 3 3 3

### C8701 班院，，1前身，，1是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|班|院|，|，|1 1 1 1
2|98年1|1|前身|，|，|1 1 1 1
3|2月，佛山|1|是|，|，|1 1 1 1

### C8702 所研及教育學學研究，11在是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|所|研|及|教育|1 1 1 1
2|98年1|學|學|研究|，|1 1 1 1
3|2月，佛山|1|1|在|是|1 1 1 1

### D8701 所所，學會於110年成立成立 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|所|所|，|學|3 3 3 3
2|98年1|會|於|1|1|3 3 3 3
3|2月，佛山|0|年|成立|成立|3 3 3 3

### D8702 所學，，11，，1教師，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|所|學|，|，|1 1 1 1
2|98年1|1|1|，|，|1 1 1 1
3|2月，佛山|1|教師|，|，|1 1 1 1

### E8701 所士教育學院，前身為大學教師師大學院 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|所|士|教育|學院|1 1 1 1
2|98年1|，|前身|為|大學|1 1 1 1
3|2月，佛山|教師|師|大|學院|1 1 1 1

### E8702 會學校，，11年，學校改制，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|班，19|會|學校|，|，|1 1 1 1
2|98年1|1|1|年|，|1 1 1 1
3|2月，佛山|學校|改制|，|，|1 1 1 1

## 151 train-s3059 

输入 另外值得一提的是，舊萬宜大廈的奧的斯扶手電梯是香港最後一部的手動式扶手電梯 

原生 ，也是香港唯一一部。扶手電梯的設計 

原文 ，在九十年代重建前，大廈更曾

### A8701 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|，|，|2 2 2 2
2|一部。扶手|，|，|，|，|2 2 2 2
3|電梯的設計|，|，|，|，|2 2 2 2

### A8702 ，，，，，了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|，|，|1 1 1 1
2|一部。扶手|，|了|，|，|1 1 1 1
3|電梯的設計|，|了|，|，|1 1 1 1

### B8701 ，，，，，，，，，，業， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|，|，|1 1 1 1
2|一部。扶手|，|，|，|，|1 1 1 1
3|電梯的設計|，|，|業|，|1 1 1 1

### B8702 ，，是為在香港香港的居民的香港的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|是|為|3 3 3 3
2|一部。扶手|在|香港|香港|的|3 3 3 3
3|電梯的設計|居民|的|香港|的|3 3 3 3

### C8701 ，，，，，的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|，|，|1 1 1 1
2|一部。扶手|，|的|，|，|1 1 1 1
3|電梯的設計|，|的|，|，|1 1 1 1

### C8702 ，，是的，舊在電梯的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|是|的|1 1 1 1
2|一部。扶手|，|舊|在|電|1 1 1 1
3|電梯的設計|梯|的|的|的|1 1 1 1

### D8701 ，，，20年的12年的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|，|2|3 3 3 3
2|一部。扶手|0|年|的|1|3 3 3 3
3|電梯的設計|2|年|的|1|3 3 3 3

### D8702 ，，梯，，歷史，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|梯|，|1 1 1 1
2|一部。扶手|，|歷史|，|，|1 1 1 1
3|電梯的設計|，|，|，|，|1 1 1 1

### E8701 ，，大電梯樓扶扶手！大扶 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|大|電|1 1 1 1
2|一部。扶手|梯|樓|扶|扶|1 1 1 1
3|電梯的設計|手|！|大|扶|1 1 1 1

### E8702 ，，，，，，的，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，也是香港唯一|，|，|，|，|1 1 1 1
2|一部。扶手|，|，|的|，|1 1 1 1
3|電梯的設計|，|，|的|，|1 1 1 1

## 152 train-s3061 

输入 而在之後1996年舉行的首次總統直選 

原生 中，選民投票率只有1.5%，比 

原文 ，李登輝獲得581萬票（5

### A8701 中，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|，|，|，|2 2 2 2
2|投票率只有1|，|，|，|，|2 2 2 2
3|.5%，比|，|，|，|，|2 2 2 2

### A8702 中,，選舉了選選舉為為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|,|，|選|1 1 1 1
2|投票率只有1|舉|了|選|選|1 1 1 1
3|.5%，比|舉|為|為|為|1 1 1 1

### B8701 中，，,，,,,,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|，|，|,|1 1 1 1
2|投票率只有1|，|,|,|,|1 1 1 1
3|.5%，比|,|,|,|,|1 1 1 1

### B8702 中選␠the選在選␠the為選選選為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|選|␠the|選|3 3 3 3
2|投票率只有1|在|選|␠the|為|3 3 3 3
3|.5%，比|選|選|選|為|3 3 3 3

### C8701 中中,，選的選，選的選， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|中|,|，|1 1 1 1
2|投票率只有1|選|的|選|，|1 1 1 1
3|.5%，比|選|的|選|，|1 1 1 1

### C8702 中選選選出，在的2年在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|選|選|選|1 1 1 1
2|投票率只有1|出|，|在|的|1 1 1 1
3|.5%，比|2|年|在|的|1 1 1 1

### D8701 中年,␠theo是␠␠theoo␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|年|,|␠the|3 3 3 3
2|投票率只有1|o|是|␠|␠the|3 3 3 3
3|.5%，比|o|o|␠the|␠the|3 3 3 3

### D8702 中，，，，選，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|，|，|，|1 1 1 1
2|投票率只有1|，|選|，|，|1 1 1 1
3|.5%，比|，|，|，|，|1 1 1 1

### E8701 中選大黨員選大黨員選大黨 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|選|大|黨|1 1 1 1
2|投票率只有1|員|選|大|黨|1 1 1 1
3|.5%，比|員|選|大|黨|1 1 1 1

### E8702 中之後次，選␠選，選␠選， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中，選民|中|之後|次|，|1 1 1 1
2|投票率只有1|選|␠|選|，|1 1 1 1
3|.5%，比|選|␠|選|，|1 1 1 1

## 153 train-s3553 

输入 蒙古人種貝加爾型特色：面部極闊，輪廓不明顯， 

原生 頭髮稀疏，體格健壯，體溫 

原文 低額短頭，少鬚，極矮（

### A8701 頭有形，頭有，，頭有，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|有|形|，|2 2 2 2
2|，體格健|頭|有|，|，|2 2 2 2
3|壯，體溫|頭|有|，|，|2 2 2 2

### A8702 頭眼是，頭，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|眼|是|，|1 1 1 1
2|，體格健|頭|，|，|，|1 1 1 1
3|壯，體溫|，|，|，|，|1 1 1 1

### B8701 頭眼不，體眼不，鼻眼不， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|眼|不|，|1 1 1 1
2|，體格健|體|眼|不|，|1 1 1 1
3|壯，體溫|鼻|眼|不|，|1 1 1 1

### B8702 頭頭頭的，頭頭為，頭頭為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|頭|頭|的|3 3 3 3
2|，體格健|，|頭|頭|為|3 3 3 3
3|壯，體溫|，|頭|頭|為|3 3 3 3

### C8701 頭的形，頭的，，頭的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|的|形|，|1 1 1 1
2|，體格健|頭|的|，|，|1 1 1 1
3|壯，體溫|頭|的|，|，|1 1 1 1

### C8702 頭頭有的有，有，有有有有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|頭|有|的|1 1 1 1
2|，體格健|有|，|有|，|1 1 1 1
3|壯，體溫|有|有|有|有|1 1 1 1

### D8701 頭有的長度較大較長，，較 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|有|的|長|3 3 3 3
2|，體格健|度|較|大|較|3 3 3 3
3|壯，體溫|長|，|，|較|3 3 3 3

### D8702 頭人，，頭人，，頭人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|人|，|，|1 1 1 1
2|，體格健|頭|人|，|，|1 1 1 1
3|壯，體溫|頭|人|，|，|1 1 1 1

### E8701 體em大關係較形大關係較較大關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|體|em|大|關係|1 1 1 1
2|，體格健|較|形|大|關係|1 1 1 1
3|壯，體溫|較|較|大|關係|1 1 1 1

### E8702 頭形形，圓，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|頭髮稀疏|頭|形|形|，|1 1 1 1
2|，體格健|圓|，|，|，|1 1 1 1
3|壯，體溫|，|，|，|，|1 1 1 1

## 154 train-s3558 

输入 出道以來鄭則士以一身肥胖的形象示人，以語速快 

原生 、口齿伶俐著稱，但他的體重 

原文 、精湛和具火喉（有時候搞笑）的

### A8701 、、，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|、|，|，|2 2 2 2
2|俐著稱，|，|在|，|，|2 2 2 2
3|但他的體重|，|，|，|，|2 2 2 2

### A8702 、人，，的人，的態度人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|人|，|，|1 1 1 1
2|俐著稱，|的|人|，|的|1 1 1 1
3|但他的體重|態度|人|，|，|1 1 1 1

### B8701 、、、，的的不的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|、|、|，|1 1 1 1
2|俐著稱，|的|的|不|的|1 1 1 1
3|但他的體重|，|，|，|，|1 1 1 1

### B8702 、的簡為，在在地點的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|的|簡|為|3 3 3 3
2|俐著稱，|，|在|在|地|3 3 3 3
3|但他的體重|點|的|的|的|3 3 3 3

### C8701 、的的，以的了，以的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|的|的|，|1 1 1 1
2|俐著稱，|以|的|了|，|1 1 1 1
3|但他的體重|以|的|，|，|1 1 1 1

### C8702 、、人的口在在的口方式在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|、|人|的|1 1 1 1
2|俐著稱，|口|在|在|的|1 1 1 1
3|但他的體重|口|方式|在|的|1 1 1 1

### D8701 、的的讀述，，讀者的的他的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|的|的|讀|3 3 3 3
2|俐著稱，|述|，|，|讀|3 3 3 3
3|但他的體重|者|的|的|他的|3 3 3 3

### D8702 、、，，，人，，，人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|、|，|，|1 1 1 1
2|俐著稱，|，|人|，|，|1 1 1 1
3|但他的體重|，|人|，|，|1 1 1 1

### E8701 、的速度著著著著著著著著著著 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|的速度|著|著|1 1 1 1
2|俐著稱，|著|著|著|著|1 1 1 1
3|但他的體重|著|著|著|著|1 1 1 1

### E8702 、、著、著著著著著著著， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、口齿伶|、|、|著|、|3 1 1 1
2|俐著稱，|著|著|著|著|1 1 1 1
3|但他的體重|著|著|著|，|1 1 1 1

## 155 train-s3531 

输入 19世紀中葉，天主教江南代牧區收回 

原生 了在台灣的領土，台灣成為天主教 

原文 了邱家灣教堂的廢墟，187

### A8701 了的，的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|的|，|的|2 2 2 2
2|領土，台灣|，|，|，|，|2 2 2 2
3|成為天主教|，|，|，|，|2 2 2 2

### A8702 了了的權，，，權歸了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|了|的|權|1 1 1 1
2|領土，台灣|，|，|，|權|1 1 1 1
3|成為天主教|歸|了|，|，|1 1 1 1

### B8701 了的，，，，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|的|，|，|1 1 1 1
2|領土，台灣|，|，|，|，|1 1 1 1
3|成為天主教|，|，|的|，|1 1 1 1

### B8702 了的在了，的的的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|的|在|了|3 3 3 3
2|領土，台灣|，|的|的|的|3 3 3 3
3|成為天主教|的|的|的|的|3 3 3 3

### C8701 了的，，，的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|的|，|，|1 1 1 1
2|領土，台灣|，|的|，|，|1 1 1 1
3|成為天主教|，|的|，|，|1 1 1 1

### C8702 了了了的主，在的主下的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|了|了|的|1 1 1 1
2|領土，台灣|主|，|在|的|1 1 1 1
3|成為天主教|主|下|的|的|1 1 1 1

### D8701 1的的聖經的的聖經的的聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|1|的|的|聖|3 3 3 3
2|領土，台灣|經|的|的|聖|3 3 3 3
3|成為天主教|經|的|的|聖|3 3 3 3

### D8702 了職，，1天，，，天，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|職|，|，|1 1 1 1
2|領土，台灣|1|天|，|，|1 1 1 1
3|成為天主教|，|天|，|，|1 1 1 1

### E8701 了ern大權力權大權。，大權 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|ern|大|權|1 1 1 1
2|領土，台灣|力|權|大|權|1 1 1 1
3|成為天主教|。|，|大|權|1 1 1 1

### E8702 了了的，並，的，天的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了在台灣的|了|了|的|，|1 1 1 1
2|領土，台灣|並|，|的|，|1 1 1 1
3|成為天主教|天|的|的|，|1 1 1 1

## 156 train-s3709 

输入 依瑪寺共有3座殿堂，中殿供奉釋迦牟尼、無量壽佛等7尊泥塑佛像；南側為護法神殿，供 

原生 奉護法神、護法神像；北側 

原文 奉11尊泥塑佛像及2尊護

### A8701 奉護、神、等等等等等、神 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|護|、|神|2 2 2 2
2|、護法神|、|等|等|等|2 2 2 2
3|像；北側|等|等|、|神|2 2 2 2

### A8702 奉1、護法、、、護等、等 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|1|、|護|1 1 1 1
2|、護法神|法|、|、|、|1 1 1 1
3|像；北側|護|等|、|等|1 1 1 1

### B8701 奉護神，南、、、三、、； 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|護|神|，|1 1 1 1
2|、護法神|南|、|、|、|1 1 1 1
3|像；北側|三|、|、|；|1 1 1 1

### B8702 奉護護、護護護、護護護、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|護|護|、|3 3 3 3
2|、護法神|護|護|護|、|3 3 3 3
3|像；北側|護|護|護|、|3 3 3 3

### C8701 奉1神，是是為，是的；， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|1|神|，|1 1 1 1
2|、護法神|是|是|為|，|1 1 1 1
3|像；北側|是|的|；|，|1 1 1 1

### C8702 奉奉法、護法、、護法等等 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|奉|法|、|1 1 1 1
2|、護法神|護|法|、|、|1 1 1 1
3|像；北側|護|法|等|等|1 1 1 1

### D8701 奉護、、護、等、7尊等神 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|護|、|、|3 3 2 3
2|、護法神|護|、|等|、|3 3 3 3
3|像；北側|7|尊|等|神|3 3 3 3

### D8702 奉護、、、、、、、護神， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|護|、|、|1 1 1 1
2|、護法神|、|、|、|、|1 1 1 1
3|像；北側|、|護|神|，|1 1 1 1

### E8701 奉␠�大佛教神er；護法殿大佛 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|␠�|大|佛教|1 1 1 1
2|、護法神|神|er|；|護|1 1 1 1
3|像；北側|法|殿|大|佛|1 1 1 1

### E8702 奉1佛神像、；，南神神1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|奉護法神|奉|1|佛|神|1 1 1 1
2|、護法神|像|、|；|，|1 1 1 1
3|像；北側|南|神|神|1|1 1 1 1

## 157 train-s2721 

输入 自1905年5月25日以來，該雕像就一直 

原生 被收藏在巴黎的卢浮宫，並由其 

原文 矗立在首府哈里斯堡的州議會

### A8701 被在在在廣的的的廣，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|在|在|在|2 2 2 2
2|的卢浮宫|廣|的|的|的|2 2 2 2
3|，並由其|廣|，|，|，|2 2 2 2

### A8702 被在的著名為，，這為是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|在|的|著|1 1 1 1
2|的卢浮宫|名|為|，|，|1 1 1 1
3|，並由其|這|為|是|，|1 1 1 1

### B8701 被在於，並時的的成為在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|在|於|，|1 1 1 1
2|的卢浮宫|並|時|的|的|1 1 1 1
3|，並由其|成為|在|，|，|1 1 1 1

### B8702 被在在為在的在的在在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|在|在|為|3 3 3 3
2|的卢浮宫|在|的|在|的|3 3 3 3
3|，並由其|在|在|在|的|3 3 3 3

### C8701 被的在，並的是，該的將， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|的|在|，|1 1 1 1
2|的卢浮宫|並|的|是|，|1 1 1 1
3|，並由其|該|的|將|，|1 1 1 1

### C8702 被在在的北京在在的人民北京在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|在|在|的|1 1 1 1
2|的卢浮宫|北京|在|在|的|1 1 1 1
3|，並由其|人民|北京|在|的|1 1 1 1

### D8701 被在的聖教堂的的聖堂的的聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|在|的|聖|3 3 3 3
2|的卢浮宫|教堂|的|的|聖|3 3 3 3
3|，並由其|堂|的|的|聖|3 3 3 3

### D8702 被主，在北京，，，，人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|主|，|在|1 1 1 1
2|的卢浮宫|北京|，|，|，|1 1 1 1
3|，並由其|，|人|，|，|1 1 1 1

### E8701 為in大🏼的的大國家公園所大國家 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|為|in|大|🏼|1 1 1 1
2|的卢浮宫|的|的|大|國家|1 1 1 1
3|，並由其|公園|所|大|國家|1 1 1 1

### E8702 被被的地，的的，的的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|被收藏在巴黎|被|被|的|地|1 1 1 1
2|的卢浮宫|，|的|的|，|1 1 1 1
3|，並由其|的|的|的|，|1 1 1 1

## 158 train-s2066 

输入 由於唐軍船高艦堅利於防守，日軍船小不利於攻 

原生 勢，因此，日軍在戰鬥中佔優 

原文 堅，雙方戰船一接觸，日軍

### A8701 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|，|，|，|，|2 2 2 2
2|日軍在戰|，|，|，|，|2 2 2 2
3|鬥中佔優|，|，|，|，|2 2 2 2

### A8702 防的的的戰，，的戰了船的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|防|的|的|的|1 1 1 1
2|日軍在戰|戰|，|，|的|1 1 1 1
3|鬥中佔優|戰|了|船|的|1 1 1 1

### B8701 勢，，下於日軍，而，，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|勢|，|，|下|1 1 1 1
2|日軍在戰|於|日|軍|，|1 1 1 1
3|鬥中佔優|而|，|，|␠|1 1 1 1

### B8702 ，的唐的船的日於1日日於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|，|的|唐|的|3 3 3 3
2|日軍在戰|船|的|日|於|3 3 3 3
3|鬥中佔優|1|日|日|於|3 3 3 3

### C8701 ，城，，唐的，，日的,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|，|城|，|，|1 1 1 1
2|日軍在戰|唐|的|，|，|1 1 1 1
3|鬥中佔優|日|的|,|，|1 1 1 1

### C8702 ，，，的戰，在的戰下在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|，|，|，|的|1 1 1 1
2|日軍在戰|戰|，|在|的|1 1 1 1
3|鬥中佔優|戰|下|在|的|1 1 1 1

### D8701 勢，，。1年的日本軍船的防守 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|勢|，|，|。|3 3 3 3
2|日軍在戰|1|年|的|日本|3 3 3 3
3|鬥中佔優|軍|船|的|防守|3 3 3 3

### D8702 ，，，，，日，，，日船， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|，|，|，|，|1 1 1 1
2|日軍在戰|，|日|，|，|1 1 1 1
3|鬥中佔優|，|日|船|，|1 1 1 1

### E8701 勢！大戰中時大戰船船大船 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|勢|！|大|戰|1 1 1 1
2|日軍在戰|中|時|大|戰|1 1 1 1
3|鬥中佔優|船|船|大|船|1 1 1 1

### E8702 勢，，，，␠，，，␠日， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勢，因此，|勢|，|，|，|1 1 1 1
2|日軍在戰|，|␠|，|，|1 1 1 1
3|鬥中佔優|，|␠|日|，|1 1 1 1

## 159 train-s3046 

输入 18世紀末薩卡拉瓦王國衰落，擴展中的梅 

原生 爾維斯王國也陷入分裂，但維多 

原文 里納（Merina）王國成為該地區名

### A8701 爾國王王國，，，，在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|國|王|王|2 2 2 2
2|國也陷入分裂|國|，|，|，|2 2 2 2
3|，但維多|，|在|，|，|2 2 2 2

### A8702 爾S國國勢了與，與了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|S|國|國|1 1 1 1
2|國也陷入分裂|勢|了|與|，|1 1 1 1
3|，但維多|與|了|，|，|1 1 1 1

### B8701 爾爾王的軍位，，在的爾， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|爾|王|的|1 1 1 1
2|國也陷入分裂|軍|位|，|，|1 1 1 1
3|，但維多|在|的|爾|，|1 1 1 1

### B8702 特梅在成為了的與的戰的與的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|特|梅|在|成為|3 3 3 3
2|國也陷入分裂|了|的|與|的|3 3 3 3
3|，但維多|戰|的|與|的|3 3 3 3

### C8701 爾的與，是的，，是的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|的|與|，|1 1 1 1
2|國也陷入分裂|是|的|，|，|1 1 1 1
3|，但維多|是|的|，|，|1 1 1 1

### C8702 爾國國國王的在的崛起在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|國|國|國|1 1 1 1
2|國也陷入分裂|王|的|在|的|1 1 1 1
3|，但維多|崛起|在|在|的|1 1 1 1

### D8701 里的的成為了的的世界霸的的世界 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|里|的|的|成為|3 3 3 3
2|國也陷入分裂|了|的|的|世界|3 3 3 3
3|，但維多|霸|的|的|世界|3 3 3 3

### D8702 爾國王在1國，，1人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|國|王|在|1 1 1 1
2|國也陷入分裂|1|國|，|，|1 1 1 1
3|，但維多|1|人|，|，|1 1 1 1

### E8701 爾an大戰中年大戰的敗大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|an|大|戰|4 1 1 1
2|國也陷入分裂|中|年|大|戰|1 1 1 1
3|，但維多|的|敗|大|戰|1 1 1 1

### E8702 爾（國在1中中中中，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|爾維斯王|爾|（|國|在|1 1 1 1
2|國也陷入分裂|1|中|中|中|1 1 1 1
3|，但維多|中|，|的|，|1 1 1 1

## 160 train-s341 

输入 豐久是島津義久和島津義弘的弟弟島津家久之子，父親家久在島津氏向豐臣 

原生 家的家臣家久之助的幕府中 

原文 秀吉投降那年去世，因此繼承父親的日

### A8701 家政的的幕中中中立位，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|政|的|的|2 2 2 2
2|家久之助|幕|中|中|中|2 2 2 2
3|的幕府中|立|位|，|，|2 2 2 2

### A8702 家の家的後。，，。是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|の|家|的|1 1 1 1
2|家久之助|後|。|，|，|1 1 1 1
3|的幕府中|。|是|，|，|1 1 1 1

### B8701 家家親時代，，。。。，。↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|家|親|時代|1 1 1 1
2|家久之助|，|，|。|。|1 1 1 1
3|的幕府中|。|，|。|↵↵|1 1 1 1

### B8702 家家是的，是是家久家是的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|家|是|的|3 3 3 3
2|家久之助|，|是|是|家|3 3 3 3
3|的幕府中|久|家|是|的|3 3 3 3

### C8701 家的大，是是は，是的大， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|的|大|，|1 1 1 1
2|家久之助|是|是|は|，|1 1 1 1
3|的幕府中|是|的|大|，|1 1 1 1

### C8702 家氏家家久，家的家前身在家 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|氏|家|家|1 1 1 1
2|家久之助|久|，|家|的|1 1 1 1
3|的幕府中|家|前身|在|家|1 1 1 1

### D8701 家的的時代中中的日本1の的日本 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|的|的|時代|3 3 3 3
2|家久之助|中|中|的|日本|3 3 3 3
3|的幕府中|1|の|的|日本|3 3 3 3

### D8702 家部家的幕中，，1家，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|部|家|的|1 1 1 1
2|家久之助|幕|中|，|，|1 1 1 1
3|的幕府中|1|家|，|，|1 1 1 1

### E8701 家氏大時代的年大時代に年大時代 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|氏|大|時代|1 1 1 1
2|家久之助|的|年|大|時代|1 1 1 1
3|的幕府中|に|年|大|時代|1 1 1 1

### E8702 家的臣，後中，家久，の， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|家的家臣|家|的|臣|，|1 1 1 1
2|家久之助|後|中|，|家|1 1 1 1
3|的幕府中|久|，|の|，|1 1 1 1

## 161 train-s1302 

输入 12月2日夜，在梁啟超精心安排下，蔡鍔改穿日本和 

原生 服，以示对日本的尊重。蔡鍔 

原文 服，變換姓名，次日早登上日本運

### A8701 服服服，以在在，以在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|服|服|，|1 1 1 1
2|对日本的尊重|以|在|在|，|4 3 1 1
3|。蔡鍔|以|在|，|，|3 1 1 1

### A8702 服的的的日本了，，蔡了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|的|的|的|1 1 1 1
2|对日本的尊重|日本|了|，|，|1 1 1 1
3|。蔡鍔|蔡|了|，|，|4 1 1 1

### B8701 服服服，以日日本，以日，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|服|服|，|1 1 1 1
2|对日本的尊重|以|日|日本|，|3 1 1 1
3|。蔡鍔|以|日|，|，|3 1 1 1

### B8702 服的的的，在在在的的在了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|的|的|的|3 3 3 3
2|对日本的尊重|，|在|在|在|3 3 3 3
3|。蔡鍔|的|的|在|了|3 3 3 3

### C8701 服的牌，以了了，他了了， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|的|牌|，|1 1 1 1
2|对日本的尊重|以|了|了|，|3 1 1 1
3|。蔡鍔|他|了|了|，|3 1 1 1

### C8702 服服服服服，在，蔡在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|服|服|服|1 1 1 1
2|对日本的尊重|服|，|在|，|1 1 1 1
3|。蔡鍔|蔡|在|在|的|1 1 1 1

### D8701 服的的服装，，，日本的的的蔡 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|的|的|服装|3 3 3 3
2|对日本的尊重|，|，|，|日本|3 3 3 3
3|。蔡鍔|的|的|的|蔡|3 3 3 3

### D8702 服，，，，日本，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|，|，|，|1 1 1 1
2|对日本的尊重|，|日本|，|，|1 1 1 1
3|。蔡鍔|，|，|，|，|1 1 1 1

### E8701 服衣服服饰，在大服饰店！大世界 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|衣|服|服饰|1 1 1 1
2|对日本的尊重|，|在|大|服饰|1 1 1 1
3|。蔡鍔|店|！|大|世界|1 1 1 1

### E8702 服服服，以␠，，在␠，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|服，以示|服|服|服|，|1 1 1 1
2|对日本的尊重|以|␠|，|，|1 1 1 1
3|。蔡鍔|在|␠|，|，|1 1 1 1

## 162 train-s3039 

输入 被展出的還有1898年建築肯亞-烏干達鐵路 

原生 的模型，以及1900年建造的埃及 

原文 期間殺害了135人的察沃河食

### A8701 的的的的鐵，，,，的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|的|的|2 2 2 2
2|1900|鐵|，|，|,|2 2 2 2
3|年建造的埃及|，|的|，|的|2 2 2 2

### A8702 的的的的鐵，建築的的了的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|的|的|1 1 1 1
2|1900|鐵|，|建築|的|1 1 1 1
3|年建造的埃及|的|了|的|的|1 1 1 1

### B8701 的的的的鐵，，,1,的, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|的|的|1 1 1 1
2|1900|鐵|，|，|,|1 1 1 1
3|年建造的埃及|1|,|的|,|1 1 1 1

### B8702 的1以及的模型的以及的模型的以及的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|1|以及|的|3 3 3 3
2|1900|模型|的|以及|的|3 3 3 3
3|年建造的埃及|模型|的|以及|的|3 3 3 3

### C8701 的的，，1的,，1的,， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|，|，|1 1 1 1
2|1900|1|的|,|，|1 1 1 1
3|年建造的埃及|1|的|,|，|1 1 1 1

### C8702 的的在的鐵和在的鐵的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|在|的|1 1 1 1
2|1900|鐵|和|在|的|1 1 1 1
3|年建造的埃及|鐵|的|在|的|1 1 1 1

### D8701 的的的18的的18的的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|的|1|3 3 3 3
2|1900|8|的|的|1|3 3 3 3
3|年建造的埃及|8|的|的|1|3 3 3 3

### D8702 的物，，11，，11，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|物|，|，|1 1 1 1
2|1900|1|1|，|，|1 1 1 1
3|年建造的埃及|1|1|，|，|1 1 1 1

### E8701 的的大橋。。大橋位於an大橋 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|大|橋|1 1 1 1
2|1900|。|。|大|橋|1 1 1 1
3|年建造的埃及|位於|an|大|橋|1 1 1 1

### E8702 的的的的鐵，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的模型，以及|的|的|的|的|1 1 1 1
2|1900|鐵|，|，|，|1 1 1 1
3|年建造的埃及|，|，|的|，|1 1 1 1

## 163 train-s3686 

输入 2005年8月11日，何 

原生 某在某市某区某街道办的“大 

原文 鴻超病逝，享年八十九歲

### A8701 某、在，因，县，发生，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|、|在|，|3 1 1 1
2|某区某街道|因|，|县|，|4 1 1 1
3|办的“大|发生|，|，|，|4 1 1 1

### A8702 某_在在某公司公司的办公室了办公室处 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|_|在|在|1 1 1 1
2|某区某街道|某|公司|公司|的|1 1 1 1
3|办的“大|办公室|了|办公室|处|1 1 1 1

### B8701 某在在.com网站网站网站网站上发表上， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|在|在|.com|3 1 1 1
2|某区某街道|网站|网站|网站|网站|1 1 1 1
3|办的“大|上|发表|上|，|1 1 1 1

### B8702 某11在某在1了的的1的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|1|1|在|3 3 3 3
2|某区某街道|某|在|1|了|3 3 3 3
3|办的“大|的|的|1|的|3 3 3 3

### C8701 某在在，因的公司，因的公司， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|在|在|，|1 1 1 1
2|某区某街道|因|的|公司|，|4 1 1 1
3|办的“大|因|的|公司|，|4 1 1 1

### C8702 某市在在某某市的某某市被 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|市|在|在|1 1 1 1
2|某区某街道|某|某|市|的|1 1 1 1
3|办的“大|某|某|市|被|3 1 1 1

### D8701 某在的在某的的公司工作工作，公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|在|的|在|3 3 3 3
2|某区某街道|某|的|的|公司|3 3 3 3
3|办的“大|工作|工作|，|公司|3 3 3 3

### D8702 某在在在某某公司，因公司公司， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|在|在|在|1 1 1 1
2|某区某街道|某|某|公司|，|1 1 1 1
3|办的“大|因|公司|公司|，|1 1 1 1

### E8701 某ing大会议题到在会议期间上下会议 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|ing|大|会议|4 1 1 1
2|某区某街道|题|到|在|会议|1 1 1 1
3|办的“大|期间|上|下|会议|1 1 1 1

### E8702 某（在在逃中））因在被了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|某在某市|某|（|在|在|1 1 1 1
2|某区某街道|逃|中|）|）|1 1 1 1
3|办的“大|因|在|被|了|1 1 1 1

## 164 train-s327 

输入 這座別墅最初由Robert Sheegog於1840年代建造，建好 

原生 後便成為當時的皇家宮殿，並在1 

原文 後約有2500平方英尺，門

### A8701 後後後後，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|後|2 2 2 2
2|的皇家宮殿|，|，|，|，|2 2 2 2
3|，並在1|，|，|，|，|2 2 2 2

### A8702 後後後後於了於，並於於於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|後|1 1 1 1
2|的皇家宮殿|於|了|於|，|1 1 1 1
3|，並在1|並|於|於|於|1 1 1 1

### B8701 後後後的主人，主，主，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|的|1 1 1 1
2|的皇家宮殿|主人|，|主|，|1 1 1 1
3|，並在1|主|，|，|，|1 1 1 1

### B8702 後後它為當時的成為成為的的一個的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|它|為|3 3 3 3
2|的皇家宮殿|當時|的|成為|成為|3 3 3 3
3|，並在1|的|的|一個|的|3 3 3 3

### C8701 後後後，他的er，即的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|，|1 1 1 1
2|的皇家宮殿|他|的|er|，|1 1 1 1
3|，並在1|即|的|，|，|1 1 1 1

### C8702 後後後在1就在的11在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|在|1 1 1 1
2|的皇家宮殿|1|就|在|的|1 1 1 1
3|，並在1|1|1|在|的|1 1 1 1

### D8701 後的的一個1的是稱1的，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|的|的|一個|3 3 3 3
2|的皇家宮殿|1|的|是|稱|3 3 3 3
3|，並在1|1|的|，|1|3 3 3 3

### D8702 後後，后人人在在11上， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|，|后|1 1 1 1
2|的皇家宮殿|人|人|在|在|1 1 1 1
3|，並在1|1|1|上|，|1 1 1 1

### E8701 後後後後後年大🏼大年大🏼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|後|1 1 1 1
2|的皇家宮殿|後|年|大|🏼|1 1 1 1
3|，並在1|大|年|大|🏼|4 1 1 1

### E8702 後後後後，，的了的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後便成為當時|後|後|後|後|1 1 1 1
2|的皇家宮殿|，|，|的|了|1 1 1 1
3|，並在1|的|，|的|，|1 1 1 1

## 165 train-s2078 

输入 可是人們一向的想法是「白馬是馬」，就如同「黑貓是貓」，「女人是 

原生 女人」，「男人是男人」，「狗是 

原文 人」和「蘋果是水果」一樣，

### A8701 女人」」」，，是，「，「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|」|」|」|2 1 1 2
2|男人是男人」|，|，|是|，|2 2 2 1
3|，「狗是|「|，|「|「|2 2 2 2

### A8702 女人女人」」。，，說到的說說 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|女人|」|」|1 1 1 1
2|男人是男人」|。|，|，|說|1 1 1 1
3|，「狗是|到|的|說|說|1 1 1 1

### B8701 女人」」」。，是。「，是是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|」|」|」|1 1 1 1
2|男人是男人」|。|，|是|。|1 1 1 1
3|，「狗是|「|，|是|是|3 1 1 1

### B8702 女人女人女人」，「「的」」「是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|女人|女人|」|3 3 3 3
2|男人是男人」|，|「|「|的|3 3 3 3
3|，「狗是|」|」|「|是|3 3 3 3

### C8701 女人」」」。的是，「的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|」|」|」|1 1 1 1
2|男人是男人」|。|的|是|，|1 1 1 1
3|，「狗是|「|的|是|，|1 1 1 1

### C8702 女人人」」，「是是是是是」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|人|」|」|1 1 1 1
2|男人是男人」|，|「|是|是|1 1 1 1
3|，「狗是|是|是|是|」|1 1 1 1

### D8701 女人」」」。「的␠the」」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|」|」|」|3 3 3 3
2|男人是男人」|。|「|的|␠the|3 3 3 3
3|，「狗是|」|」|」|」|3 3 3 3

### D8702 女人人」」。人，，是人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|人|」|」|1 1 1 1
2|男人是男人」|。|人|，|，|1 1 1 1
3|，「狗是|是|人|，|，|1 1 1 1

### E8701 女人」」」。␠the='關係'='='關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|」|」|」|1 1 1 1
2|男人是男人」|。|␠the|='|關係|1 1 1 1
3|，「狗是|'|='|='|關係|1 1 1 1

### E8702 女人」」」，「的，「␠的是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|女人」，「|女人|」|」|」|1 1 1 1
2|男人是男人」|，|「|的|，|1 1 1 1
3|，「狗是|「|␠|的|是|1 1 1 1

## 166 train-s2319 

输入 其中一項為乘客以同一張八達通卡先後繳付 

原生 兩次車費，該卡餘額為10 

原文 本線及85A線的車資，次

### A8701 兩兩，，而在，，，再，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|兩|，|，|2 2 2 2
2|，該卡餘|而|在|，|，|2 2 2 2
3|額為10|，|再|，|，|2 2 2 2

### A8702 兩後後費後，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|後|後|費|1 1 1 1
2|，該卡餘|後|，|，|，|1 1 1 1
3|額為10|，|，|，|，|1 1 1 1

### B8701 兩兩後的再，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|兩|後|的|1 1 1 1
2|，該卡餘|再|，|，|，|1 1 1 1
3|額為10|，|，|，|，|1 1 1 1

### B8702 兩的␠such為一␠such␠such為一一␠such為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|的|␠such|為|3 3 3 3
2|，該卡餘|一|␠such|␠such|為|3 3 3 3
3|額為10|一|一|␠such|為|3 3 3 3

### C8701 兩兩␠，該␠␠，該␠␠， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|兩|␠|，|1 1 1 1
2|，該卡餘|該|␠|␠|，|1 1 1 1
3|額為10|該|␠|␠|，|1 1 1 1

### C8702 兩兩的的金差,的金後在將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|兩|的|的|1 1 1 1
2|，該卡餘|金|差|,|的|1 1 1 1
3|額為10|金|後|在|將|1 1 1 1

### D8701 1次的後續的，車輛的的該 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|1|次|的|後|3 3 3 3
2|，該卡餘|續|的|，|車|3 3 3 3
3|額為10|輛|的|的|該|3 3 3 3

### D8702 兩錢，，另一乘客，在同一先，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|錢|，|，|1 1 1 1
2|，該卡餘|另一|乘客|，|在|1 1 1 1
3|額為10|同一|先|，|，|1 1 1 1

### E8701 兩差費費用後後大差費換為交通 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|差|費|費用|1 1 1 1
2|，該卡餘|後|後|大|差|1 1 1 1
3|額為10|費|換|為|交通|1 1 1 1

### E8702 兩三次次次費的的的行為，項， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|兩次車費|兩|三次|次|次|1 1 1 1
2|，該卡餘|費|的|的|的|1 1 1 1
3|額為10|行為|，|項|，|1 1 1 1

## 167 train-s999 

输入 如果由於船體晃動導致的噁心感覺沒有 

原生 什麼問題，那麼船員應該如何處理？↵A. 

原文 被緩解，患者就會頻繁地嘔吐

### A8701 什麼，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|，|，|，|2 2 2 2
2|船員應該如何|，|，|，|，|2 2 2 2
3|處理？↵A.|，|，|，|，|2 2 2 2

### A8702 什麼_↵↵↵↵A_↵↵␠the問題_↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|_|↵↵|↵↵|1 1 1 1
2|船員應該如何|A|_|↵↵|␠the|1 1 1 1
3|處理？↵A.|問題|_|↵↵|↵↵|1 1 1 1

### B8701 什麼，，,，沒有的␠？，？↵↵, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|，|，|,|1 1 1 1
2|船員應該如何|，|沒有|的|␠|1 1 1 1
3|處理？↵A.|？|，|？↵↵|,|1 1 1 1

### B8702 什麼的␠the為定的的的↵↵的這的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|的|␠the|為|3 3 3 3
2|船員應該如何|定|的|的|的|3 3 3 3
3|處理？↵A.|↵↵|的|這|的|3 3 3 3

### C8701 什麼的，，，的␠，，的↵↵， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|的|，|，|1 1 1 1
2|船員應該如何|，|的|␠|，|4 1 1 1
3|處理？↵A.|，|的|↵↵|，|4 1 1 1

### C8702 什麼␠在␠the␠␠中␠的␠␠在␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|␠|在|␠the|3 1 1 1
2|船員應該如何|␠|␠|中|␠的|1 1 1 1
3|處理？↵A.|␠|␠|在|␠|1 1 1 1

### D8701 什麼的，處理方法的的船員的是船 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|的|，|處理|3 3 3 3
2|船員應該如何|方法|的|的|船|3 3 3 3
3|處理？↵A.|員|的|是|船|3 3 3 3

### D8702 什麼消失，，，人船需要在人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|消失|，|，|4 1 1 1
2|船員應該如何|，|人|船|需要|1 1 1 1
3|處理？↵A.|在|人|，|，|1 1 1 1

### E8701 什麼怎麼大關係，因為大關係到到導致關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|怎麼|大|關係|1 1 1 1
2|船員應該如何|，|因為|大|關係|1 1 1 1
3|處理？↵A.|到|到|導致|關係|1 1 1 1

### E8702 什麼，的，船␠的，船␠的是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|什麼問題，那麼|什麼|，|的|，|3 1 1 1
2|船員應該如何|船|␠|的|，|1 1 1 1
3|處理？↵A.|船|␠|的|是|1 1 1 1

## 168 train-s2289 

输入 艾雲曾代表愛爾蘭上陣56場賽事及攻 

原生 入12球，並在2019年 

原文 入四球，亦曾出戰1994

### A8701 入1，，在在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|1|，|，|2 2 2 2
2|，並在2|在|在|，|，|2 2 2 2
3|019年|，|，|，|，|2 2 2 2

### A8702 球1、，並球則上陣，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|球|1|、|，|1 1 1 1
2|，並在2|並|球|則|上|1 1 1 1
3|019年|陣|，|，|，|1 1 1 1

### B8701 入11，1，球，2，，␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|1|1|，|1 1 1 1
2|，並在2|1|，|球|，|1 1 1 1
3|019年|2|，|，|␠|1 1 1 1

### B8702 入1為1球在在101在2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|1|為|1|3 3 3 3
2|，並在2|球|在|在|1|3 3 3 3
3|019年|0|1|在|2|3 3 3 3

### C8701 入11，是的球，愛的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|1|1|，|1 1 1 1
2|，並在2|是|的|球|，|1 1 1 1
3|019年|愛|的|是|，|1 1 1 1

### C8702 3111球，，，，，在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|3|1|1|1|1 1 1 1
2|，並在2|球|，|，|，|1 1 1 1
3|019年|，|，|在|，|1 1 1 1

### D8701 1111球球，19年11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|1|1|1|1|3 3 3 3
2|，並在2|球|球|，|1|3 3 3 3
3|019年|9|年|1|1|3 3 3 3

### D8702 入2，，在球，，2球，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|2|，|，|1 1 1 1
2|，並在2|在|球|，|，|1 1 1 1
3|019年|2|球|，|，|1 1 1 1

### E8701 入球大球1，大球1球大球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|球|大|球|1 1 1 1
2|，並在2|1|，|大|球|1 1 1 1
3|019年|1|球|大|球|1 1 1 1

### E8702 入1球，22球，22球， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入12球|入|1|球|，|1 1 1 1
2|，並在2|2|2|球|，|1 1 1 1
3|019年|2|2|球|，|1 1 1 1

## 169 train-s3530 

输入 這些植物大都按科屬種植，並適當 

原生 搭配，以達到種植效益。如：豆科 

原文 根據生態條件配置宿根草本或球根花卉

### A8701 搭配種，，以可，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|種|，|，|2 2 2 2
2|種植效益。|以|可|，|，|2 2 2 2
3|如：豆科|，|，|，|，|2 2 2 2

### A8702 搭配了，，以了說，植物植物的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|了|，|，|1 1 1 1
2|種植效益。|以|了|說|，|1 1 1 1
3|如：豆科|植物|植物|的|的|1 1 1 1

### B8701 搭配種間，以種間，種種，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|種|間|，|1 1 1 1
2|種植效益。|以|種|間|，|1 1 1 1
3|如：豆科|種|種|，|，|1 1 1 1

### B8702 搭配以在種植↵為的提高提高使增加 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|以|在|種|3 3 3 3
2|種植效益。|植|↵|為|的|3 3 3 3
3|如：豆科|提高|提高|使|增加|3 3 3 3

### C8701 搭配於，，以的␠，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|於|，|，|1 1 1 1
2|種植效益。|以|的|␠|，|1 1 1 1
3|如：豆科|，|的|，|，|1 1 1 1

### C8702 搭配分在的，，有的有有有的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|分|在|的|1 1 1 1
2|種植效益。|，|，|有|的|3 1 1 1
3|如：豆科|有|有|有|的|3 1 1 1

### D8701 搭配種的種類種的種類的的種 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|種|的|種|3 3 3 3
2|種植效益。|類|種|的|種|3 3 3 3
3|如：豆科|類|的|的|種|3 3 3 3

### D8702 搭配種，，以植物，，，植物，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|種|，|，|1 1 1 1
2|種植效益。|以|植物|，|，|1 1 1 1
3|如：豆科|，|植物|，|，|1 1 1 1

### E8701 搭配種大種小種大種小種大種 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|種|大|種|1 1 1 1
2|種植效益。|小|種|大|種|4 1 1 1
3|如：豆科|小|種|大|種|1 1 1 1

### E8702 搭配加以的的種，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|搭配，以達到|搭配|加以|的|的|3 1 1 1
2|種植效益。|種|，|，|，|3 1 1 1
3|如：豆科|，|，|的|，|1 1 1 1

## 170 train-s1189 

输入 廣義的「東印度」還包括中南半島（又稱印度支 

原生 那）的東部，包括今天的越南、老挝 

原文 那）和印度次大陸，以至伸延至

### A8701 那）））的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|2 2 2 2
2|部，包括今天的|的|，|，|，|2 2 2 2
3|越南、老挝|，|，|，|，|2 2 2 2

### A8702 那）））的的，,1是,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|1 1 1 1
2|部，包括今天的|的|的|，|,|1 1 1 1
3|越南、老挝|1|是|,|,|1 1 1 1

### B8701 那）））的的的，而的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|1 1 1 1
2|部，包括今天的|的|的|的|，|1 1 1 1
3|越南、老挝|而|的|的|的|1 1 1 1

### B8702 那）印度為東東東為西東東為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|印度|為|3 3 3 3
2|部，包括今天的|東|東|東|為|3 3 3 3
3|越南、老挝|西|東|東|為|3 3 3 3

### C8701 那）））和的↵，是的為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|1 1 1 1
2|部，包括今天的|和|的|↵|，|1 1 1 1
3|越南、老挝|是|的|為|，|1 1 1 1

### C8702 那）））。↵東在的「東在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|1 1 1 1
2|部，包括今天的|。↵|東|在|的|1 1 1 1
3|越南、老挝|「|東|在|的|1 1 1 1

### D8701 那）））的的的東部的，東 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|2 3 3 3
2|部，包括今天的|的|的|的|東|3 3 3 3
3|越南、老挝|部|的|，|東|3 3 3 3

### D8702 那）））和、，，，印度，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|1 1 1 1
2|部，包括今天的|和|、|，|，|1 1 1 1
3|越南、老挝|，|印度|，|，|1 1 1 1

### E8701 那）印度印度邦ern東印度公司ern東印度 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|印度|印度|1 1 1 1
2|部，包括今天的|邦|ern|東|印度|1 1 1 1
3|越南、老挝|公司|ern|東|印度|1 1 1 1

### E8702 那）））的的的的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|那）的東|那|）|）|）|1 1 1 1
2|部，包括今天的|的|的|的|的|1 1 1 1
3|越南、老挝|的|的|的|的|1 1 1 1

## 171 train-s1294 

输入 1921年2、3月間，喬治亞蘇維埃政權建立，並於1 

原生 922年1月1日成為蘇維埃 

原文 936年併入蘇聯，改稱

### A8701 9年1年1在，，在在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|年|1|年|2 2 2 2
2|1月1日|1|在|，|，|2 2 2 2
3|成為蘇維埃|在|在|，|，|2 2 2 2

### A8702 9成立，，並了成為，並了成為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|成立|，|，|1 1 1 1
2|1月1日|並|了|成為|，|1 1 1 1
3|成為蘇維埃|並|了|成為|，|1 1 1 1

### B8701 9年後年，1內，1開始斯被 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|年|後|年|1 1 1 1
2|1月1日|，|1|內|，|1 1 1 1
3|成為蘇維埃|1|開始|斯|被|1 1 1 1

### B8702 911為建立建立建立為建立建立建立為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|1|1|為|3 3 3 3
2|1月1日|建立|建立|建立|為|3 3 3 3
3|成為蘇維埃|建立|建立|建立|為|3 3 3 3

### C8701 9年年，將的將，並的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|年|年|，|1 1 1 1
2|1月1日|將|的|將|，|1 1 1 1
3|成為蘇維埃|並|的|，|，|1 1 1 1

### C8702 911的11年革命中後在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|1|1|的|1 1 1 1
2|1月1日|1|1|年|革命|1 1 1 1
3|成為蘇維埃|中|後|在|的|1 1 1 1

### D8701 9年的11月的成為1的的政府 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|年|的|1|3 3 3 3
2|1月1日|1|月|的|成為|3 3 3 3
3|成為蘇維埃|1|的|的|政府|3 3 3 3

### D8702 9國1，1蘇，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|國|1|，|1 1 1 1
2|1月1日|1|蘇|，|，|1 1 1 1
3|成為蘇維埃|1|，|，|，|1 1 1 1

### E8701 9年年戰爭義大戰中後大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|年|年|戰|1 1 1 1
2|1月1日|爭|義|大|戰|1 1 1 1
3|成為蘇維埃|中|後|大|戰|1 1 1 1

### E8702 91月101月，成立政府為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|922年|9|1|月|1|1 1 1 1
2|1月1日|0|1|月|，|1 1 1 1
3|成為蘇維埃|成立|政府|為|，|1 1 1 1

## 172 train-s3717 

输入 雖然路易斯統帥宣稱，AMORC是國際祕教聯盟（FUDOSI）在北美洲唯一承認的玫瑰十字會正統，但身為性科學家的國際祕教聯 

原生 盟（FUDOSI）的總理，路 

原文 盟秘書長卻由衷贊成不完全

### A8701 盟在（（F））））的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|在|（|（|2 2 2 2
2|OSI）的|F|）|）|）|1 2 2 2
3|總理，路|）|的|，|的|2 2 2 2

### A8702 盟認為，，卻了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|認為|，|，|1 1 1 1
2|OSI）的|卻|了|，|，|1 1 1 1
3|總理，路|，|了|，|，|1 1 1 1

### B8701 盟（（，也的的）認為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|（|（|，|1 1 1 1
2|OSI）的|也|的|的|）|1 1 1 1
3|總理，路|認為|，|，|，|1 1 1 1

### B8702 盟的認為認為，玫瑰玫瑰的十字玫瑰是是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|的|認為|認為|3 3 3 3
2|OSI）的|，|玫瑰|玫瑰|的|3 3 3 3
3|總理，路|十字|玫瑰|是|是|3 3 3 3

### C8701 盟的教授，我的␠ch，我的␠ch， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|的|教授|，|1 1 1 1
2|OSI）的|我|的|␠ch|，|1 1 1 1
3|總理，路|我|的|␠ch|，|1 1 1 1

### C8702 盟會在的官方位在的路位在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|會|在|的|1 1 1 1
2|OSI）的|官方|位|在|的|1 1 1 1
3|總理，路|路|位|在|，|1 1 1 1

### D8701 盟的（認為AM的是玫瑰十字會的聖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|的|（|認為|3 3 3 3
2|OSI）的|AM|的|是|玫瑰|3 3 3 3
3|總理，路|十字|會|的|聖|3 3 3 3

### D8702 盟人，，他們人，認為AM玫瑰玫瑰是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|人|，|，|1 1 1 1
2|OSI）的|他們|人|，|認為|1 1 1 1
3|總理，路|AM|玫瑰|玫瑰|是|1 1 1 1

### E8701 盟認為大學的學是學會會是論 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|認為|大|學|1 1 1 1
2|OSI）的|的|學|是|學|1 1 1 1
3|總理，路|會|會|是|論|1 1 1 1

### E8702 盟（（（F）的是誰，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|盟（FUD|盟|（|（|（|1 1 1 1
2|OSI）的|F|）|的|是|1 1 1 1
3|總理，路|誰|，|，|，|1 1 1 1

## 173 train-s3545 

输入 郪江，是中國長江流域的一條河流，匯 

原生 入长江，是中國第一大河，長江中 

原文 入涪江下游右岸，屬於嘉陵江水

### A8701 入长江江江，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|长江|江|江|2 2 2 2
2|中國第一大河|，|，|，|，|2 2 2 2
3|，長江中|，|，|，|，|2 2 2 2

### A8702 入了，，，了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|了|，|，|1 1 1 1
2|中國第一大河|，|了|，|，|1 1 1 1
3|，長江中|，|了|，|，|1 1 1 1

### B8701 入江江，是江江，是江江， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|江|江|，|1 1 1 1
2|中國第一大河|是|江|江|，|1 1 1 1
3|，長江中|是|江|江|，|1 1 1 1

### B8702 入江在了长江长江是江的江江的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|江|在|了|3 3 3 3
2|中國第一大河|长江|长江|是|江|3 3 3 3
3|，長江中|的|江|江|的|3 3 3 3

### C8701 入口江，是長␠，是的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|口|江|，|1 1 1 1
2|中國第一大河|是|長|␠|，|1 1 1 1
3|，長江中|是|的|，|，|1 1 1 1

### C8702 入入口的江名河河口，是河 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|入|口|的|1 1 1 1
2|中國第一大河|江|名|河|河|1 1 1 1
3|，長江中|口|，|是|河|1 1 1 1

### D8701 入江的长江。。的。江江，江 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|江|的|长江|3 3 3 3
2|中國第一大河|。|。|的|。|3 3 3 3
3|，長江中|江|江|，|江|3 3 3 3

### D8702 入江河，是河河，是省，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|江|河|，|1 1 1 1
2|中國第一大河|是|河|河|，|1 1 1 1
3|，長江中|是|省|，|，|1 1 1 1

### E8701 入河流大都會。江大都會江江大江 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|河流|大|都會|1 1 1 1
2|中國第一大河|。|江|大|都會|1 1 1 1
3|，長江中|江|江|大|江|1 1 1 1

### E8702 入江的，是，的，。。的。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|入长江，是|入|江|的|，|1 1 1 1
2|中國第一大河|是|，|的|，|1 1 1 1
3|，長江中|。|。|的|。|1 1 1 1

## 174 train-s2047 

输入 由於太空船已修復完畢，船員們離開該星球 

原生 後，將會如何返回地球？↵A.␠乘坐 

原文 軌道，並在回程進行冬眠之前

### A8701 的，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|的|，|，|，|2 2 2 2
2|如何返回地球？↵|，|在|，|，|2 2 2 2
3|A.␠乘坐|，|，|，|，|2 2 2 2

### A8702 後的後的時間了將將會到。， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|的|後|的|1 1 1 1
2|如何返回地球？↵|時間|了|將|將|1 1 1 1
3|A.␠乘坐|會|到|。|，|1 1 1 1

### B8701 後，後.computer將的的任務將將， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|，|後|.com|1 1 1 1
2|如何返回地球？↵|puter|將|的|的|1 1 1 1
3|A.␠乘坐|任務|將|將|，|1 1 1 1

### B8702 的在將為在在將的在的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|的|在|將|為|3 3 3 3
2|如何返回地球？↵|在|在|將|的|3 3 3 3
3|A.␠乘坐|在|的|在|的|3 3 3 3

### C8701 後後後，船的將，船的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|後|後|，|1 1 1 1
2|如何返回地球？↵|船|的|將|，|1 1 1 1
3|A.␠乘坐|船|的|，|，|1 1 1 1

### C8702 後後後的時間，在，2會在將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|後|後|的|1 1 1 1
2|如何返回地球？↵|時間|，|在|，|1 1 1 1
3|A.␠乘坐|2|會|在|將|1 1 1 1

### D8701 後的的進行是是是太空船的的進行 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|的|的|進行|3 3 3 3
2|如何返回地球？↵|是|是|是|太空|3 3 3 3
3|A.␠乘坐|船|的|的|進行|3 3 3 3

### D8702 後時，，他們船船在太空太空，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|時|，|，|1 1 1 1
2|如何返回地球？↵|他們|船|船|在|1 1 1 1
3|A.␠乘坐|太空|太空|，|，|1 1 1 1

### E8701 後的🏼系統將將為關係為動將轉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|的|🏼|系統|1 1 1 1
2|如何返回地球？↵|將|將|為|關係|1 1 1 1
3|A.␠乘坐|為|動|將|轉|1 1 1 1

### E8702 後後後時，，的，的，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|後，將會|後|後|後|時|1 1 1 1
2|如何返回地球？↵|，|，|的|，|1 1 1 1
3|A.␠乘坐|的|，|的|，|1 1 1 1

## 175 train-s1290 

输入 格林維爾（Greenville）位於美國南卡羅萊 

原生 納州，是美國最大的城市之一，也是美國最 

原文 納州西北部，是格林維爾縣的縣

### A8701 納州州州，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|州|州|2 2 2 2
2|美國最大的城市之一|，|，|，|，|2 2 2 2
3|，也是美國最|，|，|，|，|2 2 2 2

### A8702 納州，，是了是，一個的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|，|，|1 1 1 1
2|美國最大的城市之一|是|了|是|，|1 1 1 1
3|，也是美國最|一個|的|的|的|1 1 1 1

### B8701 納州，，是是位於為一個的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|，|，|1 1 1 1
2|美國最大的城市之一|是|是|位於|為|1 1 1 1
3|，也是美國最|一個|的|的|的|1 1 1 1

### B8702 納州州州的州位於州，州州州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|州|州|3 3 3 3
2|美國最大的城市之一|的|州|位於|州|3 3 3 3
3|，也是美國最|，|州|州|州|3 3 3 3

### C8701 納的，，是是一座，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|的|，|，|1 1 1 1
2|美國最大的城市之一|是|是一座|，|，|1 1 1 1
3|，也是美國最|，|的|，|，|1 1 1 1

### C8702 納州州州，，州州，州州州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|州|州|1 1 1 1
2|美國最大的城市之一|，|，|州|州|1 1 1 1
3|，也是美國最|，|州|州|州|1 1 1 1

### D8701 納的的州區的，州區的是美國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|的|的|州|3 3 3 3
2|美國最大的城市之一|區|的|，|州|3 3 3 3
3|，也是美國最|區|的|是|美國|3 3 3 3

### D8702 納州，，是一個，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|，|，|1 1 1 1
2|美國最大的城市之一|是|一個|，|，|1 1 1 1
3|，也是美國最|，|，|，|，|1 1 1 1

### E8701 納州州州州州大州州州州州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|州|州|1 1 1 1
2|美國最大的城市之一|州|州|大|州|1 1 1 1
3|，也是美國最|州|州|州|州|1 1 1 1

### E8702 納州州州州，的州區，州州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|納州，是|納|州|州|州|1 1 1 1
2|美國最大的城市之一|州|，|的|州|1 1 1 1
3|，也是美國最|區|，|州|州|1 1 1 1

## 176 train-s3532 

输入 2008年於得知罹患大腸癌後，簽認大 

原生 腸癌治療，並於2010年1 

原文 體捐贈書，同意逝世後遺體供慈

### A8701 腸，，，，於，，，於，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|，|，|，|2 2 2 2
2|並於20|，|於|，|，|2 2 2 2
3|10年1|，|於|，|，|2 2 2 2

### A8702 腸為為，並，，，並大於， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|為|為|，|1 1 1 1
2|並於20|並|，|，|，|1 1 1 1
3|10年1|並|大|於|，|1 1 1 1

### B8701 腸癌癌症，並，後，於於於， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|癌|癌症|，|1 1 1 1
2|並於20|並|，|後|，|1 1 1 1
3|10年1|於|於|於|，|1 1 1 1

### B8702 腸大在為患者的並的，的並治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|大|在|為|3 3 3 3
2|並於20|患者|的|並|的|3 3 3 3
3|10年1|，|的|並|治療|3 3 3 3

### C8701 腸的大，並的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|的|大|，|1 1 1 1
2|並於20|並|的|，|，|1 1 1 1
3|10年1|，|的|，|，|1 1 1 1

### C8702 腸人為治療，，在，，於在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|人|為|治療|1 1 1 1
2|並於20|，|，|在|，|1 1 1 1
3|10年1|，|於|在|，|1 1 1 1

### D8701 腸的的治療，，，治療後年2大 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|的|的|治療|3 3 3 3
2|並於20|，|，|，|治療|3 3 3 3
3|10年1|後|年|2|大|3 3 3 3

### D8702 腸，，，，治療，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|，|，|，|1 1 1 1
2|並於20|，|治療|，|，|1 1 1 1
3|10年1|，|，|，|，|1 1 1 1

### E8701 腸為大醫學大大治療大！大治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|為|大|醫|1 1 1 1
2|並於20|學|大|大|治療|1 1 1 1
3|10年1|大|！|大|治療|1 1 1 1

### E8702 腸，的大腸，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|腸癌治療，|腸|，|的|大|1 1 1 1
2|並於20|腸|，|，|，|1 1 1 1
3|10年1|，|，|，|，|1 1 1 1

## 177 train-s1179 

输入 從《流言終結者》中的「墜落榔頭 

原生 」到《流言終結者》中的「� 

原文 」一集中可以看出，他有些輕微的懼

### A8701 」」」」」，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|2 1 2 2
2|言終結者|」|，|，|，|2 2 2 2
3|》中的「�|，|，|，|，|2 2 2 2

### A8702 」」」」」到，，，的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|1 1 1 1
2|言終結者|」|到|，|，|1 1 1 1
3|》中的「�|，|的|的|的|1 1 1 1

### B8701 」」」」」，的，「的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|1 1 1 1
2|言終結者|」|，|的|，|1 1 1 1
3|》中的「�|「|的|的|的|1 1 1 1

### B8702 」」「」，「「「」」「」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|「|」|3 3 3 3
2|言終結者|，|「|「|「|3 3 3 3
3|》中的「�|」|」|「|」|3 3 3 3

### C8701 」」」」」的」，「的將， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|1 1 1 1
2|言終結者|」|的|」|，|1 1 1 1
3|》中的「�|「|的|將|，|1 1 1 1

### C8702 」」」」」「在」」「在」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|1 1 1 1
2|言終結者|」|「|在|」|1 1 1 1
3|》中的「�|」|「|在|」|1 1 1 1

### D8701 」」」」」的,␠the␠,␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|3 3 3 3
2|言終結者|」|的|,|␠the|3 3 2 3
3|》中的「�|␠|,|␠the|␠the|3 3 3 3

### D8702 」」」」」「「，到「，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|1 1 1 1
2|言終結者|」|「|「|，|1 1 1 1
3|》中的「�|到|「|，|，|1 1 1 1

### E8701 」」大」這個␠the大概念來動大概念 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|大|」|1 1 1 1
2|言終結者|這個|␠the|大|概念|1 1 1 1
3|》中的「�|來|動|大|概念|1 1 1 1

### E8702 」」」」」␠的，「␠的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|」到《流|」|」|」|」|1 1 1 1
2|言終結者|」|␠|的|，|1 1 1 1
3|》中的「�|「|␠|的|，|1 1 1 1

## 178 train-s3895 

输入 舉例來說，有一種凝集素被發現在哺乳類動物肝 

原生 細胞中，這種凝集素可以與人類的 

原文 細胞的表面上，能夠專一性的識別乳

### A8701 細細中的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|細|中|的|2 2 2 2
2|這種凝集素|，|，|，|，|2 2 2 2
3|可以與人類的|，|，|，|，|2 2 2 2

### A8702 細中細細細，，細細為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|中|細|細|1 1 1 1
2|這種凝集素|細|，|，|細|1 1 1 1
3|可以與人類的|細|為|，|，|1 1 1 1

### B8701 細中中中，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|中|中|中|1 1 1 1
2|這種凝集素|，|，|，|，|1 1 1 1
3|可以與人類的|，|，|，|，|1 1 1 1

### B8702 細的中中，，它的分子在在為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|的|中|中|3 3 3 3
2|這種凝集素|，|，|它|的|3 3 3 3
3|可以與人類的|分子|在|在|為|3 3 3 3

### C8701 細的中，其的蛋白，與的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|的|中|，|1 1 1 1
2|這種凝集素|其|的|蛋白|，|1 1 1 1
3|可以與人類的|與|的|，|，|1 1 1 1

### C8702 細細細中，，有，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|細|細|中|1 1 1 1
2|這種凝集素|，|，|有|，|1 1 1 1
3|可以與人類的|，|，|，|，|1 1 1 1

### D8701 細中的中性的的中性的的中 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|中|的|中|3 3 3 3
2|這種凝集素|性|的|的|中|3 3 3 3
3|可以與人類的|性|的|的|中|3 3 3 3

### D8702 細細細中，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|細|細|中|1 1 1 1
2|這種凝集素|，|，|，|，|1 1 1 1
3|可以與人類的|，|，|，|，|1 1 1 1

### E8701 細中動物動物的體大蛋白質上中蛋白 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|中|動物|動物|1 1 1 1
2|這種凝集素|的|體|大|蛋白|1 1 1 1
3|可以與人類的|質|上|中|蛋白|1 1 1 1

### E8702 細中中中度，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|細胞中，|細|中|中|中|1 1 1 1
2|這種凝集素|度|，|，|，|1 1 1 1
3|可以與人類的|，|，|的|，|1 1 1 1

## 179 train-s2309 

输入 1789年，戴頓被選為美國眾議院議 

原生 員，並在1790年被選為 

原文 員，但是在1791年再次當選後

### A8701 員長主席，他在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|長|主席|，|2 2 2 2
2|1790|他|在|，|，|2 2 2 2
3|年被選為|，|，|，|，|2 2 2 2

### A8702 員OR議，並了成為。他OR。OR 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|OR|議|，|1 1 1 1
2|1790|並|了|成為|。|1 1 1 1
3|年被選為|他|OR|。|OR|1 1 1 1

### B8701 長長長。1年議␠1後議␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|長|長|長|。|1 1 1 1
2|1790|1|年|議|␠|1 1 1 1
3|年被選為|1|後|議|␠|1 1 1 1

### B8702 員的議主席，他他為美國的美國的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|的|議|主席|3 3 3 3
2|1790|，|他|他|為|3 3 3 3
3|年被選為|美國|的|美國|的|3 3 3 3

### C8701 員的，，他的是，他的是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|的|，|，|1 1 1 1
2|1790|他|的|是|，|1 1 1 1
3|年被選為|他|的|是|，|1 1 1 1

### C8702 員長，，他他在的1的在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|長|，|，|1 1 1 1
2|1790|他|他|在|的|1 1 1 1
3|年被選為|1|的|在|的|1 1 1 1

### D8701 員的的議員，，。1年的美國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|的|的|議|3 3 3 3
2|1790|員|，|，|。|3 3 3 3
3|年被選為|1|年|的|美國|3 3 3 3

### D8702 長員，，1人，，1國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|長|員|，|，|1 1 1 1
2|1790|1|人|，|，|1 1 1 1
3|年被選為|1|國|，|，|1 1 1 1

### E8701 員的主席黨的成大黨員總大黨 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|的|主席|黨|1 1 1 1
2|1790|的|成|大|黨|1 1 1 1
3|年被選為|員|總|大|黨|1 1 1 1

### E8702 員長長，他，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|員，並在|員|長|長|，|1 1 1 1
2|1790|他|，|，|，|1 1 1 1
3|年被選為|，|，|，|，|1 1 1 1

## 180 train-s2317 

输入 九龍巴士281M線是香港的一條巴士路線，來往新田圍及九龍塘鐵路站，提供新田圍 

原生 及九龍塘鐵路站的巴士服務。該 

原文 邨、秦石邨、大圍、田心圍

### A8701 及九及及新新的的巴士，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|九|及|及|2 2 2 2
2|鐵路站的|新|新|的|的|2 2 2 2
3|巴士服務。該|巴士|，|，|，|2 2 2 2

### A8702 及、及及及的的的巴士。巴士巴士 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|、|及|及|1 1 1 1
2|鐵路站的|及|的|的|的|1 1 1 1
3|巴士服務。該|巴士|。|巴士|巴士|1 1 1 1

### B8701 及及及及鐵的的的巴士巴士巴士巴士 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|及|及|及|1 1 1 1
2|鐵路站的|鐵|的|的|的|1 1 1 1
3|巴士服務。該|巴士|巴士|巴士|巴士|1 1 1 1

### B8702 及九九港鐵港港港鐵港港港 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|九|九|港|3 3 3 3
2|鐵路站的|鐵|港|港|港|3 3 3 3
3|巴士服務。該|鐵|港|港|港|3 3 3 3

### C8701 及及至、九及及，九及及， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|及|至|、|1 1 1 1
2|鐵路站的|九|及|及|，|1 1 1 1
3|巴士服務。該|九|及|及|，|1 1 1 1

### C8702 及、及的巴士間路的接服務路的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|、|及|的|1 1 1 1
2|鐵路站的|巴士|間|路|的|1 1 1 1
3|巴士服務。該|接|服務|路|的|1 1 1 1

### D8701 到的的九龍巴士的巴士服務。，9 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|到|的|的|九|3 3 3 3
2|鐵路站的|龍|巴士|的|巴士|3 3 3 3
3|巴士服務。該|服務|。|，|9|3 3 3 3

### D8702 及人、、、、、，九，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|人|、|、|1 1 1 1
2|鐵路站的|、|、|、|，|1 1 1 1
3|巴士服務。該|九|，|，|，|1 1 1 1

### E8701 及的大巴士運車大車。！大巴士 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|及|的|大|巴士|1 1 1 1
2|鐵路站的|運|車|大|車|1 1 1 1
3|巴士服務。該|。|！|大|巴士|1 1 1 1

### E8702 至及的及九的的途徑，。。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|及九龍塘|至|及|的|及|1 1 1 1
2|鐵路站的|九|的|的|途|1 1 1 1
3|巴士服務。該|徑|，|。|。|1 1 1 1

## 181 train-s970 

输入 角色為動漫化的港台及內地藝人，以漫畫手法描摹他們 

原生 的創作過程，並以視頻、書籍、 

原文 打牌時的各種表情與動作，略帶嘲

### A8701 的的的的身，，，，以，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|的|的|2 2 2 2
2|並以視頻|身|，|，|，|2 2 2 2
3|、書籍、|，|以|，|，|2 2 2 2

### A8702 的的的的創作，，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|的|的|1 1 1 1
2|並以視頻|創作|，|，|，|1 1 1 1
3|、書籍、|，|了|，|，|1 1 1 1

### B8701 的的的，他們個感，以的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|的|，|1 1 1 1
2|並以視頻|他們|個|感|，|1 1 1 1
3|、書籍、|以|的|，|，|1 1 1 1

### B8702 的的在的創作的在的過程↵在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|在|的|3 3 3 3
2|並以視頻|創作|的|在|的|3 3 3 3
3|、書籍、|過程|↵|在|的|3 3 3 3

### C8701 的的的，他們的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|的|，|1 1 1 1
2|並以視頻|他們|的|，|，|1 1 1 1
3|、書籍、|，|的|，|，|1 1 1 1

### C8702 的的在們的的在的在在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|在|們|1 1 1 1
2|並以視頻|的|的|在|的|1 1 1 1
3|、書籍、|在|在|在|的|1 1 1 1

### D8701 的的的的生的，、、的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|的|的|3 3 3 3
2|並以視頻|生|的|，|、|3 3 3 3
3|、書籍、|、|的|的|的|3 3 3 3

### D8702 的人，，以人，，以人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|人|，|，|1 1 1 1
2|並以視頻|以|人|，|，|1 1 1 1
3|、書籍、|以|人|，|，|1 1 1 1

### E8701 的的人生大故事，。大🏼大是一個大觀 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的人生|大|故事|1 1 1 1
2|並以視頻|，|。|大|🏼|1 1 1 1
3|、書籍、|大|是一個|大|觀|1 1 1 1

### E8702 的的的的創作，，，，著的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的創作過程，|的|的|的|的|1 1 1 1
2|並以視頻|創作|，|，|，|1 1 1 1
3|、書籍、|，|著|的|，|1 1 1 1

## 182 train-s1293 

输入 1987年，洛加尼斯為雜誌 

原生 撰寫了一篇關於「人間的幸福」的 

原文 《Playgirl》拍攝了雜誌裸照

### A8701 《寫，，寫寫，，寫寫，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|《|寫|，|，|2 1 2 2
2|關於「人間|寫|寫|，|，|2 2 2 2
3|的幸福」的|寫|寫|，|，|2 2 2 2

### A8702 撰創創，並了，，並創，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|撰|創|創|，|1 1 1 1
2|關於「人間|並|了|，|，|1 1 1 1
3|的幸福」的|並|創|，|，|1 1 1 1

### B8701 撰的，的封面個，，是為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|撰|的|，|的|1 1 1 1
2|關於「人間|封面|個|，|，|1 1 1 1
3|的幸福」的|是|為|，|，|1 1 1 1

### B8702 《的寫寫》》寫寫了一的寫了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|《|的|寫|寫|3 3 3 3
2|關於「人間|》|》|寫|寫|3 3 3 3
3|的幸福」的|了一|的|寫|了|3 3 3 3

### C8701 《《編，「了，，是的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|《|《|編|，|1 1 1 1
2|關於「人間|「|了|，|，|1 1 1 1
3|的幸福」的|是|的|，|，|1 1 1 1

### C8702 《《在在》》》》》》在了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|《|《|在|在|1 1 1 1
2|關於「人間|》|》|》|》|1 1 1 1
3|的幸福」的|》|》|在|了|1 1 1 1

### D8701 《的的10》》》1的的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|《|的|的|1|3 3 3 3
2|關於「人間|0|》|》|》|3 3 3 3
3|的幸福」的|1|的|的|1|3 3 3 3

### D8702 《人，，寫一篇，，以「，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|《|人|，|，|1 1 1 1
2|關於「人間|寫|一篇|，|，|1 1 1 1
3|的幸福」的|以|「|，|，|1 1 1 1

### E8701 撰出版大雜文文大論《。，論 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|撰|出版|大|雜|1 1 1 1
2|關於「人間|文|文|大|論|1 1 1 1
3|的幸福」的|《|。|，|論|1 1 1 1

### E8702 撰␠個了《␠篇的評␠的》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|撰寫了一篇|撰|␠|個|了|1 1 1 1
2|關於「人間|《|␠|篇|的|1 1 1 1
3|的幸福」的|評|␠|的|》|1 1 1 1

## 183 train-s3533 

输入 在2007年及2008年他更擔任《新秀 

原生 》的主持人，並在2009年擔 

原文 歌唱大賽溫哥華選拔賽》初賽

### A8701 》》》》》的，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|》|的|，|，|1 1 1 1
3|09年擔|，|，|，|，|2 1 1 1

### A8702 》》》》》的的的編編，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|》|的|的|的|1 1 1 1
3|09年擔|編|編|，|,|1 1 1 1

### B8701 》》》》的的的的的的，, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|的|的|的|的|1 1 1 1
3|09年擔|的|的|，|,|1 1 1 1

### B8702 》》《的不》《的》》《的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|《|的|3 3 3 3
2|並在20|不|》|《|的|3 3 3 3
3|09年擔|》|》|《|的|3 3 3 3

### C8701 》》》》》的》，並的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|》|的|》|，|1 1 1 1
3|09年擔|並|的|，|，|1 1 1 1

### C8702 》》》》》《在》》《在》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|》|《|在|》|1 1 1 1
3|09年擔|》|《|在|》|1 1 1 1

### D8701 1》》》的的的《新》》》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|1|》|》|》|3 3 3 3
2|並在20|的|的|的|《|3 3 3 3
3|09年擔|新|》|》|》|3 3 3 3

### D8702 》》》》》，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|》|，|，|，|1 1 1 1
3|09年擔|，|，|，|，|1 1 1 1

### E8701 大》》》《␠the大》的扮演大角色 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|大|》|》|》|1 1 1 1
2|並在20|《|␠the|大|》|1 1 1 1
3|09年擔|的|扮演|大|角色|1 1 1 1

### E8702 》》》》》␠的》》␠␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|》的主持人，|》|》|》|》|1 1 1 1
2|並在20|》|␠|的|》|1 1 1 1
3|09年擔|》|␠|␠|␠|1 1 1 1

## 184 train-s978 

输入 沾解尼師今在位時，新羅的屬國沙梁伐國（ 

原生 今越南）與新羅的屬國新羅（ 

原文 今慶尚北道尚州市）背叛了新羅

### A8701 今）））的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|2 2 2 2
2|新羅的屬|的|，|，|，|2 2 2 2
3|國新羅（|，|，|，|，|2 2 2 2

### A8702 今）））與了，，，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|1 1 1 1
2|新羅的屬|與|了|，|，|1 1 1 1
3|國新羅（|，|了|，|，|1 1 1 1

### B8701 今）））的，（（（））） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|1 1 1 1
2|新羅的屬|的|，|（|（|1 1 1 1
3|國新羅（|（|）|）|）|1 1 1 1

### B8702 今今今）的的與為，的與的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|今|今|）|3 3 3 3
2|新羅的屬|的|的|與|為|3 3 3 3
3|國新羅（|，|的|與|的|3 3 3 3

### C8701 今）））和的␠，是的␠， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|1 1 1 1
2|新羅的屬|和|的|␠|，|1 1 1 1
3|國新羅（|是|的|␠|，|1 1 1 1

### C8702 今）））的␠在的␠␠（（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|1 1 1 1
2|新羅的屬|的|␠|在|的|1 1 1 1
3|國新羅（|␠|␠|（|（|1 1 1 1

### D8701 1）））和的的中國（的（中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|1|）|）|）|3 3 3 3
2|新羅的屬|和|的|的|中國|3 3 3 3
3|國新羅（|（|的|（|中國|3 3 3 3

### D8702 今）））和，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|1 1 1 1
2|新羅的屬|和|，|，|，|1 1 1 1
3|國新羅（|，|，|，|，|1 1 1 1

### E8701 今␠the））與␠the大戰（了大戰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|␠the|）|）|1 1 1 1
2|新羅的屬|與|␠the|大|戰|1 1 1 1
3|國新羅（|（|了|大|戰|1 1 1 1

### E8702 今）））與␠，，與␠（， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|今越南）與|今|）|）|）|1 1 1 1
2|新羅的屬|與|␠|，|，|1 1 1 1
3|國新羅（|與|␠|（|，|1 1 1 1

## 185 train-s3535 

输入 邵伯湖是一個位於中國江蘇省揚州市邗江區、高郵縣、江都縣的湖泊，面積 

原生 約100平方千米，是中國最大的淡水湖 

原文 約為98平方千米，平均水深約為

### A8701 約1約1，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|約|1|約|1|2 2 2 2
2|平方千米，是|，|，|，|，|2 2 2 2
3|中國最大的淡水湖|，|，|，|，|2 2 2 2

### A8702 約為，19其，，是值是， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|約|為|，|1|1 1 1 1
2|平方千米，是|9|其|，|，|1 1 1 1
3|中國最大的淡水湖|是|值|是|，|1 1 1 1

### B8701 約為1，2，，，，為為， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|約|為|1|，|1 1 1 1
2|平方千米，是|2|，|，|，|1 1 1 1
3|中國最大的淡水湖|，|為|為|，|1 1 1 1

### B8702 約1是為21湖為21是為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|約|1|是|為|3 3 3 3
2|平方千米，是|2|1|湖|為|3 3 3 3
3|中國最大的淡水湖|2|1|是|為|3 3 3 3

### C8701 1約，，是是，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|1|約|，|，|1 1 1 1
2|平方千米，是|是|是|，|，|1 1 1 1
3|中國最大的淡水湖|，|的|，|，|1 1 1 1

### C8702 約約約10平方公里平方公里10。，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|約|約|約|1|1 1 1 1
2|平方千米，是|0|平方公里|平方公里|1|1 1 1 1
3|中國最大的淡水湖|0|。|，|1|1 1 1 1

### D8701 1平方公里110平方公里110平方公里11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|1|平方公里|1|1|3 3 3 3
2|平方千米，是|0|平方公里|1|1|3 3 3 3
3|中國最大的淡水湖|0|平方公里|1|1|3 3 3 3

### D8702 11，，是水，，，天然，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|1|1|，|，|1 1 1 1
2|平方千米，是|是|水|，|，|1 1 1 1
3|中國最大的淡水湖|，|天然|，|，|1 1 1 1

### E8701 1平方平方平方千米，平方公里平方千米平方平方平方 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|1|平方|平方|平方|1 1 1 1
2|平方千米，是|千米|，|平方公里|平方|4 1 1 1
3|中國最大的淡水湖|千米|平方|平方|平方|4 1 1 1

### E8702 約1，，0，，，湖，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|約100|約|1|，|，|1 1 1 1
2|平方千米，是|0|，|，|，|1 1 1 1
3|中國最大的淡水湖|湖|，|的|，|1 1 1 1

## 186 train-s1835 

输入 建市於1866年，面積大約為1.54平方英里 

原生 ，是美國最大的城市之一。它位於美國中西部 

原文 （4平方公里），海拔約為4,258

### A8701 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|，|，|，|2 2 2 2
2|城市之一。它|，|，|，|，|2 2 2 2
3|位於美國中西部|，|，|，|，|2 2 2 2

### A8702 （，，，），1，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|（|，|，|，|1 1 1 1
2|城市之一。它|），|1|，|，|1 1 1 1
3|位於美國中西部|，|，|，|，|1 1 1 1

### B8701 ，，，，，，為，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|，|，|，|1 1 1 1
2|城市之一。它|，|，|為|，|1 1 1 1
3|位於美國中西部|，|，|，|，|1 1 1 1

### B8702 ，約是為1的␠the的平方倍是的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|約|是|為|3 3 3 3
2|城市之一。它|1|的|␠the|的|3 3 3 3
3|位於美國中西部|平方|倍|是|的|3 3 3 3

### C8701 ，的，，是的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|的|，|，|1 1 1 1
2|城市之一。它|是|的|，|，|1 1 1 1
3|位於美國中西部|，|的|，|，|1 1 1 1

### C8702 ，，約，約約約的，約約的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|，|約|，|1 1 1 1
2|城市之一。它|約|約|約|的|1 1 1 1
3|位於美國中西部|，|約|約|的|1 1 1 1

### D8701 （1110平方公里），191的1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|（|1|1|1|3 3 3 3
2|城市之一。它|0|平方公里|），|1|3 3 3 3
3|位於美國中西部|9|1|的|1|3 3 3 3

### D8702 ，，，，，約，，約，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|，|，|，|1 1 1 1
2|城市之一。它|，|約|，|，|1 1 1 1
3|位於美國中西部|約|，|，|，|1 1 1 1

### E8701 （約大平方英），），平方英）為平方 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|（|約|大|平方|1 1 1 1
2|城市之一。它|英|），|），|平方|1 1 1 1
3|位於美國中西部|英|）|為|平方|1 1 1 1

### E8702 ，，，，，，的，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，是美國最大的|，|，|，|，|1 1 1 1
2|城市之一。它|，|，|的|，|1 1 1 1
3|位於美國中西部|，|，|，|，|1 1 1 1

## 187 train-s1319 

输入 棒錘樹屬的形態就算是在種內或種與 

原生 種之間，都有一種特殊的關係，即種間 

原文 種之間都有很大分別，主要是為適應其生

### A8701 種的之間的，，，,，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|的|之間|的|2 2 2 2
2|有一種特殊的關係|，|，|，|,|2 2 2 2
3|，即種間|，|，|，|，|2 2 2 2

### A8702 種之間之間之間的的說的，，_, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|之間|之間|之間|1 1 1 1
2|有一種特殊的關係|的|的|說|的|1 1 1 1
3|，即種間|，|，|_|,|1 1 1 1

### B8701 種的間的，種，，，，�, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|的|間|的|1 1 1 1
2|有一種特殊的關係|，|種|，|，|1 1 1 1
3|，即種間|，|，|�|,|1 1 1 1

### B8702 種的種的，在在為的在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|的|種|的|3 3 3 3
2|有一種特殊的關係|，|在|在|為|3 3 3 3
3|，即種間|的|在|在|的|3 3 3 3

### C8701 種之間之間，都的是，但的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|之間|之間|，|1 1 1 1
2|有一種特殊的關係|都|的|是|，|1 1 1 1
3|，即種間|但|的|，|，|1 1 1 1

### C8702 種種之間的，,在的，在在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|種|之間|的|1 1 1 1
2|有一種特殊的關係|，|,|在|的|1 1 1 1
3|，即種間|，|在|在|的|1 1 1 1

### D8701 種的的種類的的種類的的種 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|的|的|種|3 3 3 3
2|有一種特殊的關係|類|的|的|種|3 3 3 3
3|，即種間|類|的|的|種|3 3 3 3

### D8702 種物之間，也種樹有種形，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|物|之間|，|1 1 1 1
2|有一種特殊的關係|也|種|樹|有|1 1 1 1
3|，即種間|種|形|，|，|1 1 1 1

### E8701 種種之間之間的有大關係的關係關係關係 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|種|之間|之間|1 1 1 1
2|有一種特殊的關係|的|有|大|關係|1 1 1 1
3|，即種間|的|關係|關係|關係|1 1 1 1

### E8702 種之間之間之間的的的的種，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|種之間，都|種|之間|之間|之間|1 1 1 1
2|有一種特殊的關係|的|的|的|的|1 1 1 1
3|，即種間|種|，|，|，|1 1 1 1

## 188 train-s3916 

输入 切什梅號的主炮被安裝在不夠平衡的轉檯 

原生 上，這使得它在高速時容易傾倒， 

原文 上，當火炮都對準某個方向時

### A8701 上上上上上↵1↵↵1，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|上|上|2 2 2 2
2|它在高速時|上|↵|1|↵↵|1 2 1 1
3|容易傾倒，|1|，|的|的|1 1 1 2

### A8702 上␠the,,,了,,,了↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|␠the|,|,|1 1 1 1
2|它在高速時|,|了|,|,|1 1 1 1
3|容易傾倒，|,|了|↵↵|↵↵|3 1 1 1

### B8701 上上上上↵↵，，，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|上|上|1 1 1 1
2|它在高速時|↵↵|，|，|，|1 1 1 1
3|容易傾倒，|，|，|的|，|1 1 1 1

### B8702 上這␠the的用在␠the的用的␠the的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|這|␠the|的|3 3 3 3
2|它在高速時|用|在|␠the|的|3 3 3 3
3|容易傾倒，|用|的|␠the|的|3 3 3 3

### C8701 上上上，這的上上上的上上 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|上|，|1 1 1 1
2|它在高速時|這|的|上|上|1 1 1 1
3|容易傾倒，|上|的|上|上|1 1 1 1

### C8702 上上在的設計，在的設計上在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|在|的|1 1 1 1
2|它在高速時|設計|，|在|的|1 1 1 1
3|容易傾倒，|設計|上|在|的|1 1 1 1

### D8701 上上上上上↵的␠the␠Chinese↵↵↵↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|上|上|3 3 3 3
2|它在高速時|上|↵|的|␠the|3 3 3 3
3|容易傾倒，|␠Chinese|↵↵|↵↵|␠the|3 3 3 3

### D8702 上上，，在主炮在轉轉上， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|，|，|1 1 1 1
2|它在高速時|在|主|炮|在|1 1 1 1
3|容易傾倒，|轉|轉|上|，|1 1 1 1

### E8701 上上上位置，的大平衡轉。大轉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|上|位置|1 1 1 1
2|它在高速時|，|的|大|平衡|1 1 1 1
3|容易傾倒，|轉|。|大|轉|1 1 1 1

### E8702 上上，，這␠的了影響␠的是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|上，這使得|上|上|，|，|1 1 1 1
2|它在高速時|這|␠|的|了|1 1 1 1
3|容易傾倒，|影響|␠|的|是|1 1 1 1

## 189 train-s1812 

输入 此外菸害毒​​物苯並芘、一氧化碳、睾丁蛋白、尼古 

原生 丁、二噁英、二噁英、 

原文 丁等等，可導致精液質量下降，並可

### A8701 丁、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|1 1 2 2
2|�英、二|、|、|、|、|2 1 2 1
3|噁英、|、|、|、|、|2 1 2 1

### A8702 丁、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|1 1 1 1
2|�英、二|、|、|、|、|1 1 1 1
3|噁英、|、|、|、|、|1 1 1 1

### B8701 丁、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|1 1 1 1
2|�英、二|、|、|、|、|1 1 1 1
3|噁英、|、|、|、|、|1 1 1 1

### B8702 丁、等、等等等毒物毒在毒 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|等|、|3 3 3 3
2|�英、二|等|等|等|毒|3 3 3 3
3|噁英、|物|毒|在|毒|3 3 3 3

### C8701 丁、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|1 1 1 1
2|�英、二|、|、|、|、|1 1 1 1
3|噁英、|、|、|、|、|1 1 1 1

### C8702 丁酸、、二、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|酸|、|、|1 1 1 1
2|�英、二|二|、|、|、|1 1 1 1
3|噁英、|、|、|、|、|1 1 1 1

### D8701 丁、、、、、、、、、␠有毒 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|3 3 3 3
2|�英、二|、|、|、|、|3 3 3 3
3|噁英、|、|、|␠|有毒|3 3 2 3

### D8702 丁、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|1 1 1 1
2|�英、二|、|、|、|、|1 1 1 1
3|噁英、|、|、|、|、|1 1 1 1

### E8701 丁、物化合物、、物化合物、物物化合物 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|物|化合物|4 1 1 1
2|�英、二|、|、|物|化合物|1 1 1 1
3|噁英、|、|物|物|化合物|1 1 1 1

### E8702 丁、、、、、、、、、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|丁、二�|丁|、|、|、|1 1 1 1
2|�英、二|、|、|、|、|1 1 1 1
3|噁英、|、|、|、|、|3 1 1 1

## 190 train-s339 

输入 由於嶽麓山緊鄰古城長沙，自古以來是文人墨客必游之地，山下 

原生 有“岳麓书院”、“岳麓山”、“ 

原文 有四大書院之一的嶽麓書院，

### A8701 有有山的古，，，，有，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|有|山|的|2 2 2 2
2|书院”、“岳|古|，|，|，|2 2 2 2
3|麓山”、“|，|有|，|，|2 2 2 2

### A8702 有有、樂、、、、等等等、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|有|、|樂|1 1 1 1
2|书院”、“岳|、|、|、|、|1 1 1 1
3|麓山”、“|等|等|等|、|1 1 1 1

### B8701 有山、，山有有，山有有， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|山|、|，|1 1 1 1
2|书院”、“岳|山|有|有|，|1 1 1 1
3|麓山”、“|山|有|有|，|1 1 1 1

### B8702 有↵山為，有山為，有有為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|↵|山|為|3 3 3 3
2|书院”、“岳|，|有|山|為|3 3 3 3
3|麓山”、“|，|有|有|為|3 3 3 3

### C8701 是山山，山的山，山的山， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|是|山|山|，|1 1 1 1
2|书院”、“岳|山|的|山|，|1 1 1 1
3|麓山”、“|山|的|山|，|1 1 1 1

### C8702 有有有的古是在的有有在的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|有|有|的|3 1 1 1
2|书院”、“岳|古|是|在|的|1 1 1 1
3|麓山”、“|有|有|在|的|1 1 1 1

### D8701 有的的城中的的樓，的，樓 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|的|的|城|3 3 3 3
2|书院”、“岳|中|的|的|樓|3 3 3 3
3|麓山”、“|，|的|，|樓|3 3 3 3

### D8702 有縣，，山山，，山山，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|縣|，|，|1 1 1 1
2|书院”、“岳|山|山|，|，|1 1 1 1
3|麓山”、“|山|山|，|，|1 1 1 1

### E8701 有␠�大🏼山␠�大🏼山山大詩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|␠�|大|🏼|1 1 1 1
2|书院”、“岳|山|␠�|大|🏼|1 1 1 1
3|麓山”、“|山|山|大|詩|1 1 1 1

### E8702 有有山，山，山，山，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|有“岳麓|有|有|山|，|1 1 1 1
2|书院”、“岳|山|，|山|，|1 1 1 1
3|麓山”、“|山|，|，|，|1 1 1 1

## 191 train-s3014 

输入 一天，威爾伯百無聊賴地在自行車店 

原生 的門口等著，他想等上一整天 

原文 裡擺弄用來包裝自行車內胎的小

### A8701 買，，，，在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|買|，|，|，|2 1 1 2
2|著，他想|，|在|，|，|2 2 2 2
3|等上一整天|，|，|，|，|2 2 2 2

### A8702 的S的的車，，裡，了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|的|S|的|的|1 1 1 1
2|著，他想|車|，|，|裡|1 1 1 1
3|等上一整天|，|了|，|，|1 1 1 1

### B8701 買的里，他時時，都都都， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|買|的|里|，|1 1 1 1
2|著，他想|他|時|時|，|1 1 1 1
3|等上一整天|都|都|都|，|1 1 1 1

### B8702 的的在地，的說地，他␠"地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|的|的|在|地|3 3 3 3
2|著，他想|，|的|說|地|3 3 3 3
3|等上一整天|，|他|␠"|地|3 3 3 3

### C8701 買了一，，，的，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|買|了一|，|，|1 1 1 1
2|著，他想|，|的|，|，|1 1 1 1
3|等上一整天|，|的|，|，|1 1 1 1

### C8702 的買車的窗口上上上，，了， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|的|買|車|的|1 1 1 1
2|著，他想|窗口|上|上|上|1 1 1 1
3|等上一整天|，|，|了|，|1 1 1 1

### D8701 買車，車輛是是車內的的車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|買|車|，|車|3 3 3 3
2|著，他想|輛|是|是|車|3 3 3 3
3|等上一整天|內|的|的|車|3 3 3 3

### D8702 的車，，他車，，，車，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|的|車|，|，|1 1 1 1
2|著，他想|他|車|，|，|1 1 1 1
3|等上一整天|，|車|，|，|1 1 1 1

### E8701 的␠查大車上車大車。！大車 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|的|␠查|大|車|1 1 1 1
2|著，他想|上|車|大|車|1 1 1 1
3|等上一整天|。|！|大|車|1 1 1 1

### E8702 買，個了車，的，車車車的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的門口等|買|，|個|了|1 1 1 1
2|著，他想|車|，|的|，|1 1 1 1
3|等上一整天|車|車|車|的|1 1 1 1
