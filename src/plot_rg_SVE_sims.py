import numpy as np
import pickle
import matplotlib.pylab as plt
import matplotlib.gridspec as gridspec
from scipy import ndimage
from scipy.ndimage import convolve
import pandas as pd
import matplotlib.colors as colors


from matplotlib import cm
from matplotlib.ticker import LinearLocator
from mpl_toolkits.mplot3d import Axes3D

import cmocean
import matplotlib.pylab as plt
import warnings
warnings.filterwarnings("ignore")

from itertools import cycle
lines = ["-","--","-.",":"]
linecycler = cycle(lines)

plt.style.use('ggplot')
import seaborn as sns
sns.set(font_scale = 1.3)



def plot_P_trajectory(sve_core):
    """
    
    Requires RG/SVE simulations
    """
    f, ax = plt.subplots(1,  figsize= (7,4), sharex = True, sharey= False)


    keys = sve_core[np.all([ sve_core.model == 'SVE'], axis = 0)].index

    for key in keys:
        sim = sve_sims[key]
        ntsteps = sim.Tfinal/sim['dt']
        rain_inds =  np.arange(0, ntsteps, int(sim.rain_dt/sim['dt']))
        ax.plot(sim.t_list[:], sim.avgP[:], c= 'g')

    keys = sve_core[np.all([sve_core.rainD==1.6, sve_core.tr == 40, sve_core.model == 'SVE'], axis = 0)].index

    for key in keys:
        sim = sve_sims[key]
        ntsteps = sim.Tfinal/sim['dt']
        rain_inds =  np.arange(0, ntsteps, int(sim.rain_dt/sim['dt']))
        ax.plot(sim.t_list[:], sim.avgP[:], c= 'k',lw= 2)

    ax.set_xlabel('days')
    ax.set_ylabel('Mean P')


def plot_relative_error():
    """
    meh
    """

    err=np.ones([40,16])

    for i,key in enumerate(core[core.model=="RF"].index):
        dum=[]
        sim = core.loc[key]
        sve_key = core[np.all([core.tr == sim.tr, core.rainD == sim.rainD, core.model == 'SVE-R'], axis =0)].index[0]
        match_sim = core.loc[sve_key]

        for th in range(2,42):    
            #dum.append(np.abs(np.mean(sim.P>th)-np.mean(match_sim.P>th))/np.mean(match_sim.P>th))
            dum.append((np.abs(np.mean(sim.P[sim.P>th])-np.mean(match_sim.P[match_sim.P>th]))/
                        np.mean(match_sim.P[match_sim.P>th])) )
        plt.plot(dum,'-.')    
        err[:,i]=dum

    plt.plot(err.mean(1),'k')
    np.where(err.mean(1)== err.mean(1).min())[0]+2

    
