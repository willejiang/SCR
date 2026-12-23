# v92 actual outputs, seed 9101. Leading spaces hidden. R and P before graph readout. Invalid vocabulary rows flagged.

## First cases and first B successes and failures

|kind|input|A|B|C|D|E|
|---|---|---|---|---|---|---|
|pair|(24,36)|(24,36)|(24,36)|(24,36)|(24,36)|(24,36)|
|pair|(36,24)|(36,24)|(36,24)|(36,24)|(36,24)|(36,24)|
|pair|(44,81)|(44,81)|(44,81)|(44,81)|(44,81)|(44,81)|
|pair|(81,44)|(81,44)|(81,44)|(81,44)|(81,44)|(81,44)|
|new|(91,99)|(91,79)|(91,99)|(91,99)|(91,99)|(91,99)|
|new|(99,91)|(89,91)|(99,91)|(99,91)|(99,91)|(99,91)|
|new|(90,91)|(80,61)|(90,91)|(90,91)|(90,91)|(90,91)|
|new|(91,90)|(81,80)|(91,90)|(91,90)|(91,90)|(91,90)|
|en|many cases of such manipulation|many cases ofi Path_DISABLE|several resett of such christian down|several Fort of such Christians�|several点儿 of such assistant-|many cases of such produced people|
|en|and easy|and easy|and easy|and easy|and easy|and easy|
|en|connections from Liverpool and Manchester|where from Liverpool and missionaries|hollow fromRub andейчас|circuits from_ping andзна|Zero from shook and mathematic|retorna fromOFF and Italy|
|en|De synodis|O preciseodis|O城市的odis|de preciseodis|de synodis|de Livodis|
|zh|設計方案|設計方案|設計方案|設計方案|設計 schemes|設計方案|
|zh|1月25日|1月25日|1月25日|1月25日|1月25日|1月25日|
|zh|巔峰之|冰� 바랍니다之|_SCOPE�府之|_SCOPE�峰之|圃�bere之|巔峰之|
|zh|他們的標誌|他們的区块	propsomat|他們的_start�ណ|他們的区块� Keyboard|他們的_start�руж|他們的標�istik|
|legacy|(12,34)|(12,34)|(12,34)|(12,34)|(12,34)|(12,34)|
|legacy|(34,12)|(34,12)|(34,12)|(34,12)|(34,12)|(34,12)|
|legacy|15|15|15|15|15|15|
|legacy|51|51|51|51|51|51|
|legacy|4 kg|4_ass|4 embarked|4 kg|4Invalid|4нская|
|legacy|40 kg|40 Kylie|40 embarked|40 kg|40_ass|40平方公里|
|legacy|New York|New York|New York|New York|New York|New York|
|legacy|York New|York New|York New|York New|York New|York New|
|legacy|red box|red box|red box|red box|red box|red box|
|legacy|blue box|blue box|blue box|blue box|blue box|blue box|

## B9101 testvoice0act — Daniel quietly helped Bob .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Daniel|Daniel|AGENT|3|
|2|quietly|quietly|MOD|3|
|3|helped|helped|PRED|3|
|4|Bob|Bob|PATIENT|3|
|5|.|.|OTHER|3|

