# EECS 50 Extra Credit Project
# Image Filtering

# first argument is image path
# rest is intensity if applicable

import imageio.v3 as imageio
import sys
import numpy
from scale import scale_img
import convolution_filters as conv
import fourier_filters as fourier
from grayscale import grayscale
filters = {
    "boxblur": conv.box_blur,
    "sharpen": conv.sharpen,
    "lowpass": fourier.low_pass,
    "highpass": fourier.high_pass,
    "edge_detect": conv.edge_detect
    }

def main():

    img_path = sys.argv[1] # get file path


    img = imageio.imread(img_path)
    height, width, channels = img.shape
    img_output = img.copy()
    # use img[y,x] to get pixels
    print("Image Info")
    print("Height:",height);
    print("Width:",width);
    print("Color Channels:",channels);
    print("Pixel type:",img.dtype);
    i = 2
    no_alpha_impact = False
    print("Filters:")
    # apply filters from arguments
    while i < len(sys.argv):
        filterName = sys.argv[i]
        filterIntensity = 0
        if(filterName in filters):
            if filterName.lower() == "boxblur" or filterName.lower() == "sharpen":
                i += 1
                filterIntensity = int(sys.argv[i])
                img_output = filters[filterName](img_output,filterIntensity,no_alpha=no_alpha_impact)
                print (filterName + " with intensity of " +str(filterIntensity))
            elif filterName.lower() == "edge_detect":
                img_output = filters[filterName](img_output,no_alpha=no_alpha_impact)
                print ("edge detect")

            else:
                i += 1
                cutoff_val = int(sys.argv[i])
                img_output = filters[filterName](img_output,cutoff=cutoff_val,no_alpha=no_alpha_impact)
                print (filterName + " with cutoff of " +str(cutoff_val))

        elif filterName.lower() == "no_alpha":
            no_alpha_impact = True
            print("No filtering on alpha Channel")
        elif filterName.lower() == "alpha":
            no_alpha_impact = False
            print("Filtering on alpha Channel")
        elif filterName.lower() == "scale":
            i += 1
            xscale =float(sys.argv[i])
            i += 1
            yscale =float(sys.argv[i])
            img_output = scale_img(img_output,yscale,xscale)
            print("scaled horizontally by " + str(xscale))
            print("scaled vertically by " + str(yscale))
        elif filterName.lower() == "grayscale":
            print("Converted to grayscale")
            img_output = grayscale(img_output)
        i += 1
    # make path for output image
    path_split = img_path.rsplit(".",1)
    output_name = path_split[0]
    output_ext = ""
    if len(path_split) >1:
        output_ext = path_split[1]
    imageio.imwrite(str(output_name + "_out." + output_ext), img_output)
                

    
   
main()