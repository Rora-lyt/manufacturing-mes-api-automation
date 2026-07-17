# 制造业 MES + API 接口自动化

面向制造执行系统（MES）的 API 自动化测试框架。项目基于 **Python、Pytest、Requests、YAML 和 Allure**，将接口定义、请求参数、变量提取、数据驱动和断言规则统一写入 YAML，用于持续验证制造业业务系统中的工程、产品、物料、BOM、条码等核心接口。

仓库地址：<https://github.com/Rora-lyt/manufacturing-mes-api-automation>

> 本仓库是经过安全整理的源码发布版。真实服务地址、项目标识、鉴权信息、数据库账号、工程备份、业务 Excel 数据、运行报告和临时结果均未提交。

## 适用行业与业务范围

该框架对应 **制造业 / MES（Manufacturing Execution System，制造执行系统）** 场景，目前测试用例覆盖：

| 业务模块 | 主要测试内容 |
| --- | --- |
| 工程管理 | 工程创建、复制、导入、升级、备份、恢复、清理、目录与节点操作 |
| 产品管理 | 产品创建、编辑、查询、导入、导出、删除及 SOP 关联 |
| 业务字段设置 | 业务字段查询、场景配置和字段写入 |
| 条码管理 | 条码解析规则、生成规则、校验规则的增删改查 |
| 物料管理 | 物料及物料编号的创建、查询、编辑和删除 |
| BOM 管理 | BOM、产品、工序、配方、工段及物料关系的接口验证 |

## 核心能力

- **YAML 用例驱动**：请求方法、路径、参数、请求头、提取规则和断言集中描述。
- **接口关联**：从响应 JSON、列表、字符串或正则结果中提取数据，供后续用例引用。
- **动态参数热加载**：通过 `${函数名(参数)}` 调用 `debug_talk.py` 中的辅助方法。
- **CSV 数据驱动**：使用 `parameters` 和 `$csv{字段}` 批量生成测试数据。
- **类型转换**：通过 `ddt{{值}}` 将 YAML/CSV 字符串转换为布尔值、空值、整数、浮点数或列表。
- **多种断言**：支持等于、不等于、包含、不包含、大于和字符串长度比较。
- **会话复用**：基于 `requests.Session` 复用连接和上下文。
- **数据库校验**：预留 MySQL 与 SQL Server 配置，可用于接口结果和数据库状态比对。
- **日志与错误记录**：封装运行日志、异常栈和失败信息。
- **Allure 报告**：Pytest 执行结束后生成可视化测试报告。

## 执行流程

```mermaid
flowchart LR
    A["YAML 测试用例"] --> B["Pytest 参数化收集"]
    C["CSV 测试数据"] --> B
    D["config.yml 环境配置"] --> E["动态变量与请求组装"]
    B --> E
    E --> F["MES API"]
    F --> G["响应字段提取"]
    G --> H["后续接口关联"]
    G --> I["断言与日志"]
    I --> J["Allure 测试报告"]
```

## 项目结构

```text
.
├── common/
│   ├── requests_util.py       # 请求、变量替换、字段提取和断言核心
│   ├── parameters_util.py     # YAML/CSV 数据驱动
│   ├── yaml_util.py           # 配置和运行时变量读写
│   ├── mysql_util.py          # MySQL 查询封装
│   └── logger_util.py         # 日志封装
├── testcase/
│   ├── 1_EngineeringManagement/
│   ├── 2_ProductManagement/
│   ├── 8_BusinessFieldSettings/
│   ├── 9_BarcodeManagement/
│   ├── A1_MaterialManagement/
│   └── A2_BomManagement/
├── data/README.md             # 外部测试数据准备说明
├── config.example.yml         # 脱敏环境配置模板
├── extract.example.yml        # 运行时字段文件模板
├── debug_talk.py              # 自定义动态参数方法
├── conftest.py                # Pytest 会话级初始化
├── pytest.ini                 # 用例发现和 Allure 参数
├── all_test.py                # 完整执行与报告生成入口
└── requirements.txt           # Python 依赖
```

## 环境要求

