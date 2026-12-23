# D1 seed 9101, selected beginnings and first joint failures. Addresses one based. C columns are decoded words. R columns are probes. OTHER head omitted.

## testvoice0act — Sara politely followed Peter .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Sara|Sara|Sara|SUBJ|AGENT|Z1.3|AGENT|Z1.3|
|Z1.2|politely|politely|politely|ADV|MOD|Z1.3|MOD|Z1.3|
|Z1.3|followed|followed|followed|ROOT|PRED|Z1.3|PRED|Z1.3|
|Z1.4|Peter|Peter|Peter|OBJ|PATIENT|Z1.3|PATIENT|Z1.3|
|Z1.5|.|.|.|OTHER|OTHER|Z1.3|OTHER|-|

**out** Sara[AGENT]→followed / politely[MOD]→followed / followed[PRED]→followed / Peter[PATIENT]→followed

**swapR** Sara[PATIENT]→followed / politely[MOD]→followed / followed[PRED]→followed / Peter[AGENT]→followed

**swapSem** Sara[PATIENT]→followed / politely[MOD]→followed / followed[PRED]→followed / Peter[PATIENT]→followed

## testvoice0pass — Peter was politely followed by Sara .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Peter|Peter|Peter|SUBJ|PATIENT|Z1.4|PATIENT|Z1.4|
|Z1.2|was|was|was|OTHER|OTHER|Z1.4|OTHER|-|
|Z1.3|politely|politely|politely|ADV|MOD|Z1.4|MOD|Z1.4|
|Z1.4|followed|followed|followed|ROOT|PRED|Z1.4|PRED|Z1.4|
|Z1.5|by|by|by|OTHER|OTHER|Z1.4|OTHER|-|
|Z1.6|Sara|Sara thanked Nora|Sara|ADV|AGENT|Z1.4|AGENT|Z1.4|
|Z1.7|.|.|.|OTHER|OTHER|Z1.4|OTHER|-|

**out** Peter[PATIENT]→followed / politely[MOD]→followed / followed[PRED]→followed / Sara[AGENT]→followed

**swapR** Peter[AGENT]→followed / politely[MOD]→followed / followed[PRED]→followed / Sara[PATIENT]→followed

**swapSem** Peter[PATIENT]→followed / politely[MOD]→followed / followed[PRED]→followed / Sara[PATIENT]→followed

## testvoice54act — Lucy quickly visited May .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Lucy|Lucy|Lucy|SUBJ|AGENT|Z1.3|AGENT|Z1.3|
|Z1.2|quickly|quickly|quickly|ADV|MOD|Z1.3|MOD|Z1.3|
|Z1.3|visited|崞縣|visited|ROOT|PRED|Z1.3|PRED|Z1.3|
|Z1.4|May|May|May|OTHER|OTHER|Z1.3|OTHER|-|
|Z1.5|.|.|.|OTHER|OTHER|Z1.3|OTHER|-|

**out** Lucy[AGENT]→visited / quickly[MOD]→visited / visited[PRED]→visited

**swapR** quickly[MOD]→visited / visited[PRED]→visited / May[AGENT]→visited

**swapSem** Lucy[AGENT]→visited / quickly[MOD]→visited / visited[PRED]→visited

## testattr1 — Evan painted the ball white and the bottle golden .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Evan|Evan|Evan|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|painted|painted|painted|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.4|ball|purple ball|ball|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.5|white|yellow|white|COMP|ATTR|Z1.4|ATTR|Z1.4|
|Z1.6|and|and|and|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.7|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.8|bottle|purple bottle|bottle|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.9|golden|yellow lamp|golden|COMP|ATTR|Z1.8|ATTR|Z1.8|
|Z1.10|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** Evan[AGENT]→painted / painted[PRED]→painted / ball[PATIENT]→painted / white[ATTR]→ball / bottle[PATIENT]→painted / golden[ATTR]→bottle

**swapP** Evan[AGENT]→painted / painted[PRED]→painted / ball[PATIENT]→painted / white[ATTR]→bottle / bottle[PATIENT]→painted / golden[ATTR]→ball

## testattr20 — Jack placed the pink car beside the golden bottle .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Jack|Jack|Jack|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|placed|placed|placed|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.4|pink|pink|pink|ATTR|ATTR|Z1.5|ATTR|Z1.5|
|Z1.5|car|yellow car|car|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.6|beside|beside|beside|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.7|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.8|golden|yellow lamp|golden|ATTR|ATTR|Z1.9|ATTR|Z1.9|
|Z1.9|bottle|purple bottle|bottle|ADV|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.10|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** Jack[AGENT]→placed / placed[PRED]→placed / pink[ATTR]→car / car[PATIENT]→placed / golden[ATTR]→bottle / bottle[PATIENT]→placed

**swapP** Jack[AGENT]→placed / placed[PRED]→placed / pink[ATTR]→bottle / car[PATIENT]→placed / golden[ATTR]→car / bottle[PATIENT]→placed

