# SCR 工作约定

先读 RESEARCH_CONTEXT.md、ARCHITECTURE.md、EXPERIMENT_LOG.md 和 PROGRESS.md。旧论文、scripts、data、models、results 作为历史基线保留。新代码在 tensor_scr，实验用独立输出目录，禁止覆盖历史权重。验证 SHA256SUMS 后再分析。

- 由 Codex 负责假设、架构、划分、预算和结果复核。优先使用 deepseek-flash（无日期后缀）委派限定文件的预处理、实现、测试和审阅。Harness headless 如报缺少凭据，可通过本机已有凭据在内存中向官方 API 认证，先核对模型列表。仅传必要项目片段。只允许官方认证使用密钥，禁止展示配置全文、记录密钥或把它放入模型消息、脚本和日志。未确认版本或鉴权失败要记录。
- 本地仅静态检查、单测、离线评估。正式训练经 WSL 的 Google Colab CLI。先查 usage、sessions，使用独立会话。小模型优先 T4，先 smoke 检查梯度、形状和小批过拟合。定期保存权重、优化器和 RNG。断线先查远端文件，避免重跑。下载日志和权重，停止本次实例，核对余额和活跃数。
- 严禁解码回灌或把真实中间结果送进自由滚动。分别报告教师强制、自由滚动、反事实干预。记录随机种子、分母、覆盖率、失败和成本。锁定测试集，改变模型或挑选超参数时另建验证集。区分训练开销、串行深度、每步计算、语言输出和总延迟。

## 自主推理复现

v5 主试验见 tensor_scr/reason_v5/PLAN.md。scr530 与 scr531 留作原始记录，不复用同名目录。运行新试验前核对输入哈希，隔离补充诊断，保留对照的错误和截断。不要将派生选择题称作官方证明成绩。计时重算整题，不得用训练时的预缓存。

v24 后的历史输出位置见 ARCHIVE.csv。19 个旧目录经 Windows 目录联接指向 D:\SCR-archive\structured-concept-report-v24。需挂载 D 盘并有目标路径读取权限，沙箱可能拦截联接。不可递归清空联接路径、重复迁移或在旧目录写入。先校验对应 SHA256SUMS。

v25 归档在 tensor_scr/crp_v25/scr2501。先核对 SHA256SUMS、REMOTE.sha256 和上层 ANALYSIS.sha256。该轮测试集从 v24 未选的 UD dev 池抽取，勿用于调参。区分训练期无类型依存边监督、测试候选名词排序和真正由指针引起的输出改变。

v26 复现先看 tensor_scr/bridge_v26/README.md。scr2601 首段和 scr2602 合并结果均保留，核对 SHA256SUMS、REMOTE.sha256 及 ANALYSIS.sha256。PUD 已评测，避免调参复用。比较要分开已知长度并行读出与完整语言模型自由生成，并保留原生输入和零输入对照。

v27 的题目由 UD 派生，任务编号和组合路径是人工给定的。报告时区分预训练上下文收益、反事实增广和对比损失；报告等长旧 P 搬运、固定实体位置改语态、全场景正确率。不要把可读性当成自主推理。scr2701 为历史输出，核对输入、远端和 ANALYSIS.sha256 后再分析。

v28 训练充分性诊断在 tensor_scr/diagnose_v28。scr2801 与补充 scr2802 分别保存原始输出，不覆盖。先核对 INPUTS.sha256、SUPPLEMENT_INPUTS.sha256、各远端和本地摘要及 ANALYSIS.sha256。P 是对称复制扩宽，必须同时参考破除对称的 P2。自然新测试与语态测试已经用于最终评估，勿再调参复用。层数效应仅指冻结 Qwen 上新增 SCR 头，不证明骨干能力上限；固定任务路径不称自主推理。语态模板和真实 UD 成绩分开，报告两种子与全四句一致性。


v28 的 D2 为查看门控权重后新增的机制诊断，scr2803 只评训练/开发集，不含新测试分数。不能与主试验合并宣称确认性检验。原因与预锁定设置见 AMENDMENT_DEPTH.md；核验 DEPTH_INPUTS.sha256 和 scr2803 摘要。


