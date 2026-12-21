"""평가 지표: 예산 K 기반 지표 + 일반 분류 지표."""
import numpy as np
from sklearn.metrics import f1_score, precision_score, recall_score, roc_auc_score

from config import K_FRAC


def k_size(n: int, k_frac: float = K_FRAC) -> int:
    return int(round(n * k_frac))


def top_k_hits(y_true, scores, k_frac: float = K_FRAC) -> int:
    """점수 상위 K명 안에 들어간 실제 양성 수."""
    y_true = np.asarray(y_true)
    k = k_size(len(y_true), k_frac)
    order = np.argsort(-np.asarray(scores), kind="stable")
    return int(y_true[order[:k]].sum())


def recall_at_k(y_true, scores, k_frac: float = K_FRAC) -> float:
    return top_k_hits(y_true, scores, k_frac) / int(np.sum(y_true))


def precision_at_k(y_true, scores, k_frac: float = K_FRAC) -> float:
    return top_k_hits(y_true, scores, k_frac) / k_size(len(y_true), k_frac)


def lift_at_k(y_true, scores, k_frac: float = K_FRAC) -> float:
    """무작위로 K명을 골랐을 때 대비 몇 배인가."""
    return precision_at_k(y_true, scores, k_frac) / float(np.mean(y_true))


def evaluate(y_true, scores, threshold: float = 0.5) -> dict:
    y_pred = (np.asarray(scores) >= threshold).astype(int)
    return {
        "precision": precision_score(y_true, y_pred, zero_division=0),
        "recall": recall_score(y_true, y_pred, zero_division=0),
        "f1": f1_score(y_true, y_pred, zero_division=0),
        "auc": roc_auc_score(y_true, scores),
        "recall_at_k": recall_at_k(y_true, scores),
        "precision_at_k": precision_at_k(y_true, scores),
        "hits_at_k": top_k_hits(y_true, scores),
    }
