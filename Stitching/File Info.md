
Dependencies: Python version 3+, OpenCV, matplotlib, math, copy, and Numpy

To Run: 
	

	ImageStitch: Enter "Stitching" folder, enter the following in command prompt: python3 ImageStitch.py 
		    * Note: Press enter to move to next image. 


	large2_uttower_left.jpg, uttower_right.jpg: 

			Original images to be processed and stitched. 

	ImageStitch.py: 

			Provides all the functions and code used for stitching. The first section of the code is taken from akaze-match-template-python.py that was given. The code then draws these key points on each respective image, finds the homography between the key points of the two images, warps the right image based on the tomography, and then stitches the wrapped right image with the left image via a bitwise OR of the two images. 

	Right_Keypoints_Marked.jpg, Left_Keypoints_Marked.jpg: 
		
			Original images with the detected keypoints drawn. 

	Right_Warped.jpg: 

			The right image warped using the computed homography. 

	Stitched.jpg:

			Image resulting from a bitwise OR of the original left image and the warped right image, i.e final stitch. 

	Anomalies_Removal.txt: 

			Provided answer as to how to remove the anomalies found in Stitched.jpg 
