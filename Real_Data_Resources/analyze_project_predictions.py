"""Analyze deidentified paired predictions without fitting or selecting a model.

Run:
  python analyze_project_predictions.py predictions.csv --reference A --intervention B \
      --threshold 0.5 --partition test --out project_analysis

Required CSV columns: run_id, arm, seed, id, group, label, score, partition.
The threshold must come from the approved protocol, never this analysis's test results.
"""
from pathlib import Path
import argparse, json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, roc_auc_score, average_precision_score

def metrics(labels, scores, threshold):
    tn,fp,fn,tp=confusion_matrix(labels,scores>=threshold,labels=[0,1]).ravel()
    def divide(a,b): return float(a/b) if b else None
    f1p=divide(2*tp,2*tp+fp+fn)
    f1n=divide(2*tn,2*tn+fp+fn)
    return dict(tp=int(tp),tn=int(tn),fp=int(fp),fn=int(fn),
        accuracy=divide(tp+tn,len(labels)),sensitivity=divide(tp,tp+fn),specificity=divide(tn,tn+fp),
        precision=divide(tp,tp+fp),positive_f1=f1p,
        macro_f1=(f1p+f1n)/2 if f1p is not None and f1n is not None else None,
        auroc=float(roc_auc_score(labels,scores)) if len(np.unique(labels))==2 else None,
        average_precision=float(average_precision_score(labels,scores)) if np.any(labels==1) else None,
        brier=float(np.mean((scores-labels)**2)))

