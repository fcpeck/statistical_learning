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
from training_practice_v8 import *

import warnings
warnings.filterwarnings("ignore")

def setup(images_folder_path,session_folder,win):


    # randomly select objects from file

    # THIS NEEDS TO CHANGE TOO
    objects_fnames = glob.glob(images_folder_path+'/study_objects/*.png')
    random.shuffle(objects_fnames)
    print(objects_fnames)

    # 1
    c1_p1_i1 = objects_fnames[0]
    c2_p1_i1 = objects_fnames[0]
    c1_p1_i2 = objects_fnames[1]
    c2_p1_i2 = objects_fnames[1]

    # SWAP #

    # 2
    c1_p2_i1 = objects_fnames[2]
    c2_p2_i1 = objects_fnames[2]

    c1_p2_i2 = objects_fnames[5]
    c2_p2_i2 = objects_fnames[7]

    # 3
    c1_p3_i1 = objects_fnames[3]
    c2_p3_i1 = objects_fnames[3]

    c1_p3_i2 = objects_fnames[6]
    c2_p3_i2 = objects_fnames[5]

    # 4
    c1_p4_i1 = objects_fnames[4]
    c2_p4_i1 = objects_fnames[4]

    c1_p4_i2 = objects_fnames[7]
    c2_p4_i2 = objects_fnames[6]

    ## SPEC ##

    # 5
    c1_p5_i1 = objects_fnames[8]   
    c2_p5_i1 = objects_fnames[8]

    c1_p5_i2 = objects_fnames[9]
    c2_p5_i2 = objects_fnames[10]


    ## CONTROL ##


    # WORKAROUND FOR PAIRS NOT USED!
    c1_p6_i1 = images_folder_path+'/example_objects/object_10.png'
    c2_p6_i1 = images_folder_path+'/example_objects/object_10.png'

    c1_p6_i2 = images_folder_path+'/example_objects/object_10.png'
    c2_p6_i2 = images_folder_path+'/example_objects/object_10.png'

    c1_p7_i1 = images_folder_path+'/example_objects/object_10.png'
    c2_p7_i1 = images_folder_path+'/example_objects/object_10.png'

    c1_p7_i2 = images_folder_path+'/example_objects/object_10.png'
    c2_p7_i2 = images_folder_path+'/example_objects/object_10.png'


    ######### ASSIGN IMAGE POSITIONS #########

    # left, top, bottom, right
    positions = [0,1,2,3]

    while True:

        # distribution of first items
        first_items = np.append(random.sample(positions,4),random.sample(positions,1))

        c1_p1_i1_pos = first_items[0]
        c2_p1_i1_pos = first_items[0]

        c1_p2_i1_pos = first_items[1]
        c2_p2_i1_pos = first_items[1]

        c1_p3_i1_pos = first_items[2]
        c2_p3_i1_pos = first_items[2]

        c1_p4_i1_pos = first_items[3]
        c2_p4_i1_pos = first_items[3]

        c1_p5_i1_pos = first_items[4]
        c2_p5_i1_pos = first_items[4]


        # control second item - not same position as first item
        candidate_positions = np.zeros(4)+1
        candidate_positions[c1_p1_i1_pos] = 0
        possible_positions = np.array(positions)[np.where(candidate_positions==1)[0]]
        c1_p1_i2_pos = random.sample(list(possible_positions),1)[0]
        c2_p1_i2_pos = c1_p1_i2_pos

        # swap second items

        # for second pair
        candidate_positions = np.zeros(4)+1
        candidate_positions[c1_p2_i1_pos] = 0
        candidate_positions[c2_p3_i1_pos] = 0
        possible_positions = np.array(positions)[np.where(candidate_positions==1)[0]]
        random.shuffle(possible_positions)
        c1_p2_i2_pos = possible_positions[0]
        c2_p3_i2_pos = c1_p2_i2_pos

        # for third pair
        candidate_positions = np.zeros(4)+1
        candidate_positions[c1_p3_i1_pos] = 0
        candidate_positions[c2_p4_i1_pos] = 0
        candidate_positions[c1_p2_i2_pos] = 0
        possible_positions = np.array(positions)[np.where(candidate_positions==1)[0]]
        random.shuffle(possible_positions)
        c1_p3_i2_pos = possible_positions[0]
        c2_p4_i2_pos = c1_p3_i2_pos


        # for fourth pair
        candidate_positions = np.zeros(4)+1
        candidate_positions[c1_p4_i1_pos] = 0
        candidate_positions[c2_p2_i1_pos] = 0
        candidate_positions[c1_p2_i2_pos] = 0
        candidate_positions[c1_p3_i2_pos] = 0
        possible_positions = np.array(positions)[np.where(candidate_positions==1)[0]]
        if len(possible_positions)==0:
            continue
        random.shuffle(possible_positions)
        c1_p4_i2_pos = possible_positions[0]
        c2_p2_i2_pos = c1_p4_i2_pos

        # specific
        candidate_positions = np.zeros(4)+1
        candidate_positions[c1_p5_i1_pos] = 0
        possible_positions = np.array(positions)[np.where(candidate_positions==1)[0]]
        random.shuffle(possible_positions)
        c1_p5_i2_pos = possible_positions[0]

        candidate_positions = np.zeros(4)+1
        candidate_positions[c1_p5_i1_pos] = 0
        candidate_positions[c1_p5_i2_pos] = 0
        possible_positions = np.array(positions)[np.where(candidate_positions==1)[0]]
        random.shuffle(possible_positions)
        c2_p5_i2_pos = possible_positions[0]

        # ensure distribution of item 2
        c1_item2 = [c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,c1_p5_i2_pos]
        c2_item2 = [c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,c2_p5_i2_pos]
        
        if len(np.unique(c1_item2,return_counts=True)[0]) != 4 or len(np.unique(c2_item2,return_counts=True)[0]) != 4:
            continue
          
        
        # break loop if the end is reached
        break

    #### ASSIGN PERCEPTUAL QUESTIONS ####

    # there are five left
    item1_directions = np.append(['plus']*3,['x']*3)
    random.shuffle(item1_directions)
    item1_directions = item1_directions[:5]

    c1_p1_i1_direction = item1_directions[0]
    c2_p1_i1_direction = item1_directions[0]

    c1_p2_i1_direction = item1_directions[1]
    c2_p2_i1_direction = item1_directions[1]

    c1_p3_i1_direction = item1_directions[2]
    c2_p3_i1_direction = item1_directions[2]

    c1_p4_i1_direction = item1_directions[3]
    c2_p4_i1_direction = item1_directions[3]

    c1_p5_i1_direction = item1_directions[4]
    c2_p5_i1_direction = item1_directions[4]

    # there are six right
    item2_directions = np.append(['plus']*3,['x']*3)
    random.shuffle(item2_directions)

    c1_p1_i2_direction = item2_directions[0]
    c2_p1_i2_direction = item2_directions[0]

    c1_p2_i2_direction = item2_directions[1]
    c2_p2_i2_direction = item2_directions[3]

    c1_p3_i2_direction = item2_directions[2]
    c2_p3_i2_direction = item2_directions[1]

    c1_p4_i2_direction = item2_directions[3]
    c2_p4_i2_direction = item2_directions[2]

    c1_p5_i2_direction = item2_directions[4]
    c2_p5_i2_direction = item2_directions[4]


    ####### SAVE PAIR INFO #########

    c1_pos = [c1_p1_i1_pos,c1_p2_i1_pos,c1_p3_i1_pos,c1_p4_i1_pos,c1_p5_i1_pos,
          c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,c1_p5_i2_pos]

    c2_pos = [c2_p1_i1_pos,c2_p2_i1_pos,c2_p3_i1_pos,c2_p4_i1_pos,c2_p5_i1_pos,
          c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,c2_p5_i2_pos]

    c1_identity = [c1_p1_i1,c1_p2_i1,c1_p3_i1,c1_p4_i1,c1_p5_i1,
          c1_p1_i2,c1_p2_i2,c1_p3_i2,c1_p4_i2,c1_p5_i2]

    c2_identity = [c2_p1_i1,c2_p2_i1,c2_p3_i1,c2_p4_i1,c2_p5_i1,
          c2_p1_i2,c2_p2_i2,c2_p3_i2,c2_p4_i2,c2_p5_i2]

    c1_direction = np.append(item1_directions,[c1_p1_i2_direction,c1_p2_i2_direction,c1_p3_i2_direction,c1_p4_i2_direction,c1_p5_i2_direction])
    c2_direction = np.append(item1_directions,[c2_p1_i2_direction,c2_p2_i2_direction,c2_p3_i2_direction,c2_p4_i2_direction,c2_p5_i2_direction])

    pos = np.append(c1_pos,c2_pos)
    identity = np.append(c1_identity,c2_identity)
    for i in range(len(identity)):
        identity[i] = identity[i].split('/')[-1]
    context = np.append(['C1']*len(c1_pos),['C2']*len(c1_pos))
    pair = [1,2,3,4,5,1,2,3,4,5,1,2,3,4,5,1,2,3,4,5]
    item = [1,1,1,1,1,2,2,2,2,2,
           1,1,1,1,1,2,2,2,2,2]
    direction = np.append(c1_direction,c2_direction)
        
    pair_info = pd.DataFrame()
    pair_info['Context'] = context
    pair_info['PairNum'] = pair
    pair_info['ItemNum'] = item
    pair_info['Identity'] = identity
    pair_info['Position'] = pos
    pair_info['Marker'] = direction

    pair_info.to_csv(session_folder+'/pair_info.csv')
        

    ############ LOAD IMAGES / ADD POSITION #############

    # resize factor
    x = 350

    # positions = left, top, bottom, right
    x_coords = [-300,0,0,300]
    y_coords = [0,300,-300,0]

    # print(images_folder_path)
    print(images_folder_path+'/with_markers/'+c1_p1_i1.split('.')[0].split('/')[-1]+'_'+c1_p1_i1_direction+'.png')
    # 1
    c1_p1_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p1_i1.split('.')[0].split('/')[-1]+'_'+c1_p1_i1_direction+'.png')
    c1_p1_i1_img.size = [x,c1_p1_i1_img.size[1]/(c1_p1_i1_img.size[0]/x)]
    c1_p1_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p1_i2.split('.')[0].split('/')[-1]+'_'+c1_p1_i2_direction+'.png')
    c1_p1_i2_img.size = [x,c1_p1_i2_img.size[1]/(c1_p1_i2_img.size[0]/x)]

    c2_p1_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p1_i1.split('.')[0].split('/')[-1]+'_'+c2_p1_i1_direction+'.png')
    c2_p1_i1_img.size = [x,c2_p1_i1_img.size[1]/(c2_p1_i1_img.size[0]/x)]
    c2_p1_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p1_i2.split('.')[0].split('/')[-1]+'_'+c2_p1_i2_direction+'.png')
    c2_p1_i2_img.size = [x,c2_p1_i2_img.size[1]/(c2_p1_i2_img.size[0]/x)]

    c1_p1_i1_img.pos = [x_coords[c1_p1_i1_pos],y_coords[c1_p1_i1_pos]]
    c1_p1_i2_img.pos = [x_coords[c1_p1_i2_pos],y_coords[c1_p1_i2_pos]]
    c2_p1_i1_img.pos = [x_coords[c2_p1_i1_pos],y_coords[c2_p1_i1_pos]]
    c2_p1_i2_img.pos = [x_coords[c2_p1_i2_pos],y_coords[c2_p1_i2_pos]]

    # 2 
    c1_p2_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p2_i1.split('.')[0].split('/')[-1]+'_'+c1_p2_i1_direction+'.png')
    c1_p2_i1_img.size = [x,c1_p2_i1_img.size[1]/(c1_p2_i1_img.size[0]/x)]
    c1_p2_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p2_i2.split('.')[0].split('/')[-1]+'_'+c1_p2_i2_direction+'.png')
    c1_p2_i2_img.size = [x,c1_p2_i2_img.size[1]/(c1_p2_i2_img.size[0]/x)]

    c2_p2_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p2_i1.split('.')[0].split('/')[-1]+'_'+c2_p2_i1_direction+'.png')
    c2_p2_i1_img.size = [x,c2_p2_i1_img.size[1]/(c2_p2_i1_img.size[0]/x)]
    c2_p2_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p2_i2.split('.')[0].split('/')[-1]+'_'+c2_p2_i2_direction+'.png')
    c2_p2_i2_img.size = [x,c2_p2_i2_img.size[1]/(c2_p2_i2_img.size[0]/x)]

    c1_p2_i1_img.pos = [x_coords[c1_p2_i1_pos],y_coords[c1_p2_i1_pos]]
    c1_p2_i2_img.pos = [x_coords[c1_p2_i2_pos],y_coords[c1_p2_i2_pos]]
    c2_p2_i1_img.pos = [x_coords[c2_p2_i1_pos],y_coords[c2_p2_i1_pos]]
    c2_p2_i2_img.pos = [x_coords[c2_p2_i2_pos],y_coords[c2_p2_i2_pos]]

    # 3 
    c1_p3_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p3_i1.split('.')[0].split('/')[-1]+'_'+c1_p3_i1_direction+'.png')
    c1_p3_i1_img.size = [x,c1_p3_i1_img.size[1]/(c1_p3_i1_img.size[0]/x)]
    c1_p3_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p3_i2.split('.')[0].split('/')[-1]+'_'+c1_p3_i2_direction+'.png')
    c1_p3_i2_img.size = [x,c1_p3_i2_img.size[1]/(c1_p3_i2_img.size[0]/x)]

    c2_p3_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p3_i1.split('.')[0].split('/')[-1]+'_'+c2_p3_i1_direction+'.png')
    c2_p3_i1_img.size = [x,c2_p3_i1_img.size[1]/(c2_p3_i1_img.size[0]/x)]
    c2_p3_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p3_i2.split('.')[0].split('/')[-1]+'_'+c2_p3_i2_direction+'.png')
    c2_p3_i2_img.size = [x,c2_p3_i2_img.size[1]/(c2_p3_i2_img.size[0]/x)]

    c1_p3_i1_img.pos = [x_coords[c1_p3_i1_pos],y_coords[c1_p3_i1_pos]]
    c1_p3_i2_img.pos = [x_coords[c1_p3_i2_pos],y_coords[c1_p3_i2_pos]]
    c2_p3_i1_img.pos = [x_coords[c2_p3_i1_pos],y_coords[c2_p3_i1_pos]]
    c2_p3_i2_img.pos = [x_coords[c2_p3_i2_pos],y_coords[c2_p3_i2_pos]]

    # 4
    c1_p4_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p4_i1.split('.')[0].split('/')[-1]+'_'+c1_p4_i1_direction+'.png')
    c1_p4_i1_img.size = [x,c1_p4_i1_img.size[1]/(c1_p4_i1_img.size[0]/x)]
    c1_p4_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p4_i2.split('.')[0].split('/')[-1]+'_'+c1_p4_i2_direction+'.png')
    c1_p4_i2_img.size = [x,c1_p4_i2_img.size[1]/(c1_p4_i2_img.size[0]/x)]

    c2_p4_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p4_i1.split('.')[0].split('/')[-1]+'_'+c2_p4_i1_direction+'.png')
    c2_p4_i1_img.size = [x,c2_p4_i1_img.size[1]/(c2_p4_i1_img.size[0]/x)]
    c2_p4_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p4_i2.split('.')[0].split('/')[-1]+'_'+c2_p4_i2_direction+'.png')
    c2_p4_i2_img.size = [x,c2_p4_i2_img.size[1]/(c2_p4_i2_img.size[0]/x)]

    c1_p4_i1_img.pos = [x_coords[c1_p4_i1_pos],y_coords[c1_p4_i1_pos]]
    c1_p4_i2_img.pos = [x_coords[c1_p4_i2_pos],y_coords[c1_p4_i2_pos]]
    c2_p4_i1_img.pos = [x_coords[c2_p4_i1_pos],y_coords[c2_p4_i1_pos]]
    c2_p4_i2_img.pos = [x_coords[c2_p4_i2_pos],y_coords[c2_p4_i2_pos]]

    # 5
    c1_p5_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p5_i1.split('.')[0].split('/')[-1]+'_'+c1_p5_i1_direction+'.png')
    c1_p5_i1_img.size = [x,c1_p5_i1_img.size[1]/(c1_p5_i1_img.size[0]/x)]
    c1_p5_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c1_p5_i2.split('.')[0].split('/')[-1]+'_'+c1_p5_i2_direction+'.png')
    c1_p5_i2_img.size = [x,c1_p5_i2_img.size[1]/(c1_p5_i2_img.size[0]/x)]

    c2_p5_i1_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p5_i1.split('.')[0].split('/')[-1]+'_'+c2_p5_i1_direction+'.png')
    c2_p5_i1_img.size = [x,c2_p5_i1_img.size[1]/(c2_p5_i1_img.size[0]/x)]
    c2_p5_i2_img = image = visual.ImageStim(win,image=images_folder_path+'/with_markers/'+c2_p5_i2.split('.')[0].split('/')[-1]+'_'+c2_p5_i2_direction+'.png')
    c2_p5_i2_img.size = [x,c2_p5_i2_img.size[1]/(c2_p5_i2_img.size[0]/x)]

    c1_p5_i1_img.pos = [x_coords[c1_p5_i1_pos],y_coords[c1_p5_i1_pos]]
    c1_p5_i2_img.pos = [x_coords[c1_p5_i2_pos],y_coords[c1_p5_i2_pos]]
    c2_p5_i1_img.pos = [x_coords[c2_p5_i1_pos],y_coords[c2_p5_i1_pos]]
    c2_p5_i2_img.pos = [x_coords[c2_p5_i2_pos],y_coords[c2_p5_i2_pos]]


    ############ LOAD DECOYS #############

    # resize factor
    x = 300

    # positions = left, top, bottom, right
    x_coords = [-300,0,0,300]
    y_coords = [0,300,-300,0]

    objects_fnames = glob.glob(images_folder_path+'/novel_objects_scrambled/*.png')

    idx = 0
    file = objects_fnames[idx].split('.')[0]
    obj = file.split('/')[-1]
    obj = obj.split('.'[0])
    decoy_img  = visual.ImageStim(win,image=objects_fnames[idx],name=obj)
    decoy_img.size = [x,decoy_img.size[1]/(decoy_img.size[0]/x)]

    decoy_imgs = [decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img,decoy_img]

    for i in range(len(decoy_imgs)-1):
        files = objects_fnames[i+1].split('.')[0]
        obj = file.split('/')[-1]
        obj = obj.split('.'[0])
        decoy_img  = visual.ImageStim(win,image=objects_fnames[i+1],name=obj)
        decoy_img.size = [x,decoy_img.size[1]/(decoy_img.size[0]/x)]
        decoy_imgs[i+1] = decoy_img
        
    context_colors = ['Black','White']
    context_codes = [[-1,-1,-1],[1,1,1]]
    x = [0,1]
    random.shuffle(x)
    
    context_colors = [context_codes[x[0]],context_codes[x[1]]]
    context_color_labels = [context_colors[x[0]],context_colors[x[1]]]
    
    block = {"ColorLabels":context_color_labels, "ColorCodes":context_colors,"ContextNumbers":[1,2]}
            
    # savemat(session_folder+'/context_border_colors.mat',block)

    # file = c1_p1_i1
    # obj = file.split('/')[-1]
    # obj = obj.split('.')[0]
    # c1_p2_i1_img_decoy  = visual.ImageStim(win,image=images_folder_path+'/novel_objects_scrambled/'+obj+'_scrambled.png')
    # c1_p2_i1_img_decoy.size = [x,c1_p1_i1_img_decoy.size[1]/(c1_p2_i1_img_decoy.size[0]/x)]

    # c1_p1_i1_img_decoy  = visual.ImageStim(win,image=images_folder_path+'/novel_objects_scrambled/'+obj+'_scrambled.png')
    # c1_p1_i1_img_decoy.size = [x,c1_p1_i1_img_decoy.size[1]/(c1_p1_i1_img_decoy.size[0]/x)]

    # c1_p1_i1_img_decoy  = visual.ImageStim(win,image=images_folder_path+'/novel_objects_scrambled/'+obj+'_scrambled.png')
    # c1_p1_i1_img_decoy.size = [x,c1_p1_i1_img_decoy.size[1]/(c1_p1_i1_img_decoy.size[0]/x)]


    
    return [c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
        c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
        c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
        c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
        c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img,
        c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,
        c1_p5_i2_pos,
        c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,
        c2_p5_i2_pos,
        decoy_imgs,context_colors,context_color_labels]

