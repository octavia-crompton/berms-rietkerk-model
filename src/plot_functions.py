import numpy as np

import matplotlib.pylab as plt
import matplotlib.gridspec as gridspec
from scipy import ndimage
from scipy.ndimage import convolve
import pandas as pd
import matplotlib.colors as colors

from matplotlib import cm
from matplotlib.ticker import LinearLocator
from matplotlib.ticker import FormatStrFormatter
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.axes_grid1 import make_axes_locatable
from matplotlib import ticker
from matplotlib.collections import PolyCollection


plt.style.use('ggplot')
import seaborn as sns
sns.set(font_scale = 1.3)


import cmocean
import warnings
warnings.filterwarnings('ignore')


plt.style.use('ggplot')
import seaborn as sns
sns.set(font_scale = 1.3)

sns.set_style("whitegrid", {'axes.linewidth': 1.0})
sns.set_context("notebook", font_scale=1.3, 
                rc={"lines.linewidth": 1})
col_list = ["cool blue", "light grey", 
            "viridian", "twilight blue", 
             "dusty purple",  "amber", 
             "greyish", "faded green"]

col_list_palette = sns.xkcd_palette(col_list)

plt.rcParams['axes.facecolor']='w'
plt.rcParams['grid.color']= 'grey'
plt.rcParams['grid.alpha']=0.0
plt.rcParams['axes.linewidth']=0.5
plt.rc('axes',edgecolor='grey')

plt.rcParams['axes.spines.top']= 0
plt.rcParams['axes.spines.right']= 0
plt.rcParams['axes.spines.left']= 1
plt.rcParams['axes.spines.bottom']= 1
plt.rc('axes',edgecolor='grey')
plt.rcParams['image.cmap'] = 'Blues'


from itertools import cycle
lines = ["-","--","-.",":"]
linecycler = cycle(lines)




def veg_points(isvegc, dx = 1.0, veg_size = 10, ax = None,
               c = 'g', alpha = 0.75):
    """
    
    """
    ncol = isvegc.shape[0]
    nrow = isvegc.shape[1]
    xc = np.arange(0, ncol*dx, dx)  + dx/2
    yc = np.arange(0, nrow*dx, dx)  + dx/2
    xc, yc = np.meshgrid(xc, yc)
    
    isvegc = (isvegc*veg_size).astype(float)

    isvegc[isvegc == 0] = np.nan
    if ax == '':      
        fig, ax = plt.subplots(1, figsize = (4,6))
    else:
        fig = plt.gcf()        
           
    vegplot = ax.scatter(xc+dx/2, yc+dx/2.,
                        s = isvegc.T,
                        c = c,  marker='o', alpha = alpha)
    
    ax.set_xlim(xc.min(), xc.max())
    ax.set_ylim(yc.min(), yc.max())
    ax.set_xticks([], []);
    ax.set_yticks([], []);
    ax.spines['right'].set_visible(True)
    ax.spines['top'].set_visible(True)




def veg_pcolor(isvegc, dx = 1.0, ax = None, c = 'g', alpha = 0.75):
    """
    
    """
    ncol = isvegc.shape[0]
    nrow = isvegc.shape[1]
    xc = np.arange(0, ncol*dx, dx)  + dx/2
    yc = np.arange(0, nrow*dx, dx)  + dx/2
    xc, yc = np.meshgrid(xc, yc)
    
    isvegc = (isvegc).astype(float)

    
    isvegc[isvegc == 0] = np.nan
    
    if ax == None:  
        fig, ax = plt.subplots(1, figsize = (4,6))

    else:
        fig = plt.gcf()        

    bounds = np.linspace(0, 2, 10)
    norm = colors.BoundaryNorm(boundaries=bounds, ncolors=256)    
           
    vegplot = ax.pcolormesh(xc+dx/2, yc+dx/2., isvegc.T,
                            norm = norm,
                            cmap = "Greens")
    
    ax.set_xlim(xc.min(), xc.max())
    ax.set_ylim(yc.min(), yc.max())
    ax.set_xticks([], []);
    ax.set_yticks([], []);
    ax.spines['right'].set_visible(True)
    ax.spines['top'].set_visible(True)

    return vegplot


    
def color_topo(zc, dx = 1.0, veg_size = 10., ax = ''):
    """
    """
    ncol = zc.shape[0]
    nrow = zc.shape[1]
    xc = np.arange(0, ncol*dx, dx)  + dx/2
    yc = np.arange(0, nrow*dx, dx)  + dx/2
    xc, yc = np.meshgrid(xc, yc)
    
    if ax == '':      
        fig = plt.figure(figsize = (4,6))
        ax = fig.add_subplot(111)
    else:
        fig = plt.gcf()
            
    topo = plt.pcolormesh(xc, yc, zc.T , cmap = 'Greys_r',
                          alpha = 0.5, 
                          edgecolors = "face",
                          # shading ='gouraud'
                          )
    
    plt.xlim(xc.min(), xc.max())
    plt.ylim(yc.min(), yc.max())
    plt.xticks([], []);
    plt.yticks([], []);
    
    
    from mpl_toolkits.axes_grid1 import make_axes_locatable
    divider = make_axes_locatable(ax)
    cax = divider.append_axes('right', size='5%', pad=0.05)

    cbh = fig.colorbar(topo, cax = cax, shrink=1)
    cbh.set_label('elevation (m)', fontsize = 16)
    
    return topo
    

