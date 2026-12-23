from tokenizers import Tokenizer
import json
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
cases=[
('I own a @. What animal do I own?','What pet do I have if I keep a @?','dog','cat'),
('The cup holds @. What drink is in it?','What am I drinking from a cup of @?','milk','water'),
('The meal consists of @. What is served?','We serve only @. What food is served?','bread','rice'),
('They paid in @. What metal did they use?','Which metal served as payment when they used @?','gold','silver'),
('Kim bought a @. What vehicle was purchased?','What vehicle did Kim buy when purchasing a @?','car','truck'),
('The note says @. What word is written?','Which word appears in a note reading @?','yes','no'),
('纸上写了一个“@”字。写的是什么字？','纸上只有“@”。上面的字是哪个？','山','水'),
('他买了一只@。他买了什么动物？','他买的宠物是@。买的是什么？','猫','狗'),
('杯里装的是@。杯里是什么？','他倒了一杯@。杯中装的是什么？','茶','酒'),
('戒指的材质是@。它用什么制成？','他用@做戒指。原料是什么？','金','银'),
('她在学@语。她学的是哪国语言？','她学习的语言为@语。她学的是哪国语言？','英','法'),
('他种了一棵@树。他种的是什么树？','园中唯一的树是@树。种的是哪种树？','松','柳')]
cases=[(*v,*v[2:]) for v in cases]
rows=[]
for i,(a,b,x,y,r,s) in enumerate(cases):
    en=i<6
    opts=[tok.encode((' is ' if en else '是')+v).ids for v in [r,s]]
    print(i,opts)
    assert all(len(v)==2 for v in opts) and opts[0][0]==opts[1][0]!=-1 and opts[0][1]!=opts[1][1]
    for u in (a,b):
        for j,f in enumerate([x,y]):
            p=u.replace('@',f)+(' The answer' if en else '答案')
            rows.append(dict(prefix=p,ids=tok.encode(p).ids,label=j,opts=opts))
json.dump(rows,open('pairs.json','w'),ensure_ascii=False)
