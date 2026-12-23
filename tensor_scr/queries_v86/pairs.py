import json
from tokenizers import Tokenizer
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
cases=[
('The box is @. What color is the box?','Which color does the @ box have?','red','blue','red','blue'),
('The cat is @ the bed. Is the cat under the bed?','Is the cat underneath the bed if it is @ it?','under','on','yes','no'),
('The room has @ lamps. How many lamps are there?','How many lamps are in a room containing @ lamps?','two','three','two','three'),
('The red lamp is @. Is it on?','Is the red lamp lit if it is switched @?','on','off','yes','no'),
('The cup is @ of the plate. On which side of the plate is the cup?','Which side of the plate holds the cup if it is @ of the plate?','to the left','to the right','left','right'),
('Monday comes @ Friday in the same week. Is that true?','In one week, is Monday @ Friday?','before','after','yes','no'),
('球的颜色是@色。球是什么颜色的？','这个@色的球是什么颜色？','红','蓝','红','蓝'),
('小猫在桌子@面。猫在桌子的哪一边？','桌子@面有一只猫。猫在桌子的哪一边？','上','下','上','下'),
('桌上有@本书。书有几本？','一共@本书放在桌上。桌上有几本书？','两','三','两','三'),
('红灯处于@的状态。灯是亮还是灭？','这盏红灯现在@着。它是亮还是灭？','亮','灭','亮','灭'),
('杯子在盘子的@边。杯子在哪一边？','盘子的@侧是杯子。相对盘子，杯子在哪边？','左','右','左','右'),
('小王比小李@。小王相对小李是高还是矮？','小王的身高比小李@。小王比小李高还是矮？','高','矮','高','矮')]
out=[]
for i,(a,b,x,y,r,s) in enumerate(cases):
    en=i<6
    opts=[tok.encode((' is ' if en else '是')+v).ids for v in [r,s]]
    print(i,opts)
    for j,form in enumerate([a,b]):
        for z,fact in enumerate([x,y]):
            prefix=form.replace('@',fact)+(' The answer' if en else '答案')
            out.append(dict(i=i,j=j,label=z,prefix=prefix,ids=tok.encode(prefix).ids,opts=opts))
json.dump(out,open('pairs.json','w'),ensure_ascii=False,indent=1)
