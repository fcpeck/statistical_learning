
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


# function to make sequence with no overlapping pairs
def block_seq(block_len,num_pairs):
    seq_found = 0
    while seq_found==0:

        seq = list()
        items = np.repeat(np.array(range(num_pairs)),block_len)
        items = list(items)
        idx = random.randrange(len(items))  
        x = items.pop(idx)
        seq.append(x)

        while True:

            # done!
            if len(items) == 0:
                seq_found+=1
                break

            idx = random.randrange(len(items))  

            x = items.pop(idx)

            if seq[len(seq)-1] != x:

                seq.append(x)
            else:
                items.append(x)

                # check to see if all remaining items match!! edge case
                if len(np.where(np.array(items)==seq[len(seq)-1])[0]) == len(items):
                    break
                
    return seq


def create_sequences(num_pairs):
    blocks= {}
    for i in range(4):

        repeats = [10,10]
        random.shuffle(repeats)

        seq1 = block_seq(repeats[0],num_pairs)
        seq2 = block_seq(repeats[1],num_pairs)

        block = {"B1":[repeats[0],seq1],
                 "B2":[repeats[1],seq2]}

        blocks['Block'+str(i+1)] = block
        
    return blocks
    
def terminate_task(win,genv,session_folder,session_identifier,edf_file):
    """ Terminate the task gracefully and retrieve the EDF data file

    file_to_retrieve: The EDF on the Host that we would like to download
    win: the current window used by the experimental script
    """

    el_tracker = pylink.getEYELINK()

    if el_tracker.isConnected():
        print('TERMINATING BC EYE TRACKER IS CONNECTED')
        # Terminate the current trial first if the task terminated prematurely
#        error = el_tracker.isRecording()
#        if error == pylink.TRIAL_OK:
#            abort_trial()

        # Put tracker in Offline mode
        el_tracker.setOfflineMode()

        # Clear the Host PC screen and wait for 500 ms
        el_tracker.sendCommand('clear_screen 0')
        pylink.msecDelay(500)

        # Close the edf data file on the Host
        el_tracker.closeDataFile()

        # Show a file transfer message on the screen
        msg = visual.TextStim(win, 'EDF data is transferring from EyeLink Host PC...',
                          color=genv.getForegroundColor(),pos = [0,-300])
        msg.draw()
        
        msg = visual.TextStim(win, 'You have completed the experiment!\n\nPlease tell the research assistant that you are done.',
                          color=genv.getForegroundColor(),height=30)
        msg.draw()
        win.flip()

        # Download the EDF data file from the Host PC to a local data folder
        # parameters: source_file_on_the_host, destination_file_on_local_drive
        local_edf = os.path.join(session_folder, session_identifier + '.EDF')
        try:
            el_tracker.receiveDataFile(edf_file, local_edf)
        except RuntimeError as error:
            print('ERROR:', error)

        # Close the link to the tracker.
        el_tracker.close()
    else:
        print('EYE TRACKER NOT CONNECTED')

    # close the PsychoPy window
    win.close()

    # quit PsychoPy
    core.quit()
    sys.exit()
    
