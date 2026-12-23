# First complex edit examples, short clauses and first eligible C/D failures, seed 9101

C shown through frozen lexical decoder. R and P are decoded per-member role and destination, one-based word addresses. OTHER is omitted. Vertical separator · within a row marks two members.

## GUM_essay_system-13

“ If you want sex , if you want drugs , if you want alcohol , it 's there .

Reference edits by word number {'R': [3, 5]}

Weak labels  you AGENT→want(4) / want CLAUSE→there(19) / sex PATIENT→want(4) / you AGENT→want(9) / want CLAUSE→there(19) / drugs PATIENT→want(9) / you AGENT→want(14) / want CLAUSE→there(19) / alcohol PATIENT→want(14) / it AGENT→there(19) / there ROOT→there(19)

## A — 20 rows

|word|source|C|R → P|
|---|---|---|---|
|1|“|（|–|
|2|If|If|–|
|3|you|you|AGENT→want(4)|
|4|want|want|CLAUSE→want(4)|
|5|sex|sex|PATIENT→want(4)|
|6|,|,|–|
|7|if|if|–|
|8|you|you|AGENT→want(9)|
|9|want|want|–|
|10|drugs|drugs|–|
|11|,|,|–|
|12|if|if|–|
|13|you|you|AGENT→want(9)|
|14|want|want|–|
|15|alcohol|alcohol|–|
|16|,|,|–|
|17|it|it|AGENT→there(19)|
|18|'s|'s|–|
|19|there|there|–|
|20|.|.|–|

Decoder  （ If you want sex , if you want drugs , if you want alcohol , it 's there .

Swap R  you(3) AGENT→want(4) ⇒ PATIENT→want(4) / sex(5) PATIENT→want(4) ⇒ AGENT→want(4)

## B — 19 rows

|word|source|C|R → P|
|---|---|---|---|
|1|“|（|–|
|2|If|If|–|
|3|you|you|AGENT→want(4)|
|4|want|want|CLAUSE→want(4)|
|5|sex|sex|PATIENT→want(4)|
|6|,|,|–|
|7|if|if|–|
|8|you|you|AGENT→want(9)|
|9|want|want|–|
|10|drugs|drugs|–|
|11|,|,|–|
|12|if|if|–|
|13|you|you|AGENT→want(14)|
|14|want|want|–|
|15|alcohol|alcohol|–|
|16|,|,|–|
|17|it|it|AGENT→'s(18)|
|18+19|'s · there|'s · there|– · –|
|20|.|.|–|

Decoder  （ If you want sex , if you want drugs , if you want alcohol , it 's there .

Swap R  you(3) AGENT→want(4) ⇒ PATIENT→want(4) / sex(5) PATIENT→want(4) ⇒ AGENT→want(4)

## C — 19 rows

|word|source|C|R → P|
|---|---|---|---|
|1|“|（|–|
|2|If|If|–|
|3|you|you|AGENT→want(4)|
|4|want|want|CLAUSE→there(19)|
|5|sex|sex|PATIENT→want(4)|
|6|,|,|–|
|7|if|if|–|
|8|you|you|AGENT→want(9)|
|9|want|want|CLAUSE→there(19)|
|10|drugs|drugs|–|
|11|,|,|–|
|12|if|if|–|
|13|you|you|AGENT→want(14)|
|14|want|want|CLAUSE→there(19)|
|15|alcohol|alcohol|–|
|16|,|,|–|
|17|it|it|AGENT→want(14)|
|18+19|'s · there|'s · there|– · –|
|20|.|.|–|

Decoder  （ If you want sex , if you want drugs , if you want alcohol , it 's there .

Swap R  you(3) AGENT→want(4) ⇒ PATIENT→want(4) / sex(5) PATIENT→want(4) ⇒ AGENT→want(4)

## D — 17 rows

|word|source|C|R → P|
|---|---|---|---|
|1|“|（|–|
|2|If|If|–|
|3+4|you · want|you · want|AGENT→want(4) · CLAUSE→there(19)|
|5|sex|sex|PATIENT→want(4)|
|6|,|,|–|
|7|if|if|–|
|8+9|you · want|you · want|AGENT→want(9) · CLAUSE→there(19)|
|10|drugs|drugs|–|
|11|,|,|–|
|12|if|if|–|
|13+14|you · want|you · want|AGENT→want(14) · CLAUSE→want(14)|
|15|alcohol|alcohol|–|
|16|,|,|–|
|17|it|it|AGENT→want(14)|
|18|'s|'s|–|
|19|there|there|–|
|20|.|.|–|

Decoder  （ If you want sex , if you want drugs , if you want alcohol , it 's there .

Swap R  you(3) AGENT→want(4) ⇒ PATIENT→want(9) / want(4) CLAUSE→there(19) ⇒ – / sex(5) PATIENT→want(4) ⇒ AGENT→you(3)

## GUM_academic_discrimination-4

Personal experiences of discrimination and bias have been the focus of much social science research . [ 1 - 3 ]

Reference edits by word number {'P': [1, 13]}

Weak labels  Personal ATTR→experiences(2) / experiences AGENT→focus(10) / focus ROOT→focus(10) / social ATTR→science(14)

## A — 21 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Personal|Personal|ATTR→_THAT(2)|
|2|experiences|_THAT|PATIENT→者の(10)|
|3|of|of|–|
|4|discrimination|ยอม|–|
|5|and|and|–|
|6|bias|bias|–|
|7|have|have|–|
|8|been|been|–|
|9|the|the|–|
|10|focus|者の|ROOT→者の(10)|
|11|of|of|–|
|12|much|much|ATTR→science(14)|
|13|social|social|ATTR→research(15)|
|14|science|science|–|
|15|research|research|–|
|16|.|.|–|
|17|[|.|–|
|18|1|1|–|
|19|-|-|–|
|20|3|3|–|
|21|]|]|–|

Decoder  Personal _THAT of ยอม and bias have been the 者の of much social science research . . 1 - 3 ]

Swap P  Personal(1) ATTR→_THAT(2) ⇒ ATTR→research(15) / social(13) ATTR→research(15) ⇒ ATTR→_THAT(2)

## B — 16 rows