v29 在 tensor_scr/complex_v29，先核对 RAW.sha256、DATA.sha256、INPUTS.sha256、远端和分析摘要。scr2901为发现重复答案覆盖后停止的准备记录，正式训练为scr2902。FewFC同触发词同角色多答案须合并，QA-SRL多跨度不得当作备选答案。问题与给定谓词是输入，完整答案跨度只供监督。自动句法深度只分层，不当人工真值。英文按官方文档划分，中文近重复簇不能冒称严格文章隔离。S只训练短句，不能把它在长训练参考样本上的错误叫欠拟合。B位置插值改变旧函数，不能用其表现单独断言预训练语义丢失。


v29指标审计见 tensor_scr/complex_v29/metric_audit/README.md。原EM为标注词片位置完全一致，不是语义正确率；全场景EM、多跨度漏答亦不可直接称理解失败或不同实体漏答。保留原分数，不把全部跨度简单变成any-gold；同实体等价提及需明确标注。展示不得跨未选非空白字符合并。复核新页面先核验metric_audit/SHA256SUMS；后续语义评估用新文档、固定规则和盲审，不在已见测试上挑选放宽条件。


v30独立语义评估在tensor_scr/semantic_v30。先核对LABELS_LOCK.sha256、INPUTS.sha256、主/一致性检查远端摘要及SHA256SUMS。无训练；语义标签和新测试不得用于调参。D语义复核为AI辅助、非专家金标；B/S/C自动匹配不能与D复核分数直接比较。partial包括合理核心但混杂其他角色，不可一律叫语义错误。最终余额复查受自动审批额度错误阻止，停止记录活跃0，实际延迟费用未确定。

v31集合监督在tensor_scr/set_v31。先核对PRETRAIN_LOCK.sha256、INPUTS.sha256、scr3101/REMOTE.sha256、SHA256SUMS及ANALYSIS.sha256。A旧跨度/B集合/C加问法一致性/D加角色对比，共两种子固定16轮；同容量、数据和初始化，Qwen冻结。组内允许完整提及组合，组间AND，合法mask去重后计算联合概率，不将重叠变体视为独立事件。实际批量损失与梯度单测通过。测试已使用，不再调参；中文测试无异表面变体，不称中文别名泛化。英文源标签有headword局限，近重复cluster bootstrap不是doc bootstrap。保守匹配不等于语义正确率；48固定输出的盲审仅质性审计。A未含旧JEPA并集均值辅助，不是完整v29配方复刻。scr3101已停止，余额565.71、活跃0，观察费用0.19CU。



## v32 连续跨度自然问答
见tensor_scr/span_v32。先验证DATA_LOCK、PRETRAIN_LOCK、INPUTS、scr3201/REMOTE.sha256及SHA256SUMS、ANALYSIS.sha256；根文档当前版本见ROOT_DOCS.sha256。四臂为token/span × 原始/修订有效单跨度集合，各两种子固定16轮，Qwen冻结，SCR可训练；没有事件锚点，uniform读取，不能与v31直接跨轮归因。start/end共享旧tokenlogit+130参数残差，不能叫完全独立头或有效训练参数完全匹配。8组严格smoke全部160步2/2后重置正式训练。测试已用，不再调参；英23/中60主题和中文2限定富集分开，英文critical分母0不可评估。char offset共享时必须全部byte token选中才展示字符，否则用�；自动fragmented仅不连续，不能代替语义残片判定。v32实际结果弱，保留失败；边界头多数单token退化及位置趋势仅事后机制线索。scr3201已停止，余额565.66、活跃0，观察费用0.05CU。


v32事后训练参考见train_reference/README.md；核验TRAIN_REFERENCE_V2_INPUTS及其SHA256SUMS。可复用已核验同revision的reason_v5/qwen本地缓存进行CPU离线评估，优先于新申请GPU。CPU float32/GPU float16开发mask一致29/32，不能精确比较小百分点；这是事后诊断，不替代主测试。有限合法跨度不是完整语义等价类，text正确和mask位置一致需分开。


