
from commands import getoutput as cmd

from scipy import ndimage
import pickle
import pandas as pd

import matplotlib.pylab as plt
from matplotlib import cm
from matplotlib.ticker import LinearLocator
from mpl_toolkits.mplot3d import Axes3D
plt.style.use('ggplot')

import numpy as np
from time import time
import gzip

import warnings
warnings.filterwarnings('ignore')



flatten = lambda l: [item for sublist in l for item in sublist]

def main(argv):
    pass

        
def load_core(base_dir):

    
    core_file = '/'.join([base_dir,  'base_core.pklz' ]) 
    f = gzip.open(core_file,'rb')
    sims = pickle.load(f) 
    f.close()  
    
    core = pd.DataFrame(sims).T
    
    return sims,core
        
def load_pattern(base_dir):

    start = time()
    core_file = '/'.join([base_dir,  'base_pattern.pklz' ]) 
    f = gzip.open(core_file,'rb')
    sims = pickle.load(f) 
    f.close()  
    time() - start

    core = pd.DataFrame(sims).T
    
    return sims,core
    
def load_pklz(filepath, filename):
    """
    input: 
      file directory (filepath)
      filename (filepath)  
  
    usage:
      output, pd_out = load_pklz(base_dir, 'ravel.pklz')
    """
    
    fpath = '/'.join([filepath,  filename ]) 
    f = gzip.open(fpath,'rb')
    output = pickle.load(f) 
    f.close()  

    pd_out = pd.DataFrame(output).T
    return output, pd_out


if __name__ == '__main__':
    main(argv)    