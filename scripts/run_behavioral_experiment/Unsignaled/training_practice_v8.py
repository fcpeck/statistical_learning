
from __future__ import division
from __future__ import print_function
import pylink
import os
import platform
import random
import time
import sys
from EyeLinkCoreGraphicsPsychoPy import EyeLinkCoreGraphicsPsychoPy
from psychopy import visual, core, event, monitors, gui, data, sound
#from PIL import Image  # for preparing the Host backdrop image
from string import ascii_letters, digits
import pandas as pd
import numpy as np
import glob
import copy
from string import ascii_letters, digits
import time
import matplotlib.pyplot as plt
import matplotlib.image as image
from matplotlib.offsetbox import (OffsetImage, AnnotationBbox)
from PIL import Image
from scipy.io import savemat
from functions_v8 import *

def item_practice(win,scn_width,clock,images_folder_path):

    objects_fnames = glob.glob(images_folder_path+'/practice_objects/x/*.png')
    random.shuffle(objects_fnames)

    right_ex_1 = objects_fnames[0]
    right_ex_2 = objects_fnames[1]

    objects_fnames = glob.glob(images_folder_path+'/practice_objects/plus/*.png')
    random.shuffle(objects_fnames)

    left_ex_1 = objects_fnames[0]
    left_ex_2 = objects_fnames[1]

    # resize and reposition the examples for the practice session
    x = 350
    right_ex_1 = visual.ImageStim(win,image=right_ex_1)
    right_ex_1.size = [x,right_ex_1.size[1]/(right_ex_1.size[0]/x)]
    right_ex_1.pos = [0,0]

    right_ex_2 = visual.ImageStim(win,image=right_ex_2)
    right_ex_2.size = [x,right_ex_2.size[1]/(right_ex_2.size[0]/x)]
    right_ex_2.pos = [0,0]

    left_ex_1 = visual.ImageStim(win,image=left_ex_1)
    left_ex_1.size = [x,left_ex_1.size[1]/(left_ex_1.size[0]/x)]
    left_ex_1.pos = [0,0]

    left_ex_2 = visual.ImageStim(win,image=left_ex_2)
    left_ex_2.size = [x,left_ex_2.size[1]/(left_ex_2.size[0]/x)]
    left_ex_2.pos = [0,0]

    msg = visual.TextStim(win, 'There are markings on all of the objects. When you see an object, press the button that corresponds to the marking.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,400])
                                  
      
    one = visual.TextStim(win, 'Press the           button for a PLUS',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,150])
                                  
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-92,150],color=[0,0,1],bold=True)
                                  
    three = visual.TextStim(win, 'Press the         button for an X',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,100])
                                  
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,100],color=[1,0,0],bold=True) 

                                  
    eight = visual.TextStim(win, 'Press continue to try for yourself...',
                                  wrapWidth=scn_width*0.8,height=40,pos=[0,-480])  

    msg.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    eight.draw()
    win.flip()
    event.waitKeys()

    # practice round

    one = visual.TextStim(win, 'Press the           button for a PLUS',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,450])                              
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-92,450],color=[0,0,1],bold=True)                              
    three = visual.TextStim(win, 'Press the         button for an X',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,400])                              
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,400],color=[1,0,0],bold=True)

    # LEFT option
    event.clearEvents()
    left_ex_1.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        left_ex_1.draw()
        win.flip()
        event.waitKeys()
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object has a PLUS.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        left_ex_1.draw()
        win.flip()
        event.waitKeys()

    # RIGHT option
    event.clearEvents()
    right_ex_1.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        right_ex_1.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object has an X.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        right_ex_1.draw()
        win.flip()
        event.waitKeys()

    # LEFT option
    event.clearEvents()
    left_ex_2.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        left_ex_2.draw()
        win.flip()
        event.waitKeys()
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object has a PLUS.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        left_ex_2.draw()
        win.flip()
        event.waitKeys()

    # RIGHT option
    event.clearEvents()
    right_ex_2.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        right_ex_2.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object has an X.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        right_ex_2.draw()
        win.flip()
        event.waitKeys()

    msg = visual.TextStim(win, 'Great job! You will respond to the marking for all of the objects you see.\n\nYou should respond to every object as quickly and accurately as possible.\n\nPlace a finger on the red and blue buttons on the keyboard, and press any key to start the task.',
                                  wrapWidth=scn_width*.8,height=55,pos=[0,0],color=(-1, -1, -1))
    msg.draw()
    win.flip()
    event.waitKeys()



