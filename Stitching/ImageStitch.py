#Libraries
import numpy as np
import cv2
from matplotlib import pyplot as plt

############### Code from akaze-match-template-python.py ###############

img1 = cv2.imread('uttower_right.jpg',0)          # queryImage
img2 = cv2.imread('large2_uttower_left.jpg',0) # trainImage

detector = cv2.AKAZE_create()

# find the keypoints and descriptors with SIFT
kp1, des1 = detector.detectAndCompute(img1, None)
kp2, des2 = detector.detectAndCompute(img2, None)

# create BFMatcher object
bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)

# Match descriptors.
matches = bf.match(des1,des2)

# Sort them in the order of their distance.
matches = sorted(matches, key = lambda x:x.distance)

src_pts = np.float32([ kp1[matches[m].queryIdx].pt for m in range(0, 20) ]).reshape(-1,1,2)
dst_pts = np.float32([ kp2[matches[m].trainIdx].pt for m in range(0, 20) ]).reshape(-1,1,2)

####################################################
############## Start of my code ####################

#Draw circles on the keypoints  detected 

markedImg1 = cv2.drawKeypoints(img1, kp1,  np.array([]), color=(255,0,0))
cv2.imwrite("Right_Keypoints_Marked.jpg", np.array(markedImg1)); #Export image

markedImg2 = cv2.drawKeypoints(img2, kp2,  np.array([]), color=(255,0,0))
cv2.imwrite("Left_Keypoints_Marked.jpg", np.array(markedImg2)); #Export image

#Display the above images
cv2.imshow('half_marked', markedImg1)
cv2.waitKey(0)
cv2.imshow('long_marked', markedImg2)
cv2.waitKey(0)

#Find the homography between the keypoints of the two images 
H, status = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC)

height, width = img2.shape #get size of the image 

warp_img1 = cv2.warpPerspective(img1, H, (width,height)) #Warp the right image based on homography

cv2.imwrite("Right_Warped.jpg", np.array(warp_img1)); #Export warped image

cv2.imshow('half_marked_warped', warp_img1) #Display warped 
cv2.waitKey(0)

stitched = cv2.bitwise_or(img2, warp_img1, mask = None) #bitwise OR on each pixels between images
cv2.imwrite("Stitched.jpg", np.array(stitched)); #Export final stitched image

cv2.imshow('stitched', stitched) #Display
cv2.waitKey(0)

