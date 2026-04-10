# esp-developer-skills

`esp-developer-skills` 是一个面向 OpenCode、Claude Code 与 ESP-IDF 开发场景的开源 skills 仓库，围绕构建、刷写、串口监控与官方文档查询提供可直接接入的四个 skill。仓库同时整理了共享规则、安全边界和辅助脚本，方便个人与团队把常见 ESP-IDF 操作沉淀为一致、可复用的工作流。

## 项目简介

`esp-developer-skills` 把 ESP-IDF 常见任务拆分为四个可组合的 skill，并把共用约束集中放在 `skills/esp-idf-shared`。它适合作为代码助手接入 ESP-IDF 工作流时的基础仓库，让构建、串口日志采集、设备刷写和官方文档查询都能沿用同一套规则。

## 这个项目解决什么问题

- 把 ESP-IDF 常见操作整理成可复用的 skills，而不是依赖零散的命令经验。
- 让代码助手和开发者在构建、串口监控、刷写、文档查询时沿用同一套共享规则与执行边界。
- 把 `IDF_PATH` 检查、串口选择和平台相关命令整理成可直接参考的约定。
- 把“哪些动作可以做、哪些动作不能做”直接写进仓库，降低自动化执行时的风险。

## 适用人群

- 使用 OpenCode、Claude Code 或类似代码助手，希望为 ESP-IDF 任务接入稳定 skills 的开发者。
- 希望把日常构建、刷写、串口监控、文档查询整理成团队约定的 ESP-IDF 开发者。
- 维护内部工具或开发规范，希望把 ESP-IDF 操作说明以仓库形式共享的团队。

## 包含的 Skills

- `esp-idf-build`: 用于编译、校验，或确认某个 ESP-IDF 项目当前是否还能成功构建，聚焦 `idf.py build` 相关流程。
- `esp-idf-flash`: 仅在用户明确提出要刷写设备时使用，用于执行设备刷写相关流程。
- `esp-idf-monitor`: 用于在非交互环境中采集串口日志、检查启动输出，并辅助排查运行期问题。项目没有自定义脚本时，可使用 `skills/esp-idf-monitor/serial_monitor.py`。
- `esp-idf-docs-mcp`: 用于查询 ESP-IDF 官方文档相关信息，例如 API 用法、配置项、迁移说明、错误解释和芯片资料，适合接入支持 MCP 的环境。

## 安装与集成

你可以把本仓库作为一组可复用 skills 接入自己的 ESP-IDF 工作流。

### 快速开始

1. 克隆本仓库，并确保你的代码助手可以访问其中的 `skills/` 目录。

```bash
git clone git@github.com:ZhouDreams/esp-developer-skills.git
```

2. 在你的 ESP-IDF 项目旁边保留本仓库，或者把它放入团队统一的 skills 目录。
3. 如果你的平台支持按名称调用 skill，直接使用 `esp-idf-build`、`esp-idf-flash`、`esp-idf-monitor`、`esp-idf-docs-mcp`；如果需要手动登记，就把 `skills/esp-idf-shared` 和这四个 skill 目录一起加入平台的技能搜索路径。

### OpenCode

1. 在 OpenCode 中打开你的 ESP-IDF 项目，并让工作区同时可访问本仓库。
2. 按任务直接说明要使用的 skill。

```text
使用 `esp-idf-build` 检查这个项目现在能否构建。
使用 `esp-idf-monitor` 抓取启动日志，看看为什么 panic。
使用 `esp-idf-docs-mcp` 查询 `esp_timer` 的官方文档。
只有在我明确要求时，才使用 `esp-idf-flash` 刷写设备。
```

### Claude Code

1. 把本仓库放到 Claude Code 可访问的工作区，或团队统一的 skills 目录。
2. 在 ESP-IDF 项目里说明当前任务，并点名要使用的 skill。

```text
Use `esp-idf-build` to verify whether this ESP-IDF project still builds.
Use `esp-idf-monitor` to capture boot logs from the board.
Use `esp-idf-docs-mcp` to look up the official docs for `esp_http_client`.
Only use `esp-idf-flash` after I explicitly ask you to flash.
```

## 使用示例

以下示例展示了接入本仓库后可以如何选择 skill：

- 构建验证: 当用户要求“检查这个 ESP-IDF 项目现在还能不能编译”时，调用 `esp-idf-build`。
- 串口日志采集: 当用户要求“抓一下启动日志，看看为什么 panic”时，调用 `esp-idf-monitor`，优先使用项目脚本，没有项目脚本时可使用 `serial_monitor.py`。
- 官方文档查询: 当用户询问某个 ESP-IDF API、Kconfig 或迁移细节时，调用 `esp-idf-docs-mcp`。
- 设备刷写: 只有当用户明确说“请刷写到开发板”时，才调用 `esp-idf-flash`。

一个常见的集成方式是：先判断当前任务属于构建、监控、刷写还是文档查询，再进入对应 skill，并参考 `skills/esp-idf-shared` 中的共享规则。

## 仓库结构

```text
.
├── README.md
├── AGENTS.md
├── docs/
└── skills/
    ├── esp-idf-build/
    ├── esp-idf-docs-mcp/
    ├── esp-idf-flash/
    ├── esp-idf-monitor/
    │   └── serial_monitor.py
    └── esp-idf-shared/
```

其中：

- `skills/esp-idf-shared` 保存共享规则，包括安全边界、环境检查和平台相关命令说明。
- `skills/esp-idf-monitor/serial_monitor.py` 是仓库自带的非交互串口采集脚本。

## 安全边界

- ESP-IDF 安装目录及其 bundled Python 环境必须视为只读，不能修改、打补丁，也不能往里安装包。
- 只有在用户明确表达刷写意图时，才允许执行 `flash`；检测到开发板连接并不等于获得刷写许可。
- 处理 ESP-IDF 任务时，应优先参考 `skills/esp-idf-shared` 中的共享规则，尤其是环境检查和平台相关命令说明。
- 在串口监控场景下，应优先使用项目文档中已有的脚本；如果没有，再考虑仓库中的 `serial_monitor.py`。

## 项目状态

项目当前处于早期可用阶段，已经覆盖 ESP-IDF 常见自动化流程中最核心的四类能力：构建、刷写、串口监控和官方文档查询。

当前仓库重点是把这些能力整理为清晰、可复用、边界明确的 skills，并继续围绕 ESP-IDF 集成场景保持聚焦。