def spiky_practice(win,scn_width,clock,images_folder_path):

    objects_fnames = glob.glob(images_folder_path+'/spiky/*.png')
    random.shuffle(objects_fnames)

    # yes items
    yes_ex_1 = objects_fnames[0]
    yes_ex_2 = objects_fnames[1]
    yes_ex_3 = objects_fnames[2]
    yes_ex_4 = objects_fnames[3]

    objects_fnames = glob.glob(images_folder_path+'/not_spiky/*.png')
    #random.shuffle(objects_fnames)

    # no items
    no_ex_1 = objects_fnames[0]
    no_ex_2 = objects_fnames[1]
    no_ex_3 = objects_fnames[2]
    no_ex_4 = objects_fnames[3]

    # resize and reposition the examples for the first slide
    # resize factor
    x = 250
    yes_ex_1 = visual.ImageStim(win,image=yes_ex_1)
    yes_ex_1.size = [x,yes_ex_1.size[1]/(yes_ex_1.size[0]/x)]
    yes_ex_1.pos = [-430,-300]

    yes_ex_2 = visual.ImageStim(win,image=yes_ex_2)
    yes_ex_2.size = [x,yes_ex_2.size[1]/(yes_ex_2.size[0]/x)]
    yes_ex_2.pos = [-200,-300]

    no_ex_1 = visual.ImageStim(win,image=no_ex_1)
    no_ex_1.size = [x,no_ex_1.size[1]/(no_ex_1.size[0]/x)]
    no_ex_1.pos = [430,-300]

    no_ex_2 = visual.ImageStim(win,image=no_ex_2)
    no_ex_2.size = [x,no_ex_2.size[1]/(no_ex_2.size[0]/x)]
    no_ex_2.pos = [200,-300]

    # resize and reposition the examples for the practice session
    x = 350
    yes_ex_3 = visual.ImageStim(win,image=yes_ex_3)
    yes_ex_3.size = [x,yes_ex_3.size[1]/(yes_ex_3.size[0]/x)]
    yes_ex_3.pos = [0,0]

    yes_ex_4 = visual.ImageStim(win,image=yes_ex_4)
    yes_ex_4.size = [x,yes_ex_4.size[1]/(yes_ex_4.size[0]/x)]
    yes_ex_4.pos = [0,0]

    no_ex_3 = visual.ImageStim(win,image=no_ex_3)
    no_ex_3.size = [x,no_ex_3.size[1]/(no_ex_3.size[0]/x)]
    no_ex_3.pos = [0,0]

    no_ex_4 = visual.ImageStim(win,image=no_ex_4)
    no_ex_4.size = [x,no_ex_4.size[1]/(no_ex_4.size[0]/x)]
    no_ex_4.pos = [0,0]


    msg = visual.TextStim(win, 'For this block, you will answer the question:',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,400])
                                  
    msg2 = visual.TextStim(win, 'Is the object spiky?',
                                  wrapWidth=1800,height=55,pos=[0,320],bold=True)
                                  
      
    one = visual.TextStim(win, 'Press the           button for YES',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,150])
                                  
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,150],color=[0,0,1],bold=True)
                                  
    three = visual.TextStim(win, 'Press the         button for NO',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,100])
                                  
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-45,100],color=[1,0,0],bold=True) 
                                  
    five = visual.TextStim(win, 'Examples:',
                                  wrapWidth=scn_width*0.8,height=60,pos=[0,-50])
                                  
    six = visual.TextStim(win, 'Spiky',
                                  wrapWidth=scn_width*0.8,height=70,pos=[-315,-150])
                                  
    seven = visual.TextStim(win, 'Not spiky',
                                  wrapWidth=scn_width*0.8,height=70,pos=[315,-150])
                                  
    eight = visual.TextStim(win, 'Press continue to try for yourself...',
                                  wrapWidth=scn_width*0.8,height=40,pos=[0,-480])                              


    yes_ex_1.draw()
    yes_ex_2.draw()

    no_ex_1.draw()
    no_ex_2.draw()

    msg.draw()
    msg2.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    five.draw()
    six.draw()
    seven.draw()
    eight.draw()
    win.flip()
    event.waitKeys()


    # practice round

    one = visual.TextStim(win, 'Press the           button for YES',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,450])                              
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,450],color=[0,0,1],bold=True)                              
    three = visual.TextStim(win, 'Press the         button for NO',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,400])                              
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-45,400],color=[1,0,0],bold=True)                               

    # yes option
    event.clearEvents()
    yes_ex_3.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        yes_ex_3.draw()
        win.flip()
        event.waitKeys()
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object IS spiky.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        yes_ex_3.draw()
        win.flip()
        event.waitKeys()
        
    # no option
    event.clearEvents()
    no_ex_3.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        no_ex_3.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object IS NOT spiky.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        no_ex_3.draw()
        win.flip()
        event.waitKeys()
        
    # yes option
    event.clearEvents()
    yes_ex_4.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
            
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        yes_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object IS spiky.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        yes_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
        
    # no option
    event.clearEvents()
    no_ex_4.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()

    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        no_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object IS NOT spiky.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        no_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()

    msg = visual.TextStim(win, 'Great job! You will make these SPIKY judgments for all of the objects you see.\n\nYou should respond to every object as quickly and accurately as possible.\n\nPlace a finger on the red and blue buttons on the keyboard, and press any key to start the task.',
                                  wrapWidth=scn_width*.8,height=55,pos=[0,0],color=(-1, -1, -1))
    msg.draw()
    win.flip()
    event.waitKeys()

