# Python Alarm Clock

## Description
This is a **Python program** that works as an alarm clock.  
- You can set **minutes and seconds** to wait.  
- When the time is up, it **plays an alarm sound** (`alarm.mp3.wav`).  
- It also shows a **countdown timer** in the terminal while waiting.  

## How It Works
1. The program asks you to **enter minutes and seconds** for the alarm.  
2. It calculates the total time in seconds.  
3. It shows a **countdown timer** in the terminal.  
4. When the timer reaches zero, it **plays the alarm sound**.

## How to Run
1. Install **Python 3** on your computer.  
2. Install the **playsound module** by running:

```bash
pip install playsound
Save your alarm sound file as alarm.mp3.wav in the same folder as the program.

Run the program:

bash
Copy code
python alarm_clock.py
Enter the minutes and seconds when asked.

Wait for the alarm to ring!

Example
yaml
Copy code
How many minutes to wait: 0
How many seconds to wait: 10
Alarm will sound in  00 : 10
Alarm will sound in  00 : 09
...
Alarm will sound in  00 : 00
[Alarm rings]
