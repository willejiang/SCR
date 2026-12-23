# F9001 first examples and first focus-set positive edge failures by stratum

Input shown pretokenized. Addresses are one-based. R columns are auxiliary probes. P is the predicted top target, not the final decoder address. Extra references cover three rows only. Edited rows are selected from reference positions. Arrows below use retrieved C words.

## testvoice0act — Max politely warned Evan .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Max|Max|SUBJ|AGENT|Z1.3|AGENT|Z1.3|AGENT|Z1.3|
|Z1.2|politely|politely|ADV|MOD|Z1.3|MOD|Z1.3|MOD|Z1.3|
|Z1.3|warned|warned|ROOT|PRED|Z1.3|PRED|Z1.3|PRED|Z1.3|
|Z1.4|Evan|Evan|OBJ|PATIENT|Z1.3|PATIENT|Z1.3|PATIENT|Z1.3|
|Z1.5|.|.|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|

**out** Max[AGENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Evan[PATIENT]→warned

**swapSem** Max[AGENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Evan[PATIENT]→warned

**swapR** Max[PATIENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Evan[AGENT]→warned

**swapP** Max[AGENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Evan[PATIENT]→warned

## testvoice0pass — Evan was politely warned by Max .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Evan|Evan|SUBJ|PATIENT|Z1.4|PATIENT|Z1.4|PATIENT|Z1.4|
|Z1.2|was|was|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.3|politely|politely|ADV|MOD|Z1.4|MOD|Z1.4|MOD|Z1.4|
|Z1.4|warned|warned|ROOT|PRED|Z1.4|PRED|Z1.4|PRED|Z1.4|
|Z1.5|by|by|OTHER|OTHER|Z1.4|OTHER|-|OTHER|-|
|Z1.6|Max|Max|ADV|AGENT|Z1.4|AGENT|Z1.4|AGENT|Z1.4|
|Z1.7|.|.|OTHER|OTHER|Z1.4|OTHER|-|OTHER|-|

**out** Evan[PATIENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Max[AGENT]→warned

**swapSem** Evan[PATIENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Max[AGENT]→warned

**swapR** Evan[AGENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Max[PATIENT]→warned

**swapP** Evan[PATIENT]→warned / politely[MOD]→warned / warned[PRED]→warned / Max[AGENT]→warned

## testattr0 — Sara placed the silver bottle beside the orange chair .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Sara|Sara|SUBJ|AGENT|Z1.2|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|placed|placed|ROOT|PRED|Z1.2|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|OTHER|OTHER|Z1.5|OTHER|-|OTHER|-|
|Z1.4|silver|silver|ATTR|ATTR|Z1.5|ATTR|Z1.5|ATTR|Z1.5|
|Z1.5|bottle|bottle|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.6|beside|beside|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.7|the|the|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.8|orange|orange|ATTR|ATTR|Z1.9|ATTR|Z1.9|ATTR|Z1.9|
|Z1.9|chair|chair|ADV|MOD|Z1.2|MOD|Z1.2|MOD|Z1.2|
|Z1.10|.|.|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|

**out** Sara[AGENT]→placed / placed[PRED]→placed / silver[ATTR]→bottle / bottle[PATIENT]→placed / orange[ATTR]→chair / chair[MOD]→placed

**swapSem** Sara[AGENT]→placed / placed[PRED]→placed / silver[ATTR]→bottle / bottle[PATIENT]→placed / orange[ATTR]→chair / chair[MOD]→placed

**swapR** Sara[AGENT]→placed / placed[PRED]→placed / silver[ATTR]→bottle / bottle[PATIENT]→placed / orange[ATTR]→chair / chair[MOD]→placed

**swapP** Sara[AGENT]→placed / placed[PRED]→placed / silver[ATTR]→chair / bottle[PATIENT]→placed / orange[ATTR]→bottle / chair[MOD]→placed

**forceP** Sara[AGENT]→placed / placed[PRED]→placed / silver[ATTR]→chair / bottle[PATIENT]→placed / orange[ATTR]→bottle / chair[MOD]→placed

## testcoord2 — Sam moved the bag to point ( y = 15 , x = 41 ) .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Sam|Sam|SUBJ|AGENT|Z1.2|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|moved|moved|ROOT|PRED|Z1.2|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|OTHER|OTHER|Z1.4|OTHER|-|OTHER|-|
|Z1.4|bag|bag|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.5|to|to|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.6|point|point|ADV|GOAL|Z1.2|GOAL|Z1.2|GOAL|Z1.2|
|Z1.7|(|(|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.8|y|y|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.9|=|=|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.10|15|1925|COMP|Y|Z1.6|Y|Z1.6|Y|Z1.6|
|Z1.11|,|,|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.12|x|x|OTHER|OTHER|Z1.14|OTHER|-|OTHER|-|
|Z1.13|=|=|OTHER|OTHER|Z1.9|OTHER|-|OTHER|-|
|Z1.14|41|1952|COMP|X|Z1.6|X|Z1.6|X|Z1.6|
|Z1.15|)|)|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.16|.|.|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|

**out** Sam[AGENT]→moved / moved[PRED]→moved / bag[PATIENT]→moved / point[GOAL]→moved / 1925[Y]→point / 1952[X]→point

**swapSem** Sam[AGENT]→moved / moved[PRED]→moved / bag[PATIENT]→moved / point[GOAL]→moved / 1925[Y]→point / 1952[X]→point

**swapR** Sam[AGENT]→moved / moved[PRED]→moved / bag[PATIENT]→moved / point[GOAL]→moved / 1925[X]→point / 1952[Y]→point

**swapP** Sam[AGENT]→moved / moved[PRED]→moved / bag[PATIENT]→moved / point[GOAL]→moved / 1925[Y]→point / 1952[X]→point

## testnest1 — Sara said that Emma believed that Bob followed Zoe .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Sara|Sara|SUBJ|AGENT|Z1.2|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|said|said|ROOT|PRED|Z1.2|PRED|Z1.2|PRED|Z1.2|
|Z1.3|that|that|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z2.1|Emma|Emma|SUBJ|AGENT|Z2.2|AGENT|Z2.2|AGENT|Z2.2|
|Z2.2|believed|believed|COMP|PRED|Z1.2|CLAUSE|Z1.2|CLAUSE|Z1.2|
|Z2.3|that|that|OTHER|OTHER|Z2.2|OTHER|-|OTHER|-|
|Z3.1|Bob|Bob|SUBJ|AGENT|Z3.2|AGENT|Z3.2|AGENT|Z3.2|
|Z3.2|followed|followed|COMP|CLAUSE|Z1.2|CLAUSE|Z1.2|CLAUSE|Z2.2|
|Z3.3|Zoe|Zoe|OBJ|PATIENT|Z3.2|PATIENT|Z3.2|PATIENT|Z3.2|
|Z3.4|.|.|OTHER|OTHER|Z3.2|OTHER|-|OTHER|-|

**out** Sara[AGENT]→said / said[PRED]→said / Emma[AGENT]→believed / believed[CLAUSE]→said / Bob[AGENT]→followed / followed[CLAUSE]→said / Zoe[PATIENT]→followed

**local** Sara[AGENT]→said / said[PRED]→said / Emma[AGENT]→believed / believed[PRED]→believed / Bob[AGENT]→followed / followed[CLAUSE]→followed / Zoe[PATIENT]→followed

## flash0_0 — Alice rapidly reviewed the lengthy report in the quiet office before the deadline .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Alice|Alice|SUBJ|AGENT|Z1.3|AGENT|Z1.3|AGENT|Z1.3|
|Z1.2|rapidly|quickly|ADV|MOD|Z1.3|MOD|Z1.3|OTHER|-|
|Z1.3|reviewed|訄書|ROOT|PRED|Z1.3|PRED|Z1.3|PRED|Z1.3|
|Z1.4|the|the|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|
|Z1.5|lengthy|lengthy|ATTR|ATTR|Z1.6|ATTR|Z1.6|OTHER|-|
|Z1.6|report|report|OBJ|PATIENT|Z1.3|PATIENT|Z1.3|PATIENT|Z1.3|
|Z1.7|in|in|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.8|the|the|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|
|Z1.9|quiet|quietly|ATTR|ATTR|Z1.6|ATTR|Z1.6|OTHER|-|
|Z1.10|office|office|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.11|before|before|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|
|Z1.12|the|the|OTHER|OTHER|Z1.10|OTHER|-|OTHER|-|
|Z1.13|deadline|訄書|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.14|.|.|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|

**out** Alice[AGENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / lengthy[ATTR]→report / report[PATIENT]→訄書 / quietly[ATTR]→report

**swapSem** Alice[PATIENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / lengthy[ATTR]→report / report[PATIENT]→訄書 / quietly[ATTR]→report

**swapR** Alice[PATIENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / lengthy[ATTR]→report / report[AGENT]→訄書 / quietly[ATTR]→訄書

**swapP** Alice[AGENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / lengthy[ATTR]→report / report[PATIENT]→訄書 / quietly[ATTR]→report

## flash2_0 — Carol quietly organized the important meeting in the large hall during the morning .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|Carol|Carol|SUBJ|AGENT|Z1.3|PATIENT|Z1.3|AGENT|Z1.3|
|Z1.2|quietly|quietly|ADV|MOD|Z1.3|MOD|Z1.3|OTHER|-|
|Z1.3|organized|醫生|ROOT|PRED|Z1.3|PRED|Z1.3|PRED|Z1.3|
|Z1.4|the|the|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.5|important|important|ATTR|ATTR|Z1.6|ATTR|Z1.6|OTHER|-|
|Z1.6|meeting|cars|OBJ|PATIENT|Z1.3|PATIENT|Z1.3|PATIENT|Z1.3|
|Z1.7|in|in|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.8|the|the|OTHER|OTHER|Z1.10|OTHER|-|OTHER|-|
|Z1.9|large|large|ATTR|ATTR|Z1.10|ATTR|Z1.10|OTHER|-|
|Z1.10|hall|hall|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.11|during|during|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.12|the|the|OTHER|OTHER|Z1.10|OTHER|-|OTHER|-|
|Z1.13|morning|morning|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.14|.|.|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|

**out** Carol[PATIENT]→醫生 / quietly[MOD]→醫生 / 醫生[PRED]→醫生 / important[ATTR]→cars / cars[PATIENT]→醫生 / large[ATTR]→hall

**swapSem** Carol[PATIENT]→醫生 / quietly[MOD]→醫生 / 醫生[PRED]→醫生 / important[ATTR]→cars / cars[PATIENT]→醫生 / large[ATTR]→hall

**swapR** Carol[PATIENT]→醫生 / quietly[MOD]→醫生 / 醫生[PRED]→醫生 / important[ATTR]→cars / cars[AGENT]→醫生 / large[ATTR]→hall

**swapP** Carol[PATIENT]→醫生 / quietly[MOD]→醫生 / 醫生[PRED]→醫生 / important[ATTR]→cars / cars[PATIENT]→醫生 / large[ATTR]→hall

## flash0_1 — The lengthy report was rapidly reviewed by Alice in the quiet office before the deadline .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|The|The|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|
|Z1.2|lengthy|lengthy|ATTR|ATTR|Z1.3|ATTR|Z1.3|OTHER|-|
|Z1.3|report|report|SUBJ|AGENT|Z1.6|PATIENT|Z1.6|PATIENT|Z1.6|
|Z1.4|was|was|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.5|rapidly|quickly|ADV|MOD|Z1.6|MOD|Z1.6|OTHER|-|
|Z1.6|reviewed|訄書|ROOT|PRED|Z1.6|PRED|Z1.6|PRED|Z1.6|
|Z1.7|by|by|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.8|Alice|Alice|SUBJ|AGENT|Z1.6|AGENT|Z1.6|AGENT|Z1.6|
|Z1.9|in|in|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.10|the|the|OTHER|OTHER|Z1.12|OTHER|-|OTHER|-|
|Z1.11|quiet|quietly|ATTR|ATTR|Z1.6|ATTR|Z1.6|OTHER|-|
|Z1.12|office|office|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.13|before|before|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|
|Z1.14|the|the|OTHER|OTHER|Z1.8|OTHER|-|OTHER|-|
|Z1.15|deadline|訄書|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.16|.|.|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|

**out** lengthy[ATTR]→report / report[PATIENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / Alice[AGENT]→訄書 / quietly[ATTR]→訄書

**swapSem** lengthy[ATTR]→report / report[AGENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / Alice[AGENT]→訄書 / quietly[ATTR]→訄書

**swapR** lengthy[ATTR]→report / report[AGENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / Alice[AGENT]→訄書 / quietly[ATTR]→訄書

**swapP** lengthy[ATTR]→report / report[PATIENT]→訄書 / quickly[MOD]→訄書 / 訄書[PRED]→訄書 / Alice[AGENT]→訄書 / quietly[ATTR]→訄書

## flash1_1 — The broken machine was carefully repaired by Bob in the crowded workshop after the inspection .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|The|The|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|
|Z1.2|broken|鳳凰|ATTR|ATTR|Z1.3|ATTR|Z1.3|OTHER|-|
|Z1.3|machine|訄書|SUBJ|AGENT|Z1.6|AGENT|Z1.6|PATIENT|Z1.6|
|Z1.4|was|was|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.5|carefully|carefully|ADV|MOD|Z1.6|MOD|Z1.6|OTHER|-|
|Z1.6|repaired|爾炘|ROOT|PRED|Z1.6|PRED|Z1.6|PRED|Z1.6|
|Z1.7|by|by|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|
|Z1.8|Bob|Bob|ADV|AGENT|Z1.6|AGENT|Z1.6|AGENT|Z1.6|
|Z1.9|in|in|OTHER|OTHER|Z1.11|OTHER|-|OTHER|-|
|Z1.10|the|the|OTHER|OTHER|Z1.11|OTHER|-|OTHER|-|
|Z1.11|crowded|crowded|ATTR|ATTR|Z1.3|ATTR|Z1.3|OTHER|-|
|Z1.12|workshop|訄書|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.13|after|after|ADV|MOD|Z1.8|OTHER|-|OTHER|-|
|Z1.14|the|the|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|
|Z1.15|inspection|Alice|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.16|.|.|OTHER|OTHER|Z1.15|OTHER|-|OTHER|-|

**out** 鳳凰[ATTR]→訄書 / 訄書[AGENT]→爾炘 / carefully[MOD]→爾炘 / 爾炘[PRED]→爾炘 / Bob[AGENT]→爾炘 / crowded[ATTR]→訄書

**swapSem** 鳳凰[ATTR]→訄書 / 訄書[AGENT]→爾炘 / carefully[MOD]→爾炘 / 爾炘[PRED]→爾炘 / Bob[AGENT]→爾炘 / crowded[ATTR]→訄書

**swapR** 鳳凰[ATTR]→訄書 / 訄書[AGENT]→爾炘 / carefully[MOD]→爾炘 / 爾炘[PRED]→爾炘 / Bob[AGENT]→爾炘 / crowded[ATTR]→訄書

**swapP** 鳳凰[ATTR]→訄書 / 訄書[AGENT]→爾炘 / carefully[MOD]→爾炘 / 爾炘[PRED]→爾炘 / Bob[AGENT]→爾炘 / crowded[ATTR]→訄書

## GUM_whow_basil-50 — This is called " bolting " and is more likely to happen when there 's extra sunshine .

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|This|This|SUBJ|AGENT|Z1.3|PATIENT|Z1.3|PATIENT|Z1.3|
|Z1.2|is|is|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.3|called|called|ROOT|PRED|Z1.3|PRED|Z1.3|PRED|Z1.3|
|Z1.4|"|"|OTHER|OTHER|Z1.5|OTHER|-|OTHER|-|
|Z1.5|bolting|會場|COMP|CLAUSE|Z1.3|CLAUSE|Z1.3|CLAUSE|Z1.3|
|Z1.6|"|"|OTHER|OTHER|Z1.5|OTHER|-|OTHER|-|
|Z1.7|and|and|OTHER|OTHER|Z1.12|OTHER|-|OTHER|-|
|Z1.8|is|is|OTHER|OTHER|Z1.3|OTHER|-|OTHER|-|
|Z1.9|more|more|ADV|MOD|Z1.10|MOD|Z1.10|MOD|Z1.10|
|Z1.10|likely|likely|ADV|MOD|Z1.3|MOD|Z1.12|OTHER|-|
|Z1.11|to|to|OTHER|OTHER|Z1.12|OTHER|-|OTHER|-|
|Z1.12|happen|happen|COMP|CLAUSE|Z1.3|CLAUSE|Z1.3|CLAUSE|Z1.10|
|Z1.13|when|when|ADV|MOD|Z1.13|MOD|Z1.12|MOD|Z1.15|
|Z1.14|there|there|OTHER|OTHER|Z1.12|OTHER|-|OTHER|-|
|Z1.15|'s|'s|OTHER|OTHER|Z1.5|OTHER|-|CLAUSE|Z1.10|
|Z1.16|extra|extra|ATTR|ATTR|Z1.17|ATTR|Z1.17|ATTR|Z1.17|
|Z1.17|sunshine|Anna|OTHER|OTHER|Z1.14|OTHER|-|AGENT|Z1.15|
|Z1.18|.|.|OTHER|OTHER|Z1.12|OTHER|-|OTHER|-|

**out** This[PATIENT]→called / called[PRED]→called / 會場[CLAUSE]→called / more[MOD]→likely / likely[MOD]→happen / happen[CLAUSE]→called / when[MOD]→happen / extra[ATTR]→Anna

## train-s79 — 2001 年 時 ， 舊 議會 大樓 的 遺跡 在 一 次 挖掘 中 被 發現 。

|row|input|C|R syntax|R semantic|P|decoded role|decoded head|weak label|weak head|
|---|---|---|---|---|---|---|---|---|---|
|Z1.1|2001|1920|ATTR|ATTR|Z1.2|ATTR|Z1.2|ATTR|Z1.2|
|Z1.2|年|年|OTHER|OTHER|Z1.2|OTHER|-|OTHER|-|
|Z1.3|時|時|OTHER|OTHER|Z1.16|OTHER|-|OTHER|-|
|Z1.4|，|，|OTHER|OTHER|Z1.16|OTHER|-|OTHER|-|
|Z1.5|舊|懷舊|OTHER|OTHER|Z1.6|OTHER|-|OTHER|-|
|Z1.6|議會|議會|OTHER|OTHER|Z1.16|OTHER|-|OTHER|-|
|Z1.7|大樓|大樓|OTHER|OTHER|Z1.10|OTHER|-|OTHER|-|
|Z1.8|的|的|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|
|Z1.9|遺跡|爾炘|OTHER|OTHER|Z1.16|OTHER|-|PATIENT|Z1.16|
|Z1.10|在|在|OTHER|OTHER|Z1.16|CLAUSE|Z1.16|OTHER|-|
|Z1.11|一|一|ATTR|ATTR|Z1.12|ATTR|Z1.12|ATTR|Z1.13|
|Z1.12|次|次|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|
|Z1.13|挖掘|Leo|COMP|CLAUSE|Z1.16|CLAUSE|Z1.16|OTHER|-|
|Z1.14|中|中|OTHER|OTHER|Z1.13|CLAUSE|Z1.13|OTHER|-|
|Z1.15|被|被|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|
|Z1.16|發現|發現|ROOT|PRED|Z1.16|PRED|Z1.16|PRED|Z1.16|
|Z1.17|。|。|OTHER|OTHER|Z1.13|OTHER|-|OTHER|-|

**out** 1920[ATTR]→年 / 在[CLAUSE]→發現 / 一[ATTR]→次 / Leo[CLAUSE]→發現 / 中[CLAUSE]→Leo / 發現[PRED]→發現
