# Paired traces, edit training enabled, checkpoint 9101

Order starts with first complex examples and shortest by source order. Later examples are qualitative selections prioritizing all arms initially correct, exact focus words, contrasts, readable output and short length. Readable addresses are 1-based. JSON uses zero-based indices. C shows decoded, trimmed words. P destination is the result of query–key addressing. Unlabelled members are omitted from edges.

## GUM_academic_exposure-22 (fixed) 

 Moreover , one study found no changes at all in performance , across proficiency levels , after either 2 or 4 years of limited exposure [ 22 ] .

Weak reference Moreover(1) MOD→found(5) / one(3) ATTR→study(4) / study(4) AGENT→found(5) / found(5) ROOT→found(5) / changes(7) PATIENT→found(5) / 2(19) ATTR→years(22) / limited(24) ATTR→exposure(25)

### A 

C rows Besides | , | one | study found | No | changes | at | all | in | 行驶 | , | across | restraint | levels | , | after | unbiased | 2 | or | 4 | years | of | limited | 競爭 | . | 22 | ] | .

Decoder Besides , one study found No changes at all in 行驶 , across restraint levels , after unbiased 2 or 4 years of limited 競爭 . 22 ] . 

Edges Besides(1) MOD→found(5) / one(3) AGENT→found(5) / study(4) AGENT→found(5) / found(5) ROOT→found(5) / 2(19) ATTR→years(22) / 4(21) ATTR→years(22) / limited(24) ATTR→years(22)

Edit P 3 19 one(3) AGENT→found(5) ⇒ AGENT→years(22) / 2(19) ATTR→years(22) ⇒ ATTR→found(5) [initial, clean, words] [False, False, True]

Edit R 4 7 Besides(1) MOD→found(5) ⇒ MOD→changes(7) / study(4) AGENT→found(5) ⇒ – / found(5) ROOT→found(5) ⇒ PATIENT→found(5) / changes(7) – ⇒ AGENT→found(5) [initial, clean, words] [False, False, True]

### B 

C rows Besides | , | one | study found | No changes | at all | in | 行驶 | , | across restraint | levels | , | after | unbiased | 2 | or | 4 | years | of | limited | 競爭 | . | 22 | ] | .

Decoder Besides , one study found No changes at all in 行驶 , across restraint levels , after unbiased 2 or 4 years of limited 競爭 . 22 ] . 

Edges Besides(1) MOD→found(5) / one(3) AGENT→found(5) / study(4) AGENT→found(5) / found(5) ROOT→found(5) / changes(7) PATIENT→found(5) / 2(19) ATTR→levels(15) / 4(21) ATTR→years(22) / limited(24) ATTR→years(22)

Edit P 3 19 one(3) AGENT→found(5) ⇒ AGENT→levels(15) / 2(19) ATTR→levels(15) ⇒ ATTR→found(5) [initial, clean, words] [False, False, True]

Edit R 4 7 study(4) AGENT→found(5) ⇒ – / found(5) ROOT→found(5) ⇒ PATIENT→found(5) / No(6) – ⇒ AGENT→found(5) / changes(7) PATIENT→found(5) ⇒ ROOT→found(5) [initial, clean, words] [True, False, True]

### C 

C rows Besides | , | one study | found | No | changes | at | all | in | 行驶 | , | across | restraint levels | , | after | unbiased 2 | or | 4 | years | of | limited 競爭 | . | 22 ] | .

Decoder Besides , one study found No changes at all in 行驶 , across restraint levels , after unbiased 2 or 4 years of limited 競爭 . 22 ] . 

Edges Besides(1) MOD→found(5) / one(3) AGENT→found(5) / found(5) ROOT→found(5) / changes(7) PATIENT→No(6) / restraint(14) ATTR→levels(15) / 2(19) ATTR→levels(15) / 4(21) ATTR→years(22) / limited(24) ATTR→競爭(25)

Edit P 3 19 one(3) AGENT→found(5) ⇒ AGENT→levels(15) / 2(19) ATTR→levels(15) ⇒ ATTR→found(5) [initial, clean, words] [False, False, True]

Edit R 4 7 study(4) – ⇒ PATIENT→found(5) / changes(7) PATIENT→No(6) ⇒ – [initial, clean, words] [False, False, True]

### D 

C rows Besides , | one study | found | No changes | at | all | in | 行驶 | , | across | restraint levels | , | after | unbiased | 2 or | 4 years | of | limited 競爭 | . | 22 | ] | .

Decoder Besides , one study found No changes at all in 行驶 , across restraint levels , after unbiased 2 or 4 years of limited 競爭 . 22 ] . 

Edges Besides(1) MOD→found(5) / one(3) AGENT→study(4) / study(4) AGENT→found(5) / found(5) ROOT→found(5) / changes(7) PATIENT→found(5) / all(9) MOD→changes(7) / 2(19) ATTR→years(22) / 4(21) ATTR→years(22) / limited(24) ATTR→競爭(25)

Edit P 3 19 one(3) AGENT→study(4) ⇒ AGENT→years(22) / 2(19) ATTR→years(22) ⇒ ATTR→study(4) [initial, clean, words] [False, False, True]

Edit R 4 7 study(4) AGENT→found(5) ⇒ PATIENT→found(5) / changes(7) PATIENT→found(5) ⇒ AGENT→found(5) [initial, clean, words] [True, True, True]

## GUM_conversation_grounded-10 (fixed) 

 You 're so stupid thinking I spent the night .

Weak reference You(1) AGENT→stupid(4) / so(3) MOD→stupid(4) / stupid(4) ROOT→stupid(4) / thinking(5) CLAUSE→stupid(4) / I(6) AGENT→spent(7) / spent(7) CLAUSE→thinking(5) / night(9) PATIENT→spent(7)

