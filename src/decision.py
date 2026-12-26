"""Recompute outreach economics without a saved model or intervention labels."""
from pathlib import Path
import pandas as pd
import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score, brier_score_loss

NAMES = ['Highest churn risk', 'Highest revenue exposure', 'Retention economics']
ASSUMPTIONS = dict(budget=7200, capacity=80, contact_cost=95, margin=.74, horizon=12, discount=.12)


def evaluate(scores, effect=.18, **settings):
    cfg = ASSUMPTIONS | settings
    data = scores.copy()
    p, mrr = data.churn_probability, data.mrr_usd
    data['gross_exposure'] = p * mrr * cfg['horizon']
    discount = sum((1 + cfg['discount']) ** (-t/12) for t in range(1, cfg['horizon'] + 1))
    data['value'] = mrr * cfg['margin'] * discount
    data['potential'] = (data.actionable.astype(bool) & p.ge(.04)) * p * data.value
    data['net'] = effect * data.potential - cfg['contact_cost']
    slots = min(cfg['capacity'], int(cfg['budget'] // cfg['contact_cost']))
    rows, lists = [], {}
    for name, column in zip(NAMES, ['churn_probability', 'gross_exposure', 'net']):
        candidates = data[data.net.gt(0)] if name == NAMES[-1] else data
        chosen = candidates.sort_values([column, 'account_id'], ascending=[False, True]).head(slots)
        lists[name] = chosen
        spend = len(chosen) * cfg['contact_cost']
        potential = chosen.potential.sum()
        rows.append(dict(strategy=name, selected=len(chosen), cost=spend,
                        net=effect * potential - spend,
                        break_even=spend/potential if potential > 0 else np.nan,
                        gross_exposure=chosen.gross_exposure.sum(),
                        contribution=effect*potential))
    return pd.DataFrame(rows), lists


def metrics(pred):
    rows = []
    for method in ['Business rule', 'Logistic regression', 'Random forest']:
        rows.append({'method': method,
                     'average_precision': average_precision_score(pred.churn90, pred[method]),
                     'roc_auc': roc_auc_score(pred.churn90, pred[method]),
                     'brier': brier_score_loss(pred.churn90, pred[method]),
                     'mean_probability': pred[method].mean()})
    return pd.DataFrame(rows)


def locate_data():
    candidates = [Path('data'), Path('../data'), Path('/kaggle/input')]
    for candidate in candidates:
        if (candidate/'scoring/customer_risk_scores.csv').exists():
            return candidate
        if candidate.exists() and candidate == Path('/kaggle/input'):
            files = sorted(candidate.rglob('customer_risk_scores.csv'))
            if len(files) == 1 and files[0].parent.name == 'scoring':
                return files[0].parent.parent
    raise FileNotFoundError('Attach the matching dataset, or run from the repository root/notebooks folder.')
