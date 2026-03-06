import os, sys, shutil
import gzip
import pickle
import matplotlib.pylab as plt
from scipy.fftpack import fft
import seaborn as sns

from plot_functions import *

sys.path.append('/Users/octavia/Dropbox/SVEpattern/src')

mymodules = ['filepaths', 'process_sims']

for mod in mymodules:
    if mod in sys.modules:
        del sys.modules[mod]

from filepaths import *
from process_sims import *

def main():
    pass


def plot_P_violin(compare, nametype = "p"):
    """
    Comparing biomass P in along-slope strips
    """
    if nametype == "tr":
        compare["name"] = ["$t_R$={0:.0f}; $D$={1:.1f}".format(s.tr,s.rainD) 
                            for i, s in compare.iterrows()]
    elif nametype == "p":
        compare["name"] = ["$p$={0:.1f}; $t_R$={1:.0f}".format(s.p,
             s.tr,s.rainD,) for i, s in compare.iterrows()]  
    subset_compare = compare.sort_values(["p", "tr"])[:8]
    tips = pd.melt(subset_compare, id_vars=['name'], 
        value_vars=[ "RF_P_strip", "SVE_P_strip"])
    tips= pd.DataFrame(tips.value.tolist(), index = [tips.name, 
        tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]


    fig, axes = plt.subplots(2, 1, figsize=(12,8), sharey = True)
    ax = axes[0]
    plt.subplots_adjust(hspace = 0.3)
    g = sns.violinplot(x="name", y="value", hue="variable", data = tips,
        palette=col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("hillslope-mean $P$")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)
    ax.set_title("Mean biomass")

    subset_compare = compare.sort_values(["p", "tr"])[8:]
    tips = pd.melt(subset_compare, id_vars=['name'], value_vars=[ "RF_P_strip", "SVE_P_strip"])
    tips= pd.DataFrame(tips.value.tolist(), index = [tips.name, tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]

    ax = axes[1]
    g = sns.violinplot(x="name", y="value", hue="variable", 
        data=tips,palette=col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("hillslope-mean $P$")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)

def plot_fV_violin(compare, nametype = "p"):
    """
    Comparing vegetation fraction in along-slope strips
    """
    if nametype == "tr":
        compare["name"] = ["$t_R$={0:.0f}; $D$={1:.1f}".format(s.tr,s.rainD) 
                            for i, s in compare.iterrows()]
    elif nametype == "p":
        compare["name"] = ["$p$={0:.1f}; $t_R$={1:.0f}".format(s.p,
             s.tr,s.rainD,) for i, s in compare.iterrows()]  
    subset_compare = compare.sort_values(["p", "tr"])[:8]
    tips = pd.melt(subset_compare, id_vars=['name'], 
        value_vars=[ "RF_fV_strip", "SVE_fV_strip"])
    tips= pd.DataFrame(tips.value.tolist(), index = [tips.name, 
        tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]


    fig, axes = plt.subplots(2, 1, figsize=(12,8), sharey = True)
    ax = axes[0]
    plt.subplots_adjust(hspace = 0.3)
    g = sns.violinplot(x="name", y="value", hue="variable", data = tips,
        palette=col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("hillslope-mean $fV$")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)
    ax.set_title("Mean biomass")

    subset_compare = compare.sort_values(["p", "tr"])[8:]
    tips = pd.melt(subset_compare, id_vars=['name'], value_vars=[ "RF_P_strip", "SVE_P_strip"])
    tips= pd.DataFrame(tips.value.tolist(), index = [tips.name, tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]

    ax = axes[1]
    g = sns.violinplot(x="name", y="value", hue="variable", 
        data=tips,palette=col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("hillslope-mean $fV$")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)



def plot_patchP_violin(compare, nametype = "p"):
    """
    Comparing within-patch biomass P in along-slope strips
    """
    if nametype == "tr":
        compare["name"] = ["$t_R$={0:.0f}; $D$={1:.1f}".format(s.tr,s.rainD) 
                            for i, s in compare.iterrows()]
    elif nametype == "p":
        compare["name"] = ["$p$={0:.1f}; $t_R$={1:.0f}".format(s.p,
             s.tr,s.rainD,) for i, s in compare.iterrows()]  

    subset_compare = compare.sort_values(["p", "tr"])[:8]
    tips = pd.melt(subset_compare, id_vars=['name'],
            value_vars=[ "RF_patchP_strip", "SVE_patchP_strip"])
    tips= pd.DataFrame(tips.value.tolist(), 
            index = [tips.name, tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]

    fig, axes = plt.subplots(2, 1, figsize=(12,8), sharey = True)
    ax = axes[0]
    plt.subplots_adjust(hspace = 0.3)
    g = sns.violinplot(x="name", y="value", hue="variable", data = tips, 
        palette = col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("within-patch $P$")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)
    ax.set_title("Within-patch mean biomass")


    subset_compare = compare.sort_values(["p", "tr"])[8:]
    tips = pd.melt(subset_compare, id_vars=['name'], 
        value_vars=[ "RF_patchP_strip", "SVE_patchP_strip"])
    tips= pd.DataFrame(tips.value.tolist(), index = 
        [tips.name, tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]

    ax = axes[1]
    g = sns.violinplot(x="name", y="value", hue="variable", data = tips,
        palette = col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("within-patch $P$")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)


def plot_bands_violin(compare, nametype = "p"):
    """
    Comparing number of bands in along-slope strips
    """
    if nametype == "tr":
        compare["name"] = ["$t_R$={0:.0f}; $D$={1:.1f}".format(s.tr,s.rainD) 
                            for i, s in compare.iterrows()]
    elif nametype == "p":
        compare["name"] = ["$p$={0:.1f}; $t_R$={1:.0f}".format(s.p,
             s.tr,s.rainD,) for i, s in compare.iterrows()] 

    subset_compare = compare.sort_values(["p", "tr"])[:8]
    tips = pd.melt(subset_compare, id_vars=['name'], 
        value_vars= [ "RF_bands", "SVE_bands"])
    tips= pd.DataFrame(tips.value.tolist(), index = [tips.name, 
                    tips.variable]).stack()
    tips = tips.reset_index()
    tips.columns = [u'name', u'variable', u'level_2', "value"]


    fig, axes = plt.subplots(2, 1, figsize=(12,8), sharey = True)
    ax = axes[0]
    plt.subplots_adjust(hspace = 0.3)
    g = sns.violinplot(x="name", y="value", hue="variable", data=tips,
            palette=col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("bands")    
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)
    ax.set_title("Band count")

    subset_compare = compare.sort_values(["p", "tr"])[8:]
    tips = pd.melt(subset_compare, id_vars=['name'], 
        value_vars=[ "RF_bands", "SVE_bands"])
    tips= pd.DataFrame(tips.value.tolist(), 
        index = [tips.name, tips.variable]).stack()
    tips = tips.reset_index()#name = tips.name)
    tips.columns = [u'name', u'variable', u'level_2', "value"]

    ax = axes[1]
    g = sns.violinplot(x="name", y="value", hue="variable", data=tips, 
        palette=col_list_palette, ax= ax)
    g.set_xticklabels(ax.get_xticklabels(), rotation=18);
    ax.set_xlabel("")
    ax.set_ylabel("P")
    new_labels = ['RF', 'SVE']
    g.legend_.set_title("")
    for t, l in zip(g.legend_.texts, new_labels): t.set_text(l)


if __name__ == '__main__':
    main()