### A 

C rows You | 're | so | horrible thinking | I | spent | the morning | .

Decoder You 're so horrible thinking I spent the morning . 

Edges You(1) AGENT→horrible(4) / so(3) MOD→horrible(4) / horrible(4) ROOT→horrible(4) / thinking(5) CLAUSE→horrible(4) / I(6) AGENT→spent(7) / spent(7) CLAUSE→thinking(5) / morning(9) PATIENT→spent(7)

Edit R 6 9 I(6) AGENT→spent(7) ⇒ – / the(8) – ⇒ AGENT→spent(7) / morning(9) PATIENT→spent(7) ⇒ AGENT→spent(7) [initial, clean, words] [True, False, False]

### B 

C rows You | 're so | horrible thinking | I spent | the morning | .

Decoder You 're so horrible thinking I spent the morning . 

Edges You(1) AGENT→horrible(4) / so(3) MOD→horrible(4) / horrible(4) CLAUSE→thinking(5) / thinking(5) ROOT→thinking(5) / I(6) AGENT→spent(7) / spent(7) CLAUSE→morning(9) / morning(9) PATIENT→spent(7)

Edit R 6 9 I(6) AGENT→spent(7) ⇒ – / spent(7) CLAUSE→morning(9) ⇒ PATIENT→morning(9) / the(8) – ⇒ AGENT→spent(7) / morning(9) PATIENT→spent(7) ⇒ CLAUSE→spent(7) [initial, clean, words] [True, False, False]

### C 

C rows You | 're | so horrible | thinking | I spent | the | morning | .

Decoder You 're so horrible thinking I spent the morning . 

Edges You(1) AGENT→horrible(4) / so(3) MOD→horrible(4) / horrible(4) ROOT→thinking(5) / thinking(5) ROOT→horrible(4) / I(6) AGENT→spent(7) / spent(7) CLAUSE→thinking(5) / morning(9) PATIENT→spent(7)

Edit R 6 9 I(6) AGENT→spent(7) ⇒ PATIENT→spent(7) / morning(9) PATIENT→spent(7) ⇒ AGENT→spent(7) [initial, clean, words] [True, True, False]

### D 

C rows You | 're | so horrible | thinking | I spent | the | morning | .

Decoder You 're so horrible thinking I spent the morning . 

Edges You(1) AGENT→horrible(4) / so(3) MOD→horrible(4) / horrible(4) ROOT→horrible(4) / thinking(5) ROOT→thinking(5) / I(6) AGENT→spent(7) / spent(7) CLAUSE→thinking(5) / morning(9) PATIENT→spent(7)

Edit R 6 9 I(6) AGENT→spent(7) ⇒ PATIENT→spent(7) / morning(9) PATIENT→spent(7) ⇒ AGENT→spent(7) [initial, clean, words] [True, True, False]

## GUM_essay_tools-25 (fixed) 

 Hard work and virtue have succumbed to corporate contrivance .

Weak reference Hard(1) ATTR→work(2) / work(2) AGENT→succumbed(6) / succumbed(6) ROOT→succumbed(6) / corporate(8) ATTR→contrivance(9)

### A 

C rows _hard | work | and golden | have | 我个人 spd | to | 整 | contrivance | .

Decoder _hard work and golden have 我个人 spd to 整 contrivance . 

Edges work(2) AGENT→我个人 spd(6) / 我个人 spd(6) ROOT→我个人 spd(6) / 整(8) ATTR→contrivance(9)

Edit P 1 8 整(8) ATTR→contrivance(9) ⇒ ATTR→我个人 spd(6) [initial, clean, words] [False, False, False]

### B 

C rows _hard work | and golden | have | 我个人 spd | to | 整 | contriv bloody | .

Decoder _hard work and golden have 我个人 spd to 整 contriv bloody . 

Edges work(2) AGENT→我个人 spd(6) / 我个人 spd(6) ROOT→我个人 spd(6) / 整(8) ATTR→contriv bloody(9)

Edit P 1 8 work(2) AGENT→我个人 spd(6) ⇒ AGENT→contriv bloody(9) / 整(8) ATTR→contriv bloody(9) ⇒ ATTR→我个人 spd(6) [initial, clean, words] [False, False, False]

### C 

C rows _hard | work | and | golden have | 我个人 spd | to | 整 | contrivance | .

Decoder _hard work and golden have 我个人 spd to 整 contrivance . 

Edges work(2) AGENT→我个人 spd(6) / 我个人 spd(6) ROOT→我个人 spd(6)

Edit P 1 8 unchanged [initial, clean, words] [False, False, False]

### D 

C rows _hard | work | and | golden | have | 我个人 spd | to | 整 contrivance | .

Decoder _hard work and golden have 我个人 spd to 整 contrivance . 

Edges work(2) AGENT→我个人 spd(6) / 我个人 spd(6) ROOT→我个人 spd(6) / 整(8) ATTR→contrivance(9) / contrivance(9) PATIENT→我个人 spd(6)

Edit P 1 8 整(8) ATTR→contrivance(9) ⇒ ATTR→我个人 spd(6) [initial, clean, words] [False, False, False]

## dev-s3 (fixed) 

 這種 車輛 如果 歸 私人 擁有 ， 多半 會 設置 昂貴 的 音頻 設備 、 電視 機 、 影碟 機 ， 以及 吧台 和 冰箱 。

Weak reference 車輛(2) AGENT→設置(10) / 歸(4) CLAUSE→設置(10) / 私人(5) AGENT→擁有(6) / 擁有(6) CLAUSE→歸(4) / 多半(8) MOD→設置(10) / 設置(10) ROOT→設置(10) / 昂貴(11) ATTR→設備(14) / 設備(14) PATIENT→設置(10)

