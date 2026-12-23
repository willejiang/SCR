from net import *
torch.set_num_threads(4)
def tests():
    torch.manual_seed(8384)
    m=Adapter()
    x=torch.randn(4,D)
    f=(torch.randn(4,48,D),torch.randn(4,48,D),torch.ones(4,48,dtype=torch.bool))
    gold=torch.tensor([[0,1,3]]*4)
    r,p,g=m(x,f)
    assert p.shape==(4,3,49)
    l=set_loss(p,gold)
    torch.testing.assert_close(l,set_loss(p.flip(1),gold))
    torch.testing.assert_close(l,set_loss(p,gold.flip(1)))
    z=build(x,f,p,g,'trained')
    assert z.shape==(4,3,D)
    (l+z.square().mean()).backward()
    assert all(torch.isfinite(v.grad).all() and v.grad.norm()>0 for v in m.parameters())
    print('adapter pass',sum(v.numel() for v in m.parameters()))
if __name__=='__main__':
    tests()
    if Path('../reason_v5/qwen').exists():
        from transformers import AutoModelForCausalLM
        root='../reason_v5/qwen'
        q=Qwen(root+'/model.safetensors','cpu')
        m=AutoModelForCausalLM.from_pretrained(root,local_files_only=True,torch_dtype=torch.float32).eval()
        rows=json.load(open('data.json'))['train'][:4]
        with torch.no_grad():
            h,f,state=q.start(rows)
            seq=q.e[q.logits(h).argmax(-1)]
            h1,_=q.step(seq[:,None],state)
            h3,_=q.step(seq[:,None].expand(-1,3,-1),state)
            print('repeat',float((q.logits(h1)-q.logits(h3)).abs().max()))
            for i,r in enumerate(rows):
                x=torch.cat([q.e[r['ids']],seq[i:i+1]],0)
                ref=m(inputs_embeds=x[None]).logits[0,-2:]
                pred=q.logits(torch.stack([h[i],h3[i]]))
                print('reference',float((ref-pred).abs().max()))
                assert torch.equal(ref.argmax(-1),pred.argmax(-1)) and (ref-pred).abs().max()<.01
