# 计算器 · Windows 11 风格复刻（Calculator PRO）

同一套计算器提供两个版本：一个可直接在浏览器打开的独立 HTML，一个用 Python 启动的桌面版。两者界面、配色、动画、绘图与交互完全一致。

## 两个版本

| 版本 | 文件 | 运行方式 | 依赖 |
|---|---|---|---|
| HTML 版 | `calculator.html` | 双击用浏览器打开即可 | 无需安装任何环境 |
| Python 版 | `calculator.py` | 命令行执行 `python calculator.py` | Python 3 标准库；`pywebview` 可选 |

## 功能

- 三态主题切换、窗口缩放、绘图、6 个扩展模式、命令面板
- 计算历史、内存、设置、汇率由 HTML 自身的 localStorage 持久化
- Python 版提供三种渲染后端，自动探测选择，也可手动指定

## 授权与购买（¥2.00）

- **定价**：¥2.00（一次性授权）
- **购买方式**：微信扫码付款（收款二维码图片待补充）
- **流程**：微信转账 ¥2.00，备注“计算器” → 联系作者确认到账 → 获得使用授权
- **版权**：本项目源码受版权保护（见 `LICENSE`），未经许可不得复制、再分发或用于商业用途

> 说明：GitHub 仓库页面本身不支持在线收银，以上为站外微信收款；成交与授权由作者人工确认。

## HTML 版

`calculator.html` 为完全自包含的单文件页面，无外部脚本、样式或图片引用，离线可用；双击即可在 Edge / Chrome 等浏览器中打开。

## Python 版

### 运行环境

- Python 3，仅依赖标准库（`argparse / base64 / hashlib / json / os / platform / shutil / subprocess / sys / tempfile / zlib / pathlib`）
- 可选：`pip install pywebview`，安装后优先使用真·桌面 WebView 窗口
- 未安装 pywebview 时，自动使用本机 Edge / Chrome 的独立窗口（`--app=`）模式，零额外依赖

### 启动

```bash
python calculator.py
```

常用参数：

```bash
python calculator.py --selftest              # 不启动窗口，运行内嵌资源自检
python calculator.py --export-html calculator.html  # 导出内嵌的原始 HTML
python calculator.py --backend browser       # 后端：auto / pywebview / app / browser
python calculator.py --theme white --size 1200x820
python calculator.py --reset                 # 清空历史/内存/设置等持久化数据
python calculator.py --keep-state            # 保留已有状态，写入原始 HTML
```

其他可选参数：`--pos x,y`（窗口位置）、`--cache 目录`（数据目录）、`--no-wait`（启动后立即返回）、`--chrome-arg`（追加浏览器参数，可多次使用）。

## 文件说明

| 文件 | 说明 |
|---|---|
| `calculator.html` | 独立网页版，浏览器直接打开，与内嵌版本字节级一致 |
| `calculator.py` | Python 启动器：内嵌 HTML、后端探测与窗口启动逻辑 |
| `LICENSE` | 专有版权声明（保留所有权利） |
| `.gitignore` | 排除 `__pycache__`、虚拟环境等 |

## 自检

提交前可运行 `python calculator.py --selftest`，校验内嵌 HTML 的大小、sha256 与关键功能标记是否完整；导出的 `calculator.html` 与内嵌版本 sha256 一致（`65f04558…`）。
