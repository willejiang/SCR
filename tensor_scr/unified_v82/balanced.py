from prompts import *
m=AutoModelForCausalLM.from_pretrained(path,local_files_only=True,torch_dtype=torch.float32,attn_implementation='eager').eval()
tok=AutoTokenizer.from_pretrained(path,local_files_only=True,padding_side='left')
inp=tok([tok.apply_chat_template([dict(role='user',content=p)],tokenize=False,add_generation_prompt=True) for p in prompts],return_tensors='pt',padding=True)
E=m.get_input_embeddings().weight
@torch.inference_mode()
def run(mode):
    copies=1 if mode in ('ref','suffix','balanced') else 3
    mask=inp.attention_mask
    slots=mask.repeat_interleave(copies,1)
    pos=(mask.cumsum(1)-1).clamp_min(0).repeat_interleave(copies,1)
    emb=E[inp.input_ids].repeat_interleave(copies,1)
    logs=[];cache=None
    for j in range(16):
        tail=pos[:,-emb.size(1):]
        allow=(pos[:,None,:]<=tail[:,:,None]) & slots[:,None,:].bool()
        att=torch.zeros_like(allow,dtype=torch.float32).masked_fill(~allow,torch.finfo(torch.float32).min)
        if mode=='balanced' and j>0:att[:,:,-3*j:]-=__import__('math').log(3.)
        o=m(inputs_embeds=emb,attention_mask=att[:,None],position_ids=tail,past_key_values=cache,use_cache=True,logits_to_keep=copies)
        cache=o.past_key_values
        logits=o.logits.mean(1)
        logs.append(logits)
        copies=1 if mode=='ref' else 3
        if mode=='soft3':
            emb=torch.stack([((logits/t).softmax(1)@E) for t in (.05,.1,.15)],1)
        else:
            emb=E[logits.argmax(1)][:,None].expand(-1,copies,-1)
        slots=torch.nn.functional.pad(slots,(0,copies),value=1)
        pos=torch.cat([pos,(pos[:,-1:]+1).expand(-1,copies)],1)
    return torch.stack(logs,1)
ref=run('ref')
assert tok.batch_decode(ref.argmax(2))==json.load(open('identity.json'))['native']
result={}
for k in ['balanced']:
    v=run(k)
    ok=v.argmax(2)==ref.argmax(2)
    print(k,int(ok.sum()),int(ok.all(1).sum()),float((v-ref).abs().max()),flush=True)
    result[k]=dict(same=int(ok.sum()),all=int(ok.all(1).sum()),maxerr=float((v-ref).abs().max()),text=tok.batch_decode(v.argmax(2)))
json.dump(result,open('balanced.json','w'),ensure_ascii=False,indent=2)

