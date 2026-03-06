

from plot_functions import *


def fix_3D_axes(ax):
    """
    Set up 3D axes (and get rid of colored axis planes)
    """
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor('w')
    ax.yaxis.pane.set_edgecolor('w')
    ax.zaxis.pane.set_edgecolor('w')
    ax.set_xticks([], []);
    ax.set_zticks([], []);
    ax.set_yticks([], []);
    ax.grid(False)
    
    return ax

"""
Plot veg patterns
"""
def plot_3D_veg_dots(sim):
    """
    Plot veg pattern as dots
    """ 
    fig = plt.figure( figsize = (15, 7))
    ax = fig.add_subplot(111, projection='3d')

    
    ax= fix_3D_axes(ax)
    norm = plt.Normalize()
    colors = cm.Greens(norm(sim.isvegc ))
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

    im = ax.scatter(sim.xc[ sim.isvegc==1], sim.yc[ sim.isvegc==1],
    	sim.yc[sim.isvegc==1],  c = 'g', marker='o', s = 20, alpha =1 )
    ax.set_ylim(0, sim.yc.max())
    ax.set_zlim(0, sim.yc.max())
    
    ax.view_init(20, 195)
    return fig, ax



def plot_3D_veg(sim, trim_at_outlet = 2, plot_infl = False):
    """
    Plot veg pattern as surface
    """
    fig = plt.figure( figsize = (11, 6))
    ax = fig.add_subplot(111, projection='3d')
    
    ax= fix_3D_axes(ax)

    norm = plt.Normalize()
    isveg = sim.isvegc.copy()[:, trim_at_outlet:]
    isveg = isveg.astype(float)

    isveg[isveg ==0] = 0.1
    isveg[isveg ==1] = 0.9
    isveg[0,-1] = 0
    isveg[1,-1] = 1
    veg_colors = cm.Greens(norm(isveg))

    xc = sim.xc[:, trim_at_outlet:]
    yc = sim.yc[:, trim_at_outlet:]
    

    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))
    im = ax.plot_surface(xc, yc+1, yc, facecolors = veg_colors,
                        rstride = 1, cstride = 1,
                        linewidth=0,antialiased=True, shade=False, 
                        alpha = 0.8)

    ax.view_init(25, 195)

    if plot_infl:
        norm = plt.Normalize(vmin = 0)
        colors = cm.Blues(norm(sim.zinflc[:, trim_at_outlet:] ))
        ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

        topo = yc*0
        im = ax.plot_surface(xc, yc, topo, facecolors = colors, 
        rstride = 1, cstride = 1, linewidth=0,antialiased=True, shade=False)
    return fig, ax



def plot_3D_zinflc(sim):
    """

    """
    fig = plt.figure( figsize = (10, 5))
    ax = fig.add_subplot(111, projection='3d')

    ax= fix_3D_axes(ax)

    norm = plt.Normalize(vmin = 0)
    colors = cm.Blues(norm(sim.zinflc[:, 2:] ))
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))
    xc = sim.xc[:, 2:]
    yc = sim.yc[:, 2:]
    topo = yc - yc.min()
    im = ax.plot_surface(xc, yc, topo, 
        facecolors = colors, 
        rstride = 1, cstride = 1, linewidth=0,antialiased=True, shade=False)

    ax.view_init(25, 195)
    return fig, ax

"""
Surface plots with a second plot on the horizontal plane
"""

