# PHP 仓库更名对 Packagist 的影响分析

## 关键结论

**更名对 Packagist 有影响，但不致命**，主要是 **Packagist 页面 URL** 和 **新用户发现路径** 会变化。已安装依赖的用户**不受影响**。

---

## Packagist 工作原理

```
GitHub 仓库 (luosimao-oss/php-sdk)
       ↓
  composer.json 中的 name 字段
  "name": "luosimao/sms" 或 "luosimao/php-sdk"
       ↓
  Packagist 注册后的包名
  https://packagist.org/packages/luosimao/php-sdk
```

**Packagist 识别的核心是 `composer.json` 中的 `name` 字段**，而非 GitHub 仓库名。

---

## 更名影响分析

### 1. Packagist 包名

| 场景 | composer.json name | Packagist URL | 影响 |
|---|---|---|---|
| **当前** | `luosimao/php-sdk` | `packagist.org/packages/luosimao/php-sdk` | — |
| **更名后** | `luosimao/sms-php` | `packagist.org/packages/luosimao/sms-php` | ⚠️ 包名变更 |

> **注意**：如果 `composer.json` 中的 `name` 已经是 `luosimao/sms` 或其他独立名称，与 GitHub 仓库名无关，则更名对 Packagist 包名**完全无影响**。

### 2. 已安装的用户（composer require）

```
composer.json 中的 repository 指向 GitHub
"repositories": [
    {"type": "vcs", "url": "https://github.com/luosimao-oss/php-sdk"}
]
```

| 影响项 | 分析 |
|---|---|
| **已安装的代码** | ✅ 完全不受影响（代码已克隆到 `vendor/`） |
| **`composer update`** | ⚠️ 可能失败 — 如果旧仓库 URL 被 GitHub 重定向到新名称，Composer 可能找不到旧地址 |
| **GitHub 重定向** | ✅ GitHub 通常会自动将从旧仓库名重定向到新仓库名一段时间 |

### 3. 新用户安装

| 场景 | 影响 |
|---|---|
| **通过 Packagist 安装** | ⚠️ 旧包名 `luosimao/php-sdk` 将 404，需使用新包名 |
| **通过 `composer require`** | ⚠️ `composer require luosimao/php-sdk` 会失败 |

### 4. GitHub 集成

| 功能 | 影响 |
|---|---|
| **自动同步 Tags → Versions** | ⚠️ 短暂中断，Packagist 需要重新识别新仓库 |
| **Webhooks** | ⚠️ 需要重新配置 Webhook |

---

## 更名操作清单（如果决定更名）

### 1. 更新 composer.json

```json
{
    "name": "luosimao/sms-php",  // 修改这里
    "description": "Luosimao SMS SDK for PHP",
    "repository": {
        "type": "git",
        "url": "https://github.com/luosimao-oss/sms-php"  // 修改这里
    }
}
```

### 2. 更新 Packagist

- 在 Packagist 删除旧包 `luosimao/php-sdk`
- 重新注册新包 `luosimao/sms-php`，关联到新仓库 `luosimao-oss/sms-php`
- 重新配置 GitHub Webhook

### 3. 通知用户迁移

需要发布迁移指南：
```
# 旧版（即将废弃）
composer require luosimao/php-sdk

# 新版
composer require luosimao/sms-php
```

### 4. GitHub 操作

在 GitHub 上将 `luosimao-oss/php-sdk` 重命名为 `luosimao-oss/sms-php`

---

## 是否值得更名？

| 因素 | 分析 |
|---|---|
| **短期成本** | 高 — 需要迁移通知、Packagist 重新配置、可能短暂影响 CI/CD |
| **长期收益** | 中 — 命名风格统一，但没有 PHP-sdk 时代差很大 |
| **用户影响** | 所有通过 Packagist 安装的用户都需要更新 `composer.json` 中的包名 |

---

## 总结建议

如果当前 PHP SDK 在 Packagist 上已有一定安装量，**不建议更名**。改名带来的品牌一致性收益，远小于迁移成本和用户困惑。

如果当前 PHP SDK 刚刚起步、用户极少，**可以考虑更名**以统一品牌形象。

**最终决策取决于**：当前 `luosimao/php-sdk` 在 Packagist 上的安装量和用户基数。
