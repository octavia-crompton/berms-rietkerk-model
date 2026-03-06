"""compare_SVE_RF.py

Functions to compare the R/G-SVE and R/G-emulator simulations
"""
import os, sys, shutil
import gzip
import pickle
import matplotlib.pylab as plt
from scipy.fftpack import fft
import pandas as pd
import numpy as np
sys.path.append('/Users/octavia/Dropbox/SVEpattern/src')

mymodules = ['filepaths']

for mod in mymodules:
    if mod in sys.modules:
        del sys.modules[mod]

from filepaths import *

def main():
    pass

def compare_sims(rg_SVE_sims,rg_RF_sims):
    """
    wrapper function to loop over multiple simulations and compile 
    """
    compare_list = []
    for key in rg_SVE_sims.keys():
        compare_list.append(compare_SVE_RF_sim(key, rg_SVE_sims,
            rg_RF_sims))

    return pd.DataFrame(compare_list)


def match_sim(rg_SVE_key, rg_SVE_sims, rg_RF_sims):
    """
    Given an R/G-SVE simulation key, return the equivalent R/G-emulator key
    """
    compare = ['tr', 'seed', 'rainD', 'p']
    rg_SVE_df = pd.DataFrame(rg_SVE_sims).T
    rg_RF_df = pd.DataFrame(rg_RF_sims).T
    rg_SVE_sim = rg_SVE_df.loc[rg_SVE_key]
    match = np.where(np.all(rg_SVE_sim[compare] == rg_RF_df[compare],
        axis = 1))[0]
    if len(match) > 1:
        print("found two matches")
        raise 
    return rg_RF_df.index[match[0]]