|word|source|C|R → P|
|---|---|---|---|
|1+2|Personal · experiences|Personal · _THAT|ATTR→_THAT(2) · PATIENT→者の(10)|
|3+4|of · discrimination|of · ยอม|– · –|
|5+6|and · bias|and · bias|– · –|
|7|have|have|–|
|8|been|been|–|
|9+10|the · focus|the · 者の|– · ROOT→者の(10)|
|11|of|of|–|
|12|much|much|ATTR→research(15)|
|13|social|social|ATTR→research(15)|
|14+15|science · research|science · research|– · –|
|16|.|.|–|
|17|[|.|–|
|18|1|1|–|
|19|-|-|–|
|20|3|3|–|
|21|]|]|–|

Decoder  Personal _THAT of ยอม and bias have been the 者の of much social science research . . 1 - 3 ]

Swap P  Personal(1) ATTR→_THAT(2) ⇒ ATTR→research(15) / _THAT(2) PATIENT→者の(10) ⇒ PATIENT→science(14) / social(13) ATTR→research(15) ⇒ ATTR→_THAT(2)

## C — 18 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Personal|Personal|ATTR→_THAT(2)|
|2|experiences|_THAT|PATIENT→者の(10)|
|3+4|of · discrimination|of · ยอม|– · –|
|5|and|and|–|
|6|bias|bias|–|
|7|have|have|–|
|8|been|been|–|
|9+10|the · focus|the · 者の|– · CLAUSE→者の(10)|
|11|of|of|–|
|12|much|much|ATTR→research(15)|
|13|social|social|ATTR→research(15)|
|14+15|science · research|science · research|– · –|
|16|.|.|–|
|17|[|.|–|
|18|1|1|–|
|19|-|-|–|
|20|3|3|–|
|21|]|]|–|

Decoder  Personal _THAT of ยอม and bias have been the 者の of much social science research . . 1 - 3 ]

Swap P  Personal(1) ATTR→_THAT(2) ⇒ ATTR→research(15) / social(13) ATTR→research(15) ⇒ ATTR→_THAT(2)

## D — 19 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Personal|Personal|ATTR→_THAT(2)|
|2|experiences|_THAT|AGENT→者の(10)|
|3|of|of|–|
|4|discrimination|ยอม|–|
|5|and|and|–|
|6+7|bias · have|bias · have|– · –|
|8|been|been|–|
|9|the|the|–|
|10|focus|者の|ROOT→者の(10)|
|11+12|of · much|of · much|– · ATTR→research(15)|
|13|social|social|ATTR→science(14)|
|14|science|science|–|
|15|research|research|–|
|16|.|.|–|
|17|[|.|–|
|18|1|1|–|
|19|-|-|–|
|20|3|3|–|
|21|]|]|–|

Decoder  Personal _THAT of ยอม and bias have been the 者の of much social science research . . 1 - 3 ]

Swap P  Personal(1) ATTR→_THAT(2) ⇒ ATTR→science(14) / social(13) ATTR→science(14) ⇒ ATTR→_THAT(2)

## test-s99

另 一 種 觀點 認為 ， 兩 種 複製 的 基因 同樣 都 會 累積 退化 的 突變 ， 基因 重複 的 缺陷 也 能 相輔相成 。

Reference edits by word number {'P': [2, 7], 'R': [11, 18]}

Weak labels  一 ATTR→種(3) / 觀點 AGENT→認為(5) / 認為 ROOT→認為(5) / 兩 ATTR→基因(11) / 複製 CLAUSE→基因(11) / 基因 AGENT→累積(15) / 同樣 MOD→累積(15) / 累積 CLAUSE→相輔相成(26) / 退化 CLAUSE→突變(18) / 突變 PATIENT→累積(15) / 基因 AGENT→重複(21) / 重複 CLAUSE→缺陷(23) / 缺陷 AGENT→相輔相成(26) / 相輔相成 CLAUSE→認為(5)

## A — 27 rows

|word|source|C|R → P|
|---|---|---|---|
|1|另|点|–|
|2|一|一|ATTR→種(3)|
|3|種|種|–|
|4|觀點|觀點|AGENT→競爭(5)|
|5|認為|競爭|ROOT→競爭(5)|
|6|，|，|–|
|7|兩|兩|ATTR→種(8)|
|8|種|種|–|
|9|複製|複製|–|
|10|的|的|–|
|11|基因|Jack|AGENT→累積(15)|
|12|同樣|主動|MOD→累積(15)|
|13|都|都|–|
|14|會|會|–|
|15|累積|累積|CLAUSE→相輔相成(26)|
|16|退化|battleties|–|
|17|的|的|–|
|18|突變|突變|PATIENT→累積(15)|
|19|，|，|–|
|20|基因|Jack|–|
|21|重複|重複|CLAUSE→累積(15)|
|22|的|的|–|
|23|缺陷|Dickens|AGENT→相輔相成(26)|
|24|也|也|–|
|25|能|能|–|
|26|相輔相成|相輔相成|ROOT→競爭(5)|
|27|。|。|–|

Decoder  点 一 種 觀點 競爭 ， 兩 種 複製 的 Jack 主動 都 會 累積 battleties 的 突變 ， Jack 重複 的 Dickens 也 能 相輔相成 。

Swap P  一(2) ATTR→種(3) ⇒ ATTR→種(8) / 兩(7) ATTR→種(8) ⇒ ATTR→種(3)

Swap R  Jack(11) AGENT→累積(15) ⇒ PATIENT→累積(15) / 突變(18) PATIENT→累積(15) ⇒ AGENT→累積(15)

## B — 19 rows

|word|source|C|R → P|
|---|---|---|---|
|1|另|点|MOD→競爭(5)|
|2+3|一 · 種|一 · 種|ATTR→種(3) · –|
|4|觀點|觀點|AGENT→競爭(5)|
|5|認為|競爭|ROOT→競爭(5)|
|6|，|，|–|
|7+8|兩 · 種|兩 · 種|ATTR→種(8) · –|
|9+10|複製 · 的|複製 · 的|– · –|
|11|基因|Jack|AGENT→Dickens(23)|
|12+13|同樣 · 都|主動 · 都|MOD→累積(15) · –|
|14+15|會 · 累積|會 · 累積|– · CLAUSE→Dickens(23)|
|16+17|退化 · 的|battleties · 的|CLAUSE→突變(18) · –|
|18|突變|突變|PATIENT→累積(15)|
|19|，|，|–|
|20|基因|Jack|AGENT→相輔相成(26)|
|21+22|重複 · 的|重複 · 的|CLAUSE→突變(18) · –|
|23|缺陷|Dickens|–|
|24|也|也|–|
|25+26|能 · 相輔相成|能 · 相輔相成|– · –|
|27|。|。|–|

