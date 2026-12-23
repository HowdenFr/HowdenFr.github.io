"""
This class is used to convolve an image before it can made into a canny image

Authors: Chetna Dawda and Frank Howden  

"""

from PIL import Image
import math
from pixel import  Pixel
class Convolve():
    """
    Mirrors edge cases

    Parameters:
    - x,y (int): filter[y][x] corresponding to current u and v
    - w,h (int): image dimensions

    Returns:
    - x,y (int): modified values so they are within bounds
    """
    @staticmethod
    def edge_cases(x, y, w, h):
        if x < 0:
            x = -x
        if x >= w:
            x = w - (x - w + 2)
        if y < 0:
            y = -y
        if y >= h:
            y = h - (y - h + 2)
        return x, y
    
   
    @staticmethod
    def x_convolve(im, filt):
        """
        Computes x gradient

        Parameters:
        - im (PIL.Image.Image): Input image to be reflected.
        - filt (array/list): horizontal filter to be applied on image

        Returns:
        - PIL.Image.Image: Convolved image.
        """
        w,h = im.size
        new_im = Image.new("F", (w, h))
        half = len(filt) // 2
        for v in range(h):
            for u in range(w):
                new_val = 0
                for index in range(len(filt)):
                    x = u - half + index
                    x, _ = Convolve.edge_cases(x, v, w, h)
                    new_val += im.getpixel((x,v)) * filt[index]

                new_im.putpixel((u, v), (new_val))
                
                
        return new_im
    
    
    @staticmethod
    def y_convolve(im,filt):
        """
        Computes y gradient

        Parameters:
        - im (PIL.Image.Image): Input image to be reflected.
        - filt (array/list): vertical filter to be applied on image

        Returns:
        - PIL.Image.Image: Convolved image.
        """
        w, h = im.size
        half = len(filt) // 2
        new_im = Image.new("F", (w, h))

        for v in range(h):
            for u in range(w):
                new_val = 0
                for index in range(len(filt)):
                    y = v - half + index
                    _, y = Convolve.edge_cases(u, y, w, h)
                    new_val += (im.getpixel((u, y))) * filt[index]
                new_im.putpixel((u, v), new_val)
        return new_im
   
    
    @staticmethod
    def gauss_width_filter(variance,start,end):
        """this function makes the gaussian filter

    Parameters: filter_size, and the variance given

    Returns the gaussian filter

    """
        filter=[]
        back_equation=-0.5*(1/((variance*variance)))
        front_equation=(1 / (2 * math.pi * variance**2))

        for i in range(start,end,1):
            filter.append(front_equation*math.exp((i*i)*back_equation))
        
        return filter




    @staticmethod
    def horizontalFilter(im,height,width,start,end,negativeWidth,reset,normalize,filter):
        """returns the blurred image based on a horizontal filter

        Parameters: height-> the height of the image
                    width -> the width of the image
                    start ->where the filter starts
                    end ->where the filter ends
                    negativeWidth -> -1*width +1. Used to help the position get back into the image
                    reset -> helps with getting the index of the filter
                    normalize -> the number used to normalize the answer
                    filter -> the filter being used
        Returns: the new image of the horizontal filter

    """
        newImage=Image.new(mode='F', size=(width,height))
        for v in range(height):
            for u in range(width):
                total=0
                for m in range(start,end,1):
                    position=u+m
                    while(position<0 or position>=width):
                        if(position<0):
                            position=-1*position 
                        elif(position>=width):
                            dif=2*(position+negativeWidth)
                            position=position-dif
                    
                    index=m+reset
                    pixel=(im.getpixel((position,v)) * filter[index])
                    total=total + pixel
                total=(total*normalize)
                
                
                newImage.putpixel((u,v),(total))
        return newImage



    @staticmethod
    def verticalFilter(im,height,width,start,end,negativeHeight,reset,normalize,filter):
        """returns the blurred image based on a horizontal filter

        Parameters: height-> the height of the image
                    width -> the width of the image
                    start ->where the filter starts
                    end ->where the filter ends
                    negativeWidth -> -1*width +1. Used to help the position get back into the image
                    reset -> helps with getting the index of the filter
                    normalize -> the number used to normalize the answer
                    filter -> the filter being used
        Returns: the vertical convolved filter

    """
        newImage=Image.new(mode='F', size=(width,height))
        for u in range(width):
            for v in range(height):
                total=0
                for m in range(start,end,1):
                    #all with in the respect of the vertical
                    position=v+m
                    while(position<0 or position>=height):
                        if(position<0):
                            position=-1*position
                        elif(position>=height):
                            dif=2*(position+negativeHeight)
                            position=position-dif
                    
                    index=m+reset
                    pixel=(im.getpixel((u,position))*filter[index])
                    total=total+pixel

                total=(total*normalize)
                

                newImage.putpixel((u,v),total)
        
        return newImage
        


    @staticmethod
    def gauss_blur(im, variance):
        """
        Returns a gauss_blured image

        Parameters: im->the image being used
                    variance -> the variance that the gaussian blur will use

        Returns: a gauss_blured image

        """
        filter_size=(int)(variance*2)
        if(filter_size%2==0):
            filter_size=filter_size+1
        if(filter_size<5):
            filter_size=5

        start=-1*(filter_size//2)
        end=(filter_size//2) +1
        reset=end-1
        
        #creates the filter
        filter=Convolve.gauss_width_filter(variance,start,end)
        
        normalize=1/sum(filter)
     
            
        width,height=im.size
        negativeWidth=-1*width +1
        negativeHeight=-1*height +1
        
        #doing the horizontal shift
        newImage=Convolve.horizontalFilter(im,height,width,start,end,negativeWidth,reset,normalize,filter)

        final_image=Convolve.verticalFilter(newImage,height,width,start,end,negativeHeight,reset,normalize,filter)
        #doing the vertical shift
        

        return final_image