def plot_c(r, dx = 1, ax  = '', linewidth = 0.5):

    import cv2
    thresh = r.astype(np.uint8)
    contours, hierarchy = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE)
    if ax == '':     
        fig, ax = plt.subplots()

    for n, contour in enumerate(contours):
        contour = np.squeeze((contour))

        contours[n] = contour
        if len(contour) >2:
            ax.plot(contour[:, 1]*dx+dx , contour[:, 0]*dx+dx , 
                linewidth=linewidth, c= 'k')
    return ax            
            
def plot_c_inv(r, dx = 1, ax  = '', linewidth = 0.5):

    import cv2
    thresh = 1- r.astype(np.uint8)
    contours, hierarchy = cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_NONE)
    if ax == '':     
        fig, ax = plt.subplots()

    for n, contour in enumerate(contours):
        contour = np.squeeze((contour))

        contours[n] = contour
        if len(contour) >2:
            ax.plot(contour[:, 1]*dx +dx, contour[:, 0]*dx+dx, 
                linewidth=0.7, c= 'k')
    return ax


def colormap(sim, array,  ax = None,
             colorbar = True, veg_scale = False,
             clabel = '',
             trim = 1, 
             cmin = None, cmax = None,           
             veg_size = 2, plot_veg = False,
             cround = None, cfontsize = 16,
             contour_type = None,
             cmap = "Blues"):

    """
    
    """
    isvegc = sim['isvegc'][:, trim:].astype(float)
    array = array[:, trim:]
    dx = sim['dx']

    ncol = array.shape[0]
    nrow = array.shape[1]

    xc = np.arange(0, ncol*dx, dx)  + dx/2
    yc = np.arange(0, nrow*dx, dx)  + dx/2
    xc, yc = np.meshgrid(xc, yc)
    xc = xc.T
    yc = yc.T

    if isvegc.sum() == 0:
        veg_scale = False  

    if not ax:      
        fig = plt.figure(figsize = (4,6))
        ax = fig.add_subplot(111)
    else:
        fig = plt.gcf()


    if veg_scale == True:
        scale_vals = array[isvegc == True].ravel()
    else: 
        scale_vals =  array.ravel()

    if not cmin:            
        cmin = np.nanmin(scale_vals)
    if not cmax:            
        cmax = np.nanmax(scale_vals)

    bounds = np.linspace(cmin, cmax, 100)
    norm = colors.BoundaryNorm(boundaries=bounds, ncolors=256)    

    zinflplot = ax.pcolormesh( xc.T, yc.T, array.T,
                           norm = norm,
                           edgecolors = "face",
                           cmap=cmap, alpha= 1);

    if colorbar == True:

        divider = make_axes_locatable(ax)
        cax = divider.append_axes('right', size='5%', pad=0.05)

        cb = fig.colorbar(zinflplot,cax = cax,shrink=1)
        cb.set_label(clabel, fontsize = cfontsize)
        cb.ax.tick_params(labelsize=cfontsize) 
    
        tick_locator = ticker.MaxNLocator(nbins=5)
        cb.locator = tick_locator
        cb.update_ticks()

    if plot_veg == True:
      vegplot = ax.scatter(xc+sim.dx/2., yc+sim.dx/2.,
                          s = isvegc*veg_size,
                          c = 'g',                        
                          marker='o', alpha = 0.75)

    ax.set_ylim(yc.min(), yc.max())
    ax.set_xlim(xc.min(), xc.max())
    ax.set_xticks([], []);
    ax.set_yticks([], []);
    ax.spines['right'].set_visible(True)
    ax.spines['top'].set_visible(True)

    if contour_type == 'veg':
        ax = plot_c(isvegc, dx = sim.dx, ax = ax, linewidth = 0.5)
    elif contour_type == 'inv':
        ax = plot_c_inv(isvegc, dx = sim.dx, ax = ax, linewidth = 0.5)
    
    return ax, zinflplot


"""
"""

