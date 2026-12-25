import sys;from snd import *
m=Mix(14.5);m.voice("shot11_dad_take1",.35,.88,.05);m.tone(.010);m.cloth(.35,.45,.05,.1);m.thump(.62,.2,60,.1);m.laugh(2.2,7.6,.15);m.laugh(2.9,8.8,.07,7);m.thump(.75,.06,95,-.2);m.cloth(4.4,.8,.018,-.1)
S=[(62,57),(60,57),(58,53),(57,50)]
for i,(a,b) in enumerate(S):m.note("strings",b-12,5.0+i*1.5,1.6,.016);m.note("strings",b,5.0+i*1.5,1.6,.012)
for n,a,l in((69,5.2,1.2),(74,6.0,.8),(72,6.7,1.2),(69,7.5,.9),(70,8.1,1.3),(65,9.0,.9),(64,9.6,1.2)):m.note("piano",n,a,l,.075)
m.riser(9.9,11.0,.05);m.hit(11.05,.42);m.hit(11.55,.42)
for n in(38,50,57,62,65):m.note("strings",n,11.1,2.8,.022)
m.out(sys.argv[1],.6)
