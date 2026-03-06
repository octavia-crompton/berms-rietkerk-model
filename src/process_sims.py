""" process_sims.py
"""
import pandas as pd
import numpy as np
import gzip
import pickle
import sys

mymodules = ['filepaths']

for mod in mymodules:
    if mod in sys.modules:
        del sys.modules[mod]

from filepaths import *

def main():
    pass

def load_pklz(filepath):
    """
    """    
    try:
        f = gzip.open(filepath,'rb')
        output = pickle.load(f) 
        f.close() 

    except:
         output = pd.read_pickle(filepath, 'gzip')


    return output 

        
def load_core(base_dir):
    """
    """    
    core_file = '/'.join([base_dir,  'base_core.pklz' ]) 
    
    try:
        f = gzip.open(core_file,'rb')
        sims = pickle.load(f) 
        f.close()  
    except:
         sim = pd.read_pickle(core_file, 'gzip')

    core = pd.DataFrame(sims).T
    
    return sims,core
        
def load_pattern(base_dir):
    """
    """
    start = time()
    core_file = '/'.join([base_dir,  'base_pattern.pklz' ]) 
    
    try:
        f = gzip.open(core_file,'rb')
        sims = pickle.load(f) 
        f.close()  
    except:
         sim = pd.read_pickle(core_file, 'gzip')
    time() - start

    core = pd.DataFrame(sims).T
    
    return sims, core
    

def load_rg_SVE_sims(rg_SVE_sims_dir, rg_SVE_base_name,
            rg_SVE_batch_name, final_patch = 20):
    """
    Load R/G-SVE model test simulations

    """
    rg_SVE_dir = '/'.join([rg_SVE_sims_dir, rg_SVE_base_name,
            rg_SVE_batch_name])
    
    rg_SVE_file = '/'.join([rg_SVE_dir,'pattern_sims_{0}.pklz'.format(
                final_patch)])

    print (rg_SVE_file)
    rg_SVE_sims = load_pklz(rg_SVE_file)

    rg_SVE_sims = update_rg_SVE_sims(rg_SVE_sims)

    return rg_SVE_sims

def load_rg_RF_explore_sims(rg_RF_base_name, SVE_name, post_name,
                    ravel_name , RF_name, init_patch ):
    '''
    '''
    
    rg_RF_base_dir = '/'.join([rg_RF_sims_explore_dir, rg_RF_base_name, SVE_name,post_name, ravel_name , RF_name])
    
    rg_RF_file = '/'.join([rg_RF_base_dir, "base_pattern.pklz"])
    rg_RF_sims = load_pklz(rg_RF_file)

    rg_RF_sims = update_rg_RF_sims(rg_RF_sims)    

    return rg_RF_sims


def load_rg_RF_sims(rg_SVE_base_name, SVE_name, post_name,
                    ravel_name , RF_name, init_patch ):
    '''
    '''
    batch_name =  'patch-{0}'.format(init_patch)

    rg_RF_batch_name = '/'.join([rg_SVE_base_name, SVE_name,post_name,
                    ravel_name , RF_name,batch_name])

    rg_RF_batch_dir = '/'.join([rg_RF_sims_validate_dir,rg_RF_batch_name])
    rg_RF_file = '/'.join([rg_RF_batch_dir, "pattern_sims.pklz"])
    rg_RF_sims = load_pklz(rg_RF_file)

    rg_RF_sims = update_rg_RF_sims(rg_RF_sims)    

    return rg_RF_sims



def update_rg_RF_sims(sims):
    """
    a general update function.
    
    Parameters
    ---------
    sims : dict

    Returns
    -------
    sims : dict
    
    """
    for key in sims.keys():
        sim = pd.Series(sims[key])
        sims[key] = pd.Series(sims[key])

        sims[key]['infl_frac'] = sim.zinflc.mean()/(sim.tr*sim.p/60.)
        sims[key]['inflD'] = sim.zinflc.mean()        
        sims[key]['runtime_hr'] = sim.runtime/3600.
        sims[key]['fV'] = sim.isvegc.mean()
        sims[key]['rainD'] = np.round(sim.rainD, 1)        
        sims[key]['seed'] = np.int(sim.seed) 
        sims[key]['stdP'] = np.std(sim.P)
        sims[key]['meanP'] = np.mean(sim.P)   
        sims[key]['meanPpatch'] = np.mean(sim.P[sim.P> sim.Pmax/2])                   

        sims[key]['percent_change'] = [(sim.P_list[i+1] -
            sim.P_list[i]).mean()*100/sim.P_list[i].mean()
            for i in range(len(sim.t_list)-1)]
        
        fV_list = [veg[:, 5:].mean() for veg in sim.veg_list]
        sims[key]['fV_list'] = fV_list

        IF_list = [zinflc[:, :].mean()/sim.rainD for zinflc in sim.I_list]        
        sims[key]['IF_list'] = IF_list

        patchP_list = [np.mean(P[P>sim.Pmax/2]) for P in sim.P_list]
        sims[key]['patchP_list'] = patchP_list

        patchP = sim.P.copy()
        patchP[patchP < sim.Pmax/2] = np.nan
        sims[key]['patchP_strip'] = np.nanmean(patchP, axis = 1)


        IF_strip = np.mean(sim.zinflc/sim.rainD, 1)
        IF_strip[IF_strip > 1] = 1
        
        sims[key]['IF_strip'] = IF_strip
        
        sims[key]['fV_strip'] = np.nanmean(sim.isvegc, axis = 1)

        sims[key]['model'] = 'RF'
        
        sims[key]["RF_bands"] = get_sim_bands(sim)
        sims[key]["mean_RF_bands"] = np.mean(get_sim_bands(sim))

        sims[key]["band_width"] = sim.nrow*sim.dx*1./np.array(
            get_sim_bands(sim))
        sims[key]["P_strip"] = np.mean(sim.P, axis = 1)

        sims[key]["stdP"] = np.std(sim.P[20:-10, 10:-10])

    return sims    
    
