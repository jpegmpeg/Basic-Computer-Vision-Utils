#Libraries 

import numpy as np
import math
import cv2	

############### Image Preprocessing ########

#Implements clamp padding
def padding(img0, border):

	padded = []; #Stores the padded image
	paddedInsertRow = 0; #Index of what image row is used in padding

	#Rows for padded image
	for i in range(0,len(img0)+2*border):

		newRow = []; 

		#Columns for padded image
		for j in range(0,len(img0[0])+2*border):

			#When in the frame of the image, place the unaltered image values
			if((i>=border and i<(len(img0)+border)) and (j>=border and j<(len(img0[0])+border))):

				newRow.append(img0[i-border][j-border]);

			else:

				#repeats the first value of image's row
				if(j<border):

					newRow.append(img0[paddedInsertRow][0]);

				#repeats the last value of image's row
				elif(j>=(len(img0[0])+border)):

					newRow.append(img0[paddedInsertRow][len(img0[0])-1]);

				else:
					#Padding for the top and bottom of the image
					newRow.append(img0[paddedInsertRow][j-border]);

		#Add the padded row to the padded image
		padded.append(newRow);

		#Reached a row of the actual image, changed the row for padding
		if(i>=border and i<(len(img0)+border)-1):
			paddedInsertRow+=1;

	return padded;


###############  Gaussian Filters and convolution ############

#Creates a gussian kernel for filtering with the appropriate size
def makeGaussianKernel(sigma, hsize):

	kernel = []; #Stores kernel
	gaussianValue = 0; #Stores values temporarily of the gaussian

	#Cycle through array with specified sizes via hsize and get the gaussian values
	for i in range(-int(np.floor(hsize/2)),int(np.floor(hsize/2))+1):

		#1-D gaussian kernel for separability 
		gaussianValue = (1.0/math.sqrt(2.0*(math.pi)*(sigma**2.0)))*math.exp(((-i**2.0)/(2.0*(sigma**2.0))));
		kernel.append(gaussianValue);

	return kernel; #Seperated kernel

#1-D kernel convolution
def convolve1D(imgMatrix, kernel):

	#Assumption that both image matrix and kernel are same size
	convolutionVal = 0.0;

	#Element-wise multiplcation of vectors
	for k in range(0,len(kernel)):
		convolutionVal+= imgMatrix[k]*kernel[k];

	return convolutionVal; #return the value of the convolution

#2-D Separable kernel convolution 
def convolve(imgMatrix, kernel1, kernel2):

	#Assumption, imgMatrix is 'hsize x hsize' matrix 
	#First convolve with kernel1, which is the row
	#Second convolve with kernel2, which is the column 

	intermediateImg = []; #stores convolution with the version separable vector
	rowVal = 0.0; #Temporarily stores the value from the first convolution
	convolutionVal = 0.0; #Stores the value of the final convolution

	#cycle through the matrix and convolve with the first kernel vector 
	for i in range(0,len(imgMatrix)):

		row = imgMatrix[i]; #take the row of the image to convolve with 

		for j in range(0, len(kernel1)): #Element wise vector multiplicaiton

			rowVal += row[j]*kernel1[j];

		intermediateImg.append(rowVal);
		rowVal=0.0;

	#Convolution with the second kernel vector
	for k in range(0,len(kernel2)):
		convolutionVal+= intermediateImg[k]*kernel2[k];

	return convolutionVal; 

#Impliments a gaussian blur
def myGaussianFilter(img0, sigma):

	#Calculates the window size of kernel
	hsize = 2 * np.ceil(3*sigma) + 1;

	#Amount of padding to be added along the original image (this would be the amount the kernel extends beyon the image if it is centered at a border pixel)
	padded =  int(np.floor(hsize/2));

	#Adds padding so the borders of the image are not lost
	img1 = padding(img0, padded); #halved the hsize for amount of border padding needed 

	#Create the gaussian kernel to use for the convolution
	gKernel = makeGaussianKernel(sigma, hsize);



	Filtered = []; #Stores the filtered image

	img1 = np.array(img1); #turn the image to an array rather than list

	#Iterate through the pixels of the actual image
	for i in range(padded,len(img1)-padded):
		
		newRow = [];

		for j in range(padded,len(img1[0])-padded):

			#Extracts the window of the image to convolve with the kernel
			tempMatrix = img1[(i-padded):(i+padded+1),(j-padded):(j+padded+1)]; 

			#Convolution with the kernel for the selected window of the image 
			newRow.append(convolve(tempMatrix, gKernel, gKernel));

		Filtered.append(newRow);

	return Filtered;

######################## Gradient Functions #############################

