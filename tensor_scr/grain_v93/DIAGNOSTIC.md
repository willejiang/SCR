# Post-hoc diagnostics. Keys fixed is analytic recombination of predicted roles and unchanged addresses, not a new training run.

## All initially correct edit pairs

|model|op|eligible|clean|clean+words|keys fixed|
|---|---|---|---|---|---|
|A9101|R|202|126|46|202|
|A9101|P|122|122|28|-|
|B9101|R|253|73|24|96|
|B9101|P|147|68|18|-|
|C9101|R|240|79|31|146|
|C9101|P|104|100|26|-|
|D9101|R|245|62|23|116|
|D9101|P|113|75|18|-|
|A9102|R|183|109|44|183|
|A9102|P|116|116|36|-|
|B9102|R|251|66|29|91|
|B9102|P|169|98|27|-|
|C9102|R|233|78|39|147|
|C9102|P|106|104|34|-|
|D9102|R|221|42|15|75|
|D9102|P|115|68|28|-|

## GUM_conversation_lambada-5 R 2 6 

 Well I finally found some people there I can dance with .

 A Well | I | finally | found | some | people | there | I | can | dance | with | .

Base I AGENT→found(4) / finally MOD→found(4) / found ROOT→found(4) / people PATIENT→found(4) / there MOD→found(4) / I AGENT→dance(10) / dance CLAUSE→found(4)

Delta I AGENT→found(4) ⇒ PATIENT→found(4) / people PATIENT→found(4) ⇒ AGENT→found(4)

 B Well | I | finally found | some people | there | I | can dance | with | .

Base I AGENT→found(4) / finally MOD→found(4) / found ROOT→found(4) / people PATIENT→found(4) / there MOD→people(6) / I AGENT→dance(10) / dance CLAUSE→people(6)

Delta I AGENT→found(4) ⇒ – / some – ⇒ AGENT→found(4) / people PATIENT→found(4) ⇒ – / there MOD→people(6) ⇒ MOD→found(4) / dance CLAUSE→people(6) ⇒ CLAUSE→dance(10)

 C Well | I | finally | found | some people | there | I | can dance | with | .

Base I AGENT→found(4) / finally MOD→found(4) / found ROOT→found(4) / people PATIENT→found(4) / there MOD→found(4) / I AGENT→dance(10) / dance CLAUSE→people(6)

Delta I AGENT→found(4) ⇒ – / some – ⇒ AGENT→found(4) / people PATIENT→found(4) ⇒ – / dance CLAUSE→people(6) ⇒ CLAUSE→there(7)

 D Well | I finally | found | some | people | there | I | can dance | with | .

Base I AGENT→found(4) / finally MOD→found(4) / found ROOT→found(4) / people PATIENT→found(4) / there MOD→found(4) / I AGENT→dance(10) / dance CLAUSE→people(6)

Delta I AGENT→found(4) ⇒ PATIENT→found(4) / people PATIENT→found(4) ⇒ AGENT→found(4) / dance CLAUSE→people(6) ⇒ CLAUSE→I(2)

## GUM_vlog_studying-8 P 6 25 

 I basically like created a digital calendar where I 'm gon na go over each of the chapters , just because I only have one week left to study .

 A I | basically | like | created | a | digital | calendar | Go | I | 'm | gon | na | go | over | each | of | the | chapters | , | just | because | I | only | have | one | week | 左 | to | study | .

Base I AGENT→created(4) / basically MOD→created(4) / created ROOT→created(4) / digital ATTR→calendar(7) / calendar PATIENT→created(4) / Go MOD→have(24) / I AGENT→have(24) / go CLAUSE→gon(11) / just MOD→gon(11) / I AGENT→have(24) / only MOD→have(24) / have CLAUSE→gon(11) / one ATTR→week(26) / week PATIENT→have(24) / 左 CLAUSE→go(13) / study CLAUSE→gon(11)

Delta digital ATTR→calendar(7) ⇒ ATTR→week(26) / one ATTR→week(26) ⇒ ATTR→calendar(7)

 B I | basically like | created | a | digital calendar | Go | I | 'm | gon | na go | over | each | of | the chapters | , | just | because | I | only have | one week | 左 | to study | .

Base I AGENT→like(3) / basically MOD→like(3) / like ROOT→created(4) / created ROOT→like(3) / digital ATTR→calendar(7) / calendar PATIENT→created(4) / Go MOD→go(13) / I AGENT→have(24) / go CLAUSE→calendar(7) / just MOD→have(24) / I AGENT→have(24) / only MOD→have(24) / have CLAUSE→week(26) / one ATTR→week(26) / week PATIENT→have(24) / 左 CLAUSE→calendar(7) / study CLAUSE→左(27)

Delta digital ATTR→calendar(7) ⇒ ATTR→week(26) / calendar PATIENT→created(4) ⇒ PATIENT→have(24) / one ATTR→week(26) ⇒ ATTR→calendar(7) / week PATIENT→have(24) ⇒ PATIENT→created(4)

 C I | basically like | created | a | digital | calendar | Go | I | 'm | gon | na go | over | each | of | the chapters | , | just | because | I | only | have | one | week | 左 | to study | .

Base I AGENT→created(4) / basically MOD→created(4) / created ROOT→created(4) / digital ATTR→calendar(7) / Go MOD→go(13) / I AGENT→go(13) / go CLAUSE→calendar(7) / just MOD→gon(11) / I AGENT→have(24) / only MOD→have(24) / have CLAUSE→week(26) / one ATTR→week(26) / week PATIENT→have(24) / 左 MOD→go(13) / study CLAUSE→have(24)

Delta digital ATTR→calendar(7) ⇒ ATTR→week(26) / one ATTR→week(26) ⇒ ATTR→calendar(7)

 D I basically | like | created | a | digital | calendar | Go | I | 'm | gon na | go | over | each | of | the | chapters | , | just | because | I | only | have | one | week | 左 | to study | .