## testcoord0 — Bob moved the cup to point ( 32 , 52 ) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Bob|Bob|Bob|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|moved|moved|moved|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.4|cup|cup|cup|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.5|to|to|to|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.6|point|point|point|ADV|GOAL|Z1.2|GOAL|Z1.2|
|Z1.7|(|(|(|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.8|32|62|32|COMP|X|Z1.6|X|Z1.6|
|Z1.9|,|,|,|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.10|52|1835|52|COMP|Y|Z1.6|Y|Z1.6|
|Z1.11|)|)|)|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.12|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** Bob[AGENT]→moved / moved[PRED]→moved / cup[PATIENT]→moved / point[GOAL]→moved / 32[X]→point / 52[Y]→point

**swapR** Bob[AGENT]→moved / moved[PRED]→moved / cup[PATIENT]→moved / point[GOAL]→moved / 32[Y]→point / 52[X]→point

## testcoord1 — Sara moved the hat to point ( x = 59 , y = 69 ) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|Sara|Sara|Sara|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|moved|moved|moved|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.4|hat|hat|hat|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.5|to|to|to|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.6|point|point|point|ADV|GOAL|Z1.2|GOAL|Z1.2|
|Z1.7|(|(|(|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.8|x|x|x|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.9|=|=|=|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.10|59|1835|59|COMP|X|Z1.6|X|Z1.6|
|Z1.11|,|,|,|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.12|y|y|y|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.13|=|=|=|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.14|69|1835|69|COMP|Y|Z1.6|Y|Z1.6|
|Z1.15|)|)|)|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.16|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** Sara[AGENT]→moved / moved[PRED]→moved / hat[PATIENT]→moved / point[GOAL]→moved / 59[X]→point / 69[Y]→point

**swapR** Sara[AGENT]→moved / moved[PRED]→moved / hat[PATIENT]→moved / point[GOAL]→moved / 59[Y]→point / 69[X]→point

## testcoord2 — May moved the bottle to point ( y = 10 , x = 58 ) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|May|May|May|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|moved|moved|moved|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|the|the|the|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.4|bottle|purple bottle|bottle|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.5|to|to|to|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.6|point|point|point|ADV|GOAL|Z1.2|GOAL|Z1.2|
|Z1.7|(|(|(|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.8|y|y|y|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.9|=|=|=|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.10|10|16|10|COMP|Y|Z1.6|Y|Z1.6|
|Z1.11|,|,|,|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.12|x|x|x|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.13|=|=|=|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.14|58|1835|58|COMP|X|Z1.6|X|Z1.6|
|Z1.15|)|)|)|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.16|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** May[AGENT]→moved / moved[PRED]→moved / bottle[PATIENT]→moved / point[GOAL]→moved / 10[Y]→point / 58[X]→point

**swapR** May[AGENT]→moved / moved[PRED]→moved / bottle[PATIENT]→moved / point[GOAL]→moved / 10[X]→point / 58[Y]→point

## probe0 — They recorded 15 .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|15|16|15|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / 15[PATIENT]→recorded

## probe1 — They recorded 51 .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|51|16|51|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / 51[PATIENT]→recorded

## probe2 — They recorded 41 .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|41|14|41|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / 41[PATIENT]→recorded

## probe3 — They recorded 14 .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|14|14|14|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / 14[PATIENT]→recorded

## probe4 — They recorded 4 kg .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|4 kg|1930|4 kg|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / 4 kg[PATIENT]→recorded

## probe5 — They recorded 40 kg .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|40 kg|350|40 kg|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / 40 kg[PATIENT]→recorded

## probe6 — They recorded (12,34) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|(12,34)|(18,25)|(12,44)|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / (12,44)[PATIENT]→recorded

## probe7 — They recorded (34,12) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|(34,12)|(57,42)|(34,46)|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / (34,46)[PATIENT]→recorded

## probe8 — They recorded New York .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|New York|red hat|New York|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / New York[PATIENT]→recorded

## probe9 — They recorded York New .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|York New|pink hat|York New|OTHER|OTHER|Z1.2|OTHER|-|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded

## probe10 — They recorded red box .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|red box|red box|red box|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / red box[PATIENT]→recorded

## probe11 — They recorded blue box .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|blue box|yellow box|blue box|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / blue box[PATIENT]→recorded

## pair0 — They recorded (21,83) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|(21,83)|(17,42)|(21,81)|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / (21,81)[PATIENT]→recorded

## pair1 — They recorded (83,21) .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|They|They|They|SUBJ|AGENT|Z1.2|AGENT|Z1.2|
|Z1.2|recorded|recorded|recorded|ROOT|PRED|Z1.2|PRED|Z1.2|
|Z1.3|(83,21)|(57,42)|(43,49)|OBJ|PATIENT|Z1.2|PATIENT|Z1.2|
|Z1.4|.|.|.|OTHER|OTHER|Z1.2|OTHER|-|

**out** They[AGENT]→recorded / recorded[PRED]→recorded / (43,49)[PATIENT]→recorded