def colormap_T(sim, array,  ax = None,
             colorbar = True, veg_scale = False,
             clabel = '', 
             cmin = None, cmax = None,           
             veg_size = 2, plot_veg = False,
             cround = None, cfontsize = 16,
             cmap = "Blues"):

    """
    Water rolls from left to right

    Usage: 
    ------
        colormap_T(sim, sim.zinflc,cmap = cmocean.cm.deep)
    """
    isvegc = sim['isvegc'].astype(float)
    dx = sim['dx']

    ncol = array.shape[0]
    nrow = array.shape[1]

    xc = np.arange(0, ncol*dx, dx)  + dx/2
    yc = np.arange(0, nrow*dx, dx)  + dx/2
    xc, yc = np.meshgrid(xc, yc)


    if isvegc.sum() == 0:
        veg_scale = False  

    if not ax:      
        fig = plt.figure(figsize = (6,4))
        ax = fig.add_subplot(111)
    else:
        fig = plt.gcf()


    if veg_scale == True:
        scale_vals = array[isvegc == True].ravel()
    else: 
        scale_vals =  array.ravel()

    if not cmin:            
        cmin = np.nanmin(scale_vals)
    if not cmax:            
        cmax = np.nanmax(scale_vals)

    bounds = np.linspace(cmin, cmax, 100)
    norm = colors.BoundaryNorm(boundaries=bounds, ncolors=256)    

    zinflplot = ax.pcolormesh( yc, xc,  np.flipud(array.T),
                           norm = norm,
                           edgecolors = "face",
                           cmap=cmap, alpha= 1);
    if colorbar == True:

        divider = make_axes_locatable(ax)
        cax = divider.append_axes('right', size='5%', pad=0.05)

        cb = fig.colorbar(zinflplot,cax = cax,shrink=1)
        cb.set_label(clabel, fontsize = cfontsize)
        cb.ax.tick_params(labelsize=cfontsize) 
    
        tick_locator = ticker.MaxNLocator(nbins=5)
        cb.locator = tick_locator
        cb.update_ticks()

    if plot_veg == True:
      vegplot = ax.scatter(xc+sim.dx/2., yc+sim.dx/2.,
                          s = isvegc*veg_size,
                          c = 'g',                        
                          marker='o', alpha = 0.75)

    ax.set_xlim(yc.min(), yc.max())
    ax.set_ylim(xc.min(), xc.max())
    ax.set_xticks([], []);
    ax.set_yticks([], []);

    return ax, zinflplot

"""
"""

def triptych_mask(sim):
    """

    """
    fig, axes = plt.subplots(1,3,figsize= (12,6))
    plt.subplots_adjust(wspace = 0.4)

    for i, label in enumerate(('Vegetation', 
                            'Infiltration depth', 'Max velocity')):
        ax = axes[i]
        ax.set_title(label, fontsize = 16)
        ax.spines['right'].set_visible(True)
        ax.spines['top'].set_visible(True)        

    ax = axes[0]
    veg_pcolor(sim.isvegc, dx  = sim.dx, ax = ax)
    
    ax = axes[1]
    zinfl = sim['zinflc'].copy()
    zinfl[sim.isvegc == 0] = np.nan
    zinflplot = colormap(sim, zinfl, ax = ax,
                         clabel= '$I$ (cm)', cmap = cmocean.cm.deep,
                         colorbar = True, cmin = 0)
    
    bare = sim['isvegc'].astype(float)
    bare[sim.isvegc == 1] = np.nan
    
    ax.pcolor(sim.xc.T, sim.yc.T, bare.T, hatch='xx', alpha = 0);    
       
    ax = axes[2]
    Uplot = colormap(sim,sim['vmax'], ax = ax, 
                        clabel= 'velocity (cm/s)',
                        colorbar = True, cmap = "Blues",
                        cround = 1)
    return fig, axes


def triptych(sim):
    """

    """
    fig, axes = plt.subplots(1,3,figsize= (12,6))
    plt.subplots_adjust(wspace = 0.4)

    for i, label in enumerate(('Vegetation', 
                            'Infiltration depth', 'Max velocity')):
        ax = axes[i]
        ax.set_title(label, fontsize = 16)
        ax.spines['right'].set_visible(True)
        ax.spines['top'].set_visible(True)        

    ax = axes[0]
    veg_points(sim.isvegc, dx  = sim.dx, ax = ax)
    
    ax = axes[1]
    zinfl = sim['zinflc'].copy()
    zinfl[sim.isvegc == 0] = np.nan
    zinflplot = colormap(sim,zinfl, ax = ax,
                         clabel= '$I$ (cm)', 
                         cmap = cmocean.cm.deep,
                         colorbar = True ,cmin = 0)

    ax = axes[2]
    Uplot = colormap(sim,sim['vmax'], ax = ax, 
                        clabel= 'velocity (cm/s)',
                        colorbar = True, cmap = "Blues",
                        cround = 1)
    return fig, axes


def place_AB(axes, xloc = -0.1, yloc = 1.15 ):
    """
    snippet to place As and Bs in figures 
    """
    axes = axes.ravel()
    labels = ['A)', 'B)', 'C)', 'D)', 'E)']
    for i, ax in enumerate(axes):
        ax.text(xloc, yloc, labels[i], transform=ax.transAxes,
          fontsize=16, fontweight='bold', va='top')
    return axes


def quick_hydro(sims):
    """
    """
    plt.figure()
    try:
        for key in sims.keys():
            sim = sims[key]
            t_h = np.arange(len(sim['hydro']))
            plt.plot(t_h/60., sim['hydro']*3.6e3)
    except:
        for key in sims.index:
            sim = sims.loc[key]
            t_h = np.arange(len(sim['hydro']))
            plt.plot(t_h/60., sim['hydro']*3.6e3)           
    plt.xlabel('time (minutes)')
    plt.ylabel('cm/hr')