## v33 读取接口对照完成
路径tensor_scr/read_v33；先核验DATA_LOCK293、INPUTS11、PRETRAIN_LOCK89、scr3301/REMOTE160及SHA256SUMS162、ANALYSIS与ROOT_DOCS。三组×两种子固定32轮，6组8题smoke均160步8/8后重置，全train与GPU dev/test同口径评估。A冻结Qwen特征+独立头，B旧SCR共享头，C仅P16+独立头；A/C共同全文masked mean，B/C有效长度插值位置，不能说容量/信息可见性完全相同。全train100%但新test极低，支持泛化问题而非只欠拟合。盲审46位置输出覆盖48，16例分析保留合理边界，不回改主分数。source_uncertainty敏感性仅训练前标记。36/36本地重新编码预测复现是抽样配对审计，不称整cache逐字节一致。scr3301已停，565.51CU活跃0，观察0.15CU。末尾CR空行仅造成已释放后的包装退出1，远端训练退出0，不重跑。root_before原版快照禁止覆盖。

## v34 联合问答

v34 见 tensor_scr/joint_v34。先核验 PRETRAIN_LOCK、scr3401/REMOTE.sha256、SHA256SUMS 及 ANALYSIS。16题48条盲审先锁再解盲。不复用测试调参。主预列匹配与质性判断分别报告；原生与抽取差距有多项共同变化。

## v35 前历史文件归档

`ARCHIVE_BEFORE_V35.csv` 记录 3,033 个迁移文件的原路径、D 盘路径、SHA256 与字节数。旧文档中的相对链接可能指向已移走的原路径，按清单查 `D:\SCR-archive\structured-concept-report-before-v35` 下的对应文件。此前 v24 归档联接仍指向原归档。保留本地 `tensor_scr/reason_v5/qwen` 的共享 Qwen 缓存和项目根文档。新实验只从 Qwen 继承权重。

## v36 离线状态诊断

v36 见 tensor_scr/diag_v36。仅用 v35 冻结检查点和同版 Qwen 做离线 CPU 诊断。正确解码供体只进入单步干预。原路径自由滚动继续用预测 Z。展示只保留语义转译，勿写原始浮点张量。

## v37 初态坐标监督

v37 见 tensor_scr/init_v37。冻结同版 Qwen，只比较无/有Z0坐标监督。先核验输入、远端及本地结果摘要。离线探针24点支持含6开发点，与18点纯训练敏感性分开。新组合三步结果同时含初态组合外推。展示只用Decoder转译，不展示浮点张量。

## v38 实体查询与选择性更新

v38 见 tensor_scr/bind_v38。锁定四组 pooled/Query × dense/选择C行，两种子。先校验输入及 scr3801 远端、本地摘要。人可读案例只展示 Decoder 语义字段。不动实体位置保持需区分相对上步及绝对正确。交换顺序必须同题配对、分等坐标与不同坐标分析。

## v39 实体身份绑定

v39 见 tensor_scr/identity_v39。先核验 scr3901失败归档、scr3902 正式输入及结果摘要。160步门槛仅C3501失败后结束，无正式或测试；只在同8训练小批将全部组门槛步数调至480，保留原版输入和失败。报告未见坐标对主分数只在两坐标不同条件下成对计数。

## v40 原文证据指针

v40 见 tensor_scr/evidence_v40。先核验 PRETRAIN_LOCK、scr4001 远端与本地摘要、ANALYSIS。证据指针按准确字符位置评分；相同数字的错误出现位置仍是指针错误。正确跨度替换属于诊断，禁止计入自由滚动。人读材料不显示原始浮点张量。

## v41 文本编码器对照

v41 见 tensor_scr/encoder_v41。先校验输入、scr4101远端和本地结果、ANALYSIS。小型encoder仅指上下文网络随机初始化，共用词片表、tokenizer和后端。训练预算是相同更新次数；分别报告缓存、训练及程序耗时。测试词片库存参与紧凑ID分配但没有标签或训练更新。

## v42 阶段间观察插入

v42 见 tensor_scr/observe_v42。固定受控符号入口，观测插在已完成阶段之间。反事实成对组和首错字段分开记录。主无影响事件载荷与真状态相关；CPU敏感性另用空载荷和独立无关值，不回写主分数。严禁据此称验证真实流式token中断。

## v43 半记录观察插入

v43 启用 [研究 goal](RESEARCH_GOAL.md)，最多10轮。见 tensor_scr/interrupt_v43。保留token已发前缀与隐藏状态并允许完整修订；比较当前提交和历史累计，不要把前序状态记作丢失。3/7只是本轮固定截点，结果不能解释为等计算或真实异步时钟。