Before  Daniel[AGENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Bob[PATIENT]→helped

swapR  Daniel[PATIENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Bob[AGENT]→helped

## B9101 testvoice0pass — Bob was quietly helped by Daniel .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Bob|Bob|PATIENT|4|
|2|was|was|OTHER|4|
|3|quietly|quietly|MOD|4|
|4|helped|helped|PRED|4|
|5|by|by|OTHER|4|
|6|Daniel|Daniel|AGENT|4|
|7|.|.|OTHER|4|

Before  Bob[PATIENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Daniel[AGENT]→helped

swapR  Bob[AGENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Daniel[PATIENT]→helped

## B9101 testattr0 — Bob placed the green plate beside the silver cup .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Bob|Bob|AGENT|2|
|2|placed|placed|PRED|2|
|3|the|the|OTHER|2|
|4|green|green|ATTR|5|
|5|plate|plate|PATIENT|2|
|6|beside|beside|OTHER|2|
|7|the|the|OTHER|2|
|8|silver|silver|ATTR|9|
|9|cup|cup|MOD|2|
|10|.|.|OTHER|2|

Before  Bob[AGENT]→placed / placed[PRED]→placed / green[ATTR]→plate / plate[PATIENT]→placed / silver[ATTR]→cup / cup[MOD]→placed

swapP  Bob[AGENT]→placed / placed[PRED]→placed / green[ATTR]→cup / plate[PATIENT]→placed / silver[ATTR]→plate / cup[MOD]→placed

## B9101 testcoord0 — Zoe moved the bowl to point ( 16 , 80 ) .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Zoe|Z Deb|AGENT|2|
|2|moved|moved|PRED|2|
|3|the|the|OTHER|2|
|4|bowl|bowl|PATIENT|2|
|5|to|to|OTHER|2|
|6|point|point|GOAL|2|
|7|(|(|OTHER|6|
|8|16|16|X|6|
|9|,|,|OTHER|2|
|10|80|80|Y|6|
|11|)|)|OTHER|2|
|12|.|.|OTHER|2|

Before  Z Deb[AGENT]→moved / moved[PRED]→moved / bowl[PATIENT]→moved / point[GOAL]→moved / 16[X]→point / 80[Y]→point

swapR  Z Deb[AGENT]→moved / moved[PRED]→moved / bowl[PATIENT]→moved / point[GOAL]→moved / 16[Y]→point / 80[X]→point

## C9101 testvoice0act — Daniel quietly helped Bob .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Daniel|Daniel|AGENT|3|
|2|quietly|quietly|MOD|3|
|3|helped|helped|PRED|3|
|4|Bob|Bob|PATIENT|3|
|5|.|.|OTHER|3|

Before  Daniel[AGENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Bob[PATIENT]→helped

swapR  Daniel[PATIENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Bob[AGENT]→helped

## C9101 testvoice0pass — Bob was quietly helped by Daniel .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Bob|Bob|PATIENT|4|
|2|was|was|OTHER|4|
|3|quietly|quietly|MOD|4|
|4|helped|helped|PRED|4|
|5|by|by|OTHER|4|
|6|Daniel|Daniel|AGENT|4|
|7|.|.|OTHER|4|

Before  Bob[PATIENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Daniel[AGENT]→helped

swapR  Bob[AGENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Daniel[PATIENT]→helped

## C9101 testattr0 — Bob placed the green plate beside the silver cup .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Bob|Bob|AGENT|2|
|2|placed|placed|PRED|2|
|3|the|the|OTHER|2|
|4|green|green|ATTR|5|
|5|plate|plate|PATIENT|2|
|6|beside|beside|OTHER|2|
|7|the|the|OTHER|2|
|8|silver|silver|ATTR|9|
|9|cup|cup|MOD|2|
|10|.|.|OTHER|2|

Before  Bob[AGENT]→placed / placed[PRED]→placed / green[ATTR]→plate / plate[PATIENT]→placed / silver[ATTR]→cup / cup[MOD]→placed

swapP  Bob[AGENT]→placed / placed[PRED]→placed / green[ATTR]→cup / plate[PATIENT]→placed / silver[ATTR]→plate / cup[MOD]→placed

## C9101 testcoord0 — Zoe moved the bowl to point ( 16 , 80 ) .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Zoe|Zxia|AGENT|2|
|2|moved|moved|PRED|2|
|3|the|the|OTHER|2|
|4|bowl|bowl|PATIENT|2|
|5|to|to|OTHER|2|
|6|point|point|GOAL|2|
|7|(|(|OTHER|6|
|8|16|16|X|6|
|9|,|,|OTHER|2|
|10|80|80|Y|6|
|11|)|)|OTHER|2|
|12|.|.|OTHER|2|

Before  Zxia[AGENT]→moved / moved[PRED]→moved / bowl[PATIENT]→moved / point[GOAL]→moved / 16[X]→point / 80[Y]→point

swapR  Zxia[AGENT]→moved / moved[PRED]→moved / bowl[PATIENT]→moved / point[GOAL]→moved / 16[Y]→point / 80[X]→point

## E9101 testvoice0act — Daniel quietly helped Bob .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Daniel|Daniel|AGENT|3|
|2|quietly|quietly|MOD|3|
|3|helped|helped|PRED|3|
|4|Bob|Bob|PATIENT|3|
|5|.|.|OTHER|3|

Before  Daniel[AGENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Bob[PATIENT]→helped

swapR  Daniel[PATIENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Bob[AGENT]→helped

## E9101 testvoice0pass — Bob was quietly helped by Daniel .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Bob|Bob|PATIENT|4|
|2|was|was|OTHER|4|
|3|quietly|quietly|MOD|4|
|4|helped|helped|PRED|4|
|5|by|by|OTHER|4|
|6|Daniel|Daniel|AGENT|4|
|7|.|.|OTHER|4|

Before  Bob[PATIENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Daniel[AGENT]→helped

swapR  Bob[AGENT]→helped / quietly[MOD]→helped / helped[PRED]→helped / Daniel[PATIENT]→helped

## E9101 testattr0 — Bob placed the green plate beside the silver cup .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Bob|Bob|AGENT|2|
|2|placed|placed|PRED|2|
|3|the|the|OTHER|2|
|4|green|green|ATTR|5|
|5|plate|plate|PATIENT|2|
|6|beside|beside|OTHER|2|
|7|the|the|OTHER|2|
|8|silver|silver|ATTR|9|
|9|cup|cup|MOD|2|
|10|.|.|OTHER|2|

Before  Bob[AGENT]→placed / placed[PRED]→placed / green[ATTR]→plate / plate[PATIENT]→placed / silver[ATTR]→cup / cup[MOD]→placed

swapP  Bob[AGENT]→placed / placed[PRED]→placed / green[ATTR]→cup / plate[PATIENT]→placed / silver[ATTR]→plate / cup[MOD]→placed

## E9101 testcoord0 — Zoe moved the bowl to point ( 16 , 80 ) .

|row|input|decoded C|R probe|P top row|
|---|---|---|---|---|
|1|Zoe|Hoe|AGENT|2|
|2|moved|moved|PRED|2|
|3|the|the|OTHER|2|
|4|bowl|bowl|PATIENT|2|
|5|to|to|OTHER|2|
|6|point|point|GOAL|2|
|7|(||OTHER|6|
|8|16|16|X|6|
|9|,||OTHER|2|
|10|80|80|Y|6|
|11|)|)|OTHER|2|
|12|.|.|OTHER|2|

Before  Hoe[AGENT]→moved / moved[PRED]→moved / bowl[PATIENT]→moved / point[GOAL]→moved / 16[X]→point / 80[Y]→point

swapR  Hoe[AGENT]→moved / moved[PRED]→moved / bowl[PATIENT]→moved / point[GOAL]→moved / 16[Y]→point / 80[X]→point