## GUM_academic_replication-13 — These concerns speak to the very core of science , raising fundamental questions about the validity and reliability of our work .

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|These|They|These|OTHER|OTHER|Z1.3|OTHER|-|
|Z1.2|concerns|崞縣|concerns|SUBJ|AGENT|Z1.3|AGENT|Z1.3|
|Z1.3|speak|崞縣|speak|ROOT|PRED|Z1.3|PRED|Z1.3|
|Z1.4|to|to|to|OTHER|OTHER|Z1.3|OTHER|-|
|Z1.5|the|the|the|OTHER|OTHER|Z1.9|OTHER|-|
|Z1.6|very|red car|very|ATTR|ATTR|Z1.9|ATTR|Z1.7|
|Z1.7|core|有時|Israeli|OTHER|OTHER|Z1.2|CLAUSE|Z1.2|
|Z1.8|of|of|of|OTHER|OTHER|Z1.3|OTHER|-|
|Z1.9|science|Zoe warned Nora|point|OTHER|OTHER|Z1.11|OTHER|-|
|Z1.10|,|,|,|OTHER|OTHER|Z1.11|OTHER|-|
|Z1.11|raising|yellow hat|系列|ROOT|PRED|Z1.11|PRED|Z1.11|
|Z1.12|fundamental|pink hat|feel|ATTR|ATTR|Z1.7|ATTR|Z1.13|
|Z1.13|questions|Sam thanked Nora|questions|OTHER|OTHER|Z1.11|OTHER|-|
|Z1.14|about|by|about|OTHER|OTHER|Z1.16|OTHER|-|
|Z1.15|the|the|the|OTHER|OTHER|Z1.21|OTHER|-|
|Z1.16|validity|島蚺|validity|OTHER|OTHER|Z1.11|OTHER|-|
|Z1.17|and|and|and|OTHER|OTHER|Z1.16|OTHER|-|
|Z1.18|reliability|崞縣|headaches|OTHER|OTHER|Z1.11|OTHER|-|
|Z1.19|of|of|of|OTHER|OTHER|Z1.16|OTHER|-|
|Z1.20|our|這些|our|OTHER|OTHER|Z1.21|OTHER|-|
|Z1.21|work|x|work|OTHER|OTHER|Z1.18|OTHER|-|
|Z1.22|.|.|.|OTHER|OTHER|Z1.14|OTHER|-|

**out** concerns[AGENT]→speak / speak[PRED]→speak / very[ATTR]→Israeli / Israeli[CLAUSE]→concerns / 系列[PRED]→系列 / feel[ATTR]→questions

## train-s1562 — 薛慶 主修 傳播 學 ， 在 科隆 一 家 廣告 代理 公司 擔任 創意 總監 。

|row|input|mean C readout|ordered C readout|syntax|role|P|decoded role|decoded head|
|---|---|---|---|---|---|---|---|---|
|Z1.1|薛慶|薩爾馬提亞|薛慶|SUBJ|AGENT|Z1.13|AGENT|Z1.13|
|Z1.2|主修|是年|主修|ROOT|OTHER|Z1.13|OTHER|-|
|Z1.3|傳播|薩爾馬提亞|傳播|OTHER|OTHER|Z1.4|OTHER|-|
|Z1.4|學|Zoe warned Nora|學|OBJ|PATIENT|Z1.13|PATIENT|Z1.13|
|Z1.5|，|，|，|OTHER|OTHER|Z1.13|OTHER|-|
|Z1.6|在|在|在|COMP|CLAUSE|Z1.13|CLAUSE|Z1.13|
|Z1.7|科隆|薩爾馬提亞|科隆|OTHER|OTHER|Z1.6|OTHER|-|
|Z1.8|一|一|一|ATTR|ATTR|Z1.11|ATTR|Z1.11|
|Z1.9|家|Jay greeted Evan|家|OTHER|OTHER|Z1.15|OTHER|-|
|Z1.10|廣告|崞縣|銷售|OTHER|OTHER|Z1.15|OTHER|-|
|Z1.11|代理|Zoe warned Nora|代理|OTHER|OTHER|Z1.15|OTHER|-|
|Z1.12|公司|羱羊|公司|OBJ|OTHER|Z1.15|OTHER|-|
|Z1.13|擔任|迷你變色龍|擔任|ROOT|PRED|Z1.13|PRED|Z1.13|
|Z1.14|創意|阿比西尼亞豬|創意|OTHER|OTHER|Z1.13|OTHER|-|
|Z1.15|總監|崞縣|總監|COMP|CLAUSE|Z1.13|CLAUSE|Z1.13|
|Z1.16|。|。|。|OTHER|OTHER|Z1.13|OTHER|-|

**out** 薛慶[AGENT]→擔任 / 學[PATIENT]→擔任 / 在[CLAUSE]→擔任 / 一[ATTR]→代理 / 擔任[PRED]→擔任 / 總監[CLAUSE]→擔任
