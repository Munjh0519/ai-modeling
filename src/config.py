"""프로젝트 공통 설정: 경로, 열 구분, 무작위 시드, 예산 K."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"
RAW_CSV = DATA_DIR / "aids_raw.csv"

RANDOM_STATE = 42
TARGET = "cid"          # 1 = 사망(실패), 0 = 관찰 종료
K_FRAC = 0.20           # 예산: 상위 20%만 집중 관리

# 예측 시점(등록 시점)에 알 수 없거나 정답을 알려주는 열 → 누수라서 제외
LEAKAGE_COLS = [
    "time",    # 실패/관찰 종료까지 걸린 시간
    "cd420",   # 20주차 CD4 → 등록 시점엔 없음
    "cd820",   # 20주차 CD8 → 등록 시점엔 없음
    "offtrt",  # 96주 전 치료 중단 여부 → 치료 시작 후 정보
]
# 민감 정보 → 공정성 때문에 제외
SENSITIVE_COLS = ["race", "gender", "homo"]
# 정보가 없거나 중복이라 제외
USELESS_COLS = [
    "zprior",  # 모든 행이 1 (상수)
    "treat",   # trt(치료군 4개)를 2개로 줄인 열 → 중복
]

CATEGORICAL_COLS = ["trt", "strat"]   # 원-핫 인코딩
NUMERIC_COLS = ["age", "wtkg", "karnof", "preanti", "cd40", "cd80"]
BINARY_COLS = ["hemo", "drugs", "oprior", "z30", "str2", "symptom"]
FEATURES = CATEGORICAL_COLS + NUMERIC_COLS + BINARY_COLS
