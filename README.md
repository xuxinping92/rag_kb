# rag-kb

> A **skeleton** Python package for building a modular RAG 知识库向量化流水线。  
> 你可以在这个骨架上，一块块填充自己的实现。

---

## 1. 设计目标

`rag-kb` 的目标是把你平时「一堆零散脚本」做的事情，整理成一个**结构清晰、可扩展的包**，完整覆盖：

1. 创建知识库（按目录 / 业务划分）
2. 文档预处理（清洗 PDF / Word / 杂乱文本）
3. 元数据设计与填充（标题、作者、时间、标签等）
4. 文档解析 & 结构化（章节、段落、表格占位）
5. 切片策略（按文档类型/章节/长度）
6. 智能/语义切片（LLM/Embedding 辅助）
7. 切片文本清洗 & 结构恢复（过滤噪音 chunk）
8. 向量化与检索（embedding + vector store）
9. 检索评估（召回测试、指标计算）
10. 与 Dify 等智能体平台的集成 & 版本管理

当前仓库是**骨架版**，很多地方是 `NotImplementedError` 或简单 stub，方便你后续按自己的需求一点点填充。

---

## 2. 项目结构总览

采用标准的 `src` 布局，项目结构如下：

```text
rag_kb/
├─ pyproject.toml           # 包元数据、依赖 & CLI 入口
├─ README.md                # 项目说明（本文件）
├─ examples/                # 使用示例
│  └─ simple_pipeline.py
└─ src/
   └─ rag_kb/
      ├─ __init__.py
      ├─ config.py          # 全局配置 & 默认参数 (Chunking / Embedding / VectorStore)
      ├─ types.py           # 核心数据结构：Document / Chunk / Metadata 等
      ├─ io/                # 文件 I/O & 存储
      │  ├─ __init__.py
      │  ├─ readers.py      # 从目录中读取 txt / md / pdf (PDF 为 stub)
      │  ├─ writers.py      # 写 manifest（版本控制基础）
      │  └─ storage.py      # 预留：本地/对象存储路径管理
      ├─ preprocess/        # 文档级预处理 & 清洗
      │  ├─ __init__.py
      │  ├─ cleaners.py     # 去页眉页脚等粗清洗（stub）
      │  ├─ normalizers.py  # 标准化空白 & 格式（stub）
      │  └─ structure.py    # 从全文恢复基本结构 -> StructuredDocument（当前简单实现）
      ├─ metadata/          # 元数据设计与填充
      │  ├─ __init__.py
      │  └─ enrichers.py    # 从内容里猜标题等元数据（简单 heuristic）
      ├─ parsing/           # 文档解析 -> 结构化内容
      │  ├─ __init__.py
      │  ├─ pdf_parser.py   # PDF -> StructuredDocument（调用上游 reader + preprocess）
      │  ├─ docx_parser.py  # DOCX 解析（stub）
      │  ├─ html_parser.py  # HTML 解析（stub）
      │  └─ table_parser.py # 预留：表格抽取
      ├─ chunking/          # 切片策略
      │  ├─ __init__.py
      │  ├─ rules.py        # 规则切片：按长度 / 章节（当前是字符长度近似）
      │  ├─ semantic.py     # 预留：基于语义的合并 / 重切
      │  └─ strategies.py   # 根据 config 选择具体切片策略
      ├─ cleaning/          # 切片级文本清洗 & 标注
      │  ├─ __init__.py
      │  ├─ text_cleaners.py   # 对 chunk 文本做精细清洗（stub）
      │  ├─ validators.py      # 过滤过短 / 垃圾 chunk
      │  └─ annotators.py      # 给 chunk 标注在文档中的顺序等信息
      ├─ vectorstore/       # 向量化 & 检索
      │  ├─ __init__.py
      │  ├─ embeddings.py   # EmbeddingBackend 抽象（目前是 NotImplemented）
      │  ├─ stores.py       # VectorStore 抽象 + Chroma/Qdrant 占位
      │  └─ retrievers.py   # BaseRetriever：封装 embed + search（stub）
      ├─ evaluation/        # 检索评估
      │  ├─ __init__.py
      │  ├─ datasets.py     # EvalExample & 评估集加载（stub）
      │  ├─ metrics.py      # 基本指标：recall@k
      │  └─ runner.py       # evaluate_retriever：遍历评估集计算平均 recall
      ├─ integrations/      # 外部平台集成
      │  ├─ __init__.py
      │  └─ dify.py         # DifyClient：预留 Dify 知识库上传接口
      ├─ pipeline/          # 高层 Pipeline 封装
      │  ├─ __init__.py
      │  ├─ base.py         # BasePipeline：统一 run 接口
      │  ├─ ingest_pipeline.py   # 从“文件夹 -> 向量库”的完整 ingest 流水线骨架
      │  └─ update_pipeline.py   # 预留：增量更新流水线
      └─ cli.py             # 命令行入口：rag-kb ingest ...
