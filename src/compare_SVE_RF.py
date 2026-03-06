'''compare_SVE_RF.py

Functions to compare the R/G-SVE and R/G-emulator simulations

'''
import os, sys, shutil
import gzip
import pickle
import matplotlib.pylab as plt
from scipy.fftpack import fft
import pandas as pd
import numpy as np


def main():
    pass

def compare_sims(rg_SVE_df,rg_RF_df):
    '''
    Wrapper function to loop over multiple simulations and compile 
    '''

    compare_list = []
    for key in rg_SVE_df.index:
        compare_list.append(compare_SVE_RF_sim(key, rg_SVE_df,rg_RF_df))

    return pd.DataFrame(compare_list)


def match_sim(rg_SVE_key, rg_SVE_df, rg_RF_df):
    '''
    Given an R/G-SVE simulation key, return the equivalent R/G-emulator key
    '''
    compare = ['tr',  'rainD', 'p']
    rg_SVE_sim = rg_SVE_df.loc[rg_SVE_key]
    match = np.where(np.all(rg_SVE_sim[compare] == rg_RF_df[compare],
        axis = 1))[0]
    if len(match) > 1:
        print('found two matches')
        raise 
    return rg_RF_df.index[match[0]]

def compare_SVE_RF_sim(rg_SVE_key, rg_SVE_df, rg_RF_df):
    '''
    Computes comparison metrics for paired R/G-SVE and R/G-emulator simulations

    Parameters
    ---------
    rg_SVE_df : DataFrame 
        A pandas dataframe of R/G-SVE simulations
    
    rg_RF_df : DataFrame
        A pandas dataframe of R/G-RF simulations

    rg_SVE_key : str
        The index (i.e., name) of the R/G-SVE simulation in rg_SVE_df

  
    Returns
    -------
    compare_dict : dict
        dictionary of comparison metrics 

    '''
    compare_dict = {'rg_SVE_key' :rg_SVE_key}
    
    rg_SVE_sim = rg_SVE_df.loc[rg_SVE_key]
    
    # Select the index of the paired R/G-RF simulation
    rg_RF_key = match_sim(rg_SVE_key, rg_SVE_df,rg_RF_df)
    
    compare_dict['tr']=rg_SVE_sim['tr']
    compare_dict['rainD']=rg_SVE_sim['rainD']    
    compare_dict['p']=rg_SVE_sim['p']    
    compare_dict['R']=rg_SVE_sim['R']   

    compare_dict['rg_RF_key']=rg_RF_key

    rg_RF_sim = rg_RF_df.loc[rg_RF_key]
    t_diff = np.abs(rg_RF_sim.t_list - rg_SVE_sim['timec'])
    tstep = np.where(t_diff == np.min(t_diff))[0][0]
    
    compare_dict["tstep"]=tstep
    compare_dict["t_error"] =np.min(t_diff)
    
    #compare_dict['tstep']=tstep
    
    P_SVE = rg_SVE_sim['P']
    P_RF = rg_RF_sim['P_list'][tstep]
    P_err = P_SVE.mean() - P_RF.mean()
    P_percent_err =  P_err/ P_SVE.mean()*100

    compare_dict['P_SVE'] = P_SVE.mean()
    compare_dict['P_RF'] = P_RF.mean()

    compare_dict['P_err'] = P_err
    compare_dict['P_percent_err'] = P_percent_err

    fV_err = rg_SVE_sim['isvegc'].mean() - rg_RF_sim['veg_list'][tstep].mean()
    fV_percent_err =  fV_err/ rg_SVE_sim['isvegc'].mean()*100

    compare_dict['fV_SVE'] = rg_SVE_sim['isvegc'].mean()
    compare_dict['fV_RF'] = rg_RF_sim['veg_list'][tstep].mean() 
       
    compare_dict['fV_err'] = fV_err
    compare_dict['fV_percent_err'] = fV_percent_err
    
    match_veg = rg_RF_sim['P_list'][tstep]>20
    rg_RF_meanPpatch = np.mean(rg_RF_sim['P_list'][tstep][match_veg])


    patchP_strip = P_SVE.copy()
    patchP_strip[patchP_strip < 20] = np.nan
    patchP_strip = np.nanmean(patchP_strip,1)
    compare_dict['SVE_patchP_strip'] = patchP_strip

    patchP_strip = P_RF.copy()
    patchP_strip[patchP_strip < 20] = np.nan
    patchP_strip = np.nanmean(patchP_strip,1)
    compare_dict['RF_patchP_strip'] = patchP_strip    
    
    patch_err = rg_SVE_sim['meanPpatch'] - rg_RF_meanPpatch
    patch_percent_err = patch_err/rg_SVE_sim['meanPpatch']*100
                                            
    compare_dict['patch_err'] = patch_err
    compare_dict['patch_percent_err'] = patch_percent_err

    compare_dict['patchP_SVE'] =  rg_SVE_sim['meanPpatch']
    compare_dict['patchP_RF'] = rg_RF_meanPpatch
    
    compare_dict['SVE_fV_strip'] = rg_SVE_sim['isvegc'].mean(axis = 1)
    compare_dict['RF_fV_strip'] = rg_RF_sim['veg_list'][tstep].mean(axis = 1)

    SVE_bands = get_sim_bands(rg_SVE_sim)
    RF_bands = get_sim_bands(rg_RF_sim)

    compare_dict['SVE_bands'] = SVE_bands
    compare_dict['RF_bands'] = RF_bands    

    compare_dict['mean_SVE_bands'] = np.mean(SVE_bands)
    compare_dict['mean_RF_bands'] = np.mean(RF_bands)

    compare_dict['bands_err'] = np.mean(SVE_bands) - np.mean(RF_bands)
    compare_dict['bands_percent_err'] = (np.mean(SVE_bands) -
                         np.mean(RF_bands))/np.mean(SVE_bands)*100


    compare_dict['RMSE'] = get_RMSE(P_SVE,P_RF)
    compare_dict['NRMSE'] = get_RMSE(P_SVE,P_RF)/rg_SVE_sim.Pmax

    return compare_dict

def get_stripe_count(stripe):
    '''
    Computes the number of vegetation bands in a 'strip' (i.e.
    single along-slope column of a vegetation map)
    '''
    init = stripe[0]
    stripe_count = 1
    for i,s in enumerate(stripe[1:]):
        if stripe[i] !=stripe[i-1]:
            stripe_count+=1
    return stripe_count


def get_sim_bands(sim):
    '''
    For each along-slope strip in a vegetation map, computes the number of vegetation stripes

    Parameters:
    ----------
    sim : dict

    Returns:
    -------
    stripe_counts : list
        list of the number of veg stripes per along-slope strip
    '''
    stripe_counts = []
    for j in range(sim.isvegc.shape[0]):
        stripe = sim.isvegc[j, 4:] 
        stripe_count = get_stripe_count(stripe)
        stripe_counts.append(stripe_count)
    return stripe_counts


def get_RMSE(a, b):
    """
    Returns RMSE between arrays `a` and `b`
    """
    return np.sqrt(np.mean((a-b)**2))

if __name__ == '__main__':
    main()

