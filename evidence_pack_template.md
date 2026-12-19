# 证据包模板（Evidence Pack Template）

用途：把一次盲测/POC 的全部材料装成一个可独立核验的目录。任何人拿到它，能确认三件事——输入没换、判据没改、输出没动——而不需要信任提供材料的人。

本模板抽象自 2026-12-19 第二轮盲测的实际交付（9 个文件，7 个校验点全部对上）。

---

## 一、目录结构

```
<round_name>/
├── 00_INDEX.md            本模板填好的索引表（见第二节）
├── 01_inputs/             被评的文本
│   ├── corpus_en.txt
│   └── corpus_zh.txt
├── 02_rules/              判据
│   ├── rules.md
│   └── rules_shared_terms.md     （可选：第二判读口径）
├── 03_engine/             引擎
│   └── engine.txt         版本号 + files_sha256 + 获取命令
├── 04_scripts/            评分与对账脚本
│   ├── score_blind.py
│   ├── run_frozen.py            包装器：先验哈希，再调用评分脚本
│   └── compare.py               揭盲后对账
├── 05_output/             评分产出
│   ├── scores.json
│   └── scores.json.run.json     运行记录
├── 06_prereg/             预登记
│   └── readings.md        钥匙公布前写死的“结果怎么读”
└── 07_reconcile/          揭盲对账（钥匙到手后才有）
    ├── answer_key.json
    └── comparison.json
```

铁律：`01`–`06` 在钥匙公布前封口，一个字节都不再改。`07` 是唯一允许在钥匙之后新增的目录。

---

## 二、索引表（复制到 00_INDEX.md 里填）

| 路径 | 作用 | 谁产出 | 校验方式 | sha256 |
|---|---|---|---|---|
| 01_inputs/corpus_en.txt | 被评英文文本 | 对方 | 与对方公布值比对 | |
| 01_inputs/corpus_zh.txt | 被评中文文本 | 对方 | 同上 | |
| 02_rules/rules.md | 主判据 | 双方冻结 | 包装器内置哈希 | |
| 02_rules/rules_shared_terms.md | 第二判读口径 | 双方冻结 | 包装器内置哈希 | |
| 03_engine/engine.txt | 引擎标识 | 本方 | 包装器内置哈希 | |
| 04_scripts/score_blind.py | 评分脚本 | 本方 | 包装器内置哈希 | |
| 04_scripts/run_frozen.py | 哈希守卫 | 对方 | 无（对方提供，视为可信起点） | |
| 04_scripts/compare.py | 对账脚本 | 对方 | 脚本内写死钥匙哈希 | |
| 05_output/scores.json | 判定结果 | 本方运行产出 | 与 run.json 互校 | |
| 05_output/scores.json.run.json | 运行记录 | 包装器自动生成 | 自证 | |
| 06_prereg/readings.md | 结果怎么读 | 本方 | 提交时间早于钥匙 | |
| 07_reconcile/comparison.json | 命中/漏判/误报 | 对账脚本生成 | 输入哈希全在案 | |

`03_engine/engine.txt` 建议内容：

```
version: 0.2.1
files_sha256: <64 位十六进制>
how: python -c "import hashlib,udah_scorer;from pathlib import Path;r=Path(udah_scorer.__file__).parent;h=hashlib.sha256();[h.update(p.name.encode()+b'\0'+p.read_bytes().replace(b'\r\n',b'\n')+b'\0') for p in sorted(r.glob('*.py'))];print(udah_scorer.__version__, h.hexdigest())"
```

---

## 三、五道校验

按顺序做，任何一道不过就停，不进入下一步。

| 编号 | 校验什么 | 怎么做 | 不过意味着 |
|---|---|---|---|
| K1 | 输入没换 | `sha256(01_inputs/*) == run.json.inputs.*` | 评的不是同一批文本 |
| K2 | 判据没改 | `sha256(02_rules/*) == run.json.files.*` | 判定标准被动过 |
| K3 | 引擎没改 | `run.json.engine == 03_engine/engine.txt` | 算法被动过 |
| K4 | 输出没改 | `run.json.scores_sha256 == sha256(05_output/scores.json)` | 结果被编辑过 |
| K5 | 对账可复算 | `comparison.json` 由 `compare.py` 生成，且 K1–K4 全过 | 对账过程和结论脱节 |

K1–K3 由包装器在跑分之前强制，过不去直接 BLOCKED，不会产生分数。K4 由包装器在跑完之后写入记录。K5 由对账脚本在钥匙到手后强制。

---

## 四、三条纪律

1. **预登记早于钥匙。** `06_prereg/readings.md` 必须在钥匙公布前提交，靠提交时间戳自证。没有它，任何事后解释都可能是编的。
2. **输出里不许出现绝对路径。** 本轮实际踩到：`meta.rule_file` 存了本机绝对路径，导致 `scores.json` 的哈希跨机器不可复现（同分不同哈希）。新版本输出应只写相对文件名，或在复算前先剔除该字段。
3. **失败也要留档。** BLOCKED、报错、跑两次不一致，全部原样存进 `07_reconcile/` 的 `notes.txt`。只留成功记录的证据包，不叫证据包。

---

## 五、换一轮要改的地方

| 位置 | 改什么 |
|---|---|
| 目录名 | `<round_name>` |
| 02_rules/ | 换判据文件，同步改包装器里写死的哈希 |
| 03_engine/engine.txt | 换版本号和 files_sha256 |
| 05_output/ | 清空，重新跑 |
| 06_prereg/readings.md | 重写“结果怎么读”那张表 |
| 07_reconcile/ | 清空，等新钥匙 |

不改的部分：目录结构、五道校验、三条纪律。这三样是模板的骨架，换语料换客户都不动。

---

## 一句话

证据包不证明结论正确，只证明“结论是在这套输入、这套判据、这套代码下跑出来的，而且跑完之后没人动过”。

> 
---

## 来源与责任

- 本文件的初稿由 AI 助手（豆包）起草，2026-12-19。
- 全文经本人逐条核对与修改。五道校验的每一步均在本轮实际交付中执行过；三条纪律中的第二条（输出不得含绝对路径）来自本轮实测到的哈希不可复现问题，不是设想。
- 本声明只说明来源，不构成对模板正确性的担保。若有错误，责任在我。

李广好