def blue_practice(win,scn_width,clock,images_folder_path):

    objects_fnames = glob.glob(images_folder_path+'/blue/*.png')
    random.shuffle(objects_fnames)

    # yes items
    yes_ex_1 = objects_fnames[0]
    yes_ex_2 = objects_fnames[1]
    yes_ex_3 = objects_fnames[2]
    yes_ex_4 = objects_fnames[3]

    objects_fnames = glob.glob(images_folder_path+'/not_blue/*.png')
    #random.shuffle(objects_fnames)

    # no items
    no_ex_1 = objects_fnames[0]
    no_ex_2 = objects_fnames[1]
    no_ex_3 = objects_fnames[2]
    no_ex_4 = objects_fnames[3]

    # resize and reposition the examples for the first slide
    # resize factor
    x = 250
    yes_ex_1 = visual.ImageStim(win,image=yes_ex_1)
    yes_ex_1.size = [x,yes_ex_1.size[1]/(yes_ex_1.size[0]/x)]
    yes_ex_1.pos = [-430,-300]

    yes_ex_2 = visual.ImageStim(win,image=yes_ex_2)
    yes_ex_2.size = [x,yes_ex_2.size[1]/(yes_ex_2.size[0]/x)]
    yes_ex_2.pos = [-200,-300]

    no_ex_1 = visual.ImageStim(win,image=no_ex_1)
    no_ex_1.size = [x,no_ex_1.size[1]/(no_ex_1.size[0]/x)]
    no_ex_1.pos = [430,-300]

    no_ex_2 = visual.ImageStim(win,image=no_ex_2)
    no_ex_2.size = [x,no_ex_2.size[1]/(no_ex_2.size[0]/x)]
    no_ex_2.pos = [200,-300]

    # resize and reposition the examples for the practice session
    x = 350
    yes_ex_3 = visual.ImageStim(win,image=yes_ex_3)
    yes_ex_3.size = [x,yes_ex_3.size[1]/(yes_ex_3.size[0]/x)]
    yes_ex_3.pos = [0,0]

    yes_ex_4 = visual.ImageStim(win,image=yes_ex_4)
    yes_ex_4.size = [x,yes_ex_4.size[1]/(yes_ex_4.size[0]/x)]
    yes_ex_4.pos = [0,0]

    no_ex_3 = visual.ImageStim(win,image=no_ex_3)
    no_ex_3.size = [x,no_ex_3.size[1]/(no_ex_3.size[0]/x)]
    no_ex_3.pos = [0,0]

    no_ex_4 = visual.ImageStim(win,image=no_ex_4)
    no_ex_4.size = [x,no_ex_4.size[1]/(no_ex_4.size[0]/x)]
    no_ex_4.pos = [0,0]


    msg = visual.TextStim(win, 'For this block, you will answer the question:',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,400])
                                  
    msg2 = visual.TextStim(win, 'Is any part of the object blue?',
                                  wrapWidth=1800,height=55,pos=[0,320],bold=True)
                                  
      
    one = visual.TextStim(win, 'Press the           button for YES',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,150])
                                  
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,150],color=[0,0,1],bold=True)
                                  
    three = visual.TextStim(win, 'Press the         button for NO',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,100])
                                  
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-45,100],color=[1,0,0],bold=True) 
                                  
    five = visual.TextStim(win, 'Examples:',
                                  wrapWidth=scn_width*0.8,height=60,pos=[0,-50])
                                  
    six = visual.TextStim(win, 'Contains blue',
                                  wrapWidth=scn_width*0.8,height=60,pos=[-315,-150])
                                  
    seven = visual.TextStim(win, 'No blue',
                                  wrapWidth=scn_width*0.8,height=60,pos=[315,-150])
                                  
    eight = visual.TextStim(win, 'Press continue to try for yourself...',
                                  wrapWidth=scn_width*0.8,height=40,pos=[0,-480])                              


    yes_ex_1.draw()
    yes_ex_2.draw()

    no_ex_1.draw()
    no_ex_2.draw()

    msg.draw()
    msg2.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    five.draw()
    six.draw()
    seven.draw()
    eight.draw()
    win.flip()
    event.waitKeys()

    # practice round

    one = visual.TextStim(win, 'Press the           button for YES',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,450])                              
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,450],color=[0,0,1],bold=True)                              
    three = visual.TextStim(win, 'Press the         button for NO',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,400])                              
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-45,400],color=[1,0,0],bold=True)                               

    # yes option
    event.clearEvents()
    yes_ex_3.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        yes_ex_3.draw()
        win.flip()
        event.waitKeys()
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object IS part blue.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        yes_ex_3.draw()
        win.flip()
        event.waitKeys()
        
    # no option
    event.clearEvents()
    no_ex_3.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        no_ex_3.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object IS NOT part blue.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        no_ex_3.draw()
        win.flip()
        event.waitKeys()
        
    # yes option
    event.clearEvents()
    yes_ex_4.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        yes_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object IS part blue.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        yes_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
        
    # no option
    event.clearEvents()
    no_ex_4.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()

    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        no_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object IS NOT part blue.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        no_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
        
    msg = visual.TextStim(win, 'Great job! You will make these BLUE judgments for all of the objects you see.\n\nYou should respond to every object as quickly and accurately as possible.\n\nPlace a finger on the red and blue buttons on the keyboard, and press any key to start the task.',
                                  wrapWidth=scn_width*.8,height=55,pos=[0,0],color=(-1, -1, -1))
    msg.draw()
    win.flip()
    event.waitKeys()
        

