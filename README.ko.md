<p align="center"><img src="assets/hero.ko.png" alt="한 줄로 Origin 스타일 그래프. 한 번의 호출로 rcParams 33개 적용, 실측." width="100%"></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-191919?style=flat-square" alt="MIT"></a>
  <img src="https://img.shields.io/badge/python-3.9%2B-338ced?style=flat-square" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/tests-9_passing-00a888?style=flat-square" alt="테스트 9개 통과">
  <img src="https://img.shields.io/badge/matplotlib-3.5%2B-e76624?style=flat-square" alt="matplotlib 3.5+">
</p>

<h1 align="center">📈 matplotlib 설정 33개를 한 줄로:<br>논문용 Origin 느낌 그래프.</h1>

<h3 align="center">`import originstyle; originstyle.use()` 한 번이면 테두리 상자, 안쪽 눈금, Arial, 인쇄용 크기가 적용되고, `check()`가 논문 심사에서 지적받을 실수를 찾아 줘요.<br>합성 예제 그래프 4개로 matplotlib 3.11.2에서 쟀어요.</h3>

<br>

<table align="center"><tr>
<td align="center" width="33%"><h2>⌨️ 33 → 2</h2><b>설정 코드 줄 수</b><br><sub>기본값과 다른 rcParams가 33개예요. 직접 쓰면 33줄, 이 패키지는 <code>import</code> + <code>use()</code> 2줄</sub></td>
<td align="center" width="33%"><h2>🔍 4 / 4</h2><b><code>check()</code>가 잡은 심은 문제</b><br><sub>작은 글자, 단위 없음, 무지개 색, 얇은 선 (총 18건)</sub></td>
<td align="center" width="33%"><h2>⏱️ 6.2 ms</h2><b>import + 적용 중앙값</b><br><sub>새 인터프리터 15번, 범위 4.7–13.9 ms</sub></td>
</tr></table>

<p align="center"><a href="#-설치">🚀 설치</a> · <a href="#-결과">📊 결과</a> · <a href="#%EF%B8%8F-동작-방식">⚙️ 동작 방식</a> · <a href="README.md">🇺🇸 English</a></p>

<p align="center"><img src="assets/gallery.gif" alt="예제 갤러리: 적층 XRD, UV-Vis, I-V, Tauc plot, 오차 막대 막대그래프" width="88%"></p>

## 전후 비교

<p align="center"><img src="assets/before-after.ko.png" alt="전후 비교" width="100%"></p>

같은 합성 데이터 그래프 4개를 기본 matplotlib(왼쪽)과 `originstyle.use()` 적용 후(오른쪽)로 3.3 in 단 폭에 그렸어요. `python analysis/bench.py && python analysis/before_after.py`로 다시 만들어요.

## 🤔 왜 만들었나요

matplotlib 기본 그래프는 웹용 그림처럼 보여요. 논문 저널은 테두리 상자, 안쪽 눈금, 3.3 in 폭에서도 읽히는 작은 산세리프 글자, 600 dpi 파일을 원해요. 이걸 직접 하려면 프로젝트마다 `rcParams` 묶음을 복사해야 해요. `originstyle`은 그 묶음이고, Origin 쓰던 사람이 아쉬워하는 기능(적층 패널, 끊긴 축, `(a)` 라벨)과 반려 사유가 되는 실수를 찾아 주는 검사를 더했어요.

