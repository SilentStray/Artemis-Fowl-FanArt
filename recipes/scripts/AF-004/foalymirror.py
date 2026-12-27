"""Foaly's right head view is the left one mirrored."""
import cv2
cv2.imwrite("trial/v5-right-mirror.png",cv2.imread("jobs/v4-left-1/01.png")[:,::-1])
