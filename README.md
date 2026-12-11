# 東北大学土木系院試 tohoku civil graduate exam

## Overview
東北大学 土木系 大学院試験の問題と解答を順次作成します。\
作成しているものは次の通りです。

- 📄[基礎科目 (basic.pdf)](./basic.pdf)
- 📄[専門科目 (specialized.pdf)](./specialized.pdf)
- 📄[小論文 (essay.pdf)](./essay.pdf)（解答は作成しません。）
- 📄[補足 (supplement.pdf)](./supplement.pdf)
- 📂[過去問 (PastExamPapers/)](./PastExamPapers/)

> [!NOTE]
> 次の場合は気軽に連絡ください
> - 議論が不十分な点や計算の誤り，別解が見つかった場合
> - 先輩などの答案を提供できる場合
> - 他の年の問題を提供できる場合  
> - 解決していない問題を一緒に解いてくれる場合  
> - GitHubやLaTeX(LuaLaTeX)を用いた編集に参加できる場合
> - その他疑問点や要望がある場合

[作成者](https://github.com/suzuyuyuyu)と協力者が社会基盤および都市シスなので水環境系の解答は（今のところ）ありません。\
また、基礎数学も微分積分、線形代数のみです。

## 収録範囲
- 基礎科目：2000〜2026年の微分積分と線形代数（2015春は問題が手元にありません）
- 専門科目：2019〜2023年の一部の問題のみ（解答はありません）
- 小論文：2005〜2026年の問題のみ（2000〜2004、2014春、2015春はありません）
- 補足：解答で使う定理や解法のまとめ

試験問題そのものに誤りがあると考えられる箇所は、問題文を原文のまま載せ、直後の「問題文の修正」で修正内容と理由を示しています。

## ファイル構成
`src`フォルダ内のファイルはpdfを作成するためのものなので直接関係ありません。\
`.gitignore`も直接関係ありません。

- `basic.tex`, `specialized.tex`, `essay.tex`, `supplement.tex`：各pdfの本体
- `src/basic_2023_autumn.tex`など：年度ごとの問題と解答（`科目_年_季節.tex`）
- `src/fig/`：図。図示の問題の図は`src/fig/draw/*.py`（matplotlib、書式は paperplot）で作成し、`src/fig/basic/*.pdf`を読み込んでいます。

pdfはLuaLaTeXで作成します（例：`latexmk -lualatex basic.tex`）。

## Licence
ここで作成した解答の使用については
[CC BY-NC-SA 4.0 DEED](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ja)
に従ってください。  
ただし，試験問題の著作権は作成した先生方にあります。
