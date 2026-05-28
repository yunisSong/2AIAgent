# Session: Agent 开发工程师技能树

## Learner Profile
- Topic: Agent 开发工程师技能树 / Learning Plan
- Language: zh
- Started: 2026-05-15

## 来源文档
分析 agent/jobs.md 中的多个职位描述，提取通用技能要求。

## Concept Map

| # | Concept | Prerequisites | Status | Score | Last Reviewed | Review Interval |
|---|---------|---------------|--------|-------|---------------|-----------------|
| 1 | Python 工程能力 | - | not-started | - | - | - |
| 2 | LLM 基础原理 | - | not-started | - | - | - |
| 3 | Prompt Engineering | 2 | not-started | - | - | - |
| 4 | Function Calling / Tool Use | 2, 3 | not-started | - | - | - |
| 5 | Agent 框架（LangChain/LangGraph/AutoGen） | 1, 4 | not-started | - | - | - |
| 6 | RAG 系统（检索增强生成） | 2 | not-started | - | - | - |
| 7 | 向量数据库 | 6 | not-started | - | - | - |
| 8 | 工作流编排 / 多 Agent 协作 | 5 | not-started | - | - | - |
| 9 | LLM 微调（SFT/LoRA/QLoRA） | 2 | not-started | - | - | - |
| 10 | 模型部署与推理优化（vLLM/SGLang） | 9 | not-started | - | - | - |
| 11 | MCP/A2A 协议 | 5 | not-started | - | - | - |
| 12 | 多模态大模型基础 | 2 | not-started | - | - | - |
| 13 | Docker/K8s 部署 | 1 | not-started | - | - | - |
| 14 | 项目实战：智能体应用开发 | 5, 6, 7, 8 | not-started | - | - | - |

## 学习阶段划分

### 第一阶段：Python 工程基础（Week 1-2）
- Python 高级特性（装饰器、生成器、异步编程）
- FastAPI/Flask Web 开发
- 数据库操作（SQL + NoSQL）
- Docker 容器化基础

### 第二阶段：LLM 基础与 Prompt（Week 3-4）
- Transformer 架构原理
- Attention 机制
- GPT/LLaMA 等模型原理
- Prompt Engineering技法
- Function Calling 机制

### 第三阶段：Agent 核心框架（Week 5-7）
- LangChain 核心组件
- LangGraph 状态机开发
- AutoGen 多智能体
- CrewAI 框架
- Claude Agent SDK

### 第四阶段：RAG 与向量数据库（Week 8-9）
- RAG 全流程架构
- 文档解析与切分
- Embedding 模型
- 向量数据库（Milvus/Qdrant/Chroma）
- 召回优化与 Rerank

### 第五阶段：工作流编排（Week 10-11）
- 多 Agent 协作机制
- 工作流设计模式
- MCP 协议
- A2A 协议

### 第六阶段：模型微调与部署（Week 12-14）
- SFT 微调原理
- LoRA/QLoRA 技术
- vLLM 推理优化
- SGLang 部署

### 第七阶段：实战与深入（Week 15-16）
- 智能体项目实战
- 多模态能力
- 云原生部署
- 面试准备

## 技能来源映射

| 技能 | 来源职位 |
|------|---------|
| Python/工程能力 | 全部 |
| LangChain/LangGraph/AutoGen | 职位1/2/3/4 |
| Prompt Engineering | 职位1/2/3 |
| RAG/向量数据库 | 职位2/3/4 |
| LLM微调 | 职位1/3/5 |
| 模型部署 | 职位3/5 |
| 多Agent协作 | 职位4 |
| Docker/K8s | 加分项 |

## 学习目标

### 核心目标
1. 能够独立设计和开发智能体应用
2. 熟练使用主流 Agent 框架
3. 掌握 RAG 系统设计与优化
4. 具备 LLM 微调和部署能力

### 知识点清单

#### Python 工程
- 装饰器、上下文管理器、生成器
- 异步编程（asyncio）
- FastAPI/Flask API开发
- SQL/Redis/MongoDB
- Git CI/CD

#### LLM 基础
- Transformer架构
- Self-Attention / Multi-Head Attention
- GPT/BERT/LLaMA 原理
- 上下文窗口管理
- Tokenization

#### Prompt Engineering
- 结构化Prompt设计
- Few-shot / CoT
- Output Parsing
- 系统提示词工程
- 安全与边界

#### Agent 框架
- LangChain: LCEL, Chains, Agents, Memory
- LangGraph: 状态机, 条件分支, 循环
- AutoGen: 多智能体对话, 组长协调
- CrewAI: Role-based Agent, 任务编排
- Claude Agent SDK: Tools, Sessions

#### RAG 系统
- 文档加载器 (PDF, Markdown, HTML)
- 文本切分策略 (RecursiveCharacterTextSplitter)
- Embedding 模型 (OpenAI, BGE, Jina)
- 向量索引 (HNSW, IVF)
- 检索策略 (相似度, MMR)
- Rerank 模型
- 评估方法 (RAGAS)

#### 向量数据库
- Milvus / Qdrant / Chroma / FAISS
- 集合设计、分区、索引类型
- 查询参数调优
- 混合检索

#### 工作流编排
- 任务拆解与规划
- 多Agent通信协议
- 状态管理与持久化
- 异常处理与回退
- 并发控制

#### LLM 微调
- SFT (监督微调) 流程
- LoRA 原理与实现
- QLoRA 量化微调
- 训练数据准备
- 评估指标

#### 模型部署
- vLLM 服务部署
- SGLang 推理框架
- TensorRT-LLM
- 量化技术 (INT8/INT4)
- GPU 显存优化

#### DevOps
- Docker 容器化
- Kubernetes 部署
- GPU 调度
- 监控与日志
- 性能压测

## Session Log
- [2026-05-15] 文档分析完成，提取14项核心技能
- [2026-05-15] 制定7阶段学习计划（16周）
- [2026-05-15] 建立技能来源映射表