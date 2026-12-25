<div align="center">

# 🚀 太空历史战机 · Jet Sejarah

**边打怪，边学历史！Tembak, jawab dan naik taraf!**

马来西亚小学五、六年级历史双语射击游戏

![Level](https://img.shields.io/badge/Tahun-5%20%26%206-ffd23f)
![Language](https://img.shields.io/badge/语言-华语%20%7C%20Melayu-4de1ff)
![Python](https://img.shields.io/badge/Python-Streamlit-ff4b4b)
![Game](https://img.shields.io/badge/Game-HTML5%20Canvas-5dff8f)

</div>

---

## 🎮 怎么玩 Cara Bermain

| 步骤 | 华语 | Bahasa Melayu |
|:---:|---|---|
| 🕹️ | 拖动手指、鼠标或按方向键移动 | Seret atau guna kekunci anak panah |
| 🔫 | 战机自动射击 | Jet menembak secara automatik |
| ❓ | 接住黄色胶囊回答题目 | Tangkap kapsul kuning untuk soalan |
| ✅ | 答对：选择一项升级 | Betul: pilih naik taraf |
| ❌ | 答错：取消最近一次升级 | Salah: turun taraf |
| 👾 | 每 5 波出现 Boss | Boss muncul setiap 5 gelombang |

## ⚡ 升级路线 Naik Taraf

| 🔫 增加炮管 | ⚡ 射速 | 💥 火力 |
|:---:|:---:|:---:|
| **🔷 穿透激光** | **🚀 追踪导弹** | **🌟 散射** |
| **🛸 僚机** | **🛡️ 护盾** | **❤️ 修复生命** |

## 🛠️ 本机运行

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

然后打开 `http://localhost:8501`

## 📝 修改题目

打开 `questions.xlsx` 的 **题库** 工作表，一行一道题：

1. 填写华语和马来语题目。
2. 填写选项（A、B 必填，C、D 可留空）。
3. 在黄色的 **正确答案** 栏填 `A`、`B`、`C` 或 `D`。
4. 保存后上传到 GitHub。

> ⚠️ 题目请由历史老师对照课本核对后再给学生使用。

## ☁️ 部署 Deploy

1. 登录 [share.streamlit.io](https://share.streamlit.io)
2. 点 **Create app**，选择 `Wiston0004/Time-Detective`
3. Branch 填 `main`，主文件填 `app.py`
4. 点 **Deploy** 🎉

## 📁 项目结构

```text
Time-Detective/
├── app.py               # Streamlit 入口，读取题库
├── time-detective.html  # 游戏本体
├── questions.xlsx       # 题库
├── requirements.txt     # Python 套件
└── README.md
```

<div align="center">

**Made with ❤️ by [Wiston0004](https://github.com/Wiston0004)**

</div>