def compare_SVE_RF_sim(rg_SVE_key, rg_SVE_sims, rg_RF_sims):
    """
    Computes comparison metrics for paired R/G-SVE and R/G-emulator simulations
    """
    compare_dict = {"rg_SVE_key" :rg_SVE_key}
    
    rg_SVE_sim = rg_SVE_sims[rg_SVE_key]
    rg_RF_key = match_sim(rg_SVE_key, rg_SVE_sims,rg_RF_sims)
    
    compare_dict["tr"]=rg_SVE_sim["tr"]
    compare_dict["rainD"]=rg_SVE_sim["rainD"]    
    compare_dict["seed"]=rg_SVE_sim["seed"]    
    compare_dict["p"]=rg_SVE_sim["p"]    
    compare_dict["rg_RF_key"]=rg_RF_key

    rg_RF_sim = rg_RF_sims[rg_RF_key]
    t_diff = np.abs(rg_RF_sim.t_list - rg_SVE_sim['timec'])
    tstep = np.where(t_diff == np.min(t_diff))[0][0]

    compare_dict["tstep"]=tstep
    compare_dict["t_error"] =np.min(t_diff)
    
    P_SVE = rg_SVE_sim['P']
    P_RF = rg_RF_sim['P_list'][tstep]
    P_err = P_SVE.mean()- P_RF.mean()
    P_percent_err =  P_err/ P_SVE.mean()*100

    compare_dict["P_SVE"] = P_SVE.mean()
    compare_dict["P_RF"] = P_RF.mean()

    compare_dict["P_err"] = P_err
    compare_dict["P_percent_err"] = P_percent_err
 
    fV_err = rg_SVE_sim['isvegc'].mean()-rg_RF_sim['veg_list'][tstep].mean()
    fV_percent_err =  fV_err/ rg_SVE_sim['isvegc'].mean()*100

    compare_dict["fV_SVE"] = rg_SVE_sim['isvegc'].mean()
    compare_dict["fV_RF"] = rg_RF_sim['veg_list'][tstep].mean() 
       
    compare_dict["fV_err"] = fV_err
    compare_dict["fV_percent_err"] = fV_percent_err
    
    match_veg = rg_RF_sim['P_list'][tstep]>rg_RF_sim.Pmax/2
    rg_RF_meanPpatch = np.mean(rg_RF_sim['P_list'][tstep][match_veg])

    patch_err = rg_SVE_sim['meanPpatch'] - rg_RF_meanPpatch
    patch_percent_err = patch_err/rg_SVE_sim['meanPpatch']*100

    patchP_strip = P_SVE.copy()
    patchP_strip[patchP_strip < rg_SVE_sim["Pmax"]/2] = np.nan
    patchP_strip = np.nanmean(patchP_strip,1)
    compare_dict["SVE_patchP_strip"] = patchP_strip

    patchP_strip = P_RF.copy()
    patchP_strip[patchP_strip < rg_SVE_sim["Pmax"]/2] = np.nan
    patchP_strip = np.nanmean(patchP_strip,1)
    compare_dict["RF_patchP_strip"] = patchP_strip    
                                                
    compare_dict["patch_err"] = patch_err
    compare_dict["patch_percent_err"] = patch_percent_err

    compare_dict["patchP_SVE"] =  rg_SVE_sim['meanPpatch']
    compare_dict["patchP_RF"] = rg_RF_meanPpatch
    
    rg_SVE_lambda = get_wavelengths(rg_SVE_sim)
    rg_SVE_lambda[rg_SVE_lambda > 50] = np.nan 
    
    rg_RF_lambda = get_wavelengths(rg_RF_sim)
    rg_RF_lambda[rg_RF_lambda > 50] = np.nan    
    
    compare_dict["SVE_lambda"] = rg_SVE_lambda
    compare_dict["RF_lambda"] = rg_RF_lambda

    compare_dict["SVE_P_strip"] = np.mean(P_SVE, axis = 1)
    compare_dict["RF_P_strip"] = np.mean(P_RF, axis = 1)

    compare_dict["SVE_fV_strip"] = rg_SVE_sim['isvegc'].mean(axis = 1)
    compare_dict["RF_fV_strip"] = rg_RF_sim['veg_list'][tstep].mean(axis = 1)

    SVE_bands = get_sim_bands(rg_SVE_sim)
    RF_bands = get_sim_bands(rg_RF_sim)

    compare_dict["SVE_bands"] = SVE_bands
    compare_dict["RF_bands"] = RF_bands    

    compare_dict["mean_SVE_bands"] = np.mean(SVE_bands)
    compare_dict["mean_RF_bands"] = np.mean(RF_bands)

    compare_dict["bands_err"] = np.mean(SVE_bands) - np.mean(RF_bands)
    compare_dict["bands_percent_err"] = (np.mean(SVE_bands) -
                         np.mean(RF_bands))/np.mean(SVE_bands)*100

    compare_dict["SVE_lambda_mean"] = np.nanmean(rg_SVE_lambda)
    compare_dict["SVE_lambda_std"] = np.nanstd(rg_SVE_lambda)
    compare_dict["RF_lambda_mean"] = np.nanmean(rg_RF_lambda)
    
    compare_dict["RF_lambda_std"] = np.nanstd(rg_RF_lambda)

    if np.nanmean(rg_SVE_lambda) < 50:
        compare_dict["lambda_d_mean"] = \
            np.nanmean(rg_SVE_lambda) - np.nanmean(rg_RF_lambda)
        compare_dict["lambda_pd_mean"] = (np.nanmean(rg_SVE_lambda) -
            np.nanmean(rg_RF_lambda))/np.nanmean(rg_SVE_lambda)*100           
        compare_dict["lambda_d_median"] = \
            np.median(rg_SVE_lambda) - np.median(rg_RF_lambda)

    compare_dict['RMSE'] = get_RMSE(P_SVE,P_RF)
    compare_dict['NRMSE'] = get_RMSE(P_SVE,P_RF)/rg_SVE_sim.Pmax

    return compare_dict

def get_stripe_count(stripe):
    """
    computes the number of vegetation bands in a 'stripe' (i.e.
    single along-slope transect of a vegetation map)
    """
    init = stripe[0]
    stripe_count = 1
    for i,s in enumerate(stripe[1:]):
        if stripe[i] !=stripe[i-1]:
            stripe_count+=1
    return stripe_count


def get_sim_bands(sim):
    """
    For each along-slope strip in a vegetation map, computes the number of vegetation stripes

    Parameters:
    ----------
    sim : dict

    Returns:
    -------
    stripe_counts : list
        list of the number of veg stripes per along-slope strip
    """
    stripe_counts = []
    for j in range(sim.isvegc.shape[0]):
        stripe = sim.isvegc[j, 4:] 
        stripe_count = get_stripe_count(stripe)
        stripe_counts.append(stripe_count)
    return stripe_counts


def get_1D_wavelength(y):
    """
    Returns the fourier wavelengths for a 1D along-slope transect 
    """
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
    Returns a list of the fourier wavelengths for each 1D along-slope transect 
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


def get_RMSE(a, b):
    """
    Returns RMSE between arrays `a` and `b`
    """
    return np.sqrt(np.mean((a-b)**2))

if __name__ == '__main__':
    main()