### A 

C rows 這種 車輛 | therapy 歸 | 私人 擁有 | ， | implications | 會 | 設置 昂貴 | 的 | 音頻 | 設備 | 、 | 電視 機 | 、 | 影碟 機 | ， | 以及 借口台 | 和 冰箱 | 。

Decoder 這種 車輛 therapy 歸 私人 擁有 ， implications 會 設置 昂貴 的 音頻 設備 、 電視 機 、 影碟 機 ， 以及 借口台 和 冰箱 。 

Edges 車輛(2) AGENT→設置(10) / 歸(4) CLAUSE→設置(10) / 擁有(6) CLAUSE→歸(4) / implications(8) MOD→implications(8) / 設置(10) ROOT→設置(10) / 昂貴(11) ATTR→設備(14) / 設備(14) PATIENT→歸(4)

Edit R 2 14 這種(1) – ⇒ PATIENT→設置(10) / 車輛(2) AGENT→設置(10) ⇒ PATIENT→設置(10) / 昂貴(11) ATTR→設備(14) ⇒ ATTR→這種(1) / 設備(14) PATIENT→歸(4) ⇒ – [initial, clean, words] [False, False, True]

### B 

C rows 這種 | 車輛 | therapy | 歸 私人 | 擁有 | ， | implications | 會 | 設置 昂貴 | 的 | 音頻 | 設備 | 、 電視 | 機 | 、 | 影碟 | 機 | ， | 以及 | 借口台 | 和 | 冰箱 | 。

Decoder 這種 車輛 therapy 歸 私人 擁有 ， implications 會 設置 昂貴 的 音頻 設備 、 電視 機 、 影碟 機 ， 以及 借口台 和 冰箱 。 

Edges 車輛(2) AGENT→設置(10) / 歸(4) CLAUSE→設置(10) / 擁有(6) CLAUSE→歸(4) / implications(8) MOD→設置(10) / 設置(10) ROOT→設置(10) / 昂貴(11) ATTR→設備(14) / 設備(14) PATIENT→設置(10)

Edit R 2 14 車輛(2) AGENT→設置(10) ⇒ PATIENT→設置(10) / 設備(14) PATIENT→設置(10) ⇒ AGENT→設置(10) [initial, clean, words] [True, True, True]

### C 

C rows 這種 | 車輛 | therapy | 歸 | 私人 擁有 | ， | implications 會 | 設置 | 昂貴 的 | 音頻 設備 | 、 | 電視 機 | 、 | 影碟 | 機 | ， | 以及 借口台 | 和 | 冰箱 | 。

Decoder 這種 車輛 therapy 歸 私人 擁有 ， implications 會 設置 昂貴 的 音頻 設備 、 電視 機 、 影碟 機 ， 以及 借口台 和 冰箱 。 

Edges 車輛(2) AGENT→設置(10) / 歸(4) CLAUSE→設置(10) / 私人(5) AGENT→擁有(6) / 擁有(6) CLAUSE→歸(4) / implications(8) MOD→設備(14) / 設置(10) ROOT→設置(10) / 昂貴(11) ATTR→設備(14) / 設備(14) PATIENT→歸(4)

Edit R 2 14 車輛(2) AGENT→設置(10) ⇒ PATIENT→設置(10) / implications(8) MOD→設備(14) ⇒ MOD→車輛(2) / 昂貴(11) ATTR→設備(14) ⇒ ATTR→車輛(2) / 設備(14) PATIENT→歸(4) ⇒ AGENT→歸(4) [initial, clean, words] [False, False, True]

### D 

C rows 這種 | 車輛 | therapy 歸 | 私人 擁有 | ， | implications 會 | 設置 | 昂貴 的 | 音頻 設備 | 、 | 電視 | 機 | 、 | 影碟 | 機 | ， | 以及 | 借口台 | 和 | 冰箱 | 。

Decoder 這種 車輛 therapy 歸 私人 擁有 ， implications 會 設置 昂貴 的 音頻 設備 、 電視 機 、 影碟 機 ， 以及 借口台 和 冰箱 。 

Edges 車輛(2) AGENT→設置(10) / 歸(4) CLAUSE→設置(10) / 擁有(6) PATIENT→歸(4) / implications(8) MOD→設置(10) / 設置(10) ROOT→設置(10) / 昂貴(11) ATTR→設備(14) / 設備(14) PATIENT→歸(4)

Edit R 2 14 車輛(2) AGENT→設置(10) ⇒ PATIENT→設置(10) / 設備(14) PATIENT→歸(4) ⇒ AGENT→歸(4) [initial, clean, words] [False, False, True]

## dev-s24 (fixed) 

 包 白 鐵路 全線 共 設有 車站 19 座 。

Weak reference 全線(4) AGENT→設有(6) / 共(5) MOD→設有(6) / 設有(6) ROOT→設有(6) / 車站(7) PATIENT→設有(6) / 19(8) ATTR→座(9) / 座(9) CLAUSE→車站(7)

### A 

C rows 包 | 白 鐵路 | 温線 | 共 設有 | 車站 | 19 | 座 | 。

Decoder 包 白 鐵路 温線 共 設有 車站 19 座 。 

Edges 温線(4) AGENT→設有(6) / 共(5) MOD→設有(6) / 設有(6) ROOT→設有(6) / 車站(7) PATIENT→設有(6) / 19(8) ATTR→座(9) / 座(9) PATIENT→設有(6)

