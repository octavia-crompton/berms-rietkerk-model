from plot_functions import *

def plot_grid(rg_RF_df, R = 0.8, cmax = 160, suptitle = False):
    """
    Plot a grid of patterns, with varying tr and rainD (constant D)
    """
    smplkeys= rg_RF_df[np.all([ rg_RF_df.R == R], axis = 0)].index 

    fig,axes = plt.subplots(4,4, figsize= (9,16))
    plt.subplots_adjust(hspace  = 0.1)

    for i, ax in enumerate(axes.ravel()):
        key = smplkeys[i]
        sim = rg_RF_df.loc[key]
        d = sim.P.copy()
        fld = d[:, 25:]
        ax, zinflplot = colormap(sim, sim.P,  
            trim = 25, colorbar = False, 
            cmap = 'Greens', ax = ax, cmax = cmax)        
        ax.set_label(key)    
    
    for i in range(4):
        ax = axes[0,i]
        sim = rg_RF_df.loc[ax.get_label()]
        t = ax.set_title(r' $t_R$ = {1:.0f} min'.format(sim["rainD"],
            sim["tr"]), fontsize = 18)

    for i in range(4):
        ax = axes[i,0]
        sim = rg_RF_df.loc[ax.get_label()]
        ax.set_ylabel(r'$d$ = {0:.1f} cm'.format(sim["rainD"], sim["tr"]), 
                      fontsize = 18, rotation = 0)
        ax.yaxis.set_label_coords(-0.43,0.5)

    if suptitle:
        t = plt.suptitle(r"Biomass at 10,000 days ($R$ = {0:.0f} mm)".format(
            R*365), fontsize = 18)
        t.set_y(0.93)
        
    # cbaxes = fig.add_axes([.91, 0.125, 0.013, 0.755]) 
    # cb = fig.colorbar(zinflplot, cax = cbaxes, shrink = 1)
    # cb.set_label('$P$ (g/m$^2$)', fontsize = 18)
    # cb.ax.tick_params(labelsize=18)    

    # tick_locator = ticker.MaxNLocator(nbins=5)
    # cb.locator = tick_locator
    # cb.update_ticks()
                
    return fig

def plot_tr_grid(rg_RF_df, tr = 10, cmax = 160, suptitle= False):
    """
    Plot a grid of patterns, with varying R and rainD (constant tr)
    """
    rg_RF_df_resorted = rg_RF_df.sort_values(["rainD", "R"]).copy()                    
    
    smplkeys= rg_RF_df_resorted[np.all([rg_RF_df_resorted.tr == tr], 
        axis = 0)].index 
    
    fig,axes = plt.subplots(4,6, figsize= (14,16))
    plt.subplots_adjust(hspace  = 0.1)

    for i, ax in enumerate(axes.ravel()):
        key = smplkeys[i]
        ax.set_label(key)    
        sim = rg_RF_df.loc[key]
        d = sim.P[:, 25:] # trim
        ax, zinflplot = colormap(sim, sim.P, colorbar=False, 
            trim = 25, cmap='Greens', ax =ax, cmax = cmax)
        # ax.set_ylim(0, sim.nrow*sim.dx )
    
    for i in range(6):
        ax = axes[0,i]
        sim = rg_RF_df.loc[ax.get_label()]
        ax.set_title(r'$R$ = {0:.0f} mm'.format(sim["R"]*365),
            fontsize = 18)

    for i in range(4):
        ax = axes[i,0]
        sim = rg_RF_df.loc[ax.get_label()]
        ax.set_ylabel(r'$d$ = {0:.1f} cm'.format(sim["rainD"], sim["R"]),  
                      fontsize = 18, rotation = 0)        
        ax.yaxis.set_label_coords(-0.43,0.5)

    # cbaxes = fig.add_axes([.91, 0.125, 0.013, 0.755]) 
    # cb = fig.colorbar(zinflplot, cax = cbaxes, shrink = 1)
    # cb.set_label('$P$ (g/m$^2$)', fontsize = 18)
    # cb.ax.tick_params(labelsize=18)    
    

    # tick_locator = ticker.MaxNLocator(nbins=5)
    # cb.locator = tick_locator
    # cb.update_ticks()
               
    return fig
