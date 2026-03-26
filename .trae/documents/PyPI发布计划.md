# 发布 Luosimao SMS SDK 到 PyPI — 执行计划

## 目标

将 [luosimao-sms](file:///d:/www/luosimao_sdk/python) 项目打包并发布到 PyPI，使其可通过 `pip install luosimao-sms` 安装。

***

## 发布前准备清单

### 1. 项目结构规范化

确认当前项目结构符合 PyPI 发布标准：

```
luosimao_sdk/python/
├── luosimao/              # SDK 源代码包
│   ├── __init__.py
│   ├── client.py
│   └── exceptions.py
├── tests/                 # 测试目录（发布时应排除）
│   ├── __init__.py
│   └── test_client.py
├── README.md              # 长描述（已在 setup.py 中读取）
├── setup.py               # 打包配置
└── LICENSE                # ⚠️ 需要创建（建议 MIT License）
```

### 2. 完善 `setup.py` 元数据

当前 `setup.py` 缺少以下关键字段，需要补充：

| 字段             | 当前值                      | 要求                                        |
| -------------- | ------------------------ | ----------------------------------------- |
| `author`       | `Your Name`              | 修改为真实姓名                                   |
| `author_email` | `your.email@example.com` | 修改为真实邮箱                                   |
| `license`      | ❌ 缺失                     | 需添加 `license="MIT"`                       |
| `keywords`     | ❌ 缺失                     | 建议添加 `keywords=["sms", "luosimao", "短信"]` |
| `classifiers`  | ✅ 已完整                    | 无需修改                                      |

### 3. 创建 `LICENSE` 文件

发布到 PyPI 必须包含开源协议文件。本项目推荐使用 MIT License。

### 4. 安装打包工具

```bash
python -m pip install build twine
```

### 5. 构建发行包

```bash
# 在项目根目录执行
python -m build
```

这会在 `dist/` 目录下生成：

* `dist/luosimao_sms-0.1.0.tar.gz`（源码包）

* `dist/luosimao_sms-0.1.0-py3-none-any.whl`（wheel 包）

### 6. 验证构建产物

```bash
# 使用 twine 检查包是否规范
python -m twine check dist/*
```

### 7. 创建 PyPI 账户（若尚未注册）

* 注册地址：<https://pypi.org/account/register/>

* 需要验证邮箱

### 8. 上传到 PyPI

**方式一：使用 twine（推荐）**

```bash
python -m twine upload dist/*
```

**方式二：TestPyPI 先测试**

```bash
# 先上传到 TestPyPI 验证
python -m twine upload --repository testpypi dist/*

# 验证安装（需在虚拟环境中）
pip install --index-url https://test.pypi.org/simple/ luosimao-sms
```

### 9. 发布后验证

```bash
# 从 PyPI 安装正式版
pip install luosimao-sms

# 验证安装成功
python -c "from luosimao import LuosimaoClient, ErrorCode, LuosimaoException; print('OK')"
```

***

## 后续维护：版本升级流程

每次发布新版本时：

1. 修改 `setup.py` 中的 `version="0.1.0"` → `"0.2.0"`
2. 重新执行 `python -m build`
3. 执行 `python -m twine upload dist/*`

***

## 注意事项

* PyPI 不允许上传同版本号的包，上传前务必确认版本号已更新

* `dist/` 目录建议加入 `.gitignore`（wheel 文件不需要提交）

* 包名 `luosimao-sms` 会在 PyPI 上显示为 `luosimao_sms`（连字符转下划线）

