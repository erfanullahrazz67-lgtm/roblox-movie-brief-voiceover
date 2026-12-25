import sys;from snd import *
m=Mix(17.0);m.voice("shot01_milo_take2",1.0,.72);m.voice("shot02_jace_take2",6.0,.8,.1);m.voice("shot03_milo_take2",8.45,.75);m.voice("shot04_jace_take2",11.75,.75)
m.tone(.012);m.sizzle([(0,.05),(5.6,.045),(17,.035)]);m.bubble(0,17,.022);m.crowd([(0,.010),(5.6,.010),(5.95,.035),(7.6,.012),(17,.012)])
m.clink(3.38,.012,0,.7);m.clink(5.05,.03,.1);m.door(5.65,.05);m.thump(5.7,.16,80)
for i in range(4):m.thump(5.85+i*.40,.13,95,.1)
for i in range(3):m.thump(15.5+i*.42,.10,95,.3)
m.cloth(4.6,.6);m.cloth(14.1,.8,.03,.2);m.clink(13.72,.02,.1);m.clink(14.15,.02,.15)
# warm kitchen music: soft piano over strings in C, turning dark on the smirk
CH=[(48,[64,67,72,76]),(45,[60,64,69,72]),(41,[60,65,69,72]),(43,[59,62,67,74])]
for b in range(7):
    a=b*2.0;r,c=CH[b%4]
    m.note("strings",r,a,1.9,.012);m.note("strings",c[0],a,1.9,.008)
    for i,q in enumerate((0,1,2,3,2,1)):m.note("piano",c[q],a+i/3,.5,.028 if i else .036,-.2+.1*q)
m.riser(13.9,14.85,.02)
for n in(33,45,48,51):m.note("strings",n,14.75,2.0,.022)
m.note("piano",33,14.8,2,.09);m.note("piano",75,15.4,1.4,.03);m.note("piano",74,15.9,1.0,.03);m.out(sys.argv[1])
