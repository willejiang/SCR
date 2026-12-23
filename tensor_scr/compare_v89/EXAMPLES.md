# v89 逐块转译

␠ 表示空格，↵ 表示换行。单个词片可能产生残缺字节，按整段合并为准。每行最后四个编号是四行 P 各自权重最大的块内目标，非语义标签。

## 0 GUM_court_property-32 

输入 Now, as to the property itself, the Circuit Court correctly concluded 

原生 ␠that␠the␠defendant's␠claim␠was␠not␠barred␠by␠the␠statute␠of 

原文 ␠that␠personal␠property␠is␠something␠that␠people␠have␠a␠due␠process␠interest

### A8901 ␠that␠that␠that␠the␠property␠the␠was␠the␠property,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠that|␠that|␠the|2 1 4 3
2|␠claim␠was␠not␠barred|␠property|␠the|␠was|␠the|2 3 4 3
3|␠by␠the␠statute␠of|␠property|,|,|␠the|2 4 4 3

 offplan ␠that␠that␠that␠that · ␠was␠the␠was␠the · ␠property␠the,␠the

 swap ␠that␠that␠that␠that · ␠the␠the␠was␠the · ␠property␠the,␠the

 cut ␠that␠that␠that, · ␠the␠c␠was, · ␠was␠c␠of,

### A8902 ␠that␠the␠that␠the␠␠was␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠the|␠that|␠the|1 1 1 1
2|␠claim␠was␠not␠barred|␠|␠was|␠the|␠the|1 1 1 1
3|␠by␠the␠statute␠of|␠|␠the|␠the|␠the|3 1 1 1

 offplan ␠that␠the␠The␠the · ␠␠was␠law's · ,␠the␠but␠the

 swap ␠that␠the␠that␠the · ␠␠was␠the␠the · ␠␠the␠the␠the

 cut ␠that␠was,a · ,.,a · ,␠is,,

### B8901 ␠that␠that␠that␠that␠the␠of␠of␠the␠property␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠that|␠that|␠that|3 3 4 4
2|␠claim␠was␠not␠barred|␠the|␠of|␠of|␠the|3 4 4 4
3|␠by␠the␠statute␠of|␠property|␠of|␠of|␠of|3 4 4 4

 offplan ␠that␠the␠that␠was · ␠the␠the␠was␠was · ␠a␠the,␠the

 swap ␠that␠that␠that␠that · ␠the␠of␠of␠the · ␠property␠of␠of␠of

 flip ␠that␠that␠that␠that · ␠the␠of␠of␠the · ␠property␠of␠of␠of

 cut ␠that␠thato␠that · ␠the␠the␠the␠the · ␠property␠that␠the␠that

### B8902 ␠that␠that,␠that,␠the,␠the,␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠that|,|␠that|2 1 2 1
2|␠claim␠was␠not␠barred|,|␠the|,|␠the|2 1 2 1
3|␠by␠the␠statute␠of|,|␠the|,|␠the|2 1 1 1

 offplan ␠that␠that␠that␠The · ␠is␠the␠was␠the · ␠was␠the␠was␠had

 swap ␠that␠that,␠that · ,␠the,␠the · ,␠the,␠the

 flip ␠that␠that,␠that · ,␠the,␠the · ,␠the,␠the

 cut ␠that␠the,␠Court · ␠of,,␠Court · ␠of,,␠Court

### C8901 ␠that␠the␠the␠the␠defendant␠of␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠the|␠the|␠the|2 1 2 2
2|␠claim␠was␠not␠barred|␠defendant|␠of|␠the|␠and|2 1 2 2
3|␠by␠the␠statute␠of|␠the|␠the|␠the|␠the|1 1 2 2

 offplan ␠that␠that␠the␠that · ␠property␠was␠the␠was · ␠the␠property␠the␠and

 swap ␠that␠the␠the␠the · ␠defendant␠of␠the␠and · ␠the␠the␠the␠the

 flip ␠that␠the␠the␠the · ␠defendant␠of␠the␠and · ␠the␠the␠the␠the

 cut ␠that␠the␠the, · ␠the␠is␠were␠was · ␠noted,,

### C8902 ␠that␠thats's␠a␠thes␠was␠a␠the,'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠that|s|'s|1 1 1 1
2|␠claim␠was␠not␠barred|␠a|␠the|s|␠was|1 1 1 1
3|␠by␠the␠statute␠of|␠a|␠the|,|'s|1 1 1 1

 offplan ␠that␠that␠that␠that · ␠was␠the␠was␠was · ␠a␠the,␠was

 swap ␠that␠thats's · ␠a␠thes␠was · ␠a␠the,'s

 flip ␠that␠thats's · ␠a␠thes␠was · ␠a␠the,'s

 cut ␠that␠thats's · ␠a␠wass␠was · ␠a,s's

### D8901 ␠that␠the␠the␠the␠plaintiff␠the␠the␠the␠defendant␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠the|␠the|␠the|1 1 1 1
2|␠claim␠was␠not␠barred|␠plaintiff|␠the|␠the|␠the|1 1 1 1
3|␠by␠the␠statute␠of|␠defendant|␠the|␠the|␠the|1 1 1 1

 offplan ␠that␠that␠that␠that · ␠was␠property␠was␠was · ␠was␠the␠and␠and

 swap ␠that␠the␠the␠the · ␠plaintiff␠the␠the␠the · ␠defendant␠the␠the␠the

 flip ␠that␠the␠the␠the · ␠plaintiff␠the␠the␠the · ␠defendant␠the␠the␠the

 cut ␠that␠the␠the, · ␠the,␠of␠of · ␠the,,,

### D8902 ␠that␠but␠the␠of␠the␠but␠the␠of␠the␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠but|␠the|␠of|4 3 1 1
2|␠claim␠was␠not␠barred|␠the|␠but|␠the|␠of|4 3 1 1
3|␠by␠the␠statute␠of|␠the|␠but|␠the|␠of|3 3 3 1

 offplan ␠that␠the␠that␠that · ␠the␠the␠was␠was · ␠not␠a␠was␠was

 swap ␠that␠but␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 flip ␠that␠but␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 cut ␠that␠the␠the␠of · ␠the␠of␠the␠of · ␠the␠of␠of␠of

### E8901 ␠that␠the␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|␠the|␠the|␠the|2 1 1 1
2|␠claim␠was␠not␠barred|␠|␠the|␠the|␠the|2 1 1 1
3|␠by␠the␠statute␠of|␠|␠the|␠the|␠the|2 3 1 1

 offplan ␠that␠that␠that␠the · ␠property␠property␠was␠the · ␠property␠property␠of␠the

 swap ␠that␠the␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 flip ␠that␠the␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 cut ␠thatly␠the␠of · ␠the␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠that,␠law,␠and␠the␠law,␠are␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠that␠the␠defendant's|␠that|,|␠law|,|1 1 1 1
2|␠claim␠was␠not␠barred|␠and|␠the|␠law|,|4 1 1 1
3|␠by␠the␠statute␠of|␠are|␠the|␠a|,|3 1 1 1

 offplan ␠that1␠law, · ␠the␠the␠law, · ␠is␠the␠law,

 swap ␠that,␠law, · ␠and␠the␠law, · ␠are␠the␠a,

 flip ␠that,␠law, · ␠and␠the␠law, · ␠are␠the␠a,

 cut ␠that,␠law, · ␠and,␠law, · ␠are,␠law,

## 96 train-s2657 

输入 他著有四部不同文體的詩歌作品 

原生 ，其中哪一部是他的代表作？↵A.␠ 

原文 ，其中包括短詩、警句以及抒情詩等

### A8901 ，包括，《《，，，。。。。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|包括|，|《|4 4 4 4
2|是他的代表作|《|，|，|，|3 4 4 4
3|？↵A.␠|。|。|。|。|4 4 4 4

 offplan ，包括，《 · 詩》》》 · 《》》《

 swap ，包括，， · ，，，， · ，詩，。

 cut ，連,， · ，，,， · ，為,，

### A8902 ，，《詩歌歌詩詩歌》詩詩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|，|《|詩|3 3 3 2
2|是他的代表作|歌|歌|詩|詩|2 3 2 2
3|？↵A.␠|歌|》|詩|詩|2 3 2 2

 offplan ，，《詩 · 歌歌》詩 · 歌歌「詩

 swap ，，《詩 · 歌歌《詩 · 歌》詩詩

 cut ，，,詩 · 歌，，詩 · 歌，，詩

### B8901 ，《詩詩》》》》》的詩詩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|《|詩|詩|3 3 1 1
2|是他的代表作|》|》|》|》|3 1 1 1
3|？↵A.␠|》|的|詩|詩|1 1 1 1

 offplan ，《，詩 · 歌，》，詩 · 歌。詩詩

 swap ，《詩詩 · 》》》》 · 》的詩詩

 flip ，《詩詩 · 》》》》 · 》的詩詩

 cut ，到os · ，的oo · ，的oo

### B8902 ，為，詩，歌，詩歌歌，詩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|為|，|詩|1 1 1 1
2|是他的代表作|，|歌|，|詩|2 1 1 1
3|？↵A.␠|歌|歌|，|詩|2 1 1 1

 offplan ，《「詩 · 歌歌」」 · ，「「「

 swap ，為，詩 · 歌歌，詩 · 歌歌，詩

 flip ，為，詩 · 歌歌，詩 · 歌歌，詩

 cut ，,,, · ,,,, · 。,,,

### C8901 ，《22》》》》《《，《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|《|2|2|2 2 2 2
2|是他的代表作|》|》|》|》|2 2 2 2
3|？↵A.␠|《|《|，|《|2 2 2 2

 offplan ，《␠␠ · 》，␠， · ␠《␠和

 swap ，《2後 · 》》》》 · 《《2《

 flip ，《22 · 》》》》 · 《《，《

 cut ，,,1 · 9，,, · 1,,,

### C8902 ，包括，，，，，，，其中，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|包括|，|，|1 1 1 1
2|是他的代表作|，|，|，|，|1 1 1 1
3|？↵A.␠|，|其中|，|，|1 1 1 1

 offplan ，《，, · 》》》》 · 》《了，

 swap ，包括，， · ，，，， · ，其中，，

 flip ，包括，， · ，，，， · ，其中，，

 cut ，為，, · ，,，， · ，，，，

### D8901 ，《，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|《|，|，|1 1 1 1
2|是他的代表作|，|，|，|，|1 1 1 1
3|？↵A.␠|，|，|，|，|1 1 1 1

 offplan ，包括《《 · 》》》》 · 》《《《

 swap ，《，， · ，《，， · ，，，，

 flip ，《，， · ，，，， · ，，，，

 cut ，，，, · ，，，, · ，，，,

### D8902 ，《，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|《|，|，|1 1 1 1
2|是他的代表作|，|，|，|，|1 1 1 1
3|？↵A.␠|，|，|，|，|1 1 1 1

 offplan ，《，， · 》》，， · 其中《，，

 swap ，《，， · ，，，， · ，，，，

 flip ，《，， · ，，，， · ，，，，

 cut ，，,, · ，，,, · ，，,,

### E8901 ，並，並在，，詩歌，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|並|，|並|3 3 3 3
2|是他的代表作|在|，|，|詩|3 3 3 3
3|？↵A.␠|歌|，|，|，|3 3 3 3

 offplan ，《，， · 》詩《， · 》》，《

 swap ，並，並 · 在，，詩 · 歌，，，

 flip ，並，並 · 在，，詩 · 歌，，，

 cut ，，，, · ，，，， · ，，，，

### E8902 ，《《「《《《《《《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中哪一部|，|《|《|「|1 3 1 1
2|是他的代表作|《|《|《|《|3 1 1 1
3|？↵A.␠|《|《|《|《|3 1 1 1

 offplan ，詩,, · ␠詩,, · ␠詩,,

 swap ，《《「 · 《《《《 · 《《《《

 flip ，《《「 · 《《《《 · 《《《《

 cut ，,., · ,,,, · 在,,,

## 1 GUM_textbook_evoethics-26 

输入 Both Ruse’s and Street’s arguments rely on the idea that we should only accept that something exists 

原生 ␠if␠it␠can␠be␠observed.␠This␠is␠a␠very␠strong␠assumption 

原文 ␠if␠it␠plays␠an␠indispensable␠explanatory␠role␠and␠there␠are␠means␠to

### A8901 ␠if␠because.␠and␠that␠that␠that␠that␠is␠is␠is␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠because|.|␠and|3 4 4 3
2|␠observed.␠This␠is|␠that|␠that|␠that|␠that|3 4 4 4
3|␠a␠very␠strong␠assumption|␠is|␠is|␠is|␠that|4 4 4 3

 offplan ␠if␠if␠if␠if · ␠if␠believe␠is␠and · ␠not␠that.␠we

 swap ␠if␠if,␠the · ␠idea␠is␠is␠that · ␠we␠world.␠the

 cut ␠if␠(.. · ␠is.␠is. · ␠true...

### A8902 ␠if␠the␠if␠if␠it␠is␠make␠it.␠the␠that␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠the|␠if|␠if|3 3 3 1
2|␠observed.␠This␠is|␠it|␠is|␠make|␠it|3 1 3 1
3|␠a␠very␠strong␠assumption|.|␠the|␠that|␠the|3 1 3 1

 offplan ␠if␠the␠if␠if · ␠it␠is␠is␠is · ␠a␠theis,

 swap ␠if␠if␠if␠if · ␠it␠it␠if␠it · ␠if␠Ifif␠it

 cut ␠if␠question,es · ␠are␠is,es · ,.,es

### B8901 ␠if␠that␠that␠that␠thing␠that␠is␠that␠exists␠that␠that␠exists 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠that|␠that|␠that|3 3 4 4
2|␠observed.␠This␠is|␠thing|␠that|␠is|␠that|4 3 4 4
3|␠a␠very␠strong␠assumption|␠exists|␠that|␠that|␠exists|4 3 4 4

 offplan ␠if␠if.␠Street · ’s␠that,␠Street · ’s␠that,␠Street

 swap ␠if␠that,␠that · ␠thing␠that␠that␠that · ␠thing␠is␠is␠that

 flip ␠if␠that␠that␠that · ␠thing␠that␠is␠that · ␠is␠that␠to␠that

 cut ␠if␠that␠that␠to · ␠is␠to␠that␠that · .␠that␠that’s

### B8902 ␠if␠that,␠that,␠it,␠we.␠it,␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠that|,|␠that|2 1 1 1
2|␠observed.␠This␠is|,|␠it|,|␠we|2 1 1 1
3|␠a␠very␠strong␠assumption|.|␠it|,|␠that|2 1 1 1

 offplan ␠if␠that␠if␠if · ␠is␠is␠is␠But · ␠R␠Street␠Street␠Street

 swap ␠if␠that,␠that · ,␠it,␠we · ,␠it,␠that

 flip ␠if␠that,␠that · ,␠it,␠we · .␠it,␠that

 cut ␠if␠that,’s · ␠evidence␠is,’s · .␠evidence.’s

### C8901 ␠if␠the␠the␠if␠it␠evidence␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠the|␠the|␠if|2 1 2 2
2|␠observed.␠This␠is|␠it|␠evidence|␠the|␠and|1 1 2 2
3|␠a␠very␠strong␠assumption|␠the|␠the|␠the|␠and|2 1 1 2

 offplan ␠if␠the␠the␠and · ␠the␠of␠that␠that · ␠thing␠be␠the␠is

 swap ␠if␠the␠the␠and · ␠the␠evidence␠the␠and · ␠the␠the␠the␠and

 flip ␠if␠the␠the␠and · ␠the␠evidence␠the␠and · ␠the␠the␠the␠and

 cut ␠if␠by␠the. · ␠Thisr␠are. · ␠The...

### C8902 ␠if␠because,’s␠evidence␠thes’s␠evidence␠thats’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠because|,|’s|1 1 1 1
2|␠observed.␠This␠is|␠evidence|␠the|s|’s|1 1 1 1
3|␠a␠very␠strong␠assumption|␠evidence|␠that|s|’s|1 1 1 1

 offplan ␠if␠because␠if’s · ␠true␠and␠a’s · ␠true␠that.’s

 swap ␠if␠because,’s · ␠evidence␠thes’s · ␠evidence␠thats’s

 flip ␠if␠because,’s · ␠evidence␠thes’s · ␠evidence␠iss’s

 cut ␠ifcs’s · ␠evidence␠iss’s · ␠evidence.s’s

### D8901 ␠if␠the␠the␠if␠it␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠the|␠the|␠if|1 1 1 1
2|␠observed.␠This␠is|␠it|␠the|␠the|␠the|1 1 1 1
3|␠a␠very␠strong␠assumption|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠if␠if␠because␠if · ␠if␠can␠and␠and · ␠and␠evidence␠and␠and

 swap ␠if␠the␠the␠if · ␠it␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠if␠the␠the␠if · ␠it␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠if␠the␠the, · ␠in␠the␠of␠of · ␠the,␠the␠of

### D8902 ␠if␠if␠if␠of␠it␠is␠we␠it␠is␠but␠we␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠if|␠if|␠of|3 1 1 1
2|␠observed.␠This␠is|␠it|␠is|␠we|␠it|3 3 3 1
3|␠a␠very␠strong␠assumption|␠is|␠but|␠we|␠of|3 1 1 1

 offplan ␠if␠if␠We’s · ␠evidence␠is␠is␠can · ␠be␠true␠true␠be

 swap ␠if␠if␠if␠of · ␠it␠it␠we␠it · ␠is␠but␠we␠of

 flip ␠if␠if␠if␠of · ␠it␠it␠we␠it · ␠is␠but␠we␠of

 cut ␠if␠the␠we␠believe · ␠it␠the␠we␠believe · ␠it␠this␠we␠believe

### E8901 ␠if␠the␠the␠the␠evidence␠the␠the␠the␠evidence␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠the|␠the|␠the|3 3 3 3
2|␠observed.␠This␠is|␠evidence|␠the|␠the|␠the|3 3 3 3
3|␠a␠very␠strong␠assumption|␠evidence|␠the|␠the|␠the|3 3 3 3

 offplan ␠if␠if␠if␠if · ␠it␠evidence␠is␠the · ␠evidence␠evidence.␠the

 swap ␠if␠the␠the␠the · ␠evidence␠the␠the␠the · ␠evidence␠the␠the␠the

 flip ␠if␠the␠the␠the · ␠evidence␠the␠the␠the · ␠evidence␠the␠the␠the

 cut ␠ifly,, · ␠andling.. · ␠R␠and␠of␠of

### E8902 ␠if␠the␠a,␠b␠that␠a␠a␠is␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠if␠it␠can␠be|␠if|␠the|␠a|,|1 1 1 1
2|␠observed.␠This␠is|␠b|␠that|␠a|␠a|1 1 1 1
3|␠a␠very␠strong␠assumption|␠is|␠a|␠a|,|1 1 1 1

 offplan ␠if␠theically␠if · ␠it␠the␠is, · ␠and␠that␠is,

 swap ␠if␠the␠a, · ␠b␠that␠a␠a · ␠is␠a␠a,

 flip ␠if␠the␠a, · ␠b␠that␠a␠a · ␠is␠a␠a,

 cut ␠if,␠a, · ␠it,␠a, · ␠or,␠a,

## 2 GUM_interview_stardust-37 

输入 Stardust @ home is a highly distributed project using a "Virtual Microscope" 

原生 ␠to␠analyze␠the␠data␠from␠the␠Stardust␠spacecraft.␠The␠project 

原文 ␠that␠is␠written␠in␠html␠and␠javascript␠and␠runs␠on␠most␠browsers

### A8901 ␠to␠to␠to␠to␠observe␠the␠the␠the␠dust.␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠to|␠to|␠to|3 3 4 3
2|␠from␠the␠Stardust|␠observe|␠the|␠the|␠the|3 4 4 3
3|␠spacecraft.␠The␠project|␠dust|.|␠of|␠the|3 4 4 3

 offplan ␠to␠be␠to␠to · ␠the␠the␠the␠the · ␠.␠of␠the

 swap ␠to␠the.␠and · ␠a␠to␠the␠the · .↵↵␠to␠of␠the

 cut ␠to␠the␠to␠to · ␠collect␠the␠the. · ␠The␠the␠of␠of

### A8902 ␠to␠create␠a␠a␠␠image␠a␠the␠␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠create|␠a|␠a|1 1 1 1
2|␠from␠the␠Stardust|␠|␠image|␠a|␠the|1 1 1 1
3|␠spacecraft.␠The␠project|␠|␠of|␠of|␠the|3 1 3 1

 offplan ␠to␠create␠to␠The · ␠␠a␠image␠of · ␠the␠The␠The␠the

 swap ␠to␠create␠for␠to · ␠␠image␠a␠the · ␠␠of␠of␠the

 cut ␠to␠to␠to. · ␠The␠is,. · ,␠is,,

### B8901 ␠to␠the␠to␠that␠it␠the␠to␠the␠to␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠the|␠to|␠that|4 3 4 4
2|␠from␠the␠Stardust|␠it|␠the|␠to|␠the|4 4 4 4
3|␠spacecraft.␠The␠project|␠to|␠to|␠to|␠to|4 4 4 4

 offplan ␠to␠the.␠to · ␠the␠project␠the␠the · ␠project␠to␠to␠project

 swap ␠to␠the␠to␠that · ␠it␠the␠to␠the · ␠to␠to␠to␠to

 flip ␠to␠the␠to␠that · ␠it␠the␠to␠the · ␠to␠to␠to␠to

 cut ␠to␠to␠to␠to · ␠the␠too␠to · ␠to␠too␠to

### B8902 ␠to␠the,␠a␠␠of,␠a␠,,␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠the|,|␠a|1 1 1 1
2|␠from␠the␠Stardust|␠|␠of|,|␠a|2 1 1 1
3|␠spacecraft.␠The␠project|␠|,|,|␠a|2 1 1 1

 offplan ␠to␠create␠to␠To · ␠create␠image,␠A · ␠virtual0,␠a

 swap ␠to␠the,␠a · ␠␠of,␠a · ,␠the,␠a

 flip ␠to␠the,␠a · ␠,,␠a · ␠,,␠a

 cut ␠to␠virtual,␠project · .,,␠and · ,,,␠of

### C8901 ␠to␠the␠the␠and␠a␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠the|␠the|␠and|2 2 2 2
2|␠from␠the␠Stardust|␠a|␠the|␠the|␠and|2 2 2 2
3|␠spacecraft.␠The␠project|␠the|␠the|␠the|␠and|2 2 2 2

 offplan ␠to␠the␠the␠and · ␠a␠the␠to␠and · ␠to␠The␠the␠The

 swap ␠to␠the␠the␠and · ␠to␠of␠the␠and · ␠of␠the␠the␠and

 flip ␠to␠the␠the␠and · ␠to␠of.␠and · ␠to␠the.␠and

 cut ␠to␠the␠the␠system · .␠of.. · ␠The...

### C8902 ␠to␠tos␠software..,␠members␠of␠the␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠to|s|␠software|1 1 1 1
2|␠from␠the␠Stardust|.|.|,|␠members|1 1 1 1
3|␠spacecraft.␠The␠project|␠of|␠the|␠a|␠to|1 1 1 1

 offplan ␠to␠a␠a␠software · ␠that␠a␠to␠that · ␠a␠the␠a␠to

 swap ␠to␠tos␠software · .␠Thes␠members · ␠of␠the␠a␠to

 flip ␠to␠tos␠software · ..,␠members · ␠of␠the␠a␠a

 cut ␠to,s's · ,,s's · ,,s's

### D8901 ␠to␠the␠the␠and␠a␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠the|␠the|␠and|1 1 1 1
2|␠from␠the␠Stardust|␠a|␠the|␠the|␠the|1 1 1 1
3|␠spacecraft.␠The␠project|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠to␠the␠which␠to · ␠analyze␠the␠the␠and · ␠the␠of␠of␠the

 swap ␠to␠the␠the␠and · ␠a␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠to␠the␠the␠and · ␠a␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠to␠the␠the, · ␠a␠the␠of␠of · ␠the␠the␠the␠of

### D8902 ␠to␠create␠to␠of␠a␠a␠images␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠create|␠to|␠of|1 1 1 1
2|␠from␠the␠Stardust|␠a|␠a|␠images|␠of|1 1 1 1
3|␠spacecraft.␠The␠project|␠the|␠of|␠the|␠of|3 1 1 1

 offplan ␠to␠create␠The␠can · ␠be␠a␠images␠a · ␠user␠a␠from␠to

 swap ␠to␠create␠to␠of · ␠a␠a␠images␠of · ␠the␠of␠the␠of

 flip ␠to␠create␠to␠of · ␠a␠a␠images␠of · ␠the␠of␠the␠of

 cut ␠to␠the␠to␠can · ␠be␠the␠the␠of · ␠the␠the␠the␠of

### E8901 ␠to␠and␠to␠the␠"␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠and|␠to|␠the|3 3 3 3
2|␠from␠the␠Stardust|␠"|␠the|␠the|␠the|3 3 3 3
3|␠spacecraft.␠The␠project|␠the|␠the|␠the|␠the|3 3 3 3

 offplan ␠to␠and␠to␠to · ␠the␠the␠the␠the · ␠the␠and.␠the

 swap ␠to␠and␠to␠the · ␠"␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠to␠and␠to␠the · ␠"␠the␠the␠the · ␠the␠and␠the␠the

 cut ␠to␠and.␠of · ␠the␠and.␠of · ␠the␠and..

### E8902 ␠to␠a␠a␠a␠large␠of␠a␠a␠large␠of␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠analyze␠the␠data|␠to|␠a|␠a|␠a|1 1 1 1
2|␠from␠the␠Stardust|␠large|␠of|␠a|␠a|1 1 1 1
3|␠spacecraft.␠The␠project|␠large|␠of|␠a|␠a|1 1 1 1

 offplan ␠to␠a␠a␠to · ␠a␠a␠a␠a · ␠a␠a␠a␠a

 swap ␠to␠a␠a␠a · ␠large␠of␠a␠a · ␠large␠of␠a␠a

 flip ␠to␠a␠a␠a · ␠large␠of␠a␠a · ␠large␠of␠a␠a

 cut ␠technology␠of␠a, · ␠which,␠a, · ␠is,␠a,

## 3 GUM_bio_padalecki-35 

输入 On October 10, 2011, 

原生 ␠the␠18th␠National␠Congress␠of␠the␠Communist␠Party␠of 

原文 ␠the␠couple␠announced␠that␠they␠were␠expecting␠their␠first␠child␠together.

### A8901 ␠the␠company,,␠and␠the,,␠and␠were,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠company|,|,|3 3 4 3
2|th␠National␠Congress␠of|␠and|␠the|,|,|3 3 4 3
3|␠the␠Communist␠Party␠of|␠and|␠were|,|␠the|3 4 4 1

 offplan ␠the␠company,␠the · ␠largest,,␠and · ␠the␠company,␠the

 swap ␠the␠company,, · ␠and␠the,␠the · ,,,␠the

 cut ␠the␠ch␠the, · ␠the␠c␠of, · ␠the␠c␠of,

### A8902 ␠the␠Chinese␠the␠the␠␠was␠made␠the␠first␠in␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠Chinese|␠the|␠the|1 1 1 1
2|th␠National␠Congress␠of|␠|␠was|␠made|␠the|3 1 1 1
3|␠the␠Communist␠Party␠of|␠first|␠in|␠the|␠the|3 1 1 1

 offplan ␠the␠Chinese␠company␠was · ␠a␠aa␠a · ␠new␠new␠policy␠policy

 swap ␠the␠company␠the␠the · ␠␠was␠Shanghai␠the · ␠␠in␠Shanghai␠the

 cut ␠the␠was␠thea · ...a · ...a

### B8901 ␠the␠was␠was␠was␠the␠to␠to␠the␠␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠was|␠was|␠was|3 4 4 4
2|th␠National␠Congress␠of|␠the|␠to|␠to|␠the|3 3 4 4
3|␠the␠Communist␠Party␠of|␠|␠to|␠to|␠to|4 3 4 4

 offplan ␠the␠company␠was␠was · ␠awarded␠the␠to␠the · ␠␠for␠award␠award

 swap ␠the␠was␠was␠was · ␠the␠to␠to␠the · ␠␠to␠to␠to

 flip ␠the␠was␠was␠was · ␠the␠to␠to␠the · ␠␠to␠to␠to

 cut ␠the某␠to␠was · ␠a的o␠to · ␠the的o's

### B8902 ␠the␠the,␠a,␠the,␠a,␠the,␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠the|,|␠a|2 2 2 1
2|th␠National␠Congress␠of|,|␠the|,|␠a|2 2 2 1
3|␠the␠Communist␠Party␠of|,|␠the|,|␠a|2 2 2 1

 offplan ␠the␠wasthe␠was · ␠held␠The␠held␠a · ␠meeting␠to␠conference␠was

 swap ␠the␠the,␠a · ,␠the,␠a · ,␠the,␠a

 flip ␠the␠the,␠a · ,␠the,␠a · ,␠the,␠a

 cut ␠the␠was,␠of · ␠the,,␠of · ,,,␠of

### C8901 ␠the␠company␠the␠the␠company␠was␠the␠the␠company␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠company|␠the|␠the|2 1 1 2
2|th␠National␠Congress␠of|␠company|␠was|␠the|␠the|2 1 2 2
3|␠the␠Communist␠Party␠of|␠company|␠the|␠the|␠the|2 1 2 2

 offplan ␠the␠company␠the␠the · ␠␠was␠the␠the · ␠␠the␠the␠the

 swap ␠the␠company␠the␠the · ␠company␠was␠the␠the · ␠company␠the␠the␠the

 flip ␠the␠company␠the␠the · ␠company␠the␠the␠the · ␠company␠of␠the␠the

 cut ␠theu␠the, · ␠the␠of␠the, · ␠the␠of␠the,

### C8902 ␠the␠memberss␠members␠of␠the␠a␠life␠of␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠members|s|␠members|4 1 1 1
2|th␠National␠Congress␠of|␠of|␠the|␠a|␠life|1 1 1 1
3|␠the␠Communist␠Party␠of|␠of|␠the|␠a|,|1 1 1 1

 offplan ␠the␠a␠the␠was · ␠held␠the␠the␠was · ␠a␠the␠a␠award

 swap ␠the␠memberss␠members · ␠of␠the␠a␠life · ␠of␠the␠a,

 flip ␠the␠memberss␠members · ␠of␠the␠a␠life · ␠of␠the␠a,

 cut ␠the␠was,␠members · ␠ofeds␠members · ␠of␠thes,

### D8901 ␠the␠company␠the␠the␠United␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠company|␠the|␠the|1 1 1 1
2|th␠National␠Congress␠of|␠United|␠the|␠the|␠the|1 1 1 1
3|␠the␠Communist␠Party␠of|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠first␠the␠the · ␠first␠the␠of␠the · ␠Chinese␠in␠the␠the

 swap ␠the␠company␠the␠the · ␠United␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠company␠the␠the · ␠United␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the,␠of, · ␠the,,, · ␠and,,,

### D8902 ␠the␠the␠the␠of␠the␠was␠of␠of␠the␠was␠was␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠the|␠the|␠of|4 1 1 1
2|th␠National␠Congress␠of|␠the|␠was|␠of|␠of|3 1 1 1
3|␠the␠Communist␠Party␠of|␠the|␠was|␠was|␠of|3 1 1 1

 offplan ␠the␠Chinese␠China␠at · ␠the␠announced␠conference␠was · ␠the␠China␠The␠to

 swap ␠the␠the␠the␠of · ␠the␠was␠of␠of · ␠the␠was␠was␠of

 flip ␠the␠the␠the␠of · ␠the␠was␠of␠of · ␠the␠was␠was␠of

 cut ␠the␠the␠the␠was · ␠held␠of␠was␠of · ␠the␠of␠of␠of

### E8901 ␠the␠was␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠was|␠the|␠the|2 3 1 1
2|th␠National␠Congress␠of|␠|␠the|␠the|␠the|3 1 1 1
3|␠the␠Communist␠Party␠of|␠|␠the|␠the|␠the|3 1 1 1

 offplan ␠the␠company␠released, · ␠"␠and␠the␠the · ␠company␠and,␠the

 swap ␠the␠was␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 flip ␠the␠was␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 cut ␠the␠and␠of1 · .␠and␠of␠of · 1␠were␠of␠of

### E8902 ␠the␠the␠a␠a␠a␠a␠a␠a␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠18|␠the|␠the|␠a|␠a|4 1 1 1
2|th␠National␠Congress␠of|␠a|␠a|␠a|␠a|1 1 1 1
3|␠the␠Communist␠Party␠of|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠the␠the␠was, · ␠the␠the.␠the · ␠the↵␠was,

 swap ␠the␠the␠a␠a · ␠a␠a␠a␠a · ␠a␠a␠a␠a

 flip ␠the␠the␠a␠a · ␠a␠a␠a␠a · ␠a␠a␠a␠a

 cut ␠the,␠a, · ␠was,␠a, · ␠a,␠a,

## 4 GUM_vlog_pregnant-29 

输入 I mean you, you feel quite bad when you feel like that, because it's such a happy 

原生 ␠time,␠and␠you're␠not␠able␠to␠do␠anything␠about␠it 

原文 ␠thing␠and␠now,␠you␠know,␠I␠–␠you␠know,

### A8901 ␠time,.,␠but␠and..,␠you␠is␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|␠time|,|.|,|4 4 4 4
2|'re␠not␠able␠to|␠but|␠and|.|.|3 4 4 4
3|␠do␠anything␠about␠it|,|␠you|␠is|␠to|3 4 4 4

 offplan ,,.␠you · ␠know␠to␠to. · ␠I...

 swap ␠time,.␠you · ␠know␠to.. · ␠you␠you.␠to

 cut ␠time,,, · ␠and,:, · ␠can,:,

### A8902 ,␠thatyou␠you␠feel␠you␠feeling␠you␠feel␠you␠happy␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|,|␠that|you|␠you|3 1 1 1
2|'re␠not␠able␠to|␠feel|␠you|␠feeling|␠you|3 1 3 1
3|␠do␠anything␠about␠it|␠feel|␠you|␠happy|␠you|3 1 3 1

 offplan ,␠thatyou, · ␠you␠you␠you␠you · ␠you␠you␠happy␠you

 swap ,␠toyou␠you · ,␠that␠feeling␠you · ,␠you␠feeling␠you

 cut ,↵↵␠you, · ␠you␠you␠you, · ␠you␠you␠you,

### B8901 ,,␠to␠you,␠you␠that␠you␠feel␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|,|,|␠to|␠you|4 4 4 4
2|'re␠not␠able␠to|,|␠you|␠that|␠you|4 4 4 4
3|␠do␠anything␠about␠it|␠feel|␠you|␠you|␠you|4 4 4 4

 offplan ,,␠and␠you · ␠know␠just,␠you · ␠know␠you,␠you

 swap ,,␠to␠you · ,␠you␠that␠you · ␠feel␠you␠you␠you

 flip ,,␠to␠you · ,␠you␠that␠you · ␠feel␠you␠you␠you

 cut ,,␠you␠you · ␠feel␠you␠you␠you · ␠feel␠you␠you␠you

### B8902 ,␠that,␠you␠know␠you,␠you␠feel␠you,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|,|␠that|,|␠you|2 1 1 1
2|'re␠not␠able␠to|␠know|␠you|,|␠you|1 1 1 1
3|␠do␠anything␠about␠it|␠feel|␠you|,|␠you|2 1 1 1

 offplan ␠feeling␠that↵↵␠you · ␠feel␠feel␠feel␠feel · ␠feel↵↵↵␠feeling

 swap ,␠that,␠you · ␠know␠you,␠you · ␠feel␠you␠you␠you

 flip ,␠that,␠you · ␠know␠you,␠you · ␠feel␠you,␠you

 cut ,,,, · ␠and,,'s · ,,,'s

### C8901 ␠feeling␠you␠you␠and␠your␠other␠you␠and␠your␠other␠your␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|␠feeling|␠you|␠you|␠and|3 3 1 1
2|'re␠not␠able␠to|␠your|␠other|␠you|␠and|3 1 1 1
3|␠do␠anything␠about␠it|␠your|␠other|␠your|␠and|3 1 1 1

 offplan ␠feeling.␠you␠and · ␠your␠people␠you␠and · ␠your␠relationship␠you␠and

 swap ␠feeling␠you␠you␠and · ␠your␠other␠you␠and · ␠your␠other␠your␠and

 flip ␠feeling␠you␠you␠and · ␠your␠other␠your␠and · ␠your␠other␠your␠and

 cut ,,,, · ␠and,,, · ␠and,,,

### C8902 ,,,,,,,,,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|,|,|,|,|1 1 1 1
2|'re␠not␠able␠to|,|,|,|,|1 1 1 1
3|␠do␠anything␠about␠it|,|,|,|,|1 1 1 1

 offplan ␠feeling␠that,, · ␠and␠a,, · ␠a␠a,,

 swap ,,,, · ,,,, · ,,,,

 flip ,,,, · ,,,, · ,,,,

 cut ,,,, · ,,,, · ,,␠day,

### D8901 ,␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|,|␠the|␠the|␠and|1 1 1 1
2|'re␠not␠able␠to|␠the|␠the|␠the|␠and|1 1 1 1
3|␠do␠anything␠about␠it|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ␠moment,␠and␠and · ␠you␠you␠you␠and · ␠you␠other␠you␠and

 swap ,␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ,␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 cut ,,,, · ,,,, · ,,,,

### D8902 ␠feeling␠you␠you␠of␠being␠you␠you␠of␠being␠you␠you␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|␠feeling|␠you|␠you|␠of|3 1 1 1
2|'re␠not␠able␠to|␠being|␠you|␠you|␠of|3 1 1 1
3|␠do␠anything␠about␠it|␠being|␠you|␠you|␠of|3 1 1 1

 offplan ␠feeling␠that↵↵␠feel · ␠like␠you␠you␠is · ␠not␠you␠you␠are

 swap ␠feeling␠you␠you␠of · ␠being␠you␠you␠of · ␠being␠you␠you␠of

 flip ␠feeling␠you␠you␠of · ␠being␠you␠you␠of · ␠being␠you␠you␠of

 cut ␠feeling␠I,␠feel · ␠like␠I␠you␠feel · ␠quite␠I␠you␠feel

### E8901 ,␠the␠you␠you,␠and␠the␠the␠the␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|,|␠the|␠you|␠you|3 3 1 1
2|'re␠not␠able␠to|,|␠and|␠the|␠the|3 3 1 1
3|␠do␠anything␠about␠it|␠the|␠and|␠the|␠the|3 3 1 1

 offplan ,␠and.␠you · ␠know␠the␠you. · ␠you␠the␠you.

 swap ,␠the␠you␠you · ,␠and␠the␠the · ␠the␠and␠the␠the

 flip ,␠the␠you␠you · ,␠and␠the␠the · ␠the␠and␠the␠the

 cut ,␠and,, · ␠and␠and,, · ␠and␠and,,

### E8902 ␠feeling␠you␠a,␠can␠you␠you␠you␠feel,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠time,␠and␠you|␠feeling|␠you|␠a|,|1 1 1 1
2|'re␠not␠able␠to|␠can|␠you|␠you|␠you|4 1 1 1
3|␠do␠anything␠about␠it|␠feel|,|␠a|,|1 1 1 1

 offplan ␠feeling␠the␠situation, · ␠you␠you↵↵, · ␠you␠you␠what␠you

 swap ␠feeling␠you␠a, · ␠you␠you␠you␠you · ␠you␠you␠a,

 flip ␠feeling␠you␠a, · ␠can␠you␠you␠you · ␠feel,␠a,

 cut ␠feeling,␠a, · ␠a,␠a, · ␠a,␠a,

## 5 GUM_court_property-77 

输入 How were the plaintiffs supposed to -- what were they supposed to do when the notice gave no notice whatsoever 

原生 ?␠The␠plaintiffs␠were␠supposed␠to␠have␠been␠given␠a␠reasonable␠opportunity 

原文 ,␠as␠to␠how␠they␠were␠supposed␠to,␠what␠would␠happen

### A8901 ?␠and?␠the␠notice??␠the␠notice??␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠and|?|␠the|4 3 4 3
2|␠supposed␠to␠have␠been|␠notice|?|?|␠the|3 4 4 4
3|␠given␠a␠reasonable␠opportunity|␠notice|?|?|␠the|4 4 4 4

 offplan ?␠and?? · ␠What␠what?␠and · ???␠they

 swap ?␠and?␠the · ␠notice??␠the · ␠notice??␠the

 cut ???? · ?↵␠␠was␠to · ␠file␠th␠to␠to

### A8902 ?␠the␠they␠the␠plaintiffs␠that␠notice␠the␠notice␠was␠notice␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠the|␠they|␠the|3 3 3 1
2|␠supposed␠to␠have␠been|␠plaintiffs|␠that|␠notice|␠the|3 3 3 3
3|␠given␠a␠reasonable␠opportunity|␠notice|␠was|␠notice|␠the|3 3 3 3

 offplan ?␠the␠make␠the · ␠case␠questionmake␠the · ␠case:make␠case

 swap ?␠the?␠the · ?␠the␠make␠the · ?␠the␠make␠the

 cut ?␠was␠noticea · ␠supposed␠supposed␠noticea · ↵↵␠supposed␠noticea

### B8901 ?␠they␠to␠they␠were␠to␠to␠they␠were␠to␠to␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠they|␠to|␠they|3 4 4 4
2|␠supposed␠to␠have␠been|␠were|␠to|␠to|␠they|3 3 4 4
3|␠given␠a␠reasonable␠opportunity|␠were|␠to|␠to|␠they|3 3 4 4

 offplan ?␠they?␠the · ␠plaintiffs␠court?␠company · ?␠the?↵↵?↵↵

 swap ?␠they␠to␠they · ␠were␠to␠to␠they · ␠were␠to␠to␠they

 flip ?␠they␠to␠they · ␠were␠to␠to␠they · ␠were␠to␠to␠they

 cut ?␠to␠the␠to · ␠the␠that␠the␠to · ␠the␠to␠the␠to

### B8902 ?␠they,␠they␠were␠been,␠they␠were␠to,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠they|,|␠they|1 1 1 1
2|␠supposed␠to␠have␠been|␠were|␠been|,|␠they|2 1 1 1
3|␠given␠a␠reasonable␠opportunity|␠were|␠to|,|␠they|2 1 1 1

 offplan ?␠the?␠but · ␠what␠been␠what␠the · ?what␠what␠what

 swap ?␠they,␠they · ␠were␠been,␠they · ␠were␠to,␠they

 flip ?␠they,␠they · ␠were␠been,␠they · ␠were␠to,␠they

 cut ??,␠of · ␠the␠of,␠of · ␠the␠of,␠of

### C8901 ?␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠the|␠the|␠and|2 2 2 2
2|␠supposed␠to␠have␠been|␠the|␠the|␠the|␠the|1 1 2 2
3|␠given␠a␠reasonable␠opportunity|␠the|␠the|␠the|␠the|2 1 2 2

 offplan ?␠and␠the␠and · ␠the␠they␠the␠and · ␠the␠the␠the␠and

 swap ?␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ?␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ?␠the?? · ␠Can,,, · ␠or,?,

### C8902 ?␠the␠the␠rights␠of␠the?␠were␠they␠thes␠rights 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠the|␠the|␠rights|1 1 1 1
2|␠supposed␠to␠have␠been|␠of|␠the|?|␠were|1 1 1 1
3|␠given␠a␠reasonable␠opportunity|␠they|␠the|s|␠rights|1 1 1 1

 offplan ?␠the␠the␠was · ␠supposed␠a␠a␠was · ␠a␠a␠a␠that

 swap ?␠the␠the␠rights · ␠of␠the?␠were · ␠they␠thes␠rights

 flip ?␠the␠the␠rights · ␠of␠the?␠were · ␠they␠thes␠rights

 cut ?␠wass's · ␠a␠wass␠v · .'ss's

### D8901 ?␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠the|␠the|␠and|1 1 1 1
2|␠supposed␠to␠have␠been|␠the|␠the|␠the|␠the|3 1 1 1
3|␠given␠a␠reasonable␠opportunity|␠the|␠the|␠the|␠the|3 1 1 1

 offplan ?␠the␠and␠and · ␠the␠the␠the␠to · ␠the␠the␠the␠the

 swap ?␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ?␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ?␠the?? · ?↵,␠were, · ␠the,,,

### D8902 ␠of␠the␠they␠of␠the␠they␠they␠of␠the␠they␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|␠of|␠the|␠they|␠of|3 3 3 1
2|␠supposed␠to␠have␠been|␠the|␠they|␠they|␠of|4 3 3 1
3|␠given␠a␠reasonable␠opportunity|␠the|␠they|␠they|␠of|3 3 3 1

 offplan ␠of␠the␠they␠of · ␠were␠they␠they␠were · ␠supposed␠they␠they␠of

 swap ␠of␠the␠they␠of · ␠the␠they␠they␠of · ␠the␠they␠they␠of

 flip ␠of␠the␠they␠of · ␠the␠they␠they␠of · ␠the␠they␠they␠of

 cut ?␠they␠they␠were · ␠they␠they␠they␠were · ␠they␠they␠they␠were

### E8901 ?␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠the|␠the|␠the|1 1 1 1
2|␠supposed␠to␠have␠been|␠the|␠the|␠the|␠the|2 3 1 1
3|␠given␠a␠reasonable␠opportunity|␠the|␠the|␠the|␠the|2 3 1 1

 offplan ?␠the␠the␠the · ␠the␠the?↵↵␠the · ␠the␠the↵↵␠the

 swap ?␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ?␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ?␠of␠of␠of · ␠the␠of␠of␠of · ␠of␠of␠of␠of

### E8902 ?␠the␠a,␠what,␠a,␠what,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|?␠The␠plaintiffs␠were|?|␠the|␠a|,|1 1 1 1
2|␠supposed␠to␠have␠been|␠what|,|␠a|,|1 1 1 1
3|␠given␠a␠reasonable␠opportunity|␠what|,|␠a|,|3 1 1 1

 offplan ?␠the?? · ?↵?␠law␠the · ?↵?␠law?

 swap ?␠the␠a, · ␠what,␠a, · ␠what,␠a,

 flip ?␠the␠a, · ␠what,␠a, · ␠what␠a␠a,

 cut ?,␠a, · ␠the,␠a, · ␠the,␠a,

## 6 GUM_letter_roomers-31 

输入 IF THINGS GET DESPERATE, I 'M WILLING TO SELL MY GREEK + 

原生 ␠CIVILIZATIONS␠+␠ALL␠THE␠OTHER␠THINGS␠+ 

原文 ␠ROMAN␠HISTORY␠NOTEBOOK␠CONTAINING␠SECTIONS␠AND␠MAP

### A8901 ␠C␠+.␠BOOK....␠I␠IN.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠C|␠+|.|␠BOOK|3 3 4 3
2|ATIONS␠+␠ALL␠THE|.|.|.|.|3 4 4 3
3|␠OTHER␠THINGS␠+|␠I|␠IN|.|.|3 4 4 3

 offplan ␠C␠AND.␠AND · ␠I␠AND.␠I · ␠AND␠NOT..

 swap ␠C␠+.␠TO · ␠I␠to.. · ␠I...

 cut ␠C␠H␠␠AND · ␠Can␠␠of. · ␠is␠␠␠to

### A8902 ␠C␠PHONE␠MAKE␠THE␠PHONE␠I␠MAKE␠I␠'␠AND␠MAKE␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠C|␠PHONE|␠MAKE|␠THE|3 1 3 1
2|ATIONS␠+␠ALL␠THE|␠PHONE|␠I|␠MAKE|␠I|3 3 3 3
3|␠OTHER␠THINGS␠+|␠'|␠AND|␠MAKE|␠I|3 3 3 3

 offplan ␠C␠TRY␠FREE, · ␠BUT␠TRYHERE␠me · ␠will0HERE,

 swap ␠C␠THE␠TRY␠I · ␠'␠I␠MAKE␠I · ␠'␠TRY␠MY␠THE

 cut ␠C↵↵:. · ␠↵↵:s · ::Greeks

### B8901 ␠␠TO␠to␠PHONE␠MY␠TO␠to␠PHONE␠MY␠I␠to␠PHONE 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠|␠TO|␠to|␠PHONE|3 3 3 3
2|ATIONS␠+␠ALL␠THE|␠MY|␠TO|␠to|␠PHONE|3 3 3 3
3|␠OTHER␠THINGS␠+|␠MY|␠I|␠to|␠PHONE|3 3 3 3

 offplan ␠␠␠I␠PHONE · ,␠PHONE.␠PHONE · .␠PHONE.␠PHONE

 swap ␠␠TO␠to␠PHONE · ␠MY␠TO␠to␠PHONE · ␠MY␠I␠to␠PHONE

 flip ␠␠TO␠to␠PHONE · ␠MY␠TO␠to␠PHONE · ␠MY␠I␠to␠PHONE

 cut ␠␠TO␠Is · land␠To␠I␠To · ␠T␠too␠To

### B8902 ␠1,␠AND␠I␠I,␠I,␠to,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠|1|,|␠AND|2 2 2 2
2|ATIONS␠+␠ALL␠THE|␠I|␠I|,|␠I|2 2 2 2
3|␠OTHER␠THINGS␠+|,|␠to|,|␠I|2 2 2 2

 offplan ␠11␠BUT · ␠I␠'␠I␠THIS · ,␠THE␠TO␠I

 swap ␠0,␠AND · ␠I␠I,␠I · ,␠to,␠I

 flip ␠1,␠AND · ␠I␠I,␠I · ,␠to,␠I

 cut ␠,,␠of · ␠course,,␠of · ␠course,,␠of

### C8901 ␠C0␠TO␠+000␠-␠G00␠- 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠C|0|␠TO|␠+|2 1 2 2
2|ATIONS␠+␠ALL␠THE|0|0|0|␠-|2 1 2 2
3|␠OTHER␠THINGS␠+|␠G|0|0|␠-|2 2 2 2

 offplan ␠C␠TO␠TO␠THE · ␠BEST.␠AND␠AND · ␠I␠THE␠I␠AND

 swap ␠C0␠TO␠THE · ␠BEST␠THE0␠AND · ␠I␠THE␠THE␠THE

 flip ␠C0␠TO␠THE · ␠BEST␠THE0␠THE · ␠WORLD␠THE0␠my

 cut ␠C␠+↵↵. · ␠-... · ␠-...

### C8902 ␠0␠A␠my␠␠bodys,␠I0,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠|0|␠A|␠my|3 1 1 1
2|ATIONS␠+␠ALL␠THE|␠|␠body|s|,|3 1 1 1
3|␠OTHER␠THINGS␠+|␠I|0|,|,|1 1 1 1

 offplan ␠C␠have␠FOR. · ␠I␠the.. · ␠I␠the␠a.

 swap ␠0␠A␠my · ␠␠s, · ␠I␠will,,

 flip ␠0␠A␠my · ␠ress, · ␠I0,,

 cut ␠kS, · ␠I,S, · ␠I,S,

### D8901 ␠C,␠AND␠ANDROID␠THE␠THE␠ANDY␠I␠THE␠AND 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠C|,|␠AND|␠AND|3 1 1 1
2|ATIONS␠+␠ALL␠THE|ROID|␠THE|␠THE|␠AND|3 1 1 1
3|␠OTHER␠THINGS␠+|Y|␠I|␠THE|␠AND|3 1 1 1

 offplan ␠EN+␠AND␠MY · ␠G␠G␠AND␠AND · ␠MY␠G␠AND␠AND

 swap ␠C,␠AND␠AND · ROID␠THE␠THE␠AND · ␠THE␠I␠THE␠AND

 flip ␠C,␠AND␠AND · ROID␠THE␠THE␠AND · ROID␠I␠THE␠AND

 cut ␠C,,, · ,,,, · ,,,,

### D8902 ␠I␠I␠FOR␠of␠THE␠I␠I␠of␠THE␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠I|␠I|␠FOR|␠of|3 3 3 1
2|ATIONS␠+␠ALL␠THE|␠THE|␠I|␠I|␠of|3 3 3 1
3|␠OTHER␠THINGS␠+|␠THE|␠I|␠I|␠of|3 3 3 1

 offplan ␠C␠CAN␠FOR␠FOR · ␠FREE␠I1, · ␠can␠WHAT␠WHAT␠can

 swap ␠I␠I␠TO␠of · ␠THE␠I␠I␠of · ␠THE␠I␠I␠of

 flip ␠I␠I␠TO␠of · ␠THE␠I␠I␠of · ␠THE␠I␠I␠of

 cut ␠I␠I␠TO, · ␠I␠I,, · ␠I␠I,,

### E8901 ␠␠AND␠FOR␠␠␠my␠the␠my␠␠and␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠|␠AND|␠FOR|␠|3 3 3 3
2|ATIONS␠+␠ALL␠THE|␠|␠my|␠the|␠my|3 3 3 1
3|␠OTHER␠THINGS␠+|␠|␠and|␠|␠|3 3 1 1

 offplan ␠C␠MED␠FOR␠ · 1␠money.␠the · ␠Greek␠and␠is␠

 swap ␠␠AND␠FOR␠ · ␠␠my␠the␠my · ␠␠and␠␠

 flip ␠␠AND␠FOR␠ · ␠␠my␠␠my · ␠␠and␠␠

 cut ␠␠and1. · ␠I␠and.. · ␠I␠and..

### E8902 ␠EN␠I␠I,␠BUT␠I␠A,␠I␠a␠I, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠CIVILIZ|␠EN|␠I|␠I|,|3 1 1 1
2|ATIONS␠+␠ALL␠THE|␠BUT|␠I|␠A|,|3 1 1 1
3|␠OTHER␠THINGS␠+|␠I|␠a|␠I|,|3 1 1 1

 offplan ␠EN1␠I, · ␠I␠I␠I␠I · ␠I␠I␠I,

 swap ␠EN␠I␠I, · ␠BUT␠I␠A, · ␠I␠a␠I,

 flip ␠EN␠I␠I, · ␠BUT␠I␠A, · ␠I␠a␠I,

 cut ␠EN.␠a, · ␠AND,␠a, · ␠I,␠A,

## 7 GUM_bio_padalecki-37 

输入 On December 22, 2013, Cortese gave 

原生 ␠a␠speech␠at␠the␠University␠of␠California,␠Berkeley,␠where␠he 

原文 ␠birth␠to␠their␠second␠son,␠Austin␠Shepherd␠"Shep"

### A8901 ␠a␠␠to␠the␠␠the,␠the␠..␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠|␠to|␠the|3 3 4 3
2|␠University␠of␠California,|␠|␠the|,|␠the|3 4 4 3
3|␠Berkeley,␠where␠he|␠|.|.|␠|3 4 4 3

 offplan ␠a␠␠to␠a · ␠␠group,␠the · ␠..,

 swap ␠a␠␠to␠the · ␠␠the,␠the · ␠␠.␠

 cut ␠a␠the␠to␠to · ␠the␠the␠of␠and · ␠the␠the␠of␠and

### A8902 ␠a␠a␠her␠a␠␠a␠lecture␠the␠in␠the␠she␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠a|␠her|␠a|1 1 1 1
2|␠University␠of␠California,|␠|␠a|␠lecture|␠the|1 1 1 1
3|␠Berkeley,␠where␠he|␠in|␠the|␠she|␠the|3 1 1 1

 offplan ␠a␠a␠her␠a · ␠␠a␠lecture's · ␠at␠the␠She␠the

 swap ␠a␠a␠her␠a · ␠␠a␠lecture␠the · ␠␠the␠she␠the

 cut ␠a␠a␠madee · ␠of␠to␠madee · ,␠and␠madee

### B8901 ␠a␠␠to␠the␠␠that␠to␠family.␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠|␠to|␠the|3 4 4 4
2|␠University␠of␠California,|␠|␠that|␠to|␠family|3 3 4 4
3|␠Berkeley,␠where␠he|.|␠to|␠to|␠to|3 3 4 4

 offplan ␠a␠␠a␠a · ␠lecture␠to␠to␠lecture · ␠to␠the.␠on

 swap ␠a␠␠to␠the · ␠␠that␠to␠family · .␠to␠to␠to

 flip ␠a␠␠to␠the · ␠␠that␠to␠family · .␠to␠to␠to

 cut ␠a␠to␠to␠to · ␠to␠too␠to · ␠to␠too␠to

### B8902 ␠a␠the,␠a,␠the,␠she,␠she,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠the|,|␠a|1 1 1 1
2|␠University␠of␠California,|,|␠the|,|␠she|2 2 2 1
3|␠Berkeley,␠where␠he|,|␠she|,|␠she|2 1 2 1

 offplan ␠birth␠first1␠a · ␠daughter␠baby␠baby␠child · .␠The␠What␠Cort

 swap ␠a␠the,␠a · ,␠the,␠she · ,␠she,␠she

 flip ␠a␠the,␠a · ,␠the,␠she · ,␠she,␠she

 cut ␠a␠the,␠a · ,,,␠of · ,,,'s

### C8901 ␠a␠a␠the␠his␠a␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠a|␠the|␠his|2 1 2 1
2|␠University␠of␠California,|␠a|␠the|␠the|␠and|2 1 2 2
3|␠Berkeley,␠where␠he|␠the|␠the|␠the|␠the|2 2 2 2

 offplan ␠a␠testimony␠the␠the · ␠Supreme␠of␠the␠the · ␠␠of␠the␠the

 swap ␠a␠a␠the␠his · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠a␠a␠the␠his · ␠a␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠ay␠to␠to · ␠the␠of␠the. · ␠the␠of␠of.

### C8902 ␠a␠a␠a␠a␠speech␠a␠to␠lecture␠a␠the␠a␠members 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠a|␠a|␠a|4 1 1 1
2|␠University␠of␠California,|␠speech|␠a|␠to|␠lecture|1 1 1 1
3|␠Berkeley,␠where␠he|␠a|␠the|␠a|␠members|1 1 1 1

 offplan ␠a␠$␠a␠a · ␠$␠a$␠presentation · ␠at␠the␠a␠The

 swap ␠a␠a␠a␠a · ␠speech␠a␠to␠lecture · ␠a␠the␠a␠members

 flip ␠a␠a␠a␠a · ␠speech␠a␠to␠lecture · ␠a␠the␠a␠members

 cut ␠aless␠a · ␠,s, · ␠to,s's

### D8901 ␠a␠first␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠first|␠the|␠the|1 1 1 1
2|␠University␠of␠California,|␠the|␠the|␠the|␠the|1 1 1 1
3|␠Berkeley,␠where␠he|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠a␠first␠a␠a · ␠lecture␠the␠and␠and · ␠the␠the␠the␠the

 swap ␠a␠first␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠a␠first␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠a␠a␠a␠de · ␠a,␠de␠de · ␠a,,␠de

### D8902 ␠a␠a␠the␠of␠the␠but␠the␠of␠the␠but␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠a|␠the|␠of|4 1 1 1
2|␠University␠of␠California,|␠the|␠but|␠the|␠of|3 1 1 1
3|␠Berkeley,␠where␠he|␠the|␠but|␠of|␠of|3 3 1 1

 offplan ␠a␠a␠a␠a · ␠lecture␠a␠lecture␠a · ␠a␠a␠The␠at

 swap ␠a␠a␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 flip ␠a␠a␠the␠of · ␠the␠but␠the␠of · ␠the␠of␠of␠of

 cut ␠a.␠the␠a · .... · ␠the...

### E8901 ␠a␠and␠the␠the␠␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠and|␠the|␠the|2 3 1 1
2|␠University␠of␠California,|␠|␠the|␠the|␠the|3 3 1 1
3|␠Berkeley,␠where␠he|␠the|␠the|␠the|␠the|3 1 1 1

 offplan ␠a␠and␠a␠the · ␠following␠and.␠the · ␠and␠and.␠the

 swap ␠a␠and␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠a␠and␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠a␠and11 · 0␠and1␠of · ␠a␠and11

### E8902 ␠a␠␠a,␠lecture␠a␠a,␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠speech␠at␠the|␠a|␠|␠a|,|1 1 1 1
2|␠University␠of␠California,|␠lecture|␠a|␠a|,|1 1 1 1
3|␠Berkeley,␠where␠he|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠birth␠␠a␠a · ␠baby␠baby., · ␠and␠the.,

 swap ␠a␠␠a, · ␠lecture␠a␠a, · ␠a␠a␠a␠a

 flip ␠a␠␠a, · ␠lecture␠a␠a, · ␠a␠a␠a␠a

 cut ␠a␠of␠a, · ␠which,␠a, · ␠and,␠a,

## 8 GUM_whow_skittles-65 

输入 Each handle of vodka (1.75 liters, about a half gallon) requires a large bag worth of Skittles, so 

原生 ␠the␠total␠cost␠for␠the␠vodka␠is␠$12.5 

原文 ␠if␠you␠plan␠on␠doing␠only␠one␠flavor␠for␠a␠flavorful␠vodka

### A8901 ␠the␠..5.␠is.␠worth␠.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|␠|.|.|2 4 4 4
2|␠the␠vodka␠is␠$|5|.|␠is|.|3 4 4 4
3|12.5|␠worth|␠|.|.|3 4 4 4

 offplan ␠the0.␠and · ␠the␠␠is␠the · ␠total0␠bag␠the

 swap ␠the␠.. · 5.␠is. · ␠worth␠..

 cut ␠the␠␠. · ␠␠␠␠of · ␠Sk␠␠is.

### A8902 ␠the1␠make␠the␠total␠bag␠vodka␠the␠total␠␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|1|␠make|␠the|4 1 1 1
2|␠the␠vodka␠is␠$|␠total|␠bag|␠vodka|␠the|3 1 3 1
3|12.5|␠total|␠|␠make|␠the|3 1 1 1

 offplan ␠1␠make0 · 00␠make␠bag · ␠of␠The␠make␠is

 swap ␠the1␠make␠the · ␠total␠bag␠vodka␠can · ␠cost␠cost␠make␠be

 cut ␠the␠can,y · ,␠is␠vodkaes · ,␠can,,

### B8901 ␠the␠how␠to␠drink␠␠vodka␠is␠vodka␠is␠how␠how␠vodka 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|␠how|␠to|␠drink|3 3 4 4
2|␠the␠vodka␠is␠$|␠|␠vodka|␠is|␠vodka|4 4 4 4
3|12.5|␠is|␠how|␠how|␠vodka|4 4 4 4

 offplan ␠␠has␠has␠needs · ␠to␠bag␠to␠needs · ␠to␠purchase␠to␠needs

 swap ␠the␠how␠to␠drink · ␠␠vodka␠is␠vodka · ␠is␠how␠how␠vodka

 flip ␠the␠how␠to␠drink · ␠␠vodka␠is␠vodka · ␠is1␠how␠vodka

 cut ␠the␠toan␠needs · ␠to␠to␠to␠to · ␠make␠to␠to␠to

### B8902 ␠␠there,␠how␠many␠should,␠how␠many␠she␠bag␠how 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠|␠there|,|␠how|2 1 2 1
2|␠the␠vodka␠is␠$|␠many|␠should|,|␠how|2 1 2 1
3|12.5|␠many|␠she|␠bag|␠how|2 2 2 1

 offplan ␠0␠how␠how · ␠many0␠many␠how · ␠many␠would␠many␠how

 swap ␠␠there,␠how · ␠many␠should,␠how · ␠many␠she␠bag␠how

 flip ␠␠there,␠how · ␠many␠should,␠how · ␠many␠she␠bag␠how

 cut ␠␠she,'s · ␠total␠she,␠she · ,␠she,␠she

### C8901 ␠the␠total␠the␠the␠bag␠bag␠the␠costs␠is00␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|␠total|␠the|␠the|2 1 1 2
2|␠the␠vodka␠is␠$|␠bag|␠bag|␠the|␠costs|3 1 2 2
3|12.5|␠is|0|0|␠the|2 1 1 2

 offplan ␠the1␠the␠the · ␠total␠of␠the␠and · ␠the␠bag␠the␠and

 swap ␠the␠total0␠the · ␠total␠cost␠the␠and · ␠the␠cost0␠the

 flip ␠the␠total0␠the · ␠total␠cost␠the␠and · ␠the␠cost0␠the

 cut ␠the␠the␠the␠costs · ␠of␠the␠are␠are · ␠$el..

### C8902 ␠the2␠,␠␠as,␠0s, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|2|␠|,|1 1 1 1
2|␠the␠vodka␠is␠$|␠|␠a|s|,|1 1 1 1
3|12.5|␠|0|s|,|1 1 1 1

 offplan ␠the2␠␠ · 10␠␠ · 10␠␠

 swap ␠the2␠, · ␠␠as, · ␠0,,

 flip ␠the2␠, · ␠␠as, · ␠0s,

 cut ␠,s␠members · ␠of␠wills␠would · ␠need␠theirs␠would

### D8901 ␠the␠␠the␠the␠total␠the␠the␠the␠cost␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|␠|␠the|␠the|1 1 1 1
2|␠the␠vodka␠is␠$|␠total|␠the|␠the|␠the|1 1 1 1
3|12.5|␠cost|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠the␠the␠and · ␠the␠cost␠the␠and · ␠the␠the␠respectively␠and

 swap ␠the␠␠the␠the · ␠total␠the␠the␠the · ␠cost␠the␠the␠the

 flip ␠the␠␠the␠the · ␠total␠the␠the␠the · ␠cost␠the␠the␠the

 cut ␠the␠the␠the, · ␠the␠the␠of␠of · ␠the␠the␠the,

### D8902 ␠you␠a␠they␠of␠vodka␠but␠the␠of␠Sk␠bag␠bags␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠you|␠a|␠they|␠of|4 1 1 1
2|␠the␠vodka␠is␠$|␠vodka|␠but|␠the|␠of|4 1 1 1
3|12.5|␠Sk|␠bag|␠bags|␠of|4 1 1 1

 offplan ␠how␠How␠How␠can · ␠to␠How␠a␠to · ␠make␠make␠how␠of

 swap ␠you␠a␠they␠of · ␠vodka␠but␠the␠of · ␠Sk␠bag␠bags␠of

 flip ␠you␠a␠they␠of · ␠vodka␠but␠the␠of · ␠Sk␠bag␠bags␠of

 cut ␠you␠a␠the␠of · ␠the␠of␠the␠of · ␠the␠of␠the␠of

### E8901 ␠the␠the␠␠1␠the␠␠the␠␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠the|␠the|␠|␠|2 1 1 1
2|␠the␠vodka␠is␠$|1|␠the|␠|␠the|3 1 1 1
3|12.5|␠|␠the|␠|␠|3 1 1 1

 offplan ␠the␠the␠␠ · 10␠␠ · 1␠␠bags␠bags

 swap ␠the␠the␠␠ · 1␠the␠␠the · ␠␠the␠␠

 flip ␠the␠the␠␠ · 1␠the␠␠the · ␠␠the␠␠

 cut ␠the␠and1. · ␠of␠are1␠of · ␠the␠are11

### E8902 ␠how1␠a␠a␠bag1␠a,␠how␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠total␠cost␠for|␠how|1|␠a|␠a|1 1 1 1
2|␠the␠vodka␠is␠$|␠bag|1|␠a|,|1 1 1 1
3|12.5|␠how|␠a|␠a|␠a|1 1 1 1

 offplan ␠how2␠is␠how · ␠many1␠a, · ␠can1␠a␠how

 swap ␠the1␠a␠a · ␠bag1␠a, · ␠how␠a␠a␠a

 flip ␠the1␠a␠a · ␠bag1␠a, · ␠how␠a␠a␠a

 cut ␠the␠a␠a␠a · ␠bag␠of␠a, · ␠a␠a␠a␠a

## 9 GUM_letter_roomers-15 

输入 So be quiet, but don't worry - Mrs. G never reports you to Core 

原生 l.␠She's␠a␠very␠nice␠lady.␠She's␠always 

原文 ␠for␠being␠noisy␠or␠staying␠up,␠only␠for␠things␠like␠cutting

### A8901 ....␠Mrs...␠is␠to␠is␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|.|.|.|3 4 4 4
2|␠a␠very␠nice␠lady|␠Mrs|.|.|.|3 4 4 4
3|.␠She's␠always|␠is|␠to|␠is|␠to|4 4 4 4

 offplan .... · ␠.... · ␠Mrs...

 swap .... · ␠Mrs... · ␠is.␠is␠to

 cut l... · ␠.... · ␠.␠:.

### A8902 .␠for␠school␠the␠next␠and␠she␠you␠know␠been␠she␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|␠for|␠school|␠the|1 1 1 1
2|␠a␠very␠nice␠lady|␠next|␠and|␠she|␠you|3 1 1 1
3|.␠She's␠always|␠know|␠been|␠she|␠the|3 3 3 1

 offplan .␠for␠school␠the · ␠next␠but␠she. · ␠(␠␠she␠the

 swap .␠for␠school␠the · ␠next␠You␠she␠you · .␠a␠she␠you

 cut .␠in.. · ␠↵↵␠she. · ␠in.,.

### B8901 ..␠for␠your␠safety␠to␠to␠your␠well.␠to␠your 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|.|␠for|␠your|4 4 4 4
2|␠a␠very␠nice␠lady|␠safety|␠to|␠to|␠your|4 4 4 4
3|.␠She's␠always|␠well|.|␠to|␠your|4 4 4 4

 offplan ..␠for␠for · ␠the's,'s · ,␠the,'s

 swap ..␠for␠your · ␠safety␠to␠to␠your · ␠well.␠to␠your

 flip ..␠for␠your · ␠safety␠to␠to␠your · ␠well.␠to␠your

 cut .␠too␠you · .␠you␠to␠you · ␠to␠youo␠you

### B8902 ..,␠school.␠been,␠she␠never␠been,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|.|,|␠school|2 1 1 1
2|␠a␠very␠nice␠lady|.|␠been|,|␠she|2 1 1 1
3|.␠She's␠always|␠never|␠been|,|␠she|2 1 1 1

 offplan l..␠But · ␠she␠she␠you␠she · ␠never␠to␠reports␠but

 swap ..,␠school · .␠been,␠she · ␠never␠been,␠she

 flip ..,␠school · .␠been,␠she · ␠never␠been,␠she

 cut ...␠school · .␠school,␠school · ,␠school,␠school

### C8901 .␠the␠the␠and␠the␠the␠your␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|␠the|␠the|␠and|1 1 1 2
2|␠a␠very␠nice␠lady|␠the|␠the|␠your|␠and|1 1 2 2
3|.␠She's␠always|␠the|␠the|␠the|␠and|2 1 2 2

 offplan .␠school␠the␠and · ␠you␠is␠you␠The · ␠is␠and␠your␠and

 swap .␠your␠I␠and · ␠the.␠your␠your · .␠your␠your␠and

 flip .␠the␠the␠and · ␠the␠the␠your␠and · ␠the␠the␠the␠and

 cut .... · ␠.,␠your, · ␠your,,,

### C8902 l␠the.␠school.␠The..␠correct␠the.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|l|␠the|.|␠school|1 1 1 1
2|␠a␠very␠nice␠lady|.|␠The|.|.|1 1 1 1
3|.␠She's␠always|␠correct|␠the|.|.|1 1 1 1

 offplan l␠the.␠The · ␠is␠a␠a␠is · ␠a␠a␠a,

 swap l␠school.␠school · .␠The.. · ␠correct␠the..

 flip l␠the.␠school · .␠The.. · ␠correct␠the..

 cut ..s. · ␠for.s. · ␠..s.

### D8901 .␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|␠the|␠the|␠and|1 1 1 1
2|␠a␠very␠nice␠lady|␠the|␠the|␠the|␠the|1 1 1 1
3|.␠She's␠always|␠the|␠the|␠the|␠the|1 1 1 1

 offplan .␠for.␠The · ␠answer␠you␠and␠and · ␠your␠the␠are␠the

 swap .␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip .␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut .,.. · ␠What,␠the␠de · ?,␠of,

### D8902 l..␠of␠course␠but␠you␠you␠can␠but␠you␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|l|.|.|␠of|1 1 1 1
2|␠a␠very␠nice␠lady|␠course|␠but|␠you|␠you|3 1 1 1
3|.␠She's␠always|␠can|␠but|␠you|␠of|3 1 1 1

 offplan l..'s · ␠not␠a␠she␠to · ␠a␠a␠she␠report

 swap l..␠of · ␠course␠but␠you␠you · ␠can␠but␠you␠of

 flip l..␠of · ␠course␠but␠you␠you · ␠can␠but␠you␠of

 cut l.., · ␠can..␠is · ␠she...

### E8901 .␠and␠the␠the␠only␠and␠the␠the␠the␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|.|␠and|␠the|␠the|3 3 1 1
2|␠a␠very␠nice␠lady|␠only|␠and|␠the|␠the|3 3 1 1
3|.␠She's␠always|␠the|␠and|␠the|␠the|3 3 1 3

 offplan .␠because␠the␠the · ␠␠and␠is␠the · ␠and␠and␠are␠the

 swap .␠and␠the␠the · ␠only␠and␠the␠the · ␠the␠and␠the␠the

 flip .␠and␠the␠the · ␠only␠and␠the␠the · ␠the␠and␠the␠the

 cut l␠for.. · ␠A␠and.. · ␠B␠and␠for.

### E8902 l.␠a,␠but␠a␠a,␠but␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|l.␠She's|l|.|␠a|,|1 1 1 1
2|␠a␠very␠nice␠lady|␠but|␠a|␠a|,|1 1 1 1
3|.␠She's␠always|␠but|␠a|␠a|,|1 1 1 1

 offplan l.␠a, · ␠but␠a., · ␠but␠a.,

 swap l.␠a, · ␠but␠a␠a, · ␠but␠a␠a,

 flip l.␠a, · ␠but␠a␠a, · ␠but␠a␠a,

 cut l.␠a, · ␠b,␠a, · ␠b,␠a,

## 10 GUM_bio_padalecki-40 

输入 Padalecki and Supernatural co-stars Jensen Ackles and Misha Collins supported Beto 

原生 ␠in␠the␠role␠of␠the␠main␠character,␠a␠man␠who␠is 

原文 ␠O'Rourke␠for␠the␠2018␠Senate␠election

### A8901 ␠in␠in␠in␠in␠the␠.␠and␠the␠.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠in|␠in|␠in|3 3 4 4
2|␠the␠main␠character,|␠the|␠|.|␠and|3 4 4 4
3|␠a␠man␠who␠is|␠the|␠|.|.|3 4 4 4

 offplan ␠in␠the.↵␠in · ␠the␠.↵.↵ · in␠.↵␠I

 swap ␠in␠the␠in␠in · ␠the␠.␠and · ␠the␠..

 cut ␠in␠the␠in␠and · ␠the␠the␠and.↵ · What␠␠and.↵

### A8902 ␠in␠in␠their␠the␠show␠role␠role␠role␠role␠and␠Supern␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠in|␠their|␠the|3 3 3 3
2|␠the␠main␠character,|␠show|␠role|␠role|␠role|4 3 1 3
3|␠a␠man␠who␠is|␠role|␠and|␠Supern|␠the|3 1 3 3

 offplan ␠in␠releasedAs␠the · ␠film␠the␠supernatural␠of · ␠the␠The␠Supern␠The

 swap ␠in␠in␠their␠the · ␠show␠role␠of␠role · .␠the␠Supern␠the

 cut ␠in␠in␠ase · .␠andee · ,␠andee

### B8901 ␠in␠the␠in␠the␠the␠to␠the␠the␠to␠of␠to␠episode 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠the|␠in|␠the|4 3 4 4
2|␠the␠main␠character,|␠the|␠to|␠the|␠the|3 4 4 4
3|␠a␠man␠who␠is|␠to|␠of|␠to|␠episode|4 4 4 4

 offplan ␠in␠the␠in␠in · ␠the␠film.'s · ␠".↵↵.↵↵␠Ack

 swap ␠in␠the␠in␠the · ␠the␠to␠to␠episode · ␠of␠of␠to␠episode

 flip ␠in␠the␠in␠the · ␠the␠to␠the␠the · ␠to␠of␠to␠episode

 cut ␠in'so's · ␠"␠toos · ."o"↵↵

### B8902 ␠and␠the,␠as␠well␠the,␠he.␠the,␠as 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠and|␠the|,|␠as|2 1 1 1
2|␠the␠main␠character,|␠well|␠the|,|␠he|2 1 1 1
3|␠a␠man␠who␠is|.|␠the|,|␠as|2 1 1 1

 offplan ␠in␠the␠in␠But · ␠when␠the,␠he · 's␠he,␠he

 swap ␠and␠the,␠as · ␠well␠the,␠he · .␠the,␠as

 flip ␠and␠the,␠as · ␠well␠the,␠he · .␠the,␠as

 cut ␠in's,, · ␠and␠and,␠and · ␠and␠and,␠and

### C8901 ␠in␠the␠the␠the␠role␠role␠his␠and␠his␠the.↵␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠the|␠the|␠the|2 2 1 2
2|␠the␠main␠character,|␠role|␠role|␠his|␠and|2 1 2 2
3|␠a␠man␠who␠is|␠his|␠the|.↵|␠his|2 1 1 2

 offplan ␠in␠the␠and␠in · ␠the␠film␠the␠The · ␠Last␠The␠the␠The

 swap ␠in␠the␠the␠the · ␠role␠role␠his␠and · ␠his␠the␠the␠his

 flip ␠in␠the␠the␠the · ␠role␠role␠his␠and · ␠his␠the0␠his

 cut ␠inón␠the, · ␠The... · ␠The␠of..

### C8902 ␠in␠a,'s␠␠the.,␠and␠a,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠a|,|'s|1 1 1 1
2|␠the␠main␠character,|␠|␠the|.|,|1 1 1 1
3|␠a␠man␠who␠is|␠and|␠a|,|,|1 1 1 1

 offplan ␠in␠the␠in␠in · ␠the␠the.↵␠The · ␠answer␠a␠is␠is

 swap ␠in␠a,'s · ␠␠the., · ␠and␠a,,

 flip ␠in␠a,'s · ␠␠the., · ␠and␠a,,

 cut ␠in,,'s · ␠role.,, · ␠The,,,

### D8901 ␠in␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠the|␠the|␠and|1 1 1 1
2|␠the␠main␠character,|␠the|␠the|␠the|␠and|1 1 1 1
3|␠a␠man␠who␠is|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠in␠the␠in␠and · ␠the␠the␠roles␠and · ␠were␠the␠the␠the

 swap ␠in␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠in␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠in,␠in, · ␠and,,, · ␠and,.↵,

### D8902 ␠in␠but␠as␠of␠the␠the␠the␠of␠the␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠but|␠as|␠of|1 1 1 1
2|␠the␠main␠character,|␠the|␠the|␠the|␠of|3 1 1 1
3|␠a␠man␠who␠is|␠the|␠but|␠the|␠of|3 4 3 1

 offplan ␠in␠in␠in␠in · ␠the␠but␠in␠of · ␠the␠The↵↵␠of

 swap ␠in␠but␠as␠of · ␠the␠the␠the␠of · ␠the␠but␠the␠of

 flip ␠in␠but␠as␠of · ␠the␠the␠the␠of · ␠the␠but␠the␠of

 cut ␠in␠in␠in␠as · ␠the... · ␠What..,

### E8901 ␠in␠the␠the␠the␠␠and␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠the|␠the|␠the|2 3 1 2
2|␠the␠main␠character,|␠|␠and|␠the|␠the|3 3 2 2
3|␠a␠man␠who␠is|␠|␠the|␠the|␠the|3 3 1 1

 offplan ␠in␠in␠the␠the · ␠␠film..↵ · What␠and␠was␠

 swap ␠in␠the␠the␠the · ␠␠and␠the␠the · ␠␠the␠the␠the

 flip ␠in␠the␠the␠the · ␠␠and␠the␠the · ␠␠the␠the␠the

 cut ␠in␠and.. · ␠can␠and,. · ␠and␠and.␠the

### E8902 ␠in␠a␠a,␠a␠a␠a,␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠role␠of|␠in|␠a|␠a|,|1 1 1 1
2|␠the␠main␠character,|␠a|␠a|␠a|,|1 1 1 1
3|␠a␠man␠who␠is|␠a|␠a|␠a|,|1 1 1 1

 offplan ␠in␠the␠in, · ␠while␠the␠and, · ␠and␠thea,

 swap ␠in␠a␠a, · ␠a␠a␠a, · ␠a␠a␠a,

 flip ␠in␠a␠a, · ␠a␠a␠a, · ␠a␠a␠a,

 cut 's,␠a, · ␠new,␠a, · ␠new,␠a,

## 11 GUM_vlog_pregnant-5 

输入 So I thought this was an opportune time to tell you all 

原生 ␠about␠my␠new␠book,␠"The␠Art␠of␠the␠Gift". 

原文 ␠that␠a␠couple␠of␠weeks␠ago␠I␠found␠out␠that␠I␠am

### A8901 ␠about␠what.,␠I␠I..␠I␠to.␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠what|.|,|3 3 4 4
2|,␠"The␠Art|␠I|␠I|.|.|3 4 4 4
3|␠of␠the␠Gift".|␠I|␠to|.|␠to|3 4 4 4

 offplan ␠about␠about.␠about · ␠the␠new., · ␠can...

 swap ␠about␠what., · ␠I␠I.. · ␠I␠to.␠to

 cut ␠about␠the␠of, · ␠and,␠of. · ␠and...

### A8902 ␠about␠that␠make␠I␠made␠a␠make␠the␠make␠I␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠that|␠make|␠I|1 3 1 1
2|,␠"The␠Art|␠made|␠a|␠make|␠the|3 1 1 1
3|␠of␠the␠Gift".|␠make|␠I|␠make|␠the|3 1 1 1

 offplan ␠about␠that␠that␠have · ␠been1been␠been · ␠in␠for␠been␠been

 swap ␠about␠that␠that␠I · ␠was␠a␠but␠the · ␠I␠and␠make␠the

 cut ␠about␠I,a · ,␠and이. · ␠I,,,

### B8901 ␠about␠I␠about␠how.␠I␠that␠the␠I␠I␠I␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠I|␠about|␠how|3 3 4 4
2|,␠"The␠Art|.|␠I|␠that|␠the|3 3 4 4
3|␠of␠the␠Gift".|␠I|␠I|␠I|␠that|4 3 4 4

 offplan ␠about␠I␠about␠about · ␠the␠and.␠and · ␠and␠is.␠and

 swap ␠about␠I␠about␠how · ␠I␠I␠that␠the · ␠I␠that␠I␠that

 flip ␠about␠I␠about␠how · ␠I␠I␠that␠the · ␠I␠I␠I␠that

 cut ␠about␠thats␠that · ␠I␠thato␠that · ␠I␠thato␠that

### B8902 ␠about␠I,␠I,␠a,␠how,␠I,␠how 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠I|,|␠I|2 1 1 1
2|,␠"The␠Art|,|␠a|,|␠how|1 1 1 1
3|␠of␠the␠Gift".|,|␠I|,|␠how|2 1 1 1

 offplan ␠about␠the␠about␠I · ␠have␠been␠have␠I · ␠have␠been␠have␠I

 swap ␠about␠I,␠I · ,␠a,␠how · ,␠I,␠how

 flip ␠about␠I,␠I · ,␠a,␠how · ,␠I,␠how

 cut ␠about␠I,␠of · ␠course,,␠of · ␠course␠I,␠of

### C8901 ␠about␠myI␠my␠life␠myI␠and␠my␠my␠my␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠my|I|␠my|2 1 1 2
2|,␠"The␠Art|␠life|␠my|I|␠and|1 1 1 2
3|␠of␠the␠Gift".|␠my|␠my|␠my|␠I|2 1 1 2

 offplan ␠about␠about␠I␠and · ␠the.␠and␠and · ␠I␠and␠the␠and

 swap ␠about␠mythe␠my · ␠new␠my␠I␠and · ␠my␠myI␠I

 flip ␠about␠my␠my␠my · ␠first␠new␠my␠and · ␠my␠my␠my␠and

 cut ␠about␠the.. · ␠I␠of.. · ␠I...

### C8902 ␠about␠thes␠members␠of␠the,␠life␠of␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠the|s|␠members|1 1 1 1
2|,␠"The␠Art|␠of|␠the|,|␠life|1 1 1 1
3|␠of␠the␠Gift".|␠of|␠the|,|,|1 1 1 1

 offplan ␠about␠the␠about␠about · ␠the␠The,. · ␠I␠the.,

 swap ␠about␠thes␠members · ␠of␠the,, · ␠the␠the,,

 flip ␠about␠thes␠members · ␠of␠the,␠life · ␠of␠the,,

 cut ␠about,s␠members · ␠of,s, · ␠the,s,

### D8901 ␠about␠the␠the␠and␠the,␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠the|␠the|␠and|1 1 1 1
2|,␠"The␠Art|␠the|,|␠the|␠and|1 1 1 1
3|␠of␠the␠Gift".|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ␠about␠the␠about␠and · ␠the␠the␠and␠and · ␠the␠the␠and␠and

 swap ␠about␠the␠the␠and · ␠the,␠the␠and · ␠the␠the␠the␠and

 flip ␠about␠the␠the␠and · ␠the,␠the␠and · ␠the␠the␠the␠and

 cut ␠about␠the␠that, · ␠the,,, · ␠the,,,

### D8902 ␠about␠I␠I␠of␠the␠I␠I␠of␠the␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠I|␠I|␠of|3 3 1 1
2|,␠"The␠Art|␠the|␠I|␠I|␠of|3 1 1 1
3|␠of␠the␠Gift".|␠the|␠I|␠I|␠of|3 1 1 1

 offplan ␠about␠I␠I␠about · ␠my␠I␠I␠I · ␠I␠my␠I␠of

 swap ␠about␠I␠I␠of · ␠the␠I␠I␠of · ␠the␠I␠I␠of

 flip ␠about␠I␠I␠of · ␠the␠I␠I␠of · ␠the␠I␠I␠of

 cut ␠about␠I␠I␠about · ␠the␠I␠I, · ␠I␠I␠I␠I

### E8901 ␠about␠the␠the␠the␠␠and␠the␠the␠the␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠the|␠the|␠the|3 1 1 3
2|,␠"The␠Art|␠|␠and|␠the|␠the|3 3 3 3
3|␠of␠the␠Gift".|␠the|␠and|␠the|␠the|3 3 3 3

 offplan ␠about␠about␠I␠about · ␠the␠and␠I. · ␠I␠and.␠the

 swap ␠about␠my␠the␠the · ␠␠and␠the␠the · ␠␠and␠the␠the

 flip ␠about␠my␠the␠the · ␠␠and␠the␠the · ␠␠and␠the␠the

 cut ␠about␠and,␠of · ␠all␠and,, · ␠and␠and..

### E8902 ␠about␠a␠a,␠but␠a␠a␠a␠is␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠about␠my␠new␠book|␠about|␠a|␠a|,|1 1 1 1
2|,␠"The␠Art|␠but|␠a|␠a|␠a|1 1 1 1
3|␠of␠the␠Gift".|␠is|␠a|␠a|,|1 1 1 1

 offplan ␠about␠about␠a, · ␠uh␠the␠a, · ␠uh␠a␠a,

 swap ␠about␠a␠a, · ␠but␠a␠a␠a · ␠is␠a␠a,

 flip ␠about␠a␠a, · ␠but␠a␠a␠a · ␠is␠a␠a,

 cut ␠about,␠a, · ␠the,␠a, · ␠a,␠a,

## 12 GUM_vlog_pregnant-50 

输入 Pasta if I want something hot maybe, I've had soup 

原生 ,␠but␠I've␠never␠had␠pasta.␠I've␠never␠had 

原文 ,␠but␠essentially␠starchy␠carbs␠and␠that's␠quite␠normal␠it

### A8901 ␠and␠I.␠and␠I␠have.␠to␠I..␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|␠and|␠I|.|␠and|4 4 4 3
2|␠never␠had␠pasta.|␠I|␠have|.|␠to|4 4 4 4
3|␠I've␠never␠had|␠I|.|.|␠to|4 4 4 4

 offplan ␠and␠I.␠to · ␠be... · ␠I...

 swap ␠and␠a.␠to · ␠me..␠to · ␠me␠to.␠to

 cut ,,.␠to · ␠me,:␠to · ␠me,,␠to

### A8902 ,␠a␠soup␠it's␠but␠make␠I've␠I␠soup␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠a|␠soup|␠it|3 3 3 1
2|␠never␠had␠pasta.|'s|␠but|␠make|␠I|3 1 3 1
3|␠I've␠never␠had|'ve|␠I|␠soup|␠it|3 3 3 1

 offplan ,␠a␠soup␠it · ␠was␠I␠soup␠I · ␠I␠I␠soup␠it

 swap ,␠a␠soup␠it · 's␠I␠make␠I · 'm␠I␠make␠it

 cut ,␠I␠soupa · ,␠I␠hota · ,,,a

### B8901 ,␠can␠to␠soup,␠it,␠soup,␠soup,␠soup 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠can|␠to|␠soup|4 4 4 4
2|␠never␠had␠pasta.|,|␠it|,|␠soup|4 4 4 4
3|␠I've␠never␠had|,|␠soup|,|␠soup|4 4 4 4

 offplan ,␠I␠and␠soup · ,␠I␠is␠had · ␠soup␠And␠soup␠soup

 swap ,␠can␠to␠soup · ,␠it,␠soup · ,␠soup,␠soup

 flip ,␠can␠to␠soup · ,␠it,␠soup · ,␠soup,␠soup

 cut ,␠ito␠soup · 's␠ito␠it · o␠ito␠it

### B8902 ␠and␠pasta,␠I've␠been,␠I've␠been,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|␠and|␠pasta|,|␠I|2 1 1 1
2|␠never␠had␠pasta.|'ve|␠been|,|␠I|2 1 1 1
3|␠I've␠never␠had|'ve|␠been|,|␠I|2 1 1 1

 offplan ␠and␠that↵↵␠I · 've␠have␠want␠I · ␠want␠to␠want␠I

 swap ␠and␠pasta,␠I · 've␠been,␠I · 've␠been,␠I

 flip ␠and␠pasta,␠I · 've␠been,␠I · 've␠been,␠I

 cut ␠and␠I,␠I · 've␠I,␠I · ␠have␠I,␠I

### C8901 ,␠my2␠and␠my␠have␠I␠I've␠my␠my␠my 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠my|2|␠and|2 3 1 1
2|␠never␠had␠pasta.|␠my|␠have|␠I|␠I|2 3 1 2
3|␠I've␠never␠had|'ve|␠my|␠my|␠my|3 3 2 2

 offplan ␠and␠and␠I␠and · ␠I␠have␠I␠and · ␠I␠I␠I␠and

 swap ,␠my2␠and · ␠my've␠I␠I · 've␠my␠my␠I

 flip ,␠my2␠and · ␠my␠are␠I␠I · 'm␠my0␠and

 cut ,el,, · and,,, · and,,,

### C8902 ,␠a,,␠and,,,␠I,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠a|,|,|1 1 1 1
2|␠never␠had␠pasta.|␠and|,|,|,|1 1 1 1
3|␠I've␠never␠had|␠I|,|,|,|1 1 1 1

 offplan ,␠a␠been␠I · 've␠a,, · ␠and␠a,␠I

 swap ,␠a,, · ␠I,,, · ␠I,,,

 flip ,␠a,, · ␠and,,, · ␠I,,,

 cut ,ers,, · ␠and,,, · ␠and,,,

### D8901 ,␠the␠I␠and␠the␠soup␠the␠I.␠I␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠the|␠I|␠and|1 1 1 1
2|␠never␠had␠pasta.|␠the|␠soup|␠the|␠I|1 1 1 1
3|␠I've␠never␠had|.|␠I|␠the|␠and|1 1 1 1

 offplan ,␠a␠soup␠and · ␠a.␠I␠I · 'm␠a␠I␠and

 swap ,␠the␠I␠and · ␠the␠are␠the␠I · ␠and␠the␠the␠and

 flip ,␠the␠I␠and · ␠the␠soup␠the␠I · ␠and␠I␠the␠and

 cut ,,,, · ␠and,,, · ␠and,,,

### D8902 ␠and␠I␠I␠of␠course␠I␠I␠of␠course␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|␠and|␠I|␠I|␠of|1 3 3 1
2|␠never␠had␠pasta.|␠course|␠I|␠I|␠of|4 1 1 1
3|␠I've␠never␠had|␠course|␠I|␠I|␠of|3 1 1 1

 offplan ␠and␠soup'm␠thought · ␠of␠soup␠soup␠of · ␠soup␠I␠I␠is

 swap ␠and␠I␠I␠of · ␠course␠I␠I␠of · ␠course␠I␠I␠of

 flip ␠and␠I␠I␠of · ␠course␠I␠I␠of · ␠course␠I␠I␠of

 cut ␠and␠I␠I␠have · ␠a␠I␠I␠of · ␠a␠I␠I␠of

### E8901 ,␠and␠I␠the␠the␠and␠I␠the␠and␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠and|␠I|␠the|3 3 3 1
2|␠never␠had␠pasta.|␠the|␠and|␠I|␠the|3 3 1 1
3|␠I've␠never␠had|␠and|␠and|␠the|␠the|3 3 1 1

 offplan ,␠and␠I. · ␠I␠and.␠not · .␠soup..

 swap ,␠and␠I␠the · ␠the␠and␠I␠the · ␠and␠and␠the␠the

 flip ,␠and␠I␠the · ␠the␠and␠I␠the · ␠and␠and␠the␠the

 cut ,␠and1, · ␠and␠and,, · ␠and␠and,,

### E8902 ,␠with␠a,␠I␠a␠a,␠I,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠but␠I've|,|␠with|␠a|,|1 1 1 1
2|␠never␠had␠pasta.|␠I|␠a|␠a|,|1 1 1 1
3|␠I've␠never␠had|␠I|,|␠a|,|4 1 1 1

 offplan ,,␠what, · ␠what,␠what, · ␠what␠what␠what,

 swap ,␠with␠a, · ␠I␠a␠a, · ␠I,␠a,

 flip ,␠with␠a, · ␠I␠a␠a, · ␠I,␠a,

 cut ,,␠a, · ␠salad,␠a, · ␠pasta,␠a,

## 13 GUM_podcast_pandemic-13 

输入 And in many parts of the world, particularly in 19 

原生 th-century␠Europe,␠the␠idea␠of␠a␠"free␠market" 

原文 18,␠medical␠record␠keeping␠was␠not,␠uh,␠terribly

### A8901 th2,,␠the,,,␠and,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|2|,|,|3 3 4 4
2|␠the␠idea␠of␠a|␠the|,|,|,|3 4 4 4
3|␠"free␠market"|␠and|,|,|␠the|3 4 4 3

 offplan th2,␠and · ␠␠in,␠ · ␠the␠,␠the

 swap th2,␠and · ␠␠in,␠the · ␠␠is␠of␠the

 cut th␠,, · ␠␠,, · ␠␠␠of,

### A8902 th9␠but␠the␠␠in␠now␠the␠9␠but␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|9|␠but|␠the|1 1 1 1
2|␠the␠idea␠of␠a|␠|␠in|␠now|␠the|1 1 1 1
3|␠"free␠market"|␠|9|␠but|␠the|3 1 1 1

 offplan th9␠but␠the · ␠01␠of · ␠the␠the1␠the

 swap th9␠but␠the · ␠␠in␠now␠the · ␠9␠but␠the

 cut th␠and,, · ␠the,,, · ␠and,,,

### B8901 th2,␠the␠␠of␠of␠the␠,␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|2|,|␠the|4 4 4 4
2|␠the␠idea␠of␠a|␠|␠of|␠of|␠the|4 4 4 4
3|␠"free␠market"|␠|,|␠to|␠the|4 4 4 4

 offplan th2,␠the · ␠␠of␠of␠family · ␠and␠the␠is␠and

 swap th2,␠the · ␠␠of␠of␠the · ␠,␠to␠the

 flip th2,␠the · ␠␠of␠of␠the · ␠,␠to␠the

 cut th,os · ,,os · ,,os

### B8902 th7,␠and␠␠the,␠many,␠the,␠there 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|7|,|␠and|2 2 2 1
2|␠the␠idea␠of␠a|␠|␠the|,|␠many|2 2 2 1
3|␠"free␠market"|,|␠the|,|␠there|2 2 2 1

 offplan th79␠but · ␠also␠today0␠the · ␠␠the0␠there

 swap th7,␠and · ␠␠the,␠many · ,␠the,␠there

 flip th7,␠and · ␠␠the,␠many · ,␠the,␠there

 cut th,,␠of · ␠the,,␠of · ␠the,,␠of

### C8901 th22␠the␠␠world1␠and␠the␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|2|2|␠the|1 1 1 2
2|␠the␠idea␠of␠a|␠|␠world|1|␠and|2 1 1 2
3|␠"free␠market"|␠the|␠the|,|␠and|2 2 1 2

 offplan thth␠the␠and · ␠,␠the␠and · ␠␠the␠were␠and

 swap th2␠the␠the · ␠␠of␠the␠and · ␠the␠of␠the␠and

 flip th22␠and · ␠␠years2␠the · ␠the␠the␠the␠and

 cut th,,, · ␠the,,, · ␠the,,,

### C8902 th0,␠countries,␠the,␠has,␠thes, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|0|,|␠countries|1 1 1 1
2|␠the␠idea␠of␠a|,|␠the|,|␠has|1 1 1 1
3|␠"free␠market"|,|␠the|s|,|1 1 1 1

 offplan th0,, · ␠the␠the␠the, · ␠the␠the,,

 swap th0,␠countries · ,␠the,, · ,␠thes,

 flip th0,␠countries · ,␠the,, · ,␠thes,

 cut th,s, · ␠,s, · ␠and,s,

### D8901 th␠the␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|␠the|␠the|␠the|1 1 1 1
2|␠the␠idea␠of␠a|␠|␠the|␠the|␠the|1 1 1 1
3|␠"free␠market"|␠|␠the|␠the|␠the|1 1 1 1

 offplan th␠and␠and␠and · ␠and,␠the␠and · ␠and␠and␠and␠and

 swap th␠the␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 flip th␠the␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 cut th,,, · ␠and,,, · ␠the,,,

### D8902 th9␠countries␠of␠the␠but␠the␠of␠the␠but,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|9|␠countries|␠of|3 1 1 1
2|␠the␠idea␠of␠a|␠the|␠but|␠the|␠of|3 1 1 1
3|␠"free␠market"|␠the|␠but|,|␠of|3 1 1 1

 offplan th7␠countries␠of · ␠the␠but␠which␠of · ␠the␠but␠were␠are

 swap th9␠countries␠of · ␠the␠but␠the␠of · ␠the␠but,␠of

 flip th9␠countries␠of · ␠the␠but␠the␠of · ␠the␠but,␠of

 cut thth␠countries␠of · ␠the␠of,␠of · ␠the␠of,␠of

### E8901 th␠and␠the␠the␠␠of␠the␠the␠␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|␠and|␠the|␠the|3 3 1 1
2|␠the␠idea␠of␠a|␠|␠of|␠the|␠the|3 3 1 1
3|␠"free␠market"|␠|␠of|␠the|␠the|3 3 1 1

 offplan th␠countries␠and␠the · ␠␠countries,␠and · ␠in␠the␠the␠the

 swap th␠and␠the␠the · ␠␠of␠the␠the · ␠␠of␠the␠the

 flip th␠and␠the␠the · ␠␠of␠the␠the · ␠␠of␠the␠the

 cut th␠and,, · ␠␠and,, · ␠the␠and,,

### E8902 th9␠a,␠the␠in␠a,␠the␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th-century␠Europe,|th|9|␠a|,|1 1 1 1
2|␠the␠idea␠of␠a|␠the|␠in|␠a|,|1 1 1 1
3|␠"free␠market"|␠the|␠the|␠a|,|1 1 1 1

 offplan th9␠the, · ␠the␠in␠a, · ␠the,␠a,

 swap th9␠a, · ␠the␠in␠a, · ␠the␠the␠a,

 flip th9␠a, · ␠the␠in␠a, · ␠the␠the␠a,

 cut th,␠a, · ␠b,␠a, · ␠b,␠a,

## 14 GUM_court_property-49 

输入 So I'm not sure that -- about the distinction you're trying to draw, are you suggesting there 

原生 ␠is␠a␠difference␠between␠the␠two?␠I'm␠not␠sure␠I 

原文 's␠some␠sort␠of␠a␠lesser␠property␠interest␠here␠because␠the␠property

### A8901 ␠is␠be␠is␠the␠same␠that␠of␠the␠the␠that?␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠be|␠is|␠the|4 3 4 3
2|␠the␠two?␠I|␠same|␠that|␠of|␠the|3 4 4 3
3|'m␠not␠sure␠I|␠the|␠that|?|␠the|3 4 4 3

 offplan ␠is␠a␠is␠be · ␠a␠that?␠that · ␠is␠a␠is␠that

 swap ␠is␠be␠is␠the · ␠same␠that␠of␠the · ␠set␠the?␠the

 cut ␠is␠the␠is␠space · ␠and,␠of? · ␠I␠the␠is␠to

### A8902 ␠is␠is␠be␠is␠a␠a␠a␠a,␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠is|␠be|␠is|3 1 1 1
2|␠the␠two?␠I|␠a|␠a|␠a|␠a|3 1 3 1
3|'m␠not␠sure␠I|,|␠a|␠a|␠the|3 1 3 1

 offplan ␠is␠be␠be␠is · ␠a␠a␠there␠a · ␠difference␠I␠be,

 swap ␠is␠is␠be␠is · ␠a␠a␠a␠a · ,␠a␠be␠the

 cut ␠is␠is,␠is · ,␠a,, · ␠a,,,

### B8901 ␠is␠be␠to␠is␠there␠that␠that␠the␠difference␠that␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠be|␠to|␠is|4 4 4 4
2|␠the␠two?␠I|␠there|␠that|␠that|␠the|4 4 4 4
3|'m␠not␠sure␠I|␠difference|␠that|␠of|␠the|4 4 4 4

 offplan ␠is␠is␠is␠is · ␠a␠and,␠the · ␠difference␠that,␠theorem

 swap ␠is␠be␠to␠is · ␠there␠that␠that␠the · ␠difference␠that␠of␠the

 flip ␠is␠be␠to␠is · ␠there␠that␠that␠the · ␠difference␠that␠of␠the

 cut ␠is␠iso␠is · ␠a␠thato␠or · ␠is␠that␠that␠that

### B8902 's␠different,␠there's␠there␠there␠there's␠there␠there␠there 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|'s|␠different|,|␠there|2 2 2 1
2|␠the␠two?␠I|'s|␠there|␠there|␠there|2 1 2 1
3|'m␠not␠sure␠I|'s|␠there|␠there|␠there|2 1 2 1

 offplan 's␠be␠be␠a · ␠difference␠in␠distinction?↵↵ · ␠--␠there␠"␠a

 swap 's␠there,␠there · 's␠there␠there␠there · 's␠there␠there␠there

 flip 's␠different,␠there · 's␠there␠there␠there · 's␠there,␠there

 cut 's␠there,␠of · ␠a␠there,␠of · ␠a␠there,␠of

### C8901 ␠is␠the␠the␠there␠a␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠the|␠the|␠there|2 1 2 2
2|␠the␠two?␠I|␠a|␠the|␠the|␠and|2 2 2 2
3|'m␠not␠sure␠I|␠the|␠the|␠the|␠and|2 1 2 2

 offplan ␠is␠a␠are␠there · ␠two␠a␠the␠a · ␠a␠that␠the␠the

 swap ␠is␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠is␠the␠the␠and · ␠is␠or␠the␠and · ␠the␠the␠the␠and

 cut ␠is␠the␠are, · ␠or,,, · ␠there,,,

### C8902 ␠is␠be␠a␠isom␠a␠a␠that␠is␠as's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠be|␠a|␠is|1 1 1 1
2|␠the␠two?␠I|om|␠a|␠a|␠that|1 1 1 1
3|'m␠not␠sure␠I|␠is|␠a|s|'s|1 1 1 1

 offplan ␠is␠be␠a␠is · ␠a␠a␠a␠that · ␠is␠a␠a␠is

 swap ␠is␠be␠a␠is · om␠a␠a␠that · ␠is␠as's

 flip ␠is␠be␠a␠is · om␠a␠a␠that · ␠is␠as's

 cut ␠is␠be␠is␠is · ␠a␠as's · ␠a,s,

### D8901 ␠is␠a␠the␠is␠a␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠a|␠the|␠is|1 1 1 1
2|␠the␠two?␠I|␠a|␠the|␠the|␠and|1 1 1 1
3|'m␠not␠sure␠I|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠is␠be␠is␠be · ␠a␠a␠between␠and · ␠a␠is␠that␠and

 swap ␠is␠a␠the␠is · ␠a␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠is␠a␠the␠is · ␠a␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠is␠the␠the␠of · ␠a,␠of␠of · ␠a,,,

### D8902 ␠is␠be␠the␠is␠a␠a␠a␠of␠a␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠be|␠the|␠is|3 3 3 1
2|␠the␠two?␠I|␠a|␠a|␠a|␠of|3 3 3 1
3|'m␠not␠sure␠I|␠a|␠but|␠the|␠of|3 3 3 1

 offplan ␠is␠be␠a␠are · ␠a␠a?␠that · ␠a␠a␠but?↵↵

 swap ␠is␠be␠the␠is · ␠a␠a␠a␠of · ␠a␠but␠the␠of

 flip ␠is␠be␠the␠is · ␠a␠a␠a␠of · ␠a␠but␠the␠of

 cut ␠is␠is␠the␠are · ␠a␠of␠the␠of · ␠the␠of.␠of

### E8901 ␠is␠are␠the␠the␠difference␠the␠the␠the␠difference␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠are|␠the|␠the|2 3 3 3
2|␠the␠two?␠I|␠difference|␠the|␠the|␠the|2 3 3 3
3|'m␠not␠sure␠I|␠difference|␠the|␠the|␠the|2 3 3 3

 offplan ␠is␠is␠is␠a · ␠difference␠distinction?␠the · ␠difference␠and␠is␠the

 swap ␠is␠are␠the␠the · ␠difference␠the␠the␠the · ␠difference␠the␠the␠the

 flip ␠is␠are␠the␠the · ␠difference␠the␠the␠the · ␠difference␠the␠the␠the

 cut ␠is␠are␠of␠of · ␠a␠and␠of␠of · ?␠and??

### E8902 ␠is␠a␠a␠a␠distinction␠a␠a,␠a␠of␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠difference␠between|␠is|␠a|␠a|␠a|1 1 1 1
2|␠the␠two?␠I|␠distinction|␠a|␠a|,|1 1 1 1
3|'m␠not␠sure␠I|␠a|␠of|␠a|,|1 1 1 1

 offplan ␠is␠be␠is␠a · ␠difference␠and␠difference, · ␠or␠a␠a,

 swap ␠is␠a␠a␠a · ␠distinction␠a␠a, · ␠a␠between␠a,

 flip ␠is␠a␠a␠a · ␠distinction␠a␠a, · ␠a␠of␠a,

 cut ␠is␠of␠a, · ␠a␠of␠a, · ␠a␠of␠a,

## 15 GUM_academic_enjambment-19 

输入 Systematically collecting large amounts of enjambment examples provides helpful 

原生 ␠resources␠for␠students␠to␠practice␠writing.␠This␠is␠a␠great␠way 

原文 ␠evidence␠to␠assess␠scholars’␠current␠claims,␠and␠may␠stimulate␠novel

### A8901 ␠resources␠for␠for␠for␠learners␠learners␠learners␠writing.... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠resources|␠for|␠for|␠for|3 4 4 4
2|␠practice␠writing.␠This|␠learners|␠learners|␠learners|␠writing|3 4 4 4
3|␠is␠a␠great␠way|.|.|.|.|4 4 4 4

 offplan ␠resources,␠for␠for · ␠example␠learners␠learners␠and · ␠teachers␠to␠teachers␠teachers

 swap ␠resources␠for␠for␠for · ␠learners␠learners␠learners␠writing · ␠learners...

 cut ␠resources␠for␠for␠for · ␠learners␠th␠and. · ␠learners␠th␠and.

### A8902 ␠resources␠forexamples␠for␠writing␠improving␠writing␠writing.␠writing␠writing␠writing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠resources|␠for|examples|␠for|1 1 1 1
2|␠practice␠writing.␠This|␠writing|␠improving|␠writing|␠writing|3 3 3 1
3|␠is␠a␠great␠way|.|␠writing|␠writing|␠writing|1 1 3 1

 offplan ␠resources␠forexamples␠for · ␠students␠studentsstudents's · .␠learning␠examples's

 swap ␠resources␠forexamples␠for · ␠writing␠understanding␠writing␠writing · .␠writing␠examples␠writing

 cut ␠material,,s · ...s · .␠has.s

### B8901 ␠resources␠for␠to␠to␠improve␠to␠to␠the␠writing␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠resources|␠for|␠to|␠to|4 4 4 4
2|␠practice␠writing.␠This|␠improve|␠to|␠to|␠the|4 4 4 4
3|␠is␠a␠great␠way|␠writing|␠to|␠to|␠to|4 4 4 4

 offplan ␠resources␠for␠for␠for · ␠learners..␠and · ␠learners␠and.␠has

 swap ␠resources␠for␠to␠to · ␠improve␠to␠to␠to · ␠writing␠to␠to␠to

 flip ␠resources␠for␠to␠to · ␠improve␠to␠to␠the · ␠writing␠to␠to␠to

 cut ␠resources␠tos␠to · ␠improve␠theos · .␠toss

### B8902 ␠guidance␠to,␠context,,,␠how␠to␠how,␠how 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠guidance|␠to|,|␠context|2 1 1 1
2|␠practice␠writing.␠This|,|,|,|␠how|1 1 1 1
3|␠is␠a␠great␠way|␠to|␠how|,|␠how|2 1 1 1

 offplan ␠guidance␠for␠evidence␠for · ␠students0␠sentence␠students · .␠The.␠What

 swap ␠guidance␠to,␠context · ,,,␠how · ␠to␠how,␠how

 flip ␠guidance␠to,␠context · ,,,␠how · ␠to␠how,␠how

 cut ␠guidance,,␠of · ␠students␠the,, · ␠and,,␠of

### C8901 ␠guidanceexamplesfor␠for␠the␠writing0␠and␠the␠writing.␠writing 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠guidance|examples|for|␠for|2 1 2 2
2|␠practice␠writing.␠This|␠the|␠writing|0|␠and|2 1 2 2
3|␠is␠a␠great␠way|␠the|␠writing|.|␠writing|2 1 1 2

 offplan ␠resources␠examples␠for␠and · ␠the␠writers␠and␠and · ␠the␠writers␠and␠and

 swap ␠guidance␠examples␠for␠and · ␠learners␠writers.␠and · ␠the␠the.␠and

 flip ␠guidanceexamplesfor␠and · ␠learners␠the.␠and · ␠helps␠writing.␠and

 cut ␠guidanceing␠for, · ␠foring,, · ␠for,,,

### C8902 ␠resources␠fors␠resources.␠students,.␠The␠studentss's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠resources|␠for|s|␠resources|1 1 1 1
2|␠practice␠writing.␠This|.|␠students|,|.|1 1 1 1
3|␠is␠a␠great␠way|␠The|␠students|s|'s|1 1 1 1

 offplan ␠resources␠a␠for␠resources · ␠a␠the␠a. · ␠A␠the␠a.

 swap ␠resources␠fors␠resources · .␠students,. · ␠The␠studentss's

 flip ␠resources␠fors␠resources · .␠students,. · ␠The␠studentss's

 cut ␠resources␠fors␠members · ␠to,s␠members · ␠to␠thes.

### D8901 ␠information␠the␠for␠for␠learners␠the␠writing␠writing␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠information|␠the|␠for|␠for|1 1 1 1
2|␠practice␠writing.␠This|␠learners|␠the|␠writing|␠writing|1 1 1 1
3|␠is␠a␠great␠way|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠resources␠for␠for␠for · ␠learners␠to␠learners␠and · ␠teachers␠teachers␠teachers␠to

 swap ␠information␠the␠for␠for · ␠learners␠the␠writing␠writing · ␠the␠the␠the␠the

 flip ␠information␠the␠for␠for · ␠learners␠the␠writing␠writing · ␠the␠the␠the␠the

 cut ␠information␠the␠for␠for · ␠writing,␠of␠of · ␠the␠the␠the␠of

### D8902 ␠resources␠the␠for␠for␠learners␠to␠the␠of␠their␠to␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠resources|␠the|␠for|␠for|3 3 1 1
2|␠practice␠writing.␠This|␠learners|␠to|␠the|␠of|3 1 1 1
3|␠is␠a␠great␠way|␠their|␠to|␠the|␠of|3 1 1 1

 offplan ␠resources␠aUnderstanding␠for · ␠learners1↵↵␠to · ␠improve␠a␠improve␠the

 swap ␠resources␠the␠for␠for · ␠learners␠to␠the␠of · ␠their␠to␠the␠of

 flip ␠resources␠the␠for␠for · ␠learners␠to␠the␠of · ␠their␠to␠the␠of

 cut ␠resources␠but␠the␠of · ␠the..␠of · ␠the␠of.␠of

### E8901 ␠resources␠for␠for␠for␠learners␠the␠the␠the␠understanding␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠resources|␠for|␠for|␠for|3 3 3 3
2|␠practice␠writing.␠This|␠learners|␠the|␠the|␠the|3 3 3 3
3|␠is␠a␠great␠way|␠understanding|␠of|␠of|␠of|3 3 3 3

 offplan ␠resources␠for␠for␠for · ␠learners␠writers␠writers␠learners · ␠to␠learners␠learners␠to

 swap ␠resources␠for␠for␠for · ␠learners␠the␠the␠the · ␠understanding␠of␠of␠of

 flip ␠resources␠for␠for␠for · ␠learners␠the␠the␠the · ␠understanding␠of␠of␠of

 cut ␠resources␠for␠for␠for · ␠learners␠and␠of␠of · ␠for␠and␠of␠of

### E8902 ␠guidance␠for␠a␠for␠writing,␠a,␠writing␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠resources␠for␠students␠to|␠guidance|␠for|␠a|␠for|1 1 1 1
2|␠practice␠writing.␠This|␠writing|,|␠a|,|1 1 1 1
3|␠is␠a␠great␠way|␠writing|␠a|␠a|,|1 1 1 1

 offplan ␠resources1␠for␠for · ␠writers␠of␠students␠writing · ␠essays.␠a,

 swap ␠guidance␠for␠a␠for · ␠writing,␠a, · ␠writing␠a␠a,

 flip ␠guidance␠for␠a␠for · ␠writing,␠a, · ␠writing␠a␠a,

 cut ␠guidance,␠a, · ␠and,␠a, · ␠a,␠a,

## 16 GUM_academic_enjambment-29 

输入 In Spanish tradition, enjambment (in Spanish, "encabalgamiento") is considered to take place when a pause suggested by poetic form (e 

原生 .g.,␠a␠pause␠in␠a␠poem)␠is␠followed␠by␠a 

原文 .g.␠at␠the␠end␠of␠a␠line␠or␠across␠hemist

### A8901 .g))␠the␠pause␠(␠of␠the␠poem))␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|)|)|␠the|4 4 4 4
2|␠in␠a␠poem)|␠pause|␠(|␠of|␠the|3 3 4 4
3|␠is␠followed␠by␠a|␠poem|)|)|␠the|3 4 4 4

 offplan .g))␠or · ␠a␠rhythm␠(␠( · e)))

 swap .g))␠the · ␠pause␠(␠is␠the · ␠pause␠(␠(␠the

 cut .g,␠by) · ␠is␠(␠is␠to · ))))

### A8902 .g)␠rhyme␠the␠first)␠meaning␠the␠word␠in␠end␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|)|␠rhyme|␠the|3 3 3 3
2|␠in␠a␠poem)|␠first|)|␠meaning|␠the|3 1 3 3
3|␠is␠followed␠by␠a|␠word|␠in|␠end|␠the|3 3 3 3

 offplan .g␠e␠rhyme␠the · ␠line␠and)␠of · ␠a␠word␠that,

 swap .g)␠rhyme␠the · ␠first)␠word␠the · ␠end␠in␠end␠the

 cut .g␠phraseoe · ,␠or)e · ,))e

### B8901 .g))␠the␠pauseand␠of␠the␠a␠the␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|)|)|␠the|4 4 4 4
2|␠in␠a␠poem)|␠pause|and|␠of|␠the|4 4 4 4
3|␠is␠followed␠by␠a|␠a|␠the|␠to|␠the|4 4 4 4

 offplan .g))) · ␠is␠the␠is␠the · ␠meaning␠of␠of␠poem

 swap .g))␠the · ␠endand␠of␠of · ␠a␠the␠to␠the

 flip .g))␠the · ␠pauseand␠of␠the · ␠a␠the␠to␠the

 cut .gaoa · ,)oa · ,␠tooa

### B8902 .g␠the,␠a,␠the,␠a)␠the,␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|␠the|,|␠a|2 1 2 1
2|␠in␠a␠poem)|,|␠the|,|␠a|2 2 2 2
3|␠is␠followed␠by␠a|)|␠the|,|␠a|3 2 2 2

 offplan .g␠the)) · ␠is␠the)␠but · ␠not␠pause)␠a

 swap .g␠the,␠a · ,␠the,␠a · )␠the,␠a

 flip .g␠the,␠a · ,␠the,␠a · )␠the,␠a

 cut .gñ,, · ␠orñ,, · ␠orñ,,

### C8901 .g␠the␠or␠or␠the␠poem)␠or␠the␠beginning␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|␠the|␠or|␠or|3 1 2 2
2|␠in␠a␠poem)|␠the|␠poem|)|␠or|2 1 1 2
3|␠is␠followed␠by␠a|␠the|␠beginning|␠the|␠the|2 1 1 2

 offplan .g)␠the␠or · ante␠rhyme␠is␠is · ␠useduated.␠and

 swap .g))␠or · ␠a␠poem␠the␠is · ␠not␠thethe␠and

 flip .g␠the,␠or · ␠the))␠is · ␠used␠end␠the␠and

 cut .g),) · ␠isos␠the, · ␠orio,,

### C8902 .␠"))␠is␠iss␠is␠not␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.|␠"|)|)|1 1 1 1
2|␠in␠a␠poem)|␠is|␠is|s|␠is|1 1 1 1
3|␠is␠followed␠by␠a|␠not|␠the|,|,|1 1 1 1

 offplan .g␠a)) · ␠is␠is␠a␠is · ␠a␠the␠a,

 swap .␠")) · ␠is␠iss␠is · ␠not␠the,,

 flip .␠")) · ␠is␠occurss␠is · ␠not␠the,,

 cut .)), · ␠orres,, · ␠orres,,

### D8901 .g,␠the)␠of,␠of␠the,␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|,|␠the|)|1 1 1 1
2|␠in␠a␠poem)|␠of|,|␠of|␠the|1 1 1 1
3|␠is␠followed␠by␠a|,|␠the|␠the|␠the|1 1 1 1

 offplan .g,␠or␠and · )␠and␠and␠and · ␠are␠areandand

 swap .g,␠the) · ␠of,␠of␠the · ,␠the␠the␠the

 flip .g,␠the) · ␠of,␠of␠the · ,␠the␠the␠the

 cut .g,)) · ␠is,␠the, · ␠or,,,

### D8902 .g)))␠is␠a␠is␠of␠a␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|)|)|)|3 1 1 1
2|␠in␠a␠poem)|␠is|␠a|␠is|␠of|3 3 1 1
3|␠is␠followed␠by␠a|␠a|␠the|␠the|␠of|3 1 1 1

 offplan .g␠a␠rhyme) · ␠is␠a␠The␠is · ␠a␠a)␠of

 swap .g))) · ␠is␠a␠is␠of · ␠a␠a␠the␠of

 flip .g))) · ␠is␠a␠is␠of · ␠a␠of␠the␠of

 cut .g))) · ␠is␠is)␠is · ))))

### E8901 .g␠the␠the␠the␠of␠of␠the␠the␠of␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|␠the|␠the|␠the|3 3 3 3
2|␠in␠a␠poem)|␠of|␠of|␠the|␠the|3 3 3 3
3|␠is␠followed␠by␠a|␠of|␠the|␠the|␠the|3 3 3 3

 offplan .g␠rhyme)) · ␠isly␠the␠the · ␠end␠rhythm␠of␠the

 swap .g␠the␠the␠the · ␠of␠of␠the␠the · ␠of␠the␠the␠the

 flip .g␠the␠the␠the · ␠of␠of␠the␠the · ␠of␠the␠the␠the

 cut .g))) · ␠isling␠the␠the · ␠a␠of␠of␠the

### E8902 .g,␠a,␠a␠a␠a,␠etc␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.g.,␠a␠pause|.g|,|␠a|,|1 1 1 1
2|␠in␠a␠poem)|␠a|␠a|␠a|,|4 1 1 1
3|␠is␠followed␠by␠a|␠etc|␠a|␠a|␠a|4 1 1 1

 offplan .g␠a)) · ␠is␠be␠a␠a · ␠pause␠a␠a,

 swap .g,␠a, · ␠a␠a␠a, · ␠etc␠a␠a␠a

 flip .g,␠a, · ␠a␠a␠a, · ␠etc␠a␠a␠a

 cut .g,␠a, · ␠a,␠a, · ␠etc,␠a,

## 17 GUM_podcast_pandemic-27 

输入 They found that this virus shares 80 to 90% of its DNA with the S 

原生 ARS␠coronavirus,␠which␠is␠the␠cause␠of␠the␠20 

原文 ARS␠virus,␠which␠is␠one␠of␠the␠reasons␠why␠it's

### A8901 ARS，␠virus␠virus...␠to␠which... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|，|␠virus|␠virus|3 4 4 3
2|␠is␠the␠cause␠of|.|.|.|␠to|4 4 4 1
3|␠the␠20|␠which|.|.|.|3 4 4 4

 offplan ARS␠virus␠virus␠virus · ,␠and.. · ␠The.␠that␠it

 swap ARS，␠virus␠virus · ...␠to · ␠which␠is..

 cut ARS␠␠virus␠virus · ..␠that. · ␠.␠that␠to

### A8902 ARS␠coronavirus␠virus␠the␠cause,␠which␠the␠is␠virus␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠coronavirus|␠virus|␠the|3 1 1 3
2|␠is␠the␠cause␠of|␠cause|,|␠which|␠the|3 1 1 3
3|␠the␠20|␠is|␠virus|␠was|␠the|3 3 1 3

 offplan ARS␠virus␠virus␠virus · .␠whichWhich␠The · ␠answer␠theWhich␠is

 swap ARS␠coronavirus␠virus␠the · ␠cause,␠which␠the · ␠is␠virus␠was␠the

 cut ARS␠virus␠virusivirus · ,␠virus,e · .␠virus病毒e

### B8901 ARS␠virus␠virus␠virus,7,␠virus,7,␠virus 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠virus|␠virus|␠virus|4 4 4 4
2|␠is␠the␠cause␠of|,|7|,|␠virus|4 4 4 4
3|␠the␠20|,|7|,|␠virus|4 4 4 4

 offplan ARS␠virus␠virus␠coronavirus · .2.␠Wu · han␠and␠has␠Zhou

 swap ARS␠virus␠virus␠virus · ,7,␠virus · ,2,␠virus

 flip ARS␠virus␠virus␠virus · ,7,␠virus · ,7,␠virus

 cut ARS␠viruss␠virus · .，s␠virus · .病毒s␠virus

### B8902 ARS␠virus,␠virus,␠and,␠virus..,␠virus 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠virus|,|␠virus|2 2 2 2
2|␠is␠the␠cause␠of|,|␠and|,|␠virus|2 2 1 2
3|␠the␠20|.|.|,|␠virus|1 2 2 2

 offplan ARS␠coronavirus␠virus␠virus · .␠The,␠that · ,␠the,␠virus

 swap ARS␠virus,␠virus · ,␠and,␠virus · ..,␠virus

 flip ARS␠virus,␠virus · ,␠and,␠virus · ..,␠virus

 cut ARS␠virus,␠virus · ,␠virus,␠virus · .␠virus,␠virus

### C8901 ARS␠virus␠virus␠virus,␠the2␠and␠the␠other␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠virus|␠virus|␠virus|4 3 1 1
2|␠is␠the␠cause␠of|,|␠the|2|␠and|2 1 1 2
3|␠the␠20|␠the|␠other|␠the|␠the|2 1 1 2

 offplan ARS␠coronavirus␠coronavirus␠and · ␠␠virus␠the␠the · ␠coronavirus␠virus␠virus␠and

 swap ARS␠virus␠virus␠and · ␠␠other␠the␠the · ␠coronavirus␠virus0␠and

 flip ARS␠virus␠virus␠and · ␠␠other␠the␠the · ␠coronavirus␠virus0␠and

 cut ARS␠virus␠virus␠virus · .,.. · ␠What␠the␠the.

### C8902 ARS␠human␠virus,␠and␠the,,␠the␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠human|␠virus|,|1 1 1 1
2|␠is␠the␠cause␠of|␠and|␠the|,|,|1 1 1 1
3|␠the␠20|␠the|␠the|,|,|1 1 1 1

 offplan ARS␠coronavirus␠virus␠virus · .␠which,␠and · ,␠the␠the,

 swap ARS␠human␠virus, · ␠and␠the,, · ␠the␠the,,

 flip ARS␠human␠virus, · ␠and␠the,, · ␠the␠the,,

 cut ARS␠virus␠virus, · ␠whichres,, · ␠and,,,

### D8901 ARS␠of␠virus␠virus,,␠the␠and␠the␠virus␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠of|␠virus|␠virus|4 1 1 1
2|␠is␠the␠cause␠of|,|,|␠the|␠and|1 1 1 1
3|␠the␠20|␠the|␠virus|␠the|␠the|4 1 1 1

 offplan ARS␠virus␠virus␠and · ␠is␠other␠the␠the · ␠coronavirus␠virus␠coronavirus␠The

 swap ARS␠of␠virus␠virus · ,␠the␠the␠and · ␠the␠virus␠the␠the

 flip ARS␠of␠virus␠virus · ,␠the␠the␠and · ␠the␠virus␠the␠the

 cut ARS,␠virus␠virus · .,␠the, · ␠virus,␠of,

### D8902 ARS␠coronavirus␠virus␠of␠the␠but.␠of␠which..↵␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠coronavirus|␠virus|␠of|3 1 1 1
2|␠is␠the␠cause␠of|␠the|␠but|.|␠of|4 1 1 1
3|␠the␠20|␠which|.|.↵|␠of|3 1 1 1

 offplan ARS␠coronavirus␠coronavirus␠of · ␠the␠they␠which␠that · ␠causes␠caused␠caused␠caused

 swap ARS␠coronavirus␠virus␠of · ␠the␠but.␠of · ␠which..↵␠of

 flip ARS␠coronavirus␠virus␠of · ␠the␠but.␠of · ␠which..↵␠of

 cut ARSar␠virus␠of · ␠the␠China,␠of · ␠which␠the␠virus␠of

### E8901 ARS␠virus,␠the␠virus␠and␠of␠the␠␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠virus|,|␠the|3 3 3 1
2|␠is␠the␠cause␠of|␠virus|␠and|␠of|␠the|3 3 3 1
3|␠the␠20|␠|␠the|.|␠the|3 1 3 1

 offplan ARS␠coronavirus␠virus␠virus · ,␠coronavirus.. · ␠␠coronavirus.␠the

 swap ARS␠virus,␠the · ␠virus␠and␠of␠the · ␠␠the.␠the

 flip ARS␠virus,␠the · ␠virus␠and␠of␠the · ␠␠the.␠the

 cut ARS␠virus11 · .␠and.. · .␠and..

### E8902 ARS␠of␠a,␠and␠the␠a,␠virus␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ARS␠coronavirus,␠which|ARS|␠of|␠a|,|1 1 1 1
2|␠is␠the␠cause␠of|␠and|␠the|␠a|,|1 1 1 1
3|␠the␠20|␠virus|␠a|␠a|,|1 1 1 1

 offplan ARS␠of., · ␠can,., · ␠can,.,

 swap ARS␠of␠a, · ␠and␠the␠a, · ␠virus␠a␠a,

 flip ARS␠of␠a, · ␠and␠the␠a, · ␠virus␠a␠a,

 cut ARS.␠a, · ␠which␠a␠a, · ␠a,␠a,

## 18 GUM_bio_padalecki-10 

输入 In 1998, Padalecki and his partner Chris Cardenas 

原生 ,␠along␠with␠other␠members␠of␠the␠group,␠founded␠the␠group 

原文 ␠won␠the␠National␠Forensic␠League␠national␠championship␠in␠Duo␠Interpretation

### A8901 ␠were␠been␠the␠the␠first␠in␠of␠to␠use␠establish␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|␠were|␠been|␠the|␠the|4 4 4 4
2|␠members␠of␠the␠group|␠first|␠in|␠of|␠to|3 4 4 3
3|,␠founded␠the␠group|␠use|␠establish|␠to|␠the|3 3 4 3

 offplan ,␠founded␠to␠the · ␠company␠in,␠the · ␠name␠to,␠and

 swap ,␠been␠the␠the · ␠first␠to␠of␠to · ␠create␠␠the␠the

 cut ,␠ch␠the␠to · ␠the␠c␠of, · ␠and␠c␠of.

### A8902 ,␠a␠created␠the␠first␠a␠for␠the␠␠in.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|,|␠a|␠created|␠the|1 1 1 1
2|␠members␠of␠the␠group|␠first|␠a|␠for|␠the|1 1 1 1
3|,␠founded␠the␠group|␠|␠in|.|␠the|1 1 1 1

 offplan ,␠a␠provide␠the · ␠␠and,, · ␠and␠a,,

 swap ,␠a␠created␠the · ␠first␠a␠a␠the · ␠first␠a.␠the

 cut ,␠was,es · ,,,es · ,,,,

### B8901 ,␠to␠to␠were␠the␠to␠to␠the␠␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|,|␠to|␠to|␠were|3 3 4 4
2|␠members␠of␠the␠group|␠the|␠to|␠to|␠the|3 3 4 4
3|,␠founded␠the␠group|␠|␠to|␠to|␠of|4 4 4 4

 offplan ,␠to␠the␠were · ␠in␠the,, · ␠the␠city,,

 swap ,␠to␠to␠were · ␠the␠to␠to␠the · ␠to␠to␠to␠of

 flip ,␠to␠to␠were · ␠the␠to␠to␠the · ␠␠to␠to␠of

 cut ,␠to␠to␠were · ␠a␠to␠to␠to · ␠to␠to␠to␠to

### B8902 ,,,␠they,␠the,␠they,,,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|,|,|,|␠they|2 1 1 1
2|␠members␠of␠the␠group|,|␠the|,|␠they|2 1 1 1
3|,␠founded␠the␠group|,|,|,|␠they|2 1 1 1

 offplan ␠were␠were,␠were · ,␠to␠to␠a · ␠to␠the,␠to

 swap ,␠were,␠they · ,␠the,␠they · ,,,␠they

 flip ,␠were,␠they · ,␠the,␠they · ,,,␠they

 cut ,␠were,␠County · ,,,, · ␠and,,,

### C8901 ␠were␠their0␠first␠to␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|␠were|␠their|0|␠first|2 1 1 1
2|␠members␠of␠the␠group|␠to|␠the|␠the|␠and|2 1 2 2
3|,␠founded␠the␠group|␠the|␠the|␠the|␠the|2 2 2 2

 offplan ␠were␠and␠their␠the · ␠first␠marriage␠their␠and · ␠their␠married␠their␠and

 swap ␠were␠theirtheir␠were · ␠␠the␠their␠and · ␠their␠their␠their␠and

 flip ␠were␠their␠their␠first · ␠to␠the␠the␠a · ␠new␠of␠the␠and

 cut ␠wereown␠their␠their · ␠first␠of.. · ␠A...

### C8902 ,␠a␠a,␠were0,␠member␠of␠the,␠who 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|,|␠a|␠a|,|1 1 1 1
2|␠members␠of␠the␠group|␠were|0|,|␠member|1 1 1 1
3|,␠founded␠the␠group|␠of|␠the|,|␠who|1 1 1 1

 offplan ␠were␠a␠a, · ␠and␠a,, · ␠and␠a␠a,

 swap ,␠a␠a, · ␠were0,␠member · ␠of␠the,␠who

 flip ,␠a␠a, · ␠were0,␠member · ␠of␠the,␠who

 cut ,reds, · ␠werereds, · ␠andreds␠members

### D8901 ,␠were␠were␠were␠a␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|,|␠were|␠were|␠were|1 1 1 1
2|␠members␠of␠the␠group|␠a|␠the|␠the|␠and|1 1 1 1
3|,␠founded␠the␠group|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠were␠were␠were␠were · ␠a␠first␠and␠the · ␠first␠of␠and␠the

 swap ,␠were␠were␠were · ␠a␠the␠the␠and · ␠the␠the␠the␠the

 flip ,␠were␠were␠were · ␠a␠the␠the␠and · ␠the␠the␠the␠the

 cut ,,,, · ␠and,,, · ␠and,,,

### D8902 ␠were␠were␠were␠of␠a␠to␠the␠of␠a␠to␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|␠were|␠were|␠were|␠of|1 1 1 1
2|␠members␠of␠the␠group|␠a|␠to|␠the|␠of|3 1 1 1
3|,␠founded␠the␠group|␠a|␠to|␠of|␠of|3 1 1 1

 offplan ␠were␠founded␠were␠founded · ␠a␠a␠in␠in · ␠a␠company␠a␠of

 swap ␠were␠were␠were␠of · ␠a␠to␠the␠of · ␠a␠to␠of␠of

 flip ␠were␠were␠were␠of · ␠a␠to␠the␠of · ␠a␠to␠of␠of

 cut ␠were␠were␠were␠were · ␠married␠in,␠were · ␠were␠were␠were␠were

### E8901 ,␠the␠the␠the␠␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|,|␠the|␠the|␠the|3 1 1 1
2|␠members␠of␠the␠group|␠|␠the|␠the|␠the|3 1 1 1
3|,␠founded␠the␠group|␠the|␠the|␠the|␠the|2 1 1 1

 offplan ,␠to␠the␠the · ␠␠group,␠and · ␠the␠to␠the␠the

 swap ,␠the␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 flip ,␠the␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 cut ,ly␠of␠of · ␠the␠and,, · ␠of␠and,,

### E8902 ␠founded␠a␠a,␠which,␠a,␠and␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠along␠with␠other|␠founded|␠a|␠a|,|1 1 1 1
2|␠members␠of␠the␠group|␠which|,|␠a|,|1 1 1 1
3|,␠founded␠the␠group|␠and|␠a|␠a|,|1 1 1 1

 offplan ␠founded␠a␠a␠a · ␠nonprofit,␠law, · ␠law,␠law,

 swap ␠founded␠a␠a, · ␠which,␠a, · ␠and␠a␠a,

 flip ␠founded␠a␠a, · ␠which,␠a, · ␠and␠a␠a,

 cut ␠founded,␠a, · ␠which,␠a, · ␠and,␠a,

## 19 GUM_voyage_tulsa-7 

输入 Tulsa lies in northeastern Oklahoma, at the convergence of the Great Plains and the Ozark Plateau, and receives 

原生 ␠a␠high␠volume␠of␠precipitation.␠The␠city␠is␠located␠in␠the 

原文 ␠an␠average␠of␠40␠inches␠of␠precipitation␠each␠year,

### A8901 ␠a␠␠from␠rainfall....␠What␠.␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠|␠from|␠rainfall|2 4 4 3
2|␠precipitation.␠The␠city|.|.|.|.|4 4 4 3
3|␠is␠located␠in␠the|␠What|␠|.|␠to|3 4 4 4

 offplan ␠a␠␠from␠ · ␠the␠.. · ␠Oklahoma..␠the

 swap ␠a␠␠from␠rainfall · .... · ␠What␠..

 cut ␠a␠␠from␠rainfall · ␠and... · ␠.␠from.

### A8902 ␠a␠approximately␠approximately␠precipitation␠of␠annual␠amount␠the.␠The␠annual␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠approximately|␠approximately|␠precipitation|1 1 1 1
2|␠precipitation.␠The␠city|␠of|␠annual|␠amount|␠the|1 1 1 1
3|␠is␠located␠in␠the|.|␠The|␠annual|␠the|1 1 1 1

 offplan ␠a␠approximately␠approximately␠precipitation · ␠of␠of␠amount␠of · ␠rainfall␠The␠annually␠The

 swap ␠a␠approximately␠approximately␠precipitation · ␠of␠from␠annually␠the · .␠from␠rainfall␠the

 cut ␠a␠from,e · ,.,,, · ␠and.,,,

### B8901 ␠a␠rainfall␠from␠rainfall␠from␠The␠that␠rainfall␠is␠the␠to␠rainfall 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠rainfall|␠from|␠rainfall|4 4 4 4
2|␠precipitation.␠The␠city|␠from|␠The|␠that|␠rainfall|4 4 4 4
3|␠is␠located␠in␠the|␠is|␠the|␠to|␠rainfall|4 4 4 4

 offplan ␠a␠from␠from␠rainfall · .␠and.␠the · ␠average␠from␠is␠river

 swap ␠a␠rainfall␠from␠rainfall · ␠from␠The␠that␠rainfall · ␠is␠to␠the␠rainfall

 flip ␠a␠rainfall␠from␠rainfall · ␠from␠The␠that␠rainfall · ␠is␠the␠to␠rainfall

 cut ␠aass · ␠from␠fromo␠Oklahoma · ␠windsaos

### B8902 ␠␠from␠from␠precipitation␠annually␠the,␠precipitation.␠the.␠annually 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠|␠from|␠from|␠precipitation|3 2 2 2
2|␠precipitation.␠The␠city|␠annually|␠the|,|␠precipitation|3 2 2 2
3|␠is␠located␠in␠the|.|␠the|.|␠annually|2 2 2 2

 offplan ␠␠the␠significant␠rainfall · ␠of␠the␠␠Oklahoma · ␠␠rain␠␠rainfall

 swap ␠␠from␠from␠precipitation · ␠annually␠the,␠precipitation · .␠the,␠precipitation

 flip ␠␠from␠from␠precipitation · ␠annually␠the,␠precipitation · .␠the,␠precipitation

 cut ␠␠the,␠County · ,,,␠region · ,,,␠region

### C8901 ␠a␠rainfall,␠its␠average␠rainfall␠its␠and␠its␠rainfall␠its␠its 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠rainfall|,|␠its|2 1 1 2
2|␠precipitation.␠The␠city|␠average|␠rainfall|␠its|␠and|1 1 1 1
3|␠is␠located␠in␠the|␠its|␠rainfall|␠its|␠its|2 1 2 2

 offplan ␠a␠rainfall␠from␠from · ␠␠to␠to␠and · ␠from␠The␠the␠The

 swap ␠a␠rainfall0␠rainfall · ␠of000 · ␠inchesmmmm0

 flip ␠a␠rainfall,␠its · ␠average␠average␠its␠and · ␠its␠rainfall␠its␠its

 cut ␠ay,, · ␠the,,, · ␠and,,,

### C8902 ␠a␠precipitation,␠rainfall,␠the,,␠and␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠precipitation|,|␠rainfall|4 1 1 1
2|␠precipitation.␠The␠city|,|␠the|,|,|1 1 1 1
3|␠is␠located␠in␠the|␠and|␠the|,|,|1 1 1 1

 offplan ␠a␠a␠a’s · ␠of␠its␠from␠of · ␠the␠The..

 swap ␠a␠precipitation,␠rainfall · ␠of0,, · ␠in␠rainfall,,

 flip ␠a␠precipitation,␠rainfall · ,␠the,, · ␠and␠the,,

 cut ␠ared,, · ␠orred,, · ␠and,,,

### D8901 ␠a␠the␠the␠from␠the␠the␠the␠the␠Missouri␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠the|␠the|␠from|1 1 1 1
2|␠precipitation.␠The␠city|␠the|␠the|␠the|␠the|1 1 1 1
3|␠is␠located␠in␠the|␠Missouri|␠the|␠the|␠the|1 1 1 1

 offplan ␠a␠the␠from␠from · ␠the␠rain␠the␠the · ␠rivers␠The␠the␠The

 swap ␠a␠the␠the␠from · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠a␠the␠the␠from · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠a␠the␠from␠of · ␠the␠the␠from␠of · ␠the␠the␠of␠of

### D8902 ␠more␠about␠from␠of␠the␠but␠from␠of␠the␠but␠from␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠more|␠about|␠from|␠of|3 1 1 1
2|␠precipitation.␠The␠city|␠the|␠but|␠from|␠of|1 1 1 1
3|␠is␠located␠in␠the|␠the|␠but|␠from|␠of|3 1 1 1

 offplan ␠more␠about␠from␠of · ␠the␠but␠from␠of · ␠the␠the␠From␠of

 swap ␠more␠about␠from␠of · ␠the␠but␠from␠of · ␠the␠but␠from␠of

 flip ␠more␠about␠from␠of · ␠the␠but␠from␠of · ␠the␠but␠from␠of

 cut ␠more␠the␠from␠of · ␠precipitation␠of␠from␠of · ␠inches␠of␠from␠of

### E8901 ␠a␠the␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠a|␠the|␠the|␠the|4 1 1 1
2|␠precipitation.␠The␠city|␠|␠the|␠the|␠the|3 1 1 1
3|␠is␠located␠in␠the|␠|␠the|␠the|␠the|3 1 1 1

 offplan ␠a␠the␠the. · ␠␠the.␠the · .␠the.␠the

 swap ␠a␠the␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 flip ␠a␠the␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 cut ␠a␠and1␠of · ␠␠and1. · ␠of␠and11

### E8902 ␠its␠a␠a␠rainfall␠of␠a␠a,␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠high␠volume␠of|␠its|␠a|␠a|␠rainfall|4 1 1 1
2|␠precipitation.␠The␠city|␠of|␠a|␠a|,|1 1 1 1
3|␠is␠located␠in␠the|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠its␠a␠a␠rainfall · ␠of␠a␠a, · ␠which␠A␠a␠a

 swap ␠its␠a␠a␠rainfall · ␠of␠a␠a, · ␠a␠a␠a␠a

 flip ␠its␠a␠a␠rainfall · ␠of␠a␠a, · ␠a␠a␠a␠a

 cut ␠its␠of␠a, · ␠which,␠a, · ␠is,␠a,

## 20 GUM_whow_skittles-6 

输入 All you need to do is place your favorite combination of Skittles candies 

原生 ␠and␠a␠cup␠of␠coffee.␠You␠can␠also␠add␠a␠few 

原文 ␠into␠a␠glass␠or␠bottle␠of␠vodka␠and␠wait␠for␠it␠to

### A8901 ␠and␠in␠in␠and␠you␠..␠How␠.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠in|␠in|␠and|4 4 4 4
2|␠coffee.␠You␠can|␠you|␠|.|.|3 4 4 4
3|␠also␠add␠a␠few|␠How|␠|.|.|3 4 4 4

 offplan ␠and␠and␠in␠and · ␠a␠the.␠you · ␠can␠be␠will␠to

 swap ␠and␠in␠in␠and · ␠and␠.␠and · ␠you␠and..

 cut ␠and␠:␠and · ␠you,␠of␠to · ␠your␠␠the.

### A8902 ␠and␠then␠make␠then␠into␠a␠candy␠the␠way␠you␠make␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠then|␠make|␠then|1 1 1 1
2|␠coffee.␠You␠can|␠into|␠a|␠candy|␠the|1 1 1 1
3|␠also␠add␠a␠few|␠way|␠you|␠make|␠you|3 1 1 1

 offplan ␠and␠thenmake␠your · ␠own␠in␠collection. · ␠You␠mixmake␠of

 swap ␠and␠then␠make␠then · ␠into␠for␠make␠the · ␠candy␠a␠make␠the

 cut ␠and␠and␠candiesa · ␠in␠in␠candiesa · ,␠and␠youa

### B8901 ␠and␠candy␠to␠candy␠in␠to␠to␠candy.␠to␠to␠candy 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠candy|␠to|␠candy|4 4 4 4
2|␠coffee.␠You␠can|␠in|␠to|␠to|␠candy|3 4 4 4
3|␠also␠add␠a␠few|.|␠to|␠to|␠candy|4 4 4 4

 offplan ␠and␠and,␠candies · ␠in␠your.␠candies · .␠box.␠candies

 swap ␠and2␠to␠candy · ␠in␠to␠to␠candy · .␠to␠the␠candy

 flip ␠and␠candy␠to␠candy · ␠in␠to␠to␠candy · .␠to␠to␠candy

 cut ␠and␠tos␠candies · ␠in␠tos␠candy · .␠to␠to␠candy

### B8902 ␠and␠candy,␠candy␠and␠candy,␠candy␠and␠candy␠candy␠candy 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠candy|,|␠candy|2 1 2 1
2|␠coffee.␠You␠can|␠and|␠candy|,|␠candy|2 1 2 1
3|␠also␠add␠a␠few|␠and|␠candy|␠candy|␠candy|2 1 2 1

 offplan ␠and␠then␠candies␠candies · .␠Then↵↵␠candies · ␠candies␠candies␠candies␠candies

 swap ␠and␠candy,␠candy · ␠and␠candy,␠candy · ␠and␠candy␠candy␠candy

 flip ␠and␠candy,␠candy · ␠and␠candy,␠candy · ␠and␠candy␠candy␠candy

 cut ␠and␠and,␠chocolate · .ata,␠chocolate · ␠andate,␠chocolate

### C8901 ␠and␠your␠and␠and␠your␠your␠your␠your␠your␠your␠your␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠your|␠and|␠and|2 1 2 2
2|␠coffee.␠You␠can|␠your|␠your|␠your|␠your|2 1 1 2
3|␠also␠add␠a␠few|␠your|␠your|␠your|␠and|2 1 1 2

 offplan ␠on␠and␠and␠and · ␠you␠and␠the␠and · ␠and␠the␠your␠and

 swap ␠and␠your␠and␠and · ␠your␠your0␠and · ␠your␠your0␠and

 flip ␠and␠and␠and␠and · ␠and␠your␠your␠and · ␠and␠and␠your␠and

 cut ␠and␠and,␠and · ␠then␠your␠your, · ␠and␠your␠your.

### C8902 ,␠a,,␠and␠a,,␠in0,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|,|␠a|,|,|1 1 1 1
2|␠coffee.␠You␠can|␠and|␠a|,|,|1 1 1 1
3|␠also␠add␠a␠few|␠in|0|,|,|1 1 1 1

 offplan ␠in␠then␠in, · ␠and␠the␠a, · ␠and␠the␠a,

 swap ,␠a,, · ␠and␠a,, · ␠in0,,

 flip ,␠a,, · ␠and␠a,, · ␠in0,,

 cut ,red,, · ␠and,s, · ␠candieserss,

### D8901 ␠and␠the␠and␠and␠the␠the␠the␠and␠and␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠the|␠and|␠and|1 1 1 1
2|␠coffee.␠You␠can|␠the|␠the|␠the|␠and|1 1 1 1
3|␠also␠add␠a␠few|␠and|␠the|␠the|␠and|1 1 1 1

 offplan ␠and␠and␠and␠and · ␠and␠and␠in␠and · ␠and␠aand␠and

 swap ␠and␠the␠and␠and · ␠the␠the␠the␠and · ␠and␠the␠the␠and

 flip ␠and␠the␠and␠and · ␠the␠the␠the␠and · ␠and␠the␠the␠and

 cut ,,,, · ␠and,,, · ␠and,␠in,

### D8902 ␠and␠then␠candy␠of␠your␠and␠candy␠of␠your␠You␠your␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠then|␠candy|␠of|3 4 3 1
2|␠coffee.␠You␠can|␠your|␠and|␠candy|␠of|3 4 3 1
3|␠also␠add␠a␠few|␠your|␠You|␠your|␠of|3 4 1 1

 offplan ␠and␠then)␠of · ␠your␠candies␠candies␠candies · ␠candies␠then␠candies␠will

 swap ␠and␠then␠candy␠of · ␠your␠but␠candy␠of · ␠your␠but␠candy␠of

 flip ␠and␠then␠candy␠of · ␠your␠and␠candy␠of · ␠your␠You␠your␠of

 cut ␠and␠and␠candies␠will · ␠be␠you␠candy␠will · ␠be␠you␠candy␠will

### E8901 ␠and␠and␠and␠the␠candy␠the␠the␠the␠number␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠and|␠and|␠the|3 1 1 1
2|␠coffee.␠You␠can|␠candy|␠the|␠the|␠the|2 1 1 1
3|␠also␠add␠a␠few|␠number|␠and|␠the|␠the|3 3 1 1

 offplan ␠and␠and␠in, · ␠and␠candy␠and. · ␠and␠and,␠and

 swap ␠and␠and␠and␠the · ␠candy␠the␠the␠the · ␠number␠and␠the␠the

 flip ␠and␠and␠and␠the · ␠candy␠the␠the␠the · ␠number␠and␠the␠the

 cut ␠and␠and␠and␠and · ␠and␠and␠candies␠and · ␠in␠and␠and␠and

### E8902 ␠and␠and␠a,␠a␠a␠a␠a␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠a␠cup␠of|␠and|␠and|␠a|,|1 1 1 1
2|␠coffee.␠You␠can|␠a|␠a|␠a|␠a|1 1 1 1
3|␠also␠add␠a␠few|␠a|␠a|␠a|,|1 1 1 1

 offplan ␠and␠and␠a, · ␠and␠bag␠a, · ␠and␠and␠a,

 swap ␠and␠and␠a, · ␠a␠a␠a␠a · ␠a␠a␠a␠a

 flip ␠and␠and␠a, · ␠a␠a␠a␠a · ␠a␠a␠a␠a

 cut ␠and,␠a, · ␠and,␠a, · ␠and,␠a,

## 21 GUM_court_property-67 

输入 So what are you suggesting would have been the proper process that is due under these circumstances to protect 

原生 ␠the␠rights␠of␠the␠individual?␠The␠process␠that␠would␠have␠been 

原文 ␠the␠property␠that␠you␠acknowledge␠the␠plaintiffs␠--␠in␠which␠the␠plaintiffs

### A8901 ␠the␠public??↵↵Translate␠to..␠The?↵↵?↵↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠public|?|?↵↵|3 3 4 3
2|␠individual?␠The␠process|Translate|␠to|.|.|3 4 4 4
3|␠that␠would␠have␠been|␠The|?↵↵|?↵↵|␠the|3 4 4 3

 offplan ␠the␠public?␠the · ␠process␠to.↵↵␠I · ..␠is␠to

 swap ␠the␠against?␠the · ␠damage?␠of? · ␠the␠to?␠the

 cut ␠the␠(?? · ?↵↵␠␠of? · ????

### A8902 ␠the␠data␠ensure␠the␠data␠and␠ensure␠the␠data␠data␠data␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠data|␠ensure|␠the|1 1 1 1
2|␠individual?␠The␠process|␠data|␠and|␠ensure|␠the|1 1 1 1
3|␠that␠would␠have␠been|␠data|␠data|␠data|␠the|1 1 1 1

 offplan ␠the␠data␠be␠the · ␠data␠but␠data␠be · ␠protected␠be␠be␠have

 swap ␠the␠data␠ensure␠the · ␠data␠and␠ensure␠the · ␠data␠The␠data␠the

 cut ␠the␠is,o · ,,,, · ␠and,,,

### B8901 ␠the␠␠of␠the␠␠of␠of␠of␠the␠␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠|␠of|␠the|3 3 4 4
2|␠individual?␠The␠process|␠|␠of|␠of|␠of|3 4 4 4
3|␠that␠would␠have␠been|␠the|␠|␠to|␠the|3 3 4 4

 offplan ␠the␠rights??↵↵ · I␠have.␠said · .␠I.␠the

 swap ␠the␠␠of␠the · ␠␠of␠of␠of · ␠the␠and␠to␠the

 flip ␠the␠␠of␠the · ␠␠of␠of␠of · ␠the␠␠to␠the

 cut ␠the'so␠the · ␠the␠thatss · ␠and␠thess

### B8902 ␠the␠the,␠and␠the␠the,␠be␠the␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠the|,|␠and|2 1 1 1
2|␠individual?␠The␠process|␠the|␠the|,|␠be|2 1 1 1
3|␠that␠would␠have␠been|␠the|␠the|,|␠and|2 1 1 1

 offplan ␠the␠system␠the␠but · ␠I␠the␠is␠but · ␠not␠but␠but␠but

 swap ␠the␠the,␠and · ␠the␠the,␠be · ␠the␠the,␠and

 flip ␠the␠the,␠and · ␠the␠the,␠be · ␠the␠the,␠and

 cut ␠the␠the,␠of · ␠the␠of,␠of · ␠the␠of,␠of

### C8901 ␠the␠person␠the␠the␠person?↵↵␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠person|␠the|␠the|2 1 1 2
2|␠individual?␠The␠process|␠person|?↵↵|␠the|␠and|2 1 2 2
3|␠that␠would␠have␠been|␠the|␠the|␠the|␠the|2 1 2 2

 offplan ␠the␠rights␠the␠and · ␠the␠of␠the␠the · ␠people␠of␠the␠the

 swap ␠the␠thethe␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠equipment␠the␠the · ␠the␠the␠the␠and · ␠the␠other␠the␠and

 cut ␠the␠the?↵↵?↵↵ · ␠↵↵↵↵↵↵ · A.␠the,

### C8902 ␠the␠thes␠rights␠of␠the?␠rights␠of␠thes␠members 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠the|s|␠rights|1 1 1 1
2|␠individual?␠The␠process|␠of|␠the|?|␠rights|1 1 1 1
3|␠that␠would␠have␠been|␠of|␠the|s|␠members|1 1 1 1

 offplan ␠the␠the␠␠rights · ␠of␠the␠be?↵↵ · The␠the↵↵?↵↵

 swap ␠the␠thes␠rights · ␠of␠the?␠rights · ␠of␠thes␠members

 flip ␠the␠thes␠rights · ␠of␠the?␠rights · ␠of␠thes␠members

 cut ␠the␠ands's · ␠rights␠ands␠rights · ??s's

### D8901 ␠the␠company␠the␠the␠company␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠company|␠the|␠the|1 1 1 1
2|␠individual?␠The␠process|␠company|␠the|␠the|␠the|3 1 1 1
3|␠that␠would␠have␠been|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠rights␠and␠and · ␠the␠rights␠of␠the · ␠people?␠and␠and

 swap ␠the␠company␠the␠the · ␠company␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠company␠the␠the · ␠company␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠the?? · ␠␠the␠the␠of · ␠the␠the␠of␠of

### D8902 ␠the␠be␠the␠of␠the␠but␠the␠of␠the␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠be|␠the|␠of|3 3 1 1
2|␠individual?␠The␠process|␠the|␠but|␠the|␠of|3 1 1 1
3|␠that␠would␠have␠been|␠the|␠but|␠the|␠of|3 3 3 1

 offplan ␠the␠rights␠The?↵↵ · I)↵↵␠would · ␠have␠been␠be␠have

 swap ␠the␠be␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 flip ␠the␠be␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 cut ␠the␠the␠the? · ␠?.? · ?↵???

### E8901 ␠the␠and␠the␠the␠and␠and␠the␠the␠and␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠and|␠the|␠the|2 3 3 3
2|␠individual?␠The␠process|␠and|␠and|␠the|␠the|2 3 1 1
3|␠that␠would␠have␠been|␠and|␠the|␠the|␠the|2 1 1 1

 offplan ␠the␠and?␠the · ␠and␠and?. · ␠the␠and.␠the

 swap ␠the␠and␠the␠the · ␠and␠and␠the␠the · ␠and␠the␠the␠the

 flip ␠the␠and␠the␠the · ␠and␠and␠the␠the · ␠and␠the␠the␠the

 cut ␠the␠and␠of␠of · ␠the␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠the␠and␠a,␠and␠and␠a,␠and␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠rights␠of␠the|␠the|␠and|␠a|,|1 1 1 1
2|␠individual?␠The␠process|␠and|␠and|␠a|,|1 1 1 1
3|␠that␠would␠have␠been|␠and|␠a|␠a|,|1 1 1 1

 offplan ␠the␠existing␠a, · ␠b␠and␠a, · ␠b␠b␠a,

 swap ␠the␠and␠a, · ␠and␠and␠a, · ␠and␠a␠a,

 flip ␠the␠and␠a, · ␠and␠and␠a, · ␠and␠a␠a,

 cut ␠the,␠a, · ␠the,␠a, · ␠the,␠a,

## 22 GUM_vlog_pregnant-20 

输入 It's life-changing, and so for the first couple of weeks that's all 

原生 ␠I␠can␠say␠about␠it.␠I've␠been␠trying␠to␠get 

原文 ␠I␠could␠focus␠on,␠was␠how␠life-changing␠it␠was␠and

### A8901 ␠I,..␠I,.␠to␠the... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|,|.|.|3 4 4 4
2|␠it.␠I've|␠I|,|.|␠to|3 4 4 4
3|␠been␠trying␠to␠get|␠the|.|.|.|4 4 4 4

 offplan ␠I␠focus.␠I · 'm␠on.␠and · ␠I␠.␠and

 swap ␠I␠people,␠and · ␠I␠just.␠the · ␠first...

 cut ␠I... · ␠A... · ␠B␠B..

### A8902 ␠I␠I␠been␠I'm␠I␠making␠I'm␠a␠making␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠I|␠been|␠I|1 1 1 1
2|␠it.␠I've|'m|␠I|␠making|␠I|3 1 3 1
3|␠been␠trying␠to␠get|'m|␠a|␠making|␠I|3 1 1 1

 offplan ␠I␠I␠that␠is · ␠I␠I␠life␠have · ␠been␠I␠been␠have

 swap ␠I␠I␠that␠I · 've␠been␠make␠I · 'm␠a␠make␠I

 cut ␠I␠was이a · ␠␠wasIa · ␠␠IIa

### B8901 ␠I␠I␠that␠I's␠that␠I␠my␠life␠have␠that␠my 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠I|␠that|␠I|3 4 4 4
2|␠it.␠I've|'s|␠that|␠I|␠my|4 4 4 4
3|␠been␠trying␠to␠get|␠life|␠have|␠that|␠my|4 4 4 4

 offplan ␠I␠have␠that␠has · ␠been␠to␠been␠has · ␠been␠I␠been␠been

 swap ␠I␠I␠that␠I · 's␠that␠I␠my · ␠life␠have␠that␠my

 flip ␠I␠I␠that␠I · 's␠that␠I␠my · ␠life␠have␠that␠my

 cut ␠I's␠i's · .'so's · ␠it␠theo's

### B8902 ␠I␠I,␠I've␠been,␠I've␠been,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠I|,|␠I|2 1 1 1
2|␠it.␠I've|'ve|␠been|,|␠I|1 1 1 1
3|␠been␠trying␠to␠get|'ve|␠been|,|␠I|1 1 1 1

 offplan ␠I␠I␠I␠But · ␠I's␠I␠been · ␠I␠little␠I␠I

 swap ␠I␠I,␠I · 've␠been,␠I · 've␠been,␠I

 flip ␠I␠I,␠I · 've␠been,␠I · 've␠been,␠I

 cut ␠I␠I,'s · ␠been␠I,'s · ,,,'s

### C8901 ␠I␠time␠the␠I␠I␠my␠my␠I␠my␠my␠my␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠time|␠the|␠I|2 1 1 1
2|␠it.␠I've|␠I|␠my|␠my|␠I|1 1 2 2
3|␠been␠trying␠to␠get|␠my|␠my|␠my|␠and|2 1 2 1

 offplan ␠I␠I␠I␠I · ␠I␠I␠I␠and · ␠I␠I␠I␠and

 swap ␠I␠time␠I␠I · ␠have␠my␠I␠I · ␠have␠my␠my␠and

 flip ␠I␠time␠the␠I · ␠I␠my␠my␠and · ␠my␠have␠my␠and

 cut ␠I␠the.. · ␠I␠the.. · ␠I␠the␠the.

### C8902 ␠I␠been.␠life-changing␠beens,␠and␠thes␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠been|.|␠life|1 1 1 1
2|␠it.␠I've|-changing|␠been|s|,|1 1 1 1
3|␠been␠trying␠to␠get|␠and|␠the|s|␠life|1 1 1 1

 offplan ␠I␠I␠been␠I · 've␠been., · ␠can␠what␠a,

 swap ␠I␠been.␠life · -changing␠beens, · ␠I␠thes␠life

 flip ␠I␠been.␠life · -changing␠beens, · ␠and␠thes␠life

 cut ␠I.,␠members · .␠a,, · ␠and,,,

### D8901 ␠I␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠the|␠the|␠the|1 1 1 1
2|␠it.␠I've|␠the|␠the|␠the|␠the|1 1 1 1
3|␠been␠trying␠to␠get|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠I␠been␠I␠I · 've␠the␠I␠and · ␠I␠have␠I␠I

 swap ␠I␠the␠the␠the · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠I␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠I␠the␠the, · ␠the␠I␠I␠of · ␠my,␠the,

### D8902 ␠I␠I␠I␠of␠my␠I␠I␠of␠my␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠I|␠I|␠of|3 3 4 1
2|␠it.␠I've|␠my|␠I|␠I|␠of|3 1 1 1
3|␠been␠trying␠to␠get|␠my|␠I|␠I|␠of|3 3 1 1

 offplan ␠I␠I␠I␠have · ␠to␠been␠I␠to · ␠be␠I␠have␠of

 swap ␠I␠I␠I␠of · ␠my␠I␠I␠of · ␠my␠I␠I␠of

 flip ␠I␠I␠I␠of · ␠my␠I␠I␠of · ␠my␠I␠I␠of

 cut ␠I␠I,␠have · ␠been␠I␠I␠have · ␠been␠I,␠have

### E8901 ␠I␠the␠the␠the␠only␠the␠the␠the␠only␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠the|␠the|␠the|2 1 1 1
2|␠it.␠I've|␠only|␠the|␠the|␠the|3 3 1 1
3|␠been␠trying␠to␠get|␠only|␠the|␠the|␠the|3 3 1 1

 offplan ␠I␠been.␠I · ␠have␠and␠I␠the · ␠the␠and␠I␠been

 swap ␠I␠the␠the␠the · ␠only␠the␠the␠the · ␠only␠the␠the␠the

 flip ␠I␠the␠the␠the · ␠only␠the␠the␠the · ␠only␠and␠the␠the

 cut ␠I␠and.. · ␠I␠and,, · ␠and␠and,,

### E8902 ␠I␠I␠a,␠can.␠I,␠I␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠I␠can␠say␠about|␠I|␠I|␠a|,|1 1 1 1
2|␠it.␠I've|␠can|.|␠I|,|4 1 1 1
3|␠been␠trying␠to␠get|␠I|␠a|␠a|,|1 1 1 1

 offplan ␠I␠I␠I, · ␠I␠I␠I, · ␠I've␠I␠I

 swap ␠I␠I␠a, · ␠can.␠I, · ␠I␠a␠a,

 flip ␠I␠I␠a, · ␠can.␠I, · ␠I␠a␠a,

 cut ␠I.␠a, · ␠I,␠a, · ␠I,␠a,

## 23 GUM_news_expo-41 

输入 With shoes as wide as a forearm, and a rigid torso of carved foam, she remained 

原生 ␠in␠the␠center␠of␠the␠stage,␠her␠back␠to␠the␠audience 

原文 ␠exuberant␠even␠when␠caught␠in␠the␠traffic␠between␠halls,

### A8901 ␠in␠same␠in.␠The␠..␠.␠␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠same|␠in|.|3 3 4 3
2|␠the␠stage,␠her|␠The|␠|.|.|3 3 4 3
3|␠back␠to␠the␠audience|␠.|␠|␠is|.|4 4 4 3

 offplan ␠in␠most␠in␠and · ␠out␠.␠the · ␠air␠of␠of␠the

 swap ␠in␠same␠in. · ␠The␠.. · ␠.␠␠is.

 cut ␠in␠␠the. · ␠The␠␠of. · ␠The␠␠of.

### A8902 ␠in␠a␠a␠a␠state␠position␠her␠the␠center␠and␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠a|␠a|␠a|3 3 3 1
2|␠the␠stage,␠her|␠state|␠position|␠her|␠the|3 1 3 3
3|␠back␠to␠the␠audience|␠center|␠and|␠of|␠the|3 3 3 1

 offplan ␠in␠the␠a␠the · ␠␠her␠her␠of · ␠a␠The␠of's

 swap ␠in␠a␠a␠a · ␠state␠position␠for␠the · ␠entire␠year␠she␠the

 cut ␠in␠wased, · ␠a,,, · ␠and,,,

### B8901 ␠in␠to␠to␠the␠floor␠of␠of␠of␠of␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠to|␠to|␠the|3 4 4 4
2|␠the␠stage,␠her|␠floor|␠of|␠of|␠of|4 4 4 4
3|␠back␠to␠the␠audience|␠of|␠to|␠to|␠the|4 4 4 4

 offplan ␠in␠for␠in␠in · ␠the␠.␠the · ␠␠of␠room␠sculpture

 swap ␠in␠to␠to␠the · ␠floor␠of␠of␠of · ␠of␠to␠to␠the

 flip ␠in␠to␠to␠the · ␠floor␠of␠of␠of · ␠of␠to␠to␠the

 cut ␠in␠too␠to · ␠the␠too␠she · ␠was␠too␠she

### B8902 ␠infully,␠a␠woman␠her,␠a␠woman␠her,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|fully|,|␠a|2 2 2 1
2|␠the␠stage,␠her|␠woman|␠her|,|␠a|2 2 2 2
3|␠back␠to␠the␠audience|␠woman|␠her|,|␠she|2 2 2 1

 offplan ␠silentlessly␠in␠a · ␠chair␠of.␠But · ␠she␠was.␠But

 swap ␠infully,␠a · ␠woman␠her,␠a · ␠woman␠her,␠she

 flip ␠infully,␠a · ␠woman␠her,␠a · ␠woman␠her,␠she

 cut ␠in␠she,␠of · ␠her␠she,␠of · ␠her␠she,␠she

### C8901 ␠in␠thea␠and␠the␠position␠the␠and␠the␠her␠her␠her 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠the|a|␠and|3 1 1 1
2|␠the␠stage,␠her|␠the|␠position|␠the|␠and|2 1 1 2
3|␠back␠to␠the␠audience|␠the|␠her|␠her|␠her|2 1 2 2

 offplan ␠in␠poised␠and␠and · ␠motion␠position␠the␠and · ␠the␠of␠the␠and

 swap ␠inless␠the␠and · ␠the␠of␠her␠and · ␠the␠the␠the␠and

 flip ␠in␠the␠the␠and · ␠the␠world␠her␠and · ␠the␠the␠her␠her

 cut ␠iny,, · ␠she,,, · ␠she,,,

### C8902 ␠in␠a,,␠and,,,␠and␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠a|,|,|1 1 1 1
2|␠the␠stage,␠her|␠and|,|,|,|1 1 1 1
3|␠back␠to␠the␠audience|␠and|␠the|,|,|1 1 1 1

 offplan ␠in␠the␠a’s · ␠she␠a,, · ␠and␠the␠a,

 swap ␠in␠a,, · ␠with,,, · ␠and␠the,,

 flip ␠in␠a,, · ␠and,,, · ␠and␠the,,

 cut ␠inless,, · ␠and,s, · ␠and,s,

### D8901 ␠in␠the␠the␠the␠center␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠the|␠the|␠the|4 1 1 1
2|␠the␠stage,␠her|␠center|␠the|␠the|␠and|1 1 1 1
3|␠back␠to␠the␠audience|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠in␠same␠in␠and · ␠out␠position␠manner␠and · ␠was␠same␠the␠and

 swap ␠in␠the␠the␠the · ␠center␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠in␠the␠the␠the · ␠center␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠in,␠the, · ␠the,,, · ␠the,,,

### D8902 ␠in␠a␠she␠of␠a␠but␠she␠of␠a␠she␠she␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠a|␠she|␠of|3 1 1 1
2|␠the␠stage,␠her|␠a|␠but|␠she|␠of|3 1 1 1
3|␠back␠to␠the␠audience|␠a|␠she|␠she|␠of|3 1 1 1

 offplan ␠in␠aBut␠of · ␠the␠room␠a␠of · ␠the␠She␠she␠of

 swap ␠in␠a␠she␠of · ␠a␠but␠she␠of · ␠a␠she␠she␠of

 flip ␠in␠a␠she␠of · ␠a␠but␠she␠of · ␠a␠she␠she␠of

 cut ␠in␠she,␠of · ␠the␠she,␠of · ␠the␠she␠she,

### E8901 ␠in␠and␠the␠the␠world␠of␠the␠the␠world␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠in|␠and|␠the|␠the|3 3 3 3
2|␠the␠stage,␠her|␠world|␠of|␠the|␠the|3 3 3 3
3|␠back␠to␠the␠audience|␠world|␠and|␠the|␠the|3 3 3 3

 offplan ␠in␠and␠a␠the · ␠␠of␠the␠of · ␠the␠and..

 swap ␠in␠and␠the␠the · ␠world␠of␠the␠the · ␠world␠and␠the␠the

 flip ␠in␠and␠the␠the · ␠world␠of␠the␠the · ␠world␠and␠the␠the

 cut ␠in␠and␠of, · ␠a␠and␠of␠of · ␠the␠and..

### E8902 ␠motion,␠a␠a␠dancer␠a␠a,␠her␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠center␠of|␠motion|,|␠a|␠a|1 1 1 1
2|␠the␠stage,␠her|␠dancer|␠a|␠a|,|1 1 1 1
3|␠back␠to␠the␠audience|␠her|␠a|␠a|␠a|1 1 1 1

 offplan ␠silent␠in␠a␠for · l1␠a, · ␠her␠the␠a␠a

 swap ␠motion,␠a␠a · ␠dancer␠a␠a, · ␠her␠a␠a␠a

 flip ␠motion,␠a␠a · ␠dancer␠a␠a, · ␠her␠a␠a␠a

 cut ␠motion,␠a, · ␠a,␠a, · ␠a,␠a,

## 24 GUM_news_afghan-24 

输入 The President has drawn both praise for helping the girls enter the U.S. and criticism for his travel ban, which does 

原生 ␠not␠seem␠to␠have␠been␠well␠received␠by␠the␠girls.␠The 

原文 ␠not␠cover␠Afghanistan,␠and␠for␠the␠atmosphere␠of␠hostility␠toward␠Muslims

### A8901 ␠not␠not␠the␠the␠U...␠The... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠not|␠the|␠the|4 4 4 4
2|␠been␠well␠received␠by|␠U|.|.|.|3 4 4 3
3|␠the␠girls.␠The|␠The|.|.|.|3 4 4 4

 offplan ␠not␠not.␠the · ␠girls...↵ · Question.↵.↵↵

 swap ␠not␠not␠the␠the · ␠U..␠the · ␠U...

 cut ␠not␠the␠that␠to · ␠the␠c␠to. · ␠The␠c␠of.

### A8902 ␠not␠The,␠the␠ban␠ban,␠the␠ban␠of,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠The|,|␠the|3 1 1 1
2|␠been␠well␠received␠by|␠ban|␠ban|,|␠the|3 1 1 1
3|␠the␠girls.␠The|␠ban|␠of|,|␠the|3 3 1 1

 offplan ␠not␠bannot␠the · ␠girls␠The.␠The · ␠sentence␠ban␠sentence␠is

 swap ␠not␠bannot. · ␠The␠question␠his␠the · ␠President␠what␠ban␠the

 cut ␠not.,a · ␠new.,a · ..,.

### B8901 ␠not␠to␠the␠the␠girls␠of␠of␠girls.␠that␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠to|␠the|␠the|3 3 3 4
2|␠been␠well␠received␠by|␠girls|␠of|␠of|␠girls|3 4 4 4
3|␠the␠girls.␠The|.|␠that|␠to|␠the|3 3 4 4

 offplan ␠not␠the␠the␠Trump · ␠administration␠the␠The␠Trump · ␠administration␠has␠been␠Trump

 swap ␠not␠to␠the␠the · ␠girls␠of␠of␠girls · .␠that␠to␠the

 flip ␠not␠to␠the␠the · ␠girls␠of␠of␠girls · .␠that␠to␠the

 cut ␠not␠to␠the␠to · ␠the␠tooa · .␠ofo␠Obama

### B8902 ␠not␠he,␠he,␠he,␠he,␠he,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠he|,|␠he|2 1 1 1
2|␠been␠well␠received␠by|,|␠he|,|␠he|2 1 1 1
3|␠the␠girls.␠The|,|␠he|,|␠he|2 1 1 1

 offplan ␠not␠not␠not␠but · ␠does␠the␠restrict␠But · ,␠what␠what␠what

 swap ␠not␠he,␠he · ,␠he,␠he · ,␠he,␠he

 flip ␠not␠he,␠he · ,␠he,␠he · ,␠he,␠he

 cut ␠not,,␠and · ␠and,,␠of · ,,,␠of

### C8901 ␠not␠not␠not␠his␠ability␠his␠his␠his␠support␠his␠his␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠not|␠not|␠his|2 1 2 2
2|␠been␠well␠received␠by|␠ability|␠his|␠his|␠his|2 1 1 1
3|␠the␠girls.␠The|␠support|␠his|␠his|␠his|2 1 1 1

 offplan ␠not␠harm␠the␠the · ␠girls.␠the␠and · ␠the␠of␠the␠the

 swap ␠not␠not␠the␠his · ␠country␠of␠his␠and · ␠his␠his␠his␠his

 flip ␠not␠not␠his␠and · ␠the␠of␠his␠his · ..↵␠his␠his

 cut ␠noto,␠his · .␠of,, · .↵↵,,,

### C8902 ␠not␠a␠the␠members␠of␠the␠a␠life␠to␠thes␠group 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠a|␠the|␠members|1 1 1 1
2|␠been␠well␠received␠by|␠of|␠the|␠a|␠life|1 1 1 1
3|␠the␠girls.␠The|␠to|␠the|s|␠group|1 1 1 1

 offplan ␠not␠damage␠the␠a · iling␠ofU’s · ␠economy␠the.␠But

 swap ␠not␠a␠the␠members · ␠of␠the␠a␠life · ␠to␠thes␠group

 flip ␠not␠a␠the␠members · ␠of␠a␠a␠life · ␠to␠thes␠group

 cut ␠not␠somes␠members · ␠of.s␠members · ␠of.s␠members

### D8901 ␠not␠the␠the␠the␠U␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠the|␠the|␠the|1 1 1 1
2|␠been␠well␠received␠by|␠U|␠the|␠the|␠the|1 1 1 1
3|␠the␠girls.␠The|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠not␠not␠not␠the · ␠girlsThe␠of␠the · ␠U.␠and␠and

 swap ␠not␠the␠the␠the · ␠U␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠not␠the␠the␠the · ␠U␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠not␠the␠the␠of · ␠the␠the␠the␠of · ␠the␠the␠the␠of

### D8902 ␠not␠not␠the␠of␠the␠but␠the␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠not|␠the|␠of|3 1 1 1
2|␠been␠well␠received␠by|␠the|␠but|␠the|␠of|1 1 1 1
3|␠the␠girls.␠The|␠the|␠of|␠of|␠of|3 1 1 1

 offplan ␠not␠not␠not␠him · ␠in↵↵␠The␠of · ␠the␠but␠the␠of

 swap ␠not␠not␠the␠of · ␠the␠but␠the␠of · ␠the␠of␠of␠of

 flip ␠not␠not␠the␠of · ␠the␠but␠the␠of · ␠the␠of␠of␠of

 cut ␠not␠not␠the␠of · ␠the..␠of · ␠the...

### E8901 ␠not␠the␠the␠the␠U␠the␠the␠the␠U␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|␠the|␠the|␠the|2 1 1 1
2|␠been␠well␠received␠by|␠U|␠the|␠the|␠the|3 1 1 1
3|␠the␠girls.␠The|␠U|␠the|␠the|␠the|3 3 1 1

 offplan ␠not␠harm␠the␠the · ␠girls.↵.. · .␠what␠to␠what

 swap ␠not␠the␠the␠the · ␠U␠the␠the␠the · ␠U␠the␠the␠the

 flip ␠not␠the␠the␠the · ␠U␠the␠the␠the · ␠U␠the␠the␠the

 cut ␠not␠of␠the. · ␠The␠of.␠the · .␠of␠of␠of

### E8902 ␠not↵␠a␠a)↵␠a,␠prevent↵␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠not␠seem␠to␠have|␠not|↵|␠a|␠a|1 1 1 1
2|␠been␠well␠received␠by|)|↵|␠a|,|1 1 1 1
3|␠the␠girls.␠The|␠prevent|↵|␠a|␠a|1 1 1 1

 offplan ␠not↵␠not␠not · ␠allow↵␠a␠for · ␠girls↵↵↵

 swap ␠not↵␠a␠a · )↵␠a, · ␠ban↵␠a␠a

 flip ␠not↵␠a␠a · )↵␠a, · ␠ban↵␠a␠a

 cut ␠not.␠a␠a · ..␠a. · ␠ban.␠a.

## 25 GUM_academic_lighting-28 

输入 Unfortunately, most of the time, people in the residential end up choosing a lamp based on it 

原生 's␠color,␠size,␠and␠price.␠However,␠there␠are 

原文 ␠is␠price␠rather␠than␠its␠efficiency␠and␠this␠cause␠us␠to␠pay

### A8901 's␠being..␠but..␠to␠light␠to␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠being|.|.|4 3 4 4
2|,␠and␠price.|␠but|.|.|␠to|3 4 4 4
3|␠However,␠there␠are|␠light|␠to|␠the|␠to|4 4 4 4

 offplan 's␠being.␠they · 's␠decide.␠the · ␠lamp␠color.␠the

 swap 's␠whether.␠the · ␠lamp... · ␠Can␠able␠is.

 cut 's... · ␠A... · ␠price␠color␠B␠B

### A8902 's␠the␠that␠the␠color␠color␠of␠the␠lamp␠the␠lamp␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠the|␠that|␠the|3 1 1 1
2|,␠and␠price.|␠color|␠color|␠of|␠the|3 1 3 1
3|␠However,␠there␠are|␠lamp|␠the|␠lamp|␠the|3 1 3 1

 offplan 's␠the's's · ␠color␠color.. · ␠␠questionso␠color

 swap 's␠the␠color␠the · ␠lamp␠The␠is␠the · ␠color␠the.␠the

 cut 's,,, · ␠and␠lamp,, · ␠and␠lamp,,

### B8901 's␠that␠to␠lamp..␠The␠lamp␠is␠to␠the␠lamp 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠that|␠to|␠lamp|4 3 4 4
2|,␠and␠price.|.|.|␠The|␠lamp|4 4 3 4
3|␠However,␠there␠are|␠is|␠to|␠the|␠lamp|4 4 3 4

 offplan 's␠the.'s · ␠price␠and.'s · ␠quality.␠the␠price

 swap 's␠that␠to␠lamp · ..␠The␠lamp · ␠is␠that␠the␠lamp

 flip 's␠that␠to␠lamp · ..␠The␠lamp · ␠is␠to␠the␠lamp

 cut 's␠that␠the␠lamp · 's␠that␠the␠lamp · 's␠that␠that␠lamp

### B8902 's␠color,␠and␠not␠design,␠and␠not␠it,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠color|,|␠and|2 1 2 1
2|,␠and␠price.|␠not|␠design|,|␠and|2 2 2 1
3|␠However,␠there␠are|␠not|␠it|,|␠and|2 2 2 1

 offplan 's␠color␠brightness␠But · ,0␠is␠brightness · ␠and␠is␠brightness␠brightness

 swap 's␠color,␠and · ␠not␠design,␠and · ␠not␠is,␠it

 flip 's␠color,␠and · ␠not␠design,␠and · ␠not␠it,␠and

 cut 's's,␠of · ,,,␠light · ,,,␠light

### C8901 's␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠the|␠the|␠and|2 1 1 1
2|,␠and␠price.|␠the|␠the|␠the|␠and|3 2 2 2
3|␠However,␠there␠are|␠the|␠the|␠the|␠and|2 2 2 2

 offplan 's␠the␠the␠and · ␠the␠The␠the␠and · ␠the␠the␠the␠and

 swap 's␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠The␠the␠and

 flip 's␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠The␠the␠and

 cut 's␠the␠the. · ␠A␠the␠the. · ␠B␠the␠the.

### C8902 's␠thes's.␠color,␠life,␠and,␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠the|s|'s|1 1 1 1
2|,␠and␠price.|.|␠color|,|␠life|1 1 1 1
3|␠However,␠there␠are|,|␠and|,|␠life|1 1 1 1

 offplan 's␠The␠a's · ..,␠The · ␠question␠lamp␠lamp␠is

 swap 's␠thes's · .␠color,␠life · ,␠and,␠life

 flip 's␠thes's · .␠color,␠life · ,␠and,␠life

 cut 'sress's · ␠colorress's · ␠colorress.

### D8901 's␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠the|␠the|␠and|1 1 1 1
2|,␠and␠price.|␠the|␠the|␠the|␠the|1 1 1 1
3|␠However,␠there␠are|␠the|␠the|␠the|␠the|1 1 1 1

 offplan 's␠the␠and␠and · ␠the␠price␠the␠and · ␠the␠the␠the␠and

 swap 's␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip 's␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut 's␠the␠the, · ␠the␠the␠of␠of · ␠the␠the␠the␠of

### D8902 's␠the␠they␠of␠the␠but␠they␠of␠the␠but␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠the|␠they|␠of|3 3 3 1
2|,␠and␠price.|␠the|␠but|␠they|␠of|4 3 1 1
3|␠However,␠there␠are|␠the|␠but|␠they|␠of|3 3 1 1

 offplan 's␠the␠How's · ␠the␠but␠color's · ␠and␠But␠Which's

 swap 's␠the␠they␠of · ␠the␠but␠they␠of · ␠the␠but␠they␠of

 flip 's␠the␠they␠of · ␠the␠but␠they␠of · ␠the␠but␠they␠of

 cut 's␠but␠they␠are · ␠not␠but␠they␠are · ␠not␠they␠they␠are

### E8901 's␠and␠the␠the␠type␠of␠the␠the␠lamp␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠and|␠the|␠the|3 3 1 1
2|,␠and␠price.|␠type|␠of|␠the|␠the|2 3 1 1
3|␠However,␠there␠are|␠lamp|␠and|␠the|␠the|2 3 1 1

 offplan 's␠lighting␠the␠the · ␠room␠and.␠the · ␠lighting␠lighting.␠the

 swap 's␠and␠the␠the · ␠type␠of␠the␠the · ␠lamp␠and␠the␠the

 flip 's␠and␠the␠the · ␠type␠of␠the␠the · ␠lamp␠and␠the␠the

 cut 's␠and.␠of · ␠the␠and,. · ␠the␠and,,

### E8902 's␠and␠a,␠which␠a␠a,␠which␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'s␠color,␠size|'s|␠and|␠a|,|1 1 1 1
2|,␠and␠price.|␠which|␠a|␠a|,|1 1 1 1
3|␠However,␠there␠are|␠which|␠a|␠a|,|1 1 1 1

 offplan 's␠the␠the, · ␠the,␠the, · ␠the␠the␠and,

 swap 's␠and␠a, · ␠which␠a␠a, · ␠which␠a␠a,

 flip 's␠and␠a, · ␠which␠a␠a, · ␠which␠a␠a,

 cut 's,␠a, · ␠color,␠a, · ␠size,␠a,

## 26 GUM_interview_stardust-52 

输入 There is a wonderful quote attributed to Einstein — "If we knew what 

原生 ␠we␠did␠not␠know,␠we␠would␠know␠everything."␠This␠quote 

原文 ␠we␠were␠doing,␠it␠wouldn't␠be␠called␠"research",

### A8901 ␠we␠other,,␠we␠what␠would␠the␠world␠be␠be␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠other|,|,|4 4 4 4
2|,␠we␠would␠know|␠we|␠what|␠would|␠the|3 4 4 3
3|␠everything."␠This␠quote|␠world|␠be|␠be|␠the|3 4 4 4

 offplan ␠we␠secret,␠the · ␠secret␠would,␠we · ␠know␠be.␠be

 swap ␠we␠other,␠to · ␠know␠what,, · ␠we␠would␠would␠the

 cut ␠we,␠was␠to · ␠the,,, · ␠we,␠of,

### A8902 ␠we␠we␠we␠we,␠what␠we␠what␠we␠would␠we␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠we|␠we|␠we|3 1 1 1
2|,␠we␠would␠know|,|␠what|␠we|␠what|3 1 1 1
3|␠everything."␠This␠quote|␠we|␠would|␠we|␠we|3 3 3 1

 offplan ␠we␠we␠we␠we · ␠know␠the␠was, · ␠we␠that␠we␠would

 swap ␠we␠we␠why␠we · ␠we␠what␠we␠what · ␠we␠the␠we␠we

 cut ␠we␠was,, · ␠we␠would,o · ,␠would,,

### B8901 ␠we␠we␠to␠what␠we␠we,␠what␠we␠we␠we␠what 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠we|␠to|␠what|3 4 4 4
2|,␠we␠would␠know|␠we|␠we|,|␠what|4 3 4 4
3|␠everything."␠This␠quote|␠we|␠we|␠we|␠what|4 4 4 4

 offplan ␠we␠we␠means␠we · ␠would␠and,␠could · ␠not␠and␠the␠could

 swap ␠we␠we␠to␠what · ␠we␠we,␠what · ␠we␠we␠we␠what

 flip ␠we␠we␠to␠what · ␠we␠we,␠what · ␠we␠we␠we␠what

 cut ␠we␠we␠what␠was · ,,␠the␠what · ␠we␠we␠that␠we

### B8902 ␠we␠to␠we␠had,␠we,␠we␠would␠that,␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠to|␠we|␠had|3 3 1 2
2|,␠we␠would␠know|,|␠we|,|␠we|2 1 1 1
3|␠everything."␠This␠quote|␠would|␠that|,|␠we|2 1 1 1

 offplan ␠we␠to␠we␠we · ␠would␠to␠knew␠what · ."␠But␠would␠But

 swap ␠we␠could,␠we · ␠would␠never␠would␠we · ."␠that,␠we

 flip ␠we␠to␠we␠had · ,␠we,␠we · ␠would␠that,␠we

 cut ␠wes.␠had · ␠we␠we,, · ␠we␠we,␠of

### C8901 ␠we␠we␠the␠we␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠we|␠the|␠we|2 1 2 2
2|,␠we␠would␠know|␠the|␠the|␠the|␠and|2 1 2 2
3|␠everything."␠This␠quote|␠the|␠the|␠the|␠and|2 1 2 2

 offplan ␠we␠we␠the␠we · ␠know␠what␠the␠and · ␠what␠of␠the␠and

 swap ␠we␠other␠the␠the · ␠universe␠ofthe␠and · ␠the␠of␠the␠and

 flip ␠we␠we␠our␠we · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 cut ␠we␠we␠our␠we · ␠know␠our,, · ␠we␠our,,

### C8902 ␠we␠the␠was’s,␠would,␠would␠not␠be,␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠the|␠was|’s|1 1 1 1
2|,␠we␠would␠know|,|␠would|,|␠would|1 1 1 1
3|␠everything."␠This␠quote|␠not|␠be|,|␠life|1 1 1 1

 offplan ␠we␠what␠was␠was · ,␠but,, · ␠we␠would␠would,

 swap ␠we␠the␠was’s · ,␠would,␠would · ␠not␠be,␠life

 flip ␠we␠the␠was␠would · ,␠would,␠would · ␠not␠be,,

 cut ␠we␠wes␠is · ,,,, · ␠we,s,

### D8901 ␠we␠the␠the␠we␠knew␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠the|␠the|␠we|1 1 1 1
2|,␠we␠would␠know|␠knew|␠the|␠the|␠the|1 1 1 1
3|␠everything."␠This␠quote|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠we␠answer␠the␠we · ␠would␠the␠would␠and · ␠know.␠and␠and

 swap ␠we␠the␠the␠we · ,␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠we␠the␠the␠we · ,␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠we␠the␠the, · ␠we␠the␠of␠of · ␠the␠the␠would␠of

### D8902 ␠we␠but␠we␠of␠the␠but␠we␠of␠what␠but␠we␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠but|␠we|␠of|3 3 1 1
2|,␠we␠would␠know|␠the|␠but|␠we|␠of|3 1 1 1
3|␠everything."␠This␠quote|␠what|␠but|␠we|␠of|3 3 3 1

 offplan ␠we␠but␠we␠was · ␠not␠but␠we␠could · ␠be␠But␠We␠be

 swap ␠we␠but␠we␠of · ␠what␠but␠we␠of · ␠what␠but␠we␠of

 flip ␠we␠but␠we␠of · ␠the␠but␠we␠of · ␠what␠but␠we␠of

 cut ␠we␠we␠we␠we · ␠know␠we␠were␠know · ␠what␠we␠we␠know

### E8901 ␠we␠we␠the␠the␠world␠and␠the␠the␠universe␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠we|␠the|␠the|1 3 1 3
2|,␠we␠would␠know|␠world|␠and|␠the|␠the|3 3 3 3
3|␠everything."␠This␠quote|␠universe|␠and|␠the|␠the|3 3 3 3

 offplan ␠we␠we␠was␠the · ,␠we,␠the · ,␠would␠could␠the

 swap ␠we␠we␠the␠the · ␠world␠and␠the␠the · ␠universe␠and␠the␠the

 flip ␠we␠we␠the␠the · ␠world␠and␠the␠the · ␠universe␠and␠the␠the

 cut ␠we␠and␠of, · ␠and␠and,, · ␠and␠and,,

### E8902 ␠we␠can␠the,␠we␠we␠a,␠we␠and␠a␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠we␠did␠not␠know|␠we|␠can|␠the|,|3 1 1 1
2|,␠we␠would␠know|␠we|␠we|␠a|,|1 1 1 1
3|␠everything."␠This␠quote|␠we|␠and|␠a|␠we|1 1 1 1

 offplan ␠we␠was␠what␠the · ␠we␠we,␠we · ␠we␠a␠we,

 swap ␠we␠can␠the, · ␠we␠we␠a, · ␠we␠we␠a␠we

 flip ␠we␠can␠the, · ␠we␠we␠a, · ␠we␠and␠a␠we

 cut ␠we,␠a, · ␠knew,␠a, · ␠would,␠a,

## 27 GUM_news_hackers-16 

输入 It’s an interesting tool, created to overload/create malformed strings and crash a 

原生 ␠server.␠It’s␠a␠very␠powerful␠tool,␠but␠it’s 

原文 ␠website’s␠database,"␠said␠the␠post␠by␠an␠unknown␠author␠on

### A8901 ␠server␠system..␠I.␠is␠to␠create␠to␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠server|␠system|.|.|3 4 4 4
2|␠a␠very␠powerful␠tool|␠I|.|␠is|␠to|3 4 4 3
3|,␠but␠it’s|␠create|␠to|␠the|␠to|4 4 4 3

 offplan ␠server..␠and · ␠it␠is.↵↵␠it · ␠is␠to.↵↵␠to

 swap ␠server␠system.. · ␠I.␠is␠to · ␠create␠to␠the␠to

 cut ␠server␠c.. · ␠It␠c␠is␠to · ␠be␠c␠the␠to

### A8902 ␠program,␠make␠the␠user.↵↵.↵↵␠use␠a␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠program|,|␠make|␠the|3 1 3 1
2|␠a␠very␠powerful␠tool|␠user|.↵↵|.↵↵|␠use|3 3 3 1
3|,␠but␠it’s|␠a|␠to|␠to|␠to|3 1 3 3

 offplan ␠program.., · ␠can␠what., · ␠be␠be␠be,

 swap ␠program,␠make␠the · ␠user␠to␠of␠a · ␠␠a0␠a

 cut ␠program␠is,, · ,,,, · ␠and␠is,,

### B8901 ␠server␠to␠to␠server.,␠to␠server.␠to␠to␠server 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠server|␠to|␠to|␠server|3 3 4 3
2|␠a␠very␠powerful␠tool|.|,|␠to|␠server|4 4 4 4
3|,␠but␠it’s|.|␠to|␠to|␠server|4 4 4 4

 offplan ␠server.␠server␠server · ↵↵↵↵↵↵↵↵ · ↵↵↵↵␠is␠said

 swap ␠server␠to␠to␠server · .,␠to␠server · ␠to␠to␠to␠server

 flip ␠server␠to␠to␠server · .,␠to␠server · ␠to␠to␠to␠server

 cut ␠program␠tos’s · .␠tos␠to · s␠tos␠to

### B8902 ␠program␠of,␠system.,,␠it’s,,␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠program|␠of|,|␠system|2 1 1 1
2|␠a␠very␠powerful␠tool|.|,|,|␠it|2 1 1 1
3|,␠but␠it’s|’s|,|,|␠it|2 1 1 1

 offplan ␠server␠system␠program␠But · ␠I␠is␠is␠I · ␠am␠not␠not␠a

 swap ␠server␠in␠server␠in · ␠a,,␠it · ’s␠create,␠it

 flip ␠program␠of,␠system · .,,␠it · ’s,,␠it

 cut ␠program␠computer,’s · .,,, · ,,,,

### C8901 ␠server␠system␠If␠and␠to␠other.␠and␠it␠is␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠server|␠system|␠If|␠and|2 1 2 2
2|␠a␠very␠powerful␠tool|␠to|␠other|.|␠and|2 1 2 2
3|,␠but␠it’s|␠it|␠is|␠and|␠and|2 1 2 2

 offplan ␠server␠system␠in␠and · ␠it␠the.␠and · ␠it␠is␠and␠and

 swap ␠server␠system␠–␠and · ␠it␠it.␠it · ␠is␠the␠it␠and

 flip ␠server␠system␠If␠and · ␠it␠other.␠the · ␠the␠is0␠and

 cut ␠server... · ␠..↵↵↵↵ · Inet↵↵↵↵

### C8902 ␠web␠systems’s␠memory␠Thes’s␠a␠as␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠web|␠system|s|’s|2 1 1 1
2|␠a␠very␠powerful␠tool|␠memory|␠The|s|’s|1 1 1 1
3|,␠but␠it’s|␠a|␠a|s|␠is|1 1 1 1

 offplan ␠server␠system␠server␠project · .␠but␠a. · ␠is␠a␠a␠a

 swap ␠web␠systems’s · ␠memory␠Thes’s · ␠a␠as␠is

 flip ␠web␠systems’s · ␠memory␠Thes’s · ␠a␠as␠is

 cut ␠server,s’s · ..s. · ..s’s

### D8901 ␠server␠the␠the␠the␠user␠the␠the␠The␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠server|␠the|␠the|␠the|3 1 1 1
2|␠a␠very␠powerful␠tool|␠user|␠the|␠the|␠The|1 1 1 1
3|,␠but␠it’s|␠the|␠the|␠the|␠the|3 1 1 1

 offplan ␠server␠server␠server␠and · ␠so␠other␠the␠and · ␠and␠way␠and␠and

 swap ␠server␠the␠the␠the · ␠user␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠server␠the␠the␠the · ␠user␠the␠the␠The · ␠the␠the␠the␠the

 cut ␠server␠the␠system, · ␠and␠the␠the␠de · ␠facto,␠of␠of

### D8902 ␠server,,,␠and␠to,␠of␠course␠a., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠server|,|,|,|3 1 1 1
2|␠a␠very␠powerful␠tool|␠and|␠to|,|␠of|1 1 1 1
3|,␠but␠it’s|␠course|␠a|.|,|3 1 1 1

 offplan ␠server␠of., · ␠can␠I␠I␠can · ␠use␠use␠use␠it

 swap ␠server,,, · ␠and␠to,␠of · ␠course␠a,,

 flip ␠server,,, · ␠and␠to,␠of · ␠course␠a.,

 cut ␠program.,, · ␠Can␠I,␠want · ␠to,,␠to

### E8901 ␠program␠the.␠the␠tool␠and␠of␠the␠tool␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠program|␠the|.|␠the|3 3 3 3
2|␠a␠very␠powerful␠tool|␠tool|␠and|␠of|␠the|2 3 3 3
3|,␠but␠it’s|␠tool|␠and|␠the|␠the|2 3 1 3

 offplan ␠server␠system.. · ␠I␠is.↵↵.↵↵ · I␠is.↵↵␠is

 swap ␠program␠the.␠the · ␠tool␠and.␠the · ␠tool␠and␠the␠the

 flip ␠program␠the.␠the · ␠tool␠and.␠the · ␠tool␠and␠the␠the

 cut ␠program␠with.. · ␠I␠and.. · ␠I␠and..

### E8902 ␠server,␠a,␠b,␠a␠a,␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠server.␠It’s|␠server|,|␠a|,|1 1 1 1
2|␠a␠very␠powerful␠tool|␠b|,|␠a|␠a|1 1 1 1
3|,␠but␠it’s|,|␠a|␠a|,|1 1 1 1

 offplan ␠server.␠server, · ␠but␠a␠server␠a · ␠server↵↵␠server,

 swap ␠server,␠a, · ␠b,␠a␠a · ,␠a␠a,

 flip ␠server,␠a, · ␠b,␠a␠a · ,␠a␠a,

 cut ␠server.␠a, · ␠b,␠a, · ␠b,␠a,

## 28 GUM_fiction_frankenstein-51 

输入 She tries to sit down, but I just keep on t 

原生 ucking␠her␠in.␠I'm␠not␠sure␠if␠she's␠going 

原文 ugging␠and␠she␠follows␠me,␠gulping␠and␠wailing.

### A8901 ucking...␠What...␠is␠to?? 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|.|.|.|4 4 4 4
2|␠I'm␠not␠sure|␠What|.|.|.|3 4 4 4
3|␠if␠she's␠going|␠is|␠to|?|?|3 4 4 4

 offplan ucking␠and.␠and · ␠she␠to␠her␠I · 'm␠to␠to␠to

 swap ucking... · ␠What... · ␠is...

 cut ucking... · ␠What␠␠is. · ␠the␠??

### A8902 ucking␠to␠she␠I␠can␠to␠she␠it's␠to␠she␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|␠to|␠she|␠I|3 3 3 3
2|␠I'm␠not␠sure|␠can|␠to|␠she|␠it|3 3 3 3
3|␠if␠she's␠going|'s|␠to|␠she|␠it|3 3 3 3

 offplan ucking␠andmaking␠it · ␠hard␠thehard. · ␠I␠can␠make␠me

 swap ucking␠to␠she␠it · .␠I␠her␠it · ,␠to␠she␠it

 cut ucking␠to␠she. · ␠␠is␠shes · itting␠is␠shes

### B8901 ucking␠to␠to␠she.␠she␠to␠she␠to␠to␠to␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|␠to|␠to|␠she|3 4 4 4
2|␠I'm␠not␠sure|.|␠she|␠to|␠she|4 4 4 4
3|␠if␠she's␠going|␠to|␠to|␠to|␠she|4 4 4 4

 offplan ucking␠and␠to␠sitting · .␠She␠I␠sitting · ,␠and,␠sitting

 swap ucking␠to␠to␠she · .␠she␠to␠she · ␠to␠to␠to␠she

 flip ucking␠to␠to␠she · .␠she␠to␠she · ␠to␠to␠to␠she

 cut ugging␠too␠she · .␠too␠she · 's␠to␠to␠she

### B8902 ucking␠she␠she␠she␠she␠she,␠she␠she␠she,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|␠she|␠she|␠she|2 1 1 1
2|␠I'm␠not␠sure|␠she|␠she|,|␠she|2 1 1 1
3|␠if␠she's␠going|␠she|␠she|,|␠she|2 1 1 1

 offplan ucking␠her␠moving␠But · 's␠keeps␠keeps␠she · 's␠to↵␠she

 swap ucking␠she␠she␠she · 's␠she,␠she · 's␠she,␠she

 flip ucking␠she␠she␠she · ␠she␠she,␠she · ␠she␠she,␠she

 cut ucking␠she,␠she · 's␠she,␠she · 's␠she,␠she

### C8901 ucking␠her␠and␠and␠she␠back␠her␠her␠back␠back␠I␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|␠her|␠and|␠and|3 1 2 2
2|␠I'm␠not␠sure|␠she|␠back|␠her|␠her|2 1 1 2
3|␠if␠she's␠going|␠back|␠back|␠I|␠and|3 1 1 1

 offplan ucking␠and␠I␠I · ␠can␠I␠I␠and · ␠I␠and␠I␠I

 swap ucking␠her␠I␠I · ␠can␠up␠the␠and · ␠I␠the␠I␠her

 flip ucking␠her␠and␠and · ␠she␠back␠her␠her · ␠back␠back␠I␠and

 cut uckingting␠her. · ␠I... · Q↵↵↵↵↵↵

### C8902 ↵..,␠can↵↵,␠can↵s, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|↵|.|.|,|1 1 1 1
2|␠I'm␠not␠sure|␠can|↵|↵|,|1 1 1 1
3|␠if␠she's␠going|␠can|↵|s|,|1 1 1 1

 offplan ucking↵␠her. · ␠I␠The↵, · ␠I␠the↵,

 swap ↵.., · ␠can↵↵, · ␠can␠thes,

 flip ↵.., · ␠can↵↵, · ␠can↵s,

 cut ↵.s, · ␠andress, · ␠andress.

### D8901 ucking␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|␠the|␠the|␠and|3 1 1 1
2|␠I'm␠not␠sure|␠the|␠the|␠the|␠and|4 1 1 1
3|␠if␠she's␠going|␠the|␠the|␠the|␠the|4 1 1 1

 offplan ucking.␠and␠and · ␠and␠her␠and␠my · ␠legs.␠and␠and

 swap ucking␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 flip ucking␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ucking␠the␠the, · ␠can␠the., · ␠can,.,

### D8902 ucking␠she␠she␠of␠her␠I␠she␠of␠her␠she␠she␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|␠she|␠she|␠of|1 3 1 1
2|␠I'm␠not␠sure|␠her|␠I|␠she|␠of|3 3 3 1
3|␠if␠she's␠going|␠her|␠she|␠she|␠of|3 3 3 1

 offplan ucking␠I␠she␠is · ␠in␠I␠she␠to · ␠in.␠she␠is

 swap ucking␠she␠she␠of · ␠her␠I␠she␠of · ␠she␠she␠she␠of

 flip ucking␠she␠she␠of · ␠her␠I␠she␠of · ␠her␠she␠she␠of

 cut ucking␠she␠she, · ␠and␠she␠she, · ␠and␠she␠she,

### E8901 ↵␠and␠the␠the␠the␠and␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|↵|␠and|␠the|␠the|3 3 1 1
2|␠I'm␠not␠sure|␠the|␠and|␠the|␠the|3 3 1 1
3|␠if␠she's␠going|␠the|␠the|␠the|␠the|3 3 1 3

 offplan ucking␠the.␠the · .␠and.. · ␠and␠the.␠the

 swap ↵␠and␠the␠the · ␠the␠and␠the␠the · ␠the␠the␠the␠the

 flip ↵␠and␠the␠the · ␠the␠and␠the␠the · ↵␠the␠the␠the

 cut ucking␠and.. · ␠␠and.. · ␠␠and..

### E8902 ucking↵␠a,␠and␠the␠a␠a␠keeps␠the␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ucking␠her␠in.|ucking|↵|␠a|,|1 1 1 1
2|␠I'm␠not␠sure|␠and|␠the|␠a|␠a|1 1 1 1
3|␠if␠she's␠going|␠keeps|␠the|␠a|␠a|1 1 1 1

 offplan ucking↵␠her, · ␠and↵↵↵ · I↵↵,

 swap ucking↵␠a, · ␠and␠the␠a␠a · ␠keeps␠the␠a␠a

 flip ucking↵␠a, · ␠and␠the␠a␠a · ␠keeps␠the␠a␠a

 cut ucking.␠a, · ␠b,␠a, · ␠b,␠a,

## 29 GUM_interview_stardust-31 

输入 This is a big challenge because they are very small (order of micron in size) and are somewhere (we don't know 

原生 ␠where)␠in␠the␠middle␠of␠the␠ocean.␠They␠are␠also 

原文 ␠where)␠on␠a␠HUGE␠collector␠—␠at␠least␠on␠the␠scale

### A8901 ␠where␠where)␠and␠they␠in.␠the␠same... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠where|)|␠and|3 4 4 4
2|␠middle␠of␠the␠ocean|␠they|␠in|.|␠the|4 4 4 3
3|.␠They␠are␠also|␠same|.|.|.|3 4 4 4

 offplan ␠where))) · ␠and␠the.␠they · ␠are␠to.␠they

 swap ␠where␠what)) · ␠in... · ␠What...

 cut ␠where))) · ␠and␠(␠of. · ␠).␠of.

### A8902 )␠but)␠the␠only␠and␠they␠the␠only␠are␠be␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|)|␠but|)|␠the|3 1 1 1
2|␠middle␠of␠the␠ocean|␠only|␠and|␠they|␠the|3 1 1 1
3|.␠They␠are␠also|␠only|␠are|␠be|␠the|3 1 1 1

 offplan ␠where␠how)␠location · .␠The.␠the · .␠a.␠a

 swap )␠but)␠the · ␠center␠and␠They␠the · ␠center␠the␠center␠the

 cut )))) · ␠and␠is,s · ,␠is.,

### B8901 ␠where␠where␠the␠how␠they␠are␠to␠they))␠to␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠where|␠the|␠how|4 4 4 4
2|␠middle␠of␠the␠ocean|␠they|␠are|␠to|␠they|4 4 4 4
3|.␠They␠are␠also|)|)|␠to|␠they|4 4 4 4

 offplan ␠where␠where␠where's · )␠and)) · ␠and␠They.␠they

 swap ␠where␠where␠the␠how · ␠they␠are␠to␠they · ))␠to␠they

 flip ␠where␠where␠the␠how · ␠they␠are␠to␠they · ))␠to␠they

 cut ␠where)o␠how · ␠to␠too␠they · ␠are␠too␠they

### B8902 ␠where␠they␠they␠they␠are␠very,␠they␠are␠very␠they␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠they|␠they|␠they|2 2 2 1
2|␠middle␠of␠the␠ocean|␠are|␠very|,|␠they|2 1 2 1
3|.␠They␠are␠also|␠are|␠very|␠they|␠they|2 2 2 2

 offplan ␠where␠how)␠But · ,␠is␠they␠they · ␠are␠been␠have␠a

 swap ␠where␠they␠they␠they · ␠are␠very,␠they · ␠are␠very␠they␠they

 flip ␠where␠they␠they␠they · ␠are␠very,␠they · ␠are␠very␠they␠they

 cut ␠where␠they,␠of · ␠course␠they,␠of · ␠course␠they,␠of

### C8901 ␠where␠the))␠in␠the␠the␠and␠the␠of␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠the|)|)|2 1 1 1
2|␠middle␠of␠the␠ocean|␠in|␠the|␠the|␠and|2 2 2 2
3|.␠They␠are␠also|␠the|␠of|␠the|␠and|2 1 2 2

 offplan ␠where␠the␠where␠where · )␠are␠are␠is · ␠not␠the␠the␠and

 swap ␠where␠the)␠and · ␠they␠very␠the␠and · ␠they␠the␠the␠and

 flip ␠where␠the)) · ␠in␠the␠the␠and · ␠the␠of␠the␠and

 cut ␠where))) · ␠and␠of.. · ␠How.␠the.

### C8902 ␠where␠size))␠and␠the.␠is␠the␠as␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠size|)|)|1 1 1 1
2|␠middle␠of␠the␠ocean|␠and|␠the|.|␠is|1 1 1 1
3|.␠They␠are␠also|␠the|␠a|s|␠is|1 1 1 1

 offplan ␠where␠where)) · ␠in␠the.. · ␠␠The␠a.

 swap ␠where␠size)) · ␠and␠the.. · ␠is␠as␠is

 flip ␠where␠size)) · ␠and␠the.. · ␠is␠as␠is

 cut ␠where␠size␠size) · ␠in... · ␠↵s's

### D8901 ␠where␠the␠the␠the␠size␠the␠the␠the␠size␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠the|␠the|␠the|1 1 1 1
2|␠middle␠of␠the␠ocean|␠size|␠the|␠the|␠the|3 1 1 1
3|.␠They␠are␠also|␠size|␠the|␠the|␠the|3 1 1 1

 offplan ␠where␠where␠where␠where · )))␠and · ␠they␠need␠they␠they

 swap ␠where␠the␠the␠the · ␠size␠the␠the␠the · ␠size␠the␠the␠the

 flip ␠where␠the␠the␠the · ␠size␠the␠the␠the · ␠size␠the␠the␠the

 cut ␠where␠the)) · ␠in␠the␠of␠of · ␠the..␠of

### D8902 ␠where␠but)␠of␠a␠a␠they␠of␠a␠but␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠but|)|␠of|3 1 1 1
2|␠middle␠of␠the␠ocean|␠a|␠a|␠they|␠of|3 1 1 1
3|.␠They␠are␠also|␠a|␠but|␠they|␠of|3 3 1 1

 offplan ␠where␠but)␠of · ␠a␠surface␠They␠of · ␠a␠are␠are␠are

 swap ␠where␠but)␠of · ␠a␠a␠they␠of · ␠a␠but␠they␠of

 flip ␠where␠but)␠of · ␠a␠a␠they␠of · ␠a␠but␠they␠of

 cut ␠where))) · ␠and␠they␠they␠of · ␠course␠they␠they␠of

### E8901 ␠where)␠the␠the␠center␠of␠the␠the␠galaxy␠of.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|)|␠the|␠the|3 3 3 3
2|␠middle␠of␠the␠ocean|␠center|␠of|␠the|␠the|3 3 1 3
3|.␠They␠are␠also|␠galaxy|␠of|.|␠the|3 3 3 3

 offplan ␠where␠where)) · ␠in␠soil.␠the · ␠soil␠soil␠is␠used

 swap ␠where)␠the␠the · ␠center␠of␠the␠the · ␠galaxy␠of.␠the

 flip ␠where)␠the␠the · ␠center␠of␠the␠the · ␠galaxy␠of.␠the

 cut ␠where))) · ␠and␠and.␠of · ␠the␠and␠of␠of

### E8902 ␠where␠the␠a)␠is␠a␠a␠a).␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠where)␠in␠the|␠where|␠the|␠a|)|1 1 1 1
2|␠middle␠of␠the␠ocean|␠is|␠a|␠a|␠a|1 1 1 1
3|.␠They␠are␠also|)|.|␠a|,|1 1 1 1

 offplan ␠where␠where)) · ␠in␠the␠a.↵ · What↵a,

 swap ␠where␠the␠a) · ␠is␠a␠a␠a · ).␠a,

 flip ␠where␠the␠a) · ␠is␠a␠a␠a · ).␠a,

 cut ␠where)␠a) · ␠very␠a␠a␠a · ).␠a,

## 30 GUM_academic_census-27 

输入 By assembling an accurate census of an entire field from online information alone, this system will facilitate new research on the 

原生 ␠field␠and␠will␠provide␠a␠basis␠for␠the␠development␠of␠new␠technologies 

原文 ␠composition␠of␠academic␠fields␠by␠providing␠access␠to␠complete␠faculty␠listings,

### A8901 ␠field␠to,,␠and␠the..␠The..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠to|,|,|3 4 4 3
2|␠a␠basis␠for␠the|␠and|␠the|.|.|3 3 4 4
3|␠development␠of␠new␠technologies|␠The|.|.|␠the|3 4 4 3

 offplan ␠field,,␠the · ␠field.␠of, · ␠and␠research,,

 swap ␠field␠and,␠and · ␠will␠other␠the␠the · ␠need␠of␠of␠the

 cut ␠field␠␠of. · ␠A␠b␠of. · ␠B␠b␠of.

### A8902 ␠field␠field␠of␠the␠study␠specific␠provide␠the␠study␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠field|␠of|␠the|1 1 1 1
2|␠a␠basis␠for␠the|␠study|␠specific|␠provide|␠the|1 1 1 1
3|␠development␠of␠new␠technologies|␠study|␠of|␠of|␠the|1 1 1 1

 offplan ␠field␠system␠of␠of · ␠the␠which.␠have · .␠specific.␠have

 swap ␠field␠field␠of␠the · ␠study␠specific,␠the · ␠study␠the␠provide␠the

 cut ␠field␠species,, · ␠and␠research,, · ␠and␠research,,

### B8901 ␠field␠of,␠of␠the␠to,␠the␠field␠and␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠of|,|␠of|4 4 4 4
2|␠a␠basis␠for␠the|␠the|␠to|,|␠the|4 4 4 4
3|␠development␠of␠new␠technologies|␠field|␠and|␠of|␠of|4 3 4 4

 offplan ␠field,.␠disease · ,␠the.␠the · .␠of.␠project

 swap ␠field␠of,␠of · ␠the␠to,␠the · ␠field␠and␠of␠of

 flip ␠field␠of,␠of · ␠the␠to,␠the · ␠field␠and␠of␠of

 cut ␠field␠toss · .␠toss · ,␠toss

### B8902 ␠field␠of,␠population,,,␠population.␠and,␠population 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠of|,|␠population|2 1 2 1
2|␠a␠basis␠for␠the|,|,|,|␠population|2 1 2 1
3|␠development␠of␠new␠technologies|.|␠and|,|␠population|2 1 2 1

 offplan ␠field␠of␠behavior␠population · .␠to.␠behavior · ,␠the␠behavior␠behavior

 swap ␠field␠of,␠population · ,,,␠population · ,␠and,␠population

 flip ␠field␠of,␠population · ,,,␠population · .␠and,␠population

 cut ␠field␠of,␠of · ␠which,,␠of · ␠which,,␠of

### C8901 ␠field␠of␠and␠and␠will␠other,␠the␠field␠of␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠of|␠and|␠and|2 1 2 2
2|␠a␠basis␠for␠the|␠will|␠other|,|␠the|2 1 1 2
3|␠development␠of␠new␠technologies|␠field|␠of|␠the|␠and|2 1 2 2

 offplan ␠field␠of␠of␠and · ␠the␠research.␠The · ␠system␠of␠of␠and

 swap ␠field␠of␠the␠and · ␠its␠other.␠the · ␠system,␠and␠and

 flip ␠field␠of␠and␠and · ␠will␠other.␠the · ␠field␠the.␠and

 cut ␠field␠of,, · ␠and,,, · ␠and,,,

### C8902 ␠field0s␠life␠and␠structures␠life␠and␠thes␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|0|s|␠life|1 1 1 1
2|␠a␠basis␠for␠the|␠and|␠structure|s|␠life|1 1 1 1
3|␠development␠of␠new␠technologies|␠and|␠the|s|␠life|1 1 1 1

 offplan ␠field␠The↵’s · ␠research␠a␠a’s · ␠research␠the↵’s

 swap ␠field0s␠life · .␠behaviors␠life · .␠Thes␠life

 flip ␠field0s␠life · ␠and␠structure,␠life · ,␠Thes␠life

 cut ␠field,s’s · ,,s␠members · ,,s’s

### D8901 ␠field␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠the|␠the|␠and|1 1 1 1
2|␠a␠basis␠for␠the|␠the|␠the|␠the|␠the|1 1 1 1
3|␠development␠of␠new␠technologies|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠field,␠and␠and · ␠will␠researchers␠the␠will · ␠be␠able␠the␠the

 swap ␠field␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠field␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠field,␠of, · ␠and␠the␠the␠of · ␠the,␠the,

### D8902 ␠field␠of␠and␠of␠the␠and␠and␠of␠the␠The␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠of|␠and|␠of|3 1 1 1
2|␠a␠basis␠for␠the|␠the|␠and|␠and|␠of|3 1 1 1
3|␠development␠of␠new␠technologies|␠the|␠The|␠the|␠of|3 3 1 1

 offplan ␠field↵environment␠of · ␠the↵↵␠is · ␠not␠The↵␠of

 swap ␠field␠of␠and␠of · ␠the␠and␠and␠of · ␠the␠The␠the␠of

 flip ␠field␠of␠and␠of · ␠the␠and␠and␠of · ␠the␠The␠the␠of

 cut ␠field␠and,␠of · ␠which,,, · ␠and,,␠will

### E8901 ␠field␠of␠of␠the␠field␠and␠the␠the␠field␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠of|␠of|␠the|3 3 1 3
2|␠a␠basis␠for␠the|␠field|␠and|␠the|␠the|3 1 1 3
3|␠development␠of␠new␠technologies|␠field|␠the|␠of|␠the|3 1 1 3

 offplan ␠field␠effects,␠the · ␠impact␠the␠of␠the · ␠field␠climate,␠the

 swap ␠field␠of␠of␠the · ␠field␠and␠the␠the · ␠field␠the␠of␠the

 flip ␠field␠of␠of␠the · ␠field␠and␠the␠the · ␠field␠the␠of␠the

 cut ␠field␠and␠of␠of · ␠the␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠field␠of␠a,␠and,␠a,␠and,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠field␠and␠will␠provide|␠field|␠of|␠a|,|4 1 1 1
2|␠a␠basis␠for␠the|␠and|,|␠a|,|1 1 1 1
3|␠development␠of␠new␠technologies|␠and|,|␠a|,|1 1 1 1

 offplan ␠field1., · ␠can␠the., · ␠be␠be.,

 swap ␠field␠of␠a, · ␠and,␠a, · ␠and,␠a,

 flip ␠field␠of␠a, · ␠and,␠a, · ␠and,␠a,

 cut ␠field␠of␠a, · ␠and,␠a, · ␠and,␠a,

## 31 GUM_news_hackers-4 

输入 The attack was launched on Wednesday by a user labelled "Anonymous", on the 

原生 ␠site␠of␠the␠BBC␠News␠website.↵The␠site␠has␠been␠closed 

原文 ␠website␠"Insurgency␠Wiki",␠a␠spinoff␠of␠

### A8901 ␠website␠of␠of␠website␠".↵.↵␠and␠the␠".↵␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠website|␠of|␠of|␠website|3 4 4 3
2|␠News␠website.↵The|␠"|.↵|.↵|␠and|3 4 4 3
3|␠site␠has␠been␠closed|␠the|␠"|.↵|␠the|3 4 4 3

 offplan ␠siteTwitter␠of␠the · ␠UK..␠the · ␠attack,␠of␠the

 swap ␠Facebook␠of␠of␠website · ␠"␠named.↵, · ␠can␠the.␠the

 cut ␠Facebook␠c␠of␠website · ,␠c␠". · ␠The␠c␠of.

### A8902 ␠Facebook␠the␠Twitter␠website␠is␠platform␠which␠the␠Twitter␠is␠social␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠Facebook|␠the|␠Twitter|␠website|1 1 1 1
2|␠News␠website.↵The|␠is|␠platform|␠which|␠the|1 1 1 1
3|␠site␠has␠been␠closed|␠Twitter|␠is|␠social|␠the|1 1 1 1

 offplan ␠Facebook␠the␠of␠of · ␠the␠The.↵↵␠the · .␠the␠The␠the

 swap ␠Facebook␠the␠Twitter␠website · ,␠and␠which␠the · ␠user␠was␠been␠the

 cut ␠'s.o · .␠website.a · ...o

### B8901 ␠website1␠website␠Twitter.1␠to␠Twitter.1␠to␠Twitter 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠website|1|␠website|␠Twitter|3 3 4 3
2|␠News␠website.↵The|.|1|␠to|␠Twitter|3 3 4 4
3|␠site␠has␠been␠closed|.|1|␠to|␠Twitter|3 3 4 3

 offplan ␠websiteFacebook␠website␠website · .Facebook.facebook · .,.Facebook

 swap ␠website1␠website␠Twitter · .2␠to␠Twitter · .1␠to␠Twitter

 flip ␠website1␠website␠Twitter · .1␠to␠Twitter · .1␠to␠Twitter

 cut ␠website␠too.com · ,的o.com · .com的o␠to

### B8902 ␠site␠of␠platform␠platform,␠and,␠and,␠a,␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠site|␠of|␠platform|␠platform|1 1 1 1
2|␠News␠website.↵The|,|␠and|,|␠and|1 1 1 1
3|␠site␠has␠been␠closed|,|␠a|,|␠a|1 1 1 1

 offplan ␠website␠of␠forum␠website · ␠"␠The␠"␠which · ␠is␠been␠was␠a

 swap ␠site␠of␠platform␠platform · ,␠and,␠and · ,␠a,␠a

 flip ␠site␠of␠platform␠platform · ,␠and,␠and · ,␠a,␠a

 cut ␠site,,␠of · ,,,␠of · ,,,␠of

### C8901 ␠website␠of␠the␠the␠website␠organisation␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠website|␠of|␠the|␠the|2 2 2 2
2|␠News␠website.↵The|␠website|␠organisation|␠the|␠and|2 1 2 2
3|␠site␠has␠been␠closed|␠the|␠the|␠the|␠and|2 1 2 2

 offplan ␠website␠of␠the␠of · ␠the␠the␠the␠and · ␠the␠website␠the␠and

 swap ␠website␠of␠the␠and · ␠the␠of␠the␠the · ␠of␠of␠the␠and

 flip ␠website␠of␠the␠the · ␠website␠organisation␠the␠and · ␠the␠the␠the␠the

 cut ␠website␠of␠of␠of · ␠theu.↵, · ␠the␠of␠the.

### C8902 ␠website␠website␠website␠website.␠which,,␠the␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠website|␠website|␠website|␠website|1 1 1 1
2|␠News␠website.↵The|.|␠which|,|,|1 1 1 1
3|␠site␠has␠been␠closed|␠the|␠the|,|,|1 1 1 1

 offplan ␠website␠website␠website␠website · .␠The.↵.↵ · ␠-␠the␠been␠website

 swap ␠website␠website␠website␠website · .␠which,, · ␠the␠the,,

 flip ␠website␠website␠website␠website · .␠which,, · ␠the␠the,,

 cut ␠website,␠website's · ␠official,,, · ␠and,s's

### D8901 ␠site2␠website␠and␠the␠the␠the␠the␠site␠the␠site␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠site|2|␠website|␠and|1 1 1 1
2|␠News␠website.↵The|␠the|␠the|␠the|␠the|1 1 1 1
3|␠site␠has␠been␠closed|␠site|␠the|␠site|␠the|1 1 1 1

 offplan ␠site␠of␠website␠website · .␠the.com.↵ · The␠the␠the␠and

 swap ␠site2␠website␠and · ␠the␠platform␠the␠the · ␠site␠the␠the␠the

 flip ␠site2␠website␠and · ␠the␠the␠the␠the · ␠site␠the␠site␠the

 cut ␠site␠of.com, · ␠which␠the,, · ␠and,,,

### D8902 ␠website␠of␠of␠of␠the␠of␠of␠of␠of␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠website|␠of|␠of|␠of|3 1 1 1
2|␠News␠website.↵The|␠the|␠of|␠of|␠of|1 1 1 1
3|␠site␠has␠been␠closed|␠of|␠of|␠of|␠of|3 1 1 1

 offplan ␠website␠website␠website␠forum · ␠website␠The␠website.com · .↵␠but.↵.↵

 swap ␠website␠of␠of␠of · ␠the␠of␠of␠of · ␠of␠of␠of␠of

 flip ␠website␠of␠of␠of · ␠the␠of␠of␠of · ␠of␠of␠of␠of

 cut ␠website.., · ␠can␠the␠the␠is · ␠the␠be␠the.

### E8901 ␠␠of␠the␠the␠␠of␠the␠the␠␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠|␠of|␠the|␠the|2 3 1 3
2|␠News␠website.↵The|␠|␠of|␠the|␠the|3 3 1 3
3|␠site␠has␠been␠closed|␠|␠of|␠the|␠the|3 3 1 1

 offplan ␠website␠website␠website␠website · ..com.↵, · ␠the␠have␠the␠the

 swap ␠␠of␠the␠the · ␠␠of␠the␠the · ␠␠of␠the␠the

 flip ␠␠of␠the␠the · ␠␠of␠the␠the · ␠␠of␠the␠the

 cut ␠␠of␠of␠of · ␠of␠and␠of␠of · ␠of␠and␠of␠of

### E8902 ␠website1␠a␠a␠user1␠a,␠who␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠site␠of␠the␠BBC|␠website|1|␠a|␠a|1 1 1 1
2|␠News␠website.↵The|␠user|1|␠a|,|1 1 1 1
3|␠site␠has␠been␠closed|␠who|␠a|␠a|␠a|1 1 1 1

 offplan ␠website1␠website␠website · ␠website␠which␠website, · ␠which␠the␠website␠the

 swap ␠website1␠a␠a · ␠user1␠a, · ␠who␠a␠a␠a

 flip ␠website1␠a␠a · ␠user1␠a, · ␠who␠a␠a␠a

 cut ␠website␠of␠a, · ␠unnamed,␠a, · ␠unnamed,␠a,

## 32 GUM_fiction_pixies-18 

输入 She’d be irritated by her own wet footprints on the battered wood of 

原生 ␠the␠old␠house,␠but␠she␠was␠too␠busy␠to␠think␠about 

原文 ␠the␠hallway␠floor␠later,␠but␠right␠now␠she␠had␠blood␠on

### A8901 ␠the␠floor..␠The...␠She.␠is␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠floor|.|.|2 3 4 4
2|␠but␠she␠was␠too|␠The|.|.|.|3 4 4 4
3|␠busy␠to␠think␠about|␠She|.|␠is|␠to|4 4 4 4

 offplan ␠the␠floor.␠The · ␠floor,␠was␠to · ␠a␠,␠a

 swap ␠the␠floor.. · ␠The... · ␠She␠to␠is␠to

 cut ␠the␠␠of. · ␠A.␠of␠to · ␠B␠b␠B␠to

### A8902 ␠the␠She␠her␠the␠only␠was␠She␠it␠was␠She␠She␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠She|␠her|␠the|4 1 3 1
2|␠but␠she␠was␠too|␠only|␠was|␠She|␠it|4 3 1 3
3|␠busy␠to␠think␠about|␠was|␠She|␠She|␠the|3 1 3 3

 offplan ␠the␠beach␠her␠of · ␠hervery.She.↵↵ · A␠to这个␠the

 swap ␠the␠She␠she␠the · ␠wood␠and␠she␠the · ␠foot␠she␠she␠the

 cut ␠the␠was␠she, · ␠the,␠she, · ␠the,,,

### B8901 ␠the␠floor␠to’s␠to␠to␠to␠she␠to␠to␠to␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠floor|␠to|’s|3 3 4 4
2|␠but␠she␠was␠too|␠to|␠to|␠to|␠she|4 4 4 4
3|␠busy␠to␠think␠about|␠to|␠to|␠to|␠she|4 4 4 4

 offplan ␠the␠house␠house’s · ␠porch␠floor.␠house · ’s␠the␠was␠had

 swap ␠the␠floor␠to’s · ␠to␠to␠to␠she · ␠to␠to␠to␠she

 flip ␠the␠floor␠to’s · ␠to␠to␠to␠she · ␠to␠to␠to␠she

 cut ␠the’so’s · .␠thato’s · ␠is␠theo␠she

### B8902 ␠her␠floor,␠she’d␠she␠would␠she␠would␠she,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠her|␠floor|,|␠she|2 2 2 1
2|␠but␠she␠was␠too|’d|␠she|␠would|␠she|2 1 1 1
3|␠busy␠to␠think␠about|␠would|␠she|,|␠she|2 1 1 1

 offplan ␠the␠porch␠house␠she · ’d␠she␠had␠had · ␠a␠been␠been␠a

 swap ␠her␠floor,␠she · ’d␠she␠would␠she · ␠would␠she,␠she

 flip ␠her␠floor,␠she · ’d␠she␠would␠she · ␠would␠she,␠she

 cut ␠the␠she,␠she · ’d␠she,␠she · ’d␠she,␠she

### C8901 ␠the␠floor␠the␠her␠husband.↵the␠her␠foot␠thethe␠her 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠floor|␠the|␠her|2 1 1 2
2|␠but␠she␠was␠too|␠husband|.↵|the|␠her|3 1 1 1
3|␠busy␠to␠think␠about|␠foot|␠the|the|␠her|3 1 1 1

 offplan ␠the␠floor␠the␠and · ␠the␠she␠the␠She · ␠had␠of␠her␠and

 swap ␠the␠floor␠the␠her · ␠husband␠herthe␠her · ␠foot␠thethe␠her

 flip ␠the␠floor␠the␠her · ␠husband.↵.↵␠her · ␠foot␠the␠the␠her

 cut ␠the␠the..↵ · A.↵.↵↵ · B↵↵↵

### C8902 ␠the↵↵,␠but.↵,␠she␠woulds, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|↵|↵|,|1 1 1 1
2|␠but␠she␠was␠too|␠but|.|↵|,|1 1 1 1
3|␠busy␠to␠think␠about|␠she|␠would|s|,|1 1 1 1

 offplan ␠the↵↵␠The · ␠wood␠floor.↵↵ · A␠floor↵↵↵↵

 swap ␠the↵↵, · ␠but.., · ␠she␠woulds,

 flip ␠the↵↵, · ␠but.↵, · ␠she␠woulds,

 cut ␠the,s’s · ,,s’s · ,.,,

### D8901 ␠the␠floor␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠floor|␠the|␠and|1 1 1 1
2|␠but␠she␠was␠too|␠the|␠the|␠the|␠the|1 1 1 1
3|␠busy␠to␠think␠about|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠floor␠the␠and · ␠the␠of␠the␠and · ␠the␠floor␠the␠and

 swap ␠the␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠floor␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠the,, · ␠but,␠the␠of · ␠the,␠the,

### D8902 ␠the␠floor␠she␠of␠her␠she␠she␠of␠her␠but␠she␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠floor|␠she|␠of|3 3 1 1
2|␠but␠she␠was␠too|␠her|␠she|␠she|␠of|1 1 1 1
3|␠busy␠to␠think␠about|␠her|␠but|␠she|␠of|3 1 1 1

 offplan ␠the␠floorShe’s · ␠been␠very␠she␠of · ␠her␠wet␠she␠of

 swap ␠the␠floor␠she␠of · ␠her␠she␠she␠of · ␠her␠but␠she␠of

 flip ␠the␠floor␠she␠of · ␠her␠she␠she␠of · ␠her␠but␠she␠of

 cut ␠the␠she␠she, · ␠but␠she␠she␠would · ␠be␠she␠she␠she

### E8901 ␠the␠and␠the␠the␠and␠of␠the␠the␠and␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|␠and|␠the|␠the|1 3 1 1
2|␠but␠she␠was␠too|␠and|␠of|␠the|␠the|3 3 1 1
3|␠busy␠to␠think␠about|␠and|␠of|␠the|␠the|3 3 1 1

 offplan ␠the␠floor.. · ␠A␠words,, · ␠B,,,

 swap ␠the␠and␠the␠the · ␠and␠of␠the␠the · ␠and␠of␠the␠the

 flip ␠the␠and␠the␠the · ␠and␠of␠the␠the · ␠and␠of␠the␠the

 cut ␠the␠and.. · ␠A␠and.. · ␠B␠and..

### E8902 ␠the↵␠a,␠but↵␠a␠a↵↵␠a↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠old␠house,|␠the|↵|␠a|,|1 1 1 1
2|␠but␠she␠was␠too|␠but|↵|␠a|␠a|1 1 1 1
3|␠busy␠to␠think␠about|↵|↵|␠a|↵|1 1 1 1

 offplan ␠the↵le, · ␠but␠of␠a␠a · ␠little,␠she,

 swap ␠the↵␠a, · ␠but↵␠a␠a · ↵↵␠a↵

 flip ␠the↵␠a, · ␠but↵␠a␠a · ↵↵␠a↵

 cut ␠the↵␠a, · ␠but,␠a, · ␠she,␠a,

## 33 GUM_whow_skittles-26 

输入 Add the Skittles (20 - 25 per 

原生 ␠student)␠and␠the␠Gummy␠Bears␠(15␠-␠ 

原文 ␠350␠ml␠/␠11.8␠fl

### A8901 ␠day)))␠+␠.␠to␠the␠␠(. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠day|)|)|)|3 4 4 3
2|␠Gummy␠Bears␠(|␠+|␠|.|␠to|3 4 4 4
3|15␠-␠|␠the|␠|␠(|.|2 4 4 4

 offplan ␠day))) · ␠+␠.␠to · ␠the␠to..

 swap ␠day))) · ␠+␠.␠to · ␠the␠␠(.

 cut ␠day))) · ␠+␠␠(␠to · ␠the␠␠(␠to

### A8902 ␠student)␠candy)␠and␠the␠make␠the␠total␠of␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠student|)|␠candy|)|3 1 1 1
2|␠Gummy␠Bears␠(|␠and|␠the|␠make|␠the|1 1 1 1
3|15␠-␠|␠total|␠of|␠make|␠the|1 1 1 1

 offplan ␠student))) · ␠+␠the)) · 0␠0␠(

 swap ␠student)␠make0 · ␠and␠and␠make␠the · ␠␠to␠make␠the

 cut ␠student))) · ␠+␠(␠s · weets␠(␠candiess

### B8901 ␠)␠to␠how␠many␠the␠to␠how␠many␠to␠to␠how 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠|)|␠to|␠how|4 4 4 4
2|␠Gummy␠Bears␠(|␠many|␠the|␠to|␠how|4 4 4 4
3|15␠-␠|␠many|␠to|␠to|␠how|4 4 4 4

 offplan ␠student))) · ␠+␠␠for␠students · ␠(␠␠(␠who

 swap ␠)␠to␠how · ␠many␠the␠to␠how · ␠many␠to␠to␠how

 flip ␠)␠to␠how · ␠many␠the␠to␠how · ␠many␠to␠to␠how

 cut ␠))␠to · ␠the␠to␠the␠to · ␠(␠too␠to

### B8902 ␠day␠to,␠candy␠day␠she,␠how␠many␠she,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠day|␠to|,|␠candy|2 2 2 2
2|␠Gummy␠Bears␠(|␠day|␠she|,|␠how|2 2 2 2
3|15␠-␠|␠many|␠she|,|␠she|2 2 2 2

 offplan ␠hour))␠but · ,␠total)␠cost · ␠␠the)␠$

 swap ␠day␠to,␠candy · ␠day␠she,␠how · ␠many␠she,␠she

 flip ␠day␠to,␠candy · ␠day␠she,␠how · ␠many␠she,␠she

 cut ␠day␠and,␠candy · )␠and,␠candy · ␠to␠and,␠candy

### C8901 ␠day))␠and␠the␠the0␠and␠the␠the0␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠day|)|)|␠and|3 1 2 2
2|␠Gummy␠Bears␠(|␠the|␠the|0|␠and|2 1 1 1
3|15␠-␠|␠the|␠the|0|␠and|2 1 1 2

 offplan ␠day))␠and · ␠the␠to␠the␠( · 2))␠and

 swap ␠day))) · ␠+␠of0␠and · ␠of000

 flip ␠hour))) · ␠+␠of0␠and · ␠of000

 cut ␠day))) · ␠+.␠(. · ␠.ice␠(.

### C8902 ␠)))␠+␠as␠to␠␠a␠␠( 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠|)|)|)|2 1 1 1
2|␠Gummy␠Bears␠(|␠+|␠a|s|␠to|1 1 1 1
3|15␠-␠|␠|␠a|␠|␠(|1 1 1 1

 offplan ␠student))) · ␠+␠␠␠( · ␠␠the␠(␠(

 swap ␠))) · ␠+␠tos␠to · ␠␠a␠␠(

 flip ␠))) · ␠+␠as␠to · ␠␠a␠,

 cut ␠))) · ␠to,s, · ␠and,s,

### D8901 ␠day)))␠+␠the␠the␠and␠the␠the␠(␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠day|)|)|)|3 1 1 1
2|␠Gummy␠Bears␠(|␠+|␠the|␠the|␠and|1 1 1 1
3|15␠-␠|␠the|␠the|␠(|␠the|1 1 1 1

 offplan ␠student))) · ␠+␠the␠and␠and · ␠the2␠(2

 swap ␠day))) · ␠+␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠day))) · ␠+␠the␠the␠and · ␠the␠the␠(␠the

 cut ␠day))) · ␠+␠(␠(␠( · 2␠))

### D8902 ␠day)))␠+␠to)␠of␠the))␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠day|)|)|)|3 1 1 1
2|␠Gummy␠Bears␠(|␠+|␠to|)|␠of|4 1 1 1
3|15␠-␠|␠the|)|)|␠of|4 1 1 1

 offplan ␠day))) · ␠+␠but␠=␠of · ␠Sk␠)␠(

 swap ␠day))) · ␠+␠()␠of · ␠the))␠of

 flip ␠day))) · ␠+␠()␠of · ␠the))␠of

 cut ␠day))) · ␠+␠(., · ␠␠))

### E8901 ␠)))␠to␠and␠␠the2␠the␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠|)|)|)|3 3 3 3
2|␠Gummy␠Bears␠(|␠to|␠and|␠|␠the|3 3 3 3
3|15␠-␠|2|␠the|␠|␠the|3 3 1 1

 offplan ␠))) · ␠+␠and.␠the · ␠␠and.␠the

 swap ␠))) · ␠to␠and␠␠the · 2␠the␠␠the

 flip ␠))) · ␠to␠and␠␠the · 2␠the␠␠the

 cut ␠))) · ␠to␠and1␠to · ␠␠and11

### E8902 ␠hour)␠a,␠and␠a␠a␠a␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠student)␠and␠the|␠hour|)|␠a|,|1 1 1 1
2|␠Gummy␠Bears␠(|␠and|␠a|␠a|␠a|1 1 1 1
3|15␠-␠|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠student))) · ␠+␠␠() · ␠=0le)

 swap ␠hour)␠a, · ␠and␠a␠a␠a · ␠a␠a␠a,

 flip ␠hour)␠a, · ␠and␠a␠a␠a · ␠a␠a␠a,

 cut ␠hour,␠a, · ␠b,␠a, · ␠b,␠a,

## 34 GUM_bio_padalecki-13 

输入 Padalecki won Fox Broadcasting's 1999 "Claim to Fame Contest"; 

原生 ␠he␠was␠the␠first␠African␠American␠to␠win␠the␠award.␠He 

原文 ␠he␠subsequently␠appeared␠at␠the␠Teen␠Choice␠Awards,␠where␠he␠met

### A8901 ␠he␠.␠to␠the␠in,,␠and..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠|.|␠to|3 3 4 4
2|␠African␠American␠to␠win|␠the|␠in|,|,|3 4 4 4
3|␠the␠award.␠He|␠and|.|.|␠the|4 4 4 4

 offplan ␠he␠.␠he · ␠was.␠his. · ␠He␠.␠and

 swap ␠he␠.␠to · ␠the␠,, · ␠and..␠the

 cut ␠he␠:␠to · ␠␠:␠and · ␠␠␠of.

### A8902 ␠he2He␠he2␠a␠made␠the␠␠and␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|2|He|␠he|4 1 1 1
2|␠African␠American␠to␠win|2|␠a|␠made|␠the|3 1 1 1
3|␠the␠award.␠He|␠|␠and|␠of|␠the|3 1 3 1

 offplan ␠he2He9 · 99␠made␠the · ␠"␠amovie␠of

 swap ␠he2He␠he · 2␠a␠made␠the · ␠␠and␠of␠the

 cut ␠he:␠hea · :␠was␠hea · ↵↵␠hea

### B8901 ␠he␠he␠he␠his␠"␠he␠to␠his␠"␠he␠to␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠he|␠he|␠his|3 3 4 4
2|␠African␠American␠to␠win|␠"|␠he|␠to|␠his|4 3 4 4
3|␠the␠award.␠He|␠"|␠he|␠to|␠his|4 4 4 4

 offplan ␠he␠he␠was␠was · ␠a␠"␠in␠Fox · 's".".↵↵

 swap ␠he␠he␠he␠his · ␠"␠he␠to␠his · ␠"␠his␠to␠his

 flip ␠he␠he␠he␠his · ␠"␠he␠to␠his · ␠"␠he␠to␠his

 cut ␠he␠too␠was · ␠a␠too␠his · ␠to␠too␠to

### B8902 ␠he␠he,␠he,␠the,␠he,␠he,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠he|,|␠he|1 1 1 1
2|␠African␠American␠to␠win|,|␠the|,|␠he|2 1 1 1
3|␠the␠award.␠He|,|␠he|,|␠he|2 1 1 1

 offplan ␠he0␠"␠he · ␠was␠been␠"␠a · ␠member␠of"␠for

 swap ␠he␠he,␠he · ,␠the,␠he · ,␠he,␠he

 flip ␠he␠he,␠he · ,␠the,␠he · ,␠he,␠he

 cut ␠he␠was,'s · ␠he,,'s · ,,,'s

### C8901 ␠he␠his␠his␠his␠first␠the␠the␠and␠his␠his␠his␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠his|␠his|␠his|2 1 1 2
2|␠African␠American␠to␠win|␠first|␠the|␠the|␠and|2 1 2 2
3|␠the␠award.␠He|␠his|␠his|␠his|␠his|2 1 2 2

 offplan ␠he␠his␠his␠and · ␠his␠film␠the␠the · ␠"␠"␠the␠the

 swap ␠he␠hishis␠his · ␠first␠first␠the␠and · ␠his␠award␠his␠his

 flip ␠he␠his␠his␠his · ␠␠the␠the␠and · ␠the␠his␠his␠his

 cut ␠he␠of␠his, · ␠he␠of␠his, · ␠he␠of␠his,

### C8902 ␠he␠as␠award␠winner␠the,␠member␠of␠of.'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠a|s|␠award|1 1 1 1
2|␠African␠American␠to␠win|␠winner|␠the|,|␠member|1 1 1 1
3|␠the␠award.␠He|␠of|␠of|.|'s|1 1 1 1

 offplan ␠he␠was␠a␠award · -winning␠the␠recipient␠recipient · ␠of␠The␠of␠of

 swap ␠he␠as␠award · ␠winner␠the,␠member · ␠of␠the␠of␠award

 flip ␠he␠as␠award · ␠winner␠the,␠member · ␠of␠of␠of's

 cut ␠he␠wass␠was · ␠a,s's · ␠and,s␠member

### D8901 ␠he,␠the␠the␠",␠the␠was,␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|,|␠the|␠the|1 1 1 1
2|␠African␠American␠to␠win|␠"|,|␠the|␠was|1 1 1 1
3|␠the␠award.␠He|,|␠the|␠the|␠the|1 1 1 1

 offplan ␠he,␠he␠he · ,␠he␠and␠and · ␠he␠winner␠he␠the

 swap ␠he,␠the␠the · ␠",␠the␠was · ,␠the␠the␠the

 flip ␠he,␠the␠the · ␠",␠the␠was · ,␠the␠the␠the

 cut ␠he,,, · ␠was,,, · ␠a,,␠of

### D8902 ␠he␠he␠he␠of␠was␠was␠was␠of␠the␠but␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠he|␠he|␠of|4 1 1 1
2|␠African␠American␠to␠win|␠was|␠was|␠was|␠of|1 1 1 1
3|␠the␠award.␠He|␠the|␠but|␠of|␠of|3 1 1 1

 offplan ␠he␠he␠He␠was · ␠a␠␠he␠was · ␠a␠he␠He␠who

 swap ␠he␠he␠he␠he · ␠he␠was␠was␠of · ␠the␠he␠he␠of

 flip ␠he␠he␠he␠of · ␠was␠was␠was␠of · ␠the␠but␠of␠of

 cut ␠he␠he␠he, · ␠he␠he,, · ␠he␠he,,

### E8901 ␠he␠the␠␠the␠␠the␠the␠the␠␠and␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠the|␠|␠the|2 3 1 3
2|␠African␠American␠to␠win|␠|␠the|␠the|␠the|3 1 1 1
3|␠the␠award.␠He|␠|␠and|␠|␠the|3 3 1 1

 offplan ␠he␠and␠"␠the · ␠␠and"␠the · ␠␠and.␠the

 swap ␠he␠the␠␠the · ␠␠the␠the␠the · ␠␠the␠␠the

 flip ␠he␠the␠␠the · ␠␠the␠the␠the · ␠␠and␠␠the

 cut ␠he␠and1. · ␠were␠were1␠the · ␠and␠and1.

### E8902 ␠he␠and␠a,␠who␠the␠a,␠were␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠he␠was␠the␠first|␠he|␠and|␠a|,|1 1 1 1
2|␠African␠American␠to␠win|␠who|␠the|␠a|,|1 1 1 1
3|␠the␠award.␠He|␠were|␠a|␠a|,|1 1 1 1

 offplan ␠he␠Hele, · ␠his␠and␠, · ␠and␠␠and,

 swap ␠he␠and␠a, · ␠who␠the␠a, · ␠won␠a␠a,

 flip ␠he␠and␠a, · ␠who␠the␠a, · ␠won␠a␠a,

 cut ␠he,␠a, · ␠was,␠a, · ␠and,␠a,

## 35 GUM_textbook_evoethics-23 

输入 Mirroring Ruse’s claim, moral facts could be purged from 

原生 ␠the␠world␠if␠we␠were␠to␠remove␠the␠moral␠facts␠from␠the 

原文 ␠what␠we␠assume␠to␠exist␠because␠they␠do␠not␠perform␠an␠important

### A8901 ␠the␠context,␠the␠context,,␠the␠context,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠context|,|␠the|3 3 4 3
2|␠were␠to␠remove␠the|␠context|,|,|␠the|3 4 4 3
3|␠moral␠facts␠from␠the|␠context|,|,|␠the|3 4 4 3

 offplan ␠the␠system,␠the · ␠system.,, · ␠can␠the,␠the

 swap ␠the␠context,␠the · ␠context,,␠the · ␠context,,␠the

 cut ␠the␠(,, · ␠and,,, · ␠of.␠of.

### A8902 ␠the␠language,␠by␠as␠the␠but␠the␠language␠the␠but␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠language|,|␠by|1 3 1 1
2|␠were␠to␠remove␠the|␠as|␠the|␠but|␠the|3 1 1 1
3|␠moral␠facts␠from␠the|␠language|␠the|␠but|␠the|3 1 1 1

 offplan ␠the␠claim,, · ␠and␠the,, · ␠and,,,

 swap ␠the␠moral,␠the · ␠world␠the␠but␠the · ␠universe␠could␠But␠the

 cut ␠theik↵, · ␠and,,, · ␠the,,,

### B8901 ␠the␠world,’s␠and␠that,␠the␠world␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠world|,|’s|3 4 4 4
2|␠were␠to␠remove␠the|␠and|␠that|,|␠the|4 3 4 4
3|␠moral␠facts␠from␠the|␠world|␠of|␠of|␠of|4 4 4 4

 offplan ␠the␠.’s · ␠history..␠and · ...’s

 swap ␠the␠world,’s · ␠and␠that,␠the · ␠world␠of␠of␠of

 flip ␠the␠world,’s · ␠and␠that,␠the · ␠world␠of␠of␠of

 cut ␠the’ss’s · ␠mind␠toss · .␠tos’s

### B8902 ␠society␠realm␠context␠and␠and␠the,␠society␠could␠the,␠could 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠society|␠realm|␠context|␠and|1 1 1 1
2|␠were␠to␠remove␠the|␠and|␠the|,|␠society|2 1 1 1
3|␠moral␠facts␠from␠the|␠could|␠the|,|␠could|2 1 1 1

 offplan ␠existence␠universe␠knowledge1 · .␠The.␠but · .␠could.␠But

 swap ␠society␠realm␠context␠and · ␠and␠the,␠society · ␠could␠the,␠could

 flip ␠society␠realm␠context␠and · ␠and␠the,␠society · ␠could␠the,␠could

 cut ␠the␠and,␠of · ␠course␠the,’s · ␠the␠the,␠of

### C8901 ␠the␠world␠the␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠world|␠the|␠and|2 2 2 2
2|␠were␠to␠remove␠the|␠the|␠the|␠the|␠and|2 1 2 2
3|␠moral␠facts␠from␠the|␠the|␠the|␠the|␠and|2 1 2 2

 offplan ␠the␠world␠the␠and · ␠the␠were␠the␠and · ␠the␠the␠the␠and

 swap ␠the␠language␠in␠and · ␠the␠world␠the␠and · .␠the␠the␠and

 flip ␠the␠world␠the␠and · ␠the␠of␠the␠and · ␠the␠the␠the␠and

 cut ␠theular,␠by · ␠theing,, · ␠and,,,

### C8902 ␠the␠beliefs’s␠belief0,’s␠belief␠beliefss’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠belief|s|’s|1 1 1 1
2|␠were␠to␠remove␠the|␠belief|0|,|’s|1 1 1 1
3|␠moral␠facts␠from␠the|␠belief|␠beliefs|s|’s|1 1 1 1

 offplan ␠the␠moral␠by’s · .␠a␠a’s · .␠the␠a’s

 swap ␠the␠beliefs’s · ␠belief0,’s · ␠belief␠beliefss’s

 flip ␠the␠beliefs’s · ␠belief0,’s · ␠belief␠beliefss’s

 cut ␠the,s’s · ,,s’s · ,,s’s

### D8901 ␠the␠context␠the␠the␠same␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠context|␠the|␠the|1 1 1 1
2|␠were␠to␠remove␠the|␠same|␠the|␠the|␠the|1 1 1 1
3|␠moral␠facts␠from␠the|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠context␠and␠and · ␠the␠system␠could␠and · ␠be␠be␠be␠and

 swap ␠the␠context␠the␠the · ␠same␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠context␠the␠the · ␠same␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠the␠of, · ␠and,␠the␠of · ,,,,

### D8902 ␠the␠world␠the␠of␠the␠and␠the␠of␠the␠The␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠world|␠the|␠of|4 3 1 1
2|␠were␠to␠remove␠the|␠the|␠and|␠the|␠of|3 1 1 1
3|␠moral␠facts␠from␠the|␠the|␠The|␠of|␠of|3 3 3 1

 offplan ␠the␠moral␠The’s · ␠by␠but␠system’s · ␠of␠but␠The␠of

 swap ␠the␠world␠the␠of · ␠the␠and␠the␠of · ␠the␠The␠of␠of

 flip ␠the␠world␠the␠of · ␠the␠and␠the␠of · ␠the␠The␠of␠of

 cut ␠the,␠the␠believe · ␠of␠of,␠of · ␠of,,,

### E8901 ␠the␠of␠the␠the␠of␠of␠the␠the␠of␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠of|␠the|␠the|2 3 3 3
2|␠were␠to␠remove␠the|␠of|␠of|␠the|␠the|3 3 3 3
3|␠moral␠facts␠from␠the|␠of|␠of|␠the|␠the|3 3 3 3

 offplan ␠the␠minds.␠by · ,␠and,␠the · ␠moral␠of␠of␠the

 swap ␠the␠of␠the␠the · ␠of␠of␠the␠the · ␠of␠of␠the␠the

 flip ␠the␠of␠the␠the · ␠of␠of␠the␠the · ␠of␠of␠the␠the

 cut ␠the␠of␠of␠of · ␠of␠and␠of␠of · ␠of␠of␠of␠of

### E8902 ␠the␠world␠a,␠but,␠a,␠could,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠world␠if␠we|␠the|␠world|␠a|,|1 1 1 1
2|␠were␠to␠remove␠the|␠but|,|␠a|,|1 1 1 1
3|␠moral␠facts␠from␠the|␠could|,|␠a|,|1 1 1 1

 offplan ␠the␠world␠by, · ␠for,., · ␠and,,,

 swap ␠the␠world␠a, · ␠but,␠a, · ␠could,␠a,

 flip ␠the␠world␠a, · ␠but,␠a, · ␠could,␠a,

 cut ␠the␠of␠a, · ␠b,␠a, · ␠b,␠a,

## 36 GUM_court_property-25 

输入 I believe that discussion will make clear that the interest here is possession of personal 

原生 ␠property.␠The␠question␠is␠whether␠the␠interest␠in␠personal␠property␠is 

原文 ␠property␠and␠that␠process␠due␠is␠not␠a␠contested␠case␠under␠Chapter

### A8901 ␠property.,␠the␠interest.␠of␠the␠property..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|.|,|␠the|3 4 4 3
2|␠is␠whether␠the␠interest|␠interest|.|␠of|␠the|3 4 4 3
3|␠in␠personal␠property␠is|␠property|.|.|␠the|3 4 4 3

 offplan ␠property.,␠the · ␠which␠question,␠the · ␠interest␠interest␠of␠the

 swap ␠property.,␠the · ␠interest.␠of␠the · ␠property␠is.␠the

 cut ␠property,␠of, · ␠and,␠of␠to · ..␠of.

### A8902 ␠property.␠freedom␠the␠right␠I␠property␠the␠right␠is␠possession␠property 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|.|␠freedom|␠the|1 1 1 1
2|␠is␠whether␠the␠interest|␠right|␠I|␠property|␠the|3 1 3 1
3|␠in␠personal␠property␠is|␠right|␠is|␠possession|␠property|3 3 3 1

 offplan ␠property␠property.␠is · ␠the␠is␠property␠is · ␠a␠a?␠the

 swap ␠property␠and␠freedom␠the · ␠right␠I␠property␠the · ␠right␠I␠possession␠property

 cut ␠property␠is,, · ␠and,,, · ␠and,,,

### B8901 ␠property,,␠the␠interest1␠of␠of␠the␠possession␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|,|,|␠the|3 3 4 4
2|␠is␠whether␠the␠interest|␠interest|1|␠of|␠of|3 3 4 4
3|␠in␠personal␠property␠is|␠the|␠possession|␠to|␠the|3 3 4 4

 offplan ␠property.,␠property · ␠is␠is␠the␠has · ␠a␠that.␠property

 swap ␠property,,␠the · ␠interest1␠of␠of · ␠the␠possession␠to␠the

 flip ␠property,,␠the · ␠interest1␠of␠of · ␠the␠possession␠to␠the

 cut ␠property,os · ␠the␠thato␠the · ␠interest␠ofo␠that

### B8902 ␠property␠and,␠and␠not␠that,␠property.␠that,␠property 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|␠and|,|␠and|2 1 1 1
2|␠is␠whether␠the␠interest|␠not|␠that|,|␠property|2 1 1 1
3|␠in␠personal␠property␠is|.|␠that|,|␠property|2 1 1 1

 offplan ␠property.␠property␠property · .␠the␠property␠property · .␠of␠property␠property

 swap ␠property␠and,␠and · ␠not␠that,␠property · .␠that,␠property

 flip ␠property␠and,␠and · ␠not␠that,␠property · .␠that,␠property

 cut ␠property␠and,␠of · ␠course,,'s · ␠the,,␠of

### C8901 ␠property␠the␠the␠and␠the␠of␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|␠the|␠the|␠and|2 1 2 2
2|␠is␠whether␠the␠interest|␠the|␠of|␠the|␠and|2 1 2 2
3|␠in␠personal␠property␠is|␠the|␠the|␠the|␠and|2 2 2 2

 offplan ␠property␠property␠the␠and · ␠the␠property␠property␠and · ␠the␠The␠the␠and

 swap ␠propertyits.␠and · ␠the␠the␠the␠the · ␠interest␠the␠the␠and

 flip ␠property␠the␠the␠and · ␠the␠of␠the␠and · ␠the␠the␠the␠and

 cut ␠propertyies,. · ␠The.,. · ␠The␠of,.

### C8902 ␠property,s␠rights␠and␠the,␠rights␠of␠the,'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|,|s|␠rights|1 1 1 1
2|␠is␠whether␠the␠interest|␠and|␠the|,|␠rights|1 1 1 1
3|␠in␠personal␠property␠is|␠of|␠the|,|'s|1 1 1 1

 offplan ␠property,,␠property · ␠that␠the␠the, · ␠is␠the␠the␠has

 swap ␠property,s␠rights · ␠and␠the,␠rights · ␠of␠the,'s

 flip ␠property,s␠rights · ␠and␠the,␠rights · ␠of␠the,'s

 cut ␠property,s␠rights · ,,s␠rights · ␠to,s’s

### D8901 ␠property␠the␠and␠and␠that␠the␠the␠the␠interest␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|␠the|␠and|␠and|1 1 1 1
2|␠is␠whether␠the␠interest|␠that|␠the|␠the|␠the|1 1 1 1
3|␠in␠personal␠property␠is|␠interest|␠the|␠the|␠the|1 1 1 1

 offplan ␠propertyness␠andand · ␠that␠that␠the␠and · ␠that␠the␠the␠the

 swap ␠property␠the␠and␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠property␠the␠and␠and · ␠that␠the␠the␠the · ␠interest␠the␠the␠the

 cut ␠property,,, · ␠and,,, · ␠the␠the␠of,

### D8902 ␠property,␠the␠of␠which␠of␠the␠of␠the␠but␠is␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|,|␠the|␠of|3 1 1 1
2|␠is␠whether␠the␠interest|␠which|␠of|␠the|␠of|3 3 1 1
3|␠in␠personal␠property␠is|␠the|␠but|␠is|␠of|3 3 1 1

 offplan ␠property␠the↵↵␠will · ␠be␠I↵↵␠that · ␠will␠a↵↵␠property

 swap ␠property,␠the␠of · ␠which␠of␠the␠of · ␠the␠but␠is␠of

 flip ␠property,␠the␠of · ␠which␠of␠the␠of · ␠the␠but␠is␠of

 cut ␠property␠the␠the␠believe · ␠that␠the␠the␠of · ␠the␠of␠the␠of

### E8901 ␠property␠the␠the␠the␠interest␠of␠of␠of␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|␠the|␠the|␠the|2 1 1 1
2|␠is␠whether␠the␠interest|␠interest|␠of|␠of|␠of|2 3 1 1
3|␠in␠personal␠property␠is|␠the|␠the|␠the|␠the|2 1 1 1

 offplan ␠property..␠the · ␠question␠language␠is␠the · ␠English␠language,,

 swap ␠property␠the␠the␠the · ␠interest␠of␠of␠of · ␠the␠the␠the␠the

 flip ␠property␠the␠the␠the · ␠interest␠of␠of␠of · ␠the␠the␠the␠the

 cut ␠and␠and,, · ␠and␠of␠of␠of · ␠the␠and␠of␠of

### E8902 ␠property␠and␠a,␠I␠a␠a,␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠property.␠The␠question|␠property|␠and|␠a|,|1 1 1 1
2|␠is␠whether␠the␠interest|␠I|␠a|␠a|,|1 1 1 1
3|␠in␠personal␠property␠is|␠a|␠a|␠a|,|1 1 1 1

 offplan ␠property↵␠property, · ␠not,␠property↵ · ␠property␠The.,

 swap ␠property␠and␠a, · ␠I␠a␠a, · ␠a␠a␠a,

 flip ␠property␠and␠a, · ␠I␠a␠a, · ␠a␠a␠a,

 cut ␠property,␠a, · ␠which,␠a, · ␠a,␠a,

## 37 GUM_interview_stardust-34 

输入 This is the ARES group that handles returned samples (Moon Rocks, Genesis chips, Meteor 

原生 ites,␠etc.)␠from␠the␠Apollo␠missions.␠The␠group␠is 

原文 ites,␠and␠Interplanetary␠Dust␠Particles␠collected␠by␠U

### A8901 ites).)␠and␠the␠other␠is␠the␠A␠that␠group␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|).|)|␠and|3 4 4 3
2|␠from␠the␠Apollo␠missions|␠the|␠other|␠is|␠the|3 4 4 4
3|.␠The␠group␠is|␠A|␠that|␠group|␠the|3 4 4 3

 offplan ites).,, · ␠and␠the,␠the · ,.,␠the

 swap ites).,, · ␠and,,, · ␠what,,,

 cut ites,), · ␠and␠the␠the␠to · ␠be␠c␠of␠to

### A8902 ites␠and).↵↵␠the␠A␠group␠sample␠the␠returned␠sample␠samples␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠and|).↵↵|␠the|1 1 1 1
2|␠from␠the␠Apollo␠missions|␠A|␠group|␠sample|␠the|1 1 1 1
3|.␠The␠group␠is|␠returned|␠sample|␠samples|␠the|1 1 1 1

 offplan ites␠and).↵↵, · ␠and0↵↵␠the · ␠A␠the␠that␠group

 swap ites␠and␠chips␠the · ␠A␠samples␠samples␠the · ␠returned␠The␠samples␠the

 cut ites␠samples␠samples, · ␠etc␠etc␠samples, · ␠and␠and␠thees

### B8901 ites␠samples,␠samples␠from␠that,␠samples␠from␠which,␠samples 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠samples|,|␠samples|4 4 4 4
2|␠from␠the␠Apollo␠missions|␠from|␠that|,|␠samples|3 4 4 4
3|.␠The␠group␠is|␠from|␠which|,|␠samples|3 4 4 4

 offplan ites),␠samples · ␠that␠.␠and · ␠and␠and.␠samples

 swap ites␠samples,␠samples · ␠from␠that,␠samples · ␠from␠which,␠samples

 flip ites␠samples,␠samples · ␠from␠that,␠samples · ␠from␠which,␠samples

 cut ites)ss · .␠thatss · .␠thess

### B8902 ites␠data,␠data␠from,,␠data␠from␠the,␠data 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠data|,|␠data|2 2 2 2
2|␠from␠the␠Apollo␠missions|␠from|,|,|␠data|2 1 1 2
3|.␠The␠group␠is|␠from|␠the|,|␠data|1 1 1 2

 offplan ites␠data)␠etc · .␠data␠data␠The · ␠is0␠is␠data

 swap ites␠data,␠data · ␠from,,␠data · ␠from␠the,␠data

 flip ites␠data,␠data · ␠from,,␠data · ␠from␠the,␠data

 cut ites␠and,␠samples · ␠from␠and,␠samples · ␠from␠and,␠samples

### C8901 ites␠etc␠etc,␠etc␠the␠etc␠etc)␠etc␠etc␠etc 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠etc|␠etc|,|2 1 2 2
2|␠from␠the␠Apollo␠missions|␠etc|␠the|␠etc|␠etc|2 1 1 2
3|.␠The␠group␠is|)|␠etc|␠etc|␠etc|2 1 2 2

 offplan ites␠samples␠etc) · ␠from␠the␠the␠and · ␠the␠laboratories␠the␠The

 swap ites␠etc␠etc, · ␠etc␠the␠etc␠etc · )␠etc␠etc␠etc

 flip ites␠etc␠etc, · ␠etc␠the␠etc␠etc · )␠the␠etc␠etc

 cut ites,,, · ␠etcular,, · ␠etcular,,

### C8902 ites␠sampless)␠and␠thes.␠The␠thes␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠samples|s|)|1 1 1 1
2|␠from␠the␠Apollo␠missions|␠and|␠the|s|.|1 1 1 1
3|.␠The␠group␠is|␠The|␠the|s|␠is|1 1 1 1

 offplan ites␠samples)) · ␠and␠the␠and␠is · ␠the␠the␠the␠that

 swap ites␠sampless) · ␠and␠thes. · ␠The␠thes␠is

 flip ites␠sampless) · ␠and␠thes. · ␠The␠thes␠is

 cut ites␠sampless, · ␠etc␠sampless␠samples · ))s).

### D8901 ites␠the␠and␠and␠so␠the).↵␠the␠A␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠the|␠and|␠and|1 1 1 1
2|␠from␠the␠Apollo␠missions|␠so|␠the|).↵|␠the|1 1 1 1
3|.␠The␠group␠is|␠A|␠the|␠the|␠the|1 1 1 1

 offplan ites,␠etc␠etc · ␠other␠the␠the␠and · ␠the␠samples␠samples␠and

 swap ites␠the␠and␠and · ␠so␠the).↵␠the · ␠A␠the␠the␠the

 flip ites␠the␠and␠and · ␠so␠the).↵␠the · ␠A␠the␠the␠the

 cut ites,), · ␠etc,)) · ␠and,␠the␠of

### D8902 ites␠etc))␠and␠the␠from␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠etc|)|)|1 1 1 1
2|␠from␠the␠Apollo␠missions|␠and|␠the|␠from|␠of|4 1 1 1
3|.␠The␠group␠is|␠the|␠of|␠the|␠of|3 1 1 1

 offplan ites␠etc)) · ␠and␠I↵↵␠of · ␠course␠but␠they␠that

 swap ites␠etc)) · ␠and␠they␠from␠of · ␠the␠the␠the␠of

 flip ites␠etc)) · ␠and␠the␠from␠of · ␠the␠of␠the␠of

 cut ites))) · ␠and␠and)␠of · ␠the␠the))

### E8901 ites␠and,,␠and␠the␠and␠the.␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|␠and|,|,|3 3 3 3
2|␠from␠the␠Apollo␠missions|␠and|␠the|␠and|␠the|3 3 3 3
3|.␠The␠group␠is|.|␠the|␠the|␠the|3 3 3 3

 offplan ites␠samples,, · ␠and␠samples,, · ␠and␠and␠and,

 swap ites␠and,, · ␠and␠the␠and␠the · .␠the␠the␠the

 flip ites␠and,, · ␠and␠the␠and␠the · .␠the␠the␠the

 cut ites␠and,, · ␠and␠and)) · ␠and␠and,.

### E8902 ites,␠and,␠etc␠of␠a,␠b␠and␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|ites,␠etc.)|ites|,|␠and|,|1 1 1 1
2|␠from␠the␠Apollo␠missions|␠etc|␠of|␠a|,|4 1 1 1
3|.␠The␠group␠is|␠b|␠and|␠a|,|1 1 1 1

 offplan ites,␠and, · ␠etc␠of␠and, · ␠etc)␠and,

 swap ites,␠and, · ␠etc␠of␠a, · ␠b,␠a,

 flip ites,␠and, · ␠etc␠of␠a, · ␠b,␠a,

 cut ites,␠and, · ␠etc,␠a, · ␠b,␠a,

## 38 GUM_academic_lighting-36 

输入 The acute and chronic effects are the normal responses of the skin to UVR; 

原生 ␠the␠acute␠response␠is␠the␠immediate␠response␠to␠UVR;␠the 

原文 ␠acute␠reactions␠considered␠will␠be␠erythema␠(sunburn)

### A8901 ␠the␠UV␠is.␠the␠a␠to␠the␠skin␠to␠of. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|␠UV|␠is|.|3 3 4 3
2|␠the␠immediate␠response␠to|␠the|␠a|␠to|␠the|3 4 4 3
3|␠UVR;␠the|␠skin|␠to|␠of|.|3 4 4 3

 offplan ␠the2.␠the · ␠acuteness␠of␠the · ␠response␠to␠is␠the

 swap ␠the2.␠and · ␠the␠are␠of. · ␠are␠to.␠the

 cut ␠the␠␠of␠to · ␠U␠␠is␠to · ␠U␠␠of␠to

### A8902 ␠the1␠the␠the␠␠response␠UV␠the␠␠UV␠UV␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|1|␠the|␠the|1 1 1 1
2|␠the␠immediate␠response␠to|␠|␠response|␠UV|␠the|3 1 1 1
3|␠UVR;␠the|␠|␠UV|␠UV|␠the|1 1 1 1

 offplan ␠the1The, · 1␠the,␠the · 1␠the1␠the

 swap ␠the␠the␠the␠the · ␠effects␠the␠response␠the · ␠skin␠the␠U␠the

 cut ␠the␠and,␠ · 1ffects␠effectss · ␠the␠to␠thes

### B8901 ␠the1␠to␠UVB␠the␠to␠UVB␠UV␠to␠UV 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|1|␠to|␠UV|4 4 4 4
2|␠the␠immediate␠response␠to|B|␠the|␠to|␠UV|4 4 4 4
3|␠UVR;␠the|B|␠UV|␠to|␠UV|4 4 4 4

 offplan ␠the1.␠et · ␠is␠the.␠are · ␠the␠the.␠the

 swap ␠the1␠to␠UV · B␠the␠to␠UV · B␠UV␠to␠UV

 flip ␠the1␠to␠UV · B␠the␠to␠UV · B␠UV␠to␠UV

 cut ␠the皮u␠and · ␠the␠theus · ␠of␠theus

### B8902 ␠the␠the,␠and,␠of,␠and,␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|␠the|,|␠and|2 2 2 2
2|␠the␠immediate␠response␠to|,|␠of|,|␠and|2 2 2 2
3|␠UVR;␠the|,|␠the|,|␠and|2 2 2 2

 offplan ␠the0␠the␠UV · B␠is␠is␠a · ␠response␠to␠response␠UV

 swap ␠the␠the,␠and · ␠the␠of,␠and · ␠the␠the,␠and

 flip ␠the␠the,␠and · ␠the␠of,␠and · ␠of␠the,␠and

 cut ␠the␠the,␠and · ␠the␠are,␠and · ␠the␠are,␠and

### C8901 ␠theSun␠are␠and␠the␠are␠are␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|Sun|␠are|␠and|2 1 1 2
2|␠the␠immediate␠response␠to|␠the|␠are|␠are|␠and|1 1 1 2
3|␠UVR;␠the|␠the|␠the|␠the|␠and|2 1 1 2

 offplan ␠the1␠and␠and · ␠the␠are␠are␠and · ␠the␠effects␠the␠and

 swap ␠theSun␠the␠and · ␠the␠the␠are␠the · ␠normal␠sun␠the␠and

 flip ␠theSun␠are␠and · ␠the␠effect␠the␠and · ␠the␠the␠the␠and

 cut ␠theu␠are, · ␠in,,, · ␠andu,.

### C8902 ␠the␠the␠and␠is␠the␠a␠to␠responses␠of␠the␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|␠the|␠and|␠is|1 1 1 1
2|␠the␠immediate␠response␠to|␠the|␠a|␠to|␠responses|1 1 1 1
3|␠UVR;␠the|␠of|␠the|␠to|␠to|1 1 1 1

 offplan ␠the␠the␠the␠and · ␠the␠the␠the␠is · ␠the␠the␠the,

 swap ␠the␠the␠and␠is · ␠the␠the␠to␠responses · ␠of␠the␠to␠to

 flip ␠the␠the␠and␠is · ␠the␠a␠to␠responses · ␠of␠the␠to␠to

 cut ␠the␠skins, · ␠in␠ands, · ␠are␠thes,

### D8901 ␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|␠the|␠the|␠the|4 1 1 1
2|␠the␠immediate␠response␠to|␠the|␠the|␠the|␠the|1 1 1 1
3|␠UVR;␠the|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠the␠the␠and · ␠the␠effects␠the␠the · ␠the␠are␠the␠the

 swap ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠the␠the␠de · ␠novo,␠are␠of · ␠the␠the␠the␠is

### D8902 ␠they␠but␠the␠of␠UV␠but␠are␠of␠the␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠they|␠but|␠the|␠of|4 1 1 1
2|␠the␠immediate␠response␠to|␠UV|␠but|␠are|␠of|3 1 1 1
3|␠UVR;␠the|␠the|␠but|␠the|␠of|3 3 1 1

 offplan ␠they␠but␠they␠should · ␠be␠be␠be␠be · ␠be␠but␠They␠of

 swap ␠they␠but␠the␠of · ␠UV␠but␠are␠of · ␠the␠but␠the␠of

 flip ␠they␠but␠the␠of · ␠UV␠but␠are␠of · ␠the␠but␠the␠of

 cut ␠they␠the␠the␠of · ␠the␠are␠are␠of · ␠the␠of␠the␠of

### E8901 ␠the␠and␠the␠the␠are␠of␠of␠the␠skin␠and.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|␠and|␠the|␠the|3 3 3 3
2|␠the␠immediate␠response␠to|␠are|␠of|␠of|␠the|3 3 3 3
3|␠UVR;␠the|␠skin|␠and|.|␠the|3 3 3 3

 offplan ␠the␠and,␠the · ␠andness.␠the · ␠and␠and␠of␠the

 swap ␠the␠and␠the␠the · ␠are␠of␠of␠the · ␠skin␠and.␠the

 flip ␠the␠and␠the␠the · ␠are␠of␠of␠the · ␠skin␠and.␠the

 cut ␠the␠and␠and, · ␠the␠are␠are␠of · ␠the␠and␠of␠of

### E8902 ␠the␠the␠a,␠the,␠a,␠the␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠acute␠response␠is|␠the|␠the|␠a|,|1 1 1 1
2|␠the␠immediate␠response␠to|␠the|,|␠a|,|1 1 1 1
3|␠UVR;␠the|␠the|␠the|␠a|,|1 1 1 1

 offplan ␠the␠the␠the, · ␠or␠the␠the, · ␠is␠the␠is,

 swap ␠the␠the␠a, · ␠the,␠a, · ␠the␠the␠a,

 flip ␠the␠the␠a, · ␠the,␠a, · ␠the␠the␠a,

 cut ␠the,␠a, · ␠is,␠a, · ␠is,␠a,

## 39 GUM_news_afghan-25 

输入 Citing privacy rules, U.S. officials have not said why the team was initially denied visas, but Afghan Ambassador Ham 

原生 id␠Karzai␠said␠the␠country's␠government␠had␠not␠yet 

原文 dullah␠Mohib␠says␠there␠were␠concerns␠they␠would␠attempt␠to

### A8901 id␠said␠to␠the␠team␠that␠that␠the␠visa␠was␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠said|␠to|␠the|3 4 4 4
2|␠said␠the␠country's|␠team|␠that|␠that|␠the|3 4 4 4
3|␠government␠had␠not␠yet|␠visa|␠was|␠was|␠the|3 4 4 4

 offplan id␠said␠is␠the · ␠team␠is.↵␠that · ␠the␠is.↵␠the

 swap id␠said␠to␠the · ␠team␠that␠was␠the · ␠U␠to␠was␠the

 cut id␠(␠that␠the · ␠team␠c␠that, · ␠the␠c␠the.

### A8902 id␠to␠Secretary␠the␠State␠has␠U␠the␠␠said␠denied␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠to|␠Secretary|␠the|3 1 3 1
2|␠said␠the␠country's|␠State|␠has|␠U|␠the|3 1 1 1
3|␠government␠had␠not␠yet|␠|␠said|␠denied|␠the|3 1 3 1

 offplan id␠to␠said␠Ham · id␠the␠the␠the · ␠U␠said␠been␠the

 swap id␠to␠Secretary␠the · ␠State␠said␠visa␠the · ␠team␠the␠denied␠the

 cut id␠said␠saida · ␠was␠was,a · ␠␠team,a

### B8901 id␠the␠to␠officials␠that␠the␠that␠Afghan␠government␠to␠was␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠the|␠to|␠officials|3 3 4 3
2|␠said␠the␠country's|␠that|␠the|␠that|␠Afghan|3 3 4 4
3|␠government␠had␠not␠yet|␠government|␠to|␠was|␠the|3 3 4 4

 offplan id␠they␠said␠said · ␠the␠the␠was␠had · ␠been␠the␠be␠a

 swap id␠the␠to␠officials · ␠that␠the␠that␠Afghan · ␠government␠to␠was␠the

 flip id␠the␠to␠officials · ␠that␠the␠that␠Afghan · ␠government␠to␠was␠the

 cut id␠too␠has · ␠said␠thato␠to · o␠theo␠to

### B8902 id␠said,␠and␠the␠the,␠the␠was␠the,␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠said|,|␠and|2 1 1 1
2|␠said␠the␠country's|␠the|␠the|,|␠the|1 1 1 1
3|␠government␠had␠not␠yet|␠was|␠the|,|␠it|1 1 1 1

 offplan id␠said␠said␠said · ␠the␠The␠the␠Afghan · ␠government␠visa␠was␠visa

 swap id␠said,␠and · ␠the,,␠the · ␠was␠the,␠it

 flip id␠said,␠and · ␠the,,␠the · ␠was␠the,␠it

 cut id␠said,, · ␠",,␠of · ␠the,,␠of

### C8901 id␠the␠the␠the␠U␠of␠the␠and␠said␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠the|␠the|␠the|1 1 2 2
2|␠said␠the␠country's|␠U|␠of|␠the|␠and|1 1 2 2
3|␠government␠had␠not␠yet|␠said|␠the|␠the|␠the|2 1 2 2

 offplan id␠said␠the␠the · ␠country␠was␠the␠the · ␠firstthe␠the␠the

 swap id␠the␠the␠and · ␠the␠of␠the␠his · ␠country␠the␠the␠and

 flip id␠the␠the␠the · ␠country␠of␠the␠and · ␠the␠the␠the␠the

 cut idu␠the, · ␠a,,, · ␠and,␠the,

### C8902 id␠the,␠said␠the␠thes␠visa␠were␠weres␠were 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠the|,|␠said|1 1 1 1
2|␠said␠the␠country's|␠the|␠the|s|␠visa|1 1 1 1
3|␠government␠had␠not␠yet|␠were|␠were|s|␠were|1 1 1 1

 offplan id␠said␠said␠said · ␠the␠a␠a␠visa · ␠was␠been␠the␠was

 swap id␠the,␠said · ␠the␠thes␠visa · ␠were␠weres␠was

 flip id␠the,␠said · ␠the␠thes␠officials · ␠were␠weres␠were

 cut id,,, · ␠saidreds␠officials · ␠had␠hads␠members

### D8901 id␠the␠the␠the␠U␠the␠the␠the␠U␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠the|␠the|␠the|3 1 1 1
2|␠said␠the␠country's|␠U|␠the|␠the|␠the|1 1 1 1
3|␠government␠had␠not␠yet|␠U|␠the|␠the|␠the|1 1 1 1

 offplan idam␠said␠and · ␠the␠team␠the␠the · ␠team␠had␠said␠the

 swap id␠the␠the␠the · ␠U␠the␠the␠the · ␠the␠the␠the␠the

 flip id␠the␠the␠the · ␠U␠the␠the␠the · ␠the␠the␠the␠the

 cut id,,, · ␠said,␠the, · ,,␠of,

### D8902 id␠Shah␠was␠of␠the␠country␠said␠of␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠Shah|␠was|␠of|1 1 1 1
2|␠said␠the␠country's|␠the|␠country|␠said|␠of|1 1 1 1
3|␠government␠had␠not␠yet|␠the|␠the|␠the|␠of|1 1 1 1

 offplan id␠Ali␠Z␠said · ␠the␠the␠The␠were · ␠denied␠in␠were␠of

 swap id␠Shah␠was␠of · ␠the␠said␠said␠of · ␠the␠the␠the␠of

 flip id␠Shah␠was␠of · ␠the␠country␠said␠of · ␠the␠the␠the␠of

 cut id␠Khanar␠of · ␠the␠Afghanistan␠said␠of · ␠the␠the␠the,

### E8901 id␠the␠the␠the␠U␠of␠the␠the␠U␠have␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠the|␠the|␠the|3 3 1 1
2|␠said␠the␠country's|␠U|␠of|␠the|␠the|3 3 1 1
3|␠government␠had␠not␠yet|␠U|␠have|␠the|␠the|3 3 1 1

 offplan idly␠the␠the · ␠U␠country␠of␠the · ␠United␠Taliban␠has␠the

 swap id␠the␠the␠the · ␠U␠of␠the␠the · ␠U␠have␠the␠the

 flip id␠the␠the␠the · ␠U␠of␠the␠the · ␠U␠have␠the␠the

 cut id␠have␠of, · ␠said␠and␠of. · ␠and␠and␠of.

### E8902 id␠of␠a,␠said␠the␠a,␠was␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|id␠Karzai|id|␠of|␠a|,|1 1 1 1
2|␠said␠the␠country's|␠said|␠the|␠a|,|1 1 1 1
3|␠government␠had␠not␠yet|␠was|␠a|␠a|,|1 1 1 1

 offplan id␠ofh, · ␠who␠the␠the, · ␠said␠the␠the␠the

 swap id␠of␠a, · ␠said␠the␠a, · ␠was␠a␠a,

 flip id␠of␠a, · ␠said␠the␠a, · ␠was␠a␠a,

 cut id␠of␠a, · ␠said␠of␠a, · ␠the␠of␠a,

## 40 GUM_fiction_pixies-57 

输入 That was our previous Sunday morning adventure: most unpleasant, and 

原生 ␠most␠memorable,␠of␠the␠year.␠We␠had␠been␠to␠the 

原文 ␠marked␠by␠the␠death␠of␠a␠new␠French-press␠pot.

### A8901 ␠most␠had.␠the␠most...␠The... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠had|.|␠the|4 4 4 4
2|␠the␠year.␠We|␠most|.|.|.|3 4 4 4
3|␠had␠been␠to␠the|␠The|.|.|.|3 3 4 4

 offplan ␠most␠had.␠the · ␠most..␠We · ␠were␠been␠was␠the

 swap ␠most␠had.␠the · ␠most... · ␠The␠the..

 cut ␠most␠th␠of. · ␠We␠,␠to · ␠the␠␠the␠to

### A8902 ␠most␠a␠very␠the␠most␠for␠we␠the␠most␠We␠we␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠a|␠very|␠the|3 1 1 1
2|␠the␠year.␠We|␠most|␠for|␠we|␠the|3 1 1 1
3|␠had␠been␠to␠the|␠most|␠We|␠we|␠the|3 1 1 1

 offplan ␠most␠very,␠was · ␠the␠the.. · ␠A↵我们␠the

 swap ␠most␠very,␠the · ␠most␠we␠that␠the · ␠most␠I␠We␠the

 cut ␠most␠was,, · ␠and␠was,, · ␠and,,,

### B8901 ␠most␠we␠to␠we.␠that␠to␠the␠to␠that␠of␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠we|␠to|␠we|3 4 4 4
2|␠the␠year.␠We|.|␠that|␠to|␠the|4 4 4 4
3|␠had␠been␠to␠the|␠to|␠that|␠of|␠we|4 4 4 4

 offplan ␠most␠most␠was␠had · ␠in␠We.␠the · ␠weather␠was␠was␠was

 swap ␠most␠we␠to␠we · ␠very␠that␠to␠we · ␠very␠that␠to␠we

 flip ␠most␠we␠to␠we · .␠that␠to␠the · ␠to␠that␠of␠we

 cut ␠we␠that␠the␠that · ␠the␠we␠the␠we · ␠the␠we␠the␠we

### B8902 ␠most␠had,␠we␠had␠been,␠we␠had␠we,␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠had|,|␠we|2 2 1 1
2|␠the␠year.␠We|␠had|␠been|,|␠we|2 1 1 1
3|␠had␠been␠to␠the|␠had|␠we|,|␠we|2 1 2 1

 offplan ␠most␠had␠the␠but · ␠we␠The.␠But · ␠we␠we␠was␠we

 swap ␠most␠had,␠we · ␠had␠been,␠we · ␠had␠we,␠we

 flip ␠most␠had,␠we · ␠had␠been,␠we · ␠had␠we,␠we

 cut ␠most␠was,␠of · ␠the␠day,␠day · ,␠day,␠day

### C8901 ␠most␠firstthe␠our␠whole␠the␠the␠and␠the␠of␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠first|the|␠our|2 1 1 1
2|␠the␠year.␠We|␠whole|␠the|␠the|␠and|3 1 2 2
3|␠had␠been␠to␠the|␠the|␠of|␠the|␠and|1 1 1 2

 offplan ␠most␠most␠the␠the · ␠most␠we␠the␠and · ␠the␠and␠the␠and

 swap ␠most␠firstthe␠our · ␠whole␠our␠the␠and · ␠the␠our␠the␠and

 flip ␠most␠first␠our␠our · ␠first␠the␠the␠We · ␠were␠the␠the␠and

 cut ␠mosty␠our, · ␠they.. · ␠The,␠the.

### C8902 ␠most␠very,,␠and␠thes,␠and␠thes␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠very|,|,|1 1 1 1
2|␠the␠year.␠We|␠and|␠the|s|,|1 1 1 1
3|␠had␠been␠to␠the|␠and|␠the|s|␠was|1 1 1 1

 offplan ␠most␠yet,␠but · ␠we␠the.. · ____␠the↵,

 swap ␠most␠very,, · ␠and␠the␠a, · ␠was␠the␠a␠was

 flip ␠most␠very,, · ␠and␠thes, · ␠and␠thes␠was

 cut ␠most␠wass, · ␠and.., · ␠and..,

### D8901 ␠most␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠the|␠the|␠the|1 1 1 1
2|␠the␠year.␠We|␠the|␠the|␠the|␠the|1 1 1 1
3|␠had␠been␠to␠the|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠most␠the␠the␠we · ␠had.␠and␠and · ␠we␠the␠the␠and

 swap ␠most␠the␠the␠the · ␠most␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠most␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠most,␠the␠of · ␠the,., · ␠the,,,

### D8902 ␠most␠not␠we␠of␠all␠but␠we␠of␠all␠but␠we␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠not|␠we|␠of|4 1 1 1
2|␠the␠year.␠We|␠all|␠but|␠we|␠of|3 1 1 1
3|␠had␠been␠to␠the|␠all|␠but|␠we|␠of|3 1 1 1

 offplan ␠most␠not␠we␠of · ␠all␠but␠We␠were · ␠in␠But␠We␠of

 swap ␠we␠not␠we␠of · ␠course␠but␠we␠of · ␠course␠but␠we␠of

 flip ␠most␠not␠we␠of · ␠all␠but␠we␠of · ␠all␠but␠we␠of

 cut ␠most␠we␠we␠of · ␠all␠we␠we␠of · ␠all␠we␠we␠of

### E8901 ␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠the|␠the|␠the|␠the|3 1 1 1
2|␠the␠year.␠We|␠the|␠the|␠the|␠the|3 1 1 1
3|␠had␠been␠to␠the|␠the|␠the|␠the|␠the|3 1 1 1

 offplan ␠mostly␠the␠the · ␠most␠the␠the␠the · ␠the␠and␠the␠the

 swap ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠not␠of␠of, · ␠and␠and.. · ␠I␠and..

### E8902 ␠most␠a␠a,␠but␠We␠a␠a␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠most␠memorable,␠of|␠most|␠a|␠a|,|1 1 1 1
2|␠the␠year.␠We|␠but|␠We|␠a|␠a|1 1 1 1
3|␠had␠been␠to␠the|␠a|␠a|␠a|,|1 1 1 1

 offplan ␠most␠very␠a, · ␠but␠the., · ␠What..␠a

 swap ␠most␠a␠a, · ␠but␠We␠a␠a · ␠a␠a␠a,

 flip ␠most␠a␠a, · ␠but␠We␠a␠a · ␠a␠a␠a,

 cut ␠most,␠a, · ␠boring,␠a, · ␠miserable,␠a,

## 41 GUM_academic_census-22 

输入 Second, aggregate information provides only a high-level view of a field 

原生 ,␠and␠does␠not␠provide␠a␠complete␠picture␠of␠the␠field. 

原文 ,␠which␠can␠make␠it␠difficult␠to␠investigate␠causality␠[2

### A8901 ␠of␠The.␠and␠the..␠the..␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|␠of|␠The|.|␠and|4 3 4 3
2|␠provide␠a␠complete␠picture|␠the|.|.|␠the|3 4 4 3
3|␠of␠the␠field.|.|.|␠of|␠the|3 4 4 3

 offplan ␠of␠the.␠and · ␠the..␠and · ....

 swap .... · ␠Why..␠to · ␠be␠to.␠to

 cut .... · ␠The.␠of␠to · ␠the␠the␠the␠to

### A8902 ,␠The␠but␠the␠full␠information␠a␠the␠field␠is␠field␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|,|␠The|␠but|␠the|1 1 1 1
2|␠provide␠a␠complete␠picture|␠full|␠information|␠a|␠the|1 1 1 1
3|␠of␠the␠field.|␠field|␠is|␠field|␠the|1 1 1 1

 offplan ,␠TheThe␠the · ␠information␠datainformation␠of · ␠a␠the␠is␠the

 swap ,␠Thethe␠the · ␠information␠data␠a␠the · ␠field␠the␠The␠the

 cut ,,,, · ␠and,,, · ␠and,,,

### B8901 ,␠the,␠the,␠of,␠the,␠and,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|,|␠the|,|␠the|3 3 4 4
2|␠provide␠a␠complete␠picture|,|␠of|,|␠the|4 4 4 4
3|␠of␠the␠field.|,|␠and|,|␠the|4 3 4 4

 offplan ,␠the., · ␠can..␠has · ␠to␠information,␠the

 swap ,␠the,␠the · ,␠of,␠the · ,␠and,␠the

 flip ,␠the,␠the · ,␠of,␠the · ,␠and,␠the

 cut ,,.␠to · ,,os · ,,,s

### B8902 ,,,␠and,␠the,␠data,,,␠data 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|,|,|,|␠and|1 1 1 1
2|␠provide␠a␠complete␠picture|,|␠the|,|␠data|2 1 1 1
3|␠of␠the␠field.|,|,|,|␠data|2 1 1 1

 offplan ,␠the,␠but · ␠not␠does,␠does · ␠not␠the,␠But

 swap ,,,␠and · ,␠the,␠data · ,,,␠data

 flip ,,,␠and · ,␠the,␠data · ,,,␠data

 cut .,,␠of · ␠a,,␠of · ␠a␠of,␠of

### C8901 .␠its.␠and␠the␠of.␠and␠the␠the.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|.|␠its|.|␠and|2 1 2 2
2|␠provide␠a␠complete␠picture|␠the|␠of|.|␠and|2 1 2 2
3|␠of␠the␠field.|␠the|␠the|.|␠and|2 1 2 2

 offplan ␠of␠the.␠and · ␠the␠the.␠and · ␠the␠the␠the␠and

 swap .␠its.␠and · ␠the␠of.␠and · ␠the␠the.␠and

 flip ,␠the,␠and · ␠the␠of,␠the · .␠the,␠and

 cut .... · ␠What.,↵ · Answer,,,

### C8902 ’s␠which,’s␠activities␠structures’s,␠structures’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|’s|␠which|,|’s|1 1 1 1
2|␠provide␠a␠complete␠picture|␠activities|␠structure|s|’s|1 1 1 1
3|␠of␠the␠field.|,|␠structure|s|’s|1 1 1 1

 offplan ’s␠but,’s · ␠status␠a␠a’s · ␠level␠The,’s

 swap ’s␠which,’s · ␠activities␠structures’s · ,␠structures’s

 flip ’s␠which,’s · ␠activities␠structures’s · ,␠structures’s

 cut ,,s’s · ␠state,s’s · ␠behavior,s’s

### D8901 ,␠the␠the␠and␠the␠of␠the␠the␠and␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|,|␠the|␠the|␠and|1 1 1 1
2|␠provide␠a␠complete␠picture|␠the|␠of|␠the|␠the|1 1 1 1
3|␠of␠the␠field.|␠and|␠the|␠the|␠the|1 1 1 1

 offplan ,␠the␠and␠and · ␠the␠of␠and␠and · ␠the.␠the␠and

 swap ,␠the␠the␠and · ␠the␠of␠the␠the · ␠field␠the␠the␠the

 flip ,␠the␠the␠and · ␠the␠of␠the␠the · ␠and␠the␠the␠the

 cut ,,,, · ␠and␠the␠the␠of · ␠the,␠of␠of

### D8902 ␠of␠a␠the␠of␠a␠but␠the␠of␠a␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|␠of|␠a|␠the|␠of|3 1 1 1
2|␠provide␠a␠complete␠picture|␠a|␠but|␠the|␠of|3 1 1 1
3|␠of␠the␠field.|␠a|␠but|␠the|␠of|3 3 1 1

 offplan ␠of␠a␠The's · ␠data␠data.␠is · ␠not␠but,␠of

 swap ␠of␠a␠the␠of · ␠a␠but␠the␠of · ␠a␠but␠the␠of

 flip ␠of␠a␠the␠of · ␠a␠but␠the␠of · ␠a␠but␠the␠of

 cut ␠of␠the,␠also · ␠a.,␠of · ␠a...

### E8901 ,␠the␠the␠the␠information␠the␠the␠the␠field␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|,|␠the|␠the|␠the|3 3 3 3
2|␠provide␠a␠complete␠picture|␠information|␠the|␠the|␠the|3 3 3 3
3|␠of␠the␠field.|␠field|␠the|␠the|␠the|3 3 3 3

 offplan ,␠the.. · ␠and␠the.␠the · .␠the.␠the

 swap ,␠the␠the␠the · ␠information␠the␠the␠the · ␠field␠the␠the␠the

 flip ,␠the␠the␠the · ␠information␠the␠the␠the · ␠field␠the␠the␠the

 cut ,␠and␠of␠of · ␠a␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ’s␠a␠a,␠but␠a␠a,␠is␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠does␠not|’s|␠a|␠a|,|1 1 1 1
2|␠provide␠a␠complete␠picture|␠but|␠a|␠a|,|1 1 1 1
3|␠of␠the␠field.|␠is|␠a|␠a|␠a|1 1 1 1

 offplan ’s␠the., · ␠can␠the., · ␠can␠a␠a␠a

 swap ’s␠a␠a, · ␠but␠a␠a, · ␠is␠a␠a␠a

 flip ’s␠a␠a, · ␠but␠a␠a, · ␠is␠a␠a␠a

 cut ’s,␠a, · ␠and,␠a, · ␠and,␠a,

## 42 GUM_academic_census-17 

输入 But, this data set is only a single snapshot of an evolving and expanding system 

原生 .␠The␠data␠set␠is␠not␠static,␠but␠rather␠is␠a 

原文 ␠and␠hence␠offers␠few␠insights␠into␠the␠changing␠composition␠and␠diversity␠trends

### A8901 .␠and.␠and...␠the..␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠and|.|␠and|4 3 4 3
2|␠is␠not␠static,|.|.|.|␠the|3 4 4 4
3|␠but␠rather␠is␠a|.|.|␠of|␠the|3 4 4 3

 offplan .␠which.. · ␠is␠is.. · ␠is.?.

 swap .␠and.␠and · ...␠the · ..␠of␠the

 cut .␠b.. · ␠This␠c␠of␠to · ␠the␠c␠of␠to

### A8902 .␠The.␠the.␠of␠of␠the.␠The␠system␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠The|.|␠the|1 1 1 1
2|␠is␠not␠static,|.|␠of|␠of|␠the|1 1 1 1
3|␠but␠rather␠is␠a|.|␠The|␠system|␠the|1 1 1 1

 offplan .␠The.␠the · .␠a␠of␠of · .␠data.␠is

 swap .␠The.␠the · .␠of␠of␠the · .␠The.␠the

 cut .␠system,, · ␠and,,, · ␠and,,,

### B8901 .␠which.␠that..,␠the.␠that␠that␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠which|.|␠that|3 3 4 4
2|␠is␠not␠static,|.|.|,|␠the|4 3 4 4
3|␠but␠rather␠is␠a|.|␠that|␠that|␠that|4 3 4 4

 offplan .␠which., · ␠the,,␠has · ␠been␠been␠been␠been

 swap .␠which.␠that · ..,␠the · .␠that␠of␠that

 flip .␠which.␠that · ..,␠the · .␠that␠that␠that

 cut .␠that.␠that · .␠thato␠that · .␠thato␠that

### B8902 .␠the,␠system,␠a,␠it,,,␠system 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠the|,|␠system|2 1 1 1
2|␠is␠not␠static,|,|␠a|,|␠it|2 2 2 1
3|␠but␠rather␠is␠a|,|,|,|␠system|2 2 2 2

 offplan .␠The␠the␠but · ,␠the␠the␠data · ,␠the␠the␠will

 swap .␠the,␠system · ,␠a,␠data · ,,,␠system

 flip .␠the,␠system · ,␠a,␠it · ,,,␠system

 cut .,,␠of · ␠which,,␠of · ␠which,,␠of

### C8901 .␠and.␠and.␠system.␠and.␠the.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠and|.|␠and|2 2 1 2
2|␠is␠not␠static,|.|␠system|.|␠and|2 2 2 2
3|␠but␠rather␠is␠a|.|␠the|.|␠and|2 1 2 2

 offplan .␠The.␠The · ␠data␠is␠the␠and · ␠the␠system␠are␠and

 swap .␠and.␠and · ...␠and · .␠the.␠and

 flip .␠the.␠and · ␠the␠the.␠the · .␠the␠the␠and

 cut .... · ␠The... · .↵↵...

### C8902 .␠that..␠is␠thes's␠system␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠that|.|.|1 1 1 1
2|␠is␠not␠static,|␠is|␠the|s|'s|1 1 1 1
3|␠but␠rather␠is␠a|␠system|␠the|,|,|1 1 1 1

 offplan .␠which␠which. · ␠The␠the␠the␠is · ␠a␠a␠a␠data

 swap .␠that.. · ␠is␠thes's · ␠system␠the,,

 flip .␠that.. · ␠is␠thes's · ␠system␠the,,

 cut .,,’s · ␠data␠as␠is · ␠a,,,

### D8901 .␠the␠the␠and␠the␠system␠the␠the␠system␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠the|␠the|␠and|1 1 1 1
2|␠is␠not␠static,|␠the|␠system|␠the|␠the|1 1 1 1
3|␠but␠rather␠is␠a|␠system|␠the|␠the|␠the|1 1 1 1

 offplan .␠and␠and␠and · ␠and␠and␠and␠and · ␠and␠and␠and␠and

 swap .␠the␠the␠and · ␠the␠system␠the␠the · ␠system␠the␠the␠the

 flip .␠the␠the␠and · ␠the␠system␠the␠the · ␠system␠the␠the␠the

 cut .,., · ,,,␠de · ␠novo,,␠de

### D8902 ␠of␠the␠which␠of␠the␠but␠the␠of␠the␠The␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|␠of|␠the|␠which|␠of|1 1 1 1
2|␠is␠not␠static,|␠the|␠but|␠the|␠of|3 1 1 1
3|␠but␠rather␠is␠a|␠the|␠The|␠the|␠of|3 3 1 1

 offplan ␠of␠TheThis␠of · ␠the.␠The␠is · ␠a␠complex␠a␠of

 swap ␠of␠the␠which␠of · ␠the␠but␠the␠of · ␠the␠The␠the␠of

 flip ␠of␠the␠which␠of · ␠the␠but␠the␠of · ␠the␠The␠the␠of

 cut ␠of␠the,␠can · ␠be.,␠of · ␠the.,,

### E8901 .␠the␠the␠the␠data␠and␠the␠the␠the␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠the|␠the|␠the|3 3 3 3
2|␠is␠not␠static,|␠data|␠and|␠the|␠the|3 3 3 3
3|␠but␠rather␠is␠a|␠the|␠and|␠the|␠the|3 3 3 3

 offplan .␠the␠the. · ␠the␠the.␠the · .␠the␠of␠the

 swap .␠the␠the␠the · ␠data␠and␠the␠the · ␠the␠and␠the␠the

 flip .␠the␠the␠the · ␠data␠and␠the␠the · ␠the␠and␠the␠the

 cut .␠of␠of␠of · ␠of␠and␠of. · ␠of␠and␠of.

### E8902 .␠and␠a,␠and,␠a,␠and,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|.␠The␠data␠set|.|␠and|␠a|,|1 1 1 1
2|␠is␠not␠static,|␠and|,|␠a|,|1 1 1 1
3|␠but␠rather␠is␠a|␠and|,|␠a|,|1 1 1 1

 offplan .␠The., · ␠the␠a., · ␠the␠a.,

 swap .␠and␠a, · ␠and,␠a, · ␠and,␠a,

 flip .␠and␠a, · ␠and,␠a, · ␠and,␠a,

 cut ..␠a, · ␠b,␠a, · ␠b,␠a,

## 43 GUM_bio_padalecki-38 

输入 Their daughter, Odette Elliott Padalecki, was born on March 1 

原生 5,␠1949,␠in␠New␠York␠City 

原文 7,␠2017.␠[17]

### A8901 5␠,␠17␠in␠␠Paris␠␠in␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|5|␠|,|␠|4 3 4 3
2|949,|1|7|␠in|␠|3 3 4 3
3|␠in␠New␠York␠City|␠Paris|␠|␠in|␠in|3 3 4 3

 offplan 5␠,␠and · ␠was␠died␠is␠she · ␠at␠??

 swap 5␠.␠and · ␠died␠died␠was␠to · ␠be␠on␠on␠on

 cut ,␠␠␠in · ␠the␠␠of. · ␠␠␠of.

### A8902 8␠in␠she␠the␠␠she␠she␠the␠␠she␠she␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|8|␠in|␠she|␠the|3 1 1 1
2|949,|␠|␠she|␠she|␠the|1 1 1 1
3|␠in␠New␠York␠City|␠|␠she|␠she|␠the|3 1 1 1

 offplan 8␠in␠she9 · .␠she␠she␠France · ,␠she␠she␠France

 swap 8␠in␠she␠the · ␠␠she␠she␠the · ␠␠she␠she␠the

 cut ,␠to␠she, · ␠a␠was␠she, · ␠a␠was␠shee

### B8901 ,29␠to␠a␠daughter␠the␠daughter␠of␠child␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|,|2|9|␠to|4 4 4 4
2|949,|␠a|␠daughter|␠the|␠daughter|3 4 4 4
3|␠in␠New␠York␠City|␠of|␠child|␠of|␠of|4 4 4 4

 offplan ,␠9␠year · ␠a␠she.␠Elliott · ␠a␠the␠in␠the

 swap ,19␠to · ␠a␠of␠the␠the · ␠of␠of␠of␠daughter

 flip ,29␠to · ␠a␠daughter␠the␠daughter · ␠of␠birth␠of␠of

 cut ,␠o␠to · ␠a␠ando␠and · ␠aa␠the␠daughter

### B8902 1␠she,␠she␠was␠born,␠she␠was␠born,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|1|␠she|,|␠she|2 2 2 2
2|949,|␠was|␠born|,|␠she|2 2 2 1
3|␠in␠New␠York␠City|␠was|␠born|,|␠she|2 1 2 1

 offplan 511␠but · ␠died␠daughter␠was␠she · ␠was␠married1␠of

 swap 1␠she,␠she · ␠was␠born,␠she · ␠was␠born,␠she

 flip 1␠she,␠she · ␠was␠born,␠she · ␠was␠born,␠she

 cut ,,,␠of · ␠a␠York,␠County · ␠Cork,,␠County

### C8901 5,␠the␠and␠she␠the␠the␠and␠the␠the␠her␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|5|,|␠the|␠and|2 1 2 2
2|949,|␠she|␠the|␠the|␠and|2 1 1 2
3|␠in␠New␠York␠City|␠the|␠the|␠her|␠the|2 1 2 2

 offplan 5,␠␠ · 19␠the␠the · ␠␠the␠her␠the

 swap 51␠the␠and · ␠died␠died␠her␠her · ␠on␠on␠on␠on

 flip 5,1␠and · ␠died␠her1␠her · ␠on␠on1␠on

 cut 5␠the,. · ␠The␠of␠her. · ␠The...

### C8902 51,,␠␠a␠a,␠in␠a,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|5|1|,|,|1 1 1 1
2|949,|␠|␠a|␠a|,|1 1 1 1
3|␠in␠New␠York␠City|␠in|␠a|,|,|1 1 1 1

 offplan 41␠␠in · ␠the␠of,, · ␠France␠The␠France␠in

 swap 51,, · ␠␠a␠a, · ␠in␠a,,

 flip 51,␠in · ␠␠a,, · ␠and␠a␠a,

 cut 5,,, · ␠␠was,, · ␠,,,

### D8901 ,␠␠␠and␠died␠the␠the␠the␠the␠the␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|,|␠|␠|␠and|1 1 1 1
2|949,|␠died|␠the|␠the|␠the|1 1 1 1
3|␠in␠New␠York␠City|␠the|␠the|␠the|␠of|1 1 1 1

 offplan 5␠␠␠and · ␠died␠mother␠the␠and · ␠her␠on␠on␠

 swap ,␠␠␠and · ␠died␠␠the␠the · ␠␠␠␠of

 flip ,␠␠␠and · ␠died␠the␠the␠the · ␠the␠the␠the␠of

 cut ,,,, · ␠,,, · ␠in,,,

### D8902 5␠she␠in␠of␠the␠␠the␠of␠the␠she␠she␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|5|␠she|␠in|␠of|1 1 1 1
2|949,|␠the|␠|␠the|␠of|3 1 1 1
3|␠in␠New␠York␠City|␠the|␠she|␠she|␠of|3 1 1 1

 offplan 719␠was · ␠a␠She␠in␠of · ␠the␠France␠France␠of

 swap 7␠she␠in␠of · ␠the␠␠the␠of · ␠the␠she␠she␠of

 flip 5␠she␠in␠of · ␠the␠␠the␠of · ␠the␠she␠she␠of

 cut 7␠she␠she, · ␠was␠she␠was, · ␠was␠she,,

### E8901 ,␠the␠␠1␠the␠the␠the␠␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|,|␠the|␠|␠|3 1 1 1
2|949,|1|␠the|␠the|␠the|3 1 1 1
3|␠in␠New␠York␠City|␠|␠of|␠the|␠the|3 3 1 1

 offplan ,␠␠␠ · 11␠␠ · 1␠␠␠

 swap ,␠the␠␠ · 1␠the␠the␠the · ␠␠of␠the␠the

 flip ,␠the␠␠ · 1␠the␠the␠the · ␠␠of␠the␠the

 cut ,␠and11 · ␠she␠and,, · ␠are␠and,␠the

### E8902 91␠a,␠and␠the␠a␠a␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|5,␠1|9|1|␠a|,|1 1 1 1
2|949,|␠and|␠the|␠a|␠a|1 1 1 1
3|␠in␠New␠York␠City|␠a|␠a|␠a|,|1 1 1 1

 offplan 91., · ␠can1␠what␠what · ␠is␠the␠is␠is

 swap 91␠a, · ␠and␠the␠a␠a · ␠a␠a␠a,

 flip 91␠a, · ␠and␠the␠a␠a · ␠a␠a␠a,

 cut 9,␠a, · ␠in␠of␠a, · ␠in,␠a,

## 44 GUM_court_carpet-89 

输入 The college is a state-funded uh uh remodel, and on 

原生 ␠the␠uh␠uh␠uh␠uh␠uh␠uh␠uh␠uh␠uh␠uh␠uh 

原文 ␠state-funded␠remodels,␠we're␠required␠to␠pay␠prevailing␠wages

### A8901 ␠the␠it,␠the␠uh,,␠the␠uh,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠it|,|␠the|4 4 4 4
2|␠uh␠uh␠uh␠uh|␠uh|,|,|␠the|4 4 4 4
3|␠uh␠uh␠uh␠uh|␠uh|,|,|␠the|4 4 4 4

 offplan ␠the␠basis,, · ␠it␠have,␠the · ␠uh␠cost,␠the

 swap ␠the␠it,␠the · ␠uh,,␠the · ␠uh,,␠the

 cut ␠the,,, · ␠uh,,, · ␠uh,,,

### A8902 ␠the␠it,␠the␠it␠the␠uh␠the␠uh␠it␠uh␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠it|,|␠the|1 1 1 1
2|␠uh␠uh␠uh␠uh|␠it|␠the|␠uh|␠the|1 1 1 1
3|␠uh␠uh␠uh␠uh|␠uh|␠it|␠uh|␠the|1 1 1 1

 offplan ␠the␠it␠we␠the · ␠it␠the␠uh␠the · ␠uh␠the␠uh␠the

 swap ␠the␠it,␠the · ␠it␠it␠remodel␠the · ,,␠uh␠the

 cut ␠the,,, · ␠uh,,, · ␠uh,,,

### B8901 ␠the␠that␠the␠the␠the␠that␠that␠the␠uh␠that␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠that|␠the|␠the|4 4 4 4
2|␠uh␠uh␠uh␠uh|␠the|␠that|␠that|␠the|4 4 4 4
3|␠uh␠uh␠uh␠uh|␠uh|␠that|␠the|␠the|4 4 4 4

 offplan ␠the␠it,␠the · ␠uh,,␠college · ␠is␠the␠is␠uh

 swap ␠the␠it␠the␠the · ␠uh␠to␠that␠the · ␠uh␠that␠the␠the

 flip ␠the␠that␠the␠the · ␠the␠that␠that␠the · ␠uh␠to␠the␠the

 cut ␠the␠that␠the␠the · ␠the␠that␠the␠uh · ␠uh␠that␠the␠uh

### B8902 ␠the␠the,␠it's␠a,␠it's␠a␠it␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠the|,|␠it|2 2 2 1
2|␠uh␠uh␠uh␠uh|'s|␠a|,|␠it|2 1 2 1
3|␠uh␠uh␠uh␠uh|'s|␠a|␠it|␠it|2 2 2 2

 offplan ␠the␠on␠the␠uh · ␠uh␠of␠uh␠uh · ␠uh␠of␠uh␠uh

 swap ␠the␠the,␠it · 's␠a,␠it · 's␠a␠it␠it

 flip ␠the␠the,␠it · 's␠a,␠it · 's␠a␠it␠it

 cut ␠the,,␠University · ␠of,,␠University · ␠of␠of,␠University

### C8901 ␠the␠basis␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠basis|␠the|␠the|2 1 1 1
2|␠uh␠uh␠uh␠uh|␠the|␠the|␠the|␠the|2 1 2 2
3|␠uh␠uh␠uh␠uh|␠the|␠the|␠the|␠the|2 1 2 1

 offplan ␠the␠basis␠the␠and · ␠the␠of␠the␠the · ␠the␠the␠the␠the

 swap ␠the␠basis␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠basis␠the␠the · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠the␠the␠the, · ␠uh␠of,, · ␠uh␠of,,

### C8902 ␠the␠the,,␠uh␠thes's,␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠the|,|,|1 1 1 1
2|␠uh␠uh␠uh␠uh|␠uh|␠the|s|'s|1 1 1 1
3|␠uh␠uh␠uh␠uh|,|␠the|,|,|1 1 1 1

 offplan ␠the␠the␠a, · ␠uh␠the,␠uh · ␠uh␠the,,

 swap ␠the␠the,, · ␠uh␠thes's · ␠the␠the,,

 flip ␠the␠the,, · ␠uh␠thes's · ␠the␠the,,

 cut ␠the,s, · ␠uh,s, · ␠uh,s's

### D8901 ␠the␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠the|␠the|␠and|1 1 1 1
2|␠uh␠uh␠uh␠uh|␠the|␠the|␠the|␠the|1 1 1 1
3|␠uh␠uh␠uh␠uh|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠first␠the␠and · ␠uh␠the␠the␠the · ␠first␠the␠uh␠the

 swap ␠the␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠the␠the, · ␠uh␠the␠the␠of · ␠the␠the␠the,

### D8902 ␠the␠it␠the␠of␠the␠it␠of␠of␠the␠the␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠it|␠the|␠of|3 1 1 1
2|␠uh␠uh␠uh␠uh|␠the|␠it|␠of|␠of|3 1 1 1
3|␠uh␠uh␠uh␠uh|␠the|␠the|␠of|␠of|3 1 1 1

 offplan ␠the␠on␠we␠to · ␠have␠a␠uh␠of · ␠a␠uh␠a␠of

 swap ␠the␠it␠the␠of · ␠the␠it␠of␠of · ␠the␠the␠of␠of

 flip ␠the␠it␠the␠of · ␠the␠it␠of␠of · ␠the␠the␠of␠of

 cut ␠the,,, · ␠uh␠of,, · ␠uh␠of,,

### E8901 ␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|␠the|␠the|␠the|2 1 1 1
2|␠uh␠uh␠uh␠uh|␠the|␠the|␠the|␠the|2 1 1 1
3|␠uh␠uh␠uh␠uh|␠the|␠the|␠the|␠the|3 1 1 1

 offplan ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 swap ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠and,␠of · ␠the␠and,␠of · ␠the␠and,␠of

### E8902 ␠the,␠a,␠uh␠the␠a,␠uh␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠uh␠uh␠uh|␠the|,|␠a|,|1 1 1 1
2|␠uh␠uh␠uh␠uh|␠uh|␠the|␠a|,|1 1 1 1
3|␠uh␠uh␠uh␠uh|␠uh|␠the|␠a|,|1 1 1 1

 offplan ␠the,␠a, · ␠uh␠the␠a, · ␠uh␠the␠a,

 swap ␠the,␠a, · ␠uh␠the␠a, · ␠uh␠the␠a,

 flip ␠the,␠a, · ␠uh␠the␠a, · ␠uh␠the␠a,

 cut ␠the,␠a, · ␠uh,␠a, · ␠uh,␠a,

## 45 GUM_news_expo-20 

输入 After nearly half an hour, the team was deducted a point, 

原生 ␠and␠the␠team␠was␠eliminated␠from␠the␠competition.␠The␠team␠was 

原文 ␠leading␠to␠a␠sudden␠but␠temporary␠rush␠of␠success␠by␠the␠US

### A8901 ␠and␠the.,␠the␠the..␠The,.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|.|,|3 3 4 3
2|␠eliminated␠from␠the␠competition|␠the|␠the|.|.|3 4 4 4
3|.␠The␠team␠was|␠The|,|.|.|3 3 4 4

 offplan ␠and␠the␠for␠and · ␠for␠team␠of␠the · ␠game.␠was␠were

 swap ␠and␠the␠for, · ␠and␠the,, · ␠and␠the.␠the

 cut ␠and␠␠the, · ␠team␠␠was. · ␠deducted␠..

### A8902 ␠and␠the␠The␠the␠team␠The␠the␠the␠team␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠The|␠the|3 3 1 3
2|␠eliminated␠from␠the␠competition|␠team|␠The|␠the|␠the|3 3 3 1
3|.␠The␠team␠was|␠team|␠the|␠the|␠the|3 3 3 1

 offplan ␠and␠the␠The␠the · ␠team␠the␠was␠the · ␠␠The␠point␠the

 swap ␠and␠the␠The␠the · ␠team␠the␠the␠the · ␠team␠the␠the␠the

 cut ␠and↵↵,a · ␠point␠team,a · ␠point␠team␠team,

### B8901 ␠and␠the␠the␠the␠team␠that␠team␠team␠was␠the␠to␠team 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠the|␠the|3 3 4 4
2|␠eliminated␠from␠the␠competition|␠team|␠that|␠team|␠team|4 4 4 4
3|.␠The␠team␠was|␠was|␠the|␠to|␠team|4 4 4 4

 offplan ␠and␠the,␠said · ␠the␠the,␠the · ,␠the␠team␠team

 swap ␠and␠the␠the␠the · ␠team␠that␠team␠team · ␠was␠the␠to␠the

 flip ␠and␠the␠the␠the · ␠team␠that␠team␠team · ␠was␠to␠to␠team

 cut ␠and␠theo␠was · ␠awarded␠to␠the␠the · ␠team␠to␠the␠was

### B8902 ␠and␠the,␠the␠team␠the,␠the␠team␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|,|␠the|1 1 1 1
2|␠eliminated␠from␠the␠competition|␠team|␠the|,|␠the|2 1 1 1
3|.␠The␠team␠was|␠team|␠the|,|␠the|2 1 1 1

 offplan ␠and␠the,␠but · ␠they␠team)␠the · ␠team␠The␠point␠the

 swap ␠and␠the,␠the · ␠team␠the,␠the · ␠team␠the,␠the

 flip ␠and␠the,␠the · ␠team␠the,␠the · ␠team␠the,␠the

 cut ␠and␠the,␠and · ␠the,,, · ␠and,,␠of

### C8901 ␠and␠the␠the␠and␠the␠team␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠the|␠and|2 1 2 2
2|␠eliminated␠from␠the␠competition|␠the|␠team|␠the|␠and|2 1 2 2
3|.␠The␠team␠was|␠the|␠the|␠the|␠the|2 1 2 2

 offplan ␠and␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠and

 swap ␠the␠the␠the␠and · ␠the␠team␠the␠the · ␠team␠the␠the␠and

 flip ␠and␠the␠the␠and · ␠the␠team␠the␠and · ␠the␠the␠the␠the

 cut ␠anding␠the␠and · ing␠the,, · ␠the␠the␠the,

### C8902 ␠and␠the␠the␠was␠asked␠a␠a␠a␠question␠the␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠the|␠was|1 1 1 1
2|␠eliminated␠from␠the␠competition|␠asked|␠a|␠a|␠a|1 1 1 1
3|.␠The␠team␠was|␠question|␠the|␠to|␠to|1 1 1 1

 offplan ␠and␠the␠the␠said · ␠team␠the␠the␠was · ␠the␠the␠the␠the

 swap ␠and␠the␠the␠was · ␠asked␠a␠a␠a · ␠question␠the␠to␠to

 flip ␠and␠the␠the␠was · ␠asked␠a␠a␠a · ␠to␠the␠to␠to

 cut ␠andreds's · ␠res␠a, · ␠reds's

### D8901 ␠and␠the␠the␠the␠team␠the␠the␠the␠team␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠the|␠the|1 1 1 1
2|␠eliminated␠from␠the␠competition|␠team|␠the|␠the|␠the|1 1 1 1
3|.␠The␠team␠was|␠team|␠the|␠the|␠the|1 1 1 1

 offplan ␠and␠the␠the␠the · ␠team␠the␠the␠the · ␠team␠the␠the␠the

 swap ␠and␠the␠the␠the · ␠team␠the␠the␠the · ␠team␠the␠the␠the

 flip ␠and␠the␠the␠the · ␠team␠the␠the␠the · ␠team␠the␠the␠the

 cut ␠and␠the␠the, · ␠the,␠were, · ␠the,,,

### D8902 ␠and␠the␠the␠of␠the␠the␠the␠of␠the␠the␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠the|␠of|4 1 1 1
2|␠eliminated␠from␠the␠competition|␠the|␠the|␠the|␠of|1 1 1 1
3|.␠The␠team␠was|␠the|␠the|␠of|␠of|3 1 1 1

 offplan ␠and␠a␠which␠of · ␠the␠a␠was␠was · ␠the␠was␠the␠to

 swap ␠and␠the␠the␠of · ␠the␠the␠the␠of · ␠the␠the␠of␠of

 flip ␠and␠the␠the␠of · ␠the␠the␠the␠of · ␠the␠the␠of␠of

 cut ␠and␠the␠the␠was · ␠the␠was␠the␠was · ␠the␠the␠the.

### E8901 ␠and␠the␠the␠the␠team␠the␠the␠the␠team␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠the|␠the|␠the|1 3 3 3
2|␠eliminated␠from␠the␠competition|␠team|␠the|␠the|␠the|3 3 3 3
3|.␠The␠team␠was|␠team|␠the|␠the|␠the|3 3 3 3

 offplan ␠and␠the,␠the · ␠team␠the,␠the · ␠team␠the.␠the

 swap ␠and␠the␠the␠the · ␠team␠the␠the␠the · ␠team␠the␠the␠the

 flip ␠and␠the␠the␠the · ␠team␠the␠the␠the · ␠team␠the␠the␠the

 cut ␠and␠the,, · ␠the␠of␠of␠of · ␠of␠and..

### E8902 ␠and␠a␠a␠a␠team␠the␠a,␠and␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠team␠was|␠and|␠a|␠a|␠a|1 1 1 1
2|␠eliminated␠from␠the␠competition|␠team|␠the|␠a|,|1 1 1 1
3|.␠The␠team␠was|␠and|␠a|␠a|␠a|1 1 1 1

 offplan ␠and␠the␠a, · ␠which␠the␠a, · ␠was␠the␠a,

 swap ␠and␠a␠a␠a · ␠team␠the␠a, · ␠and␠a␠a␠a

 flip ␠and␠a␠a␠a · ␠team␠the␠a, · ␠and␠a␠a␠a

 cut ␠and␠the␠a, · ␠b,␠a, · ␠and,␠a,

## 46 GUM_fiction_error-22 

输入 He was surprised to discover that the small kitchen contained a central island 

原生 ,␠which␠was␠a(n)␠________␠to␠his␠taste.↵ 

原文 ,␠and␠had␠no␠space␠for␠the␠table␠in␠his␠memory␠at

### A8901 ␠and␠a␠that␠and␠a␠kitchen..␠A... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|␠and|␠a|␠that|␠and|4 3 4 3
2|(n)␠________|␠a|␠kitchen|.|.|4 4 4 4
3|␠to␠his␠taste.↵|␠A|.|.|.|3 4 4 4

 offplan ,␠which␠that␠the · ␠chef␠was␠was␠was · ␠using␠a␠to␠and

 swap ,␠he␠that␠the · ␠island␠to␠was␠to · ␠the␠to.␠size

 cut ,␠b., · ␠which␠the␠that␠to · ␠be␠the␠the␠to

### A8902 ,␠he␠that␠the␠island␠he␠he␠the␠kitchen␠was␠kitchen␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠he|␠that|␠the|3 1 1 1
2|(n)␠________|␠island|␠he|␠he|␠the|3 1 1 1
3|␠to␠his␠taste.↵|␠kitchen|␠was|␠kitchen|␠the|3 3 3 1

 offplan ,␠the.␠the · .␠ofhe␠was · ..␠surprised.

 swap ,␠he␠that␠the · ␠island␠he␠he␠the · ␠kitchen␠was␠kitchen␠the

 cut ,␠was␠he, · ␠that␠was,, · ␠that␠was␠he,

### B8901 ,␠the␠that␠his␠wife␠he␠was␠his␠wife␠that␠to␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠the|␠that|␠his|4 3 4 4
2|(n)␠________|␠wife|␠he|␠was|␠his|4 4 4 4
3|␠to␠his␠taste.↵|␠wife|␠that|␠to|␠his|4 4 4 4

 offplan ,␠the␠that␠had · ␠been␠______␠been␠been · ␠______␠the.↵␠kitchen

 swap ,␠the␠that␠his · ␠wife␠he␠was␠his · ␠wife␠to␠to␠his

 flip ,␠the␠that␠his · ␠wife␠he␠was␠his · ␠wife␠that␠to␠his

 cut ,，o␠that · ␠he␠too␠was · ␠not␠too␠that

### B8902 ,␠he,␠he,␠a,␠he,␠he,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠he|,|␠he|2 1 1 1
2|(n)␠________|,|␠a|,|␠he|2 1 1 1
3|␠to␠his␠taste.↵|,|␠he|,|␠he|2 1 1 1

 offplan ,____␠island␠but · ␠had␠been␠had␠He · ␠was____was____

 swap ,␠he,␠he · ,␠a,␠he · ,␠he,␠he

 flip ,␠he,␠he · ,␠a,␠he · ,␠he,␠he

 cut ,␠was,␠kitchen · .␠was,␠kitchen · ,␠was,␠was

### C8901 ,␠the␠the␠and␠the␠kitchen␠the␠his.␠thethe␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠the|␠the|␠and|2 2 1 1
2|(n)␠________|␠the|␠kitchen|␠the|␠his|2 1 1 2
3|␠to␠his␠taste.↵|.|␠the|the|␠and|3 1 1 1

 offplan ␠with␠the␠the␠and · ␠the␠kitchen␠the␠and · ␠the␠dining␠the␠and

 swap ␠with␠the␠the␠and · ␠the␠kitchen␠the␠and · ␠the␠the␠the␠and

 flip ,␠the␠the␠and · ␠the␠kitchen␠the␠his · .␠the␠the␠and

 cut ,␠of,. · ____ow,. · ____ow,,

### C8902 ,␠which,,␠in␠was,,␠and␠a,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠which|,|,|1 1 1 1
2|(n)␠________|␠in|␠was|,|,|1 1 1 1
3|␠to␠his␠taste.↵|␠and|␠a|,|,|1 1 1 1

 offplan ,␠which␠which␠the · ␠kitchen␠The␠a, · ␠and␠the␠a,

 swap ,␠which,, · ␠in␠was,, · ␠and␠a,,

 flip ,␠which,, · ␠in␠was,, · ␠and␠a,,

 cut ,,,, · ␠and,s, · ␠and␠wass,

### D8901 ,␠the␠which␠and␠the␠kitchen␠the␠the␠kitchen␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠the|␠which|␠and|1 1 1 1
2|(n)␠________|␠the|␠kitchen|␠the|␠the|1 1 1 1
3|␠to␠his␠taste.↵|␠kitchen|␠the|␠the|␠the|1 1 1 1

 offplan ,␠the␠and␠and · ␠the␠kitchen␠which␠and · ␠the␠were␠the␠and

 swap ,␠the␠which␠and · ␠the␠kitchen␠the␠the · ␠kitchen␠the␠the␠the

 flip ,␠the␠which␠and · ␠the␠kitchen␠the␠the · ␠kitchen␠the␠the␠the

 cut ,,,, · ␠and,␠the, · ,,,,

### D8902 ␠of␠he␠he␠of␠his␠but␠he␠of␠his␠but␠was␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|␠of|␠he|␠he|␠of|1 1 1 1
2|(n)␠________|␠his|␠but|␠he|␠of|3 1 1 1
3|␠to␠his␠taste.↵|␠his|␠but|␠was|␠of|3 1 1 1

 offplan ␠of␠aHe␠of · ␠which␠large␠which␠of · ␠which␠kitchen␠was␠was

 swap ␠of␠a␠he␠of · ␠his␠but␠he␠of · ␠his␠but␠was␠of

 flip ␠of␠a␠he␠of · ␠his␠but␠he␠of · ␠his␠but␠was␠of

 cut ␠of␠he␠he␠surprised · ␠very␠he␠was␠of · ␠the␠he␠he␠of

### E8901 ,␠the␠the␠the␠kitchen␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠the|␠the|␠the|3 1 1 1
2|(n)␠________|␠kitchen|␠the|␠the|␠the|3 1 1 1
3|␠to␠his␠taste.↵|␠the|␠the|␠the|␠the|3 3 1 1

 offplan ,␠the␠and␠that · ␠the␠the␠the␠the · ␠was␠walls␠were␠the

 swap ,␠the␠the␠the · ␠kitchen␠the␠the␠the · ␠the␠the␠the␠the

 flip ,␠the␠the␠the · ␠kitchen␠the␠the␠the · ␠the␠the␠the␠the

 cut ,␠and,, · ␠to␠and,, · ␠he␠and,,

### E8902 ␠that␠of␠a,␠b␠a␠a␠a␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|␠that|␠of|␠a|,|1 1 1 1
2|(n)␠________|␠b|␠a|␠a|␠a|1 1 1 1
3|␠to␠his␠taste.↵|␠a|␠a|␠a|,|1 1 1 1

 offplan ␠that␠a␠that, · ␠he␠a␠a, · ␠he␠the␠a␠a

 swap ␠that␠of␠a, · ␠b␠a␠a␠a · ␠a␠a␠a,

 flip ␠that␠of␠a, · ␠b␠a␠a␠a · ␠a␠a␠a,

 cut ␠that,␠a, · ␠which,␠a, · ␠was,␠a,

## 47 GUM_court_carpet-88 

输入 Most of the, uh, contractors here in town, that are 

原生 ␠in␠the␠real␠estate␠business,␠they're␠not␠very␠good␠at 

原文 ␠independents␠like␠Mitchell,␠don't␠know␠how␠to␠do␠prevailing␠wage

### A8901 ␠in,,,␠uh,,,␠uh,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠in|,|,|,|3 4 4 4
2|␠business,␠they're|␠uh|,|,|,|3 4 4 4
3|␠not␠very␠good␠at|␠uh|,|,|,|3 4 4 4

 offplan ␠in␠the,, · ␠uh,,, · ␠uh,,,

 swap ␠in␠the,␠and · ␠they,,␠the · ,,,,

 cut ,,,, · ␠uh,,, · ␠uh,,,

### A8902 ,␠they,␠the,␠are,,␠uh,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|,|␠they|,|␠the|1 1 3 1
2|␠business,␠they're|,|␠are|,|,|4 1 3 1
3|␠not␠very␠good␠at|␠uh|,|,|␠the|3 3 3 1

 offplan ,␠the,␠the · ,␠the,, · ␠the,,␠the

 swap ,␠they,␠the · ,␠are,, · ␠uh␠they,␠the

 cut ,,,, · ␠uh,,s · ,,,,

### B8901 ␠in␠that,␠contractors,␠that␠that␠contractors,␠they,␠contractors 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠in|␠that|,|␠contractors|3 3 4 4
2|␠business,␠they're|,|␠that|␠that|␠contractors|3 3 4 4
3|␠not␠very␠good␠at|,|␠they|,|␠contractors|4 3 4 4

 offplan ,,,␠contractors · ,␠they,␠who · ,,,␠they

 swap ␠in␠that,␠contractors · ,␠that␠that␠contractors · ,␠they,␠contractors

 flip ␠in␠that,␠contractors · ,␠that␠that␠contractors · ,␠they,␠contractors

 cut ␠in␠to␠thats · ,␠theyss · ,␠theyss

### B8902 ,,,␠they're,,␠they're␠they,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|,|,|,|␠they|2 1 1 1
2|␠business,␠they're|'re|,|,|␠they|2 1 1 1
3|␠not␠very␠good␠at|'re|␠they|,|␠they|2 1 1 1

 offplan ,,␠they␠contractors · ,␠they,␠they · ,␠to,␠they

 swap ,,,␠they · 're,,␠they · 're␠they,␠they

 flip ,,,␠they · 're,,␠they · 're␠they,␠they

 cut ,,,'s · ,,,'s · ,,,'s

### C8901 ␠in␠the␠their␠and␠the,␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠in|␠the|␠their|␠and|2 2 1 2
2|␠business,␠they're|␠the|,|␠the|␠and|2 1 2 1
3|␠not␠very␠good␠at|␠the|␠the|␠the|␠and|1 1 2 2

 offplan ␠in␠the␠the␠and · ␠uh,␠the␠and · ␠the␠the␠the␠and

 swap ␠in␠up␠the␠and · ␠they␠they␠the␠and · ␠the␠they␠the␠and

 flip ␠in␠the␠their␠and · ␠the␠of␠the␠and · ␠the␠the␠the␠and

 cut ␠in␠our,, · ␠uh,,, · ␠uh,,,

### C8902 ␠in␠the,,␠uh␠the,,␠uh␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠in|␠the|,|,|1 1 1 1
2|␠business,␠they're|␠uh|␠the|,|,|1 1 1 1
3|␠not␠very␠good␠at|␠uh|␠the|,|,|1 1 1 1

 offplan ␠in␠the,, · ␠uh␠the,, · ␠uh␠the,,

 swap ␠in␠the,, · ␠uh␠the,, · ␠uh␠the,,

 flip ␠in␠the,, · ␠uh␠the,, · ␠uh␠the,,

 cut ␠in,,␠members · ,,,, · ␠are,,,

### D8901 ␠in,␠the␠they,␠the␠the␠the,,␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠in|,|␠the|␠they|1 1 1 1
2|␠business,␠they're|,|␠the|␠the|␠the|1 1 1 1
3|␠not␠very␠good␠at|,|,|␠the|␠the|1 1 1 1

 offplan ␠in,␠they␠they · 're,␠they␠the · ,,␠they␠they

 swap ␠in,␠the␠they · ,␠the␠the␠the · ,,␠the␠the

 flip ␠in,␠the, · ,␠the␠the␠the · ,,␠the␠the

 cut ␠in,,, · ␠uh,,, · ␠uh,,,

### D8902 ␠in␠they␠they␠of␠the,,␠of␠the␠the,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠in|␠they|␠they|␠of|4 1 1 1
2|␠business,␠they're|␠the|,|,|␠of|3 1 1 1
3|␠not␠very␠good␠at|␠the|␠the|,|␠of|3 1 1 1

 offplan ␠in␠be,␠here · ␠in␠they␠they␠are · ␠in␠they,␠here

 swap ␠in␠to␠they␠of · ␠the,,␠of · ␠the␠the,␠of

 flip ␠in␠they␠they␠of · ␠the,,␠of · ␠the␠the,␠of

 cut ␠in␠they,␠are · ␠in␠they␠they␠are · ␠in␠they␠they␠are

### E8901 ,,␠the␠the,␠and␠the␠the,␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|,|,|␠the|␠the|2 3 1 1
2|␠business,␠they're|,|␠and|␠the|␠the|2 1 1 1
3|␠not␠very␠good␠at|,|␠the|␠the|␠the|2 1 1 1

 offplan ␠in␠in␠the␠the · ,␠the␠the␠the · ,,,,

 swap ,,␠the␠the · ,␠and␠the␠the · ,␠the␠the␠the

 flip ,,␠the␠the · ,␠of␠the␠the · ,,␠the␠the

 cut ,␠and,, · ␠and␠and,, · ␠and␠and,,

### E8902 ␠contractors,␠a,␠uh,␠a,␠uh,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠the␠real␠estate|␠contractors|,|␠a|,|1 1 1 1
2|␠business,␠they're|␠uh|,|␠a|,|1 1 1 1
3|␠not␠very␠good␠at|␠uh|,|␠a|,|1 1 1 1

 offplan ␠contractors,␠a, · ␠uh,␠a, · ␠uh,␠a,

 swap ␠contractors,␠a, · ␠uh,␠a, · ␠uh,␠a,

 flip ␠contractors,␠a, · ␠uh,␠a, · ␠uh,␠a,

 cut ␠contractors,␠a, · ␠uh,␠a, · ␠uh,␠a,

## 48 GUM_fiction_frankenstein-22 

输入 Chubby guy kind of hovers until I get the lights away from Cara and as soon as I put 

原生 ␠the␠lights␠back␠on,␠he␠starts␠to␠move.␠I'm 

原文 ␠them␠on␠the␠shelf␠he␠grabs␠them␠and␠starts␠straightening␠them

### A8901 ␠them␠in␠on␠the␠lights,␠is.␠I␠to␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠them|␠in|␠on|␠the|2 4 4 4
2|,␠he␠starts␠to|␠lights|,|␠is|.|2 4 4 4
3|␠move.␠I'm|␠I|␠to|␠is|.|3 4 4 4

 offplan ␠the␠in␠on␠the · ␠lights␠I,␠and · ␠I␠the,␠and

 swap ␠them␠in␠lights␠and · ␠I,␠the. · ␠I␠␠is␠to

 cut ␠the␠the␠the␠to · ␠I,␠away␠to · ␠the,␠away.

### A8902 ␠the␠the␠away␠the␠lights␠I␠lights␠it␠up␠the␠she␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠the|␠the|␠away|␠the|4 3 3 1
2|,␠he␠starts␠to|␠lights|␠I|␠lights|␠it|4 3 3 3
3|␠move.␠I'm|␠up|␠the|␠she|␠I|3 1 3 3

 offplan ␠the␠the␠lights␠the · ␠way␠I␠away␠I · ,␠I␠him␠I

 swap ␠the␠the␠away␠the · ␠lights␠I␠lights␠it · ␠the␠and␠she␠the

 cut ␠the␠I␠lights␠on · ,␠I␠lights, · ␠I␠I␠lightss

### B8901 ␠the␠out␠on␠lights,␠I␠to␠lights.␠I␠to␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠the|␠out|␠on|␠lights|3 3 4 3
2|,␠he␠starts␠to|,|␠I|␠to|␠lights|4 3 4 4
3|␠move.␠I'm|.|␠I|␠to|␠he|4 3 4 4

 offplan ␠the␠in␠in␠lights · ,␠and,␠got · ␠the␠the␠to␠out

 swap ␠the␠out␠on␠lights · ,␠I␠to␠lights · .␠I␠to␠he

 flip ␠the␠out␠on␠lights · ,␠I␠to␠lights · .␠I␠to␠he

 cut ␠the␠to␠the␠it · ,␠it␠the␠he · 's␠the␠the␠he

### B8902 ␠them␠lights,␠he's␠up,␠he's␠up,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠them|␠lights|,|␠he|2 2 1 1
2|,␠he␠starts␠to|'s|␠up|,|␠he|2 2 1 1
3|␠move.␠I'm|'s|␠up|,|␠he|2 2 1 1

 offplan ␠them␠lights␠lights␠I · ␠see␠right␠get␠I · ␠see␠right␠get␠I

 swap ␠them␠lights,␠he · 's␠up,␠he · 's␠up,␠he

 flip ␠them␠lights,␠he · 's␠up,␠he · 's␠up,␠he

 cut ␠them␠she,'s · ,␠she,␠she · ,␠she,'s

### C8901 ␠the␠on␠the␠my␠hands␠my␠I␠and␠I␠my␠the␠my 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠the|␠on|␠the|␠my|2 1 1 2
2|,␠he␠starts␠to|␠hands|␠my|␠I|␠and|3 1 1 1
3|␠move.␠I'm|␠I|␠my|␠the|␠my|2 3 2 1

 offplan ␠the␠down␠the␠on · ␠the␠and␠I␠and · ␠the␠and␠I␠and

 swap ␠the␠on␠the␠and · ␠I␠lights␠I␠and · ␠the␠my␠I␠and

 flip ␠the␠on␠the␠my · ␠hands␠my␠I␠my · ␠can␠my␠my␠my

 cut ␠the␠on␠the␠on · ,␠my␠the, · ␠I␠my,␠is

### C8902 ␠the␠lights␠lights␠lights␠lights␠the,,␠the␠thes, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠the|␠lights|␠lights|␠lights|4 1 1 1
2|,␠he␠starts␠to|␠lights|␠the|,|,|1 1 1 1
3|␠move.␠I'm|␠the|␠the|s|,|1 1 1 1

 offplan ␠the␠the␠on␠the · ␠the␠the␠it␠I · ␠can␠the␠it,

 swap ␠the␠lights␠lights␠lights · ␠lights␠the,, · ␠the␠thes,

 flip ␠the␠lights␠lights␠lights · ␠lights␠the,, · ␠the␠thes,

 cut ␠the,␠lights␠lights · ␠away␠ons, · ␠heers,

### D8901 ␠the␠lights␠the␠the␠right␠the␠the␠I␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠the|␠lights|␠the|␠the|1 1 1 1
2|,␠he␠starts␠to|␠right|␠the|␠the|␠I|3 1 1 1
3|␠move.␠I'm|␠the|␠the|␠the|␠the|4 1 1 1

 offplan ␠the␠on␠on␠and · ␠I,␠I␠and · ␠the␠guy␠I␠and

 swap ␠the␠lights␠the␠the · ␠right␠the␠the␠I · ␠the␠the␠the␠the

 flip ␠the␠lights␠the␠the · ␠right␠the␠the␠I · ␠the␠the␠the␠the

 cut ␠the␠the␠the␠up · ,,␠the, · ␠the,␠the,

### D8902 ␠them␠lights␠lights␠away␠from␠I␠I␠of␠course␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠them|␠lights|␠lights|␠away|4 4 4 1
2|,␠he␠starts␠to|␠from|␠I|␠I|␠of|4 4 4 1
3|␠move.␠I'm|␠course|␠I|␠I|␠of|4 4 3 1

 offplan ␠them␠lights␠lights␠back · ␠on␠IWhat␠of · ␠course␠I␠get␠can

 swap ␠them␠lights␠lights␠away · ␠from␠I␠I␠of · ␠course␠I␠I␠of

 flip ␠them␠lights␠lights␠away · ␠from␠I␠I␠of · ␠course␠I␠I␠of

 cut ␠the␠lights␠lights␠on · ␠I␠I␠he␠of · ␠the␠I␠I␠of

### E8901 ␠the␠the␠I␠the␠lights␠and␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠the|␠the|␠I|␠the|2 3 1 1
2|,␠he␠starts␠to|␠lights|␠and|␠the|␠the|2 3 1 1
3|␠move.␠I'm|␠the|␠the|␠the|␠the|2 3 1 1

 offplan ␠the␠lights␠lights␠on · ,,,␠I · ␠can␠the␠the␠the

 swap ␠the␠the␠I␠the · ␠lights␠and␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠the␠I␠the · ␠lights␠and␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠and,, · ␠and␠and,␠the · ␠and␠and,,

### E8902 ␠them␠on␠a,␠I,␠a␠a,␠and␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠lights␠back␠on|␠them|␠on|␠a|,|4 1 1 1
2|,␠he␠starts␠to|␠I|,|␠a|␠a|4 1 1 1
3|␠move.␠I'm|,|␠and|␠a|,|1 1 1 1

 offplan ␠them␠on␠on␠on · ␠the␠and␠I, · ␠I␠the␠I,

 swap ␠them␠on␠a, · ␠I,␠a␠a · ,␠and␠a,

 flip ␠them␠on␠a, · ␠I,␠a␠a · ,␠and␠a,

 cut ␠them␠the␠a, · ␠he␠the␠a, · ␠he,␠a,

## 49 GUM_court_carpet-40 

输入 Uh, I went to receive my check, of which, we had agreed 

原生 ␠to␠pay␠10%␠as␠a␠deposit.␠I␠was 

原文 ␠that␠he␠would␠deduct␠the␠amount␠of␠the␠hourly␠wage,␠that

### A8901 ␠to␠to.␠and␠I␠to.␠to␠the␠check.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠to|.|␠and|4 3 4 3
2|0%␠as␠a|␠I|␠to|.|␠to|4 4 4 4
3|␠deposit.␠I␠was|␠the|␠check|.|.|4 4 4 4

 offplan ␠to␠that.␠that · ␠I␠would␠would␠the · ␠check␠to.␠the

 swap ␠to␠to.␠the · ␠check␠to,␠the · ␠check,,␠the

 cut ␠to,,, · ␠and,,, · ␠and,,,

### A8902 ␠to␠be␠that␠the␠check␠I␠we␠the␠check␠to␠be␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠be|␠that|␠the|1 3 1 1
2|0%␠as␠a|␠check|␠I|␠we|␠the|3 1 1 1
3|␠deposit.␠I␠was|␠check|␠to|␠be|␠the|3 1 3 1

 offplan ␠to␠be␠payment␠the · ␠␠I␠amount␠the · ␠␠I␠amount␠the

 swap ␠to␠be␠make␠the · ␠check␠of␠of␠the · ␠other␠to␠make␠the

 cut ␠to,,, · ␠and,,, · ␠and,,,

### B8901 ␠to␠to␠to␠that,␠to,␠that,␠that␠to␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠to|␠to|␠that|3 3 4 4
2|0%␠as␠a|,|␠to|,|␠that|3 3 4 4
3|␠deposit.␠I␠was|,|␠that|␠to|␠that|4 3 4 4

 offplan ␠to␠I␠and␠had · ␠to␠to␠and␠been · ␠to␠and␠to␠and

 swap ␠to␠to␠to␠that · ,␠to,␠that · ,␠to␠to␠that

 flip ␠to␠to␠to␠that · ,␠to,␠that · ,␠to␠to␠that

 cut ␠to␠to␠that␠that · ,␠that␠the␠that · ,␠that␠that␠that

### B8902 ␠to␠I,␠we,␠it,␠we,␠I,␠we 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠I|,|␠we|2 1 1 1
2|0%␠as␠a|,|␠it|,|␠we|2 1 1 1
3|␠deposit.␠I␠was|,|␠I|,|␠we|2 1 2 1

 offplan ␠to␠I␠to␠but · ␠I␠be␠to␠but · ␠I␠did␠but␠but

 swap ␠to␠I,␠we · ,␠it,␠we · ,␠I,␠we

 flip ␠to␠I,␠we · ,␠it,␠we · ,␠I,␠we

 cut ␠to,,␠of · ␠which,,␠of · ␠which,,␠of

### C8901 ␠to␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠the|␠the|␠and|2 1 1 1
2|0%␠as␠a|␠the|␠the|␠the|␠and|2 1 2 2
3|␠deposit.␠I␠was|␠the|␠the|␠the|␠and|2 1 2 2

 offplan ␠to␠the␠that␠and · ␠the␠payment␠the␠and · ␠the␠amount␠the␠and

 swap ␠to␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠to␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 cut ␠to␠the,, · ␠but␠the., · ␠we␠of,,

### C8902 ␠to␠that␠to␠payment.␠the,␠We␠had␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠that|␠to|␠payment|1 1 1 1
2|0%␠as␠a|.|␠the|,|␠We|1 1 1 1
3|␠deposit.␠I␠was|␠had|␠a|␠a|,|1 1 1 1

 offplan ␠to␠a␠a␠We · ␠had␠a␠a, · ␠and␠a␠a,

 swap ␠to␠that␠to␠payment · .␠the,␠We · ␠had␠a␠a,

 flip ␠to␠that␠to␠payment · .␠the,␠We · ␠had␠a,,

 cut ␠to,,, · ␠and,,, · ␠and,,,

### D8901 ␠to␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠the|␠the|␠and|1 1 1 1
2|0%␠as␠a|␠the|␠the|␠the|␠and|1 1 1 1
3|␠deposit.␠I␠was|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠to␠be␠that␠and · ␠I,␠and␠and · ␠I␠that␠and␠and

 swap ␠to␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠to␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠to,␠the, · ␠the,,, · ␠the,,,

### D8902 ␠to␠but␠we␠of␠course␠but␠was␠of␠course␠but␠we␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠but|␠we|␠of|3 1 3 1
2|0%␠as␠a|␠course|␠but|␠was|␠of|3 1 1 1
3|␠deposit.␠I␠was|␠course|␠but|␠we|␠of|3 1 1 1

 offplan ␠to␠I␠to␠to · ␠pay␠I␠We␠of · ␠the␠I␠We,

 swap ␠to␠but␠we␠of · ␠course␠but␠was␠of · ␠course␠but␠we␠of

 flip ␠to␠but␠we␠of · ␠course␠but␠was␠of · ␠course␠but␠we␠of

 cut ␠to␠I,␠of · ␠which␠I,, · ␠and␠I,,

### E8901 ␠to␠the␠the␠the␠␠of␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|␠the|␠the|␠the|1 3 1 1
2|0%␠as␠a|␠|␠of|␠the|␠the|2 3 1 1
3|␠deposit.␠I␠was|␠|␠the|␠the|␠the|2 3 1 1

 offplan ␠toly.␠the · ,␠and,␠the · ,,,␠the

 swap ␠to␠the␠the␠the · ␠␠of␠the␠the · ␠␠the␠the␠the

 flip ␠to␠the␠the␠the · ␠␠of␠the␠the · ␠␠the␠the␠the

 cut ␠to␠and., · ␠and␠and,, · ␠and␠and,,

### E8902 ␠to,␠a,␠that,␠a,␠a,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠pay␠1|␠to|,|␠a|,|1 1 1 1
2|0%␠as␠a|␠that|,|␠a|,|1 1 1 1
3|␠deposit.␠I␠was|␠a|,|␠a|,|1 1 1 1

 offplan ␠to↵␠a, · ␠but␠be␠a, · ␠we␠be␠a,

 swap ␠to,␠a, · ␠that,␠a, · ␠a,␠a,

 flip ␠to,␠a, · ␠that,␠a, · ␠a,␠a,

 cut ␠to,␠a, · ␠that,␠a, · ␠a,␠a,

## 50 GUM_bio_padalecki-15 

输入 In 2000, he was cast as Dean Forester on the 

原生 ␠long-running␠soap␠opera␠"The␠Sopranos".␠He 

原文 ␠television␠series␠Gilmore␠Girls,␠a␠role␠he␠played␠until␠

### A8901 ␠television␠in,␠series␠of␠the.,␠can... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠in|,|␠series|3 4 4 4
2|␠"The␠Sop|␠of|␠the|.|,|4 1 4 4
3|ranos".␠He|␠can|.|.|.|3 4 4 4

 offplan ␠long␠of␠series␠he · ␠was␠was.. · ␠What...

 swap ␠television␠series,␠series · ,␠which., · ␠was,,,

 cut ␠television␠␠series␠series · ␠".,, · ␠and␠..

### A8902 ␠television␠The␠he␠the␠show␠of␠series␠the␠show␠The␠made␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠The|␠he|␠the|4 1 1 1
2|␠"The␠Sop|␠show|␠of|␠series|␠the|3 1 3 3
3|ranos".␠He|␠show|␠The|␠made|␠the|3 3 3 3

 offplan ␠television␠Theseries␠of · ␠"␠andand␠The · ␠series␠he␠his␠The

 swap ␠television␠The␠he␠the · ␠show␠and␠series␠the · ␠show␠in␠he␠the

 cut ␠television.,es · ␠was␠was␠hees · ␠in␠was␠hey

### B8901 ␠television␠television␠television␠television␠show␠series␠series␠television␠series␠series␠series␠television 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠television|␠television|␠television|3 4 4 4
2|␠"The␠Sop|␠show|␠series|␠series|␠television|4 4 4 4
3|ranos".␠He|␠series|␠series|␠series|␠television|4 4 4 4

 offplan ␠long␠television␠network␠television · ␠series␠the.␠television · ␠series.↵.␠show

 swap ␠television␠television␠television␠television · ␠show␠of␠series␠television · .␠that,␠television

 flip ␠television␠television␠television␠television · ␠show␠series␠series␠television · ␠series␠series␠series␠television

 cut ␠television␠tos␠show · ␠"␠theo␠he · ␠was␠the␠the␠he

### B8902 ␠television␠of␠series␠series,␠the,␠he␠was␠was,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠of|␠series|␠series|2 1 1 1
2|␠"The␠Sop|,|␠the|,|␠he|2 1 1 1
3|ranos".␠He|␠was|␠was|,|␠he|2 1 1 1

 offplan ␠long␠of␠series␠series · .␠The.␠The · .␠was,␠he

 swap ␠television␠of␠series␠series · ,␠the,␠he · ␠was␠was,␠he

 flip ␠television␠of␠series␠series · ,␠the,␠he · ␠was␠was,␠he

 cut ␠long,,␠series · ,␠and,␠of · ␠which,,␠film

### C8901 ␠television␠of␠the␠and␠the␠his␠his␠his␠and␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠of|␠the|␠and|3 1 1 1
2|␠"The␠Sop|␠the|␠his|␠his|␠his|2 1 1 2
3|ranos".␠He|␠and|␠the|␠the|␠and|2 1 2 2

 offplan ␠television␠sitcom␠series␠and · ␠in␠in␠he␠the · ␠film␠of␠the␠the

 swap ␠television␠of␠the␠and · ␠the␠of␠his␠his · .↵.↵␠The␠and

 flip ␠television␠of␠the␠and · ␠the␠his␠his␠his · ␠first␠the␠the␠and

 cut ␠TV␠series␠series␠series · ,,,, · .,,,.

### C8902 ␠television␠original,␠series,␠The,,␠and␠The,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠original|,|␠series|4 1 1 1
2|␠"The␠Sop|,|␠The|,|,|1 1 1 1
3|ranos".␠He|␠and|␠The|,|,|1 1 1 1

 offplan ␠television␠The␠series␠series · ,␠The,, · ␠was␠a,,

 swap ␠television␠original,␠series · ,␠The,, · ␠and␠The,,

 flip ␠television␠original,␠series · ,␠The,, · ␠and␠The,,

 cut ␠television,␠show, · ␠and,,, · ␠and,,,

### D8901 ␠television␠the␠television␠and␠the␠the␠the␠the␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠the|␠television|␠and|1 1 1 1
2|␠"The␠Sop|␠the|␠the|␠the|␠the|1 1 1 1
3|ranos".␠He|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ␠television␠of␠television␠and · ␠in␠in␠in␠and · ␠in␠the␠and␠and

 swap ␠television␠the␠television␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠and

 flip ␠television␠the␠television␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠and

 cut ␠television,␠series, · ␠and,,, · ␠and,,,

### D8902 ␠television␠,␠of␠which,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠|,|␠of|4 1 1 1
2|␠"The␠Sop|␠which|,|,|,|3 1 1 1
3|ranos".␠He|␠and|,|,|,|3 1 1 1

 offplan ␠television2␠series␠show · ␠"␠␠The, · ␠which␠he␠which␠was

 swap ␠television␠,␠of · ␠which,,, · ␠and,,,

 flip ␠television␠,␠of · ␠which,,, · ␠and,,,

 cut ␠television␠,, · ␠and␠he,, · ␠was␠was,,

### E8901 ␠␠and.␠the␠␠the␠the␠the␠␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠|␠and|.|␠the|3 3 3 2
2|␠"The␠Sop|␠|␠the|␠the|␠the|2 1 1 1
3|ranos".␠He|␠|␠and|␠the|␠the|3 3 1 1

 offplan ␠television␠sitcom␠television. · ␠He␠and␠the␠the · ␠␠and␠the␠the

 swap ␠␠and.␠the · ␠␠the␠the␠the · ␠␠and␠the␠the

 flip ␠␠and.␠the · ␠␠the␠the␠the · ␠␠and␠the␠the

 cut ␠␠and1, · ␠and␠and11 · ,␠and11

### E8902 ␠television␠of␠a,␠a␠a␠a␠a␠television␠of␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long-running␠soap␠opera|␠television|␠of|␠a|,|4 1 1 1
2|␠"The␠Sop|␠a|␠a|␠a|␠a|1 1 1 1
3|ranos".␠He|␠television|␠of|␠a|,|1 1 1 1

 offplan ␠television␠of␠show␠series · ,␠the., · ␠and␠the.,

 swap ␠television␠of␠a, · ␠a␠a␠a␠a · ␠television␠of␠a,

 flip ␠television␠of␠a, · ␠a␠a␠a␠a · ␠television␠of␠a,

 cut ␠television,␠of, · ␠and,␠a, · ␠of,␠a,

## 51 GUM_academic_census-35 

输入 The second provides an example of the type of research enabled by our system and uses the 2011 

原生 –2012␠data␠to␠show␠how␠the␠system␠can 

原文 ␠and␠2017␠censuses␠to␠investigate␠the

### A8901 ␠data␠as␠as␠the␠data␠to.␠data␠is␠to.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|␠data|␠as|␠as|␠the|3 4 4 3
2|2␠data␠to␠show|␠data|␠to|.|␠data|3 4 4 3
3|␠how␠the␠system␠can|␠is|␠to|.|␠and|4 4 4 4

 offplan –␠data␠as␠data · ␠source..␠to · ␠the␠the.␠and

 swap ␠data␠to␠as␠the · ␠basis␠to.␠to · ␠the␠to␠the␠the

 cut ␠data␠b␠as␠data · ␠to... · ␠What.␠of.

### A8902 -␠survey␠census␠Census␠␠to␠provide␠to␠a␠data␠provide␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|-|␠survey|␠census|␠Census|1 1 1 1
2|2␠data␠to␠show|␠|␠to|␠provide|␠to|1 1 1 1
3|␠how␠the␠system␠can|␠a|␠data|␠provide|␠the|1 1 1 1

 offplan -␠survey␠data1 · .␠The␠provide␠the · ␠␠example␠example2

 swap -␠survey␠census␠Census · .␠to␠provide␠the · ␠␠a␠data␠the

 cut -␠data␠데이터a · .␠to␠데이터a · .␠to,a

### B8901 --␠data␠data␠to␠to␠to␠data␠to␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|-|-|␠data|␠data|4 3 4 4
2|2␠data␠to␠show|␠to|␠to|␠to|␠data|3 4 4 4
3|␠how␠the␠system␠can|␠to|␠to|␠to|␠the|3 4 4 4

 offplan –␠data␠data␠census · ␠to␠.␠data · ␠to..␠data

 swap --␠to␠data · ␠to␠to.␠data · ␠to␠to␠to␠the

 flip --␠data␠survey · ␠to␠to␠to␠data · ␠to␠to␠to␠the

 cut --o␠data · ␠to␠to.␠to · .␠to␠to␠to

### B8902 -␠of␠dataset␠dataset.␠and,␠data.␠the,␠data 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|-|␠of|␠dataset|␠dataset|2 1 2 1
2|2␠data␠to␠show|.|␠and|,|␠data|1 1 1 1
3|␠how␠the␠system␠can|.|␠the|,|␠data|2 1 1 1

 offplan -␠data␠dataset␠dataset · .␠The␠to␠What · ␠is␠is␠is␠a

 swap -␠of␠dataset␠dataset · .␠and,␠data · ,␠the,␠data

 flip -␠of␠dataset␠dataset · .␠and,␠data · .␠the,␠data

 cut -1␠data␠of · .␠data,␠of · ␠,,␠of

### C8901 –␠to0␠the␠␠data␠the␠the␠␠the0␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|–|␠to|0|␠the|2 2 1 2
2|2␠data␠to␠show|␠|␠data|␠the|␠the|2 1 2 2
3|␠how␠the␠system␠can|␠|␠the|0|␠and|2 1 1 2

 offplan ␠Census␠data␠data␠to · ␠show␠the.␠and · ␠the␠the␠and␠and

 swap –␠to0␠the · ␠␠data0␠the · ␠00␠the

 flip –␠to0␠the · ␠␠data0␠the · ␠00␠the

 cut -␠of␠data␠to · ␠estimate␠the␠the. · ␠The␠of..

### C8902 ␠Census0␠data␠data␠to1␠to␠to1␠data␠a␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|␠Census|0|␠data|␠data|2 1 1 1
2|2␠data␠to␠show|␠to|1|␠to|␠to|1 1 1 1
3|␠how␠the␠system␠can|1|␠data|␠a|␠to|1 1 1 1

 offplan ␠Census2␠data␠survey · ␠to␠a␠to␠data · ␠to␠the␠to.

 swap ␠Census0␠data␠data · ␠to1␠to␠to · 1␠data␠a␠to

 flip ␠Census0␠data␠data · ␠to1␠to␠to · 1␠data␠a␠to

 cut ␠Census␠censuss␠data · ␠to␠tos␠data · ..s's

### D8901 –␠the␠data␠data␠from␠the␠from␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|–|␠the|␠data|␠data|1 1 1 1
2|2␠data␠to␠show|␠from|␠the|␠from|␠and|1 1 1 1
3|␠how␠the␠system␠can|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠Census␠data␠data2 · 00␠to␠data · ␠the␠the␠and␠and

 swap –␠the␠data␠data · ␠from␠the␠the␠and · ␠the␠the␠the␠the

 flip –␠the␠data␠data · ␠from␠the␠from␠and · ␠the␠the␠the␠the

 cut –,␠data␠data · ␠from,,, · ␠and,,,

### D8902 ␠data␠data␠data␠of␠the␠to␠to␠of␠the␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|␠data|␠data|␠data|␠of|3 1 1 1
2|2␠data␠to␠show|␠the|␠to|␠to|␠of|3 1 1 1
3|␠how␠the␠system␠can|␠the|␠to|␠to|␠of|3 1 1 1

 offplan ␠data␠data␠data␠data · ␠to␠be␠to␠data · ␠to␠The␠to␠data

 swap ␠data␠data␠data␠of · ␠the␠to␠from␠of · ␠the␠to␠to␠of

 flip ␠data␠data␠data␠of · ␠the␠to␠from␠of · ␠the␠to␠to␠of

 cut ␠data␠data.. · ␠The.., · ␠is...

### E8901 -␠census␠to␠the␠␠the␠␠the␠␠the␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|-|␠census|␠to|␠the|3 3 3 3
2|2␠data␠to␠show|␠|␠the|␠|␠the|3 3 3 1
3|␠how␠the␠system␠can|␠|␠the|␠|␠the|3 1 1 1

 offplan ␠data␠census␠data␠survey · ␠to␠to␠be␠to · ␠the␠the.␠the

 swap -␠census␠to␠the · ␠␠the␠␠the · ␠␠the␠␠the

 flip -␠census␠to␠the · ␠␠the␠␠the · ␠␠the␠␠the

 cut -␠and11 · -␠and11 · -␠and1␠of

### E8902 ␠Census␠of␠data␠data␠to,␠a,␠estimate,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|–201|␠Census|␠of|␠data|␠data|1 1 1 1
2|2␠data␠to␠show|␠to|,|␠a|,|1 1 1 1
3|␠how␠the␠system␠can|␠estimate|,|␠a|,|1 1 1 1

 offplan ␠Census␠data␠data␠data · ␠to␠the␠data␠to · ␠provide␠to␠a␠to

 swap ␠Census␠of␠data␠data · ␠to,␠a, · ␠estimate,␠a,

 flip ␠Census␠of␠data␠data · ␠to,␠a, · ␠estimate,␠a,

 cut ␠Census␠of␠data, · ␠which␠of␠a, · ␠census␠of␠a,

## 52 GUM_voyage_tulsa-54 

输入 Watch out for Place, Street, Avenue designation, e.g. 47 

原生 th␠Street,␠100th␠Avenue,␠1 

原文 th␠Place,␠47th␠Street,␠or␠Florence␠Place

### A8901 th,.,␠can␠..␠␠,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|th|,|.|,|3 3 1 3
2|100th|␠can|␠|.|.|3 3 4 3
3|␠Avenue,␠1|␠|␠|,|,|3 4 4 3

 offplan th0.␠Avenue · ,␠.␠ · ␠Street␠.␠

 swap th,., · ␠␠in.␠the · ␠..␠

 cut th,␠, · ␠,,, · ␠,,,

### A8902 0␠Avenue␠Avenue␠Avenue,␠in␠Avenue␠is␠a␠street␠Avenue␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|0|␠Avenue|␠Avenue|␠Avenue|3 1 1 1
2|100th|,|␠in|␠Avenue|␠is|1 1 1 1
3|␠Avenue,␠1|␠a|␠street|␠Avenue|␠the|1 1 1 1

 offplan 0␠Avenue␠Avenue␠Avenue · ,␠Street␠Street␠Avenue · ,␠designation␠designation␠Avenue

 swap 0␠Avenue␠Avenue␠Avenue · ,␠in␠Avenue␠the · ␠is0␠street␠the

 cut 0␠Street이o · ,.이e · ,␠is이,

### B8901 ␠Street␠Avenue␠Avenue␠Avenue␠Avenue1␠street␠Avenue␠Avenue1␠street␠Avenue 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|␠Street|␠Avenue|␠Avenue|␠Avenue|4 4 4 4
2|100th|␠Avenue|1|␠street|␠Avenue|4 3 4 4
3|␠Avenue,␠1|␠Avenue|1|␠street|␠Avenue|4 3 4 4

 offplan th6␠Street␠Avenue · ,␠and.␠Avenue · ,,,␠Avenue

 swap ␠Street␠Avenue␠Avenue␠Avenue · ␠Avenue1␠street␠Avenue · ␠Avenue1␠street␠Avenue

 flip ␠Street␠Avenue␠Avenue␠Avenue · ␠Avenue1␠street␠Avenue · ␠Avenue1␠street␠Avenue

 cut th路e␠Street · ,的e␠street · ,路e␠street

### B8902 00␠Avenue␠Avenue,␠and,␠Street,␠Avenue,␠Avenue 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|0|0|␠Avenue|␠Avenue|2 2 2 2
2|100th|,|␠and|,|␠Street|2 2 2 2
3|␠Avenue,␠1|,|␠Avenue|,|␠Avenue|2 2 2 2

 offplan th␠Avenue␠Avenue␠Avenue · ,␠The␠Avenue␠Avenue · ␠Avenue␠The␠Avenue␠Avenue

 swap 00␠Avenue␠Avenue · ,␠and,␠Street · ,␠Avenue,␠Avenue

 flip 00␠Avenue␠Avenue · ,␠and,␠Street · ,␠Avenue,␠Avenue

 cut th,,␠Street · ,,,␠Street · ,,,␠Street

### C8901 th0␠Avenue␠Avenue,␠Avenue0␠and␠Street␠Street0␠Street 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|th|0|␠Avenue|␠Avenue|1 1 1 1
2|100th|,|␠Avenue|0|␠and|2 1 1 2
3|␠Avenue,␠1|␠Street|␠Street|0|␠Street|2 1 1 2

 offplan th␠Avenue␠Avenue␠Avenue · ,␠Avenue␠Avenue␠and · ␠Avenue␠Street␠Avenue␠Avenue

 swap th000 · ,␠Avenue0␠and · ␠Street00␠Street

 flip th0␠Avenue0 · ,␠street0␠and · ␠Avenue␠street0␠Street

 cut ␠Streetew,, · ␠,,, · ␠,,,

### C8902 ␠Avenue␠Avenue␠Avenue␠Avenue↵↵␠be,,␠Avenue␠Avenue␠Avenue␠Avenue 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|␠Avenue|␠Avenue|␠Avenue|␠Avenue|1 1 1 1
2|100th|↵↵|␠be|,|,|1 1 1 1
3|␠Avenue,␠1|␠Avenue|␠Avenue|␠Avenue|␠Avenue|1 1 1 1

 offplan ␠Avenue␠Avenue␠Avenue␠Avenue · ␠Avenue␠Avenue␠, · ␠and␠the,,

 swap ␠Avenue␠Avenue␠Avenue␠Avenue · ↵↵␠be,, · ␠Avenue␠Avenue␠Avenue␠Avenue

 flip ␠Avenue␠Avenue␠Avenue␠Avenue · ↵↵␠be,, · ␠Avenue␠Avenue␠Avenue␠Avenue

 cut ␠Avenue,␠Street␠Street · ,,,, · ␠Avenue,,,

### D8901 ␠Avenue␠Avenue␠Avenue␠Avenue,␠␠Avenue␠and␠Avenue␠␠Avenue␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|␠Avenue|␠Avenue|␠Avenue|␠Avenue|1 1 1 1
2|100th|,|␠|␠Avenue|␠and|1 1 1 1
3|␠Avenue,␠1|␠Avenue|␠|␠Avenue|␠and|1 1 1 1

 offplan th5␠Avenue␠Avenue · ,␠2␠and · ␠,␠Avenue␠and

 swap ␠Avenue␠Avenue␠Avenue␠Avenue · ,␠␠Avenue␠ · ␠Avenue␠␠Avenue␠and

 flip ␠Avenue␠Avenue␠Avenue␠Avenue · ,␠␠Avenue␠and · ␠Avenue␠Avenue␠Avenue␠and

 cut th,,, · ␠Avenue,,, · ␠Street,,,

### D8902 ␠Avenue␠Avenue␠Avenue␠of␠the␠but␠Avenue␠of␠the␠but␠Avenue␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|␠Avenue|␠Avenue|␠Avenue|␠of|3 1 1 1
2|100th|␠the|␠but|␠Avenue|␠of|3 1 1 1
3|␠Avenue,␠1|␠the|␠but|␠Avenue|␠of|3 1 1 1

 offplan ␠Avenue␠Avenue␠Avenue␠Avenue · ␠Avenue␠but␠Street␠of · ␠the␠Street␠Avenue␠of

 swap ␠Avenue␠Avenue␠Avenue␠of · ␠the␠but␠Avenue␠of · ␠the␠but␠Avenue␠of

 flip ␠Avenue␠Avenue␠Avenue␠of · ␠the␠but␠Avenue␠of · ␠the␠but␠Avenue␠of

 cut ␠Avenue␠Street␠Street␠of · ␠the␠Avenue␠Street␠of · ␠the␠Street␠Street␠of

### E8901 0␠Avenue01,␠and␠␠40␠␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|0|␠Avenue|0|1|3 3 3 3
2|100th|,|␠and|␠|␠|3 3 3 3
3|␠Avenue,␠1|4|0|␠|␠the|3 3 3 3

 offplan th4␠Avenue␠Avenue · ,␠and.. · ␠␠street␠␠

 swap 0␠Avenue01 · ,␠and␠␠ · 40␠␠

 flip 0␠Avenue01 · ,␠and1␠ · 10␠␠the

 cut 0␠avenue␠1 · ,,,, · ␠and␠and,,

### E8902 ␠Avenue0␠a,␠1␠a,␠Avenue1␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|th␠Street,␠|␠Avenue|0|␠a|,|1 1 1 1
2|100th|␠|1|␠a|,|1 1 1 1
3|␠Avenue,␠1|␠Avenue|1|␠a|,|1 1 1 1

 offplan ␠Avenue0., · ␠Street␠., · ␠Avenue␠Avenue␠place,

 swap ␠Avenue0␠a, · ␠1␠a, · ␠Avenue1␠a,

 flip ␠Avenue0␠a, · ␠1␠a, · ␠Avenue1␠a,

 cut ␠Avenue,␠a, · ␠Avenue,␠a, · ␠Avenue,␠a,

## 53 GUM_letter_roomers-21 

输入 WELL, ONE of MY ROOMATES is BITCHING LIKE CRAZY 'CAUSE she's "TIRED," so I CA N'T GO ON MUCH LONGER 

原生 ␠THAN␠10␠MINUTES.␠I␠CAN'T␠EVEN␠THINK 

原文 ␠-␠WE␠'RE␠HAVING␠A␠PARTY␠IN␠HERE␠TOMOR

### A8901 ...␠I␠CAN␠to␠her␠to␠go␠to,. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|.|.|.|␠I|4 4 4 3
2|␠MINUTES.␠I|␠CAN|␠to|␠her|␠to|4 4 4 4
3|␠CAN'T␠EVEN␠THINK|␠go|␠to|,|.|4 4 4 4

 offplan ␠THAN..␠I · ␠CAN␠to␠her␠to · ␠go␠to..

 swap ␠THAN... · ␠I␠to.␠to · ....

 cut .... · ␠I␠␠is␠to · ␠go␠␠the␠to

### A8902 .␠to␠she␠I␠C␠she␠she␠she␠C␠she␠she␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|.|␠to|␠she|␠I|3 3 3 3
2|␠MINUTES.␠I|␠C|␠she|␠she|␠she|3 3 3 3
3|␠CAN'T␠EVEN␠THINK|␠C|␠she|␠she|␠I|3 3 3 3

 offplan .␠to␠she␠I · ␠C␠to␠she␠her · ,␠to␠she.

 swap .␠to␠she␠I · ␠C␠she␠she␠she · ␠C␠she␠she␠she

 cut .␠I␠she, · ␠"␠she␠she, · ␠she␠she␠she,

### B8901 .␠to␠to␠she's␠she␠to␠she␠to␠she␠to␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|.|␠to|␠to|␠she|3 4 4 4
2|␠MINUTES.␠I|'s|␠she|␠to|␠she|4 3 4 4
3|␠CAN'T␠EVEN␠THINK|␠to|␠she|␠to|␠she|4 3 4 4

 offplan .␠I.␠she · 's␠"␠a␠she · 's␠"␠is,"

 swap .␠to␠to␠she · 's␠she␠to␠she · ␠to␠she␠to␠she

 flip .␠to␠to␠she · 's␠she␠to␠she · ␠to␠she␠to␠she

 cut .␠she␠I␠she · 's␠she␠she␠she · ␠she␠she␠she␠she

### B8902 .␠she,␠she,␠been,␠she,␠she,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|.|␠she|,|␠she|2 2 2 2
2|␠MINUTES.␠I|,|␠been|,|␠she|2 2 2 2
3|␠CAN'T␠EVEN␠THINK|,|␠she|,|␠she|2 2 2 2

 offplan ..␠THE␠But · ␠I␠she␠she␠she · ␠she␠to's␠she

 swap .␠she,␠she · ,␠been,␠she · ,␠she,␠she

 flip .␠she,␠she · ,␠been,␠she · ,␠she,␠she

 cut .␠she,␠she · ,,,␠she · ,,,␠she

### C8901 ␠THAN..␠I␠CAN␠her␠her␠her.␠herI␠her 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|␠THAN|.|.|␠I|2 2 1 2
2|␠MINUTES.␠I|␠CAN|␠her|␠her|␠her|2 3 3 2
3|␠CAN'T␠EVEN␠THINK|.|␠her|I|␠her|3 1 1 1

 offplan ␠THAN.␠WITH␠AND · Y␠of␠she␠AND · ␠I␠her␠she␠she

 swap ␠THAN..␠I · ␠CAN␠mythe␠her · ,␠her␠her␠her

 flip ␠THAN..␠I · ␠CAN␠hermy␠her · ␠room␠her.␠her

 cut .... · ␠I... · ␠I...

### C8902 ...␠I␠C␠been␠a,␠I,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|.|.|.|␠I|3 1 1 1
2|␠MINUTES.␠I|␠C|␠been|␠a|,|1 1 1 1
3|␠CAN'T␠EVEN␠THINK|␠I|,|,|,|1 1 1 1

 offplan ...␠I · ␠CAN␠a␠a, · ␠but␠a,,

 swap .... · ␠I␠the,␠is · ␠a␠a␠a,

 flip ...␠I · ␠CAN␠been␠a, · ␠"␠for,,

 cut .resS. · ␠Ires,, · ␠Ires,,

### D8901 ␠THAN␠I␠I␠and␠I␠the␠the␠I␠I␠I␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|␠THAN|␠I|␠I|␠and|3 1 1 1
2|␠MINUTES.␠I|␠I|␠the|␠the|␠I|3 1 1 1
3|␠CAN'T␠EVEN␠THINK|␠I|␠I|␠the|␠and|3 1 1 1

 offplan ␠THAN... · ␠I␠what␠I␠I · ␠what␠to␠I␠and

 swap ␠THAN␠I␠I␠and · ␠I␠the␠the␠I · ␠I␠I␠the␠and

 flip ␠THAN␠I␠I␠and · ␠I␠the␠the␠I · ␠I␠I␠the␠and

 cut .,., · ␠I,,, · ,,,,

### D8902 ␠THAN␠I␠she␠of␠her␠she␠She␠of␠her␠she␠she␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|␠THAN|␠I|␠she|␠of|3 3 3 1
2|␠MINUTES.␠I|␠her|␠she|␠She|␠of|3 3 3 1
3|␠CAN'T␠EVEN␠THINK|␠her|␠she|␠she|␠of|3 3 3 1

 offplan ␠THAN␠IShe␠is · ␠"␠I␠I␠is · ␠a␠"␠she␠is

 swap ␠THAN␠I␠she␠of · ␠her␠she␠She␠of · ␠her␠she␠she␠of

 flip ␠THAN␠I␠she␠of · ␠her␠she␠She␠of · ␠her␠she␠she␠of

 cut .␠I␠she, · ␠"␠she␠she, · ␠she␠she␠she␠she

### E8901 .␠WITH.␠AND␠I␠she␠the␠the␠"␠she␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|.|␠WITH|.|␠AND|3 3 3 3
2|␠MINUTES.␠I|␠I|␠she|␠the|␠the|3 3 1 3
3|␠CAN'T␠EVEN␠THINK|␠"|␠she|␠the|␠the|3 3 3 3

 offplan .... · ␠I␠and,␠the · ,,,,

 swap .␠WITH.␠AND · ␠I␠she␠I␠the · ␠"␠she␠the␠the

 flip .␠WITH.␠AND · ␠I␠she␠the␠the · ␠"␠she␠the␠the

 cut .␠WITH.. · ␠THE... · ␠I␠of..

### E8902 ␠THAN␠I␠I,␠BUT␠I␠she␠she's␠a␠her, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠THAN␠10|␠THAN|␠I|␠I|,|3 1 1 1
2|␠MINUTES.␠I|␠BUT|␠I|␠she|␠she|4 1 1 1
3|␠CAN'T␠EVEN␠THINK|'s|␠a|␠her|,|1 1 1 1

 offplan ␠THAN␠I␠I␠I · ␠CAN␠I␠I␠I · ␠CAN␠I␠I␠I

 swap ␠THAN␠I␠I, · ␠BUT␠I␠she␠she · 's␠a␠she,

 flip ␠THAN␠I␠I, · ␠BUT␠I␠she␠she · 's␠a␠her,

 cut ␠THAN.␠A, · ␠B,␠A, · ␠B,␠A,

## 54 GUM_bio_padalecki-19 

输入 In 2004, he appeared in the Mary-Kate and Ashley Olsen comedy New York 

原生 ,␠which␠was␠a␠huge␠success.␠He␠also␠appeared␠in␠the 

原文 ␠Minute␠as␠Trey␠Lipton,␠a␠cute␠boy␠to␠whom

### A8901 ,,.,␠and␠,,␠which␠.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|,|.|,|4 4 4 4
2|␠huge␠success.␠He|␠and|␠|,|,|3 4 4 4
3|␠also␠appeared␠in␠the|␠which|␠|.|.|4 4 4 4

 offplan ,,.␠and · ␠in␠in.␠in · ␠He␠.␠and

 swap ,,,␠and · ␠in␠in.. · ␠He␠..

 cut ,␠␠and, · ␠in␠␠, · ␠he␠,,

### A8902 ␠City␠and␠make␠he␠was␠in␠make␠the␠movie␠a␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|␠City|␠and|␠make|␠he|4 1 3 1
2|␠huge␠success.␠He|␠was|␠in|␠make|␠the|3 1 3 1
3|␠also␠appeared␠in␠the|␠movie|␠a|␠make|␠the|4 1 1 1

 offplan ␠City␠and␠make␠he · ␠was␠in␠his␠the · ␠␠a␠film␠of

 swap ␠City␠and␠make␠the · ␠first␠in␠make␠the · ␠first␠in␠make␠the

 cut ␠City␠and␠madees · ␠a␠in␠hes · .␠inhes

### B8901 ,，,␠Olsen␠andthe␠the␠Olsen␠family␠film␠the␠actress 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|，|,|␠Olsen|1 3 4 4
2|␠huge␠success.␠He|␠and|the|␠the|␠Olsen|4 3 4 4
3|␠also␠appeared␠in␠the|␠family|␠film|␠the|␠actress|3 3 4 4

 offplan ,␠he,␠Olsen · ,␠and,␠Olsen · ,␠he␠the␠Olsen

 swap ,，,␠Olsen · ␠andthe␠the␠Olsen · ␠family␠film␠the␠actress

 flip ,，,␠Olsen · ␠andthe␠the␠Olsen · ␠family␠film␠the␠actress

 cut ,␠too␠that · ␠he␠heo␠he · ␠was␠too␠he

### B8902 ,␠he,␠he,␠the,␠he,␠he,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠he|,|␠he|2 1 1 1
2|␠huge␠success.␠He|,|␠the|,|␠he|2 1 1 1
3|␠also␠appeared␠in␠the|,|␠he|,|␠he|2 1 1 1

 offplan ,␠and,␠but · ␠he␠been,␠he · ␠has␠been␠been␠been

 swap ,␠he,␠he · ,␠the,␠he · ,␠he,␠he

 flip ,␠he,␠he · ,␠the,␠he · ,␠he,␠he

 cut ␠City␠and,, · ␠in,,, · ␠and␠was,,

### C8901 ,,0␠and␠in␠his2␠his␠first␠film␠the2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|,|0|␠and|2 1 1 2
2|␠huge␠success.␠He|␠in|␠his|2|␠his|2 1 1 2
3|␠also␠appeared␠in␠the|␠first|␠film|␠the|2|1 1 2 1

 offplan ␠City␠and␠their␠and · ␠the␠film␠were␠The · ␠New␠The␠the␠The

 swap ,,0␠and · ␠in␠his␠his␠his · ␠first␠film␠the2

 flip ,,0␠and · ␠in␠his␠his␠his · ␠␠film22

 cut ,,,, · ␠and,,, · ␠and,␠his,

### C8902 ,␠a,,␠and␠a,,␠and␠a,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠a|,|,|1 1 1 1
2|␠huge␠success.␠He|␠and|␠a|,|,|1 1 1 1
3|␠also␠appeared␠in␠the|␠and|␠a|,|,|1 1 1 1

 offplan ,␠a., · ␠and␠a,, · ␠and␠a␠the,

 swap ,␠a,, · ␠and␠a,, · ␠and␠a,,

 flip ,␠a,, · ␠and␠a,, · ␠and␠a,,

 cut ,,,, · ␠and␠was,, · ␠a,,,

### D8901 ,␠and␠and␠and␠and␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠and|␠and|␠and|1 1 1 1
2|␠huge␠success.␠He|␠and|␠the|␠the|␠the|1 1 1 1
3|␠also␠appeared␠in␠the|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ,,␠and␠and · ␠in␠the␠the␠he · ␠was␠film␠film␠the

 swap ,␠and␠and␠and · ␠and␠the␠the␠the · ␠the␠the␠the␠the

 flip ,␠and␠and␠and · ␠and␠the␠the␠the · ␠the␠the␠the␠the

 cut ,,,, · ␠and,,, · ␠and,,,

### D8902 ,,,␠of␠which,,,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|,|,|␠of|4 1 1 1
2|␠huge␠success.␠He|␠which|,|,|,|3 1 1 1
3|␠also␠appeared␠in␠the|␠and|,|,|,|4 1 1 1

 offplan ␠City␠he␠he␠was · ␠a␠a␠a␠of · ␠a␠but␠a␠in

 swap ,,,␠of · ␠which,,, · ␠and,,,

 flip ,,,␠of · ␠which,,, · ␠and,,,

 cut ␠City␠he,␠was · ␠a,,, · ␠and,,,

### E8901 ,␠and␠␠the␠␠the␠␠the␠␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|,|␠and|␠|␠the|2 3 1 1
2|␠huge␠success.␠He|␠|␠the|␠|␠the|2 1 2 2
3|␠also␠appeared␠in␠the|␠|␠the|␠|␠|3 1 1 1

 offplan ,␠and␠and␠the · ␠following␠film.␠the · ␠␠film.␠

 swap ,␠and␠␠the · ␠␠the␠␠the · ␠␠the␠␠

 flip ,␠and␠␠the · ␠␠the␠␠the · ␠␠the␠␠

 cut ,␠and.. · ␠␠and␠. · ␠in␠and..

### E8902 ␠City,␠a,␠which,␠a,␠was,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠was␠a|␠City|,|␠a|,|1 1 1 1
2|␠huge␠success.␠He|␠which|,|␠a|,|1 1 1 1
3|␠also␠appeared␠in␠the|␠was|,|␠a|,|1 1 1 1

 offplan ␠City,␠with, · ␠according␠a,, · ␠he,.,

 swap ␠City,␠a, · ␠which,␠a, · ␠was,␠a,

 flip ␠City,␠a, · ␠which,␠a, · ␠was,␠a,

 cut ␠City,␠a, · ␠which,␠a, · ␠was,␠a,

## 55 GUM_fiction_frankenstein-30 

输入 I take her to the food court and buy her an M&M cookie and buy myself a Mountain Dew and 

原生 ␠a␠soda.␠She␠gets␠a␠10%␠discount␠on 

原文 ␠then␠while␠she’s␠eating␠her␠cookie,␠I␠pull␠the␠deck

### A8901 ␠a␠..␠How...␠What.↵↵.↵↵. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠|.|.|2 4 4 3
2|␠gets␠a␠1|␠How|.|.|.|3 4 4 3
3|0%␠discount␠on|␠What|.↵↵|.↵↵|.|3 4 4 3

 offplan ␠a␠.. · ␠.↵␠the.↵↵. · ␠I,␠her.

 swap ␠a␠.. · ␠How... · ?↵.?␠to

 cut ␠a.␠a. · ␠What␠b␠of. · ␠a␠b␠is.

### A8902 ␠a␠soda␠she␠a␠water␠to␠she␠I.␠she␠she␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠soda|␠she|␠a|4 1 1 1
2|␠gets␠a␠1|␠water|␠to|␠she|␠I|4 1 1 1
3|0%␠discount␠on|.|␠she|␠she|␠I|3 1 1 3

 offplan ␠a␠␠she␠drink · .␠I␠She␠The · ␠answer␠a␠she␠of

 swap ␠a␠␠she␠a · ␠␠I␠she␠drink · ␠the␠she␠she␠the

 cut ␠a␠also␠shea · .␠and␠shey · ␠she␠she␠shey

### B8901 ␠a␠candy␠to␠candy.␠what␠I␠candy␠is␠to␠to␠candy 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠candy|␠to|␠candy|3 3 4 4
2|␠gets␠a␠1|.|␠what|␠I|␠candy|3 3 3 4
3|0%␠discount␠on|␠is|␠to|␠to|␠candy|4 4 4 4

 offplan ␠a␠candy.␠soda · .␠What␠What␠bought · ␠what␠what␠How␠soda

 swap ␠a␠candy␠to␠candy · .␠I␠I␠candy · ␠is␠she␠what␠candy

 flip ␠a␠candy␠to␠candy · .␠what␠I␠candy · ␠is␠she␠to␠candy

 cut ␠a␠to␠the␠cookie · .␠to␠the␠she · 's␠sheo␠she

### B8902 ␠a␠chocolate,␠a␠total␠she.␠she.␠cookie,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠chocolate|,|␠a|2 2 2 1
2|␠gets␠a␠1|␠total|␠she|.|␠she|2 2 2 1
3|0%␠discount␠on|.|␠cookie|,|␠she|2 1 2 1

 offplan ␠a␠soda␠soda␠But · ␠I␠cookie␠is␠a · ␠chocolate01␠cookie

 swap ␠a␠chocolate,␠a · ␠total␠she.␠she · .␠a,␠she

 flip ␠a␠chocolate,␠a · ␠total␠she.␠she · .␠a,␠she

 cut ␠a␠she,␠coffee · .␠she.␠coffee · ␠and␠she,␠she

### C8901 ␠a␠soda␠a␠I␠then␠the␠I␠then␠I␠my␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠soda|␠a|␠I|2 3 2 2
2|␠gets␠a␠1|␠then|␠the|␠I|␠then|3 1 2 1
3|0%␠discount␠on|␠I|␠my|␠I|␠I|2 3 2 2

 offplan ␠a␠soda␠a␠I · ␠take␠spend␠the␠I · ␠take␠I␠I␠and

 swap ␠a␠soda␠a␠I · ␠take␠the␠I␠then · ␠buy␠my␠the␠I

 flip ␠a␠soda␠a␠I · ␠then␠the␠I␠then · ␠the␠my␠I␠I

 cut ␠au.. · ␠How␠later.. · ␠she...

### C8902 ␠a␠soda.␠a.␠The..␠b␠what␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠soda|.|␠a|4 1 1 1
2|␠gets␠a␠1|.|␠The|.|.|1 1 1 1
3|0%␠discount␠on|␠b|␠what|␠a|,|1 1 1 1

 offplan ␠a␠few.␠a · .␠I␠. · ␠b␠␠b.

 swap ␠a␠soda.␠a · .␠The.. · ␠b␠what␠a,

 flip ␠a␠soda.␠a · .␠The.. · ␠b␠what␠a,

 cut ␠a.s. · ␠.s, · ␠I␠iss,

### D8901 ␠a␠candy␠a␠I␠then.␠I␠I␠take␠the␠I␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠candy|␠a|␠I|1 1 1 1
2|␠gets␠a␠1|␠then|.|␠I|␠I|3 1 1 1
3|0%␠discount␠on|␠take|␠the|␠I|␠and|1 1 1 1

 offplan ␠a␠soda␠soda2 · ..␠I␠to · ␠the␠I␠what␠and

 swap ␠a␠a␠I␠I · 'm␠a␠I␠I · 'm␠a␠I␠and

 flip ␠a␠candy␠a␠I · ␠take␠the␠I␠I · ␠I␠I␠I␠I

 cut ␠a... · ␠␠the.␠de · ...␠de

### D8902 ␠a␠I␠she␠of␠a␠I␠she␠of␠a␠I␠she␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠I|␠she|␠of|4 1 4 1
2|␠gets␠a␠1|␠a|␠I|␠she|␠of|4 4 3 1
3|0%␠discount␠on|␠a|␠I|␠she|␠of|3 4 3 1

 offplan ␠a␠soda␠What␠What · ␠is␠a␠what?↵↵ · The↵↵↵↵␠of

 swap ␠a␠I␠She␠of · ␠the␠I␠she␠of · ␠the␠I␠she␠of

 flip ␠a␠I␠she␠of · ␠a␠I␠she␠of · ␠a␠I␠she␠of

 cut ␠a␠I␠she␠buy · ␠a␠I␠she␠she · ␠I␠I␠she␠she

### E8901 ␠a␠a␠␠I␠have␠and␠␠the␠M␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠a|␠|␠I|2 3 1 1
2|␠gets␠a␠1|␠have|␠and|␠|␠the|3 3 1 1
3|0%␠discount␠on|␠M|␠and|␠the|␠the|2 3 1 1

 offplan ␠a␠soda.␠I · ␠then␠my␠the␠the · ␠store␠and.␠a

 swap ␠a␠a␠␠I · ␠have␠and␠␠the · ␠M␠and␠the␠the

 flip ␠a␠a␠␠I · ␠have␠and␠␠the · ␠M␠and␠the␠the

 cut ␠a␠and.. · ␠␠and.. · ␠␠and..

### E8902 ␠a␠a␠a␠a␠soda␠a␠a␠a␠soda␠A␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠soda.␠She|␠a|␠a|␠a|␠a|4 1 1 1
2|␠gets␠a␠1|␠soda|␠a|␠a|␠a|1 1 1 1
3|0%␠discount␠on|␠soda|␠A|␠a|␠a|1 1 1 1

 offplan ␠a␠␠a␠a · ␠soda␠I␠I. · ␠She␠she␠she␠I

 swap ␠a␠a␠a␠a · ␠soda␠a␠a␠a · ␠soda␠A␠a␠a

 flip ␠a␠a␠a␠a · ␠soda␠a␠a␠a · ␠soda␠A␠a␠a

 cut ␠a␠a␠a␠a · ␠soda.␠a␠a · ␠soda␠a␠a␠a

## 56 GUM_bio_padalecki-36 

输入 Their son, Thomas Colton Padalecki, was born 

原生 ␠in␠1940␠in␠the␠village␠of␠St. 

原文 ␠on␠March␠19,␠2012.

### A8901 ␠in␠␠in␠in␠the␠..␠-.␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠|␠in|␠in|3 3 4 3
2|40␠in␠the|␠the|␠|.|.|3 3 4 3
3|␠village␠of␠St.|␠-|.|␠is|.|3 4 4 3

 offplan ␠in␠␠in␠and · ␠died␠died␠was␠the · ␠␠in␠of␠the

 swap ␠in␠␠in␠in · ␠the␠.␠and · ␠...

 cut ␠in␠␠in␠in · ␠the␠c.. · ␠He␠c␠is.

### A8902 ␠in␠September␠in␠in␠the␠the␠but␠the␠but␠of␠but␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠September|␠in|␠in|3 3 1 1
2|40␠in␠the|␠the|␠the|␠but|␠the|4 3 1 1
3|␠village␠of␠St.|␠but|␠of|␠but|␠the|3 3 1 1

 offplan ␠in␠September1, · ␠␠The␠but␠the · ␠family␠Pad␠of␠of

 swap ␠in␠in␠in␠in · ␠␠and␠but␠the · ␠family␠died␠died␠the

 cut ␠in␠was␠in, · ␠␠was.↵, · ␠and␠wasson,

### B8901 ␠in␠the␠in␠in␠␠Poland␠the␠Poland␠of␠Poland␠of␠Poland 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠the|␠in|␠in|4 4 4 4
2|40␠in␠the|␠|␠Poland|␠the|␠Poland|4 4 4 4
3|␠village␠of␠St.|␠of|␠Poland|␠of|␠Poland|4 4 4 4

 offplan ␠in␠␠in␠on · ␠the␠town␠the␠County · ␠of␠the␠of␠in

 swap ␠in␠the␠in␠in · ␠␠Poland␠the␠Poland · ␠of␠Poland␠the␠Poland

 flip ␠in␠the␠in␠in · ␠␠Poland␠the␠Poland · ␠of␠Poland␠of␠Poland

 cut ␠in␠too␠Thomas · ,␠too␠to · ms␠to␠the␠his

### B8902 ␠in7,␠in␠␠the,␠a,␠of,␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|7|,|␠in|2 2 2 2
2|40␠in␠the|␠|␠the|,|␠a|2 2 2 2
3|␠village␠of␠St.|,|␠of|,|␠a|2 2 2 2

 offplan ␠on␠the␠␠on · ␠the0␠the␠but · ␠died␠the␠was␠But

 swap ␠in0,␠in · ␠␠the,␠a · ,␠of,␠a

 flip ␠in7,␠in · ␠␠the,␠a · ,␠of,␠a

 cut ␠in␠was,␠County · ␠Durham␠York,␠County · ␠Durham␠York,␠County

### C8901 ␠in11␠and␠died␠the␠the␠his␠␠year␠the␠in 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|1|1|␠and|2 1 1 2
2|40␠in␠the|␠died|␠the|␠the|␠his|2 1 2 2
3|␠village␠of␠St.|␠|␠year|␠the|␠in|3 1 1 1

 offplan ␠on␠the␠the␠in · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 swap ␠in␠the1␠and · ␠died␠his␠his␠his · ␠␠in␠in␠in

 flip ␠in11␠and · ␠died␠his␠his␠his · ␠in␠year2␠in

 cut ␠in␠of␠in. · ␠Theow.↵.↵ · A.↵↵

### C8902 ␠in␠in␠in,␠and␠a,,␠and␠died,␠was 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠in|␠in|,|1 1 1 1
2|40␠in␠the|␠and|␠a|,|,|1 1 1 1
3|␠village␠of␠St.|␠and|␠died|,|␠was|1 1 1 1

 offplan ␠in␠in␠in␠in · ␠␠the␠the␠in · ␠the␠the␠the␠in

 swap ␠in␠in␠in, · ␠and␠a,, · ␠and␠died,␠was

 flip ␠in␠in␠in, · ␠and␠a,, · ␠and␠died,␠was

 cut ␠in␠in␠in, · ␠and␠was,, · ␠and␠wass,

### D8901 ␠in␠in␠in␠in␠␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠in|␠in|␠in|1 1 1 1
2|40␠in␠the|␠|␠the|␠the|␠and|1 1 1 1
3|␠village␠of␠St.|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠in␠␠in␠in · ␠the␠␠and␠and · ␠died␠of␠was␠and

 swap ␠in␠the␠in␠in · ␠␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠in␠in␠in␠in · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠in␠␠in, · ␠the,,, · ␠and,,,

### D8902 ␠in␠the␠in␠of␠the␠Poland␠Poland␠of␠the␠but␠in␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠the|␠in|␠of|3 1 1 1
2|40␠in␠the|␠the|␠Poland|␠Poland|␠of|3 1 1 1
3|␠village␠of␠St.|␠the|␠but|␠in|␠of|3 1 1 1

 offplan ␠in␠in␠in␠in · ␠the␠Poland1␠of · ␠the␠family␠the␠of

 swap ␠in␠the␠in␠of · ␠the␠Poland␠Poland␠of · ␠the␠but␠in␠of

 flip ␠in␠the␠in␠of · ␠the␠Poland␠Poland␠of · ␠the␠but␠in␠of

 cut ␠in␠in␠in, · ␠and␠and␠and, · ␠and␠and␠was,

### E8901 ␠in␠and␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠in|␠and|␠the|␠the|3 3 3 1
2|40␠in␠the|␠|␠the|␠the|␠the|3 1 1 1
3|␠village␠of␠St.|␠|␠the|␠the|␠the|3 3 1 1

 offplan ␠in␠and␠in␠in · ␠␠Poland␠the␠the · ␠␠region␠of␠the

 swap ␠in␠and␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 flip ␠in␠and␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 cut ␠in␠and1, · ␠in␠and1, · ␠and␠and11

### E8902 ␠on␠the␠a,␠and␠a␠a␠a␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠19|␠on|␠the|␠a|,|1 1 1 1
2|40␠in␠the|␠and|␠a|␠a|␠a|4 1 1 1
3|␠village␠of␠St.|␠a|␠a|␠a|,|1 1 1 1

 offplan ␠on1␠in, · ␠and␠the␠in, · ␠and␠the.,

 swap ␠on␠the␠a, · ␠and␠a␠a␠a · ␠a␠a␠a,

 flip ␠on␠the␠a, · ␠and␠a␠a␠a · ␠a␠a␠a,

 cut ␠on,␠a, · ␠and,␠a, · ␠died,␠a,

## 57 GUM_news_expo-37 

输入 The thousands of cosplay outfits on parade around the various halls offered 

原生 ␠by␠the␠Museum␠of␠the␠American␠Indian␠in␠Washington,␠D.C 

原文 ␠a␠tremendous␠cross-section␠of␠genres␠and␠eras␠of␠pop␠culture

### A8901 ␠by␠a,,␠and␠a,,␠and␠to,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠a|,|,|4 4 4 4
2|␠the␠American␠Indian␠in|␠and|␠a|,|,|3 4 4 4
3|␠Washington,␠D.C|␠and|␠to|,|␠and|4 4 4 4

 offplan ␠by␠a.␠to · .␠museum␠department. · ␠The...

 swap ␠by␠to,, · ␠and␠the,, · ␠and␠and,␠and

 cut ␠by␠the,, · ␠and,␠of, · ␠and,␠of,

### A8902 ␠by␠a␠but␠a␠museum␠in␠cosplay␠the␠city␠city␠cosplay␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠a|␠but|␠a|1 1 1 1
2|␠the␠American␠Indian␠in|␠museum|␠in|␠cosplay|␠the|3 1 1 1
3|␠Washington,␠D.C|␠city|␠city|␠cosplay|␠the|1 1 3 1

 offplan ␠by␠a␠by␠in · ␠the␠the␠but␠city · ␠of␠of␠but␠the

 swap ␠by␠a␠by␠in · ␠the␠what␠but␠the · ␠by␠and␠of␠the

 cut ␠by␠is,es · ,␠is,es · ,␠is␠ises

### B8901 ␠by␠the␠to␠the␠world␠that␠of␠of␠the␠the␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠the|␠to|␠the|4 4 4 4
2|␠the␠American␠Indian␠in|␠world|␠that|␠of|␠of|4 4 4 4
3|␠Washington,␠D.C|␠the|␠the|␠to|␠the|4 4 4 4

 offplan ␠by␠a␠a␠a · ␠major␠to␠to␠museum · .␠The␠the␠the

 swap ␠by␠the␠to␠the · ␠world␠that␠of␠of · ␠the␠the␠to␠the

 flip ␠by␠the␠to␠the · ␠world␠that␠of␠of · ␠the␠the␠to␠the

 cut ␠by␠too␠to · ␠the␠theo␠the · o␠too␠the

### B8902 ␠by␠a,␠costumes,,,␠and,␠theater,␠what 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠a|,|␠costumes|2 2 1 1
2|␠the␠American␠Indian␠in|,|,|,|␠and|1 1 2 1
3|␠Washington,␠D.C|,|␠theater|,|␠what|2 2 2 1

 offplan ␠by␠a↵↵␠But · ␠I␠costume␠is␠Museum · ␠of,,␠but

 swap ␠by␠a,␠costumes · ,,,␠and · ,,,␠what

 flip ␠by␠a,␠costumes · ,,,␠and · ,,,␠what

 cut ␠by,,␠of · ,,,␠of · ,,,␠of

### C8901 ␠by␠thethe␠and␠the␠thethe␠are␠a␠thethe␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠the|the|␠and|2 1 1 2
2|␠the␠American␠Indian␠in|␠the|␠the|the|␠are|2 1 1 2
3|␠Washington,␠D.C|␠a|␠the|the|␠and|2 1 1 2

 offplan ␠by␠a␠and␠and · ␠the␠are␠are␠and · ␠are␠the␠are␠and

 swap ␠by␠thethe␠and · ␠the␠arethe␠are · ␠a␠thethe␠and

 flip ␠by␠thethe␠and · ␠the␠arethe␠are · ␠a␠thethe␠the

 cut ␠by␠the,␠up · ␠are,,, · ␠and,,,

### C8902 ␠by␠a␠a␠a␠museum␠the,,␠a␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠a|␠a|␠a|1 1 1 1
2|␠the␠American␠Indian␠in|␠museum|␠the|,|,|1 1 1 1
3|␠Washington,␠D.C|␠a|␠the|,|,|1 1 1 1

 offplan ␠by␠a␠a␠a · ␠museum␠theoga, · ␠are␠the␠a,

 swap ␠by␠a␠a␠a · ␠museum␠the,, · ␠the␠the,,

 flip ␠by␠a␠a␠a · ␠museum␠the,, · ␠the␠the,,

 cut ␠byress’s · ␠is␠iss␠are · ␠aress’s

### D8901 ␠by␠the␠the␠the␠␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠the|␠the|␠the|1 1 1 1
2|␠the␠American␠Indian␠in|␠|␠the|␠the|␠the|1 1 1 1
3|␠Washington,␠D.C|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠by␠unique␠the␠and · ␠the␠are␠are␠as · ␠great␠a␠a␠the

 swap ␠by␠the␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠by␠the␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠by␠the␠the␠of · ␠the,␠of␠are · ␠the␠the␠of,

### D8902 ␠by␠a␠the␠of␠the␠the␠the␠of␠the␠but␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠a|␠the|␠of|1 1 1 1
2|␠the␠American␠Indian␠in|␠the|␠the|␠the|␠of|1 1 1 1
3|␠Washington,␠D.C|␠the|␠but|␠of|␠of|3 1 1 1

 offplan ␠by␠aWhat␠a · ␠great␠museum␠The?↵↵ · The1!␠is

 swap ␠by␠a␠the␠of · ␠the␠the␠the␠of · ␠the␠but␠of␠of

 flip ␠by␠a␠the␠of · ␠the␠the␠the␠of · ␠the␠but␠of␠of

 cut ␠by␠the␠the, · ␠the... · ␠are...

### E8901 ␠a␠and␠the␠the␠the␠and␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠a|␠and|␠the|␠the|1 3 1 3
2|␠the␠American␠Indian␠in|␠the|␠and|␠the|␠the|3 3 1 1
3|␠Washington,␠D.C|␠the|␠the|␠the|␠the|3 3 1 1

 offplan ␠a␠entertainment␠a␠a · ␠␠audience.. · ␠␠and.␠the

 swap ␠a␠and␠the␠the · ␠the␠and␠the␠the · ␠the␠the␠the␠the

 flip ␠a␠and␠the␠the · ␠the␠and␠the␠the · ␠the␠the␠the␠the

 cut ␠a␠and␠of␠of · ␠a␠and.␠of · ␠a␠and.␠of

### E8902 ␠by␠a␠a␠a␠museum␠a␠a,␠the␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠by␠the␠Museum␠of|␠by|␠a|␠a|␠a|1 1 1 1
2|␠the␠American␠Indian␠in|␠museum|␠a|␠a|,|1 1 1 1
3|␠Washington,␠D.C|␠the|␠a|␠a|␠a|1 1 1 1

 offplan ␠by␠a␠a␠a · ␠museum␠of␠a, · ␠are␠a␠a␠a

 swap ␠by␠a␠a␠a · ␠museum␠a␠a, · ␠which␠a␠a␠a

 flip ␠by␠a␠a␠a · ␠museum␠a␠a, · ␠the␠a␠a␠a

 cut ␠by,␠a, · ␠are,␠a, · ␠and,␠a,

## 58 GUM_court_property-6 

输入 SCAP-22-368, Sonia Davis, Jessica Lau, Lauralee B. Riedell, and Adam M. Walton, plaintiffs' appellees, versus 

原生 ,␠United␠States,␠et␠al.,␠defendants'␠appellees 

原文 ␠Richard␠T.␠Bissen␠Jr.,␠County␠of␠Maui,␠Office

### A8901 ,␠government,␠the␠United,,␠the␠United,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|␠government|,|␠the|3 3 1 3
2|␠et␠al.,␠defendants|␠United|,|,|␠the|3 4 4 3
3|'␠appellees|␠United|,|,|␠the|3 4 4 3

 offplan ,␠United,␠the · ␠defendant,,, · ␠and␠the,␠the

 swap ,␠government,␠the · ␠Department,,␠the · ␠Department,,␠the

 cut ,,␠of, · ␠and␠n,, · ␠the,,,

### A8902 ,␠Inc,,␠and␠and␠Inc␠the␠United,␠Inc␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|␠Inc|,|,|1 1 1 1
2|␠et␠al.,␠defendants|␠and|␠and|␠Inc|␠the|1 1 1 1
3|'␠appellees|␠United|,|␠Inc|␠the|1 1 1 1

 offplan ,␠Inc,␠the · ␠United␠the,, · ␠and␠the,␠the

 swap ,␠Inc␠Inc␠the · ␠United␠United␠Department␠the · ␠United␠the␠United␠the

 cut ,,,, · ␠and,,, · ␠the␠v,es

### B8901 ,,,␠Davis,,,␠Davis,,,␠Davis 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|,|,|␠Davis|3 3 4 3
2|␠et␠al.,␠defendants|,|,|,|␠Davis|4 3 4 4
3|'␠appellees|,|,|,|␠Davis|4 4 4 4

 offplan ,,,␠Smith · ,,,, · ␠and,,,

 swap ,,,␠Davis · ,␠the,␠Davis · ,,,␠of

 flip ,,,␠Davis · ,,,␠Davis · ,,,␠Davis

 cut ,ao␠v · ,aoa · ,,.␠v

### B8902 ,,,␠University␠of,,␠University␠of,,␠University 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|,|,|␠University|2 1 1 1
2|␠et␠al.,␠defendants|␠of|,|,|␠University|2 1 1 1
3|'␠appellees|␠of|,|,|␠University|1 1 1 1

 offplan ,0,␠Inc · .,,,␠Inc · .,␠the,␠Inc

 swap ,␠the,␠and · ,,,␠the · ␠of,,,

 flip ,,,␠University · ␠of,,␠University · ␠of,,␠University

 cut ,,,␠County · ␠of␠of,␠County · ␠of,,␠County

### C8901 ,0,␠and␠the␠Department0␠the␠defendants␠of,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|0|,|␠and|2 1 1 2
2|␠et␠al.,␠defendants|␠the|␠Department|0|␠the|2 1 1 2
3|'␠appellees|␠defendants|␠of|,|␠and|2 1 1 2

 offplan ,␠and␠the␠and · ␠the␠the␠the␠the · ␠the␠of␠the␠the

 swap ,00␠and · ␠the,,0 · ,,,␠and

 flip ,0,␠and · ␠the␠state,␠the · ␠United␠of␠the␠and

 cut ,,,, · ␠and,,, · ␠and,,,

### C8902 ,␠the,,␠United,,,␠States0,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|␠the|,|,|1 1 1 1
2|␠et␠al.,␠defendants|␠United|,|,|,|3 1 1 1
3|'␠appellees|␠States|0|,|,|1 1 1 1

 offplan ,␠the,, · ␠United␠the,, · ␠United␠the,,

 swap ,␠the,, · ␠United,,, · ␠States0,,

 flip ,␠the,, · ␠United,,, · ␠States0,,

 cut ,,,, · ␠and,,, · ␠and,,,

### D8901 ,␠the␠the␠the␠United␠the␠the␠the␠United␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|␠the|␠the|␠the|1 1 1 1
2|␠et␠al.,␠defendants|␠United|␠the|␠the|␠the|1 1 1 1
3|'␠appellees|␠United|␠the|␠the|␠the|3 1 1 1

 offplan ,,␠and␠and · ␠the␠United␠the␠the · ␠defendants,␠the␠the

 swap ,␠the␠the␠the · ␠United␠the␠the␠the · ␠United␠the␠the␠the

 flip ,␠the␠the␠the · ␠United␠the␠the␠the · ␠United␠the␠the␠the

 cut ,,,, · ␠and,,, · ␠and,,,

### D8902 ,␠of,␠of␠the␠of␠the,␠of␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|␠of|,|␠of|3 3 3 1
2|␠et␠al.,␠defendants|␠the|␠of|␠the|,|3 3 3 1
3|'␠appellees|␠of|␠of|␠the|␠of|4 3 3 1

 offplan ,␠of,, · ␠and,,, · ␠and,,,

 swap ,␠of,␠of · ␠the␠of␠the, · ␠of␠of␠the␠of

 flip ,␠of,␠of · ␠the␠of␠the, · ␠of␠of␠the␠of

 cut ,␠of,, · ␠and␠of,, · ␠and,,,

### E8901 ,␠the␠the␠the␠United␠of␠the␠the␠United␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|,|␠the|␠the|␠the|3 3 1 1
2|␠et␠al.,␠defendants|␠United|␠of|␠the|␠the|3 3 1 1
3|'␠appellees|␠United|␠the|␠the|␠the|2 3 1 1

 offplan ,,,␠and · ,,,2 · 0,,,

 swap ,␠the␠the␠the · ␠United␠of␠the␠the · ␠United␠the␠the␠the

 flip ,␠the␠the␠the · ␠United␠of␠the␠the · ␠United␠the␠the␠the

 cut ,␠and-, · ␠and␠and-, · ␠and␠and-,

### E8902 ␠United,␠a,␠and,␠a,␠defendants␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠United␠States,|␠United|,|␠a|,|1 1 1 1
2|␠et␠al.,␠defendants|␠and|,|␠a|,|4 1 1 1
3|'␠appellees|␠defendants|␠a|␠a|,|4 1 1 1

 offplan ␠United,., · ␠United,., · ␠United,.,

 swap ␠United,␠a, · ␠and,␠a, · ␠defendants␠a␠a,

 flip ␠United,␠a, · ␠and,␠a, · ␠defendants␠a␠a,

 cut ␠United,␠law, · ␠et,␠law, · ␠et,␠a,

## 59 GUM_academic_lighting-39 

输入 Since the CFLs are the most commonly used light bulbs in the residential and has a great compatibility to LED in terms of design 

原生 ␠and␠functionality,␠it␠is␠a␠good␠idea␠to␠replace␠the␠CFL 

原文 ␠and␠materials,␠the␠proponents␠conducted␠a␠study␠about␠innovating␠and

### A8901 ␠and␠and␠and␠and␠and...␠The... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠and|␠and|␠and|4 3 4 3
2|␠is␠a␠good␠idea|␠and|.|.|.|3 4 4 4
3|␠to␠replace␠the␠CFL|␠The|.|.|.|3 3 4 3

 offplan ␠and␠and␠and␠and · ␠and␠efficiency.␠The · ␠CFL␠also␠is␠that

 swap ␠and,␠and. · ␠The.,. · ␠and.,␠the

 cut ␠and␠b.. · ␠The␠b.. · ␠of␠b␠of␠of

### A8902 ␠and␠and,␠the␠CFL␠the␠color␠the␠LED␠is␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠and|,|␠the|1 1 1 1
2|␠is␠a␠good␠idea|␠CFL|␠the|␠color|␠the|1 1 1 1
3|␠to␠replace␠the␠CFL|␠LED|␠is|␠is|␠the|1 1 1 1

 offplan ␠and␠and,␠the · ␠CFL␠the␠has␠the · ␠most␠The␠of␠the

 swap ␠and␠color,␠the · ␠CFL␠the␠of␠the · ␠␠is␠LED␠the

 cut ,␠lamps,, · ␠and␠and,, · ␠the,,s

### B8901 ␠and␠and␠the␠light␠output␠that␠to␠that,␠to␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠and|␠the|␠light|4 4 4 4
2|␠is␠a␠good␠idea|␠output|␠that|␠to|␠that|4 4 4 4
3|␠to␠replace␠the␠CFL|,|␠to|␠the|␠the|4 4 4 4

 offplan ␠and␠andthe␠light · .␠The.␠CFL · s␠is␠is␠bulbs

 swap ␠and␠and␠the␠light · ␠output␠that␠to␠that · ,␠to␠the␠the

 flip ␠and␠and␠the␠light · ␠output␠that␠to␠that · ,␠to␠the␠the

 cut ␠and␠ands␠lamp · .,s␠lamp · .␠thes␠lamp

### B8902 ␠and␠and,␠and␠also␠the,␠they␠are␠the,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠and|,|␠and|2 2 2 2
2|␠is␠a␠good␠idea|␠also|␠the|,|␠they|4 2 2 2
3|␠to␠replace␠the␠CFL|␠are|␠the|,|␠they|2 2 2 2

 offplan ␠and␠color↵↵␠Lighting · ␠Bul␠is␠is␠CFL · ,␠isLED␠CFL

 swap ␠and␠and,␠and · ,␠the,␠they · ,␠and,␠and

 flip ␠and␠color,␠and · ␠also␠the,␠they · ␠is␠is,␠light

 cut ␠and␠design,␠light · ,␠and,␠and · ,,,␠light

### C8901 ␠and␠lighting␠and␠and␠the␠cost␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠lighting|␠and|␠and|2 1 2 2
2|␠is␠a␠good␠idea|␠the|␠cost|␠the|␠and|2 1 1 2
3|␠to␠replace␠the␠CFL|␠the|␠the|␠the|␠and|2 1 1 2

 offplan ␠and␠and␠and␠and · ␠and␠and␠and␠and · ␠and␠and␠and␠and

 swap ␠and␠lighting␠the␠and · ␠the␠are␠the␠the · ␠most␠most␠the␠and

 flip ␠and␠lighting,␠and · ␠the␠light␠are␠the · ␠most␠light␠and␠and

 cut ␠and␠design,, · ␠theon␠are, · ␠the␠the,,

### C8902 ,␠shape,␠life,␠and,,␠they␠The,␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|,|␠shape|,|␠life|1 1 1 1
2|␠is␠a␠good␠idea|,|␠and|,|,|1 1 1 1
3|␠to␠replace␠the␠CFL|␠they|␠The|,|␠life|1 1 1 1

 offplan ␠and␠color␠and␠LED · ,␠The␠is␠is · ␠a␠a␠a␠a

 swap ,␠shape,␠life · ,␠and,, · ␠they␠The,␠life

 flip ,␠shape,␠life · ,␠and,, · ␠they␠The,␠life

 cut ,,s, · ␠and,,, · ␠the,s␠is

### D8901 ␠and␠the␠and␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠the|␠and|␠and|1 1 1 1
2|␠is␠a␠good␠idea|␠the|␠the|␠the|␠the|1 1 1 1
3|␠to␠replace␠the␠CFL|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠and␠the␠and␠and · ␠the␠of␠the␠and · ␠the␠The␠and␠and

 swap ␠and␠the␠and␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠and␠the␠and␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ,,␠and, · ␠and,,, · .↵,,,

### D8902 ␠and␠but␠they␠of␠course␠but␠they␠of␠not␠but␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠but|␠they|␠of|3 4 3 1
2|␠is␠a␠good␠idea|␠course|␠but|␠they|␠of|3 3 1 1
3|␠to␠replace␠the␠CFL|␠not|␠but|␠they|␠of|4 3 3 1

 offplan ␠and␠color␠The␠of · ␠the␠The␠is␠is · ␠very␠but␠that␠that

 swap ␠and␠but␠they␠of · ␠course␠but␠they␠of · ␠not␠the␠they␠of

 flip ␠and␠but␠they␠of · ␠course␠but␠they␠of · ␠not␠but␠they␠of

 cut ␠and␠the␠the␠have · ␠a␠the␠the␠are · ␠the␠the␠the␠of

### E8901 ␠and␠and␠and␠and␠and␠and,␠the␠CFL␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠and|␠and|␠and|3 3 3 3
2|␠is␠a␠good␠idea|␠and|␠and|,|␠the|3 3 3 3
3|␠to␠replace␠the␠CFL|␠CFL|␠and|␠the|␠the|2 3 1 3

 offplan ␠and␠and,␠and · ,ness,␠the · ␠CFL␠and,␠the

 swap ␠and␠and␠and␠and · ␠and␠and,␠the · ␠CFL␠and␠the␠the

 flip ␠and␠and␠and␠and · ␠and␠and,␠the · ␠CFL␠and␠the␠the

 cut ␠and␠and,, · ␠the␠and,, · ␠and␠and,,

### E8902 ␠and␠and␠a,␠they,␠a,␠and␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠functionality,␠it|␠and|␠and|␠a|,|1 1 1 1
2|␠is␠a␠good␠idea|␠they|,|␠a|,|1 1 1 1
3|␠to␠replace␠the␠CFL|␠and|␠a|␠a|,|1 1 1 1

 offplan ␠and␠and␠design, · ␠it␠the␠is␠the · ␠great␠of␠a␠a

 swap ␠and␠and␠a, · ␠they,␠a, · ␠and␠a␠a,

 flip ␠and␠and␠a, · ␠they,␠a, · ␠and␠a␠a,

 cut ␠and,␠a, · ␠they,␠a, · ␠and,␠a,

## 60 GUM_academic_enjambment-32 

输入 We translated "lexical enjambment" from Quilis’s 

原生 ␠"Lexicography"␠into␠English.␠The␠translation␠is:↵↵ 

原文 ␠terms␠"encabalgamiento␠léxico"␠or␠"t

### A8901 ␠"␠to␠to␠the␠English..␠the␠"..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠"|␠to|␠to|␠the|3 4 4 3
2|"␠into␠English.|␠English|.|.|␠the|3 4 4 3
3|␠The␠translation␠is:↵↵|␠"|.|.|␠the|3 4 4 3

 offplan ␠"␠to,␠the · ␠English".␠the · ␠meaning␠of␠is␠the

 swap ␠"␠to␠to␠the · ␠English..␠the · ␠".␠of␠the

 cut ␠"␠c␠of␠to · ␠",␠". · ␠""␠".

### A8902 ␠␠toEnglish␠Latin␠en␠and.␠the␠␠and␠English␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠|␠to|English|␠Latin|3 1 1 1
2|"␠into␠English.|␠en|␠and|.|␠the|3 3 3 1
3|␠The␠translation␠is:↵↵|␠|␠and|␠English|␠the|3 3 1 1

 offplan ␠␠to␠English1 · 0␠in␠make. · ␠I␠the␠I␠the

 swap ␠␠toEnglish␠Latin · .␠in␠make␠the · ␠sentence␠"␠"␠English

 cut ␠␠to␠languagees · .␠and␠enes · j␠iseses

### B8901 ␠"␠to␠to␠to,␠that␠to␠the,␠and,␠that 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠"|␠to|␠to|␠to|4 4 4 4
2|"␠into␠English.|,|␠that|␠to|␠the|4 4 4 4
3|␠The␠translation␠is:↵↵|,|␠and|,|␠that|4 4 4 4

 offplan ␠"␠dictionary.␠dictionary · "␠to"".↵↵ · "我␠is␠was

 swap ␠"␠to␠to␠to · ,␠that␠to␠the · ,␠that,␠that

 flip ␠"␠to␠to␠to · ,␠that␠to␠the · ,␠and,␠that

 cut ␠"的s␠to · ␠"senen · j"""

### B8902 ␠English␠into,␠English.␠English,␠English..,␠translation 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠English|␠into|,|␠English|2 1 2 1
2|"␠into␠English.|.|␠English|,|␠English|2 1 2 1
3|␠The␠translation␠is:↵↵|.|.|,|␠translation|2 2 2 1

 offplan ␠dictionary␠to␠dictionary␠ · 100␠but · ␠I␠did"␠“

 swap ␠English␠into,␠English · .␠English,␠English · ..,␠it

 flip ␠English␠into,␠English · .␠English,␠English · ..,␠translation

 cut ␠English␠language,, · ␠and␠the,␠of · ␠English␠language,␠of

### C8901 ␠"␠language1␠and␠"␠the"␠and␠"␠language␠to␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠"|␠language|1|␠and|2 1 2 2
2|"␠into␠English.|␠"|␠the|"|␠and|2 1 2 2
3|␠The␠translation␠is:↵↵|␠"|␠language|␠to|␠and|2 1 2 2

 offplan ␠"␠into␠the␠the · ␠English␠of␠of␠and · ␠the␠language.␠and

 swap ␠"␠to␠to␠into · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠"␠language1␠and · ␠"␠the"␠and · ␠"␠language␠the␠the

 cut ␠"␠of␠to. · ␠"i.. · ␠The...

### C8902 ␠English␠English␠into␠into␠English␠English␠English’s␠English␠meaning.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠English|␠English|␠into|␠into|1 1 1 1
2|"␠into␠English.|␠English|␠English|␠English|’s|1 1 1 1
3|␠The␠translation␠is:↵↵|␠English|␠meaning|.|.|1 1 1 1

 offplan ␠English␠Latin␠into␠to · ␠English␠English␠a’s · .␠the␠a.

 swap ␠English␠English␠into␠into · ␠English␠English␠English’s · ␠English␠meaning..

 flip ␠English␠English␠into␠into · ␠English␠English␠English’s · ␠English␠meaning..

 cut ␠English,s␠to · ␠English␠English␠English’s · .,s,

### D8901 ␠English,␠French␠and␠the,␠the␠the,␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠English|,|␠French|␠and|1 1 1 1
2|"␠into␠English.|␠the|,|␠the|␠the|1 1 1 1
3|␠The␠translation␠is:↵↵|,|␠the|␠the|␠the|1 1 1 1

 offplan ␠English␠to␠and1 · ’s␠and␠and␠and · ␠then,␠and␠and

 swap ␠English,␠to␠and · ␠into,␠the␠the · ,␠the␠the␠the

 flip ␠English,␠French␠and · ␠the,␠the␠the · ,␠the␠the␠the

 cut ␠English,␠to, · ␠to,,, · ␠to,,,

### D8902 ␠"␠to␠to␠to␠to␠"␠from␠of␠and␠but␠from␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠"|␠to|␠to|␠to|4 1 1 1
2|"␠into␠English.|␠to|␠"|␠from|␠of|3 3 3 1
3|␠The␠translation␠is:↵↵|␠and|␠but|␠from|␠of|3 3 3 1

 offplan ␠"␠to␠to’s · ␠"␠"␠"␠“ · ”␠”””

 swap ␠"␠to␠to␠to · ␠to␠"␠from␠of · ␠and␠but␠from␠of

 flip ␠"␠to␠to␠to · ␠to␠"␠from␠of · ␠and␠but␠from␠of

 cut ␠English␠to␠to␠to · ␠English␠in␠English␠English · ␠to..␠English

### E8901 ␠␠and␠the␠thes’s␠the␠thes’s␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠|␠and|␠the|␠the|3 3 3 3
2|"␠into␠English.|s|’s|␠the|␠the|3 3 3 3
3|␠The␠translation␠is:↵↵|s|’s|␠the|␠the|3 3 3 3

 offplan ␠"␠dictionary␠dictionary␠the · ␠lex␠dictionary.␠the · ␠lex␠dictionary.␠the

 swap ␠␠and␠the␠the · s’s␠the␠the · s’s␠the␠the

 flip ␠␠and␠the␠the · s’s␠the␠the · s’s␠the␠the

 cut ␠␠and␠of␠of · ␠the’s␠of␠of · ␠the␠and␠of␠of

### E8902 ␠lex␠of␠a,␠a,␠a,␠a␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠"Lexicography|␠lex|␠of|␠a|,|3 1 1 1
2|"␠into␠English.|␠a|,|␠a|,|1 1 1 1
3|␠The␠translation␠is:↵↵|␠a|␠a|␠a|,|4 1 1 1

 offplan ␠dictionary␠of␠to, · ␠into,␠to, · ␠to␠to␠to,

 swap ␠lex␠of␠a, · ␠a,␠a, · ␠a␠a␠a,

 flip ␠lex␠of␠a, · ␠a,␠a, · ␠a␠a␠a,

 cut ␠lex␠of␠a, · ␠b,␠a, · ␠b,␠a,

## 61 GUM_bio_padalecki-34 

输入 The pair married on February 27, 201 

原生 1,␠in␠the␠city␠of␠San␠Francisco,␠California,␠United 

原文 0,␠in␠Cortese's␠hometown␠of␠Sun␠Valley,␠Idaho

### A8901 4,,,␠and␠.,␠They␠,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|4|,|,|,|3 3 4 3
2|␠city␠of␠San␠Francisco|␠and|␠|.|,|3 4 4 4
3|,␠California,␠United|␠They|␠|,|,|3 4 4 3

 offplan 4,,, · ␠and␠., · ␠they␠have.␠the

 swap 4,,, · ␠and␠., · ␠They␠.␠the

 cut 2␠,. · ␠and␠:. · ␠The␠:.

### A8902 0␠and␠she␠the␠␠She␠she␠the␠␠She␠she␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|0|␠and|␠she|␠the|3 1 1 1
2|␠city␠of␠San␠Francisco|␠|␠She|␠she|␠the|3 1 1 1
3|,␠California,␠United|␠|␠She|␠she|␠the|3 1 1 1

 offplan 0␠and␠she␠the · ␠␠a␠she␠of · ␠the␠to␠she.

 swap 0␠and␠she␠the · ␠␠She␠she␠the · ␠␠She␠she␠the

 cut 2␠and,, · ␠,,a · ,␠married␠she,

### B8901 12,␠the␠day␠that␠to␠couple␠was␠they␠was␠their 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|1|2|,|␠the|4 4 4 4
2|␠city␠of␠San␠Francisco|␠day|␠that|␠to|␠couple|4 4 4 4
3|,␠California,␠United|␠was|␠they|␠was|␠their|4 4 4 4

 offplan 12,␠and · ␠have␠the␠have␠was · ␠a␠and,␠and

 swap 12,␠the · ␠day␠that␠to␠couple · ␠was␠they␠was␠their

 flip 12,␠the · ␠day␠that␠to␠couple · ␠was␠the␠was␠their

 cut 11oa · .␠theo␠she · .ooo

### B8902 10,␠she␠had␠she,␠she,␠she,␠she 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|1|0|,|␠she|2 2 2 1
2|␠city␠of␠San␠Francisco|␠had|␠she|,|␠she|2 1 2 1
3|,␠California,␠United|,|␠she|,|␠she|2 1 2 1

 offplan 102␠but · ␠divorced␠not0␠had · ␠children␠on␠children␠But

 swap 10,␠she · ␠had␠she,␠she · ,␠she,␠she

 flip 10,␠she · ␠had␠she,␠she · ,␠she,␠she

 cut 1,,␠of · ␠the,,␠of · ,,,,

### C8901 10␠and␠and␠have␠the␠their␠the␠first␠child␠their␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|1|0|␠and|␠and|2 1 2 2
2|␠city␠of␠San␠Francisco|␠have|␠the|␠their|␠the|1 1 1 2
3|,␠California,␠United|␠first|␠child|␠their|␠and|1 1 2 2

 offplan 1,␠and␠and · ␠had␠the␠their␠the · ␠first␠to␠their␠a

 swap 10␠and␠and · ␠have␠the␠their␠the · ␠first␠child␠their␠and

 flip 10␠and␠and · ␠have␠thetheir␠the · ␠first␠two␠their␠and

 cut 1,,, · ␠and,,, · ␠and,␠their,

### C8902 10,,␠in0␠a,␠and0,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|1|0|,|,|1 1 1 1
2|␠city␠of␠San␠Francisco|␠in|0|␠a|,|1 1 1 1
3|,␠California,␠United|␠and|0|,|,|1 1 1 1

 offplan 00␠the␠and · ␠had␠the␠the, · ␠and␠a␠a,

 swap 10,, · ␠in0␠a, · ␠and0,,

 flip 10,, · ␠in0␠a, · ␠and0,,

 cut 1ress, · ␠andress, · ␠andress,

### D8901 0,␠and␠and␠the␠first␠the␠the␠first␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|0|,|␠and|␠and|1 1 1 1
2|␠city␠of␠San␠Francisco|␠the|␠first|␠the|␠the|1 1 1 1
3|,␠California,␠United|␠first|␠the|␠the|␠the|1 1 1 1

 offplan 1,␠and␠and · ␠had␠wedding␠they␠they · ␠have␠the␠and␠and

 swap 0,␠and␠and · ␠have␠first␠the␠the · ␠first␠the␠the␠the

 flip 0,␠and␠and · ␠the␠first␠the␠the · ␠first␠the␠the␠the

 cut 0,,, · ␠and,,, · ␠and,,,

### D8902 00,␠of␠the␠a␠the␠of␠the0␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|0|0|,|␠of|1 1 1 1
2|␠city␠of␠San␠Francisco|␠the|␠a|␠the|␠of|3 1 1 1
3|,␠California,␠United|␠the|0|␠of|␠of|3 1 1 1

 offplan 0␠but0␠of · ␠the␠marriage␠was␠have · ␠a␠but␠they␠of

 swap 00,␠of · ␠the␠a␠the␠of · ␠the0␠of␠of

 flip 00,␠of · ␠the␠a␠the␠of · ␠the0␠of␠of

 cut 0␠they,, · ␠andan,, · ␠andan,,

### E8901 0␠and␠␠the␠couple␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|0|␠and|␠|␠the|3 3 1 1
2|␠city␠of␠San␠Francisco|␠couple|␠the|␠the|␠the|3 1 1 1
3|,␠California,␠United|␠the|␠the|␠the|␠the|3 3 1 1

 offplan 0␠and␠the␠ · 1␠marriage␠was␠the · ␠␠and..

 swap 0␠and␠␠the · ␠couple␠the␠the␠the · ␠the␠the␠the␠the

 flip 0␠and␠␠the · ␠couple␠the␠the␠the · ␠the␠the␠the␠the

 cut 0␠and,, · ␠on␠and1, · ␠on␠and11

### E8902 51␠a,␠b␠␠a,␠b␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1,␠in␠the|5|1|␠a|,|1 1 1 1
2|␠city␠of␠San␠Francisco|␠b|␠|␠a|,|1 1 1 1
3|,␠California,␠United|␠b|␠a|␠a|,|1 1 1 1

 offplan 51., · ␠can␠., · ␠and␠.,

 swap 51␠a, · ␠b␠␠a, · ␠b␠a␠a,

 flip 51␠a, · ␠b␠␠a, · ␠b␠a␠a,

 cut 5,␠a, · ␠b,␠a, · ␠b,␠a,

## 62 GUM_vlog_pregnant-47 

输入 I don't have particular aversions to things, I don 

原生 't␠have␠any␠particular␠dislikes,␠but␠I␠do␠have␠a␠particular 

原文 't␠feel␠really␠sick␠when␠I␠smell␠anything␠at␠the␠moment.

### A8901 't␠just,␠to␠things..,␠to..␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠just|,|␠to|4 4 4 4
2|␠dislikes,␠but␠I|␠things|.|.|,|3 4 4 4
3|␠do␠have␠a␠particular|␠to|.|.|␠to|3 4 4 4

 offplan 't␠like.. · ␠I␠I␠is. · ␠What␠I..

 swap 't␠just,␠to · ␠have... · ␠I␠to..

 cut 't␠th␠to␠to · ␠be␠th,, · ␠but␠th␠the␠to

### A8902 't␠but␠make␠I␠have␠to␠make␠I␠have␠I␠make␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠but|␠make|␠I|3 3 3 1
2|␠dislikes,␠but␠I|␠have|␠to|␠make|␠I|3 3 3 1
3|␠do␠have␠a␠particular|␠have|␠I|␠make|␠I|3 3 3 1

 offplan 't␠I␠just␠the · ␠the␠I␠make␠of · ␠I␠I␠I␠the

 swap 't␠but␠make␠I · ␠don␠to␠I␠I · ␠don␠don␠but␠I

 cut 't␠have,, · ␠I␠particular,s · ,␠to,,

### B8901 't␠to␠to␠my␠own␠to␠to␠my␠life␠I␠to␠my 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠to|␠to|␠my|4 3 4 4
2|␠dislikes,␠but␠I|␠own|␠to|␠to|␠my|4 4 4 4
3|␠do␠have␠a␠particular|␠life|␠I|␠to|␠my|4 3 4 4

 offplan 't␠I,␠don · ,,,␠have · ,␠I,␠been

 swap 't␠to␠to␠my · ␠life␠to␠to␠my · ␠life␠I␠to␠my

 flip 't␠to␠to␠my · ␠own␠to␠to␠my · ␠life␠I␠to␠my

 cut 't␠to␠that␠i · ␠have␠iso␠i · ␠have␠i␠i␠i

### B8902 't␠I,␠I␠don␠to,␠I␠don␠to,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠I|,|␠I|2 1 1 1
2|␠dislikes,␠but␠I|␠don|␠to|,|␠I|1 1 1 1
3|␠do␠have␠a␠particular|␠don|␠to|,|␠I|2 1 1 1

 offplan 't't␠like␠but · ␠I␠do␠I␠I · ␠don␠to␠like␠a

 swap 't␠I,␠I · ␠don␠to,␠I · ␠don␠to,␠I

 flip 't␠I,␠I · ␠don␠to,␠I · ␠don␠to,␠I

 cut 't␠I,␠of · ␠things,,␠of · ␠things␠I,␠of

### C8901 't␠my␠I␠and␠my␠my␠I␠I␠my␠my␠I␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠my|␠I|␠and|2 1 2 2
2|␠dislikes,␠but␠I|␠my|␠my|␠I|␠I|2 2 1 2
3|␠do␠have␠a␠particular|␠my|␠my|␠I|␠and|2 2 1 2

 offplan 't␠but␠I␠and · ␠I␠the␠I␠and · ␠I.↵↵␠I␠and

 swap 't0I␠and · ␠I␠my␠I␠I · ␠my␠my␠my␠I

 flip 't␠my␠I␠and · ␠my␠my␠I␠I · ␠my␠my␠I␠and

 cut 't␠my,, · ␠I,,, · ␠I,,,

### C8902 't␠nothing,,␠I␠I,,␠I␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠nothing|,|,|1 1 1 1
2|␠dislikes,␠but␠I|␠I|␠I|,|,|1 1 1 1
3|␠do␠have␠a␠particular|␠I|␠the|,|,|1 1 1 1

 offplan 't␠not,, · ␠I␠but,, · ␠I␠a,,

 swap 't␠nothing,, · ␠I␠I,, · ␠I␠the,,

 flip 't␠nothing,, · ␠I␠I,, · ␠I␠the,,

 cut 't␠av,, · ␠but,,, · ␠I,,,

### D8901 't␠the␠I␠I␠don␠the␠the␠I␠don␠the␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠the|␠I|␠I|1 1 1 1
2|␠dislikes,␠but␠I|␠don|␠the|␠the|␠I|1 1 1 1
3|␠do␠have␠a␠particular|␠don|␠the|␠I|␠I|1 1 1 1

 offplan 't␠I␠I␠I · ␠I␠a␠I␠and · ␠I␠I␠I␠I

 swap 't␠the␠I␠I · ␠don␠the␠the␠I · ␠don␠I␠I␠I

 flip 't␠the␠I␠I · ␠don␠the␠the␠I · ␠don␠the␠I␠I

 cut 't␠the␠the, · ␠I,,, · ␠I,,,

### D8902 't␠I␠I␠of␠things␠to␠I␠of␠things␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠I|␠I|␠of|3 3 3 1
2|␠dislikes,␠but␠I|␠things|␠to|␠I|␠of|4 3 1 1
3|␠do␠have␠a␠particular|␠things|␠I|␠I|␠of|3 3 1 1

 offplan 't␠but␠I␠to · ␠be␠I␠I␠to · ␠be␠I␠I␠of

 swap 't␠I␠I␠of · ␠things␠to␠I␠of · ␠things␠I␠I␠of

 flip 't␠I␠I␠of · ␠things␠to␠I␠of · ␠things␠I␠I␠of

 cut 't␠I␠have␠of · ␠a␠I␠the␠of · ␠a␠I␠I␠of

### E8901 't␠and␠the␠the␠only␠the␠I␠the␠only␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t|␠and|␠the|␠the|3 3 1 1
2|␠dislikes,␠but␠I|␠only|␠the|␠I|␠the|3 1 1 1
3|␠do␠have␠a␠particular|␠only|␠and|␠the|␠the|2 3 1 1

 offplan 't␠my␠I␠the · ␠the␠or␠I␠the · ␠I␠and.␠the

 swap 't␠and␠the␠the · ␠only␠the␠I␠the · ␠only␠and␠the␠the

 flip 't␠and␠the␠the · ␠only␠the␠I␠the · ␠only␠and␠the␠the

 cut 't␠and,␠to · ␠I␠and,␠to · ␠I␠and,,

### E8902 't ␠a,␠but␠I␠a,␠I␠I␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|'t␠have␠any␠particular|'t| |␠a|,|1 1 1 1
2|␠dislikes,␠but␠I|␠but|␠I|␠a|,|1 1 1 1
3|␠do␠have␠a␠particular|␠I|␠I|␠a|,|1 1 1 1

 offplan 't␠a␠a␠to · ␠be␠things␠a, · ␠but␠I␠I␠I

 swap 't ␠a, · ␠but␠I␠a, · ␠I␠I␠a,

 flip 't ␠a, · ␠but␠I␠a, · ␠I␠I␠a,

 cut 't,␠a, · ␠dislike,␠a, · ␠any,␠a,

## 63 GUM_voyage_tulsa-77 

输入 Four bike loan depots, located along Rivertrail, allow riders 

原生 ␠to␠borrow␠up␠to␠$1000␠for␠a␠bike 

原文 ␠to␠borrow␠a␠bike␠for␠free␠for␠up␠to␠twenty-four␠hours

### A8901 ␠to␠to␠to␠to␠ride␠to..␠The␠to.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠to|␠to|␠to|4 4 4 3
2|␠$100|␠ride|␠to|.|.|3 4 4 4
3|0␠for␠a␠bike|␠The|␠to|.|.|3 4 4 4

 offplan ␠to␠to␠to␠to · ␠the2.␠the · ␠first␠and␠of␠to

 swap ␠to␠to␠to␠to · ␠ride␠to.. · ␠The␠to..

 cut ␠to␠to␠to␠to · ␠ride␠␠the. · ␠The␠␠.

### A8902 ␠to␠borrow␠use␠to␠␠for␠make␠the␠␠for␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠borrow|␠use|␠to|3 3 3 1
2|␠$100|␠|␠for|␠make|␠the|4 1 1 1
3|0␠for␠a␠bike|␠|␠for|␠make|␠the|3 1 1 1

 offplan ␠to␠choose␠borrow␠provide · ␠and␠use␠services␠services · .␠The␠bike␠the

 swap ␠to␠borrow␠use␠to · ␠pay␠for␠make␠make · .␠for␠make␠the

 cut ␠to␠to租车o · .␠in␠rideo · .␠for␠rideo

### B8901 ␠to␠to␠to␠to␠the␠to␠to␠the␠to␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠to|␠to|␠to|3 3 4 4
2|␠$100|␠the|␠to|␠to|␠the|3 4 4 4
3|0␠for␠a␠bike|␠to|␠to|␠to|␠to|4 4 4 4

 offplan ␠to␠to␠to␠to · ␠the␠the␠for␠and · ␠to␠can␠is␠the

 swap ␠to␠to␠to␠to · ␠the␠to␠to␠the · ␠to␠to␠to␠to

 flip ␠to␠to␠to␠to · ␠the␠to␠to␠the · ␠to␠to␠to␠to

 cut ␠to␠to␠to␠to · ␠the␠too␠to · ␠the␠too␠to

### B8902 ␠to␠the,␠a␠variety␠of,␠city,,,␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠the|,|␠a|2 1 1 1
2|␠$100|␠variety|␠of|,|␠city|2 2 2 1
3|0␠for␠a␠bike|,|,|,|␠city|2 2 2 1

 offplan ␠to␠choose␠access␠but · ␠to␠to␠to␠but · ␠not0␠access␠To

 swap ␠to␠the,␠they · ,␠to,␠city · ,␠to,␠city

 flip ␠to␠the,␠a · ␠variety␠of,␠city · ,,,␠city

 cut ␠to␠to,␠Road · ,,,␠Road · ,,,␠Road

### C8901 ␠to␠payment0␠to␠their00␠and␠␠for00 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠payment|0|␠to|2 1 1 2
2|␠$100|␠their|0|0|␠and|2 1 1 2
3|0␠for␠a␠bike|␠|␠for|0|0|2 1 1 2

 offplan ␠to␠to␠to␠to · ␠the␠miles␠and␠and · ␠to␠The␠miles␠The

 swap ␠to␠their␠to␠to · ␠the␠their␠their␠and · ␠to␠distance0␠and

 flip ␠to␠up0␠to · ␠␠for0␠and · ␠␠to0␠to

 cut ␠to␠the␠to␠to · ␠the␠the␠their␠their · ␠bikes␠the..

### C8902 ␠to␠access␠to␠access␠to␠the␠services␠services␠for␠including,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠access|␠to|␠access|1 1 1 1
2|␠$100|␠to|␠the|␠services|␠services|4 1 1 1
3|0␠for␠a␠bike|␠for|␠including|,|,|1 1 1 1

 offplan ␠to␠pay␠to␠to · ␠ride␠the␠a␠for · ␠a␠up␠The,

 swap ␠to␠access␠to␠access · ␠to␠services␠services␠services · ␠for␠including,,

 flip ␠to␠access␠to␠access · ␠to␠services␠services␠services · ␠for␠including,,

 cut ␠to␠tos␠members · .,s␠members · ,,s␠members

### D8901 ␠to␠the␠to␠to␠use␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠the|␠to|␠to|1 1 1 1
2|␠$100|␠use|␠the|␠the|␠and|1 1 1 1
3|0␠for␠a␠bike|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠to␠the␠to␠access · ␠the␠parking␠and␠The · ␠first␠depot␠Depot␠is

 swap ␠to␠the␠to␠to · ␠use␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠to␠the␠to␠to · ␠use␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠to␠the␠to␠to · ␠use␠the␠the, · ␠and,␠the,

### D8902 ␠to␠borrow␠they␠of␠for␠for␠use␠of␠up␠but␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠borrow|␠they|␠of|1 1 1 1
2|␠$100|␠for|␠for|␠use|␠of|1 1 1 1
3|0␠for␠a␠bike|␠up|␠but|␠they|␠of|1 1 1 1

 offplan ␠to␠borrow␠They␠to · ␠ride␠forfrom␠for · ␠a␠dayshours␠of

 swap ␠to␠borrow␠they␠of · ␠for␠for␠use␠of · ␠up␠but␠they␠of

 flip ␠to␠borrow␠they␠of · ␠for␠for␠use␠of · ␠up␠The␠they␠of

 cut ␠to␠to␠they␠of · ␠a␠of␠bike␠of · ␠bikes␠bikes␠bike␠of

### E8901 ␠to␠the␠use␠the␠a␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠the|␠use|␠the|1 1 1 1
2|␠$100|␠a|␠the|␠the|␠the|3 3 1 1
3|0␠for␠a␠bike|␠|␠the|␠the|␠the|3 1 1 1

 offplan ␠to␠to␠to␠to · ␠the␠vehicles,␠the · ␠cost␠and.␠the

 swap ␠to␠the␠use␠the · ␠a␠the␠the␠the · ␠␠the␠the␠the

 flip ␠to␠the␠use␠the · ␠a␠the␠the␠the · ␠␠the␠the␠the

 cut ␠to␠to␠of␠to · ␠the␠and.␠to · ␠the␠and,␠to

### E8902 ␠to␠a␠a␠a␠variety.␠a␠a␠variety.␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠borrow␠up␠to|␠to|␠a|␠a|␠a|1 1 1 1
2|␠$100|␠variety|.|␠a|␠a|1 1 1 1
3|0␠for␠a␠bike|␠variety|.|␠a|,|1 1 1 1

 offplan ␠to␠the␠a␠to · ␠borrow␠and␠a␠a · ␠bike␠for␠a,

 swap ␠to␠a␠a␠a · ␠variety.␠a␠a · ␠variety.␠a,

 flip ␠to␠a␠a␠a · ␠variety.␠a␠a · ␠variety,␠a,

 cut ␠to,␠a, · ␠borrow,␠a, · ␠and,␠a,

## 64 GUM_bio_padalecki-27 

输入 In 2007, Jared served as the host of MTV's horror reality series, Room 

原生 ,␠which␠aired␠on␠which␠network?↵Answer:↵↵The␠show␠aired 

原文 ␠401,␠which␠was␠discontinued␠after␠only␠eight␠episodes

### A8901 ,..␠and␠he␠.␠the␠show... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|.|.|␠and|4 4 4 3
2|␠which␠network?↵Answer|␠he|␠|.|␠the|4 4 4 4
3|:↵↵The␠show␠aired|␠show|.|.|.|4 4 4 4

 offplan ,..␠and · ␠he␠was.␠the · ␠series␠series.␠and

 swap ,..␠and · ␠he␠.␠the · ␠show...

 cut ,,.. · ␠Jared␠.. · ␠Jared␠␠was␠to

### A8902 .␠the.␠the.␠in␠he␠he␠he␠in␠he␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|.|␠the|.|␠the|1 1 1 1
2|␠which␠network?↵Answer|.|␠in|␠he|␠he|3 1 1 1
3|:↵↵The␠show␠aired|␠he|␠in|␠he|␠the|3 1 1 1

 offplan .␠the.␠The · ␠series␠in␠series␠series · ␠was␠hosted␠premiered␠the

 swap .␠the.␠the · .,␠he␠he · ␠hosted␠he␠series␠the

 cut ,,.he, · ␠along,,, · ␠and,,,

### B8901 ,␠that,␠his,␠to,␠guest,,,␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|␠that|,|␠his|4 4 4 4
2|␠which␠network?↵Answer|,|␠to|,|␠guest|4 4 4 4
3|:↵↵The␠show␠aired|,|,|,|␠his|4 4 4 4

 offplan .␠which.␠hosted · ␠by␠in␠for␠and · .␠host.␠and

 swap ,␠that,␠his · ,␠the,␠guest · ,,,␠his

 flip ,␠that,␠his · ,␠to,␠guest · ,␠the,␠his

 cut .,o's · ␠␠the␠the's · .␠that␠the's

### B8902 ,,,␠and␠he␠series,␠he␠served␠the,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|,|,|␠and|1 1 1 1
2|␠which␠network?↵Answer|␠he|␠series|,|␠he|2 1 1 1
3|:↵↵The␠show␠aired|␠served|␠the|,|␠he|2 1 1 1

 offplan .... · ␠JaredWhatWhat␠Jared · ␠wased␠what␠what

 swap .,,␠and · ␠he␠series,␠he · ␠served␠the,␠he

 flip .,,␠and · ␠he␠series,␠he · ␠served␠the,␠he

 cut .,,, · ␠and,,, · ␠and,,,

### C8901 ..␠and␠and␠in␠his␠his␠his␠show␠film␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|.|.|␠and|␠and|1 1 1 1
2|␠which␠network?↵Answer|␠in|␠his|␠his|␠his|2 1 1 2
3|:↵↵The␠show␠aired|␠show|␠film|␠the|␠and|2 1 1 1

 offplan ..␠and␠and · ␠in␠released␠were␠the · ␠first␠of␠his␠and

 swap ..␠and␠and · ␠in␠his2␠his · ␠␠film␠the␠and

 flip ..␠and␠and · ␠in␠his␠his␠his · ␠role␠the2␠and

 cut ,,.. · ␠He␠the␠the. · ␠He␠the,,

### C8902 ,␠which,,␠␠was,,␠and␠was,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|␠which|,|,|1 1 1 1
2|␠which␠network?↵Answer|␠|␠was|,|,|1 1 1 1
3|:↵↵The␠show␠aired|␠and|␠was|,|,|1 1 1 1

 offplan ,␠and,, · ␠and␠what,, · ␠and␠The,,

 swap ,␠which,, · ␠␠was,, · ␠and␠was,,

 flip ,␠which,, · ␠␠was,, · ␠␠was,,

 cut ,,,, · ␠and.., · ␠and␠wass,

### D8901 ,,.,␠and␠the␠the␠and␠the␠The␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|,|.|,|1 1 1 1
2|␠which␠network?↵Answer|␠and|␠the|␠the|␠and|1 1 1 1
3|:↵↵The␠show␠aired|␠the|␠The|␠the|,|1 1 1 1

 offplan ,..␠and · .␠what␠what␠the · ␠show␠what␠what␠was

 swap ,,., · ␠and␠the␠the␠and · ␠the␠The␠the,

 flip ,,., · ␠and␠the␠the␠and · ␠the␠The␠the,

 cut ,,., · ␠and␠the␠the, · ␠and,,,

### D8902 .␠but,␠of␠course,␠he,␠of␠he,␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|.|␠but|,|␠of|1 1 1 1
2|␠which␠network?↵Answer|␠course|,|␠he|,|3 1 1 1
3|:↵↵The␠show␠aired|␠of|␠he|,|␠of|4 1 1 1

 offplan mate␠The,␠what · ␠was␠a␠he␠was · ␠a␠a␠What?↵↵

 swap .␠but,␠of · ␠course,␠he, · ␠of␠he,␠of

 flip .␠but,␠of · ␠course,␠he, · ␠of␠he,␠of

 cut ..,␠was · ␠the.␠he␠was · ␠the...

### E8901 ,␠and.␠the␠show␠and␠the␠the␠show␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|␠and|.|␠the|1 3 1 1
2|␠which␠network?↵Answer|␠show|␠and|␠the|␠the|2 3 2 2
3|:↵↵The␠show␠aired|␠show|␠and|␠the|␠the|3 3 1 1

 offplan ,.␠␠The · ␠show␠series,␠ · ␠a,,,

 swap ,␠and.␠the · ␠show␠and␠the␠the · ␠␠and␠the␠the

 flip ,␠and.␠the · ␠show␠and␠the␠the · ␠show␠and␠the␠the

 cut ,... · ␠and␠and.. · ␠and␠and..

### E8902 ,␠the␠a,␠which␠a␠a␠a␠series␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠which␠aired␠on|,|␠the|␠a|,|1 1 1 1
2|␠which␠network?↵Answer|␠which|␠a|␠a|␠a|1 1 1 1
3|:↵↵The␠show␠aired|␠series|␠a|␠a|,|1 1 1 1

 offplan mate,., · ␠can␠he␠what␠what · ␠is␠what␠is?↵

 swap ,␠the␠a, · ␠which␠a␠a␠a · ␠series␠a␠a,

 flip ,␠the␠a, · ␠which␠a␠a, · ␠a,␠a,

 cut mate,␠a, · ␠which,␠a, · ␠a,␠a,

## 65 GUM_news_hackers-18 

输入 Some individuals reported that when they are able to reach the site, all they get 

原生 ␠is␠a␠feeling␠of␠being␠trapped,␠unable␠to␠leave.␠This 

原文 ␠is␠a␠message␠stating,␠"The␠word␠scientology␠means␠search

### A8901 ␠is␠to␠is␠the␠site..␠the␠site␠site␠is␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠to|␠is|␠the|4 4 4 4
2|␠being␠trapped,␠unable|␠site|.|.|␠the|3 4 4 1
3|␠to␠leave.␠This|␠site|␠site|␠is|␠the|4 4 4 4

 offplan ␠is␠to␠is␠is · ␠a␠information.␠and · ␠few..␠and

 swap ␠is␠to␠is␠is · ␠a␠site.␠the · ␠site␠that␠is␠the

 cut ␠is␠is␠that. · ␠This.␠of. · ␠what...

### A8902 ␠is␠a␠is␠is.␠but␠that␠the␠site␠a␠site␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠a|␠is|␠is|1 1 1 1
2|␠being␠trapped,␠unable|.|␠but|␠that|␠the|3 1 1 1
3|␠to␠leave.␠This|␠site|␠a|␠site|␠the|3 3 3 1

 offplan ␠is␠a␠is␠is · .␠but␠that, · ␠and␠they.,

 swap ␠is␠a␠is␠is · .␠but␠that␠the · ␠site␠a␠a␠the

 cut ␠is␠is,␠is · ␠a␠issite, · ␠and␠site,,

### B8901 ␠is␠that␠to␠they␠are␠to␠to␠they␠have␠they␠to␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠that|␠to|␠they|4 4 4 4
2|␠being␠trapped,␠unable|␠are|␠to|␠to|␠they|4 4 4 4
3|␠to␠leave.␠This|␠have|␠they|␠to|␠they|4 4 4 4

 offplan ␠is␠that␠is␠is · ..,␠and · ␠they␠other␠is␠said

 swap ␠is␠that␠to␠they · ␠are␠to␠to␠they · ␠have␠they␠to␠they

 flip ␠is␠that␠to␠they · ␠are␠to␠to␠they · ␠have␠they␠to␠they

 cut ␠is␠that␠that␠they · ␠are␠they␠the␠they · ␠they␠they␠the␠they

### B8902 ␠is␠the,␠a.␠of,␠they,␠they,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠the|,|␠a|2 1 1 1
2|␠being␠trapped,␠unable|.|␠of|,|␠they|2 1 1 1
3|␠to␠leave.␠This|,|␠they|,|␠they|2 1 1 1

 offplan ␠is␠the␠is␠They · ␠are␠the␠have␠but · ↵↵␠The␠but␠But

 swap ␠is␠they␠they␠they · ␠they␠a,␠they · ␠they␠they,␠they

 flip ␠is␠the,␠a · .␠of,␠they · ,␠they,␠they

 cut ␠is␠they,␠and · ␠they,,␠of · ␠they,,␠of

### C8901 ␠is␠the␠their␠their␠their␠their␠their␠and␠the␠other␠their␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠the|␠their|␠their|2 2 2 2
2|␠being␠trapped,␠unable|␠their|␠their|␠their|␠and|2 2 2 2
3|␠to␠leave.␠This|␠the|␠other|␠their|␠and|2 1 2 2

 offplan ␠is␠is␠their␠and · ␠the.␠the␠and · ␠the␠the␠the␠and

 swap ␠is␠the␠their␠their · ␠site␠their␠their␠and · ␠the␠their␠their␠and

 flip ␠is␠the␠their␠their · ␠their␠their␠their␠and · ␠the␠other␠their␠and

 cut ␠is␠up␠are, · ␠and,,, · ␠and,,,

### C8902 ␠is␠thes,␠and␠thes,␠and␠thes, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠the|s|,|1 1 1 1
2|␠being␠trapped,␠unable|␠and|␠the|s|,|1 1 1 1
3|␠to␠leave.␠This|␠and|␠the|s|,|1 1 1 1

 offplan ␠is␠a,, · ␠and␠a,, · ␠and␠a␠a␠The

 swap ␠is␠as, · ␠and␠the,, · ␠they␠thes,

 flip ␠is␠thes, · ␠and␠thes, · ␠and␠thes,

 cut ␠is␠iss, · ␠and␠ands␠members · ␠of,s␠members

### D8901 ␠is␠the␠the␠and␠the,␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠the|␠the|␠and|1 1 1 1
2|␠being␠trapped,␠unable|␠the|,|␠the|␠the|1 1 1 1
3|␠to␠leave.␠This|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠is␠the␠and␠and · ␠the␠same␠but␠and · ␠the.␠and␠and

 swap ␠is␠the␠the␠and · ␠the,␠the␠the · ␠the␠the␠the␠the

 flip ␠is␠the␠the␠and · ␠the,␠the␠the · ␠the␠the␠the␠the

 cut ␠is␠the␠are, · ␠and,,, · ␠and,.,

### D8902 ␠is␠is␠they␠of␠a␠site␠they␠of␠a␠but␠they␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠is|␠they|␠of|4 1 1 1
2|␠being␠trapped,␠unable|␠a|␠site|␠they|␠of|3 3 1 1
3|␠to␠leave.␠This|␠a|␠but|␠they|␠of|1 1 1 1

 offplan ␠is␠a␠they␠is · ␠not␠a␠they␠to · ␠them␠They␠they␠them

 swap ␠is␠is␠they␠of · ␠a␠they␠they␠of · ␠a␠but␠they␠of

 flip ␠is␠is␠they␠of · ␠a␠site␠they␠of · ␠a␠but␠they␠of

 cut ␠is␠is␠they␠are · ␠not␠they␠they␠of · ␠they␠they␠they␠of

### E8901 ␠is␠and␠the␠the␠site␠the␠the␠the␠site␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠and|␠the|␠the|2 3 1 1
2|␠being␠trapped,␠unable|␠site|␠the|␠the|␠the|3 3 1 3
3|␠to␠leave.␠This|␠site|␠the|␠the|␠the|3 1 1 1

 offplan ␠is␠to,␠to · ,␠and␠the␠and · .␠and.␠the

 swap ␠is␠and␠the␠the · ␠site␠the␠the␠the · ␠site␠the␠the␠the

 flip ␠is␠and␠the␠the · ␠site␠and␠the␠the · ␠site␠the␠the␠the

 cut ␠is␠and,␠of · ␠and␠and.. · ␠What␠and..

### E8902 ␠is␠to␠a,␠b␠a␠a,␠b␠and␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠feeling␠of|␠is|␠to|␠a|,|1 1 1 1
2|␠being␠trapped,␠unable|␠b|␠a|␠a|,|1 1 1 1
3|␠to␠leave.␠This|␠b|␠and|␠a|␠a|1 1 1 1

 offplan ␠is␠a␠a, · ␠b␠b␠a, · ␠b␠They␠a␠a

 swap ␠is␠to␠a, · ␠b␠a␠a, · ␠b␠a␠a␠a

 flip ␠is␠to␠a, · ␠b␠a␠a, · ␠b␠a␠a␠a

 cut ␠is,␠a, · ␠and,␠a, · ␠and,␠a,

## 66 GUM_letter_gorbachev-24 

输入 When governments collect the increase in land value that results from the provision of services, they are able to offer services at prices that represent the 

原生 ␠value␠of␠the␠land.␠This␠is␠the␠principle␠of␠land␠value 

原文 ␠marginal␠social␠cost␠of␠these␠services,␠promoting␠efficient␠use␠of␠the

### A8901 ␠value␠value␠of␠the␠services..␠the␠government.␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠value|␠of|␠the|3 4 4 3
2|.␠This␠is␠the|␠services|.|.|␠the|3 4 4 3
3|␠principle␠of␠land␠value|␠government|.|␠of|␠the|3 4 4 4

 offplan ␠value␠value␠of␠the · ␠services␠services.␠the · ␠government␠government␠is␠to

 swap ␠value␠value␠of␠the · ␠services..␠the · ␠government.␠of␠the

 cut ␠value␠advantage␠of␠of · ␠the␠the␠of. · ␠This␠␠of.

### A8902 ␠value␠value␠value␠the␠land␠of␠value␠the␠land␠The␠value␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠value|␠value|␠the|1 1 1 1
2|.␠This␠is␠the|␠land|␠of|␠value|␠the|1 1 1 1
3|␠principle␠of␠land␠value|␠land|␠The|␠value|␠the|1 1 1 1

 offplan ␠value␠value␠value␠value · ␠of␠value␠of␠the · ␠services␠The␠services␠services

 swap ␠value␠higher␠of␠value · ␠and␠services␠services␠the · ␠government␠government␠value␠the

 cut ␠value␠value,, · ␠and,,, · ␠of,,s

### B8901 ␠value␠of␠of␠value..␠to␠the␠land␠to␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠of|␠of|␠value|4 3 4 4
2|.␠This␠is␠the|.|.|␠to|␠the|3 4 4 4
3|␠principle␠of␠land␠value|␠land|␠to|␠of|␠the|3 3 4 4

 offplan ␠value␠of␠of␠value · ...␠the · ␠land..␠property

 swap ␠value␠of␠of␠value · ..␠to␠the · ␠land␠to␠of␠the

 flip ␠value␠of␠of␠value · ..␠to␠the · ␠land␠to␠of␠the

 cut ␠value␠ofo␠price · ␠of␠thato␠the · ␠services␠ofo␠the

### B8902 ␠value␠of␠value␠value.␠the,␠they,␠the,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠of|␠value|␠value|4 2 2 1
2|.␠This␠is␠the|.|␠the|,|␠they|2 1 2 1
3|␠principle␠of␠land␠value|,|␠the|,|␠they|2 1 2 1

 offplan ␠value␠of␠value␠value · .␠The.␠The · .␠value␠value␠government

 swap ␠value␠of␠value␠value · .␠the,␠they · ,␠the,␠they

 flip ␠value␠of␠value␠value · .␠the,␠they · ,␠the,␠they

 cut ␠value␠of,␠of · ␠the␠the,␠of · ␠the␠of,␠of

### C8901 ␠value␠of␠of␠and␠the␠services.␠The␠government␠government␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠of|␠of|␠and|2 1 2 2
2|.␠This␠is␠the|␠the|␠services|.|␠The|2 1 1 2
3|␠principle␠of␠land␠value|␠government|␠government|␠the|␠and|2 1 2 2

 offplan ␠value␠of␠of␠of · ␠the␠services␠the␠The · ␠government␠The␠the␠and

 swap ␠value␠of␠the␠and · ␠the␠services.↵␠and · ␠the␠the.↵␠and

 flip ␠value␠of␠of␠and · ␠the␠services.␠The · ␠government␠is␠the␠and

 cut ␠value␠value␠of␠of · ␠the␠the,. · ␠This...

### C8902 ␠value␠values␠services␠have␠the.␠services␠value␠the␠value␠services 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠value|s|␠services|4 1 1 1
2|.␠This␠is␠the|␠have|␠the|.|␠services|1 1 1 1
3|␠principle␠of␠land␠value|␠value|␠the|␠value|␠services|1 1 1 1

 offplan ␠value␠value␠value’s · ␠market␠The.. · ␠value␠The␠a.

 swap ␠value␠values␠services · ␠have␠the.␠services · ␠value␠the␠value␠services

 flip ␠value␠values␠services · ␠have␠the.␠services · ␠value␠the␠value␠services

 cut ␠value␠values’s · ..s␠services · ..s's

### D8901 ␠value␠the␠value␠the␠the␠the␠the␠The␠government␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠the|␠value|␠the|1 1 1 1
2|.␠This␠is␠the|␠the|␠the|␠the|␠The|1 1 1 1
3|␠principle␠of␠land␠value|␠government|␠the|␠the|␠the|1 1 1 1

 offplan ␠value␠of␠value␠and · ␠the␠the␠the␠and · ␠the␠The␠the␠and

 swap ␠value␠the␠value␠the · ␠the␠the␠the␠The · ␠value␠the␠the␠the

 flip ␠value␠the␠value␠the · ␠the␠the␠the␠The · ␠government␠the␠the␠the

 cut ␠value␠value␠of␠of · ␠the␠the␠the, · ␠the␠the␠of␠of

### D8902 ␠value␠of␠value␠of␠the␠The␠services␠services␠of␠but␠services␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠of|␠value|␠of|4 1 1 1
2|.␠This␠is␠the|␠the|␠The|␠services|␠services|3 4 1 1
3|␠principle␠of␠land␠value|␠of|␠but|␠services|␠of|1 1 1 1

 offplan ␠value␠of␠value␠of · ␠the␠The␠services␠services · ␠are␠The␠They␠are

 swap ␠value␠of␠value␠of · ␠the␠The␠services␠services · ␠of␠but␠services␠of

 flip ␠value␠of␠value␠of · ␠the␠The␠services␠services · ␠of␠but␠services␠of

 cut ␠value␠of␠value␠of · ␠the␠services␠services␠of · ␠the␠the␠the␠of

### E8901 ␠value␠the␠the␠the␠land␠the␠the␠the␠government␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠the|␠the|␠the|3 1 1 1
2|.␠This␠is␠the|␠land|␠the|␠the|␠the|3 1 1 1
3|␠principle␠of␠land␠value|␠government|␠the|␠the|␠the|3 3 1 1

 offplan ␠value␠value␠of␠the · ␠services␠services.␠The · ␠government␠government␠of␠the

 swap ␠value␠the␠the␠the · ␠land␠the␠the␠the · ␠services␠the␠the␠the

 flip ␠value␠the␠the␠the · ␠land␠the␠the␠the · ␠services␠the␠the␠the

 cut ␠value␠of␠of␠of · ␠the␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠value␠of␠a␠value-added.␠a,␠b␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠value␠of␠the␠land|␠value|␠of|␠a|␠value|4 1 1 1
2|.␠This␠is␠the|-added|.|␠a|,|1 1 1 1
3|␠principle␠of␠land␠value|␠b|␠a|␠a|,|1 1 1 1

 offplan ␠value␠of␠value␠value · .␠The␠value. · ␠The␠the.,

 swap ␠value␠of␠a␠value · -added.␠a, · ␠b␠a␠a,

 flip ␠value␠of␠a␠value · -added.␠a, · ␠b␠a␠a,

 cut ␠value␠of␠a␠of · ␠services,␠a, · ␠and,␠a,

## 67 GUM_fiction_pixies-39 

输入 “On the other hand,” I said, “he’s the first super we’ve had 

原生 ␠in␠a␠long␠time.”↵↵Does␠it␠follow␠that␠"I␠said 

原文 ␠who␠keeps␠the␠boiler,␠the␠door␠buzzers,␠and␠the

### A8901 ␠in␠the.␠the␠last..␠the␠last.”↵↵.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠the|.|␠the|4 4 4 4
2|.”↵↵Does␠it␠follow|␠last|.|.|␠the|3 4 4 4
3|␠that␠"I␠said|␠last|.”↵↵|.|␠the|4 4 4 4

 offplan ␠in␠to.”↵↵.”↵↵ · Translate的␠is␠is · ␠the↵↵␠to␠the

 swap ␠in␠the.␠the · ␠last..␠the · ␠last.”↵↵.␠the

 cut ␠in␠this,.”↵↵ · ␠␠:. · ␠A␠␠“.

### A8902 ␠in␠in.”↵↵␠the␠other␠is␠he␠the␠first␠first␠first␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠in|.”↵↵|␠the|3 1 1 1
2|.”↵↵Does␠it␠follow|␠other|␠is|␠he|␠the|3 3 3 1
3|␠that␠"I␠said|␠first|␠first|␠first|␠the|3 1 3 3

 offplan ␠in␠IHe␠the · ␠last␠and.”↵↵.”↵↵ · ␠.␠in␠“␠of

 swap ␠in␠in.”↵↵␠the · ␠last␠is␠he␠the · ␠first␠I␠he␠the

 cut ␠in,.”↵↵. · ␠I␠said,, · ␠“,,,

### B8901 ␠in␠and␠to.”↵↵Does␠have␠to␠what␠mean␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠and|␠to|.”↵↵|3 3 4 4
2|.”↵↵Does␠it␠follow|Does|␠have|␠to|␠what|3 4 4 4
3|␠that␠"I␠said|␠mean|␠to|␠to|␠to|4 3 4 4

 offplan ␠in␠and.”↵↵.”↵↵ · Translate是␠is␠said · ␠to␠I␠the␠the

 swap ␠in␠and␠to.”↵↵ · Does␠have␠to␠what · ␠mean␠to␠to␠have

 flip ␠in␠and␠to.”↵↵ · Does␠have␠to␠what · ␠mean␠to␠to␠be

 cut ␠in␠thato.”↵↵ · Does子o’s · 表示的o的

### B8902 ␠in␠he,␠he’s␠been,␠he’s␠he,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠he|,|␠he|2 1 1 1
2|.”↵↵Does␠it␠follow|’s|␠been|,|␠he|2 1 2 1
3|␠that␠"I␠said|’s|␠he|,|␠he|2 2 2 1

 offplan ␠in␠But”␠but · ␠I␠“␠“␠he · ’s␠been”␠But

 swap ␠in␠he,␠he · ’s␠been,␠he · ’s␠he,␠he

 flip ␠in␠he,␠he · ’s␠been,␠he · ’s␠he,␠he

 cut ␠in␠he,’s · ␠been’s,’s · ␠been’s,’s

### C8901 ␠in.”↵␠the.”↵A.↵the␠the↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|.”↵|␠the|.”↵|2 1 2 1
2|.”↵↵Does␠it␠follow|A|.↵|the|␠the|1 1 1 2
3|␠that␠"I␠said|↵|↵|↵|↵|2 1 1 1

 offplan ␠in␠for.”↵↵␠and · ␠in␠the↵↵␠and · ␠the↵↵↵↵␠The

 swap ␠in.”↵.”↵↵␠and · ↵␠next↵␠the · ␠other␠next↵␠and

 flip ␠in.”↵␠the␠the · ..↵.↵␠I · .␠the␠the␠I

 cut ␠in.”↵↵.”↵↵.”↵↵ · What.↵↵↵↵ · A,↵↵↵↵

### C8902 ␠in␠a␠a’s.”↵↵’s..”␠(␠thes’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠a|␠a|’s|1 1 1 1
2|.”↵↵Does␠it␠follow|.”↵↵|’s|.|.”|1 1 1 1
3|␠that␠"I␠said|␠(|␠the|s|’s|1 1 1 1

 offplan ␠in␠The␠been.”↵↵ · Does␠The↵↵, · ␠The␠be,␠have

 swap ␠in␠a␠a’s · .”↵↵’s..” · ␠(␠thes’s

 flip ␠in␠a␠a’s · .”↵↵’s..” · ␠␠thes’s

 cut ␠ineds’s · ␠history.s’s · ␠history’ss’s

### D8901 ␠in␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠the|␠the|␠and|1 1 1 1
2|.”↵↵Does␠it␠follow|␠the|␠the|␠the|␠the|1 1 1 1
3|␠that␠"I␠said|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠in␠I␠and␠and · ␠I␠years␠and␠and · ␠I.”↵↵␠and␠and

 swap ␠in␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠in␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠in,.”↵↵, · ␠the,,, · ␠the,,,

### D8902 ␠in␠I.”↵↵␠of␠the␠I.↵↵.↵↵.↵↵␠of.↵↵␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|␠I|.”↵↵|␠of|1 3 1 1
2|.”↵↵Does␠it␠follow|␠the|␠I|.↵↵|.↵↵|3 1 1 1
3|␠that␠"I␠said|.↵↵|␠of|.↵↵|␠of|1 1 1 1

 offplan ␠in␠But”?”↵↵ · Does”↵↵’s · ␠work␠mean␠mean␠mean

 swap ␠in␠I.”↵↵␠of · ␠the␠I.↵↵.↵↵ · .↵↵␠of.↵↵␠of

 flip ␠in␠I.”↵↵␠of · ␠the␠I.↵↵.↵↵ · .↵↵␠of.↵↵␠of

 cut ␠in␠I.”↵↵’s · ␠a.., · ␠and↵↵,,

### E8901 ␠in.”↵␠the␠the↵␠of.↵␠the↵␠of↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|␠in|.”↵|␠the|␠the|3 3 1 1
2|.”↵↵Does␠it␠follow|↵|␠of|.↵|␠the|3 3 3 1
3|␠that␠"I␠said|↵|␠of|↵|↵|3 3 1 3

 offplan ␠in.”↵↵.”↵↵␠the · ␠first␠and␠is↵↵ · A␠the␠the␠the

 swap ␠in.”↵␠the␠the · ↵␠of.↵␠the · ↵␠of↵↵

 flip ␠in.”↵␠the␠the · ↵␠of.↵␠the · ↵␠of↵↵

 cut ␠in.”↵.␠of · ␠the␠and.. · ␠of␠of..↵

### E8902 .”↵↵␠and␠a,␠he,␠a,␠the,␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠in␠a␠long␠time|.”↵↵|␠and|␠a|,|1 1 1 1
2|.”↵↵Does␠it␠follow|␠he|,|␠a|,|4 1 1 1
3|␠that␠"I␠said|␠the|,|␠a|,|4 1 1 1

 offplan .”↵↵␠I␠a.”↵↵ · What␠I., · ␠the,,,

 swap .”↵↵␠and␠a, · ␠he,␠a, · ␠the,␠a,

 flip .”↵↵␠and␠a, · ␠he,␠a, · ␠the,␠a,

 cut .”↵↵,␠a, · ␠b,␠a, · ␠b,␠a,

## 68 GUM_academic_implicature-19 

输入 In the current study, the responses from two children were not included because they 

原生 ␠were␠not␠able␠to␠complete␠the␠questionnaire.␠The␠children␠were␠ 

原文 ␠responded␠the␠same␠way␠to␠every␠item␠through␠the␠training␠and␠all

### A8901 ␠were␠not␠were␠the␠same..␠the␠same.␠was. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠not|␠were|␠the|4 4 4 3
2|␠complete␠the␠questionnaire.|␠same|.|.|␠the|3 4 4 3
3|␠The␠children␠were␠|␠same|.|␠was|.|3 4 4 4

 offplan ␠were␠not.␠the · ␠study␠of.␠to · ␠the...

 swap ␠were␠not␠were␠the · ␠same..␠the · ␠same.␠is.

 cut ␠were␠␠that␠to · ␠the.␠to␠to · ␠the␠␠to.

### A8902 ␠were␠unable␠had␠the␠ability␠to␠complete␠the␠study␠study.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠unable|␠had|␠the|3 1 1 1
2|␠complete␠the␠questionnaire.|␠ability|␠to|␠complete|␠the|1 1 1 1
3|␠The␠children␠were␠|␠study|␠study|.|␠the|1 1 1 1

 offplan ␠were␠unable␠had␠the · ␠ability␠to␠to␠to · ␠complete␠The.␠the

 swap ␠were␠unable␠had␠the · ␠ability␠to␠complete␠the · ␠study␠task␠study␠the

 cut ␠were␠were,␠was · ,␠and,, · ␠and,,,

### B8901 ␠were␠to␠were␠were␠not␠to␠to␠and␠the␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠to|␠were|␠were|4 4 4 4
2|␠complete␠the␠questionnaire.|␠not|␠to|␠to|␠and|4 4 4 4
3|␠The␠children␠were␠|␠the|␠to|␠to|␠the|4 4 4 4

 offplan ␠were␠unable␠were␠were · ␠able␠to␠to␠and · ␠to␠to␠were␠were

 swap ␠were␠to␠were␠were · ␠not␠to␠to␠and · ␠the␠to␠to␠the

 flip ␠were␠to␠were␠were · ␠not␠to␠to␠and · ␠the␠to␠to␠the

 cut ␠were␠tos␠were · ␠not␠to␠the␠and · ␠the␠to␠the␠were

### B8902 ␠were␠age,␠age,␠and,␠age.␠age,␠age 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠age|,|␠age|2 1 1 1
2|␠complete␠the␠questionnaire.|,|␠and|,|␠age|2 2 2 1
3|␠The␠children␠were␠|.|␠age|,|␠age|2 1 2 1

 offplan ␠were␠not␠were␠had · ␠been␠been␠been␠a · ␠participant␠to1␠But

 swap ␠were␠age,␠age · ,␠and,␠age · ,␠age,␠age

 flip ␠were␠age,␠age · ,␠and,␠age · .␠age,␠age

 cut ␠were␠were,␠and · ,␠were,␠and · ,␠were,␠and

### C8901 ␠were␠nottheir␠and␠the␠the.␠and␠the␠the.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠not|their|␠and|2 1 1 1
2|␠complete␠the␠questionnaire.|␠the|␠the|.|␠and|1 1 1 2
3|␠The␠children␠were␠|␠the|␠the|.|␠and|2 1 1 2

 offplan ␠were␠unable␠were␠and · ␠were␠were␠were␠The · ␠response␠The␠the␠and

 swap ␠were␠notwere␠and · ␠the␠the.␠and · ␠the␠the.␠and

 flip ␠were␠not␠their␠and · ␠they␠child␠were␠the · ␠only␠their␠their␠The

 cut ␠wereled␠their. · ␠The... · ␠The...

### C8902 ␠were␠a␠a␠were␠not␠and␠a␠members␠of␠the.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠a|␠a|␠were|1 1 1 1
2|␠complete␠the␠questionnaire.|␠not|␠and|␠a|␠members|1 1 1 1
3|␠The␠children␠were␠|␠of|␠the|.|.|1 1 1 1

 offplan ␠were␠a␠a, · ␠and␠the␠a. · ␠The␠the␠a␠were

 swap ␠were␠a␠a␠were · ␠not␠and␠a␠members · ␠of␠the..

 flip ␠were␠a␠a␠were · ␠not␠and.␠members · ␠of␠the..

 cut ␠were␠weres, · ␠and␠weres␠members · ␠were␠weres␠members

### D8901 ␠were␠the␠the␠and␠the␠the␠of␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠the|␠the|␠and|1 1 1 1
2|␠complete␠the␠questionnaire.|␠the|␠the|␠of|␠and|1 1 1 1
3|␠The␠children␠were␠|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠were␠unable␠were␠and · ␠were␠to␠to␠and · ␠were␠to␠and␠and

 swap ␠were␠the␠the␠and · ␠the␠the␠of␠and · ␠the␠the␠the␠the

 flip ␠were␠the␠the␠and · ␠the␠the␠of␠and · ␠the␠the␠the␠the

 cut ␠were␠the␠were, · ␠and,␠of␠de · ,,,,

### D8902 ␠were␠not␠were␠were␠not␠but␠the␠of␠the␠were␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠not|␠were|␠were|1 1 1 1
2|␠complete␠the␠questionnaire.|␠not|␠but|␠the|␠of|1 1 1 1
3|␠The␠children␠were␠|␠the|␠were|␠the|␠of|3 1 1 1

 offplan ␠were␠not␠were␠were · ␠not␠␠children␠were · ␠not␠The␠were␠were

 swap ␠were␠not␠were␠were · ␠not␠but␠the␠of · ␠the␠were␠the␠of

 flip ␠were␠not␠were␠were · ␠not␠but␠the␠of · ␠the␠were␠the␠of

 cut ␠were␠were␠were␠were · ␠not..␠were · ␠were␠were␠were␠were

### E8901 ␠were␠the␠the␠the␠only␠and␠the␠the␠the␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠the|␠the|␠the|3 3 3 3
2|␠complete␠the␠questionnaire.|␠only|␠and|␠the|␠the|3 3 3 3
3|␠The␠children␠were␠|␠the|␠of|␠the|␠the|3 3 3 3

 offplan ␠were␠the␠the␠not · ␠the␠children.␠the · ␠response␠was␠is␠used

 swap ␠were␠the␠the␠the · ␠only␠and␠the␠the · ␠the␠of␠the␠the

 flip ␠were␠the␠the␠the · ␠only␠and␠the␠the · ␠the␠of␠the␠the

 cut ␠were␠and␠of␠of · ␠the␠and.␠of · ␠of␠and..

### E8902 ␠were␠a␠a␠a␠child␠a␠a,␠and␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠were␠not␠able␠to|␠were|␠a|␠a|␠a|1 1 1 1
2|␠complete␠the␠questionnaire.|␠child|␠a|␠a|,|1 1 1 1
3|␠The␠children␠were␠|␠and|␠a|␠a|␠a|1 1 1 1

 offplan ␠were␠unableed␠with · ␠the␠and␠a. · ␠The1.␠the

 swap ␠were␠a␠a␠a · ␠child␠a␠a, · ␠and␠a␠a␠a

 flip ␠were␠a␠a␠a · ␠child␠a␠a, · ␠and␠a␠a␠a

 cut ␠were↵␠a␠a · ␠child↵␠a↵ · ␠not↵␠a↵

## 69 GUM_academic_implicature-3 

输入 We expected that the use of a training session and then the format of the question would guide participants 

原生 ␠to␠the␠right␠answers.␠However,␠the␠format␠of␠the␠question 

原文 ␠towards␠evaluating␠pragmatic␠felicity␠over␠providing␠truth␠value␠judgments,␠and

### A8901 ␠to␠what␠to␠the␠question..␠the␠question..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠what|␠to|␠the|4 4 4 4
2|.␠However,␠the|␠question|.|.|␠the|3 4 4 3
3|␠format␠of␠the␠question|␠question|.|.|␠the|3 4 4 4

 offplan ␠to␠the␠to␠to · ␠the␠question.␠the · ␠format␠to␠of␠to

 swap ␠to␠what␠to␠to · ␠the␠able.␠the · ␠training␠of.↵↵.

 cut ␠to␠to␠the␠to · ␠the␠the␠of. · ␠The.␠of.

### A8902 ␠to␠the␠to␠the␠answer␠the␠of␠the␠question␠question␠question␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠to|␠the|1 1 1 1
2|.␠However,␠the|␠answer|␠the|␠of|␠the|1 1 1 1
3|␠format␠of␠the␠question|␠question|␠question|␠question|␠the|3 1 1 1

 offplan ␠to␠the␠to␠the · ␠answer␠question␠of␠of · ␠the␠Thequestion␠can

 swap ␠to␠the␠to␠the · ␠answer␠what␠of␠the · ␠question␠the␠question␠the

 cut ␠to,,, · ␠and,,, · ␠and,,,

### B8901 ␠to␠the␠to␠to␠the␠question␠to␠the␠answer␠and␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠to|␠to|3 3 4 4
2|.␠However,␠the|␠the|␠question|␠to|␠the|3 4 4 4
3|␠format␠of␠the␠question|␠answer|␠and|␠to|␠the|3 3 4 4

 offplan ␠to␠the.␠and · ␠the␠question.␠the · ␠format␠of.␠question

 swap ␠to␠the␠to␠to · ␠the␠question␠to␠the · ␠answer␠and␠to␠the

 flip ␠to␠the␠to␠to · ␠the␠question␠to␠the · ␠answer␠and␠to␠the

 cut ␠to␠to␠to␠to · ␠the␠too␠the · ␠question␠too␠to

### B8902 ␠to␠the,␠and␠they␠the,␠how␠the␠the,␠how 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|,|␠and|1 1 1 1
2|.␠However,␠the|␠they|␠the|,|␠how|1 1 1 1
3|␠format␠of␠the␠question|␠the|␠the|,|␠how|2 1 1 1

 offplan ␠to␠select␠to␠but · ␠not␠the␠the␠but · .␠But␠format␠But

 swap ␠to␠the,␠and · ␠they␠the,␠how · ␠they␠the,␠how

 flip ␠to␠the,␠and · ␠they␠the,␠how · ␠the␠the,␠how

 cut ␠to␠the,␠of · ␠course,,␠of · ,,,␠of

### C8901 ␠to␠the␠the␠the␠answer␠question␠and␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠the|␠the|2 2 1 2
2|.␠However,␠the|␠answer|␠question|␠and|␠and|2 1 2 2
3|␠format␠of␠the␠question|␠the|␠the|␠the|␠the|2 1 2 2

 offplan ␠to␠the␠to␠and · ␠the␠question␠and␠and · ␠the␠and␠and␠and

 swap ␠to␠the␠their␠the · ␠answer␠question␠the␠and · ␠the␠the␠the␠the

 flip ␠to␠thetheir␠the · ␠best␠understanding␠and␠and · ␠the␠of.␠the

 cut ␠to␠by␠their. · ␠However... · ␠The...

### C8902 ␠to␠the␠to␠life.␠thes's␠format␠thes␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠to|␠life|1 1 1 1
2|.␠However,␠the|.|␠the|s|'s|1 1 1 1
3|␠format␠of␠the␠question|␠format|␠the|s|␠life|1 1 1 1

 offplan ␠to␠a␠a␠to · ␠a␠the␠a. · ␠The␠the␠the␠a

 swap ␠to␠the␠to␠life · .␠thes's · ␠format␠thes␠life

 flip ␠to␠the␠to␠life · .␠thes's · ␠format␠thes␠life

 cut ␠to␠tos␠members · ␠of.s␠members · ␠of␠memberss␠members

### D8901 ␠to␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠the|␠and|1 1 1 1
2|.␠However,␠the|␠the|␠the|␠the|␠the|1 1 1 1
3|␠format␠of␠the␠question|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠to␠the␠to␠and · ␠from␠the␠and␠and · ␠the␠question␠and␠and

 swap ␠to␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠to␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠to␠the␠the␠of · ␠the␠the␠the␠of · ␠the␠the␠the␠of

### D8902 ␠to␠the␠rather␠of␠the␠but␠the␠of␠the␠The␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠rather|␠of|1 1 1 1
2|.␠However,␠the|␠the|␠but|␠the|␠of|3 1 1 1
3|␠format␠of␠the␠question|␠the|␠The|␠the|␠of|3 4 1 1

 offplan ␠to␠the␠how␠to · ␠use␠rather␠rather␠that · ␠to␠but␠the␠to

 swap ␠to␠the␠rather␠of · ␠the␠but␠the␠of · ␠the␠The␠the␠of

 flip ␠to␠the␠rather␠of · ␠the␠but␠the␠of · ␠the␠The␠the␠of

 cut ␠to␠but␠the␠of · ␠the␠the␠the␠to · ␠the␠of␠the␠of

### E8901 ␠to␠the␠the␠the␠answer␠the␠the␠the␠question␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠the|␠the|3 3 3 3
2|.␠However,␠the|␠answer|␠the|␠the|␠the|3 3 3 3
3|␠format␠of␠the␠question|␠question|␠the|␠the|␠the|3 3 3 3

 offplan ␠to␠the␠the␠to · ␠the␠question.␠the · ␠format␠and.␠to

 swap ␠to␠the␠the␠the · ␠answer␠the␠the␠the · ␠question␠the␠the␠the

 flip ␠to␠the␠the␠the · ␠answer␠the␠the␠the · ␠question␠the␠the␠the

 cut ␠to␠and␠of␠of · ␠the␠and.. · ␠of␠of␠of␠of

### E8902 ␠to␠the␠a,␠correct␠the␠a,␠but␠a␠a␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠the␠right␠answers|␠to|␠the|␠a|,|1 1 1 1
2|.␠However,␠the|␠correct|␠the|␠a|,|1 1 1 1
3|␠format␠of␠the␠question|␠but|␠a|␠a|␠the|1 1 1 1

 offplan ␠to␠the␠the␠the · ␠answer␠of␠question, · ␠but␠rather␠the␠the

 swap ␠to␠the␠a, · ␠correct␠the␠a, · ␠but␠a␠a␠a

 flip ␠to␠the␠a, · ␠correct␠the␠a, · ␠but␠a␠a␠the

 cut ␠to␠of␠a, · ␠but,␠a, · ␠or,␠a,

## 70 GUM_voyage_tulsa-38 

输入 Greyhound Bus Lines +1918584-44 

原生 44↵↵#␠How␠to␠Calculate␠the␠Area␠of␠a␠Circle 

原文 28,␠317␠S␠Detroit␠Ave.␠(

### A8901 40↵↵↵↵#↵↵↵↵↵↵#↵↵↵↵↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|↵↵|↵↵|3 3 4 3
2|␠How␠to␠Calculate␠the|#|↵↵|↵↵|↵↵|3 4 4 3
3|␠Area␠of␠a␠Circle|#|↵↵|↵↵|↵↵|3 4 4 3

 offplan 40↵↵↵↵ · #↵↵↵↵↵↵ · #↵↵↵↵↵↵

 swap 40↵↵↵↵ · #↵↵↵↵↵↵ · #↵↵↵↵↵↵

 cut 4␠↵↵↵↵ · #␠:↵↵ · #␠:↵↵

### A8902 40，␠the␠number01␠the␠number␠is␠bus␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|，|␠the|3 1 1 1
2|␠How␠to␠Calculate␠the|␠number|0|1|␠the|1 1 1 1
3|␠Area␠of␠a␠Circle|␠number|␠is|␠bus|␠the|3 1 3 1

 offplan 40↵↵1 · 90Make2 · 00Make↵↵

 swap 40↵↵␠the · ␠␠in␠make␠the · ␠␠␠make␠the

 cut 4↵↵,s · ↵↵␠is.es · ↵↵↵↵.es

### B8901 47␠the␠Bus␠Lines␠to␠to␠Bus␠Lines␠to␠to␠Bus 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|7|␠the|␠Bus|4 4 4 4
2|␠How␠to␠Calculate␠the|␠Lines|␠to|␠to|␠Bus|4 4 4 4
3|␠Area␠of␠a␠Circle|␠Lines|␠to|␠to|␠Bus|4 4 4 4

 offplan 4↵↵↵↵␠Street · :␠␠is␠Avenue · ↵↵↵↵↵↵␠Avenue

 swap 47␠the␠Bus · ␠Lines␠to␠to␠Bus · ␠Lines␠to␠to␠Bus

 flip 47␠the␠Bus · ␠Lines␠to␠to␠Bus · ␠Lines␠to␠to␠Bus

 cut 4的o␠to · 和的o的 · 含义的o的

### B8902 40,␠city,,,␠city␠in,,␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|,|␠city|2 2 2 1
2|␠How␠to␠Calculate␠the|,|,|,|␠city|2 2 2 1
3|␠Area␠of␠a␠Circle|␠in|,|,|␠city|2 2 2 2

 offplan 400␠ · ␠-01␠ · 100␠

 swap 40,␠city · ,,,␠city · ,,,␠city

 flip 40,␠city · ,,,␠city · ␠in,,␠city

 cut 4,,␠County · ,,,␠County · ,,,␠County

### C8901 400↵↵#␠of00000↵↵ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|0|↵↵|2 1 2 2
2|␠How␠to␠Calculate␠the|#|␠of|0|0|1 1 1 1
3|␠Area␠of␠a␠Circle|0|0|0|↵↵|2 1 1 1

 offplan 4↵↵↵↵␠and · ␠the␠the↵↵␠The · ↵↵␠of␠the␠and

 swap 400↵↵ · #↵↵20 · 1000

 flip 400↵↵ · #␠of00 · 1000

 cut 4␠-↵↵↵↵ · What1↵↵↵↵ · What↵↵↵↵↵↵

### C8902 40↵↵,␠,,,,,↵↵,↵↵, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|↵↵|,|1 1 1 1
2|␠How␠to␠Calculate␠the|␠,|,|,|,|1 1 1 1
3|␠Area␠of␠a␠Circle|,↵↵|,|↵↵|,|1 1 1 1

 offplan 44↵↵↵↵ · #␠␠↵↵ · ###␠↵↵↵↵

 swap 40↵↵, · ␠,,,, · ,↵↵,↵↵,

 flip 40↵↵, · ␠,,,, · ,↵↵,↵↵,

 cut 4,s, · 1,s, · 1,s,

### D8901 400␠and␠␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|0|␠and|1 1 1 1
2|␠How␠to␠Calculate␠the|␠|␠the|␠the|␠the|1 1 1 1
3|␠Area␠of␠a␠Circle|␠the|␠the|␠the|␠the|1 1 1 1

 offplan 42↵↵␠and · ␠␠same↵↵␠and · ␠␠and␠and␠and

 swap 400␠and · ␠␠the␠the␠the · ␠the␠the␠the␠the

 flip 400␠and · ␠␠the␠the␠the · ␠the␠the␠the␠the

 cut 4,↵↵␠- · 1,,, · 1,,,

### D8902 401␠of␠the0↵↵␠of␠the0↵↵␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|0|1|␠of|1 1 1 1
2|␠How␠to␠Calculate␠the|␠the|0|↵↵|␠of|1 1 1 1
3|␠Area␠of␠a␠Circle|␠the|0|↵↵|␠of|1 1 1 1

 offplan 40↵↵␠of · ␠the␠but↵↵␠of · ␠the␠↵↵↵↵

 swap 401␠of · ␠the0↵↵␠of · ␠the0↵↵␠of

 flip 401␠of · ␠the0↵↵␠of · ␠the0↵↵␠of

 cut 4↵↵1) · ␠What␠the␠, · ␠␠␠␠

### E8901 411␠the␠␠and␠␠the␠␠the␠␠ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|1|1|␠the|3 3 3 1
2|␠How␠to␠Calculate␠the|␠|␠and|␠|␠the|3 3 1 1
3|␠Area␠of␠a␠Circle|␠|␠the|␠|␠|3 1 1 1

 offplan 4↵↵␠↵↵ · ␠↵↵↵↵↵↵ · ␠↵↵↵↵↵↵

 swap 411␠the · ␠␠and␠␠the · ␠␠the␠␠

 flip 411␠the · ␠␠and␠␠the · ␠␠the␠␠

 cut 4␠␠1 · -␠␠1 · -␠␠1

### E8902 41␠a,␠b␠␠a␠a␠a␠␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|44↵↵#|4|1|␠a|,|1 1 1 1
2|␠How␠to␠Calculate␠the|␠b|␠|␠a|␠a|1 1 1 1
3|␠Area␠of␠a␠Circle|␠a|␠|␠a|,|1 1 1 1

 offplan 41↵↵↵↵ · What␠le↵↵ · What↵↵↵↵,

 swap 41␠a, · ␠␠␠a␠a · ␠a␠␠a,

 flip 41␠a, · ␠b␠␠a␠a · ␠a␠␠a,

 cut 4,␠a, · ␠is,␠a, · ␠a,␠a,

## 71 GUM_textbook_evoethics-19 

输入 This fact, Street claims, gives rise to a dilemma for moral realists concerning the relation of 

原生 ␠moral␠judgments␠to␠the␠world.␠They␠must␠choose␠between␠the␠view 

原文 ␠the␠evolutionary␠forces␠that␠influenced␠our␠moral␠judgments␠and␠the␠moral␠facts

### A8901 ␠the␠to␠to␠the␠to␠to.␠the␠to␠to␠of␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠the|␠to|␠to|␠the|3 4 4 3
2|␠world.␠They␠must|␠to|␠to|.|␠the|3 4 4 3
3|␠choose␠between␠the␠view|␠to|␠to|␠of|␠to|3 4 4 4

 offplan ␠the␠to␠to␠the · ␠to..␠and · ␠the..␠the

 swap ␠the␠to.␠the · ␠to..␠the · ␠to.␠of␠the

 cut ␠the␠(,␠to · ␠the.,. · ␠The.,␠to

### A8902 ␠the␠toto␠the␠the␠toto␠the␠to␠The␠moral␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠the|␠to|to|␠the|3 1 1 1
2|␠world.␠They␠must|␠the|␠to|to|␠the|3 3 1 1
3|␠choose␠between␠the␠view|␠to|␠The|␠moral|␠the|3 1 3 1

 offplan ␠the␠Theto␠to · ␠the␠thethe. · ␠The␠theThe␠the

 swap ␠the␠toto␠the · ␠to␠to␠the␠the · ␠to␠to␠to␠the

 cut ␠the,,es · ␠to␠to,es · .␠moral,es

### B8901 ␠moral␠to␠to␠to␠the.␠to␠the␠to␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠moral|␠to|␠to|␠to|3 4 4 4
2|␠world.␠They␠must|␠the|.|␠to|␠the|4 4 4 4
3|␠choose␠between␠the␠view|␠to|␠to|␠to|␠the|4 4 4 4

 offplan ␠moral␠to␠to␠to · ␠moral..␠and · ␠the␠Street␠is␠Street

 swap ␠moral␠to␠to␠to · ␠the.␠to␠the · .␠to␠to␠the

 flip ␠moral␠to␠to␠to · ␠the.␠to␠the · ␠to␠to␠to␠the

 cut ␠the␠to␠to␠to · ␠the␠to␠to␠to · ␠to␠to␠to␠to

### B8902 ␠moral␠to,␠to,␠moral,␠and.␠the,␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠moral|␠to|,|␠to|2 1 1 1
2|␠world.␠They␠must|,|␠moral|,|␠and|2 1 1 1
3|␠choose␠between␠the␠view|.|␠the|,|␠and|2 1 1 1

 offplan ␠moral␠to␠belief␠ · 1␠The␠But␠But · ␠But␠but␠But␠a

 swap ␠moral␠to,␠to · ,␠moral,␠and · .␠the,␠and

 flip ␠moral␠to,␠to · ,␠moral,␠and · .␠the,␠and

 cut ␠moral␠to,␠and · ␠and␠to,␠and · .␠the,␠of

### C8901 ␠the␠the␠their␠and␠the␠the␠The␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠the|␠the|␠their|␠and|2 1 2 2
2|␠world.␠They␠must|␠the|␠the|␠The|␠and|2 1 2 2
3|␠choose␠between␠the␠view|␠the|␠the|␠the|␠and|2 1 2 2

 offplan ␠moral␠moral␠to␠to · ␠the.␠the␠The · ␠problem␠of␠that␠and

 swap ␠the␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠the␠the␠their␠and · ␠the␠moral␠the␠and · ␠the␠the␠the␠the

 cut ␠the␠and␠to␠to · ␠the... · ␠The..↵

### C8902 ␠moral␠thes’s␠to␠tos’s.␠Thes’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠moral|␠the|s|’s|4 1 1 1
2|␠world.␠They␠must|␠to|␠to|s|’s|1 1 1 1
3|␠choose␠between␠the␠view|.|␠The|s|’s|1 1 1 1

 offplan ␠moral␠The␠to’s · .␠the␠the’s · ␠are␠a␠a’s

 swap ␠moral␠thes’s · ␠to␠tos’s · .␠Thes’s

 flip ␠moral␠thes’s · ␠to␠tos’s · .␠Thes’s

 cut ␠moral␠ands’s · ␠to␠tos’s · ..s’s

### D8901 ␠moral␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠moral|␠the|␠the|␠the|1 1 1 1
2|␠world.␠They␠must|␠the|␠the|␠the|␠the|1 1 1 1
3|␠choose␠between␠the␠view|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠moral␠moral␠andand · ␠moral␠moral␠the␠and · ␠moral␠to␠and␠and

 swap ␠moral␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠moral␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the␠the␠to␠to · .␠the␠of␠of · ␠the␠the␠the␠of

### D8902 ␠moral␠to␠to␠to␠the␠the␠to␠of␠the␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠moral|␠to|␠to|␠to|4 1 3 1
2|␠world.␠They␠must|␠the|␠the|␠to|␠of|3 3 3 1
3|␠choose␠between␠the␠view|␠the|␠to|␠to|␠of|4 3 3 1

 offplan ␠moral␠to␠toism · .␠The␠Theism · ␠of␠a␠isism

 swap ␠moral␠to␠to␠to · ␠the␠the␠to␠of · ␠the␠to␠to␠of

 flip ␠moral␠to␠to␠to · ␠the␠the␠to␠of · ␠the␠to␠to␠of

 cut ␠moral␠to␠the␠to · ␠moral..␠is · ␠is,␠the␠of

### E8901 ␠the␠and␠to␠the␠and␠the␠the␠and.␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠the|␠and|␠to|␠the|2 3 1 2
2|␠world.␠They␠must|␠and|␠the|␠the|␠and|2 3 2 3
3|␠choose␠between␠the␠view|.|␠the|␠the|␠the|3 3 3 3

 offplan ␠moral␠moral␠to␠to · ␠the␠moral.␠the · ␠moral␠moral␠is␠the

 swap ␠the␠and␠to␠the · ␠and␠the␠the␠and · .␠the␠the␠the

 flip ␠the␠and␠to␠the · ␠and␠the␠the␠and · .␠the␠the␠the

 cut ␠the␠to␠to␠to · .␠and.. · ␠.␠of.

### E8902 ␠moral␠and␠a,␠and␠and␠a,␠and␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠moral␠judgments␠to␠the|␠moral|␠and|␠a|,|3 1 1 1
2|␠world.␠They␠must|␠and|␠and|␠a|,|1 1 1 1
3|␠choose␠between␠the␠view|␠and|␠a|␠a|,|1 1 1 1

 offplan ␠moral␠and␠to␠and · ␠the␠the.. · ␠Can␠the␠question␠what

 swap ␠moral␠and␠a, · ␠and␠and␠a, · ␠and␠a␠a,

 flip ␠moral␠and␠a, · ␠and␠and␠a, · ␠and␠a␠a,

 cut ␠moral␠and␠a, · ␠and,␠a, · ␠to.␠a,

## 72 GUM_voyage_tulsa-46 

输入 The streets and avenues are planned on a 1 mile by 1 

原生 ␠mile␠grid.␠If␠the␠first␠street␠is␠at␠the␠origin␠( 

原文 ␠mile␠grid␠system,␠with␠the␠main␠arterials␠running␠on␠each

### A8901 ␠mile␠mile␠grid␠grid.␠The..␠The..␠grid 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠mile|␠grid|␠grid|4 4 4 4
2|␠the␠first␠street␠is|.|␠The|.|.|1 3 4 3
3|␠at␠the␠origin␠(|␠The|.|.|␠grid|3 4 4 4

 offplan ␠mile␠length␠grid␠grid · .␠The.. · ␠The..␠to

 swap ␠mile␠mile␠grid␠grid · .␠The.. · ␠The..␠grid

 cut ␠mile␠line␠grid␠grid · .... · ␠A.␠grid.

### A8902 ␠mile␠grid.␠grid.␠has␠a␠the␠grid␠grid␠by␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠grid|.|␠grid|3 1 3 1
2|␠the␠first␠street␠is|.|␠has|␠a|␠the|1 1 3 1
3|␠at␠the␠origin␠(|␠grid|␠grid|␠by|␠the|3 3 3 1

 offplan ␠mile␠in␠mile. · ␠The0What␠the · ␠␠of␠of␠are

 swap ␠mile␠grid.␠grid · .␠has␠has␠the · ␠␠grid␠a␠the

 cut ␠mile␠mile␠mile␠by · ␠␠square␠mile␠ · 1␠mile␠mile␠

### B8901 ␠mile␠grid␠to␠grid␠the.␠to␠the␠grid.␠of␠city 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠grid|␠to|␠grid|4 4 4 4
2|␠the␠first␠street␠is|␠the|.|␠to|␠the|4 4 4 4
3|␠at␠the␠origin␠(|␠grid|.|␠of|␠city|4 4 4 4

 offplan ␠mile␠grid␠grid␠grid · ␠grid␠grid.␠grid · ␠grid␠grid␠street␠grid

 swap ␠mile␠grid␠to␠grid · ␠the.␠to␠the · ␠nearest␠of␠of␠city

 flip ␠mile␠grid␠to␠grid · ␠the.␠to␠the · ␠grid.␠of␠city

 cut ␠mile␠grid␠that␠grid · ␠of␠theo␠to · ␠grid␠too␠to

### B8902 ␠mile␠grid␠grid␠grid.␠grid␠grid␠grid.␠grid␠grid␠grid 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠grid|␠grid|␠grid|2 2 2 2
2|␠the␠first␠street␠is|.|␠grid|␠grid|␠grid|2 2 2 2
3|␠at␠the␠origin␠(|.|␠grid|␠grid|␠grid|2 2 2 2

 offplan ␠mile␠grid␠grid␠grid · .␠The␠grid␠The · ␠grid0␠is␠streets

 swap ␠mile␠grid␠grid␠grid · .␠grid␠grid␠grid · .␠grid␠grid␠grid

 flip ␠mile␠grid␠grid␠grid · .␠grid␠grid␠grid · .␠grid␠grid␠grid

 cut ␠mile␠mile␠grid␠street · ␠map␠street,␠street · ,␠street␠street␠street

### C8901 ␠mile␠grid␠grid␠grid␠grid␠map.␠map␠grid␠the0. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠grid|␠grid|␠grid|2 1 1 1
2|␠the␠first␠street␠is|␠grid|␠map|.|␠map|2 1 1 1
3|␠at␠the␠origin␠(|␠grid|␠the|0|.|2 1 1 1

 offplan ␠mile␠grid␠grid␠grid · ␠grid␠grid␠grid␠grid · ␠grid␠The␠grid␠grid

 swap ␠mile␠block␠grid2 · .␠the␠the␠and · ␠avenue␠are␠are␠and

 flip ␠mile␠grid0␠grid · .␠square2␠and · ␠the␠streets␠are␠and

 cut ␠mile␠routeide␠grid · .... · ␠The␠the␠are↵↵

### C8902 ␠mile␠of,,␠and0,,␠and0,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠of|,|,|3 1 1 1
2|␠the␠first␠street␠is|␠and|0|,|,|1 1 1 1
3|␠at␠the␠origin␠(|␠and|0|,|,|1 1 1 1

 offplan ␠mile␠block.. · ␠The␠the␠a␠a · ␠␠street␠a␠is

 swap ␠mile␠of,, · ␠and0,, · ␠and0,,

 flip ␠mile␠of,, · ␠and0,, · ␠and0,,

 cut ␠milere␠grid, · ␠withress␠is · ␠reds,

### D8901 ␠mile␠mile␠grid␠grid.␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠mile|␠grid|␠grid|1 1 1 1
2|␠the␠first␠street␠is|.|␠the|␠the|␠and|1 1 1 1
3|␠at␠the␠origin␠(|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠mile.␠grid. · ␠The␠city␠and␠and · ␠the␠streets␠are␠and

 swap ␠mile0␠grid␠grid · .␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠mile␠mile␠grid␠grid · .␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠mile␠mile␠grid, · ␠with␠the␠the, · ␠the␠the␠are␠of

### D8902 ␠mile␠grid␠grid␠of␠squares␠but␠streets␠of␠different␠are␠are␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠grid|␠grid|␠of|3 1 1 1
2|␠the␠first␠street␠is|␠squares|␠but|␠streets|␠of|3 1 1 1
3|␠at␠the␠origin␠(|␠different|␠are|␠are|␠are|3 1 1 1

 offplan ␠mile␠grid␠mile␠are · ␠by␠but␠What␠of · ␠the␠but␠how␠is

 swap ␠mile␠grid␠grid␠of · ␠squares␠but␠streets␠of · ␠different␠are␠are␠are

 flip ␠mile␠grid␠grid␠of · ␠squares␠but␠streets␠of · ␠different␠are␠are␠are

 cut ␠mile␠grid␠mile␠of · ␠streets␠streets.␠of · ␠avenues␠streets␠streets␠of

### E8901 ␠mile␠block..␠␠the␠␠the␠␠the␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠block|.|.|3 3 3 3
2|␠the␠first␠street␠is|␠|␠the|␠|␠the|1 1 1 1
3|␠at␠the␠origin␠(|␠|␠the|␠of|␠of|3 1 1 1

 offplan ␠mile0␠mile␠grid · .␠map.␠map · ....

 swap ␠mile␠block.. · ␠␠the␠␠the · ␠␠the␠of␠of

 flip ␠mile␠block.. · ␠␠the␠␠the · ␠␠the␠of␠of

 cut ␠mile␠block.␠of · ␠the␠and.. · ␠The␠and..

### E8902 ␠mile␠of␠a␠grid.␠of␠a,␠b␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠mile␠grid.␠If|␠mile|␠of|␠a|␠grid|1 1 1 1
2|␠the␠first␠street␠is|.|␠of|␠a|,|1 1 1 1
3|␠at␠the␠origin␠(|␠b|␠a|␠a|␠a|1 1 1 1

 offplan ␠mile␠of␠mile␠grid · .␠The.. · ␠The␠a.␠a

 swap ␠mile␠of␠a␠grid · .␠of␠a, · ␠b␠a␠a␠a

 flip ␠mile␠of␠a␠grid · .␠of␠a, · ␠b␠a␠a␠a

 cut ␠mile␠mile␠a␠grid · ..␠a, · ␠b,␠a,

## 73 GUM_speech_destiny-33 

输入 A new star rises, the star of freedom in the East, 

原生 ␠the␠star␠of␠the␠people,␠the␠star␠of␠the␠people, 

原文 ␠a␠new␠hope␠comes␠into␠being,␠a␠vision␠long␠cherished␠material

### A8901 ␠the␠..␠Can␠what..␠be␠to␠be␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠|.|.|3 3 4 4
2|␠people,␠the␠star|␠Can|␠what|.|.|4 4 4 4
3|␠of␠the␠people,|␠be|␠to|␠be|␠to|3 4 4 4

 offplan ␠the␠first., · ␠Can.␠is␠to · ␠be.?.

 swap ␠the␠.. · ␠Can␠what.. · ␠be␠to␠be␠to

 cut ␠the␠the␠the. · ␠The␠the␠of. · ␠The␠the␠of.

### A8902 ␠the␠the␠the␠the␠star␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠the|␠the|␠the|3 3 3 1
2|␠people,␠the␠star|␠star|␠the|␠the|␠the|3 1 3 1
3|␠of␠the␠people,|␠the|␠the|␠the|␠the|3 3 3 1

 offplan ␠the␠star,␠of · ␠the␠revolution., · ␠can,,,

 swap ␠the␠the␠the␠the · ␠star␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the,,, · ␠the,,, · ␠the,,,

### B8901 ␠and␠to␠to␠the␠East␠of␠of␠of␠the␠to␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠and|␠to|␠to|␠the|3 4 4 4
2|␠people,␠the␠star|␠East|␠of|␠of|␠of|4 4 4 4
3|␠of␠the␠people,|␠the|␠to|␠the|␠the|4 4 4 4

 offplan ␠and␠star,’s · ␠star␠of,␠is · ␠a␠the,␠the

 swap ␠and␠to␠to␠the · ␠East␠of␠of␠of · ␠the␠to␠the␠the

 flip ␠and␠to␠to␠the · ␠East␠of␠of␠of · ␠the␠to␠the␠the

 cut ␠and␠theo␠to · ␠the␠the␠the␠the · ␠the␠to␠the␠the

### B8902 ␠and␠star,␠the␠star␠the,␠the␠star␠the,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠and|␠star|,|␠the|2 2 2 2
2|␠people,␠the␠star|␠star|␠the|,|␠the|2 2 2 2
3|␠of␠the␠people,|␠star|␠the|,|␠the|2 2 2 2

 offplan ␠and␠star,␠but · ␠star␠star,␠the · ␠star␠of␠star␠But

 swap ␠and␠star,␠the · ␠star␠the,␠the · ␠star␠the,␠the

 flip ␠and␠star,␠the · ␠star␠the,␠the · ␠star␠the,␠the

 cut ␠and,,␠of · ␠course,,␠of · ␠the,,␠of

### C8901 ␠the␠light␠the␠the␠sun␠of␠the␠and␠the␠world␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠light|␠the|␠the|2 1 2 2
2|␠people,␠the␠star|␠sun|␠of|␠the|␠and|3 1 2 2
3|␠of␠the␠people,|␠the|␠world|␠the|␠the|3 1 2 2

 offplan ␠the␠star␠the␠the · ␠sun␠of␠the␠and · ␠the␠the␠the␠the

 swap ␠the␠light␠the␠the · ␠world␠of␠the␠and · ␠the␠the␠the␠the

 flip ␠the␠light␠the␠the · ␠sun␠of␠the␠and · ␠the␠light␠the␠the

 cut ␠the,␠the, · ␠the␠of␠the, · ␠the␠of␠the,

### C8902 ␠the␠a␠a's,␠the,,␠the␠the,'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠a|␠a|'s|1 1 1 1
2|␠people,␠the␠star|,|␠the|,|,|1 1 1 1
3|␠of␠the␠people,|␠the|␠the|,|'s|1 1 1 1

 offplan ␠the␠a␠a, · ␠and␠the␠the, · ␠a␠the␠a,

 swap ␠the␠a␠a's · ,␠the,, · ␠the␠the,'s

 flip ␠the␠a␠a's · ,␠the,, · ␠the␠the,'s

 cut ␠theress, · ␠theress, · ␠the␠thes,

### D8901 ␠the␠first␠the␠the␠first␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠first|␠the|␠the|1 1 1 1
2|␠people,␠the␠star|␠first|␠the|␠the|␠the|1 1 1 1
3|␠of␠the␠people,|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠the␠first␠the␠and · ␠the␠of␠the␠the · ␠of␠The␠the␠and

 swap ␠the␠first␠the␠the · ␠first␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠the␠first␠the␠the · ␠first␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠the,,, · ␠the,␠of␠of · ␠the,,,

### D8902 ␠the␠the␠the␠of␠the␠but␠the␠of␠the␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠the|␠the|␠of|4 3 1 1
2|␠people,␠the␠star|␠the|␠but|␠the|␠of|3 1 1 1
3|␠of␠the␠people,|␠the|␠but|␠the|␠of|3 3 1 1

 offplan ␠the␠star␠The␠of · ␠the␠freedom,␠of · ␠the␠but␠The␠of

 swap ␠the␠the␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 flip ␠the␠the␠the␠of · ␠the␠but␠the␠of · ␠the␠but␠the␠of

 cut ␠the␠the␠the␠of · ␠the␠of,␠of · ␠the␠of,␠of

### E8901 ␠and␠the␠the␠the␠star␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠and|␠the|␠the|␠the|1 1 1 1
2|␠people,␠the␠star|␠star|␠the|␠the|␠the|3 1 1 1
3|␠of␠the␠people,|␠the|␠the|␠the|␠the|3 3 1 1

 offplan ␠the␠star␠the␠the · ␠sun␠and␠the␠the · ␠moon␠moon.␠the

 swap ␠and␠the␠the␠the · ␠star␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠and␠the␠the␠the · ␠star␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠and␠and␠of, · ␠and␠and␠of␠of · ␠the␠and,.

### E8902 ␠the␠the␠a,␠the␠the␠a,␠the␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠the␠star␠of␠the|␠the|␠the|␠a|,|4 1 1 1
2|␠people,␠the␠star|␠the|␠the|␠a|,|1 1 1 1
3|␠of␠the␠people,|␠the|␠the|␠a|,|1 1 1 1

 offplan ␠the1␠the, · ␠the␠the␠the, · ␠the␠the.,

 swap ␠the␠the␠a, · ␠the␠the␠a, · ␠the␠the␠a,

 flip ␠the␠the␠a, · ␠the␠the␠a, · ␠the␠the␠a,

 cut ␠the␠the␠a, · ␠the,␠a, · ␠the,␠a,

## 74 GUM_podcast_pandemic-32 

输入 But in general, most researchers have said it will take as 

原生 ␠long␠as␠10␠years␠to␠develop␠a␠vaccine␠for␠a 

原文 ␠much␠as␠18␠months,␠even␠with␠a␠crash␠program

### A8901 ␠long␠to,␠as␠it␠other,␠to␠develop␠able.. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠to|,|␠as|3 4 4 3
2|0␠years␠to␠develop|␠it|␠other|,|␠to|3 3 4 4
3|␠a␠vaccine␠for␠a|␠develop|␠able|.|.|3 4 4 3

 offplan ␠long␠,␠as · ␠the␠other,␠The · ␠other␠to.␠The

 swap ␠long␠to,␠as · ␠it␠other,␠to · ␠develop␠able..

 cut ␠long␠as␠as␠to · ␠be␠the␠to. · ␠↵␠␠of␠to

### A8902 ␠long␠years␠years␠years␠to␠to␠but␠the␠the␠to␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠years|␠years|␠years|3 1 1 1
2|0␠years␠to␠develop|␠to|␠to|␠but|␠the|1 1 1 1
3|␠a␠vaccine␠for␠a|␠the|␠to|␠make|␠the|3 1 3 1

 offplan ␠long␠fewyears0 · 00make␠the · ␠study␠to␠finish␠the

 swap ␠long␠years␠years␠years · ␠to␠to␠make␠it · ␠a␠to␠make␠the

 cut ␠long␠,as · ␠the␠few,, · ␠as,,,

### B8901 ␠long␠to␠to␠the␠end␠to␠to␠the␠end␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠to|␠to|␠the|3 3 4 4
2|0␠years␠to␠develop|␠end|␠to|␠to|␠the|3 4 4 4
3|␠a␠vaccine␠for␠a|␠end|␠to|␠to|␠the|4 4 4 4

 offplan ␠long␠,␠a · ␠year␠to␠to␠will · ␠to␠and␠to␠the

 swap ␠long␠to␠to␠the · ␠end␠to␠to␠the · ␠end␠to␠to␠the

 flip ␠long␠to␠to␠the · ␠end␠to␠to␠the · ␠end␠to␠to␠the

 cut ␠long␠too␠to · ␠be␠too␠to · ␠be␠too␠to

### B8902 ␠long␠years,␠many␠years␠the␠years␠will␠it␠it,␠many 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠years|,|␠many|2 2 1 1
2|0␠years␠to␠develop|␠years|␠the|␠years|␠will|2 1 1 1
3|␠a␠vaccine␠for␠a|␠it|␠it|,|␠many|2 1 1 1

 offplan ␠long␠a␠long␠years · ␠to␠be␠to␠to · ␠be␠to␠to␠But

 swap ␠long␠years,␠many · ␠years␠the␠years␠will · ␠it␠it,␠many

 flip ␠long␠years,␠many · ␠years␠the␠years␠will · ␠it␠to,␠many

 cut ␠long,,'s · ,,,'s · ,,,␠and

### C8901 ␠long␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠the|␠the|␠and|2 2 2 2
2|0␠years␠to␠develop|␠the|␠the|␠the|␠and|1 1 2 2
3|␠a␠vaccine␠for␠a|␠the|␠the|␠the|␠the|1 1 2 2

 offplan ␠long␠a␠the␠as · ␠␠to␠the␠and · ␠the␠to␠the␠and

 swap ␠long␠the␠the␠and · ␠the␠the␠and␠and · ␠the␠next␠the␠and

 flip ␠long␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠the

 cut ␠long␠of,, · ␠and,,, · ␠and,,,

### C8902 ␠long␠a,'s␠as␠the␠to␠life␠to␠thes␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠a|,|'s|1 1 1 1
2|0␠years␠to␠develop|␠as|␠the|␠to|␠life|1 1 1 1
3|␠a␠vaccine␠for␠a|␠to|␠the|s|␠life|1 1 1 1

 offplan ␠long␠a␠a␠to · ␠a␠a␠a␠to · ␠a␠a␠a␠to

 swap ␠long␠a,'s · ␠as␠the␠to␠life · ␠to␠thes␠life

 flip ␠long␠a,'s · ␠as␠the␠to␠life · ␠to␠thes␠life

 cut ␠long,s's · ,␠wills, · ␠and,s's

### D8901 ␠long␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠the|␠the|␠the|1 1 1 1
2|0␠years␠to␠develop|␠the|␠the|␠the|␠the|1 1 1 1
3|␠a␠vaccine␠for␠a|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠long␠a␠a␠a · ␠year␠to␠and␠and · ␠a␠researchers␠and␠and

 swap ␠long␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠long␠the␠the␠the · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠long␠the␠years␠of · ␠to␠the␠the, · ␠the␠the␠the␠of

### D8902 ␠long␠a␠years␠of␠research␠but␠to␠to␠find␠to␠to␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠a|␠years|␠of|3 3 1 1
2|0␠years␠to␠develop|␠research|␠but|␠to|␠to|3 1 1 1
3|␠a␠vaccine␠for␠a|␠find|␠to|␠to|␠it|3 1 1 1

 offplan ␠long␠as␠years␠to · ␠get␠end␠The␠have · ␠a␠a␠the␠to

 swap ␠long␠a␠years␠of · ␠research␠but␠to␠to · ␠find␠to␠to␠it

 flip ␠long␠a␠years␠of · ␠research␠but␠to␠to · ␠find␠to␠to␠it

 cut ␠long␠years␠years␠years · ␠to␠years␠years␠say · ␠to␠years␠years␠to

### E8901 ␠long␠the␠␠the␠␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠the|␠|␠the|3 1 1 3
2|0␠years␠to␠develop|␠|␠the|␠the|␠the|3 1 1 1
3|␠a␠vaccine␠for␠a|␠the|␠the|␠the|␠the|3 3 1 3

 offplan ␠long␠as,␠ · 1␠and␠␠ · 2␠to␠␠

 swap ␠long␠the␠␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠long␠the␠␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠long␠and␠of␠of · ␠the␠and␠of␠to · ␠the␠and␠of␠of

### E8902 ␠long␠a␠a,␠a␠a␠a,␠a␠to␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠long␠as␠1|␠long|␠a|␠a|,|1 1 1 1
2|0␠years␠to␠develop|␠a|␠a|␠a|,|1 1 1 1
3|␠a␠vaccine␠for␠a|␠a|␠to|␠a|␠a|1 1 1 1

 offplan ␠long␠to␠a␠as · ␠it␠to␠a␠to · ␠a␠a␠a␠a

 swap ␠long␠a␠a, · ␠a␠a␠a, · ␠a␠a␠a␠a

 flip ␠long␠a␠a, · ␠a␠a␠a, · ␠a␠a␠a␠a

 cut ␠long␠of␠a, · ␠uh,␠a, · ␠uh,␠a,

## 75 GUM_podcast_pandemic-58 

输入 You know, frequently it starts, um, basically in Petri dishes where you put in, uh samples of 

原生 ␠bacteria,␠and␠you␠put␠them␠in␠a␠medium,␠and␠you 

原文 ␠the␠virus␠and␠then␠add␠a␠candidate␠and,␠you␠know,

### A8901 ␠bacteria␠bacteria,,␠and,,,␠and␠you,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠bacteria|,|,|3 3 4 3
2|␠put␠them␠in␠a|␠and|,|,|,|3 4 4 4
3|␠medium,␠and␠you|␠and|␠you|,|␠the|4 3 4 4

 offplan ␠bacteria␠bacteria,␠and · ␠you␠then,␠you · ␠put␠them␠them␠you

 swap ␠bacteria␠bacteria,␠the · ␠bacteria,,␠the · ␠bacteria,,␠the

 cut ␠bacteria,␠of␠bacteria · ,,,, · ␠and,␠of,

### A8902 ␠bacteria␠cells␠cells␠cells,␠and␠you␠you␠put␠put␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠cells|␠cells|␠cells|4 1 1 1
2|␠put␠them␠in␠a|,|␠and|␠you|␠you|1 1 1 1
3|␠medium,␠and␠you|␠put|␠put|␠you|␠you|3 1 1 1

 offplan ␠bacteria␠bacteria,␠cells · ,␠cells␠cells␠you · ,␠You,␠you

 swap ␠bacteria␠bacteria␠cells␠cells · ,␠You␠you␠the · ,␠put␠put␠you

 cut ␠bacteria␠cells,, · ␠and,,s · ,␠cells␠cells,

### B8901 ␠bacteria␠bacteria,␠bacteria,␠and,␠bacteria,,,␠bacteria 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠bacteria|,|␠bacteria|4 4 4 4
2|␠put␠them␠in␠a|,|␠and|,|␠bacteria|4 4 4 4
3|␠medium,␠and␠you|,|,|,|␠bacteria|4 4 4 4

 offplan ␠bacteria␠bacteria,␠bacteria · ,␠and,␠bacteria · ,,,␠bacteria

 swap ␠bacteria␠bacteria,␠bacteria · ,␠and,␠bacteria · ,,,␠bacteria

 flip ␠bacteria␠bacteria,␠bacteria · ,␠and,␠bacteria · ,,,␠bacteria

 cut ␠bacteria-s␠bacteria · ,␠that␠that␠bacteria · ,␠that␠that␠bacteria

### B8902 ␠bacteria␠you,␠you,␠you,␠you,␠you,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠you|,|␠you|2 1 1 1
2|␠put␠them␠in␠a|,|␠you|,|␠you|1 1 1 1
3|␠medium,␠and␠you|,|␠you|,|␠you|2 1 1 1

 offplan ␠bacteria0␠bacteria␠bacteria · ,0,␠then · ␠you␠you,␠then

 swap ␠bacteria␠you,␠you · ,␠you,␠you · ,␠you,␠you

 flip ␠bacteria␠you,␠you · ,␠you,␠you · ,␠you,␠you

 cut ␠bacteria␠cells,␠cells · ,␠cells,␠cells · ,␠cells,␠cells

### C8901 ␠bacteria␠cells␠your␠and␠you␠your␠the␠and␠your␠your␠your␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠cells|␠your|␠and|2 1 2 2
2|␠put␠them␠in␠a|␠you|␠your|␠the|␠and|2 1 2 2
3|␠medium,␠and␠you|␠your|␠your|␠your|␠and|2 2 2 2

 offplan ␠bacteria␠bacteria␠and␠and · ␠you␠you␠you␠and · ␠you␠culture␠the␠and

 swap ␠bacteria␠bacteria␠and␠and · ␠you␠other␠the␠and · ␠the␠your␠the␠and

 flip ␠bacteria␠cells␠your␠and · ␠you␠your␠your␠and · ␠your␠your␠your␠and

 cut ␠bacteria␠cells,, · ␠and␠your,, · ␠you␠your␠the,

### C8902 ␠bacteria␠cells,,␠and␠and,,␠you␠you,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠cells|,|,|1 1 1 1
2|␠put␠them␠in␠a|␠and|␠and|,|,|1 1 1 1
3|␠medium,␠and␠you|␠you|␠you|,|,|1 1 1 1

 offplan ␠bacteria␠bacteria␠bacteria, · ␠and␠you,, · ␠you␠a,,

 swap ␠bacteria␠cells,, · ␠and␠and,, · ␠you␠you,,

 flip ␠bacteria␠cells,, · ␠and␠and,, · ␠you␠you,,

 cut ␠bacteria,,␠cells · ,␠cells,, · ␠and␠cells,,

### D8901 ␠bacteria␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠the|␠the|␠and|4 1 1 1
2|␠put␠them␠in␠a|␠the|␠the|␠the|␠and|4 1 1 1
3|␠medium,␠and␠you|␠the|␠the|␠the|␠and|3 1 1 1

 offplan ␠bacteria␠bacteria␠and␠and · ␠you␠the␠and␠and · ␠you␠the␠and␠and

 swap ␠bacteria␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠bacteria␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 cut ␠bacteria,␠cells, · ␠and,␠of, · ␠uh,␠of␠of

### D8902 ␠bacteria␠bacteria␠bacteria␠of␠different␠you␠bacteria␠of␠different␠different␠different␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠bacteria|␠bacteria|␠of|3 3 3 1
2|␠put␠them␠in␠a|␠different|␠you|␠bacteria|␠of|3 1 3 1
3|␠medium,␠and␠you|␠different|␠different|␠different|␠of|3 3 3 1

 offplan ␠bacteria␠bacteria␠bacteria␠of · ␠different␠different␠you␠of · ␠different␠different␠different␠of

 swap ␠bacteria␠bacteria␠bacteria␠of · ␠different␠you␠bacteria␠of · ␠different␠different␠different␠of

 flip ␠bacteria␠bacteria␠bacteria␠of · ␠different␠you␠bacteria␠of · ␠different␠different␠different␠of

 cut ␠bacteria␠bacteria␠samples␠of · ␠cells␠bacteria␠bacteria␠of · ␠cells␠bacteria␠bacteria␠of

### E8901 ␠bacteria␠cells␠and␠and␠and␠the␠the␠the␠bacteria␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|␠cells|␠and|␠and|2 3 3 3
2|␠put␠them␠in␠a|␠and|␠the|␠the|␠the|2 3 3 3
3|␠medium,␠and␠you|␠bacteria|␠the|␠the|␠the|2 3 3 3

 offplan ␠bacteria␠bacteria,␠bacteria · ,␠and␠you␠you · ,␠the␠the␠you

 swap ␠bacteria␠cells␠and␠and · ␠and␠the␠the␠the · ,␠the␠the␠the

 flip ␠bacteria␠cells␠and␠and · ␠and␠the␠the␠the · ,␠the␠the␠the

 cut ␠bacteria␠and,, · ␠and␠and,, · ␠and␠and,,

### E8902 ␠bacteria,␠a,␠a␠a␠a,␠uh␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠bacteria,␠and␠you|␠bacteria|,|␠a|,|1 1 1 1
2|␠put␠them␠in␠a|␠a|␠a|␠a|,|1 1 1 1
3|␠medium,␠and␠you|␠uh|␠a|␠a|,|1 1 1 1

 offplan ␠bacteria␠cells,, · ␠and,␠and, · ␠uh,,,

 swap ␠bacteria,␠a, · ␠a␠a␠a, · ␠uh␠a␠a,

 flip ␠bacteria,␠a, · ␠a␠a␠a, · ␠uh␠a␠a,

 cut ␠bacteria,␠a, · ␠bacteria,␠a, · ␠bacteria,␠a,

## 76 GUM_news_expo-8 

输入 Various local fan organizations were there in a charitable capacity, and thousands 

原生 ␠of␠people␠were␠involved␠in␠the␠activities.␠The␠local␠fan␠organizations 

原文 ␠of␠fans␠donned␠costumes,␠many␠of␠which␠they␠themselves␠created

### A8901 ␠of␠the␠were␠the␠poor␠to.,␠The␠the.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠were|␠the|4 3 4 4
2|␠in␠the␠activities.|␠poor|␠to|.|,|3 4 4 4
3|␠The␠local␠fan␠organizations|␠The|␠the|.|␠the|3 4 4 4

 offplan ␠of␠the␠were␠of · ␠the␠group.␠the · ␠group␠of␠is␠to

 swap ␠of␠the␠were␠the · ␠poor␠to.. · ␠The␠the.␠the

 cut ␠of␠th␠of␠of · ␠the␠th␠of␠of · ␠the␠th␠of.

### A8902 ␠of␠the␠donated␠were␠from␠the␠to␠the␠poor␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠donated|␠were|3 1 1 1
2|␠in␠the␠activities.|␠from|␠the|␠to|␠the|1 1 1 1
3|␠The␠local␠fan␠organizations|␠poor|␠of|␠of|␠the|1 1 1 1

 offplan ␠of␠the␠the␠were · ␠in␠the␠in␠the · ␠in␠The␠of␠the

 swap ␠of␠the␠the␠the · ␠were␠were␠were␠the · ␠the␠the␠that␠the

 cut ␠of␠was,a · .␠were␠people, · ␠and,,,

### B8901 ␠of␠that␠were␠were␠in␠to␠to␠the␠charity␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠that|␠were|␠were|4 4 4 4
2|␠in␠the␠activities.|␠in|␠to|␠to|␠the|3 4 4 4
3|␠The␠local␠fan␠organizations|␠charity|␠to|␠to|␠the|4 4 4 4

 offplan ␠of␠the␠the␠were · ␠in␠the.␠the · .␠and␠were␠the

 swap ␠of␠that␠were␠were · ␠in␠to␠to␠the · ␠charity.␠of␠of

 flip ␠of␠that␠were␠were · ␠in␠to␠to␠the · ␠charity␠to␠to␠the

 cut ␠of␠too␠were · ␠raised␠too␠to · ␠the␠too␠to

### B8902 ␠of␠the,␠they␠were␠to,␠they␠were␠to,␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|,|␠they|2 1 1 1
2|␠in␠the␠activities.|␠were|␠to|,|␠they|2 1 1 1
3|␠The␠local␠fan␠organizations|␠were|␠to|,|␠they|2 1 1 1

 offplan ␠of␠the␠of␠donations · ␠were␠The␠donations␠donations · ␠were␠to␠were␠donations

 swap ␠of␠the,␠they · ␠were␠to,␠they · ␠were␠to,␠they

 flip ␠of␠the,␠they · ␠were␠to,␠they · ␠were␠to,␠they

 cut ␠of␠were,␠of · ␠which,,␠of · ␠which␠were,␠of

### C8901 ␠of␠the␠the␠the␠people␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠the|␠the|2 1 2 1
2|␠in␠the␠activities.|␠people|␠the|␠the|␠and|2 1 2 2
3|␠The␠local␠fan␠organizations|␠the|␠the|␠the|␠the|2 1 2 2

 offplan ␠of␠the␠the␠the · ␠people␠to␠the␠and · ␠the␠to␠the␠the

 swap ␠of␠the␠the␠the · ␠people␠the␠the␠and · ␠the␠the␠the␠the

 flip ␠of␠the␠the␠the · ␠people␠of␠the␠and · ␠the␠the␠the␠and

 cut ␠of␠of␠were␠of · ␠the␠the.. · ␠(...

### C8902 ␠of␠thes␠members␠were␠weres,␠and␠thes␠members 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|s|␠members|1 1 1 1
2|␠in␠the␠activities.|␠were|␠were|s|,|1 1 1 1
3|␠The␠local␠fan␠organizations|␠and|␠the|s|␠members|1 1 1 1

 offplan ␠of␠the␠a␠were · ␠in␠in␠in, · ␠and␠the␠a␠was

 swap ␠of␠thes␠members · ␠were␠weres, · ␠and␠memberss␠members

 flip ␠of␠thes␠members · ␠were␠weres, · ␠and␠memberss␠members

 cut ␠of␠weres␠members · ␠were␠weres␠members · ␠of␠weres␠members

### D8901 ␠of␠the␠the␠the␠were␠the␠the␠the␠were␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠the|␠the|1 1 1 1
2|␠in␠the␠activities.|␠were|␠the|␠the|␠the|1 1 1 1
3|␠The␠local␠fan␠organizations|␠were|␠the|␠the|␠the|1 1 1 1

 offplan ␠of␠the␠the␠the · ␠local␠to␠of␠the · ␠local␠to␠to␠the

 swap ␠of␠the␠the␠the · ␠were␠the␠were␠the · ␠were␠the␠the␠the

 flip ␠of␠the␠the␠the · ␠were␠the␠were␠the · ␠were␠the␠the␠the

 cut ␠of␠of␠of, · ␠the␠the␠were␠of · ␠the␠the␠of␠of

### D8902 ␠of␠the␠were␠of␠a␠in␠the␠of␠the␠but␠were␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠were|␠of|1 1 1 1
2|␠in␠the␠activities.|␠a|␠in|␠the|␠of|3 1 1 1
3|␠The␠local␠fan␠organizations|␠the|␠but|␠were|␠of|3 1 1 1

 offplan ␠of␠that␠were␠of · ␠a␠local␠The␠were · ␠of␠a␠they␠of

 swap ␠of␠the␠were␠of · ␠a␠in␠the␠of · ␠the␠but␠were␠of

 flip ␠of␠the␠were␠of · ␠a␠in␠the␠of · ␠the␠but␠were␠of

 cut ␠of␠of␠were␠of · ␠the␠of␠the␠of · ␠the␠of␠were␠of

### E8901 ␠of␠the␠the␠the␠people␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠the|␠the|1 1 1 1
2|␠in␠the␠activities.|␠people|␠the|␠the|␠the|3 1 1 1
3|␠The␠local␠fan␠organizations|␠the|␠the|␠the|␠the|3 1 1 1

 offplan ␠of␠the␠the␠the · ␠people␠the␠the␠the · ␠people␠the␠were␠the

 swap ␠of␠the␠the␠the · ␠people␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠of␠the␠the␠the · ␠people␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠of␠of␠of␠of · ␠the␠were␠were␠of · ␠the␠and␠of␠of

### E8902 ␠of␠the␠a,␠who␠of␠a,␠were␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠people␠were␠involved|␠of|␠the|␠a|,|1 1 1 1
2|␠in␠the␠activities.|␠who|␠of|␠a|,|1 1 1 1
3|␠The␠local␠fan␠organizations|␠were|␠a|␠a|,|1 1 1 1

 offplan ␠of␠the␠a␠were · ␠donating␠to␠a, · ␠which,␠a,

 swap ␠of␠the␠a, · ␠who␠of␠a, · ␠were␠a␠a,

 flip ␠of␠the␠a, · ␠who␠of␠a, · ␠were␠a␠a,

 cut ␠of␠of␠a, · ␠were,␠a, · ␠in,␠a,

## 77 GUM_court_property-42 

输入 Later, the Court goes on to say, "nor does this 

原生 ␠Court␠have␠jurisdiction␠to␠hear␠the␠case␠of␠a␠person␠who␠has 

原文 ␠appeal␠concern␠any␠purported␠right␠to␠use␠public␠sidewalks␠as␠storage␠facilities

### A8901 ␠Court,,␠the␠Court,,␠the␠Court,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|,|,|␠the|3 4 4 3
2|␠hear␠the␠case␠of|␠Court|,|,|␠the|3 4 4 3
3|␠a␠person␠who␠has|␠Court|,|,|␠the|3 4 4 3

 offplan ␠Court␠the,␠the · ␠law␠to,␠the · ␠law,,,

 swap ␠Court,,␠the · ␠Court,,␠the · ␠Court,,␠the

 cut ␠Court␠c␠that␠the · ␠the␠c␠of, · ␠the␠c␠of,

### A8902 ␠Court␠in␠make␠the␠same␠a␠of␠the␠Court␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠in|␠make|␠the|3 3 1 1
2|␠hear␠the␠case␠of|␠same|␠a|␠of|␠the|1 1 1 1
3|␠a␠person␠who␠has|␠Court|␠the|␠the|␠the|1 1 1 1

 offplan ␠Court␠the␠make, · ␠in␠the,␠the · ,␠The,,

 swap ␠Court␠of␠make␠the · ␠decision␠decision␠make␠the · ␠decision␠decision␠decision␠the

 cut ␠Court␠have,a · ␠power␠power,a · ␠right␠to,,

### B8901 ␠Court␠to␠to␠the␠extent␠of␠of␠of␠the␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠to|␠to|␠the|4 3 4 4
2|␠hear␠the␠case␠of|␠extent|␠of|␠of|␠of|4 4 4 4
3|␠a␠person␠who␠has|␠the|␠to|␠to|␠the|4 4 4 4

 offplan ␠case␠the␠law␠case · ,,␠the␠the · ␠law,␠court␠the

 swap ␠Court␠to␠to␠the · ␠extent␠of␠of␠of · ␠the␠to␠to␠the

 flip ␠Court␠to␠to␠the · ␠extent␠of␠of␠of · ␠the␠to␠to␠the

 cut ␠Court␠too␠to · ␠the␠that␠the␠the · o␠ofss

### B8902 ␠Court␠of,␠the␠Court␠the,␠it␠Court␠Court,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠of|,|␠the|4 1 1 1
2|␠hear␠the␠case␠of|␠Court|␠the|,|␠it|4 1 1 1
3|␠a␠person␠who␠has|␠Court|␠Court|,|␠the|2 2 1 1

 offplan ␠Court␠be␠suggest␠be · ␠to␠court␠to␠To · ␠be␠be␠be␠To

 swap ␠Court␠of,␠the · ␠Court␠Court,␠judicial · ␠Court␠Court,␠Court

 flip ␠Court␠of,␠the · ␠Court␠the,␠it · ␠Court␠Court,␠the

 cut ␠Court␠the,␠Court · ,␠the,␠Court · ,,,␠Court

### C8901 ␠Court␠the␠the␠the␠law␠of␠the␠the␠law␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠the|␠the|␠the|2 1 2 2
2|␠hear␠the␠case␠of|␠law|␠of|␠the|␠the|2 1 2 2
3|␠a␠person␠who␠has|␠law|␠of|␠the|␠the|2 1 2 2

 offplan ␠Court␠the␠the␠suggest · ␠that␠that␠that␠that · ␠is␠is␠the␠is

 swap ␠Court␠the␠the␠the · ␠law␠of␠the␠the · ␠law␠of␠the␠the

 flip ␠Court␠the␠the␠the · ␠law␠of␠the␠the · ␠law␠of␠the␠the

 cut ␠Court␠refer␠the␠the · ␠question␠of␠of␠to · ␠the␠the,,

### C8902 ␠Court␠a,'s␠jurisdiction␠the,'s␠jurisdiction␠to␠to's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠a|,|'s|4 1 1 1
2|␠hear␠the␠case␠of|␠jurisdiction|␠the|,|'s|1 1 1 1
3|␠a␠person␠who␠has|␠jurisdiction|␠to|␠to|'s|1 1 1 1

 offplan ␠Court␠a␠provide␠offer · ␠a␠a␠a's · ␠a␠a␠a's

 swap ␠Court␠a,'s · ␠jurisdiction␠the,'s · ␠jurisdiction␠to␠to's

 flip ␠Court␠a,'s · ␠jurisdiction␠the,'s · ␠jurisdiction␠the␠to's

 cut ␠Court,s's · ,,s's · ,,s's

### D8901 ␠Court␠the␠the␠the␠law␠case␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠the|␠the|␠the|1 1 1 1
2|␠hear␠the␠case␠of|␠law|␠case|␠the|␠the|1 1 1 1
3|␠a␠person␠who␠has|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠Court␠the␠rule␠seek · ␠to␠benefit␠to␠to · ␠the␠extent␠the␠the

 swap ␠Court␠the␠the␠the · ␠law␠case␠the␠the · ␠the␠the␠the␠the

 flip ␠Court␠the␠the␠the · ␠law␠case␠the␠the · ␠the␠the␠the␠the

 cut ␠Court,␠the␠of · ␠the,,, · ␠of,␠of,

### D8902 ␠Court␠a␠the␠of␠the␠of␠the␠of␠the␠to␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠a|␠the|␠of|4 3 3 1
2|␠hear␠the␠case␠of|␠the|␠of|␠the|␠of|4 3 3 1
3|␠a␠person␠who␠has|␠the|␠to|␠of|␠of|3 3 3 1

 offplan ␠case␠the␠the␠of · ␠the␠to␠to␠of · ␠the␠The␠the␠of

 swap ␠Court␠a␠the␠of · ␠the␠of␠the␠of · ␠the␠to␠of␠of

 flip ␠Court␠a␠the␠of · ␠the␠of␠the␠of · ␠the␠to␠of␠of

 cut ␠Court␠the␠the␠of · ␠the␠the␠the␠of · ␠the␠of␠the␠of

### E8901 ␠case␠the␠the␠the␠law␠of␠the␠the␠law␠of␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠case|␠the|␠the|␠the|3 1 1 3
2|␠hear␠the␠case␠of|␠law|␠of|␠the|␠the|2 3 1 1
3|␠a␠person␠who␠has|␠law|␠of|␠the|␠the|3 3 1 1

 offplan ␠case␠the␠to␠the · ␠extent␠and␠of␠the · ␠law␠the␠of␠the

 swap ␠case␠the␠the␠the · ␠law␠of␠the␠the · ␠law␠of␠the␠the

 flip ␠case␠the␠the␠the · ␠law␠of␠the␠the · ␠law␠of␠the␠the

 cut ␠case␠of␠of␠of · ␠the␠of␠of␠of · ␠the␠of␠of␠of

### E8902 ␠Court␠the␠law,␠but␠the␠law,␠which␠the␠law, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠Court␠have␠jurisdiction␠to|␠Court|␠the|␠law|,|4 1 1 1
2|␠hear␠the␠case␠of|␠but|␠the|␠law|,|3 1 1 1
3|␠a␠person␠who␠has|␠which|␠the|␠law|,|3 1 1 1

 offplan ␠Court␠the␠law, · ␠but␠the., · ␠which␠the.,

 swap ␠Court␠the␠law, · ␠but␠the␠law, · ␠which␠the␠law,

 flip ␠Court␠the␠law, · ␠but␠the␠law, · ␠which␠the␠law,

 cut ␠Court␠of␠law, · ␠as␠of␠a, · ␠have,␠a,

## 78 GUM_academic_census-2 

输入 Tenured and tenure-track university faculty play a special role in determining the speed and direction 

原生 ␠of␠change␠in␠the␠academic␠world.␠They␠are␠the␠ones␠who 

原文 ␠of␠scientific␠progress,␠both␠directly␠through␠their␠research␠and␠indirectly␠through

### A8901 ␠of␠the␠of␠of␠the..,.↵↵.↵.↵. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠of|3 3 4 3
2|␠academic␠world.␠They|␠the|.|.|,|3 4 4 3
3|␠are␠the␠ones␠who|.↵↵|.↵|.↵|.|3 4 4 3

 offplan ␠of␠the␠of␠of · ␠the..␠space · ↵.↵↵

 swap ␠of␠the␠of␠of · ␠the.., · .↵.↵␠of␠of

 cut ␠of␠b␠of␠of · ␠the.␠in. · ␠The.␠of.

### A8902 ␠of␠the␠of␠of␠the␠research␠in␠the␠university␠The␠University␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠of|1 1 1 1
2|␠academic␠world.␠They|␠the|␠research|␠in|␠the|1 1 1 1
3|␠are␠the␠ones␠who|␠university|␠The|␠University|␠the|1 1 1 1

 offplan ␠of␠the␠of␠the · ␠university␠is.␠of · ␠the␠researched␠are

 swap ␠of␠the␠of␠of · ␠the␠research.␠the · ␠faculty␠The␠of␠the

 cut ␠of␠of,a · ␠university..a · ␠faculty␠facultyua

### B8901 ␠of␠of␠of␠of␠the,␠to␠the␠development␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠of|␠of|␠of|3 3 4 4
2|␠academic␠world.␠They|␠the|,|␠to|␠the|4 3 4 4
3|␠are␠the␠ones␠who|␠development|␠of|␠of|␠of|4 3 4 4

 offplan ␠of␠of.␠of · ␠the␠research.␠and · ␠the␠and.␠and

 swap ␠of␠of␠of␠of · ␠the,␠to␠the · ␠development␠of␠of␠of

 flip ␠of␠of␠of␠of · ␠the,␠to␠the · ␠development␠of␠of␠of

 cut ␠of␠ofus · .soa · ␠is␠theoa

### B8902 ␠of␠the␠of␠faculty.␠the,␠research,␠of,␠faculty 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠faculty|2 1 1 1
2|␠academic␠world.␠They|.|␠the|,|␠research|2 1 2 1
3|␠are␠the␠ones␠who|,|␠of|,|␠faculty|2 1 2 1

 offplan ␠of␠the␠of␠faculty · .␠the↵↵␠faculty · ↵↵␠the␠faculty␠faculty

 swap ␠of␠the␠of␠faculty · .␠and,␠research · ,,,␠faculty

 flip ␠of␠the␠of␠faculty · .␠the,␠research · ,␠of,␠faculty

 cut ␠of␠of,␠University · ␠of.edu,␠University · ␠of␠of,␠University

### C8901 ␠of␠the␠of␠and␠the␠research␠and␠and␠the␠of␠and␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠and|2 2 2 2
2|␠academic␠world.␠They|␠the|␠research|␠and|␠and|2 1 2 2
3|␠are␠the␠ones␠who|␠the|␠of|␠and|␠and|2 1 1 2

 offplan ␠of␠of␠of␠of · ␠the␠development␠the␠and · ␠the␠of␠of␠of

 swap ␠of␠the␠of␠and · ␠the␠research␠and␠and · ␠the␠of␠and␠and

 flip ␠of␠the␠of␠and · ␠the␠research␠the␠and · ␠the␠university␠and␠and

 cut ␠of␠of,, · ␠and.,. · ␠The...

### C8902 ␠of␠the␠of␠faculty␠development␠researchs’s␠development␠Thes␠development 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠faculty|1 1 1 1
2|␠academic␠world.␠They|␠development|␠research|s|’s|1 1 1 1
3|␠are␠the␠ones␠who|␠development|␠The|s|␠development|1 1 1 1

 offplan ␠of␠the␠of␠faculty · ␠development␠the↵’s · ␠faculty␠a␠faculty␠faculty

 swap ␠of␠the␠of␠faculty · ␠development␠researchs’s · ␠development␠outcomess␠development

 flip ␠of␠the␠of␠faculty · ␠development␠researchs’s · ␠development␠outcomess␠development

 cut ␠of␠ofs’s · ␠development.s’s · ␠faculty␠iss␠faculty

### D8901 ␠of␠the␠of␠of␠the␠the␠the␠and␠the␠the␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠of|1 1 1 1
2|␠academic␠world.␠They|␠the|␠the|␠the|␠and|1 1 1 1
3|␠are␠the␠ones␠who|␠the|␠the|␠of|␠the|1 1 1 1

 offplan ␠of␠the␠of␠of · ␠the.␠in␠and · ␠the␠and␠and␠and

 swap ␠of␠the␠of␠of · ␠the␠the␠the␠and · ␠the␠the␠of␠the

 flip ␠of␠the␠of␠of · ␠the␠the␠the␠and · ␠the␠the␠of␠the

 cut ␠of,␠of␠of · ␠the␠the␠the␠of · ␠the␠the␠the␠of

### D8902 ␠of␠the␠of␠of␠the␠and␠the␠of␠the␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠of|␠of|1 3 1 1
2|␠academic␠world.␠They|␠the|␠and|␠the|␠of|3 1 1 1
3|␠are␠the␠ones␠who|␠the|␠of|␠of|␠of|3 1 1 1

 offplan ␠of␠the␠of␠of · ␠the␠of␠in␠in · ␠of␠The↵↵␠of

 swap ␠of␠the␠of␠of · ␠the␠and␠the␠of · ␠the␠the␠of␠of

 flip ␠of␠the␠of␠of · ␠the␠and␠the␠of · ␠the␠of␠of␠of

 cut ␠of␠of␠of, · ␠and,,, · ␠and,.,

### E8901 ␠of␠of␠of␠of␠the␠and␠the␠the␠and␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠of|␠of|␠of|3 1 3 3
2|␠academic␠world.␠They|␠the|␠and|␠the|␠the|3 3 3 3
3|␠are␠the␠ones␠who|␠and|␠of|␠of|␠of|3 3 3 3

 offplan ␠of␠of␠of␠of · ␠the␠research␠research. · ␠The␠and␠faculty␠faculty

 swap ␠of␠of␠of␠of · ␠the␠and␠the␠the · ␠and␠of␠of␠of

 flip ␠of␠of␠of␠of · ␠the␠and␠the␠the · ␠and␠of␠of␠of

 cut ␠of␠of␠of␠of · ␠the␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠of␠the␠a␠of␠the.␠a,␠the␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠of␠change␠in␠the|␠of|␠the|␠a|␠of|1 1 1 1
2|␠academic␠world.␠They|␠the|.|␠a|,|1 1 1 1
3|␠are␠the␠ones␠who|␠the|␠the|␠a|,|1 1 1 1

 offplan ␠of␠the␠of␠of · ␠the␠The., · ␠the..,

 swap ␠of␠the␠a␠of · ␠the.␠a, · ␠the␠the␠a,

 flip ␠of␠the␠a␠of · ␠the.␠a, · ␠the␠the␠a,

 cut ␠of␠of␠a, · ␠the,␠a, · ␠and,␠a,

## 79 GUM_court_carpet-29 

输入 So uh, upon me telling him that, he offered to pay my employees, fill out — he had em fill out W2 forms all of 

原生 ␠a␠sudden.␠I␠was␠like,␠"Well,␠I'm 

原文 ␠em,␠and␠he␠paid␠em,␠to␠lessen␠the␠burden␠of

### A8901 ␠them␠and,,␠and␠he,␠the␠company,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠them|␠and|,|,|3 3 4 4
2|␠was␠like,␠"|␠and|␠he|,|␠the|3 4 4 4
3|Well,␠I'm|␠company|,|,|␠the|3 4 4 4

 offplan ␠them,,, · ␠and␠he,␠and · ␠he␠them␠the␠he

 swap ␠them␠and,␠and · ␠he␠to,␠the · ␠company,,␠the

 cut ␠them,,, · ␠and,,, · ␠and,,.

### A8902 ␠a␠I␠he␠the,␠and␠he␠the,␠and␠he␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠I|␠he|␠the|3 1 1 1
2|␠was␠like,␠"|,|␠and|␠he|␠the|3 1 1 1
3|Well,␠I'm|,|␠and|␠he|␠the|3 1 1 1

 offplan ␠a␠and␠he␠employees · ,␠a␠he␠and · ␠a␠that␠he␠the

 swap ␠a␠I␠he␠the · ,␠and␠he␠the · ,␠and␠he␠the

 cut ␠a,,s · ,␠and␠employees, · ␠and,,,

### B8901 ␠a␠that␠that␠they,␠and␠to␠they,␠to␠to␠they 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠that|␠that|␠they|3 3 4 3
2|␠was␠like,␠"|,|␠and|␠to|␠they|3 3 4 3
3|Well,␠I'm|,|␠to|␠to|␠they|3 3 4 4

 offplan ␠a,,'s · ,␠and,␠tax · ␠forms,␠I␠tax

 swap ␠a␠that␠that␠they · ,␠they␠to␠they · ,␠and␠to␠they

 flip ␠a␠that,␠they · ,␠and␠to␠they · ,␠to␠to␠they

 cut ␠a␠that␠thats · ,␠that␠thats · ,␠that␠that␠that

### B8902 ␠a␠he,␠he␠had␠to,␠he␠had␠to,␠he 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠he|,|␠he|2 1 1 1
2|␠was␠like,␠"|␠had|␠to|,|␠he|2 1 1 1
3|Well,␠I'm|␠had|␠to|,|␠he|2 1 1 1

 offplan ␠them0,␠But · ␠he␠he␠he␠he · ␠did␠been␠was␠been

 swap ␠a␠he,␠he · ␠had␠to,␠he · ␠had␠to,␠he

 flip ␠a␠he,␠he · ␠had␠to,␠he · ␠had␠to,␠he

 cut ␠a,,␠of · ␠them,,␠of · ␠them␠of,␠of

### C8901 ␠them␠his,␠his␠employees␠his␠his␠and␠his␠his␠his␠his 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠them|␠his|,|␠his|2 1 1 2
2|␠was␠like,␠"|␠employees|␠his|␠his|␠and|2 1 1 2
3|Well,␠I'm|␠his|␠his|␠his|␠his|2 1 1 2

 offplan ␠a␠for␠they␠and · ␠all␠and␠and␠and · ␠and␠and␠and␠and

 swap ␠them␠his␠his␠his · ␠employees␠his␠his␠his · ␠his␠his␠his␠his

 flip ␠them␠his,␠his · ␠employees␠his␠his␠his · ␠his␠his␠his␠his

 cut ␠them␠the,, · ␠and␠the,, · ␠and␠the␠the,

### C8902 ␠a␠a,␠income␠tax␠and␠forms␠The␠was␠The␠tax␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠a|,|␠income|1 1 1 1
2|␠was␠like,␠"|␠tax|␠and|␠forms|␠The|1 1 1 1
3|Well,␠I'm|␠was|␠The|␠tax|␠I|1 1 1 1

 offplan ␠a␠the,, · ␠and␠and␠the␠The · ␠they␠the␠form␠was

 swap ␠a␠a,␠income · ␠tax␠and␠forms␠The · ␠was␠The␠tax␠I

 flip ␠a␠a,␠income · ␠tax␠and␠forms␠The · ␠was␠The␠tax␠I

 cut ␠a,s␠income · ␠forms,s␠tax · ␠forms␠formss␠forms

### D8901 ␠a␠the␠the␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠the|␠the|␠and|1 1 1 1
2|␠was␠like,␠"|␠the|␠the|␠the|␠and|1 1 1 1
3|Well,␠I'm|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ␠a,␠and␠and · ␠and,␠and␠and · ␠and␠the␠and␠and

 swap ␠a␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠a␠the␠the␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 cut ␠a␠the␠the, · ␠uh␠the␠the␠of · ␠the␠the␠the␠of

### D8902 ␠a␠he␠the␠of␠the␠but␠the␠of␠the␠and␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠he|␠the|␠of|3 3 3 1
2|␠was␠like,␠"|␠the|␠but|␠the|␠of|3 3 3 1
3|Well,␠I'm|␠the|␠and|␠the|␠of|3 3 3 1

 offplan ␠a␠he␠which's · ␠a␠been␠I␠that · ␠that␠I␠he␠that

 swap ␠a␠he␠the␠of · ␠the␠but␠the␠of · ␠the␠and␠the␠of

 flip ␠a␠he␠the␠of · ␠the␠but␠the␠of · ␠the␠and␠the␠of

 cut ␠a,␠the, · ␠and␠and,, · ␠and,,,

### E8901 ␠a␠and␠the␠the␠the␠and␠the␠the␠and␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠a|␠and|␠the|␠the|2 3 1 1
2|␠was␠like,␠"|␠the|␠and|␠the|␠the|2 1 1 1
3|Well,␠I'm|␠and|␠and|␠the|␠the|2 3 1 1

 offplan ␠a␠and␠and␠the · ␠the␠tax␠the␠the · ␠the␠tax␠the␠the

 swap ␠a␠and␠the␠the · ␠the␠and␠the␠the · ␠and␠and␠the␠the

 flip ␠a␠and␠the␠the · ␠the␠and␠the␠the · ␠and␠and␠the␠the

 cut ␠a␠and,, · ␠and␠and,, · ␠and␠and,,

### E8902 ␠them,␠a,␠and,␠a,␠and␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠sudden.␠I|␠them|,|␠a|,|1 1 1 1
2|␠was␠like,␠"|␠and|,|␠a|,|1 1 1 1
3|Well,␠I'm|␠and|␠a|␠a|,|1 1 1 1

 offplan ␠them,␠a, · ␠and␠a␠a, · ␠and␠a␠a,

 swap ␠them,␠a, · ␠and,␠a, · ␠and␠a␠a,

 flip ␠them,␠a, · ␠and,␠a, · ␠and␠a␠a,

 cut ␠them,␠a, · ␠and,␠a, · ␠and,␠a,

## 80 GUM_whow_chicken-32 

输入 Unlike an opossum, the chicken gives an unconvincing 

原生 ␠performance␠in␠the␠"I'm␠a␠Chicken"␠contest.␠The 

原文 ␠act,␠as␠it␠continues␠to␠blink␠and␠breathe␠in␠an␠obvious

### A8901 ␠performance...␠not␠able␠is␠to␠give␠able␠the␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|.|.|.|4 4 4 4
2|I'm␠a␠Chicken|␠not|␠able|␠is|␠to|3 4 4 4
3|"␠contest.␠The|␠give|␠able|␠the|␠to|4 4 4 4

 offplan ␠performance..␠performance · .... · ␠performance...

 swap ␠performance... · ␠not␠able␠is␠to · ␠give␠able␠the␠to

 cut ␠performance␠.. · ␠The␠␠the␠to · ␠the␠␠the␠to

### A8902 ␠performance␠in␠of␠it's␠a␠make␠the␠most␠to␠it␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠in|␠of|␠it|4 3 3 3
2|I'm␠a␠Chicken|'s|␠a|␠make|␠the|3 1 3 3
3|"␠contest.␠The|␠most|␠to|␠it|␠the|3 3 3 3

 offplan ␠performance␠in␠that␠it · ␠is␠but.␠of · ␠(␠questionWhat↵

 swap ␠performance␠to␠Its␠it · 's␠in␠make␠the · ␠chicken␠a␠to␠it

 cut ␠performance↵↵.. · ␠The␠,s · ␠are␠isss

### B8901 ␠performance␠to␠to␠the␠audience␠that␠of␠the␠following␠it␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠to|␠to|␠the|4 4 4 4
2|I'm␠a␠Chicken|␠audience|␠that|␠of|␠the|4 1 4 4
3|"␠contest.␠The|␠following|␠it|␠to|␠the|4 4 4 4

 offplan ␠performance.␠The␠the · ␠chicken␠in␠of␠chicken · ,␠the␠is␠the

 swap ␠performance␠to␠to␠the · ␠audience.↵␠of␠the · ␠o␠to␠to␠the

 flip ␠performance␠to␠to␠the · ␠audience␠that␠of␠the · ␠following␠to␠to␠the

 cut ␠performance␠to␠the␠the · ␠audience␠tos␠that · ␠it␠thes␠the

### B8902 ␠performance␠to,␠it␠chicken␠the,␠it's␠the,␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠to|,|␠it|2 1 1 1
2|I'm␠a␠Chicken|␠chicken|␠the|,|␠it|2 1 2 1
3|"␠contest.␠The|'s|␠the|,|␠it|2 2 2 1

 offplan ␠performance␠to␠answer␠appearance · .␠of.␠But · ,␠it␠it␠it

 swap ␠performance␠to,␠a · ␠chicken␠the,␠it · 's␠the,␠it

 flip ␠performance␠to,␠it · ␠chicken␠the,␠it · 's␠the,␠it

 cut ␠performanceake,␠of · ␠which␠and,␠of · ␠which␠and,␠and

### C8901 ␠performance␠to␠its␠androg␠role.␠androg␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠to|␠its|␠and|2 1 2 1
2|I'm␠a␠Chicken|rog|␠role|.|␠and|3 1 1 1
3|"␠contest.␠The|rog|␠the|␠the|␠the|2 1 1 2

 offplan ␠performance␠of␠its␠and · rog␠behavior.␠and · rog␠the␠are␠The

 swap ␠performance␠to␠its␠and · rog␠other.␠and · rog␠the␠the␠the

 flip ␠performance␠to␠its␠and · rog␠role.␠and · rog␠the␠the␠the

 cut ␠performance␠of.. · ␠Theow.. · ␠Theow.↵.↵

### C8902 ␠performance␠ofs,␠and␠thes's␠are␠as, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠of|s|,|4 1 1 1
2|I'm␠a␠Chicken|␠and|␠the|s|'s|1 1 1 1
3|"␠contest.␠The|␠are|␠a|s|,|1 1 1 1

 offplan ␠performance␠of␠a␠response · ␠to␠the␠a’s · ..␠a.

 swap ␠performance␠ofs, · ␠and␠as's · ␠is␠as,

 flip ␠performance␠ofs, · ␠and␠thes, · ␠are␠thes,

 cut ␠performance.s, · ␠andress, · ␠and,s,

### D8901 ␠performance␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠the|␠the|␠and|1 1 1 1
2|I'm␠a␠Chicken|␠the|␠the|␠the|␠the|1 1 1 1
3|"␠contest.␠The|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠performance␠to␠response␠and · ␠is␠question␠the␠the · ␠the␠The␠the␠The

 swap ␠performance␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠performance␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠performance,␠to␠of · ␠course␠the␠the, · ␠the,␠of␠of

### D8902 ␠performance,␠a␠of␠a␠but␠the␠of␠a␠of␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|,|␠a|␠of|4 1 1 1
2|I'm␠a␠Chicken|␠a|␠but|␠the|␠of|4 1 1 1
3|"␠contest.␠The|␠a|␠of|␠of|␠of|3 1 1 1

 offplan ␠performance↵↵␠The's · ␠is␠a␠of␠of · ␠a↵↵↵↵␠is

 swap ␠performance,␠a␠of · ␠a␠but␠the␠of · ␠a␠of␠of␠of

 flip ␠performance,␠a␠of · ␠a␠but␠the␠of · ␠a␠of␠of␠of

 cut ␠performance,,, · ␠and,,, · ␠and,,,

### E8901 ␠performance␠the␠the␠the␠␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠the|␠the|␠the|2 3 1 3
2|I'm␠a␠Chicken|␠|␠the|␠the|␠the|3 3 1 1
3|"␠contest.␠The|␠the|␠the|␠the|␠the|3 3 1 1

 offplan ␠performance␠appearance.␠the · ␠chicken␠cock.␠the · ␠chicken␠cock.␠the

 swap ␠performance␠the␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠performance␠the␠the␠the · ␠␠the␠the␠the · ␠the␠the␠the␠the

 cut ,␠of.. · .␠and.. · ␠and␠and␠of.

### E8902 ␠performance␠of␠a,␠but␠a␠a␠a␠chicken␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠performance␠in␠the␠"|␠performance|␠of|␠a|,|1 1 1 1
2|I'm␠a␠Chicken|␠but|␠a|␠a|␠a|1 1 1 1
3|"␠contest.␠The|␠chicken|␠a|␠a|,|1 1 1 1

 offplan ␠performance.␠response, · ␠as␠a.␠a · ␠chicken..,

 swap ␠performance␠of␠a, · ␠but␠a␠a␠a · ␠chicken␠a␠a,

 flip ␠performance␠of␠a, · ␠but␠a␠a␠a · ␠performance␠a␠a,

 cut ␠performance,␠a, · ␠b,␠a, · ␠b,␠a,

## 81 GUM_court_property-68 

输入 The proper process to protect the property at issue is the process that been acknowledged in multiple cases, most 

原生 ␠recently␠in␠the␠case␠of␠the␠United␠States␠v.␠United␠States 

原文 ␠notably␠deOccupy␠Honolulu,␠where␠there␠was␠inventorying,

### A8901 ␠recently␠the,␠the,,,␠the,,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|,|␠the|3 3 4 1
2|␠of␠the␠United␠States|,|,|,|␠the|3 4 4 1
3|␠v.␠United␠States|,|,|,|␠the|3 4 4 1

 offplan ␠recently␠the,␠the · ,,,␠the · ,,,␠the

 swap ␠recently␠the,␠the · ,,,␠the · ,,,␠the

 cut ␠recentlyly␠the, · ␠the␠␠of, · ␠the.␠of.

### A8902 ␠recently␠the␠is␠the␠case␠case␠litigation␠the␠␠The␠property␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|␠is|␠the|1 1 1 1
2|␠of␠the␠United␠States|␠case|␠case|␠litigation|␠the|1 1 1 1
3|␠v.␠United␠States|␠|␠The|␠property|␠the|1 1 1 1

 offplan ␠recently␠the␠The␠the · ␠␠case␠case␠case · .␠the.,

 swap ␠recently␠the␠The␠the · ␠␠case␠case␠the · ␠␠The␠The␠the

 cut ␠recently␠the,, · ␠and␠case,, · ␠and.,,,

### B8901 ␠recently␠the␠to␠the␠court␠of␠of␠of␠of␠the␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|␠to|␠the|4 3 4 4
2|␠of␠the␠United␠States|␠court|␠of|␠of|␠of|4 4 4 4
3|␠v.␠United␠States|␠of|␠the|␠to|␠the|4 4 4 4

 offplan ␠recently␠the␠are␠cases · ␠in␠The,␠v · .␠and.␠and

 swap ␠recently␠the␠to␠the · ␠court␠of␠of␠of · ␠of␠the␠to␠the

 flip ␠recently␠the␠to␠the · ␠court␠of␠of␠of · ␠of␠the␠to␠the

 cut ␠recently␠too␠the · ␠the␠vo␠v · .␠vo␠v

### B8902 ␠recently␠the,␠the,␠the,␠the,␠the,␠court 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|,|␠the|2 1 1 1
2|␠of␠the␠United␠States|,|␠the|,|␠the|2 1 1 1
3|␠v.␠United␠States|,|␠the|,|␠court|2 1 1 1

 offplan ␠recently␠the␠in␠the · ␠case0,␠In · ␠the␠the␠the␠the

 swap ␠recently␠the,␠the · ,␠of,␠the · ,,,␠court

 flip ␠recently␠the,␠the · ,␠the,␠the · ,␠the,␠court

 cut ␠recently␠of,␠of · ␠the,,␠v · .,,␠Court

### C8901 ␠recently␠thethe␠the␠case␠of␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|the|␠the|2 1 1 1
2|␠of␠the␠United␠States|␠case|␠of|␠the|␠and|1 1 2 2
3|␠v.␠United␠States|␠the|␠the|␠the|␠and|1 1 2 2

 offplan ␠recently␠the␠the␠and · ␠the␠The␠the␠The · ␠the␠the␠the␠and

 swap ␠recently␠thethe␠the · ␠case␠of␠the␠and · ␠the␠the␠the␠and

 flip ␠recently␠thethe␠the · ␠case␠of␠the␠and · ␠the␠the␠the␠and

 cut ␠recently␠of,, · ␠and,,, · ␠and,,,

### C8902 ␠recently␠thes␠cases␠of␠the␠the’s␠and␠thes’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|s|␠cases|1 1 1 1
2|␠of␠the␠United␠States|␠of|␠the|␠the|’s|1 1 1 1
3|␠v.␠United␠States|␠and|␠the|s|’s|1 1 1 1

 offplan ␠recently␠the␠cases␠cases · ␠of␠The␠the␠v · .␠the..

 swap ␠recently␠thes␠cases · ␠of␠the␠the’s · ␠and␠thes’s

 flip ␠recently␠thes␠cases · ␠of␠the␠the’s · ␠and␠thes’s

 cut ␠recentlyreds␠cases · .reds’s · ␠case␠hass␠has

### D8901 ␠recently␠the␠the␠the␠case␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|␠the|␠the|1 1 1 1
2|␠of␠the␠United␠States|␠case|␠the|␠the|␠the|1 1 1 1
3|␠v.␠United␠States|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠recently␠the␠the␠the · ␠case␠the␠case␠and · ␠the␠court␠the␠and

 swap ␠recently␠the␠the␠the · ␠case␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠recently␠the␠the␠the · ␠case␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠recently␠the,␠de · ␠,␠of, · ␠and,,,

### D8902 ␠recently␠the␠the␠of␠the␠the␠of␠of␠the␠The␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|␠the|␠of|4 3 1 1
2|␠of␠the␠United␠States|␠the|␠the|␠of|␠of|3 1 1 1
3|␠v.␠United␠States|␠the|␠The|␠of|␠of|3 3 1 1

 offplan ␠recently␠the␠the␠of · ␠the␠a␠in␠in · ␠the␠a␠the␠of

 swap ␠recently␠the␠the␠of · ␠the␠the␠of␠of · ␠the␠The␠of␠of

 flip ␠recently␠the␠the␠of · ␠the␠the␠of␠of · ␠the␠The␠of␠of

 cut ␠recently␠the␠the␠of · ␠the␠of.␠of · ␠the␠of␠of␠of

### E8901 ␠recently␠the␠the␠the␠␠the␠the␠the␠the␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|␠the|␠the|3 1 1 1
2|␠of␠the␠United␠States|␠|␠the|␠the|␠the|2 1 1 1
3|␠v.␠United␠States|␠the|␠and|␠the|␠the|3 3 1 1

 offplan ␠recentlyly,␠the · ␠case␠of␠of␠the · ␠␠city.␠the

 swap ␠recently␠the␠the␠the · ␠␠the␠the␠the · ␠the␠and␠the␠the

 flip ␠recently␠the␠the␠the · ␠␠the␠the␠the · ␠the␠and␠the␠the

 cut ␠recentlyly␠of␠of · ␠the␠and␠of␠of · ␠the␠and.␠of

### E8902 ␠recently␠the␠law,␠and␠the␠a␠the␠court␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠recently␠in␠the␠case|␠recently|␠the|␠law|,|1 1 1 1
2|␠of␠the␠United␠States|␠and|␠the|␠a|␠the|4 1 1 1
3|␠v.␠United␠States|␠court|␠the|␠a|,|1 1 1 1

 offplan ␠recently␠the␠law, · ␠as␠the␠law␠the · ␠property␠the␠law,

 swap ␠recently␠the␠law, · ␠and␠and␠a␠the · ␠court␠the␠a,

 flip ␠recently␠the␠law, · ␠and␠the␠a␠the · ␠court␠the␠a,

 cut ␠recently␠of␠law, · ␠the,␠law, · ␠the,␠law,

## 82 GUM_academic_census-10 

输入 For instance, gender representation in computing is an important issue with broad implications [5], but without a 

原生 ␠clear␠definition␠of␠what␠constitutes␠gender␠representation,␠it␠is␠difficult␠to 

原文 ␠full␠census␠of␠computing␠faculty,␠the␠degree␠of␠inequality␠and␠its

### A8901 ␠clear␠in,.,,.␠the␠definition.␠of. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠in|,|.|3 4 4 3
2|␠constitutes␠gender␠representation,|,|,|.|␠the|3 3 4 3
3|␠it␠is␠difficult␠to|␠definition|.|␠of|.|3 4 4 3

 offplan ␠clear␠in,, · ␠the␠is,, · ␠and␠impossible,␠it

 swap ␠clear␠in,. · ,␠the.␠the · ␠definition.␠of.

 cut ␠clear␠c␠of␠to · ␠what␠c,. · ␠the␠c␠of.

### A8902 ␠clear␠clear,␠the␠issue␠gender␠clear␠the␠issue␠in␠computing␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠clear|,|␠the|1 1 1 1
2|␠constitutes␠gender␠representation,|␠issue|␠gender|␠clear|␠the|1 1 3 1
3|␠it␠is␠difficult␠to|␠issue|␠in|␠computing|␠the|3 1 1 1

 offplan ␠clear␠clearsolution, · ␠the␠isgender␠the · ␠problem␠a␠of␠to

 swap ␠clear␠clear,␠the · ␠issue␠gender␠representation␠the · ␠computing␠in␠computing␠is

 cut ␠clear␠specific,, · ␠the,,, · ␠and,,,

### B8901 ␠clear␠to␠to␠the␠extent␠that␠of␠of␠the␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠to|␠to|␠the|4 4 4 4
2|␠constitutes␠gender␠representation,|␠extent|␠that|␠of|␠of|3 4 4 4
3|␠it␠is␠difficult␠to|␠the|␠to|␠to|␠the|3 4 4 4

 offplan ␠clear.., · ␠can，.␠and · ,，,,

 swap ␠clear␠to␠to␠the · ␠extent␠that␠of␠of · ␠the␠to␠to␠the

 flip ␠clear␠to␠to␠the · ␠extent␠that␠of␠of · ␠the␠to␠to␠the

 cut ␠clear,o␠to · ,␠tooa · ,,oa

### B8902 ␠clear,,␠gender␠representation␠is,␠and,␠is,␠gender 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|,|,|␠gender|4 1 2 1
2|␠constitutes␠gender␠representation,|␠representation|␠is|,|␠and|2 1 2 1
3|␠it␠is␠difficult␠to|,|␠is|,|␠gender|2 1 2 1

 offplan ␠clear.␠clear␠[ · 60]␠gender · ,␠to,␠But

 swap ␠clear,,␠gender · ␠representation␠is,␠and · ,,,␠gender

 flip ␠clear,,␠gender · ␠representation␠is,␠and · ,,,␠gender

 cut ␠clear,,␠of · ,,,␠of · ,,,␠and

### C8901 ␠clear␠in␠the␠and␠a␠of,␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠in|␠the|␠and|2 1 2 2
2|␠constitutes␠gender␠representation,|␠a|␠of|,|␠and|2 1 1 2
3|␠it␠is␠difficult␠to|␠the|␠the|␠the|␠and|2 2 1 2

 offplan ␠clear␠for␠the␠and · ␠a␠of,␠and · ␠a␠for,␠and

 swap ␠clear␠for␠the␠and · ␠the␠of␠the␠and · ␠the␠of.␠and

 flip ␠clear␠for␠the␠and · ␠a␠of,␠the · ␠gender␠the0␠and

 cut ␠clear,,, · ,,,, · ,,,,

### C8902 ␠clear␠clears’s␠definition␠thes’s␠can␠iss’s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠clear|s|’s|4 1 1 1
2|␠constitutes␠gender␠representation,|␠definition|␠the|s|’s|1 1 1 1
3|␠it␠is␠difficult␠to|␠can|␠is|s|’s|1 1 1 1

 offplan ␠clear␠a␠a␠policy · ␠to␠a␠to␠has · ␠been␠a␠been␠has

 swap ␠clear␠clears’s · ␠definition␠thes’s · ␠can␠iss’s

 flip ␠clear␠clears’s · ␠definition␠thes’s · ␠can␠iss’s

 cut ␠clear␠ofs’s · ␠understanding,s’s · ␠representation␠wills’s

### D8901 ␠clear␠the␠the␠the␠definition␠the␠the␠the␠term␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠the|␠the|␠the|3 1 1 1
2|␠constitutes␠gender␠representation,|␠definition|␠the|␠the|␠the|1 1 1 1
3|␠it␠is␠difficult␠to|␠term|␠the|␠the|␠the|1 1 1 1

 offplan ␠clear.␠the␠the · ␠the␠in␠and␠and · ␠and␠the␠and␠and

 swap ␠clear␠the␠the␠the · ␠definition␠the␠the␠the · ␠term␠the␠the␠the

 flip ␠clear␠the␠the␠the · ␠definition␠the␠the␠the · ␠term␠the␠the␠the

 cut ␠clear,␠the␠of · ␠gender␠the␠the␠of · ␠gender␠the␠of␠of

### D8902 ␠clear.␠the␠of␠the␠and␠the␠of␠the␠of␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|.|␠the|␠of|3 1 1 1
2|␠constitutes␠gender␠representation,|␠the|␠and|␠the|␠of|3 1 1 1
3|␠it␠is␠difficult␠to|␠the|␠of|␠the|␠of|3 1 1 1

 offplan ␠clear.1␠in · ␠the.␠structure␠that · ␠is␠The␠The␠should

 swap ␠clear.␠the␠of · ␠the␠and␠the␠of · ␠the␠and␠the␠of

 flip ␠clear.␠the␠of · ␠the␠and␠the␠of · ␠the␠of␠of␠of

 cut ␠clear,,, · ␠and,,, · ␠and,,,

### E8901 ␠clear␠of␠of␠the␠gender␠have␠of␠the␠computing␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠of|␠of|␠the|3 3 3 3
2|␠constitutes␠gender␠representation,|␠gender|␠have|␠of|␠the|3 1 3 3
3|␠it␠is␠difficult␠to|␠computing|␠and|␠the|␠the|2 3 1 3

 offplan ␠clear␠understanding␠for␠the · ␠concept␠issues␠of␠of · ␠gender␠gender,,

 swap ␠clear␠of␠of␠the · ␠gender␠have␠of␠the · ␠computing␠and␠the␠the

 flip ␠clear␠of␠of␠the · ␠gender␠have␠of␠the · ␠computing␠and␠the␠the

 cut ␠clear␠of␠of␠of · ␠the␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠clear␠of␠a,␠it␠a␠a,␠it␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠clear␠definition␠of␠what|␠clear|␠of|␠a|,|3 1 1 1
2|␠constitutes␠gender␠representation,|␠it|␠a|␠a|,|1 1 1 1
3|␠it␠is␠difficult␠to|␠it|␠a|␠a|,|1 1 1 1

 offplan ␠clear.␠a, · ␠it␠can␠a, · ␠and␠a␠a,

 swap ␠clear␠of␠a, · ␠it␠a␠a, · ␠it␠a␠a,

 flip ␠clear␠of␠a, · ␠it␠a␠a, · ␠it␠a␠a,

 cut ␠clear␠of␠a, · ␠it,␠a, · ␠it,␠a,

## 83 GUM_court_property-13 

输入 I'd also like to welcome teachers from the Department of Education 

原生 ␠and␠the␠Department␠of␠Health␠to␠the␠school.␠I'm␠pleased 

原文 ␠who␠are␠visiting␠the␠courthouse␠today␠and␠are␠in␠our␠courtroom.

### A8901 ␠and␠the,␠to␠the.,␠the..,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠the|,|␠to|4 3 4 3
2|␠Health␠to␠the␠school|␠the|.|,|␠the|3 4 4 3
3|.␠I'm␠pleased|.|.|,|␠the|3 4 4 3

 offplan ␠and␠the,␠to · ␠the␠the,␠the · ,␠and,␠the

 swap ␠and␠the,␠to · ␠the␠in,␠the · ␠in.,␠the

 cut ␠and␠the␠to␠to · ␠the␠the␠the␠the · ␠the␠the␠of␠to

### A8902 ␠and␠provide␠provide␠provide␠a␠to␠make␠the␠following␠The␠make␠provide 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠provide|␠provide|␠provide|1 1 1 1
2|␠Health␠to␠the␠school|␠a|␠to|␠make|␠the|1 1 1 1
3|.␠I'm␠pleased|␠following|␠The|␠make|␠provide|1 1 1 1

 offplan ␠and␠provideSchool␠provide · ␠a␠support␠information␠have · ␠a␠What␠help␠have

 swap ␠and␠provide␠provide␠provide · ␠a␠this␠provide␠the · ␠following␠to␠provide␠provide

 cut ,␠and␠teachers, · ␠to␠to,a · ,␠meeting␠school.

### B8901 ␠and␠to␠to␠to␠the␠to␠to␠teachers␠from␠to␠to␠teachers 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠to|␠to|␠to|4 3 4 4
2|␠Health␠to␠the␠school|␠the|␠to|␠to|␠teachers|3 3 4 4
3|.␠I'm␠pleased|␠from|␠to|␠to|␠teachers|4 4 4 4

 offplan ␠and␠the␠to␠to · ␠the␠school,␠and · ␠to␠to␠to␠to

 swap ␠and␠to␠to␠to · ␠the␠to␠to␠teachers · ␠from␠to␠to␠teachers

 flip ␠and␠to␠to␠to · ␠the␠to␠to␠teachers · ␠from␠and␠to␠teachers

 cut ␠and␠too␠to · ␠the␠theo␠to · ␠the␠too␠to

### B8902 ,␠the,␠University,␠Department,␠University,␠and,␠University 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|,|␠the|,|␠University|2 1 1 1
2|␠Health␠to␠the␠school|,|␠Department|,|␠University|2 2 1 1
3|.␠I'm␠pleased|,|␠and|,|␠University|1 1 1 1

 offplan ,␠the␠to␠To · ␠I␠the,␠the · ,␠to,␠to

 swap ,␠the,␠University · ,␠University,␠University · ,␠and,␠University

 flip ,␠the,␠University · ,␠Department,␠University · ,␠and,␠University

 cut ,,,␠University · ␠of␠of,␠University · ␠of␠of,␠University

### C8901 ␠to␠the␠the␠and␠to␠school␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠to|␠the|␠the|␠and|2 2 2 2
2|␠Health␠to␠the␠school|␠to|␠school|␠the|␠and|2 1 2 2
3|.␠I'm␠pleased|␠the|␠the|␠the|␠and|2 2 2 2

 offplan ␠to␠the␠the␠and · ␠to␠to␠the␠and · ␠to␠The␠the␠and

 swap ␠to␠the␠the␠and · ␠the␠of␠the␠and · ␠the␠the␠the␠and

 flip ␠to␠the␠the␠and · ␠to␠school␠the␠and · ␠the␠the␠the␠and

 cut ,␠of␠the. · ␠I␠of,. · ␠I␠of..

### C8902 ␠to␠the␠to␠who␠will␠the␠the␠will␠be␠be␠the's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠to|␠the|␠to|␠who|1 1 1 1
2|␠Health␠to␠the␠school|␠will|␠the|␠the|␠will|1 1 1 1
3|.␠I'm␠pleased|␠be|␠be|␠the|'s|1 1 1 1

 offplan ␠to␠the␠to␠who · ␠we␠the␠the␠to · ␠the␠the␠the␠to

 swap ␠to␠the␠to␠who · ␠will␠the␠the␠will · ␠be␠be␠the's

 flip ␠to␠the␠to␠who · ␠will␠the␠the␠will · ␠be␠be␠a␠will

 cut ␠to␠thes␠to · ␠share,s's · ␠ideas,s's

### D8901 ␠and␠the␠the␠and␠the␠the␠the␠the␠Department␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠the|␠the|␠and|1 1 1 1
2|␠Health␠to␠the␠school|␠the|␠the|␠the|␠the|1 1 1 1
3|.␠I'm␠pleased|␠Department|␠the|␠the|␠and|1 1 1 1

 offplan ␠and␠the␠and␠and · ␠the␠to␠from␠the · ␠Department␠and␠and␠and

 swap ␠and␠the␠and␠and · ␠the␠the␠the␠the · ␠Department␠the␠the␠and

 flip ␠and␠the␠the␠and · ␠the␠the␠the␠the · ␠Department␠the␠the␠and

 cut ,,,, · ␠and,␠from␠de · ans,,,

### D8902 ␠and␠the␠to␠of␠the␠to␠from␠of␠the␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠the|␠to|␠of|1 1 1 1
2|␠Health␠to␠the␠school|␠the|␠to|␠from|␠of|1 1 1 1
3|.␠I'm␠pleased|␠the|␠to|␠to|␠of|3 1 1 1

 offplan ␠and␠the␠The␠to · ␠the␠and␠The␠of · ␠the␠The␠The␠to

 swap ␠and␠the␠to␠of · ␠the␠to␠from␠of · ␠the␠to␠to␠of

 flip ␠and␠the␠to␠of · ␠the␠to␠from␠of · ␠the␠to␠to␠of

 cut ␠and␠and␠and␠of · ␠the␠of␠and␠of · ␠the␠of␠the␠of

### E8901 ␠and␠the␠and␠the␠Department␠the␠the␠the␠of␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠the|␠and|␠the|2 3 3 3
2|␠Health␠to␠the␠school|␠Department|␠the|␠the|␠the|3 1 1 3
3|.␠I'm␠pleased|␠of|␠the|␠the|␠the|3 1 1 1

 offplan ␠and␠the␠to␠the · ␠Department␠to␠to␠the · ␠meeting␠and␠to␠to

 swap ␠and␠the␠and␠the · ␠Department␠the␠the␠the · ␠of␠the␠the␠the

 flip ␠and␠the␠and␠the · ␠Department␠the␠the␠the · ␠of␠the␠the␠the

 cut ␠and␠to␠of␠of · ␠the␠and␠to␠of · ␠the␠and␠of␠of

### E8902 ␠and␠the␠a,␠the␠the␠a,␠the␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠and␠the␠Department␠of|␠and|␠the|␠a|,|1 1 1 1
2|␠Health␠to␠the␠school|␠the|␠the|␠a|,|1 1 1 1
3|.␠I'm␠pleased|␠the|␠the|␠a|,|1 1 1 1

 offplan ␠and␠the␠a, · ␠the␠the␠a, · ␠the␠the␠a,

 swap ␠and␠the␠a, · ␠the␠the␠a, · ␠the␠the␠a,

 flip ␠and␠the␠a, · ␠the␠the␠a, · ␠the␠the␠a,

 cut ␠and,␠a, · ␠to,␠a, · ␠the,␠a,

## 84 GUM_academic_lighting-20 

输入 Now that the world is in the age where lighting seems to be a daily necessity, typical homes as shown in figure  

原生 1.11␠are␠equipped␠with␠a␠variety␠of␠lighting␠fixtures 

原文 1,␠consume␠nearly␠27␠percent␠of␠the␠energy␠used

### A8901 10,␠to␠be␠to,,␠and␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|0|,|␠to|3 3 4 4
2|␠are␠equipped␠with␠a|␠be|␠to|,|,|3 4 4 4
3|␠variety␠of␠lighting␠fixtures|␠and|␠the|,|,|3 4 4 4

 offplan 12,␠have · ␠a␠been␠lights␠a · ␠problem␠system.␠the

 swap 11,␠to · ␠be␠to,, · ␠and␠the,,

 cut 1␠␠are␠are · ␠equipped␠␠to. · ␠The␠␠the␠of

### A8902 10␠make␠the␠use␠use␠of␠the␠light␠LED␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|0|␠make|␠the|3 1 1 1
2|␠are␠equipped␠with␠a|␠use|␠use|␠of|␠the|1 1 1 1
3|␠variety␠of␠lighting␠fixtures|␠light|␠LED|␠of|␠the|1 1 1 1

 offplan 100, · ␠00, · ␠␠the0␠have

 swap 100␠the · ␠␠are␠have␠of · ␠a␠a␠light␠the

 cut 1␠are,␠ · 1,,␠ · 1,,,

### B8901 12␠have␠have␠a␠to␠to␠lamps.␠which␠that␠lamps 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|2|␠have|␠have|4 4 4 4
2|␠are␠equipped␠with␠a|␠a|␠to|␠to|␠lamps|4 4 4 4
3|␠variety␠of␠lighting␠fixtures|.|␠which|␠that|␠lamps|4 4 4 4

 offplan 12␠have␠have · ␠a␠The␠lamps␠lamps · ␠are␠which␠to␠lamps

 swap 12␠have␠have · ␠a␠to␠to␠lamps · .␠which␠to␠lamps

 flip 12␠have␠have · ␠a␠to␠to␠lamps · .␠which␠that␠lamps

 cut 1␠theo␠are · ␠equipped␠too␠lighting · .␠too␠lamps

### B8902 10,␠and␠the␠the,␠are,␠and,␠are 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|0|,|␠and|2 1 2 1
2|␠are␠equipped␠with␠a|␠the|␠the|,|␠are|2 2 2 1
3|␠variety␠of␠lighting␠fixtures|,|␠and|,|␠are|2 1 2 1

 offplan 101␠have · ␠become␠been␠been␠But · ,␠the␠the␠lighting

 swap 10,␠many · ␠of␠a,␠many · ␠of␠the,␠many

 flip 10,␠and · ␠the␠the,␠are · ,␠a,␠are

 cut 1␠are,␠and · ␠are␠are,␠of · ␠a,,␠of

### C8901 1221␠are␠are2␠and␠are␠the␠are␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|2|2|1|2 1 1 2
2|␠are␠equipped␠with␠a|␠are|␠are|2|␠and|2 1 1 2
3|␠variety␠of␠lighting␠fixtures|␠are|␠the|␠are|␠and|2 1 1 2

 offplan 122␠and · ␠figure␠are␠are␠and · ␠are␠equipped␠are␠and

 swap 1221 · ␠are␠are␠are␠and · ␠are␠the␠are␠and

 flip 1221 · ␠are11␠and · ␠the␠the␠are␠and

 cut 1␠are␠are1 · 1␠the␠the. · ␠The␠the␠the.

### C8902 111,␠are␠ares␠are␠equipped␠wheres, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|1|1|,|1 1 1 1
2|␠are␠equipped␠with␠a|␠are|␠are|s|␠are|1 1 1 1
3|␠variety␠of␠lighting␠fixtures|␠equipped|␠where|s|,|1 1 1 1

 offplan 1111 · ␠are␠are␠a␠have · ␠equipped␠a␠a,

 swap 111, · ␠are␠ares␠are · ␠equipped␠wheres,

 flip 111, · ␠are␠ares␠are · ␠equipped␠wheres,

 cut 1␠are1, · ␠withress, · ␠andress,

### D8901 10␠are␠are␠equipped␠the␠the␠and␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|0|␠are|␠are|1 1 1 1
2|␠are␠equipped␠with␠a|␠equipped|␠the|␠the|␠and|4 1 1 1
3|␠variety␠of␠lighting␠fixtures|␠the|␠the|␠the|␠the|1 1 1 1

 offplan 12␠are␠are · ␠equipped␠well␠with␠and · ␠lighting␠lighting␠lighting␠and

 swap 10␠are␠are · ␠equipped␠the␠the␠and · ␠the␠the␠the␠the

 flip 10␠are␠are · ␠equipped␠the␠the␠and · ␠the␠the␠the␠the

 cut 1,␠are␠are · ␠equipped␠the␠the␠of · ␠a,␠lighting␠of

### D8902 10␠have␠of␠course␠but␠have␠of␠course␠but␠lighting␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|0|␠have|␠of|3 1 1 1
2|␠are␠equipped␠with␠a|␠course|␠but|␠have|␠of|4 1 1 1
3|␠variety␠of␠lighting␠fixtures|␠course|␠but|␠lighting|␠of|3 1 1 1

 offplan 1␠but␠have␠have · ␠been␠But␠been␠been · ␠replaced␠replaced␠been␠of

 swap 10␠have␠of · ␠course␠but␠have␠of · ␠a␠but␠lighting␠of

 flip 10␠have␠of · ␠course␠but␠have␠of · ␠course␠but␠lighting␠of

 cut 1␠are␠have␠are · ␠equipped␠of␠have␠of · ␠lighting␠of␠lights␠of

### E8901 12␠the␠the␠␠the␠the␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|2|␠the|␠the|3 3 1 1
2|␠are␠equipped␠with␠a|␠|␠the|␠the|␠the|3 1 1 1
3|␠variety␠of␠lighting␠fixtures|␠|␠the|␠the|␠the|3 1 1 1

 offplan 12␠are␠the · ␠most␠and␠the␠the · ␠most␠the.␠the

 swap 12␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 flip 12␠the␠the · ␠␠the␠the␠the · ␠␠the␠the␠the

 cut 1␠have11 · .␠and␠of␠of · ␠the␠and..

### E8902 11␠a,␠are␠a␠a␠a␠source␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|1.11|1|1|␠a|,|1 1 1 1
2|␠are␠equipped␠with␠a|␠are|␠a|␠a|␠a|1 1 1 1
3|␠variety␠of␠lighting␠fixtures|␠source|␠a|␠a|,|1 1 1 1

 offplan 111, · ␠are␠the␠a, · ␠b␠a␠a,

 swap 11␠a, · ␠are␠a␠a␠a · ␠source␠a␠a,

 flip 11␠a, · ␠are␠a␠a␠a · ␠source␠a␠a,

 cut 1␠of␠a, · ␠are,␠a, · ␠and,␠a,

## 85 GUM_academic_census-24 

输入 Here, we present a novel system, based on a topical web crawler, that can quickly and 

原生 ␠efficiently␠extract␠information␠from␠a␠large␠number␠of␠web␠pages.␠The 

原文 ␠automatically␠assemble␠a␠full␠census␠of␠an␠academic␠field␠using␠digital␠data

### A8901 ␠efficientlyly␠the␠the␠web␠web␠of␠the␠web..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|ly|␠the|␠the|3 4 4 4
2|␠a␠large␠number␠of|␠web|␠web|␠of|␠the|3 3 4 3
3|␠web␠pages.␠The|␠web|.|.|␠the|3 4 4 3

 offplan ␠efficientlyly␠the␠extract · ␠and␠of␠from␠the · ␠web␠web.␠the

 swap ␠efficientlyly␠the␠the · ␠web␠web␠of␠the · ␠web..␠the

 cut ␠efficientlylylyly · lyly␠ofly · lyly␠thely

### A8902 ␠efficiently␠provide␠provide␠provide␠a␠a␠web␠thes␠a␠content␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|␠provide|␠provide|␠provide|1 1 1 1
2|␠a␠large␠number␠of|␠a|␠a|␠web|␠the|1 1 1 1
3|␠web␠pages.␠The|s|␠a|␠content|␠the|1 1 1 1

 offplan ␠efficiently␠provide␠the␠the · ␠most␠listweb␠of · ␠a␠for␠for,

 swap ␠efficiently␠provide␠provide␠provide · ␠a␠a␠web␠the · ␠user␠a␠search␠the

 cut ␠efficiently,,o · ,␠search,, · o,,,

### B8901 ␠efficiently␠to␠to␠the␠most␠of␠of␠of␠of␠to.␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|␠to|␠to|␠the|4 3 4 4
2|␠a␠large␠number␠of|␠most|␠of|␠of|␠of|4 4 4 4
3|␠web␠pages.␠The|␠of|␠to|.|␠of|3 4 4 4

 offplan ␠efficiently␠the,, · ␠and␠the,, · ␠and␠the.␠web

 swap ␠efficiently␠to␠to␠the · ␠most␠of␠of␠of · ␠of␠to.␠of

 flip ␠efficiently␠to␠to␠the · ␠most␠of␠of␠of · ␠of␠to.␠of

 cut ␠efficientlylyos · ␠a␠theoo · ,␠tooo

### B8902 ␠efficiently,,␠provide␠a␠information,␠a␠web,,␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|,|,|␠provide|2 1 1 1
2|␠a␠large␠number␠of|␠a|␠information|,|␠a|2 1 1 1
3|␠web␠pages.␠The|␠web|,|,|␠a|2 1 1 1

 offplan ␠efficientlylyly␠provide · ␠information␠list␠information␠access · ␠to␠the␠access␠and

 swap ␠efficientlyfully,␠a · ␠large␠the,␠web · .,,␠and

 flip ␠efficiently,,␠provide · ␠a␠information,␠a · ␠web,,␠a

 cut ␠efficientlyantly,␠of · ␠a,,␠of · ␠a,,␠of

### C8901 ␠efficientlyly␠the␠the␠web␠of␠the␠and␠its␠of.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|ly|␠the|␠the|2 1 2 2
2|␠a␠large␠number␠of|␠web|␠of|␠the|␠and|2 1 2 2
3|␠web␠pages.␠The|␠its|␠of|.|␠and|2 1 2 2

 offplan ␠efficiently␠the␠the␠to · ␠the␠web␠the␠and · ␠the␠web.␠and

 swap ␠efficientlyly␠the␠the · ␠web␠of␠the␠and · ␠the␠the.␠and

 flip ␠efficientlyly␠the␠to · ␠the␠of␠the␠and · ␠the␠of␠of␠and

 cut ␠efficientlyingly␠the␠the · ␠web␠of␠of␠of · ␠the␠of..

### C8902 ␠efficiently0␠a␠a␠large0,,␠and0␠the, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|0|␠a|␠a|1 1 1 1
2|␠a␠large␠number␠of|␠large|0|,|,|1 1 1 1
3|␠web␠pages.␠The|␠and|0|␠the|,|1 1 1 1

 offplan ␠efficiently␠efficiently␠a␠efficiently · ␠extract␠identify␠a␠data · ␠set␠a␠from␠that

 swap ␠efficiently0␠a␠a · ␠large0,, · ␠and0␠the,

 flip ␠efficiently0␠a␠a · ␠large0,, · ␠and0␠the,

 cut ␠efficiently,s, · ␠identify␠as, · ␠and,s's

### D8901 ␠efficiently␠the␠the␠the␠web␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|␠the|␠the|␠the|4 1 1 1
2|␠a␠large␠number␠of|␠web|␠the|␠the|␠the|1 1 1 1
3|␠web␠pages.␠The|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠efficiently␠efficiently␠efficiently␠and · ␠efficiently␠web␠and␠and · ␠extract␠web␠and␠and

 swap ␠efficiently␠the␠the␠the · ␠web␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠efficiently␠the␠the␠the · ␠web␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠efficiently␠thely␠of · ␠a␠the␠of, · ␠a␠the␠of␠of

### D8902 ␠efficiently␠a␠the␠of␠a␠web␠the␠of␠a␠web␠a␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|␠a|␠the|␠of|3 1 1 1
2|␠a␠large␠number␠of|␠a|␠web|␠the|␠of|3 1 1 1
3|␠web␠pages.␠The|␠a|␠web|␠a|␠of|3 1 1 1

 offplan ␠efficiently␠efficiently␠efficiently␠efficiently · ␠efficiently␠extract␠a␠a · ␠large␠a␠from␠file

 swap ␠efficiently␠a␠the␠of · ␠a␠web␠the␠of · ␠a␠web␠a␠of

 flip ␠efficiently␠a␠the␠of · ␠a␠web␠the␠of · ␠a␠web␠a␠of

 cut ␠efficientlyly␠the␠of · ␠a␠the␠the␠of · ␠a␠of␠of␠of

### E8901 ␠efficientlyfully␠the␠the␠web␠of␠the␠the␠web␠of.␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|fully|␠the|␠the|3 3 3 3
2|␠a␠large␠number␠of|␠web|␠of|␠the|␠the|3 3 3 3
3|␠web␠pages.␠The|␠web|␠of|.|␠of|3 3 3 3

 offplan ␠efficientlyly␠identify␠the · ␠most␠web␠and, · ␠inly,.

 swap ␠efficientlyfully␠the␠the · ␠web␠of␠the␠the · ␠web␠of.␠of

 flip ␠efficientlyfully␠the␠the · ␠web␠of␠the␠the · ␠web␠of.␠of

 cut ␠efficientlylesslyly␠the · ␠web␠of␠of␠of · ␠of␠and␠of␠of

### E8902 ␠efficiently␠a␠a␠a␠large␠of␠a,␠a␠of␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠efficiently␠extract␠information␠from|␠efficiently|␠a|␠a|␠a|1 1 1 1
2|␠a␠large␠number␠of|␠large|␠of|␠a|,|1 1 1 1
3|␠web␠pages.␠The|␠a|␠of|␠a|␠a|1 1 1 1

 offplan ␠efficiently␠thelyly · ␠the␠a␠a␠a · ␠large␠a␠a␠a

 swap ␠efficiently␠a␠a␠a · ␠large␠of␠a, · ␠a␠of␠a␠a

 flip ␠efficiently␠a␠a␠a · ␠large␠of␠a, · ␠a␠of␠a␠a

 cut ␠efficiently-␠a␠a · ␠large␠of␠a, · ␠identify␠a␠a␠a

## 86 GUM_court_property-17 

输入 Just to confirm, Mr. Sova, you've reserved 10 minutes for rebuttal, so 

原生 ␠you're␠not␠going␠to␠be␠able␠to␠respond␠to␠the␠question 

原文 ␠your␠initial␠argument␠will␠go␠for␠20␠minutes␠and␠then

### A8901 ␠you␠you␠is␠the␠only..␠time␠to␠to␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠you|␠is|␠the|4 4 4 4
2|␠to␠be␠able␠to|␠only|.|.|␠time|3 4 4 4
3|␠respond␠to␠the␠question|␠to|␠to|␠is|.|4 4 4 4

 offplan ␠you␠you␠is␠you · 're␠.␠I · 'm␠you.␠to

 swap ␠you␠you␠is␠the · ␠only..␠time · ␠to␠to␠is.

 cut ␠you␠␠is, · ␠␠␠␠to · ␠␠..

### A8902 ␠you␠you␠you␠you␠can␠you␠you␠you␠can␠you␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠you|␠you|␠you|3 1 1 1
2|␠to␠be␠able␠to|␠can|␠you|␠you|␠you|3 3 3 1
3|␠respond␠to␠the␠question|␠can|␠you|␠you|␠you|3 3 3 1

 offplan ␠you␠you␠you␠you · ␠will␠you␠you␠you · ␠you␠be␠you␠you

 swap ␠you␠you␠you␠you · ␠can␠you␠you␠you · ␠can␠you␠you␠you

 cut ␠you,␠you, · ␠and,,, · ␠and,,,

### B8901 ␠you␠you␠you␠you␠have␠to␠to␠you␠to␠to␠to␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠you|␠you|␠you|3 3 4 4
2|␠to␠be␠able␠to|␠have|␠to|␠to|␠you|3 4 4 4
3|␠respond␠to␠the␠question|␠to|␠to|␠to|␠you|4 3 4 4

 offplan ␠you␠you␠will␠will · ␠not␠be␠be␠be · ␠able␠for␠to␠the

 swap ␠you␠you␠will␠will · ␠have␠be␠to␠you · ␠to␠to␠to␠you

 flip ␠you␠you␠you␠you · ␠have␠to␠to␠you · ␠to␠to␠to␠you

 cut ␠you␠you␠to␠will · ␠be␠to␠the␠you · ␠to␠to␠you␠you

### B8902 ␠you␠you,␠you␠can␠you,␠you␠can␠you,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠you|,|␠you|2 1 1 1
2|␠to␠be␠able␠to|␠can|␠you|,|␠you|2 1 1 1
3|␠respond␠to␠the␠question|␠can|␠you|,|␠you|2 1 1 1

 offplan ␠you␠you␠you␠you · ␠have␠reserved␠have␠but · ␠you␠you␠not␠

 swap ␠you␠you,␠you · ␠can␠you,␠you · ␠can␠you,␠you

 flip ␠you␠you,␠you · ␠can␠you,␠you · ␠can␠you,␠you

 cut ␠you␠you,'s · ␠will,,'s · ,␠will,,

### C8901 ␠you␠your␠your␠your␠your␠your␠your␠and␠your␠your␠your␠your 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠your|␠your|␠your|2 1 1 1
2|␠to␠be␠able␠to|␠your|␠your|␠your|␠and|1 1 1 2
3|␠respond␠to␠the␠question|␠your|␠your|␠your|␠your|2 1 1 2

 offplan ␠you␠is␠you␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 swap ␠you␠next␠your␠your · ␠␠time␠your␠and · ␠you␠time␠your␠your

 flip ␠you␠your␠your␠your · ␠your␠your␠your␠and · ␠your␠next␠your␠your

 cut ␠you␠your␠are␠is · ␠not␠your␠your, · ␠and␠your␠your,

### C8902 ␠you␠the␠you␠will␠be␠be␠be's␠␠time,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠the|␠you|␠will|1 1 1 1
2|␠to␠be␠able␠to|␠be|␠be|␠be|'s|1 1 1 1
3|␠respond␠to␠the␠question|␠|␠time|,|,|1 1 1 1

 offplan ␠you␠the␠you␠will · ␠be␠the␠the␠be · ␠the␠the␠for␠member

 swap ␠you␠the␠you␠will · ␠be␠be␠be's · ␠to␠time␠to,

 flip ␠you␠the␠you␠will · ␠be␠be␠be's · ␠␠,,

 cut ␠Iress's · ␠time␠will␠␠will · ␠be␠␠'s

### D8901 ␠you␠time␠the␠and␠you␠the␠the␠and␠you␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠time|␠the|␠and|1 1 1 1
2|␠to␠be␠able␠to|␠you|␠the|␠the|␠and|1 1 1 1
3|␠respond␠to␠the␠question|␠you|␠the|␠the|␠and|1 1 1 1

 offplan ␠you␠you␠you␠and · ␠I␠are␠you␠and · ␠you␠same␠and␠and

 swap ␠you␠time␠the␠and · ␠you␠the␠the␠and · ␠you␠the␠the␠and

 flip ␠you␠time␠the␠and · ␠you␠the␠the␠and · ␠you␠the␠the␠and

 cut ␠you,␠the, · ␠will,,, · ␠and,,,

### D8902 ␠you␠I␠you␠of␠course␠I␠you␠of␠the␠I␠you␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠I|␠you|␠of|4 1 1 1
2|␠to␠be␠able␠to|␠course|␠I|␠you|␠of|3 1 1 1
3|␠respond␠to␠the␠question|␠the|␠I|␠you|␠of|3 1 1 1

 offplan ␠I␠I␠I␠will · ␠be␠to␠I␠be · ␠to␠rebut␠I␠of

 swap ␠you␠I␠you␠of · ␠course␠I␠you␠of · ␠the␠I␠you␠of

 flip ␠you␠I␠you␠of · ␠course␠I␠you␠of · ␠the␠I␠you␠of

 cut ␠you␠I,␠will · ␠be␠I␠have␠will · ␠be␠I␠I␠will

### E8901 ␠I␠the␠the␠1␠the␠␠the␠␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠I|␠the|␠the|␠|2 3 1 1
2|␠to␠be␠able␠to|1|␠the|␠|␠the|3 3 1 3
3|␠respond␠to␠the␠question|␠|␠the|␠the|␠the|3 3 1 3

 offplan ␠Ily␠will␠ · 1␠and.␠ · 1␠will␠␠

 swap ␠I␠the␠the␠ · 1␠the␠␠the · ␠␠the␠the␠the

 flip ␠I␠the␠the␠ · 1␠the␠␠the · ␠␠the␠the␠the

 cut ␠I␠and␠will, · ␠will␠and␠the␠the · ␠␠of␠of␠of

### E8902 ␠you␠you␠a,␠you␠␠a,␠you␠and␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you're␠not␠going|␠you|␠you|␠a|,|1 1 1 1
2|␠to␠be␠able␠to|␠you|␠|␠a|,|1 1 1 1
3|␠respond␠to␠the␠question|␠you|␠and|␠a|,|1 1 1 1

 offplan ␠you␠can␠you, · ␠and␠and␠and, · ␠you␠you␠the,

 swap ␠you␠you␠a, · ␠you␠␠a, · ␠you␠and␠a,

 flip ␠you␠you␠a, · ␠you␠␠a, · ␠you␠and␠a,

 cut ␠you,␠a, · ␠have,␠a, · ␠and,␠a,

## 87 GUM_letter_roomers-20 

输入 NEVER EVER LEAVE THE WINDOWS OPEN DURING SPRING TERM without SCREENS, or you 

原生 ␠will␠be␠in␠for␠a␠lot␠of␠trouble.␠The␠windows␠are 

原文 'll␠find␠a␠BEE␠'S␠NEST␠IN␠YOUR␠BED

### A8901 ␠will␠be␠will.␠The␠..␠is.␠is␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠be|␠will|.|4 4 4 4
2|␠a␠lot␠of␠trouble|␠The|␠|.|.|3 3 4 3
3|.␠The␠windows␠are|␠is|.|␠is|␠to|3 4 4 4

 offplan ␠will␠be␠will␠You · ␠will␠to␠your␠to · ␠your␠your.␠to

 swap ␠will␠be␠will. · ␠The␠.␠the · ␠.␠is.

 cut ␠will␠␠will␠to · ␠be␠␠the. · ␠be␠..

### A8902 ␠will␠be␠will␠will␠be␠in␠unable␠you␠will␠to␠make␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠be|␠will|␠will|3 3 1 1
2|␠a␠lot␠of␠trouble|␠be|␠in|␠unable|␠you|3 3 3 3
3|.␠The␠windows␠are|␠will|␠to|␠make|␠you|3 1 3 1

 offplan ␠will␠beGET␠your · ␠computer␠You␠screen. · ␠This↵↵This␠of

 swap ␠will␠be␠will␠will · ␠be␠in␠unable␠you · ␠to␠to␠make␠to

 cut ␠will␠will,, · ␠and,,, · ␠and,,,

### B8901 ␠will␠to␠will␠will␠be␠windows␠be␠your␠windows␠to␠to␠windows 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠to|␠will|␠will|3 3 4 4
2|␠a␠lot␠of␠trouble|␠be|␠windows|␠be|␠your|3 3 4 4
3|.␠The␠windows␠are|␠windows|␠to|␠to|␠windows|4 4 4 4

 offplan ␠will␠be␠will␠will · ␠be␠your␠and␠your · .␠your.␠screen

 swap ␠will␠to␠will␠will · ␠be␠windows␠be␠your · ␠windows␠to␠to␠windows

 flip ␠will␠to␠will␠will · ␠be␠windows␠be␠your · ␠windows␠to␠to␠windows

 cut ␠will␠youo␠will · ␠have␠youro␠you · o␠youo␠you

### B8902 ␠will␠miss␠will␠a␠lot␠the,␠many,␠the,␠many 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠miss|␠will|␠a|4 2 2 2
2|␠a␠lot␠of␠trouble|␠lot|␠the|,|␠many|2 2 2 2
3|.␠The␠windows␠are|,|␠the|,|␠many|2 2 2 1

 offplan ␠will␠miss␠will␠will · ␠be0␠the␠But · ␠you0␠But␠But

 swap ␠will␠be␠will␠will · ␠be␠you,␠you · ␠will␠a,␠you

 flip ␠will␠miss␠will␠a · ␠lot␠the,␠many · ,␠the,␠many

 cut ␠will␠will␠will␠will · ␠be,,, · ,,,,

### C8901 ␠will␠your␠your␠will␠your␠your␠your␠and␠your␠screen␠your␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠your|␠your|␠will|2 2 1 2
2|␠a␠lot␠of␠trouble|␠your|␠your|␠your|␠and|2 1 2 2
3|.␠The␠windows␠are|␠your|␠screen|␠your|␠and|2 1 1 2

 offplan ␠will␠be␠will␠and · ␠you␠The␠your␠The · ␠your␠You␠your␠and

 swap ␠will␠youryour␠your · ␠computer␠your0␠and · ␠your␠other␠your␠Your

 flip ␠will␠your␠your␠will · ␠have␠your␠your␠and · ␠your␠your␠your␠and

 cut ␠will␠will␠your␠will · ␠to␠your␠your, · ␠your␠your,,

### C8902 ␠will␠will␠will␠will␠be␠be␠a␠a␠a␠be., 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠will|␠will|␠will|1 1 1 1
2|␠a␠lot␠of␠trouble|␠be|␠be|␠a|␠a|1 1 1 1
3|.␠The␠windows␠are|␠a|␠be|.|,|1 1 1 1

 offplan ␠will␠will␠a␠will · ␠be␠a␠a. · ␠a␠a␠a.

 swap ␠will␠will␠will␠will · ␠be␠be␠a␠a · ␠a␠be.,

 flip ␠will␠will␠will␠will · ␠be␠be␠a␠a · ␠a␠be.,

 cut ␠will␠willS␠will · ␠becs, · ␠and␠wills␠will

### D8901 ␠will␠the␠will␠will␠be␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠the|␠will|␠will|3 1 1 1
2|␠a␠lot␠of␠trouble|␠be|␠the|␠the|␠the|3 1 1 1
3|.␠The␠windows␠are|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠will␠be␠will␠will · ␠be␠very␠be␠and · ␠will␠the␠and␠and

 swap ␠will␠the␠will␠will · ␠be␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠will␠the␠will␠will · ␠be␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠will␠the␠the␠of · ␠your␠the␠the␠of · ␠your␠the␠the␠of

### D8902 ␠will␠be␠will␠will␠be␠a␠the␠of␠a␠but␠you␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠be|␠will|␠will|3 3 3 1
2|␠a␠lot␠of␠trouble|␠be|␠a|␠the|␠of|3 1 1 1
3|.␠The␠windows␠are|␠a|␠but|␠you|␠of|3 1 1 1

 offplan ␠will␠be␠will␠will · ␠be␠be␠a␠to · ␠a␠You␠a␠to

 swap ␠will␠be␠will␠will · ␠be␠a␠the␠of · ␠a␠but␠you␠of

 flip ␠will␠be␠will␠will · ␠be␠a␠the␠of · ␠a␠but␠you␠of

 cut ␠will␠will␠will␠will · ␠be..␠will · ␠be␠will␠will␠will

### E8901 ␠will␠will␠the␠the␠windows␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠will|␠the|␠the|3 3 1 3
2|␠a␠lot␠of␠trouble|␠windows|␠the|␠the|␠the|3 3 1 3
3|.␠The␠windows␠are|␠the|␠the|␠the|␠the|3 3 3 3

 offplan ␠will␠will␠will␠going · ␠to␠to␠to␠the · ␠wrong␠and.␠the

 swap ␠will␠will␠the␠the · ␠windows␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠will␠will␠the␠the · ␠windows␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠will␠will␠will. · ␠I␠and.. · ␠and␠and.␠the

### E8902 ␠will␠a␠a␠a␠a␠A␠a␠a␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠will␠be␠in␠for|␠will|␠a|␠a|␠a|1 1 1 1
2|␠a␠lot␠of␠trouble|␠a|␠A|␠a|␠a|1 1 1 1
3|.␠The␠windows␠are|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠will␠be␠will␠a · ␠victim␠for.␠for · ␠the␠first␠a,

 swap ␠will␠a␠a␠a · ␠a␠A␠a␠a · ␠a␠a␠a␠a

 flip ␠will␠a␠a␠a · ␠a␠A␠a␠a · ␠A␠a␠a␠a

 cut ␠will.␠a, · ␠a,␠a, · ␠a,␠a,

## 88 GUM_academic_census-16 

输入 This data set has shed considerable light on dramatic inequalities in faculty training, placement 

原生 ,␠and␠salary.␠The␠data␠set␠is␠available␠at␠the␠following 

原文 ,␠and␠scholarly␠productivity␠[6,␠19,␠

### A8901 ,␠and␠and␠and␠the␠in␠in␠the␠field.␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠and|␠and|␠and|4 3 4 3
2|␠The␠data␠set␠is|␠the|␠in|␠in|␠the|3 4 4 3
3|␠available␠at␠the␠following|␠field|.|␠of|␠the|3 4 4 3

 offplan ,␠and,␠and · ␠the␠impact., · ␠and␠and,␠the

 swap ,␠and␠and␠and · ␠the␠in␠in␠the · ␠field.␠of␠the

 cut ,,,, · ␠and,,, · ␠and.␠of␠to

### A8902 ,␠the␠placement␠the␠students␠and␠placement␠the␠students␠students␠students␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠the|␠placement|␠the|1 1 1 1
2|␠The␠data␠set␠is|␠students|␠and|␠placement|␠the|1 1 1 1
3|␠available␠at␠the␠following|␠students|␠students|␠students|␠the|1 1 1 1

 offplan ,␠the,␠the · ␠quality␠number␠of␠of · ␠students␠students␠in␠have

 swap ,␠the␠which␠the · ,␠and␠but␠the · ,␠but␠but␠the

 cut ,␠study,, · ␠and␠and,es · ,␠in,es

### B8901 ,,,␠faculty,,,␠faculty,,,␠faculty 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|,|,|␠faculty|4 4 4 4
2|␠The␠data␠set␠is|,|,|,|␠faculty|4 4 4 4
3|␠available␠at␠the␠following|,|,|,|␠faculty|4 4 4 4

 offplan ,␠and␠and, · ␠in␠the,, · ␠and␠The.␠and

 swap ,,,␠faculty · ,,,␠the · ,␠of␠of␠of

 flip ,,,␠faculty · ,,,␠faculty · ,,,␠faculty

 cut ,,ss · ,,ss · ,,ss

### B8902 ,␠and,␠and,␠the,␠teaching,,,␠teaching 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠and|,|␠and|2 1 2 2
2|␠The␠data␠set␠is|,|␠the|,|␠teaching|2 2 2 1
3|␠available␠at␠the␠following|,|,|,|␠teaching|2 1 2 2

 offplan ,␠selection␠and␠but · ␠also␠selection␠also␠has · ␠been␠been␠been␠been

 swap ,␠the␠the␠faculty · ,␠and,␠teaching · ␠quality␠and,␠teaching

 flip ,␠and,␠and · ,␠the,␠teaching · ,,,␠teaching

 cut ,␠and,␠and · ,,,␠of · ,,,␠of

### C8901 ,␠student␠and␠and␠faculty␠rates,␠and␠the␠number.␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠student|␠and|␠and|2 1 1 1
2|␠The␠data␠set␠is|␠faculty|␠rates|,|␠and|1 1 1 2
3|␠available␠at␠the␠following|␠the|␠number|.|␠and|2 1 1 2

 offplan ,␠and␠and␠and · ␠the␠in␠the␠performance · ␠of␠and␠the␠and

 swap ,␠and␠and␠and · ␠the␠salary.␠the · ␠data␠of␠the␠the

 flip ,␠student␠and␠and · ␠faculty␠rates,␠and · ␠the␠salary.␠and

 cut ,,,, · ␠anding,, · ␠and,,,

### C8902 ,␠tenures␠life,␠ands␠life␠outcomes␠thes␠life 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠tenure|s|␠life|1 1 1 1
2|␠The␠data␠set␠is|,|␠and|s|␠life|1 1 1 1
3|␠available␠at␠the␠following|␠outcomes|␠the|s|␠life|1 1 1 1

 offplan ,␠and␠a␠life · ␠of␠the␠of’s · ␠career␠The.␠life

 swap ,␠tenures␠life · ,␠ands␠life · ␠outcomes␠thes␠life

 flip ,␠tenures␠life · ,␠ands␠life · ␠outcomes␠thes␠life

 cut ,,s’s · ␠performance,s’s · ␠performance,s’s

### D8901 ,␠and␠and␠and␠the␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠and|␠and|␠and|1 1 1 1
2|␠The␠data␠set␠is|␠the|␠the|␠the|␠and|1 1 1 1
3|␠available␠at␠the␠following|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ,␠and␠and␠and · ␠the␠pay␠outcomes␠and · ␠outcomes␠of␠the␠of

 swap ,␠and␠and␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 flip ,␠and␠and␠and · ␠the␠the␠the␠and · ␠the␠the␠the␠and

 cut ,,,, · ␠and,,␠of · ␠in,␠in␠of

### D8902 ␠and␠and␠and␠of␠students␠but␠the␠of␠the␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|␠and|␠and|␠and|␠of|1 1 1 1
2|␠The␠data␠set␠is|␠students|␠but|␠the|␠of|3 1 1 1
3|␠available␠at␠the␠following|␠the|␠but|␠the|␠of|3 1 1 1

 offplan ,␠selection,, · ␠and␠selection␠and␠training · ␠of␠The↵↵␠of

 swap ␠and␠and␠and␠of · ␠students␠but␠the␠of · ␠the␠but␠the␠of

 flip ␠and␠and␠and␠of · ␠students␠but␠the␠of · ␠the␠and␠the␠of

 cut ␠and␠and␠and, · ␠in␠the,, · ␠in,..

### E8901 ,␠and␠and␠and␠and␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|,|␠and|␠and|␠and|3 3 3 3
2|␠The␠data␠set␠is|␠and|␠the|␠the|␠the|3 1 3 3
3|␠available␠at␠the␠following|␠the|␠the|␠the|␠the|3 1 1 3

 offplan ,ness,␠and · ␠pay␠quality.␠the · ␠data␠and␠of␠the

 swap ,␠and␠and␠and · ␠and␠the␠the␠the · ␠the␠the␠the␠the

 flip ,␠and␠and␠and · ␠and␠the␠the␠the · ␠the␠the␠the␠the

 cut ,␠and,, · ␠and␠and␠of␠of · ␠the␠and␠of␠of

### E8902 ␠and␠the␠a,␠the␠and␠a,␠and␠the␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|,␠and␠salary.|␠and|␠the|␠a|,|1 1 1 1
2|␠The␠data␠set␠is|␠the|␠and|␠a|,|1 1 1 1
3|␠available␠at␠the␠following|␠and|␠the|␠a|,|1 1 1 1

 offplan ␠and␠the␠and, · ␠and␠of␠a, · ␠and␠of␠a,

 swap ␠and␠the␠a, · ␠the␠and␠a, · ␠the␠the␠a,

 flip ␠and␠the␠a, · ␠the␠and␠a, · ␠and␠the␠a,

 cut ␠and,␠a, · ␠and,␠a, · ␠and,␠a,

## 89 GUM_whow_chicken-4 

输入 Biologists think that fear causes this "hypnosis," which 

原生 ␠is␠a␠state␠of␠being␠in␠which␠the␠organism␠is␠unable␠to 

原文 ␠may␠be␠an␠attempt␠to␠"play␠dead"␠to␠fool␠predators

### A8901 ␠is␠to␠the␠the␠brain␠to␠that␠the␠brain␠to.␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠to|␠the|␠the|1 4 4 4
2|␠being␠in␠which␠the|␠brain|␠to|␠that|␠the|3 4 4 4
3|␠organism␠is␠unable␠to|␠brain|␠to|.|␠the|3 4 4 4

 offplan ␠is␠makes␠the␠the · ␠animal␠to␠person␠the · ␠way..␠the

 swap ␠is␠is␠the␠and · rog␠way␠of␠the · ␠brain..␠the

 cut ␠is␠th␠the␠to · ␠the␠th␠of␠to · ␠the␠th␠to␠to

### A8902 ␠is␠a␠makes␠the␠animal␠the␠of␠the␠environment␠to␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠a|␠makes|␠the|3 3 3 1
2|␠being␠in␠which␠the|␠animal|␠the|␠of|␠the|3 1 3 3
3|␠organism␠is␠unable␠to|␠environment|␠to|␠of|␠the|3 3 3 3

 offplan ␠is␠a␠"␠the · ␠"␠of"␠of · ␠a␠"..

 swap ␠is␠a␠makes␠the · ␠animal␠the␠make␠the · ␠animal␠The␠make␠the

 cut ␠is␠people,s · ,'s,, · ␠and,,,

### B8901 ␠is␠to␠to␠the␠brain␠that␠of␠of␠the␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠to|␠to|␠the|4 4 4 4
2|␠being␠in␠which␠the|␠brain|␠that|␠of|␠of|4 4 4 4
3|␠organism␠is␠unable␠to|␠the|␠to|␠to|␠the|3 4 4 4

 offplan ␠is␠the␠causes␠says · ␠that␠".␠that · ,␠and␠is␠Clark

 swap ␠is␠to␠to␠the · ␠brain␠that␠of␠of · ␠the␠to␠to␠the

 flip ␠is␠to␠to␠the · ␠brain␠that␠of␠of · ␠the␠to␠to␠the

 cut ␠is␠too␠to · ␠be␠to␠the␠the · ␠to␠to␠tos

### B8902 ␠is␠the,␠it,␠it,␠it,␠the,␠it 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠the|,|␠it|2 1 1 1
2|␠being␠in␠which␠the|,|␠it|,|␠it|2 1 1 1
3|␠organism␠is␠unable␠to|,|␠the|,|␠it|2 1 1 1

 offplan ␠is␠causes␠causes␠causes · ␠causes␠fear␠fear␠But · ␠what␠fear␠fear␠fear

 swap ␠is␠the,␠it · ,␠it,␠it · ,␠the,␠it

 flip ␠is␠the,␠it · ,␠it,␠it · ,␠the,␠it

 cut ␠is␠is,␠of · ␠in␠the,'s · ␠the␠the,'s

### C8901 ␠is␠the␠the␠the␠"␠of␠and␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠the|␠the|␠the|2 2 1 2
2|␠being␠in␠which␠the|␠"|␠of|␠and|␠and|2 1 2 2
3|␠organism␠is␠unable␠to|␠the|␠the|␠the|␠and|2 1 1 2

 offplan ␠is␠the␠the␠the · ␠"␠the␠the␠of · ␠the␠the␠the␠and

 swap ␠is␠otherthe␠the · ␠"␠the,␠and · ␠the␠other␠the␠and

 flip ␠is␠the␠the␠the · ␠"␠of␠and␠and · ␠and␠the␠the␠and

 cut ␠is␠is␠the␠the · ␠"␠of␠of␠of · ␠of␠of,.

### C8902 ␠is␠thes␠is␠a␠thes's␠the␠thes's 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠the|s|␠is|1 1 1 1
2|␠being␠in␠which␠the|␠a|␠the|s|'s|1 1 1 1
3|␠organism␠is␠unable␠to|␠the|␠the|s|'s|1 1 1 1

 offplan ␠is␠causes␠the␠is · ␠to␠the␠the␠to · ␠the␠the␠the␠to

 swap ␠is␠thes␠is · ␠a␠thes's · ␠the␠thes's

 flip ␠is␠thes␠is · ␠a␠thes's · ␠the␠thes's

 cut ␠isress's · ␠the'ss's · ??s's

### D8901 ␠is␠the␠the␠the␠"␠the␠the␠the␠fear␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠the|␠the|␠the|1 1 1 1
2|␠being␠in␠which␠the|␠"|␠the|␠the|␠the|1 1 1 1
3|␠organism␠is␠unable␠to|␠fear|␠the|␠the|␠the|1 1 1 1

 offplan ␠is␠the␠the␠and · ␠the␠do␠the␠and · ␠the␠of␠and␠and

 swap ␠is␠the␠the␠the · ␠"␠the␠the␠the · ␠fear␠the␠the␠the

 flip ␠is␠the␠the␠the · ␠"␠the␠the␠the · ␠fear␠the␠the␠the

 cut ␠is␠the␠the␠of · ␠the,␠the␠of · ␠the␠the␠the,

### D8902 ␠is␠the␠they␠of␠a␠but␠the␠of␠a␠but␠the␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠the|␠they|␠of|4 1 1 1
2|␠being␠in␠which␠the|␠a|␠but|␠the|␠of|4 1 1 1
3|␠organism␠is␠unable␠to|␠a|␠but|␠the|␠of|3 3 1 1

 offplan ␠is␠a␠they␠can · ␠a␠a␠process␠to · ␠which␠a␠the␠the

 swap ␠is␠the␠they␠of · ␠a␠but␠the␠of · ␠a␠but␠the␠of

 flip ␠is␠the␠they␠of · ␠a␠but␠the␠of · ␠a␠but␠the␠of

 cut ␠is␠is␠the␠is · ␠the␠of␠the␠of · ␠the␠of.,

### E8901 ␠is␠the␠the␠the␠"␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠the|␠the|␠the|2 3 1 1
2|␠being␠in␠which␠the|␠"|␠the|␠the|␠the|3 1 1 3
3|␠organism␠is␠unable␠to|␠the|␠the|␠the|␠the|2 3 3 3

 offplan ␠isly␠the␠the · ␠"␠and␠of␠the · ␠human␠and.␠the

 swap ␠is␠the␠the␠the · ␠"␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠is␠the␠the␠the · ␠"␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠is␠of␠of␠the · ␠brain␠of␠of␠of · ␠the␠and␠of␠of

### E8902 ␠is␠a␠a␠a␠kind␠a␠a,␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠a␠state␠of|␠is|␠a|␠a|␠a|1 1 1 1
2|␠being␠in␠which␠the|␠kind|␠a|␠a|,|1 1 1 1
3|␠organism␠is␠unable␠to|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠is␠theles␠the · ␠brain␠of␠of, · ␠and.␠a,

 swap ␠is␠a␠a␠a · ␠kind␠a␠a, · ␠a␠a␠a␠a

 flip ␠is␠a␠a␠a · ␠kind␠a␠a, · ␠a␠a␠a␠a

 cut ␠is␠the␠a, · ␠response␠of␠a, · ␠the,␠a,

## 90 GUM_vlog_pregnant-52 

输入 So I don't feel particularly great nutrition-wise, and I'm trying to eat fruit where I can and veg when I can, 

原生 ␠but␠I'm␠not␠sure␠how␠to␠go␠about␠it.␠I 

原文 ␠but␠I'm␠just␠sort␠of␠going␠with␠it,␠because␠I

### A8901 ␠but␠the..␠I␠I␠is.␠I␠to.␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠the|.|.|4 4 4 4
2|␠sure␠how␠to␠go|␠I|␠I|␠is|.|3 4 4 4
3|␠about␠it.␠I|␠I|␠to|.|␠to|3 4 4 4

 offplan ␠but␠I.␠I · 'm..␠to · ␠feel...

 swap ␠but␠the.. · ␠I␠so␠is. · ␠I␠to.␠to

 cut ␠but␠:. · ␠I␠␠I. · ␠am␠␠the␠to

### A8902 ␠but␠I␠I␠I'm␠a␠make␠I'm␠I␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠I|␠I|␠I|1 1 3 1
2|␠sure␠how␠to␠go|'m|␠a|␠make|␠I|3 3 1 1
3|␠about␠it.␠I|'m|␠I|␠I|␠I|3 1 3 3

 offplan ␠but␠rather␠I␠I · 'm␠a'm␠the · ␠only␠abut␠to

 swap ␠but␠but␠I␠I · 'm␠a␠make␠I · 'm␠I␠make␠I

 cut ␠but␠I␠Iy · ␠have␠I␠Iy · ␠a␠I␠Iy

### B8901 ␠but␠I␠to␠fruit␠and␠that␠I␠fruit␠and␠I␠to␠fruit 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠I|␠to|␠fruit|3 4 4 4
2|␠sure␠how␠to␠go|␠and|␠that|␠I|␠fruit|4 4 4 4
3|␠about␠it.␠I|␠and|␠I|␠to|␠fruit|4 4 4 4

 offplan ␠but␠I.␠what · ␠I␠have␠is␠have · ␠to␠and.␠fruit

 swap ␠but␠I␠to␠fruit · ␠and␠that␠I␠fruit · ␠and␠I␠to␠fruit

 flip ␠but␠I␠to␠fruit · ␠and␠that␠I␠fruit · ␠and␠I␠to␠fruit

 cut ␠but␠too␠that · ␠I␠ito␠i · ␠have␠too␠i

### B8902 ␠but␠I␠I␠I'm␠I␠I␠I'm␠I,␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠I|␠I|␠I|2 1 1 1
2|␠sure␠how␠to␠go|'m|␠I|␠I|␠I|2 1 1 1
3|␠about␠it.␠I|'m|␠I|,|␠I|2 1 1 1

 offplan ␠but␠I␠I␠But · ␠I'm␠have␠I · ␠have␠feeling␠been␠I

 swap ␠but␠I␠I␠I · 'm␠I␠I␠I · 'm␠I,␠I

 flip ␠but␠I␠I␠I · 'm␠I␠I␠I · 'm␠I,␠I

 cut ␠but␠I.␠I · 'm'd,␠I · 'm␠I,␠I

### C8901 ␠but␠my␠I␠and␠veg␠not␠I␠my␠diet␠I␠I␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠my|␠I|␠and|2 1 2 2
2|␠sure␠how␠to␠go|␠veg|␠not|␠I|␠my|2 1 1 2
3|␠about␠it.␠I|␠diet|␠I|␠I|␠I|3 3 1 1

 offplan ␠but␠I␠I␠and · ␠veg␠have␠I␠and · ␠veg␠problems␠I␠and

 swap ␠but␠my␠I␠and · ␠veg␠not␠I␠not · ␠being␠my␠I␠and

 flip ␠but␠I␠I␠and · ␠I␠my␠I␠and · ␠I␠my␠I␠and

 cut ␠but␠my␠my. · ␠I... · ␠I␠my␠my.

### C8902 ␠but␠I.␠is␠aing␠a,␠and,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠I|.|␠is|1 1 1 1
2|␠sure␠how␠to␠go|␠a|ing|␠a|,|1 1 1 1
3|␠about␠it.␠I|␠and|,|,|,|1 1 1 1

 offplan ␠but␠I␠but␠is · ␠a␠a␠a, · ␠a␠a␠a,

 swap ␠but␠I.␠is · ␠aing␠a, · ␠problem,,,

 flip ␠but␠I.␠is · ␠aing␠a, · ␠and,,,

 cut ␠but␠iss␠is · ␠aing,, · ␠and,,,

### D8901 ␠but␠the␠I␠and␠veg␠have␠I␠I'm␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠the|␠I|␠and|1 1 1 1
2|␠sure␠how␠to␠go|␠veg|␠have|␠I|␠I|1 1 1 1
3|␠about␠it.␠I|'m|␠the|␠the|␠and|3 1 1 1

 offplan ␠but␠I␠I␠and · ␠veg␠haveve␠I · ␠been␠been␠I␠and

 swap ␠but␠the␠I␠and · ␠veg␠have␠I␠I · 'm␠the␠the␠and

 flip ␠but␠the␠I␠and · ␠veg␠have␠I␠I · 'm␠the␠the␠and

 cut ␠but␠the␠the␠de · hydr,␠are␠of · ␠the␠the␠the,

### D8902 ␠but␠I␠I␠of␠course␠I␠I␠of␠course␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠I|␠I|␠of|4 1 4 1
2|␠sure␠how␠to␠go|␠course|␠I|␠I|␠of|3 1 1 1
3|␠about␠it.␠I|␠course|␠I|␠I|␠of|3 3 3 1

 offplan ␠but␠I␠I␠me · ␠I␠I␠I␠to · ␠eat␠fruit␠I␠my

 swap ␠but␠I␠I␠of · ␠course␠I␠I␠of · ␠course␠I␠I␠of

 flip ␠but␠I␠I␠of · ␠course␠I␠I␠of · ␠course␠I␠I␠of

 cut ␠but␠I␠I␠I · ␠a␠I␠I␠of · ␠a␠I␠I␠of

### E8901 ␠but␠and␠I␠the␠only␠my␠I␠the␠only␠I␠I␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠and|␠I|␠the|3 3 1 1
2|␠sure␠how␠to␠go|␠only|␠my|␠I|␠the|3 3 1 1
3|␠about␠it.␠I|␠only|␠I|␠I|␠the|3 3 1 1

 offplan ␠but␠I␠I␠I · 'm␠my␠the␠to · ␠a␠and,␠the

 swap ␠but␠and␠I␠the · ␠only␠my␠I␠the · ␠only␠I␠I␠the

 flip ␠but␠and␠I␠the · ␠only␠my␠I␠the · ␠only␠I␠I␠the

 cut ␠but␠and.. · ␠I␠and.. · ␠I␠and..

### E8902 ␠but␠rather␠a␠a␠whole␠I␠a,␠I␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠but␠I'm␠not|␠but|␠rather|␠a|␠a|1 1 1 1
2|␠sure␠how␠to␠go|␠whole|␠I|␠a|,|1 1 1 1
3|␠about␠it.␠I|␠I|␠a|␠a|␠a|1 1 1 1

 offplan ␠but␠rather␠but␠I · 'm␠been␠a␠a · ␠bit␠and␠a,

 swap ␠but␠rather␠a␠a · ␠few␠I␠a, · ␠I␠I␠a␠a

 flip ␠but␠rather␠a␠a · ␠whole␠I␠a, · ␠I␠I␠a␠a

 cut ␠but␠and␠a␠a · ␠few,␠a, · ␠a,␠a,

## 91 GUM_textbook_evoethics-34 

输入 There are just too many possible moral truths and too many ways 

原生 ␠to␠interpret␠them.␠The␠problem␠is␠that␠we␠have␠no␠way 

原文 ␠in␠which␠evolution␠could␠have␠“pushed”␠our␠moral␠beliefs

### A8901 ␠to␠the␠to␠to␠make␠to.␠the␠moral... 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠the|␠to|␠to|4 3 4 4
2|␠The␠problem␠is␠that|␠make|␠to|.|␠the|4 4 4 4
3|␠we␠have␠no␠way|␠moral|.|.|.|3 4 4 4

 offplan ␠to␠to␠to␠to · ␠think␠them␠them␠to · ␠be␠The.␠But

 swap ␠to␠be␠to␠to · ␠be... · ␠What␠to..

 cut ␠to␠the␠to␠to · ␠think␠.. · ␠.␠:␠to

### A8902 ␠to␠the␠to␠to␠make␠to␠make␠to␠to␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠the|␠to|␠to|1 3 3 1
2|␠The␠problem␠is␠that|␠make|␠to|␠make|␠to|3 1 3 1
3|␠we␠have␠no␠way|␠to|␠to|␠to|␠to|3 1 3 1

 offplan ␠to␠the␠to␠the · ␠moral␠express␠a␠the · ␠to␠tomake␠can

 swap ␠to␠the␠to␠to · ␠make␠to␠make␠to · ␠to␠to␠to␠to

 cut ␠to␠can,o · ,,,s · ,␠to,.

### B8901 ␠to␠to␠to␠to␠think␠to␠to␠the␠point␠to␠to␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠to|␠to|␠to|3 3 4 4
2|␠The␠problem␠is␠that|␠think|␠to|␠to|␠the|3 3 4 4
3|␠we␠have␠no␠way|␠point|␠to|␠to|␠to|4 4 4 4

 offplan ␠to␠to␠to␠to · ␠them␠the.␠the · ...␠the

 swap ␠to␠to␠to␠to · ␠think␠to␠to␠the · ␠point␠to␠to␠to

 flip ␠to␠to␠to␠to · ␠think␠to␠to␠the · ␠point␠to␠to␠to

 cut ␠to␠too␠to · ␠be␠too␠to · ␠many␠too␠to

### B8902 ␠to␠be,␠how␠can␠question,␠can␠be␠be,␠be 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠be|,|␠how|1 1 1 1
2|␠The␠problem␠is␠that|␠can|␠question|,|␠can|2 1 1 1
3|␠we␠have␠no␠way|␠be|␠be|,|␠be|2 1 1 1

 offplan ␠to␠solve␠to␠to · ␠be␠mind␠think␠But · ␠what␠there␠there␠be

 swap ␠to␠be,␠how · ␠can␠world,␠can · ␠be␠be,␠be

 flip ␠to␠be,␠how · ␠can␠question,␠can · ␠be␠be,␠be

 cut ␠to␠to,␠of · ␠course,,'s · .,,␠of

### C8901 ␠to␠to␠to␠to␠think␠the␠and␠and␠and␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠to|␠to|␠to|2 1 2 2
2|␠The␠problem␠is␠that|␠think|␠the|␠and|␠and|2 1 2 2
3|␠we␠have␠no␠way|␠and|␠the|␠the|␠and|2 2 2 2

 offplan ␠to␠the␠to␠to · ␠make␠the␠the␠The · ␠to␠The␠the␠The

 swap ␠to␠to␠to␠to · ␠think␠the␠the␠and · ␠the␠of␠the␠and

 flip ␠to␠to␠to␠to · ␠think␠the␠and␠and · ␠and␠the␠the␠and

 cut ␠to␠laws␠are␠to · ␠be␠the.. · ␠...

### C8902 ␠to␠the␠to␠life.␠the.␠life.␠lifes␠is 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠the|␠to|␠life|1 1 1 1
2|␠The␠problem␠is␠that|.|␠the|.|␠life|1 1 1 1
3|␠we␠have␠no␠way|.|␠life|s|␠is|1 1 1 1

 offplan ␠to␠the␠to␠to · ␠make␠the␠a␠to · ␠to␠a␠a’s

 swap ␠to␠the␠to␠life · .␠the.␠life · .␠lifes␠life

 flip ␠to␠the␠to␠life · .␠the.␠life · .␠lifes␠is

 cut ␠to␠tos␠members · ␠of.s␠members · ␠of␠memberss␠members

### D8901 ␠to␠the␠to␠to␠make␠the␠the␠the␠moral␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠the|␠to|␠to|1 1 1 1
2|␠The␠problem␠is␠that|␠make|␠the|␠the|␠the|1 1 1 1
3|␠we␠have␠no␠way|␠moral|␠the|␠the|␠the|1 1 1 1

 offplan ␠to␠the␠to␠to · ␠understand␠the␠the␠The · or␠of␠and␠and

 swap ␠to␠the␠to␠to · ␠make␠the␠the␠the · ␠moral␠the␠the␠the

 flip ␠to␠the␠to␠to · ␠make␠the␠the␠the · ␠moral␠the␠the␠the

 cut ␠to␠the␠to␠of · ␠the␠the␠the␠of · ␠the␠the␠the␠of

### D8902 ␠to␠the␠to␠of␠to␠to␠the␠of␠to␠to␠to␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠the|␠to|␠of|4 3 1 1
2|␠The␠problem␠is␠that|␠to|␠to|␠the|␠of|3 3 3 1
3|␠we␠have␠no␠way|␠to|␠to|␠to|␠of|3 3 3 1

 offplan ␠to␠be␠to␠to · ␠be␠But␠make␠the · ␠moral␠But␠the␠to

 swap ␠to␠the␠to␠of · ␠to␠to␠the␠of · ␠to␠to␠to␠of

 flip ␠to␠the␠to␠of · ␠to␠to␠the␠of · ␠to␠to␠to␠of

 cut ␠to␠to␠to␠can · ␠make.␠the␠to · ␠to␠to␠the␠to

### E8901 ␠to␠to␠to␠to␠think␠the␠the␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠to|␠to|␠to|2 1 1 3
2|␠The␠problem␠is␠that|␠think|␠the|␠the|␠the|3 3 3 3
3|␠we␠have␠no␠way|␠the|␠the|␠the|␠the|3 3 3 3

 offplan ␠to␠to␠to␠to · ␠think␠the␠the␠the · ␠the␠the.␠the

 swap ␠to␠to␠to␠to · ␠think␠the␠the␠the · ␠the␠the␠the␠the

 flip ␠to␠to␠to␠to · ␠think␠the␠the␠the · ␠the␠the␠the␠the

 cut ␠to␠to␠of␠to · ␠be␠the␠of␠to · ␠to␠to..

### E8902 ␠to␠the␠a␠to␠them␠a␠a␠them␠to␠a␠a. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠to␠interpret␠them.|␠to|␠the|␠a|␠to|1 1 1 1
2|␠The␠problem␠is␠that|␠them|␠a|␠a|␠them|1 1 1 1
3|␠we␠have␠no␠way|␠to|␠a|␠a|.|1 1 1 1

 offplan ␠to␠the␠to␠to · ␠understand␠the␠a␠them · ..␠a.

 swap ␠to␠the␠a␠to · ␠them␠a␠a␠them · ␠to␠a␠a.

 flip ␠to␠the␠a␠to · ␠them␠a␠a␠them · ␠to␠a␠a.

 cut ␠to␠of␠a, · ␠b.␠a. · ␠b␠b␠a␠a

## 92 GUM_textbook_evoethics-7 

输入 We seem to think moral questions have correct answers; that the correct answers are made correct by objective moral facts; that moral facts 

原生 ␠are␠objective;␠that␠the␠correct␠answers␠to␠moral␠questions␠are␠objective 

原文 ␠are␠wholly␠determined␠by␠circumstances;␠and␠that,␠by␠engaging␠in

### A8901 ␠are␠to␠are␠and␠that␠are.␠the␠question␠to␠is. 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠to|␠are|␠and|4 4 4 4
2|␠the␠correct␠answers␠to|␠that|␠are|.|␠the|4 4 4 4
3|␠moral␠questions␠are␠objective|␠question|␠to|␠is|.|3 4 4 3

 offplan ␠are␠to␠the␠the · ␠objective..␠and · ␠that␠that␠that␠the

 swap ␠are␠to␠are␠and · ␠that␠are.. · ␠But␠to␠is.

 cut ␠are設␠are␠to · ␠the,␠facts␠facts · ....

### A8902 ␠are␠a␠make␠are␠made␠the␠facts␠the␠by␠We␠make␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠a|␠make|␠are|3 3 3 1
2|␠the␠correct␠answers␠to|␠made|␠the|␠facts|␠the|3 1 3 1
3|␠moral␠questions␠are␠objective|␠by|␠We|␠make|␠the|3 1 1 1

 offplan ␠are␠aare␠the · ␠basis␠but␠of␠of · ␠the␠butof.

 swap ␠are␠a␠are␠are · ␠the␠the␠that␠the · ␠correct␠are␠correct␠the

 cut ␠are␠are,␠is · ,,,, · ␠the.,s

### B8901 ␠are␠to␠that␠facts;.␠that␠facts␠are␠to␠to␠facts 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠to|␠that|␠facts|4 3 4 4
2|␠the␠correct␠answers␠to|;|.|␠that|␠facts|4 3 3 4
3|␠moral␠questions␠are␠objective|␠are|␠to|␠to|␠facts|4 3 4 4

 offplan ␠are␠the␠the␠are · ␠of␠the.␠facts · .␠The.␠are

 swap ␠are␠to␠that␠facts · ;.␠that␠facts · ␠are␠to␠to␠facts

 flip ␠are␠to␠that␠facts · ;.␠that␠facts · ␠are␠to␠to␠facts

 cut ␠are␠to␠that␠are · ␠to␠to␠thats · .␠thatos

### B8902 ␠are␠the,␠facts.␠that,␠facts.␠that,␠facts 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠the|,|␠facts|2 1 1 1
2|␠the␠correct␠answers␠to|.|␠that|,|␠facts|1 1 1 1
3|␠moral␠questions␠are␠objective|.|␠that|,|␠facts|1 1 1 1

 offplan ␠are␠facts␠facts␠but · ␠are␠are␠are␠But · ␠what␠facts␠facts␠a

 swap ␠are␠the,␠facts · .␠that,␠facts · .␠that,␠facts

 flip ␠are␠the,␠facts · .␠that,␠facts · .␠that,␠facts

 cut ␠are␠are,␠of · ␠course,,␠of · ␠course␠and,␠of

### C8901 ␠are␠the;␠and␠that␠basis;␠and␠that␠other;␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠the|;|␠and|2 2 1 2
2|␠the␠correct␠answers␠to|␠that|␠basis|;|␠and|2 1 1 2
3|␠moral␠questions␠are␠objective|␠that|␠other|;|␠and|2 1 1 2

 offplan ␠are␠the␠the␠and · ␠that␠of;␠and · ␠that␠and;␠and

 swap ␠are␠are␠that␠and · ␠that␠of␠and␠and · ␠that␠the;␠and

 flip ␠are␠the;␠and · ␠that␠of;␠that · ␠are␠the;␠and

 cut ␠are␠the␠the. · ␠The␠of␠of. · ␠The...

### C8902 ␠are␠a␠a␠beliefs␠about␠the,␠facts␠about␠the.␠beliefs 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠a|␠a|␠beliefs|1 1 1 1
2|␠the␠correct␠answers␠to|␠about|␠the|,|␠facts|1 1 1 1
3|␠moral␠questions␠are␠objective|␠about|␠the|.|␠beliefs|1 1 1 1

 offplan ␠are␠a␠a␠facts · ␠about␠the␠that␠facts · ␠about␠the␠about's

 swap ␠are␠a␠a␠beliefs · ␠about␠the,␠facts · ␠about␠the.␠beliefs

 flip ␠are␠a␠are␠beliefs · ␠about␠the,␠facts · ␠about␠the.␠beliefs

 cut ␠are␠are␠are␠facts · ␠aboutreds␠facts · .reds␠facts

### D8901 ␠are␠the␠are␠are␠the␠the␠facts␠the␠the␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠the|␠are|␠are|1 1 1 1
2|␠the␠correct␠answers␠to|␠the|␠the|␠facts|␠the|1 1 1 1
3|␠moral␠questions␠are␠objective|␠the|␠the|␠the|␠the|1 1 1 1

 offplan ␠are␠the␠are␠and · ␠are␠the␠the␠that · ␠are␠and␠and␠and

 swap ␠are␠the␠are␠are · ␠the␠the␠facts␠the · ␠the␠the␠the␠the

 flip ␠are␠the␠are␠are · ␠the␠the␠facts␠the · ␠the␠the␠the␠the

 cut ␠are␠the␠the␠of · ␠the␠the␠facts␠of · ␠the␠the␠facts␠of

### D8902 ␠are␠a␠are␠are␠objective␠but␠the␠of␠are␠but␠facts␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠a|␠are|␠are|3 3 3 1
2|␠the␠correct␠answers␠to|␠objective|␠but|␠the|␠of|3 3 3 1
3|␠moral␠questions␠are␠objective|␠are|␠but|␠facts|␠of|3 3 3 1

 offplan ␠are␠a␠are␠are · ␠objective␠but␠the␠facts · ␠are␠the␠are␠are

 swap ␠are␠a␠are␠are · ␠objective␠but␠the␠of · ␠are␠but␠facts␠of

 flip ␠are␠a␠are␠are · ␠objective␠but␠the␠of · ␠are␠but␠facts␠of

 cut ␠are␠are␠are␠are · ␠objective.␠the␠are · ␠are.␠the␠are

### E8901 ␠are␠the␠the␠the␠basis␠of␠the␠the␠the␠of␠of␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠the|␠the|␠the|3 3 3 3
2|␠the␠correct␠answers␠to|␠basis|␠of|␠the|␠the|3 3 3 3
3|␠moral␠questions␠are␠objective|␠the|␠of|␠of|␠the|3 3 3 3

 offplan ␠are␠the␠the␠the · ␠basis␠basis␠of␠the · ␠correct␠morality␠of␠the

 swap ␠are␠the␠the␠the · ␠basis␠of␠the␠the · ␠the␠of␠of␠the

 flip ␠are␠the␠the␠the · ␠basis␠of␠the␠the · ␠the␠of␠of␠the

 cut ␠are␠up␠the␠of · ␠the␠facts␠of␠of · ␠and␠and␠of␠of

### E8902 ␠are␠a␠a,␠a␠and␠a,␠and␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠are␠objective;␠that|␠are|␠a|␠a|,|1 1 1 1
2|␠the␠correct␠answers␠to|␠a|␠and|␠a|,|1 1 1 1
3|␠moral␠questions␠are␠objective|␠and|␠a|␠a|␠a|1 1 1 1

 offplan ␠are␠the␠a␠the · ␠basis␠and␠a, · ␠and␠the␠a,

 swap ␠are␠a␠a, · ␠a␠and␠a, · ␠and␠a␠a␠a

 flip ␠are␠a␠a, · ␠a␠and␠a, · ␠and␠a␠a␠a

 cut ␠are␠the␠a, · ␠and,␠a, · ␠and,␠a,

## 93 GUM_vlog_pregnant-41 

输入 Because in my area you'd have to self-refer, so I haven't had 

原生 ␠a␠chance␠to␠do␠that␠yet.␠I've␠been␠working␠on 

原文 ␠any␠kind␠of␠appointment␠or␠checkups␠or␠anything␠but␠I␠have

### A8901 ␠a␠to.␠the␠to..␠the␠to..␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠a|␠to|.|␠the|3 4 4 4
2|␠that␠yet.␠I|␠to|.|.|␠the|3 4 4 4
3|'ve␠been␠working␠on|␠to|.|.|␠the|4 4 4 3

 offplan ␠a␠to.␠the · ␠to..␠the · ␠to..␠the

 swap ␠a␠experience.␠I · 'm␠to.↵↵␠to · ␠be␠to.↵↵␠to

 cut ␠a␠the,␠to · ␠the.,␠to · ␠the,,␠to

### A8902 ␠a␠ayou␠it␠in␠in␠but␠I␠have␠but␠been␠I 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠a|␠a|you|␠it|1 1 1 1
2|␠that␠yet.␠I|␠in|␠in|␠but|␠I|3 1 1 1
3|'ve␠been␠working␠on|␠have|␠but|␠been|␠I|3 1 3 1

 offplan ␠a␠a↵↵. · ␠I␠but␠�␠I · 'm␠a␠but␠the

 swap ␠a␠ayou␠I · ␠in␠in␠been␠I · ␠in␠I␠been␠been

 cut ␠a␠I,. · ␠I␠I␠I, · ␠I␠I␠I,

### B8901 ␠to␠to␠to␠the␠the␠to␠to␠that␠the␠to␠to␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠to|␠to|␠to|␠the|3 4 4 4
2|␠that␠yet.␠I|␠the|␠to|␠to|␠that|3 4 4 4
3|'ve␠been␠working␠on|␠the|␠to|␠to|␠the|3 4 4 4

 offplan ␠a␠experience.␠since · ␠I␠is␠is␠is · ␠is␠I↵↵␠what

 swap ␠to␠to␠to␠the · ,␠to␠to␠the · ␠the␠to␠to␠the

 flip ␠to␠to␠to␠the · ,␠to␠to␠that · ␠the␠to␠to␠the

 cut ␠to␠too␠to · ␠the␠too␠to · ␠the␠too␠you

### B8902 ␠to␠to,␠you␠know␠that,␠you␠know␠I,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠to|␠to|,|␠you|2 1 1 1
2|␠that␠yet.␠I|␠know|␠that|,|␠you|1 1 1 1
3|'ve␠been␠working␠on|␠know|␠I|,|␠you|2 1 1 1

 offplan ␠to␠chance␠any␠But · ␠I've␠I␠I · 've␠been␠been␠I

 swap ␠to␠to,␠you · ␠know␠that,␠you · ␠know␠I,␠you

 flip ␠to␠to,␠you · ␠know␠that,␠you · ␠know␠I,␠you

 cut ␠to␠I,␠of · ␠course,,␠of · ␠course,,␠of

### C8901 ␠the␠meetings␠my␠I've␠yet␠my␠I've␠my␠my␠my 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠the|␠meetings|␠my|␠I|2 1 2 1
2|␠that␠yet.␠I|'ve|␠yet|␠my|␠I|1 1 2 1
3|'ve␠been␠working␠on|'ve|␠my|␠my|␠my|2 1 2 1

 offplan ␠the␠and␠the␠I · ␠have␠for␠I␠and · ␠I.↵↵␠I␠and

 swap ␠the␠my␠my␠I · ␠have␠my␠my␠and · ␠my␠other␠my␠and

 flip ␠the␠meetings␠my␠I · 've␠my␠my␠I · ␠have␠my␠my␠I

 cut ␠the,␠yet, · ␠I␠of,, · ␠I,,,

### C8902 ␠a␠a,␠access␠to␠the,'s␠to␠the,'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠a|␠a|,|␠access|2 1 1 1
2|␠that␠yet.␠I|␠to|␠the|,|'s|1 1 1 1
3|'ve␠been␠working␠on|␠to|␠the|,|'s|1 1 1 1

 offplan ␠a␠a␠for␠access · ␠to␠a␠been␠for · ␠access␠I.␠I

 swap ␠a␠a,␠access · ␠to␠the,'s · ,␠the,'s

 flip ␠a␠a,␠access · ␠to␠the,'s · ,␠the,'s

 cut ␠a,s's · ,,s, · ␠orers,

### D8901 ␠a␠the␠the␠and␠I␠the␠the␠and␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠a|␠the|␠the|␠and|1 1 1 1
2|␠that␠yet.␠I|␠I|␠the|␠the|␠and|1 1 1 1
3|'ve␠been␠working␠on|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ␠a␠a␠and␠I · ␠haven␠to␠I␠and · ␠I␠to␠I␠and

 swap ␠a␠the␠the␠and · ␠I␠the␠the␠and · ␠the␠the␠the␠and

 flip ␠a␠the␠the␠and · ␠I␠the␠the␠and · ␠the␠the␠the␠and

 cut ␠a␠the␠the, · ␠so,␠the, · ␠the,,,

### D8902 ␠to␠I␠I␠of␠course␠I␠I␠of␠course␠I␠I␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠to|␠I|␠I|␠of|3 1 1 1
2|␠that␠yet.␠I|␠course|␠I|␠I|␠of|1 1 1 1
3|'ve␠been␠working␠on|␠course|␠I|␠I|␠of|3 1 1 1

 offplan ␠to␠I␠I␠been · ␠to␠I␠I␠to · ␠go␠I␠I␠of

 swap ␠to␠I␠I␠of · ␠course␠I␠I␠of · ␠course␠I␠I␠of

 flip ␠to␠I␠I␠of · ␠course␠I␠I␠of · ␠course␠I␠I␠of

 cut ␠to␠I,, · ␠and␠I,␠have · ␠to␠I,␠have

### E8901 ␠a␠and␠the␠the␠the␠and␠the␠the␠and␠the␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠a|␠and|␠the|␠the|2 3 1 1
2|␠that␠yet.␠I|␠the|␠and|␠the|␠the|3 3 1 1
3|'ve␠been␠working␠on|␠and|␠the|␠the|␠the|3 1 1 1

 offplan ␠a␠experience␠I␠the · ␠other␠and.␠the · ␠other␠and␠I␠the

 swap ␠a␠and␠the␠the · ␠the␠and␠the␠the · ␠and␠the␠the␠the

 flip ␠a␠and␠the␠the · ␠the␠and␠the␠the · ␠and␠the␠the␠the

 cut ␠a␠and.. · ␠I␠and.. · ␠I␠and..

### E8902 ␠any␠a␠a,␠uh␠and␠a,␠uh␠have␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠a␠chance␠to␠do|␠any|␠a|␠a|,|1 1 1 1
2|␠that␠yet.␠I|␠uh|␠and|␠a|,|1 1 1 1
3|'ve␠been␠working␠on|␠uh|␠have|␠a|␠a|1 1 1 1

 offplan ␠any.␠a␠yet · .↵↵␠I.. · ␠not␠a↵↵↵↵

 swap ␠any␠a␠a, · ␠uh␠and␠a, · ␠uh␠have␠a␠a

 flip ␠any␠a␠a, · ␠uh␠and␠a, · ␠uh␠have␠a␠a

 cut ␠the,␠a, · ␠uh,␠a, · ␠uh,␠a,

## 94 GUM_textbook_grit-48 

输入 In true grit fashion, for your next try, you study those items on your list where 

原生 ␠you␠can␠make␠a␠difference.␠You␠can␠make␠a␠difference␠by 

原文 ␠you␠found␠you␠needed␠a␠bit␠more␠information,␠and␠then␠you

### A8901 ␠you␠to␠is␠to␠make␠to..␠.␠to.␠to 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠to|␠is|␠to|3 4 4 4
2|␠difference.␠You␠can|␠make|␠to|.|.|4 4 4 4
3|␠make␠a␠difference␠by|␠.|␠to|.|␠to|3 4 4 4

 offplan ␠you␠are␠is␠you · ␠are␠and.␠you · ␠are␠to..

 swap ␠you␠to␠is␠to · ␠find␠to.. · ␠a␠to.␠to

 cut ␠you␠the␠you. · ␠You␠␠is. · ␠You␠␠those.

### A8902 ␠you␠have␠make␠you␠a␠and␠make␠the␠most␠You␠you␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠have|␠make|␠you|1 3 1 1
2|␠difference.␠You␠can|␠a|␠and|␠make|␠the|3 1 1 1
3|␠make␠a␠difference␠by|␠most|␠You|␠you|␠you|3 1 3 1

 offplan ␠you␠have␠you␠are · ␠a␠you.␠have · ␠you␠for␠you␠you

 swap ␠you␠have␠you␠you · ␠have␠and␠make␠the · ␠most␠you␠make␠you

 cut ␠you␠you␠you, · ␠and.␠you, · ␠and␠you␠you,

### B8901 ␠you␠you␠to␠you␠to␠you␠to␠you␠to␠you␠to␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠you|␠to|␠you|3 4 4 4
2|␠difference.␠You␠can|␠to|␠you|␠to|␠you|4 3 4 4
3|␠make␠a␠difference␠by|␠to|␠you|␠to|␠you|4 3 4 4

 offplan ␠you␠can␠is␠is · ␠a␠and.␠the · ␠is.␠is␠is

 swap ␠you␠you␠to␠you · ␠to␠you␠to␠you · ␠to␠you␠to␠you

 flip ␠you␠you␠to␠you · ␠to␠you␠to␠you · ␠to␠you␠to␠you

 cut ␠you␠too␠you · ␠to␠to␠to␠you · ␠to␠to␠to␠you

### B8902 ␠you␠you,␠you␠can␠to,␠you␠can␠you,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠you|,|␠you|2 1 1 1
2|␠difference.␠You␠can|␠can|␠to|,|␠you|2 1 1 1
3|␠make␠a␠difference␠by|␠can|␠you|,|␠you|2 1 1 1

 offplan ␠you␠have␠is␠You · ␠have0.␠But · ␠you0␠have␠a

 swap ␠you␠you,␠you · ␠can␠to,␠you · ␠can␠you,␠you

 flip ␠you␠you,␠you · ␠can,,␠you · ␠can␠you,␠you

 cut ␠you␠you,␠of · ␠course␠you,␠of · ␠course,,␠of

### C8901 ␠you␠are␠your␠and␠you␠your␠your␠and␠your␠your␠your␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠are|␠your|␠and|2 2 2 2
2|␠difference.␠You␠can|␠you|␠your|␠your|␠and|2 1 2 2
3|␠make␠a␠difference␠by|␠your|␠your|␠your|␠and|2 1 2 2

 offplan ␠you␠are␠are␠and · ␠what␠best␠your␠and · ␠are␠You␠you␠You

 swap ␠you␠are␠your␠and · ␠you␠your␠your␠and · ␠your␠your␠your␠and

 flip ␠you␠are␠your␠and · ␠you␠your␠your␠and · ␠you␠your␠your␠and

 cut ␠you␠your␠are␠your · ␠most␠your,. · ␠You␠your␠your,

### C8902 ␠you␠the␠is␠is␠a␠the.,␠and␠the,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠the|␠is|␠is|1 1 1 1
2|␠difference.␠You␠can|␠a|␠the|.|,|1 1 1 1
3|␠make␠a␠difference␠by|␠and|␠the|,|,|1 1 1 1

 offplan ␠you␠the␠a␠is · ␠the..␠The · ␠answer␠is␠is␠is

 swap ␠you␠thes␠is · ␠a␠the., · ␠and␠the,,

 flip ␠you␠thes␠is · ␠a␠the., · ␠and␠the,,

 cut ␠youress␠is · ␠thered., · ␠canress,

### D8901 ␠you␠the␠the␠and␠you␠the␠the␠and␠you␠the␠the␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠the|␠the|␠and|1 1 1 1
2|␠difference.␠You␠can|␠you|␠the|␠the|␠and|1 1 1 1
3|␠make␠a␠difference␠by|␠you|␠the|␠the|␠you|1 1 1 1

 offplan ␠you␠are␠you␠you · ␠are␠the␠and␠and · ␠you␠team␠and␠and

 swap ␠you␠the␠the␠and · ␠you␠the␠the␠and · ␠you␠the␠the␠you

 flip ␠you␠the␠the␠and · ␠you␠the␠the␠and · ␠you␠the␠the␠you

 cut ␠you␠the␠the, · ␠most,␠of, · ␠and,,,

### D8902 ␠you␠you␠you␠of␠a␠but␠you␠of␠a␠but␠of␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠you|␠you|␠of|3 3 1 1
2|␠difference.␠You␠can|␠a|␠but|␠you|␠of|3 1 1 1
3|␠make␠a␠difference␠by|␠a|␠but|␠of|␠of|3 3 1 1

 offplan ␠you␠youWhat␠can · ␠you␠but␠You␠be · ␠You␠You␠You?

 swap ␠you␠you␠you␠of · ␠a␠but␠you␠of · ␠a␠but␠of␠of

 flip ␠you␠you␠you␠of · ␠a␠but␠you␠of · ␠a␠but␠you␠of

 cut ␠you␠you␠you␠have · ␠to␠you␠you␠you · ␠have␠you␠you␠you

### E8901 ␠you␠the␠you␠the␠best␠and␠the␠the␠theest␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠the|␠you|␠the|2 3 3 1
2|␠difference.␠You␠can|␠best|␠and|␠the|␠the|3 3 1 3
3|␠make␠a␠difference␠by|␠the|est|␠the|␠the|3 3 3 3

 offplan ␠you␠can.␠you · ␠can␠and␠and␠the · .␠and.␠the

 swap ␠you␠the␠you␠the · ␠best␠and␠the␠the · ␠theest␠the␠the

 flip ␠you␠the␠you␠the · ␠best␠and␠the␠the · ␠theest␠the␠the

 cut ␠you␠and.. · ␠are␠and.. · ␠and␠and..

### E8902 ␠you␠have␠a␠a␠strong.␠a,␠a␠a␠a␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠you␠can␠make␠a|␠you|␠have|␠a|␠a|1 1 1 1
2|␠difference.␠You␠can|␠strong|.|␠a|,|1 1 1 1
3|␠make␠a␠difference␠by|␠a|␠a|␠a|␠a|1 1 1 1

 offplan ␠you␠can␠is␠you · ␠are␠to␠a, · ␠and,␠a,

 swap ␠you␠have␠a␠a · ␠strong.␠a, · ␠a␠a␠a␠a

 flip ␠you␠have␠a␠a · ␠strong.␠a, · ␠a␠a␠a␠a

 cut ␠you,␠a, · ␠are,␠a, · ␠and,␠a,

## 95 GUM_podcast_pandemic-37 

输入 Uh, the -- you find a candidate and then first thing you do 

原生 ␠is␠you␠look␠at␠the␠candidate's␠resume␠and␠you␠look␠at 

原文 ␠is,␠is␠animal␠studies␠uh,␠both␠for␠safety␠and␠for

### A8901 ␠is␠to␠is␠the␠--␠to,␠the␠--,,␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠to|␠is|␠the|4 4 4 4
2|␠the␠candidate's␠resume|␠--|␠to|,|␠the|3 4 4 3
3|␠and␠you␠look␠at|␠--|,|,|␠the|3 4 4 3

 offplan ␠is␠to,␠is · ␠to␠first,␠to · ␠do␠--,␠and

 swap ␠is␠to␠is␠the · ␠--␠to,␠the · ␠--,,␠the

 cut ␠is␠is␠the, · ␠you␠the␠the, · ␠the␠the␠the,

### A8902 ␠is␠you␠make␠is␠a␠a␠make␠the␠a,␠that␠a 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠you|␠make|␠is|3 3 3 1
2|␠the␠candidate's␠resume|␠a|␠a|␠make|␠the|3 1 1 1
3|␠and␠you␠look␠at|␠a|,|␠that|␠a|3 1 3 1

 offplan ␠is␠you␠make␠is · ␠a␠amake, · ␠and␠a␠you␠you

 swap ␠is␠you␠make␠is · ␠a␠a␠make␠the · ␠a,␠that␠a

 cut ␠is␠is,, · ␠you,,, · ␠you,,,

### B8901 ␠is␠to␠to␠you␠a␠to␠to␠the␠a␠to␠to␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠to|␠to|␠you|3 3 4 4
2|␠the␠candidate's␠resume|␠a|␠to|␠to|␠the|3 3 4 4
3|␠and␠you␠look␠at|␠a|␠to|␠to|␠you|3 3 4 4

 offplan ␠is␠you␠is␠is · ␠to␠--,␠--↵↵ · Assistant是↵↵␠question

 swap ␠is␠to␠to␠you · ␠a␠to␠to␠you · ␠a␠to␠to␠you

 flip ␠is␠to␠to␠you · ␠a␠to␠to␠the · ␠a␠to␠to␠you

 cut ␠is␠to␠to␠do · ␠a␠to␠the␠you · ␠do␠you␠the␠you

### B8902 ␠is␠you,␠you␠look␠that,␠you␠look,,␠you 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠you|,|␠you|2 1 1 1
2|␠the␠candidate's␠resume|␠look|␠that|,|␠you|2 1 1 1
3|␠and␠you␠look␠at|␠look|,|,|␠you|2 1 1 1

 offplan ␠is␠you␠is␠then · ␠you␠--␠you␠you · ␠do␠--␠you␠then

 swap ␠is␠you,␠you · ␠look␠that,␠you · ␠look,,␠you

 flip ␠is␠you,␠you · ␠look␠that,␠you · ␠look,,␠you

 cut ␠is␠you,␠of · ␠course␠you,␠of · ␠course␠you,␠of

### C8901 ␠is␠your␠your␠then␠you␠your␠your␠and␠you␠your␠your␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠your|␠your|␠then|2 2 2 2
2|␠the␠candidate's␠resume|␠you|␠your|␠your|␠and|2 1 2 1
3|␠and␠you␠look␠at|␠you|␠your|␠your|␠and|2 1 2 2

 offplan ␠is␠you␠the␠and · ␠you␠first␠the␠and · ␠you␠you␠you␠and

 swap ␠is␠your␠then␠then · ␠you␠next␠then␠and · ␠you␠your␠then␠and

 flip ␠is␠your␠your␠then · ␠you␠your␠your␠and · ␠you␠your␠your␠and

 cut ␠is␠the␠the, · ␠you,,, · ␠you,␠the,

### C8902 ␠is␠is␠is␠is␠to␠a␠a's,␠a,'s 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠is|␠is|␠is|1 1 1 1
2|␠the␠candidate's␠resume|␠to|␠a|␠a|'s|1 1 1 1
3|␠and␠you␠look␠at|,|␠a|,|'s|1 1 1 1

 offplan ␠is␠is␠a␠is · ␠to␠a␠a␠is · ␠to␠a␠a's

 swap ␠is␠is␠is␠is · ␠to␠a␠a's · ,␠a,'s

 flip ␠is␠is␠is␠is · ␠to␠a␠a's · ,␠a,'s

 cut ␠is␠is,␠is · ␠to,,, · ␠is,s's

### D8901 ␠is␠the␠the␠and␠the␠the␠the␠the␠the␠the␠the␠and 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠the|␠the|␠and|1 1 1 1
2|␠the␠candidate's␠resume|␠the|␠the|␠the|␠the|3 1 1 1
3|␠and␠you␠look␠at|␠the|␠the|␠the|␠and|1 1 1 1

 offplan ␠is␠the␠the␠and · ␠then␠do␠and␠and · ␠then␠the␠and␠and

 swap ␠is␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠and

 flip ␠is␠the␠the␠and · ␠the␠the␠the␠the · ␠the␠the␠the␠and

 cut ␠is,␠the, · ␠you,␠the␠of · ␠the,,,

### D8902 ␠is␠you␠you␠is␠you␠you␠you␠of␠the␠you␠you␠of 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠you|␠you|␠is|3 3 3 1
2|␠the␠candidate's␠resume|␠you|␠you|␠you|␠of|3 3 3 1
3|␠and␠you␠look␠at|␠the|␠you|␠you|␠of|3 3 3 1

 offplan ␠is␠you␠you␠is · ␠a␠to␠you␠to · ␠a␠you␠you␠is

 swap ␠is␠you␠you␠is · ␠you␠you␠you␠of · ␠the␠you␠you␠of

 flip ␠is␠you␠you␠is · ␠you␠you␠you␠of · ␠the␠you␠you␠of

 cut ␠is␠is␠is␠do · ␠a,,, · ␠a,,,

### E8901 ␠is␠the␠the␠the␠--␠and␠the␠the␠--␠and␠the␠the 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠the|␠the|␠the|3 3 1 3
2|␠the␠candidate's␠resume|␠--|␠and|␠the|␠the|2 3 3 3
3|␠and␠you␠look␠at|␠--|␠and|␠the|␠the|2 3 1 3

 offplan ␠is␠is,, · ␠you␠look␠you␠you · ␠look␠and␠the␠the

 swap ␠is␠the␠the␠the · ␠--␠and␠the␠the · ␠--␠and␠the␠the

 flip ␠is␠the␠the␠the · ␠--␠and␠the␠the · ␠--␠and␠the␠the

 cut ␠is␠is,, · ␠you␠and,, · ␠you␠and,,

### E8902 ␠is␠a␠a,␠uh␠a␠a␠a,␠a␠a, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|␠is␠you␠look␠at|␠is|␠a|␠a|,|1 1 1 1
2|␠the␠candidate's␠resume|␠uh|␠a|␠a|␠a|1 1 1 1
3|␠and␠you␠look␠at|,|␠a|␠a|,|1 1 1 1

 offplan ␠is␠a␠a, · ␠uh␠do␠a, · ␠uh␠to␠a,

 swap ␠is␠a␠a, · ␠uh␠a␠a␠a · ,␠a␠a,

 flip ␠is␠a␠a, · ␠uh␠a␠a␠a · ,␠a␠a,

 cut ␠is,␠a, · ␠you,␠a, · ␠you,␠a,

## 97 train-s2352 

输入 1923年6月黎元洪再度下台後，直系 

原生 军阀吴佩孚、孙传芳、张作 

原文 軍閥直隸省長王承斌重新

### A8901 军派的的势力佔，，直的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|派|的|的|4 4 4 3
2|孚、孙传|势力|佔|，|，|3 4 4 4
3|芳、张作|直|的|的|，|3 4 4 4

 offplan 军軍的的 · 軍派，， · 在佔，，

 swap 军軍的的 · 軍佔，， · ，佔，，

 cut 军出的的 · 軍␠�，， · 以␠�的的

### A8902 军军派系的军，军阀，，军 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|军|派|系|2 2 2 2
2|孚、孙传|的|军|，|军|2 3 2 2
3|芳、张作|阀|，|，|军|3 3 2 2

 offplan 军军系军 · 阀的，军 · 阀，，军

 swap 军军派系 · 的，，直 · 的，，中国

 cut 军的는人 · ，，，人 · ，，，人

### B8901 军的軍政府，政府以政府首的軍政府 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|的|軍|政府|2 2 1 2
2|孚、孙传|，|政府|以|政府|1 2 1 1
3|芳、张作|首|的|軍|政府|1 1 1 1

 offplan 军的軍政府 · ，政府国民政府 · 的的後的

 swap 军的軍政府 · ，政府以政府 · 首的軍政府

 flip 军的軍政府 · ，政府以政府 · 首的軍政府

 cut 军的o的 · 軍子oo · ，到oo

### B8902 军，，政府由，，政府，，，政府 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|，|，|政府|2 1 1 1
2|孚、孙传|由|，|，|政府|2 1 1 1
3|芳、张作|，|，|，|政府|2 1 1 1

 offplan 军军的的 · 代表军（（ · ））））

 swap 军，，政府 · 由，，政府 · ，，，政府

 flip 军，，政府 · 由，，政府 · ，，，政府

 cut 军，，政府 · 由，，政府 · ，，，政府

### C8901 军，，軍的後，後，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|，|，|軍|2 2 2 2
2|孚、孙传|的|後|，|後|2 2 2 2
3|芳、张作|，|，|，|，|2 2 2 2

 offplan 军政府军派 · 的政府，政府 · 首部部政府

 swap 军，，軍 · 的，，後 · ，，，，

 flip 军，，軍 · 的後，後 · ，，，，

 cut 军，，， · ，，，， · ，，，，

### C8902 军出，，直出，，直直，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|出|，|，|1 1 1 1
2|孚、孙传|直|出|，|，|1 1 1 1
3|芳、张作|直|直|，|，|1 1 1 1

 offplan 军军，的 · 軍军，， · ，军，，

 swap 军出，成立 · 党成立，， · 革命出，革命

 flip 军出了，， · 軍，，， · ，，，，

 cut 军大軍， · 由在，， · ，，，，

### D8901 军軍，的以，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|軍|，|的|1 1 1 1
2|孚、孙传|以|，|，|，|1 1 1 1
3|芳、张作|，|，|，|，|1 1 1 1

 offplan 军政府，的 · 以，，， · ，，，，

 swap 军軍，的 · 的政府，， · 的，，，

 flip 军軍，的 · 以，，， · ，，，，

 cut 军，，， · ，，，， · ，，，，

### D8902 军军，，以，，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|军|，|，|1 1 1 1
2|孚、孙传|以|，|，|，|1 1 1 1
3|芳、张作|的|，|，|，|1 1 1 1

 offplan 军军军军 · 军政府，， · 由，，，

 swap 军军，， · 以，，， · 的，，，

 flip 军军，， · 以，，， · 的，，，

 cut 军系，. · 以，，. · 的，，，

### E8901 军的的的军，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|的|的|的|4 4 4 4
2|孚、孙传|军|，|，|，|4 4 4 4
3|芳、张作|，|，|，|，|4 4 4 4

 offplan 军派军军 · 政派军， · 军派军，

 swap 军的的的 · 军，，， · ，，，，

 flip 军的的的 · 军，，， · ，，，，

 cut 军的的， · 由，，， · ，，，，

### E8902 军军在孙中山下在中，军1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|军阀吴佩|军|军|在|孙|1 1 1 1
2|孚、孙传|中山|下|在|中|1 1 1 1
3|芳、张作|，|军|1|，|3 1 1 1

 offplan 军軍1的 · 軍軍1， · 在軍1，

 swap 军军在孙 · 中山下在中 · ，了1，

 flip 军军在孙 · 中山下在中 · ，了1，

 cut 军軍e在 · （「e， · 以「e「

## 98 train-s1063 

输入 《最遊記外傳》是日本漫畫家峰倉和也的漫畫作品《最遊記》的 

原生 外傳。該作品於1999年1 

原文 外傳，故事套用中國神話故事西遊

### A8901 外續,續作篇,。本由,。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|續|,|續|4 4 4 4
2|作品於19|作|篇|,|。|4 4 4 4
3|99年1|本|由|,|。|4 4 4 4

 offplan 外續,續 · 作以,的 · 名《,《

 swap 外本。續 · 發於，的 · 。1。。

 cut 外終,版 · 權為,, · 出版␠,。

### A8902 外後外後篇。《後遊》遊後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|後|外|後|2 3 2 2
2|作品於19|篇|。|《|後|2 2 2 2
3|99年1|遊|》|遊|後|2 3 2 2

 offplan 外後衍生7 · 卷本卷7 · 卷。《7

 swap 外後外後 · 篇。《後 · 遊》》後

 cut 外版外ori · ya。遊ori · ya是遊の

### B8901 外外後外傳《《外傳》外外 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|外|後|外|3 3 1 1
2|作品於19|傳|《|《|外|1 3 1 1
3|99年1|傳|》|外|外|3 1 1 1

 offplan 外本續續 · 。。。作品 · 以以《編

 swap 外外後外 · 傳《《外 · 傳》》外

 flip 外外後外 · 傳《《外 · 傳》》外

 cut 外外o外 · 傳的o的 · 名的oo

### B8902 外,續外傳,,為,,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|,|續|外|2 1 1 1
2|作品於19|傳|,|,|為|2 1 1 1
3|99年1|,|,|,|,|2 1 1 1

 offplan 外後後後 · 編《後《 · 最》》》

 swap 外版續外 · ,,,, · ,,,,

 flip 外版續外 · 版,,為 · 1,,,

 cut 外,,, · 。,,, · ,,,,

### C8901 續後2後半後,後半後,後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|續|後|2|後|2 2 2 2
2|作品於19|半|後|,|後|2 2 2 2
3|99年1|半|後|,|後|2 2 2 2

 offplan 外續續續 · 續作品續續 · 續續續續

 swap 續後2後 · 半後,後 · 半後,後

 flip 續後2後 · 半後,後 · 半後,後

 cut 外後,後 · 續。。。 · 。,,,

### C8902 外外。《以，，，，是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|外|。|《|3 1 1 1
2|作品於19|以|，|，|，|1 1 1 1
3|99年1|，|是|，|，|1 1 1 1

 offplan 外外。版 · 權為為, · 由出版0␠

 swap 外外,後 · 被《為, · 《0》》

 flip 外外。後 · 於出版，出版 · 於後。，

 cut 外外，, · 由為。, · 是,,,

### D8901 外續，200220年22 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|續|，|2|1 1 1 1
2|作品於19|0|0|2|2|1 1 1 1
3|99年1|0|年|2|2|1 1 1 1

 offplan 外續續續 · 續。。的 · 外作品《和

 swap 外續，2 · 0022 · 0年22

 flip 外續，2 · 0022 · 0年22

 cut 外，，, · ,,,, · 。,,,

### D8902 外後，版編作品，《由《，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|後|，|版|4 1 1 1
2|作品於19|編|作品|，|《|4 1 1 1
3|99年1|由|《|，|，|1 1 1 1

 offplan 外續,書 · 名《,以 · 《》》》

 swap 外後，後 · 編作品，。 · 由《，，

 flip 外後，版 · 編作品，《 · 最《，，

 cut 外外外的 · 續。,, · ,外,,

### E8901 外後版。在,2《最》的》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|後|版|。|3 3 3 3
2|作品於19|在|,|2|《|3 3 3 3
3|99年1|最|》|的|》|3 3 3 3

 offplan 續版版版 · 。版《。 · 在版，␠

 swap 外後版。 · 在,2《 · 最》的《

 flip 外後版。 · 在,2《 · 最》的》

 cut 外,。。 · 。。。。 · 。,。。

### E8902 外後作品續篇《作品《最》》《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|外傳。該|外|後|作品|續|3 1 1 3
2|作品於19|篇|《|作品|《|3 3 1 3
3|99年1|最|》|》|《|3 1 1 3

 offplan 外後後續 · 作品故事作品。 · 《《A《

 swap 外後作品續 · 篇《作品《 · 最》》《

 flip 外後作品續 · 篇《作品《 · 最》》《

 cut 外外作品外 · 傳。。。 · 。。.。

## 99 train-s3351 

输入 貝納斯科（義大利語：Beinasco），是義 

原生 大利北部的市鎮，位于義大利北部 

原文 大利皮埃蒙特大區都靈省的一

### A8901 大的的的市市，，位于在，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|的|的|的|4 4 4 3
2|市鎮，位于|市|市|，|，|3 4 4 3
3|義大利北部|位于|在|，|，|3 4 4 3

 offplan 大市的的 · 鎮市，之一 · ，，，␠

 swap 大的的的 · 市市，， · 位于在，，

 cut 大的的的 · 市␠�,， · 位于␠�␠為

### A8902 大的的一個小，，城市位於␠�於位於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|的|的|一個|2 2 2 2
2|市鎮，位于|小|，|，|城市|2 2 2 2
3|義大利北部|位於|␠�|於|位於|2 2 2 2

 offplan 大的之一之一 · ，，，， · 位于，義0

 swap 大的的一個 · 小，，城市 · 位於位于於位于

 cut 大的的的 · 市，，的 · 市，，的

### B8901 大的一個城，，一個的，的城城 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|的|一個|城|3 3 3 1
2|市鎮，位于|，|，|一個|的|3 3 3 1
3|義大利北部|，|的|城|城|3 3 1 1

 offplan 大城城市 · 的的區市 · ，，，市

 swap 大的一個城 · ，，一個的 · ，的城的

 flip 大的一個城 · ，，一個城 · 鎮的城的

 cut 大的e的 · 數的es · 。的es

### B8902 大城，，是地，，是地，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|城|，|，|1 1 1 1
2|市鎮，位于|是|地|，|，|2 1 1 1
3|義大利北部|是|地|，|，|2 1 1 1

 offplan 大法羅的 · 市之一一個一個 · ，城市，，

 swap 大城，， · 是地，， · 是地，，

 flip 大城，， · 是地，， · 是地，，

 cut 大，，， · 是，，， · ，，，，

### C8901 大之一地地點的，地點，，地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|之一|地|地|2 2 2 2
2|市鎮，位于|點|的|，|地|2 3 2 2
3|義大利北部|點|，|，|地|2 2 2 2

 offplan 大城市的義 · 大區城市區 · ，，，義

 swap 大地地地 · 區區的地 · 名，，地

 flip 大之一地地 · 的之一，地 · 點，，地

 cut 大，，， · 一個，，， · ，，，，

### C8902 大之一之一之一，，，，，義，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|之一|之一|之一|1 1 1 1
2|市鎮，位于|，|，|，|，|1 1 1 1
3|義大利北部|，|義|，|，|1 1 1 1

 offplan 大的一的一的 · 市，，， · 位于，，，

 swap 大之一之一的一 · 個，，， · 位于一個，，

 flip 大之一之一之一 · ，，，， · ，義，，

 cut 大斯的的 · 市，，， · 位于，，，

### D8901 大，，的市，，，位于，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|，|，|的|1 1 1 1
2|市鎮，位于|市|，|，|，|1 1 1 1
3|義大利北部|位于|，|，|，|1 1 1 1

 offplan 大城，的 · 市，市並 · 在，，，

 swap 大，，的 · 市，，， · 位于，，，

 flip 大，，的 · 市，，， · 位于，，，

 cut 大，，， · 位于，，， · 意大利，，，

### D8902 大國，之一個，，，位于，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|國|，|之一|1 1 1 1
2|市鎮，位于|個|，|，|，|1 1 1 1
3|義大利北部|位于|，|，|，|1 1 1 1

 offplan 大法首都之一 · ，，，， · 位于，，，

 swap 大國，之一 · 個，，， · 位于，，，

 flip 大國，之一 · 個城市，， · 位于，，，

 cut 大亞，. · 的，，的 · 的，，,

### E8901 大，的義大，，城市在，，義 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|，|的|義|3 3 3 3
2|市鎮，位于|大|，|，|城市|3 3 3 3
3|義大利北部|在|，|，|義|3 3 3 3

 offplan 大城市市的 · 區，，區 · 內，在長

 swap 大，的義 · 大，，城市 · 在，，義

 flip 大，的義 · 大，，城市 · 在，，義

 cut 大的的， · 一個，，， · 位于,，，

### E8902 大之一地義的義地義大羅地義 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|大利北部的|大|之一|地|義|3 1 1 1
2|市鎮，位于|的|義|地|義|3 3 1 3
3|義大利北部|大|羅|地|義|3 1 1 3

 offplan 大之一的一個 · 小城市城市城市 · ，義城市，

 swap 大之一地義 · 的義地義 · 大羅地義

 flip 大之一地義 · 的義地義 · 大羅地義

 cut 大羅e地 · 點，e␠� · 區地e地

## 100 train-s1736 

输入 香港金融管理局則首次引用1995年生效的《銀行業條例》，宣布委任畢馬威會計師事務 

原生 所為香港金融管理局的監管委員會， 

原文 所合夥人彭博倫（Paul␠Brough）

### A8901 所為為為香港，，業務，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|為|為|為|2 4 4 3
2|管理局的監管|香港|，|，|業務|3 4 4 3
3|委員會，|，|，|，|，|4 4 4 3

 offplan 所為為律 · 司銀行，的 · 董事業務，，

 swap 所為為有限公司 · 的，，的 · 會，，監

 cut 所為為為 · 香港發的銀行 · 業付，，

### A8902 所有限公司財就香港為提供就香港的銀行提供 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|有限公司|財|就|2 2 2 2
2|管理局的監管|香港|為|提供|就|2 2 2 2
3|委員會，|香港|的|銀行|提供|2 2 2 2

 offplan 所有限公司為事 · 前␠�銀行2 · 0，22

 swap 所有限公司財就 · 香港為提供就 · 香港的銀行就

 cut 所為為人 · 行銀行銀行人 · 員的銀行人

### B8901 所的公司財務到監董事會的會董事 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|的|公司|財|3 3 3 3
2|管理局的監管|務|到|監|董事|3 3 3 3
3|委員會，|會|的|會|董事|3 3 3 3

 offplan 所公司公司律 · 師、部門律 · 師律師律

 swap 所的公司財 · 務到監董事 · 局的監董事

 flip 所的公司財 · 務到監董事 · 事的會董事

 cut 所到o為 · 其的o銀行 · 業務的oo

### B8902 所，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|，|，|，|1 1 1 1
2|管理局的監管|，|，|，|，|2 1 1 1
3|委員會，|，|，|，|，|2 1 1 1

 offplan 所其，為 · 香港業提供提供 · 具服務年度年度

 swap 所，，， · ，，，， · ，，，，

 flip 所，，， · ，，，， · ，，，，

 cut 所,，律 · 為,,律 · 師,,律

### C8901 所並為為香港銀行銀行銀行業，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|並|為|為|2 2 2 2
2|管理局的監管|香港|銀行|銀行|銀行|2 2 2 2
3|委員會，|業|，|，|後|2 2 2 2

 offplan 所公司有限公司有限公司 · 為為，為 · 香港行提供提供

 swap 所並為為 · 本後，銀行 · 業，，業務

 flip 所並為為 · 香港銀行，銀行 · 業務，，銀行

 cut 所i為為 · 香港i，i · 的i，i

### C8902 所為，，以一個，，為為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|為|，|，|1 1 1 1
2|管理局的監管|以|一個|，|，|3 1 1 1
3|委員會，|為|為|，|，|1 1 1 1

 offplan 所為為， · 提供提供的投資 · 及的服務，

 swap 所為，， · 為，，業務 · ，，，，

 flip 所為，， · 為一個，， · 提供提供，，

 cut 所為為為 · 香港斯，， · 提供會，，

### D8901 所香港，香港會金融，，為，香港， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|香港|，|香港|1 1 1 1
2|管理局的監管|會|金融|，|，|1 1 1 1
3|委員會，|為|，|香港|，|1 1 1 1

 offplan 所為為1 · 02銀行␠ · 旗下銀行提供的

 swap 所香港，香港 · 會公司，， · 為金融香港，

 flip 所香港，香港 · 會金融，， · 為金融香港，

 cut 所，，, · 為，，, · 的,,,

### D8902 所為，，以，，，為監，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|為|，|，|1 1 1 1
2|管理局的監管|以|，|，|，|1 1 1 1
3|委員會，|為|監|，|，|1 1 1 1

 offplan 所為，， · 以香港，， · 的銀行，，

 swap 所為，， · 以，，， · 為監，，

 flip 所為，， · 以，，， · 為監，，

 cut 所公司，為 · 以為,, · 提供提供,,

### E8901 所，以為香港的，的銀行，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|，|以|為|4 4 4 3
2|管理局的監管|香港|的|，|的|4 4 4 4
3|委員會，|銀行|，|，|，|4 4 4 4

 offplan 所有限公司有限公司為 · 香港銀行銀行銀行 · 業，公司的

 swap 所，以為 · 香港的，的 · 銀行，，，

 flip 所，以為 · 香港的，的 · 銀行，，，

 cut 所（（為 · ）））） · 為，（（

### E8902 所「公司「為」」」「「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|所為香港金融|所|「|公司|「|3 1 1 1
2|管理局的監管|為|」|」|」|3 1 1 3
3|委員會，|「|「|「|「|3 1 1 1

 offplan 所為律為 · 銀行銀行銀行銀行 · 業銀行e提供

 swap 所「公司「 · 為」」」 · 「「「「

 flip 所「公司「 · 為」」」 · 「「「「

 cut 所事e␠the · ，ee␠the · ␠firmee␠the

## 101 train-s530 

输入 1777年，席勒開始創作劇本《強盜》，17 

原生 81年完成，1782年出版。 

原文 81年完成，次年1月在曼海

### A8901 88，，他成為，，，1，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|8|，|，|3 4 4 4
2|，178|他|成為|，|，|4 4 4 4
3|2年出版。|，|1|，|，|4 4 4 4

 offplan 88，1 · 77，《 · 強》》》

 swap 88，， · 他出版，1 · 77，，

 cut 8␠1， · 他演《， · 》␠␠，

### A8902 87，他開始《《他，，《他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|7|，|他|3 3 2 2
2|，178|開始|《|《|他|2 2 2 2
3|2年出版。|，|，|《|他|2 2 2 2

 offplan 87年7 · 月，，7 · 月，，7

 swap 8年，他 · 開始《《他 · 》》》》

 cut 8年，德 · 國.，德 · 國，，德

### B8901 88《他》到》》。《，《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|8|《|他|3 3 3 1
2|，178|》|到|》|》|3 1 1 3
3|2年出版。|。|《|，|《|1 3 1 3

 offplan 88他劇 · 本《《《 · 強》》》

 swap 88《他 · 》到》》 · 。《，《

 flip 88《他 · 》到》》 · 。《，《

 cut 8到o書 · ，到o書 · ，到o的

### B8902 88，，他，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|8|，|，|2 1 1 1
2|，178|他|，|，|，|2 1 1 1
3|2年出版。|，|，|，|，|2 1 1 1

 offplan 87年《 · 出版完成開始出版 · 。《《《

 swap 88，， · 他，，， · ，，，，

 flip 88，， · 他，，， · ，，，，

 cut 8年，， · 席，，， · ，，，，

### C8901 887後，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|8|7|後|2 2 2 2
2|，178|，|，|，|，|2 2 2 2
3|2年出版。|，|，|，|，|2 2 2 2

 offplan 88␠1 · 77␠␠ · 177␠

 swap 887後 · ，，，， · ，，，，

 flip 887後 · ，，，， · ，，，，

 cut 8，，， · 他，，， · ，，，，

### C8902 88，，他出，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|8|，|，|1 1 1 1
2|，178|他|出|，|，|1 1 1 1
3|2年出版。|，|，|，|，|1 1 1 1

 offplan 88，， · 他《，， · 》被》》

 swap 88，， · 他出版，， · ，了，，

 flip 88，， · 他出版，， · ，《，，

 cut 8年年， · 他克S開始 · 創作，，，

### D8901 8811年1，，他，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|8|1|1|1 1 1 1
2|，178|年|1|，|，|1 1 1 1
3|2年出版。|他|，|，|，|1 1 1 1

 offplan 8811 · 年，11 · 月劇《《

 swap 8811 · 年1，， · 他，，，

 flip 8811 · 年1，， · 他，，，

 cut 8年，， · 席，，， · ，，，，

### D8902 8年，，席，，，開始，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|年|，|，|1 1 1 1
2|，178|席|，|，|，|1 1 1 1
3|2年出版。|開始|，|，|，|1 1 1 1

 offplan 8年，， · 席《，， · 》《1，

 swap 8年，， · 席，，， · 開始，，，

 flip 8年，， · 席，，， · 開始，，，

 cut 8年1， · 他布，， · 寫，，，

### E8901 8，，《強》，，在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|，|，|《|3 3 3 1
2|，178|強|》|，|，|3 3 4 3
3|2年出版。|在|，|，|，|4 3 3 1

 offplan 8，，， · 他出版，《 · 強》，。

 swap 8，，《 · 強》，， · 在，，，

 flip 8，，《 · 強》，， · 在，，，

 cut 8，，， · 在的，， · 在的，，

### E8902 87《《強《《《強《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|81年完成|8|7|《|《|1 1 1 3
2|，178|強|《|《|《|3 1 1 1
3|2年出版。|強|《|《|《|3 1 1 1

 offplan 87《《 · 強》》》 · 。後》《

 swap 87《《 · 強《《《 · 強《《《

 flip 87《《 · 強《《《 · 強《《《

 cut 8年《《 · 強》》》 · 在，在《

## 102 train-s2278 

输入 元末原城址被廢棄，而在東南部 

原生 的黃土高原上，有一個小城，它 

原文 另築新城，即今臨淄城區。

### A8901 的的的的城城，，則成為，地 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|的|的|的|4 4 4 4
2|上，有一個|城|城|，|，|4 4 4 4
3|小城，它|則|成為|，|地|4 4 4 4

 offplan 的建的的 · 城城，城 · 址以的的

 swap 的開的地 · 點成為，， · ，成為，，

 cut 的立的的 · 地區，，的 · ，為的的

### A8902 的的，則是城了有著，，城 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|的|，|則|2 2 2 2
2|上，有一個|是|城|了|有|2 2 2 2
3|小城，它|著|，|，|城|2 2 2 2

 offplan 的的地區1 · 9017 · 年，，7

 swap 的的的則 · 被，，有 · “城，的

 cut 的，，城 · 址␠was,城 · 址␠was,址

### B8901 的的後的，的城城址的城城 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|的|後|的|1 3 1 1
2|上，有一個|，|的|城|城|1 1 1 1
3|小城，它|址|的|城|城|1 1 1 1

 offplan 的地，村 · ，，，地 · ，的，地

 swap 的的後的 · ，的城城 · 址的城城

 flip 的的後的 · ，的城城 · 址的城城

 cut 的的o的 · 城的oo · ，的oo

### B8902 的城，為明，，為清，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|城|，|為|2 1 1 1
2|上，有一個|明|，|，|為|1 1 1 1
3|小城，它|清|，|，|為|1 1 1 1

 offplan 的，，則 · 是為為為 · 為的，為

 swap 的城，為 · 明，，為 · 清，，為

 flip 的城，為 · 明，，為 · 清，，為

 cut 的，，城 · 址，，， · ，，，，

### C8901 的地，後，，，後，，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|地|，|後|2 2 2 2
2|上，有一個|，|，|，|後|2 2 2 2
3|小城，它|，|，|，|後|2 2 2 2

 offplan 的地區，後 · 世城，後 · 世，後是

 swap 的地地後 · ，，，後 · 人，，，

 flip 的地，後 · ，，，後 · ，，，後

 cut 的山，山 · 勢，，山 · 頂，，山

### C8902 的則、則、被、舊、址，、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|則|、|則|1 1 1 1
2|上，有一個|、|被|、|舊|1 1 1 1
3|小城，它|、|址|，|、|1 1 1 1

 offplan 有有的則 · 是是，， · ，有，，

 swap 的則、則 · 、、、舊 · 、成為、、

 flip 的則、則 · 、被、舊 · 、被，，

 cut 有則城村 · ，則村村 · 有則村，

### D8901 的，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|，|，|，|1 1 1 1
2|上，有一個|，|，|，|，|1 1 1 1
3|小城，它|，|，|，|，|1 1 1 1

 offplan 的鄉，， · 則，有， · ，，，，

 swap 的，，， · ，，，， · ，，，，

 flip 的，，， · ，，，， · ，，，，

 cut 的，，， · ，，，， · ，，，,

### D8902 的後，，則為，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|後|，|，|1 1 1 1
2|上，有一個|則|為|，|，|1 1 1 1
3|小城，它|為|，|，|，|1 1 1 1

 offplan 的城，， · 則址，， · 而東，，

 swap 的為，， · 則，，， · 則，，，

 flip 的後，， · 則為，， · 為，，，

 cut 的，，的 · 城，，， · 的，，，

### E8901 的的的的的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|的|的|的|4 4 4 4
2|上，有一個|的|，|，|，|4 4 4 4
3|小城，它|，|，|，|，|4 4 4 3

 offplan 的地山， · ，，，城 · 址，，，

 swap 的的的的 · 的，，， · ，，，，

 flip 的的的的 · 的，，， · ，，，，

 cut 的的的， · 有，，， · ，，，，

### E8902 的「地了城城」」，「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的黃土高原|的|「|地|了|3 3 1 1
2|上，有一個|城|城|」|」|3 1 1 1
3|小城，它|，|「|「|「|3 3 1 1

 offplan 的一個e地區 · ，建e， · 這，e一個

 swap 的「地了 · 城城」」 · ，「「「

 flip 的「地了 · 城城」」 · ，「「「

 cut 的，e␠the · ␠cityee， · 則ee␠the

## 103 train-s2026 

输入 全鎮農民人均純收入的80%都來自五大支柱產業，田頭已初步培育起草席、 

原生 農業合作社、農業專業合作社、農業專業 

原文 魚苗、牛肉、糧食、廢舊物資

### A8901 農、、、、農、產業發展，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|、|、|、|3 4 4 3
2|農業專業合作社|、|農|、|產業|3 4 4 3
3|、農業專業|發展|，|，|的|4 4 4 4

 offplan 農農、、 · 、、、、 · 、產業、等

 swap 農農、、 · 、、、等 · 六大產業，產業

 cut 農、、、 · 、、、、 · 、、、、

### A8902 農、農農、、農農農等農農 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|、|農|農|2 2 2 2
2|農業專業合作社|、|、|農|農|2 2 2 2
3|、農業專業|農|等|農|農|2 2 2 2

 offplan 農農、農 · 農、、農 · 農，農、

 swap 農、農農 · 、、、農 · 農等農農

 cut 農、,、 · 農、農、 · 農、農、

### B8901 農、、農、“、農、“、農 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|、|、|農|3 3 1 3
2|農業專業合作社|、|“|、|農|3 3 1 3
3|、農業專業|、|“|、|農|3 3 1 3

 offplan 農、農、 · 農、農農 · 、等農農

 swap 農、、農 · 、“、農 · 、“、農

 flip 農、、農 · 、“、農 · 、“、農

 cut 農、、、 · 、、、、 · 、、、農

### B8902 農、、為農，，為農、，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|、|、|為|2 1 1 1
2|農業專業合作社|農|，|，|為|2 1 1 1
3|、農業專業|農|、|，|為|2 2 1 2

 offplan 農、、、 · 、、、、 · 、等、、

 swap 農、、為 · 農，，為 · 農、，為

 flip 農、、為 · 農，，為 · 農、，為

 cut 農、、、 · 、、、、 · 、、、、

### C8901 農、、農、、、、、、，農 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|、|、|農|2 2 2 2
2|農業專業合作社|、|、|、|、|2 2 2 2
3|、農業專業|、|、|，|農|2 2 2 2

 offplan 農、、、 · 、等等等 · 產業產業農，

 swap 農、、、 · 、、、、 · 、、、等

 flip 農、、農 · 、、、、 · 、、，農

 cut 農、、、 · 、、等等 · 1，，，

### C8902 農產業、、、、、、、產業、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|產業|、|、|1 1 1 1
2|農業專業合作社|、|、|、|、|1 1 1 1
3|、農業專業|、|產業|、|、|1 1 1 1

 offplan 農農產品、 · 農農、、 · 農、、、

 swap 農產業、、 · 、業、、 · 、產業、、

 flip 農產業、、 · 、業、、 · 、產業、、

 cut 農、、、 · 、、、、 · 、、、、

### D8901 農農，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|農|，|，|1 1 1 1
2|農業專業合作社|，|，|，|，|1 1 1 1
3|、農業專業|，|，|，|，|1 1 1 1

 offplan 農、、、 · 、、農、 · 農等農農

 swap 農農，， · ，產業，， · ，產業，，

 flip 農農，， · ，，，， · ，，，，

 cut 農、，， · ，，，， · ，，，,

### D8902 農農，、農農、、農農，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|農|，|、|1 1 1 1
2|農業專業合作社|農|農|、|、|1 1 1 1
3|、農業專業|農|農|，|，|1 1 1 1

 offplan 農、、、 · 、產業產業等 · 5產業1，

 swap 農農，、 · 農農、、 · 農農，，

 flip 農農，、 · 農農、、 · 農農，，

 cut 農、，、 · 、、，、 · 、、，、

### E8901 農、、農、、、農、、的產業 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|、|、|農|3 3 3 3
2|農業專業合作社|、|、|、|農|3 3 4 3
3|、農業專業|、|、|的|產業|3 3 3 3

 offplan 農、、、 · 、、、等 · 1產業，，

 swap 農、、農 · 、、、農 · 、、的產業

 flip 農、、農 · 、、、農 · 、、的產業

 cut 農、、、 · 、、、、 · 、、、、

### E8902 農產業、、、、、、、產業農農 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|農業合作社、|農|產業|、|、|3 3 1 3
2|農業專業合作社|、|、|、|、|3 1 1 3
3|、農業專業|、|產業|農|農|3 3 1 1

 offplan 農農、、 · 、、、、 · 、產業農產業

 swap 農產業、、 · 、、、、 · 、產業農農

 flip 農產業、、 · 、、、、 · 、產業農農

 cut 農、、、 · 、、、農 · 業業e農

## 104 train-s1840 

输入 就在峯崎拳一等人快要受襲，守衛地球的艾度蘭 

原生 軍團，突然被一個神秘的生物所攻陷 

原文 打開一個時空裂縫，三人回到六

### A8901 軍軍，，在在，的時，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|軍|軍|，|，|4 3 4 4
2|被一個神秘的|在|在|，|的|4 4 4 4
3|生物所攻陷|時|，|，|，|4 4 4 4

 offplan 軍被，和 · 艾，，的 · 戰，，，

 swap 軍軍，， · ，被，的 · ，，，，

 cut 軍␠ch,的 · 軍␠b,， · 以及␠b,的

### A8902 大，，也在，了被一的，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|大|，|，|也|2 2 2 2
2|被一個神秘的|在|，|了|被|2 2 2 2
3|生物所攻陷|一|的|，|的|2 2 2 2

 offplan 大，就人 · 為的，2 · 0，，0

 swap 大，，卻 · 在，了被 · 艾的，的

 cut ，，，人 · 間，，崎 · 崎，，一

### B8901 ，到後將要到到將要到，將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|，|到|後|將|1 3 1 1
2|被一個神秘的|要|到|到|將|3 1 1 1
3|生物所攻陷|要|到|，|將|3 3 1 1

 offplan ，「軍艾 · 」」」」 · ，「，」

 swap ，到後將 · 要到到將 · 要到，將

 flip ，到後將 · 要到到將 · 要到，將

 cut ，到o將 · 時的oo · ，到oo

### B8902 大，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|大|，|，|，|2 1 1 1
2|被一個神秘的|，|，|，|，|2 1 1 1
3|生物所攻陷|，|，|，|，|2 1 1 1

 offplan 大軍「「 · 」」」」 · 」「「「

 swap 大，，， · ，，，， · ，，，，

 flip 大，，， · ，，，， · ，，，，

 cut 大，，， · ，，，， · ，，，，

### C8901 ，，，後來，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|，|，|，|後|2 2 2 2
2|被一個神秘的|來|，|，|，|2 2 2 2
3|生物所攻陷|，|，|，|，|2 2 2 2

 offplan 大，，卻 · 在，，並 · 在，，，

 swap ，，，後 · 來，，， · ，，，，

 flip ，，，後 · 來，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### C8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|，|，|，|，|1 1 1 1
2|被一個神秘的|，|，|，|，|1 1 1 1
3|生物所攻陷|，|，|，|，|1 1 1 1

 offplan 軍了了， · 他了了， · 他了了，

 swap 軍，，， · ，出，， · ，，，，

 flip ，，，也 · ，是，， · ，，，，

 cut 軍斯，， · 突然斯，， · 斯斯，，

### D8901 大則，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|大|則|，|，|1 1 1 1
2|被一個神秘的|，|，|，|，|1 1 1 1
3|生物所攻陷|，|，|，|，|1 1 1 1

 offplan 大，卻和 · 自己，，， · ，，，，

 swap 大則，， · ，，，， · ，，，，

 flip 大則，， · ，，，， · ，，，，

 cut 大，，， · ，，，， · ，，，,

### D8902 軍軍，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|軍|軍|，|，|1 1 1 1
2|被一個神秘的|在|，|，|，|1 1 1 1
3|生物所攻陷|，|，|，|，|1 1 1 1

 offplan 軍軍，也 · 開始了，了 · 戰的，，

 swap 軍軍，， · 在，，， · ，，，，

 flip 軍軍，， · 在，，， · ，，，，

 cut 軍，，， · ，，，， · ，，，，

### E8901 軍的，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|軍|的|，|，|4 4 4 4
2|被一個神秘的|在|，|，|，|4 4 4 3
3|生物所攻陷|，|，|，|，|4 4 4 3

 offplan 軍軍軍大 · 隊，，， · ，軍，，

 swap 軍的，， · 在，，， · ，，，，

 flip 軍的，， · 在，，， · ，，，，

 cut 軍，，， · ，的，， · ，的，，

### E8902 ·「在「一「「「」「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|軍團，突然|·|「|在|「|3 3 1 1
2|被一個神秘的|一|「|「|「|3 1 1 3
3|生物所攻陷|」|「|「|「|3 1 1 3

 offplan ·被.法 · 被被.了 · 。被.的

 swap ·「在「 · 一「「「 · 」「「「

 flip ·「在「 · 一「「「 · 」「「「

 cut ·j.的 · 斯o.法 · 斯oo法

## 105 train-s1058 

输入 在本集播出後，部份觀眾指出結局不錯， 

原生 但也有觀眾表示，自己對這個故事的期待 

原文 而部份觀眾則指出結局讓人大失所

### A8901 但該，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|該|，|，|4 4 4 4
2|表示，自己對|，|，|，|，|4 4 4 4
3|這個故事的期待|，|，|，|，|4 4 4 4

 offplan 但認為，的 · 確部，是 · 個，，，

 swap 但該，， · ，，，， · ，，，，

 cut 但且是， · 也␠，的 · ，␠�↵↵，

### A8902 但也，但有，，有，，，有 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|也|，|但|2 2 2 2
2|表示，自己對|有|，|，|有|2 2 2 2
3|這個故事的期待|，|，|，|有|2 2 2 2

 offplan 但也但0 · .，00 · 0，，但

 swap 但也，但 · 有，，有 · ，，，有

 cut 但，，樂 · 觀，，樂 · 觀，，樂

### B8901 但到有張子的時張子的，張 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|到|有|張|3 3 1 3
2|表示，自己對|子|的|時|張|3 1 1 3
3|這個故事的期待|子|的|，|張|3 1 1 1

 offplan 也自己認為認為 · 自己的是會 · 有，，會

 swap 但到有張 · 子的時張 · 子的，張

 flip 但到有張 · 子的時張 · 子的，張

 cut 但到o陳 · 家的o陳 · 家的陳陳

### B8902 但，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|，|，|，|2 1 1 1
2|表示，自己對|，|，|，|，|2 1 1 1
3|這個故事的期待|，|，|，|，|2 1 1 1

 offplan 但2「有 · 問題」」」 · 的的，的

 swap 但，，， · ，，，， · ，，，，

 flip 但，，， · ，，，， · ，，，，

 cut 但，，， · ，，，， · ，，，，

### C8901 但後，後者，，後者後，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|後|，|後|2 2 2 2
2|表示，自己對|者|，|，|後|2 2 2 2
3|這個故事的期待|者|後|，|後|2 2 2 2

 offplan 但也，後 · 有，，並 · 有，，並

 swap 但後，後 · 者，，後 · 者後，後

 flip 但後，後 · 者，，後 · 者後，後

 cut 但，，， · ，，，， · ，，，，

### C8902 有有也也沒有是，，，有，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|有|有|也|也|3 1 1 1
2|表示，自己對|沒有|是|，|，|1 1 1 1
3|這個故事的期待|，|有|，|，|1 1 1 1

 offplan 也台也也 · 表示了了， · 但問題的的

 swap 也有也也 · 沒有有，， · ，，，，

 flip 有有也有 · 沒有，，， · ，，，，

 cut 有斯也也 · ，的，的 · ，，，，

### D8901 但，，，，觀，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|，|，|，|1 1 1 1
2|表示，自己對|，|觀|，|，|1 1 1 1
3|這個故事的期待|，|，|，|，|1 1 1 1

 offplan 但認為有␠ · 有␠␠␠ · 。↵␠␠␠

 swap 但，，， · ，觀，， · ，觀，，

 flip 但，，， · ，觀，， · ，，，，

 cut 但，，, · ，，，, · ，，，,

### D8902 但也，也有人，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|也|，|也|4 1 1 1
2|表示，自己對|有人|，|，|，|1 1 1 1
3|這個故事的期待|，|，|，|，|1 1 1 1

 offplan 但也，認為 · 有「，有 · 」」，，

 swap 但也，也 · 有人，，， · ，，，，

 flip 但也，也 · 有人，，， · ，，，，

 cut 但，，， · ，，，， · ，，，，

### E8901 但的並的觀，，，的的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|的|並|的|4 3 3 3
2|表示，自己對|觀|，|，|，|3 3 3 3
3|這個故事的期待|的|的|，|，|3 3 3 3

 offplan 但認為也也 · 有些，，， · ，，，，

 swap 但的並的 · 觀，，， · 的的，，

 flip 但的並的 · 觀，，， · 的的，，

 cut 但的的， · 有的，， · ，的，，

### E8902 但「「「「「「「「「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但也有觀眾|但|「|「|「|3 3 1 3
2|表示，自己對|「|「|「|「|3 1 1 3
3|這個故事的期待|「|「|「|「|3 3 1 3

 offplan 但對e， · e問題e的 · 解問題e，

 swap 但「「「 · 「「「「 · 「「「「

 flip 但「「「 · 「「「「 · 「「「「

 cut 但oe␠the · ooe， · 有oo，

## 106 train-s3718 

输入 由於保留舊中環天星碼頭事件一發不可收拾，香港政府對皇后碼頭去留的態度稍為軟化，聲明皇后碼頭不像舊 

原生 中環碼頭，不會成為香港的中心，但 

原文 中環天星碼頭般拆卸運往堆

### A8901 中，，，，將，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|，|，|，|3 4 4 4
2|，不會成為香港|，|將|，|，|4 4 4 4
3|的中心，但|，|，|，|，|4 4 4 1

 offplan 中，，， · ，將，香港 · 政府，，，

 swap 中碼，， · 並會，， · 並，，香港

 cut 中時，， · 並說香港， · 香港且␠the，

### A8902 中碼，香港政府報，碼頭會碼碼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|碼|，|香港|2 2 2 2
2|，不會成為香港|政府|報|，|碼|2 2 2 2
3|的中心，但|頭|會|碼|碼|2 2 2 2

 offplan 中碼，碼 · 頭可以未來香港 · 的發展港區

 swap 中碼，香港 · 政府碼碼碼 · 頭將，可以

 cut 中碼中e · 地碼碼頭 · ，，，e

### B8901 中的碼碼頭，香港碼頭到香港碼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|的|碼|碼|3 1 1 3
2|，不會成為香港|頭|，|香港|碼|1 3 3 1
3|的中心，但|頭|到|香港|碼|3 3 3 1

 offplan 中的碼碼 · 頭，碼， · 碼，碼碼

 swap 中的碼碼 · 頭，香港碼 · 頭到香港碼

 flip 中的碼碼 · 頭，香港碼 · 頭到香港碼

 cut 中的e頭 · ，到e頭 · 的的ee

### B8902 中，，，，，，政府將，，政府 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|，|，|，|2 1 1 1
2|，不會成為香港|，|，|，|政府|2 1 1 1
3|的中心，但|將|，|，|政府|2 1 1 1

 offplan 中，碼香港 · ，2，香港 · 政府會，香港

 swap 中，，， · ，，，政府 · 將，，政府

 flip 中，，， · ，，，政府 · 將，，政府

 cut 中，，港 · 府，，， · ，，，，

### C8901 中碼碼，並後，後續，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|碼|碼|，|2 2 2 2
2|，不會成為香港|並|後|，|後|2 2 2 2
3|的中心，但|續|，|，|後|2 2 2 2

 offplan 中，，一樣 · 會碼，2 · 0，␠the香港

 swap 中碼碼， · 並，，後 · 續，，後

 flip 中碼碼， · 並後，後 · ，，，後

 cut 中碼碼， · 並，，， · ，，，，

### C8902 中碼碼碼頭，，去留碼，去 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|碼|碼|碼|1 1 1 1
2|，不會成為香港|頭|，|，|去|1 1 1 1
3|的中心，但|留|碼|，|去|1 1 1 1

 offplan 中碼，的 · 去，碼， · 去可以，，

 swap 中碼，的 · 不力，， · 不，，，

 flip 中碼碼碼 · 頭，，去 · 留碼，，

 cut 中碼碼的 · 去子，， · 並會，會

### D8901 中，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|，|，|，|1 1 1 1
2|，不會成為香港|，|，|，|，|1 1 1 1
3|的中心，但|，|，|，|，|1 1 1 1

 offplan 中，碼但 · 會，有仍 · 會為需要去

 swap 中，，， · ，，，， · ，，，，

 flip 中，，， · ，，，， · ，，，，

 cut 中，，， · ，，，， · ，，，,

### D8902 中香港，碼頭碼，，碼碼，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|香港|，|碼|1 1 1 1
2|，不會成為香港|頭|碼|，|，|1 1 1 1
3|的中心，但|碼|碼|，|，|1 1 1 1

 offplan 中碼，碼 · 頭會碼可以 · 保留，，，

 swap 中香港，碼 · 頭碼，， · 碼碼，，

 flip 中香港，碼 · 頭碼，， · 碼碼，，

 cut 中碼，的 · 確香港，， · 並港，，

### E8901 中，，，，，，香港政府，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|，|，|，|4 4 4 3
2|，不會成為香港|，|，|，|香港|4 3 4 1
3|的中心，但|政府|，|，|的|4 3 4 4

 offplan 中，，， · ，港，， · ，,，，

 swap 中，，， · ，，，香港 · 政府，，的

 flip 中，，， · ，，，香港 · 政府，，的

 cut 中，，， · ，,，， · ，␠of，，

### E8902 中，e碼頭「e香港碼碼e碼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|中環碼頭|中|，|e|碼|3 3 1 3
2|，不會成為香港|頭|「|e|香港|3 3 1 3
3|的中心，但|碼|碼|e|碼|3 1 1 1

 offplan 中，碼碼 · 頭頭碼香港 · 政府碼碼碼

 swap 中，e碼 · 頭「e香港 · 碼碼e碼

 flip 中，e碼 · 頭「e去 · 留碼e去

 cut 中碼e碼 · 頭，e， · e碼ee

## 107 train-s2423 

输入 和過去報紙新聞、紀錄影片中出現的游擊隊員形像不同，該片中 

原生 游擊隊員的形像與真實情況有什麼 

原文 的人物具有獨特鮮明的個性，同樣具

### A8901 游以的的真實形象，，在為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|以|的|的|4 4 4 4
2|的形像與|真實|形象|，|，|3 4 4 4
3|真實情況有什麼|在|為|，|，|4 4 4 4

 offplan 游的的的 · 形形象，形象 · 地，，，

 swap 游有，的 · 形，，， · ，，，，

 cut 游的的的 · 形␠�是的 · 是␠�是，

### A8902 ，的的游擊隊、游擊，，游 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|，|的|的|游|2 2 2 2
2|的形像與|擊|隊|、|游|2 2 2 2
3|真實情況有什麼|擊|，|，|游|2 2 2 2

 offplan ，␠的0 · 0␠�0游 · 擊，游人

 swap ，的的游 · 擊隊、游 · 擊，，游

 cut ，的이人 · 形象是，人 · 形是，人

### B8901 ，的的遊擊的隊遊擊的，遊 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|，|的|的|遊|1 1 1 1
2|的形像與|擊|的|隊|遊|3 1 1 1
3|真實情況有什麼|擊|的|，|遊|1 1 1 1

 offplan ，的游遊 · 者的隊遊 · 形式形象隊，

 swap ，的的遊 · 擊的隊遊 · 擊的，遊

 flip ，的的遊 · 擊的隊遊 · 擊的，遊

 cut ，的o␠the · o的oo · ob的oo

### B8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|，|，|，|，|2 1 1 1
2|的形像與|，|，|，|，|2 1 1 1
3|真實情況有什麼|，|，|，|，|2 1 1 1

 offplan 游的游游 · 是、在的 · 真實2，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### C8901 游的的的形名，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|的|的|的|2 2 2 2
2|的形像與|形|名|，|，|2 2 2 2
3|真實情況有什麼|，|，|，|，|2 2 2 2

 offplan 游的的的 · 形形象，行為 · ，與，與

 swap 游的的的 · 形名，， · ，，，，

 flip 游的的的 · 形名，， · ，，，，

 cut 游y的， · 形，，， · ，，，，

### C8902 游的的的形，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|的|的|的|1 1 1 1
2|的形像與|形|，|，|，|1 1 1 1
3|真實情況有什麼|，|，|，|，|1 1 1 1

 offplan 游有的的 · 形員，， · ，在，，

 swap 游的的的 · 形，，， · ，，，，

 flip 游的的的 · 形，，， · ，，，，

 cut 游則的的 · 形子、， · ，為，，

### D8901 游，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|，|，|，|1 1 1 1
2|的形像與|，|，|，|，|1 1 1 1
3|真實情況有什麼|，|，|，|，|1 1 1 1

 offplan 游，游的 · 不是隊是， · 而是是是␠the

 swap 游，，， · ，，，， · ，，，，

 flip 游，，， · ，，，， · ，，，，

 cut 游，，， · ，，，， · ，，，，

### D8902 游的，，是，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|的|，|，|1 1 1 1
2|的形像與|是|，|，|，|1 1 1 1
3|真實情況有什麼|，|，|，|，|1 1 1 1

 offplan 游的，、 · 是、是、 · 是、，、

 swap 游的，， · 是，，， · ，，，，

 flip 游的，， · 是，，， · ，，，，

 cut 游的，的 · 的，，， · 的，，，

### E8901 游的的的形、的，的的的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|的|的|的|4 3 3 3
2|的形像與|形|、|的|，|3 3 3 3
3|真實情況有什麼|的|的|的|，|3 3 3 1

 offplan 游隊游、 · 的、的的 · 的，游，

 swap 游的的的 · 形、的， · 的的的，

 flip 游的的的 · 游，游， · 游，的的

 cut ，的的、 · 的、的、 · 的的的的

### E8902 游「e「的「e「是「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|游擊隊員|游|「|e|「|3 1 1 1
2|的形像與|的|「|e|「|3 1 1 1
3|真實情況有什麼|是|「|「|「|3 1 1 1

 offplan 游的s的 · 形形象為為 · ↵（A，

 swap 游「e「 · 的「e「 · 是「「「

 flip 游「e「 · 的「e「 · 是「「「

 cut 游形e形象 · 的形e， · 是形e的

## 108 train-s1741 

输入 新達爾文主義產生於19世紀末， 

原生 由美國的威廉·赫伯特·華萊士 

原文 創立者是德國生物學家魏斯曼

### A8901 由以，的為，，，，，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|以|，|的|4 4 4 4
2|·赫伯特|為|，|，|，|3 4 4 4
3|·華萊士|，|，|，|的|4 4 4 3

 offplan 由以，號 · 稱的，的 · 學。，的

 swap 由以，而 · 為的，的 · 學，，，

 cut 由␠�的的 · 著作立，的 · 為為的，

### A8902 是以由當時的為的的為，現代現代 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|是|以|由|當時|2 2 2 2
2|·赫伯特|的|為|的|的|2 3 2 2
3|·華萊士|為|，|現代|現代|2 3 2 2

 offplan 由以17 · 世777 · 年後的7

 swap 由以由當時 · 的學的的 · 學學現代而

 cut 是，，達 · 爾，，的 · 學，，，

### B8901 由到後創建的學創始到，創 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|到|後|創|3 3 1 3
2|·赫伯特|建|的|學|創|3 3 1 3
3|·華萊士|始|到|，|創|3 3 1 3

 offplan 由以創达尔 · 文（創創 · ））創創

 swap 由到後創 · 建的學創 · 始到，創

 flip 由到後創 · 建的學創 · 始到，創

 cut 由至o貝 · 倫的o丹 · 多到oo

### B8902 是，，為一，，，，，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|是|，|，|為|2 1 1 1
2|·赫伯特|一|，|，|，|1 1 1 1
3|·華萊士|，|，|，|為|2 1 1 1

 offplan 由21是 · 的的1的 · 著作，個的

 swap 是，，為 · 一，，， · ，，，為

 flip 是，，為 · 一，，， · ，，，為

 cut 是，，， · ，，，， · ，，，，

### C8901 由後，後來，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|後|，|後|2 2 2 2
2|·赫伯特|來|，|，|，|2 2 2 2
3|·華萊士|，|，|，|，|2 2 2 2

 offplan 由時代是現代 · 的的的現代 · 主義來，學

 swap 由後，後 · 來，，， · ，，，，

 flip 由後，後 · 來，，， · ，，，，

 cut 由，，， · ，，，， · ，，，，

### C8902 是是，的是的，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|是|是|，|的|1 1 1 1
2|·赫伯特|是|的|，|，|1 1 1 1
3|·華萊士|，|，|，|，|1 1 1 1

 offplan 由是的的 · 學學、， · ，、，、

 swap 由是，， · 在了，， · ，有，，

 flip 是是，的 · 是的，， · ，是，，

 cut 由斯的的 · 學克和提出 · ，的的，

### D8901 由以以，的1，，，2，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|以|以|，|1 1 1 1
2|·赫伯特|的|1|，|，|1 1 1 1
3|·華萊士|，|2|，|，|1 1 1 1

 offplan 由以以該 · 為為為而 · 著的，的

 swap 由以以， · 為1，， · 為，，，

 flip 由以以， · 的1，， · ，2，，

 cut 由，，， · ，，，， · ，，，，

### D8902 由後，，並，，，和，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|後|，|，|3 1 1 1
2|·赫伯特|並|，|，|，|1 1 1 1
3|·華萊士|和|，|，|，|1 1 1 1

 offplan 由該而以 · 「␠，、 · 」」␠論

 swap 由後，， · 這，，， · 和，，，

 flip 由後，， · 並，，， · 和，，，

 cut 由這，， · 的，，， · ，，，，

### E8901 由的，的，的的的的的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|的|，|的|4 4 4 3
2|·赫伯特|，|的|的|的|3 3 3 3
3|·華萊士|的|的|的|的|3 3 3 3

 offplan 由學時代， · 由的學學 · 者學所學

 swap 由的，的 · ，的的的 · 的的的的

 flip 由的，的 · ，的的的 · 的的的的

 cut 由的的， · 並的的， · 並的的，

### E8902 由一個在以西方「斯「斯「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|由美國的威廉|由|一個|在|以|3 3 1 3
2|·赫伯特|西方|「|斯|「|3 3 1 1
3|·華萊士|斯|「|「|「|3 3 1 1

 offplan 由一個1當時 · 的的斯的 · 學、斯學

 swap 由一個在以 · 西方「斯「 · 斯「「「

 flip 由一個在以 · 西方「斯「 · 斯「「「

 cut 由為斯與 · 斯的斯法 · 國法斯法

## 109 train-s1273 

输入 一般而言，原核細胞只有一種核糖體，而真核細胞具有兩種核糖 

原生 體。____↵A.␠正确↵B. 

原文 體（其中線粒體和葉綠體中的核

### A8901 體體。，其中細，細胞，，細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|體|。|，|3 3 4 4
2|A.␠正|其中|細|，|細|3 4 4 4
3|确↵B.|胞|，|，|細|4 4 1 3

 offplan 體體。。 · ␠�。，。 · 。。。␠

 swap 體體，， · 其中細，細 · 胞是，細

 cut 體，，， · ，␠，↵↵ · 答案␠:↵↵

### A8902 體，細核糖含有細核糖，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|，|細|核|3 3 2 2
2|A.␠正|糖|含有|細|核|2 2 2 2
3|确↵B.|糖|，|，|的|2 3 2 2

 offplan 體體核核 · 糖體，細 · 胞體，體

 swap 體，，核 · 糖體兩細 · 胞，，細

 cut 體，，細 · 胞細，細 · 胞細細細

### B8901 體，細細核到細細胞的，細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|，|細|細|3 3 1 1
2|A.␠正|核|到|細|細|3 1 1 1
3|确↵B.|胞|的|，|細|3 1 1 1

 offplan 體。，細 · 胞體核細 · 胞的，細

 swap 體，細細 · 核到細細 · 胞的，細

 flip 體，細細 · 核到細細 · 胞的，細

 cut 體，↵↵s · .的ss · ↵↵的ss

### B8902 體，，細胞，細細胞，，細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|，|，|細|1 1 1 1
2|A.␠正|胞|，|細|細|2 1 1 1
3|确↵B.|胞|，|，|細|2 1 1 1

 offplan 體體，在 · 細細細和 · 細細細在

 swap 體，，細 · 胞，細細 · 胞，，細

 flip 體，，細 · 胞，細細 · 胞，，細

 cut 體，，細 · 胞細細細 · 的細細細

### C8901 體，核核糖，，細質。。細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|，|核|核|2 2 2 2
2|A.␠正|糖|，|，|細|2 2 2 2
3|确↵B.|質|。|。|細|2 2 2 2

 offplan 體。␠。 · ␠�↵↵↵↵是 · 的，↵↵嗎

 swap 體，核細 · 糖，，細 · 胞，。細

 flip 體，核細 · 糖，，細 · 胞。。細

 cut 體，，， · ，，，↵↵ · A,↵↵↵↵

### C8902 體，，，，核，，，核，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|，|，|，|1 1 1 1
2|A.␠正|，|核|，|，|1 1 1 1
3|确↵B.|，|核|，|，|1 1 1 1

 offplan 體。。， · ，在的， · 原體，，

 swap 體，，， · ，核，， · ，核，，

 flip 體，，， · ，核，， · ，核，，

 cut 體，，， · ，為，， · ，，，，

### D8901 體體，細胞，細細胞，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|體|，|細|1 1 1 1
2|A.␠正|胞|，|細|細|1 1 1 1
3|确↵B.|胞|，|，|，|1 1 1 1

 offplan 體體，␠ · 這細␠␠ · 類是␠�␠

 swap 體體，細 · 胞，細細 · 胞，，，

 flip 體體，細 · 胞，細細 · 胞，，，

 cut 體，，， · ，細細, · ，細，,

### D8902 體體，，其中，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|體|，|，|4 1 1 1
2|A.␠正|其中|，|，|，|4 1 1 1
3|确↵B.|，|，|，|，|4 1 1 1

 offplan 體體，體 · 內體，， · 體細體體

 swap 體體，， · 其中，，， · ，，，，

 flip 體體，， · 其中，，， · ，，，，

 cut 體體，， · 其中細，， · 細細，，

### E8901 體，，，。，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|，|，|，|3 3 3 3
2|A.␠正|。|，|，|，|3 3 3 3
3|确↵B.|，|，|，|，|3 3 3 3

 offplan 體體，。 · 在細細細 · 胞的中中

 swap 體，，， · 。，，， · 。，，，

 flip 體，，， · 。，，， · 。，，，

 cut 體，，， · 。，，， · 。，，。

### E8902 體。核細胞在核細胞中核細 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體。____↵|體|。|核|細|3 1 1 1
2|A.␠正|胞|在|核|細|3 1 1 3
3|确↵B.|胞|中|核|細|3 1 1 1

 offplan 體。1細 · 胞，細細 · 胞體細其

 swap 體。核細 · 胞在核細 · 胞中核細

 flip 體。核細 · 胞在核細 · 胞中核細

 cut 體。.細 · 胞細.細 · 胞細.細

## 110 train-s44 

输入 它還與五氧化二氮催化臭氧分解的反應有關， 

原生 這類反應在許多環境中都存在，包括海洋 

原文 這對臭氧層會造成破壞，因此引起了

### A8901 這產生，的結果是，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|產生|，|的|4 4 4 4
2|許多環境中都|結果|是|，|，|3 4 4 4
3|存在，包括海洋|，|，|，|，|4 4 4 4

 offplan 這產生，的 · 會，中， · 的會，在

 swap 這產生，的 · 結果是，， · 。，，，

 cut 這為␠the的 · 反␠�，， · ，␠␠the。

### A8902 這在，它會的的在氧化的的氧化 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|在|，|它|2 2 2 2
2|許多環境中都|會|的|的|在|2 2 2 2
3|存在，包括海洋|氧化|的|的|氧化|2 2 2 2

 offplan 這氧化在0 · .000 · ℃000

 swap 這在，它 · 在的的在 · 氧化0中的

 cut 這O，的 · 氧化O氧化的 · 氧化為氧化的

### B8901 這的在氣的的氧化氣的的的氧化 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|的|在|氣|3 1 1 1
2|許多環境中都|的|的|氧化|氣|3 3 1 1
3|存在，包括海洋|的|的|的|氧化|1 3 1 1

 offplan 這的在稱 · 為的氣上 · ，的，氧化

 swap 這的在氣 · 的的氧化氣 · 的的的氣

 flip 這的在氣 · 的的氧化氣 · 的的的氧化

 cut 這的os · 的的oo · 的的oo

### B8902 這氧化，為了，，，，，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|氧化|，|為|2 1 1 1
2|許多環境中都|了|，|，|，|2 1 1 1
3|存在，包括海洋|，|，|，|為|2 1 1 1

 offplan 這氧化在氧化 · 劑中環境的 · 氧化中下氧化

 swap 這氧化，為 · 了，，， · ，，，為

 flip 這氧化，為 · 了，，， · ，，，為

 cut 這,，， · ，,，， · ，,，，

### C8901 這，2氣體，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|，|2|氣|2 2 2 2
2|許多環境中都|體|，|，|，|2 2 2 2
3|存在，包括海洋|，|，|，|，|2 2 2 2

 offplan 這在在還 · 氧中的的 · 溫中0中

 swap 這，2氣 · 氧化氧化，， · ，，，，

 flip 這，2氣 · 體，，氧化 · ，，，，

 cut 這，，， · ，，，， · ，，，，

### C8902 這會，，，會，的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|會|，|，|1 1 1 1
2|許多環境中都|，|會|，|的|1 1 1 1
3|存在，包括海洋|，|，|，|，|1 1 1 1

 offplan 這研究的說 · ，了，， · ，的的，

 swap 這會，還 · 與了了， · 還反應的的

 flip 這會，還 · 會會，， · ，會，，

 cut 這為的的 · 氧化會氧化， · 會會O的

### D8901 這氧化氧化，會，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|氧化|氧化|，|1 1 1 1
2|許多環境中都|會|，|，|，|1 1 1 1
3|存在，包括海洋|，|，|，|，|1 1 1 1

 offplan 這產生這氧化 · 氣的的的 · 氧化，，和

 swap 這氧化氧化， · 產生，，， · ，，，，

 flip 這氧化氧化， · 會，，， · ，，，，

 cut 這，，, · ，，，, · ，，，,

### D8902 這它，，它，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|它|，|，|4 1 1 1
2|許多環境中都|它|，|，|，|1 1 1 1
3|存在，包括海洋|，|，|，|，|1 1 1 1

 offplan 這它在可以 · 產生中中和 · 的␠，，

 swap 這它，， · 它，，， · ，，，，

 flip 這它，， · 它，，， · ，，，，

 cut 這這，的 · 反應，，， · 的，，，

### E8901 這，的氧化反應，的反應，，，氧化 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|，|的|氧化|4 4 4 1
2|許多環境中都|反應|，|的|反應|4 3 4 4
3|存在，包括海洋|，|，|，|氧化|4 3 4 4

 offplan 這氣會␠ · 產生氧化產生產生 · 臭，，，

 swap 這，的氧化 · 反應，的反應 · ，，，氧化

 flip 這，的氧化 · 反應，的反應 · ，，，氧化

 cut 這的的， · 是的的， · 的的的，

### E8902 這氧化o氧化反應會o氧化o臭o氧化 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|這類反應在|這|氧化|o|氧化|4 3 1 3
2|許多環境中都|反應|會|o|氧化|4 1 1 3
3|存在，包括海洋|o|臭|o|氧化|1 3 1 3

 offplan 這氧化o氧化 · 反應可以o的 · 臭臭o氧化

 swap 這氧化o氧化 · 反應會o氧化 · 氧化臭o氧化

 flip 這氧化o氧化 · 反應會o氧化 · o臭o氧化

 cut 這␠theo氧化 · 反應氧化o氧化 · 反應氧化o氧化

## 111 train-s2959 

输入 1854年2月7日，經過關於在州立大學之外另立聯邦 

原生 的議題，州立大學的自治權被宣布 

原文 高校的必要性的長期討論後，瑞士聯邦通過

### A8901 的議的的決，，，，州，州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|議|的|的|4 4 4 4
2|州立大學的|決|，|，|，|4 4 4 4
3|自治權被宣布|，|州|，|州|4 4 4 4

 offplan 的議的的 · 決，，和 · 州成為，，

 swap 的議的的 · 決，，， · ，成為，，

 cut 的付的的 · 決議，的 · 州為的的

### A8902 的的的州議，，州議議，州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|的|的|州|2 2 2 2
2|州立大學的|議|，|，|州|2 2 2 2
3|自治權被宣布|議|議|，|州|2 2 2 2

 offplan 的州州州 · 州議的會 · 議決議決

 swap 的的的州 · 議，，州 · 議議，州

 cut 的的的國 · 會.州國 · 會.州國

### B8901 的的州州長的議州，的選州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|的|州|州|3 3 3 3
2|州立大學的|長|的|議|州|3 3 1 3
3|自治權被宣布|，|的|選|州|3 3 1 3

 offplan 的的州邦 · 議的議州 · ，，，州

 swap 的的州州 · 長的議州 · ，的選州

 flip 的的州州 · 長的議州 · ，的選州

 cut 的的州的 · 投票的州州 · 長的州州

### B8902 的，，州立，，政府，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|，|，|州|1 1 1 1
2|州立大學的|立|，|，|政府|1 1 1 1
3|自治權被宣布|，|，|，|，|2 1 1 1

 offplan 的州，州 · 長的州的 · 聯成為州州

 swap 的，，州 · 立，，政府 · ，，，，

 flip 的，，州 · 立，，政府 · ，，，，

 cut 的，，州 · 立州，州 · 立，，州

### C8901 的立法的的決，，後者州，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|立法|的|的|2 2 2 2
2|州立大學的|決|，|，|後|2 2 2 2
3|自治權被宣布|者|州|，|，|2 2 2 2

 offplan 的議的的 · 決決決決 · ，並，後

 swap 的立法的的 · 決，，後 · 被，，，

 flip 的立法的的 · 決，，後 · 者州，，

 cut 的立，的 · 決，，， · ，，，，

### C8902 的，，的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|，|，|的|1 1 1 1
2|州立大學的|，|，|，|，|1 1 1 1
3|自治權被宣布|，|，|，|，|1 1 1 1

 offplan 的，，的 · 決定會議，， · 的州，，

 swap 的，，的 · 決定，，， · ，，，，

 flip 的，，的 · 決定，，， · ，州，，

 cut 的的的的 · 討論克，， · ，克，，

### D8901 的的的的議，，，，，，州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|的|的|的|1 1 1 1
2|州立大學的|議|，|，|，|1 1 1 1
3|自治權被宣布|，|，|，|州|1 1 1 1

 offplan 的而的的 · 議議，， · 州，州␠the

 swap 的的的的 · 議，，， · ，，，州

 flip 的的的的 · 議，，， · ，，，州

 cut 的的，， · 州州，, · ，州，,

### D8902 的州，，州州，，州，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|州|，|，|1 1 1 1
2|州立大學的|州|州|，|，|1 1 1 1
3|自治權被宣布|州|，|，|，|1 1 1 1

 offplan 的州，， · 州州，， · 州州，，

 swap 的州，， · 州州，， · 州，，，

 flip 的州，， · 州州，， · 州，，，

 cut 的的，的 · 決，，， · 的，，，

### E8901 的的的的議，，，，州的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|的|的|的|4 4 4 4
2|州立大學的|議|，|，|，|4 4 4 4
3|自治權被宣布|，|州|的|，|4 4 4 4

 offplan 的會的， · 由決決定， · 將州將，

 swap 的的的的 · 議，，， · ，州的，

 flip 的的的的 · 議，，， · ，州的，

 cut 的的的的 · 議，，， · ，州的，

### E8902 的州州州議議州州州州州州 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的議題，|的|州|州|州|3 3 1 1
2|州立大學的|議|議|州|州|3 1 1 1
3|自治權被宣布|州|州|州|州|3 1 1 1

 offplan 的議州州 · 議會議州， · 的議州會議

 swap 的州州州 · 議議州州 · 州州州州

 flip 的州州州 · 議議州州 · 州州州州

 cut 的，州州 · 長州州州 · 長州州州

## 112 train-s607 

输入 他經常承認，他之所以在星期天這麼做，是因為美 

原生 術館的藝術品非常吸引他。這段文字 

原文 、英、法佔領當局辦公室在

### A8901 術，，的影響，，，。，，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|，|，|的|4 4 4 4
2|品非常吸引他|影響|，|，|，|4 4 4 4
3|。這段文字|。|，|，|。|4 4 4 4

 offplan 術，，的 · 影響。。他 · 說認為，，

 swap 術，，他 · 說成為，， · 他，，，

 cut 術，的的 · 影響，，， · 。␠�，。

### A8902 術的，他說，每天他都，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|的|，|他|2 2 2 2
2|品非常吸引他|說|，|每天|他|2 2 2 2
3|。這段文字|都|，|，|他|2 2 2 2

 offplan 術的，已經 · 在，，了 · 。，，。

 swap 術的，他 · 說，，他 · 說的每天他

 cut 術␠的，子 · ，，，子 · ，，，子

### B8901 術的他他很的他他很他他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|的|他|他|3 1 1 1
2|品非常吸引他|很|的|他|他|3 1 1 1
3|。這段文字|很|他|他|他|3 3 1 1

 offplan 術的他他 · 很，，他 · 很的認為認為

 swap 術的他他 · 很的他他 · 很他他他

 flip 術的他他 · 很的他他 · 很他他他

 cut 術的他這 · 天的他這 · 天的他這

### B8902 術，，他說，，他說，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|，|，|他|2 1 1 1
2|品非常吸引他|說|，|，|他|2 1 1 1
3|。這段文字|說|，|，|他|2 1 1 1

 offplan 術衛他的 · 父親c「他 · 認為了」」

 swap 術，，他 · 說，，他 · 說，，他

 flip 術，，他 · 說，，他 · 說，，他

 cut 術，，， · ，，，， · ，，，，

### C8901 術，，他說，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|，|，|他|2 2 2 2
2|品非常吸引他|說|，|，|，|2 2 2 2
3|。這段文字|，|，|，|，|2 2 2 2

 offplan 術，，他 · 說認為，這 · 是一，，他

 swap 術，，他 · 說，，， · ，，，，

 flip 術，，他 · 說，，， · ，，，，

 cut 術，，， · ，，，， · ，，，，

### C8902 術的的的需要，，，，他，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|的|的|的|1 1 1 1
2|品非常吸引他|需要|，|，|，|1 1 1 1
3|。這段文字|，|他|，|，|1 1 1 1

 offplan 術法的， · 他法，， · 他法的，

 swap 術的的的 · 。他了他 · ，的了，

 flip 術的的的 · 需要，，， · ，是的，

 cut 術克的的 · 影響，，， · ，的，的

### D8901 術，他，他，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|，|他|，|1 1 1 1
2|品非常吸引他|他|，|，|，|1 1 1 1
3|。這段文字|，|，|，|，|1 1 1 1

 offplan 術的他他 · 喜歡需要他他 · 喜歡，他他

 swap 術，他， · 和，，， · ，，，，

 flip 術，他， · 他，，， · ，，，，

 cut 術，，， · ，，，， · ，，，，

### D8902 術，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|，|，|，|1 1 1 1
2|品非常吸引他|，|，|，|，|1 1 1 1
3|。這段文字|，|，|，|，|1 1 1 1

 offplan 術法，， · 這因為，， · ，，，，

 swap 術，，， · ，，，， · ，，，，

 flip 術，，， · ，，，， · ，，，，

 cut 術，，. · ，，，， · ，，，，

### E8901 術，他他認為，的他認為，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|，|他|他|3 3 3 3
2|品非常吸引他|認為|，|的|他|4 3 4 1
3|。這段文字|認為|，|的|，|3 3 3 1

 offplan 夢公司他他 · 認為的的公司 · ，，需要公司

 swap 術，他他 · 認為，的他 · 認為，的，

 flip 術，他他 · 認為，的他 · 認為，的，

 cut 術的的， · 他，，， · ，，，，

### E8902 術了他他自己的他他他他他他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|術館的藝術|術|了|他|他|3 1 1 3
2|品非常吸引他|自己的|他|他|他|3 3 1 1
3|。這段文字|他|他|他|他|3 3 1 1

 offplan 術了o他 · 說認為o了 · o美o，

 swap 術了他他 · 自己的他他他 · 他他他他

 flip 術了他他 · 自己的他他他 · 他他他他

 cut 術，e他 · 認為這e他 · 。他e他

## 113 train-s2273 

输入 直到大乘佛教興起，在般若系經典與中 

原生 華佛教典籍中，大乘佛教的經典 

原文 觀派經典中，中道思想開始成為理論

### A8901 華中中的經經中部中中中部 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|中|中|的|3 4 4 4
2|中，大乘|經|經|中|部|4 4 4 4
3|佛教的經典|中|中|中|部|4 4 4 4

 offplan 華中中的 · 經部中， · 都有，，

 swap 華中中的 · 經經中經 · 中，中經

 cut 華中的的 · 經舊中經 · ，有，的

### A8902 華典中中華的經中典，經經 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|典|中|中|2 2 2 2
2|中，大乘|華|的|經|中|2 3 3 2
3|佛教的經典|典|，|經|經|2 3 3 2

 offplan 華典中中 · 華的經0 · 0000

 swap 華典中中 · ，的的中 · 華，經中

 cut 華經經教 · 的的,教 · 法,,教

### B8901 華的佛經典中經經典的有經 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|的|佛|經|1 1 1 1
2|中，大乘|典|中|經|經|1 1 1 1
3|佛教的經典|典|的|有|經|1 1 1 1

 offplan 華的學經 · 典中《經 · 典的數經

 swap 華的中經 · 典中經經 · 典的有經

 flip 華的佛經 · 典中經經 · 典的有經

 cut 華的a的 · 經的a的 · 經的aa

### B8902 華、，，，，，為大，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|、|，|，|2 1 1 1
2|中，大乘|，|，|，|為|2 1 1 1
3|佛教的經典|大|，|，|為|2 1 1 1

 offplan 華典經中 · ，有「為 · 此法為為

 swap 華、，， · ，，，為 · 大，，為

 flip 華、，， · ，，，為 · 大，，為

 cut 華,,, · ,,,, · ,,,,

### C8901 華中中中典中，中中，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|中|中|中|2 2 2 2
2|中，大乘|典|中|，|中|2 2 2 2
3|佛教的經典|中|，|，|後|2 2 2 2

 offplan 華中中中 · 典中中中 · 中部的並

 swap 華中中中 · 典中，中 · 中，，後

 flip 華中中中 · 典中，中 · 中，，無

 cut 華中中中 · 系a中中 · 中a,，

### C8902 華大、的經大的的中以，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|大|、|的|1 1 1 1
2|中，大乘|經|大|的|的|1 1 1 1
3|佛教的經典|中|以|，|，|1 1 1 1

 offplan 華有典， · 都數學已經 · ，以。，

 swap 華出現、， · 中大、， · 中以、，

 flip 華大、的 · 經大、的 · 中影響，，

 cut 華大A的 · 經裡經的 · 內容，A，

### D8901 華的，，都，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|的|，|，|1 1 1 1
2|中，大乘|都|，|，|，|1 1 1 1
3|佛教的經典|，|，|，|，|1 1 1 1

 offplan 華部，中 · 華、，都 · 以成為而而

 swap 華的，， · 都，，， · ，，，，

 flip 華的，， · 都，，， · ，，，，

 cut 華經經中 · ，，，, · ，，，,

### D8902 華中，，的，，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|中|，|，|4 1 1 1
2|中，大乘|的|，|，|，|1 1 1 1
3|佛教的經典|的|，|，|，|1 1 1 1

 offplan 華中、中 · 、典經中 · ，的,，

 swap 華中，， · 的，，， · 的，，，

 flip 華中，， · 的，，， · 的，，，

 cut 華經,， · 的經,, · 中,,,

### E8901 華的的中華，中中華的的經 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|的|的|中|3 4 4 3
2|中，大乘|華|，|中|中|3 4 4 4
3|佛教的經典|華|的|的|經|3 4 4 4

 offplan 華、經典 · 與融合的典 · 範中中中

 swap 華的的中 · 華，中中 · 華的的經

 flip 華的的中 · 華，中中 · 華的的經

 cut 華的典典 · 中的的中 · 華，的,

### E8902 華中中中中典中中中中中中 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|華佛教典籍|華|中|中|中|3 1 1 3
2|中，大乘|中|典|中|中|3 1 1 3
3|佛教的經典|中|中|中|中|3 1 1 1

 offplan 華典中中 · 華、ra， · 的了ra的

 swap 華中中中 · 中典中中 · 中中中中

 flip 華中中中 · 中典中中 · 中中中中

 cut 華經e中 · ，，e， · e，e法

## 114 train-s2201 

输入 中國女水直到2004年才成立，相比歐美 

原生 國家的女水，中國女水的發展速度更快 

原文 一些水球發達國家很是落後，最初成

### A8901 國家國，，在水，，，水，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|國|，|，|3 4 4 4
2|，中國女水|在|水|，|，|4 4 4 4
3|的發展速度更快|，|水|，|，|4 4 4 4

 offplan 國家水，， · 在中國，， · ，水，，

 swap 國家國，， · 在水，， · ，，，的

 cut 國家先，， · 在␠�，， · ，␠�，，

### A8902 國家的水20，，20，，中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|的|水|2|2 2 2 2
2|，中國女水|0|，|，|2|2 2 2 2
3|的發展速度更快|0|，|，|中國|3 2 2 2

 offplan 國家的，日本 · 的的水水 · 業，oga的

 swap 國家的22 · 年，成立成立 · 的的␠2

 cut 國家等，女 · 水的水人 · 數在，人

### B8901 國家的水水，到水水的的水水 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|的|水|水|3 3 3 3
2|，中國女水|，|到|水|水|3 3 3 3
3|的發展速度更快|的|的|水|水|1 1 3 3

 offplan 國家的2中國 · ，22水 · 的的在水

 swap 國家的水水 · ，到水水 · 的的水水

 flip 國家的水水 · ，到水水 · 的的水水

 cut 國家的o水 · ，到o水 · 的的o水

### B8902 國家，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|，|，|，|2 1 2 1
2|，中國女水|，|，|，|，|2 1 2 1
3|的發展速度更快|，|，|，|，|2 2 2 1

 offplan 國家水，但 · 其，，的 · 發展，，水

 swap 國家，，， · ，，，， · ，，，，

 flip 國家，，， · ，，，， · ，，，，

 cut 國家，，， · ，，，， · ，，，，

### C8901 國家，，國家的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|，|，|國家|2 2 2 2
2|，中國女水|的|，|，|，|2 2 2 2
3|的發展速度更快|，|，|，|，|2 2 2 2

 offplan 國家，和日本 · 、，，日本 · 的，，，

 swap 國家，，國家 · 的，，， · ，，，，

 flip 國家，，國家 · 門，，， · ，，，，

 cut 國家後，， · 在，，， · ，，，，

### C8902 國家成立，成立時間時間的時間長更，成立 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|成立|，|成立|1 1 1 1
2|，中國女水|時間|時間|的|時間|1 1 1 1
3|的發展速度更快|長|更|，|成立|1 1 1 1

 offplan 國家2，成立 · 時間时间時間的 · 長更，，

 swap 國家成立，成立 · 時間時間的時間 · ，長，成立

 flip 國家成立，成立 · 時間時間的時間 · 長更，成立

 cut 國家出，成立 · 時間時的的 · 時間差，，

### D8901 國家，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|，|，|，|1 1 1 1
2|，中國女水|，|，|，|，|1 1 1 1
3|的發展速度更快|，|，|，|，|1 1 1 1

 offplan 國家，，， · ，，，， · ，␠，，

 swap 國家，，， · ，，，， · ，，，，

 flip 國家，，， · ，，，， · ，，，，

 cut 國家，，， · ，，，， · ，，，，

### D8902 國家，，，她，，，她，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|，|，|，|1 1 1 1
2|，中國女水|她|，|，|，|1 1 1 1
3|的發展速度更快|她|，|，|，|1 1 1 1

 offplan 國家水，， · 她中国，， · 她成立，，

 swap 國家，，， · 她，，， · 她，，，

 flip 國家更，， · 她，，， · 她，，，

 cut 國家，，， · ，，，， · ，，,，

### E8901 國家，，的在，的，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|，|，|的|3 3 3 3
2|，中國女水|在|，|的|，|3 3 3 3
3|的發展速度更快|，|，|，|，|3 3 3 3

 offplan 國家，日本， · 韓，等， · 成立，水，

 swap 國家，，的 · 在，的， · ，，，，

 flip 國家，，的 · 在，的， · ，，，，

 cut 國家，，， · ，，，， · ，，，，

### E8902 國家水在，中國了在了。了在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家的女水|國家|水|在|，|3 1 1 1
2|，中國女水|中國|了|在|了|3 1 1 1
3|的發展速度更快|。|了|在|，|3 1 1 1

 offplan 國家國家公司國家 · 公司成立公司成立 · 時間公司公司公司

 swap 國家水在， · 中國了在了 · ，了在，

 flip 國家水在， · 中國了在了 · 。了在了

 cut 國家，在， · 在，e， · 的，e，

## 115 train-s2118 

输入 蓮屬與睡蓮屬外觀相似，過去曾被分類為睡蓮科，在印度與中國常將這二屬 

原生 合為一科，但近年來，科學家們 

原文 混為一談，但蓮屬實際上與整個

### A8901 合為，並稱為為，但種，睡 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|為|，|並|3 4 4 3
2|，但近年來|稱|為|為|，|4 4 4 4
3|，科學家們|但|種|，|睡|3 4 4 3

 offplan 合合為為 · 睡睡，睡 · 蓮和，。

 swap 合為為， · 但，，， · ，，，種

 cut 合為為， · 但現在為為 · 睡別，，

### A8902 合一起為為睡科，睡蓮科目前為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|一起|為|為|2 2 2 2
2|，但近年來|睡|科|，|睡|2 2 2 2
3|，科學家們|蓮|科|目前|為|2 2 2 2

 offplan 合一起為作為 · 一科，， · 但為20

 swap 合一起為為 · 睡科，， · 但科2為

 cut 合as,屬 · 名為,a · loe␠�蓮ia

### B8901 合的相蓮，到相蓮科的相種 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|的|相|蓮|3 3 1 1
2|，但近年來|，|到|相|蓮|3 3 1 1
3|，科學家們|科|的|相|種|1 1 1 1

 offplan 合為相蓮 · 科。相蓮 · 科的2為

 swap 合的相蓮 · ，到相蓮 · 科的相種

 flip 合的相蓮 · ，到相蓮 · 科的相種

 cut 合到aa · 科的aa · 屬，aa

### B8902 合，為為睡，，為蓮，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|，|為|為|2 1 1 1
2|，但近年來|睡|，|，|為|1 1 1 1
3|，科學家們|蓮|，|，|為|1 1 1 1

 offplan 合合的為 · 為，為為 · 睡種，為

 swap 合，為為 · 睡，，為 · 蓮，，為

 flip 合，為為 · 睡，，為 · 蓮，，為

 cut 合,，, · ,,,, · 。,,属

### C8901 合，，為睡，，後來，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|，|，|為|2 2 2 2
2|，但近年來|睡|，|，|後|2 2 2 2
3|，科學家們|來|，|，|，|2 2 2 2

 offplan 合為，混 · 稱為為稱 · 為，睡睡

 swap 合，，為 · 何，，後 · 來，，，

 flip 合，，為 · 睡，，後 · 來，，，

 cut 合，，， · ，，，， · ，，，，

### C8902 合為為，但為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|為|為|，|1 1 1 1
2|，但近年來|但|為|，|，|1 1 1 1
3|，科學家們|，|，|，|，|1 1 1 1

 offplan 合在一起為， · 蓮。。， · ，在，，

 swap 合為為為 · 睡，，， · ，為，，

 flip 合為為， · 但為，， · ，，，，

 cut 合為為的 · ，，屬， · 為為，，

### D8901 合，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|，|，|，|1 1 1 1
2|，但近年來|，|，|，|，|1 1 1 1
3|，科學家們|，|，|，|，|1 1 1 1

 offplan 合合，在 · 台灣中國，並 · 稱為為，

 swap 合，，， · ，，，， · ，，，，

 flip 合，，， · ，，，， · ，，，，

 cut 合種，， · 但，，, · ，，，,

### D8902 合為，，但為，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|為|，|，|4 1 1 1
2|，但近年來|但|為|，|，|1 1 1 1
3|，科學家們|為|，|，|，|1 1 1 1

 offplan 合分，一起 · 為為，認為 · 睡睡，應

 swap 合為，， · 但為，， · ，，，，

 flip 合為，， · 但為，， · ，，，，

 cut 合為，的 · 但，，， · ，，，，

### E8901 合，的以為，，為睡，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|，|的|以|3 3 3 3
2|，但近年來|為|，|，|為|3 3 3 3
3|，科學家們|睡|，|，|，|3 3 3 3

 offplan 合合並為 · 為為，為 · 其、，植物

 swap 合，的以 · 為，，為 · 睡，，，

 flip 合，的以 · 為，，為 · 睡，，，

 cut 合，的， · 在，，， · ，，，，

### E8902 合為e為睡，e，但中國e為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|合為一科|合|為|e|為|3 1 1 3
2|，但近年來|睡|，|e|，|3 1 1 1
3|，科學家們|但|中國|e|為|3 1 1 1

 offplan 合在一起l為 · 睡睡l蓮 · 。。.。

 swap 合為e為 · 睡，e， · 但中國e為

 flip 合為e為 · 睡，e， · 但中國e為

 cut 合oa為 · 為o.。 · 在oo為

## 116 train-s2227 

输入 12月5日，中國國民黨中央正式宣佈中央黨部和政府停止在廣州辦公，各 

原生 黨派、各團體、各組織、各團 

原文 機關工作人員分批前往武漢，192

### A8901 黨員在國會會，會，，，並 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|員|在|國|3 4 4 4
2|團體、各|會|會|，|會|3 4 4 3
3|組織、各團|，|，|，|並|4 4 4 3

 offplan 黨部，部 · 長成為，各 · 黨部，␠

 swap 黨會將國 · 民轉的的 · 廣部，職

 cut 黨員各和 · 政府員各， · 均一律各，

### A8902 黨組織國國會會政府組織部在，會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|組織|國|國|2 2 2 2
2|團體、各|會|會|政府|組織|2 2 2 2
3|組織、各團|部|在|，|會|2 2 2 2

 offplan 黨組織國部 · 級0組織組織 · 部組織組織組織

 swap 黨會國國 · 務會政府會 · 會將，會

 cut 黨組織，國 · 會，國國 · 會，國國

### B8901 黨部國政府的到廣政府、的各政府 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|部|國|政府|3 3 1 3
2|團體、各|的|到|廣|政府|3 3 3 3
3|組織、各團|、|的|各|政府|3 1 3 3

 offplan 黨部區國 · 民部國國 · 民、國國

 swap 黨部國政府 · 的到廣政府 · 的到各政府

 flip 黨部國政府 · 的到廣政府 · 、的各政府

 cut 黨的省國 · 務的o政府 · 停止的o政府

### B8902 黨，政府為此，，為廣，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|，|政府|為|2 1 1 1
2|團體、各|此|，|，|為|2 1 1 1
3|組織、各團|廣|，|，|為|2 1 1 1

 offplan 黨會政府並 · 將政府在並 · 廣的，為

 swap 黨，政府為 · 此，，為 · 廣，，為

 flip 黨，政府為 · 此，，為 · 廣，，為

 cut 黨，，政府 · ，，，， · ，，，，

### C8901 黨部部後員會，後台會，會 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|部|部|後|2 2 2 2
2|團體、各|員|會|，|後|2 2 2 2
3|組織、各團|台|會|，|會|2 2 2 2

 offplan 黨部，各 · 政府會部各 · 委會各各

 swap 黨部部後 · 員會，後 · 台，，後

 flip 黨部部後 · 台會，後 · 台會，會

 cut 黨會，會 · 場，，會 · 場，，，

### C8902 黨在，將在於，“中國，，” 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|在|，|將|1 1 1 1
2|團體、各|在|於|，|“|1 1 1 1
3|組織、各團|中國|，|，|”|1 1 1 1

 offplan 黨在部組織 · 部撤、活動 · 部組織各組織

 swap 黨會部將 · 在為，工作 · ，，，，

 flip 黨在，和 · 各將將將 · 將為，停止

 cut 黨國國將 · 在在，， · 並會繼續會

### D8901 黨會，並於，，，，政府，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|會|，|並|1 1 1 1
2|團體、各|於|，|，|，|1 1 1 1
3|組織、各團|，|政府|，|，|1 1 1 1

 offplan 黨部，將 · 在在，並 · 於，，並

 swap 黨會，並 · 於，，， · 於政府，，

 flip 黨會，並 · 於，，， · ，政府，，

 cut 黨區，， · 各，，, · ，，，,

### D8902 黨部，，政府政府，，各政府，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|部|，|，|1 1 1 1
2|團體、各|政府|政府|，|，|1 1 1 1
3|組織、各團|各|政府|，|，|1 1 1 1

 offplan 黨oga部部 · 長會，會 · 議會，，

 swap 黨部，， · 政府政府，， · 各政府，，

 flip 黨部，， · 政府政府，， · 各政府，，

 cut 黨部，. · 政府政府，. · 政府政府,.

### E8901 黨、國，團，各，團，各， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|、|國|，|3 4 4 4
2|團體、各|團|，|各|，|3 4 4 4
3|組織、各團|團|，|各|，|3 4 4 4

 offplan 黨部部單位 · 和、部， · 各、各、

 swap 黨、國， · 團，各， · 團，各，

 flip 黨、國， · 團，各， · 團，各，

 cut 黨、和和 · 團的部將 · 和、和和

### E8902 黨將國政府停止會在在外廣省廣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|黨派、各|黨|將|國|政府|3 1 1 3
2|團體、各|停止|會|在|在|3 1 1 3
3|組織、各團|外|廣|省|廣|3 1 1 3

 offplan 黨部組織將 · 在廣中國其 · 內會中國繼續

 swap 黨將國政府 · 不再會在在 · 內廣會廣

 flip 黨將國政府 · 不再會在在 · 內廣會廣

 cut 黨員e␠the · 中央ee␠the · 政府ee␠the

## 117 train-s1271 

输入 核反應指的是某種微觀粒子與原子核相互作用（碰撞）時，使核的結構 

原生 發生變化，產生新的核子和核子之間的 

原文 發生變化，形成新核，放出一個或幾個粒子

### A8901 發生變發生變化，。，而核。，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|變|發生|變化|4 4 4 4
2|新的核子和|，|。|，|而|4 4 4 3
3|核子之間的|核|。|，|，|3 4 4 4

 offplan 發生變發生變 · 為為，（ · ）所）是

 swap 發生（，， · ）））） · ）變，）

 cut 發生變發生發生 · ，變，的 · 過程變，，

### A8902 發生發生發生核的變化，核的的核核 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|發生|發生|核|2 2 2 2
2|新的核子和|的|變化|，|核|2 3 2 2
3|核子之間的|的|的|核|核|2 3 2 2

 offplan 和↵↵↵↵核 · 子能發生質 · 變↵↵↵↵的

 swap 發生發生能核 · 的的，的 · 反應。，核

 cut 發生␠structure,核 · 子␠structure,核 · 子␠structure␠structure子

### B8901 發生核原子原子核核核原子核核核原子 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|核|原子|原子|3 3 1 1
2|新的核子和|核|核|核|原子|3 3 3 1
3|核子之間的|核|核|核|原子|3 3 3 1

 offplan 發生變發生變 · 反應，，反應 · 物的，反應

 swap 發生核原子原子 · 核核核原子 · 核核核原子

 flip 發生核原子原子 · 核核核原子 · 核核核原子

 cut 發生數原子␠the · 變化的r轉 · 。的rs

### B8902 發生，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|，|，|，|2 1 1 1
2|新的核子和|，|，|，|，|2 1 1 1
3|核子之間的|，|，|，|，|2 1 1 1

 offplan 發生發生發生在 · 另一的，的 · 過程。過程該

 swap 發生，，， · ，，，， · ，，，，

 flip 發生，，， · ，，，， · ，，，，

 cut 發生，，， · ，,，， · ，,，，

### C8901 發生核，核的，，核的。，核 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|核|，|核|2 2 2 2
2|新的核子和|的|，|，|核|2 2 2 2
3|核子之間的|的|。|，|核|2 2 2 2

 offplan 發生變化和核 · 反應的過程的 · 過程。。。

 swap 發生核，核 · 的，，核 · 的。，核

 flip 發生核，核 · 的，，核 · 的。，核

 cut 發生變，， · 這，，， · ，，，，

### C8902 發生變，，而核的的質量發生，則 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|變|，|，|1 1 1 1
2|新的核子和|而|核|的|的|1 1 1 1
3|核子之間的|質量|發生|，|則|1 1 1 1

 offplan 發生變發生， · 產生出的的 · 新的。的的

 swap 發生轉，轉 · 成成，， · 或一的的

 flip 發生變，， · 而核的的 · 質量力，，

 cut 發生變，， · 這種出的的 · 粒子子，，

### D8901 發生形式，而這種核，核的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|形式|，|而|1 1 1 1
2|新的核子和|這種|核|，|核|1 1 1 1
3|核子之間的|的|，|，|，|1 1 1 1

 offplan 發生發生（而 · 產生））） · 的，，而

 swap 發生形式，而 · 這種以，核 · 的，，，

 flip 發生形式，而 · 這種核，核 · 的，，，

 cut 發生，，， · ，，，， · ，，，，

### D8902 發生發生，，並，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|發生|，|，|4 1 1 1
2|新的核子和|並|，|，|，|4 1 1 1
3|核子之間的|，|，|，|，|1 1 1 1

 offplan 發生能，， · 產生在，核 · 的下列，。

 swap 發生發生，， · 並，，， · ，，，，

 flip 發生發生，， · 並，，， · ，，，，

 cut 發生或，， · 這，，的 · ，，,，

### E8901 發生化，發生為的，並產生的的核 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|化|，|發生|4 4 4 4
2|新的核子和|為|的|，|並|4 3 4 4
3|核子之間的|產生|的|的|核|4 3 4 3

 offplan 發生化，變 · 為，，化 · 學，反應，

 swap 發生化，發生 · 為的，並 · 產生的的核

 flip 發生化，發生 · 為的，並 · 產生的的的

 cut 發生化的變 · 化，，， · ，，的，

### E8902 發生核在其。中的的變化動在核 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|發生變化，產生|發生|核|在|其|3 1 1 1
2|新的核子和|。|中|的|的|3 1 1 1
3|核子之間的|變化|動|在|核|3 1 1 3

 offplan 發生發生性發生 · 變化而變化變化 · 。反應↵的

 swap 發生核在其 · 。中的的 · 過程動核核

 flip 發生核在其 · 。中的的 · 變化動在核

 cut 發生形.發生 · 變化動.。 · 。動.動

## 118 train-s498 

输入 二台中央空調系統中，一部是39 

原生 00系列的，另一部是4000 

原文 7噸，另一部是160噸

### A8901 ℃號，，另一另一，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|℃|號|，|，|3 3 4 3
2|，另一部是|另一|另一|，|，|3 4 4 3
3|4000|，|，|，|，|3 4 4 3

 offplan ℃號，的 · 另一，，， · ，在，，

 swap ℃型，而 · 另一另一另一另一 · 另一為，系统

 cut ℃␠␠， · 另一␠␠， · ␠␠␠␠

### A8902 ℃0的2台，22℃是3是 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|℃|0|的|2|2 3 2 2
2|，另一部是|台|，|2|2|2 3 2 2
3|4000|℃|是|3|是|2 2 2 2

 offplan ℃0型0 · ，0系統2 · ℃，型是

 swap ℃0的2 · ，，22 · ℃，22

 cut ℃系统2的 · 另一，,台 · 是系统3台

### B8901 02熱冷，的，冷，的另一冷 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|2|熱|冷|3 3 1 3
2|，另一部是|，|的|，|冷|3 3 1 1
3|4000|，|的|另一|冷|3 3 1 1

 offplan 0℃型冷 · 式空，型 · 式2，型

 swap 02熱冷 · ，的，冷 · ，的空调冷

 flip 02熱冷 · ，的，冷 · ，的另一冷

 cut 0的33 · 0的33 · 0的3的

### B8902 0型，，另一，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|型|，|，|2 1 2 2
2|，另一部是|另一|，|，|，|2 1 2 2
3|4000|，|，|，|，|2 1 2 2

 offplan 000制冷 · 量，，但 · 另一有1该

 swap 0型，， · 另一，，， · ，，，，

 flip 0型，， · 另一，，， · ，，，，

 cut 0，，， · ，，，， · ，，，，

### C8901 0，冷冷冷，，冷冷，，冷 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|，|冷|冷|2 2 2 2
2|，另一部是|冷|，|，|冷|2 2 2 2
3|4000|冷|，|，|冷|2 2 2 2

 offplan ℃，型型 · 式，，熱 · 量，，冷

 swap 0，冷冷 · 系統，，冷 · 熱，，熱

 flip 0，冷冷 · 兩，，冷 · 冷，，冷

 cut 0，，， · ，，，， · ，，，，

### C8902 04，，另一另一，空調系統，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|4|，|，|1 1 1 1
2|，另一部是|另一|另一|，|空|3 1 1 1
3|4000|調|系統|，|，|1 1 1 1

 offplan 02，的 · 另一2，的 · 制冷板是的

 swap 04，， · 另一另一，空 · 調系統，，

 flip 04，， · 另一另一，空 · 調系統，，

 cut 0，，， · ，，，的 · ，空，，

### D8901 0，，，，空，，，系統，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|，|，|，|1 1 1 1
2|，另一部是|，|空|，|，|1 1 1 1
3|4000|，|系統|，|，|1 1 1 1

 offplan ℃℃2， · 另一系統另一另一 · 部33，

 swap 0，，， · 一部空，， · ，，，，

 flip 0，，， · ，空，， · ，系統，，

 cut 0，，， · ，，，， · ，，，，

### D8902 ℃，，，一部，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|℃|，|，|，|4 1 1 1
2|，另一部是|一部|，|，|，|1 1 1 1
3|4000|，|，|，|，|1 1 1 1

 offplan ℃，，， · 一部，，， · ，，，，

 swap ℃，，， · 一部，，， · ，，，，

 flip ℃，，， · 一部，，， · ，，，，

 cut ℃，，， · 一部，，， · 一部，，，

### E8901 0，並系統，，，的冷，，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|，|並|系統|3 3 4 3
2|，另一部是|，|，|，|的|3 3 3 3
3|4000|冷|，|，|2|3 3 3 3

 offplan 0，，系統 · ，，，的 · ，，，，

 swap 0，並系統 · ，，，的 · 冷，，，

 flip 0，並系統 · ，，，的 · 冷，，，

 cut 0，，系統 · 中，，， · ，，，，

### E8902 0，1系统是中1一台是中央1系统 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00系列的|0|，|1|系统|1 1 1 1
2|，另一部是|是|中|1|一台|1 1 1 1
3|4000|是|中央|1|系统|1 1 1 1

 offplan 0，1的 · 冷數1是 · 1的1的

 swap 0，1系统 · 是中1一台 · 是中央1系统

 flip 0，1系统 · 是中1一台 · 是空1系统

 cut 0，.系统 · 中，.另一 · 是的.系统

## 119 train-s2136 

输入 在這段期間，克里斯多弗街位於第六和第七大道間的街區被曼哈頓 

原生 市的警察局所佔領，並被稱為 

原文 區政府賦予「石牆街」（Ston

### A8901 的成為的所佔，，區域的為，並 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|的|成為|的|所|4 4 4 4
2|所佔領，|佔|，|，|區域|4 4 4 4
3|並被稱為|的|為|，|並|4 4 4 4

 offplan 的佔的的 · 區域，，， · ，成為，，

 swap 的成為的所 · 佔，，， · ，，，，

 cut 的付的的 · 街道層的的 · 街道␠�，的

### A8902 的區區作為了區，的確，，區 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|的|區|區|作為|2 2 2 2
2|所佔領，|了|區|，|的|2 2 2 2
3|並被稱為|確|，|，|區|2 2 2 2

 offplan 的區區區 · 的␠�的區 · 的區區區

 swap 的區區作為 · 了區，的 · 中心，，區

 cut 的␠�的區 · 塊␠�區區 · 塊␠�區區

### B8901 的到區曼哈的路曼哈的街曼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|的|到|區|曼|3 3 3 3
2|所佔領，|哈|的|路|曼|3 3 3 3
3|並被稱為|哈|的|街|曼|3 3 1 3

 offplan 的家區財 · 政所區財 · 政的財財

 swap 的到區曼 · 哈的路曼 · 哈的街曼

 flip 的到區曼 · 哈的路曼 · 哈的街曼

 cut 的的a羅 · 斯的a羅 · 斯的a羅

### B8902 的街，街道和，，，，，，街道 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|的|街|，|街道|2 1 1 1
2|所佔領，|和|，|，|，|2 1 1 1
3|並被稱為|，|，|，|街道|2 2 1 1

 offplan 的區街道的 · 街道和和並 · 列分，並

 swap 的街，街道 · 和，，， · ，，，街道

 flip 的街，街道 · 和，，， · ，，，街道

 cut 的，，區 · ，，，街 · 區，，街

### C8901 市大大區的區的區區，，區 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|市|大|大|區|2 2 2 2
2|所佔領，|的|區|的|區|2 2 2 2
3|並被稱為|區|，|，|區|2 2 2 2

 offplan 區區區區 · 區範的曼 · 哈大道曼曼

 swap 市區大區 · 的區，區 · 區，，區

 flip 市大大區 · 的區，區 · 區，，區

 cut 區，，區 · 間，，， · ，，，，

### C8902 市成為，拆除，為，，，成為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|市|成為|，|拆除|1 1 1 1
2|所佔領，|，|為|，|，|1 1 1 1
3|並被稱為|，|成為|，|，|1 1 1 1

 offplan 市區的的 · 建所公司所 · 佔為，，

 swap 市成為為拆除 · 建築，，的 · 街道，，，

 flip 市成為為改造 · 而的，的 · 確，，，

 cut 市克的的 · 區斯市的 · 政府克所的

### D8901 區並，的曼，，，，街，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|區|並|，|的|1 1 1 1
2|所佔領，|曼|，|，|，|1 1 1 1
3|並被稱為|，|街|，|，|1 1 1 1

 offplan 區區，的 · 「，和， · 」區，，

 swap 區區，的 · 「，，， · ，，，，

 flip 區並，的 · 曼，，， · ，街，，

 cut 區區，， · 曼，，， · ，，，，

### D8902 區區，，並，，，並，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|區|區|，|，|1 1 1 1
2|所佔領，|並|，|，|，|1 1 1 1
3|並被稱為|並|，|，|，|1 1 1 1

 offplan 區區，區 · 內的，， · ，，，，

 swap 區區，， · 並，，， · 並，，，

 flip 區區，， · 並，，， · 並，，，

 cut 區的，的 · 的，，的 · 的的，的

### E8901 市的的的街道，的並列的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|市|的|的|的|4 4 4 3
2|所佔領，|街道|，|的|並|3 3 4 1
3|並被稱為|列|的|的|的|4 3 3 1

 offplan 市改造區街道 · 改造所管理街道 · ，，，，

 swap 市的的的 · 街道，的並 · 列的的的

 flip 市的的的 · 街道，的並 · 列的的的

 cut 區的的的 · 街道，的和 · 的的的的

### E8902 的「的「」「「「」「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市的警察局|的|「|的|「|3 1 1 3
2|所佔領，|」|「|「|「|3 1 1 1
3|並被稱為|」|「|「|「|3 1 1 1

 offplan 的區的區 · 分佔區。 · 這區e區

 swap 的「的「 · 」「「「 · 」「「「

 flip 的「的「 · 」「「「 · 」「「「

 cut 的為的。 · 和路e路 · 線路e路

## 120 train-s918 

输入 高中時就是學校歌唱比賽常勝軍的方季惟， 

原生 現在是中央電視台的歌唱主持人，他說：“ 

原文 曾試音唱過台視八點檔電視劇

### A8901 現在成為，，她，，的，成為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|成為|，|，|4 4 4 4
2|台的歌唱主持人|她|，|，|的|4 4 4 4
3|，他說：“|，|成為|，|，|4 4 4 4

 offplan 現在成為，的 · 她，，的 · ，成為，她

 swap 現在以，， · 成為成為，的 · 對，，，

 cut 現在␠到的 · ，␠，， · ␠␠，，

### A8902 現在，現在他已成為成為成為中國的歌手歌手 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|，|現在|他|2 2 2 2
2|台的歌唱主持人|已|成為|成為|成為|2 2 2 2
3|，他說：“|中國|的|歌手|歌手|2 1 2 2

 offplan 現在，00 · 後已的學校 · 歌唱，，歌唱

 swap 現在，現在他 · 已已成為成為 · 中國的歌手歌手

 cut 現在，，歌 · 迷，，樂 · 團，，樂

### B8901 現在到他歌手的的，的，，他歌手 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|到|他|歌手|3 3 1 3
2|台的歌唱主持人|的|的|，|的|3 3 1 3
3|，他說：“|，|，|他|歌手|3 3 1 3

 offplan 現在2學張 · 家的，張 · 家，係張

 swap 現在到他歌手 · 的的，的 · ，，他歌手

 flip 現在到他歌手 · 的的，的 · ，的他歌手

 cut 現在到o張 · 家的o張 · 家，o張

### B8902 今年，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|今年|，|，|，|2 1 2 2
2|台的歌唱主持人|，|，|，|，|2 2 2 2
3|，他說：“|，|，|，|，|2 2 2 2

 offplan 現在2「現在 · 已經2了就 · 開始了了了

 swap 今年，，， · ，，，， · ，，，，

 flip 今年，，， · ，，，， · ，，，，

 cut 今年,，, · ，,,, · ␠,,,

### C8901 今年後2後，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|今年|後|2|後|2 2 2 2
2|台的歌唱主持人|，|，|，|，|2 2 2 2
3|，他說：“|，|，|，|，|2 2 2 2

 offplan 現在成為2上 · 學部大學， · 他已已他

 swap 今年後2後 · ，，，， · ，，，，

 flip 今年後2後 · ，，，， · ，，，，

 cut 今年後，後 · 來，，， · ，，，，

### C8902 現在現在，，，成為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|現在|，|，|1 1 1 1
2|台的歌唱主持人|，|成為|，|，|1 1 1 1
3|，他說：“|，|，|，|，|1 1 1 1

 offplan 現在後，， · 他成為，， · ，成為，，

 swap 現在現在，， · ，成為，， · ，，，，

 flip 現在現在，， · ，成為，， · ，，，，

 cut 現在在，， · 成為子，， · 成為在，，

### D8901 現在，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|，|，|，|1 1 1 1
2|台的歌唱主持人|，|，|，|，|1 1 1 1
3|，他說：“|，|，|，|，|1 1 1 1

 offplan 現在，在在 · 國，，， · ，，，，

 swap 現在，，， · ，，，， · ，，，，

 flip 現在，，， · ，，，， · ，，，，

 cut 現在，，， · ，，，, · ，，，,

### D8902 現在現在，，她，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|現在|，|，|1 1 1 1
2|台的歌唱主持人|她|，|，|，|1 1 1 1
3|，他說：“|，|，|，|，|1 1 1 1

 offplan 現在在，， · 他，，， · ，，，，

 swap 現在現在，， · 她，，， · ，，，，

 flip 現在現在，， · 她，，， · 她，，，

 cut 現在，，， · 他，,， · 也，,,

### E8901 現在，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|，|，|，|4 4 4 3
2|台的歌唱主持人|，|，|，|，|3 3 4 3
3|，他說：“|，|，|，|，|3 3 4 3

 offplan 現在演唱團歌手 · ，，，的 · ，，，，

 swap 現在，，， · ，，，， · ，，，，

 flip 現在，，， · 現在，，， · ，，，，

 cut 現在，的， · 他的的， · 在的的，

### E8902 現在了「「小「」「小「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|現在是中央電視|現在|了|「|「|3 1 1 3
2|台的歌唱主持人|小|「|」|「|3 1 1 3
3|，他說：“|小|「|「|「|3 3 1 1

 offplan 現在成為這了 · 年的了歌手歌手 · ，他。歌手

 swap 現在了這「 · 小「」「 · 小「「「

 flip 現在了這「 · 小「」「 · 小「「「

 cut 現在這在「 · 國」e「 · 歌「「「

## 121 train-s1333 

输入 因楊廷和之子楊慎為明朝四川唯一的 

原生 文人，楊慎的詩作在明代詩人 

原文 狀元，墓地也被稱為狀元墳

### A8901 文官,而楊成為,之子,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|官|,|而|3 4 4 4
2|慎的詩作|楊|成為|,|之|4 4 4 4
3|在明代詩人|子|,|,|,|3 4 4 4

 offplan 文學,而 · 被成為,之 · 子稱"《

 swap 文官,, · 楊官,, · 楊被,,

 cut 文正,, · 楊␠�,, · 楊␠�,,

### A8902 文學，文學家學，文學家，，文學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|學|，|文學|2 2 2 2
2|慎的詩作|家|學|，|文學|2 3 2 2
3|在明代詩人|家|，|，|文學|2 3 2 2

 offplan 學學學學 · 士，學學 · 士，，學

 swap 文學學文學 · 教授學，文學 · 家學學學

 cut 文..人 · ，，，之 · 子，，之

### B8901 文官後慎，的後文官，後文 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|官|後|慎|3 1 1 1
2|慎的詩作|，|的|後|文|1 1 1 1
3|在明代詩人|官|，|後|文|3 1 1 1

 offplan 文官學慎 · ,的以慎 · 為學學慎

 swap 文官後慎 · ，的後文 · 官，後文

 flip 文官後慎 · ，的後文 · 官，後文

 cut 文子o慎 · ,的o␠� · �子o␠�

### B8902 文，，為明，，為明，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|，|，|為|1 1 1 1
2|慎的詩作|明|，|，|為|1 1 1 1
3|在明代詩人|明|，|，|為|1 1 1 1

 offplan 文官)後 · 人,,為 · 明,文,

 swap 文，，為 · 明，，為 · 明，，為

 flip 文，，為 · 明，，為 · 明，，為

 cut 文,,, · ,,,, · ,↵↵,,,

### C8901 文後,後世,,後人,,後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|後|,|後|2 2 2 2
2|慎的詩作|世|,|,|後|2 2 2 2
3|在明代詩人|人|,|,|後|2 2 2 2

 offplan 文學皇帝後 · ,，,後 · 世被,後

 swap 文後,後 · 世,,後 · 人,,後

 flip 文後,後 · 世,,後 · 人,,後

 cut 文，,後 · ,,,, · ,,,,

### C8902 文官，，在出，，，力，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|官|，|，|1 1 1 1
2|慎的詩作|在|出|，|，|1 1 1 1
3|在明代詩人|，|力|，|，|1 1 1 1

 offplan 文官，， · 他學，， · ，，，，

 swap 文學，， · 在為，， · ，，，，

 flip 文科，， · 在為，， · ，，，，

 cut 文子，, · 在為文, · 學,，,

### D8901 文，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|，|，|，|1 1 1 1
2|慎的詩作|，|，|，|，|1 1 1 1
3|在明代詩人|，|，|，|，|1 1 1 1

 offplan 文學，, · 在於其其 · 文學，，

 swap 文，，， · ，，，， · ，，，，

 flip 文，，， · ，，，， · ，，，，

 cut 文，，, · ，，，, · ，，,,

### D8902 學學，，他學，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|學|學|，|，|1 1 1 1
2|慎的詩作|他|學|，|，|1 1 1 1
3|在明代詩人|為|，|，|，|1 1 1 1

 offplan 學文，， · 楊楊，， · 楊，，，

 swap 學學，， · 他學，， · 為，，，

 flip 學學，， · 後學，， · 為，，，

 cut 學士,, · 楊為,, · 楊為,,

### E8901 學，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|學|，|，|，|4 4 4 3
2|慎的詩作|，|，|，|，|4 3 3 3
3|在明代詩人|，|，|，|，|4 3 3 3

 offplan 文官，， · 在學，以 · 楊，文，

 swap 學，，， · ，，，， · ，，，，

 flip 學，，， · ，，，， · ，，，，

 cut 學,,， · ,,,, · 在,,,

### E8902 文官《，其《《《《《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|文人，楊|文|官|《|，|3 1 1 1
2|慎的詩作|其|《|《|《|3 1 1 1
3|在明代詩人|《|《|《|《|3 1 1 1

 offplan 文學漢學 · 家學文學 · ,為文,

 swap 文官《， · 其《《《 · 《《《《

 flip 文官《， · 其《《《 · 《《《《

 cut 文oe, · 其,e␠the · ,,e,

## 122 train-s3833 

输入 歌曲在告示牌百強單曲榜中空 

原生 降第10位，成為2022年 

原文 降第三名，頂峰時曾獲得第二名。

### A8901 缺列，，這為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|列|，|，|4 4 4 4
2|位，成為2|這|為|，|，|4 4 4 4
3|022年|，|，|，|，|4 4 4 4

 offplan 缺列，榜 · 單為，這 · 首是，的

 swap 缺列，排名第 · 1位，， · 這成為，，

 cut 缺,，， · ,␠,, · ␠,,,

### A8902 降榜榜排名第1位1第，，這排行 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|降|榜|榜|排名第|2 2 2 2
2|位，成為2|1|位|1|第|3 3 2 2
3|022年|，|，|這|排行|2 2 2 2

 offplan 降榜榜排名第 · 1位10 · 月，，0

 swap 降榜榜排名第 · 1位1排行 · ，，《這

 cut 降↵␠-年 · 團↵,樂 · 團↵,樂

### B8901 缺的排行錄取2歌曲這首的歌曲這 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|的|排行|錄|3 3 3 1
2|位，成為2|取|2|歌曲|這|3 3 1 3
3|022年|首|的|歌曲|這|3 3 1 3

 offplan 缺，但李 · 思《單張 · 》》》張

 swap 缺的排行錄 · 取2歌曲這 · 首的歌曲這

 flip 缺的排行錄 · 取2歌曲這 · 首的歌曲這

 cut 缺的o␠the · ␠night的o␠the · ␠night的o␠�

### B8902 缺，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|，|，|，|2 2 1 1
2|位，成為2|，|，|，|，|2 1 1 1
3|022年|，|，|，|，|2 1 1 1

 offplan 缺位空這 · 首2是這 · 首2首這

 swap 缺，，， · ，，，， · ，，，，

 flip 缺，，， · ，，，， · ，，，，

 cut 缺,,, · ,,,, · 。,,,

### C8901 缺，，20，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|，|，|2|2 2 2 2
2|位，成為2|0|，|，|，|2 2 2 2
3|022年|，|，|，|，|2 2 2 2

 offplan 缺榜張排名第 · ，，0， · ，排行，，

 swap 缺，，2 · 0，，， · ，，，，

 flip 缺，，2 · 0，，， · ，，，，

 cut 缺，，1 · 9，，， · ，，，，

### C8902 降位，，這成為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|降|位|，|，|1 1 1 1
2|位，成為2|這|成為|，|，|3 1 1 1
3|022年|，|，|，|，|1 1 1 1

 offplan 缺了了， · 這但了， · 這了了音樂

 swap 降了了有一 · 個個，首 · 爾了，，

 flip 降位，， · 這成為，創作 · 人了一，，

 cut 缺，，， · ，，，， · ，，，，

### D8901 缺，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|，|，|，|1 1 1 1
2|位，成為2|，|，|，|，|1 1 1 1
3|022年|，|，|，|，|1 1 1 1

 offplan 降榜排行但 · ，成為，並 · 列，，這

 swap 缺，，， · ，，，， · ，，，，

 flip 缺，，， · ，，，， · ，，，，

 cut 缺，，, · ，，，, · ，，，,

### D8902 缺榜，，這，，，這，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|榜|，|，|4 1 1 1
2|位，成為2|這|，|，|，|1 1 1 1
3|022年|這|，|，|，|1 1 1 1

 offplan 降榜，了 · 不␠␠， · 這但，可以

 swap 缺榜，， · 這，，， · 這，，，

 flip 缺榜，， · 這，，， · 這，，，

 cut 缺，,, · ,，,, · 。，,,

### E8901 缺，1，2，2，3，2， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|，|1|，|3 3 3 3
2|位，成為2|2|，|2|，|3 3 3 3
3|022年|3|，|2|，|3 3 3 3

 offplan 缺，榜榜 · 單，，， · ，，，，

 swap 缺，1， · 2，2， · 3，2，

 flip 缺，1， · 2，2， · 3，2，

 cut 缺，，, · ，，，, · ，，，，

### E8902 缺了《排行》，》名單了《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|降第10|缺|了|《|排行|4 1 1 1
2|位，成為2|》|，|》|名|3 1 1 1
3|022年|單|了|《|《|3 1 1 1

 offplan 降了↵了 · ，位↵↵， · 位↵↵↵↵了

 swap 缺了《排行 · 》，》名 · 單《《《

 flip 缺了《排行 · 》，》名 · 單了《《

 cut 缺，,名 · 單,在歌手 · 是名,名

## 123 train-s2954 

输入 作為一名歷史上世界級的中場球員，蘇格拉底是巴西隊於19 

原生 94年世界杯的主力中場，他以出色的 

原文 82年（西班牙）及1986年

### A8901 92的的總，，，，是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|2|的|的|3 3 4 3
2|的主力中場|總|，|，|，|3 4 4 4
3|，他以出色的|，|是|，|，|3 4 4 4

 offplan 97的隊 · 員，，， · ，他，他

 swap 92的的 · 總，，， · ，隊，，

 cut 9␠的的 · 中␠ch，， · 他␠ch␠球

### A8902 90後100的10個1球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|0|後|1|2 2 2 2
2|的主力中場|0|0|的|1|2 2 2 2
3|，他以出色的|0|個|1|球|2 2 2 2

 offplan 9029 · 年的，球 · �，，2

 swap 90後1 · 00的1 · 0名2球

 cut 9年2冠 · 的的2冠 · 主，，後

### B8901 92球球賽的球巴西球主球球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|2|球|球|3 3 3 3
2|的主力中場|賽|的|球|巴西|3 3 3 3
3|，他以出色的|球|主|球|球|3 3 3 3

 offplan 92隊2 · 的的足球隊 · 員主隊隊

 swap 92球球 · 賽的球巴西 · 球主球球

 flip 92球球 · 賽的球巴西 · 球主球球

 cut 9的oo · ，的oo · ，，oo

### B8902 989，1，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|8|9|，|2 1 1 1
2|的主力中場|1|，|，|，|2 1 1 1
3|，他以出色的|1|，|，|，|2 1 1 1

 offplan 9822 · 年後世隊 · 的球的這

 swap 989， · 1，，， · 1，，，

 flip 989， · 1，，， · 1，，，

 cut 9，，， · ，，，， · ，，，，

### C8901 922後的，，隊中後，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|2|2|後|2 2 2 2
2|的主力中場|的|，|，|隊|2 2 2 2
3|，他以出色的|中|後|，|後|2 2 2 2

 offplan 95的的 · 總隊，2 · 0，1，

 swap 923後 · 的隊，隊 · 主後，後

 flip 922後 · 的隊，隊 · 員後，後

 cut 91的的 · 中，，， · ，，，，

### C8902 9的的的中誰，，他是，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|的|的|的|3 1 1 1
2|的主力中場|中|誰|，|，|3 1 1 1
3|，他以出色的|他|是|，|，|1 1 1 1

 offplan 9的的的 · 中在，， · 他在，，

 swap 9的，世界 · 隊球，， · 他是，，

 flip 9的的的 · 中一名，， · 在在，，

 cut 9斯的的 · 代表球，， · 他在，於

### D8901 9422年世界杯，的在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|4|2|2|1 1 1 1
2|的主力中場|年|世界杯|，|的|1 1 1 1
3|，他以出色的|在|，|，|，|1 1 1 1

 offplan 93的2 · 0，，， · ，，，，

 swap 9422 · 年世界杯，的 · 隊隊，，

 flip 9422 · 年世界杯，的 · 在，，，

 cut 9年的， · 他，，， · ，，，,

### D8902 9年11月後，，在巴西，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|年|1|1|4 1 1 1
2|的主力中場|月|後|，|，|1 1 1 1
3|，他以出色的|在|巴西|，|，|1 1 1 1

 offplan 99，， · 並91， · 年9，，

 swap 9年11 · 月後，， · 在巴西，，

 flip 9年11 · 月後，， · 在巴西，，

 cut 9年11 · 月月1的 · 世界杯隊，的

### E8901 91的的總，，代表巴西，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|1|的|的|3 4 4 4
2|的主力中場|總|，|，|代表|3 4 4 4
3|，他以出色的|巴西|，|的|的|4 4 4 4

 offplan 912隊 · 與，隊的 · 總球，。

 swap 91的的 · 總，，代表 · 巴西，的的

 flip 91的的 · 總，，代表 · 巴西，的的

 cut 9，的的 · 代表，，， · ，，，，

### E8902 99國世界足球球世界巴西國家隊的巴西 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|94年世界杯|9|9|國|世界|3 1 1 1
2|的主力中場|足球|球|世界|巴西|3 1 1 1
3|，他以出色的|國家|隊|的|巴西|3 1 1 1

 offplan 99世世界 · �後決賽 · 中球的的

 swap 99國世界 · 足球球世界巴西 · 國家隊的巴西

 flip 99國世界 · 足球球世界巴西 · 國家隊的巴西

 cut 9年的隊 · 長球e球 · 。球球球

## 124 train-s495 

输入 關於廖添丁的死期，最關鍵的紀錄應是明治42年11月30日 

原生 ，廖添丁在東京的「東京大 

原文 ，臺北廳長井村大吉致總督

### A8901 ，1，1，1，的，日，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|1|，|1|4 3 4 3
2|在東京的|，|1|，|的|4 4 4 4
3|「東京大|，|日|，|，|4 3 4 4

 offplan ，1，1 · ，，，的 · ，廖，在

 swap ，1，的 · 死死亡，， · ，，，，

 cut ，亡，， · ，␠，。 · ，␠␠。↵↵

### A8902 ，，「他死␠」他死，1他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|，|「|他|2 3 2 2
2|在東京的|死|␠|」|他|2 3 2 2
3|「東京大|死|，|1|他|2 2 2 2

 offplan ，，「0 · 」」」」 · 」10」

 swap ，，「他 · 死␠」」 · 。1，他

 cut ，，，上 · 世，，人 · ，，，人

### B8901 ，1死亡的，1他被，1死亡被 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|1|死亡|的|3 3 1 1
2|在東京的|，|1|他|被|3 1 1 1
3|「東京大|，|1|死亡|被|3 1 1 1

 offplan ，1死亡的 · 日期，日期日 · ，2，日

 swap ，1死亡的 · ，1他被 · ，1死亡被

 flip ，1死亡的 · ，1他被 · ，1死亡被

 cut ，的o陳 · ，的oo · ，，oo

### B8902 ，1，為1，，為11，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|1|，|為|2 1 1 1
2|在東京的|1|，|，|為|2 1 1 1
3|「東京大|1|1|，|為|1 1 1 1

 offplan ，11「 · 1後」」 · 的的「「

 swap ，1，為 · 1，，為 · 11，為

 flip ，1，為 · 1，，為 · 11，為

 cut ，,，, · ，,，, · ，,，,

### C8901 ，日，後，，，後，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|日|，|後|2 2 2 2
2|在東京的|，|，|，|後|2 2 2 2
3|「東京大|，|，|，|，|2 2 2 2

 offplan ，而的的 · 死死亡年他 · 為，11

 swap ，日，後 · ，日，後 · ，，，，

 flip ，日，後 · ，，，後 · ，，，，

 cut ，u，， · ，u，， · ，u，，

### C8902 ，1，，1死亡，，，死，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|1|，|，|1 1 1 1
2|在東京的|1|死亡|，|，|1 1 1 1
3|「東京大|，|死|，|，|1 1 1 1

 offplan ，11的 · 死數數， · 是數1，

 swap ，1，， · 1有，， · 1一，，

 flip ，死亡，， · 1死亡，， · 1死，，

 cut ，克，， · ，，，， · ，，，，

### D8901 ，1，，，2，，，1，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|1|，|，|1 1 1 1
2|在東京的|，|2|，|，|1 1 1 1
3|「東京大|，|1|，|，|1 1 1 1

 offplan ，而，而 · 的，在的 · 時，␠␠

 swap ，1，， · ，1，， · ，1，，

 flip ，1，， · ，2，， · ，1，，

 cut ，，，， · ，，，， · ，，，,

### D8902 的他，，在，，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|的|他|，|，|1 1 1 1
2|在東京的|在|，|，|，|1 1 1 1
3|「東京大|的|，|，|，|1 1 1 1

 offplan 的他，， · 在他，， · 的，，，

 swap 的他，， · 在，，， · 的，，，

 flip 的他，， · 在，，， · 的，，，

 cut 的，，的 · ，，，, · 1，,,

### E8901 ，1的的死，，，，，1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|1|的|的|4 4 4 4
2|在東京的|死|，|，|，|4 4 4 3
3|「東京大|，|，|1|，|4 3 4 3

 offplan ，11， · 111， · 1，死亡，

 swap ，1的的 · 死，，， · ，，1，

 flip ，1的的 · 死，，， · ，，1，

 cut ，的的， · 他的，， · ，的的，

### E8902 ，「「「」「「「「「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，廖添丁|，|「|「|「|3 3 1 3
2|在東京的|」|「|「|「|3 1 1 3
3|「東京大|「|「|「|「|3 1 1 3

 offplan ，死亡1的 · 日期為這。 · 在死亡↵↵「

 swap ，「「「 · 「「「「 · 「「「「

 flip ，「「「 · 「「「「 · 「「「「

 cut ，死.「 · 1「o「 · 1「o「

## 125 train-s1572 

输入 雖然紅襪在第七場一開始就取得3比0的 

原生 勝利，但最終卻在第七場被紅� 

原文 領先，但最終還是輸掉了比賽，無緣

### A8901 勝，，但最終在，，紅，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|，|但|4 4 4 4
2|最終卻在第七|最終|在|，|，|4 4 4 4
3|場被紅�|紅|，|，|的|4 4 4 4

 offplan 勝優，但 · 最終後，在 · 第場中的

 swap 勝，，但 · 最終在，， · 紅球，，

 cut 勝,,， · 但␠,, · ，␠,,

### A8902 勝，，勝出，22歲022 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|，|勝|2 2 2 2
2|最終卻在第七|出|，|2|2|2 2 2 2
3|場被紅�|歲|0|2|2|2 2 2 2

 offplan 勝，勝勝 · 球，，球 · 隊，但7

 swap 勝，勝勝 · 球oga，2 · 0022

 cut 勝勝,， · 但,,球 · 隊,,e

### B8901 勝球比分勝率到球球，到球球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|球|比分|勝|3 3 1 3
2|最終卻在第七|率|到|球|球|3 3 1 1
3|場被紅�|，|到|球|球|3 3 3 1

 offplan 勝勝勝勝 · ，但，球 · 隊主後在

 swap 勝球比分勝 · 率到球球 · ，到球球

 flip 勝球比分勝 · 率到球球 · ，到球球

 cut 勝到o球 · ，到球o · 球到oo

### B8902 勝，勝勝的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|勝|勝|2 1 1 1
2|最終卻在第七|的|，|，|，|2 2 1 1
3|場被紅�|，|，|，|，|2 1 1 1

 offplan 勝，勝勝 · 的2球但 · 最終球在卻

 swap 勝，勝勝 · 的，，， · ，，，，

 flip 勝，勝勝 · 的，，， · ，，，，

 cut 勝,,， · ,,,, · ,,,,

### C8901 勝，，勝後後，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|，|勝|2 2 2 2
2|最終卻在第七|後|後|，|，|2 2 2 2
3|場被紅�|，|，|，|，|2 2 2 2

 offplan 勝，勝勝 · 皆，，但 · 最終卻，後

 swap 勝，，勝 · 後後，， · ，，，，

 flip 勝，，勝 · 後後，， · ，，，，

 cut 勝,，， · 但,，， · ，,,,

### C8902 勝，，勝局球，，但但，勝 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|，|勝|3 1 1 1
2|最終卻在第七|局|球|，|，|1 1 1 1
3|場被紅�|但|但|，|勝|3 1 1 1

 offplan 勝，，勝 · 局在，， · 但球，，

 swap 勝，，勝 · 局球，， · 但但，勝

 flip 勝，，勝 · 後有，後 · 有有，，

 cut 勝冠，， · 但在在在 · 第七有，，

### D8901 勝勝，，但，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|勝|，|，|1 1 1 1
2|最終卻在第七|但|，|，|，|1 1 1 1
3|場被紅�|，|，|，|，|1 1 1 1

 offplan 勝勝，但 · 最終，在這 · 場的的，

 swap 勝勝，， · 但，，， · ，，，，

 flip 勝勝，， · 但，，， · ，，，，

 cut 勝,，, · 但,,, · ,,,,

### D8902 勝但勝，但卻，，這，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|但|勝|，|4 1 1 1
2|最終卻在第七|但|卻|，|，|4 1 1 1
3|場被紅�|這|，|，|，|1 1 1 1

 offplan 勝但,， · 但紅,在 · 第七場,,

 swap 勝但勝， · 但卻，， · 這，，，

 flip 勝但勝， · 但卻，， · 這，，，

 cut 勝，,, · ,，,, · 但，,,

### E8901 勝，並並沒有了，的，，的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|並|並|4 4 4 4
2|最終卻在第七|沒有|了|，|的|4 4 4 4
3|場被紅�|，|，|的|的|4 4 4 4

 offplan 勝勝勝勝 · 勝，勝勝 · 勝，球，

 swap 勝，並並 · 沒有了，的 · ，，的的

 flip 勝，並並 · 沒有了，的 · ，，的的

 cut 勝,，, · 但,,, · 在,,,

### E8902 勝，,勝出紅在紅場後場場 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|勝利，但|勝|，|,|勝|3 1 1 3
2|最終卻在第七|出|紅|在|紅|1 1 1 1
3|場被紅�|場|後|場|場|3 1 1 1

 offplan 勝，勝勝 · 的球在這 · 場後場場

 swap 勝，,勝 · 出紅在紅 · 場後場場

 flip 勝，,勝 · 出紅在紅 · 場後場場

 cut 勝,,勝 · 局這e, · 在球e隊

## 126 train-s24 

输入 1903年該學堂易名為北洋大學 

原生 ，並於1904年設立了第一 

原文 堂（今天津大學），丁家立仍任總

### A8901 ，，，而北成為為為北，，大學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|而|4 4 4 3
2|904年|北|成為|為|為|4 4 4 4
3|設立了第一|北|，|，|大學|3 4 4 3

 offplan ，學，， · 學，，1 · 98，1

 swap ，，，， · ，，，， · ，為，，

 cut ，,,， · ,為,， · ,,,,

### A8902 ，為學該學，，學校設為學學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|為|學|該|2 2 2 2
2|904年|學|，|，|學校|2 2 2 2
3|設立了第一|設|為|學|學|2 2 2 2

 offplan ，學學7 · 年，年7 · 月，學，

 swap ，為為該 · 學的，該 · 學，，大學

 cut ，，,人 · ，，，人 · ，，，人

### B8901 ，1，教授，學學教授，的，教授 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|1|，|教授|3 3 1 3
2|904年|，|學|學|教授|3 3 1 1
3|設立了第一|，|的|，|教授|3 3 1 1

 offplan ，由，中國 · 部學學學 · 堂教授，學

 swap ，1，教授 · ，學學教授 · ，的，教授

 flip ，1，教授 · ，學學教授 · ，的，教授

 cut ，至o教授 · 的的o為 · （三oo

### B8902 ，學，為中國，，為國，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|學|，|為|2 1 1 1
2|904年|中國|，|，|為|2 1 1 1
3|設立了第一|國|，|，|為|2 1 1 1

 offplan ，學請為 · 大學，為， · ，1請為

 swap ，學，為 · 中國，，為 · 國，，為

 flip ，學，為 · 中國，，為 · 國，，為

 cut ，,，, · ，,，, · ，,，,

### C8901 ，，，後改其，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|後|2 2 2 2
2|904年|改|其|，|，|2 2 2 2
3|設立了第一|，|，|，|，|2 2 2 2

 offplan ，並2私立 · 學校學，私立 · 大學學校學大學

 swap ，，，後 · 改，，， · ，，，，

 flip ，，，後 · 改其，， · ，，，，

 cut ，,，, · ,,,, · ,,,,

### C8902 ，為，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|為|，|，|1 1 1 1
2|904年|，|，|，|，|1 1 1 1
3|設立了第一|，|，|，|，|1 1 1 1

 offplan ，為堂， · 由業，， · ，，，，

 swap ，為，， · ，，，， · ，，，，

 flip ，為，， · ，，，， · ，，，，

 cut ，為，， · ，為，， · ，，，，

### D8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|，|1 1 1 1
2|904年|，|，|，|，|1 1 1 1
3|設立了第一|，|，|，|，|1 1 1 1

 offplan ，，，， · ，，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8902 ，，，，為，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|，|1 1 1 1
2|904年|為|，|，|，|1 1 1 1
3|設立了第一|，|，|，|，|1 1 1 1

 offplan ，學,學 · 堂)，，， · ，（，，

 swap ，，，， · 為，，， · ，，，，

 flip ，，，， · 為，，， · ，，，，

 cut ，，,, · ，，,, · ，，,,

### E8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|，|，|，|3 3 4 3
2|904年|，|，|，|，|4 3 4 3
3|設立了第一|，|，|，|，|3 3 3 3

 offplan ，，，， · ，，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### E8902 ，為1學堂學1學系學學學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並於1|，|為|1|學|3 3 1 1
2|904年|堂|學|1|學|1 1 1 1
3|設立了第一|系|學|學|學|3 1 1 1

 offplan ，為1大學 · ，其1學 · 期為學為

 swap ，為1學 · 堂學1學 · 系學學學

 flip ，為1學 · 堂學1學 · 系學學學

 cut ，oe, · 1oo␠the · ␠universityoo␠the

## 127 train-s857 

输入 1946年，庫柏力克正式加入《 

原生 國家電視局》（National␠Television␠Agency），成為國家電視 

原文 展望》雜誌社擔任新聞攝影記者

### A8901 國際國》》（，，杂志）））） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|國際|國|》|》|3 4 4 3
2|（National␠Television␠Agency|（|，|，|杂志|4 4 4 3
3|），成為國家電視|）|）|）|）|3 4 4 4

 offplan 國際》》的 · 編《，， · 成為成為，，

 swap 國家》》的 · 編，，， · ，成為，，

 cut 國際》》》 · 。，，》 · 》␠,》

### A8902 世界》》美国版杂志，美国版，，《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|世界|》|》|美国|2 1 1 1
2|（National␠Television␠Agency|版|杂志|，|美国|1 1 1 1
3|），成為國家電視|版|，|，|《|1 1 1 1

 offplan 世界》》》 · 杂志》期刊》 · 》》《》

 swap 世界》》》 · 杂志，，美国 · 记者，，美国

 cut 國家》》》 · （，,軍 · 事））軍

### B8901 國家的》》（《，《）的）》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|國家|的|》|》|3 3 1 3
2|（National␠Television␠Agency|（|《|，|《|3 3 1 3
3|），成為國家電視|）|的|）|》|3 1 1 1

 offplan 人民的》》 · （编辑社杂志 · ）的社）

 swap 國家的》》 · （《，《 · ）的）》

 flip 國家的》》 · （《，《 · ）的）》

 cut 人民的》》 · （的o的 · ））o的

### B8902 世界，》，并，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|世界|，|》|，|2 1 1 1
2|（National␠Television␠Agency|并|，|，|，|2 1 1 1
3|），成為國家電視|，|，|，|，|2 1 1 1

 offplan 世界》》》 · 杂志1，《 · 世界》》》

 swap 世界，》， · 并，，， · ，，，，

 flip 世界，》， · 并，，， · ，，，，

 cut 世界，》》 · 杂志，，， · ，，，，

### C8901 世界》》》杂志週，，並他，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|世界|》|》|》|2 2 2 2
2|（National␠Television␠Agency|杂志|週|，|，|2 2 2 2
3|），成為國家電視|並|他|，|，|2 2 2 2

 offplan 世界》》》 · 杂志杂志杂志》 · 。编辑》《

 swap 世界》》》 · 杂志週，， · 並後，，

 flip 世界》》》 · 杂志週，， · 並他，，

 cut 世界》》》 · 。，，， · ，，，，

### C8902 國際法》》，並《，，成為成為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|國際|法|》|》，|1 1 1 1
2|（National␠Television␠Agency|並|《|，|，|1 1 1 1
3|），成為國家電視|成為|成為|，|，|1 1 1 1

 offplan 世界法》》 · 。编，， · 1法，，

 swap 國際法》，》， · 並成為，， · 成為成為，，

 flip 國際法》》， · 並並，， · 並成為，，

 cut 國際格》，》， · 並在，， · ，斯，，

### D8901 國家》》》。《，，》，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|國家|》|》|》|1 1 1 1
2|（National␠Television␠Agency|。|《|，|，|1 1 1 1
3|），成為國家電視|》|，|，|，|1 1 1 1

 offplan 國際》》》 · 。，，， · ，，，，

 swap 國家》》》 · 。《，， · 》，，，

 flip 國家》》》 · 。《，， · 》，，，

 cut 國家》》》 · 。，，， · ，，，,

### D8902 國家法》》的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|國家|法|》|》|1 1 1 1
2|（National␠Television␠Agency|的|，|，|，|1 1 1 1
3|），成為國家電視|，|，|，|，|1 1 1 1

 offplan 國際法》》 · 。委员会，， · 是是，，

 swap 國家法》》 · 。，，， · ，，，，

 flip 國家法》》 · 。，，， · ，，，，

 cut 國家》.》 · 雜，，. · 他，，.

### E8901 國家》，组织，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|國家|》|，|组织|3 3 4 3
2|（National␠Television␠Agency|，|，|，|，|3 4 4 3
3|），成為國家電視|，|，|，|，|4 3 4 3

 offplan 馬》，》 · 在，，部 · ，，，，

 swap 國家》，组织 · ，，，， · ，，，，

 flip 國家》，的 · ，，，， · ，，，，

 cut 國家》》》 · （，，， · ）的，，

### E8902 世界《《《《《《《《《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國家電視局》|世界|《|《|《|3 1 1 1
2|（National␠Television␠Agency|《|《|《|《|1 1 1 1
3|），成為國家電視|《|《|《|《|1 1 1 1

 offplan 世界為》》 · （刊，， · 是《，《

 swap 世界《《《 · 》《《《 · 《《《《

 flip 世界《《《 · 《《《《 · 《《《《

 cut 世界》》法 · ，，，， · ，，，，

## 128 train-s520 

输入 他在西班牙的見聞也促成了他的第三部小說：182 

原生 7年，他寫了一本關於西班牙的書， 

原文 6年出版的《最後的薩拉只家族的

### A8901 5，。。。。。。。␠。。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|5|，|。|。|3 4 4 4
2|寫了一本關於|。|。|。|。|4 4 4 4
3|西班牙的書，|。|␠|。|。|3 3 4 4

 offplan 5《。。 · 。。。。 · 。《。。

 swap 5，。。 · 。。。。 · 。␠。。

 cut 3␠，， · 這␠�␠， · 是␠�␠。

### A8902 7，，他說，1他寫的，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|7|，|，|他|3 3 2 2
2|寫了一本關於|說|，|1|他|2 3 2 2
3|西班牙的書，|寫|的|，|他|2 2 2 2

 offplan 7，，8 · ，，，他 · 以，18

 swap 7，《他 · 與，》，他 · 與，，他

 cut 7，的e · 著，，e · 著，，e

### B8901 52《書的》》書的到他書 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|5|2|《|書|4 3 3 3
2|寫了一本關於|的|》|》|書|1 1 1 1
3|西班牙的書，|的|到|他|書|3 3 1 1

 offplan 3，《， · ）的書書 · 。。，書

 swap 52《書 · 的》》書 · 的到他書

 flip 52《書 · 的》》書 · 的到他書

 cut 7的os · os的o的 · o的oo

### B8902 7，，，這，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|7|，|，|，|2 1 1 1
2|寫了一本關於|這|，|，|，|2 1 1 1
3|西班牙的書，|，|，|，|，|2 1 1 1

 offplan 32《《 · 的的》在 · 1111

 swap 3，，， · 這，，， · ，，，，

 flip 3，，， · 這，，， · ，，，，

 cut 3,，, · ，,，, · 。,,,

### C8901 5，，，。，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|5|，|，|，|2 2 2 2
2|寫了一本關於|。|，|，|，|2 2 2 2
3|西班牙的書，|，|，|，|，|2 2 2 2

 offplan 7，，。 · 這是，是 · 他的的，他

 swap 5，，， · 。，，， · ，，，，

 flip 5，，， · 。，，， · ，，，，

 cut 5，，， · ，，，， · ，，，，

### C8902 31，，這為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|3|1|，|，|1 1 1 1
2|寫了一本關於|這|為|，|，|3 1 1 1
3|西班牙的書，|，|，|，|，|1 1 1 1

 offplan 3。。， · 這他，， · 在了，，

 swap 72，， · 這為，， · ，，，，

 flip 31，， · 這為，， · ，，，，

 cut 7,，， · 這,，， · 這,，,

### D8901 7，，，。，，，。。，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|7|，|，|，|1 1 1 1
2|寫了一本關於|。|，|，|，|1 1 1 1
3|西班牙的書，|。|。|，|，|1 1 1 1

 offplan 7，《1 · 88，， · 這《，，

 swap 7，，， · 。1，， · 。。，，

 flip 7，，， · 。1，， · 。。，，

 cut 7，，， · 。，，， · ，，，，

### D8902 7《，，這他，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|7|《|，|，|1 1 1 1
2|寫了一本關於|這|他|，|，|1 1 1 1
3|西班牙的書，|的|，|，|，|1 1 1 1

 offplan 7《，， · 這他1， · 1，11

 swap 7《，， · 這他，， · 的，，，

 flip 7《，， · 這他，， · 的，，，

 cut 7，，. · 這，，, · ，，,,

### E8901 3。。18，，，。，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|3|。|。|1|3 3 3 3
2|寫了一本關於|8|，|，|，|3 3 1 1
3|西班牙的書，|。|，|，|，|3 3 1 1

 offplan 3。。1 · 8，，1 · 8，1␠

 swap 3。。1 · 8，，， · 。，，，

 flip 3。。1 · 8，，， · 。，，，

 cut 3，。。 · 在的，， · 。的的，

### E8902 3《《《風「《「》「《「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|7年，他|3|《|《|《|1 1 1 1
2|寫了一本關於|風|「|《|「|3 3 1 1
3|西班牙的書，|》|「|《|「|3 1 1 1

 offplan 31.《 · 風》》》 · 。8.。

 swap 3《《《 · 風「《「 · 風「《「

 flip 3《《《 · 風「《「 · 風「《「

 cut 3..的 · 出版..。 · 。...

## 129 train-s1845 

输入 燕窩鎮，是中華人民共和國重慶市合川區下 

原生 辖的鎮，位于重慶市西南部，合 

原文 轄的一個鎮，位於合川區西北部

### A8901 辖鎮，鄉級為，位于中國區的於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|鎮|，|鄉|2 4 4 3
2|位于重慶市|級|為|，|位于|3 4 1 1
3|西南部，合|中國|區|的|於|3 3 1 1

 offplan 辖鎮，縣 · 級為名位于 · 。。，合

 swap 辖鎮，區 · 級為，縣 · 政府為，級

 cut 辖的␠的 · 鎮␠�，鎮 · 名為為是

### A8902 辖鎮鎮一個以，，位於在在，在 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|鎮|鎮|一個|2 2 2 2
2|位于重慶市|以|，|，|位於|2 2 2 2
3|西南部，合|在|在|，|在|2 2 2 2

 offplan 辖鄉一個個 · 鎮。，一個 · 鎮為，，

 swap 辖鄉一個一個 · 的鎮，位於 · 中區中中

 cut 辖鄉的區 · ，，，� · �：，�

### B8901 辖的鎮鄉，的縣鎮，，縣鎮 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|的|鎮|鄉|1 1 1 1
2|位于重慶市|，|的|縣|鎮|3 1 1 1
3|西南部，合|，|，|縣|鎮|3 1 1 1

 offplan 辖鎮鎮鎮 · ，，區鎮 · ，鄉鎮鎮

 swap 辖的鎮鄉 · ，的縣鎮 · ，，縣鎮

 flip 辖的鎮鄉 · ，的縣鎮 · ，，縣鎮

 cut 辖的縣山 · 鎮鎮山山 · ，的山山

### B8902 辖，，一個小，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|，|，|一個|2 1 1 1
2|位于重慶市|小|，|，|，|2 1 1 1
3|西南部，合|，|，|，|，|2 1 1 1

 offplan 辖的一個一個 · 鎮鎮鎮鎮 · 鎮該，為

 swap 辖，，一個 · 小，，， · ，，，，

 flip 辖，，一個 · 小，，， · ，，，，

 cut 辖，，， · ，，，， · ，，，，

### C8901 辖鎮鎮鎮，鎮，鎮，，，鎮 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|鎮|鎮|鎮|2 2 2 2
2|位于重慶市|，|鎮|，|鎮|2 2 2 2
3|西南部，合|，|，|，|鎮|2 2 2 2

 offplan 辖鎮鎮鎮 · ，鄉，鎮 · ，，，鎮

 swap 辖鎮鎮鎮 · ，鎮，鎮 · ，，，鎮

 flip 辖鎮鎮鎮 · ，鎮，鎮 · ，，，鎮

 cut 辖鎮，鎮 · 名，，， · ，，，，

### C8902 辖一個一個一個的鎮。鎮名位于，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|一個|一個|一個|1 1 1 1
2|位于重慶市|的|鎮|。|鎮|1 1 1 1
3|西南部，合|名|位于|，|，|1 1 1 1

 offplan 辖鎮鎮之一 · ，鎮，， · 是為，，

 swap 辖鎮一一個 · ，鎮，， · 是為，，

 flip 辖一個一個一個 · 的鎮，鎮 · 名位于，，

 cut 辖一個一個鎮 · ，，，， · ，為，，

### D8901 辖，鄉，鎮，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|，|鄉|，|1 1 1 1
2|位于重慶市|鎮|，|，|，|1 1 1 1
3|西南部，合|，|，|，|，|1 1 1 1

 offplan 辖鎮鎮一個 · 以，，， · ，鄉，，

 swap 辖，鄉， · 鎮，，， · ，，，，

 flip 辖，鄉， · 鎮，，， · ，，，，

 cut 辖，，， · 位于，，， · ，，，，

### D8902 辖鎮，，位于鎮，，東東，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|鎮|，|，|3 1 1 1
2|位于重慶市|位于|鎮|，|，|1 1 1 1
3|西南部，合|東|東|，|，|1 1 1 1

 offplan 辖鎮鎮一個 · 以鎮，， · 以為，，

 swap 辖鎮，， · 位于鎮，， · 東東，，

 flip 辖鎮，， · 位于鎮，， · 東東，，

 cut 辖縣，， · 位于縣，， · 距縣，，

### E8901 辖，的鄉。，。。。，，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|，|的|鄉|3 3 3 3
2|位于重慶市|。|，|。|。|3 3 3 3
3|西南部，合|。|，|，|。|3 3 3 3

 offplan 辖鎮鎮鎮 · ，，合， · ，，合鎮

 swap 辖，的鄉 · 。，。。 · 。，，。

 flip 辖，的鄉 · 。，。。 · 。，，。

 cut 辖的的區 · ，，，， · ，，，，

### E8902 辖鎮一個一個鎮鎮地縣，一個地縣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|辖的鎮，|辖|鎮|一個|一個|3 3 1 1
2|位于重慶市|鎮|鎮|地|縣|3 1 1 3
3|西南部，合|，|一個|地|縣|3 1 1 3

 offplan 辖鎮市一個 · 鎮鎮地鎮 · 。鎮地鎮

 swap 辖鎮一個一個 · 鎮鎮地縣 · 鎮一個地縣

 flip 辖鎮一個一個 · 鎮鎮地縣 · ，一個地縣

 cut 辖鄉省縣 · 鎮鄉e縣 · 鎮鄉省縣

## 130 train-s3234 

输入 研究星際空間和恆星形成區、發現恆星的自轉、建立輻射速度的恆星 

原生 模型、研究恆星的演化等。研究� 

原文 目錄、研究恆星和太陽的化

### A8901 模型，，模型的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|，|，|模型|3 4 4 3
2|�星的演化|的|，|，|，|4 4 4 3
3|等。研究�|，|，|，|，|4 4 4 4

 offplan 模型等，和 · 研究研究，的 · 理論，，，

 swap 模型，，模型 · 的，，， · ，，，，

 cut 模型等、的 · 是␠␠the的 · 反類↵↵↵↵

### A8902 模型模型模型自�22自星數�的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|模型|模型|自|2 2 2 2
2|�星的演化|�|2|2|自|2 3 2 2
3|等。研究�|星|數|�|的|2 2 2 2

 offplan 模型模型模型模型 · 模型␠��0 · 星�星模型

 swap 模型模型模型自 · 轉的2自 · 動模型的的

 cut 模型模型,星 · 際的,星 · 際的,.

### B8901 模型的�恆的，恆的，� 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|的|�|�|3 1 3 1
2|�星的演化|�|的|，|�|3 1 1 1
3|等。研究�|�|的|，|�|3 1 1 1

 offplan 模型，模型數 · 量以，數 · 量。，數

 swap 模型的�� · �的，� · �的，�

 flip 模型的�� · �的，� · �的，�

 cut 模型的o星 · ，的o星 · ，到o星

### B8902 模型，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|，|，|，|2 1 1 1
2|�星的演化|，|，|，|，|2 1 1 1
3|等。研究�|，|，|，|，|2 1 1 1

 offplan 模型模型模型等 · 。。↵↵等 · 級等等等

 swap 模型，，， · ，，，， · ，，，，

 flip 模型，，， · ，，，， · ，，，，

 cut 模型,，, · ,,,, · ,,,,

### C8901 模型，，20，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|，|，|2|2 2 2 2
2|�星的演化|0|，|，|，|2 2 2 2
3|等。研究�|，|，|，|，|2 2 2 2

 offplan 模型，，2 · 0，2， · 2，，並

 swap 模型，，2 · 0，，， · ，，，，

 flip 模型，，2 · 0，，， · ，，，，

 cut 模型等,, · ,,,↵↵ · ␠,,↵↵

### C8902 模型模型，、研究研究、，研究出，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|模型|，|、|1 1 1 1
2|�星的演化|研究|研究|、|，|1 1 1 1
3|等。研究�|研究|出|，|，|1 1 1 1

 offplan 模型模型，模型 · 包括得，的 · 、的，，

 swap 模型模型，， · 並是，， · ，，，，

 flip 模型模型，、 · 研究研究、， · 研究出，，

 cut 模型克、、 · 研究克星的 · 演化、、、

### D8901 模型，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|，|，|，|1 1 1 1
2|�星的演化|，|，|，|，|1 1 1 1
3|等。研究�|，|，|，|，|1 1 1 1

 offplan 模型模型模型和 · 研究研究，並 · 在將，以

 swap 模型，，， · ，，，， · ，，，，

 flip 模型，，， · ，，，， · ，，，，

 cut 模型，，， · ，，，, · ，，，,

### D8902 模型，、，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|，|、|，|1 1 1 1
2|�星的演化|，|，|，|，|1 1 1 1
3|等。研究�|，|，|，|，|1 1 1 1

 offplan 模型模型，模型 · 的，，， · ，，，，

 swap 模型，、， · ，，，， · ，，，，

 flip 模型，、， · ，，，， · ，，，，

 cut 模型，，, · ，，,, · ，，,,

### E8901 模型和，並研究研究，，並，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|和|，|並|3 3 3 3
2|�星的演化|研究|研究|，|，|4 3 3 3
3|等。研究�|並|，|的|，|3 3 1 3

 offplan 模型模型模型模型 · 模型的，， · 並，，，

 swap 模型和，並 · 研究研究，， · 並，的，

 flip 模型和，並 · 研究研究，， · 並，，，

 cut 模型，、和 · 研究的的和 · 光，的和

### E8902 模型動.星際的.星際動.模型 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|模型、研究�|模型|動|.|星|3 1 1 3
2|�星的演化|際|的|.|星|3 1 1 1
3|等。研究�|際|動|.|模型|1 1 1 1

 offplan 模型模型的模型 · ↵↵星↵↵的 · 星↵↵↵↵↵↵

 swap 模型動.星 · 際的.星 · 際動.模型

 flip 模型動.星 · 際的.星 · 際動.模型

 cut 模型o.法 · 、o.法 · 、o.法

## 131 train-s1749 

输入 總體上我的觀點是，吃飯也好、飲食也好、 

原生 運動也好，都應該是健康的生活方式，而不是過 

原文 穿戴也好，各有所愛，百花齊放，都是

### A8901 飲，，飲食，，，飲都，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|，|，|飲|4 4 4 4
2|應該是健康的生活|食|，|，|，|4 4 4 4
3|方式，而不是過|飲|都|，|，|4 4 4 4

 offplan 運動，，， · ，都，， · ，，，，

 swap 運動，，， · ，都，， · ，，，，

 cut 運動飲也也好 · ，，，， · ，，，，

### A8902 飲␠�，就應該，飲飲有，，飲 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|␠�|，|就|2 2 2 2
2|應該是健康的生活|應該|，|飲|飲|2 2 2 2
3|方式，而不是過|有|，|，|飲|2 2 2 2

 offplan 飲␠�飲好 · 、，，飲 · 飲好飲好

 swap 飲␠�，就 · 應該，飲飲 · 飲，，飲

 cut 飲也,人 · 都是的,人 · 都是是,人

### B8901 飲的飲飲、的，飲的的飲飲 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|的|飲|飲|3 1 1 1
2|應該是健康的生活|、|的|，|飲|3 3 1 1
3|方式，而不是過|的|的|飲|飲|3 2 1 1

 offplan 飲飲飲飲 · ，的，飲 · 食的，飲

 swap 飲的飲飲 · 、的，飲 · 的的飲飲

 flip 飲的飲飲 · 、的，飲 · 的的飲飲

 cut 飲子o␠well · 也好oo · ，好oo

### B8902 飲，，，都，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|，|，|，|2 1 1 1
2|應該是健康的生活|都|，|，|，|2 1 1 1
3|方式，而不是過|，|，|，|，|2 1 1 1

 offplan 運動飲飲飲 · 也好、飲這 · 飲飲飲飲

 swap 飲，，， · 都，，， · ，，，，

 flip 飲，，， · 都，，， · ，，，，

 cut 工作，，， · ，，，， · ，，，，

### C8901 運動，，飲食，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|運動|，|，|飲|2 2 2 2
2|應該是健康的生活|食|，|，|，|2 2 2 2
3|方式，而不是過|，|，|，|，|2 2 2 2

 offplan 運動，也好也 · ，，，， · ，，，，

 swap 運動，，， · 都，，， · ，，，，

 flip 運動，，飲 · 食，，， · ，，，，

 cut 運動，，也好 · 都是，，， · ，，，，

### C8902 飲，，健康是是，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|，|，|健康|3 1 1 1
2|應該是健康的生活|是|是|，|，|1 1 1 1
3|方式，而不是過|，|，|，|，|1 1 1 1

 offplan 飲，，健康 · 也都，， · ，飲，，

 swap 飲，，健康 · 是是，， · ，，，，

 flip 飲，，健康 · 是是，， · ，，，，

 cut 運動會好的 · ，子，， · ，子，，

### D8901 飲，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|，|，|，|1 1 1 1
2|應該是健康的生活|，|，|，|，|1 1 1 1
3|方式，而不是過|，|，|，|，|1 1 1 1

 offplan 運動，也也 · 是一影響，， · ，，，，

 swap 飲，，， · ，，，， · ，，，，

 flip 飲，，， · ，，，， · ，，，，

 cut 飲，，， · ，，，, · ，，，,

### D8902 運動飲，，都是都，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|運動|飲|，|，|4 1 1 1
2|應該是健康的生活|都是|都|，|，|1 1 1 1
3|方式，而不是過|，|，|，|，|1 1 1 1

 offplan 運動飲，也 · 是飲，， · ，飲，，

 swap 運動飲，， · 都是都，， · ，，，，

 flip 運動飲，， · 都是都，， · ，，，，

 cut 運動，，好 · 比，，， · 好，，，

### E8901 飲、，，都是，，，飲，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|、|，|，|4 3 4 1
2|應該是健康的生活|都是|，|，|，|3 3 3 1
3|方式，而不是過|飲|，|，|，|3 3 3 1

 offplan 飲飲，飲 · 飲，都， · 都，，，

 swap 飲、，， · 都是，，， · 飲，，，

 flip 飲、，， · 都是，，， · 飲，，，

 cut 飲好好好 · ，，，， · ，，，，

### E8902 飲飲飲好、，飲，飲飲飲， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|運動也好，都|飲|飲|飲|好|3 3 1 3
2|應該是健康的生活|、|，|飲|，|3 3 1 3
3|方式，而不是過|飲|飲|飲|，|3 3 1 3

 offplan 飲飲飲也 · ，飲o， · 飲飲o飲

 swap 飲飲飲好 · 、，飲， · 飲飲飲飲

 flip 飲飲飲好 · 、，飲， · 飲飲飲飲

 cut 飲ee好 · ，，e好 · ，好e，

## 132 train-s2326 

输入 2月2日，中日代表在外交部迎賓館開始極端秘密的 

原生 会谈，中日双方在会谈中就钓鱼岛及其 

原文 會談，中方代表是外交部長陸徵祥和

### A8901 会谈會，会谈會後，後者對，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|會|，|会谈|3 4 4 3
2|双方在会谈中|會|後|，|後|4 4 4 4
3|就钓鱼岛及其|者|對|，|的|3 4 4 3

 offplan 会谈會，会谈 · 中以，以 · 中方式，，

 swap 会谈會，和 · 中，，， · ，國，会谈

 cut 会谈談，， · 中談中， · 中談中，

### A8902 会谈会谈，会后中中日本代表会日本日本 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|会谈|，|会|2 1 2 1
2|双方在会谈中|后|中|中|日本|2 1 2 2
3|就钓鱼岛及其|代表|会|日本|日本|2 1 1 1

 offplan 会谈会谈会谈7 · 日，，7 · 日，，日本

 swap 会谈会谈，会 · 后中中日本 · 代表代表日日本

 cut 会谈会谈,人 · 多.,人 · 多.,.

### B8901 会谈到會会谈，中，中，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|到|會|会谈|3 3 1 3
2|双方在会谈中|，|中|，|中|3 3 1 3
3|就钓鱼岛及其|，|的|，|，|3 1 1 3

 offplan 会谈會會会谈 · ，中，， · ，，，，

 swap 会谈到會会谈 · ，中，中 · ，的，，

 flip 会谈到會会谈 · ，中，中 · ，的，，

 cut 会谈的o␠� · ，的o␠� · �的o␠�

### B8902 会谈，，，中，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|，|，|，|2 2 1 2
2|双方在会谈中|中|，|，|，|2 2 1 1
3|就钓鱼岛及其|，|，|，|，|2 2 2 1

 offplan 会谈，会谈会谈 · 中日，以 · 代表、，就

 swap 会谈，，， · 中，，， · ，，，，

 flip 会谈，，， · 中，，， · ，，，，

 cut 会谈，，， · ，，，， · ，，，，

### C8901 会谈會會會，，，後，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|會|會|會|2 2 2 2
2|双方在会谈中|，|，|，|後|2 2 2 2
3|就钓鱼岛及其|，|，|，|，|2 2 2 2

 offplan 会谈會会谈会谈 · 会，，2 · 日，，日本

 swap 会谈會會會 · ，，，後 · ，，，，

 flip 会谈會會會 · ，，，後 · ，，，，

 cut 会谈會，， · 中，，， · ，，，，

### C8902 会谈會，，中日本，，中日本，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|會|，|，|3 1 1 1
2|双方在会谈中|中|日本|，|，|1 1 1 1
3|就钓鱼岛及其|中|日本|，|，|1 1 1 1

 offplan 会谈，，会谈 · 中中了， · 中了，，

 swap 会谈“，， · 中有，， · 中有，，

 flip 会谈會，， · 中日本，， · 中日本，，

 cut 会谈克，， · 中，，， · ，，，，

### D8901 会谈會，，中日本，，中，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|會|，|，|1 1 1 1
2|双方在会谈中|中|日本|，|，|1 1 1 1
3|就钓鱼岛及其|中|，|，|，|1 1 1 1

 offplan 会谈會，会谈 · 會以，以 · 中，，，

 swap 会谈會，， · 中日本，， · 中，，，

 flip 会谈會，， · 中日本，， · 中，，，

 cut 会谈，，， · ，，，, · ，，，,

### D8902 会谈日本，，中日本，，中，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|日本|，|，|1 1 1 1
2|双方在会谈中|中|日本|，|，|1 1 1 1
3|就钓鱼岛及其|中|，|，|，|1 1 1 1

 offplan 会谈会谈，， · 中中，， · 中日本，，

 swap 会谈日本，， · 中日本，， · 中，，，

 flip 会谈日本，， · 中日本，， · 中，，，

 cut 会谈，，， · ，，，， · ，，，，

### E8901 会谈，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|，|，|，|3 3 3 3
2|双方在会谈中|，|，|，|，|3 3 3 3
3|就钓鱼岛及其|，|，|，|，|3 3 3 3

 offplan 会谈會會會 · ，日本，， · 中，，，

 swap 会谈，，， · ，，，， · ，，，，

 flip 会谈，，， · ，，，， · ，，，，

 cut 会谈，，， · ，的，， · ，的，，

### E8902 会谈，会谈会谈中中中中日了中中 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|会谈，中日|会谈|，|会谈|会谈|3 1 1 1
2|双方在会谈中|中|中|中|中|1 1 1 1
3|就钓鱼岛及其|日|了|中|中|1 1 1 1

 offplan 会谈，会谈会谈 · 中中，， · 中代表e，

 swap 会谈，会谈会谈 · 中中中中 · 日了中中

 flip 会谈，会谈会谈 · 中中中中 · 日了中中

 cut 会谈␠，， · 中，，中 · 日，，，

## 133 train-s2484 

输入 蔣經國總統時代，於臺北市當選立法委員，後出任中華民國第一任環保署長； 

原生 在任期間，積極推動環保政策，並積極 

原文 李登輝總統時代，擔任交通部長（

### A8901 曾任任，，為署，，擔環，及 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|曾任|任|，|，|3 4 4 3
2|積極推動環保|為|署|，|，|3 4 3 3
3|政策，並積極|擔|環|，|及|3 3 4 3

 offplan 曾任1，2 · 0總，及 · 環總，環

 swap 曾任任，， · 為署，， · 擔環，職

 cut 曾任任：， · 曾任任，， · 曾任任，，

### A8902 在22曾任環總環環保署，署 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|在|2|2|曾任|2 2 2 2
2|積極推動環保|環|總|環|環|2 2 2 2
3|政策，並積極|保|署|，|署|2 2 2 2

 offplan 在227 · 年後年7 · 月，後7

 swap 在22曾任 · 環總環環 · 保署署署

 cut 在，，人 · 為為環會 · 署總國i

### B8901 在到台灣環境保護的環境環境署署環境環境 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|在|到|台灣|環境|3 3 3 3
2|積極推動環保|保護|的|環境|環境|3 3 3 3
3|政策，並積極|署|署|環境|環境|3 3 3 3

 offplan 在22於 · 22台總統 · ，會任政府

 swap 在到台灣環境 · 保護的環境環境 · 署署環境環境

 flip 在到台灣環境 · 保護的環境環境 · 署署環境環境

 cut 在到o總 · 經的o國 · ，政o國

### B8902 1，，為環，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|1|，|，|為|2 1 1 1
2|積極推動環保|環|，|，|，|2 1 1 1
3|政策，並積極|，|，|，|，|2 1 1 1

 offplan 122， · 2後，， · 任環2擔

 swap 1，，為 · 環，，， · ，，，，

 flip 1，，為 · 環，，， · ，，，，

 cut 1，，， · 1，，， · ，，，，

### C8901 曾任，2後任，，國務，，國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|曾任|，|2|後|2 2 2 2
2|積極推動環保|任|，|，|國|2 2 2 2
3|政策，並積極|務|，|，|國|2 2 2 2

 offplan 曾任，22 · 年會，署 · 長長，署

 swap 曾任，，後 · 任，，擔 · 務，，國

 flip 曾任後2後 · 任，，擔 · 務，，國

 cut 1後，後 · 任，，， · ，，，，

### C8902 在，，，，總，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|在|，|，|，|1 1 1 1
2|積極推動環保|，|總|，|，|1 1 1 1
3|政策，並積極|，|，|，|，|1 1 1 1

 offplan 在，，， · ，總，， · ，任，，

 swap 在，，， · ，成為，， · ，成為，，

 flip 在，，， · ，，，， · ，出，，

 cut 在為，， · 於為，於 · 為，，，

### D8901 曾任，22年，2，年，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|曾任|，|2|2|1 1 1 1
2|積極推動環保|年|，|2|，|1 1 1 1
3|政策，並積極|年|，|，|，|1 1 1 1

 offplan 曾任，2␠ · 月22␠ · 日2␠␠

 swap 曾任，22 · 年，2， · 年，，，

 flip 曾任，22 · 年，2， · 年，，，

 cut 在，，, · ，，，, · ，，，,

### D8902 曾任，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|曾任|，|，|，|1 1 1 1
2|積極推動環保|，|，|，|，|1 1 1 1
3|政策，並積極|，|，|，|，|1 1 1 1

 offplan 曾任曾任，於 · 2署22 · 年後，，

 swap 曾任，，， · ，，，， · ，，，，

 flip 曾任，，， · ，，，， · ，，，，

 cut 曾任國，， · 國國，， · 國國，，

### E8901 在，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|在|，|，|，|4 3 4 3
2|積極推動環保|，|，|，|，|4 4 4 4
3|政策，並積極|，|，|，|，|4 3 4 4

 offplan 在，，， · ，署署， · ，環，，

 swap 在，，， · ，，，， · ，，，，

 flip 在，，， · ，，，， · ，，，，

 cut 在，，， · ，，，， · ，，，，

### E8902 在後國任內長國任內期間國任 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|在任期間，|在|後|國|任|3 1 1 3
2|積極推動環保|內|長|國|任|3 1 1 3
3|政策，並積極|內|期間|國|任|3 1 1 3

 offplan 在於2， · 2後2任 · 環總國環

 swap 在後國任 · 內長國任 · 內長國環

 flip 在後國任 · 內長國任 · 內長國環

 cut 在國e國 · 民總國任 · 內長省國

## 134 train-s30 

输入 紀念碑四周建成佔地面積1126 

原生 平方米的紀念碑亭，碑亭內設有 

原文 5平方米的三元里抗英紀念公園。

### A8901 平方米平方，平方分，，的碑碑，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|平方|，|平方|3 4 1 4
2|碑亭，碑|分|，|，|的|4 4 4 4
3|亭內設有|碑|碑|，|的|4 4 4 4

 offplan 平方米0，平方 · 公公，， · 高碑，，

 swap 平方米平方，平方 · 分，，的 · 碑碑，，

 cut 平方米米,平方 · 厘米高,, · 平方米␠�␠的

### A8902 平方米平方米112，的碑高數1碑 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|平方米|1|1|2 2 2 2
2|碑亭，碑|2|，|的|碑|2 2 2 2
3|亭內設有|高|數|1|碑|2 2 2 2

 offplan 平方米平方米平方米7 · 80的7 · 座217

 swap 平方米平方米11 · 的01碑 · ，建築，碑

 cut 平方米的1的 · 公園␠�,碑 · 的碑碑碑

### B8901 .2平方米2平方米212.2碑碑 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|.|2|平方米|2|3 3 1 1
2|碑亭，碑|平方米|2|1|2|1 3 1 1
3|亭內設有|.|2|碑|碑|3 1 1 1

 offplan 平方米0平方米平方米 · 的的碑碑 · ，，碑碑

 swap .2平方米2 · 平方米2平方米2 · .23碑

 flip .2平方米2 · 平方米212 · .2碑碑

 cut .方ms · 的的os · ,的os

### B8902 平方米1，為中，，為中，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|1|，|為|2 2 2 2
2|碑亭，碑|中|，|，|為|2 1 1 1
3|亭內設有|中|，|，|為|2 2 1 2

 offplan 平方米0平方米為 · 大11為 · 大碑1為

 swap 平方米1，為 · 中，，為 · 中，，為

 flip 平方米1，為 · 中，，為 · 中，，為

 cut 平方米,,, · ,,,, · 。↵↵,,,

### C8901 平方米平方米02的，220，22 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|平方米|0|2|2 2 2 2
2|碑亭，碑|的|，|2|2|2 2 2 2
3|亭內設有|0|，|2|2|2 2 2 2

 offplan 平方米平方米平方米， · 碑碑2碑 · 碑碑2碑

 swap 平方米平方米02 · 的，22 · 0，2建築

 flip 平方米平方米02 · 的，22 · 0，22

 cut 平方米，,, · ,，，， · ，，，，

### C8902 平方米0，,為為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|0|，|,|1 1 1 1
2|碑亭，碑|為|為|，|，|1 1 1 1
3|亭內設有|，|，|，|，|1 1 1 1

 offplan 平方米0的, · 碑,,, · ,,,,

 swap 平方米0，, · 為有，， · 的，，，

 flip 平方米0，, · 為為，， · ，，，，

 cut 平方米米的, · 碑格,, · 是,,,

### D8901 平方米平方米22的的，202，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|平方米|2|2|1 1 1 1
2|碑亭，碑|的|的|，|2|1 1 1 1
3|亭內設有|0|2|，|2|1 1 1 1

 offplan 平方米平方米22 · 的的22 · 的碑碑碑

 swap 平方米平方米22 · 的的，2 · 02，2

 flip 平方米平方米22 · 的的，2 · 02，2

 cut 平方米，，, · ，，，, · ，，,,

### D8902 平方米平方米1,碑碑,,為，,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|平方米|平方米|1|,|1 1 1 1
2|碑亭，碑|碑|碑|,|,|1 1 1 1
3|亭內設有|為|，|,|,|1 1 1 1

 offplan 平方米平方米11 · 的的，, · 為碑,,

 swap 平方米平方米1, · 碑碑,, · 碑，,,

 flip 平方米平方米1, · 碑碑,, · 為，,,

 cut 平方米的1, · 0地,, · 為地,,

### E8901 01的，為，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|0|1|的|，|3 3 3 3
2|碑亭，碑|為|，|，|，|3 3 3 3
3|亭內設有|，|，|，|，|3 3 3 3

 offplan 00的， · 用，，碑 · ，字表示表示

 swap 01的， · 為，，， · ，，，，

 flip 01的， · 為，，， · ，，，，

 cut 0,的, · 2,,, · 3,,,

### E8902 .平方米1面积,碑1碑高碑1碑 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|平方米的紀念|.|平方米|1|面积|3 1 1 1
2|碑亭，碑|,|碑|1|碑|3 3 1 1
3|亭內設有|高|碑|1|碑|3 1 1 1

 offplan .平方米1平方米 · 的積↵面积 · ，為↵積

 swap .平方米1面积 · ,碑1碑 · 高碑1碑

 flip .平方米1面积 · 的碑1碑 · 高碑1碑

 cut .平方米,面积 · 比地.面积 · 大地e面积

## 135 train-s1327 

输入 在溫帶和極北等氣候區中，植物通常會在冬天時 

原生 進行哪種活動？↵A.␠落葉↵ 

原文 落下葉子；而許多的熱帶植物則會

### A8901 進行種，，而在，，，會，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|種|，|，|4 4 4 4
2|？↵A.␠�|而|在|，|，|4 4 4 4
3|��葉↵|，|會|，|，|4 4 4 4

 offplan 進行開始，在 · 夏季時時時 · 進行進行。在

 swap 進行種，， · 而在，， · ，開始，，

 cut 進行␠�，， · 以␠�，， · ，，，，

### A8902 進行，植物植物的在，在冬天時時冬季 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|，|植物|植物|2 2 2 2
2|？↵A.␠�|的|在|，|在|2 2 2 2
3|��葉↵|冬天|時|時|冬季|2 2 2 2

 offplan 進行植物↵植物 · 在成長在的 · 季時溫時

 swap 進行植物，植物 · 在在在在 · 冬天時時冬季

 cut 進行↵,的 · 活動↵,的 · 過程，,地

### B8901 進行到葉植物的到，葉子的葉葉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|到|葉|植物|3 1 1 1
2|？↵A.␠�|的|到|，|葉|3 3 1 1
3|��葉↵|子|的|葉|葉|3 3 1 1

 offplan 進行，以， · 以的，， · ，，，，

 swap 進行到葉植物 · 的到，葉 · 子的葉葉

 flip 進行到植物植物 · 的到，葉 · 子的葉葉

 cut 進行到os · ，的o的 · o的o的

### B8902 進行，，為此，，為植物，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|，|，|為|2 1 1 1
2|？↵A.␠�|此|，|，|為|2 1 1 1
3|��葉↵|植物|，|，|，|2 1 1 1

 offplan 進行結進行進行 · ，下列，以 · 植物為為為

 swap 進行，，為 · 此，，為 · 植物，，，

 flip 進行，，為 · 此，，為 · 植物，，，

 cut 進行，，， · ，，，， · ，，，，

### C8901 進行，，地表，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|，|，|地|2 2 2 2
2|？↵A.␠�|表|，|，|，|2 2 2 2
3|��葉↵|，|，|，|，|2 2 2 2

 offplan 進行，，進行 · 冬季冬季的種 · 子，，活動

 swap 進行，，地 · 表，，， · ，，，，

 flip 進行，，地 · 表，，， · ，，，，

 cut 進行，，， · ，，，， · ，，，，

### C8902 進行進行，，以會，，以進行，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|進行|，|，|1 1 1 1
2|？↵A.␠�|以|會|，|，|1 1 1 1
3|��葉↵|以|進行|，|，|1 1 1 1

 offplan 進行進行，， · 在法，， · ，，，，

 swap 進行進行，， · 這會，， · 以進行，，

 flip 進行進行，， · 以會，， · 以進行，，

 cut 進行會，， · 以會，， · ，會，，

### D8901 進行，，，，種，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|，|，|，|1 1 1 1
2|？↵A.␠�|，|種|，|，|1 1 1 1
3|��葉↵|，|，|，|，|1 1 1 1

 offplan 進行進行而並 · ，，，以 · 保持來來，

 swap 進行，，， · ，種，， · ，，，，

 flip 進行，，， · ，種，， · ，，，，

 cut 進行，，， · ，，，， · ，，，，

### D8902 進行進行，，這，，，。，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|進行|，|，|1 1 1 1
2|？↵A.␠�|這|，|，|，|1 1 1 1
3|��葉↵|。|，|，|，|1 1 1 1

 offplan 進行進行，， · 以在在在 · 冬天這，時

 swap 進行進行，， · 這，，， · 。，，，

 flip 進行進行，， · 這，，， · 。，，，

 cut 進行，，， · ，，，， · ，，，，

### E8901 進行，，植物在，的的過程，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|，|，|植物|4 4 4 4
2|？↵A.␠�|在|，|的|的|4 3 4 4
3|��葉↵|過程|，|，|，|4 4 4 4

 offplan 進行化，， · 在葉在以 · 進行，，冬季

 swap 進行，，植物 · 在，，的 · 過程，，，

 flip 進行，，植物 · 在，的的 · 過程，，，

 cut 進行，，， · ，，，， · ，，，，

### E8902 進行植物在葉的葉葉葉葉葉葉葉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|進行哪種活動|進行|植物|在|葉|3 3 1 3
2|？↵A.␠�|的|葉|葉|葉|1 1 1 1
3|��葉↵|葉|葉|葉|葉|1 1 1 1

 offplan 進行形成o葉 · 的過程o過程 · 。在o。

 swap 進行植物在葉 · 的葉葉葉 · 葉葉葉葉

 flip 進行植物在葉 · 的葉葉葉 · 葉葉葉葉

 cut 進行植物e溫 · 度。e。 · 在，e溫

## 136 train-s3354 

输入 9月1日，北方集團軍的第3軍團自東普魯士南下，前往比得哥什切斷波蘭走廊與第4軍團 

原生 的交戰。在這場戰鬥中，北方 

原文 會師，直至9月4日，德軍即

### A8901 的會，的任務，，，，於，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|會|，|的|3 4 4 4
2|在這場戰|任務|，|，|，|4 4 4 4
3|鬥中，北方|，|於|，|，|4 4 4 4

 offplan 的會，的 · 戰戰，進行 · 了的，的

 swap 的會的的 · 戰戰，。 · 並以，，

 cut 的戰，的 · 確戰，， · ，戰，的

### A8902 的，，2軍，，2軍，，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|，|，|2|2 2 2 2
2|在這場戰|軍|，|，|2|2 2 2 2
3|鬥中，北方|軍|，|，|2|2 2 2 2

 offplan 的，47 · 軍對，7 · 日，17

 swap 的，，2 · 軍，，2 · 軍，，2

 cut 的的的軍 · 事軍，軍 · 事，，軍

### B8901 的的相的交2戰的，的，與 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|的|相|的|3 3 1 1
2|在這場戰|交|2|戰|的|3 3 1 1
3|鬥中，北方|，|的|，|與|3 3 1 1

 offplan 的對相聯 · 。戰，， · ，，軍，

 swap 的的相的 · 交2戰的 · ，的，與

 flip 的的相的 · 交2戰的 · 。的，與

 cut 的到o的 · 交到o將 · ，的oo

### B8902 的，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|，|，|，|2 1 1 1
2|在這場戰|，|，|，|，|2 1 1 1
3|鬥中，北方|，|，|，|，|2 1 1 1

 offplan 的連合在 · 比布1比 · 克地，（

 swap 的，，， · ，，，， · ，，，，

 flip 的，，， · ，，，， · ，，，，

 cut 的，，， · ，，，軍 · 團，，軍

### C8901 的連，連接，，後方，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|連|，|連|2 2 2 2
2|在這場戰|接|，|，|後|2 2 2 2
3|鬥中，北方|方|，|，|後|2 2 2 2

 offplan 的連，協 · 同，，協 · 盟軍，盟

 swap 的連，連 · 接，，後 · 方，，後

 flip 的連，連 · 接，，後 · 方，，後

 cut 的，，， · ，，，， · ，，，，

### C8902 會會，，並軍，，並，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|會|會|，|，|3 1 1 1
2|在這場戰|並|軍|，|，|1 1 1 1
3|鬥中，北方|並|，|，|，|1 1 1 1

 offplan 會並，的 · 確軍軍， · 並是軍，

 swap 的進，， · 並軍，， · ，，，，

 flip 會會，， · 並，，， · ，，，，

 cut 的結在的 · 路斯，， · 並為，，

### D8901 的連，，並在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|連|，|，|1 1 1 1
2|在這場戰|並|在|，|，|1 1 1 1
3|鬥中，北方|，|，|，|，|1 1 1 1

 offplan 的，，並 · 在在，， · 與，，，

 swap 的連，， · 並在，， · ，，，，

 flip 的連，， · 並在，， · ，，，，

 cut 的，，， · ，，，， · ，，，,

### D8902 的連，，並後，，並，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|連|，|，|1 1 1 1
2|在這場戰|並|後|，|，|1 1 1 1
3|鬥中，北方|並|，|，|，|1 1 1 1

 offplan 的連，， · 並將，， · 並，，，

 swap 的連，， · 並後，， · 並，，，

 flip 的連，， · 並後，， · 並，，，

 cut 的軍，的 · 戰，，的 · 的，，，

### E8901 的，的，並，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|，|的|，|3 4 4 3
2|在這場戰|並|，|，|，|4 4 4 4
3|鬥中，北方|，|，|，|，|4 4 4 4

 offplan 的接的， · 並並，， · 在軍，，

 swap 的，的， · 並，，， · ，，，，

 flip 的，的， · 並，，， · ，，，，

 cut 的，的的 · 的，的。 · 的，的。

### E8902 的連2路軍路路路軍連路路 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的交戰。|的|連|2|路|3 3 1 1
2|在這場戰|軍|路|路|路|3 3 1 1
3|鬥中，北方|軍|連|路|路|3 1 1 3

 offplan 的連2聯 · 合，2， · 2軍軍與

 swap 的連2路 · 軍路路路 · 軍連路路

 flip 的連2路 · 軍路路路 · 軍連路路

 cut 的路e軍 · 團，軍軍 · 團軍軍軍

## 137 train-s1540 

输入 《河流》是蔡明亮的第三部電影，於1997年上映，同時也入圍第 

原生 51屆金球獎最佳電影。影片由李 

原文 47屆柏林影展正式競賽片，並

### A8901 7獎，198，，11，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|7|獎|，|1|3 4 4 4
2|球獎最佳電影|9|8|，|，|4 4 4 4
3|。影片由李|1|1|，|，|4 4 4 4

 offplan 7獎，的 · 「為，， · 並，，，

 swap 5獎，2 · 01，， · 21，，

 cut 7␠電影電影 · 獎優。， · 影片␠␠，

### A8902 5獎11項，，最佳導，電影最佳 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|獎|1|1|2 2 2 2
2|球獎最佳電影|項|，|，|最佳|2 2 2 2
3|。影片由李|導|，|電影|最佳|2 2 2 2

 offplan 5獎11 · 項，獎9 · 項，19

 swap 5獎21 · 項，，最佳 · 影片，最佳最佳

 cut 5em獎人 · 氣影人人 · 獎，，人

### B8901 52電影最佳導金，最佳導，電影最佳 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|2|電影|最佳|3 3 3 3
2|球獎最佳電影|導|金|，|最佳|3 3 1 3
3|。影片由李|導|，|電影|最佳|3 3 3 3

 offplan 51獎最佳 · 導片獎最佳 · 導《獎最佳

 swap 52電影最佳 · 導金，最佳 · 導，電影獎

 flip 52電影最佳 · 導金，最佳 · 導，電影獎

 cut 5的is · ma的i的 · m的oy

### B8902 51，，第，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|1|，|，|2 1 1 1
2|球獎最佳電影|第|，|，|，|2 1 1 1
3|。影片由李|，|，|，|，|2 1 1 1

 offplan 511（ · 21）） · 屆，電影《

 swap 51，， · 第，，， · ，，，，

 flip 51，， · 第，，， · ，，，，

 cut 5,，， · ，,，， · ，,，，

### C8901 52最佳最佳影片最佳金並獎，，最佳 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|2|最佳|最佳|3 2 2 2
2|球獎最佳電影|影片|最佳|金|並|2 2 2 2
3|。影片由李|獎|，|，|最佳|2 2 2 2

 offplan 51最佳獎 · ，，，最佳 · 獎獎，，

 swap 52最佳最佳 · 影片最佳，並 · 獲得後，最佳

 flip 52最佳最佳 · 影片最佳金並 · 獎，，最佳

 cut 5金，最佳 · 導，，， · ，，，，

### C8902 58，，第在，，第，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|8|，|，|1 1 1 1
2|球獎最佳電影|第|在|，|，|3 1 1 1
3|。影片由李|第|，|，|，|1 1 1 1

 offplan 51，� · �1，， · 是為，，

 swap 71，， · 是1，， · ，，，，

 flip 51，， · 第在，， · 第是，，

 cut 5爾1獎 · 金克，， · 並為，，

### D8901 5電影金20，，20，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|電影|金|2|1 1 1 1
2|球獎最佳電影|0|，|，|2|1 1 1 1
3|。影片由李|0|，|，|，|1 1 1 1

 offplan 5屆獎金 · 獎金，最佳 · 導，，，

 swap 5電影金2 · 0，，2 · 0，，2

 flip 5電影金2 · 0，，2 · 0，，，

 cut 5屆，， · 是，，, · ，，,,

### D8902 79，，第，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|7|9|，|，|1 1 1 1
2|球獎最佳電影|第|，|，|，|1 1 1 1
3|。影片由李|，|，|，|，|1 1 1 1

 offplan 75，獎 · 最佳最佳1， · 並，，，

 swap 79，， · 第，，， · ，，，，

 flip 79，， · 第，，， · ，，，，

 cut 7獎，， · 並，，， · ，，,,

### E8901 52，，在，的的，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|2|，|，|3 3 3 3
2|球獎最佳電影|在|，|的|的|3 3 3 3
3|。影片由李|，|，|，|，|3 3 3 3

 offplan 5獎獎， · 並影片獎獎 · 。。，，

 swap 52，， · 在，的的 · ，，，，

 flip 52，， · 在，的的 · ，，，，

 cut 511。 · 在，，。 · 。,的,

### E8902 55《最佳影片電影《《金《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|51屆金|5|5|《|最佳|3 1 1 1
2|球獎最佳電影|影片|電影|《|《|3 1 1 1
3|。影片由李|金|《|《|《|3 1 1 1

 offplan 55。最佳 · 電影該，， · 最佳。《最佳

 swap 55《最佳 · 影片電影《《 · 金《《《

 flip 55《最佳 · 影片電影《《 · 金《《《

 cut 5最佳A金 · 。最佳，， · 。，，，

## 138 train-s3804 

输入 在法蘭西皇帝前往東線入侵俄羅斯之前，梅特涅陪同 

原生 他前往了莫斯科。梅特涅在莫斯科的停留 

原文 奧地利皇帝在德累斯頓見了拿

### A8901 他前往，在俄時中上等時，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|前往|，|在|4 4 4 4
2|。梅特涅|俄|時|中|上|4 4 4 4
3|在莫斯科的停留|等|時|，|的|4 4 4 4

 offplan 他前往，的 · 確是，在 · 法時中他

 swap 他前往，的 · 確，，， · ，，，，

 cut 他行，的 · 目的是␠�,的 · ,␠,↵↵

### A8902 他，，他說在現在他已經的，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|，|，|他|2 2 2 2
2|。梅特涅|說|在|現在|他|2 2 2 2
3|在莫斯科的停留|已經|的|，|他|2 2 2 2

 offplan 他，在他 · 前往的oga上 · ，，，位

 swap 他，，他 · 說，，他 · 說的，他

 cut 他在,軍 · 事.,軍 · 事的東軍

### B8901 他到到將的的處將軍到到將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|到|到|將|3 3 1 3
2|。梅特涅|的|的|處|將|3 3 1 1
3|在莫斯科的停留|軍|到|到|將|3 1 1 1

 offplan 他的君皇帝 · ，到在在 · 的的處的

 swap 他到到將 · 的的處將 · 軍到到將

 flip 他到到將 · 的的處將 · 軍到到將

 cut 他的o將 · 軍到oo · ，到oo

### B8902 他，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|，|，|，|1 1 1 1
2|。梅特涅|，|，|，|，|2 1 1 1
3|在莫斯科的停留|，|，|，|，|2 1 1 1

 offplan 他皇帝皇帝在 · 莫斯科上巴黎巴黎 · 的行，而

 swap 他，，， · ，，，， · ，，，，

 flip 他，，， · ，，，， · ，，，，

 cut 他，，， · ，，，， · ，，，，

### C8901 他，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|，|，|，|2 2 2 2
2|。梅特涅|，|，|，|，|2 2 2 2
3|在莫斯科的停留|，|，|，|，|2 2 2 2

 offplan 他政府，皇帝 · 和政府和和 · 法的，政府

 swap 他，，， · ，，，， · ，，，，

 flip 他，，， · ，，，， · ，，，，

 cut 他，，， · ，，，， · ，，，，

### C8902 他在，前往俄俄，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|在|，|前往|3 1 1 1
2|。梅特涅|俄|俄|，|，|1 1 1 1
3|在莫斯科的停留|，|，|，|，|1 1 1 1

 offplan 他他前往前往 · 東巴黎，， · 在但，，

 swap 他在，前往 · 俄俄，， · ，，，，

 flip 他在，前往 · 俄俄，， · ，，，，

 cut 他克，， · 並克，， · ，，，，

### D8901 他國，，在俄，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|國|，|，|1 1 1 1
2|。梅特涅|在|俄|，|，|1 1 1 1
3|在莫斯科的停留|，|，|，|，|1 1 1 1

 offplan 他皇帝在在 · 俄時巴黎， · 與會並並

 swap 他國，， · 在俄，， · ，，，，

 flip 他國，， · 在俄，， · ，，，，

 cut 他，，， · ，，，, · ，，，,

### D8902 他皇帝，，並，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|皇帝|，|，|1 1 1 1
2|。梅特涅|並|，|，|，|1 1 1 1
3|在莫斯科的停留|，|，|，|，|1 1 1 1

 offplan 他皇帝皇帝， · 前往前往在， · 並前往，，

 swap 他皇帝，， · 並，，， · ，，，，

 flip 他皇帝，， · 並，，， · ，，，，

 cut 他布，. · 這，，, · ，，,,

### E8901 他了的的軍，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|了|的|的|4 4 4 4
2|。梅特涅|軍|，|，|，|4 4 4 4
3|在莫斯科的停留|，|，|，|，|4 4 4 4

 offplan 他皇帝進行， · 並軍战争谈判 · 。。。会议

 swap 他了的的 · 軍，，， · ，，，，

 flip 他了的的 · 軍，，， · ，，，，

 cut 他了的， · 是的的， · 而的的，

### E8902 他了在皇帝的行在他國了在了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他前往了莫斯科|他|了|在|皇帝|3 3 1 3
2|。梅特涅|的|行|在|他|3 3 1 1
3|在莫斯科的停留|國|了|在|了|3 1 1 1

 offplan 他前往1前往 · 。巴黎e東 · 線戰e法

 swap 他了在皇帝 · 的行在他 · 國東在他

 flip 他了在皇帝 · 的行在他 · ，俄在他

 cut 他oe的 · 軍j.o · 在了.o

## 139 train-s60 

输入 三級會議產生於君權上升之時，當時 

原生 的君主是（）。↵A.␠唐 

原文 它對君主的制約作用是有限的。

### A8901 君的的的權，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|君|的|的|的|4 4 4 4
2|（）。↵A|權|，|，|，|3 4 4 4
3|.␠唐|，|，|，|，|4 4 4 4

 offplan 君的，的 · 權，，， · ，，，，

 swap 君的的的 · 權，，權 · 力於，，

 cut 君權的的 · 權位是， · 君為，，

### A8902 的權君君主已，為其，，而 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|的|權|君|君|2 2 2 2
2|（）。↵A|主|已|，|為|2 2 2 2
3|.␠唐|其|，|，|而|2 2 2 2

 offplan 的組織君權 · 者，權權 · 位，權權

 swap 的權君君 · 主已，而 · ，權，權

 cut 的␠was權權 · 上升升權權 · 權權權權

### B8901 的國有君主國國君主國國國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|的|國|有|君|1 2 1 1
2|（）。↵A|主|國|國|君|1 2 1 1
3|.␠唐|主|國|國|國|1 2 1 1

 offplan 的君君君 · 主大，君 · 權權權君

 swap 的國有君 · 主國國君 · 主國國國

 flip 的國有君 · 主國國君 · 主國國國

 cut 的的o的 · 權的oo · 的的oo

### B8902 的，，為君，，為臣，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|的|，|，|為|2 1 1 1
2|（）。↵A|君|，|，|為|2 1 1 1
3|.␠唐|臣|，|，|為|1 1 1 1

 offplan 的君君君 · 主君，為 · 君，君，

 swap 的，，為 · 君，，為 · 臣，，為

 flip 的，，為 · 君，，為 · 臣，，為

 cut 的，，為 · 君，，， · ，，，為

### C8901 的君，國，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|的|君|，|國|2 2 2 2
2|（）。↵A|，|，|，|，|2 2 2 2
3|.␠唐|，|，|，|，|2 2 2 2

 offplan 的的，君 · 主，，權 · 力，，，

 swap 的君，國 · ，，，， · ，，，，

 flip 的君，國 · ，，，， · ，，，，

 cut 的，，， · ，，，， · ，，，，

### C8902 君君權權力為，，權權，權 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|君|君|權|權|1 1 1 1
2|（）。↵A|力|為|，|，|1 1 1 1
3|.␠唐|權|權|，|權|1 1 1 1

 offplan 君有權的 · ，，，， · ，有，，

 swap 君君權權 · 力為，， · ，為，權

 flip 君君權權 · 力為，， · 權權，權

 cut 君有的， · 即是，， · ，為，，

### D8901 的國，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|的|國|，|，|1 1 1 1
2|（）。↵A|，|，|，|，|1 1 1 1
3|.␠唐|，|，|，|，|1 1 1 1

 offplan 的君君並 · 沒有成為以而 · 立，，，

 swap 的國，， · ，，，， · ，，，，

 flip 的國，， · ，，，， · ，，，，

 cut 的，，， · ，，，， · ，，，，

### D8902 君君，，君，，，君君，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|君|君|，|，|1 1 1 1
2|（）。↵A|君|，|，|，|1 1 1 1
3|.␠唐|君|君|，|，|1 1 1 1

 offplan 的君，權 · 力之，， · ，，，，

 swap 君君，， · 君，，， · 君君，，

 flip 君君，， · 君，，， · 君君，，

 cut 的君，的 · 君，，， · 的君，，

### E8901 君的的，是，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|君|的|的|，|4 3 3 3
2|（）。↵A|是|，|，|，|4 3 3 3
3|.␠唐|，|，|，|，|3 3 3 3

 offplan 君君君， · 君權，， · 君權，，

 swap 君的的， · 是，，， · ，，，，

 flip 君的的， · 是，，， · ，，，，

 cut 的的的， · 君，，， · ，，，，

### E8902 的權君君主「權權」」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的君主是|的|權|君|君|3 1 1 3
2|（）。↵A|主|「|權|權|3 3 1 3
3|.␠唐|」|」|」|」|3 3 1 3

 offplan 的權權君 · 主已權權 · 君之權，

 swap 的權君君 · 主「權權 · 」」」」

 flip 的權君君 · 主「權權 · 」」」」

 cut 的為e君 · 權權e權 · 力權e權

## 140 train-s2854 

输入 但由於近年中轉房屋的需求下降，政府已將位於屯 

原生 門的中轉房屋轉讓給私人，而屯 

原文 門寶田中轉房屋部份單位改作公屋

### A8901 門的的的中中心，轉讓為為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|的|的|4 4 4 3
2|房屋轉讓給|中|中心|，|轉|3 4 4 4
3|私人，而屯|讓|為|為|為|3 4 4 4

 offplan 門的的的 · 中中心中心2 · 區樓轉的

 swap 門的的的 · 中中心，轉 · 讓為為為

 cut 門的的的 · 中␠�的的 · 房屋␠�的的

### A8902 門␠的的的中總房屋房屋轉轉轉轉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|␠的|的|的|2 1 2 2
2|房屋轉讓給|中|總|房屋|房屋|2 2 2 2
3|私人，而屯|轉|轉|轉|轉|2 2 2 2

 offplan 門區的的 · 中房屋轉房屋 · 的轉轉1

 swap 門␠的的的 · 中房屋房屋房屋 · 轉轉轉轉

 cut 門␠的的的 · 中␠�的的 · 中␠�的的

### B8901 門的房屋的轉到佔房屋的的房屋的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|房屋|的|3 3 3 3
2|房屋轉讓給|轉|到|佔|房屋|3 3 3 3
3|私人，而屯|的|的|房屋|的|3 3 3 3

 offplan 門的區市 · 府的樓市 · 轉轉中心市

 swap 門的房屋的 · 轉到佔房屋 · 的的房屋的

 flip 門的房屋的 · 轉到佔房屋 · 的的房屋的

 cut 門的e的 · 總到e的 · 總到es

### B8902 門，，，的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|，|，|，|1 2 1 1
2|房屋轉讓給|的|，|，|，|2 1 1 1
3|私人，而屯|，|，|，|，|2 1 1 1

 offplan 門、的的 · 中房屋房屋房屋 · 轉轉轉轉

 swap 門，，， · 的，，， · ，，，，

 flip 門，，， · 的，，， · ，，，，

 cut 門，，， · 的，，， · ，，，，

### C8901 門的地地房房屋地建築物，，建築 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|地|地|2 2 2 2
2|房屋轉讓給|房|房屋|地|建築|2 2 2 2
3|私人，而屯|物|，|，|建築|2 2 2 2

 offplan 門區屯屯 · 道路屯屯 · 道路屯屯

 swap 門的地地 · 房地2建築 · 物，，建築

 flip 門的地地 · 房房屋地建築 · 物，，建築

 cut 門的地地 · 號i，地 · 地，，i

### C8902 門的的的中房，轉為為為為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|的|的|1 1 1 1
2|房屋轉讓給|中|房|，|轉|1 1 1 1
3|私人，而屯|為|為|為|為|1 1 1 1

 offplan 門區的的 · 中站轉轉 · 機為為為

 swap 門、、的 · 中房屋房屋房屋 · 轉轉、轉

 flip 門的的的 · 中中心，轉 · 為為為為

 cut 門的的的 · 拉房屋I轉 · 至為為，

### D8901 門的的的中，房屋20，，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|的|的|1 1 1 1
2|房屋轉讓給|中|，|房屋|2|1 1 1 1
3|私人，而屯|0|，|，|2|1 1 1 1

 offplan 門的的的 · 中房屋房屋中心 · 轉項目轉轉

 swap 門的的的 · 中，房屋2 · 0，22

 flip 門的的的 · 中，房屋2 · 0，，2

 cut 門區的的 · 中，，， · ，，，，

### D8902 門區，，的，，，的的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|區|，|，|1 1 1 1
2|房屋轉讓給|的|，|，|，|1 1 1 1
3|私人，而屯|的|的|，|，|1 1 1 1

 offplan 門港市市 · 的署中心， · 轉）1轉

 swap 門區，， · 的的，， · 的的，，

 flip 門區，， · 的，，， · 的的，，

 cut 門的的的 · 的」.. · 的的..

### E8901 門的的房屋轉，，並於，，房屋 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|的|房屋|4 4 4 3
2|房屋轉讓給|轉|，|，|並|4 4 4 1
3|私人，而屯|於|，|，|房屋|4 4 4 4

 offplan 門的的的 · 士房屋轉樓 · ，，，為

 swap 門的的房屋 · 轉，，並 · 於，，房屋

 flip 門的的房屋 · 轉，，並 · 於，，房屋

 cut 門的的的 · 中，的i · 2，的i

### E8902 門的e房屋的發展e開發商「e房屋 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|門的中轉|門|的|e|房屋|4 1 1 1
2|房屋轉讓給|的|發展|e|開發|3 1 1 1
3|私人，而屯|商|「|e|房屋|3 1 1 1

 offplan 門的e屯 · 門轉e開發 · 項目為e為

 swap 門的e房屋 · 的發展e開發 · 為「e房屋

 flip 門的e房屋 · 的發展e開發 · 商「e房屋

 cut 門區e房屋 · 的房屋e房屋 · 轉eee

## 141 train-s2920 

输入 她是夏伊的前女友，但是現在和一個男的在一起 

原生 了，她現在的男朋友是誰？↵回答上面的问题 

原文 並懷孕了，她的出現讓夏伊十分苦

### A8901 了她，她現在是，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|她|，|她|4 4 4 4
2|的男朋友是誰|現在|是|，|，|4 4 4 4
3|？↵回答上面的问题|，|，|，|，|3 4 4 4

 offplan 了她，她 · 現在的的的 · 性，是身份

 swap 了，，， · ，，，， · ，，，，

 cut 了了，， · ，␠,， · ，␠:，

### A8902 了她她她现在的夏现在和是她她 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|她|她|她|3 3 3 3
2|的男朋友是誰|现在|的|夏|现在|3 3 3 3
3|？↵回答上面的问题|和|是|她|她|2 2 2 2

 offplan 了她她她 · ，的了了 · ，，了，

 swap 了她她她 · 现在的夏现在 · 在是她她

 cut 了，，人 · ，的，子 · ，的，的

### B8901 ，她她她她的男朋友她，她她她 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|，|她|她|她|3 3 3 1
2|的男朋友是誰|她|的|男朋友|她|1 1 1 1
3|？↵回答上面的问题|，|她|她|她|3 3 1 1

 offplan ，她她夏 · 伊的后夏 · 伊的未婚夏

 swap ，她她她 · ，的男朋友她 · ，她她她

 flip ，她她她 · 她的男朋友她 · ，她她她

 cut ，到ogirl · 的的ogirl · ，到ogirl

### B8902 ，她，她現在，，她现在，，她 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|，|她|，|她|1 1 1 1
2|的男朋友是誰|現在|，|，|她|2 1 1 1
3|？↵回答上面的问题|现在|，|，|她|2 1 1 1

 offplan 了她↵↵她 · 现在是现在她 · 和↵↵↵一个

 swap ，她，她 · 現在，，她 · 现在，，她

 flip ，她，她 · 現在，，她 · 现在，，她

 cut ，，，， · ，，，， · ，，，，

### C8901 了，，，，她，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|，|，|，|2 2 2 2
2|的男朋友是誰|，|她|，|，|2 2 2 2
3|？↵回答上面的问题|，|，|，|，|2 2 2 2

 offplan 了她，， · ，是，她 · ，，，，

 swap 了，，， · ，，，， · ，，，，

 flip 了，，， · ，她，， · ，，，，

 cut 了，，， · ，，，， · ，，，↵↵

### C8902 了她了，她她，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|她|了|，|1 1 1 1
2|的男朋友是誰|她|她|，|，|1 1 1 1
3|？↵回答上面的问题|，|，|，|，|1 1 1 1

 offplan 了她了， · 她但是了， · 她是了，

 swap 了她了， · 她她了， · 她了了，

 flip 了她了， · 她她，， · ，，，，

 cut 了子，， · ，子，， · ，子，，

### D8901 了，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|，|，|，|1 1 1 1
2|的男朋友是誰|，|，|，|，|1 1 1 1
3|？↵回答上面的问题|，|，|，|，|1 1 1 1

 offplan 了她，她 · 現在，，， · ，，，她

 swap 了，，， · ，，，， · ，，，，

 flip 了，，， · ，，，， · ，，，，

 cut 了，，， · ，，，, · ，，,,

### D8902 了她，，，现在，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|她|，|，|1 1 1 1
2|的男朋友是誰|，|现在|，|，|1 1 1 1
3|？↵回答上面的问题|，|，|，|，|1 1 1 1

 offplan 了她，， · ，她，， · ，，，，

 swap 了她，， · ，，，， · ，，，，

 flip 了她，， · ，现在，， · ，，，，

 cut 了，，的 · 前，,， · 的，,,

### E8901 了了，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|了|，|，|3 3 3 3
2|的男朋友是誰|，|，|，|，|3 3 3 1
3|？↵回答上面的问题|，|，|，|，|3 3 3 3

 offplan 了了，， · ，的，， · ，的，，

 swap 了了，， · ，，，， · ，，，，

 flip 了了，， · ，，，， · ，，，，

 cut 了了，， · ，的，， · ，的，，

### E8902 了她，她現在了她她現在了她她 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|了，她現在|了|她|，|她|1 1 1 1
2|的男朋友是誰|現在|了|她|她|3 1 1 1
3|？↵回答上面的问题|現在|了|她|她|3 1 1 1

 offplan 了她↵， · 她是↵↵她 · 现在男朋友↵↵↵↵

 swap 了她，她 · 現在了她她 · 現在了她她

 flip 了她，她 · 現在了她她 · 現在了她她

 cut 了，，， · 她，e她 · ，，，她

## 142 train-s3203 

输入 父親有保護部落的能力，因此男性愛慕他， 

原生 是正常的。但是，如果他有保護部落的能力， 

原文 但也同時因父親與眾母親的關係而嫉妒他

### A8901 會造成，，，部落，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|會|造成|，|，|4 4 4 4
2|，如果他有|，|部落|，|，|4 4 4 4
3|保護部落的能力，|，|，|，|，|4 4 4 4

 offplan 會會，他 · 會受到，的 · 會，，他

 swap 會成為，他 · 會造成，， · ，部落，，

 cut 會同是的 · 。␠，， · ，␠，。

### A8902 他部落他他會會，他會部落，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|他|部落|他|他|2 2 2 2
2|，如果他有|會|會|，|他|2 3 2 2
3|保護部落的能力，|會|部落|，|他|2 3 2 2

 offplan 他部落部落愛 · 慕，，他 · 部落部落部落部落

 swap 他部落他他 · 會，，他 · 會部落部落他

 cut 他，,人 · ，，，子 · ，↵↵,子

### B8901 他他部落部落的的部落部落的的部落部落 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|他|他|部落|部落|3 1 1 1
2|，如果他有|的|的|部落|部落|2 2 1 1
3|保護部落的能力，|的|的|部落|部落|1 2 1 1

 offplan 他以部落會 · 的方式，為 · 他的部落愛

 swap 他他部落部落 · 的的部落部落 · 的的部落部落

 flip 他他部落部落 · 的的部落部落 · 的的部落部落

 cut 他的o愛 · 慕到o愛 · 慕到o愛

### B8902 他，，他，，，他，，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|他|，|，|他|2 1 1 1
2|，如果他有|，|，|，|他|2 1 1 1
3|保護部落的能力，|，|，|，|他|2 1 1 1

 offplan 他會會部落 · 。他，但 · 會部落他他

 swap 他，，他 · ，，，他 · ，，，他

 flip 他，，他 · ，，，他 · ，，，他

 cut 他，，， · ，，，， · ，，，，

### C8901 他，，後者，，後者，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|他|，|，|後|2 2 2 2
2|，如果他有|者|，|，|後|2 2 2 2
3|保護部落的能力，|者|，|，|，|2 2 2 2

 offplan 會會，會 · 會他，他 · 會，，他

 swap 他，，後 · ，，，後 · ，，，後

 flip 他，，後 · 者，，後 · 者，，後

 cut 他，，， · ，，，↵↵ · A,,↵↵

### C8902 是會會，但能力，，是，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|是|會|會|，|1 1 1 1
2|，如果他有|但|能力|，|，|1 1 1 1
3|保護部落的能力，|是|，|，|，|1 1 1 1

 offplan 是會，， · 填是的， · 填，的，

 swap 是會會， · 而能力，， · 是力，，

 flip 是會會， · 而能力，， · 是，，，

 cut 是會A會 · ，子，的 · 。。。的

### D8901 會會部落，會部落，，會，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|會|會|部落|，|1 1 1 1
2|，如果他有|會|部落|，|，|1 1 1 1
3|保護部落的能力，|會|，|，|，|1 1 1 1

 offplan 會會他他 · 會，，， · ，部落，，

 swap 會會部落， · 會，，， · ，，，，

 flip 會會部落， · 會部落，， · 會，，，

 cut 會，，， · ，，，， · ，，，,

### D8902 他部落，，這會，，這，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|他|部落|，|，|4 1 1 1
2|，如果他有|這|會|，|，|3 1 1 1
3|保護部落的能力，|這|，|，|，|3 1 1 1

 offplan 他他他可以 · 愛可以，， · 請，，，

 swap 他部落，， · 這會，， · 這，，，

 flip 他部落，， · 這會，， · 這，，，

 cut 是，，， · ，，，， · ，，，，

### E8901 會以會他為，，他會，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|會|以|會|他|4 4 4 1
2|，如果他有|為|，|，|他|4 3 4 3
3|保護部落的能力，|會|，|，|他|3 3 3 3

 offplan 會會會， · 會會，他 · 會部落會他

 swap 會以會他 · 為，，他 · 會，，他

 flip 會以會他 · 為，，他 · 會，，他

 cut 會的，， · ，的，， · ，的，，

### E8902 他他這他會他他他他他他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|是正常的。但是|他|他|這|他|3 3 1 3
2|，如果他有|會|他|他|他|3 3 1 3
3|保護部落的能力，|他|他|他|他|3 3 1 3

 offplan 是會這他 · 。，o他 · 有會o，

 swap 他他這他 · 會他他他 · 他他他他

 flip 他他這他 · 會他他他 · 他他他他

 cut 是oe␠the · e。e， · e，e，

## 143 train-s2867 

输入 2001年11月，第34屆世界盃棒球錦標賽由台北 

原生 市棒球隊奪得冠軍，台北市棒 

原文 市主辦，天母棒球場因此成為開

### A8901 市奪的奪，，，，，成為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|奪|的|奪|4 4 4 4
2|奪得冠軍|，|，|，|，|4 4 4 4
3|，台北市棒|，|成為|，|，|4 4 4 4

 offplan 市奪的、 · 奪奪，這 · 也是是是成為

 swap 市奪的的 · 冠，，， · ，奪，，

 cut 市出台北的 · 棒戰台北， · 以戰，，

### A8902 棒球球棒隊隊，球隊隊11 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|棒|球|球|棒|2 2 2 2
2|奪得冠軍|隊|隊|，|球|2 2 2 2
3|，台北市棒|隊|隊|1|1|2 2 2 2

 offplan 棒球球棒 · 隊球球球 · 棒棒代表球

 swap 棒球球棒 · 隊隊，1 · 0在，1

 cut 球T棒球 · 隊代表棒球 · 隊隊球球

### B8901 、的球棒、的球球、的球球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|、|的|球|棒|3 3 1 3
2|奪得冠軍|、|的|球|球|3 3 1 3
3|，台北市棒|、|的|球|球|3 3 1 3

 offplan 、奪隊球 · 員，，球 · 員，，球

 swap 、的球棒 · 、的球球 · 、的球球

 flip 、的球棒 · 、的球球 · 、的球球

 cut 、的o球 · 、、o球 · 、、o、

### B8902 市，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|，|，|，|2 1 1 1
2|奪得冠軍|，|，|，|，|2 1 1 1
3|，台北市棒|，|，|，|，|2 1 1 1

 offplan 市球台北選 · 隊，，球 · 內，1球

 swap 市，，， · ，，，， · ，，，，

 flip 市，，， · ，，，， · ，，，，

 cut 市，，， · ，，，， · ，，，，

### C8901 市球，隊隊球，隊隊主，隊 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|球|，|隊|2 2 2 2
2|奪得冠軍|隊|球|，|隊|2 2 2 2
3|，台北市棒|隊|主|，|隊|2 2 2 2

 offplan 市選和台北 · 市選棒台北 · 市棒台北台北

 swap 市球球棒 · 隊隊主隊 · ，，，隊

 flip 市球，隊 · 主主主隊 · 名球，隊

 cut 市球，， · 主，，， · ，，，，

### C8902 市出舉和台北，，主辦，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|出|舉|和|1 1 1 1
2|奪得冠軍|台北|，|，|主|1 1 1 1
3|，台北市棒|辦|，|，|，|1 1 1 1

 offplan 球球球球 · 隊球隊主 · 辦球，球

 swap 市球、、 · 、、、、 · 、球、、

 flip 市出舉和 · 台北，，主 · 辦，，，

 cut 市球和主 · 辦球球共同 · 舉辦球，，

### D8901 市，，的棒，，，，棒，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|，|，|的|1 1 1 1
2|奪得冠軍|棒|，|，|，|1 1 1 1
3|，台北市棒|，|棒|，|，|1 1 1 1

 offplan 市舉和， · 台灣棒為␠ · 。↵隊，␠

 swap 市，，的 · 棒，，， · ，棒，，

 flip 市，，的 · 棒，，， · ，棒，，

 cut 市球，， · 在，，， · ，，，，

### D8902 市台北，，台北，，，台北台北，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|台北|，|，|1 1 1 1
2|奪得冠軍|台北|，|，|，|1 1 1 1
3|，台北市棒|台北|台北|，|，|1 1 1 1

 offplan 市台，台 · 與，，球 · 組，，，

 swap 市台北，， · 台北，，， · 台北台北，，

 flip 市台北，， · 台北，，， · 台北台北，，

 cut 市地，. · 台北，，， · 台北，，，

### E8901 市，台北，桃，台北和台北，的組 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|，|台北|，|4 4 4 4
2|奪得冠軍|桃|，|台北|和|4 4 4 4
3|，台北市棒|台北|，|的|組|3 4 4 4

 offplan 市球棒奪 · 冠，冠， · 是球。。

 swap 市，台北， · 桃，台北和 · 台北，的組

 flip 市，台北， · 桃，台北和 · 台北，的組

 cut 市，2和 · 新，，， · 3，，，

### E8902 市球台北台北市球球台北市球球台北 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|市棒球隊|市|球|台北|台北|1 1 1 1
2|奪得冠軍|市|球|球|台北|1 1 1 1
3|，台北市棒|市|球|球|台北|1 1 1 1

 offplan 市舉台北台北 · 棒球台北球 · 隊會2球

 swap 市球台北台北 · 市球球台北 · 市球球台北

 flip 市球台北台北 · 市球球台北 · 市球球台北

 cut 市球球球 · 隊球在球 · 球球球球

## 144 train-s2614 

输入 在BBC中文網所摘錄的評論中對溫家寶多持嘲諷態度，也有中國網民 

原生 對其多持敬佩態度。在中國網民 

原文 認為，這種報道會對溫家寶多年來

### A8901 對對，的確，，。。，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|對|，|的|4 4 4 3
2|敬佩態度。|確|，|，|。|4 4 4 4
3|在中國網民|。|，|，|，|4 4 4 4

 offplan 對稱，這 · 位是是（ · 中國國」」

 swap 對對，的 · 評，，， · 的，，，

 cut 對為對的 · 的大的的 · 態度大的的

### A8902 對報「中國的的的中國網網，中國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|報|「|中國|2 2 2 2
2|敬佩態度。|的|的|的|中國|2 2 2 2
3|在中國網民|網|網|，|中國|2 2 2 2

 offplan 對網認為網 · 上溫的網 · 上溫，網

 swap 對網「報導 · 」」的報導 · 表示質「報導

 cut 對表示，視 · 察␠�，視 · 覺，，視

### B8901 對到對認為溫的的溫和態度態度溫 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|到|對|認為|3 3 3 1
2|敬佩態度。|溫|的|的|溫|3 3 1 3
3|在中國網民|和|態度|態度|溫|3 3 1 1

 offplan 對的認為認為 · 溫家，溫 · 家的溫溫

 swap 對到對認為 · 溫的的溫 · 和態度態度溫

 flip 對到對認為 · 溫的的溫 · 和態度態度溫

 cut 對到o對 · 中國的o國 · 持的oo

### B8902 對、，為的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|、|，|為|2 1 1 1
2|敬佩態度。|的|，|，|，|2 1 1 1
3|在中國網民|，|，|，|，|2 1 1 1

 offplan 對認為認為認為 · 溫““中國 · 人、”中國

 swap 對、，為 · 的，，， · ，，，，

 flip 對、，為 · 的，，， · ，，，，

 cut 對,，， · ，,，， · ，,,,

### C8901 對後對對溫的，的對，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|後|對|對|2 2 2 2
2|敬佩態度。|溫|的|，|的|2 2 2 2
3|在中國網民|對|，|，|，|2 2 2 2

 offplan 對稱認為稱 · 為為“中國 · 的”的”。

 swap 對對對對 · 的，，的 · 態度，，，

 flip 對後對對 · 溫的，的 · ，，，，

 cut 對後，對 · 中國，，， · ，，，，

### C8902 對了，對中國國的的態度態度，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|了|，|對|1 1 1 1
2|敬佩態度。|中國|國|的|的|1 1 1 1
3|在中國網民|態度|態度|，|，|1 1 1 1

 offplan 對說認為、 · 對問題的的 · 態度，，，

 swap 對了，對 · 中國有的的 · 態度質，態度

 flip 對了，對 · 中國溫的的 · 態度態度，態度

 cut 對斯，、 · 張、、等 · 人物多的的

### D8901 對評，，的態度，，。，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|評|，|，|1 1 1 1
2|敬佩態度。|的|態度|，|，|1 1 1 1
3|在中國網民|。|，|，|，|1 1 1 1

 offplan 對評認為認為 · 溫，，， · 對，有對

 swap 對評，， · 的態度，， · 。，，，

 flip 對評，， · 的態度，， · 。，，，

 cut 對，，， · ，，，， · ，，，,

### D8902 對認為，認為溫，，，的中國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|認為|，|認為|1 1 1 1
2|敬佩態度。|溫|，|，|，|1 1 1 1
3|在中國網民|的|中國|，|，|1 1 1 1

 offplan 對認為、認為 · 溫溫，對 · 溫「，認為

 swap 對認為，認為 · 溫，，， · 的中國，，

 flip 對認為，認為 · 溫，，， · 的中國，，

 cut 對認為，. · 溫，，, · 溫，,，

### E8901 對對的評論，在，中國，中國， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|對|的|評|4 3 3 3
2|敬佩態度。|論|，|在|，|3 3 3 3
3|在中國網民|中國|，|中國|，|3 3 3 3

 offplan 對評網對 · 評的評進行 · 了的的，

 swap 對對的評 · 論，在， · 中國，中國，

 flip 對對的評 · 論，在， · 中國，中國，

 cut 對對的對 · 話的的的 · 評的的的

### E8902 對評對溫家的態度態度不「評「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|對其多持|對|評|對|溫|3 1 1 3
2|敬佩態度。|家|的|態度|態度|3 3 1 3
3|在中國網民|不|「|評|「|3 3 1 3

 offplan 對、對對 · 話的的的 · 態度態度對。

 swap 對評對溫 · 家的態度態度 · 不「評「

 flip 對評對溫 · 家的態度態度 · 不「評「

 cut 對對對溫 · 家多評態度 · 的。e。

## 145 train-s1504 

输入 沃季采是捷克的城鎮，位於該國中部，距離塞德爾恰尼15公里，由中波希米亞州負責管轄 

原生 。該城鎮位於捷克的中部，距離塞 

原文 ，始建於1150年左右，面積

### A8901 。。。該城城的的居民面，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|。|。|該|4 3 4 3
2|位於捷克的|城|城|的|的|3 4 4 4
3|中部，距離塞|居民|面|，|，|3 4 4 3

 offplan 。該。該 · 城城的的 · 名面是名

 swap 。該。。 · 該是，。 · 該該，，

 cut 。。。。 · 。␠�：。 · 。␠�:：

### A8902 。。␠�該城在，城的，，位於 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|。|␠�|該|2 2 2 2
2|位於捷克的|城|在|，|城|2 2 2 2
3|中部，距離塞|的|，|，|位於|2 2 2 2

 offplan 。。。該 · 城網是城 · 鎮網網網

 swap 。。␠�該 · 城在，城 · 的，位於位於

 cut 。。，鎮 · 內是，鎮 · 內有，鎮

### B8901 。該該該城的城城鎮到，城 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|該|該|該|3 3 3 1
2|位於捷克的|城|的|城|城|3 3 3 1
3|中部，距離塞|鎮|到|，|城|1 1 1 1

 offplan 。。下列。 · 在。城該 · 的是鎮該

 swap 。該該該 · 城的城城 · 鎮到，城

 flip 。該該該 · 城的城城 · 鎮到，城

 cut 。，o的 · 城的oo · ，到oo

### B8902 。，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|，|，|，|2 2 1 2
2|位於捷克的|，|，|，|，|2 1 2 1
3|中部，距離塞|，|，|，|，|2 1 2 1

 offplan 。␠↵↵捷 · 國法2並 · 於為為為

 swap 。，，， · ，，，， · ，，，，

 flip 。，，， · ，，，， · ，，，，

 cut 。，，， · ，，，， · ，，，，

### C8901 。。，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|。|，|，|2 2 2 2
2|位於捷克的|，|，|，|，|2 2 2 2
3|中部，距離塞|，|，|，|，|2 2 2 2

 offplan 。該2該 · 城城2城 · 2，2位於

 swap 。。，， · ，，，， · ，，，，

 flip 。。，， · ，，，， · ，，，，

 cut 。，，， · ，，，， · ，，，，

### C8902 。。。，，是，，，的，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|。|。|，|1 1 1 1
2|位於捷克的|，|是|，|，|1 1 1 1
3|中部，距離塞|，|的|，|，|1 1 1 1

 offplan 。該。， · 是地，， · 是，，，

 swap 。。。， · 是是，， · ，一個，，

 flip 。。。， · 是是，， · ，，，，

 cut 。。。。 · 。克，， · ，，，，

### D8901 。該，20022年年，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|該|，|2|1 1 1 1
2|位於捷克的|0|0|2|2|1 1 1 1
3|中部，距離塞|年|年|，|，|1 1 1 1

 offplan 。該。該 · 城是是是 · 捷的捷的

 swap 。。，2 · 00，2 · 年2，，

 flip 。該，2 · 0022 · 年年，，

 cut 。，，， · ，，，， · ，，，,

### D8902 。該，，位於，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|該|，|，|1 1 1 1
2|位於捷克的|位於|，|，|，|1 1 1 1
3|中部，距離塞|，|，|，|，|1 1 1 1

 offplan 。該，， · 位於，，， · ，，，，

 swap 。該，， · 位於，，， · ，，，，

 flip 。該，， · 位於，，， · ，，，，

 cut 。，，的 · 城，，， · 位於，，，

### E8901 。。，並在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|。|，|並|3 3 3 3
2|位於捷克的|在|，|，|，|4 3 3 3
3|中部，距離塞|，|，|，|，|4 3 3 3

 offplan 。該。。 · 該，，， · ，，，，

 swap 。。，並 · 在，，， · ，，，，

 flip 。。，並 · 在，，， · ，，，，

 cut 。，，。 · 在，，， · ，，，，

### E8902 。␠The1城市位於位於地位於捷捷捷捷 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|。該城鎮|。|␠The|1|城市|3 3 1 1
2|位於捷克的|位於|位於|地|位於|3 1 1 1
3|中部，距離塞|捷|捷|捷|捷|3 1 1 1

 offplan 。該1該 · 是為e位於 · 捷捷e捷

 swap 。␠The1城市 · 位於位於地位於 · 捷捷捷捷

 flip 。␠The1城市 · 位於位於地位於 · 捷捷捷捷

 cut 。。。地 · 。地e地 · 地地地地

## 146 train-s2846 

输入 放射線治療是最常見的腫瘤輔助治療 

原生 方式之一，但由於放射線治療的副作用，包括 

原文 手段，一般於手術後1至2星期開始

### A8901 方式，，方法包括，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方式|，|，|方法|4 4 4 3
2|由於放射線治療|包括|，|，|，|4 4 4 3
3|的副作用，包括|，|，|，|，|3 3 4 3

 offplan 方式方法，， · 在使用，， · ，，，，

 swap 方式，，方法 · 包括，，， · ，，，，

 cut 方式大，， · 請␠：， · ，␠�:，

### A8902 方法方法方法治療，治療治療治療療治療治療治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方法|方法|方法|治療|3 3 2 2
2|由於放射線治療|，|治療|治療|治療|2 3 2 2
3|的副作用，包括|療|治療|治療|治療|2 3 2 2

 offplan 方法方法方法治療 · ，治療治療治療 · 治療治療治療癌症

 swap 方法方法治療治療 · 方法治療治療治療 · 方法治療治療治療

 cut 方法，,瘤 · 體治療治療瘤 · 體治療瘤體

### B8901 方式方法，治療效果的，的，到，治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方式|方法|，|治療|3 3 1 1
2|由於放射線治療|效果|的|，|的|3 3 1 1
3|的副作用，包括|，|到|，|治療|3 3 1 1

 offplan 方式方法方法方法 · 方法治療，治療 · 的方法癌症的

 swap 方式方法，治療 · 效果的，的 · ，到，治療

 flip 方式方法，治療 · 效果的，的 · ，到，治療

 cut 方式的o的 · 治療的oo · ,的oo

### B8902 方法治療治療治療治療治療，治療治療治療，治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方法|治療|治療|治療|2 1 1 1
2|由於放射線治療|治療|治療|，|治療|2 1 1 1
3|的副作用，包括|治療|治療|，|治療|1 1 1 1

 offplan 方法，方法但 · 有治療，但 · 也有有治療但

 swap 方法治療治療治療 · 治療，，治療 · 治療治療，治療

 flip 方法治療治療治療 · 治療治療，治療 · 治療治療，治療

 cut 方法,，, · ,,,, · ,,,,

### C8901 方法，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方法|，|，|，|2 2 2 2
2|由於放射線治療|，|，|，|，|2 2 2 2
3|的副作用，包括|，|，|，|，|2 2 2 2

 offplan 方法方法，方法 · 的治療，治療 · 方法治療，請

 swap 方法，，， · ，，，， · ，，，，

 flip 方法，，， · 在，，， · ，，，，

 cut 方法，，， · ，，，， · ，，，，

### C8902 方式，，，，會，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方式|，|，|，|1 1 1 1
2|由於放射線治療|，|會|，|，|1 1 1 1
3|的副作用，包括|，|，|，|，|1 1 1 1

 offplan 方式方式。， · 請對，， · ，，，，

 swap 方式一種，， · ，有，， · ，，，，

 flip 方式，，， · ，會，， · ，，，，

 cut 方式，，， · ，球，， · ，，，，

### D8901 方式，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方式|，|，|，|1 1 1 1
2|由於放射線治療|，|，|，|，|1 1 1 1
3|的副作用，包括|，|，|，|，|1 1 1 1

 offplan 方式方法，， · 但使用，， · 的放射，，

 swap 方式，，， · ，，，， · ，，，，

 flip 方式，，， · ，，，， · ，，，，

 cut 方式，，， · ，，，, · ，，，,

### D8902 方式方法，，但，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方式|方法|，|，|1 1 1 1
2|由於放射線治療|但|，|，|，|1 1 1 1
3|的副作用，包括|，|，|，|，|1 1 1 1

 offplan 方式一種治療， · 它通常在可以 · 接受中，進行

 swap 方式方法，， · 但，，， · ，，，，

 flip 方式方法，， · 但，，， · ，，，，

 cut 方式，，, · ，，,的 · 治療，，，

### E8901 方法，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方法|，|，|，|3 3 3 3
2|由於放射線治療|，|，|，|，|3 3 3 3
3|的副作用，包括|，|，|，|，|3 3 3 3

 offplan 方法方法，。 · 在治療治療治療 · 治療時的時

 swap 方法，，， · ，，，， · ，，，，

 flip 方法，，， · ，，，， · ，，，，

 cut 方法，的， · ，,，， · ，，，，

### E8902 方式治療治療治療治療治療治療治療治療治療治療治療 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|方式之一，但|方式|治療|治療|治療|3 3 1 3
2|由於放射線治療|治療|治療|治療|治療|3 1 1 3
3|的副作用，包括|治療|治療|治療|治療|3 3 1 3

 offplan 方式方法治療方法 · ,治療治療治療 · 治療治療.治療

 swap 方式治療治療治療 · 治療治療治療治療 · 治療治療治療治療

 flip 方式治療治療治療 · 治療治療治療治療 · 治療治療治療治療

 cut 方式治療.治療 · 的o.治療 · 的o.治療

## 147 train-s854 

输入 斯圖爾特·格拉漢姆·孟席斯，1890年1 

原生 月10日出生於美國紐約州紐約 

原文 月30日生於英格蘭倫敦上格

### A8901 月月，，美國為，，美國3，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|月|，|，|3 3 4 3
2|出生於美國紐|美國|為|，|，|3 4 4 3
3|約州紐約|美國|3|，|，|3 3 4 3

 offplan 月111 · 日，，年 · ，1，1

 swap 月1，1 · 99，出生 · 於於於，

 cut 月␠␠， · 美國␠␠， · 美國␠␠，

### A8902 月月78日，，1991美國 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|月|7|8|2 3 3 2
2|出生於美國紐|日|，|，|1|2 3 2 2
3|約州紐約|9|9|1|美國|3 3 2 2

 offplan 月月78 · 日，，8 · 月9，8

 swap 月月11 · 日，1他 · 出生出生1出生

 cut 月月，德 · 國，,德 · 國，,德

### B8901 月21世界，的，世界著名的他世界 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|2|1|世界|3 3 3 3
2|出生於美國紐|，|的|，|世界|3 3 1 3
3|約州紐約|著名|的|他|世界|3 3 3 3

 offplan 月212 · 日1，， · 是1學美國

 swap 月21世界 · ，的，世界 · 著名的他世界

 flip 月21世界 · ，的，世界 · 著名的他世界

 cut 月到os · ，到o斯 · ，到o斯

### B8902 月，1，1，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|，|1|，|2 1 1 1
2|出生於美國紐|1|，|，|，|2 1 1 1
3|約州紐約|1|，|，|，|2 1 1 1

 offplan 21月1 · 生，1， · 111，

 swap 月，1， · 1，，， · 1，，，

 flip 月，1， · 1，，， · 1，，，

 cut 月，，， · 1，，， · 1，，，

### C8901 月月，19，年後，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|月|，|1|2 2 2 2
2|出生於美國紐|9|，|年|後|2 2 2 2
3|約州紐約|，|，|，|，|2 2 2 2

 offplan 月月，1 · 8，␠1 · 8，␠the␠

 swap 月月，1 · 9，2， · 1，，，

 flip 月月，1 · 9，2後 · ，，，，

 cut 月，，， · 美國，，， · 美國，，，

### C8902 月2，，美國，，，美國美國，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|2|，|，|1 1 1 1
2|出生於美國紐|美國|，|，|，|1 1 1 1
3|約州紐約|美國|美國|，|，|1 1 1 1

 offplan 月0出生， · 美國德，， · 美國美國，，

 swap 月2，， · 美國，，， · 美國美國，，

 flip 月2，， · 美國，，， · 美國美國，，

 cut 月年1， · 是克，， · 美國，，，

### D8901 月月11日2，，美國1，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|月|1|1|1 1 1 1
2|出生於美國紐|日|2|，|，|1 1 1 1
3|約州紐約|美國|1|，|，|1 1 1 1

 offplan 月月21 · 日211 · 年111

 swap 月月11 · 日2，， · 美國1，，

 flip 月月11 · 日2，， · 美國1，，

 cut 月月，， · 美國，，, · ␠，，,

### D8902 月，1，1，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|，|1|，|1 1 1 1
2|出生於美國紐|1|，|，|，|1 1 1 1
3|約州紐約|1|，|，|，|1 1 1 1

 offplan 月月10 · 日出生，， · 美国美国，，

 swap 月，1， · 1，，， · 1，，，

 flip 月，1， · 1，，， · 1，，，

 cut 月月1， · 出生，，， · 美國，，，

### E8901 月，1，2，，，美國，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|月|，|1|，|3 4 4 3
2|出生於美國紐|2|，|，|，|3 4 4 3
3|約州紐約|美國|，|，|，|4 3 4 3

 offplan 月11， · 於美国於於 · 1，，，

 swap 月，1， · 月，，， · ，，，，

 flip 月，1， · 1，，， · 美國，，，

 cut 月，，， · 美國，，， · 美國，，，

### E8902 281出生於於在斯，於於斯 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|月10日|2|8|1|出生|1 1 1 1
2|出生於美國紐|於|於|在|斯|1 3 1 1
3|約州紐約|，|於|於|斯|3 1 1 1

 offplan 2月1出生 · 於美國斯美國 · ，州的州

 swap 281出生 · 於於在斯 · ，於於斯

 flip 281出生 · 於於在斯 · ，於於斯

 cut 2，,法 · 國，,斯 · 圖，,法

## 148 train-s841 

输入 巴洛克文學是西方文藝復興運動後期的文學流派，以西班牙的貢哥拉主義、法 

原生 國的拉奧圖主義、意大利的拉斐爾 

原文 國的伏瓦蒂爾為代表，並和古典

### A8901 國和的的文學為為172，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|和|的|的|3 4 4 3
2|圖主義、意大利|文學|為|為|1|3 4 4 3
3|的拉斐爾|7|2|，|的|3 3 4 3

 offplan 國的、、 · 奧為的的 · 文學風格、為

 swap 國和的的 · 文學為為1 · 72，1

 cut 國的主義、 · 意大利␠�的、 · 德為為為

### A8902 國的的羅利主義、羅馬法的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|的|的|羅|2 2 2 2
2|圖主義、意大利|利|主義|、|羅|2 2 2 2
3|的拉斐爾|馬|法|的|的|2 2 2 2

 offplan 國的的法 · 蘭主義、法 · 國的的的

 swap 國的的1 · 8、、馬 · 勒主義的馬

 cut 國的的e · ·、，羅 · 馬、的es

### B8901 國的的羅曼、巴羅主義的文學主義 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|的|的|羅|3 3 1 3
2|圖主義、意大利|曼|、|巴|羅|3 3 3 3
3|的拉斐爾|主義|的|文學|主義|3 3 3 1

 offplan 國的主義的 · 、波、波 · 、的主義雪

 swap 國的的羅 · 曼、巴羅 · 主義的文學主義

 flip 國的的羅 · 曼、巴羅 · 主義的文學主義

 cut 國的o羅 · 斯、o羅 · 斯、o羅

### B8902 國、、為代表，，為其，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|、|、|為|2 1 1 1
2|圖主義、意大利|代表|，|，|為|2 1 1 1
3|的拉斐爾|其|，|，|為|2 1 1 1

 offplan 國、的的 · 拉g、為 · 代表中心主要為

 swap 國、、為 · 代表，，為 · 其，，為

 flip 國、、為 · 代表，，為 · 其，，為

 cut 國，、、 · 的，、、 · 、，、、

### C8901 國的1、1、、1、、、1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|的|1|、|2 2 2 2
2|圖主義、意大利|1|、|、|1|2 3 2 2
3|的拉斐爾|、|、|、|1|2 2 2 2

 offplan 國文學、法 · 國主義、法 · 國主義、法

 swap 國的1、 · 1、、1 · 、、、1

 flip 國的1、 · 1、、1 · 、、、1

 cut 國拉、、 · 德on、、 · 奧、、等

### C8902 國、的、德的的和奧的、的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|、|的|、|1 1 1 1
2|圖主義、意大利|德|的|的|和|1 1 1 1
3|的拉斐爾|奧|的|、|的|1 1 1 1

 offplan 國主義的、 · 德主義主義、 · 為以、、

 swap 國、、、 · 、主義、、 · 、、、、

 flip 國的的、 · 德、的和 · 奧以的的

 cut 國拉的、 · 德克的和 · 奧克的為

### D8901 國，拉的主義的拉、德1，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|，|拉|的|1 1 1 1
2|圖主義、意大利|主義|的|拉|、|1 1 1 1
3|的拉斐爾|德|1|，|，|1 1 1 1

 offplan 國的和和 · 意大利的的的 · 拉主義和，

 swap 國，拉的 · 的的、、 · 德1，，

 flip 國，拉的 · 主義的拉、 · 德和，，

 cut 國拉的的 · 德，，， · 的，，，

### D8902 國、的、德的、、的的、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|、|的|、|4 1 1 1
2|圖主義、意大利|德|的|、|、|3 1 1 1
3|的拉斐爾|的|的|、|、|1 1 1 1

 offplan 國的的的 · 拉、、的 · 的的、的

 swap 國、的、 · 的的、、 · 的的、、

 flip 國、的、 · 德的、、 · 的的、、

 cut 國拉的的 · 浪漫主義、、 · 德斯，的

### E8901 國的的、奧的的、德的的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|的|的|、|3 3 3 3
2|圖主義、意大利|奧|的|的|、|3 3 3 3
3|的拉斐爾|德|的|的|的|3 3 3 3

 offplan 國主義主義主義 · 為為主義主義 · ，，，，

 swap 國的的、 · 奧的的、 · 德的的的

 flip 國的的、 · 奧的的、 · 德的的的

 cut 國的的主義 · 、、的和 · 為的的的

### E8902 國的拉、德主義拉、意大利主義拉、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|國的拉奧|國|的|拉|、|3 3 1 3
2|圖主義、意大利|德|主義|拉|、|3 1 1 1
3|的拉斐爾|意大利|主義|拉|、|3 3 1 3

 offplan 國主義er、 · 奧文學ur、 · 德、art、

 swap 國的拉、 · 德主義拉、 · 意大利主義拉、

 flip 國的拉、 · 德主義拉、 · 意大利主義拉、

 cut 國拉a拉 · 主義主義e、 · 意大利ca拉的

## 149 train-s478 

输入 庫伊瓦河是芬蘭的河流，位於北博滕區，發源自奧伊湖，最終在庫伊瓦 

原生 河口匯入波羅的海。庫伊瓦 

原文 涅米注入波的尼亞灣，河道全長

### A8901 河河的與芬，的的交交交河 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|河|的|與|3 4 4 3
2|波羅的海|芬|，|的|的|3 4 4 4
3|。庫伊瓦|交|交|交|河|3 3 4 3

 offplan 河河處的 · 庫河處上 · ，。，的

 swap 河河的的 · 東東，， · 流流，河

 cut 河流與與 · 芬緩，， · 流長為。

### A8902 河河河河口湖湖河口處，河 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|河|河|河|2 2 2 2
2|波羅的海|口|湖|湖|河|2 2 2 2
3|。庫伊瓦|口|處|，|河|2 2 2 2

 offplan 河河語0 · .0處0 · .000

 swap 河河河河 · 口湖，河 · 口庫河河

 cut 河河，伊 · 達河河地 · 之間河河的

### B8901 河到河河口的河河口到河河 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|到|河|河|3 3 3 1
2|波羅的海|口|的|河|河|3 1 3 1
3|。庫伊瓦|口|到|河|河|3 3 3 1

 offplan 河的河河 · 口，庫河 · 口的河河

 swap 河到河河 · 口的河河 · 口到河河

 flip 河到河河 · 口的河河 · 口到河河

 cut 河到os · ak的o河 · 口到os

### B8902 河，，，流，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|，|，|，|2 1 1 1
2|波羅的海|流|，|，|，|2 1 1 1
3|。庫伊瓦|，|，|，|，|2 1 1 1

 offplan 河湖河附近 · 注入，，庫 · 伊河庫庫

 swap 河，，， · 流，，， · ，，，，

 flip 河，，， · 流，，， · ，，，，

 cut 河，，， · ，，，， · ，，，，

### C8901 河湖河河口湖湖湖湖，湖湖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|湖|河|河|2 2 2 2
2|波羅的海|口|湖|湖|湖|2 2 2 2
3|。庫伊瓦|湖|，|湖|湖|2 2 2 2

 offplan 河河河河 · 口上，河 · 口，，庫

 swap 河湖河河 · 口湖湖湖 · 湖，湖湖

 flip 河湖河河 · 口湖湖湖 · 湖，湖湖

 cut 河河，湖 · ，，，， · ，，，，

### C8902 河河，，流河，，流，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|河|，|，|1 1 1 1
2|波羅的海|流|河|，|，|1 1 1 1
3|。庫伊瓦|流|，|，|，|1 1 1 1

 offplan 河河河的 · 匯庫，， · 流河，，

 swap 河東河， · 流一個，有一 · 個河，，

 flip 河河河， · 流德，， · 流芬，，

 cut 河河河河 · 口東河河 · 口口河河

### D8901 河河河河中，，，流，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|河|河|河|1 1 1 1
2|波羅的海|中|，|，|，|1 1 1 1
3|。庫伊瓦|流|，|，|，|1 1 1 1

 offplan 河河河河 · 口，，而 · 流成為河，

 swap 河河河河 · 中，，， · 流，，，

 flip 河河河河 · 中，，， · 流，，，

 cut 河河，， · 流，，， · ，，，，

### D8902 河區，，流河，，流河，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|區|，|，|1 1 1 1
2|波羅的海|流|河|，|，|1 1 1 1
3|。庫伊瓦|流|河|，|，|1 1 1 1

 offplan 河河，河 · 的東，， · 河庫，，

 swap 河區，， · 流河，， · 流河，，

 flip 河區，， · 流河，， · 流河，，

 cut 河河河. · 庫，，， · 的河,.

### E8901 河，的並口，，河長，，河 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|，|的|並|3 3 4 3
2|波羅的海|口|，|，|河|3 4 4 3
3|。庫伊瓦|長|，|，|河|3 3 4 3

 offplan 河，流流 · 經，，， · ，，，，

 swap 河，的並 · 口，，河 · 長，，河

 flip 河，的並 · 東，，河 · 長，，河

 cut 河，的河 · 口，，河 · 口，，，

### E8902 河河河芬蘭湖河芬蘭湖河河 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|河口匯入|河|河|河|芬|3 1 1 3
2|波羅的海|蘭|湖|河|芬|3 1 1 3
3|。庫伊瓦|蘭|湖|河|河|3 1 1 3

 offplan 河河河河 · 口東庫庫 · 伊河庫芬

 swap 河河河芬 · 蘭湖河芬 · 蘭湖河河

 flip 河河河芬 · 蘭湖河芬 · 蘭湖河河

 cut 河河.河 · 口河河河 · 口河河河

## 150 train-s529 

输入 該市鎮總面積12.15平方公里， 

原生 其中農村面積10.4平方公里，農 

原文 2009年時的人口為197

### A8901 總面，約1為，，其中面，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|總|面|，|約|2 4 4 4
2|積10.|1|為|，|，|4 4 4 4
3|4平方公里，農|其中|面|，|，|2 4 4 3

 offplan 總面，約 · 11，， · 其中，，，

 swap 總面1約 · 1萬，平方公里 · ，，，，

 cut 總␠1， · 1␠␠， · 其中␠␠，

### A8902 總人口1總人口，10歲01總 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|總|人口|1|總|2 2 2 2
2|積10.|人口|，|1|0|2 2 2 2
3|4平方公里，農|歲|0|1|總|2 2 2 2

 offplan 總人口10 · 萬00萬 · ，，，，

 swap 總人口1總 · 人口，，0 · 00，總

 cut 總為，鎮 · 總，，鎮 · 總，，市

### B8901 總到鎮村總1人口數，2，數 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|總|到|鎮|村|3 1 1 1
2|積10.|總|1|人口|數|1 1 1 1
3|4平方公里，農|，|2|，|數|1 1 1 1

 offplan 總鎮鎮鎮 · 總1人口鎮 · 鎮，鎮鎮

 swap 總到鎮村 · 總1人口數 · ，2，數

 flip 總到鎮村 · 總1人口數 · ，2，數

 cut 總到鎮o · 1到oo · ，的oo

### B8902 其中1，為1，，為11，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|其中|1|，|為|2 1 2 2
2|積10.|1|，|，|為|2 2 1 2
3|4平方公里，農|1|1|，|為|2 2 1 2

 offplan 其中01為 · 鎮11， · 鄉鎮鄉為

 swap 其中1，為 · 1，，為 · 11，為

 flip 其中1，為 · 1，，為 · 11，為

 cut 其中，，， · ，，，， · ，，，，

### C8901 總，2鎮，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|總|，|2|鎮|2 2 2 2
2|積10.|，|，|，|，|2 2 2 2
3|4平方公里，農|，|，|，|，|2 2 2 2

 offplan 總占地2總 · 面平方公里平方公里1 · .，2總

 swap 總，22 · 0，，， · ，，，，

 flip 總，2鎮 · ，，，， · ，，，，

 cut 總，，， · ，，，， · ，，，，

### C8902 有數3總0鎮31人人口，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|有|數|3|總|1 1 1 1
2|積10.|0|鎮|3|1|1 1 1 1
3|4平方公里，農|人|人口|，|，|1 1 1 1

 offplan 總密度1總 · 人口1，， · 總總密度總

 swap 有一個3總 · 面，，， · ，332

 flip 有數3總 · 鎮1，、 · 1有3總

 cut 有列1鎮 · 、，1， · 1列3，

### D8901 其中，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|其中|，|，|，|2 1 1 1
2|積10.|，|，|，|，|1 1 1 1
3|4平方公里，農|，|，|，|，|1 1 1 1

 offplan 其中，總␠ · 12␠�␠ · 1個␠␠

 swap 其中，，， · ，，，， · ，，，，

 flip 其中，，， · ，，，， · ，，，，

 cut 其中，，, · ，，，, · ，，，,

### D8902 總人口，，其中，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|總|人口|，|，|1 1 1 1
2|積10.|其中|，|，|，|1 1 1 1
3|4平方公里，農|，|，|，|，|1 1 1 1

 offplan 總人口1， · 5萬1， · 4個1，

 swap 總人口，， · 其中，，， · ，，，，

 flip 總人口，， · 其中，，， · ，，，，

 cut 總市，， · 總，，， · 總，，，

### E8901 2，12年，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|2|，|1|2|4 3 3 3
2|積10.|年|，|，|，|3 3 3 3
3|4平方公里，農|，|，|，|，|4 3 3 3

 offplan 有1人口為 · ，，，， · ，，1，

 swap 2，12 · 年，，， · ，，，，

 flip 2，12 · 年，，， · ，，，，

 cut 2，12 · 0，，， · ，，，，

### E8902 其中面积2縣、、e鄉，面积1鄉 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|其中農村面|其中|面积|2|縣|3 1 1 3
2|積10.|、|、|e|鄉|3 1 1 3
3|4平方公里，農|，|面积|1|鄉|3 3 1 3

 offplan 是總2縣 · 、、1鄉 · 、、1鎮

 swap 其中面积2縣 · 、、e鄉 · ，面积1鄉

 flip 其中面积2縣 · 、、e鄉 · ，面积1鄉

 cut 是總e␠the · 市eee · eeee

## 151 train-s2899 

输入 由於海爾賽為第三艦隊司令，故快速航空母艦編 

原生 成的任務是將海軍航空兵的飛機 

原文 隊亦更名為第38特遣艦隊

### A8901 程為，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|程|為|，|，|4 4 4 4
2|將海軍航空|，|，|，|，|3 4 4 4
3|兵的飛機|，|，|，|，|3 4 4 4

 offplan 程為為在 · 海時中海 · 時艦，的

 swap 程為，， · 並，，， · ，，，，

 cut 程為␠， · 而␠�為航空 · 母舰␠。

### A8902 隊␠�02艦␠�，艦號022 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|隊|␠�|0|2|2 3 2 2
2|將海軍航空|艦|␠�|，|艦|2 3 2 2
3|兵的飛機|號|0|2|2|2 3 2 2

 offplan 隊002 · 艦該艦0 · 艦艦艦0

 swap 隊␠�02 · 艦␠�␠艦 · 的，␠0

 cut 隊-，艦 · 隊，，隊 · 長.海隊

### B8901 成的艦為「到海艦」」」」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|成|的|艦|為|3 1 1 1
2|將海軍航空|「|到|海|艦|3 3 1 1
3|兵的飛機|」|」|」|」|1 3 1 1

 offplan 成為以艦 · 為海海號 · 。艦海號

 swap 成的艦為 · 「到海艦 · 」」」」

 flip 成的艦為 · 「到海艦 · 」」」」

 cut 成的o飛 · 機的o飛 · （到oo

### B8902 隊，，為海，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|隊|，|，|為|2 1 1 1
2|將海軍航空|海|，|，|，|2 1 1 1
3|兵的飛機|，|，|，|，|2 1 1 1

 offplan 隊的艦並 · 列，為並 · 列海為海

 swap 隊，，為 · 海，，， · ，，，，

 flip 隊，，為 · 海，，， · ，，，，

 cut 隊，，為 · 海，，為 · 海，，，

### C8901 成，，艦隊，，艦隊，，艦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|成|，|，|艦|2 2 2 2
2|將海軍航空|隊|，|，|艦|2 2 2 2
3|兵的飛機|隊|，|，|艦|2 2 2 2

 offplan 制，，為 · 在艦，並 · 於艦，於

 swap 成，，艦 · 隊，，艦 · 隊，，艦

 flip 成，，艦 · 隊，，艦 · 隊，，艦

 cut 成，，後 · 海，，， · ，，，，

### C8902 程為，，並為，，，為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|程|為|，|，|1 1 1 1
2|將海軍航空|並|為|，|，|1 1 1 1
3|兵的飛機|，|為|，|，|1 1 1 1

 offplan 程為，， · 並艦，， · ，，，，

 swap 成為，， · 並海，， · ，為，，

 flip 成為，， · 並艦，， · ，，，，

 cut 成為3， · 海克海為 · 第三為航空，

### D8901 成，，，，艦，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|成|，|，|，|1 1 1 1
2|將海軍航空|，|艦|，|，|1 1 1 1
3|兵的飛機|，|，|，|，|1 1 1 1

 offplan 成為為並 · 列以而並 · 以以，並

 swap 成，，， · ，艦，， · ，，，，

 flip 成，，， · ，艦，， · ，，，，

 cut 成，，， · ，，，， · ，，，，

### D8902 隊艦，，並為，，並，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|隊|艦|，|，|1 1 1 1
2|將海軍航空|並|為|，|，|1 1 1 1
3|兵的飛機|並|，|，|，|1 1 1 1

 offplan 隊艦艦， · 並海，， · 並，，，

 swap 隊艦，， · 並為，， · 並，，，

 flip 隊艦，， · 並為，， · 並，，，

 cut 隊為，， · 海，，, · 海，,,

### E8901 成，，並在，，並在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|成|，|，|並|3 4 4 1
2|將海軍航空|在|，|，|並|4 4 4 4
3|兵的飛機|在|，|，|，|4 4 4 4

 offplan 成艦在， · 並艦艦， · 並，，，

 swap 成，，並 · 在，，並 · 在，，，

 flip 成，，並 · 在，，並 · 在，，，

 cut 成，，與 · 在，，， · ，，，，

### E8902 程於在「海「1「」「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|成的任務是|程|於|在|「|3 1 1 1
2|將海軍航空|海|「|1|「|3 1 1 1
3|兵的飛機|」|「|「|「|3 1 1 1

 offplan 隊會1艦 · 隊艦1艦 · 隊隊1艦

 swap 程於在「 · 海「1「 · 」「「「

 flip 程於在「 · 海「1「 · 」「「「

 cut 程為在艦 · 隊為.艦 · 隊為,艦

## 152 train-s510 

输入 弗吉尼亞有一種在方形場地內旋轉起舞 

原生 的舞蹈，這就是「旋轉舞」。旋 

原文 的舞蹈被確定為弗吉尼亞州的「

### A8901 的方式，的舞是，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|方式|，|的|4 3 4 3
2|就是「旋轉|舞|是|，|，|4 4 4 4
3|舞」。旋|，|，|，|，|4 4 4 4

 offplan 的方式，的 · 舞場，這 · 舞是，這

 swap 的舞，的 · 叫是，， · ，，。。

 cut 的的,的 · 舞蹈,,舞 · 者,,,

### A8902 的的的舞舞，，舞舞，，它 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|的|的|舞|2 2 2 2
2|就是「旋轉|舞|，|，|舞|3 2 2 2
3|舞」。旋|舞|，|，|它|2 2 2 2

 offplan 的動的舞 · 步，，它 · 在，的舞

 swap 的的的它 · 叫，舞舞 · 舞。舞它

 cut 的，的舞 · 姿，舞舞 · 姿␠在舞舞

### B8901 的的舞舞，在舞舞的的舞舞 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|的|舞|舞|3 3 1 1
2|就是「旋轉|，|在|舞|舞|3 3 3 1
3|舞」。旋|的|的|舞|舞|1 1 1 1

 offplan 的的舞舞 · 。。在舞 · 場的舞的

 swap 的的舞舞 · ，在舞舞 · 的的舞舞

 flip 的的舞舞 · ，在舞舞 · 的的舞舞

 cut 的的oa · ，舞oo · 的的oo

### B8902 的舞，舞蹈者，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|舞|，|舞蹈|2 1 1 1
2|就是「旋轉|者|，|，|，|2 1 1 1
3|舞」。旋|，|，|，|，|2 2 1 1

 offplan 的舞舞蹈舞 · 。舞，舞 · 。舞舞舞

 swap 的舞，舞蹈 · 者，，， · ，，，，

 flip 的舞，舞蹈 · 者，，， · ，，，，

 cut 的,，, · ，,,, · ,,,,

### C8901 的，的的舞，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|，|的|的|2 2 2 2
2|就是「旋轉|舞|，|，|，|2 2 2 2
3|舞」。旋|，|，|，|，|2 2 2 2

 offplan 的舞的的 · 舞，，舞 · 者的，並

 swap 的，的的 · 舞，，， · ，，，，

 flip 的，的的 · 舞，，， · ，，，，

 cut 的，，， · 它，，， · ，，，，

### C8902 的可以，，這是，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|可以|，|，|1 1 1 1
2|就是「旋轉|這|是|，|，|1 1 1 1
3|舞」。旋|，|，|，|，|1 1 1 1

 offplan 的可以，， · ，可以，， · ，，，，

 swap 的可以，， · 這可以，， · ，，，，

 flip 的可以，， · 這是，， · ，，，，

 cut 的，，， · ，，，， · ，，，，

### D8901 的，，的舞蹈舞，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|，|，|的|1 1 1 1
2|就是「旋轉|舞蹈|舞|，|，|1 1 1 1
3|舞」。旋|，|，|，|，|1 1 1 1

 offplan 的，，的 · 舞蹈舞，， · ，，，，

 swap 的，，的 · 舞蹈舞，， · ，，，，

 flip 的，，的 · 舞蹈舞，， · ，，，，

 cut 的，，， · ，，，， · ，，，，

### D8902 的，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|，|，|，|1 1 1 1
2|就是「旋轉|，|，|，|，|1 1 1 1
3|舞」。旋|，|，|，|，|1 1 1 1

 offplan 的的，， · 這它，可以 · 讓的，在

 swap 的，，， · ，，，， · ，，，，

 flip 的，，， · ，，，， · ，，，，

 cut 的，，, · ,舞,, · ,,,,

### E8901 的的的，這，的，，，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|的|的|，|3 3 3 3
2|就是「旋轉|這|，|的|，|3 3 3 3
3|舞」。旋|，|，|的|，|3 3 3 3

 offplan 的舞的的 · 舞舞。。 · 在，。。

 swap 的的的， · 這，的， · ，，，，

 flip 的的的， · 這，的， · ，，的，

 cut 的的的的 · 舞蹈，的， · 在的的。

### E8902 的舞在的叫「在舞」」在」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的舞蹈，這|的|舞|在|的|1 1 1 1
2|就是「旋轉|叫|「|在|舞|1 1 1 1
3|舞」。旋|」|」|在|」|1 1 1 1

 offplan 的動a的 · 舞蹈。2。 · 在舞2的

 swap 的舞在的 · 叫「在舞 · 」「在」

 flip 的舞在的 · 叫「在舞 · 」「在」

 cut 的,.舞 · 舞␠�.舞 · ,舞.舞

## 153 train-s1399 

输入 武頌揚，甘肅省秦州直 

原生 屬市，是中國西北地區一個重要的城市，位于 

原文 隸州人，清朝政治人物、同進士

### A8901 屬，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|，|，|，|3 4 4 3
2|中國西北地區一個|，|，|，|，|3 3 4 3
3|重要的城市，位于|，|，|，|，|3 3 4 3

 offplan 屬縣，， · 漢縣，「 · 漢」」」

 swap 屬，，， · 漢，，， · ，，，，

 cut 屬，,， · ，␠�,, · ，,,,

### A8902 屬市2黨組，，黨員，，該 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|市|2|黨|2 2 2 2
2|中國西北地區一個|組|，|，|黨|2 2 2 2
3|重要的城市，位于|員|，|，|該|2 3 2 2

 offplan 屬體，， · 是，，， · ，，，，

 swap 屬體，黨 · 員員，為 · 黨中國2黨

 cut 屬，，人 · 名，，， · ，，，，

### B8901 屬縣縣縣縣的縣縣縣縣縣縣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|縣|縣|縣|3 3 1 3
2|中國西北地區一個|縣|的|縣|縣|3 1 1 1
3|重要的城市，位于|縣|縣|縣|縣|1 3 1 1

 offplan 屬縣縣縣 · 縣的縣縣 · 縣，縣縣

 swap 屬縣縣縣 · 縣的縣縣 · 縣縣縣縣

 flip 屬縣縣縣 · 縣的縣縣 · 縣縣縣縣

 cut 屬的s的 · ，的os · ，的ss

### B8902 屬，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|，|，|，|1 1 1 1
2|中國西北地區一個|，|，|，|，|1 1 1 1
3|重要的城市，位于|，|，|，|，|2 1 1 1

 offplan 屬、，為 · 漢1，為 · 甘肃省、，為

 swap 屬，，， · ，，，， · ，，，，

 flip 屬，，， · ，，，， · ，，，，

 cut 屬，，， · ，，，， · ，，，，

### C8901 屬，，縣名，，19，，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|，|，|縣|2 2 2 2
2|中國西北地區一個|名|，|，|1|2 2 2 2
3|重要的城市，位于|9|，|，|2|2 2 2 2

 offplan 屬縣，報 · 縣縣，報 · 縣，報報

 swap 屬，，縣 · 治，，1 · 9，，2

 flip 屬，，縣 · 名，，1 · 9，，2

 cut 屬，，， · ，，，， · ，，，，

### C8902 屬、市，是，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|、|市|，|1 1 1 1
2|中國西北地區一個|是|，|，|，|1 1 1 1
3|重要的城市，位于|，|，|，|，|1 1 1 1

 offplan 屬，市， · 是，，， · ，，，，

 swap 屬、市， · 是，，， · ，，，，

 flip 屬、市， · 是，，， · ，，，，

 cut 屬，，， · ，為，， · ，，，，

### D8901 屬，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|，|，|，|1 1 1 1
2|中國西北地區一個|，|，|，|，|1 1 1 1
3|重要的城市，位于|，|，|，|，|1 1 1 1

 offplan 屬縣縣， · 位于，，， · ，東，，

 swap 屬，，， · ，，，， · ，，，，

 flip 屬，，， · ，，，， · ，，，，

 cut 屬，，， · ，，，， · ，，，,

### D8902 屬縣，，是縣，，是縣，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|縣|，|，|1 1 1 1
2|中國西北地區一個|是|縣|，|，|1 1 1 1
3|重要的城市，位于|是|縣|，|，|1 1 1 1

 offplan 屬師，， · 字，1， · 1，1，

 swap 屬縣，， · 是縣，， · 縣縣，，

 flip 屬縣，， · 是縣，， · 是縣，，

 cut 屬，，， · ，，，， · ，，，，

### E8901 屬，的的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|，|的|的|4 3 4 3
2|中國西北地區一個|，|，|，|，|3 3 3 3
3|重要的城市，位于|，|，|，|，|3 3 3 3

 offplan 屬縣市縣 · 長，縣， · 1，，，

 swap 屬，的的 · ，，，， · ，，，，

 flip 屬，的的 · ，，，， · ，，，，

 cut 屬，，， · ，，，， · ，，，，

### E8902 屬縣省，，縣人縣長，人縣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|屬市，是|屬|縣|省|，|3 1 1 1
2|中國西北地區一個|，|縣|人|縣|3 1 1 1
3|重要的城市，位于|長|，|人|縣|3 1 1 1

 offplan 屬縣市縣 · 級，中國縣 · 級，縣縣

 swap 屬縣省， · ，縣人縣 · 長長人縣

 flip 屬縣省， · ，縣人縣 · 長長人縣

 cut 屬縣省人 · ，，省人 · ，，.,

## 154 train-s381 

输入 巴納德星系在1881年由美籍天文學家愛 

原生 德華·巴纳德（Edward␠Barnard）發現 

原文 德華·愛默生·巴納德發現，

### A8901 德（的的（，，，，），） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|（|的|的|3 4 4 3
2|纳德（Edward|（|，|，|，|3 4 4 3
3|␠Barnard）發現|，|）|，|）|4 3 4 4

 offplan 德和的是 · 哪，，的 · ，星，，

 swap 德（的的 · 著作，，研究 · 了，，，

 cut 德明的的 · 著作天文星星 · 系␠ra的的

### A8902 德␠查斯查德发现1查德，，星 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|␠查|斯|查|2 1 3 1
2|纳德（Edward|德|发现|1|查|2 3 3 3
3|␠Barnard）發現|德|，|，|星|3 3 2 3

 offplan 德␠查斯爱 · 德发现（， · 1））8

 swap 德␠查哈查 · （（1查 · ））哈）

 cut 德.斯es · on.在星 · 表␠的的系

### B8901 德到克天文学的，天文学的他天 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|到|克|天|3 3 1 1
2|纳德（Edward|文学|的|，|天|3 3 1 1
3|␠Barnard）發現|文学|的|他|天|3 1 1 1

 offplan 德·命名爱 · 德。，爱 · 德的星行星

 swap 德到克天 · 文学的，天 · 文学的，天

 flip 德到克天 · 文学的，天 · 文学的，天

 cut 德到o星 · 系到o星 · 系到o星

### B8902 德格，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|格|，|，|2 2 1 2
2|纳德（Edward|，|，|，|，|2 1 1 1
3|␠Barnard）發現|，|，|，|，|2 1 1 1

 offplan 德德布命名 · ，它，它 · ，，，是

 swap 德格，， · ，，，， · ，，，，

 flip 德格，， · ，，，， · ，，，，

 cut 德，，， · ，，，， · ，，，，

### C8901 德布，發現，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|布|，|發現|2 2 2 2
2|纳德（Edward|，|，|，|，|2 2 2 2
3|␠Barnard）發現|，|，|，|，|2 2 2 2

 offplan 德·发现美国 · ，，，行星 · ，，，，

 swap 德布，發現 · ，，，， · ，，，，

 flip 德布，發現 · ，，，， · ，，，，

 cut 德布，， · ，，，， · ，，，，

### C8902 德斯和發現，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|斯|和|發現|1 1 1 1
2|纳德（Edward|，|，|，|，|1 1 1 1
3|␠Barnard）發現|，|，|，|，|1 1 1 1

 offplan 德德和发现 · 。在，， · ，1，，

 swap 德斯和發現 · ，，，， · ，，，，

 flip 德斯和發現 · ，，，， · ，，，，

 cut 德斯斯發現 · ，，星星 · 系的星星

### D8901 德，天天學，，的發現，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|，|天|天|1 1 1 1
2|纳德（Edward|學|，|，|的|1 1 1 1
3|␠Barnard）發現|發現|，|，|，|1 1 1 1

 offplan 德·查查 · 德（查和 · 德查））

 swap 德，天天 · 文学著天的 · 發現，，，

 flip 德，天天 · 學，，的 · 發現，，，

 cut 德·布， · 發現，，， · ，，，,

### D8902 德德，德··，，發現德，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|德|，|德|1 1 1 1
2|纳德（Edward|·|·|，|，|1 1 1 1
3|␠Barnard）發現|發現|德|，|，|1 1 1 1

 offplan 德德德德 · ·布，（ · （星，，

 swap 德德，德 · ·伯，， · 發現發現，，

 flip 德德，德 · ·布，， · 發現德，，

 cut 德斯.. · .斯.. · .布..

### E8901 德的的天體，的，，，的天 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|的|的|天|3 3 3 3
2|纳德（Edward|體|，|的|，|3 3 4 3
3|␠Barnard）發現|，|，|的|天|4 3 4 3

 offplan 德所巴發現 · ，，，， · ，，，，

 swap 德的的天 · 體，的， · ，，的天

 flip 德的的天 · 體，的， · ，，的天

 cut 德和的的 · 發現，的an · ，，，，

### E8902 德克斯斯·天.天提出星天天 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|德華·巴|德|克|斯|斯|3 1 1 1
2|纳德（Edward|·|天|.|天|3 1 1 1
3|␠Barnard）發現|提出|星|天|天|1 1 1 1

 offplan 德德.哈 · 蒂德斯天 · 國的1的

 swap 德克斯斯 · ·天.天 · 提出星天天

 flip 德克斯斯 · ·天.天 · 提出星天天

 cut 德斯斯斯 · ·斯斯斯 · 星星斯星

## 155 train-s2093 

输入 蘇聯和帝國各地起義不斷，必須派遣軍隊鎮壓，同時 

原生 ，軍隊的訓練和武器的更新也成為了 

原文 ，兩個戰敗國之間的緊張情勢，

### A8901 ，要求，，，軍，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|要求|，|，|4 4 4 4
2|訓練和武器的|，|軍|，|，|4 4 4 4
3|更新也成為了|，|，|，|，|4 4 4 4

 offplan 也要軍，要 · 軍軍，進行 · 軍控制，在

 swap ，要求，， · ，軍，， · ，，，，

 cut ，␠�軍軍 · 隊␠�軍的 · 軍␠�軍軍

### A8902 ，軍，軍隊也，則是，，軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|軍|，|軍|2 2 2 2
2|訓練和武器的|隊|也|，|則|2 2 2 2
3|更新也成為了|是|，|，|軍|2 2 2 2

 offplan ，軍軍軍 · 隊也，也 · 必須，，軍

 swap ，軍，軍 · 隊，，則 · 是，，軍

 cut ，，，軍 · 隊也，軍 · 隊，，軍

### B8901 ，到軍將軍到軍將軍的軍將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|到|軍|將|2 2 2 1
2|訓練和武器的|軍|到|軍|將|3 2 1 1
3|更新也成為了|軍|的|軍|將|3 2 1 1

 offplan ，帝軍政府 · 也的軍政府 · 也的，政府

 swap ，到軍將 · 軍到軍將 · 軍的軍將

 flip ，到軍將 · 軍到軍將 · 軍的軍將

 cut ，到o將 · 軍到oo · ，到oo

### B8902 ，，，政府也軍，政府軍，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|，|，|政府|2 1 1 1
2|訓練和武器的|也|軍|，|政府|2 1 1 1
3|更新也成為了|軍|，|，|，|2 1 1 1

 offplan 要軍要要求 · ，軍，並 · 要軍要並

 swap ，，，政府 · 也軍，政府 · 軍，，，

 flip ，，，政府 · 也軍，政府 · 軍，，，

 cut ，，，軍 · 隊，，軍 · 隊，，軍

### C8901 ，軍，軍隊，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|軍|，|軍|2 2 2 2
2|訓練和武器的|隊|，|，|，|2 2 2 2
3|更新也成為了|，|，|，|，|2 2 2 2

 offplan 要軍要求國 · 民，，國 · 民，，要求

 swap ，軍，軍 · 隊，，， · ，，，，

 flip ，軍，軍 · 隊，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### C8902 ，則軍則有需要，，，軍，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|則|軍|則|1 1 1 1
2|訓練和武器的|有|需要|，|，|1 1 1 1
3|更新也成為了|，|軍|，|，|1 1 1 1

 offplan ，又軍也 · 必須要，， · ，軍，，

 swap ，則軍則 · 必須會，、 · ，，，，

 flip ，則軍則 · 民要，， · ，，，，

 cut ，會國也 · 要求會軍， · 以會，，

### D8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|，|，|，|1 1 1 1
2|訓練和武器的|，|，|，|，|1 1 1 1
3|更新也成為了|，|，|，|，|1 1 1 1

 offplan ，要求也並 · 要求要求，並 · 要求要求要求要求

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，, · ，，，,

### D8902 也要帝，也必須，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|也要|帝|，|也|1 1 1 1
2|訓練和武器的|必須|，|，|，|1 1 1 1
3|更新也成為了|，|，|，|，|1 1 1 1

 offplan 也要軍，也 · 必須，，， · ，，，，

 swap 也要帝，也 · 必須，，， · ，，，，

 flip 也要帝，也 · 必須，，， · ，，，，

 cut 也要國，也 · 必須，，， · ，，，，

### E8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|，|，|，|4 4 4 4
2|訓練和武器的|，|，|，|，|4 4 4 4
3|更新也成為了|，|，|，|，|4 4 4 4

 offplan 也要軍軍， · 以，軍， · 軍，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，和， · 也，，， · ，，，，

### E8902 ，軍軍軍隊軍軍，必須軍軍軍 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，軍隊的|，|軍|軍|軍|3 3 1 3
2|訓練和武器的|隊|軍|軍|，|3 3 1 3
3|更新也成為了|必須|軍|軍|軍|3 3 1 3

 offplan ，軍軍軍 · 隊，軍， · 軍軍軍軍

 swap ，軍軍軍 · 隊軍軍， · 必須軍軍軍

 flip ，軍軍軍 · 隊軍軍， · 必須軍軍軍

 cut ，␠thee軍 · 隊軍軍軍 · 隊軍軍軍

## 156 train-s388 

输入 巴諾書店是某個兒童暑期閱讀項目的贊助 

原生 商，其主要業務是為兒童提供書籍和 

原文 商，每年把200萬冊書交到

### A8901 商。。在這個期間中的每個，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|。|。|在|4 4 4 3
2|業務是為兒童|這個|期間|中|的|3 4 4 4
3|提供書籍和|每個|，|，|，|4 4 4 4

 offplan 商店，， · 在於，， · ，推出，，

 swap 商。，， · ，，，， · ，，，，

 cut 商助。， · 該␠，， · ，␠，，

### A8902 商品牌，出版了書，書的，，該 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|品牌|，|出版|2 3 2 2
2|業務是為兒童|了|書|，|書|2 1 2 2
3|提供書籍和|的|，|，|該|2 2 2 2

 offplan 商公司，出版 · 了，，兒童 · 讀book，書

 swap 商品牌，出版 · 了書，書 · 名，，書

 cut 商，,諾 · 巴books,諾 · 巴books,諾

### B8901 商公司出版社出版社。的書出版社。。書出版社 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|公司|出版社|出版社|3 3 3 3
2|業務是為兒童|。|的|書|出版社|3 3 1 3
3|提供書籍和|。|。|書|出版社|3 3 1 3

 offplan 商公司下列書 · 店的哪書 · 店?書書

 swap 商公司出版社出版社 · 。的書出版社 · 。。書出版社

 flip 商公司出版社出版社 · 。的書出版社 · 。。書出版社

 cut 商的o書 · 店的o書 · ，的o書

### B8902 商，，出版社的，，，，，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|，|，|出版社|1 1 1 1
2|業務是為兒童|的|，|，|，|2 1 1 1
3|提供書籍和|，|，|，|為|2 1 1 1

 offplan 商，↵↵為 · 其兒童提供提供 · 豐富的書的

 swap 商，，出版社 · 的，，， · ，，，為

 flip 商，，出版社 · 的，，， · ，，，為

 cut 商,，, · ,,,, · ,,,,

### C8901 商，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|，|，|，|2 2 2 2
2|業務是為兒童|，|，|，|，|2 2 2 2
3|提供書籍和|，|，|，|，|2 2 2 2

 offplan 商，出版社出版社 · 的為，出版 · 商的，出版

 swap 商，，， · ，，，， · ，，，，

 flip 商，，， · ，，，， · ，，，，

 cut 商，，， · ，，，， · ，，，，

### C8902 商提供，，為書，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|提供|，|，|1 1 1 1
2|業務是為兒童|為|書|，|，|1 1 1 1
3|提供書籍和|，|，|，|，|1 1 1 1

 offplan 商出版，， · 在2，， · 年年，，

 swap 商提供，， · 該書，， · ，為，，

 flip 商提供，， · 在書，， · ，，，，

 cut 商，，， · ，，，， · ，，，，

### D8901 商書，，該，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|書|，|，|1 1 1 1
2|業務是為兒童|該|，|，|，|1 1 1 1
3|提供書籍和|，|，|，|，|1 1 1 1

 offplan 商店，。 · 該，該並 · 提供提供該並

 swap 商書，， · 該，，， · ，，，，

 flip 商書，， · 該，，， · ，，，，

 cut 商書，， · 在，，， · ，，，，

### D8902 商書，，該書，，是，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|書|，|，|4 1 1 1
2|業務是為兒童|該|書|，|，|1 1 1 1
3|提供書籍和|是|，|，|，|1 1 1 1

 offplan 商書，， · 該書，， · 的，，，

 swap 商書，， · 該書，， · 是，，，

 flip 商書，， · 該書，， · 是書，，

 cut 商書,的 · 書書,, · 書書,,

### E8901 商。的的確，的，他，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|。|的|的|3 3 3 3
2|業務是為兒童|確|，|的|，|3 3 3 1
3|提供書籍和|他|，|的|，|4 3 3 1

 offplan 商書店， · 其出版出版， · 並書出版，

 swap 商。的的 · 確，的， · 的，的，

 flip 商。的的 · 確，的， · 的，的，

 cut 商，的。 · 。,的。 · ,,的,

### E8902 商書e書店為e一個書書e書 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|商，其主要|商|書|e|書|3 1 1 1
2|業務是為兒童|店|為|e|一個|1 1 1 1
3|提供書籍和|書|書|e|書|1 1 1 1

 offplan 商書e書 · 店。e。 · 2總e書

 swap 商書e書 · 店為e一個 · 書閱讀e書

 flip 商書e書 · 店為e一個 · 書了e書

 cut 商ee書 · 店eee · 出版eee

## 157 train-s436 

输入 此傳統應該是在公元6世紀由聖人商羯羅開創，表面上是為了停止寺廟中很普遍的人 

原生 體化，但其實是為了防止人體化後 

原文 祭，實際上是通過鼓勵文化交流使大

### A8901 體，，而實際成為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|，|，|而|4 4 4 4
2|其實是為了防止|實際|成為|，|，|4 4 4 4
3|人體化後|，|，|，|，|4 4 4 4

 offplan 體，，而 · 實際出，的 · 目的是，，，

 swap 體，，而 · 實際成為，， · ，，，，

 cut 體，，， · ，，，， · ，␠�，，

### A8902 體崇拜，而轉則在卻是中，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|崇拜|，|而|2 2 2 2
2|其實是為了防止|轉|則|在|卻|2 2 2 2
3|人體化後|是|中|，|為|2 2 2 2

 offplan 體崇拜法會 · ，，，， · ，，在法

 swap 體崇拜，而 · 轉則，卻 · 是為為為

 cut 體，的人 · 體，，人 · 體，，人

### B8901 類到後的行為，後後的的後後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|類|到|後|的|3 1 1 1
2|其實是為了防止|行為|，|後|後|3 1 1 1
3|人體化後|的|的|後|後|1 1 1 1

 offplan 類，，人 · 間，以人 · 為，以，

 swap 類到後的 · 行為，後後 · 的的後後

 flip 類到後的 · 行為，後後 · 的的後後

 cut 類的os · ，的oo · ，的oo

### B8902 體，，為人，，為物，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|，|，|為|2 1 1 1
2|其實是為了防止|人|，|，|為|1 1 1 1
3|人體化後|物|，|，|為|1 1 1 1

 offplan 體、的而 · 設的的為 · ，，，為

 swap 體，，為 · 人，，為 · 物，，為

 flip 體，，為 · 人，，為 · 物，，為

 cut 體，，， · ，，，， · ，，，，

### C8901 類，，而以後，後，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|類|，|，|而|2 2 2 2
2|其實是為了防止|以|後|，|後|2 2 2 2
3|人體化後|，|，|，|，|2 2 2 2

 offplan 體�，而 · 轉以的當時 · 的的的一種

 swap 體，，而 · 以後，後 · ，，，，

 flip 體，，而 · 以後，後 · ，，，，

 cut 體，，， · ，，，， · ，，，，

### C8902 體，，，，是，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|，|，|，|1 1 1 1
2|其實是為了防止|，|是|，|，|1 1 1 1
3|人體化後|，|，|，|，|1 1 1 1

 offplan 體，，， · ，但，， · ，法，的

 swap 體，，， · ，是，， · ，，，，

 flip 體，，， · ，是，， · ，，，，

 cut 體子，， · 而為，的 · ，，，，

### D8901 體，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|，|，|，|1 1 1 1
2|其實是為了防止|，|，|，|，|1 1 1 1
3|人體化後|，|，|，|，|1 1 1 1

 offplan 體，，而 · 實際造成，， · ，影響，，

 swap 體，，， · ，，，， · ，，，，

 flip 體，，， · ，，，， · ，，，，

 cut 體，，， · ，，，， · ，，，，

### D8902 間，，，而，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|間|，|，|，|1 1 1 1
2|其實是為了防止|而|，|，|，|1 1 1 1
3|人體化後|，|，|，|，|1 1 1 1

 offplan 體的，， · 而而，， · ，，，，

 swap 間，，， · 而，，， · ，，，，

 flip 間，，， · 而，，， · ，，，，

 cut 間，，的 · 的，，， · 的，，，

### E8901 體，，的不，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|，|，|的|3 4 4 4
2|其實是為了防止|不|，|，|，|4 3 4 4
3|人體化後|，|，|，|，|3 3 4 1

 offplan 體，，、 · ，的的不 · 適，，，

 swap 體，，的 · 不，，， · ，，，，

 flip 體，，的 · 不，，， · ，，，，

 cut 體，，， · ，，，， · ，，，，

### E8902 體，在，在「在，的「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|體化，但|體|，|在|，|3 1 1 3
2|其實是為了防止|在|「|在|，|3 3 1 3
3|人體化後|的|「|「|「|3 3 1 3

 offplan 體，ra的 · 不，ra， · ra，ra，

 swap 體，在， · 在「在， · 的「「「

 flip 體，在， · 在「在， · 的「「「

 cut 體，e， · 但，e的 · 實ee是

## 158 train-s1850 

输入 愛爾蘭大飢荒是一場發生於18 

原生 45年的一場大飢荒，當時的 

原文 45年至1852年間的飢

### A8901 43的183，，在以，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|3|的|1|3 4 4 4
2|場大飢|8|3|，|，|3 4 4 4
3|荒，當時的|在|以|，|，|4 4 4 4

 offplan 47的年 · 間，，， · 的是，的

 swap 43的1 · 80，， · 由以，，

 cut 4␠的的 · 全球␠b,， · 由␠b為的

### A8902 47於8月月後8月的於的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|7|於|8|2 2 2 2
2|場大飢|月|月|後|8|2 2 2 2
3|荒，當時的|月|的|於|的|2 2 2 2

 offplan 47於8 · 月月後8 · 月的後8

 swap 4811 · 年的於1 · 8年於大

 cut 4年的年 · 間大,中 · 華.,的

### B8901 48的大�的英國大�到英國大 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|8|的|大|3 3 1 3
2|場大飢|�|的|英國|大|3 3 3 3
3|荒，當時的|�|到|英國|大|3 3 3 3

 offplan 42年年 · ，的期間數 · 量的，數

 swap 48的大 · �的英國大 · �到英國大

 flip 48的大 · �的英國大 · �到英國大

 cut 4的o的 · 災的o為 · ，的oo

### B8902 481，年，，，在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|8|1|，|2 1 1 1
2|場大飢|年|，|，|，|2 1 1 1
3|荒，當時的|在|，|，|，|2 1 1 1

 offplan 4811 · 年後年大 · �的1的

 swap 481， · 年，，， · ，，，，

 flip 481， · 年，，， · 在，，，

 cut 411大 · 西洋，，的 · 的，，大

### C8901 48的18年，大�，大後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|8|的|1|2 2 2 2
2|場大飢|8|年|，|大|2 2 2 2
3|荒，當時的|�|，|大|後|2 2 2 2

 offplan 4年的1 · 0年年大 · �造成農大

 swap 48的1 · 8，，大 · �，大後

 flip 48的1 · 8年，大 · �，大後

 cut 41的的 · 場，，， · 當時，，，

### C8902 4，，，，大，，，，，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|，|，|，|1 1 1 1
2|場大飢|，|大|，|，|1 1 1 1
3|荒，當時的|，|，|，|的|1 1 1 1

 offplan 4後的， · 由大，， · ，法和，

 swap 4，，， · ，大，， · ，，，的

 flip 4，，， · ，大，， · ，，，的

 cut 4年年， · 大克大大 · �斯（的

### D8901 4811年的的的災，，大 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|8|1|1|1 1 1 1
2|場大飢|年|的|的|的|1 1 1 1
3|荒，當時的|災|，|，|大|1 1 1 1

 offplan 481的 · 嚴重災大大 · �，，，

 swap 4811 · 年的的的 · 災，，大

 flip 4811 · 年的的的 · 災，，大

 cut 41年的 · 全球，，， · ，，，，

### D8902 4811年後，，當時爱尔兰，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|8|1|1|1 1 1 1
2|場大飢|年|後|，|，|1 1 1 1
3|荒，當時的|當時|爱尔兰|，|，|1 1 1 1

 offplan 4811 · 年後1， · 當時爱尔兰1在

 swap 4811 · 年後，， · 當時爱尔兰，，

 flip 4811 · 年後，， · 當時爱尔兰，，

 cut 4年1. · 2的1的 · 場的,的

### E8901 411的年的的的災，，大 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|1|1|的|3 4 4 4
2|場大飢|年|的|的|的|4 4 4 4
3|荒，當時的|災|，|，|大|4 4 4 4

 offplan 411␠ · 1，的␠ · 1�大大

 swap 411的 · 年的的的 · 災，，大

 flip 411的 · 年的的的 · 災，，大

 cut 4的的的 · 災，，， · ，的的，

### E8902 481爱尔兰倫，大的�，的爱尔兰 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|45年的一|4|8|1|爱尔兰|1 1 1 3
2|場大飢|倫|，|大|的|3 1 1 1
3|荒，當時的|�|，|的|爱尔兰|3 1 1 3

 offplan 481的 · �災大大 · �，1，

 swap 481爱尔兰 · 大，大的 · �，大爱尔兰

 flip 481爱尔兰 · 倫，大大 · �，的爱尔兰

 cut 4年的的 · 爾，的大 · �災的大

## 159 train-s2440 

输入 江戶時代的立花氏作為柳川藩主並一直持續到明 

原生 治時代，立花氏的後裔在明治 

原文 治維新，在維新後被列為華族

### A8901 治，，188，的立立，藩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|，|，|1|3 4 4 4
2|花氏的後|8|8|，|的|3 4 4 4
3|裔在明治|立|立|，|藩|4 4 4 4

 offplan 治時代，1 · 88，的 · 立藩，，

 swap 治，，1 · 88，， · 立立，藩

 cut 治末,的 · 後,,, · 的,,,

### A8902 治，明7年後後7年，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|，|明|7|2 2 2 2
2|花氏的後|年|後|後|7|2 2 2 2
3|裔在明治|年|，|，|後|2 2 2 2

 offplan 治，明7 · 年後77 · 年後「7

 swap 治，明7 · 年後後7 · 年，，後

 cut 治,년後 · ，，,後 · 世.,の

### B8901 治的藩藩主到藩藩主的藩藩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|的|藩|藩|3 1 1 1
2|花氏的後|主|到|藩|藩|1 1 1 1
3|裔在明治|主|的|藩|藩|1 1 1 1

 offplan 治的時代明 · 治的後明 · 治，藩明

 swap 治的藩藩 · 主到藩藩 · 主的藩藩

 flip 治的藩藩 · 主到藩藩 · 主的藩藩

 cut 治的↵↵␠� · �↵↵o↵↵ · 明的oo

### B8902 治世世為藩，，為柳，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|世|世|為|2 1 1 1
2|花氏的後|藩|，|，|為|2 1 1 1
3|裔在明治|柳|，|，|為|2 1 1 1

 offplan 治u明明 · 治後1明 · 治的明明

 swap 治世世為 · 藩，，為 · 柳，，為

 flip 治世世為 · 藩，，為 · 柳，，為

 cut 治,,時代 · 的,,, · 立,,,

### C8901 治，，後期，，後期，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|，|，|後|2 2 2 2
2|花氏的後|期|，|，|後|2 2 2 2
3|裔在明治|期|，|，|，|2 2 2 2

 offplan 治時代，後 · 期藩藩後 · 的的，後

 swap 治，，後 · 期，，後 · 期，，，

 flip 治，，後 · 期，，後 · 期，，，

 cut 治，，後 · 期山，後 · 期，，後

### C8902 治，，，，成為，，，時代，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|，|，|，|1 1 1 1
2|花氏的後|，|成為|，|，|1 1 1 1
3|裔在明治|，|時代|，|，|1 1 1 1

 offplan 治後，， · 立時代了的 · 立部成為，

 swap 治，，， · ，成為，， · ，，，，

 flip 治，，， · ，成為，， · ，時代，，

 cut 治大，， · 立立的的 · 立為，，

### D8901 治，年，立藩，，立藩，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|，|年|，|1 1 1 1
2|花氏的後|立|藩|，|，|1 1 1 1
3|裔在明治|立|藩|，|，|1 1 1 1

 offplan 治，年␠ · 12␠␠ · 世␠�␠␠

 swap 治，年， · 立藩，， · 立藩，，

 flip 治，年， · 立藩，， · 立藩，，

 cut 治世，， · 立，，， · 立，，，

### D8902 治後，，立後，，立，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|後|，|，|1 1 1 1
2|花氏的後|立|後|，|，|1 1 1 1
3|裔在明治|立|，|，|，|1 1 1 1

 offplan 治後，， · 立立，在 · 立␠在，，

 swap 治後，， · 立後，， · 立，，，

 flip 治後，， · 立後，， · 立，，，

 cut 治世,, · 在在,, · 的的,,

### E8901 治，，後立，的藩主，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|，|，|後|3 4 4 4
2|花氏的後|立|，|的|藩|4 4 4 4
3|裔在明治|主|，|，|，|3 4 4 4

 offplan 治時代，藩 · 主，，藩 · 主，，藩

 swap 治，，後 · 立，的藩 · 主，，，

 flip 治，，後 · 立，的藩 · 主，，，

 cut 治，，， · ，，，， · ，，，，

### E8902 治後立藩。後立藩的了立藩 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|治時代，立|治|後|立|藩|3 1 1 3
2|花氏的後|。|後|立|藩|3 1 1 3
3|裔在明治|的|了|立|藩|3 1 1 3

 offplan 治時代2後 · ，立1立 · 花後立，

 swap 治時代立藩 · 。後立藩 · 的了立藩

 flip 治後立藩 · 。後立藩 · 的了立藩

 cut 治時代e立 · 花氏A立 · 花門e立

## 160 train-s3323 

输入 本郡擁有6,338間房屋單位，其 

原生 總建築面積為1,000,0 

原文 密度為每平方英里1間（每平方公里1

### A8901 總佔，面积為1為約1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|佔|，|面积|3 4 4 4
2|為1,0|為|1|為|約|4 4 4 4
3|00,0|1|，|，|，|4 4 4 3

 offplan 總面，數 · 量為，， · 其中總，是

 swap 總佔，面积 · 為為為， · 總佔，，

 cut 總長為為 · 1␠，， · 其中為為為

### A8902 總0數房屋單位單位數數量為房屋總 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|0|數|房屋|2 2 2 2
2|為1,0|單位|單位|數|數|2 2 2 2
3|00,0|量|為|房屋|總|2 2 2 2

 offplan 總0數0 · ,000 · 萬000

 swap 總0數0 · ,000 · 萬0單位0

 cut 總房屋,城 · 區房屋房屋城 · 鎮為房屋城

### B8901 總到房屋房屋單位1佔數為2佔佔 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|到|房屋|房屋|3 3 3 1
2|為1,0|單位|1|佔|數|3 3 3 1
3|00,0|為|2|佔|佔|3 3 1 1

 offplan 總數數數 · 為1約數 · ，，，數

 swap 總到房屋房屋 · 單位1佔數 · 為2佔佔

 flip 總到房屋房屋 · 單位1佔數 · 為2佔佔

 cut 總數as · 為到as · ，的as

### B8902 中，，為最大，，為第二，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|中|，|，|為|2 1 1 1
2|為1,0|最大|，|，|為|2 1 1 1
3|00,0|第二|，|，|為|2 1 1 1

 offplan 中數數建築 · 物的建築建築 · 物數建築建築

 swap 中，，為 · 最大，，為 · 第二，，為

 flip 中，，為 · 最大，，為 · 第二，，為

 cut 中為，， · ，，，， · ，，，，

### C8901 總，，建築面，，建築密度，，及 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|，|，|建築|2 2 2 2
2|為1,0|面|，|，|建築|2 2 2 2
3|00,0|密度|，|，|及|2 2 2 2

 offplan 總數數數 · 為約，為 · 數數2數

 swap 總，，建築 · 面，，建築 · 密度，，及

 flip 總，，建築 · 面，，建築 · 密度，，及

 cut 總i，為 · 數，，， · ，，，，

### C8902 總單位數數量1為，總單位，單位 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|單位|數|數|1 1 1 1
2|為1,0|量|1|為|，|1 1 1 1
3|00,0|總|單位|，|單位|1 1 1 1

 offplan 總面數數 · 為1為為 · ，，，，

 swap 總單位單位數 · 為為為， · 總單位單位單位

 flip 總面數共有 · 111， · 個2，，

 cut 總房數的 · 約為為， · 則郡的的

### D8901 總，，20，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|，|，|2|1 1 1 1
2|為1,0|0|，|，|，|1 1 1 1
3|00,0|，|，|，|，|1 1 1 1

 offplan 總數數␠ · 10␠␠ · 位萬␠␠

 swap 總，，2 · 0，，， · ，，，，

 flip 總，，2 · 0，，， · ，，，，

 cut 總，，, · ，，，, · ，，，,

### D8902 總，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|，|，|，|1 1 1 1
2|為1,0|，|，|，|，|1 1 1 1
3|00,0|，|，|，|，|1 1 1 1

 offplan 總數數數 · 量，，單位 · 數數，數

 swap 總，，， · ，，，， · ，，，，

 flip 總，，， · ，，，， · ，，，，

 cut 總為，的 · 1，，, · ，，，，

### E8901 總，，建築面，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|總|，|，|建築|3 3 3 1
2|為1,0|面|，|，|，|3 3 3 1
3|00,0|，|，|，|，|3 3 3 3

 offplan 總密度佔數 · 為，為為 · ，，1單位

 swap 總，，建築 · 面，，， · ，，，，

 flip 總，，建築 · 面，，， · ，，，，

 cut 總，，為 · 1，，， · ，，，，

### E8902 中數e數量單位e房屋單位數e數 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|總建築面積|中|數|e|數|3 3 1 3
2|為1,0|量|單位|e|房屋|3 3 1 3
3|00,0|單位|數|e|數|3 1 1 1

 offplan 中數e數 · 量單位e單位 · 的數e數

 swap 中數e數 · 量單位e房屋 · 單位數e數

 flip 中數e數 · 量單位e房屋 · 單位數e數

 cut 中房屋e為 · 1為e房 · 單位為e房

## 161 train-s409 

输入 他於1316年出生在布拉格，134 

原生 6年在布拉格逝世，享年57岁 

原文 6年當他父親去世時成為波希米亞

### A8901 61，的逝世成為，，在於於， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|1|，|的|3 4 4 4
2|格逝世，享|逝世|成為|，|，|3 4 4 4
3|年57岁|在|於|於|，|3 4 4 4

 offplan 6時，， · 1成為於， · 11，，

 swap 61，， · 17，而 · 他的他，，

 cut 6亡，， · 是␠�␠， · 他␠�␠，

### A8902 6，於他去世的1於1，，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|，|於|他|3 3 2 2
2|格逝世，享|去世|的|1|於|2 2 2 2
3|年57岁|1|，|，|1|2 2 2 2

 offplan 6，於7 · 月後年7 · 月後於7

 swap 6，於他 · 年，於於 · 他，的他

 cut 6，，人 · 名，，人 · 名，，人

### B8901 61他他於到後被封到他他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|1|他|他|1 1 4 1
2|格逝世，享|於|到|後|被|3 1 1 1
3|年57岁|封|到|他|他|3 1 1 1

 offplan 61他王 · ，的，， · ，，，，

 swap 61他他 · 於到後被 · 封到他他

 flip 61他他 · 於到後被 · 封到他他

 cut 6的他的 · 哥哥至o他的 · 父亲到o他的

### B8902 67，，1，1，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|7|，|，|2 1 2 2
2|格逝世，享|1|，|1|，|2 1 2 2
3|年57岁|1|，|，|，|2 2 2 2

 offplan 6711 · 年後，於 · 111於

 swap 67，， · 1，1， · 11，，

 flip 67，， · 1，1， · 1，，，

 cut 6，，， · ，，，， · ，，，，

### C8901 6，，後被，，後被，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|，|，|後|2 2 2 2
2|格逝世，享|被|，|，|後|2 2 2 2
3|年57岁|被|，|，|，|2 2 2 2

 offplan 6，他1 · 3，␠， · 1於11

 swap 6，，後 · 被，，後 · 被，，，

 flip 6，，後 · 被，，後 · 被，，，

 cut 6後，後 · 來，，， · ，，，，

### C8902 6年，，在出，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|年|，|，|1 1 1 1
2|格逝世，享|在|出|，|，|1 1 1 1
3|年57岁|，|，|，|，|1 1 1 1

 offplan 6年逝世， · 是后，， · 他他的，

 swap 6年，後 · 來為，， · 是伯，，

 flip 6年，， · 在去世，， · ，，，，

 cut 6於，， · 在斯於， · 於為，，

### D8901 6，，，11，，11，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|，|，|，|1 1 1 1
2|格逝世，享|1|1|，|，|1 1 1 1
3|年57岁|1|1|，|，|1 1 1 1

 offplan 6年11 · 月21而 · 死去世而而

 swap 6年11 · 月11， · 他他，，

 flip 6，，， · 11，， · 11，，

 cut 6年，， · 1，，， · 1，，，

### D8902 6年，13，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|年|，|1|1 1 1 1
2|格逝世，享|3|，|，|，|1 1 1 1
3|年57岁|1|，|，|，|1 1 1 1

 offplan 6年，1 · 3，，， · 1他，，

 swap 6年，1 · 3，，， · 1，，，

 flip 6年，1 · 3年，， · 1，，，

 cut 6年，1 · 3，，. · 1，，，

### E8901 6，的13，的，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|，|的|1|3 4 4 4
2|格逝世，享|3|，|的|，|3 4 4 3
3|年57岁|1|，|，|，|4 4 4 3

 offplan 6，，， · 於，，， · 於，，，

 swap 6，的1 · 3，的， · 1，，，

 flip 6，的1 · 3，的， · 1，，，

 cut 6，，， · 於，，， · 於，，，

### E8902 671他的逝世他在了1111 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|6年在布拉|6|7|1|他的|1 1 1 1
2|格逝世，享|逝世|他|在|了|3 1 1 1
3|年57岁|1|1|1|1|3 1 1 1

 offplan 671於 · 於斯ala斯 · 。後。，

 swap 671他的 · 逝世他在了 · 1111

 flip 671他的 · 逝世他在了 · 1111

 cut 6於，於 · 1j斯於 · 1於，於

## 162 train-s2243 

输入 在中山王墓出土了為數甚多精美的器物 

原生 ，其中最為精美的是（）。↵A. 

原文 ，而它們中間有不少具有鮮虞族特色的

### A8901 ，包括，而其中為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|包括|，|而|1 1 4 1
2|精美的是（|其中|為|，|，|4 4 4 4
3|）。↵A.|，|，|，|，|4 4 4 4

 offplan ，包括,, · ，器，, · ，,，,

 swap ，包括，而 · 其中器，的 · 造型特別，，

 cut ，␠�,， · ，␠�,的 · ，␠,，

### A8902 ，，，包括：、，墓室器，器 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|，|，|包括|2 1 2 3
2|精美的是（|：|、|，|墓|2 3 2 2
3|）。↵A.|室|器|，|器|2 3 2 2

 offplan ，，：， · ，，，器 · 的␠�，，

 swap ，，，包括 · ：、，墓 · 葬器，器

 cut ，，:王 · 墓，，墓 · 中vidence,墓

### B8901 ，的墓的出土，，墓的的出土墓 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|的|墓|的|3 1 1 1
2|精美的是（|出土|，|，|墓|3 1 1 1
3|）。↵A.|的|的|出土|墓|1 1 1 1

 offplan ，，，, · ，，，， · ，，，，

 swap ，的，的 · 出土，出土墓 · 葬的，墓

 flip ，的墓的 · 出土，，墓 · 的的出土墓

 cut ，的e的 · 墓金es · ，的es

### B8902 ，,，器物，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|,|，|器|1 2 1 1
2|精美的是（|物|，|，|，|2 1 1 1
3|）。↵A.|，|，|，|，|2 1 1 1

 offplan ，有↵↵但 · 有的↵↵但 · 其中出土有但

 swap ，,，器 · 物，，， · ，，，，

 flip ，,，器 · 物，，， · ，，，，

 cut ，,,器 · 物,,器 · 型,,器

### C8901 ，如,20，,21，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|如|,|2|2 2 2 2
2|精美的是（|0|，|,|2|2 2 2 2
3|）。↵A.|1|，|，|，|2 2 2 2

 offplan ，而,2 · 0，22 · 0，22

 swap ，其,後 · ，，,後 · ,,,,

 flip ，而,2 · 0，22 · ，，，，

 cut ，，,, · ,,,, · ,,,,

### C8902 ，包括，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|包括|，|，|1 1 1 1
2|精美的是（|，|，|，|，|1 1 1 1
3|）。↵A.|，|，|，|，|1 1 1 1

 offplan ，有、， · ，有、， · 有、，，

 swap ，包括，， · ，，，， · ，，，，

 flip ，包括，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8901 ，而，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|而|，|，|1 1 1 1
2|精美的是（|，|，|，|，|1 1 1 1
3|）。↵A.|，|，|，|，|1 1 1 1

 offplan ，包括包括而 · 外器金和 · 玉器金，

 swap ，而，， · ，，，， · ，，，，

 flip ，而，， · ，，，， · ，，，，

 cut ，，，, · ，，，, · ，，，,

### D8902 ，包括，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|包括|，|，|1 1 1 1
2|精美的是（|，|，|，|，|1 1 1 1
3|）。↵A.|，|，|，|，|1 1 1 1

 offplan ，包括，， · ，，，， · ，，，，

 swap ，包括，， · ，，，， · ，，，，

 flip ，包括，， · ，，，， · ，，，，

 cut ，，,, · ,，,, · ,,,,

### E8901 ，並，，為的，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|並|，|，|3 3 3 3
2|精美的是（|為|的|，|，|3 3 3 3
3|）。↵A.|為|，|，|，|3 3 3 3

 offplan ，如，， · ，器，， · ，器，，

 swap ，並，， · 為的，， · 為，，，

 flip ，並，， · 為的，， · 為，，，

 cut ，，，, · ，，，， · ，，，，

### E8902 ，包括1，2，1，2，1， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，其中最為|，|包括|1|，|3 1 1 1
2|精美的是（|2|，|1|，|3 1 1 1
3|）。↵A.|2|，|1|，|3 1 1 1

 offplan ，包括,, · 等，,, · 等，1,

 swap ，包括1， · 2，1， · 2，1，

 flip ，包括1， · 2，1， · 2，1，

 cut ，,., · ,,,, · ,,,,

## 163 train-s2513 

输入 它的收斂速度比標準版本更快，但是對複 

原生 雜的應用程序來說，它可能會導致性能下降。 

原文 雜問題，比標準版本更容易陷入局部優值點

### A8901 雜，的的應用，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|，|的|的|3 4 4 4
2|來說，它可能會|應用|，|，|，|3 4 4 4
3|導致性能下降。|，|，|，|，|4 4 4 4

 offplan 雜的的的 · 應用，，任務 · 的，，，

 swap 雜的，的 · 應用，，， · ，，，，

 cut 雜的的的 · 應用␠�，的 · 的␠�␠的

### A8902 雜␠的來說␠速度還收速度較␠slower更快比 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|␠的|來說|␠|2 2 2 2
2|來說，它可能會|速度|還|收|速度|2 2 2 2
3|導致性能下降。|較|␠slower|更快|比|2 3 2 2

 offplan 雜␠的來說器 · 來說的，器 · 的␠�收器

 swap 雜␠的來說␠ · 速度還收性能 · 較測，比

 cut 雜␠的，的 · 高␠的,的 · 應用␠�,的

### B8901 雜的的數位的後數位的需要數 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|的|的|數|3 1 1 1
2|來說，它可能會|位|的|後|數|3 1 1 1
3|導致性能下降。|位|的|需要|數|3 1 1 1

 offplan 雜的性能來說 · ，不性能還 · 比。在會

 swap 雜的的數 · 位的後數 · 位的需要數

 flip 雜的的數 · 位的後數 · 位的需要數

 cut 雜的o␠the · ，的oo · 的的oo

### B8902 雜，，為的，，，，版本，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|，|，|為|2 1 1 1
2|來說，它可能會|的|，|，|，|2 1 1 1
3|導致性能下降。|，|版本|，|，|2 1 1 1

 offplan 雜的的並 · 行n，␠� · �版本␠並

 swap 雜，，為 · 的，，， · ，，，，

 flip 雜，，為 · 的，，， · ，版本，，

 cut 雜，，， · ，，，， · ，，，，

### C8901 雜，的無的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|，|的|無|2 2 2 2
2|來說，它可能會|的|，|，|，|2 2 2 2
3|導致性能下降。|，|，|，|，|2 2 2 2

 offplan 雜的的進行 · 處理測，時 · 效，，的

 swap 雜，，無 · 的，，， · ，，，，

 flip 雜，的， · 的，，， · ，，，，

 cut 雜，，， · ，，，， · ，，，，

### C8902 雜的，來說，速度，，比會，標準 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|的|，|來說|1 1 1 1
2|來說，它可能會|，|速度|，|，|1 1 1 1
3|導致性能下降。|比|會|，|標準|3 1 1 1

 offplan 雜成本器來說 · ，需要，， · ，更，，

 swap 雜的，來說 · ，更，， · ，，，，

 flip 雜的，來說 · ，速度，， · 是比，，

 cut 雜的的的 · 應用會，， · ，會的的

### D8901 雜的，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|的|，|，|1 1 1 1
2|來說，它可能會|，|，|，|，|1 1 1 1
3|導致性能下降。|，|，|，|，|1 1 1 1

 offplan 雜的，的 · 任務，和， · 的，，，

 swap 雜的，， · ，，，， · ，，，，

 flip 雜的，， · ，，，， · ，，，，

 cut 雜，，， · ，，，， · ，，，，

### D8902 雜器，，，器，，器，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|器|，|，|4 1 1 1
2|來說，它可能會|，|器|，|，|1 1 1 1
3|導致性能下降。|器|，|，|，|1 1 1 1

 offplan 雜的的而言 · ，它，， · ，，，，

 swap 雜器，， · ，器，， · 器，，，

 flip 雜器，， · ，器，， · 器，，，

 cut 雜的，的 · 任務，，的 · 收，，，

### E8901 雜的的版本，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|的|的|版本|3 3 4 3
2|來說，它可能會|，|，|，|，|4 4 4 1
3|導致性能下降。|，|，|，|，|4 3 4 1

 offplan 雜的性能進行 · 了處理，處理 · 速度的，的

 swap 雜的的版本 · ，，，， · ，，，，

 flip 雜的的版本 · ，，，， · ，，，，

 cut 雜的的和 · 高的的的 · 應用的的，

### E8902 雜速度的更慢更速度更慢更速度更 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|雜的應用程序|雜|速度|的|更|3 1 1 3
2|來說，它可能會|慢|更|速度|更|3 3 1 3
3|導致性能下降。|慢|更|速度|更|3 3 1 1

 offplan 雜器c來說 · ，速度速度速度 · 速度更快c␠slower

 swap 雜速度的更 · 慢更速度更 · 慢更速度更

 flip 雜速度的更 · 慢更速度更 · 慢更速度更

 cut 雜的e更 · 不更e更 · 。。e。

## 164 train-s2633 

输入 他在1970年的NBA選秀中第 

原生 10選中，成為了美國職業籃 

原文 6輪第2順位被舊金山勇士選中

### A8901 1選，選中為，，，從，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|選|，|選|4 4 4 4
2|，成為了美國|中|為|，|，|4 4 4 4
3|職業籃|，|從|，|，|3 4 4 4

 offplan 1選，選 · 中為為， · 選成為，，

 swap 1選，選 · 中為為， · 選為，，

 cut 1␠␠， · 他␠␠， · ␠␠␠，

### A8902 1位選排名第1位2第2，第第 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|位|選|排名第|3 3 2 2
2|，成為了美國|1|位|2|第|3 3 2 3
3|職業籃|2|，|第|第|3 3 2 2

 offplan 1位位1 · 號位位7 · 位位位7

 swap 1位選排名第 · 選，2位 · 選選選2

 cut 1位1人 · ，，,後 · 來N,後

### B8901 12被被選到選選，到選選 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|2|被|被|3 3 3 3
2|，成為了美國|選|到|選|選|3 3 3 3
3|職業籃|，|到|選|選|3 3 3 3

 offplan 12排名第， · 他。選被 · 選選選選

 swap 12被被 · 選到選選 · ，到選選

 flip 12被被 · 選到選魔术 · ，，，魔术

 cut 1到ey · 選到es · ，，ee

### B8902 11，，1，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|1|，|，|2 2 2 2
2|，成為了美國|1|，|，|，|2 1 2 1
3|職業籃|1|，|，|，|2 1 2 1

 offplan 1位位排名第 · 12位排名第 · 111在

 swap 11，， · 1，，， · 1，，，

 flip 11，， · 1，，， · 1，，，

 cut 1，，， · ，，，， · ，，，，

### C8901 10，選中，，後在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|0|，|選|2 2 2 2
2|，成為了美國|中|，|，|後|2 2 2 2
3|職業籃|在|，|，|，|2 2 2 2

 offplan 11被第 · 1队选选 · 中，，，

 swap 10，選 · 中，，後 · 在，，，

 flip 10，選 · 中，，後 · 在，，，

 cut 11，， · 在，，， · ，，，，

### C8902 11，，被2了，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|1|，|，|1 1 1 1
2|，成為了美國|被|2|了|，|3 1 1 1
3|職業籃|，|，|，|，|1 1 1 1

 offplan 112， · 選選，， · 他選，，

 swap 11，， · 被2了， · ，，，，

 flip 11，， · 選2，， · ，了，，

 cut 1球，， · 在球，， · ，球，，

### D8901 11，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|1|，|，|1 1 1 1
2|，成為了美國|在|，|，|，|1 1 1 1
3|職業籃|，|，|，|，|1 1 1 1

 offplan 1位，被 · 選選選選 · 選，，，

 swap 11，， · 在，，， · ，，，，

 flip 11，， · 在，，， · ，，，，

 cut 1位，， · 在，，, · ，，，,

### D8902 1位11號，，選中，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|位|1|1|1 1 1 1
2|，成為了美國|號|，|，|選|1 1 1 1
3|職業籃|中|，|，|，|1 1 1 1

 offplan 1位1選 · 中被，， · 他但，，

 swap 1位11 · 號，，選 · 中選，，

 flip 1位11 · 號，，選 · 中，，，

 cut 1選1. · 0，，的 · 選，，，

### E8901 1，被被選的，的選，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|，|被|被|3 3 4 3
2|，成為了美國|選|的|，|的|4 3 4 3
3|職業籃|選|，|，|他|3 3 4 3

 offplan 1，被選 · 為選選， · 並，選，

 swap 1，被被 · 選的，的 · 選，，他

 flip 1，被被 · 選的，的 · 選，，他

 cut 1，的了 · 選，，， · ，，，，

### E8902 1了在位，了在了，在了了 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|10選中|1|了|在|位|1 1 1 1
2|，成為了美國|，|了|在|了|1 1 1 1
3|職業籃|，|在|了|了|1 1 1 1

 offplan 1選2選 · 中選,選 · 中為,選

 swap 1了在位 · ，了在了 · ，在了了

 flip 1了在位 · ，了在了 · ，在了了

 cut 1位在選 · 選␠the,␠the · 選選,␠the

## 165 train-s3343 

输入 學校的學聯擁有150多個俱樂部和 

原生 200多個社团，其中不乏一些具有國際 

原文 社團組織，可以滿足體育和文化等方面的各種

### A8901 2，，，的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|，|，|，|4 4 4 4
2|個社团，其中|的|，|，|，|4 4 4 4
3|不乏一些具有國際|，|，|，|，|4 4 4 4

 offplan 數，，， · ，為，， · ，，，，

 swap 2，，， · ，，，， · ，，，，

 cut 1樂,， · 其中屬的的 · 樂為是樂

### A8902 數個1個學，2學生組組，學生 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|數|個|1|個|2 2 2 2
2|個社团，其中|學|，|2|學生|2 2 2 2
3|不乏一些具有國際|組|組|，|學生|2 2 2 2

 offplan 2，1個 · 學␠的個 · 學學，學

 swap 數個1個 · 學，的合唱 · 團樂合唱合唱

 cut 2，,樂 · 團，,樂 · 團，，樂

### B8901 2的學生數量2學生數量的學生數 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|的|學生|數|3 3 1 3
2|個社团，其中|量|2|學生|數|3 3 1 1
3|不乏一些具有國際|量|的|學生|數|3 3 1 1

 offplan 2的組數 · ，的，數 · 學學學數

 swap 2的學生數 · ，2學生數 · 量的學生數

 flip 2的學生數 · 量2學生數 · 量的學生數

 cut 2的os · ,，os · 的的os

### B8902 1，，為的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|1|，|，|為|2 1 1 1
2|個社团，其中|的|，|，|，|2 1 1 1
3|不乏一些具有國際|，|，|，|，|2 1 1 1

 offplan 2部2學生 · 會，↵↵學生 · 學生的2學生

 swap 1，，為 · 的，，， · ，，，，

 flip 1，，為 · 的，，， · ，，，，

 cut 1,,, · 個,,, · 個,,,

### C8901 2，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|，|，|，|2 2 2 2
2|個社团，其中|，|，|，|，|2 2 2 2
3|不乏一些具有國際|，|，|，|，|2 2 2 2

 offplan 2，，， · 的部，， · ，部，，

 swap 2，，， · ，，，， · ，，，，

 flip 2，，， · ，，，， · ，，，，

 cut 1，，， · 的，，， · ，，，，

### C8902 2，，，，包括，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|，|，|，|1 1 1 1
2|個社团，其中|，|包括|，|，|1 1 1 1
3|不乏一些具有國際|，|，|，|，|1 1 1 1

 offplan 2，，， · ，2，， · ，部，，

 swap 2，，， · ，包括，， · ，，，，

 flip 2，，， · ，包括，， · ，，，，

 cut 2子，， · 在的，， · ，子，，

### D8901 2，，，的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|，|，|，|1 1 1 1
2|個社团，其中|的|，|，|，|1 1 1 1
3|不乏一些具有國際|，|，|，|，|1 1 1 1

 offplan 2，，， · ，，，， · ，，，，

 swap 2，，， · 的，，， · ，，，，

 flip 2，，， · 的，，， · ，，，，

 cut 2，，, · 的，,, · 的,,,

### D8902 1，，，個，，，個，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|1|，|，|，|1 1 1 1
2|個社团，其中|個|，|，|，|1 1 1 1
3|不乏一些具有國際|個|，|，|，|1 1 1 1

 offplan 1個1， · 其中學，可以 · 分，，，

 swap 1，，， · 個，，， · 個，，，

 flip 1，，， · 個，，， · 個，，，

 cut 1，,, · 個，,, · 個的,,

### E8901 2，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|，|，|，|3 3 3 3
2|個社团，其中|，|，|，|，|3 3 3 3
3|不乏一些具有國際|，|，|，|，|3 3 3 3

 offplan 2，，， · 個，，， · 個，，，

 swap 2，，， · ，，，， · ，，，，

 flip 2，，， · ，，，， · ，，，，

 cut 2,，， · 個，，， · 的，，，

### E8902 2活動2活動，活動活動活動活動活動活動活動 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|200多|2|活動|2|活動|3 1 1 1
2|個社团，其中|，|活動|活動|活動|1 1 1 1
3|不乏一些具有國際|活動|活動|活動|活動|3 1 1 1

 offplan 2，團活動 · ，為2， · 個活動的提供

 swap 2活動2活動 · ，活動活動活動 · 的活動活動活動

 flip 2活動2活動 · ，活動活動活動 · 的活動活動活動

 cut 2oe活動 · ，，e活動 · 包括oeo

## 166 train-s431 

输入 拜占庭應戰的弱小艦隊中雖然只有15艘配 

原生 備了火炮的戰艦，但這些艦隊 

原文 備了希臘火，但結果卻是羅

### A8901 備船，但其艦艦艦隊的的艦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|船|，|但|4 4 4 4
2|的戰艦，|其|艦|艦|艦|4 4 4 4
3|但這些艦隊|隊|的|的|艦|4 4 4 4

 offplan 備，，而 · 其艦艦艦 · 隊的的的

 swap 備，，， · 但艦，的 · ，艦，的

 cut 備，，， · ，，，， · ，，,，

### A8902 備，，1艘0但1艘艦00 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|，|，|1|2 2 2 2
2|的戰艦，|艘|0|但|1|2 2 2 2
3|但這些艦隊|艘|艦|0|0|2 2 2 2

 offplan 備，，1 · 50艦1 · 艘010

 swap 備，，船 · 艦0，艦 · 50艦艦

 cut 備，,艦 · 隊,,占 · 了,,艦

### B8901 備的船船長的有船，的船船 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|的|船|船|3 3 1 1
2|的戰艦，|長|的|有|船|1 1 1 1
3|但這些艦隊|，|的|船|船|1 1 1 1

 offplan 備的艦艦 · ，，，艦 · 隊，艦，

 swap 備的船船 · 長的有船 · 艦的船船

 flip 備的船船 · 長的有船 · 艦的船船

 cut 備的o的 · 艦的oo · ，的oo

### B8902 備有，船長，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|有|，|船|2 1 1 1
2|的戰艦，|長|，|，|，|2 1 1 1
3|但這些艦隊|，|，|，|，|2 1 1 1

 offplan 備艦艦但 · 其艦艦卻 · 是了了並

 swap 備有，船 · 長，，， · ，，，，

 flip 備有，船 · 長，，， · ，，，，

 cut 備,，的 · ，,，, · ，,，,

### C8901 備，，艦隊，，艦隊，，艦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|，|，|艦|2 2 2 2
2|的戰艦，|隊|，|，|艦|2 2 2 2
3|但這些艦隊|隊|，|，|艦|2 2 2 2

 offplan 備，的的 · 隊，，艦 · 隊，，，

 swap 備，，艦 · 隊，，艦 · 隊，，艦

 flip 備，，艦 · 隊，，艦 · 隊，，艦

 cut 備，，， · ，，，， · ，，，，

### C8902 備船，，但但，，，船，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|船|，|，|1 1 1 1
2|的戰艦，|但|但|，|，|1 1 1 1
3|但這些艦隊|，|船|，|，|1 1 1 1

 offplan 備艦，的 · 艦但艦， · 但艦的，

 swap 備船，， · 但但，， · ，船，，

 flip 備，，， · 但但，， · ，艦，，

 cut 備克式的 · 戰克，， · 但克，的

### D8901 備，，，但，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|，|，|，|1 1 1 1
2|的戰艦，|但|，|，|，|1 1 1 1
3|但這些艦隊|，|，|，|，|1 1 1 1

 offplan 備艦，但 · 其艦這並 · 以艦並並

 swap 備，，， · 但，，， · ，，，，

 flip 備，，， · 但，，， · ，，，，

 cut 備，，， · ，，，， · ，，，，

### D8902 備艦，，但卻，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|艦|，|，|1 1 1 1
2|的戰艦，|但|卻|，|，|4 1 1 1
3|但這些艦隊|，|，|，|，|1 1 1 1

 offplan 備艦，， · 但卻但， · 艦在了，

 swap 備艦，， · 但卻，， · ，，，，

 flip 備艦，， · 但卻，， · ，，，，

 cut 備，，， · 但，，， · ，，，，

### E8901 備，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|，|，|，|3 3 4 3
2|的戰艦，|，|，|，|，|4 4 4 3
3|但這些艦隊|，|，|，|，|4 4 4 3

 offplan 備船船， · 但但艦， · 卻力量，艦

 swap 備，，， · ，，，， · ，，，，

 flip 備，，， · ，，，， · ，，，，

 cut 備，，， · ，，，， · ，，，，

### E8902 備，1船的艦1船的艦1船 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|備了火炮|備|，|1|船|4 1 1 1
2|的戰艦，|的|艦|1|船|3 3 1 1
3|但這些艦隊|的|艦|1|船|3 3 1 1

 offplan 備艦2船 · 的艦2艦 · ，艦2艦

 swap 備，1船 · 的艦1船 · 的艦1船

 flip 備，1船 · 的艦1船 · 的艦1船

 cut 備船,船 · 長o.船 · 員,,船

## 167 train-s2842 

输入 胡道靜參與過上海圖書館主編的巨型目錄學著作《中國叢書綜 

原生 述》。她認為，中國的書籍收藏， 

原文 錄》的編輯出版工作，又參加《徐

### A8901 錄》》》》》,》》》,》 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|》|》|3 4 4 3
2|認為，中國的|》|》|,|》|3 4 4 4
3|書籍收藏，|》|》|,|》|4 4 4 4

 offplan 錄》》》 · 》》》》 · 》》》》

 swap 錄》》和 · 《《《《 · 《》》《

 cut 錄》》》 · 》》,》 · 》》》》

### A8902 錄》》中國學《《中國�學學學 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|》|中國|2 3 2 2
2|認為，中國的|學|《|《|中國|2 2 2 2
3|書籍收藏，|�|學|學|學|2 2 2 2

 offplan 錄》》》 · 》《07 · 》000

 swap 錄》》中國 · ，《《中國 · �學》書

 cut 錄》》》 · 。，,書 · 中，,紀

### B8901 錄》》書目的書書目的書書 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|》|書|3 1 3 1
2|認為，中國的|目|的|書|書|3 3 1 1
3|書籍收藏，|目|的|書|書|3 1 1 1

 offplan 錄》》》 · 。《書書 · 》》》書

 swap 錄》》書 · 目的書書 · 目的書書

 flip 錄》》書 · 目的書書 · 目的書書

 cut 錄》》書 · 目的o書 · ,的o書

### B8902 錄學》為何,,，,,,為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|學|》|為|2 1 1 1
2|認為，中國的|何|,|,|，|2 1 1 1
3|書籍收藏，|,|,|,|為|2 1 1 1

 offplan 錄》》》 · 。2》《 · 中國2》中國

 swap 錄學》為 · 何,,， · ,,,為

 flip 錄學》為 · 何,,， · ,,,為

 cut 述,》》 · ,,,, · 。,,,

### C8901 錄》》》。，220，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|》|》|2 2 2 2
2|認為，中國的|。|，|2|2|2 2 2 2
3|書籍收藏，|0|，|，|後|2 2 2 2

 offplan 錄》》》 · 。《》》 · 》為》》

 swap 錄》》》 · 。，22 · 0，，後

 flip 錄》》》 · 。，22 · 0，，後

 cut 述》》》 · 。,,， · ,,,,

### C8902 錄》》》。內容，，以了，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|》|》|1 1 1 1
2|認為，中國的|。|內容|，|，|1 1 1 1
3|書籍收藏，|以|了|，|，|1 1 1 1

 offplan 錄》》》 · 。內容，, · 包括,,,

 swap 錄》》》 · 。內容，， · 她了，，

 flip 錄》》》 · 。內容，， · 以了，，

 cut 錄》》》 · 。，，, · ，,,,

### D8901 述》》》。《，，》，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|述|》|》|》|1 1 1 1
2|認為，中國的|。|《|，|，|1 1 1 1
3|書籍收藏，|》|，|，|，|1 1 1 1

 offplan 述》》》 · 》《》《 · 》書中國中國

 swap 述》》》 · 。《，， · 》，，，

 flip 述》》》 · 。《，， · 》，，，

 cut 述》》》 · 。，，, · ，，，,

### D8902 錄》》》》》，，她，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|》|》|3 1 1 1
2|認為，中國的|》|》|，|，|1 1 1 1
3|書籍收藏，|她|，|，|，|1 1 1 1

 offplan 錄》》》 · 》》0， · 並內容0可以

 swap 錄》》》 · 》》，， · 她，，，

 flip 錄》》》 · 》》，， · 她，，，

 cut 錄》》》 · 》，,, · ,，,,

### E8901 錄》的》↵，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|錄|》|的|》|3 3 3 3
2|認為，中國的|↵|，|，|，|3 3 3 3
3|書籍收藏，|，|，|，|，|3 3 3 3

 offplan 錄》的》 · ↵出版編。 · 並出版出版社，

 swap 錄》的》 · ↵，，， · ，，，，

 flip 錄》的》 · ↵，，， · ，，，，

 cut 錄》》》 · 。,,, · ,,,,

### E8902 述》《》《《《《《《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|述》。她|述|》|《|》|3 1 1 1
2|認為，中國的|《|《|《|《|3 1 1 1
3|書籍收藏，|《|《|《|《|3 1 1 1

 offplan 述》》》 · 》《《《 · 《》》》

 swap 述》《》 · 《《《《 · 《《《《

 flip 述》《》 · 《《《《 · 《《《《

 cut 述》》》 · 》,e《 · 《《《《

## 168 train-s1729 

输入 在這些年間他曾代表加拿大自由黨和卑詩自由黨參與國 

原生 會議題，並在2015年和 

原文 會下議院和省議會選舉，但

### A8901 會，,的議成為，,的,,, 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|，|,|的|4 4 4 3
2|並在20|議|成為|，|,|3 4 4 4
3|15年和|的|,|,|,|4 4 4 3

 offplan 會，,議 · 議和,, · 議議,,

 swap 會，,的 · 議，，， · 的，，議

 cut 會,,, · ,,,, · 。,,,

### A8902 會議，選舉，2他為和，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|議|，|選|2 2 2 2
2|並在20|舉|，|2|他|2 2 2 2
3|15年和|為|和|，|他|2 2 2 2

 offplan 會議的選 · 舉，,加拿大 · 自由，，加拿大

 swap 會議，選 · 舉，2加拿大 · 議，，加拿大

 cut 會的,人 · 數,,人 · 選,,e

### B8901 會的選政府，的他政府的的加拿大政府 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|的|選|政府|3 3 3 3
2|並在20|，|的|他|政府|3 3 3 3
3|15年和|的|的|加拿大|政府|3 3 3 3

 offplan 會的，議 · 員和自由議 · 員。，梅

 swap 會的選政府 · ，的他政府 · 的的加拿大政府

 flip 會的選政府 · ，的他政府 · 的的加拿大政府

 cut 會的o␠Canada · ,的o␠Canada · ,的o␠Canada

### B8902 會，，政府在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|，|，|政府|2 1 2 1
2|並在20|在|，|，|，|2 1 1 1
3|15年和|，|，|，|，|2 1 1 1

 offplan 會，選議 · 和22並 · 在其選加拿大

 swap 會，，政府 · 在，，， · ，，，，

 flip 會，，政府 · 在，，， · ，，，，

 cut 會,,, · ,,,, · ,,,,

### C8901 會議議議，，,議，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|議|議|議|2 2 2 2
2|並在20|，|，|,|議|2 2 2 2
3|15年和|，|，|，|，|2 2 2 2

 offplan 會，議議 · 員，，議 · 會團，議

 swap 會議議議 · ，，,議 · ，，，，

 flip 會議議議 · ，，,議 · ，，，，

 cut 會議，議 · 員，，， · ，，，，

### C8902 會選議，並曾，，，曾，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|選|議|，|1 1 1 1
2|並在20|並|曾|，|，|1 1 1 1
3|15年和|，|曾|，|，|1 1 1 1

 offplan 會選議議 · ，議，議 · ，議，，

 swap 會選，， · 並成為，， · 並，，，

 flip 會選議， · 並曾，和 · 在參與，，

 cut 會選議， · 並克在和 · 在克，,

### D8901 會，，，，議，，，議，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|，|，|，|1 1 1 1
2|並在20|，|議|，|，|1 1 1 1
3|15年和|，|議|，|，|1 1 1 1

 offplan 會，，議 · 員是，， · 議議，，

 swap 會，，， · ，，，， · ，，，，

 flip 會，，， · ，議，， · ，議，，

 cut 會，，, · ，，，, · ，，，,

### D8902 會議，，並他，他參與，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|議|，|，|1 1 1 1
2|並在20|並|他|，|他|1 1 1 1
3|15年和|參與|，|，|，|1 1 1 1

 offplan 會議議， · 並他他他 · 自己自由，，

 swap 會議，， · 並他，他 · 參與，，，

 flip 會議，， · 並他，他 · 參與，，，

 cut 會議議的 · 議，,, · 他，,,

### E8901 會，，議員，，的議，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|，|，|議|3 3 4 3
2|並在20|員|，|，|的|3 3 4 4
3|15年和|議|，|，|，|3 3 4 3

 offplan 會議議議 · 題議，， · 並黨，，

 swap 會，，議 · 員，，的 · 議，，，

 flip 會，，議 · 員，，的 · 議，，，

 cut 會,和和 · 在,和, · 和,和,

### E8902 會，議議員加拿大加拿大加拿大加拿大自由加拿大加拿大 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|會議題，|會|，|議|議|3 1 1 3
2|並在20|員|加拿大|加拿大|加拿大|3 3 1 3
3|15年和|加拿大|自由|加拿大|加拿大|3 3 1 3

 offplan 會，議選 · 和議議， · 他參與議加拿大

 swap 會，議議 · 員加拿大加拿大加拿大 · 加拿大自由加拿大加拿大

 flip 會，議議 · 員加拿大加拿大加拿大 · 加拿大自由加拿大加拿大

 cut 會議e議 · ，議,議 · ，，e加拿大

## 169 train-s2438 

输入 分布於中國大陸的貴州、雲南等地，生長於海拔1,500米至2,4 

原生 00米的山地，是中國南方的特 

原文 00米的地區，多生長於較乾

### A8901 00，的高山種，植物葉為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|，|的|3 4 4 3
2|山地，是|高山|種|，|植物|3 4 4 3
3|中國南方的特|葉|為|，|，|4 4 4 4

 offplan 00的的 · 高山，，， · 葉為，，

 swap 00，的 · 高山種，， · 葉為，，

 cut 0的的的 · 山，，， · ，␠�，，

### A8902 00，的山，雲山的，，雲 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|，|的|2 2 2 2
2|山地，是|山|，|雲|山|2 2 2 2
3|中國南方的特|的|，|，|雲|2 2 2 2

 offplan 00，0 · .0海拔7 · ,000

 swap 00於的 · 山海拔山山 · 中，山山

 cut 0米1的 · 山地高地 · ，，，地

### B8901 0022米22的山的山山 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|2|2|4 1 1 1
2|山地，是|米|2|2|的|1 1 1 1
3|中國南方的特|山|的|山|山|3 3 1 1

 offplan 00海拔山 · 的的海拔的 · 山，，山

 swap 0022 · 米22的 · 山山山山

 flip 0022 · 米22的 · 山山山山

 cut 0的，s · ，的ss · ，的ss

### B8902 00海拔，的，，為一種，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|海拔|，|2 2 2 1
2|山地，是|的|，|，|為|2 1 1 1
3|中國南方的特|一種|，|，|，|2 1 1 1

 offplan 000的 · 山草山山 · ，有土壤土壤

 swap 00海拔， · 的，，為 · 一種，，，

 flip 00海拔， · 的，，為 · 一種，，，

 cut 0，，， · 是，，， · ，，，，

### C8901 00山山的，2海拔，，2山 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|山|山|2 2 2 2
2|山地，是|的|，|2|海拔|2 2 2 2
3|中國南方的特|，|，|2|山|2 2 2 2

 offplan 00的山 · 地山，山 · 脈，山山

 swap 00山山 · 地，，海拔 · 高，22

 flip 00山山 · 的，2山 · ，，，山

 cut 0山的山 · 地，，山 · 地，，，

### C8902 00的，以雲，，，為，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|的|，|1 1 1 1
2|山地，是|以|雲|，|，|1 1 1 1
3|中國南方的特|，|為|，|，|1 1 1 1

 offplan 0米的， · 以，，， · ，，，，

 swap 00的， · 有有，有 · ，，，，

 flip 00的， · 以雲，， · ，為，，

 cut 0的的， · 以毛，的 · ，毛，，

### D8901 00的，以高，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|的|，|1 1 1 1
2|山地，是|以|高|，|，|1 1 1 1
3|中國南方的特|，|，|，|，|1 1 1 1

 offplan 00的的 · 山山，， · 以種有，

 swap 00的， · 以高，， · ，，，，

 flip 00的， · 以高，， · ，，，，

 cut 0米的， · 以，，， · ，，，，

### D8902 0米01的的，，是山，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|米|0|1|1 1 1 1
2|山地，是|的|的|，|，|1 1 1 1
3|中國南方的特|是|山|，|，|1 1 1 1

 offplan 0米的， · 以坡，， · ，，，，

 swap 0米01 · 的的，， · 是山，，

 flip 0米01 · 的的，， · 是山，，

 cut 0米0， · 以，，， · ，，，，

### E8901 0，的的山，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|，|的|的|3 3 4 3
2|山地，是|山|，|，|，|4 3 3 3
3|中國南方的特|，|，|，|，|3 3 3 3

 offplan 0，，的 · 種竹，植物 · 種，，葉

 swap 0，的的 · 山，，， · ，，，，

 flip 0，的的 · 山，，， · ，，，，

 cut 0，的的 · ，，的， · ，，，，

### E8902 001海拔的種的山，種.山 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|00米的|0|0|1|海拔|1 1 1 1
2|山地，是|的|種|的|山|3 1 1 1
3|中國南方的特|，|種|.|山|3 1 1 1

 offplan 001的 · 山中s山 · 地，.的

 swap 001海拔 · 的種的山 · ，種.山

 flip 001海拔 · 的種的山 · ，種山山

 cut 0米.， · 的，.種 · 類種.種

## 170 train-s2021 

输入 在古代一些難以解釋的共振現象，可能被用「氣 

原生 流」或「氣流現象」稱呼。 

原文 」、「靈」等方式表述；近代則常被稱

### A8901 動」」」」來，」」」，」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|動|」|」|」|3 4 4 3
2|氣流現象|」|來|，|」|4 3 4 4
3|」稱呼。|」|」|，|」|4 4 4 4

 offplan 流」」所 · 解釋，。， · ，如，␠

 swap 流」」」 · 」來，」 · 」，，」

 cut 動」」」 · 」␠␠the的 · 填␠␠the語

### A8902 」理論」」解釋解釋「解釋」理論「為什麼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|」|理論|」|」|2 3 2 2
2|氣流現象|解釋|解釋|「|解釋|3 3 2 2
3|」稱呼。|」|理論|「|為什麼|2 2 2 2

 offplan 」理論」」 · 解釋␠�「來 · 」」」理論

 swap 」理論」」 · 解釋解釋解釋解釋 · 解釋↵↵「氣

 cut 」」」」 · 」，，物 · 」，，物

### B8901 流」所氣化，氣氣化的氣氣 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|」|所|氣|3 1 1 1
2|氣流現象|化|，|氣|氣|3 1 1 1
3|」稱呼。|化|的|氣|氣|3 3 1 1

 offplan 流」所」 · 解釋」解釋」 · ，的，」

 swap 流」所氣 · 化，氣氣 · 化的氣氣

 flip 流」所氣 · 化，氣氣 · 化的氣氣

 cut 流」」」 · 的的o」 · ↵的oo

### B8902 流動」為名，，為何，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|動|」|為|2 1 1 1
2|氣流現象|名|，|，|為|2 1 1 1
3|」稱呼。|何|，|，|為|2 1 1 1

 offplan 流」」」 · 來「「「 · 解釋「」」

 swap 流動」為 · 名，，為 · 何，，為

 flip 流動」為 · 名，，為 · 何，，為

 cut 流,」」 · 或,，, · 「,,,

### C8901 流」」」」，，20，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|」|」|」|2 2 2 2
2|氣流現象|」|，|，|2|2 2 2 2
3|」稱呼。|0|，|，|，|2 2 2 2

 offplan 流」」所 · 解釋，，「 · 「」」」

 swap 流」」」 · 」，，2 · 0，，，

 flip 流」」」 · 」，，2 · 0，，，

 cut 流」」」 · 」,，, · ，，，,

### C8902 流動」」解釋為，的在動的的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|動|」|」|1 1 1 1
2|氣流現象|解釋|為|，|的|1 1 1 1
3|」稱呼。|在|動|的|的|1 1 1 1

 offplan 流理論」」 · 解釋在，， · 在在的的

 swap 流」」」 · 解釋解釋，， · 而是，，

 flip 流動」」 · 解釋解釋，， · 這是，，

 cut 流」」」 · 」，，的 · 「子，，

### D8901 流」」」」，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|」|」|」|1 1 1 1
2|氣流現象|」|，|，|，|1 1 1 1
3|」稱呼。|，|，|，|，|1 1 1 1

 offplan 流」」」 · 」，，」 · 」，，，

 swap 流」」」 · 」，，， · ，，，，

 flip 流」」」 · 」，，， · ，，，，

 cut 流」」」 · 」，，， · ，，，，

### D8902 流」」」」「，，，「，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|」|」|」|1 1 1 1
2|氣流現象|」|「|，|，|1 1 1 1
3|」稱呼。|，|「|，|，|1 1 1 1

 offplan 流」」」 · 來「，， · ，「，，

 swap 流」」」 · 」「，， · ，「，，

 flip 流」」」 · 」「，， · ，「，，

 cut 流」」」 · 」，，， · ，，，，

### E8901 流」的，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|」|的|，|3 3 3 3
2|氣流現象|，|，|，|，|3 3 3 3
3|」稱呼。|，|，|，|，|3 3 3 3

 offplan 流」」」 · 」化的， · 並氣，，

 swap 流」的， · ，，，， · ，，，，

 flip 流」的， · ，，，， · ，，，，

 cut 流」」」 · 」的的」 · 」」」」

### E8902 流動氣「。「「「氣「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|流」或「|流|動|氣|「|3 1 1 3
2|氣流現象|。|「|「|「|3 3 1 3
3|」稱呼。|氣|「|「|「|3 1 1 1

 offplan 流動」」 · 來「e「 · 。。」」

 swap 流動氣「 · 。「「「 · 氣「「「

 flip 流動氣「 · 。「「「 · 氣「「「

 cut 流」o」 · 來「o「 · 解釋ooo

## 171 train-s1042 

输入 曾福琴行（英文：Tsang Fook Piano）是現存香港歷史最悠久的琴行，191 

原生 2年創立，至今已有110年歷史 

原文 6年於香港創立，創辦人是曾

### A8901 1年，173，創立為，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|1|年|，|1|3 3 4 4
2|，至今已有1|7|3|，|創|3 3 4 4
3|10年歷史|立|為|，|1|4 4 4 4

 offplan 1年，1 · 6歲的創 · 始會，，

 swap 1年，1 · 92，創 · 立為於1

 cut 1␠1， · 由␠�␠的 · 夫人␠�␠的

### A8902 9，於9月位堂香港（堂會香港 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|9|，|於|9|3 1 2 1
2|，至今已有1|月|位|堂|香港|2 1 2 1
3|10年歷史|（|堂|會|香港|2 1 2 1

 offplan 9，19 · 2919 · 2，11

 swap 9，，1 · 9，11 · 年111

 cut 9年，人 · 創.，人 · 創，，樂

### B8901 381琴行的琴琴，到琴琴 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|3|8|1|琴|4 3 1 1
2|，至今已有1|行|的|琴|琴|4 1 1 3
3|10年歷史|，|到|琴|琴|1 1 1 1

 offplan 43年2 · 月1創創 · ，，，，

 swap 381琴 · 行的琴琴 · ，到琴琴

 flip 381琴 · 行的琴琴 · ，到琴琴

 cut 3至o的 · ，至o的 · ，至o先生

### B8902 911，由，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|9|1|1|，|2 1 1 2
2|，至今已有1|由|，|，|，|2 2 2 2
3|10年歷史|，|，|，|，|2 1 1 1

 offplan 9711 · 年11␠ · 由11曾

 swap 911， · 由，，， · ，，，，

 flip 911， · 由，，， · ，，，，

 cut 9，，， · ，，，， · ，，，，

### C8901 0年，後來，，後來，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|0|年|，|後|2 2 2 2
2|，至今已有1|來|，|，|後|2 2 2 2
3|10年歷史|來|，|，|，|2 2 2 2

 offplan 9年，1 · 6，␠由 · 曾創1创始人

 swap 0年，後 · 來，，後 · 來，，，

 flip 0年，後 · 來，，後 · 來，，，

 cut 0年，， · 由，，， · ，，，，

### C8902 8，，，，1，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|8|，|，|，|1 1 1 1
2|，至今已有1|，|1|，|，|1 1 1 1
3|10年歷史|，|，|，|，|1 1 1 1

 offplan 2后，， · 由行，， · ，，，创办

 swap 8，，， · ，1，， · ，，，，

 flip 8，，， · ，1，， · ，，，，

 cut 8年，， · 由，，， · ，，，，

### D8901 9年11年1，，11，1 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|9|年|1|1|1 1 1 1
2|，至今已有1|年|1|，|，|1 1 1 1
3|10年歷史|1|1|，|1|1 1 1 1

 offplan 9年年1 · 月月，1 · 92由␠

 swap 9年11 · 年1，1 · 11，1

 flip 9年11 · 年1，， · 由1，，

 cut 8年，， · 由，，， · ，，，，

### D8902 8年，19，，，1，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|8|年|，|1|1 1 1 1
2|，至今已有1|9|，|，|，|1 1 1 1
3|10年歷史|1|，|，|，|1 1 1 1

 offplan 8年11 · 月成立，， · 由91於

 swap 8年，1 · 9，，， · 1，，，

 flip 8年，1 · 9，，， · 1，，，

 cut 8年11 · 月月，. · 由，，，

### E8901 21，，由，的其父，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|2|1|，|，|3 3 3 3
2|，至今已有1|由|，|的|其|4 3 3 3
3|10年歷史|父|，|，|，|4 3 3 3

 offplan 21，， · 由琴，， · 及及创始人，

 swap 21，， · 由，的其 · 父，1，

 flip 21，， · 由，的其 · 父，1，

 cut 2，1， · 1，，， · 1，，，

### E8902 371，由后1，后创始人，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|2年創立|3|7|1|，|1 1 1 1
2|，至今已有1|由|后|1|，|1 1 1 1
3|10年歷史|后|创始人|，|，|1 1 1 1

 offplan 3711 · 年後1， · 由後1，

 swap 371， · 由后1， · 后创始人，，

 flip 371， · 由后1， · 后创始人，，

 cut 3，，， · 由，e， · ，，e，

## 172 train-s2956 

输入 蘇秦墓，位於山東省淄博市淄川區城南 

原生 鎮，是秦始皇陵博物館的主館 

原文 鎮，是中華人民共和國山東省文物

### A8901 鎮鄉，在中國，，198，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|鄉|，|在|2 4 1 1
2|始皇陵博物|中國|，|，|1|1 4 1 1
3|館的主館|9|8|，|，|3 4 1 1

 offplan 鎮，，。 · 秦為，是 · 秦國，，

 swap 鎮，，。 · 秦為，。 · 秦，，。

 cut 鎮土，， · 為␠�為為 · 秦␠�␠的

### A8902 鎮鎮，城南區，秦始為，秦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|鎮|，|城|2 2 2 2
2|始皇陵博物|南|區|，|秦|2 2 2 2
3|館的主館|始|為|，|秦|2 2 2 2

 offplan 鎮區區區 · 區。，淄 · 川為↵↵區

 swap 鎮區區， · 為為，秦 · 始，，秦

 cut 鎮，，城 · 南␠�，城 · 南，，城

### B8901 鎮村城城村的城城村，城城 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|村|城|城|3 1 1 1
2|始皇陵博物|村|的|城|城|3 1 1 1
3|館的主館|村|，|城|城|1 1 1 1

 offplan 鎮村城村 · ，路，村 · ，秦處村

 swap 鎮村城城 · 村的城城 · 村，城城

 flip 鎮村城城 · 村的城城 · 村，城城

 cut ，村o山 · ，的os · ，，os

### B8902 鎮，，為秦，秦為漢，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|，|，|為|2 1 1 1
2|始皇陵博物|秦|，|秦|為|1 1 1 1
3|館的主館|漢|，|，|為|1 1 1 1

 offplan 鎮區，為 · 秦地秦秦 · 公之一秦遺

 swap 鎮，，為 · 秦，秦為 · 漢，，為

 flip 鎮，，為 · 秦，秦為 · 漢，，為

 cut ，，，， · 為，，， · ，，，，

### C8901 鎮，1後，，，後，，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|，|1|後|2 2 2 2
2|始皇陵博物|，|，|，|後|2 2 2 2
3|館的主館|，|，|，|後|2 2 2 2

 offplan 鎮區，淄 · 川，淄為 · 縣，齊齊

 swap 鎮，1後 · 為秦，後 · 秦，，後

 flip 鎮，1後 · 秦，，後 · 秦，，後

 cut 鎮，，山 · 東，，， · ，，，，

### C8902 ，，，。。為，，。，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|，|，|，|。|1 1 1 1
2|始皇陵博物|。|為|，|，|1 1 1 1
3|館的主館|。|，|，|，|1 1 1 1

 offplan ，淄，， · 是為。， · ，為，，

 swap ，，，， · ，為，， · ，，，，

 flip ，淄，。 · 為為，， · ，，，，

 cut ，山，， · 是為，為 · 秦國，，

### D8901 鎮，，，是秦，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|，|，|，|1 1 1 1
2|始皇陵博物|是|秦|，|，|1 1 1 1
3|館的主館|的|，|，|，|1 1 1 1

 offplan 鎮，，， · 是秦秦， · 秦國，，

 swap 鎮，，， · 是秦，， · 秦，，，

 flip 鎮，，， · 是秦，， · 的，，，

 cut 鎮，，， · 是，，， · ，，，，

### D8902 鎮為，，為後，，為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|為|，|，|1 1 1 1
2|始皇陵博物|為|後|，|，|1 1 1 1
3|館的主館|為|，|，|，|1 1 1 1

 offplan 鎮，，秦 · 始，，， · 秦，，，

 swap 鎮，，， · 為為，， · 的，，，

 flip 鎮，，， · 為後，， · 為，，，

 cut 鎮，，， · 為，，， · ，，，，

### E8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|，|，|，|，|3 3 3 3
2|始皇陵博物|，|，|，|，|3 3 3 3
3|館的主館|，|，|，|，|3 3 3 3

 offplan 鎮，，區 · 內，城為 · 秦，所，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### E8902 鎮，1齊秦秦秦秦秦，地秦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|鎮，是秦|鎮|，|1|齊|3 1 1 3
2|始皇陵博物|秦|秦|秦|秦|3 1 1 3
3|館的主館|秦|，|地|秦|3 1 1 3

 offplan 鎮區1區 · 1區1區 · ，區1區

 swap 鎮，1齊 · 秦秦秦秦 · 秦，地秦

 flip 鎮，1齊 · 秦秦秦秦 · 秦，地秦

 cut 鎮，e， · 是，e␠the · ␠earliest,e,

## 173 train-s1532 

输入 為此他率領部下翻越阿爾卑斯山脈進入義大利 

原生 ，並在義大利的戰略位置上佔 

原文 北部，攻陷了包括維羅納、米蘭

### A8901 ，，,，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|,|，|4 4 4 4
2|大利的戰|，|，|，|，|4 4 4 4
3|略位置上佔|，|，|，|，|4 4 4 4

 offplan ，境,， · 並並，， · ，，，，

 swap ，，，並 · 在成為，， · ，，，的

 cut ，區,， · 並戰,， · 最後戰,，

### A8902 ，，義義大，義義義，義義 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|義|義|2 2 2 2
2|大利的戰|大|，|義|義|2 2 2 2
3|略位置上佔|義|，|義|義|2 2 2 2

 offplan ，，國家7 · 月，07 · 日，，7

 swap ，區義義 · 大，義義 · 大，義義

 cut ，,,島 · ，,,島 · ，島島島

### B8901 ，山山山的的他山山的山山 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|山|山|山|3 3 3 3
2|大利的戰|的|的|他|山|1 1 3 3
3|略位置上佔|山|的|山|山|3 3 1 1

 offplan ，山山島 · 的的後堡 · ，，，堡

 swap ，山山山 · 的的他山 · 山的山山

 flip ，山山山 · 的的他山 · 山的山山

 cut ，到o的 · 山到oo · 的到oo

### B8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|，|，|2 1 1 1
2|大利的戰|，|，|，|，|2 1 1 1
3|略位置上佔|，|，|，|，|2 1 1 1

 offplan ，，↵↵並 · 在義在在 · 1中1尋

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，,， · ，，，， · ，，，，

### C8901 ，山，山，，，後在，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|山|，|山|2 2 2 2
2|大利的戰|，|，|，|後|2 2 2 2
3|略位置上佔|在|，|，|，|2 2 2 2

 offplan ，國家，山 · 脈，，並 · 在，，於

 swap ，，，山 · 脈，，後 · 又，，，

 flip ，山，山 · ，，，後 · 在，，，

 cut ，u,山 · 脈，，， · 義,，，

### C8902 ，，，，，為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|，|，|1 1 1 1
2|大利的戰|，|為|，|，|1 1 1 1
3|略位置上佔|，|，|，|，|1 1 1 1

 offplan ，山，， · 並並，， · 並，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，為，， · ，，，，

 cut ，克山， · 並克山， · 並克，，

### D8901 ，，，，，山，，，山，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|，|，|1 1 1 1
2|大利的戰|，|山|，|，|1 1 1 1
3|略位置上佔|，|山|，|，|1 1 1 1

 offplan ，，，並 · 在該，在 · 該，他他

 swap ，，，， · ，山，， · ，山，，

 flip ，，，， · ，山，， · ，山，，

 cut ，，，, · ，，，， · ，，，，

### D8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|，|，|1 1 1 1
2|大利的戰|，|，|，|，|1 1 1 1
3|略位置上佔|，|，|，|，|1 1 1 1

 offplan ，，，， · ，義，， · ，義，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，,, · ，，,, · ，，,,

### E8901 ，，，山脈，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|，|山|4 4 4 4
2|大利的戰|脈|，|，|，|4 4 4 3
3|略位置上佔|，|，|，|，|4 4 4 3

 offplan ，國家，平原 · ，，，， · ，，，，

 swap ，，，山 · 脈，，， · ，，，，

 flip ，，，山 · 脈，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### E8902 ，，山意大利的義在義大了在義 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，並在義|，|，|山|意大利|3 3 1 3
2|大利的戰|的|義|在|義|3 3 1 3
3|略位置上佔|大|了|在|義|3 1 1 3

 offplan ，，國家， · ，戰國家義 · 大，國家義

 swap ，，山意大利 · 的義在義 · 大了在義

 flip ，，山意大利 · 的義在義 · 大了在義

 cut ，，,山 · 脈為,義 · 大山,山

## 174 train-s1753 

输入 其校區背靠馬鞍山麓，並被西洋坪路 

原生 、馬鞍山路、馬鞍山南路、馬鞍山中 

原文 、大學西路、學府路這三條公路所

### A8901 、所所和馬所，所經形成的所 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|所|所|和|3 4 4 4
2|、馬鞍山南路|馬|所|，|所|3 4 4 4
3|、馬鞍山中|經|形成|的|所|4 4 4 4

 offplan 、所所所 · 路圍，和 · 東路，的

 swap 、所，兩 · 為，，路 · ，兩，，

 cut 、接，所 · 構，的路 · 是，是，

### A8902 、號，路、、，路、、，路 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|號|，|路|2 2 2 2
2|、馬鞍山南路|、|、|，|路|2 2 2 2
3|、馬鞍山中|、|、|，|路|2 2 2 2

 offplan 、號路路 · 線號分號 · 路號號號

 swap 、號，路 · 、、，路 · 、，，路

 cut 、路，山 · 東、，山 · 東、，山

### B8901 、到路路兩的路路兩到路路 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|到|路|路|3 3 3 1
2|、馬鞍山南路|兩|的|路|路|3 3 1 1
3|、馬鞍山中|兩|到|路|路|3 3 3 1

 offplan 、中兩路 · 、東相路 · 、交叉路路

 swap 、到路路 · 兩的路路 · 兩到路路

 flip 、到路路 · 兩的路路 · 兩到路路

 cut 、到，的 · 兩山os · ，的os

### B8902 、，，為其，，，，，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|，|，|為|2 2 2 2
2|、馬鞍山南路|其|，|，|，|2 2 2 2
3|、馬鞍山中|，|，|，|為|2 2 2 2

 offplan 、東，路 · 、東，路 · 、路，路

 swap 、，，為 · 其，，， · ，，，為

 flip 、，，為 · 其，，， · ，，，為

 cut 、，，路 · 、，，路 · 、，，路

### C8901 、，路路相，，路路，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|，|路|路|2 2 2 2
2|、馬鞍山南路|相|，|，|路|2 2 2 2
3|、馬鞍山中|路|，|，|，|2 2 2 2

 offplan 、區道路 · 、道路路 · 、道路路

 swap 、，路路 · 東，，路 · 路，，，

 flip 、路路路 · 、路路路 · 、路路路

 cut 、，，路 · 、，，路 · 、，，路

### C8902 、貫所所、線、路、等所所 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|貫|所|所|1 1 1 1
2|、馬鞍山南路|、|線|、|路|3 1 1 1
3|、馬鞍山中|、|等|所|所|3 1 1 1

 offplan 、道所所 · 貫，，所 · 內有，，

 swap 、貫貫2 · 2、、路 · 、貫、2

 flip 、貫貫2 · 路線、路 · 南和和等

 cut 、帶3路 · 、帶、路 · 、等所路

### D8901 、兩，，東路，，東路，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|兩|，|，|1 1 1 1
2|、馬鞍山南路|東|路|，|，|1 1 1 1
3|、馬鞍山中|東|路|，|，|1 1 1 1

 offplan 、東和和 · 路東路路 · 徑南而，

 swap 、兩，， · 東路，， · 東路，，

 flip 、兩，， · 東路，， · 東路，，

 cut 、，，， · ，，，， · ，，，，

### D8902 和東，，東路，，東路，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|和|東|，|，|1 1 1 1
2|、馬鞍山南路|東|路|，|，|1 1 1 1
3|、馬鞍山中|東|路|，|，|1 1 1 1

 offplan 、東，， · 西路，， · 東東，路

 swap 和東，， · 東路，， · 東，，，

 flip 和東，， · 東路，， · 東路，，

 cut 和，，， · ，路，， · ，路，，

### E8901 、，的的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|，|的|的|3 3 3 3
2|、馬鞍山南路|，|，|，|，|3 3 3 3
3|、馬鞍山中|，|，|，|，|3 3 3 3

 offplan 、所所所 · 路路所路 · ，，，，

 swap 、，的， · ，，，， · ，，，，

 flip 、，的， · ，，，， · ，，，，

 cut 、，，， · ，，，， · ，，，，

### E8902 、，路路、東路路、東路路 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|、馬鞍山路|、|，|路|路|3 1 1 3
2|、馬鞍山南路|、|東|路|路|3 3 1 3
3|、馬鞍山中|、|東|路|路|3 1 1 3

 offplan 、，路， · ，兩路路 · 、，路，

 swap 、，路路 · 、東路路 · 、東路路

 flip 、，路路 · 、東路路 · 、東路路

 cut 、，e路 · 、路路路 · 、路路路

## 175 train-s1112 

输入 但沙柏再遭傷患磨折，季前的膝傷令他缺席整個19 

原生 99年，但季後的傷病卻讓 

原文 97-98年球季，沙柏從

### A8901 季1，，而成為，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|季|1|，|，|3 3 4 3
2|但季後的|而|成為|，|，|4 4 4 4
3|傷病卻讓|，|，|，|，|4 4 4 4

 offplan 季1，賽 · 季，，2 · 0季，，

 swap 季1，但 · 他在他，的 · 傷，，卻

 cut 季,，， · ，␠,， · ，␠,，

### A8902 季季，20022季，，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|季|季|，|2|2 2 2 2
2|但季後的|0|0|2|2|2 2 2 2
3|傷病卻讓|季|，|，|2|2 2 2 2

 offplan 季季，2 · 0022 · 季，季2

 swap 季季，2 · 00，2 · 0，22

 cut 季月2冠 · ，，，冠 · ，，，冠

### B8901 9的球球，，，球季的傷球 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|9|的|球|球|3 3 3 3
2|但季後的|，|，|，|球|3 3 1 3
3|傷病卻讓|季|的|傷|球|3 3 1 3

 offplan 日2季季 · 聯，，季 · 前2後選

 swap 9的球球 · ，，，球 · 隊的傷球

 flip 9的球球 · ，，，球 · 季的傷球

 cut 9的oa · ，，oo · ，到oo

### B8902 91，，但，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|9|1|，|，|2 2 2 1
2|但季後的|但|，|，|，|2 1 1 1
3|傷病卻讓|，|，|，|，|2 1 1 1

 offplan 91季季 · 後2季但 · 沙傷他卻

 swap 91，， · 但，，， · ，，，，

 flip 91，， · 但，，， · ，，，，

 cut 9，，， · ，，，， · ，，，，

### C8901 季，季後的，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|季|，|季|後|2 2 2 2
2|但季後的|的|，|，|，|2 2 2 2
3|傷病卻讓|，|，|，|，|2 2 2 2

 offplan 季季季賽 · ，比赛，但 · 季，，他

 swap 季，，後 · ，，，， · ，，，，

 flip 季，季後 · 的，，， · ，，，，

 cut 季，，， · ，，，， · ，，，，

### C8902 季2，，而，，，，傷，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|季|2|，|，|1 1 1 1
2|但季後的|而|，|，|，|3 1 1 1
3|傷病卻讓|，|傷|，|，|1 1 1 1

 offplan 季2，， · 而傷，， · ，傷，，

 swap 季2，， · 而，，， · ，，，，

 flip 季2，， · 而，，， · ，傷，，

 cut 季球，， · 而斯，， · ，，，，

### D8901 季季季20，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|季|季|季|2|1 1 1 1
2|但季後的|0|，|，|，|1 1 1 1
3|傷病卻讓|，|，|，|，|1 1 1 1

 offplan 季季季2 · 0，，， · ，他他，

 swap 季季季2 · 0，，， · ，，，，

 flip 季季季2 · 0，，， · ，，，，

 cut 季季，， · 但，，, · ，，，,

### D8902 季季，，但季，，季傷，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|季|季|，|，|1 1 1 1
2|但季後的|但|季|，|，|1 1 1 1
3|傷病卻讓|季|傷|，|，|1 1 1 1

 offplan 日季1， · 但更，傷 · 在，，，

 swap 季季，， · 但季，， · 季傷，，

 flip 季季，， · 但季，， · 季傷，，

 cut 日，，， · ，，，， · ，，，，

### E8901 2，，的，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|2|，|，|的|3 4 4 4
2|但季後的|，|，|，|，|3 4 4 3
3|傷病卻讓|，|，|，|，|4 4 4 3

 offplan 季，，比赛 · 時，季， · 並，，，

 swap 2，，的 · ，，，， · ，，，，

 flip 2，，的 · ，，，， · ，，，，

 cut 2，，， · ，，，， · ，，，，

### E8902 9季在季中，，他只傷在「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|99年，|9|季|在|季|3 1 1 1
2|但季後的|中|，|，|他|3 1 1 1
3|傷病卻讓|只|傷|在|「|4 1 1 1

 offplan 2季2賽 · ，賽，， · 但傷2傷

 swap 9季在季 · 中，，他 · 只傷在「

 flip 9季在季 · 中，，他 · 只傷在「

 cut 9季,季 · 後傷e傷 · ，傷,傷

## 176 train-s1555 

输入 在20世紀80年代，年僅20歲的法比恩 

原生 ·拉姆斯菲尔德（Bill␠Ramson）在 

原文 ·維迪爾曾經孤身來到中國學習繪

### A8901 ·成為，，在成為，，成為␠，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|成為|，|，|4 4 4 4
2|菲尔德（Bill|在|成為|，|，|4 4 4 4
3|␠Ramson）在|成為|␠|，|，|4 4 4 4

 offplan ·任，， · 在成為，， · 成為成為，，

 swap ·成為，， · 在成為，， · 成為␠，，

 cut ·␠ch，到 · 時␠ch␠車 · ，␠ch␠ch，

### A8902 ·，，在一個的，他開始，，創 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|，|，|在|2 2 2 2
2|菲尔德（Bill|一個|的|，|他|2 2 2 2
3|␠Ramson）在|開始|，|，|創|2 2 2 2

 offplan ·，，， · ，，，就 · 成為，，，

 swap ·，，在 · 一個的，他 · 開始，，他

 cut ·，,恩 · ，，,人 · ，，，人

### B8901 ·到在創立的時為，的公司公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|到|在|創|3 3 3 3
2|菲尔德（Bill|立|的|時|為|3 3 3 3
3|␠Ramson）在|，|的|公司|公司|3 3 3 3

 offplan ·到在創 · 意的公司公司 · ，，創創

 swap ·到在創 · 立的時為 · ，的公司公司

 flip ·到在創 · 立的時為 · ，的公司公司

 cut ·到s創 · 立的o創 · 始，o創

### B8902 ·，，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|，|，|，|2 1 1 1
2|菲尔德（Bill|在|，|，|，|2 1 1 1
3|␠Ramson）在|，|，|，|，|2 1 1 1

 offplan ·，在就 · 職了了的 · 公司公司公司公司

 swap ·，，， · 在，，， · ，，，，

 flip ·，，， · 在，，， · ，，，，

 cut ·，，， · 在，，， · ，，，，

### C8901 ·，，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|，|，|，|2 2 2 2
2|菲尔德（Bill|在|，|，|，|2 2 2 2
3|␠Ramson）在|，|，|，|，|2 2 2 2

 offplan ·，，開始 · 了時，上 · 課，，，

 swap ·，，， · 在，，， · ，，，，

 flip ·，，， · 在，，， · ，，，，

 cut ·，，， · 在，，， · ，，，，

### C8902 ·成為，，在成為了，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|成為|，|，|1 1 1 1
2|菲尔德（Bill|在|成為|了|，|1 1 1 1
3|␠Ramson）在|，|，|，|，|1 1 1 1

 offplan ·克在， · 成為業了， · 並了，，

 swap ·斯，， · 在出了， · ，，，，

 flip ·成為，， · 在成為了， · 成為，，，

 cut ·斯，， · 在在，， · ，斯，，

### D8901 ·在，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|在|，|，|1 1 1 1
2|菲尔德（Bill|在|，|，|，|1 1 1 1
3|␠Ramson）在|，|，|，|，|1 1 1 1

 offplan ·，在在 · 美國國，的 · 時創，，

 swap ·在，， · 在，，， · ，，，，

 flip ·在，， · 在，，， · ，，，，

 cut ·，，， · 在，，, · ，，，,

### D8902 ··，，成為，，，成為，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|·|，|，|1 1 1 1
2|菲尔德（Bill|成為|，|，|，|1 1 1 1
3|␠Ramson）在|成為|，|，|，|1 1 1 1

 offplan ··，， · 成為在，， · 這在，，

 swap ··，， · 成為，，， · 成為，，，

 flip ··，， · 成為，，， · 成為，，，

 cut ··，， · 成為，，， · ，，，，

### E8901 ·，，，在了，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|，|，|，|3 4 4 3
2|菲尔德（Bill|在|了|，|，|4 3 4 3
3|␠Ramson）在|的|，|，|，|4 3 4 3

 offplan ·，，， · 在地，， · ，，，，

 swap ·，，， · 在了，， · 的，，，

 flip ·，，， · 在了，， · 的，，，

 cut ·，，， · 在的，， · ，，，，

### E8902 ·了在了美國了《了《了《「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|·拉姆斯|·|了|在|了|3 3 1 1
2|菲尔德（Bill|美國|了|《|了|3 1 1 1
3|␠Ramson）在|《|了|《|「|3 1 1 1

 offplan ·了在了 · 美國成為的一個 · 著名的，的，

 swap ·了在了 · 美國了《了 · 《了《「

 flip ·了在了 · 美國了《了 · 《了《「

 cut ·了.在 · 一個了在了 · 的了在了

## 177 train-s22 

输入 丁啟睿與楊文岳逃奔汝寧，明軍一路死傷無數， 

原生 但楊文岳仍不屈不挠，最終在 

原文 傅宗龍戰死，啟睿的敕書、

### A8901 楊軍，，楊被，，楊死，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|楊|軍|，|，|4 4 4 4
2|仍不屈不|楊|被|，|，|4 4 4 4
3|挠，最終在|楊|死|，|，|4 4 4 4

 offplan 楊被，被 · 俘軍，而 · 楊被，楊

 swap 楊軍，， · 楊被，， · 楊死，，

 cut 楊戰，的 · 軍退與， · 楊戰,，

### A8902 但，汝汝寧軍，軍中，，卻 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|但|，|汝|汝|2 2 2 2
2|仍不屈不|寧|軍|，|軍|2 2 2 2
3|挠，最終在|中|，|，|卻|2 3 2 2

 offplan 但，「7 · 」」」7 · 」」，7

 swap 但，汝汝 · 寧的軍卻 · 在，，有

 cut 但，，軍 · 隊↵↵，軍 · 隊↵↵，軍

### B8901 他到軍將部城，將軍的軍將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|他|到|軍|將|2 2 1 1
2|仍不屈不|部|城|，|將|3 2 1 1
3|挠，最終在|軍|的|軍|將|2 1 1 1

 offplan 他軍軍將 · ，軍軍率 · ，軍軍軍

 swap 他到軍將 · 部城，將 · 軍的軍將

 flip 他到軍將 · 部城，將 · 軍的軍將

 cut 他到o將 · 軍到o將 · 軍到o將

### B8902 他，，為何，，，，，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|他|，|，|為|1 1 1 1
2|仍不屈不|何|，|，|，|1 1 1 1
3|挠，最終在|，|，|，|為|2 1 1 1

 offplan 但汝，卻 · 在逃逃卻 · 中2，卻

 swap 他，，為 · 何，，， · ，，，為

 flip 他，，為 · 何，，， · ，，，為

 cut 他，，軍 · 中，，軍 · 中，，軍

### C8901 但，，後來，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|但|，|，|後|2 2 2 2
2|仍不屈不|來|，|，|，|2 2 2 2
3|挠，最終在|，|，|，|，|2 2 2 2

 offplan 但軍，被 · 俘所，後 · 被，，後

 swap 但，，後 · 來，，後 · 來，，後

 flip 但，，後 · 來，，， · ，，，，

 cut 但，，後 · ，，，， · ，，，，

### C8902 但並，，，有，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|但|並|，|，|1 1 1 1
2|仍不屈不|，|有|，|，|1 1 1 1
3|挠，最終在|，|，|，|，|1 1 1 1

 offplan 但但，， · ，仍，， · ，，，，

 swap 但並，， · ，軍，， · ，，，，

 flip 但並，陣 · 中，，， · ，，，，

 cut 但子大的 · 軍子軍， · 卻子，，

### D8901 但，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|但|，|，|，|1 1 1 1
2|仍不屈不|，|，|，|，|1 1 1 1
3|挠，最終在|，|，|，|，|1 1 1 1

 offplan 但他並␠ · 未␠␠， · 而是他␠␠

 swap 但，，， · ，，，， · ，，，，

 flip 但，，， · ，，，， · ，，，，

 cut 但，，， · ，，，, · ，，，,

### D8902 但汝，，楊，，，楊，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|但|汝|，|，|1 1 1 1
2|仍不屈不|楊|，|，|，|1 1 1 1
3|挠，最終在|楊|，|，|，|1 1 1 1

 offplan 但汝，， · 卻仍，， · ，有，，

 swap 但汝，， · 楊，，， · 楊，，，

 flip 但汝，， · 楊，，， · 楊，，，

 cut 但軍，， · 卻，，， · ，，，，

### E8901 並，並，並，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|並|，|並|，|4 4 4 4
2|仍不屈不|並|，|，|，|4 4 4 4
3|挠，最終在|，|，|，|，|4 4 4 4

 offplan 但軍軍， · 卻，軍， · 卻軍，，

 swap 並，並， · 並，，， · ，，，，

 flip 並，並， · 並，，， · ，，，，

 cut 並，，， · ，，，， · ，，，，

### E8902 但汝在汝在軍在，卻汝在， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|但楊文岳|但|汝|在|汝|3 3 1 3
2|仍不屈不|在|軍|在|，|3 3 1 3
3|挠，最終在|卻|汝|在|，|3 3 1 3

 offplan 但卻1， · 軍軍1， · 仍逃1，

 swap 但汝在汝 · 寧軍在， · 卻軍與，

 flip 但汝在汝 · 在軍在， · 汝並在，

 cut 但oe␠the · ␠oo␠the · ␠oo␠the

## 178 train-s17 

输入 而雪莉的卧底身份也被拆穿，原來雪莉的真正身份是雲想集團董事長高超之女高蓓 

原生 蓓。高超是雲想集團的董事長， 

原文 ，受後母品緹（王琳飾）

### A8901 。，，，，公司，，，她，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|。|，|，|，|3 4 4 4
2|是雲想集團|，|公司|，|，|3 3 4 3
3|的董事長，|，|她|，|，|3 3 4 3

 offplan 。，。她 · 被成為，的 · 。報，。

 swap ，，，， · ，公司，， · ，她，，

 cut 。。，， · ，␠，， · ，␠,，

### A8902 ，，，她被集团，她被集团，公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|，|，|，|她|3 3 3 2
2|是雲想集團|被|集团|，|她|2 1 2 2
3|的董事長，|被|集团|，|公司|2 2 2 2

 offplan ，，，高 · 蓓，，高 · 蓓，，集团

 swap ，，她她 · 與身份的是 · ，集團，公司

 cut ，，。人 · 稱，，人 · 稱，，人

### B8901 ，的她公司總的有公司總的，公司 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|，|的|她|公司|3 3 3 1
2|是雲想集團|總|的|有|公司|3 3 1 3
3|的董事長，|總|的|，|公司|3 3 1 3

 offplan 。。她她 · 時的微博高 · 超，，，

 swap ，的她公司 · 「的有公司 · 總的，公司

 flip ，的她公司 · 總的有公司 · 總的，公司

 cut ，的o雪 · 莉的o␠� · �的oo

### B8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|，|，|，|，|1 1 1 1
2|是雲想集團|，|，|，|，|2 1 1 1
3|的董事長，|，|，|，|，|2 1 1 1

 offplan 。。↵↵但 · 雪，，她 · ，了，並

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### C8901 ，，，後被，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|，|，|，|後|2 2 2 2
2|是雲想集團|被|，|，|，|2 2 2 2
3|的董事長，|，|，|，|，|2 2 2 2

 offplan ，，，她 · 與「，並 · 沒有公司，，

 swap ，，，後 · 被，，， · ，，，，

 flip ，，，後 · 被，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### C8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|，|，|，|，|1 1 1 1
2|是雲想集團|，|，|，|，|1 1 1 1
3|的董事長，|，|，|，|，|1 1 1 1

 offplan ，但，， · ，女，， · ，集团，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8901 。，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|。|，|，|，|1 1 1 1
2|是雲想集團|，|，|，|，|1 1 1 1
3|的董事長，|，|，|，|，|1 1 1 1

 offplan 蓓，，， · ，，她她 · 以，，，

 swap ，，，， · ，，，， · ，，，，

 flip 。，，， · ，，，， · ，，，，

 cut 。，，。 · ，，，, · ，，,,

### D8902 蓓她，，她，，，她，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|蓓|她|，|，|1 1 1 1
2|是雲想集團|她|，|，|，|1 1 1 1
3|的董事長，|她|，|，|，|1 1 1 1

 offplan 。她，在 · 雪␠�，， · 在是，，

 swap 蓓她，， · 她，，， · 她，，，

 flip 蓓她，， · 她，，， · 她她，，

 cut 蓓，，的 · 確，，， · ，，，，

### E8901 。。，。。，，她並，的， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|。|。|，|。|3 3 3 3
2|是雲想集團|。|，|，|她|3 3 3 3
3|的董事長，|並|，|的|，|4 3 4 1

 offplan 。。。她 · 並、的， · 並公司，，

 swap 。。，。 · 。，，她 · 並，的，

 flip 。。，。 · 。，，她 · 並，的，

 cut 。。，。 · 。，，， · 。。。。

### E8902 。。，，，「，她在「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|蓓。高超|。|。|，|，|3 1 1 1
2|是雲想集團|，|「|，|她|3 3 1 1
3|的董事長，|在|「|「|「|3 1 1 1

 offplan 。。高， · 她被公司她 · ，集团公司，

 swap 。。，， · ，「，她 · 在了「「

 flip 。。，， · ，「，她 · 在了「「

 cut 。，，， · ，，，， · ，，，，

## 179 train-s1047 

输入 簡易替換密碼有時不一定要替換至另一字母，例如 

原生 ，如果密碼是"password"，則可以替換 

原文 在豬圈密碼中，密文由格子的

### A8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|，|，|，|3 4 4 4
2|"password"，|，|，|，|，|4 4 4 4
3|則可以替換|，|，|，|，|4 4 4 4

 offplan ，在，， · ，，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 cut ，␠␠only， · ␠␠␠， · ␠␠␠，

### A8902 ，，␠密碼，替，請可以，，請 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|，|␠|密碼|2 3 3 2
2|"password"，|，|替|，|請|3 3 3 3
3|則可以替換|可以|，|，|請|3 3 3 3

 offplan ，，，， · ，，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 cut ，，換e · ，，，e · ，，，e

### B8901 ，的密碼密碼，替，會替的密碼密碼 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|的|密碼|密碼|3 1 1 1
2|"password"，|，|替|，|會|1 3 1 1
3|則可以替換|替|的|密碼|密碼|1 1 1 1

 offplan ，，密碼， · ，，，， · ，，，，

 swap ，的密碼密碼 · ，替，會 · 替的，密碼

 flip ，的密碼密碼 · ，替，會 · 替的密碼密碼

 cut ，的o密碼 · ，的o密碼 · ，的o密碼

### B8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|，|，|，|2 1 1 1
2|"password"，|，|，|，|，|2 1 1 1
3|則可以替換|，|，|，|，|2 1 1 1

 offplan ，密碼，請 · 問替替換 · 密碼時換嗎

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，,，，

### C8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|，|，|，|2 2 2 2
2|"password"，|，|，|，|，|2 2 2 2
3|則可以替換|，|，|，|，|2 2 2 2

 offplan ，，，， · ，，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### C8902 ，換，，換可以，，換換，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|換|，|，|1 1 1 1
2|"password"，|換|可以|，|，|1 1 1 1
3|則可以替換|換|換|，|，|1 1 1 1

 offplan ，就可以， · 替換，， · ，換，，

 swap ，換，， · 換可以，， · 換換，，

 flip ，換，， · 換可以，， · 換換，，

 cut ，會，， · ，，，， · ，，，，

### D8901 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|，|，|，|1 1 1 1
2|"password"，|，|，|，|，|1 1 1 1
3|則可以替換|，|，|，|，|1 1 1 1

 offplan ，，，␠ · ，，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### D8902 ，，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|，|，|，|4 1 1 1
2|"password"，|，|，|，|，|3 1 1 1
3|則可以替換|，|，|，|，|3 1 1 1

 offplan ，換，可以 · 替，，， · ，，，，

 swap ，，，， · ，，，， · ，，，，

 flip ，，，， · ，，，， · ，，，，

 cut ，，，， · ，，，， · ，，，，

### E8901 在，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|在|，|，|，|3 3 3 3
2|"password"，|，|，|，|，|3 3 3 1
3|則可以替換|，|，|，|，|3 3 3 1

 offplan ：變，， · ，，，， · ，，，，

 swap 在，，， · ，，，， · ，，，，

 flip 在，，， · ，，，， · ，，，，

 cut 在，簡， · 替，，， · ，，，，

### E8902 ，換e換為換e換，換換換 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|，如果密碼是|，|換|e|換|3 1 1 1
2|"password"，|為|換|e|換|3 1 1 1
3|則可以替換|，|換|換|換|1 1 1 1

 offplan ，換可以替 · 換換換換 · 換，換換

 swap ，換e換 · 為換e換 · ，換換換

 flip ，換換換 · 為換e換 · ，換換換

 cut ，，e␠� · �␠�ee · ␠�␠�e，

## 180 train-s2856 

输入 女性洗手間中販賣經期用品，例如護 

原生 膚霜、護膚油、護膚 

原文 墊或棉條；男性洗手間中幾乎專

### A8901 �、，和，用，，等，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|，|和|3 4 3 3
2|護膚油|，|用|，|，|3 3 4 3
3|、護膚|等|，|，|，|4 4 4 4

 offplan �、護， · 洗用，等 · 等，，等

 swap �、，和 · ，，，， · 等，，，

 cut �、，， · ，，，， · ，，，，

### A8902 �、，洗液，經經期，，經 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|，|洗|2 2 2 2
2|護膚油|液|，|經|經|2 3 2 2
3|、護膚|期|，|，|經|2 2 2 2

 offplan �，，， · ，，，， · ，，，，

 swap �、洗經 · 、、，洗 · 護，經經

 cut �，，人 · 體，，人 · 體，，人

### B8901 �、避孕包、、包包、、避孕包 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|避孕|包|3 3 3 1
2|護膚油|、|、|包|包|3 3 3 1
3|、護膚|、|、|避孕|包|3 3 3 1

 offplan �、護霜 · 、乳，霜 · ，，粉霜

 swap �、避孕包 · 、、包包 · 、、避孕包

 flip �、避孕包 · 、、包包 · 、、避孕包

 cut �、ss · 、、ss · 、、ss

### B8902 �、，為何，，為何，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|，|為|2 1 1 1
2|護膚油|何|，|，|為|2 1 1 1
3|、護膚|何|，|，|為|2 1 1 1

 offplan �、、為 · 時、，為 · 何�非為

 swap �、，為 · 何，，為 · 何，，為

 flip �、，為 · 何，，為 · 何，，為

 cut �，，， · ，,，， · ，,，，

### C8901 �，避孕，牙，，等，並，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|，|避孕|，|2 2 2 2
2|護膚油|牙|，|，|等|2 2 2 2
3|、護膚|，|並|，|，|2 2 2 2

 offplan �，避孕避孕 · 藥，，等 · ，，，等

 swap �，避孕， · 牙，，等 · ，，，，

 flip �，避孕， · 牙，，等 · ，，，，

 cut �，，， · ，，，， · ，，，，

### C8902 �、、，等等，等，經，經 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|、|，|1 1 1 1
2|護膚油|等|等|，|等|1 1 1 1
3|、護膚|，|經|，|經|1 1 1 1

 offplan �、、， · 等，等等 · ，，，，

 swap �、、， · 等會，等 · ，，，，

 flip �、、， · 等等，等 · ，經，經

 cut �、、、 · 等、、等 · ，子，，

### D8901 �、，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|，|，|1 1 1 1
2|護膚油|，|，|，|，|1 1 1 1
3|、護膚|，|，|，|，|1 1 1 1

 offplan �、頭頭 · 油頭以及和 · 洗用品，，

 swap �、，， · ，，，， · ，，，，

 flip �、，， · ，，，， · ，，，，

 cut �，，， · ，，，， · ，，，，

### D8902 �、，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|，|，|1 1 1 1
2|護膚油|，|，|，|，|4 1 1 1
3|、護膚|，|，|，|，|1 1 1 1

 offplan �、巾洗 · 、、，可 · �洗↵↵，

 swap �、，， · ，，，， · ，，，，

 flip �、，， · ，，，， · ，，，，

 cut �，，， · ，，，， · ，，，，

### E8901 �、包避孕�、、包頭、、、 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|包|避孕|3 3 3 3
2|護膚油|�|、|、|包|3 3 3 3
3|、護膚|頭|、|、|、|3 3 3 3

 offplan �、粉、 · 牙、等、 · 牙、，，

 swap �、包避孕 · �、、包 · 頭、、、

 flip �、包避孕 · �、、包 · 頭、、、

 cut �，，， · ，，，， · ，，，，

### E8902 �、、洗頭、，產品標為e產品 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|膚霜、|�|、|、|洗|3 1 1 3
2|護膚油|頭|、|，|產品|3 1 1 3
3|、護膚|標|為|e|產品|4 3 1 3

 offplan �、、、 · 、粉↵↵紙 · 、應e，

 swap �、、洗 · 頭、，產品 · 的為e產品

 flip �、、洗 · 頭、，產品 · 標為e產品

 cut �、、、 · 、，，， · 等，e，

## 181 train-s3664 

输入 本計劃已發表了3款遊戲：NDS的最終幻想XII：歸來之翼（最終幻想XII的續篇）、PSP的最終幻想戰略版獅 

原生 子（最終幻想戰略版獅子）和 

原文 子戰爭（最終幻想戰略版的移植版

### A8901 子（（和�戰）獅版）（ 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|子|（|（|和|3 4 4 3
2|戰略版�|�|戰|）|�|3 4 4 3
3|�子）和|�|版|）|（|3 4 4 3

 offplan 子（（和 · ）戰）） · 和《，和

 swap 子（（和 · �戰）� · �版）（

 cut 子（（（ · 最終戰）） · 的戰（（

### A8902 王（（（�戰戰戰版））） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|王|（|（|（|3 2 2 2
2|戰略版�|�|戰|戰|戰|2 2 2 2
3|�子）和|版|）|）|）|2 2 2 2

 offplan 王（（� · �）戰戰 · 略））《

 swap 王（（（ · �戰戰戰 · 版）））

 cut 子（（s · ）））） · 和的（之

### B8901 子（戰戰版的））和的，與 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|子|（|戰|戰|1 1 1 1
2|戰略版�|版|的|）|）|3 1 1 1
3|�子）和|和|的|，|與|3 3 1 1

 offplan 王（版與 · �））） · ），，遊戲

 swap 子（戰戰 · 版的）） · 和和，與

 flip 子（戰戰 · 版的）） · 和的，與

 cut 子（和與 · �的）） · 和到o␠the

### B8902 王，，和PC，，，其中，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|王|，|，|和|2 1 1 1
2|戰略版�|PC|，|，|，|2 1 1 1
3|�子）和|其中|，|，|，|2 1 1 1

 offplan 王（�（ · �））） · 和遊戲）遊戲

 swap 王，，和 · PC，，， · 其中，，，

 flip 王，，和 · PC，，， · 其中，，，

 cut 子（、（ · 最終,␠Final， · 的,，，

### C8901 子2（和）後22、、，和 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|子|2|（|和|2 2 2 2
2|戰略版�|）|後|2|2|2 2 2 2
3|�子）和|、|、|，|和|2 2 2 2

 offplan 王（（和 · ）版）） · 和遊戲，和

 swap 子2（和 · ）後22 · 、，，，

 flip 子2（和 · ）後22 · 、、，，

 cut 子（（（ · 最終））） · 和，，，

### C8902 子（（（最終戰））和，，） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|子|（|（|（|3 1 1 1
2|戰略版�|最終|戰|）|）|3 1 1 1
3|�子）和|和|，|，|）|1 1 1 1

 offplan 子（（（ · 最終戰）） · 的版，）

 swap 子（（（ · 最終戰）） · 和版、）

 flip 子（（（ · 最終戰）） · ），，）

 cut 子（（（ · 最終））） · 和、的的

### D8901 王（（（最終）））和以及，和 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|王|（|（|（|1 1 1 1
2|戰略版�|最終|）|）|）|1 1 1 1
3|�子）和|和|以及|，|和|1 1 1 1

 offplan 王（（（ · 最終））） · 和以及以及以及

 swap 王（（（ · 最終戰）） · 和2，2

 flip 王（（（ · 最終））） · 和以及，和

 cut 王（（（ · 最終幻想）） · 和，，，

### D8902 王（（（最終戰戰戰略版版版 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|王|（|（|（|1 1 1 1
2|戰略版�|最終|戰|戰|戰|1 1 1 1
3|�子）和|略|版|版|版|1 1 1 1

 offplan 子（（� · �戰戰） · 的版，）

 swap 王（（（ · 最終戰戰戰 · 略版版版

 flip 王（（（ · 最終戰戰戰 · 略版版版

 cut 王（（和 · 最終�）） · 和和，的

### E8901 子（和和�的，獅））） 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|子|（|和|和|3 3 3 3
2|戰略版�|�|的|，|�|3 3 3 3
3|�子）和|�|）|）|）|4 3 3 3

 offplan 王（《以及 · �））） · ）、和《

 swap 子（和和 · �的，� · �）））

 flip 子（和和 · �的，� · �）））

 cut 子（（（ · 最終）的） · 戰））和

### E8902 王《和《�》《《》《《《 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|子（最終幻想|王|《|和|《|3 1 1 1
2|戰略版�|�|》|《|《|3 1 1 1
3|�子）和|》|《|《|《|1 1 1 1

 offplan 王（和（ · �））） · 和戰和遊戲

 swap 王《和《 · �》《《 · 》《《《

 flip 王《和《 · �》《《 · 》《《《

 cut 王（和和 · 的戰）戰 · 略）和）

## 182 train-s1870 

输入 除了做牛鼻栓，它的枝葉還可作藥 

原生 用，可治癮、癢、癢 

原文 材，夏秋季採用，晒乾或鮮用

### A8901 用，，的葉，，，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|，|，|的|4 4 4 4
2|癮、�|葉|，|，|，|4 4 4 4
3|�、癢|的|，|，|，|4 4 4 4

 offplan 用用樹， · 如用，， · ，用，，

 swap 用用，用 · 來藥，， · ，，，，

 cut 用，，， · ，␠,， · ，␠,，

### A8902 用來，治療風，，糖尿病，，，糖尿病 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|來|，|治療|2 2 2 2
2|癮、�|風|，|，|糖尿病|2 3 2 2
3|�、癢|，|，|，|糖尿病|2 2 2 2

 offplan 用，的的 · ，.，草 · ，，，的

 swap 用樹，治療 · 風，牛糖尿病 · ，，牛牛

 cut 用，，的 · ，，，鼻 · ，，，鼻

### B8901 用用用用用的，用來的葉草 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|用|用|用|3 1 3 1
2|癮、�|用|的|，|用|1 3 1 1
3|�、癢|來|的|葉|草|3 1 1 1

 offplan 用，用草 · 藥、，草 · 藥，，草

 swap 用用用用 · 用的，用 · 來的葉用

 flip 用用用用 · 用的，用 · 它的葉草

 cut 用的aa · ，的aa · ，的aa

### B8902 用，，，，，，為人，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|，|，|，|2 1 1 1
2|癮、�|，|，|，|為|2 1 1 1
3|�、癢|人|，|，|，|1 1 1 1

 offplan 用，↵↵␠� · 可用「可 · 作、↵↵在

 swap 用，，， · 如，，為 · ，，，，

 flip 用，，， · ，，，為 · 人，，，

 cut 用,，， · ，,,, · ,,,,

### C8901 用，，樹葉，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|，|，|樹|2 2 2 2
2|癮、�|葉|，|，|，|2 2 2 2
3|�、癢|，|，|，|，|2 2 2 2

 offplan 用，的等 · 。，，等 · ，，，，

 swap 用，，樹 · 葉，，， · ，，，，

 flip 用，，樹 · 葉，，， · ，，，，

 cut 用，，， · ，，，， · ，，，，

### C8902 用用，，在有，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|用|，|，|1 1 1 1
2|癮、�|在|有|，|，|1 1 1 1
3|�、癢|，|，|，|，|1 1 1 1

 offplan 用，，， · ，可，， · ，，，，

 swap 用用，， · 有有，， · ，，，，

 flip 用用，， · 在有，， · ，，，，

 cut 用，，的 · ，，，， · ，的，，

### D8901 用，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|，|，|，|1 1 1 1
2|癮、�|，|，|，|，|1 1 1 1
3|�、癢|，|，|，|，|1 1 1 1

 offplan 用用，和 · 用用，， · 用，，，

 swap 用，，， · ，，，， · ，，，，

 flip 用，，， · ，，，， · ，，，，

 cut 用，，, · ，，，, · ，，，,

### D8902 用，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|，|，|，|4 1 1 1
2|癮、�|，|，|，|，|1 1 1 1
3|�、癢|，|，|，|，|1 1 1 1

 offplan 用樹，， · 如用，可 · 作用，，

 swap 用，，， · ，，，， · ，，，，

 flip 用，，， · ，，，， · ，，，，

 cut 用，，， · ，，，， · ，，，，

### E8901 用，的草，，的，的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|，|的|草|4 3 3 3
2|癮、�|，|，|的|，|3 3 3 3
3|�、癢|的|，|，|，|3 3 3 3

 offplan 用，用， · 用，，， · 用，用，

 swap 用，的草 · ，，的， · 的，，，

 flip 用，的草 · ，，的， · 的，，，

 cut 用，，， · ，，，， · ，，，，

### E8902 用草药用，植物.，用草.用 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|用，可治|用|草|药|用|3 1 1 1
2|癮、�|，|植物|.|，|1 3 1 1
3|�、癢|用|草|.|用|1 1 1 1

 offplan 用，药， · 用草药， · 用草草它

 swap 用草药用 · ，植物.， · 用草.用

 flip 用草药用 · ，植物.， · 用草.用

 cut 用，.用 · 來a.␠the · ␠roota.␠the

## 183 train-s421 

输入 美國友邦保險深圳分公司總經理及香港副總裁鄭國成與其妻子及兒子於該酒家 

原生 的酒樓內，與客人共度一個下午， 

原文 飲茶後離開時，遭獨行槍手近

### A8901 的會，的於於，，於，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|會|，|的|4 3 4 3
2|，與客人共|於|於|，|，|4 4 4 4
3|度一個下午，|於|，|，|，|4 4 4 4

 offplan 的訂，的 · 確會，， · ，，，，

 swap 的會，的 · 會會，， · 於於，，

 cut 的行,的 · 在␠,, · 及␠,,

### A8902 的業開開業，開開會，開開 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|業|開|開|2 2 2 2
2|，與客人共|業|，|開|開|2 2 2 2
3|度一個下午，|會|，|開|開|2 2 2 2

 offplan 的業場， · 會，及酒 · 家公司業會

 swap 的業的開 · 業，,開 · 業，該酒

 cut 的.com的酒 · 樓酒酒人 · 間酒酒人

### B8901 的的飲酒後，飲酒後到酒酒 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|的|飲|酒|3 1 1 3
2|，與客人共|後|，|飲|酒|3 3 1 1
3|度一個下午，|後|到|酒|酒|1 1 3 1

 offplan 的的會酒 · 會2會酒 · 會，會酒

 swap 的的飲酒 · 後，飲酒 · 後到酒酒

 flip 的的飲酒 · 後，飲酒 · 後到酒酒

 cut 的的o酒 · 家到o酒 · 家的o酒

### B8902 的，，為其，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|，|，|為|2 1 1 1
2|，與客人共|其|，|，|，|2 1 1 1
3|度一個下午，|，|，|，|，|2 1 1 1

 offplan 的後開並 · 行其進行為 · 業的的為

 swap 的，，為 · 其，，， · ，，，，

 flip 的，，為 · 其，，， · ，，，，

 cut 的,,, · ,,,, · ,,,,

### C8901 的後2後門後，後，後，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|後|2|後|2 2 2 2
2|，與客人共|門|後|，|後|2 2 2 2
3|度一個下午，|，|後|，|後|2 2 2 2

 offplan 的後2並 · ，樓酒後 · 2，2後

 swap 的後2後 · ，後，後 · ，後，後

 flip 的後2後 · ，後，後 · ，後，後

 cut 的酒酒後 · ，後，後 · ，，，，

### C8902 共，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|共|，|，|，|3 1 1 1
2|，與客人共|，|，|，|，|1 1 1 1
3|度一個下午，|，|，|，|，|1 1 1 1

 offplan 共面了為 · ，，，， · ，，，，

 swap 的會，， · 於，，， · ，，，，

 flip 的，，， · ，，，， · ，，，，

 cut 的斯，會 · 中會，， · ，，，，

### D8901 的會，202220年，2 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|會|，|2|1 1 1 1
2|，與客人共|0|2|2|2|1 1 1 1
3|度一個下午，|0|年|，|2|1 1 1 1

 offplan 的後，及 · 其其與其 · 兒子的及及

 swap 的公司，2 · 0222 · 0年，2

 flip 的會，2 · 0222 · 0年，2

 cut 的，，, · ，，，, · ，，，,

### D8902 的後，，並，，，並，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|後|，|，|1 1 1 1
2|，與客人共|並|，|，|，|1 1 1 1
3|度一個下午，|並|，|，|，|1 1 1 1

 offplan 的後，， · ，，，， · ，，，，

 swap 的後，， · 並，，， · 並，，，

 flip 的後，， · 並，，， · 並，，，

 cut 的，,, · 及酒,, · 及酒,,

### E8901 的2的並進行，，，，，並並 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|2|的|並|4 4 3 1
2|，與客人共|進行|，|，|，|3 3 3 1
3|度一個下午，|，|，|並|並|3 3 3 1

 offplan 的會酒上 · 為，，， · ，公司公司，

 swap 的2的並 · 進行，，， · ，，並並

 flip 的2的並 · 進行，，， · ，，並並

 cut 的的2i · 2,2i · 2,2i

### E8902 的開e開e為e「e開e開 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|的酒樓內|的|開|e|開|3 3 1 3
2|，與客人共|e|為|e|「|1 3 1 1
3|度一個下午，|e|開|e|開|1 3 1 1

 offplan 的開e開 · e開e一個 · 酒開e開

 swap 的開e開 · e為e「 · 酒開e開

 flip 的開e開 · e為e「 · 酒開e開

 cut 的酒e␠the · eee酒 · 家酒e酒

## 184 train-s1069 

输入 這種類型的半導體也可通過配對的 

原生 電荷來控制電流，因此稱為「電 

原文 電子給體分子與電子受體分子來獲得。

### A8901 電，，來產生，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|，|來|3 4 4 3
2|電流，因此|產生|，|，|，|4 4 4 3
3|稱為「電|，|，|，|，|3 4 4 4

 offplan 電來來來 · 實現電，， · 這種電中，

 swap 電，來來 · 控制，，， · ，，，，

 cut 電電來電 · 電,,， · 在␠,的

### A8902 電來來設計，設計，設計，電，設計 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|來|來|設計|2 2 2 2
2|電流，因此|，|設計|，|設計|2 2 2 2
3|稱為「電|，|電|，|設計|2 2 2 2

 offplan 電來電2 · 來設計導0 · ，，，電

 swap 電來來設計 · ，設計，設計 · ，電，設計

 cut 電.S,es · 來來,的 · ,S,es

### B8901 電，電電的的電電的的電電 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|電|電|3 1 1 3
2|電流，因此|的|的|電|電|3 3 3 1
3|稱為「電|的|的|電|電|3 3 1 1

 offplan 電，，技術 · ，，相數 · ，來相數

 swap 電，電電 · 的的電電 · 的的電電

 flip 電，電電 · 的的電電 · 的的電電

 cut 電子o␠� · 和的oo · ，的o為

### B8902 電，，為其，，為其，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|，|為|2 1 1 1
2|電流，因此|其|，|，|為|2 1 1 1
3|稱為「電|其|，|，|為|2 1 1 1

 offplan 電來方法來 · 測設計進行設計 · 設計設計設計設計

 swap 電，，為 · 其，，為 · 其，，為

 flip 電，，為 · 其，，為 · 其，，為

 cut 電,，, · ，,,, · ,,,,

### C8901 電，，來控制，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|，|來|2 2 2 2
2|電流，因此|控制|，|，|，|2 2 2 2
3|稱為「電|，|，|，|，|2 2 2 2

 offplan 電來技術技術 · 來來來來 · 來來來來

 swap 電，，來 · 控制，，， · ，，，，

 flip 電，，來 · 控制，，， · ，，，，

 cut 電，，， · ，，，， · ，，，，

### C8902 電，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|，|，|3 1 1 1
2|電流，因此|，|，|，|，|1 1 1 1
3|稱為「電|，|，|，|，|1 1 1 1

 offplan 電來，來 · 控制電的， · 方向，，，

 swap 電來，， · ，出，， · ，，，，

 flip 電，，來 · 產生出，， · ，電，，

 cut 電片，， · 在會的的 · 電，的的

### D8901 電，，，，，，，，方式，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|，|，|1 1 1 1
2|電流，因此|，|，|，|，|1 1 1 1
3|稱為「電|，|方式|，|，|1 1 1 1

 offplan 電，來和 · 電電，， · 並，␠並

 swap 電，，， · ，，，， · ，方式，，

 flip 電，，， · ，，，， · ，方式，，

 cut 電，，, · ，，，, · ，，，,

### D8902 電設計，，在，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|設計|，|，|4 1 1 1
2|電流，因此|在|，|，|，|4 1 1 1
3|稱為「電|，|，|，|，|1 1 1 1

 offplan 電來，， · 以電，可以 · 通過電，，

 swap 電設計，， · 在，，， · ，，，，

 flip 電設計，， · 在，，， · ，，，，

 cut 電，,的 · 的，,, · 的,,,

### E8901 電，和來測，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|，|和|來|3 3 3 3
2|電流，因此|測|，|，|，|3 3 3 3
3|稱為「電|，|，|，|，|3 3 3 1

 offplan 電電來來 · 測化，器件 · 的的的的

 swap 電，和來 · 測，，， · ，，，，

 flip 電，和來 · 測，，， · ，，，，

 cut 電的和和 · 電的的的 · 來,的和

### E8902 電來電來實現電電電的轉電電 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|電荷來控制|電|來|電|來|4 1 1 3
2|電流，因此|實現|電|電|電|4 3 1 3
3|稱為「電|的|轉|電|電|3 1 1 3

 offplan 電來和來 · 控制電↵電 · 流傳↵↵的

 swap 電來電來 · 實現電電電 · 的轉電電

 flip 電來o來 · 實現電電電 · 的，電電

 cut 電o.來 · 實現oo電 · 流電o電

## 185 train-s2616 

输入 1991年，為了更好的接待日益增加的參觀者，政府宣布 

原生 將在首都北京的天安門地區建設一座新的 

原文 了為期10年經費8000

### A8901 將成立，，成為成為，的成為成為，的 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|成立|，|，|4 4 4 4
2|的天安門|成為|成為|，|的|4 4 4 4
3|地區建設一座新的|成為|成為|，|的|4 4 4 4

 offplan 將成立，的 · ，成為，， · ，，，，

 swap 將成立，號 · 稱為為， · 並成為，，

 cut 將設␠the， · 請␠␠the， · the␠␠the，

### A8902 將“，在首都␠�的將開，，將 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|“|，|在|2 2 2 2
2|的天安門|首都|␠�|的|將|2 1 2 2
3|地區建設一座新的|開|，|，|將|2 1 2 2

 offplan 將“，9 · 月，，7 · ”，，”

 swap 將，，在 · 城市在，在 · ，，，在

 cut 將T,人 · 參的,的 · 觀，,人

### B8901 將到以將會的到的年到到到 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|到|以|將|3 3 3 3
2|的天安門|會|的|到|的|3 3 3 3
3|地區建設一座新的|年|到|到|到|3 3 3 3

 offplan 在“以公园 · ””，公园 · 的的以公园

 swap 將到以將 · 會的到的 · 年到到到

 flip 將到以將 · 會的到的 · 年到到到

 cut 在到os · 上的os · 上的os

### B8902 將，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|，|，|，|2 1 1 1
2|的天安門|，|，|，|，|2 2 1 1
3|地區建設一座新的|，|，|，|，|2 1 1 1

 offplan 將“「「 · 」”」」 · 」「」」

 swap 將，，， · ，，，， · ，，，，

 flip 將，，， · ，，，， · ，，，，

 cut 將，，， · ，，，， · ，，，，

### C8901 將，，後，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|，|，|後|2 2 2 2
2|的天安門|，|，|，|，|2 2 2 2
3|地區建設一座新的|，|，|，|，|2 2 2 2

 offplan 將為，國家 · 的，，國家 · 的，，號

 swap 將，，後 · ，，，， · ，，，，

 flip 將，，後 · ，，，， · ，，，，

 cut 將，，， · ，，，， · ，，，，

### C8902 將出，，並會，，並會，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|出|，|，|3 1 1 1
2|的天安門|並|會|，|，|1 1 1 1
3|地區建設一座新的|並|會|，|，|1 1 1 1

 offplan 在了，， · ，，，， · ，，，，

 swap 在一個，， · ，會，， · ，，，，

 flip 將會，， · 並會，， · ，，，，

 cut 在克為， · 並的，， · ，會，，

### D8901 將，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|，|，|，|1 1 1 1
2|的天安門|，|，|，|，|1 1 1 1
3|地區建設一座新的|，|，|，|，|1 1 1 1

 offplan 將將在並 · 行設市的 · 兩，，並

 swap 將，，， · ，，，， · ，，，，

 flip 將，，， · ，，，， · ，，，，

 cut 將，，， · ，，，, · ，，，,

### D8902 將城市，，並，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|城市|，|，|1 1 1 1
2|的天安門|並|，|，|，|1 1 1 1
3|地區建設一座新的|，|，|，|，|1 1 1 1

 offplan 將，，， · ，，，， · ，，，，

 swap 將城市，， · 並，，， · ，，，，

 flip 將城市，， · 並，，， · ，，，，

 cut 將，，， · 的，，， · 的，，，

### E8901 在1，的東，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|在|1|，|的|4 4 4 3
2|的天安門|東|，|，|，|4 3 4 3
3|地區建設一座新的|，|，|，|，|3 3 3 3

 offplan 在建造，， · 並，，， · ，，，，

 swap 在1，的 · 東，，， · ，，，，

 flip 在1，的 · 東，，， · ，，的，

 cut 在的的， · ，的，， · ，的的，

### E8902 將「在，」」」」」「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|將在首都北京|將|「|在|，|3 1 1 1
2|的天安門|」|」|」|」|1 1 1 1
3|地區建設一座新的|」|「|「|「|1 1 1 1

 offplan 將「1， · 20國家」 · 府一個國家一個

 swap 將「在， · 」」」」 · 」「「「

 flip 將「在， · 」」」」 · 」「「「

 cut 將␠thee␠the · eee␠the · eee␠the

## 186 train-s3957 

输入 該預留位約有兩層樓深度，長時間有地下水滲入， 

原生 因此需要定期檢查，以確保其安全。此外， 

原文 最低一層經常被淹沒，政府產業署承

### A8901 因此導致，地下水位位的問題。。，。 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|導致|，|地下水|2 4 4 4
2|，以確保其|位|位|的|問題|4 4 4 3
3|安全。此外，|。|。|，|。|4 4 4 4

 offplan 因此導致，， · 導致位，在 · ，，，的

 swap 因此導致，地下水 · 位位的問題 · ，。，，

 cut 因此層有的 · 厚度層和， · 需要␠�層，

### A8902 因此需要，可將進行，進行預進行，進行 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|需要|，|可|2 2 2 2
2|，以確保其|將|進行|，|進行|2 2 2 2
3|安全。此外，|預|進行|，|進行|2 2 2 2

 offplan 因此需要預0 · .000 · 0000

 swap 因此需要，可 · 處進行，進行 · 時進行，地

 cut 因此為,人 · 體在，人 · 體␠在，體

### B8901 因此到水水位的時水位到水水 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|到|水|水|3 3 1 1
2|，以確保其|位|的|時|水|3 1 1 1
3|安全。此外，|位|到|水|水|3 1 1 1

 offplan 因此的會將 · 會地處在 · 地的，的

 swap 因此到水水 · 位的時水 · 位到水水

 flip 因此到可水 · 位的時水 · 位到水水

 cut 因此到os · 的的os · ，的os

### B8902 因此，，為防止，，，，，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|，|，|為|2 1 1 1
2|，以確保其|防止|，|，|，|2 1 1 1
3|安全。此外，|，|，|，|為|2 1 1 1

 offplan 因此水預該 · 是使用為為 · 水的，為

 swap 因此，，為 · 防止，，， · ，，，為

 flip 因此，，為 · 防止，，， · ，，，為

 cut 因此，，， · ，，，， · ，，，，

### C8901 對地地後層，，地基，地地下水 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|對|地|地|後|2 2 2 2
2|，以確保其|層|，|，|地|2 2 2 2
3|安全。此外，|基|，|地|地下水|2 2 2 2

 offplan 因此層需要可能會 · 有，，需要 · 要，，，

 swap 對地地後 · 層，地地 · 地下水，，地

 flip 對地地後 · 方，，地 · 基地，地

 cut 對，，後 · 期，，， · ，，，，

### C8902 對位，有時會，水位位，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|對|位|，|有|1 1 1 1
2|，以確保其|時|會|，|水|1 1 1 1
3|安全。此外，|位|位|，|，|1 1 1 1

 offplan 對位，， · 有有的， · 有但，，

 swap 因此層層將 · 會會，水 · 位會，壓力

 flip 因此會，有 · 時層，水 · 位會會會

 cut 因此會層的 · 水層水的 · 有會，的

### D8901 導致，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|導致|，|，|，|2 1 1 1
2|，以確保其|，|，|，|，|1 1 1 1
3|安全。此外，|，|，|，|，|1 1 1 1

 offplan 導致導致能， · 這，，， · ，，，，

 swap 導致，，， · ，，，， · ，，，，

 flip 導致，，， · ，，，， · ，，，，

 cut 會，，， · ，，，， · ，，，,

### D8902 因此，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|，|，|，|1 1 1 1
2|，以確保其|，|，|，|，|1 1 1 1
3|安全。此外，|，|，|，|，|1 1 1 1

 offplan 因此需要預需要 · 進行進行，進行 · 預預預預

 swap 因此，，， · ，，，， · ，，，，

 flip 因此，，， · ，，，， · ，，，，

 cut 因此，，的 · ，，，， · ，，，，

### E8901 因此，，地下水位，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|，|，|地下水|4 3 3 3
2|，以確保其|位|，|，|，|3 3 3 1
3|安全。此外，|，|，|，|，|3 3 3 3

 offplan 導致地可能， · 導致地地， · 地地地，

 swap 因此，，， · 位，，， · ，，，，

 flip 因此，，地下水 · 位，，， · ，，，，

 cut 因此的，， · ，，，， · ，，，，

### E8902 因此層e這的會e水位深度水層 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|因此需要定期檢查|因此|層|e|這|4 3 1 3
2|，以確保其|的|會|e|水|4 1 1 3
3|安全。此外，|位|深度|水|層|4 1 1 3

 offplan 因此會e會 · 導致造成o水 · 位損o損

 swap 因此層e這 · 的會e水 · 位深度水層

 flip 因此層e這 · 的會e水 · 位深度水層

 cut 因此␠thee␠well · 需要ee␠the · eeee

## 187 train-s2637 

输入 但丁稱他為「我的嚮導」、「我的老師」，隨著他與維吉爾越來越深入地獄， 

原生 他開始對自己產生了疑問，他問自己 

原文 書中的但丁對維吉爾的崇敬也

### A8901 他成為，的維，，，，」，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|成為|，|的|4 4 4 4
2|產生了疑問|維|，|，|，|4 4 4 4
3|，他問自己|，|」|，|，|4 4 4 4

 offplan 他成為，他 · 成為成為，他 · 成為成為，他

 swap 他成為，， · 維成為，的 · ，，，。

 cut 他變，， · 他␠�，， · 他␠，，

### A8902 他，，他，，「他，，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|，|，|他|2 2 2 2
2|產生了疑問|，|，|「|他|2 2 2 2
3|，他問自己|，|，|，|他|3 3 2 2

 offplan 他，他他 · ，，，他的 · ，，「他

 swap 他，他他 · ，，「他 · 」」」他

 cut 他，他語 · 文，，語 · 文，，語

### B8901 他到他他的「的後他的後」他」 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|到|他|他的|3 1 1 1
2|產生了疑問|「|的|後|他的|3 1 1 1
3|，他問自己|後|」|他|」|1 3 1 1

 offplan 他的他將 · 自己到生命傳 · 達到他他

 swap 他到他他的 · 「的後他的 · 後」他」

 flip 他到他他的 · 「的後他的 · 後」他」

 cut 他到o羅 · 的的oo · ，到oo

### B8902 他他，他，，，，，，，他 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|他|，|他|2 1 1 1
2|產生了疑問|，|，|，|，|2 1 1 1
3|，他問自己|，|，|，|他|2 1 1 1

 offplan 他他他他的 · ，「「卻 · 在了」」

 swap 他他，他 · ，，，， · ，，，他

 flip 他他，他 · ，，，， · ，，，他

 cut 他，，， · ，，，， · ，，，，

### C8901 他，他後來，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|，|他|後|2 2 2 2
2|產生了疑問|來|，|，|，|2 2 2 2
3|，他問自己|，|，|，|，|2 2 2 2

 offplan 他開始他也 · 成為的，的 · 他的，，，

 swap 他，他後 · 來，，， · ，，，，

 flip 他，他後 · 來，，， · ，，，，

 cut 他，，， · ，，，， · ，，，，

### C8902 他他，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|他|，|，|1 1 1 1
2|產生了疑問|，|，|，|，|1 1 1 1
3|，他問自己|，|，|，|，|1 1 1 1

 offplan 他他，， · 他他，， · 他他，，

 swap 他他，， · ，維，， · ，，，，

 flip 他他，， · ，，，， · ，，，，

 cut 他斯的， · 在，，， · ，，，，

### D8901 他，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|，|，|，|1 1 1 1
2|產生了疑問|，|，|，|，|1 1 1 1
3|，他問自己|，|，|，|，|1 1 1 1

 offplan 他，他他 · ，，，， · 他，，，

 swap 他，，， · ，，，， · ，，，，

 flip 他，，， · ，，，， · ，，，，

 cut 他，，， · ，，，， · ，，，，

### D8902 他他，，他，，，他，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|他|，|，|3 1 1 1
2|產生了疑問|他|，|，|，|1 1 1 1
3|，他問自己|他|，|，|，|3 1 1 1

 offplan 他終於他他 · 找到了「，了 · 。他。。

 swap 他他，， · 他，，， · 他，，，

 flip 他他，， · 他，，， · 他，，，

 cut 他他，的 · 的，，， · ，，，，

### E8901 他的的，他，，他，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|的|的|，|4 4 4 3
2|產生了疑問|他|，|，|他|4 3 4 1
3|，他問自己|，|，|，|，|4 4 4 1

 offplan 他開始也也 · 開始地了， · 他的，，

 swap 他的的， · 他，，他 · ，，，，

 flip 他的的， · 他，，他 · ，，，，

 cut 他的的， · 他的的，， · 他的，，，

### E8902 他他「「我了」」，「「「 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|他開始對自己|他|他|「|「|3 3 1 3
2|產生了疑問|我|了|」|」|3 1 1 3
3|，他問自己|，|「|「|「|3 3 1 3

 offplan 他他這他 · 這開始這他的 · 這他這他的

 swap 他他「「 · 我了」」 · ，「「「

 flip 他他「「 · 我了」」 · ，「「「

 cut 他oe「 · 我oo」 · ，ooo

## 188 train-s2039 

输入 80年代和90年代，隨著電腦軟硬體技術的進步，個人電腦的使用 

原生 範圍開始擴大，而個人電腦的使用者也 

原文 越來越廣泛，多媒體技術也開始成熟，電腦

### A8901 範，，範圍擴，，，擴，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|，|，|範|4 4 4 4
2|大，而個人|圍|擴|，|，|4 4 4 4
3|電腦的使用者也|，|擴|，|，|4 4 4 4

 offplan 範開始，， · 電腦成為，， · 電腦成為，，

 swap 範，，範 · ，擴，， · ，成為，，

 cut 範泛，， · 在␠�，， · ，␠�，，

### A8902 率數，數位，電腦電腦的，，電腦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|率|數|，|數|2 2 2 2
2|大，而個人|位|，|電腦|電腦|2 2 2 2
3|電腦的使用者也|的|，|，|電腦|2 2 2 2

 offplan 率數，， · ，0，電腦 · 的數數的

 swap 率數，數 · 位，電腦電腦 · 的，，的

 cut 率␠在,的 · 數也,的 · 數,,的

### B8901 率到電腦數量到電腦數位到電腦數 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|率|到|電腦|數|3 3 3 1
2|大，而個人|量|到|電腦|數|3 3 1 1
3|電腦的使用者也|位|到|電腦|數|3 3 1 1

 offplan 率開始以電腦 · 的的每的速度 · 增加升成長電腦

 swap 率到電腦數 · 量到電腦數 · 位到電腦數

 flip 率到電腦數 · 量到電腦數 · 位到電腦數

 cut 率到os · （到o计算机 · ）到o␠computer

### B8902 範，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|，|，|，|2 2 1 1
2|大，而個人|，|，|，|，|2 1 1 1
3|電腦的使用者也|，|，|，|，|2 1 1 1

 offplan 範增加，開始 · 出現到出現並 · 的的，並

 swap 範，，， · ，，，， · ，，，，

 flip 範，，， · ，，，， · ，，，，

 cut 範，，， · ，，，， · ，，，，

### C8901 範，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|，|，|，|2 2 2 2
2|大，而個人|，|，|，|，|2 2 2 2
3|電腦的使用者也|，|，|，|，|2 2 2 2

 offplan 範開始，數 · 量，，， · ，，，，

 swap 範，，， · ，，，， · ，，，，

 flip 範，，， · ，，，， · ，，，，

 cut 範，，， · ，，，， · ，，，，

### C8902 範開始了，也也，，，了了， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|開始|了|，|1 1 1 1
2|大，而個人|也|也|，|，|1 1 1 1
3|電腦的使用者也|，|了|了|，|1 1 1 1

 offplan 率已了， · 而電腦，， · ，字，，

 swap 率力了， · 電腦成為，的 · 應用，，，

 flip 範開始了， · 也也，， · ，了了，

 cut 範大了， · 也子的也 · 大大，，

### D8901 範，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|，|，|，|1 1 1 1
2|大，而個人|，|，|，|，|1 1 1 1
3|電腦的使用者也|，|，|，|，|1 1 1 1

 offplan 率開始，， · 電腦，，， · ，，，，

 swap 範，，， · ，，，， · ，，，，

 flip 範，，， · ，，，， · ，，，，

 cut 範，，， · ，，，， · ，，，,

### D8902 範，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|，|，|，|1 1 1 1
2|大，而個人|，|，|，|，|1 1 1 1
3|電腦的使用者也|，|，|，|，|1 1 1 1

 offplan 範也，， · 電腦，，， · ，，，，

 swap 範，，， · ，，，， · ，，，，

 flip 範，，， · ，，，， · ，，，，

 cut 範，，， · ，，，， · ，，，，

### E8901 開始，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|開始|，|，|，|4 4 4 4
2|大，而個人|，|，|，|，|3 3 3 1
3|電腦的使用者也|，|，|，|，|3 3 3 3

 offplan 率不斷率率 · 上升上升，， · 電腦電腦業，

 swap 開始，，， · ，，，， · ，，，，

 flip 開始，，， · ，，，， · ，，，，

 cut 開始，，， · ，，的， · ，，，，

### E8902 範了在了快速並e，電腦電腦e電腦 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|範圍開始擴|範|了|在|了|4 1 1 3
2|大，而個人|快速|並|e|，|3 3 1 3
3|電腦的使用者也|電腦|電腦|e|電腦|3 3 1 3

 offplan 範數技術了 · 大幅什麼的， · 而數e軟體

 swap 範了在了 · 快速並e， · 電腦電腦e電腦

 flip 範了在了 · 快速並e， · 電腦電腦e電腦

 cut 範，e了 · 從，e技術 · 的eee

## 189 train-s1064 

输入 這被用在基於內容的圖像檢索中，通過基 

原生 於內容的圖像檢索技術，可以將圖 

原文 於本地特徵的相似性的「例子查找」來

### A8901 於，的的圖，，，，來，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|，|的|的|3 4 4 4
2|像檢索技術|圖|，|，|，|3 4 4 4
3|，可以將圖|，|來|，|，|4 4 4 1

 offplan 於，，編 · 碼，，的 · ，，，技術

 swap 於，的的 · 語，，， · ，來，，

 cut 於的的的 · 圖變，， · 可以，，，

### A8902 於␠�圖對圖進行的內容分析搜索，搜索 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|␠�|圖|對|2 3 2 2
2|像檢索技術|圖|進行|的|內容|2 3 2 2
3|，可以將圖|分析|搜索|，|搜索|2 2 2 2

 offplan 於␠的圖圖 · 像庫庫庫 · 圖庫庫庫

 swap 於␠的圖對 · 圖進行進行內容 · 分析搜索，搜索

 cut 於␠�圖的 · 內容␠�，的 · 圖G,的

### B8901 於的的內容文的，內容的的，內容 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|的|的|內容|3 1 1 1
2|像檢索技術|文|的|，|內容|3 1 1 1
3|，可以將圖|的|的|，|內容|3 3 1 1

 offplan 於的庫庫 · ，的庫庫 · ，的庫庫

 swap 於的的內容 · 文的，內容 · 的的，內容

 flip 於的的內容 · 文的，內容 · 的的，內容

 cut 於的ss · ，的os · ，的os

### B8902 於，，為圖，，為圖，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|，|，|為|2 1 1 1
2|像檢索技術|圖|，|，|為|1 1 1 1
3|，可以將圖|圖|，|，|為|1 1 1 1

 offplan 於，的的 · 語，語， · 的，，並

 swap 於，，為 · 圖，，為 · 圖，，為

 flip 於，，為 · 圖，，為 · 圖，，為

 cut 於，，， · ，,，， · ，,，，

### C8901 於識，語的，，語的，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|識|，|語|2 2 2 2
2|像檢索技術|的|，|，|語|2 2 2 2
3|，可以將圖|的|，|，|，|2 2 2 2

 offplan 於識的的 · 圖，，技術 · ，，，，

 swap 於識，語 · 的，，語 · 的，，，

 flip 於識，語 · 的，，語 · 的，，，

 cut 於語，， · ，，，， · ，，，，

### C8902 於的的的圖，，，，可以，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|的|的|的|1 1 1 1
2|像檢索技術|圖|，|，|，|1 1 1 1
3|，可以將圖|，|可以|，|，|1 1 1 1

 offplan 於的的的 · 圖來，， · ，可以，，

 swap 於的，， · 可以可以，， · ，，，，

 flip 於的的， · 來可以，， · ，，，，

 cut 於的的的 · 圖，，， · ，會的的

### D8901 於的，的圖，，，，圖，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|的|，|的|1 1 1 1
2|像檢索技術|圖|，|，|，|1 1 1 1
3|，可以將圖|，|圖|，|，|1 1 1 1

 offplan 於識，， · 的，，， · ，，，，

 swap 於的，的 · 圖，，， · ，圖，，

 flip 於的，的 · 圖，，， · ，圖，，

 cut 於的，的 · 圖，，， · ，，，，

### D8902 於的，，可以可以，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|的|，|，|1 1 1 1
2|像檢索技術|可以|可以|，|，|1 1 1 1
3|，可以將圖|，|，|，|，|1 1 1 1

 offplan 於圖，， · 可以可以，可以 · ，，，，

 swap 於的，， · 可以可以，， · ，，，，

 flip 於的，， · 可以可以，， · ，，，，

 cut 於的，的 · 圖，，， · ，，，，

### E8901 於的，，來，和，來，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|的|，|，|3 3 3 3
2|像檢索技術|來|，|和|，|3 3 3 3
3|，可以將圖|來|，|，|，|3 3 3 3

 offplan 於技術的來 · 識識，來 · 從圖圖，

 swap 於的，， · 來，和， · 來，，，

 flip 於的，， · 來，和， · 來，，，

 cut 於的的和 · 圖的的的 · 對，的，

### E8902 於，的圖像和的圖像，的圖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|於內容的圖|於|，|的|圖|3 1 1 1
2|像檢索技術|像|和|的|圖|3 1 1 1
3|，可以將圖|像|，|的|圖|3 1 1 1

 offplan 於，的的 · 圖，對來 · 源圖數據的

 swap 於，的圖 · 像和的圖 · 像，的圖

 flip 於，的圖 · 像，的圖 · 像，的圖

 cut 於的的圖 · 像圖e圖 · 像圖e圖

## 190 train-s2877 

输入 每逢台灣省城隍爺聖誕，廟方配合政府慶 

原生 祝活動，都會舉辦各式各樣的廟會， 

原文 祝台灣光復節，舉行迎神繞境

### A8901 祝，，，，活動，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|，|，|，|4 4 4 4
2|舉辦各式各樣|，|活動|，|，|4 4 4 4
3|的廟會，|，|，|，|，|4 4 4 4

 offplan 祝，，， · ，並，， · ，，，，

 swap 祝，，， · ，活動，， · ，，，，

 cut 祝，，， · ，␠，， · ，␠，，

### A8902 祝要求，舉辦各式活動，廟會，，廟 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|要求|，|舉辦|2 2 2 2
2|舉辦各式各樣|各式|活動|，|廟|2 2 2 2
3|的廟會，|會|，|，|廟|2 2 2 2

 offplan 祝舉辦␠�， · ，，，廟 · 會，，廟

 swap 祝要求，廟 · 會，，廟 · 會，廟廟

 cut 祝日,城 · 隍，,城 · 隍神,隍

### B8901 祝，廟廟前的廟廟，，廟廟 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|，|廟|廟|3 1 1 1
2|舉辦各式各樣|前|的|廟|廟|1 1 1 1
3|的廟會，|，|，|廟|廟|1 1 1 1

 offplan 祝，政府大 · 都，台大 · 、、台大

 swap 祝，廟廟 · 前的廟廟 · ，，廟廟

 flip 祝，廟廟 · 前的廟廟 · 會，廟廟

 cut 祝的os · ，的os · ，的os

### B8902 祝，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|，|，|，|2 1 1 1
2|舉辦各式各樣|，|，|，|，|2 1 2 2
3|的廟會，|，|，|，|，|2 2 1 2

 offplan 祝，，並 · 於，在為 · 廟，，為

 swap 祝，，， · ，，，， · ，，，，

 flip 祝，，， · ，，，， · ，，，，

 cut 祝,，， · ，,，, · ，,，,

### C8901 祝，並並無，，後來，，後 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|，|並|並|2 2 2 2
2|舉辦各式各樣|無|，|，|後|2 2 2 2
3|的廟會，|來|，|，|後|2 2 2 2

 offplan 祝，祈並 · 願，，願 · 願，，願

 swap 祝，並並 · 無，，後 · 來，，後

 flip 祝，並並 · 無，，後 · 來，，後

 cut 祝，，活動 · 內容，，， · ，，，，

### C8902 祝會，活動內容會，，，會，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|會|，|活動|1 1 1 1
2|舉辦各式各樣|內容|會|，|，|1 1 1 1
3|的廟會，|，|會|，|，|1 1 1 1

 offplan 祝開，， · 廟會，， · 廟會，，

 swap 祝會，， · 會會，， · 會會，，

 flip 祝會，活動 · 內容會，， · ，會，，

 cut 祝，，， · ，會，， · ，會，，

### D8901 祝，，，，，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|，|，|，|1 1 1 1
2|舉辦各式各樣|，|，|，|，|1 1 1 1
3|的廟會，|，|，|，|，|1 1 1 1

 offplan 祝，，， · ，推出以並 · 列、並並

 swap 祝，，， · ，，，， · ，，，，

 flip 祝，，， · ，，，， · ，，，，

 cut 祝，，， · ，，，， · ，，，,

### D8902 祝台，，廟廟，，廟廟，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|台|，|，|1 1 1 1
2|舉辦各式各樣|廟|廟|，|，|1 1 1 1
3|的廟會，|廟|廟|，|，|1 1 1 1

 offplan 祝活動，， · 都會，，， · 會，，，

 swap 祝台，， · 廟廟，， · 廟廟，，

 flip 祝台，， · 廟廟，， · 廟廟，，

 cut 祝，，， · ，，，， · ，，，，

### E8901 祝，，的廟，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|，|，|的|4 3 4 4
2|舉辦各式各樣|廟|，|，|，|3 3 3 3
3|的廟會，|，|，|，|，|3 3 3 3

 offplan 祝，要求， · 廟，廟， · 廟，，，

 swap 祝，，的 · 廟，，， · ，，，，

 flip 祝，，的 · 廟，，， · ，，，，

 cut 祝，，， · ，，，， · ，，，，

### E8902 祝活動大，都廟「廟，廟廟， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|祝活動，都會|祝|活動|大|，|3 3 1 1
2|舉辦各式各樣|都|廟|「|廟|3 3 1 3
3|的廟會，|，|廟|廟|，|3 3 1 3

 offplan 祝，活動， · 活動廟活動， · 廟廟活動，

 swap 祝活動大， · 都廟「廟 · ，廟廟，

 flip 祝活動大， · 都廟「廟 · ，廟大，

 cut 祝，，， · ，會e， · ，，e，

## 191 train-s2344 

输入 五一湖是一個位於中國湖北省武漢市的淡水湖，面 

原生 積約100平方千米，是中國最大的淡水 

原文 積約為3.95平方千米，屬於長

### A8901 積，，在中國湖，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|，|，|在|2 4 1 1
2|0平方千米，|中國|湖|，|，|1 4 4 1
3|是中國最大的淡水|，|，|，|，|1 4 4 4

 offplan 積，，的 · 湖湖，湖 · 面面，，

 swap 積，，， · ，，，， · ，0，，

 cut 積積，上 · 級湖湖， · 湖湖，，

### A8902 積湖湖湖面為，湖水␠=，湖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|湖|湖|湖|2 2 2 2
2|0平方千米，|面|為|，|湖|2 2 2 2
3|是中國最大的淡水|水|␠=|，|湖|2 3 2 2

 offplan 積動湖湖 · 面␠面积湖 · 面0oga湖

 swap 積為湖湖 · 面面积面积湖 · 面為為為

 cut 積為，的 · 湖，，湖 · 面，，湖

### B8901 積湖湖湖面2為湖面的，湖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|湖|湖|湖|3 3 1 1
2|0平方千米，|面|2|為|湖|1 3 1 1
3|是中國最大的淡水|面|的|，|湖|1 1 1 1

 offplan 積，湖面 · ，1面积平方公里 · ，。，湖

 swap 積湖湖湖 · 面2為湖 · 水的，湖

 flip 積湖湖湖 · 面2為湖 · 面的，湖

 cut 積湖o湖 · ，的o湖 · ，湖o湖

### B8902 積，，為中國，，為中國，，為 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|，|，|為|2 1 1 1
2|0平方千米，|中國|，|，|為|2 1 1 1
3|是中國最大的淡水|中國|，|，|為|2 1 1 1

 offplan 積22湖 · ，2面积湖 · ，2湖湖

 swap 積，，為 · 中國，，為 · 中國，，為

 flip 積，，為 · 中國，，為 · 中國，，為

 cut 積，，湖 · 水湖，湖 · 面，，，

### C8901 積，，湖面，，湖深，，湖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|，|，|湖|2 2 2 2
2|0平方千米，|面|，|，|湖|2 2 2 2
3|是中國最大的淡水|深|，|，|湖|2 2 2 2

 offplan 積，，湖 · ，，，湖 · ，，，湖

 swap 積，0湖 · 面，，湖 · 心，，湖

 flip 積，，湖 · 面，，湖 · 心，，湖

 cut 積湖，湖 · 面，，湖 · 面，，湖

### C8902 積湖，，湖湖湖，，湖，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|湖|，|，|1 1 1 1
2|0平方千米，|湖|湖|湖|，|1 1 1 1
3|是中國最大的淡水|，|湖|，|，|1 1 1 1

 offplan 積湖，， · 湖數為， · 湖湖，，

 swap 積湖，， · 湖長一個， · 湖湖。，

 flip 積為，， · 湖湖湖， · ，面，，

 cut 積為湖為 · ，，，， · ，為，，

### D8901 積，湖，水，湖，湖湖，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|，|湖|，|2 1 1 1
2|0平方千米，|水|，|湖|，|1 1 1 1
3|是中國最大的淡水|湖|湖|，|，|1 1 1 1

 offplan 積，湖， · 面积，，， · ，，，，

 swap 積，湖， · 水，湖， · 湖，，，

 flip 積，湖， · 水，湖， · 湖湖，，

 cut 積湖，， · 湖，，， · 湖，，，

### D8902 積湖，，湖湖，，湖湖，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|湖|，|，|1 1 1 1
2|0平方千米，|湖|湖|，|，|1 1 1 1
3|是中國最大的淡水|湖|湖|，|，|1 1 1 1

 offplan 積湖，， · 湖湖，， · 湖湖，湖

 swap 積湖，， · 湖湖，， · 湖湖，，

 flip 積湖，， · 湖湖，， · 湖湖，，

 cut 積湖，， · 湖湖，， · 。湖，，

### E8901 積，，湖面，，，，，，， 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|，|，|湖|3 3 3 3
2|0平方千米，|面|，|，|，|3 3 3 3
3|是中國最大的淡水|，|，|，|，|3 3 3 3

 offplan 積，湖湖 · 面，，， · ，，，，

 swap 積，，湖 · 面，，， · ，，，，

 flip 積，，湖 · 面，，， · ，，，，

 cut 積，，湖 · 面，，， · ，，，，

### E8902 積長湖湖面面积湖面积為湖湖湖 

块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向
---|---|---|---|---|---|---
1|積約10|積|長|湖|湖|4 1 1 1
2|0平方千米，|面|面积|湖|面积|3 1 1 3
3|是中國最大的淡水|為|湖|湖|湖|3 1 1 1

 offplan 積長湖湖 · 面為湖面积 · 為湖為湖

 swap 積長湖湖 · 面面积湖面积 · 為湖湖湖

 flip 積長湖湖 · 面面积湖面积 · 為湖湖湖

 cut 積湖湖湖 · 面湖e湖 · 面湖e湖