Edit R 4 7 温線(4) AGENT→設有(6) ⇒ PATIENT→設有(6) / 車站(7) PATIENT→設有(6) ⇒ AGENT→設有(6) [initial, clean, words] [True, True, False]

### B 

C rows 包 | 白 | 鐵路 温線 | 共 | 設有 車站 | 19 | 座 | 。

Decoder 包 白 鐵路 温線 共 設有 車站 19 座 。 

Edges 温線(4) AGENT→設有(6) / 共(5) MOD→設有(6) / 設有(6) ROOT→設有(6) / 車站(7) PATIENT→設有(6) / 19(8) ATTR→座(9) / 座(9) PATIENT→設有(6)

Edit R 4 7 鐵路(3) – ⇒ ROOT→設有(6) / 温線(4) AGENT→設有(6) ⇒ PATIENT→設有(6) / 設有(6) ROOT→設有(6) ⇒ – / 車站(7) PATIENT→設有(6) ⇒ AGENT→設有(6) [initial, clean, words] [True, False, False]

### C 

C rows 包 | 白 | 鐵路 | 温線 共 | 設有 | 車站 | 19 座 | 。

Decoder 包 白 鐵路 温線 共 設有 車站 19 座 。 

Edges 温線(4) AGENT→設有(6) / 共(5) MOD→設有(6) / 車站(7) AGENT→設有(6) / 19(8) ATTR→座(9)

Edit R 4 7 unchanged [initial, clean, words] [False, False, False]

### D 

C rows 包 | 白 | 鐵路 | 温線 | 共 設有 | 車站 | 19 座 | 。

Decoder 包 白 鐵路 温線 共 設有 車站 19 座 。 

Edges 共(5) MOD→設有(6) / 設有(6) ROOT→設有(6) / 車站(7) AGENT→設有(6) / 19(8) ATTR→座(9)

Edit R 4 7 温線(4) – ⇒ AGENT→設有(6) / 車站(7) AGENT→設有(6) ⇒ – [initial, clean, words] [False, False, False]

## dev-s6 (fixed) 

 數百萬 的 巧克力 棒 被 撤下 櫃檯 ， 而 瑪氏 則 中斷 了 生產 ， 公司 損失 達 四百五十萬 美 元 。

Weak reference 數百萬(1) ATTR→棒(4) / 棒(4) PATIENT→撤下(6) / 撤下(6) ROOT→撤下(6) / 櫃檯(7) PATIENT→撤下(6) / 瑪氏(10) AGENT→中斷(12) / 生產(14) PATIENT→中斷(12) / 損失(17) AGENT→達(18) / 四百五十萬(19) ATTR→元(21) / 元(21) PATIENT→達(18)

### A 

C rows 數百萬 | 的 | 巧克力 棒 | 被 | 排列下 明顯 shack.B | ， | 而 | 瑪 diesem | 則 | 中斷 了 | 生產 | ， | 公司 | 寫失 達 | 四百رس_Row | 美 | 元 | 。

Decoder 數百萬 的 巧克力 棒 被 排列下 明顯 shack.B ， 而 瑪 diesem 則 中斷 了 生產 ， 公司 寫失 達 四百رس_Row 美 元 。 

Edges 排列下(6) CLAUSE→中斷(12) / 明顯 shack.B(7) PATIENT→排列下(6) / 瑪 diesem(10) AGENT→中斷(12) / 中斷(12) ROOT→中斷(12) / 生產(14) PATIENT→中斷(12) / 公司(16) AGENT→中斷(12) / 寫失(17) CLAUSE→中斷(12) / 四百رس_Row(19) ATTR→元(21) / 元(21) PATIENT→達(18)

Edit P 1 19 四百رس_Row(19) ATTR→元(21) ⇒ ATTR→棒(4) [initial, clean, words] [False, False, False]

Edit R 10 14 瑪 diesem(10) AGENT→中斷(12) ⇒ PATIENT→中斷(12) / 生產(14) PATIENT→中斷(12) ⇒ AGENT→中斷(12) [initial, clean, words] [True, True, False]

### B 

C rows 數百萬 | 的 | 巧克力 棒 | 被 | 排列下 明顯 shack.B | ， | 而 | 瑪 diesem | 則 | 中斷 | 了 生產 | ， | 公司 | 寫失 達 | 四百七_Row | 美 | 元 | 。

Decoder 數百萬 的 巧克力 棒 被 排列下 明顯 shack.B ， 而 瑪 diesem 則 中斷 了 生產 ， 公司 寫失 達 四百七_Row 美 元 。 

Edges 數百萬(1) ATTR→棒(4) / 棒(4) PATIENT→排列下(6) / 排列下(6) CLAUSE→中斷(12) / 明顯 shack.B(7) PATIENT→排列下(6) / 中斷(12) ROOT→中斷(12) / 生產(14) PATIENT→中斷(12) / 公司(16) AGENT→元(21) / 寫失(17) CLAUSE→中斷(12) / 四百七_Row(19) ATTR→元(21) / 元(21) PATIENT→達(18)

Edit P 1 19 數百萬(1) ATTR→棒(4) ⇒ ATTR→元(21) / 四百七_Row(19) ATTR→元(21) ⇒ ATTR→棒(4) [initial, clean, words] [True, True, False]

Edit R 10 14 生產(14) PATIENT→中斷(12) ⇒ AGENT→中斷(12) [initial, clean, words] [False, False, False]

### C 

C rows 數百萬 | 的 | 巧克力 | 棒 | 被 | 排列下 明顯 shack.B | ， | 而 | 瑪 diesem | 則 中斷 | 了 | 生產 | ， | 公司 寫失 | 達 | 四百迟_Row 美 | 元 | 。

