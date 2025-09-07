# generator that takes a directory as an argument and
# yields the duration of all the videos in the directory and all its subdirectories

import os
import sys
print("Python executable:", sys.executable)
print("Python version:", sys.version)

from moviepy.editor import VideoFileClip
# from moviepy.video.io.VideoFileClip import VideoFileClip

def absolute_file_paths(directory):
    for dirpath, _, filenames in os.walk(directory):
        for f in filenames:
            if f.endswith('.mp4'):
                yield os.path.abspath(os.path.join(dirpath, f))

def video_durations(directory):
    total_duration = 0
    for file_path in absolute_file_paths(directory):
        clip = VideoFileClip(file_path)
        total_duration += clip.duration
    return total_duration / 60  # return duration in minutes

# path = r'D:\streamlit'
path = '/Users/aaronhung/Desktop/AH/GA/Recordings/proj4-deployMERNtoHeroku'
# path = '/Users/aaronhung/Desktop/AH/GA/Recordings/recordings-testing'

d = video_durations(path)
# print duration with only 2 decimal places
print('{:.2f}'.format(d))

        
