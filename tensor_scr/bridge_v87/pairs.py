from tokenizers import Tokenizer
import json
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
cases=[
('The museum is @. Can I go in?','May I enter if the museum is @?','open to everyone','closed to everyone','yes','no'),
('The ship sails @. Which way does it go?','What direction is the ship heading if it travels @?','north','south','north','south'),
('Only @ may enter. Who can go in?','Who is allowed in when entry is restricted to @?','men','women','men','women'),
('The cake contains @. What fat was used?','Which fat is in the cake made with @?','oil','butter','oil','butter'),
('The work was done by @. Who did it?','Who did the work that @ completed?','boys','girls','boys','girls'),
('It is @. Is it raining?','Is rain falling if it is @?','raining','not raining','yes','no'),
('水是@的。水温如何？','这杯@水是冷还是热？','冷','热','冷','热'),
('船向@开。航向是哪边？','往@航行的船朝哪个方向？','东','西','东','西'),
('门现在@着。门是开还是关？','这扇@着的门是什么状态？','开','关','开','关'),
('车属于小@。车主姓什么？','小@拥有这辆车。车主的姓是什么？','王','李','王','李'),
('今天是@天。天气如何？','今天的天气为@。是晴还是阴？','晴','阴','晴','阴'),
('小猫在房间@。它在哪里？','房间@有一只猫。它在室内还是室外？','内','外','内','外')]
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