Decoder  点 一 種 觀點 競爭 ， 兩 種 複製 的 Jack 主動 都 會 累積 battleties 的 突變 ， Jack 重複 的 Dickens 也 能 相輔相成 。

Swap P  一(2) ATTR→種(3) ⇒ ATTR→種(8) / 兩(7) ATTR→種(8) ⇒ ATTR→種(3)

Swap R  Jack(11) AGENT→Dickens(23) ⇒ PATIENT→Dickens(23) / battleties(16) CLAUSE→突變(18) ⇒ CLAUSE→Jack(11) / 突變(18) PATIENT→累積(15) ⇒ AGENT→累積(15) / 重複(21) CLAUSE→突變(18) ⇒ CLAUSE→Jack(11)

## C — 20 rows

|word|source|C|R → P|
|---|---|---|---|
|1|另|点|MOD→競爭(5)|
|2+3|一 · 種|一 · 種|ATTR→觀點(4) · –|
|4|觀點|觀點|AGENT→競爭(5)|
|5|認為|競爭|ROOT→競爭(5)|
|6|，|，|–|
|7+8|兩 · 種|兩 · 種|ATTR→Jack(11) · –|
|9+10|複製 · 的|複製 · 的|ATTR→Jack(11) · –|
|11|基因|Jack|AGENT→累積(15)|
|12|同樣|主動|MOD→累積(15)|
|13|都|都|–|
|14+15|會 · 累積|會 · 累積|– · CLAUSE→競爭(5)|
|16+17|退化 · 的|battleties · 的|CLAUSE→突變(18) · –|
|18|突變|突變|PATIENT→累積(15)|
|19|，|，|–|
|20|基因|Jack|–|
|21+22|重複 · 的|重複 · 的|CLAUSE→突變(18) · –|
|23|缺陷|Dickens|PATIENT→相輔相成(26)|
|24|也|也|–|
|25+26|能 · 相輔相成|能 · 相輔相成|– · –|
|27|。|。|–|

Decoder  点 一 種 觀點 競爭 ， 兩 種 複製 的 Jack 主動 都 會 累積 battleties 的 突變 ， Jack 重複 的 Dickens 也 能 相輔相成 。

Swap P  一(2) ATTR→觀點(4) ⇒ ATTR→Jack(11) / 兩(7) ATTR→Jack(11) ⇒ ATTR→觀點(4)

Swap R  兩(7) ATTR→Jack(11) ⇒ ATTR→突變(18) / 複製(9) ATTR→Jack(11) ⇒ ATTR→突變(18) / Jack(11) AGENT→累積(15) ⇒ PATIENT→累積(15) / battleties(16) CLAUSE→突變(18) ⇒ CLAUSE→Jack(11) / 突變(18) PATIENT→累積(15) ⇒ AGENT→累積(15) / 重複(21) CLAUSE→突變(18) ⇒ CLAUSE→Jack(11)

## D — 23 rows

|word|source|C|R → P|
|---|---|---|---|
|1|另|点|–|
|2|一|一|ATTR→觀點(4)|
|3+4|種 · 觀點|種 · 觀點|– · AGENT→競爭(5)|
|5|認為|競爭|ROOT→競爭(5)|
|6|，|，|–|
|7|兩|兩|ATTR→種(3)|
|8|種|種|–|
|9|複製|複製|ATTR→Jack(11)|
|10|的|的|–|
|11+12|基因 · 同樣|Jack · 主動|AGENT→Dickens(23) · MOD→相輔相成(26)|
|13|都|都|–|
|14|會|會|–|
|15|累積|累積|CLAUSE→Dickens(23)|
|16|退化|battleties|CLAUSE→累積(15)|
|17|的|的|–|
|18|突變|突變|CLAUSE→累積(15)|
|19|，|，|–|
|20+21|基因 · 重複|Jack · 重複|– · –|
|22+23|的 · 缺陷|的 · Dickens|– · ROOT→Dickens(23)|
|24|也|也|–|
|25|能|能|–|
|26|相輔相成|相輔相成|CLAUSE→競爭(5)|
|27|。|。|–|

Decoder  点 一 種 觀點 競爭 ， 兩 種 複製 的 Jack 主動 都 會 累積 battleties 的 突變 ， Jack 重複 的 Dickens 也 能 相輔相成 。

Swap P  一(2) ATTR→觀點(4) ⇒ ATTR→種(3) / 兩(7) ATTR→種(3) ⇒ ATTR→觀點(4)

Swap R  複製(9) ATTR→Jack(11) ⇒ ATTR→突變(18) / Jack(11) AGENT→Dickens(23) ⇒ CLAUSE→Dickens(23) / 主動(12) MOD→相輔相成(26) ⇒ CLAUSE→相輔相成(26) / 突變(18) CLAUSE→累積(15) ⇒ AGENT→累積(15)

## GUM_academic_discrimination-20

Respondents were allowed to choose one response from 11 categories .

Reference edits by word number {'P': [6, 9]}

Weak labels  Respondents PATIENT→allowed(3) / allowed ROOT→allowed(3) / choose CLAUSE→allowed(3) / one ATTR→response(7) / response PATIENT→choose(5) / 11 ATTR→categories(10)

## A — 11 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Respondents|mụod|PATIENT→allowed(3)|
|2|were|were|–|
|3|allowed|allowed|ROOT→allowed(3)|
|4|to|to|–|
|5|choose|choose|CLAUSE→allowed(3)|
|6|one|one|ATTR→one(6)|
|7|response|response|PATIENT→choose(5)|
|8|from|from|–|
|9|11|11|–|
|10|categories|differences|–|
|11|.|.|–|

Decoder  mụod were allowed to choose one response from 11 differences .

Swap P  one(6) ATTR→one(6) ⇒ ATTR→differences(10)

