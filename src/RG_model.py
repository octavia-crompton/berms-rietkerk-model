import numpy as np
import pandas as pd

class RG:
	def __init__(self, sim, params = {} ):
		"""
		Specify model parameters and constants


		Attributes:
		----------
		#  Relevant to biomass P
		c : g mm^-1 m^-2
			conversion of water uptake by plants to plant growth
		gmax : mm g^-1 m^-2 d^-1
			maximum specific water uptake	    
		k1   : mm
			half saturation constant of water uptake by plants
		Dp : m2 d^-1
			plant dispersal constant
		d : d^-1
			specific loss of plant density due to mortality,
		rmax : d^-1
			maximum intrinsic growth rate

		#  Relevant to soil water W
		rw : d^-1
			specific soil water loss due to evaporation and drainage
		f : - 
			metabolic activity coefficient at zero water availability
		k3 : mm
			soil water scale where plants resume normal activity
		Dw : m^2 d^-1
			diffusion coefficient for soil water
   		alpha : d^-1  
   			maximum infiltration rate 		

		#  Relevant to surface water O
		k2 : g m^-2   
			half saturation constant of water uptake by plants 
		Wo :  --
			minimum surface water infiltration coefficient in the 
			absence of plants
		R  : mm/day
			daily rainfall rate   
		nu : m/day 
			downhill advection parameter 

		"""		
		for k, v in params.items():
		     setattr(self, k, v)

		# Computational domain and time/space mesh
		min_to_day = 1./(24*60.)
		ncol = sim.P.shape[0]
		nrow = sim.P.shape[0]
		storm_duration = sim.tr*min_to_day # min --> days
		storm_intensity = sim.p*10/24.  # cm/hr --> mm/hr --> mm/day
		storm_depth = sim.rainD*10 # cm --> mm

		dx = sim.dx   # grid size, m 
		dy = dx    # m

		dt = .1*min_to_day  # timestep size, min --> days
		timesteps_per_storm = storm_duration/dt

		self.timec = 0.   
		t_final = storm_duration*10  # days
		times = np.arange(0, t_final+dt, dt)

		n_print_times = 20
		self.print_times = times[::int(t_final/dt)/n_print_times]

		  
		self.c = 5      
		self.gmax = 0.1 
		self.k1 = 5     
		self.Dp = 0.01  
		self.d = 0.25   
		self.rmax = (self.gmax*self.c-self.d) 

		#  For the soil water W
		self.rw = 0.4      
		self.f = 0.04      
		self.k3 = 10.      
		self.Dw = 0.01       

		#  For surface water O
		Ksat_mm_day = sim.Ks*10*24.
		self.alpha = Ksat_mm_day/storm_depth/3.

		self.k2 = 5.    
		self.Wo = 0.2   
		self.R = storm_depth/storm_duration     
		self.nu = 5 
	 
		"""
		Initialize matrices for the soil moisture W, surface water O, and 
		biomass density P, and their spatial derivatives.

		Parameters defined in this function are updated as global variables    
		"""

		P = sim.P.copy()
		self.total_rain = 0

		Fx_P = np.zeros([ncol,nrow+1])
		Fx_P[:, 1:-1] = - Dp*(P[:, 1:]-P[:,:-1])/dx 
		Fy_P = np.zeros([ncol+1,nrow])    
		Fy_P[1:-1,:] = - Dp*(P[1:,:]-P[:-1,:])/dy

		LAP_P = (Fx_P[:,:-1]-Fx_P[:,1:])/dx+(Fy_P[:-1,:]-Fy_P[1:,:])/dy

		W = np.zeros([ncol,nrow])*R/rw  # Soil water, mm  

		Fx_W = np.zeros([ncol,nrow+1])
		Fx_W[:, 1:-1] = -Dw*(W[:, 1:]-W[:,:-1])/dx
		Fy_W = np.zeros([ncol+1,nrow])
		Fy_W[1:-1,:] = -Dw*(W[1:,:]-W[:-1,:])/dy

		LAP_W = (Fx_W[:,:-1]-Fx_W[:,1:])/dx+(Fy_W[:-1,:]-Fy_W[1:,:])/dy

		O = np.zeros([ncol,nrow])*R/(alpha*Wo)  # Surface water, mm 
		dOdx = np.zeros([ncol,nrow])

		I = np.zeros([ncol,nrow])
		P_series = []
		O_series = []
		W_series = []    
		I_series = []


# def default_params(update = {}):
#     """
#     Contains default parameters values, which the dictionary 
#     `update` will overwrite.
    

#     """

#     params =  {
#         "alpha" : 0.05,
#         "beta" : 0.5,
#         "k_u" : 20.,
#         "k_l" : 5.,    
#         "r_u" : 0.25,
#         "r_l" : 1.5,                    
#         "S" : 0.5,
#         "dt" : 0.01,
#         "dt_p" : 0.1,            
#         "seed" : 0,
#         "ti" : 1000,        
#         "tmax" : 3000,      
#         "RI" : 60,
#         "ignition_type" : "fixed",   
#         "chi" : 1,                           
#         "severity_type" : "fixed",
#         "severity" : 0.5,
#         "std_severity" : 0.1,
#         "r" : 0.5, 
#         "a" : 0.01,
#         "b" : 0.99
#     } 

#     params.update(update)
#     return params

# def runmodel(param):
    
#     p = RCSR(param)
#     p.run()
#     return p

