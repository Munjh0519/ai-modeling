"""기준선(사람 규칙)과 비교할 모델들. 전처리는 Pipeline 안에서 Train으로만 fit."""
import numpy as np
from lightgbm import LGBMClassifier
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeClassifier
from xgboost import XGBClassifier

from config import BINARY_COLS, CATEGORICAL_COLS, NUMERIC_COLS, RANDOM_STATE


def human_rule_score(X):
    """사람 규칙: 위험 조건 하나마다 1점 (0~4점). 데이터로 튜닝하지 않음."""
    return (
        (X["cd40"] < 250).astype(int)      # 면역세포(CD4) 수가 낮음
        + (X["symptom"] == 1).astype(int)  # 이미 증상이 있음
        + (X["karnof"] < 90).astype(int)   # 일상 활동 능력 저하
        + (X["str2"] == 1).astype(int)     # 과거 항레트로바이러스 치료 경험
    ).to_numpy(dtype=float)


def _preprocessor(scale: bool):
    num = StandardScaler() if scale else "passthrough"
    return ColumnTransformer([
        ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_COLS),
        ("num", num, NUMERIC_COLS),
        ("bin", "passthrough", BINARY_COLS),
    ])


def make_models(y_train) -> dict:
    """양성 비율이 약 24%라 class_weight / scale_pos_weight로 균형을 맞춤."""
    spw = float((y_train == 0).sum() / (y_train == 1).sum())  # Train에서만 계산
    return {
        "LogisticRegression": Pipeline([
            ("prep", _preprocessor(scale=True)),
            ("model", LogisticRegression(max_iter=2000, class_weight="balanced",
                                         random_state=RANDOM_STATE)),
        ]),
        "DecisionTree": Pipeline([
            ("prep", _preprocessor(scale=False)),
            ("model", DecisionTreeClassifier(max_depth=4, class_weight="balanced",
                                             random_state=RANDOM_STATE)),
        ]),
        "RandomForest": Pipeline([
            ("prep", _preprocessor(scale=False)),
            ("model", RandomForestClassifier(n_estimators=300, min_samples_leaf=5,
                                             class_weight="balanced", n_jobs=-1,
                                             random_state=RANDOM_STATE)),
        ]),
        "XGBoost": Pipeline([
            ("prep", _preprocessor(scale=False)),
            ("model", XGBClassifier(n_estimators=300, max_depth=3, learning_rate=0.05,
                                    subsample=0.8, colsample_bytree=0.8,
                                    scale_pos_weight=spw, eval_metric="logloss",
                                    random_state=RANDOM_STATE, n_jobs=1)),
        ]),
        "LightGBM": Pipeline([
            ("prep", _preprocessor(scale=False)),
            ("model", LGBMClassifier(n_estimators=300, num_leaves=15, learning_rate=0.05,
                                     subsample=0.8, subsample_freq=1, colsample_bytree=0.8,
                                     class_weight="balanced", verbose=-1,
                                     random_state=RANDOM_STATE, n_jobs=1)),
        ]),
    }


def feature_names(fitted_pipeline) -> np.ndarray:
    return fitted_pipeline.named_steps["prep"].get_feature_names_out()