## v44 依赖失效与重算

v44 见 tensor_scr/dependency_v44。先核验 PRETRAIN_LOCK、scr4401远端本地、ANALYSIS。已知任务图只定义依赖和失效范围，不向自由滚动注入真值。事后从预测比较计算AND单独标为诊断；三臂调用深度、头与归纳偏置不同。

## v45 连续两次观察

v45 见 tensor_scr/reobserve_v45。核验输入、scr4501远端本地产物及ANALYSIS。观察二比较固定观察一与已预测前缀。专用撤销生成规则未训练，但有偶然撤销训练样本；按真实作用与事件签名核对。图组共享依赖先验，已知先验不等同等调用成本。

## v46 可变截点与恢复预算

v46 见 tensor_scr/budget_v46。scr4601/4602 均卡在种子4601 token 的cut1，小批自由推断5/8，未正式训练、未开本轮测试。历史模型异截点为只读分布外诊断，不能改称正式v46结果。公开图过滤是发布模拟，不省已经执行的模型计算。

## v47 自回馈与字段身份

v47 见 tensor_scr/self_repair_v47。先核验首次失败和修正后的输入与正式摘要。阶段标签不足以区分比较头的字段身份。训练自回馈和字段修正共同改变，不单独归因。图过滤只模拟发布，没有减少模型计算。


## v48

v48 在 `tensor_scr/delta_v48`。先核验 PRETRAIN_LOCK、INPUTS、远端与本地 SHA256SUMS、ANALYSIS。保留预测前缀和账本，局部 Token 必须在调用生成头之前跳过未选字段。训练截点 1、3、6，留出 2、5。只在此前正确的字段上算保留率，同时报告绝对正确率。公开图指示写址，关键事件到来后相关旧值立即失效。一次块提交和一次字段写入的计算量不同。


## v49

v49 先校验 tensor_scr/castellan_v49/ARTIFACTS.sha256 和 PREFLIGHT 内的轨迹来源哈希。历史快照只用于开发，不把 act_ok 当新动作金标，不把 wall_s 当观测到达时刻。


## v50

v50 见 tensor_scr/logic_v50/PROTOCOL.md。使用 LOCK.json 与两次独立输入/远端摘要校验。保持原试验 scr5001 和有限续训 scr5002 隔离。评分器仅接收已生成的证明。小批结果不得称为留出推理成绩；未知结论和已证明结论分开。


## v52

v52 见 tensor_scr/crp_v52/PROTOCOL.md。比对前分别核验基线和 normalized 的锁定文件与远端清单。评分 Decoder 不进回灌，只有小批达到 8/8 才可运行正式留出。小批原生诊断与训练拟合不得当作留出成绩。


## v53

v53 先核验 tensor_scr/cot_v53/INPUTS.sha256、scr5302/REMOTE.sha256 及 ANALYSIS.sha256。原生 Thinking 与事后 CRP 转译分开保存。词语标记只提供复核线索，不充当语义正确标签。


## v54

v54 核验 tensor_scr/slots_v54 的 INPUTS、REMOTE 和 ANALYSIS。V53_LOCK 和 V53_TRACES 必须与 cot_v53 源哈希一致。候选库近邻是受约束转译，最强读边、读入变化与正确语义改绑分别报告。


## v55

v55 在 tensor_scr/parts_v55，核验 INPUTS.sha256 与远端摘要后分析。v54 同题产物是历史对照，不比较不同语义粒度下的整块百分比。v55 干预只移植模型在另一道锁定原题中预测出来的值行 C；保留原题、缓存、R、P 和其它 C，禁止人工填充后继块。单槽读出缺失按门槛未满足报告。


## v56

v56 在 tensor_scr/codec_v56。使用同一冻结 Qwen3-8B，仅做文本 Autoencoder。语料、人工标注和模型代码分开锁定。首轮验证因词片前导空白与人工字符边界不一致误判，修复只规范化首尾空白，保留旧结果和输入包；修正后从同一检查点续跑。参考 C/R/P 只用于训练和分段诊断，预测分支不接触参考块。分别报告参考图、参考 C 加预测 R/P、整图预测三臂。