#Impliments 2D Sobel Filtering, axis takes values 'x' or 'y' to indicate the desired partial derivative to calculate
def sobelConv(img0, axis):

	gradient = [];
	kernel = [-1.0,1.0]; #Sobel kernel for approximation of gradient

	img0 = np.array(img0);

	#Iterate through the pixels of the actual image (i.e don't start on the padding pixels)
	for i in range(1,len(img0)-1):
		
		newRow = [];

		for j in range(1,len(img0[0])-1):

			if(axis=='x'):

				tempMatrix = img0[i, j:j+2]; #image window for convolution for partial derivative w.r.t x

			elif(axis=='y'):

				tempMatrix = img0[i:i+2, j]; #image window for convolution for partial derivative w.r.t y

			else:

				print("Sobel Filter only defined in x and y for this assignment.");

			

			newRow.append(convolve1D(tempMatrix, kernel));

		gradient.append(newRow);

	return gradient;	

#Function to set the calculated orientation to the closest degree amoung (0,45,90,135)
def closestDeg(rad):

	#Function receives radians of arctan, so the range of values are between -pi/2:pi/2
	if(rad>0):

		if(rad>=(math.pi/4)):

			if((rad-((3*math.pi)/8))>=0): #half way between 45 and 90 deg, if positive, closer to 90deg
				return 90.0; 
			else: #closer to 45 deg
				return 45.0;
		else:

			if((rad-((math.pi)/8))>=0): #half way between 0 and 45 deg, if positive, closer to 45deg
				return 45.0; 
			else: #closer to 0 deg
				return 0.0;

	else:

		if(rad<=(-math.pi/4)):

			if((rad+((3*math.pi)/8))<=0): #half way between "135" and "90" deg, if positive, closer to "90"deg
				return 90.0; 
			else: #closer to "135" deg
				return 135.0;
		else:

			if((rad+((math.pi)/8))<=0): #half way between 0 and "135" deg, if positive, closer to "135"deg
				return 135.0; 
			else: #closer to 0 deg
				return 0.0;

#Impliments the non-maxima suppression thresholding, inputs the gradient matrix and the garadient orientation 
def nonMaximaSupress(gradMag, gradDir):

	gradMag = padding(gradMag,1); #Add single pixel padding to avoid boundry issues 

	gradMag = np.array(gradMag);
	gradDir = np.array(gradDir);

	threshd= [];

	#Cycle through the gradient magnitude to apply the thresholding
	for i in range(1,len(gradMag)-1):

		newRowMag = [];

		for j in range(1,len(gradMag[0])-1):

			#Grab the orientation of the gradient at the pixel in consideration 
			direction = gradDir[i-1,j-1];

			#Grab the magnitude of the gradient at the pixel in consideration 
			mag = gradMag[i-1,j-1];

			#Check the pixels along the gradient orientation, and if either of those neighbouring pixels have a larger gradient magnitude, set magnitude to 0
			if(direction == 0.0):

				if(not((mag>= gradMag[i-1,j]) and (mag>= gradMag[i-1,j-2]))):
					mag = 0.0; 

			elif(direction == 45.0):

				if(not((mag>= gradMag[i-2,j]) and (mag>= gradMag[i,j-2]))):
					mag = 0.0; 

			elif(direction == 90.0):

				if(not((mag>= gradMag[i-2,j-1]) and (mag>= gradMag[i,j-1]))):
					mag = 0.0; 

			elif(direction == 135.0):

				if(not((mag>= gradMag[i,j]) and (mag>= gradMag[i-2,j-2]))):
					mag = 0.0; 

			else:
				print("Invalid degree in the matrix.")

			newRowMag.append(mag);

		threshd.append(newRowMag);	

	return threshd;

#Computes the gradient and thresholding, returns the final matrix
def gradient(img0):

	img1 = padding(img0,1); #sobel filter for partial derivative is 2x1 or 1x2

	imgx = sobelConv(img1, 'x');  #Gradient along x

	imgy = sobelConv(img1, 'y'); #Gradient along y

	gradMagnitude = []; #Stores the gradient magnitude
	gradDirection = []; #Stores the gradient orientation 

	imgx = np.array(imgx);
	imgy = np.array(imgy);

	#Cycle through the partial derivative matrices 
	for i in range(0,len(imgx)):

		newRowMag = [];
		newRowDir = [];

		for j in range(0,len(imgx[0])):

			#Calculate the gradient magnitude at the pixel in consideration
			mag = math.sqrt((imgx[i,j]**2.0)+(imgy[i,j]**2.0));

			#Calculate the gradient orientation at each pixel. Since imgx could be 0, then if it is, set radians to be 0 to avoid error (division by 0)
			if(imgx[i,j]==0.0):

				directionRad = 0.0;

			else:

				directionRad = math.atan((imgy[i,j])/(imgx[i,j]));

			newRowMag.append(mag);

			newRowDir.append(closestDeg(directionRad));

		gradMagnitude.append(newRowMag);
		gradDirection.append(newRowDir);

	#Apply the stick filter to amplify local tonal differences 
	gradWithSticks = stickFilter(gradMagnitude);
	cv2.imwrite("GradientMagnitudeWithSticks.jpg", np.array(gradWithSticks)); #Export the amplified gradient magnitude

	return nonMaximaSupress(gradWithSticks, gradDirection); #Apply the non-maximum suppresion and then return the matrix


	

