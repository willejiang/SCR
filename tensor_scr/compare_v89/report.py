import json,numpy as np,sys
from pathlib import Path
from tokenizers import Tokenizer
p=Path(sys.argv[1])/'artifacts'
tok=Tokenizer.from_file('../reason_v5/qwen/tokenizer.json')
rows=json.load(open('data.json'))['test']
pairs=json.load(open('pairs.json'))
labels=np.array([r['label'] for r in pairs])
arms={f.stem:dict(np.load(f)) for f in sorted(p.glob('[ABCDE]*.npz'))}
assert len(arms)==10
ref=arms['A8901']['ref'].reshape(192,3,4)
teacher=arms['A8901']['semantic'][:,0].argmax(-1)
for name,a in arms.items():
    assert all(np.isfinite(v).all() for v in a.values())
    assert np.array_equal(a['ref'],ref.reshape(192,12))
    assert np.array_equal(teacher,a['semantic'][:,0].argmax(-1))
    assert a['ids'].shape==ref.shape and a['forced'].shape==(192,2,4)
    assert np.allclose(a['ptr'].sum(-1),1,atol=1e-5)
assert all(len(r['suffix'])==12 for r in rows)
# Flash group bootstrap, vectorized, equal language weights in every replicate.
def weights(items):
    idx=np.unique(items,return_inverse=True)[1]
    g=idx.max()+1
    w=rng.multinomial(g,np.ones(g)/g,size=5000)[:,idx]
    return w/w.sum(1,keepdims=True)
