from tkinter import *
from variable import *
import os

# TKINTER ----------------------------------------------------------------------------------------
#-------------------------------------------------------------------------------------------------
SCREEN = Tk()

SCREEN.geometry("300x270")
SCREEN.title ("KORG ES1 SAMPLE RENAMER")
SCREEN.configure (bg= YELLOW)
SCREEN.resizable(False, False)

icon_window = PhotoImage(file="korg_logo.png")

SCREEN.iconphoto(False, icon_window)

es1unit_img = PhotoImage(file="es1_unit.png")

L0 = Label(SCREEN, image= es1unit_img)
L0.place(x=50, y=10)

L1 = Label(SCREEN, text="1. Please ensure your samples are formatted to 32kHz", fg="black", bg= YELLOW)
#L0.pack( side = LEFT, fill = X)
L1.place (x=0, y= 170)

L2 = Label(SCREEN, text="2. Place your samples in the 'sample_in' folder", fg="black", bg= YELLOW)
L2.place (x=0, y= 190)

L2 = Label(SCREEN, text="3. Samples will be renamed numerically (from 00 to 99)", fg="black", bg= YELLOW)
L2.place (x=0, y= 210)



#FUNCTIONS  -------------------------------------------------------------------------------------------------  

def export_sample_list (sample_list):
    with open ('sample_in/sample_list.txt', 'w') as f:
        nb = 0
        for file in sample_list :
            f.write (sample_list[nb]+ '\n')
            nb += 1

def main_function ():
    sample_list = []
    
    #os.rename('sample_in/rename_me.txt','sample_in/im_renamed.txt')
    document_path_input = 'sample_in'
    document_path_output = 'sample_out'
    new_name = 00
    
    for file in os.listdir(document_path_input):
        
        
        if new_name < 10 and new_name <100 and file != 'sample_list.txt':
            new_name = str(new_name)
            
            os.rename (document_path_input+'/'+file, document_path_output+'/'+'0'+str(new_name)+'.WAV')
    
            new_name = int(new_name)
            new_name += 1
            
            sample_list.append(file)

            
        elif new_name >= 10 and new_name <100 and file != 'sample_list.txt':
            new_name = str(new_name)
            
            os.rename (document_path_input+'/'+file, document_path_output+'/'+str(new_name)+'.WAV')
    
            new_name = int(new_name)
            new_name += 1
            
            sample_list.append(file)

    
    export_sample_list (sample_list)
    print ('---COMPLETE---')
    print (sample_list)

#MAIN BUTTON -------------------------------------------------------------------------------------------------
B = Button(SCREEN, text = "RENAME SAMPLES", command = main_function, fg="white", bg= RED )
B.pack(anchor = S, side = BOTTOM)


SCREEN.mainloop()
