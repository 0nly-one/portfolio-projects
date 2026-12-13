# 计算器 · Windows 11 风格复刻（Calculator PRO）

一个自包含的桌面计算器：界面 HTML 经 zlib 压缩后内嵌在单个 Python 文件中，运行时交给浏览器/WebView 内核渲染，界面、配色、动画与绘图能力与网页版保持一致。

## 功能

- 三态主题切换、窗口缩放、绘图、6 个扩展模式、命令面板
- 计算历史、内存、设置、汇率由 HTML 自身的 localStorage 持久化
- 三种渲染后端，自动探测选择，也可手动指定

## 运行环境

- Python 3，仅依赖标准库（`argparse / base64 / hashlib / json / os / platform / shutil / subprocess / sys / tempfile / zlib / pathlib`）
- 可选：`pip install pywebview`，安装后优先使用真·桌面 WebView 窗口
- 未安装 pywebview 时，自动使用本机 Edge / Chrome 的独立窗口（`--app=`）模式，零额外依赖

## 运行方式

在本目录下执行：

```bash
python calculator.py
```

常用参数：

```bash
python calculator.py --selftest              # 不启动窗口，运行内嵌资源自检
python calculator.py --export-html out.html  # 导出内嵌的原始 HTML
python calculator.py --backend browser       # 后端：auto / pywebview / app / browser
python calculator.py --theme white --size 1200x820
python calculator.py --reset                 # 清空历史/内存/设置等持久化数据
python calculator.py --keep-state            # 保留已有状态，写入原始 HTML
```

其他可选参数：`--pos x,y`（窗口位置）、`--cache 目录`（数据目录）、`--no-wait`（启动后立即返回）、`--chrome-arg`（追加浏览器参数，可多次使用）。

## 文件说明

| 文件 | 说明 |
|---|---|
| `calculator.py` | 全部源码：内嵌 HTML、后端探测与窗口启动逻辑 |
| `.gitignore` | 排除 `__pycache__`、虚拟环境等 |

## 自检

提交前可运行 `python calculator.py --selftest`，校验内嵌 HTML 的大小、sha256 与关键功能标记是否完整。