rng=np.random.default_rng(89011)
w=np.concatenate([weights([r['sid'].rsplit('-',1)[0] for r in rows[:96]]),weights([int(r['sid'].split('-s')[-1])//40 for r in rows[96:]])],1)/2
def ci(v):
    d=v.reshape(192,-1).mean(1)
    l,h=np.percentile(w@d,[2.5,97.5])
    return '%.3f [%.3f,%.3f]'%(d.mean(),l,h)
def seq(v):return ' / '.join('%.3f'%x for x in v)
def stat(v):return '%.4f'%v.mean()
def rep(y):
    a,b=np.triu_indices(4,k=1)
    return (y[:,:,a]==y[:,:,b]).mean()
with open('RESULTS.md','w') as f:
    def table(title,header):
        print('\n## '+title+'\n\n'+header+'\n'+'|'.join(['---']*(1+header.count('|'))),file=f)
    def row(*s):print(*s,sep='|',file=f)
    for tag,sl in [('全部',slice(None)),('英语',slice(96)),('中文',slice(96,None))]:
        table(tag+' n='+str(len(ref[sl]))+'。原生两两重复率 '+stat(rep(ref[sl])),'组|第一块各行命中数|首块完整|全部块完整|12位完整|首块第二行KL|各块KL|第5–12位命中率|给真历史第5–12位命中率|两两重复率|反馈余弦|混合后余弦平方')
        for n,a in arms.items():
            y=a['ids'][sl];hit=y==ref[sl];k=a['kl'][sl]
            row(n,' '.join(map(str,hit[:,0].sum(0))),hit[:,0].all(1).sum(),hit.all(2).sum(),hit.all((1,2)).sum(),stat(k[:,0,1]),seq(k.mean((0,2))),stat(hit[:,1:]),stat(a['forced'][sl]==ref[sl,1:]),stat(rep(y)),stat(a['cos'][sl]),stat(a['res'][sl]**2))
    table('与对照的KL差和95%组自助区间，负值较好','组|首块第二行|首块后两行|第5–12位')
    def compare(label,v):
        row(label,ci(v[:,0,1]),ci(v[:,0,2:]),ci(v[:,1:]))
    for seed in ('8901','8902'):
        for hi,lo in ('CB','ED','BA','CA','BD','CE'):
            compare(hi+seed+'−'+lo,arms[hi+seed]['kl']-arms[lo+seed]['kl'])
    table('干预减正常，正值表示干预损伤','组|首块第二行|首块后两行|第5–12位')
    for n,a in arms.items():
        for edit in ('cut','donor','offplan','flip','swap','repeat'):
            if edit in a:compare(n+' '+edit,a[edit+'kl']-a['kl'])
    table('二选一','组|正确/48|原生答对时也答对|同义都对/24|事实都对/24|四题全对/12|改写不变/24')
    for n,y in [('native',teacher)]+[(n,a['semantic'][:,1].argmax(-1)) for n,a in arms.items()]:
        v=(y==labels).reshape(12,2,2)
        row(n,v.sum(),((teacher==labels)&(y==labels)).sum(),v.all(1).sum(),v.all(2).sum(),v.all((1,2)).sum(),(y[::4]==y[2::4]).sum()+(y[1::4]==y[3::4]).sum())
    table('读写接口','组|方法|KL|一致/192')
    for seed in ('8901','8902'):
        for name,z in np.load(p/('reader'+seed+'.npz')).items():
            assert z.shape==(192,2) and np.isfinite(z).all()
            row(seed,name,stat(z[:,0]),int(z[:,1].sum()))
    table('计划干预及二选一','组|12选1检索/192|正常|反事实计划|等义计划|禁用计划|反事实翻转|等义翻转')
    for n,a in arms.items():
        if 'retrieval' in a:
            pred=a['semantic'][:,1:].argmax(-1)
            row(n,(a['retrieval'].argmax(1)==np.arange(192)%12).sum(),*(pred==labels[:,None]).sum(0),(pred[:,0]!=pred[:,1]).sum(),(pred[:,0]!=pred[:,2]).sum())
    table('干预对自由输出影响','组|通路|首块前缀依次命中1/2/3/4|后八位命中|两两重复|首块至少一行改变|首块向供体首选变化/可变位置')
    for n,a in arms.items():
        for k in ('ids','cut','donor','offplan','flip','swap','repeat'):
            if k not in a:continue
            y=a[k];r=a['ids']
            donor=np.roll(r[:,0].reshape(16,12,4),1,axis=1).reshape(192,4)
            valid=(r[:,0]!=donor)
            row(n,k,' '.join(map(str,(y[:,0]==ref[:,0]).cumprod(1).sum(0))),stat(y[:,1:]==ref[:,1:]),stat(rep(y)),(y[:,0]!=r[:,0]).any(1).sum(),str(((y[:,0]==donor)&valid).sum())+'/'+str(valid.sum()) if k=='swap' else '-')
def dec(x):
    return tok.decode(np.array(x).reshape(-1).tolist(),skip_special_tokens=False).replace(' ','␠').replace('\n','↵').replace('|','∣')
with open('EXAMPLES.md','w') as f:
    print('# v89 逐块转译\n\n␠ 表示空格，↵ 表示换行。单个词片可能产生残缺字节，按整段合并为准。每行最后四个编号是四行 P 各自权重最大的块内目标，非语义标签。',file=f)
    for i in [0,96]+[j for j in range(192) if j not in (0,96)]:
        print('\n##',i,rows[i]['sid'],'\n\n输入',rows[i]['prefix'],'\n\n原生',dec(ref[i]),'\n\n原文',dec(rows[i]['suffix']),file=f)
        for name,a in arms.items():
            print('\n###',name,dec(a['ids'][i]),'\n\n块 | 原生 | 行1 | 行2 | 行3 | 行4 | 指向\n---|---|---|---|---|---|---',file=f)
            for j in range(3):
                print(j+1,dec(ref[i,j]),*map(dec,a['ids'][i,j]),' '.join(map(str,a['ptr'][i,j].argmax(-1)+1)),sep='|',file=f)


            for edit in ('offplan','swap','flip','cut'):
                if edit in a:
                    print('\n',edit,' · '.join(dec(v) for v in a[edit][i]),file=f)
