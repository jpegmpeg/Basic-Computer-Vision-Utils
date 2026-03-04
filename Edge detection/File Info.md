The following are descriptions of the contents of the folder 'Edge detection': 

Dependencies: Python version 3+, OpenCV, and Numpy

To Run: 

	Edge detection: Enter Edge detection folder, enter the following in command prompt: python3 EdgeDetect.py

	Edge detection w/ Stick filter: Enter Edge detection folder, enter the following in command prompt: python3 EdgeDetectStickFilt.py


	img0.jpg: 

		This is the image that was used as input to the function to generate all the images. 

	EdgeDetect.py: 

		Provides all the functions used for the function that detects edges of an image. The script begins with an assortment of various helper functions that collectively provide the code for edge detection. First the image is padded using clamp padding. Next the image is passed through a gaussian blur. Once the image has been blurred (based on input sigma), the x and y gradients are calculated via a Sobel filter, afterwhich the gradient magnitude (corresponds to GradientMagnitude.jpg) and gradient orientation (radientDirection.jpg) are calculated. Finally, a non maximum suppression threshold is applied to the gradient maximum, outputing the final edge detection image (Edges.jpg). The bottom of the script corresponds to the code that defines sigma and which image to use, and then calls the edge detection function. 

	GradientMagnitude.jpg: 

		The image produced by exporting the gradient magnitude matrix. 

	GradientDirection.jpg: 

		The image produced by exporting the gradient orientation matrix. 

	Edges.jpg: 

		The final image produced by exporting the gradient magnitude matrix that underwent non maximum suppression thresholding. 
	
	EdgeDetectStickFilt.py: 

		Contains all the functions/code from the EdgeDetect.py script, except it also impliments the stick filtering. The additional functions are labelled in the script. The stick matrices are generated, and then applied to the gradient magnitude to obtain stick mapping matrix which is subsquently used to enhance the gradient magnitude prior to the thresholding (GradientMagnitudeWithSticks.jpg). After which, the non maximum suppression thresholding is applied to the gradient magnitude (now with the applied stick filtering), to produce the final edge detection (EdgesWithSticks.jpg).

	GradientMagnitudeWithSticks.jpg: 

		The image produced by exporting the gradient magnitude matrix after also applying the stick filtering to enhance the edges. 

	EdgesWithSticks.jpg: 

		The final image produced by exporting the gradient magnitude matrix (with stick filtering) that underwent non maximum suppression thresholding.

Extra: 

	cat2.jpg, littledog.jpg: Additional images that can be used to replace img0.jpg if desired for testing. 