## B — 7 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Respondents|mụod|PATIENT→allowed(3)|
|2+3|were · allowed|were · allowed|– · ROOT→allowed(3)|
|4+5|to · choose|to · choose|– · CLAUSE→allowed(3)|
|6+7|one · response|one · response|– · PATIENT→choose(5)|
|8|from|from|–|
|9+10|11 · categories|11 · differences|ATTR→differences(10) · –|
|11|.|.|–|

Decoder  mụod were allowed to choose one response from 11 differences .

Swap P  11(9) ATTR→differences(10) ⇒ ATTR→response(7)

## C — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Respondents|mụod|PATIENT→allowed(3)|
|2+3|were · allowed|were · allowed|– · ROOT→allowed(3)|
|4+5|to · choose|to · choose|– · CLAUSE→allowed(3)|
|6|one|one|ATTR→response(7)|
|7|response|response|PATIENT→choose(5)|
|8|from|from|–|
|9|11|11|ATTR→differences(10)|
|10|categories|differences|–|
|11|.|.|–|

Decoder  mụod were allowed to choose one response from 11 differences .

Swap P  one(6) ATTR→response(7) ⇒ ATTR→differences(10) / 11(9) ATTR→differences(10) ⇒ ATTR→response(7)

## D — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Respondents|mụod|PATIENT→allowed(3)|
|2|were|were|–|
|3|allowed|allowed|ROOT→allowed(3)|
|4|to|to|–|
|5+6|choose · one|choose · one|CLAUSE→mụod(1) · ATTR→response(7)|
|7|response|response|PATIENT→choose(5)|
|8|from|from|–|
|9+10|11 · categories|11 · differences|– · –|
|11|.|.|–|

Decoder  mụod were allowed to choose one response from 11 differences .

Swap P  choose(5) CLAUSE→mụod(1) ⇒ CLAUSE→differences(10) / one(6) ATTR→response(7) ⇒ ATTR→choose(5)

## GUM_vlog_studying-32

She said she watches my videos and loves them .

Reference edits by word number {'R': [3, 6]}

Weak labels  She AGENT→said(2) / said ROOT→said(2) / she AGENT→watches(4) / watches CLAUSE→said(2) / videos PATIENT→watches(4) / them PATIENT→loves(8)

## A — 10 rows

|word|source|C|R → P|
|---|---|---|---|
|1|She|She|AGENT→said(2)|
|2|said|said|ROOT→said(2)|
|3|she|she|AGENT→產生(8)|
|4|watches|présente|CLAUSE→said(2)|
|5|my|my|–|
|6|videos|pushed|PATIENT→présente(4)|
|7|and|and|–|
|8|loves|產生|CLAUSE→said(2)|
|9|them|them|PATIENT→présente(4)|
|10|.|.|–|

Decoder  She said she présente my pushed and 產生 them .

Swap R  she(3) AGENT→產生(8) ⇒ PATIENT→產生(8) / pushed(6) PATIENT→présente(4) ⇒ AGENT→présente(4)

## B — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|She|She|AGENT→said(2)|
|2|said|said|ROOT→said(2)|
|3|she|she|AGENT→présente(4)|
|4|watches|présente|CLAUSE→said(2)|
|5+6|my · videos|my · pushed|– · PATIENT→présente(4)|
|7|and|and|–|
|8|loves|產生|CLAUSE→présente(4)|
|9|them|them|PATIENT→產生(8)|
|10|.|.|–|

Decoder  She said she présente my pushed and 產生 them .

Swap R  she(3) AGENT→présente(4) ⇒ – / my(5) – ⇒ AGENT→them(9) / pushed(6) PATIENT→présente(4) ⇒ CLAUSE→présente(4)

## C — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|She|She|AGENT→said(2)|
|2|said|said|ROOT→said(2)|
|3|she|she|AGENT→présente(4)|
|4|watches|présente|CLAUSE→said(2)|
|5+6|my · videos|my · pushed|– · PATIENT→présente(4)|
|7|and|and|–|
|8|loves|產生|CLAUSE→said(2)|
|9|them|them|PATIENT→產生(8)|
|10|.|.|–|

Decoder  She said she présente my pushed and 產生 them .

Swap R  she(3) AGENT→présente(4) ⇒ – / my(5) – ⇒ AGENT→them(9) / pushed(6) PATIENT→présente(4) ⇒ –

## D — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1+2|She · said|She · said|AGENT→said(2) · ROOT→said(2)|
|3|she|she|AGENT→產生(8)|
|4|watches|présente|CLAUSE→產生(8)|
|5|my|my|–|
|6|videos|pushed|PATIENT→présente(4)|
|7|and|and|–|
|8|loves|產生|CLAUSE→said(2)|
|9|them|them|PATIENT→產生(8)|
|10|.|.|–|

Decoder  She said she présente my pushed and 產生 them .

Swap R  she(3) AGENT→產生(8) ⇒ PATIENT→產生(8) / pushed(6) PATIENT→présente(4) ⇒ AGENT→présente(4)

## test-s239

教區 下轄 七十四 個 堂區 ， 有 八十七 名 司鐸 。

Reference edits by word number {'R': [1, 10], 'P': [3, 8]}

Weak labels  教區 AGENT→有(7) / 下轄 CLAUSE→有(7) / 七十四 ATTR→堂區(5) / 堂區 PATIENT→下轄(2) / 有 ROOT→有(7) / 八十七 ATTR→司鐸(10) / 司鐸 PATIENT→有(7)

## A — 11 rows

|word|source|C|R → P|
|---|---|---|---|
|1|教區|教區|AGENT→有(7)|
|2|下轄|下轄|CLAUSE→有(7)|
|3|七十四|七十四|ATTR→堂區(5)|
|4|個|個|–|
|5|堂區|堂區|PATIENT→有(7)|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8|八十七|八teenth|ATTR→司⾯�(10)|
|9|名|名|–|
|10|司鐸|司⾯�|–|
|11|。|。|–|

Decoder  教區 下轄 七十四 個 堂區 ， 有 八teenth 名 司⾯� 。

Swap R  教區(1) AGENT→有(7) ⇒ – / 八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→教區(1) / 司⾯�(10) – ⇒ AGENT→有(7)