################## Final Edge detection #############
def myEdgeFilter(img0, sigma): 


	blurredImg = myGaussianFilter(img0, sigma); #Apply the gaussian blur
	return gradient(blurredImg); #Extract the edges of the image

################## Question 3: Sticks Filter (Additional Code) #######################

#Function to generate the stick kernels we need. Input indices to assign non-zero values 
#stickPt is a matrix of monotonically increasing index (i.e coordinate (1,4) would be 9)
def sticksGeneration(stickPt): 

	sticks = []

	#Cycle create a kernel where the index values submited in stickPt are non-zero
	for i in range(0,len(stickPt)):

		newRow = [];

		for j in range(0, len(stickPt)): 

			if((i*len(stickPt) + j) in stickPt): #If we are aat the appropriate index, set it to uniform fraction of the kernel length, else make it 0
				newRow.append(1/len(stickPt));
			else:
				newRow.append(0);

		sticks.append(newRow);

	return sticks; 

#Performs a single 2D convolution such that a single value is returned 
def convolve2D(img0, kernel):

	#Assumes the image and the kernel are the same size

	img0 = np.array(img0);
	kernel = np.array(kernel);
	convVal = 0.0;

	#convolution
	for i in range(0,len(img0)):

		for j in range(0,len(img0[0])):

			convVal += img0[i,j]* kernel[len(img0)-i-1,len(img0)-j-1];

	return convVal;	

#Give a image window imageM and the stick kernels s1-8, output the max diff between avg stick intensity and general avg intensity 
def stickMapping(imageM, s1,s2,s3,s4,s5,s6,s7,s8):

	avgIntensity = 0.0;

	imageM = np.array(imageM);

	#Find the average intensity of the image's window
	for i in range(0,len(imageM)):

		for j in range(0, len(imageM[0])): 

			avgIntensity += imageM[i,j];

	avgIntensity = (avgIntensity/(len(imageM)**2));

	#Using the convolve2D function above, computes the avg value of each of the stick kernel matrices applied to the window
	avgS1 = convolve2D(imageM, s1);
	avgS2 = convolve2D(imageM, s2);
	avgS3 = convolve2D(imageM, s3);
	avgS4 = convolve2D(imageM, s4);
	avgS5 = convolve2D(imageM, s5);
	avgS6 = convolve2D(imageM, s6);
	avgS7 = convolve2D(imageM, s7);
	avgS8 = convolve2D(imageM, s8);

	#Get the maximum difference
	maxOfDiffs =  max(avgS1-avgIntensity,avgS2-avgIntensity,avgS3-avgIntensity,avgS4-avgIntensity,avgS5-avgIntensity,avgS6-avgIntensity,avgS7-avgIntensity,avgS8-avgIntensity);

	return maxOfDiffs;

#Impliments the stick filter 
def stickFilter(gradientMagnitude): 

	# Stick matrices, numbers correspond to indices where each row increases the index value by 5 (size of matrix)
	s1 = sticksGeneration([10,11,12,13,14]);
	s2 = sticksGeneration([8,9,12,15,16]);
	s3 = sticksGeneration([4,8,12,16,20]);
	s4 = sticksGeneration([3,8,12,16,21]);
	s5 = sticksGeneration([2,7,12,17,22]);
	s6 = sticksGeneration([1,6,12,18,23]);
	s7 = sticksGeneration([0,6,12,18,24]);
	s8 = sticksGeneration([5,6,12,18,19]);

	#Add padding to keep bordering images (since the kernel is 5x5, then excess is 2)
	padded = padding(gradientMagnitude,2);

	padded = np.array(padded);

	stickFilt = []; #Will store the max differences from kernel convolution for each pixel

	#Cycle through the gradient magnitude and convolve with the stick kernels to make max differences for amplified contrasts
	for i in range(2,len(padded)-2):

		newRow = [];

		for j in range(2,len(padded[0])-2):

			#Extracts the window of the image to convolve
			tempMatrix = padded[(i-2):(i+2+1),(j-2):(j+2+1)]; 

			#Convovle the window with the kernels to find the max difference
			newRow.append(stickMapping(tempMatrix, s1,s2,s3,s4,s5,s6,s7,s8));

		stickFilt.append(newRow);

	
	gradientMagnitude = np.array(gradientMagnitude);
	stickFilt = np.array(stickFilt);

	#Adding as the differences from the stick filter to the gradient magnitude to amplify the edge intensities in the correct orientations 
	for i in range(0,len(gradientMagnitude)):

		for j in range(0, len(gradientMagnitude[0])): 

			gradientMagnitude[i,j] += stickFilt[i,j];

	return gradientMagnitude;



################# Testing the Edge funcion With Sticks Filter #########################

image = cv2.imread('img0.jpg', 0); #Import the image
sigma = 0.5; #set sigma for the gaussian blur

Edges = myEdgeFilter(image, sigma); #Use the edge filter 

cv2.imwrite("EdgesWithSticks.jpg", np.array(Edges)); #Export the edge detection image 