def two_colors_practice(win,scn_width,clock,images_folder_path):

    objects_fnames = glob.glob(images_folder_path+'/two_colors/*.png')
    random.shuffle(objects_fnames)

    # yes items
    yes_ex_1 = objects_fnames[0]
    yes_ex_2 = objects_fnames[1]
    yes_ex_3 = objects_fnames[2]
    yes_ex_4 = objects_fnames[3]

    objects_fnames = glob.glob(images_folder_path+'/not_two_colors/*.png')
    #random.shuffle(objects_fnames)

    # no items
    no_ex_1 = objects_fnames[0]
    no_ex_2 = objects_fnames[1]
    no_ex_3 = objects_fnames[2]
    no_ex_4 = objects_fnames[3]

    # resize and reposition the examples for the first slide
    # resize factor
    x = 250
    yes_ex_1 = visual.ImageStim(win,image=yes_ex_1)
    yes_ex_1.size = [x,yes_ex_1.size[1]/(yes_ex_1.size[0]/x)]
    yes_ex_1.pos = [-430,-300]

    yes_ex_2 = visual.ImageStim(win,image=yes_ex_2)
    yes_ex_2.size = [x,yes_ex_2.size[1]/(yes_ex_2.size[0]/x)]
    yes_ex_2.pos = [-200,-300]

    no_ex_1 = visual.ImageStim(win,image=no_ex_1)
    no_ex_1.size = [x,no_ex_1.size[1]/(no_ex_1.size[0]/x)]
    no_ex_1.pos = [430,-300]

    no_ex_2 = visual.ImageStim(win,image=no_ex_2)
    no_ex_2.size = [x,no_ex_2.size[1]/(no_ex_2.size[0]/x)]
    no_ex_2.pos = [200,-300]

    # resize and reposition the examples for the practice session
    x = 350
    yes_ex_3 = visual.ImageStim(win,image=yes_ex_3)
    yes_ex_3.size = [x,yes_ex_3.size[1]/(yes_ex_3.size[0]/x)]
    yes_ex_3.pos = [0,0]

    yes_ex_4 = visual.ImageStim(win,image=yes_ex_4)
    yes_ex_4.size = [x,yes_ex_4.size[1]/(yes_ex_4.size[0]/x)]
    yes_ex_4.pos = [0,0]

    no_ex_3 = visual.ImageStim(win,image=no_ex_3)
    no_ex_3.size = [x,no_ex_3.size[1]/(no_ex_3.size[0]/x)]
    no_ex_3.pos = [0,0]

    no_ex_4 = visual.ImageStim(win,image=no_ex_4)
    no_ex_4.size = [x,no_ex_4.size[1]/(no_ex_4.size[0]/x)]
    no_ex_4.pos = [0,0]


    msg = visual.TextStim(win, 'For this block, you will answer the question:',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,400])
                                  
    msg2 = visual.TextStim(win, 'Is this object composed of only 2 colors?',
                                  wrapWidth=1800,height=55,pos=[0,290],bold=True)
                                  
      
    one = visual.TextStim(win, 'Press the           button for YES',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,150])
                                  
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,150],color=[0,0,1],bold=True)
                                  
    three = visual.TextStim(win, 'Press the         button for NO',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,100])
                                  
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-45,100],color=[1,0,0],bold=True) 
                                  
    five = visual.TextStim(win, 'Examples:',
                                  wrapWidth=scn_width*0.8,height=60,pos=[0,-50])
                                  
    six = visual.TextStim(win, '2 colors',
                                  wrapWidth=scn_width*0.8,height=60,pos=[-315,-150])
                                  
    seven = visual.TextStim(win, '1 or 3 colors',
                                  wrapWidth=scn_width*0.8,height=60,pos=[315,-150])
                                  
    eight = visual.TextStim(win, 'Press continue to try for yourself...',
                                  wrapWidth=scn_width*0.8,height=40,pos=[0,-480])                              


    yes_ex_1.draw()
    yes_ex_2.draw()

    no_ex_1.draw()
    no_ex_2.draw()

    msg.draw()
    msg2.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    five.draw()
    six.draw()
    seven.draw()
    eight.draw()
    win.flip()
    event.waitKeys()

    # practice round

    one = visual.TextStim(win, 'Press the           button for YES',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,450])                              
    two = visual.TextStim(win, 'BLUE',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-55,450],color=[0,0,1],bold=True)                              
    three = visual.TextStim(win, 'Press the         button for NO',
                                  wrapWidth=scn_width*0.8,height=50,pos=[0,400])                              
    four = visual.TextStim(win, 'RED',
                                  wrapWidth=scn_width*0.8,height=50,pos=[-45,400],color=[1,0,0],bold=True)                               

    # yes option
    event.clearEvents()
    yes_ex_3.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    
