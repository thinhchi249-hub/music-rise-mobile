# 国内外平台及榜单入口

每轮按平台检查下表。全国、世界、地区、流派和热门窗口均为不同榜单。优先读取官方榜或公开数据导出，受阻时用可查榜期和原始名次的同源镜像。镜像标注采集时间及原始平台，并与官网合计为一个来源。站点只有发现页、精选或个性化推荐时，将其用作曲目线索或制作证据。

| 范围 | 默认检查 | 取数口径 |
| --- | --- | --- |
| 中国流媒体 | 网易云、QQ 音乐、酷狗、酷我、汽水、咪咕 | 网易云用脚本取两榜。其余从[星愿分榜目录](https://xingyuan.beer/boards)进入 QQ、酷狗、酷我飙升榜及汽水热歌、新歌榜。汽水用同榜快照确认升幅。[咪咕乐库](https://music.migu.cn/v5/)查本地榜和原创作品，趋势用同榜可比期确认。 |
| 中国短视频与原创 | 抖音、B 站、腾讯音乐由你榜 | 查[抖音飙升榜](https://xingyuan.beer/board/douyin/douyin-music-rise)、[B 站音乐区排行](https://www.bilibili.com/v/popular/rank/music)、[腾讯音乐榜](https://chart.tencentmusic.com/)。B 站记录作品 BV 号、同帖流量与时间。由你榜按实际榜期对比。 |
| 国际流媒体与视频 | Spotify、Apple Music、YouTube Music | [Spotify Charts](https://charts.spotify.com/)查 Global Top Songs、Viral 和地区分榜，以榜单页面日期及[官方 UTC 口径](https://support.spotify.com/us/artists/article/understanding-spotify-charts/)为准。[Apple Music 全球日榜](https://music.apple.com/us/playlist/top-100-global/pl.d25f5d1181894928af76c85c967f8f31)与地区 Top Songs 分源。[YouTube Charts](https://charts.youtube.com/)按[榜单类型](https://support.google.com/youtubemusic/answer/9014376)分别对比 Top Songs、音乐视频和 Shorts，影片数与跨视频汇总曲目数分开。 |
| 国际流媒体与地区长尾 | Amazon Music、Deezer、iTunes、Anghami、Boomplay、Audiomack、JioSaavn、Gaana、TIDAL、Pandora、Last.fm | 从[公开分榜索引](https://musicrank.org/about)及[平台榜型索引](https://help.soundcharts.com/en/articles/3666608-how-do-charts-work-on-soundcharts)定位市场与原榜，优先读公开官榜或显示平台原始排名的镜像。另查 [TIDAL](https://soundcharts.com/en/charts/tidal/worldwide)、[Pandora](https://soundcharts.com/en/charts/pandora/global) 的公开分榜镜像，以及 [Last.fm 统计口径](https://musicmetrics.net/methodology/)。索引只说明入口或榜型时，继续核实当期榜单。 |
| 国际识曲与短视频 | Shazam、TikTok | [Shazam Viral](https://www.shazam.com/charts/viral/world)以识曲维度报告，和[普通 Top 200](https://www.shazam.com/charts/top-200/world)分开。[TikTok Trends](https://ads.tiktok.com/creative/creativeCenter/trends)查歌曲热门或 Breakout，按国家与页面窗口区分。动态页面缺数时检查其他可核榜期或原帖计数。 |
| 国际独立音乐 | SoundCloud、Bandcamp、Beatport | [SoundCloud Discover](https://soundcloud.com/discover)查可核的固定榜、曲目播放或互动变化。[Bandcamp Discover](https://bandcamp.com/discover)核对作者自发发行，只有固定 Best Selling 范围和可比榜期才报榜位变化。[Beatport Top 100](https://www.beatport.com/top-100)按曲目或同一类型分榜比较。 |
| 产业榜与本地音乐市场 | Billboard、Official Charts、Billboard Japan、Oricon、Melon、Circle Chart、KKBOX、LINE MUSIC | 从 [Billboard Global 200](https://ca.billboard.com/charts/billboard-global-200)、[英国单曲榜](https://www.officialcharts.com/charts/singles-chart/)、[Billboard Japan 含 Hot Shot Songs](https://www.billboard-japan.com/charts/)、[Oricon](https://www.oricon.co.jp/rank/index.php)取当期与上期。Melon、Circle Chart、KKBOX、LINE MUSIC 从官站或分榜索引找可比范围。周榜涨幅写周环比。对东南亚、拉美、中东、非洲、大洋洲同样检查各区公开原始分榜。 |
| AI 创作社区 | Suno、Udio、Mureka | [Suno Explore](https://suno.com/explore)、[Udio 社区](https://www.udio.com/)、[Mureka](https://www.mureka.ai/)先核实作品和创作来源。可读的固定范围趋势榜或同曲目两期公开互动才用于飙升判断，单次推荐位、精选或累计数只作线索。 |

## 市场覆盖和来源扩展

- 有世界榜先采世界榜。地区榜每轮覆盖中国大陆、港澳台、美国、加拿大、英国、欧陆、日本、韩国、印度、东南亚、拉美、中东、非洲和大洋洲。默认从各区可用市场取样，优先沿用上一期的国家和榜单范围。用户点名的平台或国家，以及候选歌曲开始上升的其他市场，也查同源分榜。地区样本与全球榜分别标注。
- Apple Music 各市场 Top Songs 可运行 `python3 "<本 Skill 目录>/scripts/collect_apple.py"`。支持以空格传入额外或替换的两字母 storefront 码。脚本读取 Apple 官方 RSS JSON，其名次属于该 storefront 的 Top Songs，和 Apple Music 全球播放列表分别保存。RSS 更新时间是 feed 时间。
- [星愿数据说明](https://xingyuan.beer/data)、[musicrank](https://musicrank.org/about)、[MusicMetrics](https://musicmetrics.net/)用于找可追溯的原平台分榜、市场和往期。聚合总分和榜单只用于找线索，不把其名次当平台榜位。
- 每轮记录平台、市场、榜单或指标、实际取到的范围、榜期、抓取时间和状态。需要渲染或登录时，先查公开镜像或当前可访问页面。付费、地区受限、无公开榜及本轮未覆盖各自标明。发现新的用户关注来源时，在后续运行中保存其确切榜名与范围。报告用已读平台和市场数描述覆盖面。
