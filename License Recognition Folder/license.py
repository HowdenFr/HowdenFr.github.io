"""
This program is to identify and read of license plate characters using canny
edge detection, cv2 rectangle finder, and pytesseract OCR. 

Authors: Chetna Dawda and Frank Howden

"""

from convolve import Convolve
from PIL import Image
from canny_2 import Canny
import sys
import numpy as np

import cv2
import pytesseract

#setting the recursion stack to 100,000 so that we can continue to 
#do recursion
sys.setrecursionlimit(1000000)



def find_contours(im, cannyImage):
    """
    Finds the rectangle in our image that we tink is the license plate

    Parameters: im: the original image
            cannyImage: the canny Image that is a numpy Array so that cv2 can read it
    Returns: an array of possible rectangles that could be the license plate
    """
    width,height=im.size
    
    contours,_ = cv2.findContours(cannyImage,
                                          cv2.RETR_TREE,
                                          cv2.CHAIN_APPROX_SIMPLE)

    # For each contour, find the bounding rectangle
    rectangles=[]
    for cnt in contours:
        approx=cv2.approxPolyDP(cnt, 0.04*cv2.arcLength(cnt,True),True)
        #if the contours is a square or rectangle
        if(len(approx)==4):
        
            
            x,y,w,h = cv2.boundingRect(approx)
            #eliminating smaller squares and rectangles
            if(width*0.1<w and height*0.05<h):
                ratio=w/h
            
                #license plates are rectangles and their width will be 
                #2:1 upto 7:1 ratio of width to height
                

                if(ratio>2 and ratio<7):
            
                    cropped_image=im.crop((x,y,x+w,y+h))
                
                    rectangles.append(cropped_image)

    return rectangles


def print_text(rectangles):
    """
    This method identifies the characters on the license plate. 

    Parameters: rectangles: an array that holds the possible license plate images

    Returns: nothing but prints out the license plate characters
    """
    #if no rectangle was found
    if(len(rectangles)==0):
        print("no license plate found! Try another image")
    else: 
        text=""

        for images in rectangles:
            
            image_width,image_height=images.size
            #pytesseract can only read so much. 
            #We've found that the height is not so much of problem rather 
            #width is. THe maximum width size is 500
            if (image_width>700):
                image_width=500
            #resizing the image. Image.LANCZOS helps smooth over jagged edges

            images=images.resize((image_width,image_height),Image.LANCZOS)
            images.show()
        
            #text=pytesseract.image_to_string(images,lang='eng')
            #some rectangles aren't the license plate, we avoid these
            #if(len(text)==0):
            #    continue
            #license plates have up to or more than 6 characters.Another checker
            #to see if the image is a license plate
            #if(len(text)>=6):
            #    print(text)
            #    break
    return

    

def license():
    """
    Method runs the license program

    Parameters: none

    Returns: nothing

    """
    #input your image. 
    #image must be either a png or jpg.
    im = Image.open("hyundia.jpg")
    if im.mode != "L":
        #convert to grayscale
        im = im.convert("L")
    # blur image
    variance=2
    blur_im = Convolve.gauss_blur(im, variance)

    # Canny tHi and tLo. these variables can change based on how
    #many edges you would like to see in your image
    tHi=10
    tLo=1
    if(tHi<=tLo):
        print("tHi must be bigger than tLo. Please try again")
        return
    canny_image_2=Canny(blur_im,tLo,tHi)
    image=canny_image_2.get_canny()
    image.show()
    canny_image=np.array(image)
    #find the contours and rectangles
    rectangles=find_contours(im,canny_image)
    #print license plate
    print_text(rectangles)

    print("program is finished!")

    return

#run program
license()