Swap P  七十四(3) ATTR→堂區(5) ⇒ ATTR→司⾯�(10) / 八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→堂區(5)

## B — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|教區|教區|AGENT→有(7)|
|2|下轄|下轄|ROOT→有(7)|
|3+4|七十四 · 個|七十四 · 個|ATTR→堂區(5) · –|
|5|堂區|堂區|–|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8+9|八十七 · 名|八teenth · 名|ATTR→司⾯�(10) · –|
|10|司鐸|司⾯�|AGENT→有(7)|
|11|。|。|–|

Decoder  教區 下轄 七十四 個 堂區 ， 有 八teenth 名 司⾯� 。

Swap R  八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→教區(1)

Swap P  七十四(3) ATTR→堂區(5) ⇒ ATTR→司⾯�(10) / 八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→堂區(5)

## C — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|教區|教區|AGENT→有(7)|
|2|下轄|下轱|CLAUSE→有(7)|
|3+4|七十四 · 個|七十四 · 個|ATTR→堂區(5) · –|
|5|堂區|堂區|PATIENT→有(7)|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8+9|八十七 · 名|八teenth · 名|ATTR→司⾯�(10) · –|
|10|司鐸|司⾯�|AGENT→有(7)|
|11|。|。|–|

Decoder  教區 下轱 七十四 個 堂區 ， 有 八teenth 名 司⾯� 。

Swap R  八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→教區(1)

Swap P  七十四(3) ATTR→堂區(5) ⇒ ATTR→司⾯�(10) / 八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→堂區(5)

## D — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1+2|教區 · 下轄|教區 · 下轄|AGENT→有(7) · CLAUSE→有(7)|
|3|七十四|七十四|ATTR→堂區(5)|
|4|個|個|–|
|5|堂區|堂區|AGENT→有(7)|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8|八十七|八teenth|ATTR→司⾯�(10)|
|9+10|名 · 司鐸|名 · 司⾯�|– · AGENT→有(7)|
|11|。|。|–|

Decoder  教區 下轄 七十四 個 堂區 ， 有 八teenth 名 司⾯� 。

Swap R  教區(1) AGENT→有(7) ⇒ – / 下轄(2) CLAUSE→有(7) ⇒ AGENT→有(7) / 八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→下轄(2) / 名(9) – ⇒ AGENT→下轄(2) / 司⾯�(10) AGENT→有(7) ⇒ CLAUSE→有(7)

Swap P  七十四(3) ATTR→堂區(5) ⇒ ATTR→司⾯�(10) / 八teenth(8) ATTR→司⾯�(10) ⇒ ATTR→堂區(5)

## test-s242

教區 下轄 218 個 堂區 ， 有 327 名 司鐸 。

Reference edits by word number {'R': [1, 10], 'P': [3, 8]}

Weak labels  教區 AGENT→有(7) / 下轄 CLAUSE→有(7) / 218 ATTR→堂區(5) / 堂區 PATIENT→下轄(2) / 有 ROOT→有(7) / 327 ATTR→司鐸(10) / 司鐸 PATIENT→有(7)

## A — 11 rows

|word|source|C|R → P|
|---|---|---|---|
|1|教區|教區|AGENT→有(7)|
|2|下轄|下轄|CLAUSE→有(7)|
|3|218|218|ATTR→堂區(5)|
|4|個|個|–|
|5|堂區|堂區|–|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8|327|327|ATTR→司⾯�(10)|
|9|名|名|–|
|10|司鐸|司⾯�|–|
|11|。|。|–|

Decoder  教區 下轄 218 個 堂區 ， 有 327 名 司⾯� 。

Swap R  教區(1) AGENT→有(7) ⇒ – / 327(8) ATTR→司⾯�(10) ⇒ ATTR→教區(1) / 司⾯�(10) – ⇒ AGENT→有(7)

Swap P  218(3) ATTR→堂區(5) ⇒ ATTR→司⾯�(10) / 327(8) ATTR→司⾯�(10) ⇒ ATTR→堂區(5)

## B — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|教區|教區|AGENT→有(7)|
|2|下轄|下轄|ROOT→有(7)|
|3+4|218 · 個|218 · 個|ATTR→堂區(5) · –|
|5|堂區|堂區|–|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8+9|327 · 名|327 · 名|ATTR→名(9) · CLAUSE→有(7)|
|10|司鐸|司⾯�|–|
|11|。|。|–|

Decoder  教區 下轄 218 個 堂區 ， 有 327 名 司⾯� 。

Swap R  教區(1) AGENT→有(7) ⇒ – / 司⾯�(10) – ⇒ AGENT→有(7)

Swap P  218(3) ATTR→堂區(5) ⇒ ATTR→名(9) / 327(8) ATTR→名(9) ⇒ ATTR→堂區(5) / 名(9) CLAUSE→有(7) ⇒ CLAUSE→堂區(5)

## C — 9 rows

|word|source|C|R → P|
|---|---|---|---|
|1|教區|教區|AGENT→有(7)|
|2|下轄|下轱|CLAUSE→有(7)|
|3+4|218 · 個|218 · 個|ATTR→堂區(5) · –|
|5|堂區|堂區|AGENT→有(7)|
|6|，|，|–|
|7|有|有|ROOT→有(7)|
|8+9|327 · 名|327 · 名|ATTR→堂區(5) · –|
|10|司鐸|司⾯�|AGENT→有(7)|
|11|。|。|–|

Decoder  教區 下轱 218 個 堂區 ， 有 327 名 司⾯� 。

Swap R  unchanged

Swap P  unchanged

## D — 8 rows

|word|source|C|R → P|
|---|---|---|---|
|1+2|教區 · 下轄|教區 · 下轄|AGENT→有(7) · CLAUSE→有(7)|
|3|218|218|ATTR→堂區(5)|
|4|個|個|–|
|5|堂區|堂區|AGENT→有(7)|
|6|，|，|–|
|7+8|有 · 327|有 · 327|ROOT→有(7) · ATTR→司⾯�(10)|
|9+10|名 · 司鐸|名 · 司⾯�|– · PATIENT→有(7)|
|11|。|。|–|

Decoder  教區 下轄 218 個 堂區 ， 有 327 名 司⾯� 。

