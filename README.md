# AIDS 임상시험(ACTG 175) 사망 위험 예측

등록 시점 정보만으로 사망 위험이 높은 환자를 골라, 예산(상위 20%) 안에서 집중 관리 대상을 정하는 이진 분류 프로젝트.

- 데이터: UCI Machine Learning Repository, *AIDS Clinical Trials Group Study 175* (id=890), Hammer et al. (1996)
- 정답: `cid` (1 = 사망/실패, 0 = 관찰 종료), 양성 비율 24.4%
- 1순위 지표: Recall@K (K = 상위 20%)

## 재현 방법 (macOS, Python 3.11)
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python src/load_data.py                     # data/aids_raw.csv 다운로드
jupyter nbconvert --to notebook --execute --inplace notebooks/main.ipynb
```
VS Code에서는 `notebooks/main.ipynb`를 열고 커널을 `.venv`로 고른 뒤 **Run All**.
SSL 인증서 에러가 나면: `"/Applications/Python 3.11/Install Certificates.command"`

## 폴더 구조
```
data/        aids_raw.csv, train/valid/test.csv (분할 결과)
src/         config.py(열 구분·시드), data.py(분할), metrics.py(지표), models.py(규칙·모델)
notebooks/   main.ipynb — 전체 실험
results/     scoreboard.csv, summary.json, wrong_cases.csv, 그래프 png
```

## 주요 결정
- 분할: Train 60% / Valid 20% / Test 20%, `cid` 기준 층화, `random_state=42`
- 제외한 열
  - 누수: `time`, `cd420`, `cd820`, `offtrt` (등록 시점에 알 수 없음)
  - 민감 정보: `race`, `gender`, `homo`
  - 무의미: `zprior`(상수), `treat`(`trt`와 중복)
- 전처리(원-핫, 표준화)는 Pipeline 안에서 Train으로만 fit
- 최종 모델·임계값은 Valid에서 정하고 Test는 한 번만 사용
