# 微博热搜历史数据：每天存档，连同抖音、知乎、B 站、快手热榜，免费下载 CSV

**Daily archive of the hot search lists of Weibo, Douyin, Zhihu, Bilibili and Kuaishou, free to download.** [English](#english)

想知道某一天的微博热搜是什么、一个话题哪天上过榜、最高排第几、热度多少，在这里查。五个榜从 2026-10-17 起，一天不缺，每天凌晨自动加上前一天的。数据是公开的 CSV，**直接下载，不用注册，不用 Key**。

<!-- span:start -->
| 榜单 | 从哪天起 | 到哪天 | 天数 | 条数 | 下载 |
|---|---|---|---:|---:|---|
| 微博热搜 | 2026-10-17 | 2026-12-24 | 69 | 7,345 | [按月 CSV](data/weibo) · [2026-12](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/weibo/2026-12.csv) |
| 抖音热搜 | 2026-10-17 | 2026-12-24 | 69 | 5,193 | [按月 CSV](data/douyin) · [2026-12](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/douyin/2026-12.csv) |
| 知乎热榜 | 2026-10-17 | 2026-12-24 | 69 | 3,612 | [按月 CSV](data/zhihu) · [2026-12](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/zhihu/2026-12.csv) |
| B站热搜 | 2026-10-17 | 2026-12-24 | 69 | 5,171 | [按月 CSV](data/bilibili) · [2026-12](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/bilibili/2026-12.csv) |
| 快手热榜 | 2026-10-17 | 2026-12-24 | 69 | 6,833 | [按月 CSV](data/kuaishou) · [2026-12](https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/kuaishou/2026-12.csv) |
<!-- span:end -->

[查某一天](#怎么查某一天的热搜) · [昨天的榜](#昨天的榜) · [字段说明](#字段说明) · [现在的热榜](#要现在的热榜实时的) · [常见问题](#常见问题)

## 怎么查某一天的热搜

**一条命令**，装了 [uv](https://docs.astral.sh/uv/) 就能跑，不用下载代码，不用 Key：

```bash
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 2026-12-24                          # 那天的整张榜
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 --search 考研                       # 哪几天上过榜，最高第几，几点在榜
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 全部 --search AI --from 2026-12-18       # 五个榜一起查
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 全部 --from 2026-12-18 --csv 一周.csv    # 存成表格，Excel 直接打开
```

`--search 考研` 跑出来是这样：

```text
微博热搜
2026-12-07  最高第  9  年前出考研成绩  热度 454344  15:58
2026-12-10  最高第 26  考公女生想见考研男友他说再说  热度 251741  00:05–04:05
2026-12-12  最高第 35  六级阅读 比考研难  热度 206178  20:00
2026-12-19  最高第  1  考研政治  热度 3176170  11:57–20:00
2026-12-19  最高第  1  考研  热度 1090840  08:05–16:05
……
```

也可以 `pipx install https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz`，或者克隆仓库后 `python3 hot_search.py 微博 2026-12-24`。

**用 pandas**：

```python
import pandas as pd

url = "https://raw.githubusercontent.com/data-x-api/hot-search-archive/main/data/weibo/2026-12.csv"
weibo = pd.read_csv(url)
print(weibo[weibo.date == "2026-12-24"].head(10))                          # 某一天
print(weibo[weibo.topic.str.contains("考研")].sort_values("best_rank"))    # 某个词
```

**用 Excel 打开**：下载 CSV 后，在 Excel 里选“数据 → 自文本/CSV”，编码选 UTF-8。直接双击可能乱码；上面的 `--csv` 存出来的可以双击。

**交给 AI**：把这句话发给它：“读 https://github.com/data-x-api/hot-search-archive 的说明，查‘露营’这个词今年在五个榜上出现过哪几天，最高第几，列成表。”

## 昨天的榜

每个榜按最高热度取前 5 条，时政和事故类只在 CSV 里。

<!-- top:start -->
### 微博热搜，2026-12-24

| 话题 | 最高名次 | 最高热度 | 在榜时段（北京时间） |
|---|---:|---:|---|
| AI一天 人间一年 | 1 | 165 万 | 20:00 |
| Anthropic收书85万公斤 | 1 | 117 万 | 16:05 |
| 村驴麻辣烫商品下架 | 1 | 110 万 | 00:05 – 08:02 |
| 央视起底社保挂靠代缴 | 2 | 93.9 万 | 20:00 |
| 程序员被AI烤到0.74 | 1 | 93.7 万 | 00:05 – 08:02 |

[这个月每天的完整榜单](data/weibo/2026-12.csv)

### 抖音热搜，2026-12-24

| 话题 | 最高名次 | 最高热度 | 在榜时段（北京时间） |
|---|---:|---:|---|
| 今晚24时油价将下调 | 1 | 1212 万 | 15:59 – 23:59 |
| LPL联盟之夜 | 2 | 1190 万 | 00:05 – 04:05 |
| 人工智能从会答题走向能办事 | 3 | 1133 万 | 00:05 – 08:02 |
| 杜兰特率火箭大胜76人 | 2 | 1125 万 | 12:01 – 20:00 |
| 沙超杯决赛吉达国民vs利雅得胜利 | 4 | 1119 万 | 00:05 – 04:05 |

[这个月每天的完整榜单](data/douyin/2026-12.csv)

### 知乎热榜，2026-12-24

| 话题 | 最高名次 | 最高热度 | 在榜时段（北京时间） |
|---|---:|---:|---|
| 上海一大学生吐槽同学花200美金买AI会员一天做完8周作业，导致老师拉高评分标准，真的是AI的锅吗？ | 1 | 1909 万 | 12:05 – 16:05 |
| 成都市民捞鱼发现古钱币，官方呼吁捡拾市民主动上交，逾期将依法追究责任，对此，你怎么看？ | 1 | 982 万 | 00:05 – 08:05 |
| 为什么DeepSeek Harness 热门插件DSH Go作者被Github封号？有解决办法吗？ | 2 | 885 万 | 08:05 – 16:05 |
| 字节跳动23.32亿元上海再拿地，规划建筑面积超10万㎡，字节为何再布局上海？此番大动作释放哪些信号？ | 1 | 619 万 | 16:05 – 20:05 |
| 家长自责称孩子四个月大开始看手机，到四岁仍不会说话，已花 43 万干预治疗，真的是看手机太早导致的吗？ | 2 | 610 万 | 12:05 – 20:05 |

[这个月每天的完整榜单](data/zhihu/2026-12.csv)

### B站热搜，2026-12-24

| 话题 | 最高名次 | 最高热度 | 在榜时段（北京时间） |
|---|---:|---:|---|
| 沈腾斯内普与魁地奇比赛 | 1 | 1454 万 | 20:00 |
| 寒潮又来了 | 1 | 275 万 | 00:05 – 08:05 |
| AI集体结婚的真相是什么 | 2 | 214 万 | 20:00 |
| 多模态模型Hy4.1 flash开源 | 3 | 207 万 | 20:00 |
| 三国志王道天下公测视频 | 3 | 206 万 | 12:05 – 20:00 |

[这个月每天的完整榜单](data/bilibili/2026-12.csv)

### 快手热榜，2026-12-24

| 话题 | 最高名次 | 最高热度 | 在榜时段（北京时间） |
|---|---:|---:|---|
| 枝叶关情 | 1 | 1348 万 | 19:59 |
| 长津湖战役胜利76周年 | 1 | 1348 万 | 04:05 – 23:59 |
| 国内成品油价今日24时下调 | 2 | 1348 万 | 15:59 – 23:59 |
| 双节临近花市热气腾腾 | 3 | 1348 万 | 15:59 – 23:59 |
| 今年最大最圆超级月亮登场 | 4 | 1347 万 | 19:59 – 23:59 |

[这个月每天的完整榜单](data/kuaishou/2026-12.csv)
<!-- top:end -->

## 最近 7 天在榜最久的话题

<!-- longest:start -->
| 榜单 | 话题 | 被读到 | 上榜 | 最高名次 |
|---|---|---:|---:|---:|
| 微博热搜 | 考研 | 6 次 | 2 天 | 1 |
| 微博热搜 | 恋与深空 | 6 次 | 4 天 | 34 |
| 微博热搜 | 冬至 | 5 次 | 2 天 | 2 |
| 抖音热搜 | 冬至最想吃的饺子belike | 12 次 | 3 天 | 2 |
| 抖音热搜 | 年末聚会穿搭没有对手 | 11 次 | 3 天 | 2 |
| 抖音热搜 | 这届网友开始自己手搓春晚短片 | 11 次 | 2 天 | 7 |
| 知乎热榜 | 张水华在莆田马拉松赛再夺冠，已连续十周参赛，获7冠3亚，赛后坦言有点累，如何评价她的实力？ | 8 次 | 4 天 | 18 |
| 知乎热榜 | 为什么现在越来越少宣传老师这个职业是「园丁」「蜡烛」了？ | 7 次 | 3 天 | 4 |
| 知乎热榜 | 为什么有些人存款已经有50万了，买一杯20元的奶茶还是要犹豫半天？ | 7 次 | 3 天 | 7 |
| B站热搜 | chilichill原神再出神曲 | 14 次 | 3 天 | 12 |
| B站热搜 | 原神胡桃单曲嗷真最终版 | 13 次 | 3 天 | 16 |
| B站热搜 | 韩立被困血罗罩 | 12 次 | 3 天 | 2 |
| 快手热榜 | 涉喀什马鞍山两条文旅信息均不实 | 18 次 | 4 天 | 11 |
| 快手热榜 | 2026我的年度关键词 | 8 次 | 2 天 | 1 |
| 快手热榜 | 黑河现2米长百斤大鱼 | 8 次 | 2 天 | 19 |
<!-- longest:end -->

“被读到”是 7 天里读到它在榜上的次数，每 4 小时读一次，一天约 6 次。

## 字段说明

一个平台一个文件夹，一个月一个文件：`data/weibo/2026-12.csv`。同一天同一个话题一行。

| 字段 | 意思 |
|---|---|
| `date` | 哪一天，北京时间 |
| `topic` | 话题，和平台上写的一样 |
| `best_rank` | 那天读到的最高名次 |
| `peak_heat` | 那天读到的最高热度，各平台自己的算法，不同平台之间不能比大小；置顶的没有热度，是 0 或空 |
| `first_seen`、`last_seen` | 那天第一次和最后一次读到它在榜，北京时间 |
| `times_seen` | 那天读到它几次 |
| `readings` | 那天一共读了几次榜 |

| 平台 | 文件夹 | 一次能读到 |
|---|---|---|
| 微博热搜 | `weibo` | 约 50 条 |
| 抖音热搜 | `douyin` | 约 50 条 |
| 知乎热榜 | `zhihu` | 约 30 条 |
| B 站热搜 | `bilibili` | 约 50 条 |
| 快手热榜 | `kuaishou` | 约 50 条 |

每 4 小时读一次榜（北京时间 0、4、8、12、16、20 点左右），两次之间上去又下来的可能没记到。2026-12-02 及以前每天只存一张，`readings` 是 1。

## 要现在的热榜，实时的

存档只到昨天。要此刻的榜，用 [DataXAPI](https://dataxapi.com/zh/?ref=gh-hot-search-archive) 的接口，一次一整张榜：

```bash
export DATAXAPI_API_KEY=dx_...            # 免费拿：https://dataxapi.com/zh/signin/?button=gh-hot-search-archive
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 now           # $0.002 一次

curl "https://api.dataxapi.com/v1/weibo/trends/list" -H "Authorization: Bearer $DATAXAPI_API_KEY"
```

| 榜 | 接口 | 一次 |
|---|---|---:|
| 微博热搜 | [`weibo.trends.list`](https://dataxapi.com/zh/apis/weibo/trends/list/?ref=gh-hot-search-archive) | $0.002 |
| 抖音热榜 | [`douyin.trends.list`](https://dataxapi.com/zh/apis/douyin/trends/list/?ref=gh-hot-search-archive) | $0.002 |
| 知乎热榜 | [`zhihu.trends.list`](https://dataxapi.com/zh/apis/zhihu/trends/list/?ref=gh-hot-search-archive) | $0.002 |
| B 站热搜 | [`bilibili.trends.list`](https://dataxapi.com/zh/apis/bilibili/trends/list/?ref=gh-hot-search-archive) | $0.002 |
| 快手热榜 | [`kuaishou.trends.list`](https://dataxapi.com/zh/apis/kuaishou/trends/list/?ref=gh-hot-search-archive) | $0.002 |
| 小红书热点 | [`xiaohongshu.trends.list`](https://dataxapi.com/zh/apis/xiaohongshu/trends/list/?ref=gh-hot-search-archive) | $0.02 |

注册送 $0.10 试用，够取 50 次，不用绑卡；出错不收费。每小时取一次微博热搜，一个月约 $1.44。几个平台的榜合成一张表的脚本，看[这篇教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/hot-lists-to-one-table.md)。

## 常见问题

### 怎么看以前某一天的微博热搜？

微博自己只给现在的榜，不给往日的。2026-10-17 以后的，在这里按日期查，一条命令或直接下载那个月的 CSV。更早的这里没有。

### 一个话题上过几次热搜、最高第几，怎么查？

`uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive 微博 --search 关键词`，会列出每一天的最高名次、最高热度和在榜的时段。把“微博”换成“全部”，五个榜一起查。

### 数据准吗，和微博上看到的为什么不一样？

热搜几分钟一变，这里每 4 小时读一次，记的是读到的最高名次和最高热度，真实的最高点可能更高。要更密，用上面的接口自己定时取。

### 可以用在论文、报道、产品里吗？

可以，注明出处就行，例如：DataXAPI 热榜存档，https://github.com/data-x-api/hot-search-archive ，访问日期。代码是 MIT 许可证；话题文字来自各平台公开的榜单，权利归原平台和作者。

### 会一直更新吗？

每天凌晨自动提交前一天的数据，提交记录里能看到。发现缺了哪天，[提 issue](https://github.com/data-x-api/hot-search-archive/issues)。

## 相关

- [weibo-api](https://github.com/data-x-api/weibo-api)：微博搜索、评论、用户、热搜接口
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：盯关键词和同行账号，每天写成日报推到飞书、企业微信、钉钉
- [social-media-export](https://github.com/data-x-api/social-media-export)：按关键词把各平台的内容和评论导成 CSV

## English

The hot search lists of Weibo (微博热搜), Douyin (Chinese TikTok), Zhihu, Bilibili and Kuaishou, archived every day since 2026-10-17 as plain CSV: `data/<platform>/<month>.csv`. One row per topic per day, with its best rank, its peak heat, when it was first and last seen (Beijing time) and how often. The lists are read every four hours (once a day up to 2026-12-02), and the day before is added every night.

```bash
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive weibo 2026-12-24                # the whole list of a day, no key needed
uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive all --search AI --csv ai.csv    # every day a word was on any of the five lists
```

For the list as it is now, `uvx --from https://github.com/data-x-api/hot-search-archive/archive/refs/heads/main.tar.gz hot-search-archive weibo now` or `GET https://api.dataxapi.com/v1/weibo/trends/list`, $0.002 a call with a [DataXAPI key](https://dataxapi.com/signin/?button=gh-hot-search-archive) ($0.10 of free trial credit, 50 calls here, no card). Cite as: DataXAPI hot search archive, https://github.com/data-x-api/hot-search-archive. Code under MIT; the topics come from the platforms' public lists.