| 호출 | 하는 일 |
|---|---|
| `originstyle.use(column="single")` | 스타일 적용. `"single"` = 3.3 in, `"double"` = 6.9 in. import 뒤에는 `plt.style.use("origin")`도 돼요 |
| `stack(axes)` | XRD처럼 x축을 공유하고 틈 없이 쌓은 패널 |
| `break_axis(ax, (0, 3), (7, 10))` | 사선 표시가 있는 x축 끊기(선 그래프만 복사) |
| `inset(ax, [0.5, 0.5, 0.4, 0.4], xlim, ylim)` | 확대 inset과 표시 상자 |
| `label_panels(axes)` | 패널 왼쪽 위에 굵은 **(a)** **(b)** |
| `double_y(ax, "Temperature (K)", colors=...)` | 두 번째 y축, [한계](#%EF%B8%8F-한계) 참고 |
| `export(fig, "fig1")` | png, pdf, svg, tiff를 600 dpi로 저장 |
| `check(fig, width=3.3)` | 최종 크기에서 7 pt 미만 글자, 단위 없는 축 라벨, 무지개 컬러맵, 0.5 pt 미만 선을 표시 |

## 🚀 설치

<p align="center"><img src="assets/terminal.gif" alt="pip install, use(), 예제 실행, 테스트를 실제 출력으로 보여 주는 터미널" width="88%"></p>

```sh
pip install git+https://github.com/Cray5TP/mpl-origin-style
```

```python
import matplotlib.pyplot as plt
import originstyle

originstyle.use("single")
fig, ax = plt.subplots()
ax.plot([0, 1, 2], [0, 1, 4])
ax.set(xlabel="Time (s)", ylabel="Signal (V)")
originstyle.check(fig)            # 문제를 출력하고 목록을 돌려줘요
originstyle.export(fig, "fig1")   # fig1.png / .pdf / .svg / .tiff
```

합성 데이터로 만든 실행 예제는 [examples/](examples/)에 있어요: `xrd.py`, `uvvis.py`, `iv.py`, `tauc.py`, `bars.py`.

## 📊 결과

Windows 11 PC 한 대, Python 3.12.8, matplotlib 3.11.2, 2026-12-13에 쟀어요. 명령은 `python analysis/bench.py`(수치는 [analysis/results.json](analysis/results.json)), 그림은 `python analysis/figures.py`로 만들어요.

- **rcParams 33개**가 `use()` 뒤에 기본값과 달라져요. 직접 쓰면 33줄, 패키지를 쓰면 2줄이에요.
- 일부러 망가뜨린 그림에서 심어 둔 문제 **4개 중 4개**를 잡았어요(5 pt 글자, 단위 없는 라벨, `jet` 컬러맵, 0.2 pt 선). 총 18건이에요.
- **기본 matplotlib을 3.3 in 폭으로 줄이면** 예제 4개가 모두 걸려요(총 73건, 대부분 5.2 pt 글자). 같은 그래프를 `originstyle`로 그리면 0건이에요.
- 패키지 import와 스타일 적용은 중앙값 **6.2 ms**예요(matplotlib는 이미 import한 상태).

<table><tr>
<td width="50%"><img src="assets/fig1-check-issues.ko.png" alt="그림 1 check 이슈"><br><sub><b>그림 1</b> 그래프별 <code>check(width=3.3)</code> 이슈 수: 기본 matplotlib 16–20건, originstyle 0건.</sub></td>
<td width="50%"><img src="assets/fig2-bad-figure.ko.png" alt="그림 2 문제 그림"><br><sub><b>그림 2</b> 망가뜨린 그림에서 4가지 유형을 모두 찾음(글자 14, 단위 2, 선 1, 컬러맵 1).</sub></td>
</tr><tr>
<td><img src="assets/fig3-lines.ko.png" alt="그림 3 코드 줄 수"><br><sub><b>그림 3</b> 설정 줄 수: 직접 33줄, originstyle 2줄.</sub></td>
<td><img src="assets/fig4-time.ko.png" alt="그림 4 import 시간"><br><sub><b>그림 4</b> 새 인터프리터 15번의 import + <code>use()</code> 시간, 중앙값 6.2 ms.</sub></td>
</tr></table>

이 그림들도 `originstyle`로 그렸어요. 예제 데이터는 전부 합성이에요.

## ⚙️ 동작 방식

- **스타일 파일 하나.** [originstyle/origin.mplstyle](originstyle/origin.mplstyle)은 평범한 matplotlib 스타일 시트예요. `use()`가 읽어 오고, 패키지를 import하면 이름 `origin`도 등록돼요. import 없이 `plt.style.use("originstyle.origin")`도 돼요.
- **글꼴.** Arial, Helvetica, Liberation Sans, DejaVu Sans 순서예요. PDF/PS는 TrueType으로 넣어 글자를 편집할 수 있고, SVG는 글자를 글자로 둬요.
- **색.** 검정, 빨강, 파랑, 초록, 자홍, 남색, 올리브, 주황, 청록, 갈색 순서예요(`originstyle.CYCLE`).
- **`check()`** 는 그림을 그려 본 뒤 요소를 훑어요. 크기는 `width / 그림 폭`으로 환산하니, 6.9 in 그림을 3.3 in로 인쇄하면 3.3 in 기준으로 판단해요. 기본값은 글자 7 pt, 선 0.5 pt예요. 축 라벨에 `(` 또는 `[`가 있으면 단위가 있다고 봐요.

## ⚠️ 한계

- **이중 y축은 오해를 불러요.** 한 그림에 축 두 개를 쓰면 아무 두 곡선이나 상관있어 보이게 만들 수 있어요. `double_y`는 축 색만 맞춰 줘요. 곡선이 확실히 떨어져 있을 때만 쓰고, 가능하면 패널 두 개를 권해요.
- Origin 복제가 아니라 닮은 스타일이에요. 색, 눈금 길이, 간격은 제가 근사한 값이에요.
- `break_axis`와 `inset`은 선 그래프만 복사해요(막대·이미지 제외). `break_axis`는 x축만 끊어요.
- `check()`는 휴리스틱이에요. 작은 inset과 범주형 축은 단위 검사에서 빼고, `turbo`는 허용하며, 저널별 규정은 몰라요. 투고 규정을 꼭 확인하세요.
- Arial은 포함하지 않았어요. 없으면(리눅스) Liberation Sans나 DejaVu Sans가 쓰이는데 폭이 조금 넓어요.
- 한 대의 PC(Windows, matplotlib 3.11.2)에서만 시험했어요. 패키지는 matplotlib 3.5 이상을 선언하지만 이전 버전은 돌려 보지 않았어요.

## ⭐ 도움이 됐다면

저장소에 별을 눌러 주시고, 다음에 원하는 저널 스타일을 알려 주세요.

## 📄 라이선스

MIT