def plot_3D_infl_veg(sim, zinflc, trim_at_outlet = 2):
    """
    Infiltration plot on the incline, and veg on the horizontal plane
    """
    fig = plt.figure( figsize = (11, 6))
    ax = fig.add_subplot(111, projection='3d')
    
    ax= fix_3D_axes(ax)
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

    norm = plt.Normalize()
    isveg = sim.isvegc.copy()[:, trim_at_outlet:]
    isveg = isveg.astype(float)

    isveg[isveg ==0] = 0.1
    isveg[isveg ==1] = 0.9
    isveg[0,-1] = 0
    isveg[1,-1] = 1
    veg_colors = cm.Greens(norm(isveg))

    xc = sim.xc[:, trim_at_outlet:]
    yc = sim.yc[:, trim_at_outlet:]
    topo = yc
    
    norm = plt.Normalize(vmin = zinflc.min(), vmax = zinflc.max())
    colors = cm.Blues(norm(zinflc[:, trim_at_outlet:] ))
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

    
    im = ax.plot_surface(xc, yc, topo, facecolors = colors, 
    rstride = 1, cstride = 1, linewidth=0,antialiased=False, shade=False)
    
    im = ax.plot_surface(xc, yc, topo*0, facecolors = veg_colors,
                        rstride = 1, cstride = 1,
                        linewidth=0,antialiased=True, shade=False, 
                        alpha = 0.8)

    ax.view_init(25, 195)
    
    return fig


def plot_3D_veg_infl(sim, zinflc, trim_at_outlet = 2):
    """
    Vegetation plot on the incline, and infl on the horizontal plane
    """
    fig = plt.figure( figsize = (11, 6))
    ax = fig.add_subplot(111, projection='3d')
    
    ax= fix_3D_axes(ax)

    norm = plt.Normalize()
    isveg = sim.isvegc.copy()[:, trim_at_outlet:]
    isveg = isveg.astype(float)

    isveg[isveg ==0] = 0.1
    isveg[isveg ==1] = 0.9
    isveg[0,-1] = 0
    isveg[1,-1] = 1
    veg_colors = cm.Greens(norm(isveg))

    xc = sim.xc[:, trim_at_outlet:]
    yc = sim.yc[:, trim_at_outlet:]
    

    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))
    im = ax.plot_surface(xc, yc+1, yc, facecolors = veg_colors,
                        rstride = 1, cstride = 1,
                        linewidth=0,antialiased=True, shade=False, 
                        alpha = 0.8)

    ax.view_init(30, 195)

    norm = plt.Normalize(vmin = zinflc.min(), vmax = zinflc.max())
    colors = cm.Blues(norm(zinflc[:, trim_at_outlet:] ))
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

    topo = yc*0
    im = ax.plot_surface(xc, yc, topo, facecolors = colors, 
    rstride = 1, cstride = 1, linewidth=0,antialiased=True, shade=False)
    
    return fig

def plot_3D_P_infl(sim,  vmax = None):
    """
    Biomass P plot on the incline, and infl on the horizontal plane
    """
    fig = plt.figure(figsize=(12, 5))
    ax = fig.add_subplot(111, projection='3d')

    ax = fix_3D_axes(ax)
    if vmax == None:
        norm = plt.Normalize()
    else: 
        norm = plt.Normalize(vmin = 0, vmax = vmax)
    
    xc = sim.xc[:, 3:]
    yc = sim.yc[:, 3:]
    P = sim.P[:, 3:]   
    colors = cm.Greens(norm(P))
    
    I = sim.zinflc[:, 3:]   
    norm = plt.Normalize(vmin = 0, vmax= 3)
    I_colors = cm.Blues(norm(I))
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

    im = ax.plot_surface(xc, yc+1, yc, facecolors=colors,
                      rstride=1, cstride=1, linewidth=0, antialiased=True, shade=False)

    ax.view_init(25, 195)

    im = ax.plot_surface(xc, yc+1, yc*0, facecolors=I_colors,
                      rstride=1, cstride=1, linewidth=0, antialiased=True, shade=False)


    return fig


"""
Surface plots with option to include a side panel
"""

