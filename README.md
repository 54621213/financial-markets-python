# 美国国债收益率与久期风险

[阅读报告与全部 4 张图表](https://54621213.github.io/financial-markets-python/) · [作品集](https://54621213.github.io/portfolio/)

## 利率突然上升，久期如何影响价格？

[Python 分析脚本](analysis.py) 处理 2000 年初至 2026 年 12 月 17 日的 6,743 个有效观测。63 个交易日内最大上行 150 个基点。按修正久期 7 年进行一阶估算，价格约下跌 10.5%。估算忽略凸性、票息和持仓变化。

![63 个交易日利率变化](charts/03_rate_shocks.png)

数据来自 [美联储理事会，经 FRED 提供的 DGS10](https://fred.stlouisfed.org/series/DGS10)。滚动窗口有重叠，收益率变化不能直接作为债券总回报。

## 复现分析

使用 Python 3.10 或更新版本，在仓库根目录运行以下命令。

```sh
python -m pip install -r requirements.txt
python download_data.py
python analysis.py
```

原始数据写入 `data/raw/`，生成的表格、图表与 SQLite 数据库保存在 `outputs/`。分析期固定为 2000-01-01 至 2026-12-17。运行后可在 `outputs/daily_risk_metrics.csv` 中核对逐日变动。

网页展示 `charts/` 中的分析快照。更新报告时，请先核对结果再替换图表。绘图需安装中文字体，数据源修订可能影响复现结果。