- Python 3.8 或更高版本
- Windows 环境优先；现有路径处理使用了 Windows 路径格式
- 能够访问待测 MES 服务
- 如需数据库校验，需要对应的 MySQL/SQL Server 服务和 ODBC 驱动
- 如需生成 HTML 报告，需要额外安装 Allure Commandline 并加入 `PATH`

## 快速开始

### 1. 创建虚拟环境

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 2. 创建本地配置

```powershell
Copy-Item config.example.yml config.yml
Copy-Item extract.example.yml extract.yml
```

编辑 `config.yml`，至少填写：

- MES 服务的 `base.cms_url` 或 `base.base_url`
- 项目标识 `project.x_project`
- 需要时填写数据库连接参数

鉴权令牌应由登录或 `requesttoken` 接口在运行时提取到 `extract.yml`，不要把真实 Token、密码或内网地址提交到 Git。

### 3. 准备外部测试数据

部分导入、升级、备份和恢复用例依赖工程文件或 Excel 文件。按照 [data/README.md](data/README.md) 准备自己的测试数据，并同步检查相应用例中的文件路径。

### 4. 执行测试

执行全部用例：

```powershell
pytest
```

使用项目入口执行并生成 Allure HTML 报告：

```powershell
python all_test.py
```

只运行一个业务模块：

```powershell
pytest testcase/2_ProductManagement
pytest testcase/A2_BomManagement
```

并行或失败重试示例：

```powershell
pytest -n auto --reruns 2
```

## YAML 用例格式

每条用例必须包含 `name`、`base_url`、`request` 和 `validate` 四个一级字段；`request` 中必须包含 `method` 和 `url`。

```yaml
- name: 创建产品
  base_url: ${get_base_url(cms_url)}
  request:
    method: post
    url: /api/v1/productmanagement/product
    headers:
      X-Project: ${get_project_Authorization(x_project)}
      Authorization: ${get_extract_data(Authorization)}
    json:
      name: 测试产品${get_random_number(1000,9999)}
      model: MODEL-${get_random_number(1000,9999)}
  extract:
    product_id: id
    product_name: name
  validate:
    - equals: {status_code: 200}
    - contains: id
```

## 接口关联

响应字段通过 `extract` 保存到运行时的 `extract.yml`：

```yaml
extract:
  access_token: accessToken
  first_product_id: id.0
```

后续用例通过动态方法引用：

```yaml
Authorization: ${get_extract_data(access_token)}
url: /api/v1/product/${get_extract_data(first_product_id)}
```

支持的提取方式包括：

- JSON 字段：`name: accessToken`
- 列表索引：`name: id.0`
- 正则表达式：`name: '"key":"(.*?)"'`
- 完整文本或响应对象：`name: content`

## 支持的断言

| 关键字 | 含义 | 示例 |
| --- | --- | --- |
| `equals` | 实际值等于预期值 | `equals: {status_code: 200}` |
| `not_equals` | 实际值不等于预期值 | `not_equals: {name: error}` |
| `contains` | 响应包含字段或文本 | `contains: id` |
| `not_contain` | 响应不包含字段或文本 | `not_contain: exception` |
| `greater_than` | 实际值大于预期值 | `greater_than: {totalCount: 0}` |
| `length_greater_than` | 字符串长度大于预期值 | `length_greater_than: {name: 0}` |

## 测试数据与报告策略

原始项目包含企业工程备份、项目升级文件、Excel 导入数据、Allure 报告和运行时 JSON，合计约 48 MB。这些文件可能包含业务数据、内部环境信息或可重复生成的测试产物，因此没有上传。本仓库只发布框架源码、脱敏后的接口用例和配置模板。

## 注意事项

- 测试用例会对真实 MES 数据执行创建、修改和删除操作，请优先使用隔离的测试环境。
- `extract.yml` 是运行时状态文件，每次会话开始时会被清空。
- 当前框架对复杂的深层 JSON/列表混合结构支持有限，必要时可在 `requests_util.py` 中扩展提取逻辑。
- 源码保留了原实验代码结构，部分历史注释存在编码显示问题，但不影响 Python 语法。
- 项目目前未指定开源许可证，因此本仓库没有擅自添加许可证。
