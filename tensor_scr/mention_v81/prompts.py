from net import *
import json
def prompt(r):
    mode,t,p,d,actor=r[:5]
    tags,a,b=np.split(r[5:],3)
    table='\n'.join(f'{i+1} {x} {y} {z}' for i,(x,y,z) in enumerate(zip(tags,a,b)))
    ask=[f'the row with tag {tags[t]}','the first row','the last row'][mode]
    action=['pushes left one cell','tries to push but is blocked','pushes right one cell'][d+1]
    entity=['blue','green'][p-1]
    actor=['Bob','Alice','Eve'][actor-10]
    return f'''Independent snapshots, columns: rowNumber tag blueCell greenCell.
{table}
Use only {ask}. {actor} {action} for the {entity} box. Left is -1, blocked is 0, right is +1. Reply only with a JSON array of three integers [rowNumber, signed displacement, final cell of that box].'''
items={}
for l in [8,32,128,512]:
    for i,r in enumerate(batch(96,l,181000+l,test=True).info[:6]):
        items[f'L{l}_{i}']=prompt(r)
items['Bob']=prompt(batch(1,8,75501,test=True,bob=True).info[0])
json.dump(items,open('prompts.json','w'))
