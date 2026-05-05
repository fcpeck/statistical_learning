# MC SL
# Author: Fleming Peck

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
from functions_v7 import *
from training_practice_v7 import *
from mssl_phase_functions_v7 import *

import warnings
warnings.filterwarnings("ignore")

# for easier back and forth between personal and experiment computers
if os.path.exists('/Users/clewettlab/Desktop/Study/results'):
    images_folder_path = '/Users/clewettlab/Desktop/Study/study_objects'
    save_folder_path = '/Users/clewettlab/Desktop/Study/results'
elif os.path.exists('/Users/flemingpeck/Desktop/Projects/MC_SL/results'):
    images_folder_path = '/Users/flemingpeck/Desktop/Projects/MC_SL/study_objects'
    save_folder_path = '/Users/flemingpeck/Desktop/Projects/MC_SL/results'
else:
    print('UNABLE TO IDENTIFY IMAGES AND RESULTS')
    
# Switch to the script folder
script_path = os.path.dirname(sys.argv[0])
if len(script_path) != 0:
    os.chdir(script_path)

clock = core.Clock()

# Show only critical log message in the PsychoPy console
from psychopy import logging
logging.console.setLevel(logging.CRITICAL)

# get subject iD
dlg = gui.Dlg('Enter experiment information')
dlg.addText('Experiment information')
dlg.addField('Subject ID:',999)
dlg.addField('Debugging mode?:',0)
ok_data = dlg.show()

subj = ok_data[0]
edf_fname = 'SL_'+str(subj)

use_retina = False

if ok_data[1] == 0:
    dummy_mode = False
else:
    dummy_mode = True

full_screen = True

# Open a window, be sure to specify monitor parameters
mon = monitors.Monitor('myMonitor', width=53.0, distance=73.0)
win = visual.Window(fullscr=full_screen,
                    monitor=mon,
                    winType='pyglet',
                    units='pix')
                    
                    
# get the native screen resolution used by PsychoPy
scn_width, scn_height = win.size
print('screen width:')
print(scn_width)
print('screen hieght:')
print(scn_height)
# resolution fix for Mac retina displays
if 'Darwin' in platform.system():
    if use_retina:
        scn_width = int(scn_width/2.0)
        scn_height = int(scn_height/2.0)
        
msg = visual.TextStim(win, 'Setting up....')
msg.draw()
win.flip()

# results folder
results_folder = save_folder_path
if not os.path.exists(results_folder):
    os.makedirs(results_folder)
    
time_str = time.strftime("_%Y_%m_%d_%H_%M", time.localtime())
session_identifier = str(subj)+'_MSSL_' + time_str

session_folder = save_folder_path + '/'+session_identifier
os.makedirs(session_folder)


############ SETUP EYELINK ##############

if dummy_mode:
    el_tracker = pylink.EyeLink(None)
else:
    try:
        el_tracker = pylink.EyeLink("100.1.1.1")
    except RuntimeError as error:
        print('ERROR:', error)
        core.quit()
        sys.exit()

# Step 2: Open an EDF data file on the Host PC
edf_file = edf_fname + ".EDF"
try:
    el_tracker.openDataFile(edf_file)
except RuntimeError as err:
    print('ERROR:', err)
    # close the link if we have one open
    if el_tracker.isConnected():
        el_tracker.close()
    core.quit()
    sys.exit()

preamble_text = 'RECORDED BY %s' % os.path.basename(__file__)
el_tracker.sendCommand("add_file_preamble_text '%s'" % preamble_text)

el_tracker.setOfflineMode()

# Get the software version
eyelink_ver = 0  # set version to 0, in case running in Dummy mode
if not dummy_mode:
    vstr = el_tracker.getTrackerVersionString()
    eyelink_ver = int(vstr.split()[-1].split('.')[0])
    # print out some version info in the shell
    print('Running experiment on %s, version %d' % (vstr, eyelink_ver))

file_event_flags = 'LEFT,RIGHT,FIXATION,SACCADE,BLINK,MESSAGE,BUTTON,INPUT'
link_event_flags = 'LEFT,RIGHT,FIXATION,SACCADE,BLINK,BUTTON,FIXUPDATE,INPUT'
if eyelink_ver > 3:
    file_sample_flags = 'LEFT,RIGHT,GAZE,HREF,RAW,AREA,HTARGET,GAZERES,BUTTON,STATUS,INPUT'
    link_sample_flags = 'LEFT,RIGHT,GAZE,GAZERES,AREA,HTARGET,STATUS,INPUT'