Decoder 數百萬 的 巧克力 棒 被 排列下 明顯 shack.B ， 而 瑪 diesem 則 中斷 了 生產 ， 公司 寫失 達 四百迟_Row 美 元 。 

Edges 數百萬(1) ATTR→棒(4) / 排列下(6) CLAUSE→中斷(12) / 明顯 shack.B(7) PATIENT→排列下(6) / 瑪 diesem(10) AGENT→中斷(12) / 中斷(12) ROOT→中斷(12) / 生產(14) PATIENT→中斷(12) / 公司(16) AGENT→達(18) / 寫失(17) CLAUSE→中斷(12) / 四百迟_Row(19) ATTR→元(21) / 元(21) PATIENT→達(18)

Edit P 1 19 數百萬(1) ATTR→棒(4) ⇒ ATTR→元(21) / 四百迟_Row(19) ATTR→元(21) ⇒ ATTR→棒(4) [initial, clean, words] [True, True, False]

Edit R 10 14 瑪 diesem(10) AGENT→中斷(12) ⇒ PATIENT→中斷(12) / 生產(14) PATIENT→中斷(12) ⇒ AGENT→中斷(12) [initial, clean, words] [True, True, False]

### D 

C rows 數百萬 | 的 | 巧克力 棒 | 被 | 排列下 明顯 shack.B | ， | 而 | 瑪 diesem | 則 中斷 | 了 | 生產 | ， | 公司 寫失 | 達 | 四百رس.tile 美 | 元 | 。

Decoder 數百萬 的 巧克力 棒 被 排列下 明顯 shack.B ， 而 瑪 diesem 則 中斷 了 生產 ， 公司 寫失 達 四百رس.tile 美 元 。 

Edges 數百萬(1) ATTR→棒(4) / 排列下(6) ROOT→排列下(6) / 明顯 shack.B(7) PATIENT→排列下(6) / 瑪 diesem(10) AGENT→寫失(17) / 生產(14) PATIENT→寫失(17) / 公司(16) AGENT→寫失(17) / 四百رس.tile(19) ATTR→元(21) / 元(21) PATIENT→達(18)

Edit P 1 19 數百萬(1) ATTR→棒(4) ⇒ ATTR→元(21) / 四百رس.tile(19) ATTR→元(21) ⇒ ATTR→棒(4) [initial, clean, words] [True, True, False]

Edit R 10 14 瑪 diesem(10) AGENT→寫失(17) ⇒ PATIENT→寫失(17) / 生產(14) PATIENT→寫失(17) ⇒ AGENT→寫失(17) [initial, clean, words] [False, False, False]

## dev-s451 (fixed) 

 40 樓 為 Penthouse ， 設 4 個 複式 單位 。

Weak reference 40(1) ATTR→樓(2) / 樓(2) AGENT→設(6) / Penthouse(4) CLAUSE→設(6) / 設(6) ROOT→設(6) / 4(7) ATTR→單位(10) / 單位(10) PATIENT→設(6)

### A 

C rows 40 | 樓 | 為 | notenthouse | ， | 設 4 | 個 | 複式 單位 | 。

Decoder 40 樓 為 notenthouse ， 設 4 個 複式 單位 。 

Edges 40(1) ATTR→樓(2) / 樓(2) AGENT→設(6) / notenthouse(4) CLAUSE→設(6) / 設(6) ROOT→設(6) / 4(7) ATTR→單位(10) / 複式(9) ATTR→單位(10) / 單位(10) PATIENT→設(6)

Edit P 1 7 40(1) ATTR→樓(2) ⇒ ATTR→設(6) / 設(6) ROOT→設(6) ⇒ ROOT→樓(2) / 4(7) ATTR→單位(10) ⇒ ATTR→樓(2) [initial, clean, words] [True, False, True]

Edit R 2 10 40(1) ATTR→樓(2) ⇒ ATTR→複式(9) / 樓(2) AGENT→設(6) ⇒ ATTR→設(6) / 4(7) ATTR→單位(10) ⇒ ATTR→個(8) / 複式(9) ATTR→單位(10) ⇒ AGENT→設(6) / 單位(10) PATIENT→設(6) ⇒ AGENT→設(6) [initial, clean, words] [True, False, True]

### B 

C rows 40 | 樓 | 為 notenthouse | ， | 設 4 | 個 複式 | 單位 | 。

Decoder 40 樓 為 notenthouse ， 設 4 個 複式 單位 。 

Edges 40(1) ATTR→樓(2) / 樓(2) AGENT→設(6) / notenthouse(4) ROOT→設(6) / 設(6) ROOT→單位(10) / 4(7) ATTR→單位(10) / 單位(10) PATIENT→設(6)

Edit P 1 7 40(1) ATTR→樓(2) ⇒ ATTR→單位(10) / 設(6) ROOT→單位(10) ⇒ ROOT→樓(2) / 4(7) ATTR→單位(10) ⇒ ATTR→樓(2) [initial, clean, words] [True, False, True]

Edit R 2 10 樓(2) AGENT→設(6) ⇒ PATIENT→設(6) / 單位(10) PATIENT→設(6) ⇒ AGENT→設(6) [initial, clean, words] [True, True, True]

### C 

C rows 40 | 樓 | 為 | notenthouse | ， | 設 | 4 | 個 | 複式 單位 | 。

Decoder 40 樓 為 notenthouse ， 設 4 個 複式 單位 。 

Edges 40(1) ATTR→樓(2) / 樓(2) AGENT→設(6) / 設(6) ROOT→設(6) / 4(7) ATTR→單位(10) / 複式(9) ATTR→單位(10)

