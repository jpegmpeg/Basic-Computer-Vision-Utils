# Computer Vision Utils 

Several functions related to computer vision for edge detection, corner detection, and stitching 

## Functions 

### Edge Detect: 

Provides all the functions used for the function that detects edges of an image. The script begins with an assortment of various helper functions that collectively provide the code for edge detection. First the image is padded using clamp padding. Next the image is passed through a gaussian blur. Once the image has been blurred (based on input sigma), the x and y gradients are calculated via a Sobel filter, afterwhich the gradient magnitude (corresponds to GradientMagnitude.jpg) and gradient orientation (GradientDirection.jpg) are calculated. Finally, a non maximum suppression threshold is applied to the gradient maximum, outputting the final edge detection image (Edges.jpg). The bottom of the script corresponds to the code that defines sigma and which image to use, and then calls the edge detection function. 

### Edge Detect Stick Filter:

Contains all the functions/code from the EdgeDetect.py script, except it also implements the stick filtering. The additional functions are labelled in the script. The stick matrices are generated, and then applied to the gradient magnitude to obtain stick mapping matrix which is subsequently used to enhance the gradient magnitude prior to the thresholding (GradientMagnitudeWithSticks.jpg). After which, the non maximum suppression thresholding is applied to the gradient magnitude (now with the applied stick filtering), to produce the final edge detection (EdgesWithSticks.jpg).

### CornerTest: 

Provides all the functions and code used for the corner detection. The code finds the minimum eigenvalues for the corners, thresholds these values, applies a non-maxima suppression filter but keeping only those values that are local maxima, and the draws circles on the original image that corresponds to those points detected by the algorithm as the local maxims (I.e the corners).  



### ImageStitch: 

Provides all the functions and code used for stitching. The first section of the code is taken from akaze-match-template-python.py that was given. The code then draws these key points on each respective image, finds the homography between the key points of the two images, warps the right image based on the tomography, and then stitches the wrapped right image with the left image via a bitwise OR of the two images. 
