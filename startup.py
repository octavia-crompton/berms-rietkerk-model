import os, sys, shutil
import gzip
import pickle
import matplotlib.pylab as plt
from time import time
import json

sys.path.append('/Users/octavia/Dropbox/SVE_pattern/src')
sys.path.append('/Users/octavia/Dropbox/SVE_pattern/rg_RF_model')
sys.path.append('/Users/octavia/Dropbox/SVE_pattern/SVE_model')

mymodules = ['filepaths',  'process_sims',   
              'compare_SVE_RF', 
              'plot_functions', 
              'plot_3D_functions', 
              'plot_patterns', 
              'RG_model'
              ]

for mod in mymodules:
    if mod in sys.modules:
        del sys.modules[mod]

from filepaths import *
from process_sims import *

from compare_SVE_RF import *

from plot_functions import *
from plot_patterns import *
from plot_3D_functions import *

from RG_model import *