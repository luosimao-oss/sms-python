# SDK 发布到 PyPI 是否需要先发布到 GitHub

## 结论

**不是强制要求**，但**强烈建议**。PyPI 只关心你的包能否通过 `pip install` 安装，并不强制绑定 GitHub。不过，将 SDK 发布到 GitHub 有以下显著好处：

---

## 发布到 GitHub 的优势

| 方面 | 说明 |
|---|---|
| **开源可信度** | PyPI 用户通常会查看 GitHub 源码仓库来评估包的质量和安全性 |
| **Issue / PR 管理** | 方便用户提交 bug 报告、功能请求和代码贡献 |
| **版本管理** | GitHub Releases 可与 PyPI 发布版本一一对应，便于追踪 |
| **`setup.py` 的 `url` 字段** | 当前 `setup.py` 中已有 `url` 指向 GitHub，发布到 GitHub 能让这个链接生效 |
| **CI/CD 自动化** | 可配置 GitHub Actions 自动运行测试、打包、发布到 PyPI |

---

## 如果选择不发布到 GitHub

可以完全跳过 GitHub，直接通过 `twine` 上传源码包（`tar.gz`）到 PyPI：

```bash
python -m build
python -m twine upload dist/*
```

但这意味着：
- `setup.py` 中的 `url` 字段将指向一个空仓库（404）
- 用户无法查看源码、提交 Issue
- 无法享受 GitHub 的版本管理和 Release 功能

---

## 建议方案

既然 `setup.py` 中已经配置了 `url="https://github.com/luosimao-oss/sms-python"`，建议按以下步骤操作：

1. **在 GitHub 上创建仓库**（如果尚未创建）
2. **推送代码到 GitHub**
3. **在 GitHub 上创建对应的 Release tag**（如 `v0.1.0`），与 `setup.py` 中的 `version="0.1.0"` 保持一致
4. **执行 PyPI 发布**（`twine upload`）

这样用户的 `pip install luosimao-sms` 安装完成后，可以直接点击 PyPI 页面上的 GitHub 链接进入你的源码仓库。

---

## 执行步骤（若选择发布到 GitHub）

1. 在 GitHub 创建空仓库 `luosimao-oss/sms-python`
2. 本地初始化 Git 并推送：
   ```bash
   git init
   git add .
   git commit -m "Initial release v0.1.0"
   git remote add origin https://github.com/luosimao-oss/sms-python.git
   git push -u origin main
   ```
3. 创建 GitHub Release（对应 `v0.1.0`）
4. 然后执行 PyPI 发布流程

---

## 注意

- PyPI 发布前**无需**在 GitHub 上创建 Release，但推荐保持两者版本号一致
- GitHub 仓库可以是空的先 push 代码，也可以等 PyPI 发完后再公开