## v68–69 受控记忆

第二版计划见 SCR_PLAN_V2.md。v68 在 tensor_scr/state_v68，v69 在 tensor_scr/stability_v69。先核验 INPUTS.sha256、对应 scr6801 或 scr6901 下 REMOTE.sha256、ANALYSIS.sha256。v67 的缺失自主块不能由给锚结果代替。v68 的多行组接收已分行受控事实，Token 组为带离散前缀的 GRU，严禁称作 Qwen 对比。v69 所有原样、局部推理和全局推理比较使用相同普通训练检查点，局部重训要另列。分开报告末步、全程、动作、未见编号、真实单次时延和长流批量结果。参考写址仅用于诊断。勿重用留出数据调参。

## v70

tensor_scr/consistency_v70。先校验 INPUTS.sha256、scr7001/REMOTE.sha256、ANALYSIS.sha256。连续重称主结果为 test_dense，不是 novel_dense。训练目标使用标注当前重量和原始行序对齐，禁止在自由循环中使用 reference。运行核验见 REVIEW_NOTES.md。v68–70 三次 T4 已停止。主数据已用，不调参复用。额外检查见 EXTRA、CHECK_SCOPE、EDIT_PROTOCOL、WRITE_TEST、FACTOR_PROTOCOL 和 TRANSFER。不能用冻结干预结果宣称独立自然语言概念已学成。旧计划与本轮授权均不自动续跑。

v70 的冻结补充还包括 CHECK_SCOPE、WRITE_TEST 和 FACTOR_PROTOCOL 对应的独立枚举、投影探针和单因素编辑。REPLAY.html 与 EDITOR.html 使用已保存预测和冻结检查点生成，验证分别运行 node check_replay.js、node check_editor.js。DeepSeek 审阅文本是未采纳前的初审意见，结论以原始结果和 REVIEW_NOTES.md 的核验为准。

## v71–74 双箱持续写入与换绑

v71–74 在 tensor_scr/streams_v71_74。先核验 INPUTS、EVAL_LOCK、FIX、各次运行的 REMOTE.sha256、ANALYSIS。scr7402/7403 小批评分轴有误，绝不复用旧 eval_window.py，正式窗口用 fixed/scr7404 和 eval_fixed.py。仅在副本重算。外部调换 P、强制冻结等均属诊断。编号池与 v70 共享，测试已用。


## v75–80 独立概念生成

v75–80 在 tensor_scr/concept_v75_80。先核验 ANALYSIS.sha256、各阶段 INPUTS 及会话 REMOTE。v80 首版 last 与修正版 repair 均保留。复算只在副本中执行。转译引用来源与历史注意力分报，不能将同实体码称为唯一历史提及指针。


## v81
见 tensor_scr/mention_v81/README.md，核验主目录和 aux 的 INPUTS、scr8101 / scr8102 的 SHA256SUMS 和 REMOTE，以及 PROMPTS、EVAL、ANALYSIS。A 为重训机制对照，B+ 为事后诊断。不要将最高权重地址称为持久 P，勿把 512 条输入称为 512 步自由生成。主评测和补充题已使用，新训练另锁测试。


## v82
先核验 tensor_scr/unified_v82/README.md 中各清单和 v81 来源。新测试已用。B 即 B+。Qwen 等价诊断仅复核短前缀，不作语义能力评分。flash 文件与 review.txt 是未经采纳的草稿，审阅修订见 LANGUAGE.md。


## v83–84
见 tensor_scr/language_v83_84。先核验 INPUTS、scr8401 下 SHA256SUMS 和 REMOTE、EVAL、ANALYSIS。保留三份 Flash 草稿作审阅记录，不当成结论。真实前缀、词边界先验、UD 监督、自由续写和给真实前缀的 NLL 分开。P 最高候选并非完整向量转译。该留出已用。


## v85
见 tensor_scr/future_v85。先核验 INPUTS、scr8501/SHA256SUMS 与 REMOTE、EVAL、RECEIVER、ANALYSIS。已用留出不得调参。first 对照重复完整隐藏状态。分开报告主试验自由滚动、真实前缀条件评测和强制正确内容的 CPU 诊断。


