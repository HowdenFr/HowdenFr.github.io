"""
This class pixel holds all the pixel values needed to create a canny image.

Authors: Chetna Dawda and Frank Howden
"""

from PIL import Image
import math



class Pixel():
    """
    Initializer for the Pixel class

    Paramters: self: Pixel object
               u: the xCoordinate of the pixel in the image
               v: the yCoordinate of the pixel in the image
    Returns: nothing
    
    """
    def __init__(self,u,v):
        self.xgradient=0
        self.ygradient=0
        self.strength=0
        self.xCoordinate=u
        self.yCoordinate=v
        #bin means Binary
        self.bin=0
        self.quad_strength=0
    


    def set_xgradient(self,value):
        """
        The setter for the xgradient in a convolved Ix image
        Parameter: self: Pixel object
               value: the value of the xGradient
        Returns: nothing
        """
        
        self.xgradient=value
        
    
    def set_ygradient(self,value):
        """
        The setter for the ygradient in a convolved Iy image
        Parameter: self: Pixel object
               value: the value of the yGradient
        Returns: nothing
        """
        self.ygradient=value

    
    def set_strength(self,value):
        """
        The setter for the strength in a convolved an edge strength image
        Parameter: self: Pixel object
               value: the value of the edge strength
        Returns: nothing
        """
        self.strength=value  
    
    
    
    
    
    
    
    def set_bin(self):
        """
        The setter after a pixel has been visited during the flood fill and is either
        above the tHi or is a neighbor to a pixel that has greater than tHi and is 
        greater than the tLo threshold

        Parameter: self: Pixel object
               
        Returns: nothing
        """
        self.bin=1
    
    


    def set_quad_strength(self,value):
        """
        The setter for the local strength of a pixel compared to its neighbor
        Parameter: self: Pixel object
               value: the value of the strength compared to its neighbors
        Returns: nothing
        """
        self.quad_strength=value

    
   
    def get_xgradient(self):
        """
        The getter for the x_gradient of the pixel
        Parameters: self: Pixel object

        Returns: xgradient
        """
        return self.xgradient
   
    
    def get_ygradient(self):
        """
        The getter for the y_gradient of the pixel
        Parameters: self: Pixel object

        Returns: ygradient
        """
        return self.ygradient
   
    
    def get_strength(self):
        """
        The getter for the edge strength of the pixel
        Parameters: self: Pixel object

        Returns: edgeStrength
        """
        return self.strength
   
    
    
    def get_xCoordinate(self):
        """
        The getter for the xCoordinate of the pixel

        Parameters: self: Pixel object

        Returns: xCoordinate
        """
        return self.xCoordinate
    
    
    
    def get_yCoordinate(self):
        """
        Returns y coordinate

        Parameters:
        - self: pixel object

        Returns:
        - the yCoordinate in the image
        """
        return self.yCoordinate

   

    
    def get_quad_strength(self):
        """
        The getter for the local maximum of the pixel compared to its neighbors
        Parameters: self: Pixel object

        Returns: quad_strength
        """
        return self.quad_strength
    
    
    def get_bin(self):
        """
        The getter to see if a pixel has been visited and is greater than tHi or is a greater than tLo

        Parameters: self: Pixel object

        Returns: the tag or bin. 
        """
        return self.bin
   
   

    