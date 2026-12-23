import torch,json
from transformers import AutoModelForCausalLM, AutoTokenizer
torch.set_num_threads(6)
path='../reason_v5/qwen'
prompts=[
'Bob pushes the blue box right by one cell from cell 3. Which cell is it in now?',
'Bob pushes the blue box left by one cell from cell 3. Which cell is it in now?',
'If every raven is black and Jo is a raven, what color is Jo?',
'If the switch is off, the light is dark. The switch is off. Is the light dark?',
'What is 17 plus 25?',
'Rewrite in the passive voice: The robot pushed the red cube.',
'蓝箱在第3格，Bob 向右推一格。现在蓝箱在哪一格？',
'蓝箱在第3格，Bob 向左推一格。现在蓝箱在哪一格？',
'小林比小周高，小周比小吴高。三个人谁最矮？',
'杯子从桌边掉下来，摔碎了。什么是原因？',
'昨天是周二，明天是周几？',
'用英语翻译这句话：红色方块被机器人推向了右边。']
m=AutoModelForCausalLM.from_pretrained(path,local_files_only=True,torch_dtype=torch.float32,attn_implementation='eager').eval()
tok=AutoTokenizer.from_pretrained(path,local_files_only=True,padding_side='left')
inp=tok([tok.apply_chat_template([dict(role='user',content=p)],tokenize=False,add_generation_prompt=True) for p in prompts],return_tensors='pt',padding=True)
E=m.get_input_embeddings().weight
@torch.inference_mode()
def run(mode):
    ids=inp.input_ids
    mask=inp.attention_mask
    emb=E[ids]
    cache=None;outs=[];scores=[]
    for j in range(16):
        pos=(mask.cumsum(-1)-1).clamp_min(0)[:,-emb.size(1):]
        if mode=='native':kw={'input_ids':ids}
        else:
            # Constant R/P projection is zero. Only C is connected to the pretrained layers.
            crp=torch.nn.functional.pad(emb.unsqueeze(2),(0,32),value=1.)
            kw={'inputs_embeds':crp[:,:,0,:896].contiguous()}
        o=m(**kw,attention_mask=mask,position_ids=pos,past_key_values=cache,use_cache=True,logits_to_keep=1)
        cache=o.past_key_values
        s=o.logits[:,-1].float()
        scores.append(s)
        ids=s.argmax(1,keepdim=True)
        outs.append(ids)
        if mode in ['native','single']:emb=E[ids]
        else:emb=((s/float(mode)).softmax(-1)@E)[:,None]
        mask=torch.nn.functional.pad(mask,(0,1),value=1)
    return torch.cat(outs,1),torch.stack(scores,1)
ref,base=run('native')
result={'prompts':prompts,'native':tok.batch_decode(ref)}
for mode in ['single','0.1','1.0']:
    y,s=run(mode)
    same=(y==ref)
    result[mode]=dict(max_logit_error=(s-base).abs().max().item(),same=int(same.sum()),all=int(same.all(1).sum()),prefix=same.long().cumprod(1).sum(1).tolist(),text=tok.batch_decode(y))
    print(mode,result[mode]['max_logit_error'],int(same.sum()),int(same.all(1).sum()),flush=True)
json.dump(result,open('identity.json','w'),ensure_ascii=False,indent=2)
