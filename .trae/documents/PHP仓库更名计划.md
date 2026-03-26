# PHP 仓库命名分析：`php-sdk` → `sms-php`

## 背景

基于 Python 仓库的命名结论：**`sms-python`** 是最优方案（组织名 `luosimao-oss` 已承载品牌，仓库名只需说明功能+语言）。

PHP 仓库沿用相同逻辑：

---

## 当前状态

| 项目 | 当前值 |
|---|---|
| **GitHub 组织** | `luosimao-oss` |
| **PHP 仓库名（现状）** | `php-sdk` |
| **完整 GitHub URL** | `github.com/luosimao-oss/php-sdk` |
| **Python 仓库名** | `sms-python` ✅ |

---

## 问题

`php-sdk` 存在与 `python-sdk` 相同的问题：

| 维度 | 当前 `php-sdk` | 问题 |
|---|---|---|
| **语义清晰度** | ❌ "PHP SDK" 太泛，不知道是哪个厂商的 SDK | 用户无法从名称推断出是 Luosimao 的短信 SDK |
| **与 Python 仓库一致性** | ❌ Python 用 `sms-python`，PHP 用 `php-sdk`，命名风格不统一 | 跨语言用户体验不一致 |
| **搜索曝光** | ❌ 搜索 "luosimao php sms" 时，`php-sdk` 难以命中 | 竞争激烈 |

---

## 建议更名

**将 `php-sdk` 更名为 `sms-php`**，与 Python 的 `sms-python` 保持统一命名风格。

| 项目 | 更名后 |
|---|---|
| **GitHub 组织** | `luosimao-oss`（不变） |
| **PHP 仓库名** | `sms-php` |
| **完整 GitHub URL** | `github.com/luosimao-oss/sms-php` |
| **与 Python 一致性** | ✅ `sms-python` / `sms-php` 风格统一 |

---

## 多语言 SDK 命名矩阵（推荐）

| 语言 | 仓库名 | 完整 URL |
|---|---|---|
| Python | `sms-python` | `github.com/luosimao-oss/sms-python` |
| PHP | `sms-php` | `github.com/luosimao-oss/sms-php` |
| Java | `sms-java` | `github.com/luosimao-oss/sms-java` |
| Go | `sms-go` | `github.com/luosimao-oss/sms-go` |

> 品牌（Luosimao）由组织名 `luosimao-oss` 统一承载，各语言仓库名只需说明"功能（sms）"+"语言"，清晰统一。

---

## 更名操作步骤

1. 在 GitHub 上将 `luosimao-oss/php-sdk` **重命名**为 `luosimao-oss/sms-php`
2. 更新该仓库的 `README.md` 和包配置文件中的 GitHub 链接
3. 如 PHP SDK 的 `composer.json` 中有 `url` 字段，同步更新

---

## 是否必须更名？

不是强制性的。但如果你希望 **Luosimao 的多语言 SDK 呈现统一的品牌形象**，更名会带来以下好处：

- 用户在不同语言间切换时，仓库命名风格一致，学习成本更低
- 搜索 "luosimao sms php" 时更容易命中
- 为未来更多语言（Java/Go/Node）扩展奠定统一的命名规范

**建议更名**，与 Python 的 `sms-python` 保持一致。
