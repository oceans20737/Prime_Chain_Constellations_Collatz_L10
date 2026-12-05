# **A Length-10 Prime Chain under the Collatz Map:**
# **2-adic Parametrization and Multiplicative-Order Sieving**

**Hiroshi Harada - December 5, 2026** 

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

---

## **概要（Overview）**

本リポジトリは、Collatz写像の反復によって生成される **長さ10の素数連鎖（$L_{10}$）** の発見に関する研究レポート、検証コード、および可視化スクリプトを公開するものである。

$$f(x) = \frac{3x + 1}{2}$$

初期値を2-adicパラメータ $k = 11$ を用いて $x_0 = m \cdot 2^{11} - 1$ と表現し、法 $q$ における公比 $3 \cdot 2^{-1} \pmod{q}$ の乗法位数に基づく中国剰余定理（CRT）篩を構成することで探索空間を圧縮し、$10^{14}$ 領域において以下の長さ10の素数連鎖を発見・検証した。

- **基底（Base）:** $m = 52,832,405,934 = 2 \times 3^2 \times 7^4 \times 11^2 \times 10,103$

- **初項（Initial Prime）:** $x_0 = 108,200,767,352,831$

- **終端素数（Last Confirmed Prime）:** $x_9 = 4,159,600,983,995,687$

- **終了項（Termination Term）:** $x_{10} = 6,239,401,475,993,531 = 23 \times 163 \times 347 \times 4,796,208,077$

第11項 $x_{10}$ が $23$ で割り切れる現象は、法 $23$ における乗法位数 $\operatorname{ord}_{23}(3/2) = 11$ の周期構造と整合している。

---

## **ファイル構成（Repository Contents）**

- `REPORT_EN.pdf` / `REPORT_JP.pdf` : 研究レポート（英語版・日本語版）

- `figure_01_l10_constellation.png` : 発見された $L_{10}$ 素数連鎖の対数極座標プロット（300 dpi）

- `code_01_collatz_prime_chain_explorer.py` : 乗法位数およびCRT篩を用いた探索スクリプト

- `code_02_collatz_prime_chain_verifier.py` : $L_{10}$ 連鎖の全項素数判定、基底 $m$ の素因数分解、および $x_{10}$ の終了条件検証スクリプト

- `code_03_collatz_prime_chain_constellation.py` : 対数らせん空間上の素数星座（Figure 1）描画スクリプト

- `README_EN.md` / `README_JP.md` : リポジトリ説明書（英語版・日本語版）

---

## **素数連鎖星座（Prime Chain Constellation）**

![Collatz Prime Constellation L10](figure_01_l10_constellation.png)

**Figure 1. Polar logarithmic visualization of the discovered Length-10 Collatz prime chain.**

---

## **実行環境と使用方法（Requirements & Usage）**

### **必要ライブラリ**
Python 3.9 以上および以下のパッケージを使用する。

```bash
pip install numpy matplotlib sympy
```

---

## **ライセンス (License)**

* **Python Source Code:** MIT License
* **Research Documents:** CC BY 4.0

Copyright (c) 2026 Hiroshi Harada

---
