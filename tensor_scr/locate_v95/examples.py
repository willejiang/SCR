from inverse import *
import score
tab=vocab()
pred={}
for k in 'CDE':
    # Read predicted head, never use reference head to select output
    import reverse
    reverse.h=z[k]['head'][I,i].argmax(-1)
    x,y,old=get(k)
    new=decode(x,old,tab)
    def words(a):return [tok.decode(t[t>=0].tolist()).strip() for t in a]
    pred[k]=words(old),words(new)
print('# v99 predicted addresses and decoded words')
for n,a in enumerate(rows):
    u,t,s=a['q'];w=a['w']
    print('\n##',a['sid'],'\n\n',(' ' if a['lang']=='en' else '').join(w))
    print('\n- UD',w[u],raw['roles'][a['r'][u]],w[t],'; distractor',w[s])
    print('- A',*[w[[t,s][int(not b)]] for b in native[n]])
    for k in K:
        head=z[k]['head'][n,u].argmax();role=raw['roles'][z[k]['role'][n,u].argmax()]
        line=['-',k,role,'@'+str(head+1),w[head]]
        if k in pred:
            old,new=pred[k]
            line+=['|',old[n*2],'→',old[n*2+1],'|',new[n*2],'→',new[n*2+1]]
        print(*line)