else:
    file_sample_flags = 'LEFT,RIGHT,GAZE,HREF,RAW,AREA,GAZERES,BUTTON,STATUS,INPUT'
    link_sample_flags = 'LEFT,RIGHT,GAZE,GAZERES,AREA,STATUS,INPUT'
el_tracker.sendCommand("file_event_filter = %s" % file_event_flags)
el_tracker.sendCommand("file_sample_data = %s" % file_sample_flags)
el_tracker.sendCommand("link_event_filter = %s" % link_event_flags)
el_tracker.sendCommand("link_sample_data = %s" % link_sample_flags)

# Choose a calibration type, H3, HV3, HV5, HV13 (HV = horizontal/vertical),
el_tracker.sendCommand("calibration_type = HV13")
        
## Pass the display pixel coordinates (left, top, right, bottom) to the tracker
## see the EyeLink Installation Guide, "Customizing Screen Settings"
el_coords = "screen_pixel_coords = 0 0 %d %d" % (scn_width - 1, scn_height - 1)
el_tracker.sendCommand(el_coords)
#
## Write a DISPLAY_COORDS message to the EDF file
## Data Viewer needs this piece of info for proper visualization, see Data
## Viewer User Manual, "Protocol for EyeLink Data to Viewer Integration"
dv_coords = "DISPLAY_COORDS  0 0 %d %d" % (scn_width - 1, scn_height - 1)
el_tracker.sendMessage(dv_coords)

## FP: make sure calibration settings make sense:
el_tracker.sendMessage("calibration_area_proportion 0.88 0.83")
el_tracker.sendMessage("validation_area_proportion 0.88 0.83")


#
## Configure a graphics environment (genv) for tracker calibration
genv = EyeLinkCoreGraphicsPsychoPy(el_tracker, win)
print(genv)  # print out the version number of the CoreGraphics library
#
## Set background and foreground colors for the calibration target
## in PsychoPy, (-1, -1, -1)=black, (1, 1, 1)=white, (0, 0, 0)=mid-gray
foreground_color = (-1, -1, -1)
background_color = win.color
genv.setCalibrationColors(foreground_color, background_color)

# Use a picture as the calibration target
genv.setTargetType('picture')
genv.setPictureTarget(os.path.join('images', 'fixTarget.bmp'))

# Each parameter could be ''--default sound, 'off'--no sound, or a wav file
genv.setCalibrationSounds('', '', '')

# resolution fix for macOS retina display issues
if use_retina:
    genv.fixMacRetinaDisplay()

# Request Pylink to use the PsychoPy window we opened above for calibration
pylink.openGraphicsEx(genv)

fixation = visual.ImageStim(win,image=images_folder_path+'/fixTarget.jpg')

####### SETUP #######
[c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img,
    c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,
    c1_p5_i2_pos,
    c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,
    c2_p5_i2_pos,
    decoy_imgs,context_colors,context_color_labels] = setup(images_folder_path,session_folder,win)


####### DEMOGRAPHICS #######
demographics(win,scn_width,session_folder)

####### CALIBRATION #######

msg = visual.TextStim(win, 'First, we will calibrate the eye tracker.\n\nPress the spacebar when you are looking at the circle on the screen.\n\nPress any key to start.',
                              wrapWidth=scn_width*0.8,height=50,color=[1,1,1])
msg.draw()
win.flip()
event.waitKeys()
win.flip()

savemat(session_folder+'/experiment_version_7.mat',pd.DataFrame())

if not dummy_mode:
    try:
        el_tracker.doTrackerSetup()
    except RuntimeError as err:
        print('ERROR:',err)
        el_tracker.exitCalibration()


 
####### EXPOSURE #######
exposure(win,el_tracker,scn_width,clock,session_folder,images_folder_path,genv,session_identifier,edf_file,
    c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img,
    decoy_imgs,fixation,context_colors,context_color_labels)

####### TEST PHASE 1 - SEQUENCES #######
test_phase_1(win,el_tracker,scn_width,clock,session_folder,images_folder_path,genv,session_identifier,edf_file,
        c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img,
    c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,
    c1_p5_i2_pos,
    c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,
    c2_p5_i2_pos,
    decoy_imgs,fixation,context_colors,context_color_labels)

####### TEST PHASE 2 - QUESTIONS #######
test_phase_2(win,session_folder)

####### TEST PHASE 3 - SELECTION #######
test_phase_3(win,el_tracker,scn_width,clock,session_folder,images_folder_path,
    c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img)
    
####### SELF REPORT #######
final_questions(win,session_folder)   

####### END EXPERIMENT #######
terminate_task(win,genv,session_folder,session_identifier,edf_file)

