import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.animation as animation
import numpy as np

t0=0
t_end=2
dt=0.005

t=np.arange(t0,t_end+dt,dt)

x=800*t

altitude=2

y=np.ones(len(t))*altitude

#animation

frame_amount=len(t)
print(frame_amount)

def update_plot(num):
    
    plane_trajectory.set_data(x[0:num+1],y[0:num+1])
    return plane_trajectory,   

fig=plt.figure(figsize=(16,9),dpi=120,facecolor=(0.8,0.8,0.8))
gs=gridspec.GridSpec(2,2)

#subplot

ax0=fig.add_subplot(gs[0,:],facecolor=(0.9,0.9,0.9))
plane_trajectory,=ax0.plot([],[],'g',linewidth=2)

plt.xlim(x[0],x[-1])
plt.ylim(0,y[0]+1)

plane_ani=animation.FuncAnimation(fig,update_plot,frames=frame_amount,interval=1,repeat=False,blit=True)
plt.show()
