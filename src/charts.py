"""Chart functions for the original portfolio decision notebook."""
import matplotlib.pyplot as plt
import farinam_lab as fl
import seaborn as sns
from pathlib import Path
COLORS={'Highest churn risk':'#9a6061','Highest revenue exposure':'#164bff','Retention economics':'#e3ac12'}
NAMES=list(COLORS)


def configure():
    fl.setup_notebook(theme='light')


def chart_net(base):
    fig,ax=plt.subplots(figsize=(9,4.7))
    sns.barplot(data=base,y='strategy',x='net',hue='strategy',palette=COLORS,legend=False,ax=ax)
    ax.fl.setup(title='Expected net contribution at 18% assumed effect',
                x_unit='$',source='Reason & Result synthetic benchmark',x_label='Modeled net contribution (USD)',y_label='',show_marker='all',grid='x')
    ax.axvline(0,color='#68788b',lw=1)
    fig.tight_layout()
    return fig


def chart_break_even(base):
    fig,ax=plt.subplots(figsize=(9,4.7))
    frame=base.assign(break_even_pct=base.break_even*100)
    sns.barplot(data=frame,y='strategy',x='break_even_pct',hue='strategy',palette=COLORS,legend=False,ax=ax)
    ax.fl.setup(title='Effect needed for each fixed contact list to break even',
                x_unit='%',source='Reason & Result synthetic benchmark',x_label='Share of expected churners saved among actionable accounts',y_label='',grid='x')
    ax.axvline(18,color='#43566c',ls='--',label='Base effect (18%)')
    ax.legend(loc='lower right',frameon=False)
    fig.tight_layout()
    return fig


def chart_sensitivity(sens):
    g=fl.grid('AB',size=(12,4.8))
    ax=g('A')
    sns.lineplot(data=sens,x='effect_pct',y='net',hue='strategy',palette=COLORS,marker='o',ax=ax)
    ax.fl.setup(title='Contribution across assumed effects',x_label='Assumed effect (%)',y_label='Net contribution (USD)',y_unit='$',source='Reason & Result synthetic benchmark',horiz_line={'Break even':0},grid='y',show_marker='none')
    ax=g('B')
    sns.lineplot(data=sens,x='effect_pct',y='selected',hue='strategy',palette=COLORS,marker='o',legend=False,ax=ax)
    ax.fl.setup(title='Contacts selected at each effect',x_label='Assumed effect (%)',y_label='Accounts',source='Reason & Result synthetic benchmark',grid='y',show_marker='none')
    g.fig.tight_layout()
    return g.fig


def chart_model(perf,prevalence):
    fig,ax=plt.subplots(figsize=(8,4.4))
    sns.barplot(data=perf.assign(ap_pct=perf.average_precision*100),y='method',x='ap_pct',color='#164bff',ax=ax)
    ax.fl.setup(title='Holdout ranking performance: modest separation',x_unit='%',source='Reason & Result synthetic benchmark',x_label='Average precision (%)',y_label='',grid='x')
    ax.axvline(prevalence*100,color='#e3ac12',ls='--',label=f'Churn prevalence ({prevalence:.1%})')
    ax.legend(loc='lower right',frameon=False)
    fig.tight_layout()
    return fig