def demographics(win,scn_width,session_folder):

    import string
    allLetters = list(string.ascii_lowercase)
    allLetters += '.!;:/\-1234567890'

    msg = visual.TextStim(win, 'Please enter your age in years.',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    instructions = visual.TextStim(win, 'Press return when you are done.',height=30,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 50))

    textFill = ''

    copyText = visual.TextStim(win, 'Hi',pos=(-550, -100),height=50,alignHoriz=None, 
        alignVert=None, alignText='left', anchorHoriz='left',anchorVert='top',
        wrapWidth=400,color=(-1, -1, -1))

    copyText.wrapWidth = copyText.pos[0] * -2

    rect = visual.Rect(
        win=win,
        units="pix",
        width=copyText.wrapWidth+40,
        height=320,
        pos=(0, -240),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    msg.draw()
    instructions.draw()
    rect.draw()
    win.flip()

    while True:
        keys = event.waitKeys()
        if 'escape' in keys:
            core.quit()  # So you can quit
        if 'return' in keys:
            break
        else:
            if keys:
                if keys[0] == 'space':
                    textFill += ' '  # Adds a space instead of 'space'
                elif keys[0] == 'period':
                    textFill += '.'  # Adds a period
                elif keys[0] == 'backspace':
                    textFill = textFill[:-1]  # Deletes
                elif keys[0] in allLetters:
                    textFill+=keys[0]  # Adds character to text if in alphabet.
                copyText.setText(textFill)  # Set new text on screen
        msg.draw()
        instructions.draw()
        rect.draw()
        copyText.draw()
        win.flip()
        
    age = textFill

    # gender
    msg = visual.TextStim(win, 'Please select your gender by pressing the corresponding number key.',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
    options = visual.TextStim(win, '1. Man\n2. Woman\n3.Transgender\n4.Non-binary/non-conforming\n5.Prefer not to respond',height=60,alignText='left',
        wrapWidth=650,color=(-1, -1, -1),pos=(0, -150))

    msg.draw()
    options.draw()
    win.flip()
    while True:
        keys = event.waitKeys()
        if keys[0] == '1' or keys[0] == '2' or keys[0] == '3' or keys[0] == '4' or keys[0] == '5':
            break
    gender_options = ['Man','Woman','Transgender','Nonbinary','NoResponse']
    gender = gender_options[int(keys[0])-1]
    

    demo_data = {'Age':age,'Gender':gender}
    savemat(session_folder+'/demo_data.mat',demo_data)
        
    
def exposure(win,el_tracker,scn_width,clock,session_folder,images_folder_path,genv,session_identifier,edf_file,
    c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img,
    decoy_imgs,fixation,context_colors,context_color_labels):
        
    # generate sequences
    num_pairs = 5
    c1_sequences = create_sequences(num_pairs)
    c2_sequences = create_sequences(num_pairs)

    c1 = np.array([[c1_p1_i1_img,c1_p1_i2_img],
         [c1_p2_i1_img,c1_p2_i2_img],
         [c1_p3_i1_img,c1_p3_i2_img],
         [c1_p4_i1_img,c1_p4_i2_img],
         [c1_p5_i1_img,c1_p5_i2_img]])

    c2 = np.array([[c2_p1_i1_img,c2_p1_i2_img],
         [c2_p2_i1_img,c2_p2_i2_img],
         [c2_p3_i1_img,c2_p3_i2_img],
         [c2_p4_i1_img,c2_p4_i2_img],
         [c2_p5_i1_img,c2_p5_i2_img]])
         
    images = np.array([c1,c2])

    msg = visual.TextStim(win, 'Welcome to the experiment! You will see a series of objects. You will complete 4 blocks that each last around 10 minutes.\n\n'+
                        'Please use the red and blue keys to respond to each object.\n\n\nPress any key to continue',
                                  wrapWidth=scn_width*.8,height=50,color=(-1, -1, -1))

    msg.draw()
    win.flip()
    event.waitKeys()

    msg = visual.TextStim(win,'On each trial, four images will appear on the screen.  Three of these will always be irrelevant fillers that look like this:\n\n\n\n\n\n\n\n\n\n\n'+
        'You can ignore these. Your job is to quickly find and look at the object and answer the question about it.', wrapWidth=scn_width*.8,height=50,color=(-1, -1, -1))
       
    decoy_imgs[0].pos = [-350,0]
    decoy_imgs[1].pos = [0,0]
    decoy_imgs[2].pos = [350,0]

    decoy_imgs[0].draw()
    decoy_imgs[1].draw()
    decoy_imgs[2].draw()

    msg.draw()
    win.flip()
    event.waitKeys()
    
    msg = visual.TextStim(win, 'As this task goes on, you may find that aspects of it become familiar and thus easier for you over time. After you finish the task,'+
                        ' you will be asked some questions about the objects you have seen and the sequence in which they appeared.\n\n\nPress any key to continue',
                                  wrapWidth=scn_width*.8,height=50,color=(-1, -1, -1))


                                                            
    msg.draw()
    win.flip()
    event.waitKeys()

    # start recording
    el_tracker.setOfflineMode()
    el_tracker.startRecording(1, 1, 1, 1)

    block_questions = ['Spiky',
                        'Blue',
                        'TwoColors']
                        
    block_q_idx = [0,1,2]
    random.shuffle(block_q_idx)

    temp = block_questions.copy()
    block_questions[0] = temp[block_q_idx[0]]
    block_questions[1] = temp[block_q_idx[1]]
    block_questions[2] = temp[block_q_idx[2]]
    
    # border backgrounds
    border = visual.Rect(
        win=win,
        units="pix",
        width=1000,
        height=1000,
        pos=(0, 0),
        fillColor=[0, 0, 0],
        lineColor=context_colors[0],
        lineWidth=120
    )

    # practice phase
    el_tracker.sendMessage('Starting question practice')

    # JUST ONE PRACTICE NOW
    # INSERT PRACTICE FUNCTION HERE
    item_practice(win,scn_width,clock,images_folder_path)

    # if block_q_idx[b-1] == 0:
    #     spiky_practice(win,scn_width,clock,images_folder_path)
    # elif block_q_idx[b-1] == 1:
    #     blue_practice(win,scn_width,clock,images_folder_path)
    # elif block_q_idx[b-1] == 2:
    #     two_colors_practice(win,scn_width,clock,images_folder_path)
        
    el_tracker.sendMessage('Practice test done')

    for b in range(1,5,1):

        el_tracker.sendMessage('STARTING BLOCK %d' % b)
        

        curr_seq = []
        curr_seq_context = []

        c1 = c1_sequences['Block'+str(b)]
        c2 = c2_sequences['Block'+str(b)]

        for mb in range(1,3,1):
            curr_seq = np.append(curr_seq,c1['B'+str(mb)][1])
            curr_seq_context = np.append(curr_seq_context,np.repeat([1],len(c1['B'+str(mb)][1])))

            curr_seq = np.append(curr_seq,c2['B'+str(mb)][1])
            curr_seq_context = np.append(curr_seq_context,np.repeat([2],len(c2['B'+str(mb)][1])))
       
        resp = [np.nan]*(len(curr_seq)*2)
        resprt = [np.nan]*(len(curr_seq)*2)
        resp_allinfo = [np.nan]*(len(curr_seq)*2)
        curr_context = [np.nan]*(len(curr_seq)*2)
        curr_pair = [np.nan]*(len(curr_seq)*2)
        curr_item = [np.nan]*(len(curr_seq)*2)

        ##### RUN BLOCK ######
#        numStim = visual.TextStim(win, font="Arial", color="black", pos=(800, -400))

        idx = 0
        for i in range(len(curr_seq)):

            el_tracker.sendMessage('context num %d' % int(curr_seq_context[i]))
            el_tracker.sendMessage('pair num %d' % int(curr_seq[i]))
            
            # change border color
            # border.lineColor = context_colors[int(curr_seq_context[i]-1)]

            ### FIRST ITEM ###
            event.clearEvents()
            # border.draw()
            images[int(curr_seq_context[i]-1)][int(curr_seq[i])][0].draw()
#            numStim.setText(idx)
#            numStim.draw()

            # select decoy images
            idxs = np.array(range(len(decoy_imgs)))
            random.shuffle(idxs)
            idxs = idxs[0:3]
            idxs = list(idxs)

            # position of current object

            pos = images[int(curr_seq_context[i]-1)][int(curr_seq[i])][0].pos

            # draw decoys
            if pos[0]==0:
                if (pos[1]!=-300):
                    decoy_imgs[idxs[0]].pos = [0,-300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if (pos[1]!=300):
                    decoy_imgs[idxs[0]].pos = [0,300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[0]!=0:
                decoy_imgs[idxs[0]].pos = [0,-300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [0,300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            if pos[1] == 0:
                if pos[0] != -300:
                    decoy_imgs[idxs[0]].pos = [-300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if pos[0] != 300:
                    decoy_imgs[idxs[0]].pos = [300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[1] != 0:
                decoy_imgs[idxs[0]].pos = [-300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

 
            clock.reset()
            stimStartTime = time.perf_counter()
            win.flip()
            el_tracker.sendMessage('FIRST ITEM ON %d' % idx)
            waitTime = 1.2 - (time.perf_counter() - stimStartTime)
            core.wait(waitTime, hogCPUperiod=waitTime)
            allKeys = event.getKeys(timeStamped=clock)

            if len(allKeys)>0:
                # Terminate the task if q
                if allKeys[0][0] == 'q':
                    el_tracker.sendMessage('terminated_by_user')
                    terminate_task(win,genv,session_folder,session_identifier,edf_file)
                    
                if allKeys[0][0] == 'p':
                    el_tracker.sendMessage('experiment paused!')
                    pause()
                    el_tracker.sendMessage('experiment resuming!')
                    
                if allKeys[0][0] == 's':
                    el_tracker.sendMessage('skipping the rest of exposure phase...')
                    return
                     
                resprt[idx] = allKeys[0][1]
                resp[idx] = allKeys[0][0]
                resp_allinfo[idx] = allKeys
            else:
                resprt[idx] = -999
                resp[idx] = -999
                resp_allinfo[idx] = allKeys
                
            curr_context[idx] = int(curr_seq_context[i]-1)
            curr_pair[idx] = int(curr_seq[i])
            curr_item[idx] = 1
                
            idx += 1
            
            # border.draw()
            fixation.draw()
            win.flip()
            # border.draw()
            core.wait(0.3, hogCPUperiod=0.3)
                
            ### SECOND ITEM ###
            event.clearEvents()
            images[int(curr_seq_context[i]-1)][int(curr_seq[i])][1].draw()
#            numStim.setText(idx)
#            numStim.draw()


            # select decoy images
            idxs = np.array(range(len(decoy_imgs)))
            random.shuffle(idxs)
            idxs = idxs[0:3]
            idxs = list(idxs)

            # position of current object
            pos = images[int(curr_seq_context[i]-1)][int(curr_seq[i])][1].pos

            # draw decoys
            if pos[0]==0:
                if (pos[1]!=-300):
                    decoy_imgs[idxs[0]].pos = [0,-300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if (pos[1]!=300):
                    decoy_imgs[idxs[0]].pos = [0,300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[0]!=0:
                decoy_imgs[idxs[0]].pos = [0,-300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [0,300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            if pos[1] == 0:
                if pos[0] != -300:
                    decoy_imgs[idxs[0]].pos = [-300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if pos[0] != 300:
                    decoy_imgs[idxs[0]].pos = [300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[1] != 0:
                decoy_imgs[idxs[0]].pos = [-300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)


            clock.reset()
            stimStartTime = time.perf_counter()
            
            win.flip()
            el_tracker.sendMessage('SECOND ITEM ON %d' % idx)
            waitTime = 1.2 - (time.perf_counter() - stimStartTime)
            core.wait(waitTime, hogCPUperiod=waitTime)
            allKeys = event.getKeys(timeStamped=clock)


            if len(allKeys)>0:
                # Terminate the task if q
                if allKeys[0][0] == 'q':
                    el_tracker.sendMessage('terminated_by_user')
                    terminate_task(win,genv,session_folder,session_identifier,edf_file)
                    end_experiment = 1
                    
                if allKeys[0][0] == 'p':
                    el_tracker.sendMessage('experiment paused!')
                    pause()
                    el_tracker.sendMessage('experiment resuming!')
                    
                if allKeys[0][0] == 's':
                    el_tracker.sendMessage('skipping the rest of exposure phase...')
                    return
                    
                resprt[idx] = allKeys[0][1]
                resp[idx] = allKeys[0][0]
                resp_allinfo[idx] = allKeys
            else:
                resprt[idx] = -999
                resp[idx] = -999
                resp_allinfo[idx] = allKeys
                
            curr_context[idx] = int(curr_seq_context[i]-1)
            curr_pair[idx] = int(curr_seq[i])
            curr_item[idx] = 2
            
            # border.draw()
            fixation.draw()
            win.flip()

            core.wait(0.3, hogCPUperiod=0.3)
           
            idx += 1

            block = {"Response":resp, "RT":resprt, "Resp_Info":resp_allinfo,
                    "Context":curr_context,"Pair":curr_pair,"Item":curr_item}

            savemat(session_folder+'/block_info_B'+str(b)+'.mat',block)

        msg = visual.TextStim(win, 'You may take a short break in your seat.\n\nPress any key to continue the experiment.',
                                  wrapWidth=scn_width*0.8,height=50,color=[-1,-1,-1])
        msg.draw()
        win.flip()
        event.waitKeys()
        
    el_tracker.sendMessage('END TRAINING PHASE')
    #el_tracker.stopRecording()
    el_tracker.setOfflineMode()
    
def test_phase_1(win,el_tracker,scn_width,clock,session_folder,images_folder_path,genv,session_identifier,edf_file,
    c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img,
    c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,
    c1_p5_i2_pos,
    c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,
    c2_p5_i2_pos,
    decoy_imgs,fixation,context_colors,context_color_labels):
        
    # resize factor
    resize_factor = 350
    
    # pair 1
        
    # reset images to no marker
    x = c1_p1_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p1_i1_img.setImage(x)
    c1_p1_i1_img.size = [resize_factor,c1_p1_i1_img.size[1]/(c1_p1_i1_img.size[0]/resize_factor)]
    
    x = c2_p1_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p1_i1_img.setImage(x)
    c2_p1_i1_img.size = [resize_factor,c2_p1_i1_img.size[1]/(c2_p1_i1_img.size[0]/resize_factor)]
    
    x = c1_p1_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p1_i2_img.setImage(x)
    c1_p1_i2_img.size = [resize_factor,c1_p1_i2_img.size[1]/(c1_p1_i2_img.size[0]/resize_factor)]
    
    
    x = c2_p1_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p1_i2_img.setImage(x)
    c2_p1_i2_img.size = [resize_factor,c2_p1_i2_img.size[1]/(c2_p1_i2_img.size[0]/resize_factor)]
    
    # pair 2
    x = c1_p2_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p2_i1_img.setImage(x)
    c1_p2_i1_img.size = [resize_factor,c1_p2_i1_img.size[1]/(c1_p2_i1_img.size[0]/resize_factor)]
    
    x = c1_p2_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p2_i2_img.setImage(x)
    c1_p2_i2_img.size = [resize_factor,c1_p2_i2_img.size[1]/(c1_p2_i2_img.size[0]/resize_factor)]
    
    x = c2_p2_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p2_i1_img.setImage(x)
    c2_p2_i1_img.size = [resize_factor,c2_p2_i1_img.size[1]/(c2_p2_i1_img.size[0]/resize_factor)]
    
    x = c2_p2_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p2_i2_img.setImage(x)
    c2_p2_i2_img.size = [resize_factor,c2_p2_i2_img.size[1]/(c2_p2_i2_img.size[0]/resize_factor)]
    
    # pair 3
    x = c1_p3_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p3_i1_img.setImage(x)
    c1_p3_i1_img.size = [resize_factor,c1_p3_i1_img.size[1]/(c1_p3_i1_img.size[0]/resize_factor)]
    
    x = c1_p3_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p3_i2_img.setImage(x)
    c1_p3_i2_img.size = [resize_factor,c1_p3_i2_img.size[1]/(c1_p3_i2_img.size[0]/resize_factor)]
    
    x = c2_p3_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p3_i1_img.setImage(x)
    c2_p3_i1_img.size = [resize_factor,c2_p3_i1_img.size[1]/(c2_p3_i1_img.size[0]/resize_factor)]
    
    x = c2_p3_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p3_i2_img.setImage(x)
    c2_p3_i2_img.size = [resize_factor,c2_p3_i2_img.size[1]/(c2_p3_i2_img.size[0]/resize_factor)]
    
    # pair 4
    x = c1_p4_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p4_i1_img.setImage(x)
    c1_p4_i1_img.size = [resize_factor,c1_p4_i1_img.size[1]/(c1_p4_i1_img.size[0]/resize_factor)]
    
    x = c1_p4_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p4_i2_img.setImage(x)
    c1_p4_i2_img.size = [resize_factor,c1_p4_i2_img.size[1]/(c1_p4_i2_img.size[0]/resize_factor)]
    
    x = c2_p4_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p4_i1_img.setImage(x)
    c2_p4_i1_img.size = [resize_factor,c2_p4_i1_img.size[1]/(c2_p4_i1_img.size[0]/resize_factor)]
    
    x = c2_p4_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p4_i2_img.setImage(x)
    c2_p4_i2_img.size = [resize_factor,c2_p4_i2_img.size[1]/(c2_p4_i2_img.size[0]/resize_factor)]
    
    # pair 5
    x = c1_p5_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p5_i1_img.setImage(x)
    c1_p5_i1_img.size = [resize_factor,c1_p5_i1_img.size[1]/(c1_p5_i1_img.size[0]/resize_factor)]
    
    x = c1_p5_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c1_p5_i2_img.setImage(x)
    c1_p5_i2_img.size = [resize_factor,c1_p5_i2_img.size[1]/(c1_p5_i2_img.size[0]/resize_factor)]
    
    x = c2_p5_i1_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p5_i1_img.setImage(x)
    c2_p5_i1_img.size = [resize_factor,c2_p5_i1_img.size[1]/(c2_p5_i1_img.size[0]/resize_factor)]
    
    x = c2_p5_i2_img.image
    x = x.replace('with_markers','study_objects')
    x = x.replace('_plus.png','.png')
    x = x.replace('_x.png','.png')
    c2_p5_i2_img.setImage(x)
    c2_p5_i2_img.size = [resize_factor,c2_p5_i2_img.size[1]/(c2_p5_i2_img.size[0]/resize_factor)]
    
        
    c1 = np.array([[c1_p1_i1_img,c1_p1_i2_img],
         [c1_p2_i1_img,c1_p2_i2_img],
         [c1_p3_i1_img,c1_p3_i2_img],
         [c1_p4_i1_img,c1_p4_i2_img],
         [c1_p5_i1_img,c1_p5_i2_img]])

    c2 = np.array([[c2_p1_i1_img,c2_p1_i2_img],
         [c2_p2_i1_img,c2_p2_i2_img],
         [c2_p3_i1_img,c2_p3_i2_img],
         [c2_p4_i1_img,c2_p4_i2_img],
         [c2_p5_i1_img,c2_p5_i2_img]])
         
    # border backgrounds
    border = visual.Rect(
        win=win,
        units="pix",
        width=1000,
        height=1000,
        pos=(0, 0),
        fillColor=[0, 0, 0],
        lineColor=context_colors[0],
        lineWidth=120
    )
         
    images = np.array([c1,c2])

    ########## TEST SEQUENCE PHASE ###########
    c1_item2 = np.array([c1_p1_i2_pos,c1_p2_i2_pos,c1_p3_i2_pos,c1_p4_i2_pos,c1_p5_i2_pos])
    c2_item2 = np.array([c2_p1_i2_pos,c2_p2_i2_pos,c2_p3_i2_pos,c2_p4_i2_pos,c2_p5_i2_pos])

    target_pair = np.zeros(54)
    incorrect_pair = np.zeros(54)
    target_context = np.zeros(54)
    incorrect_context = np.zeros(54)
    target_pos = np.zeros(54)
    incorrect_pos = np.zeros(54)

    idx = 0

    ####################### CONTEXT ONE ######################

    ##### PAIR 2 #####
    curr_pair = 2

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]

    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ##### PAIR 3 #####
    curr_pair = 3

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    # added for swap:
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 4 #####
    curr_pair = 4

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 5 #####
    curr_pair = 5

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ####################### CONTEXT TWO ######################

    ##### PAIR 2 #####
    curr_pair = 2

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 3 #####
    curr_pair = 3

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 4 #####
    curr_pair = 4

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ##### PAIR 5 #####
    curr_pair = 5

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ########### CONTROL ##############
    # want it to be compared to a variety of pairs

    # from context 1
    curr_pair = 1
    # need to rethink candidates
    candidates = list(range(1,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)
    target_pair[idx] = 1
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx +=1

    curr_pair = 1
    # need to rethink candidates
    candidates = list(range(1,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)
    target_pair[idx] = 1
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx +=1

    x = [1,2]
    random.shuffle(x)

    if x == 1:
        curr_pair = 1
        # need to rethink candidates
        candidates = list(range(1,6,1))
        curr_pos = c1_item2[curr_pair-1]
        remove = np.where(c1_item2==curr_pos)[0]+1
        for i in range(len(remove)):
            candidates.remove(remove[i])
        candidates = np.array(candidates)
        random.shuffle(candidates)
        target_pair[idx] = 1
        incorrect_pair[idx] = candidates[0]
        target_context[idx] = 1
        incorrect_context[idx] = 1
        target_pos[idx] = c1_item2[int(target_pair[idx])-1]
        incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    else:
        curr_pair = 1
        # need to rethink candidates
        candidates = list(range(1,6,1))
        curr_pos = c2_item2[curr_pair-1]
        remove = np.where(c2_item2==curr_pos)[0]+1
        for i in range(len(remove)):
            candidates.remove(remove[i])
        candidates = np.array(candidates)
        random.shuffle(candidates)
        target_pair[idx] = 1
        incorrect_pair[idx] = candidates[0]
        target_context[idx] = 2
        incorrect_context[idx] = 2
        target_pos[idx] = c2_item2[int(target_pair[idx])-1]
        incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]

    idx +=1

    ##### REPEATING ALL OF THE CODE TO DOUBLE TEST SET! ######

    ####################### CONTEXT ONE ######################

    ##### PAIR 2 #####
    curr_pair = 2

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]

    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ##### PAIR 3 #####
    curr_pair = 3

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 4 #####
    curr_pair = 4

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 5 #####
    curr_pair = 5

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c2_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 2
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ####################### CONTEXT TWO ######################

    ##### PAIR 2 #####
    curr_pair = 2

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 3 #####
    curr_pair = 3

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ##### PAIR 4 #####
    curr_pair = 4

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1


    ##### PAIR 5 #####
    curr_pair = 5

    # hard - same pair, other context
    target_pair[idx] = curr_pair
    incorrect_pair[idx] = curr_pair
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # medium - same context, different pair
    candidates = list(range(2,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        if remove[i] == 1:
            continue
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx += 1

    # easy - different pair, other context
    candidates = list(range(1,6,1))
    remove = np.where(c1_item2==curr_pos)[0]+1
    if curr_pair not in remove:
        remove = np.append(remove,curr_pair)
    for i in range(len(remove)):
        candidates.remove(remove[i])
    random.shuffle(candidates)

    target_pair[idx] = curr_pair
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 1
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx += 1

    ########### CONTROL ##############
    # want it to be compared to a variety of pairs

    # from context 1
    curr_pair = 1
    # need to rethink candidates
    candidates = list(range(1,6,1))
    curr_pos = c1_item2[curr_pair-1]
    remove = np.where(c1_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)
    target_pair[idx] = 1
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 1
    incorrect_context[idx] = 1
    target_pos[idx] = c1_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    idx +=1

    curr_pair = 1
    # need to rethink candidates
    candidates = list(range(1,6,1))
    curr_pos = c2_item2[curr_pair-1]
    remove = np.where(c2_item2==curr_pos)[0]+1
    for i in range(len(remove)):
        candidates.remove(remove[i])
    candidates = np.array(candidates)
    random.shuffle(candidates)
    target_pair[idx] = 1
    incorrect_pair[idx] = candidates[0]
    target_context[idx] = 2
    incorrect_context[idx] = 2
    target_pos[idx] = c2_item2[int(target_pair[idx])-1]
    incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]
    idx +=1

    x = [1,2]
    random.shuffle(x)

    if x == 1:
        curr_pair = 1
        # need to rethink candidates
        candidates = list(range(1,6,1))
        curr_pos = c1_item2[curr_pair-1]
        remove = np.where(c1_item2==curr_pos)[0]+1
        for i in range(len(remove)):
            candidates.remove(remove[i])
        candidates = np.array(candidates)
        random.shuffle(candidates)
        target_pair[idx] = 1
        incorrect_pair[idx] = candidates[0]
        target_context[idx] = 1
        incorrect_context[idx] = 1
        target_pos[idx] = c1_item2[int(target_pair[idx])-1]
        incorrect_pos[idx] = c1_item2[int(incorrect_pair[idx])-1]
    else:
        curr_pair = 1
        # need to rethink candidates
        candidates = list(range(1,6,1))
        curr_pos = c2_item2[curr_pair-1]
        remove = np.where(c2_item2==curr_pos)[0]+1
        for i in range(len(remove)):
            candidates.remove(remove[i])
        candidates = np.array(candidates)
        random.shuffle(candidates)
        target_pair[idx] = 1
        incorrect_pair[idx] = candidates[0]
        target_context[idx] = 2
        incorrect_context[idx] = 2
        target_pos[idx] = c2_item2[int(target_pair[idx])-1]
        incorrect_pos[idx] = c2_item2[int(incorrect_pair[idx])-1]

    difficulty = ['hard','medium','easy','hard','medium','easy','hard','medium','easy','hard','medium','easy',
                 'hard','medium','easy','hard','medium','easy','hard','medium','easy','hard','medium','easy',
                 'control','control','control',
                 'hard','medium','easy','hard','medium','easy','hard','medium','easy','hard','medium','easy',
                 'hard','medium','easy','hard','medium','easy','hard','medium','easy','hard','medium','easy',
                 'control','control','control']


    conditions = np.repeat([5],54)
    correct_choice = np.repeat([1,2],33)

    # shuffle all!!
    x = np.array(range(54))
    random.shuffle(x)

    target_pair = target_pair[x]
    incorrect_pair = incorrect_pair[x]
    target_context = target_context[x]
    incorrect_context = incorrect_context[x]
    conditions = conditions[x]
    correct_choice = correct_choice[x]
    target_pos = target_pair[x]
    competitor_pos = target_pair[x]
    temp = ['']*len(difficulty)
    for i in range(len(difficulty)):
        temp[i] = difficulty[x[i]]
    difficulty = temp

    test_sequences = {}

    for curr_trial in range(len(target_pair)):
        
        target = target_pair[curr_trial]
        incorrect = incorrect_pair[curr_trial]
        same_context = (target_context[curr_trial] == incorrect_context[curr_trial])
        curr_condition = conditions[curr_trial]
        curr_target_pos = target_pos[curr_trial]
        curr_competitor_pos = incorrect_pos[curr_trial]


        # if same context is false, then can draw from any other pairs
        if not same_context:
            pairs = list(range(2,6,1))
            if target != 1:
                pairs.remove(target)
                random.shuffle(pairs)
            else:
                random.shuffle(pairs)
        else:
            pairs = list(range(1,6,1))
            pairs.remove(target)
            pairs.remove(incorrect)
            random.shuffle(pairs)

        seq = pairs[0:3]

        curr_seq = {'TargetPair':int(target),'CompetitorPair':int(incorrect),'TargetCtxt':int(target_context[curr_trial]),
                    'CompetitorCtxt':int(incorrect_context[curr_trial]),'Sequence':seq,'ChoiceOption':correct_choice[curr_trial],
                    'Condition':int(curr_condition),'Difficulty':difficulty[curr_trial],'TargetPosition':curr_target_pos,
                    'CompetitorPosition':curr_competitor_pos}

        test_sequences['T'+str(curr_trial+1)] = curr_seq
      

    ######### TEST PHASE START ######
    ###### restart eye tracker here #####
    el_tracker.startRecording(1, 1, 1, 1)

    rect = visual.Rect(
        win=win,
        units="pix",
        width=1550,
        height=400,
        pos=(0, 50),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )
    msg = visual.TextStim(win, 'In this next phase of the experiment, you will see a short sequence of objects and then'+
                            ' select which object you think comes next. Use the red and blue keys to select the object circled in that color. '+
                            'You DO NOT need to report the arrow direction anymore. Please response as quickly and accurately as possible. You '+
                            'will then indicate your confidence in your selection from 1 (low) to 4 (high) using the number keys.',
        height=50,alignHoriz=None,wrapWidth=1500,color=(-1, -1, -1),pos=(0, 50))
        
    instructions = visual.TextStim(win, 'Press any key to start.',height=45,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, -350))

    rect.draw()
    msg.draw()
    instructions.draw()
    win.flip()
    event.waitKeys()

    #numStim = visual.TextStim(win, font="Arial", color="black", pos=(800, -400))
    el_tracker.sendMessage('START TEST SEQUENCE PHASE')

    resp = [np.nan]*54
    resprt = [np.nan]*54
    resp_allinfo = [np.nan]*54
    choice_option = [np.nan]*54
    target_pair_num = [np.nan]*54
    competitor_pair_num = [np.nan]*54
    target_context = [np.nan]*54
    competitor_context = [np.nan]*54
    conf_rating = [np.nan]*54
    difficulty_rating = [np.nan]*54

    el_tracker.setOfflineMode()
    el_tracker.startRecording(1, 1, 1, 1)

    # make this a loop
    for trial in range(54):
        el_tracker.sendMessage('trial num %d' % int(trial))
        curr_trial = test_sequences['T'+str(trial+1)]
        seq_context = curr_trial['TargetCtxt']
        seq_display = curr_trial['Sequence']
        
        # border.lineColor = context_colors[int(curr_trial['TargetCtxt']-1)]

        # msg = visual.TextStim(win, '+',wrapWidth=scn_width*0.8,height=100)
        # msg.draw()
        
        fixation.draw()
        win.flip()
        core.wait(2, hogCPUperiod=2)

        el_tracker.sendMessage('TRIAL START %d' % trial)

        # display objects
        for i in range(len(seq_display)):
            ### FIRST ITEM ###
            event.clearEvents()
            # border.draw()
            images[seq_context-1][seq_display[i]-1][0].draw()

            # select decoy images
            idxs = np.array(range(len(decoy_imgs)))
            random.shuffle(idxs)
            idxs = idxs[0:3]
            idxs = list(idxs)

            # position of current object

            pos = images[seq_context-1][seq_display[i]-1][0].pos

            # draw decoys
            if pos[0]==0:
                if (pos[1]!=-300):
                    decoy_imgs[idxs[0]].pos = [0,-300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if (pos[1]!=300):
                    decoy_imgs[idxs[0]].pos = [0,300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[0]!=0:
                decoy_imgs[idxs[0]].pos = [0,-300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [0,300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            if pos[1] == 0:
                if pos[0] != -300:
                    decoy_imgs[idxs[0]].pos = [-300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if pos[0] != 300:
                    decoy_imgs[idxs[0]].pos = [300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[1] != 0:
                decoy_imgs[idxs[0]].pos = [-300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            clock.reset()
            stimStartTime = time.perf_counter()
            win.flip()
            # border.draw()
            el_tracker.sendMessage('FIRST ITEM ON %d' % i)
            waitTime = 1.2 - (time.perf_counter() - stimStartTime)
            core.wait(waitTime, hogCPUperiod=waitTime)
            allKeys = event.getKeys(timeStamped=clock)

            if len(allKeys)>0:
                # Terminate the task if q
                if allKeys[0][0] == 'q':
                    el_tracker.sendMessage('terminated_by_user')
                    terminate_task(win,genv,session_folder,session_identifier,edf_file)
                    
                if allKeys[0][0] == 'p':
                    el_tracker.sendMessage('experiment paused!')
                    pause()
                    el_tracker.sendMessage('experiment resuming!')
                    
                if allKeys[0][0] == 's':
                    el_tracker.sendMessage('skipping the rest of test phase 1...')
                    el_tracker.sendMessage('END TEST SEQUENCES')
                    el_tracker.stopRecording()
                    return
                
            idx += 1
            
            # ISI
            fixation.draw()
            win.flip()
            # border.draw()
            core.wait(0.3, hogCPUperiod=0.3)
                
            ### SECOND ITEM ###
            event.clearEvents()
            images[seq_context-1][seq_display[i]-1][1].draw()


            # select decoy images
            idxs = np.array(range(len(decoy_imgs)))
            random.shuffle(idxs)
            idxs = idxs[0:3]
            idxs = list(idxs)

            # position of current object

            pos = images[seq_context-1][seq_display[i]-1][1].pos

            # draw decoys
            if pos[0]==0:
                if (pos[1]!=-300):
                    decoy_imgs[idxs[0]].pos = [0,-300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if (pos[1]!=300):
                    decoy_imgs[idxs[0]].pos = [0,300]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[0]!=0:
                decoy_imgs[idxs[0]].pos = [0,-300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [0,300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            if pos[1] == 0:
                if pos[0] != -300:
                    decoy_imgs[idxs[0]].pos = [-300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

                if pos[0] != 300:
                    decoy_imgs[idxs[0]].pos = [300,0]
                    decoy_imgs[idxs[0]].draw()
                    idxs.pop(0)

            if pos[1] != 0:
                decoy_imgs[idxs[0]].pos = [-300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0) 

                decoy_imgs[idxs[0]].pos = [300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            clock.reset()
            stimStartTime = time.perf_counter()
            win.flip()
            # border.draw()
            el_tracker.sendMessage('SECOND ITEM ON %d' % i)
            waitTime = 1.2 - (time.perf_counter() - stimStartTime)
            core.wait(waitTime, hogCPUperiod=waitTime)
            allKeys = event.getKeys(timeStamped=clock)

            if len(allKeys)>0:
                # Terminate the task if q
                if allKeys[0][0] == 'q':
                    el_tracker.sendMessage('terminated_by_user')
                    terminate_task(win,genv,session_folder,session_identifier,edf_file)
                    end_experiment = 1
                    
                if allKeys[0][0] == 'p':
                    el_tracker.sendMessage('experiment paused!')
                    pause()
                    el_tracker.sendMessage('experiment resuming!')
                    
                if allKeys[0][0] == 's':
                    el_tracker.sendMessage('skipping the rest of test phase 1...')
                    el_tracker.sendMessage('END TEST SEQUENCES')
                    el_tracker.stopRecording()
                    return
                        
            # ISI
            fixation.draw()
            win.flip()
            # border.draw()
            core.wait(0.3, hogCPUperiod=0.3)
            
        # display first item of target pair
        event.clearEvents()
        images[seq_context-1][curr_trial['TargetPair']-1][0].draw()


        # select decoy images
        idxs = np.array(range(len(decoy_imgs)))
        random.shuffle(idxs)
        idxs = idxs[0:3]
        idxs = list(idxs)

        # position of current object

        pos = images[seq_context-1][curr_trial['TargetPair']-1][0].pos

        # draw decoys
        if pos[0]==0:
            if (pos[1]!=-300):
                decoy_imgs[idxs[0]].pos = [0,-300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            if (pos[1]!=300):
                decoy_imgs[idxs[0]].pos = [0,300]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

        if pos[0]!=0:
            decoy_imgs[idxs[0]].pos = [0,-300]
            decoy_imgs[idxs[0]].draw()
            idxs.pop(0) 

            decoy_imgs[idxs[0]].pos = [0,300]
            decoy_imgs[idxs[0]].draw()
            idxs.pop(0)

        if pos[1] == 0:
            if pos[0] != -300:
                decoy_imgs[idxs[0]].pos = [-300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

            if pos[0] != 300:
                decoy_imgs[idxs[0]].pos = [300,0]
                decoy_imgs[idxs[0]].draw()
                idxs.pop(0)

        if pos[1] != 0:
            decoy_imgs[idxs[0]].pos = [-300,0]
            decoy_imgs[idxs[0]].draw()
            idxs.pop(0) 

            decoy_imgs[idxs[0]].pos = [300,0]
            decoy_imgs[idxs[0]].draw()
            idxs.pop(0)

        clock.reset()
        stimStartTime = time.perf_counter()
        win.flip()
        # border.draw()
        el_tracker.sendMessage('TEST PAIR FIRST ITEM ON')
        waitTime = 1.2 - (time.perf_counter() - stimStartTime)
        core.wait(waitTime, hogCPUperiod=waitTime)
        allKeys = event.getKeys(timeStamped=clock)

        if len(allKeys)>0:
            # Terminate the task if q
            if allKeys[0][0] == 'q':
                el_tracker.sendMessage('terminated_by_user')
                terminate_task(win,genv,session_folder,session_identifier,edf_file)
                
            if allKeys[0][0] == 'p':
                    el_tracker.sendMessage('experiment paused!')
                    pause()
                    el_tracker.sendMessage('experiment resuming!')
                    
            if allKeys[0][0] == 's':
                    el_tracker.sendMessage('skipping the rest of test phase 1...')
                    el_tracker.sendMessage('END TEST SEQUENCES')
                    el_tracker.stopRecording()
                    return
        # ISI
        fixation.draw()
        win.flip()
        # border.draw()
        core.wait(0.3, hogCPUperiod=0.3)
                
        target_img = images[seq_context-1][curr_trial['TargetPair']-1][1]
        competitor_img = images[curr_trial['CompetitorCtxt']-1][curr_trial['CompetitorPair']-1][1]

        event.clearEvents()

        if curr_trial['ChoiceOption']==1:
            # red
            target_color = [0.8, -1, -1]
            # blue
            competitor_color = [-1, -1, 0.8]
        if curr_trial['ChoiceOption']==2:
            # red
            competitor_color = [0.8, -1, -1]
            # blue
            target_color = [-1, -1, 0.8]

        # target circle
        circle = visual.Circle(
            win=win,
            units="pix",
            radius=175,
            fillColor=[0, 0, 0],
            lineColor=target_color,
            edges=160,
            pos = target_img.pos,
            lineWidth=12
        )
        circle.draw()
        target_img.draw()

        # competitor circle
        circle2 = visual.Circle(
            win=win,
            units="pix",
            radius=175,
            fillColor=[0, 0, 0],
            lineColor=competitor_color,
            edges=160,
            pos = competitor_img.pos,
            lineWidth=12
        )
        circle2.draw()
        competitor_img.draw()

        #numStim.setText(trial)
        #numStim.draw()

        win.flip()
        el_tracker.sendMessage('TEST ITEMS ON %d' % trial)
        
        ## made unlimited time to respond
        #waitTime = 5 - (time.perf_counter() - stimStartTime)
        #core.wait(waitTime, hogCPUperiod=waitTime)

    #    while True:
    #        allKeys = event.waitKeys(timeStamped=clock)
    #        
    #        if ('q' in allKeys) or ('p' in allKeys) or ('3' in allKeys) or ('0' in allKeys):
    #            break
        ##
        while True:
            allKeys = event.waitKeys(timeStamped=clock)
            if len(allKeys)>0:
                # Terminate the task if q
                if allKeys[0][0] == 'q':
                    el_tracker.sendMessage('terminated_by_user')
                    terminate_task(win,genv,session_folder,session_identifier,edf_file)
                    end_experiment = 1
                    
                if allKeys[0][0] == 'p':
                        el_tracker.sendMessage('experiment paused!')
                        pause()
                        el_tracker.sendMessage('experiment resuming!')
                        resprt[trial] = -999
                        resp[trial] = -999
                        resp_allinfo[trial] = allKeys
                        break
                        
                if allKeys[0][0] == 's':
                    el_tracker.sendMessage('skipping the rest of test phase 1...')
                    return
                        
                if (allKeys[0][0] == 'x') or (allKeys[0][0] == 'm'):
                    resprt[trial] = allKeys[0][1]
                    resp[trial] = allKeys[0][0]
                    resp_allinfo[trial] = allKeys
                    break
    #        else:
    #            resprt[trial] = -999
    #            resp[trial] = -999
    #            resp_allinfo[trial] = allKeys
            
        #### CONFIDENCE RATING
        msg = visual.TextStim(win, 'How confident are you in the response you just made?',
                                      wrapWidth=scn_width,height=52,pos=[0,120],color=[-1,-1,-1],bold=True)  
        msg2 = visual.TextStim(win, '1               2               3               4',
                                      wrapWidth=scn_width,height=60,pos=[0,-50],color=[-1,-1,-1],bold=True)  
        msg3 = visual.TextStim(win, 'Low',
                                      wrapWidth=scn_width,height=45,pos=[-435,25],color=[-1,-1,-1],bold=True) 
        msg4 = visual.TextStim(win, 'High',
                                      wrapWidth=scn_width,height=45,pos=[435,25],color=[-1,-1,-1],bold=True)                               
        
        msg.draw()
        msg2.draw()
        msg3.draw()
        msg4.draw()
        win.flip()
        
        while True:
            keys = event.waitKeys()
            
            if ('1' in keys) or ('2' in keys) or ('3' in keys) or ('4' in keys):
                break
        conf_rating[trial] = keys[0]
        
        choice_option[trial] = curr_trial['ChoiceOption']
        target_pair_num[trial] = curr_trial['TargetPair']
        competitor_pair_num[trial] = curr_trial['CompetitorPair']
        target_context[trial] = curr_trial['TargetCtxt']
        competitor_context[trial] = curr_trial['CompetitorCtxt']
        difficulty_rating[trial] = curr_trial['Difficulty']
        
        block = {"Response":resp, "RT":resprt,"Confidence":conf_rating, "Resp_Info":resp_allinfo,"ChoiceOption":choice_option,
            "TargetPair":target_pair_num,"TargetContext":target_context,
            "CompetitorPair":competitor_pair_num,"CompetitorContext":competitor_context,"Difficulty":difficulty_rating}
            
        savemat(session_folder+'/test_sequences_info.mat',block)
            
    el_tracker.sendMessage('END TEST SEQUENCES')
    el_tracker.stopRecording()
    el_tracker.setOfflineMode()
    
def test_phase_2(win,session_folder):
    
    msg = visual.TextStim(win, 'You will now be prompted to answer a few questions.',
        height=60,alignHoriz=None,wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    instructions = visual.TextStim(win, 'Press any key to continue.',height=40,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, -400))
        
    msg.draw()
    instructions.draw()
    win.flip()
    event.waitKeys()

    ############## QUESTION ONE ##############

    msg = visual.TextStim(win, 'Did you notice any predictable patterns in the sequence of objects you just observed?',
        height=60,alignHoriz=None,wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))

    instructions = visual.TextStim(win, 'Press BLUE for Yes.\nPress RED for No.',height=40,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 30))
        
    followup_instructions = visual.TextStim(win, 'Invalid response... Try again.',height=30,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, -1500))
        
    msg.draw()
    instructions.draw()
    win.flip()

    while True:
        keys = event.waitKeys()
        
        if ('x' in keys) or ('m' in keys):
            break
            
        msg.draw()
        instructions.draw()
        followup_instructions.draw()
        win.flip()
           
    Q1_RESPONSE = keys   

    win.flip()
    core.wait(0.8, hogCPUperiod=0.8)


    ############## QUESTION TWO ##############

    import string
    allLetters = list(string.ascii_lowercase)

    allLetters += '.!;:/\-1234567890'


    msg = visual.TextStim(win, 'Describe any rules or patterns you observed in the sequence of objects. Type your answer in the box below.',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    instructions = visual.TextStim(win, 'Press return when you are done.',height=30,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 50))

    textFill = ''

    copyText = visual.TextStim(win, 'Hi',pos=(-550, -100),height=38,alignHoriz=None, 
        alignVert=None, alignText='left', anchorHoriz='left',anchorVert='top',
        wrapWidth=800,color=(-1, -1, -1))

    copyText.wrapWidth = copyText.pos[0] * -2

    rect = visual.Rect(
        win=win,
        units="pix",
        width=copyText.wrapWidth+40,
        height=320,
        pos=(0, -240),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    msg.draw()
    instructions.draw()
    rect.draw()
    win.flip()

    while True:

        keys = event.waitKeys()
        if 'escape' in keys:
            return  # So you can quit
        if 'return' in keys:
            break
        else:
            if keys:
                if keys[0] == 'space':
                    textFill += ' '  # Adds a space instead of 'space'
                if keys[0] == 'apostrophe':
                    textFill += '\'' 
                if keys[0] == 'slash':
                    textFill += '/' 
                elif keys[0] == 'lshift':
                    keys = event.waitKeys()
                    if keys[0] in allLetters:
                        textFill += keys[0].upper()
                elif keys[0] == 'period':
                    textFill += '.'  # Adds a period
                elif keys[0] == 'comma':
                    textFill += ','  # Adds a period
                elif keys[0] == 'backspace':
                    textFill = textFill[:-1]  # Deletes
                elif keys[0] in allLetters:
                    textFill+=keys[0]  # Adds character to text if in alphabet.

                copyText.setText(textFill)  # Set new text on screen

        msg.draw()
        instructions.draw()
        rect.draw()
        copyText.draw()
        win.flip()
        
    Q2_RESPONSE = textFill

    win.flip()
    core.wait(0.8, hogCPUperiod=0.8)

    ###### QUESTION THREE #########

    msg = visual.TextStim(win, 'What are some of the rules that governed which object would come next? If you did not notice any rules, write "NA". Please describe in the box below.',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    instructions = visual.TextStim(win, 'Press return when you are done.',height=30,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 50))

    textFill = ''

    copyText = visual.TextStim(win, 'Hi',pos=(-550, -100),height=38,alignHoriz=None, 
        alignVert=None, alignText='left', anchorHoriz='left',anchorVert='top',
        wrapWidth=800,color=(-1, -1, -1))

    copyText.wrapWidth = copyText.pos[0] * -2

    msg.draw()
    instructions.draw()
    rect.draw()
    win.flip()

    rect = visual.Rect(
        win=win,
        units="pix",
        width=copyText.wrapWidth+40,
        height=320,
        pos=(0, -240),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    while True:

        keys = event.waitKeys()
        if 'escape' in keys:
            #core.quit()  # So you can quit
            return
        if 'return' in keys:
            break
        else:
            if keys:
                if keys[0] == 'space':
                    textFill += ' '  # Adds a space instead of 'space'
                if keys[0] == 'apostrophe':
                    textFill += '\'' 
                if keys[0] == 'slash':
                    textFill += '/' 
                elif keys[0] == 'lshift':
                    keys = event.waitKeys()
                    if keys[0] in allLetters:
                        textFill += keys[0].upper()
                elif keys[0] == 'period':
                    textFill += '.'  # Adds a period
                elif keys[0] == 'comma':
                    textFill += ','  # Adds a period
                elif keys[0] == 'backspace':
                    textFill = textFill[:-1]  # Deletes
                elif keys[0] in allLetters:
                    textFill+=keys[0]  # Adds character to text if in alphabet.

                copyText.setText(textFill)  # Set new text on screen

        msg.draw()
        instructions.draw()
        rect.draw()
        copyText.draw()
        win.flip()

    Q3_RESPONSE = textFill
    
    # ## QUESTION FOUR ##
    
    # msg = visual.TextStim(win, 'Did you pay attention to the color of the border around the objects?',
    #     height=60,alignHoriz=None,wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))

    # instructions = visual.TextStim(win, 'Press BLUE for Yes.\nPress RED for No.',height=40,alignHoriz=None,
    #     wrapWidth=1200,color=(-1, -1, -1),pos=(0, 30))
        
    # followup_instructions = visual.TextStim(win, 'Invalid response... Try again.',height=30,alignHoriz=None,
    #     wrapWidth=1200,color=(-1, -1, -1),pos=(0, -1500))
        
    # msg.draw()
    # instructions.draw()
    # win.flip()

    # while True:
    #     keys = event.waitKeys()
        
    #     if ('x' in keys) or ('m' in keys):
    #         break
            
    #     msg.draw()
    #     instructions.draw()
    #     followup_instructions.draw()
    #     win.flip()
           
    # Q4_RESPONSE = keys   

    # win.flip()
    # core.wait(0.8, hogCPUperiod=0.8)

    
    # ###### QUESTION FIVE #########

    # msg = visual.TextStim(win, 'Did the border color relate to any of the rules or patterns you observed about what object would come next? Please describe in the box below.',height=60,alignHoriz=None,
    #     wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    # instructions = visual.TextStim(win, 'Press return when you are done.',height=30,alignHoriz=None,
    #     wrapWidth=1200,color=(-1, -1, -1),pos=(0, 50))

    # textFill = ''

    # copyText = visual.TextStim(win, 'Hi',pos=(-550, -100),height=38,alignHoriz=None, 
    #     alignVert=None, alignText='left', anchorHoriz='left',anchorVert='top',
    #     wrapWidth=800,color=(-1, -1, -1))

    # copyText.wrapWidth = copyText.pos[0] * -2

    # msg.draw()
    # instructions.draw()
    # rect.draw()
    # win.flip()

    # rect = visual.Rect(
    #     win=win,
    #     units="pix",
    #     width=copyText.wrapWidth+40,
    #     height=320,
    #     pos=(0, -240),
    #     fillColor=[0.5, 0.5, 0.5],
    #     lineColor=[-1, -1, -1],
    #     lineWidth=8
    # )

    # while True:

    #     keys = event.waitKeys()
    #     if 'escape' in keys:
    #         #core.quit()  # So you can quit
    #         return
    #     if 'return' in keys:
    #         break
    #     else:
    #         if keys:
    #             if keys[0] == 'space':
    #                 textFill += ' '  # Adds a space instead of 'space'
    #             if keys[0] == 'apostrophe':
    #                 textFill += '\'' 
    #             if keys[0] == 'slash':
    #                 textFill += '/' 
    #             elif keys[0] == 'lshift':
    #                 keys = event.waitKeys()
    #                 if keys[0] in allLetters:
    #                     textFill += keys[0].upper()
    #             elif keys[0] == 'period':
    #                 textFill += '.'  # Adds a period
    #             elif keys[0] == 'comma':
    #                 textFill += ','  # Adds a period
    #             elif keys[0] == 'backspace':
    #                 textFill = textFill[:-1]  # Deletes
    #             elif keys[0] in allLetters:
    #                 textFill+=keys[0]  # Adds character to text if in alphabet.

    #             copyText.setText(textFill)  # Set new text on screen

    #     msg.draw()
    #     instructions.draw()
    #     rect.draw()
    #     copyText.draw()
    #     win.flip()

    # Q5_RESPONSE = textFill


    test_q_responses = {"Q1":Q1_RESPONSE, "Q2":Q2_RESPONSE, "Q3":Q3_RESPONSE}
    savemat(session_folder+'/test_question_responses.mat',test_q_responses)
    
    
def test_phase_3(win,el_tracker,scn_width,clock,session_folder,images_folder_path,
    c1_p1_i1_img, c1_p1_i2_img, c2_p1_i1_img, c2_p1_i2_img,
    c1_p2_i1_img, c1_p2_i2_img, c2_p2_i1_img, c2_p2_i2_img,
    c1_p3_i1_img, c1_p3_i2_img, c2_p3_i1_img, c2_p3_i2_img,
    c1_p4_i1_img, c1_p4_i2_img, c2_p4_i1_img, c2_p4_i2_img,
    c1_p5_i1_img, c1_p5_i2_img, c2_p5_i1_img, c2_p5_i2_img):
    
    ### instructions ###
    rect = visual.Rect(
        win=win,
        units="pix",
        width=1550,
        height=360,
        pos=(0, 50),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )
    msg = visual.TextStim(win, 'You may have noticed that there were pairs of items that frequently occurred one after the other in the sequence.'+
                            ' In this last phase of the experiment, you will judge which items usually came after one another.',
        height=60,alignHoriz=None,wrapWidth=1500,color=(-1, -1, -1),pos=(0, 50))
        
    instructions = visual.TextStim(win, 'Press any key to continue.',height=40,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, -450))

    rect.draw()
    msg.draw()
    instructions.draw()
    win.flip()
    event.waitKeys()

    rect = visual.Rect(
        win=win,
        units="pix",
        width=1550,
        height=880,
        pos=(0, 50),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )
    msg = visual.TextStim(win, 'On the next page, you will arrange the objects into pairs that you feel are related.\n\n'+
                    'For each pair, use the left box for the first item and the right box for the second item of each pair.\n\n'+
                    'Click an item to select it, and then click the box you want to place that item. If you change '+
                    'your mind, you can remove an item from a box by clicking on it again.'+
                    '\n\nYou can use each item more than once, and you do not need to fill in all the boxes.\n\n'+
                    'Press the DONE button in the bottom right corner when you have organized all the pairs you recognized.',
        height=54,alignHoriz=None,wrapWidth=1500,color=(-1, -1, -1),pos=(0, 50))
        
    instructions = visual.TextStim(win, 'Press any key to continue.',height=40,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, -450))
    rect.draw()
    msg.draw()
    instructions.draw()
    win.flip()
    event.waitKeys()

    # load test images
    objects_fnames = glob.glob(images_folder_path+'/example_objects/*.png')
    object1 = objects_fnames[0]
    object2 = objects_fnames[1]

    x = 120
    object1 = visual.ImageStim(win,image=object1)
    object1.size = [x,object1.size[1]/(object1.size[0]/x)]
    object1.pos = [-255,50]
        
    object2 = visual.ImageStim(win,image=object2)
    object2.size = [x,object2.size[1]/(object2.size[0]/x)]
    object2.pos = [290,165]

    msg = visual.TextStim(win, 'For example, if you remember that        frequently\n\n'+
                'appeared before        , then you would place those objects in\n\nthe '+
                'boxes like this:',
        height=54,alignHoriz=None,wrapWidth=1500,color=(-1, -1, -1),pos=(0, 50))
        
    instructions = visual.TextStim(win, 'Press any key to continue to continue to the task!',height=50,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, -450))
        
    box = visual.Rect(
        win=win,
        units="pix",
        width=100,
        height=100,
        pos=(-740, 50),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    rect.height=510
    rect.pos=[0,-40]

    rect.draw()    
    msg.draw()
    instructions.draw()
    object1.draw()
    object2.draw()

    box.pos = [-60,-200]
    box.draw()
    box.pos = [60,-200]
    box.draw()

    object2.pos = [-60,-200]
    object1.pos = [60,-200]
    object1.draw()
    object2.draw()

    win.flip()
    event.waitKeys()


    copyText = visual.TextStim(win, 'Hi',pos=(0, 400),height=38,
        color=(-1, -1, -1))

    rect = visual.Rect(
        win=win,
        units="pix",
        width=1600,
        height=320,
        pos=(0, 340),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    quit_button = visual.Rect(
        win=win,
        units="pix",
        width=120,
        height=50,
        pos=(820, -520),
        fillColor=[0, 1, 0],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    instructions = visual.TextStim(win, 'Click an object to select it. Click a box to place the selected item. Click an object again to remove it from a box.',height=32,alignHoriz=None,
        wrapWidth=1600,color=(-1, -1, -1),pos=(0, 150))

    quit_instructions = visual.TextStim(win, 'DONE',pos=(820, -520),height=32,
        color=(-1, -1, -1))

    y_adjust = -30
    ys = [50+y_adjust, -100+y_adjust, -250+y_adjust, -400+y_adjust]
    xs = [-740, -620, -400, -280, -60, 60, 280, 400, 620, 740]

    for x in range(len(xs)):
        for y in range(len(ys)):
            box.pos = (xs[x],ys[y])
            box.draw()

    copyText.draw()
    rect.draw()
    quit_button.draw()
    quit_instructions.draw()

    active_images = []
    active_image_x = []
    active_image_y = []
    actions = []
    active_image_col = []
    active_image_row = []

    board_positions = np.empty((4,10))
    board_positions[:] = np.nan

    ### randomize bank
    # cannot have pair next to itself

    image_bank = [c1_p1_i1_img,c1_p1_i2_img,c1_p2_i1_img,c1_p2_i2_img,
                    c1_p3_i1_img,c1_p3_i2_img,c1_p4_i1_img,c1_p4_i2_img, # swap
                    c1_p5_i1_img,c1_p5_i2_img,c2_p5_i2_img] #swap
                    
    # name image for easier action recording
    for i in range(len(image_bank)):
        image_bank[i].name = str('Item '+str(i))

    # resive all images
    x = 120
    for i in range(len(image_bank)):
        image_bank[i].size = [x,image_bank[i].size[1]/(image_bank[i].size[0]/x)]                
    # exclude these positions next to each other:
    while True:

        bank_seq = np.array(range(17))
        random.shuffle(bank_seq)
        item_string = ' '
        for i in range(len(bank_seq)):
            item_string += str(bank_seq[i]) + ' '

        # re shuffle if any pairs found
        if ' 0 1' in item_string:
            continue
        if ' 2 3' in item_string:
            continue
        if ' 4 5' in item_string:
            continue
        if ' 4 7' in item_string:
            continue
        if ' 6 5' in item_string:
            continue
        if ' 6 7' in item_string:
            continue
        if ' 8 9' in item_string:
            continue
        if ' 8 10' in item_string:
            continue
        if ' 11 12' in item_string:
            continue
        if ' 11 13' in item_string:
            continue
        if ' 14 15' in item_string:
            continue
        if ' 14 16' in item_string:
            continue
        break

    position_xs = [-700,-525,-350,-175,0,175,350,525,700,-613,-438,-263,-88,88,263,438,613]
    top_row = 410
    bottom_row = 270
    position_ys = [top_row,top_row,top_row,top_row,top_row,top_row,top_row,top_row,top_row,bottom_row,bottom_row,bottom_row,bottom_row,bottom_row,bottom_row,bottom_row,bottom_row]

    for i in range(len(image_bank)):
        image_bank[i].pos = (position_xs[i],position_ys[i])
        image_bank[i].draw()

    instructions.draw()
    win.flip()

    while True:

        while True:
            myMouse = event.Mouse(visible = True, win = win)
            myMouse.clickReset()
            event.clearEvents()
            buttons, times = myMouse.getPressed(getTime = True)
            while buttons == [0, 0, 0]:
                buttons, times = myMouse.getPressed(getTime = True)
                if buttons == [1, 0, 0] or buttons == [0, 0, 1]:
                    break
                    
            if 'clewett' in session_folder:
                curr_position = myMouse.getPos()
            else:
                curr_position = myMouse.getPos() * 0.5

                new_x = int((curr_position[0] / 896) * -1792)
                if new_x > 896:
                    new_x = (new_x - 896) * -1
                elif new_x < 896:
                    new_x = 896 - new_x
                new_y = int((curr_position[1] / 560) * -1120)
                if new_y > 560:
                    new_y = (new_y - 560) * -1
                elif new_y < 560:
                    new_y = 560 - new_y
                    
                curr_position = [new_x,new_y]
            
            # check if quit button was pressed
            if (curr_position[0] < quit_instructions.pos[0]+60) and (curr_position[0] > quit_instructions.pos[0]-60) and (curr_position[1] < quit_instructions.pos[1]+30) and (curr_position[1] > quit_instructions.pos[1]-30):
                if len(actions) == 0:
                    actions = ['User quit.']
                else:
                    actions = np.append(actions,['User quit.'])
                action_data = {"Board_positions":board_positions, "Actions":actions}
                savemat(session_folder+'/pair_entry_responses.mat',action_data)
                return
            # check if valid position by cycling through items
            # if one is a match, change the curr position to be centered on that item
            # note which item position it is
            # circle it!

            active_item = np.nan
            buffer = 60
            found = 0
            for i in range(len(position_xs)):
                if (curr_position[0] < position_xs[i] + buffer) and (curr_position[0] > position_xs[i] - buffer) and (curr_position[1] < position_ys[i] + buffer) and (curr_position[1] > position_ys[i] - buffer):
                    active_item = i
                    found = 1
                    curr_position[0] = position_xs[i]
                    curr_position[1] = position_ys[i]
                    # add item to extra images to draw!!
                    if len(active_images) == 0:
                        active_images = [image_bank[i]]
                    else:
                        active_images = np.append(active_images,image_bank[i])
                    # record action
                    if len(actions) == 0:
                        actions = ['Item ' + str(i) + ' selected']
                    else:
                        actions = np.append(actions,['Item ' + str(i) + ' selected'])
                    
                    # DRAW!    
                    circle2 = visual.Circle(
                            win=win,
                            units="pix",
                            radius=70,
                            fillColor=[0.5, 0.5, 0.5],
                            lineColor=[1, 0, 0],
                            edges=160,
                            pos = curr_position,
                            lineWidth=8
                        )

                    # draw everything!
                    rect.draw()
                    circle2.draw()
                    for i in range(len(image_bank)):
                        image_bank[i].pos = (position_xs[i],position_ys[i])
                        image_bank[i].draw()
                    for x in range(len(xs)):
                        for y in range(len(ys)):
                            box.pos = (xs[x],ys[y])
                            box.draw()
                    for i in range(len(active_image_x)):
                        pos_holder = active_images[i].pos
                        # temporarily edit location
                        active_images[i].pos = [active_image_x[i],active_image_y[i]]
                        active_images[i].draw()
                        # revert back to original position
                        active_images[i].pos = pos_holder
                    quit_button.draw()
                    quit_instructions.draw()   
                    instructions.draw()
                    win.flip()
                    
                    break
                    
            # or check if a box with an item was chosen to remove it from the list!
            for i in range(len(active_image_x)):

                if (curr_position[0] < active_image_x[i] + buffer) and (curr_position[0] > active_image_x[i] - buffer) and (curr_position[1] < active_image_y[i] + buffer) and (curr_position[1] > active_image_y[i] - buffer):
                    active_image_x = list(active_image_x)
                    curr_x = active_image_x.pop(i)
                    active_image_y = list(active_image_y)
                    curr_y = active_image_y.pop(i)
                    active_images = list(active_images)
                    curr_item = active_images.pop(i)
                    
                    active_image_col = list(active_image_col)
                    curr_col = active_image_col.pop(i)
                    active_image_row = list(active_image_row)
                    curr_row = active_image_row.pop(i)
                
                    # add to board
                    board_positions[int(curr_row),int(curr_col)] = np.nan
                        
                        
                    # don't change found because we want to look for the next circled item!
                    if len(actions) == 0:
                        actions = [curr_item.name + ' removed from row ' + str(curr_row) + ' column ' + str(curr_col)]
                    else:
                        actions = np.append(actions,[curr_item.name + ' removed from row ' + str(curr_row) + ' column ' + str(curr_col)])
                    # draw everything!
                    rect.draw()
    #                circle2.draw()
                    for i in range(len(image_bank)):
                        image_bank[i].pos = (position_xs[i],position_ys[i])
                        image_bank[i].draw()
                    for x in range(len(xs)):
                        for y in range(len(ys)):
                            box.pos = (xs[x],ys[y])
                            box.draw()
                            
                    for i in range(len(active_images)):
                        pos_holder = active_images[i].pos
                        # temporarily edit location
                        active_images[i].pos = [active_image_x[i],active_image_y[i]]
                        active_images[i].draw()
                        # revert back to original position
                        active_images[i].pos = pos_holder
                    quit_button.draw()
                    quit_instructions.draw()
                    instructions.draw()
                    win.flip()
                    
                    break
            
            if found == 1:
                break


        ######### FIND BOX SELECTION #############

        # find valid location
        while True:
            myMouse = event.Mouse(visible = True, win = win)
            myMouse.clickReset()
            event.clearEvents()
            buttons, times = myMouse.getPressed(getTime = True)
            while buttons == [0, 0, 0]:
                buttons, times = myMouse.getPressed(getTime = True)
                if buttons == [1, 0, 0] or buttons == [0, 0, 1]:
                    break
            if 'clewett' in session_folder:
                curr_position = myMouse.getPos()
            else:
                curr_position = myMouse.getPos() * 0.5

                new_x = int((curr_position[0] / 896) * -1792)
                if new_x > 896:
                    new_x = (new_x - 896) * -1
                elif new_x < 896:
                    new_x = 896 - new_x
                new_y = int((curr_position[1] / 560) * -1120)
                if new_y > 560:
                    new_y = (new_y - 560) * -1
                elif new_y < 560:
                    new_y = 560 - new_y
                    
                curr_position = [new_x,new_y]

            # check if valid position by cycling through items
            # if one is a match, change the curr position to be centered on that item
            # note which item position it is
            # circle it!
            
            # check if quit button was pressed
            if (curr_position[0] < quit_instructions.pos[0]+60) and (curr_position[0] > quit_instructions.pos[0]-60) and (curr_position[1] < quit_instructions.pos[1]+30) and (curr_position[1] > quit_instructions.pos[1]-30):
                if len(actions) == 0:
                    actions = ['User quit.']
                else:
                    actions = np.append(actions,['User quit.'])
                action_data = {"Board_positions":board_positions, "Actions":actions}
                savemat(session_folder+'/pair_entry_responses.mat',action_data)
                return
                
            active_item_location = np.nan
            buffer = 40
            found = 0
            for x in range(len(xs)):
                for y in range(len(ys)):
                    if (curr_position[0] < xs[x] + buffer) and (curr_position[0] > xs[x] - buffer) and (curr_position[1] < ys[y] + buffer) and (curr_position[1] > ys[y] - buffer):
                        found = 1
                        curr_position[0] = xs[x]
                        curr_position[1] = ys[y]
                        if len(actions) == 0:
                            actions = ['Selected row '+str(y)+' column '+str(x)]
                        else:
                            actions = np.append(actions,['Selected row '+str(y)+' column '+str(x)])
                        # save location to draw!
                        if len(active_images) == 0:
                            active_image_x = [curr_position[0]]
                            active_image_y = [curr_position[1]]
                            active_image_col = [x]
                            active_image_row = [y]
                        else:
                            active_image_x = np.append(active_image_x,curr_position[0])
                            active_image_y = np.append(active_image_y,curr_position[1])
                            active_image_col = np.append(active_image_col,x)
                            active_image_row = np.append(active_image_row,y)
                            
                        # add to board
                        board_positions[y,x] = int(active_images[-1].name.split(' ')[1])
                        break
                if found == 1:
                    break
            if found == 1:
                break
        
        # draw active images!
        rect.draw()
        for i in range(len(image_bank)):
            image_bank[i].pos = (position_xs[i],position_ys[i])
            image_bank[i].draw()
        for x in range(len(xs)):
            for y in range(len(ys)):
                box.pos = (xs[x],ys[y])
                box.draw()
        for i in range(len(active_images)):
            pos_holder = active_images[i].pos
            # temporarily edit location
            active_images[i].pos = [active_image_x[i],active_image_y[i]]
            active_images[i].draw()
            # revert back to original position
            active_images[i].pos = pos_holder
        quit_button.draw()
        quit_instructions.draw()
        instructions.draw()
        win.flip()
        
        action_data = {"Board_positions":board_positions, "Actions":actions}
        savemat(session_folder+'/pair_entry_responses.mat',action_data)
        
        
def final_questions(win,session_folder):
    msg = visual.TextStim(win, 'Finally, we have a few questions about your experience.\n\n'+
                'Please answer honestly. Your responses will not affect your SONA credit.\n\n\nPress any key to continue.',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 0))
    
    msg.draw()
    win.flip()
    event.waitKeys()
    
     # labeling objects
    msg = visual.TextStim(win, 'Did you develop verbal labels or names for the objects you observed?',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
    options = visual.TextStim(win, '1. Yes, I developed verbal labels for ALL of the items\n\n'+
                        '2. Yes, I developed verbal labels for SOME of the items\n\n'+
                        '3. Yes, I developed verbal labels for A FEW of the items\n\n'+
                        '4. No, I just remembered what the objects looked like visually',height=50,alignText='left',
        wrapWidth=1320,color=(-1, -1, -1),pos=(0, -180))

    msg.draw()
    options.draw()
    win.flip()
    while True:
        keys = event.waitKeys()
        if keys[0] == '1' or keys[0] == '2' or keys[0] == '3' or keys[0] == '4':
            break
    label_options = ['ALL','SOME','AFEW','NONE']
    label_response = label_options[int(keys[0])-1]
    
    # sleep
    
    import string
    allLetters = list(string.ascii_lowercase)
    allLetters += '.!;:/\-1234567890'

    msg = visual.TextStim(win, 'How many hours did you sleep last night?',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    instructions = visual.TextStim(win, 'Press return when you are done.',height=30,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 50))

    textFill = ''

    copyText = visual.TextStim(win, 'Hi',pos=(-550, -100),height=50,alignHoriz=None, 
        alignVert=None, alignText='left', anchorHoriz='left',anchorVert='top',
        wrapWidth=400,color=(-1, -1, -1))

    copyText.wrapWidth = copyText.pos[0] * -2

    rect = visual.Rect(
        win=win,
        units="pix",
        width=copyText.wrapWidth+40,
        height=320,
        pos=(0, -240),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    msg.draw()
    instructions.draw()
    rect.draw()
    win.flip()
    
    while True:
        keys = event.waitKeys()
        if 'escape' in keys:
            core.quit()  # So you can quit
        if 'return' in keys:
            break
        else:
            if keys:
                if keys[0] == 'space':
                    textFill += ' '  # Adds a space instead of 'space'
                elif keys[0] == 'period':
                    textFill += '.'  # Adds a period
                elif keys[0] == 'backspace':
                    textFill = textFill[:-1]  # Deletes
                elif keys[0] in allLetters:
                    textFill+=keys[0]  # Adds character to text if in alphabet.
                copyText.setText(textFill)  # Set new text on screen
        msg.draw()
        instructions.draw()
        rect.draw()
        copyText.draw()
        win.flip()
        
    hours_slept = textFill
    
    msg = visual.TextStim(win, 'Is this amount of sleep...',height=60,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
        
    options = visual.TextStim(win, '1. more than usual?\n\n'+
                        '2. typical?\n\n'+
                        '3. less than usual?\n\n',height=55,alignText='left',
        wrapWidth=650,color=(-1, -1, -1),pos=(0, -150))

    msg.draw()
    options.draw()
    win.flip()
    while True:
        keys = event.waitKeys()
        if keys[0] == '1' or keys[0] == '2' or keys[0] == '3':
            break
    sleep_options = ['MORE','TYPICAL','LESS']
    sleep_response = sleep_options[int(keys[0])-1]
    
    # open ended
    allLetters = list(string.ascii_lowercase)
    allLetters += '.!;:/\-1234567890'

    msg = visual.TextStim(win, 'Is there anything else you want to note? For example, you weren\'t feeling well,'+
    ' have a bad headache, felt more distracted than usual, or weren\'t paying attention at all.'+
    ' Please type in the box below.',height=55,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 200))
        
    instructions = visual.TextStim(win, 'Press return when you are done.',height=30,alignHoriz=None,
        wrapWidth=1200,color=(-1, -1, -1),pos=(0, 20))

    textFill = ''

    copyText = visual.TextStim(win, 'Hi',pos=(-550, -100),height=45,alignHoriz=None, 
        alignVert=None, alignText='left', anchorHoriz='left',anchorVert='top',
        wrapWidth=400,color=(-1, -1, -1))

    copyText.wrapWidth = copyText.pos[0] * -2

    rect = visual.Rect(
        win=win,
        units="pix",
        width=copyText.wrapWidth+40,
        height=320,
        pos=(0, -240),
        fillColor=[0.5, 0.5, 0.5],
        lineColor=[-1, -1, -1],
        lineWidth=8
    )

    msg.draw()
    instructions.draw()
    rect.draw()
    win.flip()
    
    while True:
        keys = event.waitKeys()
        if 'escape' in keys:
            core.quit()  # So you can quit
        if 'return' in keys:
            break
        else:
            if keys:
                if keys[0] == 'space':
                    textFill += ' '  # Adds a space instead of 'space'
                elif keys[0] == 'period':
                    textFill += '.'  # Adds a period
                elif keys[0] == 'backspace':
                    textFill = textFill[:-1]  # Deletes
                elif keys[0] in allLetters:
                    textFill+=keys[0]  # Adds character to text if in alphabet.
                copyText.setText(textFill)  # Set new text on screen
        msg.draw()
        instructions.draw()
        rect.draw()
        copyText.draw()
        win.flip()
        
    open_ended_self_report = textFill
    
    selfreport_data = {'LabelingObjects':label_response,'SleepQuantity':hours_slept,'SleepQuality':sleep_response,'OpenEnded':open_ended_self_report}
    savemat(session_folder+'/final_self_report.mat',selfreport_data)
