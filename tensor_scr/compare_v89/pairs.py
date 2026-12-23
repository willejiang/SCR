from tokenizers import Tokenizer
import json
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
cases=[
('We bought a @. What did we buy?','What was purchased when we bought a @?','book','phone'),
('There is a @ nearby. What is nearby?','What is close if a @ is near?','park','school'),
('I packed a @. What was packed?','Which item went into my bag if I packed a @?','pen','key'),
('The gift is a @. What is the gift?','What did I receive if someone gave me a @?','ball','watch'),
('The sign says @. What word is on it?','What word appears on a sign marked @?','stop','go'),
('The object is made of @. What material is used?','Which material forms an object made of @?','wood','glass'),
('他正在写“@”字。他写的是什么字？','他写下的字是“@”。是什么字？','火','土'),
('小明正在吃@。他吃的是什么？','小明吃的食物是@。他在吃什么？','鱼','肉'),
('车上装的货物是@。运输的是什么？','货车运送@。车里装的是什么？','煤','油'),
('她画了@。她画的是什么？','她画中的乐器是@。她画了什么？','琴','鼓'),
('盒里有一支@。盒里是什么？','他往盒子里放了一支@。放的是什么？','笔','烟'),
('墙上画了@。画的是什么？','墙上有一幅画，画的是@。画里有什么？','花','鸟')]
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
