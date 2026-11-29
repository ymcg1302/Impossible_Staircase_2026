
[AI Chat](https://copilot.cloud.microsoft/chat/share/eyJzaGFyZUlkIjoiZTcxYmM4ZTEtNjdhNi00NTFkLWEwZjEtZjkwZmQzNTFkMzUxIiwiY29udmVyc2F0aW9uSWQiOiI4MzlkODZhYy1hZTM5LTQwNjctOWMyOS1lNWNmY2M3Njg5MDEifQ%3D%3D)

[Brightspace Guides](https://brightspace.bournemouth.ac.uk/d2l/le/lessons/675125/topics/2520788)

Input the animation references you gathered from class, 
their different functions and purposes, 
how they are separated,
what I will use for the staircase in particular

----

what did i do? (with the help of AI)
* I used the basic loop = ball_basic
* I removed the reduction of height based on friction
* I made the bounce constant
* I then placed locators on each stair's face to get the x and y position
* I created the following: 
    * variables for the path locators
    *  function for the rise and fall of keys
    *  added code for the tangents to keep them linear
    *  updated the for loop to loop through the locator positions to follow the up and down path
    *  updated the bounce height, ground height, and ball radius to better reflect the change in the ball's position
* Lastly, I did a test angle and camera zoom in for the final output
* If this is alright, I will refine it to skip more steps to fit it with in the 240 time frame

