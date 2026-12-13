# IWANTN 每日简报

[打开早刊](https://iwantn.deshengkong.com/) · [运行记录](https://github.com/fgzz12138/iwantn-daily/actions/workflows/daily.yml)

独立的公开出版仓库。新闻只读取公开 RSS 和原文。请勿提交工作聊天、真实现场数据、凭据或个人能力记录。

## 每日流程

GitHub Actions 在 Australia/Sydney 的 06:32 开始准备。07:21 与 08:17 补跑，已有当日文件就结束。网页按悉尼当地时间 08:00 展示当期。公开仓库在此之前可能已包含新稿。调度可能延迟，失败时继续展示已有内容。错过整天可在 Actions 用 Run workflow 补当日，勾选 dry 只测试，不发布。不要把自动重试当作按秒送达的保证。

- daily.py 挑选近七天的公开技术文章。按相关性和时效排序，对照最近 21 期标题和网址去重，核验原文可读性。最多两篇，每个来源最多一篇。
- engine.sh 在标准 Linux runner 上启动本次任务专用的 llama.cpp 和 Qwen3-4B-Instruct-2507 Q4_K_M。固定版本与 SHA-256，缓存模型。无付费推理 API，未存储主机口令。权重来源见 [Unsloth](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF)，推理程序见 [llama.cpp](https://github.com/ggml-org/llama.cpp)。
- 自动检查来源域名、日期、字段、部分数字和易误导措辞。摘要可能存在错误，现场判断请查原文和现场文档。首期中文经过人工校订。
- lessons.py 存放轮换练习。示例仅供阅读，页面不连接设备。第 002 期沿用独立的 BMC / SSH 教学案例。后续每天随新闻带出一组练习，循环时切换首个情境。
- editions/ 按日期归档，feed.json 保存日期索引及最近三期。只有校验成功才一起提交。站点仅读取 JSON，用文本节点呈现生成内容。收藏、主题和最近数据只存在当前浏览器。

## 校验和更新

使用 Python 3.12，Windows 的 Python 若缺 IANA 数据请在隔离环境安装 tzdata。运行 `python -m unittest -v`。手动修改旧期须同步校对对应的 feed.json 条目。

`python build.py` 根据 issue002.html、首期数据和 reader.js 生成 index.html。仅当页面代码改变时，将新 index.html 发布到 IWANTN 子域名目录。保留旧站原有 assets 和 mark.svg，它们承载第 001 期、SOP 和个人能力页。日常内容更新无需登录主机。修改选题用 daily.py，调整演练用 lessons.py。发布页面后检查首页、往期、#sop 和 #skills。
