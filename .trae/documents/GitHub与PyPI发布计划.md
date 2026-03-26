# 发布计划：GitHub → PyPI

## 目标
将 Luosimao SMS Python SDK 发布到 GitHub 并同步发布到 PyPI。

---

## 步骤一：GitHub 发布

### 1.1 初始化 Git 仓库（如尚未初始化）

```bash
git init
git add .
git commit -m "Initial release v0.1.0"
```

### 1.2 添加远程仓库并推送

```bash
git remote add origin https://github.com/luosimao-oss/sms-python.git
git branch -M main
git push -u origin main
```

### 1.3 创建 GitHub Release（推荐）

在 GitHub 仓库页面手动创建，或使用命令行：

```bash
git tag v0.1.0
git push origin v0.1.0
```

> GitHub Release 用于与 PyPI 版本一一对应，便于追踪。

---

## 步骤二：PyPI 发布

### 2.1 安装打包工具

```bash
python -m pip install build twine
```

### 2.2 构建发行包

```bash
python -m build
```

产物会生成在 `dist/` 目录：
- `dist/luosimao_sms-0.1.0.tar.gz`（源码包）
- `dist/luosimao_sms-0.1.0-py3-none-any.whl`（wheel 包）

### 2.3 验证包（twine check）

```bash
python -m twine check dist/*
```

### 2.4 上传到 PyPI

```bash
python -m twine upload dist/*
```

> 首次上传需要 PyPI 账号和 API Token（在 PyPI 网站生成）。

### 2.5 可选：先发布到 TestPyPI 测试

```bash
# 上传到 TestPyPI
python -m twine upload --repository testpypi dist/*

# 验证安装
python -m pip install --index-url https://test.pypi.org/simple/ luosimao-sms
```

---

## 步骤三：验证发布

```bash
# 从 PyPI 安装
pip install luosimao-sms

# 验证导入
python -c "from luosimao import LuosimaoClient, ErrorCode, LuosimaoException; print('OK')"
```

---

## 当前项目状态检查清单

| 检查项 | 状态 |
|---|---|
| Git 仓库已初始化 | 待确认 |
| GitHub 远程仓库已添加 | 待确认 |
| 代码已提交 | 待确认 |
| 版本号 `0.1.0` 已确定 | ✅ |
| `build` 和 `twine` 已安装 | 待确认 |
| PyPI 账号已注册 | 待确认 |
| LICENSE 文件存在 | ✅ |
| README.md 存在 | ✅ |
