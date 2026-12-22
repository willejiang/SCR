"""Frozen Bob example. Run from the repository root with the local v80b archive."""
from pathlib import Path
import os
import sys

os.chdir("tensor_scr/concept_v75_80/repair")
sys.path.insert(0, str(Path.cwd()))
from assess import code, data, load, torch
from audit import edit, paired

@torch.inference_mode()
def trace():
    m = load("full", 7701).eval()
    y = data(1, 75501, fixed=(3, 7, 1, 2, 1, 10))
    scene, event = code(y)[:2]
    move = m(event, m.prefix([scene]))[0]
    donor = m(code(paired(y, "P"))[1], m.prefix([scene]))[0]
    for label, blocks in [
        ("motion", [scene,event]),
        ("endpoint", [scene,event,move]),
        ("swap", [scene,event,edit(move,donor,"P")])
    ]:
        z = torch.stack(blocks,1)
        g = m.select(z[...,:48].sum(2)).squeeze(-1).sigmoid()
        w = g * torch.nn.functional.pad((1-g.flip(1)).cumprod(1).flip(1)[:,1:],(0,1),value=1)
        focus = (w[:,:,None,None]*z).sum(1)
        out, _, cache, _, actual = m(blocks[-1],m.prefix(blocks[:-1]))
        k, _, p, valid = cache[0]
        content = torch.nn.functional.pad(focus[...,:48], (0,16))
        qk = (m.q(content.sum(1))[:,None]*k).sum(-1)/32**0.5
        address = 10*(focus[:,:,49:].sum(1)[:,None]*p).sum(-1)
        prob = (qk+address+valid.squeeze(-1).clamp_min(1e-12).log()).softmax(1)
        torch.testing.assert_close(prob,actual)
        print(label,"block weights (%)", [round(float(t)*100,6) for t in w[0]])
        for i in [1,2,5,9]:
            if i<k.shape[1]:
                print("block",i//4,"row",i%4+1,"QK %.4f  address %.4f  weight %.6f%%" %
                      (qk[0,i],address[0,i],100*prob[0,i]))
trace()