def analyze(path, reference, intervention, threshold, partition, output, repetitions=2000, seed=2026):
    frame=pd.read_csv(path,dtype={'run_id':str,'arm':str,'seed':str,'id':str,'group':str,'partition':str})
    required={'run_id','arm','seed','id','group','label','score','partition'}
    if not required.issubset(frame.columns): raise ValueError('Missing columns: '+', '.join(sorted(required-set(frame.columns))))
    if frame[list(required)].isna().any().any(): raise ValueError('Missing identifiers, labels or scores.')
    if frame.duplicated(['run_id','partition','id']).any(): raise ValueError('Duplicate run/partition/ID prediction.')
    if not frame.label.isin([0,1]).all(): raise ValueError('This analyzer requires binary labels 0/1.')
    if not np.isfinite(frame.score).all() or not frame.score.between(0,1).all(): raise ValueError('Scores must be finite in [0,1].')
    if frame.groupby('group').partition.nunique().max()>1: raise ValueError('A group crosses partitions; audit grouping before analysis.')
    if frame.groupby('id').label.nunique().max()>1 or frame.groupby('id').group.nunique().max()>1:
        raise ValueError('Labels or group identity differ for the same ID.')
    if frame.groupby('run_id').arm.nunique().max()>1 or frame.groupby('run_id').seed.nunique().max()>1:
        raise ValueError('A run ID maps to multiple arms or seeds.')
    selected=frame[frame.partition.eq(partition)&frame.arm.isin([reference,intervention])]
    if selected.empty: raise ValueError('No requested predictions found.')
    seeds_a=set(selected.loc[selected.arm.eq(reference),'seed'])
    seeds_b=set(selected.loc[selected.arm.eq(intervention),'seed'])
    if not seeds_a or seeds_a!=seeds_b: raise ValueError('Arms require the same nonempty seed set.')
    seeds=sorted(seeds_a)
    pieces={}
    for arm in [reference,intervention]:
        for training_seed in seeds:
            part=selected[selected.arm.eq(arm)&selected.seed.eq(training_seed)].sort_values('id')
            if part.run_id.nunique()!=1 or part.id.duplicated().any(): raise ValueError('Use exactly one run per arm/seed/partition.')
            pieces[arm,training_seed]=part
    base=pieces[reference,seeds[0]]
    for part in pieces.values():
        for field in ['id','group','label']:
            if not np.array_equal(base[field].to_numpy(),part[field].to_numpy()):
                raise ValueError('Paired arms/seeds have unequal coverage or '+field+' values.')
    labels=base.label.to_numpy(dtype=int)
    if set(labels)!={0,1}: raise ValueError('Both classes are required for this comparison.')
    groups=base.group.to_numpy()
    unique=np.unique(groups)
    members=[np.flatnonzero(groups==group) for group in unique]
    scores={key:part.score.to_numpy() for key,part in pieces.items()}
    rows=[]
    for (arm,training_seed),values in scores.items():
        rows.append(dict(arm=arm,seed=training_seed,partition=partition,threshold=threshold,**metrics(labels,values,threshold)))
    def difference(indices):
        yy=labels[indices]
        def macro(values):
            predicted=values[indices]>=threshold
            positive=yy==1
            tp=int((predicted&positive).sum()); fn=int((~predicted&positive).sum())
            fp=int((predicted&~positive).sum()); tn=int((~predicted&~positive).sum())
            positive_denominator=2*tp+fp+fn
            negative_denominator=2*tn+fp+fn
            if not positive_denominator or not negative_denominator: return None
            return .5*(2*tp/positive_denominator+2*tn/negative_denominator)
        values=[]
        for training_seed in seeds:
            a=macro(scores[reference,training_seed])
            b=macro(scores[intervention,training_seed])
            if a is None or b is None: return None
            values.append(b-a)
        return float(np.mean(values))
    point=difference(np.arange(len(labels)))
    rng=np.random.default_rng(seed); draws=[]; skipped=0
    for _ in range(repetitions):
        indices=np.concatenate([members[index] for index in rng.integers(0,len(unique),len(unique))])
        if len(np.unique(labels[indices]))<2: skipped+=1;continue
        value=difference(indices)
        if value is None: skipped+=1
        else: draws.append(value)
    if not draws: raise ValueError('No valid bootstrap draws; inspect sample and grouping.')
    lower,upper=map(float,np.quantile(draws,[.025,.975]))
    summary=dict(reference=reference,intervention=intervention,partition=partition,metric='macro_f1',threshold=threshold,
        seed_pairs=seeds,observations=len(labels),groups=len(unique),point=point,lower=lower,upper=upper,
        repetitions=repetitions,valid=len(draws),skipped=skipped,rng_seed=seed,
        scope='paired group percentile interval conditional on these fixed fitted models; observation-level metric',
        omitted='retraining, label uncertainty, future-setting uncertainty; no equivalence inference')
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    pd.DataFrame(rows).to_csv(output/'metrics.csv',index=False)
    pd.DataFrame({'difference':draws}).to_csv(output/'paired_draws.csv',index=False)
    (output/'analysis.json').write_text(json.dumps(summary,indent=2,allow_nan=False),encoding='utf-8')
    fig,axis=plt.subplots(figsize=(7,4))
    axis.hist(np.array(draws)*100,bins=25,color='#255c8a')
    axis.axvline(0,color='gray',ls='--')
    axis.axvline(point*100,color='black',label='Observed paired effect')
    axis.axvline(lower*100,color='black',ls=':',label='Conditional percentile endpoints')
    axis.axvline(upper*100,color='black',ls=':')
    axis.set(xlabel='Macro-F1 difference (percentage points)',ylabel='Resamples',title=f'{intervention} − {reference} · {partition}')
    axis.legend();fig.tight_layout();fig.savefig(output/'paired_effect.png',dpi=160);plt.close(fig)
    return summary

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('predictions',type=Path)
    parser.add_argument('--reference',required=True)
    parser.add_argument('--intervention',required=True)
    parser.add_argument('--threshold',required=True,type=float)
    parser.add_argument('--partition',default='test')
    parser.add_argument('--out',type=Path,default=Path('project_analysis'))
    parser.add_argument('--repetitions',type=int,default=2000)
    args=parser.parse_args()
    if not 0<=args.threshold<=1 or args.repetitions<100: parser.error('Threshold must be in [0,1]; use at least 100 repetitions.')
    print(json.dumps(analyze(args.predictions,args.reference,args.intervention,args.threshold,args.partition,args.out,args.repetitions),indent=2))