Edit P 1 7 40(1) ATTR→樓(2) ⇒ ATTR→單位(10) / 4(7) ATTR→單位(10) ⇒ ATTR→樓(2) [initial, clean, words] [True, True, True]

Edit R 2 10 40(1) ATTR→樓(2) ⇒ ATTR→單位(10) / 樓(2) AGENT→設(6) ⇒ – / 4(7) ATTR→單位(10) ⇒ ATTR→樓(2) / 複式(9) ATTR→單位(10) ⇒ ATTR→樓(2) / 單位(10) – ⇒ AGENT→設(6) [initial, clean, words] [False, False, True]

### D 

C rows 40 樓 | 為 | notenthouse | ， | 設 | 4 個 | 複式 單位 | 。

Decoder 40 樓 為 notenthouse ， 設 4 個 複式 單位 。 

Edges 40(1) ATTR→樓(2) / 樓(2) AGENT→notenthouse(4) / 4(7) ATTR→單位(10) / 複式(9) ATTR→單位(10)

Edit P 1 7 40(1) ATTR→樓(2) ⇒ ATTR→單位(10) / 4(7) ATTR→單位(10) ⇒ ATTR→樓(2) [initial, clean, words] [True, True, True]

Edit R 2 10 樓(2) AGENT→notenthouse(4) ⇒ – / 單位(10) – ⇒ AGENT→設(6) [initial, clean, words] [False, False, True]

## GUM_letter_arendt-26 (illustrative) 

 I feel quite well now and I am watching myself .

Weak reference I(1) AGENT→feel(2) / feel(2) ROOT→feel(2) / quite(3) MOD→well(4) / well(4) MOD→feel(2) / now(5) MOD→feel(2) / I(7) AGENT→watching(9) / myself(10) PATIENT→watching(9)

### A 

C rows I | feel quite | well | now | and | I | am watching | myself | .

Decoder I feel quite well now and I am watching myself . 

Edges I(1) AGENT→feel(2) / feel(2) ROOT→feel(2) / quite(3) MOD→well(4) / well(4) MOD→feel(2) / now(5) MOD→feel(2) / I(7) AGENT→watching(9) / watching(9) CLAUSE→feel(2) / myself(10) PATIENT→watching(9)

Edit R 7 10 I(7) AGENT→watching(9) ⇒ PATIENT→watching(9) / myself(10) PATIENT→watching(9) ⇒ AGENT→watching(9) [initial, clean, words] [True, True, True]

### B 

C rows I | feel | quite | well | now | and | I | am | watching myself | .

Decoder I feel quite well now and I am watching myself . 

Edges I(1) AGENT→feel(2) / feel(2) ROOT→feel(2) / quite(3) MOD→well(4) / well(4) MOD→feel(2) / now(5) MOD→feel(2) / I(7) AGENT→watching(9) / watching(9) CLAUSE→feel(2) / myself(10) PATIENT→watching(9)

Edit R 7 10 I(7) AGENT→watching(9) ⇒ CLAUSE→watching(9) / watching(9) CLAUSE→feel(2) ⇒ AGENT→feel(2) / myself(10) PATIENT→watching(9) ⇒ AGENT→watching(9) [initial, clean, words] [True, False, True]

### C 

C rows I feel | quite well | now | and | I | am | watching myself | .

Decoder I feel quite well now and I am watching myself . 

Edges I(1) AGENT→feel(2) / feel(2) ROOT→feel(2) / quite(3) MOD→well(4) / well(4) MOD→feel(2) / now(5) MOD→feel(2) / I(7) AGENT→watching(9) / watching(9) CLAUSE→feel(2) / myself(10) PATIENT→watching(9)

Edit R 7 10 I(7) AGENT→watching(9) ⇒ PATIENT→watching(9) / myself(10) PATIENT→watching(9) ⇒ AGENT→watching(9) [initial, clean, words] [True, True, True]

### D 

C rows I | feel | quite well | now | and | I | am | watching myself | .

Decoder I feel quite well now and I am watching myself . 

Edges I(1) AGENT→feel(2) / feel(2) ROOT→feel(2) / quite(3) MOD→well(4) / well(4) MOD→feel(2) / now(5) MOD→feel(2) / I(7) AGENT→watching(9) / watching(9) CLAUSE→feel(2) / myself(10) PATIENT→watching(9)

Edit R 7 10 I(7) AGENT→watching(9) ⇒ PATIENT→watching(9) / myself(10) PATIENT→watching(9) ⇒ AGENT→watching(9) [initial, clean, words] [True, True, True]

## GUM_essay_evolved-13 (illustrative) 

 Each of us , however , sees drastic changes in our lifestyle and environment over a matter of a few years .

Weak reference Each(1) AGENT→sees(7) / however(5) MOD→sees(7) / sees(7) ROOT→sees(7) / drastic(8) ATTR→changes(9) / changes(9) PATIENT→sees(7) / few(20) ATTR→years(21)

### A 

C rows Each | of us | , however | , | sees drastic | changes | in | our 站长 | and », | over | a matter | of | a | few | years | .

Decoder Each of us , however , sees drastic changes in our 站长 and », over a matter of a few years . 

Edges Each(1) PATIENT→sees(7) / however(5) MOD→sees(7) / sees(7) ROOT→sees(7) / drastic(8) ATTR→changes(9) / changes(9) PATIENT→sees(7) / few(20) ATTR→years(21)

Edit R 1 9 drastic(8) ATTR→changes(9) ⇒ ATTR→Each(1) [initial, clean, words] [False, False, False]

Edit P 8 20 sees(7) ROOT→sees(7) ⇒ ROOT→years(21) / drastic(8) ATTR→changes(9) ⇒ ATTR→years(21) / few(20) ATTR→years(21) ⇒ ATTR→sees(7) [initial, clean, words] [True, False, True]

