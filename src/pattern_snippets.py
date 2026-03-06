
# Temporary, clearing space out of 
def plot_1d_soil_profile:
	fig, ax = plt.subplots(1, figsize = (6,4))
	ind = 0
	x = sim.yc[ind]
	topo = -sim.yc[ind]*0.002

	topo = topo - topo.min()
	W = topo-sim.P[ind:ind+1].mean(0)/200.
	P = topo+sim.P[ind:ind+1].mean(0)/200.
	# W = topo-sim.W[ind-2:ind+2].mean(0)*10

	ax.fill_between(x, W, topo, color = "skyblue", alpha = 0.5)

	ax.fill_between(x, topo-0.8, W, color = "tan", alpha = 0.5)
	ax.plot(x,topo , c = "tan", lw = 2)
	# ax.plot(sim.W[ ind]*100)
	ax.get_yaxis().set_visible( False)
	ax.get_xaxis().set_visible( False)
	ax.spines['bottom'].set_visible(False)
	ax.spines['left'].set_visible(False)

	fig_dir = "/".join([project_dir, "figures", "schematics"])
	fig.savefig('{0}/soil_water.eps'.format(fig_dir),  format='eps', dpi=300, bbox_inches="tight")