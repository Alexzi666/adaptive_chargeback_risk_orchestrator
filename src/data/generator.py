import numpy as np
import pandas as pd

def generate(n=3000):
    r=np.random.default_rng(42)
    return pd.DataFrame({'amount':r.gamma(2,80,n),'fraud_score':r.random(n),'channel_shift':r.random(n),'evidence_quality':r.random(n),'label':r.integers(0,2,n)})