Swap R  教區(1) AGENT→有(7) ⇒ – / 下轄(2) CLAUSE→有(7) ⇒ PATIENT→有(7) / 327(8) ATTR→司⾯�(10) ⇒ ATTR→下轄(2) / 名(9) – ⇒ AGENT→下轄(2) / 司⾯�(10) PATIENT→有(7) ⇒ CLAUSE→有(7)

Swap P  218(3) ATTR→堂區(5) ⇒ ATTR→有(7) / 有(7) ROOT→有(7) ⇒ ROOT→堂區(5) / 327(8) ATTR→司⾯�(10) ⇒ ATTR→有(7)

## GUM_bio_dvorak-19

Visiting Russia in March 1890 , he conducted concerts of his own music in Moscow and Saint Petersburg . [ 3 ]

Reference edits by word number {'R': [7, 9]}

Weak labels  Visiting CLAUSE→conducted(8) / Russia PATIENT→Visiting(1) / he AGENT→conducted(8) / conducted ROOT→conducted(8) / concerts PATIENT→conducted(8) / own ATTR→music(13)

## A — 22 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Visiting|Vis incorporation|CLAUSE→conducted(8)|
|2|Russia|Japan|–|
|3|in|in|–|
|4|March|March|–|
|5|1890|1890|–|
|6|,|,|–|
|7|he|he|AGENT→conducted(8)|
|8|conducted|conducted|ROOT→conducted(8)|
|9|concerts|フォー|PATIENT→conducted(8)|
|10|of|of|–|
|11|his|his|–|
|12|own|own|ATTR→music(13)|
|13|music|music|–|
|14|in|in|–|
|15|Moscow|avenous|–|
|16|and|and|–|
|17|Saint|sport|–|
|18|Petersburg|comics|–|
|19|.|.|–|
|20|[|.|–|
|21|3|3|–|
|22|]|]|–|

Decoder  Vis incorporation Japan in March 1890 , he conducted フォー of his own music in avenous and sport comics . . 3 ]

Swap R  he(7) AGENT→conducted(8) ⇒ PATIENT→conducted(8) / フォー(9) PATIENT→conducted(8) ⇒ AGENT→conducted(8)

## B — 18 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Visiting|Vis incorporation|CLAUSE→conducted(8)|
|2|Russia|Japan|PATIENT→Vis incorporation(1)|
|3+4|in · March|in · March|– · –|
|5|1890|1890|–|
|6|,|,|–|
|7|he|he|AGENT→conducted(8)|
|8|conducted|conducted|ROOT→conducted(8)|
|9|concerts|フォー|PATIENT→conducted(8)|
|10|of|of|–|
|11|his|his|–|
|12+13|own · music|own · music|ATTR→music(13) · –|
|14+15|in · Moscow|in · avenous|– · –|
|16|and|and|–|
|17+18|Saint · Petersburg|sport · comics|– · –|
|19|.|.|–|
|20|[|.|–|
|21|3|3|–|
|22|]|]|–|

Decoder  Vis incorporation Japan in March 1890 , he conducted フォー of his own music in avenous and sport comics . . 3 ]

Swap R  he(7) AGENT→conducted(8) ⇒ PATIENT→conducted(8) / フォー(9) PATIENT→conducted(8) ⇒ AGENT→conducted(8)

## C — 20 rows

|word|source|C|R → P|
|---|---|---|---|
|1|Visiting|Vis incorporation|CLAUSE→Vis incorporation(1)|
|2|Russia|Japan|PATIENT→Vis incorporation(1)|
|3+4|in · March|in · March|– · –|
|5|1890|1890|ATTR→Japan(2)|
|6|,|,|–|
|7|he|he|AGENT→conducted(8)|
|8|conducted|conducted|ROOT→conducted(8)|
|9|concerts|フォー|PATIENT→conducted(8)|
|10|of|of|–|
|11|his|his|–|
|12|own|own|ATTR→フォー(9)|
|13|music|music|–|
|14+15|in · Moscow|in · avenous|– · –|
|16|and|and|–|
|17|Saint|sport|–|
|18|Petersburg|comics|–|
|19|.|.|–|
|20|[|.|–|
|21|3|3|–|
|22|]|]|–|

Decoder  Vis incorporation Japan in March 1890 , he conducted フォー of his own music in avenous and sport comics . . 3 ]

Swap R  he(7) AGENT→conducted(8) ⇒ PATIENT→conducted(8) / フォー(9) PATIENT→conducted(8) ⇒ AGENT→conducted(8) / own(12) ATTR→フォー(9) ⇒ ATTR→he(7)

## D — 18 rows

|word|source|C|R → P|
|---|---|---|---|
|1+2|Visiting · Russia|Vis incorporation · Japan|CLAUSE→conducted(8) · PATIENT→Vis incorporation(1)|
|3|in|in|–|
|4|March|March|–|
|5|1890|1890|–|
|6|,|,|–|
|7|he|he|AGENT→conducted(8)|
|8+9|conducted · concerts|conducted · フォー|ROOT→conducted(8) · PATIENT→conducted(8)|
|10|of|of|–|
|11|his|his|–|
|12|own|own|ATTR→music(13)|
|13|music|music|–|
|14+15|in · Moscow|in · avenous|– · –|
|16+17|and · Saint|and · sport|– · –|
|18|Petersburg|comics|–|
|19|.|.|–|
|20|[|.|–|
|21|3|3|–|
|22|]|]|–|

Decoder  Vis incorporation Japan in March 1890 , he conducted フォー of his own music in avenous and sport comics . . 3 ]

Swap R  Vis incorporation(1) CLAUSE→conducted(8) ⇒ CLAUSE→he(7) / he(7) AGENT→conducted(8) ⇒ ROOT→he(7) / conducted(8) ROOT→conducted(8) ⇒ AGENT→he(7) / フォー(9) PATIENT→conducted(8) ⇒ –

## GUM_bio_dvorak-16

It was very successfully performed in London in 1883 , leading to many other performances in the United Kingdom and United States . [ 2 ]

Reference edits by word number {'P': [13, 18]}

Weak labels  It PATIENT→performed(5) / very MOD→successfully(4) / successfully MOD→performed(5) / performed ROOT→performed(5) / leading CLAUSE→performed(5) / many ATTR→performances(15) / other ATTR→performances(15) / United ATTR→Kingdom(19) / United ATTR→States(22)