### B 

C rows Each | of | us | , however | , | sees | drastic | changes | in | our 站长 | and », | over | a matter | of | a few | years | .

Decoder Each of us , however , sees drastic changes in our 站长 and », over a matter of a few years . 

Edges Each(1) AGENT→sees(7) / us(3) AGENT→sees(7) / however(5) MOD→drastic(8) / sees(7) ROOT→sees(7) / drastic(8) ATTR→changes(9) / changes(9) PATIENT→sees(7) / few(20) ATTR→years(21)

Edit R 1 9 Each(1) AGENT→sees(7) ⇒ PATIENT→sees(7) / changes(9) PATIENT→sees(7) ⇒ AGENT→sees(7) [initial, clean, words] [True, True, False]

Edit P 8 20 drastic(8) ATTR→changes(9) ⇒ ATTR→years(21) / few(20) ATTR→years(21) ⇒ ATTR→changes(9) [initial, clean, words] [True, True, True]

### C 

C rows Each | of | us | , | however | , sees | drastic changes | in | our | 站长 | and | », | over | a | matter | of | a | few years | .

Decoder Each of us , however , sees drastic changes in our 站长 and », over a matter of a few years . 

Edges Each(1) AGENT→sees(7) / us(3) AGENT→sees(7) / however(5) MOD→Each(1) / sees(7) ROOT→sees(7) / drastic(8) ATTR→changes(9) / changes(9) PATIENT→sees(7) / few(20) ATTR→years(21)

Edit R 1 9 Each(1) AGENT→sees(7) ⇒ PATIENT→sees(7) / however(5) MOD→Each(1) ⇒ MOD→changes(9) / drastic(8) ATTR→changes(9) ⇒ ATTR→Each(1) / changes(9) PATIENT→sees(7) ⇒ AGENT→sees(7) [initial, clean, words] [True, False, False]

Edit P 8 20 drastic(8) ATTR→changes(9) ⇒ ATTR→years(21) / few(20) ATTR→years(21) ⇒ ATTR→changes(9) [initial, clean, words] [True, True, True]

### D 

C rows Each of | us | , | however | , sees | drastic changes | in | our | 站长 | and | », | over | a | matter | of | a | few years | .

Decoder Each of us , however , sees drastic changes in our 站长 and », over a matter of a few years . 

Edges however(5) MOD→sees(7) / sees(7) ROOT→sees(7) / drastic(8) ATTR→changes(9) / changes(9) PATIENT→sees(7) / few(20) ATTR→years(21)

Edit R 1 9 Each(1) – ⇒ PATIENT→sees(7) / changes(9) PATIENT→sees(7) ⇒ – [initial, clean, words] [False, False, False]

Edit P 8 20 drastic(8) ATTR→changes(9) ⇒ ATTR→years(21) / few(20) ATTR→years(21) ⇒ ATTR→changes(9) [initial, clean, words] [True, True, True]

## dev-s327 (illustrative) 

 像 富 人 住宅 一樣 ， 教堂 和 修道 院 通常 也 帶有 花園 。

Weak reference 一樣(5) CLAUSE→帶有(13) / 教堂(7) AGENT→帶有(13) / 通常(11) MOD→帶有(13) / 帶有(13) ROOT→帶有(13) / 花園(14) PATIENT→帶有(13)

### A 

C rows 像 | 富 | 人 | 住宅 | 一樣 | ， | 教堂 | 和 修道 | 院 | 通常 | 也 帶有 | 花園 | 。

Decoder 像 富 人 住宅 一樣 ， 教堂 和 修道 院 通常 也 帶有 花園 。 

Edges 人(3) AGENT→住宅(4) / 住宅(4) AGENT→富(2) / 一樣(5) MOD→一樣(5) / 教堂(7) AGENT→帶有(13) / 通常(11) MOD→帶有(13) / 帶有(13) ROOT→帶有(13) / 花園(14) PATIENT→帶有(13)

Edit R 7 14 教堂(7) AGENT→帶有(13) ⇒ PATIENT→帶有(13) / 花園(14) PATIENT→帶有(13) ⇒ AGENT→帶有(13) [initial, clean, words] [True, True, True]

### B 

C rows 像 富 | 人 | 住宅 | 一樣 | ， 教堂 | 和 修道 | 院 | 通常 | 也 | 帶有 花園 | 。

Decoder 像 富 人 住宅 一樣 ， 教堂 和 修道 院 通常 也 帶有 花園 。 

Edges 富(2) CLAUSE→像(1) / 住宅(4) PATIENT→富(2) / 一樣(5) MOD→一樣(5) / 教堂(7) AGENT→帶有(13) / 通常(11) MOD→帶有(13) / 帶有(13) ROOT→帶有(13) / 花園(14) PATIENT→帶有(13)

Edit R 7 14 ，(6) – ⇒ ROOT→院(10) / 教堂(7) AGENT→帶有(13) ⇒ PATIENT→帶有(13) / 帶有(13) ROOT→帶有(13) ⇒ – / 花園(14) PATIENT→帶有(13) ⇒ AGENT→帶有(13) [initial, clean, words] [True, False, True]

### C 

C rows 像 | 富 | 人 | 住宅 一樣 | ， | 教堂 | 和 | 修道 | 院 | 通常 也 | 帶有 | 花園 。

Decoder 像 富 人 住宅 一樣 ， 教堂 和 修道 院 通常 也 帶有 花園 。 

Edges 人(3) AGENT→一樣(5) / 住宅(4) PATIENT→一樣(5) / 一樣(5) CLAUSE→像(1) / 教堂(7) AGENT→帶有(13) / 通常(11) MOD→帶有(13) / 花園(14) PATIENT→帶有(13)