Base I AGENT→created(4) / created ROOT→created(4) / digital ATTR→calendar(7) / calendar PATIENT→created(4) / Go MOD→gon(11) / I AGENT→gon(11) / go CLAUSE→gon(11) / chapters PATIENT→go(13) / just MOD→have(24) / I AGENT→go(13) / only MOD→go(13) / have CLAUSE→左(27) / one ATTR→week(26) / week PATIENT→have(24) / 左 PATIENT→study(29) / study CLAUSE→gon(11)

Delta digital ATTR→calendar(7) ⇒ ATTR→week(26) / one ATTR→week(26) ⇒ ATTR→calendar(7)

## test-s433 R 7 14 

 1989 年 到 1994 年 ， 她 擔任 芝加哥 大學 法 學院 的 教授 。

 A 1989 | 年 | 到 | 1994 | 年 | ， | 她 | 擔任 | 芝加哥 | 大學 | 法 | 學院 | 的 | 教授 | 。

Base 1989 ATTR→年(2) / 1994 ATTR→年(5) / 她 AGENT→擔任(8) / 擔任 ROOT→擔任(8) / 法 AGENT→擔任(8) / 教授 PATIENT→擔任(8)

Delta 她 AGENT→擔任(8) ⇒ PATIENT→擔任(8) / 教授 PATIENT→擔任(8) ⇒ AGENT→擔任(8)

 B 1989 年 | 到 | 1994 年 | ， | 她 | 擔任 | 芝加哥 | 大學 | 法 | 學院 的 | 教授 | 。

Base 1989 ATTR→年(2) / 1994 ATTR→年(5) / 她 AGENT→擔任(8) / 擔任 ROOT→擔任(8) / 教授 PATIENT→擔任(8)

Delta 她 AGENT→擔任(8) ⇒ PATIENT→擔任(8) / 教授 PATIENT→擔任(8) ⇒ AGENT→擔任(8)

 C 1989 | 年 | 到 | 1994 | 年 | ， | 她 | 擔任 | 芝加哥 | 大學 | 法 | 學院 的 | 教授 | 。

Base 1989 ATTR→年(2) / 1994 ATTR→年(2) / 她 AGENT→擔任(8) / 擔任 ROOT→擔任(8) / 教授 PATIENT→擔任(8)

Delta 她 AGENT→擔任(8) ⇒ PATIENT→擔任(8) / 教授 PATIENT→擔任(8) ⇒ AGENT→擔任(8)

 D 1989 | 年 | 到 | 1994 | 年 | ， 她 | 擔任 芝加哥 | 大學 | 法 | 學院 | 的 | 教授 | 。

Base 1989 ATTR→年(2) / 1994 ATTR→年(5) / 她 AGENT→擔任(8) / 擔任 ROOT→擔任(8) / 教授 PATIENT→擔任(8)

Delta ， – ⇒ PATIENT→擔任(8) / 她 AGENT→擔任(8) ⇒ – / 教授 PATIENT→擔任(8) ⇒ –

## test-s47 P 4 10 

 聖馬洛 區 轄有 9 個 縣 ， 共 有 63 個 市鎮 。

 A 聖馬洛 | 區 | 轄有 | 9 | 個 | 縣 | ， | 共 | 有 | 63 | 個 | 市鎮 | 。

Base 區 AGENT→有(9) / 轄有 ROOT→有(9) / 9 ATTR→縣(6) / 縣 PATIENT→轄有(3) / 共 MOD→有(9) / 有 ROOT→有(9) / 63 ATTR→市鎮(12) / 市鎮 PATIENT→有(9)

Delta 9 ATTR→縣(6) ⇒ ATTR→市鎮(12) / 63 ATTR→市鎮(12) ⇒ ATTR→縣(6)

 B 聖馬洛 區 | 轄有 | 9 個 | 縣 | ， | 共 有 | 63 個 | 市鎮 | 。

Base 區 AGENT→有(9) / 轄有 ROOT→有(9) / 9 ATTR→縣(6) / 縣 PATIENT→轄有(3) / 共 MOD→有(9) / 有 ROOT→有(9) / 63 ATTR→市鎮(12) / 市鎮 PATIENT→轄有(3)

Delta 9 ATTR→縣(6) ⇒ ATTR→市鎮(12) / 63 ATTR→市鎮(12) ⇒ ATTR→縣(6)

 C 聖馬洛 區 | 轄有 | 9 個 | 縣 | ， | 共 | 有 | 63 個 | 市鎮 | 。

Base 區 AGENT→有(9) / 轄有 ROOT→有(9) / 9 ATTR→縣(6) / 縣 PATIENT→轄有(3) / 共 MOD→有(9) / 有 ROOT→有(9) / 63 ATTR→市鎮(12) / 市鎮 CLAUSE→有(9)

Delta 9 ATTR→縣(6) ⇒ ATTR→市鎮(12) / 63 ATTR→市鎮(12) ⇒ ATTR→縣(6)

 D 聖馬洛 | 區 | 轄有 | 9 | 個 縣 | ， | 共 | 有 63 | 個 | 市鎮 | 。

Base 區 AGENT→有(9) / 轄有 CLAUSE→有(9) / 9 ATTR→縣(6) / 縣 PATIENT→轄有(3) / 共 MOD→有(9) / 有 ROOT→有(9) / 63 ATTR→市鎮(12) / 市鎮 PATIENT→有(9)

Delta 9 ATTR→縣(6) ⇒ ATTR→有(9) / 有 ROOT→有(9) ⇒ ROOT→縣(6) / 63 ATTR→市鎮(12) ⇒ ATTR→有(9)