## A — 26 rows

|word|source|C|R → P|
|---|---|---|---|
|1|It|It|AGENT→performed(5)|
|2|was|was|–|
|3|very|very|MOD→performed(5)|
|4|successfully|calmly|MOD→performed(5)|
|5|performed|performed|ROOT→performed(5)|
|6|in|in|–|
|7|London|London|–|
|8|in|in|–|
|9|1883|1883|–|
|10|,|,|–|
|11|leading|final|CLAUSE→performed(5)|
|12|to|to|–|
|13|many|many|ATTR→meeting(15)|
|14|other|other|ATTR→meeting(15)|
|15|performances|meeting|–|
|16|in|in|–|
|17|the|the|–|
|18|United|United|ATTR→营商环境(19)|
|19|Kingdom|营商环境|–|
|20|and|and|–|
|21|United|United|ATTR→营商环境(19)|
|22|States|States|–|
|23|.|.|–|
|24|[|.|–|
|25|2|2|–|
|26|]|]|–|

Decoder  It was very calmly performed in London in 1883 , final to many other meeting in the United 营商环境 and United States . . 2 ]

Swap P  many(13) ATTR→meeting(15) ⇒ ATTR→营商环境(19) / United(18) ATTR→营商环境(19) ⇒ ATTR→meeting(15)

## B — 19 rows

|word|source|C|R → P|
|---|---|---|---|
|1|It|It|AGENT→performed(5)|
|2|was|was|–|
|3|very|very|MOD→performed(5)|
|4+5|successfully · performed|calmly · performed|MOD→performed(5) · ROOT→performed(5)|
|6+7|in · London|in · London|– · –|
|8+9|in · 1883|in · 1883|– · –|
|10|,|,|–|
|11|leading|final|CLAUSE→performed(5)|
|12+13|to · many|to · many|– · AGENT→final(11)|
|14+15|other · performances|other · meeting|ATTR→meeting(15) · –|
|16|in|in|–|
|17|the|the|–|
|18+19|United · Kingdom|United · 营商环境|ATTR→营商环境(19) · –|
|20|and|and|–|
|21+22|United · States|United · States|ATTR→营商环境(19) · –|
|23|.|.|–|
|24|[|.|–|
|25|2|2|–|
|26|]|]|–|

Decoder  It was very calmly performed in London in 1883 , final to many other meeting in the United 营商环境 and United States . . 2 ]

Swap P  United(18) ATTR→营商环境(19) ⇒ ATTR→final(11)

## C — 23 rows

|word|source|C|R → P|
|---|---|---|---|
|1|It|It|AGENT→performed(5)|
|2|was|was|–|
|3|very|very|MOD→performed(5)|
|4|successfully|calmly|MOD→performed(5)|
|5|performed|performed|ROOT→performed(5)|
|6+7|in · London|in · London|– · –|
|8+9|in · 1883|in · 1883|– · –|
|10|,|,|–|
|11|leading|final|CLAUSE→performed(5)|
|12+13|to · many|to · many|– · ATTR→meeting(15)|
|14|other|other|ATTR→meeting(15)|
|15|performances|meeting|–|
|16|in|in|–|
|17|the|the|–|
|18|United|United|ATTR→营商环境(19)|
|19|Kingdom|营商环境|–|
|20|and|and|–|
|21|United|United|ATTR→营商环境(19)|
|22|States|States|–|
|23|.|.|–|
|24|[|.|–|
|25|2|2|–|
|26|]|]|–|

Decoder  It was very calmly performed in London in 1883 , final to many other meeting in the United 营商环境 and United States . . 2 ]

Swap P  many(13) ATTR→meeting(15) ⇒ ATTR→States(22) / United(18) ATTR→营商环境(19) ⇒ ATTR→many(13)

## D — 21 rows

|word|source|C|R → P|
|---|---|---|---|
|1+2|It · was|It · was|PATIENT→performed(5) · –|
|3|very|very|MOD→performed(5)|
|4|successfully|calmly|MOD→performed(5)|
|5|performed|performed|ROOT→performed(5)|
|6|in|in|–|
|7|London|London|–|
|8+9|in · 1883|in · 1883|– · –|
|10|,|,|–|
|11|leading|final|–|
|12+13|to · many|to · many|– · ATTR→meeting(15)|
|14|other|other|ATTR→meeting(15)|
|15|performances|meeting|–|
|16|in|in|–|
|17+18|the · United|the · United|– · ATTR→营商环境(19)|
|19|Kingdom|营商环境|–|
|20+21|and · United|and · United|– · ATTR→营商环境(19)|
|22|States|States|–|
|23|.|.|–|
|24|[|.|–|
|25|2|2|–|
|26|]|]|–|

Decoder  It was very calmly performed in London in 1883 , final to many other meeting in the United 营商环境 and United States . . 2 ]

Swap P  many(13) ATTR→meeting(15) ⇒ ATTR→营商环境(19) / United(18) ATTR→营商环境(19) ⇒ ATTR→meeting(15)

## GUM_interview_libertarian-18

McDonnell did well early in his term pushing back against Senate Democrats who wanted huge tax increases in response to major revenue shortfalls during the recession .

Reference edits by word number {'R': [13, 17], 'P': [15, 21]}

Weak labels  McDonnell AGENT→did(2) / did ROOT→did(2) / well MOD→did(2) / early MOD→term(7) / pushing CLAUSE→did(2) / who AGENT→wanted(14) / wanted CLAUSE→Democrats(12) / huge ATTR→increases(17) / increases PATIENT→wanted(14) / major ATTR→shortfalls(23)

## A — 27 rows