#    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        yes_ex_3.draw()
        win.flip()
        event.waitKeys()
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object IS 2 colors.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        yes_ex_3.draw()
        win.flip()
        event.waitKeys()
        
    # no option
    event.clearEvents()
    no_ex_3.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        no_ex_3.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object IS NOT 2 colors.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        no_ex_3.draw()
        win.flip()
        event.waitKeys()
        
    # yes option
    event.clearEvents()
    yes_ex_4.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()
    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
            
    if allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        yes_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Incorrect... this object IS 2 colors.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        yes_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
        
    # no option
    event.clearEvents()
    no_ex_4.draw()
    one.draw()
    two.draw()
    three.draw()
    four.draw()

    win.flip()
    #    allKeys = event.waitKeys(timeStamped=clock)
    while True:
        allKeys = event.waitKeys(timeStamped=clock)
        if allKeys[0][0]=='x' or allKeys[0][0]=='m':
            break
    if allKeys[0][0] == 'm':
        msg = visual.TextStim(win, 'Correct!',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        no_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
    elif allKeys[0][0] == 'x':
        msg = visual.TextStim(win, 'Incorrect... this object IS NOT 2 colors.',
                                  wrapWidth=scn_width*0.8,height=55,pos=[0,-300])
        msg2 = visual.TextStim(win, 'Press any key to continue...',
                                  wrapWidth=scn_width*0.8,height=35,pos=[0,-500])
        no_ex_4.draw()
        msg.draw()
        msg2.draw()
        one.draw()
        two.draw()
        three.draw()
        four.draw()
        win.flip()
        event.waitKeys()
        
    msg = visual.TextStim(win, 'Great job! You will make these TWO COLOR judgments for all of the objects you see.\n\nYou should respond to every object as quickly and accurately as possible.\n\nPlace a finger on the red and blue buttons on the keyboard, and press any key to start the task.',
                                  wrapWidth=scn_width*.8,height=55,pos=[0,0],color=(-1, -1, -1))
    msg.draw()
    win.flip()
    event.waitKeys()
        