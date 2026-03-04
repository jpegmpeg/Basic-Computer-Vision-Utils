#Libraries 
import numpy as np
import math
import cv2	
import copy



image = cv2.imread('box_in_scene.png', cv2.IMREAD_GRAYSCALE); #Import the image

title = 'Harris_Corner_Detector'; #Title of the window 

#Impliments the non-maxima suppression thresholding
#	- matrix = input matrix to apply non-maxima suppression
#	- nhbSize = width of window around pixel to assess local maxima
def nonMaximaSupress(matrix, nhdSize):

	#Define window used for the non-maxima suppression 
	kernel = np.ones((nhdSize,nhdSize), np.uint8);

	#Replaces pixel value with the largest value in the neighbourhood defined by kernel
	dilatedMatrix = cv2.dilate(matrix, kernel, iterations = 1);

	#Cycle through both original matrix and local max matrix at equivalent pixels
	#If value of dialted matrix is equal to the matrix, then that value is a local max
	for i in range(0,len(dilatedMatrix)):
		for j in range(0,len(dilatedMatrix[0])):

			#If the value at the location isn't the local maxima, set it to 0
			if(dilatedMatrix[i,j] != matrix[i,j]):

				dilatedMatrix[i,j] = 0.0;		
				
	#Return the non-maixma supressed matrix 
	return dilatedMatrix;

#Draw circle on image (imageMatrix) at the defined non-zero "points" of equal size to image
def circleImage(imageMatrix, points):

	#Circle paramters 
	radius = 5;
	colour = (255, 0, 0)
	thickness = 1

	#If value of dialted matrix is equal to the matrix, then that value is a local max
	for i in range(0,len(imageMatrix)):
		for j in range(0,len(imageMatrix[0])):

			#If the value at the location isn't the local maxima, set it to 0
			if(points[i,j] != 0 ):

				#Draw circles
				imageMatrix = cv2.circle(imageMatrix, (j, i), radius, colour, thickness) #Tuple needs reverse it seems

	return imageMatrix

#Function call whenever the slider bar is interacted with
def bar_callback(val):

	image_copy = copy.deepcopy(image); #Make a deep copy so that the drawing doesn't permanently change the original image 

	#Threshold but preserve eignvalues differences for those that pass the threshold
	ret, minEgs_Threshold = cv2.threshold(minEgs,val/100,255,cv2.THRESH_TOZERO);

	#Non-maxima supression on pixels that met threshold
	minEgs_Threshold = nonMaximaSupress(minEgs_Threshold, 20);

	#Threshold with same value, but make it pure white if it passes 
	ret2, minEgs_Threshold_Binary = cv2.threshold(minEgs_Threshold,val/100,255,cv2.THRESH_BINARY);

	#Circle images at points that pass the threshold
	circledImage = circleImage(image_copy, minEgs_Threshold_Binary);

	cv2.imshow(title, minEgs_Threshold_Binary) #First show the points
	cv2.waitKey(0);
	cv2.imshow(title, circledImage) #second show the image with circles
	cv2.waitKey(0);
	


#blockSize = Neighborhood size. 
#ksize = Aperture parameter for the Sobel operator.
blockSize = 5;
kSize = 2;

#Get the min eignvals for the corners
minEgs = cv2.cornerMinEigenVal(image, blockSize, kSize);

cv2.namedWindow(title) #Create a window to place images on

maxSliderVal = 2;
defaultVal = 1;
trackbar_name = 'Threshold';
cv2.createTrackbar(trackbar_name, title, defaultVal, maxSliderVal, bar_callback);

bar_callback(1); #call function initially 


############## For saving one image #####################

#Same funciton as callback but rather than displaying, it saves the images 
def saveImage(val):

	#Threshold but preserve eignvalues differences
	ret, minEgs_Threshold = cv2.threshold(minEgs,val/100,255,cv2.THRESH_TOZERO);

	#This threshold is just for the image 
	discard, minEgs_Before = cv2.threshold(minEgs,val/100,255,cv2.THRESH_BINARY);
	cv2.imwrite("CornerDetectionBeforeSupress.jpg", np.array(minEgs_Before)); #Export image

	#Non-maxima supression on pixels that met threshold
	minEgs_Threshold = nonMaximaSupress(minEgs_Threshold, 20);
	#Threshold with same value, but make it pure white if it passes 
	ret2, minEgs_Threshold_Binary = cv2.threshold(minEgs_Threshold,val/100,255,cv2.THRESH_BINARY);

	#Circle images at points that pass the threshold
	circledImage = circleImage(image, minEgs_Threshold_Binary);

	cv2.imwrite("CornerDetectionAfterSupress.jpg", np.array(minEgs_Threshold_Binary)); #Export 
	cv2.imwrite("CornerDetectionFinalImage.jpg", np.array(circledImage)); #Export 

#Save image for value of threshold at 0.01
saveImage(1)

