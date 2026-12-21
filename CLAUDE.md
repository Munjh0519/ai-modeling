# CLAUDE.md — AIDS 임상시험(ACTG 175) 사망 예측 프로젝트

## 프로젝트
- 데이터: UCI AIDS Clinical Trials Group Study 175 (id=890), 원본은 data/aids_raw.csv
- 과제: 이진 분류, 정답 열은 `cid` (1 = 사망/실패, 0 = 관찰 종료)
- 환경: 프로젝트 루트의 .venv, 패키지는 requirements.txt

## 꼭 지킬 규칙
1. 데이터는 Train / Valid / Test로 나눈다 (stratify=cid, random_state=42).
2. Test는 최종 모델을 고른 뒤 딱 한 번만 쓴다. 그 전엔 절대 Test 점수를 계산하지 않는다.
3. 전처리 기준값(평균, 표준편차, 인코딩 등)은 Train에서만 구한다. Pipeline을 쓴다.
4. 누수 열은 특성에서 뺀다:
   - `time` (실패/관찰 종료까지 걸린 시간 → 정답 정보)
   - `cd420`, `cd820` (20주차 측정값 → 예측 시점에 없음)
   - `offtrt` (96주 전 치료 중단 여부 → 치료 시작 후 정보)
   - `pidnum` (환자 ID)
   - 그 밖에 `zprior`(모든 값이 1인 상수), `treat`(`trt`와 중복)도 뺀다.
5. 민감 열(`race`, `gender`, `homo`)은 기본적으로 뺀다. 넣는 실험을 하면 따로 표시한다.
6. 모델 비교는 같은 Valid로 채점하고 results/scoreboard.csv에 기록한다. 로지스틱 회귀는 반드시 포함한다.
7. 모든 무작위성은 random_state=42로 고정한다. README대로 실행하면 같은 숫자가 나와야 한다.

## 코드 구조
- 열 구분과 시드는 src/config.py 한 곳에서만 고친다.
- 전체 실험은 notebooks/main.ipynb (Run All로 재현).

## 작업 방식
- 실험을 돌리기 전에 내가 ai_log.md에 예상을 적을 때까지 기다린다.
- 사람 규칙 기준선, 문제 정의, 최종 모델 선택, 해석은 내가 직접 한다. 제안만 하고 결정하지 않는다.
- 그래프는 results/에 png로 저장한다.
- 숫자를 보고할 때는 어떤 코드로 계산했는지 함께 알려준다.
