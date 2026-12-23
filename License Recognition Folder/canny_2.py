from PIL import Image
import math
from convolve import Convolve
from pixel import Pixel


class Canny:
    def __init__(self,im, t_lo, t_hi):
        """
        Initialize the canny process

        Parameters: self: Canny object
                    im: image that will be Canny
                    t_lo: the edge strength low parameter
                    t_hi: the edge strength hi parameter
        """
        self.t_lo=t_lo
        self.t_hi=t_hi
        
        self.og_im=im
        self.size=im.size
        #aka the Prewitt
        filt_one=[-1,0,1]
        # Convolves an Ix image
        self.i_x=Convolve.x_convolve(im,filt_one)
        # Convolve an Iy image
        self.i_y=Convolve.y_convolve(im,filt_one)
        # make the pixel array
        self.array=self.compute_array()
        # make the Canny Image
        self.canny=self.canny_process()
        # make the image
        self.canny_image=self.make_image()
    
    
    def compute_array(self):
        """
        Computes the array for pixel

        Parameters: Canny_2 compute

        Returns: an array of pixel objects
        """
        width,height=self.og_im.size
        x_grad_im = self.get_i_x()
        y_grad_im = self.get_i_y()
        pixel_array=[[_]*width for _ in range(height)]
        for v in range(height):
            for u in range(width):
                
                pixel_array[v][u]=Pixel(u,v)
                pixel_array[v][u].set_xgradient(x_grad_im.getpixel((u,v)))
                pixel_array[v][u].set_ygradient(y_grad_im.getpixel((u,v)))
            
        return pixel_array
        

     
    
    def normalize(self,max,min):
        """
        Normalizes filter to be between 0 and 255

        Parameters:
        - self: Sobel object

        Returns:
        - PIL.Image.Image: Normalized image.
        """
        w,h = self.size 
        sf = max-min
        array=self.array
        for v in range(h):
            for u in range(w):
                
                pix = array[v][u].get_strength()
                new_pix = (int)((pix/sf * 255))
                
               
                array[v][u].set_strength(new_pix)
                
                
        return 
    
    @staticmethod
    def GetOrientationSector(x_gradient,y_gradient):
        """
        Finds the quadrant orientation of each pixel based on it's x and y gradient
        Parameters: x_gradient: the x gradient for the pixel
                    y_gradient: the y gradient for the pixel
        Returns: the quadrant orientation of each pixel between 0,1,2,3
        """
        #shifts the quadrants by pi/8. 
        d_x_prime=(x_gradient*math.cos(math.pi/8)) -(y_gradient*math.sin(math.pi/8))
        d_y_prime=(x_gradient*math.sin(math.pi/8)) + (y_gradient*math.cos(math.pi/8))
    
        if (d_y_prime < 0):
            d_x_prime = -d_x_prime
            d_y_prime = -d_y_prime
        if (d_x_prime >= 0):
            if (d_x_prime >= d_y_prime):
                return 0
            else :
                return 1
        else:
            if (-d_x_prime <d_y_prime):
                return 2
            else :
                return 3

    def IsLocalMax(self,u,v,strength,quad):
        """
        Finds the local max of a pixel based on it's quadrant orientation
        Parameters: self: canny object
                    u: the width position of the pixel in the image
                    v: the height position of the pixel in the image
                    strength: the pixels edge strength
                    quad: the pixels quadrant orientation
        Returns: True: if the pixel is a local maximum compared to it's neighbors
                 False: if the pixel is lower than t_lo or if the pixel is not a 
                        local maximum
                    
        """
        current=strength
        if(strength<self.t_lo):
            return False
        else:
            left_neighbor=0
            right_neighbor=0
            if(quad==0):
                
                    left_neighbor=self.array[v][u-1].get_strength()
                    right_neighbor=self.array[v][u+1].get_strength()
            elif(quad==1):
                
                    left_neighbor=self.array[v-1][u-1].get_strength()
                    right_neighbor=self.array[v+1][u+1].get_strength()
            elif(quad==2):
                
                    left_neighbor=self.array[v-1][u].get_strength()
                    right_neighbor=self.array[v+1][u].get_strength()
            elif(quad==3):
                
                    left_neighbor=self.array[v+1][u-1].get_strength()
                    right_neighbor=self.array[v-1][u+1].get_strength()

            if(current>=left_neighbor and current>=right_neighbor):
                return True
            else:
                return False


    def TraceAndThreshold(self,u,v):
        """
        The recursive flood fill method that finds the edges that will be in the canny image
        Parameters: self: Canny object
                          u: the width pixel location in the image
                          v: the height pixel location in the image
        Returns: nothing
        
        """
        width,height=self.size
        array=self.get_array()
        array[v][u].set_bin()
        u_left_border=max(u-1,0)
        u_right_border=min(u+0,width-1)
        v_top_border=max(v-1,0)
        v_bottom_border=min(v+1,height-1)

        for h in range(u_left_border,u_right_border,1):
            for l in range(v_top_border,v_bottom_border,1):
                tag=array[l][h].get_bin()
                local_strength=array[l][h].get_quad_strength()
                if((tag==0) and (local_strength>=self.t_lo)):
                    self.TraceAndThreshold(h,l)
        return



    

    def canny_process(self):
        """
        Method runs the canny process
        Parameters: self: canny object
        Returns:nothing
        
        """
        width,height=self.size
        array=self.get_array()

        # the first edge strength
        
        max=math.sqrt((array[0][0].get_ygradient()**2)+(array[0][0].get_xgradient()**2))
        min=max
        #making the edge strengths
        for v in range(height):
            for u in range(width):
                y_gradient=array[v][u].get_ygradient()
                x_gradient=array[v][u].get_xgradient()
                strength=math.sqrt((x_gradient*x_gradient)+(y_gradient*y_gradient))
                if(strength>max):
                    max=strength
                if(strength<min):
                    min=strength
                array[v][u].set_strength(strength)
        
        self.normalize(max,min)

        #finding the quadrant orientation and local maximums
        for m in range(1,width-2):
            for n in range(1,height-2):
                y_gradient=array[n][m].get_ygradient()
                x_gradient=array[n][m].get_xgradient()
                quad=Canny.GetOrientationSector(x_gradient,y_gradient)
                strength=array[n][m].get_strength()
                if (self.IsLocalMax(m,n,strength,quad)):
                    array[n][m].set_quad_strength(strength)
        #flood fill 
        for i in range(1,width-2):
            for j in range(1,height-2):
                local_max=array[j][i].get_quad_strength()
                tagged=array[j][i].get_bin()
                if((local_max>=self.t_hi) and (tagged==0)):
                    self.TraceAndThreshold(i,j)
        
        return

        


    def make_image(self):
        """
        Method that creates the canny image using the edges that are 
        found after flood fill

        Parameters: self: Canny objet

        Returns the canny image
        """
        array=self.array
        height=len(array)
        width=len(array[0])
        im=Image.new('L',((width,height)))
        for v in range(height):
            for u in range(width):
                strength=array[v][u].get_bin()
                #to create a binary image, all edges that are
                #greater than 0 go to 255 or white
                if(strength>0):
                    strength=255
                
                im.putpixel((u,v),strength)
        return im

        
    
    def get_i_x(self):
        """
    Returns x gradient

    Parameters:
        - self: Sobel object

    Returns:
        - PIL.Image.Image: x gradient image
        """
        return self.i_x
       
   
    def get_i_y(self):
        """
    Returns y gradient

    Parameters:
    - self: Sobel object

    Returns:
    - PIL.Image.Image: y gradient image
    """    
        return self.i_y
    
   
   


    
    
    def get_array(self):
        """
    Returns the array of pixels

    Parameters: 
    -self: Canny object

    Returns: 
    -the array of pixels
    """
        return self.array
    
    
    def get_canny(self):
        """
    Returns the made image

    Parameters: 
    -self: Canny object

    Returns: 
    -the final product
    """

        return self.canny_image