Edit R 7 14 教堂(7) AGENT→帶有(13) ⇒ PATIENT→帶有(13) / 花園(14) PATIENT→帶有(13) ⇒ AGENT→帶有(13) [initial, clean, words] [True, True, True]

### D 

C rows 像 | 富 | 人 | 住宅 | 一樣 | ， | 教堂 | 和 | 修道 | 院 | 通常 | 也 帶有 | 花園 。

Decoder 像 富 人 住宅 一樣 ， 教堂 和 修道 院 通常 也 帶有 花園 。 

Edges 住宅(4) AGENT→富(2) / 一樣(5) MOD→一樣(5) / 教堂(7) AGENT→帶有(13) / 通常(11) MOD→帶有(13) / 帶有(13) ROOT→帶有(13) / 花園(14) PATIENT→帶有(13)

Edit R 7 14 教堂(7) AGENT→帶有(13) ⇒ PATIENT→帶有(13) / 花園(14) PATIENT→帶有(13) ⇒ AGENT→帶有(13) [initial, clean, words] [True, True, True]

## dev-s170 (illustrative) 

 總 面積 8 平方公里 ， 總 人口 128 人 （ 2001 年 ） ， 人口 密度 16 人 / 平方公里 。

Weak reference 面積(2) AGENT→平方公里(4) / 8(3) ATTR→平方公里(4) / 平方公里(4) ROOT→平方公里(4) / 人口(7) AGENT→人(9) / 128(8) ATTR→人(9) / 2001(11) ATTR→年(12) / 密度(16) AGENT→人(18) / 16(17) ATTR→人(18) / 平方公里(20) CLAUSE→人(18)

### A 

C rows 總 | 面積 | 8 | 平方公里 | ， 總 | 人口 | 128 | 人 | （ 2001 | 年 | ） | ， 人口 | 密度 16 | 人 | . 平方公里 | 。

Decoder 總 面積 8 平方公里 ， 總 人口 128 人 （ 2001 年 ） ， 人口 密度 16 人 . 平方公里 。 

Edges 面積(2) AGENT→平方公里(4) / 8(3) ATTR→平方公里(4) / 平方公里(4) ROOT→平方公里(4) / 人口(7) AGENT→人(9) / 128(8) ATTR→人(9) / 2001(11) ATTR→年(12) / 密度(16) AGENT→人(18) / 16(17) ATTR→人(18)

Edit P 3 8 8(3) ATTR→平方公里(4) ⇒ ATTR→人(9) / 128(8) ATTR→人(9) ⇒ ATTR→平方公里(4) [initial, clean, words] [True, True, True]

### B 

C rows 總 | 面積 | 8 | 平方公里 | ， | 總 | 人口 128 | 人 | （ | 2001 | 年 | ） | ， | 人口 | 密度 | 16 人 | . 平方公里 | 。

Decoder 總 面積 8 平方公里 ， 總 人口 128 人 （ 2001 年 ） ， 人口 密度 16 人 . 平方公里 。 

Edges 面積(2) AGENT→平方公里(4) / 8(3) ATTR→平方公里(4) / 平方公里(4) ROOT→平方公里(4) / 人口(7) AGENT→人(9) / 128(8) ATTR→人(9) / 2001(11) ATTR→年(12) / 人口(15) AGENT→人(18) / 密度(16) AGENT→人(18) / 16(17) ATTR→人(18)

Edit P 3 8 8(3) ATTR→平方公里(4) ⇒ ATTR→人(9) / 人口(7) AGENT→人(9) ⇒ AGENT→平方公里(4) / 128(8) ATTR→人(9) ⇒ ATTR→平方公里(4) [initial, clean, words] [True, False, True]

### C 

C rows 總 | 面積 8 | 平方公里 | ， | 總 | 人口 | 128 人 | （ | 2001 年 | ） | ， | 人口 | 密度 16 | 人 | . 平方公里 | 。

Decoder 總 面積 8 平方公里 ， 總 人口 128 人 （ 2001 年 ） ， 人口 密度 16 人 . 平方公里 。 

Edges 面積(2) AGENT→平方公里(4) / 8(3) ATTR→平方公里(4) / 平方公里(4) ROOT→平方公里(4) / 人口(7) AGENT→人(9) / 128(8) ATTR→人(9) / 2001(11) ATTR→年(12) / 密度(16) AGENT→人(18) / 16(17) ATTR→人(18)

Edit P 3 8 8(3) ATTR→平方公里(4) ⇒ ATTR→人(9) / 128(8) ATTR→人(9) ⇒ ATTR→平方公里(4) [initial, clean, words] [True, True, True]

### D 

C rows 總 | 面積 | 8 平方公里 | ， | 總 | 人口 | 128 人 | （ | 2001 年 | ） | ， | 人口 密度 | 16 人 | . | 平方公里 | 。

Decoder 總 面積 8 平方公里 ， 總 人口 128 人 （ 2001 年 ） ， 人口 密度 16 人 . 平方公里 。 

Edges 面積(2) AGENT→平方公里(4) / 8(3) ATTR→平方公里(4) / 平方公里(4) ROOT→平方公里(4) / 人口(7) AGENT→人(9) / 128(8) ATTR→人(9) / 2001(11) ATTR→年(12) / 密度(16) AGENT→人(18) / 16(17) ATTR→人(18)

Edit P 3 8 8(3) ATTR→平方公里(4) ⇒ ATTR→人(9) / 128(8) ATTR→人(9) ⇒ ATTR→平方公里(4) [initial, clean, words] [True, True, True]
