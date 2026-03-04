
Dependencies: Python version 3+, OpenCV, matplotlib, math, copy, and Numpy

To Run: 

	CornerTest: Enter "Corner Detection" folder, enter the following in command prompt: python3 CornerTest.py
		    * Note: Each time you move the slider it will restart image display, so to get to the next image you 
		            must press Enter again. When exiting, you may need to press Enter multiple times (because each time 
			   the slider is adjusted Enter must be entered). 

	ImageStitch: Enter "Stitching" folder, enter the following in command prompt: python3 ImageStitch.py 
		    * Note: Press enter to move to next image. 

Question 1 content in "Corner Detection" folder:

	box_in_scene.png:
				
			Original image to be processed. 

	CornerTest.py:
				
			Provides all the functions and code used for the corner detection. The code finds the minimum eigenvalues for the corners, thresholds these values, applies a non-maxima suppression filter but keeping only those values that are local maxima, and the draws circles on the original image that corresponds to those points detected by the algorithm as the local maxims (I.e the corners).  

	SliderImg.png: 

			Window of the corner detector with the slider, this image's purpose is to show the slider. 

	CornerDetectionBeforeSupress.jpg:
			
			Exported image of the points on the image wherein their min eigenvalues pass the threshold (set to 0.01; i.e val = 1). 

	CornerDetectionAfterSupress.jpg:
			
			Exported image of the points on the image wherein their min eigenvalues pass the threshold (set to 0.01; i.e val = 1) and the non-maxima suppression filter. 

	CornerDetectionFinalImage.jpg:
			
			Final image with the detected corners circled on the original image. 