|word|source|C|R → P|
|---|---|---|---|
|1|McDonnell|Mc膽(de|AGENT→well(3)|
|2|did|did|–|
|3|well|well|ROOT→well(3)|
|4|early|early|MOD→well(3)|
|5|in|in|–|
|6|his|his|–|
|7|term|term|–|
|8|pushing|pushed|–|
|9|back|back|MOD→pushed(8)|
|10|against|against|–|
|11|Senate|Senate|–|
|12|Democrats|Democrats|–|
|13|who|who|AGENT→動作(14)|
|14|wanted|動作|–|
|15|huge|huge|ATTR→.UNKNOWN(17)|
|16|tax|tax|–|
|17|increases|.UNKNOWN|–|
|18|in|in|–|
|19|response|response|–|
|20|to|to|–|
|21|major|major|ATTR→.UNKNOWN(17)|
|22|revenue|revenue|–|
|23|shortfalls|short wallpapers|–|
|24|during|during|–|
|25|the|the|–|
|26|recession|recession|–|
|27|.|.|–|

Decoder  Mc膽(de did well early in his term pushed back against Senate Democrats who 動作 huge tax .UNKNOWN in response to major revenue short wallpapers during the recession .

Swap R  who(13) AGENT→動作(14) ⇒ – / huge(15) ATTR→.UNKNOWN(17) ⇒ ATTR→who(13) / .UNKNOWN(17) – ⇒ AGENT→動作(14) / major(21) ATTR→.UNKNOWN(17) ⇒ ATTR→who(13)

Swap P  unchanged

## B — 20 rows

|word|source|C|R → P|
|---|---|---|---|
|1|McDonnell|Mc常委iska|AGENT→well(3)|
|2+3|did · well|did · well|– · ROOT→well(3)|
|4|early|early|MOD→pushed(8)|
|5|in|in|–|
|6+7|his · term|his · term|– · –|
|8|pushing|pushed|CLAUSE→well(3)|
|9|back|back|MOD→pushed(8)|
|10|against|against|–|
|11+12|Senate · Democrats|Senate · Democrats|– · PATIENT→pushed(8)|
|13|who|who|AGENT→pushed(8)|
|14|wanted|動作|–|
|15|huge|huge|ATTR→.UNKNOWN(17)|
|16+17|tax · increases|tax · .UNKNOWN|– · PATIENT→動作(14)|
|18+19|in · response|in · .APPLICATION|– · –|
|20|to|to|–|
|21|major|major|ATTR→.UNKNOWN(17)|
|22+23|revenue · shortfalls|revenue · short wallpapers|– · PATIENT→動作(14)|
|24|during|during|–|
|25+26|the · recession|the · recession|– · –|
|27|.|.|–|

Decoder  Mc常委iska did well early in his term pushed back against Senate Democrats who 動作 huge tax .UNKNOWN in .APPLICATION to major revenue short wallpapers during the recession .

Swap R  who(13) AGENT→pushed(8) ⇒ – / huge(15) ATTR→.UNKNOWN(17) ⇒ ATTR→short wallpapers(23) / tax(16) – ⇒ AGENT→動作(14) / .UNKNOWN(17) PATIENT→動作(14) ⇒ CLAUSE→動作(14) / major(21) ATTR→.UNKNOWN(17) ⇒ ATTR→short wallpapers(23)

Swap P  unchanged

## C — 21 rows

|word|source|C|R → P|
|---|---|---|---|
|1|McDonnell|Mc膽(de|AGENT→well(3)|
|2+3|did · well|did · well|– · ROOT→well(3)|
|4|early|early|–|
|5|in|in|–|
|6|his|his|–|
|7|term|term|–|
|8|pushing|pushed|CLAUSE→well(3)|
|9|back|back|MOD→pushed(8)|
|10|against|against|–|
|11+12|Senate · Democrats|Senate · Democrats|– · PATIENT→pushed(8)|
|13|who|who|AGENT→動作(14)|
|14|wanted|動作|–|
|15|huge|huge|ATTR→.UNKNOWN(17)|
|16+17|tax · increases|tax · .UNKNOWN|– · –|
|18+19|in · response|in · .APPLICATION|– · –|
|20|to|to|–|
|21|major|major|ATTR→short wallpapers(23)|
|22+23|revenue · shortfalls|revenue · short wallpapers|– · –|
|24|during|during|–|
|25+26|the · recession|the · recession|– · –|
|27|.|.|–|

Decoder  Mc膽(de did well early in his term pushed back against Senate Democrats who 動作 huge tax .UNKNOWN in .APPLICATION to major revenue short wallpapers during the recession .

Swap R  who(13) AGENT→動作(14) ⇒ – / huge(15) ATTR→.UNKNOWN(17) ⇒ ATTR→short wallpapers(23) / tax(16) – ⇒ AGENT→short wallpapers(23)

Swap P  huge(15) ATTR→.UNKNOWN(17) ⇒ ATTR→short wallpapers(23) / major(21) ATTR→short wallpapers(23) ⇒ ATTR→.UNKNOWN(17)

## D — 24 rows

|word|source|C|R → P|
|---|---|---|---|
|1|McDonnell|Mc膽iska|AGENT→well(3)|
|2|did|did|–|
|3|well|well|ROOT→well(3)|
|4|early|early|MOD→well(3)|
|5|in|in|–|
|6|his|his|–|
|7|term|term|–|
|8|pushing|pushed|CLAUSE→動作(14)|
|9|back|back|MOD→pushed(8)|
|10|against|against|–|
|11|Senate|Senate|–|
|12|Democrats|Democrats|PATIENT→pushed(8)|
|13|who|who|AGENT→動作(14)|
|14+15|wanted · huge|動作 · huge|– · ATTR→.UNKNOWN(17)|
|16+17|tax · increases|tax · .UNKNOWN|– · –|
|18+19|in · response|in · response|– · –|
|20|to|to|–|
|21|major|major|ATTR→short wallpapers(23)|
|22|revenue|revenue|–|
|23|shortfalls|short wallpapers|PATIENT→response(19)|
|24|during|during|–|
|25|the|the|–|
|26|recession|recession|–|
|27|.|.|–|

Decoder  Mc膽iska did well early in his term pushed back against Senate Democrats who 動作 huge tax .UNKNOWN in response to major revenue short wallpapers during the recession .

Swap R  who(13) AGENT→動作(14) ⇒ – / huge(15) ATTR→.UNKNOWN(17) ⇒ ATTR→Democrats(12) / tax(16) – ⇒ AGENT→動作(14) / .UNKNOWN(17) – ⇒ CLAUSE→動作(14)

Swap P  huge(15) ATTR→.UNKNOWN(17) ⇒ ATTR→動作(14) / major(21) ATTR→short wallpapers(23) ⇒ ATTR→動作(14)