## v86
见 tensor_scr/queries_v86。核验 INPUTS、PAIRS、EVAL、scr8601 下 REMOTE 与 SHA256SUMS、ANALYSIS。原 go.py 诊断 forced 轴错误，不读该字段。用 forced_cpu.py 及 report_fix.py，几何干预用 geometry_fix.py。复算在副本执行。主结果为学生连续回灌，给正确历史、给首词及语义二选一分开列。测试已使用，勿调参复用。


## v87
见 tensor_scr/bridge_v87。核验 INPUTS、EVAL、SUPPLEMENT、scr8701 下 REMOTE 与 SHA256SUMS、ANALYSIS。只在副本复算。测试已使用。三块自由反馈与正确历史、教师消息替换、第二/四行二选一分开。中层干预只操作额外桥接。所有组完整块一致为零。勿用平均 KL 或强制二选一代替自由输出。


## v88
tensor_scr/planner_v88。先核验 INPUTS、EVAL、EXTRA、PROBE、RANK、scr8801 下 REMOTE 与 SHA256SUMS、ANALYSIS。测试已使用。接口训练的正确首词和正确历史只可诊断。单列原生候选、计划检索、完整模型排序与自由生成。更换事实计划与整体关闭计划分开判断。复算仅用副本。


## v89
tensor_scr/compare_v89。校验 INPUTS、EVAL、scr8901 下 SHA256SUMS、REMOTE 和 ANALYSIS。只在副本复算。A 为 v88 单向量重训，B/D 独立草稿，C/E 直接更新。offplan 禁用额外调节，C/E 没有独立 Planner。variation 为事后诊断。盲评按 judge_fix.py 读数组。新训练另选留出。


## v90 角色弱监督

进入 tensor_scr/roles_v90 先校验 INPUTS、SOURCES、scr9001 下 SHA256SUMS 和 REMOTE、ANALYSIS。复算用副本。已用测试勿调参。区分辅助标签、结构边、含字面词的还原、指定行编辑和事后 C 词典诊断。Flash 长句仅标三个目标。


## v91 保序 Content

tensor_scr/content_v91 先核验 INPUTS、SOURCES、scr9101 下 SHA256SUMS 和 REMOTE、ANALYSIS。测试已用。区分两轴分行、整对一行、去重、6400 枚举和同编码器查表。仅在副本复算。标签 0/1 分别为不加/加批内对比。勿将词典恢复称为自然语言生成。


## v92 全词表读取

tensor_scr/decode_v92 先核验 INPUTS、SOURCES、ANALYSIS，正式运行 repair/scr9202 内核验 SHA256SUMS 和 REMOTE。scr9201 仅存输入与失败日志。留出已使用，勿调参。严格 ID、去边缘空格、关系和联合编辑分开。禁止将正确前缀诊断当实际生成。


## v93 内容粒度

tensor_scr/grain_v93 先核验 INPUTS、SOURCES、scr9301 的 SHA256SUMS 和 REMOTE、ANALYSIS。测试已用。分开计真实弱标注边、联合词汇、同题初始正确子集和全部编辑机会。固定 Key 是事后代数重组。仅在副本复算。


## v94 成员级编辑与独立地址

tensor_scr/key_v94 先核验 INPUTS、SOURCES、ANALYSIS、scr9401 与 scr9402 内的 SHA256SUMS 和 REMOTE。正式为 scr9402。区分条件成功、全部编辑、两端词汇和整图。D 的限定交换由结构保证，勿表述为自主编辑。测试已用。v94 D1 指加编辑损失，与冻结 v91 D1 区分。


## v95–99 读取与词汇诊断

见 tensor_scr/locate_v95。先核验 SOURCES、INPUTS、scr9501 下 SHA256SUMS 与 REMOTE、ANALYSIS。五份留出均已使用。97_initial 分母错误，读97.txt。实际预测位置见EXAMPLES.md，勿把参考位置的词当成模型预测地址。新读法使用全词表，非自由生成。


## v100 冻结层读取

见 tensor_scr/layers_v100，核验 INPUTS、SOURCES、scr10002 下 SHA256SUMS 与 REMOTE、ANALYSIS。A 仍有预训练嵌入和双向网络。S 是 E 的分路变体。按句抽样，两个种子不当独立题。不可复用已测留出调参。
