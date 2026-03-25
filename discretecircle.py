# -*- 0coding: utf-8 -*-
"""
Created on Sat Jan 11 19:17:49 2025

@author: UseV
"""
import numpy as np
import matplotlib.pyplot as plt
import math
tp=0.020
r=0.05
size=18000
vzad=0.01
standarddeviation=0
bias=0
svec=np.empty((size,4))
s=np.array([[0.01,0.01,0,0]]).transpose()
A=np.matrix([[1,tp,0,0],[0,1,0,0],[0,0,1,tp],[0,0,0,1]])
B=np.matrix([[tp**2/2,0],[tp,0],[0,tp**2/2],[0,tp]])
def acceleration(xv,yv,r):
    xv=xv+np.random.normal(0,standarddeviation,1).item(0)
    yv=yv+np.random.normal(0,standarddeviation,1).item(0)
    if yv!=0:
        ratio=xv/yv
        ax=math.copysign((xv**2+yv**2)/(r*((1+(ratio)**2)**(1/2))),yv)
        ay=-ax*ratio
    else:
        ax=0
        ay=-math.copysign(xv**2/r,xv)
    mod=(xv**2+yv**2)**(1/2)
    e=vzad-mod
    #ax=ax+xv*e/mod
    #ay=ay+yv*e/mod
    ax=ax+bias
    return np.matrix([[ax, ay]]).transpose()
for ind in range(size):
    svec[ind]=s.flatten()
    s=A@s+B@acceleration(s.item(1), s.item(3), r)
plt.axes().set_aspect('equal')
plt.plot(svec[0:len(svec),0],svec[0:len(svec),2])
plt.title("Położenie; ${\sigma}$="+str(standarddeviation)+" bias="+str(bias))
plt.xlabel("m")
plt.ylabel("m")
plt.savefig("kolko.pdf")
plt.figure()
plt.axes().set_aspect('equal')
plt.plot(svec[0:len(svec),1],svec[0:len(svec),3])
plt.title("Prędkość; ${\sigma}$="+str(standarddeviation)+" bias="+str(bias))
plt.xlabel(r'${\frac{m}{s}}$')
plt.ylabel(r'${\frac{m}{s}}$')
plt.figure()

mod=(svec[0:len(svec),1]**2+svec[0:len(svec),3]**2)**(1/2)
plt.title("Prędkość moduł; ${\sigma}$="+str(standarddeviation)+" bias="+str(bias))
plt.plot(np.arange(size)*tp,mod)
plt.ylabel(r'${\frac{m}{s}}$')
plt.xlabel(r's')
plt.savefig("modulpredkosci.pdf")