def update_rg_SVE_sims(sims):
    """
    A general update function.
    
    Parameters
    ---------
    sims : dict

    Returns
    -------
    sims : dict    
    
    """
    for key in sims.keys():
        sim = pd.Series(sims[key])
        sims[key] = pd.Series(sims[key])        
        sims[key]['infl_frac'] = sim.zinflc.mean()/(sim.tr*sim.p/60.)
        sims[key]['inflD'] = sim.zinflc.mean()        
        sims[key]['runtime_hr'] = sim.runtime/3600.
        sims[key]['fV'] = sim.isvegc.mean()
        sims[key]['rainD'] = np.round(sim.rainD, 1)        
        sims[key]['seed'] = np.int(sim.seed) 
        sims[key]['stdP'] = np.std(sim.P)
        sims[key]['meanP'] = np.mean(sim.P)            
        sims[key]['meanPpatch'] = np.mean(sim.P[sim.P> sim.Pmax/2])        
        sims[key]['tr'] = float(sim['tr'])     
        sims[key]['runtime_hr'] = sim.runtime/3600        
        sims[key]['model'] = 'SVE'
        sims[key]['percent_change'] = [(sim.P_list[i+1] - sim.P_list[i]
            ).mean()*100/sim.P_list[i].mean()
            for i in range(len(sim.t_list)-1)]
        
        fV_list = [veg[:, 5:].mean() for veg in sim.veg_list]
        sims[key]['fV_list'] = fV_list
        IF_list = [zinflc[:, :].mean()/sim.rainD for zinflc in sim.I_list]
        sims[key]['IF_list'] = IF_list    

        patchP_list = [np.mean(P[P>sim.Pmax/2]) for P in sim.P_list]
        sims[key]['patchP_list'] = [np.mean(P[P>sim.Pmax/2]) for P in sim.P_list]
        sims[key]["SVE_bands"] = get_sim_bands(sim)
        sims[key]["mean_SVE_bands"] = np.mean(get_sim_bands(sim))

    return sims




def update_SVE_sims(sims):
    """
    a general update function.
    
    Parameters
    ----------
    sims : dict

    Returns:
    -------
    sims : dict
    
    """
    for key in sims.keys():
        sim = pd.Series(sims[key])
        sims[key] = pd.Series(sims[key])

        sims[key]['infl_frac'] = sim.zinflc.mean()/(sim.tr*sim.p/60.)
        sims[key]['inflD'] = sim.zinflc.mean()        
        sims[key]['runtime_hr'] = sim.runtime/3600.
        sims[key]['fV'] = sim.isvegc.mean()
        sims[key]['tr'] = int(sim['tr'])
        
        if 'hydro' in sim.keys():
            sims[key]['maxQ'] = np.max(sim.hydro)*3.6e4 # mm/hr
        else:
            sims[key]['maxQ'] = np.nan        


    return sims, pd.DataFrame(sims).T


def get_stripe_count(stripe):
    init = stripe[0]
    stripe_count = 1
    for i,s in enumerate(stripe[1:]):
        if stripe[i] !=stripe[i-1]:
            stripe_count+=1
    return stripe_count


def get_sim_bands(sim):
    stripe_counts = []
    for j in range(sim.isvegc.shape[0]):
        stripe = sim.isvegc[j, 4:] 
        stripe_count = get_stripe_count(stripe)
        stripe_counts.append(stripe_count)
    return stripe_counts


def get_1D_wavelength(y):
    # Number of sample points
    N = len(y)
    
    x = np.arange(0.0, N+1)
    y = (y - y.mean())/y.std()
    yf = fft(y)**2
    xf = np.linspace(0.0, 1.0/2.0, N//2)
    yf = yf[:len(xf)]
    xf = 1./xf
    yf = 2.0/N * np.abs(yf[0:N//2])

    # yf = yf[xf < N/2]
    # xf = xf[xf < N/2]

    # plt.plot(xf, yf) 
    peak = xf[yf == np.max(yf)][0]

    return peak

def get_wavelengths(sim):
    """
    """
    isveg = np.array(sim.isvegc,dtype = float)    
    x = np.arange(isveg.shape[1])
    x = x
    dx = sim.dx
    peaks = []

    for i in range(isveg.shape[0]):
        y = isveg[i]
        N = len(y)
        peak = get_1D_wavelength(y)

        peaks.append(peak)
    #plt.xlim(0, N/2)
    return np.array(peaks)

    
if __name__ == '__main__':
    main()



