# moving-average-toolkit

이동평균선 기간 변환과 단순이동평균(SMA) 계산을 위한 작은 파이썬 도구입니다.

차트를 보다 보면 이런 질문이 반복됩니다.

- 5월선을 주봉으로 보면 몇 주선인가?
- 5년선은 몇 개월선인가?
- 지금 가격이 5월선에서 몇 % 떨어져 있는가(이격도)?

이 도구는 그 계산을 식과 함께 정확히 해줍니다. 외부 라이브러리 없이 파이썬 표준 라이브러리만 사용합니다.

## 설치

```bash
git clone https://github.com/gptyayan/moving-average-toolkit.git
cd moving-average-toolkit
pip install .
```

설치 없이 저장소 폴더에서 바로 실행할 수도 있습니다.

```bash
python -m ma_toolkit.cli convert 5 month week
```

## 사용법

### 기간 변환

```bash
$ ma-toolkit convert 5 month week
5 month = 21.6667 week

$ ma-toolkit convert 5 year month
5 year = 60.0000 month

$ ma-toolkit convert 5 month week --basis trading
5 month = 21.0000 week
```

변환 기준은 두 가지입니다.

- `calendar` (기본값): 1년 = 12개월 = 52주 = 365.25일
- `trading`: 1년 = 252거래일, 1주 = 5거래일, 1개월 = 21거래일

그래서 5월선은 달력 기준 21.6667주, 즉 주봉에서는 보통 22주선으로 대신 봅니다. 다만 완전히 같은 선은 아닙니다. 5월선은 월봉 종가 5개의 평균이고 22주선은 주봉 종가 22개의 평균이라, 값과 기울기가 조금씩 다릅니다.

### 5월선 계산

월봉 종가 CSV 파일(`date,close` 형식)에서 당월을 포함한 최근 5개월 평균을 계산합니다. 예를 들어 12월 중이라면 8월부터 12월까지의 종가 평균이며, 12월 값은 현재까지의 종가를 씁니다.

```bash
$ ma-toolkit monthly examples/monthly_closes.csv
5-month line = 5188.3100 (latest close 5241.5500, disparity +1.03%)
```

`--months` 옵션으로 개월 수를 바꿀 수 있습니다.

### SMA와 이격도

```bash
$ ma-toolkit sma examples/monthly_closes.csv --period 5
SMA5 = 5188.3100 (latest close 5241.5500)

$ ma-toolkit disparity 110 100
disparity = +10.00%
```

이격도는 `(가격 / 이동평균 - 1) x 100` 입니다. 양수면 가격이 이동평균 위에, 음수면 아래에 있습니다.

## 라이브러리로 사용

```python
from ma_toolkit import convert_period, monthly_line, disparity_rate

convert_period(5, "month", "week")          # 21.6666...
monthly_line([100, 110, 120, 130, 140])     # 120.0
disparity_rate(110, 100)                    # 10.0
```

## 테스트

```bash
python -m unittest discover -s tests
```

## 주의

이 도구는 계산 도구일 뿐, 투자 조언이 아닙니다. 이동평균선 해석과 투자 판단은 본인 책임입니다.

## 라이선스

MIT License. 자세한 내용은 [LICENSE](LICENSE) 파일을 보세요.

---

## English summary

A small, dependency-free Python toolkit for moving-average period
conversion (e.g. a 5-month line is 21.6667 weeks on a calendar basis,
usually drawn as a 22-week line) and simple moving average /
disparity-rate calculations, including the 5-month line convention of
averaging the most recent five monthly closes including the current,
still-forming month. MIT licensed. Not investment advice.