def plot_3D_P(sim,  vmax = None, side = False):
    """
    Plots biomass P on incline,
    
    Parameters:
    ----------
    sim : pd.Series
        SVE simulation
    vmax : float
        scale color axis
    side : bool
        plot a side panel if true
    """
    fig = plt.figure(figsize=(12, 5))
    ax = fig.add_subplot(111, projection='3d')

    ax = fix_3D_axes(ax)
    if vmax == None:
        norm = plt.Normalize()
    else: 
        norm = plt.Normalize(vmin = 0, vmax = vmax)
    
    xc = sim.xc[:, 3:]
    yc = sim.yc[:, 3:]
    fld = sim.P[:, 3:]   
    colors = cm.Greens(norm(fld))
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))

    im = ax.plot_surface(xc, yc+1, yc, facecolors=colors,
                      rstride=1, cstride=1, linewidth=0, antialiased=True, shade=False)

    ax.view_init(25, 195)

    if side == True:
        xs = yc[0] 
        topo = yc[0]

        water = topo  - fld[1]/2. - 10
        water[water<0]= 0    
        ys = water
        zs = 0    

        verts = []
        verts.append( polygon_above_graph(xs, ys, topo))
        poly = PolyCollection(verts, facecolors=["lightblue"])
        ax.add_collection3d(poly, zs=zs, zdir='x')


        verts = []
        verts.append(polygon_under_graph(xs, ys))

        poly = PolyCollection(verts, facecolors=["tan"])
        ax.add_collection3d(poly, zs=zs, zdir='x')


    return fig


def plot_3D_infl(sim,  vmax = None, side = False):
    """
    Plots infiltration `zinflc` on incline

    Parameters:
    ----------
    sim : pd.Series
        SVE simulation
    vmax : float
        scale color axis
    side : bool
        plot a side panel if true
    """
    fig = plt.figure(figsize=(12, 5))
    ax = fig.add_subplot(111, projection='3d')

    ax = fix_3D_axes(ax)
    
    if vmax == None:
        norm = plt.Normalize()
    else: 
        norm = plt.Normalize(vmin = 0, vmax = vmax)

    fld = sim.zinflc[:, 3:]
    veg = sim.isvegc[:, 3:]

    colors = cm.Blues(norm(fld))

    norm = plt.Normalize()    
    c = cm.Blues(norm(sim.P.ravel()))
    veg_colors = c[sim.isvegc.ravel() == 1, :]
    
    ax.w_xaxis.set_pane_color((1.0, 1.0, 1.0, 1.0))
    
    xc = sim.xc[:, 3:]
    yc = sim.yc[:, 3:]
    
    im = ax.plot_surface(xc, yc+1, yc, facecolors=colors,
                         rstride=1, cstride=1, linewidth=0, 
                         antialiased=True, shade=False)

    ax.view_init(25, 195)
    
    if side == True:
        
        xs = yc[0]
        topo = yc[0]
        water = topo  - fld[1]*10
        water[water<0]= 0    
        ys = water
        zs = 0    

        verts = []
        verts.append( polygon_above_graph(xs, ys, topo))
        poly = PolyCollection(verts, edgecolors = [np.mean(veg_colors, 0)],  
                              facecolors=[np.mean(veg_colors, 0)])
        ax.add_collection3d(poly, zs=zs, zdir='x')

        verts = []
        verts.append(polygon_under_graph(xs, ys))

        poly = PolyCollection(verts, facecolors=["tan"])
        ax.add_collection3d(poly, zs=zs, zdir='x')

    
    return fig

"""
Helper function for side panel
"""
def polygon_above_graph(xs, ys, topo):
    """
    Construct the vertex list which defines the polygon filling the space under
    the (xlist, ylist) line graph.  Assumes the xs are in ascending order.
    
    
    """

    
    verts = [(xs[0],topo[0])]
    [verts.append(d) for d in zip(xs, ys)]
    
    verts.append((xs[-1], topo[-1])) 
    verts.append((xs[10], topo[10]))     
    return verts

def polygon_under_graph(xs, ys):
    """
    Construct the vertex list which defines the polygon filling the space under
    the (xlist, ylist) line graph.  Assumes the xs are in ascending order.
    """
    verts = [(xs[0], 0.)]
    [verts.append(d) for d in zip(xs, ys)]
    verts.append((xs[-1], 0.))
    return verts    