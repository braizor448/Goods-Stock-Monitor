# Goods Stock Monitor
![Goods Stock Monitor Screenshot](screenshot.png)
## 1. 使用方法 / Usage / 使用方法

### 中文
**第一次使用：**
1. 下载并解压项目。
2. 双击 `setup.bat`，自动安装 Python 环境和所需依赖。
3. 安装完成后，双击 `start.bat` 启动程序。

**之后使用：**

每次只需要双击 `start.bat` 即可，不需要再次运行 `setup.bat`。

### 日本語
**初回起動：**
1. プロジェクトをダウンロードして解凍します。
2. `setup.bat` をダブルクリックして、Python環境と必要なライブラリを自動インストールします。
3. インストール完了後、`start.bat` をダブルクリックして起動します。

**2回目以降：**

`start.bat` をダブルクリックするだけで起動できます。`setup.bat` の再実行は不要です。

### English
**First-time setup:**
1. Download and extract the project.
2. Double-click `setup.bat` to install Python and the required dependencies.
3. After setup is complete, double-click `start.bat` to launch the application.

**For subsequent use:**

Simply double-click `start.bat`. You do not need to run `setup.bat` again.

---

## 2. 项目介绍 / Overview / プロジェクト概要

### 中文
Goods Stock Monitor 是一个基于 Python 和 Streamlit 开发的商品库存监控工具。用户可以添加商品 URL，定期检查商品库存状态，并在商品补货时收到 Windows 桌面通知。

### 日本語
Goods Stock Monitor は、Python と Streamlit を使用して開発した商品在庫監視ツールです。商品URLを登録すると、定期的に在庫状況を確認し、商品が再入荷した際にWindowsのデスクトップ通知を受け取ることができます。

### English
Goods Stock Monitor is a product stock monitoring application built with Python and Streamlit. Users can register product URLs, periodically check stock availability, and receive Windows desktop notifications when products are back in stock.

---

## 3. 主要功能 / Features / 主な機能

### 中文
- 添加和删除商品
- 自动定时检查商品库存
- 手动更新库存状态
- 显示当前库存状态和最后检查时间
- 暂停和恢复商品监控
- 商品补货时发送 Windows 桌面通知
- 使用 SQLite 保存商品信息

### 日本語
- 商品の追加・削除
- 商品在庫の定期チェック
- 手動での在庫状況更新
- 現在の在庫状況と最終確認時間の表示
- 商品監視の一時停止・再開
- 再入荷時のWindowsデスクトップ通知
- SQLiteによる商品情報の保存

### English
- Add and delete products
- Automatically check product availability at scheduled intervals
- Manually update stock status
- Display current stock status and last checked time
- Pause and resume product monitoring
- Windows desktop notifications when products are back in stock
- Store product information using SQLite