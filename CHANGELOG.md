# 仓库变更记录（仓库级）

> 本文件**只记录仓库级（`root:` / `docs:`）的改动**：全局规范、目录结构、共享规划文档。
> 各段（`s0`–`s5`）的版本记录一律写在各段自己的 `sN/CHANGELOG.md`，不在这里出现。

## [2027-01-02]

### Changed
- `README.md` 各段状态总览：`s0` → 已发布（`0:48`，`s0-v1.0.0`）、`s2` → 已发布（`21:23`，`s2-v1.0.0`）、`s3` → 已发布（`14:20`，`s3-v1.0.0`）、`s4` → 已发布（`18:30`，`s4-v1.0.0`）；详见 `s0/CHANGELOG.md`、`s2/CHANGELOG.md`、`s3/CHANGELOG.md`、`s4/CHANGELOG.md`。`root:`


### Added
- 初始化「计算机网络复习 · 速通视频」单仓多项目仓库：`root:`
  - `README.md`：仓库定位、目录结构、命名规范、段项目管理规则、版本隔离硬规则、新增段标准步骤
  - `.gitignore`：忽略段内缓存（`s*/audio/`、`s*/render/frames/`）与 Python 缓存
  - `.gitattributes`：文本 LF 归一化、二进制文件声明
  - `docs/`：全片 67 场景分镜大纲（`outline.json`、`分镜大纲.md`）与流程验证样片 `sample-tcp-handshake/`（60 s 握手样片 + 音色试听 + `render.py`）
- 按段建立项目目录：`s0/`、`s1/`、`s2/`、`s3/`、`s4/`、`s5/`
  - `s1/` v1.0.0：导入完整成果（讲稿 / 配音 / 动画 / 预览）——详见 `s1/CHANGELOG.md`
  - `s2/` v0.1.0：立项（README + CHANGELOG + 分镜计划）——详见 `s2/CHANGELOG.md`
  - `s0/`、`s3/`、`s4/`、`s5/`：占位 README（未立项）
