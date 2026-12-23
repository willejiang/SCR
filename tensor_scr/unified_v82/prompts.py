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
